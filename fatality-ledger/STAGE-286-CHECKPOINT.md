# Stage 286 checkpoint — four Ukraine Evidence Hub dossier dates

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 285](STAGE-285-CHECKPOINT.md)

## Finding and corrections

Four remaining source records from Ukraine Evidence Hub had null publication metadata. The original case-file pages expose explicit dossier version dates:

- `CHORNOMORSK-EVIDENCEHUB-2026-11-11`: version 2, **12 November 2026**.
- `MAZIVKA-EVIDENCEHUB-2026-11-22`: version 1, **22 November 2026**.
- `ODESA-PODILSK-EVIDENCEHUB-2026-11-24`: version 1, **24 November 2026**.
- `PODILSK-EVIDENCEHUB-2026-11-24`: version 1, **24 November 2026**.

Set each `published_at` to its explicit dossier version date. No publication times are stated. Advanced the four affected incidents' `last_verified_date` to Dec. 4, 2026. Regenerated the CSV because `last_verified_date` is an exported field.

## Result

Four source records are now dated. No incident, source or revision was added or removed. No incident toll, public minimum, daily total or facility count changed. The ledger remains 228 incidents and 549 deaths, with a public provisional minimum of 500 and a raw difference of 49.

The source-date audit had 99 null `published_at` values before this correction and now has 95. Evidence Hub dossier version dates, not later page-generation footer dates, are used consistently.

## Resume point

Continue the source-date audit from the 95 remaining null publication dates. For Evidence Hub case files, use explicit dossier version dates. For other sources, use original publisher publication dates and do not infer dates from incident dates or URL paths alone.
