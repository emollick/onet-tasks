"""
Kettleson Lake creel survey: put designs and estimators through simulated seasons.

run_one()     one simulated season; every method works the same season
restate_2025  the real 2025 survey, re-estimated with the 2026 formulas
"""
import numpy as np
import pandas as pd
import kl_schedule as ks
import kl_simulate as si
import kl_estimate as es

NDAY = ks.NDAY
OLD_DAYS = ~np.isin(ks.DOW, (1, 2))            # Thursday-Monday


def camera(S, rng):
    """
    What the three cameras deliver: a weight per trip. One camera is dark for a spell;
    those days are filled from the other two, scaled by the season share.
    """
    w = (S.kind == si.PUB).astype(float)
    n = int(S.par["cam_out_days"])
    if n:
        r, d0 = rng.integers(3), rng.integers(NDAY - n)
        out = (S.day >= d0) & (S.day < d0 + n)
        h = (S.end - S.start) * w * (S.grp == 0) * ~out
        f = h.sum() / h[S.ramp != r].sum()
        w = np.where(out & (S.kind == si.PUB), np.where(S.ramp == r, 0.0, np.where(S.grp == 0, f, 1.0)), w)
    return w


def cam_mean(S, cw, d, a, b):
    """Mean number of camera boats out on day d between clock hours a and b."""
    i, j = S.first[d], S.first[d + 1]
    h = np.clip(np.minimum(S.end[i:j], b) - np.maximum(S.start[i:j], a), 0, None)
    return (h * cw[i:j]).sum() / (b - a)


def cam_totals(S, cw):
    """Camera boat-hours, day x watch. Watch 1 takes in anything before 06:00, watch 5 after 24:00."""
    e = ks.EVE[S.day]
    return np.stack([si.overlap(S, 0, 9.5, w=cw), si.overlap(S, 9.5, 13, w=cw), si.overlap(S, 13, 17, w=cw),
                     si.overlap(S, 17, e, w=cw), si.overlap(S, e, 30, w=cw)], 1)


def old_frame(S, cw, C):
    """Share of each day x watch inside the 2025 frame (Thursday-Monday, 06:00-20:00)."""
    dom = np.zeros_like(C)
    dom[:, 1:4] = 1
    dom[:, 0] = si.overlap(S, 6, 9.5, w=cw) / np.maximum(C[:, 0], 1e-9)
    late = ks.LATE_DAY
    dom[late, 4] = (si.overlap(S, 19, 20, w=cw) / np.maximum(C[:, 4], 1e-9))[late]
    return dom * OLD_DAYS[:, None]


def field(S, cw, sched, prob, rng, p_lost):
    """Work a 2026 schedule; return count and interview tables."""
    cn, iv = [], []
    for sid, d in enumerate(sorted(sched)):
        if rng.random() < p_lost:
            continue
        t = sched[d]
        W = ks.watches(d, t)
        got = si.work(S, d, W, rng)
        for lo, hi, k in W:
            v = got.get(k)
            if v is None:
                continue
            w = ks.watch_weight(prob, d, t, k)
            cb = cam_mean(S, cw, d, lo, hi)
            for y, a, b in v["c"]:
                cn.append((sid, d, k, w, y, cam_mean(S, cw, d, a, b)))
            for kept, hrs, party, last, _ in v["r"]:
                iv.append((sid, d, k, w, kept, hrs, party, cb, last))
    return np.array(cn, float), np.array(iv, float)


def field_2025(S, cw, rng, p_lost, full=False):
    """Work a season the 2025 way: Thursday-Monday, coin toss, fixed count times."""
    cn, iv = [], []
    for sid, d in enumerate(np.where(OLD_DAYS)[0]):
        early = rng.random() < 0.5
        if rng.random() < p_lost:
            continue
        W = [(6, 9.5, 1), (9.5, 13, 2)] if early else [(13, 16.5, 3), (16.5, 20, 4)]
        got = si.work(S, d, [(W[0][0], W[1][1], 0)], rng, counts=[[9, 11.5] if early else [14.5, 17]])[0]
        for (y, a, b), (lo, hi, k) in zip(got["c"], W):
            cn.append((sid, d, k, 1.0, y, cam_mean(S, cw, d, a, b)))
        for kept, hrs, party, last, t in got["r"]:
            lo, hi, k = W[0] if t < W[0][1] else W[1]
            iv.append((sid, d, k, 1.0, kept, hrs, party, cam_mean(S, cw, d, lo, hi), last))
    return np.array(cn, float), np.array(iv, float)


def landing_clerk(S, rng, nshift=110, minutes=6):
    """
    Mr. Ostby's clerk: every shift at Pines Landing, finished trips, all fish counted.
    Best case: no shift lost, cameras used to carry the rate to all three landings.
    """
    blocks = [(0, 11), (11, 17.5), (17.5, 30)]
    tot, ret = np.zeros(3), np.zeros(3)
    for _ in range(nshift):
        d, b = rng.integers(NDAY), rng.integers(3)
        g = np.arange(S.first[d], S.first[d + 1])
        g = g[(S.ramp[g] == si.PINES) & (S.end[g] >= blocks[b][0]) & (S.end[g] < blocks[b][1])]
        g = rng.permutation(g)[: int(420 / minutes)]
        tot[b] += S.kept[g].sum()
        ret[b] += len(g)
    pub = S.kind == si.PUB
    est3 = est1 = 0.0
    for b, (lo, hi) in enumerate(blocks):
        n = pub & (S.end >= lo) & (S.end < hi)
        est3 += tot[b] / max(ret[b], 1) * n.sum()
        est1 += tot[b] / max(ret[b], 1) * (n & (S.ramp == si.PINES)).sum()
    return est3, est1


def run_one(hist, design, seed, par=None, old=True, landing=False):
    rng = np.random.default_rng(seed)
    S = si.make_season(hist, rng, par)
    T = si.truth(S)
    cw = camera(S, rng)
    C = cam_totals(S, cw)
    pl = S.par["p_lost"]
    r = {"true_" + k: v for k, v in T.items()}
    cn, iv = field(S, cw, design.draw(rng), design.prob, rng, pl)
    r["n_iv"], r["n_iv_used"] = len(iv), (iv[:, es.I_HRS] >= es.MIN_HOURS).sum()
    e = es.estimate(C, cn, iv)
    for k, v in e.items():
        if k != "rho":
            r["new_" + k], r["new_se_" + k] = v
    dom = old_frame(S, cw, C)
    e = es.estimate(C, cn, iv, domain=dom)         # boats Thu-Mon from cameras, rates from all days
    r["frame_H"], r["frame_se"] = e["S"]           # 2025 question in both years
    if old:
        cn, iv = field_2025(S, cw, rng, pl)
        d = cn[:, 1].astype(int)
        q = es.report_2025(cn[:, 4], ks.WE[d], iv[:, 4], iv[:, 5], iv[:, 6])
        for k in "BAH":
            r["old_" + k], r["old_se_" + k] = q[k]
        Co = np.stack([si.overlap(S, a, b, w=cw) for a, b in ((6, 9.5), (9.5, 13), (13, 16.5), (16.5, 20))]
                      + [np.zeros(NDAY)], 1) * OLD_DAYS[:, None]
        e = es.estimate(Co, cn, iv)
        r["old_frame_H"], r["old_frame_se"] = e["S"]
    if landing:
        r["landing3_H"], r["landing1_H"] = landing_clerk(S, rng)
    return r


def run(hist, design, n, seed, par=None, **kw):
    return pd.DataFrame([run_one(hist, design, [seed, k], par, **kw) for k in range(n)])


# ------------------------------------------------------------------- summary
Z_SEASON, Z_MONTH = 1.96, 2.36      # months rest on few shifts: t with 7 degrees of freedom


def score(est, se, true, z95=Z_SEASON):
    """
    Bias, real spread (rse), spread the survey would print (claimed) and cover of the 95%
    interval est*exp(+-z*s), s^2 = log(1 + rse^2). Percent.
    """
    m = true.mean()
    e = est - true
    z = np.sqrt(np.log1p((se / est) ** 2))
    lo, hi = est * np.exp(-z95 * z), est * np.exp(z95 * z)
    return dict(true=m, est=est.mean(), bias=100 * e.mean() / m, rse=100 * e.std(ddof=1) / m,
                rmse=100 * np.sqrt((e**2).mean()) / m, claimed=100 * np.sqrt((se**2).mean()) / est.mean(),
                cover=100 * ((true >= lo) & (true <= hi)).mean())


ROWS = [("Boat-hours, season", "B", "boat_hours"), ("Angler-hours, season", "A", "angler_hours"),
        ("Walleye harvest, season", "H", "harvest")] + [
        (f"Walleye harvest, {n}", f"H_{m}", f"harvest_{m}") for m, n in
        ((5, "May"), (6, "June"), (7, "July"), (8, "August"), (9, "September"))]


def table_new(r):
    return pd.DataFrame([dict(item=n, **score(r["new_" + a], r["new_se_" + a], r["true_" + b],
                                              Z_MONTH if "_" in a else Z_SEASON)) for n, a, b in ROWS])


def table_old(r):
    t = [dict(item=n, **score(r["old_" + a], r["old_se_" + a], r["true_" + b])) for n, a, b in ROWS[:3]]
    t.append(dict(item="Walleye harvest, against Thu-Mon 06:00-20:00 only",
                  **score(r["old_H"], r["old_se_H"], r["true_harvest_old"])))
    return pd.DataFrame(t)


# ------------------------------------------------------------ 2025, real data
def load_2025(folder):
    c = pd.read_csv(f"{folder}/kettleson_2025_counts.csv")
    i = pd.read_csv(f"{folder}/kettleson_2025_interviews.csv")
    r = pd.read_csv(f"{folder}/ramp_camera_events_2025.csv", parse_dates=["timestamp"])
    t0 = pd.Timestamp("2025-05-10")
    r = r[r.boat_type == "A"]
    out, n = {}, 143 * 1440
    for cam, g in r.groupby("ramp"):
        x = np.zeros(n)
        k = ((g.timestamp - t0).dt.total_seconds() // 60).astype(int).values
        np.add.at(x, k, np.where(g.direction == "IN", 1, -1))
        out[cam] = np.cumsum(x)
    pub = sum(out.values())
    # South Access camera dark July 14-18: scale the other two
    a, b = [int((pd.Timestamp(x) - t0).total_seconds() // 60) for x in ("2025-07-14 04:00", "2025-07-19 04:00")]
    rest = np.r_[0:a, b:n]
    cl = np.zeros(n, bool); cl[35 * 1440:36 * 1440] = True
    use = rest[~cl[rest]]
    f = pub[use].sum() / (pub - out["South Access"])[use].sum()
    pub[a:b] *= f
    return c, i, pub


def restate_2025(folder, minh=es.MIN_HOURS, all_days=False):
    """2025 walleye harvest, Thursday-Monday 06:00-20:00, with the 2026 formulas."""
    c, i, pub = load_2025(folder)
    t0 = pd.Timestamp("2025-05-10")
    days = pd.date_range(t0, periods=142)
    dow, month = days.dayofweek.values, days.month.values
    league = (dow == 2) & (days >= "2025-06-04") & (days <= "2025-08-27")
    m = lambda d, a, b: pub[int(d * 1440 + a * 60):int(d * 1440 + b * 60)]
    W = {1: (6, 9.5), 2: (9.5, 13), 3: (13, 16.5), 4: (16.5, 20), 5: (20, 26)}
    C = np.array([[m(d, *W[k]).sum() / 60 for k in range(1, 6)] for d in range(142)])
    hr = lambda s: s.str[:2].astype(int) + s.str[3:].astype(int) / 60
    c = c[c.remarks.isna()].copy()
    c["d"] = (pd.to_datetime(c.date) - t0).dt.days
    c["h"] = hr(c.count_start)
    sid = {s: k for k, s in enumerate(sorted(c.shift_id.unique()))}
    cn, iv = [], []
    for q in c.itertuples():
        k = {"09:00": 1, "11:30": 2, "14:30": 3, "17:00": 4}[q.count_start]
        cn.append((sid[q.shift_id], q.d, k, 1.0, q.angling_boats, m(q.d, q.h, q.h + 65 / 60).mean()))
    i = i.copy()
    i["d"] = (pd.to_datetime(i.date) - t0).dt.days
    i["h"] = hr(i.interview_time)
    for q in i.itertuples():
        k = min(k for k in (1, 2, 3, 4) if q.h < W[k][1] + (k == 4))
        iv.append((sid[q.shift_id], q.d, k, 1.0, q.walleye_kept, q.hours_fished, q.party_size, m(q.d, *W[k]).mean()))
    dom = np.ones_like(C); dom[:, 4] = 0
    if not all_days:
        dom *= ~np.isin(dow, (1, 2))[:, None]
    e = es.estimate(C, np.array(cn, float), np.array(iv, float), month=month, league=league,
                    classic=35, domain=dom, minh=minh)
    return e, C
