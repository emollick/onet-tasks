# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## DISP-412.zip

[Open the file](output/DISP-412.zip) · ZIP archive, 32 KB

```
DISP-412/PR.md  (4,640 bytes)
DISP-412/backtest.py  (16,323 bytes)
DISP-412/backtest_fills.csv  (48,826 bytes)
DISP-412/due_list.csv  (15,422 bytes)
DISP-412/tank_forecast.py  (6,887 bytes)
DISP-412/test_tank_forecast.py  (10,423 bytes)
```

## DISP-412/backtest.py

[Open the file](output/DISP-412/backtest.py) · Python code, 16 KB

```
"""Backtest for tank_forecast (DISP-412).

Rebuilds every number in PR.md from the four data files, and writes
backtest_fills.csv and due_list.csv.

    python backtest.py --data <folder with the four csv files> --out <folder>
    python backtest.py --data ... --tune       # also try other settings

current_forecast.py must be importable (same folder, or on PYTHONPATH).
"""
import argparse
import csv
import os
from collections import defaultdict
from datetime import date, timedelta

import current_forecast as v1
import tank_forecast as v2

TUNE = (2023, 2024)         # season = year it starts, July 1 to June 30
REPORT = 2025
TOP_OFF = 0.20              # skip intervals that burned less than this share
DRY = 0.95                  # the last 5% sits below the standpipe
EXAMPLE_TICKET = "441125"   # the 151 gallons in a 250 from DISP-412


# ---------- replay ----------

def season(d):
    return d.year if d.month >= 7 else d.year - 1


def label(s):
    return f"{s}-{(s + 1) % 100:02d}"


def load(folder):
    return (v1.load_tanks(os.path.join(folder, "tanks.csv")),
            v1.load_fills(os.path.join(folder, "fills.csv")),
            v1.load_weather(os.path.join(folder, "weather_yard.csv")),
            v1.load_normals(os.path.join(folder, "hdd_normals.csv")))


def replay(tanks, fills, weather, normals, seasons):
    """One row per scored interval, each predicted from its opening date."""
    rows = []
    for tid, tank in tanks.items():
        if tank["dlv"] != "A":
            continue
        history = fills.get(tid, [])
        for iv in v2.intervals(history):
            if season(iv.closed) not in seasons:
                continue
            if iv.gallons < TOP_OFF * tank["fill_gal"]:
                continue
            known = [f for f in history if f["date"] <= iv.opened]
            fit = v2.fit_tank(tank, known, weather)
            p1 = v1.gallons_used(tank, iv.opened, iv.closed, weather)
            p2 = v2.gallons_used(fit, iv.opened, iv.closed, weather)
            rows.append({
                "tank": tank, "iv": iv, "season": season(iv.closed), "fit": fit,
                "U": iv.gallons, "P1": p1, "P2": p2,
                "late": days_late(tank, iv, weather, history),
                # real burn per day around the closing date, normal weather
                "day": iv.gallons / p2 * v2.day_use(
                    fit, normals[(iv.closed.month, iv.closed.day)])})
    return rows


def days_late(tank, iv, weather, history):
    """Days the truck came after the current method's due day (- = early).
    None if a partial was delivered in between, which moves the due day."""
    if any(f["type"] == "P" and iv.opened < f["date"] <= iv.closed for f in history):
        return None
    used, d = 0.0, iv.opened
    while used < (1 - v1.RESERVE) * tank["fill_gal"] and (d - iv.closed).days < 60:
        d += timedelta(days=1)
        if d not in weather:
            return None
        used += v1.day_use(tank, d, weather[d])
    return (iv.closed - d).days


# ---------- outcomes, as defined in the design note ----------

def r_v1(row):
    return v1.RESERVE


def r_v2(row):
    return v2.reserve_share(row["fit"])


def r_fixed(r):
    return lambda row: r


def r_flat(r):
    """v2's rule with another share in place of RESERVE."""
    return lambda row: r if row["fit"].intervals else v2.RESERVE_NEW


def depletion(row, pred, reserve, late=0):
    full = row["tank"]["fill_gal"]
    gone = row["U"] / row[pred] * (1 - reserve(row))
    return gone + late * row["day"] / full if late else gone


def stops(row, pred, reserve):
    return row["U"] / (min(depletion(row, pred, reserve), DRY) * row["tank"]["fill_gal"])


def outcome(rows, pred, reserve):
    burned = sum(r["U"] for r in rows)
    n_stops = sum(stops(r, pred, reserve) for r in rows)
    dry = sum(depletion(r, pred, reserve) >= DRY for r in rows)
    return {"fills": len(rows), "burned": burned,
            "error": sum(abs(r["U"] - r[pred]) for r in rows) / burned,
            "bias": sum(r[pred] for r in rows) / burned - 1,
            "stops": n_stops, "drop": burned / n_stops,
            "dry": dry, "per1000": 1000 * dry / len(rows)}


def line(name, o):
    print(f"  {name:<30}{o['fills']:>6}{o['error']:>8.1%}{o['bias']:>+8.1%}"
          f"{o['stops']:>9.0f}{o['drop']:>9.1f}{o['dry']:>9}{o['per1000']:>9.1f}")


def head(title):
    print(f"\n{title}\n  {'':<30}{'fills':>6}{'error':>8}{'bias':>8}"
          f"{'stops':>9}{'avg gal':>9}{'run-outs':>9}{'/1,000':>9}")


# ---------- report ----------

def report(rows, fills, tanks):
    by = defaultdict(list)
    for r in rows:
        by[r["season"]].append(r)
    test = by[REPORT]

    head(f"1. HEADLINE, {label(REPORT)}")
    a, b = outcome(test, "P1", r_v1), outcome(test, "P2", r_v2)
    line("current, reserve 40%", a)
    line(f"v2, reserve {v2.RESERVE:.0%}", b)
    print(f"  stops saved {a['stops'] - b['stops']:.0f} of {a['stops']:.0f} "
          f"({1 - b['stops'] / a['stops']:.1%}), {(a['stops'] - b['stops']) / 52:.1f} a week")
    winter = [r for r in test if r["iv"].closed.month in (12, 1, 2)]
    a, b = outcome(winter, "P1", r_v1), outcome(winter, "P2", r_v2)
    line("  Dec-Feb only, current", a)
    line("  Dec-Feb only, v2", b)
    print(f"  Dec-Feb stops saved {a['stops'] - b['stops']:.0f} "
          f"({(a['stops'] - b['stops']) / (90 / 7):.1f} a week)")

    head("2. EVERY SEASON (2022-23 is warm-up)")
    for s in sorted(by):
        line(f"{label(s)} current", outcome(by[s], "P1", r_v1))
        line(f"{label(s)} v2", outcome(by[s], "P2", r_v2))
    print("  Real R tickets that season, automatic tanks:")
    for s in sorted(by):
        real = [f for t, fs in fills.items() if tanks[t]["dlv"] == "A"
                for f in fs if f["type"] == "R" and season(f["date"]) == s]
        ph = sum(tanks[f["tank_id"]]["k_factor"] == v2.K_PLACEHOLDER for f in real)
        print(f"    {label(s)}: {len(real)}, of which {ph} on tanks with a typed K of 7.0")

    same = sum(t["k_factor"] == v2.K_PLACEHOLDER for t in tanks.values())
    print(f"  {same} of all {len(tanks)} tanks have a typed K of exactly 7.0")

    head("3. CHOOSING THE RESERVE (tuning seasons only)")
    for pct in range(22, 31):
        for s in TUNE:
            line(f"v2 at {pct}%, {label(s)}", outcome(by[s], "P2", r_flat(pct / 100)))
    first = [r for r in rows if r["season"] < REPORT and not r["fit"].intervals]
    print(f"  First interval of a tank, before {label(REPORT)}: {len(first)} intervals")
    for pct in (26, 30, 35, 40):
        o = outcome(first, "P2", r_fixed(pct / 100))
        print(f"    at {pct}%: {o['dry']} run-outs ({o['per1000']:.1f} per 1,000)")

    head(f"4. SAME RESERVES ON {label(REPORT)} (for information, not used to choose)")
    for pct in (22, 24, 25, 26, 27, 28, 30, 35, 40):
        line(f"v2 at {pct}%", outcome(test, "P2", r_flat(pct / 100)))
    for pct in (26, 30, 33, 35, 40):
        line(f"current method at {pct}%", outcome(test, "P1", r_fixed(pct / 100)))

    print(f"\n5. LATE TRUCKS, {label(REPORT)}: modeled run-outs")
    late = sorted(r["late"] for r in test if r["late"] is not None)
    tenth = len(late) // 10
    print(f"  Real trucks against the current due day, {len(late)} fills: middle "
          f"{late[len(late) // 2]:+d} days, 1 in 10 at {late[-tenth]:+d} or later, "
          f"1 in 10 at {late[tenth]:+d} or earlier")
    cold = sorted(r["late"] for r in winter if r["late"] is not None)
    print(f"  Dec-Feb: {sum(x >= 1 for x in cold)} of {len(cold)} came a day or more late, "
          f"{sum(x >= 2 for x in cold)} two or more, {sum(x >= 3 for x in cold)} three or more")
    print(f"  {'every truck late by':<22}{'current':>9}{'v2':>6}{'v2 Dec-Feb':>12}"
          f"{'v2 at 30%':>11}{'v2 at 35%':>11}")

    def count(part, pred, reserve, n):
        return sum(depletion(r, pred, reserve, (r["late"] or 0) if n == "real" else n) >= DRY
                   for r in part)

    for n in (0, 1, 2, 3, 5, "real"):
        name = "as they really were" if n == "real" else f"{n} days"
        print(f"  {name:<22}{count(test, 'P1', r_v1, n):>9}{count(test, 'P2', r_v2, n):>6}"
              f"{count(winter, 'P2', r_v2, n):>12}{count(test, 'P2', r_flat(.30), n):>11}"
              f"{count(test, 'P2', r_flat(.35), n):>11}")

    head(f"6. WHERE v2 DOES WORST, {label(REPORT)}")

    def ph(r):
        return r["tank"]["k_factor"] == v2.K_PLACEHOLDER

    for name, keep in (
            ("heat only", lambda r: r["tank"]["use"] == "H"),
            ("heat and hot water", lambda r: r["tank"]["use"] == "H+W"),
            ("typed K of 7.0", ph), ("any other typed K", lambda r: not ph(r)),
            ("0 intervals learned", lambda r: r["fit"].intervals == 0),
            ("1-2 intervals learned", lambda r: 1 <= r["fit"].intervals <= 2),
            ("3 or more", lambda r: r["fit"].intervals >= 3),
            ("closed Dec-Feb", lambda r: r["iv"].closed.month in (12, 1, 2)),
            ("closed Mar-May", lambda r: r["iv"].closed.month in (3, 4, 5)),
            ("closed Jun-Aug", lambda r: r["iv"].closed.month in (6, 7, 8)),
            ("closed Sep-Nov", lambda r: r["iv"].closed.month in (9, 10, 11)),
            ("heat only, closed Sep-Nov", lambda r: r["tank"]["use"] == "H"
             and r["iv"].closed.month in (9, 10, 11)),
            ("heat only, closed Dec-Feb", lambda r: r["tank"]["use"] == "H"
             and r["iv"].closed.month in (12, 1, 2))):
        part = [r for r in test if keep(r)]
        line(f"{name}: current", outcome(part, "P1", r_v1))
        line(f"{name}: v2", outcome(part, "P2", r_v2))
    for title, rev in (("burned MORE than v2 said (run-out side)", True),
                       ("burned LESS than v2 said (wasted-stop side)", False)):
        print(f"  Ten that {title}:")
        for r in sorted(test, key=lambda r: r["U"] / r["P2"], reverse=rev)[:10]:
            t, iv = r["tank"], r["iv"]
            print(f"    {t['tank_id']} {iv.opened} to {iv.closed}  burned {r['U']:5.1f}  "
                  f"current {r['P1']:5.1f}  v2 {r['P2']:5.1f}  depletion {depletion(r, 'P2', r_v2):.0%}"
                  f"  learned {r['fit'].intervals:>2}  {t['use']:<3} K {t['k_factor']}  {t['notes']}")
    worst = defaultdict(list)
    for r in test:
        worst[r["tank"]["tank_id"]].append(r)
    print("  Ten tanks with the largest v2 error over the season:")
    rank = sorted(worst.items(), key=lambda kv: -outcome(kv[1], "P2", r_v2)["error"])
    for tid, rs in rank[:10]:
        print(f"    {tid}  v2 {outcome(rs, 'P2', r_v2)['error']:.0%}  current "
              f"{outcome(rs, 'P1', r_v1)['error']:.0%}  {len(rs)} intervals  "
              f"{rs[0]['tank']['use']}  {rs[0]['tank']['notes']}")


def weather_check(weather, normals):
    print("\n7. HOW COLD IT WAS (degree days)")
    for s in (2022, *TUNE, REPORT):
        for name, a, b in (("July-June", date(s, 7, 1), date(s + 1, 6, 30)),
                           ("Dec-Feb", date(s, 12, 1), date(s + 1, 3, 1) - timedelta(1))):
            days = [a + timedelta(days=i) for i in range((b - a).days + 1)]
            got = sum(weather[d] for d in days)
            norm = sum(normals[(d.month, d.day)] for d in days)
            print(f"  {label(s)} {name:<10}{got:>7.0f}  normal {norm:>6.0f}  {got / norm - 1:+.0%}")


def tune(data, seasons):
    """One setting at a time, tuning seasons only."""
    head("9. OTHER SETTINGS (tuning seasons together, reserve held)")
    def show(name):
        rows = replay(*data, seasons)
        line(name, outcome(rows, "P2", r_v2))
        cold = [r for r in rows if r["tank"]["use"] == "H"
                and r["iv"].closed.month in (12, 1, 2)]
        print(f"      heat-only tanks, Dec-Feb: bias {outcome(cold, 'P2', r_v2)['bias']:+.1%}")
    show("as shipped")
    for key, values in (("RATE_DRIFT", (0.0, 0.05, 0.15, 0.20)),
                        ("NOISE_SHARE", (0.04, 0.10)), ("NOISE_GAL", (0.0, 8.0)),
                        ("NOISE_MILD", (0.0, 0.25, 1.0)),
                        ("RATE_SD", (0.10, 0.25))):
        keep = getattr(v2, key)
        for v in values:
            setattr(v2, key, v)
            show(f"{key} {v}")
        setattr(v2, key, keep)


# ---------- files ----------

def write_fills(path, rows):
    rows = sorted((r for r in rows if r["season"] == REPORT),
                  key=lambda r: (r["iv"].closed, r["tank"]["tank_id"]))
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["tank_id", "opened", "closed", "gallons_burned",
                    "current_predicted", "v2_predicted"])
        for r in rows:
            w.writerow([r["tank"]["tank_id"], r["iv"].opened, r["iv"].closed,
                        f"{r['U']:.1f}", f"{r['P1']:.1f}", f"{r['P2']:.1f}"])


def write_due(path, tanks, fills, weather, normals):
    as_of = max(weather)
    out = []
    for tid, tank in tanks.items():
        if tank["dlv"] != "A" or tank["status"] != "A":
            continue
        a = v1.estimate(tank, fills[tid], weather, normals, as_of)
        b = v2.estimate(tank, fills[tid], weather, normals, as_of)
        last = max(f["date"] for f in fills[tid] if f["type"] in ("F", "R"))
        out.append((b["due_date"], tid, tank["route"], last, a, b))
    out.sort(key=lambda r: r[:2])
    with open(path, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["tank_id", "route", "last_full_fill", "current_gal_left",
                    "current_due_date", "v2_gal_left", "v2_due_date"])
        for due, tid, route, last, a, b in out:
            w.writerow([tid, route, last, f"{a['est_gal_left']:.1f}", a["due_date"],
                        f"{b['est_gal_left']:.1f}", due])

    print(f"\n8. DUE LIST as of {as_of}: {len(out)} active automatic tanks")
    for days in (0, 7, 14, 21, 28, 42, 56):
        end = as_of + timedelta(days=days)
        print(f"  due by {end}: current {sum(r[4]['due_date'] <= end for r in out):>4}"
              f"   v2 {sum(r[5]['due_date'] <= end for r in out):>4}")
    early = [r for r in out if r[5]["due_date"] < r[4]["due_date"]]
    print(f"  v2 is sooner than current on {len(early)} tanks:")
    for r in early:
        tank, fit = tanks[r[1]], v2.fit_tank(tanks[r[1]], fills[r[1]], weather)
        left, dry = r[5]["est_gal_left"], as_of
        while left > (1 - DRY) * tank["fill_gal"]:
            dry += timedelta(days=1)
            left -= v2.day_use(fit, normals[(dry.month, dry.day)])
        print(f"    {r[1]}  current {r[4]['due_date']}  v2 {r[5]['due_date']}  "
              f"v2 runs dry {dry}  typed K {tanks[r[1]]['k_factor']}  learned K {r[5]['k_factor']}"
              f"  ran dry {sum(f['type'] == 'R' for f in fills[r[1]])} times")

    print(f"\n   Ticket {EXAMPLE_TICKET}, seen from the night before:")
    for tid, history in fills.items():
        for f in history:
            if f["ticket"] == EXAMPLE_TICKET:
                args = (tanks[tid], history, weather, normals, f["date"] - timedelta(days=1))
                a, b = v1.estimate(*args), v2.estimate(*args)
                print(f"  {tid} {f['date']}: {f['gallons']:.0f} gal into {tanks[tid]['fill_gal']:.0f}, "
                      f"so {tanks[tid]['fill_gal'] - f['gallons']:.0f} were left\n"
                      f"  current said {a['est_gal_left']} left, due {a['due_date']}; "
                      f"v2 said {b['est_gal_left']} left, due {b['due_date']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--data", default=".")
    ap.add_argument("--out", default=".")
    ap.add_argument("--tune", action="store_true")
    ap.add_argument("--no-report-season", action="store_true",
                    help="tuning seasons only, 2025-26 is not scored or shown")
    args = ap.parse_args()
    data = load(args.data)
    tanks, fills, weather, normals = data
    if args.no_report_season:
        tune(data, TUNE)
        return
    rows = replay(*data, (2022, *TUNE, REPORT))
    report(rows, fills, tanks)
    weather_check(weather, normals)
    write_fills(os.path.join(args.out, "backtest_fills.csv"), rows)
    write_due(os.path.join(args.out, "due_list.csv"), tanks, fills, weather, normals)
    if args.tune:
        tune(data, TUNE)


if __name__ == "__main__":
    main()
```

## DISP-412/backtest\_fills.csv

[Open the file](output/DISP-412/backtest_fills.csv) · CSV table, 48 KB

| tank\_id | opened | closed | gallons\_burned | current\_predicted | v2\_predicted |
|---|---|---|---|---|---|
| T1521 | 2025-03-03 | 2025-07-01 | 164.7 | 180.4 | 185.1 |
| T2261 | 2025-03-10 | 2025-07-03 | 163.7 | 150.5 | 164.9 |
| T1137 | 2025-02-28 | 2025-07-07 | 200.6 | 180.8 | 199.3 |
| T2664 | 2025-03-18 | 2025-07-07 | 170.8 | 149.5 | 178.1 |
| T3258 | 2025-03-05 | 2025-07-07 | 246.3 | 298.2 | 272.9 |
| T4174 | 2025-03-10 | 2025-07-07 | 202.2 | 153.5 | 208.0 |
| T2190 | 2025-03-17 | 2025-07-15 | 122.8 | 147.9 | 149.7 |
| T2375 | 2025-03-17 | 2025-07-15 | 197.6 | 178.7 | 224.2 |
| T2070 | 2025-03-24 | 2025-07-17 | 166.2 | 147.2 | 171.0 |
| T3609 | 2025-02-24 | 2025-07-17 | 267.2 | 226.8 | 276.4 |
| T1759 | 2025-03-10 | 2025-07-21 | 159.9 | 154.2 | 165.0 |
| T4282 | 2025-03-13 | 2025-07-21 | 190.0 | 147.7 | 196.1 |
| T2892 | 2025-03-27 | 2025-07-23 | 155.9 | 147.9 | 149.4 |
| T3628 | 2025-03-27 | 2025-07-24 | 143.0 | 153.1 | 140.5 |
| T3212 | 2025-03-31 | 2025-07-30 | 141.4 | 145.8 | 135.4 |
| T1191 | 2025-03-19 | 2025-08-04 | 188.7 | 151.0 | 209.5 |
| T4568 | 2025-03-24 | 2025-08-04 | 130.3 | 141.1 | 130.4 |
| T1296 | 2025-03-20 | 2025-08-05 | 162.3 | 150.3 | 165.0 |
| T4745 | 2025-04-28 | 2025-08-07 | 138.1 | 144.4 | 127.3 |
| T1129 | 2025-03-17 | 2025-08-08 | 109.1 | 151.5 | 116.9 |
| T1133 | 2025-03-24 | 2025-08-08 | 176.3 | 149.4 | 180.0 |
| T2719 | 2025-04-02 | 2025-08-08 | 110.7 | 152.7 | 115.5 |
| T3074 | 2025-01-27 | 2025-08-08 | 162.6 | 150.4 | 173.0 |
| T3757 | 2025-03-24 | 2025-08-11 | 156.9 | 153.2 | 144.5 |
| T4111 | 2025-02-17 | 2025-08-11 | 139.9 | 151.8 | 185.5 |
| T1640 | 2025-03-05 | 2025-08-12 | 281.0 | 303.1 | 282.1 |
| T2004 | 2025-03-24 | 2025-08-13 | 209.7 | 153.4 | 200.8 |
| T2387 | 2025-03-24 | 2025-08-13 | 181.5 | 182.8 | 183.2 |
| T4200 | 2025-04-08 | 2025-08-21 | 190.8 | 179.7 | 183.0 |
| T2631 | 2025-04-11 | 2025-08-25 | 127.2 | 150.2 | 140.9 |
| T3447 | 2025-03-17 | 2025-08-25 | 299.7 | 300.2 | 316.1 |
| T3204 | 2025-04-14 | 2025-08-26 | 153.9 | 153.9 | 141.2 |
| T3629 | 2025-03-25 | 2025-08-26 | 231.4 | 153.3 | 200.0 |
| T1158 | 2025-06-11 | 2025-09-01 | 84.8 | 72.9 | 79.5 |
| T2805 | 2025-03-10 | 2025-09-01 | 132.7 | 133.1 | 154.3 |
| T2930 | 2025-03-31 | 2025-09-01 | 239.8 | 196.6 | 234.3 |
| T2995 | 2025-02-11 | 2025-09-01 | 432.8 | 369.7 | 434.7 |
| T3059 | 2025-03-31 | 2025-09-01 | 195.9 | 180.0 | 224.3 |
| T4233 | 2025-05-16 | 2025-09-02 | 130.7 | 98.2 | 125.8 |
| T1364 | 2025-03-27 | 2025-09-03 | 178.0 | 153.4 | 182.4 |
| T2664 | 2025-07-07 | 2025-09-03 | 57.4 | 47.5 | 52.0 |
| T4687 | 2025-03-18 | 2025-09-03 | 212.8 | 179.1 | 201.5 |
| T3603 | 2025-02-24 | 2025-09-04 | 106.5 | 106.9 | 113.5 |
| T3990 | 2025-03-03 | 2025-09-04 | 266.8 | 295.9 | 298.1 |
| T1321 | 2025-03-17 | 2025-09-08 | 254.5 | 176.9 | 234.2 |
| T3101 | 2025-05-07 | 2025-09-08 | 103.9 | 117.9 | 98.2 |
| T3672 | 2025-03-31 | 2025-09-09 | 185.6 | 175.9 | 195.6 |
| T4426 | 2025-03-24 | 2025-09-09 | 187.1 | 181.1 | 179.1 |
| T4789 | 2025-05-14 | 2025-09-09 | 127.5 | 126.9 | 108.9 |
| T2239 | 2025-02-18 | 2025-09-11 | 323.9 | 291.8 | 301.4 |
| T2361 | 2025-05-12 | 2025-09-12 | 140.1 | 122.1 | 133.5 |
| T3007 | 2025-04-07 | 2025-09-12 | 172.5 | 180.3 | 172.4 |
| T2142 | 2025-02-25 | 2025-09-15 | 307.0 | 328.7 | 336.4 |
| T2490 | 2025-05-02 | 2025-09-15 | 180.5 | 152.9 | 178.5 |
| T3943 | 2025-05-19 | 2025-09-16 | 123.3 | 111.1 | 128.1 |
| T4629 | 2025-03-28 | 2025-09-16 | 60.8 | 100.5 | 91.6 |
| T1067 | 2025-04-08 | 2025-09-19 | 225.5 | 148.7 | 216.8 |
| T1506 | 2025-04-14 | 2025-09-19 | 114.0 | 150.7 | 112.2 |
| T2477 | 2025-05-14 | 2025-09-19 | 135.9 | 116.0 | 126.5 |

… (981 more rows in the original file)

## DISP-412/due\_list.csv

[Open the file](output/DISP-412/due_list.csv) · CSV table, 15 KB

| tank\_id | route | last\_full\_fill | current\_gal\_left | current\_due\_date | v2\_gal\_left | v2\_due\_date |
|---|---|---|---|---|---|---|
| T2050 | W1 | 2026-02-19 | 112.8 | 2026-11-03 | 62.0 | 2026-10-18 |
| T4516 | W2 | 2026-02-16 | 216.1 | 2026-10-27 | 137.2 | 2026-10-22 |
| T1067 | W2 | 2026-06-02 | 113.5 | 2026-10-27 | 76.6 | 2026-10-23 |
| T1648 | W1 | 2026-05-18 | 97.7 | 2026-10-18 | 78.3 | 2026-10-25 |
| T3872 | W1 | 2026-06-04 | 107.7 | 2026-10-22 | 115.0 | 2026-10-25 |
| T1285 | W1 | 2026-03-17 | 109.6 | 2026-10-25 | 81.8 | 2026-10-28 |
| T3629 | W1 | 2026-06-01 | 117.8 | 2026-10-29 | 91.9 | 2026-10-30 |
| T3897 | W1 | 2026-03-16 | 224.4 | 2026-10-27 | 167.7 | 2026-10-30 |
| T3379 | W1 | 2026-03-02 | 125.2 | 2026-10-22 | 98.0 | 2026-10-31 |
| T1232 | W1 | 2026-03-09 | 302.6 | 2026-12-01 | 172.6 | 2026-11-01 |
| T2112 | W2 | 2026-07-08 | 140.1 | 2026-11-05 | 103.5 | 2026-11-01 |
| T4485 | W2 | 2026-05-04 | 131.6 | 2026-10-25 | 112.2 | 2026-11-02 |
| T3839 | W2 | 2026-04-24 | 124.1 | 2026-10-30 | 132.6 | 2026-11-03 |
| T2243 | W2 | 2026-04-10 | 130.1 | 2026-11-05 | 100.8 | 2026-11-04 |
| T4074 | W1 | 2026-03-23 | 99.1 | 2026-10-18 | 95.6 | 2026-11-04 |
| T1552 | W2 | 2026-05-18 | 100.6 | 2026-10-19 | 109.9 | 2026-11-05 |
| T3948 | W2 | 2026-04-17 | 244.0 | 2026-11-03 | 197.4 | 2026-11-05 |
| T3943 | W1 | 2026-06-24 | 127.5 | 2026-10-31 | 116.6 | 2026-11-07 |
| T1878 | W2 | 2026-05-04 | 124.9 | 2026-10-27 | 127.2 | 2026-11-08 |
| T4687 | W1 | 2026-05-01 | 124.6 | 2026-10-21 | 120.3 | 2026-11-08 |
| T4745 | W2 | 2026-08-17 | 130.1 | 2026-10-27 | 145.5 | 2026-11-10 |
| T4175 | W1 | 2026-03-27 | 117.9 | 2026-10-30 | 109.1 | 2026-11-11 |
| T1941 | W1 | 2026-04-20 | 142.1 | 2026-11-10 | 121.5 | 2026-11-12 |
| T3369 | W1 | 2026-06-01 | 105.5 | 2026-10-21 | 133.0 | 2026-11-12 |
| T3955 | W1 | 2026-04-08 | 125.3 | 2026-11-01 | 117.2 | 2026-11-12 |
| T1158 | W1 | 2026-08-04 | 151.5 | 2026-11-06 | 142.0 | 2026-11-13 |
| T1948 | W1 | 2026-07-15 | 132.7 | 2026-10-30 | 137.8 | 2026-11-13 |
| T1446 | W2 | 2026-03-25 | 126.3 | 2026-11-05 | 113.6 | 2026-11-14 |
| T1469 | W2 | 2026-04-09 | 118.2 | 2026-10-28 | 122.0 | 2026-11-14 |
| T4596 | W1 | 2026-06-19 | 126.6 | 2026-10-31 | 142.2 | 2026-11-14 |
| T1364 | W2 | 2026-06-24 | 136.6 | 2026-11-07 | 124.9 | 2026-11-15 |
| T1640 | W1 | 2026-04-13 | 206.6 | 2026-10-21 | 228.2 | 2026-11-15 |
| T2624 | W1 | 2026-03-10 | 109.9 | 2026-10-26 | 106.5 | 2026-11-15 |
| T2999 | W1 | 2026-07-24 | 121.9 | 2026-10-25 | 140.9 | 2026-11-15 |
| T4262 | W1 | 2026-04-16 | 298.9 | 2026-11-30 | 225.9 | 2026-11-15 |
| T1296 | W2 | 2026-05-25 | 109.5 | 2026-10-24 | 125.3 | 2026-11-16 |
| T3059 | W1 | 2026-06-25 | 167.4 | 2026-11-04 | 167.2 | 2026-11-16 |
| T1352 | W2 | 2026-09-22 | 188.1 | 2026-11-11 | 181.7 | 2026-11-17 |
| T4282 | W1 | 2026-06-29 | 144.6 | 2026-11-11 | 136.5 | 2026-11-17 |
| T1517 | W1 | 2026-04-03 | 134.1 | 2026-11-08 | 125.4 | 2026-11-18 |
| T2098 | W1 | 2026-08-11 | 200.1 | 2026-11-12 | 192.7 | 2026-11-18 |
| T3689 | W2 | 2026-04-06 | 103.9 | 2026-10-21 | 126.6 | 2026-11-18 |
| T3756 | W1 | 2026-04-24 | 109.0 | 2026-10-22 | 139.1 | 2026-11-18 |
| T4287 | W2 | 2026-03-05 | 98.2 | 2026-10-18 | 108.6 | 2026-11-18 |
| T1454 | W1 | 2026-06-08 | 112.3 | 2026-10-24 | 139.9 | 2026-11-19 |
| T1483 | W1 | 2026-03-16 | 292.1 | 2026-11-02 | 283.3 | 2026-11-19 |
| T2093 | W2 | 2026-02-03 | 259.8 | 2026-10-26 | 240.0 | 2026-11-19 |
| T2178 | W1 | 2026-03-10 | 108.4 | 2026-10-25 | 113.1 | 2026-11-19 |
| T2188 | W2 | 2026-05-06 | 97.3 | 2026-10-18 | 120.9 | 2026-11-19 |
| T4346 | W1 | 2026-07-17 | 144.3 | 2026-11-05 | 137.5 | 2026-11-19 |
| T4873 | W2 | 2026-04-10 | 208.9 | 2026-10-22 | 237.7 | 2026-11-19 |
| T1321 | W2 | 2026-06-10 | 179.0 | 2026-11-18 | 156.2 | 2026-11-20 |
| T2294 | W1 | 2026-04-20 | 179.9 | 2026-11-13 | 167.8 | 2026-11-20 |
| T3314 | W2 | 2026-07-10 | 151.9 | 2026-11-18 | 148.0 | 2026-11-20 |
| T3628 | W2 | 2026-06-25 | 121.0 | 2026-10-27 | 143.7 | 2026-11-20 |
| T3896 | W1 | 2026-04-23 | 130.2 | 2026-11-02 | 138.2 | 2026-11-20 |
| T4392 | W1 | 2026-06-26 | 134.9 | 2026-11-04 | 144.1 | 2026-11-20 |
| T1625 | W2 | 2026-05-14 | 162.7 | 2026-11-13 | 164.0 | 2026-11-21 |
| T1795 | W2 | 2026-03-05 | 104.8 | 2026-10-25 | 109.9 | 2026-11-21 |

… (220 more rows in the original file)

## DISP-412/PR.md

[Open the file](output/DISP-412/PR.md) · text, 5 KB

# DISP-412: forecast each tank from its own fills

**Replaying last season (2025-26), the new forecast makes 236 fewer stops, 22%, and has 2 run-outs where the current one has 1.**

| 2025-26, W1 and W2, automatic tanks | Current | New (v2) | Change |
|---|---:|---:|---:|
| Stops | 1,053 | 817 | 236 fewer |
| Stops, December to February | 464 | 356 | 108 fewer, about 8 a week |
| Average drop, gallons | 166 | 214 | 48 more |
| **Run-outs** | **1** | **2** | **1 more** |
| Run-outs per 1,000 fills (limit 5) | 1.0 | 1.9 | |
| Forecast error (target 10%) | 16.6% | 7.4% | |
| Deliver when this much is left | 40% | 26% | |

Both columns are modeled, on the same 1,040 fills. We really had 2 run-outs last season, so the model is close. In the two seasons before, v2 has 2 and 4 run-outs and current has 3 and 5.

## Before switching over

- **Late trucks.** The table assumes every truck comes on the due day. With trucks as early and late as they really ran last season, v2 still has 2 run-outs. With every truck 5 days late it has 9, against 4 for current. A 30% reserve saves 190 stops instead of 236 and has 2 run-outs even at 5 days late. If being a driver short means running behind, use that. It is one number, `RESERVE`.
- **Last winter was mild**, 9% fewer degree days than normal from December to February. A normal winter needs more stops either way.
- **The first weeks will look better than the season.** By November 15, 98 tanks come due on the current list and 35 on v2. Part of that is stops moved later: from November 30 to December 13, v2 has 71 coming due and current has 63.
- **Eleven tanks need a truck sooner than the board says.** T2050 is due now (board: November 3). T1232 has run dry seven times since 2022. The board has it on December 1, and v2 expects it to be empty around November 27.
- **The 151 gallons in a 250** (T2511, October 13) is the 40% rule working as written: 60% of 250 is 150. v2 would have sent the truck on November 3.

## How it works

Each tank has two rates: gallons per degree day (K is 1 over that, base 65 F) and gallons per day for hot water. They start from the typed K and are corrected after every full fill, by more when the forecast missed by more than it usually does (a Kalman filter, in `fit_tank`). `estimate()` keeps its signature and four keys, and adds `k_factor` and `base_gal_day`.

## What I chose and why

- **Reserve: 26% for the fleet.** On the tuning seasons 24% broke the limit. 25% passed, but with 5 run-outs in 2024-25, the most that season allows. I took one more point, for about 12 stops a season. 2025-26 was not used to set anything.
- **The better forecast is what makes 26% safe.** The current method at 26% has 34 run-outs.
- **New tanks stay at 40% until their first full-to-full interval closes.** At 26%, first intervals before 2025-26 had 13 run-outs in 268. At 40% they had none.
- **A typed K of exactly 7.0 is treated as "not known".** 49 of 312 tanks have it, and 15 of the 16 real run-outs were on them. Those tanks start from tank size instead.
- **Old fills fade quickly.** In the tests, a house that cuts its burn by 35% is forecast within 12% after three fills.
- **Mild-weather fills count for less**, because the furnace may not run. Overall error stays about the same, but the winter under-forecast on heat-only tanks drops from 2.3% to 0.8%.
- **A run-dry ticket can raise a tank's rates but not lower them.** The house may have needed more than the tank held.

## Where it does worst

- **Heat-only tanks in fall.** Fills closing September to November are 16.5% off, nearly all forecast too high, so trucks come early. Base 65 counts mild days when these furnaces are off. A lower base for these tanks is the next thing to try.
- **The first fill after a house changes.** T1732 got a heat pump in November 2025. v2 then forecast 176 gallons and it burned 93, a wasted stop. A jump in burn is the dangerous direction. T2328 burned 161 gallons against a forecast of 120, with nothing in the notes, and is one of the two run-outs (December). The other is T1578 (September).
- **Brand-new tanks.** First intervals are 11.5% off (14 last season).

## Merging

- Merging changes nothing on the board. To switch, `nightly_dispatch` has to import `estimate` from `tank_forecast`. Keep `current_forecast.py`, because the loaders still live there.
- Existing problem, not fixed here: `load_weather` crashes if the newest day in the weather file is blank. Both methods hit it.
- Run `pytest test_tank_forecast.py`, and `python backtest.py --data <folder> --out <folder> --tune` for every number above. `due_list.csv` is as of October 18, 2026.

## DISP-412/tank\_forecast.py

[Open the file](output/DISP-412/tank_forecast.py) · Python code, 7 KB

```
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
```

## DISP-412/test\_tank\_forecast.py

[Open the file](output/DISP-412/test_tank_forecast.py) · Python code, 10 KB

```
"""Unit tests for tank_forecast and for the scoring in backtest.

    pytest test_tank_forecast.py

Needs current_forecast.py on the path. No data files: everything is made up here.
"""
from datetime import date, timedelta

import pytest

import backtest
import current_forecast as v1
import tank_forecast as v2

START = date(2023, 7, 1)
DD_BY_MONTH = {1: 24, 2: 20, 3: 17, 4: 12, 5: 6, 6: 2, 7: 0, 8: 0, 9: 2, 10: 10,
               11: 18, 12: 23}
WEATHER = {START + timedelta(days=i): float(DD_BY_MONTH[(START + timedelta(days=i)).month])
           for i in range(6 * 365)}
NORMALS = {(d.month, d.day): dd for d, dd in WEATHER.items()}
NORMALS[(2, 29)] = 17.0


def make_tank(use="H", k=7.1, fill_gal=250.0):
    return {"tank_id": "T1", "use": use, "k_factor": k, "fill_gal": fill_gal}


def fill(d, gallons, kind="F"):
    return {"date": d, "gallons": float(gallons), "type": kind}


def history(rate, base, n, start=START, take=150.0):
    """n+1 full fills of a house that burns exactly `rate` and `base`."""
    fills, d, used = [fill(start, 100)], start, 0.0
    while len(fills) <= n:
        d += timedelta(days=1)
        used += rate * WEATHER[d] + base
        if used >= take:
            fills.append(fill(d, used))
            used = 0.0
    return fills


# ---------- intervals ----------

def test_interval_is_closing_ticket_plus_partials_between():
    d = [date(2024, 1, i) for i in (1, 10, 20, 30)]
    ivs = v2.intervals([fill(d[0], 90), fill(d[1], 40, "P"), fill(d[2], 100), fill(d[3], 60)])
    assert [(i.opened, i.closed, i.gallons) for i in ivs] == [
        (d[0], d[2], 140.0), (d[2], d[3], 60.0)]


def test_partial_before_the_first_full_fill_is_not_burn():
    d = [date(2024, 1, i) for i in (1, 10, 20)]
    ivs = v2.intervals([fill(d[0], 40, "P"), fill(d[1], 100), fill(d[2], 80)])
    assert [(i.opened, i.gallons) for i in ivs] == [(d[1], 80.0)]


def test_dry_fill_closes_an_interval_and_opens_the_next():
    d = [date(2024, 1, i) for i in (1, 10, 20)]
    ivs = v2.intervals([fill(d[0], 90), fill(d[1], 237, "R"), fill(d[2], 80)])
    assert [i.ran_dry for i in ivs] == [True, False]


# ---------- learning ----------

@pytest.mark.parametrize("use, rate, base", [("H", 0.19, 0.0), ("H", 0.10, 0.0),
                                             ("H+W", 0.15, 1.0), ("H+W", 0.09, 0.4)])
def test_learns_a_steady_house(use, rate, base):
    fit = v2.fit_tank(make_tank(use), history(rate, base, 12), WEATHER)
    assert fit.intervals == 12
    for month_dd, days in ((22 * 31, 31), (4 * 31, 31)):        # January, then May
        truth = rate * month_dd + base * days
        assert fit.heat_rate * month_dd + fit.base_rate * days == pytest.approx(truth, rel=0.10)


def test_learning_uses_the_same_days_as_the_forecast():
    a, b = date(2024, 1, 1), date(2024, 2, 1)
    fills = [fill(a, 90), fill(b, 140)]
    rate = v2.fit_tank(make_tank(), fills, WEATHER).heat_rate
    assert v2.fit_tank(make_tank(), fills, {**WEATHER, a: 500.0}).heat_rate == rate
    assert v2.fit_tank(make_tank(), fills, {**WEATHER, b: 500.0}).heat_rate < rate


def test_new_furnace_is_picked_up_within_three_fills():
    before = history(0.20, 0.0, 8)
    after = history(0.13, 0.0, 3, start=before[-1]["date"])[1:]
    tank = make_tank(k=4.65)
    assert v2.fit_tank(tank, before, WEATHER).heat_rate == pytest.approx(0.20, rel=0.03)
    assert v2.fit_tank(tank, before + after, WEATHER).heat_rate == pytest.approx(0.13, rel=0.12)


def test_running_dry_can_raise_the_rate_but_not_lower_it():
    tank, opened, closed = make_tank(), date(2024, 1, 1), date(2024, 2, 1)
    rate0 = v2.fit_tank(tank, [fill(opened, 90)], WEATHER).heat_rate

    def rate(gallons, kind):
        return v2.fit_tank(
            tank, [fill(opened, 90), fill(closed, gallons, kind)], WEATHER).heat_rate

    expected = rate0 * 24 * 30 + rate0 * 20
    assert rate(expected * 0.7, "F") < rate0
    assert rate(expected * 0.7, "R") == rate0
    assert rate(expected * 1.3, "R") == rate(expected * 1.3, "F") > rate0


def test_rates_stay_physical_when_a_heat_pump_takes_over():
    fills = history(0.16, 0.0, 4)
    d = fills[-1]["date"]
    for _ in range(6):
        d += timedelta(days=60)
        fills.append(fill(d, 3))
    for use in ("H", "H+W"):
        fit = v2.fit_tank(make_tank(use), fills, WEATHER)
        assert fit.heat_rate > 0 and fit.base_rate >= 0


def test_typed_k_is_the_starting_point():
    slow, fast = (v2.starting_point(make_tank(k=k))[0] for k in (10.0, 5.0))
    assert fast == pytest.approx(2 * slow)


def test_placeholder_k_starts_from_tank_size_and_is_trusted_less():
    small, big = (v2.starting_point(make_tank(k=7.0, fill_gal=g)) for g in (250, 610))
    assert big[0] > 1.4 * small[0]
    typed = v2.starting_point(make_tank(k=7.1))
    assert small[2] / small[0] > typed[2] / typed[0]


# ---------- estimate ----------

def test_keys_are_the_current_four_plus_two():
    args = (make_tank("H+W"), history(0.15, 0.7, 3), WEATHER, NORMALS, date(2024, 6, 1))
    old, new = v1.estimate(*args), v2.estimate(*args)
    assert set(new) == set(old) | {"k_factor", "base_gal_day"}
    assert {k: type(new[k]) for k in old} == {k: type(old[k]) for k in old}


@pytest.mark.parametrize("use", ["H", "H+W"])
@pytest.mark.parametrize("k", [4.0, 7.0, 13.8])
def test_one_fill_is_enough_for_a_forecast(use, k):
    out = v2.estimate(make_tank(use, k), [fill(START, 120)], WEATHER, NORMALS, date(2023, 8, 1))
    assert out["due_date"] > date(2023, 8, 1)


def test_no_full_fill_means_no_forecast():
    as_of = date(2024, 1, 1)
    assert v2.estimate(make_tank(), [], WEATHER, NORMALS, as_of) is None
    assert v2.estimate(make_tank(), [fill(START, 50, "P")], WEATHER, NORMALS, as_of) is None


def test_nothing_after_as_of_is_used():
    fills, as_of = history(0.16, 0.0, 8), date(2024, 3, 1)
    known = [f for f in fills if f["date"] <= as_of]
    assert len(known) < len(fills)
    weather = {d: dd for d, dd in WEATHER.items() if d <= as_of}
    assert (v2.estimate(make_tank(), fills, WEATHER, NORMALS, as_of)
            == v2.estimate(make_tank(), known, weather, NORMALS, as_of))


def test_burn_starts_the_day_after_the_fill_and_includes_the_end_date():
    fit = v2.Fit(0.1, 0.5, 3)
    a = date(2024, 1, 10)
    weather = {a: 1000.0, a + timedelta(1): 10.0, a + timedelta(2): 20.0, a + timedelta(3): 1000.0}
    assert v2.gallons_used(fit, a, a, weather) == 0
    assert v2.gallons_used(fit, a, a + timedelta(2), weather) == pytest.approx(0.1 * 30 + 0.5 * 2)


def test_tank_is_full_on_the_day_it_is_filled():
    fills = history(0.16, 0.0, 4)
    out = v2.estimate(make_tank(), fills, WEATHER, NORMALS, fills[-1]["date"])
    assert out["est_gal_left"] == 250.0 and out["pct_left"] == 1.0


def test_due_is_the_first_day_at_or_below_the_reserve():
    tank, fills = make_tank("H+W"), history(0.15, 0.7, 4)
    as_of = fills[-1]["date"] + timedelta(days=5)
    fit = v2.fit_tank(tank, fills, WEATHER)
    due = v2.estimate(tank, fills, WEATHER, NORMALS, as_of)["due_date"]

    def left(d):
        days = [as_of + timedelta(i) for i in range(1, (d - as_of).days + 1)]
        ahead = sum(v2.day_use(fit, NORMALS[(x.month, x.day)]) for x in days)
        return 250 - v2.gallons_used(fit, fills[-1]["date"], as_of, WEATHER) - ahead

    assert left(due) <= v2.RESERVE * 250 < left(due - timedelta(days=1))


def test_exactly_at_the_reserve_is_due_that_day(monkeypatch):
    monkeypatch.setattr(v2, "fit_tank", lambda *a: v2.Fit(1e-12, 1.0, 5))
    tank = make_tank(fill_gal=100.0)
    no_heat = dict.fromkeys(NORMALS, 0.0)
    out = v2.estimate(tank, [fill(START, 60)], WEATHER, no_heat, START)
    assert out["due_date"] == START + timedelta(days=74)        # 100 - 74 = 26


def test_tank_already_below_the_reserve_is_due_today():
    fills = history(0.16, 0.0, 4)
    as_of = fills[-1]["date"] + timedelta(days=300)
    out = v2.estimate(make_tank(), fills, WEATHER, NORMALS, as_of)
    assert out["est_gal_left"] == 0.0 and out["due_date"] == as_of


def test_partial_after_the_last_full_fill_adds_to_the_tank():
    fills = history(0.16, 0.0, 4)
    d = fills[-1]["date"]
    as_of = d + timedelta(days=40)
    args = (WEATHER, NORMALS, as_of)
    without = v2.estimate(make_tank(), fills, *args)["est_gal_left"]

    def plus(gallons):
        partial = fill(d + timedelta(20), gallons, "P")
        return v2.estimate(make_tank(), fills + [partial], *args)["est_gal_left"]

    assert plus(30) == pytest.approx(without + 30)
    assert plus(5000) == 250.0


def test_new_tank_keeps_the_old_reserve_until_its_first_interval_closes():
    assert v2.reserve_share(v2.Fit(0.1, 0, 0)) == v2.RESERVE_NEW
    assert v2.reserve_share(v2.Fit(0.1, 0, 1)) == v2.RESERVE
    assert v2.RESERVE < v2.RESERVE_NEW


def test_tank_that_hardly_burns_stops_at_the_horizon(monkeypatch):
    monkeypatch.setattr(v2, "fit_tank", lambda *a: v2.Fit(0.0001, 0.0, 5))
    out = v2.estimate(make_tank(), [fill(START, 60)], WEATHER, NORMALS, START)
    assert out["due_date"] == START + timedelta(days=v2.MAX_DAYS_AHEAD)


# ---------- scoring ----------

def scored(burned, predicted, n_learned=5):
    return {"tank": make_tank(), "U": burned, "P2": predicted, "fit": v2.Fit(0.1, 0, n_learned)}


def test_scoring_matches_a_hand_count():
    rows = [scored(150, 150), scored(120, 150), scored(200, 150)]
    o = backtest.outcome(rows, "P2", backtest.r_flat(0.25))
    # depletion 0.75, 0.60 and 1.00. The last one is a run-out, capped at 0.95.
    assert o["dry"] == 1 and o["per1000"] == pytest.approx(1000 / 3)
    assert o["error"] == pytest.approx(80 / 470)
    assert o["stops"] == pytest.approx(150 / 187.5 + 120 / 150 + 200 / 237.5)
    assert o["drop"] == pytest.approx(470 / o["stops"])


def test_replay_predicts_from_the_opening_date_and_skips_what_it_should():
    tank = {**make_tank(), "dlv": "A", "status": "C"}
    fills = history(0.16, 0.0, 6)
    fills.append(fill(fills[-1]["date"] + timedelta(days=3), 20))       # top-off
    seasons = (2023, 2024, 2025)
    rows = backtest.replay({"T1": tank}, {"T1": fills}, WEATHER, NORMALS, seasons)
    assert [r["fit"].intervals for r in rows] == [0, 1, 2, 3, 4, 5]
    will_call = {"T1": {**tank, "dlv": "W"}}
    assert backtest.replay(will_call, {"T1": fills}, WEATHER, NORMALS, seasons) == []


def test_season_runs_july_to_june():
    assert backtest.season(date(2025, 6, 30)) == 2024
    assert backtest.season(date(2025, 7, 1)) == 2025
```
