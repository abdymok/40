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

    if actual_counts["ledger_record_families"] != 27:
        issues.append("ledger record family registry must contain exactly 27 named families")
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
