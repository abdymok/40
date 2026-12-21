#!/usr/bin/env python3
"""Bounded typed-reference resolution checks for the TREF fixture pack.

Uses the frozen Decision 151 V2-REF-001..005 codes. Resolution is limited to
synthetic datasets and explicit pins supplied by fixtures; production
repository/commit/release pin integrity remains a separate gate.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

SEVERITY = {
    "V2-REF-001": "error",
    "V2-REF-002": "error",
    "V2-REF-003": "blocker",
    "V2-REF-004": "error",
    "V2-REF-005": "blocker",
}


def load_id_prefixes(schema_dir: Path) -> dict[str, str]:
    prefixes: dict[str, str] = {}
    for path in sorted(schema_dir.glob("*.schema.json")):
        schema = json.loads(path.read_text(encoding="utf-8"))
        definitions = schema.get("$defs", {})
        if not isinstance(definitions, dict):
            continue
        for definition in definitions.values():
            if not isinstance(definition, dict):
                continue
            props = definition.get("properties", {})
            if not isinstance(props, dict):
                continue
            record_type = props.get("record_type", {}).get("const") if isinstance(props.get("record_type"), dict) else None
            if not isinstance(record_type, str):
                continue
            id_property = props.get(f"{record_type}_id")
            pattern = id_property.get("pattern") if isinstance(id_property, dict) else None
            if isinstance(pattern, str) and pattern.startswith("^"):
                match = re.match(r"^\^([A-Za-z][A-Za-z0-9]*)_", pattern)
                if match:
                    prefixes[record_type] = match.group(1) + "_"
    return prefixes


def finding(code: str, fixture_id: str, message: str) -> dict[str, str]:
    return {
        "code": code,
        "severity": SEVERITY[code],
        "fixture_id": fixture_id,
        "description": message,
    }


def evaluate_fixture(fixture: dict[str, Any], prefixes: dict[str, str]) -> dict[str, Any]:
    fixture_id = str(fixture.get("id", fixture.get("fixture_id", "UNIDENTIFIED")))
    contract = fixture.get("field_contract", {})
    representation = contract.get("representation") if isinstance(contract, dict) else None
    allowed_types = contract.get("allowed_record_types", []) if isinstance(contract, dict) else []
    if not isinstance(allowed_types, list):
        allowed_types = []
    dataset = fixture.get("dataset_records", [])
    pinned = fixture.get("pinned_record_refs", [])
    dataset_keys = {
        (item.get("record_type"), item.get("record_id"))
        for item in dataset
        if isinstance(item, dict)
    }
    pinned_keys = {
        (item.get("record_type"), item.get("record_id"))
        for item in pinned
        if isinstance(item, dict)
    }
    findings: list[dict[str, str]] = []
    seen: set[tuple[str, str]] = set()

    def check_target(record_type: str, record_id: str) -> None:
        prefix = prefixes.get(record_type)
        if prefix and not record_id.startswith(prefix):
            findings.append(finding(
                "V2-REF-002", fixture_id,
                f"Reference record_type {record_type!r} disagrees with ID namespace in {record_id!r}.",
            ))
            return
        key = (record_type, record_id)
        if key not in dataset_keys:
            findings.append(finding(
                "V2-REF-003", fixture_id,
                f"Typed reference {record_type}:{record_id} is absent from the supplied pinned dataset.",
            ))
            return
        if key not in pinned_keys:
            findings.append(finding(
                "V2-REF-005", fixture_id,
                f"Typed reference {record_type}:{record_id} exists outside the exact pinned dataset.",
            ))

    value = fixture.get("value")
    if representation == "string":
        if len(allowed_types) != 1 or not isinstance(value, str):
            findings.append(finding("V2-REF-001", fixture_id, "Fixed-target field must contain one simple string ID."))
        else:
            check_target(allowed_types[0], value)
    elif representation == "array[string]":
        if not isinstance(value, list) or len(allowed_types) != 1:
            findings.append(finding("V2-REF-001", fixture_id, "Fixed-target string array has an invalid field contract or representation."))
        else:
            for item in value:
                if not isinstance(item, str):
                    findings.append(finding("V2-REF-001", fixture_id, "Fixed-target string array contains a non-string value."))
                    continue
                key = (allowed_types[0], item)
                if key in seen:
                    findings.append(finding("V2-REF-004", fixture_id, f"Duplicate logical reference {key[0]}:{key[1]}."))
                seen.add(key)
                check_target(*key)
    elif representation == "array[typed_reference]":
        if not isinstance(value, list):
            findings.append(finding("V2-REF-001", fixture_id, "Multi-target field must contain an array of typed reference objects."))
        else:
            for item in value:
                if not isinstance(item, dict) or set(item) != {"record_type", "record_id"}:
                    findings.append(finding("V2-REF-001", fixture_id, "Typed reference must contain exactly record_type and record_id; bare strings and extra keys are forbidden."))
                    continue
                record_type, record_id = item.get("record_type"), item.get("record_id")
                if not isinstance(record_type, str) or record_type not in allowed_types or not isinstance(record_id, str) or not record_id:
                    findings.append(finding("V2-REF-001", fixture_id, "Typed reference has a missing, malformed or field-disallowed target type/ID."))
                    continue
                key = (record_type, record_id)
                if key in seen:
                    findings.append(finding("V2-REF-004", fixture_id, f"Duplicate logical reference {record_type}:{record_id}."))
                seen.add(key)
                check_target(record_type, record_id)
    else:
        findings.append(finding("V2-REF-001", fixture_id, f"Unsupported reference representation {representation!r}."))

    unique: dict[tuple[str, str], dict[str, str]] = {}
    for item in findings:
        unique[(item["code"], item["description"])] = item
    findings = sorted(unique.values(), key=lambda x: (x["code"], x["description"]))
    if any(item["severity"] == "error" for item in findings):
        actual = "REJECT"
    elif findings:
        actual = "BLOCK"
    else:
        actual = "PASS"
    return {
        "fixture_id": fixture_id,
        "expected": fixture.get("expected"),
        "actual": actual,
        "matched": actual == fixture.get("expected"),
        "findings": findings,
    }


def run(fixture_path: Path, schema_dir: Path) -> tuple[dict[str, Any], int]:
    pack = json.loads(fixture_path.read_text(encoding="utf-8"))
    prefixes = load_id_prefixes(schema_dir)
    results = [evaluate_fixture(f, prefixes) for f in pack.get("fixtures", []) if isinstance(f, dict)]
    mismatches = [item for item in results if not item["matched"]]
    summary = {
        "runner": "p1-v2-typed-reference-fixture-check",
        "runner_version": "0.1.0-proposed",
        "fixture_pack": fixture_path.name,
        "fixtures_evaluated": len(results),
        "expected_outcomes_matched": len(results) - len(mismatches),
        "id_namespaces_loaded_from_schemas": prefixes,
        "mismatches": mismatches,
        "results": results,
        "production_repository_commit_release_pin_verification": "NOT_RUN",
        "production_data_mutated": False,
        "fixture_pack_execution_status_mutated": False,
        "read_only": True,
    }
    return summary, 1 if mismatches else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--fixture",
        type=Path,
        default=Path("fatality-ledger/fixtures/v2-evidence-model/typed-reference-fixtures-v0.1.0-proposed.json"),
    )
    parser.add_argument("--schemas-dir", type=Path, default=Path("fatality-ledger/schemas"))
    args = parser.parse_args()
    summary, exit_code = run(args.fixture, args.schemas_dir)
    json.dump(summary, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
