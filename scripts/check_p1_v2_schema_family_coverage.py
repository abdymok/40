#!/usr/bin/env python3
"""Verify the proposed v2 family registry maps to actual schema branches."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

DEFAULT_REGISTRY = Path("fatality-ledger/config/p1-v2-record-family-schema-registry-0.1.0.json")
DEFAULT_SCHEMA_DIR = Path("fatality-ledger/schemas")


def _load_schema(schema_dir: Path, filename: str, cache: dict[str, dict[str, Any]]) -> dict[str, Any] | None:
    if Path(filename).name != filename:
        return None
    if filename not in cache:
        path = schema_dir / filename
        if not path.is_file():
            return None
        cache[filename] = json.loads(path.read_text(encoding="utf-8"))
    return cache[filename]


def _branch_exists(schema: dict[str, Any], entry: dict[str, Any]) -> bool:
    location = entry.get("location")
    name = entry.get("name")
    if location == "$defs":
        return isinstance(schema.get("$defs"), dict) and name in schema["$defs"]
    if location == "root":
        return schema.get("properties", {}).get("record_type", {}).get("const") == name
    return False


def _family_contract_errors(schema: dict[str, Any], entry: dict[str, Any]) -> list[str]:
    errors=[]
    branch=schema if entry.get("location")=="root" else (schema.get("$defs") or {}).get(entry.get("name"))
    if not isinstance(branch,dict):
        return [f"{entry.get('name')} has no object schema branch"]
    properties=branch.get("properties") or {}
    required=branch.get("required") or []
    name=entry.get("name")
    if properties.get("record_type",{}).get("const")!=name:
        errors.append(f"{name} record_type const does not match family name")
    if properties.get("schema_version",{}).get("const")!="2.0":
        errors.append(f"{name} schema_version must be the proposed v2 constant 2.0")
    primary_id=entry.get("primary_id_field")
    if not isinstance(primary_id,str) or not primary_id:
        errors.append(f"{name} has no pinned primary_id_field")
    elif primary_id not in properties:
        errors.append(f"{name} primary ID property {primary_id} is absent")
    else:
        if primary_id not in required:
            errors.append(f"{name} primary ID property {primary_id} is not required")
        if properties[primary_id].get("type")!="string":
            errors.append(f"{name} primary ID property {primary_id} must be a string")
    for required_field in ("schema_version","record_type"):
        if required_field not in required:
            errors.append(f"{name} required array omits {required_field}")
    if branch.get("additionalProperties") is not False:
        errors.append(f"{name} schema branch must set additionalProperties=false")
    return errors


def evaluate_registry(registry: dict[str, Any], schema_dir: Path = DEFAULT_SCHEMA_DIR) -> dict[str, Any]:
    issues: list[str] = []
    cache: dict[str, dict[str, Any]] = {}
    categories = (
        ("ledger_record_families", "ledger record family"),
        ("shared_infrastructure_record_families", "shared infrastructure family"),
        ("migration_report_outputs", "migration report output"),
        ("artifact_shapes", "artifact shape"),
        ("common_report_definitions", "common report definition"),
        ("embedded_objects", "embedded object"),
    )
    all_names: dict[tuple[str, str], str] = {}
    checked = 0
    family_contracts_checked = 0
    family_contract_errors = []
    missing = []

    for key, label in categories:
        entries = registry.get(key)
        if not isinstance(entries, list):
            issues.append(f"{key} must be an array")
            continue
        for entry in entries:
            if not isinstance(entry, dict):
                issues.append(f"{key} contains a non-object entry")
                continue
            name = entry.get("name")
            filename = entry.get("schema_file")
            if not isinstance(name, str) or not name:
                issues.append(f"{key} contains an entry without a name")
                continue
            name_key = (key, name)
            if name_key in all_names:
                issues.append(f"name {name} is duplicated within {key}")
            else:
                all_names[name_key] = label
            if not isinstance(filename, str) or not filename:
                issues.append(f"{label} {name} has no schema_file")
                continue
            schema = _load_schema(schema_dir, filename, cache)
            if schema is None:
                missing.append({"category": label, "name": name, "schema_file": filename})
                issues.append(f"{label} {name} references missing or unsafe schema file {filename}")
                continue
            checked += 1
            if not _branch_exists(schema, entry):
                missing.append({"category": label, "name": name, "schema_file": filename})
                issues.append(f"{label} {name} has no matching schema branch in {filename}")
            elif key in {"ledger_record_families","shared_infrastructure_record_families"}:
                family_contracts_checked += 1
                contract_errors = _family_contract_errors(schema, entry)
                for error in contract_errors:
                    family_contract_errors.append({"family": name, "schema_file": filename, "error": error})
                    issues.append(error)

    counts = registry.get("counts") or {}
    actual_counts = {
        "ledger_record_families": len(registry.get("ledger_record_families") or []),
        "shared_infrastructure_record_families": len(registry.get("shared_infrastructure_record_families") or []),
        "migration_report_outputs": len(registry.get("migration_report_outputs") or []),
        "artifact_shapes": len(registry.get("artifact_shapes") or []),
    }
    for key, actual in actual_counts.items():
        if counts.get(key) != actual:
            issues.append(f"registry count {key}={counts.get(key)!r} does not match entries={actual}")

    if actual_counts["ledger_record_families"] != 28:
        issues.append("ledger record family registry must contain exactly 28 named families")
    if actual_counts["shared_infrastructure_record_families"] != 2:
        issues.append("shared infrastructure registry must contain exactly two named families")
    if actual_counts["migration_report_outputs"] != 10:
        issues.append("migration report output registry must contain exactly ten outputs")

    state = "REJECT" if issues else "PASS"
    return {
        "state": state,
        "ledger_record_family_count": actual_counts["ledger_record_families"],
        "shared_infrastructure_family_count": actual_counts["shared_infrastructure_record_families"],
        "migration_report_output_count": actual_counts["migration_report_outputs"],
        "artifact_shape_count": actual_counts["artifact_shapes"],
        "schema_branches_checked": checked,
        "family_contracts_checked": family_contracts_checked,
        "family_contract_errors": family_contract_errors,
        "unique_registry_names": len(all_names),
        "missing_or_unmapped_branches": missing,
        "issues": issues,
        "read_only": True,
        "production_schema_approval": "NOT_RUN",
    }


def run(registry_path: Path = DEFAULT_REGISTRY, schema_dir: Path = DEFAULT_SCHEMA_DIR) -> tuple[dict[str, Any], int]:
    registry = json.loads(registry_path.read_text(encoding="utf-8"))
    result = evaluate_registry(registry, schema_dir)
    result.update({
        "runner": "p1-v2-record-family-schema-coverage",
        "runner_version": "0.1.0-proposed",
        "registry_path": str(registry_path),
        "schema_directory": str(schema_dir),
    })
    return result, 0 if result["state"] == "PASS" else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, default=DEFAULT_REGISTRY)
    parser.add_argument("--schema-dir", type=Path, default=DEFAULT_SCHEMA_DIR)
    args = parser.parse_args()
    result, code = run(args.registry, args.schema_dir)
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
