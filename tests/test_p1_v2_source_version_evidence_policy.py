import json,unittest,tempfile
from pathlib import Path
from scripts.check_p1_v2_source_version_evidence_policy import verify
class SourceVersionEvidencePolicyTests(unittest.TestCase):
 def setUp(self):
  self.schema=json.loads(Path("fatality-ledger/schemas/p1-v2-core-evidence-records-1.0-proposed.schema.json").read_text())
  self.plan=json.loads(Path("fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json").read_text())
  self.fixtures=Path("fatality-ledger/fixtures/v2-evidence-model")
 def test_current_contract_and_all_source_version_fixtures_pass(self):
  r=verify(self.schema,self.plan,self.fixtures);self.assertEqual(r["state"],"PASS",r["issues"]);self.assertGreater(r["fixture_source_versions_checked"],0);self.assertFalse(r["target_records_generated"])
 def test_source_version_requires_non_null_copy_reference(self):
  self.schema["$defs"]["source_version"]["properties"]["preserved_copy_ref"]["oneOf"].append({"type":"null"})
  self.assertIn("SVP-001",{x["code"] for x in verify(self.schema,self.plan,self.fixtures)["issues"]})
 def test_source_version_requires_sha256_digest_shape(self):
  self.schema["$defs"]["source_version"]["properties"]["preserved_copy_ref"]["oneOf"][0]["properties"]["content_digest"]={"type":"string","minLength":1}
  self.assertIn("SVP-003",{x["code"] for x in verify(self.schema,self.plan,self.fixtures)["issues"]})
 def test_source_version_requires_capture_time(self):
  self.schema["$defs"]["source_version"]["properties"]["preserved_copy_ref"]["oneOf"][0]["properties"]["captured_at"]={"type":["string","null"]}
  self.assertIn("SVP-004",{x["code"] for x in verify(self.schema,self.plan,self.fixtures)["issues"]})
 def test_publication_time_cannot_create_source_version(self):
  row=next(x for x in self.plan["mappings"] if x["mapping_id"]=="LMAP-044");row["candidate_target_record_family"]="source_version"
  self.assertIn("SVP-009",{x["code"] for x in verify(self.schema,self.plan,self.fixtures)["issues"]})
 def test_claim_source_link_requires_version(self):
  self.schema["$defs"]["claim_source_link"]["required"].remove("source_version_id")
  self.assertIn("SVP-008",{x["code"] for x in verify(self.schema,self.plan,self.fixtures)["issues"]})
 def test_source_version_fixture_without_copy_is_rejected(self):
  pack=json.loads((self.fixtures/"source-lineage-fixtures-v0.1.0-proposed.json").read_text())
  fixture=next(f for f in pack["fixtures"] if f["id"]=="SVL-001")
  version=next(record for record in fixture["records"] if record.get("record_type")=="source_version")
  version["preserved_copy_ref"]=None
  with tempfile.TemporaryDirectory() as tmp:
   root=Path(tmp);(root/"source-lineage-fixtures.json").write_text(json.dumps(pack))
   result=verify(self.schema,self.plan,root)
  self.assertIn("SVP-012",{x["code"] for x in result["issues"]})
if __name__=="__main__":unittest.main()
