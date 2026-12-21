# ANUA | New Zealand Market Expansion

A research-led commercial market development project assessing ANUA's existing New Zealand presence and identifying evidence-based opportunities to improve reach, channel performance, assortment, pricing and customer engagement.

## Project objective

ANUA is already visible across several New Zealand retail and e-commerce channels. This project therefore does **not** assume a greenfield market entry. It examines the current footprint and asks where the next stage of growth could come from.

The project combines:
- Market and import-flow research
- Retailer and channel mapping
- Competitor and price benchmarking
- Product assortment and hero-SKU analysis
- Consumer/category research
- Regulatory and operational readiness
- Commercial recommendations and a 90-day activation plan

## Why this project

The case study connects commercial analysis, retail operations, international market research and practical automation. It demonstrates how to turn public market signals into structured business recommendations.

This is independent portfolio research—not an official ANUA strategy or representation.

## Research principles

1. Separate verified facts from estimates and hypotheses.
2. Cite primary sources wherever possible.
3. Record source URLs and access dates in `sources/source_log.md`.
4. Treat retailer listings as evidence of availability, not proof of sales or market share.
5. Do not imply ANUA has approved, authorized or participated in this project.
6. Treat regulatory notes as research prompts, not legal advice.

## Workstreams

| Workstream | Key question | Deliverable |
|---|---|---|
| Market landscape | What does the NZ category and import context indicate? | Market overview and demand signals |
| Consumer & category | Which customer needs and purchase barriers matter? | Segment hypotheses and evidence |
| Competitor benchmark | How does ANUA compare on price, assortment and positioning? | SKU and channel comparison |
| Channel strategy | Where is ANUA present and where are the gaps? | Retail footprint and opportunity map |
| Commercial model | Which assortment and price points make sense? | Price architecture and scenario model |
| Readiness | What must be checked before products are imported or promoted? | Regulatory/operational checklist |
| Go-to-market | What should be tested first? | 90-day activation plan and KPIs |

## Repository structure

```
.
├── README.md
├── research/
│   ├── 01_market_landscape.md
│   ├── 02_consumer_and_category.md
│   ├── 03_competitor_benchmark.md
│   ├── 04_channel_prospecting.md
│   └── 05_regulatory_readiness.md
├── strategy/
│   ├── go_to_market_strategy.md
│   ├── 90_day_launch_plan.md
│   └── 09_localization_and_experiment_design.md
├── data/
│   ├── retailer_sku_snapshot.csv
│   ├── price_observations.csv
│   └── README.md
└── sources/
    └── source_log.md
```

## Current status

**Phase 1 — Market and channel baseline.** Initial desk research confirms visible ANUA listings across multiple NZ-facing retailers, including Sephora NZ and specialist K-beauty stores. A retailer page also describes W Cosmetics as the official NZ distributor; that claim should be independently confirmed before commercial reliance.

The next milestone is a SKU-level price and assortment benchmark, followed by competitor mapping and a prioritized growth opportunity assessment.

## Disclaimer

Independent educational and portfolio research. ANUA, its trademarks and product names belong to their respective owners. No affiliation, endorsement or authorization is claimed.


## Latest strategy work
- `strategy/10_nz_shopper_insight_conversion_strategy.md` — NZ shopper insight, guided discovery, retailer activation and measurement plan.
- `data/consumer_signal_evidence.csv` — traceable evidence table with confidence and limitations.


## Commercial workstreams
- **Shopper & Product Insights for Account Growth** — translate product reviews and shopper signals into retailer actions, product education and measurable conversion opportunities. See `strategy/13_shopper_product_insights_for_account_growth.md`.
- **Account Development & Channel Expansion** — identify incremental retailer opportunities, assess route-to-market constraints and prioritise account pilots.
- **Sales Performance & Forecasting** — develop sell-out, availability, funnel and forecast analysis as partner data becomes available.

## How this project demonstrates the Global Account role
The project is organised around the job's commercial outputs: prospective account development, distributor-led retail expansion, market research, sales-data insight, purchase-funnel mapping, online asset optimisation, forecasting and sell-out tracking. Analytical methods (Python, SQL, statistics, NLP and visualisation) support these outcomes rather than becoming the headline.

- **New Zealand Channel Landscape & Account Growth** — channel roles, account-specific growth hypotheses, diligence questions and a proposed 90-day pilot. See `strategy/14_nz_channel_landscape_account_growth.md`.
- **Visual Storytelling System** — chart inventory, visual standards, decision diagrams and image-use policy. See `strategy/visual_storytelling_system.md`.

- **Sephora NZ Assortment & Shopper Signals** — public product-page rating/review footprint and merchandising placements translated into account questions and a proposed test. See `strategy/15_sephora_nz_assortment_shopper_signals.md`.
- **Visual assets** — original SVG chart and interpretation notes in `visuals/`.

- **K-Beauty Discovery to Retail Conversion** — translates qualitative NZ shopper signals into a two-layer discovery experience and a retailer-test proposal. See `strategy/16_kbeauty_discovery_to_retail_conversion.md` and `visuals/nz_kbeauty_discovery_to_conversion.svg`.



## Market intelligence visualisations (redesigned)

Run from the repository root:

```bash
python scripts/account_landscape.py
```

The script generates:
- `visuals/generated/nz_account_intelligence_dashboard.png` — four-panel executive dashboard: evidence donut, account-priority lollipop, channel/evidence stacked bars, and evidence-priority map.
- `visuals/generated/nz_anua_exact_sku_price_comparison.png` — retailer-level price lollipops, restricted to exact ANUA product and pack-size matches.
- `visuals/generated/nz_sephora_review_visibility.png` — price-rating bubble chart, with bubble size representing displayed review counts.
- `visuals/generated/nz_sephora_category_assortment.png` — stacked category assortment chart from captured product listings.

It also refreshes three CSV summaries in `outputs/`.

**Interpretation limits:** public listings do not prove store-wide ranging, sell-out, market share or distributor rights. Retailer review counts are visibility/engagement proxies, not sales. Captured product samples are not complete retailer assortments. Price comparisons exclude missing sizes and multi-size entry prices.

## Reproducible analysis

Run the competitive benchmark from the repository root:

```bash
python -m pip install pandas matplotlib
python scripts/competitive_benchmark.py
```

Generated outputs:
- `visuals/generated/brand_review_footprint.png`
- `visuals/generated/moisturizer_price_rating_map.png`
- `outputs/brand_summary.csv`

The charts are generated from `data/sephora_nz_competitive_snapshot.csv`. Review counts are descriptive public-page signals, not sales or market share. Product prices are not like-for-like unless pack size, unit price and promotion status are normalised.

## Final deliverable plan

The project will conclude with a concise three-page English commercial report:
1. **Market & Channel Opportunity** — NZ channel landscape, shopper/category signals and account prioritisation.
2. **ANUA Competitive Position** — assortment, price architecture, merchandising visibility and evidence-backed charts.
3. **Account Growth Proposal** — priority account plays, 90-day pilot, KPI scorecard, data request and execution risks.

Korean explanations will be retained in the working research notes where they clarify analytical reasoning. The final PDF will remain English-first for a global sales audience.

- **NZ Account Landscape & Expansion Priorities** — distinguishes existing ANUA retail accounts from prospects, incorporates the Frostbland distributor route-to-market signal, and prioritises account diligence. See `strategy/18_nz_account_landscape_expansion_priorities.md`.
- **Reproducible account visualisation** — run `python scripts/account_landscape.py` to generate `visuals/generated/nz_account_landscape.png` and `outputs/nz_account_landscape_summary.csv`.

- **Account Intelligence Matrix** — replaces equal-length categorical bars with a decision-oriented matrix showing channel, evidence status, research priority and next commercial action. Regenerate with `python scripts/account_landscape.py`.
