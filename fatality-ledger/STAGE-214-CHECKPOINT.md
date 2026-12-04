# Stage 214 checkpoint — Kyiv Podilskyi fatality, Nov. 19 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident

Record: `UA-KYI-KYIV-PODILSKY-2026-11-19-DRONE`.

During the Nov. 19 daytime drone attack on Kyiv, Mayor Vitali Klitschko provisionally reported one person killed in Podilskyi district. The Kyiv City Military Administration subsequently identified the victim as a 26-year-old man. The new sources below corroborate the same one-death record; they do not establish another fatality.

## Sources recovered

1. **Kyiv City Military Administration, direct Telegram post, Nov. 19:** https://t.me/VA_Kyiv/22806. Identifies the person killed as a 26-year-old man.
2. **Interfax-Ukraine, Nov. 19 at 16:58:** https://interfax.com.ua/news/general/1239317.html. Reports the death, links directly to both Klitschko's and the KCMA's Telegram posts, and identifies the victim's age.
3. **Suspilne Kyiv, Nov. 19 at 16:30:** https://suspilne.media/kyiv/1455038-zaginula-ludina-poskodzeni-posolstva-i-volodimirskij-sobor-nadvecir-rosiani-znovu-atakuvali-kiiv/. Reports one person killed in Podilskyi district and identifies the victim as a 26-year-old man, citing city authorities.

The original Klitschko Telegram post remains in the ledger. The sources concern the same fatality and the same Nov. 19 attack.

## Files changed

- `fatality-ledger/incidents.json`: added the direct KCMA post, Interfax report and Suspilne report; changed evidence classification from official-only to official-and-media; advanced verification date.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: expanded the Nov. 19 Kyiv attack source line.
- `articles/changes.html`: added this checkpoint.
- `fatality-ledger/README.md`, `RECONCILIATION-2026-12-04.md`, `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized source inventory and resume point.

## Inventory after Stage 214

- 228 incident records.
- 664 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 10 one-source incidents remain.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Validation and resume point

The JSON master parses. Incident IDs, source IDs and revision IDs remain unique. The incident CSV is regenerated from JSON. Revision references are unchanged because no revision was added or edited.

Continue the remaining 10 one-source incidents. Keep the two historical-inclusion questions open: Kyiv, Oct. 8, and Horodnia, Nov. 25.

Related records: [Stage 213](STAGE-213-CHECKPOINT.md), [incident ledger](incidents.json), [daily totals](DAILY-TOTALS.md), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
