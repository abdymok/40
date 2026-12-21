# P1 initial-record P matching — Oct. 26–28 cohort

Date: 21 December 2026

## Scope and method

This read-only bridge matches eight initial incident records from the pinned canonical ledger snapshot to the dated public-minimum transitions reconstructed in Stage 100 and Stage 124. A match requires a named incident and compatible quantity in the contemporaneous update history; the legacy ledger_effective_at field is not treated as proof by itself.

## Results

| Incident | Event date | D | Historical P transition | P quantity matched | Evidence |
|---|---:|---:|---|---:|---|
| Pavlohrad DTEK miner | Oct. 26 | 1 | 138→141 | 1 | DTEK official statements; Stage 100 / 124 |
| Kramatorsk FPV attack | Oct. 26 | 1 | 137→138 | 1 | Filashkin post 18922; Donetsk NPU Oct. 27 report; Stage 100 / 124 |
| Sukhanivka FPV attack | Oct. 26 | 1 | 143→146 | 1 | Filashkin post 18922; Donetsk NPU Oct. 27 report; Stage 100 / 124 |
| Yasnohirka strikes | Oct. 26 | 1 | 138→141 | 1 | Kramatorsk CMA / Filashkin reporting via Ukrinform and Hromadske; Stage 100 / 124 |
| Kyiv attack | Oct. 26 | 1 | 141→142 | 1 | Klitschko post 7982; Reuters; Stage 100 / 124 |
| Iverske attack | Oct. 27 | 1 | 143→146 | 1 | Filashkin post 18922; Donetsk NPU Oct. 27 and Oct. 28 reports; Stage 100 / 124 |
| Novodonetske attack | Oct. 27 | 1 | 146→147 | 1 | Filashkin post 18948; Donetsk NPU Oct. 28 report; Stage 100 / 124 |
| Kharkiv Osnoviansky district drone strike | Oct. 28 | 1 | 147→148 | 1 | Terekhov post 4902; Ukrainska Pravda; Prosecutor/ArmyInform; Stage 100 / 124 |

**Result: eight documented deaths (D=8) have a source-backed historical public inclusion (P=8) across the listed transitions.** This is an incident-level match, not a claim that the entire transition is exhausted by these eight deaths.

## Aggregate transition composition

- 137→138 (+1): Kramatorsk Oct. 26 fatality.
- 138→141 (+3): Pavlohrad (+1), Yasnohirka (+1), and the separate Kherson minibus fatality (+1; incident date Oct. 25).
- 141→142 (+1): Kyiv Oct. 26 (+1).
- 143→146 (+3): Sukhanivka (+1), Iverske (+1), and the separate Kramatorsk Oct. 25 fatality (+1).
- 146→147 (+1): Novodonetske (+1).
- 147→148 (+1): Kharkiv Osnoviansky district (+1).

Other transitions in the same sequence remain distinct: 132→137 (+5) covers Nikopol district, the first two Lozova market deaths, Sumy region and Yarova; 142→143 (+1) is the sixth Nova Vodolaha death. Neither is assigned to these eight records.

## Date discipline and cautions

- Kramatorsk and Sukhanivka event dates are Oct. 26; direct regional/police reports are dated Oct. 27.
- Iverske occurred on Oct. 27; the Oct. 28 police report repeats the same death and is not a second fatality.
- Novodonetske occurred on Oct. 27 and was reported Oct. 28.
- Kharkiv occurred on Oct. 28; later Oct. 29 regional and Interfax reports corroborate the same fatality, not an additional death.
- The 138→141 and 143→146 aggregates each contain other incident contributions. This crosswalk attributes only the named portions.
- No inference is made from injuries or from D−P arithmetic.

## Integrity

- Source ledger remains pinned to incidents.json blob da015629f6fa6bcf0eef056696ce48c92d430619 (285 incidents / D=658 / 369 revisions).
- Report and CSV are audit artifacts only. No canonical incident, schema, revision object, effective date, scope classification, D/A/P total, export, dashboard, Ladder or Black Square was changed.

## Next

Continue initial-record P review from Oct. 29 onward. Keep the Oct. 14 and Oct. 16 historical subtotal overstatements, the 121→123 scope-change allocation, and the 421→518 aggregate carry-forward separate from this completed match.
