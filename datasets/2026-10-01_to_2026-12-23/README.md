# Ukraine, 1 October to 23 December 2026: reported deaths and physical damage

Prepared 23 December 2026 from the ukraine@war chronology, fatality ledger, observation register and source-linked updates published through 23 December.

Stage398 update: the fatality ledger and public release have been reconciled through Dec. 23. The public minimum rises from ≥634 to ≥640 (+6): one additional death in Zhmerynka, one each in Izium and Raihorodok, one in Tomakivka, one Kosmichny library employee in Zaporizhia, and the fifth death in Kyiv's Podilsky district. The Dec. 22 Zaporizhia six-death aggregate is not added separately; the Dec. 23 morning library-worker death is the single fatality in the later morning attack.

Correction, 23 December 2026: the National Opera fatality and 107 Kyiv-city damage observations are assigned to Kyiv city, not Kyiv region. The Dec. 19 Ichnia entry is represented by two additional damage observations (three houses and one lorry). The Bohdanivka fatality remains unresolved as to civilian status. The later Dec. 23 State Emergency Service update confirms two deaths in the Dec. 22 Kyiv attack; both are included under SOP section 101, with the second retained once as a citywide residual pending exact district-level attribution. The public minimum is now ≥640 through Dec. 23, revised from ≥634 by six additional civilian deaths: the second victim of the Dec. 21 Zhmerynka attack (a 52-year-old woman who died in hospital); one man killed in Izium; one man killed in Raihorodok; one woman killed in Tomakivka; one municipal library employee killed in a Dec. 23 FPV strike in Zaporizhia's Kosmichny district; and the fifth death in Kyiv's Podilsky district. The Podilsky toll was revised from the mayor's preliminary four to five by the Kyiv City Military Administration. The Dec. 22 Zaporizhia six-death aggregate is not added on top of the identified 55-year-old woman; the remaining five aggregate deaths remain outside the minimum pending victim-level status and overlap evidence. The later citywide seven-death update covers six deaths in the Dec. 22 evening attack and one in the Dec. 23 morning attack; the library-worker incident is counted once as that morning fatality. The Dec. 23 Zaporizhia release separately records three deaths in the Dniprovskyi-district residential strike and one 61-year-old man killed in a petrol-station FPV strike. The Oct. 1–10 opening dashboard baseline is approximate and incomplete. See [Stage 398](../../fatality-ledger/STAGE-398-DEC-23-FATALITY-RECONCILIATION.md) and [Stage 394](../../fatality-ledger/STAGE-394-PUBLIC-MINIMUM-RECONCILIATION-2026-12-23.md).

These are documented, reported records. They are not a complete account of what happened and are not an independently verified national census.

Kyiv city has a separate recap, calculated from the two release CSVs: [Kyiv city recap](../../articles/kyiv-city-recap-2026-12-23.html).

## Files

| File | One row is | Rows |
|---|---|---:|
| reported-fatalities.csv | a fatal incident or a separately reported residual toll | 307 |
| physical-damage-observations.csv | one reported observation of physical damage | 956 |

Both are UTF-8 CSV and open in Excel, Google Sheets or Python. Multiple values in one cell are separated by " | ". "not stated" means no value was recorded from the available material.

## Deaths

A record is included when a death in the period is tied to an incident and at least one linked source. Injuries are excluded.

The 307 records hold 697 documented deaths. Of these, 612 are classified as civilian in this dataset. This is a documented project total, not a complete or independently verified civilian death toll. Eight deaths remain unresolved as to civilian status in three records.

| civilian_status | Records | Deaths |
|---|---:|---:|
| civilian | 300 | 612 |
| mixed non combatant (Komyshuvakha, 2 November) | 1 | 72 |
| non combatant emergency personnel | 2 | 4 |
| non combatant security personnel | 1 | 1 |
| unresolved | 3 | 8 |

| Period by incident date | Records | Deaths |
|---|---:|---:|
| October | 75 | 221 |
| November | 136 | 289 |
| 1–20 December | 77 | 151 |
| 21 December | 6 | 11 |
| 22 December | 8 | 14 |
| 23 December | 5 | 11 |

Status: 292 records are "recorded", 12 are "check" and 3 are "unresolved". "check" covers disputed or unreconciled tolls and source-level discrepancies. 24 records in the full dataset rest on a single source, matching the `source_count` column in the CSV.

The December 21 Donetsk total now includes three Sloviansk municipal utility workers, two people in Bilenke and one in Yashnohirka, matching the National Police's six-death regional summary. The earlier two-death Sloviansk report is retained as a source revision, not counted as a separate incident. The December 22 Sloviansk utility-worker death is a separate incident.

The December 21 Dnipropetrovsk fatality in Nikopol is dated to the attack on Dec. 21, although it was reported on Dec. 22. The Bohdanivka death is retained as "check": the morning regional update reports one death during attacks beginning the previous evening, while later regional reporting does not explicitly reconcile that incident.

The six-death Zaporizhia toll for Dec. 22 is retained as an aggregate "check" record. The available reports do not identify all six victims individually or establish each person's status. Both deaths in the Dec. 22 Kyiv ballistic attack are classified as civilian under SOP section 101; the later DSNS two-person total is reconciled as two deaths, with the second retained as one citywide residual pending exact district-level attribution. The Dec. 23 Kyiv Podilsky district strike is a separate incident; the Kyiv City Military Administration later confirmed five deaths, revising the mayor's preliminary four. The Dec. 23 Zaporizhia release records three deaths in the Dniprovskyi-district residential strike and one separate death in an FPV-drone attack on a petrol station.

## Physical damage

Only observations where a source reports physical damage are included. Reported targets, service effects, operational effects and context are left out.

A row is not a unique site. It can be a single building, an aggregate such as "six private houses", or a multi-location summary. Do not count rows as facilities.

| category | Approved | Held for review | Total |
|---|---:|---:|---:|
| critical infrastructure | 148 | 9 | 157 |
| private or unspecified vehicle | 145 | 6 | 151 |
| other physical damage | 597 | 28 | 625 |
| All | 906 | 50 | 956 |

"critical infrastructure" means assets in energy, water, heating, gas, fuel, communications, transport or healthcare, including public transport and ambulances. Private and unspecified vehicles are separated. Homes, schools, shops, industry and the rest are "other physical damage". The split is mechanical, from the recorded sector and asset. To analyse critical infrastructure, filter on category.

The 44 rows marked as follow-up reports may repeat earlier damage. Four new Zaporizhia bridge observations are held for review because they summarise cumulative OSINT assessments of damage reported from Dec. 10–20; they are not presented as four newly damaged bridges on Dec. 21. Other repeats may exist.

entry_date is the date of the chronology entry or, for rows explicitly marked supplementary in note, the date of the source update. It is not necessarily the date of the damage. 12 rows have no stated region, 22 no asset type and 127 no sector in this release; the new rows add no guessed classifications.

## Decisions made

- The coverage period is 1 October through 23 December 2026, inclusive. The new material covers attacks and reports dated Dec. 21–23.
- Existing rows and IDs from the Dec. 20 release are preserved. New incidents and observations are appended; no old record is silently deleted.
- The December 21 Sloviansk utility-worker toll is three, supported by the later city-administration and police updates. The earlier two-death report is retained as a superseded source account, not counted twice.
- The Donetsk Regional Police's Dec. 22 update is used to add the two Bilenke deaths and to reconcile the six-death regional total for Dec. 21.
- Later Dnipropetrovsk reports are separated by incident date. The Nikopol death is dated Dec. 21; the two deaths in Ukrainske community are dated Dec. 22. The Bohdanivka death remains a check item because the available updates do not explicitly reconcile it.
- The Dec. 22 Zaporizhia six-death report is recorded once as an aggregate toll; the separately identified victim is not added a second time. The Dec. 23 Zaporizhia residential and petrol-station attacks are separate records. The four preliminary deaths in Podilsky district are recorded separately from the two deaths in the overnight ballistic attack.
- The two deaths in the Dec. 22 Kyiv ballistic attack are counted under SOP section 101; the second is retained as one citywide residual, not as an additional total beyond the DSNS two-person toll.
- The Dec. 22 Kyiv drone attack and later ballistic-missile attack are treated as separate events.
- The Kremenchuk bridge attack and the Dec. 22 Zaporizhia bridge strike are not entered as physical-damage observations because the reports available for this release confirm an attack and traffic disruption but do not establish the physical damage itself.
- Service disruptions, including electricity, heating and water outages, are not counted as physical-damage rows unless a damaged asset is identified.
- The first announced holiday ceasefire was scheduled to begin at 23:01 Kyiv time on Dec. 23. This release records reports available before that boundary; it makes no assumption about ceasefire compliance or duration.

## Unresolved limitations

1. Coverage is incomplete. The repository's cross-check records that UN monitors reported at least 372 civilian deaths for October. The October records here total 221, including non-civilians.
2. No death records before 5 October. A project note names ten fatality leads for 1–4 October (ten deaths, two of them emergency or police personnel): Vesniane near Sloviansk and Marhanets (1 October), Darnytsky district of Kyiv, near Myronivka and Zolochiv (2 October), and Kharkiv, Kushuhum, Novostepnianske and Velykyi Burluk (4 October). The note gives nine places for the ten, and their source links were not found in the repository. None is counted. Two further leads, Pisky-Radkivsky and Nikopol, were already held.
3. No further records were found for 15 or 18 October or 6 December. This does not mean nobody was killed. The Kirovohrad attack reported on 15 October is recorded on 14 October.
4. Three deaths in Chabany, once included in the running public total, have no ledger record and are not counted.
5. The original damage snapshot through Dec. 20 omitted eight chronology entries added after its source snapshot. The Dec. 19 Ichnia entry is now represented by two observations (three houses and one lorry). Seven other chronology entries remain uncoded. Their individual titles are not enumerated in the available release crosswalk, so they remain an explicitly disclosed coding gap rather than being guessed or silently treated as covered. The Dec. 15 Dnipro tram observation is already present in the release under Dec. 16. The new rows also incorporate Dec. 21–23 entries and selected later official/source updates; this is not a full refresh of every private observation-register record.
6. 43 damage rows remain marked `held for review` in the CSV. They have not been promoted to approved and are not a blocker to this labelled release.
7. Some supplementary Dec. 22 source updates are not yet separate entries in the public chronology or the private observation register. Their rows are marked in the note field. The private canonical registers and source masters have not been rewritten by this release; both are known gaps.
8. Source links have not all been reopened individually for this release. Some links may no longer load.
9. Attributed claims remain claims. Inclusion here does not independently verify every underlying report.

## Checks

The following checks passed on branch commit `17384b21481c2ad0de0a8624cd5d62d8a4160c4a`:

- [Fatality-ledger validation](https://github.com/abdymok/40/actions/runs/51265657812): passed. GitHub Actions ran `python scripts/validate_fatality_ledger.py` and `python scripts/export_fatality_ledger.py --check`; both steps passed.
- [Chronology validation](https://github.com/abdymok/40/actions/runs/51265657810): passed.
- [Pages build and publication consistency check](https://github.com/abdymok/40/actions/runs/51265657741): Jekyll build and dashboard/Method/ledger consistency check passed; the Pages artifact was created. Deployment was skipped because this is a pull request.
- Direct data checks: 300 incident IDs are unique; all 888 source IDs are unique; all 387 revision-history entries use accepted revision types; both scope-classification revisions have valid, different old and new values. Reconstructing the deterministic fatality CSV from `incidents.json` matched the committed `incident-ledger.csv` byte-for-byte (300 rows; 683 deaths).
- National and Kyiv-city totals were recomputed from the two release CSVs.

These checks validate structure and consistency, not the truth of every underlying report. The 50 held damage rows, seven uncoded chronology entries and unrewritten private masters remain disclosed limitations.
