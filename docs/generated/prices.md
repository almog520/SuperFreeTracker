# Price load

Generated 2027-01-02T11:53+00:00 by `backend/scripts/load_prices.py`.

Database: 113,298 products, 1,783,847 price rows (1,588,754 current), 328 MB.

| Chain | Branches loaded | Price date(s) | Items | New rows | Price changes | Removed | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 84/84 | 2027-01-02 | 417,625 | 0 | 0 | 0 | 0 | 525 |
| Rami Levy | 14/14 | 2027-01-02 | 99,847 | 142 | 141 | 0 | 0 | 113 |
| Victory | 15/15 | 2027-01-01 | 71,348 | 0 | 0 | 0 | 0 | 75 |
| Yochananof | 7/7 | 2027-01-02 | 68,609 | 0 | 0 | 0 | 0 | 60 |
| Osher Ad | 3/3 | 2027-01-02 | 17,552 | 1 | 0 | 0 | 0 | 23 |
| Yeinot Bitan / Carrefour | 19/28 | 2027-01-01 | 111,799 | 0 | 0 | 0 | 1 | 110 |
| Hatzi Hinam | 8/8 | 2027-01-01 | 55,765 | 0 | 0 | 0 | 0 | 40 |
| Tiv Taam | 24/24 | 2027-01-02 | 205,496 | 0 | 0 | 0 | 0 | 206 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2027-01-02 | 20,944 | 0 | 0 | 0 | 0 | 41 |
| Fresh Market / Super Dosh | 23/31 | 2027-01-02 | 139,630 | 0 | 0 | 0 | 8 | 163 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 1 | 7 |
| City Market | 10/12 | 2027-01-02 | 31,985 | 0 | 0 | 0 | 2 | 63 |
| Super Bareket | 5/6 | 2027-01-02 | 29,474 | 0 | 0 | 0 | 1 | 36 |
| Keshet Teamim | 5/6 | 2027-01-02 | 73,752 | 0 | 0 | 0 | 1 | 48 |
| Good Pharm | 17/17 | 2027-01-02 | 57,109 | 0 | 0 | 0 | 0 | 108 |
| Super-Pharm | 10/10 | 2027-01-01 | 82,889 | 0 | 0 | 0 | 0 | 100 |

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
