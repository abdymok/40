# Independent review delta package — post-Credis PASS — 22 December 2026

**Status:** PREPARED FOR OPTIONAL INDEPENDENT REVIEW; NOT SENT.  
**Prior review outcome:** Credis PASS received 22 December 2026 at 08:47:32 Kyiv time (06:47:32 UTC).  
**Prior review record:** `fatality-ledger/p1-audit/INDEPENDENT-REVIEW-DELTA-CREDIS-2026-12-22.md`.  
**Prior scope:** the five bounded items in the earlier delta package (318-row status/note-only map update; schema/report/digest completeness; 48 residual-row preservation; P609→P616 bridge; ten blocked reports and synthetic results). Do not repeat that review.  
**Proposal implementation head under review:** `6e453d9a6627cd502c8ef7b1cc950324f75503d4`.  
**Pre-response branch head:** `ba5f9180569866bff3c8c36a85d3d7c19555e597` (the commit immediately preceding the commit that records Credis's PASS).  
**Scope:** material design, schema, mapping, preservation and validation changes made after the PASS. This package is not an authorization request.

## 1. Review boundary

Credis's prior reply was a concise PASS, not a detailed findings report or pin-by-pin attestation. The PASS closes only the bounded package and scope stated in the prior review record. This package asks for a new review of later deltas only.

The prior review's 318-row status/note-only update, nine separately crosswalked event-date corrections, 48 residual-row preservation boundary, P609→P616 bridge and the then-current ten-report candidate set are not reopened here. New evidence work below is described only to the extent it changes or extends the post-PASS design.

GitHub's comparison from the pre-response head to the current head reports 249 commits and 66 changed files, including the commit that records the PASS itself. The sections below group the material technical changes; the commit count is not a claim that every commit needs a separate review.

## 2. Material post-PASS deltas

### 2.1 First-class incident identity architecture and 291-row crosswalk

- The maintainer approved the self-contained incident-entity architecture for proposal-branch implementation.
- A proposed `incident` record family/schema was added and registered. Typed incident references now use the `inc_` identity namespace, and the whole-dataset resolver checks that those references resolve to incident entities.
- A pinned 291-row legacy incident identity crosswalk skeleton and fail-closed validator were added. All 291 target incident IDs remain null/unallocated.
- No legacy incident ID is treated as a v2 ID; no merge/split identity is inferred; no target ID or target record has been generated.
- Review question: Is the identity architecture internally consistent, and are the null target IDs, crosswalk coverage and fail-closed rules sufficient to prevent accidental identity allocation or reference resolution?

### 2.2 Exact raw-token capture across the 375-row revision history

- The exact pinned source is commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`, file `fatality-ledger/incidents.json`, Git blob `d3d14459599ef778f5c869629a47695444918567`, byte SHA-256 `64ad1cae0df7fb7136275b8ba65820676474d9630fb67e62b3989c3d3ae763ba`.
- Eight presence-aware raw fields were captured across 375 revision-history rows: 3,000 captures and 2,682 exact lexical token digests. The 318 absent `revision_type` values correctly have no token digest.
- The capture is read-only provenance evidence. It does not assign revision kinds, generate annotation IDs, execute mappings or change the source register.
- Review question: Does the exact-token and presence-state capture provide adequate reproducible preservation evidence, with its boundary from semantic classification and migration kept clear?

### 2.3 Additional residual-row evidence accounting

- Six later residual revisions were separately source-evidence reviewed. The review supports the factual descriptions and same-incident/delayed-death/site boundaries, but does not change the source register: all six remain `NOT_REVIEWED / UNASSIGNED / PRESERVE_WITHOUT_CLASSIFICATION`.
- The 42 first-history residual rows were reconciled against the P checkpoint inventory: 37 are already represented through P609; five match the five accepted incident identities in the P609→P616 bridge and contribute +7. This is P-accounting reconciliation only, not semantic revision classification or a source-register status change.
- The nine event-date corrections remain separately crosswalked. No injuries are included. P history remains PARTIAL and A remains NOT_COMPUTED.
- Review question: Are the 42/6 accounting boundaries, P membership interpretation and unchanged source-register statuses correctly separated?

### 2.4 Complete provisional mapping inventory and cardinality rules

The current mapping plan contains 50 provisional templates, with zero blocked, zero confirmed and zero executed mappings. All 50 identify candidate target families and fields. Cardinality is specified provisionally as:
- 46 one-to-one;
- two variable one-to-many expansions: revision-history elements and embedded source objects, in original source-array order;
- two narrowly registered many-to-one raw-array groupings for nested legacy source-ID items, preserving original ordinals in the parent raw array.

The two many-to-one rules create no evidence references, source relationships or semantic aggregation. URL-based source deduplication is prohibited. `documented_deaths` remains raw aggregate preservation only; it does not create count cohorts or person-level fatality records.

Review question: Are the cardinality rules lossless and fail-closed, and do the validator's exact registered rules prevent semantic aggregation or unapproved target generation?

### 2.5 Publication-time mapping reconciled with Decision 128

Legacy `published_at` values are now preserved in `source.legacy_field_captures` with exact presence state, raw token provenance and original date-versus-datetime lexical form. This mapping does not create a `timing_assertion`.

Under approved Decision 128, normalized publication time is claim-only and requires a `publication_time` claim, a linked timing assertion and exact source-version evidence links/locators. A legacy timestamp or its URL alone cannot manufacture that evidence chain. No midnight, timezone or precision is inferred.

Review question: Does this raw-only preservation correctly reconcile the approved date/datetime distinction with the claim/evidence lineage requirement?

### 2.6 Source identity policy proposal

- The pinned snapshot contains 866 source objects with 866 distinct legacy source IDs. Fifty-seven URL values are reused by more than one source object; URL is therefore not a safe identity key.
- A deterministic UUIDv5 derivation from the exact legacy source ID is proposed. Candidate namespace UUID: `d1a7f67e-d01f-4f3a-ae4f-4d1809602ffc`. This UUIDv4 namespace constant is explicitly NOT APPROVED.
- The proposal forbids normalization of legacy IDs and requires stable repeat-run behavior, collision checks and an exact legacy-ID crosswalk. No v2 source IDs have been generated.
- Review question: Is the candidate namespace and UUIDv5 policy suitable for approval, or should the namespace or identity policy be changed before implementation?

### 2.11 Pinned 866-row source identity crosswalk and validator

- A proposal-only crosswalk contains one row for each of the 866 embedded source objects, preserving global source ordinal, incident ordinal, source-array ordinal, exact legacy incident ID, exact legacy source ID and original `/sources/{ordinal}/source_id` path.
- All 866 `target_source_id` values remain null; every row is `PENDING_SEPARATE_AUTHORIZATION`; the manifest is `PROPOSED_NOT_ALLOCATED`, execution is `NOT_RUN`, and target-ID allocation authorization is explicitly false.
- The validator now fetches the exact legacy source commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`, verifies Git blob `d3d14459599ef778f5c869629a47695444918567` and byte SHA-256 `64ad1cae0df7fb7136275b8ba65820676474d9630fb67e62b3989c3d3ae763ba`, and compares every row with the source's exact array order and values. URL-based deduplication remains prohibited.
- Seven focused tests cover the 866-ID/no-allocation baseline and rejection of duplicate IDs, target allocation, ordinal gaps, URL deduplication, wrong source pins and mismatched source-array pointers.
- Review question: Is the source crosswalk sufficiently lossless and reproducible, and do its source-pin checks and fail-closed rules prevent accidental ID allocation or URL-based merging?

### 2.7 Report and synthetic acceptance extensions

- The ten-report schema fixture pack is now v0.3.0 with 28 scenarios; all 28 expected outcomes matched (13 PASS / 15 REJECT).
- The 70 synthetic migration acceptance scenarios remain 70/70 matched (37 PASS / 33 REJECT).
- The latest ten-report candidate artifact contains 844 rows, 34 verified source pins and nine proposed-schema pins, with zero schema errors, zero semantic errors and zero cross-report issues.
- All ten reports remain BLOCKED as migration candidates; report-specific acceptance remains NOT_RUN. Synthetic fixture results do not certify production report outputs.
- Review question: Are the expanded report contracts, fixture coverage and continued blocked status correctly represented without overstating production acceptance?

### 2.8 Persistence, publication and compatibility prototypes

- The isolated append-only store and publication-transaction prototypes were strengthened with FULL-WAL durability checks, integrity checks, explicit checkpoints, reopen/replay checks and abrupt-process-exit recovery tests.
- These remain isolated prototypes. Production storage integration, power-loss proof, external backup/restore, authorization/revocation and live publication integration remain NOT_RUN.
- Black Square r3 desktop/mobile/touch compatibility checks are included in the full validation workflow and pass. This is not proof that all legacy consumers or production exports are compatible.
- Review question: Are the prototype claims appropriately bounded, and are production persistence, authorization, rollback/replay and compatibility gates still correctly marked open?

### 2.10 Revision-annotation identity, inclusion and ordinal proposal

- The pinned snapshot has 375 non-empty `revision_id` values, all unique, and 375 unique `(incident_id, revision_id)` pairs.
- Proposal-level collection cardinality is already approved: one annotation candidate per array element in original source order (`one_to_many_variable`); empty arrays produce zero candidates.
- Candidate annotation IDs use `rann_` plus UUIDv5 over the exact legacy incident ID and revision ID, encoded as a compact UTF-8 JSON pair. Candidate namespace `6c400ff2-2e7d-4883-ada4-d7b78e7b95bb` is NOT APPROVED. No IDs are generated.
- `legacy_revision_index` is proposed as the zero-based source-array ordinal, retained as provenance rather than identity.
- Proposed inclusion is all 375 raw history elements, including initial entries and the nine separately crosswalked event-date corrections. Report accounting still keeps 291 initial, 75 later non-date and nine date corrections separate.
- Review question: Is this stable identity, index and inclusion proposal suitable for approval, with the stated fail-closed behavior for duplicate keys or changed raw content?

### 2.9 Issue error-catalogue reconciliation

The approved v1.0.0 issue catalogue remains unchanged. The checker does not emit undeclared `V2-ISS-004` or `V2-ISS-005`; tests assert that only approved codes are emitted. This resolves the code-identity mismatch for the current proposal only, not production issue persistence or manifest verification.

Review question: Is retaining the approved catalogue and rejecting unapproved codes the correct fail-closed treatment?

### 2.11 Source identity crosswalk skeleton

- A pinned 866-row source identity crosswalk skeleton now enumerates one row per embedded source object in exact source order. All 866 legacy source IDs are unique; every target source ID remains null and pending separate authorization.
- The exact pinned source is commit `e2b1390884c56db3f3708ede7a8ff8482d1af8f6`, blob `d3d14459599ef778f5c869629a47695444918567`, byte SHA-256 `64ad1cae0df7fb7136275b8ba65820676474d9630fb67e62b3989c3d3ae763ba`. The validator re-reads the pinned Git object and checks exact source rows and ordinals.
- Fifty-seven URL values are reused across multiple source objects. URL deduplication is explicitly unauthorized.
- The pinned-source validator passed in full run #3326: 866/866 rows, 866 unique legacy IDs, zero issues, `source_snapshot_reconciliation=PASS`, and zero target IDs allocated.
- Review question: Does the source crosswalk preserve one source identity candidate per legacy source object without accidental URL-based merging or target-ID allocation?

### 2.12 V2 record-creation and recording-time provenance

A conservative timestamp policy is proposed for required v2 creation fields: use the actual UTC commit timestamp of the authorized v2 migration transaction, with the authenticated migration service principal recorded in the run manifest. Do not backdate `source.created_at` from legacy `published_at`, or `revision_annotation.recorded_at` from legacy revision `recorded_at`.

For metadata-only legacy source objects, leave `source.current_version_id` null and do not create `source_version` or `source_observation` records without captured content/copy evidence and a separately evidenced observation time. A source version is created only after its content locator/digest and capture event are verified. This remains a proposal; no records are generated.

Review question: Is migration-transaction time plus authenticated actor the correct provenance for v2 record creation, while preserving legacy timestamps only as raw source fields?

## 3. Current verification pins

### Branch and CI

- PR #384 proposal implementation head: `31d67d87d358c41e08c69e217464d3135e177db3`.
- Full push validation #3326 (run ID `51027274279`): PASS, 96/96.
- Pull-request validation #3327 (run ID `51027287020`): PASS, 51 executed steps passed; 43 conditional steps skipped.
- GitLab backup #8431 (run ID `51027274177`): PASS.
- Latest full-run artifacts from #3324:
  - blocked ten-report set: `17532653584`;
  - report schema fixtures: `17533902387`;
  - 70-scenario acceptance results: `17532538857`;
  - bounded validation report: `17533039541`;
  - exact revision raw-token capture: `17533697975`;
  - Black Square r3 compatibility: `17532984882`;
  - read-only migration preflight: `17533517234`.

### Exact source and proposal blobs

| Artifact | Git blob |
|---|---|
| 50-template provisional mapping plan | `9c12fba499e17b1a00ed133ed211231d5cfe937b` |
| Core evidence source schema | `e06eca291299826020f91d08c18163f8bdd34d83` |
| Mapping-plan validator | `ae9d2a992271408af1af2eb03d394a875c440e23` |
| Mapping-plan tests | `63e6ca7bd79e3f8954e617f2a03fbbdb54684946` |
| Incident identity schema | `29546ad8d49063c112377e3543fe3e7f129e5027` |
| 291-row identity crosswalk skeleton | `a8cb43d69eeab30202fd8cb8eaf3acb0422abe2c` |
| Incident crosswalk validator | `11d55f0a203ae3dc911d7c700029e63dcd9d9d0a` |
| Exact revision raw-capture runner | `3c693c3ad01311c97aa9b346f2f56606e33fc3ba` |
| Ten-report proposed schema | `8cb8baf9971f3073be9580425c51aa61a6209d81` |
| Ten-report fixture pack v0.3.0 | `43b9b8624acca50982ce7096dbd762018b13605f` |
| Ten-report set validator | `e407d6fac32e7535e32a1d30c901f7ef6ec17dd6` |
| Migration report generator | `250cc56df75d7dd6dbe9c43497c0b0b10ff2dcb3` |
| Append-only store prototype | `a58ad9248e223a70922edb78d4abc14a23702e55` |
| Publication transaction prototype | `b5ca08133db234b2d153711afd2be755b10bc82b` |
| 42-row first-history P reconciliation | `e3debcbdb1a53c49c0a2f56bb0db69e7bd43409b` |
| Six-row residual evidence review | `d7959353fe1d71dfc0c392ec16e395c621287df3` |
| Issue error-catalogue reconciliation | `64d829d44eada9c49f3610802ff3583e4d99c153` |
| Source identity/publication-time analysis | `51a4d8743622ad928be3b42d89e78f53d9c114be` |
| Revision mapping candidates and proposed annotation-ID policy | `a88b106b78b34d3b44b969871539ebb506aae092` |
| Tranche-three revision-annotation schema | `be331e6f5cb1bd8bd98cc6973345ff3d8c39f0cc` |
| Source mapping candidates | `b70ba342d62afc37bf903c5c8f1d42bb61145d71` |
| 866-row source identity crosswalk skeleton | `585257bcdc16814749a10b9aff569d968350ce59` |
| Source identity crosswalk validator | `9f95c42edea1db312dd33d4f8f0297ba8cb2f6c0` |
| Source identity crosswalk tests | `ae78460e00e1e53ba5a4f3912a11ad6af9e0a855` |
| Workflow with exact source-commit fetch and crosswalk check | `cb502cddf3a616f36300c80430d77aa83bf435e0` |
| Legacy field mapping readiness | `c171fbfbe22ea0f20370066f5c113f20bd9abb52` |

## 4. Remaining blockers and explicit non-claims

- All 50 mappings remain provisional; none is confirmed or executed.
- The candidate source-ID namespace is not approved; no source IDs or incident IDs are allocated.
- Revision-annotation ID allocation and inclusion/exclusion policy remain unresolved.
- No target v2 records have been generated.
- Ten report candidates remain blocked; production report-specific acceptance is NOT_RUN.
- Production compatibility, storage integration, authorization/revocation, rollback/replay, external backup/restore and independent migration certification remain open.
- D=666; P=616 through 21 December with historical P coverage PARTIAL; A=NOT_COMPUTED. No D/A/P value is altered or inferred.
- PR #384 and parent PR #383 remain draft/open/unmerged. No schema freeze, merge, production migration, canonical mutation or release is requested or authorized.

## 5. Requested bounded outcome

Please review only the post-PASS deltas in §2 and the exact pins in §3. Do not repeat the prior review of the 318-row map, nine date corrections, 48-row preservation boundary, P609→P616 bridge or prior ten-report set.

For each substantive delta, provide PASS, PASS WITH CONDITIONS or FAIL / NEEDS CLARIFICATION, with numbered findings and exact file/row references. Identify any material omissions, incorrect assumptions or remaining design blockers. A concise PASS is acceptable, but it must not be represented as detailed pin-by-pin certification if no such findings are supplied.

This is a review of proposal artifacts only. Do not edit the repository, change canonical data, approve merge/schema freeze, allocate IDs, execute migration, alter public outputs, or change D/A/P. This package has not been sent to Credis or any other reviewer.
