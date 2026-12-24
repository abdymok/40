#!/usr/bin/env python3
"""Fail-closed validator for canonical target writers and source projection assertions."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
from typing import Any
DEFAULT_PLAN=Path("fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json")
GROUPS={
"PROJ-REV-EFFECTIVE":("LMAP-034",("LMAP-014",)),"PROJ-REV-NEW":("LMAP-035",("LMAP-015",)),
"PROJ-REV-OLD":("LMAP-036",("LMAP-016",)),"PROJ-REV-REASON":("LMAP-037",("LMAP-017",)),
"PROJ-REV-RECORDED":("LMAP-038",("LMAP-018",)),"PROJ-REV-ID":("LMAP-039",("LMAP-013","LMAP-019")),
"PROJ-REV-TYPE":("LMAP-040",("LMAP-020",)),"PROJ-REV-SOURCE-IDS":("LMAP-041",("LMAP-021","LMAP-022","LMAP-042")),
"PROJ-SRC-NOTES":("LMAP-043",("LMAP-026",)),"PROJ-SRC-PUBLISHED":("LMAP-044",("LMAP-027",)),
"PROJ-SRC-PUBLISHER":("LMAP-045",("LMAP-028",)),"PROJ-SRC-ID":("LMAP-046",("LMAP-029",)),
"PROJ-SRC-TYPE":("LMAP-047",("LMAP-030",)),"PROJ-SRC-SUPPORTS":("LMAP-048",("LMAP-031",)),
"PROJ-SRC-SUPPORT-LABEL":("LMAP-049",("LMAP-032",)),"PROJ-SRC-URL":("LMAP-050",("LMAP-033",))}
EXPANSIONS={"LMAP-012":("incident","/revision_history","revision_annotation","expand_revision_history_elements_in_source_order"),
"LMAP-024":("incident","/sources","source","expand_source_objects_in_source_order_without_url_deduplication")}
GROUPING_ASSERTIONS={"LMAP-022":("incident","/revision_history/*/source_ids/*"),"LMAP-042":("revision","/source_ids/*")}
def verify(plan:dict[str,Any])->dict[str,Any]:
 issues=[]
 def add(c,p,m):issues.append({"code":c,"path":p,"message":m})
 rows=plan.get("mappings",[])
 if not isinstance(rows,list):rows=[];add("PROJ-001","/mappings","mappings must be an array")
 by_id={r.get("mapping_id"):r for r in rows if isinstance(r,dict)}
 if len(by_id)!=len(rows):add("PROJ-002","/mappings","mapping IDs must be unique and rows must be objects")
 expected_ids=set();canonical_count=0;assertion_count=0
 for gid,(canonical,assertions) in GROUPS.items():
  for mid in (canonical,*assertions):
   expected_ids.add(mid);row=by_id.get(mid)
   if row is None:add("PROJ-003",f"/mappings/{mid}","projection-group member is missing");continue
   if row.get("projection_group_id")!=gid:add("PROJ-004",f"/mappings/{mid}/projection_group_id",f"expected {gid}")
   if row.get("canonical_mapping_plan_id")!=canonical:add("PROJ-005",f"/mappings/{mid}/canonical_mapping_plan_id",f"must point to {canonical}")
   if mid==canonical:
    canonical_count+=1
    if row.get("projection_write_policy")!="CANONICAL_WRITE":add("PROJ-006",f"/mappings/{mid}/projection_write_policy","canonical member must be the sole CANONICAL_WRITE")
    if row.get("mapping_role") not in {"field_capture","expanded_record_field_capture"}:add("PROJ-007",f"/mappings/{mid}/mapping_role","canonical member must be a field-writing role")
    if not all(isinstance(row.get(k),str) and row.get(k) for k in ("candidate_target_record_family","candidate_target_field","candidate_target_field_path")):add("PROJ-008",f"/mappings/{mid}","canonical writer requires a resolved target family, field and path")
   else:
    assertion_count+=1
    if row.get("projection_write_policy")!="ASSERT_ONLY":add("PROJ-009",f"/mappings/{mid}/projection_write_policy","projection member must be ASSERT_ONLY")
    if row.get("mapping_role") not in {"source_projection_assertion","parent_array_grouping_assertion"}:add("PROJ-010",f"/mappings/{mid}/mapping_role","alternate source view must use a no-write assertion role")
    if any(row.get(k) is not None for k in ("candidate_target_record_family","candidate_target_field","candidate_target_field_path")):add("PROJ-011",f"/mappings/{mid}","ASSERT_ONLY row must not contain any target family, field or field path")
    if row.get("mapping_role")=="source_projection_assertion" and row.get("cardinality")!="one_to_one":add("PROJ-012",f"/mappings/{mid}/cardinality","scalar projection assertion must remain one_to_one")
    if row.get("mapping_role")=="parent_array_grouping_assertion" and row.get("asserts_parent_mapping_plan_id")!=canonical:add("PROJ-013",f"/mappings/{mid}/asserts_parent_mapping_plan_id","grouping assertion must reconcile to canonical parent array capture")
 for mid,(fam,pointer,target_family,rule) in EXPANSIONS.items():
  row=by_id.get(mid)
  if row is None:add("PROJ-014",f"/mappings/{mid}","required collection expansion is missing");continue
  actual=(row.get("mapping_role"),row.get("source_record_family"),row.get("source_pointer_template"),row.get("candidate_target_record_family"),row.get("candidate_target_field"),row.get("candidate_target_field_path"),row.get("cardinality"),row.get("cardinality_rule"),row.get("projection_write_policy"))
  wanted=("collection_expansion",fam,pointer,target_family,None,None,"one_to_many_variable",rule,"EXPANSION_ONLY")
  if actual!=wanted:add("PROJ-015",f"/mappings/{mid}","collection expansion must not claim a target-field write")
 for mid,(fam,pointer) in GROUPING_ASSERTIONS.items():
  row=by_id.get(mid)
  if row is None:add("PROJ-016",f"/mappings/{mid}","required parent-array grouping assertion is missing");continue
  actual=(row.get("mapping_role"),row.get("source_record_family"),row.get("source_pointer_template"),row.get("candidate_target_record_family"),row.get("candidate_target_field"),row.get("candidate_target_field_path"),row.get("asserts_parent_mapping_plan_id"))
  if actual!=("parent_array_grouping_assertion",fam,pointer,None,None,None,"LMAP-041"):add("PROJ-017",f"/mappings/{mid}","grouping assertion must be no-write and reconcile to LMAP-041")
 for i,row in enumerate(rows):
  if not isinstance(row,dict):continue
  mid=row.get("mapping_id")
  if row.get("projection_group_id") is not None and mid not in expected_ids:add("PROJ-018",f"/mappings/{i}","unregistered projection group membership")
  if row.get("mapping_role") in {"source_projection_assertion","parent_array_grouping_assertion"} and mid not in expected_ids:add("PROJ-019",f"/mappings/{i}","unregistered no-write assertion role")
  if row.get("mapping_role")=="collection_expansion" and mid not in EXPANSIONS:add("PROJ-020",f"/mappings/{i}","unregistered collection expansion")
 for aid,wid in (("LMAP-031","LMAP-048"),("LMAP-032","LMAP-049")):
  a,w=by_id.get(aid),by_id.get(wid)
  if a and w and (a.get("candidate_target_field_path") is not None or w.get("candidate_target_record_family")!="source" or w.get("candidate_target_field_path")!="/legacy_field_captures"):add("PROJ-021",f"/mappings/{aid}","support labels must be written only to source legacy_field_captures")
 no_write=sum(1 for r in rows if isinstance(r,dict) and r.get("mapping_role") in {"collection_expansion","parent_array_grouping_assertion","source_projection_assertion"})
 return {"runner":"p1-v2-mapping-projection-contract","runner_version":"0.1.0-proposed","state":"PASS" if not issues else "FAIL","mapping_count":len(rows),"projection_group_count":len(GROUPS),"canonical_writer_count":canonical_count,"assertion_member_count":assertion_count,"no_field_write_row_count":no_write,"field_writer_row_count":len(rows)-no_write,"issue_count":len(issues),"issues":issues,"mapping_approval_status":"NOT_APPROVED","mapping_execution":"NOT_RUN","target_generation_authorized":False,"read_only":True,"production_data_mutated":False}
def run(plan_path:Path=DEFAULT_PLAN):
 result=verify(json.loads(plan_path.read_text(encoding="utf-8")));result["plan_path"]=str(plan_path);return result,0 if result["state"]=="PASS" else 1
def main():
 parser=argparse.ArgumentParser(description=__doc__);parser.add_argument("--plan",type=Path,default=DEFAULT_PLAN);args=parser.parse_args();result,code=run(args.plan);json.dump(result,sys.stdout,indent=2,sort_keys=True);sys.stdout.write("\n");return code
if __name__=="__main__":raise SystemExit(main())
