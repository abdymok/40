import json,unittest
from pathlib import Path
from scripts.check_p1_v2_source_version_evidence_policy import verify
class SourceVersionEvidencePolicyTests(unittest.TestCase):
 def setUp(self):
  self.schema=json.loads(Path("fatality-ledger/schemas/p1-v2-core-evidence-records-1.0-proposed.schema.json").read_text())
  self.plan=json.loads(Path("fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json").read_text())
 def test_current_contract_passes(self):
  r=verify(self.schema,self.plan);self.assertEqual(r["state"],"PASS",r["issues"]);self.assertFalse(r["target_records_generated"])
 def test_source_version_requires_non_null_copy_reference(self):
  self.schema["$defs"]["source_version"]["properties"]["preserved_copy_ref"]["oneOf"].append({"type":"null"})
  self.assertIn("SVP-001",{x["code"] for x in verify(self.schema,self.plan)["issues"]})
 def test_source_version_requires_digest(self):
  self.schema["$defs"]["source_version"]["properties"]["preserved_copy_ref"]["oneOf"][0]["properties"]["content_digest"]={"type":"string","minLength":1}
  self.assertIn("SVP-003",{x["code"] for x in verify(self.schema,self.plan)["issues"]})
 def test_source_version_requires_sha256_digest_shape(self):
  self.schema["$defs"]["source_version"]["properties"]["preserved_copy_ref"]["oneOf"][0]["properties"]["content_digest"]={"type":"string","minLength":1}
  self.assertIn("SVP-003",{x["code"] for x in verify(self.schema,self.plan)["issues"]})
 def test_source_version_requires_capture_time(self):
  self.schema["$defs"]["source_version"]["properties"]["preserved_copy_ref"]["oneOf"][0]["properties"]["captured_at"]={"type":["string","null"]}
  self.assertIn("SVP-004",{x["code"] for x in verify(self.schema,self.plan)["issues"]})
 def test_publication_time_cannot_create_source_version(self):
  row=next(x for x in self.plan["mappings"] if x["mapping_id"]=="LMAP-044")
  row["candidate_target_record_family"]="source_version"
  self.assertIn("SVP-009",{x["code"] for x in verify(self.schema,self.plan)["issues"]})
 def test_claim_source_link_requires_version(self):
  self.schema["$defs"]["claim_source_link"]["required"].remove("source_version_id")
  self.assertIn("SVP-008",{x["code"] for x in verify(self.schema,self.plan)["issues"]})
if __name__=="__main__":unittest.main()
