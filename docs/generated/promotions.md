# Promotion load

Generated 2026-12-27T05:54+00:00 by `backend/scripts/load_promos.py`.

Database: 41,277 promotions, 185,331 promotion items, 262,956 branch links, 309 MB. Removed 321 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 84/84 | 2026-12-27 | 83,140 | 75,815 | 181 | 132 | 0 | 0 | 215 |
| Rami Levy | 13/14 | 2026-12-27 | 19,205 | 15,561 | 151 | 50 | 8,429 | 1 | 97 |
| Victory | 15/15 | 2026-12-26 | 14,964 | 14,854 | 64 | 6,807 | 417 | 0 | 37 |
| Yochananof | 7/7 | 2026-12-27 | 8,962 | 8,643 | 93 | 15 | 0 | 0 | 23 |
| Osher Ad | 0/3 |  | 0 | 0 | 0 | 0 | 0 | 3 | 3 |
| Yeinot Bitan / Carrefour | 25/28 | 2026-12-26 | 42,512 | 39,715 | 1,255 | 23 | 69,425 | 1 | 66 |
| Hatzi Hinam | 8/8 | 2026-12-26 | 8,436 | 8,376 | 0 | 4 | 28,632 | 0 | 19 |
| Tiv Taam | 24/24 | 2026-12-27 | 22,949 | 22,746 | 12,857 | 124 | 0 | 0 | 113 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-27 | 2,322 | 2,322 | 0 | 131 | 0 | 0 | 18 |
| Fresh Market / Super Dosh | 11/31 | 2026-12-27 | 14,743 | 14,451 | 6 | 0 | 3,679 | 20 | 40 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 0 | 1 | 4 |
| City Market | 10/12 | 2026-12-27 | 900 | 900 | 0 | 6 | 0 | 2 | 22 |
| Super Bareket | 6/6 | 2026-12-27 | 4,211 | 4,209 | 0 | 0 | 0 | 0 | 15 |
| Keshet Teamim | 5/6 | 2026-12-27 | 10,689 | 9,855 | 1,909 | 4 | 3,377 | 1 | 23 |
| Good Pharm | 17/17 | 2026-12-27 | 6,283 | 6,015 | 0 | 0 | 0 | 0 | 39 |
| Super-Pharm | 10/10 | 2026-12-26 | 7,876 | 7,575 | 172 | 223 | 69 | 0 | 40 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,025 | 4,047 | 20.5 | 4,047 | 20.5 |
| Rami Levy | 50 חולון | 14,710 | 5,675 | 21.6 | 5,677 | 21.7 |
| Victory | 76 בת ים | 6,546 | 2,682 | 24.4 | 2,689 | 24.4 |
| Yochananof | 73 חולון המרכבה | 11,700 | 4,060 | 21.4 | 4,060 | 21.4 |
| Osher Ad | 25 ראשון לציון | 5,824 | 1,957 | 22.7 | 1,957 | 22.7 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,683 | 2,201 | 21.4 | 2,214 | 21.7 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,952 | 2,836 | 29.1 | 2,836 | 29.1 |
| Tiv Taam | 14 ראשון מזרח | 23,734 | 3,166 | 22.5 | 7,367 | 21.2 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,673 | 3,052 | 22.8 | 3,052 | 22.8 |
| Fresh Market / Super Dosh | 35 סופר דוש קניון בת ים | 13,711 | 4,526 | 22.8 | 4,526 | 22.8 |
| Super Yuda | 230 סופר יודה חולון | 5,550 | 1,021 | 23.7 | 1,021 | 23.7 |
| City Market | 11 נרקיסים | 4,837 | 798 | 29.3 | 798 | 29.3 |
| Super Bareket | 7 ראשון לציון בקר | 6,477 | 2,368 | 20.6 | 2,368 | 20.6 |
| Keshet Teamim | 24 ראשון לציון מערב | 22,095 | 5,037 | 17.7 | 6,636 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,329 | 1,336 | 26.0 | 1,336 | 26.0 |
| Super-Pharm | 136 סופר-פארם גאלרי רשל"צ | 9,695 | 3,553 | 27.0 | 3,614 | 27.2 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 0 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 1 |
| keshet-teamim | club | מועדון הקמעונאי | Keshet Teamim club (מועדון הקמעונאי) | yes | 639 |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 9 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 15 |
| rami-levy | credit card | מועדון לקוחות אשראי | Rami Levy credit card | yes | 15 |
| shufersal | club | מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי | Shufersal club (מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי) | yes | 2 |
| shufersal | club | מועדון לקוחות של הקמעונאי | Shufersal club (מועדון לקוחות של הקמעונאי) | yes | 0 |
| shufersal | club | עמותת לשובע-אשראי & עמותת לשובע | Leshova charity members | no | 1 |
| shufersal | credit card | מועדון אשראי של הקמעונאי | Shufersal credit card | yes | 194 |
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 19 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,150 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 15 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 49 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 65 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 15 |

## Sample unknown item keys (one branch per chain)

- **Rami Levy**: `00610260017214`, `07290116052816`, `07290118666899`, `07290122884449`, `07777272500677`
- **Victory**: `07290001715727`, `07290019393634`, `07290019393665`, `victory:25675120044`, `victory:76840100125`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03608144716244`, `03664944220695`, `07290019980049`, `07296021145179`
- **Hatzi Hinam**: `00612477571763`, `07297449900791`, `07297449935953`, `07297449951335`, `07297449981455`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290014525009`, `07290110577636`, `07290119380343`, `fresh-market:200033`
- **Keshet Teamim**: `00000090076527`, `04810206006975`, `05907660925023`, `07290015360067`, `07742235680031`
- **Super-Pharm**: `00810023678663`, `00810023678670`, `08809543253360`, `08809543253377`, `08809543253506`

## Errors

- **Rami Levy**: rami-levy branch 730: no PromoFull file listed
- **Osher Ad**: osher-ad branch 24: no PromoFull file listed
- **Osher Ad**: osher-ad branch 25: no PromoFull file listed
- **Osher Ad**: osher-ad branch 32: no PromoFull file listed
- **Yeinot Bitan / Carrefour**: yeinot-bitan: 3 branches not in the Kaggle promo file (408, 426, 469)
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
