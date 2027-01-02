# Data model

Tables in Neon Postgres, created by the migrations in `backend/sql/` (applied in name order by
`sft.migrate`, each once).

| Table | One row per | Key columns |
| --- | --- | --- |
| `chain` | chain | `chain_key`, `source` (`direct` or `kaggle`) |
| `store` | branch | `chain_key` + `branch_code`, `sub_chain_name` (brand), `lat`/`lon`, `geo_precision`, `distance_km`, `in_area`, `is_online`, `is_active`, `no_sales_since` (set when the branch stopped selling: hidden in the app) |
| `app_setting` | setting | `area_center_lat`, `area_center_lon`, `area_radius_km` |
| `product` | product | `item_key`: GTIN-14 for barcoded items, `<chain>:<code>` for internal codes |
| `price_history` | price period of a product at a branch | `store_pk`, `product_id`, `price_agorot`, `valid_from`, `valid_to` |
| `price_load` | branch and day loaded | `store_pk`, `price_date`, `source_file`, `item_count` |
| `price_hold` | branch whose newest list was held back | `store_pk`, `price_date`, `item_count` |
| `current_price` (view) | current price | `valid_to is null`, prices in shekels |
| `club` | club or credit card of a chain | `chain_key` + `label` (as published), `club_type` (1 club, 2 credit card), `is_public` |
| `promotion` | promotion of a chain | `chain_key` + `promotion_id`, `club_any`, `other_condition`, `min_basket_agorot`, `is_priced` |
| `promotion_item` | product in a promotion | `promo_pk`, `product_id`, `min_qty`, `unit_price_agorot` or `discount_pct` |
| `promotion_store` | branch running a promotion | `store_pk`, `promo_pk` |
| `promo_load` | branch and day of promotions loaded | `store_pk`, `promo_date`, `promo_count` |
| `promo_offer` (view) | deal price today per branch and product | `deal_agorot`, `regular_agorot` |
| `effective_prices(store, clubs, basket)` (function) | product at a branch | cheapest applicable price for a shopper |

## Price history (SCD type 2)

A row says "this branch sold this product at this price from `valid_from` until the day before
`valid_to`". `valid_to` is empty for the current price. A new row is written only when the
price changes.

Example: milk costs ₪7.90 from Dec 1, drops to ₪6.90 on Dec 30.

| product | price_agorot | valid_from | valid_to |
| --- | --- | --- | --- |
| milk | 790 | 2026-12-01 | 2026-12-30 |
| milk | 690 | 2026-12-30 | *(empty)* |

The price on any day D: the row with `valid_from <= D` and (`valid_to` empty or `valid_to > D`).

The daily merge (`sft/merge.py`) compares each branch's full price list for day D with its
current rows:

| Case | What is written |
| --- | --- |
| Same price | nothing |
| Price changed | close the old row (`valid_to = D`), insert a new row from D |
| New product | insert a row from D |
| Product missing from the list | close its row (`valid_to = D`) |
| Day D loaded again | rows that started on D are corrected in place |
| D older than the branch's last loaded day | refused, nothing written |
| List under half the branch's current one | held back (`price_hold`) while the current prices are at most 3 days older than it, then accepted. Not held if the branch stopped selling (`no_sales_since`) |

Each case has a test in `backend/tests/test_merge_db.py` (the last one in
`test_load_prices_db.py`).

## Promotions and effective price

A promotion is stored once per chain and linked to every branch whose newest PromoFull lists it
(`promotion_store`). Each day a branch's links follow its newest file: links are added or
removed only when they change, and a promotion or item row is rewritten only when its terms
change (so a chain-wide deal is not rewritten once per branch). A file older than the branch's
last loaded day is refused. A promotion no branch runs any more is deleted a week after it ends.

Each deal is turned into a price for **one unit** (or kg):

| Published deal | Stored |
| --- | --- |
| "ב23.90" (reward type 3) | `unit_price_agorot = 2390`, `min_qty = 1` |
| "2 ב24" (reward types 1, 10) | `unit_price_agorot = 1200`, `min_qty = 2` |
| 25% off (reward type 2) | `discount_pct = 25` |
| coupon, gift, no price | promotion kept as text, `is_priced = false` |

`effective_prices(store, clubs, basket)` gives every product's price at a branch for a shopper:
the cheapest deal that is running today, is cheaper than the regular price, needs no other
condition (vouchers, payment means), is open to everyone or to one of the shopper's `clubs`, and
whose minimum basket is reached. Example: milk ₪7.90; a credit-card deal at ₪5.00 → ₪7.90 for
everyone, ₪5.00 for a cardholder. Tests: `backend/tests/test_promo_db_db.py`.

## Size

Neon's free plan allows 1 GB per project, so size is watched: the daily checks warn at 800 MB
and fail at 950 MB, and the **Storage report** workflow shows where the space goes
([generated/storage.md](generated/storage.md)).

Money is stored as whole agorot (integers) and keys are integers. A price row is about 50 bytes
of data plus about 60 bytes of indexes (the primary key and the one-current-row index). Daily
growth is only the changed prices.

Savings made in milestone 7 (267 MB to 174 MB, Dec 13 2026):

- Promotions were rewritten once per branch, leaving dead rows; now only changes are written
  and the tables are vacuumed after each load (89 MB to 32 MB).
- The `(product_id, valid_from)` index was dropped; the primary key serves product lookups at
  the area's branches.
