# Promotion effectiveness

## Objective
Measure whether a promotion generated incremental contribution, not simply higher promotional-week sales.

## Comparison
For each retailer × store × SKU promotion week, compare against the latest four non-promotional weeks for the same combination. Require all four observations and normalise unit velocity by in-stock days.

- Baseline daily units = average of prior weekly units ÷ in-stock days.
- Expected promotional units = baseline daily units × promotional-week in-stock days.
- Baseline ASP = prior four-week net sales ÷ prior four-week units.
- Incremental units = actual units − expected units.
- Incremental sales = actual net sales − expected units × baseline ASP.
- Actual gross profit = actual net sales − actual units × unit cost.
- Baseline gross profit = expected units × prior four-week gross profit per unit.
- Incremental contribution = actual gross profit − baseline gross profit − trade spend.
- Trade-spend ROI = incremental contribution ÷ trade spend, where spend is positive.

## Interpretation
This is a transparent run-rate comparison, not a causal estimate. It does not control for seasonality, competitor activity, cannibalisation, halo effects, distribution changes or price changes outside the promotion. Require four valid non-promotional weeks; do not silently substitute missing data. Compare multiple promotion cycles before making a scale decision.

## Required data
Weekly retailer, store and SKU sales; net sales excluding GST; unit cost; in-stock days; promotion flag; trade spend; and source reference. Include zero-sales weeks. Use consistent currency, cost basis and week definitions.
