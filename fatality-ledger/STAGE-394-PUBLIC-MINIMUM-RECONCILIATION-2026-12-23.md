# Stage 394 — public-minimum reconciliation through Dec. 22

Date: 23 December 2026  
Branch: `clarify-kyiv-dec23-casualty-timeline-2026-12-23`

## Result

**Public minimum: ≥624 through Dec. 22, 2026.**

This is the published dashboard baseline of ≥616 through Dec. 21 plus eight countable civilian/non-combatant deaths. It is a selected-incident public minimum, not a complete national count and not the 682-death incident-ledger total. The earlier ≥618 proposal is withdrawn because it counted the Bohdanivka and Kyiv deaths despite unresolved civilian status.

## Calculation

| Contribution after the Dec. 21 baseline | Added |
|---|---:|
| Bilenke residents killed Dec. 21 | 2 |
| Nikopol-district man killed Dec. 21 | 1 |
| Third Sloviansk municipal worker killed Dec. 21 | 1 |
| Two people killed in Ukrainske community Dec. 22 | 2 |
| Sloviansk municipal worker killed Dec. 22 | 1 |
| Identified 55-year-old woman killed in Zaporizhia Dec. 22 | 1 |
| **Total added** | **8** |
| Published baseline through Dec. 21 | **616** |
| **Reconciled minimum through Dec. 22** | **624** |

### Donetsk overlap control

The previous 616 already includes the two utility workers killed in Sloviansk on Dec. 21 and the woman killed in Yashnohirka. The later Donetsk regional six-death tally is a cross-check comprising three Sloviansk municipal workers, two Bilenke residents and one Yashnohirka resident. It is not added as six new deaths. The reconciliation adds only the two Bilenke residents and the newly corroborated third Sloviansk worker: **+3**, not +6.

### Zaporizhia aggregate control

DSNS reported six people killed in Zaporizhia on the evening of Dec. 22. A separate official-source report identifies a 55-year-old civilian woman who died after an FPV drone struck her apartment in Kosmichnyi district that evening. She is counted once as one identified civilian death in the Dec. 22 Zaporizhia casualty set. The six-death aggregate is not added on top, and the woman is not treated as a seventh death. The remaining five deaths are not included in the civilian minimum pending victim-level status and overlap clarification.

### Exclusions

- **Dec. 7 Sloviansk, one death:** retained in the incident ledger as a check record, but excluded from the public minimum pending recovery of the original official post. The available Interfax-Ukraine and Novosti Donbas reports cite the same regional-administration source; they do not constitute two independent origin sources.
- **Bohdanivka, Dec. 22, one death:** excluded because the available sources do not establish civilian status.
- **Kyiv Sviatoshynskyi district, Dec. 22, one death:** excluded because the available sources do not establish civilian status.
- **Zaporizhia aggregate, remaining five deaths:** excluded pending victim-level civilian-status and overlap evidence.
- Injuries and missing persons are excluded.

## Opening-period limitation: Oct. 1–10

The dashboard began around Oct. 10. Its first recoverable retrospective fatality snapshot, dated Oct. 11, was labelled approximately 80 and was not a complete or exact national count for Oct. 1–10. Seven itemised incident rows reconstruct to 79 after correcting the Kramatorsk bus-strike toll from 33 to 30. A separate one-death Kyiv citywide row remains indeterminate as to whether it was included; both 79 and 80 fit the rounded snapshot. The dashboard series carries that approximate opening baseline forward. Oct. 1–10 must be treated as an incomplete opening period, not a fully reconstructed census. The incident ledger retains source-supported earlier events where available; it is not used to manufacture a complete early-October dashboard baseline.

## Sources

- [Hromadske — six killed in Donetsk region, including three in Sloviansk, two in Bilenke and one in Yashnohirka, Dec. 22](https://hromadske.ua/en/war/276348-russian-attacks-kill-eight-across-ukraine-as-zaporizhzhia-region-comes-under-756-strikes)
- [National Police of Ukraine — Donetsk region, Dec. 22](https://npu.gov.ua/news/shestero-zahyblykh-i-troie-poranenykh-politsiia-donechchyny-zadokumentuvala-naslidky-obstriliv)
- [Ukrainska Pravda — Ukrainske and Nikopol fatalities, Dec. 22](https://www.pravda.com.ua/eng/news/2026/12/22/8068974/)
- [Ukrainska Pravda — Sloviansk municipal worker, Dec. 22](https://www.pravda.com.ua/eng/news/2026/12/22/8068934/)
- [Ukrinform — 55-year-old woman killed in Zaporizhia, Dec. 22](https://www.ukrinform.net/rubric-ato/4198036-russian-fpv-drone-strike-on-zaporizhzhia-apartment-kills-55yearold-woman.html)
- [Ukrinform — Bohdanivka regional update, Dec. 22](https://www.ukrinform.net/rubric-ato/4197721-russian-forces-attack-dnipropetrovsk-region-more-than-10-times-since-evening-killing-one-and-injuring-one.html)
- [UA4.News — later Sloviansk city-administration update, Dec. 22](https://ua4.news/en/news/2026/12/sloviansk-three-voda-donbasu-workers-killed/)
- [National Police of Ukraine — three Sloviansk municipal workers killed, Dec. 22](https://npu.gov.ua/news/shestero-zahyblykh-i-troie-poranenykh-politsiia-donechchyny-zadokumentuvala-naslidky-obstriliv)

## Inventory and validation

The Pages publication-total check was corrected to read the first matching reconciliation and inventory entries on the Method page, which is ordered newest first. It had been selecting the oldest historical matches instead.

- Incident ledger: 299 records / 682 documented deaths / 886 sources / 384 revisions.
- The added Zaporizhia woman source is attached to the existing six-death aggregate record. No seventh fatality record or death is created.
- The incident CSV and Dec. 23 release CSV are updated with the additional source and clarified scope note. Daily incident-death totals do not change.
- GitHub Actions at head `b80791347fe5ea6c4b6efc53c2b5f80e32906106`: [fatality-ledger validation PASS](https://github.com/abdymok/40/actions/runs/51252903632), [chronology validation PASS](https://github.com/abdymok/40/actions/runs/51252903702), and [Pages build plus dashboard/Method/ledger consistency check PASS](https://github.com/abdymok/40/actions/runs/51252903683).
- The Pages artifact was built and checked on the PR branch; it has not been published to the live site because PR #390 remains unmerged.
- No files have been merged to `main`; PR #390 remains open for Step 3 final review, README cleanup, freeze and publication.
