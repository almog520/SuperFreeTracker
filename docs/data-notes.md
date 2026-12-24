# Data notes

What the chains' price files look like, from one day of real files (2026-12-13) downloaded by the
`Step 3: Explore one day` workflow. Raw output: [generated/explore-day.md](generated/explore-day.md).

## Sources per chain

| Our chain | Source | Why |
| --- | --- | --- |
| Shufersal, Rami Levy, Yochananof, Osher Ad, Tiv Taam, Neto Hischon | Direct, via `israeli-prices` (MIT) | Portals answer from GitHub's US runners |
| Victory, Carrefour / Yeinot Bitan, Hatzi Hinam | Kaggle daily dataset | Portals block non-Israeli IPs (timeout or HTTP 403) |
| Universe | Included in Shufersal | Universe (יוניברס) is Shufersal sub-chain 8, with 31 branches |
| Super-Pharm (drugstore) | Kaggle daily dataset | Portal answers outside Israel with HTTP 247, "geo_blocked" in the scraper project's reachability report of 2026-12-07 |

## Super-Pharm (drugstore, added 2026-12-14)

Super-Pharm publishes under the same transparency law (chain 7290172900007, portal
prices.super-pharm.co.il). Most of its items are cosmetics, health and baby products, so its
chain row has `sector = 'pharmacy'` and the app has a switch, **Include drugstores**, that
leaves it out of comparisons, deals and nearby branches. A scanned product always shows every
shop's price, so a shampoo at Shufersal and at Super-Pharm can be compared.

**Size limits (first guesses, check after the first runs):**

- In Kaggle its files are the biggest of any chain: PriceFull 1.2 GB, PromoFull 3.3 GB (CSV,
  2026-12-11). Both are read in chunks, keeping only the wanted branches.
- Only the **10 nearest** in-area branches are kept (`max_branches` in `sft/chains.py`). Estimate:
  about 20,000 items a branch, so about 200,000 price rows, 20 to 25 MB with indexes, plus new
  cosmetics products. Raise the cap once the storage report shows the real cost.

**Brands are sub-chains.** Each stores file has a `sub_chain_name`, which is the brand on the
shop sign, so the app shows it per branch:

- Shufersal: שופרסל שלי, שופרסל דיל, שופרסל אקספרס, Be, יש, יש חסד, **יוניברס (Universe, 31
  branches)**, Cash&Carry.
- Super Sapir (chain 7290058156016): סופר ספיר, ספיר בשכונה, **נטו חיסכון (sub-chain 003, 14
  branches) and נטו בשכונה (010, 5)**, franchisees, and 46 Wolt listings (online, excluded).

## Stores and area (milestone 4)

Report: [generated/stores.md](generated/stores.md). As of 2026-12-13: 1,004 active branches,
**188 within 10 km of Holon**: 137 located by exact address, 22 by street, 29 by city centre only.

- City codes are named from the official locality list (data.gov.il, cached in
  `backend/seed/localities.json`). Yochananof publishes city code 0, so its town is read from the
  address ("אזור התעשייה" is not the town Azor).
- Addresses are geocoded with OpenStreetMap Nominatim after cleaning Hebrew formats
  (`רח'`, `שד'`, `גבירול157`, `פינת ...`). Answers are cached in `backend/seed/geocode_cache.json`,
  so a branch is looked up once. Some streets are missing from OpenStreetMap's Hebrew names
  (e.g. כישור in Holon); those branches keep the city centre and are marked approximate.
- Online and delivery stores (web addresses, "משלוחים", Wolt listings) are flagged `is_online`
  and never count as nearby.
- The area is a setting: `app_setting` holds the centre and `area_radius_km` (10). The Stores
  workflow can override the radius for one run. Branches that disappear are marked inactive.
- Kaggle CSVs fill file-level columns (file name, sub-chain) only on each file's first row; the
  loader carries them down. The price loader must do the same.

Licences: `israeli-prices` is MIT. The Kaggle dataset is CC BY-NC-SA (non-commercial), see
[backfill.md](backfill.md). `il-supermarket-scraper` (non-commercial) is not used in our code.

## Promotions and clubs (milestone 6)

Loaded by `backend/scripts/load_promos.py` (workflow **Promotions**, after **Prices**); latest
report in [generated/promotions.md](generated/promotions.md). First full load, Dec 13 2026: all
188 in-area branches, 27,418 promotions (about 90% priced), 115,900 promotion items.

- **Clubs barely matter, except at Tiv Taam.** At one branch per chain, a shopper in every public
  club gets 0 to 13 more deals than anyone else, except Tiv Taam: 3,125 items on deal for
  everyone, 7,291 for club members. So the "join this club" screen is most useful for Tiv Taam.
- **Clubs found:** Shufersal credit card; Rami Levy club, social club and credit card; Victory
  credit card; Carrefour credit card and app club; Tiv Taam club. Not public, never applied:
  Yochananof employees' club, Shufersal "עמותת לשובע" (charity members), Carrefour "temporary
  credit customer". Display names are in `backend/seed/clubs.json`; how to join each club is not
  yet filled in (null = unknown, never guessed).
- **Deals average 21% to 29% off** the regular price of the items they cover.
- **Many promotion items have no price anywhere** (Hatzi Hinam 87%, Carrefour 58%, Rami Levy 12%,
  others under 20%). The samples are real barcodes, so promotions list products the in-area
  branches do not sell; they are skipped. Milestone 7 checks keep an eye on this rate.
- **Kaggle promo JSON** writes `NO_BODY` (text) where a part is missing; the reader skips it.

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
   **Audit of 2026-12-14** ([generated/promo-audit.md](generated/promo-audit.md), raw fields of
   one branch per chain) corrected four readings:
   - **Buy-and-get** ("1+1", "השני ב-50%", "השני ב-10 ₪", "3+1") has two groups: items to buy
     (reward type 0, price = regular) and the reward. It is now a percent off each unit of the
     whole set: "1+1" = 50% off each of 2, "the second at 50%" = 25% off each of 2. Before, the
     reward price was shown as the price of one unit (a 25% deal showed as 50%), and "1+1"
     deals were dropped as "not cheaper".
   - **A reward on other items** (a cup with 4 coffee sleeves, Keshet Teamim's "ציפר" items that
     need a voucher item, Fresh Market's "בקניה מעל") is not priced. Before, "buy 4 get a cup"
     showed the coffee at a quarter of its price.
   - **Weighed packs** ("300 גרם ב15", min qty 0.30): the price is for 0.3 kg, so 50 per kg.
     Before it read as 15 per kg (73% off instead of 9%). Min qty 0.01 still means "per kg".
   - **Percent off** (reward type 2) uses the rate, not the deal price, which some chains copy
     from one item to the whole range.
   Also: a club written as `1=` (no name, Keshet Teamim) is club-only, not for everyone.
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

## Source problems seen in December 2026

Found by a probe from a GitHub runner on 2026-12-21.

- **Cerberus portal outage, Dec 19 to 20.** `url.publishedprices.co.il` timed out or listed no
  files for every Cerberus chain (Tiv Taam, Yochananof, Osher Ad, Rami Levy, Keshet Teamim,
  Fresh Market, Super Yuda). Other projects saw the same timeouts. It recovered by itself.
- **Fresh Market** now names files `PriceFull7290876100000-001-<branch>-<date>-<time>.gz` and
  keeps only the current day in its folder: on Dec 21 no file was older than 00:10, and those
  were uploaded around 10:30 Israel time, with a second round from 15:00. So the morning run
  finds nothing and the afternoon/evening run loads the day. A branch with no file listed yet
  is therefore not a load failure (`failed_chains` in `sft/chains.py`); the data checks still
  error when a chain stays without prices past `MAX_LAG_DAYS`. Branches 10, 40 and 46 no longer
  appear in the listing at all.
- **Super Yuda** (`yuda_ho`, folder `/Yuda`): since Dec 21 the portal rejects the published
  password. The `israeli-prices` library and the `il-supermarket-scraper` project still list
  the same one, and the Kaggle dataset only has an aggregate file (`...-999-...`), no branches.
  The chain is marked `known_issue` so it is still tried every run but only warns. Remove the
  mark once it loads again, or update the password if the government's list changes it.
