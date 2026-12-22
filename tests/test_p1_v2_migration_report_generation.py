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
            self.assertEqual(summary["row_counts"]["source_pin_report"], 38)
            self.assertEqual(summary["source_pin_count"], 38)
            self.assertEqual(summary["total_rows"], 848)
            self.assertEqual(summary["row_counts"]["revision_map_report"], 75)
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
            revision_report = next(r for r in reports if r["report_type"] == "revision_map_report")
            self.assertEqual(revision_report["row_count"], 75)
            self.assertEqual(revision_report["totals"]["initial_rows_accounted"], 291)
            self.assertEqual(revision_report["totals"]["initial_rows_in_review_status_register"], 249)
            self.assertEqual(revision_report["totals"]["initial_rows_in_residual_gap_register"], 42)
            self.assertEqual(revision_report["totals"]["review_status_register_total"], 318)
            self.assertEqual(revision_report["totals"]["residual_gap_register_total"], 48)
            self.assertEqual(revision_report["totals"]["non_initial_rows_total"], 75)
            self.assertEqual(revision_report["totals"]["non_initial_rows_in_review_status_register"], 69)
            self.assertEqual(revision_report["totals"]["non_initial_rows_in_residual_gap_register"], 6)
            self.assertEqual(revision_report["totals"]["event_date_corrections_separate_total"], 9)
            self.assertEqual(revision_report["totals"]["source_revision_history_total"], 375)
            self.assertTrue(revision_report["totals"]["coverage_reconciled"])
            self.assertEqual(revision_report["totals"]["non_initial_rows_by_mapping_status"], {
                "confirmed": 0, "provisional": 68, "blocked": 7, "unmapped": 0
            })
            self.assertEqual(revision_report["totals"]["mapping_status"], "provisional_or_blocked")
            residual_later = [row for row in revision_report["rows"] if row["row_id"].startswith("REV-GAP-")]
            self.assertEqual(len(residual_later), 6)
            self.assertTrue(all(row["mapping_status"] == "blocked" for row in residual_later))
            self.assertTrue(all(row["proposed_revision_kind"] for row in residual_later))
            self.assertTrue(all("UNASSIGNED and NOT_APPLIED" in row["rationale"] for row in residual_later))
            compatibility = next(r for r in reports if r["report_type"] == "compatibility_report")
            self.assertEqual(compatibility["totals"], {
                "compatible": 22, "incompatible": 0, "not_applicable": 19, "not_tested": 1
            })
            untested = {r["consumer_id"] for r in compatibility["rows"]
                        if r["compatibility_result"] == "not_tested"}
            self.assertEqual(untested, {"COMP-042"})
            exceptions = next(r for r in reports if r["report_type"] == "indeterminacy_exception_report")
            self.assertEqual(exceptions["row_count"], 12)
            self.assertTrue(any(r["issue_id"] == "ISSUE-REVISION-COVERAGE" for r in exceptions["rows"]))
            self.assertTrue(any("12 listed issues" in limitation for limitation in exceptions["limitations"]))
            compatibility_issue = next(r for r in exceptions["rows"] if r["issue_id"] == "ISSUE-CONSUMER-PREVIEW-ONLY")
            self.assertIn("pass their data-contract and browser/touch checks on draft PRs", compatibility_issue["unknown_or_conflict"])
            self.assertIn("not production releases", compatibility_issue["unknown_or_conflict"])
            self.assertIn("COMP-042 report/output acceptance remains NOT_TESTED", compatibility_issue["unknown_or_conflict"])
            self.assertNotIn("consumer:black-square-r3-browser", compatibility_issue["subject_refs"])
            self.assertTrue(any("MIGRATION-LEGACY-CONSUMER-COMPATIBILITY-REPORT-2026-12-22.md" in ref
                                for ref in compatibility_issue["evidence_refs"]))
            self.assertFalse(any(r["issue_id"] == "ISSUE-SCHEMA-PROPOSED" for r in exceptions["rows"]))
            self.assertFalse(any(r["issue_id"] == "ISSUE-INDEPENDENT-REVIEW-DELTA" for r in exceptions["rows"]))
            target_issue = next(r for r in exceptions["rows"] if r["issue_id"] == "ISSUE-TARGET-CONSTRUCTION-INCOMPLETE")
            self.assertIn("29 canonical field-writing mappings are approved", target_issue["unknown_or_conflict"])
            source_lineage_issue = next(r for r in exceptions["rows"] if r["issue_id"] == "ISSUE-SOURCE-LINEAGE")
            self.assertIn("866 URL-bearing metadata-only source references", source_lineage_issue["unknown_or_conflict"])
            self.assertIn("zero source_version records", source_lineage_issue["unknown_or_conflict"])
            report_acceptance_issue = next(r for r in exceptions["rows"] if r["issue_id"] == "ISSUE-REPORT-ACCEPTANCE-NOT-RUN")
            self.assertIn("every report-specific acceptance result remains NOT_RUN", report_acceptance_issue["unknown_or_conflict"])
            source_pins = next(r for r in reports if r["report_type"] == "source_pin_report")
            self.assertTrue(any(r.get("path") == "fatality-ledger/p1-audit/P1-V2-FREEZE-2026-12-22-01.json" for r in source_pins["rows"]))
            
            self.assertTrue(any(r.get("path") == "fatality-ledger/p1-audit/INDEPENDENT-REVIEW-DELTA-PACKAGE-2026-12-22.md"
                                for r in source_pins["rows"]))
            self.assertTrue(any(r.get("path") == "fatality-ledger/p1-audit/INDEPENDENT-REVIEW-CREDIS-2026-12-21.md"
                                for r in source_pins["rows"]))
            self.assertEqual(exceptions["row_count"], 12)
            revision_issue = next(r for r in exceptions["rows"] if r["issue_id"] == "ISSUE-REVISION-COVERAGE")
            self.assertIn("375 revision-history records: 291 initial rows, 75 later revisions and nine separately crosswalked event-date corrections", revision_issue["unknown_or_conflict"])
            self.assertIn("remaining 42 initial and six later rows across 43 incidents", revision_issue["unknown_or_conflict"])
            self.assertTrue(any("REVISION-COVERAGE-GAP-REGISTER-2026-12-22.csv" in ref
                                for ref in revision_issue["evidence_refs"]))
            source_pins = next(r for r in reports if r["report_type"] == "source_pin_report")
            self.assertTrue(any(r.get("path") == "fatality-ledger/p1-audit/REVISION-COVERAGE-GAP-REGISTER-2026-12-22.csv"
                                for r in source_pins["rows"]))
            self.assertTrue(any(r.get("path") == "fatality-ledger/p1-audit/RESIDUAL-REVISION-DISPOSITION-PROPOSAL-2026-12-22.csv"
                                for r in source_pins["rows"]))
            self.assertTrue(any(r.get("path") == "fatality-ledger/p1-audit/RESIDUAL-REVISION-EVIDENCE-REVIEW-2026-12-22.md"
                                for r in source_pins["rows"]))
            self.assertTrue(any(r.get("path") == "fatality-ledger/p1-audit/FIRST-HISTORY-42-ROW-P-RECONCILIATION-2026-12-22.md"
                                for r in source_pins["rows"]))
            self.assertTrue(any(r.get("path") == "fatality-ledger/p1-audit/RESIDUAL-REVISION-DISPOSITION-PROPOSAL-2026-12-22.md"
                                for r in source_pins["rows"]))
            self.assertEqual(result["validation_state"], "PASS", result["issues"])
            self.assertEqual(result["migration_gate"], "BLOCKED")
            self.assertEqual(result["source_pin_verification"], "VERIFIED")
            self.assertEqual(result["report_count"], 10)
            self.assertEqual(result["migration_certification"], "NOT_RUN")
            self.assertTrue(all(report["status"] == "blocked" for report in reports))
            self.assertEqual(summary["target_schema_pin_count"], 13)
            self.assertTrue(all(len(report["target_pins"]) == 13 for report in reports))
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
