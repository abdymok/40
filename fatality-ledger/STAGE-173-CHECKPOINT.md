# Stage 173 checkpoint — Telegram source-level audit through URL 100

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Continued the Stage 172 audit of the 150 Telegram source records representing 144 distinct post URLs. This checkpoint extends the direct-open and exact-URL-search review through the first 100 distinct URLs in dataset order. Stage 172 preserves the first-50 checkpoint.

## Additional work: URLs 51–100

- URLs 51–75: direct-open tested and exact-URL searches run.
- URLs 76–100: direct-open tested and exact-URL searches run.
- Five of these 50 URLs returned Telegram's public post-shell metadata in the reader. The shell confirms the channel/post route but does not expose the post text.
- Most other direct-open attempts returned reader errors. These are not classified as dead links.
- Exact-URL searches independently surfaced multiple references or reproductions, including:
  - `odesaMVA/3626`, reproduced by Interfax-Ukraine.
  - `zoda_gov_ua/69096`, reproduced by Interfax-Ukraine and Ukr.net.
  - `olexandrprokudin/16451`, independently referenced by GeoConfirmed reporting and its associated source trail.
  - `vitaliy_klitschko/8105`, cited in reporting on the Kyiv residential-building strike.
  - `zoda_gov_ua/69100`, reproduced by Malva.
  - `zoda_gov_ua/69071`, reproduced by Malva and cited by local reporting.
  - `tkachenkotymur/3140` and `tkachenkotymur/3142`, reproduced by Interfax-Ukraine and other reporting on the Dymer rescue operation.
  - `zoda_gov_ua/69275`, reproduced by Interfax-Ukraine.
  - `vitaliy_klitschko/8194`, cited in Interfax-Ukraine reporting on damage to Kyiv infrastructure.
  - `dsns_telegram/81212`, cited in the Dymer evidence-pack appendix and GeoConfirmed reporting.
  - `tkachenkotymur/3129`, independently surfaced in the Dymer reporting trail.

These checks support the discoverability of multiple source posts. They do not substitute for reading every original post or checking every note's claim-to-source specificity.

## Cumulative status

- 100 of 144 distinct Telegram post URLs reviewed directly and through exact-URL search.
- 44 distinct Telegram URLs remain in the queue.
- The first 100 URLs produced no confirmed dead-link finding.
- Direct reader failures remain unclassified unless separate evidence establishes deletion or invalidity.
- The three Stage 169 manual-retrieval cases remain open.

## Disposition

No source records, URLs, incident tolls, revision histories, effective dates, public minimum or CSV exports changed.

## Resume point

Continue with distinct Telegram URLs 101–125 in dataset order. Keep direct-post accessibility separate from independent corroboration. After all 144 URLs are reviewed, inspect source specificity for revision-history citations and return to the three Stage 169 manual-retrieval cases.
