# Proposed semantic revision-kind mapping — Dec. 21, 2026

**Status:** Review proposal only. No legacy revision object or canonical incident has been changed. Every proposed row remains marked PROPOSED_NOT_APPROVED in the companion CSV.

## Scope and result

The companion CSV maps every one of the 318 revision objects that lacked an explicit legacy revision_type in the pinned audit snapshot. It joins the original revision identity, old/new values and legacy effective date from the pinned candidate map to the completed P-review status register, source IDs and rationale, and the delayed-death timing crosswalk.

| Proposed v2 revision_kind | Rows | Basis |
|---|---:|---|
| initial_record | 249 | First revision object in each incident history; structural position and empty old_value |
| fatality_count_increase | 55 | Non-initial upward count revisions not identified as delayed-death cohorts |
| delayed_death | 10 | Exact incident/revision match to the expanded ten-row delayed-death timing crosswalk |
| fatality_count_decrease | 3 | The three downward corrections reviewed in the dedicated subaudit |
| source_evidence_update | 1 | Same-value source/location correction |
| **Total** | **318** | Complete row coverage |

The 318 rows contain 265 non-null legacy effective dates and 53 null effective dates. By proposed kind: initial_record 217 dated / 32 null; fatality_count_increase 42 dated / 13 null; delayed_death four dated / six null; fatality_count_decrease one dated / two null; source_evidence_update one dated / zero null. The eight separately typed event_date revisions bring the wider null-date review to 61 but are outside this 318-row map.

No row is presently proposed as scope_adjudication, public_minimum_attribution or other. Public-minimum decisions belong in the separate append-only P attribution sidecar, not in a count-revision type. The current register contains no scope-adjudication revision in this 318-row implicit set.

## Important distinction: semantic kind is not P treatment

The proposed revision_kind describes what the ledger revision did. It does not state that every upward count revision added deaths to P.

- Interim and superseded upward tolls remain fatality_count_increase events even where their separate P addition is zero.
- The ten delayed_death events remain a separate kind even though their stored old/new values are numeric increases.
- Downward corrections change the current documented toll D; they do not automatically subtract from an already published P checkpoint.
- A same-value source/location correction is source_evidence_update, not a count increase.
- P membership and quantity remain in the existing P-review register and crosswalks. They are not overwritten by this proposed semantic mapping.

## Structural confidence and limits

The 249 initial_record rows are classified with STRUCTURAL_HIGH confidence because each is the first revision object in its incident history (revision_index 0, empty old_value). The current status register now records row-level source-content review for all 249: 248 without an unresolved incident-attribution flag and one (Kyiv Sviatoshynsky, Dec. 2) with unresolved incident attribution. This is not an exhaustive re-audit of every source document; the structural basis for initial_record remains distinct from source-content review.

The 55 ordinary upward revisions are proposed as fatality_count_increase from their numeric transition and incident history, after removing the ten exact delayed-death revisions. Their P dispositions are already reviewed separately. Source-content review is complete for all 55 ordinary increases: 32 previously reviewed plus 23 checked against contemporaneous original reports on Dec. 21. There are no remaining row-inventoried ordinary-increase cases. All 55 are marked SOURCE_REVIEWED in the CSV.

The ten delayed-death matches were made against the incident ID and exact revision suffix in DELAYED-DEATH-TIMING-CROSSWALK-2026-12-21.csv. Some crosswalk rows abbreviate the revision ID with an ellipsis; the mapping joins on the incident ID plus the exact terminal revision suffix. The Korabelny revision was added after source verification: [MOST's Oct. 18 report](https://most.ks.ua/en/news/url/u-likarni-pomer-cholovik-travmovanij-aviaudarom-po-korabelnomu-rajonu/) at 20:12 says the 58-year-old injured in the Oct. 17 attack had died in hospital. Its event date (Oct. 17), death date (Oct. 18) and report timestamp are preserved separately. Unknown injury/death dates in other cases remain unknown; report-time fields are not substituted for death dates.

The three downward corrections and one same-value correction have dedicated source reviews. Twenty-three ordinary-increase rows were source-checked on Dec. 21 in three batches. The complete checked set includes Pryluky 14→16, 16→18, 18→19, 19→20 and 20→22; Kramatorsk bus 12→30 and 30→33 (conflicting official updates preserved); Solomiansky shop 2→3; Zaporizhia Oct. 10 20→23; Kyiv Holosiivsky 1→2; Kharkiv bus station 3→6; Nova Vodolaha 3→6 (the later correction remains separate); Darnytsky 1→2; Lutsk 3→4 and 4→6; Sloviansk 1→6 and 6→9; Komyshuvakha 42→43; Kyiv Desniansky 1→2 and 2→3; Zaporizhia Dec. 2 2→4 and 4→5; and Obolon Oasis mall 3→4. Their contemporaneous sources and URLs are recorded in the row-level map and status register. Their proposed kinds do not authorize canonical edits or retrospective P adjustments.

## Recently resolved timing classification

The Korabelny Oct. 17 second-death revision is now classified as delayed_death. MOST's Oct. 18 report states that the 58-year-old man injured in the previous day's airstrike died in hospital. The revised timing crosswalk records event date Oct. 17, death date Oct. 18, and report time Oct. 18 at 20:12. The revision is absent from the itemized historical P bridge through P=609; its P contribution remains zero through that checkpoint.

## Separate queue: eight explicitly typed event-date corrections

The 61-row null-effective-date review also contains eight event-date corrections whose legacy revision_type is already explicitly event_date. They are not among the 318 revisions lacking an explicit legacy revision_type and therefore are not counted in this 318-row mapping. They remain separately identified in NULL-EFFECTIVE-DATE-REVIEW-2026-12-21.csv. Their event-date semantics should be preserved as the existing explicit type; the null effective date must not be filled merely because the event date was corrected.

The remaining 53 null-effective-date rows are the numeric/no-explicit-type cases already covered by the P and revision reviews. Null effective date remains a separate historical-P classification dimension, not a revision_kind.

## Proposed migration rules

1. Preserve each original revision ID, sequence/index, recorded_at, old/new values, reason, source IDs and any legacy revision_type.
2. Add normalized revision_kind only as additive metadata after this proposal is reviewed and approved.
3. Do not convert a proposed kind into an A or P decision. Those are separate adjudication/publication records.
4. Keep ledger_effective_at unchanged. Do not derive it from incident date, report time, recorded_at, or a P checkpoint.
5. Retain source_review_status and the confidence/notes in this proposal as migration provenance; do not discard them after assigning a normalized kind.
6. Carry every remaining source/timing limitation and attribution exception into the migration reports and fixtures. All 249 initial rows now have row-level source-content review recorded, but this is not an exhaustive re-audit of every source document; the Sviatoshynsky attribution exception and unresolved death-date precision must remain explicit.

## Row-level reconciliation to the current review register — 21 December

The 318-row proposed map was joined to the current 318-row implicit-revision status register by the exact pair `incident_id + revision_id`. Both files contain 318 unique keys; there are no duplicate keys and no missing rows in either direction. The map's `source_review_status`, `P_review_status` and row-level review note have been refreshed from the current status register. The proposed semantic `revision_kind`, original revision identifiers, source IDs, rationale, classification basis/confidence and `PROPOSED_NOT_APPROVED` approval status are preserved. The Korabelny Oct. 17 delayed-death row is aligned in the status register with the source-verified delayed-death classification.

The refreshed map accounts for 249 initial records and 69 non-initial revisions. The 69 non-initial rows have source-review and P-review dispositions recorded; the nine pre-existing `revision_type=event_date` corrections remain a separate, source-reviewed crosswalk. This establishes row-level audit coverage, not approval of the proposed normalized kinds. Four delayed-death timing rows retain unresolved death-date precision; the Kyiv Sviatoshynsky initial-record attribution exception remains explicit. No legacy revision type, canonical incident, effective date, D/A/P value, schema, validator, export or public output is changed.



## Maintainer approval — report preparation only — 21 December 2026

The maintainer approved the 318-row semantic revision-kind map for the limited purpose of preparing a separate v2 migration report. This approval is not approval to migrate, write canonical records, implement the schema, change validators or exports, alter D/A/P, merge this PR or publish any output.

The companion CSV's 318 `approval_status` values now read `APPROVED_FOR_REPORT_PREPARATION_ONLY`. The proposed semantic kinds and all source/P review dispositions are unchanged. The approval is scope-limited to report preparation; the migration report remains a proposal and cannot authorize execution.

## Approval requested

Review the 318-row CSV and this summary. The proposed mapping is complete by row count, but is not approved for migration. Approval of this semantic map would authorize preparation of a separate migration report only; it would not authorize editing canonical revisions, schema, exports or public outputs.

No canonical incidents.json, revision object, schema, sidecar, effective date, D/A/P total, chronology, dashboard, Ladder or Black Square was changed.


## Initial-record source-review batch 1 — Dec. 21

Eight early initial records were source-content rechecked against contemporaneous reporting: Kramatorsk Oct. 5 ambulance/high-rise death; Pryluky Oct. 7 initial 14-death toll; Kramatorsk Oct. 8 evening FPV car strike; Kramatorsk Oct. 8 initial bus-strike toll; Ivano-Frankivsk Oct. 8 drone-debris death; Synelnykove district Oct. 9 death; Zaporizhia Oct. 9 guided-bomb death; and Sloviansk Oct. 10 death. Source URLs and notes are retained in the row-level status register and proposed map. This does not resolve historical P membership where that remains indeterminate, and it does not change any P disposition.


## Initial-record source-review batch 2 — Dec. 21

Seven further initial entries were checked against contemporaneous reporting: Bilenke Oct. 8; Kyiv Oct. 8 morning attack; Kharkiv Kholodnohirskyi Oct. 12; Kyiv Darnytsky Oct. 12; Sloviansk Oct. 17 private-sector strike; Sloviansk Oct. 17 residential high-rise strike; and Kherson Korabelny Oct. 17. The Kyiv morning death is source-confirmed, but its exact site and historical P membership remain indeterminate. No P disposition was changed.


## Initial-record source-review batch 3 — Dec. 21

Three further initial entries were checked against contemporaneous reporting: Uman Oct. 21 private-house attack (the 86-year-old woman died Oct. 26 after burn injuries); Lozova Oct. 24 warehouse missile strike; and DTEK driver Vitalii Shcherbyna killed Oct. 25. Event and death dates are preserved separately. No P disposition changed.


## Initial-record source-review batch 4 — Dec. 21

Seven further initial records were checked against contemporaneous reporting. The batch includes the Oct. 9 Kramatorsk residential FPV death; the six-death Nova Vodolaha park incident, including the later hospital death; the Oct. 21 Druzhkivka FPV death; the two deaths in the Komyshuvakha–Shchaslyve civilian-car strike; the Kushuhum guided-bomb death; the separate Oct. 22 02:20 Kramatorsk private-house death; and the Oct. 26 Pavlohrad DTEK miner death. The Kramatorsk Oct. 22 event is not conflated with the distinct Oct. 21 Kramatorsk death in the regional daily tally. Source URLs and reconciliation notes are preserved in both row-level CSVs. No P disposition changed.


## Initial-record source-review batch 5 — Dec. 21

Seven further initial entries were checked against contemporaneous official and media reporting: Kramatorsk Oct. 26; Sukhanivka Oct. 26; Yasnohirka Oct. 26; Kyiv Oct. 26; Iverske Oct. 27; Novodonetske Oct. 27; and Kharkiv Osnoviansky Oct. 28. The Iverske Oct. 28 police summary is a repeat of the same Oct. 27 incident. The Kharkiv victim's age is inconsistent across the Oct. 28 and Oct. 29 source trail (60 versus 38); the incident remains one death. Source URLs and notes are preserved in the two CSVs. No P disposition changed.


## Initial-record source-review batch 6 — Dec. 21

Seven further initial entries were checked against contemporaneous sources. The Bilenke Nov. 12 fatality is verified as one woman killed and one injured, but its historical P membership remains indeterminate; source verification does not resolve the aggregate checkpoint ambiguity. Horodnia's Nov. 24 woodworking-enterprise death is confirmed by regional police. The Nov. 24 Kramatorsk fatality is off-duty rescuer Ruslan Pryhodskyi. The Nov. 25 Horodnia sawmill record is confirmed by Suspilne's initial report and hospital-death follow-up. Bylbasivka's Nov. 25 post-office strike killed one woman. Maslii's Nov. 25 road attack killed one driver, separate from the Dovzhyk car incident. Kryvyi Rih's Nov. 26–27 jet-drone attacks killed one person. The Bilenke P indeterminacy and sawmill P exclusion are preserved. Source URLs and notes are in the row-level CSVs; no P disposition changed.


## Initial-record source-review batch 7 — Dec. 21

Seven further initial entries were checked against contemporaneous reporting: the Nov. 26 Sloviansk FAB-250 strike; the separate Nov. 26 Kharkiv Kyivskyi district private-house fatality; the Nov. 26 Komyshany vehicle strike; the Nov. 26 Odesa-region fatality; the Nov. 26 Zaporizhia Dnipro district attack; the Nov. 27 Chernihiv enterprise fatality; and the Nov. 27 Nizhyn enterprise strike. The Kharkiv private-house death is not the university-building death; the Odesa victim's precise settlement is not identified; the Chernihiv age discrepancy (40/46) is preserved without creating a second victim; and the Nizhyn final toll is seven after rescue operations. No P disposition changed.


## Initial-record source-review batch 8 — Dec. 21

Seven further initial entries were checked against contemporaneous reporting and official statements. The Izium overnight attack killed one woman; six people separately reported with acute-stress reactions are not added to the death count. Sumy police confirmed the Nov. 27 Krasnopillia guided-bomb death of a 62-year-old woman. Zhytomyr police confirmed one man killed in the Nov. 27 Malyn enterprise attack; Malyn City Council identified him as Andriy Bernatsky. The Nov. 28 Kyiv Solomiansky administrative-building debris incident killed one woman; a separate Nov. 28 Sviatoshynsky strike killed a 47-year-old woman. Dnipro police and Ukrinform confirmed one death in the Polia Avenue apartment strike on Nov. 29. Donetsk police confirmed one woman killed in the Nov. 29 Kramatorsk shop FPV strike. No P disposition changed.


## Initial-record source-review batch 9 — Dec. 21

Seven further initial entries were checked against contemporaneous sources. The Nov. 29 Odesa overnight residential strike killed one elderly woman. The Nov. 29 Vinnytsia regional attack killed a man and a woman; available reporting does not identify the settlement. The Nov. 29 Zaporizhia overnight attack killed one woman; a 14-year-old girl was rescued from rubble. The Nov. 30 Krasnotorka civilian-car strike killed three civilians. The Nov. 30 Chuhuiv enterprise strike killed one person; the initial report of a man trapped under rubble was superseded by the regional confirmation of one death. On Dec. 1, separate fatal incidents occurred in Dnipro (office building) and Nikopol (garage cooperative, 26-year-old security guard). Source URLs and notes are retained in the CSVs. No P disposition changed.


## Initial-record source-review batch 10 — Dec. 21

Seven further initial entries were checked against contemporaneous official reporting. Kherson Prosecutor's Office confirmed a 61-year-old woman killed in the Korabelny district residential-building strike on Dec. 1. Kyiv's Dec. 1 combined attack final toll is five. Kharkiv Mayor Ihor Terekhov's updates confirm six deaths at the Dec. 2 bus station; the interim count of three is superseded. For Kyiv on Dec. 2, the mayor's nine-death total is crosswalked to eight specifically represented incident deaths plus one unattributed citywide residual. MIA/SES reports of ten remain unresolved; no tenth death is added without victim-level attribution. The Dniprovskyi infrastructure strike killed three, including one later hospital death. Holosiivskyi district reporting confirms three deaths: two at the roadway-debris site and one district-level residual with no established precise site. The two roadway deaths are not double-counted in the district subtotal. Source URLs and reconciliation notes are in the CSVs. No P disposition changed.


## Initial-record source-review batch 11 — Dec. 21

Seven further initial entries were checked against contemporaneous sources. Reuters, Interfax and the Ministry of Culture confirm the death of 80-year-old National Opera double bassist Oleksandr Melnyk. The Dec. 2 Sviatoshynsky residential-debris record is flagged `INCIDENT_ATTRIBUTION_UNRESOLVED`: KCMA retracted its initial district-fatality report, while the later hospital-death update does not identify the site; no D/A/P correction is made. The Zaporizhia Dniprovsky residential-building toll is five; the separate Oleksandrivsky private-house strike killed one man. Patrol Police chief Biloshytsky explicitly distinguishes those two cohorts. The current Dniprovsky incident description contains a stale contradictory sentence about allocating the sixth citywide death to that building; preserve this as a post-P1 editorial correction candidate. Kyiv's Dec. 3 citywide fifth death remains an unattributed residual alongside the four Oasis deaths. The Oasis four and Novooleksandrivka one are source-confirmed. Initial-record source review is 228/249: 227 source-content reviewed without an unresolved-attribution flag, one attribution unresolved, 21 outstanding. No P disposition changed.


## Initial-record source-review batch 12 — Dec. 21

Seven further initial entries were checked against contemporaneous sources. Ukrinform and Hromadske confirm one 38-year-old municipal worker killed in the Dec. 4 Sloviansk Blahoustrii vehicle strike. Kharkiv OVA, DSNS, Ukrinform and Ukrainska Pravda confirm two women aged 49 and 74 killed in the Dec. 4 Merefa private-house strike. Kyiv's Dec. 4 ballistic attack has two deaths citywide: one recovered from a Dniprovskyi private house and one residual whose site is not identified. Kremenchuk's final roadway-strike toll is two, superseding the initial one-death update. A 68-year-old cyclist targeted in Shalyhyne died in hospital. The Dec. 5 Izium Lancet strike at 14:45 killed one person and is separate from an earlier 13:15 strike without reported casualties. Khmelnytsky OVA confirms a woman born in 1957 killed in a residential strike, but the settlement is not identified. No P disposition changed.


## Initial-record source-review closeout — Dec. 21

All 249 initial-record rows now have source-content review recorded. 248 are source-content reviewed without an unresolved-attribution flag; one (Kyiv Sviatoshynsky Dec. 2) remains source-reviewed with unresolved incident attribution; zero initial rows remain pending. Final batch: Vinnytsia Dec. 8 civilian-infrastructure strike (three); Zaporizhia Dec. 8 regional fatality (one); Sloviansk Dec. 9 citywide residual (one additional, site unresolved); Sloviansk Dec. 9 FAB-250 strike (one); Kanivske Dec. 9 civilian-car strike (one); Krasnopillia Dec. 10 family-car strike (two); Zaporizhia Dec. 11 municipal-bus strike (20, district unspecified). The Sloviansk citywide residual is not assigned to the FAB-250 incident. The Zaporizhia municipal-bus attack remains distinct from the earlier minibus incident. All source URLs and notes are in the status register and proposed semantic map. This closes row-level initial-record source review, not an exhaustive re-audit of every source document in the repository. The Oct. 8 Kyiv morning and Nov. 12 Bilenke historical P-membership indeterminacies remain formally closed and unresolved. The Sviatoshynsky incident-attribution exception remains open. No P dispositions changed.
