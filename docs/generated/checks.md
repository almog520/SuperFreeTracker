# Data checks

Generated 2026-12-21T05:46+00:00 for 2026-12-21 (Israel) by `backend/scripts/check_data.py`. Limits are in `backend/src/sft/checks.py`.

**9 errors, 28 warnings.**

| Chain | Newest prices | Errors | Warnings |
| --- | --- | --- | --- |
| Shufersal | 2026-12-21 | 0 | 1 |
| Rami Levy | 2026-12-20 | 0 | 1 |
| Victory | 2026-12-20 | 0 | 1 |
| Yochananof | 2026-12-18 | 2 | 2 |
| Osher Ad | 2026-12-19 | 0 | 0 |
| Yeinot Bitan / Carrefour | 2026-12-20 | 0 | 3 |
| Hatzi Hinam | 2026-12-20 | 0 | 0 |
| Tiv Taam | 2026-12-18 | 2 | 1 |
| Super Sapir (incl. Neto Hischon) | 2026-12-21 | 0 | 1 |
| Fresh Market / Super Dosh | 2026-12-18 | 2 | 2 |
| Super Yuda | 2026-12-18 | 2 | 1 |
| City Market | 2026-12-21 | 0 | 4 |
| Super Bareket | 2026-12-21 | 0 | 3 |
| Keshet Teamim | 2026-12-21 | 1 | 5 |
| Good Pharm | 2026-12-21 | 0 | 2 |
| Super-Pharm | 2026-12-20 | 0 | 1 |

## Errors

- **Yochananof**: only 0 of 7 in-area branches that publish prices have prices from the last 2 days
- **Yochananof**: no branch has promotions from the last 2 days
- **Tiv Taam**: only 0 of 24 in-area branches that publish prices have prices from the last 2 days
- **Tiv Taam**: no branch has promotions from the last 2 days
- **Fresh Market / Super Dosh**: only 0 of 11 in-area branches that publish prices have prices from the last 2 days
- **Fresh Market / Super Dosh**: no branch has promotions from the last 2 days
- **Super Yuda**: only 0 of 17 in-area branches that publish prices have prices from the last 2 days
- **Super Yuda**: no branch has promotions from the last 2 days
- **Keshet Teamim**: only 2 of 5 in-area branches that publish prices have prices from the last 2 days

## Warnings

- **Shufersal**: 5 active branches have no location, so they may be in the area unseen
- **Rami Levy**: 2 active branches have no location, so they may be in the area unseen
- **Victory**: 6 active branches have no location, so they may be in the area unseen
- **Yochananof**: 7 branches without prices from the last 2 days: 15 (2026-12-18), 19 (2026-12-18), 25 (2026-12-18), 29 (2026-12-18), 32 (2026-12-18), 35 (2026-12-18), 73 (2026-12-18)
- **Yochananof**: 13 active branches have no location, so they may be in the area unseen
- **Yeinot Bitan / Carrefour**: 9 in-area branches have never published a price file
- **Yeinot Bitan / Carrefour**: 9 branches without prices from the last 4 days: 402 (never), 405 (never), 408 (never), 409 (never), 410 (never), 426 (never), 430 (never), 444 (never), 469 (never)
- **Yeinot Bitan / Carrefour**: 8 active branches have no location, so they may be in the area unseen
- **Tiv Taam**: 24 branches without prices from the last 2 days: 14 (2026-12-18), 156 (2026-12-18), 20 (2026-12-18), 514 (2026-12-18), 519 (2026-12-18), 57 (2026-12-18), 58 (2026-12-18), 59 (2026-12-18), 6 (2026-12-18), 61 (2026-12-18), 63 (2026-12-18), 68 (2026-12-18)
- **Super Sapir (incl. Neto Hischon)**: 14 active branches have no location, so they may be in the area unseen
- **Fresh Market / Super Dosh**: 20 in-area branches have never published a price file
- **Fresh Market / Super Dosh**: 31 branches without prices from the last 2 days: 10 (2026-12-18), 23 (2026-12-18), 300 (never), 301 (never), 302 (never), 304 (never), 306 (never), 309 (never), 311 (never), 312 (never), 313 (never), 314 (never)
- **Super Yuda**: 17 branches without prices from the last 2 days: 201 (2026-12-18), 202 (2026-12-18), 203 (2026-12-18), 204 (2026-12-18), 205 (2026-12-18), 206 (2026-12-18), 207 (2026-12-18), 208 (2026-12-18), 210 (2026-12-18), 212 (2026-12-18), 213 (2026-12-18), 214 (2026-12-18)
- **City Market**: 2 in-area branches have never published a price file
- **City Market**: 2 branches without prices from the last 2 days: 18 (never), 6 (never)
- **City Market**: 2 of 12 branches have no promotions from the last 2 days
- **City Market**: 5 active branches have no location, so they may be in the area unseen
- **Super Bareket**: 1 in-area branches have never published a price file
- **Super Bareket**: 1 branches without prices from the last 2 days: 8 (never)
- **Super Bareket**: 1 active branches have no location, so they may be in the area unseen
- **Keshet Teamim**: 1 in-area branches have never published a price file
- **Keshet Teamim**: 4 branches without prices from the last 2 days: 13 (2026-12-18), 24 (2026-12-18), 5 (2026-12-18), 91 (never)
- **Keshet Teamim**: 1,871 of 73,105 current prices are below ₪0.10 or above ₪3,000
- **Keshet Teamim**: 4 of 6 branches have no promotions from the last 2 days
- **Keshet Teamim**: 7 active branches have no location, so they may be in the area unseen
- **Good Pharm**: 68 of 55,224 current prices are below ₪0.10 or above ₪3,000
- **Good Pharm**: 17 active branches have no location, so they may be in the area unseen
- **Super-Pharm**: 2 active branches have no location, so they may be in the area unseen
