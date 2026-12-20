# Repository map and cleanup handover

Last checked: 10 December 2026.

## Operating principle

One repository, one job. Keep the current public URLs and source history stable through the chronology close on Dec. 31. This file is a map, not authorization to move, rename, delete or archive anything.

## Roles

| Repository | Intended role | Current rule |
|---|---|---|
| [`40`](https://github.com/abdymok/40) | Live chronology, evidence media, source scripts and working fatality records. | Do not rename or move before Dec. 31. Public Pages URLs are established and cited. |
| [`the-ladder`](https://github.com/abdymok/the-ladder) | Ladder illustration and its design variants. | README and data-source handover now added. Main has `the-ladder-v1.0.4.html` (245 incidents / 573 accepted contributions through Dec. 9); the v1.0.3 crimson `index.html` remains on the preview branch. Main has no root `index.html`, and the Pages publishing source is not verified. See the [Ladder data reconciliation](https://github.com/abdymok/the-ladder/blob/main/DATA-SOURCE-RECONCILIATION-2026-12-10.md). Do not merge/delete variants yet. |
| [`ukraine-war-roll`](https://github.com/abdymok/ukraine-war-roll) | Canonical Roll illustration repository. | Main contains `index.html` and a README. It fetches the pinned v1.0.3 JSON release and publishes via Pages from main at https://abdymok.github.io/ukraine-war-roll/. The older `the-roll.html` copy on the `the-ladder` preview branch is a duplicate prototype, not the publication target. |
| [`mural`](https://github.com/abdymok/mural) | The Wall — living visual archive. | Canonical Wall home. Main has `index.html`, 67 image assets and 67 embedded Substack post links selected from the 1,702-post archive. README added. Live site: https://abdymok.github.io/mural/. It does not consume the four JSON datasets. |
| [`ukraine_war_atlas`](https://github.com/abdymok/ukraine_war_atlas) | Geographic atlas and regional pin visualization. | Keep separate from chronology and fatality source records. |
| `ukraine-war-register` | Private working notes, audits and reconciliation workspace. | Do not treat as the public source of record. |
| `abdymok-master-context` | Private cross-project context repository. | Keep private; OneDrive is the canonical working copy. Do not publish a public link. |

## Views and unresolved inventory

- Ladder: `the-ladder`. Main contains `the-ladder-v1.0.4.html`, a self-contained inline snapshot of 245 incidents / 573 accepted contributions through Dec. 9. Its 245 incident IDs and contribution values now match the canonical `40/main` ledger exactly after the Dec. 10 Chernihiv addition. The Chernihiv death's historical dashboard membership remains indeterminate and is not added to the public minimum. The earlier crimson `index.html` remains on `preview-v1.0.3-2026-12-09` (241 / 567 through Dec. 7). Main has no root `index.html`; the active Pages publishing source is unverified. The v1.0.4 Chernihiv description was corrected from “girl” to “woman” based on Reuters. See the Ladder repo's README and [data-source reconciliation](https://github.com/abdymok/the-ladder/blob/main/DATA-SOURCE-RECONCILIATION-2026-12-10.md). Do not merge or delete the duplicate branch/variants yet.
- Roll: `ukraine-war-roll` is canonical. Its main `index.html` fetches the pinned v1.0.3 release JSON, and its README identifies the live Pages URL. The older `the-roll.html` in the `the-ladder` preview branch is a duplicate prototype. Preserve it until after Dec. 31; do not publish or update it independently.
- Wall: `mural` is canonical. Its main `index.html` uses 67 image assets and 67 embedded Substack links. Live URL: https://abdymok.github.io/mural/. README added. It is a separate archive/navigation view, not a consumer of the four JSON datasets.
- Atlas: repository name is `ukraine_war_atlas` (not `ukraine_war_atlast`). Its data is currently embedded in its own files; it is not yet confirmed as a consumer of the four JSON streams.

## Immediate rules

1. Use [`DATASETS.md`](DATASETS.md) as the data-path and version map.
2. Do not rename `40`, move datasets or evidence, or consolidate repositories before Dec. 31.
3. Do not delete duplicate views. First identify canonical version, pinned data source, responsive behavior and live URL; preserve alternatives in an archive only after that review.
4. Every repository README should state: what it is, what it is not, its data source (tag/commit and date), and its live URL.
5. Views should read pinned data and display the source tag/commit and date. Never silently fetch mutable `main`.
6. Keep working branches and checkpoints. Do not force-push.
7. After Dec. 31, consider a dedicated `ukraine-war-data` repository and a separate evidence-media migration only with a complete old-path redirect plan.

## Next cleanup pass

- Verify the three infrastructure JSON files against their builders, validators and the chronology archive loader. Resolve the December `main` vs. commit `a8e4cb4` discrepancy.
- Inspect `ukraine-war-register`, `ukraine-war-roll`, `ukraine_war_atlas` and `abdymok-master-context` before finalizing the repository inventory.
- Locate the Wall and decide the single Roll home.
- Add the four-line README convention to each repository without overwriting useful existing documentation.
- After dataset reconciliation, pin each illustration to the correct immutable source.

## Explicitly deferred until after Dec. 31

Repository consolidation, renaming, media migration, archival of old repositories, and deletion of duplicate views.
