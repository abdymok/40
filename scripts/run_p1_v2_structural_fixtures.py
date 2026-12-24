#!/usr/bin/env python3
"""Run bounded structural checks over proposed P1 v2 schemas and embedded fixtures.

This is deliberately not the P1 v2 semantic validator. It does not resolve
cross-record references, replay histories, calculate D/A/P, authorize releases,
or certify migration. Descriptive-only scenarios remain unexecuted.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker


def direct_const(node: Any, property_name: str) -> str | None:
    if not isinstance(node, dict):
        return None
    properties = node.get("properties")
    if not isinstance(properties, dict):
        return None
    definition = properties.get(property_name)
    if isinstance(definition, dict) and isinstance(definition.get("const"), str):
        return definition["const"]
    return None


def load_schemas(schema_dir: Path) -> tuple[dict[str, dict[str, Any]], list[dict[str, str]]]:
    schemas_by_type: dict[str, dict[str, Any]] = {}
    errors: list[dict[str, str]] = []
    schema_files = sorted(schema_dir.glob("*.schema.json"))
    if not schema_files:
        return {}, [{"file": str(schema_dir), "error": "no *.schema.json files found"}]

    for path in schema_files:
        try:
            schema = json.loads(path.read_text(encoding="utf-8"))
            Draft202012Validator.check_schema(schema)
        except Exception as exc:
            errors.append({"file": path.name, "error": f"schema parse/meta-validation: {exc}"})
            continue

        candidates: list[tuple[str, dict[str, Any]]] = []
        root_record_type = direct_const(schema, "record_type")
        if root_record_type:
            candidates.append((root_record_type, schema))

        definitions = schema.get("$defs", {})
        if isinstance(definitions, dict):
            for definition_name, definition in definitions.items():
                family = direct_const(definition, "record_type")
                if family:
                    # Keep the full $defs registry available to local references,
                    # while validating only the selected record-family definition.
                    branch_schema = {
                        "$schema": schema.get("$schema", "https://json-schema.org/draft/2020-12/schema"),
                        "$defs": definitions,
                        "$ref": f"#/$defs/{definition_name}",
                    }
                    candidates.append((family, branch_schema))

        branches = schema.get("oneOf", [])
        if isinstance(branches, list):
            for branch in branches:
                report_type = direct_const(branch, "report_type")
                if report_type:
                    candidates.append((report_type, schema))

        validator_cache: dict[int, Draft202012Validator] = {}
        for family, branch_schema in candidates:
            if family in schemas_by_type:
                errors.append({
                    "file": path.name,
                    "error": f"record/report type is defined by more than one schema branch: {family}",
                })
                continue
            validator = validator_cache.get(id(branch_schema))
            if validator is None:
                validator = Draft202012Validator(branch_schema, format_checker=FormatChecker())
                validator_cache[id(branch_schema)] = validator
            schemas_by_type[family] = {"path": path.name, "validator": validator}

    return schemas_by_type, errors


def iter_fixture_records(fixture: dict[str, Any]) -> list[dict[str, Any]]:
    records = fixture.get("records")
    if not isinstance(records, list):
        return []
    return [record for record in records if isinstance(record, dict)]


def validate_record(record: dict[str, Any], schemas_by_type: dict[str, dict[str, Any]]) -> list[str]:
    family = record.get("record_type")
    if not isinstance(family, str) or family not in schemas_by_type:
        return [f"no proposed schema branch registered for record_type={family!r}"]
    entry = schemas_by_type[family]
    validator = entry["validator"]
    errors = sorted(
        validator.iter_errors(record),
        key=lambda error: (list(map(str, error.absolute_path)), error.validator or "", error.message),
    )
    return [
        f"{entry['path']}: at /{'/'.join(map(str, error.absolute_path))}: {error.message}"
        for error in errors
    ]


def run(fixtures_dir: Path, schemas_dir: Path) -> tuple[dict[str, Any], int]:
    schemas_by_type, schema_errors = load_schemas(schemas_dir)
    pack_paths = sorted(fixtures_dir.glob("*.json"))
    pack_summaries: list[dict[str, Any]] = []
    positive_failures: list[dict[str, Any]] = []
    total_scenarios = 0
    total_records = 0
    positive_with_records = 0
    positive_structurally_valid = 0
    scenarios_without_payload = 0
    negative_structural_observations = 0
    negative_structural_expected_matched = 0
    structural_expected_outcome_mismatches: list[dict[str, Any]] = []
    excluded_packs = 0
    excluded_scenarios = 0

    for path in pack_paths:
        try:
            pack = json.loads(path.read_text(encoding="utf-8"))
        except Exception as exc:
            schema_errors.append({"file": path.name, "error": f"fixture pack parse: {exc}"})
            continue

        fixtures = pack.get("fixtures", [])
        if not isinstance(fixtures, list):
            schema_errors.append({"file": path.name, "error": "fixtures must be an array"})
            continue

        eligibility = pack.get("structural_validation_eligibility", "IN_SCOPE")
        if eligibility != "IN_SCOPE":
            excluded_packs += 1
            excluded_scenarios += len(fixtures)
            pack_summaries.append({
                "pack": path.name,
                "declared_execution_status": pack.get("execution_status", "NOT_DECLARED"),
                "scenarios": len(fixtures),
                "embedded_records": 0,
                "scenarios_without_record_payload": 0,
                "structural_validation_status": "EXCLUDED",
                "exclusion_reason": pack.get("structural_validation_exclusion_reason", "No exclusion reason supplied."),
            })
            continue

        pack_records = 0
        pack_without_payload = 0
        for fixture in fixtures:
            if not isinstance(fixture, dict):
                continue
            total_scenarios += 1
            fixture_id = fixture.get("fixture_id") or fixture.get("id") or "UNIDENTIFIED"
            expected = fixture.get("expected_outcome", fixture.get("expected"))
            records = iter_fixture_records(fixture)
            if not records:
                scenarios_without_payload += 1
                pack_without_payload += 1
                continue

            total_records += len(records)
            pack_records += len(records)
            scenario_errors: list[str] = []
            for index, record in enumerate(records):
                scenario_errors.extend(
                    f"record[{index}]: {message}"
                    for message in validate_record(record, schemas_by_type)
                )

            structural_expected = fixture.get("expected_structural_outcome")
            if structural_expected is None and expected == "PASS":
                structural_expected = "PASS"

            if structural_expected == "PASS":
                positive_with_records += 1
                if scenario_errors:
                    positive_failures.append({
                        "pack": path.name,
                        "fixture_id": fixture_id,
                        "errors": scenario_errors,
                    })
                else:
                    positive_structurally_valid += 1
            elif structural_expected == "REJECT":
                if scenario_errors:
                    negative_structural_observations += 1
                    negative_structural_expected_matched += 1
                else:
                    structural_expected_outcome_mismatches.append({
                        "pack": path.name,
                        "fixture_id": fixture_id,
                        "expected": "REJECT",
                        "actual": "PASS",
                    })
            elif scenario_errors:
                # Negative/blocked cases without an explicit structural layer
                # remain observations; semantic rejection is not inferred.
                negative_structural_observations += 1

        pack_summaries.append({
            "pack": path.name,
            "declared_execution_status": pack.get("execution_status", "NOT_DECLARED"),
            "scenarios": len(fixtures),
            "embedded_records": pack_records,
            "scenarios_without_record_payload": pack_without_payload,
            "structural_validation_status": "CHECKED",
        })

    result = {
        "runner": "p1-v2-structural-fixture-runner",
        "runner_version": "0.1.2-proposed",
        "scope": "JSON Schema Draft 2020-12 meta-validation and structural validation of embedded fixture records only",
        "schema_files": len(list(schemas_dir.glob("*.schema.json"))),
        "schema_branches_registered": len(schemas_by_type),
        "schema_types_registered": sorted(schemas_by_type),
        "schema_errors": schema_errors,
        "fixture_packs": len(pack_summaries),
        "fixture_scenarios_discovered": total_scenarios,
        "embedded_record_instances_checked": total_records,
        "positive_scenarios_with_record_payload": positive_with_records,
        "positive_scenarios_structurally_valid": positive_structurally_valid,
        "scenarios_without_record_payload": scenarios_without_payload,
        "negative_scenarios_with_structural_errors_not_graded": negative_structural_observations,
        "negative_structural_expected_outcomes_matched": negative_structural_expected_matched,
        "structural_expected_outcome_mismatches": structural_expected_outcome_mismatches,
        "excluded_fixture_packs": excluded_packs,
        "excluded_fixture_scenarios": excluded_scenarios,
        "positive_scenario_failures": positive_failures,
        "semantic_validation": "NOT_RUN",
        "cross_record_reference_resolution": "NOT_RUN",
        "history_and_lineage": "NOT_RUN",
        "domain_invariants_and_D_A_P": "NOT_RUN",
        "authorization_release_and_migration_gates": "NOT_RUN",
        "acceptance_fixture_packs_mutated": False,
        "read_only": True,
        "packs": pack_summaries,
    }
    failed = bool(schema_errors or positive_failures or structural_expected_outcome_mismatches or not pack_paths)
    return result, 1 if failed else 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixtures-dir", type=Path, default=Path("fatality-ledger/fixtures/v2-evidence-model"))
    parser.add_argument("--schemas-dir", type=Path, default=Path("fatality-ledger/schemas"))
    args = parser.parse_args()
    result, exit_code = run(args.fixtures_dir, args.schemas_dir)
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
