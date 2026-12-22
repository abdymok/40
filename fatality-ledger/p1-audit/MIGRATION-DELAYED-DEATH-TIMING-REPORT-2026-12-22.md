# Migration delayed-death timing report — 22 December 2026

Status: prepared, read-only, independent review pending. This report reconciles the delayed-death crosswalk to the source-by-source timing audit and the proposed revision-kind map. It preserves unknown dates and distinguishes event, injury, death, first-report and ledger-recording times.

## 1. Pinned inputs

Migration-contract source commit: `813c45758ad3189427a41ec732064dcecc67ecba`.

| Input | Git blob ID |
|---|---|
| `DELAYED-DEATH-TIMING-AUDIT-2026-12-21.md` (reconciled) | 24f60fd00787cec8787cc65230047f03178cca97 |
| `DELAYED-DEATH-TIMING-CROSSWALK-2026-12-21.csv` | `36c0a35f382205b564c7f2f143b551ce68e8f7b7` |
| `P-RICHKY-DELAYED-DEATH-TIMING-2026-12-21.md` | `48abe451872eb7719b948d43736d622abf22256b` |
| `P-RICHKY-DELAYED-DEATH-CROSSWALK-2026-12-21.csv` | `11b6415e4b2a3398efa535083063d387b350352e` |

## 2. Reconciled cohort inventory

The crosswalk contains ten delayed-death revisions across seven incidents, representing eleven deaths:

| Incident | Revisions | Death cohort | Historical P treatment |
|---|---:|---:|---|
| Lozova market | 3 | 3 | All three later deaths excluded from 148/421 carry-forward |
| Dnipro railway station | 1 | 1 | Included in 167→173 |
| Chornomorsk market | 2 | 3 | All three later hospital deaths excluded from P=421 |
| Chernihiv enterprises | 1 | 1 | Included in running minimum on 17 Nov |
| Nova Vodolaha | 1 | 1 | Included on 27 Oct |
| Dymer | 1 | 1 | Included on 24 Nov |
| Kherson Korabelny | 1 | 1 | Excluded from P=148 and P=421 carry-forward; no allocation through P=609 |
| **Total** | **10** | **11** | P treatment is separately evidenced |

The 10 proposed `delayed_death` revision kinds in the 318-row proposed map correspond to these ten revisions. The map remains PROPOSED_NOT_APPROVED; no canonical revision type was changed.

## 3. Death-date and injury-date evidence

Only two of the ten crosswalk rows have an established actual death date:
- Dymer REV-009: death on 24 November; injury date not separately established.
- Kherson Korabelny REV-002: injury on 17 October; death on 18 October.

The other eight rows retain blank death_date and injury_date because the accessible source material establishes the later death and first-report timing but not the actual death or injury date. The report timestamp is not substituted for either date. Four rows have a legacy ledger_effective_at value; those values are preserved exactly as legacy data and are not automatically mapped to a new v2 accepted_effective_at.

## 4. Source and timestamp exceptions

The following timing issues remain explicit:

1. Lozova REV-002: Interfax page displays 23 October 09:58, while the stored source timestamp has +02:00; Kyiv was on UTC+3 on that date. Preserve the source string and stored offset pending source-timezone verification.
2. Lozova REV-004: Ukrinform page displays 25 October 07:47, while the stored source timestamp has +03:00; Kyiv had returned to UTC+2 by then. Do not normalize without establishing the source timezone.
3. Chornomorsk REV-002: legacy recorded_at is 14:06, while the recovered Suspilne chronology says the three-death status was known by 14:29. The earlier official post has not been recovered; do not silently move recorded_at.
4. Nova Vodolaha: source confirms a 12-year-old boy died in hospital and that the update was reported on 26 October at 17:22; the actual death date is not stated.
5. Dnipro and Chornomorsk: sources confirm the later hospital deaths but do not establish individual death dates.

The audit retains original source strings and legacy timestamps. It does not rewrite recorded_at, ledger_effective_at, death_date or injury_date.

## 5. Incident-level treatment

- Lozova: three later hospital deaths; all excluded from P=148 and P=421 carry-forward.
- Dnipro: one later hospital death; included in 167→173.
- Chornomorsk: three later hospital deaths; excluded from P=421.
- Chernihiv: one later hospital death; included in the running minimum on 17 November.
- Nova Vodolaha: one later hospital death; included on 27 October. The exact death date remains unknown.
- Dymer: one later hospital death; death date 24 November; included on 24 November.
- Kherson Korabelny: one later hospital death; injury date 17 October and death date 18 October; no named P allocation in the 148→421, 421→609 or later itemized bridge. It remains outside P through 609.

## 6. D/A/P and migration boundary

The 11 delayed deaths remain documented in D. Historical P treatment varies by incident and is not inferred from the delayed-death kind. A is not calculated in this report. Unknown actual death/injury dates remain blank; the first-report timestamp and legacy ledger_effective_at are separate fields. No accepted_effective_at is created by this report.

This report is timing and P-treatment reconciliation only. It does not approve the proposed revision-kind map, alter canonical incident/revision records, complete the remaining migration reports, run a migration dry-run or authorize production changes. Independent review remains pending.
