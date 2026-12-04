# Stage 176 checkpoint — revision-history source specificity audit

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Audited every revision-history entry in `incidents.json` against the source records embedded in the same incident. This is a metadata-level check of source references and their declared `supports` fields, not a claim that all 578 source pages have been re-read in full.

## Results

- 294 revision-history entries reviewed.
- All 294 have at least one `source_id`.
- All 294 source references resolve to a source record within the same incident.
- No dangling revision-to-source references.
- Every revision has at least one cited source tagged for `death_count`, `count_revision` or `victim_status`.
- 287 revisions cite only sources with one of those count-relevant support tags.
- Seven revisions mix a count-relevant source with one or more context sources tagged only for incident identity/date or corroboration.

The seven mixed-source revisions were reviewed individually. Each retains at least one source that supports the death count, toll revision or victim-status change. The additional context sources are relevant to incident identity, date, initial attribution or location history and are not being treated as standalone proof of the fatality count. No source IDs need to be removed.

## Dec. 4 source correction carried forward

The Stage 175 correction is present in the revision reference: the Dec. 4 Kyiv citywide residual revision now points to `KYIV-DEC4-KLYMENKO-DEATHS-0322`, whose original source is `https://t.me/KlymenkoUA_Official/1770`.

## Disposition

No source records, revision records, incident tolls, public minimum, effective dates or CSV totals changed in this audit. The Stage 175 Klymenko correction remains the only data change from the Telegram URL pass.

## Resume point

Next, return to the three exact manual-retrieval cases from Stage 169:

1. Ukrinform Kramatorsk Oct. 5 ambulance/high-rise article.
2. Zaporizhia Regional Prosecutor's Office record ID 435198.
3. Vadym Liakh's Facebook post.

After those, continue the facility-overlap audit, particularly the Horodnia woodworking-enterprise/sawmill question and DTEK facility identities. The two historical-inclusion questions remain unresolved unless new dated subtotal evidence appears.
