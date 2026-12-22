import unittest

from scripts.check_p1_v2_schema_meta_validation import DRAFT, evaluate_schemas, run


class SchemaMetaValidationTests(unittest.TestCase):
    def test_all_proposed_schemas_pass_draft_2020_12_meta_validation(self):
        result, code = run()
        self.assertEqual(code, 0, result["issues"])
        self.assertEqual(result["state"], "PASS")
        self.assertEqual(result["schema_count"], 8)
        self.assertEqual(result["meta_valid_schema_count"], 8)
        self.assertEqual(result["unique_schema_id_count"], 8)
        self.assertGreater(result["internal_references_checked"], 0)
        self.assertEqual(result["broken_internal_references"], [])
        self.assertEqual(result["external_references"], [])
        self.assertEqual(result["production_schema_approval"], "NOT_RUN")

    def test_invalid_schema_keyword_is_rejected_by_meta_schema(self):
        result = evaluate_schemas([
            ("bad.schema.json", {"$schema": DRAFT, "$id": "bad.schema.json", "type": "not-a-json-schema-type"})
        ])
        self.assertEqual(result["state"], "REJECT")
        self.assertTrue(any("meta-schema validation failed" in x for x in result["issues"]))

    def test_broken_internal_reference_is_rejected(self):
        result = evaluate_schemas([
            ("broken.schema.json", {"$schema": DRAFT, "$id": "broken.schema.json", "$ref": "#/$defs/missing", "$defs": {}})
        ])
        self.assertEqual(result["state"], "REJECT")
        self.assertEqual(len(result["broken_internal_references"]), 1)

    def test_external_reference_is_blocked_without_retrieval_pin(self):
        result = evaluate_schemas([
            ("external.schema.json", {"$schema": DRAFT, "$id": "external.schema.json", "$ref": "https://example.invalid/other.schema.json"})
        ])
        self.assertEqual(result["state"], "BLOCKED")
        self.assertEqual(len(result["external_references"]), 1)

    def test_duplicate_schema_ids_are_rejected(self):
        result = evaluate_schemas([
            ("one.schema.json", {"$schema": DRAFT, "$id": "same.schema.json", "type": "object"}),
            ("two.schema.json", {"$schema": DRAFT, "$id": "same.schema.json", "type": "object"}),
        ])
        self.assertEqual(result["state"], "REJECT")
        self.assertTrue(any("duplicate $id" in x for x in result["issues"]))


if __name__ == "__main__":
    unittest.main()
