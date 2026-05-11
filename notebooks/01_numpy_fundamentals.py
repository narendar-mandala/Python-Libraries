# ============================================================
#  01 - NumPy Fundamentals for Data Science & AI Engineering
# ============================================================
# Author  : Narendar Mandala
# Purpose : Demonstrate core NumPy operations used in
#           data science, ML preprocessing, and AI workflows.
# Dataset : Synthetically generated arrays (no external file needed)
# Run     : python 01_numpy_fundamentals.py
# ============================================================

import numpy as np

print("=" * 60)
print("  NumPy Version:", np.__version__)
print("=" * 60)

# ----------------------------------------------------------
# SECTION 1 — Array Creation Basics
# ----------------------------------------------------------
print("\n[ SECTION 1 ] Array Creation\n")

# 1D array from a Python list
scores = np.array([88, 92, 79, 95, 85, 70, 99])
print("1D Array (exam scores):", scores)
print("  dtype :", scores.dtype)
print("  shape :", scores.shape)

# 2D array — think of it as a matrix / table
matrix = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])
print("\n2D Array (3×3 matrix):\n", matrix)
print("  ndim  :", matrix.ndim)
print("  shape :", matrix.shape)
print("  size  :", matrix.size)

# Special arrays used constantly in ML
zeros    = np.zeros((3, 4))          # weight initialisation
ones     = np.ones((2, 5))           # bias placeholders
identity = np.eye(4)                 # identity matrix for linear algebra
random   = np.random.rand(3, 3)      # random [0, 1) — for weight initialisation
print("\nZeros  (3×4):\n", zeros)
print("\nOnes   (2×5):\n", ones)
print("\nIdentity (4×4):\n", identity)
print("\nRandom (3×3) — uniform [0,1):\n", np.round(random, 3))

# ----------------------------------------------------------
# SECTION 2 — Array Indexing & Slicing
# ----------------------------------------------------------
print("\n[ SECTION 2 ] Indexing & Slicing\n")

data = np.arange(1, 26).reshape(5, 5)  # 5×5 matrix, values 1-25
print("5×5 data matrix:\n", data)

print("\nFirst row  :", data[0])
print("Last row   :", data[-1])
print("Column 2   :", data[:, 2])
print("Sub-matrix [1:4, 1:4]:\n", data[1:4, 1:4])

# Boolean (mask) indexing — critical in feature engineering
arr = np.array([10, 25, 3, 47, 18, 55, 6])
mask = arr > 20
print("\nArray               :", arr)
print("Mask (>20)          :", mask)
print("Filtered values     :", arr[mask])

# ----------------------------------------------------------
# SECTION 3 — Mathematical Operations (Broadcasting)
# ----------------------------------------------------------
print("\n[ SECTION 3 ] Math & Broadcasting\n")

a = np.array([1, 2, 3, 4, 5], dtype=float)
b = np.array([10, 20, 30, 40, 50], dtype=float)

print("a            :", a)
print("b            :", b)
print("a + b        :", a + b)
print("a * b        :", a * b)
print("a ** 2       :", a ** 2)
print("np.sqrt(b)   :", np.sqrt(b))
print("np.log(a+1)  :", np.round(np.log(a + 1), 4))   # log1p — common in NLP

# Broadcasting: scalar ops on entire array
print("\nNormalise a to [0,1] :", np.round((a - a.min()) / (a.max() - a.min()), 4))

# ----------------------------------------------------------
# SECTION 4 — Statistical Aggregations
# ----------------------------------------------------------
print("\n[ SECTION 4 ] Statistical Aggregations\n")

# Simulate a dataset: 200 student test scores (0-100)
np.random.seed(42)
test_scores = np.random.randint(50, 101, size=200)

print(f"Count       : {len(test_scores)}")
print(f"Mean        : {np.mean(test_scores):.2f}")
print(f"Median      : {np.median(test_scores):.2f}")
print(f"Std Dev     : {np.std(test_scores):.2f}")
print(f"Variance    : {np.var(test_scores):.2f}")
print(f"Min / Max   : {test_scores.min()} / {test_scores.max()}")
print(f"25th pct    : {np.percentile(test_scores, 25)}")
print(f"75th pct    : {np.percentile(test_scores, 75)}")
print(f"IQR         : {np.percentile(test_scores, 75) - np.percentile(test_scores, 25)}")

# Column-wise and row-wise stats on a 2D array
grid = np.random.randint(1, 10, size=(4, 5))
print("\nGrid:\n", grid)
print("Column means :", np.mean(grid, axis=0))   # axis=0 → down the rows
print("Row   sums   :", np.sum(grid, axis=1))    # axis=1 → across columns

# ----------------------------------------------------------
# SECTION 5 — Linear Algebra (ML backbone)
# ----------------------------------------------------------
print("\n[ SECTION 5 ] Linear Algebra\n")

A = np.array([[2, 1], [5, 3]])
B = np.array([[4, 7], [2, 6]])

print("Matrix A:\n", A)
print("Matrix B:\n", B)
print("A @ B (dot product):\n", A @ B)           # matrix multiplication
print("Transpose of A:\n", A.T)
print("Determinant of A  :", np.linalg.det(A))
print("Inverse of A      :\n", np.round(np.linalg.inv(A), 4))

# Eigenvalues — used in PCA (dimensionality reduction)
eigenvalues, eigenvectors = np.linalg.eig(A)
print("Eigenvalues :", np.round(eigenvalues, 4))

# Solving Ax = b — linear regression normal equation
b_vec = np.array([4, 7])
x = np.linalg.solve(A, b_vec)
print("Solution of Ax=b :", x)

# ----------------------------------------------------------
# SECTION 6 — Random Number Generation & Distributions
# ----------------------------------------------------------
print("\n[ SECTION 6 ] Random Distributions\n")

np.random.seed(0)

normal_data    = np.random.normal(loc=0, scale=1, size=1000)   # Gaussian
uniform_data   = np.random.uniform(low=0, high=10, size=1000)
binomial_data  = np.random.binomial(n=10, p=0.5, size=1000)
poisson_data   = np.random.poisson(lam=3, size=1000)

for name, arr in [("Normal", normal_data), ("Uniform", uniform_data),
                  ("Binomial", binomial_data), ("Poisson", poisson_data)]:
    print(f"{name:10s} → mean={np.mean(arr):.3f}  std={np.std(arr):.3f}")

# ----------------------------------------------------------
# SECTION 7 — Reshaping & Stacking (Data prep for ML)
# ----------------------------------------------------------
print("\n[ SECTION 7 ] Reshaping & Stacking\n")

flat = np.arange(12)
print("Flat  :", flat)
print("→ (3,4):\n",  flat.reshape(3, 4))
print("→ (2,6):\n",  flat.reshape(2, 6))
print("→ (4,3):\n",  flat.reshape(4, 3))

# Stacking — building feature matrices from separate feature arrays
feature_1 = np.array([1.2, 2.3, 3.4])
feature_2 = np.array([10, 20, 30])
feature_3 = np.array([0.5, 0.7, 0.9])

X = np.column_stack([feature_1, feature_2, feature_3])
print("\nFeature matrix X (3 samples × 3 features):\n", X)

# ----------------------------------------------------------
# SECTION 8 — Practical: Min-Max & Z-Score Normalisation
# ----------------------------------------------------------
print("\n[ SECTION 8 ] Feature Normalisation\n")

np.random.seed(7)
raw = np.random.randint(10, 500, size=(5, 3)).astype(float)
print("Raw feature matrix:\n", raw)

# Min-Max Normalisation → scales to [0, 1]
minmax = (raw - raw.min(axis=0)) / (raw.max(axis=0) - raw.min(axis=0))
print("\nMin-Max Normalised:\n", np.round(minmax, 3))

# Z-Score Standardisation → mean=0, std=1
zscore = (raw - raw.mean(axis=0)) / raw.std(axis=0)
print("\nZ-Score Standardised:\n", np.round(zscore, 3))

# ----------------------------------------------------------
# SECTION 9 — Vectorised Operations vs Python Loops
# ----------------------------------------------------------
print("\n[ SECTION 9 ] Performance: Vectorisation\n")

import time

size = 10_000_000
data_arr = np.random.rand(size)

# Python loop
start = time.time()
total_loop = sum([x ** 2 for x in data_arr])
loop_time = time.time() - start

# NumPy vectorised
start = time.time()
total_np = np.sum(data_arr ** 2)
np_time = time.time() - start

print(f"Loop    time : {loop_time:.4f}s  → result: {total_loop:.2f}")
print(f"NumPy   time : {np_time:.4f}s  → result: {total_np:.2f}")
print(f"Speedup : ~{loop_time / np_time:.0f}×  faster with NumPy!")

# ----------------------------------------------------------
print("\n" + "=" * 60)
print("  NumPy Fundamentals — COMPLETE")
print("=" * 60)
