#!/usr/bin/env python3
"""Validate the approved transformation catalog while keeping target-record execution separate."""
from __future__ import annotations
import argparse,json,sys
from pathlib import Path
PLAN=Path("fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json")
CATALOG=Path("fatality-ledger/config/p1-v2-target-transformation-specification-catalog-0.1.0-proposed.json")
REQUIRED={"mapping_id","source_record_family","source_pointer_template","target_record_family","target_field_path","mapping_role","cardinality","operation","version","specification","deterministic","pure","presence_policy","test_refs","evidence_refs","approval_status","execution_status","target_record_generated"}
def verify(plan,catalog):
 issues=[]
 pin_commit=catalog.get("source_pin",{}).get("commit")
 def add(code,path,message):issues.append({"code":code,"path":path,"message":message})
 rows=plan.get("mappings",[])
 writers={r.get("mapping_id"):r for r in rows if isinstance(r,dict) and r.get("candidate_target_field_path") and r.get("mapping_role") in {"field_capture","expanded_record_field_capture"} and r.get("projection_write_policy")!="ASSERT_ONLY"}
 specs=catalog.get("mappings",[])
 by_id={r.get("mapping_id"):r for r in specs if isinstance(r,dict)}
 if len(by_id)!=len(specs):add("TSC-001","/mappings","catalog mapping IDs must be unique and rows must be objects")
 if set(by_id)!=set(writers):add("TSC-002","/mappings","catalog must cover exactly the canonical field-writing rows; no assertion/expansion rows")
 if catalog.get("writer_count")!=len(writers) or len(specs)!=len(writers):add("TSC-003","/writer_count","writer count must equal the plan's canonical field-writing row count")
 if catalog.get("no_write_rows_excluded")!=len(rows)-len(writers):add("TSC-004","/no_write_rows_excluded","no-write row count must match the plan")
 for mid,planrow in writers.items():
  spec=by_id.get(mid)
  if not spec:continue
  for key,expected in (("source_record_family",planrow.get("source_record_family")),("source_pointer_template",planrow.get("source_pointer_template")),("target_record_family",planrow.get("candidate_target_record_family")),("target_field_path",planrow.get("candidate_target_field_path")),("mapping_role",planrow.get("mapping_role")),("cardinality",planrow.get("cardinality"))):
   if spec.get(key)!=expected:add("TSC-005",f"/mappings/{mid}/{key}",f"must match mapping plan value {expected!r}")
  missing=REQUIRED-set(spec)
  if missing:add("TSC-006",f"/mappings/{mid}","missing required specification fields: "+", ".join(sorted(missing)))
  for field in ("operation","version","specification"):
   if not isinstance(spec.get(field),str) or not spec[field]:add("TSC-007",f"/mappings/{mid}/{field}","must be a non-empty string")
  if spec.get("deterministic") is not True or spec.get("pure") is not True:add("TSC-008",f"/mappings/{mid}","candidate transformation must be deterministic and pure")
  if spec.get("presence_policy")!="preserve_present_explicit_null_absent":add("TSC-009",f"/mappings/{mid}/presence_policy","must preserve all three presence states")
  for field in ("test_refs","evidence_refs"):
   refs=spec.get(field)
   if not isinstance(refs,list) or not refs:add("TSC-010",f"/mappings/{mid}/{field}","at least one pinned reference is required");continue
   for i,ref in enumerate(refs):
    refpath=f"/mappings/{mid}/{field}/{i}"
    if not isinstance(ref,dict) or ref.get("locator_type") not in {"url","git_commit","archive_object","artifact"} or not isinstance(ref.get("locator_value"),str) or not ref["locator_value"]:
     add("TSC-011",refpath,"reference requires a supported locator type and non-empty locator");continue
    locator=ref["locator_value"]
    if field=="test_refs":
     import re
     if ref.get("locator_type")!="git_commit" or not re.fullmatch(r"[0-9a-f]{40}:.+",locator):
      add("TSC-016",refpath,"test reference must pin a full 40-character commit SHA and repository-relative path")
    else:
     if ref.get("locator_type")=="url":
      add("TSC-017",refpath,"a URL alone is not preserved-content evidence")
     elif ref.get("locator_type")=="git_commit" and locator!=pin_commit:
      add("TSC-017",refpath,"source evidence commit must equal the catalog's pinned legacy source commit")
     elif ref.get("locator_type")=="artifact":
      import re
      if not re.fullmatch(r"github-actions-artifact:[0-9]+:.+",locator) or not isinstance(ref.get("content_digest"),str) or not re.fullmatch(r"[0-9a-f]{64}",ref["content_digest"]):
       add("TSC-017",refpath,"artifact evidence requires an immutable artifact ID and 64-character SHA-256 digest")
  if spec.get("approval_status")!="MAINTAINER_APPROVED" or spec.get("approval_ref")!="PR-384-comment-7949913111":
   add("TSC-012",f"/mappings/{mid}/approval_status","each canonical writer must carry the explicit maintainer approval reference")
  if spec.get("execution_status")!="NOT_RUN" or spec.get("target_record_generated") is not False:add("TSC-013",f"/mappings/{mid}","catalog cannot claim execution or target generation")
 boundary=catalog.get("approval_boundary",{})
 approval=catalog.get("approval_record",{})
 if approval.get("decision")!="APPROVE_ALL_29_CANONICAL_FIELD_WRITERS" or approval.get("evidence",{}).get("comment_id")!=7949913111 or len([x for x in specs if x.get("approval_status")=="MAINTAINER_APPROVED" and x.get("approval_ref")=="PR-384-comment-7949913111"])!=29:
  add("TSC-018","/approval_record","approval record must evidence the maintainer's exact 29-writer approval")
 for key,value in (("all_mappings_provisional",False),("field_approval","ALL_29_APPROVED"),("mapping_execution","NOT_RUN"),("target_ids_allocated",True),("target_v2_records_generated",False),("production_data_mutated",False)):
  if boundary.get(key)!=value:add("TSC-014",f"/approval_boundary/{key}",f"must remain {value!r}")
 pin=catalog.get("source_pin",{})
 pin_commit=pin.get("commit")
 if pin.get("commit")!="e2b1390884c56db3f3708ede7a8ff8482d1af8f6" or pin.get("git_blob_sha1")!="d3d14459599ef778f5c869629a47695444918567" or pin.get("sha256")!="64ad1cae0df7fb7136275b8ba65820676474d9630fb67e62b3989c3d3ae763ba":add("TSC-015","/source_pin","source pin must match the approved legacy snapshot")
 return {"runner":"p1-v2-target-transformation-catalog","runner_version":"0.1.0-proposed","state":"PASS" if not issues else "FAIL","mapping_plan_writer_count":len(writers),"catalog_writer_count":len(specs),"no_write_rows_excluded":catalog.get("no_write_rows_excluded"),"issue_count":len(issues),"issues":issues,"field_approval":"ALL_29_APPROVED","mapping_execution":"NOT_RUN","target_records_generated":False,"production_data_mutated":False,"read_only":True}
def main():
 p=argparse.ArgumentParser();p.add_argument("--plan",type=Path,default=PLAN);p.add_argument("--catalog",type=Path,default=CATALOG);a=p.parse_args()
 result=verify(json.loads(a.plan.read_text()),json.loads(a.catalog.read_text()));json.dump(result,sys.stdout,indent=2);print();return 0 if result["state"]=="PASS" else 1
if __name__=="__main__":raise SystemExit(main())
