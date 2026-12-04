# Stage 168 checkpoint — source reachability audit, first 30 records

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

A first representative reachability pass covered 30 unique non-Telegram source URLs across 30 publisher domains, selected in source-ledger order. The sample spans incident dates Oct. 5–Nov. 25. This is a sample, not a claim that all 578 sources have been tested.

## Results

- 24 of 30 URLs opened directly in the web reader.
- Five additional pages could not be opened directly, but exact article content was returned by search indexing:
  - Kramatorsk City Council's Oct. 8 memorial post, detailing the 30 bus-strike deaths, three Bilenke deaths and two evening car-strike deaths.
  - Cherkasy Regional Administration's Oct. 26 report on the death of an 86-year-old Uman resident.
  - Orihiv.com.ua's Oct. 31 report on the 53-year-old man killed in Orikhiv.
  - Associated Press's report on the Nov. 2 Komyshuvakha strike.
  - Ukrainian News Agency's Nov. 9 Donetsk-region report.
- One Ukrinform Kramatorsk article URL was not directly retrievable. Its exact headline appears in Ukrinform's archive listing and as a named source in a separate incident index, but the exact article URL has not yet been independently opened. Keep it in the manual-review queue; do not call it broken solely because the reader blocks it.
- No definite dead link was established in this 30-source batch.

## Source-to-incident spot checks

The repeated Kramatorsk City Council and Suspilne links were inspected in context. Both source texts explicitly cover the separate bus strike, Bilenke strike and evening FPV car strike, so their reuse across those three incident records is appropriate. No source reassignment or casualty change was needed.

## Effect on the ledger

No file or ledger values changed in this reachability pass. Current figures remain:

- 227 incident records.
- 578 source records.
- 548 documented incident deaths.
- 500 public provisional minimum.
- 294 revision entries: 246 dated and 48 null.
- 48 null dates still comprise 33 established historical exclusions, 13 interim/superseded or corrective revisions, and two genuinely unresolved historical-inclusion questions.

## Next work

1. Continue the reachability audit in batches, prioritizing links not yet checked and sources that support revision history.
2. Resolve the one Ukrinform exact-URL retrieval question.
3. Continue source-specificity and cross-incident reuse checks without treating a shared URL as a duplicate when the source text explicitly covers multiple incidents.
4. Return to the two historical-inclusion questions only if new primary evidence becomes available.

## Working rule

A reader access error is not proof of a dead link. Distinguish direct retrieval, independent indexing, and unresolved access. Do not replace a source unless a better source is verified and supports the same claim.
