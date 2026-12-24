#!/usr/bin/env python3
"""Build a pinned, explicitly BLOCKED validation-run artifact for bounded CI.

The report records the checks that actually execute in this CI workflow and
keeps every full-v2 phase that has not been implemented in checks_not_run.
It writes only to the CI artifacts directory, never to canonical ledger data.
"""
from __future__ import annotations

import hashlib
import json
import os
import platform
import subprocess
import sys
import uuid
from datetime import datetime, timezone
from importlib.metadata import version
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from jsonschema import Draft202012Validator, FormatChecker

from scripts.run_p1_v2_structural_fixtures import run as run_structural
from scripts.check_p1_v2_issue_vocabulary_fixtures import run as run_issue_vocabulary
from scripts.check_p1_v2_json_pointer_fixtures import run as run_json_pointer
from scripts.check_p1_v2_typed_reference_fixtures import run as run_typed_references
from scripts.check_p1_v2_cross_record_references import run as run_cross_record_references
from scripts.check_p1_v2_canonical_json_digest_fixtures import run as run_canonical_json_digest
from scripts.p1_v2_digest import compute_record_digest
from scripts.check_p1_v2_source_relationship_assessment_semantics import run as run_source_semantics
from scripts.check_p1_v2_tranche_two_semantics import run as run_tranche_two
from scripts.check_p1_v2_incident_identity_semantics import run as run_incident_identity
from scripts.check_p1_v2_claim_lineage_semantics import run as run_claim_lineage
from scripts.check_p1_v2_append_only_snapshot_semantics import run as run_append_only_snapshots
from scripts.check_legacy_dataset_reference_integrity import run as run_legacy_dataset_reference_integrity
from scripts.check_p1_v2_dap_nonmutation_semantics import run as run_dap_nonmutation
from scripts.check_p1_v2_schema_meta_validation import run as run_schema_meta_validation
from scripts.check_p1_v2_schema_family_coverage import run as run_schema_family_coverage


CONFIG_PATH = Path("fatality-ledger/config/p1-v2-bounded-ci-config-0.1.0.json")
REPORT_SCHEMA_PATH = Path("fatality-ledger/schemas/p1-v2-validation-run-report-1.0-proposed.schema.json")
ISSUE_FIXTURE_PATH = Path("fatality-ledger/fixtures/v2-evidence-model/issue-vocabulary-fixtures-v0.1.0-proposed.json")
CANONICAL_DIGEST_FIXTURE_PATH = Path("fatality-ledger/fixtures/v2-evidence-model/canonical-json-digest-profile-fixtures-v0.1.0-proposed.json")


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds").replace("+00:00", "Z")


def git_bytes(commit: str, path: str) -> tuple[str, bytes]:
    blob_sha = subprocess.check_output(
        ["git", "rev-parse", f"{commit}:{path}"], text=True
    ).strip()
    content = subprocess.check_output(["git", "show", f"{commit}:{path}"])
    if len(blob_sha) != 40:
        raise RuntimeError(f"Unexpected Git blob SHA length for {path}: {blob_sha}")
    local_path = Path(path)
    if not local_path.is_file() or local_path.read_bytes() != content:
        raise RuntimeError(f"Working-tree content does not match pinned commit for {path}")
    return blob_sha, content


def source_paths(config: dict[str, Any]) -> list[str]:
    paths = set(config["fixed_source_paths"])
    for pattern in config.get("source_pin_globs", []):
        paths.update(str(path) for path in Path(".").glob(pattern))
    return sorted(paths)


def run_legacy_checks() -> None:
    commands = [
        [sys.executable, "scripts/validate_fatality_ledger.py"],
        [sys.executable, "scripts/export_fatality_ledger.py", "--check"],
    ]
    for command in commands:
        completed = subprocess.run(command, capture_output=True, text=True)
        if completed.returncode != 0:
            raise RuntimeError(
                f"Required bounded CI check failed: {' '.join(command)}\n"
                f"stdout:\n{completed.stdout}\nstderr:\n{completed.stderr}"
            )


def run_bounded_checkers() -> dict[str, dict[str, Any]]:
    structural, structural_code = run_structural(
        Path("fatality-ledger/fixtures/v2-evidence-model"),
        Path("fatality-ledger/schemas"),
    )
    issue, issue_code = run_issue_vocabulary(ISSUE_FIXTURE_PATH)
    pointer, pointer_code = run_json_pointer(
        Path("fatality-ledger/fixtures/v2-evidence-model/json-pointer-mapping-path-fixtures-v0.1.0-proposed.json")
    )
    references, references_code = run_typed_references(
        Path("fatality-ledger/fixtures/v2-evidence-model/typed-reference-fixtures-v0.1.0-proposed.json"),
        Path("fatality-ledger/schemas"),
    )
    cross_record, cross_record_code = run_cross_record_references(
        Path("fatality-ledger/fixtures/v2-evidence-model"),
        Path("fatality-ledger/schemas"),
    )
    canonical_digest, canonical_digest_code = run_canonical_json_digest(CANONICAL_DIGEST_FIXTURE_PATH)
    source_semantics, source_semantics_code = run_source_semantics(Path("fatality-ledger/fixtures/v2-evidence-model"))
    tranche_two = run_tranche_two()
    tranche_two_code = 0 if not tranche_two.get("unexpected_outcomes") else 1
    incident_identity = run_incident_identity()
    incident_identity_code = 0 if incident_identity.get("expected_outcomes_matched") == incident_identity.get("fixtures_evaluated") and all(x.get("valid") for x in incident_identity.get("structural_results", [])) and incident_identity.get("decision_lineage", {}).get("state") == "PASS" else 1
    claim_lineage, claim_lineage_code = run_claim_lineage(Path("fatality-ledger/fixtures/v2-evidence-model"))
    append_only_snapshot, append_only_snapshot_code = run_append_only_snapshots()
    legacy_dataset_references, legacy_dataset_references_code = run_legacy_dataset_reference_integrity()
    dap_nonmutation, dap_nonmutation_code = run_dap_nonmutation()
    schema_meta_validation, schema_meta_validation_code = run_schema_meta_validation()
    schema_family_coverage, schema_family_coverage_code = run_schema_family_coverage()
    results = {
        "structural": structural,
        "issue_vocabulary": issue,
        "json_pointer": pointer,
        "typed_references": references,
        "cross_record_references": cross_record,
        "canonical_json_digest": canonical_digest,
        "source_relationship_assessment_semantics": source_semantics,
        "tranche_two_semantics": tranche_two,
        "incident_identity_semantics": incident_identity,
        "claim_lineage_semantics": claim_lineage,
        "append_only_snapshot_semantics": append_only_snapshot,
        "legacy_dataset_source_revision_references": legacy_dataset_references,
        "dap_nonmutation_semantics": dap_nonmutation,
        "schema_meta_validation": schema_meta_validation,
        "schema_family_coverage": schema_family_coverage,
    }
    codes = {
        "structural": structural_code,
        "issue_vocabulary": issue_code,
        "json_pointer": pointer_code,
        "typed_references": references_code,
        "cross_record_references": cross_record_code,
        "canonical_json_digest": canonical_digest_code,
        "source_relationship_assessment_semantics": source_semantics_code,
        "tranche_two_semantics": tranche_two_code,
        "incident_identity_semantics": incident_identity_code,
        "claim_lineage_semantics": claim_lineage_code,
        "append_only_snapshot_semantics": append_only_snapshot_code,
        "legacy_dataset_source_revision_references": legacy_dataset_references_code,
        "dap_nonmutation_semantics": dap_nonmutation_code,
        "schema_meta_validation": schema_meta_validation_code,
        "schema_family_coverage": schema_family_coverage_code,
    }
    failures = [name for name, code in codes.items() if code != 0]
    if failures:
        raise RuntimeError(f"Bounded fixture checkers failed: {', '.join(failures)}")
    if structural.get("schema_errors") or structural.get("positive_scenario_failures"):
        raise RuntimeError("Structural checker returned schema or positive-scenario failures.")
    for name in ("issue_vocabulary", "json_pointer", "typed_references", "cross_record_references", "canonical_json_digest", "source_relationship_assessment_semantics", "tranche_two_semantics", "incident_identity_semantics", "claim_lineage_semantics", "append_only_snapshot_semantics", "legacy_dataset_source_revision_references", "dap_nonmutation_semantics", "schema_meta_validation", "schema_family_coverage"):
        if results[name].get("expected_outcomes_matched") != results[name].get("fixtures_evaluated"):
            raise RuntimeError(f"{name} checker did not match every expected fixture outcome.")
    if structural.get("positive_scenarios_structurally_valid") != structural.get("positive_scenarios_with_record_payload"):
        raise RuntimeError("Not every positive record-bearing structural scenario passed.")
    return results


def build_report() -> tuple[dict[str, Any], dict[str, Any]]:
    started_at = utc_now()
    config_bytes = CONFIG_PATH.read_bytes()
    config = json.loads(config_bytes)
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    repository = os.environ.get("GITHUB_REPOSITORY", "abdymok/40")
    run_id = os.environ.get("GITHUB_RUN_ID", f"local-{commit[:12]}")
    run_attempt = os.environ.get("GITHUB_RUN_ATTEMPT", "1")
    actor = os.environ.get("GITHUB_ACTOR")
    validation_uuid = uuid.uuid5(
        uuid.NAMESPACE_URL,
        f"https://github.com/{repository}/actions/runs/{run_id}/attempts/{run_attempt}",
    )

    run_legacy_checks()
    checker_results = run_bounded_checkers()

    paths = source_paths(config)
    source_pins = []
    content_by_path: dict[str, bytes] = {}
    for path in paths:
        blob_sha, content = git_bytes(commit, path)
        content_by_path[path] = content
        source_pins.append({
            "repository": f"https://github.com/{repository}",
            "commit": commit,
            "path": path,
            "blob_sha": blob_sha,
            "content_sha256": hashlib.sha256(content).hexdigest(),
        })

    schema_paths = sorted(str(path) for path in Path("fatality-ledger/schemas").glob("*.schema.json"))
    schema_pins = []
    for path in schema_paths:
        content = content_by_path[path]
        schema_pins.append({
            "locator_type": "git_commit",
            "locator_value": f"https://github.com/{repository}/blob/{commit}/{path}",
            "content_digest": hashlib.sha256(content).hexdigest(),
            "captured_at": started_at,
            "source_version_id": None,
        })

    issue_pack_bytes = content_by_path[str(ISSUE_FIXTURE_PATH)]
    issue_pack = json.loads(issue_pack_bytes)
    release_ids = sorted({
        record.get("release_id")
        for fixture in issue_pack.get("fixtures", [])
        for record in fixture.get("records", [])
        if isinstance(record, dict)
        and record.get("record_type") == "vocabulary_release_manifest"
        and isinstance(record.get("release_id"), str)
    })
    vocabulary_release_pins = [{
        "release_id": release_id,
        "manifest_locator": {
            "locator_type": "git_commit",
            "locator_value": f"https://github.com/{repository}/blob/{commit}/{ISSUE_FIXTURE_PATH}",
            "content_digest": hashlib.sha256(issue_pack_bytes).hexdigest(),
            "captured_at": started_at,
            "source_version_id": None,
        },
    } for release_id in release_ids]

    completed_at = utc_now()
    structural = checker_results["structural"]
    issue = checker_results["issue_vocabulary"]
    pointer = checker_results["json_pointer"]
    references = checker_results["typed_references"]
    cross_record = checker_results["cross_record_references"]
    canonical_digest = checker_results["canonical_json_digest"]
    source_semantics = checker_results["source_relationship_assessment_semantics"]
    tranche_two = checker_results["tranche_two_semantics"]
    incident_identity = checker_results["incident_identity_semantics"]
    claim_lineage = checker_results["claim_lineage_semantics"]
    append_only_snapshot = checker_results["append_only_snapshot_semantics"]
    legacy_dataset_references = checker_results["legacy_dataset_source_revision_references"]
    dap_nonmutation = checker_results["dap_nonmutation_semantics"]
    schema_meta_validation = checker_results["schema_meta_validation"]
    schema_family_coverage = checker_results["schema_family_coverage"]
    report_findings = []
    for item in cross_record.get("findings", []):
        finding_key = "|".join((
            item.get("fixture_pack", ""),
            item.get("fixture_id", ""),
            item.get("code", ""),
            item.get("json_path", ""),
            item.get("description", ""),
        ))
        finding_id = "finding_" + hashlib.sha256(finding_key.encode("utf-8")).hexdigest()[:32]
        affected_refs = []
        if item.get("source_record_type") and item.get("source_record_id"):
            affected_refs.append({
                "record_type": item["source_record_type"],
                "record_id": item["source_record_id"],
            })
        report_findings.append({
            "finding_id": finding_id,
            "code": item["code"],
            "severity": item["severity"],
            "stage": "reference_resolution",
            "affected_refs": affected_refs,
            "evidence_refs": [],
            "description": (
                "Synthetic fixture " + item.get("fixture_pack", "") + "/" +
                item.get("fixture_id", "") + " at " + item.get("json_path", "") +
                ": " + item.get("description", "")
            ),
            "expected": None,
            "actual": "UNRESOLVED_OR_INVALID_REFERENCE",
            "remediation": "Inspect the exact pinned synthetic fixture and record set; do not infer or repair a target automatically.",
            "finding_key": finding_key,
        })
    report_findings.sort(key=lambda item: (
        item["stage"], item["code"],
        item["affected_refs"][0]["record_type"] if item["affected_refs"] else "",
        item["affected_refs"][0]["record_id"] if item["affected_refs"] else "",
        item["finding_key"],
    ))
    severity_counts = {name: 0 for name in ("info", "warning", "error", "blocker", "fatal")}
    for item in report_findings:
        severity_counts[item["severity"]] += 1
    summary = (
        "Bounded CI check programs executed successfully (this does not mean all references passed): legacy ledger and CSV; "
        f"{structural['schema_files']} schema files/{structural['schema_branches_registered']} branches; "
        f"{structural['embedded_record_instances_checked']} embedded records; "
        f"{issue['fixtures_evaluated']} issue/vocabulary cases; "
        f"{pointer['fixtures_evaluated']} JSON Pointer cases; "
        f"{references['fixtures_evaluated']} typed-reference cases; "
        f"{canonical_digest['fixtures_evaluated']} canonical JSON digest-profile cases; "
        f"{source_semantics['fixtures_evaluated']} source relationship/assessment semantic cases; "
        f"outcomes {source_semantics['expected_outcomes_matched']}/{source_semantics['fixtures_evaluated']} ({source_semantics['outcome_counts']}); "
        f"tranche-two semantic cases {tranche_two['expected_outcomes_matched']}/{tranche_two['fixtures_evaluated']} ({tranche_two['outcome_counts']}); "
        f"incident identity merge/split cases {incident_identity['expected_outcomes_matched']}/{incident_identity['fixtures_evaluated']} ({incident_identity['outcome_counts']}); "
        f"identity decision lineage {incident_identity['decision_lineage']['state']} "
        f"({incident_identity['decision_lineage']['record_count']} records; "
        f"{incident_identity['decision_lineage']['supersession_edges']} supersession edges); "
        f"claim/assessment lineage cases {claim_lineage['expected_outcomes_matched']}/{claim_lineage['fixtures_evaluated']} ({claim_lineage['outcome_counts']}); "
        f"append-only snapshot cases {append_only_snapshot['expected_outcomes_matched']}/{append_only_snapshot['fixtures_evaluated']} ({append_only_snapshot['outcome_counts']}); "
        f"production storage mutation proof {append_only_snapshot['production_storage_mutation_proof']}; "
        f"legacy dataset references incidents={legacy_dataset_references['incident_count']}, "
        f"sources={legacy_dataset_references['source_count']}, "
        f"revisions={legacy_dataset_references['revision_count']}, "
        f"revision-source refs={legacy_dataset_references['revision_source_reference_count']} "
        f"({legacy_dataset_references['state']}); "
        f"D/A/P non-mutation scenarios {dap_nonmutation['expected_outcomes_matched']}/"
        f"{dap_nonmutation['fixtures_evaluated']} ({dap_nonmutation['outcome_counts']}); "
        f"production D/A/P integration {dap_nonmutation['production_operation_integration_proof']}; "
        f"Draft 2020-12 meta-validation {schema_meta_validation['meta_valid_schema_count']}/"
        f"{schema_meta_validation['schema_count']} schemas; "
        f"internal refs {schema_meta_validation['internal_references_checked']}; "
        f"state {schema_meta_validation['state']}; "
        f"schema family registry {schema_family_coverage['ledger_record_family_count']} ledger + "
        f"{schema_family_coverage['shared_infrastructure_family_count']} shared + "
        f"{schema_family_coverage['migration_report_output_count']} report outputs "
        f"({schema_family_coverage['schema_branches_checked']} branches; "
        f"{schema_family_coverage['family_contracts_checked']} family contracts; {schema_family_coverage['state']}); "
        f"{cross_record['fixture_scenarios_evaluated']} record-bearing scenarios in the bounded cross-record resolver "
        f"({cross_record['references_checked']} references; states {cross_record['scenario_states']}; "
        f"expected outcomes {cross_record['expected_outcomes_matched']}/{cross_record['fixtures_evaluated']}; "
        f"findings {cross_record['finding_counts']}). "
        f"The structural runner found {structural['fixture_scenarios_discovered']} in-scope scenarios, "
        f"{structural['scenarios_without_record_payload']} without record payloads, and "
        f"{structural['excluded_fixture_scenarios']} explicitly excluded transitional scenarios. "
        "Overall BLOCKED because full cross-record, history, domain, authorization, release and migration checks "
        "were not executed. The bounded cross-record pass found unresolved fixture-local targets and records them as blockers. "
        "Descriptive-only scenarios are not treated as passes. "
        "The report result_digest is computed under the approved Decision 158 profile; production manifest verification and full validation-result reproducibility remain separate gates."
    )
    report = {
        "schema_version": "1.0",
        "record_type": "validation_run_report",
        "validation_run_id": f"run_{validation_uuid}",
        "validator_version": config["validator_version"],
        "schema_bundle_version": config["schema_bundle_version"],
        "error_catalogue_version": config["error_catalogue_version"],
        "source_pins": source_pins,
        "schema_pins": schema_pins,
        "configuration_digest": hashlib.sha256(config_bytes).hexdigest(),
        "runtime_environment": (
            f"Python {platform.python_version()}; jsonschema {version('jsonschema')}; rfc8785 {version('rfc8785')}; "
            f"{platform.platform()}; GitHub Actions"
        ),
        "vocabulary_release_pins": vocabulary_release_pins,
        "started_at": started_at,
        "completed_at": completed_at,
        "executed_by": actor,
        "read_only": True,
        "canonical_write_detected": False,
        "overall_state": "BLOCKED",
        "checks_required": config["checks_required"],
        "checks_not_run": config["checks_not_run"],
        "severity_counts": severity_counts,
        "findings": report_findings,
        "summary": summary,
        "result_digest": None,
        "result_digest_profile": "RFC8785-JCS-SHA256-v1",
    }

    report["result_digest"] = compute_record_digest(
        report,
        integer_semantic_paths=[
            "/severity_counts/info",
            "/severity_counts/warning",
            "/severity_counts/error",
            "/severity_counts/blocker",
            "/severity_counts/fatal",
        ],
    )

    schema = json.loads(REPORT_SCHEMA_PATH.read_text(encoding="utf-8"))
    validator = Draft202012Validator(schema, format_checker=FormatChecker())
    errors = sorted(
        validator.iter_errors(report),
        key=lambda error: (list(map(str, error.absolute_path)), error.validator or "", error.message),
    )
    if errors:
        messages = [
            f"/{'/'.join(map(str, error.absolute_path))}: {error.message}"
            for error in errors
        ]
        raise RuntimeError("Generated validation-run report failed its schema:\n" + "\n".join(messages))

    metadata = {
        "validation_run_id": report["validation_run_id"],
        "overall_state": report["overall_state"],
        "source_pin_count": len(source_pins),
        "schema_pin_count": len(schema_pins),
        "vocabulary_release_pin_count": len(vocabulary_release_pins),
        "structural": {
            "schema_files": structural["schema_files"],
            "scenarios_discovered": structural["fixture_scenarios_discovered"],
            "schema_branches": structural["schema_branches_registered"],
            "embedded_records": structural["embedded_record_instances_checked"],
            "positive_scenarios_passed": structural["positive_scenarios_structurally_valid"],
            "positive_scenarios_with_records": structural["positive_scenarios_with_record_payload"],
            "scenarios_without_payload": structural["scenarios_without_record_payload"],
            "excluded_packs": structural["excluded_fixture_packs"],
            "excluded_scenarios": structural["excluded_fixture_scenarios"],
        },
        "issue_vocabulary": {
            "fixtures": issue["fixtures_evaluated"],
            "matched": issue["expected_outcomes_matched"],
            "outcome_counts": issue["outcome_counts"],
        },
        "json_pointer": {
            "fixtures": pointer["fixtures_evaluated"],
            "matched": pointer["expected_outcomes_matched"],
        },
        "typed_references": {
            "fixtures": references["fixtures_evaluated"],
            "matched": references["expected_outcomes_matched"],
        },
        "cross_record_references": {
            "scenarios": cross_record["fixture_scenarios_evaluated"],
            "records": cross_record["record_instances_indexed"],
            "references": cross_record["references_checked"],
            "scenario_states": cross_record["scenario_states"],
            "finding_counts": cross_record["finding_counts"],
            "expected_outcomes_matched": cross_record["expected_outcomes_matched"],
            "expected_outcome_count": cross_record["expected_outcome_count"],
            "unexpected_outcomes": cross_record["unexpected_outcomes"],
        },
        "canonical_json_digest": {
            "fixtures": canonical_digest["fixtures_evaluated"],
            "matched": canonical_digest["expected_outcomes_matched"],
            "outcome_counts": canonical_digest["outcome_counts"],
        },
        "incident_identity_semantics": {"fixtures": incident_identity["fixtures_evaluated"], "matched": incident_identity["expected_outcomes_matched"], "outcome_counts": incident_identity["outcome_counts"], "structural_records_valid": incident_identity["structural_records_valid"], "decision_lineage": incident_identity["decision_lineage"]},
        "claim_lineage_semantics": {"fixtures": claim_lineage["fixtures_evaluated"], "matched": claim_lineage["expected_outcomes_matched"], "outcome_counts": claim_lineage["outcome_counts"]},
        "append_only_snapshot_semantics": {"fixtures": append_only_snapshot["fixtures_evaluated"], "matched": append_only_snapshot["expected_outcomes_matched"], "outcome_counts": append_only_snapshot["outcome_counts"], "production_storage_mutation_proof": append_only_snapshot["production_storage_mutation_proof"]},
        "legacy_dataset_source_revision_references": {"state": legacy_dataset_references["state"], "incidents": legacy_dataset_references["incident_count"], "sources": legacy_dataset_references["source_count"], "revisions": legacy_dataset_references["revision_count"], "revision_source_references": legacy_dataset_references["revision_source_reference_count"], "dataset_file_sha256": legacy_dataset_references["dataset_file_sha256"]},
        "dap_nonmutation_semantics": {"fixtures": dap_nonmutation["fixtures_evaluated"], "matched": dap_nonmutation["expected_outcomes_matched"], "outcome_counts": dap_nonmutation["outcome_counts"], "production_operation_integration_proof": dap_nonmutation["production_operation_integration_proof"]},
        "schema_meta_validation": {"state": schema_meta_validation["state"], "schemas": schema_meta_validation["schema_count"], "meta_valid": schema_meta_validation["meta_valid_schema_count"], "internal_references_checked": schema_meta_validation["internal_references_checked"], "external_references": len(schema_meta_validation["external_references"]), "production_schema_approval": schema_meta_validation["production_schema_approval"]},
        "schema_family_coverage": {"state": schema_family_coverage["state"], "ledger_record_families": schema_family_coverage["ledger_record_family_count"], "shared_infrastructure_families": schema_family_coverage["shared_infrastructure_family_count"], "migration_report_outputs": schema_family_coverage["migration_report_output_count"], "artifact_shapes": schema_family_coverage["artifact_shape_count"], "schema_branches_checked": schema_family_coverage["schema_branches_checked"], "family_contracts_checked": schema_family_coverage["family_contracts_checked"], "family_contract_errors": schema_family_coverage["family_contract_errors"]},
        "source_relationship_assessment_semantics": {
            "fixtures": source_semantics["fixtures_evaluated"],
            "matched": source_semantics["expected_outcomes_matched"],
            "outcome_counts": source_semantics["outcome_counts"],
        },
        "checks_not_run": report["checks_not_run"],
        "result_digest": report["result_digest"],
    }
    return report, metadata


def main() -> int:
    report, metadata = build_report()
    output = Path("artifacts/p1-v2-validation-run-report.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(report, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({"artifact_path": str(output), **metadata}, indent=2, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
