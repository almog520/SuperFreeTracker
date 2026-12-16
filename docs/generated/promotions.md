# Promotion load

Generated 2026-12-16T06:07+00:00 by `backend/scripts/load_promos.py`.

Database: 40,573 promotions, 191,607 promotion items, 265,296 branch links, 282 MB. Removed 0 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 81/81 | 2026-12-16 | 84,101 | 76,921 | 249 | 240 | 0 | 0 | 320 |
| Rami Levy | 14/14 | 2026-12-16 | 19,660 | 15,841 | 116 | 0 | 8,779 | 0 | 92 |
| Victory | 15/15 | 2026-12-15 | 15,562 | 15,452 | 44 | 6,735 | 453 | 0 | 59 |
| Yochananof | 7/7 | 2026-12-16 | 8,835 | 8,506 | 92 | 0 | 0 | 0 | 46 |
| Osher Ad | 0/3 |  | 0 | 0 | 0 | 0 | 0 | 3 | 4 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-15 | 48,663 | 45,597 | 1,297 | 8 | 80,250 | 0 | 120 |
| Hatzi Hinam | 8/8 | 2026-12-15 | 7,788 | 7,727 | 0 | 8 | 29,418 | 0 | 30 |
| Tiv Taam | 24/24 | 2026-12-16 | 22,831 | 22,627 | 12,735 | 104 | 0 | 0 | 160 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-16 | 2,256 | 2,256 | 0 | 12 | 0 | 0 | 27 |
| Fresh Market / Super Dosh | 11/31 | 2026-12-16 | 14,698 | 14,376 | 6 | 0 | 3,790 | 20 | 79 |
| Super Yuda | 17/17 | 2026-12-16 | 7,180 | 7,128 | 0 | 30 | 3,227 | 0 | 113 |
| City Market | 10/12 | 2026-12-16 | 881 | 881 | 0 | 0 | 0 | 2 | 35 |
| Super Bareket | 6/6 | 2026-12-16 | 4,155 | 4,152 | 0 | 34 | 0 | 0 | 24 |
| Keshet Teamim | 5/6 | 2026-12-16 | 10,648 | 9,807 | 1,896 | 12 | 3,456 | 1 | 75 |
| Good Pharm | 17/17 | 2026-12-16 | 5,935 | 5,686 | 0 | 22 | 0 | 0 | 60 |
| Super-Pharm | 10/10 | 2026-12-15 | 8,293 | 7,989 | 183 | 246 | 84 | 0 | 81 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,045 | 4,195 | 21.1 | 4,195 | 21.1 |
| Rami Levy | 50 חולון | 14,766 | 5,540 | 21.4 | 5,548 | 21.5 |
| Victory | 76 בת ים | 6,648 | 2,729 | 24.2 | 2,733 | 24.2 |
| Yochananof | 73 חולון המרכבה | 11,739 | 4,051 | 21.6 | 4,051 | 21.6 |
| Osher Ad | 25 ראשון לציון | 5,868 | 1,917 | 22.2 | 1,917 | 22.2 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,659 | 2,262 | 21.7 | 2,272 | 22.0 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,828 | 2,619 | 29.0 | 2,619 | 29.0 |
| Tiv Taam | 14 ראשון מזרח | 23,591 | 3,129 | 22.3 | 7,300 | 21.1 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,683 | 2,940 | 22.6 | 2,940 | 22.6 |
| Fresh Market / Super Dosh | 10 היפר דודו באר יעקב | 10,517 | 3,756 | 22.6 | 3,756 | 22.6 |
| Super Yuda | 230 סופר יודה חולון | 5,554 | 1,020 | 23.7 | 1,020 | 23.7 |
| City Market | 11 נרקיסים | 4,892 | 824 | 29.0 | 824 | 29.0 |
| Super Bareket | 7 ראשון לציון בקר | 6,543 | 2,348 | 20.5 | 2,348 | 20.5 |
| Keshet Teamim | 24 ראשון לציון מערב | 21,980 | 5,028 | 17.7 | 6,621 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,320 | 1,258 | 26.4 | 1,258 | 26.4 |
| Super-Pharm | 136 סופר-פארם גאלרי רשל"צ | 9,663 | 3,531 | 27.3 | 3,583 | 27.4 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 1 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 0 |
| keshet-teamim | club | מועדון הקמעונאי | Keshet Teamim club (מועדון הקמעונאי) | yes | 635 |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 7 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 11 |
| rami-levy | credit card | מועדון לקוחות אשראי | Rami Levy credit card | yes | 12 |
| shufersal | club | עמותת לשובע-אשראי & עמותת לשובע | Leshova charity members | no | 1 |
| shufersal | credit card | מועדון אשראי של הקמעונאי | Shufersal credit card | yes | 16 |
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 20 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,115 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 11 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 55 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 70 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 14 |

## Sample unknown item keys (one branch per chain)

- **Rami Levy**: `00000059092513`, `07290020849243`, `07290116059921`, `07290120120310`, `07290122884425`
- **Victory**: `07290002974239`, `07290019393634`, `07290019393665`, `07290112012753`, `victory:25675120068`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03609231257718`, `03664944220695`, `07290019980018`, `07296021145209`
- **Hatzi Hinam**: `00612477571763`, `07297010046965`, `07297449935366`, `07297449950949`, `07297449981172`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290014525023`, `07290110577636`, `07290119380831`, `fresh-market:200033`
- **Super Yuda**: `00000072992357`, `07290014762756`, `07290110329822`, `07290115671179`, `07290119375257`
- **Keshet Teamim**: `00000090076527`, `04810206007019`, `06377466889338`, `07290015781237`, `07742230558960`
- **Super-Pharm**: `00737052993546`, `07290122853063`, `08809543253377`, `08809543253537`, `super-pharm:85715962805`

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
- **City Market**: city-market branch 18: no PromoFull file listed
- **City Market**: city-market branch 6: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 91: no PromoFull file listed
