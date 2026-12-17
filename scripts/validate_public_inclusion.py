#!/usr/bin/env python3
"""Validate a per-death public-inclusion register against incidents.json.

This validator deliberately separates ledger arithmetic from public inclusion.
It never infers inclusion from ledger_effective_at or record-level classifications.
"""
import argparse
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

PUBLIC = {"unassessed", "included", "excluded", "deferred"}
SCOPE = {"unassessed", "in_scope", "out_of_scope", "unresolved"}
DEATH_SUPPORT = {"pending", "confirmed", "insufficient"}
INFERRED = {"unassessed", "directly_reported", "aggregate_residual", "mixed"}
AGGREGATE = {"pending", "not_applicable", "resolved_distinct_person"}
IDENTITY = {"unassessed", "unique_or_distinct", "possible_duplicate", "duplicate_of_other_unit"}
LINEAGE = {"revision_derived_pending_source_review", "manual_reconciliation_required", "manual_lineage_reconciled"}
LEGACY_SIGNAL = {"dated_revision_candidate", "dated_revision_candidate_manual_count_history", "dated_public_snapshot_candidate", "manually_reconciled_public_inclusion", "reconciled_public_inclusion", "null_effective_exclusion_signal", "null_effective_indeterminate_signal", "null_effective_unclassified_signal", "manual_lineage_review"}
REQUIRED = {
    "fatality_unit_id", "incident_id", "unit_ordinal", "ledger_revision_id",
    "ledger_revision_source_ids", "lineage_status", "scope_status",
    "death_support_review", "inferred_death_status", "aggregate_review",
    "identity_linkage_status", "public_status", "public_inclusion_date",
    "public_decision_basis", "public_decision_source_ids",
    "public_exclusion_reason", "reviewer", "reviewed_at", "notes",
    "legacy_membership_signal", "candidate_effective_date",
    "candidate_signal_revision_id", "candidate_signal_source_ids",
}

def split_ids(value):
    return [x for x in (value or "").split(";") if x]

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--ledger", default="fatality-ledger/incidents.json")
    ap.add_argument("--register", default="fatality-ledger/public-inclusion-register.csv")
    ap.add_argument("--bridge", default="fatality-ledger/PUBLIC-MINIMUM-BRIDGE.csv")
    ap.add_argument("--require-complete", action="store_true",
                    help="fail unless every unit has an explicit included/excluded decision")
    args = ap.parse_args()
    ledger = json.loads(Path(args.ledger).read_text(encoding="utf-8"))
    with Path(args.bridge).open(encoding="utf-8", newline="") as f:
        bridge_reader = csv.DictReader(f)
        bridge_rows = list(bridge_reader)
        bridge_fields = set(bridge_reader.fieldnames or [])
    bridge_required = {"component_id", "bridge_stage", "component",
                       "ledger_minus_public_effect", "alternative_effect_if_unresolved",
                       "disposition", "notes"}
    if bridge_required - bridge_fields:
        raise SystemExit("ERROR: bridge CSV missing columns: " + ", ".join(sorted(bridge_required - bridge_fields)))
    with Path(args.register).open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        missing = REQUIRED - set(reader.fieldnames or [])
        if missing:
            raise SystemExit("ERROR: missing register columns: " + ", ".join(sorted(missing)))
        rows = list(reader)

    errors = []
    bridge_ids = [r["component_id"] for r in bridge_rows]
    if len(bridge_ids) != len(set(bridge_ids)):
        errors.append("bridge CSV contains duplicate component_id values")
    try:
        for row in bridge_rows:
            int(row["ledger_minus_public_effect"])
            int(row["alternative_effect_if_unresolved"])
        stage328 = sum(int(r["ledger_minus_public_effect"]) for r in bridge_rows
                       if r["bridge_stage"] == "Stage 328" and r["component_id"] != "HIST-11")
        pre_snapshot = sum(int(r["ledger_minus_public_effect"]) for r in bridge_rows
                           if r["bridge_stage"] == "Stage 366 to Stage 370")
        post_snapshot = sum(int(r["ledger_minus_public_effect"]) for r in bridge_rows
                            if r["component_id"].startswith("MOVE-") and r["bridge_stage"] != "Stage 366 to Stage 370")
        baseline = next((r for r in bridge_rows if r["component_id"] == "BASE-01"), None)
        if stage328 != 49:
            errors.append(f"Stage 328 conditional bridge expected 49, got {stage328}")
        if not baseline or int(baseline["ledger_minus_public_effect"]) != 0:
            errors.append("Stage 366 baseline row missing or malformed")
        if pre_snapshot != -9:
            errors.append(f"Stage 366-to-615/574 movement expected -9, got {pre_snapshot}")
        if post_snapshot != 9:
            errors.append(f"Stage 370-to-current gap movement expected +9, got {post_snapshot}")
        if pre_snapshot + post_snapshot != 0:
            errors.append(f"Stage 366-to-current movement should net to 0, got {pre_snapshot + post_snapshot}")
        caveat = next((r for r in bridge_rows if r["component_id"] == "HIST-11"), None)
        if not caveat or int(caveat["alternative_effect_if_unresolved"]) != 1:
            errors.append("Bilenke indeterminate caveat missing or malformed")
    except (TypeError, ValueError, KeyError) as exc:
        errors.append(f"bridge CSV has invalid numeric data: {exc}")
    records = {r["incident_id"]: r for r in ledger}
    source_ids = {s["source_id"] for r in ledger for s in r.get("sources", [])}
    revisions = {
        r["incident_id"]: {v["revision_id"] for v in r.get("revision_history", [])}
        for r in ledger
    }
    expected = sum(r["documented_deaths"] for r in ledger)
    ids = set()
    per_incident = defaultdict(list)
    counts = Counter()

    for line, row in enumerate(rows, start=2):
        key = row["fatality_unit_id"]
        if not key or key in ids:
            errors.append(f"line {line}: blank or duplicate fatality_unit_id {key!r}")
        ids.add(key)
        incident = row["incident_id"]
        if incident not in records:
            errors.append(f"line {line}: unknown incident_id {incident}")
            continue
        try:
            ordinal = int(row["unit_ordinal"])
            if ordinal < 1:
                raise ValueError()
        except ValueError:
            errors.append(f"line {line}: invalid unit_ordinal")
            continue
        per_incident[incident].append(ordinal)
        if key != f"{incident}::{ordinal:03d}":
            errors.append(f"line {line}: fatality_unit_id does not match incident and ordinal")
        if row["ledger_revision_id"] not in revisions[incident]:
            errors.append(f"line {line}: unknown ledger_revision_id for {incident}")
        for sid in split_ids(row["ledger_revision_source_ids"]):
            if sid not in source_ids:
                errors.append(f"line {line}: unknown ledger revision source_id {sid}")
        for sid in split_ids(row["public_decision_source_ids"]):
            if sid not in source_ids:
                errors.append(f"line {line}: unknown public decision source_id {sid}")
        for sid in split_ids(row["candidate_signal_source_ids"]):
            if sid not in source_ids:
                errors.append(f"line {line}: unknown candidate signal source_id {sid}")
        if row["candidate_signal_revision_id"] and row["candidate_signal_revision_id"] not in revisions[incident]:
            errors.append(f"line {line}: unknown candidate signal revision_id for {incident}")
        if row["legacy_membership_signal"] not in LEGACY_SIGNAL:
            errors.append(f"line {line}: invalid legacy_membership_signal={row['legacy_membership_signal']!r}")
        if row["candidate_effective_date"] and not __import__("re").fullmatch(r"\d{4}-\d{2}-\d{2}", row["candidate_effective_date"]):
            errors.append(f"line {line}: invalid candidate_effective_date")
        if row["lineage_status"] not in LINEAGE:
            errors.append(f"line {line}: invalid lineage_status={row['lineage_status']!r}")
        for field, allowed in (
            ("public_status", PUBLIC), ("scope_status", SCOPE),
            ("death_support_review", DEATH_SUPPORT),
            ("inferred_death_status", INFERRED),
            ("aggregate_review", AGGREGATE),
            ("identity_linkage_status", IDENTITY),
        ):
            if row[field] not in allowed:
                errors.append(f"line {line}: invalid {field}={row[field]!r}")
        status = row["public_status"]
        counts[status] += 1
        if status == "included":
            if row["scope_status"] != "in_scope":
                errors.append(f"line {line}: included unit is not confirmed in-scope")
            if row["death_support_review"] != "confirmed":
                errors.append(f"line {line}: included unit lacks confirmed death support")
            if row["identity_linkage_status"] != "unique_or_distinct":
                errors.append(f"line {line}: included unit lacks distinct-person clearance")
            if row["inferred_death_status"] == "unassessed":
                errors.append(f"line {line}: included unit has unassessed death basis")
            if row["inferred_death_status"] == "aggregate_residual" and row["aggregate_review"] != "resolved_distinct_person":
                errors.append(f"line {line}: aggregate residual lacks distinct-person resolution")
            if not row["public_inclusion_date"] or not row["public_decision_basis"] or not split_ids(row["public_decision_source_ids"]):
                errors.append(f"line {line}: included unit lacks date, basis, or decision source")
            if not row["reviewer"] or not row["reviewed_at"]:
                errors.append(f"line {line}: included unit lacks reviewer provenance")
            if row["lineage_status"] == "manual_reconciliation_required":
                errors.append(f"line {line}: included unit has unresolved count lineage")
            if row["legacy_membership_signal"] in {"manual_lineage_review", "dated_revision_candidate_manual_count_history"} and row["lineage_status"] != "manual_lineage_reconciled":
                errors.append(f"line {line}: included unit has unresolved legacy count-history signal")
        elif status == "excluded":
            if not row["public_exclusion_reason"]:
                errors.append(f"line {line}: excluded unit lacks public_exclusion_reason")
            if not split_ids(row["public_decision_source_ids"]):
                errors.append(f"line {line}: excluded unit lacks decision source")
        elif status == "deferred":
            if not row["notes"]:
                errors.append(f"line {line}: deferred unit requires a note")
            if not split_ids(row["public_decision_source_ids"]):
                errors.append(f"line {line}: deferred unit lacks decision source")

    for incident, record in records.items():
        actual = sorted(per_incident.get(incident, []))
        wanted = list(range(1, record["documented_deaths"] + 1))
        if actual != wanted:
            errors.append(f"{incident}: expected ordinals 1..{len(wanted)}, got {actual[:8]} (count {len(actual)})")
    extra_incidents = set(per_incident) - set(records)
    if extra_incidents:
        errors.append("register contains unknown incidents: " + ", ".join(sorted(extra_incidents)))

    included = counts["included"]
    pending = counts["unassessed"] + counts["deferred"]
    unresolved_bridge_dispositions = {
        "closed_indeterminate", "public_only_ledger_gap",
        "public_subtotal_overstatement", "period_widening", "scope_unresolved",
        "scope_reclassification_unallocated",
    }
    unresolved_bridge_components = [
        r["component_id"] for r in bridge_rows
        if r["disposition"] in unresolved_bridge_dispositions
    ]
    deferred_units = [r["fatality_unit_id"] for r in rows if r["public_status"] == "deferred"]
    unassessed_units = [r["fatality_unit_id"] for r in rows if r["public_status"] == "unassessed"]
    reproducibility_blockers = (
        [f"deferred:{unit}" for unit in deferred_units]
        + [f"unassessed:{unit}" for unit in unassessed_units]
        + [f"bridge:{component}" for component in unresolved_bridge_components]
    )
    public_minimum_reproducible = not reproducibility_blockers
    dated_candidate_units = sum(1 for row in rows if row["legacy_membership_signal"] in {
        "dated_revision_candidate", "dated_revision_candidate_manual_count_history"})
    dated_snapshot_units = sum(1 for row in rows if row["legacy_membership_signal"] == "dated_public_snapshot_candidate")
    unresolved_candidate_units = sum(
        1 for row in rows
        if row["legacy_membership_signal"] in {"dated_revision_candidate", "dated_revision_candidate_manual_count_history"}
        and records[row["incident_id"]].get("scope_classification") == "unresolved"
    )
    candidate_crosscheck = dated_candidate_units + dated_snapshot_units - unresolved_candidate_units
    result = {
        "ledger_incident_records": len(ledger),
        "ledger_documented_deaths": expected,
        "register_units": len(rows),
        "public_included_units": included,
        "explicitly_excluded_units": counts["excluded"],
        "unassessed_or_deferred_units": pending,
        "per_death_inclusion_count": included,
        "public_minimum_reproducible": public_minimum_reproducible,
        "public_minimum_reproducibility_blockers": reproducibility_blockers,
        "dated_revision_candidate_units": dated_candidate_units,
        "dated_public_snapshot_candidate_units": dated_snapshot_units,
        "scope_unresolved_candidate_units": unresolved_candidate_units,
        "candidate_reconciliation_crosscheck_not_adjudicated": candidate_crosscheck,
        "bridge_components": len(bridge_rows),
        "stage328_conditional_bridge": sum(int(r["ledger_minus_public_effect"]) for r in bridge_rows
                                             if r["bridge_stage"] == "Stage 328" and r["component_id"] != "HIST-11"),
        "stage370_to_current_gap_movement": sum(int(r["ledger_minus_public_effect"]) for r in bridge_rows
                                                 if r["component_id"].startswith("MOVE-")),
        "errors": len(errors),
    }
    if args.require_complete and pending:
        errors.append(f"{pending} units remain unassessed or deferred")
        result["errors"] = len(errors)
    print(json.dumps(result, indent=2))
    for error in errors:
        print("ERROR:", error, file=sys.stderr)
    return 1 if errors else 0

if __name__ == "__main__":
    raise SystemExit(main())
