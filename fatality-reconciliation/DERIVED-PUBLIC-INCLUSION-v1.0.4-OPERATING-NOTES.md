# Derived public inclusion v1.0.4 — operating notes

Date: 2026-12-10

## Purpose and lineage

v1.0.4 is a working continuation of the immutable v1.0.3 review snapshot. It is built on branch `fatality-register-v1.0.4-continuation-2026-12-10` from tag `v1.0.3-review-2026-12-09`. The v1.0.3 tag, release asset, pinned source ledger and earlier derived versions are not changed.

The v1.0.3 pinned baseline remains 241 incidents and 567 documented deaths. The v1.0.4 continuation uses the current main snapshot at commit `7c203c560df306703fe02cc238073c09915a0149`, which contains 244 incidents, 572 documented deaths, 757 source records and 321 revision records.

## Continuation additions

Three incident records absent from v1.0.3 were carried into v1.0.4 from the current main ledger:

- Dec. 8, Vinnytsia civilian-infrastructure facility: 3 deaths.
- Dec. 8, Zaporizhia city attacks: 1 death.
- Dec. 9, Kanivske civilian-car strike: 1 death.

The source records and revision histories are carried forward from the current main ledger. Their accepted incident contributions are included in the working register. The three additions are also reconciled to the dated public-minimum progression: Vinnytsia +3 from 518 to 521, Zaporizhia city +1 from 521 to 522, and Kanivske +1 from 522 to 523. The first step is documented in the source-update register. The later two steps are documented in the Dec. 9 method-page and chronology commit history. All five are classified as demonstrably included.

## Measures remain separate

- Final ledger toll: the documented deaths in the versioned working register.
- Accepted incident contribution: the currently accepted contribution under the recorded scope classifications.
- Historical dashboard inclusion: the amount supported as included, excluded, indeterminate or unreconciled in the historical public dashboard sequence.

Do not use the old 471/46 bridge figures as operational totals. Do not turn an aggregate dashboard minimum into incident-level membership without checkpoint evidence. Do not merge indeterminate and unreconciled amounts.

## Current v1.0.4 working totals

- Main-ledger continuation snapshot: 244 incidents, 572 documented deaths, 757 sources and 321 revisions.
- Current v1.0.4 working register: 245 incidents, 573 documented deaths, 760 sources and 322 revisions.
- Accepted incident contribution: 573.
- Historical inclusion: 517 included (505 demonstrable, 12 inferred), 43 explicitly excluded, 8 indeterminate, 5 unreconciled.

Five new deaths are reconciled to the public-minimum sequence: Vinnytsia +3 (518→521), Zaporizhia city +1 (521→522) and Kanivske +1 (522→523). A further Dec. 9 Chernihiv shopping-centre death was reported by the city administration at 22:23 and is accepted in the working register. Its membership in the public dashboard is not yet established, so it is held as indeterminate rather than excluded.

## Checkpoint status — Dec. 10

1. Reconciled the three additions from the current main ledger against the public-minimum sequence: Vinnytsia +3 (518→521), Zaporizhia city +1 (521→522), and Kanivske +1 (522→523). Each is supported by incident-level source evidence and the cited commit or method-page checkpoint.
2. Reviewed the post-v1.0.3 additions through the Dec. 9 reporting window. The Chernihiv shopping-centre death is supported by the city administration and corroborating reports. It is accepted in the working register, but remains indeterminate for historical dashboard inclusion because no later dashboard checkpoint has yet been reconciled.
3. The v1.0.4 semantic validator passes: 245 incidents, 573 documented deaths, 573 accepted contributions, 760 source records and 322 revisions. The four additions preserve all 241 v1.0.3 baseline incident records without changes.
4. The reconciled public minimum is at least 523 through Dec. 9. The Chernihiv death is not added to that historical dashboard figure without evidence of its inclusion.
5. Keep the October, November and December infrastructure archive indexes separate from the fatality register. They are archive indexes, not complete monthly exports. Ladder integration must preserve the distinction between infrastructure chronology records and fatality contributions.
