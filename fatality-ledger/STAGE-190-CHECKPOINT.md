# Stage 190 checkpoint — recover official Sloviansk source and complete URL-duplicate check

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Continue the individual-record source audit after Stage 189. Check source identity, direct publisher URL, article content and whether multiple source records in one incident actually represent separate publications.

## Material correction: Nov. 17 Sloviansk deaths

The incident `UA-DON-SLOVIANSK-2026-11-16-ATTACKS` contained two source records with the same URL, `https://censor.net/ua/n4034334`. One was labelled as a direct National Police of Ukraine statement and the other as a Censor.NET news report. The URL belonged to the Censor.NET article, so the official-source record was mislinked.

Recovered the original official report:
https://npu.gov.ua/news/obstrily-zabraly-zhyttia-chotyrokh-liudei-na-donechchyni

The official National Police page opened directly. It was published Nov. 18 at 09:45 and reports two deaths in Sloviansk, one in Yasnohirka and one in Shabelkivka. The source record `SLOVIANSK-16-NPU-2026-11-18` now points to this official URL and carries the exact publication timestamp. The separate `SLOVIANSK-16-CENSOR-2026-11-18` record remains linked to Censor.NET as media corroboration.

The Nov. 18 chronology entry was corrected from Media to Official and now links both the direct police report and the Censor.NET article. The two Sloviansk deaths, the four-person regional total, and every project count remain unchanged.

## Individual-record audit results

The following source pages were directly opened and checked against the incident record:

- Kherson, Oct. 6 — Suspilne confirms Dr Yuriy Zimin died in hospital on Nov. 16 from injuries sustained in the Oct. 6 drone attack.
- Lymanivka, Oct. 22 — Kharkiv Regional Military Administration confirms a 42-year-old woman was killed.
- Kharkiv, Oct. 24 — Suspilne confirms the Novobavarsky jet-powered drone strike killed one person and injured four. Stage 189 replaced the unrelated RBC shopping-centre link with this exact report.
- Kramatorsk, Nov. 5 — Suspilne confirms a man was killed when an FPV drone attacked a civilian car, citing the Donetsk Regional Prosecutor's Office.
- Antonivka, Nov. 4 — Ukrinform confirms a man was killed by a Russian drone at about 16:00, citing the Kherson City Military Administration.
- Balakliia, Nov. 16 — Suspilne confirms one person killed and five injured, citing the regional and city military administrations.
- Kherson, Nov. 16 — Suspilne confirms water-utility worker Oleksandr Soroka was killed in a drone attack.
- Zaporizhia, Nov. 16 — Interfax-Ukraine confirms the driver of a car hit by an FPV drone in Kosmichny district died, citing the regional administration.
- Ploske, Nov. 17 — Kharkiv Regional Military Administration confirms an 81-year-old woman was killed.
- Donetsk region, Nov. 17 — the original National Police page and Censor.NET report both confirm two deaths in Sloviansk, one in Yasnohirka and one in Shabelkivka.
- Donetsk region, Nov. 2 — the National Police report lists distinct deaths in Kramatorsk, Druzhkivka and Bilenke. The same article is correctly reused for separate incident records.
- Dnipropetrovsk region, Oct. 31 — the Ukrinform URL resolves to the exact article, but the web reader returns only a minimal page shell.
- Kramatorsk Nov. 12 — Ukrinform's indexed article confirms four deaths and six injured in the city's attacks that day; the direct reader did not open.
- Shabelkivka and Yasnohirka, Nov. 16 — the Censor.NET article is reader-limited but its indexed text confirms one death in each location and two in Sloviansk.

Reader limitations on exact Telegram, Censor.NET and some Ukrinform URLs are not classified as dead links when the exact page or independent indexed content is available.

## Duplicate URL audit

A fresh scan of all incident records found one remaining within-incident duplicate URL: the two Sloviansk source records described above. After replacing the incorrect official URL with the original NPU page, no incident contains duplicate source URLs. URLs repeated across different incident records remain valid where one regional report explicitly documents multiple separate incidents.

## Inventory and integrity

- 227 incident records.
- 578 source records.
- 548 final documented incident deaths.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 48, not a list of 48 identified omissions.
- 294 revision entries: 246 dated and 48 null.
- Facility inventory: 157 grouped entries.
- No casualty count, incident membership, public minimum or historical-inclusion decision changed.

The source URL correction did not change source-record count. The CSV was regenerated deterministically from `incidents.json`.

## Resume point

Continue the individual-record reachability and specificity audit, prioritizing the remaining one-source incidents and revision-bearing records. Keep direct retrieval, indexed confirmation and reader-limited status distinct. The two historical-inclusion questions (Kyiv, Oct. 8, and Horodnia, Nov. 25) remain separate from source reachability. Do not infer additional fatalities or alter public-subtotal membership to resolve a link problem.

Related records: [Stage 188](STAGE-188-CHECKPOINT.md), [Stage 189](STAGE-189-CHECKPOINT.md), [Stage 171 gap bridge](STAGE-171-GAP-BRIDGE.md), [incident ledger](incidents.json), [reconciliation](RECONCILIATION-2026-12-04.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html#2026-11-18-donetsk-four-killed).
