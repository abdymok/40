# Public-to-ledger reconciliation — Dec. 5, 2026

# Stage 339 — six omitted fatality incidents from Dec. 4–5

Date: Dec. 5, 2026

## Incident additions

A comparison of the current chronology with the incident ledger found six fatality incidents that had not yet been recorded. The events occurred on Dec. 4 and Dec. 5. Each record was checked against the existing incident IDs and source set before addition.

1. **Rivne, Dec. 5:** one 47-year-old man was killed when a Russian jet-powered drone struck the grounds of a service centre. The National Police reported the death and damage to the building and vehicles. Ukrinform had reported the OVA's initial confirmation.
2. **Kvasyliv, Rivne district, Dec. 5:** a separate drone strike on a private household killed an 82-year-old man and injured a 75-year-old woman. The National Police reported the household strike. A later OVA update, reported by Ukrinform, identified Kvasyliv as the location. This is distinct from the fatal strike on the service centre in Rivne city.
3. **Izium, Dec. 5:** a Lancet struck central Izium at 14:45, killing one person and injuring two. The City Military Administration distinguished this from an earlier 13:15 strike that caused property damage but no reported casualties.
4. **Kremenchuk, Dec. 4:** a Russian drone struck a roadway, killing two people. The Poltava Regional Military Administration reported 12 injured, including four children.
5. **Shalyhyne community, Dec. 4:** a drone attacked a 68-year-old man riding a bicycle. He died in hospital from his injuries, according to the Sumy Regional Military Administration.
6. **Sloviansk, Dec. 4:** an FPV drone struck a municipal utility vehicle belonging to Blahoustrii. A 38-year-old employee was killed and another worker injured, according to the Sloviansk City Military Administration.

Six deaths are confirmed civilian or other non-combatant deaths. The Izium City Military Administration's report does not identify the victim's civilian or military status, so that death is recorded in the ledger with `scope_classification: unresolved` and excluded from the public minimum pending clarification. Injuries are excluded. The two Rivne deaths are separate incidents because they occurred at separate locations. The Izium death is assigned only to the 14:45 strike, not to the earlier property-damage strike. The Dec. 4 incidents retain their incident date even where a later report supplied additional confirmation.

## Source records

- Rivne service centre: [National Police of Ukraine, Dec. 5, 17:25](https://npu.gov.ua/news/na-rivnenshchyni-vnaslidok-vorozhoi-ataky-zahynuly-dvoie-liudei-shche-dvoie-travmovani); [Ukrinform, Dec. 5, 17:00](https://www.ukrinform.net/rubric-ato/4192057-civilian-killed-another-injured-in-russian-attack-on-rivne.html).
- Kvasyliv private household: [National Police of Ukraine, Dec. 5, 17:25](https://npu.gov.ua/news/na-rivnenshchyni-vnaslidok-vorozhoi-ataky-zahynuly-dvoie-liudei-shche-dvoie-travmovani); [Ukrinform, Dec. 5, 18:25](https://www.ukrinform.net/rubric-ato/4192075-death-toll-from-russian-attacks-in-rivne-region-rises-to-two.html).
- Izium: [Interfax-Ukraine, Dec. 5, 16:24](https://en.interfax.com.ua/news/general/1247707.html); [Suspilne Kharkiv, Dec. 5](https://suspilne.media/amp/kharkiv/1461678-rosiani-dvici-vdarili-lancetami-po-izumu-5-grudna-odna-ludina-zaginula/).
- Kremenchuk: [Ukrinform, Dec. 4, 19:33](https://www.ukrinform.net/rubric-ato/4191838-russian-strike-on-kremenchuk-kills-two-injures-12.html); [RBC-Ukraine, Dec. 4, 21:08](https://newsukraine.rbc.ua/news/russian-drone-strikes-road-in-ukraine-s-kremenchuk-1796400975.html).
- Shalyhyne: [Interfax-Ukraine, Dec. 4, 20:28](https://interfax.com.ua/news/general/1247484-amp.html); [Ukrinform, Dec. 4, 21:57](https://www.ukrinform.net/rubric-ato/4191865-russian-forces-deliberately-kill-cyclist-with-drone-in-sumy-region.html).
- Sloviansk: [Ukrinform, Dec. 4, 17:50](https://www.ukrinform.net/rubric-ato/4191793-russian-drone-strikes-municipal-workers-vehicle-in-sloviansk-killing-one-injuring-another.html); [Hromadske, Dec. 4, 18:15](https://hromadske.ua/en/rehiony/275525-russian-drone-kills-municipal-worker-heading-to-repair-war-damage-in-sloviansk).

## Reconciled totals

The six confirmed civilian deaths increase the public running minimum from 507 to 513. The seventh recorded death, in Izium, remains scope unresolved and is excluded from the public minimum. The incident ledger rises from 556 to 563. The six new incident records and 12 source records bring the ledger to 238 incidents and 748 sources. Six revisions are added, bringing the revision history to 315 entries: 256 with non-null `ledger_effective_at` and 59 null. The raw public-to-ledger difference is now 50, comprising the pre-existing 49-death arithmetic bridge plus one scope-unresolved death. No historical-inclusion case is opened or closed.

| Measure | Before | After |
|---|---:|---:|
| Public running minimum | 507 | 513 |
| Incident-ledger deaths | 556 | 563 |
| Incident records | 232 | 238 |
| Source records | 736 | 748 |
| Revision entries | 309 | 315 |
| Dated revisions | 250 | 256 |
| Null-effective revisions | 59 | 59 |
| Raw arithmetic difference | 49 | 50 |

Daily incident-ledger totals are now Dec. 4: five records and eight deaths; Dec. 5: six records and ten deaths. The incident CSV and daily totals CSV were regenerated from `incidents.json`.

## Validation

GitHub Actions on the final PR #182 head passed fatality-ledger and revision-history validation, exact incident CSV parity, chronology validation and the GitLab backup. The PR remains open and unmerged. GitHub Pages deployment has not run. No force push was used.


## Stage 338 — Zaporizhia fatalities and Kyiv alert reconciliation

Date: Dec. 5, 2026

Two distinct Zaporizhia Regional Military Administration reports were reconciled and added as separate incident records.

- Shevchenkivsky district, Zaporizhia: OVA post 69604 at 13:59 reported two people killed and two possibly under rubble. Follow-up post 69605 at 14:39 raised the toll to three. Post 69613 at 14:59 raised it to four. The four deaths are recorded once in incident `UA-ZAP-ZAPORIZHIA-SHEVCHENKIVSKY-2026-12-05-RESIDENTIAL-STRIKES`, supported by all three successive official updates.
- Balabyne, Zaporizhia district: OVA post 69618 at 15:45 reported that a FAB-3000 struck the radiation-protection shelter formerly used as an underground school and humanitarian hub. The facility had been closed, was empty, and all 80 families with children had been evacuated. Two people nearby were killed. The deaths are recorded in separate incident `UA-ZAP-BALABYNE-2026-12-05-FAB-3000-SHELTER`.

The two records add six civilian deaths to the public running minimum and incident ledger. The initial Shevchenkivsky toll of two, the subsequent toll of three, and the final toll of four are successive updates to one incident, not additive counts. The two Balabyne deaths are a separate event.

| Measure | Before | After |
|---|---:|---:|
| Public running minimum | 501 | 507 |
| Incident-ledger deaths | 550 | 556 |
| Incident records | 230 | 232 |
| Source records | 732 | 736 |
| Revision entries | 307 | 309 |
| Net arithmetic difference | 49 | 49 |

The Dec. 5 daily incident-ledger total is now three records and seven deaths, including the previously recorded Khmelnytsky district death. The incident CSV and daily totals were regenerated from `incidents.json`. The chronology dashboard now shows ≥507 through Dec. 5.

### Kyiv air-alert reconciliation

The previous completed baseline was 440 completed citywide alerts and 348 hours, 49 minutes, 46 seconds through the Dec. 4, 22:18 all-clear. The Dec. 5 alert beginning at 03:39 remained one continuous interval through status transitions at 06:13 and 06:42; these were not separate alerts. It ended at 09:21. Two further citywide intervals ran from 09:49 to 10:06 and from 13:50 to 14:04. The alerts.in.ua SITREP at 20:24 reports three Kyiv alerts totalling 6 hours, 13 minutes for Dec. 5 and no active Kyiv citywide alert. Adding three completed intervals and 373 minutes to the previous baseline gives 443 completed alerts and 355 hours, 2 minutes, 46 seconds (14 days, 19 hours, 2 minutes, 46 seconds) through the Dec. 5, 14:04 all-clear. The one-minute difference between the AERIS first-interval display and the alerts.in.ua daily aggregate is disclosed; the alerts.in.ua daily aggregate is retained for the dashboard duration.

Sources: [Zaporizhia OVA, 13:59](https://t.me/zoda_gov_ua/69604), [14:39](https://t.me/zoda_gov_ua/69605), [14:59](https://t.me/zoda_gov_ua/69613), [15:45](https://t.me/zoda_gov_ua/69618); [alerts.in.ua SITREP, Dec. 5, 20:24](https://alerts.in.ua/llm); [AERIS Kyiv event log](https://aeris-app.com/live/kyiv).

## Stage 337 — Khmelnytsky district residential strike

At 09:52 Kyiv time on Dec. 5, Khmelnytsky Regional Military Administration reported that a Russian attack on a residential area in Khmelnytsky district struck a residential building and killed a woman born in 1957. The post also reported one injured person. The exact settlement was not specified, so the incident is recorded at district level.

Added incident record `UA-KHM-KHMELNYTSKY-DISTRICT-2026-12-05-RESIDENTIAL-STRIKE` with one civilian fatality and the official source `KHMELNYTSKY-ODA-12628-2026-12-05-0952` ([Khmelnytsky Regional Military Administration, Dec. 5, 09:52](https://t.me/khmelnytskaODA/12628)). The death is added once to the public running minimum and ledger. The injury is excluded from fatality totals.

| Measure | Before | After |
|---|---:|---:|
| Public running minimum | 500 | 501 |
| Incident-ledger deaths | 549 | 550 |
| Incident records | 229 | 230 |
| Source records | 731 | 732 |
| Revision entries | 306 | 307 |
| Net arithmetic difference | 49 | 49 |

The Dec. 5 daily incident-ledger total is one record and one death. The incident CSV and daily totals were regenerated from `incidents.json`. The chronology dashboard now shows 501 through Dec. 5.

# Stage 336 — withdraw unsupported Dec. 4 morning Kyiv fatality record

Date: Dec. 5, 2026

The Dec. 4 chronology entry “Four killed in Kyiv attack” and incident record `UA-KYI-KYIV-2026-12-04-CITYWIDE-RESIDUAL` were unsupported as a distinct Dec. 4, 2026 event. The linked KMVA posts 13779 and 13781 resolve to the Aug. 28, 2025 channel sequence, not Dec. 4, 2026. The remaining Klymenko post reference did not independently establish a separate Dec. 4, 2026 incident. The four-death record and its +4 revision were removed from the incident JSON, CSV and public running minimum. No substitute event or date is inferred.

The correction changes the current figures as follows:

| Measure | Before | After |
|---|---:|---:|
| Public running minimum | 502 | 498 |
| Incident-ledger deaths | 551 | 547 |
| Incident records | 229 | 228 |
| Source records | 734 | 730 |
| Revision entries | 306 | 305 |
| Net arithmetic difference | 49 | 49 |

The Dec. 4 daily ledger total is now one incident record and two deaths. The Dec. 4 evening ballistic-attack record remains: one death is attributed to the Dniprovsky district house where a body was found under rubble, and the second remains a single citywide residual because its location is not established. The chronology wording and ledger description now distinguish those allocations.

The dashboard fatality baseline is explicitly Oct. 10. The Kyiv alert count remains 440 completed intervals since Oct. 10, with 348 hours, 49 minutes and 46 seconds through the Dec. 4, 22:18 all-clear. A separate alert began at 03:39 on Dec. 5. The supplied tracker shows transitions at 06:13 and 06:42 without an all-clear, so this remains one ongoing interval and is not added to the completed count or duration.

This correction does not reopen the completed W49–W53 samples or Stages 289–335. Reopen only if primary evidence establishes a distinct Dec. 4, 2026 event.

## Stage 330 — final validation and deployment

Final fatality-ledger validation and CSV consistency checks passed. Chronology validation passed. GitLab backup of main and tags passed. The GitHub Pages build and deployment passed. The live [Method page](https://abdymok.github.io/40/method/) was checked after deployment and displays 502 public deaths, 551 ledger deaths, a raw difference of 49, 229 incident records, 726 source records and zero active historical-inclusion investigations. The two +1 historical-membership cases remain closed as indeterminate. No totals changed.

The reconciliation is complete. Do not repeat Stages 289–330 unless new primary evidence changes one of the eight undated source identities, either indeterminate membership case or the DTEK Odesa overlap review.

## Stage 328 — independent bridge test completed, Bilenke closed indeterminate

The incident data contain 306 revision entries: 247 dated and 59 null. The 59 null entries comprise 51 numeric revisions (+95 net) and eight event-date revisions. The numeric set independently reconciles as 35 established exclusions (+47), 12 interim/superseded toll revisions (+50), two downward corrections (−4) and two historical-membership cases closed as indeterminate (+2). The dated numeric revisions contribute +456. The ledger total is 456 + 95 = 551. This independently checks the ledger's internal revision arithmetic, but it does not independently reconstruct the public minimum of 502. Null-effective interim/superseded revisions and corrections cannot simply be treated as public additions. Stage 156 explicitly keeps null revision arithmetic separate from the public-to-ledger gap calculation. The 47 established exclusions plus two indeterminate +1 cases sum to 49, matching the raw difference arithmetically but not proving either indeterminate case's public membership.

The Stage 171 carry-forward bridge also sums to 49: +32 +5 +9 +1 +1 −3 −3 −1 −1 +9. Its +9 is the Nov. 27–Dec. 3 widening and its −8 corrects earlier public-only or overstated components. These are a separate time-based decomposition and must not be added again to the revision-class totals. The Nov. 12 Bilenke death is not separately identified in the Stage 171 components. The available Suspilne, city-administration and police reports do not provide a victim-level match or an unrounded public subtotal. Stage 328 therefore closes Bilenke as indeterminate, alongside the Oct. 8 Kyiv case. The register now has zero active investigations and two closed indeterminate +1 cases. The raw 502/551/49 totals do not change. See [Stage 328](STAGE-328-CHECKPOINT.md), [historical-inclusion register](HISTORICAL-INCLUSION-QUEUE.md) and [Method page](../method/).


## Stage 327 — independent bridge test finds unresolved Bilenke membership

The raw comparison remains **502 public / 551 ledger / 49 difference**. The existing Stage 171 conditional component list totals 49, but it predates the Nov. 12 Bilenke record added in Stage 200. Stage 200 classified that death as an established exclusion. Stage 327 reopens the membership question because the official counts conflict: Kramatorsk's city administration reported four deaths in the city, while the regional police tally reported three in Kramatorsk and one in Bilenke. The public 288→292 increment is attributed to the four-death city report. The surviving sources do not establish whether the Bilenke victim is within that four-person public increment or is an additional fifth death.

If already included in the public four, the prior conditional bridge remains 49 and matches the observed gap. If not included, the bridge is 50 and the unexplained residual remains −1. Keep the incident in the ledger and ledger_effective_at null. Do not alter either total or apply a balancing adjustment. The historical-inclusion register now has one active case (Bilenke) and one closed indeterminate case (Kyiv, Oct. 8). See [Stage 327](STAGE-327-CHECKPOINT.md) and the updated [historical-inclusion register](HISTORICAL-INCLUSION-QUEUE.md).


## Stage 326 — DTEK Odesa facility-overlap audit formally closed

The DTEK Odesa overlap review is closed at the evidence limit. The reports support three possible repeat-site clusters (southern Odesa, northern Odesa/Podilsk, and an unnamed Odesa-city substation) but provide no common asset name, address, substation ID or direct operator confirmation. Keep the event reports separate and do not merge physical facilities. The Nov. 24 Podilsk production site is not the same identified location as the Reuters footage of a substation in Odesa city. The Chumka identification remains only a compatible lead. The facility inventory remains **157 grouped entries**, unchanged. Full disposition and source links: [Stage 326](STAGE-326-CHECKPOINT.md) and [Dec. 5 facility audit addendum](FACILITY-AUDIT-2026-12-05.md).

## Stage 325 — Oct. 8 historical-inclusion question formally closed

Stage 229 had already completed the source search and concluded that the Oct. 8 Kyiv morning death's membership in the Oct. 11 ≈80 subtotal cannot be established from surviving records. Stage 325 updates the register to show **zero active investigations and one formally closed indeterminate +1 revision**. The death is established and distinct from the three Solomiansky shop victims, but its exact site and membership in the selected subtotal remain unknown. The seven selected rows sum to 82; adding the citywide row gives 83, and both fit the rounded ≈80 label. Keep `ledger_effective_at` null. Do not add or subtract a death, change the public minimum of 502, or adjust the 49-death conditional bridge. Reopen only if an unrounded Oct. 11 working tally, private project ledger or equivalent direct record is recovered. See [Stage 325](STAGE-325-CHECKPOINT.md) and [Stage 229](STAGE-229-CHECKPOINT.md).

## Stage 324 — four final source dates and one identity mismatch

Set date-only publication dates for the Volyn OVA Lutsk update (Oct. 14), Lozova mayor's fifth-market-fatality update (Oct. 25), Kramatorsk City Council post 28691 (Nov. 24), and DSNS Izium post 81700 (Nov. 27). Flag Syniehubov post 27017 as an unresolved identity mismatch: Suspilne's contemporaneous page links posts 27038 and 27040 instead. The null source-date count falls from 12 to 8. The eight remaining records are documented in [Stage 324](STAGE-324-CHECKPOINT.md); they should remain null unless exact source identity/date evidence emerges.

## Stage 323 — five additional source dates

Set date-only publication dates for the Kharkiv prosecutor's Chervona Khvylia post (Nov. 17), the Zaporizhia prosecutor's Khortytsky report (Nov. 16), Suspilne Kherson's Berislav district report (Nov. 14), the project's Nov. 17 change-log entry, and the Nov. 24 chronology entry (first added in commit `fa571ddb` at 07:06:51 UTC). The null source-date count falls from 17 to 12. No incident or death totals change. See [Stage 323](STAGE-323-CHECKPOINT.md).

## Stage 322 — nine November source dates

Set publication dates for the four incident references sharing Filashkin post 19038 (Nov. 3), Tkachenko post 3085 (Nov. 9), Terekhov post 4988 (Nov. 11), DSNS post 20355 (Nov. 11), and Zaporizhia ODA posts 69069 and 69096 (Nov. 16). All are date-only, with no intermediary timestamps transferred. The null source-date count falls from 26 to 17. The Yahotyn Tkachenko post 3088 remains undated because the contemporaneous article links to a different Kyiv ODA post 65397. See [Stage 322](STAGE-322-CHECKPOINT.md).

## Stage 321 — eight November source dates

Set date-only publication dates for Hanzha's Nov. 3 Dnipro update, the Kharkiv prosecutor's Nov. 7 Bezruky report, Filashkin's Nov. 11 Kramatorsk/Sloviansk update (two incident references), Klitschko's Nov. 12 Solomiansky follow-up, Filashkin's Nov. 14 Yasna Polyana update (event Nov. 13), Odesa ODA's Nov. 13 casualty update, and Tkachenko's Nov. 19 Horenychi report. The source date is kept distinct from the event date. The null source-date count falls from 34 to 26. No incident or death totals change. See [Stage 321](STAGE-321-CHECKPOINT.md).

## Stage 320 — two Dnipro dates and one source-ID mismatch

Set date-only publication dates for Hanzha post 33400 (`2026-11-16`, 18:30 in the original channel sequence) and post 33413 (`2026-11-17`, 06:29 in the original channel sequence). The original Telegram page does not state a timezone, so only calendar dates are stored. Also flagged ZOVA post 69071 as an identity mismatch: the linked post is a bridge-closure notice, not the Khortytskyi casualty update. Its publication date remains null pending identification of the correct source. The null source-date count falls from 36 to 34. No incident or death totals change. See [Stage 320](STAGE-320-CHECKPOINT.md).

## Stage 319 — six late-November/December source dates

Set date-only publication dates for Odesa MVA posts 3799 and 3801 (Nov. 29), Zaporizhia ODA post 69403 (Nov. 29), Fedorov post 49302 (Nov. 29), and Ukrzaliznytsia post 8695 (Nov. 24), each identified by contemporaneous reporting. Set the exact UTC timestamp `2026-12-01T05:28:00Z` for Kherson prosecutor post 11948 using the original-channel archive. The null source-date count falls from 42 to 36. No incident or death totals change. Stages 317–318 had unrelated chronology validation failures because the main chronology exceeded its byte limit; ledger and backup checks passed. See [Stage 319](STAGE-319-CHECKPOINT.md).

## Stage 318 — seven October source dates

Set date-only publication dates for Klitschko post 7929 (Oct. 21), Filashkin posts 18902 (Oct. 26), 18922 (Oct. 27, three incident references) and 18948 (Oct. 28), and Terekhov post 4902 (Oct. 28). These are source publication dates, not event dates. Ukrainska Pravda and Ukrinform corroborate the exact source identity where linked; the Filashkin notes explicitly identify the dated morning reports. The null source-date count falls from 49 to 42. No incident or death totals change. Stage 317's chronology check failed on an unrelated 130-byte page-size overage; the ledger check passed. See [Stage 318](STAGE-318-CHECKPOINT.md).

## Stage 317 — Pavlohrad official source date

Set date-only publication date `2026-11-14` for `PAVLOHRAD-ODA-2026-11-14`. The original Dnipropetrovsk ODA Telegram channel page for post 33335 explicitly dates the summary to Nov. 14 and includes the fatality. The null source-date count falls from 50 to 49. No incident or death totals change. See [Stage 317](STAGE-317-CHECKPOINT.md).

## Stage 316 — two exact Kyiv/Kherson source dates

Set date-only publication dates for Klitschko post 8105 (Solomiansky, Nov. 12) and Prokudin post 16451 (Sadove, Nov. 16). Contemporaneous reports directly link the exact Telegram posts; no intermediary timestamp is transferred. The null source-date count falls from 52 to 50. No incident or death totals change. See [Stage 316](STAGE-316-CHECKPOINT.md).

## Stage 315 — two exact regional Telegram posts

Set date-only publication dates for Odesa City Military Administration post 3626 (Nov. 7) and Dnipropetrovsk Regional Military Administration post 33506 (Nov. 21). Contemporaneous reports directly link each exact post; no intermediary timestamp is transferred to Telegram. The null source-date count falls from 54 to 52. No incident or death totals change. See [Stage 315](STAGE-315-CHECKPOINT.md).

## Stage 314 — four exact official Telegram dates

Set date-only publication dates for DSNS post 81619 (Bylbasivka, Nov. 26), Dnipropetrovsk ODA post 33628 (Kryvyi Rih, Nov. 27), Izium CMA post 49699 (Nov. 27), and Kharkiv Regional Prosecutor's Office post 31479 (Nov. 26). The original channel pages and contemporaneous reporting identify the exact posts. Their timezone conventions are not established, so only calendar dates are stored. The null source-date count falls from 58 to 54. No incident or death totals change. See [Stage 314](STAGE-314-CHECKPOINT.md).

## Stage 313 — two Nov. 26 regional reports

Set date-only `published_at: 2026-11-26` for the Odesa Regional Military Administration post 22878 and Zaporizhia Regional Military Administration post 69360. A same-day live report links each exact official post and attributes the respective fatality to the regional administration. The liveblog's displayed times are not assigned because its timezone is not stated. The null source-date count falls from 60 to 58. No incident or death totals change. See [Stage 313](STAGE-313-CHECKPOINT.md).

## Stage 312 — four additional date-only sources

Added date-only publication dates for the direct Hanzha Nov. 8 Nikopol post, Tkachenko's Nov. 22 Dymer and Vyshneve updates, and Syniehubov's Nov. 25 Fedorivka post 28015 (directly linked by Ukrainska Pravda). No time is transferred from intermediary articles or uncertain channel mirrors. The null source-date count falls from 64 to 60. Incident and death totals are unchanged. The Podilskyi Klitschko source ID 8180 remains unresolved because the contemporaneous Interfax report links to 8186 instead. See [Stage 312](STAGE-312-CHECKPOINT.md).

## Stage 311 — four directly dated reports

Added publication metadata for four previously undated sources: UNN's Odesa report (`2026-11-29T02:54:00+02:00`), UNN's Zaporizhia report (`2026-11-29T03:01:00+02:00`), Reuters' Vinnytsia-region coverage (`2026-11-29`, date only because no timezone is stated), and the Kharkiv Regional Military Administration's Izium summary (`2026-11-27T09:22:00+02:00`). All dates/times come from the original publisher pages. The null source-date count falls from 68 to 64. Incident and death totals are unchanged. See [Stage 311](STAGE-311-CHECKPOINT.md).

## Stage 310 — Synelnykove follow-up Telegram date

Set date-only `published_at: 2026-10-25` for `SYNELNYKOVE-HANZHA-2026-10-25-32831`. A Telegram-channel archive mirror identifies the exact post 32831, reproduces the hospital-death update and dates it Oct. 25. Its displayed time (07:52) differs from an earlier working note (08:52), and the time convention cannot be reconciled, so no time is assigned. The source-date audit falls from 69 to 68 null records. No incident, death, revision, public-minimum or CSV-exported value changes. See [Stage 310](STAGE-310-CHECKPOINT.md).

## Stage 309 — first two source-date recoveries

Set date-only `published_at: 2026-10-24` for `SYNELNYKOVE-HANZHA-2026-10-24-32827`. Interfax-Ukraine's 21:20 report on Oct. 24 directly links the exact ODA Telegram post. The article timestamp is not transferred to Telegram. Set date-only `published_at: 2026-10-25` for `KHARKIV-NOVOBAVARSKY-TEREKHOV-2026-10-25-4864`. Interfax-Ukraine's 00:28 report on Oct. 25 directly links the exact mayoral post. Again, only the calendar date is assigned to the Telegram source. The source-date audit falls from 71 to 69 null records. Incident counts, source counts, death totals, revisions and the 49-death arithmetic difference do not change. See [Stage 309](STAGE-309-CHECKPOINT.md).

**Public method-page minimum:** 502 through Dec. 4, 2026.  
**Incident ledger:** 229 records, 726 source records, 551 final documented deaths.
**Revision timing:** 306 entries; 247 have non-null `ledger_effective_at`, 59 have `ledger_effective_at: null`, and all 306 have `recorded_at` values.

## Stage 308 — Dec. 4 Kyiv evening ballistic attack

Added `UA-KYI-KYIV-2026-12-04-EVENING-BALLISTIC-ATTACK` with two documented deaths. Klitschko's direct post reports a body found under rubble in Dniprovsky district. KMVA post 23228 reports two people killed citywide. Klitschko's later post 8369 reports 12 injured, and Ukrinform's article page shows a 23:01 update reporting two deaths and 12 injured. The article timestamp is assigned only to the Ukrinform report. The official Telegram posts use date-only publication metadata because their exact publication times were not established.

Sources: [Klitschko, post 8364](https://t.me/vitaliy_klitschko/8364), [KMVA, post 23228](https://t.me/VA_Kyiv/23228), [Klitschko, post 8369](https://t.me/vitaliy_klitschko/8369), and [Ukrinform, Dec. 4, 23:01](https://www.ukrinform.ua/rubric-regions/4191877-balisticnij-udar-po-kievu-kilkist-zagiblih-zrosla-do-dvoh-postrazdalih-do-vosmi.html).

The available official updates do not identify the second victim's precise location. Both deaths are therefore recorded once as a citywide residual, not assigned to individual damaged buildings. The public minimum rises from 500 to 502 and the incident ledger from 228 records, 722 sources and 549 deaths to 229 records, 726 sources and 551 deaths. The 49-death arithmetic difference is unchanged. One revision was added, bringing the revision history to 306 entries (247 dated and 59 null). All four added source records have publication dates, so the source-date audit remains at 71 null values.

The Dec. 4 central drone strike in Shevchenkivsky district, which damaged the Suspilne central office and injured four passers-by, is a separate chronology event with no additional deaths. It is not added as a fatality-ledger incident.

## Stage 307 — Reuters report on Oct. 21 Kyiv ballistic attack

Set `published_at: 2026-10-21T16:07:00-04:00` for `KYIV-BALLISTIC-REUTERS-2026-10-21`. The StreetInsider page hosting the Reuters report explicitly displays `October 21, 2026 4:07 PM EDT`. The timestamp is for the Reuters report/reprint itself, not for the underlying mayoral Telegram updates. The displayed EDT offset is retained rather than converting or assigning a Kyiv-local timestamp.

The incident remains at one documented death. Its `last_verified_date` advanced from Nov. 26 to Dec. 4, and the matching `incident-ledger.csv` row was updated. No incident, source or revision was added or removed. The source-date audit had 72 null `published_at` values after Stage 306 and now has 71.

## Stage 306 — Vinnytsia OVA Nov. 29 Telegram post

Set `published_at: 2026-11-29` for `VINNYTSIA-2026-11-29-ZABOLOTNA`. Interfax-Ukraine's Nov. 29 report at 16:57 directly links the exact Telegram post and quotes Vinnytsia Regional Military Administration head Natalia Zabolotna's update that two people had been killed. A Telegram-channel index independently lists the same post on Nov. 29 at 16:38, but the accessible mirror does not establish a reliable timezone for that displayed time. Date-only precision is therefore used, not a converted time.

The incident remains at two documented deaths. Its `last_verified_date` advanced from Dec. 3 to Dec. 4, and the matching `incident-ledger.csv` row was updated. No incident, source or revision was added or removed. The source-date audit had 73 null `published_at` values after Stage 305 and now has 72.

## Stage 305 — Volyn OVA Lutsk initial Telegram post

Set `published_at: 2026-10-14` for `LUTSK-OVA-11356`. Ukrainska Pravda's Oct. 14 report, published at 14:06, directly links to the official Volyn OVA Telegram post and quotes its three-death update from Volyn OVA head Roman Romaniuk. The Telegram embed confirms the exact post ID but does not expose the post's publication date or time in the accessible page. The same-day report anchors the post to Oct. 14; the article's 14:06 timestamp is not transferred to the Telegram post. Date-only precision is retained.

The Lutsk incident remains at six documented deaths. No incident, source or revision was added or removed. The incident verification date was already Dec. 4, so no CSV field changed. The source-date audit had 74 null `published_at` values after Stage 304 and now has 73.

## Stage 304 — Ukrinform Ladyzhyn overnight-attack report

Set `published_at: 2026-11-10T10:22:00+02:00` for `LADYZHYN-ZABOLOTNA-2026-11-10`. Ukrinform's article page explicitly displays Nov. 10, 2026 at 10:22. The report cites Vinnytsia Regional Military Administration head Natalia Zabolotna and Ladyzhyn City Council secretary Oleksandr Kolomiiets and describes the two deaths in the overnight Nov. 9–10 attack. The original ODA Telegram post URL was not recovered. The timestamp therefore applies only to the Ukrinform article, not to the underlying social-media statements. The incident verification date was already Dec. 4, so no CSV field changed.

The incident remains at two deaths, with the incident date retained as Nov. 9 for the overnight Nov. 9–10 event and historical inclusion effective Nov. 10. No incident, source or revision was added or removed. The source-date audit had 75 null `published_at` values after Stage 303 and now has 74.

## Stage 303 — Kramatorsk City Council heating-workers Telegram post

Set `published_at: 2026-10-20T09:13:00+03:00` for `KRAMATORSK-COUNCIL-2026-10-20-28367`. The direct official Telegram channel preview at `https://t.me/s/kramatorsk_rada?before=28368` displays the post at 09:13. The matching City Council website statement is published at 12:15 on Oct. 20, and contemporaneous reports confirm the same-day attack. The 09:13 Telegram time is retained as Kyiv time, consistent with the direct channel-preview convention used in Stage 273. The incident verification date was already Dec. 4, so no CSV field changed.

The incident remains at three deaths. No incident, source, revision, public minimum, daily total or facility count changed. The source-date audit had 76 null `published_at` values after Stage 302 and now has 75.

## Stage 302 — KMVA Oasis Telegram post date

Set `published_at: 2026-12-03` for `KYIV-OASIS-2026-12-03-KMVA`. Telegram post 23162 is bracketed by KMVA posts 23155 (08:47 Kyiv time) and 23181 (12:29 Kyiv time), both dated Dec. 3. The exact publication time for post 23162 could not be recovered from the accessible public preview, so the record uses date-only precision rather than an inferred time. Advanced the Oasis incident verification date to Dec. 4 and regenerated the CSV.

The four-death incident toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed. The source-date audit had 77 null `published_at` values after Stage 301 and now has 76.

## Stage 301 — Ukrainska Pravda Kherson report timestamp

Added `published_at: 2026-12-01T07:33:00+02:00` to `KHERSON-KORABELNY-2026-12-01-UP`. Ukrainska Pravda's original article is dated Dec. 1 at 07:33 Kyiv time and reports the death of a 61-year-old woman in the overnight Kherson residential-building strike. Advanced the incident verification date to Dec. 4 and regenerated the CSV because `last_verified_date` is exported.

The one-death incident toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 300 — Interfax Zaporizhzhia bus report timestamp

Added `published_at: 2026-11-12T15:36:00+02:00` to `ZAP-BUS-IFAX-2026-11-12`. The original Interfax page is dated Nov. 12 at 15:36 and reports three injured women, one seriously. The later death of one injured passenger is documented by Nov. 13 regional-administration updates; the initial Interfax report is not misrepresented as reporting the death. Advanced the incident verification date to Dec. 4 and regenerated the CSV because `last_verified_date` is exported.

The one-death incident toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 299 — Suspilne Maslii report timestamp

Added `published_at: 2026-11-25T20:31:00+02:00` to `MASLII-SUSPILNE-2026-11-26`, using Suspilne Kharkiv's Nov. 25 archive. The source ID suffix incorrectly suggests Nov. 26, but the publisher's archive lists the exact article on Nov. 25 at 20:31. Updated the note to distinguish the Maslii fatality from the two separate deaths near Dovzhyk. Advanced the incident verification date to Dec. 4 and regenerated the CSV because `last_verified_date` is exported.

The one-death Maslii toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 298 — Dymer reporting publication dates

Added date-only publication metadata to three sources for the Dymer incident: Hromadske (Nov. 23 original article), Ukrainska Pravda (Nov. 24) and Interfax-Ukraine (Nov. 24). Their displayed times are preserved in the source notes; no timezone was inferred. The Hromadske note distinguishes its original publication from the Nov. 24 update reporting the woman's hospital death.

The 12-death toll, incident verification date and historical-inclusion status are unchanged. No exported field changed, so the CSV did not require regeneration. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 297 — Censor.NET Bila Tserkva report date

Added date-only `published_at: 2026-11-25` to `BILA-TSERKVA-CENSOR-2026-11-25`. Censor.NET's original Ukrainian page displays Nov. 25 at 06:45, but does not specify the timezone. The ledger therefore records the date only and preserves the displayed time in the note. Advanced the incident's verification date to Dec. 4 and regenerated the CSV because `last_verified_date` is exported.

The one-death incident toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 296 — Reuters original Komyshuvakha dispatch timestamp

Added `published_at: 2026-11-02T17:28:45Z` to `KOMYSH-REUTERS-2026-11-02`. Reuters' page displays the original publication at 5:28 p.m. on Nov. 2 and notes a Nov. 3 update. The source note now distinguishes the original 18-death dispatch from the later updated article. The incident's `last_verified_date` was already Dec. 4, so no exported field changed and the CSV did not require regeneration.

The incident's current 72-death ledger total and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 295 — Censor.NET Sloviansk report date

Added date-only `published_at: 2026-11-18` to `SLOVIANSK-16-CENSOR-2026-11-18`. Censor.NET's English-language edition of the same article ID (4034334) displays Nov. 18, 12:08. The Ukrainian URL retained in the ledger could not be independently opened and the timezone is not specified, so no time or offset was inferred. The incident's two-death Sloviansk toll and Dec. 4 verification date are unchanged; the CSV did not require regeneration.

The source report's wider four-death total across three localities is not assigned to this Sloviansk incident alone. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 294 — National Police Izium report timestamp

Added `published_at: 2026-11-02T14:30:00+02:00` to `IZIUM-SYNEHUBOV-2026-11-02`. The exact NPU page in the ledger is dated Nov. 2 at 14:30 and reports one death in the Izium guided-bomb attack. The source note now distinguishes this police publication from the earlier Syniehubov social post. Advanced the incident verification date to Dec. 4 and regenerated the CSV because `last_verified_date` is exported.

The one-death incident toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 293 — National Police Donetsk report timestamp

Added `published_at: 2026-11-16T09:45:00+02:00` to two records citing the same original National Police report: Druzhkivka (three deaths) and Lvivka (one death). The source page explicitly distinguishes the localities and casualty counts. Corrected both notes to identify the actual NPU source rather than an unrecovered Filashkin post. Advanced both incident verification dates to Dec. 4 and regenerated the CSV because `last_verified_date` is exported.

The separate incident tolls and historical-inclusion statuses are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 292 — Kharkiv Regional Military Administration Ploske report timestamp

Added `published_at: 2026-11-18T08:32:00+02:00` to `PLOSKE-KHARKIV-ODA-2026-11-18`. The original Kharkiv Regional Military Administration page is dated Nov. 18 at 08:32 local time and identifies the 81-year-old woman killed in Ploske. The incident's `last_verified_date` was already Dec. 4, so no exported field changed and the CSV did not require regeneration.

The one-death incident toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 291 — Suspilne Kharkiv Balakliia original publication timestamp

Added `published_at: 2026-11-16T12:52:00+02:00` to `BALAKLIIA-SUSPILNE-2026-11-16`. Suspilne Kharkiv's own Nov. 16 archive lists the exact article at 12:52. The article shows later updates at 13:15 and 13:25; these are not the original publication time. The incident's `last_verified_date` was already Dec. 4, so no exported field changed and the CSV did not require regeneration.

The one-death incident toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 290 — Suspilne Chernihiv original publication timestamp

Added `published_at: 2026-11-16T13:04:00+02:00` to `CHERNIHIV-SUSPILNE-2026-11-16`. Suspilne Chernihiv's own Nov. 16 archive lists the exact article at 13:04. The article was subsequently updated on Nov. 17; the recorded timestamp is the original publication time. The incident's `last_verified_date` was already Dec. 4, so no exported field changed and the CSV did not require regeneration.

The three-death incident toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 289 — Associated Press Komyshuvakha report date

Added date-only `published_at: 2026-11-02` to `KOMYSH-AP-2026-11-02`. The original AP article page is dated Nov. 2 and reports the 26-death update. Advanced the incident's `last_verified_date` to Dec. 4 and regenerated the CSV because that field is exported.

The 26-death toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 288 — Euromaidan Press Yasnohirka report date

Added date-only `published_at: 2026-10-26` to `YASNOHIRKA-EUROMAIDAN-2026-10-26`. Euromaidan Press's original article page is dated Oct. 26 and displays the byline date 26/10/2026. No publication time or timezone is stated. Advanced the incident's `last_verified_date` to Dec. 4 and regenerated the CSV because that field is exported.

The one-death toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 287 — Donetsk ODA Kramatorsk report date

Added date-only `published_at: 2026-10-23` to `KRAMATORSK-23-DONETSK-ODA-2026-10-23`. The original Donetsk Regional Military Administration page is dated Oct. 23 and displays 10:39. The page does not specify a timezone, so no offset was inferred. Advanced the incident's `last_verified_date` to Dec. 4 and regenerated the CSV because that field is exported.

The one-death toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 286 — four Ukraine Evidence Hub dossier dates

Added explicit version-date publication metadata to four case-file sources: Chornomorsk (v2, Nov. 12), Mazivka (v1, Nov. 22), and two Podilsk records (v1, Nov. 24). These are the dates printed on the original dossiers. No publication times are stated. Advanced the four affected incidents' `last_verified_date` to Dec. 4 and regenerated the CSV because that field is exported.

No incident toll, historical-inclusion status, source count, revision count, public minimum, daily total or facility count changed.

## Stage 285 — Ukraine Evidence Hub Lozova dossier date

Added date-only `published_at: 2026-10-24` to `LOZOVA-EVIDENCEHUB-2026-10-22`, using the explicit version 1 date on the original case-file page. The later page-generation footer is not treated as the dossier's publication date. Advanced the incident's `last_verified_date` to Dec. 4 and regenerated the CSV because that field is exported.

The five-death toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 284 — Evidence Hub Sloviansk dossier version-date correction

Corrected `SLOVIANSK-30-EVIDENCEHUB-2026-10-31` from Nov. 2 to **Oct. 31, 2026**, the explicit version 1 date on the original dossier. The page-generation footer says Nov. 2, but that is a later site-generation timestamp, not the dossier's publication/version date. This aligns the record with the version-date convention used for other Evidence Hub case files.

No exported CSV field changed because `published_at` is not exported. No incident, source, revision, toll, public minimum, daily total or facility count changed. The source-date audit remains at 100 null publication dates.

## Stage 283 — OHCHR October 2026 report publication date

Added date-only `published_at: 2026-11-16` to four references to the OHCHR/HRMMU October 2026 `Protection of Civilians in Armed Conflict` update: Pryluky Oct. 7, Kramatorsk Oct. 8, Kramatorsk Oct. 9 and Kherson Oct. 17. The original OHCHR report page is dated Nov. 16 and provides no publication time. Advanced the four affected incidents' `last_verified_date` to Dec. 4 and regenerated the CSV because that field is exported.

No incident toll, historical-inclusion status, source count, revision count, public minimum, daily total or facility count changed.

## Stage 282 — Ukraine Evidence Hub Sloviansk case-file date

Added date-only `published_at: 2026-11-02` to `SLOVIANSK-30-EVIDENCEHUB-2026-10-31`. The original page identifies the dossier as version 1 dated Oct. 31 and states that the page was generated on Nov. 2. The ledger uses the page-generation date as the publication-date evidence and preserves the earlier dossier version date in the source note. No publication time is stated. Advanced the incident's `last_verified_date` to Dec. 4 and regenerated the CSV because that field is exported.

The two-death toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 281 — Ukraine Evidence Hub Kherson minibus dossier date

Added date-only `published_at: 2026-10-27` to `KHERSON-MINIBUS-EVIDENCEHUB-2026-10-25`. The original six-page Ukraine Evidence Hub case file identifies itself as version 1, dated Oct. 27. The dossier concerns the Oct. 25 Kherson minibus strike. No publication time is stated. Advanced the incident's `last_verified_date` to Dec. 4 and regenerated the CSV because that field is exported.

The one-death toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 280 — Ukrinform Lozova market report date

Added date-only `published_at: 2026-10-22` to `LOZOVA-UKRINFORM-2026-10-22`. Ukrinform's original article page is dated Oct. 22 and displays 14:04. The page does not specify a timezone, so no offset was inferred. Advanced the incident's `last_verified_date` to Dec. 4 and regenerated the CSV because that field is exported.

The five-death toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 279 — Suspilne Lypova Dolyna report date

Added date-only `published_at: 2026-11-07` to `LYPOVA-SUSPILNE-2026-11-07`. Suspilne Sumy's original Nov. 7 archive lists the article at 08:54. The archive does not establish a UTC offset, so none was inferred. Advanced the incident's `last_verified_date` to Dec. 4 and regenerated the CSV because that field is exported.

The one-death toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 278 — UNN Putyvl report date

Added date-only `published_at: 2026-11-04` to `PUTYVL-UNN-2026-11-04`. The original English and Ukrainian UNN pages are both dated Nov. 4 and display 21:22 Kyiv time. Neither page specifies a UTC offset, so none was inferred. Advanced the incident's `last_verified_date` to Dec. 4 and regenerated the CSV because that field is exported.

The one-death toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 277 — Ukrainska Pravda Putyvl report date

Added date-only `published_at: 2026-11-04` to `PUTYVL-UP-2026-11-04`. The original English and Russian Ukrainska Pravda pages are both dated Nov. 4 and display 23:51. Neither page states a timezone, so no offset was inferred. Advanced the incident's `last_verified_date` to Dec. 4 and regenerated the CSV because that field is exported.

The one-death toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 276 — Ukrainska Pravda Lozova market report date

Added date-only `published_at: 2026-10-22` to `LOZOVA-UP-2026-10-22`. The original English and Ukrainian Ukrainska Pravda pages are both dated Oct. 22 and display 16:07. Neither page states a timezone, so no offset was inferred. Advanced the incident's `last_verified_date` to Dec. 4 and regenerated the CSV because that field is exported.

The incident's five-death toll and historical-inclusion status are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 275 — Ukrainska Pravda Kharkiv report date

Added date-only `published_at: 2026-10-28` to `KHARKIV-OSNOVIANSKY-UP-2026-10-28`. Ukrainska Pravda's original article page is dated Oct. 28 and displays 13:46, but does not state a timezone. The ledger therefore records the date only and preserves the displayed time in the source note without inferring an offset. Advanced the incident's `last_verified_date` from Nov. 26 to Dec. 4 and regenerated the CSV because that field is exported.

The one-death toll and historical-subtotal membership are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 274 — Reuters Dnipro station report date

Added date-only `published_at: 2026-10-29` to `DNIPRO-STATION-REUTERS-2026-10-29`. The Reuters canonical URL is dated Oct. 29, and a Reuters-syndicated copy carried by ThePrint is explicitly dated Oct. 29. Its displayed 17:00 IST is a syndication-page time and is not treated as Reuters' original publication time. Advanced the incident's `last_verified_date` to Dec. 4 and regenerated the CSV because that field is exported.

The incident toll and public-subtotal membership are unchanged. No incident, source, revision, public minimum, daily total or facility count changed.

## Stage 273 — correct Kyiv Oct. 20 Klitschko source time

Corrected `HOLOSIIVSKY-KLYCHKO-2026-10-20-7914` to `published_at: 2026-10-20T07:18:00+03:00`, matching the time displayed on the direct Telegram channel preview. The previous source note's 10:18 time did not match the original channel display; Interfax-Ukraine's 10:29 report is subsequent coverage. Advanced the incident's `last_verified_date` to Dec. 4.

The one-death toll and Oct. 21 first confirmed public-subtotal inclusion date are unchanged. No incident, source, revision, public minimum, daily total or facility count changed. The CSV does not export `published_at`; it was regenerated because `last_verified_date` is an exported field, and now reflects the Dec. 4 verification date.

## Stage 272 — Kyiv Oct. 19 Klitschko source timestamp

Added the verified 21:15 Kyiv publication time on Oct. 19 to the direct Klitschko Telegram source `KYIV-19-KLYCHKO-2026-10-19`. The public channel preview displays the post reporting one person killed at 21:15. Set `published_at: 2026-10-19T21:15:00+03:00` and advanced the incident's `last_verified_date` to Dec. 4.

The one-death toll and Oct. 21 first confirmed public-subtotal inclusion date are unchanged. No incident, source, revision, public minimum, daily total or facility count changed. The CSV does not export `published_at`, so its exported fields are unchanged.

## Stage 271 — Kramatorsk Suspilne report date

Added date-only `published_at: 2026-11-05` to `KRAMATORSK-05-SUSPILNE-2026-11-05`. Suspilne Donbas's article states that the attack and its communication with the Donetsk Regional Prosecutor's Office spokeswoman occurred on Nov. 5. The page does not expose an exact publication time, so the source remains date-only.

The one-death incident toll and all public-subtotal treatment remain unchanged.

## Stage 270 — Korotych Suspilne report date

Added date-only `published_at: 2026-10-21` to `KOROTYCH-SUSPILNE-2026-10-21`. Suspilne Kharkiv's article page is dated Oct. 21 and reports two deaths in the overnight drone attack on Korotych. The page notes an 11:00 update about an additional injured child, but does not expose the original publication time. No exact time was inferred.

The two-death incident toll and all public-subtotal treatment remain unchanged.

## Stage 269 — Pavlohrad DTEK official source dates

Added date-only publication metadata to two official company sources for the Oct. 26 Pavlohrad miner fatality:

- `PAVLOHRAD-KOTELEVSKYI-DTEK-2026-10-26`: DTEK Group's English report, dated Oct. 26.
- `PAVLOHRAD-KOTELEVSKYI-DTEK-UA-2026-10-26`: DTEK Energo's Ukrainian press release, dated Oct. 26.

Neither page exposes a reliable exact publication time. Both remain date-only. The one-death incident toll and all public-subtotal treatment remain unchanged.

## Stage 268 — Sloviansk Oct. 17–18 Ukrainska Pravda publication times

Added explicit article-page byline timestamps to two previously undated sources in the Oct. 17 Sloviansk high-rise strike record:

- `SLOVIANSK-17-UP-2026-10-17`: `2026-10-17T08:50:00+03:00`, initial one-death, 10-injured report.
- `SLOVIANSK-17-UP-2026-10-18`: `2026-10-18T12:34:00+03:00`, interim six-death citywide update.

The second report concerns multiple Sloviansk strikes and is not the final toll for this single high-rise incident. The incident's final nine-death toll, its Oct. 21 first confirmed subtotal inclusion and the separate three-death private-sector incident remain unchanged.

## Stage 267 — Desniansky DSNS initial rescue-update date

Added date-only `published_at: 2026-10-07` to `DESNIANSKY-DSNS-2026-10-07-76916`. A contemporaneous Oct. 7 mirror reproduces the official DSNS post, while Interfax's 00:18 Oct. 8 report cites the same Telegram item. These establish the post's date but not its exact publication time, so no time was inferred.

The source is the initial four-injured rescue update, not the later fatality confirmation. The separate follow-up source `76920` remains undated pending direct evidence. The two-death incident toll and Oct. 11 first confirmed subtotal inclusion remain unchanged.

## Stage 266 — Darnytsky Ukrainska Pravda publication time

Added `published_at: 2026-10-07T18:06:00+03:00` to `DARNYTSKY-07-UP-2026-10-07`. Ukrainska Pravda's article page gives an explicit byline timestamp of Oct. 7 at 18:06 Kyiv time. The report's background identifies two people killed in the Darnytsky district during the overnight ballistic-missile attack.

This is a direct article publication timestamp, not an archive-derived update time. The incident toll and its historical-inclusion treatment remain unchanged.

## Stage 265 — Solomiansky shop-strike Ukrainska Pravda archive time

Added `published_at: 2026-10-08T11:44:00+03:00` to `SOLOMIANSKY-SHOP-UP-2026-10-08`. Ukrainska Pravda's English and Ukrainian Oct. 8 archives list the report at 11:44 Kyiv time and mark it as updated. The archive does not establish the original first-publication time, so the source note explicitly identifies this as the archive-visible update time.

The source's casualty sequence remains unchanged: the report initially said two people were killed and was updated after police identified three. The incident toll remains three. No public-subtotal inclusion decision or aggregate changed.

## Stage 264 — clarify revision effective-date nulls

A direct field audit confirms that all 305 revision entries have a `recorded_at` value. The 59 null values are exclusively null `ledger_effective_at` dates, meaning no separate public-subtotal inclusion date is assigned to those interim, superseded, excluded or otherwise non-additive revisions. They are not missing source timestamps or missing revision records.

Updated the README and reconciliation summary. The shorthand “246 dated and 59 null” in earlier Stage 255–263 checkpoint snapshots refers to `ledger_effective_at`, not `recorded_at`.

No incident, source, revision, casualty figure, public minimum, daily total or facility count changed.

## Stage 263 — Pryluky initial and final source dates

Added date-only publication metadata to two primary/independent sources for the Oct. 7 Pryluky strike: Chaus's initial 14-death official post is dated Oct. 7, and Suspilne Chernihiv's report confirming the final 22 deaths is dated Oct. 8. Neither source archive establishes a reliable exact publication time, so both remain date-only. The OHCHR October update remains undated in the source record because its PDF does not expose a publication date.

The final 22-death toll and the Oct. 11 first confirmed selected-subtotal inclusion date are unchanged. The 14-, 16-, 18-, 19- and 20-death interim updates remain non-additive.

## Stage 262 — Oct. 11 Zaporizhia DSNS source date

Added date-only publication metadata, `2026-10-11`, to the direct DSNS regional Telegram source reporting 20 deaths in the Oct. 10 Zaporizhia residential strike. The channel archive does not expose a reliable exact publication time, so no time has been inferred.

The later local official toll of 23 remains in the incident record. The additional three deaths remain an established exclusion from the Oct. 28 approximately 148 baseline and additive 421 carry-forward; the 20-death initial inclusion date remains Oct. 11. OHCHR's separate verified count of 21 is still preserved as a discrepancy, not used to change the local toll.

No incident count, source count, public minimum, daily total or historical-inclusion decision changed.

## Stage 261 — Komyshuvakha Nov. 3–4 update-source dates

Completed the publication-metadata audit for the Nov. 3–4 interim reports. Suspilne's Nov. 3 article is dated but retains date-only precision because its first publication time is not independently established; the article carries both the 07:40 report of 29 deaths and the 11:40 update to 31. Ukrainska Pravda's archives list the 33-death report at 15:52 on Nov. 3 and the 37-death report at 11:52 on Nov. 4. The regional administration's 40-death post is dated Nov. 4, with no reliable exact time.

The corresponding revision timestamps already matched the two Ukrainska Pravda publication times. No casualty count, source count, public minimum, daily total or historical-inclusion decision changed.

## Stage 260 — Komyshuvakha Nov. 5–8 interim-update timestamps

Completed the publication-time audit for the 42-, 43- and 55-death updates. Interfax published the police report of 42 recovered bodies at 11:00 Kyiv time on Nov. 5; the President's official Telegram post confirmed 43 at 12:11. DSNS reported 55 at 06:42 on Nov. 7. The regional administration's confirmation of 55 bodies, 29 identified and 45 still missing is dated Nov. 8; no exact time was established, so the source retains date-only precision.

Corrected the 42→43 and 53→55 revision timestamps to the earliest official reports. The Nov. 8 `ledger_effective_at` date for the 53→55 public subtotal change is unchanged. Missing persons remain excluded.

No casualty total, source count, public minimum, daily total or historical-inclusion decision changed.

## Stage 259 — Komyshuvakha final 72-death update timestamps

Added exact publication times for the two independent reports documenting the final toll after the two-week search-and-rescue operation. Ukrinform's regional-news archive lists its report at 20:45 Kyiv time on Nov. 16; Ukrainska Pravda published its corroborating report at 20:58. The 55→72 revision's `recorded_at` now reflects the earliest of those reports, 20:45. Its Nov. 16 public-ledger effective date is unchanged.

The final toll remains 72, and four people still reported missing remain excluded. No casualty total, source count, public minimum, daily total or historical-inclusion decision changed.

## Stage 258 — Kramatorsk bus-strike police-response timestamp

Added the exact publication time of Suspilne Donbas's independent report on the police response confirming 30 deaths and 20 injuries in the Oct. 8 Kramatorsk bus strike. The Suspilne archive lists the article at 20:39 Kyiv time on Oct. 27; the quoted Kramatorsk District Police response is dated Oct. 26. The source is already linked to the final 33→30 correction and supports the established 30-death bus toll.

The earlier 33-death State Emergency Service report remains a superseded conflicting figure. The three-person discrepancy is not reassigned to Bilenke or treated as an additional death. No casualty count, public minimum or historical-inclusion decision changes.

## Stage 257 — Dnipro railway-station initial source timestamp

Added the verified publication time, 11:29 Kyiv time on Oct. 29, to Dnipropetrovsk Regional Military Administration head Oleksandr Hanzha's original Telegram post reporting 13 deaths at Dnipro railway station. The timestamp matches the first 13-death revision already recorded in the incident history. The later 14-death update at 13:55 and the Oct. 30 increase to 15 are unchanged.

This is a source-metadata correction only. No source, incident, revision, death total, public minimum or historical-inclusion decision changed.

## Stage 256 — evidence-classification consistency audit

Compared every incident's `evidence_classification` with the source-type definitions in the README. Corrected 29 records where the summary label did not match the attached sources, and added the same derivation rule to `scripts/validate_fatality_ledger.py` so future mismatches fail validation.

| Incident | Previous classification | Corrected classification |
|---|---|---|
| `UA-DON-KRAMATORSK-2026-10-08-TWO-BUSES-STRIKE` | `media_reported` | `official_and_media` |
| `UA-IFR-IVANO-FRANKIVSK-2026-10-08-DRONE-DEBRIS` | `media_reported` | `official_and_media` |
| `UA-KYI-KYIV-2026-10-08-MORNING-ATTACK-UNALLOCATED` | `media_reported` | `official_and_media` |
| `UA-DNE-SYNELNYKOVE-DISTRICT-2026-10-09-ATTACKS` | `media_reported` | `official_and_media` |
| `UA-ZAP-ZAPORIZHIA-2026-10-09-GUIDED-BOMB-STRIKE` | `media_reported` | `official_and_media` |
| `UA-KYI-KYIV-DARNYTSKY-2026-10-12-RESIDENTIAL-DRONE` | `official_and_media` | `media_reported` |
| `UA-KHE-KHERSON-2026-10-17-KORABELNY-DOUBLE-TAP` | `official_and_media` | `media_reported` |
| `UA-KHA-NOVA-VODOLAHA-2026-10-19-CENTRAL-PARK-DRONE` | `official_and_media` | `media_reported` |
| `UA-KYI-KYIV-HOLOSIIVSKY-2026-10-20-UAV-FALL` | `official_only` | `official_and_media` |
| `UA-DON-KRAMATORSK-2026-10-22-PRIVATE-SECTOR-STRIKE` | `official_only` | `official_and_media` |
| `UA-CHE-CHERNIHIV-2026-10-23-ENTERPRISE-DRONE-STRIKE` | `official_and_media` | `media_reported` |
| `UA-DON-SLOVIANSK-2026-10-23-FAB-250-RESIDENTIAL-STRIKE` | `official_and_media` | `media_reported` |
| `UA-DON-YASNOHIRKA-2026-10-26-STRIKES` | `official_and_media` | `media_reported` |
| `UA-KHA-IZIUM-2026-10-29-PUBLIC-HEALTH-INSTITUTION` | `official_and_media` | `media_reported` |
| `UA-VIN-LADYZHYN-2026-11-09-10-CIVILIAN-ENTERPRISE` | `official_and_media` | `media_reported` |
| `UA-ZAP-ZAPORIZHIA-2026-11-17-INDUSTRIAL-STRIKE-CLUSTER` | `official_only` | `official_and_media` |
| `UA-KYI-BILA-TSERKVA-DISTRICT-2026-11-22-DRONE-HOUSE` | `official_and_media` | `media_reported` |
| `UA-CHE-HORODNIA-2026-11-25-SAWMILL-ATTACK` | `official_and_media` | `media_reported` |
| `UA-DON-SLOVIANSK-2026-11-25-FAB-500-RESIDENTIAL-STRIKE` | `official_and_media` | `media_reported` |
| `UA-DON-SLOVIANSK-2026-11-26-FAB-250-STRIKE` | `official_and_media` | `media_reported` |
| `UA-CHE-CHERNIHIV-2026-11-27-ENTERPRISE-DRONE-STRIKE` | `official_and_media` | `media_reported` |
| `UA-CHE-NIZHYN-2026-11-27-ENTERPRISE-STRIKE` | `official_and_media` | `media_reported` |
| `UA-SUM-KRASNOPILLIA-2026-11-27-GUIDED-BOMB-RESIDENTIAL` | `official_only` | `official_and_media` |
| `UA-KYI-KYIV-SOLOMIANSKY-2026-11-28-ADMIN-BUILDING-DEBRIS` | `official_and_media` | `media_reported` |
| `UA-KYI-KYIV-SVIATOSHYNSKY-2026-11-28-DRONE-STRIKE` | `official_and_media` | `media_reported` |
| `UA-DNP-DNIPRO-2026-11-29-POLIA-AVENUE-APARTMENT-STRIKE` | `official_only` | `official_and_media` |
| `UA-DON-KRAMATORSK-2026-11-29-SHOP-FPV-STRIKE` | `official_only` | `official_and_media` |
| `UA-ZAP-ZAPORIZHIA-2026-12-02-STRIKE-TWO-KILLED` | `official_only` | `official_and_media` |
| `UA-ZAP-NOVOOLEKSANDRIVKA-2026-12-03-STRIKE` | `official_only` | `official_and_media` |

No source record, incident record, revision, final death toll, public minimum, daily total or facility count was added or removed. The 228-record ledger remains at 722 sources and 549 final documented deaths. The CSV was regenerated to reflect the corrected evidence labels.

## Stage 255 — Nov. 2 Komyshuvakha source-to-revision sequence

The source trail for the 72-death Komyshuvakha strike has been corrected to match the official update sequence on Nov. 2. The President's official Telegram post reported 18 deaths at 19:03 Kyiv time; DSNS reported 24 at 19:52; and the President's official address reported 26 at 21:23. These are successive interim tolls for the same incident, not additive batches.

Added the direct official Telegram posts and the presidential address to the incident record. Corrected the revision timestamps to 19:03, 19:52 and 21:23. Moved the Associated Press source from the 1→18 revision to the 24→26 revision because its dispatch reports 26 deaths. Clarified that Reuters' original Nov. 2 report carried the 18-death figure and was subsequently updated on Nov. 3. The Nov. 3 public-minimum effective date for the 26-death subtotal remains unchanged: the public dashboard replaced the 18-death baseline with 26 on Nov. 3. The final 72-death toll, public minimum and daily totals are unchanged.

The source inventory rises from 719 to 722. No fatality is added or removed.

## Oct. 22 cohort closeout

The five incident records dated Oct. 22 sum to 11 final documented deaths. Six have dated public-minimum inclusion: the Lymanivka death and the first two Zaporizhia deaths effective Oct. 22, plus one Marhanets death and the first two Lozova market deaths effective Oct. 26. Five are established exclusions: the third Zaporizhia death, the later three Lozova market deaths and the Kramatorsk private-sector fatality. These decisions are supported by the existing Stage 109 and Stage 130 reconciliations. The Stage 206 source recovery confirms the Kramatorsk event date without changing its established exclusion. No public-minimum or ledger death total changes.

## Stage 206 — Kramatorsk Oct. 22 event-date resolution

Kramatorsk City Council's retrospective incident log, published Oct. 24, identifies a Gerbera UAV strike on a private house at 02:20 on Thursday, Oct. 22, killing a man born in 1978. This time-specific official account confirms the Oct. 22 date for the existing overnight private-sector fatality. The same log separately records a fatal attack at 15:44 on Oct. 23. The earlier Oct. 21 regional daily tally remains a reporting-window discrepancy and does not justify moving this record or creating another death. The source was added to the existing record. The incident count and death sum remain unchanged. Stage 130's established exclusion from the public minimum is unchanged; `ledger_effective_at` remains null.

Source: [Kramatorsk City Council, published Oct. 24, incident log for Oct. 22–23](https://krm.gov.ua/za-mynuli-dvi-doby-kramatorska-gromada-zaznala-38-obstriliv-dvoye-zagyblyh-dev-yatnadtsyat-poranenyh/).  
**Net arithmetic difference:** 49.



## Stage 205 — Lymanivka, Oct. 22 source recovery

The one-source record `UA-KHA-LYMANIVKA-2026-10-22-ATTACK` has been strengthened with six additional sources:

- Suspilne Kharkiv, Oct. 22: https://suspilne.media/amp/kharkiv/1433655-limanivka-lozivskogo-rajonu-zaznala-rosijskogo-udaru-zaginula-zinka-sered-postrazdalih-diti/
- Ukrinform, Oct. 22 at 09:20: https://www.ukrinform.ua/rubric-regions/4176937-na-harkivsini-cerez-udari-rf-odna-ludina-zaginula-i-se-15-postrazdali.html
- Ukrainska Pravda, Oct. 22 at 06:13: https://www.pravda.com.ua/news/2026/10/22/8059166/
- Nakypilo, Oct. 22: https://nakypilo.ua/novyny/naslidky-obstriliv-kharkivshchyny-zahynula-zhinka-postrazhdaly-ponad-15-doroslykh-i-ditei/
- Direct Kharkiv OVA post: https://t.me/synegubov/26867
- Direct Kharkiv regional police post: https://t.me/police_kh_region/59378

The reports consistently identify a 42-year-old woman killed in the overnight Oct. 22 attack in Lymanivka, Lozova community. Suspilne confirms the family context; Nakypilo cites police for the destroyed house and fatality. The direct OVA and police posts were recovered from the reporting links. The original Kharkiv OVA website report remains the ledger's first source. No incident date or death count changed.

## Stage 204 — Nov. 17 Donetsk event-date correction

Two records previously dated Nov. 16 are corrected to Nov. 17:

- `UA-DON-SHABELKIVKA-2026-11-16-ATTACK`: a Russian FPV drone killed a man on the doorstep of a private house in Shabelkivka.
- `UA-DON-YASNOHIRKA-2026-11-16-ATTACK`: two FAB-250 bombs struck Yasnohirka, killing one person.

The canonical Donetsk regional police report was published Nov. 18 at 09:32 and says the events occurred over the previous day. Ukrinform's Nov. 18 report at 08:20 is explicit: both Kramatorsk community deaths occurred on Nov. 17, one in Shabelkivka and one in Yasnohirka. Ukrinform links directly to Donetsk Regional Military Administration head Vadym Filashkin's Facebook post. The police source URL in both ledger records has been replaced with the canonical regional police page. Ukrinform and Filashkin's direct post were added as corroboration.

Each incident receives a date-correction revision. The public-minimum effective date remains Nov. 18 for both deaths, because that is when the four-death daily toll entered the running minimum. The correction moves two incident records and two deaths from Nov. 16 to Nov. 17 in the daily incident-ledger table; the total remains 549. Revision history now contains 303 entries, 246 with dated effective dates and 57 null. The two new null entries are event-date corrections, not unresolved public-minimum cases.

## Dec. 1 event-date correction for the Dec. 2 Dnipropetrovsk report

The two deaths in the Dnipropetrovsk Regional Military Administration's Dec. 2, 07:30 report occurred in attacks that began on the evening of Dec. 1. The National Police's Dec. 2 report explicitly dates the Dnipro attack to Dec. 1 and identifies the Nikopol victim as a 26-year-old security guard killed after 21:00 on Dec. 1. Ukrinform independently says the regional attacks began on the evening of Dec. 1. The two incident records are therefore dated Dec. 1. Their `ledger_effective_at` values remain Dec. 2 because that is when the public-minimum addition was made. The revision history now contains 296 entries, 246 with dated effective dates and 50 null. The two new null entries record event-date corrections, not unresolved public-minimum additions. The death sum and public minimum do not change. This moves two records and two deaths in the daily incident-ledger table from Dec. 2 to Dec. 1. See [Stage 192](STAGE-192-CHECKPOINT.md).

## Previously omitted Nov. 27 Malyn fatality recovered Dec. 4

Zhytomyr Regional Military Administration head Vitaliy Bunechko reported at 14:31 on Nov. 27 that Russian forces had attacked a civilian enterprise in Malyn community, killing one person. Regional police reported at 17:17 that a 40-year-old man had been killed in the daytime strike. Malyn City Council, in a statement carried by Malyn Media, identified him as Andriy Bernatsky and said he had worked at the National Bank of Ukraine's Banknote Paper Factory for six months and died there.

The death was absent from the public Nov. 27 subtotal of 435 and from the 226-record incident ledger. It is added once to both current totals on Dec. 4. This raises the public carry-forward from 495 to 496 and the ledger from 542 to 543. The historical Nov. 27 snapshot remains 435 public deaths and 473 ledger deaths, a gap of 38. The new record has incident date Nov. 27 and `ledger_effective_at: 2026-12-04`. The current net difference remains 47.

Sources:
- [Zhytomyr Regional Military Administration, Nov. 27, 14:31](https://oda.zht.gov.ua/news/vorog-ne-prypynyaye-atakuvaty-zhytomyrshhynu-sogodni-pid-udarom-znovu-opynylasya-malynska-gromada-vitalij-bunechko/)
- [Zhytomyr Regional Police, Nov. 27, 17:17](https://zt.npu.gov.ua/news/cherez-vorozhu-ataku-na-zhytomyrshchyni-zahynuv-cholovik-shche-12-liudei-poraneni-politsiia-dokumentuie-voiennyi-zlochyn-rf)
- [Malyn Media, citing Malyn City Council, Nov. 27](https://malyn.media/novyny/viyna/u-malyni-oholosyly-den-zhaloby-zavtra-proshchatymutsia-iz-zahyblym-pid-chas-sohodnishnoi-ataky-andriiem-bernatskym/)

## Nov. 25 Malyn parking-area fatality — additional corroboration

The existing incident record `UA-ZHY-MALYN-2026-11-25-PARKING-AREA` already records one man killed in a strike on a vehicle parking area. LB.ua's Nov. 25 report confirms that the fatality occurred at the parking area, while a separate strike on a civilian enterprise injured one person. This corroborates the existing distinction and does not add a death or change the public minimum or ledger total. LB.ua has been added as a fourth source to the existing record, and its `last_verified_date` is now Dec. 4. The parking area's exact site remains unidentified, so no facility group is added.

Source: [LB.ua, Nov. 25, 11:09](https://lb.ua/society/2026/11/25/783614_rosiya_atakuvala_energoobiekt.html).

## Stage 227 — Nov. 25 Horodnia sawmill death classified as an established exclusion

The Nov. 25 sawmill death remains a valid one-death incident in the ledger. Its historical public-minimum membership is now resolved as excluded.

Suspilne Chernihiv's archive for Nov. 26 lists the report at 17:49 Kyiv time. The public-minimum sequence provides a dated comparison:

| Commit | Kyiv time | Public minimum | Itemized change |
|---|---:|---:|---|
| `25da89e8` | Nov. 26, 14:46:10 | 426 | Five specified Nov. 25–26 deaths; commit precedes the Horodnia report |
| `d355623a` | Nov. 26, 18:05:28 | 427 | Adds the separate Nov. 26 Zaporizhia death only |
| `7bb10a17` | Nov. 27, 12:17:04 | 428 | Adds the Nov. 26 Odesa fatality |
| `cb4bf1d0` | Nov. 27, 12:36:32 | 430 | Adds the Nov. 24 Horodnia woodworking-enterprise death and the Kramatorsk rescuer |
| `3c817b06` | Nov. 27, 13:04:56 | 433 | Adds three later recoveries from the Nov. 22 Sloviansk strike |
| `8cef9578` | Nov. 27, 13:20:47 | 434 | Adds the Izium death |
| `204646d8` | Nov. 27, 13:27:21 | 435 | Adds the Kryvyi Rih death |

The Nov. 26 18:05 Kyiv update is the first public-minimum update after the 17:49 Suspilne report. Its 426→427 increment is explicitly assigned to the separate Zaporizhia death. The subsequent 427→435 increments are also itemized and contain no Nov. 25 Horodnia sawmill death. The Nov. 27 public minimum of 435 was then carried forward additively. No later public-minimum update adds this death.

The death is therefore an established exclusion from the 435 historical baseline and the current 500 public minimum. It remains a documented incident in the ledger with `ledger_effective_at: null`. The null value now denotes an established exclusion, not an unresolved inclusion date.

**Effect:** no incident toll, public minimum, daily total or ledger sum changes. The queue falls from two unresolved +1 questions to one: Kyiv, Oct. 8. Current totals remain 500 public, 549 ledger and a raw difference of 49.

Sources: [Suspilne Chernihiv, Nov. 26 archive](https://suspilne.media/chernihiv/archive/2026/11/26/); [Suspilne, Nov. 26 death report](https://suspilne.media/chernihiv/1457979-u-likarni-pomer-odin-iz-poranenih-vnaslidok-ataki-rf-po-pilorami-u-cernigivskomu-rajoni/); [Stage 227 checkpoint](STAGE-227-CHECKPOINT.md).

## Stage 228 — Sloviansk taxi-driver candidate narrowed to Nov. 25

The Nov. 26 Donetsk regional police report confirms that three UAVs struck a taxi in Sloviansk and killed the driver. It does not state the attack date. A new cross-check against the Nov. 25 daily casualty summaries narrows the likely date but does not yet establish the taxi death's identity within the aggregate.

On Nov. 26, Donetsk regional administration head Vadym Filashkin reported that three civilians were killed in the region on Nov. 25: two in Sloviansk and one in Bylbasivka. The National Police's Nov. 26, 10:30 report likewise records two killed and 12 injured in Sloviansk. The separately documented 77-year-old man killed in the 10:05 Nov. 25 FAB-500 strike accounts for one of the two Sloviansk deaths. The taxi driver may be the second, but neither aggregate report names the taxi driver or explicitly links the fatality to the taxi incident.

The public-minimum chronology is relevant. The 418 minimum was committed at 09:15 Kyiv time on Nov. 26, before the 10:30 police daily report. The next update, committed at 12:06 Kyiv time, raised 418 to 421 and itemized one Nov. 25 Sloviansk death, the 77-year-old FAB-500 victim, plus two deaths on a road near Dovzhyk. It did not add a second Sloviansk death. The 426 update at 14:46 Kyiv time preceded the police taxi report at 15:50 and added five other deaths. The 427 update at 18:05 Kyiv time added a separate Zaporizhia death. The subsequent itemized updates to 435 do not name a taxi-driver fatality.

If the taxi driver is the second person in the Nov. 25 Sloviansk aggregate, the death was absent from the 421 baseline and the 435 carry-forward. If the taxi incident occurred on another date or is a different fatality from the second aggregate death, its date and public-minimum membership remain unresolved. The Dec. 1 RFE/RL report describes a civilian car and a driver killed by an FPV drone at a scene photographed in Sloviansk on Nov. 26. It may be the same event, but it does not identify the vehicle as a taxi or give the attack date.

Decision: keep the candidate uncounted. Do not create a ledger incident or increase the public minimum until a primary source links the taxi driver to the Nov. 25 aggregate or provides a date-specific account. The candidate remains separate from the already recorded Nov. 25 FAB-500 death and the Nov. 26 FAB-250 death.

Sources:
- [Donetsk Regional Police, Nov. 26, 15:50](https://npu.gov.ua/news/dytyna-sama-poprosyla-pro-poriatunok-bili-ianholy-evakuiuvaly-zi-slovianska-divchynu-ta-malomobilnykh-liudei)
- [Donetsk Regional Police daily report, Nov. 26, 10:30](https://npu.gov.ua/news/troie-zahyblykh-i-18-poranenykh-voroh-vbyvaie-tsyvilnykh-na-donechchyni)
- [Vadym Filashkin, Nov. 25 casualty tally, posted Nov. 26](https://t.me/VadymFilashkin/19616)
- [Suspilne, Nov. 25 FAB-500 fatality](https://suspilne.media/donbas/1457406-rosijskij-aviaudar-po-slovansku-zabrav-zitta-miscevogo-zitela/)
- [RFE/RL, Dec. 1 report with a Nov. 26 scene photograph](https://www.radiosvoboda.org/a/slovyansk-zhyttya-u-misti-obstrily/33909379.html)
- [Stage 201 prior source triangulation](STAGE-201-CHECKPOINT.md)
- [Commit setting the 418 minimum](https://github.com/abdymok/40/commit/7420dfa0b713e4f79f07477b6581413b371aa242)
- [Commit raising 418 to 421 with one Nov. 25 Sloviansk death](https://github.com/abdymok/40/commit/7382c56239e3fd257a5c201f0c8d3c259f09231a)

No incident record, source count, death total, public minimum, daily total or facility group changes in this checkpoint.

## Stage 229 — Oct. 8 Kyiv morning death: identity clarified, subtotal membership remains indeterminate

The official Kyiv Dnipro District State Administration's time-stamped live timeline clarifies the sequence. At 09:31 it records drone debris falling on open ground in Holosiivsky district. At 10:38 it records one person killed and five injured in the morning attack. At 10:52 it records one death and 11 injured in Kyiv since the start of the day. The 10:52 citywide row repeats the 10:38 morning death; it is not a second fatality. The timeline does not explicitly locate the deceased at the open-area debris site.

At 12:13 the same timeline records two people killed in the separate Solomiansky shop strike. At 13:11 it records three deaths citywide. Kyiv Police later reports three deaths at the shop and four across the day's attack. The morning death is therefore distinct from the three shop victims.

The historical subtotal question cannot be answered from the Oct. 11 snapshot. Its seven selected death-bearing rows sum to 82. The separate one-death Kyiv citywide row would make the gross visible-row sum 83. Both 82 and 83 are consistent with the published rounded label of approximately 80. The methodology warns against adding broad citywide aggregates where they may overlap with incident-level reports, but the snapshot does not disclose whether the 10:52 row was included in the working subtotal. The complete 80→148 and 148→421 bridges provide no direct membership record.

Decision: retain the one-death incident in the ledger, keep `ledger_effective_at: null`, and leave the historical-inclusion question unresolved. Do not add or subtract a death from the public minimum. This closes the source-identification review, not the unknowable historical subtotal membership.

Sources: [Kyiv Dnipro District State Administration, Oct. 8 live timeline](https://dnipr.kyivcity.gov.ua/news/vorozha-ataka-na-stolytsiu-8-zhovtnia-informatsiia-onovliuietsia); [Ukrainska Pravda, Oct. 8](https://www.pravda.com.ua/news/2026/10/08/8057008/); [Ukrinform, Oct. 8](https://www.ukrinform.ua/rubric-regions/4172184-u-golosiivskomu-rajoni-kiieva-vpali-ulamki-drona-rf-ie-zagibli-ta-postrazhdali.html); [Kyiv Police, Oct. 8](https://kyiv.npu.gov.ua/news/troie-liudei-zahynuly-unaslidok-rosiiskoho-udaru-po-budivli-mahazynu-u-solomianskomu-raioni).

**Effect:** no incident death total or public minimum changes. The incident's source count rises from three to four. The ledger remains 228 incidents and 549 deaths; the source inventory rises from 687 to 688. The public minimum remains 500 and the raw arithmetic difference remains 49.

## Kyiv — four deaths in the Dec. 4 attack

The compiler was woken by air-raid sirens and gunfire during the overnight attack. This is recorded as a firsthand observation, separate from the official incident reporting.

The Kyiv City Military Administration reported damage at more than 20 locations across seven districts. It initially reported at least three people killed, including a 14-year-old girl, then raised the citywide toll to four, citing Interior Minister Ihor Klymenko. The available official reports do not identify all four victims' individual locations. The four deaths are therefore recorded once as a citywide residual, not allocated to any specific damaged site.

After the separate Malyn correction, the pre-Kyiv public minimum is 496 and the ledger contains 226 records and 543 deaths. At the time the four Dec. 4 Kyiv deaths were added, before the Stage 162 Zaporizhia allocation, the public minimum rose to 500 and the ledger to 227 records and 547 deaths, with source records rising from 574 to 578. Stage 162 subsequently merged the previously unassigned Zaporizhia residual into the Dniprovsky building incident and added two source records, bringing the inventory to 580. Stage 164 later replaced 19 Telegram channel-homepage links with direct public posts or public official and news reports, then removed two Dec. 2 Semikin entries whose direct posts could not be recovered and which supported only incident identity, date or non-fatality context. At the Stage 164 checkpoint, the ledger contained 226 records, 578 source records and 547 deaths. The public minimum was 500 and the net difference was 47. At the Stage 165 checkpoint the ledger held 227 records, 579 source records and 548 deaths. Stage 166 added one official Kharkiv source record and corrected the fatality location in Kyivskyi district. At the Stage 167 checkpoint, the ledger contained 227 records, 578 source records and 548 deaths after two redundant source records were removed. Stage 192 later added four corroborating source records without changing the death sum. No incident or death count changed. The public minimum remains 500 pending review of the Oct. 8 Kyiv death's historical inclusion. Stage 227 establishes the Nov. 25 Horodnia sawmill death as excluded from the Nov. 27 public minimum and its later carry-forward.

Sources:
- [Kyiv City Military Administration, damage update](https://t.me/VA_Kyiv/13779)
- [Kyiv City Military Administration, initial fatality update](https://t.me/VA_Kyiv/13780)
- [Kyiv City Military Administration, revised citywide toll](https://t.me/VA_Kyiv/13781)
- [Interior Minister Ihor Klymenko](https://t.me/Klymenko_MVS/1769)

## Dec. 2 Zaporizhia allocation clarified — Stage 162

Biloshytsky's Dec. 3, 22:20 Patrol Police Department report resolves the previously unassigned sixth death in the Dec. 2 Zaporizhia citywide toll. Five people were killed in the Dniprovsky district residential-building strike and one in a separate private-house strike in Oleksandrivsky district. The separate Novooleksandrivka death remains a regional incident, bringing the regional total to seven.

The Dniprovsky incident record was revised from four to five deaths, and the citywide residual record was merged into it. This is a reallocation of an already counted death, not a new fatality. The public minimum remains 500 and the ledger death sum remains 547. The incident inventory falls by one to 226 records. The source inventory rises to 580. At the time of that checkpoint, the Dec. 2 daily incident-ledger total was 23 deaths across 11 records. Stage 192 later dates the two Dnipropetrovsk fatalities in the Dec. 2 morning report to Dec. 1, the evening the attacks began. Current incident-date totals are 8 deaths across 4 records on Dec. 1 and 21 deaths across 9 records on Dec. 2; the public-minimum additions remain effective Dec. 2.

Sources: [Biloshytsky, Patrol Police Department, Dec. 3, 22:20](https://t.me/OBiloshytskiy/3005); [National Police, Dec. 3](https://t.me/UA_National_Police/83603); [Interfax-Ukraine](https://interfax.com.ua/news/general/1246303.html).

## Stage 164 source-link audit

The source-link audit found 21 Telegram channel-homepage or invite URLs in `incidents.json`. Nineteen were replaced with specific public post URLs or public official and news reports. The private invite-only Koretsky link was replaced with a public Radio Free Europe/Radio Liberty report. Two Dec. 2 Semikin entries, for 16:47 and 17:05, were removed because their exact posts could not be recovered and they supported only incident identity, date or non-fatality context. Neither was referenced by a revision-history entry. The direct 17:10 Semikin post and the other Zaporizhia sources remain. No death count, public minimum, incident count or alert total changed. The source inventory is now 578. The incident CSV was regenerated from `incidents.json`. The daily totals CSV is unchanged.


## Stage 165 — Nov. 25 Horodnia sawmill fatality recovered

Suspilne Chernihiv reported on Nov. 27 that one of the three men injured in the Nov. 25 attack on a sawmill in Horodnia died in hospital. Horodnia community head Andrii Bohdan confirmed the death to Suspilne and said the man was about 40 and lived in Horodnia. This is a separate attack and victim from the Nov. 24 strike on a woodworking enterprise in Horodnia, which killed a 61-year-old man.

The Nov. 25 incident was absent from the incident ledger and had no separate fatality follow-up in the chronology. It has now been added as one incident record and one documented death, with Suspilne as the source. The incident date is Nov. 25. The source was published Nov. 27.

The surviving Nov. 27 public snapshot (435) and subsequent dated project updates do not establish whether this death was already included in the public running minimum. It is therefore recorded with a null `ledger_effective_at` and remains in the historical-inclusion queue. The public minimum is unchanged at 500. The incident ledger rises to 227 records, 579 source records and 548 deaths. The raw arithmetic difference rises to 48. This is not evidence of 48 omissions and no balancing adjustment is made.

Source: [Suspilne Chernihiv, Nov. 27, citing Horodnia community head Andrii Bohdan](https://suspilne.media/chernihiv/1457979-u-likarni-pomer-odin-iz-poranenih-vnaslidok-ataki-rf-po-pilorami-u-cernihivskomu-rajoni/).


## Stage 166 — Source specificity and Kharkiv location correction

A second pass over Telegram URLs found ten additional channel-preview links that the initial root/invite scan had not caught. All ten have now been replaced with specific direct post URLs or public reports: DSNS Sloviansk, Cherkasy ODA and Uman City Council, Kherson ODA and Prokudin, Kyiv Mayor Klitschko, Kyiv City Prosecutor's Office, Kharkiv Mayor Terekhov, Kharkiv Regional Prosecutor's Office and Prokudin's Komyshany update. The generic Facebook profile link was also replaced with a specific Ukrinform report. A full pattern scan now finds no remaining Telegram channel-homepage/preview or generic Facebook profile URLs in the ledger. This is a specificity check, not yet a reachability check of all 580 links.
A subsequent reachability review replaced two older Telegram links with specific public sources: the Nov. 22 Bila Tserkva district death now links to the accessible Radio Free Europe/Radio Liberty report, and the Nov. 16 Dnipro morning fatality now links to the Dnipropetrovsk Regional Prosecutor's direct post. The Nov. 25 Bila Tserkva Tkachenko post was confirmed through the Ukrainska Pravda article's source link. Its source note was corrected from two deaths to one. These changes do not alter the incident count or death sum.


The same review corrected the Nov. 26 Kharkiv Kyivskyi district fatality record. The 86-year-old woman was killed when a drone struck a private house, according to the Kharkiv Regional Military Administration's Nov. 26 update. The university building strike reported by the mayor was a separate event. The ledger description and incident ID now identify the private-house fatality. The initial media attribution is retained as historical context, and the official Nov. 27 OVA update was added as a source. One location-correction revision was added. The death count remains one and the ledger sum is unchanged.

The new official source raises the inventory from 579 to 580 source records. The location correction raises the revision history from 293 to 294 entries, of which 246 have dated effective dates and 48 remain null. The incident ledger remains at 227 records and 548 deaths. The public minimum remains 500. The raw arithmetic difference remains 48, with two unresolved historical-inclusion questions. No facility or alert totals changed.

## Alert update

The supplied alerts.in.ua Kyiv history adds five completed intervals after the Dec. 3, 12:17 all-clear: four on Dec. 3 and one on Dec. 4. Their source-reported durations total 241 minutes. The completed-alert count rises from 432 to 437, and cumulative duration rises from 342 hours, 31 minutes, 46 seconds to 346 hours, 32 minutes, 46 seconds (14 days, 10 hours, 32 minutes, 46 seconds), through the Dec. 4, 03:52 all-clear. The four Dec. 3 morning intervals already included in the 432-alert baseline are not counted again.

## Stage 239 — Pryluky Oct. 7 revision-sequence and source audit

The individual-record audit found that the Pryluky incident description listed a toll progression of 14, 16, 18, 19, 20 and 22, but the revision history jumped from 16 directly to 20. This was a documentation gap, not a death-count error.

Added direct reporting for the missing interim stages:
- Interfax-Ukraine, 17:23 Oct. 7, citing the State Emergency Service, reports 18 deaths after the earlier 16.
- Interfax-Ukraine, 19:38 Oct. 7, citing Chernihiv Regional Police, reports 19 deaths as of 18:30.
- The existing 21:55 Ukrainska Pravda report documents the 20-death update, including the Interior Minister's update.

Added final-toll corroboration:
- Suspilne Chernihiv, citing the State Emergency Service, regional prosecutor's office and police, reports 22 deaths by the morning of Oct. 8.
- The Presidential Office's Oct. 8, 17:39 report independently confirms 22 deaths, including five children.
- The UN Human Rights Monitoring Mission's October update independently verifies 22 civilian deaths and gives an age/sex breakdown. Its 45 verified injuries are retained as the UN's verification count and are not substituted for the local authorities' reported 54 injuries.

The revision history now records 14 → 16 → 18 → 19 → 20 → 22. The 18- and 19-death interim revisions have null `ledger_effective_at` values. They are not separate additions to the historical subtotal. The final 22-death revision retains its Oct. 11, 2026 selected-subtotal inclusion date, already documented in the historical bridge and Stage 76.

Updated the Oct. 7 chronology entry with the full casualty progression and the recovered source links. Regenerated `incident-ledger.csv` from `incidents.json`. No incident toll, public minimum, daily total or facility count changed.

Inventory after Stage 239:
- 228 incident records.
- 693 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

The two added interim revisions are classified among the null, superseded toll revisions. They do not change the +95 arithmetic sum of null revision changes or the public minimum.

Resume with the next high-impact revision-bearing incident. Do not reopen the Pryluky sequence unless new contradictory evidence appears.

## Stage 240 — Dnipro railway-station casualty-source correction

The source audit found that the Interfax URL attached to the 13→14 revision was not the exact death-toll update. It opened a separate Oct. 30 day-of-mourning report, which quoted 14 deaths but did not carry the original Oct. 29 update. The correct Interfax report is [“Death toll from strike on Dnipro rises to 14 – official”](https://en.interfax.com.ua/news/general/1228066.html), published Oct. 29 at 13:55. It directly quotes Dnipropetrovsk Regional Military Administration head Oleksandr Hanzha. Ukrinform independently carried the same 14-death update at 14:16.

The audit also recovered the original Hanzha Telegram post for the 15th death: [post 32950](https://t.me/dnipropetrovskaODA/32950), published at 05:17 on Oct. 30. It reports that a 40-year-old man wounded in the station attack died in hospital. Ukrinform's 07:34 report and Ukrainska Pravda's 09:35 report independently corroborate the increase to 15.

Corrections:
- Replaced the mismatched Interfax URL with the exact 13:55 casualty-update article.
- Corrected the Interfax publication timestamp from an erroneous midnight placeholder to 13:55 Kyiv time.
- Added Ukrinform's 14:16 report as independent corroboration of the 14-death update.
- Added the original Hanzha Telegram post for the 15th death.
- Corrected the existing Ukrinform 15-death source timestamp to 07:34 and added Ukrainska Pravda's 09:35 corroboration.
- Updated revision timestamps and source references without changing the effective dates.
- Updated the Oct. 29 and Oct. 30 chronology entries and source links.
- Regenerated `incident-ledger.csv`.

The revision sequence remains 13→14→15. The Oct. 29 and Oct. 30 historical inclusion dates remain unchanged. No incident toll, public minimum, daily total or facility count changed.

Inventory after Stage 240:
- 228 incident records.
- 696 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

Resume with the next high-impact revision-bearing incident. Do not revisit the Dnipro railway-station source correction unless new contradictory evidence appears.

## Stage 241 — attach OHCHR Zaporizhia discrepancy to incident record

The Oct. 10 Zaporizhia residential-strike record already preserved the local official final toll of 23 and the Oct. 14 Ukrainian government letter to the UN. The separate October OHCHR cross-check documented that OHCHR's October report lists 21 verified civilian deaths (15 women, four girls and two men). The discrepancy was already described in `OCTOBER-OHCHR-CROSSCHECK.md`, but the OHCHR report was not attached directly to the incident's source list.

Added the official OHCHR October report as a fourth source on `UA-ZAP-ZAPORIZHIA-2026-10-10-RESIDENTIAL-GLIDE-BOMBS` and linked it to the 20→23 revision. Updated the incident description and revision rationale to state the two source-specific figures explicitly. The local official toll remains 23; OHCHR's 21 verified civilian deaths remain a separate verification count. No two deaths are inferred, added or removed.

This is a source-traceability correction only. The 20→23 revision remains an established exclusion from the historical 148 baseline and 421 carry-forward, as already determined in Stage 138. The Oct. 11 snapshot still records 20, and the 15:23 update to 23 predates the snapshot's 17:01 Kyiv timestamp, but the snapshot's displayed figure was not updated. No historical inclusion date is assigned to the +3.

Updated the OHCHR cross-check to point to the incident-level source record, regenerated `incident-ledger.csv`, and refreshed the README, reconciliation and historical-inclusion queue inventory.

Inventory after Stage 241:
- 228 incident records.
- 697 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

No incident toll, public minimum, daily total or facility count changed.

Resume with the next unreviewed source-to-revision mapping. Do not revisit the Zaporizhia 23-versus-21 discrepancy unless new source evidence changes either figure.
## Stage 242 — Oct. 13 Kyiv second-death timestamp and source recovery

The Oct. 13 Desniansky district incident record showed an initial one-death update at 20:56, followed by a 1→2 revision incorrectly timestamped 20:00. The official Kyiv mayor's Telegram archive establishes the correct sequence: one death at 20:56, continued injury updates at 21:29 and 21:56, then discovery of a second body at 22:30.

Recovered the direct official post [Klitschko, Oct. 13, 22:30](https://t.me/vitaliy_klitschko/7871), added it to the incident's source list and linked it to the 1→2 revision. Corrected the initial revision timestamp to 20:56 and the second-death revision timestamp to 22:30. The Reuters source is retained, but its note now distinguishes its original publication time from its later updated two-death text. The next morning's prosecutor and police updates confirm three women killed in the same building; that later 2→3 revision remains unchanged.

Updated the Oct. 13 chronology entry with the two official update times and direct Telegram post links. Regenerated `incident-ledger.csv`, updated the README, reconciliation, historical-inclusion queue and change log.

The incident's final toll remains three. The Oct. 14 selected-subtotal inclusion dates remain unchanged. No incident toll, public minimum, daily total or facility count changed.

Inventory after Stage 242:
- 228 incident records.
- 698 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

Resume with the next unreviewed source-to-revision mapping. Do not revisit the Oct. 13 second-death timing unless new contradictory evidence appears.
## Stage 243 — Oct. 14 Kyiv district-level casualty reconciliation

Reviewed the Oct. 14 Kyiv overnight-attack sources for the separate Holosiivsky fatality record. The 07:31 Ukrainska Pravda report and 06:57 Meduza report, both citing the State Emergency Service, distinguish two deaths in the Desniansky residential building from one person killed at a separate non-residential building in Holosiivsky district. The 08:50 prosecutor update then reported four deaths citywide: three in Desniansky and one in Holosiivsky. At 11:50, Kyiv Police raised the citywide toll to five, specifying three women in Desniansky and two people in Holosiivsky.

The incident ledger already preserved the correct Holosiivsky sequence of 1→2 and the two source records for the later police update. This stage corrected the missing 07:31 publication time on the Ukrainska Pravda source, clarified the UP and Meduza notes to record the district-level split, and advanced the incident's verification date. The chronology now states the 08:50 one-death Holosiivsky figure and the 11:50 second-death update, and links the police, Interfax and Ukrinform confirmations directly.

No source or revision record was added. No incident toll, public minimum, daily total or facility count changed.

Inventory after Stage 243:
- 228 incident records.
- 698 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

Resume with the next unreviewed source-to-revision mapping. Do not revisit the Oct. 14 district split unless new contradictory evidence appears.
## Stage 244 — Izium public-health-centre OHCHR and victim-identity corroboration

The Oct. 29 Izium public-health-centre incident record already had Interfax and Ukrinform reports of five female employees killed, but it lacked the October OHCHR verification and the later Suspilne report naming the five women.

Added both sources directly to the incident record:
- OHCHR's October 2026 report independently lists five women killed and 13 civilian injuries.
- Suspilne Kharkiv's Nov. 6 report, citing the Ministry of Health and colleagues, names all five women and confirms their employment at the public-health institution.

Updated the incident's evidence classification from `media_reported` to `official_and_media`, linked both sources to the 4→5 revision, and advanced `last_verified_date` to Dec. 4. The local reports give 14 injured, while OHCHR lists 13 civilian injuries. This is retained as a separate verification difference and does not affect the fatality toll. The separate 59-year-old woman killed in another Izium attack on Oct. 29 remains a different incident.

Updated the October chronology and OHCHR cross-check, regenerated `incident-ledger.csv`, and refreshed the README, reconciliation and historical-inclusion queue.

The five-death toll and the established exclusion from the historical 421 public subtotal remain unchanged.

Inventory after Stage 244:
- 228 incident records.
- 700 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

Resume with the next unreviewed source-to-revision mapping. Do not revisit the Izium five-woman verification unless new evidence changes the count.
## Stage 245 — Kremenchuk 2→3 revision timestamp and official corroboration

The Oct. 29 Kremenchuk apartment-building record had the correct final toll of three, but its 2→3 revision was timestamped 20:00, using a later Suspilne report that also updated the injury toll to 32.

The underlying official update occurred earlier. Poltava Regional Military Administration head Vitaliy Diakivnych reported at 13:53 that the death toll had risen from two to three. Interfax carried the update at 14:07, Ukrinform at 14:18, and Poltava Regional Police independently confirmed three deaths at 15:06. The later Suspilne 20:00 report is retained for the final injury count.

Corrections:
- Added the 12:19 publication timestamp to the initial regional-administration post.
- Corrected the 2→3 revision timestamp from 20:00 to 13:53.
- Added Interfax, Ukrinform and Poltava Regional Police source records.
- Linked the new sources to the 2→3 revision.
- Updated the chronology with the exact update sequence and direct links.
- Regenerated the incident CSV and updated the README, reconciliation, historical queue and change log.

The final three-death toll and Oct. 29 historical inclusion remain unchanged.

Inventory after Stage 245:
- 228 incident records.
- 703 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

Resume with the next unreviewed source-to-revision mapping. Do not revisit the Kremenchuk 2→3 timing unless new contradictory evidence appears.
## Stage 246 — recover original Chaus post for third Chernihiv death

The Nov. 16 Chernihiv enterprise-strike record contained a City Council article relaying Viacheslav Chaus's Nov. 17 update that a third man had died in hospital. The original Chaus Telegram post URL had not been recovered.

Ukrainska Pravda's Nov. 17, 09:40 report links directly to Chaus's [09:11 Telegram post, message 32786](https://t.me/chernigivskaODA/32786). The original post confirms that a third man injured in the Nov. 16 attack died in hospital. Two men had died at the scene; two people remained injured. Ukrainska Pravda independently reports the same three-death toll.

Added both the original official post and the UP report to the incident's source list and linked them to the 2→3 revision. Updated the Oct. 17 source note and the November chronology to link the original post directly. Advanced `last_verified_date` to Dec. 4 and regenerated the CSV.

The final toll remains three. The first two deaths remain included on Nov. 16 and the delayed third death remains included on Nov. 17. No public-minimum or daily-total change.

Inventory after Stage 246:
- 228 incident records.
- 705 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

Resume with the next unreviewed source-to-revision mapping. Do not revisit the Chernihiv third-death source unless new contradictory evidence appears.
## Stage 247 — Chornomorsk source replacement and final update time

The Nov. 11 Chornomorsk market incident record included a Kyiv Independent source, contrary to the project's source preference, and its final 3→4 revision was dated only to Nov. 11.

The updated Suspilne report provides the full sequence and links directly to the original Odesa Regional Military Administration posts:
- Post 22641 at 12:31: one death and four injured.
- Suspilne's 14:29 update: three deaths after two people died in hospital.
- Post 22645 at 18:37: the toll rose to four.
- Suspilne's updated report and Ukrainska Pravda's 19:27 report confirm the final four-death toll.

Removed the Kyiv Independent source record and replaced it with the updated Suspilne report. Added direct official Kiper posts for the initial and final updates. Changed evidence classification to `official_and_media`, corrected the final revision timestamp to 18:37, and linked the new sources to the relevant revisions. The initial one-death timestamp was aligned to the 12:31 official post.

Updated the November chronology with the full 1→3→4 sequence and direct source links. Regenerated the CSV and updated README, reconciliation, historical queue and change log.

The final toll remains four. The three later hospital deaths remain excluded from the historical 421 public subtotal, as established in Stage 106. No public minimum or daily total changed.

Inventory after Stage 247:
- 228 incident records.
- 707 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

Resume with the next unreviewed source-to-revision mapping. Do not revisit the Chornomorsk source replacement unless new contradictory evidence appears.
## Stage 248 — Dymer rescue-update timestamp correction

The Dymer residential-strike record's revision history had two timestamp mismatches. The reasons and November chronology identify the eighth and ninth body recoveries at 02:15 and 02:38 on Nov. 23, but the corresponding revision timestamps were recorded as 00:15 and 00:38.

Corrected the revision timestamps to 02:15 and 02:38. Filled publication timestamps for the linked official posts using the times already documented in the source notes and chronology:
- DSNS initial two-body update: Nov. 22, 14:52.
- Tkachenko eighth and ninth body updates: Nov. 23, 02:15 and 02:38.
- Survivor rescue update: Nov. 23, 03:28.
- Tenth and eleventh body updates: Nov. 23, 05:51 and 07:23.
- Hospital death of the 79-year-old survivor: Nov. 24, 08:23.

Advanced `last_verified_date` to Dec. 4 and regenerated the CSV. The 12-death final toll, all nine revision values, and all historical inclusion dates remain unchanged.

Inventory after Stage 248:
- 228 incident records.
- 707 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

Resume with the next unreviewed source-to-revision mapping. Do not revisit the Dymer timestamps unless new contradictory evidence appears.
## Stage 249 — Nov. 20 Kyiv 3→6→7 source and timestamp audit

The Nov. 20 Kyiv ballistic-attack record had the correct seven-death total and three-step revision chain, but only three sources. The six-death Prime Minister update was represented by an RFE/RL live-update relay because the original Telegram link had been removed. The final seven-death revision used Interfax's 15:32 publication time as the revision time, although Klitschko's direct update was posted earlier.

Recovered and added:
- Interfax's 10:48 report of Prime Minister Serhiy Koretsky's 10:32 update.
- Ukrainska Pravda's 10:56 report of the same six-death Kyiv toll.
- The State Emergency Service's direct 11:12 post confirming six deaths.
- Klitschko's direct 14:44 post raising the toll to seven.
- The National Police's direct 15:30 post confirming seven deaths.

Set publication timestamps for the initial 07:27 Klitschko post and the 10:32 RFE/RL live update. Corrected the 6→7 revision timestamp from 15:32 to 14:44, the time of the mayor's direct update. The Interfax 15:32 report remains as later corroboration.

The 3→6→7 sequence, seven-death final toll and Nov. 20 historical inclusion remain unchanged. No public-minimum or daily-total change.

Inventory after Stage 249:
- 228 incident records.
- 712 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

Resume with the next unreviewed source-to-revision mapping. Do not revisit the Nov. 20 Kyiv casualty sequence unless new contradictory evidence appears.
## Stage 250 — reconcile Sloviansk OHCHR citywide total with two incident records

The Oct. 17 Sloviansk high-rise record still described OHCHR's 12 civilian deaths as an unresolved three-death discrepancy. The paired private-sector record already documented a separate three-death strike at approximately 09:20, several hours after the 03:40 high-rise attack. The two incident records therefore sum to 12, exactly matching OHCHR's citywide figure.

Added the OHCHR October 2026 report as a source on the high-rise record, with an explicit note that its 12 is a citywide aggregate and is not the toll of the high-rise incident alone. Updated the incident description and final revision rationale to explain the 9+3 reconciliation. Updated the OHCHR cross-check to clarify that the source is linked to the high-rise record as a combined-city figure. The separate private-sector incident remains three deaths.

No incident toll, revision value, historical inclusion date, public minimum or daily total changed. The two incident records remain separate and are not merged.

Inventory after Stage 250:
- 228 incident records.
- 713 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

Resume with the next unreviewed source-to-revision mapping. Do not revisit the Sloviansk 9+3 reconciliation unless new evidence changes either incident.
## Stage 251 — attach OHCHR Lozova four-death verification to local five-death record

The Oct. 22 Lozova central-market incident record already preserved the local final toll of five (three women and two men), supported by the mayor's official Telegram post, Suspilne and Ukrinform. The October OHCHR cross-check separately listed four verified civilian deaths (two women and two men), but the OHCHR report was not attached directly to the incident.

Added the OHCHR October report to the incident's source list and linked it to the final 4→5 revision. Updated the incident description and revision rationale to make the discrepancy explicit: local reporting includes a third woman who died in hospital on Oct. 23, while OHCHR's verified tally lists only two women and two men. The one-death difference remains unresolved. Do not reduce the local final toll to four or infer an additional death.

The separate Oct. 24 warehouse death remains a distinct incident. The market's later 4→5 revision remains an established exclusion from the historical 148 baseline and 421 carry-forward, as documented in Stage 109. Updated the OHCHR cross-check, regenerated the CSV and refreshed README, reconciliation, historical queue and change log.

No incident toll, public minimum or daily total changed.

Inventory after Stage 251:
- 228 incident records.
- 714 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

Resume with the next unreviewed source-to-revision mapping. Do not revisit the Lozova four-versus-five verification gap unless new evidence changes either figure.
## Stage 252 — Nov. 17 Zaporizhzhia industrial-strike source and chronology audit

The Nov. 17 industrial-strike record had three sources, two with missing publication timestamps. The November chronology linked the correct initial Semikin post at 08:35 but also linked an adjacent OVA post unrelated to the strike. The two subsequent official updates were described but not linked directly.

Corrected and supplemented the evidence:
- Set the initial Semikin post `zoda_gov_ua/69100` to 08:35 Kyiv time.
- Added direct post `69101` at 08:52, when injuries rose from nine to 11.
- Added direct post `69102` at 09:47, when the second death was confirmed and injuries rose to 18.
- Set the RFE/RL live update to 09:47 Kyiv time.
- Added Ukrainska Pravda's 15:03 report, independently confirming two deaths and tracing Semikin's one-man then one-woman updates.
- Replaced the chronology's unrelated adjacent OVA link with the two correct follow-up posts.
- Clarified that the 38-injury figure in Ukrainska Pravda and the 42-injury figure in the Evidence Hub cover the wider attack sequence, including a separate later Dniprovskyi district attack, and are not incident-specific injury counts.
- Updated the incident description, revision rationale and verification date, then regenerated the CSV.

The two-death toll and revision timestamps remain unchanged. No public-minimum or daily-total change.

Inventory after Stage 252:
- 228 incident records.
- 717 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

Resume with the next unreviewed source-to-revision mapping. Do not revisit the Nov. 17 Zaporizhzhia source corrections unless new contradictory evidence appears.
## Stage 253 — Dec. 2 Kharkiv bus-station independent source corroboration

The Dec. 2 Kharkiv bus-station incident record had the mayor's direct 10:14, 10:16 and 10:17 posts, a later 13:15 post, and one RBC-Ukraine report with no publication timestamp. The 3→6 revision rationale still said independent media corroboration had not been located.

Added two independent reports:
- Hromadske, 10:55, confirming at least six killed and 13 injured.
- Ukrinform, 11:25, confirming six killed and 12 injured as of 10:30.

Corrected the RBC-Ukraine source URL to its English report and added its 11:05 publication time. Linked RBC, Hromadske, Ukrinform and the mayor's 13:15 confirmation to the 3→6 revision. Updated the revision rationale and advanced `last_verified_date` to Dec. 4.

The six-death toll and Dec. 2 historical inclusion remain unchanged. No public-minimum or daily-total change.

Inventory after Stage 253:
- 228 incident records.
- 719 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

Resume with the next unreviewed source-to-revision mapping. Do not revisit the Dec. 2 Kharkiv bus-station source trail unless new contradictory evidence appears.
## Stage 254 — correct Nov. 17 Zaporizhzhia source-claim labels

The Stage 253 ledger validation caught two unsupported `supports` values in the new Semikin Telegram source records added at Stage 252. The schema permits a fixed vocabulary and does not include `injury_count`.

Corrected the 08:52 injury-update post to use `corroboration` and `incident_identity`. Corrected the 09:47 post, which also confirms the second death, to use `death_count` and `count_revision`. The injury details remain in the source notes and incident description; no factual information was removed.

Regenerated the incident CSV and confirmed that the incident count, source count, revision count, final documented deaths and public minimum are unchanged. This is a schema-only correction; no incident or historical-inclusion decision changed.

Inventory after Stage 254:
- 228 incident records.
- 719 source records.
- 549 final documented deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Current resume point: [Stage 272](STAGE-272-CHECKPOINT.md). Continue the source-date audit across the 77 remaining records with null `published_at` values, using direct post or article-page evidence and preserving date-only precision where appropriate. The sole unresolved historical-inclusion question remains the Oct. 8 Kyiv morning death. The Nov. 25 Horodnia sawmill death is an established exclusion from the Nov. 27 public minimum and its later carry-forward (Stage 227). The Sloviansk taxi-driver report remains an uncounted held candidate pending a primary event-date or identity link (Stage 228). The facility-overlap review is consolidated in Stage 236, and the one-source incident queue is closed in Stage 224. Do not repeat the completed 80→148 and 148→421 public-minimum bridges or the October 22 reconciliation. No balancing adjustment is authorized.


## Oct. 25–28 Donetsk event-date corrections — Stage 197

Four incidents were reassigned from report dates to the dates established by the event-specific or previous-day police reports: the Kramatorsk death reported on Oct. 26 occurred Oct. 25; the Kramatorsk FPV fatality and Sukhanivka driver killed in the Oct. 27 morning report occurred Oct. 26; the Novodonetske fatality in the Oct. 28 report occurred Oct. 27. The Iverske fatality remains Oct. 27 because the police report specifies a 02:30 strike that morning. The Oct. 28 police report repeats the Iverske death in its previous-day summary and does not represent an additional fatality. Seven corroborating source records and four date-correction revisions were added. The daily incident totals are recalculated from the corrected event dates. The ledger remains at 227 records and 548 deaths; the source inventory is 603, the revision history is 300 entries (246 dated and 54 null), the public minimum remains 500 and the raw arithmetic difference remains 48. See [Stage 197](STAGE-197-CHECKPOINT.md).


## Nov. 13 and Nov. 16 source corroboration — Stage 198

Added direct Donetsk regional police corroboration for the Nov. 13 Yasna Polyana fatality and direct Dnipropetrovsk regional police corroboration for the Nov. 16 Dnipro road fatality. Added Free Radio's independent report of the Nov. 5 Kramatorsk FPV fatality. Replaced four national NPU URLs for the Nov. 2 Donetsk incidents with the canonical Donetsk regional police URL. No incident dates or death totals changed. The source inventory is now 606; incident records remain 227, final documented deaths 548, revision entries 300 (246 dated and 54 null), public minimum 500 and raw arithmetic difference 48. See [Stage 198](STAGE-198-CHECKPOINT.md).


## Open candidate: Sloviansk taxi-driver fatality — Stage 198

A Donetsk regional police evacuation report published Nov. 26 at 15:50 says three Russian UAVs struck a taxi in Sloviansk during a series of evacuation trips and the driver was killed. The same police text was republished by the Interior Ministry, the Donetsk Regional Military Administration, ZMINA, Free Radio and other outlets; those copies are not independent corroboration. Radio Free Europe/Radio Liberty's Dec. 1 report, using a photograph dated Nov. 26, quotes a Donetsk police officer at a crash scene describing a civilian car struck by an FPV drone and a driver killed. The RFE/RL report does not identify the car as a taxi or state the event date, so it may describe the same fatality but does not conclusively establish identity. The police report itself does not date the taxi strike. This appears distinct from the Nov. 26 morning FAB-250 attack already recorded in Sloviansk, but it could overlap with another civilian-car FPV fatality reported from the city. The event date and overlap with daily public casualty reporting remain unresolved. No new incident record or death has been added. Determine whether the taxi strike occurred on Nov. 24, 25 or 26, whether it is the same crash described by RFE/RL, and whether it is already represented in the public minimum before changing the ledger. See [Stage 198](STAGE-198-CHECKPOINT.md) and [Stage 201](STAGE-201-CHECKPOINT.md).


## Nov. 26–30 corroboration — Stage 199

Added Suspilne corroboration for the Nov. 26 Sloviansk FAB-250 fatality and the Nov. 27 Krasnopillia fatality, plus Interfax corroboration for the Nov. 29 Kramatorsk shop fatality. No incident dates or death totals changed. The source inventory is now 609; incident records remain 227, final documented deaths 548, revision entries 300 (246 dated and 54 null), public minimum 500 and raw arithmetic difference 48. The separate Sloviansk taxi-driver fatality identified in Stage 198 remains an unallocated candidate with event date unresolved. See [Stage 199](STAGE-199-CHECKPOINT.md).


## Nov. 12 Bilenke fatality added — Stage 200

Added one separate incident for a woman killed in Bilenke on Nov. 12. Suspilne's Nov. 12 report, Free Radio's Nov. 13 report and Interfax's Nov. 13 report identify the Bilenke death separately from the four deaths later reported in Kramatorsk city. The Nov. 12 public running-minimum increment from 288 to 292 is explicitly allocated in Stage 47 to four Kramatorsk citywide deaths; the Nov. 13 increment from 292 to 297 is allocated to Odesa, Zaporizhia and the Kosmichny industrial facility. No public increment identifies the Bilenke death. It is therefore included in the incident ledger as a documented death but remains outside the historical public minimum, with `ledger_effective_at: null` as an established exclusion. The public minimum remains 500; the ledger rises to 228 records, 613 source records and 549 deaths, making the raw difference 49. The Stage 171 conditional bridge of 49 now matches the observed difference, resolving its prior −1 residual. The Nov. 12 daily incident-ledger total is now four records and seven deaths. See [Stage 200](STAGE-200-CHECKPOINT.md).
