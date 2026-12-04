# Stage 215 checkpoint — Horenychi fatality, Nov. 19 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident

Record: `UA-KYI-HORENYCHI-2026-11-19-DRONE-HOUSE`.

A Russian drone struck a private house in Horenychi, Bucha district, on Nov. 19, killing a woman born in 1982. Her husband, born in 1977, was injured. The two children were in kindergarten and were not hurt. The existing Kyiv Regional Military Administration post by Tymur Tkachenko is now corroborated by the community head's direct statement and follow-up media reporting.

## Sources recovered

1. **Bilohorodka community head Anton Ovsiyenko, official website, Nov. 19:** https://anton-ovsienko.com/news/trahediia-u-horenychakh-vnaslidok-vluchannia-voroho-bpla-zahynula-meshkanka-hromady. Direct community statement confirms the location, death and circumstances.
2. **LB.ua, Nov. 19 at 13:35:** https://lb.ua/society/2026/11/19/782286_rosiyskiy_dron_zruynuvav_budinok.html. Reports the death of a woman born in 1982 in Bucha district and the injury to a man born in 1977, citing Tkachenko.
3. **Suspilne Kyiv, Nov. 24:** https://suspilne.media/kyiv/1456701-zaginula-u-vlasnomu-budinku-pid-cas-ataki-drona-u-gorenicah-poprosautsa-z-matiru-troh-ditej/. Follow-up report identifies the victim as 44-year-old Liudmyla Dmytrenko and states she was killed on Nov. 19 in her home in Horenychi, citing Ovsiyenko.

The direct community statement establishes the precise settlement. The reports describe the same woman and same Nov. 19 attack. No additional death is created.

## Files changed

- `fatality-ledger/incidents.json`: added the community head's direct statement and two media reports; changed evidence classification from official-only to official-and-media; advanced verification date.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: expanded the Nov. 19 Horenychi source line.
- `articles/changes.html`: added this checkpoint.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized source inventory and resume point.

## Inventory after Stage 215

- 228 incident records.
- 667 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 9 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Validation and resume point

The JSON master parses. Incident IDs, source IDs and revision IDs remain unique. The incident CSV is regenerated from JSON. Revision references are unchanged because no revision was added or edited.

Continue the remaining 9 one-source incidents. Keep the two historical-inclusion questions open: Kyiv, Oct. 8, and Horodnia, Nov. 25.

Related records: [Stage 214](STAGE-214-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
