# P1 implicit-revision review status register — 21 December 2026

**Scope:** all 318 revision rows without an explicit legacy revision_type. This register consolidates the row-level subaudits; it does not set canonical revision_type values or authorize migration.

## Corrected candidate partition

| Candidate workstream | Rows |
|---|---:|
| Initial record entries | 249 |
| Ordinary numeric increases | 55 |
| Delayed-death revisions | 10 |
| Downward count corrections | 3 |
| Same-value source/location correction | 1 |
| **Total** | **318** |

The current map is a candidate inventory, not a final schema classification. The prior 56 ordinary / 9 delayed partition is superseded by the source-verified Korabelny hospital death: 55 ordinary increases and 10 delayed-death revisions.

## What has been reviewed

### 249 initial records

All 249 are structurally identified as first entries in their incident histories. Their source content has not been comprehensively re-audited. Of these, 217 have a non-null legacy ledger_effective_at and appear in the initial-record P review inventory; **all 217 now have explicit P dispositions** (196 MATCHED, 19 MATCHED_TO, one HISTORICAL P=, one INCLUDED IN CUMULATIVE). The former 41 named-transition and 18 no-named-transition cases have been adjudicated against the incident crosswalks and dated checkpoint chain. The other 32 have null effective dates and now also have explicit P dispositions: 24 confirmed exclusions through P=609, five interim/superseded initial tolls with no separate P addition, two indeterminate historical-membership cases, and one zero-count placeholder. The P dispositions for all 249 initial entries are therefore recorded; source content has not been comprehensively re-audited and no null effective date has been filled.

### 55 ordinary numeric increases

All 55 are inventoried and source-content reviewed in the ordinary-increase crosswalk. Forty-two have non-null legacy effective dates and are represented in the 42-row master P attribution map; their P membership/quantity dispositions are now matched to the checkpoint sequence, including the previously open 13 master-map rows. Thirteen have null effective dates: seven interim/superseded toll revisions and six established historical exclusions, with no independent P addition established. Legacy effective dates remain evidence inputs, not automatic P certifications. All 55 ordinary-increase rows now carry SOURCE_CONTENT_REAUDITED status; source URLs and verification notes are retained in the companion map.

### Ten delayed-death revisions / eleven deaths

The delayed-death timing crosswalk now covers ten revisions representing eleven later deaths. Four deaths have a supported historical P inclusion; seven are outside P through P=609 (three later Lozova deaths, three later Chornomorsk market deaths, and the second Kherson Korabelny death). The Korabelny man was injured on Oct. 17 and died in hospital on Oct. 18, confirmed by MOST and the city administration. Preserve unresolved dates and report-time offsets separately; do not convert a report date into a death date.

### Three downward corrections

The source review is complete, and the P effects are now explicitly bounded. Kramatorsk bus P=33 remains the historical Oct. 11 public figure although current D=30; no explicit -3 public-minimum transition is evidenced. Kharkiv market P=3 remains the historical Oct. 16 figure although current D=2; no explicit -1 subtraction is evidenced. Nova Vodolaha's 6→5 correction is separate from the later hospital death, which enters P on Oct. 27. These discrepancies are preserved, not arithmetically corrected; no canonical count or historical P checkpoint is changed.

### One same-value correction

The Kharkiv source/location correction leaves the death count at 1→1 and has no P quantity effect.

## Null effective dates

The separate 61-row null-date review remains the source of truth for null legacy ledger_effective_at classification. It covers 53 numeric revisions and eight event-date corrections. No null value has been backfilled. The 53 numeric cases are classified as 36 established exclusions, 12 interim/superseded revisions, two downward corrections, two historical-membership indeterminacies and one zero placeholder. The two indeterminate cases are the Oct. 8 Kyiv morning death and Nov. 12 Bilenke death; their evidence limits are documented in P-HISTORICAL-MEMBERSHIP-EVIDENCE-LIMITS-2026-12-21.md. The Chernihiv Dec. 9 shopping-centre death is a confirmed historical P exclusion under Stage 371; its null effective date is retained. Event-date corrections remain a separate manual set.

## What this register does not do

- It does not rewrite the original 318-row candidate map or mark any legacy revision as finally classified.
- It does not change canonical incidents.json, revision history, ledger_effective_at, scope adjudication, public-minimum checkpoints or exports.
- It does not treat a matching incident ID in a later aggregate checkpoint as proof that the entire incident toll entered P at that checkpoint.
- It does not resolve the remaining aggregate composition of 421→518 or the early Oct. 14 carry-forward discrepancy.

The companion CSV has one row for every revision in the 318-row map and links each row to its relevant subaudit, current source-review status, P-review status and next action.

## Next work

1. P dispositions are closed for all 249 initial records (217 dated and 32 null-effective-date), and for all 69 non-initial revision rows. The source content of all 249 initial entries has not been comprehensively re-audited; P disposition closure is not source-content certification.
2. Two historical-membership cases remain indeterminate: the Oct. 8 Kyiv morning death and Nov. 12 Bilenke death. Preserve both null effective dates. See P-HISTORICAL-MEMBERSHIP-EVIDENCE-LIMITS-2026-12-21.md for the exact evidence boundary and reopening conditions.
3. The eight partial-inclusion cases retain 14 deaths outside P through P=609; Nova Vodolaha is fully included. The 421→609 bridge has 88 additive transitions totaling exactly +188. See PARTIAL-INCLUSION-CARRYFORWARD-421-609-2026-12-21.md.
4. Preserve the historical discrepancies: Kramatorsk bus P=33 versus current D=30; Kharkiv market P=3 versus current D=2; and the early Oct. 14–16 subtotal anomalies. The 121→123 scope/method change and Chabany temporary inclusion/removal remain separately documented. No retrospective P subtraction is evidenced or authorized.
5. The nine/19 approved decision record has not been silently rewritten. A separate proposed addendum is the next review artifact; any revision to the decision record requires maintainer approval.
6. Final revision_kind assignment, schema migration, canonical changes and downstream publication remain separate approval gates.


### P1 initial-record P matching — Oct. 26–28 cohort (eight records completed)

- Report: INITIAL-RECORD-OCT26-28-P-MATCH-2026-12-21.md.
- Crosswalk: INITIAL-RECORD-OCT26-28-P-MATCH-2026-12-21.csv.
- Eight initial records matched: Kramatorsk 137→138; Pavlohrad and Yasnohirka within 138→141; Kyiv 141→142; Sukhanivka and Iverske within 143→146; Novodonetske 146→147; Kharkiv 147→148. The two three-death transitions include separate incidents as documented in the report.
- No canonical data, effective dates, totals or public outputs changed.
- Next: continue initial-record P matching from Oct. 29 onward.


### P1 initial-record P matching — Oct. 29 cohort (five records completed)

- Report and crosswalk: INITIAL-RECORD-OCT29-P-MATCH-2026-12-21.md and .csv.
- Five initial records (D=22) matched to P=22: Dnipro railway station 13 (148→161), Chernihiv 2 (161→163), Kremenchuk 2 (163→165), Izium public-health institution 4 (167→173), Kyiv 1 (167→173).
- Three subsequent revisions separately add P=3: Dnipro 13→14 (+1 at 165→167), Dnipro 14→15 (+1 at 167→173), Kremenchuk 2→3 (+1 at 165→167). Thus the five incidents contribute P=25 through Oct. 30, without double-counting initial totals.
- Izium's fifth public-health employee death is not in P through 421; the separate 59-year-old Izium fatality is not in 148→173 and later inclusion remains unestablished. Both remain null-dated.
- Updated five initial-record review rows and ten status-register rows. No canonical incident, revision, effective date, D/A/P total or public output changed.


### P1 initial-record P matching — Nov. 5 checkpoint cohort (six records completed)

- Report/crosswalk: INITIAL-RECORD-NOV5-P-MATCH-2026-12-21.md and .csv.
- Six initial records match P=8: five late-reported Oct. 30–31 incidents contribute six deaths at 230→236 (Nov. 5); the separate Nov. 1 Komyshuvakha police-vehicle incident contributes two delayed deaths at 225→229 (Nov. 5).
- The 225→229 +4 is decomposed into Komyshuvakha 40→42 (+2) and the two police officers (+2). The Komyshuvakha revision row was updated separately.
- The separate Oct. 31 Sloviansk incident is not in 230→236; later P inclusion remains unresolved and its effective date stays null.
- Updated six initial-record review rows and eight revision-status rows. No canonical data or public outputs changed.


### P1 initial-record P matching — Nov. 2–4 cohort (ten records completed)

- Report/crosswalk: INITIAL-RECORD-NOV2-4-P-MATCH-2026-12-21.md and .csv.
- Ten initial records matched. The Komyshuvakha initial one-death report plus the 1→18 revision account for P=18 at 174→192; four Donetsk-region records add P=4 at 200→207; the separate Izium death adds P=1 at 173→174; four Nov. 3 records contribute P=4 across 207→211, 211→212 and 221→222.
- The Komyshuvakha cumulative chain contributes P=40 through Nov. 4. Interim 24 and 33 reports are not separate P additions; the dashboard transitions replace earlier baselines with later cumulative totals.
- Dnipro morning strike final D=2, but only one death is assigned to 207→211; second death remains unresolved for later P inclusion.
- Current D across these ten incidents is 82; P through Nov. 4 is 49. This is a dated checkpoint comparison, not a claim that the 33 difference is permanently excluded. A remains separately unassessed.
- Updated ten initial-record rows and nineteen revision-status rows. No canonical data or public outputs changed.


### P1 initial-record P matching — Nov. 2–4 cohort (ten records completed)

- Ten initial records now have explicit P matches. The Komyshuvakha initial one-death report plus the 1→18 revision produce P=18 at 174→192; four Donetsk deaths produce P=4 at 200→207; the separate Izium death is P=1 at 173→174; four Nov. 3 records produce P=4 across 207→211, 211→212 and 221→222.
- Komyshuvakha contributes P=40 through Nov. 4. Interim 24 and 33 reports are not separate public additions.
- Dnipro morning strike D=2 but only P=1 is assigned at 207→211; the second death remains unresolved for later P inclusion.
- Current D=82 and P=49 through Nov. 4 across these ten incidents. The difference is not a permanent-exclusion finding; A remains unassessed.


### P1 initial-record P matching — Nov. 5–7 cohort (nine records completed)

- Report/crosswalk: INITIAL-RECORD-NOV5-7-P-MATCH-2026-12-21.md and .csv.
- Nine initial records (D=12) match P=12: Bilenke +1 and Vilniansk +2 at 222→225; Serhiivka +2, Yasnohirka +2, Putyvl +1, Antonivka +1, Kramatorsk +1 and Sarny +1 within 246→254; Brovary delayed death +1 at 254→256.
- Komyshuvakha's 43→50→53 source sequence contributes a net +10 at 236→246. The 50 report is interim; no separate +7 is added.
- Updated nine initial-record rows and eleven revision-status rows. No canonical data or public outputs changed.


### P1 initial-record P matching — Nov. 7–11 cohort (17 records completed)

- Report/crosswalk: INITIAL-RECORD-NOV7-11-P-MATCH-2026-12-21.md and .csv.
- Seventeen initial records (D=25) match P=25 across 254→282: Lypova Dolyna +1; Nov. 7 Donetsk/Kramatorsk group +5; Odesa infrastructure +1; Bezruky +1; Dnipro suburb +1; Nikopol district +1; Odesa warehouse +3; Kramatorsk/Sloviansk +3; Vyshhorod +1; Ladyzhyn +2; Kramatorsk/Sloviansk +2; Dnipro +3 and Marhanets +1.
- Komyshuvakha 53→55 adds a separate P=2 at 263→265. Stage 46 preserves the aggregate Kramatorsk and Dnipro groups without unsupported strike-level splits.
- Updated seventeen initial-record rows and eighteen status-register rows. No canonical data or public outputs changed.


### P1 initial-record P matching — Nov. 11–15 cohort (15 records completed)

- Report/crosswalk: INITIAL-RECORD-NOV11-15-P-MATCH-2026-12-21.md and .csv.
- Fifteen dated initial records (entry values D=22) match P=22 across 282→305.
- Two additional partial-inclusion cases were reconciled in the revision status register: Saltivsky D=2/P=1 through 421 (first death excluded, second at 283→284); Chornomorsk D=4/P=1 through 421 (first scene death at 282→283; three later hospital deaths excluded through 421).
- Updated fifteen dated initial-record rows and nineteen revision-status rows. No canonical data or public outputs changed.


### P1 initial-record P matching — Nov. 16 cohort (eight records completed)

- Eight initial records (D=11) match P=11 at 305→316 on Nov. 16.
- Komyshuvakha 55→72 adds P=17 at 316→333; four people remained missing and are not counted.
- Chernihiv's two scene deaths are included at 305→316; the third hospital death is separately matched to 336→337 on Nov. 17.
- Updated eight initial-record rows and ten revision-status rows. No canonical data or public outputs changed.


### P1 initial-record P matching — Nov. 17–18 cohort (18 records completed)

- Eighteen initial records (entry values D=24) matched across 333→360; their initial P contributions total 24.
- Two further revisions add P=2: Zaporizhia industrial cluster 1→2 at 337→338 and Odesa central strikes 3→4 at 357→358. Chernihiv's third death is separately matched at 336→337. Together these account for all +27 from 333→360.
- Dnipro's second Nov. 16 death, Kherson water-utility operator, Zimin delayed death and Chervona Khvylia deaths are separately assigned at 345→350. Four Donetsk deaths are assigned at 353→357. Ploske and the separate Nov. 18 Kushuhum death account for 358→360.
- Updated eighteen initial-record rows and twenty revision-status rows. No canonical data or public outputs changed.


### P1 initial-record P matching — Nov. 19–20 cohort (five records completed)

- Five initial records (entry values D=8) match initial P=8 across 360→368: Horenychi +1, Podilsky +1, Chernihiv region +1, Kyiv ballistic attack +3, Lviv/Sknyliv +2.
- Kyiv's later revisions add +3 at 368→371 (Nov. 21) and +1 at 371→372 (Nov. 22); the incident reaches P=7, not 3+6+7.
- Updated five initial-record rows and seven revision-status rows. Nov. 20 Kryvyi Rih, Nikopol and Zaporizhia regional records are outside 363→372 and remain for the next checkpoint package.


### P1 initial-record P matching — Nov. 20–22 cohort (nine records completed)

- Nine initial records (entry values D=14) match P=14 across 372→391: Kryvyi Rih +2 at 372→374; Dymer initial +2 and Nikopol +1 and Zaporizhia aggregate +2 at 374→379; Dymer +5 and Vyshneve +3, Bila Tserkva +1, Dnipro +1, Novoslobidska +1 and Zaporizhia enterprise +1 at 379→391.
- Dymer's later recovery chain adds +4 at 391→395 and +1 at 407→408, bringing the incident to D=12/P=12 by Nov. 24. The initial two bodies are not re-added.
- Three Nov. 21–22 records (Stepaniivka, Dnipro, Sloviansk) with Nov. 23 public dates are outside this package and await the next checkpoint mapping.
- Updated nine initial-record rows and seventeen revision-status rows. No canonical data or public outputs changed.


### P1 initial-record P matching — Nov. 23–26 cohort (18 records completed)

- Eighteen initial records (entry values D=25) match P=25 across 395→421: Sloviansk +2 and Stepaniivka +1; Zaporizhia clinic +3; two separate Nikopol deaths +2; Zaporizhia residential +2 and Kramatorsk evacuation vehicle +2; Korosten +1; Bila Tserkva +1; Odesa district +1 and Podilsk +1; Fedorivka +1; Sumy car +1 and Seredyno-Budska delayed death +1; Malyn +1; Kharkiv Novobavarsky +2; Sloviansk +1; Dovzhyk +2.
- Sloviansk Nov. 22 cumulative revision chain is now mapped: initial P=2 at395→398, +3 at430→433, +5 at470→475; final D=10/P=10 through Dec. 2. The +5 and +10 tolls are not additive.
- Together with Dymer's +4 at391→395 and +1 at407→408, this closes the 391→421 bridge (+30).
- Updated eighteen initial-record rows and twenty revision-status rows. No canonical data or public outputs changed.


### P1 initial-record P matching — Oct. 22–26 bridge (six records completed)

- Six initial records (entry values D=7) match P=7 across 132→137 (+5), 138→141 (+1), and 143→146 (+1).
- The 132→137 five-death transition is now fully itemized: Nikopol/Marhanets 1; Lozova market initial 2; Konotop-area farm strike 1; Yarova 1.
- Kramatorsk Oct. 25 is P=1 at143→146; the Kherson minibus passenger is P=1 at138→141. Event/report/P dates remain distinct.
- Lozova current D=5/P=2 through421; three later hospital deaths are excluded from 148 and 421. No subtraction or retrospective canonical edit.
- Updated six initial-record rows, six revision-status rows and the 132→137 checkpoint attribution. No canonical data or public outputs changed.


### Initial-record source review progress — Dec. 21

Of 249 structurally confirmed initial entries, 162 now have source-content review and 87 remain to be rechecked. The first eight-record batch covered Kramatorsk Oct. 5, Pryluky Oct. 7, Kramatorsk Oct. 8 evening car and bus incidents, Ivano-Frankivsk Oct. 8, Synelnykove Oct. 9, Zaporizhia Oct. 9 and Sloviansk Oct. 10. This does not convert either historical P indeterminacy into an inclusion or exclusion.


### Initial-record source-review batch 2 — Dec. 21

Seven further initial entries were source-content checked: Bilenke Oct. 8; Kyiv Oct. 8 morning attack (death verified, P membership still indeterminate); Kharkiv Kholodnohirskyi Oct. 12; Kyiv Darnytsky Oct. 12; Sloviansk Oct. 17 private-sector strike; Sloviansk Oct. 17 residential high-rise strike; and Kherson Korabelny Oct. 17. This brings the 249 initial records to 169 source-content-reviewed and 80 not yet reaudited. The P indeterminacy for the Kyiv morning death is preserved.


### Initial-record source-review batch 3 — Dec. 21

Three further initial records were source-checked: Uman Oct. 21 (86-year-old woman died Oct. 26 after burn injuries), Lozova Oct. 24 warehouse strike, and DTEK driver Vitalii Shcherbyna killed Oct. 25. The Uman event and death dates remain distinct. Initial-record source review now stands at 172/249; 77 remain.


### Initial-record source-review batch 4 — Dec. 21

Seven further initial entries have been checked against contemporaneous reporting and official statements: Kramatorsk Oct. 9; Nova Vodolaha Oct. 19; Druzhkivka Oct. 21; Komyshuvakha–Shchaslyve Oct. 21; Kushuhum Oct. 21; Kramatorsk Oct. 22; and Pavlohrad Oct. 26. For Kramatorsk, preserve the Oct. 22 02:20 private-house death separately from the regional administration's Oct. 21 Kramatorsk death tally. The Nova Vodolaha source trail records the interim five-death update and subsequent six-death confirmation after a child died in hospital. Initial-record source review: 179/249; 70 remain. P dispositions unchanged.


### Initial-record source-review batch 5 — Dec. 21

Seven further entries have been source-content checked: Kramatorsk and Sukhanivka (Oct. 26); Yasnohirka (Oct. 26); Kyiv (Oct. 26); Iverske (Oct. 27); Novodonetske (Oct. 27); and Kharkiv Osnoviansky (Oct. 28). Iverske's Oct. 28 police summary repeats the same death first reported for Oct. 27. Kharkiv reporting gives inconsistent ages (60 in the initial Oct. 28 report; 38 in the Oct. 29 regional summary) but describes one incident and one death. Source review: 186/249; 63 remain. P dispositions unchanged.


### Initial-record source-review batch 6 — Dec. 21

Seven further November initial entries have been source-content reviewed: Bilenke Nov. 12; Horodnia woodworking enterprise Nov. 24; off-duty Kramatorsk rescuer Nov. 24; Horodnia sawmill Nov. 25; Bylbasivka post office Nov. 25; Maslii road attack Nov. 25; and Kryvyi Rih jet-drone attack Nov. 26–27. Bilenke's death is confirmed, but historical P membership remains indeterminate. The sawmill death is confirmed as a later hospital death from the Nov. 25 attack; its existing P exclusion through 609 remains. The Maslii driver is distinct from the separate two-death Dovzhyk car attack. Initial-record source review: 193/249; 56 remain. P dispositions unchanged.


### Initial-record source-review batch 7 — Dec. 21

Seven further entries have been source-content reviewed: Sloviansk Nov. 26; Kharkiv Kyivskyi district private-house strike Nov. 26; Komyshany Nov. 26; Odesa region Nov. 26; Zaporizhia Dnipro district Nov. 26; Chernihiv enterprise Nov. 27; and Nizhyn enterprise Nov. 27. The Kharkiv private-house fatality is distinct from the same-day university-building strike in the same district. The Odesa victim's exact settlement remains unidentified. The Chernihiv victim's age differs between contemporaneous accounts (40/46); preserve as one death. Nizhyn's final toll is seven after rescue operations ended. Initial-record source review: 200/249; 49 remain. P dispositions unchanged.


### Initial-record source-review batch 8 — Dec. 21

Seven further initial entries have been source-content checked: Izium Nov. 27; Krasnopillia Nov. 27; Malyn Nov. 27; Kyiv Solomiansky Nov. 28; Kyiv Sviatoshynsky Nov. 28; Dnipro Polia Avenue Nov. 29; and Kramatorsk shop Nov. 29. Izium's death is confirmed; the six separately reported acute-stress reactions are not fatalities and are not included. Malyn's victim is identified as Andriy Bernatsky. Kyiv's Solomiansky and Sviatoshynsky deaths are separate incidents. Initial-record source review: 207/249; 42 remain. P dispositions unchanged.


### Initial-record source-review batch 9 — Dec. 21

Seven further initial records have been source-content reviewed: Odesa Nov. 29; Vinnytsia region Nov. 29; Zaporizhia Nov. 29; Krasnotorka Nov. 30; Chuhuiv Nov. 30; Dnipro Dec. 1; and Nikopol Dec. 1. The Vinnytsia sources confirm two deaths but do not identify the settlement. The Zaporizhia report confirms one death and a rescued 14-year-old girl. Krasnotorka's civilian-car strike killed three. Chuhuiv's early trapped-person report was superseded by confirmation of one death. Dnipro and Nikopol each had a separate death on Dec. 1: an office-building strike and a garage-cooperative FPV strike. Initial-record source review: 214/249; 35 remain. P dispositions unchanged.


### Initial-record source-review batch 10 — Dec. 21

Seven further December initial entries have been source-content reviewed: Kherson Korabelny Dec. 1; Kyiv combined attack Dec. 1; Kharkiv bus station Dec. 2; Kyiv citywide residual Dec. 2; Kyiv Dniprovskyi infrastructure strike Dec. 2; Kyiv Holosiivskyi district residual Dec. 2; and Kyiv Holosiivskyi roadway-debris site Dec. 2. The Kyiv citywide nine-death total allocates eight to specific incident records and one to an unattributed residual; MIA/SES reports of ten remain unreconciled at victim level, so no tenth death is added. The Holosiivskyi district total of three is reconciled as two at the roadway site plus one district residual, without inventing a site for the latter. The Dniprovskyi three-death final toll includes one person who died later in hospital. Initial-record source review: 221/249; 28 remain. P dispositions unchanged.


### Initial-record source-review batch 11 — Dec. 21

Seven further December initial records have been source-content re-audited: National Opera musician Oleksandr Melnyk; Sviatoshynsky residential-debris incident; Zaporizhia Dniprovsky residential building; separate Oleksandrivsky private-house strike; Kyiv Dec. 3 citywide residual; Oasis shopping centre; and Novooleksandrivka. The Opera death is confirmed. The Sviatoshynsky record's death is not securely attributable to that site: the Kyiv City Military Administration retracted its earlier district fatality notice, and the later hospital-death report does not name the incident site. Preserve the existing P disposition and flag incident attribution for separate adjudication. Patrol Police chief Biloshytsky confirms five deaths at the Zaporizhia Dniprovsky building and one at the separate Oleksandrivsky private house. The current Dniprovsky canonical description contains a stale sentence saying the sixth citywide death was allocated to the building; this conflicts with the source allocation and should be corrected only after P1. The citywide Dec. 3 fifth Kyiv death remains an unattributed residual beyond the four Oasis deaths. Source review: 228/249; 227 verified, one attribution unresolved, 21 remaining. P dispositions unchanged.


### Initial-record source-review batch 12 — Dec. 21

Seven further December initial entries have been source-content reviewed: Sloviansk municipal-utility vehicle Dec. 4; Merefa Dec. 4; Kyiv Dec. 4 evening ballistic attack; Kremenchuk roadway Dec. 4; Shalyhyne cyclist Dec. 4; Izium Lancet strike Dec. 5; and Khmelnytsky district residential strike Dec. 5. Merefa's two victims are identified as mother and daughter. Kyiv's two-death citywide total comprises one identified private-house death and one residual with no site attribution. Kremenchuk's first one-death update was superseded by the final two-death toll. Shalyhyne's cyclist died in hospital. Izium's 14:45 Lancet strike is distinct from the earlier 13:15 no-casualty strike. The Khmelnytsky source does not name the settlement. Source review: 235/249; 234 verified, one attribution unresolved, 14 remain. P dispositions unchanged.


### Initial-record source-review closeout — Dec. 21

All 249 structurally inventoried initial records now have source-content review. Status: 248 source-content reviewed without an unresolved-attribution flag; one source-content-reviewed with unresolved incident attribution (Kyiv Sviatoshynsky Dec. 2); zero awaiting initial-record source review. The final batch verified the Dec. 8 Vinnytsia civilian-infrastructure strike (three deaths) and Zaporizhia regional fatality (one); the Dec. 9 Sloviansk citywide residual and separately attributed FAB-250 death; the Kanivske Dec. 9 civilian-car death; the Krasnopillia Dec. 10 family-car deaths (two women); and the Zaporizhia Dec. 11 municipal-bus toll (20). The Sloviansk residual's site remains unidentified. The municipal-bus strike's district remains unidentified and is kept separate from the earlier minibus incident. This source-review closeout does not certify every source document exhaustively; it establishes a row-level contemporaneous source review for every initial record. The two historical P-membership indeterminacies (Oct. 8 Kyiv morning death; Nov. 12 Bilenke death) remain unchanged. The separate Dec. 2 Sviatoshynsky incident-attribution issue remains open. P dispositions and D/A/P totals unchanged.
