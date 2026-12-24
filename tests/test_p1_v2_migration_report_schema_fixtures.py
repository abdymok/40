import unittest

from scripts.run_p1_v2_migration_report_schema_fixtures import run


class MigrationReportSchemaFixtureRunnerTests(unittest.TestCase):
    def test_all_28_synthetic_scenarios_match_their_expected_outcomes(self):
        result, exit_code = run()
        self.assertEqual(exit_code, 0, result["mismatches"])
        self.assertEqual(result["fixtures_evaluated"], 28)
        self.assertEqual(result["expected_outcomes_matched"], 28)
        self.assertEqual(result["outcome_counts"], {"PASS": 13, "REJECT": 15})
        self.assertEqual(result["runner_execution_status"], "EXECUTED")
        self.assertEqual(result["fixture_pack_execution_status_before"], "NOT_RUN")
        self.assertEqual(result["fixture_pack_execution_status_after"], "NOT_RUN")
        self.assertFalse(result["fixture_pack_execution_status_mutated"])
        self.assertFalse(result["production_report_payloads_created"])
        self.assertEqual(result["production_migration_certification"], "NOT_RUN")

    def test_negative_fixtures_are_rejected_by_schema_or_semantics(self):
        result, exit_code = run()
        self.assertEqual(exit_code, 0)
        rejects = [row for row in result["results"] if row["expected_outcome"] == "REJECT"]
        self.assertEqual(len(rejects), 15)
        self.assertTrue(all(row["schema_errors"] or row["semantic_errors"] for row in rejects))


if __name__ == "__main__":
    unittest.main()
