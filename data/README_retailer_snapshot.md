# Retailer SKU Snapshot

`retailer_sku_snapshot.csv` is a dated cross-retailer observation table.

- `displayed_price_nzd`: current page price.
- `reference_price_nzd`: retailer comparison price, not assumed historical price.
- `rating` and `review_count`: retailer review signals, not sales or market share.
- Leave `size` blank when the capture does not establish pack size.
- `source_id` links to the source register.

Run `python src/analyse_retailer_snapshot.py`.

Outputs: `retailer_summary.csv` and `matched_sku_price_comparison.csv`.

Interpretation safeguards: never infer sales from review counts, willingness to pay from listed prices, or retailer performance from a one-day snapshot. Strict price comparison requires confirmed SKU and size identity.
