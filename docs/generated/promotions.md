# Promotion load

Generated 2026-12-15T06:55+00:00 by `backend/scripts/load_promos.py`.

Database: 40,238 promotions, 190,680 promotion items, 264,060 branch links, 278 MB. Removed 4 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 82/82 | 2026-12-15 | 85,736 | 78,309 | 179 | 5,607 | 0 | 0 | 209 |
| Rami Levy | 14/14 | 2026-12-15 | 19,805 | 15,867 | 116 | 377 | 8,732 | 0 | 46 |
| Victory | 15/15 | 2026-12-14 | 15,865 | 15,740 | 42 | 6,852 | 524 | 0 | 37 |
| Yochananof | 7/7 | 2026-12-15 | 9,027 | 8,661 | 92 | 310 | 0 | 0 | 21 |
| Osher Ad | 3/3 | 2026-12-15 | 2,376 | 2,373 | 0 | 11 | 1,321 | 0 | 13 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-14 | 47,065 | 43,955 | 1,262 | 1,279 | 80,416 | 0 | 74 |
| Hatzi Hinam | 8/8 | 2026-12-14 | 7,740 | 7,676 | 0 | 808 | 29,820 | 0 | 19 |
| Tiv Taam | 24/24 | 2026-12-15 | 22,827 | 22,624 | 12,728 | 1,095 | 0 | 0 | 104 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-15 | 2,177 | 2,177 | 0 | 5,881 | 0 | 0 | 17 |
| Fresh Market / Super Dosh | 11/31 | 2026-12-15 | 14,660 | 14,343 | 6 | 266 | 3,789 | 20 | 37 |
| Super Yuda | 17/17 | 2026-12-15 | 7,170 | 7,118 | 0 | 85 | 3,252 | 0 | 46 |
| City Market | 10/12 | 2026-12-15 | 879 | 879 | 0 | 13 | 0 | 2 | 22 |
| Super Bareket | 6/6 | 2026-12-15 | 4,241 | 4,238 | 0 | 140 | 0 | 0 | 15 |
| Keshet Teamim | 5/6 | 2026-12-15 | 10,615 | 9,778 | 1,899 | 96 | 3,458 | 1 | 22 |
| Good Pharm | 17/17 | 2026-12-15 | 5,605 | 5,377 | 0 | 648 | 0 | 0 | 39 |
| Super-Pharm | 10/10 | 2026-12-14 | 8,272 | 7,969 | 182 | 4,285 | 84 | 0 | 52 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,046 | 4,188 | 21.1 | 4,188 | 21.1 |
| Rami Levy | 50 חולון | 14,766 | 5,524 | 21.4 | 5,532 | 21.5 |
| Victory | 76 בת ים | 6,652 | 2,710 | 24.2 | 2,713 | 24.2 |
| Yochananof | 73 חולון המרכבה | 11,754 | 4,057 | 21.5 | 4,057 | 21.5 |
| Osher Ad | 25 ראשון לציון | 5,868 | 1,897 | 22.0 | 1,897 | 22.0 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,682 | 2,223 | 24.7 | 2,233 | 25.0 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,815 | 2,516 | 29.2 | 2,516 | 29.2 |
| Tiv Taam | 14 ראשון מזרח | 23,581 | 3,131 | 22.3 | 7,299 | 21.1 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,671 | 2,890 | 22.3 | 2,890 | 22.3 |
| Fresh Market / Super Dosh | 10 היפר דודו באר יעקב | 10,513 | 3,752 | 22.6 | 3,752 | 22.6 |
| Super Yuda | 230 סופר יודה חולון | 5,557 | 1,024 | 23.7 | 1,024 | 23.7 |
| City Market | 11 נרקיסים | 4,882 | 821 | 28.9 | 821 | 28.9 |
| Super Bareket | 7 ראשון לציון בקר | 6,521 | 2,343 | 20.4 | 2,343 | 20.4 |
| Keshet Teamim | 24 ראשון לציון מערב | 21,976 | 5,024 | 17.7 | 6,622 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,323 | 1,274 | 26.5 | 1,274 | 26.5 |
| Super-Pharm | 136 סופר-פארם גאלרי רשל"צ | 9,643 | 3,546 | 27.3 | 3,598 | 27.4 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 0 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 1 |
| keshet-teamim | club | מועדון הקמעונאי | Keshet Teamim club (מועדון הקמעונאי) | yes | 634 |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 7 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 11 |
| rami-levy | credit card | מועדון לקוחות אשראי | Rami Levy credit card | yes | 12 |
| shufersal | club | עמותת לשובע-אשראי & עמותת לשובע | Leshova charity members | no | 1 |
| shufersal | credit card | מועדון אשראי של הקמעונאי | Shufersal credit card | yes | 12 |
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 20 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,114 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 10 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 54 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 69 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 14 |

## Sample unknown item keys (one branch per chain)

- **Rami Levy**: `00000059092513`, `07290108468106`, `07290116518305`, `07290120120457`, `07290122884470`
- **Victory**: `07290002974239`, `07290019393634`, `07290019926948`, `07290114320252`, `victory:25675120037`
- **Osher Ad**: `00000072992357`, `06112017105143`, `07290020030252`, `07290117901205`, `07297619005004`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03609231257718`, `03664944220695`, `07290019816355`, `07296021145179`
- **Hatzi Hinam**: `00000087311396`, `07297010036447`, `07297449935007`, `07297449950642`, `07297449980984`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290015528412`, `07290110579111`, `07290120870437`, `fresh-market:2202066`
- **Super Yuda**: `00000072992357`, `07290014762756`, `07290110329822`, `07290115671179`, `07290119375257`
- **Keshet Teamim**: `00000090076527`, `04810206007019`, `06377466889338`, `07290015381932`, `07742230478893`
- **Super-Pharm**: `00737052993546`, `07290122853063`, `08809543253377`, `08809543253537`, `super-pharm:85715962805`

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
