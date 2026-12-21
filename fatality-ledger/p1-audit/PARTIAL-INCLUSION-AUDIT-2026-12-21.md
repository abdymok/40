# P1 partial-inclusion crosswalk — 21 December 2026

**Status:** Read-only source reconciliation. The current Ladder export's nine-record/19-death allocation is a candidate inventory, not a validated conclusion.  
**No canonical incident record, schema, public total, canonical/public export, dashboard, Ladder or Black Square file is changed by this audit.**

## Finding

The pinned Ladder export marks nine records as partially included and assigns 19 deaths to excluded, indeterminate or unreconciled portions. A check against the contemporaneous stage trail identifies material inconsistencies in that allocation.

| Measure across the nine export candidates | Export allocation | Checkpoint-supported allocation |
|---|---:|---:|
| D — documented deaths | 53 | 53 |
| Legacy export A field (not independently adjudicated) | 53 | Not assessed by this P audit |
| P — included portions, summed across each record's evidence boundary | 34 | 39 |
| Explicitly excluded | 9 | 14 |
| Indeterminate | 5 | 0 |
| Unreconciled | 5 | 0 |
| Not demonstrably included in P | 19 | 14 |

On the checkpoint evidence, **eight records are genuinely partial**, with 14 deaths outside their demonstrated public contribution. One of the nine export candidates, Nova Vodolaha, is fully represented in the public subtotal: five deaths are in the 141 baseline and the sixth enters at 142→143. The export's assignment of only one included and five indeterminate deaths conflicts with Stages 38–39, 98 and 100.

Three other export allocations also use `unreconciled` where the stage trail explicitly records exclusion from the 421 subtotal:
- Izium public-health institution: fifth employee death (Stage 106).
- Dnipro Nov. 3 morning strike: second death (Stage 106).
- Chornomorsk market: three later hospital deaths (Stage 106).

This is an audit finding, not an automatic edit to the original draft P1 decision record. The original draft decision record's nine/19 working statement should remain visible as provenance until a maintainer decision explicitly amends it; it must not be silently replaced or forced to agree with the export.

## Record-level comparison

| Incident | D | Export P / remainder | Checkpoint-supported P / remainder | Status after source review |
|---|---:|---:|---:|---|
| Kyiv, Solomiansky shop (Oct. 8) | 3 | 2 / 1 | 2 / 1 | Partial |
| Zaporizhia residential glide-bomb strike (Oct. 10) | 23 | 20 / 3 | 20 / 3 | Partial |
| Nova Vodolaha central park (Oct. 19) | 6 | 1 / 5 indeterminate | 6 / 0 | Fully included; export conflict |
| Lozova central market (Oct. 22) | 5 | 2 / 3 | 2 / 3 | Partial |
| Zaporizhia missile strike (Oct. 22) | 3 | 2 / 1 | 2 / 1 | Partial |
| Izium public-health institution (Oct. 29) | 5 | 4 / 1 unreconciled | 4 / 1 excluded | Partial |
| Dnipro morning strike (Nov. 3) | 2 | 1 / 1 unreconciled | 1 / 1 excluded | Partial |
| Kharkiv Saltivsky district drone strike (Nov. 11) | 2 | 1 / 1 | 1 / 1 | Partial |
| Chornomorsk market (Nov. 11) | 4 | 1 / 3 unreconciled | 1 / 3 excluded | Partial |
| **Total** | **53** | **34 / 19** | **39 / 14** | **8 partial + 1 fully included** |

The value 53 in the legacy export A field is reproduced as provenance only; this P audit does not independently adjudicate A for these incidents. The P amounts above are summed across different dated evidence boundaries, mostly through 421 and once through 427. They are not a single public subtotal at one common date and must not be described as a new P checkpoint.

## Status semantics

The source export labels all nine records `historical_dashboard_inclusion.status: "included"`, even when only part of the incident toll is represented. That record-level label should normalize to `partial` only for the eight genuinely partial records. Nova Vodolaha should be `included` for all six deaths on the checkpoint evidence reviewed here.

In the proposed P sidecar, the record-level contribution decision should be `partial` for these eight records and `included` for Nova Vodolaha at the reviewed boundary. The sidecar's decision vocabulary is `included`, `partial`, `excluded` or `unresolved`; legacy `indeterminate` and `unreconciled` amounts must be carried as unresolved only where the checkpoint evidence genuinely fails to allocate them. These P decisions are separate from A's scope allocations (`accepted`, `excluded`, `pending`). The `legacy_export_A_label` value in the companion CSV is the legacy export field, not a new P1 A adjudication.

For the eight partial records, retain separate allocations:
- `included`: evidenced contribution to a dated public checkpoint;
- `excluded`: evidence establishes no contribution to that checkpoint;
- `indeterminate`: membership cannot be decided from surviving evidence;
- `unreconciled`: allocation not yet established.

Do not use `unreconciled` as a synonym for `excluded`. The three reclassified cases above have explicit Stage 106 exclusion findings.

## Evidence boundaries and next audit

- Solomiansky shop, Zaporizhia Oct. 10, Lozova market, Nova Vodolaha, Izium public-health institution, Dnipro Nov. 3, Saltivsky and Chornomorsk are reconciled through P=421 by the cited stage trail.
- Zaporizhia Oct. 22 is reconciled through P=427.
- The pinned Ladder export's top-level `historical_assessment_scope` warns that the 241 shared records were carried forward from v1.0.3 and not all re-assessed through Dec. 21.
- The export's 518→608 post-snapshot increment list contains none of these nine incident IDs. Current `40/main` has since added a separate Berislav death, taking D from 658 to 659 and P from 608 to 609 through Dec. 20; that new step is also unrelated to these nine records. This confirms no later *listed increment* for them after the 518 baseline; it does not by itself prove every old record's 421→518 history.
- The next read-only task is to inspect the 421→518 transition chain and confirm no later backfill or reassessment changes these allocations. Keep the audit pinned to the export's 2a8a1b4 / 658-death source snapshot; do not silently mix in the newer 40/main 659-death snapshot. Keep each historical P checkpoint immutable.

## 421→518 carry-forward review

The recoverable public-minimum anchors after P=421 and before the Dec. 8 P=518 snapshot are:

| P checkpoint | Date / as-of | Evidence |
|---:|---|---|
| 421 | Nov. 26 | Stage 104 / Stage 106; 192→421 sequence mapped in Stages 44–52 |
| 427 | Nov. 26 | Nov. 26 update; the separate Zaporizhia death is itemized |
| 435 | Nov. 27 | Stage 159 / Stage 171 |
| 446 | Nov. 28 | Method-page historical update; Sloviansk final-rescue report |
| 484 | Dec. 2 | Dec. 2 reconciliation |
| 493 | Dec. 3 | Dec. 3 reconciliation |
| 495 | Dec. 3 | Kyiv five-person citywide update; fifth death retained as a residual |
| 500 | Dec. 4 | Stage 171 |
| 502 | Dec. 4 | Stage 328 |
| 507 | Dec. 5 | Dec. 5 reconciliation before six further confirmed deaths |
| 513 | Dec. 5 | Stage 339 |
| 517 | Dec. 7 | Stage 346–347 |
| 518 | Dec. 8 | Stage 353; opening baseline for the Ladder v1.0.3 snapshot |

The 427→484 period is described in the Dec. 2 reconciliation as a 57-death public increase. Of those 57, five were already in the Nov. 27 P=435 checkpoint but were later backfilled as ledger records; 20 entered the public count after Nov. 27 without a distinct match in the Nov. 27 ledger snapshot; the other 32 are matched to ten incident records and the Nov. 22 Sloviansk toll revision. The Dec. 3 audit then added 16 ledger records for 25 deaths already present in the public minimum; this was a ledger backfill, not a second public addition.

The 421→518 carry-forward does **not** provide a complete incident roster at every checkpoint. Stage 159 and Stage 171 explicitly describe the historical bridge as conditional and not a completed case-by-case reconciliation. Stage 328 independently tests the 49-death bridge but says the arithmetic match does not prove membership for the two indeterminate cases. Therefore:
- no part of the 421→518 aggregate change is allocated to any of the nine candidate records without a specific dated source;
- the eight partial records retain their last incident-specific evidence boundary at P=421 or P=427;
- Nova Vodolaha is fully included by P=421 on the Stage 38–39 / 98 / 100 evidence;
- P=518 is an aggregate checkpoint, not a fresh per-incident adjudication.

The 518→608 increment list in the pinned Ladder export contains none of the nine IDs. Current `40/main` subsequently records the separate Berislav fatality, moving P from 608 to 609 through Dec. 20; that increment is also unrelated. The current public minimum is therefore P=609, while the export used for this crosswalk remains pinned to its earlier P=608 / D=658 snapshot.

**Checkpoint conclusion:** the per-incident allocations through 421/427 are evidence-backed as described above. The 421→518 and later aggregate carry-forward is only partially reconciled. Preserve the displayed totals and mark composition `partially_reconciled` / `legacy_unallocated` where the surviving evidence does not support an incident-level allocation. Do not invent contributions to force the ledger to the dashboard total.

A machine-readable first-pass inventory is included in [`P-CHECKPOINT-INVENTORY-2026-12-21.csv`](P-CHECKPOINT-INVENTORY-2026-12-21.csv). It now covers the approximate Oct. 11 ≈80 selected-incident baseline through P=609, including the reconstructed 80→92 and 92→148 bridges, recovered 148→192 anchors, the 192→421 stage sequence, P=421–518 anchors and structured 518–609 transitions. It remains a first pass: the 148→192 composition and several aggregate-only transitions are not fully incident-mapped, and some early snapshots contain documented overcounts/scope changes.

## Source pins

- Canonical `incidents.json` blob at the export's pinned source commit: `da015629f6fa6bcf0eef056696ce48c92d430619` in `abdymok/40`.
- Export source commit: `2a8a1b427df3280851151e0baef2b522c933884c`; snapshot date: 2026-12-21; snapshot totals: 285 incidents / 658 documented deaths.
- Ladder input export blob: `0fd0352af1a379b076c69ba39d06d317233c2027` in `abdymok/the-ladder`, file `data/exports/ladder/fatality-register-current-2026-12-21-r3.json`.
- Current `40/main` has since advanced to `ab8957e728f6972a70b3827cf72414e149dcdbbe` with a new Dec. 20 Berislav record. This crosswalk remains pinned to the export's 285-record / 658-death source snapshot and must not be mistaken for the latest main ledger.
- Stage 38, 39, 98, 100, 106, 109, 130, 138 and the reconciliation file provide the row-level basis.
- Prior P1 decision record: `fatality-ledger/P1-DECISION-RECORD-2026-12-21.md`. No change to that record is made in this PR.

## Hard boundary

Read-only audit only. No changes to `incidents.json`, revision histories, `ledger_effective_at`, schema, current exports, public Method totals, dashboard, The Ladder or Black Square. Do not change the original draft decision record's nine/19 statement without maintainer approval.
