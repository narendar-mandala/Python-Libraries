# ============================================================
#  05 - Seaborn Statistical Visualisation
# ============================================================
# Author  : Narendar Mandala
# Purpose : High-level statistical charts with Seaborn for
#           EDA, feature understanding, and model diagnostics.
# Dataset : Seaborn built-in datasets + synthetic employee data
# Output  : Saves charts to ../outputs/ folder
# Run     : python 05_seaborn_statistical_viz.py
# ============================================================

import matplotlib
matplotlib.use("Agg")

import seaborn as sns
import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import os

# ----------------------------------------------------------
# Setup
# ----------------------------------------------------------
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

sns.set_theme(style="whitegrid", palette="muted", font_scale=1.1)

print("[ Seaborn ] Loading datasets…")

# Built-in datasets
tips     = sns.load_dataset("tips")
iris     = sns.load_dataset("iris")
titanic  = sns.load_dataset("titanic")
diamonds = sns.load_dataset("diamonds").sample(3000, random_state=42)
penguins = sns.load_dataset("penguins").dropna()

print(f"  tips: {tips.shape}  | iris: {iris.shape}  | titanic: {titanic.shape}")
print(f"  diamonds: {diamonds.shape}  | penguins: {penguins.shape}")

# ----------------------------------------------------------
# CHART 1 — Distribution Plots: Tips
# ----------------------------------------------------------
fig, axes = plt.subplots(1, 3, figsize=(15, 5))
fig.suptitle("Tip Amount — Distribution Analysis", fontsize=14, fontweight="bold")

# Histogram + KDE
sns.histplot(tips["tip"], bins=20, kde=True, ax=axes[0], color="#5C6BC0")
axes[0].set_title("Histogram + KDE")

# ECDF
sns.ecdfplot(tips["tip"], ax=axes[1], color="#E53935", linewidth=2)
axes[1].set_title("ECDF")

# Box + strip overlaid
sns.boxplot(y=tips["tip"], ax=axes[2], color="#43A047", width=0.4)
sns.stripplot(y=tips["tip"], ax=axes[2], color="black", alpha=0.3, size=3, jitter=True)
axes[2].set_title("Box + Strip Plot")

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "09_seaborn_dist_tips.png"))
plt.close()
print("  ✓ Saved: 09_seaborn_dist_tips.png")

# ----------------------------------------------------------
# CHART 2 — Categorical Plots
# ----------------------------------------------------------
fig, axes = plt.subplots(2, 2, figsize=(14, 10))
fig.suptitle("Tips Dataset — Categorical Analysis", fontsize=15, fontweight="bold")

# Bar chart: mean tip by day
sns.barplot(data=tips, x="day", y="tip", hue="sex",
            palette="Set1", ax=axes[0, 0], capsize=0.05)
axes[0, 0].set_title("Average Tip by Day & Gender")

# Violin plot: tip by smoking / non-smoking
sns.violinplot(data=tips, x="smoker", y="tip", hue="sex",
               split=True, palette="husl", ax=axes[0, 1], inner="quart")
axes[0, 1].set_title("Tip Distribution — Smoker vs Non-Smoker")

# Point plot: total bill by day and time
sns.pointplot(data=tips, x="day", y="total_bill", hue="time",
              ax=axes[1, 0], markers=["o","s"], linestyles=["-","--"])
axes[1, 0].set_title("Avg Total Bill by Day & Meal Time")

# Count plot: number of bills per day
sns.countplot(data=tips, x="day", hue="time", palette="pastel", ax=axes[1, 1])
axes[1, 1].set_title("Transaction Count by Day")

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "10_seaborn_categorical_tips.png"))
plt.close()
print("  ✓ Saved: 10_seaborn_categorical_tips.png")

# ----------------------------------------------------------
# CHART 3 — Pair Plot: Iris Dataset
# ----------------------------------------------------------
g = sns.pairplot(iris, hue="species", diag_kind="kde",
                 plot_kws={"alpha": 0.6, "s": 40},
                 palette={"setosa":"#E53935","versicolor":"#1E88E5","virginica":"#43A047"})
g.fig.suptitle("Iris Dataset — Pair Plot", y=1.02, fontsize=14, fontweight="bold")
plt.savefig(os.path.join(OUTPUT_DIR, "11_seaborn_pairplot_iris.png"), bbox_inches="tight")
plt.close()
print("  ✓ Saved: 11_seaborn_pairplot_iris.png")

# ----------------------------------------------------------
# CHART 4 — Heatmap: Correlation (Iris)
# ----------------------------------------------------------
fig, ax = plt.subplots(figsize=(7, 5))
corr = iris.drop("species", axis=1).corr()
mask = np.triu(np.ones_like(corr, dtype=bool))   # hide upper triangle

sns.heatmap(corr, annot=True, fmt=".2f", cmap="coolwarm",
            mask=mask, ax=ax, linewidths=0.5,
            vmin=-1, vmax=1, annot_kws={"size": 11})
ax.set_title("Iris — Feature Correlation Heatmap", fontsize=13, fontweight="bold", pad=12)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "12_seaborn_heatmap_iris.png"))
plt.close()
print("  ✓ Saved: 12_seaborn_heatmap_iris.png")

# ----------------------------------------------------------
# CHART 5 — Scatter / Regression Plot: Diamonds
# ----------------------------------------------------------
fig, axes = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle("Diamond Price Analysis", fontsize=14, fontweight="bold")

# lmplot-style scatter (manual) with regression line
sns.regplot(data=diamonds, x="carat", y="price", ax=axes[0],
            scatter_kws={"alpha": 0.2, "s": 20, "color": "#7E57C2"},
            line_kws={"color": "#E53935", "linewidth": 2.5})
axes[0].set_title("Carat vs Price with Regression")
axes[0].yaxis.set_major_formatter(
    plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))

# Median price by cut
cut_order = ["Fair","Good","Very Good","Premium","Ideal"]
sns.barplot(data=diamonds, x="cut", y="price", order=cut_order,
            estimator=np.median, palette="magma", ax=axes[1],
            errorbar=("ci", 95))
axes[1].set_title("Median Price by Diamond Cut")
axes[1].yaxis.set_major_formatter(
    plt.FuncFormatter(lambda x, _: f"${x:,.0f}"))
axes[1].tick_params(axis="x", rotation=15)

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "13_seaborn_diamonds.png"))
plt.close()
print("  ✓ Saved: 13_seaborn_diamonds.png")

# ----------------------------------------------------------
# CHART 6 — Titanic Survival Analysis
# ----------------------------------------------------------
fig, axes = plt.subplots(1, 3, figsize=(16, 6))
fig.suptitle("Titanic Survival Analysis", fontsize=14, fontweight="bold")

# Survival by class
sns.barplot(data=titanic, x="class", y="survived", hue="sex",
            palette={"male":"#42A5F5","female":"#EF5350"},
            capsize=0.08, ax=axes[0])
axes[0].set_title("Survival Rate by Class & Sex")
axes[0].set_ylabel("Survival Rate")
axes[0].yaxis.set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x:.0%}"))

# Age distribution by survival
sns.kdeplot(data=titanic, x="age", hue="survived",
            fill=True, alpha=0.4, palette="Set1", ax=axes[1])
axes[1].set_title("Age Distribution by Survival")
axes[1].set_xlabel("Age")

# Embarkation port
embark = titanic.groupby(["embark_town","survived"]).size().unstack("survived")
embark.columns = ["Did Not Survive", "Survived"]
embark.plot(kind="bar", ax=axes[2], color=["#EF5350","#42A5F5"],
            edgecolor="white", rot=20)
axes[2].set_title("Survival by Embarkation Port")
axes[2].set_ylabel("Passenger Count")

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "14_seaborn_titanic_survival.png"))
plt.close()
print("  ✓ Saved: 14_seaborn_titanic_survival.png")

# ----------------------------------------------------------
# CHART 7 — FacetGrid: Penguins
# ----------------------------------------------------------
g = sns.FacetGrid(penguins, col="species", row="sex",
                  height=3.5, aspect=1.1, margin_titles=True,
                  palette="Set2")
g.map_dataframe(sns.scatterplot, x="bill_length_mm", y="flipper_length_mm",
                hue="island", alpha=0.7, s=50)
g.add_legend(title="Island")
g.set_axis_labels("Bill Length (mm)", "Flipper Length (mm)")
g.fig.suptitle("Palmer Penguins — FacetGrid by Species & Sex",
               fontsize=13, fontweight="bold", y=1.02)
plt.savefig(os.path.join(OUTPUT_DIR, "15_seaborn_facet_penguins.png"),
            bbox_inches="tight")
plt.close()
print("  ✓ Saved: 15_seaborn_facet_penguins.png")

# ----------------------------------------------------------
# CHART 8 — Clustermap: Employee Attributes
# ----------------------------------------------------------
np.random.seed(7)
n = 30
emp_data = pd.DataFrame({
    "Salary"     : np.random.randint(50, 120, n),
    "Experience" : np.random.randint(1, 15, n),
    "Performance": np.random.randint(60, 100, n),
    "Satisfaction": np.random.randint(40, 100, n),
    "Overtime_h" : np.random.randint(0, 20, n),
    "Certifications": np.random.randint(0, 8, n),
})

# Normalise for clustering
from sklearn.preprocessing import StandardScaler
scaler = StandardScaler()
scaled = pd.DataFrame(scaler.fit_transform(emp_data),
                      columns=emp_data.columns)

g = sns.clustermap(scaled, cmap="vlag", figsize=(9, 8), dendrogram_ratio=0.15,
                   col_cluster=True, row_cluster=True,
                   linewidths=0, yticklabels=False,
                   cbar_kws={"label": "Z-Score"})
g.fig.suptitle("Employee Feature Clustermap", x=0.6, y=1.01,
               fontsize=13, fontweight="bold")
plt.savefig(os.path.join(OUTPUT_DIR, "16_seaborn_clustermap.png"),
            bbox_inches="tight")
plt.close()
print("  ✓ Saved: 16_seaborn_clustermap.png")

# ----------------------------------------------------------
print("\n" + "=" * 60)
print(f"  All charts saved to: {os.path.abspath(OUTPUT_DIR)}")
print("  Seaborn Statistical Visualisation — COMPLETE")
print("=" * 60)
