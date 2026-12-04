# Stage 208 checkpoint — Sloviansk, Oct. 31 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident

Record: `UA-DON-SLOVIANSK-2026-10-31-ATTACK`.

The existing Donetsk Regional Military Administration report by head Vadym Filashkin records one person killed in Sloviansk over the preceding day. Suspilne Donbas's Nov. 1 report supplies the more specific city-level account: a 43-year-old man was killed in Sloviansk during the Oct. 31 attacks, and two people were injured. The report attributes the information to Sloviansk City Military Administration head Vadym Liakh.

This is separate from the two fatalities in the Oct. 30 Sloviansk attacks, including the 16-year-old killed in a car struck by an FPV drone and a 73-year-old man killed in the aerial-bomb attacks. The Suspilne report explicitly dates this additional fatality to Oct. 31. No merging or count change is warranted.

## Recovered sources

1. **Vadym Liakh, direct Facebook post, Nov. 1:** https://www.facebook.com/Vadymlyakh/posts/pfbid0ZhyAATVdYDZPZmCbJqTaJQvEF9K6ByLdbrc614QVdHsVchupEsXGLdvSB6r6QUNkl?locale=uk_UA. The direct post is linked by Suspilne. Liakh reports one 43-year-old man killed and two injured during the previous day's attacks.
2. **Suspilne Donbas, Nov. 1:** https://suspilne.media/donbas/1441995-poskodzeni-sonajmense-20-budinkiv-u-slovansku-cerez-rosijski-obstrili-za-dobu-zaginuv-colovik-dvoe-ludej-poraneni/. Independently reports the 43-year-old man's death and two injuries, attributing the update to Liakh.

The original Filashkin report remains the regional official source. The three sources refer to one Oct. 31 death, not an additional casualty batch.

## Files changed

- `fatality-ledger/incidents.json`: added the direct city-administration post and Suspilne report; changed evidence classification from `official_only` to `official_and_media`; advanced verification date.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: added the direct post and Suspilne report to the Nov. 1 regional update source line.
- `articles/changes.html`: added this checkpoint.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized source inventory and resume point.

## Inventory after Stage 208

- 228 incident records.
- 642 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 19 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Validation and resume point

The JSON master parses. Incident IDs, source IDs and revision IDs remain unique. The incident CSV is regenerated from JSON. Revision references are unchanged because no revision was added or edited.

Continue the remaining 19 one-source incidents. Keep the two historical-inclusion questions open: Kyiv, Oct. 8, and Horodnia, Nov. 25.

Related records: [Stage 207](STAGE-207-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
