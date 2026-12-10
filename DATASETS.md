# Dataset map

Last checked: 10 December 2026. This is an operational map, not a claim that every source has been reconciled or is ready for publication.

## The four working JSON streams

| Stream | Canonical file or asset | Current state | Consumer / role |
|---|---|---|---|
| October infrastructure chronology index | [articles/critical-infrastructure-archive-index-2026-10.json](articles/critical-infrastructure-archive-index-2026-10.json) | Present on `main`; 31 date keys. | Used by the chronology archive loader to locate October entries. |
| November infrastructure chronology index | [articles/critical-infrastructure-archive-index-2026-11.json](articles/critical-infrastructure-archive-index-2026-11.json) | Present on `main`; 30 date keys. | Used by the chronology archive loader to locate November entries. |
| December infrastructure chronology index | [articles/critical-infrastructure-archive-index-2026-12.json](articles/critical-infrastructure-archive-index-2026-12.json) | **Do not assume `main` is current.** The file on `main` currently has only 2 date keys (Dec. 1–2). Commit [a8e4cb4](https://github.com/abdymok/40/commit/a8e4cb4) has the 9-day version (Dec. 1–9), 78 entries and 9 date keys. Its blob is `368289514dd869ec71b67d1d869e8c5aec8ef8ff`. Promote/reconcile this version before treating the December index as current. | Used by the chronology archive loader to locate December entries. |
| Civilian fatalities review snapshot | [v1.0.3 review release](https://github.com/abdymok/40/releases/tag/v1.0.3-review-2026-12-09) — asset `derived-public-inclusion-v1.0.3-2026-12-09.json` | Immutable review snapshot dated Dec. 9, 2026. Do not overwrite the release asset or silently relabel it. A later maintained snapshot needs a new dated tag/release. | Public inclusion / illustration input; distinct from the working incident ledger. |

## Fatality source files inside `40`

- Working incident master: [`fatality-ledger/incidents.json`](fatality-ledger/incidents.json).
- Schema: [`fatality-ledger/incident.schema.json`](fatality-ledger/incident.schema.json).
- The incident CSV and reconciliation/checkpoint files are derived or explanatory records. They are not substitutes for the JSON master.
- The v1.0.3 release asset is a dated derived public-inclusion snapshot. It is not the same thing as `fatality-ledger/incidents.json`.

The existing `fatality-ledger/README.md` contains historical stage/count summaries. Check its date and stage references before relying on any headline totals.

## Important distinction

The three infrastructure JSON files are chronology archive indexes. Their entries contain pointers and display titles (including `id`, `href`, `title_html` and `day`). They are not, by themselves, a normalized inventory of damaged infrastructure sites. The chronology HTML and its evidence links remain the underlying record.

The December index mismatch is a known handover issue: commit `a8e4cb4` has the nine-day version, while the file fetched from `main` has only two date keys. Do not update the Ladder or other views from the shorter `main` file until this is reconciled.

## Versioning and update rules through 31 December

1. Keep October, November and December as separate streams. Do not merge their records.
2. Maintain the three infrastructure indexes through Dec. 31, preserving the same schema and key structure.
3. Treat the Dec. 9 v1.0.3 fatalities release as an immutable review snapshot. Continue work in the working ledger and publish later dated snapshots rather than rewriting v1.0.3.
4. Before a view is wired to a dataset, record its exact tag or commit and date in that view.
5. Views must consume pinned commits/tags, not an unpinned `main` URL.
6. Record the builder, validator and reconciliation status when confirmed. Do not infer that a JSON file has passed validation merely because it parses.
7. No repository moves, renames, evidence-media migrations or destructive duplicate cleanup before Dec. 31.

## Current verified blob IDs on `main` (10 Dec check)

- October index: `7f999fb0a671f5ad8c750db52b112ba20ae70215`
- November index: `dc35b49dd14816a3341a2638e6f565b8feab339b`
- December index on `main` (short, two date keys): `129c92e266aa7aa0e26bdff343d1d8a1145c8d67`
- Fatality working master: `6de9d26f107bd5b7875af2a1ba3e7a7aa8f61c1d`

These are file blob IDs, not release tags or validation certificates.
