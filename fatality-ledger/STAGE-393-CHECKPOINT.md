# Stage 393 — Step 1 fatality crosswalk and Step 2 data corrections

Date: 23 December 2026
Branch: `clarify-kyiv-dec23-casualty-timeline-2026-12-23`

## Canonical fatality ledger

The ledger now contains **299 incident records, 682 documented deaths, 885 source records and 384 revisions**. The Step 1 crosswalk is applied without reopening any of its eleven decisions.

- Six release-only incidents are added: Dec. 7 Sloviansk (one death, retained for source checking); Dec. 21 Bilenke (two); Dec. 21 Nikopol district (one); Dec. 22 Ukrainske community (two); Dec. 22 Zaporizhia (six-death aggregate, unresolved); and Dec. 22 Sloviansk municipal worker (one).
- Bohdanivka and Kyiv are merged with the two existing Dec. 22 PR records, not double-counted. Canonical IDs are `UA-DNE-BOHDANIVKA-2026-12-22-ATTACK-ONE-KILLED` and `UA-KYI-KYIV-SVIATOSHYNSKY-2026-12-22-BALLISTIC-STRIKE`. Both remain unresolved as to civilian status and are excluded from any public civilian minimum pending affirmative evidence.
- The Dec. 21 Sloviansk utility-worker toll is revised from two to three. The later city-administration update and National Police report support three; the earlier two-death report remains in the source history and is not counted separately.
- The Dec. 22 Zaporizhia report remains one six-death aggregate with unresolved victim-level status. The separately identified 55-year-old woman is not added as a seventh death without evidence that she is outside the six.
- The Dec. 7 Sloviansk death remains a check record because the original official post has not been recovered.
- No Dec. 20 five-death Zaporizhia report is substantiated. The Dec. 20 release entry is the one death of Artur Avagyan; the six-death aggregate belongs to Dec. 22.

The previous PR claim of **≥618 through Dec. 22** is withdrawn. The Dec. 22 public minimum is not asserted in this checkpoint; a separate membership and overlap reconciliation is required before publishing a replacement. The earlier **≥616 through Dec. 21** figure is retained only as the prior published baseline, not as a newly recalculated figure. Injuries are excluded.

## Physical-damage corrections

- The four uploaded release CSVs were compared with their published counterparts. Headers, row counts and record IDs matched; the only changed field was `region`.
- The National Opera fatality and 107 Kyiv-city damage observations are assigned to Kyiv city rather than Kyiv region in both dated releases.
- Two Dec. 19 Ichnia observations are added to both damage releases: three houses and one lorry. The separate unidentified energy-facility report and accident-related outage are not coded as physical-damage observations.
- Dec. 20 release: 288 fatality records / 661 deaths; 881 damage observations.
- Dec. 23 release: 299 fatality records / 682 deaths; 933 damage observations.

## Validation and publication state

- The incident ledger, incident CSV and daily totals are regenerated from the same 299-record ledger.
- The Dec. 23 fatality CSV uses the canonical Bohdanivka and Kyiv IDs and preserves their unresolved status.
- The private observation-register update is in [PR #108](https://github.com/abdymok/ukraine-war-register/pull/108); it adds the two Ichnia JSONL rows and a narrow v1.6.1 inventory supplement while preserving v1.6 unchanged.
- No changes have been merged to `main`. PR #390 remains open; no repository merge or publication is performed in this step.

## Key source links

- [Ukrinform — three Sloviansk utility workers killed](https://www.ukrinform.net/rubric-ato/4197651-russian-drone-strike-in-donetsk-region-kills-three-utility-workers-and-injures-two-other-civilians.html)
- [UA4.News — Liakh's Dec. 22 update](https://ua4.news/en/news/2026/12/sloviansk-three-voda-donbasu-workers-killed/)
- [National Police — six killed in Donetsk region](https://npu.gov.ua/news/shestero-zahyblykh-i-troie-poranenykh-politsiia-donechchyny-zadokumentuvala-naslidky-obstriliv)
- [Ukrinform — Bohdanivka reporting window](https://www.ukrinform.net/rubric-ato/4197721-russian-forces-attack-dnipropetrovsk-region-more-than-10-times-since-evening-killing-one-and-injuring-one.html)
- [Ukrinform — two Bilenke deaths](https://www.ukrinform.ua/amp/rubric-regions/4197714-rosiani-za-dobu-vbili-sistoh-i-poranili-troh-ziteliv-doneccini.html)
- [LB.ua — Ichnia houses and lorry](https://en.lb.ua/news/2026/12/19/55290_russian_drone_damages_homes.html)
