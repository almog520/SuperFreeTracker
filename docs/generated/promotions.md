# Promotion load

Generated 2026-12-20T10:52+00:00 by `backend/scripts/load_promos.py`.

Database: 40,809 promotions, 183,424 promotion items, 265,730 branch links, 289 MB. Removed 0 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 83/83 | 2026-12-20 | 85,667 | 78,390 | 181 | 63 | 0 | 0 | 307 |
| Rami Levy | 0/14 |  | 0 | 0 | 0 | 0 | 0 | 1 | 94 |
| Victory | 15/15 | 2026-12-19 | 14,938 | 14,828 | 50 | 6,757 | 437 | 0 | 54 |
| Yochananof | 0/7 |  | 0 | 0 | 0 | 0 | 0 | 1 | 94 |
| Osher Ad | 0/3 |  | 0 | 0 | 0 | 0 | 0 | 1 | 94 |
| Yeinot Bitan / Carrefour | 24/28 | 2026-12-19 | 42,334 | 39,562 | 1,212 | 6 | 68,429 | 1 | 96 |
| Hatzi Hinam | 8/8 | 2026-12-19 | 7,931 | 7,870 | 0 | 0 | 29,095 | 0 | 28 |
| Tiv Taam | 0/24 |  | 0 | 0 | 0 | 0 | 0 | 1 | 94 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-20 | 2,216 | 2,216 | 0 | 12 | 0 | 0 | 26 |
| Fresh Market / Super Dosh | 0/31 |  | 0 | 0 | 0 | 0 | 0 | 1 | 94 |
| Super Yuda | 0/17 |  | 0 | 0 | 0 | 0 | 0 | 1 | 94 |
| City Market | 10/12 | 2026-12-20 | 904 | 904 | 0 | 0 | 0 | 2 | 33 |
| Super Bareket | 6/6 | 2026-12-20 | 4,171 | 4,168 | 0 | 0 | 0 | 0 | 22 |
| Keshet Teamim | 0/6 |  | 0 | 0 | 0 | 0 | 0 | 1 | 94 |
| Good Pharm | 17/17 | 2026-12-20 | 6,050 | 5,787 | 0 | 0 | 0 | 0 | 56 |
| Super-Pharm | 10/10 | 2026-12-19 | 7,892 | 7,600 | 171 | 213 | 72 | 0 | 66 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,024 | 4,166 | 21.0 | 4,166 | 21.0 |
| Rami Levy | 50 חולון | 14,784 | 5,625 | 21.6 | 5,627 | 21.7 |
| Victory | 76 בת ים | 6,605 | 2,679 | 24.1 | 2,686 | 24.1 |
| Yochananof | 73 חולון המרכבה | 11,776 | 4,022 | 21.4 | 4,022 | 21.4 |
| Osher Ad | 25 ראשון לציון | 5,849 | 1,906 | 22.5 | 1,906 | 22.5 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,702 | 2,348 | 21.3 | 2,357 | 21.6 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,893 | 2,723 | 29.0 | 2,723 | 29.0 |
| Tiv Taam | 14 ראשון מזרח | 23,615 | 3,121 | 22.3 | 7,288 | 21.1 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,756 | 2,970 | 22.2 | 2,970 | 22.2 |
| Fresh Market / Super Dosh | 10 היפר דודו באר יעקב | 10,541 | 3,747 | 22.6 | 3,747 | 22.6 |
| Super Yuda | 230 סופר יודה חולון | 5,550 | 1,021 | 23.7 | 1,021 | 23.7 |
| City Market | 11 נרקיסים | 4,848 | 814 | 29.1 | 814 | 29.1 |
| Super Bareket | 7 ראשון לציון בקר | 6,572 | 2,354 | 20.5 | 2,354 | 20.5 |
| Keshet Teamim | 24 ראשון לציון מערב | 21,951 | 5,007 | 17.7 | 6,600 | 17.5 |
| Good Pharm | 752 קרית אונו - קניון אונו | 4,297 | 1,279 | 26.0 | 1,279 | 26.0 |
| Super-Pharm | 141 סופר-פארם וייצמן חולון | 9,267 | 3,632 | 28.0 | 3,681 | 28.1 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| fresh-market | club | לקוחות 2 | Fresh Market / Super Dosh club (לקוחות 2) | yes | 0 |
| fresh-market | club | עובדי פז | Fresh Market / Super Dosh club (עובדי פז) | yes | 1 |
| fresh-market | club | עובדי פרשמרקט | Fresh Market / Super Dosh club (עובדי פרשמרקט) | yes | 1 |
| keshet-teamim | club | מועדון הקמעונאי | Keshet Teamim club (מועדון הקמעונאי) | yes | 636 |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 8 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 12 |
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

- **Victory**: `07290002974239`, `07290019393641`, `07290019926948`, `victory:25675120044`, `victory:76840100125`
- **Yeinot Bitan / Carrefour**: `00000059092513`, `03609231257725`, `03664944362555`, `07290100850909`, `07296021145209`
- **Hatzi Hinam**: `00612477571763`, `07297010046613`, `07297449935298`, `07297449950963`, `07297449981196`
- **Super-Pharm**: `00810023678663`, `00810023678670`, `08809543253360`, `08809543253377`, `08809543253506`

## Errors

- **Rami Levy**: chain failed: PortalError: GET https://url.publishedprices.co.il/login failed after 3 attempts: timed out
- **Yochananof**: chain failed: PortalError: GET https://url.publishedprices.co.il/login failed after 3 attempts: timed out
- **Osher Ad**: chain failed: PortalError: GET https://url.publishedprices.co.il/login failed after 3 attempts: timed out
- **Yeinot Bitan / Carrefour**: yeinot-bitan: 4 branches not in the Kaggle promo file (408, 426, 63, 752)
- **Tiv Taam**: chain failed: PortalError: GET https://url.publishedprices.co.il/login failed after 3 attempts: timed out
- **Fresh Market / Super Dosh**: chain failed: PortalError: GET https://url.publishedprices.co.il/login failed after 3 attempts: timed out
- **Super Yuda**: chain failed: PortalError: GET https://url.publishedprices.co.il/login failed after 3 attempts: timed out
- **City Market**: city-market branch 18: no PromoFull file listed
- **City Market**: city-market branch 6: no PromoFull file listed
- **Keshet Teamim**: chain failed: PortalError: GET https://url.publishedprices.co.il/login failed after 3 attempts: timed out
