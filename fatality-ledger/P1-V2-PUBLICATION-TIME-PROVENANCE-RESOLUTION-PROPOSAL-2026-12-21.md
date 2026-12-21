# V2 SOURCE PUBLICATION-TIME PROVENANCE — RESOLUTION PROPOSAL
**Date:** 21 December 2026  
**Status:** PROPOSED FOR MAINTAINER APPROVAL — NOT NORMATIVE / NOT IMPLEMENTED

## 1. Decision sought

Adopt claim-only authoritative representation for source publication time, using the existing `claim` and `timing_assertion` families together. Remove `published_at` and `published_date` from the canonical `source` record. Any displayed source publication date/time is a read-only projection from evidence-linked claims and timing assertions.

## 2. Why claim-only

A source can have multiple conflicting publication-time assertions, date-only or timestamp precision, corrections, and uncertainty. A single editable pair of fields on `source` cannot faithfully represent those states. Duplicating the same assertion in a source field and a claim creates two authorities that can drift. Claim-only representation preserves competing evidence and avoids silently choosing a date.

## 3. Canonical record relationship

### 3.1 Claim

Add `publication_time` to the controlled `proposition_type` vocabulary. A publication-time claim has:

- `incident_id: null` unless the proposition genuinely concerns an incident as well as the source; normally null.
- `subject_ref` set to the exact `source_id` (`src_`). This is a source-subject reference, not an assertion that the source is authoritative.
- `proposition_type: publication_time`.
- `proposition` containing one atomic, human-readable statement, such as “The publisher states that this item was published on 2026-12-21.”
- A normal append-only claim-assessment history. Conflicting dates are separate claims; assessments do not auto-select a winner.

The proposition text is not the machine-readable date value. That value is represented by the linked timing assertion.

### 3.2 Timing assertion

Use the existing `timing_assertion` family, with:

- `subject_type: claim` and `subject_id` equal to the publication-time claim ID.
- `temporal_role: source_publication_time`.
- `value_kind` and the matching date/datetime/interval/unknown value fields, preserving source-supported precision.
- `original_wording` equal to exact source wording only when preserved; otherwise null.
- `evidence_refs` containing one or more exact `claim_source_link_id` values (`csl_`) that support or contradict the timing assertion. The target family is fixed by this field definition; no mixed untyped reference list.
- Normal explicit supersession for a corrected timing assertion; do not overwrite.

A publication-time claim without a timing assertion is incomplete and blocked from being displayed as a normalized date. A timing assertion must not exist without a matching claim of proposition_type `publication_time` and matching source subject.

### 3.3 Claim-source links

Every evidence link targets an exact `source_version_id` and one locator, with one role. A publication-time claim must have at least one evidence link for substantive assessment. The source version must belong to the same source referenced by the claim's `subject_ref`. A URL alone, a retrieval timestamp, ledger creation time or source-observation timestamp is not publication-time evidence.

## 4. Source record changes

Remove these canonical fields from `source`:

- `published_at`
- `published_date`

Do not retain them as independently writable compatibility fields. If an export/UI needs them, derive them as read-only display projections with an explicit projection status:

- `asserted`: exactly one unambiguous current supported publication-time claim and one compatible current timing assertion;
- `disputed`: competing current claims/assertions or contradictory evidence;
- `unknown`: no supported publication-time claim or value is known;
- `unresolved`: evidence exists but assessment/provenance is incomplete or ambiguous.

Projection rules:

1. Never choose earliest/latest, prefer timestamp over date, or use retrieval/recording time as a fallback.
2. Preserve date-only as date-only; preserve explicit timezone offsets and original precision for timestamps.
3. Do not infer midnight, timezone, or a timestamp from a date-only value.
4. If multiple current supported claims agree at the same precision/value, a display projection may show that value while retaining all supporting claims. If they disagree or differ in precision in a way that changes meaning, status is disputed/unresolved and the scalar projection is null.
5. A correction appends a new claim/assessment/timing assertion with explicit supersession; previous assertions remain retrievable.
6. The projection is not evidence and cannot feed back into claims or assessments.

## 5. Required controlled vocabulary update

Add `publication_time` to `proposition_type`. It means an atomic proposition about when the publisher says the specific source item was first published or subsequently corrected/re-published, with the precise temporal role made explicit in the timing assertion. Do not use it for retrieval time, archive capture time, event time, death time or ledger recording time.

If first-publication time and correction/republication time are independently relevant, create separate claims and timing assertions with distinct propositions; do not collapse them into one generic date.

## 6. Required invariants

1. The `source` record contains no independently writable publication date/time fields.
2. Every normalized publication-time value is represented by a `publication_time` claim plus a matching `timing_assertion`.
3. Every substantive claim is evidence-linked through exact source versions and locators.
4. The source referenced by the claim subject, the source version and the source-observation history must not be cross-linked across different source identities.
5. A source observation timestamp is never publication-time evidence solely because it is the earliest known timestamp.
6. Conflicts remain separate claims/assertions; no averaging or automatic winner selection.
7. Unknown is not zero, empty, midnight, or a fabricated date.
8. Date-only and datetime precision remain distinct.
9. The source-level projection is read-only, reproducible and carries status; it is not a canonical record field.
10. Publication-time claims and assertions do not change incident timing, D, A, P, scope or incident attribution.

## 7. Fixture scenarios required

- Date-only publisher wording yields a date assertion, never midnight UTC.
- Exact timestamp with explicit offset is preserved without timezone normalization that changes the original assertion.
- No publication evidence yields unknown; observation time is not substituted.
- Two conflicting publication dates remain two claims and produce disputed/null scalar projection.
- Two independent sources agree on the same date; both evidence links are retained.
- A correction/republication creates a new claim/assertion and supersession history; old value remains.
- A source-version reference belonging to another source is rejected.
- A publication-time claim with no exact locator/evidence link is blocked.
- Date-only and timestamp assertions with incompatible precision do not collapse into one scalar.
- First-publication and correction time are modeled as separate temporal propositions.

## 8. Dependencies and open details

- Confirm whether `timing_assertion.evidence_refs` can be narrowed to exact `claim_source_link_id` references for all timing assertions or whether a dedicated typed evidence-link structure is required.
- Define whether claim `subject_ref` is a typed reference object or retain string IDs with a proposition-type-specific target rule.
- Define the exact machine-readable projection object and its deterministic conflict rules in the consolidated schema.
- Add the proposition vocabulary registry entry and freeze exact schemas/error codes after approval.

## 9. Non-actions

This is a design proposal. No existing source records are altered; no canonical data, production fields, exports, validators, migration, D/A/P values, public outputs, merge or release are changed or authorized. Fixtures authored against this proposal remain synthetic and unexecuted until the design is approved and the schema is frozen.


## Maintainer approval record — Decision 128 (21 December 2026)

**Approved.** The maintainer approved the claim-only authoritative publication-time model:

1. Remove `published_at` and `published_date` from the canonical v2 `source` record.
2. Represent publication time through a `publication_time` claim and its linked `timing_assertion`.
3. Permit only read-only, reproducible display projections.
4. Preserve conflicting assertions without automatic winner selection.
5. Require exact source-version evidence and locators.

This approval authorizes incorporation into the next proposed specification revision, vocabulary registry and fixture/schema work. It does not authorize altering production/canonical records, migrating or deleting legacy fields, changing validators/exports/public outputs, changing D/A/P, merging the PR or releasing. Exact reference typing, timing-evidence reference typing and deterministic projection schema remain implementation/specification details to resolve before schema freeze.
