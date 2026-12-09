# Historical public-minimum reconciliation register (draft)

Status: working draft. Not a final reconstruction.

This register compares three distinct measures:

1. The public figure shown at a historical dashboard checkpoint.
2. The final documented toll in the incident ledger at the pinned snapshot.
3. The portion of that incident toll supported as included in the historical public minimum.

These measures must not be collapsed into one number. A dashboard change is not automatically a new incident toll. A final ledger toll is not automatically the amount historically included. Public-only historical contributions may lack a current structured incident record.

## Files

- `checkpoints.csv`: consolidated 181-row register of dashboard-changing commits: 41 October transitions, 139 November–December transitions and one separately labelled post-snapshot update. The 139 generated November–December candidates are joined by commit SHA. Four already-reviewed December rows are retained rather than duplicated.
- `incident-allocations.csv`: step-level allocations, incident slices, public-only additions and aggregate remainders.
- `incident-register.csv`: one row for each of the 241 incidents in the pinned ledger snapshot, including source trail, scope/evidence classification, dated revision provenance and historical public allocation where established.
- `public-effective-date-history.csv`: daily roll-up of all non-null `ledger_effective_at` revision increments. It records incident contributions by effective date, not the full public dashboard value.
- `source-updates.csv`: immutable pinned snapshot and separately recorded later main-branch changes.
- `dashboard-history.csv`: generated October candidate list of every commit that changes the civilian-fatality dashboard value.
- `dashboard-history-nov-dec.csv`: generated November–December candidate list. It contains 139 transitions across 36 dates, from approximately 173 to at least 518, with a net increase of 345. Six downward corrections/reversals total 10 deaths. The sequence is continuous, but all 139 rows remain unreviewed for incident allocation.
- `scripts/build_fatality_dashboard_history.py`: compares each chronology-page commit with its first parent and extracts the dashboard value change.
- `scripts/validate_fatality_reconciliation.py`: checks October step continuity, arithmetic remainders, incident references, allocation caps, the snapshot pin, every dated revision increment, the daily effective-date roll-up and register provenance.

## Three measures and field meanings

In `checkpoints.csv`:

- `displayed_before` and `displayed_after` preserve the public figure as displayed, including approximation or minimum symbols.
- `dashboard_change` is the signed change in the displayed figure.
- `named_death_units` records the number of deaths named in the update text, including repeated or revised tolls.
- `distinct_new_death_units` records the distinct death contribution supported for that step.
- `unmatched_remainder` is dashboard change minus distinct new deaths. Positive values indicate a dashboard increase not supported by distinct new deaths; negative values indicate more named new deaths than the displayed increase.
- `matched_incident_ids` lists linked ledger incidents. Unmatched or uncertain contributions remain visible.

In `incident-register.csv` and `incident-allocations.csv`:

- `final_ledger_toll` / `incident_final_ledger_toll` is the final documented incident toll at the pinned snapshot.
- `public_contribution_shown` is the contemporaneous public contribution for the incident or allocated slice.
- `proposed_public_inclusion` is the portion supported as included in the public minimum.
- `public_excess` is a displayed amount above the final ledger toll. It is not an extra death allocation.
- `ledger_only_remainder` is a final ledger portion not established as included in the historical public figure.
- For split incidents, whole-incident values must not be repeated across every slice. Saltivsky records the whole-incident final toll only once.

## Verification

Verification strength is separate from audit status:

- `read_in_page_history`: the relevant archived page snapshot or commit diff was directly inspected.
- `repository_notes`: the value or attribution is supported by an existing repository checkpoint or audit note, but the original source/page trail was not independently rechecked in this pass.
- `not_rechecked`: no current verification of the source trail has been completed.

`status` describes the conclusion (for example included, duplicate, partially included, scope change or indeterminate). `evidence_strength` describes why that conclusion is supported. Do not use status as a proxy for source verification.

## October 11 baseline

The seven selected incident/region rows and displayed values are:

- Pryluky: 22.
- Kramatorsk bus strike: 33 shown, final ledger toll 30. Proposed inclusion is capped at 30, with excess 3 separate.
- Zaporizhia residential strike: 20.
- Pokrovske: 1.
- Darnytsky district: 2.
- Desniansky residential strike: 2.
- Solomiansky shop strike: 2.

The seven displayed values sum to 82. The public dashboard says approximately 80. Preserve both facts. After capping Kramatorsk's proposed inclusion at its final ledger toll of 30, the proposed inclusion amounts across the seven rows sum to 79. The three-death difference in the Kramatorsk row is a public excess, not three additional deaths. The separate one-death Kyiv citywide row is not added to the seven-row sum because overlap with the selected incidents is unresolved. The later third Solomiansky death and later Zaporizhia revisions are not backdated to this snapshot.

## Known historical discrepancies

- 82→85: two Desniansky deaths had already appeared in 80→81→82. The +3 description therefore contains a duplicate component.
- 85→89: the update describes five distinct additions (one further Desniansky death plus four Lutsk deaths), while the dashboard moves by four. The unmatched remainder is −1.
- 95→98: Kharkiv market public toll 3, final incident toll 2. Proposed public inclusion is 2, excess 1 separate.
- 99→102 and 103→100: Chabany's three deaths were temporarily included and then removed. 118→121 is a later, distinct renewed inclusion after corroboration.
- 100→103 and 103→105 are separate commit rows: three Kramatorsk heating-network workers, then two Sviatoshynsky deaths.
- 105→107: dashboard-only +2 repeats the Sviatoshynsky deaths already in the 105 snapshot.
- 107→116: update text names 11 deaths (Sloviansk 9 and Korotych 2) while the dashboard increases by 9. The step allocation is marked inferred. The −2 remainder is preserved.
- 121→123: scope/method change from selected incidents to a nationwide documented minimum. No incident-level +2 is asserted.
- 132→137, 137→138 and 138→141 are separate rows and commits.
- 143→146 is now mapped to one death each in Sukhanivka, Kramatorsk and Iverske from the repository's Oct. 26–27 reconstruction. Original-source re-verification remains distinct from this mapping.

## Pinned snapshot and later changes

The pinned input is commit `68855837c35f465ff0401ca0467486eb43a3c81a`, captured on Dec. 8, 2026 at 09:32 UTC:

- 241 incident records.
- 567 final documented deaths in the incident ledger.
- Public minimum at least 518 through Dec. 8.

The public 517 checkpoint is retained as the figure through Dec. 7. The one-death Sloviansk/Raihorodok public addition raises it to at least 518, but that death has no matching incident record in the pinned ledger snapshot.

At 11:14 UTC on Dec. 8, `main` advanced separately to 242 incidents, 570 ledger deaths and a public minimum of at least 521 after three deaths near Vinnytsia. This is recorded as `POST-PIN-MAIN` in `source-updates.csv`. It must not be folded into the 241-record/567-death snapshot or used to silently rewrite the October audit.

All work is on `fatality-register-draft-2026-12-08`. The original incident ledger, derived datasets, chronology, Method page and `main` are not modified by this draft.

## October history workflow

Run the history extractor first:

```sh
python3 scripts/build_fatality_dashboard_history.py
```

It compares each commit that touched the chronology page with its first parent and emits every commit where the civilian-fatality lead value changed. It preserves reversals and numeric resets. Commits that alter only styling, alert counts or unrelated dashboard fields are excluded.

Then annotate each generated row with:

- named deaths in the update text;
- matched incident IDs;
- distinct new deaths;
- unmatched remainder, which may be positive or negative;
- verification method and evidence strength;
- audit status.

Run the structural validator:

```sh
python3 scripts/validate_fatality_reconciliation.py
```

Check continuity mechanically. Where the source jumps, resets, rounds or changes scope, label the break rather than smoothing it. Do not force the figures to balance.

Stopping rule: when archived dashboard history and repository notes cannot settle historical membership, mark it indeterminate and move on. This first version does not promise original-source re-verification for every row.

## Current build state

At this draft revision:

- 41 generated October dashboard-history rows.
- 41 annotated October checkpoint rows, matched one-to-one to the generated commit history.
- 138 incident-allocation rows: the original 95 rows plus 43 allocations added on Dec. 8 for the 24 positive Nov. 2–9 dashboard updates. The 43 additions comprise 34 whole-incident allocations and nine incident slices. Their proposed public inclusions total 98, matching the 24 positive dashboard changes. The six December allocations already present in the original 95 rows are retained.
- 241 incident records from the pinned ledger snapshot.
- 2 source-update rows separating the pinned snapshot from later `main` changes.

The 41-row history includes the initial non-numeric dashboard placeholder, the first approximately 100 estimate, the 100→80 baseline reconciliation, the provisional 80→90+ editorial estimate and its reversal. These early changes were missing from the hand-picked checkpoint draft.

The allocation count was refreshed after the Nov. 2–9 crosswalk recovery. The previous 95-row figure predates three Dec. 8 allocation commits (`4315db1`, `a186a0c` and `7a2ec3e`). Together they add 43 rows for 24 positive dashboard updates, with proposed public inclusions totalling 98. The additional rows are allocation records, not 43 additional deaths. The 140-row transition crosswalk separately retains the Nov. 9 temporary Vyshhorod addition and its same-day withdrawal; that withdrawal has no negative incident allocation because the valid incident contribution is effective Nov. 10 and is recorded in Stage 354.

The all-incident register is broader than the October dashboard audit. The 165 records that were previously `not_yet_audited` have now been reviewed against the pinned `incidents.json` revision history: 159 have dated revision increments accounting for the full final toll, two are partially included (Dnipro Nov. 3: 1 of 2; Chornomorsk Nov. 11: 1 of 4), and four have explicit null-effective historical-exclusion findings. For each record, the public contribution is calculated as the sum of `new_value - old_value` across all revisions with non-null `ledger_effective_at`. Do not use the latest `new_value` alone because revisions are cumulative incident tolls. The register carries the effective dates and revision IDs supporting each contribution. A date-level inclusion does not by itself assign the contribution to an exact dashboard commit. Existing statuses explicitly limited to the 421 carry-forward remain limited to that boundary unless separately rechecked. This is a revision-history membership pass, not a substitute for the remaining commit-level reconstruction or original-source re-verification.

The new date roll-up contains 259 dated revision records across 217 incidents on 47 effective dates. Their positive increments total 473 and one downward correction contributes −1, for a net dated incident contribution of 472. This is not the full public minimum. Aggregate residuals and public-only historical contributions remain separate and must not be distributed across dates without evidence.

The November–December commit scan is distinct from the ledger-effective-date roll-up. Commit dates and the period covered by a public update are not always the same day, so the two histories must be aligned from the update text and evidence, not compared by date alone. The 139 generated transitions are all present in the consolidated checkpoint register. Four were already reviewed in the manual December rows; the other 135 remain unreviewed for incident allocation.
