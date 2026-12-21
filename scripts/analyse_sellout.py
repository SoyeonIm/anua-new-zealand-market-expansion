#!/usr/bin/env python3
"""Build weekly sell-out, availability and stock-risk outputs from partner data.

Run from repository root:
    python scripts/analyse_sellout.py --input data/sellout_template.csv

The template is header-only. No synthetic or public-listing data is treated as sales.
Outputs are created only from rows supplied in the input file.
"""
from __future__ import annotations
import argparse
import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_INPUT = ROOT / "data" / "sellout_template.csv"
DEFAULT_OUT = ROOT / "outputs" / "sellout"
REQUIRED = [
    "week_start", "retailer", "store_id", "sku_id", "product_name",
    "units_sold", "gross_sales_nzd", "discount_nzd", "returns_units",
    "returns_nzd", "net_sales_nzd", "opening_stock_units", "receipts_units",
    "closing_stock_units", "in_stock_days", "ranged_days", "promo_flag",
    "unit_cost_nzd", "trade_spend_nzd", "source_type", "source_reference",
]
NUMERIC = [
    "units_sold", "gross_sales_nzd", "discount_nzd", "returns_units",
    "returns_nzd", "net_sales_nzd", "opening_stock_units", "receipts_units",
    "closing_stock_units", "in_stock_days", "ranged_days", "unit_cost_nzd",
    "trade_spend_nzd",
]
MONEY = ["gross_sales_nzd", "discount_nzd", "returns_nzd", "net_sales_nzd", "unit_cost_nzd", "trade_spend_nzd"]


def number(value: str, field: str, line: int, errors: list[dict]) -> float | None:
    if value is None or value.strip() == "":
        errors.append({"line": line, "field": field, "issue": "Missing numeric value"})
        return None
    try:
        value_num = float(value)
    except ValueError:
        errors.append({"line": line, "field": field, "issue": "Not numeric"})
        return None
    if value_num < 0:
        errors.append({"line": line, "field": field, "issue": "Negative value is not allowed"})
    return value_num


def write_csv(path: Path, rows: list[dict], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT)
    args = parser.parse_args()
    if not args.input.exists():
        raise SystemExit(f"Input file not found: {args.input}")
    with args.input.open(newline="", encoding="utf-8-sig") as handle:
        reader = csv.DictReader(handle)
        missing = [c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing:
            raise SystemExit("Missing required columns: " + ", ".join(missing))
        raw = list(reader)

    errors: list[dict] = []
    records: list[dict] = []
    seen: set[tuple] = set()
    for line, row in enumerate(raw, start=2):
        identity = (row["week_start"].strip(), row["retailer"].strip(),
                    row["store_id"].strip(), row["sku_id"].strip())
        if not all(identity):
            errors.append({"line": line, "field": "week/retailer/store/SKU", "issue": "Missing key field"})
        if identity in seen:
            errors.append({"line": line, "field": "week/retailer/store/SKU", "issue": "Duplicate weekly store-SKU key"})
        seen.add(identity)
        parsed = dict(row)
        for field in NUMERIC:
            parsed[field] = number(row.get(field, ""), field, line, errors)
        for field in ("retailer", "store_id", "sku_id", "product_name", "week_start", "source_type", "source_reference"):
            if not str(row.get(field, "")).strip():
                errors.append({"line": line, "field": field, "issue": "Required text field is blank"})
        if parsed["in_stock_days"] is not None and parsed["ranged_days"] is not None and parsed["in_stock_days"] > parsed["ranged_days"]:
            errors.append({"line": line, "field": "in_stock_days", "issue": "Cannot exceed ranged_days"})
        if parsed["net_sales_nzd"] is not None and parsed["gross_sales_nzd"] is not None:
            expected = parsed["gross_sales_nzd"] - (parsed["discount_nzd"] or 0) - (parsed["returns_nzd"] or 0)
            if abs(parsed["net_sales_nzd"] - expected) > 0.02:
                errors.append({"line": line, "field": "net_sales_nzd", "issue": f"Does not reconcile to gross - discount - returns (expected {expected:.2f})"})
        if parsed["units_sold"] is not None and parsed["returns_units"] is not None and parsed["returns_units"] > parsed["units_sold"]:
            errors.append({"line": line, "field": "returns_units", "issue": "Returns units exceed gross units sold; confirm source definition"})
        parsed["promo_flag"] = str(row.get("promo_flag", "")).strip().lower()
        if parsed["promo_flag"] not in ("yes", "no"):
            errors.append({"line": line, "field": "promo_flag", "issue": "Use yes or no"})
        records.append(parsed)

    if errors:
        write_csv(args.out / "data_quality_exceptions.csv", errors, ["line", "field", "issue"])
        print(f"Validation failed: {len(errors)} issue(s). See {args.out / 'data_quality_exceptions.csv'}")
        return 2
    if not records:
        print("No partner sell-out rows supplied. Template validated; no KPI outputs generated.")
        return 0

    def aggregate(key_fields: tuple[str, ...]) -> list[dict]:
        groups: dict[tuple, list[dict]] = defaultdict(list)
        for row in records:
            groups[tuple(row[k] for k in key_fields)].append(row)
        output = []
        for key, rows in sorted(groups.items()):
            units = sum(r["units_sold"] for r in rows)
            net = sum(r["net_sales_nzd"] for r in rows)
            in_stock_store_weeks = sum(r["in_stock_days"] for r in rows) / 7
            gross_profit = sum(r["net_sales_nzd"] - r["units_sold"] * r["unit_cost_nzd"] for r in rows)
            trade = sum(r["trade_spend_nzd"] for r in rows)
            weekly_units: dict[str, float] = defaultdict(float)
            for item in rows:
                weekly_units[item["week_start"]] += item["units_sold"]
            latest_stock: dict[tuple[str, str], tuple[str, float]] = {}
            for item in rows:
                stock_key = (item["store_id"], item["sku_id"])
                current = latest_stock.get(stock_key)
                if current is None or item["week_start"] > current[0]:
                    latest_stock[stock_key] = (item["week_start"], item["closing_stock_units"])
            latest_closing_stock = sum(value[1] for value in latest_stock.values())
            average_weekly_units = mean(weekly_units.values()) if weekly_units else 0
            output.append({
                **dict(zip(key_fields, key)),
                "sell_out_units": round(units, 2),
                "net_sell_out_nzd": round(net, 2),
                "average_selling_price_nzd": round(net / units, 2) if units else "",
                "in_stock_store_weeks": round(in_stock_store_weeks, 2),
                "units_per_in_stock_store_week": round(units / in_stock_store_weeks, 2) if in_stock_store_weeks else "",
                "in_stock_rate": round(sum(r["in_stock_days"] for r in rows) / sum(r["ranged_days"] for r in rows), 4) if sum(r["ranged_days"] for r in rows) else "",
                "weeks_of_cover": round(latest_closing_stock / average_weekly_units, 2) if average_weekly_units else "",
                "promo_units": round(sum(r["units_sold"] for r in rows if r["promo_flag"] == "yes"), 2),
                "promo_unit_share": round(sum(r["units_sold"] for r in rows if r["promo_flag"] == "yes") / units, 4) if units else "",
                "gross_profit_before_trade_nzd": round(gross_profit, 2),
                "contribution_after_trade_nzd": round(gross_profit - trade, 2),
                "trade_spend_nzd": round(trade, 2),
                "row_count": len(rows),
            })
        return output

    account = aggregate(("retailer",))
    sku = aggregate(("retailer", "sku_id", "product_name"))
    weekly = aggregate(("week_start", "retailer"))
    stock = []
    for r in records:
        if r["closing_stock_units"] == 0 or (r["in_stock_days"] < r["ranged_days"]):
            stock.append({
                "week_start": r["week_start"], "retailer": r["retailer"],
                "store_id": r["store_id"], "sku_id": r["sku_id"],
                "product_name": r["product_name"], "closing_stock_units": r["closing_stock_units"],
                "in_stock_days": r["in_stock_days"], "ranged_days": r["ranged_days"],
                "sell_out_units": r["units_sold"], "issue": "Zero closing stock" if r["closing_stock_units"] == 0 else "Partial-week availability",
            })
    summary_fields = ["retailer", "sell_out_units", "net_sell_out_nzd", "average_selling_price_nzd", "in_stock_store_weeks", "units_per_in_stock_store_week", "in_stock_rate", "weeks_of_cover", "promo_units", "promo_unit_share", "gross_profit_before_trade_nzd", "contribution_after_trade_nzd", "trade_spend_nzd", "row_count"]
    write_csv(args.out / "account_sellout_summary.csv", account, summary_fields)
    write_csv(args.out / "sku_sellout_summary.csv", sku, ["retailer", "sku_id", "product_name"] + [f for f in summary_fields if f != "retailer"])
    write_csv(args.out / "weekly_sellout_trend.csv", weekly, ["week_start", "retailer"] + [f for f in summary_fields if f != "retailer"])
    write_csv(args.out / "availability_and_stock_flags.csv", stock, ["week_start", "retailer", "store_id", "sku_id", "product_name", "closing_stock_units", "in_stock_days", "ranged_days", "sell_out_units", "issue"])
    (args.out / "run_summary.txt").write_text(
        f"Input: {args.input}\nRows processed: {len(records)}\nRetailers: {len({r['retailer'] for r in records})}\n"
        f"Stores: {len({r['store_id'] for r in records})}\nSKUs: {len({r['sku_id'] for r in records})}\n"
        "Source values are partner-provided rows; verify each source_reference before commercial use.\n",
        encoding="utf-8")
    print(f"Processed {len(records)} rows. Outputs: {args.out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
