"""Read the products already in the store – public, read-only, no login.

Every Shopify store serves /products.json publicly. Used so the product
hunter never suggests something the store already sells.

    python core/store_products.py            # print titles
    python core/store_products.py --json     # full list as JSON
"""
from __future__ import annotations

import argparse
import json
import os
import sys
import time
import urllib.request

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load_config  # noqa: E402


def fetch_all(domain: str) -> list[dict]:
    products, page = [], 1
    while page <= 20:
        url = f"https://{domain}/products.json?limit=250&page={page}"
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (store owner check)"})
        with urllib.request.urlopen(req, timeout=30) as r:
            batch = json.loads(r.read().decode("utf-8")).get("products", [])
        if not batch:
            break
        for p in batch:
            prices = [float(v.get("price") or 0) for v in p.get("variants", [])]
            products.append({
                "title": p.get("title"),
                "handle": p.get("handle"),
                "type": p.get("product_type"),
                "tags": p.get("tags"),
                "min_price": min(prices) if prices else None,
                "created_at": p.get("created_at"),
            })
        page += 1
        time.sleep(1)
    return products


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    items = fetch_all(load_config()["store"]["domain"])
    if a.json:
        print(json.dumps(items, ensure_ascii=False, indent=1))
    else:
        print(f"{len(items)} products in store")
        for p in items:
            print(f"- {p['title']} (${p['min_price']})")
