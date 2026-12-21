# Master P attribution crosswalk for 42 legacy-dated ordinary increases — 21 December 2026

**Source pin:** `40` commit `2a8a1b427df3280851151e0baef2b522c933884c`; `incidents.json` blob `da015629f6fa6bcf0eef056696ce48c92d430619`. The crosswalk covers all 42 implicit ordinary numeric increases with non-null legacy `ledger_effective_at`, after separating nine delayed-death revisions (ten deaths).

## What this crosswalk establishes

All 42 rows now have a source/checkpoint attribution group or an explicit zero-P/reallocation treatment. The P quantity is **not necessarily equal to the revision delta**. It may represent a cumulative final toll that replaces earlier interim values, a shared checkpoint contribution, or a previously counted residual.

## Main cumulative/replacement cases

- **Pryluky:** Oct. 11 selected subtotal carries final toll 22; earlier 14/16/18/19/20 reports are interim, not five separate P cohorts.
- **Kramatorsk bus strike:** Oct. 11 public snapshot carries 33, while later City Council/police evidence establishes final D=30. Preserve the historical P=33 and the three-death discrepancy; do not reallocate the difference arithmetically.
- **Lutsk:** the 85→89 checkpoint describes four Lutsk deaths plus one Desniansky death, five distinct additions against displayed +4. The later 90→92 step adds two further Lutsk deaths.
- **Sloviansk high-rise:** 105→116 includes the final nine-death toll, not just the 6→9 revision delta.
- **Dnipro railway station / Chernihiv / Kremenchuk:** 148→167 is fully allocated as Dnipro 14 + Chernihiv 2 + Kremenchuk 3 = 19. The two Chernihiv deaths are the 161→163 initial-record contribution documented in Stage 28; they were outside the 42-row revision-only crosswalk, not unassigned in the checkpoint.
- **Komyshuvakha:** 14 revisions map to 72 total P deaths. Three interim tolls (18→24, 31→33, 43→50) were not separately added; replacement checkpoints carry the combined increments.
- **Dymer:** 2 initial deaths were already in 374→379; revisions 2→7 contribute +5 in 379→391, 7→11 contribute +4 in 391→395, and delayed 11→12 contributes +1 in 407→408.
- **Kharkiv bus station:** interim 3 was superseded by final 6; P includes six once in 427→484, not three plus six.
- **Zaporizhia Dniprovsky building:** initial 2, then +2 in 484→493; the fifth death is reallocated from a citywide residual (P=0).
- **Kyiv Oasis:** the full incident contribution is four (initial three plus fourth death), not three plus four.

## Checkpoint-level caveats

- Oct. 14 82→92: ten published additions versus nine distinct deaths, a +1 subtotal overstatement. Stage 124 shows it carried into ≈148 and no subtraction in 148→421 or 421→427.
- Oct. 16 95→98: three deaths entered the subtotal, while the final Kharkiv market incident toll is two; no -1 dashboard subtraction is recorded. This is a second +1 historical overstatement, also carried into ≈148 and with no subtraction through 421/427.
- Oct. 29 148→167: fully reconciled as 13 initial Dnipro +2 Chernihiv +2 initial Kremenchuk +1 later Kremenchuk +1 later Dnipro =19. The two Chernihiv girls are the previously unassigned initial-record contribution.
- Nov. 4 Komyshuvakha 212→218 checkpoint timestamp (11:38) precedes the recovered 11:52 report for toll 37.
- Nov. 26 Sloviansk 2→5: legacy effective date Nov. 26; recovered public sequence 430→433 appears in the Nov. 27 method-page update.
- Mixed checkpoints are not fully attributable to one incident; the CSV preserves the shared checkpoint and each incident's quantity allocation without assigning the residual to a named incident.

## Counting rule

Do not sum `P_quantity_allocated` down the CSV without grouping by `P_allocation_group`. Some rows carry a full cumulative toll, others an incremental contribution, and some are zero-P reallocation/interim revisions. The group ID and note specify the unit. Initial records may contribute to a P cohort even though this file contains only the 42 later revisions.

## Safety

This is a source/checkpoint crosswalk, not a migration. No canonical incident/revision, legacy effective date, P checkpoint, schema, export, dashboard, Ladder or Black Square changed.


**121→123 correction:** PR #374 attributes the +2 to the two deaths in the Oct. 22 Zaporizhia private-house missile strike; the third victim was reported after the dashboard commit and is excluded from P.
