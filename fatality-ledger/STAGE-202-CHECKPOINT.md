# Stage 202 checkpoint — Kherson and Kharkiv source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Continue the one-source audit, prioritizing incidents with a single source despite the availability of direct primary posts and independent reporting. This stage corroborates three existing November incidents. No incident or death is added.

## 1. Sadove, Nov. 16 — moped rider killed

Incident: `UA-KHE-SADOVE-2026-11-16-MOPED-DRONE`.

The original source remains Kherson Regional Military Administration head Oleksandr Prokudin's direct Telegram post. Two reports were added:

- Ukrainska Pravda, Nov. 16 at 11:40: https://www.pravda.com.ua/news/2026/11/16/8063058/
- Interfax-Ukraine, Nov. 16 at 11:40: https://interfax.com.ua/news/general/1237028.html

Both quote Prokudin: at about 10:20 a drone attacked a man riding a moped near Sadove, killing him. The exact incident date and time are explicit. No count change.

## 2. Ploske, Nov. 17 — 81-year-old woman killed

Incident: `UA-KHA-PLOSKE-2026-11-17-DRONE`.

Added two sources to the Kharkiv Regional Military Administration's Nov. 18 morning report:

- Suspilne Kharkiv, Nov. 18: https://suspilne.media/kharkiv/1454352-cerez-udar-rf-po-velikoburluckij-gromadi-zaginula-zinka-se-odna-mala-poranenna/
- Direct Telegram post by OVA head Oleh Synehubov: https://t.me/synegubov/27801

Suspilne confirms the 81-year-old woman was killed and a 60-year-old woman injured. OVA spokeswoman Anna Hontar told Suspilne the attack occurred at about 04:00 on Nov. 17 and involved a Geran-2 drone. The official Telegram post is the direct source linked from the Suspilne report. The incident date remains Nov. 17.

## 3. Balakliia, Nov. 16 — central strike

Incident: `UA-KHA-BALAKLIIA-2026-11-16-CITY-CENTRE-STRIKE`.

Added four sources to the existing Suspilne report:

- Direct Kharkiv Regional Military Administration post by Oleh Synehubov: https://t.me/synegubov/27739
- Direct Balakliia City Military Administration post by Vitalii Karabanov: https://t.me/vkarabanov/3090
- Interfax-Ukraine, Nov. 16 at 13:09: https://interfax.com.ua/news/general/1237097.html
- Ukrinform, Nov. 16 at 14:23: https://www.ukrinform.net/rubric-ato/4185147-russian-forces-strike-balakliia-in-kharkiv-region-killing-one-injuring-four.html

The two official Telegram posts are linked from the contemporaneous Suspilne report. Interfax and Ukrinform report one person killed in the daytime strike in central Balakliia. The one-death incident count is unchanged.

## Files changed

- `fatality-ledger/incidents.json`: eight source records added across three existing incidents; evidence classifications updated to `official_and_media`; verification dates advanced.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: expanded source lists for Balakliia, Sadove and Ploske.
- `articles/changes.html`: Stage 202 entry added.
- `fatality-ledger/README.md`: resume pointer advanced to Stage 203.

## Inventory after Stage 202

- 228 incident records.
- 621 source records.
- 549 final documented incident deaths.
- 301 revision entries: 246 dated and 55 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 26 one-source incidents remain.

No incident date, death count, revision count, public minimum, daily total or facility total changed.

## Validation

Before editing, the incident CSV regenerated from the JSON matched the committed CSV byte for byte. The daily totals CSV was unchanged because no incident dates or death counts changed. Re-run the full validator and both CSV parity checks after the next batch.

## Resume point

Continue the remaining 26 one-source incidents. Prioritize exact direct primary URLs, independent media corroboration and missing publication timestamps. The Sloviansk taxi-driver fatality remains an unallocated candidate; see [Stage 201](STAGE-201-CHECKPOINT.md). The two historical-inclusion questions remain Kyiv, Oct. 8, and Horodnia, Nov. 25. The Kramatorsk overnight Oct. 21–22 event-date discrepancy remains open.

Related records: [Stage 200](STAGE-200-CHECKPOINT.md), [Stage 201](STAGE-201-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [reconciliation](RECONCILIATION-2026-12-04.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
