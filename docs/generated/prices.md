# Price load

Generated 2026-12-31T20:52+00:00 by `backend/scripts/load_prices.py`.

Database: 112,605 products, 1,732,814 price rows (1,551,940 current), 318 MB.

| Chain | Branches loaded | Price date(s) | Items | New rows | Price changes | Removed | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 84/84 | 2026-12-31 | 416,394 | 0 | 0 | 0 | 0 | 313 |
| Rami Levy | 14/14 | 2026-12-31 | 99,854 | 256 | 88 | 0 | 0 | 73 |
| Victory | 15/15 | 2026-12-30 | 71,223 | 0 | 0 | 0 | 0 | 57 |
| Yochananof | 7/7 | 2026-12-31 | 68,660 | 0 | 0 | 0 | 0 | 43 |
| Osher Ad | 3/3 | 2026-12-31 | 17,538 | 0 | 0 | 0 | 0 | 15 |
| Yeinot Bitan / Carrefour | 19/28 | 2026-12-30 | 111,804 | 0 | 0 | 0 | 1 | 84 |
| Hatzi Hinam | 8/8 | 2026-12-30 | 56,102 | 0 | 0 | 0 | 0 | 29 |
| Tiv Taam | 24/24 | 2026-12-31 | 205,018 | 0 | 0 | 0 | 0 | 135 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-31 | 20,519 | 0 | 0 | 0 | 0 | 28 |
| Fresh Market / Super Dosh | 11/31 | 2026-12-31 | 105,299 | 0 | 0 | 0 | 20 | 65 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 1 | 4 |
| City Market | 10/12 | 2026-12-31 | 32,862 | 0 | 0 | 0 | 2 | 39 |
| Super Bareket | 5/6 | 2026-12-31 | 28,996 | 0 | 0 | 0 | 1 | 24 |
| Keshet Teamim | 5/6 | 2026-12-31 | 73,744 | 0 | 0 | 0 | 1 | 37 |
| Good Pharm | 17/17 | 2026-12-31 | 56,339 | 0 | 0 | 0 | 0 | 67 |
| Super-Pharm | 10/10 | 2026-12-30 | 82,658 | 0 | 0 | 0 | 0 | 75 |

## Errors

- **Yeinot Bitan / Carrefour**: yeinot-bitan: 9 branches not in the Kaggle price file (402, 405, 408, 409, 410, 426, 430, 444, 469)
- **Fresh Market / Super Dosh**: fresh-market branch 300: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 301: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 302: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 304: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 306: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 309: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 311: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 312: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 313: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 314: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 315: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 316: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 318: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 319: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 323: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 324: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 327: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 328: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 330: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 346: no PriceFull file listed
- **Super Yuda**: chain failed: PortalError: cerberus: login rejected for user 'yuda_ho'
- **City Market**: city-market branch 18: no PriceFull file listed
- **City Market**: city-market branch 6: no PriceFull file listed
- **Super Bareket**: super-bareket branch 8: no PriceFull file listed
- **Keshet Teamim**: keshet-teamim branch 91: no PriceFull file listed
