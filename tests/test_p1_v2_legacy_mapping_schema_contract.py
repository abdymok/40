import json
import unittest
from pathlib import Path
from jsonschema import Draft202012Validator

SCHEMA_PATH = Path("fatality-ledger/schemas/p1-v2-tranche-three-governance-migration-records-1.0-proposed.schema.json")

class LegacyMappingSchemaContractTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        schema = json.loads(SCHEMA_PATH.read_text(encoding="utf-8"))
        # Validate against the full schema so local #/$defs references resolve at the document root.
        cls.validator = Draft202012Validator(schema)

    def target(self, approval_ref=None):
        return {
            "target_record_type": "incident",
            "target_field_path": "/legacy_field_captures",
            "justification": "Synthetic proposal fixture only.",
            "transformation": {
                "transformation_id": "raw_capture_v1",
                "version": "0.1.0-proposed",
                "operation": "presence_aware_raw_capture",
                "specification": "Preserve exact token bytes and tri-state presence.",
                "deterministic": True,
                "pure": True,
                "test_refs": [{
                    "locator_type": "git_commit",
                    "locator_value": "https://github.com/abdymok/40/blob/HEAD/tests/test_p1_v2_legacy_mapping_schema_contract.py",
                    "content_digest": None, "captured_at": None, "source_version_id": None,
                }],
            },
            "evidence_refs": [{
                "locator_type": "git_commit",
                "locator_value": "https://github.com/abdymok/40/blob/e2b1390884c56db3f3708ede7a8ff8482d1af8f6/fatality-ledger/incidents.json",
                "content_digest": None, "captured_at": None, "source_version_id": None,
            }],
            "approval_ref": approval_ref,
        }

    def record(self):
        return {
            "schema_version": "2.0", "record_type": "legacy_mapping",
            "legacy_mapping_id": "lmap_00000000-0000-4000-8000-000000000001",
            "source_pin": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6:fatality-ledger/incidents.json",
            "source_file_path": "fatality-ledger/incidents.json",
            "source_record_type": "incident", "source_record_id": "INCIDENT-1",
            "source_field_path": "/documented_deaths",
            "legacy_value_raw": {
                "presence_state": "present", "parsed_value": 1,
                "source_commit": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
                "source_file_path": "fatality-ledger/incidents.json",
                "source_record_id": "INCIDENT-1", "source_field_path": "/documented_deaths",
                "raw_token_sha256": "a" * 64,
            },
            "mapping_status": "provisional", "evidence_refs": [],
            "rationale": "Synthetic proposal fixture; not a mapping approval.",
            "exception_issue_id": None, "supersedes_mapping_id": None,
            "recorded_at": "2026-12-22T00:00:00Z", "recorded_by": None,
            "source_schema_ref": "legacy-v1", "target_schema_ref": "v2-proposed",
            "mapping_cardinality": "one_to_one", "mapping_group_id": None,
            "cardinality_rule": None, "proposed_targets": [self.target()],
            "many_to_one_reconciliation_ref": None,
        }

    def errors(self, record):
        return list(self.validator.iter_errors(record))

    def test_provisional_one_to_one_can_be_recorded_without_fabricated_approval(self):
        self.assertEqual(self.errors(self.record()), [])

    def test_confirmed_mapping_requires_nonempty_target_approval_reference(self):
        record = self.record(); record["mapping_status"] = "confirmed"
        self.assertTrue(self.errors(record))
        record["proposed_targets"][0]["approval_ref"] = "decision:field-mapping-approval-001"
        self.assertEqual(self.errors(record), [])

    def test_variable_one_to_many_requires_group_rule_and_target(self):
        record = self.record()
        record["mapping_cardinality"] = "one_to_many_variable"
        record["mapping_group_id"] = "group:sources"
        record["cardinality_rule"] = "expand_source_objects_in_source_order_without_url_deduplication"
        self.assertEqual(self.errors(record), [])
        record["cardinality_rule"] = None
        self.assertTrue(self.errors(record))
        record["cardinality_rule"] = "expand_source_objects_in_source_order_without_url_deduplication"
        record["proposed_targets"] = []
        self.assertTrue(self.errors(record))

    def test_fixed_one_to_many_requires_group_and_multiple_targets(self):
        record = self.record()
        record["mapping_cardinality"] = "one_to_many"
        record["mapping_group_id"] = "group:example"
        record["proposed_targets"] = [self.target(), self.target()]
        self.assertEqual(self.errors(record), [])
        record["mapping_group_id"] = None
        self.assertTrue(self.errors(record))
        record["mapping_group_id"] = "group:example"
        record["proposed_targets"] = [self.target()]
        self.assertTrue(self.errors(record))

    def test_many_to_one_requires_group_rule_and_reconciliation_review(self):
        record = self.record()
        record["mapping_cardinality"] = "many_to_one"
        record["mapping_group_id"] = "group:source-ids"
        record["cardinality_rule"] = "preserve_items_in_parent_raw_array_by_source_ordinal"
        record["many_to_one_reconciliation_ref"] = "review_00000000-0000-4000-8000-000000000001"
        self.assertEqual(self.errors(record), [])
        record["many_to_one_reconciliation_ref"] = None
        self.assertTrue(self.errors(record))

    def test_one_to_one_rejects_group_or_cardinality_rule_metadata(self):
        record = self.record(); record["mapping_group_id"] = "group:unexpected"
        self.assertTrue(self.errors(record))
        record = self.record(); record["cardinality_rule"] = "unexpected"
        self.assertTrue(self.errors(record))

    def test_unmapped_requires_issue_and_zero_targets(self):
        record = self.record()
        record["mapping_status"] = "unmapped"
        record["mapping_cardinality"] = "unmapped"
        record["exception_issue_id"] = "iss_00000000-0000-4000-8000-000000000001"
        record["proposed_targets"] = []
        self.assertEqual(self.errors(record), [])
        record["mapping_cardinality"] = "one_to_one"
        self.assertTrue(self.errors(record))
        record["mapping_cardinality"] = "unmapped"
        record["proposed_targets"] = [self.target()]
        self.assertTrue(self.errors(record))

if __name__ == "__main__":
    unittest.main()
