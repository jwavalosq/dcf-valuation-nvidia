#!/bin/bash
# Execute all six notebooks in order, from the project root.
# Uses the kernel from the venv that has pandas, matplotlib, openpyxl, nbformat.
set -e
cd "$(dirname "$0")/.."
PY="${NB_PYTHON:-$HOME/workspace/.venv-nb/bin/python}"
for nb in notebooks/01_*.ipynb notebooks/02_*.ipynb notebooks/03_*.ipynb notebooks/04_*.ipynb notebooks/05_*.ipynb notebooks/06_*.ipynb; do
  echo "Executing $nb"
  "$PY" -m nbconvert --to notebook --execute --inplace --ExecutePreprocessor.kernel_name=python3 "$nb"
done
echo "All notebooks executed."
