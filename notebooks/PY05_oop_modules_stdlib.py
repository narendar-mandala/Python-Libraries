# ============================================================
#  PY-05 — OOP, Modules & Python's Data Analyst Toolkit
# ============================================================
# Author  : Narendar Mandala
# Purpose : Object-oriented programming basics, working with
#           modules, and the Python standard library features
#           every data analyst uses daily.
# Covers  : Classes, inheritance, collections, itertools,
#           functools, re (regex), random, math, pprint
# Run     : python PY05_oop_modules_stdlib.py
# ============================================================

print("=" * 60)
print("  OOP, Modules & the Data Analyst's Standard Library")
print("=" * 60)

# ══════════════════════════════════════════════════════════
# PART A — OBJECT-ORIENTED PROGRAMMING
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║   O B J E C T S  &  C L A S S║")
print("╚══════════════════════════════╝")
print("  Think: a class is a template for a row type;")
print("  an object is one instance of that row.\n")

# ----------------------------------------------------------
# A1 — A Basic Class
# ----------------------------------------------------------
print("[ A1 ] Defining a Class\n")

class Customer:
    """
    Represents a customer in a CRM system.
    A class bundles data (attributes) + behaviour (methods) together.
    """

    # Class attribute — shared by ALL instances
    company_name = "Acme Corp"

    def __init__(self, customer_id: str, name: str, email: str, tier: str = "Standard"):
        """Constructor — called when you create a new Customer object."""
        # Instance attributes — unique per object
        self.customer_id = customer_id
        self.name        = name
        self.email       = email
        self.tier        = tier
        self.orders      = []            # empty list — will grow
        self.is_active   = True

    def place_order(self, product: str, amount: float):
        """Record a new order for this customer."""
        order = {"product": product, "amount": amount}
        self.orders.append(order)

    def total_spend(self) -> float:
        """Calculate total lifetime value."""
        return sum(o["amount"] for o in self.orders)

    def upgrade_tier(self):
        """Auto-upgrade tier based on spend."""
        spend = self.total_spend()
        if spend >= 10_000:
            self.tier = "Platinum"
        elif spend >= 5_000:
            self.tier = "Gold"
        elif spend >= 1_000:
            self.tier = "Silver"

    def __repr__(self):
        """Developer-friendly string representation (shown in debugging)."""
        return f"Customer(id={self.customer_id}, name={self.name!r}, tier={self.tier})"

    def __str__(self):
        """User-friendly string representation (shown in print)."""
        return (f"[{self.customer_id}] {self.name} | {self.tier} | "
                f"${self.total_spend():,.2f} total spend | "
                f"{len(self.orders)} orders")


# Create instances
alice = Customer("C001", "Alice Smith", "alice@example.com", "Silver")
bob   = Customer("C002", "Bob Jones",   "bob@example.com")
carol = Customer("C003", "Carol Lee",   "carol@example.com")

# Place orders
alice.place_order("Laptop",   1200)
alice.place_order("Monitor",   350)
alice.place_order("Keyboard",   80)
alice.place_order("Laptop",   1200)
alice.place_order("Docking Station", 250)

bob.place_order("Monitor",  350)
bob.place_order("Webcam",    90)

carol.place_order("Enterprise Suite", 8500)

# Call methods
for cust in [alice, bob, carol]:
    cust.upgrade_tier()
    print(f"  {cust}")

print(f"\nClass attribute: {alice.company_name}")
print(f"Repr: {alice!r}")

# ----------------------------------------------------------
# A2 — Inheritance (DRY in class hierarchies)
# ----------------------------------------------------------
print("\n[ A2 ] Inheritance\n")

class DataProcessor:
    """Base class — common behaviour for all data processors."""

    def __init__(self, name: str, version: str = "1.0"):
        self.name    = name
        self.version = version
        self._log    = []              # private-ish attribute (convention)

    def log(self, message: str):
        import datetime
        ts = datetime.datetime.now().strftime("%H:%M:%S")
        entry = f"{ts} [{self.name}] {message}"
        self._log.append(entry)
        print(f"  {entry}")

    def show_log(self):
        print(f"\n  Log for {self.name} ({len(self._log)} entries):")
        for entry in self._log:
            print(f"    {entry}")

    def process(self, data):
        """Override in subclasses."""
        raise NotImplementedError("Subclasses must implement process()")


class CSVLoader(DataProcessor):
    """Loads data from a CSV file."""

    def __init__(self, filepath: str):
        super().__init__(name="CSVLoader")   # call parent __init__
        self.filepath = filepath
        self.rows_loaded = 0

    def process(self, data=None):
        self.log(f"Reading {self.filepath}")
        # Simulate loading
        rows = [{"id": i, "value": i * 10} for i in range(1, 6)]
        self.rows_loaded = len(rows)
        self.log(f"Loaded {self.rows_loaded} rows")
        return rows


class DataCleaner(DataProcessor):
    """Cleans and validates data rows."""

    def __init__(self):
        super().__init__(name="DataCleaner", version="2.1")
        self.rows_cleaned = 0
        self.rows_dropped = 0

    def process(self, data: list) -> list:
        self.log(f"Cleaning {len(data)} rows")
        cleaned = []
        for row in data:
            if row.get("value") and row["value"] > 0:
                row["value_log"] = round(row["value"] ** 0.5, 3)
                cleaned.append(row)
                self.rows_cleaned += 1
            else:
                self.rows_dropped += 1
        self.log(f"Cleaned={self.rows_cleaned}, Dropped={self.rows_dropped}")
        return cleaned


class DataWriter(DataProcessor):
    """Writes processed data to output."""

    def __init__(self, output_path: str):
        super().__init__(name="DataWriter")
        self.output_path = output_path

    def process(self, data: list):
        self.log(f"Writing {len(data)} rows to {self.output_path}")
        self.log(f"Write complete ✓")
        return True


# Compose a simple pipeline from the three processors
print("Running 3-step data pipeline:\n")
loader  = CSVLoader("/data/sales.csv")
cleaner = DataCleaner()
writer  = DataWriter("/output/sales_clean.csv")

raw_data     = loader.process()
clean_data   = cleaner.process(raw_data)
writer.process(clean_data)

print(f"\n  Pipeline summary: {loader.rows_loaded} in → {cleaner.rows_cleaned} out")

# ----------------------------------------------------------
# A3 — Dataclass (Python 3.7+ — less boilerplate)
# ----------------------------------------------------------
print("\n[ A3 ] Dataclasses\n")

from dataclasses import dataclass, field

@dataclass
class SaleRecord:
    """A clean, minimal data class for a sale record."""
    order_id   : str
    product    : str
    quantity   : int
    unit_price : float
    discount   : float = 0.0               # default value

    # Computed property (not stored, calculated on access)
    @property
    def total(self) -> float:
        return self.quantity * self.unit_price * (1 - self.discount)

    @property
    def tier(self) -> str:
        if self.total > 1000: return "Large"
        if self.total > 200:  return "Medium"
        return "Small"


records = [
    SaleRecord("ORD001", "Laptop",   2, 1200.00, 0.05),
    SaleRecord("ORD002", "Monitor",  3,  350.00),
    SaleRecord("ORD003", "Keyboard", 5,   80.00, 0.10),
]

print(f"  {'Order':<8} {'Product':<12} {'Qty':>4} {'Price':>8} {'Disc':>6} {'Total':>10} {'Tier'}")
print("  " + "─" * 60)
for r in records:
    print(f"  {r.order_id:<8} {r.product:<12} {r.quantity:>4} "
          f"${r.unit_price:>7,.2f} {r.discount:>5.0%}  ${r.total:>9,.2f} {r.tier}")

# ══════════════════════════════════════════════════════════
# PART B — COLLECTIONS MODULE
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║     C O L L E C T I O N S    ║")
print("╚══════════════════════════════╝\n")

from collections import Counter, defaultdict, OrderedDict, deque

# ----------------------------------------------------------
# B1 — Counter: frequency counting
# ----------------------------------------------------------
print("[ B1 ] Counter — Frequency Counting\n")

words = "the quick brown fox jumps over the lazy dog the fox".split()
word_freq = Counter(words)

print("Word frequencies:")
for word, count in word_freq.most_common(5):
    bar = "█" * count
    print(f"  {word:<8}: {count}  {bar}")

# Counter on a category column
categories = ["Electronics","Clothing","Electronics","Electronics",
              "Furniture","Clothing","Electronics","Books","Furniture","Clothing"]
cat_counts = Counter(categories)
print(f"\nCategory distribution: {dict(cat_counts.most_common())}")
print(f"Most common: {cat_counts.most_common(1)[0][0]}")

# ----------------------------------------------------------
# B2 — defaultdict: groupby without KeyError
# ----------------------------------------------------------
print("\n[ B2 ] defaultdict — Safe GroupBy\n")

transactions = [
    ("Alice", 120), ("Bob", 80), ("Alice", 250),
    ("Carol", 90),  ("Bob", 170), ("Alice", 60),
    ("Carol", 310), ("Bob", 45),
]

# Without defaultdict you'd need: if key not in d: d[key] = []
grouped = defaultdict(list)
for name, amount in transactions:
    grouped[name].append(amount)

print("Transactions by customer:")
for name, amounts in sorted(grouped.items()):
    total = sum(amounts)
    print(f"  {name:<8}: {amounts}  → total=${total}")

# defaultdict(int) for counting without initialisation
letter_count = defaultdict(int)
for char in "Hello World Python":
    if char != " ":
        letter_count[char.lower()] += 1

print(f"\nTop 5 letters in 'Hello World Python':")
for char, cnt in sorted(letter_count.items(), key=lambda x: x[1], reverse=True)[:5]:
    print(f"  '{char}': {cnt}")

# ----------------------------------------------------------
# B3 — deque: efficient queue (for sliding windows, buffers)
# ----------------------------------------------------------
print("\n[ B3 ] deque — Sliding Window\n")

# Keep last N readings in a circular buffer
from collections import deque
buffer = deque(maxlen=5)

sensor_readings = [10, 12, 11, 15, 9, 14, 18, 12, 11, 16, 20, 13]
print("Sliding window (last 5 readings):")
for reading in sensor_readings:
    buffer.append(reading)
    avg = sum(buffer) / len(buffer)
    print(f"  Add {reading:>3} → window={list(buffer)}  avg={avg:.1f}")

# ══════════════════════════════════════════════════════════
# PART C — ITERTOOLS & FUNCTOOLS
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║  ITERTOOLS & FUNCTOOLS       ║")
print("╚══════════════════════════════╝\n")

import itertools
import functools

print("[ C1 ] itertools\n")

# chain — combine multiple iterables (flatten datasets)
q1 = [100, 110, 105]
q2 = [120, 135, 130]
q3 = [140, 155, 150]
all_months = list(itertools.chain(q1, q2, q3))
print(f"chain q1+q2+q3 : {all_months}")

# islice — take first N items (like SQL LIMIT)
from itertools import islice
first_5 = list(islice(iter(range(1, 1000)), 5))
print(f"islice(first 5): {first_5}")

# groupby — group sorted data (requires pre-sorting!)
products = [
    {"cat": "Electronics", "name": "Laptop",  "price": 1200},
    {"cat": "Electronics", "name": "Monitor",  "price": 350},
    {"cat": "Furniture",   "name": "Desk",     "price": 450},
    {"cat": "Furniture",   "name": "Chair",    "price": 280},
    {"cat": "Electronics", "name": "Keyboard", "price": 80},
]
products.sort(key=lambda x: x["cat"])    # MUST sort before groupby

print("\nProducts by category (itertools.groupby):")
for cat, group in itertools.groupby(products, key=lambda x: x["cat"]):
    items = list(group)
    names = [i["name"] for i in items]
    avg_p = sum(i["price"] for i in items) / len(items)
    print(f"  {cat:<15}: {names}  avg price=${avg_p:.0f}")

# combinations / permutations — useful in feature engineering
features = ["age", "salary", "experience"]
print(f"\ncombinations(2): {list(itertools.combinations(features, 2))}")
print(f"permutations(2): {list(itertools.permutations(features, 2))}")

# accumulate — running totals (no NumPy needed!)
monthly = [42, 38, 55, 61, 58, 72]
running = list(itertools.accumulate(monthly))
print(f"\nMonthly sales  : {monthly}")
print(f"Running total  : {running}")

print("\n[ C2 ] functools\n")

# reduce — aggregate a list to a single value
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
product_of_all = functools.reduce(lambda x, y: x * y, numbers)
print(f"reduce(multiply, 1..10) = {product_of_all:,}")

# lru_cache — memoisation (cache expensive function calls)
@functools.lru_cache(maxsize=128)
def fibonacci(n: int) -> int:
    """Fibonacci with memoisation — exponential → linear time."""
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)

import time
start = time.perf_counter()
result = fibonacci(35)
elapsed = time.perf_counter() - start
print(f"fibonacci(35)   = {result}  ({elapsed:.4f}s with cache)")
print(f"Cache info      : {fibonacci.cache_info()}")

# partial — freeze some arguments
from functools import partial

def apply_tax(amount, rate):
    return round(amount * (1 + rate), 2)

# Create specialised versions
apply_vat     = partial(apply_tax, rate=0.20)   # VAT fixed at 20%
apply_service = partial(apply_tax, rate=0.18)   # service tax

prices = [100, 250, 89.99, 1200]
print(f"\nPrices        : {prices}")
print(f"With 20% VAT  : {[apply_vat(p) for p in prices]}")
print(f"With 18% svc  : {[apply_service(p) for p in prices]}")

# ══════════════════════════════════════════════════════════
# PART D — REGEX FOR DATA CLEANING
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║   R E G E X  (re module)     ║")
print("╚══════════════════════════════╝")
print("  Essential for cleaning messy text data in pipelines\n")

import re

print("[ D1 ] Pattern Matching & Extraction\n")

# Email validation
emails = ["user@example.com", "bad-email", "alice.smith@co.uk",
          "@nouser.com", "valid+tag@domain.org", "no_at_sign"]
email_pattern = re.compile(r"^[\w.+\-]+@[\w\-]+\.[a-zA-Z]{2,}$")
for e in emails:
    valid = "✓" if email_pattern.match(e) else "✗"
    print(f"  {valid} {e}")

# Extract phone numbers from messy text
print("\n[ D2 ] Extracting Patterns\n")
text_with_phones = """
Contact info: 
John Smith   +1-800-555-1234  or (800) 555-5678
Support line: 1.800.555.9999
Emergency:    800-HELP (not a real number)
"""
phone_pattern = re.findall(r"[\+\(]?[\d][\d\s\-\.\(\)]{8,}[\d]", text_with_phones)
print("Extracted phone numbers:")
for p in phone_pattern:
    print(f"  → {p.strip()}")

# Clean up messy price strings
print("\n[ D3 ] Data Cleaning with Regex\n")
raw_prices = ["$1,299.99", "USD 450.00", "€789", "£1.2K", "1200", "$-50 (credit)"]
for raw in raw_prices:
    # Remove currency symbols, commas, letters (except digits and decimal)
    cleaned = re.sub(r"[^\d.]", "", re.sub(r"K", "000", raw))
    try:
        value = float(cleaned) if cleaned else None
        print(f"  '{raw:<18}' → {value}")
    except ValueError:
        print(f"  '{raw:<18}' → unparseable")

# Named groups — extract structured data from text
print("\n[ D4 ] Named Groups — Structured Extraction\n")

log_entries = [
    "2024-01-15 08:30:22 ERROR db_connector: Connection timeout after 30s",
    "2024-01-15 08:30:25 INFO  etl_runner:  Loaded 50000 rows successfully",
    "2024-01-15 08:30:28 WARN  validator:   12 records failed schema check",
]

log_pattern = re.compile(
    r"(?P<date>\d{4}-\d{2}-\d{2})\s+"
    r"(?P<time>\d{2}:\d{2}:\d{2})\s+"
    r"(?P<level>\w+)\s+"
    r"(?P<module>\w+):\s+"
    r"(?P<message>.+)"
)

print(f"  {'Date':<12} {'Time':<10} {'Level':<6} {'Module':<15} Message")
print("  " + "─" * 70)
for entry in log_entries:
    m = log_pattern.match(entry)
    if m:
        d = m.groupdict()
        print(f"  {d['date']:<12} {d['time']:<10} {d['level']:<6} "
              f"{d['module']:<15} {d['message']}")

# ══════════════════════════════════════════════════════════
# PART E — MATH & RANDOM MODULES
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║    math  &  random           ║")
print("╚══════════════════════════════╝\n")

import math
import random

print("[ E1 ] math module\n")

print(f"  math.pi         = {math.pi:.6f}")
print(f"  math.e          = {math.e:.6f}")
print(f"  math.sqrt(144)  = {math.sqrt(144)}")
print(f"  math.log(100)   = {math.log(100):.4f}   (natural log)")
print(f"  math.log10(100) = {math.log10(100):.4f}   (log base 10)")
print(f"  math.log2(64)   = {math.log2(64):.0f}       (log base 2)")
print(f"  math.ceil(4.2)  = {math.ceil(4.2)}")
print(f"  math.floor(4.9) = {math.floor(4.9)}")
print(f"  math.factorial(6)={math.factorial(6)}")
print(f"  math.comb(10,3) = {math.comb(10, 3)}   (10 choose 3)")
print(f"  math.inf        = {math.inf}")
print(f"  math.isnan(float('nan')): {math.isnan(float('nan'))}")

print("\n[ E2 ] random module\n")

random.seed(42)
print(f"  random.random()          = {random.random():.4f}  (float [0,1))")
print(f"  random.randint(1,100)    = {random.randint(1,100)}")
print(f"  random.uniform(5.0,10.0) = {random.uniform(5.0,10.0):.3f}")
print(f"  random.choice(['A','B','C']) = {random.choice(['A','B','C'])}")

population = list(range(1, 51))
sample_5   = random.sample(population, 5)
print(f"  random.sample(1-50, 5)   = {sample_5}")

items = ["Mon","Tue","Wed","Thu","Fri"]
random.shuffle(items)
print(f"  After shuffle            = {items}")

# Simulate A/B test assignment
n_users = 10
print(f"\n  A/B test group assignment ({n_users} users):")
for i in range(1, n_users + 1):
    group = random.choices(["Control","Treatment"], weights=[0.5, 0.5])[0]
    print(f"    User {i:02d}: {group}")

# ══════════════════════════════════════════════════════════
print("\n[ REFERENCE ] Python Data Analyst Cheat Sheet\n")

cheatsheet = {
    "String ops"        : "strip, split, replace, upper, lower, format, f-strings",
    "List ops"          : "append, extend, sort, sorted, zip, enumerate, comprehensions",
    "Dict ops"          : ".items(), .get(), update, comprehensions, json.loads/dumps",
    "Set ops"           : "& (and), | (or), - (diff), ^ (xor), in",
    "Iteration"         : "for/in, while, break, continue, enumerate, zip",
    "Error handling"    : "try/except/finally, raise, custom exceptions",
    "File I/O"          : "open/with, csv.DictReader, json.load/dump, os.path",
    "Functions"         : "def, return, *args, **kwargs, lambda, @decorators",
    "OOP"               : "class, __init__, self, inheritance (super()), @property",
    "Collections"       : "Counter, defaultdict, deque — from collections",
    "Itertools"         : "chain, islice, groupby, combinations, accumulate",
    "Functools"         : "reduce, lru_cache, partial — from functools",
    "Regex"             : "re.match/search/findall/sub/compile — from re",
    "Math/Random"       : "math.sqrt/log/ceil/floor — random.seed/choice/sample",
}

for topic, summary in cheatsheet.items():
    print(f"  {topic:<20}: {summary}")

print("\n" + "=" * 60)
print("  OOP, Modules & Standard Library — COMPLETE")
print("=" * 60)
