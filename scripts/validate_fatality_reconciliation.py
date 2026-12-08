#!/usr/bin/env python3
"""Validate checkpoint continuity, incident allocations and snapshot pin."""
from __future__ import annotations

import csv
import json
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
EFFECTIVE_HISTORY = BASE / "public-effective-date-history.csv"
LEDGER_JSON = ROOT / "fatality-ledger/incidents.json"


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
    # The consolidated checkpoint register is commit-ordered across October,
    # November, December and the separately labelled post-snapshot update.
    all_step_ids = [r["step_id"] for r in checkpoints]
    if len(all_step_ids) != len(set(all_step_ids)):
        errors.append("checkpoints.csv contains duplicate step_id values")
    all_commit_shas = [r.get("commit_sha", "").strip() for r in checkpoints if r.get("commit_sha", "").strip()]
    if len(all_commit_shas) != len(set(all_commit_shas)):
        errors.append("checkpoints.csv contains duplicate commit SHAs")
    if len(all_commit_shas) != len(checkpoints):
        errors.append("a checkpoint row is missing its commit SHA")
    timestamps = [r.get("commit_timestamp", "").strip() for r in checkpoints]
    if any(not value for value in timestamps):
        errors.append("a checkpoint row is missing commit_timestamp")
    elif timestamps != sorted(timestamps):
        errors.append("checkpoints.csv is not sorted by commit_timestamp")

    for previous, current in zip(checkpoints, checkpoints[1:]):
        after = number(previous.get("displayed_after", ""))
        before = number(current.get("displayed_before", ""))
        if after is not None and before is not None and after != before:
            errors.append(
                f"full-history continuity break {previous['step_id']} → {current['step_id']}: "
                f"{after} != {before}"
            )

    checkpoint_by_sha = {r.get("commit_sha", "").strip(): r for r in checkpoints}
    for generated_path in (GENERATED_HISTORY, BASE / "dashboard-history-nov-dec.csv"):
        generated_rows = read(generated_path)
        for generated in generated_rows:
            sha = generated.get("commit_sha", "").strip()
            checkpoint = checkpoint_by_sha.get(sha)
            if checkpoint is None:
                errors.append(f"generated dashboard change missing from checkpoints.csv: {sha}")
                continue
            if checkpoint.get("displayed_before") != generated.get("public_figure_before"):
                errors.append(f"checkpoint before-value mismatch: {sha}")
            if checkpoint.get("displayed_after") != generated.get("public_figure_after"):
                errors.append(f"checkpoint after-value mismatch: {sha}")
            if number(checkpoint.get("dashboard_change", "")) != number(generated.get("numeric_change", "")):
                errors.append(f"checkpoint delta mismatch: {sha}")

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

    # Verify the daily effective-date roll-up against every non-null ledger
    # revision. A revision is an increment, not a cumulative incident toll:
    # contribution = new_value - old_value.
    ledger = json.loads(LEDGER_JSON.read_text(encoding="utf-8"))
    expected_by_date: dict[str, dict] = {}
    expected_revision_ids: dict[str, set[str]] = {}
    expected_incident_deltas: dict[str, dict[str, int]] = {}
    for incident in ledger:
        incident_id = incident["incident_id"]
        for revision in incident.get("revision_history", []):
            effective_date = revision.get("ledger_effective_at")
            if not effective_date:
                continue
            old = number(str(revision.get("old_value") or "0"))
            new = number(str(revision.get("new_value") or ""))
            if old is None or new is None:
                errors.append(f"non-numeric dated revision: {revision.get('revision_id')}")
                continue
            delta = new - old
            bucket = expected_by_date.setdefault(effective_date, {
                "revision_count": 0, "incident_ids": set(),
                "positive_delta": 0, "negative_delta": 0, "net_delta": 0,
            })
            bucket["revision_count"] += 1
            bucket["incident_ids"].add(incident_id)
            bucket["positive_delta"] += max(delta, 0)
            bucket["negative_delta"] += min(delta, 0)
            bucket["net_delta"] += delta
            expected_revision_ids.setdefault(effective_date, set()).add(revision.get("revision_id", ""))
            expected_incident_deltas.setdefault(effective_date, {})
            expected_incident_deltas[effective_date][incident_id] = (
                expected_incident_deltas[effective_date].get(incident_id, 0) + delta
            )

    effective_rows = read(EFFECTIVE_HISTORY)
    actual_dates = [r["ledger_effective_date"] for r in effective_rows]
    if actual_dates != sorted(expected_by_date) or len(actual_dates) != len(set(actual_dates)):
        errors.append("public-effective-date-history.csv dates do not match pinned ledger dates")
    cumulative = 0
    for row in effective_rows:
        day = row["ledger_effective_date"]
        expected = expected_by_date.get(day)
        if expected is None:
            errors.append(f"unexpected effective-date row: {day}")
            continue
        cumulative += expected["net_delta"]
        checks = {
            "revision_count": expected["revision_count"],
            "incident_count": len(expected["incident_ids"]),
            "positive_delta": expected["positive_delta"],
            "negative_delta": expected["negative_delta"],
            "net_public_contribution": expected["net_delta"],
            "cumulative_dated_contribution": cumulative,
        }
        for field, value in checks.items():
            if number(row.get(field, "")) != value:
                errors.append(f"effective-date roll-up mismatch {day}: {field}")
        actual_revision_ids = set(filter(None, row.get("revision_ids", "").split(";")))
        if actual_revision_ids != expected_revision_ids.get(day, set()):
            errors.append(f"effective-date revision IDs mismatch: {day}")
        expected_deltas = {
            key: value for key, value in expected_incident_deltas.get(day, {}).items() if value
        }
        actual_deltas = {}
        for item in filter(None, row.get("incident_deltas", "").split(";")):
            if ":" not in item:
                errors.append(f"malformed incident delta on {day}: {item}")
                continue
            key, value = item.rsplit(":", 1)
            actual_deltas[key] = number(value)
        if actual_deltas != expected_deltas:
            errors.append(f"effective-date incident deltas mismatch: {day}")

    # Verify every row classified from pinned revision history. The sum of
    # dated increments, not the last cumulative new_value, is the contribution.
    for row in incidents:
        if row.get("verification") != "pinned_ledger_revision_history":
            continue
        incident = next((x for x in ledger if x["incident_id"] == row["incident_id"]), None)
        if incident is None:
            errors.append(f"missing pinned ledger incident: {row['incident_id']}")
            continue
        dated = [x for x in incident.get("revision_history", []) if x.get("ledger_effective_at")]
        contribution = sum(
            number(str(x.get("new_value", ""))) -
            (number(str(x.get("old_value") or "0")) or 0)
            for x in dated
        )
        final_toll = number(row.get("final_ledger_toll", ""))
        if contribution is None or final_toll is None:
            errors.append(f"missing numeric revision contribution: {row['incident_id']}")
            continue
        if number(row.get("public_contribution_shown", "")) != contribution:
            errors.append(f"public contribution does not match dated increments: {row['incident_id']}")
        if number(row.get("proposed_public_inclusion", "")) != min(contribution, final_toll):
            errors.append(f"proposed inclusion does not match dated increments: {row['incident_id']}")
        if number(row.get("ledger_only_remainder", "")) != max(0, final_toll - contribution):
            errors.append(f"ledger-only remainder does not match dated increments: {row['incident_id']}")
        if number(row.get("public_excess", "")) != max(0, contribution - final_toll):
            errors.append(f"public excess does not match dated increments: {row['incident_id']}")
        expected_ids = {x.get("revision_id", "") for x in dated}
        actual_ids = set(filter(None, row.get("public_effective_revision_ids", "").split(";")))
        if actual_ids != expected_ids:
            errors.append(f"public effective revision IDs mismatch: {row['incident_id']}")
        expected_dates = sorted({x["ledger_effective_at"] for x in dated})
        actual_dates = list(filter(None, row.get("public_effective_dates", "").split(";")))
        if actual_dates != expected_dates:
            errors.append(f"public effective dates mismatch: {row['incident_id']}")
        if contribution == final_toll and row.get("public_inclusion_status") != "included_final_toll":
            errors.append(f"full inclusion status mismatch: {row['incident_id']}")
        elif 0 < contribution < final_toll and row.get("public_inclusion_status") != "partially_included_ledger_remainder":
            errors.append(f"partial inclusion status mismatch: {row['incident_id']}")
        elif contribution == 0 and not row.get("public_inclusion_status", "").startswith("established_exclusion"):
            errors.append(f"zero-contribution exclusion status mismatch: {row['incident_id']}")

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
        f"{len(read(GENERATED_HISTORY))} generated October dashboard-history rows; "
        f"{len(read(BASE / 'dashboard-history-nov-dec.csv'))} generated November–December rows"
        if GENERATED_HISTORY.exists() and (BASE / "dashboard-history-nov-dec.csv").exists()
        else "dashboard-history files not yet generated"
    )
    print(
        "Fatality reconciliation validation passed: "
        f"{len(october)} October dashboard steps, {len(checkpoints)} total checkpoint rows, "
        f"{len(allocations)} allocation rows, {len(incidents)} pinned incident records, "
        f"{len(all_commit_shas)} unique linked commits."
    )
    print(history_note)
    print("Negative remainders, scope changes and indeterminate membership are preserved.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
