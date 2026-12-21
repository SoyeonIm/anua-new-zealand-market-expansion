# ANUA | New Zealand Market Intelligence

A commercial assessment of ANUA's New Zealand retail presence, competitive position and account growth opportunities.

## Overview

ANUA is already listed across several New Zealand-facing retail channels. This analysis focuses on the next stage of market development: improving existing account performance, understanding channel roles, reviewing price and assortment positioning, and identifying opportunities for incremental reach.

## Analysis areas

- **Market and channel landscape** — retailer footprint, channel roles and account coverage.
- **Account intelligence** — public evidence of ANUA listings, account priorities and commercial validation questions.
- **Competitive benchmarking** — product assortment, displayed pricing, ratings and review visibility.
- **Shopper and category insights** — product discovery, category navigation and customer engagement signals.
- **Commercial planning** — account actions, performance measures and a 90-day activation roadmap.
- **Market readiness** — distribution, import and cosmetics compliance considerations.

## Interactive dashboard

The [New Zealand Market Intelligence dashboard](index.html) brings the account, pricing and Sephora assortment analysis into one responsive view.

It includes:
- Account evidence and research-priority filters.
- Like-for-like ANUA price comparisons by product and pack size.
- Sephora NZ product price, rating and review visibility.
- Captured assortment by product category.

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
