# Promotion load

Generated 2026-12-13T21:51+00:00 by `backend/scripts/load_promos.py`.

Database: 6,145 promotions, 45,593 promotion items, 32,425 branch links, 255 MB. Removed 0 ended promotions.

| Chain | Branches loaded | File date(s) | Promotions | Priced | Club only | Items | Unknown items | Errors | Seconds |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 82/82 | 2026-12-13 | 83,730 | 77,255 | 177 | 285,999 | 189 | 0 | 216 |
| Rami Levy | 14/14 | 2026-12-13 | 19,633 | 15,796 | 116 | 57,031 | 6,772 | 0 | 42 |
| Victory | 15/15 | 2026-12-11 | 14,864 | 14,762 | 45 | 35,956 | 568 | 0 | 40 |
| Yochananof | 7/7 | 2026-12-13 | 8,698 | 8,533 | 92 | 25,555 | 109 | 0 | 20 |
| Osher Ad | 3/3 | 2026-12-13 | 2,317 | 2,314 | 0 | 7,619 | 1,418 | 0 | 10 |
| Yeinot Bitan / Carrefour | 0/28 |  | 0 | 0 | 0 | 0 | 0 | 1 | 16 |
| Hatzi Hinam | 8/8 | 2026-12-11 | 7,539 | 7,482 | 0 | 36,076 | 31,303 | 0 | 19 |
| Tiv Taam | 24/24 | 2026-12-13 | 22,788 | 22,601 | 12,682 | 93,062 | 1,062 | 0 | 101 |
| Super Sapir (incl. Neto Hischon) | 7/7 | 2026-12-13 | 2,098 | 2,098 | 0 | 11,689 | 0 | 0 | 17 |

Promotions are counted per branch (a chain-wide deal counts once per branch). Unknown items are promotion items with no price at any branch yet; they are skipped.

## Deals at one branch per chain

Items with a deal cheaper than the regular price, for any shopper and for a shopper in every public club of the chain (basket minimums ignored).

| Chain | Branch | Items | With deal, everyone | Avg saving % | With deal, clubs | Avg saving % |
| --- | --- | --- | --- | --- | --- | --- |
| Hatzi Hinam | 204 כל בו חצי חינם מרכבה | 11,823 | 2,685 | 28.7 | 2,685 | 28.7 |
| Tiv Taam | 14 ראשון מזרח | 23,637 | 3,125 | 26.4 | 7,291 | 22.9 |
| Super Sapir (incl. Neto Hischon) | 84 נטו ח. בת ים* ת. | 8,698 | 2,607 | 21.4 | 2,607 | 21.4 |

## Clubs found

| Chain | Type | Label | Name | Public | Promotions |
| --- | --- | --- | --- | --- | --- |
| tiv-taam | club | המועדון החדש | Tiv Taam club | yes | 2,107 |

## Errors

- **Yeinot Bitan / Carrefour**: chain failed: AttributeError: 'str' object has no attribute 'get'
