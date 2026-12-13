# Data notes

Findings about the chains' price files. Sections marked *pending* are filled in from the
`Step 3: Explore one day` workflow, whose raw output lands in `docs/generated/explore-day.md`.

Last updated: 2026-12-13.

## Sources

| Source | Licence | Covers | Notes |
| --- | --- | --- | --- |
| [israeli-prices](https://github.com/rxradar/israeli-prices) 0.3.1 | MIT, commercial use allowed | 31 of the 32 chains on the gov.il roster | Typed pydantic models, GTIN-14 normalisation, promo-to-price join. **Chosen for ingestion.** |
| [il-supermarket-scraper](https://github.com/OpenIsraeliSupermarkets/israeli-supermarket-scarpers) 1.0.8 | Custom, **non-commercial only** | 33 scrapers | Also the tool behind the Kaggle dataset. Fine for a personal app; a paid product would need written permission from its author. Not used in our code. |
| [Kaggle dataset](https://www.kaggle.com/datasets/erlichsefi/israeli-supermarkets-2024) | *pending (step 2)* | all chains, scraped from inside Israel | New version every night. Our way around geo-blocking, and the backfill candidate. |

## Geo-blocking: the main constraint

GitHub-hosted runners are in the US. The scraper project's weekly reachability report
([2026-12-07](https://github.com/OpenIsraeliSupermarkets/israeli-supermarket-scarpers/blob/reports/reachability/reachability.md))
tested every chain from a GitHub runner and from a machine in Israel:

| Our chain | Reachable from GitHub Actions? | Plan |
| --- | --- | --- |
| Shufersal | yes | direct download |
| Rami Levy | yes | direct download |
| Yochananof | yes | direct download |
| Osher Ad | yes | direct download |
| Tiv Taam | yes | direct download |
| Victory | **no** (Laib catalog portal times out) | Kaggle daily dataset |
| Yeinot Bitan / Carrefour | **no** | Kaggle daily dataset |
| Hatzi Hinam | **no** (HTTP 403) | Kaggle daily dataset |
| Neto Hischon | not in either library | *pending*: see below |
| Universe | not in either library | *pending*: see below |

Other ways around the block, not chosen because they cost money or need your PC: an
Israeli proxy or VPS, or a self-hosted runner on a computer in Israel.

## Chains not on the roster

Neither library lists Neto Hischon or Universe, and both build their lists from the gov.il
price transparency page. Possible reasons: they are below the law's size threshold, or they
publish under a parent company's name. Step 3 prints the full roster to check.

## Per-chain profile

*Pending: filled from `docs/generated/explore-day.md` after the first run.* For each chain:
branch count and how many are in the area, file sizes, item counts, share of barcoded vs
internal codes, weighed items, field fill rates, promotion types and club-only promotions.
