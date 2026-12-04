# Stage 172 checkpoint — Telegram source-level audit, first 50 URLs

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Started a source-by-source audit of the 150 Telegram source records in `incidents.json`, representing 144 distinct canonical post URLs. This checkpoint covers the first 50 distinct URLs in dataset order. It is a partial audit, not a claim that all Telegram citations have been checked.

## Method and results

Each direct post URL was tested in the web reader. Where the reader could not retrieve a post, exact-URL searches were used to look for independent reproductions, publisher citations or indexed channel references.

- 50 distinct Telegram post URLs reviewed.
- Eight direct URLs returned Telegram's public post-shell metadata in the reader. The shell confirms the channel/post route but does not expose the post text.
- The remaining direct retrieval failures are not classified as dead links. Telegram's reader restrictions make that conclusion unsafe.
- Independent search results surfaced exact source references or reproductions for multiple posts, including:
  - `vitaliy_klitschko/7894` and `vitaliy_klitschko/7874`, reproduced by Interfax-Ukraine.
  - `dsns_telegram/76916`, reproduced by Interfax-Ukraine and My Kyiv.
  - `dsns_telegram/77201`, reproduced by Malva.
  - `volynskaODA/11356`, cited by Interfax-Ukraine.
  - `dnipropetrovskaODA/32827`, cited by Interfax-Ukraine.
  - `zoda_gov_ua/68783`, cited by Interfax-Ukraine.
  - `zoda_gov_ua/68774`, reproduced or cited by We Ukraine, RBC-Ukraine and Golos.
  - `zoda_gov_ua/68789` and `zoda_gov_ua/68891`, surfaced in later reporting on the Komyshuvakha rescue operation.
  - `V_Zelenskiy_official/21668`, independently referenced by the Institute for the Study of War.
  - `VA_Kyiv/20353`, reproduced by Interfax-Ukraine.
- Exact-URL searches also surfaced relevant source references for the Oct. 22 Zaporizhia toll update at `zoda_gov_ua/68556).

These results establish that a number of citations are independently discoverable even when the direct Telegram page is not readable here. They do not prove that every post remains publicly available or that every detail in the ledger note is supported by that one post. The underlying source-to-incident support still needs review where the post text is not independently reproduced.

## Disposition

- No source records were added, removed or edited.
- No URLs were changed.
- No incident tolls, revision histories, effective dates, public minimum or CSV exports changed.
- No URL was declared dead based solely on a reader error.
- The three exact manual-retrieval cases from Stage 169 remain open.

## Resume point

Continue with distinct Telegram URLs 51–75 in dataset order, using the same direct-open plus exact-URL-search method. After the 144-URL pass, review source specificity for revision-history citations and then return to the three Stage 169 manual-retrieval cases. Do not repeat the 50 URLs covered here unless a later discrepancy gives a reason.
