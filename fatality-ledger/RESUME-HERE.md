# Reconciliation resume marker — 10 December 2026

This is the current handover for the `main` branch. It is a data-state marker, not a numbered Stage checkpoint. The former Dec. 5 marker is preserved at [RESUME-2026-12-05-ARCHIVE.md](RESUME-2026-12-05-ARCHIVE.md).

## Current main inventory

- Canonical file: [`incidents.json`](incidents.json)
- Current blob: `6de9d26f107bd5b7875af2a1ba3e7a7aa8f61c1d`
- 244 incident records
- 572 final documented deaths
- 757 source records
- 321 revision records
- Latest incident date: Dec. 9, 2026
- Provisional public minimum: 523 through Dec. 9, 2026, as recorded on the [Method page](../method/index.html).

The Dec. 8–9 additions are in the main-branch commits:
- [Vinnytsia civilian infrastructure attack, Dec. 8](https://github.com/abdymok/40/commit/e54a8a903a09d13fc25f6001282958cb3853ce24)
- [Dec. 9 fatality reconciliation and chronology advance](https://github.com/abdymok/40/commit/14d1bda0ef030a6af17670dd2dd69ca4a27bc55d)
- [Separate Dec. 8 Zaporizhia death from Dec. 9 Kanivske fatality](https://github.com/abdymok/40/commit/b99ebce311571b1c78c1d202fae6d3d90342616d)

The fatality-ledger validator passed on the last two ledger commits:
- [Run 48453357501](https://github.com/abdymok/40/actions/runs/48453357501)
- [Run 48453759740](https://github.com/abdymok/40/actions/runs/48453759740)

## Do not conflate these datasets

- The v1.0.3 review release is immutable and pinned to 241 incidents / 567 deaths / 751 sources / 318 revisions. It is not the current main ledger. See [the fatality dataset crosswalk](../notes/FATALITY-DATASET-CROSSWALK-2026-12-10.md).
- The current main ledger is 244 / 572 / 757 / 321.
- The public running minimum is a separate historical measure: 523 through Dec. 9.
- PR #196 is an open draft, conflicting with main. It contains two unresolved records absent from main; main contains three later confirmed civilian records absent from the PR. Do not merge or force-push. The exact five-record comparison is documented in the crosswalk note.

## Next work

1. Reconcile the two PR #196-only unresolved records against current main and the available evidence. Keep the five-record difference explicit; do not net the counts.
2. Review the chronology-to-ledger crosswalk against the current main incident IDs and Dec. 8–9 additions.
3. Decide whether to create a new dated derived public-inclusion snapshot from current main for the Ladder. Keep v1.0.3 unchanged.
4. Before changing ledger data, inspect the exact source and revision chain. Preserve final toll, public contribution and historical inclusion as separate measures.
5. Regenerate the CSV exports after any ledger edit. Run:
   ```bash
   python3 scripts/validate_fatality_ledger.py
   python3 scripts/export_fatality_ledger.py --check
   python3 scripts/check_chronology.py
   ```
   Then verify the corresponding GitHub Actions checks and any deployment.

## Re-entry rule

Start with this file, then read [the Dec. 10 fatality dataset crosswalk](../notes/FATALITY-DATASET-CROSSWALK-2026-12-10.md) and [PR #196](https://github.com/abdymok/40/pull/196). Do not use the superseded Dec. 5 inventory in the archived resume marker or the historical sections of the README as current figures.
