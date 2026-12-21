# Data-model P0 handoff — 21 December 2026

**Purpose:** durable restart point for the approved P0 data-contract/documentation work and the next stages of Claude's data-model plan.

This is the operational breadcrumb. Read it before repeating an audit, re-extracting inventories, editing schemas or regenerating exports.

## P0 status: merged

All three approved P0 pull requests were squash-merged into `main` on 21 December 2026.

| Repository | PR | Merge commit | Result |
|---|---:|---|---|
| `abdymok/40` | [#300](https://github.com/abdymok/40/pull/300) | `c4e3fcc1f8c5a5362e53d9390ee765c665f51ecf` | Merged |
| `abdymok/ukraine-war-register` | [#107](https://github.com/abdymok/ukraine-war-register/pull/107) | `d41b24f0efd139910cabf8cda172262482069529` | Merged |
| `abdymok/the-ladder` | [#25](https://github.com/abdymok/the-ladder/pull/25) | `2c70c17bb585347a561941f8fdaf067e5ee51f30` | Merged |

The merges were performed in dependency order: public contract in `40`, private register documentation, then Ladder publication pointer and CI.

### Post-merge checks

- `40`: chronology validator passed; fatality-ledger validator passed; GitLab backup passed. Pages deployment run [#50767529877](https://github.com/abdymok/40/actions/runs/50767529877) was still running at the time of this handoff. The PR's pre-merge Pages build and agreement check had passed.
- `ukraine-war-register`: observation/place validation passed on merge commit in run [#50767543552](https://github.com/abdymok/ukraine-war-register/actions/runs/50767543552).
- `the-ladder`: the new data-contract job passed on merge commit in run [#50767564047](https://github.com/abdymok/the-ladder/actions/runs/50767564047). The main-branch Pages deploy [#50767564020](https://github.com/abdymok/the-ladder/actions/runs/50767564020) passed. The post-merge browser-smoke job was still running at the time of this handoff; the PR smoke test had passed on the exact pre-merge code plus final workflow edit.

Do not mark the 40 chronology or Ladder public site as deployed until the relevant run is complete and the live URL is checked.

## What P0 changed

### `40`
- Added [`DATA-CONTRACT.md`](DATA-CONTRACT.md): canonical sources, snapshot boundaries, generated publication rules, stable identifiers, and preservation/closure policy.
- Reconciled `DATASETS.md`, `REPO-MAP.md`, root README and `fatality-ledger/README.md`.
- Corrected historical labels on obsolete fatality figures. No incident JSON, schema, fatality CSV or chronology entry was rewritten.

### `ukraine-war-register`
- Updated root/data/observation/inventory/export/script documentation.
- Identified the observation JSONL and source inventory JSONL as canonical working records; Ladder JSON exports are generated.
- Preserved historical v1.5 inventory notes and marked older export copies as superseded.
- No observation JSONL, source inventory JSONL, fatality incident record or observation ID was changed.

### `the-ladder`
- Added `data/exports/ladder/current.json` for release `2026-12-21-r3`.
- Manifest pins SHA-256 hashes for the four served JSON exports and the v1.6 source inventory.
- Added `scripts/check_data_contract.py` and a CI data-contract job.
- Updated README and marked the Dec. 10 reconciliation document historical.
- Existing served JSON paths and the page release pin were preserved. No dataset payload was regenerated.

## Agreed data baseline — do not re-derive without checking source pins

Current Ladder release: **`2026-12-21-r3`**, generated 21 December from the pinned **20 December** source snapshot.

- Chronology source snapshot: `abdymok/40` commit `7354d91b5a8ddfec8a708deba262c3e4d8fba594`.
- Inventory: v1.6, 676 chronology entries; inventory blob `7d3325d556f063710db05522bd63e40863334f12`; snapshot manifest blob `42671378de9922f92a847a9fa2e9a1109a953857`.
- Observation source-data commit: `abdymok/ukraine-war-register` commit `9bad3b342f21a4f9c06a1a2ae65ce051e8bb973b`. Do not substitute a later register branch head containing operational queue updates.
- Observation JSONL blobs:
  - October: `377314fc9b768f26520914b74f5b3e5f850c8345`
  - November: `0ee1cf6e90a572a08f6129c088fb8a67e097614e`
  - December: `43598e896fd3fc5478b6b46e639ea6871491f243`
- Observation totals: October 321 (315 approved, 6 review); November 770 (766 approved, 4 review); December 297 (261 approved, 36 review); total 1,388 (1,342 approved, 46 review).
- Canonical fatality ledger: `40/fatality-ledger/incidents.json`, blob `da015629f6fa6bcf0eef056696ce48c92d430619`; 285 incidents, 658 documented deaths, 857 source records and 369 revision entries.
- Ladder fatality export: 658 accepted incident contribution; public minimum 608 through Dec. 20. These are distinct measures. The arithmetic difference of 50 is not an identified list of deaths.
- The current chronology `40/main` has advanced beyond the pinned v1.6 snapshot. Never call 676 the latest chronology entry count. A new Ladder release requires a fresh inventory extraction and reconciliation.

## Outstanding work — P1, P2 and P3

No schema migration or semantic data-model change has been implemented. P0 is documentation and publication integrity only.

### P1 — fatality ledger schema v2

**Decision record approved and merged:** [PR #301](https://github.com/abdymok/40/pull/301), merge commit `5316d10e28456c0e35944aceb1f68299549ebdb2`.

**Current schema-design review:** [`fatality-ledger/P1-SCHEMA-V2-DESIGN-2026-12-21.md`](fatality-ledger/P1-SCHEMA-V2-DESIGN-2026-12-21.md), branch `p1-schema-v2-design-2026-12-21`. This is a design proposal only; do not treat it as an implemented schema.

Approved rules:
1. D (documented deaths), A (accepted contribution) and P (public minimum at a dated checkpoint) are distinct measures.
2. Izium 5 Dec: D=1, A=0 and P=0 while scope remains unresolved.
3. Historical P checkpoints and incident-level decisions are immutable; corrections/reassessments are appended as new events.
4. Nine partial-inclusion incidents / 19 deaths require quantity-level or death-level allocations, not an incident-wide Boolean.
5. Event, injury, death, first-report, ledger-recorded, A-effective and P-effective dates must not be conflated. Zimin is the worked example.
6. All 318 implicit revisions and 61 null legacy `ledger_effective_at` cases must be mapped before migration.
7. Schema design, read-only audit/reporting, canonical migration and downstream publication are separate approval gates.

The design proposes:
- optional per-incident `scope_adjudication` with accepted/excluded/pending quantity allocations;
- a separate append-only public-minimum checkpoint sidecar and reassessment log;
- `fatality_timing` cohorts for delayed deaths;
- additive normalized revision kinds after manual legacy mapping;
- structural, semantic, historical-P and compatibility validators.

**Arithmetic baseline:** pinned D=658; P=608 through Dec. 20; legacy exported A label=658 is not accepted as v2 A. Because Izium is pending, A is at most 657 before the nine partial cases are revalidated. This is an upper bound, not a certified A. D−P=50 is not a case list.

No canonical records, current schema, exports, dashboard or published totals have been changed. The schema design was approved and merged in PR #302 (merge commit `a3ba0f3749ad06246d0ea3c3dc0e56d28209f8cf`).

**Partial-inclusion crosswalk:** branch `p1-partial-inclusion-crosswalk-2026-12-21`; report and CSV under [`fatality-ledger/p1-audit/`](fatality-ledger/p1-audit/PARTIAL-INCLUSION-AUDIT-2026-12-21.md). The pinned Ladder export claims nine partial records / 19 remainder deaths (D=53, A=53, P=34, excluded=9, indeterminate=5, unreconciled=5). Cross-checking the stage trail finds a material discrepancy: Nova Vodolaha's first five deaths were in the 141 baseline and its sixth was added at 142→143 (Stages 38–39, 98, 100), so all six are included, not 1 included + 5 indeterminate. Stage 106 also explicitly excludes the fifth Izium institutional death, second Dnipro Nov. 3 death and three later Chornomorsk deaths from P=421; the export labels those five as unreconciled. Checkpoint-supported result across the nine export candidates: D=53, A=53, P=39, excluded=14, indeterminate=0, unreconciled=0; eight are partial and Nova Vodolaha is fully included. This is an audit finding only; do not alter the approved nine/19 decision record until user review.

The export snapshot is pinned to `40` commit `2a8a1b427df3280851151e0baef2b522c933884c` / incidents blob `da015629f6fa6bcf0eef056696ce48c92d430619` (285 / D=658). Current `40/main` has since advanced to `ab8957e728f6972a70b3827cf72414e149dcdbbe` with a separate Dec. 20 Berislav fatality: current main is 286 / D=659 / P=609 through Dec. 20. Keep the crosswalk pinned to the export source snapshot; do not mix these versions. Next: finish the 421→518 audit and present the nine/19 discrepancy for decision.
**421→518 P carry-forward:** The recovered anchors are 421 (Nov. 26), 427 (Nov. 26), 435 (Nov. 27), 446 (Nov. 28), 484 (Dec. 2), 493/495 (Dec. 3), 500/502 (Dec. 4), 507/513 (Dec. 5), 517 (Dec. 7), 518 (Dec. 8). The 427→484 public increase is 57; five deaths were already in P=435 but later backfilled to the ledger, 20 entered P after Nov. 27 without distinct matches in the Nov. 27 ledger snapshot, and 32 match ten incident records plus the Sloviansk toll revision. The Dec. 3 audit backfilled 25 already-public deaths into the ledger. Stage 159/171 and Stage 328 say the overall gap bridge remains conditional, not a full per-case reconstruction. The 518→608 export increment list and the later 608→609 Berislav update contain none of the nine candidate IDs. Therefore P=518 and later carry-forward remain aggregate/partially reconciled; do not assign old records without explicit evidence. Detailed note is in the partial-inclusion audit report; the first-pass 40-row anchor/transition inventory is `fatality-ledger/p1-audit/P-CHECKPOINT-INVENTORY-2026-12-21.csv`. It covers P=421–518 anchors and structured P=518–609 transitions; pre-421 snapshots and aggregate-only composition remain open.

**Read-only audit in progress:** branch `p1-readonly-audit-2026-12-21`; artifacts under [`fatality-ledger/p1-audit/`](fatality-ledger/p1-audit/README.md). Source `incidents.json` blob is pinned at `da015629f6fa6bcf0eef056696ce48c92d430619` (285 incidents / D=658 / 369 revisions). The preliminary inventory includes all 318 revisions without explicit `revision_type` and all 61 null `ledger_effective_at` revisions. Candidate buckets are triage only, not final classifications. The exact nine partial-inclusion incident IDs / 19-death allocations have not yet been reconstructed; do not infer them from D−P or invent an allocation. No canonical data, schema, export, dashboard or public total has changed.

**Next:** finish the row-by-row evidence review, exact nine-case partial crosswalk and historical P checkpoint inventory; then submit those read-only reports for review. Schema implementation and canonical migration remain separate later gates. The mandatory migration reports and read-only audit work are specified in the design document.

### P2 — observation schema v2

Before coding:
1. Confirm a separate entry-to-incident link JSONL, with typed relationships and explicit candidate/confirmed/rejected/no-defensible-link states. A rejected candidate is not the same as no defensible link; define multiple-link and conflict handling.
2. Define source roles. `supplementary` means a URL is not among the chronology entry's cited links; it does **not** mean independently corroborating evidence. Preserve exact URL sets and current flat `source_urls` compatibility.
3. Add explicit statuses for intentionally empty sector and asset fields. Do not infer missing taxonomy from context; review the 22 physically damaged rows with null asset.
4. Resolve context-only row treatment in approved totals, roadway-fire role semantics, null attribution and region-code aliases.
5. Preserve existing observation IDs even where ID dates differ from entry dates. Document the convention; do not rename records.

Known audit leads: 382 observation rows across 146 entries have source URLs matching incident sources; 320 rows map to one incident, 62 to multiple, reaching 157 incidents. These are candidate relationships, not automatic confirmed links. Sloviansk is a caution against allocating a citywide residual death to a particular strike.

### P3 — release and export policy

Policy direction is approved; physical reorganisation is deferred until after 31 December 2026.
- Keep current public paths and old snapshots working through project closure and a compatibility period.
- A publication release should have one release ID, immutable release directory, file hashes and a single current pointer; page pin and pointer must agree.
- Register generates; Ladder serves byte-identical copies.
- Do not delete duplicated exports or move URLs before closure.
- Before any post-closure migration, inventory inbound links, verify byte identity, test old paths/redirects and keep historical releases accessible.

## Work sequence when resuming

1. Read this handoff and `DATA-CONTRACT.md`.
2. Fetch current `main` heads and check the post-merge workflows listed above; confirm live deployments independently.
3. Review and approve/amend the P1 schema design PR; do not implement until approved.
4. Build read-only P1 audit reports from pinned canonical data; do not write back to canonical records.
5. After report review, implement schema v2 in a separate PR, then migrate canonical data in another separate PR.
6. Add validators and reconcile every historical P checkpoint before downstream publication.
7. Work P2 as a separate reviewable PR; run observation schema and register validators and verify generated Ladder output remains compatible.
8. Leave P3 physical migration until after Dec. 31; do not break URLs or remove records.
9. After any publication change, regenerate all dependent feeds from one pinned snapshot, update manifest/current pointer/page pin together, validate, deploy and check the live page.

## Explicit non-actions

- P1 schema v2 is designed but not implemented.
- No public-minimum sidecar has been created.
- No canonical fatality data has been migrated.
- No observation source roles or sector/asset status fields have been added.
- No observation or fatality records were rewritten in P0.
- No export directories, repositories, public URLs or historical files were moved or deleted.
- Claude has not been notified automatically; this file is the handoff to provide to Claude if needed.
