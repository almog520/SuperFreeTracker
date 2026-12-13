# Promotion load

Generated 2026-12-13T22:58+00:00 by `backend/scripts/load_promos.py`.

Database: 27,532 promotions, 116,525 promotion items, 208,634 branch links, 222 MB. Removed 0 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 82/82 | 2026-12-13 | 83,730 | 77,255 | 177 | 4,781 | 122 | 0 | 301 |
| Rami Levy | 14/14 | 2026-12-13, 2026-12-14 | 19,612 | 15,773 | 116 | 286 | 6,405 | 0 | 69 |
| Victory | 15/15 | 2026-12-11 | 14,864 | 14,762 | 45 | 6,824 | 543 | 0 | 61 |
| Yochananof | 7/7 | 2026-12-13, 2026-12-14 | 8,710 | 8,545 | 92 | 144 | 109 | 0 | 32 |
| Osher Ad | 3/3 | 2026-12-13 | 2,317 | 2,314 | 0 | 5 | 1,403 | 0 | 15 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-10, 2026-12-11 | 46,918 | 44,226 | 1,132 | 301 | 80,650 | 0 | 120 |
| Hatzi Hinam | 8/8 | 2026-12-11 | 7,539 | 7,482 | 0 | 2 | 31,287 | 0 | 30 |
| Tiv Taam | 24/24 | 2026-12-14 | 22,805 | 22,618 | 12,702 | 463 | 1,067 | 0 | 179 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-14 | 2,139 | 2,139 | 0 | 70 | 0 | 0 | 26 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 5,963 | 2,445 | 21.5 | 2,453 | 21.7 |
| Rami Levy | 50 חולון | 13,081 | 4,875 | 27.5 | 4,880 | 27.5 |
| Victory | 76 בת ים | 6,641 | 2,621 | 23.8 | 2,624 | 23.8 |
| Yochananof | 73 חולון המרכבה | 11,766 | 4,093 | 22.7 | 4,093 | 22.7 |
| Osher Ad | 25 ראשון לציון | 5,882 | 1,841 | 22.0 | 1,841 | 22.0 |
| Yeinot Bitan / Carrefour | 183 קרפור סיטי עוזיאל בת ים | 6,195 | 1,631 | 23.7 | 1,634 | 23.8 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,823 | 2,545 | 28.8 | 2,545 | 28.8 |
| Tiv Taam | 14 ראשון מזרח | 23,637 | 3,124 | 26.4 | 7,289 | 23.0 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,700 | 2,733 | 21.7 | 2,733 | 21.7 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| rami-levy | club | מועדון חברתי | Rami Levy social club | yes | 7 |
| rami-levy | club | מועדון שיווק השקמה | Rami Levy club | yes | 11 |
| rami-levy | credit card | מועדון לקוחות אשראי | Rami Levy credit card | yes | 12 |
| shufersal | club | עמותת לשובע-אשראי & עמותת לשובע | Leshova charity members | no | 1 |
| shufersal | credit card | מועדון אשראי של הקמעונאי | Shufersal credit card | yes | 12 |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,109 |
| victory | credit card | מועדון אשראי של הקמעונאי | Victory credit card | yes | 10 |
| yeinot-bitan | club | לקוח זמני אשראי | Carrefour temporary credit customer | no | 0 |
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 22 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 37 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 14 |

## Sample unknown item keys (one branch per chain)

- **Shufersal**: `08006540428368`, `shufersal:8464604`
- **Rami Levy**: `00000059082637`, `07290015821148`, `07290116053011`, `07290118666516`, `07290121048897`
- **Victory**: `07290002974239`, `07290019393450`, `07290019393641`, `07290019926948`, `victory:25675120044`
- **Yochananof**: `00883314105193`, `07290013021045`, `07290013021342`, `07290100850466`, `07290107944724`
- **Osher Ad**: `00000072992357`, `06102026101359`, `07290019865827`, `07290116854885`, `07297619004953`
- **Yeinot Bitan / Carrefour**: `00000059082637`, `03608144305905`, `03664944221043`, `07290016610024`, `07296021125751`
- **Hatzi Hinam**: `00000087311396`, `07297010018351`, `07297449934536`, `07297449949912`, `07297449980847`
- **Tiv Taam**: `00654749350010`, `07290011552732`, `07290015458986`, `07290019709558`, `08016744806787`
