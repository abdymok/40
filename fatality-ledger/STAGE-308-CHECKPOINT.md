# Stage 308 checkpoint — Dec. 5 chronology and dashboard reconciliation

**Date:** Dec. 5, 2026  
**Repository:** `abdymok/40`  
**Branch:** `stage-308-dec5-chrono-dashboard-reconciliation`  
**Previous stage:** [Stage 307](STAGE-307-CHECKPOINT.md)

## Dec. 4 Kyiv attacks added to the chronology

### Central drone strike

Added the separate evening drone strike in Shevchenkivsky district. Debris fell on the roadway near a pharmacy, damaging a nearby administrative building and Suspilne's central office. Four people on the street were injured, including a 15-year-old boy. Suspilne reported no injuries among its staff.

Sources:
- [Klitschko, Telegram post 8357](https://t.me/vitaliy_klitschko/8357)
- [Ukrainska Pravda, Dec. 4, 20:14](https://www.pravda.com.ua/eng/news/2026/12/04/8066124/)
- [Suspilne corporate statement, 21:39](https://corp.suspilne.media/en/news/76069-suspilne-building-in-kyiv-damaged-as-a-result-of-russian-attack/)
- [Suspilne Kyiv, Dec. 4](https://suspilne.media/kyiv/1461450-u-kievi-prolunali-vibuhi-poskodzene-primishenna-suspilnogo/)
- [Kyiv DSNS, Telegram post 6127](https://t.me/dsns_kyiv/6127)

This is a chronology-only entry. It adds no deaths to the ledger.

### Later ballistic attack

Added incident `UA-KYI-KYIV-2026-12-04-EVENING-BALLISTIC-ATTACK` with two documented deaths. Klitschko reported a body found under rubble in Dniprovsky district. KMVA post 23228 reported two people killed citywide. Klitschko's later post 8369 reported 12 injured. Ukrinform's article page shows a 23:01 update confirming two deaths and 12 injured.

Sources:
- [Klitschko, Telegram post 8364](https://t.me/vitaliy_klitschko/8364)
- [KMVA, Telegram post 23228](https://t.me/VA_Kyiv/23228)
- [Klitschko, Telegram post 8369](https://t.me/vitaliy_klitschko/8369)
- [Ukrinform, Dec. 4, 23:01](https://www.ukrinform.ua/rubric-regions/4191877-balisticnij-udar-po-kievu-kilkist-zagiblih-zrosla-do-dvoh-postrazdalih-do-vosmi.html)

The available official updates do not identify the second victim's precise location. The two deaths are recorded once as a citywide residual and are not assigned to individual damaged buildings. The official Telegram sources use date-only publication metadata; the 23:01 timestamp applies only to the Ukrinform article.

## Fatality reconciliation

- Public provisional minimum: **502** through Dec. 4, up from 500.
- Incident ledger: **229 records, 726 sources, 551 final documented deaths**, up from 228 / 722 / 549.
- Raw public-to-ledger difference: **49**, unchanged.
- Revision history: **306 entries**, 247 with non-null `ledger_effective_at`, 59 null.
- Source-date audit: **71 null `published_at` values**, unchanged. All four new sources have publication dates.
- Dec. 4 daily ledger total: **two records, six deaths**.

No existing incident was changed or merged. No historical-inclusion question was resolved or added. The single unresolved question remains the Oct. 8 Kyiv morning death.

## Kyiv alert reconciliation

Three completed citywide intervals were added after the previous Dec. 4, 03:52 cutoff:

- Dec. 4, 10:07–10:27 — 19 minutes
- Dec. 4, 19:43–20:44 — 61 minutes
- Dec. 4, 21:20–22:18 — 57 minutes

The intervals add three alerts and 137 minutes. The revised dashboard total is **440 completed alerts** and **14 days, 12 hours, 49 minutes, 46 seconds** through the Dec. 4, 22:18 all-clear. Source-reported durations are retained.

## Files updated

- `articles/critical-infrastructure-damage.html`: added both Dec. 4 Kyiv entries; updated dateModified, reporting line, fatality minimum and alert figures.
- `articles/changes.html`: added Dec. 5 change-log entry.
- `method/index.html`: updated fatality reconciliation and alert interval audit.
- `fatality-ledger/incidents.json`: added one two-death incident, four source records and one revision.
- `fatality-ledger/incident-ledger.csv`: appended the new incident.
- `fatality-ledger/DAILY-TOTALS.md` and `daily-totals.csv`: Dec. 4 now totals two records and six deaths; overall 229 records and 551 deaths.
- `fatality-ledger/README.md`, `HISTORICAL-INCLUSION-QUEUE.md`, `METHOD-TO-LEDGER-RECONCILIATION.md` and `RECONCILIATION-2026-12-05.md`: synchronized current totals and resume point.

## Validation

- JSON parses successfully.
- 229 incidents, 726 sources, 551 documented deaths.
- 306 revisions: 247 dated, 59 null.
- 71 null source publication dates.
- Public minimum 502; raw difference 49.
- Dec. 4 daily total: two records, six deaths.
- Dashboard alert total: 440; cumulative duration 14d 12h 49m 46s.
- No duplicate incident or source IDs.
