# Derived public inclusion v1.0.3 — operating notes

Date: 2026-12-09

## Purpose

v1.0.3 is a working operational dataset for ongoing incident and source updates through the planned 2026-12-31 closure. It preserves the three-measure architecture and replaces the misleading first-pass historical remainder with explicit incident-level components.

It carries forward the v1.0.1 incident records, sources, revision history, allocations, dashboard transitions, licence and attribution. The pinned ledger and earlier derived versions remain unchanged.

## Three separate measures

Every incident has three distinct measures:

- `final_ledger_toll.value`: the toll in the pinned ledger snapshot.
- `accepted_incident_contribution.value`: the currently accepted contribution to the working register, applying an accepted derived-layer scope adjudication where one exists.
- `historical_dashboard_inclusion`: a separate assessment of what the historical public record supports.

The pinned ledger remains 241 incidents and 567 documented deaths. The accepted incident contribution remains 567 under the recorded scope classifications and the accepted derived-layer Izium adjudication. This is a carry-forward under recorded classifications, not an independent re-adjudication of every death.

## Historical inclusion components

Each incident's historical assessment now separates:

- `included_amount`
- `demonstrably_included_amount`
- `inferred_included_amount`
- `explicitly_excluded_amount`
- `indeterminate_amount`
- `unreconciled_amount`

The four primary components — included, explicitly excluded, indeterminate and unreconciled — reconcile to that incident's final ledger toll. Demonstrably included and inferred included are subdivisions of included.

The current first-pass aggregate is:

| Component | Deaths |
| --- | ---: |
| Included | 512 |
| of which directly supported | 500 |
| of which inferred at incident level | 12 |
| Explicitly excluded | 43 |
| Indeterminate | 7 |
| Not yet reconciled | 5 |
| Total | 567 |

These are migration outputs from the existing v1.0.1 incident assessments, not a new complete audit of all 241 records against every dated dashboard snapshot. The distinction is important. The 12 inferred included deaths remain visibly separate. The 5 unreconciled deaths are not silently assigned to exclusion or uncertainty.

The 7 indeterminate deaths include the five earlier deaths in the Nova Vodolaha incident, the Kyiv morning incident whose membership was formally closed as indeterminate, and the Bilenke incident. Nova Vodolaha remains incident-level included because one death is explicitly included, while its five-death remainder remains indeterminate.

The 43 explicitly excluded deaths include 34 deaths in wholly excluded incidents and nine deaths explicitly excluded within partially included incidents. Exclusion does not mean the deaths are absent from the fatality ledger. It describes the historical public-inclusion assessment only.

The summary key `historical_inclusion_status_incident_counts` counts incidents by historical status, not deaths.

## Source-assessment amounts are not verified dashboard displays

The legacy `public_contribution_shown` and `proposed_public_inclusion` values are retained as:

- `source_assessment_reported_amount`
- `source_assessment_proposed_inclusion`

They are provenance from the v1.0.1 assessment. They must not automatically be described as the amount displayed on a particular dashboard snapshot. Saltivsky demonstrates why: two deaths were reported, but the documented 283→284 step added one and the other death was identified as excluded.

The Saltivsky district Kharkiv record has one death included and one explicitly excluded. Its exclusion evidence is bounded at dashboard checkpoint 421. Later checkpoints have not been rechecked, so the record must not be described as a confirmed exclusion from every later dashboard state.

The Sloviansk high-rise and Korotych incidents share dashboard step 107→116. The update names nine Sloviansk deaths and two Korotych deaths, while the dashboard increased by nine. All 11 remain marked as inferred, and a structured warning preserves the unresolved two-death difference. Possible explanations are earlier baseline inclusion or incomplete allocation. No reallocation is made.

The Izium freight-forwarder case is also deliberately separated. The legacy proposed value of one reflected the later accepted scope decision. Historical inclusion remains zero because the person was excluded from the contemporaneous Dec. 5 display while status was unresolved.

## Evidence boundaries

`evidence_through_checkpoint` and `evidence_boundary_status` make the checkpoint horizon machine-readable. In particular, exclusions marked `later_checkpoints_not_rechecked` must not be presented as though later dashboard membership was audited.

A blank checkpoint value means the source assessment did not provide a numeric checkpoint in its status. The original checkpoint IDs, verification label, evidence-strength label and notes remain available.

## Builder and validator

Build from the frozen v1.0.2 source:

```bash
python3 scripts/build_derived_public_inclusion_v1_0_3.py
python3 scripts/validate_derived_public_inclusion_v1_0_3.py
```

The builder fails on unknown historical assessment statuses, invalid numeric inputs, missing partial amounts and component arithmetic that does not reconcile. It does not silently convert malformed historical values to zero.

The validator checks component arithmetic, inferred-versus-demonstrable inclusion, incident status consistency, summary totals, accepted contribution, checkpoint boundaries, source URLs and globally unique source/revision IDs. The v1.0.3 GitHub Actions workflow compiles the scripts, rebuilds the dataset and checks that the committed JSON matches builder output. The review-fix branch adds explicit tests for the Kyiv city region label, Saltivsky checkpoint boundary, shared Sloviansk/Korotych warning and incident-count summary key.

## Visualization guidance

- Current accepted fatality maps and regional comparisons should use `accepted_incident_contribution.value`, with the measure and as-of date stated.
- A pinned-ledger reference view should use `final_ledger_toll.value`.
- Historical inclusion views should use the component fields and evidence boundary. Do not use the legacy bridge totals as operational totals.
- Do not merge indeterminate and unreconciled amounts. Do not display inferred inclusion as directly demonstrated.
- A regional map can use the existing region field. Kyiv city records use the canonical region label `Kyiv city`. A point map still requires a separate, traceable location-precision and geocoding task.

## Legacy bridge

The inherited 471 and 46 bridge figures remain in the dataset for audit continuity only. They are not validated operational totals and must not be used as headline or visualization totals.

## Version and preservation

v1.0.3 is a separate derived version. v1.0.0, v1.0.1, v1.0.2, the pinned ledger, source records and original CSVs remain untouched. No merge to main is implied by this branch.
