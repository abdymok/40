#!/usr/bin/env python3
"""Validate issue_event, vocabulary_entry and vocabulary_release_manifest JSON Schemas against the Decision 157 fixture pack."""
from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SCHEMA = ROOT / "fatality-ledger/schemas/p1-v2-issue-vocabulary-infrastructure-1.0-proposed.schema.json"
DEFAULT_FIXTURE = ROOT / "fatality-ledger/fixtures/v2-evidence-model/issue-vocabulary-fixtures-v0.1.0-proposed.json"
RECORD_TYPES = ("issue_event", "vocabulary_entry", "vocabulary_release_manifest")


def load_validators(schema_path: Path = DEFAULT_SCHEMA) -> dict[str, Draft202012Validator]:
    schema = json.loads(schema_path.read_text(encoding="utf-8"))
    if not isinstance(schema.get("$defs"), dict):
        raise ValueError("shared infrastructure schema must define $defs")
    validators = {}
    for record_type in RECORD_TYPES:
        if record_type not in schema["$defs"]:
            raise ValueError(f"shared infrastructure schema missing $defs/{record_type}")
        wrapper = {
            "$schema": schema.get("$schema", "https://json-schema.org/draft/2020-12/schema"),
            "$defs": schema["$defs"],
            "$ref": f"#/$defs/{record_type}",
        }
        Draft202012Validator.check_schema(wrapper)
        validators[record_type] = Draft202012Validator(wrapper, format_checker=FormatChecker())
    return validators


def validate_record(record: dict[str, Any], validators: dict[str, Draft202012Validator]) -> list[str]:
    record_type = record.get("record_type")
    validator = validators.get(record_type)
    if validator is None:
        return []
    return [f"{error.json_path}: {error.message}" for error in validator.iter_errors(record)]


def validate_fixture_pack(fixture_path: Path = DEFAULT_FIXTURE, schema_path: Path = DEFAULT_SCHEMA) -> dict[str, Any]:
    pack = json.loads(fixture_path.read_text(encoding="utf-8"))
    fixtures = [f for f in pack.get("fixtures", []) if isinstance(f, dict)]
    validators = load_validators(schema_path)
    counts = {name: 0 for name in RECORD_TYPES}
    invalid = []
    positive_invalid = []
    positive_coverage = {name: 0 for name in RECORD_TYPES}
    for fixture in fixtures:
        fixture_id = str(fixture.get("id", "UNIDENTIFIED"))
        expected = fixture.get("expected")
        for index, record in enumerate(fixture.get("records", [])):
            if not isinstance(record, dict):
                continue
            record_type = record.get("record_type")
            if record_type not in validators:
                continue
            counts[record_type] += 1
            errors = validate_record(record, validators)
            if expected == "PASS":
                positive_coverage[record_type] += 1
            if errors:
                item = {
                    "fixture_id": fixture_id,
                    "record_index": index,
                    "record_type": record_type,
                    "errors": errors,
                }
                invalid.append(item)
                if expected == "PASS":
                    positive_invalid.append(item)
    missing_positive_types = [name for name, count in positive_coverage.items() if count == 0]
    state = "PASS" if not positive_invalid and not missing_positive_types else "FAIL"
    return {
        "status": state,
        "validator": "p1-v2-shared-infrastructure-json-schema-validator",
        "validator_version": "0.1.0-proposed",
        "schema_file": schema_path.name,
        "fixture_pack": fixture_path.name,
        "fixtures_checked": len(fixtures),
        "record_counts": counts,
        "positive_fixture_record_coverage": positive_coverage,
        "missing_positive_fixture_types": missing_positive_types,
        "invalid_record_count_all_fixtures": len(invalid),
        "positive_fixture_schema_error_count": len(positive_invalid),
        "positive_fixture_schema_errors": positive_invalid,
        "negative_fixture_schema_errors": invalid,
        "read_only": True,
        "registry_mutated": False,
        "schema_status": "PROPOSED_NOT_FROZEN",
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA)
    parser.add_argument("--fixture", type=Path, default=DEFAULT_FIXTURE)
    args = parser.parse_args()
    result = validate_fixture_pack(args.fixture, args.schema)
    print(json.dumps(result, indent=2, sort_keys=True))
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
