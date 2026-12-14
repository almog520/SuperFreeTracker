"""Turn store addresses into coordinates, once.

- City codes in the stores files are CBS locality codes (6600 = Holon). Their names come from
  the official locality list on data.gov.il, cached in ``seed/localities.json``.
- Coordinates come from OpenStreetMap's Nominatim (free, max 1 request a second). Every answer,
  including "not found", is cached in ``seed/geocode_cache.json``, which is committed, so each
  address is looked up only once.
"""

from __future__ import annotations

import json
import re
import time
from pathlib import Path

import httpx

from sft.geo import haversine_km

SEED = Path(__file__).resolve().parents[2] / "seed"
LOCALITIES_FILE = SEED / "localities.json"
CACHE_FILE = SEED / "geocode_cache.json"

DATA_GOV_URL = "https://data.gov.il/api/3/action/datastore_search"
LOCALITIES_RESOURCE = "5c78e9fa-c2e2-4771-93ff-7f400a12f7ba"  # "יישובים בישראל"
NOMINATIM_URL = "https://nominatim.openstreetmap.org/search"
USER_AGENT = "price-transparency-geocoder/0.1"  # generic, per Nominatim's usage policy
# An address result farther than this from its city centre is a wrong match (Tel Aviv is long).
MAX_KM_FROM_CITY = 10.0


def load_localities(client: httpx.Client | None = None) -> dict[str, dict]:
    """{'6600': {'he': 'חולון', 'en': 'HOLON'}, ...}"""
    if LOCALITIES_FILE.exists():
        return json.loads(LOCALITIES_FILE.read_text(encoding="utf-8"))
    client = client or httpx.Client(timeout=60, headers={"User-Agent": USER_AGENT})
    resp = client.get(DATA_GOV_URL, params={"resource_id": LOCALITIES_RESOURCE, "limit": 5000})
    resp.raise_for_status()
    records = resp.json()["result"]["records"]
    out = {}
    for r in records:
        code = str(r.get("סמל_ישוב", "")).strip()
        if code.isdigit():
            out[str(int(code))] = {
                "he": " ".join(str(r.get("שם_ישוב", "")).split()),
                "en": " ".join(str(r.get("שם_ישוב_לועזי", "")).split()),
            }
    SEED.mkdir(exist_ok=True)
    LOCALITIES_FILE.write_text(
        json.dumps(out, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8"
    )
    return out


class Geocoder:
    def __init__(self, client: httpx.Client | None = None, pause_s: float = 1.1):
        self.client = client or httpx.Client(timeout=30, headers={"User-Agent": USER_AGENT})
        self.pause_s = pause_s
        self.cache: dict[str, list[float] | None] = (
            json.loads(CACHE_FILE.read_text(encoding="utf-8")) if CACHE_FILE.exists() else {}
        )
        self.lookups = 0
        self.failures = 0  # lookups that failed even after retries (not cached)
        self.retry_pause_s = 10.0
        self._last = 0.0

    def save(self) -> None:
        SEED.mkdir(exist_ok=True)
        CACHE_FILE.write_text(
            json.dumps(self.cache, ensure_ascii=False, indent=0, sort_keys=True), encoding="utf-8"
        )

    def lookup(self, query: str, structured: dict | None = None) -> tuple[float, float] | None:
        """Free-text search for ``query``; with ``structured``, a street/city search instead
        (cached under ``query``)."""
        if query in self.cache:
            hit = self.cache[query]
            return tuple(hit) if hit else None
        params = {"format": "jsonv2", "limit": 1, "countrycodes": "il"}
        params.update(structured or {"q": query})
        data = self._get(params)
        if data is None:  # Nominatim kept failing: no answer, and nothing cached
            self.failures += 1
            return None
        point = [float(data[0]["lat"]), float(data[0]["lon"])] if data else None
        self.cache[query] = point
        if self.lookups % 25 == 0:
            self.save()
        return tuple(point) if point else None

    def _get(self, params: dict, attempts: int = 3):
        """One Nominatim search. A busy server (HTTP 429 or 5xx) or a timeout is retried with a
        growing pause; after the last attempt, None, so one bad answer never stops the job."""
        for attempt in range(1, attempts + 1):
            wait = self.pause_s - (time.monotonic() - self._last)
            if wait > 0:
                time.sleep(wait)
            self._last = time.monotonic()
            self.lookups += 1
            try:
                resp = self.client.get(NOMINATIM_URL, params=params)
                if resp.status_code == 429 or resp.status_code >= 500:
                    raise httpx.HTTPStatusError(
                        f"HTTP {resp.status_code}", request=resp.request, response=resp
                    )
                resp.raise_for_status()
                return resp.json()
            except (httpx.TransportError, httpx.HTTPStatusError) as exc:
                status = exc.response.status_code if isinstance(exc, httpx.HTTPStatusError) else 0
                if 400 <= status < 500 and status != 429:
                    raise
                if attempt < attempts:
                    time.sleep(self.retry_pause_s * attempt)
        return None

    def city(self, city_he: str) -> tuple[float, float] | None:
        return self.lookup(f"{city_he}, ישראל")

    def store(
        self, address: str | None, city_he: str
    ) -> tuple[tuple[float, float] | None, str | None]:
        """Coordinates of a branch and their precision: 'address', 'street', 'city' or None."""
        centre = self.city(city_he)
        if address:
            short = city_short(city_he)
            for query, precision in address_queries(address, city_he):
                part = query.removesuffix(f", {city_he}, ישראל")
                variants = [(query, None)]
                if short != city_he:
                    variants.append((f"{part}, {short}, ישראל", None))
                variants.append((f"S|{part}|{short}", {"street": part, "city": short}))
                for q, structured in variants:
                    point = self.lookup(q, structured)
                    if point and (
                        centre is None or haversine_km(point, centre) <= MAX_KM_FROM_CITY
                    ):
                        return point, precision
        return (centre, "city") if centre else (None, None)


def city_short(city_he: str) -> str:
    """'תל אביב - יפו' -> 'תל אביב'; 'יהוד-מונוסון' -> 'יהוד'; other names unchanged."""
    return re.split(r"\s*[\-–]\s*", city_he)[0].strip() or city_he


_PREFIXES = [
    (r"\bרחוב\s+", ""),
    (r"\bרח[\'`׳.]\s*", ""),
    (r"\bשד(?:רות)?[\'`׳.]?\s+", "שדרות "),
    (r"\bשד[\'`׳.]", "שדרות "),
    (r"\bכיכר\s+", "כיכר "),
]


def clean_address(address: str, city_he: str) -> str:
    """Normalise a published Hebrew address for OpenStreetMap search."""
    a = address
    for name in {city_he, *re.split(r"\s[\-–]\s", city_he)}:
        if len(name) >= 3:
            a = a.replace(name, " ")
    a = re.sub(r"\(.*?\)", " ", a)
    a = re.split(r"\bפינת\b|\bפנת\b", a)[0]  # "X 5 פינת Y" -> "X 5"
    a = re.sub(r"\bישראל\b", " ", a)
    for pattern, repl in _PREFIXES:
        a = re.sub(pattern, repl, a)
    a = re.sub(r"(?<=[\u0590-\u05FF])(?=\d)|(?<=\d)(?=[\u0590-\u05FF])", " ", a)  # גבירול157
    a = a.replace('"', "").replace("״", "")
    a = " ".join(a.split())
    a = re.sub(r"\s+,", ",", a)
    return a.strip(" ,-.")


def address_queries(address: str, city_he: str) -> list[tuple[str, str]]:
    """(query, precision) pairs to try, most specific first."""
    addr = clean_address(address, city_he)
    if not addr:
        return []
    parts = [p.strip() for p in addr.split(",") if p.strip()]
    numbered = [p for p in parts if re.search(r"\d", p)]
    candidates: list[tuple[str, str]] = []
    if numbered:
        main = numbered[0]
        candidates.append((main, "address"))
        # "121 שדרות ירושלים" -> "שדרות ירושלים 121"
        m = re.fullmatch(r"(\d+)\s+(\D+)", main)
        if m:
            candidates.append((f"{m.group(2).strip()} {m.group(1)}", "address"))
        street = re.sub(r"\s*\d+[א-ת]?\b.*$", "", re.sub(r"^\d+\s+", "", main)).strip()
        if len(street) >= 3:
            candidates.append((street, "street"))
    else:
        for p in parts:
            if len(p) >= 3:
                candidates.append((p, "street"))
    queries = [(f"{q}, {city_he}, ישראל", prec) for q, prec in candidates]
    return list(dict.fromkeys(queries))


# "אזור התעשייה" (industrial zone) must not be read as the town Azor.
_NOT_A_TOWN_AFTER = {"אזור": ("התעשי", "תעשי")}


def resolve_city(
    city_raw: str | None, localities: dict, *texts: str | None
) -> tuple[str | None, str | None]:
    """(CBS code, Hebrew name) for a branch.

    Uses the city code when it is a known locality. Otherwise (code 0, empty, or a name) looks
    for a locality name inside the city field, address or branch name, longest name first.
    """
    raw = (city_raw or "").strip()
    if raw.endswith(".0"):
        raw = raw[:-2]
    if raw.isdigit() and str(int(raw)) in localities:
        code = str(int(raw))
        return code, localities[code]["he"]
    haystack = " ".join(t for t in (raw, *texts) if t and not t.isdigit())
    if not haystack:
        return None, None
    norm = " " + re.sub(r"[\s,\-–()]+", " ", haystack).strip() + " "
    for name, code in _names_longest_first(localities):
        start = norm.find(f" {name} ")
        if start < 0:
            continue
        after = norm[start + len(name) + 2 :]
        if any(after.startswith(w) for w in _NOT_A_TOWN_AFTER.get(name, ())):
            continue
        return code, localities[code]["he"]
    return None, None


_NAME_INDEX: dict[int, list[tuple[str, str]]] = {}


def _names_longest_first(localities: dict) -> list[tuple[str, str]]:
    key = id(localities)
    if key not in _NAME_INDEX:
        pairs = []
        for code, names in localities.items():
            he = names.get("he") or ""
            variants = {he, re.sub(r"[\-–]+", " ", he)}
            variants |= {p.strip() for p in re.split(r"\s[\-–]\s", he)}  # "תל אביב - יפו"
            for v in variants:
                v = " ".join(v.split())
                if len(v) >= 3:
                    pairs.append((v, code))
        _NAME_INDEX[key] = sorted(set(pairs), key=lambda p: -len(p[0]))
    return _NAME_INDEX[key]


_ONLINE_WORDS = ("משלוח", "אונליין", "online", "אינטרנט", "וולט", "wolt", "http", "www.")


def is_online(*texts: str | None) -> bool:
    """True for web shops, delivery hubs and marketplace listings."""
    text = " ".join(t for t in texts if t).lower()
    return any(w in text for w in _ONLINE_WORDS)
