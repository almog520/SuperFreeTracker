# Promotion load

Generated 2026-12-16T22:28+00:00 by `backend/scripts/load_promos.py`.

Database: 40,659 promotions, 191,874 promotion items, 265,463 branch links, 282 MB. Removed 0 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 82/82 | 2026-12-16 | 85,495 | 78,191 | 250 | 6 | 0 | 0 | 280 |
| Rami Levy | 11/14 | 2026-12-17 | 15,407 | 12,384 | 89 | 208 | 6,782 | 3 | 64 |
| Victory | 15/15 | 2026-12-15 | 15,562 | 15,452 | 44 | 6,735 | 453 | 0 | 50 |
| Yochananof | 7/7 | 2026-12-16 | 8,835 | 8,506 | 92 | 0 | 0 | 0 | 32 |
| Osher Ad | 0/3 |  | 0 | 0 | 0 | 0 | 0 | 3 | 2 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-15 | 48,663 | 45,597 | 1,297 | 6 | 80,250 | 0 | 100 |
| Hatzi Hinam | 8/8 | 2026-12-15 | 7,788 | 7,727 | 0 | 8 | 29,418 | 0 | 26 |
| Tiv Taam | 24/24 | 2026-12-16 | 22,831 | 22,627 | 12,735 | 104 | 0 | 0 | 142 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-16 | 2,256 | 2,256 | 0 | 12 | 0 | 0 | 23 |
| Fresh Market / Super Dosh | 11/31 | 2026-12-17 | 14,716 | 14,409 | 6 | 31 | 3,780 | 20 | 50 |
| Super Yuda | 17/17 | 2026-12-16, 2026-12-17 | 7,180 | 7,128 | 0 | 30 | 3,227 | 0 | 55 |
| City Market | 10/12 | 2026-12-16 | 881 | 881 | 0 | 0 | 0 | 2 | 30 |
| Super Bareket | 6/6 | 2026-12-16 | 4,155 | 4,152 | 0 | 0 | 0 | 0 | 20 |
| Keshet Teamim | 3/6 | 2026-12-17 | 7,660 | 7,045 | 1,264 | 9 | 2,490 | 3 | 20 |
| Good Pharm | 17/17 | 2026-12-16 | 5,935 | 5,686 | 0 | 0 | 0 | 0 | 52 |
| Super-Pharm | 10/10 | 2026-12-15 | 8,293 | 7,989 | 183 | 246 | 84 | 0 | 56 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,045 | 4,195 | 21.1 | 4,195 | 21.1 |
| Rami Levy | 50 חולון | 14,785 | 5,618 | 21.6 | 5,626 | 21.7 |
| Victory | 76 בת ים | 6,648 | 2,729 | 24.2 | 2,733 | 24.2 |
| Yochananof | 73 חולון המרכבה | 11,739 | 4,051 | 21.6 | 4,051 | 21.6 |
| Osher Ad | 25 ראשון לציון | 5,867 | 1,920 | 22.5 | 1,920 | 22.5 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,659 | 2,262 | 21.7 | 2,272 | 22.0 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,828 | 2,619 | 29.0 | 2,619 | 29.0 |
| Tiv Taam | 14 ראשון מזרח | 23,591 | 3,118 | 22.3 | 7,289 | 21.1 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,683 | 2,940 | 22.6 | 2,940 | 22.6 |
| Fresh Market / Super Dosh | 35 סופר דוש קניון בת ים | 13,714 | 4,530 | 22.7 | 4,530 | 22.7 |
| Super Yuda | 230 סופר יודה חולון | 5,554 | 1,020 | 23.7 | 1,020 | 23.7 |
| City Market | 11 נרקיסים | 4,892 | 824 | 29.0 | 824 | 29.0 |
| Super Bareket | 7 ראשון לציון בקר | 6,543 | 2,348 | 20.5 | 2,348 | 20.5 |
| Keshet Teamim | 13 ראשון לציון | 19,544 | 4,573 | 17.6 | 6,059 | 17.4 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,320 | 1,258 | 26.4 | 1,258 | 26.4 |
| Super-Pharm | 136 סופר-פארם גאלרי רשל"צ | 9,663 | 3,464 | 27.7 | 3,516 | 27.8 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 0 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 1 |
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

- **Rami Levy**: `00000059092513`, `07290108214550`, `07290116059945`, `07290120094130`, `07290122884357`
- **Victory**: `07290002974239`, `07290019393634`, `07290019393665`, `07290112012753`, `victory:25675120068`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03609231257718`, `03664944220695`, `07290019980018`, `07296021145209`
- **Hatzi Hinam**: `00612477571763`, `07297010046965`, `07297449935366`, `07297449950949`, `07297449981172`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290018091340`, `07290112339911`, `07290119385867`, `fresh-market:200057`
- **Super Yuda**: `00000072992357`, `07290015129763`, `07290110551100`, `07290115671193`, `07290119380343`
- **Keshet Teamim**: `00000090076527`, `04810206007019`, `06377466889338`, `07290015781237`, `07742230558960`
- **Super-Pharm**: `00737052993546`, `07290122853063`, `08809543253377`, `08809543253537`, `super-pharm:85715962805`

## Errors

- **Rami Levy**: rami-levy branch 45: no PromoFull file listed
- **Rami Levy**: rami-levy branch 708: no PromoFull file listed
- **Rami Levy**: rami-levy branch 731: no PromoFull file listed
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
- **Keshet Teamim**: keshet-teamim branch 102: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 13: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 91: no PromoFull file listed
