#!/usr/bin/env python3
"""Validate semantic invariants of the v1.0.4 operational derived register.

Run from repository root:
    python3 scripts/validate_derived_public_inclusion_v1_0_4.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "fatality-reconciliation" / "derived-public-inclusion-v1.0.4-2026-12-10.json"
ALLOWED_HISTORICAL = {"included", "excluded", "indeterminate"}
ALLOWED_SCOPE = {
    "civilian",
    "non_combatant_security_personnel",
    "non_combatant_emergency_personnel",
    "mixed_non_combatant",
}
COMPONENTS = (
    "included_amount",
    "explicitly_excluded_amount",
    "indeterminate_amount",
    "unreconciled_amount",
)
SUBCOMPONENTS = ("demonstrably_included_amount", "inferred_included_amount")


def fail(message: str) -> None:
    raise ValueError(message)


def integer(value: object) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def main() -> int:
    data = json.loads(DATA.read_text(encoding="utf-8"))
    if data.get("dataset_version") != "1.0.4":
        fail("dataset_version must be 1.0.4")
    incidents = data.get("incidents", [])
    ids = [x.get("incident_id") for x in incidents]
    if len(ids) != 245 or len(ids) != len(set(ids)) or not all(ids):
        fail("expected 245 incidents with present, unique IDs")

    source_ids: list[str] = []
    revision_ids: list[str] = []
    totals = {field: 0 for field in COMPONENTS + SUBCOMPONENTS}
    status_counts = {status: 0 for status in ALLOWED_HISTORICAL}
    kyiv_region_records = 0
    warning_records: set[str] = set()

    for incident in incidents:
        incident_id = incident["incident_id"]
        toll = incident.get("documented_deaths")
        ledger = incident.get("final_ledger_toll", {})
        if not integer(toll) or toll < 0 or ledger.get("value") != toll:
            fail(f"invalid or mismatched final ledger toll: {incident_id}")

        accepted = incident.get("accepted_incident_contribution", {})
        if accepted.get("status") == "accepted":
            if accepted.get("value") != toll or accepted.get("scope_classification") not in ALLOWED_SCOPE:
                fail(f"invalid accepted contribution: {incident_id}")
        elif accepted.get("status") == "indeterminate":
            if accepted.get("value") != 0:
                fail(f"indeterminate accepted contribution must be zero: {incident_id}")
        else:
            fail(f"unknown accepted contribution status: {incident_id}")

        if incident.get("location", {}).get("settlement") == "Kyiv":
            kyiv_region_records += 1
            if incident["location"].get("region") != "Kyiv city":
                fail(f"Kyiv city region label is not canonical: {incident_id}")

        historical = incident.get("historical_dashboard_inclusion", {})
        status = historical.get("status")
        if status not in ALLOWED_HISTORICAL:
            fail(f"invalid historical status: {incident_id}")
        status_counts[status] += 1

        for field in COMPONENTS + SUBCOMPONENTS:
            value = historical.get(field)
            if not integer(value) or value < 0:
                fail(f"{field} must be a non-negative integer, not boolean or null: {incident_id}")
            totals[field] += value

        if sum(historical[field] for field in COMPONENTS) != toll:
            fail(f"historical components do not reconcile to final toll: {incident_id}")
        if sum(historical[field] for field in SUBCOMPONENTS) != historical["included_amount"]:
            fail(f"included subcomponents do not equal included amount: {incident_id}")
        if historical.get("component_accounting_status") != "reconciled":
            fail(f"component accounting status is not reconciled: {incident_id}")

        expected_status = (
            "included" if historical["included_amount"] > 0
            else "indeterminate" if historical["indeterminate_amount"] > 0
            else "excluded"
        )
        if status != expected_status:
            fail(f"historical status contradicts component amounts: {incident_id}")

        for field in (
            "source_assessment_reported_amount",
            "source_assessment_proposed_inclusion",
            "source_assessment_reported_excess",
        ):
            value = historical.get(field)
            if value is not None and (not integer(value) or value < 0):
                fail(f"{field} must be a non-negative integer or null: {incident_id}")

        source_status = historical.get("source_assessment_status", "")
        boundary = historical.get("evidence_boundary_status")
        if "post_" in source_status and "not_rechecked" in source_status:
            if boundary != "later_checkpoints_not_rechecked":
                fail(f"checkpoint-limited exclusion lacks a structured boundary: {incident_id}")
            if not historical.get("evidence_through_checkpoint"):
                fail(f"checkpoint-limited exclusion lacks its checkpoint number: {incident_id}")

        warning = historical.get("shared_step_allocation_warning")
        if warning is not None:
            warning_records.add(incident_id)
            if warning.get("warning_id") != "SHARED-STEP-107-116-SLOVIANSK-KOROTYCH":
                fail(f"unknown shared-step warning: {incident_id}")
            if (warning.get("checkpoint_step_id") != "STEP-107-116"
                or warning.get("dashboard_increment") != 9
                or warning.get("combined_named_deaths") != 11
                or warning.get("unresolved_difference") != 2
                or warning.get("status") != "inferred_allocation_difference_unresolved"):
                fail(f"shared-step allocation warning is incomplete or inconsistent: {incident_id}")
            if historical.get("inferred_included_amount") != incident.get("documented_deaths"):
                fail(f"shared-step records must remain wholly inferred: {incident_id}")

        if incident_id == "UA-KHA-KHARKIV-SALTIVSKY-2026-11-11-DRONE-STRIKE":
            if historical.get("evidence_through_checkpoint") != "421" or historical.get("evidence_boundary_status") != "later_checkpoints_not_rechecked":
                fail("Saltivsky evidence boundary must be checkpoint 421 with later checkpoints not rechecked")

        if "displayed_contribution" in historical or "indeterminate_remainder" in historical:
            fail(f"deprecated ambiguous historical fields remain: {incident_id}")

        for source in incident.get("sources", []):
            source_ids.append(source.get("source_id"))
            parsed = urlparse(source.get("url", ""))
            if not source.get("source_id") or parsed.scheme not in {"http", "https"} or not parsed.netloc:
                fail(f"invalid source record: {incident_id}")
        for revision in incident.get("revision_history", []):
            revision_ids.append(revision.get("revision_id"))
            if not revision.get("revision_id"):
                fail(f"missing revision ID: {incident_id}")

    if len(source_ids) != 760 or len(source_ids) != len(set(source_ids)):
        fail("expected 760 globally unique source IDs")
    if len(revision_ids) != 322 or len(revision_ids) != len(set(revision_ids)):
        fail("expected 322 globally unique revision IDs")

    continuation_ids = {
        "UA-VIN-VINNYTSIA-2026-12-08-CIVILIAN-INFRASTRUCTURE-ATTACK",
        "UA-ZAP-ZAPORIZHIA-2026-12-08-REGIONAL-STRIKES-FATALITY",
        "UA-ZAP-KANIVSKE-2026-12-09-CIVILIAN-CAR-STRIKE",
    }
    by_id = {x["incident_id"]: x for x in incidents}
    if not continuation_ids.issubset(by_id):
        fail("one or more v1.0.4 continuation additions are missing")
    for incident_id in continuation_ids:
        incident = by_id[incident_id]
        historical = incident["historical_dashboard_inclusion"]
        if (historical.get("status") != "included"
            or historical.get("demonstrably_included_amount") != incident["documented_deaths"]
            or historical.get("indeterminate_amount") != 0):
            fail(f"continuation addition lacks demonstrable public-minimum inclusion: {incident_id}")
    cher = by_id.get("UA-CHN-CHERNIHIV-2026-12-09-SHOPPING-CENTRE-STRIKE")
    if (cher is None
        or cher.get("documented_deaths") != 1
        or cher.get("accepted_incident_contribution", {}).get("value") != 1
        or cher.get("historical_dashboard_inclusion", {}).get("status") != "indeterminate"
        or cher.get("historical_dashboard_inclusion", {}).get("indeterminate_amount") != 1):
        fail("late Chernihiv fatality must be accepted while historical dashboard membership remains indeterminate")
    continuation = data.get("continuation_snapshot", {})
    if (continuation.get("commit_sha") != "7c203c560df306703fe02cc238073c09915a0149"
        or continuation.get("incident_count") != 244
        or continuation.get("documented_deaths") != 572
        or continuation.get("public_minimum") != "at least 523"):
        fail("v1.0.4 continuation snapshot metadata does not match the reconciled source")

    if sum(x["final_ledger_toll"]["value"] for x in incidents) != 573:
        fail("final ledger tolls must sum to 573")
    if sum(x["accepted_incident_contribution"]["value"] for x in incidents) != 573:
        fail("accepted incident contribution must sum to 573")
    if sum(totals[field] for field in COMPONENTS) != 573:
        fail("historical inclusion components must sum to 573")
    if totals["demonstrably_included_amount"] + totals["inferred_included_amount"] != totals["included_amount"]:
        fail("demonstrable and inferred included amounts do not reconcile")

    expected_warning_records = {
        "UA-DON-SLOVIANSK-2026-10-17-RESIDENTIAL-AIRSTRIKES",
        "UA-KHA-KOROTYCH-2026-10-21-MASS-DRONE-STRIKE",
    }
    if warning_records != expected_warning_records:
        fail("shared-step warning must appear on exactly the Sloviansk and Korotych records")
    if kyiv_region_records == 0:
        fail("expected Kyiv city records for region-label validation")

    summary = data.get("summary", {})
    expected_components = {
        "included": totals["included_amount"],
        "demonstrably_included": totals["demonstrably_included_amount"],
        "inferred_included": totals["inferred_included_amount"],
        "explicitly_excluded": totals["explicitly_excluded_amount"],
        "indeterminate": totals["indeterminate_amount"],
        "unreconciled": totals["unreconciled_amount"],
    }
    if summary.get("historical_inclusion_component_totals") != expected_components:
        fail("summary historical component totals do not match incident records")
    if "historical_inclusion_status_counts" in summary:
        fail("deprecated ambiguous incident-status summary key remains")
    if summary.get("historical_inclusion_status_incident_counts") != status_counts:
        fail("summary historical incident-status counts do not match incident records")
    if summary.get("historical_indeterminate_deaths") != totals["indeterminate_amount"]:
        fail("summary indeterminate total does not match incident records")
    if summary.get("historical_unreconciled_deaths") != totals["unreconciled_amount"]:
        fail("summary unreconciled total does not match incident records")

    if (summary.get("operational_incidents") != 245
        or summary.get("operational_final_ledger_deaths") != 573
        or summary.get("operational_accepted_incident_contribution") != 573
        or summary.get("operational_source_records") != 760
        or summary.get("operational_revision_records") != 322):
        fail("v1.0.4 operational working-register totals do not match")

    licence = data.get("licence", {})
    if licence.get("short_name") != "CC BY 4.0" or licence.get("url") != "https://creativecommons.org/licenses/by/4.0/":
        fail("licence metadata missing or incorrect")
    if "Stefaniia Byrne" not in data.get("attribution", ""):
        fail("attribution missing")
    if data.get("measures_status") != "legacy_under_review_not_operational":
        fail("legacy aggregate measures must remain explicitly non-operational")

    print("v1.0.4 semantic validation passed.")
    print(f"Incidents: {len(incidents)} | ledger deaths: {sum(x['final_ledger_toll']['value'] for x in incidents)} | accepted contribution: {sum(x['accepted_incident_contribution']['value'] for x in incidents)}")
    print(
        "Historical components: "
        f"included={totals['included_amount']} "
        f"(demonstrable={totals['demonstrably_included_amount']}, inferred={totals['inferred_included_amount']}), "
        f"excluded={totals['explicitly_excluded_amount']}, "
        f"indeterminate={totals['indeterminate_amount']}, "
        f"unreconciled={totals['unreconciled_amount']}"
    )
    print(f"Sources: {len(source_ids)} | revisions: {len(revision_ids)}")
    print("Legacy bridge figures remain non-operational.")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
        print(f"VALIDATION FAILED: {exc}", file=sys.stderr)
        raise SystemExit(1)
