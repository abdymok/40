#!/usr/bin/env python3
"""Validate the proposal-only source identity crosswalk against its exact pinned source."""
from __future__ import annotations
import argparse, hashlib, json, subprocess, sys
from pathlib import Path
from typing import Any

DEFAULT_MANIFEST = Path("fatality-ledger/p1-audit/SOURCE-IDENTITY-CROSSWALK-SKELETON-2026-12-22.json")
EXPECTED_COMMIT = "e2b1390884c56db3f3708ede7a8ff8482d1af8f6"
EXPECTED_PATH = "fatality-ledger/incidents.json"
EXPECTED_BLOB = "d3d14459599ef778f5c869629a47695444918567"
EXPECTED_BYTES_SHA256 = "64ad1cae0df7fb7136275b8ba65820676474d9630fb67e62b3989c3d3ae763ba"

def expected_rows(incidents: list[dict[str, Any]]) -> list[dict[str, Any]]:
    rows = []
    for incident_ordinal, incident in enumerate(incidents):
        for source_ordinal, source in enumerate(incident.get("sources") or []):
            rows.append({
                "source_record_ordinal": len(rows),
                "incident_record_ordinal": incident_ordinal,
                "source_array_ordinal": source_ordinal,
                "legacy_incident_id": incident.get("incident_id"),
                "legacy_source_id": source.get("source_id"),
                "legacy_field_path": f"/sources/{source_ordinal}/source_id",
                "target_source_id": None,
                "allocation_status": "PENDING_SEPARATE_AUTHORIZATION",
            })
    return rows

def evaluate(manifest: dict[str, Any]) -> dict[str, Any]:
    issues: list[str] = []
    pin = manifest.get("source_pin")
    if not isinstance(pin, dict):
        pin = {}
        issues.append("source_pin must be an object")
    expected_pin = {
        "repository": "abdymok/40", "path": EXPECTED_PATH, "commit": EXPECTED_COMMIT,
        "blob_sha": EXPECTED_BLOB, "byte_sha256": EXPECTED_BYTES_SHA256,
        "identity_field_path": "/sources/*/source_id",
    }
    for key, expected in expected_pin.items():
        if pin.get(key) != expected:
            issues.append(f"source_pin.{key} must equal {expected!r}")
    if manifest.get("architecture") != "one_v2_source_identity_candidate_per_legacy_source_object":
        issues.append("architecture must preserve one candidate per legacy source object")
    if manifest.get("identity_key_policy") != "exact_legacy_source_id_string":
        issues.append("identity_key_policy must use the exact legacy source ID string")
    if manifest.get("target_id_allocation_authorized") is not False:
        issues.append("target ID allocation must remain explicitly unauthorized")
    if manifest.get("status") != "PROPOSED_NOT_ALLOCATED":
        issues.append("manifest status must remain PROPOSED_NOT_ALLOCATED")
    if manifest.get("execution_status") != "NOT_RUN":
        issues.append("manifest execution_status must remain NOT_RUN")
    if manifest.get("url_based_deduplication_authorized") is not False:
        issues.append("URL-based deduplication must remain unauthorized")
    rows = manifest.get("rows")
    if not isinstance(rows, list):
        rows = []
        issues.append("rows must be an array")
    if manifest.get("source_record_count") != len(rows):
        issues.append("source_record_count does not match row count")
    if manifest.get("source_incident_count") != 291:
        issues.append("source_incident_count must equal the pinned 291 incident records")
    if manifest.get("url_values_reused_by_multiple_source_objects") != 57:
        issues.append("reused URL value count must equal the pinned 57-value census")
    legacy_ids, allocated = [], []
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            issues.append(f"rows[{index}] must be an object")
            continue
        if row.get("source_record_ordinal") != index:
            issues.append(f"rows[{index}] must preserve contiguous global source ordinal {index}")
        for key in ("incident_record_ordinal", "source_array_ordinal"):
            if not isinstance(row.get(key), int) or row[key] < 0:
                issues.append(f"rows[{index}].{key} must be a non-negative integer")
        legacy_id = row.get("legacy_source_id")
        if not isinstance(legacy_id, str) or not legacy_id.strip():
            issues.append(f"rows[{index}].legacy_source_id must be non-empty")
        else:
            legacy_ids.append(legacy_id)
        if not isinstance(row.get("legacy_incident_id"), str) or not row["legacy_incident_id"].strip():
            issues.append(f"rows[{index}].legacy_incident_id must be non-empty")
        expected_path = f"/sources/{row.get('source_array_ordinal')}/source_id"
        if row.get("legacy_field_path") != expected_path:
            issues.append(f"rows[{index}].legacy_field_path must match its source-array ordinal")
        if row.get("target_source_id") is not None:
            allocated.append(str(row.get("target_source_id")))
            issues.append(f"rows[{index}] must not contain an allocated target source ID")
        if row.get("allocation_status") != "PENDING_SEPARATE_AUTHORIZATION":
            issues.append(f"rows[{index}] must remain pending separate authorization")
    if len(set(legacy_ids)) != len(legacy_ids):
        issues.append("legacy_source_id values must be unique; do not merge or deduplicate source objects")
    if manifest.get("unique_legacy_source_id_count") != len(set(legacy_ids)):
        issues.append("unique_legacy_source_id_count does not match unique legacy source IDs")
    if manifest.get("target_source_ids_allocated") != len(allocated):
        issues.append("target_source_ids_allocated does not match target IDs present")
    if allocated:
        issues.append("no target source IDs may be allocated in this skeleton")
    return {"runner":"p1-v2-source-identity-crosswalk-skeleton-integrity","runner_version":"0.1.0-proposed","state":"FAIL" if issues else "PASS","row_count":len(rows),"unique_legacy_source_id_count":len(set(legacy_ids)),"target_source_ids_allocated":len(allocated),"source_snapshot_reconciliation":"NOT_RUN","target_id_allocation":"NOT_AUTHORIZED","issues":issues,"read_only":True,"production_data_mutated":False}

def run(path: Path = DEFAULT_MANIFEST) -> tuple[dict[str, Any], int]:
    manifest = json.loads(path.read_text(encoding="utf-8"))
    result = evaluate(manifest)
    if result["state"] == "PASS":
        pin = manifest["source_pin"]
        try:
            shown = subprocess.run(["git","show",f"{pin['commit']}:{pin['path']}"],check=True,capture_output=True).stdout
            blob = subprocess.run(["git","rev-parse",f"{pin['commit']}:{pin['path']}"],check=True,capture_output=True,text=True).stdout.strip()
        except subprocess.CalledProcessError:
            result["issues"].append("pinned source commit/blob is not available in this checkout; fetch the exact pinned commit before validation")
            result["source_snapshot_reconciliation"] = "FAIL"
            result["state"] = "FAIL"
            result["manifest_path"] = str(path)
            return result, 1
        digest = hashlib.sha256(shown).hexdigest()
        if blob != EXPECTED_BLOB:
            result["issues"].append("pinned Git blob SHA does not match the expected source blob")
        if digest != EXPECTED_BYTES_SHA256:
            result["issues"].append("pinned source byte SHA-256 does not match")
        incidents = json.loads(shown)
        derived = expected_rows(incidents)
        if derived != manifest["rows"]:
            result["issues"].append("crosswalk rows do not exactly reconcile to pinned source order and values")
        if len(incidents) != manifest["source_incident_count"]:
            result["issues"].append("pinned source incident count does not match manifest")
        if len(derived) != manifest["source_record_count"]:
            result["issues"].append("pinned source object count does not match manifest")
        result["source_snapshot_reconciliation"] = "PASS" if not result["issues"] else "FAIL"
        result["state"] = "FAIL" if result["issues"] else "PASS"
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
