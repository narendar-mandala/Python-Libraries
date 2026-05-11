# ============================================================
#  02 - Pandas Data Wrangling for Data Analytics
# ============================================================
# Author  : Narendar Mandala
# Purpose : Comprehensive Pandas operations for data loading,
#           cleaning, transforming, and analysing tabular data.
# Dataset : Synthetic Sales & Employee datasets (auto-generated)
# Run     : python 02_pandas_data_wrangling.py
# ============================================================

import pandas as pd
import numpy as np

pd.set_option("display.max_columns", 20)
pd.set_option("display.width", 120)

print("=" * 60)
print("  Pandas Version:", pd.__version__)
print("=" * 60)

# ----------------------------------------------------------
# SECTION 1 — Creating DataFrames
# ----------------------------------------------------------
print("\n[ SECTION 1 ] Creating DataFrames\n")

# Method 1: from a dictionary
employees = pd.DataFrame({
    "emp_id"    : [101, 102, 103, 104, 105, 106, 107, 108],
    "name"      : ["Alice", "Bob", "Carol", "David", "Eva", "Frank", "Grace", "Hank"],
    "department": ["Engineering", "Marketing", "Engineering", "HR",
                   "Marketing", "Engineering", "HR", "Marketing"],
    "salary"    : [95000, 68000, 112000, 74000, 71000, 88000, 79000, 65000],
    "years_exp" : [6, 3, 10, 5, 4, 7, 6, 2],
    "remote"    : [True, False, True, False, True, False, True, False],
})
print("Employees DataFrame:\n", employees)
print("\nBasic Info:")
employees.info()
print("\nStatistical Summary:\n", employees.describe())

# Method 2: from a list of dicts (common from JSON APIs)
products = pd.DataFrame([
    {"product": "Laptop",  "category": "Electronics", "price": 1200, "stock": 50},
    {"product": "Keyboard","category": "Electronics", "price": 120,  "stock": 200},
    {"product": "Desk",    "category": "Furniture",   "price": 450,  "stock": 30},
    {"product": "Chair",   "category": "Furniture",   "price": 280,  "stock": 75},
    {"product": "Monitor", "category": "Electronics", "price": 350,  "stock": 90},
])
print("\nProducts DataFrame:\n", products)

# ----------------------------------------------------------
# SECTION 2 — Selecting, Filtering & Sorting
# ----------------------------------------------------------
print("\n[ SECTION 2 ] Selecting, Filtering & Sorting\n")

# Column selection
print("Names and Salaries:\n", employees[["name", "salary"]])

# Single-column access
print("\nAll salaries:\n", employees["salary"].values)

# Row selection with loc (label-based) and iloc (position-based)
print("\nRow 0 (loc)   :", employees.loc[0, ["name", "department", "salary"]].to_dict())
print("Row 2 (iloc)  :", employees.iloc[2][["name", "salary"]].to_dict())

# Boolean filtering
high_earners = employees[employees["salary"] > 80000]
print("\nEmployees earning > $80,000:\n", high_earners[["name", "department", "salary"]])

engineering_remote = employees[
    (employees["department"] == "Engineering") & (employees["remote"] == True)
]
print("\nRemote Engineering employees:\n",
      engineering_remote[["name", "salary", "years_exp"]])

# .query() — SQL-like syntax (great for readability)
mktg = employees.query("department == 'Marketing' and salary > 67000")
print("\nMarketing > $67k (query syntax):\n", mktg[["name", "salary"]])

# Sorting
sorted_df = employees.sort_values(by=["department", "salary"], ascending=[True, False])
print("\nSorted by dept then salary desc:\n",
      sorted_df[["name", "department", "salary"]].to_string(index=False))

# ----------------------------------------------------------
# SECTION 3 — Adding, Modifying & Dropping Columns
# ----------------------------------------------------------
print("\n[ SECTION 3 ] Modifying Columns\n")

df = employees.copy()

# Add derived columns
df["annual_bonus"]  = (df["salary"] * 0.10).round(2)
df["salary_grade"]  = pd.cut(df["salary"],
                              bins=[0, 70000, 85000, 200000],
                              labels=["Junior", "Mid", "Senior"])
df["exp_per_10k"]   = (df["years_exp"] / df["salary"] * 10000).round(3)

print("DataFrame with new columns:\n",
      df[["name", "salary", "annual_bonus", "salary_grade", "years_exp", "exp_per_10k"]])

# Rename columns
df.rename(columns={"years_exp": "experience_yrs"}, inplace=True)

# Drop a column
df.drop(columns=["exp_per_10k"], inplace=True)

print("\nAfter rename & drop:\n", df[["name", "salary_grade", "experience_yrs"]].head())

# ----------------------------------------------------------
# SECTION 4 — Handling Missing Data
# ----------------------------------------------------------
print("\n[ SECTION 4 ] Missing Data\n")

# Simulate a dirty dataset with nulls
np.random.seed(42)
dirty = pd.DataFrame({
    "id"    : range(1, 11),
    "age"   : [25, np.nan, 34, 29, np.nan, 40, 22, np.nan, 31, 28],
    "city"  : ["NYC", "LA", np.nan, "Chicago", "NYC", np.nan, "LA", "NYC", np.nan, "Chicago"],
    "score" : [85, 90, np.nan, 78, 88, np.nan, 95, 82, 77, np.nan],
})
print("Dirty DataFrame:\n", dirty)
print("\nMissing per column:\n", dirty.isnull().sum())
print("Total missing     :", dirty.isnull().sum().sum())
print("Missing %:\n", (dirty.isnull().mean() * 100).round(1))

# Strategy 1: Drop rows with any missing value
dropped = dirty.dropna()
print("\nAfter dropna() →", len(dropped), "rows remain (was", len(dirty), ")")

# Strategy 2: Fill with mean / mode / forward-fill
filled = dirty.copy()
filled["age"]   = filled["age"].fillna(filled["age"].median())
filled["score"] = filled["score"].fillna(filled["score"].mean().round(1))
filled["city"]  = filled["city"].fillna(filled["city"].mode()[0])  # most frequent
print("\nFilled DataFrame:\n", filled)

# ----------------------------------------------------------
# SECTION 5 — GroupBy & Aggregation
# ----------------------------------------------------------
print("\n[ SECTION 5 ] GroupBy & Aggregation\n")

# Summary per department
dept_stats = employees.groupby("department")["salary"].agg(
    count="count",
    mean_salary="mean",
    min_salary="min",
    max_salary="max",
    total_payroll="sum"
).round(2)
print("Salary stats by department:\n", dept_stats)

# Multi-column groupby
remote_dept = employees.groupby(["department", "remote"]).agg(
    headcount  = ("emp_id", "count"),
    avg_salary = ("salary", "mean"),
    avg_exp    = ("years_exp", "mean")
).round(2)
print("\nGroupBy dept + remote:\n", remote_dept)

# transform() — adds group stats back to original DataFrame
employees["dept_avg_salary"] = employees.groupby("department")["salary"].transform("mean")
employees["salary_vs_avg"]   = (employees["salary"] - employees["dept_avg_salary"]).round(2)
print("\nSalary vs dept average:\n",
      employees[["name", "department", "salary", "dept_avg_salary", "salary_vs_avg"]])

# ----------------------------------------------------------
# SECTION 6 — Merging & Joining DataFrames
# ----------------------------------------------------------
print("\n[ SECTION 6 ] Merging & Joining\n")

# Department budget table
dept_budget = pd.DataFrame({
    "department": ["Engineering", "Marketing", "HR", "Finance"],
    "annual_budget": [5_000_000, 2_500_000, 1_200_000, 900_000],
    "head_of_dept" : ["Sarah K.", "Mike R.", "Priya S.", "Tom L."],
})

# Inner join — only matching rows
inner = pd.merge(employees[["name","department","salary"]], dept_budget,
                 on="department", how="inner")
print("Inner merge:\n", inner[["name","department","salary","annual_budget","head_of_dept"]])

# Left join — keeps all employees
finance_emp = pd.DataFrame({"emp_id": [101, 102, 109],
                             "department": ["Engineering","Marketing","Finance"],
                             "name": ["Alice", "Bob", "Ivan"]})
left = pd.merge(employees[["emp_id","name","salary"]], dept_budget,
                left_on="department", right_on="department", how="left")
print("\nLeft merge (all employees kept):\n",
      left[["name","annual_budget"]].head())

# concat — stacking DataFrames vertically (e.g. loading monthly CSVs)
jan = pd.DataFrame({"month": ["Jan"]*3, "sales": [120, 150, 130], "rep": ["A","B","C"]})
feb = pd.DataFrame({"month": ["Feb"]*3, "sales": [200, 180, 210], "rep": ["A","B","C"]})
combined = pd.concat([jan, feb], ignore_index=True)
print("\nConcatenated monthly sales:\n", combined)

# ----------------------------------------------------------
# SECTION 7 — Apply, Map & Lambda Functions
# ----------------------------------------------------------
print("\n[ SECTION 7 ] Apply, Map & Lambda\n")

df2 = employees[["name", "salary", "years_exp"]].copy()

# apply() on a column
df2["seniority"] = df2["years_exp"].apply(
    lambda yr: "Junior" if yr < 4 else ("Mid" if yr < 8 else "Senior")
)

# apply() row-wise (axis=1)
df2["score_index"] = df2.apply(
    lambda row: round(row["salary"] / 1000 * row["years_exp"] / 10, 2), axis=1
)

# map() for value replacement
df2["seniority_code"] = df2["seniority"].map({"Junior": 1, "Mid": 2, "Senior": 3})

print(df2.to_string(index=False))

# ----------------------------------------------------------
# SECTION 8 — String Operations
# ----------------------------------------------------------
print("\n[ SECTION 8 ] String Operations\n")

names_series = pd.Series(["  Alice Smith  ", "bob JONES", "Carol-Anne", "DAVID lee", "eva_martinez"])
print("Raw                :", names_series.tolist())
print("strip + title case :", names_series.str.strip().str.replace("_", " ").str.title().tolist())
print("Upper              :", names_series.str.strip().str.upper().tolist())
print("Contains 'a' (ci)  :", names_series.str.contains("a", case=False, na=False).tolist())
print("Split on space     :\n", names_series.str.strip().str.split().tolist())

# ----------------------------------------------------------
# SECTION 9 — Pivot Tables & Cross-tabs
# ----------------------------------------------------------
print("\n[ SECTION 9 ] Pivot Tables\n")

pivot = employees.pivot_table(
    values="salary",
    index="department",
    columns="remote",
    aggfunc=["mean", "count"]
).round(0)
print("Pivot — Avg Salary by dept × remote:\n", pivot)

crosstab = pd.crosstab(employees["department"], employees["remote"],
                       margins=True, margins_name="Total")
print("\nCross-tab — Headcount:\n", crosstab)

# ----------------------------------------------------------
# SECTION 10 — Exporting Data
# ----------------------------------------------------------
print("\n[ SECTION 10 ] Saving & Loading Data\n")

# Save to CSV
employees.to_csv("/tmp/employees.csv", index=False)
reload = pd.read_csv("/tmp/employees.csv")
print(f"Saved and reloaded {len(reload)} rows from CSV ✓")

# Save to JSON
employees.to_json("/tmp/employees.json", orient="records", indent=2)
reload_json = pd.read_json("/tmp/employees.json")
print(f"Saved and reloaded {len(reload_json)} rows from JSON ✓")

# ----------------------------------------------------------
print("\n" + "=" * 60)
print("  Pandas Data Wrangling — COMPLETE")
print("=" * 60)
