# ANUA | New Zealand Market Intelligence

A commercial assessment of ANUA's New Zealand retail presence, competitive position and account growth opportunities.

## Overview

ANUA is already listed across several New Zealand-facing retail channels. This analysis focuses on the next stage of market development: improving existing account performance, understanding channel roles, reviewing price and assortment positioning, and identifying opportunities for incremental reach.

## Commercial growth strategy

The [New Zealand Growth Plan](growth-plan.html) translates competitor operating models into account-specific plays, a hero-SKU scorecard, a controlled retail pilot and a partner data request. Supporting research is in [Competitor Growth Playbooks](research/competitor_growth_playbooks.md), with a structured comparison in [competitor_playbook_benchmark.csv](data/competitor_playbook_benchmark.csv).

## Latest commercial intelligence

- [NZ Pricing Intelligence](pricing-intelligence.html) — dated retail price, promotion and assortment comparison.\n- [NZ K-Beauty Pricing & Retailer Benchmark](research/23_nz_kbeauty_pricing_retailer_benchmark.md) — methodology, account implications and data request.\n- [Price observations CSV](data/nz_kbeauty_price_observations.csv) and [channel economics dictionary](data/channel_economics_model_dictionary.csv).

## Analysis areas

- **Market and channel landscape** — retailer footprint, channel roles and account coverage.
- **Account intelligence** — public evidence of ANUA listings, account priorities and commercial validation questions.
- **Competitive benchmarking** — product assortment, displayed pricing, ratings and review visibility.
- **Shopper and category insights** — product discovery, category navigation and customer engagement signals.
- **Commercial planning** — account actions, performance measures and a 90-day activation roadmap.
- **Market readiness** — distribution, import and cosmetics compliance considerations.

## Account development

The [NZ Account Development plan](account-development.html) sets account priorities, distributor-route diligence, retailer data requirements and the next commercial actions.

## Sales and inventory planning

- [Sell-out performance](sellout-performance.html) — partner sales KPI definitions and validated analysis.
- [SKU replenishment](replenishment.html) — demand run-rate, lead-time cover and suggested order calculation.

## Sell-out analytics

The [Sell-out Performance model](sellout-performance.html) defines the partner data grain, KPI formulas, validation rules and reusable Python analysis. The intake template is intentionally blank until partner data is supplied; public listing and review signals are not treated as sales.

## Interactive dashboard

The [New Zealand Market Intelligence dashboard](index.html) brings the account, pricing and Sephora assortment analysis into one responsive view.

It includes:
- Account evidence register with priority and status filters.
- Like-for-like retail price comparisons and NZD/100ml unit-price view.
- Sephora NZ product price, rating and review visibility.
- Captured assortment by product category.
- Verified channel-location map and source-linked opportunity register.
- Joint business plan KPI scorecard and 90-day action plan.

The dashboard uses a restrained, editorial commercial-report layout: flat tables, compact KPI strips and charts with limited explanatory copy.

### Run locally

From the repository root:

```bash
python -m http.server 8000
```

Open `http://localhost:8000` in a browser. A local web server is required because the dashboard loads its CSV data files using browser fetch requests.

## Repository structure

```
.
├── index.html
├── data/
├── research/
├── strategy/
├── sources/
├── scripts/
├── outputs/
└── visuals/
```

## Research approach

Public retailer pages, company announcements, trade statistics and category commentary are recorded in `sources/source_log.md`. Observations are dated and separated from commercial hypotheses.

Retail listings indicate online availability, not confirmed store-level distribution or sell-through. Displayed ratings and review counts are engagement signals, not sales measures. Price comparisons are limited to comparable products and pack sizes where the captured data supports a like-for-like view.

Commercial recommendations that depend on retailer performance data are presented as validation questions until SKU-level sales, stock, traffic, conversion, promotion and margin data are available.

## Dashboard publication

To publish the dashboard with GitHub Pages, open **Settings → Pages**, select **GitHub Actions** as the build and deployment source, and save. The site will be available at:

`https://soyeonim.github.io/anua-new-zealand-market-expansion/`
