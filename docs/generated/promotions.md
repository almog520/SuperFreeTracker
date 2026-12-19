# Promotion load

Generated 2026-12-19T10:38+00:00 by `backend/scripts/load_promos.py`.

Database: 40,789 promotions, 184,745 promotion items, 265,976 branch links, 288 MB. Removed 0 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 82/82 | 2026-12-19 | 85,496 | 78,242 | 250 | 6 | 0 | 0 | 308 |
| Rami Levy | 14/14 | 2026-12-19 | 19,955 | 16,072 | 116 | 20 | 8,863 | 0 | 174 |
| Victory | 15/15 | 2026-12-18 | 14,924 | 14,814 | 50 | 6,763 | 442 | 0 | 57 |
| Yochananof | 0/7 |  | 0 | 0 | 0 | 0 | 0 | 7 | 4 |
| Osher Ad | 3/3 | 2026-12-19 | 2,448 | 2,445 | 0 | 1 | 1,298 | 0 | 16 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-18 | 49,422 | 46,189 | 1,402 | 6 | 80,034 | 0 | 118 |
| Hatzi Hinam | 8/8 | 2026-12-18 | 7,930 | 7,869 | 0 | 0 | 29,204 | 0 | 30 |
| Tiv Taam | 0/24 |  | 0 | 0 | 0 | 0 | 0 | 24 | 10 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-19 | 2,257 | 2,257 | 0 | 12 | 0 | 0 | 27 |
| Fresh Market / Super Dosh | 0/31 |  | 0 | 0 | 0 | 0 | 0 | 31 | 7 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 0 | 17 | 11 |
| City Market | 10/12 | 2026-12-19 | 1,027 | 1,027 | 0 | 0 | 0 | 2 | 35 |
| Super Bareket | 6/6 | 2026-12-19 | 4,187 | 4,184 | 0 | 0 | 0 | 0 | 23 |
| Keshet Teamim | 1/6 | 2026-12-19 | 1,892 | 1,690 | 0 | 0 | 638 | 5 | 22 |
| Good Pharm | 17/17 | 2026-12-19 | 6,097 | 5,833 | 0 | 0 | 0 | 0 | 61 |
| Super-Pharm | 10/10 | 2026-12-18 | 7,873 | 7,582 | 171 | 214 | 72 | 0 | 72 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,024 | 4,169 | 21.0 | 4,169 | 21.0 |
| Rami Levy | 50 חולון | 14,802 | 5,679 | 21.6 | 5,681 | 21.7 |
| Victory | 76 בת ים | 6,621 | 2,697 | 24.1 | 2,704 | 24.1 |
| Yochananof | 73 חולון המרכבה | 11,776 | 4,030 | 21.4 | 4,030 | 21.4 |
| Osher Ad | 25 ראשון לציון | 5,849 | 1,930 | 22.6 | 1,930 | 22.6 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,695 | 2,344 | 21.3 | 2,353 | 21.7 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,892 | 2,719 | 29.0 | 2,719 | 29.0 |
| Tiv Taam | 14 ראשון מזרח | 23,615 | 3,122 | 22.3 | 7,289 | 21.1 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,815 | 2,952 | 22.1 | 2,952 | 22.1 |
| Fresh Market / Super Dosh | 10 היפר דודו באר יעקב | 10,541 | 3,786 | 22.7 | 3,786 | 22.7 |
| Super Yuda | 230 סופר יודה חולון | 5,550 | 1,021 | 23.7 | 1,021 | 23.7 |
| City Market | 11 נרקיסים | 4,846 | 820 | 29.1 | 820 | 29.1 |
| Super Bareket | 7 ראשון לציון בקר | 6,638 | 2,376 | 20.5 | 2,376 | 20.5 |
| Keshet Teamim | 24 ראשון לציון מערב | 21,951 | 5,008 | 17.7 | 6,601 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,336 | 1,288 | 26.1 | 1,288 | 26.1 |
| Super-Pharm | 141 סופר-פארם וייצמן חולון | 9,265 | 3,629 | 28.0 | 3,678 | 28.1 |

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
| super-pharm | credit card | לייף סטייל | Super-Pharm club (לייף סטייל) | yes | 19 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,122 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 14 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 52 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 67 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 15 |

## Sample unknown item keys (one branch per chain)

- **Rami Levy**: `00000059092513`, `07290019621225`, `07290116059846`, `07290120091634`, `07290122884357`
- **Victory**: `07290002974239`, `07290019393634`, `07290019393665`, `victory:25675120037`, `victory:3405204`
- **Osher Ad**: `00000072992357`, `06112017100384`, `07290020030252`, `07290118379133`, `07297619005004`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03609231792615`, `03664944329558`, `07290020657039`, `07296021145193`
- **Hatzi Hinam**: `00612477571763`, `07297010046569`, `07297449935250`, `07297449950949`, `07297449981189`
- **Keshet Teamim**: `00000090076527`, `04810206007002`, `06258850032465`, `07290015381116`, `07742230478893`
- **Super-Pharm**: `00810023678663`, `00810023678670`, `08809543253360`, `08809543253377`, `08809543253506`

## Errors

- **Yochananof**: yochananof branch 15: no PromoFull file listed
- **Yochananof**: yochananof branch 19: no PromoFull file listed
- **Yochananof**: yochananof branch 25: no PromoFull file listed
- **Yochananof**: yochananof branch 29: no PromoFull file listed
- **Yochananof**: yochananof branch 32: no PromoFull file listed
- **Yochananof**: yochananof branch 35: no PromoFull file listed
- **Yochananof**: yochananof branch 73: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 14: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 156: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 20: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 514: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 519: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 57: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 58: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 59: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 6: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 61: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 63: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 68: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 70: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 71: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 73: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 74: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 75: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 79: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 80: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 82: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 88: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 89: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 91: no PromoFull file listed
- **Tiv Taam**: tiv-taam branch 96: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 10: no PromoFull file listed
- **Fresh Market / Super Dosh**: fresh-market branch 23: no PromoFull file listed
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
- … and 26 more
