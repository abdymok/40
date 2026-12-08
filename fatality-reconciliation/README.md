# Historical public-minimum reconciliation register (draft)

Status: working draft, not a final reconstruction.

This register records how the chronology's historical public fatality minimum relates to the incident-level ledger. It is separate from the incident ledger and from the Near and Far presentation dataset.

## Files

- `checkpoints.csv`: one row per known public-figure checkpoint or increment.
- `incident-allocations.csv`: incident-level or incident-slice contributions assigned to those checkpoints, plus public-only additions and aggregate adjustments.

## Three distinct measures

1. **Public figure shown then**: the number or rounded figure displayed by the chronology at a historical checkpoint.
2. **Final ledger toll**: the current final documented death toll in the incident ledger.
3. **Proposed public inclusion**: the number of deaths from that incident that the evidence supports as having entered the historical public minimum.

These are not interchangeable. In particular, an incident's final toll must not be substituted for its historical public contribution. The allocation file distinguishes the whole-incident final toll from the ledger toll represented by an individual allocation row. This allows partial inclusion to be represented without implying that the whole incident was counted.

## Status vocabulary

Statuses are case-specific and deliberately not reduced to a binary match:

- `included`, `included_rounded_baseline`, `included_final_toll`: supported public inclusion.
- `included_with_disputed_excess`, `partially_included_other_excluded`, `preliminary_toll_retained`: a known discrepancy remains alongside an established contribution.
- `indeterminate`: evidence does not establish historical membership.
- `excluded_scope_pending`: excluded from the public minimum pending or because scope is unresolved.
- `public_only_historical`: historically included in the public figure but absent from the structured incident ledger.
- `pending_ledger_entry`: a recent public addition awaiting a ledger record.
- `provisional_net_overcount`: an aggregate discrepancy not yet independently reconstructed.
- `partially_included` and `excluded`: separate allocation slices for an incident whose deaths were split between included and excluded portions.

Blank numeric fields mean unknown or not applicable, not zero. A zero is used only where the evidence supports zero contribution.

## Important cautions

- Do not sum the allocation file to claim a reconstructed public minimum until every checkpoint and every increment has been audited.
- Rounded baselines are not exact arithmetic anchors. The Oct. 11 baseline is approximately 80; the seven selected rows reportedly sum to 82 and no unrounded tally survives.
- Keep contemporaneous tolls, whole-incident final ledger tolls, allocation-level ledger tolls and proposed public inclusion in separate fields. `public_toll_minus_incident_final` records the contemporaneous public toll minus the whole-incident final toll. `inclusion_minus_allocation_toll` records proposed inclusion minus the ledger toll represented by that allocation row.
- Incident slices are used where only part of a multi-death incident entered the public minimum, as with Nova Vodolaha and Saltivsky.
- Public-only rows do not receive invented incident IDs or final tolls.
- Aggregate adjustments must not be assigned to an incident without evidence. Their signed value belongs in `net_public_overcount_or_undercount` on the aggregate row. Positive means a public overcount, negative means a public undercount.
- This draft currently contains known cases, not a complete row-by-row audit of every historical dashboard step.

## Source snapshot

The incident ledger on `main` was fetched on 2026-12-08:
- Path: `fatality-ledger/incidents.json`
- Blob SHA: `715e1f35f0242189d96cd1e224a5d551231237ab`
- Inventory at that snapshot: 241 incidents and 567 final documented deaths
- Latest incident date: 2026-12-07

The current public chronology reported at least 518 through Dec. 8. The historical 517 checkpoint through Dec. 7 is retained as a separate measure.

All work is on a separate draft branch. No source ledger, chronology page, Method page or main-branch file has been changed.
