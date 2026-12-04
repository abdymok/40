# Stage 223 checkpoint — Zaporizhia Dnipro district fatality, Nov. 26 source recovery

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Incident
Record: `UA-ZAP-ZAPORIZHIA-2026-11-26-DNIPRO-DISTRICT-ATTACK`.

A Russian attack on Zaporizhia's Dnipro district on Nov. 26 killed one person. Acting regional administration head Mykhailo Semikin reported the death and one initial injury, later revising the injury count to four. The ledger already contained his direct Telegram post. Four reports have now been added.

## Sources recovered
1. **Apostrophe, Nov. 26 at 17:51:** https://apostrophe.ua/society/rosijani-atakuvali-zaporizhzhja-je-zahiblij-detali-vid-ova-.html. Reports the initial one death and one injury, citing Semikin.
2. **Ukrainska Pravda, Nov. 26 at 18:23:** https://www.pravda.com.ua/eng/news/2026/11/26/8064848/. Reports one person killed in the Dnipro district attack and says the number of injured later rose to four, citing Semikin.
3. **Interfax-Ukraine, Nov. 26 at 19:58:** https://en.interfax.com.ua/news/general/1243104-amp.html. Reports that the injury count rose to four and explicitly notes there was no update to the number of fatalities after the earlier report of one death.
4. **Ukrinform, Nov. 26 at 19:59:** https://www.ukrinform.net/rubric-ato/4189009-russian-attack-on-zaporizhzhia-kills-one-injures-four.html. Reports the same one death and four injured, citing Semikin.
5. **Zaporizhia Regional Military Administration, direct Telegram post:** https://t.me/zoda_gov_ua/69360. Existing primary source.

All five sources concern the same attack and one fatality. No separate death or additional event is indicated.

## Files changed
- `fatality-ledger/incidents.json`: added four media reports and updated evidence classification to official-and-media.
- `fatality-ledger/incident-ledger.csv`: regenerated from JSON.
- `articles/critical-infrastructure-archive-2026-11.html`: added Apostrophe and Ukrainska Pravda; Interfax and Ukrinform were already linked.
- `articles/changes.html`: added this checkpoint.
- `METHOD-TO-LEDGER-RECONCILIATION.md`, `HISTORICAL-INCLUSION-QUEUE.md` and `method/index.html`: synchronized source inventory.

## Inventory after Stage 223
- 228 incident records.
- 685 source records.
- 549 final documented deaths.
- 303 revision entries: 246 dated and 57 null.
- Public provisional minimum: 500 through Dec. 4.
- Raw arithmetic difference: 49.
- Facility inventory: 157 grouped entries.
- 1 one-source incident remains.

No incident date, death count, revision, public-minimum value, daily total or facility count changed. No new fatality was added.

## Resume point
One one-source incident remains: the Dec. 2 Holosiivsky district residual fatality in Kyiv. The two historical-inclusion questions remain open: Kyiv, Oct. 8, and Horodnia sawmill, Nov. 25.

Related records: [Stage 222](STAGE-222-CHECKPOINT.md), [incident ledger](incidents.json), [historical-inclusion queue](HISTORICAL-INCLUSION-QUEUE.md) and [November chronology archive](../articles/critical-infrastructure-archive-2026-11.html).
