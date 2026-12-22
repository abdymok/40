#!/usr/bin/env python3
"""Bounded read-only semantic subset for approved Decisions 131 and 132."""
from __future__ import annotations
import json, re, sys
from collections import Counter
from pathlib import Path
from typing import Any

PACKS = (
    "source-relationship-fixtures-v0.1.0-proposed.json",
    "source-assessment-fixtures-v0.1.0-proposed.json",
    "source-relationship-assessment-identity-fixtures-v0.1.0-proposed.json",
    "source-lineage-fixtures-v0.1.0-proposed.json",
)
ID_FIELDS = {
    "source":"source_id", "source_version":"source_version_id",
    "source_observation":"source_observation_id", "claim_source_link":"claim_source_link_id",
    "source_relationship":"source_relationship_id", "source_assessment":"source_assessment_id",
    "incident_identity_decision":"incident_identity_decision_id",
}
REL_EVIDENCE={"source_version","source_observation","claim_source_link"}
ASSESS_EVIDENCE={"source_version","source_observation","source_relationship","claim_source_link"}
NUMERIC_SCORE=re.compile(
    r"(?:\b(?:score|rating)\s*[:=]?\s*\d)|(?:\b\d+\s*/\s*\d+\b)|"
    r"(?:\b\d+\s*stars?\b)|(?:\b(?:first|second|third|fourth|fifth)\s+(?:grade|rank|score)\b)",
    re.I,
)

def build_index(records):
    result={}
    for record in records:
        kind=record.get("record_type")
        field=ID_FIELDS.get(kind)
        rid=record.get(field) if field else None
        if isinstance(rid,str):
            result[(kind,rid)]=record
    return result

def source_version_issues(record,index):
    issues=[]
    prior_id=record.get("supersedes_source_version_id")
    if prior_id is not None:
        prior=index.get(("source_version",prior_id))
        if prior is None:
            issues.append("superseded source version does not resolve")
        elif prior_id==record.get("source_version_id"):
            issues.append("source version cannot supersede itself")
        elif prior.get("source_id")!=record.get("source_id"):
            issues.append("source version supersession must retain source identity")
    return issues

def source_issues(record,index):
    issues=[]
    current_id=record.get("current_version_id")
    if current_id is not None:
        current=index.get(("source_version",current_id))
        if current is None:
            issues.append("source current_version_id does not resolve")
        elif current.get("source_id")!=record.get("source_id"):
            issues.append("source current_version_id belongs to a different source")
    return issues

def relationship_issues(record,index):
    issues=[]
    a,b=record.get("source_a_id"),record.get("source_b_id")
    kind,direction,status=record.get("relationship_type"),record.get("direction"),record.get("relationship_status")
    if a==b:
        issues.append("source pair must contain distinct sources")
    if kind=="shares_origin_with" and direction!="undirected":
        issues.append("shares_origin_with requires undirected direction")
    if kind in {"mirrors","republication_of","syndicated_from","translated_from","quotes","derived_from"} and direction=="undirected":
        issues.append("directional relationship cannot use undirected direction")
    if kind=="related_unspecified" and direction not in {"undirected","unknown"}:
        issues.append("related_unspecified cannot imply derivation")
    for side,source_id in (("a",a),("b",b)):
        vid=record.get(f"source_{side}_version_id")
        if vid is not None:
            version=index.get(("source_version",vid))
            if version is None:
                issues.append(f"source_{side}_version_id does not resolve")
            elif version.get("source_id")!=source_id:
                issues.append(f"source_{side}_version_id belongs to a different source")
    prior_id=record.get("supersedes_relationship_id")
    if prior_id is not None:
        prior=index.get(("source_relationship",prior_id))
        if prior is None:
            issues.append("superseded source relationship does not resolve")
        elif prior_id==record.get("source_relationship_id"):
            issues.append("source relationship cannot supersede itself")
        else:
            for field in ("source_a_id","source_b_id","relationship_type","direction"):
                if prior.get(field)!=record.get(field):
                    issues.append(f"relationship supersession must retain {field}")
    refs=record.get("evidence_refs") or []
    locators=record.get("evidence_locators") or []
    if status!="unresolved" and not refs and not locators:
        issues.append("non-unresolved relationship requires evidence")
    if status=="unresolved" and not refs and not locators:
        rationale=str(record.get("rationale") or "").lower()
        if not any(x in rationale for x in ("no evidence","no reliable evidence","cannot establish","cannot determine","unresolved","unknown")):
            issues.append("unresolved relationship must explain its evidence gap")
    for ref in refs:
        if not isinstance(ref,dict):
            issues.append("relationship evidence must use typed references")
        elif ref.get("record_type") not in REL_EVIDENCE:
            issues.append("relationship evidence family is not allowed")
        elif (ref.get("record_type"),ref.get("record_id")) not in index:
            issues.append("relationship evidence reference does not resolve")
    return issues

def assessment_issues(record,index):
    issues=[]
    dimension=record.get("assessment_dimension")
    subjects=record.get("subject_refs") or []
    refs=record.get("evidence_refs") or []
    locators=record.get("evidence_locators") or []
    scope=str(record.get("assessment_scope") or "").strip().lower()
    conclusion=str(record.get("assessment_conclusion") or "")
    status=record.get("assessment_status")
    if dimension in {"authority","reliability"} and len(subjects)!=1:
        issues.append(f"{dimension} assessment requires exactly one subject")
    if dimension=="independence":
        if len(subjects)!=2:
            issues.append("independence requires exactly two subjects")
        elif (not all(isinstance(x,dict) for x in subjects)
              or subjects[0].get("record_type")!=subjects[1].get("record_type")
              or subjects[0].get("record_id")==subjects[1].get("record_id")
              or subjects[0].get("record_type") not in {"source","source_version"}):
            issues.append("independence requires two distinct subjects of the same allowed family")
    if scope.startswith("always ") or scope in {"always reliable","always authoritative","always independent","universally reliable","universally authoritative","all topics","all subjects","in all contexts"}:
        issues.append("assessment scope must not be universal")
    if NUMERIC_SCORE.search(conclusion):
        issues.append("assessment conclusion must not contain numeric or ordinal scores")
    if not refs and not locators:
        if status!="unresolved":
            issues.append("evidence may be empty only for an unresolved assessment")
        elif not any(x in str(record.get("rationale") or "").lower() for x in ("no evidence","cannot establish","cannot determine","evidence gap","unresolved")):
            issues.append("unresolved assessment must explain its evidence gap")
    if dimension=="independence":
        has_relationship=any(isinstance(x,dict) and x.get("record_type")=="source_relationship" for x in refs)
        definitive=re.search(r"\b(independent|independence|dependent|derivative|not independent)\b",conclusion,re.I)
        if definitive and not has_relationship:
            issues.append("definitive independence conclusion requires source_relationship evidence")
    for ref in refs:
        if not isinstance(ref,dict):
            issues.append("assessment evidence must use typed references")
        elif ref.get("record_type") not in ASSESS_EVIDENCE:
            issues.append("assessment evidence family is not allowed")
        elif (ref.get("record_type"),ref.get("record_id")) not in index:
            issues.append("assessment evidence reference does not resolve")
    prior_id=record.get("supersedes_assessment_id")
    if prior_id is not None:
        prior=index.get(("source_assessment",prior_id))
        if prior is None:
            issues.append("superseded assessment does not resolve")
        else:
            key=lambda items: sorted((x.get("record_type"),x.get("record_id")) for x in items if isinstance(x,dict))
            if prior.get("assessment_dimension")!=dimension:
                issues.append("supersession must retain assessment dimension")
            if key(prior.get("subject_refs") or [])!=key(subjects):
                issues.append("supersession must retain subject lineage")
            if prior.get("assessment_scope")!=record.get("assessment_scope"):
                issues.append("supersession must retain assessment scope")
    return issues

def lineage_issues(records,index):
    issues=[]
    families=(
        ("source_version","source_version_id","supersedes_source_version_id"),
        ("source_relationship","source_relationship_id","supersedes_relationship_id"),
        ("source_assessment","source_assessment_id","supersedes_assessment_id"),
    )
    for family,id_field,parent_field in families:
        parent_by_child={}
        children=Counter()
        for record in records:
            if record.get("record_type")!=family:
                continue
            rid=record.get(id_field)
            prior_id=record.get(parent_field)
            if not isinstance(rid,str) or prior_id is None:
                continue
            if prior_id==rid:
                issues.append(f"{family} lineage cannot self-reference")
                continue
            if (family,prior_id) not in index:
                continue
            parent_by_child[rid]=prior_id
            children[prior_id]+=1
        for prior_id,count in children.items():
            if count>1:
                issues.append(f"{family} lineage branches from {prior_id} to {count} successors")
        for start in parent_by_child:
            seen=set()
            current=start
            while current in parent_by_child:
                if current in seen:
                    issues.append(f"{family} lineage contains a cycle")
                    break
                seen.add(current)
                current=parent_by_child[current]
    return issues

def evaluate(fixture):
    records=fixture.get("records") or []
    index=build_index(records)
    issues=[]
    for record in records:
        if record.get("record_type")=="source":
            issues.extend(source_issues(record,index))
        elif record.get("record_type")=="source_version":
            issues.extend(source_version_issues(record,index))
        elif record.get("record_type")=="source_relationship":
            issues.extend(relationship_issues(record,index))
        elif record.get("record_type")=="source_assessment":
            issues.extend(assessment_issues(record,index))
    issues.extend(lineage_issues(records,index))
    actual="REJECT" if issues else "PASS"
    expected=fixture.get("expected_semantic_outcome")
    return {"fixture_id":fixture.get("fixture_id") or fixture.get("id") or "UNIDENTIFIED","expected":expected,"actual":actual,"matched":actual==expected,"issues":issues}

def run(fixtures_dir:Path):
    results=[]
    for filename in PACKS:
        path=fixtures_dir/filename
        if not path.exists(): continue
        pack=json.loads(path.read_text(encoding="utf-8"))
        for fixture in pack.get("fixtures",[]):
            if fixture.get("expected_semantic_outcome") not in {"PASS","REJECT"} or not fixture.get("records"): continue
            results.append({**evaluate(fixture),"fixture_pack":filename})
    counts=Counter(x["actual"] for x in results)
    summary={"runner":"p1-v2-source-relationship-assessment-semantic-subset","runner_version":"0.1.0-proposed","read_only":True,"production_data_mutated":False,"fixtures_evaluated":len(results),"expected_outcomes_matched":sum(x["matched"] for x in results),"outcome_counts":dict(sorted(counts.items())),"unexpected_outcomes":[{k:x[k] for k in ("fixture_pack","fixture_id","expected","actual","issues")} for x in results if not x["matched"]],"results":results,"scope":"bounded synthetic semantic subset for Decisions 131 and 132; identity allocation, full lineage, production data and append-only storage are not certified"}
    return summary,0 if not summary["unexpected_outcomes"] else 1

def main():
    root=Path(__file__).resolve().parents[1]
    summary,code=run(root/"fatality-ledger/fixtures/v2-evidence-model")
    print(json.dumps(summary,indent=2,sort_keys=True))
    return code

if __name__=="__main__":
    raise SystemExit(main())
