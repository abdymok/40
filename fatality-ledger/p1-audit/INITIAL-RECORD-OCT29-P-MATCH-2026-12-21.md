# P1 initial-record P matching — Oct.  29 cohort

Date: 21 December 2026

## Scope

Read-only matching of the five Oct. 29 initial-record rows in the P review inventory to the recovered public snapshots and contemporaneous source records. Stage 43 establishes the Oct. 29 dashboard at 167, the Oct. 30 dashboard at 173, and the exact 148→173 incident composition. The P checkpoint inventory subdivides the sequence into the dated increments below.

## Initial-record matches

| Incident | Initial D | Historical P transition | Initial P matched | Evidence |
|---|---:|---|---:|---|
| Dnipro railway station | 13 | 148→161 | 13 | Hanzha Telegram 32901; Reuters; Stage 43 |
| Chernihiv central drone strike | 2 | 161→163 | 2 | Bryzhynsky Telegram 4420; Chaus/Ukrinform; Interfax; Stage 43 |
| Kremenchuk apartment building | 2 | 163→165 | 2 | Poltava OVA Telegram 35193; Stage 43 |
| Izium public-health institution | 4 | 167→173 | 4 | Project chronology snapshot 2056133993; Stage 43 |
| Kyiv ballistic attack | 1 | 167→173 | 1 | KMVA Telegram 20353; Kyiv Prosecutor; Reuters/Ukrinform; Stage 43 |

**Initial cohort result: D=22; source-backed historical P=22.**

## Subsequent revisions — separate from initial records

| Incident | Revision | P increment | Historical transition | Evidence |
|---|---|---:|---|---|
| Dnipro railway station | 13→14 | +1 | 165→167 | Hanzha 13:55; Interfax 13:55; Ukrinform 14:16 |
| Dnipro railway station | 14→15 | +1 | 167→173 | Hanzha Telegram 32950; Ukrinform Oct. 30; Stage 43 |
| Kremenchuk | 2→3 | +1 | 165→167 | Diakivnych 13:53; Interfax 14:07; Ukrinform 14:18; Poltava police 15:06 |

These revisions add P=3. The five incidents therefore contribute **P=25 through the Oct. 30 snapshot**, exactly matching the Stage 43 composition: Dnipro station 15, Kremenchuk 3, Chernihiv 2, Kyiv 1, and four Izium public-health institution deaths.

## Explicit non-inclusions / unresolved cases

1. **Izium public-health institution, fifth employee death (4→5):** independently confirmed by Interfax, Ukrinform, Suspilne and OHCHR. It was not included in the 167→173 increment, which assigns only four deaths to this incident. Stage 43 and the later checkpoint sequence establish no addition through P=421. Keep its effective date null; do not add it to P retrospectively.
2. **Separate Izium attack, 59-year-old woman:** distinct from the public-health institution strike. Reported Oct. 31 by Ukrainska Pravda, with the regional administration's Oct. 29 casualty roundup as corroboration. Not included in 148→173. Subsequent inclusion in a later P checkpoint is not established by the current evidence; retain null effective date and unresolved status rather than declaring a permanent exclusion.

The two cases are not interchangeable and are not used to explain any unrelated aggregate increment.

## Reconciliation and integrity

- 148→161: Dnipro station +13.
- 161→163: Chernihiv +2.
- 163→165: Kremenchuk +2.
- 165→167: Kremenchuk +1 and Dnipro station +1.
- 167→173: Kyiv +1, Dnipro station +1, Izium public-health institution +4.
- Total across the five initial records and three revisions: P=25.
- The Oct. 29 event date, publication/report times, and Oct. 30 P inclusion date for Kyiv/Izium are kept distinct.
- No canonical incident, revision object, effective date, schema, D/A/P total, public chronology, dashboard, Ladder or Black Square was changed.
- Pinned source ledger remains incidents.json blob da015629f6fa6bcf0eef056696ce48c92d430619.

## Next

Continue with Oct. 30–Nov. 3 initial records. The five late-reported Oct. 30–31 incident records included in the Nov. 5 transition 230→236 contribute six deaths; event dates must remain distinct from the Nov. 5 P inclusion date. Then reconcile the Nov. 1–3 Komyshuvakha and Donetsk cohorts without counting cumulative revisions as additive incident totals.
