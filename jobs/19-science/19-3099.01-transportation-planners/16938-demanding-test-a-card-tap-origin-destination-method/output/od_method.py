#!/usr/bin/env python3
"""
Card-based origin-destination method: test and recommended version.
Thornapple Valley Transit Authority, records for 20-24 April 2026.
Agreement TVTA-LTDC 2026-03, Schedule B.

What it does
  1. Runs method note v1.2 exactly as written ("as written").
  2. Runs the recommended version ("revised").
  3. Scores both against the four tests in Schedule B.
  4. Writes every figure into the results workbook, starting from the template.

How to run it
  python od_method.py --inputs <folder with the supplied files> --out od_results.xlsx
  Needs Python 3.9 or later with pandas, numpy and openpyxl. Takes about a minute.
  If LibreOffice is installed the workbook is recalculated so that the totals show in
  file previews; if not, Excel works them out when the file is opened.

To run another week
  Change the file names and the CHECKS block in SETTINGS, and the dates in the template
  title and on the Notes sheet (function write_workbook). Bus clock errors and through
  buses are worked out from the records, not typed in. If a check fails the script
  stops or prints a WARNING; do not use the figures until the cause is known.

Card numbers are used only in memory. None is written to any output.
"""
import argparse, shutil, subprocess, sys, tempfile
from copy import copy
from pathlib import Path
import numpy as np
import pandas as pd
import openpyxl
from openpyxl.styles import Font, Alignment, PatternFill, Border, Side
from openpyxl.utils import get_column_letter as L

# ------------------------------------------------------------------ SETTINGS
FILES = dict(
    taps="card_taps_2026-04-20_to_24.csv",
    events="stop_events_2026-04-20_to_24.csv",
    stops="stops.csv",
    sequence="route_stop_sequence.csv",
    survey="onboard_survey_2025_records.csv",
    apc="apc_weekday_summary_FY2026.xlsx",
    template="od_results_template.xlsx",
)
HUB = 9000                  # Cascade Transit Center
ROUTES = [10, 20, 30, 40, 50, 60, 70, 80]
NAMES = dict(zip(ROUTES, ["28th Street", "Burton - Breton", "Patterson - Airport", "Ada - Lowell",
                          "Caledonia - Middleville", "Forest Hills - Campus", "Kentwood South", "Cascade Local"]))
THROUGH = {(10, 40), (40, 10)}   # routes that share buses through the hub (rider guide, notes L and T)
PERIODS = ["AM", "MID", "PM_EVE"]        # before 9:00, 9:00 to 15:00, after 15:00
LIMIT_AS_WRITTEN = 1.0      # miles, Step 3 of note v1.2
LIMIT_REVISED = 0.5         # miles
CONNECT_SECONDS = 90        # a bus leaving sooner than this after the rider got off could not be caught
CLOCK_RANGE, CLOCK_STEP = 900, 5         # seconds searched for a farebox clock error
CLOCK_MIN_GAIN = 0.20       # only correct a clock if at least this many more taps then fit an open door
DOOR_MARGIN = 5             # seconds
SHORT_RIDE_BANDS = [0, 0.75, 1.5, 2.5, 4, 6, 9, 99]      # miles, for the survey short-ride check
SURVEY_TABLE5 = {10: 4.58, 20: 3.74, 30: 3.42, 40: 6.87, 50: 6.35, 60: 3.45, 70: 4.30, 80: 1.93}
SURVEY_TABLE5_ALL, SURVEY_TABLE6 = 4.21, 1.49
SURVEY_MONTH = "2025-10"    # row of the monthly APC summary that matches the survey
CHECKS = dict(taps=13611, boardings=23173, share=85.0, bpt=1.51, miles=3.24)   # note v1.2, section 4
FIXED_2027, FIELD_2027, FULL_2027 = 43500, 98, 1400      # survey report, section 7
DESIGN_EFFECT = 1.3         # assumption: allowance for clustering and weighting


def secs(s):
    return pd.to_timedelta(s).dt.total_seconds()


def period(sec):
    return np.where(sec < 9 * 3600, "AM", np.where(sec < 15 * 3600, "MID", "PM_EVE"))


def r2(a, b):
    return float(np.corrcoef(np.asarray(a, float).ravel(), np.asarray(b, float).ravel())[0, 1] ** 2)


# ------------------------------------------------------------------ 1 LOAD
def load(folder):
    f = Path(folder)
    t = pd.read_csv(f / FILES["taps"])
    e = pd.read_csv(f / FILES["events"])
    st = pd.read_csv(f / FILES["stops"], dtype={"zone_id": str}).set_index("stop_id")
    sq = pd.read_csv(f / FILES["sequence"])
    s = pd.read_csv(f / FILES["survey"], dtype={"origin_zone": str, "destination_zone": str})
    t["date"] = t.tap_time.str[:10]
    t["sec"] = secs(t.tap_time.str[11:])
    e["open"], e["close"] = secs(e.door_open), secs(e.door_close)
    miles = sq.set_index(["route", "direction", "stop_sequence"]).cumulative_miles.to_dict()
    e["mi"] = [miles[k] for k in zip(e.route, e.direction, e.stop_sequence)]
    e = e.sort_values(["service_date", "block_id", "open", "stop_sequence"], kind="stable").reset_index(drop=True)
    assert t.transaction_id.is_unique, "repeated transaction numbers"
    assert set(e.stop_id) <= set(st.index), "stop event at an unknown stop"
    assert (t.sec.notna() & t.vehicle_id.notna()).all(), "tap without a time or bus"
    if len(t) != CHECKS["taps"] or e.ons.sum() != CHECKS["boardings"]:
        print("WARNING: taps or APC boardings differ from CHECKS; expected if this is another week")
    return t, e, st, sq, s


def distance_table(st):
    la, lo = np.radians(st.stop_lat.values), np.radians(st.stop_lon.values)
    h = (np.sin((la[:, None] - la) / 2) ** 2
         + np.cos(la[:, None]) * np.cos(la) * np.sin((lo[:, None] - lo) / 2) ** 2)
    return 2 * 3958.8 * np.arcsin(np.sqrt(h)), {s: i for i, s in enumerate(st.index)}


# ------------------------------------------------------------------ 2 CLOCKS AND BOARDING STOP
def open_door_share(ev, x):
    """Share of tap times x that fall while the bus door was open and APC counted someone on."""
    o, c, on = ev.open.values, ev.close.values, ev.ons.values
    i = np.clip(np.searchsorted(o, x, side="right") - 1, 0, None)
    return (x >= o[i]) & (x <= c[i] + DOOR_MARGIN) & (on[i] > 0)


def find_clock_errors(t, buses):
    """For each bus, find the shift that puts the most taps inside an open door."""
    shifts = np.arange(-CLOCK_RANGE, CLOCK_RANGE + 1, CLOCK_STEP)
    rows, daily = [], []
    for v, g in t.groupby("vehicle_id"):
        hits = np.zeros(len(shifts))
        for d, h in g.groupby("date"):
            day = np.array([open_door_share(buses[(d, v)], h.sec.values + s).sum() for s in shifts])
            hits += day
            if len(h) >= 30:
                daily.append((v, d, int(shifts[np.flatnonzero(day == day.max())].mean().round())))
        share = hits / len(g)
        best = int(np.round(shifts[np.flatnonzero(share == share.max())].mean()))
        zero = share[shifts == 0][0]
        use = best if share.max() - zero >= CLOCK_MIN_GAIN else 0
        rows.append((v, len(g), g.date.nunique(), zero, share.max(), best, use))
    c = pd.DataFrame(rows, columns="vehicle taps days fit_raw fit_best best_shift shift_used".split())
    dd = pd.DataFrame(daily, columns=["vehicle", "date", "shift"]).groupby("vehicle")["shift"].agg(["min", "max"])
    return c.merge(dd, left_on="vehicle", right_index=True, how="left")


def boarding_as_written(t, buses):
    """Step 1 of v1.2: stop event whose door-open time is nearest to the tap."""
    out = np.full(len(t), -1)
    for k, ix in t.groupby(["date", "vehicle_id"]).indices.items():
        ev = buses[k]
        out[ix] = ev.index.values[np.abs(ev.open.values[None, :] - t.sec.values[ix][:, None]).argmin(1)]
    return out


def boarding_revised(t, buses, shift):
    """Correct the clock, then take the last stop whose door had opened by the tap time."""
    x = t.sec.values + t.vehicle_id.map(shift).values
    out = np.full(len(t), -1)
    for k, ix in t.groupby(["date", "vehicle_id"]).indices.items():
        ev = buses[k]
        out[ix] = ev.index.values[np.clip(np.searchsorted(ev.open.values, x[ix] + DOOR_MARGIN, side="right") - 1, 0, None)]
    return out, x


# ------------------------------------------------------------------ 3 THROUGH BUSES
def through_runs(e):
    """Join an inbound trip to the outbound trip of the partner route made next by the same block."""
    f = e.drop_duplicates(["service_date", "trip_id"])[["service_date", "block_id", "trip_id", "route", "direction"]].copy()
    g = f.groupby(["service_date", "block_id"])
    for c in ("trip_id", "route", "direction"):
        f["n_" + c] = g[c].shift(-1)
    j = f[(f.direction == "IN") & (f.n_direction == "OUT")]
    j = j[[(a, b) in THROUGH for a, b in zip(j.route, j.n_route)]]
    return {(a, b): c for a, b, c in zip(j.service_date, j.trip_id, j.n_trip_id)}


# ------------------------------------------------------------------ 4 ALIGHTING STOP
def alighting(t, e, ev_index, when, st, through, limit, revised):
    """Steps 2 and 3. Returns one row per tap, in card and time order."""
    D, ix = distance_table(st)
    trips = {k: (g.stop_id.values, g.mi.values, g.open.values, g.index.values)
             for k, g in e.groupby(["service_date", "trip_id"])}
    u = t[["card_id", "date", "vehicle_id", "transaction_id", "transfer_flag"]].copy()
    u["when"], u["ev"] = when, ev_index
    for c in ("trip_id", "route", "direction", "stop_id", "stop_sequence", "open", "close"):
        u[c] = e.loc[ev_index, c].values
    u = u.sort_values(["card_id", "date", "when", "transaction_id"], kind="stable").reset_index(drop=True)
    g = u.groupby(["card_id", "date"])
    u["taps_in_day"] = g.when.transform("size")
    u["last"] = g.cumcount(ascending=False) == 0
    u["next_when"] = g.when.shift(-1)
    target = g.stop_id.shift(-1).fillna(g.stop_id.transform("first"))
    rows = []
    for d, tr, q, b, tg, n, nx in zip(u.date, u.trip_id, u.stop_sequence, u.stop_id, target, u.taps_in_day, u.next_when):
        s, m, o, w = trips[(d, tr)]
        start, end = m[q - 1], m[-1]
        s, m, o, w = s[q:], m[q:] - start, o[q:], w[q:]
        thr = np.zeros(len(s), bool)
        if (d, tr) in through:
            s2, m2, o2, w2 = trips[(d, through[(d, tr)])]
            s, m, o, w = np.r_[s, s2[1:]], np.r_[m, m2[1:] + end - start], np.r_[o, o2[1:]], np.r_[w, w2[1:]]
            thr = np.r_[thr, np.ones(len(s2) - 1, bool)]
        if n == 1:
            rows.append((np.nan,) * 5 + ("only tap that day",)); continue
        if len(s) == 0:
            rows.append((np.nan,) * 5 + ("no later stop on the trip",)); continue
        dist = D[ix[int(tg)], [ix[k] for k in s]]
        j = int(dist.argmin())
        why = ""
        if dist[j] > limit:
            why = "no stop near the next boarding"
        elif revised and D[ix[b], ix[int(tg)]] <= dist[j]:
            why = "no stop near the next boarding"     # the ride would lead away from the target
        elif revised and nx == nx and o[j] > nx:
            why = "would arrive after the next tap"
        rows.append((np.nan,) * 5 + (why,) if why else (s[j], m[j], o[j], w[j], bool(thr[j]), ""))
    u[["al_stop", "miles", "al_time", "al_ev", "stayed"]] = pd.DataFrame([r[:5] for r in rows], dtype=float)
    u["why_not"] = [r[5] for r in rows]
    return u


# ------------------------------------------------------------------ 5 LINKED TRIPS
def link_as_written(u):
    """Step 4 of v1.2: transfer flag Y continues the trip."""
    return (u.transfer_flag == "N").cumsum().values


def link_revised(u, e):
    """A transfer is a change to a different route where the rider took the first bus that could be caught."""
    closes = {k: np.sort(g.close.values) for k, g in e.groupby(["service_date", "stop_id", "route", "direction"])}
    g = u.groupby(["card_id", "date"])
    N = {c: g[c].shift(-1) for c in ("route", "direction", "stop_id", "open")}
    change = np.zeros(len(u), bool)
    for i in np.flatnonzero((~u["last"] & u.al_stop.notna()).values):
        r, q, stop = int(u.route[i]), int(N["route"][i]), int(N["stop_id"][i])
        if r == q or ((r, q) in THROUGH and stop != HUB):
            continue                               # same line: a return trip, whatever the interval
        c = closes[(u.date[i], stop, q, N["direction"][i])]
        missed = ((c > u.al_time[i] + CONNECT_SECONDS) & (c < N["open"][i])).any()
        change[i] = not missed
    u["change_after"] = change
    starts = ~pd.Series(change).shift(1, fill_value=False)
    return starts.cumsum().values


# ------------------------------------------------------------------ 6 EXPANSION AND ZONE TABLES
def zone_table(o, d, w, zones):
    z = pd.DataFrame(dict(o=np.asarray(o), d=np.asarray(d), w=np.asarray(w, float)))
    return z.pivot_table(index="o", columns="d", values="w", aggfunc="sum").reindex(index=zones, columns=zones).fillna(0)


def simple_zone_table(u, trip, st, boardings, days, zones):
    """Steps 5 and 6 of v1.2: one factor for the system."""
    f = u.assign(trip=trip).groupby("trip").agg(o=("stop_id", "first"), d=("al_stop", lambda x: x.iloc[-1]))
    k = f.d.notna()
    z = zone_table(f.o[k].map(st.zone_id), f.d[k].astype(int).map(st.zone_id), np.ones(k.sum()), zones)
    return z / z.values.sum() * len(f) * boardings / len(u) / days


def fit_margins(seed, rows, cols, n=500):
    """Adjust a seed table until it has the given row and column totals (iterative proportional fitting)."""
    m = seed.astype(float).copy()
    for _ in range(n):
        c = m.sum(0); m *= np.divide(cols, c, out=np.zeros_like(c), where=c > 0)
        r = m.sum(1); m *= np.divide(rows, r, out=np.zeros_like(r), where=r > 0)[:, None]
    return m


def bus_runs(e, through):
    """Give every stop event a run pattern, a period and a position. Through pairs form one run."""
    second = {(k[0], v): k[1] for k, v in through.items()}
    head = [second.get((d, t), t) for d, t in zip(e.service_date, e.trip_id)]
    info = e.drop_duplicates(["service_date", "trip_id"]).set_index(["service_date", "trip_id"])
    r = e[["service_date", "trip_id", "route", "direction", "stop_id", "stop_sequence", "mi", "ons", "offs"]].copy()
    r["head"] = head
    is2 = r["head"] != r.trip_id
    n1 = e.groupby(["route", "direction"]).stop_sequence.max()
    m1 = e.groupby(["route", "direction"]).mi.max()
    hr = info.route.reindex(list(zip(r.service_date, r["head"]))).values
    r["pos"] = np.where(is2, r.stop_sequence - 1 + n1.reindex(list(zip(hr, ["IN"] * len(r)))).values - 1, r.stop_sequence - 1).astype(int)
    r["run_mi"] = np.where(is2, r.mi + m1.reindex(list(zip(hr, ["IN"] * len(r)))).values, r.mi)
    thr = pd.Series([(d, h) in through for d, h in zip(r.service_date, r["head"])])
    r["pattern"] = [f"{a} {'IN' if (t or z) else dr}{' through' if t else ''}" for a, dr, t, z in zip(hr, r.direction, thr, is2)]
    r["per"] = period(info.open.reindex(list(zip(r.service_date, r["head"]))).values)
    return r


def legs_all_riders(u, e, run, trip):
    """
    Expand card rides to all card riders, then estimate cash rides from what APC counted
    and the cards do not explain. Returns card trip weights and a table of cash rides.
    """
    u = u.assign(trip=trip, pattern=run.pattern.values[u.ev], per=run.per.values[u.ev], b=run.pos.values[u.ev])
    u["a"] = np.where(u.al_stop.notna(), run.pos.values[u.al_ev.fillna(0).astype(int)], -1)
    final = ~u.change_after            # last ride of each linked trip; only these can lack an alighting stop
    ok = u.al_stop.notna()
    u["w"] = 0.0
    u.loc[~final, "w"] = 1.0
    # rides without an alighting stop are spread over like rides: same pattern, period and stop, then wider
    need = u[final].copy()
    left = pd.Series(True, index=need.index)
    wt = pd.Series(0.0, index=need.index)
    levels = [["pattern", "per", "b"], ["pattern", "b"], ["pattern", "per"], ["pattern"]]
    pending = need.assign(m=1.0)
    for lv in levels:
        tot = pending.groupby(lv).m.sum()
        good = need[ok[need.index]].groupby(lv).size()
        fac = (tot / good.reindex(tot.index)).dropna()
        key = list(need[lv].itertuples(index=False, name=None)) if len(lv) > 1 else need[lv[0]].tolist()
        wt += np.where(ok[need.index], fac.reindex(key).fillna(0).values, 0)
        key = list(pending[lv].itertuples(index=False, name=None)) if len(lv) > 1 else pending[lv[0]].tolist()
        pending = pending[~pd.Series(key, index=pending.index).isin(fac.index)]
        if pending.empty:
            break
    assert pending.empty and abs(wt.sum() - final.sum()) < 1e-6
    u.loc[final, "w"] = wt
    cash, misfit, clipped = [], 0.0, 0.0
    for (pat, per), g in run.groupby(["pattern", "per"]):
        m = g.groupby("pos").agg(ons=("ons", "sum"), offs=("offs", "sum"), mi=("run_mi", "first"))
        stops = g.groupby("pos").stop_id.first(); k = len(m)
        c = u[(u.pattern == pat) & (u.per == per)]
        tap = np.bincount(c.b, minlength=k).astype(float)
        c = c[c.w > 0]
        off = np.bincount(c.a, weights=c.w, minlength=k)
        total = m.ons.sum() - tap.sum()
        b = np.clip(m.ons.values - tap, 0, None)
        a = np.clip(m.offs.values * m.ons.sum() / m.offs.sum() - off, 0, None)
        clipped += np.clip(tap - m.ons.values, 0, None).sum() + np.clip(off - m.offs.values, 0, None).sum()
        b, a = b * total / b.sum(), a * total / a.sum()
        allc = u[(u.pattern == pat) & (u.w > 0)]
        seed = np.zeros((k, k)); np.add.at(seed, (allc.b.values, allc.a.values), allc.w.values)
        seed = np.triu(seed + 0.5, 1)
        x = fit_margins(seed, b, a)
        misfit += np.abs(x.sum(0) - a).sum() / 2
        i, j = np.nonzero(x)
        first_route = int(pat.split()[0]); thr = "through" in pat
        hub_pos = int(np.flatnonzero(stops.values == HUB)[0])
        other = {10: 40, 40: 10}.get(first_route)
        cash.append(pd.DataFrame(dict(pattern=pat, per=per, b_stop=stops.values[i], a_stop=stops.values[j], n=x[i, j],
                                      miles=m.mi.values[j] - m.mi.values[i],
                                      route=[other if (thr and p >= hub_pos) else first_route for p in i],
                                      stayed=[thr and p < hub_pos < q for p, q in zip(i, j)])))
    return u, pd.concat(cash, ignore_index=True), dict(misfit=misfit, clipped=clipped)


def link_cash(cash, share, seed, st, zones):
    """Cash riders leave no tap, so a surveyed share of those using the hub is joined up as transfers."""
    z = st.zone_id
    out = []
    arr, dep = cash[cash.a_stop == HUB], cash[cash.b_stop == HUB]
    rest = cash[(cash.a_stop != HUB) & (cash.b_stop != HUB)]
    out.append(zone_table(rest.b_stop.map(z), rest.a_stop.map(z), rest.n, zones))
    T = 0.0
    for per in PERIODS:
        A, B = arr[arr.per == per], dep[dep.per == per]
        n = share * (A.n.sum() + B.n.sum()) / 2
        a = A.groupby("route").n.sum().reindex(ROUTES).fillna(0); b = B.groupby("route").n.sum().reindex(ROUTES).fillna(0)
        m = fit_margins(seed, (a * n / a.sum()).values, (b * n / b.sum()).values)
        T += m.sum()
        oz = A.assign(z=A.b_stop.map(z)).pivot_table(index="z", columns="route", values="n", aggfunc="sum").reindex(index=zones, columns=ROUTES).fillna(0)
        dz = B.assign(z=B.a_stop.map(z)).pivot_table(index="route", columns="z", values="n", aggfunc="sum").reindex(index=ROUTES, columns=zones).fillna(0)
        joined = (oz / oz.sum()).fillna(0).values @ m @ dz.div(dz.sum(axis=1), axis=0).fillna(0).values
        out.append(pd.DataFrame(joined, zones, zones))
        keepA, keepB = 1 - m.sum() / A.n.sum(), 1 - m.sum() / B.n.sum()
        out.append(zone_table(A.b_stop.map(z), A.a_stop.map(z), A.n * keepA, zones))
        out.append(zone_table(B.b_stop.map(z), B.a_stop.map(z), B.n * keepB, zones))
    return sum(out), T


# ------------------------------------------------------------------ 7 SURVEY
def prepare_survey(s, sq, card_miles):
    m = {k: g.set_index("stop_id").cumulative_miles.to_dict() for k, g in sq.groupby(["route", "direction"])}

    def ride(r, d, a, b):
        x = m[(r, d)]
        if b in x and x[b] > x[a]:
            return x[b] - x[a]
        return x[HUB] - x[a] + m[({10: 40, 40: 10}[r], "OUT")][b]      # stayed aboard through the hub
    s = s.copy()
    s["miles"] = [ride(*k) for k in zip(s.route_boarded, s.direction, s.board_stop_id, s.alight_stop_id)]
    s["cash"] = s.fare_payment == "Cash"
    s["w"] = s.expansion_weight                        # as reported: one per boarding
    s["w_trip"] = s.w / s.boardings_in_trip            # one per linked trip
    band = np.digitize(s.miles, SHORT_RIDE_BANDS[1:-1], right=True)
    tap = np.bincount(np.digitize(card_miles, SHORT_RIDE_BANDS[1:-1], right=True), minlength=7) / len(card_miles)
    c = ~s.cash
    sv = np.bincount(band[c], weights=s.w[c], minlength=7) / s.w[c].sum()
    ratio = sv / tap
    x = s.w / ratio[band]
    cell = [s.route_boarded, s.direction, s.period]
    s["w_fix"] = x * s.w.groupby(cell).transform("sum") / x.groupby(cell).transform("sum")
    s["w_fix_trip"] = s.w_fix / s.boardings_in_trip
    bands = pd.DataFrame(dict(lo=SHORT_RIDE_BANDS[:-1], hi=SHORT_RIDE_BANDS[1:], taps=tap, survey=sv, ratio=ratio,
                              n=np.bincount(band[c], minlength=7)))
    return s, bands


def wmean(x, w):
    return float(np.average(x, weights=w))


# ------------------------------------------------------------------ 8 RUN
def run(folder):
    t, e, st, sq, s = load(folder)
    zones = sorted(st.zone_id.unique())
    days, boardings = e.service_date.nunique(), int(e.ons.sum())
    buses = {k: g.sort_values("open", kind="stable") for k, g in e.groupby(["service_date", "vehicle_id"])}
    R = dict(zones=zones, days=days, boardings=boardings, taps=len(t), zname=st.groupby("zone_id").zone_name.first())
    sv0 = zone_table(s.origin_zone, s.destination_zone, s.expansion_weight, zones)

    # ---- as written
    ev0 = boarding_as_written(t, buses)
    a0 = alighting(t, e, ev0, t.sec.values, st, {}, LIMIT_AS_WRITTEN, False)
    tr0 = link_as_written(a0)
    z0 = simple_zone_table(a0, tr0, st, boardings, days, zones)
    R.update(a0=a0, z0=z0)
    share, bpt, mi = a0.al_stop.notna().mean() * 100, len(a0) / (a0.transfer_flag == "N").sum(), a0.miles.mean()
    ok = abs(share - CHECKS["share"]) < .05 and abs(bpt - CHECKS["bpt"]) < .005 and abs(mi - CHECKS["miles"]) < .005
    print(f"as written: {share:.1f}% alighting, {bpt:.2f} boardings per trip, {mi:.2f} miles ->",
          "agrees with note v1.2" if ok else "WARNING: does not agree with note v1.2")

    # ---- revised
    clocks = find_clock_errors(t, buses)
    shift = clocks.set_index("vehicle").shift_used
    ev1, when = boarding_revised(t, buses, shift)
    assert (e.loc[ev1, "route"].values == t.route.values).all(), "a tap fell on a bus signed for another route"
    through = through_runs(e)
    assert len(through), "no through buses found"
    u = alighting(t, e, ev1, when, st, through, LIMIT_REVISED, True)
    trip = link_revised(u, e)
    rn = bus_runs(e, through)
    u, cash, diag = legs_all_riders(u, e, rn, trip)

    # step by step effect, each with the v1.2 expansion, then the new expansion
    steps = []

    def add(name, x, tr, ztab, miles=None, per_trip=None):
        steps.append((name, x.al_stop.notna().mean(), miles or x.miles.mean(), per_trip or len(x) / len(np.unique(tr)), ztab.values.sum(), r2(ztab, sv0)))
    add("As written (v1.2)", a0, tr0, z0)
    x1 = alighting(t, e, ev1, when, st, {}, LIMIT_AS_WRITTEN, False)
    add("+ clocks corrected, open door used", x1, link_as_written(x1), simple_zone_table(x1, link_as_written(x1), st, boardings, days, zones))
    x2 = alighting(t, e, ev1, when, st, through, LIMIT_AS_WRITTEN, False)
    add("+ through buses followed", x2, link_as_written(x2), simple_zone_table(x2, link_as_written(x2), st, boardings, days, zones))
    add("+ 0.5 mile limit and sense checks", u, link_as_written(u), simple_zone_table(u, link_as_written(u), st, boardings, days, zones))
    add("+ new transfer rule", u, trip, simple_zone_table(u, trip, st, boardings, days, zones))

    # ---- survey, as reported and corrected
    s, bands = prepare_survey(s, sq, u.miles.dropna().values)
    hubc = s[s.cash & ((s.alight_stop_id == HUB) | (s.board_stop_id == HUB))]
    moved = np.where(hubc.alight_stop_id == HUB, hubc.route_after.notna(), hubc.route_before.notna())
    cash_share = wmean(moved, hubc.w_fix)
    R.update(cash_share=cash_share, cash_share_n=len(hubc))

    # ---- transfers and zone tables
    nr = u.groupby(["card_id", "date"]).route.shift(-1)
    tx = u[u.change_after].assign(to=nr[u.change_after].astype(int))
    tm = tx.groupby(["route", "to"]).size().unstack().reindex(index=ROUTES, columns=ROUTES).fillna(0)
    R["transfers"] = tm / days
    seed = tm.values + 1.0
    for i, a in enumerate(ROUTES):
        for j, b in enumerate(ROUTES):
            if a == b or (a, b) in THROUGH:
                seed[i, j] = 0
    f = u.groupby("trip").agg(o=("stop_id", "first"), d=("al_stop", lambda q: q.iloc[-1]), w=("w", "last"), date=("date", "first"))
    k = f.d.notna()
    zc = zone_table(f.o[k].map(st.zone_id), f.d[k].astype(int).map(st.zone_id), f.w[k], zones) / days
    R["card_by_day"] = {d: zone_table(g.o.map(st.zone_id), g.d.astype(int).map(st.zone_id), g.w, zones) for d, g in f[k].groupby("date")}
    zk, T = link_cash(cash, cash_share, seed, st, zones)
    zk = zk / days
    z1 = zc + zk
    card_trips, cash_trips = len(f), cash.n.sum() - T
    assert abs(z1.values.sum() * days - card_trips - cash_trips) < 1 and abs(cash.n.sum() + len(u) - boardings) < 1e-3
    R.update(u=u, cash=cash, zc=zc, zk=zk, z1=z1, clocks=clocks, through=len(through) / days, diag=diag,
             card_trips=card_trips / days, cash_trips=cash_trips / days, cash_transfers=T / days,
             bpt_card=len(u) / card_trips, bpt_cash=cash.n.sum() / cash_trips, bpt_all=boardings / (card_trips + cash_trips))

    # ---- average trip length, all riders, credited to the route boarded
    rides = pd.concat([u.loc[u.w > 0, ["route", "miles", "w"]], cash.rename(columns={"n": "w"})[["route", "miles", "w"]]])
    R["len_all"] = rides.groupby("route").apply(lambda g: wmean(g.miles, g.w), include_groups=False)
    R["len_all_total"] = wmean(rides.miles, rides.w)
    R["len_card"] = u[u.w > 0].groupby("route").apply(lambda g: wmean(g.miles, g.w), include_groups=False)
    R["len_card_total"] = wmean(u.miles[u.w > 0], u.w[u.w > 0])
    R["len_cash"] = cash.groupby("route").apply(lambda g: wmean(g.miles, g.n), include_groups=False)
    R["len_cash_total"] = wmean(cash.miles, cash.n)
    add("+ cash riders estimated from APC (revised method)", u, trip, z1, R["len_all_total"], R["bpt_all"])
    R["steps"] = steps
    R["stayed_card"] = u[u.stayed == 1].groupby("route").size() / days
    R["stayed_cash"] = cash[cash.stayed].groupby("route").n.sum() / days

    # ---- how often APC saw someone get off where the method says they did (not used by the card steps)
    def seen(x):
        k = x.al_ev.notna()
        return float((e.loc[x.al_ev[k].astype(int), "offs"].values > 0).mean())
    R["seen0"], R["seen1"] = seen(a0), seen(u)
    moved_stop = pd.DataFrame(dict(t=t.vehicle_id.map(shift).values != 0, c=e.loc[ev0, "stop_id"].values != e.loc[ev1, "stop_id"].values))
    R["wrong_stop"] = moved_stop.groupby("t").c.agg(["sum", "size"])

    # ---- does the cash estimate work? Hide the cards' alighting stops, estimate them the same way, compare
    R["cash_test"] = cash_test(u, rn, st, zones, seed)

    # ---- APC yardsticks
    e["next"] = e.groupby(["service_date", "trip_id"]).mi.shift(-1)
    pm = (e.departing_load * (e.next - e.mi)).groupby(e.route).sum()
    R["apc_week"] = pd.DataFrame(dict(b=e.groupby("route").ons.sum(), pm=pm)) / days
    wb = openpyxl.load_workbook(Path(folder) / FILES["apc"], data_only=False)
    m = pd.DataFrame([[c.value for c in r] for r in wb["Weekday by month"].iter_rows(min_row=5)], columns="month wd route name b pm op".split())
    R["apc_month"] = m[m.month == SURVEY_MONTH].set_index("route")[["b", "pm"]]
    q = pd.DataFrame([[c.value for c in r] for r in wb["2025 benchmark"].iter_rows(min_row=5)], columns="no date trip route mb ab mp ap".split())
    q = q[pd.to_numeric(q.no, errors="coerce").notna()]
    R["ridecheck"] = dict(n=len(q), b=q.ab.sum() / q.mb.sum(), pm=q.ap.sum() / q.mp.sum(), miles=q.mp.sum() / q.mb.sum())

    # ---- survey results three ways
    R["survey"] = s; R["bands"] = bands
    S = {}
    for name, wb_, wt_ in (("as reported", "w", "w"), ("per trip", "w", "w_trip"), ("per trip, short rides restored", "w_fix", "w_fix_trip")):
        S[name] = dict(z=zone_table(s.origin_zone, s.destination_zone, s[wt_], zones),
                       miles=wmean(s.miles, s[wb_]), byroute=s.groupby("route_boarded").apply(lambda g: wmean(g.miles, g[wb_]), include_groups=False),
                       bpt=wmean(s.boardings_in_trip, s.w) if name == "as reported" else s[wb_].sum() / s[wt_].sum(),
                       bpt_card=s[wb_][~s.cash].sum() / s[wt_][~s.cash].sum(), bpt_cash=s[wb_][s.cash].sum() / s[wt_][s.cash].sum(),
                       cash=s[wb_][s.cash].sum() / s[wb_].sum())
    R["S"] = S
    sc = s[s.cash]
    R["cash_r2"] = r2(zk, zone_table(sc.origin_zone, sc.destination_zone, sc.w_fix_trip, zones))
    R["apc"] = e.groupby("route").ons.sum() / days
    return R


def cash_test(u, rn, st, zones, seed):
    """
    Pretend cards leave no alighting record. Give the cash procedure only card boardings and alightings by
    stop, with a flat starting table, and compare its zone table with the one built from the taps themselves.
    """
    out = []
    for (pat, per), g in u[u.w > 0].groupby(["pattern", "per"]):
        stops = rn[(rn.pattern == pat)].groupby("pos").stop_id.first().values; k = len(stops)
        x = fit_margins(np.triu(np.ones((k, k)), 1), np.bincount(g.b, weights=g.w, minlength=k), np.bincount(g.a, weights=g.w, minlength=k))
        i, j = np.nonzero(x); fr = int(pat.split()[0]); h = int(np.flatnonzero(stops == HUB)[0]); thr = "through" in pat
        out.append(pd.DataFrame(dict(per=per, b_stop=stops[i], a_stop=stops[j], n=x[i, j],
                                     route=[{10: 40, 40: 10}[fr] if thr and p >= h else fr for p in i])))
    c = pd.concat(out)
    hub = (c.n[c.a_stop == HUB].sum() + c.n[c.b_stop == HUB].sum()) / 2
    flat = (seed > 0).astype(float)
    est, _ = link_cash(c, u.change_after.sum() / hub, flat, st, zones)
    f = u.groupby("trip").agg(o=("stop_id", "first"), d=("al_stop", lambda q: q.iloc[-1]), w=("w", "last"))
    f = f[f.d.notna()]
    act = zone_table(f.o.map(st.zone_id), f.d.astype(int).map(st.zone_id), f.w, zones)
    return dict(r2=r2(est, act), moved=float(np.abs(est - act).values.sum() / 2 / act.values.sum()))


# ------------------------------------------------------------------ 9 WORKBOOK
THIN = Side(style="thin", color="FFBFC8CE")
BOX = Border(left=THIN, right=THIN, top=THIN, bottom=THIN)


def put(ws, cell, v, fmt=None, bold=False, wrap=False, box=True, align=None):
    c = ws[cell]
    c.value = v
    c.font = Font(name="Calibri", size=11, bold=bold)
    if box:
        c.border = BOX
    if fmt:
        c.number_format = fmt
    if wrap or align:
        c.alignment = Alignment(wrap_text=wrap, vertical="top", horizontal=align)
    return c


def title(ws, text, row=1):
    c = ws.cell(row, 1, text); c.font = Font(name="Cambria", size=13 if row == 1 else 12, bold=True)


def header(ws, row, names, start=1, height=None):
    for j, n in enumerate(names, start):
        c = ws.cell(row, j, n)
        c.font = Font(name="Cambria", size=11, bold=True, color="FFFFFFFF")
        c.fill = PatternFill("solid", fgColor="FF1F4E5F")
        c.alignment = Alignment(wrap_text=True, horizontal="center", vertical="center")
        c.border = BOX
    if height:
        ws.row_dimensions[row].height = height


def table(ws, row, names, rows, fmts=None, height=None):
    header(ws, row, names, height=height)
    for i, r in enumerate(rows, row + 1):
        for j, v in enumerate(r, 1):
            put(ws, f"{L(j)}{i}", v, fmts[j - 1] if fmts else None, wrap=isinstance(v, str) and not v.startswith("="))
    return row + len(rows) + 1


def widths(ws, w):
    for j, x in enumerate(w, 1):
        ws.column_dimensions[L(j)].width = x


def note(ws, row, text, span=8, lines=2):
    c = ws.cell(row, 1, text); c.font = Font(name="Calibri", size=10, italic=True)
    ws.merge_cells(start_row=row, start_column=1, end_row=row, end_column=span)
    c.alignment = Alignment(wrap_text=True, vertical="top"); ws.row_dimensions[row].height = 14 * lines


def zone_block(ws, row, text, z, R):
    title(ws, text, row)
    header(ws, row + 1, ["From zone", "Name"] + R["zones"] + ["Total"])
    for i, o in enumerate(R["zones"], row + 2):
        put(ws, f"A{i}", o); put(ws, f"B{i}", R["zname"][o])
        for j, d in enumerate(R["zones"], 3):
            put(ws, f"{L(j)}{i}", round(float(z.loc[o, d]), 2), "#,##0")
        put(ws, f"N{i}", f"=SUM(C{i}:M{i})", "#,##0", bold=True)
    t = row + 2 + len(R["zones"])
    put(ws, f"B{t}", "Total", bold=True)
    for j in range(3, 15):
        put(ws, f"{L(j)}{t}", f"=SUM({L(j)}{row + 2}:{L(j)}{t - 1})", "#,##0", bold=True)
    return t + 2


def survey_sample(R, cash_n, card_n, least=25):
    """Share questionnaires among routes by cash boardings and by taps, with a minimum on each route."""
    out = {}
    tap = R["u"].groupby("route").size() / R["days"]
    for k, n, base in (("cash", cash_n, R["apc"] - tap), ("card", card_n, tap)):
        fixed = pd.Series(False, index=base.index)
        while True:
            x = base.where(~fixed, 0) / base[~fixed].sum() * (n - least * fixed.sum())
            x[fixed] = least
            if (x >= least - 1e-9).all():
                break
            fixed |= x < least
        f = np.floor(x + 1e-9)
        f[(x - f).sort_values(ascending=False).index[: int(round(n - f.sum()))]] += 1
        out[k] = f.astype(int)
    return out


def write_workbook(R, folder, out):
    wb = openpyxl.load_workbook(Path(folder) / FILES["template"])
    zones, u, a0, S = R["zones"], R["u"], R["a0"], R["S"]
    sr, st_, sf = S["as reported"], S["per trip"], S["per trip, short rides restored"]

    # ---- template sheet 1
    ws = wb["Zone OD"]
    for i, o in enumerate(zones, 4):
        assert str(ws[f"A{i}"].value) == o
        for j, d in enumerate(zones, 3):
            ws[f"{L(j)}{i}"] = round(float(R["z1"].loc[o, d]), 2)
    note(ws, 17, "Revised method. Card riders from taps; riders who did not tap (treated as cash) estimated from APC counts. Cells are shown "
                 "rounded, so a total can differ by 1 from the sum of the figures displayed. Treat any cell under 10 as indicative only (sheet Cell reliability). "
                 "The card and cash parts, the table as written and the survey tables are on sheet Zone tables compared.", 14, 3)

    # ---- template sheet 2
    ws = wb["Routes"]
    tap = u.groupby("route").size() / R["days"]
    s0 = a0.groupby("route").al_stop.apply(lambda x: x.notna().mean()) * 100
    s1 = u.groupby("route").al_stop.apply(lambda x: x.notna().mean()) * 100
    m0 = a0.groupby("route").miles.mean()
    extra = ["Revised against 2025 survey, as reported (%)", "2025 survey, short rides restored (miles)",
             "Revised against survey, short rides restored (%)", "Boardings with no tap (%)",
             "Average trip length, card riders (miles)", "Average trip length, cash riders, estimated (miles)"]
    for j, n in enumerate(extra, 10):
        h = ws.cell(3, j, n); src = ws["I3"]
        h.font, h.fill, h.alignment, h.border = copy(src.font), copy(src.fill), copy(src.alignment), copy(src.border)
        ws.column_dimensions[L(j)].width = 17
    for j in range(4, 10):
        ws.column_dimensions[L(j)].width = 16
    ws.row_dimensions[3].height = 78
    for i, r in enumerate(ROUTES, 4):
        assert ws[f"A{i}"].value == r
        vals = [round(R["apc"][r], 1), round(tap[r], 1), s0[r], s1[r], m0[r], R["len_all"][r], SURVEY_TABLE5[r],
                f"=(H{i}/I{i}-1)*100", sf["byroute"][r], f"=(H{i}/K{i}-1)*100", f"=(1-D{i}/C{i})*100", R["len_card"][r], R["len_cash"][r]]
        for j, v in enumerate(vals, 3):
            ws.cell(i, j, v if isinstance(v, (str, int)) else float(v))
    ws["C12"], ws["D12"] = "=SUM(C4:C11)", "=SUM(D4:D11)"
    ws["E12"], ws["F12"] = "=SUMPRODUCT(D4:D11,E4:E11)/D12", "=SUMPRODUCT(D4:D11,F4:F11)/D12"
    ws["G12"], ws["H12"] = "=SUMPRODUCT(D4:D11,E4:E11,G4:G11)/SUMPRODUCT(D4:D11,E4:E11)", "=SUMPRODUCT(C4:C11,H4:H11)/C12"
    ws["I12"], ws["J12"], ws["K12"] = SURVEY_TABLE5_ALL, "=(H12/I12-1)*100", float(sf["miles"])
    ws["L12"], ws["M12"] = "=(H12/K12-1)*100", "=(1-D12/C12)*100"
    ws["N12"], ws["O12"] = "=SUMPRODUCT(D4:D11,N4:N11)/D12", "=((C12*H12)-(D12*N12))/(C12-D12)"
    fm = ["#,##0", "#,##0", "0.0", "0.0", "0.00", "0.00", "0.00", "0", "0.00", "0", "0", "0.00", "0.00"]
    for i in range(4, 13):
        for j, f in enumerate(fm, 3):
            c = ws.cell(i, j); c.number_format = f; c.border = BOX
            if j > 9:
                c.font = Font(name="Calibri", size=11)
            if i == 12:
                c.font = Font(name="Calibri", size=11, bold=True)
    note(ws, 14, "Average trip length is miles ridden per boarding, credited to the route boarded. As written: riders who tapped only. Revised: all riders. "
                 "A rider who stays aboard through Cascade Transit Center is credited to the first route for the whole ride. Columns J to O are additions to the template.", 12, 3)

    # ---- template sheet 3
    ws = wb["Route transfers"]
    for i, a in enumerate(ROUTES, 4):
        for j, b in enumerate(ROUTES, 2):
            ws.cell(i, j, round(float(R["transfers"].loc[a, b]), 1)).number_format = "#,##0.0"
        put(ws, f"J{i}", f"=SUM(B{i}:I{i})", "#,##0.0", bold=True)
    header(ws, 3, ["Total"], 10)
    put(ws, "A12", "Total", bold=True)
    for j in range(2, 11):
        put(ws, f"{L(j)}12", f"=SUM({L(j)}4:{L(j)}11)", "#,##0.0", bold=True)
    title(ws, "Riders who stay aboard between Routes 10 and 40, average weekday (not transfers)", 15)
    table(ws, 16, ["From route", "To route", "Card riders", "Cash, est.", "All"],
          [[a, b, round(float(R["stayed_card"][a]), 1), round(float(R["stayed_cash"][a]), 1), f"=C{i}+D{i}"] for i, (a, b) in ((17, (10, 40)), (18, (40, 10)))],
          [None, None, "#,##0.0", "#,##0.0", "#,##0.0"])
    note(ws, 20, "Counts of riders who tapped; not expanded. Cash transfers are estimated only as a total (sheet Cash riders). No rider was seen changing between "
                 "Routes 10 and 40: those riders use the through buses.", 10, 2)

    # ---- template sheet 4
    ws = wb["Protocol tests"]
    d0 = {r: m0[r] / SURVEY_TABLE5[r] - 1 for r in ROUTES}; d1 = {r: R["len_all"][r] / SURVEY_TABLE5[r] - 1 for r in ROUTES}
    df = {r: R["len_all"][r] / sf["byroute"][r] - 1 for r in ROUTES}
    out0, out1 = sum(abs(x) > .10 for x in d0.values()), sum(abs(x) > .10 for x in d1.values())
    b0 = len(a0) / (a0.transfer_flag == "N").sum(); b1 = R["bpt_all"]
    r0, r1 = r2(R["z0"], sr["z"]), r2(R["z1"], sr["z"])
    yes = lambda t: "Yes" if t else "No"
    T = [
        (f"{a0.al_stop.notna().mean():.1%}", yes(a0.al_stop.notna().mean() >= .75), f"{u.al_stop.notna().mean():.1%}", yes(u.al_stop.notna().mean() >= .75),
         f"APC recorded somebody getting off at the stop assigned for {R['seen0']:.1%} of these taps as written and {R['seen1']:.1%} revised."),
        (f"{out0} of 8 routes outside; {min(d0.values()):+.0%} to {max(d0.values()):+.0%}", yes(out0 == 0),
         f"{out1} of 8 routes outside; {min(d1.values()):+.0%} to {max(d1.values()):+.0%}", yes(out1 == 0),
         f"The survey figure is too high: {SURVEY_TABLE5_ALL} miles against {R['apc_month'].pm.sum() / R['apc_month'].b.sum():.2f} counted by APC in the same month, because short-distance riders were "
         f"much less likely to complete it. Against the survey with short rides restored, {sum(abs(x) > .10 for x in df.values())} of 8 routes are outside ({min(df.values()):+.0%} to {max(df.values()):+.0%})."),
        (f"{b0:.2f} against {SURVEY_TABLE6} ({b0 - SURVEY_TABLE6:+.2f})", yes(abs(b0 - SURVEY_TABLE6) <= .05), f"{b1:.2f} against {SURVEY_TABLE6} ({b1 - SURVEY_TABLE6:+.2f})", yes(abs(b1 - SURVEY_TABLE6) <= .05),
         f"Table 6 averages over boardings, so two-bus trips count twice. Counted per trip the same records give {st_['bpt']:.2f}, and {sf['bpt']:.2f} with short rides restored. "
         f"As written passes only because the farebox flag makes a matching error. Revised, card riders {R['bpt_card']:.2f}, cash riders {R['bpt_cash']:.2f}."),
        (f"R² = {r0:.2f}", yes(r0 >= .8), f"R² = {r1:.2f}", yes(r1 >= .8),
         f"The survey table also counts two-bus trips twice. Per trip: {r2(R['z0'], st_['z']):.2f} as written, {r2(R['z1'], st_['z']):.2f} revised. Per trip with short rides restored: "
         f"{r2(R['z0'], sf['z']):.2f} as written, {r2(R['z1'], sf['z']):.2f} revised."),
    ]
    for i, (a, b, c, d, h) in enumerate(T, 4):
        for col, v in zip("DEFGH", (a, b, c, d, h)):
            ws[f"{col}{i}"] = v
        for col in "ABCDEFGH":
            ws[f"{col}{i}"].alignment = Alignment(wrap_text=True, vertical="top")
        ws.row_dimensions[i].height = [34, 80, 80, 66][i - 4]
    R["tests"] = T

    # ---- added: zone tables compared
    ws = wb.create_sheet("Zone tables compared"); widths(ws, [11, 22] + [7] * 11 + [9])
    row = 1
    for tx, z in (("Revised method: card riders (taps)", R["zc"]), ("Revised method: cash riders (estimated from APC counts)", R["zk"]),
                  ("Method as written: all riders", R["z0"]), ("2025 survey, boarding weight as Schedule B test 4", sr["z"]),
                  ("2025 survey, one count per linked trip", st_["z"]), ("2025 survey, one count per linked trip, short rides restored", sf["z"])):
        row = zone_block(ws, row, tx, z, R)
        if row in (31, 61):
            ws.row_breaks.append(openpyxl.worksheet.pagebreak.Break(id=row - 1))

    # ---- added: effect of each change
    ws = wb.create_sheet("Effect of each change"); widths(ws, [50, 15, 15, 15, 15, 15])
    title(ws, "Effect of each change to the method, added one after another")
    table(ws, 3, ["Version", "Taps given an alighting stop", "Miles per boarding", "Boardings per linked trip", "Linked trips per weekday", "R², test 4"],
          [[n, float(a), float(b), float(c), float(d), float(e)] for n, a, b, c, d, e in R["steps"]], [None, "0.0%", "0.00", "0.00", "#,##0", "0.00"], 48)
    note(ws, 12, "Rows 1 to 5 use the single expansion factor of v1.2 and show miles and boardings per trip for card riders. The last row covers all riders.", 6, 2)
    title(ws, "Taps without an alighting stop, revised method", 14)
    why = u.why_not[u.why_not != ""].value_counts()
    end = table(ws, 15, ["Reason", "Taps in the week", "Share of taps"], [[k, int(v), v / len(u)] for k, v in why.items()], [None, "#,##0", "0.0%"], 32)
    title(ws, "Transfer flag against the new transfer rule (card taps in the week)", end + 1)
    was = u.groupby(["card_id", "date"]).change_after.shift(1, fill_value=False).astype(bool); fl = u.transfer_flag == "Y"
    R["flag"] = dict(both=int((fl & was).sum()), flag_only=int((fl & ~was).sum()), rule_only=int((~fl & was).sum()))
    table(ws, end + 2, ["", "Taps"], [["Flag Y and a true transfer", R["flag"]["both"]], ["Flag Y but a new trip (nearly all are the same line back)", R["flag"]["flag_only"]],
                                       ["Flag N but a true transfer (free period had run out)", R["flag"]["rule_only"]]], [None, "#,##0"])

    # ---- added: trip length check
    ws = wb.create_sheet("Trip length check"); widths(ws, [26, 14, 14, 14, 14, 14, 14])
    title(ws, "Average trip length against passenger counters (miles per boarding)")
    aw, am, s = R["apc_week"], R["apc_month"], R["survey"]
    wt = R["apc"]
    rows = []
    for nm, rs_ in [(f"{r} {NAMES[r]}", [r]) for r in ROUTES if r not in (10, 40)] + [("10 and 40 together", [10, 40]), ("All routes", ROUTES)]:
        k = s.route_boarded.isin(rs_)
        rows.append([nm, wmean(s.miles[k], s.w[k]), wmean(s.miles[k], s.w_fix[k]), float(am.pm[rs_].sum() / am.b[rs_].sum()),
                     float((R["len_all"][rs_] * wt[rs_]).sum() / wt[rs_].sum()), float(aw.pm[rs_].sum() / aw.b[rs_].sum())])
    R["lencheck"] = rows
    table(ws, 3, ["Route", "2025 survey as reported", "2025 survey, short rides restored", f"APC, October 2025", "Revised method, April 2026", "APC, test week"], rows, [None] + ["0.00"] * 5, 48)
    note(ws, 13, "APC credits miles to the route on the bus sign; the survey and the method credit them to the route boarded. Routes 10 and 40 share through buses, so APC can only be compared for the two together. "
                 "The last two columns agree by construction, because the cash estimate is fitted to APC boardings and alightings; they are not independent evidence.", 7, 4)
    rc = R["ridecheck"]
    note(ws, 15, f"Manual ride checks, October 2025 ({rc['n']} bus trips): APC recorded {rc['b']:.1%} of boardings and {rc['pm']:.1%} of passenger miles.", 7, 2)

    # ---- added: survey short rides
    ws = wb.create_sheet("Survey short rides"); widths(ws, [24, 15, 15, 15, 15, 15])
    title(ws, "Who the 2025 survey missed: card riders by length of ride")
    table(ws, 3, ["Miles ridden on the bus", "Taps, April 2026", "Survey, card riders", "Survey share / tap share", "Survey questionnaires"],
          [[f"{b.lo:g} to {b.hi:g}" if b.hi < 99 else f"over {b.lo:g}", b.taps, b.survey, b.ratio, int(b.n)] for b in R["bands"].itertuples()],
          [None, "0.0%", "0.0%", "0.00", "#,##0"], 48)
    note(ws, 12, "If the survey had reached all riders equally the fourth column would be 1.00 throughout. The correction divides each survey weight by this ratio and then restores the route, direction and period totals.", 6, 3)
    title(ws, "Survey results under three weightings", 14)
    end = table(ws, 15, ["", "As reported", "One count per trip", "One count per trip, short rides restored"],
                [["Boardings per linked trip", sr["bpt"], float(st_["bpt"]), float(sf["bpt"])], ["  card riders", None, float(st_["bpt_card"]), float(sf["bpt_card"])],
                 ["  cash riders", None, float(st_["bpt_cash"]), float(sf["bpt_cash"])], ["Miles per boarding", sr["miles"], st_["miles"], sf["miles"]],
                 ["Cash share of boardings", float(sr["cash"]), float(st_["cash"]), float(sf["cash"])]], [None, "0.00", "0.00", "0.00"], 62)
    for j in "BCD":
        ws[f"{j}{end - 1}"].number_format = "0.0%"
    title(ws, "Rider characteristics (share of linked trips unless marked)", end + 1)
    rows = []
    for c, lab in (("trip_purpose", "Purpose"), ("access_mode", "Access"), ("vehicle_available", "Vehicle available"), ("household_income", "Income")):
        for v in sorted(s[c].unique()):
            k = s[c] == v
            rows.append([f"{lab}: {v}", s.w[k].sum() / s.w.sum(), s.w_trip[k].sum() / s.w_trip.sum(), s.w_fix_trip[k].sum() / s.w_fix_trip.sum(),
                         s.w_fix_trip[k & s.cash].sum() / s.w_fix_trip[s.cash].sum(), s.w_fix_trip[k & ~s.cash].sum() / s.w_fix_trip[~s.cash].sum()])
    R["chars"] = {r[0]: r[1:] for r in rows}
    table(ws, end + 2, ["", "As reported (share of boardings)", "One count per trip", "Short rides restored", "  of which cash riders", "  of which card riders"], rows, [None] + ["0.0%"] * 5, 48)

    # ---- added: cash riders
    ws = wb.create_sheet("Cash riders"); widths(ws, [62, 16, 16, 16])
    title(ws, "Card and cash riders, average weekday, revised method")
    nc, nk = R["taps"] / R["days"], (R["boardings"] - R["taps"]) / R["days"]
    table(ws, 3, ["", "Card", "Cash (no tap)", "All"],
          [["Boardings", nc, nk, "=B4+C4"], ["Transfers", "=B4-B6", "=C4-C6", "=D4-D6"], ["Linked trips", R["card_trips"], float(R["cash_trips"]), "=B6+C6"],
           ["Boardings per linked trip", "=B4/B6", "=C4/C6", "=D4/D6"], ["Miles per boarding", R["len_card_total"], R["len_cash_total"], "=(B4*B8+C4*C8)/D4"]],
          [None, "#,##0", "#,##0", "#,##0"])
    for i in (7, 8):
        for c in "BCD":
            ws[f"{c}{i}"].number_format = "0.00"
    ct = R["cash_test"]
    table(ws, 11, ["Settings and checks of the cash estimate", "Value"],
          [["Share of cash riders using Cascade Transit Center who are transferring (2025 survey, short rides restored)", float(R["cash_share"])],
           ["  questionnaires behind that share", R["cash_share_n"]],
           ["Linked trips per weekday if that share were 5 points lower", float(R["card_trips"] + nk - R["cash_transfers"] * (R["cash_share"] - .05) / R["cash_share"])],
           ["Linked trips per weekday if it were 5 points higher", float(R["card_trips"] + nk - R["cash_transfers"] * (R["cash_share"] + .05) / R["cash_share"])],
           ["Check: same procedure tried on card riders with their alighting stops hidden, R² with the true zone table", ct["r2"]],
           ["  share of trips put in the wrong cell in that trial", ct["moved"]],
           ["Cash zone table against survey cash riders, short rides restored, R²", R["cash_r2"]]],
          [None, "0.00"])
    for i, f in ((12, "0.0%"), (13, "#,##0"), (14, "#,##0"), (15, "#,##0"), (16, "0.000"), (17, "0.0%")):
        ws[f"B{i}"].number_format = f

    # ---- added: clocks
    ws = wb.create_sheet("Bus clocks"); widths(ws, [10, 12, 10, 18, 18, 20, 20])
    title(ws, "Farebox clock against vehicle location clock, by bus")
    table(ws, 3, ["Bus", "Taps in the week", "Days used", "Taps that fit an open door, clocks as found", "Same, best shift", "Shift applied to tap time (seconds)", "Farebox clock"],
          [[int(c.vehicle), int(c.taps), int(c.days), c.fit_raw, c.fit_best, int(c.shift_used),
            "correct" if c.shift_used == 0 else f"{abs(c.shift_used) // 60} min {abs(c.shift_used) % 60:02d} s {'fast' if c.shift_used < 0 else 'slow'}"] for c in R["clocks"].itertuples()],
          [None, "#,##0", None, "0.0%", "0.0%", "0", None], 62)
    note(ws, 31, "The same shift was found on every day the bus ran with 30 or more taps, to within 5 seconds. The three buses kept to the timetable as well as the rest by the vehicle location clock, so it is the farebox clock that is wrong.", 7, 3)

    # ---- added: reliability
    ws = wb.create_sheet("Cell reliability"); widths(ws, [11, 22] + [7] * 11 + [9])
    title(ws, "How far each zone cell can be relied on: A 50 or more trips, B 10 to 50, C under 10 (indicative only)")
    header(ws, 3, ["From zone", "Name"] + zones)
    col = dict(A="FFCFE5D6", B="FFFFF2CC", C="FFF4D6D2")
    for i, o in enumerate(zones, 4):
        put(ws, f"A{i}", o); put(ws, f"B{i}", R["zname"][o])
        for j, d in enumerate(zones, 3):
            v = R["z1"].loc[o, d]; g = "A" if v >= 50 else "B" if v >= 10 else "C"
            put(ws, f"{L(j)}{i}", g, align="center").fill = PatternFill("solid", fgColor=col[g])
    v = R["z1"].values.ravel(); day = np.array([x.values for x in R["card_by_day"].values()])
    half = 1.96 * day.std(0, ddof=1).ravel() / np.sqrt(len(day)); mean = day.mean(0).ravel()
    rows = []
    for g, lo, hi in (("A", 50, 1e9), ("B", 10, 50), ("C", 0, 10)):
        k = (v >= lo) & (v < hi); q = k & (mean > 0)
        rows.append([g, int(k.sum()), v[k].sum() / v.sum(), float(np.median(half[q] / mean[q]))])
    R["relia"] = rows
    table(ws, 17, ["Class", "Number of cells", "Share of trips", "Day-to-day margin"], rows, [None, None, "0%", "0%"], 62)
    for c in "CD":
        ws[f"{c}17"].font = Font(name="Cambria", size=8, bold=True, color="FFFFFFFF")
    note(ws, 22, "Margin: half-width of a 95% interval for the five-day average, card riders only, from differences between the five days. It does not cover error in the cash estimate, nor change from one season to another.", 14, 2)

    # ---- added: survey options
    ws = wb.create_sheet("2027 survey options"); widths(ws, [42, 14, 14, 14, 14, 16, 16, 16])
    title(ws, "October 2027 on-board survey: size, cost and precision")
    for i, (a, b, f) in enumerate((("Fixed cost", FIXED_2027, "$#,##0"), ("Field cost per usable questionnaire", FIELD_2027, "$#,##0"), ("Allowance for clustering and weighting", DESIGN_EFFECT, "0.0"),
                                   ("Cash share of linked trips", float(R["cash_trips"] / (R["cash_trips"] + R["card_trips"])), "0%")), 3):
        put(ws, f"A{i}", a, wrap=True); put(ws, f"B{i}", b, f)
    header(ws, 8, ["Option", "Cash riders", "Card riders", "Total", "Cost", "Margin, all riders (points)", "Margin, cash riders (points)", "Margin, card riders (points)"], height=48)
    full_cash = int(round(FULL_2027 * .36))
    for i, (n, a, b) in enumerate((("Cancel", 0, 0), ("400 questionnaires", 235, 165), ("600, recommended", 350, 250), ("800 questionnaires", 465, 335), ("Full survey as planned", full_cash, FULL_2027 - full_cash)), 9):
        put(ws, f"A{i}", n, bold="recomm" in n); put(ws, f"B{i}", a, "#,##0"); put(ws, f"C{i}", b, "#,##0"); put(ws, f"D{i}", f"=B{i}+C{i}", "#,##0")
        put(ws, f"E{i}", f"=IF(D{i}=0,0,$B$3+$B$4*D{i})", "$#,##0")
        if a:
            put(ws, f"F{i}", f"=196*SQRT($B$5*0.25*($B$6^2/B{i}+(1-$B$6)^2/C{i}))", "0.0"); put(ws, f"G{i}", f"=196*SQRT($B$5*0.25/B{i})", "0.0"); put(ws, f"H{i}", f"=196*SQRT($B$5*0.25/C{i})", "0.0")
        else:
            for c in "FGH":
                put(ws, f"{c}{i}", "none", align="right")
    note(ws, 15, "Margin: 95% interval for a share near 50 percent. The full survey is split by payment as in 2025 (36 percent cash). Unit costs are from the 2025 survey report, section 7; the contractor should confirm "
                 "the field cost when questionnaires are set by type of payment.", 8, 3)
    title(ws, "Recommended 600 questionnaires by route", 17)
    q = survey_sample(R, 350, 250); R["sample"] = q
    table(ws, 18, ["Route", "Cash riders", "Card riders", "Total"], [[f"{r} {NAMES[r]}", int(q["cash"][r]), int(q["card"][r]), f"=B{i}+C{i}"] for i, r in enumerate(ROUTES, 19)])
    put(ws, "A27", "All", bold=True)
    for c in "BCD":
        put(ws, f"{c}27", f"=SUM({c}19:{c}26)", bold=True)
    note(ws, 29, "Shared out by cash boardings (APC less taps) and by taps, with at least 25 of each on every route.", 8, 1)

    # ---- added: notes
    ws = wb.create_sheet("Notes"); widths(ws, [28, 105])
    title(ws, "Sources, definitions and assumptions")
    rows = [
        ("Produced by", "od_method.py from the files supplied with the request of 17 August 2026. Every figure in this workbook is written by the script."),
        ("Week", f"Weekdays 20-24 April 2026: {R['taps']:,} taps on {u.card_id.nunique():,} cards and {R['boardings']:,} APC boardings. Averages are the five-day total divided by five."),
        ("As written", "Method note v1.2. The script reproduces the note's published results: 85.0 percent of taps with an alighting stop, 1.51 boardings per linked trip, 3.24 miles per boarding."),
        ("Revised", "Clock errors corrected bus by bus; boarding stop taken from the open-door interval; riders followed through Cascade Transit Center on Route 10/40 through buses; distance limit 0.5 mile; "
                    "a transfer is a change of route on the first bus that could be caught; cash riders estimated separately from APC counts."),
        ("Cash riders", "A boarding with no tap is treated as cash. It may include children riding free and riders who did not pay or tap; the files do not separate them."),
        ("Last ride of the day", "Assumed to end near the first boarding stop of the day, as in v1.2."),
        ("Cash transfers", f"The share of cash riders at Cascade Transit Center who are changing buses is taken from {R['cash_share_n']} cash questionnaires in the 2025 survey. It cannot be found from taps or counts."),
        ("Survey, as reported", "Expansion weight as supplied. One count per boarding."),
        ("Survey, per trip", "Expansion weight divided by boardings in the trip, so that a two-bus trip counts once."),
        ("Survey, short rides restored", "Weights further adjusted so that card riders in the survey have the same spread of ride lengths as the taps; the same adjustment is applied to cash riders by length of ride. Survey of October 2025, taps of April 2026."),
        ("Card numbers", "No card number, hashed or otherwise, appears in this workbook (Schedule B, section 6)."),
    ]
    table(ws, 3, ["Item", "Note"], rows)
    for i, r in enumerate(rows, 4):
        ws.row_dimensions[i].height = 15.5 * (len(r[1]) // 108 + 1)

    for ws in wb:
        ws.page_setup.orientation = "landscape"; ws.page_setup.fitToWidth = 1; ws.page_setup.fitToHeight = 0
        ws.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
    ids = set(u.card_id)
    for ws in wb:
        for r in ws.iter_rows(values_only=True):
            assert not any(isinstance(x, str) and x in ids for x in r), "card number in workbook"
    wb.save(out)
    recalculate(Path(out))


def recalculate(out):
    """Store the results of the formulas so that totals show in previews. Optional."""
    exe = shutil.which("soffice") or shutil.which("libreoffice")
    if not exe:
        print("LibreOffice not found: formulas will be worked out when the file is opened in Excel"); return
    with tempfile.TemporaryDirectory() as d:
        r = subprocess.run([exe, "--headless", "--convert-to", "xlsx:Calc MS Excel 2007 XML", "--outdir", d, str(out)], capture_output=True)
        f = Path(d) / out.name
        if r.returncode == 0 and f.exists():
            shutil.copy(f, out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--inputs", default="inputs"); ap.add_argument("--out", default="od_results.xlsx")
    a = ap.parse_args()
    R = run(a.inputs)
    write_workbook(R, a.inputs, a.out)
    fixed = R["clocks"][R["clocks"].shift_used != 0]
    print("clocks corrected (bus: seconds):", {int(v): int(x) for v, x in zip(fixed.vehicle, fixed.shift_used)})
    low = R["clocks"][R["clocks"].fit_best < .95]
    if len(low):
        print("WARNING: fewer than 95% of taps fit an open door on buses", low.vehicle.tolist())
    print(f"through bus trips per weekday: {R['through']:.0f} (compare with notes L and T in the timetable)")
    print(f"assigned stops where APC saw nobody get off: {1 - R['seen1']:.1%}" + ("  WARNING: over 5%" if R["seen1"] < .95 else ""))
    for i, t in enumerate(R["tests"], 1):
        print(f"test {i}: as written {t[0]} [{t[1]}]; revised {t[2]} [{t[3]}]")
    print(f"linked trips per weekday: {R['z0'].values.sum():,.0f} as written, {R['z1'].values.sum():,.0f} revised")
    print("saved", a.out)
    return R


if __name__ == "__main__":
    main()
