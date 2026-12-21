# P1 v2 evidence-model resolution proposal

**Date:** 21 December 2026  
**Branch:** p1-v2-schema-reconciled-2026-12-21  
**Status:** DECISION-READY PROPOSAL — NOT YET APPROVED AS A FIELD-LEVEL CONTRACT  
**Scope:** Source/source-version semantics, source conditions, claim vocabulary and atomicity, claim-source links, assessments, provenance and validation.

This proposal closes the remaining design questions identified in tranche 1 against approved Decisions 23–26 and 33–35. It is a design proposal only. It does not change production sources, claims, assessments, scope decisions, D/A/P, validators or public outputs.

## 1. Governing boundaries

1. A source is not a claim. One source may support several distinct propositions.
2. A claim is not an assessment. A proposition and the assessment of its evidentiary support are separate records.
3. A claim assessment is not a scope allocation. No source or claim status automatically changes D, A or P.
4. A claim must resolve to the exact source-version evidence relied upon, not merely a publisher or URL.
5. Original source wording, source-reported quantities and project interpretation remain distinguishable.
6. Conflicts and unknowns remain visible. No averaging, silent selection, manufactured consensus or invented provenance.
7. Source and claim records concern evidence relevant to documented deaths and associated incident facts. No injury fields, injury cohorts or injury analytics are introduced.

## 2. Source identity and source-version identity

### 2.1 Source identity

Retain one stable source record for the identifiable publisher/source item. Preserve its original URL exactly as captured, along with publisher and available title, source type, language and publication date/time. Metadata changes do not overwrite the source record.

source_type should be an **extensible controlled vocabulary**, not arbitrary free text and not a permanently closed enum. Each value must have a stable code, human-readable definition, inclusion/exclusion notes and vocabulary version. New values require a documented vocabulary change; legacy unknown values remain null with an issue where material. Do not infer source type from domain alone.

### 2.2 Source-version identity

A source-version record represents a specific observed evidence state that can be cited by a claim. It is immutable once referenced.

- Each version has its own stable source_version_id and one source_id.
- A later observed correction, retraction, removal, content change or materially different evidence state creates a new version linked to its predecessor where lineage is evidenced.
- A repeat retrieval of byte-identical content need not create a new content version solely because the retrieval time differs. If the capture event itself matters (e.g. proving availability at a date), preserve that capture as a distinct observation record or an explicit observation reference; do not overload content-version identity.
- If the project cannot distinguish a new content version from a repeated observation, preserve separate records/observations and mark identity as unresolved rather than deduplicating by guess.
- A source's current_version_id is a convenience projection within a pinned dataset, not a claim about what the publisher currently serves in real time. It is null if no unique current observed version can be designated.

**Structural caution:** the present tranche conflates source content version and retrieval observation through observed_at. Before JSON Schema is frozen, decide whether to add a distinct source_observation record family. This proposal recommends separating the capture event if the system needs repeat-retrieval history, availability proof or capture-failure history. Do not silently create that family without maintainer approval.

## 3. Source conditions and their history

Retain the approved condition codes exactly:

- available
- inaccessible
- removed
- corrected
- retracted
- archived

These describe distinct observed conditions and are not a single mutually exclusive status enum. A version may carry more than one condition only where each condition is independently supported for that same observed state. Example: a publisher page may be inaccessible while an archived copy exists. archived describes preservation, not publisher availability or reliability.

Rules:

- Empty source_condition is permitted only for legacy/unobserved condition data; it means **unknown**, never “available”. A material unknown requires a linked issue.
- New observations should have at least one evidenced condition. Do not set available merely because a URL string exists or a past retrieval succeeded.
- Condition changes are recorded in a new immutable version/observation, with evidence and time where known. Do not overwrite prior conditions.
- A later corrected or retracted condition may prompt claim reassessment; it does not mechanically change assessment status.
- No condition is inferred from HTTP status alone without a documented observation rule; redirects, temporary errors, access controls and publisher-side changes require careful distinction.
- A source can be both archived and inaccessible. Other combinations are permitted only when the evidence shows they can coexist; do not manufacture contradictory condition sets.

## 4. Preservation, wording, hashes and capture failures

### 4.1 Original wording and copies

Preserve relevant exact wording in a source-version record when the amount is small and lawful to retain; otherwise store an immutable, access-controlled copy reference and a precise locator. Keep preserved_wording and preserved_copy_ref nullable and mutually informative, not mutually exclusive. A quotation excerpt is not a substitute for a complete preserved copy when the latter exists.

Do not silently normalize spelling, punctuation, language, transliteration, dates or quantities in the preserved source wording. Normalized interpretation belongs in a separate claim/projection field with traceability to the original.

### 4.2 Hashing

Use SHA-256 as the required baseline for new retained byte objects. Record the algorithm explicitly (sha-256) and the hash of the exact retained bytes, not a reconstructed web page or normalized text. A hash proves byte identity only; it does not prove publisher authenticity, source truth, completeness or retrieval date.

- Hash and algorithm are both null when no retained bytes were hashed.
- Do not hash a URL string and call it a content hash.
- Do not compute a historical hash from text that was not preserved at the time.
- Verification recomputes the hash from the retained bytes and records the verification result/time separately; it does not overwrite the original hash.
- If canonical serialization is required for structured manifests, specify it separately from hashing raw source bytes.

### 4.3 Capture failure and unavailable evidence

A failed capture is not a source version with fabricated content. Record the attempt as a source-observation/failure event (if that family is approved) or as an issue with attempted URL, attempt time, method/tool where known, observed result and retry status. Preserve the original source identity if known. Do not convert failure to removed, retracted or inaccessible without evidence for that specific condition.

## 5. Claim proposition vocabulary and atomicity

### 5.1 Extensible proposition vocabulary

Use a versioned, extensible vocabulary with these initial codes:

- death
- quantity
- identity
- event_date
- incident_attribution
- location
- civilian_status
- other

Each code has a definition, examples, exclusion notes and version. other requires a short explanatory subtype or issue reference. A new code requires a documented vocabulary change; it must not be silently added to an enum in a validator.

The vocabulary classifies the proposition, not its truth or scope status. In particular, civilian_status is an evidentiary proposition and is not itself an accepted allocation.

### 5.2 Atomicity

A claim contains one independently assessable proposition. Split claims when their component propositions can be supported or disputed independently.

Examples:

- “The strike killed three people” is one quantity claim if the source asserts one aggregate count for one incident and time/circumstance.
- “The three people were civilians” is a separate civilian_status claim.
- A named person's identity is a separate identity claim where it is independently evidenced.
- An event date or incident attribution that can be disputed separately is a separate claim.
- Do not turn an aggregate quantity claim into three invented person claims.

incident_id is the incident context. subject_ref is optional and identifies at most one established unit, cohort or other subject. A claim may remain incident-level with null subject_ref; it must not use an invented or guessed subject. If a proposition genuinely concerns multiple separately identifiable subjects, create separate claims or an explicitly defined group/cohort subject rather than an unbounded array of identities.

## 6. Claim-source links and locators

A claim-source link ties one claim to one exact source version and one evidentiary role. Keep the approved roles supports, contradicts, contextualizes.

- One link contains one locator target and one role. Multiple passages or roles require multiple link records.
- locator_type remains extensible under a controlled vocabulary. Initial values: url_fragment, page, paragraph, timestamp, quotation, other, not_available.
- locator_value is exact as captured. For unstable locators, retain the locator as observed and add a note/issue describing instability; do not silently rewrite it.
- not_available requires null locator value and a reason/issue when material.
- source_wording preserves exact relevant wording where retained; it is not a paraphrase field.
- A source version may support, contradict or contextualize multiple claims. The same claim may have multiple links to the same source version when distinct passages/roles justify them.
- Duplicate link identity is prohibited only when claim, source version, locator, role and preserved wording are all the same; do not collapse distinct evidence passages.

Claim-source links should not themselves carry a verdict, confidence score or scope disposition.

## 7. Claim assessments and evidence sufficiency

Retain the approved assessment statuses: supported, disputed, superseded, unresolved.

A claim assessment must contain:

- exact claim reference;
- one current status;
- reasoned rationale;
- one or more claim-source-link references, except a documented procedural reassessment with no new evidence;
- assessment time at supported precision;
- actor/reviewer reference where known;
- explicit prior-assessment link when superseding an assessment;
- explicit superseding-claim reference only where the claim itself is superseded.

evidence_link_ids should be non-empty for a substantive evidence assessment. An empty list is allowed only for a procedural status correction or review that adds no new evidence, with a linked issue explaining why. An assessment may cite issue records as supplementary process context, but issue references do not substitute for evidence links.

### Evidence sufficiency rubric — required rationale dimensions

The rationale should address, as applicable:

1. **Directness:** does the source directly assert the proposition or is it inference?
2. **Specificity:** does it identify the relevant incident, subject, quantity, time or location?
3. **Provenance:** is the exact source version and relevant passage preserved/resolvable?
4. **Independence:** is the source independent, derivative, syndicated, mirrored or repeating another source?
5. **Consistency:** does it agree or conflict with other relevant claims/evidence?
6. **Limitations:** what is missing, uncertain, preliminary or outside the source's competence?

This is a reasoning checklist, not a numeric score. No source count, publisher reputation, repetition or availability alone determines supported. No fixed number of sources is required by this proposal; sufficiency depends on the proposition and evidence quality. Uncertainty must remain explicit.

Assessment changes append a new assessment record. A unique current assessment is derived only when the supersession chain is unambiguous; concurrent competing assessments are retained and flagged, not resolved by timestamp alone.

## 8. Vocabulary and governance

Each controlled vocabulary must have a registry entry containing code, definition, scope, examples, deprecated/replaced status, version and approval reference. Existing values are never silently renamed or discarded. Unknown legacy values are preserved verbatim in the legacy mapping/exception record and mapped to a current code only with explicit evidence and review.

A vocabulary extension does not change existing claims or assessments. A vocabulary deprecation does not rewrite historical records.

## 9. Proposed additional fields / structural work

The existing tranche should be revised to include or explicitly defer:

- source_type_vocab_version and proposition_vocab_version (or a shared vocabulary-version reference);
- locator_vocab_version;
- an explicit source-version identity basis (content_version, observation_only, identity_unresolved);
- source_observation as a separate record family if repeat capture/availability history is required;
- a structured issue reference for materially unknown source conditions, missing locators and capture failures;
- assessment issue_refs for procedural context, without replacing evidence links;
- a controlled current-assessment projection rule.

Do not add these fields or record families to the normative schema until the maintainer approves them. This list is a design proposal.

## 10. Proposed acceptance fixtures

These are scenario specifications, not executable fixtures or test results.

| Fixture ID | Scenario | Expected |
|---|---|---|
| SRCV-001 | Same source identity, new corrected content, successor version linked | PASS |
| SRCV-002 | Archived copy exists while publisher source is inaccessible | PASS; both conditions explicit |
| SRCV-003 | Empty source_condition on a new source observation | FAIL |
| SRCV-004 | Empty source_condition on legacy row with issue explaining unknown condition | PASS as legacy unknown |
| SRCV-005 | URL exists but no retrieval evidence; source marked available | FAIL |
| SRCV-006 | Capture failure converted to removed/retracted without evidence | FAIL |
| SRCV-007 | Hash/algorithm mismatch or hash computed from URL rather than retained bytes | FAIL |
| SRCV-008 | Repeated retrieval of identical bytes creates false content-version lineage without capture semantics | BLOCK pending observation design |
| CLM-001 | One source version supports multiple atomic claims | PASS |
| CLM-002 | One aggregate count claim represented without invented person identities | PASS |
| CLM-003 | Independently assessable propositions combined in one claim | FAIL |
| CLM-004 | Contradictory propositions silently merged or averaged | FAIL |
| CLM-005 | Claim references publisher/source but not exact source version | FAIL |
| CSL-001 | Exact locator and one role on a claim-source link | PASS |
| CSL-002 | Same claim/source version, distinct passage locators | PASS as separate links |
| CSL-003 | not_available locator with non-null locator value | FAIL |
| CSL-004 | Duplicate identical claim-source link | FAIL |
| CAS-001 | Substantive assessment with rationale and evidence links | PASS |
| CAS-002 | Substantive supported assessment with no evidence links | FAIL |
| CAS-003 | Procedural reassessment without new evidence, linked issue and rationale | PASS |
| CAS-004 | Source becomes inaccessible and claim auto-changes to disputed | FAIL |
| CAS-005 | Assessment change overwrites prior assessment | FAIL |
| CAS-006 | Two competing current assessments silently resolved by latest timestamp | FAIL |
| CAS-007 | Claim assessment directly changes A or P | FAIL |
| VOC-001 | New controlled vocabulary code without approval/version entry | FAIL |
| VOC-002 | Unknown legacy vocabulary value silently normalized | FAIL |

Every fixture requires synthetic inputs, stable IDs, exact expected error/block codes and fixture version. None has been encoded or executed.

## 11. Matters requiring maintainer approval

Approval is requested for:

1. extensible, versioned controlled vocabularies for source type, proposition type and locator type;
2. the initial proposition vocabulary and one-independently-assessable-proposition claim rule;
3. source-condition combination and legacy-empty semantics;
4. source-version identity distinction and whether source observations require a separate record family;
5. SHA-256 baseline and exact retained-byte hashing/verification rules;
6. original wording/copy-reference preservation policy;
7. one locator and one role per claim-source link;
8. the evidence sufficiency rationale checklist (qualitative, not numeric);
9. assessment issue references as supplementary context and the current-assessment projection rule;
10. the proposed fixture scenarios and expected outcomes.

Until approved and translated into exact JSON Schema and executable synthetic fixtures, tranche 1 remains provisional and Decision 32 remains FAIL / NOT YET COMPLETE.

## 12. Non-actions

No production source, source version, claim, claim-source link or assessment has been created, edited, reclassified or reassessed. No canonical data, D/A/P, scope decisions, validators, exports, public pages, migration, merge or release has been changed or authorized.


## 13. Maintainer approval — evidence-model direction

On 21 December 2026, the maintainer approved this proposal, including a distinct `source_observation` record family. The approval authorizes the next specification revision and fixture authoring; it does not authorize production implementation, migration or release.

The next revision MUST distinguish:

- **Source identity**: the stable publisher/source item (`source`).
- **Source content version**: a specific retained or otherwise evidenced content state (`source_version`).
- **Source observation**: one dated retrieval, inspection or attempted capture of a source, including a failed attempt (`source_observation`).

A repeated retrieval may refer to an existing source version when content identity is established; it remains a distinct observation. A failed retrieval is an observation with an explicit outcome and MUST NOT create a source version containing fabricated or absent content. An observation may have no linked source version. Observation time MUST NOT be used as a substitute for publication time, event time or content-version identity.

The normative field-level contract for the new record family, including outcome and condition semantics, is to be added to tranche 1. The existing `source_version.observed_at` field is therefore provisional and MUST NOT be treated as the authoritative capture-event record; the next revision must remove or explicitly deprecate it in favor of `source_observation.observed_at`. Source-condition history belongs to observations; any retained version-level condition field must be explicitly defined as a content/version assertion and not silently treated as observation history.

The approved proposal does not close the remaining vocabulary, locator, assessment projection, JSON Schema or executable-fixture work. Decision 32 remains FAIL / NOT YET COMPLETE until the complete specification and tests are implemented and evidenced.


### 13.1 Full proposal approval scope

The maintainer's approval also covers the ten substantive items listed in §11: versioned extensible controlled vocabularies; the initial proposition vocabulary and atomic-claim rule; source-condition combination and legacy-empty semantics; source/content-version/observation separation; SHA-256 retained-byte hashing and verification; original-wording/copy-reference preservation; one locator and one evidentiary role per claim-source link; the qualitative evidence-sufficiency rationale checklist; supplementary assessment issue references and the current-assessment projection rule; and the §10 fixture scenarios. These are approved as the basis for the next proposed field-level revision and fixture authoring. They are not production implementation approval. Exact vocabulary registry entries, JSON Schema, stable error codes and executable test evidence remain required.
