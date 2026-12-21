# Revision-level public-minimum review closeout — Dec. 21, 2026

## Scope

This closes the P-membership pass for the 69 non-initial revision rows in the source-pinned 318-row implicit-revision status register. It is a read-only historical audit, not a final schema classification or migration.

The 69 rows partition into the reviewed candidate workstreams:
- 55 ordinary numeric increases;
- ten delayed-death revisions, representing eleven deaths;
- three downward count corrections;
- one same-value source/location correction.

All 69 now have an explicit P disposition, a source-bounded outcome, or an explicit unresolved boundary. No row is assigned a public increment merely because its current incident D exceeds an earlier P quantity.

## Ordinary numeric increases

- All 42 increases with non-null legacy `ledger_effective_at` are matched to the master P attribution map and checkpoint sequence. Legacy effective dates are not treated as automatic P certifications.
- The 14 null-effective-date increases remain classified by the null-date audit: seven interim/superseded updates and seven established historical exclusions, with no separate P addition established.
- Interim cumulative tolls are not added as independent increments when a later checkpoint replaces them. Cumulative cohorts and shared checkpoint contributions are counted once.

## Delayed deaths

Ten revisions represent eleven later deaths. Four deaths have a supported historical P inclusion:
- Dnipro railway station: +1;
- Chernihiv enterprise: +1;
- Nova Vodolaha: +1;
- Dymer: +1.

The three later Lozova market deaths, three later Chornomorsk market deaths, and one later Kherson Korabelny death have no P additions through P=609. They remain outside the public minimum through Dec. 20. The Korabelny man was injured in the Oct. 17 attack and died in hospital on Oct. 18; this newly source-verified timing case is now included in the delayed-death timing crosswalk. Report/death-date uncertainty remains a separate timing issue; no report timestamp is substituted for an unknown death date.

## Downward corrections and same-value correction

- **Kramatorsk bus strike, 33→30:** the Oct. 11 public subtotal recorded P=33 for the bus-strike cohort; later source reconciliation establishes current D=30. The historical P sequence contains no explicit -3 subtraction. Preserve the historical public figure and flag the discrepancy; do not reallocate the three-person difference or subtract by arithmetic.
- **Kharkiv market strike, 3→2:** historical P=3 remains in the Oct. 16 public sequence although current D=2. No explicit -1 dashboard subtraction is evidenced. Preserve the historical checkpoint and flag the discrepancy.
- **Nova Vodolaha, 6→5:** the preliminary six-death report was corrected to five. The later hospital death is a separate delayed-death revision and enters P on Oct. 27. No automatic P decrement is made.
- **Kharkiv 1→1 source/location correction:** no count or P quantity effect.

These are historical P-versus-current-D distinctions, not authorization to rewrite canonical counts or public checkpoints.

## Partial-inclusion boundary through P=609

The nine-record follow-up is now complete. Eight incidents retain 14 deaths outside P through Dec. 20; Nova Vodolaha is fully included. The full 421→609 transition inventory contains 91 rows; 88 additive rows sum exactly +188. The withdrawn 495→499 +4, the 525→537 +12 component subtotal and the 525→557 +32 aggregate summary are excluded from the sum. The sole unmatched additive +1 at 517→518 is a separately described Dec. 7 Sloviansk death, unrelated to the candidate incidents. No candidate incident ID appears in any additive transition.

See:
- `PARTIAL-INCLUSION-CARRYFORWARD-421-609-2026-12-21.md`
- `PARTIAL-INCLUSION-CARRYFORWARD-421-609-2026-12-21.csv`
- `PARTIAL-INCLUSION-CROSSWALK-2026-12-21.csv`

## Still open; not part of this closeout

1. The 32 initial-record candidates with null legacy effective dates remain a separate source/date review. The source content of all 249 structurally inventoried initial records has not been comprehensively re-audited.
2. The Oct. 8 Kyiv morning death and Nov. 12 Bilenke remain formally indeterminate in the null-date membership review. Preserve both null dates.
3. The early Oct. 14–16 subtotal anomalies, the 121→123 scope/method change and Chabany temporary inclusion/removal remain separately documented. No public correction is authorized.
4. Final semantic `revision_kind` assignments, schema migration, canonical changes and downstream publication remain separate approval gates.

## Safety boundary

No canonical `incidents.json`, schema, revision object, `ledger_effective_at`, D/A/P total, export, chronology, dashboard, Ladder or Black Square output was changed. This report and the companion status register are audit artifacts only. PR #382 remains unmerged; do not merge or publish without explicit user approval.
