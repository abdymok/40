# Stage 220 checkpoint — Chernihiv region overnight energy-attack fatality, Nov. 19 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident
Record: `UA-CHN-CHERNIHIV-REGION-2026-11-19-ENERGY-ATTACK`.

Prime Minister Serhiy Koretsky reported one person killed in Chernihiv region during the overnight Nov. 19 attacks across 12 regions. He also reported damage to electricity substations in Chernihiv, Zhytomyr and Mykolaiv regions. The available evidence does not identify the victim's settlement or tie the death to a specific substation or facility. The record remains a regional-level residual, not a facility-specific death.

## Sources recovered
1. **Prime Minister Serhiy Koretsky, direct Facebook post, Nov. 19:** https://www.facebook.com/share/p/19D5uzHjH7/. Linked directly by Interfax-Ukraine; reports one death in Chernihiv region and damage to energy facilities in three regions.
2. **Apostrophe, Nov. 19 at 11:36:** https://apostrophe.ua/society/accidents/unochi-rosija-atakuvala-enerhetiku-ta-tsivilni-objekti-rujnuvannja-zafiksuvali-u-12-oblastjakh.html. Reports the one death and eight injured across 12 regions, citing Koretsky.
3. **TSN, Nov. 19 at 14:05:** https://tsn.ua/ukrayina/rosiia-vnochi-atakuvala-12-oblastey-ukrayiny-ye-zahyblyy-i-poraneni-poshkodzeni-pidstantsiyi-ta-ahrosektor-3221287.html. Reports the same regional fatality, citing Koretsky.
4. **Interfax-Ukraine, Nov. 19 at 11:46:** https://en.interfax.com.ua/news/general/1239083-amp.html. Existing report quoting Koretsky.

These reports all relay the same single regional-level death. They do not identify a new victim, settlement or specific facility.

## Files changed
- `fatality-ledger/incidents.json`: added Koretsky's direct Facebook post and two media reports; changed evidence classification to official-and-media.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: chronology already linked Koretsky's direct Facebook post; no archive edit was needed.
- `articles/changes.html`: added this checkpoint.
- `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized source inventory.

## Inventory after Stage 220
- 228 incident records.
- 679 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 4 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Resume point
Continue the remaining 4 one-source incidents. The two historical-inclusion questions remain open: Kyiv, Oct. 8, and Horodnia sawmill, Nov. 25.

Related records: [Stage 219](STAGE-219-CHECKPOINT.md), [incident ledger](incidents.json), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
