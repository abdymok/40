# Stage 212 checkpoint — Kramatorsk FPV fatality, Nov. 3 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident

Record: `UA-DON-KRAMATORSK-2026-11-03-FPV-STRIKE`.

The existing National Police report, published Nov. 4, records one civilian killed by an FPV drone in Kramatorsk during the previous day. Two additional sources clarify the same Nov. 3 incident: the Donetsk Regional State Administration's Nov. 4 operational report says three FPV strikes in Kramatorsk killed one person and damaged a private house and two cars; Novosti Donbassa's Nov. 8 retrospective report says an FPV drone struck a private house and killed a man in Kramatorsk on Nov. 3.

This is distinct from the Nov. 2 Kramatorsk fatality and from the Nov. 3 Yasnohirka aerial-bomb fatality. The retrospective report distinguishes the two Nov. 3 events.

## Sources recovered

1. **Donetsk Regional State Administration, Nov. 4 at 09:55:** https://dn.gov.ua/en/news/operatyvna-sytuatsiia-po-oblasti-stanom-na-ranok-4-lystopada. Confirms one person killed in Kramatorsk following three FPV-drone strikes.
2. **Novosti Donbassa, Nov. 8 at 22:44:** https://novosti.dn.ua/news/406739-za-pyat-dib-kramatorska-gromada-zaznala-34-obstriliv-devyatero-zagyblyh-i-12-poranenyh/. Retrospective report attributes the death to a Nov. 3 FPV strike on a private house in Kramatorsk, citing the city council.

The original National Police report remains in the ledger. All three sources support the same one-death incident. No additional death is created.

## Files changed

- `fatality-ledger/incidents.json`: added the regional administration report and Novosti Donbassa retrospective; changed evidence classification from official-only to official-and-media; advanced verification date.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: added the two sources to the Nov. 4 Donetsk regional casualty entry.
- `articles/changes.html`: added this checkpoint.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized source inventory and resume point.

## Inventory after Stage 212

- 228 incident records.
- 657 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 12 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Validation and resume point

The JSON master parses. Incident IDs, source IDs and revision IDs remain unique. The incident CSV is regenerated from JSON. Revision references are unchanged because no revision was added or edited.

Continue the remaining 12 one-source incidents. Keep the two historical-inclusion questions open: Kyiv, Oct. 8, and Horodnia, Nov. 25.

Related records: [Stage 211](STAGE-211-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
