#!/usr/bin/env python3
"""Validate the committed, all-or-nothing P1 v2 incident-ID allocation manifest."""
from __future__ import annotations

import re
from datetime import datetime
from typing import Any

EXPECTED_COUNT = 291
EXPECTED_SOURCE_PIN = {
    "repository": "abdymok/40",
    "commit": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
    "path": "fatality-ledger/incidents.json",
    "blob_sha": "d3d14459599ef778f5c869629a47695444918567",
    "identity_field_path": "/incident_id",
}
EXPECTED_AUTH_REF = "https://github.com/abdymok/40/pull/384#issuecomment-7950011818"
EXPECTED_AUTHORIZED_BY = "abdymok"
EXPECTED_AUTHORIZED_AT = "2026-12-22T12:01:12Z"
POLICY_ID = "P1-V2-INCIDENT-TARGET-ID-ALLOCATION-POLICY-2026-12-22"
ID_PATTERN = re.compile(r"^inc_[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$")
TX_PATTERN = re.compile(r"^alloc_[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$")


def verify(skeleton: dict[str, Any], allocated: dict[str, Any]) -> dict[str, Any]:
    issues: list[str] = []
    if skeleton.get("source_pin") != EXPECTED_SOURCE_PIN:
        issues.append("skeleton source pin differs from the approved immutable source")
    if allocated.get("source_pin") != EXPECTED_SOURCE_PIN:
        issues.append("allocated manifest source pin differs from the approved immutable source")
    if skeleton.get("status") != "PROPOSED_NOT_ALLOCATED":
        issues.append("source skeleton must remain the original unallocated skeleton")
    if skeleton.get("target_incident_ids_allocated") != 0:
        issues.append("source skeleton must retain zero allocated IDs")
    if allocated.get("status") != "ALLOCATED":
        issues.append("allocated manifest must have ALLOCATED status")
    if allocated.get("target_id_allocation_authorized") is not True:
        issues.append("allocated manifest must record explicit authorization")
    if allocated.get("source_record_count") != EXPECTED_COUNT:
        issues.append("allocated manifest source_record_count must equal 291")
    if allocated.get("unique_legacy_identity_count") != EXPECTED_COUNT:
        issues.append("allocated manifest unique_legacy_identity_count must equal 291")
    if allocated.get("target_incident_ids_allocated") != EXPECTED_COUNT:
        issues.append("allocated manifest must declare exactly 291 allocated IDs")

    base_rows = skeleton.get("rows")
    out_rows = allocated.get("rows")
    if not isinstance(base_rows, list) or len(base_rows) != EXPECTED_COUNT:
        issues.append("skeleton must contain exactly 291 rows")
        base_rows = base_rows if isinstance(base_rows, list) else []
    if not isinstance(out_rows, list) or len(out_rows) != EXPECTED_COUNT:
        issues.append("allocated manifest must contain exactly 291 rows")
        out_rows = out_rows if isinstance(out_rows, list) else []

    ids: list[str] = []
    if len(base_rows) == len(out_rows) == EXPECTED_COUNT:
        for index, (base, row) in enumerate(zip(base_rows, out_rows, strict=True)):
            if not isinstance(base, dict) or not isinstance(row, dict):
                issues.append(f"row {index} must be an object")
                continue
            target_id = row.get("target_incident_entity_id")
            if not isinstance(target_id, str) or not ID_PATTERN.fullmatch(target_id):
                issues.append(f"row {index} target ID is not a valid inc_ UUIDv4")
            else:
                ids.append(target_id)
            expected = dict(base)
            expected["target_incident_entity_id"] = target_id
            expected["allocation_status"] = "ALLOCATED"
            if row != expected:
                issues.append(f"row {index} changed source identity/order or fields beyond the allocated ID/status")
            if row.get("source_record_ordinal") != index:
                issues.append(f"row {index} source ordinal is not preserved")
            if row.get("legacy_incident_id") != base.get("legacy_incident_id"):
                issues.append(f"row {index} legacy incident identity changed")
    if len(ids) != EXPECTED_COUNT or len(set(ids)) != EXPECTED_COUNT:
        issues.append("all 291 target incident IDs must be present and unique")
    if any(row.get("allocation_status") != "PENDING_SEPARATE_AUTHORIZATION" or row.get("target_incident_entity_id") is not None for row in base_rows if isinstance(row, dict)):
        issues.append("source skeleton rows must remain unallocated and unchanged")

    metadata = allocated.get("allocation_metadata")
    if not isinstance(metadata, dict):
        issues.append("allocation transaction metadata is required")
    else:
        if metadata.get("policy_id") != POLICY_ID:
            issues.append("allocation policy ID mismatch")
        if metadata.get("allocator") != "Python uuid.uuid4" or metadata.get("allocator_version") != "0.1.0":
            issues.append("allocation must identify the approved UUIDv4 allocator")
        if not isinstance(metadata.get("allocation_transaction_id"), str) or not TX_PATTERN.fullmatch(metadata["allocation_transaction_id"]):
            issues.append("allocation transaction ID must be a UUIDv4 alloc_ identifier")
        if metadata.get("allocation_count") != EXPECTED_COUNT:
            issues.append("allocation transaction count must equal 291")
        if metadata.get("authorization_ref") != EXPECTED_AUTH_REF:
            issues.append("authorization reference must point to the exact maintainer approval comment")
        if metadata.get("authorized_by") != EXPECTED_AUTHORIZED_BY:
            issues.append("authorized_by must match the authenticated maintainer who approved the action")
        if metadata.get("authorized_at") != EXPECTED_AUTHORIZED_AT:
            issues.append("authorization timestamp must match the approval comment timestamp")
        if metadata.get("replay_rule") != "reuse this exact committed manifest; never regenerate assigned IDs":
            issues.append("immutable replay rule is missing")
        if metadata.get("atomicity") != "all-or-nothing; partial allocation is invalid":
            issues.append("all-or-nothing allocation rule is missing")
        try:
            parsed = datetime.fromisoformat(str(metadata.get("allocated_at", "")).replace("Z", "+00:00"))
            if parsed.tzinfo is None or parsed.utcoffset() is None:
                raise ValueError("timezone missing")
        except ValueError:
            issues.append("allocated_at must be timezone-aware ISO-8601")

    forbidden = {"D", "A", "P", "documented_deaths_delta", "additional_deaths_delta", "public_minimum_delta"}
    if forbidden.intersection(allocated):
        issues.append("allocation manifest must not carry or mutate D/A/P measures")

    return {
        "runner": "p1-v2-incident-id-allocation-manifest",
        "state": "PASS" if not issues else "FAIL",
        "skeleton_rows": len(base_rows),
        "allocated_rows": len(out_rows),
        "unique_valid_incident_ids": len(set(ids)),
        "target_records_generated": False,
        "canonical_ledger_mutated": False,
        "issue_count": len(issues),
        "issues": issues,
    }


def main() -> int:
    import argparse
    import json
    from pathlib import Path

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--skeleton", type=Path, default=Path(
        "fatality-ledger/p1-audit/INCIDENT-IDENTITY-CROSSWALK-SKELETON-2026-12-22.json"))
    parser.add_argument("--allocated", type=Path, default=Path(
        "fatality-ledger/p1-audit/INCIDENT-IDENTITY-CROSSWALK-ALLOCATED-2026-12-22.json"))
    args = parser.parse_args()
    result = verify(json.loads(args.skeleton.read_text(encoding="utf-8")),
                    json.loads(args.allocated.read_text(encoding="utf-8")))
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["state"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
