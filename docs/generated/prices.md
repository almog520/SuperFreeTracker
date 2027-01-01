# Price load

Generated 2027-01-01T21:10+00:00 by `backend/scripts/load_prices.py`.

Database: 113,104 products, 1,772,521 price rows (1,583,811 current), 325 MB.

| Chain | Branches loaded | Price date(s) | Items | New rows | Price changes | Removed | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 84/84 | 2027-01-01 | 416,918 | 0 | 0 | 0 | 0 | 288 |
| Rami Levy | 14/14 | 2027-01-01 | 99,846 | 71 | 0 | 0 | 0 | 66 |
| Victory | 15/15 | 2026-12-31 | 71,341 | 0 | 0 | 0 | 0 | 52 |
| Yochananof | 7/7 | 2027-01-01 | 68,667 | 0 | 0 | 0 | 0 | 35 |
| Osher Ad | 3/3 | 2027-01-01 | 17,551 | 0 | 0 | 0 | 0 | 17 |
| Yeinot Bitan / Carrefour | 19/28 | 2026-12-31 | 111,760 | 0 | 0 | 0 | 1 | 74 |
| Hatzi Hinam | 8/8 | 2026-12-31 | 56,193 | 0 | 0 | 0 | 0 | 27 |
| Tiv Taam | 24/24 | 2027-01-01 | 205,270 | 0 | 0 | 0 | 0 | 117 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2027-01-01 | 20,672 | 0 | 0 | 0 | 0 | 26 |
| Fresh Market / Super Dosh | 23/31 | 2027-01-01 | 136,389 | 0 | 0 | 0 | 8 | 108 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 1 | 4 |
| City Market | 10/12 | 2027-01-01 | 32,099 | 0 | 0 | 0 | 2 | 37 |
| Super Bareket | 5/6 | 2027-01-01 | 29,142 | 0 | 0 | 0 | 1 | 23 |
| Keshet Teamim | 5/6 | 2027-01-01 | 73,802 | 0 | 0 | 0 | 1 | 35 |
| Good Pharm | 17/17 | 2027-01-01 | 56,436 | 0 | 0 | 0 | 0 | 61 |
| Super-Pharm | 10/10 | 2026-12-31 | 82,795 | 0 | 0 | 0 | 0 | 61 |

## Errors

- **Yeinot Bitan / Carrefour**: yeinot-bitan: 9 branches not in the Kaggle price file (402, 405, 408, 409, 410, 426, 430, 444, 469)
- **Fresh Market / Super Dosh**: fresh-market branch 302: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 316: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 318: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 319: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 324: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 328: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 330: no PriceFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 346: no PriceFull file listed
- **Super Yuda**: chain failed: PortalError: cerberus: login rejected for user 'yuda_ho'
- **City Market**: city-market branch 18: no PriceFull file listed
- **City Market**: city-market branch 6: no PriceFull file listed
- **Super Bareket**: super-bareket branch 8: no PriceFull file listed
- **Keshet Teamim**: keshet-teamim branch 91: no PriceFull file listed
