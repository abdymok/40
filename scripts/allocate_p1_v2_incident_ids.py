#!/usr/bin/env python3
"""Fail-closed allocator for the approved P1 v2 incident-ID policy.

Default execution is a read-only readiness check. Real allocation requires an
explicit authorization flag and produces a new manifest; it never overwrites
the approved skeleton or the canonical ledger.
"""
from __future__ import annotations

import argparse
import copy
import json
import os
import re
import sys
import tempfile
import uuid
from datetime import datetime
from pathlib import Path
from typing import Any, Callable

DEFAULT_MANIFEST = Path(
    "fatality-ledger/p1-audit/INCIDENT-IDENTITY-CROSSWALK-SKELETON-2026-12-22.json"
)
EXPECTED_SOURCE_COMMIT = "e2b1390884c56db3f3708ede7a8ff8482d1af8f6"
EXPECTED_SOURCE_BLOB = "d3d14459599ef778f5c869629a47695444918567"
EXPECTED_COUNT = 291
POLICY_ID = "P1-V2-INCIDENT-TARGET-ID-ALLOCATION-POLICY-2026-12-22"
UUID_PATTERN = re.compile(r"^inc_[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$")


class AllocationError(ValueError):
    """Allocation must stop without emitting a partial manifest."""


def validate_skeleton(manifest: dict[str, Any]) -> dict[str, Any]:
    issues: list[str] = []
    pin = manifest.get("source_pin") or {}
    if pin.get("repository") != "abdymok/40":
        issues.append("unexpected source repository")
    if pin.get("commit") != EXPECTED_SOURCE_COMMIT:
        issues.append("source commit does not match the approved immutable pin")
    if pin.get("path") != "fatality-ledger/incidents.json":
        issues.append("source file path does not match the approved pin")
    if pin.get("blob_sha") != EXPECTED_SOURCE_BLOB:
        issues.append("source file blob does not match the approved immutable pin")
    if pin.get("identity_field_path") != "/incident_id":
        issues.append("legacy identity field must be /incident_id")
    rows = manifest.get("rows")
    if not isinstance(rows, list) or len(rows) != EXPECTED_COUNT:
        issues.append(f"crosswalk must contain exactly {EXPECTED_COUNT} rows")
        rows = rows if isinstance(rows, list) else []
    legacy_ids = [row.get("legacy_incident_id") for row in rows if isinstance(row, dict)]
    if len(legacy_ids) != len(rows) or any(not isinstance(x, str) or not x for x in legacy_ids):
        issues.append("every crosswalk row must contain a non-empty legacy incident ID")
    if len(set(legacy_ids)) != len(legacy_ids):
        issues.append("legacy incident IDs must be unique")
    for ordinal, row in enumerate(rows):
        if not isinstance(row, dict):
            continue
        if row.get("source_record_ordinal") != ordinal:
            issues.append(f"source_record_ordinal must be contiguous and equal to row position {ordinal}")
        if row.get("source_record_id") != row.get("legacy_incident_id"):
            issues.append(f"source_record_id must exactly equal legacy_incident_id at row {ordinal}")
        if row.get("legacy_field_path") != "/incident_id":
            issues.append(f"legacy_field_path must be /incident_id at row {ordinal}")
    if manifest.get("source_record_count") != EXPECTED_COUNT:
        issues.append("source_record_count must equal the pinned 291-row census")
    if manifest.get("unique_legacy_identity_count") != EXPECTED_COUNT:
        issues.append("unique_legacy_identity_count must equal 291")
    allocated = [row.get("target_incident_entity_id") for row in rows]
    allocated_count = sum(value is not None for value in allocated)
    if manifest.get("target_incident_ids_allocated") != allocated_count:
        issues.append("target_incident_ids_allocated does not match row contents")
    if allocated_count == 0:
        if manifest.get("status") != "PROPOSED_NOT_ALLOCATED":
            issues.append("unallocated manifest must remain PROPOSED_NOT_ALLOCATED")
        if manifest.get("target_id_allocation_authorized") is not False:
            issues.append("unallocated manifest must not claim allocation authorization")
        if any(row.get("allocation_status") != "PENDING_SEPARATE_AUTHORIZATION" for row in rows):
            issues.append("unallocated rows must remain pending separate authorization")
    elif allocated_count == EXPECTED_COUNT:
        if manifest.get("status") != "ALLOCATED":
            issues.append("fully allocated manifest must have ALLOCATED status")
        if manifest.get("target_id_allocation_authorized") is not True:
            issues.append("allocated manifest must record authorization")
        if any(not isinstance(value, str) or not UUID_PATTERN.fullmatch(value) for value in allocated):
            issues.append("every allocated ID must be a valid inc_ UUIDv4")
        if len(set(allocated)) != EXPECTED_COUNT:
            issues.append("allocated incident IDs must be unique")
        if any(row.get("allocation_status") != "ALLOCATED" for row in rows):
            issues.append("every allocated row must have ALLOCATED status")
        metadata = manifest.get("allocation_metadata")
        if not isinstance(metadata, dict):
            issues.append("allocated manifest must include allocation transaction metadata")
        else:
            transaction_id = metadata.get("allocation_transaction_id")
            if not isinstance(transaction_id, str) or not re.fullmatch(
                r"^alloc_[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}$",
                transaction_id,
            ):
                issues.append("allocation metadata must include a valid allocation_transaction_id")
            try:
                _parse_authorized_at(metadata.get("allocated_at", ""))
            except AllocationError:
                issues.append("allocation metadata must include timezone-aware allocated_at")
            if not isinstance(metadata.get("authorization_ref"), str) or not metadata["authorization_ref"].strip():
                issues.append("allocation metadata must retain authorization_ref")
            if not isinstance(metadata.get("authorized_by"), str) or not metadata["authorized_by"].strip():
                issues.append("allocation metadata must retain authorized_by")
            if not isinstance(metadata.get("authorized_at"), str) or not metadata["authorized_at"].strip():
                issues.append("allocation metadata must retain authorized_at")
    else:
        issues.append("partial allocation is forbidden; manifest must be all-null or all-allocated")
    if issues:
        raise AllocationError("; ".join(issues))
    return {
        "row_count": len(rows),
        "unique_legacy_identity_count": len(set(legacy_ids)),
        "target_incident_ids_allocated": allocated_count,
        "already_allocated": allocated_count == EXPECTED_COUNT,
    }


def _parse_authorized_at(value: str) -> str:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise AllocationError("authorized_at must be an ISO-8601 timestamp") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise AllocationError("authorized_at must include an explicit timezone")
    return parsed.isoformat().replace("+00:00", "Z")


def allocate_manifest(
    manifest: dict[str, Any],
    *,
    authorized: bool = False,
    authorization_ref: str | None = None,
    authorized_by: str | None = None,
    authorized_at: str | None = None,
    uuid_factory: Callable[[], uuid.UUID] = uuid.uuid4,
) -> dict[str, Any]:
    state = validate_skeleton(manifest)
    if state["already_allocated"]:
        # Replays reuse the committed allocation exactly; never call the generator.
        return copy.deepcopy(manifest)
    if not authorized:
        raise AllocationError("incident-ID allocation is not separately authorized")
    if not isinstance(authorization_ref, str) or not authorization_ref.strip():
        raise AllocationError("a durable authorization reference is required")
    if not isinstance(authorized_by, str) or not authorized_by.strip():
        raise AllocationError("authenticated authorizer identity is required")
    if not isinstance(authorized_at, str) or not authorized_at.strip():
        raise AllocationError("authorization timestamp is required")
    normalized_time = _parse_authorized_at(authorized_at)

    # Generate the complete set in memory first. No manifest mutation or file
    # write occurs unless all 291 IDs are valid UUIDv4 values and unique.
    generated: list[str] = []
    for _ in range(EXPECTED_COUNT):
        value = uuid_factory()
        if not isinstance(value, uuid.UUID) or value.version != 4:
            raise AllocationError("allocator must return UUIDv4 values only")
        generated.append("inc_" + str(value))
    if len(set(generated)) != EXPECTED_COUNT:
        raise AllocationError("UUIDv4 collision detected; aborting the entire allocation")

    result = copy.deepcopy(manifest)
    for row, incident_id in zip(result["rows"], generated, strict=True):
        row["target_incident_entity_id"] = incident_id
        row["allocation_status"] = "ALLOCATED"
    result["status"] = "ALLOCATED"
    result["target_id_allocation_authorized"] = True
    result["target_incident_ids_allocated"] = EXPECTED_COUNT
    result["allocation_metadata"] = {
        "policy_id": POLICY_ID,
        "allocator": "Python uuid.uuid4",
        "allocator_version": "0.1.0",
        "allocation_transaction_id": "alloc_" + str(uuid.uuid4()),
        "allocated_at": datetime.now().astimezone().isoformat(),
        "allocation_count": EXPECTED_COUNT,
        "authorization_ref": authorization_ref,
        "authorized_by": authorized_by,
        "authorized_at": normalized_time,
        "replay_rule": "reuse this exact committed manifest; never regenerate assigned IDs",
        "atomicity": "all-or-nothing; partial allocation is invalid",
    }
    validate_skeleton(result)
    return result


def write_new_manifest(path: Path, manifest: dict[str, Any], *, source_path: Path) -> None:
    if path.resolve() == source_path.resolve():
        raise AllocationError("allocator may not overwrite the approved skeleton")
    if path.exists():
        raise AllocationError("output manifest already exists; refusing overwrite")
    path.parent.mkdir(parents=True, exist_ok=True)
    payload = json.dumps(manifest, ensure_ascii=False, indent=2) + "\n"
    fd, temporary = tempfile.mkstemp(prefix=".incident-id-allocation-", dir=path.parent)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as handle:
            handle.write(payload)
            handle.flush()
            os.fsync(handle.fileno())
        # Hard-link creation is atomic and fails if the destination already exists.
        os.link(temporary, path)
    finally:
        if os.path.exists(temporary):
            os.unlink(temporary)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, default=DEFAULT_MANIFEST)
    parser.add_argument("--allocate", action="store_true",
                        help="allocate IDs only with the separate authorization fields")
    parser.add_argument("--authorization-ref")
    parser.add_argument("--authorized-by")
    parser.add_argument("--authorized-at")
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    manifest = json.loads(args.manifest.read_text(encoding="utf-8"))
    state = validate_skeleton(manifest)
    if not args.allocate:
        json.dump({
            "state": "READY_FOR_SEPARATE_AUTHORIZATION" if not state["already_allocated"] else "ALREADY_ALLOCATED_REUSE_MANIFEST",
            "crosswalk": state,
            "ids_generated": False,
            "target_records_generated": False,
            "canonical_data_mutated": False,
        }, sys.stdout, indent=2, sort_keys=True)
        sys.stdout.write("\n")
        return 0
    if args.output is None:
        raise AllocationError("--output is required for an authorized allocation")
    allocated = allocate_manifest(
        manifest, authorized=True, authorization_ref=args.authorization_ref,
        authorized_by=args.authorized_by, authorized_at=args.authorized_at,
    )
    write_new_manifest(args.output, allocated, source_path=args.manifest)
    json.dump({
        "state": "ALLOCATION_MANIFEST_PREPARED",
        "crosswalk": validate_skeleton(allocated),
        "output": str(args.output),
        "target_records_generated": False,
        "canonical_data_mutated": False,
    }, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except AllocationError as exc:
        print(json.dumps({"state": "FAIL_CLOSED", "error": str(exc)}), file=sys.stderr)
        raise SystemExit(2)
