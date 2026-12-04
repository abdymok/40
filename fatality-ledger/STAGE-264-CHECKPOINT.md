# Stage 264 checkpoint — clarify revision effective-date nulls

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 263](STAGE-263-CHECKPOINT.md)

## Finding

The ledger contains 305 revision entries. A direct field audit confirms that all 305 have a `recorded_at` value. The count of 59 null revisions refers to `ledger_effective_at`, not to missing revision timestamps or missing source publication dates.

## Correction made

- Clarified the README and reconciliation summary: 246 revisions have a non-null `ledger_effective_at`; 59 have `ledger_effective_at: null`.
- Explicitly stated that all 305 revisions have `recorded_at` values.
- Clarified the Stage 263 inventory wording. The same shorthand in earlier Stage 255–262 checkpoints also refers to null `ledger_effective_at` values.
- Updated the change log.

The 59 null effective dates comprise 36 established historical exclusions, 12 interim or superseded toll revisions, two downward corrections, eight event-date corrections with no separate public-minimum addition, and one genuinely unresolved historical-inclusion question. A null effective date alone does not mean an unresolved case.

## Result

No ledger data, source metadata, casualty figure, public minimum, daily total or facility count changed.

## Inventory after Stage 264

- 228 incident records.
- 722 source records.
- 549 final documented incident deaths.
- 305 revision entries: 246 with non-null `ledger_effective_at`, 59 with `ledger_effective_at: null`; all 305 have `recorded_at` values.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- One unresolved historical-inclusion question remains: the Oct. 8 Kyiv morning death.

## Resume point

Continue the source-to-revision audit without conflating `recorded_at` with `ledger_effective_at`. Resolve the single historical-inclusion question only if new dated evidence establishes inclusion in the public subtotal.
