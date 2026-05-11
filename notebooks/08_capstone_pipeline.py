# ============================================================
#  08 - End-to-End Data Science Pipeline (Capstone)
# ============================================================
# Author  : Narendar Mandala
# Purpose : Bring all libraries together in a realistic
#           data science workflow:
#             1. Data generation & ingestion  (NumPy, Pandas)
#             2. Cleaning & feature engineering (Pandas, datetime)
#             3. EDA visualisation             (Matplotlib, Seaborn)
#             4. Statistical analysis          (NumPy, SciPy)
#             5. ML: preprocessing + modelling (Sklearn)
#             6. Interactive reporting         (Plotly)
# Dataset : Synthetic customer churn dataset
# Run     : python 08_capstone_pipeline.py
# ============================================================

import matplotlib
matplotlib.use("Agg")

import numpy  as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import datetime as dt
import os

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.preprocessing   import StandardScaler, LabelEncoder
from sklearn.linear_model    import LogisticRegression
from sklearn.ensemble        import RandomForestClassifier, GradientBoostingClassifier
from sklearn.metrics         import (classification_report, confusion_matrix,
                                     roc_auc_score, roc_curve)
from scipy                   import stats

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "..", "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

np.random.seed(42)
sns.set_theme(style="whitegrid", palette="muted", font_scale=1.05)

print("=" * 60)
print("  Customer Churn Prediction — Data Science Pipeline")
print("=" * 60)

# ──────────────────────────────────────────────────────────
# STEP 1: GENERATE SYNTHETIC DATASET
# ──────────────────────────────────────────────────────────
print("\n[ STEP 1 ] Generating synthetic customer dataset…")

N = 5000

age           = np.random.randint(18, 72, N)
tenure_months = np.random.randint(1, 72, N)
monthly_charge= np.round(np.random.uniform(20, 120, N), 2)
num_products  = np.random.choice([1, 2, 3, 4], N, p=[0.35, 0.35, 0.20, 0.10])
support_calls = np.random.poisson(2, N)
contract_type = np.random.choice(["Month-to-Month","One Year","Two Year"],
                                  N, p=[0.55, 0.25, 0.20])
internet_svc  = np.random.choice(["DSL","Fiber","None"], N, p=[0.35, 0.45, 0.20])
has_tech_supp = np.random.choice([0, 1], N, p=[0.55, 0.45])
payment_method= np.random.choice(["Electronic Check","Mailed Check",
                                   "Bank Transfer","Credit Card"],
                                  N, p=[0.35, 0.20, 0.25, 0.20])
signup_date   = [dt.date(2019, 1, 1) + dt.timedelta(
                    days=np.random.randint(0, 1460)) for _ in range(N)]

# Realistic churn probability based on features
churn_prob = (
    0.05                                                 # base
    + 0.25 * (contract_type == "Month-to-Month")
    + 0.15 * (internet_svc  == "Fiber")
    - 0.15 * has_tech_supp
    - 0.003 * tenure_months
    + 0.002 * support_calls
    + 0.001 * monthly_charge
    - 0.02  * num_products
).clip(0.02, 0.88)

churn = np.random.binomial(1, churn_prob, N)

df = pd.DataFrame({
    "customer_id"   : [f"CUST-{i:05d}" for i in range(N)],
    "age"           : age,
    "tenure_months" : tenure_months,
    "monthly_charge": monthly_charge,
    "num_products"  : num_products,
    "support_calls" : support_calls,
    "contract_type" : contract_type,
    "internet_svc"  : internet_svc,
    "has_tech_support": has_tech_supp,
    "payment_method": payment_method,
    "signup_date"   : pd.to_datetime(signup_date),
    "churn"         : churn,
})

print(f"  Dataset shape  : {df.shape}")
print(f"  Churn rate     : {df['churn'].mean():.2%}")
print(df.head(4).to_string())

# ──────────────────────────────────────────────────────────
# STEP 2: DATA CLEANING & FEATURE ENGINEERING
# ──────────────────────────────────────────────────────────
print("\n[ STEP 2 ] Feature Engineering…")

df["total_charges"]   = (df["monthly_charge"] * df["tenure_months"]).round(2)
df["charges_per_prod"]= (df["monthly_charge"] / df["num_products"]).round(2)
df["signup_year"]     = df["signup_date"].dt.year
df["signup_quarter"]  = df["signup_date"].dt.quarter
df["tenure_band"]     = pd.cut(df["tenure_months"],
                                bins=[0, 12, 24, 48, 72],
                                labels=["0-1yr","1-2yr","2-4yr","4-6yr"])

print(f"  New columns: total_charges, charges_per_prod, signup_year, tenure_band")
print(f"  Missing values:\n{df.isnull().sum()[df.isnull().sum() > 0]}")

# ──────────────────────────────────────────────────────────
# STEP 3: EDA — VISUALISATIONS
# ──────────────────────────────────────────────────────────
print("\n[ STEP 3 ] Exploratory Data Analysis — Plotting…")

# --- EDA 1: Churn distribution & numeric distributions ---
fig, axes = plt.subplots(2, 3, figsize=(16, 9))
fig.suptitle("Customer Churn — EDA Overview", fontsize=15, fontweight="bold", y=0.98)

# Churn pie
churn_counts = df["churn"].value_counts()
axes[0,0].pie(churn_counts, labels=["Not Churned","Churned"],
              autopct="%1.1f%%", colors=["#42A5F5","#EF5350"],
              wedgeprops={"edgecolor":"white","linewidth":1.5},
              startangle=140)
axes[0,0].set_title("Class Balance")

# Tenure distribution by churn
df.groupby("churn")["tenure_months"].plot.kde(ax=axes[0,1], alpha=0.7,
                                              color=["#42A5F5","#EF5350"])
axes[0,1].legend(["Not Churned","Churned"])
axes[0,1].set_title("Tenure Distribution by Churn")
axes[0,1].set_xlabel("Tenure (months)")

# Monthly charge by churn
axes[0,2].boxplot(
    [df[df["churn"]==0]["monthly_charge"],
     df[df["churn"]==1]["monthly_charge"]],
    labels=["Not Churned","Churned"],
    patch_artist=True,
    boxprops={"facecolor":"#42A5F5","alpha":0.6},
    medianprops={"color":"white","linewidth":2},
)
axes[0,2].set_title("Monthly Charge Distribution")
axes[0,2].set_ylabel("Monthly Charge ($)")

# Churn rate by contract type
churn_by_contract = df.groupby("contract_type")["churn"].mean().sort_values()
axes[1,0].barh(churn_by_contract.index, churn_by_contract.values * 100,
               color=["#66BB6A","#FFA726","#EF5350"], edgecolor="white")
for i, v in enumerate(churn_by_contract.values * 100):
    axes[1,0].text(v + 0.5, i, f"{v:.1f}%", va="center", fontsize=9)
axes[1,0].set_title("Churn Rate by Contract Type")
axes[1,0].set_xlabel("Churn Rate (%)")

# Churn rate by internet service
churn_by_internet = df.groupby("internet_svc")["churn"].mean().sort_values()
axes[1,1].bar(churn_by_internet.index, churn_by_internet.values * 100,
              color=["#AB47BC","#5C6BC0","#26A69A"], edgecolor="white")
axes[1,1].set_title("Churn Rate by Internet Service")
axes[1,1].set_ylabel("Churn Rate (%)")
axes[1,1].set_ylim(0, 60)

# Support calls vs churn
axes[1,2].boxplot(
    [df[df["churn"]==0]["support_calls"],
     df[df["churn"]==1]["support_calls"]],
    labels=["Not Churned","Churned"],
    patch_artist=True,
    medianprops={"color":"white","linewidth":2},
)
axes[1,2].set_title("Support Calls vs Churn")
axes[1,2].set_ylabel("Support Calls")

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "35_capstone_eda_overview.png"), dpi=120)
plt.close()
print("  ✓ Saved: 35_capstone_eda_overview.png")

# --- EDA 2: Correlation Heatmap ---
numeric_cols = ["age","tenure_months","monthly_charge","num_products",
                "support_calls","has_tech_support","total_charges","churn"]
corr = df[numeric_cols].corr()

fig, ax = plt.subplots(figsize=(9, 7))
mask = np.triu(np.ones_like(corr, dtype=bool))
sns.heatmap(corr, annot=True, fmt=".2f", cmap="RdYlGn",
            mask=mask, ax=ax, linewidths=0.5,
            vmin=-1, vmax=1, annot_kws={"size":10})
ax.set_title("Feature Correlation Matrix", fontsize=14, fontweight="bold", pad=10)
plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "36_capstone_correlation.png"), dpi=120)
plt.close()
print("  ✓ Saved: 36_capstone_correlation.png")

# ──────────────────────────────────────────────────────────
# STEP 4: STATISTICAL TESTS
# ──────────────────────────────────────────────────────────
print("\n[ STEP 4 ] Statistical Hypothesis Testing…")

churned     = df[df["churn"]==1]["monthly_charge"]
not_churned = df[df["churn"]==0]["monthly_charge"]

t_stat, p_val = stats.ttest_ind(churned, not_churned)
print(f"  T-test: Monthly Charge (Churned vs Not)")
print(f"  t-statistic : {t_stat:.4f}")
print(f"  p-value     : {p_val:.2e}")
print(f"  Result      : {'Significant ✓' if p_val < 0.05 else 'Not Significant'}")

chi2, p_chi, dof, _ = stats.chi2_contingency(
    pd.crosstab(df["contract_type"], df["churn"]))
print(f"\n  Chi-Square: Contract Type vs Churn")
print(f"  chi2        : {chi2:.4f}")
print(f"  p-value     : {p_chi:.2e}")
print(f"  Result      : {'Significant ✓' if p_chi < 0.05 else 'Not Significant'}")

# ──────────────────────────────────────────────────────────
# STEP 5: MODEL TRAINING
# ──────────────────────────────────────────────────────────
print("\n[ STEP 5 ] Machine Learning — Model Training…")

# Encode categoricals
le = LabelEncoder()
df_ml = df.copy()
for col in ["contract_type","internet_svc","payment_method","tenure_band"]:
    df_ml[col] = le.fit_transform(df_ml[col].astype(str))

FEATURES = ["age","tenure_months","monthly_charge","num_products",
            "support_calls","has_tech_support","total_charges",
            "contract_type","internet_svc","payment_method",
            "charges_per_prod","signup_quarter"]

X = df_ml[FEATURES]
y = df_ml["churn"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.20, random_state=42, stratify=y)

scaler  = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test  = scaler.transform(X_test)

models = {
    "Logistic Regression" : LogisticRegression(max_iter=500, random_state=42),
    "Random Forest"        : RandomForestClassifier(n_estimators=150, random_state=42),
    "Gradient Boosting"    : GradientBoostingClassifier(n_estimators=150, random_state=42),
}

results = {}
for name, model in models.items():
    model.fit(X_train, y_train)
    proba    = model.predict_proba(X_test)[:, 1]
    auc      = roc_auc_score(y_test, proba)
    cv_score = cross_val_score(model, X_train, y_train, cv=5,
                                scoring="roc_auc").mean()
    results[name] = {"model": model, "proba": proba,
                     "auc": auc, "cv_auc": cv_score}
    print(f"  {name:22s} → AUC={auc:.4f}  CV-AUC={cv_score:.4f}")

best_name  = max(results, key=lambda k: results[k]["auc"])
best_model = results[best_name]["model"]
best_proba = results[best_name]["proba"]
print(f"\n  ★ Best model: {best_name}  (AUC={results[best_name]['auc']:.4f})")

# Classification report
best_pred = best_model.predict(X_test)
print(f"\n  Classification Report — {best_name}:\n")
print(classification_report(y_test, best_pred,
                             target_names=["Not Churned","Churned"]))

# ──────────────────────────────────────────────────────────
# STEP 6: MODEL EVALUATION PLOTS
# ──────────────────────────────────────────────────────────
print("[ STEP 6 ] Model Evaluation Plots…")

fig, axes = plt.subplots(1, 3, figsize=(17, 5))
fig.suptitle(f"Model Evaluation — {best_name}", fontsize=13, fontweight="bold")

# Confusion Matrix
cm = confusion_matrix(y_test, best_pred)
sns.heatmap(cm, annot=True, fmt="d", cmap="Blues", ax=axes[0],
            xticklabels=["Predicted: Stay","Predicted: Churn"],
            yticklabels=["Actual: Stay","Actual: Churn"])
axes[0].set_title("Confusion Matrix")

# ROC Curves — all models
for name, res in results.items():
    fpr, tpr, _ = roc_curve(y_test, res["proba"])
    axes[1].plot(fpr, tpr, label=f"{name} (AUC={res['auc']:.3f})", linewidth=2)
axes[1].plot([0,1],[0,1], "k--", linewidth=1, alpha=0.5, label="Random")
axes[1].set_title("ROC Curves")
axes[1].set_xlabel("False Positive Rate")
axes[1].set_ylabel("True Positive Rate")
axes[1].legend(fontsize=8)

# Feature Importance (Random Forest)
rf = results["Random Forest"]["model"]
# Refit on original (non-scaled) for interpretability
rf_raw = RandomForestClassifier(n_estimators=150, random_state=42)
rf_raw.fit(X_train, y_train)
importances = pd.Series(rf_raw.feature_importances_, index=FEATURES).sort_values()
importances.tail(10).plot.barh(ax=axes[2], color="#42A5F5", edgecolor="white")
axes[2].set_title("Top 10 Feature Importances")
axes[2].set_xlabel("Importance Score")

plt.tight_layout()
plt.savefig(os.path.join(OUTPUT_DIR, "37_capstone_model_eval.png"), dpi=120)
plt.close()
print("  ✓ Saved: 37_capstone_model_eval.png")

# ──────────────────────────────────────────────────────────
# STEP 7: INTERACTIVE PLOTLY EXECUTIVE DASHBOARD
# ──────────────────────────────────────────────────────────
print("[ STEP 7 ] Interactive Plotly Executive Dashboard…")

churn_by_contract_df = df.groupby("contract_type")["churn"].mean().reset_index()
churn_by_contract_df.columns = ["Contract", "ChurnRate"]
churn_by_contract_df["ChurnRate"] *= 100

tenure_churn = df.groupby(pd.cut(df["tenure_months"], bins=6))["churn"].mean() * 100

fig = make_subplots(
    rows=2, cols=3,
    subplot_titles=(
        "Churn Rate by Contract", "Churn Rate by Internet Svc",
        "Churn Rate by Tenure Band",
        "Monthly Charge vs Churn Prob", "ROC Curves (All Models)", "Feature Importance"
    ),
    vertical_spacing=0.22, horizontal_spacing=0.1,
)

# 1. Churn by contract
fig.add_trace(go.Bar(
    x=churn_by_contract_df["Contract"],
    y=churn_by_contract_df["ChurnRate"],
    marker_color=["#42A5F5","#FFA726","#EF5350"],
    name="Churn %",
    text=[f"{v:.1f}%" for v in churn_by_contract_df["ChurnRate"]],
    textposition="outside",
), row=1, col=1)

# 2. Churn by internet
inet_churn = df.groupby("internet_svc")["churn"].mean().reset_index()
fig.add_trace(go.Bar(
    x=inet_churn["internet_svc"],
    y=inet_churn["churn"] * 100,
    marker_color=["#AB47BC","#5C6BC0","#26A69A"],
    name="Churn % Internet",
    text=[f"{v:.1f}%" for v in inet_churn["churn"]*100],
    textposition="outside",
), row=1, col=2)

# 3. Churn by tenure band
tb = df.groupby("tenure_band")["churn"].mean() * 100
fig.add_trace(go.Scatter(
    x=[str(i) for i in tb.index],
    y=tb.values,
    mode="lines+markers",
    name="Churn % Tenure",
    line={"color":"#E53935","width":2.5},
    marker={"size":9},
), row=1, col=3)

# 4. Monthly charge scatter (sample)
sample = df.sample(500, random_state=1)
fig.add_trace(go.Scatter(
    x=sample["monthly_charge"],
    y=best_model.predict_proba(
        scaler.transform(df_ml.loc[sample.index, FEATURES])
    )[:, 1],
    mode="markers",
    marker={"color": sample["churn"], "colorscale":"RdBu_r",
            "size":5, "opacity":0.6,
            "colorbar":{"title":"Actual Churn","x":0.33,"len":0.4}},
    name="Churn Probability",
    text=[f"Tenure: {t}mo" for t in sample["tenure_months"]],
    hovertemplate="Charge: $%{x:.0f}<br>Churn Prob: %{y:.2f}<br>%{text}",
), row=2, col=1)

# 5. ROC Curves
for name, res in results.items():
    fpr, tpr, _ = roc_curve(y_test, res["proba"])
    fig.add_trace(go.Scatter(
        x=fpr, y=tpr, mode="lines",
        name=f"{name} ({res['auc']:.3f})", line={"width":2},
    ), row=2, col=2)
fig.add_trace(go.Scatter(x=[0,1],y=[0,1], mode="lines",
                         line={"dash":"dash","color":"gray","width":1},
                         name="Random", showlegend=False), row=2, col=2)

# 6. Feature importance
importances_sorted = importances.tail(10)
fig.add_trace(go.Bar(
    y=importances_sorted.index.tolist(),
    x=importances_sorted.values,
    orientation="h",
    marker_color="#42A5F5",
    name="Importance",
), row=2, col=3)

fig.update_layout(
    title_text=f"📊 Customer Churn — Executive Dashboard | Best Model: {best_name}",
    title_font_size=15,
    height=760,
    template="plotly_white",
    showlegend=True,
)
fig.write_html(os.path.join(OUTPUT_DIR, "38_capstone_dashboard.html"),
               include_plotlyjs="cdn")
print("  ✓ Saved: 38_capstone_dashboard.html")

# ──────────────────────────────────────────────────────────
# Summary
# ──────────────────────────────────────────────────────────
print("\n" + "=" * 60)
print("  CAPSTONE PIPELINE SUMMARY")
print("=" * 60)
print(f"  Dataset         : {N:,} customers, {len(FEATURES)} features")
print(f"  Churn rate      : {df['churn'].mean():.2%}")
print(f"  Best model      : {best_name}")
print(f"  Best AUC        : {results[best_name]['auc']:.4f}")
print(f"  Train/Test split: 80/20  (stratified)")
print()
print("  Libraries used  :")
print("    • NumPy     — data generation, feature maths")
print("    • Pandas    — data wrangling, groupby, feature engineering")
print("    • datetime  — signup_date parsing, quarter extraction")
print("    • Matplotlib— EDA overview plots, model evaluation")
print("    • Seaborn   — heatmap, KDE, styled plots")
print("    • Plotly    — interactive executive dashboard")
print("    • Scikit-learn — preprocessing, 3 classifiers, ROC/AUC")
print("    • SciPy     — T-test, Chi-square significance tests")
print()
print("  Capstone Pipeline — COMPLETE ✓")
print("=" * 60)
