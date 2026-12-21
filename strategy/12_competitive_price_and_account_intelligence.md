# 12 — ANUA NZ Competitive Price & Retailer Intelligence

**Snapshot date:** 21 December 2026  
**Currency:** NZD  
**Dataset:** `data/nz_competitor_price_snapshot.csv`

## Executive summary

The observed NZ retail price environment is fragmented. The same ANUA product can appear at materially different displayed prices across specialist retailers. This creates a need to distinguish list price, sale price, entry price and retailer reference price before making any pricing recommendation.

### Strictly comparable examples

| Product | Retailer observations | Observed range | Interpretation |
|---|---|---:|---|
| ANUA Heartleaf Quercetinol Cleansing Foam 150ml | deiji $22.90; K-Beauty Shop $25.99; Da Beauty Fashion $32.00 | $22.90–$32.00 | NZ$9.10 spread; price dispersion is visible for the same named product and size |
| ANUA Azelaic Acid 10 Hyaluron Serum 30ml | Sihaa Skin $33.00 sale; Chemist Warehouse $34.99; W Cosmetics $46.00; Da Beauty Fashion $49.00 | $33.00–$49.00 | Sale and non-sale prices coexist; do not interpret as stable market price |
| COSRX Snail 96 Essence 100ml | Sihaa $25.00; deiji $29.90; Farmers $29.95; Adore Beauty $44.00 | $25.00–$44.00 | Broad retailer price dispersion; promotion, authenticity proposition, shipping and stock may differ |

These are captured listing prices, not transaction prices. The snapshot is not a longitudinal price index and does not show sales volume.

## 1. Key commercial insight: the shelf price is not the whole offer

For each retailer, shoppers evaluate more than displayed price:
- Delivery cost and speed.
- Local inventory and stock certainty.
- Returns and customer service.
- Retailer trust and authenticity assurance.
- Product education and reviews.
- Promotions and bundle value.

Therefore, a retailer selling at a higher displayed price may still convert if its service proposition, brand trust or discovery experience is stronger. This is a hypothesis to test with conversion and basket data.

## 2. Price dispersion and pricing strategy

For identical SKU observations, calculate:
- Minimum and maximum observed price.
- Median and interquartile range once more observations are collected.
- Price per 100ml or 100g only when unit and product form are comparable.
- Sale-vs-regular price separately.
- Frequency of discount and promotion depth over time.

Do not set ANUA's recommended retail price from the lowest observed seller. First determine distributor wholesale price, retailer gross margin, landed cost, GST treatment, promotional funding and channel pricing policy.

## 3. Competitive shelf observations

- Farmers lists 218 Korean skincare items, with Beauty of Joseon, COSRX, Medicube and SKIN1004 examples.
- Chemist Warehouse Ultra Beauty lists 306 K-Beauty results.
- Sephora displays ANUA alongside Aestura, LANEIGE, Biodance and other Korean skincare brands.
- Specialist ecommerce listings show a wider range of price points and often expose local stock and delivery propositions.

These catalogue counts are dynamic page observations, not category sales or market share.

## 4. Account prospecting: preliminary disposition

| Account | Current status | Recommended next action |
|---|---|---|
| Chemist Warehouse | Existing ANUA online listing | Investigate store-level range, supplier route, sell-through and replenishment; growth may be deeper distribution rather than new listing |
| Sephora | Existing ANUA online assortment | Investigate SKU productivity, review-to-conversion, promotions and physical-store range |
| W Cosmetics | Existing ANUA assortment; distributor claim requires contract clarification | Map account ownership and distribution rights before proposing incremental activity |
| Farmers | K-Beauty category observed; ANUA listing not established in this snapshot | Validate buyer access and whether an ANUA listing is commercially and contractually possible |
| Life Pharmacy | K-Beauty expansion mentioned in qualitative source; current ANUA range not verified | Verify category and supplier route before scoring |
| Specialist ecommerce | Multiple ANUA listings | Prioritise by incremental reach, customer quality, service and data-sharing capability |

No account should receive a numerical score until evidence for each criterion is collected. The scorecard template deliberately leaves scores blank rather than inventing data.

## 5. Next-stage data science plan

1. Collect repeated weekly price and stock snapshots for 8–12 weeks.
2. Standardise product names, sizes, GTIN/EAN and variant IDs.
3. Build a retailer-SKU-week panel.
4. Analyse price dispersion and promotion frequency.
5. Add review text with permitted collection methods and platform terms respected.
6. Run topic modelling / sentiment analysis only after sufficient review volume and language-quality checks.
7. Request sell-through, stock and promotion data from retailer/distributor partners to move from descriptive analysis to commercial effectiveness.

## 6. Methodology and limitations

- One-day public listing snapshot as of 21 Dec 2026.
- Prices are not adjusted for delivery, loyalty offers, bundles or checkout discounts.
- Some entries are sale prices; some are entry prices for multiple-size products.
- Similar product names do not guarantee identical formulation or GTIN.
- Retailer listings do not prove store-level availability.
- Review counts and ratings are not sales or representative consumer research.
- No market-share, sell-through or retailer margin data was obtained.

## Sources

S037–S045 in `sources/source_log.md`.
