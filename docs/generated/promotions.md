# Promotion load

Generated 2026-12-14T07:53+00:00 by `backend/scripts/load_promos.py`.

Database: 27,718 promotions, 117,194 promotion items, 210,137 branch links, 372 MB. Removed 0 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 82/82 | 2026-12-14 | 85,207 | 78,733 | 177 | 5,577 | 108 | 0 | 222 |
| Rami Levy | 14/14 | 2026-12-14 | 19,605 | 15,766 | 116 | 303 | 6,326 | 0 | 149 |
| Victory | 15/15 | 2026-12-11 | 14,864 | 14,762 | 45 | 6,821 | 536 | 0 | 44 |
| Yochananof | 7/7 | 2026-12-14 | 8,741 | 8,576 | 92 | 114 | 109 | 0 | 55 |
| Osher Ad | 3/3 | 2026-12-14 | 2,318 | 2,315 | 0 | 48 | 1,385 | 0 | 13 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-10, 2026-12-11 | 46,918 | 44,226 | 1,132 | 364 | 79,181 | 0 | 87 |
| Hatzi Hinam | 8/8 | 2026-12-11 | 7,539 | 7,482 | 0 | 117 | 30,354 | 0 | 21 |
| Tiv Taam | 24/24 | 2026-12-14 | 22,805 | 22,618 | 12,702 | 407 | 1,019 | 0 | 297 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-14 | 2,140 | 2,140 | 0 | 72 | 0 | 0 | 19 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,036 | 4,199 | 21.5 | 4,212 | 21.7 |
| Rami Levy | 50 חולון | 14,764 | 5,695 | 26.7 | 5,703 | 26.8 |
| Victory | 76 בת ים | 6,641 | 2,621 | 23.8 | 2,624 | 23.8 |
| Yochananof | 73 חולון המרכבה | 11,766 | 4,112 | 22.7 | 4,112 | 22.7 |
| Osher Ad | 25 ראשון לציון | 5,876 | 1,858 | 22.0 | 1,858 | 22.0 |
| Yeinot Bitan / Carrefour | 183 קרפור סיטי עוזיאל בת ים | 6,195 | 1,631 | 23.7 | 1,634 | 23.8 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,823 | 2,545 | 28.8 | 2,545 | 28.8 |
| Tiv Taam | 14 ראשון מזרח | 23,588 | 3,121 | 26.4 | 7,283 | 22.9 |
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
- **Rami Levy**: `00000059082637`, `07290017641768`, `07290116053042`, `07290118666516`, `07290121048880`
- **Victory**: `07290002974239`, `07290019393627`, `07290019393658`, `07290020452764`, `victory:25675120068`
- **Yochananof**: `00883314105193`, `07290013021069`, `07290018071434`, `07290107944724`, `07290123374482`
- **Osher Ad**: `00000072992357`, `06112017105143`, `07290020030245`, `07290116858869`, `07297619004960`
- **Yeinot Bitan / Carrefour**: `00000059082637`, `03608144305905`, `03664944213451`, `07290016818550`, `07296021129063`
- **Hatzi Hinam**: `00000087311396`, `07297010019785`, `07297449934819`, `07297449950468`, `07297449980953`
- **Tiv Taam**: `00654749350010`, `07290011651756`, `07290015459006`, `07290103612993`, `08016744806824`
