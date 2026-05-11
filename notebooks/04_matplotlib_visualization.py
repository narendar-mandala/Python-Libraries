# ============================================================
#  04 - Matplotlib Visualisation for Data Analytics
# ============================================================
# Author  : Narendar Mandala
# Purpose : Comprehensive matplotlib charts used in EDA,
#           reporting, and ML result presentation.
# Dataset : Synthetic sales, scores, and financial data
# Output  : Saves charts to ../outputs/  folder
# Run     : python 04_matplotlib_visualization.py
# ============================================================

import matplotlib
matplotlib.use("Agg")   # non-interactive backend for script mode

import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec
import matplotlib.ticker as mticker
import numpy as np
import pandas as pd
import os

# ----------------------------------------------------------
# Setup
# ----------------------------------------------------------
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Set a clean, professional style
plt.rcParams.update({
    "figure.dpi"         : 120,
    "font.family"        : "DejaVu Sans",
    "axes.titlesize"     : 13,
    "axes.labelsize"     : 11,
    "axes.spines.top"    : False,
    "axes.spines.right"  : False,
    "axes.grid"          : True,
    "grid.alpha"         : 0.3,
    "legend.framealpha"  : 0.7,
})

np.random.seed(42)

print("[ Matplotlib ] Generating charts…")

# ----------------------------------------------------------
# CHART 1 — Line Chart: Monthly Revenue Trend
# ----------------------------------------------------------
months       = ["Jan","Feb","Mar","Apr","May","Jun",
                "Jul","Aug","Sep","Oct","Nov","Dec"]
revenue_2023 = [42, 38, 55, 61, 58, 72, 68, 75, 80, 71, 88, 95]
revenue_2024 = [50, 45, 62, 70, 65, 80, 78, 85, 91, 83, 97, 110]

fig, ax = plt.subplots(figsize=(10, 5))

ax.plot(months, revenue_2023, marker="o", linewidth=2, color="#2196F3",
        label="2023", markersize=6)
ax.plot(months, revenue_2024, marker="s", linewidth=2, color="#FF5722",
        label="2024", linestyle="--", markersize=6)

# Shade the area between lines
ax.fill_between(months, revenue_2023, revenue_2024,
                alpha=0.1, color="#FF5722", label="YoY Growth")

ax.set_title("Monthly Revenue Trend  (2023 vs 2024)", fontsize=14, fontweight="bold", pad=12)
ax.set_xlabel("Month")
ax.set_ylabel("Revenue ($K)")
ax.legend()
ax.set_ylim(0, 130)
ax.tick_params(axis="x", rotation=30)

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "01_line_revenue_trend.png"))
plt.close()
print("  ✓ Saved: 01_line_revenue_trend.png")

# ----------------------------------------------------------
# CHART 2 — Bar Chart: Sales by Product Category
# ----------------------------------------------------------
categories = ["Electronics", "Clothing", "Home & Garden",
              "Sports", "Books", "Toys"]
q1 = [340, 210, 180, 145, 90, 125]
q2 = [410, 195, 220, 170, 105, 150]

x     = np.arange(len(categories))
width = 0.35

fig, ax = plt.subplots(figsize=(10, 6))
bars1 = ax.bar(x - width/2, q1, width, label="Q1", color="#42A5F5", edgecolor="white")
bars2 = ax.bar(x + width/2, q2, width, label="Q2", color="#EF5350", edgecolor="white")

# Add value labels on bars
for bar in [*bars1, *bars2]:
    ax.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 5,
            f"${bar.get_height():,}", ha="center", va="bottom", fontsize=8)

ax.set_title("Sales by Product Category (Q1 vs Q2)", fontsize=14, fontweight="bold", pad=12)
ax.set_xlabel("Category")
ax.set_ylabel("Sales ($K)")
ax.set_xticks(x)
ax.set_xticklabels(categories, rotation=20, ha="right")
ax.legend()
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "02_bar_sales_category.png"))
plt.close()
print("  ✓ Saved: 02_bar_sales_category.png")

# ----------------------------------------------------------
# CHART 3 — Histogram + KDE: Score Distribution
# ----------------------------------------------------------
scores = np.concatenate([
    np.random.normal(72, 12, 300),
    np.random.normal(88, 8, 200)
]).clip(0, 100)

fig, ax = plt.subplots(figsize=(9, 5))
n, bins, patches = ax.hist(scores, bins=25, density=True,
                            color="#7E57C2", edgecolor="white", alpha=0.75,
                            label="Score distribution")

# Overlay a KDE using a simple Gaussian
from scipy.stats import gaussian_kde
kde = gaussian_kde(scores)
x_range = np.linspace(scores.min(), scores.max(), 300)
ax.plot(x_range, kde(x_range), color="#F44336", linewidth=2.5, label="KDE")

# Mark mean and median
ax.axvline(scores.mean(),   color="#FF9800", linestyle="--", linewidth=2,
           label=f"Mean={scores.mean():.1f}")
ax.axvline(np.median(scores), color="#4CAF50", linestyle=":",  linewidth=2,
           label=f"Median={np.median(scores):.1f}")

ax.set_title("Student Score Distribution (Bimodal)", fontsize=14, fontweight="bold", pad=12)
ax.set_xlabel("Score")
ax.set_ylabel("Density")
ax.legend()
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "03_histogram_score_dist.png"))
plt.close()
print("  ✓ Saved: 03_histogram_score_dist.png")

# ----------------------------------------------------------
# CHART 4 — Scatter Plot: Experience vs Salary
# ----------------------------------------------------------
n_emp = 150
experience = np.random.randint(1, 20, n_emp)
salary     = 40000 + experience * 5200 + np.random.normal(0, 8000, n_emp)
dept_codes = np.random.choice(["Engineering","Marketing","HR","Finance"], n_emp)
color_map  = {"Engineering": "#2196F3", "Marketing": "#FF5722",
              "HR": "#4CAF50", "Finance": "#9C27B0"}
colors     = [color_map[d] for d in dept_codes]

fig, ax = plt.subplots(figsize=(9, 6))
scatter = ax.scatter(experience, salary, c=colors, alpha=0.65, s=60, edgecolors="white")

# Regression line
coeffs = np.polyfit(experience, salary, 1)
poly   = np.poly1d(coeffs)
x_fit  = np.linspace(1, 20, 100)
ax.plot(x_fit, poly(x_fit), color="black", linewidth=2, linestyle="--",
        label=f"Trend  y={coeffs[0]:.0f}x+{coeffs[1]:.0f}")

# Custom legend for departments
from matplotlib.lines import Line2D
legend_elements = [Line2D([0],[0], marker="o", color="w",
                          markerfacecolor=c, markersize=9, label=d)
                   for d, c in color_map.items()]
ax.legend(handles=legend_elements + [ax.lines[0]], loc="upper left", fontsize=9)

ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
ax.set_title("Experience vs Salary by Department", fontsize=14, fontweight="bold", pad=12)
ax.set_xlabel("Years of Experience")
ax.set_ylabel("Salary ($)")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "04_scatter_experience_salary.png"))
plt.close()
print("  ✓ Saved: 04_scatter_experience_salary.png")

# ----------------------------------------------------------
# CHART 5 — Pie / Donut Chart: Market Share
# ----------------------------------------------------------
companies  = ["Company A", "Company B", "Company C", "Company D", "Others"]
shares     = [35, 25, 18, 12, 10]
explode    = (0.05, 0, 0, 0, 0)
colors_pie = ["#2196F3","#FF5722","#4CAF50","#FF9800","#9E9E9E"]

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 5))

# Standard pie
ax1.pie(shares, labels=companies, autopct="%1.1f%%", startangle=140,
        explode=explode, colors=colors_pie, wedgeprops={"edgecolor":"white","linewidth":1.5})
ax1.set_title("Pie Chart — Market Share", fontweight="bold")

# Donut
wedges, _, autotexts = ax2.pie(
    shares, labels=companies, autopct="%1.1f%%", startangle=140,
    colors=colors_pie, pctdistance=0.8,
    wedgeprops={"edgecolor":"white", "linewidth":1.5, "width":0.5}
)
ax2.text(0, 0, "100%\nTotal", ha="center", va="center", fontsize=12, fontweight="bold")
ax2.set_title("Donut Chart — Market Share", fontweight="bold")

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "05_pie_donut_market_share.png"))
plt.close()
print("  ✓ Saved: 05_pie_donut_market_share.png")

# ----------------------------------------------------------
# CHART 6 — Box Plot: Salary Distribution by Department
# ----------------------------------------------------------
depts  = ["Engineering", "Marketing", "HR", "Finance", "Operations"]
salary_data = [
    np.random.normal(95000, 18000, 80),
    np.random.normal(72000, 12000, 60),
    np.random.normal(68000, 10000, 50),
    np.random.normal(85000, 15000, 70),
    np.random.normal(60000, 9000,  55),
]

fig, ax = plt.subplots(figsize=(10, 6))
bp = ax.boxplot(salary_data, labels=depts, patch_artist=True,
                notch=True, vert=True,
                medianprops={"color":"white","linewidth":2.5})

box_colors = ["#42A5F5","#EF5350","#66BB6A","#AB47BC","#FFA726"]
for patch, color in zip(bp["boxes"], box_colors):
    patch.set_facecolor(color)
    patch.set_alpha(0.75)

ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"${x/1000:.0f}K"))
ax.set_title("Salary Distribution by Department", fontsize=14, fontweight="bold", pad=12)
ax.set_xlabel("Department")
ax.set_ylabel("Annual Salary ($)")
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "06_boxplot_salary_dept.png"))
plt.close()
print("  ✓ Saved: 06_boxplot_salary_dept.png")

# ----------------------------------------------------------
# CHART 7 — Heatmap: Correlation Matrix (Manual)
# ----------------------------------------------------------
features = ["Age", "Salary", "Experience", "Performance", "Satisfaction"]
corr_matrix = np.array([
    [1.00,  0.45,  0.72,  0.30, -0.15],
    [0.45,  1.00,  0.61,  0.38, -0.10],
    [0.72,  0.61,  1.00,  0.25, -0.08],
    [0.30,  0.38,  0.25,  1.00,  0.55],
    [-0.15,-0.10, -0.08,  0.55,  1.00],
])

fig, ax = plt.subplots(figsize=(7, 6))
im = ax.imshow(corr_matrix, cmap="RdYlGn", vmin=-1, vmax=1, aspect="auto")
cbar = plt.colorbar(im, ax=ax, shrink=0.8)
cbar.set_label("Correlation Coefficient", fontsize=10)

ax.set_xticks(range(len(features)))
ax.set_yticks(range(len(features)))
ax.set_xticklabels(features, rotation=30, ha="right", fontsize=10)
ax.set_yticklabels(features, fontsize=10)

for i in range(len(features)):
    for j in range(len(features)):
        color = "white" if abs(corr_matrix[i, j]) > 0.6 else "black"
        ax.text(j, i, f"{corr_matrix[i,j]:.2f}", ha="center", va="center",
                fontsize=9, fontweight="bold", color=color)

ax.set_title("Correlation Matrix — Employee Features", fontsize=13, fontweight="bold", pad=12)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "07_heatmap_correlation.png"))
plt.close()
print("  ✓ Saved: 07_heatmap_correlation.png")

# ----------------------------------------------------------
# CHART 8 — Multi-Panel Dashboard (GridSpec)
# ----------------------------------------------------------
dates   = pd.date_range("2024-01-01", periods=90, freq="D")
price   = 100 + np.cumsum(np.random.normal(0.2, 1.5, 90))
volume  = np.random.randint(1_000_000, 5_000_000, 90)
returns = np.diff(price) / price[:-1] * 100

fig = plt.figure(figsize=(14, 9))
fig.suptitle("Stock Analytics Dashboard", fontsize=16, fontweight="bold", y=0.98)
gs = gridspec.GridSpec(3, 2, figure=fig, hspace=0.45, wspace=0.35)

# Price chart
ax1 = fig.add_subplot(gs[0, :])
ax1.plot(dates, price, color="#2196F3", linewidth=1.5)
ax1.fill_between(dates, price, price.min(), alpha=0.1, color="#2196F3")
ax1.set_title("Price History (90 Days)")
ax1.set_ylabel("Price ($)")
ax1.tick_params(axis="x", rotation=30)

# Volume bars
ax2 = fig.add_subplot(gs[1, 0])
bar_colors = ["#4CAF50" if p2 > p1 else "#EF5350"
              for p1, p2 in zip(price[:-1], price[1:])]
ax2.bar(dates[1:], volume[1:], color=bar_colors, width=0.9, alpha=0.8)
ax2.yaxis.set_major_formatter(mticker.FuncFormatter(lambda x, _: f"{x/1e6:.1f}M"))
ax2.set_title("Daily Volume")
ax2.set_ylabel("Volume")
ax2.tick_params(axis="x", rotation=30)

# Daily returns
ax3 = fig.add_subplot(gs[1, 1])
ret_colors = ["#4CAF50" if r > 0 else "#EF5350" for r in returns]
ax3.bar(dates[1:], returns, color=ret_colors, width=0.9, alpha=0.85)
ax3.axhline(0, color="black", linewidth=0.8)
ax3.set_title("Daily Returns (%)")
ax3.set_ylabel("Return %")
ax3.tick_params(axis="x", rotation=30)

# Return distribution
ax4 = fig.add_subplot(gs[2, 0])
ax4.hist(returns, bins=20, color="#9C27B0", edgecolor="white", alpha=0.8)
ax4.axvline(returns.mean(), color="orange", linewidth=2,
            label=f"Mean={returns.mean():.2f}%")
ax4.set_title("Return Distribution")
ax4.set_xlabel("Return %")
ax4.legend(fontsize=9)

# Rolling 10-day std (volatility)
ax5 = fig.add_subplot(gs[2, 1])
rolling_vol = pd.Series(returns).rolling(10).std()
ax5.plot(range(len(rolling_vol)), rolling_vol, color="#FF5722", linewidth=1.5)
ax5.fill_between(range(len(rolling_vol)), rolling_vol, alpha=0.2, color="#FF5722")
ax5.set_title("Rolling 10-Day Volatility")
ax5.set_xlabel("Trading Day")
ax5.set_ylabel("Std Dev (%)")

plt.savefig(os.path.join(OUTPUT_DIR, "08_dashboard_stock.png"), bbox_inches="tight")
plt.close()
print("  ✓ Saved: 08_dashboard_stock.png")

# ----------------------------------------------------------
print("\n" + "=" * 60)
print(f"  All charts saved to: {os.path.abspath(OUTPUT_DIR)}")
print("  Matplotlib Visualisation — COMPLETE")
print("=" * 60)
