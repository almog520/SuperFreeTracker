# Storage report

Generated 2026-12-13T22:23+00:00 by `backend/scripts/storage_report.py`. Database size: **269 MB**.

| Table | Total | Data | Indexes | Rows (est.) |
| --- | --- | --- | --- | --- |
| price_history | 146 MB | 53 MB | 92 MB | 1,044,819 |
| promotion_item | 38 MB | 25 MB | 13 MB | 116,317 |
| promotion_store | 27 MB | 14 MB | 13 MB | 208,627 |
| promotion | 26 MB | 21 MB | 4416 kB | 27,487 |
| product | 23 MB | 14 MB | 9304 kB | 76,220 |
| store | 616 kB | 376 kB | 200 kB | 1,004 |
| club | 104 kB | 32 kB | 32 kB | 11 |
| price_load | 72 kB | 24 kB | 16 kB | 192 |
| schema_migration | 32 kB | 8192 bytes | 16 kB | -1 |
| app_setting | 32 kB | 8192 bytes | 16 kB | -1 |
| chain | 32 kB | 8192 bytes | 16 kB | 9 |

## Shared price lists

Zones: distinct current price lists among a chain's branches. Rows at modal price: rows equal to the chain's most common price for that product. Distinct (product, price): rows a store keyed by chain instead of branch would need.

| Chain | Branches | Current rows | Zones | Rows at modal price | Products | Distinct (product, price) |
| --- | --- | --- | --- | --- | --- | --- |
| shufersal | 82 | 414,789 | 82 | 269,256 (65%) | 23,540 | 44,607 |
| tiv-taam | 24 | 204,149 | 24 | 159,149 (78%) | 28,699 | 41,246 |
| yeinot-bitan | 19 | 111,807 | 19 | 91,563 (82%) | 14,758 | 24,786 |
| rami-levy | 14 | 100,598 | 14 | 73,153 (73%) | 18,549 | 28,536 |
| victory | 15 | 71,884 | 15 | 53,375 (74%) | 11,144 | 16,128 |
| yochananof | 7 | 68,992 | 7 | 52,924 (77%) | 14,273 | 22,485 |
| hatzi-hinam | 8 | 55,554 | 8 | 55,449 (100%) | 17,036 | 17,126 |
| neto-hischon | 7 | 20,614 | 7 | 14,971 (73%) | 11,202 | 16,369 |
| osher-ad | 3 | 17,800 | 3 | 16,758 (94%) | 6,964 | 8,006 |

## Loads per chain and day

| Chain | Price date | Branches | Items | Changed |
| --- | --- | --- | --- | --- |
| hatzi-hinam | 2026-12-11 | 8 | 55,554 | 55,554 |
| neto-hischon | 2026-12-13 | 7 | 20,614 | 20,614 |
| osher-ad | 2026-12-13 | 3 | 17,800 | 17,800 |
| rami-levy | 2026-12-13 | 14 | 100,720 | 100,720 |
| rami-levy | 2026-12-14 | 13 | 87,515 | 103 |
| shufersal | 2026-12-13 | 82 | 414,789 | 414,789 |
| tiv-taam | 2026-12-13 | 24 | 204,149 | 204,149 |
| victory | 2026-12-11 | 15 | 71,884 | 71,884 |
| yeinot-bitan | 2026-12-10 | 1 | 3,216 | 3,216 |
| yeinot-bitan | 2026-12-11 | 18 | 108,591 | 108,591 |
| yochananof | 2026-12-13 | 7 | 68,992 | 68,992 |
