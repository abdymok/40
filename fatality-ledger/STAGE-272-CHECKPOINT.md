# Stage 272 checkpoint — Kyiv Oct. 19 Klitschko source timestamp

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 271](STAGE-271-CHECKPOINT.md)

## Finding

The direct source record `KYIV-19-KLYCHKO-2026-10-19` for the Oct. 19 Kyiv ballistic attack had a null `published_at` value. Its source note already identified the post as appearing at 21:15, but the timestamp had not been entered in the structured record.

The public Telegram channel preview independently displays Klitschko's post reporting one person killed at **21:15 on Oct. 19, 2026**. The direct post is [Klitschko, Oct. 19, 21:15](https://t.me/vitaliy_klitschko/7894).

## Correction made

- Set `published_at: 2026-10-19T21:15:00+03:00`.
- Updated the source note to identify the channel-preview timestamp and its date.
- Advanced the incident's `last_verified_date` to Dec. 4, 2026.
- Updated the README, reconciliation, historical-inclusion queue and public change log.
- Regenerated `incident-ledger.csv` because `last_verified_date` is an exported field.

## Result

One source publication timestamp is now recorded at minute precision, with the Kyiv UTC+3 offset. The incident remains one death. Its Oct. 21 public-subtotal inclusion date is unchanged.

No incident, source or revision was added or removed. The public minimum remains 500, the incident ledger remains 228 records and 549 deaths, and the 49-death raw arithmetic difference is unchanged. The CSV does not export `published_at`. It was regenerated because `last_verified_date` is exported; the verification-date column now reflects the Dec. 4 review. Daily totals and facility inventory are unchanged.

A repository-wide inventory found 115 source records with null `published_at` values before this correction. This stage resolves one, leaving 114 for evidence-led review. Null publication metadata is not itself an error: do not invent dates or times, and do not infer them from crawl metadata.

## Resume point

Continue the source-date audit from the remaining undated source records. Prioritize direct official posts and article pages whose visible publication metadata can be independently checked. Record date-only precision when only the day is established. Do not revisit the completed Stage 272 source unless contradictory evidence appears.
