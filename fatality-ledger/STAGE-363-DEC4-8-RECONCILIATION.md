# Stage 363 — Dec. 4–8 exact dashboard transition crosswalk

Date: 8 December 2026  
Repository: `abdymok/40`  
Working branch: `fatality-chronology-crosswalk-2026-12-08`  
Pull request: [#196](https://github.com/abdymok/40/pull/196), draft and not deployed

## Result

The final 14 dashboard-value transitions after the Stage 362 endpoint of 495 have been extracted and matched to the available incident and revision evidence.

- 14 transitions reviewed in this block.
- Starting displayed minimum: 495 through Dec. 3.
- Ending displayed minimum: 521 through Dec. 8 on current `main`.
- Positive increments: 31.
- Temporary reversals: -5.
- Net change: +26.
- Cumulative transition review: 139 of 139.

The companion CSV preserves each commit SHA, UTC author timestamp, snapshot date, ledger-effective date, old and new displayed values, signed change, and incident/revision allocation.

## Transition sequence

| # | Commit date (UTC) | Displayed change | Allocation |
|---:|---|---:|---|
| 1 | Dec. 4 | 495 → 499 (+4) | Unsupported temporary Kyiv four-death entry |
| 2 | Dec. 4 | 499 → 500 (+1) | Nov. 27 Malyn fatality, added late |
| 3 | Dec. 5 | 500 → 502 (+2) | Dec. 4 Kyiv evening ballistic attack |
| 4 | Dec. 5 | 502 → 498 (-4) | Withdrawal of unsupported Kyiv entry in row 1 |
| 5 | Dec. 5 | 498 → 500 (+2) | Merefa |
| 6 | Dec. 5 | 500 → 501 (+1) | Khmelnytsky district |
| 7 | Dec. 5 | 501 → 507 (+6) | Zaporizhia Shevchenkivsky district (+4) and Balabyne (+2) |
| 8 | Dec. 5 | 507 → 513 (+6) | Five incidents in Rivne, Kvasyliv, Kremenchuk, Shalyhyne and Sloviansk |
| 9 | Dec. 7 | 513 → 514 (+1) | Provisional Kryvyi Rih inclusion |
| 10 | Dec. 7 | 514 → 513 (-1) | Withdrawal pending ledger reconciliation |
| 11 | Dec. 7 | 513 → 516 (+3) | Final Kryvyi Rih (+1) and Izium (+2) inclusion |
| 12 | Dec. 7 | 516 → 517 (+1) | Naftogaz employee in Kharkiv region |
| 13 | Dec. 8 | 517 → 518 (+1) | Donetsk regional report, no matching ledger record yet |
| 14 | Dec. 8 | 518 → 521 (+3) | Vinnytsia civilian-infrastructure attack |

## Corrections and duplicate safeguards

### Unsupported Dec. 4 Kyiv four-death entry

Commit `a9976c3d` temporarily raised the dashboard by four. Stage 336 established that the cited KMVA posts were from Aug. 28, 2025, not Dec. 4, 2026. No distinct Dec. 4 event was established. Commit `f73cd696` withdrew the four deaths. The +4 and -4 are both retained as historical dashboard transitions and net to zero. No canonical incident or revision ID is assigned.

### Kryvyi Rih provisional addition

Commit `d5702f85` temporarily included one man killed in Kryvyi Rih before ledger reconciliation. Commit `47fb1414` withdrew that provisional inclusion. Commit `394d093b` later included the same death with the two Izium deaths after reconciliation. The +1, -1 and final +1 are separate historical transitions, not three deaths.

### Izium repeat reporting

The two women killed in Izium on Dec. 7 were included in the Dec. 7 dashboard transition. Their repetition in Dec. 8 reporting is not a further addition.

### Dec. 8 Donetsk regional report

The Dec. 8 Donetsk Regional Military Administration report added one death to the public minimum. It reports one person killed and two injured in Sloviansk and Raihorodok. No corresponding incident record was present in either the working-branch or current-main `incidents.json` snapshot when this crosswalk was checked. The +1 is explicitly unallocated. It is not assigned to the 45-death aggregate residual.

### Dec. 8 Vinnytsia report

The Vinnytsia Regional Military Administration reported three people killed in an attack on a civilian infrastructure facility on the outskirts of Vinnytsia. Main contains incident `UA-VIN-VINNYTSIA-2026-12-08-CIVILIAN-INFRASTRUCTURE-ATTACK` and revision `UA-VIN-VINNYTSIA-2026-12-08-CIVILIAN-INFRASTRUCTURE-ATTACK-REV-001`. That record was not present in the PR branch ledger snapshot. The transition is linked to the exact main revision but is not copied into the branch ledger here. Leave synchronization for the later PR conflict review.

## Scope and preservation

- The 45-death aggregate residual remains unallocated. It is distinct from the 49-death historical arithmetic bridge and the six unresolved-scope deaths.
- No public chronology, incident toll, ledger file, dashboard or `main` branch was changed by this stage. Only audit artifacts on the existing PR branch are intended.
- PR #196 remains open, draft, conflicting with the advancing `main` branch and not deployed. Do not merge, rebase destructively or force-push.
- The working branch's chronology still shows 517 through Dec. 7. Current `main` reaches 521 through Dec. 8 after the Donetsk (+1) and Vinnytsia (+3) updates. This divergence is recorded, not silently synchronized.
- The 14-row CSV was checked for unique SHAs, a continuous 495 → 521 value chain, and a net +26. Incident/revision IDs are exact where present. The unsupported Kyiv entry and the Donetsk report remain explicitly unallocated.

## Consolidated-file limitation

The block review is now complete at 139 of 139 transitions. A single consolidated 139-row CSV is not yet present. The first 24 transitions through Nov. 9 are recorded in Stage 353 as prior-session work, but their exact row-level CSV is not in the tracked repository tree. Do not fabricate those rows. Recover the original 24-row artifact or exact commit-level notes before producing a single-file export.

## Next step

Recover the exact 24 Nov. 2–9 transition rows from the prior-session work, then assemble the single 139-row CSV from those rows and the verified Stage 354–363 block files. Do not redo any of the 115 later transitions.
