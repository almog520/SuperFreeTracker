# Promotion load

Generated 2027-01-02T05:45+00:00 by `backend/scripts/load_promos.py`.

Database: 42,136 promotions, 182,043 promotion items, 198,316 branch links, 328 MB. Removed 206 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 84/84 | 2027-01-02 | 22,309 | 15,318 | 124 | 13 | 0 | 0 | 186 |
| Rami Levy | 14/14 | 2027-01-02 | 19,316 | 15,643 | 185 | 3 | 5,503 | 0 | 46 |
| Victory | 15/15 | 2027-01-01 | 14,949 | 14,851 | 66 | 6,818 | 387 | 0 | 35 |
| Yochananof | 7/7 | 2027-01-02 | 9,077 | 8,823 | 93 | 3 | 0 | 0 | 20 |
| Osher Ad | 0/3 |  | 0 | 0 | 0 | 0 | 0 | 3 | 2 |
| Yeinot Bitan / Carrefour | 28/28 | 2027-01-01 | 41,446 | 38,867 | 734 | 80 | 10,842 | 0 | 67 |
| Hatzi Hinam | 8/8 | 2027-01-01 | 7,980 | 7,927 | 0 | 39 | 30,453 | 0 | 18 |
| Tiv Taam | 24/24 | 2027-01-02 | 22,612 | 22,503 | 12,672 | 84 | 0 | 0 | 66 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2027-01-02 | 2,455 | 2,455 | 0 | 151 | 0 | 0 | 21 |
| Fresh Market / Super Dosh | 23/31 | 2027-01-02 | 20,346 | 20,029 | 4 | 43 | 5,362 | 8 | 63 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 0 | 1 | 4 |
| City Market | 10/12 | 2027-01-02 | 800 | 800 | 0 | 4 | 0 | 2 | 22 |
| Super Bareket | 6/6 | 2027-01-02 | 4,189 | 4,187 | 0 | 6 | 0 | 0 | 15 |
| Keshet Teamim | 5/6 | 2027-01-02 | 10,709 | 9,884 | 1,954 | 16 | 3,323 | 1 | 17 |
| Good Pharm | 17/17 | 2027-01-02 | 5,739 | 5,681 | 0 | 6 | 0 | 0 | 37 |
| Super-Pharm | 10/10 | 2027-01-01 | 6,677 | 5,893 | 215 | 530 | 94 | 0 | 32 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 634 BE בת ים | 5,588 | 3,126 | 25.6 | 3,130 | 25.7 |
| Rami Levy | 43 ראשון לציון | 13,369 | 5,160 | 20.8 | 5,162 | 20.9 |
| Victory | 76 בת ים | 6,517 | 2,627 | 24.4 | 2,633 | 24.5 |
| Yochananof | 73 חולון המרכבה | 11,755 | 4,114 | 21.3 | 4,114 | 21.3 |
| Osher Ad | 25 ראשון לציון | 5,785 | 1,898 | 22.5 | 1,898 | 22.5 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,644 | 1,778 | 19.8 | 1,794 | 20.0 |
| Hatzi Hinam | 205 כל בו חצי חינם לחי | 10,964 | 2,758 | 27.9 | 2,758 | 27.9 |
| Tiv Taam | 14 ראשון מזרח | 23,911 | 3,165 | 22.6 | 7,198 | 21.2 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,683 | 218 | 30.3 | 218 | 30.3 |
| Fresh Market / Super Dosh | 35 סופר דוש קניון בת ים | 13,746 | 4,571 | 22.8 | 4,571 | 22.8 |
| Super Yuda | 230 סופר יודה חולון | 5,550 | 1,013 | 23.7 | 1,013 | 23.7 |
| City Market | 11 נרקיסים | 4,742 | 724 | 29.7 | 724 | 29.7 |
| Super Bareket | 6 תל אביב | 6,350 | 138 | 21.1 | 138 | 21.1 |
| Keshet Teamim | 24 ראשון לציון מערב | 22,139 | 5,004 | 17.7 | 6,636 | 17.6 |
| Good Pharm | 146 ראשל"צ - הרצל | 4,420 | 1,204 | 24.5 | 1,204 | 24.5 |
| Super-Pharm | 136 סופר-פארם גאלרי רשל"צ | 9,762 | 3,275 | 27.8 | 3,388 | 27.8 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 0 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 1 |
| keshet-teamim | club | מועדון הקמעונאי | Keshet Teamim club (מועדון הקמעונאי) | yes | 656 |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 9 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 19 |
| rami-levy | credit card | מועדון לקוחות אשראי | Rami Levy credit card | yes | 20 |
| shufersal | club | מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי | Shufersal club (מועדון לקוחות & מועדון לקוחות עס. & מועדון עובדי ע.רעננה & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & עמותת לשובע-אשראי & מועדון לקוחות & עובדים & מועדון לקוחות & מועדון עובדים אשראי & מועדון לקוחות אשראי & מועדון עובדים אשראי & מועדון קיבוצים & מועדון לקוחות פ & מועדון עובדים & מועדון לקוחות פ משולב & מועדון לקוחות & עובדי בי"ח תל השומר & עובדי בי"ח תה"ש-משולב & בי"ח (בלנסון/השרון/שנייד & בי"ח משולב(בלנס/השרון/שנ & ארגון עובדים & ארגון עובדים משולב & מועדון לקוחות & מועדון לקוחות אשראי & הקרן לרווחה & זכייני אקספרס משולב & מועדון לקוחות & זכייני אקספרס רגיל & מועדון לקוחות & הקרן לידידות-רגיל & הקרן לידידות-אשראי & עמותת לשובע & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & אקים-רגיל & אקים-משולב & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & לקוחות באשראי & הקרן לרווחה-אשראי & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות & מועדון לקוחות , 3 - מועדון לקוחות באשראי) | yes | 2 |
| shufersal | club | מועדון לקוחות של הקמעונאי | Shufersal club (מועדון לקוחות של הקמעונאי) | yes | 0 |
| shufersal | club | עמותת לשובע-אשראי & עמותת לשובע | Leshova charity members | no | 1 |
| shufersal | credit card | מועדון אשראי של הקמעונאי | Shufersal credit card | yes | 190 |
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 23 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,152 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 17 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 35 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 47 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 15 |

## Sample unknown item keys (one branch per chain)

- **Rami Levy**: `00000059092513`, `07290002680390`, `07290116051413`, `07290120120334`, `07290122883411`
- **Victory**: `07290002974239`, `07290019393634`, `07290019393658`, `07290020452764`, `victory:25675120068`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `06953270940863`, `07290109581224`, `07290122781885`, `08719128110332`
- **Hatzi Hinam**: `00612477571763`, `07297010014810`, `07297449917676`, `07297449949516`, `07297449980908`
- **Fresh Market / Super Dosh**: `00000087311396`, `07290013927989`, `07290110566623`, `07290119374007`, `fresh-market:1358115`
- **Keshet Teamim**: `00000090076527`, `04810128010395`, `05901064778513`, `07290015381116`, `07742230478893`
- **Super-Pharm**: `07290122853063`, `08011607254170`, `08011607254262`, `08011607387991`, `08011607388028`

## Errors

- **Osher Ad**: osher-ad branch 24: no PromoFull file listed
- **Osher Ad**: osher-ad branch 25: no PromoFull file listed
- **Osher Ad**: osher-ad branch 32: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 302: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 316: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 318: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 319: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 324: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 328: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 330: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 346: no PromoFull file listed
- **Super Yuda**: chain failed: PortalError: cerberus: login rejected for user 'yuda_ho'
- **City Market**: city-market branch 18: no PromoFull file listed
- **City Market**: city-market branch 6: no PromoFull file listed
- **Keshet Teamim**: keshet-teamim branch 91: no PromoFull file listed
