# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## harrow\_model/calibrate.py

[Open the file](output/harrow_model/calibrate.py) · Python code, 7 KB

```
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
```

## harrow\_model/data/cross\_track\_trips.xlsx

[Open the file](output/harrow_model/data/cross_track_trips.xlsx) · Excel workbook, 10 KB

**Sheet: Trips 2026**

| Cross-track vehicle trips, average weekday, Sept 2026 (both directions added together) |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Job 26-0418 Harrow Crossings. Built from the Sept 22-24 plate survey and 2024 household file. Trips that stay on one side of the tracks are not in here. |   |   |   |   |   |   |   |   |
| North zone | Centroid node | S1 Prairie View | S2 South central residential | S3 Southeast residential | S4 Elementary school | S5 Elevator / sale barn | S6 South highway external | Total |
| South centroid node → |   | 203 | 180 | 199 | 184 | 186 | 202 |   |
| N1 Northwest residential | 118 | 150 | 240 | 210 | 120 | 60 | 140 | 920 |
| N2 North Cedar | 110 | 230 | 380 | 320 | 180 | 100 | 220 | 1430 |
| N3 Downtown | 146 | 480 | 790 | 680 | 380 | 210 | 450 | 2990 |
| N4 High school | 121 | 280 | 550 | 470 | 260 | 50 | 80 | 1690 |
| N5 Hospital / clinics | 116 | 210 | 340 | 290 | 170 | 90 | 200 | 1300 |
| N6 Highway commercial | 104 | 370 | 600 | 520 | 190 | 140 | 650 | 2470 |
| N7 Northeast industrial | 117 | 110 | 200 | 230 | 80 | 170 | 110 | 900 |
| N8 West industrial / airport | 108 | 230 | 240 | 180 | 70 | 70 | 510 | 1300 |
| Total |   | 2060 | 3340 | 2900 | 1450 | 890 | 2360 | 13000 |

**Sheet: Growth to 2040**

| Growth in cross-track trips by south zone, 2026 to 2040 (2023 comp plan land use, city-adopted) |   |   |
|---|---|---|
| South zone | Factor | Basis |
| S1 Prairie View | 1.65 | Prairie View phases 2-4, 310 lots |
| S2 South central residential | 1.06 | Infill only |
| S3 Southeast residential | 1.12 | Two small plats off S 11th |
| S4 Elementary school | 1 | Enrollment flat |
| S5 Elevator / sale barn | 1.1 | New rail-side bins at the elevator |
| S6 South highway external | 1.2 | 0.0131 a year, state highway trend |
| Apply to every north zone alike. North-side growth does not add cross-track trips beyond these. |   |   |

**Sheet: Crossing counts**

| Tube counts at the five town crossings, vehicles per hour, both directions, average of Tue Sept 22 and Wed Sept 23, 2026 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Hour beginning | Airport Rd | Cedar Ave | Main St | Laramie Ave | Stockyard Rd | All five |
| 00:00 | 17 | 14 | 18 | 31 | 12 | 92 |
| 01:00 | 6 | 7 | 10 | 17 | 10 | 50 |
| 02:00 | 6 | 6 | 9 | 12 | 4 | 37 |
| 03:00 | 8 | 14 | 15 | 13 | 8 | 58 |
| 04:00 | 20 | 13 | 26 | 37 | 18 | 114 |
| 05:00 | 46 | 39 | 60 | 73 | 35 | 253 |
| 06:00 | 88 | 105 | 148 | 157 | 73 | 571 |
| 07:00 | 149 | 154 | 252 | 279 | 140 | 974 |
| 08:00 | 137 | 111 | 169 | 217 | 104 | 738 |
| 09:00 | 114 | 101 | 152 | 189 | 85 | 641 |
| 10:00 | 113 | 125 | 169 | 190 | 84 | 681 |
| 11:00 | 120 | 118 | 176 | 208 | 95 | 717 |
| 12:00 | 133 | 140 | 204 | 255 | 113 | 845 |
| 13:00 | 119 | 121 | 177 | 228 | 109 | 754 |
| 14:00 | 139 | 145 | 186 | 251 | 94 | 815 |
| 15:00 | 170 | 168 | 225 | 282 | 135 | 980 |
| 16:00 | 170 | 182 | 271 | 312 | 144 | 1079 |
| 17:00 | 186 | 171 | 296 | 325 | 150 | 1128 |
| 18:00 | 118 | 138 | 194 | 237 | 119 | 806 |
| 19:00 | 99 | 84 | 121 | 159 | 73 | 536 |
| 20:00 | 69 | 63 | 100 | 117 | 54 | 403 |
| 21:00 | 46 | 49 | 75 | 84 | 38 | 292 |
| 22:00 | 21 | 24 | 40 | 49 | 25 | 159 |
| 23:00 | 21 | 17 | 22 | 22 | 13 | 95 |
| 24-hr total | 2115 | 2109 | 3115 | 3744 | 1735 | 12818 |
| Trucks, % | 31 | 6 | 9 | 5 | 24 |   |
| Counted before beet haul started. No detours or street closures on either day. |   |   |   |   |   |   |

**Sheet: Plate survey**

| Plate survey Sept 22-24, 2026: matched cross-track trips by south zone and crossing used (both directions) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| South zone | Airport Rd | Cedar Ave | Main St | Laramie Ave | Stockyard Rd | Matched |
| S1 Prairie View | 64 | 104 | 64 | 69 | 28 | 329 |
| S2 South central residential | 42 | 144 | 257 | 105 | 37 | 585 |
| S3 Southeast residential | 11 | 28 | 124 | 271 | 52 | 486 |
| S4 Elementary school | 5 | 9 | 37 | 152 | 36 | 239 |
| S5 Elevator / sale barn | 1 | 2 | 11 | 30 | 112 | 156 |
| S6 South highway external | 249 | 60 | 52 | 24 | 24 | 409 |
| Matched sample only, about one trip in six. North end of each trip was not kept (privacy rule on the cameras). |   |   |   |   |   |   |

## harrow\_model/data/crossing\_inventory.xlsx

[Open the file](output/harrow_model/data/crossing_inventory.xlsx) · Excel workbook, 6 KB

**Sheet: Crossings**

| Public highway-rail crossings, Harrow, Nebraska and vicinity |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Platte &amp; Powder River Railway, Butte Subdivision. Field check L. Harrison 2026-09-03. Mileposts increase to the west. Use 5,280 ft per mile. |   |   |   |   |   |   |   |   |   |   |
| DOT no. | Street | Milepost | Tracks | Width along track, ft | Traffic lanes | Warning devices | Posted train speed, mph | Vehicles per weekday (2026) | Inside city limits | Remarks |
| 189 440W | Airport Rd | 431.5 | 2 | 60 | 2 | Gates, lights | 40 | 2120 | Yes | Elevator and airport trucks; south end joins the state highway |
| 189 441D | Cedar Ave | 430.98 | 2 | 60 | 2 | Gates, lights | 40 | 2110 | Yes |   |
| 189 442K | Main St | 430.66 | 2 | 60 | 2 | Gates, lights, cantilever | 40 | 3120 | Yes | Gate monitor installed Aug 2026 |
| 189 443S | Laramie Ave | 430.218 | 2 | 60 | 2 | Gates, lights | 40 | 3740 | Yes | Gate monitor installed Aug 2026 |
| 189 444Y | Stockyard Rd | 429.707 | 2 | 60 | 2 | Gates, lights | 40 | 1740 | Yes | Sale barn days are Thursdays |
| 189 447U | County Road 29 | 428.12 | 2 | 60 | 2 | Lights only | 40 | 160 | No | Only all-weather way in to 11 farmsteads and the Hudspeth feedlot |
| Other points on the line |   |   |   |   |   |   |   |   |   |   |
| Point |   | Milepost | Remarks |   |   |   |   |   |   |   |
| CP Dunlap |   | 436.82 | East end of next double track |   |   |   |   |   |   |   |
| Detector 432.38 |   | 432.378 | Wayside detector, west of town |   |   |   |   |   |   |   |
| CP Harrow |   | 431.62 | Double track ends here; single track west to CP Dunlap |   |   |   |   |   |   |   |
| Detector 427.50 |   | 427.5 | Wayside detector, east of town |   |   |   |   |   |   |   |

## harrow\_model/data/ems\_cad\_extract\_fy2026.csv

[Open the file](output/harrow_model/data/ems_cad_extract_fy2026.csv) · CSV table, 153 KB

| incident | priority | area | node | dispatched | en\_route | on\_scene | depart\_scene | at\_hospital | disposition | delay\_code |
|---|---|---|---|---|---|---|---|---|---|---|
| HC25-04117 | 2 | TOWN-S | 171 | 2025-10-01 04:44:07 | 2025-10-01 04:45:47 | 2025-10-01 04:49:43 | 2025-10-01 05:17:33 | 2025-10-01 05:21:45 | TRANSPORT |   |
| HC25-04118 | 3 | XFER | 116 | 2025-10-01 07:17:23 | 2025-10-01 07:18:17 | 2025-10-01 07:20:43 | 2025-10-01 07:36:20 | 2025-10-01 08:46:27 | TRANSPORT |   |
| HC25-04119 | 3 | TOWN-S | 191 | 2025-10-01 22:37:03 | 2025-10-01 22:38:30 | 2025-10-01 22:44:01 | 2025-10-01 23:00:50 | 2025-10-01 23:06:16 | TRANSPORT |   |
| HC25-04120 | 1 | RURAL |   | 2025-10-02 09:35:34 | 2025-10-02 09:36:38 | 2025-10-02 09:50:58 | 2025-10-02 10:17:02 | 2025-10-02 10:32:04 | TRANSPORT |   |
| HC25-04121 | 3 | XFER | 116 | 2025-10-02 11:00:54 | 2025-10-02 11:02:27 | 2025-10-02 11:03:50 | 2025-10-02 11:21:27 | 2025-10-02 12:45:32 | TRANSPORT |   |
| HC25-04122 | 2 | TOWN-S | 163 | 2025-10-02 11:21:46 | 2025-10-02 11:23:07 | 2025-10-02 11:28:37 | 2025-10-02 11:40:45 | 2025-10-02 11:46:40 | TRANSPORT |   |
| HC25-04123 | 2 | TOWN-S | 187 | 2025-10-02 11:51:21 | 2025-10-02 11:52:31 | 2025-10-02 12:01:11 | 2025-10-02 12:18:35 | 2025-10-02 12:24:23 | TRANSPORT | TRAIN |
| HC25-04124 | 1 | TOWN-S | 170 | 2025-10-02 15:31:16 | 2025-10-02 15:33:19 | 2025-10-02 15:37:24 |   |   | NO TRANSPORT |   |
| HC25-04125 | 3 | TOWN-N | 127 | 2025-10-02 22:08:54 | 2025-10-02 22:10:04 | 2025-10-02 22:13:52 | 2025-10-02 22:23:09 | 2025-10-02 22:26:46 | TRANSPORT |   |
| HC25-04126 | 2 | TOWN-S | 198 | 2025-10-03 08:36:22 | 2025-10-03 08:38:12 | 2025-10-03 08:43:19 | 2025-10-03 09:03:49 | 2025-10-03 09:09:40 | TRANSPORT |   |
| HC25-04127 | 3 | RURAL |   | 2025-10-03 14:37:13 | 2025-10-03 14:38:58 | 2025-10-03 14:50:25 | 2025-10-03 15:08:00 | 2025-10-03 15:20:01 | TRANSPORT |   |
| HC25-04128 | 1 | TOWN-N | 139 | 2025-10-03 16:36:19 | 2025-10-03 16:37:38 | 2025-10-03 16:40:00 | 2025-10-03 17:09:06 | 2025-10-03 17:11:26 | TRANSPORT |   |
| HC25-04129 | 2 | TOWN-N | 155 | 2025-10-03 22:13:41 | 2025-10-03 22:15:47 | 2025-10-03 22:18:50 | 2025-10-03 22:30:13 | 2025-10-03 22:33:25 | TRANSPORT |   |
| HC25-04130 | 2 | TOWN-S | 191 | 2025-10-04 10:00:43 | 2025-10-04 10:02:24 | 2025-10-04 10:06:07 | 2025-10-04 10:17:43 | 2025-10-04 10:21:41 | TRANSPORT |   |
| HC25-04131 | 2 | TOWN-N | 105 | 2025-10-04 10:10:49 | 2025-10-04 10:12:10 | 2025-10-04 10:14:13 | 2025-10-04 10:28:07 | 2025-10-04 10:30:00 | TRANSPORT |   |
| HC25-04132 | 3 | XFER | 116 | 2025-10-04 15:29:04 | 2025-10-04 15:30:04 | 2025-10-04 15:31:26 | 2025-10-04 15:44:21 | 2025-10-04 17:51:54 | TRANSPORT |   |
| HC25-04133 | 3 | TOWN-N | 112 | 2025-10-05 19:00:30 | 2025-10-05 19:02:18 | 2025-10-05 19:04:55 |   |   | NO TRANSPORT |   |
| HC25-04134 | 1 | TOWN-N | 152 | 2025-10-05 21:44:18 | 2025-10-05 21:45:30 | 2025-10-05 21:49:26 | 2025-10-05 22:03:58 | 2025-10-05 22:08:10 | TRANSPORT |   |
| HC25-04135 | 3 | TOWN-N | 148 | 2025-10-05 23:28:34 | 2025-10-05 23:31:00 | 2025-10-05 23:34:14 | 2025-10-05 23:54:22 | 2025-10-05 23:57:15 | TRANSPORT |   |
| HC25-04136 | 2 | RURAL |   | 2025-10-06 16:00:13 | 2025-10-06 16:02:10 | 2025-10-06 16:18:17 | 2025-10-06 16:30:34 | 2025-10-06 16:47:29 | TRANSPORT |   |
| HC25-04137 | 3 | RURAL |   | 2025-10-07 05:05:37 | 2025-10-07 05:08:59 | 2025-10-07 05:36:29 | 2025-10-07 05:50:30 | 2025-10-07 06:19:23 | TRANSPORT |   |
| HC25-04138 | 3 | TOWN-S | 192 | 2025-10-07 10:08:34 | 2025-10-07 10:09:40 | 2025-10-07 10:14:01 | 2025-10-07 10:28:33 | 2025-10-07 10:32:38 | TRANSPORT |   |
| HC25-04139 | 2 | TOWN-N | 149 | 2025-10-07 16:08:52 | 2025-10-07 16:09:50 | 2025-10-07 16:11:55 |   |   | NO TRANSPORT |   |
| HC25-04140 | 1 | TOWN-N | 120 | 2025-10-07 18:55:08 | 2025-10-07 18:56:12 |   |   |   | CANX |   |
| HC25-04141 | 2 | TOWN-S | 198 | 2025-10-07 20:27:38 | 2025-10-07 20:28:53 | 2025-10-07 20:34:13 | 2025-10-07 20:47:49 | 2025-10-07 20:52:56 | TRANSPORT |   |
| HC25-04142 | 1 | TOWN-S | 179 | 2025-10-07 22:31:13 | 2025-10-07 22:32:40 | 2025-10-07 22:38:17 | 2025-10-07 22:56:54 | 2025-10-07 23:02:20 | TRANSPORT |   |
| HC25-04143 | 1 | TOWN-S | 185 | 2025-10-08 00:59:07 | 2025-10-08 01:01:13 | 2025-10-08 01:04:23 | 2025-10-08 01:23:03 | 2025-10-08 01:26:08 | TRANSPORT |   |
| HC25-04144 | 1 | TOWN-N | 142 | 2025-10-08 07:33:40 | 2025-10-08 07:34:50 | 2025-10-08 07:36:35 | 2025-10-08 07:55:32 | 2025-10-08 07:57:17 | TRANSPORT |   |
| HC25-04145 | 2 | TOWN-N | 118 | 2025-10-08 14:59:54 | 2025-10-08 15:01:01 | 2025-10-08 15:04:01 | 2025-10-08 15:25:21 | 2025-10-08 15:28:23 | TRANSPORT |   |
| HC25-04146 | 3 | TOWN-N | 124 | 2025-10-09 12:22:20 | 2025-10-09 12:24:38 | 2025-10-09 12:25:29 | 2025-10-09 12:55:44 | 2025-10-09 12:56:41 | TRANSPORT |   |
| HC25-04147 | 3 | XFER | 116 | 2025-10-09 19:34:55 | 2025-10-09 19:36:15 | 2025-10-09 19:39:18 |   |   | NO TRANSPORT |   |
| HC25-04148 | 3 | TOWN-N | 145 | 2025-10-09 23:28:26 | 2025-10-09 23:29:34 | 2025-10-09 23:33:51 | 2025-10-09 23:53:04 | 2025-10-09 23:57:33 | TRANSPORT |   |
| HC25-04149 | 1 | TOWN-N | 131 | 2025-10-10 13:47:03 | 2025-10-10 13:48:52 |   |   |   | CANX |   |
| HC25-04150 | 3 | XFER | 116 | 2025-10-10 19:21:25 | 2025-10-10 19:23:23 | 2025-10-10 19:25:22 | 2025-10-10 19:41:03 | 2025-10-10 20:37:07 | TRANSPORT |   |
| HC25-04151 | 1 | TOWN-S | 185 | 2025-10-10 21:39:02 | 2025-10-10 21:40:41 | 2025-10-10 21:44:14 | 2025-10-10 22:04:08 | 2025-10-10 22:07:25 | TRANSPORT |   |
| HC25-04152 | 1 | TOWN-S | 178 | 2025-10-10 22:51:15 | 2025-10-10 22:53:28 | 2025-10-10 22:58:27 | 2025-10-10 23:07:52 | 2025-10-10 23:13:23 | TRANSPORT |   |
| HC25-04153 | 2 | TOWN-N | 120 | 2025-10-10 23:52:11 | 2025-10-10 23:53:57 | 2025-10-10 23:56:39 |   |   | NO TRANSPORT |   |
| HC25-04154 | 1 | TOWN-S | 175 | 2025-10-11 09:13:57 | 2025-10-11 09:15:25 | 2025-10-11 09:18:41 | 2025-10-11 09:36:30 | 2025-10-11 09:39:35 | TRANSPORT |   |
| HC25-04155 | 2 | TOWN-N | 124 | 2025-10-11 17:35:57 | 2025-10-11 17:37:38 | 2025-10-11 17:38:52 | 2025-10-11 17:54:20 | 2025-10-11 17:55:12 | TRANSPORT |   |
| HC25-04156 | 3 | RURAL |   | 2025-10-12 04:24:45 | 2025-10-12 04:26:19 | 2025-10-12 04:56:43 | 2025-10-12 05:16:58 | 2025-10-12 05:48:53 | TRANSPORT |   |
| HC25-04157 | 1 | RURAL |   | 2025-10-12 10:17:14 | 2025-10-12 10:19:16 | 2025-10-12 10:37:10 | 2025-10-12 10:48:36 | 2025-10-12 11:07:24 | TRANSPORT |   |
| HC25-04158 | 1 | TOWN-N | 118 | 2025-10-12 10:27:52 | 2025-10-12 10:29:18 | 2025-10-12 10:32:48 |   |   | NO TRANSPORT |   |
| HC25-04159 | 1 | TOWN-S | 201 | 2025-10-12 12:38:21 | 2025-10-12 12:39:54 | 2025-10-12 12:43:40 | 2025-10-12 12:56:01 | 2025-10-12 12:59:43 | TRANSPORT |   |
| HC25-04160 | 1 | TOWN-S | 176 | 2025-10-13 08:59:21 | 2025-10-13 09:00:32 | 2025-10-13 09:06:12 |   |   | NO TRANSPORT |   |
| HC25-04161 | 1 | TOWN-N | 120 | 2025-10-13 09:53:46 | 2025-10-13 09:54:55 | 2025-10-13 09:57:06 | 2025-10-13 10:12:55 | 2025-10-13 10:15:07 | TRANSPORT |   |
| HC25-04162 | 3 | TOWN-N | 102 | 2025-10-13 18:46:05 | 2025-10-13 18:47:24 | 2025-10-13 18:50:48 | 2025-10-13 18:59:58 | 2025-10-13 19:03:28 | TRANSPORT |   |
| HC25-04163 | 3 | TOWN-N | 150 | 2025-10-14 11:23:25 | 2025-10-14 11:24:37 |   |   |   | CANX |   |
| HC25-04164 | 2 | TOWN-S | 162 | 2025-10-14 11:23:59 | 2025-10-14 11:25:21 | 2025-10-14 11:29:51 | 2025-10-14 11:55:13 | 2025-10-14 12:01:32 | TRANSPORT |   |
| HC25-04165 | 3 | TOWN-N | 131 | 2025-10-14 12:11:19 | 2025-10-14 12:13:05 | 2025-10-14 12:15:27 | 2025-10-14 12:28:47 | 2025-10-14 12:31:02 | TRANSPORT |   |
| HC25-04166 | 2 | TOWN-N | 102 | 2025-10-14 17:24:31 | 2025-10-14 17:26:13 | 2025-10-14 17:29:01 | 2025-10-14 17:38:21 | 2025-10-14 17:41:16 | TRANSPORT |   |
| HC25-04167 | 3 | RURAL |   | 2025-10-14 23:25:37 | 2025-10-14 23:28:14 | 2025-10-14 23:44:02 | 2025-10-15 00:00:01 | 2025-10-15 00:16:36 | TRANSPORT |   |

… (the rest is in the original file)

## harrow\_model/data/gate\_monitor\_log.csv

[Open the file](output/harrow_model/data/gate_monitor_log.csv) · CSV table, 100 KB

| crossing | dot\_no | gates\_down | gates\_up |
|---|---|---|---|
| Main St | 189 442K | 2026-08-31 01:36:41 | 2026-08-31 01:39:31 |
| Laramie Ave | 189 443S | 2026-08-31 01:37:27 | 2026-08-31 01:40:19 |
| Main St | 189 442K | 2026-08-31 02:26:34 | 2026-08-31 02:29:31 |
| Laramie Ave | 189 443S | 2026-08-31 02:27:22 | 2026-08-31 02:30:16 |
| Laramie Ave | 189 443S | 2026-08-31 03:00:20 | 2026-08-31 03:03:12 |
| Main St | 189 442K | 2026-08-31 03:01:04 | 2026-08-31 03:03:53 |
| Laramie Ave | 189 443S | 2026-08-31 03:38:24 | 2026-08-31 03:44:15 |
| Main St | 189 442K | 2026-08-31 03:39:10 | 2026-08-31 03:45:49 |
| Laramie Ave | 189 443S | 2026-08-31 03:53:19 | 2026-08-31 03:55:55 |
| Main St | 189 442K | 2026-08-31 03:53:58 | 2026-08-31 03:56:36 |
| Laramie Ave | 189 443S | 2026-08-31 04:05:23 | 2026-08-31 04:07:56 |
| Main St | 189 442K | 2026-08-31 04:06:01 | 2026-08-31 04:08:33 |
| Main St | 189 442K | 2026-08-31 04:47:57 | 2026-08-31 04:50:41 |
| Laramie Ave | 189 443S | 2026-08-31 04:48:44 | 2026-08-31 04:51:27 |
| Main St | 189 442K | 2026-08-31 05:10:50 | 2026-08-31 05:13:27 |
| Laramie Ave | 189 443S | 2026-08-31 05:11:33 | 2026-08-31 05:14:08 |
| Laramie Ave | 189 443S | 2026-08-31 05:27:45 | 2026-08-31 05:30:32 |
| Main St | 189 442K | 2026-08-31 05:28:29 | 2026-08-31 05:31:15 |
| Laramie Ave | 189 443S | 2026-08-31 06:11:51 | 2026-08-31 06:14:43 |
| Main St | 189 442K | 2026-08-31 06:12:33 | 2026-08-31 06:15:22 |
| Laramie Ave | 189 443S | 2026-08-31 06:41:09 | 2026-08-31 06:43:51 |
| Main St | 189 442K | 2026-08-31 06:41:54 | 2026-08-31 06:44:35 |
| Laramie Ave | 189 443S | 2026-08-31 07:14:32 | 2026-08-31 07:17:16 |
| Main St | 189 442K | 2026-08-31 07:15:17 | 2026-08-31 07:18:00 |
| Laramie Ave | 189 443S | 2026-08-31 07:26:45 | 2026-08-31 07:29:17 |
| Main St | 189 442K | 2026-08-31 07:27:26 | 2026-08-31 07:29:58 |
| Laramie Ave | 189 443S | 2026-08-31 07:44:50 | 2026-08-31 07:48:12 |
| Main St | 189 442K | 2026-08-31 07:45:31 | 2026-08-31 08:00:14 |
| Laramie Ave | 189 443S | 2026-08-31 07:56:25 | 2026-08-31 07:59:26 |
| Laramie Ave | 189 443S | 2026-08-31 08:28:49 | 2026-08-31 08:31:22 |
| Main St | 189 442K | 2026-08-31 08:29:30 | 2026-08-31 08:32:04 |
| Main St | 189 442K | 2026-08-31 09:52:48 | 2026-08-31 09:55:42 |
| Laramie Ave | 189 443S | 2026-08-31 09:53:34 | 2026-08-31 09:56:26 |
| Main St | 189 442K | 2026-08-31 10:15:01 | 2026-08-31 10:18:02 |
| Laramie Ave | 189 443S | 2026-08-31 10:15:50 | 2026-08-31 10:18:50 |
| Laramie Ave | 189 443S | 2026-08-31 11:43:38 | 2026-08-31 11:46:54 |
| Main St | 189 442K | 2026-08-31 11:44:15 | 2026-08-31 11:52:06 |
| Laramie Ave | 189 443S | 2026-08-31 11:48:26 | 2026-08-31 11:51:12 |
| Main St | 189 442K | 2026-08-31 12:08:03 | 2026-08-31 12:11:08 |
| Laramie Ave | 189 443S | 2026-08-31 12:08:52 | 2026-08-31 12:11:58 |
| Main St | 189 442K | 2026-08-31 13:44:00 | 2026-08-31 13:47:52 |
| Laramie Ave | 189 443S | 2026-08-31 13:44:47 | 2026-08-31 13:47:42 |
| Laramie Ave | 189 443S | 2026-08-31 13:56:33 | 2026-08-31 13:59:26 |
| Main St | 189 442K | 2026-08-31 13:57:19 | 2026-08-31 14:00:13 |
| Main St | 189 442K | 2026-08-31 14:46:41 | 2026-08-31 14:49:58 |
| Laramie Ave | 189 443S | 2026-08-31 14:47:25 | 2026-08-31 14:50:42 |
| Main St | 189 442K | 2026-08-31 15:06:38 | 2026-08-31 15:09:31 |
| Laramie Ave | 189 443S | 2026-08-31 15:07:30 | 2026-08-31 15:10:21 |
| Main St | 189 442K | 2026-08-31 15:38:58 | 2026-08-31 15:41:51 |
| Laramie Ave | 189 443S | 2026-08-31 15:39:47 | 2026-08-31 15:42:41 |
| Main St | 189 442K | 2026-08-31 15:53:04 | 2026-08-31 15:56:10 |
| Laramie Ave | 189 443S | 2026-08-31 15:53:54 | 2026-08-31 15:57:01 |
| Main St | 189 442K | 2026-08-31 16:37:34 | 2026-08-31 16:40:09 |
| Laramie Ave | 189 443S | 2026-08-31 16:38:17 | 2026-08-31 16:40:52 |
| Laramie Ave | 189 443S | 2026-08-31 17:08:59 | 2026-08-31 17:12:16 |
| Main St | 189 442K | 2026-08-31 17:09:43 | 2026-08-31 17:33:40 |
| Laramie Ave | 189 443S | 2026-08-31 17:15:42 | 2026-08-31 17:18:40 |
| Laramie Ave | 189 443S | 2026-08-31 17:29:48 | 2026-08-31 17:32:54 |
| Laramie Ave | 189 443S | 2026-08-31 18:42:23 | 2026-08-31 18:45:12 |

… (1,682 more rows in the original file)

## harrow\_model/data/harrow\_network.xlsx

[Open the file](output/harrow_model/data/harrow_network.xlsx) · Excel workbook, 16 KB

**Sheet: Nodes**

| node | x\_ft | y\_ft | ns\_street | ew\_street | side |
|---|---|---|---|---|---|
| 101 | 634 | 5200 | Airport Rd | 14th St | N |
| 102 | 3379 | 5200 | Cedar Ave | 14th St | N |
| 103 | 4224 | 5200 | Oak St | 14th St | N |
| 104 | 5069 | 5200 | Main St | 14th St | N |
| 105 | 5900 | 5200 | Pine St | 14th St | N |
| 106 | 6650 | 5200 | Elm St | 14th St | N |
| 107 | 7400 | 5200 | Laramie Ave | 14th St | N |
| 108 | 634 | 4300 | Airport Rd | 11th St | N |
| 109 | 2200 | 4300 | Birch St | 11th St | N |
| 110 | 3379 | 4300 | Cedar Ave | 11th St | N |
| 111 | 4224 | 4300 | Oak St | 11th St | N |
| 112 | 5069 | 4300 | Main St | 11th St | N |
| 113 | 5900 | 4300 | Pine St | 11th St | N |
| 114 | 6650 | 4300 | Elm St | 11th St | N |
| 115 | 7400 | 4300 | Laramie Ave | 11th St | N |
| 116 | 8600 | 4300 | Hospital Dr | 11th St | N |
| 117 | 10100 | 4300 | Stockyard Rd | 11th St | N |
| 118 | 2200 | 3500 | Birch St | 9th St | N |
| 119 | 3379 | 3500 | Cedar Ave | 9th St | N |
| 120 | 5069 | 3500 | Main St | 9th St | N |
| 121 | 5900 | 3500 | Pine St | 9th St | N |
| 122 | 6650 | 3500 | Elm St | 9th St | N |
| 123 | 7400 | 3500 | Laramie Ave | 9th St | N |
| 124 | 8600 | 3500 | Hospital Dr | 9th St | N |
| 125 | 2200 | 2700 | Birch St | 7th St | N |
| 126 | 3379 | 2700 | Cedar Ave | 7th St | N |
| 127 | 4224 | 2700 | Oak St | 7th St | N |
| 128 | 5069 | 2700 | Main St | 7th St | N |
| 129 | 5900 | 2700 | Pine St | 7th St | N |
| 130 | 6650 | 2700 | Elm St | 7th St | N |
| 131 | 7400 | 2700 | Laramie Ave | 7th St | N |
| 132 | 8600 | 2700 | Hospital Dr | 7th St | N |
| 133 | 634 | 1900 | Airport Rd | 5th St | N |
| 134 | 2200 | 1900 | Birch St | 5th St | N |
| 135 | 3379 | 1900 | Cedar Ave | 5th St | N |
| 136 | 4224 | 1900 | Oak St | 5th St | N |
| 137 | 5069 | 1900 | Main St | 5th St | N |
| 138 | 5900 | 1900 | Pine St | 5th St | N |
| 139 | 6650 | 1900 | Elm St | 5th St | N |
| 140 | 7400 | 1900 | Laramie Ave | 5th St | N |
| 141 | 8600 | 1900 | Hospital Dr | 5th St | N |
| 142 | 10100 | 1900 | Stockyard Rd | 5th St | N |
| 143 | 2200 | 1100 | Birch St | 3rd St | N |
| 144 | 3379 | 1100 | Cedar Ave | 3rd St | N |
| 145 | 4224 | 1100 | Oak St | 3rd St | N |
| 146 | 5069 | 1100 | Main St | 3rd St | N |
| 147 | 5900 | 1100 | Pine St | 3rd St | N |
| 148 | 6650 | 1100 | Elm St | 3rd St | N |
| 149 | 7400 | 1100 | Laramie Ave | 3rd St | N |
| 150 | 10100 | 1100 | Stockyard Rd | 3rd St | N |
| 151 | 634 | 300 | Airport Rd | Front St | N |
| 152 | 2200 | 300 | Birch St | Front St | N |
| 153 | 3379 | 300 | Cedar Ave | Front St | N |
| 154 | 4224 | 300 | Oak St | Front St | N |
| 155 | 5069 | 300 | Main St | Front St | N |
| 156 | 5900 | 300 | Pine St | Front St | N |
| 157 | 6650 | 300 | Elm St | Front St | N |
| 158 | 7400 | 300 | Laramie Ave | Front St | N |
| 159 | 10100 | 300 | Stockyard Rd | Front St | N |

… (51 more rows in the original file)

**Sheet: Links**

| link | a\_node | b\_node | street | length\_ft | speed\_mph | lanes\_each\_dir | rail\_xing |
|---|---|---|---|---|---|---|---|
| 1 | 101 | 108 | Airport Rd | 900 | 45 | 1 |   |
| 2 | 108 | 133 | Airport Rd | 2400 | 45 | 1 |   |
| 3 | 133 | 151 | Airport Rd | 1600 | 45 | 1 |   |
| 4 | 151 | 160 | Airport Rd | 600 | 45 | 1 | Airport Rd |
| 5 | 160 | 177 | Airport Rd | 1600 | 45 | 1 |   |
| 6 | 177 | 195 | Airport Rd | 1700 | 45 | 1 |   |
| 7 | 195 | 202 | Airport Rd | 900 | 45 | 1 |   |
| 8 | 109 | 118 | Birch St | 800 | 25 | 1 |   |
| 9 | 118 | 125 | Birch St | 800 | 25 | 1 |   |
| 10 | 125 | 134 | Birch St | 800 | 25 | 1 |   |
| 11 | 134 | 143 | Birch St | 800 | 25 | 1 |   |
| 12 | 143 | 152 | Birch St | 800 | 25 | 1 |   |
| 13 | 161 | 169 | Birch St | 800 | 25 | 1 |   |
| 14 | 169 | 178 | Birch St | 800 | 25 | 1 |   |
| 15 | 178 | 187 | Birch St | 800 | 25 | 1 |   |
| 16 | 102 | 110 | Cedar Ave | 900 | 30 | 1 |   |
| 17 | 110 | 119 | Cedar Ave | 800 | 30 | 1 |   |
| 18 | 119 | 126 | Cedar Ave | 800 | 30 | 1 |   |
| 19 | 126 | 135 | Cedar Ave | 800 | 30 | 1 |   |
| 20 | 135 | 144 | Cedar Ave | 800 | 30 | 1 |   |
| 21 | 144 | 153 | Cedar Ave | 800 | 30 | 1 |   |
| 22 | 153 | 162 | Cedar Ave | 600 | 30 | 1 | Cedar Ave |
| 23 | 162 | 170 | Cedar Ave | 800 | 30 | 1 |   |
| 24 | 170 | 179 | Cedar Ave | 800 | 30 | 1 |   |
| 25 | 179 | 188 | Cedar Ave | 800 | 30 | 1 |   |
| 26 | 188 | 196 | Cedar Ave | 900 | 30 | 1 |   |
| 27 | 196 | 203 | Cedar Ave | 900 | 30 | 1 |   |
| 28 | 103 | 111 | Oak St | 900 | 25 | 1 |   |
| 29 | 111 | 127 | Oak St | 1600 | 25 | 1 |   |
| 30 | 127 | 136 | Oak St | 800 | 25 | 1 |   |
| 31 | 136 | 145 | Oak St | 800 | 25 | 1 |   |
| 32 | 145 | 154 | Oak St | 800 | 25 | 1 |   |
| 33 | 163 | 171 | Oak St | 800 | 25 | 1 |   |
| 34 | 171 | 180 | Oak St | 800 | 25 | 1 |   |
| 35 | 180 | 197 | Oak St | 1700 | 25 | 1 |   |
| 36 | 197 | 204 | Oak St | 900 | 25 | 1 |   |
| 37 | 104 | 112 | Main St | 900 | 30 | 1 |   |
| 38 | 112 | 120 | Main St | 800 | 30 | 1 |   |
| 39 | 120 | 128 | Main St | 800 | 30 | 1 |   |
| 40 | 128 | 137 | Main St | 800 | 30 | 1 |   |
| 41 | 137 | 146 | Main St | 800 | 30 | 1 |   |
| 42 | 146 | 155 | Main St | 800 | 30 | 1 |   |
| 43 | 155 | 164 | Main St | 600 | 30 | 1 | Main St |
| 44 | 164 | 172 | Main St | 800 | 30 | 1 |   |
| 45 | 172 | 181 | Main St | 800 | 30 | 1 |   |
| 46 | 181 | 189 | Main St | 800 | 30 | 1 |   |
| 47 | 189 | 198 | Main St | 900 | 30 | 1 |   |
| 48 | 198 | 205 | Main St | 900 | 30 | 1 |   |
| 49 | 105 | 113 | Pine St | 900 | 25 | 1 |   |
| 50 | 113 | 121 | Pine St | 800 | 25 | 1 |   |
| 51 | 121 | 129 | Pine St | 800 | 25 | 1 |   |
| 52 | 129 | 138 | Pine St | 800 | 25 | 1 |   |
| 53 | 138 | 147 | Pine St | 800 | 25 | 1 |   |
| 54 | 147 | 156 | Pine St | 800 | 25 | 1 |   |
| 55 | 165 | 173 | Pine St | 800 | 25 | 1 |   |
| 56 | 173 | 182 | Pine St | 800 | 25 | 1 |   |
| 57 | 182 | 190 | Pine St | 800 | 25 | 1 |   |
| 58 | 190 | 206 | Pine St | 1800 | 25 | 1 |   |
| 59 | 106 | 114 | Elm St | 900 | 25 | 1 |   |

… (128 more rows in the original file)

**Sheet: Notes**

- Harrow street network, job 26-0418. Coded by L. Harrison from the city centerline file, Aug 2026.
- x\_ft is measured east from CP Harrow along the main track. y\_ft is measured north from the track centerline.
- Every link is two-way. speed\_mph is the speed traffic really runs, stops included, from the Aug 19 floating-car runs.
- rail\_xing is filled in on the five links that cross the tracks.
- Hospital and ambulance base: node 116. Fire Station 2: node 182.
- Trip zones load at the centroid nodes listed in cross\_track\_trips.xlsx.

## harrow\_model/data/pprr\_train\_log\_20260831-20260927.csv

[Open the file](output/harrow_model/data/pprr_train_log_20260831-20260927.csv) · CSV table, 81 KB

| rec | train\_id | direction | train\_type | main\_track | det\_mp42750\_head\_time | det\_mp42750\_mph | det\_mp43238\_head\_time | det\_mp43238\_mph | length\_ft | cars |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | G679-31 | EB | GRAIN | 2 | 2026-08-31 01:42:38 | 34.7 | 2026-08-31 01:34:12 | 34.8 | 6678 | 109 |
| 2 | C436-31 | EB | COAL-L | 2 | 2026-08-31 02:32:39 | 33.8 | 2026-08-31 02:24:00 | 33.7 | 6828 | 124 |
| 3 | E965-31 | WB | COAL-E | 1 | 2026-08-31 02:56:20 | 36.3 | 2026-08-31 03:04:23 | 36.0 | 7063 | 129 |
| 4 | E116-31 | WB | COAL-E | 1 | 2026-08-31 03:34:26 | 36.6 | 2026-08-31 03:46:52 | 23.2 | 6905 | 126 |
| 5 | C608-31 | EB | COAL-L | 2 | 2026-08-31 03:46:26 | 35.7 | 2026-08-31 03:38:14 | 36.1 | 6974 | 127 |
| 6 | E599-31 | WB | COAL-E | 1 | 2026-08-31 03:49:44 | 40.2 | 2026-08-31 03:57:01 | 40.2 | 7024 | 128 |
| 7 | E550-31 | WB | COAL-E | 1 | 2026-08-31 04:01:56 | 41.6 | 2026-08-31 04:08:58 | 41.6 | 6923 | 126 |
| 8 | G405-31 | EB | GRAIN | 2 | 2026-08-31 04:53:52 | 34.9 | 2026-08-31 04:45:30 | 34.7 | 6495 | 105 |
| 9 | G207-31 | EB | GRAIN | 2 | 2026-08-31 05:16:22 | 37.4 | 2026-08-31 05:08:33 | 37.5 | 6484 | 105 |
| 10 | E568-31 | WB | COAL-E | 1 | 2026-08-31 05:23:48 | 36.7 | 2026-08-31 05:31:46 | 36.6 | 6861 | 125 |
| 11 | M555-31 | WB | MANIF | 1 | 2026-08-31 06:08:10 | 39.2 | 2026-08-31 06:15:38 | 39.3 | 7585 | 118 |
| 12 | E828-31 | WB | COAL-E | 1 | 2026-08-31 06:37:20 | 37.8 | 2026-08-31 06:45:05 | 37.8 | 6823 | 124 |
| 13 | G552-31 | WB | GRAIN | 1 | 2026-08-31 07:10:24 | 35.4 | 2026-08-31 07:18:40 | 35.6 | 6535 | 106 |
| 14 | Q883-31 | WB | INTMDL | 1 | 2026-08-31 07:23:04 | 39.2 | 2026-08-31 07:30:32 | 39.1 | 6560 | 89 |
| 15 | E815-31 | WB | COAL-E | 1 | 2026-08-31 07:41:11 | 39.5 | 2026-08-31 08:01:20 | 23.0 | 6923 | 126 |
| 16 | M582-31 | EB | MANIF | 2 | 2026-08-31 08:02:18 | 30.0 | 2026-08-31 07:52:33 | 29.9 | 6411 | 100 |
| 17 | G586-31 | WB | GRAIN | 1 | 2026-08-31 08:25:14 | 40.0 | 2026-08-31 08:32:32 | 39.9 | 6771 | 110 |
| 18 | C959-31 | EB | COAL-L | 2 | 2026-08-31 09:58:47 | 34.3 | 2026-08-31 09:50:15 | 34.5 | 6768 | 123 |
| 19 | C117-31 | EB | COAL-L | 2 | 2026-08-31 10:21:15 | 33.0 | 2026-08-31 10:12:24 | 32.8 | 6810 | 124 |
| 20 | E766-31 | WB | COAL-E | 1 | 2026-08-31 11:40:04 | 40.6 | 2026-08-31 11:53:05 | 25.6 | 6899 | 126 |
| 21 | G992-31 | EB | GRAIN | 2 | 2026-08-31 11:53:37 | 34.7 | 2026-08-31 11:45:11 | 34.6 | 6616 | 108 |
| 22 | Q136-31 | EB | INTMDL | 2 | 2026-08-31 12:14:20 | 32.8 | 2026-08-31 12:05:23 | 32.7 | 6999 | 95 |
| 23 | M676-31 | WB | MANIF | 1 | 2026-08-31 13:41:20 | 40.2 | 2026-08-31 13:48:36 | 40.1 | 5832 | 92 |
| 24 | M201-31 | EB | MANIF | 2 | 2026-08-31 13:50:01 | 34.5 | 2026-08-31 13:41:32 | 34.7 | 6827 | 107 |
| 25 | E801-31 | WB | COAL-E | 1 | 2026-08-31 13:52:09 | 33.8 | 2026-08-31 14:00:49 | 33.5 | 6866 | 125 |
| 26 | M927-31 | EB | MANIF | 2 | 2026-08-31 14:52:26 | 35.9 | 2026-08-31 14:44:17 | 36.1 | 8379 | 130 |
| 27 | M790-31 | EB | MANIF | 2 | 2026-08-31 15:13:05 | 31.7 | 2026-08-31 15:03:51 | 31.4 | 6253 | 98 |
| 28 | M120-31 | EB | MANIF | 2 | 2026-08-31 15:45:13 | 32.9 | 2026-08-31 15:36:20 | 33.1 | 6536 | 102 |
| 29 | C721-31 | EB | COAL-L | 2 | 2026-08-31 15:59:35 | 31.4 | 2026-08-31 15:50:16 | 31.3 | 6815 | 124 |
| 30 | M797-31 | EB | MANIF | 2 | 2026-08-31 16:43:21 | 35.6 | 2026-08-31 16:35:08 | 35.6 | 6046 | 93 |
| 31 | E575-31 | WB | COAL-E | 1 | 2026-08-31 17:05:18 | 38.9 | 2026-08-31 17:34:44 | 24.0 | 6861 | 125 |
| 32 | C585-31 | EB | COAL-L | 2 | 2026-08-31 17:21:10 | 32.6 | 2026-08-31 17:12:11 | 32.7 | 6714 | 122 |
| 33 | C480-31 | EB | COAL-L | 2 | 2026-08-31 17:35:25 | 31.5 | 2026-08-31 17:26:09 | 31.2 | 6911 | 126 |
| 34 | G935-31 | WB | GRAIN | 1 | 2026-08-31 18:38:02 | 33.9 | 2026-08-31 18:46:40 | 33.7 | 6583 | 107 |
| 35 | E715-31 | WB | COAL-E | 1 | 2026-08-31 18:53:25 | 37.6 | 2026-08-31 19:01:12 | 37.7 | 6878 | 125 |
| 36 | Q427-31 | EB | INTMDL | 2 | 2026-08-31 20:19:52 | 32.1 | 2026-08-31 20:10:45 | 31.9 | 7276 | 99 |
| 37 | E653-31 | WB | COAL-E | 1 | 2026-08-31 23:23:13 | 36.0 | 2026-08-31 23:31:21 | 36.1 | 6702 | 122 |
| 38 | C505-31 | EB | COAL-L | 2 | 2026-08-31 23:54:53 | 34.4 | 2026-08-31 23:46:23 | 34.4 | 6795 | 124 |
| 39 | M808-01 | WB | MANIF | 1 | 2026-09-01 00:10:17 | 36.8 | 2026-09-01 00:18:15 | 36.8 | 6307 | 97 |
| 40 | E937-01 | WB | COAL-E | 1 | 2026-09-01 00:22:46 | 39.6 | 2026-09-01 00:30:09 | 39.7 | 6938 | 127 |
| 41 | M766-01 | WB | MANIF | 1 | 2026-09-01 01:23:37 | 40.6 | 2026-09-01 01:30:50 | 40.8 | 5457 | 83 |
| 42 | E366-01 | WB | COAL-E | 1 | 2026-09-01 02:09:35 | 40.2 | 2026-09-01 02:16:51 | 40.4 | 6870 | 125 |
| 43 | E301-01 | WB | COAL-E | 1 | 2026-09-01 04:51:37 | 35.0 | 2026-09-01 04:59:58 | 34.7 | 7015 | 128 |
| 44 | E682-01 | WB | COAL-E | 1 | 2026-09-01 05:03:20 | 33.7 | 2026-09-01 05:12:01 | 33.9 | 6996 | 128 |
| 45 | M941-01 | WB | MANIF | 1 | 2026-09-01 05:38:57 | 39.0 | 2026-09-01 05:46:27 | 38.9 | 6046 | 94 |
| 46 | E860-01 | WB | COAL-E | 1 | 2026-09-01 06:04:41 | 35.7 | 2026-09-01 06:46:08 | 22.9 | 6945 | 127 |
| 47 | M230-01 | EB | MANIF | 2 | 2026-09-01 06:32:00 | 34.8 | 2026-09-01 06:23:36 | 34.7 | 7647 | 120 |
| 48 | G739-01 | EB | GRAIN | 2 | 2026-09-01 06:46:38 | 32.0 | 2026-09-01 06:37:29 | 32.0 | 6487 | 105 |
| 49 | C354-01 | EB | COAL-L | 2 | 2026-09-01 07:48:04 | 40.0 | 2026-09-01 07:40:45 | 39.9 | 6848 | 125 |
| 50 | C296-01 | EB | COAL-L | 2 | 2026-09-01 08:03:20 | 33.2 | 2026-09-01 07:54:31 | 33.2 | 7027 | 128 |
| 51 | G578-01 | EB | GRAIN | 2 | 2026-09-01 09:16:02 | 33.9 | 2026-09-01 09:07:24 | 33.9 | 6628 | 108 |
| 52 | M723-01 | WB | MANIF | 1 | 2026-09-01 09:25:41 | 33.7 | 2026-09-01 09:34:22 | 33.5 | 5411 | 85 |
| 53 | M545-01 | EB | MANIF | 2 | 2026-09-01 10:16:21 | 39.0 | 2026-09-01 10:08:50 | 39.2 | 5877 | 92 |
| 54 | M976-01 | WB | MANIF | 1 | 2026-09-01 10:26:44 | 37.8 | 2026-09-01 11:18:19 | 24.1 | 7374 | 115 |
| 55 | G941-01 | EB | GRAIN | 2 | 2026-09-01 10:49:26 | 32.7 | 2026-09-01 10:40:29 | 33.0 | 6558 | 107 |
| 56 | C960-01 | EB | COAL-L | 2 | 2026-09-01 11:04:21 | 36.5 | 2026-09-01 10:56:21 | 36.5 | 6851 | 125 |
| 57 | C626-01 | EB | COAL-L | 2 | 2026-09-01 11:18:19 | 36.8 | 2026-09-01 11:10:21 | 36.6 | 6823 | 124 |
| 58 | M998-01 | WB | MANIF | 1 | 2026-09-01 11:20:47 | 37.0 | 2026-09-01 11:28:42 | 37.2 | 8057 | 126 |
| 59 | E278-01 | WB | COAL-E | 1 | 2026-09-01 11:33:18 | 40.1 | 2026-09-01 11:40:37 | 40.2 | 6980 | 127 |

… (945 more rows in the original file)

## harrow\_model/data/results\_table\_blank.xlsx

[Open the file](output/harrow_model/data/results_table_blank.xlsx) · Excel workbook, 6 KB

**Sheet: Results**

| Harrow Crossings model: results table for the steering committee |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-0418. Definitions are in the Oct 6 committee notes. |   |   |   |   |   |   |
| Measure | 2026 today | 2040 no build | 2040 A Airport Rd overpass | 2040 B Laramie overpass | 2040 C hold-back signal | 2040 D south-side post |
| 1. Gates down, minutes per day |   |   |   |   |   |   |
| Airport Rd |   |   |   |   |   |   |
| Cedar Ave |   |   |   |   |   |   |
| Main St |   |   |   |   |   |   |
| Laramie Ave |   |   |   |   |   |   |
| Stockyard Rd |   |   |   |   |   |   |
| 2. No way across town |   |   |   |   |   |   |
| Minutes per day with every town crossing shut at once |   |   |   |   |   |   |
| 3. Traffic, average weekday |   |   |   |   |   |   |
| Vehicles using Airport Rd |   |   |   |   |   |   |
| Vehicles using Cedar Ave |   |   |   |   |   |   |
| Vehicles using Main St |   |   |   |   |   |   |
| Vehicles using Laramie Ave |   |   |   |   |   |   |
| Vehicles using Stockyard Rd |   |   |   |   |   |   |
| Vehicle-hours waiting at gates |   |   |   |   |   |   |
| 4. Ambulance, south side, priority 1 and 2 |   |   |   |   |   |   |
| Dispatch to on scene: share in 8 minutes or less |   |   |   |   |   |   |
| Dispatch to on scene: median, minutes |   |   |   |   |   |   |
| Dispatch to on scene: 90th percentile, minutes |   |   |   |   |   |   |
| 5. Anything else the committee asked for |   |   |   |   |   |   |

## harrow\_model/harrow/\_\_init\_\_.py

[Open the file](output/harrow_model/harrow/__init__.py) · Python code, 1 KB

```
"""Harrow Crossings train, traffic and ambulance model (job 26-0418)."""
```

## harrow\_model/harrow/ambulance.py

[Open the file](output/harrow_model/harrow/ambulance.py) · Python code, 6 KB

```
"""Ambulance runs, following the rules in A. Owens's letter of October 8, 2026."""
import bisect
from collections import defaultdict

import numpy as np


class Crew:
    """One scenario's streets and gates, as a crew meets them."""

    def __init__(self, streets, gates, amb):
        self.st, self.amb = streets, amb
        self.gate = {}
        for k in streets.names:
            if streets.cross[k]["gated"]:
                g = gates[k]
                o = np.argsort(g["stand0"])
                self.gate[k] = (g["down"].tolist(), g["up"].tolist(),
                                g["stand0"][o].tolist(), g["stand1"][o].tolist())

    def shut_until(self, k, t):
        """When the gates now down at k will come up, or None if they are up now."""
        if k not in self.gate:
            return None
        d, u, _, _ = self.gate[k]
        i = bisect.bisect_right(d, t) - 1
        return u[i] if i >= 0 and u[i] > t else None

    def standing_from(self, k, t, until):
        """When a train on crossing k is first standing still between t and until, or None."""
        _, _, a, b = self.gate[k]
        i = max(bisect.bisect_right(a, t) - 3, 0)
        while i < len(a) and a[i] < until:
            if b[i] > t:
                return max(a[i], t)
            i += 1
        return None

    def first_choice(self, origin, dest, north_to_south):
        """Quickest street route with no thought of trains, and Owens's overpass rule."""
        a, b = ("n", "s") if north_to_south else ("s", "n")
        best, over = None, None
        for k, x in self.st.cross.items():
            t = self.st.sec[x[a]][origin] + x["sec"] + self.st.sec[x[b]][dest]
            if best is None or t < best[0]:
                best = (t, k)
            if not x["gated"]:
                over = (t, k)
        if over and over[0] < best[0] + self.amb["overpass_worth_s"]:
            return over[1]
        return best[1]

    def run(self, t, origin, dest, north_to_south, pace):
        """Arrival time at dest for a crew rolling at t. Returns (arrival, seconds lost, turned?, met train?)."""
        a, b = ("n", "s") if north_to_south else ("s", "n")
        cross, sec = self.st.cross, self.st.sec
        k = self.first_choice(origin, dest, north_to_south)
        free = t + pace * (sec[cross[k][a]][origin] + cross[k]["sec"] + sec[cross[k][b]][dest])
        t += pace * sec[cross[k][a]][origin]
        turned = met = False
        while True:
            x = cross[k]
            up = self.shut_until(k, t)
            if up is None:
                t += pace * (x["sec"] + sec[x[b]][dest])
                return t, t - free, turned, met
            met = True
            s = self.standing_from(k, t, up)
            if s is None:                      # moving train: sit and wait for it
                t = up
                continue
            t, turned = s, True                # standing, or it stopped on them: turn around
            while True:
                clear = [m for m in cross if (m not in self.gate or self.shut_until(m, t) is None)]
                if clear:
                    break
                t = min(self.shut_until(m, t) for m in self.gate)      # nothing clear: sit tight
            m = min(clear, key=lambda c: self.st.side_path(x[a], cross[c][a]) + cross[c]["sec"]
                    + sec[cross[c][b]][dest])
            if m != k:
                t += self.amb["turn_around_s"] + pace * self.st.side_path(x[a], cross[m][a])
            k = m


def draw_calls(calls, amb, days, repeats, seed):
    """Put every real call on `repeats` random simulated days, with its own luck. Same seed, same luck."""
    rng = np.random.default_rng(seed)
    n = len(calls)
    day = rng.integers(1, max(days - 1, 2), (n, repeats))
    ln = lambda m, s, size: np.exp(np.log(m) + s * rng.standard_normal(size))
    size = (n, repeats)
    return dict(
        day=day,
        turnout=amb["turnout_min_s"] + ln(amb["turnout_typical_s"] - amb["turnout_min_s"], amb["turnout_spread"], size),
        pace_out=ln(1, amb["pace_spread"], size), pace_back=ln(1, amb["pace_spread"], size),
        park_out=np.maximum(amb["arrive_scene_s"] + amb["arrive_scene_sd_s"] * rng.standard_normal(size), 5),
        park_back=np.maximum(amb["arrive_er_s"] + amb["arrive_er_sd_s"] * rng.standard_normal(size), 5),
        scene=rng.choice(calls.scene.dropna().to_numpy(), size))


def simulate(calls, luck, crew, post, amb):
    """Both legs for every call and repeat. Seconds."""
    base, station = amb["hospital_node"], amb["post_node"]
    h0, h1 = amb["post_hours"]
    n, m = luck["day"].shape
    out = defaultdict(lambda: np.full((n, m), np.nan))
    node = calls.node.astype(int).tolist()
    clock = calls.clock.tolist()
    transport = (calls.disposition == "TRANSPORT").tolist()
    out_pace = [amb["pace_out_lights"] if p < 3 else amb["pace_out_priority3"] for p in calls.priority]
    back_pace = [amb["pace_back_lights"] if p < 3 else amb["pace_back_priority3"] for p in calls.priority]
    for i in range(n):
        dest = node[i]
        from_post = post and h0 * 3600 <= clock[i] < h1 * 3600
        for j in range(m):
            t0 = float(luck["day"][i, j]) * 86400 + clock[i]
            t = t0 + luck["turnout"][i, j]
            pace = out_pace[i] * luck["pace_out"][i, j]
            if from_post:
                t += pace * crew.st.side_path(station, dest)
                lost = turned = met = 0
            else:
                t, lost, turned, met = crew.run(t, base, dest, True, pace)
            t += luck["park_out"][i, j]
            out["response"][i, j] = t - t0
            out["lost_out"][i, j] = lost
            out["met_out"][i, j] = met
            out["turned_out"][i, j] = turned
            if transport[i]:
                t1 = t + luck["scene"][i, j]
                t2, lost, turned, met = crew.run(t1, dest, base, False, back_pace[i] * luck["pace_back"][i, j])
                t2 += luck["park_back"][i, j]
                out["back"][i, j] = t2 - t1
                out["lost_back"][i, j] = lost
                out["met_back"][i, j] = met
    return dict(out)
```

## harrow\_model/harrow/inputs.py

[Open the file](output/harrow_model/harrow/inputs.py) · Python code, 10 KB

```
"""Reads scenarios.toml and the data workbooks, and checks them before anything runs."""
import copy
import os
import tomllib

import numpy as np
import pandas as pd

FT_PER_MILE = 5280.0
MPH = FT_PER_MILE / 3600.0          # ft/s in one mph
SOUTH_ZONES = 6


class InputError(Exception):
    """Something in the input file needs fixing. The message says what."""


# ---------------------------------------------------------------- scenario file
SCENARIO_KEYS = {
    "title", "table_column", "based_on", "run", "trains", "train_changes",
    "grow_trips", "wait_milepost", "wait_stop_short_ft", "closed_crossings",
    "overpass", "south_post", "railroad_changes", "traffic_changes",
    "ambulance_changes",
}
TRAIN_KEYS = {"per_day", "typical_ft", "low_ft", "high_ft", "eastbound_share"}


def _merge(base, over):
    out = copy.deepcopy(base)
    for k, v in over.items():
        if isinstance(v, dict) and isinstance(out.get(k), dict):
            out[k] = _merge(out[k], v)
        else:
            out[k] = copy.deepcopy(v)
    return out


def _unknown(d, allowed, where):
    bad = sorted(set(d) - set(allowed))
    if bad:
        raise InputError(f"{where}: I don't know the setting(s) {bad}. "
                         f"Allowed here: {sorted(allowed)}")


def load_settings(path):
    if not os.path.exists(path):
        raise InputError(f"Input file not found: {path}")
    with open(path, "rb") as f:
        try:
            cfg = tomllib.load(f)
        except tomllib.TOMLDecodeError as e:
            raise InputError(f"{os.path.basename(path)} has a typing mistake: {e}. "
                             "Check quotes, commas and brackets near that line.")
    if "base_file" in cfg:
        base = load_raw(os.path.join(os.path.dirname(os.path.abspath(path)), cfg.pop("base_file")))
        for s in base["scenario"].values():      # only run what the new file lists
            s["run"] = False
        cfg = _merge(base, cfg)
        for k in cfg["scenario"]:
            if k not in base["scenario"]:
                cfg["scenario"][k].setdefault("run", True)
    for sec in ("run", "railroad", "traffic", "ambulance", "trains", "scenario"):
        if sec not in cfg:
            raise InputError(f"The [{sec}] section is missing from the input file.")
    return cfg


def load_raw(path):
    with open(path, "rb") as f:
        return tomllib.load(f)


def resolve_scenarios(cfg, crossings):
    """Apply based_on, fill in train tables, check values. Returns {key: dict}."""
    raw = cfg["scenario"]

    def build(key, seen=()):
        if key not in raw:
            raise InputError(f"based_on = \"{key}\": there is no scenario with that name.")
        if key in seen:
            raise InputError(f"Scenario {key}: based_on goes round in a circle.")
        s = raw[key]
        _unknown(s, SCENARIO_KEYS, f"scenario.{key}")
        if "based_on" in s:
            parent = build(s["based_on"], seen + (key,))
            for k in ("table_column", "run", "title"):
                parent.pop(k, None)
            s = _merge(parent, {k: v for k, v in s.items() if k != "based_on"})
        return copy.deepcopy(s)

    names = [c["street"] for c in crossings if c["in_town"]]
    out = {}
    for key in raw:
        s = build(key)
        if not s.get("run", True):
            continue
        w = f"scenario.{key}"
        s.setdefault("title", key)
        for k, d in dict(grow_trips=False, closed_crossings=[], overpass="none", south_post=False,
                         train_changes={}, railroad_changes={}, traffic_changes={},
                         ambulance_changes={}).items():
            s.setdefault(k, d)
        for k in ("trains", "wait_milepost", "wait_stop_short_ft"):
            if k not in s:
                raise InputError(f"{w}: {k} is missing.")
        if s["trains"] not in cfg["trains"]:
            raise InputError(f"{w}: trains = \"{s['trains']}\" is not one of {list(cfg['trains'])}.")
        tt = _merge(cfg["trains"][s["trains"]], s["train_changes"])
        for ty, r in tt.items():
            _unknown(r, TRAIN_KEYS, f"{w}, train type {ty}")
            miss = TRAIN_KEYS - set(r)
            if miss:
                raise InputError(f"{w}, train type {ty}: missing {sorted(miss)}")
            if not all(isinstance(x, (int, float)) and not isinstance(x, bool) for x in r.values()):
                raise InputError(f"{w}, train type {ty}: every value must be a plain number (no quotes, no commas in 10,000).")
            if r["per_day"] < 0 or not 0 <= r["eastbound_share"] <= 1:
                raise InputError(f"{w}, train type {ty}: per_day must be 0 or more and eastbound_share 0 to 1.")
            if not 500 <= r["low_ft"] <= r["typical_ft"] <= r["high_ft"] <= 20000:
                raise InputError(f"{w}, train type {ty}: lengths must run low_ft <= typical_ft <= high_ft "
                                 "(between 500 and 20,000 ft). If you changed typical_ft, change the other two with it.")
        for d, lim in (("eastbound", "min_gap_eastbound_min"), ("westbound", "min_gap_westbound_min")):
            n = sum(r["per_day"] * (r["eastbound_share"] if d == "eastbound" else 1 - r["eastbound_share"])
                    for r in tt.values())
            if n * cfg["railroad"][lim] > 0.8 * 1440:
                raise InputError(f"{w}: {n:.0f} {d} trains a day will not fit on the line at the minimum spacing.")
        s["train_table"] = tt
        for c in s["closed_crossings"]:
            if c not in names:
                raise InputError(f"{w}: closed_crossings has \"{c}\". Use the street names {names}.")
        if s["overpass"] != "none" and s["overpass"] not in cfg.get("overpass", {}):
            raise InputError(f"{w}: overpass = \"{s['overpass']}\" is not one of {list(cfg.get('overpass', {}))} or \"none\".")
        op = None if s["overpass"] == "none" else cfg["overpass"][s["overpass"]]
        if op is None and len(set(s["closed_crossings"])) == len(names):
            raise InputError(f"{w}: every crossing is closed and there is no overpass, so nobody can get across.")
        for sec in ("railroad", "traffic", "ambulance"):
            _unknown(s[sec + "_changes"], cfg[sec], f"{w}.{sec}_changes")
            s[sec] = _merge(cfg[sec], s[sec + "_changes"])
        mp, cp = s["wait_milepost"], s["railroad"]["cp_harrow_mp"]
        if not 425.0 <= mp <= cp:
            raise InputError(f"{w}: wait_milepost must be between 425.0 and {cp} (mileposts go up to the west).")
        for c in crossings:
            stop = mp - s["wait_stop_short_ft"] / FT_PER_MILE
            if abs(stop - c["mp"]) * FT_PER_MILE < c["width"] / 2 + 10:
                raise InputError(f"{w}: wait_milepost {mp} would stop the head end in the {c['street']} crossing.")
        s["key"] = key
        out[key] = s
    if not out:
        raise InputError("No scenario has run = true.")
    return out


# ---------------------------------------------------------------- data workbooks
def load_crossings(data):
    d = pd.read_excel(os.path.join(data, "crossing_inventory.xlsx"), header=3)
    d = d[pd.to_numeric(d["Tracks"], errors="coerce").notna()]
    return [dict(street=r["Street"], mp=float(r["Milepost"]), width=float(r["Width along track, ft"]),
                 in_town=str(r["Inside city limits"]).strip().lower() == "yes")
            for _, r in d.iterrows()]


def load_network(data):
    f = os.path.join(data, "harrow_network.xlsx")
    links = pd.read_excel(f, sheet_name="Links")
    nodes = pd.read_excel(f, sheet_name="Nodes").set_index("node")
    links["sec"] = links.length_ft / (links.speed_mph * MPH)
    return nodes, links


def load_trips(data):
    f = os.path.join(data, "cross_track_trips.xlsx")
    t = pd.read_excel(f, sheet_name="Trips 2026", header=None)
    g = pd.read_excel(f, sheet_name="Growth to 2040", header=None)
    c = pd.read_excel(f, sheet_name="Crossing counts", header=None)
    p = pd.read_excel(f, sheet_name="Plate survey", header=None)

… (the rest is in the original file)
```

## harrow\_model/harrow/match.py

[Open the file](output/harrow_model/harrow/match.py) · Python code, 4 KB

```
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
```

## harrow\_model/harrow/model.py

[Open the file](output/harrow_model/harrow/model.py) · Python code, 9 KB

```
"""Runs one scenario from start to finish and collects the measures."""
import numpy as np
import pandas as pd

from . import ambulance as amb
from . import streets, traffic, trains

BLOCK = 28       # days in a four-week "month"


def south_calls(calls):
    """South-side town calls, priority 1 and 2, that reached the scene."""
    k = (calls.area == "TOWN-S") & (calls.priority <= 2) & calls.on_scene.notna() & calls.node.notna()
    return calls[k].reset_index(drop=True)


class Data:
    def __init__(self, crossings, nodes, links, trips, calls):
        self.crossings, self.nodes, self.links, self.trips = crossings, nodes, links, trips
        self.calls = south_calls(calls)
        self.profile = trips["counts"].sum(1) / trips["counts"].sum()
        self.trucks = dict(zip(trips["count_names"], trips["trucks"]))
        self.town = [c["street"] for c in crossings if c["in_town"]]
        self.outside = [c["street"] for c in crossings if not c["in_town"]]


def run_trains(s, data, days, seed):
    rr = s["railroad"]
    eb, wb = trains.make_trains(s["train_table"], rr, days, seed)
    w = trains.dispatch(eb, wb, rr, s["wait_milepost"], s["wait_stop_short_ft"])
    return eb, w, {c["street"]: trains.crossing_times(eb, w, c, rr) for c in data.crossings}


def by_block(x):
    """Four-week averages of a daily series."""
    n = max(len(x) // BLOCK, 1)
    return np.array([b.mean() for b in np.array_split(x[:n * BLOCK] if len(x) >= BLOCK else x, n)])


def run_scenario(s, data, cfg, reference=None):
    days, seed = int(cfg["run"]["days"]), int(cfg["run"]["seed"])
    eb, w, gates = run_trains(s, data, days, seed)
    op = None if s["overpass"] == "none" else cfg["overpass"][s["overpass"]]
    st = streets.Streets(data.links, s["closed_crossings"], op)
    gated = {k: st.cross[k]["gated"] for k in st.names}
    res, months = {}, {}

    # ---- gates and no way across
    res["status"] = {}
    for c in data.town + data.outside:
        outside = c in data.outside
        if not outside and c not in st.cross:
            res["status"][c] = "closed"
        elif not outside and not gated[c]:
            res["status"][c] = "overpass, no gates"
        else:
            d = trains.minutes_by_day(gates[c]["down"], gates[c]["up"], days)
            res[f"gates {c}"] = d.mean()
            months[f"gates {c}"] = by_block(d)
            q = gates[c]
            stand = trains.minutes_by_day(*trains.merge(q["stand0"], q["stand1"]), days)
            res[f"standing {c}"] = stand.mean()
            dur = (q["up"] - q["down"]) / 60
            res[f"over 10 min {c}"] = (dur > 10).sum() / days
            res[f"typical closure over 10 min {c}"] = np.median(dur[dur > 10]) if (dur > 10).any() else 0.0
            res[f"trains a day standing on {c}"] = len(q["stand0"]) / days
    if all(gated.values()):
        d, u = trains.overlap_all([(gates[k]["down"], gates[k]["up"]) for k in st.names])
        x = trains.minutes_by_day(d, u, days)
        res["times a day nobody can cross for over 5 min"] = ((u - d) > 300).sum() / days
    else:
        x = np.zeros(days)
        res["times a day nobody can cross for over 5 min"] = 0.0
    res["no way across"] = x.mean()
    months["no way across"] = by_block(x)
    res["trains per day"] = (len(eb["cp"]) + len(w["cp"])) / days
    res["westbounds that wait, share"] = w["held"].mean() if len(w["held"]) else 0.0
    res["average wait of those, minutes"] = float(np.mean(w["start"][w["held"]] - w["stop"][w["held"]]) / 60) if w["held"].any() else 0.0

    # ---- traffic
    tr = s["traffic"]
    trips = data.trips["trips"] * (data.trips["growth"] if s["grow_trips"] else 1.0)
    od, miles = st.od(data.trips["north_nodes"], data.trips["south_nodes"])
    waits = traffic.GateWaits(gates, st.names, gated, days)
    p, vol, w_sec = traffic.assign(od, trips, waits, data.profile, tr, data.trucks)
    vh = np.zeros(len(waits.blocks))
    wait = np.zeros(len(st.names))
    for i, nm in enumerate(st.names):
        sat = traffic.sat_flow(tr, nm, data.trucks)
        b = waits.by_block(nm, vol[i], data.profile, sat)
        vh += b
        wait[i] = np.average(b, weights=[z["days"] for z in waits.blocks]) * 3600 / max(vol[i], 1e-9)
        res[f"vehicles {nm}"] = vol[i]
        res[f"wait {nm}"] = wait[i]
    res["trips"] = trips.sum()
    res["vehicle-hours waiting"] = float((vol * wait).sum() / 3600)
    months["vehicle-hours waiting"] = vh
    f = trips[:, :, None] * p
    res["vehicle-miles"] = float((f * miles).sum())
    res["vehicle-hours driving"] = float((f * od).sum() / 3600)
    zone = pd.DataFrame(dict(zone=data.trips["south_zones"], trips=trips.sum(0),
                             drive_min=(f * od).sum((0, 2)) / trips.sum(0) / 60,
                             wait_min=(f * wait).sum((0, 2)) / trips.sum(0) / 60,
                             miles=(f * miles).sum((0, 2)) / trips.sum(0)))
    res["_zone"] = zone
    own = dict(names=st.names, od=od, miles=miles, p=p, trips=trips, wait=wait)
    res["_own"] = own
    if reference is not None and abs(reference["trips"].sum() - trips.sum()) < 1e-6:
        r = reference
        lost = [c for c in r["names"] if c not in st.cross]
        ot, om = (p * od).sum(2), (p * miles).sum(2)
        ow = (p * wait).sum(2)
        tot = np.zeros(4)
        for c in lost:
            k = r["names"].index(c)
            f0 = r["trips"] * r["p"][:, :, k]
            v = np.array([f0.sum(), (f0 * (om - r["miles"][:, :, k])).sum(),
                          (f0 * (ot - r["od"][:, :, k])).sum() / 60, (f0 * (ow - r["wait"][k])).sum() / 60])
            tot += v
            res[f"users of {c}"] = dict(vehicles=v[0], miles=v[1] / v[0], drive_min=v[2] / v[0], wait_min=v[3] / v[0])
        if lost:
            res["displaced vehicles"] = tot[0]
            res["displaced miles"] = tot[1]
            res["displaced miles each"] = tot[1] / tot[0]
            res["displaced driving minutes each"] = tot[2] / tot[0]
            res["displaced net minutes each"] = (tot[2] + tot[3]) / tot[0]
        rf = r["trips"][:, :, None] * r["p"]
        res["change in vehicle-miles"] = res["vehicle-miles"] - float((rf * r["miles"]).sum())
        res["change in driving hours"] = res["vehicle-hours driving"] - float((rf * r["od"]).sum() / 3600)

    # ---- ambulance
    a = s["ambulance"]
    luck = amb.draw_calls(data.calls, a, days, int(cfg["run"]["repeats"]), seed + 1)
    out = amb.simulate(data.calls, luck, amb.Crew(st, gates, a), s["south_post"], a)
    R = out["response"] / 60
    goal = a["response_goal_min"]
    ok = ~np.isnan(out["back"][:, 0])
    B = out["back"][ok] / 60
    n, nb = len(R), int(ok.sum())
    day = (data.calls.clock.to_numpy() >= 7 * 3600) & (data.calls.clock.to_numpy() < 19 * 3600)
    res.update({
        "scene share": (R <= goal).mean(), "scene median": np.median(R), "scene p90": np.quantile(R, .9),
        "scene mean": R.mean(), "scene p99": np.quantile(R, .99),
        "scene share 7am-7pm": (R[day] <= goal).mean(), "scene share 7pm-7am": (R[~day] <= goal).mean(),
        "ER median": np.median(B), "ER p90": np.quantile(B, .9), "ER mean": B.mean(), "ER p99": np.quantile(B, .99),
        "both median": np.median(R[ok] + B), "both p90": np.quantile(R[ok] + B, .9), "both mean": (R[ok] + B).mean(),
        "calls a year": n, "transports a year": nb,
        "out: runs a year losing over 2 min": (out["lost_out"] > 120).mean() * n,
        "back: runs a year losing over 2 min": (out["lost_back"][ok] > 120).mean() * nb,
        "out: runs a year losing over 10 min": (out["lost_out"] > 600).mean() * n,
        "back: runs a year losing over 10 min": (out["lost_back"][ok] > 600).mean() * nb,
        "out: share meeting a train": out["met_out"].mean()})
    months["_year share"] = (R <= goal).mean(0)
    months["_year p90"] = np.quantile(R, .9, axis=0)
    months["_year ER p90"] = np.quantile(B, .9, axis=0)

… (the rest is in the original file)
```

## harrow\_model/harrow/report.py

[Open the file](output/harrow_model/harrow/report.py) · Python code, 11 KB

```
"""Writes the committee's table (on Lauren's blank) and the detail workbook."""
import copy
import os

import numpy as np
import openpyxl
from openpyxl.styles import Alignment, Font
from openpyxl.utils import get_column_letter

TABLE = {     # row in the blank: (measure, number format)
    12: ("no way across", "0"), 19: ("vehicle-hours waiting", "0"),
    21: ("scene share", "0.0%"), 22: ("scene median", "0.0"), 23: ("scene p90", "0.0")}
SECTION5 = [
    ("Scene to ER door: median, minutes", "ER median", "0.0"),
    ("Scene to ER door: 90th percentile, minutes", "ER p90", "0.0"),
    ("Runs a year losing over 2 min to a train, to scene (of {calls a year})", "out: runs a year losing over 2 min", "0"),
    ("Runs a year losing over 2 min to a train, to ER (of {transports a year})", "back: runs a year losing over 2 min", "0"),
    ("Runs a year losing over 10 min to a train, to scene", "out: runs a year losing over 10 min", "0.0"),
    ("Runs a year losing over 10 min to a train, to ER", "back: runs a year losing over 10 min", "0.0"),
    ("Vehicles per weekday that lose the crossing they would have used", "displaced vehicles", "#,##0"),
    ("  Extra distance for them, miles per trip", "displaced miles each", "0.0"),
    ("  Extra driving for them, minutes per trip", "displaced driving minutes each", "0.0"),
    ("  Net change in their time with gate waits, minutes per trip", "displaced net minutes each", "+0.0;-0.0;0.0"),
    ("Change in vehicle-miles per weekday, all crossing traffic, from 2040 no build", "change in vehicle-miles", "+#,##0;-#,##0;0"),
    ("County Road 29 (outside town): minutes per day shut", "gates {cr}", "0"),
    ("  Of that, minutes per day with a train standing on it", "standing {cr}", "0"),
    ("  Times per day a standing train blocks it", "trains a day standing on {cr}", "0.0"),
]
FOOT = [
    "Every figure is a long-run average from the model, today's included. Month-to-month ranges are on the next sheet.",
    "In A the Airport Rd vehicles are on the bridge. In B the Laramie Ave vehicles are on the bridge. Bridges have no gates.",
    "County Road 29 is outside town and does not count in section 2.",
]


def _style(dst, src):
    for a in ("font", "border", "fill", "alignment", "number_format", "protection"):
        setattr(dst, a, copy.copy(getattr(src, a)))


def _put(ws, row, col, v, fmt):
    c = ws.cell(row, col)
    c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    if isinstance(v, str):
        c.value = v
        c.font = Font(name="Calibri", size=10, italic=True, color="00595959")
    else:
        c.value = round(float(v), -1) if "#,##0" in fmt else float(v)      # vehicles to the nearest 10
        c.number_format = fmt


def committee_table(path, blank, results, scen, data, committee=True):
    wb = openpyxl.load_workbook(blank)
    ws = wb.active
    cols = {s["table_column"]: k for k, s in scen.items() if committee and "table_column" in s}
    if not committee:                                   # same layout, one column per other scenario
        for c in "BCDEFG":
            ws[f"{c}4"].value = None
        for i, k in enumerate([k for k, s in scen.items() if "table_column" not in s]):
            cols[get_column_letter(2 + i)] = k
        ws["A1"].value = "Harrow Crossings model: other runs, same layout as the committee table"
    cr = data.outside[0]
    n5 = len(SECTION5)
    last = ws.max_row
    for r in range(25, 25 + n5):
        for c in range(1, 8):
            if r > last:
                _style(ws.cell(r, c), ws.cell(last, c))
    names = {r: ws.cell(r, 1).value for r in range(6, 11)}
    any_res = results[next(iter(results))]
    for j, (lab, _, _) in enumerate(SECTION5):
        lab = lab.replace("{calls a year}", str(any_res["calls a year"])).replace(
            "{transports a year}", str(any_res["transports a year"]))
        ws.cell(25 + j, 1).value = lab
        ws.cell(25 + j, 1).alignment = Alignment(wrap_text=True, vertical="center")
        if len(lab) > 66:
            ws.row_dimensions[25 + j].height = 30
    for L, k in cols.items():
        c, res = openpyxl.utils.column_index_from_string(L), results[k]
        if c > 7:
            for r in range(4, 25 + n5):
                _style(ws.cell(r, c), ws.cell(r, 7))
            ws.column_dimensions[L].width = 16
        ws.cell(4, c).value = scen[k]["title"]
        for r, nm in names.items():
            st = res["status"].get(nm)
            _put(ws, r, c, {"closed": "closed"}.get(st, "no gates (bridge)") if st else res[f"gates {nm}"], "0")
            v = res.get(f"vehicles {nm}")
            _put(ws, r + 8, c, "closed" if v is None else v, "#,##0")
        for r, (m, f) in TABLE.items():
            _put(ws, r, c, res[m], f)
        for j, (_, m, f) in enumerate(SECTION5):
            m = m.replace("{cr}", cr)
            if m in res:
                v = res[m]
            elif m.startswith("displaced"):
                v = "none"
            else:
                v = "base" if k == "no_build" else "n/a"
            _put(ws, 25 + j, c, v, f)
    for j, t in enumerate(FOOT):
        c = ws.cell(26 + n5 + j, 1)
        c.value = t
        c.font = Font(name="Calibri", size=10, italic=True)
    for r in range(1, 26 + n5):                          # the blank leaves the font unset on some cells
        for c in range(1, ws.max_column + 1):
            f = copy.copy(ws.cell(r, c).font)
            if f.name is None:
                ws.cell(r, c).font = Font(name="Calibri", size=f.sz or 11, bold=f.b, color=f.color)
    ws.freeze_panes = "B5"
    ws.print_area = f"A1:{get_column_letter(max(7, *[openpyxl.utils.column_index_from_string(L) for L in cols]))}{26 + n5 + len(FOOT)}"
    ws.page_setup.orientation = "landscape"
    ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 1
    ws.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
    month_sheet(wb, results, scen, cols, data)
    wb.save(path)


def _head(ws, r, vals):
    from openpyxl.styles import PatternFill
    for i, v in enumerate(vals, 1):
        c = ws.cell(r, i, v)
        c.font = Font(bold=True, color="00FFFFFF")
        c.fill = PatternFill("solid", fgColor="003F5B73")
        c.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
    ws.row_dimensions[r].height = 45


def month_sheet(wb, results, scen, cols, data):
    """How much one four-week month, or one year of calls, can differ from the average."""
    ws = wb.create_sheet("Month to month")
    ws["A1"] = "How much a single month or year can differ from the averages on the first sheet"
    ws["A1"].font = Font(bold=True, size=12)
    ws["A2"] = ("8 in 10 simulated four-week months (or years of ambulance calls) fall in the range shown. "
                "This is luck of the draw in trains and calls only; it does not cover error in the 2040 forecast.")
    ks = [cols[c] for c in sorted(cols, key=lambda x: (len(x), x))]
    _head(ws, 4, ["Measure"] + [scen[k]["title"] for k in ks])
    rows = [(f"Gates down, {c}, minutes per day (month)", f"gates {c}", 1, "{:.0f} to {:.0f}") for c in data.town + data.outside]
    rows += [("No way across town, minutes per day (month)", "no way across", 1, "{:.0f} to {:.0f}"),
             ("Vehicle-hours waiting, average weekday (month)", "vehicle-hours waiting", 1, "{:.0f} to {:.0f}"),
             ("Share of calls reached in 8 minutes or less (year)", "_year share", 100, "{:.0f}% to {:.0f}%"),
             ("Dispatch to scene, 90th percentile, minutes (year)", "_year p90", 1, "{:.1f} to {:.1f}"),
             ("Scene to ER door, 90th percentile, minutes (year)", "_year ER p90", 1, "{:.1f} to {:.1f}")]
    for i, (lab, m, f, t) in enumerate(rows):
        ws.cell(5 + i, 1, lab)
        for j, k in enumerate(ks):
            x = results[k]["_months"].get(m)
            short = m[6:] if m.startswith("gates ") else ""
            st = results[k]["status"].get(short)

… (the rest is in the original file)
```

## harrow\_model/harrow/streets.py

[Open the file](output/harrow_model/harrow/streets.py) · Python code, 3 KB

```
"""The street network for one scenario: closures, overpass, and quickest paths."""
import networkx as nx
import numpy as np

from .inputs import FT_PER_MILE, MPH, InputError


class Streets:
    """Ways across the tracks, each with a north and a south landing node.

    At-grade: the landings are the Front St and Railroad Ave nodes.
    Overpass: the landings are the two ends of the bridge.
    """

    def __init__(self, links, closed, overpass):
        g = nx.Graph()
        self.cross = {}
        gone = set()
        if overpass:
            gone = {frozenset(p) for p in overpass["remove_links"]}
            have = {frozenset((a, b)) for a, b in zip(links.a_node, links.b_node)}
            if gone - have:
                raise InputError(f"overpass: remove_links lists links that are not in the network: "
                                 f"{[tuple(x) for x in gone - have]}")
        for r in links.itertuples():
            if isinstance(r.rail_xing, str):
                if r.rail_xing not in closed and frozenset((r.a_node, r.b_node)) not in gone:
                    self.cross[r.rail_xing] = dict(n=int(r.a_node), s=int(r.b_node), sec=r.sec,
                                                   ft=r.length_ft, gated=True)
            elif frozenset((r.a_node, r.b_node)) not in gone:
                g.add_edge(int(r.a_node), int(r.b_node), sec=r.sec, ft=r.length_ft)
        if overpass:
            self.cross[overpass["street"]] = dict(
                n=overpass["north_node"], s=overpass["south_node"], ft=overpass["length_ft"],
                sec=overpass["length_ft"] / (overpass["speed_mph"] * MPH), gated=False)
        self.g = g
        self.names = list(self.cross)
        # seconds and feet (along the quickest path) from every landing to every node on its own side
        self.sec, self.ft = {}, {}
        for x in self.cross.values():
            for node in (x["n"], x["s"]):
                if node not in self.sec:
                    self.sec[node], path = nx.single_source_dijkstra(g, node, weight="sec")
                    self.ft[node] = {k: sum(g[a][b]["ft"] for a, b in zip(p, p[1:])) for k, p in path.items()}

    def side_path(self, a, b):
        """Seconds between two nodes on the same side."""
        if a not in self.sec:
            self.sec[a] = nx.single_source_dijkstra_path_length(self.g, a, weight="sec")
        return self.sec[a].get(b, np.inf)

    def od(self, north_nodes, south_nodes):
        """Running seconds and miles for every north zone x south zone x crossing."""
        shp = (len(north_nodes), len(south_nodes), len(self.names))
        t, m = np.full(shp, np.inf), np.full(shp, np.inf)
        for k, nm in enumerate(self.names):
            x = self.cross[nm]
            for i, a in enumerate(north_nodes):
                for j, b in enumerate(south_nodes):
                    t[i, j, k] = self.sec[x["n"]][a] + x["sec"] + self.sec[x["s"]][b]
                    m[i, j, k] = (self.ft[x["n"]][a] + x["ft"] + self.ft[x["s"]][b]) / FT_PER_MILE
        return t, m
```

## harrow\_model/harrow/traffic.py

[Open the file](output/harrow_model/harrow/traffic.py) · Python code, 3 KB

```
"""Cars and trucks: who uses which crossing, and how long they sit at the gates."""
import numpy as np

STEP = 10.0          # seconds per step in the queue calculation


def route_shares(od_sec, wait, theta):
    """Share of each zone pair using each crossing (logit on running time + average gate wait)."""
    u = -theta * (od_sec + wait)
    u -= u.max(axis=2, keepdims=True)
    p = np.exp(u)
    return p / p.sum(axis=2, keepdims=True)


def shut_fraction(down, up, t0, n):
    """Fraction of each STEP, from t0, that the gates are down."""
    edges = t0 + STEP * np.arange(n + 1)
    if len(down) == 0:
        return np.zeros(n)
    cum = np.r_[0.0, np.cumsum(up - down)]
    i = np.searchsorted(down, edges, side="right")
    done = cum[i] - np.where(i > 0, np.maximum(up[np.maximum(i - 1, 0)] - edges, 0), 0)
    return np.diff(done) / STEP


def queue_hours(shut, vol_hour_dir, sat):
    """Vehicle-hours per direction held at the gates, including the time the line takes to clear.

    shut: gates-down fraction per step, starting at midnight. vol_hour_dir: 24 hourly volumes, one way.
    Vehicles arrive evenly within the hour and leave at the saturation flow while gates are up.
    """
    steps_h = int(3600 / STEP)
    arr = np.tile(np.repeat(vol_hour_dir / steps_h, steps_h), len(shut) // (24 * steps_h) + 1)[:len(shut)]
    cap = sat / steps_h * (1 - shut)
    c = np.cumsum(arr - cap)
    q = c - np.minimum(np.minimum.accumulate(c), 0.0)
    return float(q.sum() * STEP / 3600.0)


class GateWaits:
    """Average gate wait per vehicle at each crossing as volumes change."""

    def __init__(self, gates, names, gated, days, block=28):
        self.names, self.gated, self.days = names, gated, days
        n = int(86400 / STEP)
        self.blocks = []
        for b in range(0, days, block):
            m = min(block, days - b)
            self.blocks.append({k: shut_fraction(gates[k]["down"], gates[k]["up"], b * 86400.0, n * m)
                                for k in names if gated[k]})
            self.blocks[-1]["days"] = m

    def hours_per_day(self, name, vol_day, profile, sat, blocks=None):
        if not self.gated[name]:
            return 0.0
        use = self.blocks if blocks is None else self.blocks[:blocks]
        h = [2 * queue_hours(b[name], vol_day / 2 * profile, sat) for b in use]
        return sum(h) / sum(b["days"] for b in use)

    def by_block(self, name, vol_day, profile, sat):
        if not self.gated[name]:
            return np.zeros(len(self.blocks))
        return np.array([2 * queue_hours(b[name], vol_day / 2 * profile, sat) / b["days"] for b in self.blocks])


def sat_flow(tr, street, trucks):
    """Vehicles an hour that can leave the stop line: trucks count as more than one car."""
    p = trucks.get(street, 0.0)
    return tr["discharge_cars_per_hour"] / (1 + p * (tr["cars_per_truck"] - 1))


def assign(od_sec, trips, waits, profile, tr, trucks, rounds=8):
    """Iterate between route choice and gate waits until they agree."""
    names = waits.names
    w = np.zeros(len(names))
    for r in range(rounds):
        p = route_shares(od_sec, tr["drivers_allow_for_waits"] * w, tr["route_choice_per_second"])
        vol = (trips[:, :, None] * p).sum((0, 1))
        new = np.array([waits.hours_per_day(nm, v, profile, sat_flow(tr, nm, trucks), blocks=13) * 3600 / max(v, 1e-9)
                        for nm, v in zip(names, vol)])
        if r > 0 and np.abs(new - w).max() < 0.05:
            break
        w = new if r == 0 else 0.3 * w + 0.7 * new
    return p, vol, w
```

## harrow\_model/harrow/trains.py

[Open the file](output/harrow_model/harrow/trains.py) · Python code, 8 KB

```
"""Trains: when they come, which westbounds wait, and when each crossing is shut.

Distances are feet along the track. Times are seconds from midnight on day 1.
"""
import bisect

import numpy as np

from .inputs import FT_PER_MILE, MPH

DAY = 86400.0
Z90 = 1.2815515655446004            # 8 in 10 trains fall within +/- this many std devs


def _draw(rng, table, eastbound, days, gap_s, speed, rr):
    """One direction: random arrivals at CP Harrow, pushed apart to the minimum gap."""
    kinds = list(table)
    rate = np.array([table[k]["per_day"] * (table[k]["eastbound_share"] if eastbound
                                            else 1 - table[k]["eastbound_share"]) for k in kinds], float)
    total = rate.sum()
    if total <= 0:
        z = np.zeros(0)
        return dict(cp=z, v=z, length=z, kind=np.zeros(0, int), extra=z)
    n = int(days * total + 8 * np.sqrt(days * total) + 50)
    t = np.cumsum(rng.exponential(DAY / total, n))
    kind = np.searchsorted(np.cumsum(rate) / total, rng.random(n), side="right").clip(0, len(kinds) - 1)
    z_len = rng.standard_normal(n).clip(-2.5, 2.5)
    z_v = rng.standard_normal(n).clip(-2.5, 2.5)
    u = rng.random(n)
    dur = rng.random(n)
    mid = np.array([table[k]["typical_ft"] for k in kinds], float)[kind]
    lo = np.array([table[k]["low_ft"] for k in kinds], float)[kind]
    hi = np.array([table[k]["high_ft"] for k in kinds], float)[kind]
    length = np.where(z_len < 0, mid + z_len * (mid - lo) / Z90, mid + z_len * (hi - mid) / Z90)
    v = (speed[0] + speed[1] * z_v) * MPH
    a, b = rr["long_wait_minutes"]
    extra = np.where(u < rr["long_wait_share"], (a + (b - a) * dur) * 60, 0.0)
    keep = t < days * DAY
    return dict(cp=t[keep], v=v[keep], length=length[keep], kind=kind[keep], extra=extra[keep])


def make_trains(table, rr, days, seed):
    """Random trains for `days` days. Same seed, same trains: alternatives are compared like for like."""
    r1, r2 = (np.random.default_rng(s) for s in np.random.SeedSequence(seed).spawn(2))
    eb = _draw(r1, table, True, days, 0, rr["speed_eastbound_mph"], rr)
    wb = _draw(r2, table, False, days, 0, rr["speed_westbound_mph"], rr)
    gap = rr["min_gap_eastbound_min"] * 60
    t = eb["cp"].copy()
    for i in range(1, len(t)):
        if t[i] < t[i - 1] + gap:
            t[i] = t[i - 1] + gap
    eb["cp"] = t
    return eb, wb


def accel_time(dist, v, a):
    """Seconds to cover dist from a standing start, accelerating at a up to speed v."""
    dist = np.maximum(dist, 0.0)
    d1 = v * v / (2 * a)
    return np.where(dist <= d1, np.sqrt(2 * dist / a), v / a + (dist - d1) / v)


def dispatch(eb, wb, rr, wait_mp, stop_short_ft, push=True):
    """Decide which westbounds wait, where they stop and when they start again.

    A westbound waits if an eastbound has not yet cleared CP Harrow, or will reach it
    within the meet window. It gets its signal a fixed time after the eastbound's tail
    clears, unless another eastbound is due inside the window again.
    """
    cp_x = rr["cp_harrow_mp"] * FT_PER_MILE
    stop_x = wait_mp * FT_PER_MILE - stop_short_ft
    brake = rr["braking_distance_mi"] * FT_PER_MILE
    a = rr["starting_acceleration_fps2"]
    win, rel, dwell = rr["meet_window_min"] * 60, rr["signal_delay_s"], rr["shortest_stop_s"]
    gap = rr["min_gap_westbound_min"] * 60
    ecp = eb["cp"]
    eclr = eb["cp"] + eb["length"] / eb["v"]
    ecp_l, eclr_l = ecp.tolist(), np.maximum.accumulate(eclr).tolist() if len(eclr) else []
    n = len(wb["cp"])
    cp = wb["cp"].copy()
    held = np.zeros(n, bool)
    stop = np.full(n, np.nan)
    start = np.full(n, np.nan)
    last_out = -1e18
    # extra running time to CP Harrow when the waiting place is further back
    base_run = float(accel_time(100.0, 1e9, a))

    def conflict(T, window):
        """Index of the last eastbound in an unbroken chain that blocks a start at T, or -1."""
        j = bisect.bisect_right(eclr_l, T - rel)
        return j if j < len(ecp_l) and ecp_l[j] < T + window else -1

    for i in range(n):
        v = wb["v"][i]
        if push and cp[i] < last_out + gap:
            cp[i] = last_out + gap
        ta = cp[i]                                     # when it would reach CP Harrow with no stop
        run = float(accel_time(cp_x - stop_x, v, a)) - base_run
        j = conflict(ta, win)
        extra = wb["extra"][i]
        if j < 0 and extra <= 0:
            last_out = ta
            continue
        held[i] = True
        t_brake = ta - (cp_x - stop_x + brake) / v
        stop[i] = t_brake + 2 * brake / v
        go = stop[i] + dwell
        while j >= 0:
            clr = eclr_l[j]
            go = max(go, clr + rel)
            k = j + 1
            j = k if k < len(ecp_l) and ecp_l[k] < clr + max(run, 0) + win else -1
        if extra > 0:
            go += extra
            j = conflict(go, max(run, 0) + win - rel)
            while j >= 0:
                clr = eclr_l[j]
                go = max(go, clr + rel)
                k = j + 1
                j = k if k < len(ecp_l) and ecp_l[k] < clr + max(run, 0) + win else -1
        start[i] = go
        last_out = go + float(accel_time(cp_x - stop_x, v, a))
    return dict(cp=cp, v=wb["v"], length=wb["length"], kind=wb["kind"], held=held, stop=stop, start=start,
                stop_x=stop_x, brake=brake, a=a, cp_x=cp_x)


def west_time(w, x):
    """When each westbound's head end reaches track position x (array or number)."""
    v = w["v"]
    free = w["cp"] - (w["cp_x"] - x) / v
    h = w["held"]
    xb = w["stop_x"] - w["brake"]
    tb = w["cp"] - (w["cp_x"] - xb) / v
    d = v * v / (2 * w["brake"])
    y = np.clip(x - xb, 0, w["brake"])
    slow = tb + (v - np.sqrt(np.maximum(v * v - 2 * d * y, 0))) / d
    pull = w["start"] + accel_time(x - w["stop_x"], v, w["a"])
    return np.where(~h | (x <= xb), free, np.where(x <= w["stop_x"], slow, pull))


def crossing_times(eb, w, crossing, rr):
    """Gates-down periods and standing-train periods at one crossing."""
    xc, half = crossing["mp"] * FT_PER_MILE, crossing["width"] / 2
    lead, lag = rr["gates_down_before_train_s"], rr["gates_up_after_train_s"]
    cp_x = w["cp_x"]
    e_on = eb["cp"] + (cp_x - (xc + half)) / eb["v"]
    e_off = eb["cp"] + (cp_x - (xc - half) + eb["length"]) / eb["v"]
    w_on = west_time(w, xc - half)
    w_off = west_time(w, xc + half + w["length"])
    w_down = w_on - lead
    s = w["held"] & (w["stop_x"] >= xc - half) & (w["stop_x"] - w["length"] <= xc + half)
    near = xc - half - w["stop_x"]               # head end standing just short of this crossing
    if 0 < near <= rr["standing_train_holds_gates_ft"]:
        w_down = np.where(w["held"], np.minimum(w_down, w["stop"] - lead), w_down)
        s = w["held"]
    down, up = merge(np.r_[e_on, w_down] - np.r_[np.full(len(e_on), lead), np.zeros(len(w_down))],
                     np.r_[e_off, w_off] + lag)
    return dict(down=down, up=up, stand0=w["stop"][s], stand1=w["start"][s])


def merge(d, u):
    """Two trains at once is one closure: join overlapping periods."""
    if len(d) == 0:
        return d, u
    o = np.argsort(d)
    d, u = d[o], np.maximum.accumulate(u[o])
    new = np.r_[True, d[1:] > u[:-1]]
    i = np.flatnonzero(new)
    return d[i], u[np.r_[i[1:] - 1, len(u) - 1]]


def overlap_all(periods):
    """Periods when every crossing in the list is shut at the same moment."""
    d, u = periods[0]
    for d2, u2 in periods[1:]:
        outd, outu = [], []
        i = j = 0
        while i < len(d) and j < len(d2):
            a, b = max(d[i], d2[j]), min(u[i], u2[j])
            if a < b:
                outd.append(a)
                outu.append(b)
            if u[i] < u2[j]:
                i += 1
            else:
                j += 1
        d, u = np.array(outd), np.array(outu)
    return d, u


def minutes_by_day(d, u, days):
    """Minutes shut on each day, splitting periods that run past midnight."""
    out = np.zeros(days + 2)

… (the rest is in the original file)
```

## harrow\_model/README.txt

[Open the file](output/harrow_model/README.txt) · text, 4 KB

```
HARROW CROSSINGS MODEL                                        job 26-0418
=========================================================================

What it does: runs two years of trains through Harrow, works out when every
crossing is shut, and from that how long traffic waits and how long ambulances
take. It does this for today, 2040 with nothing built, and each alternative.

Needs Python 3.11 or newer with numpy, pandas, scipy, networkx and openpyxl.
Nothing to install.


RUN IT
------
Open a command prompt in this folder and type

    python run_model.py

It takes a minute or two. Results land in the results folder:

    results_table.xlsx      the committee's table, filled in. The second sheet
                            shows how much one month or year can vary.
    other_runs_table.xlsx   same layout, for every scenario that is not one of
                            the committee's six
    details.xlsx            everything: all measures, results by south zone,
                            ambulance by hour, and the match to today's data

Close the files in Excel before you run again. For a rough look in a few
seconds, use   python run_model.py --quick


TRY SOMETHING
-------------
You only ever edit scenarios.toml (Notepad is fine). Never the code.
Go to the bottom of the file, find [scenario.my_test], and change
run = false to run = true. Anything you leave out stays as in 2040 no build.
To keep several tests, copy the block and give each its own name, like
[scenario.test2] and [scenario.test2.train_changes].

 More, fewer, longer or shorter trains
    [scenario.my_test.train_changes]
    manifest = { per_day = 18, typical_ft = 9000, low_ft = 7500, high_ft = 10500 }
    per_day is both directions together. 8 in 10 trains fall between low_ft and
    high_ft. If you change typical_ft, change low_ft and high_ft with it.

 A different place for trains to wait
    wait_milepost = 429.66          the signal. Mileposts go UP to the west.
    wait_stop_short_ft = 0          how far short of it the head end stops
    The train stretches EAST from there: 10,400 ft is 1.97 miles.
    Crossings: Airport 431.500, Cedar 430.980, Main 430.660, Laramie 430.218,
    Stockyard 429.707, County Road 29 428.120.

 Crossings open or closed
    closed_crossings = ["Cedar Ave", "Main St"]        [] means all open
    overpass = "laramie"            or "airport" or "none"

 South-side ambulance post
    south_post = true

 Prefer to keep tests in their own file? Make one like this and run
 python run_model.py tests.toml
    base_file = "scenarios.toml"
    [scenario.fewer_coal]
    based_on = "no_build"
    [scenario.fewer_coal.train_changes]
    coal = { per_day = 6 }

If you mistype something the model stops and says which line or setting.


GOOD TO KNOW
------------
- Every scenario sees the same random trains and the same calls, so a
  difference between two runs comes from what you changed. Still, treat
  differences under about 1 minute of gate time, 5 vehicle-hours or half a
  point of the 8-minute share as no difference.
- Trains wait by a rule fitted to the September log. If the railroad changes
  how it runs the single track, that rule (meet_window_min) has to change too.
- Values marked (D) in scenarios.toml come from the data. "python calibrate.py"
  shows each one beside the data. Values marked "assumed" are judgment.
- python run_model.py sensitivity_tests.toml reruns the what-if-we're-wrong
  tests quoted in the note (two to five minutes).
- Streets, trips, counts, train log, gate log and dispatch records are read
  from the data folder. The dispatch file has times and places of real calls,
  so don't post the folder.


WHAT IS WHERE
-------------
scenarios.toml           the input file
sensitivity_tests.toml   the what-if-we're-wrong tests
run_model.py             the one command
calibrate.py             where the fitted values came from
harrow/trains.py         trains, waiting, gates
harrow/streets.py        street network, closures, overpasses
harrow/traffic.py        route choice and lines at the gates
harrow/ambulance.py      how crews run (A. Owens's letter)
harrow/model.py          runs one scenario and collects the measures
harrow/match.py          comparison with what was measured
harrow/report.py         writes the workbooks
```

## harrow\_model/results/details.xlsx

[Open the file](output/harrow_model/results/details.xlsx) · Excel workbook, 22 KB

**Sheet: All scenarios**

| Measure | 2026 today | 2040 no build | 2040 A Airport Rd overpass | 2040 B Laramie overpass | 2040 C hold-back signal | 2040 D south-side post | 2026 trains, 2040 traffic | 2040 train counts, every train at its 2026 length | 2026 train counts, every train at its 2040 length | 2040, westbounds wait east of County Road 29 |
|---|---|---|---|---|---|---|---|---|---|---|
| gates Airport Rd | 162.15 | 220.422 |   |   | 140.909 | 220.422 | 162.15 | 188.198 | 181.137 | 140.853 |
| standing Airport Rd | 62.1009 | 83.4064 |   |   | 0 | 83.4064 | 62.1009 | 78.2996 | 64.9548 | 0 |
| over 10 min Airport Rd | 3.3874 | 4.6415 |   |   | 0 | 4.6415 | 3.3874 | 4.1374 | 3.6401 | 0 |
| typical closure over 10 min Airport Rd | 20.753 | 21.906 |   |   | 0 | 21.906 | 20.753 | 21.2922 | 21.2475 | 0 |
| trains a day standing on Airport Rd | 3.9615 | 4.9409 |   |   | 0 | 4.9409 | 3.9615 | 4.8269 | 4.0165 | 0 |
| gates Cedar Ave | 161.443 | 220.39 |   |   | 141.151 | 220.39 | 161.443 | 187.278 | 180.994 | 140.608 |
| standing Cedar Ave | 62.0166 | 83.4064 |   |   | 0 | 83.4064 | 62.0166 | 78.1687 | 64.9548 | 0 |
| over 10 min Cedar Ave | 3.386 | 4.4698 |   |   | 0 | 4.4698 | 3.386 | 4.1415 | 3.5618 | 0 |
| typical closure over 10 min Cedar Ave | 20.7407 | 22.5984 |   |   | 0 | 22.5984 | 20.7407 | 21.1987 | 21.8099 | 0 |
| trains a day standing on Cedar Ave | 3.9533 | 4.9409 |   |   | 0 | 4.9409 | 3.9533 | 4.8159 | 4.0165 | 0 |
| gates Main St | 157.223 | 218.442 | 218.442 | 218.442 | 141.562 | 218.442 | 157.223 | 181.512 | 179.184 | 140.263 |
| standing Main St | 60.0185 | 83.4064 | 83.4064 | 83.4064 | 0 | 83.4064 | 60.0185 | 75.1079 | 64.9548 | 0 |
| over 10 min Main St | 3.2212 | 4.408 | 4.408 | 4.408 | 0 | 4.408 | 3.2212 | 3.9162 | 3.5137 | 0 |
| typical closure over 10 min Main St | 20.3915 | 22.4542 | 22.4542 | 22.4542 | 0 | 22.4542 | 20.3915 | 20.8518 | 21.5532 | 0 |
| trains a day standing on Main St | 3.8201 | 4.9409 | 4.9409 | 4.9409 | 0 | 4.9409 | 3.8201 | 4.6319 | 4.0165 | 0 |
| gates Laramie Ave | 103.802 | 199.981 |   |   | 143.104 | 199.981 | 103.802 | 119.474 | 159.651 | 139.747 |
| standing Laramie Ave | 4.4879 | 65.4933 |   |   | 0 | 65.4933 | 4.4879 | 10.3973 | 45.9052 | 0 |
| over 10 min Laramie Ave | 0.2514 | 3.4327 |   |   | 0 | 3.4327 | 0.2514 | 0.5522 | 2.4574 | 0 |
| typical closure over 10 min Laramie Ave | 19.9999 | 22.3111 |   |   | 0 | 22.3111 | 19.9999 | 20.3768 | 21.0912 | 0 |
| trains a day standing on Laramie Ave | 0.2953 | 3.8585 |   |   | 0 | 3.8585 | 0.2953 | 0.6662 | 2.8723 | 0 |
| gates Stockyard Rd | 97.7244 | 169.939 | 169.939 | 169.939 | 140.067 | 169.939 | 97.7244 | 107.94 | 129.56 | 139.601 |
| standing Stockyard Rd | 0 | 33.5735 | 33.5735 | 33.5735 | 0 | 33.5735 | 0 | 0 | 14.316 | 0 |
| over 10 min Stockyard Rd | 0 | 1.7747 | 1.7747 | 1.7747 | 0 | 1.7747 | 0 | 0 | 0.8201 | 0 |
| typical closure over 10 min Stockyard Rd | 0 | 22.3338 | 22.3338 | 22.3338 | 0 | 22.3338 | 0 | 0 | 21.519 | 0 |
| trains a day standing on Stockyard Rd | 0 | 1.9657 | 1.9657 | 1.9657 | 0 | 1.9657 | 0 | 0 | 0.9162 | 0 |
| gates County Road 29 | 97.7944 | 138.87 | 138.87 | 138.87 | 199.137 | 138.87 | 97.7944 | 107.959 | 115.894 | 135.529 |
| standing County Road 29 | 0 | 0 | 0 | 0 | 59.4924 | 0 | 0 | 0 | 0 | 0 |
| over 10 min County Road 29 | 0 | 0 | 0 | 0 | 2.6264 | 0 | 0 | 0 | 0 | 0 |
| typical closure over 10 min County Road 29 | 0 | 0 | 0 | 0 | 27.1278 | 0 | 0 | 0 | 0 | 0 |
| trains a day standing on County Road 29 | 0 | 0 | 0 | 0 | 2.636 | 0 | 0 | 0 | 0 | 0 |
| times a day nobody can cross for over 5 min | 0 | 2.0247 | 0 | 0 | 0 | 2.0247 | 0 | 0 | 0.9437 | 0 |
| no way across | 11.2435 | 72.518 | 0 | 0 | 23.7795 | 72.518 | 11.2435 | 14.2864 | 39.3091 | 23.7796 |
| trains per day | 36.0646 | 40.103 | 40.103 | 40.103 | 40.103 | 40.103 | 36.0646 | 40.103 | 36.0646 | 40.103 |
| westbounds that wait, share | 0.2201 | 0.2465 | 0.2465 | 0.2465 | 0.2432 | 0.2465 | 0.2201 | 0.2408 | 0.2231 | 0.2426 |
| average wait of those, minutes | 15.676 | 16.8807 | 16.8807 | 16.8807 | 22.4861 | 16.8807 | 15.676 | 16.2214 | 16.1721 | 26.0549 |
| vehicles Airport Rd | 2241.46 | 2947.27 | 7796.77 |   | 3094.28 | 2947.27 | 2800.73 | 2620.72 | 2958.13 | 3085.98 |
| wait Airport Rd | 61.3189 | 99.0972 | 0 |   | 11.0539 | 99.0972 | 62.1717 | 83.7932 | 70.5408 | 11.0391 |
| vehicles Cedar Ave | 2174.71 | 3021.35 |   |   | 3345.24 | 3021.35 | 2736.41 | 2402.78 | 3056.61 | 3332.66 |
| wait Cedar Ave | 60.8928 | 99.1605 |   |   | 11.0805 | 99.1605 | 61.525 | 82.5563 | 70.5701 | 10.9915 |
| vehicles Main St | 3125.49 | 4107.94 | 4647.85 | 4530.87 | 4978.31 | 4107.94 | 3674.89 | 3224.14 | 4247.54 | 4963.23 |
| wait Main St | 58.997 | 100.354 | 101.692 | 101.386 | 11.6028 | 100.354 | 59.6891 | 78.4083 | 71.1839 | 11.384 |
| vehicles Laramie Ave | 3760.86 | 2931.93 |   | 9524.46 | 2617.8 | 2931.93 | 4253.83 | 4974.41 | 2929.04 | 2609.65 |
| wait Laramie Ave | 10.5753 | 78.6708 |   | 0 | 11.3369 | 78.6708 | 10.6833 | 16.6434 | 51.0935 | 10.7835 |
| vehicles Stockyard Rd | 1697.49 | 2439.91 | 3003.78 | 1393.07 | 1412.78 | 2439.91 | 1982.54 | 2226.36 | 2257.07 | 1456.89 |
| wait Stockyard Rd | 5.6335 | 46.7841 | 47.4117 | 45.6913 | 13.2519 | 46.7841 | 5.6709 | 6.3059 | 22.4886 | 10.6224 |
| trips | 13000 | 15448.4 | 15448.4 | 15448.4 | 15448.4 | 15448.4 | 15448.4 | 15448.4 | 15448.4 | 15448.4 |
| vehicle-hours waiting | 139.888 | 374.644 | 170.851 | 145.283 | 49.2869 | 374.644 | 171.812 | 213.22 | 257.54 | 47.4488 |
| vehicle-miles | 25372.5 | 30632.3 | 34514.6 | 34892.8 | 30009.2 | 30632.3 | 30646.3 | 31117.3 | 30495.2 | 30022.7 |
| vehicle-hours driving | 774.104 | 924.873 | 975.135 | 1106.46 | 914.114 | 924.873 | 930.036 | 943.764 | 922.226 | 914.203 |
| scene share | 0.9343 | 0.8863 | 0.8729 | 0.9626 | 0.9286 | 0.9635 | 0.9343 | 0.9265 | 0.9104 | 0.932 |
| scene median | 6.0281 | 6.1223 | 6.3381 | 6.1116 | 6.0528 | 3.9438 | 6.0281 | 6.0409 | 6.0786 | 6.0495 |
| scene p90 | 7.6316 | 8.2086 | 8.3172 | 7.4539 | 7.6939 | 6.7821 | 7.6316 | 7.7026 | 7.8606 | 7.6577 |
| scene mean | 6.1875 | 6.9008 | 6.6394 | 6.1745 | 6.2082 | 4.606 | 6.1875 | 6.2261 | 6.4979 | 6.1939 |
| scene p99 | 10.3058 | 28.6342 | 12.2984 | 8.598 | 10.0149 | 12.933 | 10.3058 | 10.923 | 15.8609 | 9.8749 |
| scene share 7am-7pm | 0.9316 | 0.8822 | 0.8697 | 0.9616 | 0.9267 | 1 | 0.9316 | 0.9236 | 0.9072 | 0.9293 |
| scene share 7pm-7am | 0.9396 | 0.8942 | 0.8788 | 0.9646 | 0.9323 | 0.8942 | 0.9396 | 0.932 | 0.9163 | 0.9371 |
| ER median | 4.3244 | 4.394 | 4.6035 | 4.3955 | 4.3535 | 4.4 | 4.3244 | 4.34 | 4.3627 | 4.3506 |
| ER p90 | 5.6503 | 5.9899 | 6.3096 | 5.5723 | 5.7772 | 6.0851 | 5.6503 | 5.6918 | 5.8127 | 5.7586 |
| ER mean | 4.4195 | 4.9132 | 4.9053 | 4.4603 | 4.4918 | 5.0235 | 4.4195 | 4.4407 | 4.6349 | 4.4803 |

… (30 more rows in the original file)

**Sheet: By south zone**

| South zone | Scenario | Trips per weekday | Driving, min per trip | Gate wait, min per trip | Total, min per trip | Miles per trip |
|---|---|---|---|---|---|---|
| S1 Prairie View | 2026 today | 2060 | 3.9145 | 0.7936 | 4.7081 | 2.2046 |
| S1 Prairie View | 2040 no build | 3399 | 3.8705 | 1.5248 | 5.3953 | 2.1904 |
| S1 Prairie View | 2040 A Airport Rd overpass | 3399 | 4.1398 | 0.4688 | 4.6085 | 2.5949 |
| S1 Prairie View | 2040 B Laramie overpass | 3399 | 4.7648 | 0.7 | 5.4648 | 2.5767 |
| S1 Prairie View | 2040 C hold-back signal | 3399 | 3.8277 | 0.1898 | 4.0175 | 2.1365 |
| S1 Prairie View | 2040 D south-side post | 3399 | 3.8705 | 1.5248 | 5.3953 | 2.1904 |
| S1 Prairie View | 2026 trains, 2040 traffic | 3399 | 3.9162 | 0.8014 | 4.7176 | 2.2055 |
| S1 Prairie View | 2040 train counts, every train at its 2026 length | 3399 | 3.994 | 1.0024 | 4.9964 | 2.256 |
| S1 Prairie View | 2026 train counts, every train at its 2040 length | 3399 | 3.8603 | 1.0639 | 4.9242 | 2.1794 |
| S1 Prairie View | 2040, westbounds wait east of County Road 29 | 3399 | 3.8277 | 0.1847 | 4.0124 | 2.1376 |
| S2 South central residential | 2026 today | 3340 | 3.0968 | 0.7892 | 3.8859 | 1.6018 |
| S2 South central residential | 2040 no build | 3540.4 | 3.0508 | 1.5487 | 4.5995 | 1.5841 |
| S2 South central residential | 2040 A Airport Rd overpass | 3540.4 | 3.3327 | 0.8872 | 4.2199 | 1.8458 |
| S2 South central residential | 2040 B Laramie overpass | 3540.4 | 3.5965 | 0.7793 | 4.3758 | 1.812 |
| S2 South central residential | 2040 C hold-back signal | 3540.4 | 2.9908 | 0.1906 | 3.1814 | 1.5451 |
| S2 South central residential | 2040 D south-side post | 3540.4 | 3.0508 | 1.5487 | 4.5995 | 1.5841 |
| S2 South central residential | 2026 trains, 2040 traffic | 3540.4 | 3.0989 | 0.7966 | 3.8955 | 1.6029 |
| S2 South central residential | 2040 train counts, every train at its 2026 length | 3540.4 | 3.1805 | 0.9916 | 4.1721 | 1.6448 |
| S2 South central residential | 2026 train counts, every train at its 2040 length | 3540.4 | 3.0383 | 1.0834 | 4.1217 | 1.5759 |
| S2 South central residential | 2040, westbounds wait east of County Road 29 | 3540.4 | 2.9914 | 0.1858 | 3.1773 | 1.5457 |
| S3 Southeast residential | 2026 today | 2900 | 3.992 | 0.4614 | 4.4534 | 2.0336 |
| S3 Southeast residential | 2040 no build | 3248 | 4.0075 | 1.3896 | 5.3971 | 2.0534 |
| S3 Southeast residential | 2040 A Airport Rd overpass | 3248 | 4.2508 | 0.9599 | 5.2108 | 2.3841 |
| S3 Southeast residential | 2040 B Laramie overpass | 3248 | 4.0895 | 0.2363 | 4.3257 | 2.0156 |
| S3 Southeast residential | 2040 C hold-back signal | 3248 | 3.9305 | 0.1926 | 4.1232 | 1.9994 |
| S3 Southeast residential | 2040 D south-side post | 3248 | 4.0075 | 1.3896 | 5.3971 | 2.0534 |
| S3 Southeast residential | 2026 trains, 2040 traffic | 3248 | 3.9932 | 0.4642 | 4.4573 | 2.0341 |
| S3 Southeast residential | 2040 train counts, every train at its 2026 length | 3248 | 4.0296 | 0.5398 | 4.5694 | 2.0523 |
| S3 Southeast residential | 2026 train counts, every train at its 2040 length | 3248 | 3.9894 | 0.9408 | 4.9302 | 2.0409 |
| S3 Southeast residential | 2040, westbounds wait east of County Road 29 | 3248 | 3.9321 | 0.1842 | 4.1162 | 2.0007 |
| S4 Elementary school | 2026 today | 1450 | 3.1302 | 0.3452 | 3.4754 | 1.6088 |
| S4 Elementary school | 2040 no build | 1450 | 3.2076 | 1.3285 | 4.5361 | 1.6605 |
| S4 Elementary school | 2040 A Airport Rd overpass | 1450 | 3.6829 | 0.9944 | 4.6773 | 1.9953 |
| S4 Elementary school | 2040 B Laramie overpass | 1450 | 3.1143 | 0.1353 | 3.2496 | 1.5453 |
| S4 Elementary school | 2040 C hold-back signal | 1450 | 3.1576 | 0.1925 | 3.3501 | 1.6185 |
| S4 Elementary school | 2040 D south-side post | 1450 | 3.2076 | 1.3285 | 4.5361 | 1.6605 |
| S4 Elementary school | 2026 trains, 2040 traffic | 1450 | 3.1301 | 0.347 | 3.4771 | 1.6087 |
| S4 Elementary school | 2040 train counts, every train at its 2026 length | 1450 | 3.1306 | 0.4135 | 3.5441 | 1.6107 |
| S4 Elementary school | 2026 train counts, every train at its 2040 length | 1450 | 3.192 | 0.8846 | 4.0766 | 1.6492 |
| S4 Elementary school | 2040, westbounds wait east of County Road 29 | 1450 | 3.1594 | 0.1829 | 3.3423 | 1.6201 |
| S5 Elevator / sale barn | 2026 today | 890 | 3.4005 | 0.1982 | 3.5987 | 1.8881 |
| S5 Elevator / sale barn | 2040 no build | 979 | 3.3641 | 0.9396 | 4.3038 | 1.8849 |
| S5 Elevator / sale barn | 2040 A Airport Rd overpass | 979 | 3.3652 | 0.7617 | 4.1269 | 1.9169 |
| S5 Elevator / sale barn | 2040 B Laramie overpass | 979 | 3.5395 | 0.4596 | 3.9991 | 1.897 |
| S5 Elevator / sale barn | 2040 C hold-back signal | 979 | 3.4716 | 0.2074 | 3.6789 | 1.904 |
| S5 Elevator / sale barn | 2040 D south-side post | 979 | 3.3641 | 0.9396 | 4.3038 | 1.8849 |
| S5 Elevator / sale barn | 2026 trains, 2040 traffic | 979 | 3.3999 | 0.199 | 3.5989 | 1.888 |
| S5 Elevator / sale barn | 2040 train counts, every train at its 2026 length | 979 | 3.3814 | 0.2152 | 3.5966 | 1.8843 |
| S5 Elevator / sale barn | 2026 train counts, every train at its 2040 length | 979 | 3.3776 | 0.5386 | 3.9162 | 1.8869 |
| S5 Elevator / sale barn | 2040, westbounds wait east of County Road 29 | 979 | 3.4652 | 0.18 | 3.6452 | 1.9028 |
| S6 South highway external | 2026 today | 2360 | 3.77 | 0.8931 | 4.663 | 2.3604 |
| S6 South highway external | 2040 no build | 2832 | 3.734 | 1.5725 | 5.3065 | 2.3503 |
| S6 South highway external | 2040 A Airport Rd overpass | 2832 | 3.6005 | 0.0746 | 3.6751 | 2.3467 |
| S6 South highway external | 2040 B Laramie overpass | 2832 | 5.7187 | 0.7646 | 6.4832 | 3.2044 |
| S6 South highway external | 2040 C hold-back signal | 2832 | 3.7091 | 0.187 | 3.8961 | 2.3207 |
| S6 South highway external | 2040 D south-side post | 2832 | 3.734 | 1.5725 | 5.3065 | 2.3503 |
| S6 South highway external | 2026 trains, 2040 traffic | 2832 | 3.772 | 0.9037 | 4.6757 | 2.3613 |
| S6 South highway external | 2040 train counts, every train at its 2026 length | 2832 | 3.8319 | 1.1694 | 5.0013 | 2.3939 |
| S6 South highway external | 2026 train counts, every train at its 2040 length | 2832 | 3.7299 | 1.107 | 4.8369 | 2.3449 |

… (1 more rows in the original file)

**Sheet: Ambulance by hour**

| Hour of dispatch | 2026 today | 2040 no build | 2040 A Airport Rd overpass | 2040 B Laramie overpass | 2040 C hold-back signal | 2040 D south-side post | 2026 trains, 2040 traffic | 2040 train counts, every train at its 2026 length | 2026 train counts, every train at its 2040 length | 2040, westbounds wait east of County Road 29 |
|---|---|---|---|---|---|---|---|---|---|---|
| 00:00 | 0.9225 | 0.855 | 0.85 | 0.9487 | 0.9263 | 0.855 | 0.9225 | 0.8938 | 0.8962 | 0.9313 |
| 01:00 | 0.95 | 0.9189 | 0.8867 | 0.9567 | 0.95 | 0.9189 | 0.95 | 0.9467 | 0.9322 | 0.9567 |
| 02:00 | 0.9683 | 0.9167 | 0.91 | 0.99 | 0.96 | 0.9167 | 0.9683 | 0.9633 | 0.9267 | 0.9667 |
| 03:00 | 0.9075 | 0.855 | 0.85 | 0.9475 | 0.9075 | 0.855 | 0.9075 | 0.8925 | 0.895 | 0.905 |
| 04:00 | 0.945 | 0.8933 | 0.9 | 0.9783 | 0.9283 | 0.8933 | 0.945 | 0.9483 | 0.9267 | 0.94 |
| 05:00 | 0.945 | 0.9033 | 0.855 | 0.9417 | 0.9317 | 0.9033 | 0.945 | 0.93 | 0.93 | 0.9367 |
| 06:00 | 0.9775 | 0.91 | 0.8862 | 0.9862 | 0.9337 | 0.91 | 0.9775 | 0.9512 | 0.945 | 0.9437 |
| 07:00 | 0.934 | 0.876 | 0.8447 | 0.9427 | 0.9213 | 1 | 0.934 | 0.916 | 0.9113 | 0.924 |
| 08:00 | 0.9415 | 0.9092 | 0.8977 | 0.9785 | 0.9492 | 1 | 0.9415 | 0.9454 | 0.9223 | 0.9562 |
| 09:00 | 0.914 | 0.856 | 0.836 | 0.9504 | 0.9084 | 1 | 0.914 | 0.8996 | 0.8936 | 0.9088 |
| 10:00 | 0.9524 | 0.9062 | 0.8971 | 0.9829 | 0.95 | 1 | 0.9524 | 0.9443 | 0.9324 | 0.9529 |
| 11:00 | 0.9194 | 0.8833 | 0.8761 | 0.9544 | 0.9283 | 1 | 0.9194 | 0.9244 | 0.8944 | 0.9283 |
| 12:00 | 0.9528 | 0.8994 | 0.8883 | 0.9794 | 0.9444 | 1 | 0.9528 | 0.9422 | 0.9189 | 0.945 |
| 13:00 | 0.9329 | 0.8829 | 0.8571 | 0.9504 | 0.9225 | 1 | 0.9329 | 0.9221 | 0.9071 | 0.9254 |
| 14:00 | 0.9446 | 0.8831 | 0.8692 | 0.9715 | 0.9246 | 1 | 0.9446 | 0.9262 | 0.9177 | 0.93 |
| 15:00 | 0.9132 | 0.8721 | 0.8621 | 0.9505 | 0.9189 | 1 | 0.9132 | 0.9147 | 0.8847 | 0.9237 |
| 16:00 | 0.9308 | 0.8823 | 0.8869 | 0.9685 | 0.9208 | 1 | 0.9308 | 0.9154 | 0.9108 | 0.9262 |
| 17:00 | 0.93 | 0.8813 | 0.8833 | 0.9653 | 0.9233 | 1 | 0.93 | 0.9253 | 0.9067 | 0.9247 |
| 18:00 | 0.922 | 0.8647 | 0.8633 | 0.9593 | 0.9153 | 0.9993 | 0.922 | 0.9167 | 0.896 | 0.9167 |
| 19:00 | 0.9416 | 0.8826 | 0.8684 | 0.9616 | 0.9289 | 0.8826 | 0.9416 | 0.9326 | 0.9205 | 0.9326 |
| 20:00 | 0.918 | 0.887 | 0.87 | 0.96 | 0.916 | 0.887 | 0.918 | 0.92 | 0.89 | 0.921 |
| 21:00 | 0.9245 | 0.8918 | 0.8795 | 0.9677 | 0.9282 | 0.8918 | 0.9245 | 0.9241 | 0.9023 | 0.9295 |
| 22:00 | 0.954 | 0.923 | 0.924 | 0.979 | 0.95 | 0.923 | 0.954 | 0.955 | 0.933 | 0.956 |
| 23:00 | 0.9375 | 0.8925 | 0.845 | 0.935 | 0.9275 | 0.8925 | 0.9375 | 0.92 | 0.915 | 0.9325 |
| Share of south-side priority 1 and 2 calls reached in 8 minutes or less. Few calls in any one hour, so read the pattern, not the single cells. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Match to today**

| Group | What | Measured | Model | Difference | Note |

… (the rest is in the original file)

## harrow\_model/results/other\_runs\_table.xlsx

[Open the file](output/harrow_model/results/other_runs_table.xlsx) · Excel workbook, 9 KB

**Sheet: Results**

| Harrow Crossings model: other runs, same layout as the committee table |   |   |   |   |
|---|---|---|---|---|
| Job 26-0418. Definitions are in the Oct 6 committee notes. |   |   |   |   |
| Measure | 2026 trains, 2040 traffic | 2040 train counts, every train at its 2026 length | 2026 train counts, every train at its 2040 length | 2040, westbounds wait east of County Road 29 |
| 1. Gates down, minutes per day |   |   |   |   |
| Airport Rd | 162.15 | 188.198 | 181.137 | 140.853 |
| Cedar Ave | 161.443 | 187.278 | 180.994 | 140.608 |
| Main St | 157.223 | 181.512 | 179.184 | 140.263 |
| Laramie Ave | 103.802 | 119.474 | 159.651 | 139.747 |
| Stockyard Rd | 97.7244 | 107.94 | 129.56 | 139.601 |
| 2. No way across town |   |   |   |   |
| Minutes per day with every town crossing shut at once | 11.2435 | 14.2864 | 39.3091 | 23.7796 |
| 3. Traffic, average weekday |   |   |   |   |
| Vehicles using Airport Rd | 2800 | 2620 | 2960 | 3090 |
| Vehicles using Cedar Ave | 2740 | 2400 | 3060 | 3330 |
| Vehicles using Main St | 3670 | 3220 | 4250 | 4960 |
| Vehicles using Laramie Ave | 4250 | 4970 | 2930 | 2610 |
| Vehicles using Stockyard Rd | 1980 | 2230 | 2260 | 1460 |
| Vehicle-hours waiting at gates | 171.812 | 213.22 | 257.54 | 47.4488 |
| 4. Ambulance, south side, priority 1 and 2 |   |   |   |   |
| Dispatch to on scene: share in 8 minutes or less | 0.9343 | 0.9265 | 0.9104 | 0.932 |
| Dispatch to on scene: median, minutes | 6.0281 | 6.0409 | 6.0786 | 6.0495 |
| Dispatch to on scene: 90th percentile, minutes | 7.6316 | 7.7026 | 7.8606 | 7.6577 |
| 5. Anything else the committee asked for |   |   |   |   |
| Scene to ER door: median, minutes | 4.3244 | 4.34 | 4.3627 | 4.3506 |
| Scene to ER door: 90th percentile, minutes | 5.6503 | 5.6918 | 5.8127 | 5.7586 |
| Runs a year losing over 2 min to a train, to scene (of 325) | 12.3 | 15.01 | 20.96 | 13.67 |
| Runs a year losing over 2 min to a train, to ER (of 269) | 6.29 | 7.33 | 12.61 | 11.31 |
| Runs a year losing over 10 min to a train, to scene | 0 | 0 | 3.16 | 0 |
| Runs a year losing over 10 min to a train, to ER | 0 | 0 | 1.67 | 0 |
| Vehicles per weekday that lose the crossing they would have used | none | none | none | none |
| Extra distance for them, miles per trip | none | none | none | none |
| Extra driving for them, minutes per trip | none | none | none | none |
| Net change in their time with gate waits, minutes per trip | none | none | none | none |
| Change in vehicle-miles per weekday, all crossing traffic, from 2040 no build | 10 | 490 | -140 | -610 |
| County Road 29 (outside town): minutes per day shut | 97.7944 | 107.959 | 115.894 | 135.529 |
| Of that, minutes per day with a train standing on it | 0 | 0 | 0 | 0 |
| Times per day a standing train blocks it | 0 | 0 | 0 | 0 |
| Every figure is a long-run average from the model, today's included. Month-to-month ranges are on the next sheet. |   |   |   |   |
| In A the Airport Rd vehicles are on the bridge. In B the Laramie Ave vehicles are on the bridge. Bridges have no gates. |   |   |   |   |
| County Road 29 is outside town and does not count in section 2. |   |   |   |   |

**Sheet: Month to month**

| How much a single month or year can differ from the averages on the first sheet |   |   |   |   |
|---|---|---|---|---|
| 8 in 10 simulated four-week months (or years of ambulance calls) fall in the range shown. This is luck of the draw in trains and calls only; it does not cover error in the 2040 forecast. |   |   |   |   |
| Measure | 2026 trains, 2040 traffic | 2040 train counts, every train at its 2026 length | 2026 train counts, every train at its 2040 length | 2040, westbounds wait east of County Road 29 |
| Gates down, Airport Rd, minutes per day (month) | 147 to 176 | 174 to 202 | 164 to 196 | 137 to 146 |
| Gates down, Cedar Ave, minutes per day (month) | 146 to 175 | 174 to 202 | 164 to 196 | 136 to 145 |
| Gates down, Main St, minutes per day (month) | 141 to 171 | 169 to 196 | 163 to 194 | 136 to 145 |
| Gates down, Laramie Ave, minutes per day (month) | 98 to 109 | 113 to 127 | 149 to 172 | 135 to 144 |
| Gates down, Stockyard Rd, minutes per day (month) | 94 to 101 | 104 to 111 | 124 to 137 | 135 to 144 |
| Gates down, County Road 29, minutes per day (month) | 94 to 102 | 105 to 112 | 111 to 121 | 131 to 140 |
| No way across town, minutes per day (month) | 9 to 13 | 13 to 16 | 35 to 44 | 22 to 26 |
| Vehicle-hours waiting, average weekday (month) | 132 to 212 | 166 to 264 | 199 to 312 | 45 to 50 |
| Share of calls reached in 8 minutes or less (year) | 92% to 95% | 91% to 94% | 90% to 93% | 91% to 95% |
| Dispatch to scene, 90th percentile, minutes (year) | 7.5 to 7.8 | 7.5 to 7.9 | 7.6 to 8.1 | 7.5 to 7.8 |
| Scene to ER door, 90th percentile, minutes (year) | 5.5 to 5.7 | 5.6 to 5.8 | 5.7 to 6.0 | 5.6 to 5.9 |

## harrow\_model/results/results\_table.xlsx

[Open the file](output/harrow_model/results/results_table.xlsx) · Excel workbook, 10 KB

**Sheet: Results**

| Harrow Crossings model: results table for the steering committee |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-0418. Definitions are in the Oct 6 committee notes. |   |   |   |   |   |   |
| Measure | 2026 today | 2040 no build | 2040 A Airport Rd overpass | 2040 B Laramie overpass | 2040 C hold-back signal | 2040 D south-side post |
| 1. Gates down, minutes per day |   |   |   |   |   |   |
| Airport Rd | 162.15 | 220.422 | no gates (bridge) | closed | 140.909 | 220.422 |
| Cedar Ave | 161.443 | 220.39 | closed | closed | 141.151 | 220.39 |
| Main St | 157.223 | 218.442 | 218.442 | 218.442 | 141.562 | 218.442 |
| Laramie Ave | 103.802 | 199.981 | closed | no gates (bridge) | 143.104 | 199.981 |
| Stockyard Rd | 97.7244 | 169.939 | 169.939 | 169.939 | 140.067 | 169.939 |
| 2. No way across town |   |   |   |   |   |   |
| Minutes per day with every town crossing shut at once | 11.2435 | 72.518 | 0 | 0 | 23.7795 | 72.518 |
| 3. Traffic, average weekday |   |   |   |   |   |   |
| Vehicles using Airport Rd | 2240 | 2950 | 7800 | closed | 3090 | 2950 |
| Vehicles using Cedar Ave | 2170 | 3020 | closed | closed | 3350 | 3020 |
| Vehicles using Main St | 3130 | 4110 | 4650 | 4530 | 4980 | 4110 |
| Vehicles using Laramie Ave | 3760 | 2930 | closed | 9520 | 2620 | 2930 |
| Vehicles using Stockyard Rd | 1700 | 2440 | 3000 | 1390 | 1410 | 2440 |
| Vehicle-hours waiting at gates | 139.888 | 374.644 | 170.851 | 145.283 | 49.2869 | 374.644 |
| 4. Ambulance, south side, priority 1 and 2 |   |   |   |   |   |   |
| Dispatch to on scene: share in 8 minutes or less | 0.9343 | 0.8863 | 0.8729 | 0.9626 | 0.9286 | 0.9635 |
| Dispatch to on scene: median, minutes | 6.0281 | 6.1223 | 6.3381 | 6.1116 | 6.0528 | 3.9438 |
| Dispatch to on scene: 90th percentile, minutes | 7.6316 | 8.2086 | 8.3172 | 7.4539 | 7.6939 | 6.7821 |
| 5. Anything else the committee asked for |   |   |   |   |   |   |
| Scene to ER door: median, minutes | 4.3244 | 4.394 | 4.6035 | 4.3955 | 4.3535 | 4.4 |
| Scene to ER door: 90th percentile, minutes | 5.6503 | 5.9899 | 6.3096 | 5.5723 | 5.7772 | 6.0851 |
| Runs a year losing over 2 min to a train, to scene (of 325) | 12.3 | 29.48 | 25.27 | 0 | 14.88 | 9.8 |
| Runs a year losing over 2 min to a train, to ER (of 269) | 6.29 | 17.9 | 17.7 | 0 | 12.14 | 19.47 |
| Runs a year losing over 10 min to a train, to scene | 0 | 7.57 | 0.14 | 0 | 0 | 2.48 |
| Runs a year losing over 10 min to a train, to ER | 0 | 4.09 | 0.32 | 0 | 0 | 5.14 |
| Vehicles per weekday that lose the crossing they would have used | none | none | 5950 | 5970 | none | none |
| Extra distance for them, miles per trip | none | none | 0.3877 | 0.6246 | none | none |
| Extra driving for them, minutes per trip | none | none | 0.2371 | 1.4925 | none | none |
| Net change in their time with gate waits, minutes per trip | none | none | -0.5125 | 0.6137 | none | none |
| Change in vehicle-miles per weekday, all crossing traffic, from 2040 no build | n/a | base | 3880 | 4260 | -620 | 0 |
| County Road 29 (outside town): minutes per day shut | 97.7944 | 138.87 | 138.87 | 138.87 | 199.137 | 138.87 |
| Of that, minutes per day with a train standing on it | 0 | 0 | 0 | 0 | 59.4924 | 0 |
| Times per day a standing train blocks it | 0 | 0 | 0 | 0 | 2.636 | 0 |
| Every figure is a long-run average from the model, today's included. Month-to-month ranges are on the next sheet. |   |   |   |   |   |   |
| In A the Airport Rd vehicles are on the bridge. In B the Laramie Ave vehicles are on the bridge. Bridges have no gates. |   |   |   |   |   |   |
| County Road 29 is outside town and does not count in section 2. |   |   |   |   |   |   |

**Sheet: Month to month**

| How much a single month or year can differ from the averages on the first sheet |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 8 in 10 simulated four-week months (or years of ambulance calls) fall in the range shown. This is luck of the draw in trains and calls only; it does not cover error in the 2040 forecast. |   |   |   |   |   |   |
| Measure | 2026 today | 2040 no build | 2040 A Airport Rd overpass | 2040 B Laramie overpass | 2040 C hold-back signal | 2040 D south-side post |
| Gates down, Airport Rd, minutes per day (month) | 147 to 176 | 206 to 235 | no gates | closed | 137 to 146 | 206 to 235 |
| Gates down, Cedar Ave, minutes per day (month) | 146 to 175 | 206 to 235 | closed | closed | 137 to 146 | 206 to 235 |
| Gates down, Main St, minutes per day (month) | 141 to 171 | 204 to 233 | 204 to 233 | 204 to 233 | 137 to 146 | 204 to 233 |
| Gates down, Laramie Ave, minutes per day (month) | 98 to 109 | 189 to 214 | closed | no gates | 138 to 148 | 189 to 214 |
| Gates down, Stockyard Rd, minutes per day (month) | 94 to 101 | 160 to 181 | 160 to 181 | 160 to 181 | 136 to 145 | 160 to 181 |
| Gates down, County Road 29, minutes per day (month) | 94 to 102 | 135 to 143 | 135 to 143 | 135 to 143 | 185 to 216 | 135 to 143 |
| No way across town, minutes per day (month) | 9 to 13 | 63 to 82 | 0 to 0 | 0 to 0 | 22 to 26 | 63 to 82 |
| Vehicle-hours waiting, average weekday (month) | 108 to 172 | 300 to 459 | 136 to 210 | 116 to 180 | 46 to 52 | 300 to 459 |
| Share of calls reached in 8 minutes or less (year) | 92% to 95% | 87% to 91% | 85% to 89% | 95% to 97% | 91% to 94% | 95% to 98% |
| Dispatch to scene, 90th percentile, minutes (year) | 7.5 to 7.8 | 7.9 to 8.6 | 8.0 to 8.7 | 7.3 to 7.6 | 7.5 to 7.9 | 6.6 to 6.9 |
| Scene to ER door, 90th percentile, minutes (year) | 5.5 to 5.7 | 5.8 to 6.2 | 6.1 to 6.6 | 5.5 to 5.7 | 5.6 to 5.9 | 5.8 to 6.4 |

## harrow\_model/results\_sensitivity\_tests/details.xlsx

[Open the file](output/harrow_model/results_sensitivity_tests/details.xlsx) · Excel workbook, 51 KB

**Sheet: All scenarios**

| Measure | 2040 no build | 2040 A Airport Rd overpass | 2040 B Laramie overpass | 2040 C hold-back signal | 2040 D south-side post | No build: trains 10% shorter than forecast | A: trains 10% shorter than forecast | B: trains 10% shorter than forecast | C: trains 10% shorter than forecast | D: trains 10% shorter than forecast | No build: trains 10% longer than forecast | A: trains 10% longer than forecast | B: trains 10% longer than forecast | C: trains 10% longer than forecast | D: trains 10% longer than forecast |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| gates Airport Rd | 219.49 |   |   | 141.779 | 219.49 | 208.011 |   |   | 130.169 | 208.011 | 231.031 |   |   | 153.384 | 231.031 |
| standing Airport Rd | 81.7695 |   |   | 0 | 81.7695 | 80.247 |   |   | 0 | 80.247 | 83.5051 |   |   | 0 | 83.5051 |
| over 10 min Airport Rd | 4.5055 |   |   | 0 | 4.5055 | 4.3324 |   |   | 0 | 4.3324 | 4.6566 |   |   | 0 | 4.6566 |
| typical closure over 10 min Airport Rd | 21.6776 |   |   | 0 | 21.6776 | 21.4988 |   |   | 0 | 21.4988 | 21.9337 |   |   | 0 | 21.9337 |
| trains a day standing on Airport Rd | 4.8022 |   |   | 0 | 4.8022 | 4.772 |   |   | 0 | 4.772 | 4.8269 |   |   | 0 | 4.8269 |
| gates Cedar Ave | 219.45 |   |   | 141.989 | 219.45 | 207.754 |   |   | 130.384 | 207.754 | 231.122 |   |   | 153.573 | 231.122 |
| standing Cedar Ave | 81.7695 |   |   | 0 | 81.7695 | 80.247 |   |   | 0 | 80.247 | 83.5051 |   |   | 0 | 83.5051 |
| over 10 min Cedar Ave | 4.3764 |   |   | 0 | 4.3764 | 4.2363 |   |   | 0 | 4.2363 | 4.4835 |   |   | 0 | 4.4835 |
| typical closure over 10 min Cedar Ave | 22.292 |   |   | 0 | 22.292 | 21.917 |   |   | 0 | 21.917 | 22.707 |   |   | 0 | 22.707 |
| trains a day standing on Cedar Ave | 4.8022 |   |   | 0 | 4.8022 | 4.772 |   |   | 0 | 4.772 | 4.8269 |   |   | 0 | 4.8269 |
| gates Main St | 217.535 | 217.535 | 217.535 | 142.363 | 217.535 | 205.453 | 205.453 | 205.453 | 130.757 | 205.453 | 229.465 | 229.465 | 229.465 | 153.942 | 229.465 |
| standing Main St | 81.7695 | 81.7695 | 81.7695 | 0 | 81.7695 | 80.247 | 80.247 | 80.247 | 0 | 80.247 | 83.5051 | 83.5051 | 83.5051 | 0 | 83.5051 |
| over 10 min Main St | 4.272 | 4.272 | 4.272 | 0 | 4.272 | 4.1703 | 4.1703 | 4.1703 | 0 | 4.1703 | 4.3819 | 4.3819 | 4.3819 | 0 | 4.3819 |
| typical closure over 10 min Main St | 22.1855 | 22.1855 | 22.1855 | 0 | 22.1855 | 21.6101 | 21.6101 | 21.6101 | 0 | 21.6101 | 22.7222 | 22.7222 | 22.7222 | 0 | 22.7222 |
| trains a day standing on Main St | 4.8022 | 4.8022 | 4.8022 | 0 | 4.8022 | 4.772 | 4.772 | 4.772 | 0 | 4.772 | 4.8269 | 4.8269 | 4.8269 | 0 | 4.8269 |
| gates Laramie Ave | 199.698 |   |   | 143.794 | 199.698 | 169.697 |   |   | 132.234 | 169.697 | 225.597 |   |   | 155.327 | 225.597 |
| standing Laramie Ave | 64.501 |   |   | 0 | 64.501 | 42.9784 |   |   | 0 | 42.9784 | 83.5051 |   |   | 0 | 83.5051 |
| over 10 min Laramie Ave | 3.2692 |   |   | 0 | 3.2692 | 2.239 |   |   | 0 | 2.239 | 4.2885 |   |   | 0 | 4.2885 |
| typical closure over 10 min Laramie Ave | 22.5563 |   |   | 0 | 22.5563 | 22.0866 |   |   | 0 | 22.0866 | 22.3984 |   |   | 0 | 22.3984 |
| trains a day standing on Laramie Ave | 3.6951 |   |   | 0 | 3.6951 | 2.5302 |   |   | 0 | 2.5302 | 4.8269 |   |   | 0 | 4.8269 |
| gates Stockyard Rd | 170.364 | 170.364 | 170.364 | 140.748 | 170.364 | 146.243 | 146.243 | 146.243 | 129.224 | 146.243 | 187.941 | 187.941 | 187.941 | 152.238 | 187.941 |
| standing Stockyard Rd | 33.3858 | 33.3858 | 33.3858 | 0 | 33.3858 | 18.6239 | 18.6239 | 18.6239 | 0 | 18.6239 | 41.0493 | 41.0493 | 41.0493 | 0 | 41.0493 |
| over 10 min Stockyard Rd | 1.7363 | 1.7363 | 1.7363 | 0.0055 | 1.7363 | 1.0412 | 1.0412 | 1.0412 | 0 | 1.0412 | 2.1401 | 2.1401 | 2.1401 | 0.0522 | 2.1401 |
| typical closure over 10 min Stockyard Rd | 22.3932 | 22.3932 | 22.3932 | 10.0377 | 22.3932 | 21.4264 | 21.4264 | 21.4264 | 0 | 21.4264 | 23.1293 | 23.1293 | 23.1293 | 10.2392 | 23.1293 |
| trains a day standing on Stockyard Rd | 1.9451 | 1.9451 | 1.9451 | 0 | 1.9451 | 1.1841 | 1.1841 | 1.1841 | 0 | 1.1841 | 2.3516 | 2.3516 | 2.3516 | 0 | 2.3516 |
| gates County Road 29 | 139.944 | 139.944 | 139.944 | 198.128 | 139.944 | 128.627 | 128.627 | 128.627 | 182.29 | 128.627 | 151.231 | 151.231 | 151.231 | 222.153 | 151.231 |
| standing County Road 29 | 0 | 0 | 0 | 57.7288 | 0 | 0 | 0 | 0 | 51.9741 | 0 | 0 | 0 | 0 | 72.5198 | 0 |
| over 10 min County Road 29 | 0 | 0 | 0 | 2.5027 | 0 | 0 | 0 | 0 | 2.2995 | 0 | 0.0027 | 0.0027 | 0.0027 | 3.0302 | 0.0027 |
| typical closure over 10 min County Road 29 | 0 | 0 | 0 | 27.1031 | 0 | 0 | 0 | 0 | 26.2249 | 0 | 10.6248 | 10.6248 | 10.6248 | 27.3652 | 10.6248 |
| trains a day standing on County Road 29 | 0 | 0 | 0 | 2.5082 | 0 | 0 | 0 | 0 | 2.3187 | 0 | 0 | 0 | 0 | 3.0577 | 0 |
| times a day nobody can cross for over 5 min | 1.9973 | 0 | 0 | 0 | 1.9973 | 1.2198 | 0 | 0 | 0 | 1.2198 | 2.5192 | 0 | 0 | 0.0027 | 2.5192 |
| no way across | 72.3739 | 0 | 0 | 24.2895 | 72.3739 | 50.516 | 0 | 0 | 16.7615 | 50.516 | 89.7257 | 0 | 0 | 34.7809 | 89.7257 |
| trains per day | 40.2555 | 40.2555 | 40.2555 | 40.2555 | 40.2555 | 40.2555 | 40.2555 | 40.2555 | 40.2555 | 40.2555 | 40.2555 | 40.2555 | 40.2555 | 40.2555 | 40.2555 |
| westbounds that wait, share | 0.238 | 0.238 | 0.238 | 0.2343 | 0.238 | 0.2365 | 0.2365 | 0.2365 | 0.2332 | 0.2365 | 0.2392 | 0.2392 | 0.2392 | 0.2351 | 0.2392 |
| average wait of those, minutes | 17.0409 | 17.0409 | 17.0409 | 22.6733 | 17.0409 | 16.8298 | 16.8298 | 16.8298 | 22.2262 | 16.8298 | 17.3132 | 17.3132 | 17.3132 | 23.0306 | 17.3132 |
| vehicles Airport Rd | 2948.34 | 7846.74 |   | 3094.56 | 2948.34 | 2834.26 | 7448.23 |   | 3092.89 | 2834.26 | 3018.58 | 8164.7 |   | 3095.74 | 3018.58 |
| wait Airport Rd | 99.4275 | 0 |   | 11.1396 | 99.4275 | 93.7745 | 0 |   | 9.3426 | 93.7745 | 105.085 | 0 |   | 13.105 | 105.085 |
| vehicles Cedar Ave | 3033.2 |   |   | 3344.28 | 3033.2 | 2810.89 |   |   | 3341.44 | 2810.89 | 3180.54 |   |   | 3349.03 | 3180.54 |
| wait Cedar Ave | 99.5219 |   |   | 11.1654 | 99.5219 | 93.3805 |   |   | 9.3565 | 93.3805 | 105.459 |   |   | 13.1122 | 105.459 |
| vehicles Main St | 4124.72 | 4578.35 | 4443.59 | 4979.14 | 4124.72 | 3707.1 | 4606.98 | 4738.34 | 4982.56 | 3707.1 | 4366.82 | 4449.83 | 4136.43 | 4973.82 | 4366.82 |
| wait Main St | 100.745 | 102.01 | 101.597 | 11.687 | 100.745 | 93.5216 | 95.4831 | 95.8282 | 9.8072 | 93.5216 | 107.79 | 108.067 | 107.021 | 13.7422 | 107.79 |
| vehicles Laramie Ave | 2841.81 |   | 9607.99 | 2617.6 | 2841.81 | 3559.69 |   | 8893.83 | 2612.45 | 3559.69 | 2341.39 |   | 10133 | 2623.64 | 2341.39 |
| wait Laramie Ave | 79.7893 |   | 0 | 11.4302 | 79.7893 | 55.1565 |   | 0 | 9.6238 | 55.1565 | 99.2207 |   | 0 | 13.3863 | 99.2207 |
| vehicles Stockyard Rd | 2500.34 | 3023.31 | 1396.82 | 1412.82 | 2500.34 | 2536.47 | 3393.19 | 1816.23 | 1419.06 | 2536.47 | 2541.07 | 2833.87 | 1178.96 | 1406.18 | 2541.07 |
| wait Stockyard Rd | 45.5329 | 46.1095 | 44.4185 | 13.2682 | 45.5329 | 27.3376 | 27.8939 | 26.8947 | 11.1264 | 27.3376 | 57.1216 | 57.5286 | 55.4014 | 15.5871 | 57.1216 |
| trips | 15448.4 | 15448.4 | 15448.4 | 15448.4 | 15448.4 | 15448.4 | 15448.4 | 15448.4 | 15448.4 | 15448.4 | 15448.4 | 15448.4 | 15448.4 | 15448.4 | 15448.4 |
| vehicle-hours waiting | 375.321 | 168.456 | 142.639 | 49.6303 | 375.321 | 316.844 | 148.483 | 139.698 | 41.6544 | 316.844 | 416.885 | 178.863 | 141.112 | 58.298 | 416.885 |
| vehicle-miles | 30655.7 | 34595.2 | 34958.4 | 30009.2 | 30655.7 | 30875.7 | 34428.8 | 34936.1 | 30010.1 | 30875.7 | 30589.4 | 34852 | 35098.4 | 30008.3 | 30589.4 |
| vehicle-hours driving | 925.116 | 976.849 | 1108.56 | 914.11 | 925.116 | 932.224 | 973.815 | 1103.11 | 914.1 | 932.224 | 922.393 | 982.347 | 1115.6 | 914.129 | 922.393 |
| scene share | 0.8854 | 0.8755 | 0.9636 | 0.9276 | 0.9617 | 0.9011 | 0.8876 | 0.9636 | 0.9347 | 0.9667 | 0.8726 | 0.8652 | 0.9636 | 0.9199 | 0.9575 |
| scene median | 6.1336 | 6.3513 | 6.1157 | 6.0662 | 3.9282 | 6.1059 | 6.3291 | 6.1157 | 6.0529 | 3.9282 | 6.1591 | 6.367 | 6.1157 | 6.0782 | 3.9282 |
| scene p90 | 8.265 | 8.3179 | 7.4461 | 7.6913 | 6.7831 | 7.9843 | 8.1385 | 7.4461 | 7.6201 | 6.7329 | 8.5401 | 8.4692 | 7.4461 | 7.7637 | 6.819 |
| scene mean | 6.8745 | 6.6389 | 6.1731 | 6.2106 | 4.5962 | 6.5852 | 6.5714 | 6.1731 | 6.1792 | 4.4998 | 7.0576 | 6.686 | 6.1731 | 6.2444 | 4.6441 |
| scene p99 | 27.0045 | 12.277 | 8.6592 | 10.0171 | 12.8982 | 19.4836 | 11.6841 | 8.6592 | 9.6949 | 10.798 | 30.7029 | 12.5056 | 8.6592 | 10.3209 | 14.919 |
| scene share 7am-7pm | 0.8835 | 0.8731 | 0.9619 | 0.9268 | 1 | 0.8999 | 0.8845 | 0.9619 | 0.9332 | 1 | 0.8705 | 0.8624 | 0.9619 | 0.9186 | 1 |
| scene share 7pm-7am | 0.8889 | 0.8802 | 0.9668 | 0.9293 | 0.8889 | 0.9034 | 0.8934 | 0.9668 | 0.9375 | 0.9034 | 0.8766 | 0.8704 | 0.9668 | 0.9225 | 0.8766 |
| ER median | 4.3857 | 4.596 | 4.3919 | 4.338 | 4.4033 | 4.3612 | 4.5828 | 4.3919 | 4.3286 | 4.3756 | 4.4084 | 4.6075 | 4.3919 | 4.3518 | 4.4242 |
| ER p90 | 5.9408 | 6.2578 | 5.5626 | 5.7437 | 6.0241 | 5.8131 | 6.1219 | 5.5626 | 5.682 | 5.8558 | 6.1169 | 6.3779 | 5.5626 | 5.8025 | 6.2305 |
| ER mean | 4.8877 | 4.8794 | 4.4556 | 4.4795 | 4.9634 | 4.6762 | 4.807 | 4.4556 | 4.4508 | 4.7208 | 5.0541 | 4.9387 | 4.4556 | 4.5138 | 5.1389 |

… (30 more rows and more columns in the original file)

**Sheet: By south zone**

| South zone | Scenario | Trips per weekday | Driving, min per trip | Gate wait, min per trip | Total, min per trip | Miles per trip |
|---|---|---|---|---|---|---|
| S1 Prairie View | 2040 no build | 3399 | 3.8695 | 1.5275 | 5.3971 | 2.1911 |
| S1 Prairie View | 2040 A Airport Rd overpass | 3399 | 4.146 | 0.4596 | 4.6056 | 2.6004 |
| S1 Prairie View | 2040 B Laramie overpass | 3399 | 4.7763 | 0.6877 | 5.464 | 2.583 |
| S1 Prairie View | 2040 C hold-back signal | 3399 | 3.8277 | 0.1911 | 4.0188 | 2.1365 |
| S1 Prairie View | 2040 D south-side post | 3399 | 3.8695 | 1.5275 | 5.3971 | 2.1911 |
| S1 Prairie View | No build: trains 10% shorter than forecast | 3399 | 3.9133 | 1.3441 | 5.2575 | 2.2179 |
| S1 Prairie View | A: trains 10% shorter than forecast | 3399 | 4.1194 | 0.4325 | 4.5519 | 2.5814 |
| S1 Prairie View | B: trains 10% shorter than forecast | 3399 | 4.7479 | 0.6786 | 5.4264 | 2.5809 |
| S1 Prairie View | C: trains 10% shorter than forecast | 3399 | 3.8276 | 0.1603 | 3.9879 | 2.1366 |
| S1 Prairie View | D: trains 10% shorter than forecast | 3399 | 3.9133 | 1.3441 | 5.2575 | 2.2179 |
| S1 Prairie View | No build: trains 10% longer than forecast | 3399 | 3.8491 | 1.6636 | 5.5128 | 2.1798 |
| S1 Prairie View | A: trains 10% longer than forecast | 3399 | 4.1749 | 0.4642 | 4.6391 | 2.6216 |
| S1 Prairie View | B: trains 10% longer than forecast | 3399 | 4.813 | 0.6781 | 5.4911 | 2.596 |
| S1 Prairie View | C: trains 10% longer than forecast | 3399 | 3.8278 | 0.2246 | 4.0524 | 2.1364 |
| S1 Prairie View | D: trains 10% longer than forecast | 3399 | 3.8491 | 1.6636 | 5.5128 | 2.1798 |
| S1 Prairie View | No build: 36 trains a day, not 40 (same mix and lengths) | 3399 | 3.8475 | 1.0657 | 4.9132 | 2.1681 |
| S1 Prairie View | A: 36 trains a day, not 40 (same mix and lengths) | 3399 | 4.0198 | 0.4457 | 4.4655 | 2.4873 |
| S1 Prairie View | B: 36 trains a day, not 40 (same mix and lengths) | 3399 | 4.5459 | 0.677 | 5.2229 | 2.4617 |
| S1 Prairie View | C: 36 trains a day, not 40 (same mix and lengths) | 3399 | 3.8277 | 0.1699 | 3.9976 | 2.1368 |
| S1 Prairie View | D: 36 trains a day, not 40 (same mix and lengths) | 3399 | 3.8475 | 1.0657 | 4.9132 | 2.1681 |
| S1 Prairie View | No build: 44 trains a day, not 40 (same mix and lengths) | 3399 | 3.8954 | 1.7935 | 5.6889 | 2.2106 |
| S1 Prairie View | A: 44 trains a day, not 40 (same mix and lengths) | 3399 | 4.2206 | 0.4323 | 4.653 | 2.6616 |
| S1 Prairie View | B: 44 trains a day, not 40 (same mix and lengths) | 3399 | 4.9064 | 0.6328 | 5.5392 | 2.6496 |
| S1 Prairie View | C: 44 trains a day, not 40 (same mix and lengths) | 3399 | 3.8278 | 0.2105 | 4.0383 | 2.1365 |
| S1 Prairie View | D: 44 trains a day, not 40 (same mix and lengths) | 3399 | 3.8954 | 1.7935 | 5.6889 | 2.2106 |
| S1 Prairie View | No build: drivers ignore gate waits when choosing a street | 3399 | 3.8273 | 1.5992 | 5.4265 | 2.1371 |
| S1 Prairie View | A: drivers ignore gate waits when choosing a street | 3399 | 3.8402 | 1.1865 | 5.0266 | 2.2581 |
| S1 Prairie View | B: drivers ignore gate waits when choosing a street | 3399 | 4.1743 | 1.7312 | 5.9055 | 2.2566 |
| S1 Prairie View | C: drivers ignore gate waits when choosing a street | 3399 | 3.8273 | 0.1912 | 4.0185 | 2.1371 |
| S1 Prairie View | D: drivers ignore gate waits when choosing a street | 3399 | 3.8273 | 1.5992 | 5.4265 | 2.1371 |
| S1 Prairie View | No build: the line at the gates clears 15% slower | 3399 | 3.8716 | 1.5482 | 5.4198 | 2.1926 |
| S1 Prairie View | A: the line at the gates clears 15% slower | 3399 | 4.1555 | 0.4568 | 4.6123 | 2.6084 |
| S1 Prairie View | B: the line at the gates clears 15% slower | 3399 | 4.7928 | 0.6827 | 5.4755 | 2.592 |
| S1 Prairie View | C: the line at the gates clears 15% slower | 3399 | 3.8278 | 0.1938 | 4.0216 | 2.1366 |
| S1 Prairie View | D: the line at the gates clears 15% slower | 3399 | 3.8716 | 1.5482 | 5.4198 | 2.1926 |
| S1 Prairie View | No build: waiting trains pull away 25% slower | 3399 | 3.8751 | 1.5796 | 5.4548 | 2.1946 |
| S1 Prairie View | A: waiting trains pull away 25% slower | 3399 | 4.1598 | 0.4547 | 4.6145 | 2.6122 |
| S1 Prairie View | B: waiting trains pull away 25% slower | 3399 | 4.8016 | 0.6797 | 5.4813 | 2.5968 |
| S1 Prairie View | C: waiting trains pull away 25% slower | 3399 | 3.8278 | 0.1959 | 4.0237 | 2.1362 |
| S1 Prairie View | D: waiting trains pull away 25% slower | 3399 | 3.8751 | 1.5796 | 5.4548 | 2.1946 |
| S1 Prairie View | No build: no unusually long waits | 3399 | 3.8558 | 1.2739 | 5.1297 | 2.178 |
| S1 Prairie View | A: no unusually long waits | 3399 | 4.0761 | 0.4622 | 4.5383 | 2.5398 |
| S1 Prairie View | B: no unusually long waits | 3399 | 4.652 | 0.7008 | 5.3528 | 2.5186 |
| S1 Prairie View | C: no unusually long waits | 3399 | 3.8277 | 0.191 | 4.0187 | 2.1366 |
| S1 Prairie View | D: no unusually long waits | 3399 | 3.8558 | 1.2739 | 5.1297 | 2.178 |
| S1 Prairie View | No build: a train standing just short of a crossing keeps its gates down | 3399 | 3.8695 | 1.5275 | 5.3971 | 2.1911 |
| S1 Prairie View | A: a train standing just short of a crossing keeps its gates down | 3399 | 4.146 | 0.4596 | 4.6056 | 2.6004 |
| S1 Prairie View | B: a train standing just short of a crossing keeps its gates down | 3399 | 4.7763 | 0.6877 | 5.464 | 2.583 |
| S1 Prairie View | C: a train standing just short of a crossing keeps its gates down | 3399 | 3.8455 | 0.2001 | 4.0456 | 2.117 |
| S1 Prairie View | D: a train standing just short of a crossing keeps its gates down | 3399 | 3.8695 | 1.5275 | 5.3971 | 2.1911 |
| S2 South central residential | 2040 no build | 3540.4 | 3.0498 | 1.5531 | 4.6029 | 1.5842 |
| S2 South central residential | 2040 A Airport Rd overpass | 3540.4 | 3.3428 | 0.8781 | 4.2208 | 1.8528 |
| S2 South central residential | 2040 B Laramie overpass | 3540.4 | 3.6091 | 0.7675 | 4.3766 | 1.8181 |
| S2 South central residential | 2040 C hold-back signal | 3540.4 | 2.9908 | 0.192 | 3.1828 | 1.5451 |
| S2 South central residential | 2040 D south-side post | 3540.4 | 3.0498 | 1.5531 | 4.6029 | 1.5842 |
| S2 South central residential | No build: trains 10% shorter than forecast | 3540.4 | 3.0965 | 1.3632 | 4.4596 | 1.6074 |
| S2 South central residential | A: trains 10% shorter than forecast | 3540.4 | 3.31 | 0.8188 | 4.1289 | 1.8304 |
| S2 South central residential | B: trains 10% shorter than forecast | 3540.4 | 3.571 | 0.7643 | 4.3353 | 1.804 |
| S2 South central residential | C: trains 10% shorter than forecast | 3540.4 | 2.9906 | 0.1611 | 3.1517 | 1.545 |

… (241 more rows in the original file)

**Sheet: Ambulance by hour**


… (the rest is in the original file)

## harrow\_model/results\_sensitivity\_tests/other\_runs\_table.xlsx

[Open the file](output/harrow_model/results_sensitivity_tests/other_runs_table.xlsx) · Excel workbook, 21 KB

**Sheet: Results**

| Harrow Crossings model: other runs, same layout as the committee table |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-0418. Definitions are in the Oct 6 committee notes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | No build: trains 10% shorter than forecast | A: trains 10% shorter than forecast | B: trains 10% shorter than forecast | C: trains 10% shorter than forecast | D: trains 10% shorter than forecast | No build: trains 10% longer than forecast | A: trains 10% longer than forecast | B: trains 10% longer than forecast | C: trains 10% longer than forecast | D: trains 10% longer than forecast | No build: 36 trains a day, not 40 (same mix and lengths) | A: 36 trains a day, not 40 (same mix and lengths) | B: 36 trains a day, not 40 (same mix and lengths) | C: 36 trains a day, not 40 (same mix and lengths) | D: 36 trains a day, not 40 (same mix and lengths) |
| 1. Gates down, minutes per day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Airport Rd | 208.011 | no gates (bridge) | closed | 130.169 | 208.011 | 231.031 | no gates (bridge) | closed | 153.384 | 231.031 | 187.112 | no gates (bridge) | closed | 127.106 | 187.112 |
| Cedar Ave | 207.754 | closed | closed | 130.384 | 207.754 | 231.122 | closed | closed | 153.573 | 231.122 | 187.055 | closed | closed | 127.249 | 187.055 |
| Main St | 205.453 | 205.453 | 205.453 | 130.757 | 205.453 | 229.465 | 229.465 | 229.465 | 153.942 | 229.465 | 185.485 | 185.485 | 185.485 | 127.531 | 185.485 |
| Laramie Ave | 169.697 | closed | no gates (bridge) | 132.234 | 169.697 | 225.597 | closed | no gates (bridge) | 155.327 | 225.597 | 172.944 | closed | no gates (bridge) | 128.708 | 172.944 |
| Stockyard Rd | 146.243 | 146.243 | 146.243 | 129.224 | 146.243 | 187.941 | 187.941 | 187.941 | 152.238 | 187.941 | 149.114 | 149.114 | 149.114 | 126.278 | 149.114 |
| 2. No way across town |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Minutes per day with every town crossing shut at once | 50.516 | 0 | 0 | 16.7615 | 50.516 | 89.7257 | 0 | 0 | 34.7809 | 89.7257 | 58.7761 | 0 | 0 | 21.6565 | 58.7761 |
| 3. Traffic, average weekday |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Vehicles using Airport Rd | 2830 | 7450 | closed | 3090 | 2830 | 3020 | 8160 | closed | 3100 | 3020 | 3000 | 6710 | closed | 3090 | 3000 |
| Vehicles using Cedar Ave | 2810 | closed | closed | 3340 | 2810 | 3180 | closed | closed | 3350 | 3180 | 3140 | closed | closed | 3340 | 3140 |
| Vehicles using Main St | 3710 | 4610 | 4740 | 4980 | 3710 | 4370 | 4450 | 4140 | 4970 | 4370 | 4410 | 5870 | 6320 | 4980 | 4410 |
| Vehicles using Laramie Ave | 3560 | closed | 8890 | 2610 | 3560 | 2340 | closed | 10130 | 2620 | 2340 | 2780 | closed | 7580 | 2620 | 2780 |
| Vehicles using Stockyard Rd | 2540 | 3390 | 1820 | 1420 | 2540 | 2540 | 2830 | 1180 | 1410 | 2540 | 2110 | 2870 | 1560 | 1420 | 2110 |
| Vehicle-hours waiting at gates | 316.844 | 148.483 | 139.698 | 41.6544 | 316.844 | 416.885 | 178.863 | 141.112 | 58.298 | 416.885 | 263.267 | 143.295 | 141.18 | 44.0575 | 263.267 |
| 4. Ambulance, south side, priority 1 and 2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dispatch to on scene: share in 8 minutes or less | 0.9011 | 0.8876 | 0.9636 | 0.9347 | 0.9667 | 0.8726 | 0.8652 | 0.9636 | 0.9199 | 0.9575 | 0.9019 | 0.888 | 0.9636 | 0.9343 | 0.9659 |
| Dispatch to on scene: median, minutes | 6.1059 | 6.3291 | 6.1157 | 6.0529 | 3.9282 | 6.1591 | 6.367 | 6.1157 | 6.0782 | 3.9282 | 6.1001 | 6.3184 | 6.1157 | 6.0495 | 3.9282 |
| Dispatch to on scene: 90th percentile, minutes | 7.9843 | 8.1385 | 7.4461 | 7.6201 | 6.7329 | 8.5401 | 8.4692 | 7.4461 | 7.7637 | 6.819 | 7.9743 | 8.1346 | 7.4461 | 7.6179 | 6.7319 |
| 5. Anything else the committee asked for |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Scene to ER door: median, minutes | 4.3612 | 4.5828 | 4.3919 | 4.3286 | 4.3756 | 4.4084 | 4.6075 | 4.3919 | 4.3518 | 4.4242 | 4.3708 | 4.5834 | 4.3919 | 4.3429 | 4.3784 |
| Scene to ER door: 90th percentile, minutes | 5.8131 | 6.1219 | 5.5626 | 5.682 | 5.8558 | 6.1169 | 6.3779 | 5.5626 | 5.8025 | 6.2305 | 5.8611 | 6.1546 | 5.5626 | 5.707 | 5.8876 |
| Runs a year losing over 2 min to a train, to scene (of 325) | 24.64 | 20.94 | 0 | 12.26 | 8.68 | 34.9 | 28.8 | 0 | 17.9 | 11.86 | 24.48 | 20.88 | 0 | 13.08 | 8.84 |
| Runs a year losing over 2 min to a train, to ER (of 269) | 13.08 | 12.34 | 0 | 9.34 | 14.52 | 20.9 | 19.7 | 0 | 14.16 | 23.08 | 15.16 | 14.44 | 0 | 10.66 | 15.86 |
| Runs a year losing over 10 min to a train, to scene | 3.96 | 0.18 | 0 | 0 | 1.38 | 9.12 | 0.36 | 0 | 0 | 2.96 | 5.7 | 0.18 | 0 | 0 | 2.26 |
| Runs a year losing over 10 min to a train, to ER | 2 | 0.22 | 0 | 0 | 2.32 | 5.06 | 0.52 | 0 | 0.02 | 5.88 | 3.2 | 0.24 | 0 | 0 | 3.68 |
| Vehicles per weekday that lose the crossing they would have used | none | 5880 | 5980 | none | none | none | 5880 | 5980 | none | none | none | 5880 | 5980 | none | none |
| Extra distance for them, miles per trip | none | 0.3858 | 0.6221 | none | none | none | 0.4145 | 0.6474 | none | none | none | 0.2798 | 0.5006 | none | none |
| Extra driving for them, minutes per trip | none | 0.2398 | 1.4731 | none | none | none | 0.2692 | 1.5432 | none | none | none | 0.1068 | 1.249 | none | none |
| Net change in their time with gate waits, minutes per trip | none | -0.6108 | 0.5724 | none | none | none | -0.4704 | 0.6358 | none | none | none | -0.7711 | 0.3272 | none | none |
| Change in vehicle-miles per weekday, all crossing traffic, from 2040 no build | 220 | 3770 | 4280 | -650 | 220 | -70 | 4200 | 4440 | -650 | -70 | -280 | 2460 | 3070 | -640 | -280 |
| County Road 29 (outside town): minutes per day shut | 128.627 | 128.627 | 128.627 | 182.29 | 128.627 | 151.231 | 151.231 | 151.231 | 222.153 | 151.231 | 125.355 | 125.355 | 125.355 | 171.037 | 125.355 |
| Of that, minutes per day with a train standing on it | 0 | 0 | 0 | 51.9741 | 0 | 0 | 0 | 0 | 72.5198 | 0 | 0 | 0 | 0 | 44.5462 | 0 |
| Times per day a standing train blocks it | 0 | 0 | 0 | 2.3187 | 0 | 0 | 0 | 0 | 3.0577 | 0 | 0 | 0 | 0 | 2.0852 | 0 |
| Every figure is a long-run average from the model, today's included. Month-to-month ranges are on the next sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| In A the Airport Rd vehicles are on the bridge. In B the Laramie Ave vehicles are on the bridge. Bridges have no gates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| County Road 29 is outside town and does not count in section 2. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Month to month**

| How much a single month or year can differ from the averages on the first sheet |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 8 in 10 simulated four-week months (or years of ambulance calls) fall in the range shown. This is luck of the draw in trains and calls only; it does not cover error in the 2040 forecast. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measure | No build: trains 10% shorter than forecast | A: trains 10% shorter than forecast | B: trains 10% shorter than forecast | C: trains 10% shorter than forecast | D: trains 10% shorter than forecast | No build: trains 10% longer than forecast | A: trains 10% longer than forecast | B: trains 10% longer than forecast | C: trains 10% longer than forecast | D: trains 10% longer than forecast | No build: 36 trains a day, not 40 (same mix and lengths) | A: 36 trains a day, not 40 (same mix and lengths) | B: 36 trains a day, not 40 (same mix and lengths) | C: 36 trains a day, not 40 (same mix and lengths) | D: 36 trains a day, not 40 (same mix and lengths) |
| Gates down, Airport Rd, minutes per day (month) | 190 to 226 | no gates | closed | 125 to 135 | 190 to 226 | 212 to 250 | no gates | closed | 147 to 159 | 212 to 250 | 171 to 199 | no gates | closed | 119 to 134 | 171 to 199 |
| Gates down, Cedar Ave, minutes per day (month) | 190 to 226 | closed | closed | 125 to 135 | 190 to 226 | 212 to 250 | closed | closed | 147 to 159 | 212 to 250 | 171 to 199 | closed | closed | 120 to 134 | 171 to 199 |
| Gates down, Main St, minutes per day (month) | 188 to 223 | 188 to 223 | 188 to 223 | 125 to 135 | 188 to 223 | 210 to 248 | 210 to 248 | 210 to 248 | 147 to 160 | 210 to 248 | 169 to 198 | 169 to 198 | 169 to 198 | 120 to 134 | 169 to 198 |
| Gates down, Laramie Ave, minutes per day (month) | 157 to 180 | closed | no gates | 126 to 137 | 157 to 180 | 207 to 243 | closed | no gates | 148 to 161 | 207 to 243 | 159 to 185 | closed | no gates | 121 to 135 | 159 to 185 |
| Gates down, Stockyard Rd, minutes per day (month) | 137 to 152 | 137 to 152 | 137 to 152 | 124 to 134 | 137 to 152 | 174 to 198 | 174 to 198 | 174 to 198 | 146 to 158 | 174 to 198 | 138 to 158 | 138 to 158 | 138 to 158 | 119 to 132 | 138 to 158 |
| Gates down, County Road 29, minutes per day (month) | 123 to 134 | 123 to 134 | 123 to 134 | 166 to 195 | 123 to 134 | 144 to 157 | 144 to 157 | 144 to 157 | 206 to 241 | 144 to 157 | 118 to 132 | 118 to 132 | 118 to 132 | 157 to 181 | 118 to 132 |
| No way across town, minutes per day (month) | 44 to 56 | 0 to 0 | 0 to 0 | 16 to 18 | 44 to 56 | 80 to 100 | 0 to 0 | 0 to 0 | 33 to 37 | 80 to 100 | 50 to 67 | 0 to 0 | 0 to 0 | 20 to 23 | 50 to 67 |
| Vehicle-hours waiting, average weekday (month) | 268 to 396 | 125 to 183 | 118 to 172 | 40 to 44 | 268 to 396 | 351 to 519 | 149 to 225 | 118 to 177 | 56 to 61 | 351 to 519 | 213 to 326 | 115 to 181 | 113 to 177 | 41 to 47 | 213 to 326 |
| Share of calls reached in 8 minutes or less (year) | 88% to 92% | 86% to 90% | 95% to 97% | 91% to 95% | 96% to 98% | 85% to 90% | 85% to 89% | 95% to 97% | 90% to 94% | 94% to 97% | 88% to 93% | 87% to 91% | 95% to 97% | 92% to 95% | 95% to 98% |
| Dispatch to scene, 90th percentile, minutes (year) | 7.7 to 8.4 | 7.9 to 8.3 | 7.3 to 7.5 | 7.5 to 7.8 | 6.5 to 6.9 | 8.1 to 9.0 | 8.2 to 8.7 | 7.3 to 7.5 | 7.6 to 8.0 | 6.6 to 7.0 | 7.7 to 8.3 | 7.9 to 8.4 | 7.3 to 7.5 | 7.5 to 7.7 | 6.5 to 6.9 |
| Scene to ER door, 90th percentile, minutes (year) | 5.6 to 6.0 | 6.0 to 6.2 | 5.5 to 5.6 | 5.5 to 5.8 | 5.7 to 6.1 | 5.9 to 6.6 | 6.2 to 6.6 | 5.5 to 5.6 | 5.6 to 6.0 | 5.9 to 6.6 | 5.7 to 6.1 | 6.0 to 6.4 | 5.5 to 5.6 | 5.6 to 5.8 | 5.7 to 6.1 |

… (more columns in the original file)

## harrow\_model/results\_sensitivity\_tests/results\_table.xlsx

[Open the file](output/harrow_model/results_sensitivity_tests/results_table.xlsx) · Excel workbook, 10 KB

**Sheet: Results**

| Harrow Crossings model: results table for the steering committee |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-0418. Definitions are in the Oct 6 committee notes. |   |   |   |   |   |   |
| Measure | 2026 today | 2040 no build | 2040 A Airport Rd overpass | 2040 B Laramie overpass | 2040 C hold-back signal | 2040 D south-side post |
| 1. Gates down, minutes per day |   |   |   |   |   |   |
| Airport Rd |   | 219.49 | no gates (bridge) | closed | 141.779 | 219.49 |
| Cedar Ave |   | 219.45 | closed | closed | 141.989 | 219.45 |
| Main St |   | 217.535 | 217.535 | 217.535 | 142.363 | 217.535 |
| Laramie Ave |   | 199.698 | closed | no gates (bridge) | 143.794 | 199.698 |
| Stockyard Rd |   | 170.364 | 170.364 | 170.364 | 140.748 | 170.364 |
| 2. No way across town |   |   |   |   |   |   |
| Minutes per day with every town crossing shut at once |   | 72.3739 | 0 | 0 | 24.2895 | 72.3739 |
| 3. Traffic, average weekday |   |   |   |   |   |   |
| Vehicles using Airport Rd |   | 2950 | 7850 | closed | 3090 | 2950 |
| Vehicles using Cedar Ave |   | 3030 | closed | closed | 3340 | 3030 |
| Vehicles using Main St |   | 4120 | 4580 | 4440 | 4980 | 4120 |
| Vehicles using Laramie Ave |   | 2840 | closed | 9610 | 2620 | 2840 |
| Vehicles using Stockyard Rd |   | 2500 | 3020 | 1400 | 1410 | 2500 |
| Vehicle-hours waiting at gates |   | 375.321 | 168.456 | 142.639 | 49.6303 | 375.321 |
| 4. Ambulance, south side, priority 1 and 2 |   |   |   |   |   |   |
| Dispatch to on scene: share in 8 minutes or less |   | 0.8854 | 0.8755 | 0.9636 | 0.9276 | 0.9617 |
| Dispatch to on scene: median, minutes |   | 6.1336 | 6.3513 | 6.1157 | 6.0662 | 3.9282 |
| Dispatch to on scene: 90th percentile, minutes |   | 8.265 | 8.3179 | 7.4461 | 7.6913 | 6.7831 |
| 5. Anything else the committee asked for |   |   |   |   |   |   |
| Scene to ER door: median, minutes |   | 4.3857 | 4.596 | 4.3919 | 4.338 | 4.4033 |
| Scene to ER door: 90th percentile, minutes |   | 5.9408 | 6.2578 | 5.5626 | 5.7437 | 6.0241 |
| Runs a year losing over 2 min to a train, to scene (of 325) |   | 30.3 | 25.36 | 0 | 15.34 | 10.46 |
| Runs a year losing over 2 min to a train, to ER (of 269) |   | 17.06 | 16.58 | 0 | 11.76 | 19.42 |
| Runs a year losing over 10 min to a train, to scene |   | 7.16 | 0.24 | 0 | 0 | 2.48 |
| Runs a year losing over 10 min to a train, to ER |   | 3.7 | 0.38 | 0 | 0 | 4.4 |
| Vehicles per weekday that lose the crossing they would have used |   | none | 5880 | 5980 | none | none |
| Extra distance for them, miles per trip |   | none | 0.3962 | 0.6303 | none | none |
| Extra driving for them, minutes per trip |   | none | 0.2476 | 1.5031 | none | none |
| Net change in their time with gate waits, minutes per trip |   | none | -0.5291 | 0.6059 | none | none |
| Change in vehicle-miles per weekday, all crossing traffic, from 2040 no build |   | base | 3940 | 4300 | -650 | 0 |
| County Road 29 (outside town): minutes per day shut |   | 139.944 | 139.944 | 139.944 | 198.128 | 139.944 |
| Of that, minutes per day with a train standing on it |   | 0 | 0 | 0 | 57.7288 | 0 |
| Times per day a standing train blocks it |   | 0 | 0 | 0 | 2.5082 | 0 |
| Every figure is a long-run average from the model, today's included. Month-to-month ranges are on the next sheet. |   |   |   |   |   |   |
| In A the Airport Rd vehicles are on the bridge. In B the Laramie Ave vehicles are on the bridge. Bridges have no gates. |   |   |   |   |   |   |
| County Road 29 is outside town and does not count in section 2. |   |   |   |   |   |   |

**Sheet: Month to month**

| How much a single month or year can differ from the averages on the first sheet |   |   |   |   |   |
|---|---|---|---|---|---|
| 8 in 10 simulated four-week months (or years of ambulance calls) fall in the range shown. This is luck of the draw in trains and calls only; it does not cover error in the 2040 forecast. |   |   |   |   |   |
| Measure | 2040 no build | 2040 A Airport Rd overpass | 2040 B Laramie overpass | 2040 C hold-back signal | 2040 D south-side post |
| Gates down, Airport Rd, minutes per day (month) | 201 to 238 | no gates | closed | 136 to 147 | 201 to 238 |
| Gates down, Cedar Ave, minutes per day (month) | 201 to 237 | closed | closed | 136 to 147 | 201 to 237 |
| Gates down, Main St, minutes per day (month) | 199 to 235 | 199 to 235 | 199 to 235 | 136 to 147 | 199 to 235 |
| Gates down, Laramie Ave, minutes per day (month) | 188 to 212 | closed | no gates | 137 to 149 | 188 to 212 |
| Gates down, Stockyard Rd, minutes per day (month) | 160 to 178 | 160 to 178 | 160 to 178 | 135 to 146 | 160 to 178 |
| Gates down, County Road 29, minutes per day (month) | 134 to 145 | 134 to 145 | 134 to 145 | 182 to 212 | 134 to 145 |
| No way across town, minutes per day (month) | 65 to 79 | 0 to 0 | 0 to 0 | 23 to 26 | 65 to 79 |
| Vehicle-hours waiting, average weekday (month) | 315 to 459 | 144 to 211 | 121 to 176 | 47 to 52 | 315 to 459 |
| Share of calls reached in 8 minutes or less (year) | 86% to 90% | 86% to 90% | 95% to 97% | 91% to 94% | 95% to 97% |
| Dispatch to scene, 90th percentile, minutes (year) | 7.9 to 8.6 | 8.0 to 8.6 | 7.3 to 7.5 | 7.5 to 7.9 | 6.6 to 6.9 |
| Scene to ER door, 90th percentile, minutes (year) | 5.7 to 6.2 | 6.1 to 6.4 | 5.5 to 5.6 | 5.6 to 5.9 | 5.8 to 6.4 |

## harrow\_model/run\_model.py

[Open the file](output/harrow_model/run_model.py) · Python code, 4 KB

```
"""Harrow Crossings model. Run with:   python run_model.py

Optional:   python run_model.py my_file.toml      use a different input file
            python run_model.py --quick           fewer days, for a first look
"""
import argparse
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from harrow import inputs, match, model, report          # noqa: E402


def main():
    ap = argparse.ArgumentParser(description="Harrow Crossings model")
    ap.add_argument("file", nargs="?", default=os.path.join(HERE, "scenarios.toml"), help="input file")
    ap.add_argument("--quick", action="store_true", help="112 days and 20 repeats instead of the full run")
    a = ap.parse_args()
    t0 = time.time()
    d = os.path.join(HERE, "data")
    cfg = inputs.load_settings(a.file)
    if a.quick:
        cfg["run"].update(days=112, repeats=20)
    if int(cfg["run"]["days"]) < 28 or int(cfg["run"]["repeats"]) < 1:
        raise inputs.InputError("[run]: days must be at least 28 and repeats at least 1.")
    cross = inputs.load_crossings(d)
    scen = inputs.resolve_scenarios(cfg, cross)
    nodes, links = inputs.load_network(d)
    calls = inputs.load_calls(d)
    data = model.Data(cross, nodes, links, inputs.load_trips(d), calls)

    name = os.path.splitext(os.path.basename(a.file))[0]
    out = os.path.join(HERE, "results" if name == "scenarios" else f"results_{name}")
    os.makedirs(out, exist_ok=True)
    files = [os.path.join(out, "results_table.xlsx"), os.path.join(out, "details.xlsx"),
             os.path.join(out, "other_runs_table.xlsx")]
    for f in files:                       # find out now, not at the end, if Excel has the file open
        if os.path.exists(f):
            try:
                open(f, "r+b").close()
            except PermissionError:
                raise inputs.InputError(f"{f} is open in Excel. Close it and run again.")

    print(f"{len(scen)} scenarios, {cfg['run']['days']} days each")
    results, ref = {}, {}
    if "no_build" in cfg["scenario"] and "no_build" not in scen:      # still needed to measure extra driving against
        only = {**cfg, "scenario": {k: {**v, "run": k == "no_build"} for k, v in cfg["scenario"].items()}}
        nb = inputs.resolve_scenarios(only, cross)["no_build"]
        ref["own"] = model.run_scenario(nb, data, cfg)["_own"]
    order = sorted(scen, key=lambda k: k != "no_build")          # no_build first: others are compared with it
    for k in order:
        s = scen[k]
        r = model.run_scenario(s, data, cfg, ref.get("own"))
        if k == "no_build":
            ref["own"] = r["_own"]
        results[k] = r
        print(f"  {s['title'][:52]:52s} no way across {r['no way across']:5.1f} min/day | waiting {r['vehicle-hours waiting']:4.0f} veh-h"
              f" | in 8 min {100 * r['scene share']:.1f}% | to ER 90th pct {r['ER p90']:.1f} min")
    results = {k: results[k] for k in scen}

    rows = None
    if "today" in scen:
        log = inputs.load_train_log(d)
        rep = model.replay_log(scen["today"], data, log)
        rows = match.match(results["today"], data, cfg, inputs.load_gate_log(d), log, calls, rep)
    blank = os.path.join(d, "results_table_blank.xlsx")
    has = [k for k in scen if "table_column" in scen[k]]
    if has:
        report.committee_table(files[0], blank, results, scen, data)
    if len(has) < len(scen):
        report.committee_table(files[2], blank, results, scen, data, committee=False)
    report.details(files[1], results, scen, rows)
    print(f"Done in {time.time() - t0:.0f} seconds. Open:")
    for f, use in zip(files, (bool(has), True, len(has) < len(scen))):
        if use:
            print("  ", f)
    return results, scen, rows


if __name__ == "__main__":
    try:
        main()
    except inputs.InputError as e:
        sys.exit(f"\nSTOPPED. {e}\n")
```

## harrow\_model/scenarios.toml

[Open the file](output/harrow_model/scenarios.toml) · TOML file, 10 KB

```
# ============================================================================
#  HARROW CROSSINGS MODEL: INPUT FILE                         job 26-0418
#
#  This is the only file you need to change. Open it in Notepad.
#  Anything after a # is a note and is ignored.
#  Save it, then run:   python run_model.py
#
#  To try something new, go to the bottom, copy the "my_test" block, give it
#  a new name and change what you want. The README has worked examples.
# ============================================================================

[run]
days    = 728     # simulated days per scenario (728 = 26 four-week months). 112 is fine for a quick look.
repeats = 100     # how many different days each ambulance call is tried on
seed    = 418     # same seed = same random trains in every scenario, so differences are real ones


# ----------------------------------------------------------------------------
#  HOW THE RAILROAD WORKS.  (L) = from Hudson's letter, (D) = fitted to the data.
# ----------------------------------------------------------------------------
[railroad]
cp_harrow_mp               = 431.62   # (L) where the single track starts
east_detector_mp           = 427.50
west_detector_mp           = 432.378
braking_distance_mi        = 0.8      # (L) a westbound that must wait starts braking this far out
starting_acceleration_fps2 = 0.148    # (D) pulling away from a stop, from speeds at detector 432.378
speed_eastbound_mph        = [35.1, 1.9]   # (D) average and spread
speed_westbound_mph        = [37.9, 2.1]   # (D)
meet_window_min            = 17.0     # (D) a westbound waits if an eastbound is due at CP Harrow within this time
signal_delay_s             = 47       # (D) from the eastbound's tail clearing to the westbound starting
shortest_stop_s            = 25       # (D)
min_gap_eastbound_min      = 14.0     # (D) closest spacing of trains running the same way
min_gap_westbound_min      = 12.0     # (D)
long_wait_share            = 0.016    # (D) 8 of 508 westbounds sat longer (crew hours, car trouble)
long_wait_minutes          = [20, 45] # (D) how much longer
gates_down_before_train_s  = 28.0     # (D) gate monitors at Main and Laramie
gates_up_after_train_s     = 9.1      # (D)
standing_train_holds_gates_ft = 0     # assumed: gates go back up when a train stops SHORT of a crossing.
                                      # 300 = a train standing within 300 ft of a crossing keeps its gates down.


# ----------------------------------------------------------------------------
#  TRAFFIC
# ----------------------------------------------------------------------------
[traffic]
drivers_allow_for_waits = 1.0         # 1 = people know the usual gate wait at each crossing and choose with it in mind (D)
                                      # 0 = they go by street travel time alone
route_choice_per_second = 0.0262      # (D) fitted to the plate survey. Higher = drivers stick to the quickest way.
discharge_cars_per_hour = 1800        # assumed: cars an hour leaving the line once the gates are up, per lane
cars_per_truck          = 2.0         # assumed: one truck takes the room of two cars


# ----------------------------------------------------------------------------
#  AMBULANCE.  Rules are in Owens's letter. Times are fitted to NORTH-side calls only (no train in the way).
# ----------------------------------------------------------------------------
[ambulance]
hospital_node      = 116
post_node          = 182
post_hours         = [7, 19]          # 7 a.m. to 7 p.m.
overpass_worth_s   = 60               # take an overpass from the start if it costs less than this
turn_around_s      = 15               # assumed: time to turn the truck around
pace_out_lights    = 0.96             # (D) travel time compared with the street network, priority 1 and 2
pace_back_lights   = 1.00             # (D)
pace_out_priority3 = 1.25             # (D)
pace_back_priority3 = 1.32            # (D)
pace_spread        = 0.10             # (D)
arrive_scene_s     = 44               # (D) fixed time to pull up at the address
arrive_scene_sd_s  = 14               # (D)
arrive_er_s        = 30               # (D) fixed time to pull up at the ER
arrive_er_sd_s     = 3
turnout_min_s      = 10               # (D) dispatch to wheels rolling
turnout_typical_s  = 95               # (D)
turnout_spread     = 0.335            # (D)
response_goal_min  = 8                # committee measure


# ----------------------------------------------------------------------------
#  TRAINS.  per_day counts both directions together.
#  8 in 10 trains of the type are between low_ft and high_ft long.
#  eastbound_share = 0.5 means split evenly (coal: loaded east, empty west).
# ----------------------------------------------------------------------------
[trains.2026]     # counts from the letter, lengths measured from the train log
coal       = { per_day = 20, typical_ft = 6900,  low_ft = 6780,  high_ft = 7020,  eastbound_share = 0.5 }
manifest   = { per_day = 10, typical_ft = 6450,  low_ft = 4730,  high_ft = 8020,  eastbound_share = 0.5 }
grain      = { per_day = 4,  typical_ft = 6570,  low_ft = 6370,  high_ft = 6820,  eastbound_share = 0.5 }
intermodal = { per_day = 2,  typical_ft = 6780,  low_ft = 6180,  high_ft = 7660,  eastbound_share = 0.5 }

[trains.2040]     # Hudson's letter, September 30, 2026
coal       = { per_day = 12, typical_ft = 7300,  low_ft = 7170,  high_ft = 7430,  eastbound_share = 0.5 }
manifest   = { per_day = 14, typical_ft = 10400, low_ft = 8700,  high_ft = 12100, eastbound_share = 0.5 }
grain      = { per_day = 6,  typical_ft = 7200,  low_ft = 7000,  high_ft = 7400,  eastbound_share = 0.5 }
intermodal = { per_day = 8,  typical_ft = 11500, low_ft = 10000, high_ft = 13000, eastbound_share = 0.5 }


# ----------------------------------------------------------------------------
#  OVERPASSES (sheet set 3).  Node numbers are in data/harrow_network.xlsx.
# ----------------------------------------------------------------------------
[overpass.airport]
street       = "Airport Rd"
north_node   = 133
south_node   = 177
length_ft    = 3800
speed_mph    = 45
remove_links = [[133, 151], [151, 160], [160, 177]]

[overpass.laramie]
street       = "Laramie Ave"
north_node   = 149
south_node   = 175
length_ft    = 2200
speed_mph    = 30
remove_links = [[149, 158], [158, 167], [167, 175]]


# ============================================================================
#  SCENARIOS
#  based_on = "name" copies that scenario, then your lines change it.
#  table_column puts the result in the committee's table (B to G).
# ============================================================================
[scenario.today]
title              = "2026 today"
table_column       = "B"
trains             = "2026"
grow_trips         = false
wait_milepost      = 431.62      # signal where westbounds wait
wait_stop_short_ft = 100         # head end stops this far short of it
closed_crossings   = []
overpass           = "none"
south_post         = false

[scenario.no_build]
title        = "2040 no build"
table_column = "C"
based_on     = "today"
trains       = "2040"
grow_trips   = true

[scenario.A]
title            = "2040 A Airport Rd overpass"
table_column     = "D"
based_on         = "no_build"
overpass         = "airport"
closed_crossings = ["Cedar Ave", "Laramie Ave"]

[scenario.B]
title            = "2040 B Laramie overpass"
table_column     = "E"
based_on         = "no_build"
overpass         = "laramie"
closed_crossings = ["Airport Rd", "Cedar Ave"]

[scenario.C]
title              = "2040 C hold-back signal"
table_column       = "F"
based_on           = "no_build"
wait_milepost      = 429.66
wait_stop_short_ft = 0

[scenario.D]
title        = "2040 D south-side post"
table_column = "G"
based_on     = "no_build"
south_post   = true


# ---- Three runs that answer the "only four more trains" question ---------------
[scenario.more_traffic_only]
title      = "2026 trains, 2040 traffic"

… (the rest is in the original file)
```

## harrow\_model/sensitivity\_tests.toml

[Open the file](output/harrow_model/sensitivity_tests.toml) · TOML file, 13 KB

```
# Sensitivity tests: how much do the answers move if an assumption is off?
#   python run_model.py sensitivity_tests.toml        (about 3 minutes)
# Everything comes from scenarios.toml except what is listed here.
base_file = "scenarios.toml"

[run]
days    = 364
repeats = 50

[scenario.no_build]
run = true
[scenario.A]
run = true
[scenario.B]
run = true
[scenario.C]
run = true
[scenario.D]
run = true

# ---- trains 10% shorter than forecast
[scenario.short_no_build]
title = "No build: trains 10% shorter than forecast"
based_on = "no_build"
[scenario.short_no_build.train_changes]
coal = { per_day = 12, typical_ft = 6570, low_ft = 6453, high_ft = 6687 }
manifest = { per_day = 14, typical_ft = 9360, low_ft = 7830, high_ft = 10890 }
grain = { per_day = 6, typical_ft = 6480, low_ft = 6300, high_ft = 6660 }
intermodal = { per_day = 8, typical_ft = 10350, low_ft = 9000, high_ft = 11700 }
[scenario.short_A]
title = "A: trains 10% shorter than forecast"
based_on = "A"
[scenario.short_A.train_changes]
coal = { per_day = 12, typical_ft = 6570, low_ft = 6453, high_ft = 6687 }
manifest = { per_day = 14, typical_ft = 9360, low_ft = 7830, high_ft = 10890 }
grain = { per_day = 6, typical_ft = 6480, low_ft = 6300, high_ft = 6660 }
intermodal = { per_day = 8, typical_ft = 10350, low_ft = 9000, high_ft = 11700 }
[scenario.short_B]
title = "B: trains 10% shorter than forecast"
based_on = "B"
[scenario.short_B.train_changes]
coal = { per_day = 12, typical_ft = 6570, low_ft = 6453, high_ft = 6687 }
manifest = { per_day = 14, typical_ft = 9360, low_ft = 7830, high_ft = 10890 }
grain = { per_day = 6, typical_ft = 6480, low_ft = 6300, high_ft = 6660 }
intermodal = { per_day = 8, typical_ft = 10350, low_ft = 9000, high_ft = 11700 }
[scenario.short_C]
title = "C: trains 10% shorter than forecast"
based_on = "C"
[scenario.short_C.train_changes]
coal = { per_day = 12, typical_ft = 6570, low_ft = 6453, high_ft = 6687 }
manifest = { per_day = 14, typical_ft = 9360, low_ft = 7830, high_ft = 10890 }
grain = { per_day = 6, typical_ft = 6480, low_ft = 6300, high_ft = 6660 }
intermodal = { per_day = 8, typical_ft = 10350, low_ft = 9000, high_ft = 11700 }
[scenario.short_D]
title = "D: trains 10% shorter than forecast"
based_on = "D"
[scenario.short_D.train_changes]
coal = { per_day = 12, typical_ft = 6570, low_ft = 6453, high_ft = 6687 }
manifest = { per_day = 14, typical_ft = 9360, low_ft = 7830, high_ft = 10890 }
grain = { per_day = 6, typical_ft = 6480, low_ft = 6300, high_ft = 6660 }
intermodal = { per_day = 8, typical_ft = 10350, low_ft = 9000, high_ft = 11700 }

# ---- trains 10% longer than forecast
[scenario.long_no_build]
title = "No build: trains 10% longer than forecast"
based_on = "no_build"
[scenario.long_no_build.train_changes]
coal = { per_day = 12, typical_ft = 8030, low_ft = 7887, high_ft = 8173 }
manifest = { per_day = 14, typical_ft = 11440, low_ft = 9570, high_ft = 13310 }
grain = { per_day = 6, typical_ft = 7920, low_ft = 7700, high_ft = 8140 }
intermodal = { per_day = 8, typical_ft = 12650, low_ft = 11000, high_ft = 14300 }
[scenario.long_A]
title = "A: trains 10% longer than forecast"
based_on = "A"
[scenario.long_A.train_changes]
coal = { per_day = 12, typical_ft = 8030, low_ft = 7887, high_ft = 8173 }
manifest = { per_day = 14, typical_ft = 11440, low_ft = 9570, high_ft = 13310 }
grain = { per_day = 6, typical_ft = 7920, low_ft = 7700, high_ft = 8140 }
intermodal = { per_day = 8, typical_ft = 12650, low_ft = 11000, high_ft = 14300 }
[scenario.long_B]
title = "B: trains 10% longer than forecast"
based_on = "B"
[scenario.long_B.train_changes]
coal = { per_day = 12, typical_ft = 8030, low_ft = 7887, high_ft = 8173 }
manifest = { per_day = 14, typical_ft = 11440, low_ft = 9570, high_ft = 13310 }
grain = { per_day = 6, typical_ft = 7920, low_ft = 7700, high_ft = 8140 }
intermodal = { per_day = 8, typical_ft = 12650, low_ft = 11000, high_ft = 14300 }
[scenario.long_C]
title = "C: trains 10% longer than forecast"
based_on = "C"
[scenario.long_C.train_changes]
coal = { per_day = 12, typical_ft = 8030, low_ft = 7887, high_ft = 8173 }
manifest = { per_day = 14, typical_ft = 11440, low_ft = 9570, high_ft = 13310 }
grain = { per_day = 6, typical_ft = 7920, low_ft = 7700, high_ft = 8140 }
intermodal = { per_day = 8, typical_ft = 12650, low_ft = 11000, high_ft = 14300 }
[scenario.long_D]
title = "D: trains 10% longer than forecast"
based_on = "D"
[scenario.long_D.train_changes]
coal = { per_day = 12, typical_ft = 8030, low_ft = 7887, high_ft = 8173 }
manifest = { per_day = 14, typical_ft = 11440, low_ft = 9570, high_ft = 13310 }
grain = { per_day = 6, typical_ft = 7920, low_ft = 7700, high_ft = 8140 }
intermodal = { per_day = 8, typical_ft = 12650, low_ft = 11000, high_ft = 14300 }

# ---- 36 trains a day, not 40 (same mix and lengths)
[scenario.fewer_no_build]
title = "No build: 36 trains a day, not 40 (same mix and lengths)"
based_on = "no_build"
[scenario.fewer_no_build.train_changes]
coal = { per_day = 10.8, typical_ft = 7300, low_ft = 7170, high_ft = 7430 }
manifest = { per_day = 12.6, typical_ft = 10400, low_ft = 8700, high_ft = 12100 }
grain = { per_day = 5.4, typical_ft = 7200, low_ft = 7000, high_ft = 7400 }
intermodal = { per_day = 7.2, typical_ft = 11500, low_ft = 10000, high_ft = 13000 }
[scenario.fewer_A]
title = "A: 36 trains a day, not 40 (same mix and lengths)"
based_on = "A"
[scenario.fewer_A.train_changes]
coal = { per_day = 10.8, typical_ft = 7300, low_ft = 7170, high_ft = 7430 }
manifest = { per_day = 12.6, typical_ft = 10400, low_ft = 8700, high_ft = 12100 }
grain = { per_day = 5.4, typical_ft = 7200, low_ft = 7000, high_ft = 7400 }
intermodal = { per_day = 7.2, typical_ft = 11500, low_ft = 10000, high_ft = 13000 }
[scenario.fewer_B]
title = "B: 36 trains a day, not 40 (same mix and lengths)"
based_on = "B"
[scenario.fewer_B.train_changes]
coal = { per_day = 10.8, typical_ft = 7300, low_ft = 7170, high_ft = 7430 }
manifest = { per_day = 12.6, typical_ft = 10400, low_ft = 8700, high_ft = 12100 }
grain = { per_day = 5.4, typical_ft = 7200, low_ft = 7000, high_ft = 7400 }
intermodal = { per_day = 7.2, typical_ft = 11500, low_ft = 10000, high_ft = 13000 }
[scenario.fewer_C]
title = "C: 36 trains a day, not 40 (same mix and lengths)"
based_on = "C"
[scenario.fewer_C.train_changes]
coal = { per_day = 10.8, typical_ft = 7300, low_ft = 7170, high_ft = 7430 }
manifest = { per_day = 12.6, typical_ft = 10400, low_ft = 8700, high_ft = 12100 }
grain = { per_day = 5.4, typical_ft = 7200, low_ft = 7000, high_ft = 7400 }
intermodal = { per_day = 7.2, typical_ft = 11500, low_ft = 10000, high_ft = 13000 }
[scenario.fewer_D]
title = "D: 36 trains a day, not 40 (same mix and lengths)"
based_on = "D"
[scenario.fewer_D.train_changes]
coal = { per_day = 10.8, typical_ft = 7300, low_ft = 7170, high_ft = 7430 }
manifest = { per_day = 12.6, typical_ft = 10400, low_ft = 8700, high_ft = 12100 }
grain = { per_day = 5.4, typical_ft = 7200, low_ft = 7000, high_ft = 7400 }
intermodal = { per_day = 7.2, typical_ft = 11500, low_ft = 10000, high_ft = 13000 }

# ---- 44 trains a day, not 40 (same mix and lengths)
[scenario.more_no_build]
title = "No build: 44 trains a day, not 40 (same mix and lengths)"
based_on = "no_build"
[scenario.more_no_build.train_changes]
coal = { per_day = 13.2, typical_ft = 7300, low_ft = 7170, high_ft = 7430 }
manifest = { per_day = 15.4, typical_ft = 10400, low_ft = 8700, high_ft = 12100 }
grain = { per_day = 6.6, typical_ft = 7200, low_ft = 7000, high_ft = 7400 }
intermodal = { per_day = 8.8, typical_ft = 11500, low_ft = 10000, high_ft = 13000 }
[scenario.more_A]
title = "A: 44 trains a day, not 40 (same mix and lengths)"
based_on = "A"
[scenario.more_A.train_changes]
coal = { per_day = 13.2, typical_ft = 7300, low_ft = 7170, high_ft = 7430 }
manifest = { per_day = 15.4, typical_ft = 10400, low_ft = 8700, high_ft = 12100 }
grain = { per_day = 6.6, typical_ft = 7200, low_ft = 7000, high_ft = 7400 }

… (the rest is in the original file)
```

## Harrow\_results\_table.xlsx

[Open the file](output/Harrow_results_table.xlsx) · Excel workbook, 10 KB

**Sheet: Results**

| Harrow Crossings model: results table for the steering committee |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-0418. Definitions are in the Oct 6 committee notes. |   |   |   |   |   |   |
| Measure | 2026 today | 2040 no build | 2040 A Airport Rd overpass | 2040 B Laramie overpass | 2040 C hold-back signal | 2040 D south-side post |
| 1. Gates down, minutes per day |   |   |   |   |   |   |
| Airport Rd | 162.15 | 220.422 | no gates (bridge) | closed | 140.909 | 220.422 |
| Cedar Ave | 161.443 | 220.39 | closed | closed | 141.151 | 220.39 |
| Main St | 157.223 | 218.442 | 218.442 | 218.442 | 141.562 | 218.442 |
| Laramie Ave | 103.802 | 199.981 | closed | no gates (bridge) | 143.104 | 199.981 |
| Stockyard Rd | 97.7244 | 169.939 | 169.939 | 169.939 | 140.067 | 169.939 |
| 2. No way across town |   |   |   |   |   |   |
| Minutes per day with every town crossing shut at once | 11.2435 | 72.518 | 0 | 0 | 23.7795 | 72.518 |
| 3. Traffic, average weekday |   |   |   |   |   |   |
| Vehicles using Airport Rd | 2240 | 2950 | 7800 | closed | 3090 | 2950 |
| Vehicles using Cedar Ave | 2170 | 3020 | closed | closed | 3350 | 3020 |
| Vehicles using Main St | 3130 | 4110 | 4650 | 4530 | 4980 | 4110 |
| Vehicles using Laramie Ave | 3760 | 2930 | closed | 9520 | 2620 | 2930 |
| Vehicles using Stockyard Rd | 1700 | 2440 | 3000 | 1390 | 1410 | 2440 |
| Vehicle-hours waiting at gates | 139.888 | 374.644 | 170.851 | 145.283 | 49.2869 | 374.644 |
| 4. Ambulance, south side, priority 1 and 2 |   |   |   |   |   |   |
| Dispatch to on scene: share in 8 minutes or less | 0.9343 | 0.8863 | 0.8729 | 0.9626 | 0.9286 | 0.9635 |
| Dispatch to on scene: median, minutes | 6.0281 | 6.1223 | 6.3381 | 6.1116 | 6.0528 | 3.9438 |
| Dispatch to on scene: 90th percentile, minutes | 7.6316 | 8.2086 | 8.3172 | 7.4539 | 7.6939 | 6.7821 |
| 5. Anything else the committee asked for |   |   |   |   |   |   |
| Scene to ER door: median, minutes | 4.3244 | 4.394 | 4.6035 | 4.3955 | 4.3535 | 4.4 |
| Scene to ER door: 90th percentile, minutes | 5.6503 | 5.9899 | 6.3096 | 5.5723 | 5.7772 | 6.0851 |
| Runs a year losing over 2 min to a train, to scene (of 325) | 12.3 | 29.48 | 25.27 | 0 | 14.88 | 9.8 |
| Runs a year losing over 2 min to a train, to ER (of 269) | 6.29 | 17.9 | 17.7 | 0 | 12.14 | 19.47 |
| Runs a year losing over 10 min to a train, to scene | 0 | 7.57 | 0.14 | 0 | 0 | 2.48 |
| Runs a year losing over 10 min to a train, to ER | 0 | 4.09 | 0.32 | 0 | 0 | 5.14 |
| Vehicles per weekday that lose the crossing they would have used | none | none | 5950 | 5970 | none | none |
| Extra distance for them, miles per trip | none | none | 0.3877 | 0.6246 | none | none |
| Extra driving for them, minutes per trip | none | none | 0.2371 | 1.4925 | none | none |
| Net change in their time with gate waits, minutes per trip | none | none | -0.5125 | 0.6137 | none | none |
| Change in vehicle-miles per weekday, all crossing traffic, from 2040 no build | n/a | base | 3880 | 4260 | -620 | 0 |
| County Road 29 (outside town): minutes per day shut | 97.7944 | 138.87 | 138.87 | 138.87 | 199.137 | 138.87 |
| Of that, minutes per day with a train standing on it | 0 | 0 | 0 | 0 | 59.4924 | 0 |
| Times per day a standing train blocks it | 0 | 0 | 0 | 0 | 2.636 | 0 |
| Every figure is a long-run average from the model, today's included. Month-to-month ranges are on the next sheet. |   |   |   |   |   |   |
| In A the Airport Rd vehicles are on the bridge. In B the Laramie Ave vehicles are on the bridge. Bridges have no gates. |   |   |   |   |   |   |
| County Road 29 is outside town and does not count in section 2. |   |   |   |   |   |   |

**Sheet: Month to month**

| How much a single month or year can differ from the averages on the first sheet |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| 8 in 10 simulated four-week months (or years of ambulance calls) fall in the range shown. This is luck of the draw in trains and calls only; it does not cover error in the 2040 forecast. |   |   |   |   |   |   |
| Measure | 2026 today | 2040 no build | 2040 A Airport Rd overpass | 2040 B Laramie overpass | 2040 C hold-back signal | 2040 D south-side post |
| Gates down, Airport Rd, minutes per day (month) | 147 to 176 | 206 to 235 | no gates | closed | 137 to 146 | 206 to 235 |
| Gates down, Cedar Ave, minutes per day (month) | 146 to 175 | 206 to 235 | closed | closed | 137 to 146 | 206 to 235 |
| Gates down, Main St, minutes per day (month) | 141 to 171 | 204 to 233 | 204 to 233 | 204 to 233 | 137 to 146 | 204 to 233 |
| Gates down, Laramie Ave, minutes per day (month) | 98 to 109 | 189 to 214 | closed | no gates | 138 to 148 | 189 to 214 |
| Gates down, Stockyard Rd, minutes per day (month) | 94 to 101 | 160 to 181 | 160 to 181 | 160 to 181 | 136 to 145 | 160 to 181 |
| Gates down, County Road 29, minutes per day (month) | 94 to 102 | 135 to 143 | 135 to 143 | 135 to 143 | 185 to 216 | 135 to 143 |
| No way across town, minutes per day (month) | 9 to 13 | 63 to 82 | 0 to 0 | 0 to 0 | 22 to 26 | 63 to 82 |
| Vehicle-hours waiting, average weekday (month) | 108 to 172 | 300 to 459 | 136 to 210 | 116 to 180 | 46 to 52 | 300 to 459 |
| Share of calls reached in 8 minutes or less (year) | 92% to 95% | 87% to 91% | 85% to 89% | 95% to 97% | 91% to 94% | 95% to 98% |
| Dispatch to scene, 90th percentile, minutes (year) | 7.5 to 7.8 | 7.9 to 8.6 | 8.0 to 8.7 | 7.3 to 7.6 | 7.5 to 7.9 | 6.6 to 6.9 |
| Scene to ER door, 90th percentile, minutes (year) | 5.5 to 5.7 | 5.8 to 6.2 | 6.1 to 6.6 | 5.5 to 5.7 | 5.6 to 5.9 | 5.8 to 6.4 |

## Harrow\_train\_model\_note.docx

[Open the file](output/Harrow_train_model_note.docx) · Word document, 118 KB

**To:** Barbara Flores, Douglas Watson **From:** Andrew Tanaka **Date:** October 22, 2026 **Re:** 26-0418

#### The short version

If nothing is built, the trains get much harder to live with by 2040. All five crossings will be shut at the same moment about 73 minutes a day, up from 11 today, and about twice a day it will last more than 5 minutes. Traffic will spend 375 vehicle-hours a weekday waiting at the gates, up from 140: about a minute and a half per crossing on average, against 39 seconds now. The share of urgent south-side calls reached in 8 minutes drops from 93% to 89%. The cause is longer trains, not the four extra ones. The alternatives each fix a different part of this:

- **A, Airport Road overpass:** there is always a way across, and traffic waiting falls by about half. It does not help the ambulance meet its 8-minute mark, and may hurt slightly.

- **B, Laramie Avenue overpass:** there is always a way across, waiting falls by about 60%, and it is the only one where no ambulance run, out or back, is held up by a train. The drivers who lose Airport Road, most of them highway traffic, pay for it with a longer trip.

- **C, hold-back signal:** the biggest cut in waiting, and no street closes. But long trains would stand across County Road 29, the only all-weather way in to 11 farmsteads and the feedlot, two or three times a day.

- **D, south-side ambulance post:** the fastest response by far from 7 a.m. to 7 p.m. It changes nothing at night, on the trip to the ER, or for traffic.

|                                                             | **2026 today** | **2040 no build** | **A Airport bridge** | **B Laramie bridge** | **C Hold-back signal** | **D South post** |
|-------------------------------------------------------------|----------------|-------------------|----------------------|----------------------|------------------------|------------------|
| All town crossings shut at once, min/day                    | 11             | 73                | 0                    | 0                    | 24                     | 73               |
| Gates down at Main St, min/day                              | 157            | 218               | 218                  | 218                  | 142                    | 218              |
| Waiting at gates, vehicle-hours/weekday                     | 140            | 375               | 171                  | 145                  | 49                     | 375              |
| Calls reached in 8 minutes or less                          | 93%            | 89%               | 87%                  | 96%                  | 93%                    | 96%              |
| Dispatch to scene, median / 90th pct, min                   | 6.0 / 7.6      | 6.1 / 8.2         | 6.3 / 8.3            | 6.1 / 7.5            | 6.1 / 7.7              | 3.9 / 6.8        |
| Scene to ER, median / 90th pct, min                         | 4.3 / 5.7      | 4.4 / 6.0         | 4.6 / 6.3            | 4.4 / 5.6            | 4.4 / 5.8              | 4.4 / 6.1        |
| Runs a year losing over 10 min to a train, to scene / to ER | 0 / 0          | 8 / 4             | 0 / 0                | 0 / 0                | 0 / 0                  | 2 / 5            |
| County Road 29 blocked by a standing train, times/day       | 0              | 0                 | 0                    | 0                    | 2.6                    | 0                |

Ambulance rows are south-side calls, priority 1 and 2. Differences of 0.1 minute, or one run a year, are noise. The full table is in the workbook.

#### How the model works

It sends two years of random trains through Harrow, using the railroad’s counts and lengths. A westbound stops at CP Harrow if an eastbound is on the single track or due soon, and stays until the eastbound is by. From where each train is, second by second, the model knows when every crossing is shut and when a train is standing on it. Drivers choose a crossing by travel time plus the gate wait they have learned to expect, then stay in line. Crews follow Alan Owens’s letter: wait for a moving train, turn around for a standing one. Each of last year’s 325 calls is tried on 100 different days. Every alternative sees the same trains and the same calls. Trips across the tracks grow from 13,000 to about 15,450 a weekday by 2040, per the trip file.

Figure 1 shows why length matters so much. A waiting train reaches east from CP Harrow. At today’s usual 6,900 feet it stops about 400 feet short of Laramie. At about 10,000 feet it covers all five crossings.

(picture: Track diagram. A 6,900-foot train waiting at CP Harrow shuts Airport, Cedar and Main. A 10,400-foot train shuts all five town crossings. The same train at the Alternative C signal shuts only County Road 29.)

**Figure 1.** Which crossings a waiting train shuts

#### How well it matches today

|                                                              | **Measured**                      | **Model**                         |
|--------------------------------------------------------------|-----------------------------------|-----------------------------------|
| Westbounds that had to wait, Aug 31 to Sept 27 (of 508)      | 116                               | 112                               |
| Gates down at Main, min/day                                  | 158                               | 149 (same trains); 157 (long run) |
| Gates down at Laramie, min/day                               | 106                               | 106 (same trains); 104 (long run) |
| Main and Laramie shut together, min/day                      | 84                                | 84 (same trains)                  |
| Vehicles/weekday at Airport, Cedar, Main, Laramie, Stockyard | 2,115, 2,109, 3,115, 3,744, 1,735 | 2,240, 2,170, 3,130, 3,760, 1,700 |
| South-side calls reached in 8 minutes                        | 92.6%                             | 93.4%                             |
| Dispatch to scene, median / 90th pct, min                    | 6.0 / 7.6                         | 6.0 / 7.6                         |
| Scene to ER, median / 90th pct, min                          | 4.2 / 5.6                         | 4.3 / 5.7                         |

This is a close match. Some of it is by design: the rule for which trains wait was fitted to this same log, and one number in the street choice was fitted to the plate survey. The fairest test is the ambulance. Crew speeds were fitted to north-side calls, where no train is in the way, and the south-side times still came out right. The model misses waits with a cause outside the schedule: in four weeks, 8 of 508 westbounds sat an extra 20 to 45 minutes. That is the gap at Main, and the long-run figures add such waits at that rate. **Two things rest on calculation alone:** gate times at Airport, Cedar and Stockyard, which have no monitors, and the length of the lines at the gates, which nobody has measured.

#### What each alternative does, and for whom

Average minutes for a trip across the tracks in 2040, driving plus gate wait, by where the south end of the trip is. D is the same as no build.

| **South end of trip**  | **Trips/weekday, 2040** | **2026 today** | **2040 no build** | **A** | **B** | **C** |
|------------------------|-------------------------|----------------|-------------------|-------|-------|-------|
| Prairie View           | 3,400                   | 4.7            | 5.4               | 4.6   | 5.5   | 4.0   |
| South central homes    | 3,540                   | 3.9            | 4.6               | 4.2   | 4.4   | 3.2   |
| Southeast homes        | 3,250                   | 4.5            | 5.4               | 5.2   | 4.3   | 4.1   |
| Elementary school      | 1,450                   | 3.5            | 4.5               | 4.7   | 3.2   | 3.3   |
| Elevator and sale barn | 980                     | 3.6            | 4.3               | 4.1   | 4.0   | 3.7   |

… (the rest is in the original file)
