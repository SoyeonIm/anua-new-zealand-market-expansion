#!/usr/bin/env python3
"""Exact-SKU descriptive analysis of NZ retailer price observations."""
from pathlib import Path
import csv
from collections import defaultdict
from statistics import median

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "data" / "nz_competitor_price_snapshot.csv"
OUTPUT = ROOT / "data" / "price_dispersion_summary.csv"

def main():
    groups = defaultdict(list)
    with SOURCE.open(newline="", encoding="utf-8-sig") as handle:
        for row in csv.DictReader(handle):
            try:
                price = float(row["price_nzd"])
            except (ValueError, TypeError):
                continue
            product, size = row["product"].strip().lower(), row["size"].strip().lower()
            if product and size:
                groups[(product, size)].append((row["retailer"], price, row["price_basis"]))
    results = []
    for (product, size), obs in sorted(groups.items()):
        if len({x[0] for x in obs}) < 2:
            continue
        prices = [x[1] for x in obs]
        low, high = min(prices), max(prices)
        results.append({
            "product": product, "size": size,
            "retailer_observations": len(obs),
            "unique_retailers": len({x[0] for x in obs}),
            "min_price_nzd": f"{low:.2f}",
            "median_price_nzd": f"{median(prices):.2f}",
            "max_price_nzd": f"{high:.2f}",
            "spread_nzd": f"{high-low:.2f}",
            "spread_pct_of_min": f"{(high-low)/low*100:.1f}",
            "price_basis_mix": "; ".join(f"{r}: {basis}" for r, _, basis in obs),
            "retailer_prices": "; ".join(f"{r}: NZD {p:.2f}" for r, p, _ in obs),
        })
    fields = ["product", "size", "retailer_observations", "unique_retailers",
              "min_price_nzd", "median_price_nzd", "max_price_nzd",
              "spread_nzd", "spread_pct_of_min", "price_basis_mix", "retailer_prices"]
    with OUTPUT.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(results)
    print(f"Comparable SKU groups: {len(results)}")
    print(f"Output: {OUTPUT.relative_to(ROOT)}")

if __name__ == "__main__":
    main()
