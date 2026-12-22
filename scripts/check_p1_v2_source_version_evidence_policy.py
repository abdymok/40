#!/usr/bin/env python3
"""Fail-closed check for evidence-backed source-version creation policy."""
from __future__ import annotations
import argparse,json,sys
from pathlib import Path
SCHEMA=Path("fatality-ledger/schemas/p1-v2-core-evidence-records-1.0-proposed.schema.json")
PLAN=Path("fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json")
def verify(schema,plan):
 issues=[]
 def add(code,path,message):issues.append({"code":code,"path":path,"message":message})
 defs=schema.get("$defs",{})
 source=defs.get("source",{});version=defs.get("source_version",{});link=defs.get("claim_source_link",{})
 cp=version.get("properties",{}).get("preserved_copy_ref",{})
 variants=cp.get("oneOf",[])
 copy=next((x for x in variants if x.get("type")=="object"),None)
 if len(variants)!=1 or copy is None:add("SVP-001","/$defs/source_version/properties/preserved_copy_ref","source_version must require a non-null preserved-copy reference")
 else:
  props=copy.get("properties",{})
  for field in ("content_digest","captured_at","source_version_id"):
   if field not in copy.get("required",[]):add("SVP-002",f"/$defs/source_version/properties/preserved_copy_ref/required","verified-copy reference must require "+field)
  if props.get("content_digest")!={"type":"string","pattern":"^[a-f0-9]{64}$"}:add("SVP-003","/$defs/source_version/properties/preserved_copy_ref/content_digest","content digest must be a 64-character lowercase SHA-256 hex string")
  if props.get("captured_at")!={"type":"string","format":"date-time"}:add("SVP-004","/$defs/source_version/properties/preserved_copy_ref/captured_at","capture time must be an RFC3339 date-time")
  if props.get("source_version_id",{}).get("type")!="string":add("SVP-005","/$defs/source_version/properties/preserved_copy_ref/source_version_id","copy locator must identify the source version")
 if "current_version_id" not in source.get("required",[]):add("SVP-006","/$defs/source/required","source.current_version_id must be explicit, including null")
 elif source.get("properties",{}).get("current_version_id",{}).get("oneOf") is None:add("SVP-007","/$defs/source/properties/current_version_id","current_version_id must allow explicit null")
 if "source_version_id" not in link.get("required",[]):add("SVP-008","/$defs/claim_source_link/required","claim_source_link must require a source_version_id")
 rows={r.get("mapping_id"):r for r in plan.get("mappings",[]) if isinstance(r,dict)}
 pub=rows.get("LMAP-044")
 if not pub or pub.get("candidate_target_record_family")!="source" or pub.get("candidate_target_field")!="legacy_field_captures" or pub.get("candidate_target_field_path")!="/legacy_field_captures":add("SVP-009","/mappings/LMAP-044","published_at must be preserved only as a raw source legacy-field capture")
 if pub and "source_version" in str(pub).lower():add("SVP-010","/mappings/LMAP-044","published_at mapping must not create a source_version")
 return {"runner":"p1-v2-source-version-evidence-policy","runner_version":"0.1.0-proposed","state":"PASS" if not issues else "FAIL","issue_count":len(issues),"issues":issues,"policy":"metadata_only_source_has_null_current_version_id; source_version_requires_verified_copy_locator_digest_and_capture_time; claim_source_link_requires_source_version_id","mapping_execution":"NOT_RUN","target_records_generated":False,"production_data_mutated":False,"read_only":True}
def main():
 p=argparse.ArgumentParser();p.add_argument("--schema",type=Path,default=SCHEMA);p.add_argument("--plan",type=Path,default=PLAN);a=p.parse_args()
 result=verify(json.loads(a.schema.read_text()),json.loads(a.plan.read_text()));json.dump(result,sys.stdout,indent=2);print();return 0 if result["state"]=="PASS" else 1
if __name__=="__main__":raise SystemExit(main())
