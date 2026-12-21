"""Temporary diagnosis (Dec 21 2026): why Super Yuda and Fresh Market stopped loading.

Prints what the Cerberus portal answers for both chains and how fresh their Kaggle files are.
"""

from __future__ import annotations

import re
from collections import Counter

import httpx
import israeli_prices as ilp
from israeli_prices import FileType
from israeli_prices.chains.cerberus import BASE_URL, CERBERUS_SPECS

from sft.chains import CHAINS
from sft.prices import file_date
from sft.sources import kaggle_api, kaggle_csv, norm_code


def login_page_text(user: str, password: str) -> None:
    with httpx.Client(follow_redirects=True, timeout=60) as c:
        r = c.get(f"{BASE_URL}/login")
        tok = re.search(r'<meta name="csrftoken" content="([^"]+)"', r.text).group(1)
        r = c.post(
            f"{BASE_URL}/login/user",
            data={"r": "", "username": user, "password": password, "Submit": "Sign in", "csrftoken": tok},
        )
        print(f"  login {user!r}: HTTP {r.status_code}, landed on {r.url.path}")
        text = re.sub(r"<script.*?</script>|<style.*?</style>", " ", r.text, flags=re.S)
        text = re.sub(r"<[^>]+>", " ", text)
        text = re.sub(r"\s+", " ", text)
        for kw in ("error", "invalid", "שגוי", "expired", "locked", "disabled", "alert"):
            for m in re.finditer(kw, text, flags=re.I):
                print("   ...", text[max(0, m.start() - 120) : m.end() + 120])
        if r.url.path.startswith("/file"):
            r = c.post(
                f"{BASE_URL}/file/json/dir",
                data={"iDisplayLength": 100000, "cd": "/", "csrftoken": re.search(
                    r'<meta name="csrftoken" content="([^"]+)"', r.text).group(1)},
            )
            rows = r.json().get("aaData", [])
            print("   root:", [(x.get("fname"), x.get("type")) for x in rows if x.get("type") != "file"][:20])


def cerberus_listing(slug: str) -> None:
    info, password, folder = CERBERUS_SPECS[slug]
    ad = ilp.get_adapter(slug)
    rows = ad._list_dir(folder, search="")
    dirs = [r.get("fname") for r in rows if r.get("type") != "file"]
    files = [r.get("fname", "") for r in rows if r.get("type") == "file"]
    print(f"  folder {folder}: {len(files)} files, sub-folders {dirs[:20]}")
    ids = Counter(re.sub(r"^\D*?(\d{13}).*$", r"\1", f) for f in files)
    print("  chain ids in file names:", ids.most_common(6))
    pf = [f for f in files if f.lower().startswith("pricefull")]
    print(f"  PriceFull files: {len(pf)}; newest 8: {sorted(pf)[-8:]}")
    stores: dict[str, str] = {}
    for f in pf:
        m = re.match(r"PriceFull(\d{13})-(\d+)-(\d{8,12})", f, flags=re.I)
        if m:
            k = f"{m.group(1)}-{norm_code(m.group(2))}"
            stores[k] = max(stores.get(k, ""), m.group(3))
    by_store: dict[str, list[str]] = {}
    for r in ad.iter_files(file_type=FileType.PRICE_FULL):
        by_store.setdefault(norm_code(r.store_id), []).append(r.name.split("-", 1)[1])
    for k in sorted(by_store, key=lambda x: int(x) if x.isdigit() else 0):
        print(f"   branch {k}: {by_store[k]}")
    times = [r.get("time") or r.get("ftime") for r in rows[:3]]
    print("  sample row keys/times:", list(rows[0].keys()) if rows else None, times)
    for sub in dirs[:5]:
        sub_rows = ad._list_dir(f"{folder.rstrip('/')}/{sub}", search="PriceFull")
        print(f"  sub-folder {sub}: {len(sub_rows)} PriceFull rows, e.g. {[r.get('fname') for r in sub_rows[:5]]}")
    refs = list(ad.iter_files(file_type=FileType.PRICE_FULL))
    print(f"  adapter sees {len(refs)} PriceFull refs; stores: {sorted({norm_code(r.store_id) for r in refs})}")


def main() -> None:
    print("== Super Yuda login")
    login_page_text("yuda_ho", CERBERUS_SPECS["super-yuda"][1])
    for slug in ("fresh-market", "super-yuda"):
        print(f"== Cerberus listing: {slug}")
        try:
            cerberus_listing(slug)
        except Exception as exc:  # noqa: BLE001
            print(f"  failed: {type(exc).__name__}: {exc}")
    print("== Kaggle")
    api = kaggle_api()
    for key in ("fresh-market", "super-yuda"):
        chain = next(c for c in CHAINS if c.key == key)
        try:
            df = kaggle_csv(api, chain.kaggle_file("price_full"), ["file_name", "storeid"])
            df = df[df["file_name"].notna()]
            df["day"] = df["file_name"].map(file_date)
            print(f"  {key}: days {sorted(set(map(str, df['day'])))[-5:]}")
            print("   files:", sorted(set(df["file_name"]))[:40])
            print("   newest file per branch:", df.groupby(df["storeid"].map(norm_code))["day"].max().astype(str).to_dict())
        except Exception as exc:  # noqa: BLE001
            print(f"  {key}: failed: {type(exc).__name__}: {exc}")


if __name__ == "__main__":
    main()
