# API (milestone 9)

A small FastAPI service the app calls. Code: `backend/src/sft/api/`. Tests:
`backend/tests/test_api_db.py` (one or more per endpoint, on fixed sample data).

Money is in **agorot** (whole numbers): `790` means ₪7.90. Places are latitude and longitude;
when the app sends none, Holon's centre is used. `radius_km` is 5 by default, 25 at most.
`clubs` lists the club ids the shopper has (from `/chains`); their member deals then count.
Each chain and branch has a `sector`: `supermarket` or `pharmacy` (Super-Pharm). To leave
drugstores out, pass `sector=supermarket` to `/stores/near` and `/deals`, or
`"sectors": ["supermarket"]` in the `/compare` and `/clubs/savings` body. Empty means all.
Product prices (`/products/...`) always include every sector.

Interactive docs: once running, open `/docs` on the API's address.

## Endpoints

| Method and path | What it returns |
| --- | --- |
| `GET /health` | `{"status": "ok"}` when the database answers |
| `GET /chains` | Chains, each with its clubs and credit cards (`club_id`, names, `is_public`, how to join) |
| `GET /stores/near?lat&lon&radius_km` | Branches with prices, nearest first, with `distance_km` and `prices_date` |
| `GET /products/search?q&limit` | Products by barcode (digits) or by words in the name; sold at more branches first |
| `GET /products/barcode/{code}?lat&lon&radius_km&clubs` | A scanned product and its price at each nearby branch, cheapest first |
| `GET /products/{id}?lat&lon&radius_km&clubs` | The same, by product id |
| `GET /products/{id}/history?store_id&days` | Price periods at one branch (for a step chart) and the last 30 days' min, median, max |
| `POST /compare` | The list's total at each nearby branch: complete baskets first, then cheapest |
| `POST /clubs/savings` | For each public club you don't have: how much cheaper your list gets by joining |
| `GET /deals?lat&lon&radius_km&clubs&limit` | Deals of the day: biggest savings near you, one per product |

## Examples

Branches within 2 km of Holon's centre:

```
GET /stores/near?lat=32.0108&lon=34.78&radius_km=2
[{"store_id": 41, "chain": "shufersal", "name": "שופרסל דיל חולון", "distance_km": 0.42,
  "prices_date": "2026-12-13", ...}, ...]
```

Price history of milk at that branch:

```
GET /products/1234/history?store_id=41&days=90
{"periods": [{"price": 790, "valid_from": "2026-12-01", "valid_to": "2026-12-12"},
             {"price": 690, "valid_from": "2026-12-12", "valid_to": null}],
 "last_30_days": {"min": 690, "max": 790, "median": 790, "days_known": 13}}
```

`valid_to: null` means "still the price today". The chart draws each period as a flat line.

Compare a list (milk, 3 breads, eggs) for a shopper with the Shufersal credit card:

```
POST /compare
{"items": [{"product_id": 1234}, {"product_id": 1240, "qty": 3}, {"product_id": 1301}],
 "lat": 32.0108, "lon": 34.78, "radius_km": 5, "clubs": [7]}
→ {"items": 3, "stores": [{"store_id": 41, "total": 4780, "regular_total": 4980,
   "saving": 200, "items_missing": [], "lines": [...]}, ...]}
```

## How deals are counted

A deal lowers an item's price only when all of these hold:

- it is running today and needs no other condition (vouchers, a payment method);
- it is open to everyone, or to one of your `clubs`;
- you buy at least its minimum quantity: "2 for ₪18" covers whole pairs, so 3 breads are
  2 × ₪9.00 + 1 × ₪10.00; a limit ("up to 3") caps the units it covers;
- your list's regular total at that branch reaches its minimum basket ("above ₪75").

Deals of the day also include **price drops**: a regular price that fell in the last two days.

## Is it a real deal? (milestone 13)

Prices at a branch (`/products/...`, `/products/{id}/history`) and deals carry a `verdict`,
comparing today's price there with that branch's regular price over the last 30 days
(`backend/src/sft/verdict.py`):

| Verdict | When | Example (30 days: ₪6.90 to ₪9.90, usually ₪7.90) |
| --- | --- | --- |
| `great` | below the lowest price of the 30 days | deal at ₪5.90 |
| `real` | below the usual (median) price | deal at ₪7.00, or the price dropped to ₪7.00 |
| `fake` | a deal not below the usual price | "sale" at ₪7.90, or a price raised to ₪9.90 and then "cut" to ₪8.50 |
| `normal` | no deal, the usual price | ₪7.90 |
| `unknown` | under 7 days of history | a product first seen this week |

Deals of the day leave out `fake` deals.

## Run it locally

```bash
cd backend
pip install -e ".[api]"
export DATABASE_URL=...   # from your own .env, never committed
uvicorn sft.api.app:app --reload
```

## Hosting (Render, free plan)

`render.yaml` at the repository root describes the service. In Render: **New + → Blueprint**, pick
this repository, and paste the Neon connection string when it asks for `DATABASE_URL`. Render then
builds `backend/Dockerfile` and redeploys on every push that changes the backend.

The free plan sleeps after about 15 minutes without requests; the next request waits 30–50 seconds
while it wakes. The app waits up to 40 seconds.
