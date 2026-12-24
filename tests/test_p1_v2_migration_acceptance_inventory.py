import copy
import json
import unittest
from pathlib import Path

from scripts.check_p1_v2_migration_acceptance_inventory import (
    PACK_SPECS,
    validate_pack_set,
)


ROOT = Path(__file__).resolve().parents[1]


def actual_pack_docs():
    return [
        (relative, json.loads((ROOT / relative).read_text(encoding="utf-8")))
        for relative, _, _ in PACK_SPECS
    ]


class MigrationAcceptanceInventoryTests(unittest.TestCase):
    def test_exact_seventy_scenarios_are_unique_and_remain_not_run(self):
        result = validate_pack_set(actual_pack_docs())
        self.assertEqual(result["state"], "PASS", result["issues"])
        self.assertEqual(result["scenario_spec_count"], 70)
        self.assertEqual(result["unique_scenario_id_count"], 70)
        self.assertEqual(result["expected_outcome_specifications"], {
            "PASS": 37, "REJECT": 33
        })
        self.assertEqual(result["scenario_execution_status"], "NOT_RUN")
        self.assertEqual(result["scenarios_executed"], 0)
        self.assertFalse(result["target_generation_authorized"])

    def test_execution_status_cannot_be_changed_to_pass(self):
        docs = actual_pack_docs()
        docs[0][1]["execution_status"] = "PASS"
        result = validate_pack_set(docs)
        self.assertIn("MAI-006", {item["code"] for item in result["issues"]})

    def test_duplicate_scenario_ids_are_rejected(self):
        docs = actual_pack_docs()
        docs[1][1]["fixtures"][0]["fixture_id"] = docs[0][1]["fixtures"][0]["fixture_id"]
        result = validate_pack_set(docs)
        self.assertIn("MAI-011", {item["code"] for item in result["issues"]})

    def test_unrecognized_expected_outcome_is_rejected(self):
        docs = actual_pack_docs()
        docs[2][1]["fixtures"][0]["expected_outcome"] = "BLOCKED"
        result = validate_pack_set(docs)
        self.assertIn("MAI-013", {item["code"] for item in result["issues"]})

    def test_scenario_cannot_claim_an_execution_result(self):
        docs = actual_pack_docs()
        docs[3][1]["fixtures"][0]["actual_outcome"] = "PASS"
        result = validate_pack_set(docs)
        self.assertIn("MAI-015", {item["code"] for item in result["issues"]})

    def test_record_payload_cannot_be_added_to_scenario_only_pack(self):
        docs = actual_pack_docs()
        docs[4][1]["fixtures"][0]["records"] = [{"record_type": "claim"}]
        result = validate_pack_set(docs)
        self.assertIn("MAI-016", {item["code"] for item in result["issues"]})

    def test_missing_pack_is_rejected(self):
        docs = actual_pack_docs()[:-1]
        result = validate_pack_set(docs)
        self.assertIn("MAI-001", {item["code"] for item in result["issues"]})


if __name__ == "__main__":
    unittest.main()
