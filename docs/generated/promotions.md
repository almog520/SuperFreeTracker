# Promotion load

Generated 2026-12-14T15:49+00:00 by `backend/scripts/load_promos.py`.

Database: 29,472 promotions, 121,935 promotion items, 211,626 branch links, 380 MB. Removed 0 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items written | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 82/82 | 2026-12-14 | 85,209 | 78,735 | 177 | 5,357 | 108 | 0 | 198 |
| Rami Levy | 14/14 | 2026-12-14 | 19,686 | 15,788 | 116 | 38 | 6,338 | 0 | 44 |
| Victory | 15/15 | 2026-12-14 | 15,865 | 15,748 | 42 | 6,761 | 608 | 0 | 40 |
| Yochananof | 7/7 | 2026-12-14 | 8,741 | 8,576 | 92 | 84 | 109 | 0 | 20 |
| Osher Ad | 3/3 | 2026-12-14 | 2,417 | 2,414 | 0 | 52 | 1,397 | 0 | 9 |
| Yeinot Bitan / Carrefour | 28/28 | 2026-12-14 | 47,030 | 44,393 | 1,260 | 320 | 82,621 | 0 | 80 |
| Hatzi Hinam | 8/8 | 2026-12-14 | 7,733 | 7,672 | 0 | 0 | 30,446 | 0 | 19 |
| Tiv Taam | 24/24 | 2026-12-14 | 22,805 | 22,618 | 12,702 | 394 | 1,019 | 0 | 89 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-14 | 2,140 | 2,140 | 0 | 70 | 0 | 0 | 17 |
| Super-Pharm | 0/0 |  | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped. Items written: promotion items new or changed since the last load.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 241 יוניברס בני ברק איילון | 9,036 | 4,199 | 21.5 | 4,212 | 21.7 |
| Rami Levy | 50 חולון | 14,764 | 5,597 | 23.0 | 5,605 | 23.1 |
| Victory | 76 בת ים | 6,641 | 2,703 | 24.1 | 2,705 | 24.1 |
| Yochananof | 73 חולון המרכבה | 11,766 | 4,112 | 22.7 | 4,112 | 22.7 |
| Osher Ad | 25 ראשון לציון | 5,876 | 1,915 | 22.1 | 1,915 | 22.1 |
| Yeinot Bitan / Carrefour | 37 קרפור מרקט  אור יהודה | 7,660 | 2,258 | 25.3 | 2,268 | 25.6 |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,823 | 2,555 | 28.8 | 2,555 | 28.8 |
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
| yeinot-bitan | credit card | מועדון אפליקציה | Carrefour app club | yes | 54 |
| yeinot-bitan | credit card | מועדון קרפור אשראי | Carrefour credit card | yes | 69 |
| yochananof | club | מועדון עובדים | Yochananof employees' club | no | 14 |

## Sample unknown item keys (one branch per chain)

- **Shufersal**: `08006540428368`, `shufersal:8464604`
- **Rami Levy**: `00000059082637`, `07290019170839`, `07290116057545`, `07290118661962`, `07290121045247`
- **Victory**: `07290002974239`, `07290019393627`, `07290019393665`, `07290020452764`, `08019428009207`
- **Yochananof**: `00883314105193`, `07290013021069`, `07290018071434`, `07290107944724`, `07290123374482`
- **Osher Ad**: `00000072992357`, `06369469830172`, `07290020030245`, `07290116858883`, `07297619004953`
- **Yeinot Bitan / Carrefour**: `00000059082637`, `03610882891435`, `03664944578338`, `07290020657039`, `07296021145179`
- **Hatzi Hinam**: `00000087311396`, `07297010019723`, `07297449934772`, `07297449950437`, `07297449980953`
- **Tiv Taam**: `00654749350010`, `07290011651756`, `07290015459006`, `07290103612993`, `08016744806824`
