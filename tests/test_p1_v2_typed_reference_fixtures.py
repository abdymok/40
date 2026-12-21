import json
import unittest
from pathlib import Path

from scripts.check_p1_v2_typed_reference_fixtures import evaluate_fixture, load_id_prefixes, run


class TypedReferenceFixtureTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.prefixes = load_id_prefixes(Path("fatality-ledger/schemas"))

    def test_namespace_prefixes_are_read_from_proposed_schemas(self):
        self.assertEqual(self.prefixes["claim"], "clm_")
        self.assertEqual(self.prefixes["claim_source_link"], "csl_")
        self.assertEqual(self.prefixes["source"], "src_")

    def test_fixed_target_string_passes(self):
        value = "clm_00000000-0000-4000-8000-000000000001"
        result = evaluate_fixture({
            "id": "T1", "expected": "PASS",
            "field_contract": {"allowed_record_types": ["claim"], "representation": "string"},
            "value": value,
            "dataset_records": [{"record_type": "claim", "record_id": value}],
            "pinned_record_refs": [{"record_type": "claim", "record_id": value}],
        }, self.prefixes)
        self.assertEqual(result["actual"], "PASS")

    def test_bare_string_in_multi_target_field_uses_ref001(self):
        value = "clm_00000000-0000-4000-8000-000000000001"
        result = evaluate_fixture({
            "id": "T2", "expected": "REJECT",
            "field_contract": {"allowed_record_types": ["claim", "claim_source_link"], "representation": "array[typed_reference]"},
            "value": [value], "dataset_records": [], "pinned_record_refs": [],
        }, self.prefixes)
        self.assertIn("V2-REF-001", {x["code"] for x in result["findings"]})

    def test_type_namespace_mismatch_uses_ref002(self):
        value = "csl_00000000-0000-4000-8000-000000000001"
        result = evaluate_fixture({
            "id": "T3", "expected": "REJECT",
            "field_contract": {"allowed_record_types": ["claim"], "representation": "array[typed_reference]"},
            "value": [{"record_type": "claim", "record_id": value}],
            "dataset_records": [], "pinned_record_refs": [],
        }, self.prefixes)
        self.assertIn("V2-REF-002", {x["code"] for x in result["findings"]})

    def test_duplicate_reference_uses_ref004(self):
        value = "clm_00000000-0000-4000-8000-000000000001"
        ref = {"record_type": "claim", "record_id": value}
        result = evaluate_fixture({
            "id": "T4", "expected": "REJECT",
            "field_contract": {"allowed_record_types": ["claim"], "representation": "array[typed_reference]"},
            "value": [ref, ref],
            "dataset_records": [ref], "pinned_record_refs": [ref],
        }, self.prefixes)
        self.assertIn("V2-REF-004", {x["code"] for x in result["findings"]})

    def test_missing_target_is_blocked_with_ref003(self):
        ref = {"record_type": "claim", "record_id": "clm_00000000-0000-4000-8000-000000000099"}
        result = evaluate_fixture({
            "id": "T5", "expected": "BLOCK",
            "field_contract": {"allowed_record_types": ["claim"], "representation": "array[typed_reference]"},
            "value": [ref], "dataset_records": [], "pinned_record_refs": [],
        }, self.prefixes)
        self.assertIn("V2-REF-003", {x["code"] for x in result["findings"]})

    def test_target_outside_pin_is_blocked_with_ref005(self):
        ref = {"record_type": "claim", "record_id": "clm_00000000-0000-4000-8000-000000000099"}
        result = evaluate_fixture({
            "id": "T6", "expected": "BLOCK",
            "field_contract": {"allowed_record_types": ["claim"], "representation": "array[typed_reference]"},
            "value": [ref], "dataset_records": [ref], "pinned_record_refs": [],
        }, self.prefixes)
        self.assertIn("V2-REF-005", {x["code"] for x in result["findings"]})

    def test_complete_typed_reference_fixture_pack_matches(self):
        path = Path("fatality-ledger/fixtures/v2-evidence-model/typed-reference-fixtures-v0.1.0-proposed.json")
        if not path.exists():
            self.skipTest("repository fixture pack is not present in this test environment")
        result, exit_code = run(path, Path("fatality-ledger/schemas"))
        self.assertEqual(exit_code, 0, json.dumps(result["mismatches"], indent=2))
        self.assertEqual(result["fixtures_evaluated"], 11)
        self.assertEqual(result["expected_outcomes_matched"], 11)
        self.assertFalse(result["fixture_pack_execution_status_mutated"])


if __name__ == "__main__":
    unittest.main()
