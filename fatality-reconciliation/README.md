# Historical public-minimum reconciliation register (draft)

Status: working draft. Not a final reconstruction.

This register compares three distinct measures:

1. The public figure shown at a historical dashboard checkpoint.
2. The final documented toll in the current incident ledger.
3. The portion of that incident toll supported as included in the historical public minimum.

The three measures must never be collapsed into one number. A dashboard change is not automatically a new incident toll. A final ledger toll is not automatically the amount historically included. Public-only historical contributions may lack a current structured incident record.

## Files

- `checkpoints.csv`: one row per known dashboard transition/commit, including reversals and scope changes.
- `incident-allocations.csv`: incident-level and incident-slice allocations, including the seven October 11 baseline rows and known excesses.
- `README.md`: definitions, scope and safeguards.

## Verification field

Verification strength is separate from audit status:

- `read_in_page_history`: the relevant archived page snapshot or commit diff was directly inspected.
- `repository_notes`: the value or attribution is supported by an existing repository checkpoint or audit note, but the original page history was not independently reread in this pass.
- `not_rechecked`: no current verification of the source trail has been completed.

Audit status describes the conclusion (for example reviewed, partially audited, indeterminate or pending). Do not use status as a proxy for source verification.

## Arithmetic rules

- Proposed public inclusion cannot exceed the final documented toll allocated to that incident slice.
- If a historical public toll exceeds the final ledger toll, preserve the excess in `public_toll_minus_incident_final`. Do not allocate the excess to deaths.
- If a historical public toll is below the final incident toll, do not backdate the later deaths. Keep the snapshot toll and final ledger toll separate.
- For split incidents, do not repeat the whole-incident public toll on each slice. Saltivsky split rows leave the whole-incident toll blank.
- A negative remainder is allowed. It may show that a dashboard increment was smaller than the distinct deaths described in the update.
- Temporary additions and removals are separate commit rows. Chabany has an Oct. 20 temporary addition, removal and Oct. 22 renewed inclusion.
- One row per commit. Never combine sequential changes just because they concern the same incident or date.
- Rounded baselines are not exact arithmetic anchors. The Oct. 11 dashboard says approximately 80. Seven selected rows sum to 82. Preserve both facts. A separate Kyiv citywide row gives a gross visible-row sum of 83 but is not part of the seven-row selected subtotal unless independently established.
- A scope/method change is not an incident-level increment. The 121→123 transition is retained as a scope change with no invented incident allocation.

## October 11 baseline

The seven selected incident/region rows and snapshot values are:

- Pryluky: 22.
- Kramatorsk bus strike: 33 shown, final ledger toll 30. Proposed inclusion capped at 30, excess 3 separate.
- Zaporizhia residential strike: 20.
- Pokrovske: 1.
- Darnytsky district: 2.
- Desniansky residential strike: 2.
- Solomiansky shop strike: 2.

The seven values sum to 82. The public dashboard's displayed baseline remains approximately 80. The one-death Kyiv citywide row is recorded separately as an indeterminate candidate, not added to the seven-row sum. The later third Solomiansky death and later Zaporizhia revision are not backdated to this snapshot.

## Known historical discrepancies

- 82→85: two Desniansky deaths had already appeared in 80→81→82. The +3 description therefore contains a duplicate component.
- 85→89: the update describes five distinct additions (one further Desniansky death plus four Lutsk deaths), while the dashboard moves by four. The net remainder is −1.
- 95→98: Kharkiv market public toll 3, final incident toll 2. Proposed inclusion is 2, excess 1 separate.
- 99→102 and 103→100: Chabany's three deaths were temporarily included and then removed. 118→121 is a later, distinct renewed inclusion after corroboration.
- 105→107: dashboard-only +2 duplicates Sviatoshynsky deaths already in the 105 snapshot.
- 107→116: update text names 11 deaths (Sloviansk 9 and Korotych 2) while the dashboard increases by 9. Attribution of both named components to this step is marked inferred. Together, the +2 duplicate and +9 step produce the net +11 from 105 to 116.
- 121→123: scope/method change from selected incidents to a nationwide documented minimum. No incident-level +2 is asserted.
- 132→137, 137→138 and 138→141 are separate rows and commits. Do not merge them into one October 26 line.

## Snapshot pin

The draft's historical source snapshot is pinned to commit `6885583`, corresponding to 567 ledger deaths in the inspected Dec. 7 snapshot. Later main-branch changes, including the Dec. 8 additions, are separate updates and must not silently alter this baseline.

The original incident ledger, derived datasets, chronology and Method page are not modified by this draft.

## October history workflow

The complete October dashboard change history must be generated from repository history, not selected checkpoints. Each candidate change requires:

- commit SHA and parent SHA;
- date/time;
- displayed value before and after;
- signed dashboard change;
- exact changed dashboard fragment;
- named deaths in the update text;
- matched incident IDs;
- unmatched remainder (positive or negative);
- verification method;
- audit status.

Check continuity mechanically: each row's starting figure must equal the preceding row's ending figure. Where the source jumps, resets, rounds or changes scope, label the break rather than smoothing it. Commits that alter only styling, alert counts or unrelated dashboard fields must not be misclassified as fatality changes.

Stopping rule: when the archived dashboard history and repository notes cannot settle historical membership, mark it indeterminate and move on. This first version does not promise original-source re-verification for every row.
