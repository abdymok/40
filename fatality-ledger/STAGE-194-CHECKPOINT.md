# Stage 194 checkpoint — Kyiv casualty-source corroboration and timestamp correction

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Continue the individual-record source audit, prioritizing single-source records where independent reporting or official city records can be recovered. This stage covers two Kyiv incidents, Oct. 20 and Oct. 21.

## Oct. 20 — Holosiivsky filling-station UAV fall

Incident: `UA-KYI-KYIV-HOLOSIIVSKY-2026-10-20-UAV-FALL`.

The existing direct source is Kyiv Mayor Vitali Klitschko's Telegram post at 10:18. Two corroborating reports were added:

- Interfax-Ukraine, published at 10:29, reports one person killed and four injured near a filling station in Holosiivsky district, citing Klitschko: https://interfax.com.ua/news/general/1223001.html
- Suspilne Kyiv reports the same fatality in its Oct. 20 account of the city's attacks: https://suspilne.media/kyiv/1432351-u-kievi-dron-vpav-bila-azs-odna-ludina-zaginula-e-poraneni-aki-naslidki-rosijskoi-ataki-na-stolicu/

The later Suspilne account gives seven injured in the morning incident, reflecting subsequent updates. The ledger continues to count one death, not a separate casualty entry from the later citywide roundup.

## Oct. 21 — Sviatoshynsky high-rise strike

Incident: `UA-KYI-KYIV-SVIATOSHYNSKY-2026-10-21-DRONE-HIGHRISE`.

Two official corroborating records were added:

- The Kyiv City Administration's official attack timeline, published on the Dniprovskyi District State Administration portal, records at 09:18 that two people were killed and two injured in Sviatoshynsky district. It links directly to Klitschko's Telegram post https://t.me/vitaliy_klitschko/7930. Timeline: https://dnipr.kyivcity.gov.ua/news/vorozha-ataka-na-stolytsiu-21-zhovtnia
- Kyiv City Health Department, published at 10:44, confirms two people killed and two injured in the morning attack: https://health.kyivcity.gov.ua/news/u-sviatoshynskomu-raioni-kyieva-vnaslidok-rankovoi-rosiiskoi-ataky-zahynuly-dvoie-liudei

The official city timeline establishes the correct update time as **09:18**, not 09:16. The October chronology has been corrected accordingly. The source list now includes the direct 06:56 mayoral post, the 09:18 mayoral post, the city timeline and the health department confirmation.

## Files changed

- `fatality-ledger/incidents.json`: four corroborating source records added; verification dates advanced to Dec. 4.
- `fatality-ledger/incident-ledger.csv`: regenerated from the JSON source of truth.
- `articles/critical-infrastructure-archive-2026-10.html`: added direct supporting links and corrected 09:16 to 09:18.
- `articles/changes.html`: added this stage to the public change log.
- `fatality-ledger/README.md`: advanced the resume pointer.

## Inventory after Stage 194

- 227 incident records.
- 586 source records.
- 548 final documented incident deaths.
- 296 revision entries: 246 dated effective dates and 50 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 48.
- Facility inventory: 157 grouped entries.

No incident, fatality, revision or public-minimum total changed. No daily total changed.

## Validation

Before editing, the incident CSV was regenerated in memory from the existing JSON and matched the committed CSV byte for byte. After the source additions, the CSV was regenerated using the same field order, sorting and quoting rules. Re-run parity, duplicate-ID, source-URL and revision-reference checks after the next batch of work.

## Resume point

There are 47 one-source incidents in the ledger before Stage 194. This stage adds corroboration to two, leaving 45 one-source incidents. Continue the single-source audit, starting with the remaining Kyiv and regional official-social-post records. Prioritize exact primary post URLs, independent corroboration, and missing publication timestamps. Do not add injuries or repeated citywide tallies as separate fatalities.

The two historical-inclusion questions remain open: Kyiv, Oct. 8, and Horodnia, Nov. 25. Do not change either without source-specific evidence.

Related records: [Stage 191](STAGE-191-CHECKPOINT.md), [Stage 192](STAGE-192-CHECKPOINT.md), [Stage 193](STAGE-193-CHECKPOINT.md), [incident ledger](incidents.json), [reconciliation](RECONCILIATION-2026-12-04.md), [daily totals](DAILY-TOTALS.md) and [October chronology archive](../articles/critical-infrastructure-archive-2026-10.html).
