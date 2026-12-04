# Stage 258 checkpoint — Kramatorsk bus-strike police-response timestamp

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 257](STAGE-257-CHECKPOINT.md)

## Finding

The Oct. 8 Kramatorsk bus-strike incident record included Suspilne Donbas's report quoting the Kramatorsk District Police response that established 30 deaths and 20 injuries. The source record had a null publication date/time, although the Suspilne archive preserves the article's publication time.

## Correction made

- Added `published_at: 2026-10-27T20:39:00+03:00` to source `KRAMATORSK-BUS-POLICE-RESPONSE-SUSPILNE-2026-10-26`.
- Clarified that Suspilne published the article at 20:39 Kyiv time on Oct. 27 and that the quoted police response is dated Oct. 26.
- Preserved the 30-death bus toll, supported by the later City Council itemization and the police response.
- Preserved the superseded 33-death SES report as a conflicting interim figure. The three-person difference is not reassigned to Bilenke or counted as an additional fatality.
- Updated the README, reconciliation, historical-inclusion queue and change log.

## Result

This is a source-metadata correction only. The Kramatorsk bus-strike toll remains 30. No incident count, source count, revision count, public minimum, daily total or historical-inclusion decision changed. The CSV does not include `published_at`, so its exported fields are unchanged.

## Inventory after Stage 258

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 dated and 59 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the individual-record source audit, prioritizing exact publication times for primary and independent sources attached to casualty revisions. Do not reopen the Kramatorsk 30-versus-33 toll decision without new person-level or official itemization evidence.
