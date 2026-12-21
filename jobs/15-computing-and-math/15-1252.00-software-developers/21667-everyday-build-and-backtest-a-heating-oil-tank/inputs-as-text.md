# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DISP-412\_design\_note.docx

[Open the file](inputs/DISP-412_design_note.docx) · Word document, 39 KB

DISP-412 \| Rachel Yoshida \| October 14, 2026 \| Reviewed with Carol and Lawrence, Oct 13

#### Why

The nightly job estimates each automatic tank from a K-factor (degree days per gallon) that the office typed in when the account was opened. Nobody updates it. Houses change, hot water is only guessed at, and dispatch covers the error by delivering with 40% still in the tank. That works, in the sense that few customers run out, but the trucks make a lot of small drops. If the forecast were better we could let tanks go lower before we deliver.

v2 learns each tank from its own fills. Scope is heating oil, routes W1 and W2. Propane comes later.

#### The model

Between two full fills a tank burns:

> gallons = heat_rate x (degree days) + base_rate x (days)

heat_rate is gallons per degree day, so K = 1 / heat_rate. base_rate is gallons per day for hot water, all year. Both are fitted per tank from its fill history. Degree days stay at base 65 F, because drivers and the office read K at that base.

Left to whoever builds it:

- How to fit. Most tanks fill four or five times a year, so there is not much to fit on.

- What to do with a tank that has only had one fill, or a few. Every active automatic tank must get a forecast from its first fill on.

- How quickly old fills should stop counting. Heat pumps and new furnaces are the usual reason a house changes, and the notes column only catches some of them.

- The reserve. One share for the fleet or different shares by tank, either is fine.

#### Fitting into the nightly job

- Keep the estimate(tank, fills, weather, normals, as_of) signature and the four keys it returns now. nightly_dispatch reads those. Add k_factor (fitted) and base_gal_day to the returned dict.

- Keep the day convention: burn starts the day after a fill and includes the end date. The due date is the first day the forecast is at or below the reserve.

- Reuse the loaders. Python 3.11; numpy is installed on the dispatch box, nothing else beyond the standard library. Tests run with pytest.

#### The data

| **File**         | **What to know**                                                                                                                                                                                                                                                |
|------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| fills.csv        | Every ticket on both routes from July 2022 to the day of the export. Type F = filled to full. R = ran dry, then filled to full. P = partial, tank not full afterward. Burn between two full fills (F or R) is the closing ticket plus any P tickets in between. |
| tanks.csv        | fill_gal = gallons when filled to the whistle. use: H = heat, H+W = heat and hot water. dlv: A = automatic, W = will-call. status: A = active, C = closed. Every k_factor was typed before the first ticket we have for that tank.                              |
| weather_yard.csv | Daily high and low from the yard station. A few outages are blank; load_weather already bridges them.                                                                                                                                                           |
| hdd_normals.csv  | Normal degree days by calendar day, for looking ahead.                                                                                                                                                                                                          |

#### Backtest

Replay history one fill at a time. For each interval between full fills, predict the gallons from what we would have known on the opening fill date (that fill and earlier ones), using the actual weather over the interval. Run the current method over the same intervals with current_forecast.py as it stands.

- Automatic tanks only. Include accounts that have since closed.

- An interval belongs to the season of its closing fill, July 1 to June 30. 2022-23 is warm-up. Tune on 2023-24 and 2024-25. Report on 2025-26, and do not tune on it.

- Skip top-offs: intervals that burned less than 20% of fill_gal.

Count outcomes the way Lawrence and I agreed. With U = gallons burned, P = gallons predicted and r = the reserve share:

| **Measure**           | **Definition**                                                                                                |
|-----------------------|---------------------------------------------------------------------------------------------------------------|
| Error                 | sum of \|U - P\| / sum of U, over the season                                                                  |
| Depletion at delivery | (U / P) x (1 - r). We deliver when the forecast says 1 - r of the tank is gone; this is what was really gone. |
| Run-out               | Depletion at delivery is 0.95 or more. The last 5% sits below the standpipe.                                  |
| Drop                  | min(depletion, 0.95) x fill_gal                                                                               |
| Stops                 | sum of U / drop, over the season                                                                              |
| Average drop          | sum of U / stops                                                                                              |

For the current method r = 0.40. Its modeled run-outs should land within a few of the R tickets we really had that season. If they are far off, something is wrong in the replay.

#### What we are after

- Error of 10% or less on 2025-26.

- No more than 5 modeled run-outs per 1,000 fills, with the reserve chosen on the tuning seasons.

- As few stops as we can get inside that limit.

#### What goes in the PR

- tank_forecast.py: the new module.

- test_tank_forecast.py: unit tests.

- backtest.py: rebuilds every number in the description from the four data files.

- backtest_fills.csv: one row per scored 2025-26 interval, with tank, opening and closing dates, gallons burned, and both predictions.

- due_list.csv: both methods as of the last day in the export, for every active automatic tank, with tank, route, last full fill, gallons left and due date, soonest v2 due date first.

- PR.md: the description, a page or so. Start with current against v2 for 2025-26, then how it works, what you chose and why, and where it does worst.

## current\_forecast.py

[Open the file](inputs/current_forecast.py) · Python code, 4 KB

```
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
```

## fills.csv

[Open the file](inputs/fills.csv) · CSV table, 194 KB

| ticket | tank\_id | date | type | gallons | route | driver |
|---|---|---|---|---|---|---|
| 418224 | T2688 | 2022-07-01 | F | 114.2 | W1 | TP |
| 418230 | T1352 | 2022-07-01 | F | 156.4 | W2 | OH |
| 418237 | T1277 | 2022-07-04 | F | 132.1 | W1 | RK |
| 418243 | T1753 | 2022-07-04 | F | 161.6 | W1 | OH |
| 418244 | T2496 | 2022-07-04 | F | 155.4 | W1 | RK |
| 418247 | T3160 | 2022-07-04 | F | 320.2 | W1 | RK |
| 418249 | T3379 | 2022-07-04 | F | 169.2 | W1 | TP |
| 418251 | T3607 | 2022-07-04 | F | 299.3 | W1 | TP |
| 418252 | T3650 | 2022-07-04 | F | 153.1 | W1 | RK |
| 418254 | T3778 | 2022-07-04 | F | 304.4 | W1 | TP |
| 418256 | T3955 | 2022-07-04 | F | 105.9 | W1 | OH |
| 418262 | T1552 | 2022-07-04 | F | 136.4 | W2 | OH |
| 418265 | T1659 | 2022-07-04 | F | 111.0 | W2 | JS |
| 418267 | T2112 | 2022-07-04 | F | 150.0 | W2 | JS |
| 418275 | T2917 | 2022-07-04 | F | 110.3 | W2 | OH |
| 418278 | T2988 | 2022-07-04 | F | 144.5 | W2 | OH |
| 418281 | T3636 | 2022-07-04 | F | 109.8 | W2 | JS |
| 418288 | T3695 | 2022-07-04 | F | 274.3 | W2 | MD |
| 418289 | T1216 | 2022-07-05 | F | 139.9 | W1 | TP |
| 418294 | T2178 | 2022-07-05 | F | 112.6 | W1 | RK |
| 418298 | T1420 | 2022-07-05 | F | 141.9 | W2 | MD |
| 418300 | T1946 | 2022-07-05 | F | 157.1 | W2 | OH |
| 418308 | T1483 | 2022-07-06 | F | 356.2 | W1 | TP |
| 418313 | T1914 | 2022-07-06 | F | 244.5 | W1 | TP |
| 418315 | T2252 | 2022-07-06 | F | 110.1 | W1 | TP |
| 418317 | T2810 | 2022-07-06 | F | 128.5 | W2 | MD |
| 418318 | T1770 | 2022-07-07 | F | 214.8 | W1 | TP |
| 418324 | T2294 | 2022-07-08 | F | 126.8 | W1 | RK |
| 418330 | T4273 | 2022-07-08 | F | 307.2 | W1 | OH |
| 418338 | T4293 | 2022-07-08 | F | 136.8 | W1 | OH |
| 418343 | T1719 | 2022-07-08 | F | 138.7 | W2 | MD |
| 418349 | T3838 | 2022-07-08 | F | 113.0 | W2 | MD |
| 418351 | T1640 | 2022-07-11 | F | 226.5 | W1 | OH |
| 418352 | T3016 | 2022-07-11 | F | 116.6 | W1 | TP |
| 418353 | T2977 | 2022-07-11 | F | 132.4 | W2 | MD |
| 418354 | T3882 | 2022-07-11 | F | 111.0 | W2 | JS |
| 418356 | T2749 | 2022-07-12 | F | 113.8 | W2 | MD |
| 418363 | T2388 | 2022-07-13 | F | 100.9 | W1 | RK |
| 418369 | T3948 | 2022-07-13 | F | 320.1 | W2 | JS |
| 418376 | T3575 | 2022-07-14 | F | 190.7 | W2 | JS |
| 418380 | T4568 | 2022-07-14 | F | 103.5 | W2 | MD |
| 418382 | T1390 | 2022-07-15 | F | 188.8 | W1 | TP |
| 418387 | T3558 | 2022-07-15 | F | 133.9 | W1 | RK |
| 418390 | T4143 | 2022-07-15 | F | 255.0 | W2 | JS |
| 418393 | T2363 | 2022-07-18 | F | 154.4 | W1 | TP |
| 418394 | T2381 | 2022-07-18 | F | 143.2 | W1 | TP |
| 418395 | T2798 | 2022-07-18 | F | 148.5 | W1 | RK |
| 418399 | T4066 | 2022-07-18 | F | 173.2 | W1 | TP |
| 418401 | T4149 | 2022-07-18 | F | 104.9 | W1 | RK |
| 418409 | T4828 | 2022-07-18 | F | 223.3 | W1 | TP |
| 418413 | T3733 | 2022-07-18 | F | 207.7 | W2 | MD |
| 418418 | T4246 | 2022-07-18 | F | 156.3 | W2 | JS |
| 418419 | T4315 | 2022-07-18 | F | 170.0 | W2 | JS |
| 418422 | T4821 | 2022-07-18 | F | 117.9 | W2 | JS |
| 418425 | T2190 | 2022-07-19 | F | 118.6 | W1 | RK |
| 418431 | T3897 | 2022-07-19 | F | 263.3 | W1 | OH |
| 418436 | T4111 | 2022-07-20 | F | 90.7 | W1 | RK |
| 418444 | T4200 | 2022-07-20 | F | 205.1 | W1 | RK |
| 418451 | T1850 | 2022-07-20 | F | 95.7 | W2 | MD |

… (5,039 more rows in the original file)

## hdd\_normals.csv

[Open the file](inputs/hdd_normals.csv) · CSV table, 4 KB

| month | day | normal\_hdd |
|---|---|---|
| 1 | 1 | 23.8 |
| 1 | 2 | 23.8 |
| 1 | 3 | 23.8 |
| 1 | 4 | 23.8 |
| 1 | 5 | 23.8 |
| 1 | 6 | 23.8 |
| 1 | 7 | 23.7 |
| 1 | 8 | 23.7 |
| 1 | 9 | 23.6 |
| 1 | 10 | 23.6 |
| 1 | 11 | 23.6 |
| 1 | 12 | 23.6 |
| 1 | 13 | 23.5 |
| 1 | 14 | 23.5 |
| 1 | 15 | 23.5 |
| 1 | 16 | 23.5 |
| 1 | 17 | 23.4 |
| 1 | 18 | 23.4 |
| 1 | 19 | 23.3 |
| 1 | 20 | 23.3 |
| 1 | 21 | 23.3 |
| 1 | 22 | 23.3 |
| 1 | 23 | 23.3 |
| 1 | 24 | 23.3 |
| 1 | 25 | 23.2 |
| 1 | 26 | 23.1 |
| 1 | 27 | 23.1 |
| 1 | 28 | 23.0 |
| 1 | 29 | 22.9 |
| 1 | 30 | 22.8 |
| 1 | 31 | 22.7 |
| 2 | 1 | 22.6 |
| 2 | 2 | 22.5 |
| 2 | 3 | 22.5 |
| 2 | 4 | 22.4 |
| 2 | 5 | 22.4 |
| 2 | 6 | 22.3 |
| 2 | 7 | 22.2 |
| 2 | 8 | 22.2 |
| 2 | 9 | 22.2 |
| 2 | 10 | 22.1 |
| 2 | 11 | 22.0 |
| 2 | 12 | 21.8 |
| 2 | 13 | 21.7 |
| 2 | 14 | 21.6 |
| 2 | 15 | 21.5 |
| 2 | 16 | 21.3 |
| 2 | 17 | 21.2 |
| 2 | 18 | 21.1 |
| 2 | 19 | 21.0 |
| 2 | 20 | 20.9 |
| 2 | 21 | 20.7 |
| 2 | 22 | 20.5 |
| 2 | 23 | 20.4 |
| 2 | 24 | 20.3 |
| 2 | 25 | 20.2 |
| 2 | 26 | 20.0 |
| 2 | 27 | 19.9 |
| 2 | 28 | 19.8 |

… (307 more rows in the original file)

## tanks.csv

[Open the file](inputs/tanks.csv) · CSV table, 17 KB

| tank\_id | route | tank\_type | fill\_gal | use | dlv | status | k\_factor | k\_set | start\_date | notes |
|---|---|---|---|---|---|---|---|---|---|---|
| T1023 | W2 | 275V | 250 | H | A | A | 7.0 | 2015-04-13 | 2009-02-24 |   |
| T1050 | W2 | 275V | 250 | H | A | A | 7.7 | 2008-02-10 | 2008-02-10 |   |
| T1067 | W2 | 275H | 245 | H+W | A | A | 7.0 | 2010-10-24 | 2010-10-24 |   |
| T1075 | W2 | 550UG | 500 | H+W | W | A | 6.4 | 2013-12-11 | 2013-12-11 |   |
| T1081 | W1 | 550UG | 500 | H | A | A | 7.0 | 2002-06-03 | 2002-06-03 | whistle weak, go slow |
| T1101 | W2 | 275V | 250 | H | A | A | 5.3 | 2007-01-07 | 2007-01-07 |   |
| T1129 | W2 | 275V | 250 | H | A | A | 5.1 | 2017-07-21 | 2017-07-21 |   |
| T1133 | W1 | 275V | 250 | H+W | A | A | 6.5 | 2002-02-22 | 2002-02-22 |   |
| T1137 | W1 | 330V | 300 | H+W | A | A | 6.8 | 2003-12-05 | 2003-12-05 | new furnace 5/25 |
| T1158 | W1 | 275V | 250 | H+W | A | A | 4.7 | 2021-08-13 | 2021-08-13 |   |
| T1188 | W2 | 330V | 300 | H+W | A | A | 7.9 | 2011-04-10 | 2011-04-10 | steep drive, no truck over 2,800 |
| T1191 | W1 | 275V | 250 | H+W | A | A | 7.0 | 2007-07-22 | 2007-07-22 |   |
| T1197 | W2 | 275H | 245 | H | A | A | 6.6 | 2004-05-29 | 2004-05-29 |   |
| T1199 | W1 | 675UG | 610 | H+W | A | A | 4.8 | 2002-06-07 | 2002-06-07 |   |
| T1216 | W1 | 275V | 250 | H | A | A | 7.0 | 2014-04-01 | 2014-04-01 | fill pipe behind shed |
| T1228 | W2 | 330V | 300 | H | A | A | 6.9 | 2002-12-05 | 2002-12-05 |   |
| T1232 | W1 | 550UG | 500 | H | A | A | 7.0 | 2011-07-26 | 2011-07-26 |   |
| T1251 | W1 | 675UG | 610 | H | A | C | 7.0 | 2015-01-01 | 2010-01-18 |   |
| T1259 | W2 | 550UG | 500 | H+W | A | A | 7.0 | 2016-06-14 | 2016-06-14 | fill pipe behind shed |
| T1277 | W1 | 275V | 250 | H+W | A | C | 4.5 | 2017-08-28 | 2011-11-03 |   |
| T1285 | W1 | 275V | 250 | H | A | A | 8.7 | 2006-12-23 | 2006-12-23 |   |
| T1288 | W1 | 275H | 245 | H | A | A | 5.3 | 2019-12-15 | 2019-12-15 |   |
| T1296 | W2 | 275V | 250 | H+W | A | A | 7.0 | 2011-10-03 | 2011-10-03 |   |
| T1316 | W2 | 275H | 245 | H | A | A | 10.1 | 2022-02-18 | 2020-03-27 | dog - call first |
| T1321 | W2 | 330V | 300 | H+W | A | A | 7.7 | 2019-05-02 | 2019-05-02 |   |
| T1324 | W2 | 275V | 250 | H | A | A | 7.0 | 2026-05-14 | 2026-05-14 |   |
| T1352 | W2 | 275V | 250 | H+W | A | A | 3.8 | 2003-08-03 | 2003-08-03 |   |
| T1364 | W2 | 275V | 250 | H+W | A | A | 7.0 | 2014-06-27 | 2014-06-27 |   |
| T1381 | W1 | 675UG | 610 | H | A | C | 5.1 | 2025-02-24 | 2025-02-24 |   |
| T1390 | W1 | 550UG | 500 | H | A | A | 4.2 | 2002-01-06 | 2002-01-06 |   |
| T1391 | W2 | 275H | 245 | H | A | A | 7.8 | 2016-10-13 | 2016-10-13 |   |
| T1420 | W2 | 275V | 250 | H+W | A | A | 5.5 | 2013-04-29 | 2013-04-29 |   |
| T1446 | W2 | 275V | 250 | H | A | A | 8.6 | 2015-06-26 | 2015-06-26 |   |
| T1454 | W1 | 275V | 250 | H+W | A | A | 5.5 | 2019-10-01 | 2019-10-01 |   |
| T1469 | W2 | 275V | 250 | H | A | A | 6.5 | 2017-04-03 | 2017-04-03 |   |
| T1482 | W2 | 550UG | 500 | H | A | A | 7.0 | 2019-10-12 | 2019-10-12 |   |
| T1483 | W1 | 675UG | 610 | H | A | A | 3.9 | 2007-10-03 | 2007-10-03 |   |
| T1499 | W2 | 330V | 300 | H | A | A | 8.1 | 2012-10-24 | 2012-10-24 | long hose |
| T1506 | W2 | 275V | 250 | H+W | A | A | 5.4 | 2002-04-16 | 2002-04-16 |   |
| T1517 | W1 | 275V | 250 | H | A | A | 8.1 | 2008-12-28 | 2008-12-28 |   |
| T1521 | W2 | 330V | 300 | H+W | A | A | 6.4 | 2019-11-12 | 2019-08-27 |   |
| T1531 | W2 | 275V | 250 | H | A | A | 5.3 | 2024-07-29 | 2024-07-29 |   |
| T1538 | W1 | 330V | 300 | H | A | A | 9.6 | 2015-01-30 | 2015-01-30 |   |
| T1552 | W2 | 275V | 250 | H+W | A | A | 6.2 | 2005-05-17 | 2005-05-17 |   |
| T1569 | W2 | 275V | 250 | H+W | A | A | 4.5 | 2021-09-27 | 2018-09-01 |   |
| T1578 | W1 | 275H | 245 | H+W | A | A | 3.9 | 2011-09-09 | 2011-09-09 |   |
| T1597 | W1 | 275V | 250 | H+W | A | C | 7.0 | 2013-09-10 | 2013-09-10 |   |
| T1625 | W2 | 330V | 300 | H+W | A | A | 8.6 | 2019-04-29 | 2007-01-02 |   |
| T1633 | W2 | 275V | 250 | H | A | A | 6.7 | 2016-12-10 | 2016-12-10 |   |
| T1640 | W1 | 550UG | 500 | H+W | A | A | 4.0 | 2012-07-25 | 2012-07-25 |   |
| T1642 | W2 | 275V | 250 | H | A | A | 6.2 | 2002-08-13 | 2002-08-13 |   |
| T1648 | W1 | 275V | 250 | H+W | A | A | 5.9 | 2018-08-15 | 2018-08-15 |   |
| T1659 | W2 | 275H | 245 | H+W | A | A | 6.7 | 2002-10-06 | 2002-10-06 |   |
| T1719 | W2 | 330V | 300 | H | A | A | 6.4 | 2012-05-17 | 2012-05-17 |   |
| T1732 | W1 | 275V | 250 | H | A | A | 7.0 | 2017-08-03 | 2017-08-03 | heat pump added 11/25, oil is backup |
| T1747 | W1 | 330V | 300 | H | A | A | 7.0 | 2002-10-26 | 2002-10-26 | new owner 11/23 |
| T1753 | W1 | 275V | 250 | H+W | A | C | 8.0 | 2011-12-28 | 2009-05-10 |   |
| T1754 | W2 | 675UG | 610 | H | A | A | 7.0 | 2025-02-11 | 2025-02-11 |   |
| T1759 | W1 | 275V | 250 | H+W | A | A | 7.6 | 2006-09-27 | 2006-09-27 | whistle weak, go slow |

… (253 more rows in the original file)

## weather\_yard.csv

[Open the file](inputs/weather_yard.csv) · CSV table, 28 KB

| date | high\_f | low\_f |
|---|---|---|
| 2022-07-01 | 72 | 49 |
| 2022-07-02 | 69 | 42 |
| 2022-07-03 | 74 | 52 |
| 2022-07-04 | 77 | 54 |
| 2022-07-05 | 83 | 61 |
| 2022-07-06 | 76 | 53 |
| 2022-07-07 | 77 | 52 |
| 2022-07-08 | 81 | 53 |
| 2022-07-09 | 80 | 56 |
| 2022-07-10 | 84 | 55 |
| 2022-07-11 | 72 | 54 |
| 2022-07-12 | 74 | 50 |
| 2022-07-13 | 76 | 53 |
| 2022-07-14 | 81 | 51 |
| 2022-07-15 | 75 | 52 |
| 2022-07-16 | 79 | 48 |
| 2022-07-17 | 78 | 49 |
| 2022-07-18 | 80 | 44 |
| 2022-07-19 | 78 | 56 |
| 2022-07-20 | 84 | 52 |
| 2022-07-21 | 85 | 56 |
| 2022-07-22 | 84 | 59 |
| 2022-07-23 | 85 | 61 |
| 2022-07-24 | 79 | 56 |
| 2022-07-25 | 82 | 58 |
| 2022-07-26 | 78 | 55 |
| 2022-07-27 | 85 | 64 |
| 2022-07-28 | 93 | 64 |
| 2022-07-29 | 93 | 62 |
| 2022-07-30 | 87 | 59 |
| 2022-07-31 | 84 | 60 |
| 2022-08-01 | 91 | 62 |
| 2022-08-02 | 83 | 60 |
| 2022-08-03 | 84 | 58 |
| 2022-08-04 | 83 | 52 |
| 2022-08-05 | 81 | 51 |
| 2022-08-06 | 82 | 54 |
| 2022-08-07 | 80 | 54 |
| 2022-08-08 | 74 | 51 |
| 2022-08-09 | 84 | 58 |
| 2022-08-10 | 86 | 58 |
| 2022-08-11 | 81 | 57 |
| 2022-08-12 | 79 | 52 |
| 2022-08-13 | 80 | 53 |
| 2022-08-14 | 83 | 61 |
| 2022-08-15 | 88 | 63 |
| 2022-08-16 | 85 | 65 |
| 2022-08-17 | 78 | 59 |
| 2022-08-18 | 90 | 57 |
| 2022-08-19 | 87 | 61 |
| 2022-08-20 | 88 | 62 |
| 2022-08-21 | 87 | 61 |
| 2022-08-22 | 90 | 58 |
| 2022-08-23 | 91 | 61 |
| 2022-08-24 | 81 | 57 |
| 2022-08-25 | 72 | 56 |
| 2022-08-26 | 85 | 55 |
| 2022-08-27 | 83 | 56 |
| 2022-08-28 | 81 | 56 |

… (1,512 more rows in the original file)
