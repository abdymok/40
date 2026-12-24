import unittest
from pathlib import Path

from scripts.check_p1_v2_mapping_cardinality_contract import (
    expand_collection,
    preserve_parent_array,
    run,
    verify,
)


class MappingCardinalityContractTests(unittest.TestCase):
    def test_expansion_preserves_order_and_duplicate_urls(self):
        values = [
            {"url": "https://example.test/a", "source_id": "s1"},
            {"url": "https://example.test/a", "source_id": "s2"},
            {"url": "https://example.test/b", "source_id": "s3"},
        ]
        expanded = expand_collection(values)
        self.assertEqual([i for i, _ in expanded], [0, 1, 2])
        self.assertEqual([value for _, value in expanded], values)
        self.assertEqual(len(expanded), 3)

    def test_empty_collection_expands_to_zero_records(self):
        self.assertEqual(expand_collection([]), [])

    def test_nested_array_grouping_preserves_original_ordinals(self):
        values = ["legacy-source-3", "legacy-source-1", "legacy-source-3"]
        self.assertEqual(preserve_parent_array(values), (
            (0, "legacy-source-3"),
            (1, "legacy-source-1"),
            (2, "legacy-source-3"),
        ))

    def test_non_array_collection_fails_closed(self):
        with self.assertRaises(TypeError):
            expand_collection(None)
        with self.assertRaises(TypeError):
            preserve_parent_array("not-an-array")

    def test_current_plan_cardinality_contract_passes_without_execution(self):
        root = Path(__file__).resolve().parents[1]
        result, code = run(root / "fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json")
        self.assertEqual(code, 0, result["issues"])
        self.assertEqual(result["mapping_count"], 50)
        self.assertEqual(result["role_counts"], {
            "field_capture": 28,
            "collection_expansion": 2,
            "expanded_record_field_capture": 1,
            "parent_array_grouping_assertion": 2,
            "source_projection_assertion": 17,
        })
        self.assertEqual(result["mapping_execution"], "NOT_RUN")
        self.assertFalse(result["target_generation_authorized"])


    def test_embedded_support_labels_keep_original_incident_path_owner(self):
        from scripts.check_p1_v2_mapping_cardinality_contract import DEFAULT_PLAN
        import json
        plan = json.loads(DEFAULT_PLAN.read_text(encoding="utf-8"))
        rows = {row["mapping_id"]: row for row in plan["mappings"]}
        self.assertEqual(rows["LMAP-031"]["mapping_role"], "source_projection_assertion")
        self.assertEqual(rows["LMAP-032"]["mapping_role"], "source_projection_assertion")
        self.assertIsNone(rows["LMAP-031"]["candidate_target_field_path"])
        self.assertIsNone(rows["LMAP-032"]["candidate_target_field_path"])
        # Source-family /supports mappings are the sole target writers.
        self.assertEqual(rows["LMAP-048"]["candidate_target_record_family"], "source")
        self.assertEqual(rows["LMAP-049"]["candidate_target_record_family"], "source")
        self.assertEqual(rows["LMAP-048"]["candidate_target_field_path"], "/legacy_field_captures")
        self.assertEqual(rows["LMAP-049"]["candidate_target_field_path"], "/legacy_field_captures")

    def test_duplicate_emission_role_is_rejected(self):
        from scripts.check_p1_v2_mapping_cardinality_contract import DEFAULT_PLAN
        import json
        plan = json.loads(DEFAULT_PLAN.read_text(encoding="utf-8"))
        plan["mappings"][12]["mapping_role"] = "collection_expansion"
        result = verify(plan)
        self.assertEqual(result["state"], "FAIL")
        self.assertIn("CARD-005", {item["code"] for item in result["issues"]})


if __name__ == "__main__":
    unittest.main()
