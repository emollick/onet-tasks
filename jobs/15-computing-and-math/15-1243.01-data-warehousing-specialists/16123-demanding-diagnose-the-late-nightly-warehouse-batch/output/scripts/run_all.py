"""python run_all.py <folder with the 12 input files> <folder for results>"""
import subprocess
import sys
from pathlib import Path

here = Path(__file__).resolve().parent
inp, out = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
out.mkdir(parents=True, exist_ok=True)
for s, extra in (("01_validate.py", []), ("02_causes.py", []), ("03_forecast.py", []), ("04_workbook.py", [out / "buydesk_figures.xlsx"]), ("05_chart.py", [])):
    print(f"\n===== {s}", flush=True)
    subprocess.run([sys.executable, here / s, inp, out, *extra], check=True)
