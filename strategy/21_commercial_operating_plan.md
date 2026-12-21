# 21 — ANUA New Zealand Commercial Operating Plan

**Planning basis:** public evidence captured 21 December 2026  
**Status:** working plan; partner data and commercial terms not yet supplied.

## Executive decision

Do not pursue broad distribution expansion before understanding the productivity of the current account base. Run two workstreams in parallel:

1. Establish the current route-to-market, distributor responsibilities and account ownership.
2. Obtain retailer-level sell-out, stock, store coverage, price and margin data for the three highest-priority accounts.

Only progress new channels when account ownership, landed economics, supply readiness and compliance are clear.

## 1. Strategic priorities

| Priority | Strategic choice | Why it matters | Proof required |
|---|---|---|---|
| 1 | Improve existing account productivity | ANUA already has publicly visible listings across major retail channels | 13/52-week SKU sell-out, stock, distribution and conversion |
| 2 | Clarify route-to-market | Public statements create ambiguity around distributor and retailer roles | Written territory, exclusivity, supply and account ownership confirmation |
| 3 | Strengthen hero-SKU economics | Public review and price signals help identify products for investigation, not sales winners | SKU sell-out, gross margin, repeat, promotion and availability |
| 4 | Selective channel expansion | Travel retail and specialist retail may add reach, but each channel has different economics | Buyer access, channel fit, landed margin, logistics and sell-through plan |

## 2. Account-level plan

### Tier 1 — productivity and scale

**Chemist Warehouse NZ / Ultra Beauty**
- Confirm which of the 24 Ultra Beauty co-located stores carry ANUA; do not infer ANUA store coverage from the group store count.
- Request weekly SKU sales, store-level stock, ranging, returns, promotion and online conversion.
- Identify out-of-stock and low-productivity stores before proposing more ranging.

**Farmers NZ**
- Confirm live ANUA SKU count, store availability, category navigation and product-page traffic.
- Test a need-state merchandising or education intervention only after obtaining a conversion baseline.
- Review promotion funding and net price by SKU.

**Sephora NZ**
- Request PDP sessions, search visibility, conversion, rating/review trajectory, stock and promotion data.
- Review hero-SKU visibility and assortment depth.
- Treat ratings and reviews as engagement signals, not sales proxies.

### Tier 2 — specialist retail execution

**W Cosmetics NZ and K-Beauty Shop NZ**
- Confirm active SKU range, supply source, store coverage, buyer and account owner.
- Review stock turn, price consistency and role in the distributor's channel strategy.
- Avoid overlapping or conflicting account outreach until ownership is resolved.

### Tier 3 — prospective accounts

**HIKOCO and independent specialist retail**
- Validate current ANUA presence before treating an account as whitespace.
- Qualify buyer access, customer overlap, economics and distribution readiness.
- Use a standard account qualification scorecard; do not rank by store count alone.

### Travel retail — separate channel case

Auckland Airport publicly named ANUA among brands confirmed for its expanded duty-free beauty offer. This is an announced range signal, not evidence of current live SKUs or sales.

Validate:
- Live assortment, SKU and pack formats.
- Buyer and account ownership (Lagardère / distributor).
- Supply path, replenishment, stock availability and commercial terms.
- Traveller mix, basket economics, gifting potential and promotional calendar.

## 3. Distributor and account governance

Before new outreach, create a signed-off responsibility matrix covering:
- Brand owner: brand positioning, global product claims, launch calendar, hero-SKU strategy and investment guardrails.
- Distributor: import and local compliance coordination, account coverage, inventory, replenishment, local execution and reporting.
- Retailer: ranging, merchandising, store and digital execution, shopper data and sell-out reporting.

The current public source log includes a Frostbland distributor announcement and a W Cosmetics page using an “official distributor” description. These statements should be reconciled directly with the relevant legal entities. Do not infer exclusivity or assume one statement supersedes the other.

## 4. Joint business plan — KPI dictionary

| KPI | Definition / formula | Required grain | Frequency |
|---|---|---|---|
| Numeric distribution | Stores carrying ANUA ÷ stores in agreed universe | Account × SKU × store | Monthly |
| Weighted distribution | Category sales in stores carrying ANUA ÷ category sales in universe | Account × SKU × store | Monthly / quarterly |
| Sell-out units | Units sold to end customers | Account × SKU × week | Weekly |
| Net sell-out sales | Retail sales net of discounts and returns, per retailer definition | Account × SKU × week | Weekly |
| Average selling price | Net sell-out sales ÷ sell-out units | Account × SKU × week | Weekly |
| In-stock rate | Store-SKU days in stock ÷ ranged store-SKU days | Account × SKU × store × day | Weekly |
| Weeks of cover | On-hand units ÷ average weekly unit sales | Account × SKU × store | Weekly |
| Promotion share | Promo units ÷ total units | Account × SKU × week | Monthly |
| PDP conversion | Purchases ÷ PDP sessions | Account × SKU × week | Monthly |
| Gross margin | Net sales less COGS, divided by net sales | Account × SKU × month | Monthly |
| Contribution after trade spend | Gross profit less agreed trade and marketing investment | Account × SKU × month | Monthly / quarterly |

Metric definitions must be aligned with each partner's reporting logic before comparing accounts.

## 5. 90-day execution plan

| Timing | Deliverable | Decision gate |
|---|---|---|
| Days 1–15 | Confirm distributor territory, legal entity, exclusivity, supply route and account ownership | No conflicting outreach or account commitments |
| Days 1–30 | Secure 13/52-week sell-out, stock, ranging, promotion and digital data from Tier 1 accounts | Establish trusted baseline |
| Days 15–45 | Build SKU-level price, margin and availability review; select one account-specific test | Approve only tests with measurable baseline |
| Days 30–60 | Qualify travel retail and specialist prospects using buyer, economics, compliance and supply criteria | Go / no-go for each opportunity |
| Days 60–90 | Review test results and account contribution | Scale, optimise or pause by account and SKU |

## 6. Data request pack for retailer / distributor

Request a consistent file with:
- Week ending date, account, store ID, SKU ID, EAN, product name and pack size.
- Opening stock, receipts, transfers, closing stock, stock-out days and returns.
- Units sold, gross sales, discounts, net sales and tax treatment.
- Regular price, promotional price, promotion mechanic and funding split.
- Store ranged flag, online availability, PDP sessions and conversion where available.
- Wholesale price, landed cost, retailer margin and trade investment (restricted commercial file).

Use a 13-week view for recent trading and a 52-week view for seasonality. Where a full year is unavailable, explicitly label the limitation.

## 7. Evidence and decision discipline

- Public listings show a retailer's online presence, not store distribution or sell-through.
- Review counts and ratings show visible shopper engagement, not units sold or market share.
- Retailer price snapshots may mix regular, sale and entry prices; pack size and price basis must match.
- Customs HS 330499 data is a broad cosmetics-preparations proxy, not a pure skincare market-size measure and not ANUA revenue.
- No sales targets, market shares, margin rates or forecast values should be invented without a defensible baseline.

## Sources

The source register and access dates are maintained in `sources/source_log.md`. Key primary sources include retailer-owned ANUA pages, Chemist Warehouse / Ultra Beauty, Farmers, Sephora NZ, W Cosmetics, K-Beauty Shop NZ, Frostbland and Auckland Airport. Source limitations should be retained when the analysis is refreshed.


## 6. Sell-out analytics implementation

The reusable intake schema and analysis model are maintained in [sell-out data contract](24_sellout_analytics_data_contract.md), [data/sellout_template.csv](../data/sellout_template.csv) and [scripts/analyse_sellout.py](../scripts/analyse_sellout.py). The model produces account, SKU, weekly trend and stock-availability outputs only from supplied partner data. Public listings and review counts are not used as sales proxies.
