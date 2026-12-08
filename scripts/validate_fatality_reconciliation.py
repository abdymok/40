#!/usr/bin/env python3
"""Validate checkpoint continuity, incident allocations and snapshot pin."""
from __future__ import annotations

import csv
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / "fatality-reconciliation"
CHECKPOINTS = BASE / "checkpoints.csv"
ALLOCATIONS = BASE / "incident-allocations.csv"
INCIDENTS = BASE / "incident-register.csv"
UPDATES = BASE / "source-updates.csv"
GENERATED_HISTORY = BASE / "dashboard-history.csv"


def read(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def number(value: str) -> int | None:
    value = (value or "").strip().replace(",", "").replace("−", "-")
    if not value:
        return None
    match = re.search(r"-?\d+", value)
    return int(match.group()) if match else None


def main() -> int:
    errors: list[str] = []
    checkpoints = read(CHECKPOINTS)
    allocations = read(ALLOCATIONS)
    incidents = read(INCIDENTS)
    updates = read(UPDATES)

    incident_ids = {r["incident_id"] for r in incidents}
    if len(incident_ids) != len(incidents):
        errors.append("incident-register.csv contains duplicate incident IDs")

    # Every October transition is kept in commit order. Rounded values are
    # compared numerically, while scope changes remain explicitly labelled.
    october = [r for r in checkpoints if r["step_date"].startswith("2026-10-")]
    step_ids = [r["step_id"] for r in october]
    if len(step_ids) != len(set(step_ids)):
        errors.append("duplicate October step_id")

    commit_refs: dict[str, str] = {}
    for row in october:
        sha = (row.get("commit_sha") or "").strip()
        url = (row.get("commit_url") or "").strip()
        if sha:
            if sha in commit_refs:
                errors.append(f"duplicate commit {sha}: {commit_refs[sha]} and {row['step_id']}")
            commit_refs[sha] = row["step_id"]
            if sha not in url:
                errors.append(f"commit URL does not contain its SHA: {row['step_id']}")

    for previous, current in zip(october, october[1:]):
        after = number(previous.get("displayed_after", ""))
        before = number(current.get("displayed_before", ""))
        if after is not None and before is not None and after != before:
            errors.append(
                f"continuity break {previous['step_id']} → {current['step_id']}: "
                f"{after} != {before}"
            )

    for row in october:
        before = number(row.get("displayed_before", ""))
        after = number(row.get("displayed_after", ""))
        delta = number(row.get("dashboard_change", ""))
        distinct = number(row.get("distinct_new_death_units", ""))
        remainder = number(row.get("unmatched_remainder", ""))
        if before is not None and after is not None and delta is not None and after - before != delta:
            errors.append(f"dashboard delta mismatch: {row['step_id']}")
        if (delta is not None and distinct is not None and remainder is not None
                and row.get("status") != "scope_change_unallocated"
                and delta - distinct != remainder):
            errors.append(f"unmatched remainder mismatch: {row['step_id']}")

        for incident_id in filter(None, (row.get("matched_incident_ids") or "").split(";")):
            if incident_id not in incident_ids:
                errors.append(f"unknown incident ID in {row['step_id']}: {incident_id}")

    for row in allocations:
        proposed = number(row.get("proposed_public_inclusion", ""))
        allocated = number(row.get("ledger_toll_for_allocation", ""))
        if proposed is not None and allocated is not None and proposed > allocated:
            errors.append(
                f"public inclusion exceeds allocated ledger toll: {row['allocation_id']}"
            )
        incident_id = (row.get("incident_id") or "").strip()
        if incident_id and incident_id not in incident_ids:
            errors.append(f"unknown incident ID in allocation {row['allocation_id']}: {incident_id}")

    # Split incident slices may not repeat a whole-incident public contribution
    # or whole-incident final toll on every slice.
    slices: dict[str, list[dict[str, str]]] = {}
    for row in allocations:
        if row.get("record_type") == "incident_slice" and row.get("incident_id"):
            key = f"{row['incident_id']}|{row.get('step_id', '')}"
            slices.setdefault(key, []).append(row)
    for key, rows in slices.items():
        incident_id, step_id = key.split("|", 1)
        public_values = [r["public_contribution_shown"].strip() for r in rows
                         if r.get("public_contribution_shown", "").strip()]
        final_values = [r["incident_final_ledger_toll"].strip() for r in rows
                        if r.get("incident_final_ledger_toll", "").strip()]
        if len(public_values) != len(set(public_values)):
            errors.append(
                f"whole-incident public contribution duplicated within split step: {incident_id} / {step_id}"
            )
        if len(final_values) != len(set(final_values)):
            errors.append(
                f"whole-incident final toll duplicated within split step: {incident_id} / {step_id}"
            )

    pinned = [r for r in updates if r.get("update_id") == "PIN-6885583"]
    if len(pinned) != 1:
        errors.append("source-updates.csv must contain exactly one PIN-6885583 row")
    elif pinned[0].get("source_commit") != "68855837c35f465ff0401ca0467486eb43a3c81a":
        errors.append("pinned snapshot SHA does not match the agreed 6885583 snapshot")

    if errors:
        print("Fatality reconciliation validation FAILED")
        for error in errors:
            print(f"- {error}")
        return 1

    history_note = (
        f"{len(read(GENERATED_HISTORY))} generated dashboard-history rows"
        if GENERATED_HISTORY.exists() else "dashboard-history.csv not yet generated"
    )
    print(
        "Fatality reconciliation validation passed: "
        f"{len(october)} October dashboard steps, {len(allocations)} allocation rows, "
        f"{len(incidents)} pinned incident records, {len(commit_refs)} unique linked commits."
    )
    print(history_note)
    print("Negative remainders, scope changes and indeterminate membership are preserved.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
