# Stage 219 checkpoint — Dovzhyk road fatality, Nov. 25 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident
Record: `UA-KHA-DOVZHYK-2026-11-25-ROAD-ATTACK`.

Two people were found dead inside a burned car on the roadside between Myronivka and Dovzhyk in Zolochiv community on Nov. 25. The regional administration's Nov. 26 report had allocated two deaths to the road near Dovzhyk. The newly recovered Kharkiv Regional Prosecutor's Office Telegram post and Kharkiv Times report clarify the discovery and preliminary identities: a 54-year-old man and a 51-year-old woman, believed to be a married couple from Zolochiv. The attack mechanism was described as a likely Russian UAV strike; forensic identification was pending.

## Sources recovered
1. **Kharkiv Regional Prosecutor's Office, direct Telegram post, Nov. 25 at 18:14:** https://t.me/prokuratura_kharkiv/31488. Reports the burned car and remains of two people, with preliminary ages and hometown.
2. **Kharkiv Times, Nov. 25:** https://times.kharkiv.ua/2026/11/25/rosiyani-znovu-vbili-dvoh-lyudej-v-avtivtsi-na-harkivshhini/. Cites Zolochiv Settlement Military Administration and confirms the location, two victims and pending forensic identification.
3. **Kharkiv Regional Military Administration, Nov. 26 at 09:01:** https://kharkivoda.gov.ua/news/138096. Existing source allocating two deaths to the road near Dovzhyk and distinguishing them from two separate deaths in Kharkiv city.

The sources refer to two people in one vehicle and one incident. The documented death count remains two.

## Files changed
- `fatality-ledger/incidents.json`: added the prosecutor's direct Telegram post and Kharkiv Times report; changed evidence classification to official-and-media.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: expanded the Nov. 25 Dovzhyk source line.
- `articles/changes.html`: added this checkpoint.
- `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized source inventory.

## Inventory after Stage 219
- 228 incident records.
- 676 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 5 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Resume point
Continue the remaining 5 one-source incidents. The two historical-inclusion questions remain open: Kyiv, Oct. 8, and Horodnia sawmill, Nov. 25.

Related records: [Stage 218](STAGE-218-CHECKPOINT.md), [incident ledger](incidents.json), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
