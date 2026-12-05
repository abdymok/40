# Stage 324 checkpoint — four dates and one source-ID mismatch

**Date:** Dec. 5, 2026  
**Repository:** `abdymok/40`  
**Previous stage:** [Stage 323](STAGE-323-CHECKPOINT.md)  
**Workstream:** Final source-date audit

## Resolved

1. **`LUTSK-OVA-11357`** — `2026-10-14`. The exact Volyn OVA Telegram post 11357 is the Oct. 14 follow-up on the Lutsk warehouse strike and revised casualty count. Contemporaneous reporting records the regional administration's successive updates that day. [Ukrinform](https://www.ukrinform.net/rubric-ato/4174382-russian-attack-on-lutsk-kills-five-injures-10.html).
2. **`LOZOVA-MARKET-MAYOR-TELEGRAM-12783`** — `2026-10-25`. EuroPulse's Oct. 25 report attributes the fifth death from the Oct. 22 market attack to Mayor Serhii Zelenskyi's Telegram statement. It matches the source note's distinction between the separate Oct. 24 warehouse death and the market victim. [EuroPulse](https://europulse.today/en/deadly-attack-on-lozova-market-fifth-victim-dies/).
3. **`KRAMATORSK-2026-11-24-COUNCIL`** — `2026-11-24`. The Kramatorsk City Council's direct post 28691 reports the death of off-duty rescue worker Ruslan Pryhodskyi. Contemporaneous reports identify the same death on Nov. 24. [Mezha](https://mezha.net/eng/news/mezha-4b9bc886df1694f75fcada9_rescue_worker_ruslan/).
4. **`IZIUM-2026-11-27-DSNS`** — `2026-11-27`. ArmyInform's Nov. 27, 11:27 report directly attributes the Izium fatality to the State Emergency Service's report. [ArmyInform](https://armyinform.com.ua/2026/11/27/okupanty-vdaryly-z-rszv-ta-dronamy-po-izyumu-zagynula-zhinka-shestero-lyudej-postrazhdaly/).

All four dates are date-only. Intermediary publication times are not transferred.

## New source-ID mismatch

- **`KHARKIV-NOVOBAVARSKY-SYNEHUBOV-2026-10-25-27017`** remains undated. Suspilne Kharkiv's Oct. 25 live page for the Novobavarsky district strike links Syniehubov posts **27040 and 27038**, not the ledger's post **27017**. The linked post 27017 has not been matched to the incident. Do not assign a date or substitute a guessed ID. [Suspilne live page](https://suspilne.media/1436171-strilanina-v-kievi-starlink-vidnoviv-robotu-bez-obmezen-svidkosti-1705-den-vijni/).

## Remaining undated source records

The audit began with 71 null `published_at` values. After this stage, **8** remain. They are not automatically errors: source identity/date mismatches and inaccessible originals stay null, with reasons documented. The fixed list is in `incidents.json`.

Open items include:
- Desniansky DSNS post 76920 vs contemporaneous post 76924
- Sloviansk Filashkin post 18660 vs contemporaneous post 18657
- Inaccessible Interfax source page 1217542
- Kropyvnytskyi city council post 50389 vs regional ODA posts 27664/27666
- Podilskyi Klitschko post 8180 vs article-linked post 8186
- Khortytskyi ZOVA post 69071 resolves to a bridge-closure notice, not the casualty update
- Yahotyn Tkachenko post 3088 vs article-linked Kyiv ODA post 65397
- Kharkiv Syniehubov post 27017 vs article-linked posts 27038/27040

## Counts and resume point

- Null source dates at start of Stage 309: **71**
- Resolved in Stages 309–324: **63**
- Null source dates remaining: **8**
- Incidents / sources / documented deaths: **229 / 726 / 551**
- Public provisional minimum: **502**
- Raw public-to-ledger difference: **49**
- Revision entries: **306** (247 dated, 59 null)

**Next action:** close the source-date audit with the remaining records explicitly unresolved, then proceed to the Oct. 8 historical-inclusion question. Do not repeat Stages 289–324.
