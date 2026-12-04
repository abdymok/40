# Stage 167 checkpoint — Telegram source URL normalization

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Work completed

Audited all 580 source records in `incidents.json` for Telegram public-preview URLs using the `t.me/s/<channel>/<post>` form.

Six source records across five distinct Telegram post URLs used preview paths. Their URLs were normalized to the canonical direct-post form `https://t.me/<channel>/<post>`:

| Source ID | Incident | Canonical URL |
|---|---|---|
| ZAP-CAR-21-NPU-2026-10-22 | Komyshuvakha / Shchaslyve, Oct. 21 | https://t.me/police_zp_news/27348 |
| ZAP-KUSHUHUM-21-NPU-2026-10-22 | Kushuhum, Oct. 21 | https://t.me/police_zp_news/27348 |
| ZAP-ZAPORIZHIA-22-SUSPILNE-INITIAL-2-2026-10-22 | Zaporizhia, Oct. 22 | https://t.me/suspilnezaporizhzhya/63838 |
| ZAP-ZAPORIZHIA-22-SUSPILNE-FINAL-3-2026-10-22 | Zaporizhia, Oct. 22 | https://t.me/suspilnezaporizhzhya/63846 |
| KYIV-BALLISTIC-KMVA-2026-10-29 | Kyiv, Oct. 29 | https://t.me/VA_Kyiv/20353 |
| DYMER-TKACHENKO-2026-11-22-3129 | Dymer, Nov. 22 | https://t.me/tkachenkotymur/3129 |

The Kyiv City Military Administration direct post opened successfully. Search indexing independently surfaced the Kyiv post and the Dymer post with matching source content. Telegram restricted or blocked direct retrieval of the Zaporizhia police and Suspilne posts in the web reader, so those channel families remain mechanically normalized but not independently browser-verified in this pass. The source IDs, publishers, incident assignments and source descriptions were not changed. The derived `incident-ledger.csv` was regenerated from the JSON master because it carries the source URLs; five CSV rows changed only in their URL fields.

## Effect on the ledger

- Source records: 580 after URL normalization, then 578 after two redundant records were removed.
- Unique source IDs: 578 after deduplication.
- Incident records: 227.
- Documented incident deaths: 548.
- Public provisional minimum: 500.
- Two duplicate source records were removed after checking revision references: `SLOVIANSK-UKRINFORM-2026-11-26` duplicated the same Ukrinform report already retained as `SLOVIANSK-LIAKH-2026-11-26`; `ZAP-NOVOOLEKSANDRIVKA-2026-12-03-SEMikin-69567` duplicated the same Semikin post already retained as `ZAP-NOVOOLEKSANDRIVKA-2026-12-03-SEMikin-001`. The redundant Sloviansk ID was removed from its revision's source list. The other duplicate ID had no revision references. The derived CSV was regenerated. A full repeated-URL scan now finds 36 repeated URL groups, all shared across distinct incident records, and no remaining duplicate URL within a single incident. The 59-row daily CSV was independently recomputed from the JSON master and matches all 59 incident dates and the 548-death sum. No incident toll, inclusion date, or reconciliation decision changed.
- The 48 null revision dates comprise 33 established historical exclusions, 13 interim, superseded or corrective revisions, and the two open historical-inclusion questions: the Oct. 8 Kyiv death and Nov. 25 Horodnia sawmill death. The null-date count is not a count of unresolved cases.

## Next work

1. Continue the source-link audit with reachability and source specificity checks beyond Telegram preview paths.
2. Resume the 48-death public-minimum/incident-ledger difference without treating it as an adjustment target.
3. Continue the facility overlap review, keeping unidentified or possibly repeated assets pending.

## Working rule

A canonical URL is not proof that a source supports a particular death. Preserve source-to-incident assignments and make no factual or arithmetic change without evidence.
