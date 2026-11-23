"""Price check for a candidate product. Deterministic math – the agent must
not do margin arithmetic in its head.

    python core/pricing.py --cost 4.20 --shipping 2.10 --price 24.99
    python core/pricing.py --cost 4.20 --shipping 2.10            # suggest a price

Fees default to Shopify Basic online card rate (2.9% + $0.30). Prints JSON.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import load_config  # noqa: E402


def evaluate(cost: float, shipping: float, price: float, fee_pct: float, fee_fixed: float) -> dict:
    fees = price * fee_pct / 100 + fee_fixed
    profit = price - cost - shipping - fees
    margin = profit / price * 100 if price else 0
    return {"price": round(price, 2), "total_cost": round(cost + shipping, 2), "fees": round(fees, 2),
            "profit": round(profit, 2), "margin_percent": round(margin, 1)}


def suggest(cost: float, shipping: float, min_margin: float, min_profit: float,
            fee_pct: float, fee_fixed: float) -> float:
    base = cost + shipping + fee_fixed
    by_margin = base / (1 - (min_margin + fee_pct) / 100) if min_margin + fee_pct < 100 else base * 10
    by_profit = (base + min_profit) / (1 - fee_pct / 100)
    raw = max(by_margin, by_profit)
    return math.ceil(raw) - 0.01  # charm price: 24.99


def main() -> None:
    store = load_config()["store"]
    ap = argparse.ArgumentParser()
    ap.add_argument("--cost", type=float, required=True, help="product price at supplier, USD")
    ap.add_argument("--shipping", type=float, required=True, help="shipping to US, USD")
    ap.add_argument("--price", type=float, help="planned store price, USD")
    ap.add_argument("--fee-pct", type=float, default=2.9)
    ap.add_argument("--fee-fixed", type=float, default=0.30)
    a = ap.parse_args()
    min_margin = float(store.get("min_margin_percent", 40))
    min_profit = float(store.get("min_profit_usd", 8))
    price = a.price or suggest(a.cost, a.shipping, min_margin, min_profit, a.fee_pct, a.fee_fixed)
    r = evaluate(a.cost, a.shipping, price, a.fee_pct, a.fee_fixed)
    r["suggested"] = a.price is None
    r["passes"] = r["margin_percent"] >= min_margin and r["profit"] >= min_profit
    r["rule"] = f"margin >= {min_margin}% and profit >= ${min_profit}"
    print(json.dumps(r, ensure_ascii=False))


if __name__ == "__main__":
    main()
