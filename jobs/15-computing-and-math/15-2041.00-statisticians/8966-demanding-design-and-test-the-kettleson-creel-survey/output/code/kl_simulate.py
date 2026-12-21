"""
Kettleson Lake creel survey: simulated seasons with known totals.

Every angling trip is generated: launch point, first line in, last line out,
party size, target, walleye kept and when. All settings are fitted to, or read from,
the 2025 landing camera log, counts, interviews and evening trial.
A "season" uses the 2026 calendar.
"""
import datetime as dt
import numpy as np
import pandas as pd
import kl_schedule as ks

NDAY = ks.NDAY
PUB, DOCK = 0, 1
PINES, COUNTY, SOUTH = 0, 1, 2

# Settings. "truncation" 21.2 h / 25.8 h: no 2025 camera trip that began before 17:00 ended
# after about 21:12, and none ended after 01:50.
BASE = dict(
    trip_mean=(4.09, 4.00, 3.26), trip_shape=(2.40, 2.74, 5.65), trip_end=(21.2, 21.2, 25.8),
    day_cv=0.45,            # day-to-day spread in launches beyond day type and month
    dock_day=0.70,          # dock and resort trips per landing trip, start before 17:00
    dock_eve=1.40,          # the same, start 17:00 or later
    dock_eve_longer=1.35,   # dock evening trips last longer
    dock_month={},          # e.g. {7: 1.4}: more dock boats in July
    dock_cv=0.20,           # day-to-day spread of those two ratios
    p_wae_day=0.65, p_wae_eve=0.90,
    rate_day=0.31,          # walleye kept per boat-hour, party targeting walleye
    rate_eve=0.80,          # the same for trips that start 17:00 or later
    rate_month={5: 1.35, 6: 0.90, 7: 0.95, 8: 1.05, 9: 1.05},
    rate_dock=1.10,
    rate_len=-0.50,         # longer trips have lower rates: rate ~ length**rate_len
    rate_party=0.45,
    rate_shape=0.95,        # gamma shape of party-to-party spread
    rate_day_cv=0.25,       # day-to-day spread of the catch rate
    front=1.0,              # catch accrues as (time/length)**front; <1 = early in trip
    recall=0.0,             # chance an earlier fish is reported as "last hour"
    p_lost=0.04,            # shifts lost to weather or breakdown
    cam_out_days=5,         # one landing camera dark this long, once
    effort=1.0, harvest=1.0, league=1.0,
    league_rate=1.0)        # league boats' catch rate against other evening boats


class History:
    """What the simulator takes from the 2025 files."""

    def __init__(self, folder):
        r = pd.read_csv(f"{folder}/ramp_camera_events_2025.csv", parse_dates=["timestamp"])
        r = r[(r.boat_type == "A") & (r.direction == "IN")].copy()
        r["date"] = r.timestamp.dt.normalize()
        r["h"] = (r.timestamp - r.date).dt.total_seconds() / 3600
        r["m"] = r.date.dt.month
        r["w"] = r.date.dt.dayofweek
        hol = pd.to_datetime(["2025-05-26", "2025-07-04", "2025-09-01"])
        r["we"] = (r.w >= 5) | r.date.isin(hol)
        pines = r.ramp == "Pines Landing"
        lg = pines & (r.w == 2) & r.m.between(6, 8) & (r.h > 16.5)
        cl = pines & (r.date == "2025-06-14") & (r.h < 10)
        self.league = r[lg].groupby("date").size().values          # boats per night
        self.league_start = r[lg].h.values
        self.classic = int(cl.sum())
        self.classic_start = r[cl].h.values
        o = r[~lg & ~cl]
        code = {"Pines Landing": PINES, "County Ramp": COUNTY, "South Access": SOUTH}
        self.pool, self.mean = {}, {}
        opener = pd.to_datetime(["2025-05-10", "2025-05-11"])
        cal = pd.DataFrame({"date": pd.date_range("2025-05-10", periods=142)})
        cal["m"], cal["w"] = cal.date.dt.month, cal.date.dt.dayofweek
        cal["we"] = (cal.w >= 5) | cal.date.isin(hol)
        for m in range(5, 10):
            for we in (False, True):
                g = o[(o.m == m) & (o.we == we) & ~o.date.isin(opener)]
                nd = ((cal.m == m) & (cal.we == we) & ~cal.date.isin(opener)).sum()
                self.pool[m, we] = (g.h.values, g.ramp.map(code).values)
                self.mean[m, we] = len(g) / nd
        for k, d in enumerate(opener):
            g = o[o.date == d]
            self.pool["open", k] = (g.h.values, g.ramp.map(code).values)
            self.mean["open", k] = len(g)


class Season:
    """Trip arrays, sorted by day."""
    pass


def make_season(hist, rng, par=None):
    p = dict(BASE)
    p.update(par or {})
    cv = p["day_cv"]
    day, start, ramp, kind, grp = [], [], [], [], []
    for d in range(NDAY):
        m, we = int(ks.MONTH[d]), bool(ks.WE[d])
        key = ("open", d) if d < 2 else (m, we)
        s0, r0 = hist.pool[key]
        c = 0.10 if d < 2 else cv
        mu = p["effort"] * hist.mean[key] * rng.gamma(1 / c**2, c**2)
        n = rng.poisson(mu)
        k = rng.integers(len(s0), size=n)
        s = s0[k] + rng.normal(0, 0.15, n)
        day.append(np.full(n, d)); start.append(s); ramp.append(r0[k])
        kind.append(np.zeros(n, int)); grp.append(np.zeros(n, int))
        # dock and resort boats
        f = rng.gamma(1 / p["dock_cv"]**2, p["dock_cv"]**2) * p["dock_month"].get(m, 1.0)
        for pool, kap in ((s0[s0 < 17], p["dock_day"]), (s0[s0 >= 17], p["dock_eve"])):
            share = len(pool) / len(s0)
            nd = rng.poisson(mu * share * kap * f)
            if nd and len(pool):
                s = pool[rng.integers(len(pool), size=nd)] + rng.normal(0, 0.15, nd)
                day.append(np.full(nd, d)); start.append(s); ramp.append(np.full(nd, -1))
                kind.append(np.ones(nd, int)); grp.append(np.zeros(nd, int))
        if ks.ISLEAGUE[d] and p["league"] > 0:
            n = min(34, rng.poisson(p["league"] * hist.league[rng.integers(len(hist.league))]))
            s = hist.league_start[rng.integers(len(hist.league_start), size=n)]
            day.append(np.full(n, d)); start.append(np.maximum(s, 17.6)); ramp.append(np.full(n, PINES))
            kind.append(np.zeros(n, int)); grp.append(np.ones(n, int))
        if ks.DATES[d] == ks.CLASSIC:
            n = min(120, rng.poisson(hist.classic))
            s = hist.classic_start[rng.integers(len(hist.classic_start), size=n)]
            day.append(np.full(n, d)); start.append(s); ramp.append(np.full(n, PINES))
            kind.append(np.zeros(n, int)); grp.append(np.full(n, 2))
    S = Season()
    S.day, S.start = np.concatenate(day), np.concatenate(start)
    S.ramp, S.kind, S.grp = np.concatenate(ramp), np.concatenate(kind), np.concatenate(grp)
    n = len(S.day)
    S.start = np.maximum(S.start, 4.5)
    per = np.where(S.start < 11, 0, np.where(S.start < 17, 1, 2))
    mean, shp, cut = (np.array(p[k])[per] for k in ("trip_mean", "trip_shape", "trip_end"))
    L = rng.gamma(shp, mean / shp)
    L = np.where((S.kind == DOCK) & (per == 2), L * p["dock_eve_longer"], L)
    end = np.minimum(S.start + L, cut)
    lg = S.grp == 1
    end[lg] = np.maximum(rng.normal(21.6, 0.4, lg.sum()), S.start[lg] + 1)
    cl = S.grp == 2
    end[cl] = rng.normal(14.8, 0.35, cl.sum())
    S.end = np.maximum(end, S.start + 0.15)
    L = S.end - S.start
    S.pos = rng.random(n)                         # place on the circuit, 0-1
    S.party = rng.choice([1, 2, 3, 4], n, p=[.26, .46, .21, .07])
    S.party[cl] = 2
    eve = per == 2
    wae = rng.random(n) < np.where(eve, p["p_wae_eve"], p["p_wae_day"])
    wae |= lg
    wae[cl] = rng.random(cl.sum()) < 0.8
    S.wae = wae
    # parties not after walleye are off the water within 30 minutes of sunset
    sun = np.array([int(x[:2]) + int(x[3:]) / 60 for x in map(ks.sunset, ks.DATES)])[S.day]
    off = ~wae & (S.end > sun + 0.5)
    S.end[off] = np.maximum(S.start[off] + 0.3, sun[off] + 0.5)
    L = S.end - S.start
    rm = np.array([p["rate_month"][int(m)] for m in ks.MONTH])[S.day]
    dayeff = rng.gamma(1 / p["rate_day_cv"]**2, p["rate_day_cv"]**2, NDAY)[S.day]
    R = np.where(eve, p["rate_eve"], p["rate_day"]) * rm * dayeff * p["harvest"]
    R = R * np.where(S.kind == DOCK, p["rate_dock"], 1.0) * np.where(lg, p["league_rate"], 1.0)
    R = R * (L / 3.5) ** p["rate_len"] * (S.party / 2) ** p["rate_party"]
    R = R * rng.gamma(p["rate_shape"], 1 / p["rate_shape"], n) * wae
    S.raw = rng.poisson(R * L)                    # before the daily limit
    S.limit = 6 * S.party
    S.kept = np.minimum(S.raw, S.limit)
    S.front = p["front"]
    S.first = np.searchsorted(S.day, np.arange(NDAY + 1))      # trips are built day by day
    S.par = p
    return S


def overlap(S, lo, hi, sel=None, w=None):
    """Boat-hours by day inside clock window lo-hi (hours)."""
    h = np.clip(np.minimum(S.end, hi) - np.maximum(S.start, lo), 0, None)
    if w is not None:
        h = h * w
    if sel is not None:
        h = h * sel
    return np.bincount(S.day, h, NDAY)


def truth(S):
    """Season and monthly totals, and the 2025 frame (Thu-Mon, 06:00-20:00)."""
    h = S.end - S.start
    T = {}
    T["boat_hours"] = h.sum()
    T["angler_hours"] = (h * S.party).sum()
    T["harvest"] = S.kept.sum()
    m = ks.MONTH[S.day]
    for k in range(5, 10):
        T[f"harvest_{k}"] = S.kept[m == k].sum()
        T[f"boat_hours_{k}"] = h[m == k].sum()
    inday = np.clip(np.minimum(S.end, 20) - np.maximum(S.start, 6), 0, None) / h
    f = ~np.isin(ks.DOW[S.day], (1, 2))
    T["harvest_old"] = (S.kept * inday)[f].sum()
    T["boat_hours_old"] = (h * inday)[f].sum()
    T["harvest_daytime_all"] = (S.kept * inday).sum()
    T["landings_share"] = S.kept[S.kind == PUB].sum() / S.kept.sum()
    T["pines_share"] = S.kept[S.ramp == PINES].sum() / S.kept.sum()
    return T


# ------------------------------------------------------------------ field work
def work(S, d, watches, rng, counts=None, circuit=(65 / 60, 72 / 60), dark=20.0):
    """
    Work one shift on day d. watches = [(lo, hi, label), ...], contiguous hours.
    One circuit starts at random in each watch (or at the times in counts),
    interviews fill the rest. Returns {label: dict(count, t0, t1, r=[...])}.
    Interview = (kept so far, hours so far, party size, kept in the last hour, clock time).
    """
    a, b = S.first[d], S.first[d + 1]
    st, en, pos = S.start[a:b], S.end[a:b], S.pos[a:b]
    out, circ = {}, []
    for k, (lo, hi, lab) in enumerate(watches):
        for c0 in (counts[k] if counts is not None else [None]):
            ln = circuit[1] if lo >= dark else circuit[0]
            if c0 is None:
                c0 = np.round(rng.uniform(lo, hi - ln) * 12) / 12
                c0 = min(max(c0, lo), hi - ln)
            x0, sgn = rng.integers(6) / 6, rng.choice([-1, 1])
            when = c0 + ln * ((sgn * (pos - x0)) % 1.0)       # boat passes each place once
            y = int(((st <= when) & (en > when)).sum())
            circ.append((c0, c0 + ln, y, lab))
            out.setdefault(lab, dict(c=[], r=[]))["c"].append((y, c0, c0 + ln))
    lo, hi = watches[0][0], watches[-1][1]
    t = lo + rng.uniform(0.1, 0.35)
    seen = set()
    blocks = sorted(circ)
    while t < hi - 0.02:
        hit = [c for c in blocks if c[0] - 0.12 < t < c[1]]
        if hit:
            t = hit[0][1] + rng.uniform(0.1, 0.35)
            continue
        on = np.where((st < t - 0.03) & (en > t))[0]
        on = [k for k in on if k not in seen]
        if not on:
            t += 0.25
            continue
        k = on[rng.integers(len(on))]
        seen.add(k)
        el = t - st[k]
        frac = (el / (en[k] - st[k])) ** S.front
        kept = min(rng.binomial(S.raw[a + k], frac), S.limit[a + k])
        # of those, kept in the last hour before the interview
        f0 = (max(el - 1, 0) / (en[k] - st[k])) ** S.front
        last = rng.binomial(kept, 1 - f0 / frac)
        last += rng.binomial(kept - last, S.par["recall"])
        hrs = np.round(el * 4) / 4 if el >= 0.5 else max(0.05, np.round(el * 20) / 20)
        lab = [w[2] for w in watches if w[0] <= t < w[1]][0]
        out.setdefault(lab, dict(c=[], r=[]))["r"].append((kept, hrs, int(S.party[a + k]), last, t))
        t += rng.uniform(25, 30) / 60
    return out
