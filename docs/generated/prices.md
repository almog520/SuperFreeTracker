# Price load

Generated 2026-12-30T12:04+00:00 by `backend/scripts/load_prices.py`.

Database: 112,269 products, 1,725,325 price rows (1,550,612 current), 315 MB.

| Chain | Branches loaded | Price date(s) | Items | New rows | Price changes | Removed | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 84/84 | 2026-12-30 | 415,560 | 0 | 0 | 0 | 0 | 249 |
| Rami Levy | 14/14 | 2026-12-30 | 99,685 | 95 | 30 | 8 | 0 | 55 |
| Victory | 15/15 | 2026-12-29 | 71,281 | 0 | 0 | 0 | 0 | 46 |
| Yochananof | 7/7 | 2026-12-30 | 68,532 | 0 | 0 | 0 | 0 | 33 |
| Osher Ad | 3/3 | 2026-12-30 | 17,562 | 61 | 38 | 57 | 0 | 13 |
| Yeinot Bitan / Carrefour | 19/28 | 2026-12-29 | 111,821 | 0 | 0 | 0 | 1 | 67 |
| Hatzi Hinam | 8/8 | 2026-12-29 | 56,075 | 0 | 0 | 0 | 0 | 24 |
| Tiv Taam | 24/24 | 2026-12-30 | 204,356 | 0 | 0 | 0 | 0 | 102 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-30 | 20,566 | 421 | 47 | 297 | 0 | 23 |
| Fresh Market / Super Dosh | 11/31 | 2026-12-30 | 105,241 | 35 | 1 | 49 | 20 | 53 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 1 | 4 |
| City Market | 10/12 | 2026-12-30 | 33,278 | 0 | 0 | 0 | 2 | 31 |
| Super Bareket | 5/6 | 2026-12-30 | 29,170 | 0 | 0 | 0 | 1 | 20 |
| Keshet Teamim | 5/6 | 2026-12-30 | 73,639 | 0 | 0 | 0 | 1 | 89 |
| Good Pharm | 17/17 | 2026-12-30 | 56,389 | 0 | 0 | 0 | 0 | 52 |
| Super-Pharm | 10/10 | 2026-12-29 | 82,527 | 0 | 0 | 0 | 0 | 59 |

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
