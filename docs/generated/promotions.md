# Promotion load

Generated 2026-12-28T23:52+00:00 by `backend/scripts/load_promos.py`.

Database: 41,828 promotions, 186,672 promotion items, 266,297 branch links, 312 MB. Removed 30 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 84/84 | 2026-12-28 | 83,526 | 76,184 | 180 | 6 | 0 | 0 | 258 |
| Rami Levy | 14/14 | 2026-12-29 | 20,643 | 16,748 | 158 | 95 | 8,720 | 0 | 56 |
| Victory | 15/15 | 2026-12-28 | 15,982 | 15,887 | 66 | 6,754 | 452 | 0 | 45 |
| Yochananof | 7/7 | 2026-12-29 | 9,370 | 9,027 | 93 | 149 | 0 | 0 | 24 |
| Osher Ad | 0/3 |  | 0 | 0 | 0 | 0 | 0 | 3 | 2 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-28 | 47,746 | 44,607 | 1,390 | 44 | 77,698 | 0 | 88 |
| Hatzi Hinam | 8/8 | 2026-12-28 | 8,389 | 8,329 | 0 | 232 | 28,598 | 0 | 23 |
| Tiv Taam | 0/24 |  | 0 | 0 | 0 | 0 | 0 | 24 | 2 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-28 | 2,381 | 2,381 | 0 | 14 | 0 | 0 | 23 |
| Fresh Market / Super Dosh | 10/31 | 2026-12-29 | 14,152 | 13,879 | 6 | 104 | 3,416 | 21 | 37 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 0 | 1 | 4 |
| City Market | 10/12 | 2026-12-28 | 1,020 | 1,020 | 0 | 0 | 0 | 2 | 29 |
| Super Bareket | 6/6 | 2026-12-28 | 4,205 | 4,203 | 0 | 0 | 0 | 0 | 24 |
| Keshet Teamim | 4/6 | 2026-12-29 | 8,790 | 8,158 | 1,915 | 18 | 2,751 | 2 | 17 |
| Good Pharm | 17/17 | 2026-12-28 | 6,766 | 6,502 | 0 | 0 | 0 | 0 | 49 |
| Super-Pharm | 10/10 | 2026-12-28 | 7,843 | 7,545 | 172 | 232 | 69 | 0 | 45 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,016 | 4,072 | 20.5 | 4,072 | 20.5 |
| Rami Levy | 50 חולון | 14,714 | 5,726 | 21.6 | 5,728 | 21.7 |
| Victory | 76 בת ים | 6,541 | 2,737 | 24.6 | 2,743 | 24.6 |
| Yochananof | 73 חולון המרכבה | 11,717 | 4,165 | 21.4 | 4,165 | 21.4 |
| Osher Ad | 25 ראשון לציון | 5,807 | 1,959 | 22.6 | 1,959 | 22.6 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,636 | 2,201 | 21.5 | 2,214 | 21.8 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,947 | 2,769 | 29.2 | 2,769 | 29.2 |
| Tiv Taam | 14 ראשון מזרח | 23,734 | 3,168 | 22.5 | 7,365 | 21.2 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,647 | 3,064 | 22.8 | 3,064 | 22.8 |
| Fresh Market / Super Dosh | 35 סופר דוש קניון בת ים | 13,718 | 4,598 | 22.9 | 4,598 | 22.9 |
| Super Yuda | 230 סופר יודה חולון | 5,550 | 1,021 | 23.7 | 1,021 | 23.7 |
| City Market | 11 נרקיסים | 4,827 | 803 | 29.3 | 803 | 29.3 |
| Super Bareket | 7 ראשון לציון בקר | 6,447 | 2,362 | 20.6 | 2,362 | 20.6 |
| Keshet Teamim | 24 ראשון לציון מערב | 22,131 | 5,047 | 17.7 | 6,649 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,326 | 1,352 | 26.3 | 1,352 | 26.3 |
| Super-Pharm | 136 סופר-פארם גאלרי רשל"צ | 9,686 | 3,554 | 27.0 | 3,615 | 27.2 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 0 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 1 |
| keshet-teamim | club | מועדון הקמעונאי | Keshet Teamim club (מועדון הקמעונאי) | yes | 641 |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 9 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 15 |
| rami-levy | credit card | מועדון לקוחות אשראי | Rami Levy credit card | yes | 16 |
| shufersal | club | מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי | Shufersal club (מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי) | yes | 2 |
| shufersal | club | מועדון לקוחות של הקמעונאי | Shufersal club (מועדון לקוחות של הקמעונאי) | yes | 0 |
| shufersal | club | עמותת לשובע-אשראי & עמותת לשובע | Leshova charity members | no | 1 |
| shufersal | credit card | מועדון אשראי של הקמעונאי | Shufersal credit card | yes | 190 |
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 19 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,150 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 17 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 49 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 65 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 15 |

## Sample unknown item keys (one branch per chain)

- **Rami Levy**: `00000059092513`, `07290020449337`, `07290116059884`, `07290120091634`, `07290122884357`
- **Victory**: `07290001715727`, `07290019393634`, `07290019393665`, `07290020452764`, `08019428009207`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03608144716268`, `03664944220695`, `07290020264305`, `07296021145209`
- **Hatzi Hinam**: `00612477571763`, `07297449900777`, `07297449935946`, `07297449951335`, `07297449981455`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290011126940`, `07290110556570`, `07290119374007`, `fresh-market:16000548602`
- **Keshet Teamim**: `00000090076527`, `04650068346082`, `04823086117402`, `06935718266414`, `07622210544179`
- **Super-Pharm**: `00810023678663`, `00810023678670`, `08809543253360`, `08809543253377`, `08809543253506`

## Errors

- **Osher Ad**: osher-ad branch 24: no PromoFull file listed
- **Osher Ad**: osher-ad branch 25: no PromoFull file listed
- **Osher Ad**: osher-ad branch 32: no PromoFull file listed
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
- **Fresh Market / Super Dosh**: fresh-market branch 41: no PromoFull file listed
- **Super Yuda**: chain failed: PortalError: cerberus: login rejected for user 'yuda_ho'
- **City Market**: city-market branch 18: no PromoFull file listed
- **City Market**: city-market branch 6: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 104: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 91: no PromoFull file listed
