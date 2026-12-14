"""Milestone 4: load every branch of our chains, geocode it once, and flag the ones in our area.

Steps:
  1. apply database migrations,
  2. read the area (centre and radius) from the app_setting table; AREA_RADIUS_KM in the
     environment overrides the radius for one run,
  3. fetch each chain's store list (direct or from Kaggle),
  4. name each city from its CBS code and geocode: every city once, and the street address of
     branches in cities near the area,
  5. upsert into the store table, compute distance and in_area, and mark branches that
     disappeared from a chain's list as inactive (only for chains that loaded fine).

Writes out/stores/report.md. The geocode cache in backend/seed/ is committed by the workflow.
"""

from __future__ import annotations

import os
import sys
import traceback
from collections import Counter
from datetime import UTC, datetime
from pathlib import Path

from sft.chains import CHAINS, Chain
from sft.db import connect
from sft.geo import haversine_km
from sft.geocode import Geocoder, is_online, load_localities, resolve_city
from sft.migrate import migrate
from sft.sources import kaggle_api, stores_direct, stores_kaggle

OUT = Path(os.environ.get("OUT_DIR", "out/stores"))
# Branches in cities whose centre is within radius + this margin get address-level geocoding.
CITY_MARGIN_KM = 8.0


def read_area(conn) -> tuple[tuple[float, float], float, str]:
    s = dict(conn.execute("select key, value from app_setting").fetchall())
    radius = float(os.environ.get("AREA_RADIUS_KM") or s["area_radius_km"])
    centre = (float(s["area_center_lat"]), float(s["area_center_lon"]))
    return centre, radius, s.get("area_center_name", "")


def fetch(chain: Chain, api_holder: dict) -> list[dict]:
    if chain.source == "direct":
        return stores_direct(chain)
    if "api" not in api_holder:
        api_holder["api"] = kaggle_api()
    return stores_kaggle(chain, api_holder["api"])


def cap_branches(stores, limit: int | None) -> int:
    """Keep only the ``limit`` nearest in-area branches in the area; return how many were
    dropped from it."""
    if limit is None:
        return 0
    inside = sorted((s for s in stores if s["in_area"]), key=lambda s: s["distance_km"])
    for s in inside[limit:]:
        s["in_area"] = False
    return max(0, len(inside) - limit)


def upsert_store(conn, chain_key: str, s: dict) -> None:
    conn.execute(
        """
        insert into store (chain_key, branch_code, sub_chain_id, sub_chain_name, name, address,
                           city_code, city_name, zip_code, lat, lon, geo_precision, distance_km,
                           in_area, is_online, is_active, last_seen)
        values (%(chain_key)s, %(branch_code)s, %(sub_chain_id)s, %(sub_chain_name)s, %(name)s,
                %(address)s, %(city_code)s, %(city_name)s, %(zip_code)s, %(lat)s, %(lon)s,
                %(geo_precision)s, %(distance_km)s, %(in_area)s, %(is_online)s, true,
                current_date)
        on conflict (chain_key, branch_code) do update set
            sub_chain_id = excluded.sub_chain_id, sub_chain_name = excluded.sub_chain_name,
            name = excluded.name, address = excluded.address, city_code = excluded.city_code,
            city_name = excluded.city_name, zip_code = excluded.zip_code, lat = excluded.lat,
            lon = excluded.lon, geo_precision = excluded.geo_precision,
            distance_km = excluded.distance_km, in_area = excluded.in_area,
            is_online = excluded.is_online,
            is_active = true, last_seen = current_date
        """,
        {"chain_key": chain_key, **s},
    )


def write_chain(chain: Chain, stores: dict) -> int:
    """Upsert one chain and its branches in one committed transaction; return how many
    branches were marked inactive."""
    with connect() as conn:
        conn.execute(
            """
            insert into chain (chain_key, name_en, name_he, gs1_chain_id, source, sector)
            values (%s, %s, %s, %s, %s, %s)
            on conflict (chain_key) do update set name_en = excluded.name_en,
                name_he = excluded.name_he, gs1_chain_id = excluded.gs1_chain_id,
                source = excluded.source, sector = excluded.sector
            """,
            (
                chain.key,
                chain.name_en,
                chain.name_he,
                chain.chain_id,
                chain.source,
                chain.sector,
            ),
        )
        for s in stores.values():
            upsert_store(conn, chain.key, s)
        gone = conn.execute(
            "update store set is_active = false where chain_key = %s and is_active"
            " and not (branch_code = any(%s))",
            (chain.key, list(stores)),
        ).rowcount
    return gone


def main() -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    localities = load_localities()
    geo = Geocoder()
    api_holder: dict = {}
    results = []

    with connect() as conn:
        applied = migrate(conn)
        centre, radius, centre_name = read_area(conn)
    print(f"migrations: {applied or 'none'}; area: {centre_name} {centre} r={radius} km")

    # Each chain is written on its own short connection and committed on its own: a download
    # can take minutes (Super-Pharm's Kaggle file), and a connection left idle that long can
    # be dropped by the server, which used to roll back every chain written before it.
    for chain in CHAINS:
        res: dict = {"chain": chain, "status": "ok"}
        results.append(res)
        print(f"== {chain.name_en} ({chain.source})", flush=True)
        try:
            raw = fetch(chain, api_holder)
        except Exception as exc:  # noqa: BLE001 - one chain failing must not stop the rest
            res.update(status="error", error=f"{type(exc).__name__}: {exc}"[:300])
            print(traceback.format_exc()[-800:], flush=True)
            continue

        stores = {}
        for s in raw:
            if not s["branch_code"]:
                continue
            code, name_he = resolve_city(s.pop("city_raw"), localities, s["address"], s["name"])
            s["city_code"], s["city_name"] = code, name_he
            stores[s["branch_code"]] = s  # last row wins on duplicates

        for s in stores.values():
            point, precision = None, None
            if s["city_name"] and not is_online(s["name"], s["address"], s["sub_chain_name"]):
                city_point = geo.city(s["city_name"])
                near = city_point and haversine_km(city_point, centre) <= radius + CITY_MARGIN_KM
                if near:
                    point, precision = geo.store(s["address"], s["city_name"])
                elif city_point:
                    point, precision = city_point, "city"
            s["lat"], s["lon"] = point if point else (None, None)
            s["geo_precision"] = precision
            s["distance_km"] = round(haversine_km(point, centre), 2) if point else None
            s["is_online"] = is_online(s["name"], s["address"], s["sub_chain_name"])
            s["in_area"] = bool(point and s["distance_km"] <= radius and not s["is_online"])

        capped = cap_branches(stores.values(), chain.max_branches)

        try:
            gone = write_chain(chain, stores)
        except Exception as exc:  # noqa: BLE001 - one chain failing must not stop the rest
            res.update(status="error", error=f"{type(exc).__name__}: {exc}"[:300])
            print(traceback.format_exc()[-800:], flush=True)
            continue
        geo.save()

        vals = list(stores.values())
        res.update(
            total=len(vals),
            in_area=sorted((s for s in vals if s["in_area"]), key=lambda s: s["distance_km"]),
            precision=Counter(s["geo_precision"] for s in vals),
            no_city=sum(1 for s in vals if not s["city_name"]),
            online=sum(1 for s in vals if s["is_online"]),
            sub_chains=Counter((s["sub_chain_id"], s["sub_chain_name"]) for s in vals),
            deactivated=gone,
            capped=capped,
        )
        print(f"   {len(vals)} branches, {len(res['in_area'])} in area", flush=True)

    with connect() as conn:
        totals = conn.execute(
            "select count(*) filter (where is_active), count(*) filter (where in_area and is_active)"
            " from store"
        ).fetchone()

    geo.save()
    lookups = f"{geo.lookups}" + (
        f" ({geo.failures} failed after retries; those branches use the city centre until the"
        " next run)"
        if geo.failures
        else ""
    )
    report = render(results, centre_name, radius, lookups, totals)
    (OUT / "report.md").write_text(report, encoding="utf-8")
    print(report)
    failed = [r["chain"].name_en for r in results if r["status"] != "ok"]
    if failed:
        print(f"::error::Store lists failed for: {', '.join(failed)}")
        return 1
    return 0


def render(results, centre_name, radius, lookups, totals) -> str:
    lines = [
        f"# Stores within {radius:g} km of {centre_name}",
        "",
        f"Generated {datetime.now(UTC).isoformat(timespec='minutes')} by"
        f" `backend/scripts/load_stores.py`. Active branches in the database: {totals[0]};"
        f" in the area: {totals[1]}. New geocoding lookups this run: {lookups}.",
        "",
        "| Chain | Source | Branches | In area | Address | Street | City only | No location"
        " | Online | Closed since last run |",
        "| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |",
    ]
    for r in results:
        c = r["chain"]
        if r["status"] != "ok":
            lines.append(f"| {c.name_en} | {c.source} | error: {r['error']} | | | | | | | |")
            continue
        p = r["precision"]
        lines.append(
            f"| {c.name_en} | {c.source} | {r['total']} | {len(r['in_area'])}"
            + (f" (nearest kept; {r['capped']} more left out)" if r.get("capped") else "")
            + " |"
            f" {p.get('address', 0)} | {p.get('street', 0)} | {p.get('city', 0)} |"
            f" {p.get(None, 0)} |"
            f" {r['online']} | {r['deactivated']} |"
        )
    lines += ["", "## Sub-chains", ""]
    for r in results:
        if r["status"] == "ok" and len(r["sub_chains"]) > 1:
            subs = ", ".join(
                f"{name or '?'} ({sid}): {n}" for (sid, name), n in r["sub_chains"].items()
            )
            lines.append(f"- **{r['chain'].name_en}**: {subs}")
    lines += ["", "## Branches in the area", ""]
    for r in results:
        if r["status"] != "ok" or not r["in_area"]:
            continue
        lines += [
            f"### {r['chain'].name_en} ({len(r['in_area'])})",
            "",
            "| Code | Name | Address | City | km | Precision |",
            "| --- | --- | --- | --- | --- | --- |",
        ]
        for s in r["in_area"]:
            lines.append(
                f"| {s['branch_code']} | {s['name'] or ''} | {s['address'] or ''} |"
                f" {s['city_name'] or ''} | {s['distance_km']} | {s['geo_precision']} |"
            )
        lines.append("")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    sys.exit(main())
