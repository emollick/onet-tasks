# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## correct\_marsh\_dem.py

[Open the file](output/correct_marsh_dem.py) · Python code, 18 KB

```
#!/usr/bin/env python3
"""
correct_marsh_dem.py - take the vegetation bias out of a marsh lidar DEM.

One island per run. Needs Python 3 with numpy, scipy, pandas, scikit-learn
and Pillow. See README.md for how to run it and what the outputs mean.

Method
  1. NDVI = (NIR - red) / (NIR + red) from the color-infrared photo, with a
     3 x 3 median filter to quiet single-cell noise without blurring creek edges.
  2. At every usable RTK shot, DEM minus RTK is how much too high the DEM reads.
  3. A rising curve (straight segments between the NDVI values in KNOTS) is
     fitted to that error. It is zero for bare ground and can never go negative.
  4. Sea lettuce is green but lies flat on the mud, so it must not be treated
     as grass. A logistic regression on NDVI and DEM height, trained on the
     ULVA shots against the rooted-plant shots, gives each cell a weight from
     0 (sea lettuce on a low flat) to 1 (rooted plants).
  5. New DEM = old DEM - weight * curve, only for cells inside the marsh limit
     that hold data. Every other cell is copied through unchanged.

The accuracy table is scored on held-out shots: the island is cut into 30 m
squares, and the shots in each square are predicted by a model fitted without
any shot from that square. The delivered DEM is fitted with all usable shots.
"""
import argparse
import json
import os
import re
import sys

import numpy as np
import pandas as pd
from PIL import Image
from PIL.TiffImagePlugin import ImageFileDirectory_v2
from scipy.optimize import nnls
from sklearn.linear_model import LogisticRegression

# ---------------------------------------------------------------- settings
MAX_VRMS_M = 0.030      # survey rule: use a shot only if FIX and vrms <= this
BLOCK_M = 30.0          # size of the squares held out together when scoring
KNOTS = np.array([0.10, 0.30, 0.45, 0.55, 0.65, 0.75])   # NDVI
SMOOTH = 0.01           # light damping of kinks in the curve
RULE_SHARPNESS = 3.0    # how crisply sea lettuce is split from grass
MIN_VEG_SHOTS = 30      # refuse to fit with fewer vegetated shots than this
MIN_ULVA_SHOTS = 4      # below this, use the stored sea lettuce rule
# Stored sea lettuce rule: log-odds of rooted plants = a + b*NDVI + c*DEM(m).
# Fitted to the 2026 Pettit and Long Tom shots together.
STORED_ULVA_RULE = (-12.14, 16.08, 15.96)

VEG = [("SPAL-T", "Smooth cordgrass, tall"),
       ("SPAL-S", "Smooth cordgrass, short"),
       ("SPPA", "Saltmeadow cordgrass"),
       ("DISP", "Saltgrass"),
       ("SALI", "Glasswort"),
       ("PHAU", "Common reed")]
OTHER = [("ULVA", "Sea lettuce on mud"), ("MUD", "Bare mud")]
VEG_CODES = [c for c, _ in VEG]
OTHER_CODES = [c for c, _ in OTHER]
NOT_MARSH = ["UPL", "BM"]

GEO_TAGS = (33550, 33922, 34264, 34735, 34736, 34737, 42112, 42113)


def stop(msg):
    sys.exit("STOPPED: " + msg)


def warn(msg):
    print("WARNING: " + msg)


# ------------------------------------------------------------- reading files
class Raster:
    """A north-up GeoTIFF read with Pillow."""

    def __init__(self, path):
        try:
            im = Image.open(path)
            self.a = np.array(im)
            self.tags = im.tag_v2
        except (OSError, AttributeError) as e:
            stop("cannot read %s as a TIFF (%s)" % (path, e))
        t = self.tags
        if 33550 not in t or 33922 not in t:
            stop(path + " has no simple georeferencing (tags 33550 and 33922).")
        i, j, _, x, y, _ = t[33922][:6]
        self.dx, self.dy = t[33550][0], t[33550][1]
        self.x0, self.y0 = x - i * self.dx, y + j * self.dy
        self.keys = {}
        k = t.get(34735, ())
        for n in range(4, len(k) - 3, 4):
            if k[n + 1] == 0:
                self.keys[k[n]] = k[n + 3]
        if self.keys.get(1025) == 2:        # coordinates refer to cell centers
            self.x0 -= self.dx / 2
            self.y0 += self.dy / 2
        self.epsg = self.keys.get(3072)

    def cell(self, x, y):
        """Row and column of the cell holding each point."""
        return (np.floor((self.y0 - np.asarray(y)) / self.dy).astype(int),
                np.floor((np.asarray(x) - self.x0) / self.dx).astype(int))


def read_rasters(dem_path, ortho_path):
    dem, ort = Raster(dem_path), Raster(ortho_path)
    if dem.a.ndim != 2 or dem.a.dtype != np.float32:
        stop("the DEM should be a single-band 32-bit float GeoTIFF.")
    if ort.a.ndim != 3 or ort.a.shape[2] < 3:
        stop("the photo should have three bands: near infrared, red, green.")
    if (dem.a.shape != ort.a.shape[:2]
            or abs(dem.x0 - ort.x0) > 0.01 or abs(dem.y0 - ort.y0) > 0.01
            or abs(dem.dx - ort.dx) > 1e-6 or abs(dem.dy - ort.dy) > 1e-6):
        stop("the photo and the DEM are not on the same grid. Ask the vendor "
             "for the photo averaged to the DEM cells, as in 2026.")
    if dem.epsg != ort.epsg:
        stop("the photo and the DEM are in different coordinate systems.")
    ok = np.isfinite(dem.a)
    if 42113 in dem.tags:
        nodata = float(str(dem.tags[42113]).strip("\x00 "))
        if np.isfinite(nodata):
            ok &= dem.a != np.float32(nodata)
    else:
        warn("the DEM does not declare an empty-cell value; assuming -9999.")
        ok &= dem.a != -9999
    return dem, ort, ok


def read_limit(path, site, dem):
    with open(path, encoding="utf-8") as f:
        gj = json.load(f)
    feats = gj["features"] if gj.get("type") == "FeatureCollection" else [gj]
    crs = str(gj.get("crs", {}).get("properties", {}).get("name", ""))
    m = re.search(r"(\d{4,6})$", crs)
    if m and dem.epsg and int(m.group(1)) != dem.epsg:
        stop("the marsh limit is in EPSG:%s but the DEM is in EPSG:%s."
             % (m.group(1), dem.epsg))
    mine = [f for f in feats if str((f.get("properties") or {}).get("site", "")
                                    ).strip().upper() == site]
    if not mine:
        stop('no polygon with site "%s" in %s.' % (site, path))
    mask = np.zeros(dem.a.shape, bool)
    for f in mine:
        g = f["geometry"]
        if g["type"] not in ("Polygon", "MultiPolygon"):
            stop("the marsh limit must be a polygon, not a " + g["type"])
        polys = [g["coordinates"]] if g["type"] == "Polygon" else g["coordinates"]
        for rings in polys:
            mask |= fill(rings, dem)
    if not mask.any():
        stop("the marsh limit does not overlap the DEM. It should be in the "
             "DEM's UTM meters, not longitude and latitude.")
    return mask


def fill(rings, dem):
    """Cells whose center is inside the polygon. Inner rings cut holes."""
    rows, cols = dem.a.shape
    xc = dem.x0 + (np.arange(cols) + 0.5) * dem.dx
    yc = dem.y0 - (np.arange(rows) + 0.5) * dem.dy
    cross = [[] for _ in range(rows)]
    for ring in rings:
        p = np.asarray(ring, float)[:, :2]
        for (xa, ya), (xb, yb) in zip(p, np.roll(p, -1, axis=0)):
            hit = np.nonzero((ya > yc) != (yb > yc))[0]
            for r in hit:
                cross[r].append(xa + (yc[r] - ya) * (xb - xa) / (yb - ya))
    out = np.zeros((rows, cols), bool)
    for r, xs in enumerate(cross):
        if xs:
            out[r] = np.searchsorted(np.sort(xs), xc, side="right") % 2 == 1
    return out


def read_shots(path, site, dem, ok, ndvi, inside):
    """Usable shots for this island, plus a plain count of what was left out."""
    s = pd.read_csv(path)
    need = ["pt_id", "site", "easting_m", "northing_m", "elev_navd88_m", "fix",
            "vrms_m", "cover"]
    miss = [c for c in need if c not in s.columns]
    if miss:
        stop("the shots file has no column named " + ", ".join(miss))
    for c in ("site", "fix", "cover"):
        s[c] = s[c].astype(str).str.strip().str.upper()
    s["pt_id"] = s.pt_id.astype(str).str.strip()
    s = s[s.site == site].reset_index(drop=True)
    if s.empty:
        stop('no shots with site "%s" in %s.' % (site, path))
    s["status"] = "used"

    def drop(which, why):
        s.loc[which & (s.status == "used"), "status"] = why

    drop(s.cover.isin(NOT_MARSH), "benchmark or upland")
    unknown = ~s.cover.isin(VEG_CODES + OTHER_CODES + NOT_MARSH)
    if unknown.any():
        warn("shots left out, cover code not recognized: "
             + ", ".join(sorted(s.cover[unknown].unique())))
        drop(unknown, "unknown cover code")
    drop((s.fix != "FIX") | ~(s.vrms_m <= MAX_VRMS_M),
         "not FIX or vrms over %.3f m" % MAX_VRMS_M)
    drop(s[["easting_m", "northing_m", "elev_navd88_m"]].isna().any(axis=1),
         "missing coordinate or height")

    # A repeat is the same spot measured twice, so it would count that spot
    # twice. Keep the first usable one of each set.
    origin = {}
    rem = s["remarks"].fillna("") if "remarks" in s.columns else [""] * len(s)
    for pid, text in zip(s.pt_id, rem):
        m = re.search(r"repeat of\s+(\S+)", str(text), re.I)
        origin[pid] = m.group(1).strip(".,;") if m else pid
    for pid in origin:
        seen = {pid}
        while origin[pid] in origin and origin[origin[pid]] != origin[pid] \
                and origin[pid] not in seen:
            seen.add(origin[pid])
            origin[pid] = origin[origin[pid]]
    spot = s.pt_id.map(origin)
    used = s.status == "used"
    drop(used & spot.where(used).duplicated(), "repeat of a shot already used")

    r, c = dem.cell(s.easting_m.fillna(-1e9), s.northing_m.fillna(-1e9))
    on = (r >= 0) & (r < dem.a.shape[0]) & (c >= 0) & (c < dem.a.shape[1])
    if not on[(s.status == "used").values].any():
        stop("none of the shots fall on the DEM. Check the coordinates.")
    drop(~pd.Series(on), "off the DEM")
    r, c = np.where(on, r, 0), np.where(on, c, 0)
    drop(pd.Series(~ok[r, c]), "on an empty DEM cell")
    drop(pd.Series(~np.isfinite(ndvi[r, c])), "no photo at this cell")

    s["dem_m"] = np.where(on & ok[r, c], dem.a[r, c].astype(float), np.nan)
    s["ndvi"] = np.where(on, ndvi[r, c], np.nan)
    s["inside_limit"] = on & inside[r, c]
    s["err_before_m"] = s.dem_m - s.elev_navd88_m
    return s


def ndvi_filtered(ort, ok):
    """NDVI with a 3 x 3 median, ignoring empty (water) cells."""
    nir, red = ort.a[..., 0].astype(float), ort.a[..., 1].astype(float)
    total = nir + red
    v = np.where(ok & (total > 0), (nir - red) / np.where(total > 0, total, 1), np.nan)
    p = np.pad(v, 1, constant_values=np.nan)
    rows, cols = v.shape
    near = np.stack([p[i:i + rows, j:j + cols] for i in range(3) for j in range(3)])
    out = np.full(v.shape, np.nan)
    has = np.isfinite(v)
    out[has] = np.nanmedian(near[:, has], axis=0)
    return out


# -------------------------------------------------------------------- model
class Model:
    def fit(self, ndvi, dem, err, cover):
        self.rule, self.stored = self._fit_rule(ndvi, dem, cover)
        w = self.weight(ndvi, dem)
        A = self._segments(ndvi) * w[:, None]
        slope = np.diag(1 / np.diff(KNOTS))
        damp = SMOOTH * np.sqrt(len(err)) * np.diff(slope, axis=0)
        self.rise, _ = nnls(np.vstack([A, damp]),
                            np.concatenate([err, np.zeros(len(damp))]))
        return self

    @staticmethod
    def _fit_rule(ndvi, dem, cover):
        lettuce = cover == "ULVA"
        if lettuce.sum() < MIN_ULVA_SHOTS:
            return STORED_ULVA_RULE, True
        k = lettuce | np.isin(cover, VEG_CODES)
        X = np.column_stack([ndvi[k], dem[k]])
        m, sd = X.mean(axis=0), X.std(axis=0)
        sd = sd / RULE_SHARPNESS
        lr = LogisticRegression(class_weight="balanced")
        lr.fit((X - m) / sd, (~lettuce[k]).astype(int))
        b = lr.coef_[0] / sd
        return (float(lr.intercept_[0] - (b * m).sum()), float(b[0]), float(b[1])), False

    @staticmethod
    def _segments(ndvi):
        return np.clip((ndvi[:, None] - KNOTS[:-1]) / np.diff(KNOTS), 0, 1)

    def weight(self, ndvi, dem):
        a, b, c = self.rule
        return 1 / (1 + np.exp(-np.clip(a + b * ndvi + c * dem, -50, 50)))

    def predict(self, ndvi, dem):
        return (self._segments(ndvi) @ self.rise) * self.weight(ndvi, dem)


def arrays(t):
    return (t.ndvi.values.astype(float), t.dem_m.values.astype(float),
            t.err_before_m.values.astype(float), t.cover.values.astype(str))


def held_out(t):
    """Correction at each shot from a model that never saw its 30 m square."""
    n, z, e, c = arrays(t)
    sq = (np.floor(t.easting_m / BLOCK_M).astype(int).astype(str) + "_"
          + np.floor(t.northing_m / BLOCK_M).astype(int).astype(str)).values
    out = np.zeros(len(t))
    for s in np.unique(sq):
        h = sq == s
        out[h] = Model().fit(n[~h], z[~h], e[~h], c[~h]).predict(n[h], z[h])
    return out


# ------------------------------------------------------------------ outputs
def accuracy_table(t, site):
    """t: usable shots inside the marsh limit. Errors are DEM minus RTK."""
    rms = lambda v: float(np.sqrt(np.mean(np.square(v))))
    rows = []

    def add(code, name, g):
        b, a = g.err_before_m.values * 100, g.err_after_m.values * 100
        if len(g):
            v = ["%.1f" % (x + 0.0) for x in
                 (b.mean(), np.round(a.mean(), 1), rms(b), rms(a))]
        else:
            v = [""] * 4
        rows.append([site, code, name, len(g)] + v)

    for code, name in VEG:
        add(code, name, t[t.cover == code])
    add("ALL_VEG", "All vegetated shots (six types above)", t[t.cover.isin(VEG_CODES)])
    for code, name in OTHER:
        add(code, name, t[t.cover == code])
    return pd.DataFrame(rows, columns=[
        "site", "cover_code", "cover", "n_shots",
        "mean_error_before_cm", "mean_error_after_cm",
        "rmse_before_cm", "rmse_after_cm"])


def write_dem(path, data, src):
    """Same grid, data type and georeferencing tags as the source DEM."""
    info = ImageFileDirectory_v2()
    for tag in GEO_TAGS:
        if tag in src.tags:
            info.tagtype[tag] = src.tags.tagtype[tag]
            info[tag] = src.tags[tag]
    Image.fromarray(data).save(path, format="TIFF", tiffinfo=info)
    back = Raster(path)
    if back.a.tobytes() != data.tobytes() or any(
            src.tags.get(k) != back.tags.get(k) for k in GEO_TAGS):
        stop("the corrected DEM did not read back correctly from " + path)


def main():
    ap = argparse.ArgumentParser(
        description="Correct one island's marsh lidar DEM for vegetation.")
    ap.add_argument("--site", required=True, help="island code, e.g. PET")
    ap.add_argument("--dem", required=True, help="lidar DEM (GeoTIFF)")
    ap.add_argument("--ortho", required=True, help="color-infrared photo (GeoTIFF)")
    ap.add_argument("--shots", required=True, help="RTK shots (CSV)")
    ap.add_argument("--limit", required=True, help="marsh limit (GeoJSON)")
    ap.add_argument("--outdir", default=".", help="folder for the results")
    ap.add_argument("--shot-list", action="store_true",
                    help="also write every shot with its held-out error")
    a = ap.parse_args()
    site = a.site.strip().upper()
    for p in (a.dem, a.ortho, a.shots, a.limit):
        if not os.path.isfile(p):
            stop("file not found: " + p)

    dem, ort, ok = read_rasters(a.dem, a.ortho)
    inside = read_limit(a.limit, site, dem)
    ndvi = ndvi_filtered(ort, ok)
    shots = read_shots(a.shots, site, dem, ok, ndvi, inside)
    use = shots[shots.status == "used"].copy()

    print("Island %s" % site)
    print("Shots in file: %d" % len(shots))
    for why, n in shots.status.value_counts().items():
        print("  %4d  %s" % (n, why))

    nveg = int(use.cover.isin(VEG_CODES).sum())
    if nveg < MIN_VEG_SHOTS:
        stop("only %d usable vegetated shots; at least %d are needed."
             % (nveg, MIN_VEG_SHOTS))

    use["err_after_m"] = use.err_before_m - np.where(use.inside_limit, held_out(use), 0)
    model = Model().fit(*arrays(use))
    if model.stored:
        warn("fewer than %d usable sea lettuce (ULVA) shots, so the stored 2026 "
             "rule was used to tell it from grass. Check the low flats."
             % MIN_ULVA_SHOTS)

    todo = inside & ok & np.isfinite(ndvi)
    nophoto = int((inside & ok & ~np.isfinite(ndvi)).sum())
    if nophoto:
        warn("%d marsh cells have no photo and were left as they were." % nophoto)
    corr = np.zeros(dem.a.shape)
    corr[todo] = model.predict(ndvi[todo], dem.a[todo].astype(float))
    new = dem.a.copy()
    new[todo] = (dem.a[todo] - corr[todo]).astype(np.float32)

    scored = use[use.inside_limit]
    table = accuracy_table(scored, site)
    few = [c for c, n in zip(table.cover_code, table.n_shots) if n < 5]
    if few:
        warn("fewer than 5 scored shots for %s; treat those rows with care."
             % ", ".join(few))

    os.makedirs(a.outdir, exist_ok=True)
    stem = os.path.splitext(os.path.basename(a.dem))[0]
    out_dem = os.path.join(a.outdir, stem + "_vegcorrected.tif")
    out_csv = os.path.join(a.outdir, site + "_accuracy.csv")
    write_dem(out_dem, new, dem)
    table.to_csv(out_csv, index=False)

    print("\nCorrection by NDVI (before the sea lettuce weight):")
    print("  " + "  ".join("%.2f: %.0f cm" % (k, v * 100) for k, v in
                           zip(KNOTS, np.concatenate([[0], np.cumsum(model.rise)]))))
    moved = new != dem.a
    print("Cells inside the limit with data: %d; lowered: %d, by %.1f cm on "
          "average and %.1f cm at most"
          % ((inside & ok).sum(), moved.sum(), corr[moved].mean() * 100,
             corr[moved].max() * 100))
    off = int((~use.inside_limit).sum())
    print("\nHeld-out accuracy, cm, DEM minus RTK (%d shots inside the limit%s)"
          % (len(scored), "; %d outside it not scored" % off if off else ""))
    print(table.drop(columns=["site", "cover"]).to_string(index=False))
    rm = float(table.loc[table.cover_code == "ALL_VEG", "rmse_after_cm"].iloc[0])
    print("\nVegetated RMSE after correction: %.1f cm, %s the 10 cm target."
          % (rm, "meets" if rm <= 10 else "DOES NOT MEET"))
    print("Wrote %s\nWrote %s" % (out_dem, out_csv))
    if a.shot_list:
        shots["err_after_m"] = use.err_after_m
        p = os.path.join(a.outdir, site + "_shots.csv")
        shots[["pt_id", "cover", "easting_m", "northing_m", "elev_navd88_m",
               "dem_m", "ndvi", "inside_limit", "status", "err_before_m",
               "err_after_m"]].round(3).to_csv(p, index=False)
        print("Wrote " + p)


if __name__ == "__main__":
    main()
```

## LTM\_2026\_lidar\_dem\_1m\_vegcorrected.tif

[Open the file](output/LTM_2026_lidar_dem_1m_vegcorrected.tif) · picture, 532 KB

Picture, 400 x 340 pixels (532 KB).

## LTM\_accuracy.csv

[Open the file](output/LTM_accuracy.csv) · CSV table, 1 KB

| site | cover\_code | cover | n\_shots | mean\_error\_before\_cm | mean\_error\_after\_cm | rmse\_before\_cm | rmse\_after\_cm |
|---|---|---|---|---|---|---|---|
| LTM | SPAL-T | Smooth cordgrass, tall | 26 | 31.6 | 0.4 | 32.6 | 5.7 |
| LTM | SPAL-S | Smooth cordgrass, short | 16 | 15.1 | 2.0 | 15.8 | 5.1 |
| LTM | SPPA | Saltmeadow cordgrass | 28 | 19.6 | -1.5 | 20.6 | 6.1 |
| LTM | DISP | Saltgrass | 11 | 14.6 | -0.5 | 15.7 | 5.4 |
| LTM | SALI | Glasswort | 6 | 7.1 | -1.4 | 7.7 | 3.8 |
| LTM | PHAU | Common reed | 14 | 49.4 | 1.7 | 49.7 | 5.8 |
| LTM | ALL\_VEG | All vegetated shots (six types above) | 101 | 24.8 | 0.1 | 28.4 | 5.6 |
| LTM | ULVA | Sea lettuce on mud | 9 | 0.7 | 0.6 | 2.8 | 2.8 |
| LTM | MUD | Bare mud | 15 | 3.4 | 3.4 | 7.1 | 7.1 |

## PET\_2026\_lidar\_dem\_1m\_vegcorrected.tif

[Open the file](output/PET_2026_lidar_dem_1m_vegcorrected.tif) · picture, 647 KB

Picture, 460 x 360 pixels (647 KB).

## PET\_accuracy.csv

[Open the file](output/PET_accuracy.csv) · CSV table, 1 KB

| site | cover\_code | cover | n\_shots | mean\_error\_before\_cm | mean\_error\_after\_cm | rmse\_before\_cm | rmse\_after\_cm |
|---|---|---|---|---|---|---|---|
| PET | SPAL-T | Smooth cordgrass, tall | 26 | 31.1 | 0.5 | 31.7 | 6.3 |
| PET | SPAL-S | Smooth cordgrass, short | 34 | 14.8 | 0.8 | 15.8 | 4.4 |
| PET | SPPA | Saltmeadow cordgrass | 28 | 18.3 | -2.6 | 18.8 | 4.0 |
| PET | DISP | Saltgrass | 10 | 14.8 | -0.2 | 15.4 | 3.8 |
| PET | SALI | Glasswort | 10 | 6.6 | 0.1 | 7.6 | 3.6 |
| PET | PHAU | Common reed | 16 | 47.3 | 2.1 | 47.7 | 6.4 |
| PET | ALL\_VEG | All vegetated shots (six types above) | 124 | 22.5 | 0.0 | 26.0 | 5.0 |
| PET | ULVA | Sea lettuce on mud | 7 | 2.6 | 2.5 | 3.7 | 3.7 |
| PET | MUD | Bare mud | 16 | 3.0 | 3.0 | 4.2 | 4.2 |

## README.md

[Open the file](output/README.md) · text, 5 KB

# Marsh DEM vegetation correction

`correct_marsh_dem.py` lowers a lidar DEM where plants kept the laser off the ground. It works on one island per run, using that island's infrared photo, RTK shots and marsh limit.

## Running it

You need Python 3 with numpy, scipy, pandas, scikit-learn and Pillow. Each run takes a few seconds.

Put the script and the data files in one folder, open a terminal there, and type this on one line:

```
python correct_marsh_dem.py --site PET --dem PET_2026_lidar_dem_1m.tif --ortho PET_2026_ortho_cir_1m.tif --shots 2026_rtk_survey_points.csv --limit marsh_limits_2026.geojson --outdir results
```

For Long Tom, change `PET` to `LTM` in all three places. If `python` is not recognized, try `python3` (Mac, Linux) or `py` (Windows).

| Option | What to give it |
|---|---|
| `--site` | Island code, as written in the `site` column of the shots and the `site` attribute of the marsh limit |
| `--dem` | Lidar DEM |
| `--ortho` | Color-infrared photo on the same grid as the DEM |
| `--shots` | RTK shots. One file can hold several islands |
| `--limit` | Marsh limit. One file can hold several islands |
| `--outdir` | Folder for the results. It is created if needed, and earlier results with the same names are replaced |
| `--shot-list` | Optional. Also writes `<site>_shots.csv`: every shot, whether it was used and why not, and its error before and after |

## What you get

**`<DEM name>_vegcorrected.tif`** has the same grid, coordinates and -9999 empty cells as the original. Cells outside the marsh limit, including the spoil mound, are copied unchanged.

**`<site>_accuracy.csv`** is the table for the grant report. Errors are DEM minus RTK, in centimeters, so a positive number means the DEM reads too high.

- `ALL_VEG` is the line to compare with the 10 cm target. It covers the six rooted plant types. Sea lettuce and bare mud have their own rows and are not in it.
- The "after" figures are on shots the correction had not seen. The island is cut into 30 m squares, and each square's shots are scored by a fit made without them. The delivered DEM is then fitted with every usable shot, so if you sample it at the shots you will get slightly smaller errors than the table shows.

## Which shots count

| | Pettit | Long Tom |
|---|---|---|
| Shots in the file | 169 | 147 |
| Benchmark checks and upland shrub | 9 | 5 |
| Not FIX, or `vrms_m` over 0.030 | 6 | 5 |
| Repeats of a shot already used | 6 | 6 |
| **Used to fit** | **148** | **131** |
| Bare mud outside the marsh limit, not scored | 1 | 6 |
| **Scored in the table** | **147** | **125** |
| of which vegetated | 124 | 101 |

Repeats are left out because they would count the same spot twice. If the original shot fails the quality rule and its repeat passes, the repeat is used.

## How it works

1. Greenness (NDVI) is calculated from the near-infrared and red bands, with light smoothing.
2. At each shot, the DEM minus the RTK height shows how much too high the DEM reads. A curve is fitted to that error against NDVI. It starts at zero for bare ground and can only rise.
3. Sea lettuce looks green but lies flat, so it must not be lowered like grass. The routine learns from the ULVA shots to recognize it by its moderate NDVI and low elevation.
4. The correction is subtracted inside the marsh limit only.

Both islands gave nearly the same curve:

| NDVI | 0.10 or less | 0.30 | 0.45 | 0.55 | 0.65 | 0.75 or more |
|---|---|---|---|---|---|---|
| Pettit, lowered by | 0 cm | 6 cm | 15 cm | 21 cm | 34 cm | 52 cm |
| Long Tom, lowered by | 0 cm | 7 cm | 15 cm | 21 cm | 36 cm | 52 cm |

## For the new islands

- **Shots:** the routine stops if an island has fewer than 30 usable vegetated shots. Aim for at least 10 in each plant type, spread over the island. It uses the same column names and cover codes as 2026.
- **Sea lettuce:** take at least 5 ULVA shots wherever it is present. With fewer than 4 usable ones, the routine falls back on a rule learned from the 2026 islands and prints a warning.
- **Low cordgrass:** take some shots in the lowest grass at the marsh edge. That is where grass and sea lettuce are hardest to tell apart.
- **Photo:** ask the vendor for the same product as 2026: near infrared, red, green, in surface reflectance, averaged to the DEM grid, flown with the lidar.
- **Read the last lines on screen.** They say whether the vegetated RMSE meets 10 cm. A line starting `WARNING` needs a look; one starting `STOPPED` says what to fix, and no DEM or table was written.

## Limits

- The 5 to 6 cm RMSE is typical error. Individual cells can be off by more: 15 of the 225 vegetated shots missed by over 10 cm, and the worst by 17 cm. Averages over a planting area are safer than single cells.
- Saltmeadow cordgrass comes out slightly low on average (2.6 cm on Pettit, 1.5 cm on Long Tom).
- In the lowest grass, below about 0.5 m in the original DEM, the correction may be a few centimeters short. Only five shots, all on Long Tom, test it there.
- Bare mud is left alone, so its existing error stays. Three creek-bank mud shots on Long Tom read 12 to 17 cm high both before and after.
- There is a step in the corrected DEM at the marsh limit around the spoil mound, because the shrubs inside it are not corrected.
