# ============================================================
#  03 - DateTime & Time-Series Analysis
# ============================================================
# Author  : Narendar Mandala
# Purpose : Master Python's datetime module and Pandas time-series
#           capabilities used in analytics, finance, and IoT data.
# Dataset : Synthetic daily stock-price and e-commerce order data
# Run     : python 03_datetime_timeseries.py
# ============================================================

import datetime as dt
import pandas as pd
import numpy as np

print("=" * 60)
print("  Python datetime + Pandas Time-Series")
print("=" * 60)

# ----------------------------------------------------------
# SECTION 1 — Python's Built-in datetime Module
# ----------------------------------------------------------
print("\n[ SECTION 1 ] Python datetime Basics\n")

# Current date and time
now   = dt.datetime.now()
today = dt.date.today()

print(f"datetime.now()  : {now}")
print(f"date.today()    : {today}")
print(f"Year            : {now.year}")
print(f"Month           : {now.month}")
print(f"Day             : {now.day}")
print(f"Hour            : {now.hour}")
print(f"Minute          : {now.minute}")
print(f"Weekday (0=Mon) : {now.weekday()}")

# Creating specific datetimes
project_start = dt.datetime(2024, 1, 15, 9, 0, 0)
project_end   = dt.datetime(2024, 7, 30, 17, 0, 0)
duration      = project_end - project_start         # returns timedelta

print(f"\nProject Start : {project_start}")
print(f"Project End   : {project_end}")
print(f"Duration      : {duration.days} days, "
      f"{duration.seconds // 3600} hours")

# timedelta arithmetic
one_week  = dt.timedelta(weeks=1)
thirty_d  = dt.timedelta(days=30)
deadline  = dt.date.today() + thirty_d
print(f"Deadline (30d from now) : {deadline}")

# ----------------------------------------------------------
# SECTION 2 — Formatting & Parsing Dates
# ----------------------------------------------------------
print("\n[ SECTION 2 ] strftime & strptime\n")

# strftime → datetime to string
formats = {
    "ISO 8601"    : "%Y-%m-%d",
    "US format"   : "%m/%d/%Y",
    "Long"        : "%B %d, %Y",
    "With time"   : "%Y-%m-%d %H:%M:%S",
    "Day of week" : "%A, %d %B %Y",
}
for label, fmt in formats.items():
    print(f"  {label:14s} : {now.strftime(fmt)}")

# strptime → string to datetime
date_strings = [
    ("2024-06-15",         "%Y-%m-%d"),
    ("15/06/2024",         "%d/%m/%Y"),
    ("June 15, 2024",      "%B %d, %Y"),
    ("2024-06-15 14:30:00","%Y-%m-%d %H:%M:%S"),
]
print()
for s, fmt in date_strings:
    parsed = dt.datetime.strptime(s, fmt)
    print(f"  Parsed '{s}' → {parsed}")

# ----------------------------------------------------------
# SECTION 3 — Pandas DatetimeIndex & date_range
# ----------------------------------------------------------
print("\n[ SECTION 3 ] Pandas date_range\n")

# Daily range
daily = pd.date_range(start="2024-01-01", end="2024-01-10", freq="D")
print("Daily (Jan 1-10, 2024):\n", daily.tolist())

# Business days only
biz = pd.date_range(start="2024-01-01", periods=10, freq="B")
print("\nBusiness days (10 periods):\n", biz.tolist())

# Monthly (month-end)
monthly = pd.date_range(start="2024-01-01", periods=12, freq="ME")
print("\nMonth-ends 2024:\n", monthly.tolist())

# Hourly
hourly = pd.date_range(start="2024-06-01 08:00", periods=8, freq="h")
print("\nHourly (8 periods):\n", hourly.tolist())

# ----------------------------------------------------------
# SECTION 4 — Building a Time-Series DataFrame
# ----------------------------------------------------------
print("\n[ SECTION 4 ] Stock Price Time-Series\n")

np.random.seed(42)
dates  = pd.date_range(start="2023-01-01", end="2024-12-31", freq="B")
n      = len(dates)

# Simulate a stock using geometric Brownian motion
returns = np.random.normal(loc=0.0003, scale=0.015, size=n)
price   = 100 * np.exp(np.cumsum(returns))
volume  = np.random.randint(500_000, 5_000_000, size=n)

stock = pd.DataFrame({
    "date"  : dates,
    "close" : np.round(price, 2),
    "volume": volume,
}, ).set_index("date")

# Derive OHLC-style columns
stock["open"]  = stock["close"].shift(1).round(2)
stock["high"]  = (stock["close"] * np.random.uniform(1.0, 1.03, n)).round(2)
stock["low"]   = (stock["close"] * np.random.uniform(0.97, 1.0, n)).round(2)
stock.dropna(inplace=True)

print(f"Stock DataFrame: {len(stock)} rows")
print(stock.head(10))

# ----------------------------------------------------------
# SECTION 5 — Datetime Component Extraction
# ----------------------------------------------------------
print("\n[ SECTION 5 ] Extracting Date Components\n")

stock["year"]      = stock.index.year
stock["month"]     = stock.index.month
stock["month_name"]= stock.index.month_name()
stock["day_of_wk"] = stock.index.day_name()
stock["week_no"]   = stock.index.isocalendar().week.astype(int)
stock["quarter"]   = stock.index.quarter

print(stock[["close","year","month","month_name","day_of_wk","quarter"]].head(15))

# ----------------------------------------------------------
# SECTION 6 — Resampling (up/down-sampling)
# ----------------------------------------------------------
print("\n[ SECTION 6 ] Resampling\n")

# Weekly OHLCV
weekly = stock["close"].resample("W").agg(
    open="first", high="max", low="min", close="last"
).round(2)
print("Weekly resample (first 5 weeks):\n", weekly.head())

# Monthly average and total volume
monthly_stats = stock.resample("ME").agg(
    avg_close=("close", "mean"),
    total_volume=("volume", "sum"),
    trading_days=("close", "count")
).round(2)
print("\nMonthly stats (first 6 months):\n", monthly_stats.head(6))

# Quarterly return
quarterly = stock["close"].resample("QE").last()
q_returns = quarterly.pct_change().round(4) * 100
print("\nQuarterly closing prices and % returns:\n",
      pd.DataFrame({"price": quarterly, "return_%": q_returns}).head(8))

# ----------------------------------------------------------
# SECTION 7 — Rolling Windows (Moving Averages)
# ----------------------------------------------------------
print("\n[ SECTION 7 ] Rolling Windows\n")

stock["MA_20"]  = stock["close"].rolling(window=20).mean().round(2)
stock["MA_50"]  = stock["close"].rolling(window=50).mean().round(2)
stock["MA_200"] = stock["close"].rolling(window=200).mean().round(2)

# Bollinger Bands: MA ± 2 std
stock["BB_mid"]   = stock["close"].rolling(20).mean()
stock["BB_upper"] = (stock["BB_mid"] + 2 * stock["close"].rolling(20).std()).round(2)
stock["BB_lower"] = (stock["BB_mid"] - 2 * stock["close"].rolling(20).std()).round(2)

# Rolling volume average
stock["vol_MA_10"] = stock["volume"].rolling(10).mean().astype("Int64")

print("Stock with Moving Averages:\n",
      stock[["close","MA_20","MA_50","BB_upper","BB_lower"]].dropna().tail(10))

# ----------------------------------------------------------
# SECTION 8 — Lag Features & Returns (ML feature engineering)
# ----------------------------------------------------------
print("\n[ SECTION 8 ] Lag Features & Returns\n")

stock["daily_return"]   = stock["close"].pct_change().round(5)
stock["log_return"]     = np.log(stock["close"] / stock["close"].shift(1)).round(5)
stock["lag_1"]          = stock["close"].shift(1)
stock["lag_5"]          = stock["close"].shift(5)
stock["price_change"]   = (stock["close"] - stock["lag_1"]).round(2)
stock["direction"]      = np.where(stock["daily_return"] > 0, "UP", "DOWN")

print(stock[["close","daily_return","log_return","lag_1","direction"]].dropna().head(10))

# Summary of returns
rets = stock["daily_return"].dropna()
print(f"\nReturn stats over {len(rets)} trading days:")
print(f"  Mean daily return : {rets.mean():.4%}")
print(f"  Std (volatility)  : {rets.std():.4%}")
print(f"  Sharpe (annl)     : {(rets.mean() / rets.std() * np.sqrt(252)):.3f}")
print(f"  Max drawdown day  : {rets.min():.4%}")
print(f"  Best day          : {rets.max():.4%}")

# ----------------------------------------------------------
# SECTION 9 — Time Filtering & Slicing
# ----------------------------------------------------------
print("\n[ SECTION 9 ] Time-Based Filtering\n")

# Select a date range
q1_2024 = stock["2024-01-01":"2024-03-31"]
print(f"Q1 2024 trading days: {len(q1_2024)}")

# Specific year
y2023 = stock["2023"]
print(f"2023 trading days   : {len(y2023)}")

# Specific month
jan_2024 = stock["2024-01"]
print(f"Jan 2024 days       : {len(jan_2024)}")

# Day of week analysis — are Mondays bearish?
stock["dow"] = stock.index.dayofweek
dow_returns  = stock.groupby("dow")["daily_return"].mean()
dow_names    = ["Mon", "Tue", "Wed", "Thu", "Fri"]
print("\nAvg daily return by weekday:")
for i, r in zip(range(5), dow_returns):
    print(f"  {dow_names[i]} : {r:.4%}")

# ----------------------------------------------------------
# SECTION 10 — E-Commerce Order Time-Series
# ----------------------------------------------------------
print("\n[ SECTION 10 ] E-Commerce Orders Trend\n")

np.random.seed(7)
order_dates = pd.date_range(start="2023-01-01", end="2024-12-31", freq="D")
orders = pd.DataFrame({
    "date"    : order_dates,
    "orders"  : np.random.poisson(lam=150, size=len(order_dates))
               + (50 * np.sin(np.linspace(0, 4 * np.pi, len(order_dates)))).astype(int),
    "revenue" : np.random.normal(loc=8000, scale=1200, size=len(order_dates)).round(2),
}).set_index("date")

orders["orders"] = orders["orders"].clip(lower=50)  # no negative orders

# YoY comparison
orders["year"]  = orders.index.year
orders["month"] = orders.index.month

yoy = orders.groupby(["year", "month"])["orders"].sum().unstack("year")
print("Monthly order volume YoY:\n", yoy.head(6))

# 30-day rolling revenue
orders["rolling_30d_rev"] = orders["revenue"].rolling(30).mean().round(2)
print("\nRecent rolling 30-day avg revenue:\n",
      orders[["revenue","rolling_30d_rev"]].tail(5))

# ----------------------------------------------------------
print("\n" + "=" * 60)
print("  DateTime & Time-Series — COMPLETE")
print("=" * 60)
