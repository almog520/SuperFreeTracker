# Promotion load

Generated 2026-12-31T05:46+00:00 by `backend/scripts/load_promos.py`.

Database: 42,223 promotions, 189,870 promotion items, 266,081 branch links, 318 MB. Removed 0 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 84/84 | 2026-12-31 | 85,323 | 77,627 | 180 | 87 | 0 | 0 | 209 |
| Rami Levy | 14/14 | 2026-12-31 | 20,580 | 16,672 | 158 | 8 | 8,741 | 0 | 58 |
| Victory | 15/15 | 2026-12-30 | 14,927 | 14,832 | 66 | 6,795 | 393 | 0 | 36 |
| Yochananof | 7/7 | 2026-12-31 | 9,171 | 8,860 | 93 | 0 | 0 | 0 | 27 |
| Osher Ad | 0/3 |  | 0 | 0 | 0 | 0 | 0 | 3 | 4 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-30 | 47,498 | 44,391 | 1,390 | 6 | 77,279 | 0 | 71 |
| Hatzi Hinam | 8/8 | 2026-12-30 | 7,976 | 7,916 | 0 | 0 | 30,575 | 0 | 18 |
| Tiv Taam | 24/24 | 2026-12-31 | 23,036 | 22,855 | 12,893 | 104 | 0 | 0 | 149 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-31 | 2,399 | 2,399 | 0 | 128 | 0 | 0 | 17 |
| Fresh Market / Super Dosh | 11/31 | 2026-12-31 | 15,002 | 14,710 | 6 | 0 | 3,697 | 20 | 69 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 0 | 1 | 5 |
| City Market | 10/12 | 2026-12-31 | 1,016 | 1,016 | 0 | 3 | 0 | 2 | 22 |
| Super Bareket | 6/6 | 2026-12-31 | 4,172 | 4,170 | 0 | 7 | 0 | 0 | 15 |
| Keshet Teamim | 5/6 | 2026-12-31 | 10,683 | 9,849 | 1,915 | 0 | 3,354 | 1 | 23 |
| Good Pharm | 17/17 | 2026-12-31 | 6,869 | 6,604 | 0 | 8 | 0 | 0 | 38 |
| Super-Pharm | 10/10 | 2026-12-30 | 7,687 | 7,406 | 169 | 218 | 76 | 0 | 78 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,033 | 4,115 | 20.7 | 4,115 | 20.7 |
| Rami Levy | 50 חולון | 14,728 | 5,757 | 21.7 | 5,759 | 21.8 |
| Victory | 76 בת ים | 6,512 | 2,686 | 24.3 | 2,693 | 24.4 |
| Yochananof | 73 חולון המרכבה | 11,743 | 4,159 | 21.3 | 4,159 | 21.3 |
| Osher Ad | 25 ראשון לציון | 5,780 | 1,972 | 22.6 | 1,972 | 22.6 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,643 | 2,199 | 21.5 | 2,212 | 21.8 |
| Hatzi Hinam | 205 כל בו חצי חינם לחי | 11,097 | 2,761 | 27.9 | 2,761 | 27.9 |
| Tiv Taam | 14 ראשון מזרח | 23,875 | 3,175 | 22.5 | 7,387 | 21.2 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,587 | 3,063 | 22.8 | 3,063 | 22.8 |
| Fresh Market / Super Dosh | 35 סופר דוש קניון בת ים | 13,717 | 4,595 | 22.9 | 4,595 | 22.9 |
| Super Yuda | 230 סופר יודה חולון | 5,550 | 1,021 | 23.7 | 1,021 | 23.7 |
| City Market | 11 נרקיסים | 4,789 | 728 | 29.8 | 728 | 29.8 |
| Super Bareket | 6 תל אביב | 6,249 | 2,377 | 20.3 | 2,377 | 20.3 |
| Keshet Teamim | 24 ראשון לציון מערב | 22,172 | 5,047 | 17.7 | 6,650 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,343 | 156 | 31.7 | 156 | 31.7 |
| Super-Pharm | 136 סופר-פארם גאלרי רשל"צ | 9,711 | 3,573 | 27.0 | 3,635 | 27.3 |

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
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 32 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,147 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 17 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 43 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 58 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 15 |

## Sample unknown item keys (one branch per chain)

- **Rami Levy**: `00000059092513`, `07290020012807`, `07290116059884`, `07290120091634`, `07290122884395`
- **Victory**: `07290001715727`, `07290019393450`, `07290019393641`, `07290019393665`, `victory:25675120044`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03608144716244`, `03664944296850`, `07290100850909`, `07296021146411`
- **Hatzi Hinam**: `00612477571763`, `07297010014841`, `07297449917713`, `07297449949608`, `07297449980960`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290018091302`, `07290110577636`, `07290119376001`, `fresh-market:2198062`
- **Keshet Teamim**: `00000090076527`, `04810206006968`, `06258850032465`, `07290015781237`, `07745588669883`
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
