# SKU Replenishment Plan

## Decision

Use a transparent weighted run-rate to flag potential replenishment needs by retailer, store and SKU. This is an operational baseline, not a seasonal forecast.

## Method

- Require 13 consecutive weeks of data, including zero-sales weeks.
- Recent run-rate = average weekly units over the latest 4 weeks.
- Baseline run-rate = average weekly units over 13 weeks.
- Weighted weekly demand = 60% recent run-rate + 40% 13-week run-rate.
- Lead-time demand = weighted weekly demand × lead-time days ÷ 7.
- Safety stock = weighted weekly demand × safety-stock days ÷ 7.
- Available stock = latest closing stock + open purchase-order units.
- Suggested order = max(0, lead-time demand + safety stock − available stock), rounded up to pack size and minimum order quantity.

## Guardrails

The 60/40 weighting is a planning assumption, not a statistically optimised model. Confirm lead time, safety-stock policy, MOQ, pack size and open-PO arrival timing with the supply partner. Do not use for seasonal peaks, launches or promotion spikes without a separate adjustment. Validate the output with the account owner before placing orders.

## Run

```bash
python scripts/replenishment_planner.py --input data/replenishment_inputs_template.csv
```

Output: `outputs/replenishment/sku_replenishment_plan.csv`.

No order recommendations are generated from public listing data. The input template is empty until partner stock and sell-out data are available.
