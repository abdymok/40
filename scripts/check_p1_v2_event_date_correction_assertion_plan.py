#!/usr/bin/env python3
"""Audit the nine pinned event-date corrections and build a non-executable assertion plan."""
from __future__ import annotations

import argparse
import csv
import json
import sys
from pathlib import Path
from typing import Any

DEFAULT_CSV = Path("fatality-ledger/p1-audit/EVENT-DATE-CORRECTION-CROSSWALK-2026-12-21.csv")

EXPECTED = {
    "UA-DON-KRAMATORSK-2026-10-26-ATTACK": ("2026-10-26", "2026-10-25"),
    "UA-DON-KRAMATORSK-2026-10-27-ATTACK": ("2026-10-27", "2026-10-26"),
    "UA-DON-SUKHANIVKA-2026-10-27-ATTACK": ("2026-10-27", "2026-10-26"),
    "UA-DON-NOVODONETSKE-2026-10-28-ATTACK": ("2026-10-28", "2026-10-27"),
    "UA-DON-SHABELKIVKA-2026-11-16-ATTACK": ("2026-11-16", "2026-11-17"),
    "UA-DON-YASNOHIRKA-2026-11-16-ATTACK": ("2026-11-16", "2026-11-17"),
    "UA-DNE-DNIPRO-2026-12-02-OFFICE-STRIKE": ("2026-12-02", "2026-12-01"),
    "UA-DNE-NIKOPOL-DISTRICT-2026-12-02-DRONE-ATTACKS": ("2026-12-02", "2026-12-01"),
    "UA-DNP-KAMIANSKE-2026-12-16-RAILWAY-INFRASTRUCTURE-STRIKE": ("2026-12-16", "2026-12-15"),
}


def build_plan(rows: list[dict[str, str]]) -> dict[str, Any]:
    chains = []
    for row in rows:
        source_ids = [x for x in row["source_ids"].split(";") if x]
        chains.append({
            "legacy_incident_id": row["incident_id"],
            "legacy_revision_id": row["revision_id"],
            "initial_event_time": {
                "role": "initial_assertion",
                "value_kind": "date",
                "date_value": row["old_event_date"],
                "active": False,
                "supersedes_role": None,
            },
            "corrected_event_time": {
                "role": "corrected_assertion",
                "value_kind": "date",
                "date_value": row["corrected_event_date"],
                "active": True,
                "supersedes_role": "initial_assertion",
            },
            "evidence_source_ids_pending_v2_resolution": source_ids,
            "count_effect": row["count_effect"],
            "public_minimum_effect": row["public_minimum_effect"],
            "target_incident_entity_id": None,
            "initial_timing_assertion_id": None,
            "corrected_timing_assertion_id": None,
        })
    return {
        "plan_id": "P1-V2-NINE-EVENT-DATE-CORRECTION-TIMING-ASSERTION-PLAN",
        "plan_version": "0.1.0-proposed",
        "state": "PROPOSAL_ONLY_NOT_EXECUTABLE",
        "source_crosswalk": str(DEFAULT_CSV),
        "correction_count": len(chains),
        "proposed_timing_assertion_count": 2 * len(chains),
        "active_event_time_assertion_count_after_correction": len(chains),
        "supersession_policy": "one original event_time date assertion followed by one corrected event_time date assertion that supersedes it",
        "p_and_count_effect": "NO_CHANGE",
        "target_ids_allocated": False,
        "target_records_generated": False,
        "migration_executed": False,
        "chains": chains,
    }


def evaluate(csv_path: Path = DEFAULT_CSV) -> dict[str, Any]:
    with csv_path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.DictReader(handle))
    issues: list[str] = []
    by_incident = {row.get("incident_id"): row for row in rows}
    if len(rows) != 9 or len(by_incident) != 9:
        issues.append(f"expected exactly nine unique corrections; found {len(rows)} rows and {len(by_incident)} unique incidents")
    if set(by_incident) != set(EXPECTED):
        issues.append("incident identity set does not match the nine audited corrections")
    for incident_id, (old_date, new_date) in EXPECTED.items():
        row = by_incident.get(incident_id)
        if row is None:
            continue
        if (row.get("old_event_date"), row.get("corrected_event_date")) != (old_date, new_date):
            issues.append(f"{incident_id}: old/corrected event dates differ from the audited pair")
        if old_date == new_date:
            issues.append(f"{incident_id}: correction must change the event date")
        if row.get("count_effect") != "No count change; date correction only.":
            issues.append(f"{incident_id}: count effect must remain date-only/no-count-change")
        if not any(marker in (row.get("public_minimum_effect") or "") for marker in ("No P change", "remains effective", "public-minimum effective date remains")):
            issues.append(f"{incident_id}: public-minimum treatment is missing or ambiguous")
        if row.get("review_status") != "SOURCE REVIEWED; NO COUNT OR P REWRITE":
            issues.append(f"{incident_id}: source-review/no-rewrite status changed")
        if not row.get("revision_id") or not row.get("source_ids"):
            issues.append(f"{incident_id}: revision identity and evidence source IDs are required")
    plan = build_plan(rows)
    return {
        "runner": "p1-v2-event-date-correction-assertion-plan-audit",
        "runner_version": "0.1.0-proposed",
        "state": "PASS" if not issues else "FAIL",
        "correction_rows": len(rows),
        "unique_incidents": len(by_incident),
        "proposed_timing_assertions": plan["proposed_timing_assertion_count"],
        "active_event_time_assertions": plan["active_event_time_assertion_count_after_correction"],
        "issues": issues,
        "plan": plan,
        "read_only": True,
        "production_data_mutated": False,
        "D_A_P_mutated": False,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--csv", type=Path, default=DEFAULT_CSV)
    args = parser.parse_args()
    result = evaluate(args.csv)
    json.dump(result, sys.stdout, indent=2, sort_keys=True)
    sys.stdout.write("\n")
    return 0 if result["state"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
