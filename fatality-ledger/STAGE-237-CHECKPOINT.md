# Stage 237 checkpoint — current null-revision and historical-gap reconciliation

**Date:** Dec. 4, 2026  
**Repository:** `abdymok/40`  
**Branch:** `main`  
**Previous checkpoint:** [Stage 236](STAGE-236-CHECKPOINT.md)

## Scope

Reconcile the current null `ledger_effective_at` inventory against the incident JSON, bring the README and reconciliation notes into line with Stage 227's Horodnia decision, and update the current resume point. This is a documentation and classification audit. It does not alter incident tolls, the public minimum or the 49-death comparison.

## Verified inventory

Direct enumeration of `incidents.json` confirms:

- 228 incident records.
- 303 revision entries.
- 246 revisions with a dated `ledger_effective_at`.
- 57 revisions with a null `ledger_effective_at`.
- The 57 null entries comprise:
  - 36 established historical exclusions.
  - 10 interim or superseded toll revisions.
  - 2 downward corrections.
  - 8 event-date corrections.
  - 1 unresolved historical-inclusion question: Kyiv, Oct. 8.
- The numeric revision deltas across the null entries sum to +95. This is revision arithmetic, not an additional-death count and must not be added to the public minimum.

The Horodnia Nov. 25 sawmill death is among the established exclusions. Stage 227's dated sequence establishes that it was absent from the Nov. 27 public minimum of 435 and its later additive carry-forward. Its null effective date is not unresolved.

The Nov. 12 Bilenke fatality remains a separately sourced ledger-only exclusion. The one unresolved queue item is the Oct. 8 Kyiv morning death. Stage 229 establishes its identity as a separate morning fatality and that the 10:52 citywide row repeats the 10:38 report, but the rounded Oct. 11 ≈80 snapshot cannot distinguish whether the selected subtotal was 82 or 83.

## Conditional bridge

The conditional bridge remains +49 against the observed difference of 549 ledger deaths minus 500 public deaths. Stage 227 moves the Horodnia +1 from unresolved inclusion to established exclusion without changing the bridge arithmetic. The Oct. 8 Kyiv +1 remains the sole unresolved historical-membership question. The bridge is a conditional accounting test, not a one-to-one case list. No balancing adjustment is authorized.

## October 22 cohort

The Oct. 22 cohort is closed: five incident records, 11 final documented deaths. Six deaths have dated public-minimum inclusion and five are established exclusions. Stage 206 confirms the Kramatorsk overnight event date as Oct. 22. No further work is pending for this cohort absent new evidence.

## Files updated

- `fatality-ledger/README.md`: corrected the null-revision breakdown and current historical-inclusion status.
- `fatality-ledger/METHOD-TO-LEDGER-RECONCILIATION.md`: reclassified Horodnia as an established exclusion and retained the 49-death conditional bridge.
- `fatality-ledger/RECONCILIATION-2026-12-04.md`: updated the current resume pointer to Stage 237 and recorded the Oct. 22 closeout boundary.
- `method/index.html`: added links to the latest historical-inclusion checkpoints and this audit.

No incident, source, revision, public-minimum, daily-total or facility count changed.

## Resume point

Continue only with new evidence that could resolve the Oct. 8 Kyiv subtotal membership or materially test the conditional gap assumptions. Keep the Sloviansk taxi-driver candidate uncounted without a date/identity link. The one-source incident queue and the current facility-overlap pass are closed. Do not repeat the Oct. 22 cohort review, completed source recoveries, or the 80→148 and 148→421 arithmetic.
