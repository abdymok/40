# Ten-report cross-report validator — 22 December 2026

## Verified implementation

A read-only, fail-closed validator for the complete RPT-01 through RPT-10 report set is now implemented at `scripts/validate_p1_v2_migration_report_set.py`.

GitHub Actions run #2715 (`50981231270`) passed **69/69 workflow steps**, with no failures or skips. The new validator test suite passed **9/9 tests**.

## Behaviors tested

- Requires exactly one of each ten report types.
- Requires a shared migration run ID and unique report IDs.
- Applies the proposed Draft 2020-12 schema to every report.
- Checks row counts, per-report row identity uniqueness and report-specific semantic constraints.
- Checks common source-pin consistency across reports.
- Verifies source pin commit/path, Git blob SHA-1 and byte SHA-256 against a local Git repository when supplied.
- Cross-checks RPT-01 source-pin rows against the report set's pinned source artifacts.
- Requires exactly separate D, A and P rows in RPT-09; checks arithmetic and keeps uncertified A null.
- Rejects partial-inclusion arithmetic errors, unsupported P transition arithmetic and invalid compatibility claims.
- Keeps structural report-set validation distinct from the migration gate: even a structurally valid, synthetic set remains BLOCKED while reports are incomplete, acceptance is not PASS or source pins are unverified.
- Returns only `ELIGIBLE_FOR_INDEPENDENT_REVIEW` after all gate conditions pass; it does not certify migration.

## Test result

Nine tests passed, covering a structurally valid but gate-blocked set, missing report, run-ID mismatch, duplicate row identity, conflicting source pins, D/A/P separation and arithmetic, uncertified A null preservation, Git source-pin verification, and the complete-gate predicate.

All test reports are synthetic. No production RPT-01..RPT-10 output set has been generated or accepted. The report contracts and schemas remain PROPOSED. Production report generation, report acceptance, schema freeze and migration certification remain NOT_RUN/BLOCKED.
