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
