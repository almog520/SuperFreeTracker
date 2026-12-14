# Promotion load

Generated 2026-12-14T21:24+00:00 by `backend/scripts/load_promos.py`.

Database: 39,528 promotions, 187,501 promotion items, 263,055 branch links, 273 MB. Removed 0 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 82/82 | 2026-12-14 | 85,209 | 78,735 | 177 | 5,357 | 79 | 0 | 314 |
| Rami Levy | 14/14 | 2026-12-14 | 19,746 | 15,881 | 116 | 38 | 6,022 | 0 | 75 |
| Victory | 15/15 | 2026-12-14 | 15,865 | 15,748 | 42 | 6,769 | 524 | 0 | 62 |
| Yochananof | 7/7 | 2026-12-14 | 8,741 | 8,576 | 92 | 84 | 108 | 0 | 30 |
| Osher Ad | 3/3 | 2026-12-14 | 2,417 | 2,414 | 0 | 0 | 1,327 | 0 | 14 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-14 | 47,030 | 44,393 | 1,260 | 333 | 80,463 | 0 | 133 |
| Hatzi Hinam | 8/8 | 2026-12-14 | 7,733 | 7,672 | 0 | 1 | 29,868 | 0 | 31 |
| Tiv Taam | 24/24 | 2026-12-14 | 22,805 | 22,618 | 12,702 | 394 | 783 | 0 | 164 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-14 | 2,140 | 2,140 | 0 | 70 | 0 | 0 | 27 |
| Fresh Market / Super Dosh | 11/31 | 2026-12-14 | 14,623 | 14,393 | 6 | 316 | 3,796 | 20 | 53 |
| Super Yuda | 17/17 | 2026-12-14 | 7,157 | 7,073 | 0 | 28 | 3,264 | 0 | 62 |
| City Market | 10/12 | 2026-12-14 | 881 | 881 | 0 | 0 | 0 | 2 | 36 |
| Super Bareket | 6/6 | 2026-12-14 | 4,127 | 4,124 | 0 | 0 | 0 | 0 | 23 |
| Keshet Teamim | 5/6 | 2026-12-14 | 10,555 | 10,454 | 0 | 113 | 4,532 | 1 | 31 |
| Good Pharm | 17/17 | 2026-12-14 | 5,843 | 5,627 | 0 | 0 | 0 | 0 | 62 |
| Super-Pharm | 10/10 | 2026-12-13 | 8,183 | 8,035 | 182 | 4,789 | 90,956 | 0 | 99 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,036 | 4,199 | 21.5 | 4,212 | 21.7 |
| Rami Levy | 50 חולון | 14,781 | 5,602 | 22.7 | 5,610 | 22.8 |
| Victory | 76 בת ים | 6,652 | 2,706 | 24.1 | 2,709 | 24.1 |
| Yochananof | 73 חולון המרכבה | 11,766 | 4,112 | 22.7 | 4,112 | 22.7 |
| Osher Ad | 25 ראשון לציון | 5,879 | 1,923 | 22.1 | 1,923 | 22.1 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,682 | 2,266 | 25.3 | 2,276 | 25.6 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,815 | 2,620 | 28.9 | 2,620 | 28.9 |
| Tiv Taam | 14 ראשון מזרח | 23,588 | 3,121 | 26.4 | 7,283 | 22.9 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,700 | 2,733 | 21.7 | 2,733 | 21.7 |
| Fresh Market / Super Dosh | 35 סופר דוש קניון בת ים | 13,709 | 4,520 | 23.3 | 4,520 | 23.3 |
| Super Yuda | 230 סופר יודה חולון | 5,553 | 998 | 23.9 | 998 | 23.9 |
| City Market | 11 נרקיסים | 4,874 | 820 | 28.8 | 820 | 28.8 |
| Super Bareket | 7 ראשון לציון בקר | 6,542 | 2,369 | 20.4 | 2,369 | 20.4 |
| Keshet Teamim | 24 ראשון לציון מערב | 21,963 | 7,048 | 21.3 | 7,048 | 21.3 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,308 | 1,204 | 29.6 | 1,204 | 29.6 |
| Super-Pharm | 136 סופר-פארם גאלרי רשל"צ | 9,655 | 3,064 | 34.8 | 3,116 | 34.9 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 0 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 1 |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 7 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 11 |
| rami-levy | credit card | מועדון לקוחות אשראי | Rami Levy credit card | yes | 12 |
| shufersal | club | עמותת לשובע-אשראי & עמותת לשובע | Leshova charity members | no | 1 |
| shufersal | credit card | מועדון אשראי של הקמעונאי | Shufersal credit card | yes | 12 |
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 20 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,109 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 10 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 54 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 69 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 14 |

## Sample unknown item keys (one branch per chain)

- **Shufersal**: `shufersal:8464604`
- **Rami Levy**: `00000059092513`, `07290018566633`, `07290116055596`, `07290118666813`, `07290121048231`
- **Victory**: `07290002974239`, `07290019393634`, `07290019926948`, `07290114320252`, `victory:25675120037`
- **Yochananof**: `00883314105193`, `07290013021069`, `07290018071434`, `07290107944724`, `07290123374482`
- **Osher Ad**: `00000072992357`, `06369469830172`, `07290020030252`, `07290118379133`, `07297619005028`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03609231257725`, `03664944221043`, `07290019742531`, `07296021145162`
- **Hatzi Hinam**: `00000087311396`, `07297010036447`, `07297449935007`, `07297449950642`, `07297449980984`
- **Tiv Taam**: `00654749351550`, `07290013014887`, `07290017242835`, `08016744802024`, `08016744807340`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290015597722`, `07290111091995`, `07290120870437`, `fresh-market:2202066`
- **Super Yuda**: `00000072992357`, `07290015129763`, `07290110552220`, `07290115674699`, `07290119380343`
- **Keshet Teamim**: `00000090076527`, `04820185234498`, `06952514201289`, `07622210544179`, `keshet-teamim:9150`
- **Super-Pharm**: `00000030145382`, `00887167540170`, `03348901750059`, `04064941049180`, `07290122859867`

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
- **City Market**: city-market branch 18: no PromoFull file listed
- **City Market**: city-market branch 6: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 91: no PromoFull file listed
