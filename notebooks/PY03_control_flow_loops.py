# ============================================================
#  PY-03 — Control Flow: If/Else, Loops & Comprehensions
# ============================================================
# Author  : Narendar Mandala
# Purpose : Decision-making and iteration — the logical engine
#           behind every data pipeline, ETL job, and report.
#           These replace IF(), nested IFs, and array formulas
#           in Excel, and WHERE/CASE WHEN in SQL.
# Run     : python PY03_control_flow_loops.py
# ============================================================

print("=" * 60)
print("  Control Flow — If/Else, Loops & Comprehensions")
print("=" * 60)

# ══════════════════════════════════════════════════════════
# PART A — IF / ELIF / ELSE
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║       I F   /   E L S E      ║")
print("╚══════════════════════════════╝")
print("  Think: Excel IF(), IFS() or SQL CASE WHEN\n")

# ----------------------------------------------------------
# A1 — Basic if/elif/else
# ----------------------------------------------------------
print("[ A1 ] Basic Branching\n")

def classify_customer(spend):
    """Segment customer by annual spend — like a CASE WHEN in SQL."""
    if spend >= 10000:
        return "Platinum"
    elif spend >= 5000:
        return "Gold"
    elif spend >= 1000:
        return "Silver"
    else:
        return "Standard"

test_spends = [450, 1200, 5500, 12000, 800, 9999]
for spend in test_spends:
    tier = classify_customer(spend)
    print(f"  Spend ${spend:>6,} → {tier}")

# ----------------------------------------------------------
# A2 — Compound Conditions (and / or / not)
# ----------------------------------------------------------
print("\n[ A2 ] Compound Conditions\n")

def loan_eligibility(age, income, credit_score, employment_years):
    """Rule-based loan approval — mirrors business logic in real analytics."""
    if age < 18:
        return "DENIED", "Applicant must be 18+"
    if credit_score < 580:
        return "DENIED", f"Credit score {credit_score} below minimum (580)"
    if income < 30000:
        return "DENIED", f"Income ${income:,} below minimum ($30,000)"
    if credit_score >= 720 and income >= 75000 and employment_years >= 2:
        return "APPROVED", "Premium rate offered"
    if credit_score >= 650 and income >= 45000:
        return "APPROVED", "Standard rate"
    if credit_score >= 600 or (income >= 60000 and employment_years >= 3):
        return "REVIEW",   "Manual review required"
    return "DENIED", "Does not meet criteria"

applicants = [
    ("Alice",  30, 95000, 740, 8),
    ("Bob",    25, 42000, 660, 3),
    ("Carol",  17, 25000, 700, 0),
    ("David",  40, 28000, 550, 10),
    ("Eva",    35, 65000, 620, 4),
    ("Frank",  28, 38000, 595, 1),
]

print(f"  {'Name':<8} {'Age':>4} {'Income':>8} {'Score':>6} {'Exp':>4}  {'Decision':<12} Reason")
print("  " + "─" * 72)
for name, age, income, score, exp in applicants:
    decision, reason = loan_eligibility(age, income, score, exp)
    indicator = "✓" if decision == "APPROVED" else ("⚠" if decision == "REVIEW" else "✗")
    print(f"  {name:<8} {age:>4} ${income:>7,} {score:>6} {exp:>4}y  "
          f"{indicator} {decision:<10} {reason}")

# ----------------------------------------------------------
# A3 — Ternary / Inline If (one-liner)
# ----------------------------------------------------------
print("\n[ A3 ] Inline If (Ternary)\n")

scores = [45, 72, 88, 55, 91, 63]
for s in scores:
    result = "PASS" if s >= 60 else "FAIL"
    print(f"  Score {s}: {result}")

# ══════════════════════════════════════════════════════════
# PART B — FOR LOOPS
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║       F O R   L O O P S      ║")
print("╚══════════════════════════════╝")
print("  Think: iterating over rows in a table\n")

# ----------------------------------------------------------
# B1 — Iterating over lists, strings, ranges
# ----------------------------------------------------------
print("[ B1 ] Basic For Loops\n")

# Over a list
departments = ["Engineering", "Marketing", "HR", "Finance"]
print("Departments:")
for dept in departments:
    print(f"  - {dept}")

# Over a range (like a row counter)
print("\nSquares 1–5:")
for i in range(1, 6):
    print(f"  {i}² = {i**2}")

# Over a string
word = "Python"
print(f"\nLetters in '{word}':", end=" ")
for char in word:
    print(char, end=" ")
print()

# ----------------------------------------------------------
# B2 — enumerate() — loop with index (use instead of range+index)
# ----------------------------------------------------------
print("\n[ B2 ] enumerate() — Loop with Index\n")

products = ["Laptop", "Monitor", "Keyboard", "Mouse", "Webcam"]
prices   = [1200, 350, 80, 35, 90]

print(f"  {'#':<4} {'Product':<12} {'Price':>8}")
print("  " + "─" * 28)
for i, (product, price) in enumerate(zip(products, prices), start=1):
    print(f"  {i:<4} {product:<12} ${price:>7,}")

# ----------------------------------------------------------
# B3 — zip() — loop over multiple lists simultaneously
# ----------------------------------------------------------
print("\n[ B3 ] zip() — Parallel Iteration\n")

actuals  = [120, 135, 98, 160, 145, 172]
targets  = [110, 130, 115, 155, 150, 165]
months   = ["Jan","Feb","Mar","Apr","May","Jun"]

print(f"  {'Month':<6} {'Actual':>8} {'Target':>8} {'Var':>8} {'Status'}")
print("  " + "─" * 40)
for month, actual, target in zip(months, actuals, targets):
    variance = actual - target
    status   = "▲" if variance >= 0 else "▼"
    print(f"  {month:<6} {actual:>8,} {target:>8,} {variance:>+8,} {status}")

# ----------------------------------------------------------
# B4 — Looping over dictionaries
# ----------------------------------------------------------
print("\n[ B4 ] Looping Over Dictionaries\n")

region_sales = {
    "North" : 450_000,
    "South" : 380_000,
    "East"  : 520_000,
    "West"  : 410_000,
}

total = sum(region_sales.values())
print(f"  {'Region':<8} {'Sales':>12} {'Share':>8}  Bar")
print("  " + "─" * 50)
for region, sales in sorted(region_sales.items(), key=lambda x: x[1], reverse=True):
    share = sales / total
    bar   = "█" * int(share * 40)
    print(f"  {region:<8} ${sales:>11,} {share:>7.1%}  {bar}")

# ----------------------------------------------------------
# B5 — break, continue, else (loop control)
# ----------------------------------------------------------
print("\n[ B5 ] break / continue / else\n")

# continue — skip rows that don't meet criteria (like SQL WHERE)
print("Scores >= 70 only:")
all_scores = [45, 72, 88, 55, 91, 63, 78, 30, 96, 68]
for score in all_scores:
    if score < 70:
        continue          # skip this iteration
    print(f"  → {score}")

# break — stop processing once a condition is met
print("\nFind first score > 85:")
for i, score in enumerate(all_scores):
    if score > 85:
        print(f"  Found {score} at index {i}")
        break

# else on a loop — runs ONLY if loop completed without break
target_value = 999
for score in all_scores:
    if score == target_value:
        print(f"\n  Found {target_value}!")
        break
else:
    print(f"\n  {target_value} not found in the list (loop completed normally)")

# ══════════════════════════════════════════════════════════
# PART C — WHILE LOOPS
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║    W H I L E   L O O P S     ║")
print("╚══════════════════════════════╝")
print("  Use when you don't know the number of iterations upfront\n")

# ----------------------------------------------------------
# C1 — Basic while loop
# ----------------------------------------------------------
print("[ C1 ] While Loop — Compound Interest\n")

principal   = 10_000
annual_rate = 0.07
target      = 20_000
year        = 0

print(f"  Initial: ${principal:,} → Target: ${target:,} at {annual_rate:.0%}/year")
print(f"  {'Year':<6} {'Balance':>12}")
print("  " + "─" * 20)

balance = principal
while balance < target:
    balance *= (1 + annual_rate)
    year    += 1
    if year <= 5 or year % 5 == 0:
        print(f"  {year:<6} ${balance:>11,.2f}")

print(f"\n  ✓ Doubled in {year} years (final: ${balance:,.2f})")

# ----------------------------------------------------------
# C2 — Retry pattern (common in API calls, file processing)
# ----------------------------------------------------------
print("\n[ C2 ] Retry Pattern\n")

import random
random.seed(42)

def mock_api_call(attempt):
    """Simulates an unreliable API — 30% chance of success."""
    return random.random() > 0.7

MAX_RETRIES = 5
attempt = 0
success = False

while attempt < MAX_RETRIES and not success:
    attempt += 1
    print(f"  Attempt {attempt}/{MAX_RETRIES}...", end=" ")
    if mock_api_call(attempt):
        success = True
        print("✓ Success!")
    else:
        print("✗ Failed, retrying…")

if not success:
    print(f"  ✗ All {MAX_RETRIES} attempts failed. Logging for manual review.")

# ══════════════════════════════════════════════════════════
# PART D — NESTED LOOPS & LOOP PATTERNS
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║   N E S T E D   L O O P S    ║")
print("╚══════════════════════════════╝\n")

# ----------------------------------------------------------
# D1 — Nested loops (building cross-tab / pivot-like output)
# ----------------------------------------------------------
print("[ D1 ] Cross-tab: Sales by Region × Quarter\n")

regions  = ["North", "South", "East", "West"]
quarters = ["Q1", "Q2", "Q3", "Q4"]

import random; random.seed(7)
sales_grid = {
    r: {q: random.randint(80, 200) * 1000 for q in quarters}
    for r in regions
}

# Print as a table
header = f"  {'Region':<8}" + "".join(f"{q:>10}" for q in quarters) + f"{'TOTAL':>10}"
print(header)
print("  " + "─" * (8 + 10 * 5))

for region in regions:
    row_total = sum(sales_grid[region].values())
    row = f"  {region:<8}"
    for q in quarters:
        row += f"${sales_grid[region][q]/1000:>8.0f}K"
    row += f"${row_total/1000:>8.0f}K"
    print(row)

# Column totals
print("  " + "─" * (8 + 10 * 5))
total_row = f"  {'TOTAL':<8}"
grand_total = 0
for q in quarters:
    q_total = sum(sales_grid[r][q] for r in regions)
    total_row  += f"${q_total/1000:>8.0f}K"
    grand_total += q_total
total_row += f"${grand_total/1000:>8.0f}K"
print(total_row)

# ----------------------------------------------------------
# D2 — Common loop patterns in data work
# ----------------------------------------------------------
print("\n[ D2 ] Common Data Processing Patterns\n")

# Pattern 1: Accumulator — running total
transactions = [120, -30, 200, -50, 80, -15, 340]
running_balance = 0
print("Running balance:")
for t in transactions:
    running_balance += t
    direction = "+" if t >= 0 else ""
    print(f"  {direction}{t:>5} → balance: {running_balance:>6}")

# Pattern 2: Grouping — aggregate by key (manual groupby)
print("\nManual GroupBy:")
orders = [
    ("Alice", 120), ("Bob", 80), ("Alice", 250),
    ("Carol", 90),  ("Bob", 170), ("Alice", 60),
    ("Carol", 310),
]
totals = {}
for name, amount in orders:
    totals[name] = totals.get(name, 0) + amount

for name, total in sorted(totals.items(), key=lambda x: x[1], reverse=True):
    print(f"  {name:<8}: ${total:>5,}")

# Pattern 3: Flatten / extract from nested structure
print("\nExtract from nested data:")
api_response = [
    {"id": 1, "name": "Alice",  "orders": [{"sku": "A1", "qty": 2}, {"sku": "B3", "qty": 1}]},
    {"id": 2, "name": "Bob",    "orders": [{"sku": "C2", "qty": 5}]},
    {"id": 3, "name": "Carol",  "orders": []},
]

for customer in api_response:
    if not customer["orders"]:
        print(f"  {customer['name']}: no orders")
    else:
        for order in customer["orders"]:
            print(f"  {customer['name']:8}: SKU={order['sku']}  qty={order['qty']}")

# ══════════════════════════════════════════════════════════
# PART E — COMPREHENSIONS DEEP DIVE
# ══════════════════════════════════════════════════════════
print("\n╔══════════════════════════════╗")
print("║  COMPREHENSIONS DEEP DIVE    ║")
print("╚══════════════════════════════╝\n")

print("[ E1 ] Dict & Set Comprehensions\n")

# Dict comprehension — build a lookup table
skus      = ["SKU001","SKU002","SKU003","SKU004","SKU005"]
unit_costs= [12.50, 8.00, 45.00, 3.75, 22.00]

cost_lookup = {sku: cost for sku, cost in zip(skus, unit_costs)}
print("Cost lookup:", cost_lookup)
print(f"SKU003 cost: ${cost_lookup['SKU003']:.2f}")

# Set comprehension — extract unique categories
product_list = [
    {"name":"Laptop","cat":"Electronics"},
    {"name":"Desk","cat":"Furniture"},
    {"name":"Phone","cat":"Electronics"},
    {"name":"Chair","cat":"Furniture"},
    {"name":"Tablet","cat":"Electronics"},
    {"name":"Lamp","cat":"Furniture"},
]
unique_cats = {p["cat"] for p in product_list}
print(f"\nUnique categories: {sorted(unique_cats)}")

# Generator expression — memory-efficient (doesn't build full list)
print("\n[ E2 ] Generator Expressions (memory-efficient)\n")

large_data = range(1, 1_000_001)

# Generator — calculates on the fly, uses very little memory
total_even = sum(x for x in large_data if x % 2 == 0)
print(f"Sum of even numbers 1–1M: {total_even:,}")

# Any / All with generators
scores_list = [88, 92, 79, 85, 95, 78]
print(f"All passing (>=60)  : {all(s >= 60 for s in scores_list)}")
print(f"Any perfect (100)   : {any(s == 100 for s in scores_list)}")
print(f"Any failing (<60)   : {any(s < 60 for s in scores_list)}")

print("\n" + "=" * 60)
print("  Control Flow, Loops & Comprehensions — COMPLETE")
print("=" * 60)
