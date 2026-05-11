# ============================================================
#  PY-02 — Python Data Structures for Data Analysts
# ============================================================
# Author  : Narendar Mandala
# Purpose : Lists, Tuples, Dictionaries, and Sets — the four
#           core data structures. Analogy guide:
#             List  → a spreadsheet column (ordered, mutable)
#             Tuple → a DB record row (ordered, immutable)
#             Dict  → a lookup table / VLOOKUP target
#             Set   → a deduplicated column / DISTINCT in SQL
# Run     : python PY02_data_structures.py
# ============================================================

print("=" * 60)
print("  Python Data Structures for Data Analysts")
print("=" * 60)

# ══════════════════════════════════════════════════════════
# PART A — LISTS
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║         L I S T S            ║")
print("╚══════════════════════════════╝")
print("  Think: ordered spreadsheet column — mutable, allows duplicates\n")

# ----------------------------------------------------------
# A1 — Creating Lists
# ----------------------------------------------------------
print("[ A1 ] Creating Lists\n")

revenues   = [120, 135, 98, 160, 145, 172, 200]    # integers
regions    = ["North", "South", "East", "West"]     # strings
mixed      = [42, "Alice", 3.14, True, None]        # mixed types (valid but avoid in data work)
empty_list = []                                      # empty — populate later

print(f"revenues   : {revenues}")
print(f"regions    : {regions}")
print(f"mixed      : {mixed}")
print(f"Length     : {len(revenues)} months of revenue")

# List from range — very common
numbers = list(range(1, 11))        # [1, 2, 3, ..., 10]
evens   = list(range(0, 21, 2))     # [0, 2, 4, ..., 20]
print(f"\nrange(1,11) : {numbers}")
print(f"evens 0-20  : {evens}")

# ----------------------------------------------------------
# A2 — Indexing & Slicing
# ----------------------------------------------------------
print("\n[ A2 ] Indexing & Slicing\n")

months = ["Jan","Feb","Mar","Apr","May","Jun",
          "Jul","Aug","Sep","Oct","Nov","Dec"]

print(f"All months       : {months}")
print(f"First month      : {months[0]}")       # 0-indexed!
print(f"Last month       : {months[-1]}")
print(f"Q1 (first 3)     : {months[:3]}")
print(f"Q4 (last 3)      : {months[-3:]}")
print(f"H2 (months 7-12) : {months[6:]}")
print(f"Every other      : {months[::2]}")
print(f"Reversed         : {months[::-1]}")

# ----------------------------------------------------------
# A3 — Modifying Lists
# ----------------------------------------------------------
print("\n[ A3 ] Modifying Lists\n")

sales = [100, 200, 300]
print(f"Start : {sales}")

sales.append(400)                    # add to end
print(f"After append(400)    : {sales}")

sales.insert(0, 50)                  # insert at index 0
print(f"After insert(0, 50)  : {sales}")

sales.remove(200)                    # remove by value
print(f"After remove(200)    : {sales}")

popped = sales.pop()                 # remove & return last
print(f"After pop()          : {sales}  (popped: {popped})")

sales[1] = 250                       # update by index
print(f"After sales[1]=250   : {sales}")

sales.sort()
print(f"After sort()         : {sales}")

sales.sort(reverse=True)
print(f"sort(reverse=True)   : {sales}")

# ----------------------------------------------------------
# A4 — List Operations & Methods
# ----------------------------------------------------------
print("\n[ A4 ] List Operations\n")

scores = [85, 92, 78, 95, 88, 92, 79, 65, 92, 88]
print(f"scores         : {scores}")
print(f"sum            : {sum(scores)}")
print(f"min / max      : {min(scores)} / {max(scores)}")
print(f"average        : {sum(scores)/len(scores):.2f}")
print(f"count(92)      : {scores.count(92)}")
print(f"index of 95    : {scores.index(95)}")
print(f"sorted copy    : {sorted(scores)}")                      # non-destructive
print(f"unique (set)   : {sorted(set(scores))}")                 # deduplicated

# List concatenation
q1 = [100, 110, 105]
q2 = [120, 135, 130]
year = q1 + q2
print(f"\nq1 + q2 = {year}")

# Check membership (like SQL's IN)
target_region = "South"
available = ["North", "East", "West"]
print(f"'{target_region}' in available: {target_region in available}")

# ----------------------------------------------------------
# A5 — List Comprehensions (the Pythonic way to transform data)
# ----------------------------------------------------------
print("\n[ A5 ] List Comprehensions\n")
print("  Pattern: [expression FOR item IN iterable IF condition]\n")

prices = [29.99, 14.50, 89.99, 45.00, 120.00, 9.99]

# Simple transformation — apply 10% tax
with_tax = [round(p * 1.10, 2) for p in prices]
print(f"Prices          : {prices}")
print(f"With 10% tax    : {with_tax}")

# Filter — only prices over $30
premium = [p for p in prices if p > 30]
print(f"Premium (>$30)  : {premium}")

# Filter + transform combined
discounted = [round(p * 0.9, 2) for p in prices if p > 30]
print(f"Discounted >$30 : {discounted}")

# String transformation (equivalent to Excel UPPER on a column)
names = ["alice", "BOB", "  Carol  ", "david"]
clean_names = [n.strip().title() for n in names]
print(f"\nRaw names     : {names}")
print(f"Cleaned names : {clean_names}")

# Nested list comprehension — flatten a 2D list
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat   = [val for row in matrix for val in row]
print(f"\nMatrix : {matrix}")
print(f"Flat   : {flat}")

# Conditional expression inside comprehension
grades = [55, 72, 88, 45, 91, 63, 78]
labels = ["Pass" if g >= 60 else "Fail" for g in grades]
print(f"\nGrades : {grades}")
print(f"Labels : {labels}")

# ══════════════════════════════════════════════════════════
# PART B — TUPLES
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║        T U P L E S           ║")
print("╚══════════════════════════════╝")
print("  Think: immutable record row — can't be changed after creation\n")

# ----------------------------------------------------------
# B1 — Creating & Using Tuples
# ----------------------------------------------------------
print("[ B1 ] Tuples — Immutable Sequences\n")

# A single database record row
employee_record = ("E001", "Alice Smith", "Engineering", 95000, True)
print(f"Record : {employee_record}")

# Unpacking — extract values to named variables
emp_id, name, dept, salary, is_active = employee_record
print(f"  ID      : {emp_id}")
print(f"  Name    : {name}")
print(f"  Dept    : {dept}")
print(f"  Salary  : ${salary:,}")
print(f"  Active  : {is_active}")

# Ignore parts with _ (convention)
_, emp_name, emp_dept, *_ = employee_record
print(f"\nJust name & dept: {emp_name}, {emp_dept}")

# Named tuples — like lightweight data classes (great for structured data)
from collections import namedtuple
Sale = namedtuple("Sale", ["date", "product", "quantity", "unit_price"])

s1 = Sale("2024-01-15", "Laptop",  2, 1200.00)
s2 = Sale("2024-01-16", "Monitor", 5,  350.00)
s3 = Sale("2024-01-17", "Laptop",  1, 1200.00)

for sale in [s1, s2, s3]:
    total = sale.quantity * sale.unit_price
    print(f"  {sale.date}  {sale.product:<10}  qty={sale.quantity}  "
          f"unit=${sale.unit_price:,.2f}  total=${total:,.2f}")

# ----------------------------------------------------------
# B2 — When to use Tuple vs List
# ----------------------------------------------------------
print("\n[ B2 ] Tuple vs List — When to Use Which\n")

# Use TUPLE for: fixed-structure records, function returns, dict keys
rgb_red    = (255, 0, 0)        # immutable colour constant
gps_coord  = (37.7749, -122.4194)  # lat/lon pair

# Multiple return values from a function (Python returns a tuple)
def min_max_avg(data):
    return min(data), max(data), sum(data)/len(data)

lo, hi, avg = min_max_avg([85, 92, 78, 95, 88])
print(f"Min={lo}, Max={hi}, Avg={avg:.2f}")

# Tuples as dictionary keys (lists cannot be dict keys)
location_data = {
    (40.7128, -74.0060): "New York",
    (51.5074, -0.1278) : "London",
    (35.6762, 139.6503): "Tokyo",
}
print(f"\nLookup (35.67, 139.65): {location_data[(35.6762, 139.6503)]}")

# ══════════════════════════════════════════════════════════
# PART C — DICTIONARIES
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║   D I C T I O N A R I E S    ║")
print("╚══════════════════════════════╝")
print("  Think: VLOOKUP table — key → value mapping\n")

# ----------------------------------------------------------
# C1 — Creating & Accessing Dictionaries
# ----------------------------------------------------------
print("[ C1 ] Creating & Accessing\n")

product = {
    "id"         : "P001",
    "name"       : "Wireless Keyboard",
    "category"   : "Electronics",
    "price"      : 79.99,
    "stock"      : 250,
    "in_stock"   : True,
    "tags"       : ["wireless", "bluetooth", "office"],
}

print(f"Product name   : {product['name']}")
print(f"Price          : ${product['price']:.2f}")
print(f"Tags           : {', '.join(product['tags'])}")

# Safe access — .get() returns None (or default) if key missing
print(f"\nRating         : {product.get('rating', 'N/A')}")       # key doesn't exist
print(f"Category       : {product.get('category', 'Unknown')}")   # key exists

# Check if key exists
print(f"\n'price' in product  : {'price' in product}")
print(f"'rating' in product : {'rating' in product}")

# ----------------------------------------------------------
# C2 — Modifying Dictionaries
# ----------------------------------------------------------
print("\n[ C2 ] Modifying Dictionaries\n")

config = {"host": "localhost", "port": 5432, "db": "analytics"}
print(f"Original : {config}")

config["password"] = "secret123"      # add new key
config["port"]     = 5433             # update existing
del config["password"]                # delete a key
config.update({"db": "prod_db", "timeout": 30})   # bulk update

print(f"Modified : {config}")

# ----------------------------------------------------------
# C3 — Iterating Dictionaries (essential for data processing)
# ----------------------------------------------------------
print("\n[ C3 ] Iterating Dictionaries\n")

monthly_sales = {
    "Jan": 42000, "Feb": 38000, "Mar": 55000,
    "Apr": 61000, "May": 58000, "Jun": 72000,
}

# Loop over keys
print("Keys   :", list(monthly_sales.keys()))

# Loop over values
total = sum(monthly_sales.values())
print(f"Total 6-month sales: ${total:,}")

# Loop over key-value pairs — the most common pattern
print("\nMonthly breakdown:")
for month, sales in monthly_sales.items():
    bar = "█" * (sales // 5000)
    print(f"  {month}: ${sales:>6,}  {bar}")

# ----------------------------------------------------------
# C4 — Dictionary Comprehensions
# ----------------------------------------------------------
print("\n[ C4 ] Dictionary Comprehensions\n")

# Apply 15% growth to each month's figures
projected = {month: round(sales * 1.15) for month, sales in monthly_sales.items()}
print("Projected (15% growth):", projected)

# Filter — only months with sales > 55000
strong_months = {m: s for m, s in monthly_sales.items() if s > 55000}
print("Strong months (>55k)  :", strong_months)

# Build a lookup dict from two lists (like a zip/VLOOKUP)
codes   = ["NYC", "LAX", "ORD", "DFW"]
cities  = ["New York", "Los Angeles", "Chicago", "Dallas"]
airport_lookup = dict(zip(codes, cities))
print("Airport lookup         :", airport_lookup)
print("LAX =", airport_lookup["LAX"])

# ----------------------------------------------------------
# C5 — Nested Dictionaries (JSON-like structures from APIs)
# ----------------------------------------------------------
print("\n[ C5 ] Nested Dictionaries\n")

# Think: a row in a NoSQL database or a JSON API response
employees = {
    "E001": {"name": "Alice", "dept": "Engineering", "salary": 95000,
             "skills": ["Python", "SQL", "ML"]},
    "E002": {"name": "Bob",   "dept": "Marketing",   "salary": 68000,
             "skills": ["Excel", "Power BI", "SQL"]},
    "E003": {"name": "Carol", "dept": "Engineering", "salary": 112000,
             "skills": ["Python", "Spark", "Scala"]},
}

for emp_id, info in employees.items():
    skills_str = ", ".join(info["skills"])
    print(f"  {emp_id} | {info['name']:<8} | {info['dept']:<15} | "
          f"${info['salary']:>7,} | Skills: {skills_str}")

# Deep access
print(f"\nAlice's first skill : {employees['E001']['skills'][0]}")
print(f"Carol's salary      : ${employees['E003']['salary']:,}")

# ══════════════════════════════════════════════════════════
# PART D — SETS
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║          S E T S             ║")
print("╚══════════════════════════════╝")
print("  Think: SELECT DISTINCT — unordered, no duplicates\n")

# ----------------------------------------------------------
# D1 — Creating Sets & Deduplication
# ----------------------------------------------------------
print("[ D1 ] Sets — Unique Collections\n")

# Deduplicate a list (very common in data cleaning)
raw_cities = ["NYC", "LA", "NYC", "Chicago", "LA", "Boston", "NYC", "Miami"]
unique_cities = set(raw_cities)
print(f"Raw      : {raw_cities}")
print(f"Unique   : {sorted(unique_cities)}")
print(f"Reduced from {len(raw_cities)} → {len(unique_cities)} entries")

# ----------------------------------------------------------
# D2 — Set Operations (SQL-style joins / comparisons)
# ----------------------------------------------------------
print("\n[ D2 ] Set Operations — SQL Equivalents\n")

# Two product categories from different regions
region_a = {"Electronics", "Clothing", "Home", "Sports", "Books"}
region_b = {"Electronics", "Clothing", "Automotive", "Sports", "Garden"}

print(f"Region A : {sorted(region_a)}")
print(f"Region B : {sorted(region_b)}")

# INNER JOIN equivalent — products in BOTH
both     = region_a & region_b        # or .intersection()
print(f"\nIn BOTH (∩)           : {sorted(both)}")

# FULL OUTER — products in either
either   = region_a | region_b        # or .union()
print(f"In EITHER (∪)         : {sorted(either)}")

# Only in A (like LEFT ANTI-JOIN)
only_a   = region_a - region_b        # or .difference()
print(f"Only in A             : {sorted(only_a)}")

# Only in B
only_b   = region_b - region_a
print(f"Only in B             : {sorted(only_b)}")

# In one but not both (XOR)
xor      = region_a ^ region_b        # or .symmetric_difference()
print(f"Exclusive (A⊕B)       : {sorted(xor)}")

# Subset / superset checks
core_products = {"Electronics", "Clothing"}
print(f"\ncore ⊆ region_a : {core_products.issubset(region_a)}")
print(f"region_a ⊇ core : {region_a.issuperset(core_products)}")

# ----------------------------------------------------------
# D3 — Practical Set Use Cases
# ----------------------------------------------------------
print("\n[ D3 ] Practical Use Cases\n")

# Find customers who bought in BOTH months (churn detection)
jan_buyers = {"C001", "C002", "C003", "C005", "C007", "C009"}
feb_buyers = {"C001", "C003", "C004", "C007", "C010"}

repeat_customers  = jan_buyers & feb_buyers
churned_customers = jan_buyers - feb_buyers
new_customers     = feb_buyers - jan_buyers

print(f"Jan buyers          : {sorted(jan_buyers)}")
print(f"Feb buyers          : {sorted(feb_buyers)}")
print(f"Repeat (both months): {sorted(repeat_customers)}")
print(f"Churned (Jan only)  : {sorted(churned_customers)}")
print(f"New in Feb          : {sorted(new_customers)}")

# Fast membership check (O(1) — much faster than list 'in' for large data)
large_allowlist = set(range(1, 100_001))        # 100k IDs
print(f"\n50000 in allowlist  : {50000 in large_allowlist}")
print(f"200000 in allowlist : {200000 in large_allowlist}")

# ══════════════════════════════════════════════════════════
# PART E — Choosing the Right Structure
# ══════════════════════════════════════════════════════════
print("\n[ SUMMARY ] Which Structure to Use?\n")

summary = {
    "List  []" : "Ordered sequence, duplicates OK, mutable — use for columns of data",
    "Tuple ()" : "Ordered record, immutable — use for fixed rows, function returns",
    "Dict  {}" : "Key→Value mapping — use for lookups, configs, JSON-like records",
    "Set   {}" : "Unique unordered values — use for dedup, membership, set algebra",
}
for struct, desc in summary.items():
    print(f"  {struct} : {desc}")

print("\n" + "=" * 60)
print("  Data Structures — COMPLETE")
print("=" * 60)
