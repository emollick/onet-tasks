# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## model/gasday\_model.py

[Open the file](output/model/gasday_model.py) · Python code, 33 KB

```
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
```

## model/HOW\_TO\_RUN.txt

[Open the file](output/model/HOW_TO_RUN.txt) · text, 3 KB

```
HOW TO RUN THE WEEKEND FORECAST
For Kimberly. Takes a few seconds once the files are in place.


BEFORE YOU START
Put these four files in one folder:
  gasday_model.py               the model
  model_fit.json                its fitted numbers (do not edit)
  kreps_v4_2026121800.nc        Friday's KREPS file, out by 3:30 am Central
  snow_board_log.csv            Tyrone's log, WITH the 6:00 pm readings of Thursday 17 December

The computer needs Python 3.9 or later. Once only, type:
  pip install numpy pandas scipy openpyxl


RUN IT
Open a command window in that folder and type, on one line:

  python gasday_model.py forecast --kreps kreps_v4_2026121800.nc --snow snow_board_log.csv

It picks the coming Saturday, Sunday and Monday by itself. It prints the answer
and saves the same numbers in weekend_forecast_2026121800.xlsx.

If the log is not up to date, type the six Thursday evening snow depths in inches
instead, in the order Marlow Ferry, Saint Odile, Corbin Hill, Trenholm, Vandry,
Dutch Prairie. For example:

  python gasday_model.py forecast --kreps kreps_v4_2026121800.nc --boards 5,4,0,6,4,0


TRY IT FIRST (Wednesday or Thursday)
Run Wednesday's file with the log as it is now:

  python gasday_model.py forecast --kreps kreps_v4_2026121600.nc --snow snow_board_log.csv

You should see PACKAGE QUANTITY 69,800, give or take 100, and a 15% chance above 68,000.

Then run Thursday's file (kreps_v4_2026121700.nc, with Wednesday evening's snow
readings) before 9:00 pm Thursday. That is the last call for the propane-air plant
for Saturday.


READ THE ANSWER
  PACKAGE QUANTITY      What to do
  68,000 or less        Buy that much firm pipeline gas. Nothing else.
  68,100 to 71,000      Buy 68,000. Interruptible customers for the rest.
  71,100 to 76,000      Buy 68,000. All 3,000 interruptible. Propane-air for the rest.
  Above 76,000          Buy 68,000, order everything, and tell Kathleen at once: still short.

The printout gives the order deadlines. On Friday it is already too late to start the
propane-air plant for Saturday. Sunday's last call is Friday 9:00 pm, Monday's is
Saturday 9:00 pm.

Use Friday's number even if it is well away from Wednesday's. That is normal.


IF IT STOPS
It never guesses. It prints STOPPED and says what to fix.
  "no 6:00 pm readings for ..."    The snow log is not up to date. Get the new log or use --boards.
  "Cannot find ..."                A file is missing or the name is mistyped.
  "not a readable KREPS file"      Download the file again.
A line that starts with CHECK means it ran, but look at that item (for example, one
town's snow reading was missed and the day before was used).

If KREPS does not arrive or the script cannot be run by 11:00 am Friday, use the
newest run you have. Do not go back to Wednesday's if you have Thursday's.


LATER
The same command works for any weekend this winter: use the newest KREPS file and the
snow reading from the evening before. Two cautions:
  - It is fitted to KREPS version 4.0 only. Refit it if KREPS changes version.
  - If a station moves, or Nadia issues new use equations, the settings at the top of
    gasday_model.py need changing, and then a refit:
      python gasday_model.py fit --data <shared folder>
To repeat the test on past winters (about half a minute):
      python gasday_model.py backtest --data <shared folder> --out backtest.xlsx
```

## model/model\_fit.json

[Open the file](output/model/model_fit.json) · JSON data, 205 KB

```
{"m_bar": [32.72726263458954, 32.71804897936299, 32.82689773491819, 33.07021734133218, 33.338400291545234, 33.53139102377219, 33.71603337631761], "m_var": [154.86809860408627, 150.26659530863418, 145.06918427174605, 137.0728224531601, 127.13054585378872, 118.06835243494548, 109.67892736693021], "s2_bar": [1.2534672696879214, 2.5806463336247707, 4.653744683511581, 7.649154187364393, 11.47316739355973, 16.07486062772063, 21.425902782214177], "coef": [-0.15529246581156184, -0.42570012435249227, -0.5089954924527658, -0.632342765403077, -1.2589765887808009, -2.128999247830797, -2.185362266008167, 0.2368299897680736, 0.2188644082004376, 0.22961931000075886, 0.2555867556990435, 0.2357918425748219, 0.15999006295239507, 0.15430538802624194, 0.06870213356156482, 0.08397005010634837, 0.0765973499891041, 0.07836690239848619, 0.12867497342969592, 0.19874171106448807, 0.17608903128359427, 1.6268169512163475, 0.14380929725334848, 1.0562094616847213, -0.3723567590609608, 1.212805826256883, -0.7514765664231278, 0.7094105369320665, -3.407204614363098], "err_var": [6.655879380166342, 11.36820717814207, 19.477625439504184, 30.119882020468992, 43.33725766234374, 61.388168667334895, 80.92814158384178], "trust5": 0.26309933453438705, "trust30": 0.7213323282480476, "spread_gain": 0.3323275847480478, "airfield_shift": -2.8075862226233683, "missing_se": 0.7068744089551298, "errors": [[-2.413, -2.816, -3.222, -2.552, -2.279, -3.174, -1.615, -1.864, -2.276, -2.138, -2.097, -2.217, -1.51, -1.767, -1.16, -1.424, -1.363, -1.196, -2.129, -1.339, -1.055, -1.491, -1.921, -0.446, -1.227, -0.904, -0.087, -1.603, -1.88, 0.329, -1.391, -1.273, -1.17, -1.932, -2.113, -0.516, -1.99, -1.18, -2.051, -2.006, -2.042, -1.031], [-1.016, -1.126, -1.988, -1.762, -1.649, -1.873, -1.339, -1.55, -1.276, -1.306, -1.139, -1.485, -0.662, -1.786, -0.576, -0.601, -0.425, -0.421, -0.445, -0.965, 0.214, -0.198, -0.174, 0.371, -0.475, -0.892, -0.376, -0.445, -0.501, -0.228, -0.387, -0.622, -0.776, -0.383, -0.371, -0.508, -1.369, -1.465, -1.671, -1.311, -1.109, -1.566], [-1.09, -1.457, -0.817, -0.957, -0.862, -1.162, -0.242, -0.099, -0.872, -0.64, 0.117, -0.211, -0.29, 0.092, -0.017, -0.059, 0.016, 0.223, -0.548, -0.497, -0.617, -0.548, -0.633, -0.329, -0.03, 0.13, -0.25, -0.045, -0.044, 0.245, -0.581, -0.427, -0.691, -0.557, -0.382, -0.39, -0.351, -0.211, -0.827, -0.368, -0.201, -0.6], [-0.115, -0.695, 0.492, 0.152, 0.305, 0.17, -0.002, 0.62, 1.256, 0.462, 0.499, 1.066, -0.357, -0.248, 0.111, -0.353, -0.401, 0.086, -0.164, 0.056, 0.06, -0.171, -0.054, 0.258, -0.488, -0.251, -0.324, -0.408, -0.094, -0.156, -0.268, -0.191, -0.478, -0.214, 0.016, -0.287, 0.447, 0.696, 0.354, 0.739, 0.788, 0.554], [1.295, 1.995, 1.979, 1.633, 1.894, 0.775, 0.841, 0.906, 0.829, 0.704, 0.793, 0.194, 0.899, 1.093, 0.611, 0.708, 0.955, 0.441, 0.568, 0.816, 0.481, 0.56, 0.955, 0.115, 1.083, 1.163, 0.928, 1.143, 1.367, 0.564, 1.264, 1.507, 1.415, 1.602, 1.605, 1.304, 0.513, 0.494, 0.244, 0.584, 0.734, 0.316], [-1.301, -1.211, -1.773, -1.421, -1.348, -1.437, -0.88, -0.624, -1.571, -1.087, -0.845, -1.023, -1.42, -1.174, -1.752, -1.445, -1.016, -1.514, -0.255, -0.235, -0.59, -0.202, 0.032, -0.447, -0.234, 0.05, -0.331, 0.142, 0.237, -0.123, -1.858, -1.66, -2.299, -1.62, -1.464, -1.549, 0.004, -0.143, -0.698, -0.639, -0.081, -0.823], [-0.742, -0.548, -0.848, -0.877, -0.922, -0.68, -1.555, -1.346, -1.167, -1.451, -1.252, -1.185, -0.685, -0.632, -0.536, -0.566, -0.488, -0.751, -0.937, -0.656, -0.615, -0.579, -0.556, -0.698, -2.226, -2.227, -2.32, -1.972, -1.821, -1.433, 0.09, -0.19, -0.086, -0.578, -0.221, -0.138, 0.988, 0.94, 0.397, 0.836, 1.121, 0.259], [-0.784, -0.468, -0.082, -0.501, -0.249, -0.03, -0.421, -0.28, 0.01, -0.129, 0.027, -0.24, -1.26, -0.874, -0.376, -0.68, -0.679, -0.607, -2.799, -2.681, -2.505, -2.508, -2.314, -1.638, -0.653, -1.099, -0.68, -1.312, -0.917, -0.786, 0.064, -0.039, -0.549, 0.019, 0.302, -0.77, 0.526, 0.744, -0.07, 0.482, 0.76, -0.322], [-1.018, -0.628, -0.754, -0.776, -0.526, -0.954, -1.893, -1.184, -1.296, -1.275, -1.19, -1.294, -3.993, -3.358, -3.771, -3.626, -3.216, -2.279, -2.01, -2.202, -1.911, -2.673, -2.176, -1.781, -0.952, -1.055, -1.479, -1.121, -0.856, -1.407, -0.629, -0.478, -0.959, -0.819, -0.637, -0.884, -0.146, -0.167, -0.283, -0.213, -0.067, -0.225], [-1.679, -0.73, -0.713, -0.879, -0.845, -0.635, -3.163, -2.46, -3.069, -2.502, -2.251, -1.529, -1.584, -1.868, -1.407, -2.487, -1.774, -1.123, -0.678, -0.716, -1.11, -0.89, -0.439, -0.985, -0.722, -0.425, -0.982, -0.903, -0.566, -0.892, -0.303, -0.215, -0.388, -0.381, -0.16, -0.283, 0.202, 0.267, 0.089, 0.258, 0.357, 0.105], [-3.164, -2.712, -4.153, -3.371, -2.065, -2.438, -1.639, -2.268, -1.324, -3.191, -2.025, -1.475, -0.215, -0.686, -0.701, -0.834, -0.242, -0.822, -0.351, -0.486, -0.567, -0.851, -0.497, -0.562, 0.245, -0.025, -0.02, -0.09, 0.165, 0.03, 1.077, 0.953, 0.644, 1.0, 1.162, 0.558, 0.555, 0.704, 0.027, 0.528, 0.781, -0.033], [-1.538, -1.539, -1.394, -2.825, -1.421, -1.512, -0.637, -1.125, -0.888, -1.102, -0.724, -0.96, -1.104, -1.173, -1.165, -1.48, -1.353, -1.149, -1.534, -1.683, -1.853, -1.798, -1.588, -1.739, -1.108, -1.106, -1.805, -1.159, -0.922, -1.812, -1.324, -1.024, -2.161, -1.394, -0.947, -2.092, -1.097, -0.847, -1.737, -1.072, -0.896, -1.815], [-1.007, -1.74, -1.63, -1.014, -0.713, -1.247, -1.008, -1.218, -1.498, -1.166, -1.095, -1.079, -0.821, -1.115, -1.577, -0.944, -0.701, -1.187, -0.187, -0.293, -1.054, -0.059, 0.117, -0.907, -0.545, -0.282, -1.354, -0.41, -0.161, -1.134, -0.637, -0.406, -1.24, -0.443, -0.432, -1.134, -0.622, -0.344, -1.104, -0.53, -0.463, -1.077], [-0.786, -1.041, -0.73, -1.534, -1.374, -0.513, -1.276, -1.734, -1.436, -1.884, -1.648, -1.038, -0.985, -1.262, -1.255, -1.14, -1.059, -1.166, -0.923, -0.874, -1.406, -1.07, -0.853, -1.261, -1.036, -1.036, -1.723, -1.174, -1.096, -1.668, -1.005, -0.923, -1.744, -1.295, -1.04, -1.761, -0.743, -0.698, -1.061, -0.832, -0.698, -1.103], [-0.657, -0.963, -0.991, -1.059, -0.851, -0.604, 0.136, 0.001, -0.473, 0.099, 0.193, -0.558, -0.068, 0.061, -0.642, -0.123, -0.005, -0.59, -0.507, -0.562, -1.06, -0.589, -0.68, -1.108, -0.113, -0.031, -0.712, -0.345, -0.225, -0.825, 0.139, 0.191, -0.159, 0.037, 0.111, -0.3, -0.851, -0.792, -0.994, -0.904, -0.852, -1.059], [0.683, 0.481, 0.046, 0.661, 0.628, 0.053, 0.815, 0.938, 0.285, 0.829, 0.795, 0.564, -0.268, -0.401, -0.739, -0.229, -0.488, -0.606, -0.667, -0.632, -1.129, -0.783, -0.824, -1.115, -0.256, -0.235, -0.347, -0.237, -0.349, -0.39, -0.773, -0.711, -0.886, -0.741, -0.792, -0.856, -1.128, -1.119, -1.616, -1.118, -1.086, -1.407], [1.416, 1.53, 0.967, 1.59, 1.392, 1.385, 0.31, 0.052, -0.013, 0.436, 0.039, 0.184, -0.153, -0.152, -0.4, -0.199, -0.204, -0.349, 0.308, 0.273, 0.444, 0.424, 0.281, 0.572, -0.547, -0.496, -0.269, -0.369, -0.562, 0.009, -1.645, -1.666, -1.933, -1.531, -1.616, -1.481, -1.68, -1.836, -2.078, -1.704, -1.707, -1.692], [-0.04, -0.197, -0.166, 0.197, -0.045, -0.089, -0.576, -0.377, -0.852, -0.617, -0.45, -0.851, -0.689, -0.592, -0.692, -0.677, -0.633, -0.616, -0.967, -0.929, -0.863, -0.967, -0.935, -0.708, -1.842, -1.942, -2.019, -1.888, -1.809, -1.777, -1.3, -1.318, -1.566, -1.372, -1.175, -1.486, -1.619, -1.5, -1.51, -1.489, -1.276, -1.582], [-0.872, -0.912, -0.769, -0.921, -0.829, -0.873, -0.87, -0.855, -0.894, -0.973, -0.82, -0.963, -1.305, -1.273, -1.458, -1.435, -1.225, -1.47, -2.06, -2.131, -2.432, -2.198, -1.982, -2.337, -1.122, -1.202, -1.354, -1.24, -1.043, -1.361, -1.15, -1.154, -0.951, -1.081, -0.91, -1.009, -0.922, -0.904, -0.99, -0.865, -0.615, -0.852], [-0.731, -0.754, -0.811, -0.895, -0.766, -0.973, -1.03, -1.089, -1.1, -1.14, -1.031, -1.062, -1.449, -1.622, -1.759, -1.656, -1.537, -1.596, -0.648, -0.747, -0.937, -0.788, -0.616, -0.834, -1.3, -1.301, -1.136, -1.177, -1.029, -1.065, -0.935, -0.981, -1.0, -0.824, -0.693, -0.757, -0.419, -0.502, -0.52, -0.39, -0.366, -0.347], [-0.677, -0.749, -0.602, -0.781, -0.635, -0.663, -1.383, -1.591, -1.66, -1.656, -1.498, -1.45, -0.907, -1.033, -1.1, -1.09, -0.908, -0.9, -1.254, -1.17, -0.909, -1.11, -0.915, -0.839, -0.597, -0.611, -0.446, -0.411, -0.303, -0.211, -0.266, -0.422, -0.171, -0.14, -0.231, -0.034, -0.176, -0.633, -0.55, -0.113, -0.591, -0.164], [-1.47, -1.781, -1.664, -1.688, -1.731, -1.468, -0.522, -0.731, -0.554, -0.647, -0.657, -0.371, -1.139, -0.943, -0.682, -0.869, -0.748, -0.624, -1.128, -1.054, -1.075, -0.856, -0.827, -0.772, -0.999, -1.082, -1.123, -0.81, -1.002, -0.851, -0.978, -1.03, -0.862, -0.454, -1.006, -0.597, -1.585, -1.587, -1.511, -0.964, -1.497, -0.922], [0.265, -0.024, -0.061, -0.125, 0.088, -0.053, -0.653, -0.4, -0.142, -0.549, -0.183, -0.38, -0.269, -0.223, -0.046, -0.076, 0.134, 0.114, -0.062, -0.163, 0.067, 0.019, -0.023, 0.127, -0.18, 0.325, 0.369, -0.155, -0.07, 0.271, -0.377, 0.21, 0.517, 0.049, 0.111, 0.454, -0.677, -0.13, 0.342, -0.076, -0.087, 0.379], [-1.122, -0.876, -0.345, -0.871, -0.601, -0.552, -1.215, -1.186, -0.965, -0.88, -0.719, -0.587, -1.284, -1.366, -1.214, -1.138, -1.181, -0.984, -1.097, -0.996, -1.569, -0.545, -1.145, -1.598, -0.855, -0.628, -0.903, -0.118, -0.656, -0.767, -0.639, -0.4, -0.56, 0.195, -0.611, -0.47, -0.178, 0.243, -0.324, 0.29, -0.413, 0.001], [-0.556, -0.685, -0.206, -0.217, -0.166, 0.098, -0.252, -0.526, -0.201, -0.125, -0.291, -0.07, 0.043, -0.661, -0.697, -0.08, -0.075, -0.103, 0.316, -0.172, 0.302, 0.474, 0.501, 0.561, 0.266, -0.237, 0.482, 0.769, 0.433, 0.641, 0.758, 0.618, 0.661, 1.386, 0.64, 1.335, 0.598, 0.471, 0.461, 1.037, 0.226, 1.139], [0.539, 0.325, 0.201, 0.808, 0.708, 0.174, 1.108, 1.063, 0.826, 1.196, 1.165, -0.198, 1.155, 1.544, 1.049, 1.32, 1.451, 0.546, 1.403, 1.8, 1.116, 1.54, 1.05, 0.985, 1.437, 2.051, 1.157, 1.776, 0.827, 1.474, 0.239, 0.581, 0.023, 0.407, -0.528, 0.298, -0.894, -0.583, -1.015, -0.747, -1.446, -1.139], [0.664, 0.593, 0.506, -0.894, -0.404, -0.07, 0.051, 0.019, 0.025, -0.647, -0.362, -0.446, 0.177, 0.071, 0.101, 0.252, -0.072, -0.064, 0.785, 1.028, 0.831, 1.017, 0.251, 0.733, 0.392, 0.443, 0.189, 0.351, -0.405, -0.064, -0.465, -0.412, -0.667, -0.516, -0.911, -1.2, 0.072, 0.092, -0.124, -0.069, -0.179, -0.894], [-0.116, 0.573, -0.642, -0.169, 0.583, -1.859, -0.252, 0.649, -0.72, 0.005, 0.316, -1.579, -0.598, 0.163, -0.857, -0.176, -0.879, -0.374, -0.314, 0.011, -0.813, -0.175, -1.269, -0.335, -0.879, -0.718, -1.251, -0.786, -1.51, -0.805, -0.589, -0.535, -0.944, -0.581, -1.02, -0.72, -0.405, -0.507, -0.825, -0.548, -0.895, -0.65], [0.474, 0.209, 0.347, 0.28, -0.079, -0.032, 0.763, 0.328, -0.061, -0.187, -0.083, -0.261, 1.073, 0.024, 0.146, -0.312, -0.223, -0.231, -0.172, -1.106, -0.742, -1.279, -1.099, -0.999, -0.684, -1.708, -1.543, -1.615, -1.555, -1.367, -0.977, -1.514, -1.392, -1.4, -2.013, -1.221, -0.742, -0.92, -0.638, -0.855, -1.217, -0.903], [-0.785, -0.217, 0.293, -0.407, -0.725, 0.785, -0.087, -0.044, 0.793, 0.142, -0.588, 0.537, -0.99, -0.998, -0.175, -0.854, -1.258, -0.35, -0.681, -0.847, -0.209, -0.688, -0.786, -0.51, -0.91, -1.222, -1.015, -1.038, -1.426, -0.987, -1.075, -1.179, -1.062, -1.124, -1.506, -1.268, -0.362, -0.461, -0.126, -0.263, -0.875, -0.207], [2.649, 2.275, 2.017, 2.402, 0.161, 3.085, 0.917, 0.65, 0.545, 0.697, -0.817, 1.498, 0.787, 0.341, 0.452, 0.483, -0.406, 1.156, 0.296, -0.255, 0.019, -0.016, -0.891, 0.537, 0.018, -0.22, -0.011, -0.168, -0.697, 0.088, 0.25, 0.116, -0.39, 0.209, -0.366, 0.174, 0.086, 0.265, -0.451, 0.141, -0.28, -0.303], [-1.664, -2.666, -1.871, -2.379, -2.263, -2.119, -1.272, -2.318, -1.987, -1.933, -1.584, -1.659, -1.411, -2.022, -2.034, -1.653, -1.76, -1.68, -1.51, -1.483, -1.284, -1.276, -1.817, -1.544, -0.74, -0.658, -0.462, -0.389, -1.087, -0.557, -0.102, 0.034, 0.009, 0.045, -0.696, 0.032, -0.812, -0.59, -0.807, -0.913, -1.306, -0.696], [-1.757, -2.347, -2.651, -1.913, -1.362, -1.626, -1.412, -1.927, -1.991, -1.476, -1.375, -1.503, -1.066, -1.262, -1.049, -0.996, -0.811, -1.337, -0.895, -0.898, -0.891, -0.65, -0.664, -0.915, -1.281, -1.211, -1.507, -1.252, -1.901, -1.364, -1.831, -1.704, -2.097, -2.067, -

… (the rest is in the original file)
```

## weekend\_package\_forecast\_2026-12-19.xlsx

[Open the file](output/weekend_package_forecast_2026-12-19.xlsx) · Excel workbook, 38 KB

**Sheet: Summary**

| Weekend package, Saturday 19 to Monday 21 December 2026 |   |   |   |   |   |
|---|---|---|---|---|---|
| From the KREPS run of 00 UTC Wednesday 16 December 2026. Friday morning's run replaces these numbers before the 11:30 am purchase. |   |   |   |   |   |
| Quantity to cover each gas day (Policy 12.2) | Dth per day |   |   |   |   |
| Package quantity | 69800 |   |   |   |   |
| 1  Pipeline gas on firm transport | 68000 |   |   |   |   |
| 2  Interruptible customers switched off | 1800 |   |   |   |   |
| 3  Propane-air plant at Marlow Ferry | 0 |   |   |   |   |
| Pool use by gas day, Dth | Low (1 in 10 below) | Middle | High (1 in 10 above) | Chance above 68,000 | Pool temperature, middle, deg F |
| 2026-12-19 | 50870 | 57670 | 64770 | 0.037 | 14.6 |
| 2026-12-20 | 51210 | 59360 | 67850 | 0.097 | 13 |
| 2026-12-21 | 47960 | 58700 | 67980 | 0.1 | 13.6 |
| Chance that pool use goes above ... | Sat 19 Dec | Sun 20 Dec | Mon 21 Dec | Any of the three |   |
| 68,000 Dth: firm transport | 0.037 | 0.097 | 0.1 | 0.149 |   |
| 71,000 Dth: firm plus interruptible | 0.013 | 0.04 | 0.046 | 0.075 |   |
| 76,000 Dth: firm, interruptible and propane-air | 0.001 | 0.003 | 0.011 | 0.013 |   |
| Last moment to order (Central time) | Sat 19 Dec | Sun 20 Dec | Mon 21 Dec |   |   |
| Propane-air plant (36 hours before 9:00 am) | Thu 17, 9:00 pm | Fri 18, 9:00 pm | Sat 19, 9:00 pm |   |   |
| Firm pipeline purchase | Fri 18, 11:30 am | Fri 18, 11:30 am | Fri 18, 11:30 am |   |   |
| Interruptible customers (3:00 pm the day before) | Fri 18, 3:00 pm | Sat 19, 3:00 pm | Sun 20, 3:00 pm |   |   |
| Reading of Policy 12.2 used here: the chance that pool use tops the quantity on at least one of the three gas days is no more than 1 in 10. If each day were tested alone, the quantity would be 68,000 Dth. |   |   |   |   |   |
| Low, middle and high come from 200,000 simulated weekends. One weekend in five falls outside low to high on a given day: one in ten on each side. |   |   |   |   |   |
| Limits used (Policy 12.3) | Dth per gas day |   |   |   |   |
| Firm transport | 68000 |   |   |   |   |
| Interruptible customers | 3000 |   |   |   |   |
| Propane-air plant | 5000 |   |   |   |   |

**Sheet: Town forecast**

| Gas-day average temperature by town and day, deg F |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Average of the 24 hourly station readings from 9:00 am Central. Low: 1 chance in 10 of colder. High: 1 in 10 of warmer. |   |   |   |   |   |   |   |   |   |
| Town | Gas day | Low | Middle | High | KREPS before correction | 30-day rule (Floyd) | Model minus rule | Snow on board Tue 6 pm, in | Snow KREPS started with, in |
| Marlow Ferry | 2026-12-19 | 7.2 | 13.8 | 20.3 | 20.3 | 21.7 | -7.9 | 6 | 0 |
| Marlow Ferry | 2026-12-20 | 4.6 | 12.3 | 20.1 | 19.4 | 21.6 | -9.3 | 6 | 0 |
| Marlow Ferry | 2026-12-21 | 4.7 | 13.5 | 23.3 | 20.1 | 23.6 | -10.1 | 6 | 0 |
| Saint Odile | 2026-12-19 | 5.9 | 12.7 | 19.2 | 18.1 | 20.7 | -8 | 5 | 0 |
| Saint Odile | 2026-12-20 | 5.8 | 13.6 | 21.2 | 19 | 22.4 | -8.8 | 5 | 0 |
| Saint Odile | 2026-12-21 | 5.5 | 14.2 | 24.5 | 19.5 | 24 | -9.8 | 5 | 0 |
| Corbin Hill | 2026-12-19 | 13.5 | 20.2 | 26.6 | 23.4 | 25.8 | -5.6 | 0 | 0 |
| Corbin Hill | 2026-12-20 | 6.5 | 14.8 | 23.2 | 19.8 | 23.1 | -8.3 | 0 | 0 |
| Corbin Hill | 2026-12-21 | 4.6 | 14.6 | 25 | 19.2 | 24 | -9.4 | 0 | 0 |
| Trenholm | 2026-12-19 | 6.3 | 13.3 | 19.8 | 19.1 | 21.7 | -8.4 | 7 | 0 |
| Trenholm | 2026-12-20 | 4 | 12.4 | 20.1 | 18.5 | 22.1 | -9.7 | 7 | 0 |
| Trenholm | 2026-12-21 | 3.8 | 12.8 | 23 | 18.6 | 23.6 | -10.8 | 7 | 0 |
| Vandry | 2026-12-19 | 6.9 | 13.7 | 20.4 | 20.7 | 21.4 | -7.7 | 5 | 0 |
| Vandry | 2026-12-20 | 5.8 | 13.6 | 21.5 | 20.6 | 22.3 | -8.7 | 5 | 0 |
| Vandry | 2026-12-21 | 6 | 14.4 | 24.4 | 21.4 | 24.2 | -9.8 | 5 | 0 |
| Dutch Prairie | 2026-12-19 | 12.4 | 18.6 | 25.8 | 21.7 | 24.9 | -6.3 | 0 | 0 |
| Dutch Prairie | 2026-12-20 | 4.5 | 12.6 | 21.1 | 17 | 21.3 | -8.7 | 0 | 0 |
| Dutch Prairie | 2026-12-21 | 3.7 | 13.6 | 24.1 | 17.5 | 23.3 | -9.7 | 0 | 0 |
| Temperatures are what each station will read as it stands today. Marlow Ferry is the airfield thermometer. |   |   |   |   |   |   |   |   |   |
| Four towns had 5 to 7 inches of new snow by Tuesday evening. The KREPS run started from a snow analysis made before it fell, so the model ran those towns over bare ground. That makes it too warm, mostly at night. |   |   |   |   |   |   |   |   |   |

**Sheet: Pool use**

| Pool use at the middle temperatures, and the chance of any level of use |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Rev 7 equations: use = base + slope x (65 - temperature). Blue cells feed the formulas. |   |   |   |   |   |   |   |   |   |
| Town | Base, Dth | Slope, Dth per deg day | Added to station reading, deg F | Middle temp Sat 19 | Middle temp Sun 20 | Middle temp Mon 21 | Use Sat 19, Dth | Use Sun 20, Dth | Use Mon 21, Dth |
| Marlow Ferry | 1940 | 412 | 2.8 | 13.8 | 12.3 | 13.5 | 21880.8 | 22498.8 | 22004.4 |
| Saint Odile | 870 | 187 | 0 | 12.7 | 13.6 | 14.2 | 10650.1 | 10481.8 | 10369.6 |
| Corbin Hill | 655 | 138 | 0 | 20.2 | 14.8 | 14.6 | 6837.4 | 7582.6 | 7610.2 |
| Trenholm | 790 | 166 | 0 | 13.3 | 12.4 | 12.8 | 9372.2 | 9521.6 | 9455.2 |
| Vandry | 430 | 94 | 0 | 13.7 | 13.6 | 14.4 | 5252.2 | 5261.6 | 5186.4 |
| Dutch Prairie | 345 | 71 | 0 | 18.6 | 12.6 | 13.6 | 3639.4 | 4065.4 | 3994.4 |
| Pool | 5030 | 1068 |   |   |   |   | 57632.1 | 59411.8 | 58620.2 |
| Simulated middle |   |   |   |   |   |   | 57670 | 59360 | 58700 |
| Low |   |   |   |   |   |   | 50870 | 51210 | 47960 |
| High |   |   |   |   |   |   | 64770 | 67850 | 67980 |
| The two middles differ a little because the spread of past misses is not quite even on the two sides. |   |   |   |   |   |   |   |   |   |
| Marlow Ferry: its equation was fitted on readings from the water plant roof. Since the move of 16 September 2025 the airfield thermometer has read 2.8 F colder than the roof would have, judged against the other five towns. The forecast is put back on the roof footing before the equation is used. … |   |   |   |   |   |   |   |   |   |
| Level, Dth | Sat 19 Dec | Sun 20 Dec | Mon 21 Dec | Any of the three | 1 in 10 line |   |   |   |   |
| 60000 | 0.339 | 0.458 | 0.43 | 0.576 | 0.1 |   |   |   |   |
| 61000 | 0.277 | 0.393 | 0.376 | 0.513 | 0.1 |   |   |   |   |
| 62000 | 0.218 | 0.331 | 0.325 | 0.449 | 0.1 |   |   |   |   |
| 63000 | 0.166 | 0.277 | 0.279 | 0.388 | 0.1 |   |   |   |   |
| 64000 | 0.126 | 0.23 | 0.235 | 0.329 | 0.1 |   |   |   |   |
| 65000 | 0.093 | 0.187 | 0.196 | 0.275 | 0.1 |   |   |   |   |
| 66000 | 0.067 | 0.15 | 0.16 | 0.228 | 0.1 |   |   |   |   |
| 67000 | 0.049 | 0.121 | 0.128 | 0.186 | 0.1 |   |   |   |   |
| 68000 | 0.037 | 0.097 | 0.1 | 0.149 | 0.1 |   |   |   |   |
| 69000 | 0.027 | 0.074 | 0.076 | 0.12 | 0.1 |   |   |   |   |
| 70000 | 0.019 | 0.055 | 0.059 | 0.095 | 0.1 |   |   |   |   |
| 71000 | 0.013 | 0.04 | 0.046 | 0.075 | 0.1 |   |   |   |   |
| 72000 | 0.009 | 0.027 | 0.038 | 0.058 | 0.1 |   |   |   |   |
| 73000 | 0.006 | 0.017 | 0.031 | 0.044 | 0.1 |   |   |   |   |
| 74000 | 0.004 | 0.01 | 0.023 | 0.031 | 0.1 |   |   |   |   |
| 75000 | 0.002 | 0.006 | 0.015 | 0.02 | 0.1 |   |   |   |   |
| 76000 | 0.001 | 0.003 | 0.011 | 0.013 | 0.1 |   |   |   |   |
| 77000 | 0 | 0.002 | 0.008 | 0.01 | 0.1 |   |   |   |   |
| 78000 | 0 | 0.001 | 0.006 | 0.007 | 0.1 |   |   |   |   |

(1 chart on this sheet)

**Sheet: What could move it**

| How the package quantity moves if a piece of the model is wrong |   |   |   |   |
|---|---|---|---|---|
| Same KREPS run each time; one thing changed. |   |   |   |   |
| Case | Quantity, Dth per day | Change from forecast | Chance above 68,000 on any day | What it means |
| Forecast as delivered | 69800 | 0 | 0.149 | See Summary |
| No correction for the snow KREPS missed | 68100 | -1700 | 0.101 | New snow melts early or chills the towns less than in past cases |
| Missed-snow correction one standard error stronger | 70200 | 400 | 0.162 | Snow chills the towns more than the average past case |
| Missed-snow correction does not fade with lead time | 71100 | 1300 | 0.196 | Snow stays on the ground and KREPS never catches up |
| Every town 3 F colder than forecast | 73100 | 3300 | 0.285 | Cold air arrives stronger |
| Every town 3 F warmer than forecast | 66700 | -3100 | 0.072 | Cold air arrives weaker, or more cloud and wind at night |
| Airfield thermometer fed straight into the Marlow Ferry equation | 71000 | 1200 | 0.193 | What we would get by overlooking the September 2025 move |
| Floyd's rule on the same run: middle pool use 50,697, 50,888 and 49,105 Dth; its members put the 1-in-10 quantity at about 54,100 Dth. His rule now adds 0.8 to 5.8 F, learned from a mild, snow-free month. |   |   |   |   |
| How far the quantity has moved from a Wednesday-type run to the Friday-type run two days later |   |   |   |   |
| Past cases with a first quantity of 67,100 to 72,500 Dth (75 runs, five winters) | Share |   |   |   |
| Later quantity 68,000 or less: firm transport is enough | 0.587 |   |   |   |
| Later quantity 68,100 to 71,000: interruptible needed | 0.213 |   |   |   |
| Later quantity above 71,000: propane-air needed too | 0.2 |   |   |   |

**Sheet: Past winters**

| How the model did on past winters, beside Floyd's 30-day rule |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Each winter was forecast by a model fitted only on the other four. Both methods are scored on the same KREPS v4.0 reforecasts, from early December once the rule has 10 verified runs. |   |   |   |   |   |   |   |   |   |   |   |
| Town gas days | Town-days | Runs | Average size of miss, model, F | Average size of miss, rule, F | Root mean square miss, model, F | Root mean square miss, rule, F | Average miss, model, F | Average miss, rule, F | Inside 80% range, model | Inside 80% range, rule | Winters model better, of 5 |
| Wednesday run: 3 to 5 days out |   |   |   |   |   |   |   |   |   |   |   |
| All | 12030 | 676 | 5.2281 | 5.4669 | 6.6789 | 6.9558 | 0.2 | 0.4 | 0.8017 | 0.4427 | 3 |
| Mild: KREPS above 40 F | 3042 | 311 | 5.1242 | 5.2232 | 6.4855 | 6.5095 | 0.4 | 2.2 | 0.8057 | 0.4875 | 3 |
| Cold: KREPS 25 F or below | 3168 | 337 | 4.9651 | 5.607 | 6.3453 | 7.066 | 0.1 | -1.8 | 0.8343 | 0.4151 | 3 |
| Coldest: KREPS 20 F or below | 1486 | 206 | 4.7483 | 5.337 | 6.1174 | 6.7206 | 0.2 | -2.3 | 0.852 | 0.4253 | 3 |
| New snow KREPS missed, KREPS 32 F or below | 135 | 15 | 4.3645 | 7.2966 | 5.459 | 8.6212 | -0.5 | -4.7 | 0.8593 | 0.3037 | 4 |
| Friday run: 1 to 3 days out |   |   |   |   |   |   |   |   |   |   |   |
| All | 12208 | 686 | 3.4667 | 3.8695 | 4.5259 | 5.0052 | 0.1 | 0.2 | 0.7977 | 0.4113 | 4 |
| Mild: KREPS above 40 F | 3179 | 322 | 3.553 | 3.954 | 4.5933 | 5.0102 | 0.4 | 2.3 | 0.782 | 0.4221 | 4 |
| Cold: KREPS 25 F or below | 3450 | 352 | 3.172 | 4.0427 | 4.0936 | 5.1377 | 0 | -2.4 | 0.8377 | 0.3794 | 4 |
| Coldest: KREPS 20 F or below | 1831 | 231 | 2.9885 | 4.1934 | 3.9358 | 5.2687 | 0 | -3.1 | 0.8618 | 0.3708 | 4 |
| New snow KREPS missed, KREPS 32 F or below | 161 | 19 | 3.0918 | 4.8771 | 3.9379 | 6.0108 | 1 | -4.3 | 0.7578 | 0.354 | 4 |
| Average miss: plus means the town came in warmer than forecast, minus means colder. A minus in cold weather is the costly side. An 80% range should catch 80 in 100; the rule uses the members as they come. |   |   |   |   |   |   |   |   |   |   |   |
| Rows are sorted by what KREPS forecast, not by what happened, because that is what we know when we buy. Days in a row share the same weather, so the real number of separate cases is far smaller than the town-days. |   |   |   |   |   |   |   |   |   |   |   |
| Cold days (KREPS 25 F or below) winter by winter: root mean square miss, F |   |   |   |   |   |   |   |   |   |   |   |
| Winter | Wed run, model | Wed run, rule | Fri run, model | Fri run, rule |   |   |   |   |   |   |   |
| 2021-22 | 5.1188 | 5.4706 | 3.3067 | 3.7714 |   |   |   |   |   |   |   |
| 2022-23 | 6.1489 | 5.8028 | 4.2931 | 4.6473 |   |   |   |   |   |   |   |
| 2023-24 | 6.6243 | 7.5406 | 4.0243 | 5.5776 |   |   |   |   |   |   |   |
| 2024-25 | 6.8055 | 6.4104 | 4.6878 | 4.4412 |   |   |   |   |   |   |   |
| 2025-26 | 6.724 | 9.1652 | 4.1259 | 6.8405 |   |   |   |   |   |   |   |
| Package quantity bought from every past run |   |   |   |   |   |   |   |   |   |   |   |
| Three-day packages | Packages |   | Quantity topped, model | Quantity topped, rule |   |   |   |   |   |   |   |
| Wednesday run, all | 633 |   | 0.0695 | 0.2986 |   |   |   |   |   |   |   |
| Wednesday run, cold (KREPS pool average 22 F or below on the coldest day) | 179 |   | 0.0391 | 0.4358 |   |   |   |   |   |   |   |
| Friday run, all | 642 |   | 0.0748 | 0.3302 |   |   |   |   |   |   |   |
| Friday run, cold (KREPS pool average 22 F or below on the coldest day) | 189 |   | 0.0582 | 0.5767 |   |   |   |   |   |   |   |
| Policy 12.2 allows no more than 10%. |   |   |   |   |   |   |   |   |   |   |   |
| Do the odds hold up? Chance given for topping 68,000 Dth on any of the three days, Wednesday run |   |   |   |   |   |   |   |   |   |   |   |
| Chance given by the model | Packages |   | Average chance given | Share that did top 68,000 |   |   |   |   |   |   |   |
| 0% to 1% | 395 |   | 0.0012 | 0 |   |   |   |   |   |   |   |
| 1% to 5% | 94 |   | 0.0251 | 0.0213 |   |   |   |   |   |   |   |
| 5% to 10% | 44 |   | 0.0727 | 0.0227 |   |   |   |   |   |   |   |
| 10% to 20% | 44 |   | 0.1393 | 0.0909 |   |   |   |   |   |   |   |
| 20% to 40% | 28 |   | 0.2795 | 0.3929 |   |   |   |   |   |   |   |
| 40% to 100% | 28 |   | 0.621 | 0.5714 |   |   |   |   |   |   |   |

**Sheet: Past weekends**

| Every real Saturday-to-Monday package of the five winters, bought by each method |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Quantities in Dth per day. Topped = pool use went above the quantity on at least one of the three days. |   |   |   |   |   |   |   |   |
| Result |   |   |   |   | Wed run, model | Wed run, rule | Fri run, model | Fri run, rule |
| Weekends topped |   |   |   |   | 9 | 24 | 8 | 38 |
| Share of weekends | 89 |   |   |   | 0.1011 | 0.2697 | 0.0899 | 0.427 |
| Cold weekends topped | 26 |   |   |   | 1 | 11 | 1 | 18 |
| Saturday | KREPS pool average, coldest day, F (Wed run) | Use taken from | Highest pool use of the three days | Chance above 68,000 (Wed run) | Wed run, model quantity | Wed run, rule quantity | Fri run, model quantity | Fri run, rule quantity |
| 2021-11-27 | 27.0282 | readings | 47020 | 0.0043 | 56700 | 51800 | 54800 | 53900 |
| 2021-12-04 | 31.2864 | readings | 47130 | 0 | 49600 | 49500 | 44900 | 44600 |
| 2021-12-11 | 30.1391 | readings | 49490 | 0.0047 | 53600 | 51300 | 55200 | 51500 |
| 2021-12-18 | 9.0098 | readings | 68460 | 0.6083 | 79600 | 76600 | 71100 | 66300 |
| 2021-12-25 | 24.6573 | readings | 49840 | 0.015 | 60600 | 58200 | 54800 | 52800 |
| 2022-01-01 | 32.5857 | readings | 38770 | 0 | 50500 | 47400 | 42200 | 41000 |
| 2022-01-08 | 11.0758 | readings | 68470 | 0.527 | 76400 | 69100 | 77400 | 70400 |
| 2022-01-15 | 20.2946 | readings | 53290 | 0.041 | 64800 | 58300 | 58300 | 55600 |
| 2022-01-22 | 27.9152 | readings | 50950 | 0.01 | 57100 | 57600 | 52100 | 49900 |
| 2022-02-05 | 26.285 | readings | 45120 | 0 | 55300 | 53900 | 52500 | 52400 |
| 2022-02-12 | 19.969 | readings | 63440 | 0.0833 | 66900 | 64600 | 66400 | 60600 |
| 2022-02-19 | 27.8396 | readings | 53280 | 0.0063 | 56400 | 53500 | 57900 | 57300 |
| 2022-02-26 | 26.5523 | readings | 55200 | 0.0083 | 58800 | 57200 | 51900 | 50300 |
| 2022-03-05 | 34.9756 | readings | 46650 | 0 | 45200 | 46200 | 35900 | 37000 |
| 2022-03-12 | 35.2638 | readings | 39370 | 0 | 44000 | 45300 | 45500 | 47500 |
| 2022-03-19 | 41.1931 | readings | 37220 | 0 | 39700 | 39800 | 46400 | 45400 |
| 2022-03-26 | 47.5759 | readings | 28320 | 0 | 31400 | 32900 | 30900 | 32200 |
| 2022-11-26 | 39.1534 | readings | 47020 | 0 | 42500 | 38800 | 51200 | 48600 |
| 2022-12-03 | 25.0004 | readings | 55320 | 0.009 | 60100 | 55400 | 57100 | 53900 |
| 2022-12-10 | 25.1745 | readings | 59100 | 0.001 | 56700 | 54300 | 57200 | 54200 |
| 2022-12-17 | 44.4585 | readings | 29600 | 0 | 35000 | 36000 | 34200 | 38100 |
| 2022-12-24 | 35.2774 | readings | 43420 | 0 | 46700 | 46700 | 40500 | 41900 |
| 2022-12-31 | 22.7148 | readings | 70500 | 0.013 | 61400 | 59800 | 71900 | 67400 |
| 2023-01-07 | 24.0852 | readings | 45790 | 0.0027 | 58300 | 57600 | 54000 | 52700 |
| 2023-01-14 | 16.9306 | readings | 58460 | 0.1133 | 68500 | 67100 | 62800 | 59500 |
| 2023-01-21 | 41.0533 | readings | 45070 | 0 | 40000 | 39800 | 39000 | 41000 |
| 2023-01-28 | 28.0453 | readings | 43410 | 0 | 53700 | 50600 | 53800 | 53000 |
| 2023-02-04 | 26.4878 | readings | 62780 | 0.0003 | 56400 | 53800 | 61200 | 55900 |
| 2023-02-18 | 30.0667 | readings | 53290 | 0 | 51500 | 52400 | 56000 | 54900 |
| 2023-02-25 | 39.7549 | readings | 23020 | 0 | 42300 | 42700 | 32200 | 33600 |
| 2023-03-04 | 29.4135 | readings | 42210 | 0 | 50700 | 48100 | 51300 | 48700 |
| 2023-03-11 | 36.1849 | readings | 36460 | 0 | 45500 | 36700 | 46500 | 39900 |
| 2023-03-18 | 43.5237 | readings | 29080 | 0 | 37400 | 29500 | 37500 | 31600 |
| 2023-03-25 | 45.7022 | readings | 21610 | 0 | 34200 | 26200 | 31100 | 24600 |
| 2023-11-25 | 21.4971 | readings | 60520 | 0.016 | 62400 | 53900 | 65300 | 57900 |
| 2023-12-02 | 19.1757 | readings | 57760 | 0.1307 | 69100 | 68400 | 64100 | 57200 |
| 2023-12-09 | 40.4179 | readings | 26670 | 0 | 43700 | 42600 | 30000 | 29600 |
| 2023-12-16 | 16.463 | readings | 65420 | 0.1913 | 72000 | 69100 | 71300 | 63600 |
| 2023-12-23 | 15.587 | readings | 69800 | 0.2933 | 73900 | 66200 | 79200 | 69700 |
| 2023-12-30 | 16.8028 | readings | 62930 | 0.1323 | 68900 | 65300 | 67600 | 62900 |
| 2024-01-06 | 38.7523 | readings | 27850 | 0 | 44100 | 40800 | 35600 | 35400 |
| 2024-01-13 | 29.5516 | readings | 32270 | 0.0017 | 54400 | 47300 | 54000 | 47800 |
| 2024-01-20 | 20.2627 | readings | 56510 | 0.0527 | 65800 | 55900 | 60600 | 50700 |
| 2024-01-27 | 24.3537 | readings | 50270 | 0.0157 | 62100 | 49300 | 62000 | 51500 |
| 2024-02-03 | 29.5383 | readings | 32520 | 0 | 55000 | 44500 | 51400 | 44600 |
| 2024-02-10 | 20.7371 | readings | 44920 | 0.0593 | 66000 | 53000 | 58700 | 48400 |
| 2024-02-17 | 27.6257 | readings | 41870 | 0.0043 | 58100 | 47300 | 52300 | 44900 |
| 2024-02-24 | 11.7776 | readings | 59460 | 0.4497 | 74700 | 61300 | 67000 | 57800 |
| 2024-03-02 | 21.2754 | readings | 63750 | 0.063 | 65900 | 53100 | 70900 | 57500 |
| 2024-03-09 | 29.7564 | readings | 44240 | 0 | 55800 | 47300 | 52600 | 47400 |
| 2024-03-16 | 16.3344 | readings | 63200 | 0.126 | 68800 | 60800 | 67200 | 62300 |
| 2024-03-23 | 39.64 | readings | 36980 | 0 | 42700 | 37600 | 39100 | 39600 |
| 2024-03-30 | 40.3707 | readings | 29820 | 0 | 38000 | 35000 | 34200 | 33900 |

… (37 more rows in the original file)

**Sheet: This autumn**

| This autumn's real-time runs: Floyd's rule against the model |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 30-member runs, from early November when the rule had 10 verified runs, to 14 December. The model was fitted without any of these runs. |   |   |   |   |   |   |   |
| Days out | Town-days | Average size of miss, model, F | Average size of miss, rule, F | Average miss, model, F | Average miss, rule, F | Inside 80% range, model | Inside 80% range, rule |
| 0 | 257 | 1.622 | 1.6593 | 0.4 | 0.1 | 0.8872 | 0.5409 |
| 1 | 245 | 2.2006 | 2.1804 | 0.8 | 0 | 0.8694 | 0.5633 |
| 2 | 233 | 2.6301 | 2.6785 | 1.1 | -0.4 | 0.9185 | 0.6223 |
| 3 | 221 | 3.9525 | 3.5956 | 1.8 | -0.3 | 0.9005 | 0.6109 |
| 4 | 209 | 4.7599 | 4.0417 | 3.2 | 0.3 | 0.8421 | 0.6459 |
| 5 | 197 | 5.8726 | 4.7394 | 5 | 1 | 0.8325 | 0.6396 |
| The rule did better this autumn at 3 to 5 days out. The season ran warmer than KREPS for weeks, and a 30-day average follows a run like that. The stretch had no snow and only one cold day. |   |   |   |   |   |   |   |
| Gas day Monday 14 December, the first cold day (forecasts from 1 to 4 days out), average of six towns, deg F |   |   |   |   |   |   |   |
| Run date | Days out | KREPS before correction | Model | 30-day rule | Station average | Model miss | Rule miss |
| 2026-12-10 | 4 | 36.1146 | 35.4971 | 40.1839 | 28.6382 | -6.8589 | -11.5457 |
| 2026-12-11 | 3 | 32.8335 | 32.0929 | 35.9764 | 28.6382 | -3.4547 | -7.3382 |
| 2026-12-12 | 2 | 29.1497 | 27.9134 | 31.865 | 28.6382 | 0.7248 | -3.2268 |
| 2026-12-13 | 1 | 29.6201 | 28.6302 | 32.032 | 28.6382 | 0.0079 | -3.3938 |

**Sheet: Method and checks**

| What the model does, what was found in the files, and what was assumed |   |
|---|---|
| HOW IT WORKS |   |
| Source of the correction | KREPS version 4.0 reforecasts only, 02 Nov 2021 to 30 Mar 2026, 746 runs, against our station readings. The version 3.2 archive was left out: it ran about 2 F too cold in cold weather, while version 4.0 runs too warm. |
| Form of the correction | A straight-line correction with a bend at 35 F for each day out, a town offset, and three snow terms. At 3 days out it takes off another 1 F for every 4 F that KREPS goes below 35 F. |
| Snow KREPS missed | When the 6:00 pm board shows 1 inch or more and the run started with none, the model takes off a further 3.4 F (standard error 0.7 F). This fades with forecast thaw and with days out: 2.3, 2.1 and 1.8 F for Saturday, Sunday and Monday. Once KREPS has the snow, as it should by Friday, the term drops … |
| Odds | Past errors from left-out winters are drawn as whole sets, six towns and all days together. A cold miss in one town nearly always comes with cold misses in the others (correlation 0.85 to 0.95), so town errors do not cancel in the pool. Equation errors are drawn town by town, as Nadia's note says … |
| 5 members and 30 members | Reforecasts have 5 members and real-time runs 30. Both the average and the spread are adjusted for the number of members. KREPS's own spread is too narrow, so the ranges rest mostly on past errors. |
| CHECKS ON THE FILES |   |
| Floyd's tracker | Recomputed from the KREPS file and the station readings: 897 of the 900 misses could be checked and agree to within 0.7 F, with an average difference under 0.1 F. His arithmetic is right. The correction he shows uses runs from 16 November on. |
| Clock times | The loggers stay on standard time. The gas day starts at 9:00 am Central clock time, so it starts an hour earlier on the logger in daylight time. KREPS times are UTC: the winter gas day runs from 15 UTC to 15 UTC. |
| Marlow Ferry thermometer | Moved from the water plant roof to the airfield on 16 September 2025. Against the other five towns it now reads 2.8 F colder (2.7 F in 2025-26, 3.0 F this autumn). Earlier winters were put on the airfield footing for the fit. The forecast is put back on the roof footing for Nadia's equation, which … |
| Use equations | Checked against metered sendout for 2024-25. Divided by 0.985, the meters match the equations to within 100 Dth a day on average for the pool, with no drift in the cold. Multiplied by 0.985 they would sit 3% low, so the factor was read as 'last winter's meters were 0.985 of today's'. Nadia to … |
| Missing station readings | -99.9 is treated as missing. Gaps of up to 3 hours are bridged; a gas day with a longer gap is left out. Four outages are longer than that, all listed in the site notes. |
| Missing snow readings | M is treated as missing and filled from the day before (up to two days). T counts as no measurable depth. |
| Missing runs | 7 and 8 November 2026 are absent, as the release notes say. |
| ASSUMPTIONS |   |
| Policy 12.2 | Read as the chance of topping the quantity on any one or more of the three days. The Summary sheet gives the number for the other reading. |
| Rounding | Rounded up to the next 100 Dth, so the chance stays at or below 1 in 10. |
| Wind, sun and holidays | The equations use temperature only. Wind, sun, weekend and holiday use are inside the equation error. |
| TRIED AND LEFT OUT |   |
| Season term | A separate winter-calendar term made left-out winters slightly worse overall. |
| Adding Floyd's idea on top | Adding a quarter or half of the last 30 days' average miss to this model cut the overall miss by about 2% but made little or no difference in cold weather. Worth another look in the spring. |

## weekend\_package\_memo\_2026-12-19.docx

[Open the file](output/weekend_package_memo_2026-12-19.docx) · Word document, 105 KB

#### Weekend gas package, Saturday 19 to Monday 21 December

**To:** Kathleen Cook **Copy:** Deepa Papadakis  
**From:** Staff meteorologist **Date:** Wednesday 16 December 2026

**Cover 69,800 Dth a day.** That is more than our 68,000 Dth of firm transport. On today’s numbers, buy the full 68,000 on Friday and line up interruptible customers for the other 1,800. The chance that pool use tops 68,000 on at least one of the three days is **15%, about 1 in 7**. Leave the propane-air plant off for now.

These numbers come from this morning’s KREPS run. Friday’s run will replace them before you buy.

| **Gas day** | **Pool average temperature** | **Pool use, middle** | **Pool use, low to high** | **Chance above 68,000** |
|-------------|------------------------------|----------------------|---------------------------|-------------------------|
| Saturday 19 | 15°F (8 to 21)               | 57,700 Dth           | 50,900 to 64,800 Dth      | 4%                      |
| Sunday 20   | 13°F (5 to 21)               | 59,400 Dth           | 51,200 to 67,900 Dth      | 10%                     |
| Monday 21   | 14°F (5 to 24)               | 58,700 Dth           | 48,000 to 68,000 Dth      | 10%                     |

Low to high should hold 8 times in 10. The workbook has all six towns.

##### What to line up, and when

| **By**               | **What**                                                                                                                                                                                                                                                                  |
|----------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Thu 17 Dec, 9:00 pm  | **Propane-air plant for Saturday:** last call, because it needs 36 hours. On today’s numbers, no. Have Kimberly run Thursday’s KREPS file first. Start the plant only if that quantity is above 71,000.                                                                   |
| Fri 18 Dec, 11:30 am | **Firm pipeline gas:** buy the quantity from Friday’s run, up to 68,000. The file is out by 3:30 am.                                                                                                                                                                      |
| Fri 18 Dec, 3:00 pm  | **Interruptible customers for Saturday,** if Friday’s quantity is above 68,000. Sunday’s order is due Saturday at 3:00 pm and Monday’s on Sunday at 3:00 pm. I would take the full 3,000 Dth, which cuts the chance of running over to 7.5%. Warn the customers tomorrow. |
| Fri 18 Dec, 9:00 pm  | **Propane-air plant for Sunday:** last call, only if Friday’s quantity is above 71,000. The last call for Monday is Saturday at 9:00 pm.                                                                                                                                  |

Under Policy 12 the Director of Gas Supply places the interruptible and propane orders and tells the General Manager the same day.

##### Why this is colder than KREPS

KREPS itself averages 19 to 20°F for the pool. My model says 13 to 15°F. First, the new KREPS runs too warm when it is cold, as five winters of its back forecasts show. Second, 5 to 7 inches of snow fell on Marlow Ferry, Saint Odile, Trenholm and Vandry on Tuesday, after the snow map KREPS started from was made. KREPS thinks those towns are bare, and bare ground does not chill the air the way snow does.

##### Does it beat Floyd’s rule?

**When it is cold, yes. In mild weather it makes little difference, and this autumn his rule did better.** I tested both on five past winters, forecasting each winter with a model that had not seen it.

- **Cold days, Wednesday run:** average miss 5.0°F for the model and 5.6°F for the rule. The model won three winters of five. From a Friday run it was 3.2 against 4.0°F, and four winters of five.

- **Buying:** on 89 past weekends, pool use topped the model’s Wednesday quantity 9 times and the rule’s 24 times. On the 26 cold ones it was 1 against 11. Policy 12 allows 1 in 10.

- **This autumn, 3 to 5 days out:** average miss 4.8°F for the model and 4.1°F for the rule. Floyd’s arithmetic is right, and his rule follows a long warm spell well. But on this Monday’s gas day, the first cold one, his forecast from three days out was 7°F too warm, against 3.5°F for the model.

The trouble is that the rule carries the last month’s weather into the next cold snap. It is now adding 1 to 6°F, learned with no snow on the ground, when past cold weather calls for taking degrees off. For this weekend it points to about 54,100 Dth a day. I put the chance of topping that at nearly 9 in 10.

**The rule runs too warm in the cold; the model stays near zero (past winters, 3 to 5 days out)**

(picture: Line chart of average forecast error by forecast temperature for the 30-day rule and the new model, past winters)

##### How sure I am, and what could make the number wrong

I am confident we need close to all our firm gas, and less sure about the last few thousand. In 75 past runs with a quantity near this one (many from the same cold spells), the run two days later came in at 68,000 or less 6 times in 10, between 68,000 and 71,000 twice in 10, and above 71,000 twice in 10. If the middle forecast is right, 9,000 to 10,000 Dth a day will go unused and be cashed out at 60%. That is the cost of 1-in-10 cover. On the other side, if use did top 71,000, it would typically be by about 3,200 Dth on the worst day, or \$240,000 in penalties.

- **The cold itself.** If every town runs 3°F colder than I forecast, the quantity becomes 73,100. If 3°F warmer, 66,700.

- **The snow.** Allowing for the snow KREPS missed adds 1,700 Dth. It rests on few cases: only twice in five winters did KREPS miss this much snow in this many towns, both times in mild weather. Friday’s run should have the snow in it.

- **The Marlow Ferry thermometer.** It moved from a roof to the airfield in September 2025 and now reads 2.8°F colder. Nadia’s equation was fitted on the roof readings, so I adjust for the move. Without that the quantity would be 71,000.

- **How I read Policy 12.2.** I took “any gas day” to mean a 1-in-10 chance across all three days together. Testing each day alone gives 68,000, and no interruptible order. **Please tell me before Friday if the board meant it that way.**
