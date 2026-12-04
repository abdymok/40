# Stage 213 checkpoint — Antonivka drone fatality, Nov. 4 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident

Record: `UA-KHE-ANTONIVKA-2026-11-04-DRONE-ATTACK`.

A Russian drone attack killed a man in Antonivka at about 16:00 on Nov. 4. The victim's identity was still being established in the initial reports. The original Ukrinform item cites Kherson City Military Administration head Yaroslav Shanko. Ukrainska Pravda separately cites Kherson Regional Military Administration head Oleksandr Prokudin for the same time and place.

## Sources recovered

1. **Yaroslav Shanko, direct Facebook post, Nov. 4:** https://www.facebook.com/yaroslav.shanko/posts/pfbid02HxkkrhhYH51xYzYzfjiF31L4EfP6BbhsPMLWJPCWggKEHAARgxzLHBRxAgU37EJbl. Linked by Ukrinform; reports the death at about 16:00.
2. **Oleksandr Prokudin, direct Telegram post, Nov. 4:** https://t.me/olexandrprokudin/16156. Linked by Ukrainska Pravda; reports the same death in Antonivka at about 16:00.
3. **Suspilne Kherson, Nov. 4 at 20:29:** https://suspilne.media/kherson/1445095-u-peredmisti-hersona-antonivci-cerez-ataku-drona-rf-zaginuv-colovik/. Reports the same fatal drone attack and cites Shanko.
4. **Ukrainska Pravda, Nov. 4 at 21:02:** https://www.pravda.com.ua/eng/news/2026/11/04/8061293/. Reports the same attack and cites Prokudin.

The two officials' reports match on the event date, approximate time and location. The reports concern one fatality, not two separate deaths.

## Files changed

- `fatality-ledger/incidents.json`: added two direct official posts and two media reports; changed evidence classification from media-reported to official-and-media; advanced verification date.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: expanded the Nov. 4 Antonivka entry's source line.
- `articles/changes.html`: added this checkpoint.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized source inventory and resume point.

## Inventory after Stage 213

- 228 incident records.
- 661 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 11 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Validation and resume point

The JSON master parses. Incident IDs, source IDs and revision IDs remain unique. The incident CSV is regenerated from JSON. Revision references are unchanged because no revision was added or edited.

Continue the remaining 11 one-source incidents. Keep the two historical-inclusion questions open: Kyiv, Oct. 8, and Horodnia, Nov. 25.

Related records: [Stage 212](STAGE-212-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
