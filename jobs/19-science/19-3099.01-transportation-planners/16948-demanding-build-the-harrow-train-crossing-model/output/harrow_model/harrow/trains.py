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
    for a, b in zip(d, u):
        a = max(a, 0.0)
        while a < b:
            k = int(a // DAY)
            if k > days:
                break
            e = min(b, (k + 1) * DAY)
            out[k] += e - a
            a = e
    return out[:days] / 60.0
