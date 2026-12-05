"""
Alcohol Content and Wine Quality: A Comparison Between Red and White Wines

CISC7204 Data Science and Data Visualization — Assignment 02 (Pair 01)
Authors: Zhang Jialei (MC644176) and Hu Jiayi (MC648026)

Research question:
    How does the strength and direction of the relationship between alcohol
    content and quality scores differ between red and white Vinho Verde wines
    from the Minho region of Portugal?

This script performs the full analysis and reproduces all figures and tables.
Run:  python analysis.py
"""

import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy import stats
import os

# ----------------------------------------------------------------------
# 1. Data acquisition and cleaning
# ----------------------------------------------------------------------
RED_PATH = "winequality-red.csv"
WHITE_PATH = "winequality-white.csv"

red = pd.read_csv(RED_PATH, sep=";")
white = pd.read_csv(WHITE_PATH, sep=";")

def clean(df, name):
    """Basic cleaning: check missing values and duplicates, drop duplicates."""
    n_before = len(df)
    n_missing = df.isna().sum().sum()
    n_duplicates = df.duplicated().sum()
    df_clean = df.drop_duplicates().reset_index(drop=True)
    print(f"[{name}] rows={n_before}, missing values={n_missing}, "
          f"duplicates dropped={n_duplicates} -> final rows={len(df_clean)}")
    return df_clean

red = clean(red, "red")
white = clean(white, "white")

# ----------------------------------------------------------------------
# 2. Descriptive statistics
# ----------------------------------------------------------------------
def describe(df, name):
    d = df[["alcohol", "quality"]].describe().T[["count", "mean", "std", "min", "max"]]
    d.index = [f"{name}_alcohol", f"{name}_quality"]
    return d

desc_red = describe(red, "red")
desc_white = describe(white, "white")
desc_all = pd.concat([desc_red, desc_white])
desc_all = desc_all.round(3)
print("\n=== Descriptive statistics (alcohol & quality) ===")
print(desc_all.to_string())
desc_all.to_csv("results/descriptive_statistics.csv")

# ----------------------------------------------------------------------
# 3. Pearson correlation analysis
# ----------------------------------------------------------------------
r_red, p_red = stats.pearsonr(red["alcohol"], red["quality"])
r_white, p_white = stats.pearsonr(white["alcohol"], white["quality"])

print("\n=== Pearson correlation (alcohol vs quality) ===")
print(f"Red wine:   r = {r_red:.4f}  (n={len(red)})")
print(f"White wine: r = {r_white:.4f}  (n={len(white)})")
print(f"Difference (red - white) = {r_red - r_white:.4f}")

corr_summary = pd.DataFrame({
    "wine_type": ["red", "white"],
    "n": [len(red), len(white)],
    "pearson_r": [r_red, r_white],
})
corr_summary.to_csv("results/correlations.csv", index=False)

# ----------------------------------------------------------------------
# 4. Visualization
# ----------------------------------------------------------------------
BLUE = "#334EAC"
RED_C = "#C0392B"
GREEN = "#2E7D32"

# Figure 1: two-panel scatter plot with fitted regression lines
fig, axes = plt.subplots(1, 2, figsize=(12, 5), sharex=True, sharey=True)

for ax, df, r, color, title in [
    (axes[0], red, r_red, RED_C, f"Red wine (r = {r_red:.3f})"),
    (axes[1], white, r_white, GREEN, f"White wine (r = {r_white:.3f})"),
]:
    # add small jitter to quality so overlapping points are visible
    np.random.seed(42)
    jitter = np.random.uniform(-0.25, 0.25, size=len(df))
    y_jitter = df["quality"].values + jitter

    ax.scatter(df["alcohol"], y_jitter, s=12, alpha=0.35, color=color,
               edgecolors="none")

    # fitted regression line
    slope, intercept, _, _, _ = stats.linregress(df["alcohol"], df["quality"])
    xs = np.linspace(df["alcohol"].min(), df["alcohol"].max(), 100)
    ax.plot(xs, slope * xs + intercept, color="#081F5C", linewidth=2.5,
            label=f"fit: quality = {intercept:.2f} + {slope:.2f}·alcohol")

    ax.set_title(title, fontsize=13, fontweight="bold")
    ax.set_xlabel("Alcohol content (%)", fontsize=11)
    ax.legend(fontsize=9)

axes[0].set_ylabel("Quality score", fontsize=11)
fig.suptitle("Alcohol content vs. quality: red vs. white wine",
             fontsize=14, fontweight="bold", color="#081F5C")
fig.tight_layout(rect=[0, 0, 1, 0.95])
fig.savefig("figures/fig1_scatter_two_panel.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# Figure 2: bar chart comparing the two correlation coefficients
fig, ax = plt.subplots(figsize=(6, 5))
types = ["Red wine", "White wine"]
rs = [r_red, r_white]
colors = [RED_C, GREEN]
bars = ax.bar(types, rs, color=colors, width=0.5, edgecolor="white")

for bar, r in zip(bars, rs):
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.005,
            f"{r:.3f}", ha="center", va="bottom", fontsize=12, fontweight="bold")

ax.set_ylabel("Pearson correlation (alcohol vs. quality)", fontsize=11)
ax.set_title("Correlation strength: red vs. white wine",
             fontsize=13, fontweight="bold", color="#081F5C")
ax.set_ylim(0, max(rs) * 1.2)
ax.spines["top"].set_visible(False)
ax.spines["right"].set_visible(False)
ax.grid(axis="y", linestyle="--", alpha=0.3)
fig.tight_layout()
fig.savefig("figures/fig2_correlation_comparison.png", dpi=150, bbox_inches="tight")
plt.close(fig)

# ----------------------------------------------------------------------
# 5. Conclusion (printed)
# ----------------------------------------------------------------------
print("\n=== Conclusion ===")
print(f"The Pearson correlation between alcohol and quality is:")
print(f"  - Red wine:   r = {r_red:.4f} (positive)")
print(f"  - White wine: r = {r_white:.4f} (positive)")
stronger = "red" if r_red > r_white else "white"
print(f"Both relationships are positive: higher alcohol tends to go with "
      f"higher quality scores.")
print(f"The relationship is stronger for {stronger} wine "
      f"(difference = {abs(r_red - r_white):.4f}).")
print("Note: correlation describes association, not causation.")

print("\nAnalysis complete. Figures and results saved to figures/ and results/.")
