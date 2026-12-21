#!/usr/bin/env python3
"""Build a simple, auditable SKU replenishment plan from weekly partner sell-out.

Run:
  python scripts/replenishment_planner.py --input data/replenishment_inputs_template.csv

Requires 13 consecutive weekly observations per retailer/store/SKU.
Zero-sales weeks must be included. This is a run-rate planning baseline,
not a seasonal or causal demand forecast.
"""
from __future__ import annotations
import argparse
import csv
import math
from collections import defaultdict
from datetime import date, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ["week_start","retailer","store_id","sku_id","product_name","units_sold",
            "closing_stock_units","on_order_units","lead_time_days","safety_stock_days",
            "moq_units","pack_size_units","source_reference"]
NUMERIC = ["units_sold","closing_stock_units","on_order_units","lead_time_days",
           "safety_stock_days","moq_units","pack_size_units"]

def write(path: Path, rows: list[dict], fields: list[str]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", newline="", encoding="utf-8-sig") as f:
        w=csv.DictWriter(f,fieldnames=fields); w.writeheader(); w.writerows(rows)

def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--input",type=Path,default=ROOT/"data"/"replenishment_inputs_template.csv")
    ap.add_argument("--out",type=Path,default=ROOT/"outputs"/"replenishment")
    args=ap.parse_args()
    if not args.input.exists(): raise SystemExit(f"Input not found: {args.input}")
    with args.input.open(newline="",encoding="utf-8-sig") as f:
        reader=csv.DictReader(f)
        missing=[c for c in REQUIRED if c not in (reader.fieldnames or [])]
        if missing: raise SystemExit("Missing columns: "+", ".join(missing))
        raw=list(reader)
    if not raw:
        print("Template checked. No partner data supplied; no order recommendations generated.")
        return 0
    errors=[]; groups=defaultdict(list); seen=set()
    for line,r in enumerate(raw,2):
        try: wk=date.fromisoformat(r["week_start"])
        except ValueError:
            errors.append({"line":line,"issue":"week_start must be YYYY-MM-DD"}); continue
        if wk.weekday()!=0: errors.append({"line":line,"issue":"week_start must be a Monday"})
        key=(r["retailer"].strip(),r["store_id"].strip(),r["sku_id"].strip())
        if not all(key): errors.append({"line":line,"issue":"retailer/store_id/sku_id required"})
        dup=(wk,*key)
        if dup in seen: errors.append({"line":line,"issue":"Duplicate week × retailer × store × SKU"})
        seen.add(dup)
        vals={}
        for field in NUMERIC:
            try: vals[field]=float(r[field])
            except (ValueError,TypeError): errors.append({"line":line,"issue":f"{field} must be numeric"}); vals[field]=0
            if vals[field]<0: errors.append({"line":line,"issue":f"{field} cannot be negative"})
        if vals["pack_size_units"]<1: errors.append({"line":line,"issue":"pack_size_units must be at least 1"})
        if vals["moq_units"]<0: errors.append({"line":line,"issue":"moq_units cannot be negative"})
        groups[key].append({"week":wk,"raw":r,"v":vals})
    if errors:
        write(args.out/"data_quality_exceptions.csv",errors,["line","issue"])
        print(f"Validation failed: {len(errors)} issue(s). See {args.out/'data_quality_exceptions.csv'}")
        return 2
    results=[]
    for key,items in sorted(groups.items()):
        items.sort(key=lambda x:x["week"])
        weeks=[x["week"] for x in items]
        if len(set(weeks))<13:
            errors.append({"line":"","issue":f"{key}: only {len(set(weeks))} weekly observations; 13 required"})
            continue
        latest=weeks[-13:]
        expected=[weeks[-1]-timedelta(weeks=i) for i in range(12,-1,-1)]
        if latest!=expected:
            errors.append({"line":"","issue":f"{key}: last 13 observations are not consecutive weeks"})
            continue
        recent=[x["v"]["units_sold"] for x in items[-4:]]
        thirteen=[x["v"]["units_sold"] for x in items[-13:]]
        avg4=sum(recent)/4
        avg13=sum(thirteen)/13
        weekly_rate=.6*avg4+.4*avg13
        latest_v=items[-1]["v"]
        lead_d=latest_v["lead_time_days"]; safety_d=latest_v["safety_stock_days"]
        lead_demand=weekly_rate*lead_d/7
        safety_units=weekly_rate*safety_d/7
        target=lead_demand+safety_units
        available=latest_v["closing_stock_units"]+latest_v["on_order_units"]
        raw_need=max(0,target-available)
        pack=latest_v["pack_size_units"]; moq=latest_v["moq_units"]
        order=math.ceil(raw_need/pack)*pack if raw_need else 0
        if order and moq: order=max(order,math.ceil(moq/pack)*pack)
        results.append({
          "retailer":key[0],"store_id":key[1],"sku_id":key[2],"product_name":items[-1]["raw"]["product_name"],
          "latest_week":weeks[-1].isoformat(),"avg_units_4w":round(avg4,2),"avg_units_13w":round(avg13,2),
          "weighted_weekly_run_rate":round(weekly_rate,2),"lead_time_days":lead_d,"safety_stock_days":safety_d,
          "lead_time_demand_units":round(lead_demand,1),"safety_stock_units":round(safety_units,1),
          "closing_stock_units":latest_v["closing_stock_units"],"on_order_units":latest_v["on_order_units"],
          "available_units":round(available,1),"suggested_order_units":round(order,1),
          "decision":"REVIEW ORDER" if order else "NO ORDER INDICATED",
          "source_reference":items[-1]["raw"]["source_reference"]
        })
    if errors:
        write(args.out/"data_quality_exceptions.csv",errors,["line","issue"])
        print(f"Planning stopped: {len(errors)} issue(s). See {args.out/'data_quality_exceptions.csv'}")
        return 2
    fields=list(results[0]) if results else ["retailer","store_id","sku_id","decision"]
    write(args.out/"sku_replenishment_plan.csv",results,fields)
    print(f"Planned {len(results)} store-SKU combinations. Output: {args.out/'sku_replenishment_plan.csv'}")
    return 0

if __name__=="__main__":
    raise SystemExit(main())
