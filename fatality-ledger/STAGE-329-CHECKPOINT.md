# Stage 329 checkpoint — clarify ledger revision arithmetic versus public subtotal

**Date:** Dec. 5, 2026  
**Repository:** abdymok/40  
**Previous checkpoint:** [Stage 328](STAGE-328-CHECKPOINT.md)  
**Purpose:** precision correction to the independent bridge documentation

## Correction

Stage 328 correctly counted the 306 revision entries and verified the ledger's internal arithmetic:

- 247 numeric revisions have a non-null ledger-effective date and net to +456.
- 51 numeric revisions have a null ledger-effective date and net to +95.
- Eight additional null-effective revisions change event dates, not death counts.
- 456 + 95 = **551**, the current incident-ledger total.

The null-effective numeric revisions group as 35 established exclusions (+47), 12 interim/superseded revisions (+50), two downward corrections (−4) and two indeterminate membership cases (+2). These categories sum to +95.

**Important distinction:** the +50 interim/superseded revisions and −4 corrections are revision-history arithmetic. They must not be treated as public-subtotal additions. Stage 156 explicitly states that null revision arithmetic is a separate dimension and must not be substituted for the public-to-ledger gap calculation. Therefore the equation 456 + 50 − 4 = 502 is not asserted as a reconstruction of the public minimum and has been removed from the current Stage 328 summary text.

The public minimum remains **502**, as established by the public running-minimum source trail. The incident ledger remains **551**. The observed raw difference remains **49**.

## Bridge status unchanged

The Stage 171 carry-forward bridge still sums to 49 from its documented source-based components. The Nov. 12 Bilenke membership question remains closed as indeterminate alongside the Oct. 8 Kyiv case. The bridge is conditional: 49 if Bilenke is already represented in the public 288→292 increment, or 50 if it is not. No victim-level match or unrounded public subtotal establishes which branch applies.

This clarification changes no incident record, source date, revision value, public minimum, ledger total, facility count or inclusion decision. The historical-inclusion register remains at zero active investigations and two closed indeterminate +1 cases.

## Files updated

- Stage 328 checkpoint: removed the unsupported claim that revision categories reconstruct the public subtotal.
- Method-to-ledger reconciliation: made the same distinction explicit.
- Dec. 5 reconciliation note: corrected the same wording.
- README: advanced the resume pointer and clarified the limit of the revision arithmetic.
- Public Method page: linked this precision correction.
- Change log: recorded the clarification.

**Resume point:** final validation, backup, Pages deployment and live-page verification. Do not repeat Stages 289–329.
