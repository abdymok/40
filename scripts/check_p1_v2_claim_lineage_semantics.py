#!/usr/bin/env python3
"""Bounded read-only claim and claim-assessment lineage semantic checks."""
from __future__ import annotations
import json
import sys
from collections import Counter
from pathlib import Path

ID_FIELDS = {
    "claim": "claim_id",
    "claim_source_link": "claim_source_link_id",
    "claim_assessment": "claim_assessment_id",
}

def build_index(records):
    index = {}
    duplicates = []
    for record in records:
        if not isinstance(record, dict):
            continue
        kind = record.get("record_type")
        field = ID_FIELDS.get(kind)
        rid = record.get(field) if field else None
        if isinstance(rid, str):
            key = (kind, rid)
            if key in index:
                duplicates.append(f"duplicate {kind} ID {rid}")
            else:
                index[key] = record
    return index, duplicates

def has_cycle(parent_by_child):
    for start in parent_by_child:
        seen = set()
        current = start
        while current in parent_by_child:
            if current in seen:
                return True
            seen.add(current)
            current = parent_by_child[current]
    return False

def evaluate(fixture):
    records = fixture.get("records") or []
    index, issues = build_index(records)
    claims = {rid: r for (kind, rid), r in index.items() if kind == "claim"}
    links = {rid: r for (kind, rid), r in index.items() if kind == "claim_source_link"}
    assessments = {rid: r for (kind, rid), r in index.items() if kind == "claim_assessment"}

    claim_parent = {}
    claim_children = Counter()
    for rid, claim in claims.items():
        prior_id = claim.get("supersedes_claim_id")
        if prior_id is None:
            continue
        prior = claims.get(prior_id)
        if prior is None:
            issues.append(f"claim {rid} supersedes a missing claim {prior_id}")
            continue
        if prior_id == rid:
            issues.append(f"claim {rid} cannot supersede itself")
        if prior.get("incident_id") != claim.get("incident_id"):
            issues.append(f"claim {rid} changes incident identity within its lineage")
        if prior.get("proposition_type") != claim.get("proposition_type"):
            issues.append(f"claim {rid} changes proposition type within its lineage")
        if prior.get("subject_ref") != claim.get("subject_ref"):
            issues.append(f"claim {rid} changes subject within its lineage")
        claim_parent[rid] = prior_id
        claim_children[prior_id] += 1
    if any(n > 1 for n in claim_children.values()):
        issues.append("claim supersession lineage branches to multiple successors")
    if has_cycle(claim_parent):
        issues.append("claim supersession lineage contains a cycle")

    assessment_parent = {}
    assessment_children = Counter()
    for rid, assessment in assessments.items():
        claim_id = assessment.get("claim_id")
        if claim_id not in claims:
            issues.append(f"assessment {rid} references a missing claim")
        prior_id = assessment.get("supersedes_assessment_id")
        if prior_id is not None:
            prior = assessments.get(prior_id)
            if prior is None:
                issues.append(f"assessment {rid} supersedes a missing assessment")
            else:
                if prior.get("claim_id") != claim_id:
                    issues.append(f"assessment {rid} supersedes an assessment for a different claim")
                if prior.get("status") != "superseded":
                    issues.append(f"prior assessment {prior_id} is not marked superseded")
                assessment_parent[rid] = prior_id
                assessment_children[prior_id] += 1
        claim = claims.get(claim_id)
        expected_prior_claim = claim.get("supersedes_claim_id") if claim else None
        if assessment.get("supersedes_claim_id") != expected_prior_claim:
            issues.append(f"assessment {rid} does not mirror its claim's separate supersession reference")
        for link_id in assessment.get("evidence_link_ids") or []:
            link = links.get(link_id)
            if link is None:
                issues.append(f"assessment {rid} references a missing evidence link {link_id}")
            elif link.get("claim_id") != claim_id:
                issues.append(f"assessment {rid} uses an evidence link belonging to another claim")
    if any(n > 1 for n in assessment_children.values()):
        issues.append("assessment supersession lineage branches to multiple successors")
    if has_cycle(assessment_parent):
        issues.append("assessment supersession lineage contains a cycle")

    for predecessor_id in claim_children:
        predecessor_assessments = [
            item for item in assessments.values()
            if item.get("claim_id") == predecessor_id
        ]
        if predecessor_assessments and not any(
            item.get("status") == "superseded" for item in predecessor_assessments
        ):
            issues.append(f"predecessor claim {predecessor_id} has no superseded assessment")

    for rid, link in links.items():
        if link.get("claim_id") not in claims:
            issues.append(f"claim-source link {rid} references a missing claim")

    actual = "REJECT" if issues else "PASS"
    expected = fixture.get("expected_semantic_outcome")
    return {
        "fixture_id": fixture.get("fixture_id") or fixture.get("id") or "UNIDENTIFIED",
        "expected": expected, "actual": actual, "matched": actual == expected,
        "issues": issues,
    }

def run(fixtures_dir: Path):
    path = fixtures_dir / "incident-fact-claim-fixtures-v0.1.0-proposed.json"
    pack = json.loads(path.read_text(encoding="utf-8"))
    results = []
    for fixture in pack.get("fixtures", []):
        if fixture.get("expected_semantic_outcome") not in {"PASS", "REJECT"}:
            continue
        if not fixture.get("records"):
            continue
        results.append({**evaluate(fixture), "fixture_pack": path.name})
    counts = Counter(x["actual"] for x in results)
    summary = {
        "runner": "p1-v2-claim-lineage-semantic-subset",
        "runner_version": "0.1.0-proposed",
        "read_only": True,
        "production_data_mutated": False,
        "fixtures_evaluated": len(results),
        "expected_outcomes_matched": sum(x["matched"] for x in results),
        "outcome_counts": dict(sorted(counts.items())),
        "unexpected_outcomes": [
            {k: x[k] for k in ("fixture_pack", "fixture_id", "expected", "actual", "issues")}
            for x in results if not x["matched"]
        ],
        "results": results,
        "scope": "synthetic claim and assessment lineage subset; full dataset history, append-only persistence and D/A/P integration remain NOT_RUN",
    }
    return summary, 0 if not summary["unexpected_outcomes"] else 1

def main():
    root = Path(__file__).resolve().parents[1]
    summary, code = run(root / "fatality-ledger/fixtures/v2-evidence-model")
    print(json.dumps(summary, indent=2, sort_keys=True))
    return code

if __name__ == "__main__":
    raise SystemExit(main())
