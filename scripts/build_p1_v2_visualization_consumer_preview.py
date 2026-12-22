#!/usr/bin/env python3
"""Build a candidate-only D/A/P-aware consumer feed for Ladder and Black Square.

The feed is a proposal, not a frozen contract or production export. Source
references are metadata-only; no source versions, claim-source links, or
per-incident P allocations are created.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

FREEZE_ID = "P1-V2-FREEZE-2026-12-22-01"
SOURCE_COMMIT = "e2b1390884c56db3f3708ede7a8ff8482d1af8f6"
SOURCE_PATH = "fatality-ledger/incidents.json"
SOURCE_BLOB = "d3d14459599ef778f5c869629a47695444918567"


class ConsumerPreviewError(ValueError):
    pass


def load(path: Path) -> Any:
    return json.loads(path.read_text(encoding="utf-8"))


def capture(record: dict[str, Any], field_path: str) -> dict[str, Any]:
    matches = [x["capture"] for x in record.get("legacy_field_captures", [])
               if x.get("field_path") == field_path]
    if len(matches) != 1:
        raise ConsumerPreviewError(
            f"expected exactly one presence-aware capture for {field_path}; got {len(matches)}"
        )
    item = matches[0]
    if item.get("presence_state") not in ("present", "explicit_null", "absent"):
        raise ConsumerPreviewError(f"invalid presence state for {field_path}")
    return item


def value(item: dict[str, Any]) -> Any:
    return item.get("parsed_value") if item.get("presence_state") == "present" else None


def build_preview(
    candidate_dir: Path,
    reports_dir: Path,
    source_crosswalk_path: Path,
) -> dict[str, Any]:
    manifest = load(candidate_dir / "candidate-generation-manifest.json")
    incidents = load(candidate_dir / "incidents.json")
    sources = load(candidate_dir / "sources.json")
    source_crosswalk = load(source_crosswalk_path)
    p_report = load(reports_dir / "historical_p_inventory_report.json")

    if manifest.get("generation_state") != "CANDIDATE_ONLY_NOT_PRODUCTION":
        raise ConsumerPreviewError("consumer preview accepts candidate-only records only")
    if manifest.get("D") != 666 or manifest.get("P") != 616 or manifest.get("A") != "NOT_COMPUTED":
        raise ConsumerPreviewError("candidate D/A/P state differs from the approved current baseline")
    if manifest.get("record_counts") != {
        "incidents": 291, "sources": 866, "revision_annotations": 375, "legacy_mappings": 1732
    }:
        raise ConsumerPreviewError("candidate population differs from the approved source snapshot")
    if source_crosswalk.get("status") != "ALLOCATED" or len(source_crosswalk.get("rows", [])) != 866:
        raise ConsumerPreviewError("exact allocated source identity crosswalk is required")

    p_rows = [
        row for row in p_report.get("rows", [])
        if row.get("published_total") == manifest["P"]
        and row.get("publication_status") == "published"
        and row.get("as_of_date") == "2026-12-21"
    ]
    if len(p_rows) != 1:
        raise ConsumerPreviewError("the exact published P=616 through 2026-12-21 checkpoint is required")

    legacy_to_v2 = {r["legacy_source_id"]: r["target_source_id"] for r in source_crosswalk["rows"]}
    if len(legacy_to_v2) != 866 or len(set(legacy_to_v2.values())) != 866:
        raise ConsumerPreviewError("source identity crosswalk must be one-to-one")
    source_by_v2 = {r["source_id"]: r for r in sources}
    if len(source_by_v2) != 866:
        raise ConsumerPreviewError("candidate source records must have 866 unique v2 IDs")

    feed_records = []
    total_source_refs = 0
    total_D = 0
    for incident in incidents:
        legacy_id = incident["legacy_identity"]["legacy_incident_id"]
        date_capture = capture(incident, "/incident_date")
        description_capture = capture(incident, "/incident_description")
        deaths_capture = capture(incident, "/documented_deaths")
        evidence_capture = capture(incident, "/evidence_classification")
        scope_capture = capture(incident, "/scope_classification")
        location_capture = capture(incident, "/location")
        sources_capture = capture(incident, "/sources")

        deaths = value(deaths_capture)
        if not isinstance(deaths, int) or isinstance(deaths, bool) or deaths < 0:
            raise ConsumerPreviewError(f"documented_deaths must be a non-negative integer: {legacy_id}")
        total_D += deaths

        raw_sources = value(sources_capture)
        if not isinstance(raw_sources, list):
            raise ConsumerPreviewError(f"incident source list must be present as an array: {legacy_id}")
        source_refs = []
        for raw_source in raw_sources:
            legacy_source_id = raw_source.get("source_id")
            target_source_id = legacy_to_v2.get(legacy_source_id)
            source_record = source_by_v2.get(target_source_id)
            if not legacy_source_id or source_record is None:
                raise ConsumerPreviewError(
                    f"source identity join failed for incident {legacy_id}, source {legacy_source_id}"
                )
            published_capture = capture(source_record, "/published_at")
            supports_capture = capture(source_record, "/supports")
            if (source_record.get("publisher") != raw_source.get("publisher")
                    or source_record.get("source_type") != raw_source.get("source_type")
                    or source_record.get("original_url") != raw_source.get("url")):
                raise ConsumerPreviewError(f"source metadata mismatch for {legacy_source_id}")
            source_refs.append({
                "source_id": target_source_id,
                "legacy_source_id": legacy_source_id,
                "publisher": source_record.get("publisher"),
                "source_type": source_record.get("source_type"),
                "original_url": source_record.get("original_url"),
                "published_at_raw_capture": published_capture,
                "supports_raw_capture": supports_capture,
                "relationship_status": "LEGACY_METADATA_REFERENCE_ONLY",
                "source_version_id": None,
                "claim_source_link_id": None,
            })
        total_source_refs += len(source_refs)
        feed_records.append({
            "incident_entity_id": incident["incident_entity_id"],
            "legacy_incident_id": legacy_id,
            "incident_date_raw": value(date_capture),
            "incident_description_raw": value(description_capture),
            "documented_deaths_D": deaths,
            "evidence_classification_raw": value(evidence_capture),
            "scope_classification_raw": value(scope_capture),
            "location_raw": value(location_capture),
            "source_refs": source_refs,
        })

    if len(feed_records) != 291 or total_source_refs != 866 or total_D != manifest["D"]:
        raise ConsumerPreviewError(
            f"consumer feed reconciliation failed: incidents={len(feed_records)}, "
            f"source_refs={total_source_refs}, D={total_D}"
        )

    feed_records.sort(key=lambda r: r["legacy_incident_id"])
    return {
        "feed_contract_version": "0.1.0-proposed",
        "feed_contract_status": "PROPOSED_NOT_FROZEN",
        "feed_type": "p1_v2_shared_consumer_preview",
        "consumer_targets": ["the-ladder", "the_black_square"],
        "freeze_id": FREEZE_ID,
        "candidate_only": True,
        "source_snapshot": {
            "repository": "abdymok/40",
            "commit": SOURCE_COMMIT,
            "path": SOURCE_PATH,
            "blob_sha1": SOURCE_BLOB,
        },
        "measures": {
            "D": {"value": total_D, "definition": "documented_deaths", "status": "DOCUMENTED"},
            "A": {"value": None, "status": "NOT_COMPUTED"},
            "P": {
                "value": manifest["P"],
                "status": "PUBLISHED_CLAIM",
                "as_of_date": p_rows[0]["as_of_date"],
                "history_status": "PARTIAL",
                "per_incident_allocation": "NOT_ALLOCATED",
            },
        },
        "lineage_limits": {
            "source_version_records": 0,
            "claim_source_links": 0,
            "source_references_are_metadata_only": True,
            "timing_assertions_created": 0,
            "legacy_accepted_incident_contribution_imported": False,
        },
        "record_counts": {
            "incidents": len(feed_records),
            "source_metadata_references": total_source_refs,
        },
        "records": feed_records,
        "non_actions": [
            "No A value is inferred from D, P, D-P, or legacy accepted-contribution fields.",
            "No per-incident P contribution is allocated.",
            "No source version or claim-source link is created.",
            "No legacy accepted_incident_contribution value is imported.",
            "No production consumer file or public export is changed.",
        ],
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate-dir", required=True)
    parser.add_argument("--reports-dir", required=True)
    parser.add_argument("--source-crosswalk", required=True)
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    feed = build_preview(Path(args.candidate_dir), Path(args.reports_dir), Path(args.source_crosswalk))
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
        "output": str(output),
    }, sort_keys=True))


if __name__ == "__main__":
    main()
