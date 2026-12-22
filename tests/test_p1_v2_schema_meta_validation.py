import json
import unittest
from pathlib import Path

from jsonschema import Draft202012Validator

from scripts.check_p1_v2_schema_meta_validation import DRAFT, evaluate_schemas, run


class SchemaMetaValidationTests(unittest.TestCase):
    def test_all_proposed_schemas_pass_draft_2020_12_meta_validation(self):
        result, code = run()
        self.assertEqual(code, 0, result["issues"])
        self.assertEqual(result["state"], "PASS")
        self.assertEqual(result["schema_count"], 9)
        self.assertEqual(result["meta_valid_schema_count"], 9)
        self.assertEqual(result["unique_schema_id_count"], 9)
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

    def test_legacy_mapping_required_fields_are_declared(self):
        schema = json.loads(Path(
            "fatality-ledger/schemas/p1-v2-tranche-three-governance-migration-records-1.0-proposed.schema.json"
        ).read_text(encoding="utf-8"))
        definition = schema["$defs"]["legacy_mapping"]
        undeclared = sorted(set(definition.get("required", [])) - set(definition.get("properties", {})))
        self.assertEqual(undeclared, [])


class HistoricalPReportSchemaTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.schema = json.loads(Path(
            "fatality-ledger/schemas/p1-v2-ten-migration-reports-1.0-proposed.schema.json"
        ).read_text(encoding="utf-8"))
        cls.validator = Draft202012Validator(cls.schema)

    def report(self, row):
        return {
            "report_schema_version": "1.0-proposed",
            "report_type": "historical_p_inventory_report",
            "report_id": "RPT-06-SCHEMA-TEST",
            "migration_run_id": "p1-v2-schema-test",
            "generated_at": "2026-12-22T03:46:00Z",
            "status": "incomplete",
            "source_pins": [{
                "repository": "abdymok/40",
                "commit": "0" * 40,
                "path": "fixture.csv",
                "blob_sha": "0" * 40,
                "byte_sha256": "0" * 64
            }],
            "target_pins": [],
            "methodology_ref": None,
            "row_count": 1,
            "rows": [row],
            "totals": {},
            "limitations": ["Synthetic schema-shape test only."],
            "issues": [],
            "acceptance": {
                "criteria_version": "RPT-06-v1.1",
                "checks": [],
                "result": "blocked"
            }
        }

    def checkpoint(self):
        return {
            "row_id": "p-checkpoint-2026-10-11",
            "source_refs": ["P-CHECKPOINT-INVENTORY-2026-12-21.csv#row=2"],
            "target_refs": [],
            "row_status": "preserved",
            "checkpoint_id": "P-2026-10-11-APPROX-80",
            "publication_series_id": "ukraine-public-minimum",
            "published_at": "2026-10-11",
            "published_at_precision": "date",
            "published_at_original_expression": "11 October 2026",
            "as_of_date": "2026-10-11",
            "as_of_date_precision": "date",
            "published_total": 80,
            "published_total_raw": "≈80",
            "published_total_qualifier": "approximate",
            "publication_status": "published",
            "publication_evidence_refs": [{
                "locator_type": "method_page_snapshot",
                "locator_value": "method/index.html#2026-10-11",
                "content_digest": None,
                "captured_at": None,
                "source_version_id": None
            }],
            "methodology_ref": "method/index.html",
            "composition_status": "partial",
            "predecessor_checkpoint_ref": None,
            "transition_ref": "P-TRANSITION-80-82"
        }

    def component(self):
        return {
            "row_id": "p-component-chabany-removal",
            "source_refs": ["STAGE-127-CHECKPOINT.md"],
            "target_refs": [],
            "row_status": "preserved",
            "transition_id": "P-TRANSITION-101-98-CHABANY",
            "component_id": "P-COMPONENT-CHABANY-REMOVAL",
            "component_kind": "aggregate",
            "component_event_kind": "publication_removal",
            "incident_ref": None,
            "from_total": 101,
            "to_total": 98,
            "signed_delta": -3,
            "direction": "removal",
            "raw_increment": "-3",
            "quantity": 3,
            "quantity_status": "known",
            "evidence_refs": ["STAGE-127-CHECKPOINT.md"],
            "lineage_refs": ["P-TRANSITION-98-105"]
        }

    def test_approximate_checkpoint_and_withdrawal_metadata_are_representable(self):
        row = self.checkpoint()
        row["published_total_raw"] = "≈500"
        row["published_total"] = 500
        row["published_total_qualifier"] = "approximate"
        row["publication_status"] = "withdrawn"
        self.assertEqual(list(self.validator.iter_errors(self.report(row))), [])

    def test_negative_transition_uses_direction_and_signed_delta(self):
        self.assertEqual(list(self.validator.iter_errors(self.report(self.component()))), [])

    def test_approximate_checkpoint_without_qualifier_is_rejected(self):
        row = self.checkpoint()
        del row["published_total_qualifier"]
        self.assertTrue(list(self.validator.iter_errors(self.report(row))))

    def test_negative_absolute_quantity_is_rejected(self):
        row = self.component()
        row["quantity"] = -3
        self.assertTrue(list(self.validator.iter_errors(self.report(row))))

    def test_component_requires_explicit_direction(self):
        row = self.component()
        del row["direction"]
        self.assertTrue(list(self.validator.iter_errors(self.report(row))))




if __name__ == "__main__":
    unittest.main()
