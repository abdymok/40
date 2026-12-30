# Reconciliation resume marker — 30 December 2026

This is the current handover for the `main` branch. It is a data-state marker, not a numbered Stage checkpoint. The latest reconciliation is [Stage 411](STAGE-411-DEC-29-SLOVIANSK-DEC-30-BORYSPIL.md); the preceding reconciliation is [Stage 410](STAGE-410-DEC-29-VOZNESENIVSKY-DORMITORY-FATALITIES.md); the preceding enterprise-strike reconciliation is [Stage 409](STAGE-409-DEC-29-ZAPORIZHIA-ENTERPRISE-FATALITIES.md); the preceding Zaporizhia residential-strike entry is [Stage 408](STAGE-408-DEC-29-ZAPORIZHIA-FATALITY.md); the preceding reconciliation is [Stage 407](STAGE-407-DEC-27-28-FATALITY-RECONCILIATION.md). The former Dec. 5 marker is preserved at [RESUME-2026-12-05-ARCHIVE.md](RESUME-2026-12-05-ARCHIVE.md). The detailed Dec. 23 case reconciliation remains in [Stage 398](STAGE-398-DEC-23-FATALITY-RECONCILIATION.md); the Dec. 25 reconciliation is summarized in the current [ledger README](README.md) and [Method page](../method/).

## Current reconciliation state — 30 December 2026

- Canonical file: [`incidents.json`](incidents.json).
- **353 incident records / 760 documented deaths (D) / 1,007 source records / 446 revisions.** Latest incident date: Dec. 30, 2026.
- **Public minimum (P): ≥703 through Dec. 30.** This is the provisional, selected-incident public minimum, not a complete national count.
- **P1 v2 accepted contribution (A): NOT COMPUTED.** Do not relabel the 668 deaths in records classed wholly civilian as A. The v2 sidecar and explicit quantity allocations have not been completed. Keep D, A and P separate.
- The 673 deaths in wholly civilian records are a descriptive ledger subset. Eight deaths remain unresolved as to civilian status in three records, including the five residual deaths in the Dec. 22 Zaporizhia aggregate.
- Dec. 27–28 fatality reconciliation completed on Dec. 29; the Dec. 29 Zaporizhia Shevchenkivsky residential strike, Dniprovsky enterprise strike and Voznesenivsky dormitory strike add five confirmed civilian deaths (+5 to P and D); the separate Dniprovskyi enterprise strike adds two (+2 to P and D). The separate Dniprovskyi enterprise strike wounded four men; injuries are excluded. See Stage 408. Dec. 27–28 fatality reconciliation: revised Kremenchuk from one to three deaths; added four in Barvinkove, three in Shostka across two sites, two in Slavyanska community and one in Izium. These 12 deaths raise P from ≥681 to ≥693 and D from 738 to 750; the three Dec. 29 Zaporizhia deaths raise P to ≥696 and D to 753; the raw D−P difference remains 57. The four Dec. 28 events are distinct from earlier Novopavlivka, Sloviansk and other records. No injuries or missing persons were added.
- Ten source-backed deaths from Oct. 1–4 were added from the Stage 346 external-discovery supplement on Dec. 28; eight are civilian and two are non-combatant public-service personnel. This increases P by ten. The opening Oct. 1–10 period remains incomplete.
- The public minimum rose from ≥640 to ≥643 through Dec. 23 (+3) after a later audit identified one woman killed in Ukrainske community, one man killed in Dnipro, and one woman who died in hospital after a drone attack in central Kherson.
- The public minimum then rose from ≥643 to ≥649 through Dec. 25 (+6): three Kyiv deaths retained as an unattributed citywide residual against the Patrol Police Department head's ten-death report after seven deaths already represented; one death in Bylbasivka on Dec. 23; and one each in Sloviansk and Malotaranivka on Dec. 24. Do not assign the three Kyiv residual deaths to a bridge or other facility without evidence.
- The Dec. 22 Zaporizhia six-death aggregate is not added on top of the identified 55-year-old woman. The remaining five deaths stay outside the public minimum pending victim-level status and overlap evidence.
- The two deaths in the Dec. 22 Kyiv ballistic attack remain counted under SOP section 101. The second is retained once as a citywide residual pending exact district-level reconciliation. Injuries are excluded.
- The canonical ledger and current deterministic CSV are on `main`. The public combined CSV release remains the dated **23 December** snapshot (307 fatality rows and 956 physical-damage observations); it is not a Dec. 25 combined release. See [DATASETS.md](../DATASETS.md).
- [The 31 December open-items page](../articles/open-items-2026-12-31.html) now reflects the Dec. 29 fatality reconciliation; its remaining damage follow-ups are still open.
- The latest grouped facility audit covers **178 entries through Dec. 16**. The SOP requires the grouped facility audit to be completed through Dec. 29 during the Dec. 29–30 pre-close checks, including duplicate-site review and explicit held/unresolved candidates.
- Private observation-register working branch: `inventory-refresh-2026-12-24`, commit `90d171dee0ac27633fbfe1ab15fa0061eb6c7cf6`, 14 commits ahead of private `main` and not behind it. Its v1.7 source inventory has 710 entries; its working observations have 1,428 rows (1,342 approved, 86 review), including 40 new review/not-sampled candidates. The snapshot pins chronology commit `1f923e6e9075feaae265ec09a99124bdf2578ceb`, which predates the current `40/main` closeout commits. Refresh and revalidate the source snapshot before any later export; do not silently substitute private `main`.
- The private register README says its validation workflow failed before runner allocation and executed no steps. This is not a passing CI result. No new Ladder, Black Square or Kyiv, Interrupted release is authorized until A is certified, observation review and required validation gates are complete, and a release is explicitly approved.
- Kyiv alert working baseline: **534 completed intervals / 17 days, 10 hours, 33 minutes, 10 seconds**, through the Dec. 29, 03:24 all-clear. Six further intervals are reconciled to the Dec. 29, 06:17 Kyiv Digital extract; the 05:45 interval was open at retrieval and is excluded. Twelve Dec. 27–28 intervals are reconciled to Kyiv Digital's official public history. The 02:44–03:00 interval is reported as 15 minutes although displayed endpoints span 16 minutes; the 03:52–05:14 interval is reported as 1 hour, 21 minutes although displayed endpoints span 1 hour, 22 minutes. Both municipal source-reported durations are retained. The 05:33–05:57 interval adds 24 minutes; the 07:32–07:56 interval is reported as 23 minutes despite displayed endpoints spanning 24. No open alert appeared at the Dec. 28, 08:46 retrieval. The fresh rendered source extract is archived at `data/kyiv-digital-history-snapshots/2026-12-28-0732.md`; the earlier 05:29 and 05:10 captures remain unchanged. Do not infer an alert or siren from reports of explosions.
- The Dec. 26 eyewitness entry and Klitschko's 00:37 infrastructure-impact confirmation were merged to `main` in PR #410 at `8e0b6a8541583795993c71b348f3f02ae480c289`; verify the post-merge Pages deployment and live page before calling it published.

## Dec. 19 Zaporizhia additional fatalities — Stage 388

- DSNS reported three people killed and 20 injured in a Dec. 20, 00:26 update. Reuters separately reported two deaths in two Zaporizhia incidents on Saturday, Dec. 19, and one death on Friday, Dec. 18.
- The Friday fatality is already recorded as the 44-year-old man killed in the late-evening Voznesenivsky attack. Add only the two Saturday deaths, recorded at city level because the available reports do not identify the victims or districts.
- The Kyiv Independent noted that overlap between the DSNS aggregate and earlier reported casualties was not fully clear. The DSNS aggregate is retained as corroboration, not added as three additional deaths. Injuries are excluded.
- The provisional public minimum rises from ≥596 to **≥598 through Dec. 19**. Inventory: 277 records / 648 final documented deaths / 844 sources / 361 revisions; raw difference 50.
- See [Stage 388](STAGE-388-CHECKPOINT.md).

## Dec. 19 Cherkasy fatality — Stage 387

- Taburets reported that a 65-year-old man was killed in Cherkasy when a house caught fire after an aerial target fell during the overnight attack. Four people were injured; one was hospitalized and three treated at the scene. Injuries are excluded.
- The same regional report records damage to at least three houses and destruction of another in Cherkasy, broken windows in five apartment buildings, damage to a critical-infrastructure facility in Cherkasy district, and damage to a private civilian enterprise in Uman district.
- Primary source: [Ihor Taburets, official Telegram post 27118](https://t.me/cherkaskaODA/27118), Dec. 19, 05:14 Kyiv time. Corroboration: [RBC-Ukraine](https://newsukraine.rbc.ua/news/russia-attacks-cherkasy-region-with-drones-1797663327.html), Dec. 19, 09:18.
- One civilian death is added to the provisional public minimum, from ≥595 to **≥596 through Dec. 19**. This is separate from the Zaporizhia fatality.
- Inventory: 276 records / 646 final documented deaths / 841 sources / 360 revisions. Raw difference: 50 (646 − 596).
- See [Stage 387](STAGE-387-CHECKPOINT.md).

## Dec. 19 Zaporizhia fatality — Stage 386

- Semikin reported that a 44-year-old man was killed in an attack on Zaporizhia's Voznesenivsky district. The official Telegram post is [here](https://t.me/zoda_gov_ua/70149); Interfax-Ukraine corroborated the report at 02:02 [here](https://interfax.com.ua/news/general/1255004.html).
- The same overnight reporting sequence described a separate attack in Dniprovsky district, damaging three private houses and causing a fire. The fatality is assigned only to the Voznesenivsky incident.
- One civilian death is added to the provisional public minimum, from ≥594 through Dec. 17 to **≥595 through Dec. 19**. Injuries are excluded.
- Inventory: 275 records / 645 final documented deaths / 839 sources / 359 revisions. Raw difference: 50 (645 − 595).
- See [Stage 386](STAGE-386-CHECKPOINT.md).

## Dec. 17 Donetsk region fatalities — Stage 385

- Filashkin’s Dec. 18, 09:42 morning report records one person killed in Sloviansk and one in Troitske during the preceding day. The report does not identify either victim or specify the exact strike or time.
- Primary source: [Vadym Filashkin, Telegram post 20223](https://t.me/VadymFilashkin/20223), Dec. 18, 09:42 Kyiv time.
- Both deaths are assigned to Dec. 17 and recorded separately by settlement. The report also records nine injuries; injuries are not included in the fatality ledger.
- The provisional public minimum rises from ≥592 to ≥594 through Dec. 17. Inventory: 274 records / 644 deaths / 837 sources / 358 revisions; raw difference 50.
- See [Stage 385](STAGE-385-CHECKPOINT.md).

## Dec. 17 Ploske fatality — Stage 383

- Synehubov reported that an 86-year-old man was killed in Ploske, Velykyi Burluk community, during attacks on Kharkiv and eight settlements over the preceding day; two other people were injured.
- Primary source: [Synehubov, Telegram post 28769](https://t.me/synegubov/28769), Dec. 18, 08:28 Kyiv time. The exact time of the fatal strike is not specified.
- The report's preceding-day window is assigned to Dec. 17 for the incident ledger; the chronology item is grouped under Dec. 18, its publication date. This is distinct from the Nov. 17 Ploske fatality involving an 81-year-old woman.
- The provisional public minimum rises from ≥591 to ≥592 through Dec. 17. Inventory: 272 records / 642 deaths / 835 sources / 356 revisions; raw difference 50.
- See [Stage 383](STAGE-383-CHECKPOINT.md).

## Dec. 16 Kharkiv enterprise fatality — Stage 382

- A 57-year-old man rescued from rubble at the production-and-warehouse building in Kharkiv's Kyivsky district on Dec. 17 died in hospital later that evening.
- Primary statement: [Oleh Synehubov, Telegram post 28767](https://t.me/synegubov/28767), Dec. 17, 19:57. Corroboration: [Ukrinform](https://www.ukrinform.ua/rubric-regions/4196469-u-harkovi-pomer-se-odin-postrazdalij-vnaslidok-vcorasnoi-ataki-rf.html), 19:57; [Interfax-Ukraine](https://en.interfax.com.ua/news/general/1254266-amp.html), 19:58. The earlier [Ukrinform rescue update](https://www.ukrinform.net/amp/rubric-ato/4196253-death-toll-from-kharkiv-enterprise-strike-rises-to-three-as-rescuers-recover-another-body-from-rubble.html) identifies the rescue site as the enterprise.
- The existing incident record rises from three to four deaths. The incident date remains Dec. 16; the additional death occurred on Dec. 17. No second record is created.
- Interfax-Ukraine reported the citywide toll from the Dec. 16 attacks as six. The ledger adds only the newly linked death; the remaining aggregate difference is not assigned to a distinct incident without evidence.
- The provisional public minimum rises from ≥590 to ≥591 through Dec. 16. Inventory: 271 records / 641 deaths / 833 sources / 355 revisions; raw difference 50.
- See [Stage 382](STAGE-382-CHECKPOINT.md).

## Dec. 15 Zolochiv community FPV fatality — Stage 381

- Mykola Riabukha, 33, an agricultural machinery operator from Zolochiv community, died in hospital on Dec. 16 after a Russian FPV drone struck equipment while he was loading animal feed on Dec. 15.
- The [Zolochiv Settlement Council statement](https://www.facebook.com/groups/2088160274750979/?hoisted_section_header_type=recently_seen&multi_permalinks=4671432646423716) is linked by [Suspilne Kharkiv, Dec. 16, 23:32](https://suspilne.media/kharkiv/1466490-u-likarni-pomer-zitel-zolocivskoi-gromadi-fpv-dron/); corroboration: [Status Quo, Dec. 17, 00:57](https://www.sq.com.ua/ukr/novini/17.12.2026/rosiyani-fpv-dronom-vbili-colovika-koli-toi-zavantazuvav-korm-dlya-tvarin) and [First Free, Dec. 16](https://1svobodnyi.kh.ua/mehanizator-iz-pysarivky-mykola-ryabuha-pomer-pislya-udaru-rosijskogo-drona/).
- The exact attack village is not specified. Record at Zolochiv community level; do not infer Pysarivka from his workplace. Event date Dec. 15; death date Dec. 16; reconciliation date Dec. 17. No injury count is added.
- The public minimum rises from ≥589 to ≥590. The ledger rises from 271 records / 639 deaths / 824 sources / 353 revisions to **272 / 640 / 828 / 354**. The raw arithmetic difference remains 50 (640 − 590).
- See [Stage 381](STAGE-381-CHECKPOINT.md).

## Dec. 16 Kharkiv fourth fatality — Stage 380

- At 22:11, Kharkiv Regional Military Administration head Oleh Syniehubov reported that rescuers had recovered one body from rubble in Kyivsky district; two more people might remain under rubble. [Official post 28729](https://t.me/synegubov/28729).
- [Ukrinform, Dec. 16, 23:52](https://www.ukrinform.ua/rubric-regions/4196105-kilkist-zagiblih-u-harkovi-zrosla-do-cotiroh.html) reported that the citywide death toll from Dec. 16 attacks had risen to four. The three deaths already recorded were two at the morning industrial site and an 85-year-old woman at a separate residential building.
- Source attribution is unresolved: [NV](https://nv.ua/ukr/ukraine/events/udar-bpla-po-harkovu-zagibli-ta-poraneni-v-kijivskomu-rayoni-mista-50668735.html) links the recovery to the 17:56 drone strike; [Interfax-Ukraine](https://interfax.com.ua/news/general/1253533.html) labels it part of the morning missile strike. [Gwara Media](https://gwaramedia.com/en/russia-bombs-kharkiv-through-the-day-killing-3-injuring-at-least-24-people-photos/) had reported two bodies at the morning industrial site by 17:46. The new record therefore stays at district level and is not assigned to either strike.
- The public minimum rises from ≥588 to ≥589. The ledger rises from 270 records / 638 deaths / 818 sources / 352 revisions to **271 / 639 / 824 / 353**. The raw arithmetic difference remains 50 (639 − 589). No injury figure is added.
- See [Stage 380](STAGE-380-CHECKPOINT.md).

## Dec. 16 Stepne civilian-car fatality — Stage 379

- Zaporizhia Regional Military Administration head Mykhailo Semikin reported that Russian forces attacked a civilian car in Stepne, Zaporizhia district, killing a 10-year-old girl. The official Telegram post is [here](https://t.me/zoda_gov_ua/70068).
- Corroboration: [Ukrinform, Dec. 16, 16:13](https://www.ukrinform.ua/rubric-regions/4195947-na-zaporizzi-rosiani-atakuvali-avto-zaginula-ditina.html); [LB.ua, Dec. 16, 16:04](https://lb.ua/society/2026/12/16/788857_unaslidok_rosiyskogo_teroru.html).
- The death was absent from both the chronology and canonical ledger. It is added once, as a civilian death, with event date Dec. 16 and reconciliation date Dec. 17. No injury count is added.
- The public minimum rises from ≥587 to ≥588. The ledger rises from 269 records / 637 deaths / 815 sources / 351 revisions to **270 / 638 / 818 / 352**. The raw arithmetic difference remains 50 (638 − 588).
- See [Stage 379](STAGE-379-CHECKPOINT.md).

## Dec. 16 Kharkiv Kyivsky-district fatalities — Stage 378

- Kharkiv Regional Military Administration head Oleh Syniehubov reported three deaths across two locations in Kyivsky district. The first morning missile strike hit an industrial area; Gwara Media reported that rescuers recovered two bodies from the industrial-site debris. The regional administration's later account identified a 35-year-old man and a second victim whose identity was still being established.
- A separate 85-year-old woman died from severe burns after being trapped on the ninth floor of a residential building struck by a Russian drone. Mayor Ihor Terekhov and Syniehubov confirmed the death.
- Sources: [Interfax-Ukraine, Dec. 16, 14:39](https://interfax.com.ua/news/general/1253224.html); [Gwara Media, industrial-site report, Dec. 16, 17:46](https://gwaramedia.com/en/russia-bombs-kharkiv-through-the-day-killing-3-injuring-at-least-24-people-photos/); [Gwara Media, residential-building fatality, Dec. 16, 14:31](https://gwaramedia.com/u-budinku-v-kiyivskomu-rajoni-harkova-pislya-ataki-viyavili-zagiblu-zhinku/); [Ukrinform, Dec. 16, 16:12](https://www.ukrinform.ua/rubric-regions/4195946-u-harkovi-kilkist-zagiblih-unaslidok-rosijskih-udariv-zrosla-do-troh-25-postrazdalih.html).
- Reconciliation: increased the existing industrial-site incident from one to two deaths and added one distinct residential-building fatality. Two additional deaths were absent from the prior public minimum and ledger.
- The provisional public minimum rises from ≥585 to ≥587 through Dec. 16. The ledger rises from 268 records / 635 deaths / 810 sources / 349 revisions to **269 / 637 / 815 / 351**. The raw arithmetic difference remains 50 (637 − 587).

## Dec. 16 Lubny district, Poltava region — Stage 377

- Poltava Regional Military Administration head Vitaliy Diakivnych reported that a Russian drone struck a car in Lubny district on Dec. 16, killing two people. The initial reports said two deaths were confirmed and further details were being established.
- Sources: [Ukrinform, Dec. 16, 21:16](https://www.ukrinform.ua/rubric-regions/4196081-rosijskij-dron-vluciv-v-avtivku-na-poltavshini-dvoe-zagiblih.html); [Interfax-Ukraine, Dec. 16, 21:09](https://en.interfax.com.ua/news/general/1253512-amp.html); [Ukrainska Pravda, Dec. 16, 21:37](https://www.pravda.com.ua/eng/news/2026/12/16/8068106/).
- The incident is distinct from the existing Kremenchuk fatality records. Neither death was in the prior public minimum or ledger. Both are added once, with event date Dec. 16 and inclusion update dated Dec. 17.
- The provisional public minimum rises from ≥583 to ≥585 through Dec. 16. The ledger rises from 267 records / 633 deaths / 807 sources / 348 revisions to 268 / 635 / 810 / 349. The raw difference remains 50 (635 − 585), a comparison between datasets with different membership.

## Dec. 16 Zaporizhia Dniprovsky-district fatality — Stage 376

- Zaporizhia Regional Military Administration head Mykhailo Semikin reported that a woman was killed in a Russian attack on the city's Dniprovsky district. His official Telegram post was published at 20:13 on Dec. 16; Interfax-Ukraine reported the statement at 20:22.
- Sources: [Semikin's official post](https://t.me/zoda_gov_ua/70072); [Interfax-Ukraine](https://en.interfax.com.ua/news/general/1253487-amp.html).
- The event date is Dec. 16. It is a separate incident from the existing Mariivka record and is added once to the public minimum.
- The provisional public minimum rises from ≥582 to ≥583 through Dec. 16. The canonical ledger now contains 267 records / 633 final documented deaths / 807 sources / 348 revisions. The raw difference remains 50 (633 − 583), an aggregate comparison between datasets with different membership.
- See [Stage 376](STAGE-376-CHECKPOINT.md).

## Dec. 14 Richky second fatality — Stage 374

- Hryhorov's Dec. 14, 23:29 post reported that a 51-year-old man was killed when a Russian drone struck a private house in Richky community; his 13-year-old daughter was hospitalized with severe burns. [Original official post](https://t.me/hryhorov_oleg/3790).
- Interfax-Ukraine reported on Dec. 15 at 21:06, citing Hryhorov, that the daughter died in hospital. [Interfax-Ukraine](https://en.interfax.com.ua/news/general/1252747.html).
- The existing Dec. 14 incident is revised from one death to two. The original event date and chronology placement are retained; no separate Dec. 15 incident is created. Injuries are not counted.
- The father's death first entered the public minimum on Dec. 15; the daughter's death is included in the Dec. 16 update. `ledger_effective_at` records those inclusion dates separately.
- Current inventory: 266 records / 632 documented deaths / 805 sources / 347 revisions. Public minimum ≥582. Raw difference: 50 (632 − 582).
- See [Stage 374](STAGE-374-CHECKPOINT.md).

## Facility inventory — Dec. 17 audit

- The working facility list contains **178 grouped entries through Dec. 16**: 157 through Dec. 4 plus 21 accepted additions from the Dec. 5–16 reports.
- All 39 indexed chronology reports were screened against the existing list. **21 grouped additions were accepted; 18 reports remain held** because site identity, physical damage, repeat-site status or overlap could not be resolved.
- No existing group was merged or removed. These are grouped editorial entries, not a count of individual buildings or physical assets.
- Full source-by-source dispositions: [FACILITY-AUDIT-2026-12-17.md](FACILITY-AUDIT-2026-12-17.md). The Method page carries the 119 linked entries and labels all 39 screening reports as added or held.
- Do not add held reports without a source that identifies the site or establishes that it is distinct from an existing group.

## Dec. 15–16 Kamianske railway source reconciliation — Stage 373

- Hanzha's Dec. 15, 20:08 post reported a drone attack on railway infrastructure in Kamianske district and said casualty information was being clarified. [Official post](https://t.me/dnipropetrovskaODA/34027).
- Hanzha's Dec. 16, 07:32 regional summary reported two deaths across Dnipropetrovsk region: one person killed in the Kamianske district railway attack and a 37-year-old woman killed in Dnipro. The Dnipro woman is already recorded separately under Dec. 15. [Official summary](https://t.me/dnipropetrovskaODA/34032).
- The prior Stage 372 entry describing an additional two-death Kamianske drone attack was unsupported by this source sequence. Its record and three mismatched source references have been removed. The railway fatality remains one civilian death, and its incident date is corrected to Dec. 15.
- Current inventory: 266 records / 631 documented deaths / 804 sources / 346 revisions. Public minimum remains ≥581. Raw difference: 50 (631 − 581).
- Stage 372 is retained as a superseded historical checkpoint. See [Stage 373](STAGE-373-CHECKPOINT.md).

## Dec. 16 source and inclusion closeout — Stage 371

- The Dec. 9 Chernihiv shopping-centre death is now supported by direct posts from the National Police, Chernihiv City Council and City Military Administration head Dmytro Bryzhynskyi. The public 523 subtotal through Dec. 9 and 525 subtotal through Dec. 10 (two Sloviansk deaths) show that Chernihiv was not included. The historical-membership question is closed as excluded; no public figure changes.
- Ukrzaliznytsia identified the Dec. 16 Kamianske victim as an assistant driver of a commuter electric train on the Prydniprovska Railway. MIC identifies the fatal attack as occurring in Kamianske district. The death is classified as civilian and included in the Dec. 16 public minimum, now ≥581.
- The fourth victim of the Dec. 11 Kyiv car explosion was later identified as Serhii Ohii, who had served in the National Guard until June 2025. The four deaths remain outside the Russian-strike public minimum because the incident was separate from a Russian attack.
- Current inventory: 266 records / 631 deaths / 803 sources / 345 revisions. Public minimum ≥581. Raw difference: 50.

## Dec. 14 public-minimum backfills and gap bridge — Stage 370

- Three deaths already included in the Dec. 14 public minimum were missing from the incident ledger: Oksana Holoveshkina in Pokrovske community, a 50-year-old man killed in a separate railway-infrastructure strike in Dnipro, and a man killed at a private enterprise in Dnipro.
- The regional administration's direct posts and its Dec. 14 operational summary distinguish the three incidents. Ukrainska Pravda and Ukrinform provide corroborating reports.
- Added three separate civilian incident records with the event date Dec. 14 and `ledger_effective_at: 2026-12-14`. No public-minimum change.
- Current inventory: 266 records / 631 deaths / 803 sources / 345 revisions. Public minimum is ≥581. Raw difference: 50.
- The 08:41:55Z Dec. 16 snapshot was 615 ledger deaths against public ≥574. The subsequent seven-death Kyiv ledger entry had already been counted publicly. See [Stage 370](STAGE-370-GAP-BRIDGE.md) for the complete bridge.

## Dec. 10 Krasnopillia family-car deaths — Stage 369

- Sumy Regional Military Administration head Oleh Hryhorov confirmed on Dec. 11 that two women aged 41 and 22 were killed in the Dec. 10 drone strike on a civilian family car in Krasnopillia community. Two men aged 18 and 20 were injured.
- Official follow-up: [Hryhorov, Telegram post 3758](https://t.me/hryhorov_oleg/3758). Corroborating report: [Suspilne Sumy, Dec. 11](https://suspilne.media/sumy/1463907-rosijskij-dron-atakuvav-civilnu-avtivku-z-rodinou-u-krasnopilskij-gromadi-poperedno-e-zagibli-ta-poraneni/).
- The deaths are added to the existing Dec. 10 incident record and first included in the public minimum on Dec. 11. The running minimum for Dec. 11 rises from ≥555 to ≥557. The current public minimum rises from ≥578 to ≥580.
- The record remains one incident with two deaths. The ledger now contains 263 records / 628 deaths / 790 sources / 342 revisions.
- See [Stage 369](STAGE-369-CHECKPOINT.md) for the evidence and accounting note.

## Dec. 16 Mariivka fatality — Stage 368

- Zaporizhia Regional Military Administration reported that a 56-year-old man was killed when Russian forces struck a private home in Mariivka, Zaporizhia district.
- Official post: [Telegram post 70046](https://t.me/zoda_gov_ua/70046), published Dec. 16 at 12:16 Kyiv time.
- The incident is classified as civilian and adds one death to the provisional public minimum, from ≥577 to ≥578.
- One record, one death, one source and one revision are added: 263 records / 626 deaths / 788 sources / 341 revisions.
- See [Stage 368](STAGE-368-CHECKPOINT.md) for the evidence and accounting note.

## Dec. 15 Sumy fatality — Stage 367

- Sumy Regional Military Administration head Oleh Hryhorov reported that a Russian drone struck a private house in Richky community, Sumy district. A 51-year-old man was found dead during the response. His 13-year-old daughter suffered severe burns and was hospitalized.
- Official post: [Telegram post 3790](https://t.me/hryhorov_oleg/3790), published Dec. 14 at 23:29 Kyiv time.
- The event date is Dec. 14 in the incident ledger. The chronology entry is placed under Dec. 15 because the report was missed in the previous day's update.
- The public minimum rises from ≥563 through Dec. 14 to ≥564 through Dec. 15. The daughter's injuries are excluded from the death count.
- One record and one death are added to the ledger: 256 records / 611 deaths / 778 sources / 333 revisions.
- See [Stage 367](STAGE-367-CHECKPOINT.md) for the evidence and accounting note.

## Dec. 14 reconciliation — Stage 366

- The Dnipro electric-locomotive attack killed one woman and injured two other women. Hanzha's 09:06 post is [here](https://t.me/dnipropetrovskaODA/33983). The death was already included in the public minimum of 557. The ledger entry is a backfill, not another public addition.
- Filashkin's 10:16 update reported three deaths in Donetsk region on Dec. 13: two in Yasnohirka and one in Kramatorsk. [Official source](https://t.me/VadymFilashkin/20079). These raise the public minimum from 557 to 560.
- The three incidents add four documented deaths to the ledger, bringing it from 252 records / 606 deaths to 255 / 610. Sources rise from 774 to 777 and revisions from 329 to 332.
- The Method page, README, incident CSV, daily totals, and this resume marker have been updated in the same commit.
- See [Stage 366](STAGE-366-CHECKPOINT.md) for the complete evidence and accounting note.

## Do not conflate these datasets

- The public running minimum is 560 through Dec. 14. It is a selected-incident minimum, not a complete national count.
- The incident ledger is 610 documented deaths across 255 records. It includes entries whose historical public-minimum membership is indeterminate or excluded, and therefore is not the dashboard total.
- The 50-death arithmetic difference is a net comparison between datasets with different membership. It does not identify 50 specific people.
- The v1.0.3 review release is immutable and pinned to 241 incidents / 567 deaths / 751 sources / 318 revisions. It is not the current main ledger.
- PR #196 remains a conflicting draft. Do not merge or force-push it until the divergent records are reconciled.

## Latest additions — 30 December

- Added two civilian deaths in Sloviansk on Dec. 29 after Interfax-Ukraine and LB.ua reports. These are separate from the Dec. 26 Sloviansk airstrikes.
- Added one civilian death in Boryspil on Dec. 30 after RBC-Ukraine and Al Jazeera reports, both citing Kyiv Regional Military Administration head Tymur Tkachenko.
- Totals: 353 records, 760 documented deaths, 1,007 source records, 446 revisions, 673 wholly civilian deaths; public minimum ≥703 through Dec. 30. D−P remains 57.

## Validation

Run:
```bash
python3 scripts/validate_fatality_ledger.py
python3 scripts/export_fatality_ledger.py --check
python3 scripts/check_chronology.py
```
Then verify the corresponding GitHub Actions checks and Pages deployment. Do not describe the Method page as live until the Pages deployment succeeds.

## Editorial close-out — Dec. 17

- The chronology's 36 long update-history notes have been moved to a collapsible archive on [Changes and corrections](../articles/changes.html#transferred-chronology-notes). The chronology now carries a short link to the change log.
- The facility audit through Dec. 16 is complete: 21 additions accepted, 18 reports held, 178 grouped entries. See [FACILITY-AUDIT-2026-12-17.md](FACILITY-AUDIT-2026-12-17.md).

## Next work

1. Dec. 20–24: complete the chronology-to-ledger crosswalk. Match every death contributing to the ≥581 public minimum to a chronology entry and a canonical incident record; distinguish incident-level entries from aggregate reports and preserve historical-inclusion decisions.
2. Check every facility-list link and source link. Reopen one of the 18 held facility reports only if a primary source identifies the site or establishes that it is distinct from an existing group.
3. Dec. 29–30: archive key sources and settle which Kyiv alert tracker governs the final interval series.
4. Continue the PR #196 divergence review without merging or force-pushing.
5. Keep v1.0.3 immutable. Create a later derived snapshot only when the source and public-inclusion records are ready.
6. Preserve the distinction between final incident toll, public-minimum contribution and historical inclusion in every later update.
