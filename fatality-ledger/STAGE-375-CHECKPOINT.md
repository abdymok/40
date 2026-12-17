# Stage 375 checkpoint — public-minimum chronology crosswalk

Date: Dec. 17, 2026  
Branch: `dec17-public-minimum-crosswalk`  
Base: `main` after the Richky correction (`dc9fdb7aada0d9acbd295c6711d6b60132d66d1a`)

## Reconciliation

- Provisional public minimum through Dec. 16: **≥582**.
- Incident-level dated public-minimum contributions: **531**, across **240 canonical incident records**.
- Aggregate accounting residual: **51** (582 − 531).
- The 51 is **not** 51 individually identified deaths or 51 new incidents. It remains unallocated unless evidence supports specific incident-level attribution.
- All 240 incident-level contributors now have at least one chronology anchor and a canonical incident ID in the crosswalk.
- Aggregate chronology reports can support multiple distinct incident records. Their headline totals are not counted again.

## Chronology additions and repairs

Ten previously missing fatality entries were added to the October and November chronology archives:
- Oct. 22: Lozova central market; Zaporizhia strike.
- Oct. 23: Chernihiv enterprise strike; Dnipro attack.
- Oct. 26: Yasnohirka strikes.
- Oct. 29: Kyiv Dniprovskyi district fatality.
- Oct. 30: Sloviansk attacks.
- Nov. 2: Kramatorsk FPV attack; Sloviansk guided-bomb attack.
- Nov. 13: Zaporizhia rescue-worker fatality.

The existing Oct. 7 Desniansky entry was linked. Additional incident IDs were linked to existing regional aggregate entries for Dnipro (Nov. 8 and 10) and Sloviansk (Nov. 16). The Dec. 1 Kyiv crosswalk was corrected to the current five-death canonical record; earlier four-death updates are retained as superseded reports, not separate incidents.

## Files

- `fatality-ledger/chronology-crosswalk-2026-12-17.json`: refreshed chronology-to-ledger links and current canonical metadata.
- `fatality-ledger/public-minimum-bridge-2026-12-17.csv`: 240 incident-contribution rows plus one aggregate-residual row.
- `articles/critical-infrastructure-archive-2026-10.html` and `...-2026-11.html`: ten omitted fatality entries added.
- `fatality-ledger/README.md`, `RESUME-HERE.md`, `method/index.html`, `articles/changes.html`: current crosswalk and residual described consistently.

## Checks performed before CI

- Canonical ledger: 266 records / 632 documented deaths / 805 sources / 347 revisions.
- Incident-level bridge: 240 rows / 531 contributions.
- Aggregate residual: 51.
- Total public minimum: 582.
- Every positive incident-level contributor has a chronology entry and current canonical record.
- The Fastiv Dec. 3 fatality remains explicitly unmatched because no current canonical record exists and its exact settlement/civilian status remain unresolved; it is not part of the public minimum.
- The unsupported Dec. 1 Kyiv four-death record reference was replaced with the five-death canonical incident; no duplicate incident was created.

## Validation required

```bash
python3 scripts/check_chronology.py
python3 scripts/validate_fatality_ledger.py
python3 scripts/export_fatality_ledger.py --check
```

Review the ten new entries for chronology placement and unique anchors; confirm all 240 bridge rows have chronology IDs; verify 531 + 51 = 582; confirm the 51 residual remains unallocated; then check GitHub Actions, GitLab backup and Pages deployment before merging.
