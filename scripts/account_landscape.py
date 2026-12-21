"""Build an evidence-led New Zealand ANUA account intelligence matrix.

Run from repository root:
    python scripts/account_landscape.py

Outputs:
    visuals/generated/nz_account_landscape.png
    outputs/nz_account_landscape_summary.csv

Priority is a research sequence, not a revenue or sales-potential ranking.
Public listing evidence must be revalidated with the retailer/distributor.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "nz_account_landscape.csv"
VIS = ROOT / "visuals" / "generated"
OUT = ROOT / "outputs"
VIS.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA)
required = {
    "account", "channel_type", "anua_presence_evidence",
    "commercial_role", "next_validation", "priority_for_research"
}
missing = required - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {sorted(missing)}")

df["priority_for_research"] = pd.to_numeric(
    df["priority_for_research"], errors="raise"
)
if not df["priority_for_research"].between(1, 3).all():
    raise ValueError("Research priority must be 1, 2 or 3.")

def classify_evidence(text):
    text = str(text).strip().lower()
    if text.startswith("confirmed"):
        return "Public listing / collection"
    if "named" in text or "included" in text or "mention" in text:
        return "Retail mention — verify"
    return "Not located in reviewed source"

df["evidence_status"] = df["anua_presence_evidence"].map(classify_evidence)
df["priority_label"] = df["priority_for_research"].map({
    1: "P1 · Existing major accounts",
    2: "P2 · Specialist accounts",
    3: "P3 · Validate prospect",
})
summary = (
    df.groupby(["channel_type", "evidence_status"], as_index=False)
      .size()
      .rename(columns={"size": "account_count"})
)
summary.to_csv(OUT / "nz_account_landscape_summary.csv", index=False)

plot = df.sort_values(
    ["priority_for_research", "account"], ascending=[True, True]
).reset_index(drop=True)

status_colors = {
    "Public listing / collection": "#39745B",
    "Retail mention — verify": "#C58B32",
    "Not located in reviewed source": "#87949B",
}
priority_colors = {1: "#E5EFE8", 2: "#F5EEDC", 3: "#E9ECEF"}

fig, ax = plt.subplots(figsize=(16, 9))
fig.patch.set_facecolor("#F7F8F6")
ax.set_facecolor("#F7F8F6")
ax.set_xlim(0, 16)
ax.set_ylim(0, len(plot) + 2.5)
ax.axis("off")

ax.text(0.25, len(plot) + 2.05, "NEW ZEALAND  /  ANUA",
        fontsize=10, fontweight="bold", color="#527260")
ax.text(0.25, len(plot) + 1.48, "Account intelligence & channel priorities",
        fontsize=22, fontweight="bold", color="#172820")
ax.text(0.25, len(plot) + 1.05,
        "Evidence-led account map  ·  Research priority, not sales ranking",
        fontsize=10, color="#64736A")

# Column headers
headers = [
    (0.35, "ACCOUNT"),
    (4.0, "CHANNEL"),
    (7.1, "ANUA PRESENCE EVIDENCE"),
    (10.7, "RESEARCH PRIORITY"),
    (13.0, "COMMERCIAL NEXT STEP"),
]
for x, label in headers:
    ax.text(x, len(plot) + 0.48, label, fontsize=8, fontweight="bold",
            color="#6A786F", va="center")

short_actions = {
    "Chemist Warehouse NZ / Ultra Beauty": "Request SKU sell-out + store coverage",
    "Farmers NZ": "Check store range + PDP conversion",
    "Sephora NZ": "Request traffic + hero-SKU conversion",
    "W Cosmetics NZ": "Verify active stores + supply route",
    "K-Beauty Shop NZ": "Validate SKU velocity + stock turns",
    "HIKOCO": "Check current ranging + buyer route",
    "Kiss & Makeup": "Verify active SKUs + supply source",
}

for idx, row in plot.iterrows():
    y = len(plot) - idx - 0.05
    card = FancyBboxPatch(
        (0.2, y - 0.82), 15.55, 0.72,
        boxstyle="round,pad=0.02,rounding_size=0.08",
        linewidth=0.6, edgecolor="#E0E5E0", facecolor="#FFFFFF"
    )
    ax.add_patch(card)
    # Account name
    ax.text(0.38, y - 0.46, row["account"], fontsize=9.2,
            fontweight="bold", color="#20372A", va="center")
    # Channel
    channel = row["channel_type"]
    if len(channel) > 34:
        channel = channel[:31] + "..."
    ax.text(4.0, y - 0.46, channel, fontsize=8.0,
            color="#53645A", va="center")
    # Evidence pill
    status = row["evidence_status"]
    color = status_colors[status]
    ax.add_patch(FancyBboxPatch(
        (7.05, y - 0.62), 2.95, 0.32,
        boxstyle="round,pad=0.04,rounding_size=0.12",
        linewidth=0, facecolor=color
    ))
    ax.text(8.525, y - 0.46, status, fontsize=7.0,
            color="#FFFFFF", ha="center", va="center", fontweight="bold")
    # Priority pill
    p = int(row["priority_for_research"])
    ax.add_patch(FancyBboxPatch(
        (10.72, y - 0.62), 2.0, 0.32,
        boxstyle="round,pad=0.04,rounding_size=0.12",
        linewidth=0, facecolor=priority_colors[p]
    ))
    ax.text(11.72, y - 0.46, f"P{p}", fontsize=8.2,
            color="#26372D", ha="center", va="center", fontweight="bold")
    # Action
    action = short_actions.get(row["account"], "Validate account opportunity")
    ax.text(13.0, y - 0.46, action, fontsize=7.4,
            color="#34483B", va="center")

# Legend and methodology note
legend_y = 0.55
legend_items = [
    ("#39745B", "Public listing / collection"),
    ("#C58B32", "Retail mention — verify"),
    ("#87949B", "Not located in reviewed source"),
]
x = 0.35
for color, label in legend_items:
    ax.scatter([x], [legend_y], s=55, color=color, zorder=3)
    ax.text(x + 0.18, legend_y, label, fontsize=8,
            color="#53645A", va="center")
    x += 3.65

ax.text(0.35, 0.12,
        "Sources: S014, S054–S060  |  Public evidence snapshot: 21 Dec 2026  |  Verify current ranging, distributor coverage and store-level availability.",
        fontsize=7.3, color="#78847C")

fig.savefig(
    VIS / "nz_account_landscape.png",
    dpi=240, bbox_inches="tight", facecolor=fig.get_facecolor()
)
plt.close(fig)

print(f"Loaded {len(df)} NZ accounts across {df['channel_type'].nunique()} channel types.")
print(f"Evidence status counts: {df['evidence_status'].value_counts().to_dict()}")
print(f"Saved account intelligence matrix to {VIS / 'nz_account_landscape.png'}")
