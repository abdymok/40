# Stage 360 — Nov. 27 exact dashboard-transition crosswalk

Date: 8 December 2026  
Repository: `abdymok/40`  
Working branch: `fatality-chronology-crosswalk-2026-12-08`  
Pull request: #196 (draft, not deployed)

## Result

Extracted and reconciled nine exact Git-history changes to the civilian-deaths dashboard value in `articles/critical-infrastructure-damage.html` on Nov. 27.

- 9 transitions
- Net increase: +8
- Displayed minimum: 427 → 435
- Cumulative transition review: 102 of 139
- Every row retains the full dashboard commit SHA and UTC timestamp.
- The three deferred Nov. 26-effective contributions from Stage 359 are now mapped.

The companion file is [STAGE-360-NOV27-TRANSITIONS.csv](STAGE-360-NOV27-TRANSITIONS.csv).

## Exact displayed sequence

| Snapshot date | Displayed transition | Change |
|---|---:|---:|
| Nov. 27 | 427 → 428 | +1 |
| Nov. 27 | 428 → 430 | +2 |
| Nov. 27 | 430 → 432 | +2 |
| Nov. 27 | 432 → 430 | -2 |
| Nov. 27 | 430 → 431 | +1 |
| Nov. 27 | 431 → 430 | -1 |
| Nov. 27 | 430 → 433 | +3 |
| Nov. 27 | 433 → 434 | +1 |
| Nov. 27 | 434 → 435 | +1 |
| **Total** | **427 → 435** | **+8** |

## Deferred contributions closed

1. The Nov. 26 Odesa-region overnight attack death is allocated to `UA-ODE-ODESA-REGION-2026-11-26-OVERNIGHT-ATTACK-REV-001` in 427 → 428.
2. The Nov. 24 Horodnia woodworking-enterprise death is allocated to `UA-CHE-HORODNIA-2026-11-24-WOODWORKING-ENTERPRISE-REV-001` in 430 → 432.
3. The Nov. 24 Kramatorsk off-duty rescuer death is allocated to `UA-DON-KRAMATORSK-2026-11-24-OFF-DUTY-RESCUER-REV-001` in the same 430 → 432 transition.

Both Horodnia and Kramatorsk ledger revisions have `ledger_effective_at: 2026-11-26`, despite the incident dates being Nov. 24 and the dashboard update being committed Nov. 27. Preserve those dates separately.

## Temporary additions and corrections

- 428 → 430 (+2) temporarily included the two-death Kupiansk entry later identified as a 2022 event, not a 2026 incident. The Nov. 27 correction 432 → 430 removes that historical misfiled entry. No 2026 incident record or bridge allocation is created for it.
- 430 → 431 (+1) temporarily counted the Salivonky death a second time. The 431 → 430 correction merges the Salivonky detail into the already-counted Nov. 22 Bila Tserkva district incident. Stage 359's original allocation remains the only count.
- These temporary changes and reversals are retained as exact Git-history transitions. They are not additional 2026 deaths and must not be added to the 472 dated incident-contribution sum.

## Further incident revisions

- 430 → 433 adds three later recoveries from the Nov. 22 Sloviansk residential-building strike, using `UA-DON-SLOVIANSK-2026-11-22-AIRSTRIKE-REV-002:+3`. This takes the incident from two deaths to five. Its later revision from five to ten, effective Dec. 2, belongs to a later dashboard transition and is not included here.
- 433 → 434 adds one death in the Nov. 27 overnight residential attack in Izium.
- 434 → 435 adds one death in the Nov. 26–27 jet-drone attack in Kryvyi Rih.

## Accounting safeguards

- The 45-death aggregate residual remains unallocated.
- Do not count the 2022 Kupiansk archive entry as a 2026 incident.
- Do not count the Salivonky death twice.
- Keep incident date, ledger effective date, dashboard snapshot date and Git commit timestamp distinct.
- No incident toll, revision value, public page, live total or `main` branch was changed in this stage. This stage adds only the exact transition crosswalk and checkpoint.

## Next action

Continue from the first dashboard-value change after 435, beginning Nov. 28. Trace the later Nov. 28 Sloviansk recovery update separately: the incident rises from five to ten, with five additional deaths entering the public minimum in the Dec. 2 reconciliation. Do not repeat the Nov. 21–27 source work.
