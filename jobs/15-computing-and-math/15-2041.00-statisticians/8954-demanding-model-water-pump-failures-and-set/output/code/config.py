"""Settings. REBUILT 12/12/2026: the original config.py in this folder was overwritten by mistake and could not be recovered.
Values were inferred from the scripts, the README and the saved intermediate files. They reproduce the saved pump histories and fitted
model exactly. SEED is a guess, so simulated forecasts differ from the saved ones by less than one breakdown."""
from pathlib import Path
import pandas as pd
ROOT = Path(__file__).resolve().parents[2]
IN, OUT, WORK = ROOT / "inputs", ROOT / "output", ROOT / "build"
WORK.mkdir(exist_ok=True)
WO_FILE = IN / "wo_lines_20200701_20260306.csv.gz"
ODO_FILE = IN / "telematics_odometer_monthly.csv.gz"
DUTY_FILE = IN / "duty_assignments.csv"
UNIT_FILE = IN / "unit_master_20260306.xlsx"
COST_FILE = IN / "pump_event_cost_FY27.xlsx"
SYSTEM_START = pd.Timestamp("2020-07-01")
EXTRACT = pd.Timestamp("2026-03-06")
PROGRAM_START = pd.Timestamp("2026-04-01")
PROGRAM_END = pd.Timestamp("2027-03-31")
TRADE_MI, OLD_TRADE_MI, C_INTERVAL = 600_000, 500_000, 50_000
RULE_MI, LATE_RULE_MI, LAST_SWAP_ODO = 200_000, 300_000, 500_000
SLOTS_PER_MONTH, TOW_LINK_DAYS = 25, 7
NEW_PARTS = {"421310-WP", "421310-WPA", "421510-WP", "V-WTRPMP13", "V-WTRPMP15"}
REMAN_PARTS = {"RX-42131", "RX-42151"}
ECM_PARTS = {"045ECM-13", "045ECM-15"}
SEED = 20260309
N_SIM = 3000
