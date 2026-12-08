# Stage 359 — Nov. 21–26 exact dashboard-transition crosswalk

Date: 8 December 2026  
Repository: `abdymok/40`  
Working branch: `fatality-chronology-crosswalk-2026-12-08`  
Pull request: #196 (draft, not deployed)

## Result

Extracted and reconciled 24 exact Git-history changes to the civilian-deaths dashboard value in `articles/critical-infrastructure-damage.html`, from 21–26 November.

- 24 transitions
- Net increase: 55
- Displayed minimum: 372 → 427
- Cumulative transition review: 93 of 139
- Every row retains the full dashboard commit SHA and UTC timestamp.
- Every row is linked to one or more incident revision IDs. Split contributions and delayed inclusions are explicitly noted.

The companion file is [STAGE-359-NOV21-26-TRANSITIONS.csv](STAGE-359-NOV21-26-TRANSITIONS.csv).

## Exact displayed sequence

| Snapshot date | Displayed transition | Change |
|---|---:|---:|
| Nov. 21 | 372 → 374 | +2 |
| Nov. 21 | 374 → 377 | +3 |
| Nov. 22 | 377 → 378 | +1 |
| Nov. 22 | 378 → 379 | +1 |
| Nov. 22 | 379 → 389 | +10 |
| Nov. 22 | 389 → 390 | +1 |
| Nov. 23 | 390 → 392 | +2 |
| Nov. 23 | 392 → 394 | +2 |
| Nov. 23 | 394 → 397 | +3 |
| Nov. 23 | 397 → 400 | +3 |
| Nov. 23 | 400 → 402 | +2 |
| Nov. 24 | 402 → 403 | +1 |
| Nov. 24 | 403 → 405 | +2 |
| Nov. 24 | 405 → 407 | +2 |
| Nov. 24 | 407 → 408 | +1 |
| Nov. 24 | 408 → 409 | +1 |
| Nov. 25 | 409 → 410 | +1 |
| Nov. 25 | 410 → 412 | +2 |
| Nov. 25 | 412 → 415 | +3 |
| Nov. 25 | 415 → 416 | +1 |
| Nov. 26 | 416 → 418 | +2 |
| Nov. 26 | 418 → 421 | +3 |
| Nov. 26 | 421 → 426 | +5 |
| Nov. 26 | 426 → 427 | +1 |
| **Total** | **372 → 427** | **+55** |

## Reconciliation findings and safeguards

1. The Nov. 21 374 → 377 transition allocates one Nikopol-district death and two Zaporizhia-region deaths. Their current ledger revisions have `ledger_effective_at: 2026-11-22`, although the dashboard commit and displayed snapshot are dated Nov. 21. The CSV preserves both dates. Do not silently rewrite either timestamp.
2. The first two Dymer deaths are two separate dashboard transitions, 377 → 378 and 378 → 379. The ledger stores the two deaths in one `DYMER-REV-001` null-to-two revision. Each transition allocates +1 from that same revision, for two in total.
3. The 379 → 389 transition is +10: Dymer +4 (two already counted in the 379 baseline, then three further recoveries and a sixth body), Vyshneve +3, Bila Tserkva district +1, Dnipro +1 and Novoslobidska +1. The subsequent 389 → 390 is Dymer's seventh body. Do not count the first two Dymer deaths again.
4. The two following Dymer transitions, 390 → 392 and 392 → 394, are the 7 → 9 and 9 → 11 recovery increments. The method page's corrected Nov. 22 baseline is 391, while the chronology's displayed value remains one lower during these intermediate commits. The stale change-log line 392 → 394 is not a reliable substitute for the exact Git patch sequence.
5. The 402 → 403 dashboard change on Nov. 24 is the delayed public-dashboard catch-up for the Nov. 22 Zaporizhia enterprise worker (+1). The method page had already incorporated this death in its corrected Nov. 22 subtotal. Its ledger effective date is Nov. 22, while the dashboard commit is Nov. 24.
6. The two Nov. 23 Nikopol-city deaths are separate incident IDs. The two Nov. 24 Odesa-region deaths are also separate records and remain distinct from the morning Odesa-city attack.
7. The 421 → 426 +5 transition is allocated to Bylbasivka, near Maslii, the separate Nov. 26 Sloviansk strike, Komyshany and the 86-year-old Kharkiv woman. The later location correction identifies the woman as killed at a private house, not as a second university-strike victim. The Nov. 26 Odesa-region overnight death has a Nov. 26 ledger effective date but is not part of this +5 transition. Trace its public inclusion to a later dashboard commit.
8. The Nov. 24 Horodnia enterprise death and the Kramatorsk off-duty rescuer also have Nov. 26 ledger effective dates but are not represented in the 24 Nov. 21–26 displayed transitions. Trace their later dashboard inclusion separately. Do not confuse the Nov. 24 Horodnia enterprise incident with the distinct Nov. 25 Horodnia sawmill case, which remains excluded from the public minimum.
9. The 86-year-old Kharkiv woman is counted once. The later location correction does not create a second death at the university.
10. The 45-death aggregate residual remains unallocated. It is not an incident list and must not be distributed to make totals balance.

## Source and method

- Each transition was read from the exact commit patch for `articles/critical-infrastructure-damage.html`, checking the before/after `data-measure="civilian-deaths"` dashboard value.
- Incident and revision IDs were checked against the working branch's `fatality-ledger/incidents.json`.
- Public-minimum contribution assignments were checked against `public-minimum-bridge-2026-12-08.csv` and the existing Nov. 21–26 source reconciliations.
- The corrected method-page sequence and stale change-log differences remain documented in `NOV21-23-BASELINE-GAP.md`, `NOV22-23-RECONCILIATION.md` and `NOV23-26-RECONCILIATION.md`.

No incident toll, revision value, public page, live total or `main` branch was changed in this stage. This stage adds only the exact transition crosswalk and its checkpoint.

## Next action

Continue the Git-history extraction from the first dashboard-value change after 427, starting Nov. 27. Trace the three deferred Nov. 26-effective contributions (Kharkiv private-house death, Horodnia enterprise death and Kramatorsk off-duty rescuer) to their later dashboard commits. Keep the 45-death residual untouched.
