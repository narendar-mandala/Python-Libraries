# ============================================================
#  06 - Plotly Interactive Visualisations
# ============================================================
# Author  : Narendar Mandala
# Purpose : Build interactive, publication-quality charts with
#           Plotly Express and Graph Objects for dashboards
#           and web-based data storytelling.
# Dataset : Plotly built-in datasets + synthetic data
# Output  : HTML files in ../outputs/ — open in browser
# Run     : python 06_plotly_interactive.py
# ============================================================

import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import pandas as pd
import numpy as np
import os

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

np.random.seed(42)

print("[ Plotly ] Generating interactive HTML charts…\n")


def save(fig, filename, title):
    """Save a Plotly figure as a self-contained HTML file."""
    path = os.path.join(OUTPUT_DIR, filename)
    fig.write_html(path, include_plotlyjs="cdn")
    print(f"  ✓ {title} → {filename}")


# ----------------------------------------------------------
# CHART 1 — Animated Scatter: Gapminder Life Expectancy
# ----------------------------------------------------------
gapminder = px.data.gapminder()

fig = px.scatter(
    gapminder,
    x="gdpPercap", y="lifeExp",
    animation_frame="year",
    animation_group="country",
    size="pop", color="continent",
    hover_name="country",
    log_x=True, size_max=55,
    range_x=[100, 100000],
    range_y=[20, 95],
    color_discrete_sequence=px.colors.qualitative.Set1,
    title="🌍 Gapminder: GDP per Capita vs Life Expectancy (1952–2007)",
    labels={"gdpPercap": "GDP per Capita (log)", "lifeExp": "Life Expectancy (years)"},
    template="plotly_white",
)
fig.update_layout(
    title_font_size=16,
    showlegend=True,
    height=580,
)
save(fig, "17_plotly_gapminder_animated.html", "Gapminder Animated Scatter")

# ----------------------------------------------------------
# CHART 2 — Sunburst: Global GDP Hierarchy
# ----------------------------------------------------------
# World GDP by continent → region → country (top countries)
world = gapminder[gapminder["year"] == 2007].copy()
world["gdp_total"] = world["pop"] * world["gdpPercap"] / 1e9   # in $B

fig = px.sunburst(
    world,
    path=["continent", "country"],
    values="gdp_total",
    color="lifeExp",
    color_continuous_scale="RdYlGn",
    hover_data={"gdp_total": ":.1f"},
    title="🌐 Global GDP Sunburst — Continent → Country (2007)",
    labels={"gdp_total": "GDP ($B)", "lifeExp": "Life Exp."},
    template="plotly_white",
)
fig.update_layout(height=600, coloraxis_colorbar_title="Life Exp.")
save(fig, "18_plotly_sunburst_gdp.html", "Sunburst GDP")

# ----------------------------------------------------------
# CHART 3 — Candlestick: Stock Price Chart
# ----------------------------------------------------------
dates  = pd.date_range("2024-01-01", periods=120, freq="B")
close  = 150 + np.cumsum(np.random.normal(0.3, 2.5, 120))
open_  = close - np.random.uniform(-1.5, 1.5, 120)
high   = np.maximum(close, open_) + np.abs(np.random.normal(0, 1.2, 120))
low    = np.minimum(close, open_) - np.abs(np.random.normal(0, 1.2, 120))
volume = np.random.randint(1_000_000, 10_000_000, 120)

fig = make_subplots(rows=2, cols=1, shared_xaxes=True,
                    vertical_spacing=0.04,
                    row_heights=[0.7, 0.3])

# Candlestick
fig.add_trace(go.Candlestick(
    x=dates, open=open_, high=high, low=low, close=close,
    name="ACME Corp",
    increasing_line_color="#26A69A",
    decreasing_line_color="#EF5350",
), row=1, col=1)

# 20-day MA overlay
ma20 = pd.Series(close).rolling(20).mean()
fig.add_trace(go.Scatter(
    x=dates, y=ma20, name="MA(20)",
    line={"color": "#FF9800", "width": 1.8, "dash": "dot"},
), row=1, col=1)

# Volume bars
vol_colors = ["#26A69A" if c > o else "#EF5350" for c, o in zip(close, open_)]
fig.add_trace(go.Bar(
    x=dates, y=volume, name="Volume",
    marker_color=vol_colors, opacity=0.7,
), row=2, col=1)

fig.update_layout(
    title="📈 ACME Corp — Candlestick Chart with Volume (2024)",
    template="plotly_white",
    height=620,
    xaxis_rangeslider_visible=False,
    hovermode="x unified",
)
fig.update_yaxes(title_text="Price ($)", row=1, col=1)
fig.update_yaxes(title_text="Volume", row=2, col=1)
save(fig, "19_plotly_candlestick.html", "Candlestick + Volume")

# ----------------------------------------------------------
# CHART 4 — 3D Surface: Mathematical Function
# ----------------------------------------------------------
x = np.linspace(-5, 5, 80)
y = np.linspace(-5, 5, 80)
X, Y = np.meshgrid(x, y)
Z = np.sin(np.sqrt(X**2 + Y**2)) * np.cos(X * 0.5)   # ripple surface

fig = go.Figure(data=[go.Surface(
    z=Z, x=X, y=Y,
    colorscale="Viridis",
    contours_z={"show": True, "usecolormap": True, "highlightcolor": "white", "project_z": True},
)])
fig.update_layout(
    title="🎨 3D Surface: z = sin(√(x²+y²)) · cos(0.5x)",
    scene={"xaxis_title": "X", "yaxis_title": "Y", "zaxis_title": "Z"},
    template="plotly_white",
    height=600,
)
save(fig, "20_plotly_3d_surface.html", "3D Surface Plot")

# ----------------------------------------------------------
# CHART 5 — Sankey Diagram: Sales Funnel
# ----------------------------------------------------------
labels = ["Website Visitors", "Leads", "Qualified Leads",
          "Demo Requests", "Proposals Sent", "Closed Won", "Churned"]

fig = go.Figure(data=[go.Sankey(
    node={
        "pad": 15, "thickness": 25, "line": {"color": "black", "width": 0.5},
        "label": labels,
        "color": ["#42A5F5","#66BB6A","#FFA726","#EF5350","#AB47BC","#26A69A","#78909C"],
    },
    link={
        "source": [0, 0, 1, 1, 2, 2, 3, 3, 4, 4],
        "target": [1, 6, 2, 6, 3, 6, 4, 6, 5, 6],
        "value" : [5000, 45000, 2500, 2500, 1200, 1300, 800, 400, 400, 400],
        "color" : ["rgba(66,165,245,0.4)","rgba(120,144,156,0.3)",
                   "rgba(102,187,106,0.4)","rgba(120,144,156,0.3)",
                   "rgba(255,167,38,0.4)", "rgba(120,144,156,0.3)",
                   "rgba(239,83,80,0.4)", "rgba(120,144,156,0.3)",
                   "rgba(171,71,188,0.4)","rgba(120,144,156,0.3)"],
    }
)])
fig.update_layout(
    title_text="🔄 Sales Funnel — Sankey Diagram",
    title_font_size=16,
    height=500,
    template="plotly_white",
)
save(fig, "21_plotly_sankey_funnel.html", "Sankey Sales Funnel")

# ----------------------------------------------------------
# CHART 6 — Choropleth: World Map
# ----------------------------------------------------------
# Use gapminder 2007 for GDP per capita by country
world2007 = gapminder[gapminder["year"] == 2007]

fig = px.choropleth(
    world2007,
    locations="iso_alpha",
    color="gdpPercap",
    hover_name="country",
    color_continuous_scale="Plasma",
    range_color=[0, 50000],
    labels={"gdpPercap": "GDP per Capita ($)"},
    title="🗺️ World GDP per Capita (2007)",
    template="plotly_white",
)
fig.update_layout(height=500,
                  geo={"showframe": False, "showcoastlines": True})
save(fig, "22_plotly_choropleth_gdp.html", "Choropleth World GDP")

# ----------------------------------------------------------
# CHART 7 — Multi-trace Interactive Dashboard
# ----------------------------------------------------------
# Simulate monthly KPIs for an e-commerce company
months = ["Jan","Feb","Mar","Apr","May","Jun",
          "Jul","Aug","Sep","Oct","Nov","Dec"]

revenue  = [120, 135, 142, 155, 148, 170, 165, 180, 195, 188, 210, 245]
orders   = [1200,1350,1420,1550,1480,1700,1650,1800,1950,1880,2100,2450]
avg_val  = [r/o for r, o in zip(revenue, orders)]
customers= [800, 900, 950, 1050,1000,1150,1100,1200,1300,1250,1400,1650]

fig = make_subplots(
    rows=2, cols=2,
    subplot_titles=("Monthly Revenue ($K)", "Order Volume",
                    "Avg Order Value ($)", "Active Customers"),
    vertical_spacing=0.18, horizontal_spacing=0.12,
)

# Revenue
fig.add_trace(go.Scatter(
    x=months, y=revenue, mode="lines+markers",
    name="Revenue", line={"color":"#2196F3","width":2.5},
    fill="tozeroy", fillcolor="rgba(33,150,243,0.1)",
), row=1, col=1)

# Orders
fig.add_trace(go.Bar(
    x=months, y=orders, name="Orders",
    marker_color="#4CAF50", opacity=0.8,
), row=1, col=2)

# Avg order value
fig.add_trace(go.Scatter(
    x=months, y=[round(v, 2) for v in avg_val],
    mode="lines+markers+text",
    name="Avg Order $",
    line={"color":"#FF5722","width":2},
    text=[f"${v:.0f}" for v in avg_val],
    textposition="top center",
    textfont={"size": 9},
), row=2, col=1)

# Customers
fig.add_trace(go.Scatter(
    x=months, y=customers, mode="lines+markers",
    name="Customers", line={"color":"#9C27B0","width":2.5},
    fill="tonexty", fillcolor="rgba(156,39,176,0.08)",
), row=2, col=2)

fig.update_layout(
    title_text="📊 E-Commerce KPI Dashboard (Interactive)",
    title_font_size=16,
    height=640,
    template="plotly_white",
    showlegend=False,
    hovermode="x unified",
)
save(fig, "23_plotly_kpi_dashboard.html", "E-Commerce KPI Dashboard")

# ----------------------------------------------------------
# CHART 8 — Treemap: Tech Company Market Cap
# ----------------------------------------------------------
tech_data = pd.DataFrame([
    {"company":"Apple",     "sector":"Consumer Tech","sub":"Devices",  "mktcap":3000},
    {"company":"Microsoft", "sector":"Enterprise",   "sub":"Cloud",    "mktcap":2800},
    {"company":"Nvidia",    "sector":"Semiconductors","sub":"GPU",     "mktcap":2200},
    {"company":"Alphabet",  "sector":"Ad-Tech",      "sub":"Search",   "mktcap":2000},
    {"company":"Amazon",    "sector":"Consumer Tech", "sub":"Cloud",   "mktcap":1900},
    {"company":"Meta",      "sector":"Ad-Tech",       "sub":"Social",  "mktcap":1400},
    {"company":"TSMC",      "sector":"Semiconductors","sub":"Fab",     "mktcap":900},
    {"company":"Tesla",     "sector":"EV",            "sub":"Auto",    "mktcap":700},
    {"company":"Samsung",   "sector":"Consumer Tech","sub":"Devices",  "mktcap":450},
    {"company":"ASML",      "sector":"Semiconductors","sub":"Equipment","mktcap":350},
])

fig = px.treemap(
    tech_data,
    path=["sector","company"],
    values="mktcap",
    color="mktcap",
    color_continuous_scale="Blues",
    title="🏢 Tech Giants — Market Cap Treemap ($B)",
    labels={"mktcap": "Market Cap ($B)"},
    template="plotly_white",
)
fig.update_traces(textfont_size=13)
fig.update_layout(height=520, coloraxis_colorbar_title="$B")
save(fig, "24_plotly_treemap_tech.html", "Treemap Tech Market Cap")

# ----------------------------------------------------------
print("\n" + "=" * 60)
print(f"  All HTML files saved to: {os.path.abspath(OUTPUT_DIR)}")
print("  Open the .html files in any browser to interact!")
print("  Plotly Interactive Visualisations — COMPLETE")
print("=" * 60)
