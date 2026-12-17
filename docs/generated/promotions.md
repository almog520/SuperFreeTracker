# Promotion load

Generated 2026-12-17T19:02+00:00 by `backend/scripts/load_promos.py`.

Database: 41,286 promotions, 194,617 promotion items, 265,472 branch links, 284 MB. Removed 0 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 82/82 | 2026-12-17 | 85,754 | 78,397 | 250 | 6 | 0 | 0 | 275 |
| Rami Levy | 14/14 | 2026-12-17 | 19,928 | 16,049 | 116 | 166 | 8,868 | 0 | 55 |
| Victory | 15/15 | 2026-12-16 | 14,883 | 14,773 | 46 | 6,728 | 440 | 0 | 49 |
| Yochananof | 7/7 | 2026-12-17 | 8,940 | 8,598 | 93 | 14 | 0 | 0 | 26 |
| Osher Ad | 3/3 | 2026-12-17 | 2,463 | 2,460 | 0 | 6 | 1,310 | 0 | 12 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-16 | 48,826 | 45,704 | 1,459 | 6 | 79,248 | 0 | 97 |
| Hatzi Hinam | 8/8 | 2026-12-16 | 7,854 | 7,793 | 0 | 1 | 29,436 | 0 | 25 |
| Tiv Taam | 24/24 | 2026-12-17 | 22,821 | 22,623 | 12,735 | 104 | 0 | 0 | 120 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-17 | 2,230 | 2,230 | 0 | 12 | 0 | 0 | 25 |
| Fresh Market / Super Dosh | 11/31 | 2026-12-17 | 14,716 | 14,409 | 6 | 4 | 3,757 | 20 | 45 |
| Super Yuda | 17/17 | 2026-12-17 | 7,187 | 7,135 | 0 | 28 | 3,210 | 0 | 53 |
| City Market | 10/12 | 2026-12-17 | 882 | 882 | 0 | 0 | 0 | 2 | 30 |
| Super Bareket | 6/6 | 2026-12-17 | 4,159 | 4,156 | 0 | 0 | 0 | 0 | 20 |
| Keshet Teamim | 4/6 | 2026-12-17 | 10,539 | 9,719 | 1,896 | 1 | 3,429 | 2 | 21 |
| Good Pharm | 17/17 | 2026-12-17 | 5,957 | 5,706 | 0 | 0 | 0 | 0 | 52 |
| Super-Pharm | 10/10 | 2026-12-16 | 8,253 | 7,949 | 182 | 243 | 83 | 0 | 56 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,054 | 4,217 | 21.1 | 4,217 | 21.1 |
| Rami Levy | 50 חולון | 14,792 | 5,624 | 21.6 | 5,632 | 21.7 |
| Victory | 76 בת ים | 6,639 | 2,696 | 24.1 | 2,700 | 24.1 |
| Yochananof | 73 חולון המרכבה | 11,787 | 4,084 | 21.6 | 4,084 | 21.6 |
| Osher Ad | 25 ראשון לציון | 5,854 | 1,935 | 22.6 | 1,935 | 22.6 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,655 | 2,300 | 21.5 | 2,311 | 21.8 |
| Hatzi Hinam | 205 כל בו חצי חינם לחי | 10,987 | 2,560 | 27.6 | 2,560 | 27.6 |
| Tiv Taam | 14 ראשון מזרח | 23,596 | 3,118 | 22.3 | 7,289 | 21.0 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,646 | 2,949 | 22.6 | 2,949 | 22.6 |
| Fresh Market / Super Dosh | 35 סופר דוש קניון בת ים | 13,723 | 4,536 | 22.7 | 4,536 | 22.7 |
| Super Yuda | 230 סופר יודה חולון | 5,554 | 1,020 | 23.7 | 1,020 | 23.7 |
| City Market | 11 נרקיסים | 4,876 | 819 | 29.0 | 819 | 29.0 |
| Super Bareket | 7 ראשון לציון בקר | 6,498 | 2,335 | 20.5 | 2,335 | 20.5 |
| Keshet Teamim | 24 ראשון לציון מערב | 21,977 | 5,018 | 17.7 | 6,612 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,300 | 1,260 | 26.3 | 1,260 | 26.3 |
| Super-Pharm | 136 סופר-פארם גאלרי רשל"צ | 9,693 | 3,472 | 27.8 | 3,524 | 27.9 |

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
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 35 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,115 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 11 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 58 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 72 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 15 |

## Sample unknown item keys (one branch per chain)

- **Rami Levy**: `00000059092513`, `07290019509431`, `07290116059839`, `07290120091634`, `07290122884364`
- **Victory**: `07290002974239`, `07290019393634`, `07290019393665`, `victory:25675120037`, `victory:3405204`
- **Osher Ad**: `00000072992357`, `06112017105143`, `07290020174635`, `07290118420651`, `07297619005011`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03608144716336`, `03664944190295`, `07290019293989`, `07296021141003`
- **Hatzi Hinam**: `00612477571763`, `07297010046583`, `07297449935250`, `07297449950888`, `07297449981134`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290018091302`, `07290111357046`, `07290119383917`, `fresh-market:200033`
- **Super Yuda**: `00000072992357`, `07290014762756`, `07290110329822`, `07290115671193`, `07290119380343`
- **Keshet Teamim**: `00000090076527`, `04650128030029`, `04823127301661`, `06936995128334`, `07622210371706`
- **Super-Pharm**: `00737052993546`, `07290122853063`, `08809543253360`, `08809543253377`, `08809543253506`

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
- **Keshet Teamim**: keshet-teamim branch 102: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 91: no PromoFull file listed
