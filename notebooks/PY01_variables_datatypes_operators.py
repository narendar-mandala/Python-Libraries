# ============================================================
#  PY-01 — Python Fundamentals: Variables, Data Types & Operators
# ============================================================
# Author  : Narendar Mandala
# Purpose : Core Python building blocks every data analyst
#           needs before moving into Pandas and ML workflows.
#           Think of these as the "Excel formulas" of Python.
# Run     : python PY01_variables_datatypes_operators.py
# ============================================================

print("=" * 60)
print("  Python Fundamentals — Variables, Types & Operators")
print("=" * 60)

# ----------------------------------------------------------
# SECTION 1 — Variables & Assignment
# ----------------------------------------------------------
# In Python, variables need no declaration. Just assign.
# Convention: use snake_case for variable names.

print("\n[ SECTION 1 ] Variables & Assignment\n")

# Scalars
customer_name  = "Narendar"          # str
customer_age   = 34                  # int
account_balance= 12_750.50           # float (underscores for readability)
is_premium     = True                # bool
missing_value  = None                # NoneType (like NULL in SQL)

print(f"Name    : {customer_name}  (type: {type(customer_name).__name__})")
print(f"Age     : {customer_age}   (type: {type(customer_age).__name__})")
print(f"Balance : {account_balance} (type: {type(account_balance).__name__})")
print(f"Premium : {is_premium}    (type: {type(is_premium).__name__})")
print(f"Missing : {missing_value}     (type: {type(missing_value).__name__})")

# Multiple assignment — very Pythonic
x, y, z = 10, 20, 30
print(f"\nMultiple assignment: x={x}, y={y}, z={z}")

# Swap without a temp variable (impossible in most other languages!)
x, y = y, x
print(f"After swap         : x={x}, y={y}")

# Augmented assignment
score = 100
score += 25   # same as: score = score + 25
score -= 10
score *= 2
print(f"\nScore after +=25, -=10, *=2 : {score}")

# ----------------------------------------------------------
# SECTION 2 — Strings (the most common data type in analytics)
# ----------------------------------------------------------
print("\n[ SECTION 2 ] Strings\n")

first = "Narendar"
last  = "Mandala"

# Concatenation (don't use + in loops — use join)
full_name = first + " " + last
print("Concatenation  :", full_name)

# f-strings (Python 3.6+ — use these everywhere)
greeting = f"Hello, {first}! You have {account_balance:,.2f} in your account."
print("f-string       :", greeting)

# Useful string methods (think Excel's TRIM, UPPER, SUBSTITUTE)
raw = "  Data Analyst  "
print("strip()        :", raw.strip())
print("upper()        :", raw.strip().upper())
print("lower()        :", raw.strip().lower())
print("replace()      :", raw.strip().replace("Analyst", "Scientist"))
print("split()        :", raw.strip().split(" "))
print("startswith()   :", raw.strip().startswith("Data"))
print("contains 'An'  :", "An" in raw)

# Slicing strings — like Excel MID/LEFT/RIGHT
text = "TRANSACTION_2024_Q3"
print(f"\nText           : {text}")
print(f"First 11 chars : {text[:11]}")
print(f"Last 2 chars   : {text[-2:]}")
print(f"Years portion  : {text[12:16]}")
print(f"Every 2nd char : {text[::2]}")
print(f"Reversed       : {text[::-1]}")

# Multi-line strings (great for SQL queries in Python!)
sql_query = """
    SELECT customer_id, SUM(amount) AS total_spend
    FROM transactions
    WHERE YEAR(transaction_date) = 2024
    GROUP BY customer_id
    HAVING total_spend > 1000
    ORDER BY total_spend DESC;
"""
print("\nMulti-line SQL string stored in a Python variable:")
print(sql_query)

# String formatting for reports
metrics = {"revenue": 1_234_567.89, "customers": 45_231, "churn_rate": 0.0342}
print("─" * 40)
for key, val in metrics.items():
    if isinstance(val, float) and val < 1:
        print(f"  {key:<15} : {val:.2%}")
    elif isinstance(val, float):
        print(f"  {key:<15} : ${val:>12,.2f}")
    else:
        print(f"  {key:<15} : {val:>12,}")
print("─" * 40)

# ----------------------------------------------------------
# SECTION 3 — Numbers & Maths
# ----------------------------------------------------------
print("\n[ SECTION 3 ] Numbers & Maths\n")

a, b = 17, 5

print(f"a={a}, b={b}")
print(f"  a + b   = {a + b}")
print(f"  a - b   = {a - b}")
print(f"  a * b   = {a * b}")
print(f"  a / b   = {a / b:.4f}    (true division → always float)")
print(f"  a // b  = {a // b}      (floor/integer division)")
print(f"  a % b   = {a % b}       (modulo — remainder)")
print(f"  a ** b  = {a ** b}   (exponent: 17⁵)")

# Useful built-in number functions
nums = [3, 1, 4, 1, 5, 9, 2, 6, 5, 3]
print(f"\nnums     = {nums}")
print(f"sum()    = {sum(nums)}")
print(f"min()    = {min(nums)}")
print(f"max()    = {max(nums)}")
print(f"abs(-7)  = {abs(-7)}")
print(f"round()  = {round(3.14159, 3)}")

# Integer vs float type conversion
user_input = "42"                       # comes in as a string from user input
as_int     = int(user_input)
as_float   = float(user_input)
print(f"\nConversions: '{user_input}' → int={as_int}, float={as_float}")

# Checking if a number is even/odd (useful in batch processing)
for n in range(1, 8):
    label = "even" if n % 2 == 0 else "odd"
    print(f"  {n} is {label}")

# ----------------------------------------------------------
# SECTION 4 — Booleans & Comparison Operators
# ----------------------------------------------------------
print("\n[ SECTION 4 ] Booleans & Comparisons\n")

salary      = 95000
experience  = 8
department  = "Engineering"

# Comparison operators (return True/False — like Excel IF conditions)
print(f"salary > 80000         : {salary > 80000}")
print(f"salary == 95000        : {salary == 95000}")
print(f"salary != 100000       : {salary != 100000}")
print(f"experience >= 5        : {experience >= 5}")
print(f"department == 'HR'     : {department == 'HR'}")

# Logical operators (and / or / not)
is_senior    = salary > 80000 and experience >= 5
is_junior_hr = department == "HR" and experience < 3
qualifies    = salary > 100000 or experience > 10

print(f"\nSenior employee (salary>80k AND exp>=5) : {is_senior}")
print(f"Junior HR (dept=HR AND exp<3)            : {is_junior_hr}")
print(f"Qualifies (salary>100k OR exp>10)        : {qualifies}")

# Identity and membership
my_list = [1, 2, 3, 4, 5]
print(f"\n3 in my_list           : {3 in my_list}")
print(f"10 in my_list          : {10 in my_list}")
print(f"10 not in my_list      : {10 not in my_list}")
print(f"None is None           : {None is None}")
print(f"'' is falsy            : {not ''}")
print(f"0 is falsy             : {not 0}")
print(f"[] is falsy            : {not []}")

# Truthy/Falsy — important to understand
falsy_values = [0, 0.0, "", [], {}, None, False]
truthy_values = [1, -1, "hello", [0], {"a":1}, True]
print(f"\nFalsy values  : {falsy_values}")
print(f"Truthy values : {truthy_values}")

# ----------------------------------------------------------
# SECTION 5 — Type Conversion (Casting)
# ----------------------------------------------------------
print("\n[ SECTION 5 ] Type Conversion\n")

examples = [
    ("int('42')",        int("42")),
    ("float('3.14')",    float("3.14")),
    ("str(100)",         str(100)),
    ("bool(0)",          bool(0)),
    ("bool(1)",          bool(1)),
    ("bool('')",         bool("")),
    ("bool('hello')",    bool("hello")),
    ("int(True)",        int(True)),
    ("int(False)",       int(False)),
    ("int(3.9)",         int(3.9)),    # truncates, does NOT round
    ("round(3.9)",       round(3.9)),  # rounds to nearest int
]
for expr, result in examples:
    print(f"  {expr:<22} → {result}  ({type(result).__name__})")

# ----------------------------------------------------------
# SECTION 6 — Input / Output & Print Formatting
# ----------------------------------------------------------
print("\n[ SECTION 6 ] Output Formatting\n")

# Various print formats useful in data reporting
pi = 3.141592653589793

print(f"  Default           : {pi}")
print(f"  2 decimal places  : {pi:.2f}")
print(f"  Scientific        : {pi:.3e}")
print(f"  As percentage     : {0.8765:.1%}")
print(f"  With commas       : {1_234_567:,}")
print(f"  Zero-padded       : {7:05d}")
print(f"  Left-aligned      : |{'left':<12}|")
print(f"  Right-aligned     : |{'right':>12}|")
print(f"  Centre-aligned    : |{'center':^12}|")

# Print separator trick for cleaner output
print("\n" + "─" * 40)
headers = ["Name", "Dept", "Salary"]
row     = ["Alice", "Engineering", 95000]
print(f"  {headers[0]:<12} {headers[1]:<15} {headers[2]:>10}")
print("─" * 40)
print(f"  {row[0]:<12} {row[1]:<15} ${row[2]:>9,}")

# ----------------------------------------------------------
print("\n" + "=" * 60)
print("  Variables, Data Types & Operators — COMPLETE")
print("=" * 60)
