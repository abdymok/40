# Fatality reconciliation register (draft)

Status: working draft. This is a historical dashboard-to-ledger reconciliation, not a fresh verification of every original incident source. The public-minimum reconstruction is not complete.

## Pinned source snapshot

This draft is pinned to `abdymok/40` commit:

- Commit: `68855837c35f465ff0401ca0467486eb43a3c81a`
- Source file: `fatality-ledger/incidents.json`
- Source blob SHA: `715e1f35f0242189d96cd1e224a5d551231237ab`
- Inventory: 241 incident records and 567 final documented deaths
- Latest incident date: Dec. 7, 2026
- Chronology at this snapshot: at least 518 through Dec. 8

The 517 figure is retained as the historical Dec. 7 checkpoint. The Dec. 8 Sloviansk/Raihorodok death raises the public figure to 518 but has no matching incident record in this pinned ledger snapshot.

### Later main-branch update, kept separate

Main subsequently advanced to commit `e54a8a903a09d13fc25f6001282958cb3853ce24`:

- 242 incident records
- 570 final documented deaths
- Public minimum at least 521 through Dec. 8
- Three additional deaths near Vinnytsia account for the increase from 518 to 521

That later update is recorded in `source-updates.csv`. It is not folded into the 241-record / 567-death source snapshot. The Sloviansk public addition was already present in the 518 figure.

## Files

- `checkpoints.csv`: one row per identified dashboard-changing commit, with the before/after figure, named deaths, matched incident IDs, unmatched named deaths, arithmetic remainder, status, verification method and evidence strength. It contains the October sequence and selected later anchor steps. The November history has not yet been fully enumerated.
- `incident-allocations.csv`: incident-level and partial-incident allocations, including public-only additions, revisions, duplicates and exclusions. On split incidents, the whole-incident final toll is recorded only on the first allocation row. Later slices leave it blank to prevent accidental double-counting.
- `incident-register.csv`: all 241 incidents from the pinned ledger. At this draft stage, 47 have a historical public-inclusion annotation; the remaining records are explicitly marked `not_yet_audited`, not treated as excluded.
- `source-updates.csv`: later source snapshots kept separate from the pinned dataset.
- `scripts/extract_fatality_dashboard_history.py`: reproducible first-parent Git-history extractor for the fatality dashboard value.

## Measurement rules

Three measures remain distinct:

1. **Public figure shown then**: the number displayed by the chronology at a historical checkpoint. Approximation and minimum qualifiers are retained.
2. **Final ledger toll**: the current final documented toll for the incident in the pinned ledger.
3. **Proposed public inclusion**: the number of deaths that the historical evidence supports as included in the public minimum.

Proposed inclusion must never exceed the ledger toll allocated to that row. If the public page showed a higher preliminary figure, the excess is recorded separately. This is applied consistently to Kramatorsk buses and the Kharkiv market.

The 11 October selected rows sum to 82 against a displayed label of approximately 80. The seven rows are listed individually in `incident-allocations.csv`. A separate one-death Kyiv citywide row is not part of that seven-row sum and may overlap. The baseline is approximate; do not force it to an exact total.

## Checkpoint arithmetic

In `checkpoints.csv`, `unmatched_remainder` is:

`dashboard_change - distinct_new_death_units`

- Positive: the displayed figure rose by more than the distinct new deaths identified in the update, as with repeated Sviatoshynsky and Desniansky deaths.
- Negative: the update text names more new deaths than the displayed figure change, as with the 107→116 Sloviansk/Korotych step.
- `not_applicable`: the dashboard changed scope or method rather than adding a named incident contribution.

`unmatched_named_death_units` records named deaths that have not been matched to a ledger incident ID. It is not the same as the arithmetic remainder.

## Verification and evidence strength

The `verification` field describes how the item was checked:

- `read_in_page_history`
- `repository_notes`
- `not_rechecked`

Multiple methods are separated by semicolons. The separate `evidence_strength` field describes the nature of the support, for example direct update text, a repeated count inferred from adjacent snapshots, or an unresolved match. Verification method and evidence strength are not interchangeable.

## Important findings already preserved

- Chabany appears as three deaths at 99→102, is removed at 103→100, then re-enters at 118→121. Each dashboard-changing commit has its own row. No structured incident record exists.
- The 82→85 step repeats two Desniansky deaths already in the ≈82 baseline.
- The 85→89 step names five distinct new deaths against a displayed increase of four.
- The 100→103 step adds three Kramatorsk heating-network workers. The 103→105 step adds two Sviatoshynsky deaths. The 105→107 step repeats those same two Sviatoshynsky deaths.
- The 107→116 update text names nine deaths in Sloviansk and two in Korotych, while the displayed figure rises by nine. The −2 remainder is retained, not reassigned.
- The 121→123 movement is a scope/method change. No two incident deaths have been assigned to it.
- The 143→146 movement names three Donetsk-region deaths but does not identify the incidents in the update text. They remain unmatched rather than being assigned by guess.
- The first five Nova Vodolaha deaths remain indeterminate. The sixth is included at 142→143.
- The 507→513 step includes six of seven new deaths and excludes the unresolved Izium death. The six included incident IDs still need to be attached.
- The Saltivsky two-death incident contributes one death to the public figure. Its two allocation slices are separate and do not repeat the whole incident toll.

## October extraction and stopping rule

The October rows are an initial commit-by-commit extraction and annotation from the chronology page history and repository reconciliation notes. The reusable script extracts every fatality-dashboard value transition from the first-parent history of the chronology file. The completeness pass still needs to be run against the full repository history before October is labelled closed.

Do not continue debating a case once the page history and repository notes cannot settle it. Mark it `indeterminate`, preserve the evidence gap and move to the next checkpoint. Original-source verification is a separate phase and is not included in this draft's completion estimate.

All files are on the separate `fatality-register-draft-2026-12-08` branch. Main, the original incident ledger, the chronology and the Method page have not been changed.
