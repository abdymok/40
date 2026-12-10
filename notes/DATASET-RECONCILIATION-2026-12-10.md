# Dataset reconciliation — 10 December 2026

## Result

The apparent December index gap is resolved. No December JSON edit is required.

The three infrastructure JSON files are lazy-loaded archive-pointer indexes, not daily event datasets. The December index on `main` correctly covers only Dec. 1–2 because those are the dates represented by archive-pointer headings on the current main chronology page. Dec. 3–9 remain full entries on the main chronology page.

## Verified current-main counts

| Month | Index date keys | JSON pointers | Monthly archive article IDs | Unresolved pointer IDs | Result |
|---|---:|---:|---:|---:|---|
| October | 31 | 222 | 222 | 0 | Structural ID parity |
| November | 30 | 310 | 310 | 0 | Structural ID parity |
| December | 2 | 30 | 30 | 0 | Structural ID parity |

Every pointer's ID was found in its corresponding monthly archive HTML. Every pointer href uses the matching monthly archive filename. For December, the main chronology page has 48 full article entries dated Dec. 3–9; the December archive holds 30 full article entries dated Dec. 1–2.

## Why commit a8e4cb4 must not be promoted

- The historical December index at `a8e4cb4` has 9 date keys and 78 pointers (Dec. 1–9).
- The commit is an ancestor of current `main`, 18 commits behind it.
- It reflects an earlier page split, before Dec. 3–9 were represented as full entries on the main chronology page.
- Its nine-date index would no longer match the current main-page archive-pointer headings. The current validator explicitly requires exact date-key and count agreement, unique pointer IDs, no overlap with full main-page IDs, and resolvable archive destinations.

The shorter current-main index is therefore not a regression. It is the correct index for the current page architecture.

## Files and identifiers checked

- `articles/critical-infrastructure-archive-index-2026-10.json` — blob `7f999fb0a671f5ad8c750db52b112ba20ae70215`
- `articles/critical-infrastructure-archive-index-2026-11.json` — blob `dc35b49dd14816a3341a2638e6f565b8feab339b`
- `articles/critical-infrastructure-archive-index-2026-12.json` — blob `129c92e266aa7aa0e26bdff343d1d8a1145c8d67`
- `articles/critical-infrastructure-damage.html` — blob `1416a87205f5ccb3544bc02ceab6f47e9deb113f`
- `articles/critical-infrastructure-archive-2026-10.html` — verified 222 article IDs
- `articles/critical-infrastructure-archive-2026-11.html` — verified 310 article IDs
- `articles/critical-infrastructure-archive-2026-12.html` — verified 30 article IDs
- `scripts/check_chronology.py` — blob `90df1ba0f0c394fc63bc3f861ed38ea477b5f413`

## Validation status

This was a structural cross-file comparison using the committed JSON and HTML contents. It is not a claim that the full repository validator or a Pages deployment was run in this pass. The validator's source logic was inspected and confirms the same invariants. Run `python scripts/check_chronology.py` and the normal Pages workflow before the next chronology deployment.

## Resume point

The fatality dataset audit is complete and documented in [FATALITY-DATASET-CROSSWALK-2026-12-10.md](FATALITY-DATASET-CROSSWALK-2026-12-10.md). The current main ledger, PR #196 draft and immutable v1.0.3 release are distinct snapshots with different incident membership. The Dec. 10 resume marker and ledger README have been refreshed. Next, reconcile the two unresolved PR-only records against current main before deciding whether to build a new dated derived snapshot for the Ladder. Do not treat the infrastructure pointer indexes as the Ladder's underlying site inventory.
