# Stage 169 checkpoint — non-Telegram domain reachability pass

**Date:** Dec. 4, 2026  
**Branch:** `dec-4-telegram-source-link-audit`  
**Pull request:** [#145](https://github.com/abdymok/40/pull/145)

## Scope

Completed a representative first-URL check across all 64 distinct non-Telegram source domains in the 578-record source ledger. This checks one representative URL per domain, not every URL on those domains.

Current source distribution:

- 578 source records.
- 428 non-Telegram source records across 64 distinct domains, containing 387 unique URLs.
- 150 Telegram source records across 144 unique post URLs.
- 531 unique URLs overall.

## Results and cautions

The sampled URLs were tested through direct page retrieval, search indexing, or the GitHub API where appropriate. Several publisher pages block the web reader even though the exact article is independently indexed or a mirror/official archive confirms the item. A reader error is not classified as a dead link.

Three exact URLs remain in a manual retrieval queue:

1. The Ukrinform Kramatorsk Oct. 5 ambulance/high-rise article: the headline is present in Ukrinform's archive and the source is independently cited, but the exact article URL remains blocked by the reader.
2. The Zaporizhia Regional Prosecutor's Office page with record ID 435198: query-string endpoint was not retrievable and search did not independently surface the exact page.
3. Vadym Liakh's Facebook post on the Sloviansk recovery report: Facebook blocked direct retrieval and search did not independently surface the exact post.

None of these has been established as a dead link. Do not replace them without a verified equivalent.

## Cross-incident reuse

The shared Kramatorsk source pages were checked against their article text. They explicitly cover the separate bus strike, Bilenke strike and evening FPV car strike, so their use across distinct incident records is appropriate. Other shared URLs remain assigned to separate incidents only where the underlying report covers those incidents.

## Effect on the ledger

No source, incident, death, revision, or CSV value changed in this pass. Current totals remain 227 incidents, 578 source records, 548 documented incident deaths and a public provisional minimum of 500.

The revision inventory remains 294 entries: 246 dated and 48 null. Only two historical-inclusion questions remain genuinely unresolved: the Oct. 8 Kyiv death and Nov. 25 Horodnia sawmill death.

## Next work

1. Continue URL checks at the individual-record level, not only by domain.
2. Manually resolve the three exact-URL retrieval questions above.
3. Prioritize sources cited by revision-history entries and the two open historical-inclusion cases.
4. Resume the facility-overlap audit after the source review.

## Working rule

A URL is not declared dead merely because one reader cannot fetch it. Record direct access, independent indexing and unresolved access separately. Never change source assignments or casualty totals to make a link audit look complete.
