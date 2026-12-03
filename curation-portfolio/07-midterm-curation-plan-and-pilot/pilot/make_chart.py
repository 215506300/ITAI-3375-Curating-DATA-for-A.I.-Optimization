"""Draws output/coverage_chart.png from output/coverage_by_country.csv.
Usage: python make_chart.py output
"""
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

out = sys.argv[1] if len(sys.argv) > 1 else "output"
c = pd.read_csv(f"{out}/coverage_by_country.csv", keep_default_na=False, na_values=[""])
t = c[c.in_github].head(20).copy()
t["name"] = t.name.replace({"Korea, Republic of": "South Korea", "Russian Federation": "Russia",
                            "United Kingdom": "UK", "United States": "USA", "Viet Nam": "Vietnam"})
t = t.iloc[::-1]
colors = ["#c0504d" if v < 0.5 else ("#2e75b6" if v > 1.5 else "#9aa5b1") for v in t.coverage_vs_median]

fig, ax = plt.subplots(figsize=(8, 6.2), dpi=200)
ax.axvline(1, color="#333", lw=1, ls="--", zorder=0)
ax.text(1.03, 19.6, "median", fontsize=8, color="#333")
ax.barh(t.name, t.coverage_vs_median, color=colors, zorder=1)
for y, (v, r) in enumerate(zip(t.coverage_vs_median, t.respondents)):
    ax.text(max(v, 1) + 0.06, y, f"{v:.2f}×  (n={r:,})", va="center", fontsize=7.5, color="#333")
ax.set_xlabel("Survey respondents per GitHub developer, relative to the median economy", fontsize=9)
ax.set_title("Stack Overflow 2024 survey coverage of the 20 largest GitHub economies", fontsize=11, loc="left")
for s in ["top", "right"]:
    ax.spines[s].set_visible(False)
ax.tick_params(labelsize=8.5)
ax.set_xlim(0, 5.3)
fig.text(0.01, 0.005, "Red: under half the median coverage. Blue: over 1.5× the median. "
         "GitHub developers from Innovation Graph, Q2 2024.", fontsize=7, color="#555")
plt.tight_layout(rect=(0, 0.02, 1, 1))
plt.savefig(f"{out}/coverage_chart.png")
print(f"wrote {out}/coverage_chart.png")
