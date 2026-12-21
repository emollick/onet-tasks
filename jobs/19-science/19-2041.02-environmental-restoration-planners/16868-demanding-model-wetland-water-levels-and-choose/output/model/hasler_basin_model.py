#!/usr/bin/env python3
"""
Hasler Bottoms daily basin water-level model.

  python hasler_basin_model.py --inputs <project folder> --out <results folder>            runs everything
  add --calibrate to refit the parameters, --sensitivity and --uncertainty for the what-if tables

Needs Python 3.9+, numpy, pandas; scipy only for --calibrate. Parameters live in model_parameters.csv
beside this file. See README.txt for the equations and the assumptions.
Units inside the code: feet, acres, days, acre-feet. Elevations NAVD88.
"""
import argparse, json, math, os, sys
import numpy as np
import pandas as pd

HERE = os.path.dirname(os.path.abspath(__file__))

AC = 43560.0
CFSD = 86400.0 / AC                 # 1 cfs for a day, in acre-feet

# ---- fixed facts, each with its source ------------------------------------------------------------
TOC = {"W-1": 721.90, "W-2": 722.42, "W-3": 722.48, "W-4": 723.53}   # RTK, Nov 2025
SG1_ZERO = 720.95                   # RTK pt 112
RCG_BIAS = 0.78                     # LiDAR reads high in canary grass: mean of 17 RTK shots (ft)
SWALE_CREST, SWALE_WIDTH = 720.62, 15.0   # RTK pt 120 is the high point; width from sheet C-3 note 4
OS1_WIDTH, WEIR_C = 10.0, 3.0       # sheet C-3 note 2
CRESTS = {"A": 721.0, "B": 721.5, "C": 722.0, "D": 722.5, "E": 723.0}
EW2_SILL = 722.11                   # RTK pt 179, high point of the swale between EW-2 and the basin
OLSON_INV = 722.40                  # RTK pt 116
DUGOUT_DEPTH = 5.0                  # R. Mejia memo; DEM shows its water surface, not its bed
CATCH_AC, UPLAND_AC = 131.3, 77.0   # GIS readme; floor is the difference
TILE_ON = [("2000-01-01", "2025-12-09 10:00"), ("2026-02-11", "2026-02-18 12:00"),
           ("2026-04-13 09:00", "2100-01-01")]      # plug out / failed, from the field notes
PRCP_FIX = {"2015-03-01": 0.46}     # sheet says 4.60 at 28F/8F; read as a slipped decimal, see README
LAT = 39.5
FULL_YEARS = range(2005, 2026)      # 2026 stops in April, so it is not scored


# ---- input readers --------------------------------------------------------------------------------
def read_dem(path):
    hdr = {}
    with open(path) as f:
        for _ in range(6):
            k, v = f.readline().split(); hdr[k.lower()] = float(v)
    z = np.loadtxt(path, skiprows=6)
    z[z == hdr["nodata_value"]] = np.nan
    x = hdr["xllcorner"] + hdr["cellsize"] * (np.arange(z.shape[1]) + .5)
    y = hdr["yllcorner"] + hdr["cellsize"] * (np.arange(z.shape[0])[::-1] + .5)
    X, Y = np.meshgrid(x, y)
    return z, X, Y, hdr


def inside(geom, X, Y):
    """Even-odd point-in-polygon for GeoJSON Polygon / MultiPolygon, holes handled."""
    polys = [geom["coordinates"]] if geom["type"] == "Polygon" else geom["coordinates"]
    out = np.zeros(X.shape, bool)
    for rings in polys:
        hit = np.zeros(X.shape, bool)
        for ring in rings:
            r = np.asarray(ring, float)
            for (x0, y0), (x1, y1) in zip(r[:-1], r[1:]):
                if y0 == y1: continue
                c = (Y > min(y0, y1)) & (Y <= max(y0, y1))
                hit ^= c & (X < x0 + (Y - y0) * (x1 - x0) / (y1 - y0))
        out |= hit
    return out


def read_layers(path, X, Y):
    m = {}
    for f in json.load(open(path))["features"]:
        p = f["properties"]
        if f["geometry"]["type"].endswith("Polygon"):
            key = p["layer"] + ":" + (p.get("code") or p.get("musym") or p.get("name"))
            m[key] = m.get(key, False) | inside(f["geometry"], X, Y)
    pick = lambda s: next(v for k, v in m.items() if k.startswith(s))
    return dict(parcel=pick("parcel"), easement=pick("easement"), ew1=m["delineated_wetland:EW-1"],
                ew2=m["delineated_wetland:EW-2"], rcg=m["cover_2025:RCG"], dugout=pick("dugout"),
                hydric=m["soils:Br"], main=pick("catchment:Main"), ew2c=pick("catchment:EW-2"),
                olson=pick("adjacent"))


def read_weather(path):
    w = pd.read_csv(path, comment="#", na_values="M", parse_dates=["DATE"]).set_index("DATE")
    for d, v in PRCP_FIX.items(): w.loc[d, "PRCP"] = v
    w["PRCP"] = w.PRCP.fillna(0.0)
    w[["TMAX", "TMIN"]] = w[["TMAX", "TMIN"]].interpolate()
    # Hargreaves reference ET, inches per day
    J = w.index.dayofyear.values; phi = math.radians(LAT)
    dr = 1 + .033 * np.cos(2 * np.pi * J / 365); dec = .409 * np.sin(2 * np.pi * J / 365 - 1.39)
    ws = np.arccos(-np.tan(phi) * np.tan(dec))
    Ra = 37.586 * dr * (ws * np.sin(phi) * np.sin(dec) + np.cos(phi) * np.cos(dec) * np.sin(ws))
    tx, tn = (w.TMAX - 32) / 1.8, (w.TMIN - 32) / 1.8
    w["PET"] = (.0023 * Ra * .408 * np.sqrt((tx - tn).clip(lower=0)) * ((tx + tn) / 2 + 17.8)).clip(lower=0) / 25.4
    return w


def read_levels(path):
    g = pd.read_csv(path, comment="#", na_values=["NR", "DRY"], parse_dates=["DATE"]).set_index("DATE")
    o = pd.DataFrame({k: TOC[k] - g[k] for k in TOC})
    o["SG-1"] = SG1_ZERO + g["SG-1"]
    o["BASIN"] = o[["W-1", "W-2", "W-4"]].mean(axis=1)     # shallow wells only; W-3 is in the sand
    return o


# ---- terrain --------------------------------------------------------------------------------------
class Terrain:
    def __init__(self, inputs):
        raw, self.X, self.Y, self.hdr = read_dem(os.path.join(inputs, "hasler_dem_10ft.asc"))
        self.m = m = read_layers(os.path.join(inputs, "hasler_layers.geojson"), self.X, self.Y)
        self.cell = self.hdr["cellsize"] ** 2 / AC
        z = raw.copy()
        z[m["rcg"]] -= RCG_BIAS
        rim = np.nanmedian(z[inside_buffer(m["dugout"]) & ~m["dugout"]])
        z[m["dugout"]] = rim - DUGOUT_DEPTH
        self.raw, self.z = raw, z
        zz = np.sort(z[m["main"]])
        self.floor = zz[: int(round((CATCH_AC - UPLAND_AC) / self.cell))]
        self.pool = np.sort(z[m["ew2c"]])


def inside_buffer(mask, n=2):
    b = mask.copy()
    for _ in range(n):
        c = b.copy()
        c[1:] |= b[:-1]; c[:-1] |= b[1:]; c[:, 1:] |= b[:, :-1]; c[:, :-1] |= b[:, 1:]
        b = c
    return b


class Store:
    """Stage-storage table: ponded depth above ground plus drainable water below it."""
    def __init__(self, z, cell, sy, h0, h1, dext, extra=None, sill=None, dh=.01):
        self.h0, self.dh = h0, dh
        self.h = h = np.arange(h0, h1 + dh / 2, dh)
        zs = np.sort(z); n = len(zs); cs = np.r_[0, np.cumsum(zs)]
        below = np.searchsorted(zs, h)
        pond = (below * h - cs[below]) * cell
        soil = sy * cell * ((cs[below] - below * h0) + (n - below) * (h - h0))
        wet = below * cell
        if extra is not None:                          # EW-2 joins the basin above its sill
            es = np.sort(np.maximum(extra, sill)); ce = np.r_[0, np.cumsum(es)]
            b2 = np.searchsorted(es, h)
            pond = pond + (b2 * h - ce[b2]) * cell; wet = wet + b2 * cell
        self.V, self.area = pond + soil, n * cell
        # area still drawing on the water table: full where it is at the surface, none at depth dext
        dry = np.array([np.where(zs > v, np.clip(1 - (zs - v) / dext, 0, 1), 0).sum() * cell for v in h[::5]])
        self.wet, self.dry = wet[::5].tolist(), dry.tolist()
        self.nv = 6000; self.dv = self.V[-1] / self.nv
        self.hv = np.interp(np.arange(self.nv + 1) * self.dv, self.V, h).tolist()

    def stage(self, v):
        if v <= 0: return self.h0
        q = v / self.dv; i = int(q)
        if i >= self.nv: return self.hv[-1]
        a = self.hv[i]
        return a + (q - i) * (self.hv[i + 1] - a)

    def vol(self, h): return float(np.interp(h, self.h, self.V))


# ---- the model ------------------------------------------------------------------------------------
def load_params(path=None):
    path = path or os.path.join(HERE, "model_parameters.csv")
    t = pd.read_csv(path)
    return dict(zip(t.parameter, t.value.astype(float)))


def simulate(T, w, p, crest, width, tile, start=(719.0, 716.2, 721.5), nsub=8, storm_hours=24, et_mult=1.0,
             deep_mult=1.0):
    """Run the basin through weather table w. Returns one row per day.
    crest, width   overflow elevation and bottom width (ft)
    tile           list of (on, off) times; [] means no tile
    start          basin level, sand head, EW-2 level on day one
    storm_hours    spread each day's rain over this many hours (24 for levels, 6 for storm peaks)"""
    B = Store(T.floor, T.cell, p["sy"], 711., 730., p["dext"], T.pool, EW2_SILL)
    E = Store(T.pool, T.cell, p["ew_sy"], 718., 728., p["ew_dext"])
    inv = 1 / (B.dh * 5); Vsill = E.vol(EW2_SILL)
    days = w.index; doy = days.dayofyear.values
    rain_, pet_ = w.PRCP.values / 12, w.PET.values / 12 * et_mult
    grow = np.interp(doy, [95, 152, 258, 305], [0., 1., 1., 0.])     # cover: none early April, full June to mid Sept
    Sb, Se = (1000 / p["cn"] - 10) / 12, (1000 / p["ew_cn"] - 10) / 12
    runoff = lambda P, S: (P - .2 * S) ** 2 / (P + .8 * S) if P > .2 * S else 0.
    dt = 1. / nsub; wb = WEIR_C * width * CFSD * dt
    burst = max(1, round(nsub * storm_hours / 24)); b0 = (nsub - burst) // 2
    on_all = np.zeros((len(days), nsub))
    mid = days.values[:, None] + (np.arange(nsub) + .5) * np.timedelta64(86400 // nsub, "s")
    for a, b in tile: on_all[(mid >= np.datetime64(a)) & (mid < np.datetime64(b))] = 1.
    on_all = on_all.tolist()
    h, h3, he = start
    Vb, Ve = B.vol(h), E.vol(he)
    out = np.zeros((len(days), 12))
    for i in range(len(days)):
        P, pet = rain_[i], pet_[i]
        kc = p["kc_dorm"] + grow[i] * (p["kc_grow"] - p["kc_dorm"])
        q_up, q_pool = runoff(P, Sb) * UPLAND_AC, runoff(P, Se)
        sh = shp = stile = sover = sdeep = set_ = sin_ = 0.; hmax = -1e9
        for k in range(nsub):
            fr = 1. / burst if b0 <= k < b0 + burst else 0.
            h = B.stage(Vb); j = int((h - B.h0) * inv)
            he = E.stage(Ve); je = int((he - E.h0) * inv)
            # EW-2 pool; its sill is wide, so water above it leaves within the step
            gain = (P * E.wet[je] + q_pool * (E.area - E.wet[je])) * fr
            loss = (pet * p["ew_kc"] * (.35 + .65 * grow[i]) * (E.wet[je] + E.dry[je])
                    + p["ew_leak"] * max(0., he - max(h, 719.))) * dt
            Ve = max(0., Ve + gain - loss); spill = max(0., Ve - Vsill); Ve -= spill
            # basin
            inflow = (P * B.area + q_up) * fr + spill
            et = pet * dt * (p["kc_pond"] * B.wet[j] + kc * B.dry[j])
            deep = p["kdeep"] * deep_mult * (h - h3) * B.area * dt
            qt = p["ktile"] * max(0., h - p["htile"]) * on_all[i][k] * CFSD * dt
            over = wb * (h - crest) ** 1.5 if h > crest else 0.
            h3 += dt * (p["kup"] * (h - h3) - p["kdn"] * (h3 - p["hreg"]))
            Vb = max(0., Vb + inflow - et - deep - qt - over)
            h2 = B.stage(Vb)
            if h2 > EW2_SILL: Ve = Vsill               # one sheet of water
            sh += .5 * (h + h2); shp += max(E.stage(Ve), h2 if h2 > EW2_SILL else 0.); hmax = max(hmax, h2)
            sin_ += inflow; set_ += et; stile += qt; sover += over; sdeep += deep
        out[i] = (sh * dt, hmax, shp * dt, h3, sin_, set_, stile, sover, sdeep, q_up, Vb, h2)
    return pd.DataFrame(out, index=days, columns=["stage", "stage_max", "ew2", "sand_head", "inflow_acft", "et_acft",
                        "tile_acft", "overflow_acft", "deep_acft", "runoff_acft", "storage_acft", "stage_end"])


ALWAYS = [("1900-01-01", "2200-01-01")]
WELL_START = (718.50, 716.23, 722.02)        # readings on 11 March 2025


def scenario(T, w, p, name, **kw):
    """'today', one of A-E, or a crest elevation. Runs 2005 once first so the start does not matter."""
    if name == "today": c, wd, tl = SWALE_CREST, SWALE_WIDTH, ALWAYS
    else: c, wd, tl = CRESTS.get(name) or float(name), OS1_WIDTH, []
    s = simulate(T, w.loc["2005"], p, c, wd, tl, **kw).iloc[-1]
    return simulate(T, w, p, c, wd, tl, start=(s.stage_end, s.sand_head, s.ew2), **kw)


# ---- scoring --------------------------------------------------------------------------------------
def growing_season(w):
    """Median last 28F freeze in spring to median first in fall, full years only (day of year)."""
    a, b = [], []
    for y in FULL_YEARS:
        c = w.TMIN[str(y)]; c = c[c <= 28].index
        a.append(c[c < f"{y}-07-01"][-1].dayofyear); b.append(c[c > f"{y}-07-01"][0].dayofyear)
    return int(np.median(a)) + 1, int(np.median(b)) - 1


def yearly(level, gs):
    """Per year: h14 = level held or beaten 14 days running; d14, d60 = level beaten on 14 and 60 days in total."""
    rows = {}
    for y in FULL_YEARS:
        s = level[str(y)]; s = s[(s.index.dayofyear >= gs[0]) & (s.index.dayofyear <= gs[1])]
        o = np.sort(s.values)[::-1]
        rows[y] = (s.rolling(14).min().max(), o[13], o[59])
    return pd.DataFrame(rows, index=["h14", "d14", "d60"]).T


def codes(z, med):
    """Exhibit D. Top row governs. The 7.2 test: water table within 12 in. for 14 straight days."""
    c = np.zeros(z.shape, int)
    c[z <= med.h14 + 1.0] = 1
    c[z < med.d14] = 2
    c[z < med.d60] = 3
    c[z < med.d60 - 2.0] = 4
    return c


def community_grid(T, r, gs):
    g = codes(T.z, yearly(r.stage, gs).median())
    pool = codes(T.z, yearly(r.ew2, gs).median())
    g = np.where(T.m["ew2c"], pool, g)
    g[~(T.m["main"] | T.m["ew2c"])] = 0                # outside both catchments: high ground and the ditch bank
    g[T.m["dugout"]] = 4
    return g


def eligible(T):
    """Section 5: hydric soil, inside the parcel, not EW-1 or EW-2, not easement, not the dugout."""
    m = T.m
    return m["parcel"] & m["hydric"] & m["main"] & ~m["ew1"] & ~m["ew2"] & ~m["easement"] & ~m["dugout"]


def longest(b):
    n = best = 0
    for v in b: n = n + 1 if v else 0; best = max(best, n)
    return best


def summary(T, r, peak, gs, name, crest):
    med = yearly(r.stage, gs).median(); g = community_grid(T, r, gs); el = eligible(T); ac = T.cell
    f = lambda a: round(float(a.sum()) * ac, 2)
    n = len(FULL_YEARS)
    o, s = r.stage > OLSON_INV, peak.stage_max > EW2_SILL
    s0 = r.stage_max > EW2_SILL
    return dict(run=name, crest_ft=crest, reestablishment_ac=f(el & (g >= 1) & (g <= 3)),
                marsh_ac=f(el & (g == 3)), meadow_ac=f(el & (g == 2)), forest_ac=f(el & (g == 1)),
                eligible_lost_to_open_water_ac=f(el & (g == 4)), ew1_creditable_ac=f(T.m["ew1"] & (g >= 1) & (g <= 3)),
                h14_median=round(med.h14, 2), d14_median=round(med.d14, 2), d60_median=round(med.d60, 2),
                highest_daily=round(r.stage.max(), 2), highest_storm_peak=round(peak.stage_max.max(), 2),
                olson_days_over=int(o.sum()), olson_longest_run=longest(o),
                olson_days_touched_storm=int((peak.stage_max > OLSON_INV).sum()),
                ew2_sill_days_over=int(s0.sum()), ew2_sill_years_over=len(set(r.index[s0].year)),
                ew2_sill_longest_run=longest(s0), ew2_sill_days_over_storm=int(s.sum()),
                ew2_sill_years_over_storm=len(set(peak.index[s].year)))


def write_asc(path, g, T):
    h = T.hdr; a = np.where(T.m["parcel"], g, -9999)
    with open(path, "w") as f:
        f.write(f"ncols {a.shape[1]}\nnrows {a.shape[0]}\nxllcorner {h['xllcorner']:.1f}\nyllcorner {h['yllcorner']:.1f}\n"
                f"cellsize {h['cellsize']:.1f}\nNODATA_value -9999\n")
        for row in a: f.write(" ".join(map(str, row)) + "\n")


# ---- fitting --------------------------------------------------------------------------------------
BOUNDS = dict(sy=(.04, .14), cn=(60, 94), kc_dorm=(.2, 2.5), kc_grow=(.5, 1.5), dext=(2, 15), ktile=(.03, .3),
              htile=(714, 717.5), kdeep=(0, .004), kup=(.0002, .05), kdn=(.0002, .05), hreg=(712, 717))
BOUNDS2 = dict(ew_sy=(.02, .3), ew_cn=(45, 96), ew_kc=(.2, 3), ew_dext=(.5, 10), ew_leak=(0, .1))
FIRST, BLIND = slice("2025-03-11", "2026-02-10"), slice("2026-02-11", "2026-04-30")
FLUME = {"2025-04-09": .39, "2025-05-14": .40}


def well_run(T, w, p):
    return simulate(T, w.loc["2025-03-11":], p, SWALE_CREST, SWALE_WIDTH, TILE_ON, start=WELL_START)


def pool_error(r, o):
    e = r.ew2 - o["SG-1"]; dry = o["SG-1"] <= SG1_ZERO + .005
    e[dry] = np.maximum(0, r.ew2[dry] - SG1_ZERO)      # a gauge reading of zero only says "below the gauge"
    return e


def calibrate(T, w, o, p, span=slice(None)):
    from scipy.optimize import least_squares
    def go(p, bounds, resid):
        n = list(bounds); lo, hi = np.array([bounds[k] for k in n]).T
        s = least_squares(lambda x: resid(dict(p, **dict(zip(n, x)))), np.clip([p[k] for k in n], lo, hi), bounds=(lo, hi),
                          x_scale=hi - lo, diff_step=.01, loss="soft_l1", f_scale=.15, max_nfev=40)
        return dict(p, **{k: float(v) for k, v in zip(n, s.x)})
    def basin(p):
        r = well_run(T, w, p)
        return np.r_[(r.stage - o.BASIN).loc[span], .5 * (r.sand_head - o["W-3"]).loc[span],
                     [15 * (r.tile_acft[d] / CFSD - q) for d, q in FLUME.items()]]
    for _ in range(2):                                 # EW-2 spills into the basin, so go round twice
        p = go(p, BOUNDS, basin)
        p = go(p, BOUNDS2, lambda q: pool_error(well_run(T, w, q), o).loc[span].values)
    return p


def fit_table(T, w, o, p_first, p_final):
    rows = []
    def add(label, e):
        e = e.dropna(); rows.append(dict(check=label, days=len(e), rmse_ft=round((e ** 2).mean() ** .5, 3),
                                         bias_ft=round(e.mean(), 3), worst_ft=round(e.abs().max(), 2)))
    r1, r2 = well_run(T, w, p_first), well_run(T, w, p_final)
    add("Shallow wells, first fit, 11 Mar 2025 to 10 Feb 2026 (fitted)", (r1.stage - o.BASIN)[FIRST])
    add("Shallow wells, first fit, 11 Feb to 30 Apr 2026 (held back)", (r1.stage - o.BASIN)[BLIND])
    add("EW-2 gauge, first fit, 11 Feb to 30 Apr 2026 (held back)", pool_error(r1, o)[BLIND])
    add("Shallow wells, final fit, whole record", r2.stage - o.BASIN)
    for k in ("W-1", "W-2", "W-4"): add(f"{k} alone, final fit", r2.stage - o[k])
    add("W-3 sand head, final fit", r2.sand_head - o["W-3"])
    add("EW-2 gauge, final fit", pool_error(r2, o))
    t = pd.DataFrame(rows)
    d = r2[["stage", "sand_head", "ew2"]].join(o); d.columns = ["model_basin", "model_sand", "model_ew2"] + list(o.columns)
    return t, d.round(3), r2


# ---- what if --------------------------------------------------------------------------------------
def reest(T, y, shift=0., edge=0.):
    """Re-establishment acres for a table of yearly levels. shift: ground error; edge: water table error at the rim."""
    m = y.median(); z = T.z + shift
    return float((eligible(T) & (z <= m.h14 + 1 + edge) & (z >= m.d60 - 2)).sum()) * T.cell


def sensitivity(T, w, p, p1, gs, raw_path):
    runs = ["today", *CRESTS]; rows = {}
    def go(label, w=w, p=p, gs=gs, **k): rows[label] = [round(reest(T, yearly(scenario(T, w, p, c, **k).stage, gs)), 1) for c in runs]
    go("Base case"); go("First fit only (blind-test parameters)", p=p1)
    go("ET up 10 percent", et_mult=1.1); go("ET down 10 percent", et_mult=.9)
    go("Flooded-ground ET multiplier 0.90", p=dict(p, kc_pond=.9)); go("Flooded-ground ET multiplier 1.25", p=dict(p, kc_pond=1.25))
    for m in (1.5, 2, 3): go(f"Leakage x {m}", deep_mult=m)
    go("Growing season 1 April to 25 October", gs=(91, 298)); go("Growing season 1 May to 25 October", gs=(121, 298))
    w2 = w.copy(); w2.loc["2015-03-01", "PRCP"] = 4.60; go("1 March 2015 left at 4.60 in.", w=w2)
    miss = pd.read_csv(raw_path, comment="#", na_values="M", parse_dates=["DATE"]).set_index("DATE").PRCP.isna()
    w3 = w.copy(); w3.loc[miss, "PRCP"] = .5; go("Missing rain days set to 0.5 in. instead of 0", w=w3)
    z = T.z; T.z = T.raw.copy(); T.z[T.m["dugout"]] = z[T.m["dugout"]]
    f = T.floor, T.pool; T.floor = np.sort(T.z[T.m["main"]])[:len(f[0])]; T.pool = np.sort(T.z[T.m["ew2c"]])
    go("LiDAR not corrected in canary grass (for information; wrong)"); T.z = z; T.floor, T.pool = f
    return pd.DataFrame(rows, index=runs).T.rename_axis("case")


def uncertainty(T, w, o, p, gs, name, n=150, seed=1):
    """Random draws of the fitted parameters and of the things the wells cannot settle. Acres at one crest."""
    k = list(BOUNDS); lo, hi = np.array([BOUNDS[i] for i in k]).T; sc = hi - lo; x0 = np.array([p[i] for i in k])
    def res(x):                                         # errors run in spells of about 12 days, so down-weight
        r = well_run(T, w, dict(p, **dict(zip(k, x))))
        return np.r_[(r.stage - o.BASIN) / .035, (r.sand_head - o["W-3"]) / .09] / math.sqrt(12)
    J = np.array([(res(x0 + .01 * sc * e) - res(x0)) / .01 for e in np.eye(len(k))]).T
    L = np.linalg.cholesky(np.linalg.inv(J.T @ J + np.eye(len(k)) / .3 ** 2)); g = np.random.default_rng(seed); out = []
    for _ in range(n):
        q = dict(p, **dict(zip(k, np.clip(x0 + L @ g.normal(size=len(k)) * sc, lo, hi)))); q["kc_pond"] = g.uniform(.9, 1.25)
        y = yearly(scenario(T, w, q, name, et_mult=g.normal(1, .08), deep_mult=g.uniform(.8, 1.5)).stage, gs)
        shift = g.normal(0, .04) + np.where(T.m["rcg"], g.normal(0, .04), 0); edge = g.normal(0, .12)
        out.append([reest(T, y, shift, edge)] + [reest(T, y.iloc[i:i + 5], shift, edge) for i in range(len(y) - 4)])
    out = np.array(out); pc = [5, 10, 50, 90, 95]
    return pd.DataFrame({"all_21_years": np.percentile(out[:, 0], pc), "any_5_years_running": np.percentile(out[:, 1:], pc)},
                        index=[f"p{i}" for i in pc]).round(1), out


def shortfall(out, claims=(21, 22, 23, 24, 25, 31)):
    """Share of draws more than ten percent short of a prospectus figure (Section 5.6)."""
    return pd.DataFrame({"all_21_years": [(out[:, 0] < .9 * c).mean() for c in claims],
                         "any_5_years_running": [(out[:, 1:] < .9 * c).mean() for c in claims]},
                        index=[f"chance_{c}_ac_falls_10pct_short" for c in claims]).round(2)


# ---- run everything -------------------------------------------------------------------------------
def main():
    a = argparse.ArgumentParser()
    a.add_argument("--inputs", default="inputs"); a.add_argument("--out", default="results")
    a.add_argument("--calibrate", action="store_true", help="refit and overwrite the two parameter files")
    a.add_argument("--grid", default="B", help="run to write as the community grid: A-E, today, or an elevation")
    a.add_argument("--also", default="", help="extra crest elevations to run, comma separated, e.g. 721.3,721.7")
    a.add_argument("--sensitivity", action="store_true"); a.add_argument("--uncertainty", action="store_true")
    v = a.parse_args(); os.makedirs(v.out, exist_ok=True)
    T = Terrain(v.inputs)
    w = read_weather(os.path.join(v.inputs, "weather_daily_2005-2026.csv"))
    o = read_levels(os.path.join(v.inputs, "water_levels_2025-2026.csv"))
    pf, p1 = os.path.join(HERE, "model_parameters.csv"), os.path.join(HERE, "model_parameters_first_fit.csv")
    if v.calibrate:
        for path, span in ((p1, FIRST), (pf, slice(None))):
            t = pd.read_csv(path); t["value"] = t.parameter.map(calibrate(T, w, o, load_params(path), span)).round(5)
            t.to_csv(path, index=False)
    p = load_params(pf); gs = growing_season(w)
    ft, fd, r = fit_table(T, w, o, load_params(p1), p)
    ft.to_csv(os.path.join(v.out, "fit_statistics.csv"), index=False); fd.to_csv(os.path.join(v.out, "fit_daily.csv"))
    print(ft.to_string(index=False)); print("Tile flow on the two flume days, cfs:", {d: round(r.tile_acft[d] / CFSD, 2) for d in FLUME})
    print("Growing season, day of year:", gs)
    S, Y, D = [], [], {}
    extra = [x for x in v.also.split(",") if x]; todo = ["today", *CRESTS, *extra]
    if v.grid not in todo: todo.append(v.grid)
    for k in todo:
        r, pk = scenario(T, w, p, k), scenario(T, w, p, k, nsub=24, storm_hours=6)
        c = SWALE_CREST if k == "today" else CRESTS.get(k) or float(k)
        S.append(summary(T, r, pk, gs, k, c)); y = yearly(r.stage, gs).round(2); y.insert(0, "run", k); Y.append(y)
        el = eligible(T); y["reest_ac_that_year"] = [round(float((el & (T.z <= a + 1) & (T.z >= b - 2)).sum()) * T.cell, 2)
                                                     for a, b in zip(y.h14, y.d60)]
        D[f"basin_{k}"], D[f"peak6h_{k}"], D[f"ew2_{k}"] = r.stage, pk.stage_max, r.ew2
        dv = r.storage_acft.iloc[-1] - r.storage_acft.iloc[0]
        flux = (r.inflow_acft - r.et_acft - r.tile_acft - r.overflow_acft - r.deep_acft).iloc[1:].sum()
        if abs(dv - flux) > 1: print("water balance check", k, round(dv - flux, 3))
        if k == v.grid: write_asc(os.path.join(v.out, f"communities_{k}.asc"), community_grid(T, r, gs), T)
        print(k, "done", flush=True)
    S = pd.DataFrame(S); S.to_csv(os.path.join(v.out, "scenario_summary.csv"), index=False)
    pd.concat(Y).rename_axis("year").to_csv(os.path.join(v.out, "yearly_levels.csv"))
    pd.DataFrame(D).round(2).rename_axis("DATE").to_csv(os.path.join(v.out, "daily_levels.csv"))
    print(S.T.to_string(header=False))
    if v.sensitivity:
        t = sensitivity(T, w, p, load_params(p1), gs, os.path.join(v.inputs, "weather_daily_2005-2026.csv"))
        t.to_csv(os.path.join(v.out, "sensitivity.csv")); print(t.to_string())
    if v.uncertainty:
        t, d = uncertainty(T, w, o, p, gs, v.grid); t = pd.concat([t, shortfall(d)]).rename_axis("measure")
        t.to_csv(os.path.join(v.out, f"uncertainty_{v.grid}.csv")); print(t.to_string())


if __name__ == "__main__":
    main()
