# Stage 175 checkpoint — complete Telegram URL pass and correct Dec. 4 Klymenko citation

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Telegram URL pass completed

Reviewed all 144 distinct Telegram post URLs represented by the 150 Telegram source records in `incidents.json`. The audit used direct post opens and exact-URL searches, with additional archive-page inspection for the Dec. 4 Kyiv citations.

Telegram's reader frequently returns only a public post shell or an access error. Such errors were not treated as dead links. Across the 144 distinct URLs, one citation was established to point to the wrong post and was corrected below. No other Telegram URL was established as dead in this pass.

## Dec. 4 Kyiv source correction

The three KMVA links for the Dec. 4 attack were checked against the public channel archive:

- `https://t.me/VA_Kyiv/13779` opens the KMVA post at 03:12 describing damage across more than 20 locations in seven districts.
- `https://t.me/VA_Kyiv/13780` is the 03:15 forwarded update reporting at least three deaths, including a 14-year-old girl.
- `https://t.me/VA_Kyiv/13781` is the 03:25 KMVA update raising the citywide toll to four and explicitly forwarding the Interior Minister's statement.

The third KMVA post links to the original ministerial statement. Its correct source is `https://t.me/KlymenkoUA_Official/1770`, published at 03:22 on Dec. 4. The linked account is the verified Ihor Klymenko channel, and the post text reports four deaths in Kyiv. The former ledger URL, `https://t.me/Klymenko_MVS/1769`, currently resolves to an unrelated channel/post and is not the Dec. 4 statement. It was a genuine source-link error, not merely a reader-access failure.

## Data correction

Updated the single Klymenko source record in `incidents.json`:

- Source ID: `KYIV-DEC4-KLYMENKO-DEATHS-0325` → `KYIV-DEC4-KLYMENKO-DEATHS-0322`.
- Publication time: `2026-12-04T03:25:00+02:00` → `2026-12-04T03:22:00+02:00`.
- URL: `https://t.me/Klymenko_MVS/1769` → `https://t.me/KlymenkoUA_Official/1770`.
- Updated the corresponding revision-history `source_ids` reference.
- Updated the matching source ID and URL in `incident-ledger.csv`.

The revision's 03:25 recorded time remains unchanged because that is when KMVA published the four-death update that incorporated the minister's 03:22 statement.

## Effect on totals

- No incident, source or revision record was added or removed.
- Source-record count remains 578.
- Incident count remains 227.
- Documented incident deaths remain 548.
- Public provisional minimum remains 500.
- Revision-history count remains 294.
- No death count, effective date, daily total or public-to-ledger bridge changed.

## Remaining work

The Telegram URL pass is complete. Continue with the source-specificity audit for revision-history citations, then return to the three exact manual-retrieval cases from Stage 169 and the facility-overlap candidates. The Oct. 8 Kyiv and Nov. 25 Horodnia historical-inclusion questions remain open; this source correction does not affect either.
