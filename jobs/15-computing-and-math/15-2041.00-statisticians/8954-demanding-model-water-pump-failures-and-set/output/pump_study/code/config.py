"""Settings for the coolant pump study. Change these, then run run_all.py."""

# ---- input file names (inside the --inputs folder) ----
F_WO     = "wo_lines_20200701_20260306.csv.gz"
F_TEL    = "telematics_odometer_monthly.csv.gz"
F_DUTY   = "duty_assignments.csv"
F_MASTER = "unit_master_20260306.xlsx"
F_COST   = "pump_event_cost_FY27.xlsx"

# ---- dates ----
EXTRACT   = "2026-03-06"   # last posting date in the work order pull
SYSTEM_GO = "2020-07-01"   # first day of the current maintenance system
FY_START  = "2026-04-01"   # budget year being forecast (12 months)
MAX_LAG   = 121            # longest open-to-post time seen on a vendor pump work order, days.
                           # Anything opened later than EXTRACT - MAX_LAG is not used to fit.

# ---- fleet rules ----
TRADE_MI   = 600_000       # FIN-2025-41
TRADE_SD   = 12_000        # spread of actual trades around the trade point
C_INTERVAL = 50_000        # C service interval, odometer miles
SLOTS_PER_MONTH = 25       # extra pump jobs the three shops can take together

# ---- the recommended rule (pump miles at a C service), new pumps ----
RULE = {"OTR": 300_000, "REG": 200_000, "LOC": 200_000}
LATE_MIN = {100_000: 250_000, 50_000: 300_000}   # {miles left to trade: least pump miles}. With 100,000 or fewer miles to go
                                                # change only pumps at 250,000+; with 50,000 or fewer, only 300,000+
C_TOL = 5_000              # C services land a little early or late; treat a pump this close as due

# ---- pump part numbers ----
NEW_OEM = ["421310-WP", "421310-WPA", "421510-WP", "V-WTRPMP13", "V-WTRPMP15"]
REMAN   = ["RX-42131", "RX-42151"]

# ---- campaign 23-118 population ----
CAMPAIGN = dict(engine="E13", start="2022-02-01", end="2022-08-31")

# Tractors older than the system are used only if they had this many miles or fewer on 07/01/2020
# (pump then taken as the factory original).
MAX_OPEN_MI = 50_000

N_BOOT = 400               # tractor-level bootstrap refits
N_SIM  = 4000              # fleet simulations per scenario
SEED   = 20260309
