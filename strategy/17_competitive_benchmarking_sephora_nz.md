# 17 — Competitive Benchmarking: ANUA in Sephora New Zealand

**Snapshot:** 21 December 2026  
**Scope:** Publicly visible Sephora NZ K-Beauty product listings  
**Dataset:** `data/sephora_nz_competitive_snapshot.csv`  
**Reproducible analysis:** `scripts/competitive_benchmark.py`

## Executive readout

ANUA is visible in Sephora NZ's Korean Beauty category and appears on the retailer's Korean Beauty bestsellers page. The captured page also lists LANEIGE, Aestura, Innisfree and Biodance products, providing a view of the competitive shelf context (S052–S053).

This is evidence of retailer merchandising visibility, not proof of sales rank, market share or commercial performance.

## 1. Captured product benchmark

| Brand | Example product | Listed price (NZD) | Rating | Visible reviews |
|---|---|---:|---:|---:|
| ANUA | PDRN Moisturizing Cream | 56 | 4.7 | 110 |
| ANUA | PDRN Hydrating Mist | 54 | 4.7 | 155 |
| ANUA | Rice 70 Glow Milky Toner | 49 | 4.6 | 57 |
| LANEIGE | Water Bank Blue Hyaluronic Cream | 113 | 4.4 | 1,945 |
| LANEIGE | Water Bank Intensive Moisturizer | 65 | 4.6 | 816 |
| Aestura | Atobarrier365 Hydro Soothing Cream | 57 | 4.8 | 265 |
| Innisfree | Green Tea Ceramide Cream | 48 | 4.8 | 247 |
| Biodance | Pore Perfecting Collagen Peptide Cream | 68 | 4.7 | 103 |

Sources: S046, S052, S053. Dynamic public listings captured on the snapshot date.

**Caveat:** Products are not standardised for pack size, formulation, ingredient concentration or positioning. Do not interpret the table as a like-for-like price comparison.

## 2. What can be said

- ANUA has visible presence across multiple product categories and retailer merchandising placements.
- The selected ANUA products sit across a range of displayed price points; some listings have multiple sizes or temporary discounts.
- LANEIGE has substantially larger visible review counts on some sampled product pages. This may reflect longer listing history, brand awareness, traffic or other factors; the public page does not identify the cause.
- Aestura and Innisfree provide useful contextual references for moisturiser positioning, but not direct product substitutes.

## 3. What cannot be concluded

- Review count is not sales volume, conversion, repeat purchase or market share.
- Displayed rating is not representative of all NZ consumers.
- Retailer bestseller placement does not disclose the underlying ranking method.
- Price alone cannot establish value without pack size, unit price, formula and promotional history.

## 4. Commercial implications

**Opportunity A — defend and scale visible hero products.** Ask the retailer for SKU-level traffic, conversion, sell-out, stock availability and repeat purchase data for ANUA products already receiving visible engagement.

**Opportunity B — sharpen price architecture.** Compare unit price per ml/g, pack size and promotion frequency before proposing price or bundle changes. Multi-size listings must be separated.

**Opportunity C — win discovery, not just shelf presence.** Use need-state navigation and plain-English product explanations to help shoppers distinguish ANUA's product roles within a crowded K-Beauty category.

## 5. Recommended account data request

Request the latest 13 weeks and 52 weeks where available:
- Weekly SKU units and net sales (NZD)
- Average selling price and promotional flag
- On-hand inventory, in-stock rate and stock cover
- Product page sessions, add-to-cart and conversion
- Search terms and category entry source
- Returns and customer service reasons
- Store-level distribution and store sell-out, if applicable

## 6. Korean 해설 — 데이터사이언스 관점의 주의점

이번 비교에서 단순히 브랜드별 리뷰 수를 합산해 '브랜드 인기 순위'라고 말하면 안 돼. 브랜드마다 등록 기간, SKU 개수, 제품 페이지 방문자 수가 다르기 때문이야. 그래서 이 값은 **Visible Review Footprint(관측 가능한 리뷰 규모)**라고 부르는 게 정확해.

가격도 마찬가지야. 용량과 제품 성분, 프로모션 여부가 다르므로 가격이 낮다고 경쟁력이 높다고 결론 내릴 수 없어. 다음 단계에서는 가격을 ml/g당 단가로 정규화하고, 제품 유형과 용량이 유사한 제품끼리만 비교해야 해.

## 7. Next analytical iteration

1. Collect pack size and calculate NZD per 100ml / 100g.
2. Separate regular price from promotional price.
3. Expand competitor coverage beyond Sephora to Chemist Warehouse, Farmers and specialist K-Beauty retailers.
4. Build a SKU-level price-positioning map.
5. Replace public review proxies with partner sell-out and conversion data when available.

## Sources
- S046 — Sephora NZ ANUA product collection.
- S052 — Sephora NZ Korean Beauty category.
- S053 — Sephora NZ Korean Beauty bestsellers.
