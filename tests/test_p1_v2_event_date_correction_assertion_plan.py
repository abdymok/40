import copy
import tempfile
import unittest
from pathlib import Path

from scripts.check_p1_v2_event_date_correction_assertion_plan import (
    DEFAULT_CSV,
    build_plan,
    evaluate,
)


class EventDateCorrectionAssertionPlanTests(unittest.TestCase):
    def test_all_nine_corrections_reconcile_without_count_or_p_rewrite(self):
        result = evaluate(DEFAULT_CSV)
        self.assertEqual(result["state"], "PASS", result["issues"])
        self.assertEqual(result["correction_rows"], 9)
        self.assertEqual(result["unique_incidents"], 9)
        self.assertEqual(result["proposed_timing_assertions"], 18)
        self.assertEqual(result["active_event_time_assertions"], 9)
        self.assertFalse(result["production_data_mutated"])
        self.assertFalse(result["D_A_P_mutated"])

    def test_each_corrected_assertion_supersedes_its_original_and_only_one_is_active(self):
        import csv
        with DEFAULT_CSV.open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
        plan = build_plan(rows)
        for chain in plan["chains"]:
            self.assertFalse(chain["initial_event_time"]["active"])
            self.assertTrue(chain["corrected_event_time"]["active"])
            self.assertEqual(
                chain["corrected_event_time"]["supersedes_role"],
                "initial_assertion",
            )
            self.assertIsNone(chain["target_incident_entity_id"])
            self.assertIsNone(chain["initial_timing_assertion_id"])
            self.assertIsNone(chain["corrected_timing_assertion_id"])

    def test_plan_never_allocates_ids_or_generates_target_records(self):
        import csv
        with DEFAULT_CSV.open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
        plan = build_plan(rows)
        self.assertEqual(plan["state"], "PROPOSAL_ONLY_NOT_EXECUTABLE")
        self.assertFalse(plan["target_ids_allocated"])
        self.assertFalse(plan["target_records_generated"])
        self.assertFalse(plan["migration_executed"])

    def test_changed_event_date_pair_fails_closed(self):
        import csv
        with DEFAULT_CSV.open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
        rows[0]["corrected_event_date"] = "2026-10-24"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "corrections.csv"
            with path.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
            result = evaluate(path)
        self.assertEqual(result["state"], "FAIL")
        self.assertTrue(any("audited pair" in issue for issue in result["issues"]))

    def test_count_change_is_rejected(self):
        import csv
        with DEFAULT_CSV.open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))
        rows[0]["count_effect"] = "One additional death"
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "corrections.csv"
            with path.open("w", encoding="utf-8", newline="") as handle:
                writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
                writer.writeheader()
                writer.writerows(rows)
            result = evaluate(path)
        self.assertEqual(result["state"], "FAIL")
        self.assertTrue(any("count effect" in issue for issue in result["issues"]))


if __name__ == "__main__":
    unittest.main()
