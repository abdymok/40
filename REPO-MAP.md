# Repository map and cleanup handover

Last checked: 10 December 2026.

## Operating principle

One repository, one job. Keep the current public URLs and source history stable through the chronology close on Dec. 31. This file is a map, not authorization to move, rename, delete or archive anything.

## Roles

| Repository | Intended role | Current rule |
|---|---|---|
| [`40`](https://github.com/abdymok/40) | Live chronology, evidence media, source scripts and working fatality records. | Do not rename or move before Dec. 31. Public Pages URLs are established and cited. |
| [`the-ladder`](https://github.com/abdymok/the-ladder) | Ladder illustration and its design variants. | Designate one canonical version only after comparing the live variants. Do not delete/archive alternatives yet. |
| [`ukraine-war-roll`](https://github.com/abdymok/ukraine-war-roll) | Separate Roll illustration repository. | Compare with the `the-roll.html` copy in a `the-ladder` branch before choosing one home. |
| [`ukraine_war_atlas`](https://github.com/abdymok/ukraine_war_atlas) | Geographic atlas and regional pin visualization. | Keep separate from chronology and fatality source records. |
| `ukraine-war-register` | Private working notes, audits and reconciliation workspace. | Do not treat as the public source of record. |
| `abdymok-master-context` | Possible cross-project map/context repository. | Inspect before deciding whether it duplicates this map. |

## Views and unresolved inventory

- Ladder: `the-ladder`; current candidate is the crimson `index.html` on branch `preview-v1.0.3-2026-12-09`. The two numbered/revised HTML files are retained as variants until visual and data-source checks are complete.
- Roll: duplicate copies are reported in `the-ladder` (branch copy `the-roll.html`) and the separate `ukraine-war-roll` repository. No copy is designated canonical yet.
- Wall: authoritative repository and live URL have not yet been verified. Find and record them; do not guess.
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
