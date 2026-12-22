import hashlib
import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts.p1_v2_digest import canonical_json_bytes
from scripts.run_p1_v2_migration_report_schema_fixtures import build_report, build_row
from scripts.validate_p1_v2_migration_report_set import (
    DEFAULT_SCHEMA,
    REPORT_TYPES,
    validate_report_set,
)


def make_reports():
    source_pin = {
        "repository": "abdymok/40",
        "commit": "a" * 40,
        "path": "fatality-ledger/incidents.json",
        "blob_sha": "b" * 40,
        "byte_sha256": "c" * 64,
    }
    rows = {
        "source_pin_report": [build_row("pin")],
        "incident_preservation_report": [build_row("incident")],
        "revision_map_report": [build_row("revision")],
        "null_effective_date_report": [build_row("nullDate")],
        "partial_inclusion_report": [build_row("partial")],
        "historical_p_inventory_report": [build_row("pCheckpoint", "row-P-checkpoint"), build_row("pComponent", "row-P-component")],
        "indeterminacy_exception_report": [build_row("issue")],
        "delayed_death_timing_report": [build_row("timing")],
        "before_after_arithmetic_report": [],
        "compatibility_report": [build_row("compatibility")],
    }
    d = build_row("arithmetic", "row-D")
    a = build_row("arithmetic", "row-A")
    a.update({
        "measure": "A", "before_value": None, "after_value": None, "delta": None,
        "definition_version": "A-v1", "certification_status": "not_certified",
        "reconciliation_status": "not_comparable",
        "explanation": "A remains uncomputed and uncertified.",
    })
    p = build_row("arithmetic", "row-P")
    p.update({
        "measure": "P", "before_value": 609, "after_value": 616, "delta": 7,
        "definition_version": "P-v1", "certification_status": None,
        "reconciliation_status": "partially_reconciled",
        "explanation": "Itemized increment; cumulative history remains partial.",
    })
    rows["before_after_arithmetic_report"] = [d, a, p]

    totals = {
        "revision_map_report": {
            "initial_rows_accounted": 1,
            "initial_rows_in_review_status_register": 1,
            "initial_rows_in_residual_gap_register": 0,
            "review_status_register_total": 2,
            "residual_gap_register_total": 0,
            "non_initial_rows_total": 1,
            "non_initial_rows_in_review_status_register": 1,
            "non_initial_rows_in_residual_gap_register": 0,
            "non_initial_rows_by_mapping_status": {"confirmed": 1, "provisional": 0, "blocked": 0, "unmapped": 0},
            "mapping_status": "provisional_or_blocked",
            "event_date_corrections_separate_total": 0,
            "source_revision_history_total": 2,
            "coverage_reconciled": True,
        },
        "historical_p_inventory_report": {"checkpoint_count": 1, "component_count": 1},
        "indeterminacy_exception_report": {"unresolved_count": 1},
        "before_after_arithmetic_report": {
            "D": {"before": 659, "after": 666, "delta": 7},
            "A": {"before": None, "after": None, "delta": None},
            "P": {"before": 609, "after": 616, "delta": 7},
        },
    }
    reports = []
    for index, report_type in enumerate(REPORT_TYPES, start=1):
        report = build_report(
            report_type, f"RPT-{index:02d}", rows[report_type],
            totals.get(report_type, {}),
        )
        report["report_id"] = f"report:{report_type}"
        report["migration_run_id"] = "migration-run:synthetic-1"
        report["source_pins"] = [dict(source_pin)]
        report["source_pins"][0]["commit"] = "a" * 40
        report["source_pins"][0]["blob_sha"] = "b" * 40
        report["source_pins"][0]["byte_sha256"] = "c" * 64
        if report_type == "source_pin_report":
            row = report["rows"][0]
            row.update({
                "repository": source_pin["repository"],
                "commit": source_pin["commit"],
                "path": source_pin["path"],
                "blob_sha": source_pin["blob_sha"],
                "byte_sha256": source_pin["byte_sha256"],
            })
        reports.append(report)
    return reports


def make_git_source_root(base: Path):
    root = base / "repo"
    root.mkdir()
    subprocess.run(["git", "-C", str(root), "init"], check=True, capture_output=True)
    subprocess.run(["git", "-C", str(root), "config", "user.email", "test@example.invalid"], check=True)
    subprocess.run(["git", "-C", str(root), "config", "user.name", "Report Validator Test"], check=True)
    target = root / "fatality-ledger/incidents.json"
    target.parent.mkdir(parents=True)
    raw = b'[]\n'
    target.write_bytes(raw)
    subprocess.run(["git", "-C", str(root), "add", "."], check=True)
    subprocess.run(["git", "-C", str(root), "commit", "-m", "pinned synthetic source"], check=True, capture_output=True)
    commit = subprocess.run(
        ["git", "-C", str(root), "rev-parse", "HEAD"],
        check=True, capture_output=True, text=True,
    ).stdout.strip()
    blob = hashlib.sha1(b"blob " + str(len(raw)).encode() + b"\0" + raw).hexdigest()
    pin = {
        "repository": "abdymok/40", "commit": commit,
        "path": "fatality-ledger/incidents.json", "blob_sha": blob,
        "byte_sha256": hashlib.sha256(raw).hexdigest(),
    }
    return root, pin


class MigrationReportSetValidatorTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(DEFAULT_SCHEMA.read_text(encoding="utf-8"))

    def test_complete_synthetic_set_is_structurally_valid_but_gate_blocked(self):
        result = validate_report_set(make_reports(), self.schema)
        self.assertEqual(result["validation_state"], "PASS", result["issues"])
        self.assertEqual(result["migration_gate"], "BLOCKED")
        self.assertEqual(result["report_count"], 10)
        self.assertEqual(result["missing_report_types"], [])
        self.assertEqual(result["source_pin_verification"], "NOT_VERIFIED")
        self.assertEqual(result["migration_certification"], "NOT_RUN")

    def test_missing_report_blocks_complete_set(self):
        reports = make_reports()[:-1]
        result = validate_report_set(reports, self.schema)
        self.assertEqual(result["validation_state"], "BLOCKED")
        self.assertIn("compatibility_report", result["missing_report_types"])
        self.assertEqual(result["migration_gate"], "BLOCKED")

    def test_cross_report_run_id_mismatch_is_rejected(self):
        reports = make_reports()
        reports[-1]["migration_run_id"] = "different-run"
        result = validate_report_set(reports, self.schema)
        self.assertTrue(any(item["code"] == "RPTSET-013" for item in result["issues"]))
        self.assertEqual(result["migration_gate"], "BLOCKED")

    def test_duplicate_row_identity_is_rejected(self):
        reports = make_reports()
        reports[1]["rows"].append(dict(reports[1]["rows"][0]))
        reports[1]["row_count"] += 1
        result = validate_report_set(reports, self.schema)
        self.assertTrue(any("row_id is duplicated" in item["message"] for item in result["issues"]))

    def test_conflicting_source_pins_across_reports_are_rejected(self):
        reports = make_reports()
        reports[1]["source_pins"][0]["byte_sha256"] = "d" * 64
        result = validate_report_set(reports, self.schema)
        self.assertTrue(any(item["code"] == "RPTSET-008" for item in result["issues"]))

    def test_D_A_P_rows_are_separate_and_arithmetic_reconciles(self):
        reports = make_reports()
        result = validate_report_set(reports, self.schema)
        self.assertEqual(result["validation_state"], "PASS", result["issues"])
        reports[8]["rows"][2]["delta"] = 6
        result = validate_report_set(reports, self.schema)
        self.assertTrue(any("arithmetic delta" in item["message"] for item in result["issues"]))

    def test_uncertified_A_must_remain_null(self):
        reports = make_reports()
        reports[8]["rows"][1]["after_value"] = 1
        reports[8]["rows"][1]["delta"] = 1
        result = validate_report_set(reports, self.schema)
        self.assertTrue(any("uncertified A must remain null" in item["message"] for item in result["issues"]))

    def test_source_pin_bytes_are_verified_against_git(self):
        with tempfile.TemporaryDirectory() as temp:
            root, pin = make_git_source_root(Path(temp))
            reports = make_reports()
            for report in reports:
                report["source_pins"] = [dict(pin)]
            row = reports[0]["rows"][0]
            row.update({
                "repository": pin["repository"], "commit": pin["commit"],
                "path": pin["path"], "blob_sha": pin["blob_sha"],
                "byte_sha256": pin["byte_sha256"],
            })
            result = validate_report_set(reports, self.schema, root)
            self.assertEqual(result["source_pin_verification"], "VERIFIED", result["issues"])
            self.assertEqual(result["validation_state"], "PASS", result["issues"])
            self.assertEqual(result["migration_gate"], "BLOCKED")

    def test_revision_population_totals_are_cross_checked(self):
        reports = make_reports()
        result = validate_report_set(reports, self.schema)
        self.assertEqual(result["validation_state"], "PASS", result["issues"])
        reports[2]["totals"]["initial_rows_accounted"] = 2
        result = validate_report_set(reports, self.schema)
        self.assertTrue(any(item["code"] == "RPTSET-016" for item in result["issues"]))
        self.assertGreater(result["semantic_error_count"], 0)
        self.assertEqual(result["migration_gate"], "BLOCKED")

    def test_residual_later_revision_rows_must_remain_blocked(self):
        reports = make_reports()
        revision = reports[2]
        revision["rows"][0]["row_id"] = "REV-GAP-001"
        revision["rows"][0]["mapping_status"] = "provisional"
        revision["totals"].update({
            "initial_rows_accounted": 1,
            "initial_rows_in_review_status_register": 0,
            "initial_rows_in_residual_gap_register": 1,
            "review_status_register_total": 0,
            "residual_gap_register_total": 2,
            "non_initial_rows_total": 1,
            "non_initial_rows_in_review_status_register": 0,
            "non_initial_rows_in_residual_gap_register": 1,
            "non_initial_rows_by_mapping_status": {"confirmed": 0, "provisional": 1, "blocked": 0, "unmapped": 0},
            "mapping_status": "provisional_or_blocked",
            "source_revision_history_total": 2,
        })
        result = validate_report_set(reports, self.schema)
        self.assertTrue(any(
            item["code"] == "RPTSET-016" and "must remain blocked" in item["message"]
            for item in result["issues"]
        ))
        self.assertEqual(result["migration_gate"], "BLOCKED")

    def test_gate_requires_complete_reports_acceptance_and_verified_pins(self):
        with tempfile.TemporaryDirectory() as temp:
            root, pin = make_git_source_root(Path(temp))
            reports = make_reports()
            for report in reports:
                report["source_pins"] = [dict(pin)]
                report["status"] = "complete"
                report["acceptance"]["result"] = "pass"
                for check in report["acceptance"]["checks"]:
                    check["actual"] = "PASS"
                    check["result"] = "pass"
            reports[0]["rows"][0].update({
                "repository": pin["repository"], "commit": pin["commit"],
                "path": pin["path"], "blob_sha": pin["blob_sha"],
                "byte_sha256": pin["byte_sha256"],
            })
            result = validate_report_set(reports, self.schema, root)
            self.assertEqual(result["validation_state"], "PASS", result["issues"])
            self.assertEqual(result["migration_gate"], "PASS")
            self.assertEqual(result["migration_certification"], "ELIGIBLE_FOR_INDEPENDENT_REVIEW")


if __name__ == "__main__":
    unittest.main()
