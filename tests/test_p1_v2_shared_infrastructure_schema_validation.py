import copy
import unittest
from pathlib import Path

from scripts.validate_p1_v2_shared_infrastructure_schemas import (
    DEFAULT_FIXTURE,
    DEFAULT_SCHEMA,
    RECORD_TYPES,
    load_validators,
    validate_fixture_pack,
    validate_record,
)

import json


class SharedInfrastructureSchemaValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.validators = load_validators(DEFAULT_SCHEMA)
        cls.pack = json.loads(DEFAULT_FIXTURE.read_text(encoding="utf-8"))
        cls.positive_records = {}
        for fixture in cls.pack["fixtures"]:
            if fixture.get("expected") != "PASS":
                continue
            for record in fixture.get("records", []):
                if isinstance(record, dict) and record.get("record_type") in RECORD_TYPES:
                    cls.positive_records.setdefault(record["record_type"], record)

    def test_all_three_shared_infrastructure_record_families_have_positive_fixtures(self):
        self.assertEqual(set(self.positive_records), set(RECORD_TYPES))

    def test_positive_fixture_records_pass_the_actual_json_schemas(self):
        for record_type, record in self.positive_records.items():
            with self.subTest(record_type=record_type):
                self.assertEqual(validate_record(record, self.validators), [])

    def test_missing_required_property_is_rejected_for_each_record_family(self):
        schema = json.loads(DEFAULT_SCHEMA.read_text(encoding="utf-8"))
        for record_type in RECORD_TYPES:
            required = [name for name in schema["$defs"][record_type].get("required", []) if name != "record_type"]
            self.assertTrue(required, f"{record_type} must declare a required non-discriminator property")
            mutated = copy.deepcopy(self.positive_records[record_type])
            mutated.pop(required[0], None)
            with self.subTest(record_type=record_type, missing=required[0]):
                self.assertTrue(validate_record(mutated, self.validators))

    def test_complete_fixture_pack_has_no_schema_errors_in_expected_pass_cases(self):
        result = validate_fixture_pack(DEFAULT_FIXTURE, DEFAULT_SCHEMA)
        self.assertEqual(result["status"], "PASS", result["positive_fixture_schema_errors"])
        self.assertEqual(result["positive_fixture_schema_error_count"], 0)
        self.assertEqual(result["missing_positive_fixture_types"], [])
        self.assertTrue(result["read_only"])
        self.assertFalse(result["registry_mutated"])
        self.assertEqual(result["schema_status"], "PROPOSED_NOT_FROZEN")


if __name__ == "__main__":
    unittest.main()
