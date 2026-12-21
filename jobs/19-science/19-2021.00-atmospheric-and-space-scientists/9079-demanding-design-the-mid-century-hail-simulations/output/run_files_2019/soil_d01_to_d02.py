#!/usr/bin/env python3
"""Step 3: give the 3 km grid the soil that the 15 km run-up produced.

    python soil_d01_to_d02.py wrfrst_d01_2019-04-01_00:00:00 wrfinput_d02

real.exe fills wrfinput_d02 with raw ERA5 soil, so without this step the 3 km grid
ignores the run-up. The script replaces SMOIS, SH2O and TSLB on d02 land points.
Moisture comes from the nearest d01 land points with the same soil texture (within 60 km,
otherwise the nearest d01 land point). Soil temperature is adjusted for height, 6.5 K/km.
Snow, canopy water and all atmospheric fields are left as real.exe wrote them.
A copy of the original is kept as wrfinput_d02.era5soil. Needs numpy, scipy, netCDF4.
"""
import os, shutil, sys
import numpy as np
from scipy.spatial import cKDTree

LAPSE, REACH = 0.0065, 4.0          # K per m; search radius in d01 cells (60 km)
WATER_SOIL = 14                     # ISLTYP category for water


def parent_xy(ny, nx, ip, jp, ratio):
    """d01 mass-point coordinates (counting from 1) of every d02 mass point."""
    off = (ratio + 1) / 2.0
    x = ip + (np.arange(1, nx + 1) - off) / ratio
    y = jp + (np.arange(1, ny + 1) - off) / ratio
    return np.meshgrid(x, y)


def donors(land1, soil1, land2, soil2, x2, y2, k=4):
    """Indices (n, k) into the flattened d01 grid for each d02 land point."""
    ny, nx = land1.shape
    xx, yy = np.meshgrid(np.arange(1, nx + 1), np.arange(1, ny + 1))
    flat = np.arange(nx * ny).reshape(ny, nx)
    pts = np.column_stack([x2[land2], y2[land2]])
    tree = cKDTree(np.column_stack([xx[land1], yy[land1]]))
    out = np.repeat(flat[land1][tree.query(pts)[1]][:, None], k, axis=1)
    same = np.zeros(len(pts), bool)
    s2 = soil2[land2]
    for cat in np.unique(s2):
        src = land1 & (soil1 == cat)
        want = np.where(s2 == cat)[0]
        if not src.any():
            continue
        kk = min(k, int(src.sum()))
        dist, idx = cKDTree(np.column_stack([xx[src], yy[src]])).query(pts[want], k=kk)
        dist, idx = dist.reshape(len(want), kk), idx.reshape(len(want), kk)
        ok = dist[:, 0] <= REACH
        idx = np.where(dist <= REACH, idx, idx[:, :1])      # repeat nearest if others are far
        cand = flat[src][idx]
        if kk < k:
            cand = np.hstack([cand, np.repeat(cand[:, :1], k - kk, axis=1)])
        out[want[ok]] = cand[ok]
        same[want[ok]] = True
    return out, same


def transfer(d1, d2, ip, jp, ratio):
    """d1, d2: dicts of arrays (no Time dimension). Returns new SMOIS, SH2O, TSLB for d02."""
    land1 = (d1["XLAND"] < 1.5) & (d1["ISLTYP"] != WATER_SOIL)
    land2 = (d2["XLAND"] < 1.5) & (d2["ISLTYP"] != WATER_SOIL)
    ny, nx = land2.shape
    x2, y2 = parent_xy(ny, nx, ip, jp, ratio)
    if x2.max() > land1.shape[1] or y2.max() > land1.shape[0]:
        raise SystemExit("d02 does not fit inside d01: wrong pair of files")
    idx, same = donors(land1, d1["ISLTYP"], land2, d2["ISLTYP"], x2, y2)
    new = {v: d2[v].copy() for v in ("SMOIS", "SH2O", "TSLB")}
    for lev in range(new["SMOIS"].shape[0]):
        for v in ("SMOIS", "SH2O"):
            new[v][lev][land2] = d1[v][lev].ravel()[idx].mean(axis=1)
        t0 = d1["TSLB"][lev] + LAPSE * d1["HGT"]            # bring donors to sea level
        new["TSLB"][lev][land2] = t0.ravel()[idx].mean(axis=1) - LAPSE * d2["HGT"][land2]
    new["SH2O"] = np.minimum(new["SH2O"], new["SMOIS"])
    return new, land2, same


def main(rst, inp):
    from netCDF4 import Dataset
    names = ("XLAND", "ISLTYP", "HGT", "SMOIS", "SH2O", "TSLB")
    with Dataset(rst) as f:
        d1 = {v: np.array(f.variables[v][0]) for v in names}
    with Dataset(inp, "a") as f:
        if "SOIL_SOURCE" in f.ncattrs():
            raise SystemExit("wrfinput_d02 has already been changed. Nothing done.")
        stamp = lambda g: b"".join(np.array(g.variables["Times"][0]).astype("S1").tolist()).decode()
        with Dataset(rst) as g:
            if stamp(g) != stamp(f):
                raise SystemExit(f"Times differ: {stamp(g)} and {stamp(f)}. Nothing done.")
        shutil.copy2(inp, inp + ".era5soil")
        d2 = {v: np.array(f.variables[v][0]) for v in names}
        new, land, same = transfer(d1, d2, int(f.I_PARENT_START), int(f.J_PARENT_START), int(f.PARENT_GRID_RATIO))
        print(f"{land.sum()} land points, {100 * same.mean():.1f}% matched on soil texture")
        print("layer   ERA5 m3/m3   run-up m3/m3   ERA5 K   run-up K   (d02 land means)")
        for k in range(new["SMOIS"].shape[0]):
            print(f"{k + 1:5d} {d2['SMOIS'][k][land].mean():12.4f} {new['SMOIS'][k][land].mean():14.4f}"
                  f" {d2['TSLB'][k][land].mean():8.2f} {new['TSLB'][k][land].mean():10.2f}")
        for v, a in new.items():
            f.variables[v][0] = a
        f.setncattr("SOIL_SOURCE", os.path.basename(rst))


if __name__ == "__main__":
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    main(sys.argv[1], sys.argv[2])
