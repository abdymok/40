# Proposed semantic revision-kind mapping — Dec. 21, 2026

**Status:** Review proposal only. No legacy revision object or canonical incident has been changed. Every proposed row remains marked PROPOSED_NOT_APPROVED in the companion CSV.

## Scope and result

The companion CSV maps every one of the 318 revision objects that lacked an explicit legacy revision_type in the pinned audit snapshot. It joins the original revision identity and values to the completed P-review status register, source IDs and rationale, and the delayed-death timing crosswalk.

| Proposed v2 revision_kind | Rows | Basis |
|---|---:|---|
| initial_record | 249 | First revision object in each incident history; structural position and empty old_value |
| fatality_count_increase | 56 | Non-initial upward count revisions not identified as delayed-death cohorts |
| delayed_death | 9 | Exact incident/revision match to the reviewed nine-row delayed-death timing crosswalk |
| fatality_count_decrease | 3 | The three downward corrections reviewed in the dedicated subaudit |
| source_evidence_update | 1 | Same-value source/location correction |
| **Total** | **318** | Complete row coverage |

No row is presently proposed as scope_adjudication, public_minimum_attribution or other. Public-minimum decisions belong in the separate append-only P attribution sidecar, not in a count-revision type. The current register contains no scope-adjudication revision in this 318-row implicit set.

## Important distinction: semantic kind is not P treatment

The proposed revision_kind describes what the ledger revision did. It does not state that every upward count revision added deaths to P.

- Interim and superseded upward tolls remain fatality_count_increase events even where their separate P addition is zero.
- The nine delayed_death events remain a separate kind even though their stored old/new values are numeric increases.
- Downward corrections change the current documented toll D; they do not automatically subtract from an already published P checkpoint.
- A same-value source/location correction is source_evidence_update, not a count increase.
- P membership and quantity remain in the existing P-review register and crosswalks. They are not overwritten by this proposed semantic mapping.

## Structural confidence and limits

The 249 initial_record rows are classified with STRUCTURAL_HIGH confidence because each is the first revision object in its incident history (revision_index 0, empty old_value). This is a structural classification, not a certification that the source content of all 249 entries has been comprehensively re-audited. The row-level source_review_status is retained so that distinction remains visible.

The 56 ordinary upward revisions are proposed as fatality_count_increase from their numeric transition and incident history, after removing the nine exact delayed-death revisions. Their P dispositions are already reviewed separately. Source-content review is complete for 32; the remaining 24 are marked ROW_INVENTORIED; REASON AND SOURCE REFERENCES RECORDED and still require source-content review before migration. The CSV distinguishes these as SOURCE_REVIEWED versus STRUCTURE_AND_REASON_ONLY, with one additional TIMING_REVIEW_REQUIRED flag.

The nine delayed-death matches were made against the incident ID and exact revision suffix in DELAYED-DEATH-TIMING-CROSSWALK-2026-12-21.csv. Some crosswalk rows abbreviate the revision ID with an ellipsis; the mapping joins on the incident ID plus the exact terminal revision suffix. All nine are matched. One additional revision — the second death in the Oct. 17 Kherson Korabelny strike (REV-002) — is flagged TIMING_REVIEW_REQUIRED because source references report a second death after the attack, but it is absent from the nine-row timing crosswalk. Do not finalize its kind until the actual death timing is verified. Unknown injury/death dates remain unknown; report-time fields are not substituted for death dates.

The three downward corrections and one same-value correction have dedicated source reviews. Their proposed kinds do not authorize canonical edits or retrospective P adjustments.

## Specific timing exception

The Korabelny Oct. 17 second-death revision is not silently folded into the nine-case delayed-death set. Its source IDs refer to a second death reported on Oct. 18. The existing P review establishes no P contribution through 421, but that does not settle whether its semantic kind should be delayed_death. Verify the actual death date (not just the report date) and update the timing crosswalk only if the source evidence supports it.

## Separate queue: eight explicitly typed event-date corrections

The 61-row null-effective-date review also contains eight event-date corrections whose legacy revision_type is already explicitly event_date. They are not among the 318 revisions lacking an explicit legacy revision_type and therefore are not counted in this 318-row mapping. They remain separately identified in NULL-EFFECTIVE-DATE-REVIEW-2026-12-21.csv. Their event-date semantics should be preserved as the existing explicit type; the null effective date must not be filled merely because the event date was corrected.

The remaining 53 null-effective-date rows are the numeric/no-explicit-type cases already covered by the P and revision reviews. Null effective date remains a separate historical-P classification dimension, not a revision_kind.

## Proposed migration rules

1. Preserve each original revision ID, sequence/index, recorded_at, old/new values, reason, source IDs and any legacy revision_type.
2. Add normalized revision_kind only as additive metadata after this proposal is reviewed and approved.
3. Do not convert a proposed kind into an A or P decision. Those are separate adjudication/publication records.
4. Keep ledger_effective_at unchanged. Do not derive it from incident date, report time, recorded_at, or a P checkpoint.
5. Retain source_review_status and the confidence/notes in this proposal as migration provenance; do not discard them after assigning a normalized kind.
6. Resolve any remaining source-review flags before a production migration. In particular, initial_record structural classification does not replace source-content review.

## Approval requested

Review the 318-row CSV and this summary. The proposed mapping is complete by row count, but is not approved for migration. Approval of this semantic map would authorize preparation of a separate migration report only; it would not authorize editing canonical revisions, schema, exports or public outputs.

No canonical incidents.json, revision object, schema, sidecar, effective date, D/A/P total, chronology, dashboard, Ladder or Black Square was changed.
