# Ukraine, 1 October to 20 December 2026: reported deaths and physical damage

Prepared 23 December 2026 from the ukraine@war chronology, fatality ledger and observation register.

Correction, 23 December 2026: the National Opera fatality is assigned to Kyiv city, and 107 Kyiv-city damage observations are assigned to Kyiv city rather than Kyiv region. Two Dec. 19 Ichnia damage observations (three houses and one lorry) have also been added. No fatality counts or source links were changed in this correction.

These are documented, reported records. They are not a complete account of what happened.

## Files

| File | One row is | Rows |
|---|---|---:|
| civilian-fatalities.csv | a fatal incident, or a separately reported residual toll | 288 |
| critical-infrastructure-damage.csv | one reported observation of physical damage | 881 |

Both are UTF-8 CSV and open in Excel, Google Sheets or Python. Multiple values in one cell are separated by " | ". "not stated" means no value was recorded from the available material.

## Deaths

A record is included when a death in the period is tied to an incident and at least one linked source. Injuries are excluded.

The 288 records hold 661 documented deaths. This is not a confirmed civilian death toll.

| civilian_status | Records | Deaths |
|---|---:|---:|
| civilian | 283 | 583 |
| mixed non combatant (Komyshuvakha, 2 November) | 1 | 72 |
| non combatant emergency personnel | 2 | 4 |
| non combatant security personnel | 1 | 1 |
| unresolved (Izium, 5 December) | 1 | 1 |

| Month | Records | Deaths |
|---|---:|---:|
| October | 75 | 221 |
| November | 136 | 289 |
| 1 to 20 December | 77 | 151 |

status: 277 records are "recorded", 10 are "check" (44 deaths) and 1 is "unresolved". "check" covers a toll that is disputed or separated from other tolls by count, or a record added at city level. 21 records rest on a single source.

## Physical damage

Only observations where the source reports physical damage are included. Reported targets, service effects, operational effects and context are left out.

A row is not a unique site. It can be a single building, an aggregate such as "seven private houses", or a national summary. Do not count rows as facilities.

| category | Approved | Held for review | Total |
|---|---:|---:|---:|
| critical infrastructure | 146 | 4 | 150 |
| private or unspecified vehicle | 136 | 6 | 142 |
| other physical damage | 563 | 26 | 589 |
| All | 845 | 36 | 881 |

"critical infrastructure" means assets in energy, water, heating, gas, fuel, communications, transport or healthcare, including public transport and ambulances. Private and unspecified vehicles are separated. Homes, schools, shops, industry and the rest are "other physical damage". The split is mechanical, from the recorded sector and asset. To analyse critical infrastructure, filter on category.

report_type marks 40 rows as follow-up reports, which may repeat earlier damage. Three rows that appear to repeat another row name it in possible_repeat_of. Nothing was merged. Other repeats may exist.

entry_date is the date of the chronology entry, not necessarily the date of the damage. region_basis shows where each region came from. 12 rows have no stated region, 22 no asset type and 124 no sector.

## Decisions made

- The period ends on 20 December. 21 December is left out.
- No duplicate death records were found clear enough to merge. Same-day, same-city records are separately attributed or marked "check".
- One death was added: Sloviansk, 7 December (ADD-2026-12-07-SLOVIANSK), from a review file already in the repository.
- Disputed tolls keep the ledger figure, with the other figure noted.
- Internal bookkeeping sentences were removed from death descriptions, and some place and name spellings were standardised. Evidence phrases are unchanged.

## Unresolved limitations

1. Coverage is incomplete. The repository's cross-check records that UN monitors reported at least 372 civilian deaths for October. The October records here total 221, including non-civilians.
2. No death records before 5 October. A project note names ten fatality leads for 1-4 October (ten deaths, two of them emergency or police personnel): Vesniane near Sloviansk and Marhanets (1 October), Darnytsky district of Kyiv, near Myronivka and Zolochiv (2 October), and Kharkiv, Kushuhum, Novostepnianske and Velykyi Burluk (4 October). The note gives nine places for the ten, and their source links were not found in the repository. None is counted. Two further leads, Pisky-Radkivsky and Nikopol, were already held.
3. No further records were found for 15, 18 October, 6 or 12 December. This does not mean nobody was killed. The Kirovohrad attack reported on 15 October is recorded on 14 October.
4. Three deaths in Chabany, once included in the running public total, have no ledger record and are not counted.
5. Seven chronology entries dated up to 20 December, added after the source snapshot, remain uncoded in the damage file. The Dec. 19 Ichnia entry is now represented by separate observations for three houses and one lorry.
6. 36 damage rows remain held for review.
7. Source links were not reopened for this release. Some point to a channel home page or may no longer load.
8. Attributed claims remain claims. Inclusion here does not verify them independently.

## Checks

Record IDs are unique, every row has a source URL, columns are consistent and the totals above match the files. The repository's fatality-ledger and observation validators passed. They test the repository's records, not these two CSVs or the truth of each report.
