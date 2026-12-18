# Promotion load

Generated 2026-12-18T05:51+00:00 by `backend/scripts/load_promos.py`.

Database: 41,417 promotions, 196,704 promotion items, 266,209 branch links, 286 MB. Removed 476 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 82/82 | 2026-12-18 | 85,861 | 78,502 | 250 | 185 | 0 | 0 | 211 |
| Rami Levy | 14/14 | 2026-12-18 | 19,991 | 16,113 | 116 | 129 | 9,075 | 0 | 102 |
| Victory | 15/15 | 2026-12-17 | 14,939 | 14,829 | 47 | 6,792 | 441 | 0 | 37 |
| Yochananof | 7/7 | 2026-12-18 | 8,936 | 8,594 | 93 | 2 | 0 | 0 | 27 |
| Osher Ad | 0/3 |  | 0 | 0 | 0 | 0 | 0 | 3 | 5 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-17 | 49,337 | 46,106 | 1,395 | 52 | 80,063 | 0 | 75 |
| Hatzi Hinam | 8/8 | 2026-12-17 | 7,913 | 7,852 | 0 | 47 | 29,308 | 0 | 19 |
| Tiv Taam | 24/24 | 2026-12-18 | 22,870 | 22,672 | 12,750 | 1,127 | 0 | 0 | 212 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-18 | 2,225 | 2,225 | 0 | 204 | 0 | 0 | 17 |
| Fresh Market / Super Dosh | 11/31 | 2026-12-18 | 14,747 | 14,440 | 6 | 45 | 3,749 | 20 | 88 |
| Super Yuda | 17/17 | 2026-12-18 | 7,194 | 7,142 | 0 | 28 | 3,205 | 0 | 48 |
| City Market | 10/12 | 2026-12-18 | 1,008 | 1,008 | 0 | 13 | 0 | 2 | 22 |
| Super Bareket | 6/6 | 2026-12-18 | 4,205 | 4,202 | 0 | 35 | 0 | 0 | 15 |
| Keshet Teamim | 4/6 | 2026-12-18 | 10,530 | 9,716 | 1,897 | 20 | 3,427 | 2 | 33 |
| Good Pharm | 17/17 | 2026-12-18 | 6,029 | 5,772 | 0 | 25 | 0 | 0 | 39 |
| Super-Pharm | 10/10 | 2026-12-17 | 7,881 | 7,590 | 172 | 3,880 | 72 | 0 | 40 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,031 | 4,205 | 21.1 | 4,205 | 21.1 |
| Rami Levy | 50 חולון | 14,788 | 5,712 | 21.6 | 5,714 | 21.7 |
| Victory | 76 בת ים | 6,629 | 2,696 | 24.1 | 2,701 | 24.1 |
| Yochananof | 73 חולון המרכבה | 11,776 | 4,078 | 21.6 | 4,078 | 21.6 |
| Osher Ad | 25 ראשון לציון | 5,854 | 1,934 | 22.5 | 1,934 | 22.5 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,680 | 2,319 | 21.3 | 2,330 | 21.6 |
| Hatzi Hinam | 205 כל בו חצי חינם לחי | 10,998 | 2,585 | 27.7 | 2,585 | 27.7 |
| Tiv Taam | 14 ראשון מזרח | 23,615 | 4,112 | 20.6 | 7,577 | 21.0 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,747 | 2,974 | 22.6 | 2,974 | 22.6 |
| Fresh Market / Super Dosh | 10 היפר דודו באר יעקב | 10,541 | 3,786 | 22.7 | 3,786 | 22.7 |
| Super Yuda | 230 סופר יודה חולון | 5,550 | 1,021 | 23.7 | 1,021 | 23.7 |
| City Market | 11 נרקיסים | 4,815 | 814 | 29.1 | 814 | 29.1 |
| Super Bareket | 7 ראשון לציון בקר | 6,571 | 2,359 | 20.5 | 2,359 | 20.5 |
| Keshet Teamim | 24 ראשון לציון מערב | 21,951 | 5,008 | 17.7 | 6,601 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,300 | 1,280 | 26.1 | 1,280 | 26.1 |
| Super-Pharm | 141 סופר-פארם וייצמן חולון | 9,256 | 3,617 | 28.0 | 3,666 | 28.1 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 0 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 1 |
| keshet-teamim | club | מועדון הקמעונאי | Keshet Teamim club (מועדון הקמעונאי) | yes | 636 |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 7 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 11 |
| rami-levy | credit card | מועדון לקוחות אשראי | Rami Levy credit card | yes | 12 |
| shufersal | club | עמותת לשובע-אשראי & עמותת לשובע | Leshova charity members | no | 1 |
| shufersal | credit card | מועדון אשראי של הקמעונאי | Shufersal credit card | yes | 16 |
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 35 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,122 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 12 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 59 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 74 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 15 |

## Sample unknown item keys (one branch per chain)

- **Rami Levy**: `00000059092513`, `07290014222793`, `07290116059518`, `07290119370160`, `07290122883404`
- **Victory**: `07290002974239`, `07290019393634`, `07290019393665`, `victory:25675120037`, `victory:3405204`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03609231792615`, `03664944483199`, `07290020657039`, `07296021145179`
- **Hatzi Hinam**: `00612477571763`, `07297010046583`, `07297449935250`, `07297449950932`, `07297449981165`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290018608654`, `07290111357046`, `07290119380046`, `fresh-market:2266440`
- **Super Yuda**: `00000072992357`, `07290014762756`, `07290110329822`, `07290115671193`, `07290119380343`
- **Keshet Teamim**: `00000090076527`, `04810206007002`, `06288034478253`, `07290015381932`, `07742230558960`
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
- **City Market**: city-market branch 18: no PromoFull file listed
- **City Market**: city-market branch 6: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 102: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 91: no PromoFull file listed
