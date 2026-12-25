# Promotion load

Generated 2026-12-25T12:11+00:00 by `backend/scripts/load_promos.py`.

Database: 41,590 promotions, 186,837 promotion items, 272,550 branch links, 306 MB. Removed 0 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 84/84 | 2026-12-25 | 91,182 | 83,562 | 6,797 | 6 | 0 | 0 | 336 |
| Rami Levy | 14/14 | 2026-12-25 | 20,243 | 16,359 | 157 | 7 | 8,812 | 0 | 75 |
| Victory | 15/15 | 2026-12-24 | 14,969 | 14,859 | 64 | 6,793 | 423 | 0 | 57 |
| Yochananof | 7/7 | 2026-12-25 | 8,973 | 8,655 | 93 | 0 | 0 | 0 | 32 |
| Osher Ad | 3/3 | 2026-12-25 | 2,525 | 2,522 | 0 | 2 | 1,346 | 0 | 16 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-24 | 48,880 | 45,746 | 1,437 | 6 | 78,592 | 0 | 116 |
| Hatzi Hinam | 8/8 | 2026-12-24 | 8,415 | 8,355 | 0 | 0 | 28,680 | 0 | 30 |
| Tiv Taam | 24/24 | 2026-12-25 | 22,923 | 22,720 | 12,813 | 104 | 0 | 0 | 171 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-25 | 2,333 | 2,333 | 0 | 14 | 0 | 0 | 27 |
| Fresh Market / Super Dosh | 11/31 | 2026-12-25 | 14,892 | 14,600 | 6 | 0 | 3,698 | 20 | 60 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 0 | 1 | 5 |
| City Market | 10/12 | 2026-12-25 | 897 | 897 | 0 | 0 | 0 | 2 | 35 |
| Super Bareket | 6/6 | 2026-12-25 | 4,245 | 4,243 | 0 | 0 | 0 | 0 | 23 |
| Keshet Teamim | 5/6 | 2026-12-25 | 10,689 | 9,855 | 1,909 | 0 | 3,409 | 1 | 27 |
| Good Pharm | 17/17 | 2026-12-25 | 6,280 | 6,011 | 0 | 0 | 0 | 0 | 60 |
| Super-Pharm | 10/10 | 2026-12-24 | 7,910 | 7,608 | 172 | 210 | 69 | 0 | 75 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,016 | 4,076 | 20.6 | 4,160 | 22.6 |
| Rami Levy | 50 חולון | 14,738 | 5,708 | 21.6 | 5,710 | 21.7 |
| Victory | 76 בת ים | 6,580 | 2,699 | 24.4 | 2,706 | 24.4 |
| Yochananof | 73 חולון המרכבה | 11,688 | 4,082 | 21.4 | 4,082 | 21.4 |
| Osher Ad | 25 ראשון לציון | 5,821 | 1,965 | 22.6 | 1,965 | 22.6 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,682 | 2,280 | 21.5 | 2,288 | 21.8 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,956 | 2,828 | 29.1 | 2,828 | 29.1 |
| Tiv Taam | 14 ראשון מזרח | 23,680 | 3,152 | 22.5 | 7,338 | 21.2 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,683 | 3,046 | 22.8 | 3,046 | 22.8 |
| Fresh Market / Super Dosh | 35 סופר דוש קניון בת ים | 13,715 | 4,544 | 22.8 | 4,544 | 22.8 |
| Super Yuda | 230 סופר יודה חולון | 5,550 | 1,021 | 23.7 | 1,021 | 23.7 |
| City Market | 11 נרקיסים | 4,773 | 793 | 29.3 | 793 | 29.3 |
| Super Bareket | 7 ראשון לציון בקר | 6,457 | 2,343 | 20.7 | 2,343 | 20.7 |
| Keshet Teamim | 24 ראשון לציון מערב | 22,027 | 5,032 | 17.7 | 6,626 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,337 | 1,334 | 25.9 | 1,334 | 25.9 |
| Super-Pharm | 141 סופר-פארם וייצמן חולון | 9,261 | 3,628 | 28.0 | 3,697 | 28.3 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 0 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 1 |
| keshet-teamim | club | מועדון הקמעונאי | Keshet Teamim club (מועדון הקמעונאי) | yes | 639 |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 8 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 14 |
| rami-levy | credit card | מועדון לקוחות אשראי | Rami Levy credit card | yes | 15 |
| shufersal | club | מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי | Shufersal club (מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי) | yes | 2 |
| shufersal | club | מועדון לקוחות של הקמעונאי | Shufersal club (מועדון לקוחות של הקמעונאי) | yes | 0 |
| shufersal | club | עמותת לשובע-אשראי & עמותת לשובע | Leshova charity members | no | 1 |
| shufersal | credit card | מועדון אשראי של הקמעונאי | Shufersal credit card | yes | 194 |
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 19 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,141 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 15 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 50 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 66 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 15 |

## Sample unknown item keys (one branch per chain)

- **Rami Levy**: `00000059092513`, `07290019031055`, `07290116059747`, `07290119370771`, `07290122884333`
- **Victory**: `07290002974239`, `07290019393641`, `07290019926948`, `victory:25675120044`, `victory:76840100125`
- **Osher Ad**: `00000072992357`, `06102026101342`, `07290020030252`, `07290118427117`, `07297619004991`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03608144716336`, `03664944323297`, `07290020264305`, `07296021145193`
- **Hatzi Hinam**: `00612477571763`, `07297449894083`, `07297449935915`, `07297449951342`, `07297449981431`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290014215344`, `07290110577636`, `07290119383917`, `fresh-market:2198062`
- **Keshet Teamim**: `00000090076527`, `04810206006975`, `05901064778513`, `07290015360067`, `07742233635545`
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
