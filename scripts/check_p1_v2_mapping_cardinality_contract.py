#!/usr/bin/env python3
"""Validate the proposal-only collection expansion and raw-array grouping contract."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

DEFAULT_PLAN = Path("fatality-ledger/config/p1-v2-legacy-mapping-plan-0.1.0-proposed.json")

EXPECTED = {
    "LMAP-012": ("collection_expansion", "incident", "/revision_history", "revision_annotation", "one_to_many_variable", "expand_revision_history_elements_in_source_order"),
    "LMAP-024": ("collection_expansion", "incident", "/sources", "source", "one_to_many_variable", "expand_source_objects_in_source_order_without_url_deduplication"),
    "LMAP-022": ("parent_array_grouping_assertion", "incident", "/revision_history/*/source_ids/*", "revision_annotation", "many_to_one", "preserve_items_in_parent_raw_array_by_source_ordinal"),
    "LMAP-042": ("parent_array_grouping_assertion", "revision", "/source_ids/*", "revision_annotation", "many_to_one", "preserve_items_in_parent_raw_array_by_source_ordinal"),
    "LMAP-013": ("expanded_record_field_capture", "incident", "/revision_history/*", "revision_annotation", "one_to_one", None),
    "LMAP-025": ("expanded_record_field_capture", "incident", "/sources/*", "source", "one_to_one", None),
    "LMAP-031": ("field_capture", "incident", "/sources/*/supports", "incident", "one_to_one", None),
    "LMAP-032": ("field_capture", "incident", "/sources/*/supports/*", "incident", "one_to_one", None),
}


def expand_collection(values: Any) -> list[tuple[int, Any]]:
    """Synthetic contract helper: retain each element and its original ordinal."""
    if not isinstance(values, list):
        raise TypeError("collection value must be an array")
    return list(enumerate(values))


def preserve_parent_array(values: Any) -> tuple[tuple[int, Any], ...]:
    """Synthetic contract helper: preserve child values in their parent-array order."""
    if not isinstance(values, list):
        raise TypeError("parent array must be an array")
    return tuple(enumerate(values))


def verify(plan: dict[str, Any]) -> dict[str, Any]:
    issues: list[dict[str, str]] = []

    def add(code: str, path: str, message: str) -> None:
        issues.append({"code": code, "path": path, "message": message})

    if plan.get("execution_status") != "NOT_RUN":
        add("CARD-001", "/execution_status", "Mapping execution must remain NOT_RUN.")
    if plan.get("target_generation_authorized") is not False:
        add("CARD-002", "/target_generation_authorized", "Target generation must remain unauthorized.")

    rows = plan.get("mappings", [])
    by_id = {row.get("mapping_id"): row for row in rows if isinstance(row, dict)}
    if len(by_id) != len(rows):
        add("CARD-003", "/mappings", "Mapping IDs must be unique and rows must be objects.")

    for mapping_id, expected in EXPECTED.items():
        row = by_id.get(mapping_id)
        if row is None:
            add("CARD-004", f"/mappings/{mapping_id}", "Required cardinality-contract row is missing.")
            continue
        role, family, pointer, target_family, cardinality, rule = expected
        actual = (row.get("mapping_role"), row.get("source_record_family"),
                  row.get("source_pointer_template"), row.get("candidate_target_record_family"),
                  row.get("cardinality"), row.get("cardinality_rule"))
        if actual != expected:
            add("CARD-005", f"/mappings/{mapping_id}", f"Expected {expected!r}; found {actual!r}.")
        if row.get("mapping_executed") is not False:
            add("CARD-006", f"/mappings/{mapping_id}/mapping_executed", "Mapping must remain unexecuted.")

    for expansion_id, member_id in (("LMAP-012", "LMAP-013"), ("LMAP-024", "LMAP-025")):
        expansion, member = by_id.get(expansion_id), by_id.get(member_id)
        if expansion and member:
            if expansion.get("candidate_target_record_family") != member.get("candidate_target_record_family"):
                add("CARD-007", f"/mappings/{member_id}", "Member field capture must target the collection's expanded record family.")
            if member.get("mapping_role") != "expanded_record_field_capture":
                add("CARD-008", f"/mappings/{member_id}/mapping_role", "Member mapping must describe fields on the expanded record, not emit another record.")

    for grouping_id, parent_id in (("LMAP-022", "LMAP-021"), ("LMAP-042", "LMAP-041")):
        grouping, parent = by_id.get(grouping_id), by_id.get(parent_id)
        if grouping and parent:
            if grouping.get("candidate_target_field_path") != parent.get("candidate_target_field_path"):
                add("CARD-009", f"/mappings/{grouping_id}", "Nested item grouping must reconcile to the parent array capture destination.")
            if grouping.get("mapping_role") != "parent_array_grouping_assertion":
                add("CARD-010", f"/mappings/{grouping_id}/mapping_role", "Nested items must be an ordinal-preservation assertion, not an independent output.")

    role_counts: dict[str, int] = {}
    for row in rows:
        if isinstance(row, dict):
            role = row.get("mapping_role")
            role_counts[role] = role_counts.get(role, 0) + 1

    return {
        "runner": "p1-v2-proposed-mapping-cardinality-contract",
        "runner_version": "0.1.0-proposed",
        "state": "PASS" if not issues else "FAIL",
        "mapping_count": len(rows) if isinstance(rows, list) else 0,
        "role_counts": role_counts,
        "issue_count": len(issues),
        "issues": issues,
        "mapping_approval_status": "NOT_APPROVED",
        "mapping_execution": "NOT_RUN",
        "target_generation_authorized": False,
        "read_only": True,
        "production_data_mutated": False,
    }


def run(plan_path: Path = DEFAULT_PLAN) -> tuple[dict[str, Any], int]:
    plan = json.loads(plan_path.read_text(encoding="utf-8"))
    result = verify(plan)
    result["plan_path"] = str(plan_path)
    return result, 0 if result["state"] == "PASS" else 1


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plan", type=Path, default=DEFAULT_PLAN)
    args = parser.parse_args()
    result, code = run(args.plan)
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return code


if __name__ == "__main__":
    raise SystemExit(main())
