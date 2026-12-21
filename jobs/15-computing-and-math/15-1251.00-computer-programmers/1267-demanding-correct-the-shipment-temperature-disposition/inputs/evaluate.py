"""
evaluate.py - temperature figures and disposition for one shipment

Section numbers in the comments are QA-TMP-014.

L. Wagner, Applications
"""

import logging
import math
from collections import namedtuple
from datetime import timedelta

log = logging.getLogger("tempcheck")

KELVIN = 273.15

Figures = namedtuple(
    "Figures", "serial min_c max_c above below longest_gap mkt")

# order in which reasons are printed (section 9)
REASON_ORDER = ("FREEZE", "CEILING", "BUDGET", "ALLOWANCE-HIGH",
                "ALLOWANCE-LOW", "GAP", "MKT", "NO-RECORD")
REJECT_REASONS = {"FREEZE", "CEILING", "BUDGET"}


# ---------------------------------------------------------------------------
# single readings
# ---------------------------------------------------------------------------

def to_celsius(value, unit):
    if unit == "F":
        return (value - 32.0) * 5.0 / 9.0
    return value


def corrected(reading, cert):
    """Reading in deg C, corrected from the calibration certificate, 1 decimal."""
    c = to_celsius(reading.value, reading.unit)
    if cert is not None:
        c = c + cert.error
    return round(c, 1)


# ---------------------------------------------------------------------------
# one logger
# ---------------------------------------------------------------------------

def mean_kinetic_temp(temps, mkt_cfg):
    """USP mean kinetic temperature of a list of deg C values."""
    dh_r = mkt_cfg["delta_h_kj"] / mkt_cfg["gas_constant_kj"]
    total = sum(math.exp(-dh_r / (t + KELVIN)) for t in temps)
    return dh_r / -math.log(total / len(temps)) - KELVIN


def longest_gap(times, interval):
    """Longest stretch without a reading, in minutes (section 6)."""
    worst = 0
    for a, b in zip(times, times[1:]):
        step = int((b - a).total_seconds() // 60)
        if step > 2 * interval:
            worst = max(worst, step - interval)
    return worst


def logger_figures(serial, readings, cert, start, end, product, dock_minutes,
                   mkt_cfg):
    """Figures for one logger over the custody window, or None if it has
    nothing in the window."""
    rows = [r for r in readings if start <= r.time < end]
    if not rows:
        return None
    interval = rows[0].interval
    temps = [corrected(r, cert) for r in rows]
    count_from = start + timedelta(minutes=dock_minutes)

    above = below = 0
    for r, t in zip(rows, temps):
        if t > product["high_c"] and r.time >= count_from:
            above += interval
        elif t < product["low_c"]:
            below += interval

    mkt = None
    if product.get("mkt_limit_c") is not None:
        mkt = round(mean_kinetic_temp(temps, mkt_cfg), 1)

    return Figures(serial, min(temps), max(temps), above, below,
                   longest_gap([r.time for r in rows], interval), mkt)


# ---------------------------------------------------------------------------
# one shipment
# ---------------------------------------------------------------------------

def combine(figures):
    """Section 5.5: the worst logger counts, measure by measure."""
    mkts = [f.mkt for f in figures if f.mkt is not None]
    return Figures(
        serial=None,
        min_c=min(f.min_c for f in figures),
        max_c=max(f.max_c for f in figures),
        above=max(f.above for f in figures),
        below=max(f.below for f in figures),
        longest_gap=max(f.longest_gap for f in figures),
        mkt=max(mkts) if mkts else None,
    )


def dock_allowance(shipment, product, cfg):
    """CC-26-011: AVL shippers sit open on our dock for the first minutes."""
    client = cfg["clients"].get(shipment["client"], {})
    if product["class"] == "2-8":
        return client.get("dock_minutes", 0)
    return 0


def measure(shipment, archive, certs, cfg):
    """Returns (worst-case Figures or None, number of loggers used)."""
    product = cfg["products"][shipment["product"]]
    dock = dock_allowance(shipment, product, cfg)
    found = []
    for serial in shipment["loggers"]:
        fig = logger_figures(
            serial, archive.get(serial, []), certs.get(serial),
            shipment["start"], shipment["end"], product, dock, cfg["mkt"])
        if fig is None:
            log.info("%s: nothing from %s in the window",
                     shipment["shipment_id"], serial)
            continue
        found.append(fig)
    if not found:
        return None, 0
    return combine(found), len(found)


def decide(shipment, fig, goods_exposure, cfg):
    """Disposition and reason codes (section 9)."""
    if fig is None:
        return "HOLD", "NO-RECORD"
    product = cfg["products"][shipment["product"]]
    reasons = set()

    if product["freeze_sensitive"] and fig.min_c < 0.0:
        reasons.add("FREEZE")
    if fig.max_c > product["ceiling_c"]:
        reasons.add("CEILING")
    if goods_exposure > product["budget_min"]:
        reasons.add("BUDGET")
    if fig.above > product["allowance_min"]:
        reasons.add("ALLOWANCE-HIGH")
    if fig.below > product["allowance_min"]:
        reasons.add("ALLOWANCE-LOW")
    if fig.longest_gap > cfg["gap_limit_min"]:
        reasons.add("GAP")
    if fig.mkt is not None and fig.mkt > product["mkt_limit_c"]:
        reasons.add("MKT")

    text = "+".join(r for r in REASON_ORDER if r in reasons)
    if reasons & REJECT_REASONS:
        return "REJECT", text
    if reasons:
        return "HOLD", text
    return "RELEASE", ""
