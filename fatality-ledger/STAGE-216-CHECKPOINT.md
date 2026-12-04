# Stage 216 checkpoint — Kosmichny district car fatality, Nov. 16 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident

Record: `UA-ZAP-ZAPORIZHIA-KOSMICHNY-2026-11-16-FPV-CAR`.

A Russian FPV drone struck a car in Zaporizhia's Kosmichny district on the evening of Nov. 16. The regional administration's first update said the driver's condition was unknown. Its follow-up confirmed the driver had died. The existing Interfax report and the newly added official posts all describe this same one-death incident.

## Sources recovered

1. **Mykhailo Semikin, direct Telegram post, Nov. 16 at 23:46:** https://t.me/zoda_gov_ua/69094. Initial report of the FPV strike and car explosion; driver's condition was being established.
2. **Mykhailo Semikin, direct Telegram post, Nov. 17 at 09:42:** https://t.me/zoda_gov_ua/69096. Confirms the driver died. This is the official post linked in the chronology archive.
3. **Interfax-Ukraine, Nov. 17 at 09:42:** https://en.interfax.com.ua/news/general/1237594.html. Follow-up reporting quotes Semikin's confirmation of the driver's death.
4. **Interfax-Ukraine, Nov. 17 at 00:08:** https://interfax.com.ua/news/general/1237477.html. Existing source reporting the death and linking the official Telegram channel.

The two official posts establish the sequence from initial strike to confirmation of death. The reports refer to one driver and one fatality.

## Files changed

- `fatality-ledger/incidents.json`: added the initial and fatality-confirmation Telegram posts and the follow-up Interfax report; changed evidence classification to official-and-media; advanced verification date.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: added the initial official Telegram post and follow-up Interfax report to the source line.
- `articles/changes.html`: added this checkpoint.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized source inventory and resume point.

## Inventory after Stage 216

- 228 incident records.
- 670 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 8 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Validation and resume point

The JSON master parses. Incident IDs, source IDs and revision IDs remain unique. The incident CSV is regenerated from JSON. Revision references are unchanged because no revision was added or edited.

Continue the remaining 8 one-source incidents. Keep the two historical-inclusion questions open: Kyiv, Oct. 8, and Horodnia, Nov. 25.

Related records: [Stage 215](STAGE-215-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
