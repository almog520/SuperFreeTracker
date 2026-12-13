# Backfill: Kaggle dataset erlichsefi/israeli-supermarkets-2024

*Pending: the `Step 2: Kaggle backfill check` workflow writes the raw facts to
`docs/generated/kaggle-check.md`; this page then summarises them and decides.*

Questions this page answers:

1. How many daily versions exist, and what date range do they cover?
2. How big is one version, in total and per chain?
3. Can old versions still be listed and downloaded through the API?
4. What licence does the dataset carry?
5. Decision: backfill from Kaggle (and from which date), or let history build up from launch.

## What is known before the run

- The dataset is produced by [daily-publish-supermarket-data](https://github.com/OpenIsraeliSupermarkets/daily-publish-supermarket-data),
  which scrapes every few hours from inside Israel and creates a new Kaggle version at midnight,
  binding the version number to the scrape date through an `index.json` file in the dataset.
- Kaggle's API needs a free account token even for public datasets, hence the
  `KAGGLE_USERNAME` and `KAGGLE_KEY` secrets.
