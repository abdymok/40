#!/usr/bin/env python3
"""Allocate approved deterministic P1 v2 source and revision-annotation identities.

This produces identity crosswalk manifests only. It does not create source,
source_version, claim_source_link, revision_annotation or other target records.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import subprocess
import uuid
from collections import Counter
from datetime import datetime, timezone
from pathlib import Path
from typing import Any
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from scripts.p1_v2_identity_derivation import (
    derive_revision_annotation_id,
    derive_source_id,
)
from scripts.check_p1_v2_incident_id_allocation_manifest import verify as verify_incident_ids

SOURCE_COMMIT = "e2b1390884c56db3f3708ede7a8ff8482d1af8f6"
SOURCE_PATH = "fatality-ledger/incidents.json"
SOURCE_BLOB_SHA1 = "d3d14459599ef778f5c869629a47695444918567"
SOURCE_BYTE_SHA256 = "64ad1cae0df7fb7136275b8ba65820676474d9630fb67e62b3989c3d3ae763ba"
SOURCE_NAMESPACE = "d1a7f67e-d01f-4f3a-ae4f-4d1809602ffc"
REVISION_NAMESPACE = "6c400ff2-2e7d-4883-ada4-d7b78e7b95bb"
AUTH_REF = "https://github.com/abdymok/40/pull/384#issuecomment-7950222939"
AUTHORIZED_BY = "abdymok"
AUTHORIZED_AT = "2026-12-22T12:07:47Z"
EXPECTED_INCIDENTS = 291
EXPECTED_SOURCES = 866
EXPECTED_REVISIONS = 375
EXPECTED_REUSED_URL_VALUES = 57


class AllocationError(ValueError):
    pass


def git_show(repo_root: Path, commit: str, path: str) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(repo_root), "show", f"{commit}:{path}"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if result.returncode:
        raise AllocationError(result.stderr.decode("utf-8", errors="replace"))
    return result.stdout


def build_manifests(
    incidents: list[dict[str, Any]],
    source_skeleton: dict[str, Any],
    incident_manifest: dict[str, Any],
    *,
    authorized_by: str = AUTHORIZED_BY,
    authorized_at: str = AUTHORIZED_AT,
    authorization_ref: str = AUTH_REF,
    allocated_at: str | None = None,
    transaction_id: str | None = None,
) -> tuple[dict[str, Any], dict[str, Any]]:
    if len(incidents) != EXPECTED_INCIDENTS:
        raise AllocationError(f"pinned incident snapshot must contain {EXPECTED_INCIDENTS} incidents")
    incident_ids = verify_incident_ids(
        _incident_skeleton_from_allocated(incident_manifest), incident_manifest
    )
    if incident_ids["state"] != "PASS":
        raise AllocationError("incident ID manifest failed verification: " + "; ".join(incident_ids["issues"]))
    incident_id_map = {
        row["legacy_incident_id"]: row["target_incident_entity_id"]
        for row in incident_manifest["rows"]
    }

    expected_source_rows = []
    expected_revision_rows = []
    source_urls: list[str] = []
    for incident_ordinal, incident in enumerate(incidents):
        legacy_incident_id = incident.get("incident_id")
        if not isinstance(legacy_incident_id, str) or not legacy_incident_id:
            raise AllocationError(f"incident {incident_ordinal} has no exact legacy incident ID")
        if legacy_incident_id not in incident_id_map:
            raise AllocationError(f"incident {legacy_incident_id!r} is missing from allocated incident crosswalk")
        for source_ordinal, source in enumerate(incident.get("sources") or []):
            if not isinstance(source, dict):
                raise AllocationError(f"source {incident_ordinal}/{source_ordinal} is not an object")
            legacy_source_id = source.get("source_id")
            if not isinstance(legacy_source_id, str) or not legacy_source_id:
                raise AllocationError(f"source {incident_ordinal}/{source_ordinal} has no source_id")
            if isinstance(source.get("url"), str) and source["url"]:
                source_urls.append(source["url"])
            expected_source_rows.append({
                "source_record_ordinal": len(expected_source_rows),
                "incident_record_ordinal": incident_ordinal,
                "source_array_ordinal": source_ordinal,
                "legacy_incident_id": legacy_incident_id,
                "legacy_source_id": legacy_source_id,
                "legacy_field_path": f"/sources/{source_ordinal}/source_id",
                "target_source_id": None,
                "allocation_status": "PENDING_SEPARATE_AUTHORIZATION",
            })
        for revision_ordinal, revision in enumerate(incident.get("revision_history") or []):
            if not isinstance(revision, dict):
                raise AllocationError(f"revision {incident_ordinal}/{revision_ordinal} is not an object")
            legacy_revision_id = revision.get("revision_id")
            if not isinstance(legacy_revision_id, str) or not legacy_revision_id:
                raise AllocationError(f"revision {incident_ordinal}/{revision_ordinal} has no revision_id")
            expected_revision_rows.append({
                "revision_record_ordinal": len(expected_revision_rows),
                "incident_record_ordinal": incident_ordinal,
                "revision_array_ordinal": revision_ordinal,
                "legacy_incident_id": legacy_incident_id,
                "legacy_revision_id": legacy_revision_id,
                "legacy_field_path": f"/revision_history/{revision_ordinal}/revision_id",
            })

    if len(expected_source_rows) != EXPECTED_SOURCES:
        raise AllocationError(f"expected {EXPECTED_SOURCES} source objects, got {len(expected_source_rows)}")
    if len({row["legacy_source_id"] for row in expected_source_rows}) != EXPECTED_SOURCES:
        raise AllocationError("legacy source IDs must be unique; URL deduplication is prohibited")
    reused_urls = sum(1 for count in Counter(source_urls).values() if count > 1)
    if reused_urls != EXPECTED_REUSED_URL_VALUES:
        raise AllocationError(f"expected {EXPECTED_REUSED_URL_VALUES} reused URL values, got {reused_urls}")
    if len(expected_revision_rows) != EXPECTED_REVISIONS:
        raise AllocationError(f"expected {EXPECTED_REVISIONS} revision rows, got {len(expected_revision_rows)}")
    revision_pairs = [(r["legacy_incident_id"], r["legacy_revision_id"]) for r in expected_revision_rows]
    if len(set(revision_pairs)) != EXPECTED_REVISIONS:
        raise AllocationError("legacy incident/revision identity pairs must be unique")

    skeleton_rows = source_skeleton.get("rows")
    if skeleton_rows != expected_source_rows:
        raise AllocationError("source skeleton does not exactly match the pinned source snapshot/order")
    if source_skeleton.get("source_pin", {}).get("commit") != SOURCE_COMMIT:
        raise AllocationError("source skeleton commit does not match the approved pinned source")
    if source_skeleton.get("source_pin", {}).get("blob_sha") != SOURCE_BLOB_SHA1:
        raise AllocationError("source skeleton blob does not match the approved pinned source")
    if source_skeleton.get("status") != "PROPOSED_NOT_ALLOCATED" or source_skeleton.get("target_source_ids_allocated") != 0:
        raise AllocationError("source skeleton must remain the original unallocated skeleton")

    if authorized_by != AUTHORIZED_BY or authorized_at != AUTHORIZED_AT or authorization_ref != AUTH_REF:
        raise AllocationError("authorization details do not match the exact maintainer approval")
    if not isinstance(allocated_at, str):
        allocated_at = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    try:
        parsed = datetime.fromisoformat(allocated_at.replace("Z", "+00:00"))
        if parsed.tzinfo is None or parsed.utcoffset() is None:
            raise ValueError("timezone missing")
    except ValueError as exc:
        raise AllocationError("allocated_at must be timezone-aware ISO-8601") from exc
    transaction_id = transaction_id or "alloc_" + str(uuid.uuid4())
    if not transaction_id.startswith("alloc_"):
        raise AllocationError("transaction ID must use alloc_ prefix")

    source_rows = []
    for row in expected_source_rows:
        out = dict(row)
        out["target_source_id"] = derive_source_id(row["legacy_source_id"])
        out["target_incident_entity_id"] = incident_id_map[row["legacy_incident_id"]]
        out["allocation_status"] = "ALLOCATED"
        source_rows.append(out)
    source_ids = [row["target_source_id"] for row in source_rows]
    if len(set(source_ids)) != EXPECTED_SOURCES:
        raise AllocationError("deterministic source ID collision detected")

    revision_rows = []
    for row in expected_revision_rows:
        out = dict(row)
        out["target_revision_annotation_id"] = derive_revision_annotation_id(
            row["legacy_incident_id"], row["legacy_revision_id"]
        )
        out["target_incident_entity_id"] = incident_id_map[row["legacy_incident_id"]]
        out["allocation_status"] = "ALLOCATED"
        revision_rows.append(out)
    revision_ids = [row["target_revision_annotation_id"] for row in revision_rows]
    if len(set(revision_ids)) != EXPECTED_REVISIONS:
        raise AllocationError("deterministic revision annotation ID collision detected")

    common_metadata = {
        "allocation_transaction_id": transaction_id,
        "allocated_at": allocated_at,
        "authorization_ref": authorization_ref,
        "authorized_by": authorized_by,
        "authorized_at": authorized_at,
        "replay_rule": "reuse these exact committed manifests; never regenerate assigned identities",
        "atomicity": "source and revision identity manifests are committed together; partial commit is invalid",
        "source_version_records_created": 0,
        "claim_source_links_created": 0,
        "target_records_generated": False,
        "production_data_mutated": False,
    }
    source_manifest = {
        "manifest_id": "p1-v2-source-identity-crosswalk",
        "manifest_version": "1.0.0-allocated",
        "status": "ALLOCATED",
        "execution_status": "IDENTITY_ALLOCATED_ONLY",
        "architecture": "one_v2_source_identity_candidate_per_legacy_source_object",
        "identity_key_policy": "exact_legacy_source_id_string",
        "namespace": SOURCE_NAMESPACE,
        "target_id_allocation_authorized": True,
        "source_pin": dict(source_skeleton["source_pin"]),
        "source_incident_count": EXPECTED_INCIDENTS,
        "source_record_count": EXPECTED_SOURCES,
        "unique_legacy_source_id_count": EXPECTED_SOURCES,
        "url_values_reused_by_multiple_source_objects": EXPECTED_REUSED_URL_VALUES,
        "url_based_deduplication_authorized": False,
        "target_source_ids_allocated": EXPECTED_SOURCES,
        "allocation_metadata": {**common_metadata, "allocation_kind": "source_identity_uuidv5"},
        "rows": source_rows,
    }
    revision_manifest = {
        "manifest_id": "p1-v2-revision-annotation-identity-crosswalk",
        "manifest_version": "1.0.0-allocated",
        "status": "ALLOCATED",
        "execution_status": "IDENTITY_ALLOCATED_ONLY",
        "identity_key_policy": "compact_ordered_utf8_json_pair_legacy_incident_id_legacy_revision_id",
        "namespace": REVISION_NAMESPACE,
        "source_pin": {
            "repository": "abdymok/40",
            "path": SOURCE_PATH,
            "commit": SOURCE_COMMIT,
            "blob_sha": SOURCE_BLOB_SHA1,
            "byte_sha256": SOURCE_BYTE_SHA256,
        },
        "revision_record_count": EXPECTED_REVISIONS,
        "unique_legacy_revision_pair_count": EXPECTED_REVISIONS,
        "target_revision_annotation_ids_allocated": EXPECTED_REVISIONS,
        "allocation_metadata": {**common_metadata, "allocation_kind": "revision_annotation_identity_uuidv5"},
        "rows": revision_rows,
    }
    return source_manifest, revision_manifest


def _incident_skeleton_from_allocated(allocated: dict[str, Any]) -> dict[str, Any]:
    rows = []
    for row in allocated.get("rows", []):
        base = dict(row)
        base["target_incident_entity_id"] = None
        base["allocation_status"] = "PENDING_SEPARATE_AUTHORIZATION"
        rows.append(base)
    return {
        "source_pin": allocated.get("source_pin"),
        "status": "PROPOSED_NOT_ALLOCATED",
        "target_incident_ids_allocated": 0,
        "rows": rows,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--source-skeleton", type=Path, default=Path(
        "fatality-ledger/p1-audit/SOURCE-IDENTITY-CROSSWALK-SKELETON-2026-12-22.json"))
    parser.add_argument("--incident-manifest", type=Path, default=Path(
        "fatality-ledger/p1-audit/INCIDENT-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json"))
    parser.add_argument("--source-output", type=Path, required=True)
    parser.add_argument("--revision-output", type=Path, required=True)
    args = parser.parse_args()

    repo_root = args.repo_root.resolve()
    raw = git_show(repo_root, SOURCE_COMMIT, SOURCE_PATH)
    if hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() != SOURCE_BLOB_SHA1:
        raise AllocationError("pinned source blob SHA-1 mismatch")
    if hashlib.sha256(raw).hexdigest() != SOURCE_BYTE_SHA256:
        raise AllocationError("pinned source byte SHA-256 mismatch")
    incidents = json.loads(raw.decode("utf-8"))
    skeleton = json.loads(args.source_skeleton.read_text(encoding="utf-8"))
    incident_manifest = json.loads(args.incident_manifest.read_text(encoding="utf-8"))
    source_manifest, revision_manifest = build_manifests(incidents, skeleton, incident_manifest)
    for path in (args.source_output, args.revision_output):
        if path.exists():
            raise AllocationError(f"refusing to overwrite existing output: {path}")
        path.parent.mkdir(parents=True, exist_ok=True)
    args.source_output.write_text(json.dumps(source_manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    args.revision_output.write_text(json.dumps(revision_manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "state": "PASS",
        "source_ids_allocated": len(source_manifest["rows"]),
        "revision_annotation_ids_allocated": len(revision_manifest["rows"]),
        "source_unique_ids": len({r["target_source_id"] for r in source_manifest["rows"]}),
        "revision_unique_ids": len({r["target_revision_annotation_id"] for r in revision_manifest["rows"]}),
        "source_versions_created": 0,
        "claim_source_links_created": 0,
        "target_records_generated": False,
        "production_data_mutated": False,
    }, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AllocationError as exc:
        raise SystemExit(json.dumps({"state": "FAIL_CLOSED", "error": str(exc)}))
