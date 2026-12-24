#!/usr/bin/env python3
"""Fail-closed validator for a complete set of ten proposed migration reports.

The validator is read-only. A structurally valid report set is not a migration
pass: the migration gate remains BLOCKED unless every report is complete,
acceptance is PASS, blocking issues are absent, and source pins are verified.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator, FormatChecker

try:
    from scripts.p1_v2_digest import canonical_json_bytes
    from scripts.run_p1_v2_migration_report_schema_fixtures import semantic_errors
except ModuleNotFoundError:  # direct script execution
    from p1_v2_digest import canonical_json_bytes
    from run_p1_v2_migration_report_schema_fixtures import semantic_errors

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SCHEMA = ROOT / "fatality-ledger/schemas/p1-v2-ten-migration-reports-1.0-proposed.schema.json"
REPORT_TYPES = (
    "source_pin_report",
    "incident_preservation_report",
    "revision_map_report",
    "null_effective_date_report",
    "partial_inclusion_report",
    "historical_p_inventory_report",
    "indeterminacy_exception_report",
    "delayed_death_timing_report",
    "before_after_arithmetic_report",
    "compatibility_report",
)
HEX40 = re.compile(r"^[0-9a-f]{40}$")
HEX64 = re.compile(r"^[0-9a-f]{64}$")


def _git_bytes(root: Path, commit: str, path: str) -> bytes:
    result = subprocess.run(
        ["git", "-C", str(root), "show", f"{commit}:{path}"],
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, check=False,
    )
    if result.returncode:
        raise ValueError(result.stderr.decode("utf-8", errors="replace").strip())
    return result.stdout


def verify_source_pin(pin: dict[str, Any], root: Path) -> list[str]:
    errors = []
    commit, path = pin.get("commit"), pin.get("path")
    if not isinstance(commit, str) or not HEX40.fullmatch(commit):
        return ["source pin commit is not a full lowercase 40-character SHA"]
    if not isinstance(path, str) or not path or path.startswith("/") or ".." in Path(path).parts:
        return ["source pin path is invalid"]
    try:
        raw = _git_bytes(root, commit, path)
    except ValueError as exc:
        return [f"pinned source cannot be read: {exc}"]
    blob_sha = hashlib.sha1(b"blob " + str(len(raw)).encode("ascii") + b"\0" + raw).hexdigest()
    byte_sha = hashlib.sha256(raw).hexdigest()
    if pin.get("blob_sha") != blob_sha:
        errors.append("source pin Git blob SHA-1 mismatch")
    if pin.get("byte_sha256") != byte_sha:
        errors.append("source pin byte SHA-256 mismatch")
    return errors


def _row_errors(report: dict[str, Any]) -> list[str]:
    rows = report.get("rows")
    if not isinstance(rows, list):
        return ["rows must be an array"]
    if not all(isinstance(row, dict) for row in rows):
        return ["every report row must be an object"]
    try:
        errors = list(semantic_errors(report))
    except Exception as exc:
        errors = [f"semantic validation could not safely inspect malformed report: {exc}"]
    report_type = report.get("report_type")
    ids = [row.get("row_id") for row in rows if isinstance(row, dict)]
    if len(ids) != len(set(ids)):
        errors.append("row_id is duplicated within report")
    for index, row in enumerate(rows):
        if not isinstance(row, dict):
            errors.append(f"row {index} is not an object")
            continue
        if report_type == "before_after_arithmetic_report":
            before, after, delta = row.get("before_value"), row.get("after_value"), row.get("delta")
            if before is not None and after is not None and delta is not None and after - before != delta:
                errors.append(f"row {index}: arithmetic delta does not equal after minus before")
            if after is None and delta is not None:
                errors.append(f"row {index}: unknown after value must not have a numeric delta")
            measure = row.get("measure")
            if measure == "A" and row.get("certification_status") in (None, "not_certified", "uncertified"):
                if row.get("after_value") is not None:
                    errors.append(f"row {index}: uncertified A must remain null")
        elif report_type == "historical_p_inventory_report":
            if "component_event_kind" in row:
                quantity, direction = row.get("quantity"), row.get("direction")
                if direction == "removal" and quantity is not None and quantity < 0:
                    errors.append(f"row {index}: removal quantity must be non-negative; direction is carried by signed_delta")
                before, after, delta = row.get("from_total"), row.get("to_total"), row.get("signed_delta")
                if before is not None and after is not None and delta is not None and after - before != delta:
                    errors.append(f"row {index}: P transition arithmetic mismatch")
        elif report_type == "partial_inclusion_report":
            if row.get("membership_status") == "indeterminate" and row.get("included_public_minimum_quantity") is not None:
                errors.append(f"row {index}: indeterminate P membership must not be assigned an included quantity")
    return errors


def _revision_population_errors(report: dict[str, Any]) -> list[str]:
    rows = report.get("rows") if isinstance(report.get("rows"), list) else []
    totals = report.get("totals") if isinstance(report.get("totals"), dict) else {}
    fields = (
        "initial_rows_accounted",
        "initial_rows_in_review_status_register",
        "initial_rows_in_residual_gap_register",
        "review_status_register_total",
        "residual_gap_register_total",
        "non_initial_rows_total",
        "non_initial_rows_in_review_status_register",
        "non_initial_rows_in_residual_gap_register",
        "event_date_corrections_separate_total",
        "source_revision_history_total",
    )
    errors = []
    if any(type(totals.get(field)) is not int or totals[field] < 0 for field in fields):
        return ["RPT-03 population totals must be present as non-negative integers"]
    initial_review = totals["initial_rows_in_review_status_register"]
    initial_gap = totals["initial_rows_in_residual_gap_register"]
    later_review = totals["non_initial_rows_in_review_status_register"]
    later_gap = totals["non_initial_rows_in_residual_gap_register"]
    initial_total = totals["initial_rows_accounted"]
    later_total = totals["non_initial_rows_total"]
    event_total = totals["event_date_corrections_separate_total"]
    review_total = totals["review_status_register_total"]
    gap_total = totals["residual_gap_register_total"]
    source_total = totals["source_revision_history_total"]

    if initial_total != initial_review + initial_gap:
        errors.append("RPT-03 initial-row total does not equal reviewed-status plus residual initial rows")
    if later_total != later_review + later_gap or later_total != len(rows):
        errors.append("RPT-03 later-revision total does not equal reviewed-status plus residual rows and report rows")
    if review_total != initial_review + later_review:
        errors.append("RPT-03 review-status register total does not reconcile to its initial and later populations")
    if gap_total != initial_gap + later_gap:
        errors.append("RPT-03 residual gap register total does not reconcile to its initial and later populations")
    if source_total != review_total + gap_total + event_total:
        errors.append("RPT-03 source revision total does not equal review register plus residual gap plus separate date corrections")
    if source_total != initial_total + later_total + event_total:
        errors.append("RPT-03 source revision total does not equal initial plus later plus separate date corrections")
    if totals.get("coverage_reconciled") is not True:
        errors.append("RPT-03 must explicitly state that source revision coverage is reconciled")

    status_values = ("confirmed", "provisional", "blocked", "unmapped")
    actual_status_counts = {status: 0 for status in status_values}
    for row in rows:
        status = row.get("mapping_status") if isinstance(row, dict) else None
        if status in actual_status_counts:
            actual_status_counts[status] += 1
    declared_status_counts = totals.get("non_initial_rows_by_mapping_status")
    if not isinstance(declared_status_counts, dict) or declared_status_counts != actual_status_counts:
        errors.append("RPT-03 mapping-status totals do not match its revision rows")

    residual_later_rows = [
        row for row in rows
        if isinstance(row, dict) and str(row.get("row_id", "")).startswith("REV-GAP-")
    ]
    if len(residual_later_rows) != later_gap:
        errors.append("RPT-03 residual later-row count does not match the residual gap population")
    if any(row.get("mapping_status") != "blocked" for row in residual_later_rows):
        errors.append("RPT-03 residual later revisions must remain blocked until formal disposition")
    return errors


def validate_report_set(
    reports: list[dict[str, Any]],
    schema: dict[str, Any],
    source_root: Path | None = None,
) -> dict[str, Any]:
    Draft202012Validator.check_schema(schema)
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    issues: list[dict[str, Any]] = []

    def add(code: str, severity: str, report_type: str | None, message: str) -> None:
        issues.append({
            "code": code, "severity": severity,
            "report_type": report_type, "message": message,
        })

    by_type: dict[str, dict[str, Any]] = {}
    report_ids: set[str] = set()
    run_ids: set[str] = set()
    pin_index: dict[tuple[str, str], tuple[str, str, str]] = {}
    schema_errors = 0
    semantic_error_count = 0
    pin_checks = []
    for index, report in enumerate(reports):
        if not isinstance(report, dict):
            add("RPTSET-001", "error", None, f"report at index {index} is not an object")
            schema_errors += 1
            continue
        report_type = report.get("report_type")
        if report_type not in REPORT_TYPES:
            add("RPTSET-002", "error", str(report_type), "unknown report_type")
            schema_errors += 1
            continue
        if report_type in by_type:
            add("RPTSET-003", "error", report_type, "more than one report of this type")
        by_type[report_type] = report
        report_id = report.get("report_id")
        if isinstance(report_id, str):
            if report_id in report_ids:
                add("RPTSET-004", "error", report_type, "report_id is duplicated")
            report_ids.add(report_id)
        run_id = report.get("migration_run_id")
        if isinstance(run_id, str):
            run_ids.add(run_id)

        validation_errors = sorted(error.message for error in validator.iter_errors(report))
        if validation_errors:
            schema_errors += len(validation_errors)
            for message in validation_errors:
                add("RPTSET-005", "error", report_type, "schema: " + message)
        row_issues = _row_errors(report)
        if row_issues:
            semantic_error_count += len(row_issues)
            for message in row_issues:
                add("RPTSET-006", "error", report_type, message)

        if report.get("row_count") != len(report.get("rows", [])):
            add("RPTSET-007", "error", report_type, "row_count does not equal rows length")

        source_pins = report.get("source_pins")
        if not isinstance(source_pins, list):
            source_pins = []
        for pin in source_pins:
            if not isinstance(pin, dict):
                continue
            repository, pin_path = pin.get("repository"), pin.get("path")
            if not isinstance(repository, str) or not isinstance(pin_path, str):
                continue
            commit = pin.get("commit", "")
            key = (repository, pin_path, commit)
            identity = (pin.get("blob_sha", ""), pin.get("byte_sha256", ""))
            prior = pin_index.get(key)
            if prior is not None and prior != identity:
                add("RPTSET-008", "error", report_type, f"conflicting source pin for {repository}:{pin_path}@{commit}")
            else:
                pin_index[key] = identity
            if source_root is not None:
                pin_errors = verify_source_pin(pin, source_root)
                pin_checks.append({
                    "report_type": report_type, "repository": key[0], "path": key[1],
                    "result": "FAIL" if pin_errors else "PASS", "errors": pin_errors,
                })
                for message in pin_errors:
                    add("RPTSET-009", "error", report_type, f"{key[1]}: {message}")

        report_issues = report.get("issues")
        if not isinstance(report_issues, list):
            report_issues = []
        blocking = [issue for issue in report_issues if isinstance(issue, dict) and issue.get("blocking") is True]
        acceptance = report.get("acceptance")
        if not isinstance(acceptance, dict):
            acceptance = {}
        if blocking and acceptance.get("result") == "pass":
            add("RPTSET-010", "error", report_type, "report claims acceptance PASS while blocking issues exist")
        if report.get("status") == "complete" and acceptance.get("result") != "pass":
            add("RPTSET-011", "error", report_type, "complete report must have acceptance result PASS")

    missing = sorted(set(REPORT_TYPES) - set(by_type))
    for report_type in missing:
        add("RPTSET-012", "error", report_type, "required report type is missing")
    if len(run_ids) > 1:
        add("RPTSET-013", "error", None, "reports do not share one migration_run_id")

    if "revision_map_report" in by_type:
        revision_errors = _revision_population_errors(by_type["revision_map_report"])
        for message in revision_errors:
            semantic_error_count += 1
            add("RPTSET-016", "error", "revision_map_report", message)

    if "before_after_arithmetic_report" in by_type:
        arithmetic = by_type["before_after_arithmetic_report"].get("rows", [])
        measures = [row.get("measure") for row in arithmetic]
        if sorted(measures) != ["A", "D", "P"]:
            add("RPTSET-014", "error", "before_after_arithmetic_report",
                "RPT-09 must contain exactly one separate row for each of D, A and P")

    # RPT-01 rows must describe pins that are present in the common envelope pin set.
    if "source_pin_report" in by_type:
        envelope_pins = set()
        for report in reports:
            if not isinstance(report, dict):
                continue
            pins = report.get("source_pins")
            if not isinstance(pins, list):
                continue
            for pin in pins:
                if isinstance(pin, dict):
                    envelope_pins.add((
                        pin.get("repository"), pin.get("commit"), pin.get("path"),
                        pin.get("blob_sha"), pin.get("byte_sha256"),
                    ))
        pin_rows = by_type["source_pin_report"].get("rows")
        if not isinstance(pin_rows, list):
            pin_rows = []
        for row in pin_rows:
            if not isinstance(row, dict):
                continue
            identity = (row.get("repository"), row.get("commit"), row.get("path"),
                        row.get("blob_sha"), row.get("byte_sha256"))
            if identity not in envelope_pins:
                add("RPTSET-015", "error", "source_pin_report",
                    f"RPT-01 row {row.get('row_id')} does not resolve to a common pinned source artifact")

    # Validation and migration-gate states are deliberately distinct.
    if schema_errors or semantic_error_count or missing or any(i["severity"] == "error" for i in issues):
        validation_state = "FAIL" if schema_errors or semantic_error_count else "BLOCKED"
    else:
        validation_state = "PASS"

    all_complete = all(
        isinstance(by_type.get(kind), dict) and by_type[kind].get("status") == "complete"
        for kind in REPORT_TYPES
    )
    all_acceptance_pass = all(
        isinstance(by_type.get(kind, {}).get("acceptance"), dict)
        and by_type[kind]["acceptance"].get("result") == "pass"
        for kind in REPORT_TYPES
    )
    no_blocking_issues = all(
        not any(
            isinstance(issue, dict) and issue.get("blocking") is True
            for issue in (by_type.get(kind, {}).get("issues") if isinstance(by_type.get(kind, {}).get("issues"), list) else [])
        )
        for kind in REPORT_TYPES
    )
    pins_verified = source_root is not None and bool(pin_checks) and all(p["result"] == "PASS" for p in pin_checks)
    migration_gate = "PASS" if (
        validation_state == "PASS" and all_complete and all_acceptance_pass
        and no_blocking_issues and pins_verified
    ) else "BLOCKED"

    ordered_reports = sorted(
        reports,
        key=lambda item: item.get("report_type", "") if isinstance(item, dict) else "",
    )
    digest = hashlib.sha256(canonical_json_bytes(ordered_reports)).hexdigest()
    return {
        "validator": "p1-v2-migration-report-set-validator",
        "validator_version": "0.1.0-proposed",
        "validation_state": validation_state,
        "migration_gate": migration_gate,
        "report_count": len(reports),
        "required_report_count": len(REPORT_TYPES),
        "missing_report_types": missing,
        "report_types_present": sorted(by_type),
        "migration_run_ids": sorted(str(value) for value in run_ids),
        "source_pin_count": len(pin_index),
        "source_pin_verification": "VERIFIED" if pins_verified else "NOT_VERIFIED",
        "source_pin_checks": pin_checks,
        "schema_error_count": schema_errors,
        "semantic_error_count": semantic_error_count,
        "issues": issues,
        "report_set_sha256": digest,
        "production_data_mutated": False,
        "target_v2_records_generated": False,
        "migration_certification": "NOT_RUN" if migration_gate != "PASS" else "ELIGIBLE_FOR_INDEPENDENT_REVIEW",
    }


def load_report_set(directory: Path) -> list[dict[str, Any]]:
    reports = []
    for path in sorted(directory.glob("*.json")):
        reports.append(json.loads(path.read_text(encoding="utf-8")))
    return reports


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--reports-dir", type=Path, required=True)
    parser.add_argument("--schema", type=Path, default=DEFAULT_SCHEMA)
    parser.add_argument("--source-root", type=Path)
    parser.add_argument("--json-out", type=Path)
    args = parser.parse_args()
    schema = json.loads(args.schema.read_text(encoding="utf-8"))
    reports = load_report_set(args.reports_dir)
    result = validate_report_set(reports, schema, args.source_root)
    rendered = json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n"
    if args.json_out:
        args.json_out.parent.mkdir(parents=True, exist_ok=True)
        args.json_out.write_text(rendered, encoding="utf-8")
    print(rendered, end="")
    return 0 if result["validation_state"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
