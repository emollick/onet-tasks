"""Tank forecast for automatic heating-oil accounts.

Imported by nightly_dispatch, which calls estimate() once per active
automatic tank and writes the due dates to the routing board.

K-factor = degree days per gallon (base 65 F). It is typed in by the office
when the account is set up and lives in tanks.csv.
"""
import csv
from datetime import date, timedelta

BASE_F = 65.0
RESERVE = 0.40          # deliver when this share of fill_gal is left
HW_SUMMER_GAL = 0.75    # gal/day for hot-water tanks, June-September only
MAX_DAYS_AHEAD = 365


# ---------- loading ----------

def load_tanks(path):
    with open(path, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["fill_gal"] = float(r["fill_gal"])
        r["k_factor"] = float(r["k_factor"])
    return {r["tank_id"]: r for r in rows}


def load_fills(path):
    """{tank_id: [fill, ...]} in date order."""
    out = {}
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            r["date"] = date.fromisoformat(r["date"])
            r["gallons"] = float(r["gallons"])
            out.setdefault(r["tank_id"], []).append(r)
    for fills in out.values():
        fills.sort(key=lambda r: (r["date"], r["ticket"]))
    return out


def load_weather(path):
    """{date: degree days}. Station outages (blank high/low) are filled on a
    straight line between the readings either side."""
    days, highs, lows = [], [], []
    with open(path, newline="") as f:
        for r in csv.DictReader(f):
            days.append(date.fromisoformat(r["date"]))
            highs.append(float(r["high_f"]) if r["high_f"] else None)
            lows.append(float(r["low_f"]) if r["low_f"] else None)
    highs, lows = _bridge(highs), _bridge(lows)
    return {d: max(0.0, BASE_F - (h + l) / 2)
            for d, h, l in zip(days, highs, lows)}


def _bridge(vals):
    vals = list(vals)
    known = [i for i, v in enumerate(vals) if v is not None]
    for a, b in zip(known, known[1:]):
        for i in range(a + 1, b):
            vals[i] = vals[a] + (vals[b] - vals[a]) * (i - a) / (b - a)
    return vals


def load_normals(path):
    """{(month, day): normal degree days}"""
    with open(path, newline="") as f:
        return {(int(r["month"]), int(r["day"])): float(r["normal_hdd"])
                for r in csv.DictReader(f)}


# ---------- forecast ----------

def day_use(tank, d, hdd):
    gal = hdd / tank["k_factor"]
    if tank["use"] == "H+W" and 6 <= d.month <= 9:
        gal += HW_SUMMER_GAL
    return gal


def gallons_used(tank, start, end, weather):
    """Estimated burn from the day after `start` through `end`."""
    total, d = 0.0, start + timedelta(days=1)
    while d <= end:
        total += day_use(tank, d, weather[d])
        d += timedelta(days=1)
    return total


def estimate(tank, fills, weather, normals, as_of):
    """Where the tank stands at the end of `as_of`, and when it is due.

    `fills` is the tank's own history, oldest first. Actual weather is used
    through as_of, normals after that. Returns None if there has never been
    a full fill.
    """
    fills = [f for f in fills if f["date"] <= as_of]
    full = [f for f in fills if f["type"] in ("F", "R")]
    if not full:
        return None
    last = full[-1]
    partials = sum(f["gallons"] for f in fills
                   if f["type"] == "P" and f["date"] > last["date"])
    left = (tank["fill_gal"] + partials
            - gallons_used(tank, last["date"], as_of, weather))
    left = min(max(left, 0.0), tank["fill_gal"])

    floor = RESERVE * tank["fill_gal"]
    due, ahead = as_of, left
    while ahead > floor and (due - as_of).days < MAX_DAYS_AHEAD:
        due += timedelta(days=1)
        ahead -= day_use(tank, due, normals[(due.month, due.day)])

    return {
        "tank_id": tank["tank_id"],
        "est_gal_left": round(left, 1),
        "pct_left": round(left / tank["fill_gal"], 3),
        "due_date": due,
    }
