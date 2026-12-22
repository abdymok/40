# Delayed-death timing audit — 21 December 2026

**Status:** Read-only, source-by-source review of ten candidate delayed-death revisions (eleven deaths) across seven incidents in the pinned 318-row implicit-revision inventory. This is not a v2 migration file and does not assign final revision kinds.

## Finding

All ten revisions are supported as later deaths among people injured in the original incident. The source material establishes first-reporting dates/times and the count increments, but does not consistently establish the actual date of death or injury date. Those unknowns remain blank in the crosswalk; the report date is not substituted for the death date.

| Incident | Revision increment | First report established | Legacy effective date | Historical P treatment |
|---|---:|---|---|---|
| Lozova market | +1, +1, +1 | Oct. 23, Oct. 24, Oct. 25 | null for all three | All three later deaths excluded from 148 / 421 carry-forward |
| Dnipro railway station | +1 | Oct. 30, 05:17 official post | Oct. 30 | Included in 167→173 |
| Chornomorsk market | +2, +1 | By 14:29; then 18:37 official update, Nov. 11 | null for both | All three later deaths excluded from 421 |
| Chernihiv enterprises | +1 | Nov. 17, 09:11 official post | Nov. 17 | Included in running minimum on Nov. 17 |
| Nova Vodolaha | +1 | Oct. 26, 17:22 Ukrinform | Exact date not stated | Included Oct. 27 |
| Dymer | +1 | Nov. 24, 08:23 official post / UP | Nov. 24 | Included Nov. 24 |\n| Kherson Korabelny | +1 | Oct. 18, 20:12 (MOST report citing city administration head) | Oct. 18 death; Oct. 17 injury | Excluded from P=148 and P=421 carry-forward; no allocation through P=609 |

## Source review notes

- **Lozova:** Interfax's Oct. 23 report confirms a third victim died in hospital. Suspilne's Oct. 24 report and Ukrinform's Oct. 25 report support the fourth and fifth deaths. The fifth death is distinct from the Oct. 24 warehouse incident. Local final toll five is not the OHCHR verified count of four; that discrepancy remains separately documented and does not alter the timing review.
- **Dnipro:** Hanzha's Oct. 30 official Telegram update and Ukrinform confirm the 40-year-old man died in hospital, taking the toll 14→15. The historical 167→173 bridge explicitly includes this +1.
- **Chornomorsk:** Suspilne's chronology records one death initially, three by 14:29 after two hospital deaths, and four by 18:37. Kiper's 18:37 official update confirms the fourth. The three later hospital deaths are excluded from the historical 421 public subtotal.
- **Chernihiv:** The City Council's 09:30 Nov. 17 bulletin says two men died at the scene and a third died in hospital; Ukrainska Pravda at 09:40 independently confirms the hospital death. The third death entered the running minimum on Nov. 17.
- **Nova Vodolaha:** Ukrinform at 17:22 on Oct. 26 reports that 12-year-old Artem Koval died in a Kyiv hospital after injuries from the Oct. 19 park strike; OHCHR's October report independently confirms six civilians killed. The +1 entered P on Oct. 27. The actual death date is not stated in the accessible report and remains null.
- **Dymer:** Tkachenko's official post and Ukrainska Pravda at 08:23 on Nov. 24 confirm that a 79-year-old woman rescued alive at 03:28 on Nov. 23 died in hospital on Nov. 24. The 11→12 increment entered P on Nov. 24.\n- **Kherson Korabelny:** MOST at 20:12 on Oct. 18, citing city administration head Yaroslav Shanko, confirms that a 58-year-old man injured in the Oct. 17 airstrike died in hospital on Oct. 18. The death date and injury date are established; the death is absent from the 148→421 and 421→609 P bridges, so its P contribution remains zero through P=609.

## Timestamp integrity warning

The source inventory stores Lozova's Oct. 23 Interfax timestamp as `09:58+02:00` and the Oct. 25 Ukrinform timestamp as `07:47+03:00`. Kyiv's 2026 daylight-saving transition occurred on Oct. 25 at 04:00 local time (UTC+3 to UTC+2). Thus both stored offsets appear inconsistent with Kyiv local time for their respective dates. The article pages display clock times without an explicit timezone. Preserve the original source strings and stored values for now; do not normalize or rewrite either timestamp until the source timezone is established. A separate mismatch also remains for Chornomorsk REV-002: the ledger says `recorded_at=14:06`, while the recovered Suspilne chronology says the three-death status was known by 14:29. The original official post that might establish an earlier 14:06 report has not yet been recovered. Do not silently move the revision timestamp.

## Timestamp integrity warning — additional mismatch

Chornomorsk REV-002 is stored as recorded at 14:06 on Nov. 11, but the recovered Suspilne article states that the toll had reached three by 14:29. This is not necessarily a contradiction if an earlier official post exists, but the exact contemporaneous source has not been recovered. The original official OVA/Kiper update should be located before treating 14:06 as verified.

## Mapping to v2

The crosswalk records:
- event date from the parent incident;
- known first-report timestamp/date;
- quantity in each later-death cohort;
- actual death date and injury date as null where the evidence does not establish them;
- the legacy `ledger_effective_at` exactly as stored, without treating it as a new v2 `accepted_effective_at`;
- historical P treatment as a separately evidenced decision.

The revision's `recorded_at` is not silently relabelled `ledger_recorded_at`. That semantic mapping needs a separate source/history review.

The current ten-revision list represents eleven deaths across seven incidents: three Lozova, one Dnipro, three Chornomorsk, one Chernihiv, one Nova Vodolaha, one Dymer and one Kherson Korabelny.

## Source references

- Interfax-Ukraine, Lozova third death, 23 Oct: https://en.interfax.com.ua/news/general/1225020-amp.html
- Suspilne, Chornomorsk sequence: https://suspilne.media/odesa/1450321-pisla-udaru-rf-po-rinku-v-cornomorsku-v-likarni-pomerli-se-dvoe-ludej/
- Ukrinform, Dnipro 15th death, 30 Oct: https://www.ukrinform.ua/rubric-regions/4179589-u-dnipri-kilkist-zagiblih-cerez-udar-rf-po-zaliznicnomu-vokzalu-zrosla-do-15.html
- Chernihiv City Council, 17 Nov: https://chernigiv-rada.gov.ua/news/id-172754
- Ukrainska Pravda, Chernihiv third death, 17 Nov: https://www.pravda.com.ua/eng/news/2026/11/17/8063213/
- Kyiv 2026 DST transition: https://www.timeanddate.com/time/change/ukraine/kyiv?year=2026

## Safety

Read-only audit only. No canonical incident, revision, effective-date, source, schema, public-minimum, dashboard, Ladder or Black Square data changed.


## Revision-list reconciliation — 22 December 2026

The pinned crosswalk now contains ten delayed-death revision rows representing eleven deaths across seven incidents. The additional row is Kherson Korabelny REV-002: one man injured on 17 October died on 18 October; the first report is 18 October 20:12; P contribution remains zero through P=609. This row is included in the 318-row proposed revision-kind map as a delayed_death proposal. The proposal remains PROPOSED_NOT_APPROVED.
