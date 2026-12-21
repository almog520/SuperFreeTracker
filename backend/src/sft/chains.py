"""The chains SuperFreeTracker tracks, and how each data source names them.

Sources:
- ``ip_slug``: the chain's slug in the ``israeli-prices`` library (MIT licence).
- ``scraper_name``: the chain's name in ``il-supermarket-scraper`` (non-commercial
  licence), which is also how the Kaggle dataset ``erlichsefi/israeli-supermarkets-2024``
  labels its files.
- ``geo_blocked``: the chain's portal refuses requests from outside Israel, so a
  GitHub-hosted runner (in the US) cannot download it directly. Source: the scraper
  project's weekly reachability report (2026-12-07).
- ``sector``: ``supermarket`` or ``pharmacy`` (a drugstore such as Super-Pharm, mostly
  cosmetics and health). The app lets shoppers leave pharmacies out of comparisons.
- ``max_branches``: keep only this many in-area branches, nearest first, to save database
  space. ``None`` keeps every branch in the area.
- ``known_issue``: a source problem we already know about and cannot fix on our side (e.g. the
  chain's portal rejects its public login). The chain is still loaded every run, so it comes back
  by itself once the source is fixed, but its failures are warnings, not errors, so they do not
  turn the daily workflow red and hide new problems. Remove it once the chain loads again.
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class Chain:
    key: str
    name_en: str
    name_he: str
    chain_id: str | None  # GS1 prefix used in file names, when known
    ip_slug: str | None
    scraper_name: str | None
    geo_blocked: bool = False
    kaggle_folder: str | None = None  # folder in the Kaggle dataset (daily for geo-blocked
    # chains; backfill for all)
    sector: str = "supermarket"  # supermarket | pharmacy
    max_branches: int | None = None
    known_issue: str | None = None

    @property
    def source(self) -> str:
        return "kaggle" if self.geo_blocked else "direct"

    def kaggle_file(self, kind: str) -> str:
        """Path of a CSV in the Kaggle dataset, e.g. kind='store' or 'price_full'."""
        assert self.kaggle_folder and self.scraper_name
        return f"{self.kaggle_folder}/{kind}_file_{self.scraper_name.lower()}.csv"


CHAINS: tuple[Chain, ...] = (
    Chain(
        "shufersal",
        "Shufersal",
        "שופרסל",
        "7290027600007",
        "shufersal",
        "SHUFERSAL",
        kaggle_folder="shufersal",
    ),  # fmt: skip
    Chain(
        "rami-levy",
        "Rami Levy",
        "רמי לוי",
        "7290058140886",
        "rami-levy",
        "RAMI_LEVY",
        kaggle_folder="ramilevy",
    ),  # fmt: skip
    Chain(
        "victory",
        "Victory",
        "ויקטורי",
        "7290696200003",
        "victory",
        "VICTORY_NEW_SOURCE",
        geo_blocked=True,
        kaggle_folder="victorynewsource",
    ),
    Chain(
        "yochananof",
        "Yochananof",
        "יוחננוף",
        "7290803800003",
        "yochananof",
        "YOHANANOF",
        kaggle_folder="yohananof",
    ),  # fmt: skip
    Chain(
        "osher-ad",
        "Osher Ad",
        "אושר עד",
        "7290103152017",
        "osher-ad",
        "OSHER_AD",
        kaggle_folder="osherad",
    ),  # fmt: skip
    # Yeinot Bitan's branches were rebranded Carrefour in 2023; both publish via Carrefour.
    Chain(
        "yeinot-bitan",
        "Yeinot Bitan / Carrefour",
        "יינות ביתן / קרפור",
        "7290055700007",
        "carrefour",
        "YAYNO_BITAN_AND_CARREFOUR",
        geo_blocked=True,
        kaggle_folder="yaynotbitanandcarrefour",
    ),
    Chain(
        "hatzi-hinam",
        "Hatzi Hinam",
        "חצי חינם",
        "7290700100008",
        "hatzi-hinam",
        "HAZI_HINAM",
        geo_blocked=True,
        kaggle_folder="hazihinam",
    ),
    Chain(
        "tiv-taam",
        "Tiv Taam",
        "טיב טעם",
        "7290873255550",
        "tiv-taam",
        "TIV_TAAM",
        kaggle_folder="tivtaam",
    ),  # fmt: skip
    # Neto Hischon branches publish under Super Sapir's chain (confirmed by the user).
    Chain(
        "neto-hischon",
        "Super Sapir (incl. Neto Hischon)",
        "סופר ספיר (כולל נטו חיסכון)",
        "7290058156016",
        "super-sapir",
        "SUPER_SAPIR",
        kaggle_folder="supersapir",
    ),
    # Added 2026-12-14; branch counts and size estimates in
    # docs/generated/explore-chains.md. All answer GitHub's US runners directly.
    Chain(
        "fresh-market",
        "Fresh Market / Super Dosh",
        "פרש מרקט / סופר דוש",
        "7290876100000",
        "fresh-market",
        "FRESH_MARKET_AND_SUPER_DOSH",
        kaggle_folder="freshmarketandsuperdosh",
    ),
    Chain(
        "super-yuda",
        "Super Yuda",
        "סופר יודה",
        "7290058177776",
        "super-yuda",
        "SUPER_YUDA",
        kaggle_folder="superyuda",
        known_issue=(
            "since 2026-12-21 the Cerberus portal rejects the published login (yuda_ho), and"
            " Kaggle has no branch files for it either"
        ),
    ),  # fmt: skip
    Chain(
        "city-market",
        "City Market",
        "סיטי מרקט",
        "7290058266241",
        "city-market",
        "CITY_MARKET_KIRYATGAT",
        kaggle_folder="citymarketkiryatgat",
    ),
    Chain(
        "super-bareket",
        "Super Bareket",
        "סופר ברקת",
        "7290875100001",
        "super-bareket",
        "BAREKET",
        kaggle_folder="bareket",
    ),  # fmt: skip
    Chain(
        "keshet-teamim",
        "Keshet Teamim",
        "קשת טעמים",
        "7290785400000",
        "keshet-teamim",
        "KESHET",
        kaggle_folder="keshet",
    ),  # fmt: skip
    # A pharmacy chain: mostly cosmetics and toiletries, few groceries.
    Chain(
        "good-pharm",
        "Good Pharm",
        "גוד פארם",
        "7290058197699",
        "good-pharm",
        "GOOD_PHARM",
        kaggle_folder="goodpharm",
        sector="pharmacy",
    ),
    # Drugstore chain: cosmetics, health and some groceries. Geo-blocked (reachability report
    # of 2026-12-07), so it comes from Kaggle. Its PriceFull CSV there is the biggest of all
    # (1.2 GB, promotions 3.3 GB), so only the nearest branches are kept (a first guess; see
    # docs/data-notes.md).
    Chain(
        "super-pharm",
        "Super-Pharm",
        "סופר-פארם",
        "7290172900007",
        "super-pharm",
        "SUPER_PHARM",
        geo_blocked=True,
        kaggle_folder="superpharm",
        sector="pharmacy",
        max_branches=10,
    ),
)

SECTORS = ("supermarket", "pharmacy")

BY_KEY = {c.key: c for c in CHAINS}


def failed_chains(stats: dict[str, dict]) -> list[str]:
    """Names of chains whose load broke: in-area branches, none loaded, and at least one error
    other than "no file listed yet". A file not listed yet is normal (Fresh Market, for one,
    clears its folder at midnight and uploads during the day); a chain that stays without
    files is caught by the data checks, which allow for that lag. Chains with a
    ``known_issue`` are left out."""
    out = []
    for key, s in stats.items():
        chain = BY_KEY.get(key)
        if chain and chain.known_issue:
            continue
        if s["branches"] and not s["loaded"] and len(s["errors"]) > s["unlisted"]:
            out.append(s["name"])
    return out
