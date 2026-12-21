"""Shows where every value marked (D) in scenarios.toml came from.

    python calibrate.py

It reads the data folder and prints the fitted value beside the one in the input file.
It changes nothing. You only need it if the data are updated.
"""
import os
import sys

import networkx as nx
import numpy as np
from scipy.optimize import minimize, minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from harrow import inputs, model, streets, traffic          # noqa: E402
from harrow.inputs import FT_PER_MILE, MPH                  # noqa: E402


def show(name, fitted, used, how=""):
    print(f"{name:42s} data {fitted:>22s}   file {str(used):>14s}   {how}")


def main():
    d = os.path.join(HERE, "data")
    cfg = inputs.load_settings(os.path.join(HERE, "scenarios.toml"))
    cfg["run"].update(days=364, repeats=1)
    cross = inputs.load_crossings(d)
    scen = inputs.resolve_scenarios(cfg, cross)
    rr, am, tr = cfg["railroad"], cfg["ambulance"], cfg["traffic"]
    log = inputs.load_train_log(d)
    cp, wd, ed = rr["cp_harrow_mp"], rr["west_detector_mp"], rr["east_detector_mp"]

    print("\nTRAINS")
    e = log[log.direction == "EB"].copy()
    e["v"] = (wd - ed) * FT_PER_MILE / (e.east - e.west)
    e["cp"] = e.west + (wd - cp) * FT_PER_MILE / e.v
    e = e.sort_values("cp")
    e["clear"] = e.cp + e.length_ft / e.v
    w = log[log.direction == "WB"].sort_values("east").copy()
    w["v"] = w.det_mp42750_mph * MPH
    w["cp"] = w.east + (cp - ed) * FT_PER_MILE / w.v
    w["held"] = (w.west - w.east) - (wd - ed) * FT_PER_MILE / w.v > 90
    show("speed_eastbound_mph", f"{(e.v / MPH).mean():.1f}, {(e.v / MPH).std():.1f}", rr["speed_eastbound_mph"])
    show("speed_westbound_mph", f"{(w.v / MPH).mean():.1f}, {(w.v / MPH).std():.1f}", rr["speed_westbound_mph"])
    run = (wd - cp) * FT_PER_MILE + 100
    acc = (w.det_mp43238_mph[w.held] * MPH) ** 2 / (2 * run)
    show("starting_acceleration_fps2", f"{acc.mean():.3f}", rr["starting_acceleration_fps2"],
         "speed at 432.378 after a standing start")
    w["start"] = np.where(w.held, w.west - 2 * run / (w.det_mp43238_mph * MPH), np.nan)
    nxt = np.array([(e.cp[e.clear > t]).iloc[0] - t if (e.clear > t).any() else np.nan for t in w.cp])
    hold, free = nxt[w.held & (nxt < 1300)], nxt[~w.held & (nxt > 0)]
    show("meet_window_min", f"{hold.max() / 60:.1f} to {free.min() / 60:.1f}", rr["meet_window_min"],
         "longest that still waited, shortest that did not")
    lag = np.array([s - e.clear[e.clear <= s].max() for s in w.start.dropna() if (e.clear <= s).any()])
    show("signal_delay_s", f"{np.median(lag):.0f}", rr["signal_delay_s"])
    show("min_gap_eastbound_min", f"{np.diff(e.cp).min() / 60:.1f}", rr["min_gap_eastbound_min"])
    show("min_gap_westbound_min", f"{np.diff(np.sort(w.cp)).min() / 60:.1f}", rr["min_gap_westbound_min"])
    late = model.replay_log(scen["today"], _D(cross), log)[4]
    k = late > 300
    show("long_wait_share", f"{k.mean():.3f}", rr["long_wait_share"], f"{k.sum()} of {len(late)} westbounds")
    print(f"{'':42s} those sat, minutes over the rule (includes slowing and starting): "
          f"{np.sort(late[k] / 60).round(0).astype(int).tolist()}")
    for ty, names in dict(coal=["COAL-L", "COAL-E"], manifest=["MANIF"], grain=["GRAIN"], intermodal=["INTMDL"]).items():
        x = log.length_ft[log.train_type.isin(names)]
        t = cfg["trains"]["2026"][ty]
        show(f"trains.2026 {ty}", f"{len(x) / 28:.1f}/day {x.quantile(.1):.0f}-{x.median():.0f}-{x.quantile(.9):.0f}",
             f"{t['per_day']} {t['low_ft']}-{t['typical_ft']}-{t['high_ft']}")

    print("\nGATES")
    g = inputs.load_gate_log(d)
    L, U = [], []
    for c in cross:
        q = g[g.crossing == c["street"]]
        for x in e.itertuples():
            a = x.cp + (cp - c["mp"]) * FT_PER_MILE / x.v - c["width"] / 2 / x.v
            b = a + (c["width"] + x.length_ft) / x.v
            m = q[(q.down > a - 60) & (q.down < a) & (q.up > b) & (q.up < b + 60)]
            if len(m) == 1:
                L.append(a - m.down.iloc[0])
                U.append(m.up.iloc[0] - b)
    show("gates_down_before_train_s", f"{np.median(L):.1f}", rr["gates_down_before_train_s"], f"{len(L)} closures with one eastbound")
    show("gates_up_after_train_s", f"{np.median(U):.1f}", rr["gates_up_after_train_s"])

    print("\nAMBULANCE (north-side calls only)")
    nodes, links = inputs.load_network(d)
    calls = inputs.load_calls(d)
    G = nx.Graph()
    for r in links.itertuples():
        G.add_edge(r.a_node, r.b_node, w=r.sec)
    far = nx.single_source_dijkstra_path_length(G, am["hospital_node"], weight="w")
    n = calls[calls.area == "TOWN-N"].copy()
    n["net"] = n.node.map(far)

    def fit(y, x):
        f = lambda p: (np.log((p[2] * p[0] * x) ** 2 + p[3] ** 2 + 1) / 2
                       + (y - p[1] - p[0] * x) ** 2 / 2 / ((p[2] * p[0] * x) ** 2 + p[3] ** 2 + 1)).sum()
        return minimize(f, [1, 40, .08, 10], method="Nelder-Mead", options=dict(maxiter=4000)).x
    for leg, col, p_l, p_3, fx in (("out", "run", "pace_out_lights", "pace_out_priority3", "arrive_scene_s"),
                                   ("back", "back", "pace_back_lights", "pace_back_priority3", "arrive_er_s")):
        q = n[n[col].notna()]
        a, b = (fit(z[col].to_numpy(), z.net.to_numpy()) for z in (q[q.priority < 3], q[q.priority == 3]))
        show(p_l, f"{a[0]:.2f}", am[p_l], f"spread {abs(a[2]):.2f}")
        show(p_3, f"{b[0]:.2f}", am[p_3])
        show(fx, f"{a[1]:.0f}", am[fx], f"spread {abs(a[3]):.0f} s")
    t = calls.turnout
    show("turnout_typical_s", f"{t.median():.0f}", am["turnout_typical_s"])
    show("turnout_spread", f"{np.log(t - am['turnout_min_s']).std():.3f}", am["turnout_spread"])

    print("\nROUTE CHOICE (plate survey)")
    data = model.Data(cross, nodes, links, inputs.load_trips(d), calls)
    r = model.run_scenario(scen["today"], data, cfg)
    st = streets.Streets(links, [], None)
    od, _ = st.od(data.trips["north_nodes"], data.trips["south_nodes"])
    wait = np.array([r[f"wait {c}"] for c in st.names])
    order = [st.names.index(c) for c in data.trips["count_names"]]

    def nll(theta, weight):
        y = (data.trips["trips"][:, :, None] * traffic.route_shares(od, weight * wait, theta)).sum(0)[:, order]
        return -(data.trips["plates"] * np.log(y / y.sum(1, keepdims=True))).sum()
    a = minimize_scalar(lambda q: nll(q, 1), bounds=(.005, .1), method="bounded")
    b = minimize(lambda v: nll(*v), [.026, 1], method="Nelder-Mead")
    z = minimize_scalar(lambda q: nll(q, 0), bounds=(.005, .1), method="bounded")
    show("route_choice_per_second", f"{a.x:.4f}", tr["route_choice_per_second"])
    show("drivers_allow_for_waits", f"{b.x[1]:.2f}", tr["drivers_allow_for_waits"],
         f"leaving waits out fits far worse (log-likelihood {z.fun - a.fun:.0f} lower)")


class _D:
    def __init__(self, crossings):
        self.crossings = crossings


if __name__ == "__main__":
    main()
