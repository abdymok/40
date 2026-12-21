# P1 initial-record P matching — Nov. 17–18 cohort

Date: 21 December 2026

## Scope

Read-only reconciliation of the Nov. 17–18 public checkpoint sequence from 333 to 360 against 18 initial incident records and two later toll revisions. The sequence is supported by Stages 48–49 and the P checkpoint inventory.

## Initial-record matches

| Incident | Event date | Entry D | Initial P | Checkpoint |
|---|---|---:|---:|---|
| Zaporizhia industrial-facility strike cluster | Nov. 17 | 1 | 1 | 333→334 |
| Kushuhum FPV strike on 70-year-old man | Nov. 16 | 1 | 1 | 334→336 |
| Kosmichny FPV strike on car | Nov. 16 | 1 | 1 | 334→336 |
| Kyiv Obolonsky non-residential strike | Nov. 17 | 2 | 2 | 338→340 |
| Vinnytsia parking-area strike | Nov. 17 | 1 | 1 | 340→341 |
| Mykolaiv port/industrial strike | Nov. 16 | 2 | 2 | 341→345 |
| Kramatorsk attack | Nov. 16 | 1 | 1 | 341→345 |
| Svitlovodsk food-processing strike | Nov. 16 | 1 | 1 | 341→345 |
| Dnipro second citywide death | Nov. 16 | 1 | 1 | 345→350 |
| Kherson water-utility operator | Nov. 16 | 1 | 1 | 345→350 |
| Doctor Yuriy Zimin delayed death | Oct. 6 | 1 | 1 | 345→350 |
| Chervona Khvylia drone attack | Nov. 17 | 2 | 2 | 345→350 |
| Odesa central strikes | Nov. 18 | 3 | 3 | 350→353 |
| Sloviansk attacks | Nov. 16 | 2 | 2 | 353→357 |
| Yasnohirka attack | Nov. 16 | 1 | 1 | 353→357 |
| Shabelkivka attack | Nov. 16 | 1 | 1 | 353→357 |
| Ploske drone attack | Nov. 17 | 1 | 1 | 358→359 |
| Kushuhum FPV attack | Nov. 18 | 1 | 1 | 359→360 |

**Result: 18 initial records, entry values D=24 and initial P=24.**

## Subsequent revisions

- Chernihiv enterprise strike: two scene deaths already included at 305→316; the third hospital death adds +1 at 336→337.
- Zaporizhia industrial-facility cluster: initial P=1 at 333→334; second death adds +1 at 337→338; final incident P=2.
- Odesa central strikes: initial three deaths add +3 at 350→353; fourth death adds +1 at 357→358; final incident P=4.

These three revision additions contribute P=3. The initial-record P=24 plus the three revision additions account for all +27 in 333→360.

## Checkpoint decomposition

- 333→334 (+1): first death in the Nov. 17 Zaporizhia industrial-facility attack.
- 334→336 (+2): Kushuhum Nov. 16 +1; Kosmichny Nov. 16 +1.
- 336→337 (+1): third Chernihiv victim died in hospital; event date Nov. 16.
- 337→338 (+1): second death in the separate Nov. 17 Zaporizhia industrial-facility cluster.
- 338→340 (+2): Kyiv Obolonsky district.
- 340→341 (+1): Vinnytsia parking area.
- 341→345 (+4): Mykolaiv +2, Kramatorsk +1, Svitlovodsk +1.
- 345→350 (+5): Dnipro second death +1, Kherson water-utility operator +1, doctor Zimin +1, Chervona Khvylia +2.
- 350→353 (+3): initial Odesa central-strike deaths.
- 353→357 (+4): Sloviansk +2, Yasnohirka +1, Shabelkivka +1.
- 357→358 (+1): fourth Odesa central-strike victim.
- 358→359 (+1): Ploske.
- 359→360 (+1): separate Nov. 18 Kushuhum FPV attack.

## Integrity

- No canonical incident, revision object, schema, effective date, D/A/P total, public chronology, dashboard, Ladder or Black Square was changed.
- Only the initial-record P review, revision-status register, this report/crosswalk and handoff notes were updated.
- Source ledger remains pinned to incidents.json blob da015629f6fa6bcf0eef056696ce48c92d430619.

## Next

Continue from Nov. 18 onward. Preserve later public checkpoint additions and any incident revisions separately; do not assume that an event date determines the public inclusion date.
