# Promotion load

Generated 2026-12-28T05:57+00:00 by `backend/scripts/load_promos.py`.

Database: 41,672 promotions, 186,046 promotion items, 265,774 branch links, 310 MB. Removed 141 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 84/84 | 2026-12-28 | 83,526 | 76,184 | 180 | 326 | 0 | 0 | 333 |
| Rami Levy | 14/14 | 2026-12-28 | 20,413 | 16,523 | 161 | 44 | 8,702 | 0 | 77 |
| Victory | 15/15 | 2026-12-27 | 16,068 | 15,973 | 66 | 6,945 | 466 | 0 | 59 |
| Yochananof | 7/7 | 2026-12-28 | 9,125 | 8,812 | 93 | 134 | 0 | 0 | 34 |
| Osher Ad | 0/3 |  | 0 | 0 | 0 | 0 | 0 | 3 | 2 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-27 | 47,690 | 44,556 | 1,390 | 36 | 77,613 | 0 | 118 |
| Hatzi Hinam | 8/8 | 2026-12-27 | 8,439 | 8,379 | 0 | 4 | 28,637 | 0 | 31 |
| Tiv Taam | 24/24 | 2026-12-28 | 22,980 | 22,777 | 12,864 | 125 | 0 | 0 | 157 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-28 | 2,381 | 2,381 | 0 | 138 | 1 | 0 | 28 |
| Fresh Market / Super Dosh | 11/31 | 2026-12-28 | 14,894 | 14,602 | 6 | 29 | 3,703 | 20 | 53 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 0 | 1 | 4 |
| City Market | 10/12 | 2026-12-28 | 1,020 | 1,020 | 0 | 7 | 0 | 2 | 36 |
| Super Bareket | 6/6 | 2026-12-28 | 4,205 | 4,203 | 0 | 23 | 0 | 0 | 24 |
| Keshet Teamim | 5/6 | 2026-12-28 | 10,685 | 9,851 | 1,915 | 2 | 3,380 | 1 | 36 |
| Good Pharm | 17/17 | 2026-12-28 | 6,766 | 6,502 | 0 | 90 | 0 | 0 | 62 |
| Super-Pharm | 10/10 | 2026-12-27 | 7,872 | 7,571 | 172 | 222 | 69 | 0 | 78 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,016 | 4,072 | 20.5 | 4,072 | 20.5 |
| Rami Levy | 50 חולון | 14,718 | 5,689 | 21.6 | 5,691 | 21.7 |
| Victory | 76 בת ים | 6,546 | 2,734 | 24.6 | 2,740 | 24.6 |
| Yochananof | 73 חולון המרכבה | 11,703 | 4,114 | 21.3 | 4,114 | 21.3 |
| Osher Ad | 25 ראשון לציון | 5,815 | 1,963 | 22.7 | 1,963 | 22.7 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,656 | 2,199 | 21.5 | 2,212 | 21.8 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,952 | 2,762 | 29.1 | 2,762 | 29.1 |
| Tiv Taam | 14 ראשון מזרח | 23,734 | 3,168 | 22.5 | 7,365 | 21.2 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,673 | 3,063 | 22.9 | 3,063 | 22.9 |
| Fresh Market / Super Dosh | 35 סופר דוש קניון בת ים | 13,714 | 4,550 | 22.8 | 4,550 | 22.8 |
| Super Yuda | 230 סופר יודה חולון | 5,550 | 1,021 | 23.7 | 1,021 | 23.7 |
| City Market | 11 נרקיסים | 4,827 | 803 | 29.3 | 803 | 29.3 |
| Super Bareket | 7 ראשון לציון בקר | 6,447 | 2,362 | 20.6 | 2,362 | 20.6 |
| Keshet Teamim | 24 ראשון לציון מערב | 22,098 | 5,035 | 17.7 | 6,634 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,326 | 1,352 | 26.3 | 1,352 | 26.3 |
| Super-Pharm | 136 סופר-פארם גאלרי רשל"צ | 9,695 | 3,553 | 27.0 | 3,614 | 27.2 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 1 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 0 |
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

- **Rami Levy**: `00000059092513`, `07290019509431`, `07290116059785`, `07290119670000`, `07290122884357`
- **Victory**: `07290001715727`, `07290019393641`, `07290020364807`, `08019428009207`, `victory:3405204`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03608144716244`, `03664944220619`, `07290019980025`, `07296021145162`
- **Hatzi Hinam**: `00612477571763`, `07297449900791`, `07297449935953`, `07297449951335`, `07297449981455`
- **Super Sapir (incl. Neto Hischon)**: `neto-hischon:33617000309`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290015597722`, `07290110577636`, `07290119380046`, `fresh-market:200033`
- **Keshet Teamim**: `00000090076527`, `04810206006968`, `05901064778513`, `07290015381932`, `07742233635545`
- **Super-Pharm**: `00810023678663`, `00810023678670`, `08809543253360`, `08809543253377`, `08809543253506`

## Errors

- **Osher Ad**: osher-ad branch 24: no PromoFull file listed
- **Osher Ad**: osher-ad branch 25: no PromoFull file listed
- **Osher Ad**: osher-ad branch 32: no PromoFull file listed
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
