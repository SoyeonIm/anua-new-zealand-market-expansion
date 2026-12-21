"""Generate decision-led ANUA NZ account and retail analytics visuals.
Run: python scripts/account_landscape.py
Outputs: three PNG charts and three supporting CSV summaries under visuals/generated and outputs.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA, VIS, OUT = ROOT / "data", ROOT / "visuals/generated", ROOT / "outputs"
VIS.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

NAVY, INK, MUTED = "#14243A", "#1E2937", "#536273"
GRID, BG, WHITE = "#D9E0E7", "#F3F5F7", "#FFFFFF"
TEAL, BLUE, AMBER, RED = "#007F73", "#3273A8", "#D58A00", "#C94C4C"
plt.rcParams.update({"font.family":"DejaVu Sans","axes.titleweight":"bold",
    "axes.labelcolor":INK,"text.color":INK,"xtick.color":MUTED,
    "ytick.color":INK,"axes.edgecolor":GRID,"figure.facecolor":BG,
    "axes.facecolor":WHITE,"savefig.facecolor":BG})

def save(fig, name):
    fig.savefig(VIS / name, dpi=240, bbox_inches="tight", facecolor=fig.get_facecolor())
    plt.close(fig)
    print(f"Saved {VIS / name}")

def status(v):
    s = str(v).lower()
    if s.startswith("confirmed"): return "Confirmed listing"
    if "named" in s or "included" in s or "mention" in s: return "Mentioned — verify"
    return "Not located"

# 1. Account evidence dashboard
a = pd.read_csv(DATA / "nz_account_landscape.csv")
required = {"account","channel_type","anua_presence_evidence","priority_for_research"}
if required - set(a.columns): raise ValueError(f"Missing account fields: {required-set(a.columns)}")
a["priority_for_research"] = pd.to_numeric(a["priority_for_research"], errors="raise").astype(int)
if not a["priority_for_research"].between(1,3).all(): raise ValueError("Priority must be 1–3.")
a["evidence_status"] = a["anua_presence_evidence"].map(status)
a.sort_values(["priority_for_research","account"], inplace=True)
a.to_csv(OUT / "nz_account_evidence_summary.csv", index=False)

fig = plt.figure(figsize=(16,9), facecolor=BG)
gs = fig.add_gridspec(2,1,height_ratios=[0.28,0.72],left=.06,right=.97,top=.93,bottom=.11,hspace=.1)
head = fig.add_subplot(gs[0]); head.axis("off")
head.text(0,.92,"ANUA  /  NEW ZEALAND",color=TEAL,fontsize=10,fontweight="bold",transform=head.transAxes)
head.text(0,.60,"Account intelligence dashboard",color=NAVY,fontsize=23,fontweight="bold",transform=head.transAxes)
head.text(0,.34,"Public footprint  •  Evidence confidence  •  Next account action",color=MUTED,fontsize=10,transform=head.transAxes)
counts = [("ACCOUNTS",len(a),NAVY),("CONFIRMED",sum(a.evidence_status=="Confirmed listing"),TEAL),
          ("VERIFY RANGING",sum(a.evidence_status=="Mentioned — verify"),AMBER),
          ("NOT LOCATED",sum(a.evidence_status=="Not located"),RED)]
for i,(label,val,col) in enumerate(counts):
    x=i*.255
    head.add_patch(plt.Rectangle((x,-.48),.235,.55,transform=head.transAxes,
        facecolor=WHITE,edgecolor=GRID,linewidth=.8,clip_on=False))
    head.text(x+.018,-.13,str(val),fontsize=22,color=col,fontweight="bold",transform=head.transAxes)
    head.text(x+.018,-.36,label,fontsize=8,color=MUTED,fontweight="bold",transform=head.transAxes)

ax=fig.add_subplot(gs[1]); ax.set_facecolor(WHITE); ax.set_xlim(0,100); ax.set_ylim(-.8,len(a)-.1); ax.invert_yaxis()
ax.set_yticks(range(len(a))); ax.set_yticklabels(a.account,fontsize=9,fontweight="bold")
ax.set_xticks([]); ax.tick_params(axis="y",length=0,pad=12)
for s in ["top","right","bottom","left"]: ax.spines[s].set_visible(False)
for x in [39,59,75]: ax.axvline(x,color=GRID,lw=.8,zorder=0)
for x,label in [(39,"EVIDENCE STATUS"),(59,"RESEARCH PRIORITY"),(75,"NEXT COMMERCIAL QUESTION")]:
    ax.text(x,-.52,label,fontsize=8,color=MUTED,fontweight="bold",va="center")
cols={"Confirmed listing":TEAL,"Mentioned — verify":AMBER,"Not located":RED}
actions={
"Chemist Warehouse NZ / Ultra Beauty":"SKU sell-out + store ranging",
"Farmers NZ":"Live SKU + store availability","Sephora NZ":"PDP traffic + SKU conversion",
"W Cosmetics NZ":"Current stores + supply route","K-Beauty Shop NZ":"SKU velocity + stock turns",
"HIKOCO":"Current ranging + buyer access","Kiss & Makeup":"Active SKUs + supply source"}
for i,r in enumerate(a.itertuples(index=False)):
    ax.scatter([40.2],[i],s=115,color=cols[r.evidence_status],edgecolor=WHITE,lw=1,zorder=3)
    ax.text(42,i,r.evidence_status,fontsize=8,color=INK,va="center")
    p=int(r.priority_for_research); ax.text(60,i,f"P{p}",fontsize=9,fontweight="bold",
        color={1:TEAL,2:BLUE,3:AMBER}[p],va="center")
    ax.text(75,i,actions.get(r.account,"Validate account"),fontsize=8,color=INK,va="center")
    ax.axhline(i+.48,color="#E9EDF1",lw=.7,zorder=0)
fig.text(.06,.035,"Listings indicate public/online presence, not store-wide ranging, sell-out, market share or distributor rights. "
    "Priority is a research sequence, not a sales ranking. Snapshot: 21 Dec 2026 | Sources: S014, S054–S060",
    fontsize=7.3,color=MUTED)
save(fig,"nz_account_intelligence_dashboard.png")

# 2. Like-for-like ANUA prices: exact product and pack size only
p=pd.read_csv(DATA / "nz_competitor_price_snapshot.csv")
p["price_nzd"]=pd.to_numeric(p.price_nzd,errors="coerce")
p["size"]=p["size"].fillna("").astype(str).str.strip()
p=p[p.brand.str.upper().eq("ANUA") & p["size"].ne("") & p.price_nzd.notna()].copy()
rows=[]
for (product,size),g in p.groupby(["product","size"]):
    if g.retailer.nunique()<2: continue
    rows.append({"product":product,"size":size,"min_nzd":g.price_nzd.min(),
        "median_nzd":g.price_nzd.median(),"max_nzd":g.price_nzd.max(),
        "spread_nzd":g.price_nzd.max()-g.price_nzd.min(),
        "retailer_count":g.retailer.nunique(),"observations":len(g),
        "retailers":" | ".join(g.retailer.drop_duplicates()),
        "source_ids":" | ".join(g.source_id.drop_duplicates())})
ps=pd.DataFrame(rows)
if ps.empty: raise ValueError("No multi-retailer exact-SKU/size comparisons found.")
ps.to_csv(OUT/"nz_anua_exact_sku_price_summary.csv",index=False)
fig,ax=plt.subplots(figsize=(13,6.5),facecolor=BG); ax.set_facecolor(WHITE)
ps=ps.sort_values("median_nzd").reset_index(drop=True)
for i,r in ps.iterrows():
    ax.hlines(i,r.min_nzd,r.max_nzd,color=BLUE,lw=7,zorder=2)
    ax.scatter(r.median_nzd,i,s=105,color=TEAL,edgecolor=WHITE,lw=1.2,zorder=3)
    ax.text(r.max_nzd+.8,i,f"NZD {r.min_nzd:.2f}–{r.max_nzd:.2f}",fontsize=8.5,va="center")
ax.set_yticks(range(len(ps))); ax.set_yticklabels([f"{r['product']} ({r['size']})" for _,r in ps.iterrows()],fontsize=8)
ax.invert_yaxis(); ax.set_xlabel("Observed retail price (NZD) • same product and pack size",fontweight="bold")
ax.set_title("ANUA price dispersion across New Zealand retailers",loc="left",fontsize=17,color=NAVY,pad=18)
ax.grid(axis="x",color=GRID,lw=.8); ax.set_axisbelow(True)
for s in ["top","right","left"]: ax.spines[s].set_visible(False)
ax.legend(handles=[plt.Line2D([0],[0],color=BLUE,lw=5,label="Observed retailer price range"),
    plt.Line2D([0],[0],marker="o",color="w",markerfacecolor=TEAL,markersize=9,label="Median observed price")],
    loc="lower right",frameon=False,fontsize=8)
fig.text(.01,.015,"Excludes missing pack sizes and multi-size entry prices. Snapshot: 21 Dec 2026 | Sources: S017, S019, S037, S039–S042",
    fontsize=7.3,color=MUTED)
save(fig,"nz_anua_exact_sku_price_comparison.png")

# 3. Sephora NZ displayed review counts: descriptive engagement proxy
s=pd.read_csv(DATA/"sephora_nz_competitive_snapshot.csv")
s["review_count"]=pd.to_numeric(s.review_count,errors="coerce")
s["rating"]=pd.to_numeric(s.rating,errors="coerce")
rs=s.groupby("brand",as_index=False).agg(captured_products=("product","nunique"),
    visible_review_count=("review_count","sum"),mean_displayed_rating=("rating","mean"),
    products_with_review_data=("review_count","count"))
rs.to_csv(OUT/"nz_sephora_brand_review_summary.csv",index=False,float_format="%.2f")
rs=rs.sort_values("visible_review_count")
fig,ax=plt.subplots(figsize=(11,6),facecolor=BG); ax.set_facecolor(WHITE)
bars=ax.barh(rs.brand,rs.visible_review_count,
    color=[TEAL if b=="ANUA" else BLUE for b in rs.brand],height=.62)
ax.bar_label(bars,labels=[f"{int(v):,}" for v in rs.visible_review_count],
    padding=5,fontsize=9,color=INK,fontweight="bold")
ax.set_title("Sephora NZ | Visible review footprint in captured listings",loc="left",fontsize=16,color=NAVY,pad=18)
ax.set_xlabel("Sum of displayed product review counts (captured sample)",fontweight="bold")
ax.grid(axis="x",color=GRID,lw=.8); ax.set_axisbelow(True)
for side in ["top","right","left"]: ax.spines[side].set_visible(False)
fig.text(.01,.015,"Not sales, market share or like-for-like brand ranking. Captured product counts differ. Snapshot: 21 Dec 2026 | Sources: S046–S053",
    fontsize=7.1,color=MUTED)
save(fig,"nz_sephora_review_visibility.png")

print(f"Accounts: {len(a)} | evidence counts: {a.evidence_status.value_counts().to_dict()}")
print(f"Exact-SKU/size price groups: {len(ps)} | Sephora brands: {len(rs)}")
