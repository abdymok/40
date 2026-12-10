# Reconciliation resume marker — 10 December 2026

This is the current handover for the `main` branch. It is a data-state marker, not a numbered Stage checkpoint. The former Dec. 5 marker is preserved at [RESUME-2026-12-05-ARCHIVE.md](RESUME-2026-12-05-ARCHIVE.md).

## Current main inventory

- Canonical file: [`incidents.json`](incidents.json)
- Current blob: `2befa1fca79c71587ea0bdd158d04c52bca4f345` ([data commit](https://github.com/abdymok/40/commit/853fe5f471ab36603bc0fd50f1ba59f5db91e178))
- 247 incident records
- 575 final documented deaths
- 761 source records
- 324 revision records
- Latest incident date: Dec. 9, 2026
- Provisional public minimum: 525 through Dec. 10, 2026, as recorded on the [Method page](../method/index.html).

The Dec. 8–10 additions are in the main-branch commits:
- [Vinnytsia civilian infrastructure attack, Dec. 8](https://github.com/abdymok/40/commit/e54a8a903a09d13fc25f6001282958cb3853ce24)
- [Dec. 9 fatality reconciliation and chronology advance](https://github.com/abdymok/40/commit/14d1bda0ef030a6af17670dd2dd69ca4a27bc55d)
- [Separate Dec. 8 Zaporizhia death from Dec. 9 Kanivske fatality](https://github.com/abdymok/40/commit/b99ebce311571b1c78c1d202fae6d3d90342616d)
- Dec. 9 Chernihiv shopping-centre fatality: see [Stage 364](STAGE-364-CHECKPOINT.md)
- Dec. 9 Sloviansk fatality reconciliation: see [Stage 365](STAGE-365-CHECKPOINT.md)

The Dec. 10 Sloviansk reconciliation and chronology update passed validation and deployed:
- [Validate fatality ledger — run 48500365438](https://github.com/abdymok/40/actions/runs/48500365438)
- [Chronology validation — run 48500489017](https://github.com/abdymok/40/actions/runs/48500489017)
- [GitHub Pages deployment — run 48500488799](https://github.com/abdymok/40/actions/runs/48500488799)
- [GitLab backup — run 48500489177](https://github.com/abdymok/40/actions/runs/48500489177)

## Do not conflate these datasets

- The v1.0.3 review release is immutable and pinned to 241 incidents / 567 deaths / 751 sources / 318 revisions. It is not the current main ledger. See [the fatality dataset crosswalk](../notes/FATALITY-DATASET-CROSSWALK-2026-12-10.md).
- The current main ledger is 247 / 575 / 761 / 324. The Dec. 9 Chernihiv fatality is documented in the ledger, but its historical public-minimum contribution remains indeterminate; the public minimum is 525 through Dec. 10.
- The public running minimum is a separate historical measure: 525 through Dec. 10.
- PR #196 is an open draft, conflicting with main. It contains two unresolved records / five deaths absent from main; main contains six later confirmed civilian records / eight deaths absent from the PR, including the Dec. 9 Chernihiv addition. The 241 shared IDs have matching death values. Do not merge or force-push. The eight-record divergence is documented in the crosswalk note.

## Dec. 10 update — Stages 364–365

The Chernihiv shopping-centre death reported by Reuters has been added as a separate Dec. 9 incident. The National Police's 20:15 update is recorded as earlier incident corroboration, not as the source of the death count. The exact Bryzhynskyi Telegram post is still unrecovered. `evidence_classification` is `media_reported`: Reuters supports the death, while the earlier National Police item supports attack identity, date and location and documents injuries and damage only. `ledger_effective_at` is null because historical public-minimum membership is unresolved. The public minimum is now 525 through Dec. 10; the raw ledger-minus-public difference remains 50. The two older closed indeterminate cases remain closed, and Chernihiv is one new open membership question.

## Stage 365 — Sloviansk, Dec. 9 deaths


The Dec. 10 Sloviansk update reports two deaths in the city over the preceding day. One is matched to the Dec. 9 morning FAB-250 airstrikes on residential areas, which killed a 48-year-old woman according to Sloviansk City Military Administration head Vadym Liakh, as reported by Ukrinform. The second is represented as a one-person citywide residual. The Donetsk Regional Military Administration's Dec. 10, 09:33 post supports the two-person total but does not identify the residual's site or attack. No police or prosecutor incident-level report identifying that residual was located in this pass. The residual is not assigned to the known FAB-250 strike or any damaged building. Both deaths are included in the provisional public minimum on Dec. 10, raising it from 523 through Dec. 9 to 525 through Dec. 10. The ledger now contains 247 incident records, 575 documented deaths, 761 sources and 324 revisions. The arithmetic difference remains 50. The Chernihiv historical-membership question remains open and unchanged.



## Downstream Ladder refresh — completed

- Register PR [#97](https://github.com/abdymok/ukraine-war-register/pull/97) merged as [ed8a595](https://github.com/abdymok/ukraine-war-register/commit/ed8a595586cc46d343fd9218d5d492873ef8dd0b). The observation and place-register validator passed in [run 48501023115](https://github.com/abdymok/ukraine-war-register/actions/runs/48501023115).
- Ladder PR [#6](https://github.com/abdymok/the-ladder/pull/6) merged as [7e95543](https://github.com/abdymok/the-ladder/commit/7e955434f582e7b3a184843b0836255c581962eb). Pages deployment succeeded in [run 48501416738](https://github.com/abdymok/the-ladder/actions/runs/48501416738).
- The three monthly exports, current fatality JSON and source inventory v1.3 in The Ladder are byte-identical to the canonical register files.
- Published URL unchanged: https://abdymok.github.io/the-ladder/?v=20261210f

## Next work

1. Reconcile the two PR #196-only unresolved records against current main and the available evidence. The PR has two records / five deaths absent from main; main has four records / six deaths absent from the PR. Keep all six divergent records explicit; do not net the counts.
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
