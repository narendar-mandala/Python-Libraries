#!/bin/bash
# ============================================================
#  push_to_github.sh — One-time setup & push to GitHub
# ============================================================
#  Author : Narendar Mandala
#  Usage  : bash push_to_github.sh
#  Run this from inside the Python-Libraries/ folder
# ============================================================

set -e   # exit on any error

REPO_NAME="Python-Libraries"
GITHUB_USER="narendar-mandala"
REMOTE_URL="https://github.com/${GITHUB_USER}/${REPO_NAME}.git"

echo ""
echo "============================================="
echo "  GitHub Push Script — ${REPO_NAME}"
echo "============================================="
echo ""

# Step 1: Initialise git
echo "[1/6] Initialising git repository…"
git init
git branch -M main

# Step 2: Configure identity (update if needed)
echo "[2/6] Configuring git identity…"
git config user.name  "Narendar Mandala"
git config user.email "your-email@example.com"   # ← replace with your email

# Step 3: Create .gitignore
echo "[3/6] Creating .gitignore…"
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.pyc
*.pyo
*.pyd
.Python
*.egg-info/
dist/
build/
*.egg

# Virtual environments
venv/
env/
.env/
.venv/

# Jupyter
.ipynb_checkpoints/
*.ipynb~

# OS
.DS_Store
Thumbs.db
*.swp

# IDE
.vscode/
.idea/
*.sublime-project

# Outputs (optional — comment out to include charts in the repo)
# outputs/*.png
# outputs/*.html
EOF

# Step 4: Stage all files
echo "[4/6] Staging all files…"
git add .

# Step 5: Initial commit
echo "[5/6] Creating initial commit…"
git commit -m "🚀 Initial commit — Python Data Science Libraries Tutorial

Complete learning path covering NumPy, Pandas, datetime,
Matplotlib, Seaborn, Plotly, Cufflinks with a full ML capstone.

Scripts:
- 01_numpy_fundamentals.py
- 02_pandas_data_wrangling.py
- 03_datetime_timeseries.py
- 04_matplotlib_visualization.py
- 05_seaborn_statistical_viz.py
- 06_plotly_interactive.py
- 07_cufflinks_pandas_plots.py
- 08_capstone_pipeline.py (Customer Churn ML pipeline)

Author: Narendar Mandala"

# Step 6: Add remote and push
echo "[6/6] Pushing to GitHub…"
echo ""
echo "  Remote: ${REMOTE_URL}"
echo ""
git remote add origin "${REMOTE_URL}"
git push -u origin main

echo ""
echo "============================================="
echo "  ✅  Repository pushed successfully!"
echo "  👉  https://github.com/${GITHUB_USER}/${REPO_NAME}"
echo "============================================="
