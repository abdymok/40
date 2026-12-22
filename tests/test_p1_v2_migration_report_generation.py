import json
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts.generate_p1_v2_migration_reports import generate
from scripts.validate_p1_v2_migration_report_set import DEFAULT_SCHEMA, load_report_set, validate_report_set

ROOT = Path(__file__).resolve().parents[1]


class MigrationReportGenerationTests(unittest.TestCase):
    def test_generates_ten_blocked_reports_from_exact_pins_and_validator_accepts_structure(self):
        audit_commit = subprocess.run(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"],
            check=True, capture_output=True, text=True,
        ).stdout.strip()
        schema = json.loads(DEFAULT_SCHEMA.read_text(encoding="utf-8"))
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "reports"
            summary = generate(ROOT, audit_commit, output)
            self.assertEqual(summary["report_count"], 10)
            self.assertEqual(summary["row_counts"]["incident_preservation_report"], 291)
            self.assertEqual(summary["row_counts"]["revision_map_report"], 69)
            self.assertEqual(summary["row_counts"]["null_effective_date_report"], 61)
            self.assertEqual(summary["row_counts"]["partial_inclusion_report"], 9)
            self.assertEqual(summary["row_counts"]["historical_p_inventory_report"], 233)
            self.assertEqual(summary["row_counts"]["delayed_death_timing_report"], 84)
            self.assertEqual(summary["row_counts"]["before_after_arithmetic_report"], 3)
            self.assertEqual(summary["row_counts"]["compatibility_report"], 42)
            self.assertTrue(summary["all_reports_blocked"])
            self.assertTrue(summary["all_acceptance_not_run"])
            self.assertFalse(summary["target_v2_records_generated"])
            self.assertFalse(summary["production_data_mutated"])

            reports = load_report_set(output)
            result = validate_report_set(reports, schema, ROOT)
            compatibility = next(r for r in reports if r["report_type"] == "compatibility_report")
            self.assertEqual(compatibility["totals"], {
                "compatible": 20, "incompatible": 0, "not_applicable": 19, "not_tested": 3
            })
            untested = {r["consumer_id"] for r in compatibility["rows"]
                        if r["compatibility_result"] == "not_tested"}
            self.assertEqual(untested, {"COMP-036", "COMP-039", "COMP-042"})
            exceptions = next(r for r in reports if r["report_type"] == "indeterminacy_exception_report")
            self.assertEqual(exceptions["row_count"], 12)
            self.assertTrue(any(r["issue_id"] == "ISSUE-REVISION-COVERAGE" for r in exceptions["rows"]))
            self.assertTrue(any("12 listed issues" in limitation for limitation in exceptions["limitations"]))
            compatibility_issue = next(r for r in exceptions["rows"] if r["issue_id"] == "ISSUE-COMPATIBILITY-UNTESTED")
            self.assertNotIn("consumer:ledger-readme-status-note", compatibility_issue["subject_refs"])
            self.assertNotIn("consumer:black-square-r3-browser", compatibility_issue["subject_refs"])
            source_pins = next(r for r in reports if r["report_type"] == "source_pin_report")
            review_delta = next(r for r in exceptions["rows"] if r["issue_id"] == "ISSUE-INDEPENDENT-REVIEW-DELTA")
            self.assertIn("Credis returned PASS on 21 Dec 2026", review_delta["unknown_or_conflict"])
            self.assertIn("do not repeat the original A–D review", review_delta["action_required"])
            self.assertTrue(any("INDEPENDENT-REVIEW-CREDIS-2026-12-21.md" in ref
                                for ref in review_delta["evidence_refs"]))
            self.assertTrue(any("INDEPENDENT-REVIEW-DELTA-PACKAGE-2026-12-22.md" in ref
                                for ref in review_delta["evidence_refs"]))
            self.assertTrue(any(r.get("path") == "fatality-ledger/p1-audit/INDEPENDENT-REVIEW-DELTA-PACKAGE-2026-12-22.md"
                                for r in source_pins["rows"]))
            self.assertTrue(any(r.get("path") == "fatality-ledger/p1-audit/INDEPENDENT-REVIEW-CREDIS-2026-12-21.md"
                                for r in source_pins["rows"]))
            self.assertEqual(exceptions["row_count"], 12)
            revision_issue = next(r for r in exceptions["rows"] if r["issue_id"] == "ISSUE-REVISION-COVERAGE")
            self.assertIn("remaining 48 source revisions across 43 incidents", revision_issue["unknown_or_conflict"])
            self.assertIn("318-row review-status register accounts for 249 initial and 69 non-initial rows", revision_issue["unknown_or_conflict"])
            self.assertTrue(any("REVISION-COVERAGE-GAP-REGISTER-2026-12-22.csv" in ref
                                for ref in revision_issue["evidence_refs"]))
            source_pins = next(r for r in reports if r["report_type"] == "source_pin_report")
            self.assertTrue(any(r.get("path") == "fatality-ledger/p1-audit/REVISION-COVERAGE-GAP-REGISTER-2026-12-22.csv"
                                for r in source_pins["rows"]))
            self.assertEqual(result["validation_state"], "PASS", result["issues"])
            self.assertEqual(result["migration_gate"], "BLOCKED")
            self.assertEqual(result["source_pin_verification"], "VERIFIED")
            self.assertEqual(result["report_count"], 10)
            self.assertEqual(result["migration_certification"], "NOT_RUN")
            self.assertTrue(all(report["status"] == "blocked" for report in reports))
            self.assertTrue(all(report["acceptance"]["result"] == "not_run" for report in reports))
            self.assertTrue(all(not row["target_refs"] for report in reports for row in report["rows"]))

    def test_report_generation_does_not_change_working_tree(self):
        before = subprocess.run(
            ["git", "-C", str(ROOT), "status", "--porcelain"],
            check=True, capture_output=True, text=True,
        ).stdout
        audit_commit = subprocess.run(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"],
            check=True, capture_output=True, text=True,
        ).stdout.strip()
        with tempfile.TemporaryDirectory() as temp:
            generate(ROOT, audit_commit, Path(temp) / "reports")
        after = subprocess.run(
            ["git", "-C", str(ROOT), "status", "--porcelain"],
            check=True, capture_output=True, text=True,
        ).stdout
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
