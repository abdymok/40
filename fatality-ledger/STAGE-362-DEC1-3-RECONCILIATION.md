# Stage 362 — Dec. 1–3 exact dashboard-transition crosswalk

Date: 8 December 2026  
Repository: `abdymok/40`  
Working branch: `fatality-chronology-crosswalk-2026-12-08`  
Pull request: #196 (draft, not deployed)

## Result

Extracted and reconciled 16 exact Git-history changes to the civilian-deaths dashboard value in `articles/critical-infrastructure-damage.html`, from the Dec. 1 minimum of 456 through the Dec. 3 minimum of 495.

- 16 transitions
- Net increase: +39
- Displayed minimum: 456 → 495
- Cumulative transition review: 125 of 139
- 14 candidate transitions remain after this stage.

The companion file is [STAGE-362-DEC1-3-TRANSITIONS.csv](STAGE-362-DEC1-3-TRANSITIONS.csv).

## Exact displayed sequence

| Snapshot date | Displayed transition | Change |
|---|---:|---:|
| Dec. 1 | 456 → 460 | +4 |
| Dec. 1 | 460 → 461 | +1 |
| Dec. 2 | 461 → 463 | +2 |
| Dec. 2 | 463 → 462 | -1 |
| Dec. 2 | 462 → 464 | +2 |
| Dec. 2 | 464 → 470 | +6 |
| Dec. 2 | 470 → 479 | +9 |
| Dec. 2 | 479 → 481 | +2 |
| Dec. 2 | 481 → 483 | +2 |
| Dec. 3 | 483 → 484 | +1 |
| Dec. 3 | 484 → 490 | +6 |
| Dec. 3 | 490 → 491 | +1 |
| Dec. 3 | 491 → 492 | +1 |
| Dec. 3 | 492 → 493 | +1 |
| Dec. 3 | 493 → 494 | +1 |
| Dec. 3 | 494 → 495 | +1 |
| **Total** | **456 → 495** | **+39** |

## Reconciled allocations

- Dec. 1 Kyiv combined attack: four deaths in the initial city-administration update, then the fifth death in Z's later report. These are successive public snapshots of one five-death incident. The final incident record stores five once; the separate unresolved four-death interim record is not counted as another incident.
- Dec. 1 Zaporizhia and Kherson: the initial +2 included one man killed in Zaporizhia and one woman killed in Kherson. Later neighbour testimony identified the Zaporizhia man as a serviceman home on leave. The -1 correction removes him from the civilian minimum; the Kherson woman's death remains.
- Dec. 2 Dnipropetrovsk: one death in Dnipro and one in Nikopol district. Both events began on Dec. 1, while the official report and ledger-effective date are Dec. 2.
- Dec. 2 Kharkiv: six deaths at the bus station. The interim three-death report is superseded, not a separate addition.
- Dec. 2 Kyiv and the Nov. 22 Sloviansk strike: the +9 transition includes five additional Sloviansk deaths after the Nov. 28 recovery operation, three deaths at the Dniprovsky infrastructure facility and one Sviatoshynsky hospital death.
- Dec. 2 Holosiivsky roadway: two deaths, distinct from the later district-level residual.
- Dec. 2 Zaporizhia: the initial two deaths at the Dniprovsky district building.
- Dec. 3: one death in Novooleksandrivka, separate from the Zaporizhia city incidents.
- Dec. 3 Oasis and Zaporizhia revisions: three initial Oasis deaths, two further deaths in the Dniprovsky building (two to four), and one death in the separate Oleksandrivsky district private-sector strike. The Oasis toll then rises from three to four.
- Dec. 3 Zaporizhia citywide update: one sixth death was added as a citywide residual. On Dec. 4 it was assigned to the Dniprovsky building by a later revision. That assignment is not a second death.
- Dec. 3 National Opera: one musician killed in the Dec. 2 attack, added to the public minimum on Dec. 3.
- Dec. 3 Holosiivsky: one additional district-level death beyond the two roadway victims, with the exact site unidentified.
- Dec. 3 Kyiv: the fifth death in the Dec. 3 citywide toll is a separate citywide residual. Its site and circumstances remain unidentified.

## The Sloviansk and Kyiv dashboard-summary discrepancy

The Dec. 2 16:17 update summary says the minimum moved from 475 to 479. The exact dashboard element in commit `0d1696e3974aec3eefb67c98e830964674eb0e9f` changes from 470 to 479. The transition is therefore recorded as +9, not +4. Its source update contains five further Sloviansk deaths and four Kyiv deaths (three at the Dniprovsky infrastructure facility and one Sviatoshynsky hospital death). No separate 470 → 475 dashboard-value commit was identified in the inspected file history. Preserve the discrepancy rather than inventing a transition or suppressing the five-death Sloviansk revision.

The Dec. 2 Kyiv citywide ninth death was already included in the public minimum but was represented in the incident ledger only later as a citywide residual. It does not create a separate new dashboard increment here. Do not add it a second time.

## Accounting safeguards

- The Zaporizhia serviceman is excluded from the civilian minimum after the Dec. 2 correction.
- The Dec. 2 Zaporizhia sixth death is a temporary citywide residual in this block and is later assigned to the Dniprovsky incident. Do not count it twice.
- The Dec. 2 Kyiv citywide residual was already in the public minimum before its ledger record was created. It is not a new increment in this crosswalk.
- The National Opera, Holosiivsky district residual and fifth Dec. 3 Kyiv death are three separate additions. Do not merge them.
- The 45-death aggregate residual remains unallocated.
- No incident toll, revision value, public page, live total or `main` branch was changed in this stage. This stage adds only the exact transition crosswalk and checkpoint.

## Next action

Continue from the first dashboard-value change after 495, beginning Dec. 4. Trace all remaining commits through Dec. 8 and finish the 139-row crosswalk. Do not repeat the Dec. 1–3 incident research already represented in the ledger.
