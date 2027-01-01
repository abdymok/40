# Repository map and final publication handover

**Verified:** 1 January 2027

This map records repository roles and source boundaries at closeout. It is not authorization to move, rename, delete or archive anything. Preserve existing public URLs and historical releases.

## Current repository roles

| Repository | Role | Current reference |
|---|---|---|
| [`abdymok.github.io`](https://github.com/abdymok/abdymok.github.io) | Public landing page, Collection, bibliography, audio archive and navigation | Root Pages site; `sitemap.xml` lists current destinations. |
| [`40`](https://github.com/abdymok/40) | Public chronology, evidence pages, canonical fatality incident ledger and dated CSV snapshots | Event window closed 31 December; Jan. 1–13 bounded reconciliation; Jan. 14 publication freeze. |
| `ukraine-war-register` | Private observation and source-inventory working register | 31 December input: v1.11, 1,537 observations (1,448 approved, 89 review), 801 inventory entries. Not a public endpoint. |
| [`the-ladder`](https://github.com/abdymok/the-ladder) | Fatality and infrastructure register presentation with generated publication data | Current release `2026-12-31-r1`, source snapshot 30 December; A remains NOT_COMPUTED. |
| [`the_black_square`](https://github.com/abdymok/the_black_square) | Visual artwork derived from the same source records | 2,291 selectable marks; historical visual selection, not an A certification. |
| [`interrupted`](https://github.com/abdymok/interrupted) | Kyiv, Interrupted: daily visual record of Kyiv City air-alert intervals | 487 completed intervals through the 16:09 all-clear on 30 December; source limitations are stated on the page. |
| [`archive_project`](https://github.com/abdymok/archive_project) | Separate annual archive of published Substack posts | Independent editorial archive; its open draft was closed without merging as part of this website closeout. |
| `ukraine-war-roll` | Canonical Roll illustration | Separate visual project, not a chronology or fatality data source. |
| `mural` | The Wall — visual archive | Separate archive/navigation view. |
| `ukraine_war_atlas` | Geographic atlas | Separate geographic data and publication workflow. |
| `abdymok-master-context` | Private cross-project context repository | Keep private; do not publish a public link. |

## Final Ladder publication pins

The 31 December release manifest records:

- Release `2026-12-31-r1`; publication date 31 December; source snapshot date 30 December.
- Fatality ledger: `40/main` commit `eb442a6b2a65cb093cdb0a3cb558cc0cc32d9d80`.
- Private observation register: branch `inventory-refresh-2026-12-31`, commit `cb1e1a21c85b2fe12fa8793587bb7dbe4b71085b`.
- Source inventory: v1.11, 801 entries.
- Fatality measures: D=760; P≥703 through 30 December; A=NOT_COMPUTED.
- Private observations: 1,537 rows (1,448 approved, 89 review).
- Separate public chronology-derived damage CSV: 998 rows (943 approved, 55 held). It is a checklist, not a unique-site inventory or a row-for-row mirror of the private register.

Use the [Ladder current pointer](https://github.com/abdymok/the-ladder/blob/main/data/exports/ladder/current.json) and [manifest](https://github.com/abdymok/the-ladder/blob/main/data/exports/ladder/manifest.json) for exact hashes and release metadata.

## Preservation and post-close rules

1. Keep canonical records, derived exports, visualisations and dated public snapshots distinct.
2. Preserve established public URLs, archive pages, identifiers, source links and historical releases. Do not force-push or silently rewrite history.
3. The event window is closed. Jan. 1–13 is bounded reconciliation for evidence-backed corrections about in-scope events, not renewed daily reporting.
4. The first post-close publication snapshot is scheduled for 14 January 2027. After that freeze, use the dated correction policy in [`SOP.md`](SOP.md).
5. Unresolved attribution, status, overlap and observation-review questions remain visible as limitations. Do not manufacture completeness.

## Backup status

GitHub Pages deployments and publication checks passed for the current releases. On 1 January 2027, the GitLab backup workflow was amended to include both `main` and the `kyiv-city-alert-snapshots` branch, with fast-forward checks and an atomic, non-forced branch push. The subsequent backup workflow run completed successfully: GitLab's `main` advanced from `1467cde1` to `a4866949`, and `kyiv-city-alert-snapshots` was created on the mirror. Tags were pushed without force-updating existing refs. The successful GitHub Actions run is the verification record: https://github.com/abdymok/40/actions/runs/53105141875.
