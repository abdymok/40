# Derived public inclusion v1.0.4 — operating notes

Date: 2026-12-10

## Purpose and lineage

v1.0.4 is a working continuation of the immutable v1.0.3 review snapshot. It is built on branch `fatality-register-v1.0.4-continuation-2026-12-10` from tag `v1.0.3-review-2026-12-09`. The v1.0.3 tag, release asset, pinned source ledger and earlier derived versions are not changed.

The v1.0.3 pinned baseline remains 241 incidents and 567 documented deaths. The v1.0.4 continuation uses the current main incident ledger at commit `6de9d26f107bd5b7875af2a1ba3e7a7aa8f61c1d`, which contains 244 incidents, 572 documented deaths, 757 source records and 321 revision records.

## Continuation additions

Three incident records absent from v1.0.3 were carried into v1.0.4 from the current main ledger:

- Dec. 8, Vinnytsia civilian-infrastructure facility: 3 deaths.
- Dec. 8, Zaporizhia city attacks: 1 death.
- Dec. 9, Kanivske civilian-car strike: 1 death.

The source records and revision histories are carried forward from the current main ledger. Their accepted incident contributions are included in the working register. The five deaths are provisionally classified as indeterminate in the historical-dashboard-inclusion layer until their incident-specific membership is reconciled to dated dashboard checkpoints. This is not an exclusion and does not reduce the accepted register contribution.

## Measures remain separate

- Final ledger toll: the documented deaths in the versioned working register.
- Accepted incident contribution: the currently accepted contribution under the recorded scope classifications.
- Historical dashboard inclusion: the amount supported as included, excluded, indeterminate or unreconciled in the historical public dashboard sequence.

Do not use the old 471/46 bridge figures as operational totals. Do not turn an aggregate dashboard minimum into incident-level membership without checkpoint evidence. Do not merge indeterminate and unreconciled amounts.

## Current v1.0.4 working totals

- Incidents: 244.
- Documented deaths: 572.
- Accepted incident contribution: 572.
- Historical inclusion: 512 included (500 demonstrable, 12 inferred), 43 explicitly excluded, 12 indeterminate, 5 unreconciled.

The five new deaths are the only change to the historical component totals at this stage: they are held as indeterminate pending checkpoint reconciliation.

## Next work

1. Reconcile the three new records against dated dashboard transitions and public minimum updates.
2. Review all post-v1.0.3 source and revision updates through Dec. 10, including any new records or count changes.
3. Rebuild and validate the v1.0.4 dataset and update this note with each accepted checkpoint.
4. Keep the October, November and December infrastructure archive indexes separate from the fatality register. Those JSONs are archive indexes, not complete monthly exports.
5. Do not connect the data to the Ladder illustration until the data feeds and their scope are explicitly settled.
