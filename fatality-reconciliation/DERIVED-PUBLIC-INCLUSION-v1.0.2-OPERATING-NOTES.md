# Derived public inclusion v1.0.2 — operating notes

Date: 2026-12-09

## Purpose

v1.0.2 is the operational working dataset for ongoing incident and source updates through the planned 2026-12-31 closure. It is also the structured data source for maps, timelines, regional summaries and searchable illustrations of the register.

It carries forward the v1.0.1 incident records, sources, revision history, allocations, dashboard transitions, licence and attribution. It does not modify the pinned ledger or earlier derived versions.

## Three separate measures

Every incident now has three explicit fields:

- `final_ledger_toll.value`: the toll in the pinned ledger snapshot.
- `accepted_incident_contribution.value`: the currently accepted contribution to the working register, applying an accepted derived-layer scope adjudication where one exists. This is not historical dashboard inclusion.
- `historical_dashboard_inclusion`: the evidence-based assessment of what the historical public dashboard displayed.

Historical status uses exactly three values: `included`, `excluded`, `indeterminate`. Displayed contribution, accepted deaths demonstrably included, indeterminate remainder and displayed excess are separate fields.

## Important migration limitation

The normalized historical status is a first-pass mapping of the v1.0.1 incident assessments. It has not independently re-audited all 241 incidents against dated snapshots. Preserve the underlying source assessment status, verification label, evidence-strength label, checkpoint references and notes. Treat the normalized status as a working classification pending targeted review.

In particular, a positive historical displayed contribution is classified as included, while the displayed amount remains distinct from the final toll. Explicitly recorded historical exclusions are classified as excluded. Cases without sufficient evidence remain indeterminate. Partial amounts retain an explicit indeterminate remainder.

## Aggregate figures

The pinned source snapshot contains 241 incidents and 567 documented deaths. v1.0.2 preserves those values.

The inherited v1.0.1 bridge figures, including 471 and 46, remain in the file for audit continuity only. They are marked as legacy and under review. Do not use them as validated totals, map totals or headline figures.

## Visualization guidance

- Current accepted fatality illustrations: use `accepted_incident_contribution.value`.
- Exact pinned-ledger illustrations: use `final_ledger_toll.value`.
- Historical dashboard reconstruction: use `historical_dashboard_inclusion.displayed_contribution` and its status.
- Show indeterminate cases distinctly. Do not silently turn uncertainty into zero or exclusion.
- Always label the measure, date range and as-of date.

## Rebuilding and validating

The migration builder is `scripts/build_derived_public_inclusion_v1_0_2.py`. It rebuilds the v1.0.2 JSON from the frozen v1.0.1 JSON. The operational validator is `scripts/validate_derived_public_inclusion_v1_0_2.py`. Run both from the repository root in a full clone. The validator checks carried-forward counts, IDs, source URL syntax, revision IDs, measure separation and legacy-bridge status. A successful structural validation does not independently verify every historical snapshot assessment.

## Updating the working record

1. Add an incident with a stable unique `incident_id`.
2. Add source records with unique `source_id`, URL, publisher, publication date and explicit `supports`.
3. Record toll changes in `revision_history` with unique `revision_id`, old and new values, date, reason and source IDs.
4. Preserve the pinned ledger values. Refresh the pinned snapshot only through a new, deliberate version.
5. Record scope adjudications in the derived layer without rewriting the pinned ledger classification.
6. Update historical inclusion only when snapshot evidence or reliable contemporaneous evidence supports the change.
7. Revalidate and preserve a dated version.

## Preserved source material

The v1.0.1 JSON, builder, validator, notes, incident-level audit, transition audit and provisional bridge are not overwritten by this version. v1.0.2 is a separate branch and file.
