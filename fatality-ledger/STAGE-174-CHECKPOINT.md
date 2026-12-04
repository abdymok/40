# Stage 174 checkpoint — Telegram source-level audit through URL 125

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Continued the Telegram source audit from Stage 173. This checkpoint covers distinct URLs 101–125 in dataset order, bringing the cumulative review to 125 of 144 distinct canonical post URLs.

## Additional work: URLs 101–125

- All 25 direct post URLs were tested in the web reader.
- Three returned Telegram's public post-shell metadata. The shell confirms the channel/post route but does not expose post text.
- Exact-URL searches surfaced independent reproductions or references for several posts, including:
  - `NataliaZabolotna_VinODA/28450`, reproduced by Interfax-Ukraine and Ukr.net.
  - `odesaMVA/3799` and `odesaMVA/3801`, reproduced by Interfax-Ukraine.
  - `zoda_gov_ua/69403`, reproduced by Interfax-Ukraine.
  - `ivan_fedorov_zp/49302`, reproduced by local reporting.
  - `vitaliy_klitschko/8322`, reproduced by Interfax-Ukraine.
  - `dnipropetrovskaODA/33677`, cited by Interfax-Ukraine.
  - `ihor_terekhov/5144`, referenced in GeoConfirmed reporting about the Kharkiv bus-station strike.
  - `tkachenkotymur/3140` and `tkachenkotymur/3142` were independently confirmed in the preceding Stage 173 pass and remain part of the cumulative review.

Direct reader errors are not classified as dead links. The exact-URL search results provide independent evidence that some of these channel posts were cited or reproduced, but do not establish the status or content of every post.

## Cumulative status

- 125 of 144 distinct Telegram post URLs reviewed directly and through exact-URL search.
- 19 distinct Telegram URLs remain.
- No confirmed dead Telegram link identified in the 125 reviewed URLs.
- Reader failures remain unclassified unless separate evidence establishes deletion or invalidity.
- The three Stage 169 manual-retrieval cases remain open.

## Disposition

No source records, URLs, incident tolls, revision histories, effective dates, public minimum or CSV exports changed.

## Resume point

Continue with distinct Telegram URLs 126–144 in dataset order. Then review source specificity for revision-history citations and return to the three Stage 169 manual-retrieval cases.
