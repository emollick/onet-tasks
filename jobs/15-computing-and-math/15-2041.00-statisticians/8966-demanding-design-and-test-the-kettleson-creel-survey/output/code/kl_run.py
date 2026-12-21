"""
Kettleson Lake 2026 creel survey: draw the schedule and run the test.

    python kl_run.py schedule ../../inputs results     about 5 seconds
    python kl_run.py test     ../../inputs results     about 15 minutes
    python kl_run.py restate  ../../inputs results     2025 survey, re-estimated

First argument after the command: folder with the 2025 files. Second: where results go.
Needs Python 3.10+, numpy, pandas. Seeds are set below.
"""
import json
import os
import sys
import numpy as np
import pandas as pd
import kl_schedule as ks
import kl_simulate as si
import kl_estimate as es
import kl_test as kt

SEED_SCHEDULE = 20260509        # set before the draw; the first draw is the schedule
SEED_TEST = 2026
N_BASE, N_OTHER = 2000, 500
POINTS, WAYS = "ABCDEF", ("clockwise", "counter-clockwise")

# What the stress runs change. Base values are in kl_simulate.BASE.
SCENARIOS = {
    "Evening catch rate half what the trial found": dict(rate_eve=0.40),
    "Evening catch rate half as high again": dict(rate_eve=1.20),
    # the fall in catch rate with hours fished seen in 2025 is put inside the trip, not between
    # parties; rates rescaled so that the 2025 survey would still have read about 5,900
    "Fish come early in the trip": dict(front=0.63, rate_len=0.0, harvest=0.64),
    "One in ten earlier fish reported as last hour": dict(recall=0.10),
    "Days and parties far more variable": dict(day_cv=0.60, dock_cv=0.40, rate_day_cv=0.50, rate_shape=0.60),
    "More dock boats in July and August (+40%)": dict(dock_month={7: 1.4, 8: 1.4}),
    "One shift in eight lost": dict(p_lost=0.125),
    "A landing camera dark for 30 days": dict(cam_out_days=30),
}
LEVELS = {6000: 0.545, 7000: 0.636, 8000: 0.727, 9000: 0.818, 10000: 0.909, 11000: 1.0}


def clock(h):
    m = int(round(h * 60))
    return f"{m // 60:02d}:{m % 60:02d}"


def schedule(seed=SEED_SCHEDULE):
    D = ks.Design()
    rng = np.random.default_rng(seed)
    s = D.draw(rng)
    rows = []
    for n, d in enumerate(sorted(s), 1):
        t, day = s[d], ks.DATES[d]
        W = ks.watches(d, t)
        second = "" if t != "V" else ("Omar Alvarez" if ks.OMAR[0] <= day <= ks.OMAR[1] else "Emeka Payne")
        r = dict(shift=f"K26-{n:03d}", date=day, day=day.strftime("%a"), type=t,
                 on=clock(W[0][0]), off=clock(W[1][1]) if W[1][1] < 24 else "24:00",
                 sunrise=clock(ks.sunrise(day)), sunset=ks.sunset(day), lead="Olga Gilbert", second=second)
        for j, (lo, hi, k) in enumerate(W, 1):
            length = 75 if k == 5 else 65
            slots = int(((hi - lo) * 60 - length) // 5) + 1        # every 5 minutes, circuit ends inside the watch
            r[f"count{j}"] = clock(lo + 5 * int(rng.integers(slots)) / 60)
            r[f"point{j}"] = POINTS[rng.integers(6)]
            r[f"way{j}"] = WAYS[rng.integers(2)]
        r["prob"] = D.prob[d, ks.TYPES.index(t)]
        for j, (lo, hi, k) in enumerate(W, 1):
            r[f"weight{j}"] = ks.watch_weight(D.prob, d, t, k)
        r["hours"] = 16 if t == "V" else 8
        r["week"] = int(ks.WEEK[d])
        rows.append(r)
    P = pd.DataFrame(D.prob, columns=["E", "L", "V"])
    P.insert(0, "date", ks.DATES)
    return pd.DataFrame(rows), P, D


def fixed_days_off():
    """Emeka's request: Olga off every Tuesday and Wednesday. Same hours, league evenings moved."""
    a = [dict(b, v_wd=b["v_wd"] + b["v_lg"], v_lg=0) for b in ks.ALLOC]
    return ks.Design(a, off=(1, 2))


def fewer_evenings():
    """Omar one evening a week, the hours moved to lead-alone shifts."""
    a = [dict(b) for b in ks.ALLOC]
    a[1].update(omar=1, v_we=2, v_wd=1, v_lg=1, e_we=3, l_we=3, e_wd=5, l_wd=5)
    a[2].update(omar=1, v_we=2, v_wd=2, v_lg=1, e_we=4, l_we=4, e_wd=6, l_wd=6)
    a[3].update(omar=1, v_we=1, v_wd=2, v_lg=1, e_we=3, l_we=3, e_wd=5, l_wd=5)
    return ks.Design(a, cap=[2] + [5] * 20)


def test(inp, out):
    H = si.History(inp)
    D = ks.Design()
    base = kt.run(H, D, N_BASE, SEED_TEST, landing=True)
    base.round(3).to_csv(f"{out}/test_base_all_seasons.csv", index=False)
    kt.table_new(base).to_csv(f"{out}/test_base_2026_method.csv", index=False)
    kt.table_old(base).to_csv(f"{out}/test_base_2025_method.csv", index=False)
    print(kt.table_new(base).round(1).to_string(), "\n", kt.table_old(base).round(1).to_string(), flush=True)
    rows = []

    def add(name, r, old=True):
        a = kt.table_new(r).set_index("item")
        q = dict(scenario=name, seasons=len(r), true=r.true_harvest.mean())
        so = kt.score(r.new_S, r.new_se_S, r.true_harvest)
        q.update(sofar_bias=so["bias"], sofar_rse=so["rse"], sofar_cover=so["cover"], check=r.new_check.mean())
        # reporting rule: last hour above whole trip by more than two standard errors = recall at fault
        bad = r.new_check - 1 > 2 * r.new_se_check
        ru = kt.score(r.new_H.where(~bad, r.new_S), r.new_se_H.where(~bad, r.new_se_S), r.true_harvest)
        q.update(rule_used=bad.mean(), rule_bias=ru["bias"], rule_rse=ru["rse"], rule_cover=ru["cover"])
        for lab, it in [("effort", "Boat-hours, season"), ("harvest", "Walleye harvest, season")] + \
                [(m, f"Walleye harvest, {m}") for m in ("May", "June", "July", "August", "September")]:
            q[lab + "_bias"], q[lab + "_rse"], q[lab + "_cover"] = a.loc[it, ["bias", "rse", "cover"]]
        if old:
            o = kt.table_old(r).iloc[2]
            q["old_mean"], q["old_bias"], q["old_claimed"], q["old_cover"] = o.est, o.bias, o.claimed, o.cover
            q["change_2026"], q["change_2025"] = (r.frame_H.mean() / r.true_harvest_old.mean(), r.old_frame_H.mean() / r.true_harvest_old.mean())
        rows.append(q)
        pd.DataFrame(rows).to_csv(f"{out}/test_scenarios.csv", index=False)
        print(name, {k: round(v, 1) for k, v in q.items() if k != "scenario"}, flush=True)

    add("Base", base)
    for name, par in SCENARIOS.items():
        add(name, kt.run(H, D, N_OTHER, SEED_TEST + 1, par))
    off, half = fixed_days_off(), fewer_evenings()
    for name, design, par in [
            ("Design with Olga off every Tue and Wed", off, {}),
            ("Design with half the summer evenings", half, {}),
            ("League boats catch twice as fast: this design", D, dict(league_rate=2.0)),
            ("League boats catch twice as fast: Olga off Tue and Wed", off, dict(league_rate=2.0)),
            ("League boats catch half as fast: this design", D, dict(league_rate=0.5)),
            ("League boats catch half as fast: Olga off Tue and Wed", off, dict(league_rate=0.5))]:
        add(name, kt.run(H, design, N_OTHER, SEED_TEST + 1, par, old=False), False)
    lv = []
    for level, f in LEVELS.items():
        r = kt.run(H, D, N_OTHER, SEED_TEST + 2, dict(harvest=f))
        z = np.exp(kt.Z_SEASON * np.sqrt(np.log1p((r.new_se_H / r.new_H) ** 2)))
        lv.append(dict(level=level, true=r.true_harvest.mean(), over=(r.new_H > 8000).mean(),
                       clear_over=(r.new_H / z > 8000).mean(), clear_under=(r.new_H * z < 8000).mean(),
                       old_mean=r.old_H.mean(), old_over=(r.old_H > 8000).mean()))
        print(lv[-1], flush=True)
        pd.DataFrame(lv).to_csv(f"{out}/test_8000_level.csv", index=False)


def restate(inp, out):
    rows = []
    for name, kw in (("Thu-Mon, 06:00-20:00 (days the 2025 clerk could work)", {}),
                     ("All days, 06:00-20:00 (Tue and Wed filled from cameras)", dict(all_days=True))):
        e, C = kt.restate_2025(inp, **kw)
        for k in ("B", "S", "S_5", "S_6", "S_7", "S_8", "S_9"):
            rows.append(dict(frame=name, item=k, estimate=e[k][0], rse=100 * e[k][1] / e[k][0]))
    for mh in (0, 0.25):
        e, _ = kt.restate_2025(inp, minh=mh)
        rows.append(dict(frame=f"Thu-Mon, 06:00-20:00, boats with {mh} h or more", item="S", estimate=e["S"][0], rse=100 * e["S"][1] / e["S"][0]))
    t = pd.DataFrame(rows)
    t.to_csv(f"{out}/restated_2025.csv", index=False)
    print(t.round(1).to_string())
    print("camera boat-hours by watch", C.sum(0).round(), "total", C.sum().round())


if __name__ == "__main__":
    what, inp, out = sys.argv[1:4]
    os.makedirs(out, exist_ok=True)
    if what == "schedule":
        s, P, D = schedule()
        s.to_csv(f"{out}/schedule.csv", index=False)
        P.to_csv(f"{out}/selection_probabilities.csv", index=False)
        json.dump(dict(legal_seasons=D.nseason, seed=SEED_SCHEDULE), open(f"{out}/schedule_info.json", "w"))
        print(s.to_string(), "\nlegal seasons: %.2g" % D.nseason, "hours", s.hours.sum())
    elif what == "test":
        test(inp, out)
    elif what == "restate":
        restate(inp, out)
