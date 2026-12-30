# Promotion load

Generated 2026-12-30T12:22+00:00 by `backend/scripts/load_promos.py`.

Database: 41,777 promotions, 187,460 promotion items, 267,397 branch links, 315 MB. Removed 0 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 84/84 | 2026-12-30 | 85,119 | 77,424 | 180 | 6 | 0 | 0 | 263 |
| Rami Levy | 14/14 | 2026-12-30 | 20,572 | 16,665 | 158 | 25 | 8,747 | 0 | 101 |
| Victory | 15/15 | 2026-12-29 | 15,598 | 15,503 | 66 | 6,783 | 419 | 0 | 46 |
| Yochananof | 7/7 | 2026-12-30 | 9,142 | 8,828 | 93 | 0 | 0 | 0 | 42 |
| Osher Ad | 3/3 | 2026-12-30 | 2,548 | 2,545 | 0 | 15 | 1,361 | 0 | 19 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-29 | 48,284 | 45,202 | 1,392 | 8 | 77,516 | 0 | 90 |
| Hatzi Hinam | 8/8 | 2026-12-29 | 7,904 | 7,844 | 0 | 0 | 28,800 | 0 | 24 |
| Tiv Taam | 24/24 | 2026-12-30 | 23,023 | 22,820 | 12,885 | 104 | 0 | 0 | 186 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-30 | 2,435 | 2,435 | 0 | 14 | 0 | 0 | 23 |
| Fresh Market / Super Dosh | 11/31 | 2026-12-30 | 15,001 | 14,701 | 6 | 0 | 3,705 | 20 | 53 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 0 | 1 | 5 |
| City Market | 10/12 | 2026-12-30 | 1,019 | 1,019 | 0 | 0 | 0 | 2 | 30 |
| Super Bareket | 6/6 | 2026-12-29, 2026-12-30 | 4,197 | 4,195 | 0 | 4 | 0 | 0 | 20 |
| Keshet Teamim | 5/6 | 2026-12-30 | 10,687 | 9,853 | 1,915 | 0 | 3,367 | 1 | 28 |
| Good Pharm | 17/17 | 2026-12-30 | 6,838 | 6,573 | 0 | 0 | 0 | 0 | 51 |
| Super-Pharm | 10/10 | 2026-12-29 | 7,836 | 7,537 | 172 | 220 | 70 | 0 | 52 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,025 | 4,107 | 20.6 | 4,107 | 20.6 |
| Rami Levy | 50 חולון | 14,734 | 5,760 | 21.7 | 5,762 | 21.8 |
| Victory | 76 בת ים | 6,526 | 2,720 | 24.5 | 2,727 | 24.5 |
| Yochananof | 73 חולון המרכבה | 11,721 | 4,154 | 21.4 | 4,154 | 21.4 |
| Osher Ad | 25 ראשון לציון | 5,780 | 1,972 | 22.6 | 1,972 | 22.6 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,642 | 2,218 | 21.6 | 2,231 | 21.9 |
| Hatzi Hinam | 205 כל בו חצי חינם לחי | 11,103 | 2,585 | 27.6 | 2,585 | 27.6 |
| Tiv Taam | 14 ראשון מזרח | 23,782 | 3,170 | 22.5 | 7,372 | 21.2 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,616 | 3,069 | 22.8 | 3,069 | 22.8 |
| Fresh Market / Super Dosh | 35 סופר דוש קניון בת ים | 13,716 | 4,593 | 22.9 | 4,593 | 22.9 |
| Super Yuda | 230 סופר יודה חולון | 5,550 | 1,021 | 23.7 | 1,021 | 23.7 |
| City Market | 11 נרקיסים | 4,805 | 798 | 29.3 | 798 | 29.3 |
| Super Bareket | 7 ראשון לציון בקר | 6,421 | 2,343 | 20.6 | 2,343 | 20.6 |
| Keshet Teamim | 24 ראשון לציון מערב | 22,148 | 5,047 | 17.7 | 6,648 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,359 | 1,380 | 26.6 | 1,380 | 26.6 |
| Super-Pharm | 136 סופר-פארם גאלרי רשל"צ | 9,689 | 3,558 | 27.0 | 3,619 | 27.2 |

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
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 19 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,142 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 17 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 47 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 62 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 15 |

## Sample unknown item keys (one branch per chain)

- **Rami Levy**: `00000059092513`, `07290020012791`, `07290116059860`, `07290120090583`, `07290122884333`
- **Victory**: `07290001715727`, `07290019393634`, `07290019393665`, `victory:2034`, `victory:3405204`
- **Osher Ad**: `00000072992357`, `06102026101342`, `07290020449832`, `07290118429401`, `07297619004960`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03608144716244`, `03664944221043`, `07290020800459`, `07296021145209`
- **Hatzi Hinam**: `00612477571763`, `07297449900838`, `07297449935977`, `07297449951380`, `07297449981462`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290018091302`, `07290110577636`, `07290119376001`, `fresh-market:2198062`
- **Keshet Teamim**: `00000090076527`, `04810206006968`, `05907660925023`, `07290015781220`, `07742235680031`
- **Super-Pharm**: `00810023678663`, `00810023678670`, `08809543253360`, `08809543253377`, `08809543253506`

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
- **Super Yuda**: chain failed: PortalError: cerberus: login rejected for user 'yuda_ho'
- **City Market**: city-market branch 18: no PromoFull file listed
- **City Market**: city-market branch 6: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 91: no PromoFull file listed
