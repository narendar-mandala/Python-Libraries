# 📊 Python Libraries for Data Science & AI Engineering

> A curated, hands-on collection of Python scripts and tutorials covering the essential data science stack — **NumPy, Pandas, Matplotlib, Seaborn, Plotly, Cufflinks, and DateTime** — structured as a progressive learning path from fundamentals to a full ML pipeline.

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![NumPy](https://img.shields.io/badge/NumPy-1.26+-013243?logo=numpy)](https://numpy.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.1+-150458?logo=pandas)](https://pandas.pydata.org/)
[![Plotly](https://img.shields.io/badge/Plotly-5.18+-3F4F75?logo=plotly)](https://plotly.com/)
[![Seaborn](https://img.shields.io/badge/Seaborn-0.13+-007088)](https://seaborn.pydata.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

---

## 🗺️ Learning Path

This repository follows a deliberate progression — start at the top if you're new to Python, or jump in at any stage:

```
┌─────────────────── PYTHON FUNDAMENTALS ────────────────────┐
│  PY01  Variables, Types & Operators                         │
│         ↓                                                   │
│  PY02  Data Structures (List, Tuple, Dict, Set)             │
│         ↓                                                   │
│  PY03  Control Flow — If/Else, For/While, Comprehensions    │
│         ↓                                                   │
│  PY04  Functions, Error Handling & File I/O                 │
│         ↓                                                   │
│  PY05  OOP, Modules & Python Standard Library               │
└─────────────────────────────────────────────────────────────┘
                          ↓
┌─────────────────── DATA SCIENCE LIBRARIES ─────────────────┐
│  001   NumPy Fundamentals  → Arrays, linear algebra         │
│         ↓                                                   │
│  002   Pandas Data Wrangling → DataFrames, groupby, merge   │
│         ↓                                                   │
│  003   DateTime & Time-Series → Resampling, rolling windows │
│         ↓                                                   │
│  004   Matplotlib Visualisation → Static charts, dashboards │
│         ↓                                                   │
│  005   Seaborn Statistical Viz → Pair plots, facet grids    │
│         ↓                                                   │
│  006   Plotly Interactive Charts → 3D, Sankey, choropleth   │
│         ↓                                                   │
│  007   Cufflinks with Pandas → .iplot() one-liners          │
│         ↓                                                   │
│  008   Capstone: Churn Pipeline → EDA → ML → Dashboard      │
└─────────────────────────────────────────────────────────────┘
```

---

## 📁 Project Structure

```
DataSciencePythonLibraries/
│
├── notebooks/
│   │
│   ├── ── PYTHON FUNDAMENTALS ──────────────────────────────────
│   ├── PY01_variables_datatypes_operators.py  → Types, strings, operators, formatting
│   ├── PY02_data_structures.py                → List, Tuple, Dict, Set — with analogies
│   ├── PY03_control_flow_loops.py             → if/else, for, while, comprehensions
│   ├── PY04_functions_errors_fileio.py        → Functions, exceptions, CSV/JSON/OS
│   ├── PY05_oop_modules_stdlib.py             → Classes, collections, itertools, regex
│   │
│   ├── ── DATA SCIENCE LIBRARIES ───────────────────────────────
│   ├── 001_numpy_fundamentals.py              → Arrays, linear algebra, normalisation
│   ├── 002_pandas_data_wrangling.py           → DataFrames, groupby, merge, apply
│   ├── 003_datetime_timeseries.py             → Dates, resampling, rolling, lag features
│   ├── 004_matplotlib_visualization.py        → 8 chart types + GridSpec dashboard
│   ├── 005_seaborn_statistical_viz.py         → KDE, violin, pair plot, clustermap
│   ├── 006_plotly_interactive.py              → Animated, 3D, sankey, choropleth
│   ├── 007_cufflinks_pandas_plots.py          → iplot() from DataFrames
│   └── 008_capstone_pipeline.py               → Full EDA + ML pipeline with dashboard
│
├── outputs/                                   ← Generated charts (PNG + HTML)
├── requirements.txt
└── README.md
```

---

## 🛠️ Technologies Used

| Library | Version | Purpose |
|---------|---------|---------|
| **NumPy** | 1.26+ | Numerical computing, array operations, linear algebra |
| **Pandas** | 2.1+ | Data wrangling, time-series, groupby, merge |
| **Matplotlib** | 3.8+ | Static publication-quality charts |
| **Seaborn** | 0.13+ | Statistical visualisation, built on Matplotlib |
| **Plotly** | 5.18+ | Interactive web-ready charts and dashboards |
| **Cufflinks** | 0.17+ | Plotly charts directly from Pandas DataFrames |
| **datetime** | stdlib | Date/time manipulation and time-series preprocessing |
| **Scikit-learn** | 1.3+ | ML preprocessing and modelling (Capstone) |
| **SciPy** | 1.11+ | Statistical hypothesis testing (Capstone) |

---

## ⚙️ Setup & Installation

### Prerequisites
- Python 3.10 or higher
- pip package manager

### Clone the repository
```bash
git clone https://github.com/narendar-mandala/DataSciencePythonLibraries.git
cd DataSciencePythonLibraries
```

### Create a virtual environment (recommended)
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### Install dependencies
```bash
pip install -r requirements.txt
```

### Run any script
```bash
python notebooks/01_numpy_fundamentals.py
python notebooks/08_capstone_pipeline.py
```

### Run in Jupyter
```bash
jupyter notebook
# Then open any .py file via Jupytext, or copy cells into a new notebook
```

---

## 📖 Script Summaries

### 🐍 Python Fundamentals

---

### PY01 — Variables, Data Types & Operators
The absolute foundation — everything Python is built on.

**Key Topics:**
- Variables and the 5 core scalar types: `str`, `int`, `float`, `bool`, `None`
- Multiple assignment and variable swapping (no temp variable needed)
- String methods: `strip`, `split`, `replace`, `upper`, `title`, `startswith`
- String slicing: `[:3]`, `[-2:]`, `[::2]`, `[::-1]` (reverse)
- f-strings for formatted output — including `{val:,.2f}`, `{pct:.1%}`, alignment
- Arithmetic operators including `//` (floor div) and `%` (modulo)
- Boolean logic: `and`, `or`, `not`, truthiness/falsiness rules
- Type conversions: `int()`, `float()`, `str()`, `bool()`

> 💡 **Excel analogy:** f-strings replace TEXT(), CONCATENATE(), and NUMBERFORMAT.

---

### PY02 — Data Structures
The four containers every Python data analyst lives in.

**Key Topics:**

**Lists** — ordered, mutable, allows duplicates (like a spreadsheet column)
- Creating, indexing, slicing, appending, sorting
- List comprehensions with filter + transform in one line
- Nested comprehensions to flatten 2D data

**Tuples** — immutable ordered records (like a database row)
- Unpacking into named variables
- `namedtuple` for lightweight structured records
- Why tuples can be dict keys but lists cannot

**Dictionaries** — key→value lookup tables (like VLOOKUP targets)
- `.items()`, `.get()` with defaults, `.update()`
- Dict comprehensions + filtering
- Nested dicts for JSON-like API responses
- `zip()` to build lookups from two lists

**Sets** — deduplicated collections (like SQL DISTINCT)
- `&` (intersection), `|` (union), `-` (difference), `^` (symmetric diff)
- Fast O(1) membership testing vs slow O(n) list search
- Practical: find churned vs retained customers across two periods

---

### PY03 — Control Flow: If/Else, Loops & Comprehensions
The logic engine behind every data pipeline and ETL job.

**Key Topics:**
- Multi-branch `if/elif/else` with compound `and`/`or` conditions
- Rule-based classification (like SQL `CASE WHEN`)
- `for` loop over lists, ranges, strings
- `enumerate()` — loop with index (no more `range(len(list))`)
- `zip()` — iterate multiple lists in parallel (actuals vs targets)
- `break`, `continue`, and the `else` clause on loops
- `while` loops for retry patterns and convergence checks
- Nested loops for cross-tab / pivot-style output
- **List, dict, and set comprehensions** — transform + filter in one line
- **Generator expressions** for memory-efficient processing of large data

---

### PY04 — Functions, Error Handling & File I/O
Writing reusable code and building robust data pipelines.

**Key Topics:**

**Functions:**
- `def` with positional, keyword, and default arguments
- Multiple return values (unpacked with tuple assignment)
- `*args` (variable positional) and `**kwargs` (variable keyword) arguments
- Lambda functions with `sorted()`, `map()`, `filter()`
- `@timer` and `@log_call` decorators for monitoring pipelines

**Error Handling:**
- `try/except/else/finally` structure and when to use each block
- Catching multiple exception types (`ValueError`, `TypeError`)
- Writing custom exceptions (`DataValidationError`, `SchemaError`)
- Validating records before database insertion

**File I/O:**
- Text files: read, write, append, filter lines (grep-like)
- **CSV**: `csv.DictReader` / `DictWriter` — row-as-dict pattern
- **JSON**: `json.load` / `json.dump` for configs and API responses
- `os.path`: `join`, `basename`, `dirname`, `splitext`, `exists`, `getsize`
- Full mini ETL pipeline: read → validate → transform → write

---

### PY05 — OOP, Modules & Python Standard Library
The patterns behind Pandas, Scikit-learn, and real-world codebases.

**Key Topics:**

**OOP:**
- `class` with `__init__`, instance vs class attributes, methods
- `__repr__` and `__str__` for meaningful object display
- Inheritance and `super()` — build a 3-step data pipeline from base class
- `@dataclass` — minimal boilerplate for data record types
- `@property` — computed attributes without storing them

**Collections module:**
- `Counter` — frequency distribution in one line
- `defaultdict` — `groupby` without `KeyError`
- `deque(maxlen=N)` — sliding window / circular buffer

**Itertools:**
- `chain` — flatten multiple datasets
- `groupby` — group sorted iterables
- `combinations` / `permutations` — feature interaction pairs
- `accumulate` — running totals without NumPy

**Functools:**
- `reduce` — aggregate a list to one value
- `lru_cache` — memoisation for expensive computations
- `partial` — create specialised function variants

**Regex (`re` module):**
- Email and phone number validation
- Extracting structured data from log files using named groups
- Cleaning messy price/currency strings

**Math & Random:**
- `math`: `sqrt`, `log`, `log10`, `ceil`, `floor`, `factorial`, `comb`
- `random`: seeding, `choice`, `sample`, `shuffle`, A/B test assignment

---

### 📊 Data Science Libraries

---

### 001 — NumPy Fundamentals
Covers the building blocks of numerical computing in Python.

**Key Topics:**
- Array creation: `np.array`, `np.zeros`, `np.eye`, `np.random`
- Indexing, slicing, and boolean masking
- Broadcasting and vectorised operations
- Statistical aggregations: mean, std, percentiles
- Linear algebra: matrix multiplication, inverse, eigenvalues
- Random distributions: Normal, Uniform, Binomial, Poisson
- Feature normalisation: Min-Max and Z-Score
- **Performance demo:** NumPy vs Python loops — up to ~100× faster

---

### 02 — Pandas Data Wrangling
Everything you need to go from raw tabular data to clean, analysable DataFrames.

**Key Topics:**
- DataFrame creation from dicts, lists, and CSV/JSON
- Boolean filtering, `.query()`, `.loc`/`.iloc`
- Adding, renaming, and dropping columns
- Missing data: `dropna()`, `fillna()` with mean/mode/forward-fill
- `groupby()` with multi-column aggregation
- `transform()` for group-level features
- `merge()` (inner/left/outer) and `pd.concat()`
- `apply()`, `map()`, and lambda functions
- String operations via `.str` accessor
- Pivot tables and cross-tabulations

**Dataset:** Synthetic 8-employee HR dataset

---

### 03 — DateTime & Time-Series
Master date handling from basic parsing to financial time-series analysis.

**Key Topics:**
- `datetime.now()`, `timedelta`, `strftime` / `strptime`
- `pd.date_range()` with daily, business, hourly, monthly frequencies
- Stock price simulation (geometric Brownian motion)
- Date component extraction: year, month, quarter, weekday
- **Resampling:** daily → weekly, monthly, quarterly OHLCV
- **Rolling windows:** MA-20, MA-50, MA-200, Bollinger Bands
- Lag features and daily/log returns for ML feature engineering
- Seasonality analysis by day of week
- E-commerce order trend with YoY comparison

**Dataset:** Synthetic 2-year stock and e-commerce order data

---

### 04 — Matplotlib Visualisation
Comprehensive static charting for reports, papers, and presentations.

**Key Topics:**
- Line chart with dual-series + shaded area
- Grouped and annotated bar charts
- Histogram with KDE overlay (bimodal distribution)
- Scatter plot with regression line and colour-coded groups
- Pie and donut charts
- Box plot with custom patch colours
- Manual correlation heatmap
- **8-panel stock analytics dashboard** using `GridSpec`

**Charts generated:** 8 PNG files in `outputs/`

---

### 05 — Seaborn Statistical Visualisation
High-level statistical charts built on real-world datasets.

**Key Topics:**
- `histplot`, `ecdfplot`, box + strip overlay
- Categorical plots: barplot with CI, violin (split), pointplot, countplot
- Pair plot with KDE diagonal (Iris)
- Triangular correlation heatmap (masking upper triangle)
- `regplot` scatter with regression line
- FacetGrid: multi-panel by species and sex (Penguins)
- `clustermap`: hierarchical clustering of employee attributes

**Datasets:** tips, iris, titanic, diamonds, penguins (all built into Seaborn)

---

### 06 — Plotly Interactive Charts
Interactive, browser-ready charts for web dashboards and presentations.

**Key Topics:**
- **Animated scatter:** Gapminder life expectancy 1952–2007
- **Sunburst:** Global GDP hierarchy (continent → country)
- **Candlestick + volume:** 120-day stock chart with MA overlay
- **3D surface:** mathematical ripple function
- **Sankey diagram:** sales funnel conversion flow
- **Choropleth world map:** GDP per capita
- **Multi-trace KPI dashboard:** revenue, orders, avg order value, customers
- **Treemap:** tech giants market capitalisation

**Output:** 8 self-contained HTML files — open in any browser

---

### 07 — Cufflinks with Pandas
The fastest route from a Pandas DataFrame to an interactive Plotly chart using `.iplot()`.

**Key Topics:**
- Line, bar, stacked bar, and area charts from DataFrames
- Histogram overlay for multiple columns
- Box plots across multiple categories
- Scatter and bubble charts
- Spread chart for financial data
- 3D surface from a 2D DataFrame
- `asFigure=True` for further Plotly customisation

**Best for:** Jupyter notebooks — one line of code for interactive charts

---

### 08 — Capstone: Customer Churn ML Pipeline
A complete, end-to-end data science project using all 7 libraries.

**Pipeline:**
1. **Data generation** — 5,000 synthetic customers with realistic churn logic
2. **Feature engineering** — total charges, charge-per-product, tenure bands, datetime components
3. **EDA** — 6-panel overview, correlation heatmap
4. **Statistical tests** — T-test (monthly charge), Chi-square (contract type)
5. **ML models** — Logistic Regression, Random Forest, Gradient Boosting
6. **Evaluation** — Confusion matrix, ROC curves (all models), feature importance
7. **Interactive dashboard** — Plotly executive report with all results

**Results:**
| Model | AUC |
|-------|-----|
| Logistic Regression | ~0.80 |
| Random Forest | ~0.86 |
| Gradient Boosting | ~0.87 |

---

## 📊 Datasets Used

| Dataset | Source | Used In |
|---------|--------|---------|
| Employee HR data | Synthetic (auto-generated) | Scripts 01, 02 |
| Stock price OHLCV | Synthetic (Brownian motion) | Scripts 03, 04, 07 |
| Restaurant tips | Seaborn built-in | Script 05 |
| Iris flowers | Seaborn built-in | Script 05 |
| Titanic passengers | Seaborn built-in | Script 05 |
| Palmer penguins | Seaborn built-in | Script 05 |
| Diamonds | Seaborn built-in | Script 05 |
| Gapminder | Plotly built-in | Script 06 |
| Customer churn | Synthetic (5,000 rows) | Script 08 |

All synthetic datasets are auto-generated by the scripts — **no external downloads required.**

---

## 🖼️ Sample Output Gallery

All output charts are saved to the `outputs/` folder when you run the scripts.

| Script | Sample Outputs |
|--------|---------------|
| 04 Matplotlib | Revenue trend, salary scatter, stock dashboard |
| 05 Seaborn | Pair plot, heatmap, survival analysis |
| 06 Plotly | Animated Gapminder, candlestick, choropleth |
| 08 Capstone | EDA dashboard, ROC curves, executive report |

> 💡 **Tip:** HTML outputs from Plotly and Cufflinks are fully interactive — hover, zoom, filter, and animate!

---

## 🔑 Key Concepts Reference

### When to use which library?

| Need | Use |
|------|-----|
| Numerical arrays, matrix math | **NumPy** |
| Data cleaning and transformation | **Pandas** |
| Date parsing and time-series | **datetime + Pandas** |
| Static charts for reports/papers | **Matplotlib** |
| Statistical plots with less code | **Seaborn** |
| Interactive web charts and dashboards | **Plotly** |
| Quick interactive chart from a DataFrame | **Cufflinks** |

### Cheat Sheet: Chart Type → Library

| Chart Type | Best Library |
|-----------|-------------|
| Line chart (static) | Matplotlib / Seaborn |
| Histogram + KDE | Seaborn (`histplot`) |
| Correlation heatmap | Seaborn (`heatmap`) |
| Pair plot | Seaborn (`pairplot`) |
| Box / violin | Seaborn / Plotly |
| Animated scatter | Plotly Express |
| Candlestick | Plotly Graph Objects |
| Sankey / Sunburst / Treemap | Plotly |
| Choropleth map | Plotly Express |
| 3D surface | Plotly / Cufflinks |
| Quick interactive from DataFrame | Cufflinks `.iplot()` |
| ML evaluation (ROC, confusion matrix) | Matplotlib + Seaborn |

---

## 🚀 What's Next?

After completing this series, explore:

- **Scikit-learn** — Full ML pipeline (classification, regression, clustering)
- **TensorFlow / PyTorch** — Deep learning and neural networks
- **Statsmodels** — Statistical modelling and time-series forecasting (ARIMA, SARIMA)
- **Streamlit / Dash** — Deploy your Plotly dashboards as web apps
- **PySpark** — Pandas-like API at big data scale
- **Polars** — Lightning-fast alternative to Pandas for large datasets

---

## 📜 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 🙋‍♂️ Author

**Narendar Mandala**
- GitHub: [@narendar-mandala](https://github.com/narendar-mandala)

*Built as a personal showcase of data science and AI engineering skills using Python's core analytics stack.*

---

> ⭐ If you find this helpful, please star the repository — it helps others discover it!
