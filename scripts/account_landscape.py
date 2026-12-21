"""Build an evidence-led NZ account landscape chart and summary.

Run from repository root:
    python -m pip install pandas matplotlib
    python scripts/account_landscape.py

Outputs:
    visuals/generated/nz_account_landscape.png
    outputs/nz_account_landscape_summary.csv

Account priority is a research sequence, not a validated sales ranking.
Presence is based only on the cited public evidence and must be rechecked.
"""
from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "nz_account_landscape.csv"
VIS = ROOT / "visuals" / "generated"
OUT = ROOT / "outputs"
VIS.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(DATA)
needed = {"account", "channel_type", "anua_presence_evidence", "priority_for_research"}
missing = needed - set(df.columns)
if missing:
    raise ValueError(f"Missing required columns: {sorted(missing)}")
df["priority_for_research"] = pd.to_numeric(df["priority_for_research"], errors="raise")
if not df["priority_for_research"].between(1, 3).all():
    raise ValueError("Research priority must be 1, 2 or 3.")

df["presence_status"] = df["anua_presence_evidence"].apply(
    lambda x: "Confirmed public evidence" if "Confirmed" in x else
              "Mentioned; validate current ranging" if "named" in x.lower() or "included" in x.lower() else
              "Not confirmed in reviewed source"
)
summary = (df.groupby(["channel_type", "presence_status"], as_index=False)
             .size().rename(columns={"size": "account_count"}))
summary.to_csv(OUT / "nz_account_landscape_summary.csv", index=False)

plot = df.sort_values(["priority_for_research", "account"], ascending=[True, True]).copy()
fig, ax = plt.subplots(figsize=(12, 7))
labels = [f"{r.account}  ·  P{int(r.priority_for_research)}" for r in plot.itertuples()]
colors = plot["presence_status"].map({
    "Confirmed public evidence": "#47765e",
    "Mentioned; validate current ranging": "#d39b43",
    "Not confirmed in reviewed source": "#87949b",
})
y = range(len(plot))
ax.barh(list(y), [1] * len(plot), color=colors, height=0.62)
ax.set_yticks(list(y), labels)
ax.set_xlim(0, 1.15)
ax.set_xticks([])
ax.invert_yaxis()
ax.set_title("New Zealand ANUA Account Landscape", loc="left", fontsize=16, weight="bold")
ax.set_xlabel("Evidence status and research priority (not sales ranking)")
for i, row in enumerate(plot.itertuples()):
    ax.text(1.02, i, row.presence_status, va="center", fontsize=8)
ax.spines[["top", "right", "bottom", "left"]].set_visible(False)
ax.grid(False)
fig.text(0.01, 0.01,
         "Sources S054–S059 · public evidence snapshot 21 Dec 2026 · verify current ranging",
         fontsize=8)
fig.tight_layout(rect=(0, 0.04, 1, 1))
fig.savefig(VIS / "nz_account_landscape.png", dpi=220, bbox_inches="tight")
plt.close(fig)
print(f"Loaded {len(df)} NZ accounts across {df['channel_type'].nunique()} channel types.")
print(f"Saved account chart to {VIS / 'nz_account_landscape.png'}")
