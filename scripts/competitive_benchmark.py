"""Reproducible descriptive analysis for the ANUA New Zealand market project.

Run from repository root:
    python scripts/competitive_benchmark.py

Outputs:
    visuals/generated/brand_review_footprint.png
    visuals/generated/moisturizer_price_rating_map.png
    outputs/brand_summary.csv

Important: public retailer review counts are visibility/engagement proxies, not sales.
Prices are retailer-listed NZD prices captured on the snapshot date. Products are not
matched by size, formula or positioning; price comparisons are contextual only.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "sephora_nz_competitive_snapshot.csv"
OUT_VIS = ROOT / "visuals" / "generated"
OUT_DATA = ROOT / "outputs"
OUT_VIS.mkdir(parents=True, exist_ok=True)
OUT_DATA.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA)
required = {"brand", "product", "category", "price_nzd", "rating", "review_count"}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {sorted(missing)}")
if df[list(required)].isna().any().any():
    raise ValueError("Required fields contain missing values.")
if not df["rating"].between(0, 5).all():
    raise ValueError("Ratings must be between 0 and 5.")
if (df[["price_nzd", "review_count"]] < 0).any().any():
    raise ValueError("Price and review count must be non-negative.")

summary = (df.groupby("brand", as_index=False)
           .agg(listed_products=("product", "count"),
                mean_displayed_rating=("rating", "mean"),
                summed_visible_reviews=("review_count", "sum"),
                median_listed_price_nzd=("price_nzd", "median")))
summary.to_csv(OUT_DATA / "brand_summary.csv", index=False, float_format="%.2f")

# Chart 1: visible review footprint. This is not a sales ranking.
brand_reviews = (df.groupby("brand")["review_count"].sum()
                 .sort_values(ascending=True))
fig, ax = plt.subplots(figsize=(10, 6))
brand_reviews.plot(kind="barh", ax=ax)
ax.set_title("Visible Review Footprint by Brand")
ax.set_xlabel("Sum of displayed product review counts")
ax.set_ylabel("")
ax.grid(axis="x", alpha=0.25)
for container in ax.containers:
    ax.bar_label(container, padding=4, fmt="%.0f")
fig.text(0.01, 0.01,
         "Sephora NZ public product pages · 21 Dec 2026 · not sales or market share",
         fontsize=8)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(OUT_VIS / "brand_review_footprint.png", dpi=220, bbox_inches="tight")
plt.close(fig)

# Chart 2: contextual moisturizer price-rating map.
moist = df[df["category"].eq("Moisturizer")].copy()
fig, ax = plt.subplots(figsize=(10, 6))
for brand, group in moist.groupby("brand"):
    ax.scatter(group["price_nzd"], group["rating"],
               s=group["review_count"].clip(lower=10) * 0.7,
               alpha=0.75, label=brand)
    for _, row in group.iterrows():
        ax.annotate(brand, (row["price_nzd"], row["rating"]),
                    xytext=(5, 5), textcoords="offset points", fontsize=8)
ax.set_title("Moisturizer Price & Displayed Rating — Contextual Benchmark")
ax.set_xlabel("Listed price (NZD; pack sizes/formulas not standardised)")
ax.set_ylabel("Displayed retailer rating (out of 5)")
ax.set_ylim(3.8, 5.05)
ax.grid(alpha=0.25)
ax.legend(title="Brand")
fig.text(0.01, 0.01,
         "Sephora NZ public listings · 21 Dec 2026 · not like-for-like price comparison",
         fontsize=8)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(OUT_VIS / "moisturizer_price_rating_map.png", dpi=220, bbox_inches="tight")
plt.close(fig)

print(f"Loaded {len(df)} product listings across {df['brand'].nunique()} brands.")
print(f"Saved charts to {OUT_VIS.relative_to(ROOT)} and summary to {OUT_DATA.relative_to(ROOT)}.")
