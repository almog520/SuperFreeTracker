# Promotion load

Generated 2026-12-21T12:31+00:00 by `backend/scripts/load_promos.py`.

Database: 41,292 promotions, 184,961 promotion items, 270,911 branch links, 290 MB. Removed 0 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 83/83 | 2026-12-21 | 89,575 | 82,043 | 6,282 | 6 | 0 | 0 | 393 |
| Rami Levy | 13/14 | 2026-12-21 | 19,058 | 15,425 | 121 | 376 | 8,512 | 1 | 149 |
| Victory | 15/15 | 2026-12-20 | 16,007 | 15,942 | 56 | 6,731 | 502 | 0 | 61 |
| Yochananof | 7/7 | 2026-12-21 | 8,812 | 8,508 | 93 | 82 | 0 | 0 | 52 |
| Osher Ad | 3/3 | 2026-12-21 | 2,483 | 2,480 | 0 | 109 | 1,341 | 0 | 20 |
| Yeinot Bitan / Carrefour | 27/28 | 2026-12-20 | 47,663 | 44,549 | 1,371 | 10 | 76,945 | 1 | 129 |
| Hatzi Hinam | 8/8 | 2026-12-20 | 7,936 | 7,875 | 0 | 0 | 29,068 | 0 | 32 |
| Tiv Taam | 24/24 | 2026-12-21 | 22,871 | 22,667 | 12,758 | 186 | 0 | 0 | 241 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-21 | 2,236 | 2,236 | 0 | 12 | 0 | 0 | 34 |
| Fresh Market / Super Dosh | 1/31 | 2026-12-21 | 1,528 | 1,501 | 1 | 58 | 351 | 30 | 16 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 0 | 1 | 5 |
| City Market | 10/12 | 2026-12-21 | 907 | 907 | 0 | 0 | 0 | 2 | 50 |
| Super Bareket | 6/6 | 2026-12-21 | 4,173 | 4,170 | 0 | 0 | 0 | 0 | 27 |
| Keshet Teamim | 2/6 | 2026-12-21 | 4,766 | 4,360 | 636 | 1 | 1,611 | 4 | 16 |
| Good Pharm | 17/17 | 2026-12-21 | 6,051 | 5,788 | 0 | 0 | 0 | 0 | 72 |
| Super-Pharm | 10/10 | 2026-12-20 | 7,886 | 7,594 | 171 | 211 | 72 | 0 | 83 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,023 | 4,061 | 20.6 | 4,148 | 22.6 |
| Rami Levy | 50 חולון | 14,820 | 5,635 | 21.6 | 5,637 | 21.7 |
| Victory | 76 בת ים | 6,603 | 2,739 | 24.7 | 2,745 | 24.7 |
| Yochananof | 73 חולון המרכבה | 11,750 | 4,021 | 21.4 | 4,021 | 21.4 |
| Osher Ad | 25 ראשון לציון | 5,855 | 1,943 | 22.5 | 1,943 | 22.5 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,682 | 2,323 | 21.3 | 2,332 | 21.6 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,886 | 2,692 | 29.1 | 2,692 | 29.1 |
| Tiv Taam | 14 ראשון מזרח | 23,618 | 3,164 | 22.5 | 7,328 | 21.1 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,742 | 2,976 | 22.4 | 2,976 | 22.4 |
| Fresh Market / Super Dosh | 10 היפר דודו באר יעקב | 10,541 | 3,738 | 22.6 | 3,738 | 22.6 |
| Super Yuda | 230 סופר יודה חולון | 5,550 | 1,021 | 23.7 | 1,021 | 23.7 |
| City Market | 11 נרקיסים | 4,846 | 813 | 29.1 | 813 | 29.1 |
| Super Bareket | 7 ראשון לציון בקר | 6,550 | 2,352 | 20.5 | 2,352 | 20.5 |
| Keshet Teamim | 24 ראשון לציון מערב | 21,951 | 5,007 | 17.7 | 6,600 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,298 | 1,286 | 25.9 | 1,286 | 25.9 |
| Super-Pharm | 141 סופר-פארם וייצמן חולון | 9,267 | 3,632 | 28.0 | 3,681 | 28.1 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 0 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 1 |
| keshet-teamim | club | מועדון הקמעונאי | Keshet Teamim club (מועדון הקמעונאי) | yes | 640 |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 8 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 12 |
| rami-levy | credit card | מועדון לקוחות אשראי | Rami Levy credit card | yes | 12 |
| shufersal | club | מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי | Shufersal club (מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי) | yes | 2 |
| shufersal | club | מועדון לקוחות של הקמעונאי | Shufersal club (מועדון לקוחות של הקמעונאי) | yes | 0 |
| shufersal | club | עמותת לשובע-אשראי & עמותת לשובע | Leshova charity members | no | 1 |
| shufersal | credit card | מועדון אשראי של הקמעונאי | Shufersal credit card | yes | 155 |
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 19 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,126 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 15 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 52 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 67 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 15 |

## Sample unknown item keys (one branch per chain)

- **Rami Levy**: `00000059092513`, `07290020449368`, `07290116059884`, `07290120094086`, `07290122884388`
- **Victory**: `05061116737094`, `07290019393641`, `07290020364753`, `07290114320276`, `victory:25675120044`
- **Osher Ad**: `00000072992357`, `06903711233856`, `07290020030252`, `07290118379133`, `07297619004977`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03609231257725`, `03664944329565`, `07290020800442`, `07296021145179`
- **Hatzi Hinam**: `00612477571763`, `07297010046903`, `07297449935311`, `07297449950970`, `07297449981196`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290015528412`, `07290110578930`, `07290119385867`, `fresh-market:200040`
- **Keshet Teamim**: `00000090076527`, `04810206007002`, `06258850032465`, `07290015381116`, `07742230478893`
- **Super-Pharm**: `00810023678663`, `00810023678670`, `08809543253360`, `08809543253377`, `08809543253506`

## Errors

- **Rami Levy**: rami-levy branch 735: no PromoFull file listed
- **Yeinot Bitan / Carrefour**: yeinot-bitan: 1 branches not in the Kaggle promo file (63)
- **Fresh Market / Super Dosh**: fresh-market branch 10: no PromoFull file listed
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
- **Fresh Market / Super Dosh**: fresh-market branch 35: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 36: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 37: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 39: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 40: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 41: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 46: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 48: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 51: no PromoFull file listed
- **Super Yuda**: chain failed: PortalError: cerberus: login rejected for user 'yuda_ho'
- **City Market**: city-market branch 18: no PromoFull file listed
- **City Market**: city-market branch 6: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 102: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 13: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 24: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 91: no PromoFull file listed
