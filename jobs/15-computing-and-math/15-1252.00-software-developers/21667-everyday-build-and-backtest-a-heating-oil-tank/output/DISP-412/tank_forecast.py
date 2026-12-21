"""Tank forecast v2 for automatic heating-oil accounts (DISP-412).

Drop-in for current_forecast: estimate() has the same signature and returns
the same four keys, plus k_factor and base_gal_day. The difference is that
each tank's burn is learned from its own fills:

    gallons = heat_rate x (degree days) + base_rate x (days)

heat_rate is gallons per degree day (K = 1 / heat_rate, base 65 F).
base_rate is gallons per day for hot water, all year.

fit_tank() starts from what the office typed in and corrects both rates after
every full fill. It is a two-state Kalman filter: each correction is sized by
how far out the forecast was against how far out a forecast normally is.

The constants below were set on fills closed before July 1, 2025.
backtest.py prints the evidence for them.
"""
from datetime import timedelta
from typing import NamedTuple

import numpy as np

from current_forecast import (  # noqa: F401  (loaders re-exported for callers)
    MAX_DAYS_AHEAD, load_fills, load_normals, load_tanks, load_weather)

# ---------- reserve: deliver when this share of fill_gal is left ----------
RESERVE = 0.26
RESERVE_NEW = 0.40      # until the tank has closed its first full interval

# ---------- starting point, before a tank has any history ----------
K_PLACEHOLDER = 7.0     # what the office types when it does not know the K
K_TO_RATE = {"H": 0.93, "H+W": 0.74}    # heat_rate = this / typed K
SIZE_RATE = {"H": 0.139, "H+W": 0.132}  # placeholder K: rate at 300 gal, ...
SIZE_POWER = 0.5                        # ... scaled by (fill_gal / 300) ** this
BASE_START = {"H": 0.0, "H+W": 0.70}    # gal/day

# How far off the starting point can be (one standard deviation).
RATE_SD = 0.16          # share of the starting heat_rate, K typed for the house
RATE_SD_PLACEHOLDER = 0.22
BASE_SD = {"H": 0.03, "H+W": 0.22}      # gal/day

# ---------- how fast a house can change (standard deviation per year) ----------
RATE_DRIFT = 0.09       # share of the starting heat_rate. Higher forgets faster.
BASE_DRIFT = {"H": 0.008, "H+W": 0.08}  # gal/day

# ---------- how far off one interval's gallons can be (standard deviation) ----------
NOISE_GAL = 4.0         # "full" is not the same level every time
NOISE_SHARE = 0.07      # of the gallons forecast
NOISE_MILD = 0.5        # of the gallons forecast for mild-day degree days
MILD_HDD = 10.0         # a mild day averages above 55 F. The furnace may not run.

MIN_RATE_SHARE = 0.10   # heat_rate never falls below this share of the start


class Interval(NamedTuple):
    """Burn between two full fills."""
    opened: object
    closed: object
    gallons: float      # closing ticket plus any partials in between
    ran_dry: bool       # closing ticket was type R


class Fit(NamedTuple):
    heat_rate: float    # gal per degree day
    base_rate: float    # gal per day
    intervals: int      # full-to-full intervals learned from


# ---------- learning ----------

def intervals(fills):
    """Full-to-full intervals in one tank's history, oldest first."""
    out, opened, partials = [], None, 0.0
    for f in fills:
        if f["type"] == "P":
            partials += f["gallons"]
            continue
        if opened is not None:
            out.append(Interval(opened, f["date"], partials + f["gallons"],
                                f["type"] == "R"))
        opened, partials = f["date"], 0.0
    return out


def starting_point(tank):
    """(heat_rate, base_rate, sd of heat_rate) for a tank with no history."""
    use = tank["use"]
    if tank["k_factor"] == K_PLACEHOLDER:
        rate = SIZE_RATE[use] * (tank["fill_gal"] / 300.0) ** SIZE_POWER
        return rate, BASE_START[use], RATE_SD_PLACEHOLDER * rate
    rate = K_TO_RATE[use] / tank["k_factor"]
    return rate, BASE_START[use], RATE_SD * rate


def fit_tank(tank, fills, weather):
    """Learn a tank's two rates from every fill given, oldest first."""
    use = tank["use"]
    rate0, base0, rate_sd = starting_point(tank)
    x = np.array([rate0, base0])
    cov = np.diag([rate_sd ** 2, BASE_SD[use] ** 2])
    drift = np.diag([(RATE_DRIFT * rate0) ** 2, BASE_DRIFT[use] ** 2])

    history = intervals(fills)
    for iv in history:
        hdd = mild = 0.0
        days = (iv.closed - iv.opened).days
        for i in range(1, days + 1):
            dd = weather[iv.opened + timedelta(days=i)]
            hdd += dd
            if dd < MILD_HDD:
                mild += dd
        a = np.array([hdd, days])
        predicted = a @ x
        miss = iv.gallons - predicted
        # A dry tank may have needed more than it held, so R can raise the
        # rates but never lower them.
        if not (iv.ran_dry and miss < 0):
            noise = (NOISE_GAL ** 2 + (NOISE_SHARE * predicted) ** 2
                     + (NOISE_MILD * x[0] * mild) ** 2)
            gain = cov @ a / (a @ cov @ a + noise)
            x = x + gain * miss
            cov = cov - np.outer(gain, a @ cov)
            x = np.maximum(x, [MIN_RATE_SHARE * rate0, 0.0])
        cov = cov + drift * days / 365.0
    return Fit(float(x[0]), float(x[1]), len(history))


# ---------- forecast ----------

def reserve_share(fit):
    return RESERVE if fit.intervals else RESERVE_NEW


def day_use(fit, hdd):
    return fit.heat_rate * hdd + fit.base_rate


def gallons_used(fit, start, end, weather):
    """Estimated burn from the day after `start` through `end`."""
    return sum(day_use(fit, weather[start + timedelta(days=i)])
               for i in range(1, (end - start).days + 1))


def estimate(tank, fills, weather, normals, as_of):
    """Where the tank stands at the end of `as_of`, and when it is due.

    `fills` is the tank's own history, oldest first. Actual weather is used
    through as_of, normals after that. The due date is the first day the
    forecast is at or below the reserve. Returns None if there has never been
    a full fill.
    """
    fills = [f for f in fills if f["date"] <= as_of]
    full = [f for f in fills if f["type"] in ("F", "R")]
    if not full:
        return None
    last = full[-1]
    fit = fit_tank(tank, fills, weather)
    partials = sum(f["gallons"] for f in fills
                   if f["type"] == "P" and f["date"] > last["date"])
    left = (tank["fill_gal"] + partials
            - gallons_used(fit, last["date"], as_of, weather))
    left = min(max(left, 0.0), tank["fill_gal"])

    floor = reserve_share(fit) * tank["fill_gal"]
    due, ahead = as_of, left
    while ahead > floor and (due - as_of).days < MAX_DAYS_AHEAD:
        due += timedelta(days=1)
        ahead -= day_use(fit, normals[(due.month, due.day)])

    return {
        "tank_id": tank["tank_id"],
        "est_gal_left": round(left, 1),
        "pct_left": round(left / tank["fill_gal"], 3),
        "due_date": due,
        "k_factor": round(1.0 / fit.heat_rate, 2),
        "base_gal_day": round(fit.base_rate, 2),
    }
