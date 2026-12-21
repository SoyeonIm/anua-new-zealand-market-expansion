# 13 — Shopper & Product Insights for Account Growth

**Purpose:** Convert shopper feedback, product reviews and retail observations into account-level growth actions for ANUA in New Zealand.

## Why this name

“Customer Review Intelligence” sounds like a technical research function and can obscure the commercial purpose for a sales audience.

This workstream is named **Shopper & Product Insights for Account Growth**. It makes the output clear to a Global Account Manager:
- Understand what shoppers value and where they hesitate.
- Identify which product propositions deserve stronger retail support.
- Translate findings into retailer-specific actions.
- Define measures that can show whether those actions improve sell-out.

NLP, sentiment analysis and topic modelling are methods inside the workstream—not the headline.

## Role-fit: map the job description to project evidence

| Global Account role requirement | Project evidence to build | Sales-team output |
|---|---|---|
| Develop prospective accounts | Account master, channel map, buyer/contact research, opportunity scorecard | Prioritised target-account list |
| Expand local retail through distributors | Distributor/channel relationship map and rights diligence | Account route-to-market recommendation |
| Conduct market research | Market sizing proxies, competitor assortment, price and promotion observations | Country/channel opportunity brief |
| Analyse sales data | Retailer-SKU-week dataset, sell-out and availability analysis when partner data is available | SKU/account performance review |
| Derive insights | Review themes, product attributes, price dispersion, customer journey friction | Commercial insight with evidence and limitations |
| Build purchase funnel maps | Awareness/discovery/PDP/cart/purchase/repeat framework | Funnel diagnosis and test plan |
| Optimise online brand sites/assets | Product-page content audit and localization experiment | Specific asset and UX recommendations |
| Forecast and track sell-out | Baseline/seasonality/promotion/stock-aware forecasting | Account forecast and variance commentary |

## 1. Business questions before methods

The analysis must answer practical sales questions:

1. Which product benefits and attributes are shoppers repeatedly mentioning?
2. What concerns prevent trial or repeat purchase?
3. Which ANUA hero products have the clearest role in the NZ assortment?
4. Which competitor products are winning the same shopper need?
5. Which retailer is best positioned to reach a customer segment not well served today?
6. What can the account team ask a retail partner to change next month?
7. What KPI would prove that the recommendation worked?

## 2. Proposed analysis modules and visual outputs

### A. Shopper voice and product experience
Methods: review cleaning, language detection, sentiment classification, topic clustering, aspect-based sentiment.

Visuals:
- Review volume by brand/product over time (only where timestamps exist).
- Aspect-sentiment heatmap: texture, hydration, irritation, packaging, value, usability.
- Topic share by product and brand.
- Positive/negative issue matrix with representative short paraphrased themes.
- Rating distribution and review recency.

Commercial action: improve product education, clarify product fit, identify recurring objections and support staff training.

### B. Product and assortment performance proxies
Methods: SKU normalization, price-per-unit normalization, assortment gap analysis, review-to-assortment mapping.

Visuals:
- Price-positioning scatter: normalized price vs rating/review volume (clearly labelled as proxy, not sales).
- SKU assortment matrix by retailer.
- Hero-SKU coverage heatmap.
- Promotion and stock-status timeline from repeated snapshots.

Commercial action: propose a focused hero assortment, identify duplicate/weakly differentiated listings and improve availability.

### C. Channel and account opportunity
Methods: evidence-weighted account scoring, channel overlap, whitespace analysis, sensitivity analysis.

Visuals:
- Account opportunity quadrant: incremental reach vs execution readiness.
- Channel coverage map by retailer and customer proposition.
- Weighted score decomposition by account.
- Scenario tornado chart showing which assumptions change account priority.

Commercial action: prioritise accounts and define the route-to-market and first pilot.

### D. Purchase journey and conversion
Methods: funnel decomposition, cohort analysis, A/B test design, path analysis where event data exists.

Visuals:
- Funnel conversion chart.
- Stage-by-stage drop-off.
- New vs returning customer cohort curves.
- Experiment lift with confidence intervals.

Commercial action: improve product-page assets, navigation, review visibility and campaign-to-product continuity.

### E. Sell-out and forecasting
Methods: time-series decomposition, baseline forecast, promotion/stockout adjustments, forecast error tracking.

Visuals:
- Actual vs forecast line chart with prediction intervals.
- SKU/store heatmap.
- Sell-out vs in-stock rate.
- Promotion uplift and post-promotion baseline comparison.

Commercial action: account forecast, replenishment recommendations and variance explanations.

## 3. Data standards and evidence discipline

Each observation must include:
- Source URL and capture date.
- Retailer, brand, exact product name and pack size.
- GTIN/EAN or retailer SKU where available.
- Regular price, sale price and price basis separately.
- Rating, review count and review date where available.
- Stock status and delivery context.
- Evidence type: observed / inferred / proposed.
- Confidence and known limitations.

Do not treat:
- Review count as units sold.
- Rating as customer satisfaction for the whole market.
- Public price as realized transaction price.
- Assortment count as market share.
- Sentiment from a small or self-selected sample as representative population sentiment.
- Stockout as zero demand.

## 4. Visual storytelling standard

Every chart in the final portfolio should have:
1. A takeaway headline, not just a chart title.
2. A clear metric definition and unit.
3. A visible time window and source.
4. Sample size or coverage note.
5. A short “So what?” interpretation.
6. A concrete commercial action.
7. A limitation where relevant.

Recommended chart sequence for a sales leader:
1. Executive opportunity summary.
2. NZ channel landscape.
3. Account opportunity matrix.
4. ANUA and competitor price positioning.
5. Shopper needs and friction themes.
6. Hero-SKU / retailer assortment matrix.
7. Purchase funnel and experiment opportunity.
8. 90-day account action plan.

Avoid decorative charts. Use the chart type that best answers the business question:
- Bar charts for comparisons and rankings.
- Line charts for trends over time.
- Heatmaps for product/channel matrices.
- Scatter plots for price-positioning and account trade-offs.
- Waterfalls for revenue bridge once actual sales data exists.
- Funnel charts for conversion stages.
- Tornado charts for scenario sensitivity.

## 5. Initial hypotheses to test

- H1: Plain-English, concern-led product navigation improves product discovery among K-beauty newcomers.
- H2: Detailed ingredient information remains important for high-intent shoppers, but should be layered below a simple product-role explanation.
- H3: Retailers with staff-led discovery may be useful for introducing unfamiliar ANUA products.
- H4: Review themes can identify product questions and objections that should be addressed in retailer product pages and staff education.
- H5: Distribution growth should be prioritised by incremental reach and sell-out potential, not the number of additional listings alone.

These hypotheses must be tested with sufficiently large and relevant samples or partner data before being presented as findings.

## 6. Research execution gates

**Gate 1 — Data feasibility:** identify publicly accessible reviews and product metadata with compliant collection methods.

**Gate 2 — Data quality:** deduplicate, normalize product/variant names, detect language and remove unusable records.

**Gate 3 — Exploratory analysis:** show sample coverage, distributions, missingness and outliers before modelling.

**Gate 4 — Insight validation:** manually review representative examples and test whether themes are stable across products/retailers.

**Gate 5 — Commercial translation:** connect each insight to an account action, KPI, owner and test window.

## 7. What a sales leader should conclude

The project should demonstrate that the candidate can move through the complete commercial loop:

**Market signal → shopper need → product/retailer opportunity → account action → KPI → learning and next action.**

Technical sophistication matters only when it improves the quality or speed of a commercial decision.
