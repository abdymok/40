# Public-to-ledger reconciliation — Dec. 2, 2026

**Status:** Audit checkpoint. No incident records, public totals or effective dates changed.  
**Public method-page minimum:** 470 through Dec. 2, 2026.  
**Current incident ledger:** 196 records, 498 source records, 483 final documented deaths.  
**Net arithmetic difference:** 13.

## Finding

The 13-death difference is not a reconciled list of 13 incidents. It is only the difference between two aggregate figures.

At the Nov. 27 checkpoint, the ledger contained 473 final documented deaths and the public minimum was 427, a difference of 46. Since then:

- The public minimum increased by 43, from 427 to 470.
- The ledger increased by 10, from 473 to 483, through five new incident records.
- No existing incident's final `documented_deaths` value changed.
- The net difference therefore narrowed by 33, from 46 to 13.

The arithmetic is exact:

`(473 - 427) + 10 - 43 = 13`

But this does not prove that the same 33 deaths were transferred from the ledger into the public count. A source-to-record comparison found 33 deaths in the public additions from 427 to 470 for which no distinct incident-level match was located in the current ledger. Some could be embedded in broader ledger records, which must be checked before creating new entries. The current 13 therefore masks possible differences in both directions.

## Public additions without a distinct ledger match

The method page records the following additions after the 427 baseline. These sum to 33 deaths. At the time of this audit, no distinct incident-level record or matching final-toll revision was found for them in `incidents.json`.

| Date / incident | Public addition | Ledger comparison |
|---|---:|---|
| Nov. 26, Odesa region: 70-year-old man killed in an attack | 1 | No distinct matching record found |
| Nov. 24, Horodnia: man killed at a woodworking enterprise | 1 | No distinct matching record found |
| Nov. 24, Kramatorsk: off-duty rescuer killed | 1 | No distinct matching record found |
| Nov. 22, Sloviansk residential-building strike: later recoveries | 3 | Existing record remains at 2; no revision for the additional three |
| Nov. 27, Izium: woman killed in overnight attack | 1 | No distinct matching record found |
| Nov. 26–27, Kryvyi Rih: one person killed in drone attacks | 1 | Existing Kryvyi Rih record is the separate Nov. 20 strike |
| Nov. 27, Nizhyn enterprise strike | 7 | No distinct matching record found |
| Nov. 27, Chernihiv: man who later died in hospital | 1 | No distinct matching record found |
| Nov. 28, Kyiv: separate deaths in Solomiansky and Sviatoshynsky districts | 2 | No distinct matching records found |
| Nov. 27, Krasnopillia community, Sumy region | 1 | No distinct matching record found |
| Nov. 29, Zaporizhia: overnight residential strike | 1 | No distinct matching record found |
| Nov. 29, Odesa: overnight residential strike | 1 | No distinct matching record found |
| Nov. 29, Vinnytsia region: two people killed | 2 | No distinct matching records found |
| Nov. 29, Kramatorsk: woman killed in shop strike | 1 | No distinct matching record found |
| Nov. 30, Chuhuiv: enterprise strike | 1 | No distinct matching record found |
| Nov. 30, Krasnotorka: three civilians killed in a car | 3 | No distinct matching record found |
| Dec. 1, Kyiv: morning attack, final toll five | 5 | No distinct matching record or revision found |
| **Total without a distinct ledger match** | **33** | |

The incident details and source links for these public additions are in the [published method page's running fatality reconciliation](https://abdymok.github.io/40/method/#fatality-reconciliation). "No distinct matching record" is deliberately narrower than "definitely absent": an existing aggregate record could contain one or more of these deaths. That possibility has not yet been ruled out.

## Public additions matched to new ledger records

The other 10 deaths in the 427→470 public increase correspond to five records added to the ledger after the Nov. 27 snapshot:

| Incident | Deaths |
|---|---:|
| Dnipro, Nov. 29, Polia Avenue apartment strike | 1 |
| Kherson, Dec. 1, Korabelny district drone strike | 1 |
| Dnipro, Dec. 2, office-building strike | 1 |
| Nikopol district, Dec. 2, drone attacks | 1 |
| Kharkiv, Dec. 2, bus-station strike | 6 |
| **Total** | **10** |

These records are present in the current `incidents.json`. Their combined final toll is 10. The Kharkiv record preserves the initial three-death report as a superseded interim toll and the final six-death toll; it does not add the first three twice.

## What this establishes — and what it does not

1. The current 13 is a net aggregate difference, not a list of 13 cases.
2. The public count has 33 deaths added since Nov. 27 for which this pass found no distinct ledger record.
3. The five new ledger records account for the other 10 public additions.
4. Some of the 33 may be represented in broader ledger records. The audit has not yet tested every possible aggregate overlap.
5. The ledger also contains documented deaths whose inclusion in the public running subtotal is unresolved or explicitly excluded. The historical-inclusion queue and stage checkpoints retain those findings.
6. No death should be added, removed, or assigned an effective date solely to make 483 equal 470.

## Public-facing disposition

The published method page now carries an explicit warning beside the running reconciliation: 470 is the dated public minimum, 483 is the sum of final tolls in the 196-record ledger, and the two figures are not interchangeable. The 13 is a net difference only. Neither figure has been adjusted to force agreement. The public CSV remains withheld until the record-level scope and public subtotal can be reconciled or the CSV is deliberately defined as a separate ledger dataset with its own clearly labelled total and no claim that it reproduces the dashboard.

## Next audit steps

1. For each of the 33 rows above, inspect all candidate ledger records and their source notes for possible aggregate coverage or duplicate representation.
2. Add a separate incident record or count revision only where the existing ledger does not already represent the death and the source trail supports the incident identity, date, place and final toll.
3. Reconcile the ledger-only records against the dated public method history, retaining unresolved and established-exclusion classifications.
4. Recalculate the difference only after those two directions have been checked independently.
5. Generate the public CSV only after the public-to-ledger comparison is reproducible and the README, method page and CSV state the same scope.

**No CSV is generated at this stage. No public subtotal or incident death toll is changed.**
