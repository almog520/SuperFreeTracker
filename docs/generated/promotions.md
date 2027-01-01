# Promotion load

Generated 2027-01-01T05:50+00:00 by `backend/scripts/load_promos.py`.

Database: 41,723 promotions, 179,994 promotion items, 260,294 branch links, 321 MB. Removed 1,478 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 84/84 | 2027-01-01 | 84,826 | 77,299 | 180 | 314 | 0 | 0 | 251 |
| Rami Levy | 14/14 | 2027-01-01 | 19,963 | 16,004 | 165 | 600 | 5,275 | 0 | 71 |
| Victory | 15/15 | 2026-12-31 | 14,962 | 14,867 | 66 | 6,808 | 393 | 0 | 44 |
| Yochananof | 7/7 | 2027-01-01 | 9,051 | 8,796 | 93 | 39 | 0 | 0 | 23 |
| Osher Ad | 0/3 |  | 0 | 0 | 0 | 0 | 0 | 3 | 2 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-31 | 46,357 | 43,252 | 1,426 | 35 | 76,973 | 0 | 88 |
| Hatzi Hinam | 8/8 | 2026-12-31 | 8,014 | 7,954 | 0 | 16 | 30,735 | 0 | 23 |
| Tiv Taam | 24/24 | 2027-01-01 | 22,595 | 22,486 | 12,657 | 113 | 0 | 0 | 77 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2027-01-01 | 2,446 | 2,446 | 0 | 322 | 19 | 0 | 21 |
| Fresh Market / Super Dosh | 11/31 | 2027-01-01 | 14,836 | 14,557 | 4 | 28 | 3,678 | 20 | 40 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 0 | 1 | 4 |
| City Market | 10/12 | 2027-01-01 | 918 | 918 | 0 | 10 | 0 | 2 | 27 |
| Super Bareket | 6/6 | 2027-01-01 | 4,207 | 4,205 | 0 | 19 | 0 | 0 | 18 |
| Keshet Teamim | 5/6 | 2027-01-01 | 10,710 | 9,885 | 1,948 | 45 | 3,328 | 1 | 20 |
| Good Pharm | 17/17 | 2027-01-01 | 5,653 | 5,597 | 0 | 1,768 | 0 | 0 | 46 |
| Super-Pharm | 10/10 | 2026-12-31 | 6,017 | 5,867 | 152 | 3,242 | 94 | 0 | 41 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,027 | 4,090 | 20.6 | 4,090 | 20.6 |
| Rami Levy | 50 חולון | 14,741 | 5,599 | 21.4 | 5,601 | 21.5 |
| Victory | 76 בת ים | 6,519 | 2,694 | 24.4 | 2,701 | 24.4 |
| Yochananof | 73 חולון המרכבה | 11,759 | 4,094 | 21.3 | 4,094 | 21.3 |
| Osher Ad | 25 ראשון לציון | 5,781 | 1,967 | 22.6 | 1,967 | 22.6 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,645 | 1,959 | 20.0 | 1,973 | 20.5 |
| Hatzi Hinam | 205 כל בו חצי חינם לחי | 11,113 | 2,760 | 27.9 | 2,760 | 27.9 |
| Tiv Taam | 14 ראשון מזרח | 23,876 | 3,164 | 22.6 | 7,192 | 21.2 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,587 | 3,056 | 22.6 | 3,056 | 22.6 |
| Fresh Market / Super Dosh | 35 סופר דוש קניון בת ים | 13,729 | 4,586 | 22.8 | 4,586 | 22.8 |
| Super Yuda | 230 סופר יודה חולון | 5,550 | 1,013 | 23.7 | 1,013 | 23.7 |
| City Market | 11 נרקיסים | 4,730 | 719 | 29.7 | 719 | 29.7 |
| Super Bareket | 6 תל אביב | 6,290 | 2,383 | 20.3 | 2,383 | 20.3 |
| Keshet Teamim | 24 ראשון לציון מערב | 22,161 | 5,020 | 17.7 | 6,641 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,346 | 1,246 | 24.5 | 1,246 | 24.5 |
| Super-Pharm | 115 סופר-פארם גאלרי בת-ים | 9,810 | 3,262 | 27.0 | 3,377 | 27.1 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 1 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 0 |
| keshet-teamim | club | מועדון הקמעונאי | Keshet Teamim club (מועדון הקמעונאי) | yes | 654 |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 9 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 19 |
| rami-levy | credit card | מועדון לקוחות אשראי | Rami Levy credit card | yes | 20 |
| shufersal | club | מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי | Shufersal club (מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי) | yes | 2 |
| shufersal | club | מועדון לקוחות של הקמעונאי | Shufersal club (מועדון לקוחות של הקמעונאי) | yes | 0 |
| shufersal | club | עמותת לשובע-אשראי & עמותת לשובע | Leshova charity members | no | 1 |
| shufersal | credit card | מועדון אשראי של הקמעונאי | Shufersal credit card | yes | 190 |
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 16 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,149 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 17 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 45 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 60 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 15 |

## Sample unknown item keys (one branch per chain)

- **Rami Levy**: `00610260017214`, `07290116815756`, `07290120129702`, `07290122884463`, `07777272500707`
- **Victory**: `07290001715727`, `07290019393450`, `07290019393641`, `07290019393665`, `victory:25675120044`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03608144305905`, `03664944220695`, `07290022005081`, `07296021145162`
- **Hatzi Hinam**: `00612477571763`, `07297010014834`, `07297449917690`, `07297449949547`, `07297449980915`
- **Super Sapir (incl. Neto Hischon)**: `07290002007944`, `07290002007944`, `07290002963660`, `07290002963660`, `08500001484608`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290016751222`, `07290110577636`, `07290119377275`, `fresh-market:200033`
- **Keshet Teamim**: `00000090076527`, `04810128010395`, `05901064778513`, `07290015381932`, `07742233554778`
- **Super-Pharm**: `07290122853063`, `08011607254170`, `08011607254262`, `08011607387991`, `08011607388028`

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
- **Super Yuda**: chain failed: PortalError: cerberus: login rejected for user 'yuda_ho'
- **City Market**: city-market branch 18: no PromoFull file listed
- **City Market**: city-market branch 6: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 91: no PromoFull file listed
