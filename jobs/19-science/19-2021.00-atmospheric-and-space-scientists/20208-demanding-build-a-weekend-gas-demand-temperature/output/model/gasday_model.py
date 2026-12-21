#!/usr/bin/env python3
"""
gasday_model.py - calibrated gas-day temperatures and pool gas use from KREPS v4.0

Everyday use (needs model_fit.json beside this file; see HOW_TO_RUN.txt):

    python gasday_model.py forecast --kreps kreps_v4_2026121800.nc --snow snow_board_log.csv

Refit or re-test on the history (needs the whole shared folder):

    python gasday_model.py fit      --data <shared folder>
    python gasday_model.py backtest --data <shared folder> --out backtest.xlsx

Needs Python 3.9+ with numpy, pandas, scipy and openpyxl. No internet.

HOW THE MODEL WORKS
 1. Gas-day average. KREPS gives temperature every 6 h in UTC. Straight-line
    interpolation to the 24 hourly readings from 9:00 am Central clock time
    (15 UTC in winter, 14 UTC in daylight time) gives each member's gas day.
 2. Correction, fitted on the version 4.0 reforecasts of winters 2021-22 to
    2025-26 (not on version 3.2, which had different errors):
       correction = lead-time constant
                  + slope x (forecast below 35 F) + slope x (forecast above 35 F)
                  + town offset
                  + snow term     (snow on the board and in the model)
                  + ghost term    (snow in the model, none on the board)
                  + missing term  (snow on the board, none in the model);
                    fades with forecast thaw and with lead time
 3. Odds. Past errors of the model, each taken from a winter left out of the
    fit, are drawn as whole sets (six towns and all days together), so a miss
    in one town goes with misses in the others, as it does in real life.
 4. Pool use. Use equations Rev 7, with independent equation error by town.
    Marlow Ferry's equation was fitted to the old roof thermometer, so the
    airfield forecast is put back on the roof footing before it is used.
 5. Package quantity (Policy 12.2). Smallest multiple of 100 Dth that pool use
    has no more than a 10% chance of topping on ANY of the gas days.
"""
import argparse
import json
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent

# ----------------------------------------------------------------- settings
ST = ["WX01", "WX02", "WX03", "WX04", "WX05", "WX06"]
TOWN = ["Marlow Ferry", "Saint Odile", "Corbin Hill", "Trenholm", "Vandry", "Dutch Prairie"]
# Use equations, Rev 7, N. Kennedy, 3 Nov 2026: base, slope, standard error.
BASE = np.array([1940, 870, 655, 790, 430, 345], float)
SLOPE = np.array([412, 187, 138, 166, 94, 71], float)
USE_SE = np.array([640, 330, 260, 310, 180, 150], float)
# Policy 12.3, Dth per gas day
FIRM, INTERRUPTIBLE, PROPANE = 68000, 3000, 5000
MAX_CHANCE = 0.10                      # Policy 12.2

MOVE_DATE = pd.Timestamp("2025-09-16")  # WX01 moved from roof to airfield
DAYS = range(7)                         # days out handled (0 = gas day starting on run date)
KNOT = 35.0                             # deg F, bend in the correction
THAW = 15.0                             # deg F-days of forecast thaw that cut the missing-snow term to 37%
FADE = 8.0                              # days of lead time that do the same
NSIM = 200000
SEED = 1216


class Stop(Exception):
    """A problem the person running the script has to fix."""


# ------------------------------------------------------------- reading files
def read_kreps(path):
    from scipy.io import netcdf_file
    path = Path(path)
    if not path.exists():
        raise Stop(f"Cannot find the KREPS file: {path}")
    try:
        nc = netcdf_file(str(path), "r", mmap=False)
    except Exception as e:
        raise Stop(f"{path.name} is not a readable KREPS NetCDF file ({e}). Download it again.")
    v = nc.variables
    need = {"t2m", "snod", "init", "lead", "station"}
    if not need <= set(v):
        raise Stop(f"{path.name} lacks {sorted(need - set(v))}. This needs a version 4.0 file with members "
                   "(not the version 3.2 archive).")
    if b"v4" not in getattr(nc, "source", b""):
        raise Stop(f"{path.name} is from {getattr(nc, 'source', b'?').decode()}; the model is fitted to v4.0 only.")

    def unpack(x):
        # packed 16-bit integers: value = stored x scale_factor + add_offset
        return x.data.astype("f8") * round(float(x.scale_factor), 8) + round(float(x.add_offset), 6)
    stn = [b"".join(r).decode().strip() for r in v["station"].data]
    if sorted(stn) != ST:
        raise Stop(f"Unexpected stations in {path.name}: {stn}")
    o = [stn.index(s) for s in ST]
    t = (unpack(v["t2m"])[:, :, o, :] - 273.15) * 1.8 + 32
    if not (-60 < t.min() and t.max() < 125):
        raise Stop(f"{path.name} has impossible temperatures ({t.min():.0f} to {t.max():.0f} F).")
    if list(v["lead"].data) != list(range(0, 193, 6)):
        raise Stop(f"{path.name}: lead times are not 0 to 192 h by 6.")
    init = pd.Timestamp("2000-01-01") + pd.to_timedelta(v["init"].data.astype("i8"), unit="h")
    return {"init": pd.DatetimeIndex(init), "t": t, "snow_in": unpack(v["snod"])[:, o] / 0.0254}


def read_stations(path):
    t = pd.read_csv(path, parse_dates=["time_cst"]).set_index("time_cst")[ST]
    return t.where(t > -90)                                  # -99.9 = no reading


def read_boards(path):
    """Snow depth in inches, by reading date (6:00 pm CST). T = trace, M = missed."""
    path = Path(path)
    if not path.exists():
        raise Stop(f"Cannot find the snow board log: {path}")
    s = pd.read_csv(path, dtype=str)
    s["date"] = pd.to_datetime(s["date"])
    s["d"] = pd.to_numeric(s["depth_in"].str.strip().replace({"T": "0.05"}), errors="coerce")
    return s.pivot_table(index="date", columns="station", values="d", aggfunc="last", dropna=False).reindex(columns=ST)


# ------------------------------------------------------------- gas-day means
def central_daylight(d):
    """True if 9:00 am on date d is daylight time (US rule since 2007)."""
    a = pd.Timestamp(d.year, 3, 8); a += pd.Timedelta(days=(6 - a.weekday()) % 7)
    b = pd.Timestamp(d.year, 11, 1); b += pd.Timedelta(days=(6 - b.weekday()) % 7)
    return a <= d < b


def station_gasday(T, d):
    """Mean of the 24 readings from 9:00 am Central. Loggers stay on CST. Gaps up to 3 h are bridged."""
    h = 8 if central_daylight(d) else 9
    x = T.reindex(pd.date_range(d + pd.Timedelta(hours=h), periods=24, freq="h"))
    x = x.interpolate(limit=3, limit_area="inside")
    return x.mean().where(x.notna().all())


def lead_weights(run, day):
    """Weights on the 33 lead times that give the mean of the 24 hourly values of a gas day."""
    d = run + pd.Timedelta(days=day)
    h0 = 24 * day + (14 if central_daylight(d) else 15)
    w = np.zeros(33)
    for h in range(h0, h0 + 24):
        j, f = h // 6, (h % 6) / 6
        w[j] += (1 - f) / 24
        if f:
            w[j + 1] += f / 24
    return w


def model_gasdays(t, run):
    """t: lead x station x member (F) -> day x station x member."""
    return np.stack([np.tensordot(lead_weights(run, d), t, axes=(0, 0)) for d in DAYS])


# ------------------------------------------------------------ building tables
def add_features(q):
    """q needs: init, day, s, m (member mean, F), smod, board (inches)."""
    q = q.sort_values(["init", "s", "day"]).reset_index(drop=True)
    over = (q.m - 32).clip(lower=0)
    q["thaw"] = over.groupby([q.init, q.s]).cumsum() - over / 2
    mod, brd = q.smod >= 0.5, q.board >= 1
    q["snow"] = (mod & brd) * 1.0
    q["ghost"] = (mod & ~brd) * 1.0
    q["missing"] = (~mod & brd) * np.exp(-q.thaw / THAW - q.day / FADE)
    return q


def table(K, boards, T=None):
    """One row per run, day out and town."""
    out, cache = [], {}
    for i, run in enumerate(K["init"]):
        g = model_gasdays(K["t"][i], run)
        m, s2 = g.mean(-1), g.var(-1, ddof=1).mean(-1)       # spread pooled over towns
        ev = run - pd.Timedelta(days=1)                      # 6:00 pm CST board = 00 UTC run time
        for d in DAYS:
            gd = run + pd.Timedelta(days=d)
            if T is not None and gd not in cache:
                cache[gd] = station_gasday(T, gd)
            for k, s in enumerate(ST):
                b = boards[s].get(ev, np.nan)
                out.append((run, d, gd, s, m[d, k], s2[d], K["snow_in"][i, k], b,
                            cache[gd][s] if T is not None else np.nan))
    q = pd.DataFrame(out, columns=["init", "day", "gd", "s", "m", "s2", "smod", "board", "obs"])
    return add_features(q)


# -------------------------------------------------------------------- fitting
def shrink(m, day, fit, n):
    """Average of n members carries sampling noise; pull it toward the lead-time normal by the share that is noise."""
    M, V, S = (np.array(fit[k])[day] for k in ("m_bar", "m_var", "s2_bar"))
    return M + V / (V + S / n) * (m - M)


def design(q, fit, n):
    day = q.day.to_numpy()
    m = shrink(q.m.to_numpy(), day, fit, n)
    X = np.zeros((len(q), 3 * 7 + 5 + 3))
    r = np.arange(len(q))
    X[r, day] = 1
    X[r, 7 + day] = np.minimum(m - KNOT, 0)
    X[r, 14 + day] = np.maximum(m - KNOT, 0)
    for j, s in enumerate(ST[1:]):
        X[:, 21 + j] = q.s == s
    X[:, 26], X[:, 27], X[:, 28] = q.snow, q.ghost, q.missing
    return X, m


COEF = [f"const_d{d}" for d in DAYS] + [f"below35_d{d}" for d in DAYS] + [f"above35_d{d}" for d in DAYS] + \
       [f"town_{s}" for s in ST[1:]] + ["snow", "ghost", "missing"]


def fit_mean(q, n):
    """Least squares, each lead time weighted by its own error size. q.y = station gas-day average (airfield footing)."""
    g = q.groupby("day")
    fit = {"m_bar": g.m.mean().tolist(), "m_var": g.m.var().tolist(), "s2_bar": g.s2.mean().tolist()}
    X, m = design(q, fit, n)
    y = q.y.to_numpy() - m
    w = np.ones(len(q))
    for _ in range(2):
        A = X * w[:, None]
        b = np.linalg.solve(A.T @ X, A.T @ y)
        v = pd.Series((y - X @ b) ** 2).groupby(q.day.to_numpy()).mean()
        w = 1 / v.to_numpy()[q.day.to_numpy()]
    fit["coef"] = b.tolist()
    return fit


def mean_of(q, fit, n):
    X, m = design(q, fit, n)
    return m + X @ np.array(fit["coef"])


def sigma_of(day, s2, fit, n):
    """Error size by lead time, nudged by the run's own spread. Five members measure spread poorly, thirty better."""
    g = fit["spread_gain"] * (fit["trust5"] if n <= 10 else fit["trust30"])
    r = np.clip(np.asarray(s2) / np.array(fit["s2_bar"])[day], 0.3, 2.5)
    return np.sqrt(np.array(fit["err_var"])[day] * (1 + g * (r - 1)))


def airfield_shift(T):
    """WX01 step at the move: WX01 against the other five towns, before and after (deg F, negative = colder now)."""
    days = [d for d in pd.date_range(T.index[0].normalize(), T.index[-1].normalize()) if d.month >= 10 or d.month <= 4]
    D = pd.DataFrame({d: station_gasday(T, d) for d in days}).T.dropna()
    A = np.c_[np.ones(len(D)), D[ST[1:]]]
    old = np.asarray(D.index < MOVE_DATE)
    c = np.linalg.lstsq(A[old], D.WX01[old], rcond=None)[0]
    r = D.WX01 - A @ c
    yr = np.where(D.index.month >= 7, D.index.year, D.index.year - 1)
    return r[~old].mean(), r.groupby(yr).agg(["mean", "std", "count"])


def full_fit(q, n):
    """Mean, left-out-winter errors, error sizes."""
    fit = fit_mean(q, n)
    e = pd.Series(np.nan, index=q.index)
    for w in q.win.unique():
        out = q.win == w
        e[out] = q.y[out] - mean_of(q[out], fit_mean(q[~out], n), n)
    fit["err_var"] = (e ** 2).groupby(q.day).mean().tolist()
    # how much of the squared error goes with the run's spread (one number for all lead times)
    ev, sb = np.array(fit["err_var"])[q.day], np.array(fit["s2_bar"])[q.day]
    a, b = q.s2 / sb - 1, e ** 2 / ev - 1
    # reliability of a spread measured with 5 or 30 members (log-variance; noise of a variance is about 2/(n-1))
    tot = np.log(q.drop_duplicates(["init", "day"]).s2 / q.drop_duplicates(["init", "day"]).day.map(
        dict(enumerate(fit["s2_bar"])))).var()
    noise5 = 0.45                                            # measured by drawing 5 of 30 in the real-time runs
    true = max(tot - noise5, 0.05)
    fit["trust5"], fit["trust30"] = true / (true + noise5), true / (true + noise5 * 4 / 29)
    fit["spread_gain"] = float(np.clip((a * b).sum() / (a * a).sum() / fit["trust5"], 0, 1))
    sg = sigma_of(q.day.to_numpy(), q.s2.to_numpy(), fit, n)
    z = (e / sg).to_frame("z").assign(init=q.init, day=q.day, s=q.s)
    Z = z.pivot(index="init", columns=["day", "s"], values="z").reindex(
        columns=pd.MultiIndex.from_product([DAYS, ST]))
    return fit, e, Z


def training_table(data):
    data = Path(data)
    T, B = read_stations(data / "station_hourly_temps.csv"), read_boards(data / "snow_board_log.csv")
    shift, by_winter = airfield_shift(T)
    B = B.ffill(limit=2)                                     # the odd missed board: use the day before
    q = table(read_kreps(data / "kreps_v4_reforecast.nc"), B, T)
    q = put_on_airfield(q, shift)
    return q.dropna(subset=["obs", "board"]).reset_index(drop=True), T, B, shift, by_winter


def put_on_airfield(q, shift):
    roof = (q.s == "WX01") & (q.gd < MOVE_DATE)
    q["y"] = q.obs + shift * roof
    q["win"] = np.where(q.init.dt.month >= 7, q.init.dt.year, q.init.dt.year - 1)
    return q


def missing_se(q, n, reps=200):
    """Week-by-week bootstrap of the missing-snow term, the thinnest part of the fit."""
    rng = np.random.default_rng(SEED)
    wk = ((q.init - pd.Timestamp("2021-01-01")).dt.days // 7).to_numpy()
    rows = {k: np.where(wk == k)[0] for k in np.unique(wk)}
    keys = list(rows)
    b = [fit_mean(q.iloc[np.concatenate([rows[keys[i]] for i in rng.integers(0, len(keys), len(keys))])]
                  .reset_index(drop=True), n)["coef"][28] for _ in range(reps)]
    return float(np.std(b))


def cmd_fit(a):
    q, T, B, shift, bw = training_table(a.data)
    fit, e, Z = full_fit(q, 5)
    fit["airfield_shift"] = float(shift)
    fit["missing_se"] = missing_se(q, 5)
    fit["errors"] = np.round(Z.dropna().to_numpy(), 3).tolist()
    fit["fitted_on"] = f"KREPS v4.0 reforecasts {q.init.min():%d %b %Y} to {q.init.max():%d %b %Y}, {q.init.nunique()} runs"
    Path(a.model).write_text(json.dumps(fit))
    print(f"Wrote {a.model}\n{fit['fitted_on']}; {len(fit['errors'])} error sets")
    for k, v in zip(COEF, fit["coef"]):
        print(f"  {k:14s}{v:8.3f}")
    print(f"  airfield minus roof {shift:.2f} F; missing-snow standard error {fit['missing_se']:.2f}")
    print("  typical error by days out (F):", np.sqrt(fit["err_var"]).round(2))
    print(f"  spread gain {fit['spread_gain']:.2f}, trust in spread 5/30 members {fit['trust5']:.2f}/{fit['trust30']:.2f}")


# --------------------------------------------------------- forecast and odds
def simulate(q, days, fit, n, errors, nsim=NSIM, seed=SEED, se_miss=None):
    """Simulated town temperatures (airfield footing) and pool use: nsim x days x towns, nsim x days."""
    rng = np.random.default_rng(seed)
    q = q.copy()
    q["mid"] = mean_of(q, fit, n)
    q["sg"] = sigma_of(q.day.to_numpy(), q.s2.to_numpy(), fit, n)
    q = q[q.day.isin(days)].sort_values(["day", "s"])
    shape = (len(days), len(ST))
    mid, sg, miss = (q[c].to_numpy().reshape(shape) for c in ("mid", "sg", "missing"))
    E = np.asarray(errors).reshape(len(errors), 7, 6)[:, list(days), :]
    E = E - E.mean(0)
    t = mid + sg * E[rng.integers(0, len(E), nsim)]
    if se_miss is None:
        se_miss = fit.get("missing_se", 0.0)
    t = t + rng.normal(0, se_miss, (nsim, 1, 1)) * miss
    return t, pool_use(t, fit["airfield_shift"], rng)


def pool_use(t, shift, rng=None):
    """Rev 7 equations. Marlow Ferry goes back to the roof footing its equation was fitted on."""
    t = np.array(t, float)
    t[..., 0] = t[..., 0] - shift
    u = BASE + SLOPE * np.clip(65 - t, 0, None)
    if rng is not None:
        u = np.clip(u + rng.normal(0, USE_SE, u.shape), 0, None)
    return u.sum(-1)


def package_quantity(use):
    """Smallest multiple of 100 with no more than a 10% chance of being topped on any day. use: nsim x days."""
    top = use.max(1)
    q = int(np.floor(np.quantile(top, 1 - MAX_CHANCE) / 100) * 100)
    while (top > q).mean() > MAX_CHANCE:
        q += 100
    return q


def board_for(run, boards, typed):
    ev = run - pd.Timedelta(days=1)
    if typed:
        v = [float(x) for x in typed.split(",")]
        if len(v) != 6:
            raise Stop("--boards needs six depths in inches, in the order " + ", ".join(ST))
        return pd.DataFrame([v], index=[ev], columns=ST), ["Snow depths typed in by hand."]
    if boards is None:
        raise Stop("Give the snow board log with --snow, or type the six depths with --boards.")
    notes = []
    row = boards.reindex([ev]).iloc[0].copy()
    if row.isna().all():
        raise Stop(f"The snow board log has no 6:00 pm readings for {ev:%A %d %B %Y}, the evening this run starts. "
                   f"Its last day is {boards.index.max():%d %B %Y}. Get the updated log from the towns, or type the six "
                   f"depths in inches ({', '.join(ST)}), for example:  --boards 6,5,0,7,5,0")
    for s in ST:
        if np.isnan(row[s]):
            prev = boards[s][(boards.index < ev) & (boards.index >= ev - pd.Timedelta(days=2))].dropna()
            if not len(prev):
                raise Stop(f"{s} has no snow reading for {ev:%d %b} or the two days before. Use --boards to type it.")
            row[s] = prev.iloc[-1]
            notes.append(f"CHECK: {s} snow reading missed on {ev:%d %b}; used {prev.index[-1]:%d %b} ({row[s]:.0f} in).")
    return row.to_frame().T.set_axis([ev]), notes


def default_days(run):
    """Next Saturday, Sunday, Monday strictly after the run date (Wed, Thu and Fri runs give the coming weekend)."""
    k = (5 - run.weekday()) % 7 or 7
    return [k, k + 1, k + 2]


def make_forecast(kreps, boards, fit, typed=None, run=None, days=None):
    K = read_kreps(kreps)
    if run is None:
        if len(K["init"]) > 1:
            raise Stop("This file holds many runs. Name one with --run YYYY-MM-DD.")
        i = 0
    else:
        hit = np.where(K["init"] == pd.Timestamp(run))[0]
        if not len(hit):
            raise Stop(f"No run of {run} in this file.")
        i = int(hit[0])
    K = {"init": K["init"][[i]], "t": K["t"][[i]], "snow_in": K["snow_in"][[i]]}
    run, n = K["init"][0], K["t"].shape[-1]
    if days:
        days = sorted((pd.Timestamp(d) - run).days for d in days.split(","))
    else:
        days = default_days(run)
    if min(days) < 0 or max(days) > 6:
        raise Stop(f"The run of {run:%a %d %b %Y} covers gas days {run:%d %b} to {run + pd.Timedelta(days=6):%d %b} only; "
                   "asked for " + ", ".join(f"{run + pd.Timedelta(days=d):%a %d %b}" for d in days) + ".")
    B, notes = board_for(run, boards, typed)
    if n != 30:
        notes.append(f"CHECK: the file has {n} members, not 30.")
    q = table(K, B)
    t, use = simulate(q, days, fit, n, fit["errors"])
    row = q[q.day == days[0]].set_index("s")
    for s in ST:
        if row.missing[s] > 0:
            notes.append(f"{TOWN[ST.index(s)]}: {row.board[s]:.0f} in of snow on the board, none in the model. Missing-snow term applied.")
    raw = np.stack([model_gasdays(K["t"][0], run)[d].mean(-1) for d in days])
    return {"run": run, "n": n, "days": days, "dates": [run + pd.Timedelta(days=d) for d in days], "t": t, "use": use,
            "raw": raw, "board": row.board.to_numpy(), "smod": row.smod.to_numpy(), "q": package_quantity(use),
            "notes": notes, "table": q}


# -------------------------------------------------------------------- output
def sources(q):
    """Split the quantity by source in the order of Policy 12.3."""
    a = min(q, FIRM); b = min(max(q - FIRM, 0), INTERRUPTIBLE); c = min(max(q - FIRM - INTERRUPTIBLE, 0), PROPANE)
    return a, b, c, q - a - b - c


def orders(f):
    """What to order and by when (Policy 12.3), as lines of text."""
    a, b, c, short = sources(f["q"])
    say = lambda x: f"{x:%a %d %b}, " + f"{(x.hour - 1) % 12 + 1}:{x:%M} {'am' if x.hour < 12 else 'pm'}"
    L = [f"Firm pipeline {a:,} Dth per day: purchase closes Friday 11:30 am."]
    start = [d + pd.Timedelta(hours=9) for d in f["dates"]]
    posted = f["run"] + pd.Timedelta(hours=3, minutes=30)     # 09:30 UTC, when the run is out
    def line(d, due):
        return f"{d:%a}: by {say(due)}" + (" - ALREADY PAST when this run came out" if due < posted else "")
    if b:
        L.append(f"Interruptible customers ({b:,} of {INTERRUPTIBLE:,} Dth per day): " +
                 "; ".join(line(d, d.normalize() - pd.Timedelta(hours=9)) for d in start) + ".")
    if c:
        L.append(f"Propane-air plant ({c:,} of {PROPANE:,} Dth per day): " +
                 "; ".join(line(d, d - pd.Timedelta(hours=36)) for d in start) + ".")
    if short:
        L.append(f"STILL SHORT by {short:,} Dth per day with every source in use. Tell the Director and General Manager now.")
    return L


def report(f):
    L = [f"KREPS run {f['run']:%a %d %b %Y} 00 UTC, {f['n']} members", ""]
    L.append("Gas-day average temperature, deg F: middle (low to high; 80% range)")
    L.append(" " * 15 + "".join(f"{d:%a %d %b}".rjust(20) for d in f["dates"]))
    p = np.quantile(f["t"], [.1, .5, .9], axis=0)
    for k, s in enumerate(TOWN):
        L.append(f"{s:15s}" + "".join(f"{p[1, j, k]:.0f} ({p[0, j, k]:.0f} to {p[2, j, k]:.0f})".rjust(20) for j in range(len(f["days"]))))
    u = np.quantile(f["use"], [.1, .5, .9], axis=0)
    L += ["", "Pool use, Dth"]
    for j, d in enumerate(f["dates"]):
        L.append(f"  {d:%a %d %b}: middle {u[1, j]:,.0f}, low {u[0, j]:,.0f}, high {u[2, j]:,.0f}; chance above {FIRM:,}: {(f['use'][:, j] > FIRM).mean():.0%}")
    top = f["use"].max(1)
    a, b, c, short = sources(f["q"])
    L += ["", f"PACKAGE QUANTITY (Policy 12.2): {f['q']:,} Dth per day",
          f"  firm pipeline {a:,} + interruptible {b:,} + propane-air {c:,}" + (f"; STILL SHORT {short:,}" if short else ""),
          *["  " + x for x in orders(f)], "", "Chance pool use tops, on any of the days:"]
    L += [f"  {v:,} Dth ({w}): {(top > v).mean():.1%}" for v, w in
          ((FIRM, "firm transport"), (FIRM + INTERRUPTIBLE, "plus interruptible"), (FIRM + INTERRUPTIBLE + PROPANE, "plus propane-air"))]
    if f["notes"]:
        L += ["", "Notes"] + ["  " + x for x in f["notes"]]
    return "\n".join(L)


def write_workbook(f, path):
    from openpyxl import Workbook
    from openpyxl.styles import Alignment, Font
    from openpyxl.worksheet.properties import PageSetupProperties
    wb = Workbook(); ws = wb.active; ws.title = "Forecast"
    bold = Font(name="Calibri", size=11, bold=True)
    p, u, top = np.quantile(f["t"], [.1, .5, .9], axis=0), np.quantile(f["use"], [.1, .5, .9], axis=0), f["use"].max(1)
    a, b, c, short = sources(f["q"])
    rows = [["Weekend package forecast"], [f"KREPS run of 00 UTC {f['run']:%A %d %B %Y}"], [],
            ["Package quantity, Dth per day", f["q"]], ["  Firm pipeline", a], ["  Interruptible", b], ["  Propane-air", c],
            ["  Not covered by any source", short], *[[x] for x in orders(f)], [], ["Chance on any of the days that pool use tops"],
            *[[f"  {v:,} Dth", float((top > v).mean())] for v in (FIRM, FIRM + INTERRUPTIBLE, FIRM + INTERRUPTIBLE + PROPANE)], [],
            ["Pool use by gas day, Dth", "Low (1 in 10 below)", "Middle", "High (1 in 10 above)", f"Chance above {FIRM:,}"],
            *[[d.to_pydatetime().date(), *(round(float(x), -1) for x in u[:, j]), float((f["use"][:, j] > FIRM).mean())] for j, d in enumerate(f["dates"])], [],
            ["Town", "Gas day", "Low, deg F", "Middle, deg F", "High, deg F", "KREPS uncorrected, deg F", "Snow on board, in", "Snow in model at start, in"]]
    for k, s in enumerate(TOWN):
        for j, d in enumerate(f["dates"]):
            rows.append([s, d.to_pydatetime().date(), *(round(float(x), 1) for x in p[:, j, k]), round(float(f["raw"][j, k]), 1), float(f["board"][k]), round(float(f["smod"][k]), 1)])
    rows += [[]] + [[x] for x in f["notes"]]
    for r in rows:
        ws.append(r)
    for r in ws.iter_rows():
        for x in r:
            if hasattr(x.value, "year"):
                x.number_format = "ddd d mmm yyyy"
            elif isinstance(x.value, (int, float)) and not isinstance(x.value, bool):
                x.number_format = "0.0%" if isinstance(x.value, float) and 0 <= x.value < 1 and x.row < 24 and x.column in (2, 5) else ("#,##0" if isinstance(x.value, int) or abs(x.value) >= 1000 else "0.0")
        if r[0].value in ("Town", "Weekend package forecast") or str(r[0].value).startswith(("Package", "Pool use", "Chance on")):
            for x in r:
                x.font = bold
                if x.column > 1:
                    x.alignment = Alignment(horizontal="right")
    for col, w in zip("ABCDEFGH", (44, 20, 14, 20, 20, 25, 18, 26)):
        ws.column_dimensions[col].width = w
    ws.page_setup.orientation, ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = "landscape", 1, 1
    ws.sheet_properties.pageSetUpPr = PageSetupProperties(fitToPage=True)
    wb.save(path)


def load_fit(path):
    p = Path(path)
    if not p.exists():
        raise Stop(f"Cannot find {p}. Keep model_fit.json in the same folder as this script.")
    return json.loads(p.read_text())


def cmd_forecast(a):
    fit = load_fit(a.model)
    f = make_forecast(a.kreps, read_boards(a.snow) if a.snow else None, fit, a.boards, a.run, a.days)
    txt = report(f)
    out = Path(a.out or f"weekend_forecast_{f['run']:%Y%m%d}00.xlsx")
    write_workbook(f, out)
    print(txt + f"\n\nSaved to {out}")


# ------------------------------------------------------------------ back-test
def floyd(q, window=30, least=10):
    """30-day bias rule: average miss of the runs of the last 30 days that have verified, by town and days out."""
    out = pd.Series(np.nan, index=q.index)
    for (_, d), g in q.assign(miss=q.obs - q.m).groupby(["s", "day"]):
        z = g.set_index("init").miss.dropna()
        for i, run in zip(g.index, g.init):
            h = z[(z.index >= run - pd.Timedelta(days=window)) & (z.index <= run - pd.Timedelta(days=d + 2))]
            if len(h) >= least:
                out[i] = h.mean()
    return out


def crps_sample(x, y):
    x = np.sort(x); n = len(x)
    return np.abs(x - y).mean() - ((2 * np.arange(1, n + 1) - n - 1) * x).sum() / n ** 2


def metered_use(data):
    """Metered sendout, winter 2024-25, brought to current meter counts (divided by 0.985, which puts it in line
    with the Rev 7 equations; multiplying would leave it 3% low)."""
    u = pd.read_excel(Path(data) / "town_use_equations_rev7.xlsx", sheet_name="Use 2024-25").iloc[:, :7]
    u = u[pd.to_numeric(u.iloc[:, 1], errors="coerce").notna()]
    return pd.Series(u.iloc[:, 1:].astype(float).sum(axis=1).to_numpy() / 0.985, index=pd.to_datetime(u.iloc[:, 0]))


def cmd_backtest(a):
    """Each winter forecast by a model fitted only on the other four. Same cases for both methods."""
    q, T, B, shift, bw = training_table(a.data)
    live = table(read_kreps(Path(a.data) / "kreps_v4_realtime_20261020_20261215.nc"), B, T)
    live = put_on_airfield(live, shift).dropna(subset=["obs"]); live["board"] = live.board.fillna(0)
    full, _, Zf = full_fit(q, 5)
    meters = metered_use(a.data)
    towns, packs = [], []
    for w in [*sorted(q.win.unique()), 2026]:
        if w == 2026:
            te, fit, Z, n, sh = live.reset_index(drop=True), full, Zf, 30, shift
        else:
            te, n = q[q.win == w].reset_index(drop=True), 5
            fit, _, Z = full_fit(q[q.win != w].reset_index(drop=True), 5)
            sh = bw["mean"][2026] if w == 2025 else shift    # winter 2025-26: shift from autumn 2026 only
        fit["airfield_shift"] = sh
        # station readings on the airfield footing that this fold is allowed to know
        te["truth"] = te.obs
        te["fl"] = te.m + floyd(te)
        te["mid"] = mean_of(te, fit, n)
        te["sg"] = sigma_of(te.day.to_numpy(), te.s2.to_numpy(), fit, n)
        roof = (te.s == "WX01") & (te.gd < MOVE_DATE)
        te["ours"] = te.mid - sh * roof                      # forecast of the thermometer as it stood that day
        te["winter"] = w
        E = Z.dropna().to_numpy()
        Es = (E - E.mean(0)).reshape(len(E), 7, 6)
        te["sd_members"] = np.sqrt(te.s2)
        rows = te.dropna(subset=["fl"]).copy()
        j = [ST.index(s) for s in rows.s]
        lo, hi = np.quantile(Es, .1, axis=0), np.quantile(Es, .9, axis=0)
        rows["in80"] = (rows.truth >= rows.ours + rows.sg * lo[rows.day, j]) & (rows.truth <= rows.ours + rows.sg * hi[rows.day, j])
        rows["below_low"] = rows.truth < rows.ours + rows.sg * lo[rows.day, j]
        rows["fl_in80"] = (rows.truth - rows.fl).abs() <= 1.2816 * rows.sd_members
        rows["crps"] = [crps_sample(o + s * Es[::4, d, k], y) for o, s, d, k, y in zip(rows.ours, rows.sg, rows.day, j, rows.truth)]
        g = np.random.default_rng(1).normal(size=200)
        rows["fl_crps"] = [crps_sample(f + s * g, y) for f, s, y in zip(rows.fl, rows.sd_members, rows.truth)]
        towns.append(rows)
        # packages of three gas days, as bought from each run
        rng = np.random.default_rng(SEED)
        for kind, days in (("Wed", [3, 4, 5]), ("Fri", [1, 2, 3])):
            for run, z in te.groupby("init"):
                z3 = z[z.day.isin(days)].sort_values(["day", "s"])
                if len(z3) < 18 or z3.fl.isna().any():
                    continue
                t, use = simulate(z, days, fit, n, E, nsim=3000, seed=int(rng.integers(1e9)), se_miss=0)
                # what the pool would have used on those days: readings through the equations, roof footing for WX01
                ob = z3.truth.to_numpy().reshape(3, 6).copy(); fl = z3.fl.to_numpy().reshape(3, 6).copy()
                rf = roof[z3.index].to_numpy().reshape(3, 6)[:, 0]
                fix = np.where(rf, 0, -shift)
                ob[:, 0] += fix; fl[:, 0] += fix             # same help for the 30-day rule
                eq = lambda x: (BASE + SLOPE * np.clip(65 - x, 0, None)).sum(-1)
                act = eq(ob) + rng.normal(0, np.sqrt((USE_SE ** 2).sum()), 3)
                mt = meters.reindex(run + pd.to_timedelta(days, unit="D")).to_numpy()
                use_from = "meters" if not np.isnan(mt).any() else "readings"
                act = mt if use_from == "meters" else act    # real meters where we have them
                sdp = SLOPE.sum() * z3.sd_members.to_numpy().reshape(3, 6)[:, 0] * 0.95
                c = rng.normal(size=(3000, 1)) * .7 + rng.normal(size=(3000, 3)) * .714
                fu = eq(fl) + sdp * c                        # his members as they come, smoothed to 30
                packs.append({"winter": w, "kind": kind, "run": run, "weekday": run.weekday(), "use_from": use_from, "actual_max": act.max(),
                              "act1": act[0], "act2": act[1], "act3": act[2],
                              "our_q": package_quantity(use), "our_mid": np.median(use.max(1)), "p68": (use.max(1) > FIRM).mean(),
                              "our_m1": np.median(use[:, 0]), "our_m2": np.median(use[:, 1]), "our_m3": np.median(use[:, 2]),
                              "fl_q": package_quantity(fu), "fl_p68": (fu.max(1) > FIRM).mean(),
                              "fl_m1": eq(fl)[0], "fl_m2": eq(fl)[1], "fl_m3": eq(fl)[2],
                              "raw_min": z3.m.min(), "raw_mean": (z3.m.to_numpy().reshape(3, 6) @ SLOPE / SLOPE.sum()).min(),
                              "missing": (z3.missing > 0).sum() >= 3})
    towns, packs = pd.concat(towns), pd.DataFrame(packs)
    with pd.ExcelWriter(a.out) as xw:
        towns.drop(columns=["y"]).to_excel(xw, sheet_name="towns", index=False)
        packs.to_excel(xw, sheet_name="packages", index=False)
        bw.to_excel(xw, sheet_name="airfield")
    for kind, dd in (("Wednesday run", [3, 4, 5]), ("Friday run", [1, 2, 3])):
        for nm, k in (("all", towns.m < 999), ("KREPS 25 F or colder", towns.m <= 25), ("missing snow", towns.missing > 0)):
            z = towns[k & towns.day.isin(dd) & (towns.winter < 2026)]
            print(f"{kind}, {nm}: {len(z)} town-days; typical miss {np.sqrt(((z.truth - z.ours) ** 2).mean()):.1f} v {np.sqrt(((z.truth - z.fl) ** 2).mean()):.1f} F (30-day rule); "
                  f"average miss {(z.truth - z.ours).mean():+.1f} v {(z.truth - z.fl).mean():+.1f}; in 80% range {z.in80.mean():.0%} v {z.fl_in80.mean():.0%}")
        z = packs[(packs.kind == kind[:3]) & (packs.winter < 2026)]
        print(f"{kind}: {len(z)} three-day packages; quantity topped {(z.actual_max > z.our_q).mean():.1%} v {(z.actual_max > z.fl_q).mean():.1%}")


# ------------------------------------------------------------------ main
def main():
    p = argparse.ArgumentParser(description="Gas-day temperatures and pool use from KREPS v4.0")
    sp = p.add_subparsers(dest="cmd", required=True)
    f = sp.add_parser("forecast", help="weekend forecast from one KREPS file")
    f.add_argument("--kreps", required=True, help="KREPS file, e.g. kreps_v4_2026121800.nc")
    f.add_argument("--snow", help="snow_board_log.csv, updated to the evening before the run date")
    f.add_argument("--boards", help="six snow depths in inches, WX01 to WX06, instead of the log: 6,5,0,7,5,0")
    f.add_argument("--run", help="YYYY-MM-DD, only for archive files holding many runs")
    f.add_argument("--days", help="gas days, YYYY-MM-DD,... (default: next Saturday, Sunday, Monday)")
    f.add_argument("--out", help="name of the workbook to write")
    t = sp.add_parser("fit", help="refit on the history")
    b = sp.add_parser("backtest", help="score on past winters, each left out in turn, against the 30-day rule")
    for x in (t, b):
        x.add_argument("--data", required=True, help="folder with the history files")
    b.add_argument("--out", default="backtest.xlsx")
    for x in (f, t, b):
        x.add_argument("--model", default=str(HERE / "model_fit.json"))
    a = p.parse_args()
    try:
        {"forecast": cmd_forecast, "fit": cmd_fit, "backtest": cmd_backtest}[a.cmd](a)
    except Stop as e:
        sys.exit(f"\nSTOPPED: {e}\n")


if __name__ == "__main__":
    main()
