# ============================================================
#  PY-04 — Functions, Error Handling & File I/O
# ============================================================
# Author  : Narendar Mandala
# Purpose : Writing reusable functions, handling errors
#           gracefully, and reading/writing files — the core
#           skills for building robust data pipelines.
# Run     : python PY04_functions_errors_fileio.py
# ============================================================

import os
import csv
import json

print("=" * 60)
print("  Functions, Error Handling & File I/O")
print("=" * 60)

# ══════════════════════════════════════════════════════════
# PART A — FUNCTIONS
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║      F U N C T I O N S       ║")
print("╚══════════════════════════════╝\n")

# ----------------------------------------------------------
# A1 — Basic Functions
# ----------------------------------------------------------
print("[ A1 ] Defining and Calling Functions\n")

# Simple function — DRY principle (Don't Repeat Yourself)
def calculate_tax(income, rate=0.25):
    """
    Calculate tax owed on income.

    Args:
        income (float): Gross income
        rate   (float): Tax rate (default 25%)

    Returns:
        float: Tax amount
    """
    return income * rate

print(f"Tax on $80,000 @ default 25% : ${calculate_tax(80_000):,.2f}")
print(f"Tax on $80,000 @ 30%         : ${calculate_tax(80_000, 0.30):,.2f}")
print(f"Tax on $80,000 @ rate=0.22   : ${calculate_tax(income=80_000, rate=0.22):,.2f}")

# ----------------------------------------------------------
# A2 — Multiple Return Values
# ----------------------------------------------------------
print("\n[ A2 ] Multiple Return Values\n")

def describe_column(data):
    """Return key statistics for a numeric column — like Excel's descriptive stats."""
    n      = len(data)
    mean   = sum(data) / n
    sorted_d = sorted(data)
    median = sorted_d[n // 2] if n % 2 else (sorted_d[n//2-1] + sorted_d[n//2]) / 2
    variance = sum((x - mean)**2 for x in data) / n
    std_dev  = variance ** 0.5
    return mean, median, std_dev, min(data), max(data)

sales_col = [120, 135, 98, 160, 145, 172, 110, 89, 200, 155]
mean, median, std, lo, hi = describe_column(sales_col)
print(f"Column stats:")
print(f"  Mean   : {mean:.2f}")
print(f"  Median : {median:.2f}")
print(f"  Std Dev: {std:.2f}")
print(f"  Range  : {lo} – {hi}")

# ----------------------------------------------------------
# A3 — *args and **kwargs (flexible function signatures)
# ----------------------------------------------------------
print("\n[ A3 ] *args and **kwargs\n")

# *args: variable number of positional arguments
def total_sales(*amounts):
    """Accept any number of sales figures."""
    return sum(amounts)

print(f"total_sales(100, 200)          : {total_sales(100, 200)}")
print(f"total_sales(100, 200, 300, 50) : {total_sales(100, 200, 300, 50)}")

# **kwargs: variable keyword arguments (great for config/metadata)
def create_report_header(**metadata):
    """Build a report header from keyword arguments."""
    header = "REPORT HEADER\n" + "=" * 30
    for key, value in metadata.items():
        header += f"\n  {key.replace('_', ' ').title():<18}: {value}"
    return header

print("\n" + create_report_header(
    title="Sales Analysis",
    author="Narendar Mandala",
    date="2024-Q4",
    department="Analytics",
    version="1.0"
))

# ----------------------------------------------------------
# A4 — Lambda Functions (anonymous, single-expression)
# ----------------------------------------------------------
print("\n[ A4 ] Lambda Functions\n")

# Lambda: short throwaway functions (great with sorted, map, filter)
double   = lambda x: x * 2
tax_calc = lambda income, rate: income * rate

print(f"double(7)               : {double(7)}")
print(f"tax_calc(50000, 0.22)   : ${tax_calc(50000, 0.22):,.0f}")

# Very common use case: custom sort key
employees = [
    {"name": "Alice",  "salary": 95000, "dept": "Engineering"},
    {"name": "Bob",    "salary": 68000, "dept": "Marketing"},
    {"name": "Carol",  "salary": 112000,"dept": "Engineering"},
    {"name": "David",  "salary": 74000, "dept": "HR"},
]

sorted_by_salary = sorted(employees, key=lambda e: e["salary"], reverse=True)
print("\nSorted by salary (desc):")
for e in sorted_by_salary:
    print(f"  {e['name']:<8} ${e['salary']:>7,}  ({e['dept']})")

# map() + lambda: apply to every element
salaries = [e["salary"] for e in employees]
after_raise = list(map(lambda s: int(s * 1.05), salaries))
print(f"\nOriginal salaries : {salaries}")
print(f"After 5% raise    : {after_raise}")

# filter() + lambda: keep elements matching condition
high_earners = list(filter(lambda e: e["salary"] > 75000, employees))
print(f"\nHigh earners (>$75k): {[e['name'] for e in high_earners]}")

# ----------------------------------------------------------
# A5 — Closures & Decorators (intro — used in Flask, Pandas pipes)
# ----------------------------------------------------------
print("\n[ A5 ] Decorators\n")

import time
import functools

def timer(func):
    """Decorator that measures and prints function execution time."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start  = time.perf_counter()
        result = func(*args, **kwargs)
        elapsed= time.perf_counter() - start
        print(f"  [{func.__name__}] ran in {elapsed:.4f}s")
        return result
    return wrapper

def log_call(func):
    """Decorator that logs function calls — useful in pipelines."""
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print(f"  Calling: {func.__name__}(args={args}, kwargs={kwargs})")
        result = func(*args, **kwargs)
        print(f"  Returned: {result}")
        return result
    return wrapper

@timer
def slow_sum(n):
    """Sum first n integers — inefficient on purpose to demo timer."""
    return sum(range(n + 1))

@log_call
def calculate_discount(price, pct=10):
    return round(price * (1 - pct / 100), 2)

result = slow_sum(1_000_000)
print(f"  Result: {result:,}")
calculate_discount(199.99, pct=15)

# ══════════════════════════════════════════════════════════
# PART B — ERROR HANDLING
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║   E R R O R   H A N D L I N G║")
print("╚══════════════════════════════╝")
print("  Critical for robust data pipelines — never let one bad")
print("  row crash a job processing millions of records\n")

# ----------------------------------------------------------
# B1 — try / except / else / finally
# ----------------------------------------------------------
print("[ B1 ] try / except / else / finally\n")

def safe_divide(a, b):
    try:
        result = a / b
    except ZeroDivisionError:
        print(f"  ✗ ZeroDivisionError: cannot divide {a} by 0")
        return None
    except TypeError as e:
        print(f"  ✗ TypeError: {e}")
        return None
    else:
        # Runs ONLY if no exception occurred
        print(f"  ✓ {a} / {b} = {result:.4f}")
        return result
    finally:
        # ALWAYS runs — great for cleanup (closing files, DB connections)
        pass   # would call file.close() or conn.close() here

safe_divide(10, 3)
safe_divide(10, 0)
safe_divide(10, "two")

# ----------------------------------------------------------
# B2 — Catching Multiple Exception Types
# ----------------------------------------------------------
print("\n[ B2 ] Handling Messy Data\n")

def parse_metric(value, metric_name="value"):
    """
    Safely convert raw input to a float.
    Common when reading CSVs with mixed types.
    """
    try:
        return float(str(value).replace(",", "").replace("$", "").strip())
    except (ValueError, AttributeError) as e:
        print(f"  ⚠ Cannot parse '{value}' as {metric_name}: {e}")
        return None

raw_inputs = ["$1,234.56", "789.00", "N/A", None, "1.2M", "3,456", "0.75", ""]
print("Parsing raw revenue values:")
for raw in raw_inputs:
    parsed = parse_metric(raw, "revenue")
    if parsed is not None:
        print(f"  '{raw}' → {parsed:,.2f}")

# ----------------------------------------------------------
# B3 — Raising Custom Exceptions
# ----------------------------------------------------------
print("\n[ B3 ] Raising Exceptions & Custom Errors\n")

class DataValidationError(Exception):
    """Custom exception for data validation failures in pipelines."""
    pass

class SchemaError(Exception):
    """Custom exception for schema mismatches."""
    pass

def validate_record(record: dict, required_fields: list):
    """Validate a data record before loading to a database."""
    # Check required fields exist
    missing = [f for f in required_fields if f not in record]
    if missing:
        raise SchemaError(f"Missing required fields: {missing}")

    # Validate data types / ranges
    if "age" in record and not (0 <= record["age"] <= 120):
        raise DataValidationError(f"Age {record['age']} out of valid range [0-120]")

    if "email" in record and "@" not in record.get("email", ""):
        raise DataValidationError(f"Invalid email: {record['email']}")

    if "salary" in record and record["salary"] < 0:
        raise DataValidationError(f"Salary cannot be negative: {record['salary']}")

    return True

REQUIRED = ["name", "email", "age"]

test_records = [
    {"name": "Alice",  "email": "alice@example.com", "age": 30, "salary": 95000},
    {"name": "Bob",    "email": "bob@example.com",   "age": 250},
    {"name": "Carol",  "email": "not-an-email",       "age": 28},
    {"name": "David"},       # missing required fields
    {"name": "Eva",    "email": "eva@example.com",    "age": 32, "salary": -1000},
]

for record in test_records:
    try:
        validate_record(record, REQUIRED)
        print(f"  ✓ {record['name']:8} — record is valid")
    except SchemaError as e:
        print(f"  ✗ Schema Error       : {e}")
    except DataValidationError as e:
        print(f"  ✗ Validation Error   : {e}")

# ══════════════════════════════════════════════════════════
# PART C — FILE I/O
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║       F I L E   I / O        ║")
print("╚══════════════════════════════╝\n")

TEMP = "/tmp/py_fileio_demo"
os.makedirs(TEMP, exist_ok=True)

# ----------------------------------------------------------
# C1 — Reading & Writing Text Files
# ----------------------------------------------------------
print("[ C1 ] Text Files\n")

log_path = os.path.join(TEMP, "pipeline.log")

# Write a log file
with open(log_path, "w") as f:
    lines = [
        "2024-01-15 08:00:01 INFO  Pipeline started",
        "2024-01-15 08:00:05 INFO  Loaded 50,000 rows",
        "2024-01-15 08:00:12 WARN  3 records failed validation",
        "2024-01-15 08:00:45 INFO  Transformed 49,997 rows",
        "2024-01-15 08:01:02 ERROR Timeout connecting to warehouse",
        "2024-01-15 08:01:15 INFO  Retry 1/3 — succeeded",
        "2024-01-15 08:01:30 INFO  Pipeline completed",
    ]
    f.write("\n".join(lines) + "\n")

print(f"Written log to {log_path}")

# Read entire file
with open(log_path, "r") as f:
    content = f.read()
print("Full file:\n" + content)

# Read line by line + filter (grep-like)
error_lines = []
with open(log_path, "r") as f:
    for line in f:
        if "ERROR" in line or "WARN" in line:
            error_lines.append(line.strip())

print("Issues found:")
for line in error_lines:
    print(f"  !! {line}")

# Append to existing file
with open(log_path, "a") as f:
    f.write("2024-01-15 08:01:45 INFO  Log closed\n")
print("\nAppended closing entry ✓")

# ----------------------------------------------------------
# C2 — CSV Files
# ----------------------------------------------------------
print("\n[ C2 ] CSV Files\n")

csv_path = os.path.join(TEMP, "sales.csv")

# Write CSV
sales_data = [
    ["order_id","customer","product","quantity","unit_price","total"],
    ["ORD001","Alice","Laptop",  1, 1200.00, 1200.00],
    ["ORD002","Bob",  "Monitor", 2,  350.00,  700.00],
    ["ORD003","Alice","Keyboard",1,   80.00,   80.00],
    ["ORD004","Carol","Laptop",  1, 1200.00, 1200.00],
    ["ORD005","Bob",  "Webcam",  3,   90.00,  270.00],
]

with open(csv_path, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerows(sales_data)

print(f"Written {csv_path}")

# Read CSV as list of dicts
with open(csv_path, "r") as f:
    reader = csv.DictReader(f)
    orders = list(reader)

print(f"\nLoaded {len(orders)} orders:")
print(f"  Columns: {list(orders[0].keys())}")

# Aggregate: total revenue per customer (manual groupby)
totals = {}
for order in orders:
    cust  = order["customer"]
    total = float(order["total"])
    totals[cust] = totals.get(cust, 0) + total

print("\n  Customer revenue from CSV:")
for cust, rev in sorted(totals.items(), key=lambda x: x[1], reverse=True):
    print(f"    {cust:<8}: ${rev:,.2f}")

# ----------------------------------------------------------
# C3 — JSON Files (standard format for APIs and configs)
# ----------------------------------------------------------
print("\n[ C3 ] JSON Files\n")

config = {
    "pipeline": "sales_etl",
    "version" : "2.1.0",
    "source"  : {
        "type"    : "postgresql",
        "host"    : "prod-db.example.com",
        "port"    : 5432,
        "database": "transactions",
    },
    "destination": {
        "type"   : "bigquery",
        "project": "analytics-prod",
        "dataset": "sales_mart",
    },
    "schedule"      : "0 6 * * *",    # cron: 6am daily
    "enabled_tables": ["orders","customers","products"],
    "alert_emails"  : ["data-team@example.com"],
}

json_path = os.path.join(TEMP, "config.json")

# Write JSON
with open(json_path, "w") as f:
    json.dump(config, f, indent=2)

print(f"Written config to {json_path}")

# Read JSON back
with open(json_path, "r") as f:
    loaded = json.load(f)

print(f"\nLoaded config:")
print(f"  Pipeline    : {loaded['pipeline']} v{loaded['version']}")
print(f"  Source      : {loaded['source']['type']} @ {loaded['source']['host']}")
print(f"  Destination : {loaded['destination']['type']} / {loaded['destination']['dataset']}")
print(f"  Tables      : {', '.join(loaded['enabled_tables'])}")
print(f"  Schedule    : {loaded['schedule']}")

# Modifying config and saving back
loaded["version"] = "2.2.0"
loaded["enabled_tables"].append("returns")
with open(json_path, "w") as f:
    json.dump(loaded, f, indent=2)
print(f"\nUpdated version → {loaded['version']}, tables: {loaded['enabled_tables']}")

# ----------------------------------------------------------
# C4 — os module for file & directory operations
# ----------------------------------------------------------
print("\n[ C4 ] os Module — File System Operations\n")

print(f"Current directory : {os.getcwd()}")
print(f"Temp dir exists   : {os.path.exists(TEMP)}")
print(f"Files in temp dir : {os.listdir(TEMP)}")

# Path manipulation (always use os.path over string concatenation)
base_dir  = "/data/analytics"
filename  = "sales_2024_Q4.csv"
full_path = os.path.join(base_dir, filename)

print(f"\nFull path    : {full_path}")
print(f"Directory    : {os.path.dirname(full_path)}")
print(f"Filename     : {os.path.basename(full_path)}")
name, ext = os.path.splitext(filename)
print(f"Name + ext   : '{name}'  +  '{ext}'")

# Check file info
for fname in os.listdir(TEMP):
    fpath = os.path.join(TEMP, fname)
    size  = os.path.getsize(fpath)
    print(f"  {fname:<20} {size:>6} bytes")

# ══════════════════════════════════════════════════════════
# PART D — PRACTICAL PATTERN: CSV PIPELINE
# ══════════════════════════════════════════════════════════
print("\n[ BONUS ] Mini CSV ETL Pipeline\n")

def run_etl_pipeline(input_path, output_path):
    """
    Read raw sales CSV, validate, transform, and write cleaned output.
    Demonstrates: file I/O + error handling + functions all together.
    """
    rows_read    = 0
    rows_written = 0
    errors       = []

    with open(input_path, "r") as infile, \
         open(output_path, "w", newline="") as outfile:

        reader  = csv.DictReader(infile)
        fieldnames = reader.fieldnames + ["margin_pct", "tier"]
        writer  = csv.DictWriter(outfile, fieldnames=fieldnames)
        writer.writeheader()

        for i, row in enumerate(reader, start=2):    # row 2 = first data row
            rows_read += 1
            try:
                qty   = int(row["quantity"])
                price = float(row["unit_price"])
                total = qty * price

                # Validate
                if qty <= 0:
                    raise DataValidationError(f"qty={qty} must be positive")
                if price <= 0:
                    raise DataValidationError(f"price=${price} must be positive")

                # Transform
                margin_pct = round((total - qty * price * 0.6) / total * 100, 1)
                tier       = "High" if total > 500 else ("Mid" if total > 100 else "Low")

                row["total"]      = f"{total:.2f}"
                row["margin_pct"] = f"{margin_pct}%"
                row["tier"]       = tier

                writer.writerow(row)
                rows_written += 1

            except (ValueError, DataValidationError) as e:
                errors.append(f"Row {i}: {e}")

    return rows_read, rows_written, errors

in_path  = csv_path
out_path = os.path.join(TEMP, "sales_cleaned.csv")

read, written, errs = run_etl_pipeline(in_path, out_path)
print(f"Pipeline complete:")
print(f"  Rows read    : {read}")
print(f"  Rows written : {written}")
print(f"  Errors       : {len(errs)}")

# Preview output
with open(out_path) as f:
    print("\nCleaned CSV preview:")
    for line in f:
        print(f"  {line.rstrip()}")

# ----------------------------------------------------------
print("\n" + "=" * 60)
print("  Functions, Error Handling & File I/O — COMPLETE")
print("=" * 60)
