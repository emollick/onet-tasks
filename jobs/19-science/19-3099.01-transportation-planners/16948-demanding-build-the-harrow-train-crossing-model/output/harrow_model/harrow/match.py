"""How well the model matches what was measured in Harrow."""
import numpy as np

from . import trains


def _clip(d, u, spans):
    """Keep only the parts of the periods inside the spans the monitor was working."""
    a, b = [], []
    for s0, s1 in spans:
        k = (u > s0) & (d < s1)
        a.append(np.maximum(d[k], s0))
        b.append(np.minimum(u[k], s1))
    return np.concatenate(a), np.concatenate(b)


def match(today, data, cfg, gate_log, log, calls, replay):
    """Rows of (group, what, measured, model, note)."""
    rows = []
    eb, w, rg, seen, late = replay
    rows.append(("Trains", "Westbounds in the log", len(seen), len(w["held"]), ""))
    rows.append(("Trains", "Westbounds that had to wait at CP Harrow", int(seen.sum()), int(w["held"].sum()),
                 "model is given train times only and works out the waits itself"))
    rows.append(("Trains", "Westbounds called right (wait or no wait), %", 100.0, 100 * (seen == w["held"]).mean(), ""))
    usual = np.abs(late) < 60
    rows.append(("Trains", "Westbounds timed within a minute at detector 432.378, %", 100.0, 100 * usual.mean(),
                 "the rest sat longer for reasons the log does not give"))

    day = 86400.0
    off = (12 * day + 13 * 3600 + 4 * 60, 14 * day + 9 * 3600 + 11 * 60)
    spans = {"Main St": [(0, 28 * day)], "Laramie Ave": [(0, off[0]), (off[1], 28 * day)]}
    both = spans["Laramie Ave"]
    meas, modl = {}, {}
    for c, sp in spans.items():
        g = gate_log[gate_log.crossing == c]
        nd = sum(b - a for a, b in sp) / day
        md = _clip(g.down.to_numpy(), g.up.to_numpy(), sp)
        rd = _clip(rg[c]["down"], rg[c]["up"], sp)
        meas[c], modl[c] = (g.down.to_numpy(), g.up.to_numpy()), (rg[c]["down"], rg[c]["up"])
        for nm, f in (("closures per day", lambda x: len(x[0]) / nd),
                      ("gates down, minutes per day", lambda x: (x[1] - x[0]).sum() / 60 / nd),
                      ("typical (median) closure, minutes", lambda x: np.median(x[1] - x[0]) / 60),
                      ("closures over 10 minutes, per day", lambda x: ((x[1] - x[0]) > 600).sum() / nd)):
            rows.append(("Gates, same four weeks of trains", f"{c}: {nm}", f(md), f(rd),
                         "monitor days only" if c == "Laramie Ave" else ""))
        rows.append(("Gates, long-run model", f"{c}: gates down, minutes per day",
                     (md[1] - md[0]).sum() / 60 / nd, today[f"gates {c}"], "random trains, not the log"))
    nd = sum(b - a for a, b in both) / day
    x = trains.overlap_all([meas["Main St"], meas["Laramie Ave"]])
    y = trains.overlap_all([modl["Main St"], modl["Laramie Ave"]])
    rows.append(("Gates, same four weeks of trains", "Main and Laramie shut together, minutes per day",
                 sum((b - a).sum() for a, b in [_clip(*x, both)]) / 60 / nd,
                 sum((b - a).sum() for a, b in [_clip(*y, both)]) / 60 / nd, "monitor days only"))

    cnt = data.trips["counts"].sum(0)
    for c, v in zip(data.trips["count_names"], cnt):
        rows.append(("Traffic", f"{c}: vehicles per weekday", v, today[f"vehicles {c}"], ""))
    rows.append(("Traffic", "All five crossings", cnt.sum(), today["trips"], "trip table is 1.4% above the counts"))
    own = today["_own"]
    obs = data.trips["plates"] / data.trips["plates"].sum(1, keepdims=True)
    idx = [own["names"].index(c) for c in data.trips["count_names"]]
    mod = (own["trips"][:, :, None] * own["p"]).sum(0)[:, idx]
    mod = mod / mod.sum(1, keepdims=True)
    for i, z in enumerate(data.trips["south_zones"]):
        for k, c in enumerate(data.trips["count_names"]):
            rows.append(("Plate survey, % of zone", f"{z} by {c}", 100 * obs[i, k], 100 * mod[i, k], ""))

    d = data.calls
    g = cfg["ambulance"]["response_goal_min"]
    R, B = d.response / 60, d.back.dropna() / 60
    n = "model was fitted to north-side calls only"
    for nm, a, b in (("Dispatch to scene: share in 8 minutes, %", 100 * (R <= g).mean(), 100 * today["scene share"]),
                     ("Dispatch to scene: median, minutes", R.median(), today["scene median"]),
                     ("Dispatch to scene: 90th percentile, minutes", R.quantile(.9), today["scene p90"]),
                     ("Scene to ER: median, minutes", B.median(), today["ER median"]),
                     ("Scene to ER: 90th percentile, minutes", B.quantile(.9), today["ER p90"])):
        rows.append(("Ambulance, south side, priority 1 and 2", nm, a, b, n))
    return rows
