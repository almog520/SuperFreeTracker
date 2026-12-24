# Promotion load

Generated 2026-12-24T10:03+00:00 by `backend/scripts/load_promos.py`.

Database: 41,596 promotions, 186,640 promotion items, 273,071 branch links, 307 MB. Removed 675 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 83/83 | 2026-12-24 | 90,527 | 82,992 | 6,746 | 6 | 0 | 0 | 320 |
| Rami Levy | 14/14 | 2026-12-24 | 20,178 | 16,294 | 141 | 275 | 8,842 | 0 | 72 |
| Victory | 15/15 | 2026-12-23 | 14,992 | 14,882 | 62 | 6,925 | 424 | 0 | 55 |
| Yochananof | 7/7 | 2026-12-24 | 8,963 | 8,643 | 93 | 148 | 0 | 0 | 30 |
| Osher Ad | 3/3 | 2026-12-24 | 2,522 | 2,519 | 0 | 68 | 1,341 | 0 | 13 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-23 | 50,256 | 47,120 | 1,509 | 343 | 79,217 | 0 | 112 |
| Hatzi Hinam | 8/8 | 2026-12-23 | 8,418 | 8,358 | 0 | 232 | 29,014 | 0 | 28 |
| Tiv Taam | 24/24 | 2026-12-24 | 22,907 | 22,703 | 12,794 | 133 | 0 | 0 | 146 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-24 | 2,317 | 2,317 | 0 | 706 | 0 | 0 | 26 |
| Fresh Market / Super Dosh | 11/31 | 2026-12-24 | 14,840 | 14,545 | 6 | 111 | 3,712 | 20 | 52 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 0 | 1 | 6 |
| City Market | 10/12 | 2026-12-24 | 907 | 907 | 0 | 19 | 0 | 2 | 33 |
| Super Bareket | 6/6 | 2026-12-24 | 4,203 | 4,201 | 0 | 80 | 0 | 0 | 22 |
| Keshet Teamim | 5/6 | 2026-12-24 | 10,690 | 9,859 | 1,909 | 75 | 3,436 | 1 | 30 |
| Good Pharm | 17/17 | 2026-12-24 | 6,238 | 5,974 | 0 | 110 | 0 | 0 | 56 |
| Super-Pharm | 10/10 | 2026-12-23 | 7,919 | 7,617 | 171 | 589 | 70 | 0 | 68 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,025 | 4,078 | 20.6 | 4,162 | 22.6 |
| Rami Levy | 50 חולון | 14,748 | 5,678 | 21.6 | 5,680 | 21.6 |
| Victory | 76 בת ים | 6,592 | 2,696 | 24.4 | 2,703 | 24.4 |
| Yochananof | 73 חולון המרכבה | 11,721 | 4,065 | 21.4 | 4,065 | 21.4 |
| Osher Ad | 25 ראשון לציון | 5,819 | 1,961 | 22.6 | 1,961 | 22.6 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,690 | 2,387 | 21.4 | 2,396 | 21.8 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,941 | 2,800 | 29.1 | 2,800 | 29.1 |
| Tiv Taam | 14 ראשון מזרח | 23,652 | 3,155 | 22.5 | 7,330 | 21.1 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,615 | 3,009 | 22.9 | 3,009 | 22.9 |
| Fresh Market / Super Dosh | 35 סופר דוש קניון בת ים | 13,723 | 4,542 | 22.8 | 4,542 | 22.8 |
| Super Yuda | 230 סופר יודה חולון | 5,550 | 1,021 | 23.7 | 1,021 | 23.7 |
| City Market | 11 נרקיסים | 4,819 | 809 | 29.2 | 809 | 29.2 |
| Super Bareket | 7 ראשון לציון בקר | 6,455 | 2,350 | 20.7 | 2,350 | 20.7 |
| Keshet Teamim | 24 ראשון לציון מערב | 22,024 | 5,047 | 17.7 | 6,640 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,308 | 1,324 | 25.9 | 1,324 | 25.9 |
| Super-Pharm | 141 סופר-פארם וייצמן חולון | 9,262 | 3,633 | 28.0 | 3,682 | 28.1 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 0 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 1 |
| keshet-teamim | club | מועדון הקמעונאי | Keshet Teamim club (מועדון הקמעונאי) | yes | 639 |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 8 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 14 |
| rami-levy | credit card | מועדון לקוחות אשראי | Rami Levy credit card | yes | 14 |
| shufersal | club | מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי | Shufersal club (מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי) | yes | 2 |
| shufersal | club | מועדון לקוחות של הקמעונאי | Shufersal club (מועדון לקוחות של הקמעונאי) | yes | 0 |
| shufersal | club | עמותת לשובע-אשראי & עמותת לשובע | Leshova charity members | no | 1 |
| shufersal | credit card | מועדון אשראי של הקמעונאי | Shufersal credit card | yes | 194 |
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 19 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,137 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 15 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 53 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 69 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 15 |

## Sample unknown item keys (one branch per chain)

- **Rami Levy**: `00000059092513`, `07290020449344`, `07290116059891`, `07290120094130`, `07290122884388`
- **Victory**: `07290002974239`, `07290019393641`, `07290019926948`, `victory:25675120044`, `victory:76840100125`
- **Osher Ad**: `00000072992357`, `06102026101342`, `07290020030252`, `07290118420651`, `07297619004991`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03609230417342`, `03664944431817`, `07290101111481`, `07296021145209`
- **Hatzi Hinam**: `00612477571763`, `07297010047153`, `07297449935502`, `07297449951144`, `07297449981387`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290015597722`, `07290110577636`, `07290119380046`, `fresh-market:200033`
- **Keshet Teamim**: `00000090076527`, `04810206006975`, `05907660925023`, `07290015381116`, `07742233635545`
- **Super-Pharm**: `00810023678663`, `00810023678670`, `08809543253360`, `08809543253377`, `08809543253506`

## Errors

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
- **Super Yuda**: chain failed: PortalError: cerberus: login rejected for user 'yuda_ho'
- **City Market**: city-market branch 18: no PromoFull file listed
- **City Market**: city-market branch 6: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 91: no PromoFull file listed
