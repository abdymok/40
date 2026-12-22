import json,unittest
from pathlib import Path
from scripts.check_p1_v2_mapping_projection_contract import verify
class MappingProjectionContractTests(unittest.TestCase):
 def plan(self):return json.loads(Path("fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json").read_text(encoding="utf-8"))
 def test_current_plan_has_one_canonical_writer_per_projection_group(self):
  r=verify(self.plan());self.assertEqual(r["state"],"PASS",r["issues"]);self.assertEqual((r["mapping_count"],r["projection_group_count"],r["canonical_writer_count"]),(50,16,16));self.assertEqual((r["assertion_member_count"],r["no_field_write_row_count"],r["field_writer_row_count"]),(19,21,29));self.assertFalse(r["target_generation_authorized"])
 def test_second_canonical_writer_is_rejected(self):
  p=self.plan();r=next(x for x in p["mappings"] if x["mapping_id"]=="LMAP-014");r.update({"mapping_role":"field_capture","candidate_target_record_family":"revision_annotation","candidate_target_field":"legacy_effective_at_raw","candidate_target_field_path":"/legacy_effective_at_raw","projection_write_policy":"CANONICAL_WRITE"});z=verify(p);self.assertEqual(z["state"],"FAIL");self.assertIn("PROJ-009",{x["code"] for x in z["issues"]})
 def test_assertion_cannot_carry_target_write(self):
  p=self.plan();r=next(x for x in p["mappings"] if x["mapping_id"]=="LMAP-014");r["candidate_target_field_path"]="/legacy_effective_at_raw";self.assertIn("PROJ-011",{x["code"] for x in verify(p)["issues"]})
 def test_assertion_must_reference_its_canonical_writer(self):
  p=self.plan();r=next(x for x in p["mappings"] if x["mapping_id"]=="LMAP-014");r["canonical_mapping_plan_id"]="LMAP-035";self.assertIn("PROJ-005",{x["code"] for x in verify(p)["issues"]})
 def test_support_labels_have_source_record_as_only_writer(self):
  p=self.plan();rows={r["mapping_id"]:r for r in p["mappings"]};self.assertIsNone(rows["LMAP-031"]["candidate_target_record_family"]);self.assertIsNone(rows["LMAP-032"]["candidate_target_record_family"]);self.assertEqual(rows["LMAP-048"]["candidate_target_record_family"],"source");self.assertEqual(rows["LMAP-049"]["candidate_target_record_family"],"source");rows["LMAP-031"].update({"candidate_target_record_family":"incident","candidate_target_field":"legacy_field_captures","candidate_target_field_path":"/legacy_field_captures"});self.assertIn("PROJ-011",{x["code"] for x in verify(p)["issues"]})
 def test_expansion_rows_do_not_claim_field_writes(self):
  p=self.plan();r=next(x for x in p["mappings"] if x["mapping_id"]=="LMAP-012");r["candidate_target_field"]="legacy_revision_id";r["candidate_target_field_path"]="/legacy_revision_id";self.assertIn("PROJ-015",{x["code"] for x in verify(p)["issues"]})
if __name__=="__main__":unittest.main()
