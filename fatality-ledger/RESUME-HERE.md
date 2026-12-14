# Reconciliation resume marker — 14 December 2026

This is the current handover for the `main` branch. It is a data-state marker, not a numbered Stage checkpoint. The former Dec. 5 marker is preserved at [RESUME-2026-12-05-ARCHIVE.md](RESUME-2026-12-05-ARCHIVE.md).

## Current main inventory

- Canonical file: [`incidents.json`](incidents.json)
- 255 incident records
- 610 final documented deaths
- 777 source records
- 332 revision records
- Latest incident date: Dec. 14, 2026
- Provisional public minimum: ≥560 through Dec. 14, 2026, as recorded on the [Method page](../method/index.html).
- Raw ledger-minus-public arithmetic difference: 50 (610 − 560). This is not a list of 50 individually identified missing deaths.

## Dec. 14 reconciliation — Stage 366

- The Dnipro electric-locomotive attack killed one woman and injured two other women. Hanzha's 09:06 post is [here](https://t.me/dnipropetrovskaODA/33983). The death was already included in the public minimum of 557. The ledger entry is a backfill, not another public addition.
- Filashkin's 10:16 update reported three deaths in Donetsk region on Dec. 13: two in Yasnohirka and one in Kramatorsk. [Official source](https://t.me/VadymFilashkin/20079). These raise the public minimum from 557 to 560.
- The three incidents add four documented deaths to the ledger, bringing it from 252 records / 606 deaths to 255 / 610. Sources rise from 774 to 777 and revisions from 329 to 332.
- The Method page, README, incident CSV, daily totals, and this resume marker have been updated in the same commit.
- See [Stage 366](STAGE-366-CHECKPOINT.md) for the complete evidence and accounting note.

## Do not conflate these datasets

- The public running minimum is 560 through Dec. 14. It is a selected-incident minimum, not a complete national count.
- The incident ledger is 610 documented deaths across 255 records. It includes entries whose historical public-minimum membership is indeterminate or excluded, and therefore is not the dashboard total.
- The 50-death arithmetic difference is a net comparison between datasets with different membership. It does not identify 50 specific people.
- The v1.0.3 review release is immutable and pinned to 241 incidents / 567 deaths / 751 sources / 318 revisions. It is not the current main ledger.
- PR #196 remains a conflicting draft. Do not merge or force-push it until the divergent records are reconciled.

## Validation

Run:
```bash
python3 scripts/validate_fatality_ledger.py
python3 scripts/export_fatality_ledger.py --check
python3 scripts/check_chronology.py
```
Then verify the corresponding GitHub Actions checks and Pages deployment. Do not describe the Method page as live until the Pages deployment succeeds.

## Next work

1. Continue the PR #196 divergence review without merging or force-pushing.
2. Continue the chronology-to-ledger crosswalk and historical-inclusion review.
3. Keep v1.0.3 immutable. Create a later derived snapshot only when the source and public-inclusion records are ready.
4. Preserve the distinction between final incident toll, public-minimum contribution and historical inclusion in every later update.
