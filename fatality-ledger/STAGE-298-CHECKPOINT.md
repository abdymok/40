# Stage 298 checkpoint — three Dymer reporting publication dates

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 297](STAGE-297-CHECKPOINT.md)

## Finding and corrections

Three source records supporting the Nov. 22 Dymer incident had null publication metadata:

- `DYMER-HROMADSKE-2026-11-23-24`: Hromadske's original article is dated **23 November 2026 at 10:13**. It was updated on Nov. 24 to report the 79-year-old woman's death in hospital.
- `DYMER-UP-2026-11-24`: Ukrainska Pravda's article is dated **24 November 2026 at 08:23** and identifies the hospital death as the twelfth victim.
- `DYMER-INTERFAX-2026-11-24`: Interfax-Ukraine's article is dated **24 November 2026 at 09:11** and reports the same hospital death.

Set the first source's `published_at` to Nov. 23 and the other two to Nov. 24. The displayed times are retained in the notes. No timezone is specified on the pages, so date-only precision is used. The Hromadske record distinguishes its original Nov. 23 publication from the Nov. 24 update.

## Result

The Dymer incident remains at 12 documented deaths. The 11-death rescue-operation total and the later twelfth death remain correctly distinguished. No incident, source or revision was added or removed. The public minimum remains 500, the ledger remains 228 incidents and 549 deaths, and the raw difference remains 49. No daily fatality total or facility count changed.

The incident's `last_verified_date` was already Dec. 4 and did not change. No exported CSV field changed, so the CSV was not regenerated.

The source-date audit had 83 null `published_at` values before this correction and now has 80.

## Resume point

Continue the source-date audit from the 80 remaining null publication dates. For evolving articles, distinguish the original publication date from later casualty updates and preserve each source's role in the incident's count revisions.
