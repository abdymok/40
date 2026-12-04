# Stage 189 checkpoint — individual-record source audit and Kharkiv source correction

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Continue the individual-record reachability and specificity audit, prioritizing one-source incidents and records supporting count changes. This is a targeted batch, not a claim that all 578 source records have been tested.

## Material finding: Oct. 24 Kharkiv, Novobavarsky district

The incident record `UA-KHA-KHARKIV-NOVOBAVARSKY-2026-10-24-DRONE` had one source, an RBC-Ukraine article titled "Russia strikes shopping mall in Kharkiv". Direct retrieval showed that article described the separate Osnoviansky district shopping-centre attack. It reported no casualties at the time of the update and later reported a 39-year-old man injured. It did not support the ledger's separate late-night Novobavarsky fatality.

The correct incident is independently documented by Suspilne Kharkiv's Oct. 24 report:
https://suspilne.media/kharkiv/1436185-rf-vdarila-bezpilotnikom-po-odnomu-z-rajoniv-harkova-e-zagiblij-ta-poraneni/

The article identifies the late-evening jet-powered drone strike in Novobavarsky district, reports at least one person killed and four injured, attributes the casualty update to Mayor Ihor Terekhov, and attributes the fire at a single-storey building to OVA head Oleh Syniehubov. Ukrinform's Oct. 25 report independently corroborates the same incident and casualty progression:
https://www.ukrinform.net/rubric-ato/4177887-russian-drone-attack-on-kharkiv-kills-one-person-and-injures-others.html

**Correction made:** replaced the wrong RBC source record with the directly accessible Suspilne report, updated the source ID in the revision reference, and set the incident's `last_verified_date` to Dec. 4. Updated the Oct. 25 chronology archive source line to cite Suspilne and Ukrinform. The separate RBC photo credit remains linked to its distinct fire-response article; it is not used as evidence for the Novobavarsky fatality.

The incident remains one death. No incident count, death sum, public minimum, revision count or source-record count changed.

## Other records checked in this batch

- Kherson, Oct. 6 — Dr Yuriy Zimin: the Suspilne Kherson source opened directly and confirms he died in hospital on Nov. 16 from injuries sustained in the Oct. 6 drone attack.
- Lymanivka, Oct. 22 — the Kharkiv Regional Military Administration source opened directly and confirms that a 42-year-old woman was killed in Lymanivka.
- Donetsk region, Nov. 2 — the National Police report opened directly and explicitly lists separate deaths in Kramatorsk, Druzhkivka and Bilenke. Its reuse across those separate incident records is supported by the text and is not a duplicate incident.
- Kharkiv, Oct. 24 — the RBC link was identified as a source mismatch and corrected as described above.
- Dnipropetrovsk region, Oct. 31 — the Ukrinform page resolved to the exact article URL, but the web reader returned only a minimal page shell. Treat as reader-limited, not dead.
- Kramatorsk City Council and Kyiv Mayor Telegram posts — direct reader retrieval failed. These are exact public post URLs; failure to render is not evidence that they are dead.

## Integrity and inventory

- 227 incident records.
- 578 source records.
- 548 final documented incident deaths.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 48, not a list of 48 identified omissions.
- 294 revision entries: 246 dated and 48 null.
- Two genuinely unresolved historical-inclusion questions remain: Kyiv, Oct. 8, and Horodnia, Nov. 25.
- Facility inventory remains 157 grouped entries.

The source substitution keeps the incident at one source record, so the source inventory remains 578. The incident CSV was regenerated deterministically from `incidents.json`.

## Validation and resume point

The pre-change CSV exporter parity check matched the committed CSV byte-for-byte. After the source correction, the CSV was regenerated using the same field order, sort order and quoting rules. The repository validators and PR checks must be rerun against the new head before merge.

Continue the individual-record audit, starting with the remaining one-source incidents and revision-bearing records. Record direct retrieval, independent indexing and unresolved reader access separately. Do not change incident tolls or historical subtotal membership merely to resolve source-access problems.

Related records: [Stage 168](STAGE-168-CHECKPOINT.md), [Stage 169](STAGE-169-CHECKPOINT.md), [Stage 188](STAGE-188-CHECKPOINT.md), [Stage 170](STAGE-170-CHECKPOINT.md), [Stage 171 gap bridge](STAGE-171-GAP-BRIDGE.md), [incident ledger](incidents.json), [reconciliation](RECONCILIATION-2026-12-04.md) and [October chronology archive](../articles/critical-infrastructure-archive-2026-10.html#2026-10-25-kharkiv-strikes).
