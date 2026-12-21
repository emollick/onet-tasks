# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## od\_method.py

[Open the file](output/od_method.py) · Python code, 57 KB

```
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

… (the rest is in the original file)
```

## od\_method\_report.docx

[Open the file](output/od_method_report.docx) · Word document, 96 KB

Report to Doris Gonzalez, Director of Planning, Thornapple Valley Transit Authority (TVTA), from Lakeshed Transit Data Cooperative, 28 August 2026. For the Board meeting of 23 September 2026.

The Board has two decisions to make: whether TVTA should use fare card taps to work out where its riders travel, and whether the on-board survey planned for October 2027, estimated at \$180,700, should go ahead.

#### Our advice

**1. Adopt the revised method described in this report.** Do not adopt version 1.2 as written. The revised method can show each year, from records TVTA already holds, how many trips riders make between TVTA’s eleven zones, including those who pay cash.

**2. Hold a smaller survey in October 2027: 600 questionnaires for \$102,300, which is \$78,400 less than planned.** Take 350 from riders paying cash and 250 from card riders, on all eight routes. Do not cancel it. Taps cannot show why people travel, how they reach the bus or who they are, and about 41 boardings in every 100 leave no tap.

#### How the method did in the four agreed tests

| **Test**                            | **Needed**                                                | **As written**                | **Revised**                   |
|-------------------------------------|-----------------------------------------------------------|-------------------------------|-------------------------------|
| 1\. Taps given an alighting stop    | 75% or more                                               | 85.0%: met                    | 93.8%: met                    |
| 2\. Average trip length, each route | Within 10% of the 2025 survey on all 8 routes             | 7 routes outside: **not met** | 8 routes outside: **not met** |
| 3\. Buses boarded per trip          | Within 0.05 of the survey’s 1.49                          | 1.51: met                     | 1.26: **not met**             |
| 4\. Zone-to-zone table              | Fit with the survey (R²) of 0.80 or more; 1.00 is perfect | 0.86: met                     | 0.87: met                     |

**The revised method fails two tests, and the version we advise against fails only one. We still advise adopting the revised method**, because the survey figures used in tests 2 and 3 are wrong:

- Riders making short rides were much less likely to complete the questionnaire, so the survey’s average ride is too long: 4.21 miles, against 3.34 measured by the passenger counters in the same month.

- The survey’s 1.49 buses per trip counts every two-bus trip twice. Counted once, and with short rides restored, the same questionnaires give 1.26, which is the revised method’s result.

With both faults corrected, the revised method is within 10 percent of the survey on every route and matches its zone table closely (R² 0.98). The version as written passes test 3 only because two errors cancel. It also shows no one travelling between 28th Street and Ada or Lowell, a journey made about 180 times each weekday.

#### What will change if the Board adopts it

Reported trips will rise by about 18 percent with no change in ridership. The 4,635 weekday boardings in the test week make 3,671 trips by the revised method, against 3,110 using the survey’s 1.49. Any earlier reports based on 1.49 were too low. Results should be published with a note saying so.

#### What the Board should bear in mind

The method has been tested on one week in April. Travel by cash riders is estimated from passenger counts, because they leave no tap, so figures for the smallest movements are only indicative. Before the survey contract is let, TVTA’s civil rights officer should confirm that the smaller survey meets its Title VI commitments.

#### 1. Test results in full

Both versions were run on the weekdays of 20-24 April 2026: 13,611 taps on 1,450 cards and 23,173 boardings recorded by the automatic passenger counters (APC). Run as written, the method gave the results published in Mr. Lucas’s note: 85.0 percent, 1.51 and 3.24 miles. Table 1 sets both versions against Schedule B, and then against the same survey with its two faults corrected (section 2).

**Table 1. Schedule B tests**

| **Test**                 | **As written**                           | **Revised**                               | **Same test, survey corrected: as written** | **Same test, survey corrected: revised** |
|--------------------------|------------------------------------------|-------------------------------------------|---------------------------------------------|------------------------------------------|
| 1\. Alighting stop given | 85.0%. Met                               | 93.8%. Met                                | Does not use the survey                     | Does not use the survey                  |
| 2\. Trip length by route | −44% to −9%; 7 of 8 outside. **Not met** | −27% to −15%; 8 of 8 outside. **Not met** | −29% to +10%; 3 of 8 outside                | −8% to +3%; none outside                 |
| 3\. Boardings per trip   | 1.51 against 1.49. Met                   | 1.26 against 1.49. **Not met**            | 1.51 against 1.26                           | 1.26 against 1.26                        |
| 4\. Zone table, R²       | 0.86. Met                                | 0.87. Met                                 | 0.93                                        | 0.98                                     |

**Table 2. Average trip length by route, miles per boarding (test 2)**

| **Route**                  | **Weekday boardings** | **No tap (%)** | **As written** | **Revised** | **2025 survey** | **Revised against survey** | **Survey, corrected** | **Revised against corrected** |
|----------------------------|-----------------------|----------------|----------------|-------------|-----------------|----------------------------|-----------------------|-------------------------------|
| 10 28th Street             | 995                   | 40             | 2.57           | 3.33        | 4.58            | −27%                       | 3.61                  | −8%                           |
| 20 Burton - Breton         | 678                   | 39             | 3.16           | 2.94        | 3.74            | −21%                       | 3.03                  | −3%                           |
| 30 Patterson - Airport     | 278                   | 32             | 2.88           | 2.87        | 3.42            | −16%                       | 2.87                  | 0%                            |
| 40 Ada - Lowell            | 411                   | 43             | 4.23           | 5.54        | 6.87            | −19%                       | 5.38                  | +3%                           |
| 50 Caledonia - Middleville | 309                   | 36             | 5.55           | 5.24        | 6.35            | −18%                       | 5.07                  | +3%                           |
| 60 Forest Hills - Campus   | 602                   | 37             | 3.15           | 2.92        | 3.45            | −15%                       | 2.85                  | +2%                           |
| 70 Kentwood South          | 828                   | 37             | 3.69           | 3.48        | 4.30            | −19%                       | 3.44                  | +1%                           |
| 80 Cascade Local           | 533                   | 63             | 1.50           | 1.59        | 1.93            | −18%                       | 1.59                  | 0%                            |
| **All routes**             | **4,635**             | **41**         | **3.24**       | **3.34**    | **4.21**        | **−21%**                   | **3.38**              | **−1%**                       |

The as-written figures cover riders who tapped. The revised figures cover all riders.

#### 2. Why two of the survey yardsticks are wrong

##### The survey missed short rides

Surveyors handed out a card that took six to nine minutes to fill in. Of those who declined, 41 percent said they were getting off soon, and a further 16 percent of riders approached started but did not finish. Figure 1 compares card riders in the survey with the taps. Rides under 1.5 miles are 27 percent of taps but 11 percent of the survey.

(picture)

**Figure 1. Length of ride: card riders in the survey and in the taps**

The survey average of 4.21 miles compares with 3.34 miles from the APC in October 2025. Manual ride checks on 118 bus trips that month found the APC within half a percent on both boardings and passenger miles, so the counters can be trusted. When we reweight the survey so that short rides have their proper share, its average falls to 3.38 miles and its cash share rises from 36 to 40 percent; 41 percent of boardings in the test week had no tap. The APC figures were not used in that reweighting, so their agreement supports it.

##### The survey counted two-bus trips twice

Table 6 of the survey report averages over boardings. A rider using two buses could be surveyed on either, so such trips have twice the chance of being counted. Schedule B defines a linked trip as one journey. Dividing each record’s weight by the boardings in its trip gives 1.32, and restoring short rides gives 1.26. The zone table in test 4 has the same fault, which is why it totals 4,541, the number of boardings, and not the number of trips.

##### What the note’s R² of 0.92 shows

The note offers a close fit of expanded boardings to APC boardings as evidence that the method is sound. That comparison tests only whether taps are a steady share of boardings from route to route. It would be the same if every alighting stop were wrong. On Route 80, where 63 percent of boardings have no tap, the single factor gives 335 boardings a day against 533 counted.

#### 3. What we changed and why

**Table 3. Faults found and changes made**

| **Fault in version 1.2**            | **Evidence from the test week**                                                                                                                                                                                                        | **Change**                                                    |
|-------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| Farebox clocks taken as correct     | Buses 1904 and 1907 ran 5 min 45 s and 7 min 35 s fast; bus 2103 ran 4 min 25 s slow, all week. 1,410 of their 1,604 taps were put at the wrong stop.                                                                                  | Find and remove each bus’s clock error                        |
| Nearest door-open time used         | A bus waiting at a terminal with its doors open can be nearer in time to the next stop. 1,253 taps on the other 23 buses were misplaced, all at the first stop of a trip.                                                              | Use the stop whose door was already open                      |
| Trip ends at Cascade Transit Center | 30 bus trips a day run through between Routes 10 and 40. About 230 riders a day stay aboard. Version 1.2 loses them or puts them off at the Center.                                                                                    | Follow the bus on to its next route                           |
| Distance limit of 1.0 mile          | 28th and Burton streets are 1.0 mile apart, so a rider could be put off on the wrong street. Almost every good match is within 100 feet. Going back to 0.5 mile, with the checks, removes only 45 taps.                                | 0.5 mile, with two sense checks                               |
| Transfer flag used to link trips    | The flag marks any free ride within 90 minutes. Of 4,616 flagged taps, 1,175 were new trips, nearly all riders going back on the same line after an errand. Another 104 true transfers had no flag because the 90 minutes had run out. | New transfer rule based on the first bus that could be caught |
| One expansion factor                | Cash riders differ. They ride 2.9 miles per boarding against 3.7 for card riders, and transfer less.                                                                                                                                   | Estimate cash riders separately from APC counts               |

**Table 4. Effect of each change, added in turn**

| **Version**                  | **Alighting stop given** | **Miles per boarding** | **Boardings per trip** | **Trips per weekday** | **R², test 4** |
|------------------------------|--------------------------|------------------------|------------------------|-----------------------|----------------|
| As written                   | 85.0%                    | 3.24                   | 1.51                   | 3,063                 | 0.86           |
| \+ clocks and open door      | 89.9%                    | 3.35                   | 1.51                   | 3,063                 | 0.87           |
| \+ through buses             | 94.2%                    | 3.68                   | 1.51                   | 3,063                 | 0.89           |
| \+ 0.5 mile and sense checks | 93.8%                    | 3.68                   | 1.51                   | 3,063                 | 0.89           |
| \+ new transfer rule         | 93.8%                    | 3.68                   | 1.35                   | 3,428                 | 0.88           |
| \+ cash riders (revised)     | 93.8%                    | 3.34                   | 1.26                   | 3,671                 | 0.87           |

#### 4. The recommended method

The script od_method.py carries out every step and writes the results workbook. The settings named here are at the top of the script.

**Step 1. Set the clocks.** For each bus, try shifts of up to 15 minutes either way in 5-second steps. Keep the shift that puts the most taps inside an open-door interval at which the APC counted someone on. Apply it only if it raises the share of taps that fit by at least 20 percentage points. In April 98 to 99.5 percent of taps fitted on every bus after this step. Report any bus that needed correcting to the garage.

**Step 2. Boarding stop.** Give each tap the last stop on that bus whose door had opened by the corrected tap time, allowing 5 seconds. Check that the route agrees with the signed route on the tap. In April all did.

**Step 3. Through buses.** Where an inbound trip on Route 10 or 40 is followed on the same block by an outbound trip on the other, treat the two as one trip. The records show 15 a day in each direction, as in the timetable.

**Step 4. Target stop.** As in version 1.2: the boarding stop of the card’s next tap that day or, for the last tap, of its first. A card with one tap in the day has no target.

**Step 5. Alighting stop.** Among the later stops on the trip, including the through portion, take the one nearest the target in a straight line. Leave it blank if it is more than 0.5 mile away, if the target is no nearer to it than to the boarding stop, or if the bus reached it after the card’s next tap.

**Step 6. Linked trips.** Ignore the farebox flag. Two rides belong to one trip if the second is on a different route and the rider took the first bus of that route and direction that could be caught. A bus leaving within 90 seconds of the rider’s arrival counts as one that could not be caught. A return on the same route always starts a new trip; away from the Center, Routes 10 and 40 count as one route. There is no limit on waiting time, because Routes 40 and 50 run hourly and waits of up to 60 minutes were seen. Any setting from 75 seconds to 5 minutes gives the same result.

**Step 7. Expand card riders.** A ride that ends in a transfer counts once. Where the last ride of a trip has no alighting stop, spread it over similar last rides: same direction, period and boarding stop first, then wider groups. The total of card trips is kept.

**Step 8. Estimate cash rides.** Within each route, direction and period, take APC boardings at each stop less taps, and APC alightings at each stop less card alightings. Start from the pattern of card rides and adjust it in turn to the two sets of cash totals until both are met (iterative proportional fitting).

**Step 9. Link cash rides.** Cash transfers cannot be seen in the records. The 2025 survey shows that 91% of cash riders at Cascade Transit Center are changing buses (139 questionnaires). Join that share of cash arrivals and departures in each period, using the route-to-route pattern of card transfers.

**Step 10. Average weekday.** Add card and cash trips and divide by the number of days.

**To run it next year,** put the new files in one folder, change the file names and control totals at the top of the script, and use a week with no holiday, with the campus in session. Keep the 2025 survey file until a new one replaces it. Stop and look into the cause if fewer than 95 percent of a bus’s taps fit an open door, if through trips differ from the timetable, or if the APC saw nobody getting off at more than 5 percent of the stops assigned (3.4 percent in April).

#### 5. Where riders travel

**Table 5. Average weekday linked trips, all riders, 20-24 April 2026 (zone numbers across the top are destinations)**

| **From zone**          | **01**  | **02**  | **03**  | **04**  | **05**  | **06**  | **07**  | **08** | **09**  | **10**  | **11**  | **All**   |
|------------------------|---------|---------|---------|---------|---------|---------|---------|--------|---------|---------|---------|-----------|
| 01 Cascade Center      | 59      | 79      | 57      | 25      | 14      | 11      | 6       | 4      | 56      | 39      | 79      | 428       |
| 02 28th Street West    | 72      | 483     | 18      | 21      | 43      | 46      | 5       | 4      | 29      | 27      | 12      | 759       |
| 03 Burton-Breton       | 55      | 17      | 322     | 16      | 1       | 3       | 3       | 0      | 15      | 14      | 16      | 463       |
| 04 Airport-Patterson   | 21      | 20      | 15      | 65      | 2       | 4       | 20      | 3      | 13      | 12      | 11      | 185       |
| 05 Ada                 | 15      | 43      | 1       | 1       | 35      | 12      | 1       | 0      | 4       | 2       | 2       | 116       |
| 06 Lowell              | 12      | 46      | 4       | 4       | 13      | 101     | 0       | 0      | 2       | 4       | 1       | 186       |
| 07 Caledonia           | 8       | 5       | 3       | 21      | 0       | 0       | 56      | 17     | 6       | 4       | 2       | 125       |
| 08 Middleville         | 3       | 5       | 0       | 3       | 0       | 0       | 15      | 48     | 0       | 2       | 2       | 79        |
| 09 Kentwood South      | 59      | 31      | 16      | 14      | 4       | 2       | 6       | 0      | 468     | 23      | 12      | 633       |
| 10 Forest Hills-Campus | 38      | 25      | 15      | 14      | 2       | 4       | 4       | 2      | 23      | 308     | 14      | 451       |
| 11 Thornapple East     | 84      | 14      | 16      | 15      | 3       | 1       | 2       | 1      | 12      | 13      | 84      | 246       |
| **All**                | **425** | **768** | **467** | **199** | **118** | **184** | **117** | **80** | **629** | **447** | **236** | **3,671** |

Figures are rounded, so a total can differ by 1 from the sum shown.

- Of 3,671 trips a weekday, 2,013 are by card riders (1.35 boardings each) and about 1,657 by cash riders (1.15). Over half of all trips begin and end in the same zone.

- Between 28th Street West (02) and Ada or Lowell (05, 06) there are about 177 trips a day, all on the through buses. Version 1.2 gives none.

- Thornapple East (11), served by Route 80 where most riders pay cash, has 246 trips starting a day. Version 1.2 gives 106.

- Card riders make 709 transfers a day at the Center and wait 17 minutes on average. One in nine waits more than 30 minutes. The busiest movement is Route 70 to Route 10. The workbook gives all route pairs.

#### 6. How far the results can be trusted

- **Alighting stops.** The APC recorded someone getting off at 96.6% of the stops assigned, against 92.5% as written. The method does not use this record when it assigns them. The misses are mostly mid-day trips, where riders board again one stop away from where they got off.

- **Transfers.** Card riders average 1.35 boardings per trip from the taps and 1.36 from the corrected survey. The survey asks the rider; the method works it out from bus times.

- **Cash riders.** We hid the alighting stops of card riders and estimated them as if they had paid cash. The result matched the true zone table with R² above 0.99 and put 5 percent of trips in the wrong cell. The real cash table is less certain, because it rests on small differences between counts. It fits the cash riders in the corrected survey with R² 0.95.

- **What is not independent evidence.** The revised average trip length equals the APC figure because step 8 is fitted to APC counts. The corrected survey takes its spread of ride lengths from the taps. Cash transfers come from the survey itself.

**Limits on use**

- Use single cells of 50 trips or more with confidence (17 cells, 68 percent of trips). Cells of 10 to 50 will serve for planning (50 cells, 29 percent). Combine cells under 10 before using them (54 cells, 4 percent). The workbook grades each cell.

- One week in April has been tested. Nothing here shows how travel differs in summer or when the campus is closed.

- Riders are assumed to end the day near where they began it. A rider who goes home another way is left out or misplaced.

- Any boarding without a tap is treated as cash. This includes riders who travel free or do not pay.

- An errand at Cascade Transit Center short enough to catch the first onward bus is counted as a transfer.

#### 7. Advice on each intended use

**Table 6. Uses**

| **Use (Schedule B, section 4)**         | **Advice**                    | **Condition**                                                                                                                                            |
|-----------------------------------------|-------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------|
| \(a\) Route, stop and schedule planning | Adopt                         | Read small cells in groups. Waits at the Center are for card riders.                                                                                     |
| \(b\) Regional travel model             | Adopt for the trip table only | Purpose and means of access must still come from a survey.                                                                                               |
| \(c\) Title VI rider characteristics    | Do not use                    | Taps carry no personal information, and card riders are not typical: 22 percent have household income under \$20,000, against 36 percent of cash riders. |
| \(d\) Annual linked trips               | Adopt                         | Until the next run, divide APC boardings by 1.26, not 1.49. Mark the break in the series.                                                                |

#### 8. The October 2027 survey

Until now the survey has been the only source for the zone table, which has 121 cells to fill. The revised method supplies that table every year. What remains is four things taps cannot give: trip purpose, means of access, rider characteristics, and how often cash riders change buses. These are simple shares, and they need far fewer questionnaires.

**Table 7. Survey size, cost and margin of error (percentage points, for a share near half, 95 percent confidence)**

| **Option**            | **Cash / card** | **Cost**      | **Saving**   | **All riders** | **Cash riders** | **Card riders** |
|-----------------------|-----------------|---------------|--------------|----------------|-----------------|-----------------|
| Cancel                | 0 / 0           | \$0           | \$180,700    | none           | none            | none            |
| 400                   | 235 / 165       | \$82,700      | \$98,000     | ± 5.8          | ± 7.3           | ± 8.7           |
| **600 (recommended)** | **350 / 250**   | **\$102,300** | **\$78,400** | **± 4.7**      | **± 6.0**       | **± 7.1**       |
| 800                   | 465 / 335       | \$121,900     | \$58,800     | ± 4.1          | ± 5.2           | ± 6.1           |
| 1,400 (as planned)    | 504 / 896       | \$180,700     | \$0          | ± 3.0          | ± 5.0           | ± 3.7           |

Costs are the survey report’s estimates: \$43,500 fixed and \$98 per usable questionnaire. Margins allow 30 percent for clustering and weighting, which is our assumption.

**Why 600.** It holds the margin for all riders within 5 points. Going to 1,400 narrows it by less than 2 points for a further \$78,400. **Why more cash riders.** They leave no tap, they are 45 percent of trips, and the 2025 survey reached too few of them. They differ from card riders in income and in purpose: 13 percent of their trips are medical, against 6 percent. **Why not cancel.** The travel model would have no newer figures for purpose and access, and nothing would check the cash transfer share.

**The survey must also be done differently.** More questionnaires would not cure the loss of short rides. We advise:

- a short form that takes about two minutes, with the option to finish by post or online;

- a note by the surveyor of the boarding stop, alighting stop and fare payment of every rider approached, including those who decline, so that missing riders can be weighted for;

- weights per linked trip as well as per boarding, with ride length checked against the taps;

- quotas by payment and route. Cash, by route: 10: 70, 20: 47, 30: 25, 40: 31, 50: 25, 60: 39, 70: 54, 80: 59. Card: 10: 47, 20: 32, 30: 25, 40: 25, 50: 25, 60: 30, 70: 41, 80: 25. Surveyors can see who pays cash at the farebox. The contractor should confirm that the \$98 rate holds with such quotas.

**Title VI.** As we understand FTA Circular 4702.1B, the requirement to survey riders at least every five years applies to agencies with 50 or more fixed-route vehicles in peak service in an urbanized area of 200,000 or more. TVTA has 23. We had no access to the current circular and ask that your civil rights officer confirm this, and check what TVTA’s own program promises, before the size is settled.

**Until then,** the 2025 records can be reweighted at no field cost, and the figures sent to the travel model should be. The share of trips for work falls from 57% to 49%, and for shopping rises from 15% to 22%. Income and vehicle shares hardly move.

#### 9. What needs to be done

| **Action**                                                                                                                                                            | **By whom**                  | **When**                    |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------|-----------------------------|
| Decide on the method and the survey                                                                                                                                   | Board                        | 23 September 2026           |
| Reset the farebox clocks on buses 1904, 1907 and 2103, and find out why the pull-out setting did not hold                                                             | TVTA fare systems and garage | Before the next run         |
| Replace the two yardsticks in Schedule B: test 2 with APC passenger miles per boarding (Routes 10 and 40 together), tests 3 and 4 with survey weights per linked trip | TVTA and the Cooperative     | Before the next test        |
| Reissue earlier linked-trip totals that used 1.49, or mark the break                                                                                                  | TVTA planning                | With the next annual report |
| Ask the contractor to price 600 questionnaires with quotas and a short form                                                                                           | TVTA planning                | After the Board decides     |
| Run the method for April 2027                                                                                                                                         | Mr. Lucas                    | May 2027                    |

**Assumptions.** The survey of October 2025 and the taps of April 2026 are treated as comparable; boardings differ by 2 percent. The note’s Step 4 does not say what to do when the last ride of a trip has no alighting stop; we set the trip aside and spread it as Step 5 directs. The workbook’s Notes sheet lists the other assumptions.

## od\_results.xlsx

[Open the file](output/od_results.xlsx) · Excel workbook, 44 KB

**Sheet: Zone OD**

| Average weekday linked trips by origin and destination zone, all riders, week of 20-24 April 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From zone | Name | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | Total |
| 01 | Cascade Center | 59.02 | 79.41 | 56.67 | 24.85 | 13.99 | 11.39 | 6.42 | 3.7 | 55.55 | 38.52 | 78.5 | 428.02 |
| 02 | 28th Street West | 71.79 | 483.37 | 17.86 | 21.29 | 42.99 | 45.56 | 4.53 | 3.76 | 28.72 | 27.09 | 12.4 | 759.36 |
| 03 | Burton-Breton | 55.31 | 17.47 | 322.31 | 16.45 | 1.36 | 2.87 | 2.57 | 0.21 | 15.48 | 13.53 | 15.58 | 463.14 |
| 04 | Airport-Patterson | 21.25 | 19.69 | 15.3 | 64.68 | 1.6 | 3.69 | 19.79 | 2.51 | 13.33 | 11.62 | 11.39 | 184.85 |
| 05 | Ada | 14.52 | 42.57 | 1.2 | 1.3 | 34.89 | 12.38 | 0.52 | 0.1 | 4.31 | 1.6 | 2.3 | 115.69 |
| 06 | Lowell | 11.56 | 46.01 | 3.54 | 3.64 | 13.04 | 100.65 | 0.06 | 0.05 | 1.84 | 3.99 | 1.19 | 185.57 |
| 07 | Caledonia | 8.12 | 5.44 | 2.98 | 21.4 | 0.12 | 0.07 | 56.43 | 16.97 | 6.11 | 4.48 | 2.42 | 124.54 |
| 08 | Middleville | 2.87 | 4.87 | 0.26 | 3 | 0.08 | 0.04 | 15.22 | 48.45 | 0.35 | 2.19 | 1.8 | 79.13 |
| 09 | Kentwood South | 58.61 | 30.56 | 15.66 | 13.58 | 4.12 | 1.59 | 5.67 | 0.25 | 468.36 | 23.01 | 11.77 | 633.18 |
| 10 | Forest Hills-Campus | 37.91 | 25.37 | 15.26 | 14.39 | 2.43 | 4.47 | 4.17 | 2.05 | 23.04 | 307.87 | 14.23 | 451.19 |
| 11 | Thornapple East | 84.26 | 13.58 | 15.86 | 14.54 | 3.25 | 1.46 | 1.94 | 1.48 | 11.91 | 13.39 | 84.31 | 245.98 |
|   | Total | 425.22 | 768.34 | 466.9 | 199.12 | 117.87 | 184.17 | 117.32 | 79.53 | 629 | 447.29 | 235.89 | 3670.65 |
| Revised method. Card riders from taps; riders who did not tap (treated as cash) estimated from APC counts. Cells are shown rounded, so a total can differ by 1 from the sum of the figures displayed. Treat any cell under 10 as indicative only (sheet Cell reliability). The card and cash parts, the … |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Routes**

| Results by route, average weekday |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Route | Name | APC boardings | Card taps | Taps given an alighting stop, as written (%) | Taps given an alighting stop, revised (%) | Average trip length, as written (miles) | Average trip length, revised (miles) | Average trip length, 2025 survey (miles) | Revised against 2025 survey, as reported (%) | 2025 survey, short rides restored (miles) | Revised against survey, short rides restored (%) | Boardings with no tap (%) | Average trip length, card riders (miles) | Average trip length, cash riders, estimated (miles) |
| 10 | 28th Street | 995.4 | 596 | 83.4899 | 92.9866 | 2.5702 | 3.3256 | 4.58 | -27.3876 | 3.6135 | -7.9665 | 40.1246 | 3.513 | 3.046 |
| 20 | Burton - Breton | 678 | 412.4 | 88.2638 | 95.3928 | 3.165 | 2.9374 | 3.74 | -21.4608 | 3.0347 | -3.2083 | 39.174 | 3.2067 | 2.5191 |
| 30 | Patterson - Airport | 278.4 | 189 | 86.1376 | 89.418 | 2.8793 | 2.8673 | 3.42 | -16.1601 | 2.8736 | -0.2191 | 32.1121 | 2.9108 | 2.7754 |
| 40 | Ada - Lowell | 410.6 | 232.2 | 64.7717 | 91.6451 | 4.2287 | 5.536 | 6.87 | -19.4172 | 5.3797 | 2.9063 | 43.4486 | 5.9997 | 4.933 |
| 50 | Caledonia - Middleville | 308.8 | 198.8 | 86.2173 | 95.171 | 5.5542 | 5.2371 | 6.35 | -17.5255 | 5.0733 | 3.2287 | 35.6218 | 5.5318 | 4.7046 |
| 60 | Forest Hills - Campus | 602.4 | 378.8 | 91.1299 | 95.1426 | 3.146 | 2.9237 | 3.45 | -15.2545 | 2.8546 | 2.4208 | 37.1182 | 3.2513 | 2.3687 |
| 70 | Kentwood South | 827.6 | 518 | 86.9884 | 95.1351 | 3.6916 | 3.4846 | 4.3 | -18.9619 | 3.4398 | 1.3049 | 37.4094 | 3.8291 | 2.9083 |
| 80 | Cascade Local | 533.4 | 197 | 87.3096 | 92.7919 | 1.5006 | 1.5884 | 1.93 | -17.7016 | 1.5895 | -0.0694 | 63.0671 | 1.5924 | 1.586 |
| All |   | 4634.6 | 2722.2 | 85.0048 | 93.8432 | 3.2391 | 3.3407 | 4.21 | -20.6483 | 3.3791 | -1.1356 | 41.2635 | 3.6691 | 2.8733 |
| Average trip length is miles ridden per boarding, credited to the route boarded. As written: riders who tapped only. Revised: all riders. A rider who stays aboard through Cascade Transit Center is credited to the first route for the whole ride. Columns J to O are additions to the template. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Route transfers**

| Average weekday transfers between routes, card riders, revised method |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From route | 10 | 20 | 30 | 40 | 50 | 60 | 70 | 80 | Total |
| 10 | 0 | 23.8 | 18.2 | 0 | 11.2 | 28.6 | 27.4 | 11.6 | 120.8 |
| 20 | 23.6 | 0 | 14.8 | 6.4 | 9 | 17.4 | 23 | 20 | 114.2 |
| 30 | 16.2 | 15 | 0 | 6.8 | 5.4 | 8.8 | 13.8 | 11 | 77 |
| 40 | 0 | 5.8 | 8 | 0 | 1.8 | 8.4 | 8.4 | 3.8 | 36.2 |
| 50 | 12.8 | 7.6 | 4.8 | 1.4 | 0 | 7.4 | 7.8 | 2.6 | 44.4 |
| 60 | 27.6 | 17.8 | 10.4 | 7.4 | 8 | 0 | 21.2 | 12.8 | 105.2 |
| 70 | 32.6 | 22.2 | 14.6 | 8 | 7.2 | 22.6 | 0 | 15 | 122.2 |
| 80 | 15.8 | 19.4 | 13.6 | 6.2 | 3.4 | 13.8 | 16.8 | 0 | 89 |
| Total | 128.6 | 111.6 | 84.4 | 36.2 | 46 | 107 | 118.4 | 76.8 | 709 |
| Riders who stay aboard between Routes 10 and 40, average weekday (not transfers) |   |   |   |   |   |   |   |   |   |
| From route | To route | Card riders | Cash, est. | All |   |   |   |   |   |
| 10 | 40 | 62.2 | 53.1 | 115.3 |   |   |   |   |   |
| 40 | 10 | 62.6 | 53.4 | 116 |   |   |   |   |   |
| Counts of riders who tapped; not expanded. Cash transfers are estimated only as a total (sheet Cash riders). No rider was seen changing between Routes 10 and 40: those riders use the through buses. |   |   |   |   |   |   |   |   |   |

**Sheet: Protocol tests**

| Schedule B tests |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Test | Measure | Met when | Method as written: result | Met? | Revised method: result | Met? | Remarks |
| 1 | Share of taps given an alighting stop | 75 percent or more | 85.0% | Yes | 93.8% | Yes | APC recorded somebody getting off at the stop assigned for 92.5% of these taps as written and 96.6% revised. |
| 2 | Average trip length by route against survey Table 5 | Within 10 percent on every route | 7 of 8 routes outside; -44% to -9% | No | 8 of 8 routes outside; -27% to -15% | No | The survey figure is too high: 4.21 miles against 3.34 counted by APC in the same month, because short-distance riders were much less likely to complete it. Against the survey with short rides restored, 0 of 8 routes are outside (-8% to +3%). |
| 3 | Boardings per linked trip against survey Table 6 | Within 0.05 | 1.51 against 1.49 (+0.02) | Yes | 1.26 against 1.49 (-0.23) | No | Table 6 averages over boardings, so two-bus trips count twice. Counted per trip the same records give 1.32, and 1.26 with short rides restored. As written passes only because the farebox flag makes a matching error. Revised, card riders 1.35, cash riders 1.15. |
| 4 | Zone table against expanded survey records | R² of 0.80 or more | R² = 0.86 | Yes | R² = 0.87 | Yes | The survey table also counts two-bus trips twice. Per trip: 0.89 as written, 0.94 revised. Per trip with short rides restored: 0.93 as written, 0.98 revised. |

**Sheet: Zone tables compared**

| Revised method: card riders (taps) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From zone | Name | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | Total |
| 01 | Cascade Center | 25.88 | 45.64 | 33.26 | 14.28 | 7.92 | 6.68 | 4.74 | 2.16 | 35.81 | 25.66 | 17.2 | 219.23 |
| 02 | 28th Street West | 40.81 | 248.67 | 14.02 | 16.9 | 24.5 | 28.54 | 3.54 | 2.88 | 23.41 | 21.96 | 4.66 | 429.89 |
| 03 | Burton-Breton | 33.44 | 15.07 | 149.07 | 14.28 | 0.92 | 2.64 | 2.26 | 0 | 13.41 | 11.79 | 9.04 | 251.92 |
| 04 | Airport-Patterson | 13.23 | 16.81 | 12.68 | 29.2 | 1 | 3.2 | 14.79 | 0.6 | 10.52 | 10.02 | 4.59 | 116.64 |
| 05 | Ada | 9.02 | 23.72 | 0.64 | 0.59 | 19.3 | 6.8 | 0.41 | 0 | 3.4 | 0.85 | 0.94 | 65.67 |
| 06 | Lowell | 6.51 | 29.39 | 3.21 | 3.08 | 6.92 | 42.26 | 0 | 0 | 1.29 | 3.49 | 0.23 | 96.38 |
| 07 | Caledonia | 5.78 | 3.94 | 2.38 | 14.42 | 0 | 0 | 33.68 | 9.11 | 5.34 | 3.73 | 1.38 | 79.76 |
| 08 | Middleville | 1.53 | 3.96 | 0 | 0.6 | 0 | 0 | 9.4 | 25.8 | 0 | 1.8 | 1.24 | 44.33 |
| 09 | Kentwood South | 38.58 | 26.06 | 13.59 | 10.84 | 3.38 | 1.2 | 5.33 | 0 | 250.78 | 19.97 | 5.04 | 374.77 |
| 10 | Forest Hills-Campus | 25.93 | 21.46 | 13.18 | 12.14 | 1.78 | 4.06 | 3.67 | 1.64 | 19.92 | 154.16 | 7.85 | 265.79 |
| 11 | Thornapple East | 17.55 | 4.86 | 9.28 | 6.3 | 0.86 | 0.23 | 1.33 | 1.03 | 4.76 | 7.24 | 15.36 | 68.8 |
|   | Total | 218.26 | 439.58 | 251.31 | 122.63 | 66.58 | 95.61 | 79.15 | 43.22 | 368.64 | 260.67 | 67.53 | 2013.18 |
| Revised method: cash riders (estimated from APC counts) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From zone | Name | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | Total |
| 01 | Cascade Center | 33.14 | 33.77 | 23.41 | 10.57 | 6.07 | 4.71 | 1.68 | 1.53 | 19.74 | 12.86 | 61.3 | 208.78 |
| 02 | 28th Street West | 30.97 | 234.7 | 3.85 | 4.39 | 18.49 | 17.02 | 0.99 | 0.89 | 5.3 | 5.13 | 7.74 | 329.47 |
| 03 | Burton-Breton | 21.87 | 2.4 | 173.24 | 2.17 | 0.44 | 0.23 | 0.3 | 0.21 | 2.06 | 1.74 | 6.54 | 211.2 |
| 04 | Airport-Patterson | 8.02 | 2.88 | 2.63 | 35.48 | 0.6 | 0.49 | 5 | 1.91 | 2.81 | 1.6 | 6.8 | 68.22 |
| 05 | Ada | 5.5 | 18.84 | 0.55 | 0.71 | 15.59 | 5.58 | 0.1 | 0.1 | 0.91 | 0.76 | 1.36 | 50 |
| 06 | Lowell | 5.05 | 16.63 | 0.33 | 0.56 | 6.12 | 58.39 | 0.06 | 0.05 | 0.55 | 0.49 | 0.96 | 89.19 |
| 07 | Caledonia | 2.34 | 1.5 | 0.6 | 6.98 | 0.12 | 0.07 | 22.75 | 7.87 | 0.77 | 0.75 | 1.05 | 44.8 |
| 08 | Middleville | 1.33 | 0.91 | 0.26 | 2.4 | 0.08 | 0.04 | 5.82 | 22.65 | 0.35 | 0.39 | 0.57 | 34.8 |
| 09 | Kentwood South | 20.03 | 4.5 | 2.07 | 2.75 | 0.74 | 0.39 | 0.34 | 0.25 | 217.58 | 3.04 | 6.73 | 258.42 |
| 10 | Forest Hills-Campus | 11.98 | 3.91 | 2.08 | 2.25 | 0.65 | 0.4 | 0.5 | 0.41 | 3.12 | 153.71 | 6.39 | 185.4 |
| 11 | Thornapple East | 66.71 | 8.72 | 6.58 | 8.24 | 2.39 | 1.23 | 0.61 | 0.46 | 7.16 | 6.15 | 68.96 | 177.21 |
|   | Total | 206.94 | 328.76 | 215.6 | 76.5 | 51.29 | 88.55 | 38.15 | 36.33 | 260.35 | 186.62 | 168.4 | 1657.49 |
| Method as written: all riders |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From zone | Name | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | Total |
| 01 | Cascade Center | 68.57 | 53.84 | 63.52 | 26.5 | 15.56 | 7.15 | 10.94 | 4.21 | 63.1 | 52.58 | 27.34 | 393.31 |
| 02 | 28th Street West | 58.47 | 390.79 | 22.3 | 28.18 | 0 | 0 | 7.15 | 5.89 | 40.8 | 38.7 | 8.83 | 601.11 |
| 03 | Burton-Breton | 63.52 | 28.6 | 227.16 | 23.98 | 0.42 | 5.05 | 4.21 | 0 | 24.82 | 22.3 | 14.72 | 414.78 |
| 04 | Airport-Patterson | 27.76 | 29.45 | 20.61 | 36.18 | 2.1 | 6.31 | 23.98 | 0.84 | 17.25 | 18.09 | 6.31 | 188.88 |
| 05 | Ada | 17.25 | 0 | 1.26 | 0.84 | 26.5 | 14.3 | 0 | 0 | 6.31 | 2.1 | 1.26 | 69.82 |
| 06 | Lowell | 9.68 | 0 | 6.31 | 5.47 | 14.3 | 67.31 | 0 | 0 | 3.37 | 6.31 | 0.42 | 113.17 |
| 07 | Caledonia | 10.1 | 7.15 | 3.79 | 21.87 | 0 | 0 | 47.11 | 13.04 | 10.1 | 7.57 | 1.68 | 122.41 |
| 08 | Middleville | 1.68 | 5.89 | 0 | 0.84 | 0 | 0 | 13.04 | 35.34 | 0.42 | 2.94 | 1.68 | 61.83 |
| 09 | Kentwood South | 55.53 | 43.75 | 22.72 | 18.51 | 6.73 | 2.52 | 10.1 | 0 | 359.24 | 35.76 | 9.25 | 564.11 |
| 10 | Forest Hills-Campus | 53 | 35.76 | 19.77 | 19.77 | 2.94 | 5.05 | 7.57 | 1.68 | 36.18 | 233.05 | 12.62 | 427.39 |
| 11 | Thornapple East | 23.98 | 9.68 | 14.72 | 7.57 | 1.68 | 0.42 | 2.1 | 2.1 | 8.83 | 13.46 | 21.45 | 105.99 |
|   | Total | 389.54 | 604.91 | 402.16 | 189.71 | 70.23 | 108.11 | 126.2 | 63.1 | 570.42 | 432.86 | 105.56 | 3062.8 |
| 2025 survey, boarding weight as Schedule B test 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From zone | Name | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | Total |
| 01 | Cascade Center | 54.2 | 91.99 | 86.69 | 6.8 | 34.44 | 23.08 | 6.48 | 9.72 | 100.89 | 60.14 | 84.4 | 558.83 |
| 02 | 28th Street West | 92.58 | 284.64 | 45.96 | 48.23 | 66.3 | 67.13 | 6.48 | 0 | 79.46 | 91.38 | 18.96 | 801.12 |
| 03 | Burton-Breton | 76.78 | 66.16 | 216.28 | 29.46 | 0 | 13.22 | 11.58 | 0 | 30.32 | 29.76 | 52.6 | 526.16 |
| 04 | Airport-Patterson | 41.52 | 47.76 | 41.59 | 54.81 | 9.75 | 18.38 | 22.69 | 0 | 29.12 | 12.14 | 22.78 | 300.54 |
| 05 | Ada | 10.86 | 37.16 | 3.99 | 3.36 | 15.47 | 13.92 | 0 | 3.99 | 3.39 | 7.38 | 0 | 99.52 |
| 06 | Lowell | 26.22 | 67.33 | 28.63 | 12.08 | 14.16 | 70.85 | 0 | 0 | 0 | 14.13 | 0 | 233.4 |
| 07 | Caledonia | 25.82 | 16.6 | 13.33 | 27.68 | 0 | 0 | 54.52 | 16.32 | 17.86 | 7.89 | 6.44 | 186.46 |
| 08 | Middleville | 3.01 | 7.61 | 0 | 3.01 | 0 | 0 | 31.44 | 23.6 | 0 | 6.44 | 5.97 | 81.08 |
| 09 | Kentwood South | 62.43 | 121.2 | 26.59 | 56.72 | 24.96 | 0 | 17.58 | 0 | 413.64 | 49.61 | 34.92 | 807.65 |
| 10 | Forest Hills-Campus | 69.11 | 61.94 | 39.87 | 48.25 | 15.3 | 5.16 | 3.24 | 3.24 | 54 | 254.6 | 30.2 | 584.91 |
| 11 | Thornapple East | 75.28 | 65.85 | 26.7 | 11.19 | 9.81 | 0 | 6.6 | 3.24 | 32.85 | 49.1 | 80.94 | 361.56 |
|   | Total | 537.81 | 868.24 | 529.63 | 301.59 | 190.19 | 211.74 | 160.61 | 60.11 | 761.53 | 582.57 | 337.21 | 4541.23 |
| 2025 survey, one count per linked trip |   |   |   |   |   |   |   |   |   |   |   |   |   |
| From zone | Name | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 | Total |
| 01 | Cascade Center | 40.25 | 69.75 | 66.67 | 3.4 | 30.05 | 20.1 | 3.24 | 4.86 | 75.22 | 39.65 | 76.76 | 429.95 |
| 02 | 28th Street West | 87.08 | 284.64 | 22.98 | 24.12 | 66.3 | 67.13 | 3.24 | 0 | 39.73 | 45.69 | 9.48 | 650.39 |

… (24 more rows in the original file)

**Sheet: Effect of each change**

| Effect of each change to the method, added one after another |   |   |   |   |   |
|---|---|---|---|---|---|
| Version | Taps given an alighting stop | Miles per boarding | Boardings per linked trip | Linked trips per weekday | R², test 4 |
| As written (v1.2) | 0.85 | 3.2391 | 1.5132 | 3062.83 | 0.8567 |
| + clocks corrected, open door used | 0.8991 | 3.347 | 1.5132 | 3062.83 | 0.8683 |
| + through buses followed | 0.9417 | 3.6757 | 1.5132 | 3062.83 | 0.8938 |
| + 0.5 mile limit and sense checks | 0.9384 | 3.6792 | 1.5132 | 3062.83 | 0.8944 |
| + new transfer rule | 0.9384 | 3.6792 | 1.3522 | 3427.51 | 0.8786 |
| + cash riders estimated from APC (revised method) | 0.9384 | 3.3408 | 1.2626 | 3670.64 | 0.8668 |
| Rows 1 to 5 use the single expansion factor of v1.2 and show miles and boardings per trip for card riders. The last row covers all riders. |   |   |   |   |   |
| Taps without an alighting stop, revised method |   |   |   |   |   |
| Reason | Taps in the week | Share of taps |   |   |   |
| no stop near the next boarding | 491 | 0.0361 |   |   |   |
| only tap that day | 347 | 0.0255 |   |   |   |
| Transfer flag against the new transfer rule (card taps in the week) |   |   |   |   |   |
|   | Taps |   |   |   |   |
| Flag Y and a true transfer | 3441 |   |   |   |   |
| Flag Y but a new trip (nearly all are the same line back) | 1175 |   |   |   |   |
| Flag N but a true transfer (free period had run out) | 104 |   |   |   |   |

**Sheet: Trip length check**

| Average trip length against passenger counters (miles per boarding) |   |   |   |   |   |
|---|---|---|---|---|---|
| Route | 2025 survey as reported | 2025 survey, short rides restored | APC, October 2025 | Revised method, April 2026 | APC, test week |
| 20 Burton - Breton | 3.7437 | 3.0347 | 2.9497 | 2.9374 | 2.9562 |
| 30 Patterson - Airport | 3.4201 | 2.8736 | 2.7934 | 2.8673 | 2.8511 |
| 50 Caledonia - Middleville | 6.3487 | 5.0733 | 5.2655 | 5.2371 | 5.1904 |
| 60 Forest Hills - Campus | 3.4477 | 2.8546 | 2.8479 | 2.9237 | 2.9274 |
| 70 Kentwood South | 4.3015 | 3.4398 | 3.4976 | 3.4846 | 3.503 |
| 80 Cascade Local | 1.9251 | 1.5895 | 1.5697 | 1.5884 | 1.5915 |
| 10 and 40 together | 5.2587 | 4.1364 | 4.0088 | 3.9712 | 3.98 |
| All routes | 4.2106 | 3.3791 | 3.3411 | 3.3407 | 3.3462 |
| APC credits miles to the route on the bus sign; the survey and the method credit them to the route boarded. Routes 10 and 40 share through buses, so APC can only be compared for the two together. The last two columns agree by construction, because the cash estimate is fitted to APC boardings and … |   |   |   |   |   |
| Manual ride checks, October 2025 (118 bus trips): APC recorded 99.9% of boardings and 99.6% of passenger miles. |   |   |   |   |   |

**Sheet: Survey short rides**

| Who the 2025 survey missed: card riders by length of ride |   |   |   |   |   |
|---|---|---|---|---|---|
| Miles ridden on the bus | Taps, April 2026 | Survey, card riders | Survey share / tap share | Survey questionnaires |   |
| 0 to 0.75 | 0.0817 | 0.0275 | 0.3364 | 20 |   |
| 0.75 to 1.5 | 0.1847 | 0.0874 | 0.473 | 64 |   |
| 1.5 to 2.5 | 0.1811 | 0.144 | 0.7954 | 111 |   |
| 2.5 to 4 | 0.1877 | 0.2445 | 1.3028 | 183 |   |
| 4 to 6 | 0.202 | 0.2515 | 1.2452 | 184 |   |
| 6 to 9 | 0.0971 | 0.1346 | 1.3862 | 101 |   |
| over 9 | 0.0658 | 0.1106 | 1.6791 | 88 |   |
| If the survey had reached all riders equally the fourth column would be 1.00 throughout. The correction divides each survey weight by this ratio and then restores the route, direction and period totals. |   |   |   |   |   |
| Survey results under three weightings |   |   |   |   |   |
|   | As reported | One count per trip | One count per trip, short rides restored |   |   |
| Boardings per linked trip | 1.4857 | 1.3207 | 1.2594 |   |   |
| card riders |   | 1.4166 | 1.3589 |   |   |
| cash riders |   | 1.1791 | 1.136 |   |   |
| Miles per boarding | 4.2106 | 4.2106 | 3.3791 |   |   |
| Cash share of boardings | 0.3603 | 0.3603 | 0.4027 |   |   |
| Rider characteristics (share of linked trips unless marked) |   |   |   |   |   |
|   | As reported (share of boardings) | One count per trip | Short rides restored | of which cash riders | of which card riders |
| Purpose: Medical | 0.0563 | 0.0665 | 0.0872 | 0.1245 | 0.057 |
| Purpose: School | 0.04 | 0.0335 | 0.0311 | 0.0142 | 0.0448 |
| Purpose: Shopping | 0.1533 | 0.1887 | 0.2221 | 0.2548 | 0.1957 |
| Purpose: Social/Other | 0.1824 | 0.1834 | 0.1742 | 0.1835 | 0.1667 |
| Purpose: Work | 0.5679 | 0.5279 | 0.4854 | 0.4229 | 0.5359 |
| Access: Bicycle | 0.0239 | 0.0238 | 0.0264 | 0.0246 | 0.0279 |
| Access: Dropped off | 0.0629 | 0.0616 | 0.0627 | 0.0453 | 0.0767 |
| Access: Drove/parked | 0.013 | 0.0134 | 0.0158 | 0.0131 | 0.018 |
| Access: Walked | 0.9002 | 0.9012 | 0.8951 | 0.9169 | 0.8774 |
| Vehicle available: No | 0.7331 | 0.7445 | 0.7491 | 0.8104 | 0.6996 |
| Vehicle available: Yes | 0.2669 | 0.2555 | 0.2509 | 0.1896 | 0.3004 |
| Income: \$20,000-\$39,999 | 0.2827 | 0.2756 | 0.2758 | 0.2921 | 0.2627 |
| Income: \$40,000-\$59,999 | 0.1794 | 0.18 | 0.182 | 0.1467 | 0.2105 |
| Income: \$60,000 or more | 0.1376 | 0.1312 | 0.1268 | 0.058 | 0.1822 |
| Income: No answer | 0.1239 | 0.1293 | 0.1324 | 0.1444 | 0.1227 |
| Income: Under \$20,000 | 0.2763 | 0.2839 | 0.2831 | 0.3589 | 0.2219 |

**Sheet: Cash riders**

| Card and cash riders, average weekday, revised method |   |   |   |
|---|---|---|---|
|   | Card | Cash (no tap) | All |
| Boardings | 2722.2 | 1912.4 | 4634.6 |
| Transfers | 709 | 254.959 | 963.959 |
| Linked trips | 2013.2 | 1657.44 | 3670.64 |
| Boardings per linked trip | 1.3522 | 1.1538 | 1.2626 |
| Miles per boarding | 3.6691 | 2.8734 | 3.3408 |
| Settings and checks of the cash estimate | Value |   |   |
| Share of cash riders using Cascade Transit Center who are transferring (2025 survey, short rides restored) | 0.9107 |   |   |
| questionnaires behind that share | 139 |   |   |
| Linked trips per weekday if that share were 5 points lower | 3684.64 |   |   |
| Linked trips per weekday if it were 5 points higher | 3656.64 |   |   |
| Check: same procedure tried on card riders with their alighting stops hidden, R² with the true zone table | 0.9966 |   |   |
| share of trips put in the wrong cell in that trial | 0.0474 |   |   |
| Cash zone table against survey cash riders, short rides restored, R² | 0.9504 |   |   |

**Sheet: Bus clocks**

| Farebox clock against vehicle location clock, by bus |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Bus | Taps in the week | Days used | Taps that fit an open door, clocks as found | Same, best shift | Shift applied to tap time (seconds) | Farebox clock |
| 1701 | 593 | 5 | 0.9882 | 0.9882 | 0 | correct |
| 1702 | 660 | 5 | 0.9879 | 0.9879 | 0 | correct |
| 1703 | 473 | 4 | 0.9831 | 0.9831 | 0 | correct |
| 1704 | 668 | 5 | 0.9865 | 0.9865 | 0 | correct |
| 1706 | 559 | 5 | 0.9875 | 0.9875 | 0 | correct |
| 1707 | 521 | 4 | 0.9923 | 0.9923 | 0 | correct |
| 1901 | 396 | 4 | 0.9874 | 0.9874 | 0 | correct |
| 1902 | 604 | 5 | 0.995 | 0.995 | 0 | correct |
| 1903 | 465 | 4 | 0.9871 | 0.9871 | 0 | correct |
| 1904 | 518 | 4 | 0.112 | 0.9826 | -345 | 5 min 45 s fast |
| 1905 | 611 | 5 | 0.9918 | 0.9918 | 0 | correct |
| 1907 | 469 | 4 | 0.1279 | 0.9893 | -455 | 7 min 35 s fast |
| 1908 | 534 | 5 | 0.985 | 0.985 | 0 | correct |
| 1909 | 551 | 5 | 0.9873 | 0.9873 | 0 | correct |
| 2101 | 474 | 5 | 0.9895 | 0.9895 | 0 | correct |
| 2102 | 595 | 5 | 0.9933 | 0.9933 | 0 | correct |
| 2103 | 617 | 5 | 0.2269 | 0.987 | 265 | 4 min 25 s slow |
| 2104 | 305 | 3 | 0.9836 | 0.9836 | 0 | correct |
| 2105 | 436 | 5 | 0.9885 | 0.9885 | 0 | correct |
| 2106 | 652 | 5 | 0.9877 | 0.9877 | 0 | correct |
| 2107 | 438 | 4 | 0.9817 | 0.9817 | 0 | correct |
| 2301 | 564 | 5 | 0.9876 | 0.9876 | 0 | correct |
| 2302 | 353 | 3 | 0.9915 | 0.9915 | 0 | correct |
| 2303 | 422 | 5 | 0.9905 | 0.9905 | 0 | correct |
| 2304 | 695 | 5 | 0.9885 | 0.9885 | 0 | correct |
| 2305 | 438 | 4 | 0.9886 | 0.9886 | 0 | correct |
| The same shift was found on every day the bus ran with 30 or more taps, to within 5 seconds. The three buses kept to the timetable as well as the rest by the vehicle location clock, so it is the farebox clock that is wrong. |   |   |   |   |   |   |

**Sheet: Cell reliability**

| How far each zone cell can be relied on: A 50 or more trips, B 10 to 50, C under 10 (indicative only) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From zone | Name | 01 | 02 | 03 | 04 | 05 | 06 | 07 | 08 | 09 | 10 | 11 |
| 01 | Cascade Center | A | A | A | B | B | B | C | C | A | B | A |
| 02 | 28th Street West | A | A | B | B | B | B | C | C | B | B | B |
| 03 | Burton-Breton | A | B | A | B | C | C | C | C | B | B | B |
| 04 | Airport-Patterson | B | B | B | A | C | C | B | C | B | B | B |
| 05 | Ada | B | B | C | C | B | B | C | C | C | C | C |
| 06 | Lowell | B | B | C | C | B | A | C | C | C | C | C |
| 07 | Caledonia | C | C | C | B | C | C | A | B | C | C | C |
| 08 | Middleville | C | C | C | C | C | C | B | B | C | C | C |
| 09 | Kentwood South | A | B | B | B | C | C | C | C | A | B | B |
| 10 | Forest Hills-Campus | B | B | B | B | C | C | C | C | B | A | B |
| 11 | Thornapple East | A | B | B | B | C | C | C | C | B | B | A |
| Class | Number of cells | Share of trips | Day-to-day margin |   |   |   |   |   |   |   |   |   |
| A | 17 | 0.6776 | 0.0812 |   |   |   |   |   |   |   |   |   |
| B | 50 | 0.2851 | 0.1439 |   |   |   |   |   |   |   |   |   |
| C | 54 | 0.0373 | 0.3847 |   |   |   |   |   |   |   |   |   |
| Margin: half-width of a 95% interval for the five-day average, card riders only, from differences between the five days. It does not cover error in the cash estimate, nor change from one season to another. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 2027 survey options**

| October 2027 on-board survey: size, cost and precision |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Fixed cost | 43500 |   |   |   |   |   |   |
| Field cost per usable questionnaire | 98 |   |   |   |   |   |   |
| Allowance for clustering and weighting | 1.3 |   |   |   |   |   |   |
| Cash share of linked trips | 0.4515 |   |   |   |   |   |   |
| Option | Cash riders | Card riders | Total | Cost | Margin, all riders (points) | Margin, cash riders (points) | Margin, card riders (points) |
| Cancel | 0 | 0 | 0 | 0 | none | none | none |
| 400 questionnaires | 235 | 165 | 400 | 82700 | 5.796 | 7.2889 | 8.6987 |
| 600, recommended | 350 | 250 | 600 | 102300 | 4.7218 | 5.9726 | 7.0669 |
| 800 questionnaires | 465 | 335 | 800 | 121900 | 4.0848 | 5.1817 | 6.1049 |
| Full survey as planned | 504 | 896 | 1400 | 180700 | 3.0401 | 4.9772 | 3.7329 |
| Margin: 95% interval for a share near 50 percent. The full survey is split by payment as in 2025 (36 percent cash). Unit costs are from the 2025 survey report, section 7; the contractor should confirm the field cost when questionnaires are set by type of payment. |   |   |   |   |   |   |   |
| Recommended 600 questionnaires by route |   |   |   |   |   |   |   |
| Route | Cash riders | Card riders | Total |   |   |   |   |
| 10 28th Street | 70 | 47 | 117 |   |   |   |   |
| 20 Burton - Breton | 47 | 32 | 79 |   |   |   |   |
| 30 Patterson - Airport | 25 | 25 | 50 |   |   |   |   |
| 40 Ada - Lowell | 31 | 25 | 56 |   |   |   |   |
| 50 Caledonia - Middleville | 25 | 25 | 50 |   |   |   |   |
| 60 Forest Hills - Campus | 39 | 30 | 69 |   |   |   |   |
| 70 Kentwood South | 54 | 41 | 95 |   |   |   |   |
| 80 Cascade Local | 59 | 25 | 84 |   |   |   |   |
| All | 350 | 250 | 600 |   |   |   |   |
| Shared out by cash boardings (APC less taps) and by taps, with at least 25 of each on every route. |   |   |   |   |   |   |   |

… (1 more sheets in the original file: Notes)
