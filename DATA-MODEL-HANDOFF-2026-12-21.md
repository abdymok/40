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

### P1 — fatality ledger schema v2 (next)

**Decision-record draft:** [`fatality-ledger/P1-DECISION-RECORD-2026-12-21.md`](fatality-ledger/P1-DECISION-RECORD-2026-12-21.md). This is the current P1 approval gate. It records D/A/P, the Dec. 5 Izium pending-scope case, historical P checkpoints, nine partial incidents / 19 deaths, Zimin's delayed-death dates, and the 318/61 revision audit leads. No canonical data or schema was changed. Do not begin schema or migration work until the decision record is approved.


Before coding, settle and document:
1. **Pending scope:** whether a pending-scope incident contributes to the 658 accepted contribution, is provisional only, or is excluded until resolved. Do not silently preserve the number while changing its definition.
2. **Public-minimum attribution:** sidecar must preserve the per-incident inclusion/partial/exclusion decision at each published checkpoint, evidence, effective date and later reassessment. Later corrections must not rewrite the historical public minimum that was actually published.
3. **Partial inclusion:** nine incidents contain 19 partially included deaths; do not label the whole incident simply `included`.
4. **Delayed death timing:** distinguish event date, injury date, death date, report date and ledger-effective date. Zimin example: event Oct. 6, death Nov. 16, reported Nov. 17, ledger effective Nov. 18.
5. **Revision typing:** introduce explicit revision types only after mapping all 318 implicit revisions and checking the nine event-date changes. Preserve immutable incident IDs and revision history.
6. **`ledger_effective_at: null`:** do not give it one new meaning without accounting for the 61 existing nulls (37 historical exclusions, 24 with no explanation).

Proposed shape from Claude: explicit ledger-contribution semantics in incident records plus a separate public-minimum attribution sidecar, since the current incident schema is closed. Review the sidecar schema and historical checkpoint model before changing records.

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
3. Obtain Claude's revised P1/P2 semantics or agree the decisions above before editing any data.
4. Work P1 as a separate reviewable PR; run `validate_fatality_ledger.py`, the schema validator and chronology/Pages consistency checks. Keep the public minimum historical.
5. Work P2 as a separate reviewable PR; run observation schema and register validators and verify generated Ladder output remains compatible.
6. Leave P3 physical migration until after Dec. 31; do not break URLs or remove records.
7. After any publication change, regenerate all dependent feeds from one pinned snapshot, update manifest/current pointer/page pin together, validate, deploy and check the live page.

## Explicit non-actions

- No P1/P2 schema v2 has been implemented.
- No public-minimum sidecar or observation-to-incident link table has been created.
- No observation source roles or sector/asset status fields have been added.
- No observation or fatality records were rewritten in P0.
- No export directories, repositories, public URLs or historical files were moved or deleted.
- Claude has not been notified automatically; this file is the handoff to provide to Claude if needed.
