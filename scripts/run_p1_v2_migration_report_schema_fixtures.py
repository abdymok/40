#!/usr/bin/env python3
"""Execute the authored 28-scenario migration-report schema fixture pack.

This runner validates synthetic candidate report payloads. It does not create or
certify the ten production migration reports and does not mutate fixture status.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import json
import sys
from datetime import date, datetime
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SCHEMA = ROOT / "fatality-ledger/schemas/p1-v2-ten-migration-reports-1.0-proposed.schema.json"
DEFAULT_FIXTURES = ROOT / "fatality-ledger/fixtures/v2-evidence-model/ten-migration-report-schema-fixtures-v0.3.0-proposed.json"

SCENARIO_TYPES = {
    "source_pin_report_": "source_pin_report",
    "incident_preservation_report_": "incident_preservation_report",
    "revision_map_report_": "revision_map_report",
    "null_effective_date_report_": "null_effective_date_report",
    "partial_inclusion_report_": "partial_inclusion_report",
    "historical_p_inventory_report_": "historical_p_inventory_report",
    "historical_p_": "historical_p_inventory_report",
    "indeterminacy_exception_report_": "indeterminacy_exception_report",
    "delayed_death_timing_report_": "delayed_death_timing_report",
    "before_after_arithmetic_report_": "before_after_arithmetic_report",
    "compatibility_report_": "compatibility_report",
}


def common_row(row_id: str) -> dict[str, Any]:
    return {
        "row_id": row_id,
        "source_refs": ["source:synthetic-1"],
        "target_refs": ["target:synthetic-1"],
        "row_status": "matched",
    }


def build_row(kind: str, row_id: str = "row-1") -> dict[str, Any]:
    row = common_row(row_id)
    if kind == "pin":
        row.update({
            "artifact_role": "legacy_incident_json",
            "repository": "abdymok/40",
            "commit": "a" * 40,
            "path": "fatality-ledger/incidents.json",
            "blob_sha": "b" * 40,
            "byte_sha256": "c" * 64,
            "byte_length": 1,
            "retrieved_at": "2026-12-22T00:00:00Z",
            "retrieval_status": "retrieved",
            "recorded_source_scope": "synthetic fixture only",
            "notes": "Synthetic source pin.",
        })
    elif kind == "incident":
        row.update({
            "legacy_incident_id": "legacy-incident-1",
            "target_incident_id": "incident_11111111-1111-4111-8111-111111111111",
            "identity_disposition": "same_identity",
            "legacy_record_digest": "sha256:" + "a" * 64,
            "target_record_digest": "sha256:" + "b" * 64,
            "related_source_refs": ["source:1"],
            "related_claim_refs": ["claim:1"],
            "related_issue_refs": [],
            "reason": "Synthetic same-identity preservation.",
        })
    elif kind == "revision":
        row.update({
            "legacy_revision_id": "legacy-revision-1",
            "legacy_incident_id": "legacy-incident-1",
            "source_row_pin": "pin:revision-1",
            "raw_old_value": "old raw value",
            "raw_new_value": "new raw value",
            "raw_effective_value": None,
            "proposed_revision_kind": "content_correction",
            "mapping_status": "confirmed",
            "evidence_refs": ["source:evidence-1"],
            "rationale": "Synthetic evidence-backed mapping.",
            "review_ref": "review:1",
            "event_date_crosswalk_ref": None,
        })
    elif kind == "nullDate":
        row.update({
            "legacy_row_id": "legacy-row-1",
            "legacy_incident_id": "legacy-incident-1",
            "raw_effective_value": None,
            "evidence_refs": [],
            "disposition": "unresolved",
            "mapping_status": "blocked",
            "rationale": "The source effective date is null and remains null.",
            "issue_ref": "issue:1",
            "event_date_crosswalk_ref": None,
        })
    elif kind == "partial":
        row.update({
            "candidate_id": "partial-candidate-1",
            "incident_ref": "incident:1",
            "d_snapshot_ref": "snapshot:D-1",
            "documented_deaths_quantity": 2,
            "included_public_minimum_quantity": 1,
            "outside_public_minimum_quantity": 1,
            "membership_status": "partial",
            "evidence_boundary_ref": "evidence-boundary:1",
            "rationale": "One of two documented deaths is included in the public minimum.",
        })
    elif kind == "pCheckpoint":
        row.update({
            "row_status": "preserved",
            "checkpoint_id": "P616",
            "publication_series_id": "public-minimum-series",
            "published_at": "2026-12-22",
            "as_of_date": "2026-12-21",
            "published_total": 616,
            "publication_evidence_refs": [{
                "locator_type": "url",
                "locator_value": "https://example.test/method",
                "content_digest": None,
                "captured_at": "2026-12-22T00:00:00Z",
                "source_version_id": "method-page-version-1",
            }],
            "methodology_ref": "methodology:public-minimum",
            "composition_status": "partial",
            "predecessor_checkpoint_ref": "checkpoint:P610",
            "transition_ref": "transition:P610-P616",
            "published_at_precision": "date",
            "published_at_original_expression": "22 December 2026",
            "as_of_date_precision": "date",
            "published_total_raw": "≥616",
            "published_total_qualifier": "at_least",
            "publication_status": "published",
        })
    elif kind == "pComponent":
        row.update({
            "row_status": "mapped",
            "component_id": "component-1",
            "component_kind": "incident_contribution",
            "incident_ref": "incident:1",
            "quantity": 1,
            "quantity_status": "known",
            "evidence_refs": ["source:evidence-1"],
            "lineage_refs": ["checkpoint:P609"],
            "transition_id": "transition:P609-P610",
            "from_total": 609,
            "to_total": 610,
            "signed_delta": 1,
            "direction": "addition",
            "raw_increment": "+1",
            "component_event_kind": "incident_contribution",
        })
    elif kind == "issue":
        row.update({
            "issue_id": "issue:1",
            "subject_refs": ["incident:1"],
            "issue_category": "identity",
            "unknown_or_conflict": "Synthetic unresolved identity conflict.",
            "materiality": "high",
            "gate_impact": "migration",
            "current_status": "unresolved",
            "evidence_refs": ["source:evidence-1"],
            "action_required": "Obtain independent identity evidence.",
            "owner_ref": None,
            "resolution_ref": None,
            "blocks_migration": True,
        })
    elif kind == "timing":
        row.update({
            "case_ref": "case:1",
            "incident_ref": "incident:1",
            "timing_assertion_ref": "timing-assertion:1",
            "temporal_role": "event_occurrence",
            "value_kind": "date",
            "date_value": "2026-12-21",
            "datetime_value": None,
            "interval_start": None,
            "interval_end": None,
            "original_expression": "21 December 2026",
            "precision": "date",
            "timezone_status": "not_applicable",
            "supersedes_ref": None,
        })
    elif kind == "arithmetic":
        row.update({
            "measure": "D",
            "before_snapshot_ref": "snapshot:before",
            "after_snapshot_ref": "snapshot:after",
            "before_value": 659,
            "after_value": 666,
            "delta": 7,
            "definition_version": "D-v1",
            "scope_ref": "scope:all",
            "certification_status": "not_certified",
            "evidence_refs": ["source:evidence-1"],
            "explanation": "Synthetic D-only arithmetic.",
            "reconciliation_status": "reconciled",
        })
    elif kind == "compatibility":
        row.update({
            "consumer_id": "consumer:1",
            "consumer_type": "visualization",
            "legacy_interface": "JSON feed",
            "v1_version_or_commit": "r3",
            "expected_input_contract": "v1 feed contract",
            "observed_input_contract": "v1 feed contract",
            "compatibility_result": "compatible",
            "test_ref": "test:1",
            "evidence_refs": ["test:evidence-1"],
            "impact": "No incompatibility observed in this synthetic test.",
            "required_action": "Retain the pinned v1 interface.",
        })
    else:
        raise ValueError(f"Unknown row kind: {kind}")
    return row


def report_type_for_scenario(scenario: str) -> str:
    for prefix, report_type in SCENARIO_TYPES.items():
        if scenario.startswith(prefix):
            return report_type
    raise ValueError(f"No report type mapping for scenario {scenario!r}")


def build_report(report_type: str, fixture_id: str, rows: list[dict[str, Any]], totals: dict[str, Any] | None = None) -> dict[str, Any]:
    if report_type == "revision_map_report" and not totals:
        totals = {
            "initial_rows_accounted": 1,
            "initial_rows_in_review_status_register": 1,
            "initial_rows_in_residual_gap_register": 0,
            "review_status_register_total": 2,
            "residual_gap_register_total": 0,
            "non_initial_rows_total": len(rows),
            "non_initial_rows_in_review_status_register": len(rows),
            "non_initial_rows_in_residual_gap_register": 0,
            "non_initial_rows_by_mapping_status": {
                status: sum(row.get("mapping_status") == status for row in rows)
                for status in ("confirmed", "provisional", "blocked", "unmapped")
            },
            "event_date_corrections_separate_total": 0,
            "source_revision_history_total": 1 + len(rows),
            "coverage_reconciled": True,
            "mapping_status": "provisional_or_blocked",
        }
    return {
        "report_schema_version": "1.0-proposed",
        "report_type": report_type,
        "report_id": f"synthetic-{fixture_id}",
        "migration_run_id": "synthetic-migration-run-1",
        "generated_at": "2026-12-22T00:00:00Z",
        "status": "incomplete",
        "source_pins": [{
            "repository": "abdymok/40",
            "commit": "a" * 40,
            "path": "fatality-ledger/incidents.json",
            "blob_sha": "b" * 40,
            "byte_sha256": "c" * 64,
        }],
        "target_pins": [{
            "artifact_role": "synthetic-report",
            "version": "1.0-proposed",
            "commit": "d" * 40,
            "content_digest": "e" * 64,
        }],
        "methodology_ref": "methodology:synthetic-only",
        "row_count": len(rows),
        "rows": rows,
        "totals": totals or {},
        "limitations": ["Synthetic schema fixture; not a production migration report."],
        "issues": [],
        "acceptance": {
            "criteria_version": "1.0-proposed",
            "checks": [{
                "check_id": "synthetic-acceptance-not-run",
                "expected": "not_run",
                "actual": None,
                "result": "not_run",
                "evidence_refs": [],
            }],
            "result": "not_run",
        },
    }


def build_fixture_report(fixture: dict[str, Any]) -> dict[str, Any]:
    fixture_id = fixture["fixture_id"]
    scenario = fixture["scenario"]
    report_type = report_type_for_scenario(scenario)

    if report_type == "source_pin_report":
        rows = [build_row("pin")]
    elif report_type == "incident_preservation_report":
        rows = [build_row("incident")]
    elif report_type == "revision_map_report":
        rows = [build_row("revision")]
    elif report_type == "null_effective_date_report":
        rows = [build_row("nullDate")]
    elif report_type == "partial_inclusion_report":
        rows = [build_row("partial")]
    elif report_type == "historical_p_inventory_report":
        rows = [build_row("pCheckpoint")]
    elif report_type == "indeterminacy_exception_report":
        rows = [build_row("issue")]
    elif report_type == "delayed_death_timing_report":
        rows = [build_row("timing")]
    elif report_type == "before_after_arithmetic_report":
        rows = [build_row("arithmetic")]
        a_row = copy.deepcopy(rows[0])
        a_row.update({
            "row_id": "row-A", "measure": "A",
            "before_value": None, "after_value": None, "delta": None,
            "definition_version": "A-v1", "certification_status": "NOT_COMPUTED",
            "explanation": "A is not computed; unknown values remain null.",
            "reconciliation_status": "not_comparable",
        })
        p_row = copy.deepcopy(rows[0])
        p_row.update({
            "row_id": "row-P", "measure": "P",
            "before_value": 609, "after_value": 616, "delta": 7,
            "definition_version": "P-v1",
            "explanation": "Synthetic P-only arithmetic.",
        })
        rows.extend([a_row, p_row])
    elif report_type == "compatibility_report":
        rows = [build_row("compatibility")]
    else:
        raise ValueError(f"Unsupported report type: {report_type}")

    totals: dict[str, Any] = {}
    if scenario == "incident_preservation_report_duplicate_legacy_id":
        second = copy.deepcopy(rows[0])
        second["row_id"] = "row-2"
        rows.append(second)
    elif scenario == "revision_map_report_numeric_direction_inference":
        rows[0]["raw_old_value"] = 5
        rows[0]["raw_new_value"] = 9
        rows[0]["proposed_revision_kind"] = "increase"
    elif scenario == "null_effective_date_report_filled_date":
        rows[0]["disposition"] = "event_date_correction"
        rows[0]["mapping_status"] = "confirmed"
        rows[0]["evidence_refs"] = []
        rows[0]["event_date_crosswalk_ref"] = None
    elif scenario == "partial_inclusion_report_forced_checkpoint":
        rows[0]["membership_status"] = "full"
    elif scenario == "historical_p_inventory_report_valid":
        rows.append(build_row("pComponent"))
    elif scenario == "historical_p_inventory_report_cumulative_as_addition":
        component = build_row("pComponent")
        component.update({
            "component_kind": "aggregate",
            "quantity": 616,
            "transition_id": "transition:P609-P616",
            "from_total": 609,
            "to_total": 616,
            "signed_delta": 616,
            "direction": "addition",
            "raw_increment": "616",
            "component_event_kind": "publication_addition",
        })
        rows.append(component)
    elif scenario == "indeterminacy_exception_report_silent_omission":
        totals["unresolved_count"] = 2
    elif scenario == "delayed_death_timing_report_injury_field":
        rows[0]["injury_count"] = 1
    elif scenario == "before_after_arithmetic_report_measure_substitution":
        rows[0]["definition_version"] = "P-v1"
    elif scenario == "delayed_death_timing_report_value_kind_mismatch":
        rows[0].update({
            "value_kind": "date", "date_value": "2026-12-21",
            "datetime_value": "2026-12-21T12:00:00+02:00",
            "precision": "date", "timezone_status": "not_applicable",
        })
    elif scenario == "delayed_death_timing_report_interval_valid":
        rows[0].update({
            "value_kind": "interval", "date_value": None, "datetime_value": None,
            "interval_start": "2026-12-20", "interval_end": "2026-12-21",
            "original_expression": "between 20 and 21 December 2026",
            "precision": "date_interval", "timezone_status": "not_applicable",
        })
    elif scenario == "before_after_arithmetic_report_delta_mismatch":
        rows[0]["delta"] = 6
    elif scenario == "before_after_arithmetic_report_unknown_as_zero":
        rows[1]["delta"] = 0
    elif scenario == "compatibility_report_untested_marked_compatible":
        rows[0]["compatibility_result"] = "compatible"
        rows[0]["test_ref"] = None
        rows[0]["evidence_refs"] = []
    elif scenario == "historical_p_approximate_withdrawn_checkpoint_valid":
        rows[0]["published_total_raw"] = "approximately 616"
        rows[0]["published_total_qualifier"] = "approximate"
        rows[0]["publication_status"] = "withdrawn"
    elif scenario == "historical_p_negative_removal_component_valid":
        rows = [build_row("pComponent")]
        rows[0].update({
            "component_id": "component-removal-1",
            "component_kind": "incident_contribution",
            "quantity": 1,
            "transition_id": "transition:P616-P615",
            "from_total": 616,
            "to_total": 615,
            "signed_delta": -1,
            "direction": "removal",
            "raw_increment": "-1",
            "component_event_kind": "publication_removal",
        })
    elif scenario == "historical_p_approximate_checkpoint_missing_qualifier":
        rows[0]["published_total_raw"] = "~616"
        rows[0]["published_total_qualifier"] = "exact"
    elif scenario == "historical_p_removal_negative_quantity":
        rows = [build_row("pComponent")]
        rows[0].update({
            "component_id": "component-removal-negative-1",
            "quantity": -1,
            "transition_id": "transition:P616-P615",
            "from_total": 616,
            "to_total": 615,
            "signed_delta": -1,
            "direction": "removal",
            "raw_increment": "-1",
            "component_event_kind": "publication_removal",
        })

    if report_type == "indeterminacy_exception_report":
        totals.setdefault("unresolved_count", 1)
    report = build_report(report_type, fixture_id, rows, totals)
    if scenario == "source_pin_report_missing_blob_digest":
        report["rows"][0].pop("byte_sha256", None)
    if scenario == "historical_p_inventory_report_valid":
        report["totals"] = {"checkpoint_count": 1, "component_count": 1}
    report["row_count"] = len(report["rows"])
    return report


def _temporal_value(value: Any):
    if not isinstance(value, str) or not value:
        return None
    try:
        if len(value) == 10:
            return date.fromisoformat(value)
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return parsed if parsed.tzinfo is not None else None
    except ValueError:
        return None


def semantic_errors(report: dict[str, Any]) -> list[str]:
    errors: list[str] = []
    rows = report.get("rows", [])
    report_type = report.get("report_type")
    if report.get("row_count") != len(rows):
        errors.append("row_count does not equal the number of rows")

    if report_type == "incident_preservation_report":
        ids = [r.get("legacy_incident_id") for r in rows]
        if len(ids) != len(set(ids)):
            errors.append("duplicate legacy incident identity appears in the preservation report")

    elif report_type == "revision_map_report":
        for row in rows:
            old, new = row.get("raw_old_value"), row.get("raw_new_value")
            kind = str(row.get("proposed_revision_kind") or "").lower()
            if isinstance(old, (int, float)) and not isinstance(old, bool) and isinstance(new, (int, float)) and not isinstance(new, bool) and kind in {"increase", "decrease", "numeric_increase", "numeric_decrease"}:
                errors.append("revision direction was inferred from numeric old/new values")
                break

    elif report_type == "null_effective_date_report":
        for row in rows:
            if row.get("raw_effective_value") is None and row.get("disposition") == "event_date_correction":
                if not row.get("evidence_refs") or not row.get("event_date_crosswalk_ref"):
                    errors.append("null effective date was filled without evidence and an event-date crosswalk")
                    break

    elif report_type == "partial_inclusion_report":
        for row in rows:
            documented = row.get("documented_deaths_quantity")
            included = row.get("included_public_minimum_quantity")
            outside = row.get("outside_public_minimum_quantity")
            if row.get("membership_status") == "full" and outside not in (None, 0):
                errors.append("partial evidence was forced into full checkpoint membership")
                break
            if included is not None and outside is not None and documented is not None and included + outside != documented:
                errors.append("partial-inclusion quantities do not partition documented deaths")
                break

    elif report_type == "historical_p_inventory_report":
        for row in rows:
            if "published_total_raw" in row:
                raw = str(row.get("published_total_raw", "")).lower()
                qualifier = row.get("published_total_qualifier")
                if ("~" in raw or "approximate" in raw or "approximately" in raw) and qualifier != "approximate":
                    errors.append("approximate P checkpoint expression lacks the approximate qualifier")
            if "component_event_kind" in row:
                before, after, delta = row.get("from_total"), row.get("to_total"), row.get("signed_delta")
                direction = row.get("direction")
                if before is not None and after is not None and delta is not None and after - before != delta:
                    errors.append("P component signed delta does not equal to_total minus from_total")
                if direction == "addition" and delta is not None and delta < 0:
                    errors.append("P addition has a negative signed delta")
                if direction == "removal" and delta is not None and delta >= 0:
                    errors.append("P removal must have a negative signed delta")

    elif report_type == "indeterminacy_exception_report":
        expected = report.get("totals", {}).get("unresolved_count")
        if expected is not None:
            actual = sum(1 for r in rows if r.get("current_status") == "unresolved" and r.get("blocks_migration") is True)
            if actual != expected:
                errors.append("unresolved exception total silently omits or invents issue rows")

    elif report_type == "delayed_death_timing_report":
        for row in rows:
            kind = row.get("value_kind")
            date_value, datetime_value = row.get("date_value"), row.get("datetime_value")
            start, end = row.get("interval_start"), row.get("interval_end")
            if kind == "date":
                parsed = _temporal_value(date_value)
                if not isinstance(parsed, date) or isinstance(parsed, datetime) or datetime_value is not None or start is not None or end is not None:
                    errors.append("date timing assertion must contain only a valid date_value")
                    break
                if row.get("precision") != "date" or row.get("timezone_status") != "not_applicable":
                    errors.append("date timing precision/timezone status is inconsistent")
                    break
            elif kind == "datetime":
                parsed = _temporal_value(datetime_value)
                if not isinstance(parsed, datetime) or date_value is not None or start is not None or end is not None:
                    errors.append("datetime timing assertion must contain only an offset-aware datetime_value")
                    break
            elif kind == "interval":
                parsed_start, parsed_end = _temporal_value(start), _temporal_value(end)
                if parsed_start is None or parsed_end is None or date_value is not None or datetime_value is not None:
                    errors.append("interval timing assertion requires valid interval_start and interval_end only")
                    break
                if type(parsed_start) is not type(parsed_end) or parsed_start > parsed_end:
                    errors.append("timing interval endpoints are incompatible or reversed")
                    break
            elif kind == "unknown":
                if any(value is not None for value in (date_value, datetime_value, start, end)) or not row.get("original_expression"):
                    errors.append("unknown timing assertion must retain an explanation and no invented temporal value")
                    break

    elif report_type == "before_after_arithmetic_report":
        measures = [row.get("measure") for row in rows]
        if sorted(measures) != ["A", "D", "P"]:
            errors.append("RPT-09 must contain exactly one separate row for each of D, A and P")
        for row in rows:
            measure = row.get("measure")
            definition = str(row.get("definition_version") or "").split("-", 1)[0].upper()
            if measure in {"D", "A", "P"} and definition in {"D", "A", "P"} and measure != definition:
                errors.append("arithmetic measure was substituted across D/A/P definitions")
                break
            before, after, delta = row.get("before_value"), row.get("after_value"), row.get("delta")
            if before is None or after is None:
                if delta is not None:
                    errors.append("unknown before/after arithmetic must retain a null delta, not zero or a residual")
                    break
            elif delta != after - before:
                errors.append("arithmetic delta does not equal after_value minus before_value")
                break

    elif report_type == "compatibility_report":
        for row in rows:
            if row.get("compatibility_result") == "compatible" and (not row.get("test_ref") or not row.get("evidence_refs")):
                errors.append("compatibility is marked PASS without a test reference and evidence")
                break

    return errors


def run(schema_path: Path = DEFAULT_SCHEMA, fixtures_path: Path = DEFAULT_FIXTURES) -> tuple[dict[str, Any], int]:
    schema_bytes = schema_path.read_bytes()
    fixture_bytes = fixtures_path.read_bytes()
    schema = json.loads(schema_bytes)
    pack = json.loads(fixture_bytes)
    if pack.get("fixture_pack_version") != "0.3.0-proposed":
        raise ValueError("Expected ten-report fixture pack version 0.3.0-proposed")
    if pack.get("execution_status") != "NOT_RUN":
        raise ValueError("Fixture authoring status must remain NOT_RUN")
    fixtures = pack.get("fixtures")
    if not isinstance(fixtures, list) or len(fixtures) != 28:
        raise ValueError("Expected exactly 28 ten-report schema scenarios")
    fixture_ids = [item.get("fixture_id") for item in fixtures]
    if fixture_ids != [f"MRPT-{number:03d}" for number in range(1, 29)]:
        raise ValueError("Fixture IDs must be unique and contiguous MRPT-001 through MRPT-028")
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())

    results = []
    mismatches = []
    for fixture in pack.get("fixtures", []):
        report = build_fixture_report(fixture)
        schema_errors = sorted(
            (e.message for e in validator.iter_errors(report))
        )
        semantic = semantic_errors(report)
        actual = "REJECT" if schema_errors or semantic else "PASS"
        expected = fixture["expected_outcome"]
        matched = actual == expected
        row = {
            "fixture_id": fixture["fixture_id"],
            "scenario": fixture["scenario"],
            "expected_outcome": expected,
            "actual_outcome": actual,
            "expected_outcome_matched": matched,
            "schema_errors": schema_errors,
            "semantic_errors": semantic,
        }
        results.append(row)
        if not matched:
            mismatches.append(row)

    outcome_counts = {
        "PASS": sum(1 for r in results if r["actual_outcome"] == "PASS"),
        "REJECT": sum(1 for r in results if r["actual_outcome"] == "REJECT"),
    }
    result = {
        "fixture_pack": pack.get("fixture_pack"),
        "fixture_pack_version": pack.get("fixture_pack_version"),
        "fixture_pack_status": pack.get("status"),
        "fixture_pack_execution_status_before": pack.get("execution_status"),
        "fixture_pack_execution_status_after": pack.get("execution_status"),
        "fixture_pack_execution_status_mutated": False,
        "schema_id": schema.get("$id"),
        "schema_sha256": hashlib.sha256(schema_bytes).hexdigest(),
        "fixture_pack_sha256": hashlib.sha256(fixture_bytes).hexdigest(),
        "validator": "jsonschema Draft 2020-12 with FormatChecker",
        "runner_execution_status": "EXECUTED",
        "fixtures_evaluated": len(results),
        "expected_outcomes_matched": len(results) - len(mismatches),
        "outcome_counts": outcome_counts,
        "mismatches": mismatches,
        "results": results,
        "production_report_payloads_created": False,
        "production_migration_certification": "NOT_RUN",
        "note": "Synthetic schema/semantic scenarios only. This does not create, validate or certify the ten production migration report outputs.",
    }
    return result, 0 if not mismatches else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA)
    parser.add_argument("--fixtures", type=Path, default=DEFAULT_FIXTURES)
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()
    result, exit_code = run(args.schema, args.fixtures)
    rendered = json.dumps(result, indent=2, sort_keys=True) + "\n"
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
