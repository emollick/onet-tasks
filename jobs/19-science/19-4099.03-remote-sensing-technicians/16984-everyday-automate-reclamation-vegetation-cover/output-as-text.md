# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## gs14\_cover.py

[Open the file](output/gs14_cover.py) · Python code, 34 KB

```
"""GS-14 reclamation vegetation cover.

Turns one flight (red and near-infrared reflectance maps) and the parcel layer
into the GS-14 workbook and class raster.

    python gs14_cover.py SVB_20261112 --data FOLDER --out FOLDER

Limits, seasons and targets are read from gs14_settings.toml.
Needs Python 3.13 with numpy, scipy, Pillow, shapely and openpyxl.
"""

import argparse
import json
import math
import os
import re
import sys
import tomllib
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from pathlib import Path

import numpy as np
import openpyxl
import shapely
from openpyxl.styles import Alignment, Border, Font, PatternFill, Side
from PIL import Image, TiffImagePlugin
from scipy import ndimage
from shapely.geometry import shape

Image.MAX_IMAGE_PIXELS = None  # large flights are expected

OUTSIDE, BARE, SPARSE, ESTABLISHED, UNCLASSIFIED = 0, 1, 2, 3, 4

# TIFF tags
TAG_SAMPLES, TAG_FORMAT, TAG_BITS = 277, 339, 258
TAG_PIXEL_SCALE, TAG_TIEPOINT, TAG_TRANSFORM = 33550, 33922, 34264
TAG_GEO_KEYS, TAG_GEO_DOUBLES, TAG_GEO_ASCII, TAG_NODATA = 34735, 34736, 34737, 42113
TIFF_SHORT, TIFF_DOUBLE, TIFF_ASCII = 3, 12, 2
KEY_MODEL_TYPE, KEY_RASTER_TYPE, KEY_GEOGRAPHIC, KEY_PROJECTED = 1024, 1025, 2048, 3072


class Stop(Exception):
    """Something the operator has to put right. Shown as plain text."""


class PairFailed(Stop):
    """The flight failed the section 3.1 check."""


# ---------------------------------------------------------------- settings

def load_settings(path):
    if not path.is_file():
        raise Stop(f"Settings file not found: {path}")
    try:
        # utf-8-sig: Notepad may add a byte-order mark
        raw = tomllib.loads(path.read_text(encoding="utf-8-sig"))
    except (tomllib.TOMLDecodeError, UnicodeDecodeError) as err:
        raise Stop(f"The settings file {path.name} cannot be read: {err}.\n"
                   "Check that line for a missing quote, a comma in a number, or a number "
                   "written .25 instead of 0.25.") from None

    def number(table, key, where):
        value = table.get(key)
        if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
            raise Stop(f"Settings: '{key}' under {where} is missing or is not a number.")
        return value

    def section(name, kind=dict):
        value = raw.get(name)
        if not isinstance(value, kind) or not value:
            raise Stop(f"Settings: the [{name}] section is missing or empty.")
        return value

    s = {"procedure": str(raw.get("procedure", "GS-14")),
         "sites": {k.upper(): str(v) for k, v in section("sites").items()}}
    for name, keys in {
        "maps": ("epsg", "pixel_size_m", "reflectance_scale", "no_data"),
        "classes": ("min_nir_reflectance",),
        "figures": ("sparse_weight", "m2_per_acre"),
        "patches": ("min_area_m2",),
        "status": ("refly_below_classified_percent", "spot_repair_from_acres"),
        "map_edge": ("ignore_up_to_percent",),
        "agreement": ("acres", "percent_points", "mean_ndvi", "patch_area_m2", "patch_center_m"),
    }.items():
        s[name] = {k: number(section(name), k, f"[{name}]") for k in keys}
    for name, key in (("maps", "pixel_size_m"), ("maps", "reflectance_scale"), ("figures", "m2_per_acre")):
        if s[name][key] <= 0:
            raise Stop(f"Settings: '{key}' must be above zero.")

    s["seasons"] = []
    for item in section("seasons", list):
        name = str(item.get("name", "")).strip()
        where = f"season '{name}'"
        if not name:
            raise Stop("Settings: every [[seasons]] block needs a name.")
        days = []
        for key in ("start", "end"):
            text = str(item.get(key, ""))
            try:
                d = datetime.strptime("2000-" + text, "%Y-%m-%d")
            except ValueError:
                raise Stop(f"Settings: '{key}' of {where} must be a date written \"MM-DD\".") from None
            days.append((d.month, d.day))
        low, high = number(item, "sparse_from", where), number(item, "established_from", where)
        if low >= high:
            raise Stop(f"Settings: in {where}, sparse_from must be lower than established_from.")
        s["seasons"].append({"name": name, "start": days[0], "end": days[1],
                             "sparse_from": low, "established_from": high})
    day = date(2000, 1, 1)  # leap year, so 29 February is checked too
    while day.year == 2000:
        hits = [x["name"] for x in s["seasons"] if in_season(x, day)]
        if len(hits) != 1:
            problem = "no season" if not hits else "more than one season (" + ", ".join(hits) + ")"
            raise Stop(f"Settings: {day.day} {day:%B} falls in {problem}.")
        day += timedelta(days=1)

    s["targets"] = []
    for item in section("targets", list):
        start = number(item, "from_month", "[[targets]]")
        target = number(item, "target_cover_percent", "[[targets]]") if "target_cover_percent" in item else None
        s["targets"].append((start, target))
    s["targets"].sort(key=lambda t: t[0])
    starts = [t[0] for t in s["targets"]]
    if starts[0] != 0 or len(set(starts)) != len(starts):
        raise Stop("Settings: the [[targets]] blocks must start at from_month = 0 and not repeat a month.")
    return s


def in_season(season, day):
    md, start, end = (day.month, day.day), season["start"], season["end"]
    return start <= md <= end if start <= end else md >= start or md <= end


# ---------------------------------------------------------------- flight

def parse_flight(text, sites):
    match = re.fullmatch(r"([A-Za-z0-9]+)_(\d{8})", text.strip())
    if not match:
        raise Stop(f"'{text}' is not a flight name. Write it as SITE_YYYYMMDD, for example SVB_20261112.")
    site = match[1].upper()
    if site not in sites:
        raise Stop(f"Site code {site} is not in the settings file. Known sites: {', '.join(sites)}.")
    try:
        flown = datetime.strptime(match[2], "%Y%m%d").date()
    except ValueError:
        raise Stop(f"'{match[2]}' in the flight name is not a calendar date (YYYYMMDD).") from None
    return site, flown


@dataclass
class Band:
    path: Path
    data: np.ndarray
    origin: tuple       # easting, northing of the outer corner of the top-left pixel
    pixel: tuple        # pixel width, pixel height in metres
    epsg: int | None
    tags: dict          # georeferencing tags, copied to the class raster
    no_data: str | None


def read_band(path, label):
    """Read one GeoTIFF. Returns (band, None) or (None, reason)."""
    try:
        with Image.open(path) as im:
            if im.format != "TIFF":
                return None, f"The {label} map {path.name} is not a TIFF file."
            tags = im.tag_v2
            bits, fmt = tags.get(TAG_BITS, (1,)), tags.get(TAG_FORMAT, (1,))
            if tags.get(TAG_SAMPLES, 1) != 1 or tuple(bits) != (16,) or tuple(fmt) != (1,):
                return None, (f"The {label} map {path.name} is not a single-band unsigned 16-bit "
                              "GeoTIFF (GS-14 section 2.1). Export it again from Metashape.")
            geo = {t: tags[t] for t in (TAG_PIXEL_SCALE, TAG_TIEPOINT, TAG_TRANSFORM, TAG_GEO_KEYS,
                                        TAG_GEO_DOUBLES, TAG_GEO_ASCII) if t in tags}
            no_data = tags.get(TAG_NODATA)
            data = np.array(im).astype(np.uint16)
    except Exception as err:  # Pillow raises many types for damaged files
        return None, f"The {label} map {path.name} cannot be read; the file is damaged or incomplete ({err})."

    if TAG_PIXEL_SCALE in geo and len(geo.get(TAG_TIEPOINT, ())) >= 6:
        dx, dy = geo[TAG_PIXEL_SCALE][:2]
        col, row, _, east, north = geo[TAG_TIEPOINT][:5]
        x0, y0 = east - col * dx, north + row * dy
    elif len(geo.get(TAG_TRANSFORM, ())) == 16:
        m = geo[TAG_TRANSFORM]
        if m[1] or m[4]:
            return None, f"The {label} map {path.name} is rotated; GS-14 needs a north-up grid."
        dx, dy, x0, y0 = m[0], -m[5], m[3], m[7]
    else:
        return None, f"The {label} map {path.name} has no map position (origin and pixel size)."
    if dx <= 0 or dy <= 0:
        return None, f"The {label} map {path.name} is not a north-up grid."

    flat = geo.get(TAG_GEO_KEYS, ())
    keys = {flat[i]: flat[i + 3] for i in range(4, len(flat) - 3, 4) if flat[i + 1] == 0}
    if keys.get(KEY_RASTER_TYPE) == 2:  # tie point is a pixel center, not a corner
        x0, y0 = x0 - dx / 2, y0 + dy / 2
    epsg = keys.get(KEY_PROJECTED) if keys.get(KEY_MODEL_TYPE, 1) == 1 else keys.get(KEY_GEOGRAPHIC)
    if epsg in (0, 32767):  # "undefined" and "user-defined"
        epsg = None
    no_data = str(no_data).strip("\0 ") if no_data is not None else None
    return Band(path, data, (x0, y0), (dx, dy), epsg, geo, no_data), None


def check_pair(folder, flight, maps):
    """Section 3.1. Returns both bands, or stops with every reason found."""
    reasons, bands = [], {}
    for label, suffix in (("red", "red"), ("NIR", "nir")):
        path = folder / f"{flight}_{suffix}.tif"
        if not path.is_file():
            reasons.append(f"The {label} map is missing: {path.name} is not in {folder}.")
            continue
        band, reason = read_band(path, label)
        if reason:
            reasons.append(reason)
        else:
            bands[label] = band
    if len(bands) == 2:
        red, nir = bands["red"], bands["NIR"]
        if red.data.shape != nir.data.shape:
            reasons.append("The sizes differ: red is {1} x {0} pixels, NIR is {3} x {2}."
                           .format(*red.data.shape, *nir.data.shape))
        if max(abs(a - b) for a, b in zip(red.origin, nir.origin)) > 0.001:
            reasons.append("The origins differ: red starts at E {:.3f} N {:.3f}, NIR at E {:.3f} N {:.3f}."
                           .format(*red.origin, *nir.origin))
        if max(abs(a - b) for a, b in zip(red.pixel, nir.pixel)) > 1e-6:
            reasons.append("The pixel sizes differ: red is {:g} x {:g} m, NIR is {:g} x {:g} m."
                           .format(*red.pixel, *nir.pixel))
        if red.epsg != nir.epsg:
            reasons.append(f"The coordinate systems differ: red is {epsg_name(red.epsg)}, "
                           f"NIR is {epsg_name(nir.epsg)}.")
    for label, band in bands.items():
        if band.epsg != maps["epsg"]:
            reasons.append(f"The {label} map is in {epsg_name(band.epsg)}, not EPSG:{maps['epsg']}.")
    if reasons:
        raise PairFailed("\n".join("  - " + r for r in reasons))

    if max(abs(p - maps["pixel_size_m"]) for p in red.pixel) > 0.001:
        raise Stop("The maps have {:g} x {:g} m pixels. The settings file (GS-14 section 2.1) expects {:g} m."
                   .format(*red.pixel, maps["pixel_size_m"]))
    for label, band in bands.items():
        if band.no_data is not None and float(band.no_data) != maps["no_data"]:
            raise Stop(f"The {label} map declares {band.no_data} as its no-data value. "
                       f"The settings file (GS-14 section 2.1) expects {maps['no_data']}.")
    return red, nir


def epsg_name(code):
    return f"EPSG:{code}" if code else "an unnamed or missing coordinate system"


# ---------------------------------------------------------------- parcels

@dataclass
class Parcel:
    id: str
    geometry: object
    seeded: date | None
    released: date | None


def parse_date(value, where):
    text = "" if value is None else str(value).strip()
    if not text:
        return None
    try:
        return datetime.strptime(text[:10].replace("/", "-"), "%Y-%m-%d").date()
    except ValueError:
        raise Stop(f"Parcel layer: {where} is '{text}', which is not a date (YYYY-MM-DD).") from None


def load_parcels(path, epsg, notes):
    if not path.is_file():
        raise Stop(f"Parcel layer not found: {path}")
    try:
        layer = json.loads(path.read_text(encoding="utf-8-sig"))
        features = layer["features"]
    except (ValueError, KeyError, TypeError):
        raise Stop(f"The parcel layer {path.name} is not a readable GeoJSON file.") from None
    crs = str((((layer.get("crs") or {}).get("properties")) or {}).get("name", ""))
    code = re.search(r"EPSG:+(?:[\d.]*:)?(\d+)$", crs)
    if not code or int(code[1]) != epsg:
        raise Stop(f"The parcel layer {path.name} must be in EPSG:{epsg}; it says '{crs or 'nothing'}'. "
                   "Export it again in that coordinate system.")
    parcels, exclusions, seen = [], [], set()
    for number, feature in enumerate(features, 1):
        props = feature.get("properties") or {}
        ident = str(props.get("feat_id") or "").strip()
        kind = str(props.get("feat_type") or "").strip().upper()
        name = ident or f"feature number {number} (no feat_id)"
        if kind not in ("PARCEL", "EXCLUSION"):
            raise Stop(f"Parcel layer: {name} has feat_type '{kind}'. It must be PARCEL or EXCLUSION.")
        geometry = shape(feature["geometry"]) if feature.get("geometry") else None
        if geometry is None or geometry.is_empty or geometry.area == 0:
            raise Stop(f"Parcel layer: {name} has no polygon.")
        if not geometry.is_valid:
            geometry = shapely.make_valid(geometry)
            notes.append(f"{name}: the outline crosses itself and was repaired for this run. "
                         "Have the Reclamation Department correct it.")
        if kind == "EXCLUSION":
            exclusions.append(geometry)
            continue
        if not ident:
            raise Stop(f"Parcel layer: {name} is a PARCEL without a number.")
        if ident in seen:
            raise Stop(f"Parcel layer: parcel {ident} appears more than once.")
        seen.add(ident)
        parcels.append(Parcel(ident, geometry, parse_date(props.get("seeded_dt"), f"seeded_dt of {ident}"),
                              parse_date(props.get("release_dt"), f"release_dt of {ident}")))
    parcels.sort(key=lambda p: [int(t) if t.isdigit() else t for t in re.split(r"(\d+)", p.id)])
    return parcels, exclusions


# ---------------------------------------------------------------- processing

@dataclass
class Figures:
    """Counts for one parcel, or for the whole site."""
    id: str
    seeded: date | None = None
    age: int | None = None
    target: float | None = None
    counts: np.ndarray = field(default_factory=lambda: np.zeros(5, dtype=np.int64))
    ndvi_sum: float = 0.0
    patches: list = field(default_factory=list)
    status: str | None = None

    @property
    def reportable(self):
        return int(self.counts[1:].sum())

    @property
    def classified(self):
        return int(self.counts[BARE:UNCLASSIFIED].sum())

    @property
    def classified_pct(self):
        return 100 * self.classified / self.reportable if self.reportable else None

    @property
    def mean_ndvi(self):
        return self.ndvi_sum / self.classified if self.classified else None

    def cover_pct(self, sparse_weight):
        if not self.classified:
            return None
        return 100 * float(self.counts[ESTABLISHED] + sparse_weight * self.counts[SPARSE]) / self.classified


@dataclass
class Patch:
    id: str
    parcel: str
    pixels: int
    easting: float
    northing: float
    off_by: float   # metres from the mean position to the nearest pixel of the patch


def classify(red, nir, season, s):
    """Section 3.2. Returns NDVI and the class of every pixel."""
    r, n = red.data.astype(np.float64), nir.data.astype(np.float64)
    no_data = (red.data == s["maps"]["no_data"]) | (nir.data == s["maps"]["no_data"])
    total = n + r
    # The reflectance scale cancels out of the index, so stored values are used directly.
    ndvi = np.divide(n - r, total, out=np.zeros_like(total), where=total > 0)
    classes = np.full(ndvi.shape, ESTABLISHED, dtype=np.uint8)
    classes[ndvi < season["established_from"]] = SPARSE
    classes[ndvi < season["sparse_from"]] = BARE
    dark = n / s["maps"]["reflectance_scale"] < s["classes"]["min_nir_reflectance"]
    classes[no_data | dark | (total == 0)] = UNCLASSIFIED
    return ndvi, classes


def parcel_pixels(geometry, exclusions, band):
    """Section 3.3. Pixels whose center is in the parcel and in no exclusion.

    Returns the row and column slices on the map, the mask for them, and how many
    pixels of the parcel lie beyond the edge of the map.
    """
    (x0, y0), (dx, dy), (rows, cols) = band.origin, band.pixel, band.data.shape
    west, south, east, north = geometry.bounds
    c0, c1 = math.floor((west - x0) / dx), math.ceil((east - x0) / dx)
    r0, r1 = math.floor((y0 - north) / dy), math.ceil((y0 - south) / dy)
    x, y = np.meshgrid(x0 + (np.arange(c0, c1) + 0.5) * dx, y0 - (np.arange(r0, r1) + 0.5) * dy)
    mask = shapely.contains_xy(geometry, x, y)
    for other in exclusions:
        if other.intersects(geometry):
            mask &= ~shapely.contains_xy(other, x, y)
    top, left = min(max(r0, 0), rows), min(max(c0, 0), cols)
    bottom, right = max(min(r1, rows), top), max(min(c1, cols), left)
    inside = mask[top - r0:bottom - r0, left - c0:right - c0]
    return slice(top, bottom), slice(left, right), inside, int(mask.sum() - inside.sum())


def find_patches(parcel_id, bare, row0, col0, band, min_area):
    """Section 3.5. Bare groups joined along a side or at a corner, largest first."""
    labels, count = ndimage.label(bare, structure=np.ones((3, 3)))
    if not count:
        return []
    (x0, y0), (dx, dy) = band.origin, band.pixel
    sizes = np.bincount(labels.ravel())
    found = []
    for k in range(1, count + 1):
        if sizes[k] * dx * dy < min_area:
            continue
        r, c = np.nonzero(labels == k)
        e, n = x0 + (c + col0 + 0.5) * dx, y0 - (r + row0 + 0.5) * dy
        me, mn = float(e.mean()), float(n.mean())
        gap = max(0.0, float(np.hypot(e - me, n - mn).min()) - math.hypot(dx, dy) / 2)
        found.append((int(sizes[k]), me, mn, gap))
    found.sort(key=lambda p: (-p[0], -p[2], p[1]))
    return [Patch(f"{parcel_id}-B{i:02d}", parcel_id, *p) for i, p in enumerate(found, 1)]


def completed_months(start, end):
    return (end.year - start.year) * 12 + end.month - start.month - (end.day < start.day)


def status_of(f, s, pixel_area):
    """Section 3.6, on unrounded figures; the first that applies."""
    if f.classified_pct is None or f.classified_pct < s["status"]["refly_below_classified_percent"]:
        return "RE-FLY"
    if f.target is None:
        return "NEW"
    if f.cover_pct(s["figures"]["sparse_weight"]) < f.target:
        return "BELOW"
    if any(p.pixels * pixel_area / s["figures"]["m2_per_acre"] >= s["status"]["spot_repair_from_acres"]
           for p in f.patches):
        return "SPOT REPAIR"
    return "MEETS"


def process(red, nir, parcels, exclusions, flown, season, s, notes):
    ndvi, classes = classify(red, nir, season, s)
    raster = np.zeros_like(classes)
    pixel_area = red.pixel[0] * red.pixel[1]
    site = Figures("SITE")
    rows = []
    due = [p for p in parcels if p.seeded and p.seeded <= flown and (p.released is None or p.released > flown)]
    if not due:
        raise Stop("No parcel in the layer was seeded and still under bond on the flight date. Nothing to report.")
    for p in due:
        rs, cs, mask, beyond = parcel_pixels(p.geometry, exclusions, red)
        if not mask.any() and not beyond:
            notes.append(f"{p.id}: not reported. No pixel center falls inside it once exclusions are taken out.")
            continue
        f = Figures(p.id, p.seeded, completed_months(p.seeded, flown))
        f.target = [t for start, t in s["targets"] if f.age >= start][-1]
        local, target_area = classes[rs, cs], raster[rs, cs]
        f.counts += np.bincount(local[mask], minlength=5)
        f.ndvi_sum = float(ndvi[rs, cs][mask & (local != UNCLASSIFIED)].sum())
        if beyond:
            share = 100 * beyond / (beyond + int(mask.sum()))
            counted = share > s["map_edge"]["ignore_up_to_percent"]
            if counted:
                f.counts[UNCLASSIFIED] += beyond
                site.counts[UNCLASSIFIED] += beyond
            notes.append(f"{p.id}: {beyond} pixels ({share:.1f} % of the parcel) lie beyond the edge of the maps; "
                         + ("counted as Unclassified." if counted else "left out of the figures."))
        if (target_area[mask] != OUTSIDE).any():
            notes.append(f"{p.id}: overlaps another reported parcel. The shared pixels count in both parcels "
                         "and once in the SITE row.")
        target_area[mask] = local[mask]
        f.patches = find_patches(p.id, mask & (local == BARE), rs.start, cs.start, red, s["patches"]["min_area_m2"])
        f.status = status_of(f, s, pixel_area)
        rows.append(f)
    if not raster.any():
        raise Stop("None of the parcels to report lies on these maps. Check that the parcel layer and the "
                   "flight are for the same mine.")
    site.counts += np.bincount(raster.ravel(), minlength=5) * (np.arange(5) != OUTSIDE)
    site.ndvi_sum = float(ndvi[(raster != OUTSIDE) & (raster != UNCLASSIFIED)].sum())
    site.patches = [patch for f in rows for patch in f.patches]

    for f in rows:
        if f.status == "RE-FLY":
            notes.append(f"{f.id}: RE-FLY, only {f.classified_pct or 0:.1f} % classified. Its patch list may be incomplete.")
        if f.status == "NEW" and f.patches:
            notes.append(f"{f.id}: NEW, age {f.age} in completed months. Its bare patches are listed, but "
                         "bare ground may be expected; confirm before sending a crew.")
        for patch in f.patches:
            if patch.off_by > 0:
                notes.append(f"{patch.id}: the mean position falls off the patch itself. The nearest bare "
                             f"pixel is about {math.ceil(patch.off_by)} m away.")
    return rows, site, raster


# ---------------------------------------------------------------- products

PARCEL_COLUMNS = [  # heading, width, number format
    ("Parcel", 9, None), ("Seeded", 12, "yyyy-mm-dd"), ("Age (mo)", 8, "0"), ("Target cover %", 10, "0"),
    ("Reportable ac", 11, "0.00"), ("Classified %", 11, "0.0"), ("Mean NDVI", 9, "0.000"), ("Bare ac", 8, "0.00"),
    ("Sparse ac", 9, "0.00"), ("Established ac", 12, "0.00"), ("Cover %", 9, "0.0"), ("Bare patches", 9, "0"),
    ("Largest patch ac", 10, "0.00"), ("Status", 14, None)]
PATCH_COLUMNS = [
    ("Patch", 11, None), ("Parcel", 9, None), ("Area m2", 10, "0"), ("Area ac", 9, "0.00"),
    ("Easting", 12, "0.0"), ("Northing", 13, "0.0")]
DECIMALS = {"0": 0, "0.0": 1, "0.00": 2, "0.000": 3}


def rounded(values, columns):
    return [v if v is None or fmt not in DECIMALS else round(v, DECIMALS[fmt] or None)
            for v, (_, _, fmt) in zip(values, columns)]


def parcel_row(f, s, pixel_area):
    def acres(pixels):
        return pixels * pixel_area / s["figures"]["m2_per_acre"]
    target = f.target
    if target is not None and target != int(target):
        target = round(target, 1)
    row = rounded([f.id, f.seeded, f.age, None, acres(f.reportable), f.classified_pct, f.mean_ndvi,
                   acres(int(f.counts[BARE])), acres(int(f.counts[SPARSE])), acres(int(f.counts[ESTABLISHED])),
                   f.cover_pct(s["figures"]["sparse_weight"]), len(f.patches),
                   acres(max((p.pixels for p in f.patches), default=0)), f.status], PARCEL_COLUMNS)
    row[3] = target
    return row


def patch_row(p, s, pixel_area):
    area = p.pixels * pixel_area
    return rounded([p.id, p.parcel, area, area / s["figures"]["m2_per_acre"], p.easting, p.northing], PATCH_COLUMNS)


def build_workbook(title, line, parcel_rows, site_row, patch_rows, operator):
    book = openpyxl.Workbook()
    book.properties.creator = operator or ""
    book.properties.title = title
    head_font, head_fill = Font(name="Calibri", bold=True, color="FFFFFF"), PatternFill("solid", fgColor="44546A")
    centered = Alignment(horizontal="center", vertical="center", wrap_text=True)
    rule = Border(top=Side(style="thin", color="999999"))

    def fill(ws, heading, columns, rows):
        ws["A1"], ws["A2"] = heading, line
        ws["A1"].font = Font(name="Calibri", bold=True, size=13)
        for c, (name, width, _) in enumerate(columns, 1):
            cell = ws.cell(4, c, name)
            cell.font, cell.fill, cell.alignment = head_font, head_fill, centered
            ws.column_dimensions[cell.column_letter].width = width
        ws.row_dimensions[4].height = 32
        for r, row in enumerate(rows, 5):
            for c, value in enumerate(row, 1):
                cell = ws.cell(r, c, value)
                fmt = columns[c - 1][2]
                if fmt:
                    cell.number_format = fmt
                if columns[c - 1][0] == "Target cover %" and isinstance(value, float):
                    cell.number_format = "0.0"
                if columns[c - 1][0] == "Status":
                    cell.alignment = Alignment(horizontal="left", indent=1)
        ws.freeze_panes = "B5"
        ws.print_title_rows = "1:4"
        ws.page_setup.orientation = "landscape"
        ws.sheet_properties.pageSetUpPr = openpyxl.worksheet.properties.PageSetupProperties(fitToPage=True)
        ws.page_setup.fitToWidth, ws.page_setup.fitToHeight = 1, 0

    ws = book.active
    ws.title = "Parcels"
    fill(ws, title, PARCEL_COLUMNS, parcel_rows + [site_row])
    for cell in ws[ws.max_row]:
        cell.font, cell.border = Font(name="Calibri", bold=True), rule
    fill(book.create_sheet("Bare patches"), title + ", bare patches", PATCH_COLUMNS, patch_rows)
    return book


def save_raster(path, raster, band):
    info = TiffImagePlugin.ImageFileDirectory_v2()
    types = {TAG_GEO_KEYS: TIFF_SHORT, TAG_GEO_ASCII: TIFF_ASCII}
    for tag, value in band.tags.items():
        info.tagtype[tag] = types.get(tag, TIFF_DOUBLE)
        info[tag] = value
    info.tagtype[TAG_NODATA] = TIFF_ASCII
    info[TAG_NODATA] = str(OUTSIDE)
    Image.fromarray(raster).save(path, format="TIFF", tiffinfo=info, compression="tiff_adobe_deflate")


def save_products(book, raster, band, book_path, raster_path):
    """Write both files under temporary names first, so a failure leaves no half-finished set."""
    temporary = [(book_path.with_name(book_path.name + ".part"), book_path),
                 (raster_path.with_name(raster_path.name + ".part"), raster_path)]
    try:
        book_path.parent.mkdir(parents=True, exist_ok=True)
        book.save(temporary[0][0])
        save_raster(temporary[1][0], raster, band)
        for part, final in temporary:
            os.replace(part, final)
    except OSError as err:
        raise Stop(f"The results could not be written to {book_path.parent} ({err.strerror or err}).\n"
                   "If an earlier copy is open in Excel or QGIS, close it and run again.") from None
    finally:
        for part, _ in temporary:
            part.unlink(missing_ok=True)


# ---------------------------------------------------------------- section 5

def read_table(ws, columns, path):
    """Rows under the heading row, in the order of columns."""
    names = [name for name, _, _ in columns]
    for r, row in enumerate(ws.iter_rows(values_only=True), 1):
        if row and row[0] == names[0]:
            missing = [n for n in names if n not in row]
            if missing:
                raise Stop(f"{path.name}, sheet {ws.title}: no column headed {', '.join(missing)}.")
            index = [row.index(n) for n in names]
            return [[line[i] for i in index] for line in ws.iter_rows(min_row=r + 1, values_only=True) if line[0]]
    raise Stop(f"{path.name}, sheet {ws.title}: heading row not found.")


def read_workbook(path):
    try:
        book = openpyxl.load_workbook(path, data_only=True)
        sheets = book["Parcels"], book["Bare patches"]
    except Exception as err:  # openpyxl raises many types for damaged files
        raise Stop(f"The workbook to compare with cannot be read: {path} ({err}).") from None
    return read_table(sheets[0], PARCEL_COLUMNS, path), read_table(sheets[1], PATCH_COLUMNS, path)


def compare(parcel_rows, patch_rows, other, limits):
    """Section 5. Prints the result and returns True when the two runs agree."""
    old_parcels, old_patches = other
    limit = {"Reportable ac": limits["acres"], "Bare ac": limits["acres"], "Sparse ac": limits["acres"],
             "Established ac": limits["acres"], "Largest patch ac": limits["acres"],
             "Classified %": limits["percent_points"], "Cover %": limits["percent_points"],
             "Mean NDVI": limits["mean_ndvi"]}
    failures, worst, same, total = [], {}, 0, 0
    new, old = {r[0]: r for r in parcel_rows}, {str(r[0]): r for r in old_parcels}
    failures += [f"{k} is only in the earlier workbook" for k in old if k not in new]
    failures += [f"{k} is only in this run" for k in new if k not in old]
    for key in (k for k in new if k in old):
        for (name, _, _), a, b in zip(PARCEL_COLUMNS, new[key], old[key]):
            a, b = (v.date() if isinstance(v, datetime) else v for v in (a, b))
            total, same = total + 1, same + (a == b)
            if a == b:
                continue
            if name in limit and isinstance(a, (int, float)) and isinstance(b, (int, float)):
                gap = abs(a - b)
                worst[name] = max(worst.get(name, 0), gap)
                if gap <= limit[name] + 1e-9:
                    continue
            failures.append(f"{key}, {name}: {a} in this run, {b} in the earlier workbook")
    left = list(patch_rows)
    for row in old_patches:
        near = [(math.hypot(p[4] - row[4], p[5] - row[5]), p) for p in left if p[1] == row[1]]
        gap, match = min(near, key=lambda t: t[0], default=(None, None))
        if match is None or gap > limits["patch_center_m"]:
            failures.append(f"patch {row[0]} is only in the earlier workbook")
            continue
        left.remove(match)
        total, same = total + len(row), same + sum(a == b for a, b in zip(match, row))
        if abs(match[2] - row[2]) > limits["patch_area_m2"]:
            failures.append(f"patch {row[0]}: {match[2]} m2 in this run, {row[2]} m2 in the earlier workbook")
        elif match != row:
            worst["patch area m2"] = max(worst.get("patch area m2", 0), abs(match[2] - row[2]))
            worst["patch center m"] = max(worst.get("patch center m", 0), gap)
    failures += [f"patch {p[0]} is only in this run" for p in left]

    print(f"\nComparison with the earlier workbook (GS-14 section 5): {'DOES NOT AGREE' if failures else 'AGREES'}")
    print(f"  {len(old_parcels)} parcel rows (with SITE) and {len(old_patches)} patches in the earlier workbook.")
    print(f"  {same} of {total} compared cells are identical as written.")
    for name, gap in worst.items():
        print(f"  Largest difference, {name}: {gap:.3g}")
    for text in failures:
        print(f"  - {text}")
    return not failures


# ---------------------------------------------------------------- command line

def run(args):
    s = load_settings(args.settings)
    site, flown = parse_flight(args.flight, s["sites"])
    flight = f"{site}_{flown:%Y%m%d}"
    book_path, raster_path = args.out / f"{flight}_cover.xlsx", args.out / f"{flight}_class.tif"
    earlier = read_workbook(args.compare) if args.compare else None
    if not args.overwrite:
        existing = [p.name for p in (book_path, raster_path) if p.exists()]
        if existing:
            raise Stop(f"{' and '.join(existing)} already in {args.out}. "
                       "Choose another --out folder, or add --overwrite to replace.")

    notes = []
    red, nir = check_pair(args.data, flight, s["maps"])
    parcels, exclusions = load_parcels(args.parcels or args.data / f"{site}_reclamation_parcels.geojson",
                                       s["maps"]["epsg"], notes)
    season = next(x for x in s["seasons"] if in_season(x, flown))
    rows, site_figures, raster = process(red, nir, parcels, exclusions, flown, season, s, notes)

    pixel_area = red.pixel[0] * red.pixel[1]
    parcel_rows = [parcel_row(f, s, pixel_area) for f in rows]
    site_row = parcel_row(site_figures, s, pixel_area)
    patch_rows = [patch_row(p, s, pixel_area) for p in site_figures.patches]
    title = f"{s['sites'][site]}: reclamation vegetation cover"
    signed = f"Processed by {args.by}, {date.today():%Y-%m-%d}, " if args.by else ""
    line = f"Flight {flight}   Season: {season['name']}   {signed}{s['procedure']}"
    book = build_workbook(title, line, parcel_rows, site_row, patch_rows, args.by)
    save_products(book, raster, red, book_path, raster_path)

    print(f"{flight}: section 3.1 check passed. Season: {season['name']}. {s['procedure']}.")
    print(f"{len(rows)} parcels reported, {len(patch_rows)} bare patches listed.")
    for f in rows:
        cover = f.cover_pct(s["figures"]["sparse_weight"])
        print(f"  {f.id:<6} {'-' if cover is None else f'{cover:.1f}':>6} % cover   {f.status}")
    print(f"Written: {book_path}\n         {raster_path}")
    if notes:
        print("Please check:")
        for text in notes:
            print(f"  - {text}")
    if not args.by:
        print("No name was given with --by, so the workbook carries no 'Processed by' entry.")
    if earlier and not compare(parcel_rows + [site_row], patch_rows, earlier, s["agreement"]):
        return 3
    return 0


def main():
    here = Path(__file__).resolve().parent
    p = argparse.ArgumentParser(description="GS-14: vegetation cover workbook and class raster for one flight.")
    p.add_argument("flight", help="flight name, SITE_YYYYMMDD, for example SVB_20261112")
    p.add_argument("--data", type=Path, default=Path("."), metavar="FOLDER",
                   help="folder with the two maps and the parcel layer (default: current folder)")
    p.add_argument("--out", type=Path, default=Path("output"), metavar="FOLDER",
                   help="folder for the results (default: output)")
    p.add_argument("--by", default="", metavar="NAME", help="name for the 'Processed by' line")
    p.add_argument("--parcels", type=Path, metavar="FILE", help="parcel layer, if it is kept somewhere else")
    p.add_argument("--settings", type=Path, default=here / "gs14_settings.toml", metavar="FILE",
                   help="settings file (default: gs14_settings.toml beside this routine)")
    p.add_argument("--compare", type=Path, metavar="WORKBOOK", help="check the result against an earlier workbook")
    p.add_argument("--overwrite", action="store_true", help="replace results already in the output folder")
    args = p.parse_args()
    try:
        return run(args)
    except PairFailed as err:
        print(f"STOPPED: flight {args.flight} failed the GS-14 section 3.1 check.\n{err}\n"
              "Nothing was written. Return the flight to the processing queue.", file=sys.stderr)
        return 1
    except Stop as err:
        print(f"STOPPED: {err}\nNothing was written.", file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
```

## gs14\_settings.toml

[Open the file](output/gs14_settings.toml) · TOML file, 3 KB

```
# Settings for gs14_cover.py (GS-14 Reclamation Vegetation Cover)
#
# Edit the values here; the routine itself does not need to change.
# Lines starting with # are comments.
# Write numbers as 0.25 (not .25, not 0,25, no % sign). Keep text in "quotes".
# When GS-14 is revised, change "procedure" too: it is printed in every workbook.

procedure = "GS-14 Rev 4"


# ---- Section 1: mines. Site code = name shown in the workbook title ----
[sites]
SVB = "Savage Branch Mine"
BSM = "Big Sandy Mine"
DPS = "Deepstep Road Mine"


# ---- Sections 2.1 and 3.1: what the reflectance maps must look like ----
[maps]
epsg = 26917                 # NAD83 / UTM zone 17N, for the maps and the parcel layer
pixel_size_m = 1.0
reflectance_scale = 32768    # stored value = reflectance x this number
no_data = 65535


# ---- Section 3.2: classes ----
[classes]
min_nir_reflectance = 0.08   # below this a pixel is Unclassified (shadow, water)

# One block per season. Dates are "MM-DD", both included. Together the seasons
# must cover the whole year once.
#   Bare         NDVI below sparse_from
#   Sparse       sparse_from up to, but not including, established_from
#   Established  established_from and above
[[seasons]]
name = "Growing"
start = "04-01"
end = "10-31"
sparse_from = 0.25
established_from = 0.50

[[seasons]]
name = "Dormant"
start = "11-01"
end = "03-31"
sparse_from = 0.17
established_from = 0.32


# ---- Section 3.4: parcel figures ----
[figures]
sparse_weight = 0.5          # Cover % = (Established + this x Sparse) / classified
m2_per_acre = 4046.86


# ---- Section 3.5: bare patches ----
[patches]
min_area_m2 = 100            # groups of this size or more are listed


# ---- Section 3.6: cover targets and status ----
# Each target applies from from_month (completed months) until the next one.
# Leave target_cover_percent out where there is no target.
[[targets]]
from_month = 0

[[targets]]
from_month = 6
target_cover_percent = 50

[[targets]]
from_month = 18
target_cover_percent = 70

[[targets]]
from_month = 36
target_cover_percent = 85

[status]
refly_below_classified_percent = 85
spot_repair_from_acres = 0.10


# ---- Not in GS-14: parcels that run off the edge of the maps ----
# If no more than this share of a parcel lies beyond the edge of the maps, the
# missing sliver is left out of the figures, as in the hand-prepared August 2026
# workbook (R01, 0.4 %). Above it, the missing pixels count as Unclassified, so a
# parcel the flight only partly covered comes out as RE-FLY.
[map_edge]
ignore_up_to_percent = 1.0


# ---- Section 5: agreement between runs (used by --compare) ----
[agreement]
acres = 0.05
percent_points = 0.5
mean_ndvi = 0.005
patch_area_m2 = 5
patch_center_m = 5           # not in GS-14: patches closer than this are "the same patch"
```

## README.txt

[Open the file](output/README.txt) · text, 4 KB

```
GS-14 RECLAMATION COVER ROUTINE: HOW TO RUN IT

Files
  gs14_cover.py        the routine
  gs14_settings.toml   thresholds, seasons, targets and other limits
Keep both in the same folder. Python 3.13 with numpy, scipy, Pillow, shapely
and openpyxl is needed (already on the processing workstations).


1. PUT THE FLIGHT IN ONE FOLDER
  SITE_YYYYMMDD_red.tif
  SITE_YYYYMMDD_nir.tif
  SITE_reclamation_parcels.geojson      (the current layer)


2. RUN IT
Open a command prompt in the folder that holds the routine and type, on one line:

  python gs14_cover.py SVB_20261112 --data D:\flights\SVB --out D:\results --by "R. Silva"

  SVB_20261112   the flight name: site code, underscore, flight date
  --data         folder with the files in step 1
  --out          folder for the results (created if it does not exist)
  --by           name for the "Processed by" line; today's date is added.
                 Without it, that line shows only the flight, season and GS-14
                 revision.

Put quotes around folder names that contain spaces. If "python" is not
recognized, try "py" instead. The other mines work the same way: BSM_..., DPS_...

Other options (python gs14_cover.py --help lists them all):
  --overwrite         replace results already in the output folder. Without it
                      the routine stops rather than write over them.
  --parcels FILE      parcel layer, if it is kept in another folder
  --settings FILE     use a different settings file
  --compare WORKBOOK  check the result against an earlier workbook (step 5)


3. WHAT YOU GET
  SITE_YYYYMMDD_cover.xlsx   sheets "Parcels" and "Bare patches"
  SITE_YYYYMMDD_class.tif    1 Bare, 2 Sparse, 3 Established, 4 Unclassified,
                             0 outside the reportable area (no data)
The screen lists each parcel's cover and status, then "Please check" notes:
RE-FLY parcels, NEW parcels with bare patches, patches whose mean position
falls off the patch, parcels that run off the maps. These notes are not in the
workbook. Read them before passing the patch list to a crew.


4. IF IT SAYS "STOPPED"
Nothing has been written. The message gives the reason.
  "failed the GS-14 section 3.1 check"   A map is missing or unreadable, the two
      maps do not match, or they are not in EPSG:26917. Return the flight to the
      processing queue.
  Anything else   A problem with the flight name, parcel layer, settings file or
      output folder. Correct what the message names and run it again.


5. CHECKING AGAINST AN EARLIER WORKBOOK
Add --compare and the workbook. Send the results to a different folder, because
the file names are the same:

  python gs14_cover.py SVB_20260813 --data D:\flights\SVB --out D:\check --compare D:\flights\SVB\SVB_20260813_cover.xlsx

The routine prints AGREES or DOES NOT AGREE by the GS-14 section 5 limits, and
lists every difference outside them. The results are written either way.


6. CHANGING THRESHOLDS, SEASONS OR TARGETS
Open gs14_settings.toml in Notepad, change the value, save. Each setting has its
GS-14 section beside it. If a value is missing or makes no sense (for example, a
date that falls in no season), the routine stops and says which.
  - Change the "procedure" line when GS-14 gets a new revision; it is printed in
    every workbook.
  - Keep a copy of the old settings file. Use it with --settings to rerun a
    flight under the earlier limits.


7. WHERE THE ROUTINE GOES BEYOND GS-14
  - Parcels that run past the edge of the maps. GS-14 does not cover this. Up to
    1 % of a parcel is left out of the figures, as in the August 2026 workbook
    (R01). Above 1 %, the missing pixels count as Unclassified, so a parcel the
    flight only partly covered comes out as RE-FLY. The limit is [map_edge] in
    the settings file.
  - Maps that pass section 3.1 but do not have 1 m pixels or the 65535 no-data
    value (section 2.1) also stop the run.
```

## SVB\_20260813\_class.tif

[Open the file](output/SVB_20260813_class.tif) · picture, 16 KB

Picture, 684 x 526 pixels (16 KB).

## SVB\_20260813\_cover.xlsx

[Open the file](output/SVB_20260813_cover.xlsx) · Excel workbook, 9 KB

**Sheet: Parcels**

| Savage Branch Mine: reclamation vegetation cover |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Flight SVB\_20260813   Season: Growing   GS-14 Rev 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parcel | Seeded | Age (mo) | Target cover % | Reportable ac | Classified % | Mean NDVI | Bare ac | Sparse ac | Established ac | Cover % | Bare patches | Largest patch ac | Status |
| R01 | 2021-10-18 | 57 | 85 | 3.41 | 100 | 0.719 | 0 | 0.01 | 3.4 | 99.9 | 0 | 0 | MEETS |
| R02 | 2022-03-09 | 53 | 85 | 4.16 | 100 | 0.652 | 0.03 | 0.18 | 3.95 | 97.2 | 1 | 0.03 | MEETS |
| R03 | 2022-11-02 | 45 | 85 | 3.04 | 100 | 0.583 | 0.16 | 0.66 | 2.22 | 83.9 | 1 | 0.12 | BELOW |
| R04 | 2023-10-24 | 33 | 70 | 2.76 | 100 | 0.512 | 0.01 | 1.05 | 1.7 | 80.7 | 0 | 0 | MEETS |
| R05 | 2024-03-20 | 28 | 70 | 3.05 | 100 | 0.54 | 0.25 | 0.73 | 2.07 | 79.9 | 2 | 0.17 | SPOT REPAIR |
| R06 | 2024-10-15 | 21 | 70 | 3.3 | 97.8 | 0.492 | 0.06 | 1.4 | 1.76 | 76.3 | 1 | 0.04 | MEETS |
| R07 | 2025-03-11 | 17 | 50 | 5.22 | 100 | 0.396 | 0.59 | 3.4 | 1.23 | 56.2 | 5 | 0.18 | SPOT REPAIR |
| R08 | 2025-04-02 | 16 | 50 | 4.15 | 100 | 0.483 | 0.21 | 2.03 | 1.91 | 70.6 | 3 | 0.08 | MEETS |
| R09 | 2025-10-21 | 9 | 50 | 4.05 | 100 | 0.36 | 0.82 | 2.67 | 0.56 | 46.8 | 4 | 0.3 | BELOW |
| R10 | 2025-10-29 | 9 | 50 | 3.88 | 100 | 0.398 | 0.46 | 2.49 | 0.93 | 56 | 5 | 0.12 | SPOT REPAIR |
| R11 | 2026-03-17 | 4 |   | 5.01 | 100 | 0.244 | 2.81 | 2.19 | 0.01 | 22.1 | 5 | 2.22 | NEW |
| R13 | 2025-09-30 | 10 | 50 | 5.24 | 100 | 0.417 | 0.36 | 3.61 | 1.27 | 58.7 | 5 | 0.1 | SPOT REPAIR |
| SITE |   |   |   | 47.26 | 99.8 | 0.467 | 5.74 | 20.42 | 21.03 | 66.2 | 32 | 2.22 |   |

**Sheet: Bare patches**

| Savage Branch Mine: reclamation vegetation cover, bare patches |   |   |   |   |   |
|---|---|---|---|---|---|
| Flight SVB\_20260813   Season: Growing   GS-14 Rev 4 |   |   |   |   |   |
| Patch | Parcel | Area m2 | Area ac | Easting | Northing |
| R02-B01 | R02 | 118 | 0.03 | 273612 | 3,623,189.80 |
| R03-B01 | R03 | 504 | 0.12 | 273686 | 3,623,198.20 |
| R05-B01 | R05 | 701 | 0.17 | 273944 | 3623217 |
| R05-B02 | R05 | 261 | 0.06 | 273911 | 3,623,142.10 |
| R06-B01 | R06 | 163 | 0.04 | 273418 | 3,623,061.30 |
| R07-B01 | R07 | 732 | 0.18 | 273679 | 3,623,093.10 |
| R07-B02 | R07 | 567 | 0.14 | 273528 | 3,623,117.70 |
| R07-B03 | R07 | 473 | 0.12 | 273591 | 3,623,035.40 |
| R07-B04 | R07 | 161 | 0.04 | 273533 | 3623036 |
| R07-B05 | R07 | 153 | 0.04 | 273665 | 3,623,036.40 |
| R08-B01 | R08 | 331 | 0.08 | 273732 | 3,623,013.40 |
| R08-B02 | R08 | 317 | 0.08 | 273824 | 3,623,087.10 |
| R08-B03 | R08 | 148 | 0.04 | 273760 | 3,623,099.50 |
| R09-B01 | R09 | 1212 | 0.3 | 273938 | 3,623,026.20 |
| R09-B02 | R09 | 1006 | 0.25 | 273886 | 3623075 |
| R09-B03 | R09 | 817 | 0.2 | 273904 | 3,622,991.50 |
| R09-B04 | R09 | 226 | 0.06 | 273859 | 3622974 |
| R10-B01 | R10 | 493 | 0.12 | 273450 | 3,622,977.30 |
| R10-B02 | R10 | 469 | 0.12 | 273390 | 3,622,999.20 |
| R10-B03 | R10 | 416 | 0.1 | 273398 | 3,622,917.60 |
| R10-B04 | R10 | 200 | 0.05 | 273430 | 3,622,881.10 |
| R10-B05 | R10 | 134 | 0.03 | 273417 | 3,623,011.40 |
| R11-B01 | R11 | 8981 | 2.22 | 273588 | 3,622,911.30 |
| R11-B02 | R11 | 1371 | 0.34 | 273540 | 3,622,957.40 |
| R11-B03 | R11 | 466 | 0.12 | 273531 | 3,622,992.70 |
| R11-B04 | R11 | 159 | 0.04 | 273612 | 3,622,978.30 |
| R11-B05 | R11 | 150 | 0.04 | 273509 | 3,622,979.20 |
| R13-B01 | R13 | 424 | 0.1 | 273868 | 3,622,921.20 |
| R13-B02 | R13 | 302 | 0.07 | 273840 | 3,622,860.50 |
| R13-B03 | R13 | 226 | 0.06 | 273848 | 3,622,954.70 |
| R13-B04 | R13 | 181 | 0.04 | 273885 | 3,622,831.50 |
| R13-B05 | R13 | 131 | 0.03 | 273876 | 3,622,865.60 |

## SVB\_20261112\_class.tif

[Open the file](output/SVB_20261112_class.tif) · picture, 17 KB

Picture, 694 x 538 pixels (17 KB).

## SVB\_20261112\_cover.xlsx

[Open the file](output/SVB_20261112_cover.xlsx) · Excel workbook, 9 KB

**Sheet: Parcels**

| Savage Branch Mine: reclamation vegetation cover |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Flight SVB\_20261112   Season: Dormant   GS-14 Rev 4 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Parcel | Seeded | Age (mo) | Target cover % | Reportable ac | Classified % | Mean NDVI | Bare ac | Sparse ac | Established ac | Cover % | Bare patches | Largest patch ac | Status |
| R02 | 2022-03-09 | 56 | 85 | 4.16 | 100 | 0.429 | 0.03 | 0.08 | 4.05 | 98.3 | 1 | 0.03 | MEETS |
| R03 | 2022-11-02 | 48 | 85 | 3.04 | 100 | 0.342 | 0.39 | 0.75 | 1.9 | 74.7 | 4 | 0.13 | BELOW |
| R04 | 2023-10-24 | 36 | 85 | 2.76 | 100 | 0.308 | 0.06 | 1.43 | 1.27 | 71.8 | 1 | 0.06 | BELOW |
| R05 | 2024-03-20 | 31 | 70 | 3.04 | 100 | 0.338 | 0.21 | 0.95 | 1.88 | 77.3 | 2 | 0.17 | SPOT REPAIR |
| R06 | 2024-10-15 | 24 | 70 | 3.3 | 100 | 0.348 | 0.02 | 0.98 | 2.3 | 84.5 | 0 | 0 | MEETS |
| R07 | 2025-03-11 | 20 | 70 | 5.22 | 100 | 0.26 | 0.61 | 3.47 | 1.14 | 55 | 5 | 0.16 | BELOW |
| R08 | 2025-04-02 | 19 | 70 | 4.15 | 100 | 0.385 | 0.04 | 1.12 | 2.99 | 85.6 | 1 | 0.03 | MEETS |
| R09 | 2025-10-21 | 12 | 50 | 4.05 | 100 | 0.254 | 0.54 | 2.79 | 0.72 | 52.2 | 2 | 0.3 | SPOT REPAIR |
| R10 | 2025-10-29 | 12 | 50 | 3.88 | 94.2 | 0.322 | 0.12 | 1.89 | 1.64 | 70.7 | 1 | 0.11 | SPOT REPAIR |
| R11 | 2026-03-17 | 7 | 50 | 5.01 | 96.5 | 0.239 | 0.78 | 3.45 | 0.61 | 48.2 | 5 | 0.3 | BELOW |
| R12 | 2026-09-23 | 1 |   | 3.03 | 97.2 | 0.115 | 2.93 | 0.02 | 0 | 0.4 | 1 | 2.93 | NEW |
| R13 | 2025-09-30 | 13 | 50 | 5.25 | 65.9 | 0.296 | 0.19 | 2.18 | 1.09 | 63.1 | 2 | 0.1 | RE-FLY |
| SITE |   |   |   | 46.9 | 95.1 | 0.303 | 5.93 | 19.12 | 19.57 | 65.3 | 25 | 2.93 |   |

**Sheet: Bare patches**

| Savage Branch Mine: reclamation vegetation cover, bare patches |   |   |   |   |   |
|---|---|---|---|---|---|
| Flight SVB\_20261112   Season: Dormant   GS-14 Rev 4 |   |   |   |   |   |
| Patch | Parcel | Area m2 | Area ac | Easting | Northing |
| R02-B01 | R02 | 121 | 0.03 | 273612 | 3,623,189.80 |
| R03-B01 | R03 | 506 | 0.13 | 273686 | 3,623,198.10 |
| R03-B02 | R03 | 443 | 0.11 | 273732 | 3623231 |
| R03-B03 | R03 | 383 | 0.09 | 273706 | 3,623,172.40 |
| R03-B04 | R03 | 260 | 0.06 | 273684 | 3,623,249.90 |
| R04-B01 | R04 | 230 | 0.06 | 273788 | 3,623,166.80 |
| R05-B01 | R05 | 703 | 0.17 | 273944 | 3,623,217.10 |
| R05-B02 | R05 | 128 | 0.03 | 273966 | 3,623,141.90 |
| R07-B01 | R07 | 648 | 0.16 | 273680 | 3,623,094.80 |
| R07-B02 | R07 | 548 | 0.14 | 273528 | 3,623,118.10 |
| R07-B03 | R07 | 396 | 0.1 | 273669 | 3,623,032.50 |
| R07-B04 | R07 | 297 | 0.07 | 273499 | 3,623,086.20 |
| R07-B05 | R07 | 176 | 0.04 | 273533 | 3,623,035.90 |
| R08-B01 | R08 | 134 | 0.03 | 273760 | 3,623,099.60 |
| R09-B01 | R09 | 1222 | 0.3 | 273938 | 3,623,025.80 |
| R09-B02 | R09 | 575 | 0.14 | 273902 | 3622997 |
| R10-B01 | R10 | 444 | 0.11 | 273450 | 3,622,977.40 |
| R11-B01 | R11 | 1220 | 0.3 | 273613 | 3,622,940.90 |
| R11-B02 | R11 | 786 | 0.19 | 273545 | 3,622,897.80 |
| R11-B03 | R11 | 473 | 0.12 | 273500 | 3,622,896.90 |
| R11-B04 | R11 | 417 | 0.1 | 273536 | 3,622,963.70 |
| R11-B05 | R11 | 152 | 0.04 | 273585 | 3,622,902.40 |
| R12-B01 | R12 | 11840 | 2.93 | 273703 | 3,622,910.30 |
| R13-B01 | R13 | 417 | 0.1 | 273868 | 3,622,921.20 |
| R13-B02 | R13 | 289 | 0.07 | 273840 | 3,622,860.40 |
