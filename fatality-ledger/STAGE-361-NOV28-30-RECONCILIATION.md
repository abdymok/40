# Stage 361 — Nov. 28–30 exact dashboard-transition crosswalk

Date: 8 December 2026  
Repository: `abdymok/40`  
Working branch: `fatality-chronology-crosswalk-2026-12-08`  
Pull request: #196 (draft, not deployed)

## Result

Extracted and reconciled seven exact Git-history changes to the civilian-deaths dashboard value in `articles/critical-infrastructure-damage.html`, from the first change after the Nov. 27 minimum of 435 through the Nov. 30 minimum of 456.

- 7 transitions
- Net increase: +21
- Displayed minimum: 435 → 456
- Cumulative transition review: 109 of 139
- All seven transitions have exact full SHAs, UTC timestamps and ledger revision allocations.

The companion file is [STAGE-361-NOV28-30-TRANSITIONS.csv](STAGE-361-NOV28-30-TRANSITIONS.csv).

## Exact displayed sequence

| Snapshot date | Displayed transition | Change |
|---|---:|---:|
| Nov. 28 | 435 → 437 | +2 |
| Nov. 29 | 437 → 445 | +8 |
| Nov. 29 | 445 → 447 | +2 |
| Nov. 30 | 447 → 448 | +1 |
| Nov. 30 | 448 → 450 | +2 |
| Nov. 30 | 450 → 451 | +1 |
| Nov. 30 | 451 → 456 | +5 |
| **Total** | **435 → 456** | **+21** |

## Incident allocations

- Nov. 28 Kyiv drone attack: two separate deaths, one in Solomiansky district and one in Sviatoshynsky district (+2).
- Nov. 27 Nizhyn enterprise strike: seven deaths, with the final toll confirmed Nov. 28 (+7).
- Nov. 27 Chernihiv enterprise strike: one delayed hospital death, reported Nov. 28 (+1). This is separate from Nizhyn.
- Nov. 29 overnight attacks: one death in Zaporizhia and one in Odesa (+2).
- Nov. 29 Dnipro high-rise strike: one death (+1).
- Nov. 29 Vinnytsia-region attack: one man and one woman killed (+2). These are distinct from the earlier Nov. 10 and Nov. 17 Vinnytsia incidents.
- Nov. 30 Chuhuiv enterprise strike: one death (+1).
- Final +5 reconciliation: one Nov. 27 Krasnopillia death, one Nov. 29 Kramatorsk shop death and three Nov. 30 Krasnotorka deaths.

The three incidents in the final +5 transition have different event dates and ledger-effective dates. Preserve those distinctions in any subsequent aggregation.

## Sloviansk follow-up held for the later stage

The Nov. 28 recovery operation at the Nov. 22 Sloviansk strike ultimately raised that incident from five to ten deaths. The additional five deaths were not included in the Nov. 28 dashboard transition to 437. They enter the public minimum in the later Dec. 2 reconciliation and must be mapped to their own exact dashboard commit in the next stage. Do not add them to Stage 361.

## Accounting safeguards

- The 45-death aggregate residual remains unallocated.
- No deaths are inferred from injury or missing-person reports.
- The Nizhyn and Chernihiv enterprise deaths are separate incidents.
- The Nov. 29 Zaporizhia and Odesa deaths are separate incidents.
- The two Vinnytsia deaths are not merged with earlier Vinnytsia incidents.
- No incident toll, revision value, public page, live total or `main` branch was changed in this stage. This stage adds only the exact transition crosswalk and checkpoint.

## Next action

Continue from the first dashboard-value change after 456, beginning Dec. 1. In particular, trace the later Nov. 28 Sloviansk recovery update to the Dec. 2 dashboard commit and its five-death revision. Do not repeat the Nov. 28–30 incident research already represented in the ledger.
