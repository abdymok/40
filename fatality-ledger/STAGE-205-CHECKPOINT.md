# Stage 205 checkpoint — Lymanivka, Oct. 22 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Continue the one-source audit. This stage strengthens the existing Oct. 22 Lymanivka fatality record with six additional sources, including direct official social posts and four media reports.

## Incident

Record: `UA-KHA-LYMANIVKA-2026-10-22-ATTACK`.

The existing Kharkiv Regional Military Administration report, published Oct. 22 at 09:03, identifies a 42-year-old woman killed in Lymanivka, Lozova community. It also reports 15 people injured across the region and damage to four private houses in Lymanivka.

## Additional sources

1. Suspilne Kharkiv, Oct. 22: https://suspilne.media/amp/kharkiv/1433655-limanivka-lozivskogo-rajonu-zaznala-rosijskogo-udaru-zaginula-zinka-sered-postrazdalih-diti/
   - Confirms the 42-year-old woman's death, the overnight Oct. 22 attack and the family context. Cites OVA head Oleh Synehubov and Lozova Mayor Serhii Zelensky.
2. Ukrinform, Oct. 22 at 09:20: https://www.ukrinform.ua/rubric-regions/4176937-na-harkivsini-cerez-udari-rf-odna-ludina-zaginula-i-se-15-postrazdali.html
   - Confirms the death and the 13-year-old boy's injury, citing Synehubov.
3. Ukrainska Pravda, Oct. 22 at 06:13: https://www.pravda.com.ua/news/2026/10/22/8059166/
   - Reports the 42-year-old woman's death and quotes Synehubov's statement.
4. Nakypilo, Oct. 22: https://nakypilo.ua/novyny/naslidky-obstriliv-kharkivshchyny-zahynula-zhinka-postrazhdaly-ponad-15-doroslykh-i-ditei/
   - Local reporting says a UAV destroyed a house in Lymanivka and killed a 42-year-old woman, citing regional police; it also records the wider regional update.
5. Direct Kharkiv OVA Telegram post by Synehubov: https://t.me/synegubov/26867
6. Direct Kharkiv regional police Telegram post: https://t.me/police_kh_region/59378

The two direct Telegram URLs were recovered from contemporaneous media reports. The official OVA website source remains in the ledger. The reports all refer to the same one-death incident; none represents an additional fatality.

## Files changed

- `fatality-ledger/incidents.json`: six sources added; evidence classification changed from `official_only` to `official_and_media`; verification date advanced.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-10.html`: source list expanded.
- `articles/changes.html`: Stage 205 entry added.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md` and `method/index.html`: current source inventory updated and resume pointer advanced.

## Inventory after Stage 205

- 228 incident records.
- 636 source records.
- 549 final documented incident deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 21 one-source incidents remain.

No incident date, death count, revision count, public minimum, daily total or facility total changed.

## Resume point

Continue the remaining 21 one-source incidents. Prioritize exact primary sources, direct post URLs, independent reporting and publication timestamps. Keep the Sloviansk taxi-driver candidate unallocated; see [Stage 201](STAGE-201-CHECKPOINT.md). The two historical-inclusion questions remain Kyiv, Oct. 8, and Horodnia, Nov. 25. The Kramatorsk overnight Oct. 21–22 date discrepancy remains open.

Related records: [Stage 203](STAGE-203-CHECKPOINT.md), [Stage 204](STAGE-204-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [reconciliation](RECONCILIATION-2026-12-04.md) and [October chronology archive](../articles/critical-infrastructure-archive-2026-10.html).
