# Stage 358 — existing Nov. 21–26 reconciliation adopted

Date: 8 December 2026
Repository: `abdymok/40`
Working branch: `fatality-chronology-crosswalk-2026-12-08`
Pull request: #196 (draft, not deployed)

## Purpose

This checkpoint integrates the already-saved source reconciliation for 21–26 Nov. It prevents the next pass from repeating the Dymer, Nikopol, Sloviansk and other source work. It does not claim that the missing 139-row Git-history transition artifact has been reconstructed.

## Authoritative existing work

Read these files before continuing:

- `NOV21-23-BASELINE-GAP.md`
- `NOV22-23-RECONCILIATION.md`
- `NOV23-26-RECONCILIATION.md`
- `UNRESOLVED-NIKOPOL-2026-11-23.md`
- `public-minimum-bridge-2026-12-08.csv`
- `HISTORICAL-INCLUSION-QUEUE.md`

The first three are existing source-level subtotal reconciliations. The Nikopol note resolves the two Nov. 23 deaths into two distinct victim-specific records. Do not redo those source searches unless new evidence appears.

## Correct method-page sequence, 21–26 Nov.

The method page and the existing reconciliation files support this sequence:

| Date | Running minimum | Increment | Incident group |
|---|---:|---:|---|
| Through 20 Nov. | 372 | — | Stage 357 end point |
| 21 Nov. | 372→374 | +2 | Kryvyi Rih |
| 21 Nov. | 374→377 | +3 | Nikopol district (+1) and Zaporizhia region (+2) |
| 22 Nov. | 377→378 | +1 | First Dymer death |
| 22 Nov. | 378→379 | +1 | Second Dymer death |
| 22 Nov. | 379→391 | +12 | Five further Dymer deaths, Vyshneve (+3), Bila Tserkva district (+1), Dnipro (+1), Novoslobidska (+1), Zaporizhia enterprise (+1) |
| 23 Nov. | 391→395 | +4 | Dymer toll 7→11 |
| 23 Nov. | 395→398 | +3 | Sloviansk (+2) and Stepaniivka (+1) |
| 23 Nov. | 398→401 | +3 | Zaporizhia non-operating private clinic |
| 23 Nov. | 401→403 | +2 | Two separate Nikopol-city deaths |
| 23 Nov. | 403→405 | +2 | Kramatorsk civilian evacuation vehicle |
| 24–26 Nov. | 405→421 | +16 | The incident sequence itemized in `NOV23-26-RECONCILIATION.md` |

The 21–23 Nov. sequence totals +33 from 372 to405. The 24–26 Nov. sequence in the existing Stage 6 note adds another +16, reaching 421.

## Important change-log correction already established

The chronology page's older change-log arithmetic is stale in this period. The methodology history corrected the Nov. 22 subtotal from 390 to391 in commit `1a24eec76281`, adding the separately documented Zaporizhia enterprise worker (+1). The method page therefore uses 379→391, not 379→390.

The later Dymer recovery steps must use the corrected 391 baseline:

- Dymer 7→9: 391→393 (+2)
- Dymer 9→11: 393→395 (+2)

The old 392→394 line is one low at both ends. It is a stale cumulative-baseline error, not a separate incident. Do not use the stale change-log values to allocate deaths, and do not edit the public change log until the complete source reconciliation is ready for a synchronized update.

## Incident boundaries and decisions already resolved

- The 379 baseline includes the first two Dymer deaths. The Nov. 22 addition from two to seven is +5, not +7.
- The Nov. 22 Vyshneve final toll is three, supported by the Nov. 22 20:44 Ukrainska Pravda report. Earlier one- and two-death reports are interim updates, not separate incidents.
- The Zaporizhia enterprise worker is a separate +1 and is included in the corrected 379→391 methodology subtotal.
- The two Nov. 23 Nikopol deaths are two separate incidents: a 45-year-old woman killed in a heavy-artillery shoreline attack and a 62-year-old woman killed in a separate attack. Their split into two ledger records does not change the +2 subtotal.
- The Kramatorsk evacuation vehicle had two civilian deaths. It is a separate +2 incident.
- Dymer's 79-year-old woman rescued alive on 23 Nov. died in hospital on 24 Nov. She is a separate +1 on 24 Nov., making 12 deaths for the Dymer incident overall. Do not add her to the 23 Nov. recovery-operation subtotal.
- The 23 Nov. Sloviansk/Stepaniivka +3, Zaporizhia clinic +3, Nikopol +2 and Kramatorsk vehicle +2 are separate groups as documented in the method page.

## Bridge and scope invariants

The current bridge file was independently read and parsed during this resumption:

- 216 incident-contribution rows.
- Sum of `public_minimum_contribution`: 472.
- One additional aggregate residual row: 45. This is not 45 identified deaths or incidents and remains unallocated.
- 203 incident contributions equal the final incident toll, 12 are lower than final toll, and one is a preliminary overhang (Kharkiv market: public contribution 3, final documented toll 2).
- The 12 lower contributions account for 55 additional final deaths; the overhang reduces the net final-minus-public difference to54.
- The 45 residual is distinct from the 49-death historical bridge and the six unresolved-scope deaths. Do not conflate these figures.

The historical-inclusion register records zero active investigations and two formally closed indeterminate cases: the Oct. 8 Kyiv morning death (+1) and the Nov. 12 Bilenke death (+1). Do not reopen either without new direct evidence.

## What is not yet complete

The 139-row November–December dashboard-transition candidate file from the interrupted session is still not present in the tracked repository tree. The method page provides source-level incident paragraphs and cumulative subtotals, but it is not itself the complete 139-row Git-commit transition file.

The 69 transitions reviewed through 20 Nov. remain the current commit-level count:

- 24 through 9 Nov. (reported completed in the interrupted session)
- 15 in Stage 354 (10–13 Nov.)
- 16 in Stage 355 (14–17 Nov.)
- seven in Stage 356 (18 Nov.)
- seven in Stage 357 (19–20 Nov.)

The existing Nov. 21–26 source reconciliation is adopted as prior completed work, but do not add to the 139-transition reviewed count until the exact commit-level transition rows are extracted and linked.

## Immediate next action

Locate or reconstruct the full 139-row dashboard transition artifact from the Git history. Continue from the Nov. 21 transition sequence using the method page and bridge file as the allocation references. Preserve each transition's commit SHA, commit timestamp, old/new displayed values, sign, snapshot date, and linked bridge incident IDs. Keep stale change-log values and corrections explicit. Do not force the 45-death aggregate residual into incident allocations.

No live page, public total, `main`, or original October history was changed.
