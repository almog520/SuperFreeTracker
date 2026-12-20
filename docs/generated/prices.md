# Price load

Generated 2026-12-20T10:28+00:00 by `backend/scripts/load_prices.py`.

Database: 109,939 products, 1,648,045 price rows (1,552,940 current), 289 MB.

| Chain | Branches loaded | Price date(s) | Items | New rows | Price changes | Removed | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 83/83 | 2026-12-20 | 414,878 | 778 | 0 | 0 | 0 | 334 |
| Rami Levy | 0/14 |  | 0 | 0 | 0 | 0 | 1 | 94 |
| Victory | 15/15 | 2026-12-19 | 71,643 | 0 | 0 | 0 | 0 | 62 |
| Yochananof | 0/7 |  | 0 | 0 | 0 | 0 | 1 | 94 |
| Osher Ad | 0/3 |  | 0 | 0 | 0 | 0 | 1 | 94 |
| Yeinot Bitan / Carrefour | 17/28 | 2026-12-19 | 99,870 | 0 | 0 | 0 | 1 | 80 |
| Hatzi Hinam | 8/8 | 2026-12-19 | 55,801 | 0 | 0 | 0 | 0 | 32 |
| Tiv Taam | 0/24 |  | 0 | 0 | 0 | 0 | 1 | 93 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-20 | 20,718 | 0 | 0 | 0 | 0 | 33 |
| Fresh Market / Super Dosh | 0/31 |  | 0 | 0 | 0 | 0 | 1 | 94 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 1 | 94 |
| City Market | 10/12 | 2026-12-20 | 34,949 | 0 | 0 | 0 | 2 | 44 |
| Super Bareket | 5/6 | 2026-12-20 | 29,532 | 0 | 0 | 0 | 1 | 36 |
| Keshet Teamim | 0/6 |  | 0 | 0 | 0 | 0 | 1 | 94 |
| Good Pharm | 17/17 | 2026-12-20 | 55,275 | 0 | 0 | 0 | 0 | 77 |
| Super-Pharm | 10/10 | 2026-12-19 | 83,385 | 0 | 0 | 0 | 0 | 69 |

## Errors

- **Rami Levy**: chain failed: PortalError: GET https://url.publishedprices.co.il/login failed after 3 attempts: timed out
- **Yochananof**: chain failed: PortalError: GET https://url.publishedprices.co.il/login failed after 3 attempts: timed out
- **Osher Ad**: chain failed: PortalError: GET https://url.publishedprices.co.il/login failed after 3 attempts: timed out
- **Yeinot Bitan / Carrefour**: yeinot-bitan: 11 branches not in the Kaggle price file (402, 405, 408, 409, 410, 426, 430, 444, 469, 63)
- **Tiv Taam**: chain failed: PortalError: GET https://url.publishedprices.co.il/login failed after 3 attempts: timed out
- **Fresh Market / Super Dosh**: chain failed: PortalError: GET https://url.publishedprices.co.il/login failed after 3 attempts: timed out
- **Super Yuda**: chain failed: PortalError: GET https://url.publishedprices.co.il/login failed after 3 attempts: timed out
- **City Market**: city-market branch 18: no PriceFull file listed
- **City Market**: city-market branch 6: no PriceFull file listed
- **Super Bareket**: super-bareket branch 8: no PriceFull file listed
- **Keshet Teamim**: chain failed: PortalError: GET https://url.publishedprices.co.il/login failed after 3 attempts: timed out
