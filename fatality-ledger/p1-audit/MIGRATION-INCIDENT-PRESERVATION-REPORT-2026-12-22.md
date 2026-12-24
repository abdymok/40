# Migration incident-preservation report — 22 December 2026

Status: prepared, read-only, independent review pending. Comparison is between the migration-contract source snapshot and the later current-main source snapshot. It does not authorize migration or change canonical data.

## 1. Pinned comparison

| Snapshot | Commit | incidents.json blob | incident-ledger.csv blob | Incident rows | D |
|---|---|---|---|---:|---:|
| Migration-contract baseline | `813c45758ad3189427a41ec732064dcecc67ecba` | `f3a17c958a1265c94e7848706a2428b5197d1ac7` | `392fb40e260955c85e3c509472a0ee72895cdafd` | 286 | 659 |
| Current main | `e2b1390884c56db3f3708ede7a8ff8482d1af8f6` | `d3d14459599ef778f5c869629a47695444918567` | `6ae7bc4ba7110af650bd4f1d4d14dd75fb93fec9` | 291 | 666 |

File sizes from Git trees: baseline JSON 1,014,139 bytes / CSV 269,050 bytes; current JSON 1,027,660 bytes / CSV 272,935 bytes.

## 2. Incident identity reconciliation

- All 286 baseline incident IDs are present in current main.
- Removed baseline IDs: 0.
- Added incident IDs: 5.
- Existing incident records with any JSON field change: 0.
- Existing CSV rows with any field change: 0.
- Duplicate incident IDs: 0 in both snapshots.
- JSON and CSV row counts, incident-ID sets and documented-death sums agree at both snapshots.

The five additions are:

| Incident ID | Date | D |
|---|---|---:|
| `UA-ZAP-ZAPORIZHIA-2026-12-20-AIRSTRIKE-ARTUR-AVAGYAN` | 20 Dec | 1 |
| `UA-ZAP-ZAPORIZHIA-2026-12-21-VOZNESENIVSKY-TWO-KILLED` | 21 Dec | 2 |
| `UA-VIN-ZHMERYNKA-2026-12-21-DRONE-BOY-KILLED` | 21 Dec | 1 |
| `UA-DON-SLOVIANSK-2026-12-21-UTILITY-WORKERS-ATTACK` | 21 Dec | 2 |
| `UA-DON-YASHNOHIRKA-2026-12-21-FPV-WOMAN-KILLED` | 21 Dec | 1 |

These additions account for the D increase of seven (659→666). They are additive new incident identities; no existing baseline incident was rewritten.

## 3. Source and revision lineage reconciliation

| Measure | Baseline | Current main | Change |
|---|---:|---:|---:|
| Incident rows | 286 | 291 | +5 |
| Source rows / unique source IDs | 858 | 866 | +8 |
| Revision rows / unique revision IDs | 370 | 375 | +5 |
| Revision-to-source references | 744 | 752 | +8 |
| Duplicate source IDs | 0 | 0 | 0 |
| Duplicate revision IDs | 0 | 0 | 0 |
| Dangling revision-to-source references | 0 | 0 | 0 |

All current revision source references resolve to a source ID in the current incident graph. No source ID or revision ID is duplicated, either globally or within an incident. The eight added source IDs and five added revision IDs belong to the five new incidents listed above.

## 4. D/A/P separation

- D: 659 at baseline; 666 at current main, independently summed from both JSON and CSV.
- P: the historical export checkpoint is 608 and the migration-contract checkpoint is 609 through 20 December. Current main's Method page and chronology dashboard publish P=616 through 21 December. The proposal branch now contains a six-row 609→616 crosswalk and a 227-row 22 Dec P inventory: 609→610 is +1 (Artur Avagyan), and 610→616 is +6 across four 21 Dec incidents. Both transitions are `itemized_increment`; the disputed third Sloviansk utility worker contributes zero. The cumulative P610/P616 anchors remain partially reconciled because older P history has unresolved components; independent review is pending.
- A: NOT_COMPUTED. No accepted-contribution total is inferred from D or P.

The five new incidents do not automatically enter P. Their P treatment requires a separate checkpoint/evidence decision. No balancing adjustment or retroactive inference is applied.

## 5. Method and limits

The comparison uses exact incident IDs as identity keys and compares every JSON field and every CSV column for each shared ID. Source and revision IDs are collected across the entire embedded graph; duplicates and dangling revision-to-source references are counted explicitly. Both export representations are compared independently.

This is a two-snapshot preservation comparison, not a complete migration dry-run. It does not establish v2 target mapping, every source/revision semantic disposition, the ten-report package, production append-only storage, D/A/P operation non-mutation, rollback or release readiness. Independent review remains pending. The source pin must be refreshed to the exact then-current commit before any migration dry-run.


## Subsequent current-main P publication

The current-main Method page (blob `aaac4a8a8269c93cb730f60e3a2184deff1b7ed4`) publishes P=610 through 20 Dec and P=616 through 21 Dec. The chronology dashboard (blob `24f60d0031fa1c6bb9b1c5ba8393c8c10def19ec`) displays ≥616. The 21 Dec main-branch P inventory (blob `be635bd113f33b4ae7e4afb531ae60e9b518e506`) remains the 223-row predecessor through 608→609. The proposal branch now adds a 227-row 22 Dec inventory and six-row P609→P616 crosswalk; both increments are itemized and sum +7. The P610/P616 cumulative anchors remain partially reconciled due older P history, and independent review is pending. D=666 remains verified; A remains NOT_COMPUTED.


## P609→P616 itemized bridge

The proposal branch pins `P-609-616-CROSSWALK-2026-12-22.csv` (blob `b169e4ff3077fd411ce8324791512fb5eed7f7f1`), `P-CHECKPOINT-INVENTORY-2026-12-22.csv` (blob `2c5ce5b21e9a37f308099ca626c24d78a2e5a952`) and bridge note (blob `556c5f9bc32b9f6b0206731e64bcf8b480894fee`). The six crosswalk rows contain five accepted incident identities with +7 deaths and one excluded disputed third-worker component with zero contribution. This preserves the public P=616 publication while keeping the older cumulative P exceptions visible.


## 24 December current-main delta

Compare prior candidate source `5e7588083c34ae48831df5aaf4e765cb3e5ee69e` (291 incidents/D=666) with current main `1f923e6e9075feaae265ec09a99124bdf2578ceb` (307/D=697). All 291 prior incident IDs remain; 16 new incident IDs are additive. The 16 new records carry D=29; two additional deaths are count revisions to existing records, giving the total D increase of 31. Source references increase 866→903 (+37), revision rows 375→396 (+21). No duplicate incident/source/revision IDs were found. Current JSON and CSV sets and D totals agree. The 16 new incident IDs are listed in `MIGRATION-SOURCE-REFRESH-REPORT-2026-12-24.md`; the 37 new source rows are in `P1-V2-SOURCE-DELTA-2026-12-24.csv`.
