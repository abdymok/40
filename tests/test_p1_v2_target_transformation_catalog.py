import json,unittest
from pathlib import Path
from scripts.check_p1_v2_target_transformation_catalog import verify
PLAN=Path("fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json")
CATALOG=Path("fatality-ledger/config/p1-v2-target-transformation-specification-catalog-0.1.0-proposed.json")
class TargetTransformationCatalogTests(unittest.TestCase):
 def setUp(self):
  self.plan=json.loads(PLAN.read_text());self.catalog=json.loads(CATALOG.read_text())
 def codes(self):return {x["code"] for x in verify(self.plan,self.catalog)["issues"]}
 def test_catalog_covers_all_29_canonical_writers_and_excludes_21_no_write_rows(self):
  r=verify(self.plan,self.catalog);self.assertEqual(r["state"],"PASS",r["issues"]);self.assertEqual((r["mapping_plan_writer_count"],r["catalog_writer_count"],r["no_write_rows_excluded"]),(29,29,21));self.assertFalse(r["target_records_generated"])
 def test_missing_mapping_spec_is_rejected(self):
  self.catalog["mappings"].pop();self.assertIn("TSC-002",self.codes())
 def test_target_pointer_drift_is_rejected(self):
  self.catalog["mappings"][0]["target_field_path"]="/wrong";self.assertIn("TSC-005",self.codes())
 def test_all_29_rows_carry_maintainer_approval(self):
  self.assertTrue(all(x["approval_status"]=="MAINTAINER_APPROVED" and x["approval_ref"]=="PR-384-comment-7949913111" for x in self.catalog["mappings"]))
 def test_approval_cannot_be_fabricated_without_approval_record(self):
  self.catalog["approval_record"]["evidence"]["comment_id"]=1
  self.assertIn("TSC-018",self.codes())
 def test_row_approval_reference_is_required(self):
  self.catalog["mappings"][0]["approval_ref"]="missing"
  self.assertIn("TSC-012",self.codes())
 def test_allocation_boundary_records_ids_but_not_target_records(self):
  self.assertTrue(self.catalog["approval_boundary"]["target_ids_allocated"])
  self.assertFalse(self.catalog["approval_boundary"]["target_v2_records_generated"])
  self.assertFalse(self.catalog["approval_boundary"]["production_data_mutated"])
 def test_catalog_cannot_claim_execution(self):
  self.catalog["mappings"][0]["execution_status"]="EXECUTED";self.assertIn("TSC-013",self.codes())
 def test_test_and_evidence_references_are_required(self):
  self.catalog["mappings"][0]["test_refs"]=[];self.assertIn("TSC-010",self.codes())
 def test_test_reference_requires_full_commit_and_path(self):
  self.catalog["mappings"][0]["test_refs"][0]["locator_value"]="short"
  self.assertIn("TSC-016",self.codes())
 def test_url_alone_is_not_evidence(self):
  self.catalog["mappings"][0]["evidence_refs"][0]={"locator_type":"url","locator_value":"https://example.test/source"}
  self.assertIn("TSC-017",self.codes())
 def test_source_evidence_commit_must_match_pinned_snapshot(self):
  self.catalog["mappings"][0]["evidence_refs"][0]["locator_value"]="0"*40
  self.assertIn("TSC-017",self.codes())
 def test_artifact_evidence_requires_sha256(self):
  self.catalog["mappings"][0]["evidence_refs"][1]["content_digest"]="not-a-digest"
  self.assertIn("TSC-017",self.codes())
 def test_no_write_rows_cannot_be_added_as_writers(self):
  row=next(x for x in self.plan["mappings"] if x["mapping_id"]=="LMAP-014")
  self.catalog["mappings"].append({"mapping_id":"LMAP-014","source_record_family":row["source_record_family"],"source_pointer_template":row["source_pointer_template"],"target_record_family":"revision_annotation","target_field_path":"/legacy_effective_at_raw","mapping_role":"source_projection_assertion","cardinality":"one_to_one","operation":"bad","version":"0.1","specification":"bad","deterministic":True,"pure":True,"presence_policy":"preserve_present_explicit_null_absent","test_refs":[{"locator_type":"git_commit","locator_value":"x"}],"evidence_refs":[{"locator_type":"git_commit","locator_value":"x"}],"approval_status":"NOT_APPROVED","execution_status":"NOT_RUN","target_record_generated":False})
  self.assertIn("TSC-002",self.codes())
if __name__=="__main__":unittest.main()
