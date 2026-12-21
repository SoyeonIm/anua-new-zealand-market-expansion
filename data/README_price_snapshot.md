# NZ Price Snapshot Analysis

Run:

```bash
python src/analyse_nz_price_dispersion.py
```

The script groups only exact product-name and pack-size matches across multiple retailers. It reports observed minimum, median, maximum and price spread. It does not estimate optimal pricing, sales, market share or price elasticity.

Before treating two offers as commercially comparable, validate GTIN/EAN and formulation, price type (regular/sale/member/bundle/entry), stock status, delivery fees, capture date and promotion conditions.

Output: `data/price_dispersion_summary.csv`.
