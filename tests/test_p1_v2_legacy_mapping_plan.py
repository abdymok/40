import json
import unittest

from scripts.check_p1_v2_legacy_mapping_plan import validate_mapping_plan


def plan(mappings=None):
    rows = mappings if mappings is not None else [{
        "mapping_id": "MAP-001",
        "source_record_family": "incident",
        "source_pointer_template": "/incident_date",
        "source_presence_policy": "preserve_present_null_absent",
        "disposition": "provisional",
        "cardinality": "one_to_one",
        "candidate_target_record_family": "timing_assertion",
        "candidate_target_field": "event_occurrence_date",
        "justification": "Candidate only; source evidence and target contract require review.",
        "mapping_executed": False,
    }]
    return {
        "mapping_plan_version": "0.1.0-proposed",
        "status": "PROPOSED",
        "execution_status": "NOT_RUN",
        "target_generation_authorized": False,
        "transformation_dsl_status": "FROZEN",
        "target_schema_status": "FROZEN",
        "source_pin": {
            "commit": "e2b1390884c56db3f3708ede7a8ff8482d1af8f6",
            "path": "fatality-ledger/incidents.json",
            "blob_sha": "a" * 40,
            "content_sha256": "b" * 64,
        },
        "target_schema_file_pins": [{
            "commit": "e" * 40,
            "path": "fatality-ledger/schemas/p1-v2-core-evidence-records-1.0-proposed.schema.json",
            "blob_sha": "f" * 40,
            "status": "FROZEN",
        }],
        "target_schema_registry_pin": {
            "commit": "c" * 40,
            "path": "fatality-ledger/config/p1-v2-record-family-schema-registry-0.1.0.json",
            "blob_sha": "d" * 40,
            "status": "FROZEN",
        },
        "source_field_templates": [
            {"source_record_family": row["source_record_family"],
             "source_pointer_template": row["source_pointer_template"]}
            for row in rows
        ],
        "mappings": rows,
    }


class LegacyMappingPlanTests(unittest.TestCase):
    def test_valid_provisional_plan_passes_without_authorizing_generation(self):
        result = validate_mapping_plan(plan())
        self.assertEqual(result["state"], "PASS", result["issues"])
        self.assertFalse(result["target_generation_authorized"])
        self.assertEqual(result["mapping_execution"], "NOT_RUN")
        self.assertTrue(result["read_only"])
        self.assertFalse(result["production_data_mutated"])

    def test_current_plan_has_no_blocked_templates_and_no_confirmed_mappings(self):
        from pathlib import Path
        current = json.loads(Path(
            "fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json"
        ).read_text(encoding="utf-8"))
        result = validate_mapping_plan(current)
        self.assertEqual(result["state"], "PASS", result["issues"])
        self.assertEqual(sum(x["disposition"] == "blocked" for x in current["mappings"]), 0)
        self.assertEqual(sum(x["disposition"] == "provisional" for x in current["mappings"]), 50)
        self.assertEqual(sum(x["disposition"] == "confirmed" for x in current["mappings"]), 0)
        self.assertEqual(sum(x["cardinality"] == "undetermined" for x in current["mappings"]), 0)
        self.assertEqual(sum(x["cardinality"] == "one_to_many_variable" for x in current["mappings"]), 2)
        self.assertEqual(sum(x["cardinality"] == "many_to_one" for x in current["mappings"]), 2)
        self.assertEqual(sum(bool(x.get("candidate_target_record_family")) for x in current["mappings"]), 31)
        self.assertEqual(sum(bool(x.get("candidate_target_field")) for x in current["mappings"]), 29)
        self.assertFalse(current["target_generation_authorized"])
        self.assertEqual(current["execution_status"], "NOT_RUN")

    def test_stale_proposed_status_is_rejected_after_freeze(self):
        value = plan()
        value["transformation_dsl_status"] = "NOT_FROZEN"
        value["target_schema_status"] = "PROPOSED"
        value["target_schema_registry_pin"]["status"] = "PROPOSED"
        value["target_schema_file_pins"][0]["status"] = "PROPOSED"
        result = validate_mapping_plan(value)
        codes = {x["code"] for x in result["issues"]}
        self.assertTrue({"MAP-006", "MAP-007", "MAP-017", "MAP-053"}.issubset(codes))

    def test_missing_target_schema_file_pins_are_rejected(self):
        value = plan()
        value.pop("target_schema_file_pins")
        result = validate_mapping_plan(value)
        self.assertIn("MAP-052", {x["code"] for x in result["issues"]})

    def test_malformed_target_schema_file_pin_is_rejected(self):
        value = plan()
        value["target_schema_file_pins"][0]["blob_sha"] = "not-a-blob"
        result = validate_mapping_plan(value)
        self.assertIn("MAP-053", {x["code"] for x in result["issues"]})

    def test_duplicate_target_schema_file_pin_is_rejected(self):
        value = plan()
        value["target_schema_file_pins"].append(dict(value["target_schema_file_pins"][0]))
        result = validate_mapping_plan(value)
        self.assertIn("MAP-054", {x["code"] for x in result["issues"]})

    def test_missing_vs_null_presence_policy_is_rejected(self):
        value = plan()
        value["mappings"][0]["source_presence_policy"] = "collapse_null_and_absent"
        result = validate_mapping_plan(value)
        self.assertIn("MAP-025", {x["code"] for x in result["issues"]})

    def test_confirmed_or_inline_approved_mapping_is_rejected_in_proposal_inventory(self):
        value = plan()
        value["mappings"][0]["disposition"] = "confirmed"
        value["mappings"][0]["approval_ref"] = "approval-123"
        result = validate_mapping_plan(value)
        codes = {x["code"] for x in result["issues"]}
        self.assertIn("MAP-026", codes)
        self.assertIn("MAP-037", codes)

    def test_target_generation_cannot_be_enabled(self):
        value = plan()
        value["target_generation_authorized"] = True
        result = validate_mapping_plan(value)
        self.assertIn("MAP-005", {x["code"] for x in result["issues"]})

    def test_documented_deaths_can_only_be_proposed_as_raw_capture(self):
        row = {
            "mapping_id": "MAP-001",
            "source_record_family": "incident",
            "source_pointer_template": "/documented_deaths",
            "source_presence_policy": "preserve_present_null_absent",
            "disposition": "provisional",
            "cardinality": "one_to_one",
            "candidate_target_record_family": "incident",
            "candidate_target_field": "legacy_field_captures",
            "justification": "Raw aggregate preservation only; no count cohort or person-level allocation.",
            "mapping_executed": False,
        }
        result = validate_mapping_plan(plan([row]))
        self.assertEqual(result["state"], "PASS", result["issues"])
        self.assertFalse(result["target_generation_authorized"])

    def test_documented_deaths_count_cohort_or_person_mapping_is_rejected(self):
        row = {
            "mapping_id": "MAP-001",
            "source_record_family": "incident",
            "source_pointer_template": "/documented_deaths",
            "source_presence_policy": "preserve_present_null_absent",
            "disposition": "provisional",
            "cardinality": "one_to_one",
            "candidate_target_record_family": "count_cohort",
            "candidate_target_field": "quantity",
            "justification": "Unsafe semantic mapping attempt.",
            "mapping_executed": False,
        }
        result = validate_mapping_plan(plan([row]))
        self.assertIn("MAP-056", {x["code"] for x in result["issues"]})


    def test_incident_identity_and_classification_fields_allow_raw_only_provisional_candidates(self):
        rows = []
        for i, (pointer, field) in enumerate((
            ("/incident_id", "legacy_identity.legacy_incident_id"),
            ("/scope_classification", "legacy_field_captures"),
            ("/evidence_classification", "legacy_field_captures"),
        )):
            rows.append({
                "mapping_id": f"MAP-{i+1:03d}",
                "source_record_family": "incident",
                "source_pointer_template": pointer,
                "source_presence_policy": "preserve_present_null_absent",
                "disposition": "provisional",
                "cardinality": "one_to_one",
                "candidate_target_record_family": "incident",
                "candidate_target_field": field,
                "justification": "Raw preservation only; no semantic classification or target ID allocation.",
                "mapping_executed": False,
            })
        result = validate_mapping_plan(plan(rows))
        self.assertEqual(result["state"], "PASS", result["issues"])
        self.assertFalse(result["target_generation_authorized"])


    def test_variable_one_to_many_requires_registered_collection_rule(self):
        row = {
            "mapping_id": "MAP-012",
            "source_record_family": "incident",
            "source_pointer_template": "/revision_history",
            "source_presence_policy": "preserve_present_null_absent",
            "disposition": "provisional",
            "cardinality": "one_to_many_variable",
            "candidate_target_record_family": "revision_annotation",
            "candidate_target_field": None,
            "mapping_role": "collection_expansion",
            "projection_write_policy": "EXPANSION_ONLY",
            "cardinality_rule": "expand_revision_history_elements_in_source_order",
            "justification": "One annotation per revision array element in original order.",
            "mapping_executed": False,
        }
        result = validate_mapping_plan(plan([row]))
        self.assertEqual(result["state"], "PASS", result["issues"])

    def test_variable_one_to_many_rejects_missing_or_wrong_expansion_rule(self):
        row = {
            "mapping_id": "MAP-012",
            "source_record_family": "incident",
            "source_pointer_template": "/revision_history",
            "source_presence_policy": "preserve_present_null_absent",
            "disposition": "provisional",
            "cardinality": "one_to_many_variable",
            "candidate_target_record_family": "revision_annotation",
            "candidate_target_field": None,
            "mapping_role": "collection_expansion",
            "projection_write_policy": "EXPANSION_ONLY",
            "cardinality_rule": "sort_revisions_by_date_and_merge",
            "justification": "Invalid transformation rule.",
            "mapping_executed": False,
        }
        result = validate_mapping_plan(plan([row]))
        self.assertIn("MAP-057", {x["code"] for x in result["issues"]})

    def test_many_to_one_raw_array_grouping_rule_passes_proposal_only(self):
        value = plan()
        row = value["mappings"][0]
        row.update({
            "source_pointer_template": "/revision_history/*/source_ids/*",
            "cardinality": "many_to_one",
            "candidate_target_record_family": None,
            "candidate_target_field": None,
            "mapping_role": "parent_array_grouping_assertion",
            "projection_write_policy": "ASSERT_ONLY",
            "canonical_mapping_plan_id": "LMAP-021",
            "asserts_parent_mapping_plan_id": "LMAP-021",
            "cardinality_rule": "preserve_items_in_parent_raw_array_by_source_ordinal",
            "justification": "Raw source-ID array elements are grouped in original ordinal order; no typed evidence links are created.",
        })
        value["source_field_templates"][0]["source_pointer_template"] = "/revision_history/*/source_ids/*"
        result = validate_mapping_plan(value)
        self.assertEqual(result["state"], "PASS", result["issues"])
        self.assertFalse(result["target_generation_authorized"])

    def test_many_to_one_semantic_aggregation_remains_blocked(self):
        value = plan()
        row = value["mappings"][0]
        row["cardinality"] = "many_to_one"
        row["cardinality_rule"] = "invent_a_combined_evidence_link"
        result = validate_mapping_plan(value)
        self.assertIn("MAP-044", {x["code"] for x in result["issues"]})

    def test_publication_time_is_raw_preserved_until_decision_128_lineage(self):
        value = plan()
        row = value["mappings"][0]
        row.update({
            "source_record_family": "source",
            "source_pointer_template": "/published_at",
            "candidate_target_record_family": "source",
            "candidate_target_field": "legacy_field_captures",
            "cardinality": "one_to_one",
            "cardinality_rule": "preserve_publication_value_raw_with_date_datetime_kind_no_assertion_creation",
            "justification": "Preserve exact value and date/datetime kind without creating a timing assertion.",
        })
        value["source_field_templates"][0]["source_record_family"] = "source"
        value["source_field_templates"][0]["source_pointer_template"] = "/published_at"
        result = validate_mapping_plan(value)
        self.assertEqual(result["state"], "PASS", result["issues"])

    def test_nested_publication_time_projection_is_assertion_only(self):
        value = plan()
        row = value["mappings"][0]
        row.update({
            "source_record_family": "incident",
            "source_pointer_template": "/sources/*/published_at",
            "candidate_target_record_family": None,
            "candidate_target_field": None,
            "candidate_target_field_path": None,
            "mapping_role": "source_projection_assertion",
            "projection_group_id": "PROJ-SRC-PUBLISHED",
            "projection_write_policy": "ASSERT_ONLY",
            "canonical_mapping_plan_id": "LMAP-044",
            "asserts_parent_mapping_plan_id": None,
            "cardinality": "one_to_one",
            "cardinality_rule": "preserve_publication_value_raw_with_date_datetime_kind_no_assertion_creation",
            "justification": "Nested source projection is assertion-only; canonical write is LMAP-044.",
        })
        value["source_field_templates"][0]["source_record_family"] = "incident"
        value["source_field_templates"][0]["source_pointer_template"] = "/sources/*/published_at"
        result = validate_mapping_plan(value)
        self.assertEqual(result["state"], "PASS", result["issues"])


    def test_publication_time_timing_assertion_is_rejected_without_decision_128_lineage(self):
        value = plan()
        row = value["mappings"][0]
        row.update({
            "source_record_family": "source",
            "source_pointer_template": "/published_at",
            "candidate_target_record_family": "timing_assertion",
            "candidate_target_field": None,
            "target_field_rule": "source_date_to_timing_assertion.date_value; source_datetime_to_timing_assertion.datetime_value",
            "justification": "Premature timing assertion mapping.",
        })
        value["source_field_templates"][0]["source_record_family"] = "source"
        value["source_field_templates"][0]["source_pointer_template"] = "/published_at"
        result = validate_mapping_plan(value)
        self.assertIn("MAP-058", {x["code"] for x in result["issues"]})


    def test_one_to_many_requires_every_destination_as_separate_row(self):
        rows = []
        for index in (1, 3):
            rows.append({
                "mapping_id": f"MAP-{index:03d}",
                "source_record_family": "incident",
                "source_pointer_template": f"/field_{index}",
                "source_presence_policy": "preserve_present_null_absent",
                "disposition": "provisional",
                "cardinality": "one_to_many",
                "candidate_target_record_family": "claim",
                "candidate_target_field": f"candidate_{index}",
                "justification": "Each destination is a separate candidate.",
                "mapping_executed": False,
                "destination_group_id": "GROUP-1",
                "destination_count": 3,
                "destination_index": index,
            })
        result = validate_mapping_plan(plan(rows))
        self.assertIn("MAP-045", {x["code"] for x in result["issues"]})

    def test_complete_one_to_many_group_passes_as_proposal_only(self):
        rows = []
        for index in (1, 2):
            rows.append({
                "mapping_id": f"MAP-{index:03d}",
                "source_record_family": "incident",
                "source_pointer_template": f"/field_{index}",
                "source_presence_policy": "preserve_present_null_absent",
                "disposition": "provisional",
                "cardinality": "one_to_many",
                "candidate_target_record_family": "claim",
                "candidate_target_field": f"candidate_{index}",
                "justification": "Each destination is separately described.",
                "mapping_executed": False,
                "destination_group_id": "GROUP-1",
                "destination_count": 2,
                "destination_index": index,
            })
        result = validate_mapping_plan(plan(rows))
        self.assertEqual(result["state"], "PASS", result["issues"])
        self.assertFalse(result["target_generation_authorized"])

    def test_unmapped_exception_requires_issue_and_reason(self):
        value = plan()
        row = value["mappings"][0]
        row.update({
            "disposition": "unmapped_exception",
            "cardinality": "unmapped",
            "candidate_target_record_family": None,
            "candidate_target_field": None,
        })
        result = validate_mapping_plan(value)
        codes = {x["code"] for x in result["issues"]}
        self.assertIn("MAP-031", codes)
        self.assertIn("MAP-032", codes)

    def test_duplicate_source_pointer_is_rejected(self):
        value = plan()
        duplicate = dict(value["mappings"][0], mapping_id="MAP-002")
        value["mappings"].append(duplicate)
        value["source_field_templates"].append({
            "source_record_family": "incident",
            "source_pointer_template": "/incident_date",
        })
        result = validate_mapping_plan(value)
        codes = {x["code"] for x in result["issues"]}
        self.assertIn("MAP-024", codes)
        self.assertIn("MAP-049", codes)

    def test_invalid_json_pointer_escape_is_rejected(self):
        value = plan()
        value["mappings"][0]["source_pointer_template"] = "/revision_history/*/bad~2field"
        value["source_field_templates"][0]["source_pointer_template"] = "/revision_history/*/bad~2field"
        result = validate_mapping_plan(value)
        self.assertIn("MAP-023", {x["code"] for x in result["issues"]})

    def test_inline_transform_is_not_allowed_even_after_dsl_freeze(self):
        value = plan()
        value["mappings"][0]["transformation"] = {"name": "guess-date"}
        result = validate_mapping_plan(value)
        self.assertIn("MAP-038", {x["code"] for x in result["issues"]})

    def test_incomplete_source_field_coverage_is_rejected(self):
        value = plan()
        value["source_field_templates"].append({
            "source_record_family": "incident",
            "source_pointer_template": "/undocumented_field",
        })
        result = validate_mapping_plan(value)
        self.assertIn("MAP-050", {x["code"] for x in result["issues"]})


if __name__ == "__main__":
    unittest.main()
