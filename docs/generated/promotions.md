# Promotion load

Generated 2026-12-26T05:59+00:00 by `backend/scripts/load_promos.py`.

Database: 41,492 promotions, 185,790 promotion items, 264,558 branch links, 308 MB. Removed 198 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 84/84 | 2026-12-26 | 84,239 | 76,823 | 181 | 43 | 0 | 0 | 345 |
| Rami Levy | 13/14 | 2026-12-26 | 19,289 | 15,647 | 150 | 5 | 8,435 | 1 | 84 |
| Victory | 15/15 | 2026-12-25 | 14,972 | 14,862 | 64 | 6,825 | 416 | 0 | 61 |
| Yochananof | 7/7 | 2026-12-26 | 8,984 | 8,666 | 93 | 4 | 0 | 0 | 33 |
| Osher Ad | 0/3 |  | 0 | 0 | 0 | 0 | 0 | 3 | 2 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-25 | 47,734 | 44,599 | 1,392 | 441 | 77,755 | 0 | 123 |
| Hatzi Hinam | 8/8 | 2026-12-25 | 8,439 | 8,379 | 0 | 12 | 28,664 | 0 | 32 |
| Tiv Taam | 24/24 | 2026-12-26 | 22,951 | 22,748 | 12,837 | 119 | 0 | 0 | 172 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-26 | 2,340 | 2,340 | 0 | 141 | 0 | 0 | 28 |
| Fresh Market / Super Dosh | 10/31 | 2026-12-26 | 14,023 | 13,758 | 6 | 1 | 3,400 | 21 | 59 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 0 | 1 | 4 |
| City Market | 10/12 | 2026-12-26 | 905 | 905 | 0 | 10 | 0 | 2 | 37 |
| Super Bareket | 6/6 | 2026-12-26 | 4,235 | 4,233 | 0 | 22 | 0 | 0 | 24 |
| Keshet Teamim | 5/6 | 2026-12-26 | 10,689 | 9,855 | 1,909 | 8 | 3,391 | 1 | 32 |
| Good Pharm | 17/17 | 2026-12-26 | 6,321 | 6,051 | 0 | 9 | 0 | 0 | 64 |
| Super-Pharm | 10/10 | 2026-12-25 | 7,900 | 7,598 | 172 | 228 | 69 | 0 | 78 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,025 | 4,046 | 20.5 | 4,046 | 20.5 |
| Rami Levy | 50 חולון | 14,742 | 5,708 | 21.6 | 5,710 | 21.7 |
| Victory | 76 בת ים | 6,552 | 2,695 | 24.4 | 2,702 | 24.4 |
| Yochananof | 73 חולון המרכבה | 11,700 | 4,081 | 21.4 | 4,081 | 21.4 |
| Osher Ad | 25 ראשון לציון | 5,824 | 1,964 | 22.6 | 1,964 | 22.6 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,668 | 2,201 | 21.4 | 2,214 | 21.7 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,962 | 2,835 | 29.2 | 2,835 | 29.2 |
| Tiv Taam | 14 ראשון מזרח | 23,701 | 3,152 | 22.5 | 7,341 | 21.2 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,729 | 3,059 | 22.8 | 3,059 | 22.8 |
| Fresh Market / Super Dosh | 35 סופר דוש קניון בת ים | 13,730 | 4,545 | 22.8 | 4,545 | 22.8 |
| Super Yuda | 230 סופר יודה חולון | 5,550 | 1,021 | 23.7 | 1,021 | 23.7 |
| City Market | 11 נרקיסים | 4,810 | 794 | 29.3 | 794 | 29.3 |
| Super Bareket | 7 ראשון לציון בקר | 6,534 | 2,384 | 20.6 | 2,384 | 20.6 |
| Keshet Teamim | 24 ראשון לציון מערב | 22,033 | 5,032 | 17.7 | 6,626 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,385 | 1,358 | 26.0 | 1,358 | 26.0 |
| Super-Pharm | 141 סופר-פארם וייצמן חולון | 9,264 | 3,629 | 28.1 | 3,698 | 28.3 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 1 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 0 |
| keshet-teamim | club | מועדון הקמעונאי | Keshet Teamim club (מועדון הקמעונאי) | yes | 639 |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 8 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 14 |
| rami-levy | credit card | מועדון לקוחות אשראי | Rami Levy credit card | yes | 15 |
| shufersal | club | מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי | Shufersal club (מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי) | yes | 2 |
| shufersal | club | מועדון לקוחות של הקמעונאי | Shufersal club (מועדון לקוחות של הקמעונאי) | yes | 0 |
| shufersal | club | עמותת לשובע-אשראי & עמותת לשובע | Leshova charity members | no | 1 |
| shufersal | credit card | מועדון אשראי של הקמעונאי | Shufersal credit card | yes | 194 |
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 19 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,145 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 15 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 49 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 65 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 15 |

## Sample unknown item keys (one branch per chain)

- **Rami Levy**: `00000059092513`, `07290019170983`, `07290116059778`, `07290119670000`, `07290122884364`
- **Victory**: `07290002974239`, `07290019393634`, `07290019393658`, `07290020452764`, `victory:25675120044`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03608144716244`, `03664944220602`, `07290019980025`, `07296021141850`
- **Hatzi Hinam**: `00612477571763`, `07297449900807`, `07297449935977`, `07297449951335`, `07297449981455`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290013927989`, `07290110566623`, `07290119376940`, `fresh-market:200026`
- **Keshet Teamim**: `00000090076527`, `04810206006975`, `05901064778513`, `07290014967922`, `07742233554778`
- **Super-Pharm**: `00810023678663`, `00810023678670`, `08809543253360`, `08809543253377`, `08809543253506`

## Errors

- **Rami Levy**: rami-levy branch 736: no PromoFull file listed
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
- **Fresh Market / Super Dosh**: fresh-market branch 41: no PromoFull file listed
- **Super Yuda**: chain failed: PortalError: cerberus: login rejected for user 'yuda_ho'
- **City Market**: city-market branch 18: no PromoFull file listed
- **City Market**: city-market branch 6: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 91: no PromoFull file listed
