# Stage 207 checkpoint — Kharkiv Novobavarsky, Oct. 24 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident

Record: `UA-KHA-KHARKIV-NOVOBAVARSKY-2026-10-24-DRONE`.

A Russian jet-powered drone struck Kharkiv's Novobavarsky district late on Oct. 24. One person was killed and four injured. The existing Suspilne Kharkiv report identifies the strike and casualty count, citing Mayor Ihor Terekhov, and says Kharkiv Regional Military Administration head Oleh Syniehubov reported a fire in a single-storey building.

## Recovered sources

1. **Mayor Ihor Terekhov, direct Telegram post:** https://t.me/ihor_terekhov/4864. Suspilne links directly to this post for the fatality update. Terekhov reports the casualty toll of one killed and four injured.
2. **Kharkiv Regional Military Administration head Oleh Syniehubov, direct Telegram post:** https://t.me/synegubov/27017. Suspilne links directly to this post for the report of a fire in a single-storey building in the district. This supports the incident location and damage, not the death count.
3. **Ukrinform, Oct. 25 at 00:01:** https://www.ukrinform.net/amp/rubric-ato/4177887-russian-drone-attack-on-kharkiv-kills-one-person-and-injures-others.html. Independent report confirms one killed and four injured, citing Terekhov.

The original Suspilne report remains in the ledger. Its page links to both official Telegram posts, establishing their direct relationship to this incident. The additional reports all concern the same strike and do not represent additional deaths.

## Files changed

- `fatality-ledger/incidents.json`: added three sources; changed evidence classification from `media_reported` to `official_and_media`; advanced verification date.
- `fatality-ledger/incident-ledger.csv`: regenerated from the JSON master.
- `articles/critical-infrastructure-archive-2026-10.html`: added the two direct official posts to the Oct. 24 Kharkiv entry's source line.
- `articles/changes.html`: added this source-recovery checkpoint.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized source inventory and resume point.

## Inventory after Stage 207

- 228 incident records.
- 640 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 20 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Validation and resume point

The JSON master parses. Incident IDs, source IDs and revision IDs remain unique. The incident CSV is regenerated from the JSON master. Revision references are unchanged because no revision was added or edited.

Continue the remaining 20 one-source incidents, prioritizing exact primary sources and direct public post URLs. Keep the two historical-inclusion questions open: Kyiv, Oct. 8, and Horodnia, Nov. 25.

Related records: [Stage 206](STAGE-206-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [October chronology archive](../articles/critical-infrastructure-archive-2026-10.html).
