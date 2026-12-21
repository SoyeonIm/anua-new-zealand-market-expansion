"""Create colorful, readable market-intelligence charts for ANUA NZ.
Run from repository root: python scripts/account_landscape.py

Outputs are descriptive research visuals, not audited sell-out or market-share analysis.
"""
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
VIS = ROOT / "visuals" / "generated"
OUT = ROOT / "outputs"
VIS.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

# A consistent, high-contrast palette; colors encode categories, not decoration.
C = {
    "navy": "#182B49", "ink": "#263445", "muted": "#66758A",
    "grid": "#E1E7EF", "paper": "#F5F7FB", "white": "#FFFFFF",
    "teal": "#00A896", "blue": "#3A86FF", "purple": "#845EC2",
    "coral": "#FF6B6B", "orange": "#F4A261", "yellow": "#E9C46A",
    "green": "#4C956C", "pink": "#D65DB1", "grey": "#8A99AA",
}
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9,
    "axes.titleweight": "bold", "axes.titlesize": 15,
    "axes.labelsize": 9, "axes.labelcolor": C["ink"],
    "text.color": C["ink"], "xtick.color": C["muted"],
    "ytick.color": C["ink"], "axes.edgecolor": C["grid"],
    "axes.facecolor": C["white"], "figure.facecolor": C["paper"],
    "savefig.facecolor": C["paper"], "axes.spines.top": False,
    "axes.spines.right": False,
})
PALETTE = [C["teal"], C["blue"], C["purple"], C["coral"],
           C["orange"], C["green"], C["pink"], C["yellow"]]

def finish(fig, filename):
    fig.savefig(VIS / filename, dpi=240, bbox_inches="tight",
                facecolor=fig.get_facecolor())
    plt.close(fig)
    print("Created " + str(VIS / filename))

def status(v):
    s = str(v).strip().lower()
    if s.startswith("confirmed"):
        return "Confirmed online listing"
    if "named" in s or "included" in s or "mention" in s:
        return "Mentioned — verify"
    return "Not located in reviewed source"

def clean_axes(ax):
    ax.grid(axis="x", color=C["grid"], linewidth=.8)
    ax.set_axisbelow(True)
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_color(C["grid"])
    ax.tick_params(axis="y", length=0, pad=8)

# -------------------------------------------------------------------
# Load and validate inputs
# -------------------------------------------------------------------
accounts = pd.read_csv(DATA / "nz_account_landscape.csv")
need = {"account", "channel_type", "anua_presence_evidence", "priority_for_research"}
if not need.issubset(accounts.columns):
    raise ValueError("Account landscape is missing required columns: " + str(need-set(accounts.columns)))
accounts["priority_for_research"] = pd.to_numeric(accounts["priority_for_research"], errors="raise").astype(int)
if not accounts["priority_for_research"].between(1, 3).all():
    raise ValueError("Research priority must be 1, 2 or 3.")
accounts["evidence_status"] = accounts["anua_presence_evidence"].map(status)
accounts.to_csv(OUT / "nz_account_evidence_summary.csv", index=False)

# -------------------------------------------------------------------
# 1. Executive dashboard: separated KPI row + four distinct charts.
# -------------------------------------------------------------------
confirmed = int((accounts.evidence_status == "Confirmed online listing").sum())
verify = int((accounts.evidence_status == "Mentioned — verify").sum())
not_found = int((accounts.evidence_status == "Not located in reviewed source").sum())
fig = plt.figure(figsize=(16, 10), facecolor=C["paper"])
fig.suptitle("ANUA  |  NEW ZEALAND MARKET INTELLIGENCE",
             x=.055, y=.975, ha="left", fontsize=21, color=C["navy"], fontweight="bold")
fig.text(.055, .935, "Account footprint • channel structure • research priorities • evidence quality",
         fontsize=10, color=C["muted"])
# KPI cards: independent top band, never share axes with charts.
kpis = [
    ("ACCOUNTS REVIEWED", str(len(accounts)), C["navy"]),
    ("CONFIRMED ONLINE", str(confirmed), C["teal"]),
    ("VERIFY CURRENT RANGING", str(verify), C["orange"]),
    ("NOT LOCATED", str(not_found), C["coral"]),
]
for i, (label, value, color) in enumerate(kpis):
    x = .055 + i * .235
    card = fig.add_axes([x, .815, .215, .085])
    card.set_facecolor(C["white"])
    card.set_xticks([]); card.set_yticks([])
    for sp in card.spines.values(): sp.set_color(C["grid"])
    card.text(.08, .58, value, transform=card.transAxes, fontsize=23,
              color=color, fontweight="bold", va="center")
    card.text(.08, .18, label, transform=card.transAxes, fontsize=7.5,
              color=C["muted"], fontweight="bold", va="center")

# Chart A: evidence mix donut.
ax1 = fig.add_axes([.055, .49, .27, .27])
evidence = accounts.evidence_status.value_counts().reindex(
    ["Confirmed online listing", "Mentioned — verify", "Not located in reviewed source"], fill_value=0)
wedges, _ = ax1.pie(evidence.values, startangle=90, counterclock=False,
    colors=[C["teal"], C["orange"], C["coral"]],
    wedgeprops={"width": .36, "edgecolor": C["white"], "linewidth": 2})
ax1.text(0, .08, str(len(accounts)), ha="center", va="center",
         fontsize=23, fontweight="bold", color=C["navy"])
ax1.text(0, -.22, "accounts", ha="center", va="center", fontsize=8, color=C["muted"])
ax1.set_title("Public evidence status", loc="left", color=C["navy"], pad=12)
ax1.legend(wedges, ["Confirmed online", "Mentioned — verify", "Not located"],
           loc="lower center", bbox_to_anchor=(.5, -.22), frameon=False,
           fontsize=7, ncol=1)

# Chart B: research priority by account, lollipop not a cramped table.
ax2 = fig.add_axes([.39, .49, .55, .27])
a_sorted = accounts.sort_values(["priority_for_research", "account"], ascending=[True, True])
y = np.arange(len(a_sorted))
pcols = [C["teal"] if p == 1 else C["blue"] if p == 2 else C["orange"]
         for p in a_sorted.priority_for_research]
ax2.hlines(y, 0, a_sorted.priority_for_research, color=C["grid"], linewidth=3)
ax2.scatter(a_sorted.priority_for_research, y, s=125, c=pcols,
            edgecolors=C["white"], linewidths=1.5, zorder=3)
for yi, val in zip(y, a_sorted.priority_for_research):
    ax2.text(val + .08, yi, "P" + str(val), va="center", fontsize=8, fontweight="bold")
ax2.set_yticks(y); ax2.set_yticklabels(a_sorted.account, fontsize=8)
ax2.invert_yaxis(); ax2.set_xlim(0, 3.65); ax2.set_xticks([1, 2, 3])
ax2.set_xlabel("Research priority (P1 = investigate first)")
ax2.set_title("Account research sequence", loc="left", color=C["navy"], pad=12)
clean_axes(ax2)

# Chart C: channel mix stacked by evidence status.
ax3 = fig.add_axes([.055, .12, .42, .27])
cross = pd.crosstab(accounts.channel_type, accounts.evidence_status).reindex(
    columns=["Confirmed online listing", "Mentioned — verify", "Not located in reviewed source"], fill_value=0)
cross = cross.loc[cross.sum(axis=1).sort_values(ascending=True).index]
left = np.zeros(len(cross))
for col, color, label in [
    ("Confirmed online listing", C["teal"], "Confirmed online"),
    ("Mentioned — verify", C["orange"], "Mentioned — verify"),
    ("Not located in reviewed source", C["coral"], "Not located"),
]:
    vals = cross[col].values
    ax3.barh(cross.index, vals, left=left, color=color, label=label, height=.62)
    left += vals
ax3.set_title("Channel types × evidence status", loc="left", color=C["navy"], pad=12)
ax3.set_xlabel("Number of accounts")
ax3.legend(frameon=False, fontsize=7, loc="lower right")
clean_axes(ax3)

# Chart D: account evidence map with priority color and evidence symbol.
ax4 = fig.add_axes([.53, .12, .41, .27])
status_y = {"Confirmed online listing": 3, "Mentioned — verify": 2, "Not located in reviewed source": 1}
for i, row in enumerate(accounts.itertuples(index=False)):
    xx = int(row.priority_for_research)
    yy = status_y[row.evidence_status]
    # Small deterministic jitter keeps accounts with the same scores visible.
    xx_plot = xx + ((i % 3) - 1) * .13
    yy_plot = yy + (((i // 3) % 3) - 1) * .10
    color = {1:C["teal"], 2:C["blue"], 3:C["orange"]}[xx]
    ax4.scatter(xx_plot, yy_plot, s=155, color=color, edgecolor=C["white"], linewidth=1.5, alpha=.95)
    short = row.account.replace(" NZ / Ultra Beauty", "").replace(" NZ", "")
    ax4.annotate(short, (xx_plot, yy_plot), xytext=(5, 5), textcoords="offset points",
                 fontsize=6.2, color=C["ink"])
ax4.set_xlim(.5, 3.7); ax4.set_ylim(.5, 3.55)
ax4.set_xticks([1,2,3], ["P1", "P2", "P3"])
ax4.set_yticks([1,2,3], ["Not located", "Verify", "Confirmed"])
ax4.set_xlabel("Research priority")
ax4.set_title("Evidence × priority map", loc="left", color=C["navy"], pad=12)
ax4.grid(color=C["grid"], linewidth=.7); ax4.set_axisbelow(True)
ax4.spines["left"].set_visible(True); ax4.spines["left"].set_color(C["grid"])
ax4.spines["bottom"].set_color(C["grid"])
fig.text(.055, .045,
    "Evidence reflects public sources only. Online listing ≠ physical-store ranging, sell-out, market share or distribution rights. "
    "Priority is a research sequence, not a revenue ranking. Snapshot: 21 Dec 2026.",
    fontsize=7.5, color=C["muted"])
finish(fig, "nz_account_intelligence_dashboard.png")

# -------------------------------------------------------------------
# 2. Exact-SKU price observations: one lollipop per retailer + SKU.
# -------------------------------------------------------------------
prices = pd.read_csv(DATA / "nz_competitor_price_snapshot.csv")
required = {"brand","product","size","retailer","price_nzd","source_id"}
if not required.issubset(prices.columns):
    raise ValueError("Price snapshot missing columns: " + str(required-set(prices.columns)))
prices["price_nzd"] = pd.to_numeric(prices.price_nzd, errors="coerce")
prices["size"] = prices["size"].fillna("").astype(str).str.strip()
prices = prices[prices.brand.str.upper().eq("ANUA") & prices["size"].ne("") & prices.price_nzd.notna()].copy()
# Retain only products with 2+ retailers at the same size.
valid = prices.groupby(["product","size"]).retailer.transform("nunique") >= 2
prices = prices[valid].copy()
if prices.empty:
    raise ValueError("No exact product/pack-size comparisons across multiple retailers.")
prices["sku_label"] = prices["product"] + " (" + prices["size"] + ")"
prices = prices.sort_values(["sku_label","price_nzd"], ascending=[True, True])
prices.to_csv(OUT / "nz_anua_exact_sku_price_summary.csv", index=False)

sku_labels = prices.sku_label.drop_duplicates().tolist()
fig, ax = plt.subplots(figsize=(13, max(5, len(prices)*.42 + 1.5)), facecolor=C["paper"])
fig.subplots_adjust(left=.36, right=.96, top=.86, bottom=.14)
fig.suptitle("ANUA | Like-for-like retailer price comparison",
             x=.36, y=.96, ha="left", fontsize=18, color=C["navy"], fontweight="bold")
fig.text(.36, .915, "Only exact product + pack-size matches • observed listed price in NZD",
         fontsize=9, color=C["muted"])
retailer_colors = {}
for i, retailer in enumerate(prices.retailer.drop_duplicates()):
    retailer_colors[retailer] = PALETTE[i % len(PALETTE)]
y_positions = np.arange(len(prices))[::-1]
for yv, (_, r) in zip(y_positions, prices.iterrows()):
    col = retailer_colors[r.retailer]
    ax.hlines(yv, 0, r.price_nzd, color=col, alpha=.22, linewidth=2)
    ax.scatter(r.price_nzd, yv, s=105, color=col, edgecolor=C["white"], linewidth=1.2, zorder=3)
    ax.text(r.price_nzd + .6, yv, "$" + format(r.price_nzd, ".2f"),
            va="center", fontsize=8, fontweight="bold", color=C["ink"])
labels = [r.retailer for _,r in prices.iterrows()]
ax.set_yticks(y_positions)
ax.set_yticklabels([sku + "  |  " + ret for sku,ret in zip(prices.sku_label,labels)], fontsize=7.5)
ax.set_xlim(0, prices.price_nzd.max()*1.24)
ax.set_xlabel("Retail price (NZD)")
ax.set_title("Price by retailer", loc="left", fontsize=11, color=C["navy"], pad=10)
clean_axes(ax)
handles = [plt.Line2D([0],[0],marker="o",linestyle="",color=col,
          markerfacecolor=col,markersize=8,label=ret)
          for ret,col in retailer_colors.items()]
ax.legend(handles=handles, frameon=False, ncol=min(3,len(handles)),
          fontsize=7.5, loc="upper right", bbox_to_anchor=(1,.99))
fig.text(.36,.045,"Missing pack sizes and multi-size entry prices excluded. Price is not adjusted for promotions, shipping or margin. "
    "Snapshot: 21 Dec 2026.",fontsize=7.2,color=C["muted"])
finish(fig,"nz_anua_exact_sku_price_comparison.png")

# -------------------------------------------------------------------
# 3. Sephora snapshot: bubble scatter (price x rating, bubble = reviews).
# -------------------------------------------------------------------
sephora = pd.read_csv(DATA / "sephora_nz_competitive_snapshot.csv")
need = {"brand","product","price_nzd","rating","review_count","category"}
if not need.issubset(sephora.columns):
    raise ValueError("Sephora snapshot missing: " + str(need-set(sephora.columns)))
for col in ["price_nzd","rating","review_count"]:
    sephora[col] = pd.to_numeric(sephora[col], errors="coerce")
sephora = sephora.dropna(subset=["price_nzd","rating","review_count"]).copy()
summary = sephora.groupby("brand",as_index=False).agg(
    captured_products=("product","nunique"),
    visible_review_count=("review_count","sum"),
    mean_displayed_rating=("rating","mean"),
    median_listed_price=("price_nzd","median"))
summary.to_csv(OUT/"nz_sephora_brand_review_summary.csv",index=False,float_format="%.2f")

fig, ax = plt.subplots(figsize=(12,7),facecolor=C["paper"])
fig.subplots_adjust(left=.10,right=.97,top=.84,bottom=.15)
fig.suptitle("Sephora NZ | Product price, displayed rating & review footprint",
             x=.10,y=.95,ha="left",fontsize=17,color=C["navy"],fontweight="bold")
fig.text(.10,.905,"Each bubble = one captured product • bubble area scales with visible review count",
         fontsize=9,color=C["muted"])
brands=sephora.brand.drop_duplicates().tolist()
brand_color={b:PALETTE[i%len(PALETTE)] for i,b in enumerate(brands)}
for brand,g in sephora.groupby("brand"):
    ax.scatter(g.price_nzd,g.rating,
        s=np.maximum(g.review_count,8)*1.5,
        color=brand_color[brand],alpha=.78,edgecolors=C["white"],linewidths=1.1,label=brand)
    for _,r in g.iterrows():
        if r.review_count >= 80:
            label = brand + " · " + str(r.product)[:24]
            ax.annotate(label,(r.price_nzd,r.rating),xytext=(5,5),
                textcoords="offset points",fontsize=6.5,color=C["ink"])
ax.set_xlabel("Listed price (NZD)")
ax.set_ylabel("Displayed retailer rating (out of 5)")
ax.set_ylim(max(0,sephora.rating.min()-.25),5.1)
ax.set_xlim(0,sephora.price_nzd.max()*1.15)
ax.grid(color=C["grid"],linewidth=.8); ax.set_axisbelow(True)
ax.legend(frameon=False,ncol=min(4,len(brands)),fontsize=8,loc="lower right")
fig.text(.10,.055,"Captured Sephora product sample only. Review counts are engagement/visibility proxies, not sales or market share; "
    "products, sizes and review histories are not matched. Snapshot: 21 Dec 2026.",
    fontsize=7.2,color=C["muted"])
finish(fig,"nz_sephora_review_visibility.png")

# -------------------------------------------------------------------
# 4. Category-level assortment: stacked product count by brand.
# -------------------------------------------------------------------
cat = sephora.groupby(["category","brand"]).product.nunique().unstack(fill_value=0)
cat = cat.loc[cat.sum(axis=1).sort_values(ascending=True).index]
fig,ax=plt.subplots(figsize=(11,6.5),facecolor=C["paper"])
fig.subplots_adjust(left=.18,right=.96,top=.85,bottom=.15)
fig.suptitle("Sephora NZ | Captured product assortment by category",
             x=.18,y=.96,ha="left",fontsize=17,color=C["navy"],fontweight="bold")
left=np.zeros(len(cat))
for i,brand in enumerate(cat.columns):
    vals=cat[brand].values
    ax.barh(cat.index,vals,left=left,color=brand_color.get(brand,PALETTE[i%len(PALETTE)]),
            label=brand,height=.66)
    left += vals
ax.set_xlabel("Distinct captured products")
ax.legend(frameon=False,ncol=min(4,len(cat.columns)),fontsize=8,loc="lower right")
clean_axes(ax)
fig.text(.18,.055,"Counts reflect products in the captured dataset, not complete retailer assortment or market share. "
    "Snapshot: 21 Dec 2026.",fontsize=7.2,color=C["muted"])
finish(fig,"nz_sephora_category_assortment.png")

print("Accounts: " + str(len(accounts)))
print("Price observations retained: " + str(len(prices)))
print("Sephora product observations retained: " + str(len(sephora)))
print("Generated 4 visuals and 3 CSV summaries.")
