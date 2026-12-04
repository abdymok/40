# Stage 181 checkpoint — Sarny repeat-site evidence refined

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Nov. 20 and Nov. 24 Sarny-area enterprise attacks

Additional local reporting narrows the Nov. 20 and Nov. 24 enterprise attacks to the Sarny area:

- Nov. 20: a private enterprise in Sarny district was hit. Several trucks were destroyed or damaged, and a 36-year-old driver was injured.
- Nov. 24: a civilian enterprise in Sarny territorial community was hit, setting one building on fire. No injuries were reported.
- An environmental inspection on Nov. 25 confirms a drone impact at an enterprise in Sarny community after the Nov. 24 attack.

The shared municipality area and enterprise type make a repeat strike plausible. The reports still give no business name or address that proves the sites are the same.

Disposition: retain separate incident dates and consequences. Do not add a second facility group without site identification.

Sources: [National Police, Nov. 21](https://rv.npu.gov.ua/news/u-sarnakh-politseiski-prodovzhuiut-dopomahaty-hromadianam-v-umovakh-skladnoi-sytuatsii-z-elektropostachanniam); [Ukrinform, Nov. 24](https://www.ukrinform.ua/rubric-regions/4188131-na-rivnensini-rosiani-atakuvali-pidpriemstvo.html); [RivneVoice, Nov. 25, environmental inspection](https://rivnevoice.com.ua/podii/2026-11-25-ekoinspektory-obstezhyly-mistse-vluchannia-bpla-na-pidpryiemstvi-na-sa/).

## Validation

The chronology and fatality-ledger validators both passed after the Puri Chveni chronology and archive-index update. The GitLab backup workflow also completed successfully. The PR remains open and unmerged.

## Current inventory

- 154 grouped facility entries.
- Puri Chveni is the only facility added in this pass.
- No incident-ledger records, casualty totals, public minimum, revision history, effective dates or CSV totals changed.

## Resume point

Continue with remaining held facility candidates. Priority unresolved matches remain the DTEK Dnipro four-facility reports, the DTEK thermal-plant reports, the Naftogaz gas-service site, the Bila Tserkva and Obolon warehouses, and the Horodnia woodworking site. Preserve the separate attack records and do not infer site identity from district-level location alone.


## Facility-count correction added in Stage 186

The facility count recorded above was taken from a stale subsection of the audit. The master facility list in `method/index.html` and the close-out section of `FACILITY-AUDIT-2026-12-04.md` showed 156 grouped entries before the Puri Chveni site was added. Puri Chveni was absent from the 76-entry baseline and the previous 97 linked additions. Its addition raises the correct current total to 157. This supersedes the 154 figure above.
