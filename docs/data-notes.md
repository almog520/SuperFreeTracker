# Data notes

What the chains' price files look like, from one day of real files (2026-12-13) downloaded by the
`Step 3: Explore one day` workflow. Raw output: [generated/explore-day.md](generated/explore-day.md).

## Sources per chain

| Our chain | Source | Why |
| --- | --- | --- |
| Shufersal, Rami Levy, Yochananof, Osher Ad, Tiv Taam, Neto Hischon | Direct, via `israeli-prices` (MIT) | Portals answer from GitHub's US runners |
| Victory, Carrefour / Yeinot Bitan, Hatzi Hinam | Kaggle daily dataset | Portals block non-Israeli IPs (timeout or HTTP 403) |
| Universe | none yet | Not on the gov.il roster of 32 publishing chains |

Neto Hischon publishes under **Super Sapir** (chain 7290058156016), as the user pointed out.
Super Sapir has 131 branches, including Holon (city code 6600). Step 4 lists its sub-chains to
separate Neto Hischon branches from Super Sapir ones, if the file distinguishes them.

Licences: `israeli-prices` is MIT. The Kaggle dataset is CC BY-NC-SA (non-commercial), see
[backfill.md](backfill.md). `il-supermarket-scraper` (non-commercial) is not used in our code.

## One sample branch per chain

| Chain | Branches | Near Holon* | Items | Barcoded | Weighed | Promotions | Club-only | Median price |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Shufersal | 416 | 77 | 5,313 | 5,256 | 348 | 1,200 | 1 | ₪16.90 |
| Rami Levy | 99 | 14 | 13,561 | 13,246 | 659 | 2,540 | 19 | ₪14.90 |
| Yochananof | 51 | 10 | 10,678 | 10,143 | 664 | 1,367 | 13 | ₪14.90 |
| Osher Ad | 24 | 6 | 5,987 | 5,841 | 557 | 728 | 0 | ₪15.90 |
| Tiv Taam | 54 | 10 | 16,003 | 14,982 | 892 | 2,260 | 1,388 | ₪18.90 |
| Neto Hischon (Super Sapir) | 131 | 21 | 5,437 | 5,091 | 214 | 615 | 0 | ₪12.90 |

*Rough count by city text; replaced by geocoded distance in milestone 4. Hatzi Hinam (Kaggle):
13 branches, about 28,000 items per full snapshot.

## Findings that shape the pipeline

1. **City is a code, not a name.** Every chain fills `city` with the government (CBS) locality
   code: Holon 6600, Bat Yam 6200, Tel Aviv 5000, Givatayim 6300, Bnei Brak 6100. Step 4 maps codes
   to names and coordinates, then geocodes street addresses for exact distances.
2. **Barcodes are reliable.** 93% to 100% of rows are barcoded (`item_type` 1). Internal codes
   are mostly weighed goods (meat, produce, deli), which stay within one chain in version 1.
3. **Prices are clean.** No zero or missing prices in the samples, but outliers exist
   (₪0.01 and ₪999 to ₪4,990 rows). Data checks will flag them; the app ignores them in comparisons.
4. **Units vary in spelling:** `100 גרם`, `1קילוגרם`, `קילוגרם`, `100 מ"ל`, `100 מיליליטר`,
   `יחידה` / `יחידות`. A small normaliser maps them to g, ml, unit for unit prices (phase 2).
   Super Sapir leaves the unit empty on ~20% of rows.
5. **Promotion types** (`reward_type`): 10 and 3 dominate (fixed price, e.g. "2 ב 20", and
   discount), then 1 (price per unit). Most promotions need more than one unit (`min_qty` > 1),
   e.g. "4ב10". Version 1 prices "N for ₪X" deals per unit and shows the rest as text.
6. **Club deals are labelled very differently per chain:**
   - Tiv Taam: `1 - המועדון החדש` on 1,388 of 2,260 promotions (club matters a lot here).
   - Rami Levy: compound rules such as `(1=מועדון שיווק השקמה|1=מועדון חברתי)`.
   - Yochananof: `1 - מועדון עובדים` (employees, not a public club; we exclude it).
   - Shufersal: `2 - מועדון אשראי של הקמעונאי` (credit card club), 1 promotion.
   - `0` / `0 - כלל הלקוחות` means everyone.
   The club table maps these labels per chain, by hand.
7. **Coupons and test rows.** Shufersal publishes coupon promotions (`is_coupon`), including a
   row called "טסט". Coupons are excluded from prices in version 1.
8. **File cadence.** Each chain lists hundreds of files a day: a PriceFull and PromoFull per
   branch, plus many incremental Price and Promo files. The daily job uses only the newest Full
   file per branch, which is enough for daily history.
9. **Weighed items** are 4% to 9% of rows (`is_weighted`).
