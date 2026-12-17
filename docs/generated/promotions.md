# Promotion load

Generated 2026-12-17T06:00+00:00 by `backend/scripts/load_promos.py`.

Database: 41,230 promotions, 194,472 promotion items, 265,295 branch links, 284 MB. Removed 208 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 82/82 | 2026-12-17 | 85,754 | 78,397 | 250 | 181 | 0 | 0 | 235 |
| Rami Levy | 12/14 | 2026-12-17 | 17,979 | 14,594 | 108 | 9 | 8,089 | 2 | 48 |
| Victory | 15/15 | 2026-12-16 | 14,883 | 14,773 | 46 | 6,766 | 440 | 0 | 42 |
| Yochananof | 7/7 | 2026-12-17 | 8,874 | 8,535 | 93 | 23 | 0 | 0 | 24 |
| Osher Ad | 0/3 |  | 0 | 0 | 0 | 0 | 0 | 3 | 3 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-16 | 48,826 | 45,704 | 1,459 | 452 | 79,248 | 0 | 86 |
| Hatzi Hinam | 8/8 | 2026-12-16 | 7,854 | 7,793 | 0 | 18 | 29,444 | 0 | 22 |
| Tiv Taam | 24/24 | 2026-12-17 | 22,821 | 22,623 | 12,735 | 109 | 0 | 0 | 136 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-17 | 2,230 | 2,230 | 0 | 274 | 0 | 0 | 20 |
| Fresh Market / Super Dosh | 11/31 | 2026-12-17 | 14,716 | 14,409 | 6 | 4 | 3,768 | 20 | 41 |
| Super Yuda | 17/17 | 2026-12-17 | 7,187 | 7,135 | 0 | 30 | 3,210 | 0 | 47 |
| City Market | 10/12 | 2026-12-17 | 882 | 882 | 0 | 6 | 0 | 2 | 26 |
| Super Bareket | 6/6 | 2026-12-17 | 4,159 | 4,156 | 0 | 31 | 0 | 0 | 18 |
| Keshet Teamim | 4/6 | 2026-12-17 | 10,539 | 9,719 | 1,896 | 1 | 3,433 | 2 | 18 |
| Good Pharm | 17/17 | 2026-12-17 | 5,957 | 5,706 | 0 | 28 | 0 | 0 | 45 |
| Super-Pharm | 10/10 | 2026-12-16 | 8,253 | 7,949 | 182 | 2,294 | 83 | 0 | 46 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,054 | 4,217 | 21.1 | 4,217 | 21.1 |
| Rami Levy | 50 חולון | 14,769 | 5,615 | 21.6 | 5,623 | 21.7 |
| Victory | 76 בת ים | 6,639 | 2,696 | 24.1 | 2,700 | 24.1 |
| Yochananof | 73 חולון המרכבה | 11,712 | 4,055 | 21.6 | 4,055 | 21.6 |
| Osher Ad | 25 ראשון לציון | 5,867 | 1,920 | 22.5 | 1,920 | 22.5 |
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

- **Rami Levy**: `00000059092513`, `07290108214550`, `07290116059945`, `07290120094130`, `07290122884357`
- **Victory**: `07290002974239`, `07290019393634`, `07290019393665`, `victory:25675120037`, `victory:3405204`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03608144716336`, `03664944190295`, `07290019293989`, `07296021141003`
- **Hatzi Hinam**: `00612477571763`, `07297010046569`, `07297449935243`, `07297449950871`, `07297449981127`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290018091340`, `07290112339911`, `07290119385874`, `fresh-market:200057`
- **Super Yuda**: `00000072992357`, `07290014762756`, `07290110329822`, `07290115671193`, `07290119380343`
- **Keshet Teamim**: `00000090076527`, `04650128030043`, `04833003376409`, `06942971509318`, `07622210578266`
- **Super-Pharm**: `00737052993546`, `07290122853063`, `08809543253360`, `08809543253377`, `08809543253506`

## Errors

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
- **Keshet Teamim**: keshet-teamim branch 91: no PromoFull file listed
