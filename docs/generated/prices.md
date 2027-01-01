# Price load

Generated 2027-01-01T13:04+00:00 by `backend/scripts/load_prices.py`.

Database: 113,101 products, 1,772,450 price rows (1,583,740 current), 325 MB.

| Chain | Branches loaded | Price date(s) | Items | New rows | Price changes | Removed | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 84/84 | 2027-01-01 | 416,918 | 0 | 0 | 0 | 0 | 325 |
| Rami Levy | 14/14 | 2027-01-01 | 99,775 | 256 | 172 | 0 | 0 | 76 |
| Victory | 15/15 | 2026-12-31 | 71,341 | 0 | 0 | 0 | 0 | 59 |
| Yochananof | 7/7 | 2027-01-01 | 68,667 | 0 | 0 | 0 | 0 | 48 |
| Osher Ad | 3/3 | 2027-01-01 | 17,551 | 83 | 37 | 33 | 0 | 17 |
| Yeinot Bitan / Carrefour | 19/28 | 2026-12-31 | 111,760 | 0 | 0 | 0 | 1 | 86 |
| Hatzi Hinam | 8/8 | 2026-12-31 | 56,193 | 0 | 0 | 0 | 0 | 31 |
| Tiv Taam | 24/24 | 2027-01-01 | 205,270 | 0 | 0 | 0 | 0 | 153 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2027-01-01 | 20,672 | 594 | 135 | 306 | 0 | 28 |
| Fresh Market / Super Dosh | 23/31 | 2027-01-01 | 136,389 | 30,957 | 0 | 0 | 8 | 118 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 1 | 4 |
| City Market | 10/12 | 2027-01-01 | 32,099 | 0 | 0 | 0 | 2 | 40 |
| Super Bareket | 5/6 | 2027-01-01 | 29,142 | 0 | 0 | 0 | 1 | 25 |
| Keshet Teamim | 5/6 | 2027-01-01 | 73,802 | 0 | 0 | 0 | 1 | 56 |
| Good Pharm | 17/17 | 2027-01-01 | 56,436 | 0 | 0 | 0 | 0 | 70 |
| Super-Pharm | 10/10 | 2026-12-31 | 82,795 | 0 | 0 | 0 | 0 | 77 |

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
