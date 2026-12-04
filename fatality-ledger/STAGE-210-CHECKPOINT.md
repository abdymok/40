# Stage 210 checkpoint — Marhanets community, Nov. 10 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident

Record: `UA-DNE-MARGANETS-COMMUNITY-2026-11-10-DRONE-HOME`.

The existing Dnipropetrovsk regional police report identifies a 43-year-old man who died in hospital after a drone-dropped munition struck a private home in a village in Marhanets community on Nov. 10. The settlement is not named and remains unset in the ledger.

## Sources recovered

1. **National Police of Ukraine, direct Telegram post, Nov. 11 at 10:45:** https://t.me/UA_National_Police/81761. The direct post is already linked from the Nov. 11 chronology entry. It supports the death, event date and Marhanets-community location but does not identify the village.
2. **Glavnoe / Ukraine Top News, Nov. 11 at 12:47:** https://glavnoe.in.ua/en/news-en/four-people-killed-in-russian-strikes-on-dnipropetrovsk-region/amp. Reports that a drone-dropped munition struck the grounds of a private home in an unnamed village in Marhanets community. It confirms the 43-year-old man's death in hospital. It cites the National Police and is therefore a media relay, not an independent eyewitness source.

The official Telegram post and the media report reproduce the same fatality already in the regional police report. They are not additional deaths. No village has been inferred or added.

## Files changed

- `fatality-ledger/incidents.json`: added the National Police direct post and Glavnoe report; changed evidence classification from official-only to official-and-media; advanced verification date.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: added Glavnoe as a secondary source to the Nov. 11 Dnipropetrovsk regional fatality roundup; the direct National Police post was already listed.
- `articles/changes.html`: added this checkpoint.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized source inventory and resume point.

## Inventory after Stage 210

- 228 incident records.
- 652 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 14 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Validation and resume point

The JSON master parses. Incident IDs, source IDs and revision IDs remain unique. The incident CSV is regenerated from JSON. Revision references are unchanged because no revision was added or edited.

Continue the remaining 14 one-source incidents. Keep the two historical-inclusion questions open: Kyiv, Oct. 8, and Horodnia, Nov. 25.

Related records: [Stage 209](STAGE-209-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
