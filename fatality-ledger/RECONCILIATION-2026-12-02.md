# Public-to-ledger reconciliation — Dec. 2, 2026

**Status:** Updated after reconciling the Nov. 22 Sloviansk strike's final ten-death toll. Five recoveries reported by Nov. 26 were already in the public subtotal; five further recoveries confirmed on Nov. 28 are added in the Dec. 2 reconciliation, matching the ledger's effective date. Separate Holosiivsky district and Zaporizhia incidents reported by the respective regional/city authorities at 17:09 and 17:10 on Dec. 2 add four further deaths.  
**Public method-page minimum:** 483 through Dec. 2, 2026.  
**Current incident ledger:** 201 records, 510 source records, 504 final documented deaths.  
**Net arithmetic difference:** 21.

## Finding

The 21-death difference is not a reconciled list of 21 incidents. It is only the difference between two aggregate figures.

At the Nov. 27 checkpoint, the ledger contained 473 final documented deaths and the public minimum was 427, a difference of 46. Since then:

- The public minimum increased by 56, from 427 to 483.
- The ledger increased by 31, from 473 to 504: 23 deaths across ten new incident records and an eight-death final-toll revision for the Nov. 22 Sloviansk strike.
- One existing incident's final `documented_deaths` value changed: Sloviansk, Nov. 22, from two to ten.
- The net difference therefore narrowed by 25, from 46 to 21.

The arithmetic is exact:

`(473 - 427) + 31 - 56 = 21`

A source-to-record comparison found 25 deaths in the public additions from 427 to 481 for which no distinct incident-level match was located in the current ledger. Some could be embedded in broader ledger records, which must be checked before creating new entries. The current 21 therefore masks possible differences in both directions.

## Public additions without a distinct ledger match

The method page records the following additions after the 427 baseline. These sum to 25 deaths. After matching the Sloviansk revision and the nine new records, no distinct incident-level record or matching final-toll revision was found for the remaining items in `incidents.json`.

| Date / incident | Public addition | Ledger comparison |
|---|---:|---|
| Nov. 26, Odesa region: 70-year-old man killed in an attack | 1 | No distinct matching record found |
| Nov. 24, Horodnia: man killed at a woodworking enterprise | 1 | No distinct matching record found |
| Nov. 24, Kramatorsk: off-duty rescuer killed | 1 | No distinct matching record found |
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
| **Total without a distinct ledger match** | **25** | |

The incident details and source links for these public additions are in the [published method page's running fatality reconciliation](https://abdymok.github.io/40/method/#fatality-reconciliation). "No distinct matching record" is deliberately narrower than "definitely absent": an existing aggregate record could contain one or more of these deaths. That possibility has not yet been ruled out.

## Public additions matched to new ledger records

The 31 matched deaths in the 427→483 public increase correspond to ten records added to the ledger after the Nov. 27 snapshot (23 deaths) and the final-toll revision to the existing Sloviansk record (eight deaths):

| Incident | Deaths |
|---|---:|
| Dnipro, Nov. 29, Polia Avenue apartment strike | 1 |
| Kherson, Dec. 1, Korabelny district drone strike | 1 |
| Kyiv, Dec. 1, combined missile and drone attack | 5 |
| Dnipro, Dec. 2, office-building strike | 1 |
| Nikopol district, Dec. 2, drone attacks | 1 |
| Kharkiv, Dec. 2, bus-station strike | 6 |
| Kyiv, Dec. 2, Sviatoshynsky residential-building strike | 1 |
| Kyiv, Dec. 2, Dniprovsky infrastructure UAV strike | 3 |
| Kyiv, Dec. 2, Holosiivsky roadway debris strike | 2 |
| Zaporizhia, Dec. 2, Russian attack | 2 |
| Sloviansk, Nov. 22, residential-building strike (2→10 final toll) | 8 |
| **Total** | **29** |

The ten new records are present in the current `incidents.json` and total 23 deaths. The Sloviansk record now carries its full final toll of ten, with the Nov. 26 and Nov. 28 revisions separately dated. Together these matched additions total 29. The Kharkiv record preserves the initial three-death report as a superseded interim toll and the final six-death toll; it does not add the first three twice.

## What this establishes — and what it does not

1. The current 21 is a net aggregate difference, not a list of 21 cases.
2. The public count has 25 deaths added since Nov. 27 for which this pass found no distinct ledger record.
3. The nine new ledger records account for 21 public additions, and the Sloviansk revision accounts for eight more.
4. Some of the 25 may be represented in broader ledger records. The audit has not yet tested every possible aggregate overlap.
5. The ledger also contains documented deaths whose inclusion in the public running subtotal is unresolved or explicitly excluded. The historical-inclusion queue and stage checkpoints retain those findings.
6. No death should be added, removed, or assigned an effective date solely to make 502 equal 481.

## Public-facing disposition

The published method page now carries an explicit warning beside the running reconciliation: 483 is the dated public minimum, 504 is the sum of final tolls in the 201-record ledger, and the two figures are not interchangeable. The 21 is a net difference only. Neither figure has been adjusted to force agreement. The incident-level CSV is a separate ledger export with its own clearly labelled total and does not reproduce the dashboard.

## Next audit steps

1. For each of the 25 rows above, inspect all candidate ledger records and their source notes for possible aggregate coverage or duplicate representation.
2. Add a separate incident record or count revision only where the existing ledger does not already represent the death and the source trail supports the incident identity, date, place and final toll.
3. Reconcile the ledger-only records against the dated public method history, retaining unresolved and established-exclusion classifications.
4. Recalculate the difference only after those two directions have been checked independently.
5. Keep the incident-level CSV as a deterministic export of the ledger, with the README and method page clearly distinguishing its total from the public running minimum.

**The incident-level CSV has been regenerated from `incidents.json`. The public subtotal is 481 through Dec. 2.**
