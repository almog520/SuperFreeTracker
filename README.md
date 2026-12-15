# SuperFreeTracker

An Android app that compares supermarket prices at the branches near you, using the price
files Israeli chains must publish every day under the price transparency law.

**Status:** all milestones are built. The API runs on Render (https://superfreetracker-api.onrender.com) and the APK uses it. Google sign-in (Neon Auth) saves the list and settings to the account; it still needs a first real test on a phone.

**Install the app:** open https://github.com/almog520/SuperFreeTracker/releases/latest/download/superfreetracker.apk on the phone; after that the app offers updates itself (details in [app/README.md](app/README.md)).

## What it will do (version 1)

- **Grocery list compare:** your list's total at each nearby branch, cheapest first.
- **Scan to check a deal:** scan a barcode, see the price history and a verdict
  (real deal, normal price or fake discount, compared with the last 30 days).
- **Deals of the day:** the biggest real price drops near you.
- **Club prices:** every chain's club, and what joining each one would save you.
- Hebrew and English, right-to-left layout, Google sign-in so lists and settings are saved.

Area: branches within 10 km of Holon. Chains: Shufersal, Rami Levy, Victory, Yochananof,
Osher Ad, Yeinot Bitan (now Carrefour), Hatzi Hinam, Tiv Taam, Neto Hischon (under Super Sapir), Universe (under Shufersal),
and the drugstore chain Super-Pharm (its 10 nearest branches; the app can leave drugstores out).

## How it fits together

```
chain portals ─┐                         ┌─> FastAPI service ─> Flutter app (Android)
Kaggle daily ──┴─> GitHub Actions job ─> Neon Postgres
  dataset          (daily, Python)        (price history, SCD type 2)
```

## Data jobs (GitHub Actions)

| Workflow | When | What |
| --- | --- | --- |
| **Daily** | 06:17 and 15:17 Israel time (07:17 and 16:17 in summer) | Prices, then promotions, then data checks. A failed check fails the run and GitHub emails you. Report: [docs/generated/checks.md](docs/generated/checks.md) |
| **Stores and area** | Sundays | Branch list, addresses, distance from Holon |
| **Prices**, **Promotions** | by hand, or from Daily | One step of the daily pipeline |
| **Backfill prices** | by hand | Rebuilds history from the Kaggle versions still served |
| **Storage report** | by hand | Database size per table; optional VACUUM FULL |
| **App CI** | on app changes | Analyze, widget and golden tests, then builds the APK |
| **App E2E** | on app changes | Patrol tests of the real app on an Android emulator |

Run any of them from the repository's **Actions** tab: pick the workflow, then **Run workflow**.

## Repository layout

| Path | What it holds |
| --- | --- |
| `backend/` | Python: ingestion, data model, and the API (`src/sft/api/`, see [docs/api.md](docs/api.md)) |
| `backend/scripts/` | Scheduled and one-off jobs: `load_stores.py`, `load_prices.py`, `load_promos.py`, `check_data.py`, `backfill_prices.py`, `storage_report.py`, and the early checks |
| `app/` | Flutter Android app: design system, screens, widget/golden tests (`test/`), E2E tests (`patrol_test/`) |
| `docs/` | Setup guide, data notes, data model, backfill findings, backlog; `docs/generated/` holds reports written by CI |
| `.github/workflows/` | CI, data jobs, the APK build and the Patrol tests |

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
