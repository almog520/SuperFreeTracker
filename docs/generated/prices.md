# Price load

Generated 2027-01-02T05:34+00:00 by `backend/scripts/load_prices.py`.

Database: 113,298 products, 1,783,704 price rows (1,588,752 current), 328 MB.

| Chain | Branches loaded | Price date(s) | Items | New rows | Price changes | Removed | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 84/84 | 2027-01-02 | 417,625 | 2,936 | 1,343 | 886 | 0 | 292 |
| Rami Levy | 14/14 | 2027-01-02 | 99,846 | 9 | 0 | 9 | 0 | 104 |
| Victory | 15/15 | 2027-01-01 | 71,348 | 442 | 168 | 267 | 0 | 57 |
| Yochananof | 7/7 | 2027-01-02 | 68,609 | 106 | 6 | 158 | 0 | 62 |
| Osher Ad | 0/3 |  | 0 | 0 | 0 | 0 | 3 | 7 |
| Yeinot Bitan / Carrefour | 19/28 | 2027-01-01 | 111,799 | 666 | 164 | 463 | 1 | 78 |
| Hatzi Hinam | 8/8 | 2027-01-01 | 55,765 | 540 | 127 | 841 | 0 | 29 |
| Tiv Taam | 24/24 | 2027-01-02 | 205,496 | 638 | 19 | 393 | 0 | 157 |
| Super Sapir (incl. Neto Hischon) | 6/7 | 2027-01-02 | 20,292 | 272 | 0 | 0 | 1 | 27 |
| Fresh Market / Super Dosh | 23/31 | 2027-01-02 | 139,630 | 3,314 | 73 | 0 | 8 | 122 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 1 | 4 |
| City Market | 10/12 | 2027-01-02 | 31,985 | 616 | 27 | 703 | 2 | 40 |
| Super Bareket | 5/6 | 2027-01-02 | 29,474 | 337 | 5 | 0 | 1 | 24 |
| Keshet Teamim | 5/6 | 2027-01-02 | 73,752 | 147 | 9 | 188 | 1 | 72 |
| Good Pharm | 17/17 | 2027-01-02 | 57,109 | 767 | 38 | 56 | 0 | 68 |
| Super-Pharm | 10/10 | 2027-01-01 | 82,889 | 393 | 108 | 191 | 0 | 64 |

## Errors

- **Osher Ad**: osher-ad branch 24: no PriceFull file listed
- **Osher Ad**: osher-ad branch 25: no PriceFull file listed
- **Osher Ad**: osher-ad branch 32: no PriceFull file listed
- **Yeinot Bitan / Carrefour**: yeinot-bitan: 9 branches not in the Kaggle price file (402, 405, 408, 409, 410, 426, 430, 444, 469)
- **Super Sapir (incl. Neto Hischon)**: neto-hischon branch 67: PortalError: GET https://supersapir.binaprojects.com/Download/PriceFull7290058156016-009-067-20270102-072358.GZ -> HTTP 404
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
