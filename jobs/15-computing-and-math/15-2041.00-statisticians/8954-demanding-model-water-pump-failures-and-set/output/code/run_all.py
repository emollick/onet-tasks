"""Runs the five steps in order. REBUILT 12/12/2026: the original run_all.py was overwritten by mistake."""
import subprocess, sys
from pathlib import Path
for s in ("01_build_modeling_file", "02_fit_model", "03_policy_and_forecast", "04_charts", "05_workbook"):
    subprocess.run([sys.executable, f"{s}.py"], cwd=Path(__file__).parent, check=True)
