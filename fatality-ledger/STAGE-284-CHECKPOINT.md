# Stage 284 checkpoint — Evidence Hub version-date convention correction

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 283](STAGE-283-CHECKPOINT.md)

## Finding

Review of the Ukraine Evidence Hub case-file pages showed that the page-generation date is not the same as the dossier's publication/version date. The Sloviansk case file identifies itself as version 1 dated **31 October 2026**, while the page-generation footer says **2 November 2026**. Other case files use their explicit version dates as the dated source record.

## Correction made

- Corrected `SLOVIANSK-30-EVIDENCEHUB-2026-10-31` from `published_at: 2026-11-02` to `published_at: 2026-10-31`.
- Revised the source note to distinguish the dossier's version date from the later page-generation date.
- No incident verification date changed. The incident remains last verified Dec. 4.
- The CSV does not export `published_at`, and no exported field changed, so no CSV regeneration was needed.
- Updated the README, reconciliation, historical-inclusion queue and public change log.

## Result

No incident, source, revision, death count, public minimum, daily total or facility count changed. The source-date audit remains at 100 null publication dates. This is a metadata precision correction only.

## Resume point

For Ukraine Evidence Hub case files, use the explicit dossier version date as `published_at`. Do not substitute a later page-generation footer date. Keep the page-generation date in the source note when it helps explain the evidence.
