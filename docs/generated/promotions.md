# Promotion load

Generated 2026-12-13T22:14+00:00 by `backend/scripts/load_promos.py`.

Database: 27,487 promotions, 116,317 promotion items, 208,627 branch links, 269 MB. Removed 0 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 82/82 | 2026-12-13 | 83,730 | 77,255 | 177 | 285,999 | 189 | 0 | 204 |
| Rami Levy | 14/14 | 2026-12-13 | 19,633 | 15,796 | 116 | 57,031 | 6,772 | 0 | 46 |
| Victory | 15/15 | 2026-12-11 | 14,864 | 14,762 | 45 | 35,956 | 568 | 0 | 39 |
| Yochananof | 7/7 | 2026-12-13 | 8,698 | 8,533 | 92 | 25,555 | 109 | 0 | 19 |
| Osher Ad | 3/3 | 2026-12-13 | 2,317 | 2,314 | 0 | 7,619 | 1,418 | 0 | 10 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-10, 2026-12-11 | 46,918 | 44,226 | 1,132 | 139,440 | 80,762 | 0 | 77 |
| Hatzi Hinam | 8/8 | 2026-12-11 | 7,539 | 7,482 | 0 | 36,076 | 31,303 | 0 | 19 |
| Tiv Taam | 24/24 | 2026-12-13 | 22,788 | 22,601 | 12,682 | 93,062 | 1,062 | 0 | 142 |
| Super Sapir (incl. Neto Hischon) | 5/7 | 2026-12-14 | 1,484 | 1,484 | 0 | 9,438 | 21 | 2 | 15 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,026 | 4,129 | 21.5 | 4,142 | 21.7 |
| Rami Levy | 50 חולון | 14,776 | 5,700 | 26.6 | 5,708 | 26.7 |
| Victory | 76 בת ים | 6,641 | 2,621 | 23.8 | 2,624 | 23.8 |
| Yochananof | 73 חולון המרכבה | 11,766 | 4,093 | 22.7 | 4,093 | 22.7 |
| Osher Ad | 25 ראשון לציון | 5,882 | 1,841 | 22.0 | 1,841 | 22.0 |
| Yeinot Bitan / Carrefour | 183 קרפור סיטי עוזיאל בת ים | 6,195 | 1,631 | 23.7 | 1,634 | 23.8 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,823 | 2,545 | 28.8 | 2,545 | 28.8 |
| Tiv Taam | 14 ראשון מזרח | 23,637 | 3,125 | 26.4 | 7,291 | 22.9 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,698 | 2,731 | 21.7 | 2,731 | 21.7 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 7 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 11 |
| rami-levy | credit card | מועדון לקוחות אשראי | Rami Levy credit card | yes | 12 |
| shufersal | club | עמותת לשובע-אשראי & עמותת לשובע | Leshova charity members | no | 1 |
| shufersal | credit card | מועדון אשראי של הקמעונאי | Shufersal credit card | yes | 12 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,107 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 10 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 22 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 37 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 14 |

## Sample unknown item keys (one branch per chain)

- **Shufersal**: `08006540428368`, `08700216420396`, `08700216420396`, `shufersal:8464604`
- **Rami Levy**: `00610260017214`, `07290002681519`, `07290108276640`, `07290118666899`, `07798132720073`
- **Victory**: `07290002974239`, `07290019393450`, `07290019393641`, `07290019926948`, `victory:25675120044`
- **Yochananof**: `00883314105193`, `07290013021069`, `07290018071434`, `07290107944724`, `07290123374482`
- **Osher Ad**: `00000072992357`, `06112017100384`, `07290019779919`, `07290116536873`, `07297619004939`
- **Yeinot Bitan / Carrefour**: `00000059082637`, `03608144305905`, `03664944296850`, `07290016610116`, `07296021125751`
- **Hatzi Hinam**: `00000087311396`, `07297010018344`, `07297449934536`, `07297449949936`, `07297449980861`
- **Tiv Taam**: `00654749350010`, `07290011552732`, `07290015458986`, `07290019709558`, `08016744806800`
- **Super Sapir (incl. Neto Hischon)**: `07290013541369`, `07290013541369`, `07290119772292`, `07290119772292`, `08500001484004`

## Errors

- **Super Sapir (incl. Neto Hischon)**: neto-hischon branch 190: PortalError: GET https://supersapir.binaprojects.com/Download/PromoFull7290058156016-001-190-20261214-000413.GZ -> HTTP 404
- **Super Sapir (incl. Neto Hischon)**: neto-hischon branch 160: PortalError: GET https://supersapir.binaprojects.com/Download/PromoFull7290058156016-004-160-20261214-000413.GZ -> HTTP 404
