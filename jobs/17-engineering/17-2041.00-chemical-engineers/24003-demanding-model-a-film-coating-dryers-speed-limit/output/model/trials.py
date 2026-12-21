"""
Reduces the March trial record (TR-26-07 and the historian export) to one steady
operating point per run, and holds the sorption results of RDM-26-011 Table 2.
"""
import os
import numpy as np
import pandas as pd
from dryer_model import Case

HERE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(HERE, "data", "TR-26-07_Line4_drying_trials.xlsx")
HIST = os.path.join(HERE, "data", "L4_historian_2026-03-17_18.csv")

AVG_MIN = 10          # historian average: the 10 min up to the sample
BLISTERED = ("T09", "T12")
BASE_UM_TRIALS = 127.0

# T, C | w1 | D measured, cm2/s    (RDM-26-011 Table 2)
SORPTION = np.array([
    [40, .010, 3.70e-9], [40, .025, 6.52e-9], [40, .050, 1.48e-8], [40, .090, 4.08e-8],
    [40, .140, 8.28e-8], [50, .010, 1.03e-8], [50, .025, 1.49e-8], [50, .050, 3.02e-8],
    [50, .090, 7.11e-8], [50, .140, 1.36e-7], [60, .010, 2.31e-8], [60, .025, 3.13e-8],
    [60, .050, 5.71e-8], [60, .090, 9.66e-8], [60, .140, 1.96e-7]])


def load():
    runs = pd.read_excel(LOG, sheet_name="Runs", header=3, nrows=12)
    gc = pd.read_excel(LOG, sheet_name="Residual MEK", header=2, nrows=12).set_index("Run")
    h = pd.read_csv(HIST, na_values=["Bad"])
    h["t"] = pd.to_datetime(h["Timestamp"], format="%m/%d/%Y %H:%M")
    out = []
    for _, r in runs.iterrows():
        t1 = pd.Timestamp.combine(r["Date"].date(), r["Sample pulled"])
        w = h[(h.t > t1 - pd.Timedelta(minutes=AVG_MIN)) & (h.t <= t1)].mean(numeric_only=True)
        w2 = h[(h.t > t1 - pd.Timedelta(minutes=2)) & (h.t <= t1)].mean(numeric_only=True)
        get = lambda pat, ww=w, zs=range(1, 6): [float(ww[f"L4_Z{z}_{pat}"]) for z in zs]
        air, irA, irB = get("SUP_TT_PV"), get("IR_A"), get("IR_B")
        if r["Run"] == "T06":      # Zone 5 was still heating when the sample was cut
            air[4], irA[4], irB[4] = w2.L4_Z5_SUP_TT_PV, w2.L4_Z5_IR_A, w2.L4_Z5_IR_B
        g = gc.loc[r["Run"]]
        lanes = np.array([g["Drive side"], g["Centre"], g["Operator side"]], float)
        x = float(r["Batch solids, wt frac"])
        case = Case(dry_gsm=float(w.L4_COAT_WET) * x, solids=x,
                    speed=float(w.L4_LINE_SPD), air_C=air, exh_acfm=get("EXH_FLOW"),
                    fan_pct=get("SUP_FAN_PCT"), base_um=BASE_UM_TRIALS, name=r["Run"])
        out.append(dict(run=r["Run"], case=case, irA=np.array(irA), irB=np.array(irB),
                        lfl=np.array(get("LFL", zs=(1, 2, 3))), res=lanes.mean(),
                        res_max=lanes.max(), punch=float(g["Dry coat by punch, g/m2"]),
                        blister=r["Run"] in BLISTERED))
    return out
