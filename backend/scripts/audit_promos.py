"""Audit: are deals priced the way the chains publish them?

For one in-area branch per chain, reads its newest PromoFull and, for promotions whose
description matches a tricky pattern ("second one at", "1+1", gifts, percent off, weighed
packs, ...), writes every raw field next to what our parser makes of it and the branch's
regular price. Writes out/promo-audit/report.md and report.json.

Usage: python scripts/audit_promos.py [chain_key ...]
"""

from __future__ import annotations

import json
import os
import re
import sys
from collections import defaultdict
from datetime import UTC, datetime
from pathlib import Path

from sft.chains import CHAINS
from sft.db import connect
from sft.promos import item_key, kaggle_group_rows, promos_from_ilp, promos_from_kaggle_rows
from sft.sources import fill_file_columns, kaggle_api, norm_code

OUT = Path(os.environ.get("OUT_DIR", "out/promo-audit"))
PER_PATTERN = 4
PATTERNS = {
    "second": r"השני|השניה|השנייה",
    "one_plus": r"\d\s*\+\s*\d",
    "gift": r"מתנה|קבל",
    "percent": r"\d\s*%",
    "weight": r"\d+\s*(גר|גרם|ג')\s*ב",
    "tsiper": r"צ.?יפר",
    "n_for": r"\d\s*ב\s*-?\d",
    "plain": r".",
}


def regular_prices(conn, store_pk: int) -> dict[str, int]:
    rows = conn.execute(
        "select p.item_key, h.price_agorot from price_history h"
        " join product p using (product_id) where h.store_pk = %s and h.valid_to is null",
        (store_pk,),
    ).fetchall()
    return dict(rows)


def _jsonable(v):
    if isinstance(v, dict):
        return {k: _jsonable(x) for k, x in v.items() if x not in (None, "", [], "NO_BODY")}
    if isinstance(v, list):
        return [_jsonable(x) for x in v]
    if v is None or isinstance(v, (int, float, bool, str)):
        return v
    return str(v)


def direct_promos(chain, branch):
    import israeli_prices as ilp

    pf = ilp.get_promos(chain.ip_slug, store_id=branch)
    parsed = {p.promotion_id: p for p in promos_from_ilp(pf)}
    for p in pf.promotions:
        raw = _jsonable(p.model_dump())
        raw["items"] = raw.get("items", [])[:6]
        raw["n_items"] = len(p.items)
        yield (
            str(p.promotion_id).strip(),
            p.description or "",
            raw,
            parsed.get(str(p.promotion_id).strip()),
        )


def kaggle_promos(chain, branch, api):
    import pandas as pd

    from sft.sources import _kaggle_file

    parts = []
    with _kaggle_file(api, chain.kaggle_file("promo_full"), None) as path:
        for chunk in pd.read_csv(path, dtype=str, low_memory=False, chunksize=300_000):
            chunk = fill_file_columns(chunk, extra=("storeid",))
            parts.append(chunk[chunk["storeid"].map(norm_code) == branch])
    df = pd.concat(parts, ignore_index=True)
    if df.empty:
        return
    df = df[df["file_name"] == df["file_name"].max()]
    records = df.astype(object).where(df.notna(), None).to_dict(orient="records")
    parsed = {p.promotion_id: p for p in promos_from_kaggle_rows(records)}
    for r in records:
        raw = dict(r)
        try:
            g = json.loads(raw.get("groups") or "null")
        except json.JSONDecodeError:
            g = raw.get("groups")
        raw["groups"] = g
        rows, _ = kaggle_group_rows(r.get("groups"))
        raw["n_items"] = len(rows)
        raw = _jsonable(raw)
        # Trim long item lists.
        if isinstance(g, dict):
            for grp in g.get("group") if isinstance(g.get("group"), list) else [g.get("group")]:
                if isinstance(grp, dict) and isinstance(grp.get("promotionitems"), dict):
                    its = grp["promotionitems"].get("promotionitem")
                    if isinstance(its, list):
                        grp["promotionitems"]["promotionitem"] = its[:6]
            raw["groups"] = _jsonable(g)
        pid = str(r.get("promotionid") or "").strip()
        yield pid, str(r.get("promotiondescription") or ""), raw, parsed.get(pid)


def main(argv: list[str]) -> int:
    OUT.mkdir(parents=True, exist_ok=True)
    wanted = set(argv)
    out_json: dict = {}
    lines = ["# Promotion audit: raw files vs our deal prices", ""]
    lines.append(f"Generated {datetime.now(UTC).isoformat(timespec='minutes')}.")
    api = None
    with connect() as conn:
        for chain in CHAINS:
            if wanted and chain.key not in wanted:
                continue
            pick = conn.execute(
                "select s.store_pk, s.branch_code, s.name from store s"
                " join promo_load l on l.store_pk = s.store_pk"
                " where s.chain_key = %s and s.in_area and s.is_active"
                " group by 1, 2, 3 order by max(l.promo_count) desc limit 1",
                (chain.key,),
            ).fetchone()
            if not pick:
                continue
            store_pk, branch, name = pick
            print(f"== {chain.key} branch {branch} {name}", flush=True)
            prices = regular_prices(conn, store_pk)
            try:
                if chain.source == "direct":
                    promos = list(direct_promos(chain, branch))
                else:
                    api = api or kaggle_api()
                    promos = list(kaggle_promos(chain, branch, api))
            except Exception as exc:  # noqa: BLE001
                lines += [f"## {chain.key}", "", f"Error: {type(exc).__name__}: {exc}", ""]
                continue
            lines += [
                f"## {chain.key}",
                "",
                f"Branch {branch} ({name}), {len(promos)} promotions.",
                "",
            ]
            taken: dict[str, list] = defaultdict(list)
            used = set()
            for pid, desc, raw, parsed in promos:
                if pid in used:
                    continue
                for kind, rx in PATTERNS.items():
                    if len(taken[kind]) < PER_PATTERN and re.search(rx, desc):
                        ours = None
                        if parsed:
                            ours = {
                                "is_priced": parsed.is_priced,
                                "reason": parsed.reason_unpriced,
                                "club": [list(c) for c in parsed.club.clubs],
                                "other_condition": parsed.club.other_condition,
                                "min_basket": parsed.min_basket_agorot,
                                "max_qty": str(parsed.max_qty) if parsed.max_qty else None,
                                "items": [
                                    {
                                        "code": it.item_code,
                                        "min_qty": str(it.min_qty),
                                        "unit_price": it.unit_price_agorot,
                                        "pct": str(it.discount_pct) if it.discount_pct else None,
                                        "regular": prices.get(item_key(chain, it.item_code)),
                                    }
                                    for it in parsed.items[:6]
                                ],
                            }
                        entry = {
                            "kind": kind,
                            "id": pid,
                            "description": desc,
                            "raw": raw,
                            "ours": ours,
                        }
                        taken[kind].append(entry)
                        used.add(pid)
                        break
            out_json[chain.key] = {"branch": branch, "samples": taken}
            for kind, entries in taken.items():
                lines += [f"### {kind}", ""]
                for e in entries:
                    lines += [
                        f"**{e['id']}** {e['description']}",
                        "",
                        "```json",
                        json.dumps({"raw": e["raw"], "ours": e["ours"]}, ensure_ascii=False)[:4000],
                        "```",
                        "",
                    ]
    (OUT / "report.json").write_text(json.dumps(out_json, ensure_ascii=False, indent=1), "utf-8")
    (OUT / "report.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
