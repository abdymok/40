#!/usr/bin/env python3
"""Validate the proposal-only incident identity crosswalk skeleton."""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

DEFAULT_MANIFEST = Path(
    "fatality-ledger/p1-audit/INCIDENT-IDENTITY-CROSSWALK-SKELETON-2026-12-22.json"
)


def evaluate(manifest: dict[str, Any]) -> dict[str, Any]:
    issues: list[str] = []
    pin = manifest.get("source_pin")
    if not isinstance(pin, dict):
        pin = {}
        issues.append("source_pin must be an object")
    expected_pin = {
        "repository": "abdymok/40",
        "path": "fatality-ledger/incidents.json",
        "identity_field_path": "/incident_id",
    }
    for key, expected in expected_pin.items():
        if pin.get(key) != expected:
            issues.append(f"source_pin.{key} must equal {expected!r}")
    if not isinstance(pin.get("commit"), str) or not re.fullmatch(r"[0-9a-f]{40}", pin["commit"]):
        issues.append("source_pin.commit must be a full lowercase Git SHA")
    if not isinstance(pin.get("blob_sha"), str) or not re.fullmatch(r"[0-9a-f]{40}", pin["blob_sha"]):
        issues.append("source_pin.blob_sha must be a full lowercase Git blob SHA")

    if manifest.get("architecture") != "self_contained_incident_entity":
        issues.append("architecture must identify the approved self-contained incident entity")
    if manifest.get("target_id_allocation_authorized") is not False:
        issues.append("target ID allocation must remain explicitly unauthorized")
    if manifest.get("status") != "PROPOSED_NOT_ALLOCATED":
        issues.append("manifest status must remain PROPOSED_NOT_ALLOCATED")
    if manifest.get("execution_status") != "NOT_RUN":
        issues.append("manifest execution_status must remain NOT_RUN")

    rows = manifest.get("rows")
    if not isinstance(rows, list):
        rows = []
        issues.append("rows must be an array")
    if manifest.get("source_record_count") != len(rows):
        issues.append("source_record_count does not match row count")
    legacy_ids: list[str] = []
    target_ids: list[str] = []
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            issues.append(f"rows[{index}] must be an object")
            continue
        if row.get("source_record_ordinal") != index:
            issues.append(f"rows[{index}] must preserve contiguous source ordinal {index}")
        legacy_id = row.get("legacy_incident_id")
        if not isinstance(legacy_id, str) or not legacy_id.strip():
            issues.append(f"rows[{index}].legacy_incident_id must be non-empty")
        else:
            legacy_ids.append(legacy_id)
        if row.get("source_record_id") != legacy_id:
            issues.append(f"rows[{index}].source_record_id must preserve the exact legacy incident ID")
        if row.get("legacy_field_path") != "/incident_id":
            issues.append(f"rows[{index}].legacy_field_path must be /incident_id")
        if row.get("target_incident_entity_id") is not None:
            target_ids.append(str(row.get("target_incident_entity_id")))
            issues.append(f"rows[{index}] must not contain an allocated target incident ID")
        if row.get("allocation_status") != "PENDING_SEPARATE_AUTHORIZATION":
            issues.append(f"rows[{index}] must remain pending separate authorization")

    if len(set(legacy_ids)) != len(legacy_ids):
        issues.append("legacy_incident_id values must be unique")
    if manifest.get("unique_legacy_identity_count") != len(set(legacy_ids)):
        issues.append("unique_legacy_identity_count does not match the unique legacy IDs")
    if manifest.get("target_incident_ids_allocated") != len(target_ids):
        issues.append("target_incident_ids_allocated does not match target IDs present")
    if target_ids:
        issues.append("no target incident IDs may be allocated in this skeleton")

    return {
        "runner": "p1-v2-incident-identity-crosswalk-skeleton-integrity",
        "runner_version": "0.1.0-proposed",
        "state": "FAIL" if issues else "PASS",
        "row_count": len(rows),
        "unique_legacy_identity_count": len(set(legacy_ids)),
        "target_incident_ids_allocated": len(target_ids),
        "source_snapshot_reconciliation": "NOT_RUN",
        "target_id_allocation": "NOT_AUTHORIZED",
        "issues": issues,
        "read_only": True,
        "production_data_mutated": False,
    }


def run(path: Path = DEFAULT_MANIFEST) -> tuple[dict[str, Any], int]:
    manifest = json.loads(path.read_text(encoding="utf-8"))
    result = evaluate(manifest)
    result["manifest_path"] = str(path)
    return result, 0 if result["state"] == "PASS" else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    args = parser.parse_args()
    result, code = run(args.manifest)
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
