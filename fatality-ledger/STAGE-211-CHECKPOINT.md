# Stage 211 checkpoint — Kherson water utility worker, Nov. 16 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident

Record: `UA-KHE-KHERSON-2026-11-16-WATER-UTILITY-DRONE`.

A Russian drone attack killed 51-year-old Kherson Water Utility pump-station operator Oleksandr Soroka on Nov. 16. His death was reported on Nov. 17. The incident record's existing Suspilne report is supported by both the water utility's announcement and the Kherson City Military Administration's account.

## Sources recovered

1. **Kherson Water Utility, direct Facebook post, Nov. 17:** https://www.facebook.com/share/p/1CNA2gupEx/. Intent links directly to this official post; Suspilne also attributes its report to the utility's Facebook announcement.
2. **Most, Nov. 17 at 10:36:** https://most.ks.ua/news/url/unaslidok-ataki-rosijskogo-drona-zaginuv-pratsivnik-hersonvodokanalu-oleksandr-soroka/. Reports the death of the 51-year-old pump-station operator, citing the Kherson City Military Administration.
3. **Intent, Nov. 17 at 16:39:** https://intent.press/en/news/war/2026/the-occupiers-killed-an-employee-of-the-kherson-water-utility-who-was-repairing-the-water-mains/. Reports the same death and links directly to the water utility's Facebook announcement.

These reports identify the same worker and the same Nov. 16 drone attack. The utility's post and the city administration account provide distinct official attributions. No additional death or incident is created.

## Files changed

- `fatality-ledger/incidents.json`: added the utility's direct Facebook post and the Most and Intent reports; changed evidence classification from media-reported to official-and-media; advanced verification date.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: added the direct utility post and Intent report to the existing Nov. 17 chronology source line; Most was already listed.
- `articles/changes.html`: added this checkpoint.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized source inventory and resume point.

## Inventory after Stage 211

- 228 incident records.
- 655 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 13 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Validation and resume point

The JSON master parses. Incident IDs, source IDs and revision IDs remain unique. The incident CSV is regenerated from JSON. Revision references are unchanged because no revision was added or edited.

Continue the remaining 13 one-source incidents. Keep the two historical-inclusion questions open: Kyiv, Oct. 8, and Horodnia, Nov. 25.

Related records: [Stage 210](STAGE-210-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
