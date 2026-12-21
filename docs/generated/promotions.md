# Promotion load

Generated 2026-12-21T05:45+00:00 by `backend/scripts/load_promos.py`.

Database: 41,155 promotions, 184,589 promotion items, 270,805 branch links, 290 MB. Removed 140 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 83/83 | 2026-12-21 | 89,575 | 82,043 | 6,282 | 1,127 | 0 | 0 | 328 |
| Rami Levy | 0/14 |  | 0 | 0 | 0 | 0 | 0 | 14 | 4 |
| Victory | 15/15 | 2026-12-20 | 16,007 | 15,942 | 56 | 6,983 | 502 | 0 | 56 |
| Yochananof | 0/7 |  | 0 | 0 | 0 | 0 | 0 | 7 | 2 |
| Osher Ad | 0/3 |  | 0 | 0 | 0 | 0 | 0 | 3 | 2 |
| Yeinot Bitan / Carrefour | 27/28 | 2026-12-20 | 47,663 | 44,549 | 1,371 | 74 | 76,973 | 1 | 112 |
| Hatzi Hinam | 8/8 | 2026-12-20 | 7,936 | 7,875 | 0 | 29 | 29,068 | 0 | 29 |
| Tiv Taam | 0/24 |  | 0 | 0 | 0 | 0 | 0 | 24 | 2 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-21 | 2,236 | 2,236 | 0 | 166 | 0 | 0 | 27 |
| Fresh Market / Super Dosh | 0/31 |  | 0 | 0 | 0 | 0 | 0 | 31 | 2 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 0 | 1 | 4 |
| City Market | 10/12 | 2026-12-21 | 907 | 907 | 0 | 6 | 0 | 2 | 35 |
| Super Bareket | 6/6 | 2026-12-21 | 4,173 | 4,170 | 0 | 30 | 0 | 0 | 23 |
| Keshet Teamim | 2/6 | 2026-12-21 | 4,766 | 4,360 | 636 | 12 | 1,612 | 4 | 13 |
| Good Pharm | 17/17 | 2026-12-21 | 6,051 | 5,788 | 0 | 16 | 0 | 0 | 60 |
| Super-Pharm | 10/10 | 2026-12-20 | 7,886 | 7,594 | 171 | 211 | 72 | 0 | 73 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,023 | 4,061 | 20.6 | 4,148 | 22.6 |
| Rami Levy | 50 חולון | 14,784 | 5,583 | 21.5 | 5,585 | 21.6 |
| Victory | 76 בת ים | 6,603 | 2,739 | 24.7 | 2,745 | 24.7 |
| Yochananof | 73 חולון המרכבה | 11,776 | 4,012 | 21.4 | 4,012 | 21.4 |
| Osher Ad | 25 ראשון לציון | 5,849 | 1,906 | 22.5 | 1,906 | 22.5 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,682 | 2,323 | 21.3 | 2,332 | 21.6 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,886 | 2,692 | 29.1 | 2,692 | 29.1 |
| Tiv Taam | 14 ראשון מזרח | 23,615 | 3,121 | 22.3 | 7,288 | 21.1 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,742 | 2,976 | 22.4 | 2,976 | 22.4 |
| Fresh Market / Super Dosh | 10 היפר דודו באר יעקב | 10,541 | 3,737 | 22.6 | 3,737 | 22.6 |
| Super Yuda | 230 סופר יודה חולון | 5,550 | 1,021 | 23.7 | 1,021 | 23.7 |
| City Market | 11 נרקיסים | 4,846 | 813 | 29.1 | 813 | 29.1 |
| Super Bareket | 7 ראשון לציון בקר | 6,550 | 2,352 | 20.5 | 2,352 | 20.5 |
| Keshet Teamim | 24 ראשון לציון מערב | 21,951 | 5,007 | 17.7 | 6,600 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,298 | 1,286 | 25.9 | 1,286 | 25.9 |
| Super-Pharm | 141 סופר-פארם וייצמן חולון | 9,267 | 3,632 | 28.0 | 3,681 | 28.1 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 0 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 1 |
| keshet-teamim | club | מועדון הקמעונאי | Keshet Teamim club (מועדון הקמעונאי) | yes | 640 |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 8 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 12 |
| rami-levy | credit card | מועדון לקוחות אשראי | Rami Levy credit card | yes | 12 |
| shufersal | club | מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי | Shufersal club (מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי) | yes | 2 |
| shufersal | club | מועדון לקוחות של הקמעונאי | Shufersal club (מועדון לקוחות של הקמעונאי) | yes | 0 |
| shufersal | club | עמותת לשובע-אשראי & עמותת לשובע | Leshova charity members | no | 1 |
| shufersal | credit card | מועדון אשראי של הקמעונאי | Shufersal credit card | yes | 155 |
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 19 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,122 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 15 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 52 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 67 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 15 |

## Sample unknown item keys (one branch per chain)

- **Victory**: `05061116737094`, `07290019393641`, `07290020364753`, `07290114320276`, `victory:25675120044`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03609231257725`, `03664944362555`, `07290100850909`, `07296021145209`
- **Hatzi Hinam**: `00612477571763`, `07297010046903`, `07297449935311`, `07297449950970`, `07297449981196`
- **Keshet Teamim**: `00000090076527`, `04810206007002`, `06258850032465`, `07290015381116`, `07742230478893`
- **Super-Pharm**: `00810023678663`, `00810023678670`, `08809543253360`, `08809543253377`, `08809543253506`

## Errors

- **Rami Levy**: rami-levy branch 43: no PromoFull file listed
- **Rami Levy**: rami-levy branch 45: no PromoFull file listed
- **Rami Levy**: rami-levy branch 50: no PromoFull file listed
- **Rami Levy**: rami-levy branch 708: no PromoFull file listed
- **Rami Levy**: rami-levy branch 713: no PromoFull file listed
- **Rami Levy**: rami-levy branch 718: no PromoFull file listed
- **Rami Levy**: rami-levy branch 729: no PromoFull file listed
- **Rami Levy**: rami-levy branch 730: no PromoFull file listed
- **Rami Levy**: rami-levy branch 731: no PromoFull file listed
- **Rami Levy**: rami-levy branch 733: no PromoFull file listed
- **Rami Levy**: rami-levy branch 734: no PromoFull file listed
- **Rami Levy**: rami-levy branch 735: no PromoFull file listed
- **Rami Levy**: rami-levy branch 736: no PromoFull file listed
- **Rami Levy**: rami-levy branch 737: no PromoFull file listed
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
- **Yeinot Bitan / Carrefour**: yeinot-bitan: 1 branches not in the Kaggle promo file (63)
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
- … and 27 more
