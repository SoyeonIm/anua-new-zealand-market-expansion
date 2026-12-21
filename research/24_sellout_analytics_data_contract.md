# Sell-out Analytics — Data Contract & KPI Methodology

**Status:** model and intake template ready; no retailer sell-out dataset has been supplied.  
**Purpose:** convert partner weekly sales and stock extracts into an auditable account × SKU × store performance view.

## Important evidence boundary

The repository's public retailer listings, displayed prices, ratings and review counts are not sell-out data. The input template is intentionally empty. Do not populate it with estimates or use public listing counts as a sales proxy. Each loaded row must retain its source type and source reference.

## Required data grain

One row per **week × retailer × store/channel × SKU**. Keep a stable store ID and SKU ID. For online-only channels use a consistent channel ID such as ONLINE. Agree GST, returns and sales definitions with each partner before comparing accounts.

## Core KPIs

| KPI | Formula | Interpretation |
|---|---|---|
| Sell-out units | Sum of shopper units sold | Demand outcome |
| Net sell-out | Gross sales − discounts − returns value | Retail value after shopper discounts and returns |
| Average selling price | Net sell-out ÷ units sold | Realised shopper price |
| In-stock rate | In-stock days ÷ ranged days | Availability quality |
| In-stock store-weeks | Sum of in-stock days ÷ 7 | Exposure-adjusted denominator |
| Sales velocity | Units sold ÷ in-stock store-weeks | Comparable store productivity |
| Weeks of cover | Closing stock ÷ average weekly unit sales | Inventory risk; interpret cautiously for short history |
| Promotion unit share | Promo units ÷ total units | Reliance on promoted sales |
| Gross profit proxy | Net sell-out − units × unit cost | Only valid when unit_cost basis is agreed |
| Contribution after trade | Gross profit proxy − allocated trade spend | Not brand contribution unless costs/ownership are aligned |

## Data-quality controls

The Python model checks required columns, missing keys, duplicate weekly store-SKU records, numeric and non-negative values, promotion flags, in-stock days not exceeding ranged days, and net-sales reconciliation. It writes exceptions and stops KPI generation when validation fails.

Stock reconciliation should also be performed with the partner: opening stock + receipts − sales − returns/adjustments = closing stock. Returns may be signed differently by different retailer exports, so align the source convention before use.

## Outputs

Run:

```bash
python scripts/analyse_sellout.py --input data/sellout_template.csv
```

The script writes to `outputs/sellout/`:
- `account_sellout_summary.csv`
- `sku_sellout_summary.csv`
- `weekly_sellout_trend.csv`
- `availability_and_stock_flags.csv`
- `data_quality_exceptions.csv` when validation fails
- `run_summary.txt`

A header-only template validates the schema but does not produce commercial KPIs.

## How to use this in a JBP

1. Request 13 weeks and 52 weeks of history, weekly at store × SKU level.
2. Confirm SKU mapping, GST, returns, promo and cost definitions.
3. Load the partner file into the template schema and retain the original extract.
4. Resolve all data-quality exceptions before analysis.
5. Compare account and SKU velocity using in-stock store-weeks, not raw store counts.
6. Separate promo and non-promo weeks; do not infer incrementality without a baseline/control.
7. Agree a pilot and target only after baseline, margin and stock constraints are understood.

## Known limitations

- Weeks of cover uses average weekly units over the rows supplied; short or incomplete history can distort it.
- Gross profit proxy is only meaningful if unit cost represents the intended commercial party's cost.
- Trade spend must be allocated once only.
- This first model does not estimate causal promotion uplift, lost sales, forecast accuracy or statistical demand forecasts.
