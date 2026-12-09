#!/usr/bin/env python3
"""Build the v1.0.3 component-based historical inclusion register.

Review-fix branch includes canonical Kyiv labels and explicit shared-step uncertainty.

Run from repository root:
    python3 scripts/build_derived_public_inclusion_v1_0_3.py
"""
from __future__ import annotations

import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "fatality-reconciliation" / "derived-public-inclusion-v1.0.2-2026-12-09.json"
OUTPUT = ROOT / "fatality-reconciliation" / "derived-public-inclusion-v1.0.3-2026-12-09.json"
ACCEPTED_SCOPES = {
    "civilian",
    "non_combatant_security_personnel",
    "non_combatant_emergency_personnel",
    "mixed_non_combatant",
}
INCLUDED_STATUSES = {
    "included",
    "included_final_toll",
    "included_with_public_overstatement",
    "included_with_duplicate_public_count",
    "included_with_historical_preliminary_overstatement",
    "included_step_assignment_inferred",
    "included_match_inferred",
}
INDETERMINATE_STATUSES = {
    "closed_indeterminate",
    "partially_included_indeterminate",
}
FULL_EXCLUSION_STATUSES = {
    "eligible_after_later_scope_adjudication_not_in_contemporaneous_dashboard",
}


def optional_nonnegative_int(value: Any, field: str, incident_id: str) -> int | None:
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, int) or value < 0:
        raise ValueError(f"{field} must be a non-negative integer or null: {incident_id}")
    return value


def historical_components(incident: dict[str, Any]) -> dict[str, Any]:
    incident_id = incident["incident_id"]
    toll = incident["documented_deaths"]
    if isinstance(toll, bool) or not isinstance(toll, int) or toll < 0:
        raise ValueError(f"Invalid documented_deaths: {incident_id}")

    old = incident.get("historical_inclusion_assessment")
    if not isinstance(old, dict):
        raise ValueError(f"Missing historical_inclusion_assessment: {incident_id}")
    status = old.get("status")
    if not isinstance(status, str) or not status:
        raise ValueError(f"Missing historical assessment status: {incident_id}")

    reported = optional_nonnegative_int(
        old.get("public_contribution_shown"), "public_contribution_shown", incident_id
    )
    proposed = optional_nonnegative_int(
        old.get("proposed_public_inclusion"), "proposed_public_inclusion", incident_id
    )
    reported_excess = optional_nonnegative_int(
        old.get("public_excess"), "public_excess", incident_id
    )
    if proposed is not None and proposed > toll:
        raise ValueError(f"Proposed historical inclusion exceeds final toll: {incident_id}")

    included = proposed or 0
    excluded = indeterminate = unreconciled = 0

    if status in INDETERMINATE_STATUSES:
        if status == "closed_indeterminate":
            if proposed is not None:
                raise ValueError(f"Closed indeterminate case must not have a proposed amount: {incident_id}")
            included = 0
            indeterminate = toll
        else:
            if proposed is None:
                raise ValueError(f"Partial indeterminate case needs an included amount: {incident_id}")
            indeterminate = toll - included
    elif status.startswith("established_exclusion") or status in FULL_EXCLUSION_STATUSES:
        included = 0
        excluded = toll
    elif "excluded" in status:
        if proposed is None:
            raise ValueError(f"Partial exclusion needs an included amount: {incident_id}")
        excluded = toll - included
    elif status == "partially_included_ledger_remainder":
        if proposed is None:
            raise ValueError(f"Ledger remainder case needs an included amount: {incident_id}")
        unreconciled = toll - included
    elif status in INCLUDED_STATUSES:
        if proposed is None:
            raise ValueError(f"Included case needs a proposed amount: {incident_id}")
    else:
        raise ValueError(f"Unmapped historical assessment status {status!r}: {incident_id}")

    if included + excluded + indeterminate + unreconciled != toll:
        raise ValueError(f"Historical components do not reconcile to toll: {incident_id}")

    inferred = included if "inferred" in status else 0
    demonstrable = included - inferred
    normalized_status = (
        "included" if included > 0
        else "indeterminate" if indeterminate > 0
        else "excluded"
    )

    through_match = re.search(r"through_(\d+)", status)
    evidence_through = through_match.group(1) if through_match else None
    if re.search(r"post_\d+_not_rechecked", status):
        boundary_status = "later_checkpoints_not_rechecked"
    elif status == "established_exclusion_through_518":
        boundary_status = "checked_through_checkpoint_518"
    elif status in FULL_EXCLUSION_STATUSES:
        boundary_status = "contemporaneous_checkpoint_only"
    else:
        boundary_status = "not_recorded"

    checkpoint_ids = old.get("checkpoint_step_ids", [])
    if not isinstance(checkpoint_ids, list) or not all(isinstance(x, str) for x in checkpoint_ids):
        raise ValueError(f"checkpoint_step_ids must be a list of strings: {incident_id}")

    return {
        "status": normalized_status,
        "source_assessment_reported_amount": reported,
        "source_assessment_proposed_inclusion": proposed,
        "included_amount": included,
        "demonstrably_included_amount": demonstrable,
        "inferred_included_amount": inferred,
        "explicitly_excluded_amount": excluded,
        "indeterminate_amount": indeterminate,
        "unreconciled_amount": unreconciled,
        "source_assessment_reported_excess": reported_excess,
        "component_accounting_status": "reconciled",
        "evidence_through_checkpoint": evidence_through,
        "evidence_boundary_status": boundary_status,
        "evidence_status": old.get("verification", "not_established"),
        "evidence_strength": old.get("evidence_strength", "not_recorded"),
        "checkpoint_step_ids": checkpoint_ids,
        "source_assessment_status": status,
        "notes": old.get("notes", ""),
    }


def main() -> int:
    data = json.loads(SOURCE.read_text(encoding="utf-8"))
    if data.get("dataset_version") != "1.0.2":
        raise ValueError("Builder input must be the frozen v1.0.2 dataset.")

    for incident in data["incidents"]:
        adjudication = incident.get("scope_adjudication", {})
        scope = (
            adjudication.get("derived_scope_classification")
            if adjudication.get("decision_status") == "accepted"
            else incident.get("scope_classification")
        )
        toll = incident["documented_deaths"]
        accepted = scope in ACCEPTED_SCOPES
        incident["final_ledger_toll"] = {
            "value": toll,
            "source": "pinned_fatality_ledger",
            "source_commit": data["source_snapshot"]["commit_sha"],
        }
        incident["accepted_incident_contribution"] = {
            "value": toll if accepted else 0,
            "status": "accepted" if accepted else "indeterminate",
            "scope_classification": scope,
            "basis": (
                "Accepted derived-layer scope adjudication; pinned ledger remains unchanged."
                if adjudication.get("decision_status") == "accepted"
                else "Carried from pinned ledger scope classification."
            ),
            "note": (
                "Current accepted register contribution. This is not a claim about historical dashboard display."
                if accepted
                else "Scope remains unresolved in the pinned ledger and no accepted derived adjudication is recorded."
            ),
        }
        incident["historical_dashboard_inclusion"] = historical_components(incident)

        # Normalize the city label for reliable regional aggregation.
        if incident.get("location", {}).get("settlement") == "Kyiv" and incident["location"].get("region") in {"Kyiv", "Kyiv City", "Kyiv city"}:
            incident["location"]["region"] = "Kyiv city"

        # Saltivsky exclusion is supported through checkpoint 421 only.
        if incident["incident_id"] == "UA-KHA-KHARKIV-SALTIVSKY-2026-11-11-DRONE-STRIKE":
            historical = incident["historical_dashboard_inclusion"]
            historical["evidence_through_checkpoint"] = "421"
            historical["evidence_boundary_status"] = "later_checkpoints_not_rechecked"

        # Preserve the unresolved difference in the shared Sloviansk/Korotych step.
        if incident["incident_id"] in {
            "UA-DON-SLOVIANSK-2026-10-17-RESIDENTIAL-AIRSTRIKES",
            "UA-KHA-KOROTYCH-2026-10-21-MASS-DRONE-STRIKE",
        }:
            incident["historical_dashboard_inclusion"]["shared_step_allocation_warning"] = {
                "warning_id": "SHARED-STEP-107-116-SLOVIANSK-KOROTYCH",
                "checkpoint_step_id": "STEP-107-116",
                "dashboard_increment": 9,
                "combined_named_deaths": 11,
                "unresolved_difference": 2,
                "status": "inferred_allocation_difference_unresolved",
                "possible_explanations": [
                    "Earlier baseline inclusion",
                    "Incomplete allocation of the shared dashboard step",
                ],
                "note": (
                    "The update names nine Sloviansk deaths and two Korotych deaths, while the dashboard "
                    "step increased by nine. The two-death difference is unresolved. Both incident "
                    "contributions remain inferred. Do not reallocate or treat the difference as settled."
                ),
            }

    ledger_total = sum(x["final_ledger_toll"]["value"] for x in data["incidents"])
    accepted_total = sum(x["accepted_incident_contribution"]["value"] for x in data["incidents"])
    if len(data["incidents"]) != 241 or ledger_total != 567 or accepted_total != 567:
        raise ValueError(
            f"Unexpected carried-forward totals: incidents={len(data['incidents'])}, "
            f"ledger={ledger_total}, accepted={accepted_total}"
        )

    component_fields = (
        "included_amount", "explicitly_excluded_amount",
        "indeterminate_amount", "unreconciled_amount",
        "demonstrably_included_amount", "inferred_included_amount",
    )
    component_totals = {
        field: sum(x["historical_dashboard_inclusion"][field] for x in data["incidents"])
        for field in component_fields
    }
    status_counts: dict[str, int] = {"included": 0, "excluded": 0, "indeterminate": 0}
    for incident in data["incidents"]:
        status = incident["historical_dashboard_inclusion"]["status"]
        status_counts[status] += 1

    included = component_totals["included_amount"]
    excluded = component_totals["explicitly_excluded_amount"]
    indeterminate = component_totals["indeterminate_amount"]
    unreconciled = component_totals["unreconciled_amount"]
    if included + excluded + indeterminate + unreconciled != ledger_total:
        raise ValueError("Historical inclusion components do not reconcile to the pinned ledger toll.")

    data["dataset_version"] = "1.0.3"
    data["generated_on"] = "2026-12-09"
    data["status"] = "operational_working_version_pending_execution_validation"
    data["purpose"] = (
        "Operational incident-level fatality register for ongoing updates through the "
        "2026-12-31 project closure, with separate final ledger toll, currently accepted "
        "incident contribution and a component-based historical dashboard inclusion assessment. "
        "Historical dashboard bridge calculations are retained as legacy working analysis and are not operational totals."
    )
    data["operational_model"]["version"] = "1.0.3"
    data["operational_model"]["as_of"] = "2026-12-09"
    data["operational_model"]["measure_separation"]["historical_dashboard_inclusion"] = (
        "A component-based assessment of historical public inclusion. Included, explicitly excluded, "
        "indeterminate and unreconciled amounts are separate and reconcile to the incident toll. "
        "The source-assessment reported amount is retained as provenance and is not automatically "
        "treated as a verified dashboard display amount."
    )
    data["operational_model"]["visualization_guidance"]["historical_dashboard_reconstruction"] = (
        "Use the component fields and source evidence boundary. Do not treat source_assessment_reported_amount "
        "as a verified dashboard display or use legacy bridge aggregates as operational totals."
    )
    data["operational_model"]["visualization_guidance"]["uncertainty"] = (
        "Display indeterminate and unreconciled amounts separately. Explicit exclusions are not uncertainty. "
        "Inferred included amounts must remain distinguishable from directly supported inclusion."
    )
    data["operational_model"]["limitations"] = [
        "Historical inclusion components are a structured migration from v1.0.1 incident-level assessments, not a fresh snapshot-by-snapshot audit of all 241 incidents.",
        "Checkpoint-limited exclusions remain limited to their recorded evidence horizon. Later dashboard membership was not rechecked where indicated.",
        "Historical bridge totals and residuals in legacy measures remain under review and must not be presented as validated aggregate findings.",
        "This version is a working dataset, not the final December 31 closure release.",
    ]
    data["summary"]["historical_inclusion_status_incident_counts"] = status_counts
    data["summary"].pop("historical_inclusion_status_counts", None)
    data["summary"]["historical_inclusion_component_totals"] = {
        "included": included,
        "demonstrably_included": component_totals["demonstrably_included_amount"],
        "inferred_included": component_totals["inferred_included_amount"],
        "explicitly_excluded": excluded,
        "indeterminate": indeterminate,
        "unreconciled": unreconciled,
    }
    data["summary"].pop("historical_indeterminate_death_remainder", None)
    data["summary"].pop("historical_dashboard_displayed_contribution_sum", None)
    data["summary"]["historical_indeterminate_deaths"] = indeterminate
    data["summary"]["historical_unreconciled_deaths"] = unreconciled
    data["measures_status"] = "legacy_under_review_not_operational"
    data["legacy_historical_bridge_notice"] = (
        "The measures and public_minimum_bridge_comparison inherited from v1.0.1 are preserved "
        "for audit continuity only. Their 471 and 46 figures are not validated operational "
        "totals and must not be used as headline or visualization totals."
    )
    data.setdefault("revision_notes", []).append({
        "date": "2026-12-09",
        "version": "1.0.3",
        "change": (
            "Replaced the first-pass historical inclusion remainder with reconciled incident-level "
            "components: included, explicitly excluded, indeterminate and unreconciled. Separated "
            "inferred from directly supported inclusion, preserved raw source-assessment amounts "
            "as provenance, and added structured evidence boundaries."
        ),
        "limitation": (
            "The component migration follows the original v1.0.1 assessment statuses and notes. "
            "It does not claim a new full audit of every historical snapshot."
        ),
    })

    OUTPUT.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Built {OUTPUT.relative_to(ROOT)}")
    print(
        f"Incidents: {len(data['incidents'])}; ledger deaths: {ledger_total}; "
        f"accepted contribution: {accepted_total}; historical components: "
        f"included={included}, excluded={excluded}, indeterminate={indeterminate}, "
        f"unreconciled={unreconciled}."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
