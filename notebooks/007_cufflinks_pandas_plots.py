# ============================================================
#  07 - Cufflinks — Plotly Directly from Pandas DataFrames
# ============================================================
# Author  : Narendar Mandala
# Purpose : Use Cufflinks to generate interactive Plotly charts
#           directly from Pandas DataFrames with .iplot() — the
#           fastest path from raw data to interactive charts.
# Note    : Cufflinks wraps Plotly; charts saved as HTML files.
#           In Jupyter notebooks, call cf.go_offline() once and
#           all .iplot() calls render inline automatically.
# Output  : HTML files in ../outputs/
# Run     : python 07_cufflinks_pandas_plots.py
# ============================================================

# ── Installation note ───────────────────────────────────────
# pip install cufflinks plotly pandas numpy
# In Jupyter: import cufflinks as cf; cf.go_offline()
# ────────────────────────────────────────────────────────────

import cufflinks as cf
import plotly.io as pio
import pandas as pd
import numpy as np
import os

# Switch Cufflinks to offline mode (no internet required)
cf.go_offline()
cf.set_config_file(offline=True, world_readable=True)

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

np.random.seed(42)

print("[ Cufflinks ] Generating charts via .iplot()…\n")


def save_fig(fig, filename, title):
    """Save a cufflinks/plotly figure as HTML."""
    path = os.path.join(OUTPUT_DIR, filename)
    fig.write_html(path, include_plotlyjs="cdn")
    print(f"  ✓ {title} → {filename}")


# ── Helper: .iplot() returns a Figure when asFigure=True ──
# All charts below use this pattern.

# ----------------------------------------------------------
# DATASET SETUP — Monthly Sales Data
# ----------------------------------------------------------
months = pd.date_range("2023-01-01", periods=24, freq="ME")

sales_df = pd.DataFrame({
    "Electronics" : np.random.randint(300, 600, 24),
    "Clothing"    : np.random.randint(150, 350, 24),
    "Home & Garden": np.random.randint(100, 250, 24),
    "Sports"      : np.random.randint(80,  200, 24),
}, index=months)

# Add seasonality bump in Q4
sales_df.loc[sales_df.index.month.isin([11, 12]), "Electronics"] += 150
sales_df.loc[sales_df.index.month.isin([11, 12]), "Clothing"]   += 80

print("Monthly Sales DataFrame (first 6 rows):\n", sales_df.head(6))
print(f"\nShape: {sales_df.shape}")

# ----------------------------------------------------------
# CHART 1 — Line Chart: Multi-Column Time-Series
# ----------------------------------------------------------
fig = sales_df.iplot(
    kind="scatter",
    mode="lines+markers",
    title="📊 Monthly Sales by Category (Cufflinks Line Chart)",
    xTitle="Month", yTitle="Units Sold",
    theme="white",
    colors=["#2196F3","#E53935","#43A047","#FF9800"],
    width=2,
    asFigure=True,
)
save_fig(fig, "25_cf_line_sales_trend.html", "Cufflinks Line Chart")

# ----------------------------------------------------------
# CHART 2 — Bar Chart: Quarterly Totals
# ----------------------------------------------------------
quarterly = sales_df.resample("QE").sum()
quarterly.index = [f"Q{q} {y}" for y, q in zip(quarterly.index.year,
                                                  quarterly.index.quarter)]

fig = quarterly.iplot(
    kind="bar",
    title="📦 Quarterly Sales Totals (Grouped Bar)",
    xTitle="Quarter", yTitle="Units Sold",
    theme="white",
    colors=["#2196F3","#E53935","#43A047","#FF9800"],
    asFigure=True,
)
save_fig(fig, "26_cf_bar_quarterly.html", "Cufflinks Grouped Bar")

# ----------------------------------------------------------
# CHART 3 — Stacked Bar
# ----------------------------------------------------------
fig = quarterly.iplot(
    kind="bar",
    barmode="stack",
    title="📦 Quarterly Sales — Stacked Bar",
    xTitle="Quarter", yTitle="Total Units Sold",
    theme="white",
    colors=["#2196F3","#E53935","#43A047","#FF9800"],
    asFigure=True,
)
save_fig(fig, "27_cf_stacked_bar.html", "Cufflinks Stacked Bar")

# ----------------------------------------------------------
# CHART 4 — Area Chart
# ----------------------------------------------------------
fig = sales_df.iplot(
    kind="area",
    fill=True,
    title="🌊 Monthly Sales — Area Chart",
    xTitle="Month", yTitle="Units Sold",
    theme="pearl",
    asFigure=True,
)
save_fig(fig, "28_cf_area_chart.html", "Cufflinks Area Chart")

# ----------------------------------------------------------
# CHART 5 — Histogram: Score Distributions
# ----------------------------------------------------------
np.random.seed(7)
scores_df = pd.DataFrame({
    "Math"    : np.random.normal(72, 15, 500).clip(0, 100).round(1),
    "Science" : np.random.normal(78, 12, 500).clip(0, 100).round(1),
    "English" : np.random.normal(68, 18, 500).clip(0, 100).round(1),
    "History" : np.random.normal(75, 14, 500).clip(0, 100).round(1),
})

fig = scores_df.iplot(
    kind="histogram",
    bins=30,
    barmode="overlay",
    opacity=0.65,
    title="📚 Student Score Distributions by Subject",
    xTitle="Score", yTitle="Count",
    theme="white",
    colors=["#2196F3","#E53935","#43A047","#9C27B0"],
    asFigure=True,
)
save_fig(fig, "29_cf_histogram_scores.html", "Cufflinks Histogram")

# ----------------------------------------------------------
# CHART 6 — Box Plot: Score Distributions
# ----------------------------------------------------------
fig = scores_df.iplot(
    kind="box",
    title="📊 Score Distribution — Box Plot by Subject",
    yTitle="Score",
    theme="white",
    colors=["#2196F3","#E53935","#43A047","#9C27B0"],
    asFigure=True,
)
save_fig(fig, "30_cf_boxplot_scores.html", "Cufflinks Box Plot")

# ----------------------------------------------------------
# CHART 7 — Scatter: Salary vs Experience
# ----------------------------------------------------------
n_emp = 200
emp_df = pd.DataFrame({
    "experience" : np.random.randint(1, 20, n_emp),
    "salary_k"   : np.nan,
    "performance": np.random.randint(60, 100, n_emp),
})
emp_df["salary_k"] = (45 + emp_df["experience"] * 4.5
                       + np.random.normal(0, 8, n_emp)).round(1)

fig = emp_df.iplot(
    kind="scatter",
    x="experience",
    y="salary_k",
    mode="markers",
    size=8,
    title="💼 Experience vs Salary",
    xTitle="Years of Experience",
    yTitle="Salary ($K)",
    theme="white",
    colors=["#7E57C2"],
    asFigure=True,
)
save_fig(fig, "31_cf_scatter_salary.html", "Cufflinks Scatter")

# ----------------------------------------------------------
# CHART 8 — Bubble Chart: Country GDP/Life-Exp/Population
# ----------------------------------------------------------
bubble_df = pd.DataFrame({
    "country"    : ["USA","China","India","Germany","Japan",
                    "Brazil","UK","France","Canada","Australia"],
    "gdp_per_cap": [65000, 12000, 2100, 51000, 40000,
                    8600, 47000, 43000, 52000, 54000],
    "life_exp"   : [79, 77, 70, 82, 84, 76, 81, 83, 83, 83],
    "population" : [331, 1400, 1380, 83, 126, 213, 67, 67, 38, 26],
})

fig = bubble_df.iplot(
    kind="bubble",
    x="gdp_per_cap",
    y="life_exp",
    size="population",
    text="country",
    title="🌍 GDP per Capita vs Life Expectancy (bubble = population M)",
    xTitle="GDP per Capita ($)",
    yTitle="Life Expectancy (years)",
    theme="white",
    colors=["#2196F3"],
    asFigure=True,
)
save_fig(fig, "32_cf_bubble_gdp_life.html", "Cufflinks Bubble Chart")

# ----------------------------------------------------------
# CHART 9 — Spread / OHLC using a stock-like DataFrame
# ----------------------------------------------------------
trading_days = pd.date_range("2024-01-01", periods=60, freq="B")
price = 200 + np.cumsum(np.random.normal(0.4, 3, 60))
stock_ohlc = pd.DataFrame({
    "Open" : price - np.abs(np.random.normal(0, 1, 60)),
    "High" : price + np.abs(np.random.normal(0, 2.5, 60)),
    "Low"  : price - np.abs(np.random.normal(0, 2.5, 60)),
    "Close": price,
}, index=trading_days).round(2)

fig = stock_ohlc[["High","Low","Close"]].iplot(
    kind="spread",
    title="📈 Stock Spread Chart — High / Low / Close",
    theme="white",
    colors=["#43A047","#E53935","#2196F3"],
    asFigure=True,
)
save_fig(fig, "33_cf_spread_stock.html", "Cufflinks Spread Chart")

# ----------------------------------------------------------
# CHART 10 — 3D Surface via Cufflinks
# ----------------------------------------------------------
x = np.linspace(-3, 3, 50)
y = np.linspace(-3, 3, 50)
X, Y = np.meshgrid(x, y)
Z = np.exp(-(X**2 + Y**2) / 2)    # 2D Gaussian (bell surface)

surface_df = pd.DataFrame(Z, index=np.round(y, 2),
                          columns=np.round(x, 2))

fig = surface_df.iplot(
    kind="surface",
    title="🎨 3D Bell Surface — Gaussian Distribution",
    colorscale="RdBu",
    asFigure=True,
)
save_fig(fig, "34_cf_3d_surface.html", "Cufflinks 3D Surface")

# ----------------------------------------------------------
print("\n" + "=" * 60)
print(f"  All HTML charts saved to: {os.path.abspath(OUTPUT_DIR)}")
print("  Open in any browser — charts are fully interactive!")
print("\n  Cufflinks Key Takeaways:")
print("  • .iplot() mirrors .plot() — minimal learning curve")
print("  • asFigure=True gives a Plotly Figure for customisation")
print("  • Perfect for Jupyter notebooks (inline rendering)")
print("  • Covers: line, bar, area, scatter, box, histogram,")
print("    bubble, spread, surface, heatmap, and more")
print("\n  Cufflinks Tutorial — COMPLETE")
print("=" * 60)
