# Stage 412 — January reconciliation and source review

**Recorded:** 2 January 2027  
**Branch:** `reconciliation-2027-01`  
**Base:** `main` at `e5096e24b74aeb1266c8aede4db69ad72b453c90`  
**Status:** draft reconciliation; not merged or published

## 1. Governing cutoffs and approval

Peter approved the remaining corrections on 2 January. Work remains on the reconciliation branch; approval to make corrections is not treated as approval to merge or publish before final validation.

The record remains closed. No event after 31 December 2026, 23:59:59 Kyiv time, is added. The SOP's more specific fatality rule governs: routine fatality coverage ends at 30 December, 23:01, with only extraordinary events between then and 31 December, 23:59:59 eligible. The general event window through 31 December does not authorize ordinary 31 December fatality additions. No January event or report that changes no published fact is added.

## 2. Fatality change table

| Record ID | Previous value | Reconciled value | Effect on D | Effect on P | Evidence / reason |
|---|---:|---:|---:|---:|---|
| `UA-KYI-CHABANY-2026-10-20-KYIV-ODESA-ROAD-STRIKE` | No incident record | 3 deaths | +3 | 0 | Kyiv Regional Police and Suspilne independently report three killed near the Kyiv–Odesa highway in Chabany. The historical inclusion register confirms the three were already included in P at the 22 October 118→121 update. This is a ledger backfill, not a new P contribution. |
| `UA-ZAP-NOVOMYKOLAIVKA-2026-12-27-FPV-CAR-STRIKE` | No incident record | 1 death | +1 | +1 | Zaporizhia Regional Police's 28 December 24-hour report and 5 Kanal identify a 78-year-old man killed when an FPV drone struck a car in Novomykolaivka. This is distinct from the three deaths already recorded in the 28 December Zaporizhia-city private-house strike. |
| `UA-ZAP-ZAPORIZHIA-2026-12-11-MUNICIPAL-BUS-STRIKE` | 20 deaths; 16 injured | 21 deaths; 33 injured | +1 | +1 | Zaporizhia Regional Prosecutor's Office update on 12 December (10:23) and UA4.News report. The additional death is one revision to the existing municipal-bus incident. The separate six-death minibus strike is unchanged. |
| `UA-KHA-IZIUM-2026-12-05-LANCET-STRIKE` | Scope: `unresolved`; 1 death | Scope: `civilian`; 1 death | 0 | +1 | Kharkiv Regional Prosecutor's Office identifies the person killed in the MAN-lorry strike as a 46-year-old freight forwarder; LB.ua corroborates. The death is now included in P. |
| `UA-ZAP-KOMYSHUVAKHA-2026-11-02-HUMANITARIAN-HUB` | Scope: `mixed_non_combatant`; 72 deaths | Scope: `unresolved`; 72 deaths | 0 | 0 | OHCHR's 16 December report verifies 67 civilians and reports four military personnel also killed; AP's 18 December investigation identifies four territorial-defence personnel and one medic among the 72. The complete victim-role composition is not reconciled. The 72-death total is unchanged and remains outside P and the wholly-civilian subtotal. |

### Public-minimum bridge

- Published baseline: D = 760; P = at least 703 through 30 December; D−P = 57.
- Chabany: +3 to D; no change to P because the three deaths were already in P at the 22 October 118→121 update.
- Novomykolaivka: +1 to D and +1 to P, effective 28 December.
- Municipal bus: +1 to D and +1 to P, effective 12 December. The 20-death component was already in the public-minimum bridge; the 21st death was not.
- Izium, 5 December: the victim was identified as a 46-year-old freight forwarder; reclassification from unresolved to civilian adds one to P and the wholly-civilian subtotal, effective 2 January, with no change to D.
- Zaporizhia, 22 December: Ukrainska Pravda reported the SES updated the evening citywide aggregate from six to seven killed on 23 December. D +1; P unchanged. A separate official-source report identifies a 55-year-old civilian woman in the same evening's casualty set, but available sources do not establish whether she is included in the seven-death aggregate. She is counted once in P; no eighth death is inferred. The aggregate's victim-level composition remains unresolved.
- Komyshuvakha: classification correction only; no change to D or P.
- Reconciled candidate: D = 766; P = at least 706 through 30 December; D−P = 60. The arithmetic difference is not an identified list of people and is not forced to zero. A remains `NOT_COMPUTED`.

### Candidate ledger totals

| Measure | 31 December published baseline | 2 January reconciliation draft |
|---|---:|---:|
| Incident records | 353 | 355 |
| Documented deaths (D) | 760 | 766 |
| Wholly-civilian record subtotal | 673 | 679 |
| Source records | 1,007 | 1,018 |
| Revisions | 446 | 452 |
| Public civilian minimum (P) | ≥703 | ≥706 |
| D−P | 57 | 60 |
| Accepted incident contribution (A) | NOT_COMPUTED | NOT_COMPUTED |

The three Chabany deaths, one Novomykolaivka death, one municipal-bus revision, the Izium status reclassification and the Zaporizhia aggregate revision are each represented once. The Izium death raises P and the wholly-civilian subtotal but not D; the Zaporizhia aggregate revision raises D but not P. The 72-death Komyshuvakha record is not included in the wholly-civilian subtotal.

## 3. Records reviewed and limits retained

### Large records (20 or more deaths)

- Pryluky, 7 October — 22 deaths. The OHCHR October report corroborates the 22-death total. No toll change.
- Kramatorsk bus strike, 8 October — retained at 30 deaths. The later City Council recap and the 26 October police response reported 30 killed and 20 injured. The earlier 8 October SES report carried by Interfax explicitly reported 33 killed in the bus strike and then separately reported three killed in Bilenke; the 33 is not explained by simply adding Bilenke. OHCHR verified 11 civilians and said 19 further reported deaths were pending identification. The three-death discrepancy remains unresolved; no deaths are reassigned to Bilenke or another incident.
- Zaporizhia residential strike, 10 October — retained at 23 deaths on the local final count. OHCHR's October report verifies 21 civilian deaths; the two-count difference is disclosed, not subtracted or reassigned.
- Komyshuvakha humanitarian hub, 2 November — retained at 72 deaths; four people reported missing remain excluded. OHCHR verifies 67 civilians and reports four military personnel also killed; AP's investigation identifies four territorial-defence personnel and one medic among the 72. The total composition is not reconciled; scope is now `unresolved`, not wholly civilian or `mixed_non_combatant`. AP's direct page did not open; search-indexed AP investigation text was available and is recorded as such, not as a direct-page reopen.
- Zaporizhia municipal bus, 11 December — revised to 21 deaths and 33 injured, as above. The six-death Oleksandrivsky-district minibus strike remains a separate incident.

### Twelve records marked “check” in the 23 December public release

All 12 were reviewed against the available ledger evidence and source notes. No unsupported toll change, victim-status assignment, or overlap resolution was made. The unresolved reasons remain:

1. `UA-DON-KRAMATORSK-2026-10-08-TWO-BUSES-STRIKE` — 30 local police/city vs 33 earlier SES deaths; difference unresolved.
2. `UA-KYI-KYIV-2026-10-08-MORNING-ATTACK-UNALLOCATED` — the morning citywide death cannot be reliably assigned to the named Holosiivsky debris site; historical P membership remains indeterminate.
3. `UA-KHA-LOZOVA-2026-10-22-CENTRAL-MARKET` — local sources report five deaths; OHCHR verifies four civilians. The fifth reported death is not independently reconciled.
4. `UA-DNE-DNIPRO-2026-11-16-UNIDENTIFIED-SECOND-DEATH` — the additional regional death is not tied to a specific site or incident.
5. `UA-KYI-KYIV-2026-12-02-CITYWIDE-RESIDUAL` — citywide totals differ by one; no additional site or person can be isolated.
6. `UA-KYI-KYIV-HOLOSIIVSKY-2026-12-02-DISTRICT-RESIDUAL` — district total exceeds the named-site count by one; location remains unknown.
7. `UA-KYI-KYIV-2026-12-03-CITYWIDE-RESIDUAL` — five citywide deaths, four attributed to the Oasis site; the fifth remains unallocated.
8. `ADD-2026-12-07-SLOVIANSK` — one media-reported death retained; the direct official Telegram post was not retrievable in this review.
9. `UA-DON-SLOVIANSK-2026-12-09-CITYWIDE-RESIDUAL` — regional total and named-site reporting do not establish the separate site for the residual death.
10. `UA-ZAP-ZAPORIZHIA-2026-12-19-SATURDAY-ATTACKS` — two deaths are retained for 19 December; the DSNS aggregate includes a death from 18 December and is not added again.
11. `UA-DNE-BOHDANIVKA-2026-12-22-ATTACK-ONE-KILLED` — one reported death; civilian/military status remains unresolved.
12. `UA-ZAP-ZAPORIZHIA-2026-12-22-EVENING-ATTACK-SIX-KILLED` — seven-death aggregate after the 23 Dec SES update reported by Ukrainska Pravda; a separate report identifies a 55-year-old civilian woman in the same evening's casualty set, but her inclusion in the seven-death aggregate is not established; she is counted once in P and no eighth death is inferred. The aggregate's victim-level composition remains unresolved.

### Three records marked “unresolved” in the 23 December release

- `UA-KHA-IZIUM-2026-12-05-LANCET-STRIKE` — resolved on 2 January. The Kharkiv Regional Prosecutor's Office identified the person killed as a 46-year-old freight forwarder in a MAN lorry; LB.ua corroborates. Reclassified as civilian and included in P (+1), with D unchanged. Sources: <https://t.me/prokuratura_kharkiv/31611> and <https://en.lb.ua/news/2026/12/05/53064_man_killed_five_injured_russian.html>.
- `UA-KYI-KYIV-SVIATOSHYNSKY-2026-12-22-BALLISTIC-STRIKE` — one death; retain the release's unresolved status pending source-level attribution.
- `UA-KYI-KYIV-2026-12-22-BALLISTIC-ATTACK-ADDITIONAL-RESIDUAL` — one residual death; no reliable named-site allocation.

### Late fatality leads

- Chabany — resolved and ledgered as above; P unchanged.
- Zaporizhia region, 27 December — resolved: three city deaths are already in the 28 December Dniprovsky private-house record; the separate Novomykolaivka death is now ledgered and added once to P.
- Sloviansk, 27 December — one late report remains under overlap review against the 26 December evening incident; no additional death added.
- Dnipro, 29 December — regional report does not identify a distinct site beyond the already recorded incidents; no additional death added.
- Kharkiv region, 29 December — the two Barvinkove deaths and one Izium death are represented by existing records; no extra death added.

The 22 December Zaporizhia aggregate was updated from six to seven deaths in the 23 December SES report carried by Ukrainska Pravda. A separate official-source report identifies a 55-year-old civilian woman in the same evening's casualty set, but available sources do not establish whether she is included in the seven-death aggregate. She is counted once in P; the aggregate remains seven, and no eighth death is inferred. Its victim-level composition remains unresolved.

## 4. Infrastructure damage register

- Public chronology-derived damage CSV: 998 observations (943 approved, 55 held for review).
- Private register v1.11: 1,537 observations (1,448 approved, 89 review); source inventory: 801 entries on the 31 December snapshot branch.
- The 44 public follow-up report IDs were cross-checked against the private register: 43 exact ID matches; one alias remains. Public `obs-2026-12-21-zaporizhia-dniprohes-road-overpass` maps to private `obs-2026-12-21-zaporizhia-dniprohes-overpass`. Preserve both identifiers; this is one follow-up, not a new site.
- All four Zaporizhia Dnipro-crossing follow-up observations remain held pending current official confirmation and a site-specific physical-damage/usability assessment. Kremenchuk and Kyiv North Bridge reports also lack an adequate physical-damage assessment. No held row is promoted.
- The seven-entry coding gap disclosed in the 23 December release cannot be safely enumerated from the available crosswalk. Broad text/source matching produces false positives; retain the gap rather than guess.
- The private v1.11 source inventory is a 31 December snapshot with 801 entries. The private register's top-level README, data/README, data/observations/README, data/inventory/README and data/source/README have been updated to describe v1.11 on branch `inventory-refresh-2026-12-31`; no observation data were changed. The current HTML chronology now has 802 article elements after the new Novomykolaivka entry; a new source-inventory version should be cut from the frozen final HTML before the 14 January release. The v1.11 baseline is not silently relabelled.

No damage observation is added for the Novomykolaivka fatality: the report establishes a death but no physical infrastructure damage.

## 5. Chronology and alerts

### Chronology

The active page and three monthly archives contain 802 article elements: active page 92, October archive 232, November archive 310, December archive 168. All 802 article IDs are unique. The total comprises three project notices, two contextual 30 September entries and 797 event entries in the 1 October–31 December window. The Chabany deaths remain in the 20 October day summary, now linked to the police and Suspilne sources; the new Novomykolaivka fatality has one new chronology entry. No existing ID or anchor was reused or deleted.

### Kyiv air alerts

The closed record is frozen at 31 December 2026, 23:59:59 Kyiv time: 552 completed citywide intervals and 18 days, 0 hours, 28 minutes, 52 seconds under alert.

The preserved Kyiv Digital municipal history snapshots retrieved on 31 December 14:17:50 and 1 January 14:46:15 are byte-identical; both report the latest state change as 30 December, 21:36:53, and neither contains a 31 December interval. The two completed January intervals shown in later live history (1 January 23:00–23:13; 2 January 04:27–04:37) are out of scope and excluded. Telegram's 1 January endpoint is one minute later than Kyiv Digital; Tryvoha's 2 January all-clear is one minute later. The 30 December Air Alert Stat aggregate remains 8 hours 34 minutes versus 8 hours 28 minutes 42 seconds summed from the eleven municipal source-reported durations; the 5 minutes 18 seconds discrepancy is disclosed and not added.

## 6. Sources reopened, inaccessible and not archived

### Reopened or retrieved in this pass

- Kyiv Regional Police and Suspilne, Chabany (20 October).
- Zaporizhia Regional Police and 5 Kanal, Novomykolaivka (28 December).
- Zaporizhia Regional Prosecutor's Office Telegram update and UA4.News, municipal bus (12 December).
- OHCHR October 2026 protection-of-civilians report; OHCHR November 2026 protection-of-civilians report.
- Interfax-Ukraine and Suspilne, Kramatorsk bus toll discrepancy.
- Interfax-Ukraine, Sloviansk 7 December fatality.
- Ukrinform, Zaporizhia 22 December aggregate (search/open returned the report text).
- AP's 18 December Komyshuvakha investigation was available through search-indexed text; the direct AP article page did not open and is not described as a direct-page reopen.

### Inaccessible or not text-retrievable

- Early Ukrinform Kramatorsk 33-death report and the Kramatorsk City Council recap.
- SFG Media and ISW bridge assessments.
- Direct Telegram posts from Zaporizhia regional administration, police and prosecutor, and several Kyiv municipal posts.
- AP's direct investigation page; indexed text only.
- Several other official Telegram posts returned unavailable or non-text page shells.

Save Page Now's first response arrived on 2 January at 10:07:52 UTC: 20 URLs found, 15 reported saved, five errors, and 30 captured embeds. The five-URL retry response arrived at 10:33:34 UTC: four saved and one failed, with eight further embeds. The original 20-source batch therefore has 19 URLs reported saved (38 embeds) and one remaining error: Suspilne Chabany. Its second single-URL retry returned job failed (0 embeds) at 11:02:02 UTC; a third retry, grouped with two other failed URLs, has been sent. Of the three additional sources, LB.ua was reported saved (2 embeds), while the Kharkiv Regional Prosecutor's Office Telegram post and the Ukrainska Pravda report failed (0 embeds each). Across the original 23 requests, 20 URLs are reported saved (40 embeds) and three remain in error; a retry containing only those three URLs was sent on 2 January. Two alternate URLs for the failed Kharkiv prosecutor and Ukrainska Pravda sources were then submitted separately; both pages were web-checked and verified to contain the intended source content, and both capture responses are pending. The request log now contains 25 rows. The per-URL request log records every returned link exactly as supplied; each is labelled "First Archive Seed URL". Retain those exact seed links, but verify that each resolves to the intended target-page snapshot before using it as a canonical archive citation. The private register's automated archive workflow remains hardcoded to the historical v1.4 queue; its capture mode requires repository Actions secrets and a manual workflow dispatch. That workflow was not dispatched here. Unopened links are not marked checked.

## 7. GitLab backup

- `abdymok/40`: the GitLab mirror workflow succeeded on the baseline; subsequent reconciliation-branch backup runs also succeeded with the new `github-actions-mirror` token. The latest completed branch backup before this note update was run `53281071158`, which successfully backed up commit `676a4281c5b2f7b2f85ec067d8b2687862720b01`. Subsequent documentation commits continue to trigger the same push backup workflow.
- `abdymok/abdymok.github.io`: the backup workflow completed successfully in run `53284501070` on commit `58927c55e32264700fefd2f8634bab72b84a9538` after the repository's `GITLAB_TOKEN` secret was replaced. The prior authentication failure in run `53274565582` is resolved. Both `abdymok/40` and `abdymok/abdymok.github.io` GitLab backup workflows are now green. No remaining GitLab credential or mirror issue is recorded.
- Keep backup-on-push. Remove the daily alert-snapshot and nightly backup schedules only after the 14 January approval and freeze sequence.

## 8. Validation and publication state

### Before editing

Baseline commit: `e5096e24b74aeb1266c8aede4db69ad72b453c90`. Existing main-branch workflow run `53258172360` passed:
- `scripts/validate_fatality_ledger.py`
- `scripts/export_fatality_ledger.py --check`
- `scripts/check_publication.py`
- `scripts/check_chronology.py`
- Jekyll build and Pages deployment

The baseline GitLab backup run `53271704010` succeeded for `abdymok/40`.

### After editing

Post-edit validation passed on commit `7ecabc49aa65823e015f1e492d7993c0460106cd` in PR workflow run `53280151035`: fatality-ledger/CSV gate PASS; key-pages/headline-minimum gate PASS; chronology anchors/archive-pointers gate PASS; Jekyll build PASS; advisory cross-page figure and ledger review PASS; emergency bypass skipped. The deploy job was skipped because this is a pull-request build, not a merge to main. The canonical JSON, incident CSV, daily totals and dated public fatality CSV were regenerated or updated on the branch. Do not merge to `main`, tag, freeze or publish Zenodo until the live phone/desktop checks and remaining external handover items are recorded.

## 9. Remaining work before 14 January

1. Run and record all post-edit validators and Pages build/deployment checks on the final reconciliation commit.
2. Reconcile or explicitly retain the seven uncoded damage entries; do not guess their identities.
3. Keep the 55 public held rows and 89 private review rows visible unless new site-specific evidence satisfies the existing promotion criteria.
4. Verify the 20 returned Save Page Now seed links against their intended targets; record the three-URL retry response for the three failed sources, and list dead links without marking unopened links checked.
5. Cut a new source inventory version from the final 802-entry chronology; preserve the 31 December v1.11 snapshot unchanged.
6. GitLab backup authentication is resolved in both repositories (website run `53284501070`; chronology run `53281181597` on the reconciliation head). Preserve backup-on-push.
7. On 14 January, after final approval, update the closure box and all public dataset notes, run the gates, verify live pages on phone and desktop, log the handover, tag and freeze, remove the daily alert-snapshot and nightly backup schedules while retaining backup-on-push, and publish Zenodo only from the frozen tag.
8. Refresh the bibliography appendix and posters only from the approved frozen figures.

The 31 December published figures remain the served baseline until the reconciliation branch passes final validation and is approved for publication.


### Latest branch verification — 2 January, 10:31 UTC

After the Save Page Now result log and the GitLab backup closeout were updated, the current PR head `dbb8b6bdddc24c15a2a7e0c13319adb519915e3d` passed the full Pages workflow build in run `53284944038`: fatality ledger/CSV, key pages/headline minimum, chronology anchors/archive pointers, Jekyll build and advisory cross-page review all passed. The deploy job was skipped because the change is still in a pull request. The GitLab backup for the same head passed in run `53284937649`. The branch remains unmerged and unpublished.


### Validation follow-up — 2 January 2027

Pages workflow run `53285777315` on commit `7bc85177fae2650a912e2cc58fcae67fc74cacee` failed at the fatality ledger/CSV gate. The canonical JSON validation passed (355 records, 765 deaths, 1,017 source records); the deterministic exporter check found the manually edited `incident-ledger.csv` stale because its publisher field did not exactly match the canonical source record. The CSV is now regenerated from `incidents.json` using the exporter's exact ordering and field rules; the next workflow run is the verification. GitLab backup run `53285772936` succeeded. The PR remains unmerged and unpublished.


### Validation follow-up — 2 January 2027, 10:40 UTC

Pages workflow run `53285918086` on commit `e11296e162cf9dc748e202781bce1431ee8dcecb` passed the fatality ledger and deterministic CSV export gates, then failed the key-pages/headline-minimum gate because the active chronology dashboard still showed `≥705` while the overview had been updated to `≥706`. The active chronology dashboard and its detail preview are now aligned to `≥706`, with the Izium reclassification explained. The next Pages run is the verification. The GitLab backup for commit `e11296e162cf9dc748e202781bce1431ee8dcecb` was still running at this note's preparation.


### Latest validation — 2 January 2027, 10:48 UTC

Pages workflow run `53286677672` on commit `14e314c74732460b804d2fbe79f61ed407b88592` completed successfully: fatality ledger/CSV gate, key-pages/headline-minimum gate, chronology anchors/archive pointers, Jekyll build, advisory cross-page review and artifact upload all passed. The deploy step was skipped because this remains a pull request. GitLab backup run `53286674524` for the same commit also succeeded. The PR remains open, unmerged and unpublished.


### Validation and archive-log follow-up — 2 January 2027, 11:00 UTC

Pages workflow run `53287721064` on commit `5d7b121181c483ee98be40e19d86358ba62ea947` completed successfully; the fatality ledger/CSV, key-pages/headline-minimum, chronology anchor/archive-pointer gates, Jekyll build, advisory review and artifact upload passed. GitLab backup run `53287714778` also succeeded. The Save Page Now request log now parses as 25 rows with six columns each: 20 URLs reported saved (40 embeds), three failed original URLs and two alternate-URL requests pending. LB.ua was saved; Chabany, the original Kharkiv prosecutor post and the Ukrainska Pravda AMP URL failed. The three failed originals were retried; alternate non-AMP/public-channel URLs for the latter two were also submitted.
