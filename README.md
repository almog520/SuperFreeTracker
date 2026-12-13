# SuperFreeTracker

An Android app that compares supermarket prices at the branches near you, using the price
files Israeli chains must publish every day under the price transparency law.

**Status:** milestones 1 to 6 done (setup, backfill check, exploration, stores and area, prices with history, promotions and clubs). Next: milestone 7, daily schedule and data checks.

## What it will do (version 1)

- **Grocery list compare:** your list's total at each nearby branch, cheapest first.
- **Scan to check a deal:** scan a barcode, see the price history and a verdict
  (real deal, normal price or fake discount, compared with the last 30 days).
- **Deals of the day:** the biggest real price drops near you.
- **Club prices:** every chain's club, and what joining each one would save you.
- Hebrew and English, right-to-left layout, Google sign-in so lists and settings are saved.

Area: branches within 10 km of Holon. Chains: Shufersal, Rami Levy, Victory, Yochananof,
Osher Ad, Yeinot Bitan (now Carrefour), Hatzi Hinam, Tiv Taam, Neto Hischon (under Super Sapir), Universe (under Shufersal).

## How it fits together

```
chain portals ─┐                         ┌─> FastAPI service ─> Flutter app (Android)
Kaggle daily ──┴─> GitHub Actions job ─> Neon Postgres
  dataset          (daily, Python)        (price history, SCD type 2)
```

## Repository layout

| Path | What it holds |
| --- | --- |
| `backend/` | Python: ingestion, data model, API (from milestone 9) |
| `backend/scripts/` | One-off and scheduled jobs (`check_db.py`, `check_kaggle.py`, `explore_day.py`) |
| `app/` | Flutter Android app (from milestone 11) |
| `docs/` | Setup guide, data notes, data model, backfill findings, backlog; `docs/generated/` holds reports written by CI |
| `.github/workflows/` | CI, data jobs and (later) the APK build and Patrol tests |

## Setup

Everything runs in GitHub Actions, so you do not need a PC. See [docs/setup.md](docs/setup.md)
for the secrets to add. Never commit a password or connection string; `.env` is git-ignored.

Local development (optional):

```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
pytest
```

## Data sources and credit

- [israeli-prices](https://github.com/rxradar/israeli-prices) (MIT) fetches and parses chain files.
- [Kaggle: israeli-supermarkets-2024](https://www.kaggle.com/datasets/erlichsefi/israeli-supermarkets-2024)
  by Sefi Erlich / [OpenIsraeliSupermarkets](https://github.com/OpenIsraeliSupermarkets), a nightly
  dump of the same files, scraped from inside Israel.
- The price data itself is published by the chains under Israel's price transparency regulation.
