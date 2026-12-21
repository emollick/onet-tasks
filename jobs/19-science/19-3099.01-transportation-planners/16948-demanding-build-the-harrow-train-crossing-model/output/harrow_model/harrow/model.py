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
    res["_hour"] = pd.Series((R <= goal).mean(1)).groupby((data.calls.clock // 3600).to_numpy()).mean()
    res["_months"] = months
    return res


def replay_log(s, data, log):
    """Feed the model the trains that really ran in the four-week log; it must work out the waits itself."""
    from .inputs import FT_PER_MILE, MPH
    rr = s["railroad"]
    span = (rr["west_detector_mp"] - rr["east_detector_mp"]) * FT_PER_MILE
    e = log[log.direction == "EB"].sort_values("west")
    v = (span / (e.east - e.west)).to_numpy()
    eb = dict(cp=e.west.to_numpy() + (rr["west_detector_mp"] - rr["cp_harrow_mp"]) * FT_PER_MILE / v, v=v,
              length=e.length_ft.to_numpy(float))
    o = np.argsort(eb["cp"])
    eb = {k: x[o] for k, x in eb.items()}
    t = log[log.direction == "WB"].sort_values("east")
    v = t.det_mp42750_mph.to_numpy() * MPH
    wb = dict(cp=t.east.to_numpy() + (rr["cp_harrow_mp"] - rr["east_detector_mp"]) * FT_PER_MILE / v, v=v,
              length=t.length_ft.to_numpy(float), kind=np.zeros(len(t)), extra=np.zeros(len(t)))
    w = trains.dispatch(eb, wb, rr, s["wait_milepost"], s["wait_stop_short_ft"], push=False)
    seen_wait = ((t.west - t.east).to_numpy() - span / v) > 90
    late = (t.west.to_numpy() - trains.west_time(w, rr["west_detector_mp"] * FT_PER_MILE))
    return eb, w, {c["street"]: trains.crossing_times(eb, w, c, rr) for c in data.crossings}, seen_wait, late
