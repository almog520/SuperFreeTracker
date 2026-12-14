# Storage report

Generated 2026-12-14T17:31+00:00 by `backend/scripts/storage_report.py`. Database size: **270 MB**.

| Table | Total | Data | Indexes | Rows (est.) |
| --- | --- | --- | --- | --- |
| price_history | 183 MB | 80 MB | 103 MB | 1,592,573 |
| product | 28 MB | 17 MB | 11 MB | 107,120 |
| promotion_store | 19 MB | 11 MB | 8576 kB | 260,193 |
| promotion_item | 19 MB | 9712 kB | 9880 kB | 187,406 |
| promotion | 8936 kB | 6048 kB | 2848 kB | 39,519 |
| store | 768 kB | 488 kB | 240 kB | 1,572 |
| price_load | 328 kB | 224 kB | 72 kB | 1,782 |
| promo_load | 144 kB | 64 kB | 40 kB | 390 |
| club | 96 kB | 24 kB | 32 kB | 15 |
| chain | 32 kB | 8192 bytes | 16 kB | 9 |
| app_setting | 32 kB | 8192 bytes | 16 kB | 4 |
| schema_migration | 32 kB | 8192 bytes | 16 kB | 10 |
| user_settings | 32 kB | 8192 bytes | 16 kB | 1 |

## Shared price lists

Zones: distinct current price lists among a chain's branches. Rows at modal price: rows equal to the chain's most common price for that product. Distinct (product, price): rows a store keyed by chain instead of branch would need.

| Chain | Branches | Current rows | Zones | Rows at modal price | Products | Distinct (product, price) |
| --- | --- | --- | --- | --- | --- | --- |
| shufersal | 82 | 414,744 | 82 | 268,984 (65%) | 23,501 | 44,569 |
| tiv-taam | 24 | 203,739 | 24 | 158,839 (78%) | 28,670 | 41,157 |
| yeinot-bitan | 19 | 112,088 | 19 | 91,837 (82%) | 14,782 | 24,809 |
| fresh-market | 11 | 105,476 | 11 | 75,789 (72%) | 17,419 | 30,279 |
| super-yuda | 17 | 104,972 | 17 | 104,660 (100%) | 12,918 | 13,130 |
| rami-levy | 14 | 100,752 | 14 | 73,329 (73%) | 18,564 | 28,510 |
| super-pharm | 10 | 82,958 | 10 | 80,233 (97%) | 13,952 | 16,184 |
| victory | 15 | 71,895 | 15 | 53,350 (74%) | 11,161 | 16,155 |
| yochananof | 7 | 68,986 | 7 | 52,887 (77%) | 14,273 | 22,498 |
| keshet-teamim | 4 | 57,769 | 4 | 55,891 (97%) | 24,922 | 26,322 |
| hatzi-hinam | 8 | 55,545 | 8 | 55,436 (100%) | 17,038 | 17,131 |
| good-pharm | 17 | 55,483 | 17 | 55,480 (100%) | 8,486 | 8,487 |
| city-market | 10 | 35,386 | 10 | 27,168 (77%) | 10,047 | 16,146 |
| super-bareket | 5 | 29,543 | 5 | 26,402 (89%) | 10,151 | 12,241 |
| neto-hischon | 7 | 20,623 | 7 | 14,975 (73%) | 11,220 | 16,391 |
| osher-ad | 3 | 17,795 | 3 | 16,740 (94%) | 6,967 | 8,022 |

## Loads per chain and day

| Chain | Price date | Branches | Items | Changed |
| --- | --- | --- | --- | --- |
| city-market | 2026-12-14 | 10 | 35,386 | 35,386 |
| fresh-market | 2026-12-14 | 11 | 105,476 | 105,476 |
| good-pharm | 2026-12-14 | 17 | 55,483 | 55,483 |
| hatzi-hinam | 2026-12-02 | 8 | 55,421 | 55,429 |
| hatzi-hinam | 2026-12-03 | 8 | 55,586 | 695 |
| hatzi-hinam | 2026-12-04 | 8 | 55,610 | 504 |
| hatzi-hinam | 2026-12-05 | 8 | 55,623 | 406 |
| hatzi-hinam | 2026-12-06 | 8 | 55,604 | 270 |
| hatzi-hinam | 2026-12-07 | 8 | 55,636 | 548 |
| hatzi-hinam | 2026-12-08 | 8 | 55,583 | 1,139 |
| hatzi-hinam | 2026-12-09 | 8 | 55,628 | 509 |
| hatzi-hinam | 2026-12-10 | 8 | 55,593 | 556 |
| hatzi-hinam | 2026-12-11 | 8 | 55,554 | 619 |
| hatzi-hinam | 2026-12-14 | 8 | 55,545 | 1,060 |
| keshet-teamim | 2026-12-14 | 4 | 57,769 | 57,769 |
| neto-hischon | 2026-12-02 | 7 | 15,207 | 15,207 |
| neto-hischon | 2026-12-03 | 7 | 15,149 | 331 |
| neto-hischon | 2026-12-04 | 7 | 15,259 | 390 |
| neto-hischon | 2026-12-05 | 7 | 15,454 | 249 |
| neto-hischon | 2026-12-06 | 7 | 15,261 | 32 |
| neto-hischon | 2026-12-07 | 7 | 15,296 | 282 |
| neto-hischon | 2026-12-08 | 7 | 15,246 | 322 |
| neto-hischon | 2026-12-09 | 7 | 15,262 | 367 |
| neto-hischon | 2026-12-10 | 7 | 15,186 | 285 |
| neto-hischon | 2026-12-11 | 7 | 15,264 | 418 |
| neto-hischon | 2026-12-14 | 7 | 20,623 | 5,801 |
| osher-ad | 2026-12-02 | 3 | 13,873 | 13,873 |
| osher-ad | 2026-12-03 | 3 | 13,829 | 175 |
| osher-ad | 2026-12-05 | 3 | 13,798 | 111 |
| osher-ad | 2026-12-06 | 3 | 13,809 | 549 |
| osher-ad | 2026-12-07 | 3 | 13,791 | 208 |
| osher-ad | 2026-12-08 | 3 | 13,809 | 145 |
| osher-ad | 2026-12-09 | 3 | 13,766 | 152 |
| osher-ad | 2026-12-10 | 3 | 13,766 | 148 |
| osher-ad | 2026-12-11 | 3 | 13,706 | 77 |
| osher-ad | 2026-12-14 | 3 | 17,795 | 4,591 |
| rami-levy | 2026-12-02 | 14 | 83,016 | 83,142 |
| rami-levy | 2026-12-14 | 14 | 100,752 | 22,356 |
| shufersal | 2026-12-02 | 82 | 283,668 | 283,668 |
| shufersal | 2026-12-03 | 82 | 282,604 | 889 |
| shufersal | 2026-12-04 | 82 | 279,663 | 1,194 |
| shufersal | 2026-12-05 | 82 | 279,592 | 728 |
| shufersal | 2026-12-06 | 82 | 279,598 | 65 |
| shufersal | 2026-12-07 | 82 | 279,197 | 1,052 |
| shufersal | 2026-12-08 | 82 | 279,296 | 5,840 |
| shufersal | 2026-12-09 | 82 | 279,316 | 1,216 |
| shufersal | 2026-12-10 | 82 | 279,051 | 1,172 |
| shufersal | 2026-12-11 | 82 | 278,991 | 1,068 |
| shufersal | 2026-12-14 | 82 | 414,744 | 138,219 |
| super-bareket | 2026-12-14 | 5 | 29,543 | 29,543 |
| super-pharm | 2026-12-13 | 9 | 74,282 | 74,282 |
| super-pharm | 2026-12-14 | 1 | 8,676 | 8,676 |
| super-yuda | 2026-12-14 | 17 | 104,972 | 104,972 |
| tiv-taam | 2026-12-02 | 24 | 146,022 | 146,022 |
| tiv-taam | 2026-12-03 | 24 | 146,058 | 535 |
| tiv-taam | 2026-12-04 | 24 | 146,221 | 826 |
| tiv-taam | 2026-12-05 | 24 | 146,344 | 789 |
| tiv-taam | 2026-12-06 | 24 | 146,475 | 675 |
| tiv-taam | 2026-12-07 | 24 | 146,444 | 582 |
| tiv-taam | 2026-12-08 | 24 | 146,435 | 604 |
| tiv-taam | 2026-12-09 | 24 | 146,465 | 413 |
| tiv-taam | 2026-12-10 | 24 | 146,455 | 474 |
| tiv-taam | 2026-12-11 | 24 | 146,535 | 934 |
| tiv-taam | 2026-12-14 | 24 | 203,739 | 59,171 |
| victory | 2026-12-02 | 15 | 72,433 | 72,433 |
| victory | 2026-12-03 | 15 | 72,391 | 231 |
| victory | 2026-12-04 | 15 | 72,372 | 283 |
| victory | 2026-12-05 | 15 | 72,302 | 195 |
| victory | 2026-12-06 | 15 | 72,258 | 59 |
| victory | 2026-12-07 | 3 | 19,830 | 442 |
| victory | 2026-12-11 | 15 | 71,884 | 1,600 |
| victory | 2026-12-14 | 15 | 71,895 | 599 |
| yeinot-bitan | 2026-12-02 | 19 | 112,632 | 112,632 |
| yeinot-bitan | 2026-12-03 | 19 | 112,536 | 624 |
| yeinot-bitan | 2026-12-04 | 19 | 112,600 | 644 |
| yeinot-bitan | 2026-12-05 | 19 | 112,877 | 383 |
| yeinot-bitan | 2026-12-06 | 19 | 112,521 | 68 |
| yeinot-bitan | 2026-12-07 | 19 | 112,423 | 409 |
| yeinot-bitan | 2026-12-08 | 19 | 112,317 | 519 |
| yeinot-bitan | 2026-12-09 | 19 | 112,204 | 384 |
| yeinot-bitan | 2026-12-10 | 19 | 111,920 | 415 |
| yeinot-bitan | 2026-12-11 | 18 | 108,591 | 505 |
| yeinot-bitan | 2026-12-14 | 19 | 112,088 | 778 |
| yochananof | 2026-12-02 | 7 | 46,794 | 46,794 |
| yochananof | 2026-12-03 | 7 | 46,783 | 131 |
| yochananof | 2026-12-04 | 7 | 46,771 | 185 |
| yochananof | 2026-12-05 | 7 | 46,742 | 70 |
| yochananof | 2026-12-06 | 7 | 46,742 | 0 |
| yochananof | 2026-12-07 | 7 | 46,730 | 355 |
| yochananof | 2026-12-08 | 7 | 46,728 | 245 |
| yochananof | 2026-12-09 | 7 | 46,656 | 204 |
| yochananof | 2026-12-10 | 7 | 46,610 | 124 |
| yochananof | 2026-12-11 | 7 | 46,551 | 155 |
| yochananof | 2026-12-14 | 7 | 68,986 | 22,742 |
