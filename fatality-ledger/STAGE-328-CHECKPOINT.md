# Stage 328 checkpoint — independent 49-death bridge test and closeout

**Date:** Dec. 5, 2026  
**Repository:** abdymok/40  
**Previous checkpoint:** [Stage 327](STAGE-327-CHECKPOINT.md)  
**Workstream:** Independent bridge test, historical-inclusion closeout and final reconciliation status

## Current totals

- Public provisional minimum: **502** through Dec. 4.
- Incident ledger: **229 records, 726 sources, 551 final documented deaths**.
- Raw difference: **49**.
- Facility working inventory: **157 grouped entries**.
- No incident toll, public minimum, ledger total or facility count changed in this stage.

## Independent revision-history test

The current incident data contain **306 revision entries**: **247** with a non-null ledger-effective date and **59** with a null ledger-effective date. The 59 null entries comprise **51 numeric fatality revisions** and **eight event-date revisions** that do not change a death count.

The 51 numeric null-effective revisions were checked against the incident records and grouped as follows:

| Revision class | Entries | Net deaths |
|---|---:|---:|
| Established historical exclusions | 35 | +47 |
| Interim or superseded toll revisions | 12 | +50 |
| Downward corrections | 2 | −4 |
| Historical-subtotal membership closed as indeterminate | 2 | +2 |
| **Total numeric null-effective revisions** | **51** | **+95** |

The numeric revisions with effective dates contribute a net **+456**. The full ledger is 456 + 95 = **551**. The numeric revisions with effective dates contribute a net **+456**. The full ledger is 456 + 95 = **551**. This independently checks the ledger's internal revision arithmetic. It does **not** independently reconstruct the public subtotal of 502. Null-effective interim/superseded revisions and downward corrections cannot simply be treated as additions to the public running minimum. Stage 156 explicitly warns that null revision arithmetic is separate from the public-to-ledger gap calculation. The 47 established-exclusion revisions plus two indeterminate +1 cases sum to **49**, matching the raw difference arithmetically but not proving the public membership of either indeterminate case. The 47 established-exclusion revisions plus two indeterminate +1 cases sum to **49**, matching the raw difference arithmetically but not proving the public membership of either indeterminate case.

## Independent carry-forward bridge test

The Stage 171 carry-forward components were checked against their source records and the subsequent checkpoints:

| Component | Net effect |
|---|---:|
| Previously established historical exclusions (25 revisions) | +32 |
| Oct. 8 Bilenke and Kramatorsk evening-car exclusions | +5 |
| Seven further pre-Oct. 12 exclusions | +9 |
| Horodnia Nov. 25 death | +1 |
| Kyiv Oct. 8 morning death, closed indeterminate | +1 |
| Chabany deaths present in public subtotal but absent from incident ledger | −3 |
| Kramatorsk bus-strike public subtotal overstatement | −3 |
| Oct. 14 public subtotal overstatement | −1 |
| Oct. 16 Kharkiv market public subtotal overstatement | −1 |
| Nov. 27–Dec. 3 widening | +9 |
| **Conditional bridge** | **+49** |

The +9 is the period-to-period widening and the −8 corrects earlier public-only or overstated components. These terms form a separate carry-forward decomposition. They must not be added again to the revision-class arithmetic above.

The Nov. 12 Bilenke death added in Stage 200 is not separately represented in the Stage 171 component list. The underlying reports do not establish whether it was already represented in the public 288→292 increment. If it was included, the Stage 171 bridge remains 49. If it was not, the conditional bridge is 50 and leaves a −1 residual. Suspilne's Nov. 12 report distinguishes the prosecutor's earlier account of two deaths in Kramatorsk and one in Bilenke from the city administration's later four-death Kramatorsk update. The National Police's Nov. 13 24-hour report gives three in Kramatorsk and one in Bilenke. No victim-level match or unrounded public subtotal resolves the difference.

**Disposition:** close the Nov. 12 Bilenke public-membership question as indeterminate, not as a confirmed exclusion or inclusion. Keep its ledger_effective_at null. Together with the Oct. 8 Kyiv morning death, there are now **zero active investigations and two closed indeterminate +1 cases**. No incident toll, public minimum, ledger total or bridge adjustment is changed. The raw difference remains 49. The 49-death bridge is independently tested and documented as conditional, not a 49-person list of omissions. Reopen only if direct victim-level matching, an explicit official reconciliation or an unrounded public subtotal is recovered.

## Other workstreams closed

- **71-record source-date audit:** all 71 null source records were reviewed once. Sixty-three publication dates were recovered. Eight remain null because the linked source identity does not match the contemporaneous report. No date was inferred to complete the count.
- **Oct. 8 historical inclusion:** formally closed as indeterminate in Stage 325. No addition or subtraction.
- **DTEK Odesa facility overlap:** formally closed at the evidence limit in Stage 326. No duplicate group established. The facility inventory remains 157.
- **Nov. 12 Bilenke membership:** formally closed as indeterminate in this stage. No addition or subtraction.

## Final inventory

- Incident records / source records / final documented deaths: **229 / 726 / 551**.
- Revision entries: **306** (247 dated, 59 null).
- Public minimum / raw difference: **502 / 49**.
- Active historical-inclusion investigations: **0**.
- Closed indeterminate historical-inclusion cases: **2** (Oct. 8 Kyiv, Nov. 12 Bilenke), each +1.
- Undated source publication dates remaining: **8**, all identity-mismatch cases retained explicitly.
- Facility groups: **157**.

## Final validation and deployment

Stage 327's fatality-ledger validation, chronology validation and backup all passed. Stage 327's Pages build and deployment workflow also reported success, although the first public web retrieval still returned an older Method-page snapshot. Recheck the live Method page after the Stage 328 deployment and report the public result separately from repository merge and workflow success.

**Resume point:** final validation, backup, Pages deployment and live-page verification for Stage 328. Do not repeat Stages 289–327.
