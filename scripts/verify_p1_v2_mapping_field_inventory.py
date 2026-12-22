#!/usr/bin/env python3
"""Verify a proposed mapping plan against the exact pinned legacy field census.

This checks field-template coverage and census provenance only. It does not
resolve target schemas, execute transformations, or generate v2 records.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path
from typing import Any


def verify(plan: Any, inventory: Any, inventory_bytes: bytes) -> dict[str, Any]:
    checks: list[dict[str, Any]] = []

    def check(name: str, passed: bool, expected: Any, actual: Any) -> None:
        checks.append({
            "check_id": name,
            "result": "PASS" if passed else "FAIL",
            "expected": expected,
            "actual": actual,
        })

    if not isinstance(plan, dict) or not isinstance(inventory, dict):
        check("INPUT_OBJECTS", False, "plan and inventory objects", "invalid input type")
        return {"state": "FAIL", "checks": checks, "blocking_failures": checks}

    source_pin = plan.get("source_pin") or {}
    inventory_meta = plan.get("source_field_inventory") or {}
    actual_digest = hashlib.sha256(inventory_bytes).hexdigest()
    expected_digest = inventory_meta.get("sha256")
    check("FIELD_CENSUS_BYTE_DIGEST", actual_digest == expected_digest,
          expected_digest, actual_digest)
    check("FIELD_CENSUS_SOURCE_COMMIT",
          inventory.get("source_commit") == source_pin.get("commit"),
          source_pin.get("commit"), inventory.get("source_commit"))
    check("FIELD_CENSUS_SOURCE_PATH",
          inventory.get("source_file") == source_pin.get("path"),
          source_pin.get("path"), inventory.get("source_file"))

    families = inventory.get("families")
    actual_templates: set[tuple[str, str]] = set()
    malformed: list[str] = []
    counts: dict[str, dict[str, int]] = {}
    if not isinstance(families, dict):
        malformed.append("families must be an object")
        families = {}
    for family, family_data in families.items():
        if not isinstance(family_data, dict) or not isinstance(family_data.get("fields"), list):
            malformed.append(f"{family}: fields must be an array")
            continue
        record_count = family_data.get("record_count")
        if type(record_count) is not int or record_count < 0:
            malformed.append(f"{family}: record_count must be a non-negative integer")
        counts[family] = {
            "record_count": record_count if type(record_count) is int else -1,
            "field_template_count": len(family_data["fields"]),
        }
        for field in family_data["fields"]:
            if not isinstance(field, dict):
                malformed.append(f"{family}: field inventory item must be an object")
                continue
            pointer = field.get("field_path_pattern")
            occurrences = field.get("occurrences")
            nulls = field.get("explicit_null_occurrences")
            types = field.get("value_types")
            if not isinstance(pointer, str) or not pointer.startswith("/"):
                malformed.append(f"{family}: invalid field_path_pattern {pointer!r}")
                continue
            if type(occurrences) is not int or occurrences < 0:
                malformed.append(f"{family}:{pointer}: invalid occurrence count")
            if type(nulls) is not int or nulls < 0 or (type(occurrences) is int and nulls > occurrences):
                malformed.append(f"{family}:{pointer}: invalid explicit-null count")
            if not isinstance(types, dict) or any(type(v) is not int or v < 0 for v in types.values()):
                malformed.append(f"{family}:{pointer}: invalid value_types census")
            elif type(occurrences) is int and sum(types.values()) != occurrences:
                malformed.append(f"{family}:{pointer}: value_types do not sum to occurrences")
            key = (family, pointer)
            if key in actual_templates:
                malformed.append(f"{family}:{pointer}: duplicate field template")
            actual_templates.add(key)

    declared = plan.get("source_field_templates")
    declared_templates: set[tuple[str, str]] = set()
    if not isinstance(declared, list):
        malformed.append("plan source_field_templates must be an array")
        declared = []
    for item in declared:
        if not isinstance(item, dict):
            malformed.append("plan source_field_templates contains a non-object")
            continue
        family, pointer = item.get("source_record_family"), item.get("source_pointer_template")
        if not isinstance(family, str) or not isinstance(pointer, str):
            malformed.append("plan source_field_templates contains a missing family or pointer")
            continue
        key = (family, pointer)
        if key in declared_templates:
            malformed.append(f"plan repeats field template {family}:{pointer}")
        declared_templates.add(key)

    mapping_templates: set[tuple[str, str]] = set()
    for row in plan.get("mappings", []) if isinstance(plan.get("mappings"), list) else []:
        if isinstance(row, dict):
            family, pointer = row.get("source_record_family"), row.get("source_pointer_template")
            if isinstance(family, str) and isinstance(pointer, str):
                mapping_templates.add((family, pointer))

    check("FIELD_CENSUS_STRUCTURE", not malformed, "well-formed, internally consistent census", malformed)
    check("PLAN_TEMPLATE_INVENTORY_MATCH",
          declared_templates == actual_templates,
          len(actual_templates),
          {"plan": len(declared_templates),
           "missing_from_plan": sorted(f"{f}:{p}" for f, p in actual_templates - declared_templates),
           "not_in_census": sorted(f"{f}:{p}" for f, p in declared_templates - actual_templates)})
    check("MAPPING_ROWS_COVER_CENSUS",
          mapping_templates == actual_templates,
          len(actual_templates),
          {"mapping_rows": len(mapping_templates),
           "missing_from_mapping": sorted(f"{f}:{p}" for f, p in actual_templates - mapping_templates),
           "outside_census": sorted(f"{f}:{p}" for f, p in mapping_templates - actual_templates)})
    check("DECLARED_TEMPLATE_COUNT",
          inventory_meta.get("field_template_count") == len(actual_templates),
          len(actual_templates), inventory_meta.get("field_template_count"))
    check("EXPECTED_SOURCE_FAMILIES",
          set(families) == {"incident", "revision", "source"},
          ["incident", "revision", "source"], sorted(families))
    check("NO_RAW_SOURCE_VALUES",
          not any("raw_value" in str(key).lower() or key == "value" for key in inventory.keys()),
          "field census only; no raw source values", "no top-level raw value field")

    failures = [item for item in checks if item["result"] != "PASS"]
    return {
        "runner": "p1-v2-mapping-field-inventory-verifier",
        "runner_version": "0.1.0-proposed",
        "state": "PASS" if not failures else "FAIL",
        "source_commit": source_pin.get("commit"),
        "source_file": source_pin.get("path"),
        "field_template_count": len(actual_templates),
        "mapping_row_count": len(mapping_templates),
        "family_counts": counts,
        "checks": checks,
        "blocking_failures": failures,
        "mapping_execution": "NOT_RUN",
        "target_generation_authorized": False,
        "read_only": True,
        "production_data_mutated": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, required=True)
    parser.add_argument("--field-inventory", type=Path, required=True)
    args = parser.parse_args()
    plan_bytes = args.plan.read_bytes()
    inventory_bytes = args.field_inventory.read_bytes()
    plan = json.loads(plan_bytes.decode("utf-8"))
    inventory = json.loads(inventory_bytes.decode("utf-8"))
    result = verify(plan, inventory, inventory_bytes)
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0 if result["state"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
