#!/usr/bin/env python3
"""Allocate UUIDv4 identities for the two approved legacy_mapping occurrence families."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import uuid
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

SOURCE_COMMIT = "e2b1390884c56db3f3708ede7a8ff8482d1af8f6"
SOURCE_PATH = "fatality-ledger/incidents.json"
SOURCE_BLOB_SHA1 = "d3d14459599ef778f5c869629a47695444918567"
SOURCE_BYTE_SHA256 = "64ad1cae0df7fb7136275b8ba65820676474d9630fb67e62b3989c3d3ae763ba"
AUTH_REF = "https://github.com/abdymok/40/pull/384#issuecomment-7950423887"
AUTHORIZED_BY = "abdymok"
AUTHORIZED_AT = "2026-12-22T12:14:04Z"
EXPECTED_COUNT = 1732
MAPPING_IDS = ("LMAP-043", "LMAP-046")
FIELDS = { "LMAP-043": "/notes", "LMAP-046": "/source_id" }
ID_PATTERN = re.compile(r"^lmap_[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$")


class AllocationError(ValueError):
    pass


def _git_show(root: Path, commit: str, path: str) -> bytes:
    p = subprocess.run(["git", "-C", str(root), "show", f"{commit}:{path}"],
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False)
    if p.returncode:
        raise AllocationError(p.stderr.decode("utf-8", errors="replace"))
    return p.stdout


def build_manifest(
    incidents: list[dict[str, Any]],
    plan: dict[str, Any],
    source_manifest: dict[str, Any],
    *,
    authorized_by: str = AUTHORIZED_BY,
    authorized_at: str = AUTHORIZED_AT,
    authorization_ref: str = AUTH_REF,
    allocated_at: str | None = None,
) -> dict[str, Any]:
    if authorized_by != AUTHORIZED_BY or authorized_at != AUTHORIZED_AT or authorization_ref != AUTH_REF:
        raise AllocationError("authorization details do not match the exact maintainer approval")
    if len(incidents) != 291:
        raise AllocationError("pinned source must contain exactly 291 incident records")
    if source_manifest.get("status") != "ALLOCATED" or len(source_manifest.get("rows", [])) != 866:
        raise AllocationError("source identity manifest must contain all 866 allocated source IDs")
    source_rows = source_manifest["rows"]
    source_map = {}
    for row in source_rows:
        key = row.get("legacy_source_id")
        if not isinstance(key, str) or not key or key in source_map:
            raise AllocationError("source identity manifest has missing or duplicate legacy source IDs")
        if not isinstance(row.get("target_source_id"), str) or not row["target_source_id"].startswith("src_"):
            raise AllocationError("every source must have an allocated src_ identity")
        source_map[key] = row

    mapping_rows = {row.get("mapping_id"): row for row in plan.get("mappings", [])}
    for mapping_id in MAPPING_IDS:
        row = mapping_rows.get(mapping_id)
        if not row or row.get("mapping_role") != "field_capture" or row.get("projection_write_policy") != "CANONICAL_WRITE":
            raise AllocationError(f"{mapping_id} is not an approved canonical field writer")
        if row.get("candidate_target_record_family") != "legacy_mapping":
            raise AllocationError(f"{mapping_id} must target legacy_mapping")
        if row.get("source_pointer_template") != FIELDS[mapping_id]:
            raise AllocationError(f"{mapping_id} source path differs from the approved mapping")

    occurrences = []
    seen_keys = set()
    source_ordinal = 0
    for incident_ordinal, incident in enumerate(incidents):
        incident_id = incident.get("incident_id")
        for source_ordinal_in_incident, source in enumerate(incident.get("sources") or []):
            legacy_source_id = source.get("source_id")
            if legacy_source_id not in source_map:
                raise AllocationError(f"source {legacy_source_id!r} missing from allocated source identity manifest")
            source_identity = source_map[legacy_source_id]
            for mapping_id in MAPPING_IDS:
                field_path = FIELDS[mapping_id]
                if field_path[1:] not in source:
                    raise AllocationError(f"required mapping source field {field_path} is absent")
                key = (mapping_id, legacy_source_id, field_path)
                if key in seen_keys:
                    raise AllocationError(f"duplicate mapping occurrence key: {key!r}")
                seen_keys.add(key)
                occurrences.append({
                    "mapping_occurrence_ordinal": len(occurrences),
                    "canonical_mapping_plan_id": mapping_id,
                    "source_record_ordinal": source_ordinal,
                    "incident_record_ordinal": incident_ordinal,
                    "source_array_ordinal": source_ordinal_in_incident,
                    "legacy_incident_id": incident_id,
                    "target_incident_entity_id": source_identity["target_incident_entity_id"],
                    "legacy_source_id": legacy_source_id,
                    "target_source_id": source_identity["target_source_id"],
                    "source_field_path": field_path,
                    "target_legacy_mapping_id": "lmap_" + str(uuid.uuid4()),
                    "allocation_status": "ALLOCATED",
                })
            source_ordinal += 1

    if source_ordinal != 866 or len(occurrences) != EXPECTED_COUNT:
        raise AllocationError(f"expected 866 source objects and {EXPECTED_COUNT} mapping IDs")
    ids = [row["target_legacy_mapping_id"] for row in occurrences]
    if len(set(ids)) != EXPECTED_COUNT or not all(ID_PATTERN.fullmatch(x) for x in ids):
        raise AllocationError("legacy_mapping IDs must be 1,732 unique UUIDv4 identifiers")
    if len(seen_keys) != EXPECTED_COUNT:
        raise AllocationError("mapping occurrence keys must be unique")

    if not isinstance(allocated_at, str):
        allocated_at = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
    try:
        parsed = datetime.fromisoformat(allocated_at.replace("Z", "+00:00"))
        if parsed.tzinfo is None or parsed.utcoffset() is None:
            raise ValueError("timezone missing")
    except ValueError as exc:
        raise AllocationError("allocated_at must be timezone-aware ISO-8601") from exc

    return {
        "manifest_id": "p1-v2-legacy-mapping-identity-allocation",
        "manifest_version": "1.0.0-allocated",
        "status": "ALLOCATED",
        "execution_status": "IDENTITY_ALLOCATED_ONLY",
        "source_pin": {
            "repository": "abdymok/40",
            "path": SOURCE_PATH,
            "commit": SOURCE_COMMIT,
            "blob_sha": SOURCE_BLOB_SHA1,
            "byte_sha256": SOURCE_BYTE_SHA256,
        },
        "canonical_mapping_plan_ids": list(MAPPING_IDS),
        "source_record_count": 866,
        "mapping_occurrence_count": EXPECTED_COUNT,
        "unique_legacy_mapping_ids_allocated": EXPECTED_COUNT,
        "identity_policy": "one UUIDv4 lmap_ identity per exact (canonical_mapping_plan_id, legacy_source_id, source_field_path) tuple; immutable committed replay manifest",
        "allocation_metadata": {
            "allocation_transaction_id": "alloc_" + str(uuid.uuid4()),
            "allocated_at": allocated_at,
            "authorization_ref": authorization_ref,
            "authorized_by": authorized_by,
            "authorized_at": authorized_at,
            "allocator": "Python uuid.uuid4",
            "allocator_version": "0.1.0",
            "replay_rule": "reuse this exact committed manifest; never regenerate assigned IDs",
            "atomicity": "all-or-nothing; partial allocation is invalid",
            "legacy_mapping_records_created": 0,
            "target_records_generated": False,
            "production_data_mutated": False,
        },
        "rows": occurrences,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo-root", type=Path, default=Path("."))
    parser.add_argument("--plan", type=Path, default=Path(
        "fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json"))
    parser.add_argument("--source-manifest", type=Path, default=Path(
        "fatality-ledger/p1-audit/SOURCE-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json"))
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    root = args.repo_root.resolve()
    raw = _git_show(root, SOURCE_COMMIT, SOURCE_PATH)
    if hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest() != SOURCE_BLOB_SHA1:
        raise AllocationError("pinned source blob SHA-1 mismatch")
    if hashlib.sha256(raw).hexdigest() != SOURCE_BYTE_SHA256:
        raise AllocationError("pinned source byte SHA-256 mismatch")
    incidents = json.loads(raw.decode("utf-8"))
    plan = json.loads(args.plan.read_text(encoding="utf-8"))
    source_manifest = json.loads(args.source_manifest.read_text(encoding="utf-8"))
    manifest = build_manifest(incidents, plan, source_manifest)
    if args.output.exists():
        raise AllocationError(f"refusing to overwrite existing output: {args.output}")
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({
        "state": "PASS",
        "mapping_occurrences": len(manifest["rows"]),
        "unique_legacy_mapping_ids": len({r["target_legacy_mapping_id"] for r in manifest["rows"]}),
        "legacy_mapping_records_created": 0,
        "target_records_generated": False,
        "production_data_mutated": False,
    }, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AllocationError as exc:
        raise SystemExit(json.dumps({"state": "FAIL_CLOSED", "error": str(exc)}))
