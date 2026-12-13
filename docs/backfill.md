# Backfill: Kaggle dataset erlichsefi/israeli-supermarkets-2024

**Decision:** no year of backfill exists. We load the ~10 days Kaggle still serves, and price
history builds up from the day our daily job starts. The 30-day "real deal" check works fully
about a month after launch. Kaggle stays in the pipeline as the **daily source for the three
geo-blocked chains** (Victory, Carrefour / Yeinot Bitan, Hatzi Hinam).

Checked 2026-12-13 by the `Step 2: Kaggle backfill check` workflow. Raw output:
[generated/kaggle-check.md](generated/kaggle-check.md).

## Facts

| Question | Answer |
| --- | --- |
| Versions served by the API | 10, numbered 740 to 749 (older numbers are no longer listed) |
| Date range | 2026-12-02 to 2026-12-11; gaps on Dec 3 and 5; newest is ~2 days behind today |
| Data per version | about 1 to 2 days of files (e.g. version 749 holds files from Dec 10 and 11) |
| Size of the newest version | 31.5 GB in 359 files; old version 740: 4.9 GB, 745: 19.4 GB |
| Old versions downloadable? | Yes: a file from versions 740 and 745 downloaded fine |
| Licence | **CC BY-NC-SA 3.0 IGO**: attribution, non-commercial, share-alike |

## Layout

Each chain has a folder. Full CSVs (one row per item per published file) appear in the newest
version only for some chains, which happen to include all our blocked ones:

| Our chain | Folder | price_full | promo_full | price (updates) |
| --- | --- | --- | --- | --- |
| Victory | `victorynewsource/` | 225 MB | 219 MB | 2.2 GB |
| Carrefour / Yeinot Bitan | `yaynotbitanandcarrefour/` | 520 MB | 857 MB | 11 MB |
| Hatzi Hinam | `hazihinam/` | 74 MB | 126 MB | 0.4 MB |
| Neto Hischon (Super Sapir) | `supersapir/` | 129 MB | 83 MB | 338 MB |

Other chains have only small JSON summaries in the newest version, so we download them directly.

CSV columns mirror the XML fields, plus `file_name` and `found_folder`:
`chainid, subchainid, storeid, itemcode, itemname, manufacturename, unitqty, quantity,
unitofmeasure, bisweighted, qtyinpackage, itemprice, unitofmeasureprice, allowdiscount,
priceupdatetime, …`. Promotion CSVs carry `promotionid, promotiondescription, start/end,
clubid, minnoofitemoffered, groups` (the reward rules are nested in `groups`).

Hatzi Hinam sample (version 749): 366,980 price_full rows over 13 branches and 61 files,
i.e. a few snapshots per branch across 2 days. We keep the newest snapshot per branch per day.

## Consequences

- **Freshness:** prices for the three blocked chains lag 1 to 2 days, and some days are missing.
  The app will show "updated on <date>" per chain.
- **Licence:** fine for a personal app and portfolio. A paid product would need the author's
  permission for these three chains, or our own scraping from an Israeli IP (a proxy or a small
  Israeli server, a few dollars a month).
- **Disk:** we download only the 3 to 4 folders we need per day (about 1.5 to 4 GB), which fits a
  GitHub runner's disk.
