#!/usr/bin/env python3
"""Rebuild the pinned compact consumer transport feed from immutable source inputs."""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import subprocess
from pathlib import Path
from typing import Any

SOURCE_COMMIT = "e2b1390884c56db3f3708ede7a8ff8482d1af8f6"
SOURCE_PATH = "fatality-ledger/incidents.json"
SOURCE_BLOB = "d3d14459599ef778f5c869629a47695444918567"
INCIDENT_CROSSWALK_PATH = "fatality-ledger/p1-audit/INCIDENT-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json"
INCIDENT_CROSSWALK_BLOB = "5dbff22ab2ebdb806b6215b75b697052b4dc3ee0"
SOURCE_CROSSWALK_PATH = "fatality-ledger/p1-audit/SOURCE-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json"
SOURCE_CROSSWALK_BLOB = "fcfa21ed407265efaa8d8d87399fa494ffd965da"
P_CHECKPOINT_PATH = "fatality-ledger/p1-audit/P-CHECKPOINT-INVENTORY-2026-12-22.csv"
P_CHECKPOINT_BLOB = "2c5ce5b21e9a37f308099ca626c24d78a2e5a952"
FREEZE_PATH = "fatality-ledger/p1-audit/P1-V2-FREEZE-2026-12-22-01.json"
FREEZE_BLOB = "1f2dff9071fd2356a46c4804bc35e8964891e8dd"
OUTPUT_PATH = "fatality-ledger/consumer-preview/p1-v2-consumer-transport-0.1.0-proposed.json"


class TransportFeedError(ValueError):
    pass


def git_blob_sha1(raw: bytes) -> str:
    return hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\\0" + raw).hexdigest()


def git_show(repo_root: Path, commit: str, path: str) -> bytes:
    result = subprocess.run(
        ["git", "show", f"{commit}:{path}"], cwd=repo_root,
        check=True, capture_output=True,
    )
    return result.stdout


def read_pinned(repo_root: Path, path: str, expected_blob: str) -> bytes:
    raw = (repo_root / path).read_bytes()
    actual = git_blob_sha1(raw)
    if actual != expected_blob:
        raise TransportFeedError(f"pinned file changed: {path} ({actual})")
    return raw


def build_transport_feed(repo_root: Path) -> dict[str, Any]:
    source_raw = git_show(repo_root, SOURCE_COMMIT, SOURCE_PATH)
    if git_blob_sha1(source_raw) != SOURCE_BLOB:
        raise TransportFeedError("pinned legacy incident source blob mismatch")
    incidents = json.loads(source_raw.decode("utf-8"))

    incident_crosswalk_raw = read_pinned(repo_root, INCIDENT_CROSSWALK_PATH, INCIDENT_CROSSWALK_BLOB)
    source_crosswalk_raw = read_pinned(repo_root, SOURCE_CROSSWALK_PATH, SOURCE_CROSSWALK_BLOB)
    p_checkpoint_raw = read_pinned(repo_root, P_CHECKPOINT_PATH, P_CHECKPOINT_BLOB)
    freeze_raw = read_pinned(repo_root, FREEZE_PATH, FREEZE_BLOB)

    incident_crosswalk = json.loads(incident_crosswalk_raw.decode("utf-8"))
    source_crosswalk = json.loads(source_crosswalk_raw.decode("utf-8"))
    freeze = json.loads(freeze_raw.decode("utf-8"))
    if freeze.get("freeze_id") != "P1-V2-FREEZE-2026-12-22-01" or freeze.get("status") != "FROZEN":
        raise TransportFeedError("approved schema/DSL freeze is not present and FROZEN")
    if incident_crosswalk.get("status") != "ALLOCATED" or len(incident_crosswalk.get("rows", [])) != 291:
        raise TransportFeedError("allocated incident identity crosswalk is missing or incomplete")
    if source_crosswalk.get("status") != "ALLOCATED" or len(source_crosswalk.get("rows", [])) != 866:
        raise TransportFeedError("allocated source identity crosswalk is missing or incomplete")

    p_rows = list(csv.DictReader(p_checkpoint_raw.decode("utf-8-sig").splitlines()))
    p_matches = [
        row for row in p_rows
        if row.get("row_type") == "checkpoint_anchor"
        and row.get("date") == "2026-12-22"
        and row.get("as_of_date") == "2026-12-21"
        and row.get("to_total") == "616"
        and row.get("reconciliation_status") == "partially_reconciled"
    ]
    if len(p_matches) != 1:
        raise TransportFeedError("exact published P=616 through 2026-12-21 checkpoint is not unique")

    incident_map = {
        row["legacy_incident_id"]: row["target_incident_entity_id"]
        for row in incident_crosswalk["rows"]
    }
    source_map = {row["legacy_source_id"]: row for row in source_crosswalk["rows"]}
    if len(incident_map) != 291 or len(source_map) != 866:
        raise TransportFeedError("identity crosswalk keys are not unique")

    records = []
    seen_sources: set[str] = set()
    total_d = 0
    for incident in incidents:
        legacy_id = incident["incident_id"]
        entity_id = incident_map.get(legacy_id)
        if not entity_id:
            raise TransportFeedError(f"missing v2 incident identity: {legacy_id}")
        source_refs = []
        for source in incident.get("sources", []):
            legacy_source_id = source["source_id"]
            mapping = source_map.get(legacy_source_id)
            if mapping is None or mapping.get("target_incident_entity_id") != entity_id:
                raise TransportFeedError(f"source/incident identity mismatch: {legacy_source_id}")
            if legacy_source_id in seen_sources:
                raise TransportFeedError(f"duplicate legacy source identity: {legacy_source_id}")
            seen_sources.add(legacy_source_id)
            source_refs.append({
                "source_id": mapping["target_source_id"],
                "legacy_source_id": legacy_source_id,
                "publisher": source.get("publisher"),
                "source_type": source.get("source_type"),
                "original_url": source.get("url"),
                "published_at_raw": source.get("published_at"),
                "supports_raw": source.get("supports"),
                "notes_raw": source.get("notes"),
                "relationship_status": "LEGACY_METADATA_REFERENCE_ONLY",
                "source_version_id": None,
                "claim_source_link_id": None,
            })
        deaths = incident.get("documented_deaths")
        if not isinstance(deaths, int) or isinstance(deaths, bool) or deaths < 0:
            raise TransportFeedError(f"invalid documented_deaths: {legacy_id}")
        total_d += deaths
        records.append({
            "incident_entity_id": entity_id,
            "legacy_incident_id": legacy_id,
            "incident_date_raw": incident.get("incident_date"),
            "incident_description_raw": incident.get("incident_description"),
            "documented_deaths_D": deaths,
            "scope_classification_raw": incident.get("scope_classification"),
            "evidence_classification_raw": incident.get("evidence_classification"),
            "location_raw": incident.get("location"),
            "last_verified_date_raw": incident.get("last_verified_date"),
            "source_refs": source_refs,
        })

    if len(records) != 291 or len(seen_sources) != 866 or total_d != 666:
        raise TransportFeedError(
            f"reconciliation failed: incidents={len(records)}, sources={len(seen_sources)}, D={total_d}"
        )
    records.sort(key=lambda row: row["legacy_incident_id"])
    return {
        "transport_feed_version": "0.1.0-proposed",
        "transport_feed_status": "PROPOSED_NOT_FROZEN",
        "feed_type": "p1_v2_shared_consumer_transport",
        "consumer_targets": ["the-ladder", "the_black_square"],
        "candidate_only": True,
        "freeze_id": freeze["freeze_id"],
        "digest_profile": freeze["digest_implementation"]["profile"],
        "source_snapshot": {
            "repository": "abdymok/40",
            "commit": SOURCE_COMMIT,
            "path": SOURCE_PATH,
            "blob_sha1": SOURCE_BLOB,
        },
        "identity_crosswalk_pins": [
            {
                "role": "incident_identity",
                "path": INCIDENT_CROSSWALK_PATH,
                "blob_sha1": INCIDENT_CROSSWALK_BLOB,
                "manifest_id": incident_crosswalk["manifest_id"],
                "manifest_version": incident_crosswalk["manifest_version"],
            },
            {
                "role": "source_identity",
                "path": SOURCE_CROSSWALK_PATH,
                "blob_sha1": SOURCE_CROSSWALK_BLOB,
                "manifest_id": source_crosswalk["manifest_id"],
                "manifest_version": source_crosswalk["manifest_version"],
            },
        ],
        "P_checkpoint_pin": {
            "path": P_CHECKPOINT_PATH,
            "blob_sha1": P_CHECKPOINT_BLOB,
            "reported_date": "2026-12-22",
            "as_of_date": "2026-12-21",
            "value": 616,
            "history_status": "PARTIAL",
        },
        "measures": {
            "D": {"value": total_d, "definition": "documented_deaths", "status": "DOCUMENTED"},
            "A": {"value": None, "status": "NOT_COMPUTED"},
            "P": {
                "value": 616,
                "status": "PUBLISHED_MINIMUM",
                "as_of_date": "2026-12-21",
                "history_status": "PARTIAL",
                "per_incident_allocation": "NOT_ALLOCATED",
            },
        },
        "lineage_limits": {
            "source_version_records": 0,
            "claim_source_links": 0,
            "source_references_are_metadata_only": True,
            "timing_assertions_created": 0,
            "legacy_assessment_imported": False,
        },
        "record_counts": {"incidents": len(records), "source_metadata_references": len(seen_sources)},
        "records": records,
        "non_actions": [
            "No A value is inferred from D, P, D-P or legacy accepted-contribution fields.",
            "No per-incident P contribution is allocated.",
            "No source version or claim-source link is created.",
            "No legacy accepted-contribution assessment is imported.",
            "No production consumer file or public export is changed.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", default=".")
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    feed = build_transport_feed(Path(args.repo_root))
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(feed, ensure_ascii=False, sort_keys=True, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "status": "PASS",
        "candidate_only": feed["candidate_only"],
        "incidents": feed["record_counts"]["incidents"],
        "source_metadata_references": feed["record_counts"]["source_metadata_references"],
        "D": feed["measures"]["D"]["value"],
        "A": feed["measures"]["A"]["status"],
        "P": feed["measures"]["P"]["value"],
    }, sort_keys=True))


if __name__ == "__main__":
    main()
