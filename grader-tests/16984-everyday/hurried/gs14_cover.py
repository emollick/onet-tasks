"""GS-14 reclamation vegetation cover: two reflectance maps + parcel layer ->
cover workbook and class raster.

    python gs14_cover.py SVB_20261112 --in FLIGHT_FOLDER --out RESULTS_FOLDER

Limits are in gs14_settings.toml. See README.txt.
Needs numpy, scipy, shapely, Pillow and openpyxl.
"""
import argparse
import json
import math
import re
import sys
import tomllib
from datetime import date, datetime, timedelta
from pathlib import Path

import numpy as np
import openpyxl
import shapely
from openpyxl.styles import Alignment, Font, PatternFill
from PIL import Image, TiffImagePlugin
from scipy import ndimage
from shapely.geometry import shape

Image.MAX_IMAGE_PIXELS = None       # flights can be large
OUTSIDE, BARE, SPARSE, ESTABLISHED, UNCLASSIFIED = 0, 1, 2, 3, 4


class Stop(Exception):
    """A problem the operator has to deal with; the message is shown as is."""


# ---------------------------------------------------------------- settings
def load_settings(path):
    try:
        s = tomllib.loads(path.read_text(encoding="utf-8-sig"))
    except FileNotFoundError:
        raise Stop(f"Settings file not found: {path}")
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as e:
        raise Stop(f"Settings file {path.name} cannot be read: {e}")
    try:
        s["procedure"], s["sites"], s["maps"]["epsg"], s["maps"]["nodata"]
        s["areas"]["min_patch_m2"], s["status"]["min_classified_pct"]
        s["status"]["spot_repair_acres"], s["classes"]["min_nir_reflectance"]
        if s["maps"]["reflectance_scale"] <= 0 or s["areas"]["m2_per_acre"] <= 0:
            raise Stop("Settings: reflectance_scale and m2_per_acre must be above 0.")
        for q in s["seasons"]:
            if not q["sparse_from"] < q["established_from"]:
                raise Stop(f"Settings: in season {q['name']}, sparse_from must be below established_from.")
        day = date(2024, 1, 1)      # leap year, so 29 February is tested
        while day.year == 2024:
            n = sum(in_season(day, q) for q in s["seasons"])
            if n != 1:
                raise Stop(f"Settings: {day:%d %B} falls in {n} seasons; it must fall in exactly one.")
            day += timedelta(1)
        s["targets"].sort(key=lambda t: t["from_month"])
        [t["cover_pct"] for t in s["targets"]]
    except KeyError as e:
        raise Stop(f"Settings file {path.name} is missing {e}.")
    return s


def in_season(day, q):
    d, a, b = day.strftime("%m-%d"), q["first_day"], q["last_day"]
    return a <= d <= b if a <= b else (d >= a or d <= b)


# ---------------------------------------------------------------- inputs
def read_band(path):
    """Pixels plus grid description of a single-band GeoTIFF."""
    try:
        with Image.open(path) as im:
            tags, mode, frames = dict(im.tag_v2), im.mode, getattr(im, "n_frames", 1)
            pixels = np.array(im)
    except Exception as e:
        raise Stop(f"{path.name} cannot be read as a GeoTIFF ({e}).")
    if frames != 1 or pixels.ndim != 2 or not mode.startswith("I;16"):
        raise Stop(f"{path.name} is not a single-band unsigned 16-bit map.")
    scale, tie, keys = tags.get(33550), tags.get(33922), tags.get(34735)
    if not (scale and tie and keys):
        raise Stop(f"{path.name} has no usable georeferencing (origin, pixel size or coordinate system missing).")
    geo = {keys[i]: keys[i + 3] for i in range(4, len(keys) - 3, 4) if keys[i + 1] == 0}
    dx, dy = scale[0], scale[1]
    x0, y0 = tie[3] - tie[0] * dx, tie[4] + tie[1] * dy
    if geo.get(1025) == 2:          # tie point refers to a pixel center
        x0, y0 = x0 - dx / 2, y0 + dy / 2
    return {"pixels": pixels, "size": (pixels.shape[1], pixels.shape[0]), "origin": (x0, y0),
            "pixel": (dx, dy), "epsg": geo.get(3072),
            "geotags": {t: tags[t] for t in (33550, 33922, 34735, 34736, 34737) if t in tags}}


def check_pair(folder, flight, epsg):
    """Section 3.1."""
    paths = {b: folder / f"{flight}_{b}.tif" for b in ("red", "nir")}
    missing = [p.name for p in paths.values() if not p.is_file()]
    if missing:
        raise Stop(f"Flight {flight} FAILS the section 3.1 check. Return it to the processing queue.\n"
                   f"  - not found in {folder}: {', '.join(missing)}")
    red, nir = read_band(paths["red"]), read_band(paths["nir"])
    why = []
    for key, label, tol in (("size", "size (columns, rows)", 0), ("origin", "origin", 1e-3), ("pixel", "pixel size", 1e-6)):
        if any(abs(a - b) > tol for a, b in zip(red[key], nir[key])):
            why.append(f"{label} differs: red {red[key]}, nir {nir[key]}")
    for name, b in (("red", red), ("nir", nir)):
        if b["epsg"] != epsg:
            why.append(f"{name} coordinate system is EPSG:{b['epsg'] or 'unknown'}, not EPSG:{epsg}")
    if why:
        raise Stop(f"Flight {flight} FAILS the section 3.1 check. Return it to the processing queue.\n"
                   + "\n".join("  - " + w for w in why))
    return red, nir


def read_parcels(path, epsg, warn):
    if not path.is_file():
        raise Stop(f"Parcel layer not found: {path}")
    try:
        layer = json.loads(path.read_text(encoding="utf-8-sig"))
        features = layer["features"]
    except (ValueError, KeyError) as e:
        raise Stop(f"{path.name} cannot be read as GeoJSON ({e}).")
    crs = str(((layer.get("crs") or {}).get("properties") or {}).get("name", ""))
    if not re.search(rf"\b{epsg}$", crs):
        raise Stop(f"{path.name} is in '{crs or 'no stated coordinate system'}', not EPSG:{epsg}.")
    parcels, exclusions, seen = [], [], set()
    for f in features:
        p = f["properties"]
        fid, kind = str(p.get("feat_id") or "").strip(), str(p.get("feat_type") or "").strip().upper()
        if kind not in ("PARCEL", "EXCLUSION"):
            raise Stop(f"{path.name}: feature {fid or '?'} has feat_type '{kind}'; PARCEL or EXCLUSION expected.")
        if not f.get("geometry"):
            raise Stop(f"{path.name}: feature {fid or '?'} has no outline.")
        geom = shape(f["geometry"])
        if not geom.is_valid:
            warn(f"{fid}: outline crosses itself and was repaired; have Reclamation check it.")
            geom = shapely.make_valid(geom)
        if kind == "EXCLUSION":
            exclusions.append(geom)
            continue
        if not fid or fid in seen:
            raise Stop(f"{path.name}: parcel number '{fid}' is blank or used twice.")
        seen.add(fid)
        days = {}
        for k in ("seeded_dt", "release_dt"):
            v = str(p.get(k) or "").strip()
            try:
                days[k] = date.fromisoformat(v[:10].replace("/", "-")) if v else None
            except ValueError:
                raise Stop(f"{path.name}: {fid} {k} '{v}' is not a YYYY-MM-DD date.")
        parcels.append({"id": fid, "geom": geom, "seeded": days["seeded_dt"], "released": days["release_dt"]})
    parcels.sort(key=lambda p: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", p["id"])])
    return parcels, exclusions


# ---------------------------------------------------------------- procedure
def classify(red, nir, season, s):
    """Section 3.2. Returns the class of every pixel and its NDVI."""
    m = s["maps"]
    r, n = (b["pixels"].astype(np.float64) / m["reflectance_scale"] for b in (red, nir))
    bad = (red["pixels"] == m["nodata"]) | (nir["pixels"] == m["nodata"]) | (n < s["classes"]["min_nir_reflectance"]) | (n + r == 0)
    ndvi = np.divide(n - r, n + r, out=np.zeros_like(n), where=~bad)
    cls = np.where(ndvi < season["sparse_from"], BARE, np.where(ndvi < season["established_from"], SPARSE, ESTABLISHED))
    cls[bad] = UNCLASSIFIED
    return cls.astype(np.uint8), ndvi


def inside(geom, x0, y0, dx, dy, shape_):
    """True where the pixel center is inside geom."""
    out = np.zeros(shape_, bool)
    if geom.is_empty:
        return out
    a, b, c, d = geom.bounds
    c0, c1 = max(0, math.floor((a - x0) / dx)), min(shape_[1], math.ceil((c - x0) / dx) + 1)
    r0, r1 = max(0, math.floor((y0 - d) / dy)), min(shape_[0], math.ceil((y0 - b) / dy) + 1)
    if c0 < c1 and r0 < r1:
        xs, ys = np.meshgrid(x0 + (np.arange(c0, c1) + 0.5) * dx, y0 - (np.arange(r0, r1) + 0.5) * dy)
        out[r0:r1, c0:c1] = shapely.contains_xy(geom, xs, ys)
    return out


def months(start, end):
    return (end.year - start.year) * 12 + end.month - start.month - (end.day < start.day)


def figures(mask, cls, ndvi, px, s):
    ac = px / s["areas"]["m2_per_acre"]
    c = np.bincount(cls[mask], minlength=5)
    good = int(c[BARE] + c[SPARSE] + c[ESTABLISHED])
    total = int(mask.sum())
    return {"acres": total * ac, "classified": 100 * good / total if total else 0.0,
            "ndvi": float(ndvi[mask & (cls != UNCLASSIFIED)].mean()) if good else None,
            "bare": c[BARE] * ac, "sparse": c[SPARSE] * ac, "est": c[ESTABLISHED] * ac,
            "cover": 100 * (c[ESTABLISHED] + 0.5 * c[SPARSE]) / good if good else None}


def find_patches(pid, mask, cls, x0, y0, dx, dy, s):
    """Section 3.5."""
    lab, n = ndimage.label(mask & (cls == BARE), structure=np.ones((3, 3)))
    sizes = np.bincount(lab.ravel(), minlength=n + 1)
    found = []
    for i, box in enumerate(ndimage.find_objects(lab), 1):
        m2 = sizes[i] * dx * dy
        if m2 >= s["areas"]["min_patch_m2"] - 1e-6:
            r, c = np.nonzero(lab[box] == i)
            found.append({"m2": m2, "e": x0 + (box[1].start + c.mean() + 0.5) * dx,
                          "n": y0 - (box[0].start + r.mean() + 0.5) * dy})
    found.sort(key=lambda p: (-p["m2"], -p["n"], p["e"]))
    for k, p in enumerate(found, 1):
        p.update(id=f"{pid}-B{k:02d}", parcel=pid, acres=p["m2"] / s["areas"]["m2_per_acre"])
    return found


def status(f, target, largest, s):
    """Section 3.6, on unrounded figures."""
    if f["classified"] < s["status"]["min_classified_pct"]:
        return "RE-FLY"
    if target is None:
        return "NEW"
    if f["cover"] < target:
        return "BELOW"
    return "SPOT REPAIR" if largest >= s["status"]["spot_repair_acres"] else "MEETS"


def process(flight, flown, folder, parcel_path, s, warn):
    red, nir = check_pair(folder, flight, s["maps"]["epsg"])
    parcels, exclusions = read_parcels(parcel_path, s["maps"]["epsg"], warn)
    season = next(q for q in s["seasons"] if in_season(flown, q))
    report = [p for p in parcels if p["seeded"] and p["seeded"] <= flown
              and (p["released"] is None or p["released"] > flown)]
    if not report:
        raise Stop(f"No parcel in {parcel_path.name} is reportable on {flown}.")
    cls, ndvi = classify(red, nir, season, s)
    (x0, y0), (dx, dy), (h, w) = red["origin"], red["pixel"], cls.shape

    # Ground the flight did not reach counts as no data, so extend the working
    # grid to take in every reported parcel.
    b = np.array([p["geom"].bounds for p in report])
    left, top = (max(0, math.ceil(v)) for v in ((x0 - b[:, 0].min()) / dx, (b[:, 3].max() - y0) / dy))
    right = max(0, math.ceil((b[:, 2].max() - x0) / dx) - w)
    bottom = max(0, math.ceil((y0 - b[:, 1].min()) / dy) - h)
    if (h + top + bottom) * (w + left + right) > 20 * h * w + 10**7:
        raise Stop(f"The parcels in {parcel_path.name} lie far outside flight {flight}. Check that site and layer match.")
    pad = ((top, bottom), (left, right))
    cls, ndvi = np.pad(cls, pad, constant_values=UNCLASSIFIED), np.pad(ndvi, pad)
    gx, gy = x0 - left * dx, y0 + top * dy

    excluded = np.zeros(cls.shape, bool)
    for g in exclusions:
        excluded |= inside(g, gx, gy, dx, dy, cls.shape)
    in_flight = np.zeros(cls.shape, bool)
    in_flight[top:top + h, left:left + w] = True

    site, rows, patches = np.zeros(cls.shape, bool), [], []
    for p in report:
        mask = inside(p["geom"], gx, gy, dx, dy, cls.shape) & ~excluded
        if not mask.any():
            warn(f"{p['id']}: no reportable pixels; the exclusions cover the whole parcel.")
        if (mask & ~in_flight).any():
            warn(f"{p['id']}: {(mask & ~in_flight).sum()} pixels lie outside the flight and count as Unclassified.")
        if (mask & site).any():
            warn(f"{p['id']}: overlaps another parcel by {(mask & site).sum()} pixels; counted in both, once in SITE.")
        site |= mask
        f = figures(mask, cls, ndvi, dx * dy, s)
        found = find_patches(p["id"], mask, cls, gx, gy, dx, dy, s)
        age = months(p["seeded"], flown)
        target = next((t["cover_pct"] for t in reversed(s["targets"]) if age >= t["from_month"]), None)
        largest = found[0]["acres"] if found else 0.0
        rows.append(f | {"id": p["id"], "seeded": p["seeded"], "age": age, "target": target, "patches": len(found),
                         "largest": largest, "status": status(f, target, largest, s)})
        patches += found
    rows.append(figures(site, cls, ndvi, dx * dy, s) | {
        "id": "SITE", "seeded": None, "age": None, "target": None, "patches": len(patches),
        "largest": max((p["acres"] for p in patches), default=0.0), "status": None})
    out = np.where(site, cls, OUTSIDE).astype(np.uint8)[top:top + h, left:left + w]
    return season["name"], rows, patches, out, red["geotags"]


# ---------------------------------------------------------------- products
PARCEL_COLS = [  # heading, key, width, number format, decimals
    ("Parcel", "id", 9, None, None), ("Seeded", "seeded", 12, "yyyy-mm-dd", None), ("Age (mo)", "age", 8, "0", None),
    ("Target cover %", "target", 10, "General", None), ("Reportable ac", "acres", 11, "0.00", 2),
    ("Classified %", "classified", 11, "0.0", 1), ("Mean NDVI", "ndvi", 9, "0.000", 3), ("Bare ac", "bare", 8, "0.00", 2),
    ("Sparse ac", "sparse", 9, "0.00", 2), ("Established ac", "est", 12, "0.00", 2), ("Cover %", "cover", 9, "0.0", 1),
    ("Bare patches", "patches", 9, "0", None), ("Largest patch ac", "largest", 10, "0.00", 2), ("Status", "status", 14, None, None)]
PATCH_COLS = [
    ("Patch", "id", 11, None, None), ("Parcel", "parcel", 9, None, None), ("Area m2", "m2", 10, "0", 0),
    ("Area ac", "acres", 9, "0.00", 2), ("Easting", "e", 12, "0.0", 1), ("Northing", "n", 13, "0.0", 1)]


def write_workbook(path, title, line2, rows, patches):
    wb = openpyxl.Workbook()
    for ws, head, cols, data in ((wb.active, title, PARCEL_COLS, rows),
                                 (wb.create_sheet(), title + ", bare patches", PATCH_COLS, patches)):
        ws.title = "Parcels" if cols is PARCEL_COLS else "Bare patches"
        ws["A1"], ws["A2"] = head, line2
        ws["A1"].font = Font(name="Calibri", size=13, bold=True)
        for c, (name, key, width, fmt, nd) in enumerate(cols, 1):
            cell = ws.cell(4, c, name)
            cell.font = Font(name="Calibri", size=11, bold=True, color="FFFFFF")
            cell.fill = PatternFill("solid", fgColor="44546A")
            cell.alignment = Alignment(horizontal="center", vertical="center", wrap_text=True)
            ws.column_dimensions[cell.column_letter].width = width
            for r, d in enumerate(data, 5):
                v = d[key]
                cell = ws.cell(r, c, round(float(v), nd) if nd is not None and v is not None else v)
                if fmt:
                    cell.number_format = fmt
                if d["id"] == "SITE":
                    cell.font = Font(name="Calibri", size=11, bold=True)
        ws.row_dimensions[4].height = 32
        ws.freeze_panes = "B5"
        ws.print_title_rows = "4:4"
        ws.page_setup.orientation = "landscape" if cols is PARCEL_COLS else "portrait"
        ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0
        ws.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
    wb.save(path)


def write_raster(path, cls, geotags):
    ifd = TiffImagePlugin.ImageFileDirectory_v2()
    for tag, v in geotags.items():
        ifd.tagtype[tag] = {34735: 3, 34737: 2}.get(tag, 12)
        ifd[tag] = v
    ifd.tagtype[42113] = 2
    ifd[42113] = "0"                # GDAL/QGIS no-data value
    Image.fromarray(cls).save(path, format="TIFF", tiffinfo=ifd, compression="tiff_adobe_deflate")


# ---------------------------------------------------------------- section 5
def compare(new, old, tol):
    """Differences between two cover workbooks beyond the section 5 limits."""
    def load(path, sheet):
        try:
            ws = openpyxl.load_workbook(path, data_only=True)[sheet]
        except Exception as e:
            raise Stop(f"Cannot compare with {path}: {e}")
        head = [c.value for c in ws[4]]
        return {r[0]: dict(zip(head, r)) for r in ws.iter_rows(min_row=5, values_only=True) if r[0]}
    diffs = []
    a, b = load(new, "Parcels"), load(old, "Parcels")
    diffs += [f"{k}: only in one workbook" for k in a.keys() ^ b.keys()]
    for k in [k for k in a if k in b]:
        for h, *_ in PARCEL_COLS[1:]:
            x, y = a[k][h], b[k].get(h)
            lim = (tol["acres"] if h.endswith(" ac") else tol["ndvi"] if h == "Mean NDVI"
                   else tol["pct"] if h in ("Classified %", "Cover %") else None)
            same = x == y if lim is None or x is None or y is None else abs(x - y) <= lim + 1e-9
            if not same:
                diffs.append(f"{k} {h}: {x} here, {y} in the other")
    a, b = load(new, "Bare patches"), load(old, "Bare patches")
    left = dict(b)                  # match by place: near-equal areas may swap numbers
    for k, p in a.items():
        near = [(math.dist((p["Easting"], p["Northing"]), (q["Easting"], q["Northing"])), j)
                for j, q in left.items() if q["Parcel"] == p["Parcel"]]
        gap, j = min(near, default=(math.inf, None))
        if gap > tol["patch_position_m"]:
            diffs.append(f"{k}: no matching patch in the other workbook")
            continue
        q = left.pop(j)
        if abs(p["Area m2"] - q["Area m2"]) > tol["patch_m2"]:
            diffs.append(f"{k} area: {p['Area m2']} m2 here, {q['Area m2']} m2 in the other")
    return diffs + [f"{j}: only in the other workbook" for j in left]


def main():
    ap = argparse.ArgumentParser(description="GS-14 reclamation vegetation cover for one flight.")
    ap.add_argument("flight", help="SITE_YYYYMMDD, e.g. SVB_20261112")
    ap.add_argument("--in", dest="folder", type=Path, default=Path("."), help="folder holding the maps and parcel layer")
    ap.add_argument("--out", type=Path, default=Path("results"), help="folder for the products (default: results)")
    ap.add_argument("--parcels", type=Path, help="parcel layer, if not SITE_reclamation_parcels.geojson in the --in folder")
    ap.add_argument("--settings", type=Path, default=Path(__file__).resolve().with_name("gs14_settings.toml"))
    ap.add_argument("--by", help='name for the "Processed by" line, e.g. "R. Silva"')
    ap.add_argument("--compare", type=Path, metavar="WORKBOOK", help="check the result against another workbook (section 5)")
    ap.add_argument("--overwrite", action="store_true", help="replace products that already exist")
    a = ap.parse_args()
    try:
        s = load_settings(a.settings)
        m = re.fullmatch(r"([A-Z]+)_(\d{8})", a.flight)
        try:
            flown = datetime.strptime(m[2], "%Y%m%d").date()
        except (TypeError, ValueError):
            raise Stop(f"'{a.flight}' is not SITE_YYYYMMDD with a real date, e.g. SVB_20261112.")
        if m[1] not in s["sites"]:
            raise Stop(f"Site {m[1]} is not in the settings file (known: {', '.join(s['sites'])}).")
        book, raster = a.out / f"{a.flight}_cover.xlsx", a.out / f"{a.flight}_class.tif"
        there = [str(p) for p in (book, raster) if p.exists()]
        if there and not a.overwrite:
            raise Stop(f"Already exists: {', '.join(there)}. Use another --out folder, or add --overwrite.")
        warnings = []
        season, rows, patches, cls, tags = process(
            a.flight, flown, a.folder, a.parcels or a.folder / f"{m[1]}_reclamation_parcels.geojson", s, warnings.append)
        who = f"Processed by {a.by}, {date.today()}" if a.by else "Processed with gs14_cover.py"
        a.out.mkdir(parents=True, exist_ok=True)
        write_workbook(book, f"{s['sites'][m[1]]}: reclamation vegetation cover",
                       f"Flight {a.flight}   Season: {season}   {who}, {s['procedure']}", rows, patches)
        write_raster(raster, cls, tags)
        print(f"{a.flight}: {season} season, {len(rows) - 1} parcels, {len(patches)} bare patches")
        for r in rows[:-1]:
            cover = "-" if r["cover"] is None else f"{r['cover']:.1f}"
            print(f"  {r['id']:<6}{r['age']:>4} mo  classified {r['classified']:5.1f}%  cover {cover:>5}%  {r['status']}")
        for w in warnings:
            print("WARNING", w)
        print(f"Wrote {book}\nWrote {raster}")
        if a.compare:
            diffs = compare(book, a.compare, s["agreement"])
            print(f"Section 5 comparison with {a.compare}: " + (f"{len(diffs)} DIFFERENCES" if diffs else "AGREES"))
            for d in diffs:
                print("  - " + d)
            return 2 if diffs else 0
    except (Stop, PermissionError) as e:
        print(f"STOPPED. {e}", file=sys.stderr)
        if isinstance(e, PermissionError):
            print("If the file is open in Excel, close it and run again.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
