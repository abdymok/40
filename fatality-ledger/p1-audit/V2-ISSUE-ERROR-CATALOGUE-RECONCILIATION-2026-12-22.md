# V2 issue error-catalogue reconciliation — 22 December 2026

## Finding

The proposed validation catalogue v1.0.0 defines exactly three issue-lifecycle codes:

- `V2-ISS-001`: issue-event sequence gap, duplicate or invalid prior-event link.
- `V2-ISS-002`: issue projection differs from replay of terminal event.
- `V2-ISS-003`: issue resolved/superseded without evidence and rationale.

The issue/vocabulary checker maps the covered lifecycle failures to those existing codes. Other failures use the already approved vocabulary/reference codes where appropriate: `V2-VOC-001` for an event kind absent from the pinned vocabulary release, `V2-REF-001` for an invalid typed reference, and `V2-VOC-004` for a frozen release without a verifiable manifest digest.

## V2-ISS-004 and V2-ISS-005

Neither identifier is defined in the approved catalogue, neither appears in the checker severity map, and the test suite explicitly asserts that neither is present in `ERROR_SEVERITY` (`tests/test_p1_v2_issue_vocabulary_fixtures.py`, test `test_checker_emits_only_codes_in_the_approved_catalogue`, lines 147–152).

The current test suite does not require either identifier. The mismatch is therefore not a missing-code implementation defect in the pinned proposal: the explicit contract is to emit only approved catalogue codes, and to avoid inventing new identifiers for conditions already covered by existing issue, vocabulary or reference codes.

## Resolution

- Retain the approved v1.0.0 catalogue unchanged.
- Do not add or emit `V2-ISS-004` or `V2-ISS-005`.
- Keep the explicit negative assertions in the test suite.
- Treat any future request to introduce either identifier as a versioned catalogue change requiring a documented condition, severity, validation stage, fixture, and approval—not an ad hoc fix to this migration report set.

## Boundary

This resolves the code-identity question for the current pinned proposal only. It does not certify the full semantic validator, production issue-event persistence, append-only behavior, production manifest verification, or migration acceptance. The issue/vocabulary fixture pack remains synthetic evidence.

No schema, catalogue, fixture, runner, canonical data or production state was changed by this reconciliation.
