#!/usr/bin/env python3
"""Descriptive analytics for dated ANUA NZ retailer snapshots."""
from pathlib import Path
import csv
from collections import defaultdict
from statistics import mean, median

ROOT = Path(__file__).resolve().parents[1]
INPUT = ROOT / "data" / "retailer_sku_snapshot.csv"
OUT = ROOT / "data" / "retailer_summary.csv"
MATCH_OUT = ROOT / "data" / "matched_sku_price_comparison.csv"

def num(v):
    try:
        return float(v) if v not in ("", None) else None
    except ValueError:
        return None

def main():
    with INPUT.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    by_retailer = defaultdict(list)
    for r in rows:
        by_retailer[r["retailer"]].append(r)

    summary = []
    for retailer, items in sorted(by_retailer.items()):
        prices = [num(x["displayed_price_nzd"]) for x in items]
        prices = [x for x in prices if x is not None]
        ratings = [(num(x["rating"]), num(x["review_count"])) for x in items]
        ratings = [(a, b) for a, b in ratings if a is not None and b is not None]
        weighted = sum(a*b for a, b in ratings) / sum(b for _, b in ratings) if ratings else None
        summary.append({
            "retailer": retailer,
            "listed_sku_observations": len(items),
            "mean_displayed_price_nzd": f"{mean(prices):.2f}" if prices else "",
            "median_displayed_price_nzd": f"{median(prices):.2f}" if prices else "",
            "min_displayed_price_nzd": f"{min(prices):.2f}" if prices else "",
            "max_displayed_price_nzd": f"{max(prices):.2f}" if prices else "",
            "reviewed_skus": len(ratings),
            "review_count_weighted_mean_rating": f"{weighted:.3f}" if weighted is not None else "",
        })
    with OUT.open("w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=list(summary[0]))
        w.writeheader()
        w.writerows(summary)

    # Strict match requires both identical product label and known pack size.
    matched = defaultdict(list)
    for r in rows:
        if r["size"].strip() and num(r["displayed_price_nzd"]) is not None:
            matched[(r["product"].strip().lower(), r["size"].strip().lower())].append(r)
    comparisons = []
    for (product, size), obs in matched.items():
        if len({x["retailer"] for x in obs}) < 2:
            continue
        prices = [num(x["displayed_price_nzd"]) for x in obs]
        comparisons.append({
            "product": product, "size": size, "retailer_count": len({x["retailer"] for x in obs}),
            "min_price_nzd": f"{min(prices):.2f}", "max_price_nzd": f"{max(prices):.2f}",
            "spread_nzd": f"{max(prices)-min(prices):.2f}",
            "observations": " | ".join(x["retailer"] + ": NZD " + f'{num(x["displayed_price_nzd"]):.2f}' for x in obs),
        })
    with MATCH_OUT.open("w", newline="", encoding="utf-8-sig") as f:
        fields = ["product", "size", "retailer_count", "min_price_nzd", "max_price_nzd", "spread_nzd", "observations"]
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(comparisons)
    print(f"Rows: {len(rows)} | Retailers: {len(by_retailer)} | Strict matched SKU groups: {len(comparisons)}")
    print(f"Wrote {OUT.relative_to(ROOT)} and {MATCH_OUT.relative_to(ROOT)}")

if __name__ == "__main__":
    main()
