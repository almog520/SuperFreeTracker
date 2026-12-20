# Promotion load

Generated 2026-12-20T05:38+00:00 by `backend/scripts/load_promos.py`.

Database: 40,807 promotions, 183,367 promotion items, 265,464 branch links, 288 MB. Removed 77 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 82/82 | 2026-12-20 | 85,401 | 78,156 | 178 | 118 | 0 | 0 | 270 |
| Rami Levy | 12/14 | 2026-12-20 | 17,902 | 14,535 | 116 | 27 | 8,164 | 2 | 74 |
| Victory | 15/15 | 2026-12-19 | 14,938 | 14,828 | 50 | 6,773 | 437 | 0 | 48 |
| Yochananof | 0/7 |  | 0 | 0 | 0 | 0 | 0 | 7 | 3 |
| Osher Ad | 0/3 |  | 0 | 0 | 0 | 0 | 0 | 3 | 3 |
| Yeinot Bitan / Carrefour | 24/28 | 2026-12-19 | 42,334 | 39,562 | 1,212 | 18 | 68,429 | 1 | 83 |
| Hatzi Hinam | 8/8 | 2026-12-19 | 7,931 | 7,870 | 0 | 14 | 29,095 | 0 | 25 |
| Tiv Taam | 0/24 |  | 0 | 0 | 0 | 0 | 0 | 24 | 3 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-20 | 2,216 | 2,216 | 0 | 107 | 0 | 0 | 23 |
| Fresh Market / Super Dosh | 0/31 |  | 0 | 0 | 0 | 0 | 0 | 31 | 3 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 0 | 17 | 3 |
| City Market | 10/12 | 2026-12-20 | 904 | 904 | 0 | 5 | 0 | 2 | 30 |
| Super Bareket | 6/6 | 2026-12-20 | 4,171 | 4,168 | 0 | 0 | 0 | 0 | 20 |
| Keshet Teamim | 1/6 | 2026-12-20 | 1,891 | 1,689 | 0 | 0 | 638 | 5 | 14 |
| Good Pharm | 17/17 | 2026-12-20 | 6,050 | 5,787 | 0 | 1 | 0 | 0 | 52 |
| Super-Pharm | 10/10 | 2026-12-19 | 7,892 | 7,600 | 171 | 432 | 72 | 0 | 52 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,024 | 4,166 | 21.0 | 4,166 | 21.0 |
| Rami Levy | 50 חולון | 14,784 | 5,625 | 21.6 | 5,627 | 21.7 |
| Victory | 76 בת ים | 6,605 | 2,679 | 24.1 | 2,686 | 24.1 |
| Yochananof | 73 חולון המרכבה | 11,776 | 4,022 | 21.4 | 4,022 | 21.4 |
| Osher Ad | 25 ראשון לציון | 5,849 | 1,906 | 22.5 | 1,906 | 22.5 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,702 | 2,348 | 21.3 | 2,357 | 21.6 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,893 | 2,723 | 29.0 | 2,723 | 29.0 |
| Tiv Taam | 14 ראשון מזרח | 23,615 | 3,121 | 22.3 | 7,288 | 21.1 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,756 | 2,970 | 22.2 | 2,970 | 22.2 |
| Fresh Market / Super Dosh | 10 היפר דודו באר יעקב | 10,541 | 3,747 | 22.6 | 3,747 | 22.6 |
| Super Yuda | 230 סופר יודה חולון | 5,550 | 1,021 | 23.7 | 1,021 | 23.7 |
| City Market | 11 נרקיסים | 4,848 | 814 | 29.1 | 814 | 29.1 |
| Super Bareket | 7 ראשון לציון בקר | 6,572 | 2,354 | 20.5 | 2,354 | 20.5 |
| Keshet Teamim | 24 ראשון לציון מערב | 21,951 | 5,007 | 17.7 | 6,600 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,297 | 1,279 | 26.0 | 1,279 | 26.0 |
| Super-Pharm | 141 סופר-פארם וייצמן חולון | 9,267 | 3,632 | 28.0 | 3,681 | 28.1 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 0 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 1 |
| keshet-teamim | club | מועדון הקמעונאי | Keshet Teamim club (מועדון הקמעונאי) | yes | 636 |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 8 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 12 |
| rami-levy | credit card | מועדון לקוחות אשראי | Rami Levy credit card | yes | 12 |
| shufersal | club | עמותת לשובע-אשראי & עמותת לשובע | Leshova charity members | no | 1 |
| shufersal | credit card | מועדון אשראי של הקמעונאי | Shufersal credit card | yes | 16 |
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 19 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,122 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 14 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 52 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 67 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 15 |

## Sample unknown item keys (one branch per chain)

- **Rami Levy**: `00000059092513`, `07290019621225`, `07290116059853`, `07290120093980`, `07290122884364`
- **Victory**: `07290002974239`, `07290019393641`, `07290019926948`, `victory:25675120044`, `victory:76840100125`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03609231257725`, `03664944362555`, `07290100850909`, `07296021145209`
- **Hatzi Hinam**: `00612477571763`, `07297010046613`, `07297449935298`, `07297449950963`, `07297449981196`
- **Keshet Teamim**: `00000090076527`, `04810206007002`, `06258850032465`, `07290015381116`, `07742230478893`
- **Super-Pharm**: `00810023678663`, `00810023678670`, `08809543253360`, `08809543253377`, `08809543253506`

## Errors

- **Rami Levy**: rami-levy branch 731: no PromoFull file listed
- **Rami Levy**: rami-levy branch 735: no PromoFull file listed
- **Yochananof**: yochananof branch 15: no PromoFull file listed
- **Yochananof**: yochananof branch 19: no PromoFull file listed
- **Yochananof**: yochananof branch 25: no PromoFull file listed
- **Yochananof**: yochananof branch 29: no PromoFull file listed
- **Yochananof**: yochananof branch 32: no PromoFull file listed
- **Yochananof**: yochananof branch 35: no PromoFull file listed
- **Yochananof**: yochananof branch 73: no PromoFull file listed
- **Osher Ad**: osher-ad branch 24: no PromoFull file listed
- **Osher Ad**: osher-ad branch 25: no PromoFull file listed
- **Osher Ad**: osher-ad branch 32: no PromoFull file listed
- **Yeinot Bitan / Carrefour**: yeinot-bitan: 4 branches not in the Kaggle promo file (408, 426, 63, 752)
- **Tiv Taam**: tiv-taam branch 14: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 156: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 20: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 514: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 519: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 57: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 58: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 59: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 6: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 61: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 63: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 68: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 70: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 71: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 73: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 74: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 75: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 79: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 80: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 82: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 88: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 89: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 91: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 96: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 10: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 23: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 300: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 301: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 302: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 304: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 306: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 309: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 311: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 312: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 313: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 314: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 315: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 316: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 318: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 319: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 323: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 324: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 327: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 328: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 330: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 346: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 35: no PromoFull file listed
- … and 32 more
