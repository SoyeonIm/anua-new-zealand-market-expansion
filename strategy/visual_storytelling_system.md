# Visual Storytelling System — ANUA New Zealand Market Expansion

The project uses visual evidence to make commercial decisions easier. Visuals are not decoration: each should answer a buyer, account manager or market lead's question.

## Visual design principles

- Lead with the commercial takeaway as the chart headline.
- Use ANUA's restrained botanical visual language as an accent, while keeping charts clean and analytical.
- Use consistent NZD currency, date formats, product naming and channel labels.
- Label evidence status: observed, estimated, hypothesis or proposed.
- Show source, capture date, sample size and caveats on every chart.
- Never use a visual to imply sales, market share or conversion when those data are unavailable.
- Prefer one clear chart over a crowded dashboard.

## Portfolio visual inventory

| ID | Visual | Business question | Chart form | Required data |
|---|---|---|---|---|
| V01 | New Zealand channel landscape | Where can ANUA reach shoppers today? | Channel map / ecosystem diagram | Retailers, channel type, geography, current ANUA listing |
| V02 | Account opportunity matrix | Which accounts deserve attention first? | Bubble scatter | Incremental reach, fit, readiness, evidence confidence |
| V03 | Competitor price positioning | Where does ANUA sit on price? | Dot plot / range plot | Exact SKU, size, price basis, retailer, date |
| V04 | Retail assortment heatmap | Which brands and hero SKUs appear in each account? | Heatmap | Retailer × normalized SKU |
| V05 | Shopper needs map | What do shoppers value or complain about? | Aspect sentiment heatmap | Reviews, product, aspect, sentiment, sample size |
| V06 | Product consideration map | Which product propositions address which needs? | Need-to-product matrix | Product claims, verified ingredients, review themes |
| V07 | Localisation comparison | How does product communication differ by market? | Side-by-side annotated page audit | NZ/US/KR product pages and coded content features |
| V08 | Purchase journey | Where does the journey lose shoppers? | Funnel | Impressions, PDP views, add-to-cart, checkout, orders |
| V09 | Sales and availability | Is weak sell-out caused by demand or availability? | Dual-axis time series / small multiples | Sell-out, in-stock rate, price, promotion |
| V10 | Account growth plan | What should happen in the first 90 days? | Roadmap / swimlane | Account action, owner, KPI, timing, dependency |

## V01 — Commercial growth logic

```mermaid
flowchart LR
    A[Market & channel signals] --> B[Shopper needs]
    B --> C[Product and assortment fit]
    C --> D[Retail account opportunity]
    D --> E[Commercial action]
    E --> F[KPI and sell-out tracking]
    F --> G[Learning and next action]
    G --> A
```

## V02 — Account prioritisation logic

```mermaid
flowchart TD
    A[Potential account] --> B{ANUA already listed?}
    B -->|Yes| C[Assess ranging, availability and sell-out]
    B -->|No| D[Assess buyer access and route to market]
    C --> E[Estimate incremental reach]
    D --> E
    E --> F[Assess operational readiness]
    F --> G[Check rights, margin and supply constraints]
    G --> H[Prioritise pilot or nurture]
```

## V03 — Shopper insight to sales action

```mermaid
flowchart LR
    A[Review and search signals] --> B[Clean and classify]
    B --> C[Identify recurring need or objection]
    C --> D[Validate against product facts]
    D --> E[Translate to retailer asset or staff education]
    E --> F[Define conversion / sell-out KPI]
    F --> G[Measure and iterate]
```

## V04 — Localisation audit

```mermaid
flowchart TB
    A[Same product and proof points] --> B[Market-specific customer context]
    B --> C[Message hierarchy]
    C --> D[Visual and UX treatment]
    D --> E[Retailer product page / campaign]
    E --> F[Engagement and conversion measurement]
```

## Chart implementation standards

### Price range plot
- One row per exact normalized SKU.
- Dot for each retailer's observed price.
- Distinguish regular, sale and entry prices with separate markers.
- Do not compare different pack sizes without unit normalization.
- Include capture date and stock status.

### Account opportunity bubble plot
- X-axis: incremental reach potential (1–5).
- Y-axis: execution readiness (1–5).
- Bubble size: evidence-backed addressable channel footprint, only if comparable.
- Bubble opacity or outline: evidence confidence.
- Scores remain blank until evidence is collected; no false precision.

### Shopper aspect heatmap
- Rows: product aspects (hydration, texture, irritation, packaging, value, usability).
- Columns: products or brands.
- Cell: share of coded review mentions with positive/negative/neutral sentiment.
- Always show denominator and review coverage.
- Suppress cells below a minimum sample threshold.

### Funnel chart
- Stages: qualified product-page visits → add-to-cart → checkout started → purchase.
- Show both stage conversion and cumulative conversion.
- Segment by traffic source, campaign and new/returning customer where available.
- Never substitute likes, impressions or review count for purchase events.

## Image and media policy

Use:
1. Original charts generated from project data.
2. Mermaid diagrams for process and decision logic.
3. Licensed or official product/retailer images only where usage rights permit.
4. Small annotated screenshots for localization audits, with source URL and capture date.
5. A restrained number of product/lifestyle images to establish context.

Do not use AI-generated product packshots as if they were authentic ANUA products. Do not use unlicensed retailer screenshots as commercial evidence. For public portfolio publication, prefer links, original diagrams and properly attributed/permission-cleared imagery.

## Build order

1. Generate V01 channel landscape from verified retailer/account evidence.
2. Generate V03 price range plot from the current NZ snapshot.
3. Generate V04 assortment heatmap after SKU normalization.
4. Generate V02 account opportunity matrix after evidence scoring.
5. Generate V05 shopper needs heatmap only after compliant review collection.
6. Add V07 localization audit using official pages and annotated observations.
7. Add V08/V09 only after funnel and sell-out data access is established.
