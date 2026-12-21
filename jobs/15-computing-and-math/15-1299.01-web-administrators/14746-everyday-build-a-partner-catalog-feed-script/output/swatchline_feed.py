#!/usr/bin/env python3
"""
Nightly Swatchline catalog feed (their spec 2.3, supplier SL-40718).

    python3 swatchline_feed.py <exports folder> <output folder> <YYYY-MM-DD>

Reads    web_catalog_<date>.csv, erp_items_<date>.csv, color_terms_<date>.csv
Writes   SL-40718_full_<YYYYMMDD>.xml   (only once it has passed the schema)
Stderr   what was sent, what was left out and why. Cron mails this every night.
Exit 0   a feed was written. Items that were left out are listed on stderr.
Exit 1   no feed was written. Swatchline keeps showing the previous night's.
Exit 2   wrong arguments.

Python 3.9, standard library only, plus xmllint.

What to edit, all in the SETTINGS block below:
    a new color, finish, country or category   -> the maps
    what gets listed, price and stock rules    -> "JUDY'S RULES"

Two brakes stop a bad export from emptying our Swatchline listing (every feed
is a full feed, so whatever is missing from it disappears from their site):
    - more than MAX_HELD_SHARE of the variants can't be completed
    - the feed shrinks by more than MAX_DROP_SHARE since the last one
If the second one fires and the drop is real, run once more with --force at
the end of the command.
"""

import csv
import html
import os
import re
import subprocess
import sys
import traceback
import xml.etree.ElementTree as ET
from collections import Counter, OrderedDict
from datetime import datetime
from decimal import ROUND_HALF_UP, Decimal, InvalidOperation
from fractions import Fraction
from urllib.parse import quote, urlsplit

# ===========================================================================
# SETTINGS
# ===========================================================================

SUPPLIER_ID = "SL-40718"
NAMESPACE = "urn:swatchline:catalog:2.3"
SCHEMA_NAME = "swatchline_catalog_2.3.xsd"
SCHEMA_PATH = "/srv/feeds/swatchline/" + SCHEMA_NAME   # env SWATCHLINE_XSD overrides
TIMEZONE = "America/Los_Angeles"

MAX_HELD_SHARE = 0.20
MAX_DROP_SHARE = 0.25
KEEP_OLD_FEEDS = 14        # older feeds kept in the output folder as .xml.old

# --- JUDY'S RULES (her email of 10 Sep 2026) -------------------------------

# Not listed, by top-level web category.
SKIP_CATEGORIES = {
    "samples": "samples (they feed the sample button instead)",
    "setting materials": "grout, mortar, sealer",
    "outlet": "outlet lots and remnants",
}
# Not listed, by maker (web brand or ERP vendor, first word).
SKIP_MAKERS = {
    "ravello": "Ravello",
    "setwell": "grout, mortar, sealer",
}
DISCONTINUED_TYPE = "D"    # never listed, even with boxes left
MIN_FREE_UNITS = 5         # on hand less committed; fewer than this = backorder
IN_STOCK_DAYS = 3          # lead time when it is here

# --- Our words -> Swatchline's words ---------------------------------------

# Web color name -> ColorFamily. Keyed by color and not by the site's filter
# group, because four of our groups split across two or more of theirs.
COLOR_FAMILY = {
    "white": ["Bianco", "Calacatta", "Carrara", "Chalk White", "Limewash", "Snow"],
    "cream": ["Crema", "Eggshell", "Ivory"],
    "beige": ["Jura Beige", "Oatmeal", "Sand"],
    "brown": ["Oak", "Umber", "Walnut"],
    "gray": ["Ash", "Bay Fog", "Graphite", "Grigio"],
    "black": ["Ink", "Nero"],
    "blue": ["Cobalt", "Indigo", "Pacific Blue"],
    "green": ["Celadon", "Eucalyptus", "Moss", "Olive"],
    "yellow": ["Lemon", "Mustard"],
    "orange": ["Cotto", "Terracotta"],
    "red": ["Oxblood"],
    "pink": ["Dusty Rose"],
    "multicolor": ["Azulejo", "Cadiz", "Confetti", "Fez Star", "Girasol",
                   "Harlequin", "Luna Medallion", "Noe Check", "Triana",
                   "Vine Scroll"],
}
# A color nobody has mapped yet can still go out if its filter group means one
# thing only. Anything else is left out until it is added above.
FILTER_GROUP_FAMILY = {"whites": "white", "greys": "gray", "blacks": "black",
                       "patterned": "multicolor"}

FINISH = {
    "gloss": "glossy", "glossy": "glossy",
    "satin": "satin",
    "matt": "matte", "matte": "matte", "natural": "matte",
    "crackle glaze": "crackle",
    "honed": "honed",
    "polished": "polished",
    "grip": "textured",
    "tumbled": "tumbled",
}

# Web category -> CategoryCode. On both the wall and the floor list = floor.
CATEGORY = {
    "Tile > Ceramic > Wall": "TIL-CER-WAL",
    "Tile > Ceramic > Floor": "TIL-CER-FLR",
    "Tile > Porcelain > Wall": "TIL-POR-WAL",
    "Tile > Porcelain > Floor": "TIL-POR-FLR",
    "Tile > Glass": "TIL-GLS",
    "Tile > Zellige": "TIL-ZEL",
    "Tile > Cement": "TIL-CEM",
    "Tile > Mosaic > Wall": "TIL-MOS-WAL",
    "Tile > Mosaic > Floor": "TIL-MOS-FLR",
    "Tile > Trim & Edge": "TIL-TRM",
    "Stone > Marble": "STN-MAR",
    "Stone > Limestone": "STN-LIM",
    "Stone > Terrazzo": "STN-TRZ",
}
DCOF_CATEGORIES = {"TIL-CER-FLR", "TIL-POR-FLR", "TIL-CEM", "TIL-MOS-FLR",
                   "STN-MAR", "STN-LIM", "STN-TRZ", "STN-OTH"}

UNIT_OF_SALE = {"BX": "box", "SH": "sheet", "EA": "piece"}

# ISO alpha-3 -> alpha-2. The first nine are in use; the rest are other places
# tile and stone come from.
COUNTRY = {
    "USA": "US", "ESP": "ES", "ITA": "IT", "PRT": "PT", "DEU": "DE",
    "MEX": "MX", "MAR": "MA", "TUR": "TR", "CHN": "CN",
    "ARG": "AR", "AUS": "AU", "AUT": "AT", "BEL": "BE", "BGR": "BG",
    "BRA": "BR", "CAN": "CA", "CHE": "CH", "COL": "CO", "CZE": "CZ",
    "DNK": "DK", "DOM": "DO", "EGY": "EG", "FRA": "FR", "GBR": "GB",
    "GRC": "GR", "GTM": "GT", "HRV": "HR", "IDN": "ID", "IND": "IN",
    "IRL": "IE", "IRN": "IR", "ISR": "IL", "JPN": "JP", "KOR": "KR",
    "LBN": "LB", "MYS": "MY", "NIC": "NI", "NLD": "NL", "NOR": "NO",
    "PAK": "PK", "PER": "PE", "PHL": "PH", "POL": "PL", "ROU": "RO",
    "SWE": "SE", "THA": "TH", "TUN": "TN", "TWN": "TW", "UKR": "UA",
    "VNM": "VN", "ZAF": "ZA",
}

# ===========================================================================
# Reading the exports
# ===========================================================================

WEB_COLUMNS = ["ID", "Type", "SKU", "Name", "Published", "Short description",
               "Description", "Weight (lbs)", "Regular price", "Categories",
               "Images", "Parent", "Brands", "Attribute 1 name",
               "Attribute 1 value(s)", "Product URL"]
ERP_COLUMNS = ["ITEM NO", "VENDOR", "STK TYPE", "UM", "SF/UM", "PC/UM",
               "ON HAND", "COMMITTED", "LT WKS", "CTRY"]
COLOR_COLUMNS = ["name", "filter_group"]


class Fatal(Exception):
    """No feed tonight."""


class Missing(Exception):
    """One required Swatchline field can't be filled for one item."""


def read_csv(path, encoding, required):
    if not os.path.isfile(path):
        raise Fatal("Export not found: %s" % path)
    with open(path, encoding=encoding, errors="replace", newline="") as fh:
        reader = csv.DictReader(fh)
        absent = [c for c in required if c not in (reader.fieldnames or [])]
        if absent:
            raise Fatal("%s has no column: %s" % (path, ", ".join(absent)))
        width = len(reader.fieldnames)
        rows = []
        short = False
        for row in reader:
            short = any(v is None for v in row.values())
            row.pop(None, None)
            rows.append({k: (v or "").strip() for k, v in row.items()})
    if not rows:
        raise Fatal("%s has no rows" % path)
    if short:
        raise Fatal("%s stops part way through its last row (%d columns "
                    "expected). The export looks cut off." % (path, width))
    return rows


def erp_key(sku):
    return re.sub(r"[^A-Z0-9]", "", sku.upper())


def attributes(row):
    """{'color': 'Chalk White', ...}. The position of each one varies."""
    out = {}
    n = 1
    while "Attribute %d name" % n in row:
        name = row["Attribute %d name" % n].lower()
        value = row.get("Attribute %d value(s)" % n, "")
        if name and value:
            out[name] = value
        n += 1
    return out


def one_value(attrs, parent_attrs, name):
    """The variation's value, or the parent's if the parent has just one."""
    if attrs.get(name):
        return attrs[name].replace("\\,", ",")
    value = parent_attrs.get(name, "")
    if re.search(r"(?<!\\),", value):
        raise Missing("the website doesn't say which %s this is (parent has: %s)"
                      % (name, value))
    if not value:
        raise Missing("no %s on the website" % name)
    return value.replace("\\,", ",")


# ===========================================================================
# Numbers
# ===========================================================================

def number(text, what):
    text = text.replace(",", "").replace("$", "").strip()
    if not text:
        raise Missing("%s is blank" % what)
    if text.endswith("-"):                 # some ERP reports print 3- for -3
        text = "-" + text[:-1]
    try:
        value = Decimal(text)
    except InvalidOperation:
        raise Missing("%s is not a number: %r" % (what, text))
    if not value.is_finite():
        raise Missing("%s is not a number: %r" % (what, text))
    return value


def fixed(value, places, what):
    """Rounded half up. Must still be above zero, the schema insists."""
    if isinstance(value, Fraction):
        value = Decimal(value.numerator) / Decimal(value.denominator)
    out = value.quantize(Decimal(1).scaleb(-places), rounding=ROUND_HALF_UP)
    if out <= 0:
        raise Missing("%s comes out as %s" % (what, out))
    return str(out)


NUM = r"(\d+[- ]\d+/\d+|\d+/\d+|\d*\.\d+|\d+)"
MM_PER = {"in": Fraction(254, 10), '"': Fraction(254, 10), "inch": Fraction(254, 10),
          "inches": Fraction(254, 10), "cm": Fraction(10), "mm": Fraction(1)}
UNIT = r'(inches|inch|in|"|cm|mm)'


def to_fraction(text):
    """'9-3/16' -> 147/16"""
    total = Fraction(0)
    for part in re.split(r"[- ]", text):
        total += Fraction(part)
    return total


def face_mm(size):
    """(width, length) in mm, shorter side first. Mosaics: the sheet."""
    text = size.lower().replace("\u00d7", "x")
    if " on " in text:                     # '1 in hex on 11-7/8 x 12 in sheet'
        text = text.split(" on ", 1)[1]
    found = re.match(r"\s*%s\s*%s?\s*x\s*%s\s*%s(?![a-z])" % (NUM, UNIT, NUM, UNIT), text)
    if not found:
        raise Missing("can't read a width and length from size %r" % size)
    try:
        a = to_fraction(found.group(1)) * MM_PER[found.group(2) or found.group(4)]
        b = to_fraction(found.group(3)) * MM_PER[found.group(4)]
    except ZeroDivisionError:
        raise Missing("can't read size %r" % size)
    return min(a, b), max(a, b)


def thickness_mm(text):
    found = re.match(r"\s*%s\s*%s\s*$" % (NUM, UNIT), text.lower())
    if not found:
        raise Missing("can't read thickness %r" % text)
    try:
        return to_fraction(found.group(1)) * MM_PER[found.group(2)]
    except ZeroDivisionError:
        raise Missing("can't read thickness %r" % text)


SQM_PER_SQFT = Decimal("0.09290304")
KG_PER_LB = Decimal("0.45359237")

# ===========================================================================
# Words and links
# ===========================================================================

def squeeze(text):
    text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\u200b\ufeff\ufffe\uffff]", "", text)
    return re.sub(r"\s+", " ", text).strip()   # \s covers non-breaking spaces


def plain_text(markup):
    """Web description -> plain text: no tags, entities or shortcodes."""
    text = markup.replace("\\r", "").replace("\\n", "\n")   # literal \n in the export
    text = re.sub(r"(?is)<(script|style)\b.*?</\1>|<!--.*?-->", " ", text)
    text = re.sub(r"\[/?[a-z][\w-]*(?:\s[^\[\]]*)?/?\]", " ", text)
    # Each bullet becomes a sentence of its own.
    text = re.sub(r"(?is)\s*([^\s>])\s*</li>",
                  lambda m: m.group(1) + (" " if m.group(1) in ".!?;:" else ". "), text)
    text = re.sub(r"(?i)</?(a|abbr|b|em|i|small|span|strong|sub|sup|u)(\s[^>]*)?>", "", text)
    text = re.sub(r"<[a-zA-Z/!][^>]*>", " ", text)
    text = html.unescape(text)
    if re.search(r"&(#\d+|#x[0-9a-f]+|[a-z]+\d*);", text, re.I):   # escaped twice
        text = html.unescape(text)
    return squeeze(text)


def description(row):
    text = plain_text(row["Description"]) or plain_text(row["Short description"])
    if not text:
        raise Missing("no description on the website")
    if len(text) > 800:
        ends = [m.end(1) for m in re.finditer(r'([.!?]["\u201d\u2019)]*)\s+(?=[A-Z0-9"\u201c])', text)
                if m.end(1) <= 800]
        if not ends:
            raise Missing("description is over 800 characters with nowhere to cut it")
        text = text[:ends[-1]]
    if len(text) < 40:
        raise Missing("description is under 40 characters: %r" % text)
    return text


def product_name(raw):
    name = squeeze(html.unescape(re.sub(r"<[^>]*>", " ", raw)))
    promo = r"(?:new(?: arrival)?|(?:on )?sale|clearance)"
    name = re.sub(r"(?i)^[\s*(\[]*%s\s*[!:*)\]]+[\s\-\u2013\u2014]*" % promo, "", name)
    name = re.sub(r"(?i)\s*[\-\u2013\u2014!*(\[][\s!*(\[]*%s[\s!*)\]]*$" % promo, "", name)
    name = re.sub(r"^(?:NEW|SALE)\s+|\s+(?:NEW|SALE)\s*!*$", "", name).strip()
    if not 3 <= len(name) <= 80:
        raise Missing("product name is %d characters, 3 to 80 allowed" % len(name))
    return name


def short_text(text, low, high, what):
    text = squeeze(html.unescape(text))
    if not low <= len(text) <= high:
        raise Missing("%s is %s" % (what, "blank" if not text else
                      "%d characters, %d to %d allowed" % (len(text), low, high)))
    return text


def https_url(url):
    url = re.sub(r"(?i)^http://", "https://", url.strip())
    parts = urlsplit(url)
    if parts.scheme != "https" or not parts.netloc:
        raise Missing("not a web address: %r" % url)
    # The bytes are encoded exactly as the site has them; anything that is
    # already percent-encoded stays as it is.
    url = quote(url, safe="%/:?=&#+,;@!$'()*~[]")
    if len(url) > 500:
        raise Missing("web address is over 500 characters")
    return url


def image_url(url):
    url = https_url(url).split("?")[0].split("#")[0]
    if url.lower().endswith(".webp"):      # the .jpg original is always beside it
        url = url[:-5]
        if not re.search(r"\.(jpg|jpeg|png)$", url):
            url += ".jpg"
    if not re.search(r"\.(jpg|jpeg|png)$", url):
        raise Missing("image is not .jpg or .png: %s" % url)
    return url


def split_images(text):
    return [u for u in re.split(r"\s*,\s*(?=https?://)", text.strip()) if u]


# ===========================================================================
# Swatchline values
# ===========================================================================

def category_code(categories):
    codes = []
    for part in html.unescape(categories).split(","):
        code = CATEGORY.get(re.sub(r"\s*>\s*", " > ", part.strip()))
        if code and code not in codes:
            codes.append(code)             # 'New Arrivals' and the like drop out
    if "TIL-TRM" in codes:
        return "TIL-TRM"
    mosaic = [c for c in codes if c.startswith("TIL-MOS")]
    codes = mosaic or codes
    for wall in [c for c in codes if c.endswith("-WAL")]:
        if wall[:-3] + "FLR" in codes:
            codes.remove(wall)
    if len(codes) != 1:
        raise Missing("no single Swatchline category for web category %r" % categories)
    return codes[0]


def absorption_class(text):
    """Class, or None if what is published spans two bands."""
    figures = [Decimal(x) for x in re.findall(r"\d+(?:\.\d+)?", text)]
    if not figures:
        return None

    def band(value):
        if value <= Decimal("0.5"):
            return "impervious"
        if value <= 3:
            return "vitreous"
        return "semi_vitreous" if value <= 7 else "non_vitreous"

    bands = {band(v) for v in figures}
    return bands.pop() if len(bands) == 1 else None


def dcof(text, finish):
    """'0.60', or None for untested. Handles 'Natural 0.46 / Grip 0.62'."""
    if not text or re.search(r"(?i)not tested|untested|^n/?a$|^none$", text):
        return None
    for part in text.split("/"):
        found = re.match(r"^\s*([A-Za-z ]*?)\s*[:\u2265>=]*\s*(\d*\.\d+)\s*$", part)
        if not found:
            break
        label, value = found.group(1).lower(), Decimal(found.group(2))
        if label in ("", finish.lower()):
            if not Decimal("0.10") <= value <= Decimal("1.20"):
                raise Missing("DCOF %s is outside 0.10 to 1.20" % value)
            return fixed(value, 2, "DCOF")
    raise Missing("can't read a DCOF for %s from %r" % (finish, text))


def availability(item):
    kind = item["STK TYPE"].upper()
    if kind not in ("S", "M"):
        raise Missing("ERP stock type is %r" % kind)
    if kind == "S":
        free = number(item["ON HAND"], "ERP on hand") - number(item["COMMITTED"], "ERP committed")
        if free >= MIN_FREE_UNITS:
            return "in_stock", IN_STOCK_DAYS
    weeks = number(item["LT WKS"], "ERP lead time")
    if weeks <= 0:
        raise Missing("ERP lead time is %s weeks" % weeks)
    days = (weeks * 7).to_integral_value(rounding="ROUND_CEILING")
    return ("made_to_order" if kind == "M" else "backorder"), int(days)


# ===========================================================================
# Building
# ===========================================================================

class Report:
    def __init__(self):
        self.held = OrderedDict()      # sku -> (name, {reason: [fields]})
        self.by_choice = OrderedDict() # reason -> [skus]
        self.notes = []

    def hold(self, sku, name, problems):
        self.held[sku] = (name, problems)

    def skip(self, reason, sku):
        self.by_choice.setdefault(reason, []).append(sku)

    def note(self, text):
        if text not in self.notes:
            self.notes.append(text)


class Problems(OrderedDict):
    """reason -> [Swatchline fields it blocks]"""

    def attempt(self, field, func, *args):
        try:
            return func(*args)
        except Missing as err:
            self.setdefault(str(err), []).append(field)
            return None


def build_product(parent, report):
    """Product-level fields, shared by all its variants."""
    bad = Problems()
    out = {"id": "CST-" + parent["ID"]}    # the WooCommerce ID: every product has
    if not re.match(r"^\d+$", parent["ID"]):   # one and editing a SKU doesn't move it
        bad["no product ID in the web export"] = ["Product/@id"]
    out["Name"] = bad.attempt("Name", product_name, parent["Name"])
    if out["Name"] and re.search(r"(?i)\b(new|sale)\b|\d\s*x\s*\d", out["Name"]):
        report.note("%s: check the name, Swatchline wants no New/Sale or sizes in it"
                    % out["Name"])
    out["Brand"] = bad.attempt("Brand", short_text, parent["Brands"], 2, 60, "brand")
    out["CategoryCode"] = bad.attempt("CategoryCode", category_code, parent["Categories"])
    out["Description"] = bad.attempt("Description", description, parent)
    out["ProductUrl"] = bad.attempt("ProductUrl", https_url, parent["Product URL"])
    images = []
    for url in split_images(parent["Images"]):
        try:
            url = image_url(url)
            if url not in images:
                images.append(url)
        except Missing as err:
            report.note("%s: one picture not sent, %s" % (parent["Name"], err))
    out["Images"] = images[:8]
    if not images:
        bad["no usable product picture on the website"] = ["Images/ImageUrl"]
    for field in ("Name", "Description"):
        if out[field] and "\ufffd" in out[field]:
            bad.setdefault("unreadable character in the web export", []).append(field)
    return out, bad


def swatchline_sku(sku):
    out = re.sub(r"[^A-Z0-9-]", "-", sku.upper())
    if not 3 <= len(out) <= 24:
        raise Missing("SKU is %d characters, 3 to 24 allowed" % len(out))
    return out


def build_variant(row, parent, product, item, colors, groups, samples, report):
    """Every field for one variant. item is its ERP row or None."""
    bad = Problems()
    out = OrderedDict()
    sku = row["SKU"]
    own, inherited = attributes(row), attributes(parent)
    code = product["CategoryCode"]
    trim = code == "TIL-TRM"

    def attr(name):
        return one_value(own, inherited, name)

    out["sku"] = bad.attempt("Variant/@sku", swatchline_sku, sku)
    if out["sku"] != sku:
        out["SupplierSku"] = bad.attempt("SupplierSku", short_text, sku, 1, 40, "SKU")
    blocks = sku.upper().split("-")
    sample = "S-%s-%s" % (blocks[0], blocks[-1])
    if sample in samples:
        out["SampleSku"] = sample

    # --- from the website ---
    color = bad.attempt("ColorName", lambda: short_text(attr("color"), 2, 40, "color"))
    out["ColorName"] = color
    if color is None:
        bad.setdefault("no color, so no color family", []).append("ColorFamily")
    else:
        family = colors.get(color.lower())
        if not family:
            group = groups.get(color.lower(), "")
            family = FILTER_GROUP_FAMILY.get(group.lower())
            if family:
                report.note("New color %r sent as %s, from its filter group %r. "
                            "Add it to COLOR_FAMILY in the script." % (color, family, group))
            else:
                bad["color %r isn't in COLOR_FAMILY in the script yet" % color] = ["ColorFamily"]
        out["ColorFamily"] = family

    finish = bad.attempt("Finish", attr, "finish")
    if finish is not None:
        out["Finish"] = FINISH.get(finish.lower())
        if not out["Finish"]:
            bad["finish %r isn't in FINISH in the script yet" % finish] = ["Finish"]

    face = None
    size = bad.attempt("WidthMm, LengthMm", attr, "size")
    if size is not None:
        face = bad.attempt("WidthMm, LengthMm", face_mm, size)
    if face:
        out["WidthMm"] = bad.attempt("WidthMm", fixed, face[0], 1, "width")
        out["LengthMm"] = bad.attempt("LengthMm", fixed, face[1], 1, "length")
    out["ThicknessMm"] = bad.attempt(
        "ThicknessMm", lambda: fixed(thickness_mm(attr("thickness")), 1, "thickness"))

    absorbs = own.get("water absorption") or inherited.get("water absorption")
    if absorbs:
        out["WaterAbsorptionClass"] = absorption_class(absorbs)
        if not out["WaterAbsorptionClass"]:
            report.note("%s: water absorption %r fits no single band, not sent" % (sku, absorbs))

    if code in DCOF_CATEGORIES and finish is not None:
        text = own.get("dcof (wet)") or inherited.get("dcof (wet)", "")
        if not text:
            report.note("%s: no DCOF on the website, sent as untested" % sku)
        value = bad.attempt("DcofWet or DcofUntested", dcof, text, finish)
        out["DcofWet" if value else "DcofUntested"] = value or ""

    pounds = row["Weight (lbs)"] or parent["Weight (lbs)"]
    out["ShippingWeightKg"] = bad.attempt(
        "ShippingWeightKg",
        lambda: fixed(number(pounds, "web weight") * KG_PER_LB, 2, "weight"))
    price = bad.attempt(
        "ListPrice", lambda: number(row["Regular price"] or parent["Regular price"],
                                    "web regular price"))

    if row is not parent and row["Images"]:
        try:
            out["VariantImageUrl"] = image_url(split_images(row["Images"])[0])
        except Missing as err:
            report.note("%s: its own picture not sent, %s" % (sku, err))

    # --- from the ERP ---
    if item is None:
        fields = ["UnitOfSale", "PiecesPerUnit"]
        if not trim:
            fields.append("CoverageSqM")
        bad["no usable ERP item %s" % erp_key(sku)] = fields + [
            "CountryOfOrigin", "ListPrice", "Availability"]
        return out, bad

    unit = UNIT_OF_SALE.get(item["UM"].upper())
    out["UnitOfSale"] = unit
    if not unit:
        bad["ERP unit is %r" % item["UM"]] = ["UnitOfSale"]
    pieces = 1
    if unit == "box":
        pieces = bad.attempt("PiecesPerUnit", number, item["PC/UM"], "ERP pieces per unit")
        if pieces is not None and (pieces < 1 or pieces != int(pieces)):
            bad["ERP pieces per unit is %s" % pieces] = ["PiecesPerUnit"]
            pieces = None
    out["PiecesPerUnit"] = None if pieces is None else str(int(pieces))

    basis, divisor = "each", Decimal(1)
    sqft = Decimal(0)
    if not trim:
        sqft = bad.attempt("CoverageSqM", number, item["SF/UM"], "ERP SF/UM")
        if sqft is not None and (sqft < 0 or (sqft == 0 and unit != "piece")):
            bad["ERP SF/UM is %s on a tile sold by the %s" % (sqft, unit)] = ["CoverageSqM"]
            sqft = None
    if sqft:
        basis, divisor = "sqft", sqft
        out["CoverageSqM"] = bad.attempt("CoverageSqM", fixed, sqft * SQM_PER_SQFT, 3, "coverage")
        if face and pieces and unit:
            shape = Fraction(3, 4) if re.search(r"(?i)\bhex\b", size) and " on " not in size else 1
            measured = float(face[0] * face[1] * shape * int(pieces)) / 92903.04
            if not 0.5 < measured / float(sqft) < 2:
                # So far out that the price per sq ft would be nonsense.
                bad["ERP says %s sq ft per %s but size x pieces makes %.2f"
                    % (sqft, unit, measured)] = ["CoverageSqM", "ListPrice"]
            elif abs(measured - float(sqft)) > 0.1 * float(sqft):
                report.note("%s: ERP says %s sq ft per %s but size x pieces makes %.2f. "
                            "Sent as the ERP has it; the price per sq ft depends on it."
                            % (sku, sqft, unit, measured))
    if price is not None and sqft is not None:
        amount = bad.attempt("ListPrice", fixed, price / divisor, 2, "list price")
        out["ListPrice"] = (amount, basis)

    out["CountryOfOrigin"] = COUNTRY.get(item["CTRY"].upper())
    if not out["CountryOfOrigin"]:
        bad["ERP country %r isn't in COUNTRY in the script" % item["CTRY"]] = ["CountryOfOrigin"]
    out["Availability"] = bad.attempt("Availability", availability, item)
    return out, bad


def skip_reason(parent, items):
    """Judy's list, product level. None = list it."""
    for part in parent["Categories"].split(","):
        reason = SKIP_CATEGORIES.get(part.split(">")[0].strip().lower())
        if reason:
            return reason
    makers = [parent["Brands"], parent["Name"]] + [i["VENDOR"] for i in items if i]
    for maker in makers:
        words = maker.lower().split()
        if words and words[0] in SKIP_MAKERS:
            return SKIP_MAKERS[words[0]]
    return None


def build_catalog(web, erp, color_rows, report):
    """[(product fields, [variant fields, ...]), ...] in website order."""
    colors = {c.lower(): family for family, names in COLOR_FAMILY.items() for c in names}
    groups = {r["name"].lower(): r["filter_group"] for r in color_rows}

    items, doubles = {}, set()
    for row in erp:
        key = erp_key(row["ITEM NO"])
        if key in items and items[key] != row:
            doubles.add(key)
        items[key] = row
    for key in doubles:
        del items[key]
        report.note("ERP item %s is in the export twice with different figures, "
                    "so it was not used" % key)

    samples = {r["SKU"] for r in web if r["Published"] == "1"
               and "samples" in [c.split(">")[0].strip().lower() for c in r["Categories"].split(",")]}

    parents, children = OrderedDict(), {}
    by_sku = {r["SKU"]: r["ID"] for r in web if r["Type"] != "variation" and r["SKU"]}
    for row in web:
        if row["Type"] == "variation":
            ref = row["Parent"]
            pid = ref[3:].strip() if ref.lower().startswith("id:") else by_sku.get(ref)
            children.setdefault(pid, []).append(row)
        elif row["ID"] in parents:
            report.note("Web product ID %s is in the export twice, second one ignored" % row["ID"])
        else:
            parents[row["ID"]] = row
    for pid, rows in children.items():
        if pid not in parents:
            for row in rows:
                report.hold(row["SKU"] or "ID " + row["ID"], row["Name"],
                            {"its parent %r isn't in the web export" % row["Parent"]: ["(all)"]})

    catalog, seen = [], set()
    for pid, parent in parents.items():
        if parent["Published"] != "1":
            report.skip("not live on the site (draft or private)", parent["SKU"] or parent["Name"])
            continue
        if parent["Type"] == "simple":
            rows = [parent]
        elif parent["Type"] == "variable":
            rows = children.get(pid, [])
            if not rows:
                report.note("%s is live but has no variations in the web export" % parent["Name"])
        else:
            report.hold(parent["SKU"] or "ID " + pid, parent["Name"],
                        {"web product type is %r" % parent["Type"]: ["(all)"]})
            continue
        found = [items.get(erp_key(r["SKU"])) for r in rows]
        reason = skip_reason(parent, found)
        if reason:
            for row in rows:
                report.skip(reason, row["SKU"])
            continue

        try:
            product, product_bad = build_product(parent, report)
        except Exception as err:           # something nobody thought of: hold it, go on
            product, product_bad = None, {"unexpected error: %r" % err: ["(all)"]}
        variants = []
        for row, item in zip(rows, found):
            label = row["SKU"] or "ID " + row["ID"]
            if row["Published"] != "1":
                report.skip("not live on the site (draft or private)", label)
                continue
            if item and item["STK TYPE"].upper() == DISCONTINUED_TYPE:
                report.skip("discontinued in the ERP", label)
                continue
            problems = OrderedDict((k, list(v)) for k, v in product_bad.items())
            variant = {}
            if product:
                try:
                    variant, bad = build_variant(row, parent, product, item, colors,
                                                 groups, samples, report)
                    problems.update(bad)
                except Exception as err:
                    problems["unexpected error: %r" % err] = ["(all)"]
            if not problems and variant["sku"] in seen:
                problems["another item already uses SKU %s" % variant["sku"]] = ["Variant/@sku"]
            if problems:
                report.hold(label, row["Name"], problems)
            else:
                seen.add(variant["sku"])
                variants.append(variant)
        if variants:
            catalog.append((product, variants))
    return catalog


VARIANT_ORDER = ["SupplierSku", "SampleSku", "ColorName", "ColorFamily", "Finish",
                 "WidthMm", "LengthMm", "ThicknessMm", "WaterAbsorptionClass",
                 "DcofWet", "DcofUntested", "UnitOfSale", "PiecesPerUnit",
                 "CoverageSqM", "ShippingWeightKg", "CountryOfOrigin", "ListPrice",
                 "Availability", "VariantImageUrl"]


def to_xml(catalog, built_at):
    root = ET.Element("CatalogFeed", OrderedDict([
        ("xmlns", NAMESPACE), ("version", "2.3"), ("supplierId", SUPPLIER_ID),
        ("feedType", "full"), ("generatedAt", built_at)]))

    def add(parent, tag, text=None, **attrs):
        el = ET.SubElement(parent, tag, attrs)
        el.text = text
        return el

    for product, variants in catalog:
        p = add(root, "Product", id=product["id"])
        for tag in ("Name", "Brand", "CategoryCode", "Description", "ProductUrl"):
            add(p, tag, product[tag])
        images = add(p, "Images")
        for url in product["Images"]:
            add(images, "ImageUrl", url)
        holder = add(p, "Variants")
        for variant in variants:
            v = add(holder, "Variant", sku=variant["sku"])
            for tag in VARIANT_ORDER:
                value = variant.get(tag)
                if value is None:
                    continue
                if tag == "ListPrice":
                    add(v, tag, value[0], currency="USD", basis=value[1])
                elif tag == "Availability":
                    add(v, tag, status=value[0], leadTimeDays=str(value[1]))
                else:
                    add(v, tag, value or None)     # DcofUntested is sent empty
    ET.indent(root, "  ")
    body = ET.tostring(root, encoding="unicode")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n' + body + "\n").encode("utf-8")


# ===========================================================================
# Checking and publishing
# ===========================================================================

def find_schema(exports):
    override = os.environ.get("SWATCHLINE_XSD")
    places = [override] if override else [
        SCHEMA_PATH,
        # only for test runs on some other machine:
        os.path.join(os.path.dirname(os.path.abspath(__file__)), SCHEMA_NAME),
        os.path.join(exports, SCHEMA_NAME)]
    for path in places:
        if os.path.isfile(path):
            return path
    raise Fatal("Schema not found at %s, so the feed can't be checked" % places[0])


def check_schema(path, schema):
    try:
        run = subprocess.run(["xmllint", "--noout", "--nonet", "--schema", schema, path],
                             stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=300)
    except (OSError, subprocess.TimeoutExpired) as err:
        raise Fatal("xmllint didn't run (%s), so the feed can't be checked" % err)
    if run.returncode != 0:
        raise Fatal("The feed failed Swatchline's schema:\n" +
                    run.stderr.decode("utf-8", "replace")[:4000])


OUR_FEED = re.compile(r"^%s_full_(\d{8})\.xml(\.old)?$" % re.escape(SUPPLIER_ID))


def retire_old_feeds(out_dir, name):
    """Earlier nights' feeds become .xml.old, so the 02:00 job can't send them
    again whether tonight works out or not."""
    for other in sorted(os.listdir(out_dir)):
        if OUR_FEED.match(other) and other.endswith(".xml") and other != name:
            os.replace(os.path.join(out_dir, other), os.path.join(out_dir, other + ".old"))
    old = sorted(f for f in os.listdir(out_dir) if OUR_FEED.match(f) and f.endswith(".old"))
    for other in old[:-KEEP_OLD_FEEDS]:
        os.remove(os.path.join(out_dir, other))


def last_feed_size(out_dir, name):
    earlier = sorted(f for f in os.listdir(out_dir) if OUR_FEED.match(f) and f[:len(name)] < name)
    if not earlier:
        return None, 0
    with open(os.path.join(out_dir, earlier[-1]), encoding="utf-8") as fh:
        return earlier[-1], fh.read().count("<Variant sku=")


def local_now():
    try:
        from zoneinfo import ZoneInfo
        now = datetime.now(ZoneInfo(TIMEZONE))
    except Exception:                      # no time zone data on this machine
        now = datetime.now().astimezone()
    return now.replace(microsecond=0).isoformat()


def say(text=""):
    print(text, file=sys.stderr)


def print_report(report):
    if report.held:
        say("\nLEFT OUT, NEEDS FIXING: %d" % len(report.held))
        for sku, (name, problems) in report.held.items():
            say("  %s  (%s)" % (sku, name))
            for reason, fields in problems.items():
                say("      %s  ->  can't fill %s" % (reason, ", ".join(fields)))
    if report.notes:
        say("\nWORTH A LOOK (none of these stopped anything)")
        for note in report.notes:
            say("  " + note)
    if report.by_choice:
        say("\nNOT LISTED ON PURPOSE")
        for reason, skus in report.by_choice.items():
            shown = ", ".join(skus) if len(skus) <= 12 else "%s ... %s" % (skus[0], skus[-1])
            say("  %s: %d  (%s)" % (reason, len(skus), shown))


def run(exports, out_dir, date, force=False):
    stamp = date.replace("-", "")
    name = "%s_full_%s.xml" % (SUPPLIER_ID, stamp)
    if not os.path.isdir(out_dir):
        raise Fatal("Output folder not found: %s" % out_dir)
    retire_old_feeds(out_dir, name)

    web = read_csv(os.path.join(exports, "web_catalog_%s.csv" % date), "utf-8-sig", WEB_COLUMNS)
    erp = read_csv(os.path.join(exports, "erp_items_%s.csv" % date), "cp1252", ERP_COLUMNS)
    report = Report()
    try:
        color_rows = read_csv(os.path.join(exports, "color_terms_%s.csv" % date),
                              "utf-8-sig", COLOR_COLUMNS)
    except Fatal as err:                   # only needed for colors not mapped yet
        color_rows = []
        report.note("Color list not used: %s" % err)

    catalog = build_catalog(web, erp, color_rows, report)
    variants = [v for _, group in catalog for v in group]

    try:
        if not variants:
            raise Fatal("Nothing at all could be listed")
        wanted = len(variants) + len(report.held)
        if len(report.held) > MAX_HELD_SHARE * wanted:
            raise Fatal("%d of %d variants can't be completed. That is an export problem, "
                        "not a few odd items." % (len(report.held), wanted))
        last, last_size = last_feed_size(out_dir, name)
        if not force and len(variants) < (1 - MAX_DROP_SHARE) * last_size:
            raise Fatal("%d variants, but %s had %d. Sending this would take the rest off "
                        "Swatchline. If that is right, run again with --force."
                        % (len(variants), last, last_size))

        # The working file doesn't end in .xml, so the 02:00 job can't pick it up.
        # The rename at the end is all or nothing.
        working = os.path.join(out_dir, ".swatchline_%s.partial" % stamp)
        try:
            with open(working, "wb") as fh:
                fh.write(to_xml(catalog, local_now()))
                fh.flush()
                os.fsync(fh.fileno())
            check_schema(working, find_schema(exports))
            os.replace(working, os.path.join(out_dir, name))
        finally:
            if os.path.exists(working):
                os.remove(working)
    except Fatal:
        print_report(report)
        raise

    status = Counter(v["Availability"][0] for v in variants)
    say("Swatchline feed for %s written: %s" % (date, name))
    say("  %d products, %d variants (%d in stock, %d backorder, %d made to order), "
        "%d with a sample" % (len(catalog), len(variants), status["in_stock"],
                              status["backorder"], status["made_to_order"],
                              sum("SampleSku" in v for v in variants)))
    print_report(report)


def main(argv):
    sys.stderr.reconfigure(errors="backslashreplace")
    args = [a for a in argv[1:] if a != "--force"]
    try:
        if len(args) != 3 or not re.match(r"^\d{4}-\d{2}-\d{2}$", args[2]):
            raise ValueError
        datetime.strptime(args[2], "%Y-%m-%d")
    except ValueError:
        say("Usage: swatchline_feed.py <exports folder> <output folder> <YYYY-MM-DD> [--force]")
        return 2
    try:
        run(args[0], args[1], args[2], force="--force" in argv)
        return 0
    except Fatal as err:
        say("\nNO SWATCHLINE FEED WRITTEN for %s" % args[2])
        say(str(err))
    except Exception:
        say("\nNO SWATCHLINE FEED WRITTEN for %s: the script itself failed" % args[2])
        say(traceback.format_exc())
    say("Swatchline will keep showing the last feed they loaded.")
    return 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
