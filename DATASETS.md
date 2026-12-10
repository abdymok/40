# Dataset map

Last checked: 10 December 2026. This is an operational map, not a claim that every source has been reconciled or is ready for publication.

## The four working JSON streams

| Stream | Canonical file or asset | Current state | Consumer / role |
|---|---|---|---|
| October infrastructure chronology index | [articles/critical-infrastructure-archive-index-2026-10.json](articles/critical-infrastructure-archive-index-2026-10.json) | Present on `main`; 31 date keys and 222 pointers. Every pointer resolves to an article in the October archive. | Lazy-loaded archive pointers for October entries. |
| November infrastructure chronology index | [articles/critical-infrastructure-archive-index-2026-11.json](articles/critical-infrastructure-archive-index-2026-11.json) | Present on `main`; 30 date keys and 310 pointers. Every pointer resolves to an article in the November archive. | Lazy-loaded archive pointers for November entries. |
| December infrastructure chronology index | [articles/critical-infrastructure-archive-index-2026-12.json](articles/critical-infrastructure-archive-index-2026-12.json) | Present on `main`; 2 date keys (Dec. 1–2) and 30 pointers. This is correct for the current page split: Dec. 3–9 remain full entries on the main chronology page; Dec. 1–2 are in the December archive. | Lazy-loaded archive pointers for December entries already moved off the main chronology page. |
| Civilian fatalities review snapshot | [v1.0.3 review release](https://github.com/abdymok/40/releases/tag/v1.0.3-review-2026-12-09) — tracked source `fatality-reconciliation/derived-public-inclusion-v1.0.3-2026-12-09.json` on tag commit `37bde8b`. | Immutable Dec. 9 review snapshot. 241 pinned incidents, 567 documented deaths, 751 sources and 318 revisions. Its pinned source ledger is commit `6885583` / blob `715e1f35`. Do not overwrite or silently relabel. | Historical-inclusion / illustration input. Not the current Dec. 9 working ledger or public-minimum figure. |

## Fatality source files inside `40`

- Working incident master: [`fatality-ledger/incidents.json`](fatality-ledger/incidents.json).
- Schema: [`fatality-ledger/incident.schema.json`](fatality-ledger/incident.schema.json).
- The incident CSV and reconciliation/checkpoint files are derived or explanatory records. They are not substitutes for the JSON master.
- The v1.0.3 release asset is a dated derived public-inclusion snapshot. It is not the same thing as `fatality-ledger/incidents.json`. Its embedded operational source is pinned to the Dec. 8 snapshot (241 records / 567 deaths). The current `main` incident ledger is later: 244 records / 572 deaths, 757 sources and 321 revisions through Dec. 9. The Method page records a provisional public minimum of 523 through Dec. 9. Keep these measures and dates separate.

The existing `fatality-ledger/README.md` contains historical stage/count summaries. Check its date and stage references before relying on any headline totals.

## Important distinction: infrastructure indexes are archive pointers

The three infrastructure JSON files are not comprehensive daily event datasets or normalized inventories of damaged infrastructure sites. They are lazy-loaded archive pointer indexes. Each item contains an entry ID, a local archive URL, display-title HTML and its date. The current Ladder v1.0.4 does not consume these indexes: it embeds a separate fatality-contribution array directly in its HTML. Do not mistake the three chronology indexes for the Ladder's source dataset.

The main chronology page currently carries full entries dated Dec. 3–9 (48 entries). The December archive contains the 30 full entries dated Dec. 1–2. Its index therefore correctly has only two date keys. The page loader and validator require the JSON date keys and counts to match the archive-pointer headings on the main chronology page, and require every pointer ID and destination to resolve in the monthly archive.

### December discrepancy resolved

The nine-date / 78-pointer version at historical commit `a8e4cb4` is not a newer version to promote. That commit is 18 commits behind the current `main` and represents an earlier page split, when Dec. 1–9 were all indexed as archive pointers. Since then, Dec. 3–9 were restored as full entries on the main chronology page. Promoting the older index would create duplicate IDs and fail the current validator because its Dec. 3–9 headings no longer exist as archive-pointer headings.

No JSON change is required for December on the basis of this comparison. The two-key file on `main` is the current, structurally consistent index.

## Versioning and update rules through 31 December

1. Keep October, November and December as separate streams. Do not merge their records.
2. Maintain the three infrastructure indexes as archive pointers when entries move off the main chronology page. Do not add dates merely because the chronology has entries for those dates.
3. Treat the Dec. 9 v1.0.3 fatalities release as an immutable review snapshot. Continue work in the working ledger and publish later dated snapshots rather than rewriting v1.0.3.
4. Before a view is wired to a dataset, record its exact tag or commit and date in that view.
5. Views must consume pinned commits/tags, not an unpinned `main` URL.
6. Record the builder, validator and reconciliation status when confirmed. Do not infer that a JSON file has passed validation merely because it parses.
7. No repository moves, renames, evidence-media migrations or destructive duplicate cleanup before Dec. 31.

## Current verified blob IDs on `main` (10 Dec check)

- October index: `7f999fb0a671f5ad8c750db52b112ba20ae70215` — 31 dates / 222 pointers.
- November index: `dc35b49dd14816a3341a2638e6f565b8feab339b` — 30 dates / 310 pointers.
- December index: `129c92e266aa7aa0e26bdff343d1d8a1145c8d67` — 2 dates / 30 pointers.
- Fatality working master on `main`: `6de9d26f107bd5b7875af2a1ba3e7a7aa8f61c1d` — 244 records / 572 deaths / 757 sources / 321 revisions.
- v1.0.3 derived dataset on release tag: `5e75ecce729f692813331039ec5657da121ab2c5` — 241 pinned records / 567 deaths / 751 sources / 318 revisions.

These are file blob IDs, not release tags or validation certificates. See [the dated infrastructure reconciliation note](notes/DATASET-RECONCILIATION-2026-12-10.md) and [the fatality dataset crosswalk](notes/FATALITY-DATASET-CROSSWALK-2026-12-10.md) for structural checks, source snapshots and branch differences.
