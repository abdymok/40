"""Inventory checks for the proposed ten-report fixture pack.

These tests verify pack identity and completeness only. They do not execute
report acceptance scenarios or change the fixture pack's NOT_RUN status.
"""
import json
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
PACK = (
    ROOT
    / "fatality-ledger/fixtures/v2-evidence-model/"
    "ten-migration-report-schema-fixtures-v0.2.0-proposed.json"
)


class TenMigrationReportFixtureInventoryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.pack = json.loads(PACK.read_text(encoding="utf-8"))
        cls.fixtures = cls.pack["fixtures"]

    def test_pack_version_and_execution_state_are_explicit(self):
        self.assertEqual(self.pack["fixture_pack"], "ten-migration-report-schema-acceptance")
        self.assertEqual(self.pack["fixture_pack_version"], "0.2.0-proposed")
        self.assertEqual(self.pack["execution_status"], "NOT_RUN")
        self.assertIsNone(self.pack["validator_version"])
        self.assertIsNone(self.pack["canonicalization"])

    def test_fixture_ids_are_unique_and_contiguous(self):
        ids = [item["fixture_id"] for item in self.fixtures]
        self.assertEqual(len(ids), 24)
        self.assertEqual(len(set(ids)), 24)
        self.assertEqual(ids, [f"MRPT-{number:03d}" for number in range(1, 25)])

    def test_twenty_baseline_scenarios_cover_all_ten_report_types(self):
        baseline = self.fixtures[:20]
        self.assertEqual(len(baseline), 20)
        for index in range(0, 20, 2):
            pair = baseline[index:index + 2]
            self.assertEqual([item["expected_outcome"] for item in pair], ["PASS", "REJECT"])
            self.assertIn("_valid", pair[0]["scenario"])
            self.assertIn("_", pair[1]["scenario"])

    def test_four_v02_scenarios_extend_historical_p_boundary_coverage(self):
        extras = self.fixtures[20:]
        self.assertEqual(
            [item["scenario"] for item in extras],
            [
                "historical_p_approximate_withdrawn_checkpoint_valid",
                "historical_p_negative_removal_component_valid",
                "historical_p_approximate_checkpoint_missing_qualifier",
                "historical_p_removal_negative_quantity",
            ],
        )
        self.assertEqual(
            [item["expected_outcome"] for item in extras],
            ["PASS", "PASS", "REJECT", "REJECT"],
        )

    def test_fixture_descriptions_are_not_execution_results(self):
        self.assertTrue(all(item.get("acceptance_criterion") for item in self.fixtures))
        self.assertTrue(all(item.get("expected_outcome") in {"PASS", "REJECT"} for item in self.fixtures))
        self.assertEqual(self.pack["execution_status"], "NOT_RUN")


if __name__ == "__main__":
    unittest.main()
