# Storage report

Generated 2026-12-13T22:39+00:00 by `backend/scripts/storage_report.py`. Database size: **174 MB**.

| Table | Total | Data | Indexes | Rows (est.) |
| --- | --- | --- | --- | --- |
| price_history | 117 MB | 53 MB | 64 MB | 1,066,697 |
| product | 18 MB | 12 MB | 6256 kB | 76,254 |
| promotion_store | 15 MB | 9024 kB | 6448 kB | 208,605 |
| promotion_item | 11 MB | 5936 kB | 5240 kB | 116,376 |
| promotion | 5792 kB | 4112 kB | 1672 kB | 27,504 |
| store | 312 kB | 192 kB | 112 kB | 1,004 |
| club | 48 kB | 8192 bytes | 32 kB | 11 |
| price_load | 48 kB | 24 kB | 16 kB | 199 |
| promo_load | 48 kB | 24 kB | 16 kB | 188 |
| schema_migration | 32 kB | 8192 bytes | 16 kB | 6 |
| app_setting | 32 kB | 8192 bytes | 16 kB | 4 |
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
| neto-hischon | 7 | 20,619 | 7 | 14,973 (73%) | 11,218 | 16,389 |
| osher-ad | 3 | 17,800 | 3 | 16,758 (94%) | 6,964 | 8,006 |

## Loads per chain and day

| Chain | Price date | Branches | Items | Changed |
| --- | --- | --- | --- | --- |
| hatzi-hinam | 2026-12-11 | 8 | 55,554 | 55,554 |
| neto-hischon | 2026-12-13 | 7 | 20,614 | 20,614 |
| neto-hischon | 2026-12-14 | 7 | 20,619 | 285 |
| osher-ad | 2026-12-13 | 3 | 17,800 | 17,800 |
| rami-levy | 2026-12-13 | 14 | 100,720 | 100,720 |
| rami-levy | 2026-12-14 | 13 | 87,515 | 103 |
| shufersal | 2026-12-13 | 82 | 414,789 | 414,789 |
| tiv-taam | 2026-12-13 | 24 | 204,149 | 204,149 |
| victory | 2026-12-11 | 15 | 71,884 | 71,884 |
| yeinot-bitan | 2026-12-10 | 1 | 3,216 | 3,216 |
| yeinot-bitan | 2026-12-11 | 18 | 108,591 | 108,591 |
| yochananof | 2026-12-13 | 7 | 68,992 | 68,992 |
