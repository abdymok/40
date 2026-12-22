import json
import os
import subprocess
import tempfile
import unittest
from pathlib import Path

from scripts.generate_p1_v2_migration_reports import generate
from scripts.validate_p1_v2_migration_report_set import DEFAULT_SCHEMA, load_report_set, validate_report_set

ROOT = Path(__file__).resolve().parents[1]
CANDIDATE_MANIFEST = Path(os.environ.get("P1_V2_CANDIDATE_MANIFEST", "build/candidate-generation-manifest.json"))


class CandidateMigrationReportIntegrationTests(unittest.TestCase):
    def test_ten_reports_record_candidate_state_without_claiming_production_acceptance(self):
        candidate = json.loads(CANDIDATE_MANIFEST.read_text(encoding="utf-8"))
        audit_commit = subprocess.run(
            ["git", "-C", str(ROOT), "rev-parse", "HEAD"],
            check=True, capture_output=True, text=True,
        ).stdout.strip()
        with tempfile.TemporaryDirectory() as temp:
            output = Path(temp) / "reports"
            summary = generate(ROOT, audit_commit, output, CANDIDATE_MANIFEST)
            self.assertEqual(summary["report_count"], 10)
            self.assertTrue(summary["candidate_v2_records_generated"])
            self.assertEqual(summary["candidate_generation_state"], "CANDIDATE_ONLY_NOT_PRODUCTION")
            self.assertEqual(summary["candidate_record_counts"], candidate["record_counts"])
            self.assertEqual(summary["total_rows"], 848)
            self.assertTrue(summary["all_reports_blocked"])
            self.assertEqual(summary["source_pin_count"], 38)
            self.assertEqual(summary["target_schema_pin_count"], 13)
            self.assertTrue(summary["all_acceptance_not_run"])
            self.assertFalse(summary["target_v2_records_generated"])
            self.assertFalse(summary["production_data_mutated"])

            reports = load_report_set(output)
            schema = json.loads(DEFAULT_SCHEMA.read_text(encoding="utf-8"))
            result = validate_report_set(reports, schema, ROOT)
            self.assertEqual(result["validation_state"], "PASS", result["issues"])
            self.assertEqual(result["migration_gate"], "BLOCKED")
            self.assertEqual(result["migration_certification"], "NOT_RUN")
            self.assertTrue(all(r["status"] == "blocked" for r in reports))
            self.assertTrue(all(r["acceptance"]["result"] == "not_run" for r in reports))
            self.assertTrue(all(not row["target_refs"] for report in reports for row in report["rows"]))
            self.assertTrue(all(any("staging-only candidate set exists" in item for item in report["limitations"])
                                for report in reports))
            self.assertTrue(all("schema/DSL contract is frozen" in report["limitations"][2] for report in reports))
            incident_report = next(r for r in reports if r["report_type"] == "incident_preservation_report")
            self.assertIn("Staging candidate incident records exist", incident_report["issues"][0]["description"])


if __name__ == "__main__":
    unittest.main()
