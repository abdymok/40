# Stage 186 checkpoint — correct the master facility inventory

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Count reconciliation

A review of the master methodology list exposed an inconsistency in the interim facility count used in Stages 178–185.

The master list stood at 156 grouped entries before the Puri Chveni identification. The earlier 154 figure came from a stale subsection count and did not represent the full working inventory.

Puri Chveni was not present in:
- the earlier 76-entry baseline in `method/index.html`
- the 97 linked entries previously listed in the methodology

The Nov. 20 restaurant site was therefore a genuinely additional grouped entry. The corrected current total is **157 grouped entries**.

## Corrections made

- Updated `FACILITY-AUDIT-2026-12-04.md` to state 157 as the current total and explain the 156-to-157 addition.
- Added Puri Chveni restaurant and its parking area at 17a Myru Avenue, Kryvyi Rih, to the methodology working list.
- Updated the methodology count from 156 to 157 and from 97 to 98 linked items.
- Preserved the 17 entries already in the 76-entry baseline and updated subsequent additions from 80 to 81.
- Added correction notes to Stages 178–185 so their stale 153/154 figures are not mistaken for the master total.
- Updated the README resume point.

No facility groups were otherwise added or removed. The Puri Chveni addition changes only the facility inventory. It does not change incident records, casualty totals, public minimum, revision history, effective dates or CSV totals.

## Resume point

The current facility inventory is 157 grouped entries. Continue with the remaining unresolved site-identity and overlap cases. Keep the two open historical-inclusion questions separate from facility grouping and do not use facility counts to adjust the fatality ledger.
