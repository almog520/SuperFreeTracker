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

## Result (milestone 8, Dec 14 2026)

The **Backfill prices** workflow replayed Kaggle versions 740 to 749 for all 9 chains, oldest
first, one snapshot per branch and day, through the same merge as the daily load. Every chain
now has daily history from **Dec 2 to Dec 11** (Osher Ad: 9 of those days). Kaggle turned out
to hold full price files for the directly downloaded chains too, so the backfill covers all of
them. Report: [generated/backfill.md](generated/backfill.md).

| Chain | Snapshots | Price changes in 10 days | Products removed |
| --- | --- | --- | --- |
| Shufersal | 820 | 5,593 | 12,308 |
| Tiv Taam | 240 | 1,450 | 3,869 |
| Carrefour / Yeinot Bitan | 189 | 679 | 4,097 |
| Rami Levy | 181 | 1,551 | 3,209 |
| Victory | 139 | 399 | 2,516 |
| Hatzi Hinam | 85 | 1,674 | 3,439 |
| Yochananof | 70 | 541 | 1,171 |
| Super Sapir | 67 | 233 | 2,386 |
| Osher Ad | 27 | 1,041 | 691 |

(Counts from the first run; Rami Levy, Victory and Super Sapir were re-run after the fix
below.)

What we learned:

- **Prices change slowly**: about 0.1% to 0.3% of a branch's prices a day. History grows by a
  few MB a day, so the database (371 MB after the backfill) stays inside Neon's free 1 GB for
  a long time.
- **Some files are missing in some versions**: a 404 for a whole chain in a version (Super
  Sapir, Osher Ad, Victory in 740; Osher Ad in 743), Shufersal branches 106 and 210 in 740, and
  Rami Levy branch 718 in four versions. These days are simply skipped; the merge treats the
  next file as the next known day.
- **Carrefour's branches 402 to 469 (9 branches) are never in Kaggle's price file**, though
  they are in its promotion file. They have promotions but no prices; the daily checks list
  them as stale.
- **Parallel jobs deadlocked** on the shared product table (4 chain-versions lost in the first
  run). Fixed: products are written in one fixed order, and a snapshot is retried on a
  deadlock. The three chains were then replayed with no errors.

To run it again (for example after adding a chain), run **Backfill prices** from the Actions
tab with the chain keys. Tick *reset* only when the chain's history must be rebuilt: it clears
that chain's history once its first Kaggle file has been read, then replays.
