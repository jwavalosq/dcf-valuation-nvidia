"""Rebuild the Nvidia DCF project from the processed data.

Runs, in order:
1. scripts/build_data.py       rebuilds data/processed/*.csv
2. scripts/make_charts.py      rebuilds charts/ and docs/charts/
3. scripts/build_excel.py      rebuilds model/nvidia_dcf.xlsx
4. scripts/build_notebooks.py  regenerates notebooks/ (unexecuted)

To re-execute the notebooks after this, run: bash scripts/run_notebooks.sh

Usage: python3 scripts/rebuild_all.py
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

STEPS = [
    ["python3", "scripts/build_data.py"],
    ["python3", "scripts/make_charts.py"],
    ["python3", "scripts/build_excel.py"],
    ["python3", "scripts/build_notebooks.py"],
]

for cmd in STEPS:
    print("Running:", " ".join(cmd))
    result = subprocess.run(cmd, cwd=ROOT)
    if result.returncode != 0:
        print("FAILED:", " ".join(cmd))
        sys.exit(result.returncode)

print("Rebuild complete. Run bash scripts/run_notebooks.sh to execute the notebooks.")
