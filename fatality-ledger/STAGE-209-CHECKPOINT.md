# Stage 209 checkpoint — Nov. 2 Donetsk four-community source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Four incident records dated Nov. 2 shared one official National Police source and were the remaining one-source records in that cluster:

- Bilenke — one death from an FPV-drone attack near a DTEK vehicle.
- Druzhkivka — one civilian killed by a drone.
- Kramatorsk — one civilian killed in FPV-drone attacks.
- Sloviansk — one woman killed in an aerial-bomb attack.

The Donetsk Regional Military Administration head's Nov. 2 casualty summary, published through Interfax-Ukraine on Nov. 3, explicitly allocates one death to each of these four settlements. Interfax links directly to Filashkin's official Telegram post.

## Sources added to each of the four records

1. **Vadym Filashkin, direct Telegram post:** https://t.me/VadymFilashkin/19038. The official regional administration summary identifies the four deaths by settlement.
2. **Interfax-Ukraine, Nov. 3 at 11:03:** https://interfax.com.ua/news/general/1230312-amp.html. The report independently reproduces Filashkin's allocation and gives incident-specific descriptions for Bilenke, Druzhkivka, Kramatorsk and Sloviansk.

The original National Police report remains in each record. The added regional administration and Interfax sources corroborate the same four deaths; they do not create additional victims. The four records remain separate and each retains one documented death.

## Files changed

- `fatality-ledger/incidents.json`: added the direct Filashkin post and Interfax report to all four records; changed each evidence classification from official-only to official-and-media; advanced verification dates.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/changes.html`: added this checkpoint.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized source inventory and resume point.

## Inventory after Stage 209

- 228 incident records.
- 650 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 15 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Validation and resume point

The JSON master parses. Incident IDs, source IDs and revision IDs remain unique. The incident CSV is regenerated from JSON. Revision references are unchanged because no revision was added or edited.

Continue the remaining 15 one-source incidents. Keep the two historical-inclusion questions open: Kyiv, Oct. 8, and Horodnia, Nov. 25.

Related records: [Stage 208](STAGE-208-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
