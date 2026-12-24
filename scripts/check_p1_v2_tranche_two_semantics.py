#!/usr/bin/env python3
"""Bounded semantic checks for the fourteen tranche-two synthetic scenarios.

This checker evaluates only the record-bearing fixture cases. Structural-negative
cases are deliberately marked NOT_RUN here because they must be rejected by the
JSON Schema layer before semantic evaluation. No production data is read or changed.
"""
from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path
from typing import Any

FIXTURE_PATH = Path("fatality-ledger/fixtures/v2-evidence-model/tranche-two-ledger-record-schema-fixtures-v0.1.0-proposed.json")
EXPECTED = {
    "T2SC-001": "PASS", "T2SC-002": "NOT_RUN",
    "T2SC-003": "PASS", "T2SC-004": "NOT_RUN",
    "T2SC-005": "PASS", "T2SC-006": "REJECT",
    "T2SC-007": "PASS", "T2SC-008": "REJECT",
    "T2SC-009": "PASS", "T2SC-010": "REJECT",
    "T2SC-011": "PASS", "T2SC-012": "REJECT",
    "T2SC-013": "PASS", "T2SC-014": "NOT_RUN",
}

def by_type(records: list[dict[str, Any]], kind: str) -> list[dict[str, Any]]:
    return [r for r in records if r.get("record_type") == kind]

def evaluate(fixture: dict[str, Any]) -> dict[str, Any]:
    fid = fixture.get("fixture_id")
    expected = EXPECTED.get(fid)
    records = fixture.get("records", [])
    issues: list[str] = []
    if expected is None:
        return {"fixture_id": fid, "expected": None, "actual": "NOT_RUN", "matched": False, "issues": ["unregistered scenario"]}
    if expected == "NOT_RUN":
        return {"fixture_id": fid, "expected": expected, "actual": "NOT_RUN", "matched": True, "issues": []}

    units = by_type(records, "fatality_unit")
    cohorts = by_type(records, "count_cohort")
    partitions = by_type(records, "count_partition")
    decisions = by_type(records, "scope_decision")
    checkpoints = by_type(records, "p_checkpoint")
    contributions = by_type(records, "p_contribution")
    transitions = by_type(records, "p_transition")
    timings = by_type(records, "timing_assertion")

    if fid == "T2SC-001":
        if len(units) != 1 or units[0].get("quantity") is not None or not units[0].get("evidence_refs"):
            issues.append("fatality unit must represent exactly one evidenced death and must not carry aggregate quantity")
    elif fid == "T2SC-003":
        if len(cohorts) != 1 or type(cohorts[0].get("quantity")) is not int or cohorts[0]["quantity"] <= 0 or not cohorts[0].get("evidence_refs"):
            issues.append("cohort requires a positive integer quantity and evidence")
    elif fid in {"T2SC-005", "T2SC-006"}:
        if len(partitions) != 1 or len(decisions) != 1:
            issues.append("scope allocation requires one partition and one decision")
        else:
            p, d = partitions[0], decisions[0]
            component_quantities: dict[tuple[str, str], int] = {}
            for u in units:
                component_quantities[("fatality_unit", u.get("fatality_unit_id"))] = 1
            for c in cohorts:
                component_quantities[("count_cohort", c.get("cohort_id"))] = c.get("quantity", 0)
            allocated: set[tuple[str, str]] = set()
            allocated_total = 0
            for a in d.get("allocations", []):
                component_total = 0
                for ref in a.get("component_refs", []):
                    key = (ref.get("component_type"), ref.get("component_id"))
                    if key in allocated:
                        issues.append("a partition component is allocated more than once")
                    allocated.add(key)
                    if key not in component_quantities:
                        issues.append("allocation references a component absent from this scenario")
                    component_total += component_quantities.get(key, 0)
                if a.get("quantity") != component_total:
                    issues.append("allocation quantity must equal the full quantity of its referenced components; no remainder may be inferred")
                allocated_total += a.get("quantity", 0)
            if d.get("documented_deaths_at_decision") != p.get("documented_deaths_snapshot"):
                issues.append("scope decision D snapshot differs from its bound partition")
            if d.get("count_partition_id") != p.get("partition_id"):
                issues.append("scope decision is not bound to the partition under review")
            if fid == "T2SC-005":
                if p.get("coverage") != "complete" or p.get("partition_status") != "confirmed" or allocated_total != p.get("documented_deaths_snapshot"):
                    issues.append("complete allocation must reconcile to a confirmed complete partition")
                if d.get("allocation_coverage") != "complete" or d.get("approval_status") != "approved":
                    issues.append("complete A-eligible decision requires complete coverage and explicit approval")
    elif fid == "T2SC-007":
        if len(checkpoints) != 1:
            issues.append("expected one historical checkpoint")
        else:
            c = checkpoints[0]
            if c.get("reconciliation_status") != "legacy_unallocated" or c.get("opening_carry_forward_quantity") is not None:
                issues.append("unknown historical opening composition must remain null and legacy_unallocated")
            if not c.get("publication_evidence_refs") or c.get("displayed_total") is None:
                issues.append("historical displayed total and publication evidence must be preserved")
    elif fid == "T2SC-008":
        c = checkpoints[0] if checkpoints else {}
        if c.get("reconciliation_status") == "reconciled" and c.get("opening_carry_forward_quantity") == 0 and not c.get("opening_carry_forward_evidence_refs"):
            issues.append("zero opening carry-forward cannot be asserted without evidence; historical P cannot be recomputed from current A")
    elif fid == "T2SC-009":
        if len(contributions) != 1 or contributions[0].get("incremental_quantity") is not None or contributions[0].get("cumulative_quantity") != 3:
            issues.append("incremental and cumulative membership must remain independent nullable measures")
    elif fid == "T2SC-010":
        keys = [(c.get("incident_id"), c.get("checkpoint_id")) for c in contributions]
        if len(keys) != len(set(keys)):
            issues.append("one incident cannot have multiple cumulative contribution rows at the same checkpoint")
    elif fid == "T2SC-011":
        if len(checkpoints) != 2 or len(transitions) != 1:
            issues.append("withdrawal requires predecessor, successor and one transition")
        else:
            by_id = {c.get("checkpoint_id"): c for c in checkpoints}
            t = transitions[0]
            before, after = by_id.get(t.get("from_checkpoint_id")), by_id.get(t.get("to_checkpoint_id"))
            component_sum = sum(x.get("signed_delta", 0) for x in t.get("component_deltas", []))
            if before is None or after is None or before.get("displayed_total", 0) + t.get("signed_total_delta", 0) != after.get("displayed_total"):
                issues.append("successor displayed P must equal predecessor P plus signed transition delta")
            if component_sum != t.get("signed_total_delta") or t.get("signed_total_delta", 0) >= 0:
                issues.append("withdrawal component deltas must reconcile to a negative signed total delta")
            if after and after.get("displayed_total", -1) < 0:
                issues.append("withdrawal cannot produce a negative published total")
    elif fid == "T2SC-012":
        keys = [t.get("idempotency_key") for t in transitions]
        successors = [t.get("to_checkpoint_id") for t in transitions]
        if len(keys) != len(set(keys)) or len(successors) != len(set(successors)):
            issues.append("same idempotency key cannot authorize changed content or competing successors")
    elif fid == "T2SC-013":
        if len(timings) != 1:
            issues.append("expected one timing assertion")
        else:
            t = timings[0]
            populated = [k for k in ("date_value", "datetime_value", "interval_start", "interval_end") if t.get(k) is not None]
            if t.get("value_kind") != "date" or populated != ["date_value"] or not t.get("original_wording"):
                issues.append("date precision must use only date_value and preserve original wording")

    actual = "REJECT" if issues else "PASS"
    return {"fixture_id": fid, "expected": expected, "actual": actual, "matched": actual == expected, "issues": issues}

def run(path: Path = FIXTURE_PATH) -> dict[str, Any]:
    pack = json.loads(path.read_text(encoding="utf-8"))
    results = [evaluate(x) for x in pack.get("fixtures", [])]
    counts = dict(sorted(Counter(x["actual"] for x in results).items()))
    return {
        "runner": "p1-v2-tranche-two-semantic-subset",
        "runner_version": "0.1.0-proposed",
        "scope": "fourteen synthetic tranche-two cases; structural-negative cases are not semantically executed",
        "fixtures_evaluated": len(results),
        "expected_outcomes_matched": sum(x["matched"] for x in results),
        "outcome_counts": counts,
        "unexpected_outcomes": [x for x in results if not x["matched"]],
        "results": results,
        "read_only": True,
        "production_data_mutated": False,
        "fixture_pack_execution_status_mutated": False,
    }

def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--fixture", type=Path, default=FIXTURE_PATH)
    args = parser.parse_args()
    result = run(args.fixture)
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0 if not result["unexpected_outcomes"] else 1

if __name__ == "__main__":
    raise SystemExit(main())
