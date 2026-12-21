#!/usr/bin/env python3
"""Estimate promotional contribution against the previous four non-promo weeks."""
import argparse, csv
from collections import defaultdict
from pathlib import Path

FIELDS=["week_start","retailer","store_id","sku_id","product_name","units_sold","net_sales_nzd","unit_cost_nzd","in_stock_days","promo_flag","trade_spend_nzd","source_reference"]
NUMERIC=["units_sold","net_sales_nzd","unit_cost_nzd","in_stock_days","trade_spend_nzd"]

def main():
 p=argparse.ArgumentParser(description=__doc__)
 p.add_argument("--input",type=Path,default=Path("data/promotion_effectiveness_template.csv"))
 p.add_argument("--out",type=Path,default=Path("outputs/promotion"))
 a=p.parse_args()
 with a.input.open(newline="",encoding="utf-8-sig") as f:
  reader=csv.DictReader(f)
  missing=[x for x in FIELDS if x not in (reader.fieldnames or [])]
  if missing: raise SystemExit("Missing columns: "+", ".join(missing))
  rows=list(reader)
 if not rows:
  print("Template validated. No partner data supplied; no promotion results generated.")
  return 0
 groups=defaultdict(list); errors=[]
 for line,r in enumerate(rows,2):
  try:
   for k in NUMERIC:
    r[k]=float(r[k])
    if r[k]<0: raise ValueError(f"{k} cannot be negative")
   if not r["week_start"] or not r["retailer"] or not r["store_id"] or not r["sku_id"]: raise ValueError("Missing week, retailer, store or SKU")
   if r["in_stock_days"]>7: raise ValueError("in_stock_days cannot exceed 7")
   if r["in_stock_days"]==0 and r["units_sold"]>0: raise ValueError("Sales recorded with zero in-stock days")
   groups[(r["retailer"],r["store_id"],r["sku_id"])].append(r)
  except (ValueError,TypeError) as e: errors.append({"line":line,"issue":str(e)})
 if errors:
  a.out.mkdir(parents=True,exist_ok=True)
  with (a.out/"data_quality_exceptions.csv").open("w",newline="",encoding="utf-8-sig") as f:
   w=csv.DictWriter(f,fieldnames=["line","issue"]);w.writeheader();w.writerows(errors)
  print(f"Validation failed: {len(errors)} issue(s).");return 2
 out=[]
 for key,items in groups.items():
  items.sort(key=lambda x:x["week_start"])
  for i,r in enumerate(items):
   if r["promo_flag"].strip().lower() not in ("yes","true","1"): continue
   prior=[x for x in items[:i] if x["promo_flag"].strip().lower() not in ("yes","true","1") and x["in_stock_days"]>0][-4:]
   if len(prior)<4: continue
   daily=sum(x["units_sold"]/x["in_stock_days"] for x in prior)/4
   expected=daily*r["in_stock_days"]
   prev_units=sum(x["units_sold"] for x in prior)
   asp=sum(x["net_sales_nzd"] for x in prior)/prev_units if prev_units else 0
   gp_per_unit=sum(x["net_sales_nzd"]-x["units_sold"]*x["unit_cost_nzd"] for x in prior)/prev_units if prev_units else 0
   actual_gp=r["net_sales_nzd"]-r["units_sold"]*r["unit_cost_nzd"]
   inc_units=r["units_sold"]-expected
   inc_sales=r["net_sales_nzd"]-expected*asp
   inc_gp=actual_gp-expected*gp_per_unit-r["trade_spend_nzd"]
   spend=r["trade_spend_nzd"]
   out.append({"week_start":r["week_start"],"retailer":key[0],"store_id":key[1],"sku_id":key[2],"product_name":r["product_name"],
    "actual_units":r["units_sold"],"expected_units":round(expected,2),"incremental_units":round(inc_units,2),
    "actual_net_sales_nzd":r["net_sales_nzd"],"expected_net_sales_nzd":round(expected*asp,2),"incremental_sales_nzd":round(inc_sales,2),
    "trade_spend_nzd":spend,"incremental_contribution_nzd":round(inc_gp,2),"trade_spend_roi":round(inc_gp/spend,4) if spend else "",
    "source_reference":r["source_reference"]})
 a.out.mkdir(parents=True,exist_ok=True)
 fields=list(out[0]) if out else ["week_start","retailer","store_id","sku_id","product_name","incremental_units","incremental_sales_nzd","trade_spend_nzd","incremental_contribution_nzd","trade_spend_roi","source_reference"]
 with (a.out/"promotion_effectiveness.csv").open("w",newline="",encoding="utf-8-sig") as f:
  w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(out)
 print(f"Eligible promotion observations: {len(out)}. Output: {a.out/'promotion_effectiveness.csv'}")
 return 0
if __name__=="__main__": raise SystemExit(main())
