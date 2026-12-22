# V2 SHARED RECORD INFRASTRUCTURE — PROPOSAL
**Date:** 21 December 2026  
**Branch:** `p1-v2-schema-reconciled-2026-12-21`  
**Status:** PARTIALLY APPROVED DESIGN DIRECTION — ISSUE EVENTS AND VOCABULARY REGISTRY APPROVED UNDER DECISION 157; CLAIM-ONLY PUBLICATION-TIME AUTHORITY APPROVED UNDER DECISION 128; IMPLEMENTATION AND PRODUCTION VALIDATION REMAIN OPEN

## Purpose

Close cross-cutting gaps exposed by the source-observation fixture pack and the field-level tranche review. This proposal defines (A) append-only issue history, (B) versioned vocabulary registry records, and (C) provenance for source publication-time assertions. It is a design proposal only. It creates no production records, does not change D/A/P, and does not authorize migration, validators, merge or release.

## 1. Issue state versus issue history

The existing tranche-3 `issue` record is the stable identity/current projection for one unresolved question or blocker. It MUST NOT be rewritten in place to conceal earlier states. Every lifecycle change is represented by a separate immutable `issue_event` record. The current issue state is a projection of the ordered event chain, not a mutable field trusted independently of that chain.

### 1.1 Issue record — retained identity and initial projection

Keep the existing `issue` record family and its `issue_id` (`iss_` UUID). Clarify that fields describing current state (status, materiality, affected gates, resolution data) are a projection only. The authoritative history is the set of issue events. If a materialized issue projection is stored, it MUST be reproducible from the event chain and carry the terminal event ID/hash.

### 1.2 Issue-event record — `record_type: issue_event`

Identifier: `issue_event_id`, prefix `issev_` + canonical lowercase UUID.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0` for this proposed schema release. |
| `record_type` | string | yes | Literal `issue_event`. |
| `issue_event_id` | string | yes | Stable, unique, never reused. |
| `issue_id` | string | yes | Existing `iss_` identity. |
| `sequence` | integer | yes | Positive, contiguous within one issue, beginning at 1. |
| `event_kind` | string | yes | Versioned vocabulary under Decision 157: `opened`, `triaged`, `evidence_added`, `resolved`, `reopened`. Each kind has exactly one corresponding strict payload shape; no generic patch or additional event kind is accepted in this release. |
| `occurred_at` | string or null | yes | RFC 3339 timestamp if evidenced; null only for unknown historical event time. |
| `recorded_at` | string | yes | Ledger recording time; not substituted for occurred_at. |
| `actor_id` | string or null | yes | Authenticated actor if known; historical unknown remains null and is flagged where material. |
| `prior_event_id` | string or null | yes | Previous event for this issue; null only for sequence 1. |
| `change` | object | yes | Event-specific typed payload describing only fields changed; must not be an untyped arbitrary patch. |
| `evidence_refs` | array[string] | yes | Evidence/decision references supporting the event; empty only for a purely procedural event with rationale in change payload. |
| `rationale` | string | yes | Reason for the state transition. |
| `event_hash` | string or null | yes | Digest under `RFC8785-JCS-SHA256-v1`, excluding this digest field from its preimage; null only in pre-persistence draft/synthetic fixtures. Persisted events require a verified digest. |
| `event_hash_profile` | string | yes | Exact literal `RFC8785-JCS-SHA256-v1`, including when the draft/synthetic event hash is null. |

### 1.3 Issue-event invariants

1. Each issue has exactly one sequence-1 `opened` event; no other event kind may initialize an issue.
2. Event sequence is contiguous and prior_event_id points to the immediately preceding event for the same issue. No branches, cycles, gaps or cross-issue links.
3. Events are append-only. Corrections are represented by a later corrective event, never by mutation/deletion of an earlier event.
4. `resolved` requires resolution evidence or an explicit decision reference and a reasoned resolution payload. `reopened` requires new evidence or an identified failure of the prior resolution.
5. Issue supersession is represented by a new issue identity with explicit `supersedes_issue_id` lineage and its own sequence-1 `opened` event; there is no `superseded` issue-event kind in the Decision 157 vocabulary. The prior issue and event history remain intact.
6. A projection is valid only when it is derived from the unique terminal event. A stored projection that disagrees with replay is invalid.
7. Event occurrence time and ledger recording time are separate. Missing historical occurrence time remains null; it is not backfilled from recorded_at.
8. Issue events do not themselves adjudicate a claim, decide scope, allocate deaths, change D/A/P, or authorize migration/release.
9. Decision 157's five event kinds do not define a post-opening materiality or affected-gate mutation payload. Those fields are fixed by the `opened` event for this release; a changed issue scope must be represented through explicit issue supersession, not by mutating the projection. Any additional event kind or payload requires a separately approved decision and schema revision.
10. Persisted event hashes use the approved RFC 8785 JCS / SHA-256 profile and identify it in `event_hash_profile`; a null hash is allowed only before persistence. Hash verification does not establish actor authenticity, authority or authorization. Actor authentication and storage-layer immutability remain prerequisites to production use.

## 2. Vocabulary registry

Free-text enum-like values scattered across record families are not governable. Introduce a versioned `vocabulary_registry` record family and a pinned vocabulary manifest for each dataset/schema release.

### 2.1 Vocabulary entry — `record_type: vocabulary_entry`

Identifier: `vocab_entry_id`, prefix `vocab_` + canonical lowercase UUID.

| Field | Type | Required | Contract |
|---|---|---:|---|
| `schema_version` | string | yes | `2.0`. |
| `record_type` | string | yes | Literal `vocabulary_entry`. |
| `vocab_entry_id` | string | yes | Stable immutable entry ID. |
| `vocabulary_name` | string | yes | Stable namespace, e.g. `source_condition`, `proposition_type`, `issue_event_kind`. |
| `code` | string | yes | Stable machine code within vocabulary_name. |
| `definition` | string | yes | Normative meaning, not just a synonym. |
| `scope` | string | yes | Records/fields to which code applies. |
| `inclusion_notes` | string | yes | When the code is appropriate. |
| `exclusion_notes` | string | yes | Similar cases that must use another code or remain unknown. |
| `status` | string | yes | `active`, `deprecated`, `retired`. Retired codes remain resolvable for historical data. |
| `introduced_in` | string | yes | Vocabulary release identifier. |
| `supersedes_entry_id` | string or null | yes | Explicit successor lineage; does not rewrite prior code meaning. |
| `approval_ref` | string | yes | Maintainer decision/change record authorizing definition or change. |
| `recorded_at` | string | yes | Ledger recording timestamp. |
| `recorded_by` | string or null | yes | Actor if known. |

### 2.2 Vocabulary release manifest

A dataset/schema release MUST pin an immutable manifest listing each vocabulary namespace, release version, included entry IDs and canonical content hash. A record is validated against the pinned release, not whatever happens to be the latest registry. Adding a code requires a new vocabulary release and explicit approval; it must not silently alter the meaning of an existing code. Deprecated/retired codes remain valid for historical records under their original pinned release. Migration of unknown legacy values preserves the raw value and creates an issue/exception; it does not coerce the value to `other` without an explicit approved mapping.

### 2.3 Registry invariants

- Code uniqueness is scoped to vocabulary_name and release; entry IDs are globally unique.
- A code's normative meaning is immutable. Meaning changes require a new code and a supersession relation, not editing the old definition.
- The schema/fixture pack pins the exact vocabulary release and hash.
- Unknown codes fail validation for a pinned release unless explicitly preserved as raw legacy data in a migration exception.
- Registry records are not an excuse to add unbounded free text to operational fields; extension is governed and reviewable.

## 3. Source publication-time provenance — superseded by Decision 128

The earlier proposal to add source-level `publication_time_claim_id` and `publication_time_status` is withdrawn. Decision 128 approved claim-only authority:

- Remove independently writable `published_at` and `published_date` from the canonical v2 `source` record.
- Represent each publication-time assertion as a `publication_time` claim and a linked `timing_assertion` whose subject is that claim.
- Link the claim through one or more `claim_source_link` records to exact source versions and locators.
- A displayed source publication date is a read-only, reproducible projection only when unambiguous; conflicting assertions remain preserved without automatic winner selection.
- A date-only assertion remains date-only. Source-observation time is never substituted for publication time.

The separate publication-time resolution proposal and the Decision 128 approval record below are authoritative. Legacy source publication fields are preserved during proposal/migration planning; this decision does not authorize deleting or rewriting production fields. Exact reference typing, timing-evidence reference typing and deterministic display-projection schema remain specification/implementation details before schema freeze.

## 4. Cross-family reference rules

- Every typed reference includes both record_type and record_id when represented as an object; string-only references are allowed only where the target family is fixed by field definition.
- All references resolve within one pinned dataset/release unless explicitly retained as unresolved migration exceptions.
- Issue references are not interchangeable with evidence claims. An issue records uncertainty/process; a claim records an evidence-assessable proposition.
- Vocabulary-entry references are pinned by vocabulary release; records must not depend on mutable latest-registry lookups.
- Source observations link to a source and optionally one source version. Publication-time claims link to exact source versions, never to an unversioned mutable URL alone.

## 5. Fixture requirements

Author synthetic fixtures for:

- issue open → triage → evidence added → resolution, with exact replayed terminal projection;
- issue reopen after new contradictory evidence;
- issue event sequence gap, duplicate sequence, wrong prior_event_id and cross-issue prior reference;
- mutation/deletion of an earlier event detected by before/after integrity harness;
- projection disagreement with event replay;
- missing resolution evidence and unauthorized gate removal;
- vocabulary code valid under pinned release, unknown code rejected, deprecated historical code accepted under its pinned release;
- attempted in-place meaning change rejected; new code with explicit supersession accepted;
- source publication date/time supported by a precise claim locator;
- publication time unknown, conflicting, date-only, and observation-time substitution rejected/blocked.

These are scenario requirements, not executed tests. Stable error codes, exact JSON Schema, event canonicalization and authenticated actor model remain to be defined.

## 6. Open decisions / dependencies

1. Decision 157 freezes five event kinds and their strict payload shapes; the proposed JSON Schema now binds kind to payload. Any post-opening materiality/gate change beyond explicit issue supersession remains outside this release and requires a separately approved extension.
2. Implement and independently verify canonical event hashing under `RFC8785-JCS-SHA256-v1`, actor authentication and storage-layer immutability.
3. Define whether all legacy issue states can be reconstructed from evidence or must begin with an explicit legacy-import event and unknown prior history.
4. Decide whether source publication time remains a source-level projection or is represented solely by claims.
5. Add the required new fixture pack and exact error-code catalogue; encode and execute only in a separately authorized test implementation phase.

## 7. Non-actions

No production issue/event/vocabulary/claim records are created. No source metadata, D/A/P, validators, migration scripts, public outputs, branches outside the proposal branch, merge or release are changed or authorized. Decision 32 remains FAIL / NOT YET COMPLETE.


## 8. Maintainer approval record — 21 December 2026

The maintainer approved the proposed `issue_event` record family and the immutable vocabulary-entry / pinned vocabulary-release-manifest model.

Approved design constraints:

- Issue history is append-only and authoritative; current issue status is a projection reproducible from its ordered event chain.
- Event chains are per-issue, contiguous, non-branching and preserve actor/time/evidence/rationale where known. Unknown historical values remain unknown.
- Issue events do not themselves adjudicate evidence, change D/A/P, or authorize migration/release.
- Vocabulary codes are pinned to immutable releases. Existing code meanings cannot be silently edited; semantic changes require a new code and explicit supersession.
- Historical/deprecated codes remain interpretable under their original pinned release. Unknown legacy values are preserved and surfaced as exceptions rather than coerced.

This approval authorizes incorporation into the next consolidated specification and authoring of synthetic fixtures. It does not approve JSON Schema as executable, implementation, validator changes, production issue/event/vocabulary records, migration, canonical-data changes, D/A/P changes, merge or release.

Decision 128 has resolved the publication-time authority question in favor of claim-only representation. Remaining details are exact reference typing, timing-evidence reference typing and deterministic read-only projection schema.


## 10. Publication-time provenance follow-up

The separate [publication-time provenance resolution proposal](P1-V2-PUBLICATION-TIME-PROVENANCE-RESOLUTION-PROPOSAL-2026-12-21.md) Decision 128 approved claim-only authority: remove independently writable `published_at` / `published_date` from canonical `source`; represent each publication-time assertion as a `publication_time` claim plus a `timing_assertion` whose subject is that claim and whose evidence references exact claim-source links. A displayed source date is a read-only projection only when unambiguous. Ten synthetic fixture scenarios have been authored; see the publication-time fixture pack. This note incorporates the Decision 128 approval; it does not authorize production changes or migration.


## Maintainer approval record — Decision 128 (21 December 2026)

**Approved.** The maintainer approved the claim-only authoritative publication-time model:

1. Remove `published_at` and `published_date` from the canonical v2 `source` record.
2. Represent publication time through a `publication_time` claim and its linked `timing_assertion`.
3. Permit only read-only, reproducible display projections.
4. Preserve conflicting assertions without automatic winner selection.
5. Require exact source-version evidence and locators.

This approval authorizes incorporation into the next proposed specification revision, vocabulary registry and fixture/schema work. It does not authorize altering production/canonical records, migrating or deleting legacy fields, changing validators/exports/public outputs, changing D/A/P, merging the PR or releasing. Exact reference typing, timing-evidence reference typing and deterministic projection schema remain implementation/specification details to resolve before schema freeze.


## 5. Decision 129 — typed references (approved)

Decision 129 establishes one consistent representation rule across all record families:

- Fixed-target reference field: simple ID string, with strict target-family and namespace validation.
- Multi-target reference field: object with exactly `record_type` and `record_id`.
- Multi-family reference array: typed objects throughout; no mixed string/object forms.
- Reject unknown/forbidden types, ID/type mismatch, dangling references, duplicate logical references and cross-dataset/release references.
- Never infer a multi-target reference type heuristically from an ID prefix.

Under Decision 128, publication-time `subject_ref` and `evidence_refs` are fixed-target fields (`claim` and `claim_source_link`, respectively), so strings are sufficient with strict checks. Tranche-2 evidence arrays permitting either claims or source links require typed objects unless narrowed to one family. Approved for specification and fixture work only; not implementation or migration authorization.


The publication-time proposal is now approved under Decision 128. Decision 129 is also approved: fixed-target references use simple IDs with strict validation; multi-target references use typed objects containing `record_type` and `record_id`. See the tranche-1 revision 0.2.0 and tranche-2 specification for the field-level application. Ten typed-reference fixtures are synthetic and unexecuted. No implementation or migration authority is conferred.

## Decision 130 — external evidence locators approved

Decision 130 was approved on 21 December 2026. External URLs, Git commits, archive objects and artifacts are represented by an `evidence_locator` object with exactly `locator_type`, `locator_value`, `content_digest`, `captured_at` and `source_version_id`. These are not ledger-record references and must not use the Decision 129 `record_type`/`record_id` shape. Digests identify exact bytes only; they do not establish authenticity or claim support. Source-version and timestamp fields retain their distinct meanings. The field-level contract is in tranche 2 §13.4; source `preserved_copy_ref` uses the same object or null. This approval is limited to specification and fixtures.
## Decision 131 — source relationships and independence

The maintainer approved a distinct `source_relationship` record family. It records an evidenced relationship between two stable source identities and, where known, their exact source versions. Relationship types distinguish `mirrors`, `republication_of`, `syndicated_from`, `translated_from`, `quotes`, `derived_from`, `shares_origin_with` and `related_unspecified`. Directed types preserve the origin-to-derivative direction; undirected/shared-origin relations do not invent direction; unknown direction remains explicit. The record carries supporting references/locators, a reasoned rationale, an assessment state and append-only supersession lineage.

Source independence is not a numeric score or a proxy for source authority/reliability. A mirror, translation, syndication or derivative copy is not counted as independent corroboration of the shared underlying report. It remains useful evidence of dissemination, wording, timing or publisher treatment. Relationship evidence must be explicit; similarity of wording alone does not establish derivation. An unresolved relationship is preserved as unresolved, not presumed independent or presumed dependent.

Relationship records do not automatically downgrade claims, determine claim assessments, or change D/A/P. Claim assessments must explain how source dependence affects the weight of corroboration for the particular proposition. Source authority, reliability and independence remain separate assessment dimensions.
## Decision 132 — source authority, reliability and independence assessments

The maintainer approved separate, scoped and reasoned source assessments. Authority means contextual competence/standing for the subject; reliability means demonstrated dependability for the relevant information and scope; independence means separate evidentiary origin for the source pair and proposition. These dimensions are not proxies for one another.

A proposed append-only `source_assessment` record captures dimension, typed subject references, explicit scope, qualitative conclusion, status, evidence, rationale, assessor and supersession. No numeric/ordinal scores, star ratings, universal rankings, fixed source-count thresholds or automatic trusted-source lists are permitted. Independence assessments must use relevant source-relationship evidence; an absent relationship record does not prove independence. A source assessment never automatically decides claim status or changes D/A/P. The tranche-1 successor §16 specifies the proposed field contract.

## 11. Decision 157–159 reconciliation — 22 December 2026

This section supersedes conflicting earlier wording in §§1.2–1.3 and §6.

- The only approved issue-event kinds are opened, triaged, evidence_added, resolved and reopened. The earlier nine-kind list (including materiality_changed, gate_scope_changed, resolution_proposed and superseded) is withdrawn for this schema release.
- Each kind has one strict payload shape, now enforced by the proposed structural schema and the bounded semantic checker. A mismatched kind/payload is rejected.
- An issue history has exactly one opened event at sequence 1. Reopening must identify the exact preceding resolution event. Issue supersession uses a new issue identity and explicit supersedes_issue_id lineage; it is not an issue_event kind.
- Materiality and affected-gate values are established by the opened event. The approved five-kind vocabulary has no post-opening mutation payload; any such extension requires a separately approved decision and schema revision. Do not mutate the issue projection outside the event history.
- event_hash_profile is required and equals RFC8785-JCS-SHA256-v1. Persisted issue events require a verified digest; null is limited to pre-persistence draft/synthetic fixtures. Digest profile identity is retained even when a draft digest is null.
- The five-kind event vocabulary and field/payload correspondence are approved design and bounded fixture-tested; durable append-only persistence, authenticated actor identity and full production-history replay remain unimplemented and NOT_RUN.
