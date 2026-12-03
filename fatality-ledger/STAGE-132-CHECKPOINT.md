> **Stage 133 correction — Dec. 3:** Stage 132 used 427 as the Nov. 27 public baseline. That was stale: the method page had already reached 435 by Nov. 27. The Nov. 27 ledger snapshot was 473, so the actual gap was 38. The Dec. 2 snapshot was 483 public / 504 ledger (gap 21); Dec. 3 before the backfill was 492 / 513 (gap 21); after adding the 25 already-counted deaths as 16 distinct incident records, the current position is 492 / 538 (gap 46). From Nov. 27 to Dec. 3, the public rose by 57 and the ledger by 65. The eight-death widening is explained by five deaths already in the 435 public baseline but added as distinct ledger records only on Dec. 3 (Odesa region, Horodnia, Kramatorsk off-duty rescuer, Izium and Kryvyi Rih), plus three further deaths in the Nov. 22 Sloviansk strike already included in 435 but not yet present in the 473-death ledger snapshot. The earlier Stage 132 claim that the gap was unchanged at 46 is withdrawn. See `STAGE-133-CHECKPOINT.md`.

# Stage 132 checkpoint — restore the current ledger/public comparison

Date: Dec. 3, 2026

## Scope

Reconcile the apparent change in the ledger/public gap between the Nov. 27 checkpoint, the Dec. 2 snapshot and the Dec. 3 audit. Verify the live JSON and CSV inventories, and distinguish the 25 newly represented deaths from changes to the public minimum.

## Verified current inventory

The current `incidents.json` contains 219 incident records, 550 source records, 538 final documented deaths and 285 revision entries. Of the revisions, 238 have a confirmed `ledger_effective_at` date and 47 remain null.

The current `incident-ledger.csv` contains 219 data rows and agrees with the JSON record count and final-death sum. The README reports the same inventory.

The public method-page minimum remains 492 through Dec. 3. The raw ledger/public difference is therefore 538 − 492 = 46.

## Why the gap moved from 46 to 21 and back

The three checkpoints reconcile exactly:

| Checkpoint | Public minimum | Ledger deaths | Difference |
|---|---:|---:|---:|
| Nov. 27 | 435 | 473 | 38 |
| Dec. 2 | 483 | 504 | 21 |
| Dec. 3, before ledger backfill | 492 | 513 | 21 |
| Dec. 3, after ledger backfill | 492 | 538 | 46 |

Between Nov. 27 and Dec. 2, the public minimum rose by 48 (435→483) while the ledger sum rose by 31 (473→504), narrowing the difference from 38 to 21.

On Dec. 3, the public updates added nine deaths and the ledger was updated for those same nine, keeping the difference at 21 (513 − 492). Separately, 16 distinct incident records representing 25 deaths already present in the public minimum were added to the ledger. This backfill raised the ledger from 513 to 538 without changing the public minimum, taking the difference from 21 to 46.

The 25-death backfill is not a new public addition. It closes a record-level coverage gap: those deaths had already been counted in the public running minimum but were not represented by distinct incident records.

## What this does and does not resolve

This explains the 21-to-46 movement on Dec. 3 and, with Stage 133, the eight-death widening from the corrected Nov. 27 gap of 38. It does not identify the 38-death net difference that was already present on Nov. 27.

The 17-entry historical-inclusion queue remains unresolved, with net revision arithmetic of +27. The 47 null-effective-date revisions have net arithmetic of +93, split in the Stage 131 note into 17 unresolved historical-inclusion revisions (+27), ten interim or superseded revisions (+50), and 20 other correction/exclusion revisions (+16).

Those figures are different accounting dimensions. The queue's +27 is not automatically part of the 46 gap, and the +93 null-revision arithmetic is not an additional-death batch. Neither can be added to or subtracted from the public minimum. A complete reconciliation still requires incident-by-incident membership adjudication against the historical public snapshots and the dated 148→421→427 bridge.

## Integrity and action

- Public minimum remains 492.
- Incident ledger remains 219 records and 538 final documented deaths.
- CSV and JSON record counts agree at 219.
- No public count, incident toll or effective date was changed in this stage.
- The stale Nov. 27 baseline comparison was corrected in Stage 133. The correct Nov. 27 public minimum is 435, giving a 38-death gap against the 473-death ledger snapshot.

## Next step

Continue the ledger-only membership audit. For each record whose final toll is not fully represented by dated public inclusions, classify the relevant revision as a proven public inclusion, a proven exclusion, an unresolved carried-forward membership question, or a superseded/correction-only value. Do not infer an effective date from the incident date or from absence in a partial change list.
