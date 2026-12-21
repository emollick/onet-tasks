"""Step 1. Build the modeling file (one row per pump per duty period) from the pulls."""
import pandas as pd, config as C, pickle, os
from common import *

def run(inp, out, work):
    D = load(inp); odo = Odo(D); ev = pump_events(D, odo)
    cut = D["asof"] - pd.Timedelta(days=C.MAX_LAG)
    lag = (ev[ev.shop == "VEND"].posted - ev[ev.shop == "VEND"].opened).dt.days
    assert lag.max() <= C.MAX_LAG, "vendor lag is longer than MAX_LAG; raise it"
    S = build_segments(D, odo, ev, cut)
    assert S.failed.sum() == ev.fail.sum()
    X = S.copy()
    for c in ["install_tractor_mi", "tractor_mi_start", "tractor_mi_end", "pump_mi_start", "pump_mi_end"]: X[c] = X[c].round(0).astype(int)
    unk = X.history == "UNKNOWN"
    X["pump_mi_start"] = X.pump_mi_start.astype("Int64").mask(unk); X["pump_mi_end"] = X.pump_mi_end.astype("Int64").mask(unk)
    X["install_tractor_mi"] = X.install_tractor_mi.astype("Int64").mask(unk); X["install_date"] = X.install_date.mask(unk)
    X.to_csv(os.path.join(out, "pump_modeling_file.csv"), index=False, date_format="%Y-%m-%d")
    with open(os.path.join(work, "s1.pkl"), "wb") as f: pickle.dump((D, odo, ev, S, cut), f)
    u = S[S.use_in_fit == 1]
    print(f"step 1: {len(ev)} pumps changed; {len(S)} rows, {S.pump_id.nunique()} pumps; fit rows {len(u)}, pumps {u.pump_id.nunique()}, failures {u.failed.sum()}; "
          f"tow orders matched {D['tow_total']-D['tow_unmatched']}/{D['tow_total']}; odometers repaired {len(odo.resets)}; cut-off {cut.date()}")
