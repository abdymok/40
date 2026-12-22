#!/usr/bin/env python3
"""Bounded semantic validation for incident-identity merge/split fixtures.

Only synthetic decision-local contracts are evaluated. Resolution of incident
history across the pinned production dataset, append-only persistence and
D/A/P non-mutation are separate gates and are not claimed by this checker.
"""
from __future__ import annotations
import argparse, json, sys
from collections import Counter
from pathlib import Path
from typing import Any

FIXTURE = Path("fatality-ledger/fixtures/incident-identity-contract/identity-merge-split-record-fixtures-v0.1.0-proposed.json")
SCHEMA = Path("fatality-ledger/schemas/p1-v2-source-relationship-assessment-identity-1.0-proposed.schema.json")
EXPECTED = {"IIDC-R-001":"PASS","IIDC-R-002":"REJECT"}

def evaluate_decision_lineage(records: list[dict[str, Any]]) -> dict[str, Any]:
    """Check identity-decision supersession references within one pinned record set."""
    index: dict[str, dict[str, Any]] = {}
    issues: list[str] = []
    for record in records:
        if record.get("record_type") != "incident_identity_decision":
            continue
        rid = record.get("incident_identity_decision_id")
        if not isinstance(rid, str) or not rid:
            issues.append("identity decision has no stable ID")
            continue
        if rid in index:
            issues.append(f"duplicate identity decision ID {rid}")
        else:
            index[rid] = record

    parent_by_child: dict[str, str] = {}
    children = Counter()
    for rid, record in index.items():
        prior_id = record.get("supersedes_decision_id")
        if prior_id is None:
            continue
        if prior_id == rid:
            issues.append(f"identity decision {rid} cannot supersede itself")
            continue
        prior = index.get(prior_id)
        if prior is None:
            issues.append(f"identity decision {rid} supersedes missing decision {prior_id}")
            continue
        if prior.get("decision_status") != "superseded":
            issues.append(f"prior identity decision {prior_id} must be marked superseded")
        parent_by_child[rid] = prior_id
        children[prior_id] += 1
    for prior_id, count in children.items():
        if count > 1:
            issues.append(f"identity decision lineage branches from {prior_id} to {count} successors")

    for start in parent_by_child:
        seen: set[str] = set()
        current = start
        while current in parent_by_child:
            if current in seen:
                issues.append("identity decision supersession lineage contains a cycle")
                break
            seen.add(current)
            current = parent_by_child[current]

    return {
        "record_count": len(index),
        "supersession_edges": len(parent_by_child),
        "state": "REJECT" if issues else "PASS",
        "issues": sorted(set(issues)),
        "read_only": True,
    }


def evaluate(fixture: dict[str, Any]) -> dict[str, Any]:
    fid=fixture.get("fixture_id")
    expected=EXPECTED.get(fid)
    records=[r for r in fixture.get("records",[]) if r.get("record_type")=="incident_identity_decision"]
    issues=[]
    if expected is None:
        return {"fixture_id":fid,"expected":None,"actual":"NOT_RUN","matched":False,"issues":["not in bounded identity subset"]}
    if len(records)!=1:
        issues.append("exactly one identity decision is required per scenario")
        decision={}
    else:
        decision=records[0]
    operation=decision.get("operation")
    preds=decision.get("predecessor_incident_refs",[])
    succs=decision.get("successor_incident_refs",[])
    pred_ids=[x.get("record_id") for x in preds]
    succ_ids=[x.get("record_id") for x in succs]
    if len(pred_ids)!=len(set(pred_ids)) or len(succ_ids)!=len(set(succ_ids)):
        issues.append("predecessor and successor incident references must be unique")
    if set(pred_ids)&set(succ_ids):
        issues.append("identity decision cannot silently reuse a predecessor as a successor")
    if operation=="merge" and (len(pred_ids)<2 or len(succ_ids)!=1):
        issues.append("merge requires at least two predecessors and exactly one successor")
    if operation=="split" and (len(pred_ids)!=1 or len(succ_ids)<2):
        issues.append("split requires exactly one predecessor and at least two successors")
    refs=decision.get("evidence_refs",[])
    expected_items={(x.get("record_type"),x.get("record_id")) for x in refs}
    allocations=decision.get("claim_evidence_allocation",[])
    seen=Counter()
    for item in allocations:
        ref=item.get("item_ref",{})
        key=(ref.get("record_type"),ref.get("record_id"))
        seen[key]+=1
        status=item.get("allocation_status")
        target=item.get("successor_incident_ref")
        reason=item.get("unallocated_reason")
        shared=item.get("shared_application_rationale")
        if key not in expected_items:
            issues.append(f"allocation item {key} is not present in decision evidence_refs")
        if status=="allocated":
            if not target or target.get("record_type")!="incident" or target.get("record_id") not in succ_ids:
                issues.append(f"allocated item {key} must target one of this decision's successors")
            if reason is not None:
                issues.append(f"allocated item {key} cannot also carry an unallocated reason")
        elif status=="unallocated":
            if target is not None or not isinstance(reason,str) or not reason.strip():
                issues.append(f"unallocated item {key} requires no successor and an explicit reason")
        else:
            issues.append(f"allocation item {key} has an unknown allocation status")
    for key in expected_items:
        if seen[key]==0:
            issues.append(f"claim/evidence item {key} is silently omitted from allocation")
        if seen[key]>1:
            rows=[x for x in allocations if (x.get("item_ref",{}).get("record_type"),x.get("item_ref",{}).get("record_id"))==key]
            targets=[x.get("successor_incident_ref",{}).get("record_id") for x in rows if x.get("allocation_status")=="allocated"]
            if len(targets)!=len(set(targets)) or any(not isinstance(x.get("shared_application_rationale"),str) or not x["shared_application_rationale"].strip() for x in rows):
                issues.append(f"repeated item {key} requires distinct successors and an explicit shared-application rationale")
    for key in seen:
        if key not in expected_items:
            continue
    actual="REJECT" if issues else "PASS"
    return {"fixture_id":fid,"expected":expected,"actual":actual,"matched":actual==expected,"issues":issues}

def run(fixture_path:Path=FIXTURE, schema_path:Path=SCHEMA)->dict[str,Any]:
    pack=json.loads(fixture_path.read_text(encoding="utf-8"))
    schema=json.loads(schema_path.read_text(encoding="utf-8"))
    try:
        from jsonschema import Draft202012Validator
    except ImportError as exc:
        raise RuntimeError("jsonschema is required for identity schema validation") from exc
    validator=Draft202012Validator(schema)
    structural=[]
    for fixture in pack.get("fixtures",[]):
        if fixture.get("fixture_id") not in EXPECTED: continue
        for record in fixture.get("records",[]):
            if record.get("record_type")=="incident_identity_decision":
                errors=sorted(validator.iter_errors(record),key=lambda e:list(e.absolute_path))
                structural.append({"fixture_id":fixture["fixture_id"],"valid":not errors,"errors":[e.message for e in errors]})
    semantic=[evaluate(x) for x in pack.get("fixtures",[]) if x.get("fixture_id") in EXPECTED]
    all_identity_records = [
        record for fixture in pack.get("fixtures", [])
        for record in fixture.get("records", [])
        if record.get("record_type") == "incident_identity_decision"
    ]
    decision_lineage = evaluate_decision_lineage(all_identity_records)
    counts=dict(sorted(Counter(x["actual"] for x in semantic).items()))
    return {
      "runner":"p1-v2-incident-identity-merge-split-semantic-subset",
      "runner_version":"0.1.0-proposed",
      "fixtures_evaluated":len(semantic),
      "structural_records_valid":sum(x["valid"] for x in structural),
      "structural_record_count":len(structural),
      "expected_outcomes_matched":sum(x["matched"] for x in semantic),
      "outcome_counts":counts,
      "structural_results":structural,
      "results":semantic,
      "decision_lineage":decision_lineage,
      "unresolved_boundaries":["production incident-history resolution","append-only persistence proof","production-wide identity-decision supersession acyclicity","D/A/P non-mutation integration proof"],
      "read_only":True,"production_data_mutated":False
    }

def main()->int:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--fixture",type=Path,default=FIXTURE)
    p.add_argument("--schema",type=Path,default=SCHEMA)
    args=p.parse_args()
    result=run(args.fixture,args.schema)
    json.dump(result,sys.stdout,indent=2,sort_keys=True);sys.stdout.write("\n")
    return 0 if result["expected_outcomes_matched"]==result["fixtures_evaluated"] and all(x["valid"] for x in result["structural_results"]) and result["decision_lineage"]["state"]=="PASS" else 1

if __name__=="__main__": raise SystemExit(main())
