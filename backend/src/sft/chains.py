"""The chains SuperFreeTracker tracks, and how each data source names them.

Sources:
- ``ip_slug``: the chain's slug in the ``israeli-prices`` library (MIT licence).
- ``scraper_name``: the chain's name in ``il-supermarket-scraper`` (non-commercial
  licence), which is also how the Kaggle dataset ``erlichsefi/israeli-supermarkets-2024``
  labels its files.
- ``geo_blocked``: the chain's portal refuses requests from outside Israel, so a
  GitHub-hosted runner (in the US) cannot download it directly. Source: the scraper
  project's weekly reachability report (2026-12-07).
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


CHAINS: tuple[Chain, ...] = (
    Chain("shufersal", "Shufersal", "שופרסל", "7290027600007", "shufersal", "SHUFERSAL"),
    Chain("rami-levy", "Rami Levy", "רמי לוי", "7290058140886", "rami-levy", "RAMI_LEVY"),
    Chain(
        "victory",
        "Victory",
        "ויקטורי",
        "7290696200003",
        "victory",
        "VICTORY_NEW_SOURCE",
        geo_blocked=True,
    ),
    Chain("yochananof", "Yochananof", "יוחננוף", "7290803800003", "yochananof", "YOHANANOF"),
    Chain("osher-ad", "Osher Ad", "אושר עד", "7290103152017", "osher-ad", "OSHER_AD"),
    # Yeinot Bitan's branches were rebranded Carrefour in 2023; both publish via Carrefour.
    Chain(
        "yeinot-bitan",
        "Yeinot Bitan / Carrefour",
        "יינות ביתן / קרפור",
        "7290055700007",
        "carrefour",
        "YAYNO_BITAN_AND_CARREFOUR",
        geo_blocked=True,
    ),
    Chain(
        "hatzi-hinam",
        "Hatzi Hinam",
        "חצי חינם",
        "7290700100008",
        "hatzi-hinam",
        "HAZI_HINAM",
        geo_blocked=True,
    ),
    Chain("tiv-taam", "Tiv Taam", "טיב טעם", "7290873255550", "tiv-taam", "TIV_TAAM"),
    # Neto Hischon branches publish under Super Sapir's chain (confirmed by the user).
    Chain(
        "neto-hischon",
        "Neto Hischon (Super Sapir)",
        "נטו חיסכון (סופר ספיר)",
        "7290058156016",
        "super-sapir",
        "SUPER_SAPIR",
    ),
    # Not found in either library's chain list (built from gov.il). Step 3 checks why.
    Chain("universe", "Universe", "יוניברס", None, None, None),
)

BY_KEY = {c.key: c for c in CHAINS}
