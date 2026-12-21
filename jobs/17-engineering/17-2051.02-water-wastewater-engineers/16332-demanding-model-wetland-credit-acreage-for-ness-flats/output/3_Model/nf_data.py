"""nf_data.py - read the raw files and turn them into model inputs.

Nothing here is calibrated.  Every number that does not come straight out of a raw
file is typed in this module with its source beside it.
Elevations NAVD 88 (ft), distances ft, time days.
"""
import os
import numpy as np
import pandas as pd
from scipy.optimize import least_squares

HERE = os.path.dirname(os.path.abspath(__file__))
RAW = os.path.join(HERE, "raw_data")
SURVEY = os.path.join(RAW, "Survey_data_book_2025.xlsx")
FIELD = os.path.join(RAW, "Field_log_2024-2025.xlsx")
LOGGER = os.path.join(RAW, "Ness_Flats_loggers_2024-2025.csv")
STATION = os.path.join(RAW, "StonyFlats_daily_1996-2025.csv")

SIDE = 5280.0                    # section is 5,280 x 5,280 ft
XA, XB = 1320.0, 3960.0          # eastings of Laterals A and B (survey data book)
YA_HEAD = 5100.0                 # head of Lateral A, Sta 51+00
YB_HEAD = 6480.0                 # Lateral B carried to the north edge of the model
XSAND = 2640.0                   # clay / sand line: midway between probe columns E 2420 and E 2860
DITCH_W = 10.0                   # model ditch cell width; mean top widths 10.3 (A) and 10.9 (B)
DATUM_1919 = 0.47                # NAVD 88 = 1919 county datum + 0.47 (survey data book, Notes)
GS_START, GS_END = (5, 12), (9, 30)   # draft plan section 4.2; reproduced by check_growing_season()

# County notice of 2026-01-05, Table 2: as-constructed (1919 plan) bottom, county 1919 datum.
# Station 118+40 is the west section line (E 0), so E = station - 11,840.
JD9_PLAN = np.array([[10640, 1261.38], [11840, 1261.74], [12720, 1262.00], [13160, 1262.13],
                     [13600, 1262.27], [14480, 1262.53], [15360, 1262.79], [15800, 1262.93],
                     [16240, 1263.06], [17120, 1263.32], [18340, 1263.69]])

# Sheet C-101 Rev. B plug schedule: centre station (ft from JD-9), crest elevation; 60 ft long
PLUGS_A = [(500, 1269.65), (1900, 1271.47), (3300, 1273.29), (4600, 1274.98)]
PLUGS_B = [(800, 1270.84), (2200, 1272.66), (3600, 1274.48), (4900, 1276.17)]
PLUG_LEN = 60.0

WELLS = ["T1-1", "T1-2", "T1-3", "T1-4", "T1-5", "T2-1", "T2-2", "T2-3", "T2-3D", "T2-4", "T2-5"]


def sheet(name):
    return pd.read_excel(SURVEY, sheet_name=name, header=2 if name != "Wells" else 3)


# ------------------------------------------------------------------ weather
def load_station():
    return pd.read_csv(STATION, comment="#", parse_dates=["date"]).set_index("date")


def check_growing_season(st=None):
    """Median last-spring and first-fall dates with tmin <= 28 F, 1996-2025."""
    st = load_station() if st is None else st
    a, b = [], []
    for _, g in st.groupby(st.index.year):
        f = g[g.tmin_F <= 28]
        a.append(f[f.index.month < 7].index[-1].dayofyear)
        b.append(f[f.index.month >= 7].index[0].dayofyear)
    base = pd.Timestamp("2025-01-01")
    return (base + pd.Timedelta(days=int(np.median(a)) - 1),
            base + pd.Timedelta(days=int(np.median(b)) - 1))


DDF = 0.04         # snowmelt, inches per deg F-day above 32 F.  Set by refitting at 0.03 to 0.08 (results/snowmelt_profile.csv);
                   # literature range about 0.03 to 0.10
TSNOW = 32.0       # daily mean temperature below which precipitation is stored as snow


def water_input(st, precip=None):
    """Rain plus snowmelt (ft/day) and reference ET (ft/day)."""
    p = (st.precip_in if precip is None else precip).values
    tm = 0.5 * (st.tmax_F + st.tmin_F).values
    out, pack = np.zeros(len(p)), 0.0
    for i in range(len(p)):
        rain = p[i] if tm[i] > TSNOW else 0.0
        pack += p[i] - rain
        melt = min(pack, DDF * max(tm[i] - 32.0, 0.0))
        pack -= melt
        out[i] = (rain + melt) / 12.0
    eto = st.eto_in.values / 12.0
    eto = np.where(tm > 32.0, eto, 0.0)
    return out, eto


# ------------------------------------------------------------------ wells
T22_SLIP = pd.Timestamp("2025-06-25")    # logger re-hung; tape shows a step from this date


def load_heads():
    """Daily water-table elevation at each well, after three corrections.

    1. Casing elevation for the season (2024 TOC for 2024, 2025 TOC for 2025).  T1-3 was
       lifted 0.16 ft by frost over the winter; using one TOC would bias that well.
    2. T2-2 from 2025-06-25: logger reads deeper than tape by a constant; the mean
       difference over the eight later tape readings is removed.
    3. Blanks left blank.
    Returns heads (ft NAVD 88), well table, on-site rain (in), logger-minus-tape table.
    """
    raw = pd.read_csv(LOGGER, comment="#", parse_dates=["date"]).set_index("date")
    w = sheet("Wells").set_index("Well")
    tape = pd.read_excel(FIELD, sheet_name="Tape_readings", header=2).set_index("Date")[WELLS].astype(float)
    diff = raw.reindex(tape.index)[WELLS] - tape
    slip = diff.loc[T22_SLIP:, "T2-2"].mean()
    d = raw[WELLS].copy()
    d.loc[T22_SLIP:, "T2-2"] -= slip
    H = pd.DataFrame(index=d.index)
    for c in WELLS:
        toc = np.where(d.index.year == 2024, w.loc[c, "TOC El. 2024-04-16"], w.loc[c, "TOC El. 2025-04-16"])
        H[c] = toc - d[c]
    return H, w, raw.RG_in, diff, slip


# ------------------------------------------------------------------ peat surface
def ditch_distance(x, y):
    """Distance to Lateral A, Lateral B and JD-9 (ft)."""
    da = np.hypot(x - XA, np.maximum(y - YA_HEAD, 0.0))
    db = np.hypot(x - XB, np.maximum(y - YB_HEAD, 0.0))
    return da, db, np.abs(y)


def surface(q, x, y):
    """Plane, lowered near a ditch by old subsidence: drop * exp(-distance / length)."""
    d = np.minimum(np.minimum(*ditch_distance(x, y)[:2]), np.abs(y))
    return q[0] + q[1] * x / 1000 + q[2] * y / 1000 - q[3] * np.exp(-d / q[4])


def fit_transects():
    """Subsidence shape from the two surveyed transects: z = field level - drop * exp(-distance / length).
    One drop and one length for both; a field level for each."""
    t1, t2 = sheet("Transect_1"), sheet("Transect_2")
    d1, z1, d2, z2 = (np.asarray(v, float) for v in
                      (t1.iloc[:, 0], t1["Ground El."], t2.iloc[:, 0], t2["Ground El."]))
    f = lambda p: np.r_[p[0] - p[2] * np.exp(-d1 / p[3]) - z1, p[1] - p[2] * np.exp(-d2 / p[3]) - z2]
    r = least_squares(f, [1273., 1273.7, .6, 90.], x_scale=[1, 1, .1, 30])
    return r.x, float(np.std(r.fun))


def fit_surface():
    """Section-wide surface: the transect shape laid on a plane fitted to the probes, the
    field-ground shots beside both laterals and JD-9, and the bank shots."""
    (_, _, drop, length), _ = fit_transects()
    P = sheet("Peat_probes")
    A, B = (sheet(n).dropna(subset=["Bank El."]) for n in ("Lateral_A", "Lateral_B"))
    J, st = sheet("JD-9"), "Dist. from JD-9 (ft)"
    xs, ys, zs = [P.E], [P.N], [P["Ground El."]]
    for D, xl in ((A, XA), (B, XB)):
        use = D[(D[st] >= 400) & (D[st] <= 6400)]
        for off in (-350, 350):                      # 'field ground' = mean 300 to 400 ft back, both sides
            xs.append(0 * use[st] + xl + off); ys.append(use[st]); zs.append(use["Field ground El."])
        xs.append(0 * D[st] + xl); ys.append(D[st]); zs.append(D["Bank El."])
    xs.append(J["E (ft)"]); ys.append(0 * J["E (ft)"]); zs.append(J["North bank El."])
    x, y, z = (np.concatenate([np.asarray(v, float) for v in L]) for L in (xs, ys, zs))
    g = lambda p: surface([p[0], p[1], p[2], drop, length], x, y) - z
    r = least_squares(g, [1269.2, .3, 1.3], x_scale=[1, .1, .1])
    return np.r_[r.x, drop, length], float(np.std(r.fun)), len(z)


def row_surface(q, x):
    """Surface along N 2600 for the calibration row: the transect shots where they exist."""
    (f1, f2, drop, length), _ = fit_transects()
    z = surface(q, x, np.full_like(x, 2600.0))
    sub = lambda xl: drop * np.exp(-np.abs(x - xl) / length)
    z = np.where(x <= XA, f1 - sub(XA), z)
    return np.where(x >= XB, f2 - sub(XB), z)


# ------------------------------------------------------------------ ditch stage
def fit_stage(rain_in):
    """Staff gauge = base + c * max(0, R - R0), R = rain over the last n days (inches).

    One n and R0 for all five gauges; base and c for each gauge.  Gives a daily stage for any
    period with a rain record, which is how the 30-year ditch stages are made.
    """
    G = pd.read_excel(FIELD, sheet_name="Staff_gauges", header=2).set_index("Date")
    z0 = sheet("Staff_gauges").set_index("Gauge")["El. of gauge zero (NAVD 88)"]
    best = None
    for n in range(3, 22):
        R = rain_in.rolling(n, min_periods=1).sum().loc[G.index].values
        for R0 in np.arange(0.0, 2.01, 0.1):
            X = np.c_[np.ones(len(G)), np.maximum(R - R0, 0)]
            c, *_ = np.linalg.lstsq(X, G.values, rcond=None)
            e = G.values - X @ c
            if best is None or (e ** 2).sum() < best[0]:
                best = ((e ** 2).sum(), n, R0, c, e.std(axis=0))
    _, n, R0, c, sd = best
    tab = pd.DataFrame({"zero_el": z0.reindex(G.columns), "base": c[0], "coef": c[1], "resid_sd": sd,
                        "median_reading": G.median()}, index=G.columns)
    tab["base_ws"] = tab.zero_el + tab.base
    tab["median_ws"] = tab.zero_el + tab.median_reading
    return dict(n=n, R0=R0, table=tab)


def rise_index(rain_in, n, R0):
    return np.maximum(rain_in.rolling(n, min_periods=1).sum().values - R0, 0.0)


def ws_lines():
    """Straight-line water-surface profiles from the September 2025 shots: WS = a + s*distance."""
    out = {}
    for n in ("Lateral_A", "Lateral_B"):
        D = sheet(n).dropna(subset=["Bank El."])
        out[n] = np.polyfit(D["Dist. from JD-9 (ft)"], D["WS El. (Sept 2025)"], 1)[::-1]
        out[n + "_bed"] = np.polyfit(D["Dist. from JD-9 (ft)"], D["Ditch bed El."], 1)[::-1]
        out[n + "_bank"] = np.polyfit(D["Dist. from JD-9 (ft)"], D["Bank El."], 1)[::-1]
    J = sheet("JD-9")
    out["JD9"] = np.polyfit(J["E (ft)"], J["WS El. (Sept 2025)"], 1)[::-1]
    out["JD9_bed"] = np.polyfit(J["E (ft)"], J["Ditch bed El."], 1)[::-1]
    out["JD9_plan_bed"] = np.polyfit(JD9_PLAN[:, 0] - 11840.0, JD9_PLAN[:, 1] + DATUM_1919, 1)[::-1]
    return out
