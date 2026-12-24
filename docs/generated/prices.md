# Price load

Generated 2026-12-24T10:01+00:00 by `backend/scripts/load_prices.py`.

Database: 110,898 products, 1,682,209 price rows (1,551,420 current), 306 MB.

| Chain | Branches loaded | Price date(s) | Items | New rows | Price changes | Removed | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 83/83 | 2026-12-24 | 414,342 | 0 | 0 | 0 | 0 | 271 |
| Rami Levy | 14/14 | 2026-12-24 | 99,855 | 0 | 0 | 0 | 0 | 60 |
| Victory | 15/15 | 2026-12-23 | 71,632 | 970 | 279 | 664 | 0 | 51 |
| Yochananof | 7/7 | 2026-12-24 | 68,744 | 277 | 92 | 335 | 0 | 39 |
| Osher Ad | 3/3 | 2026-12-24 | 17,658 | 248 | 140 | 171 | 0 | 15 |
| Yeinot Bitan / Carrefour | 19/28 | 2026-12-23 | 112,057 | 7,973 | 6,671 | 1,068 | 1 | 80 |
| Hatzi Hinam | 8/8 | 2026-12-23 | 55,977 | 3,833 | 2,949 | 647 | 0 | 26 |
| Tiv Taam | 24/24 | 2026-12-24 | 204,121 | 1,260 | 161 | 753 | 0 | 117 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-24 | 20,567 | 1,064 | 133 | 1,071 | 0 | 23 |
| Fresh Market / Super Dosh | 11/31 | 2026-12-24 | 105,310 | 1,227 | 276 | 1,051 | 20 | 58 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 1 | 4 |
| City Market | 10/12 | 2026-12-24 | 34,484 | 1,125 | 82 | 1,386 | 2 | 33 |
| Super Bareket | 5/6 | 2026-12-24 | 29,301 | 1,071 | 49 | 1,199 | 1 | 21 |
| Keshet Teamim | 5/6 | 2026-12-24 | 73,348 | 868 | 103 | 585 | 1 | 33 |
| Good Pharm | 17/17 | 2026-12-24 | 55,729 | 2,789 | 25 | 2,259 | 0 | 58 |
| Super-Pharm | 10/10 | 2026-12-23 | 83,365 | 583 | 34 | 494 | 0 | 76 |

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
