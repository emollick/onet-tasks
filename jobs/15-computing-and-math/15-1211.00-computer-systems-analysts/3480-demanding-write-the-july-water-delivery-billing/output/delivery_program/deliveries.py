#!/usr/bin/env python3
"""Water delivered and what to bill, from the radio file, the gate log and the orders.

    python deliveries.py --month 2026-07 --in C:\\deliveries\\2026-07 --out C:\\deliveries\\2026-07\\out

Add --post after the statements are mailed, to lock that month's billed numbers.
See README.txt. Everything that changes from time to time is in the settings folder.
"""
import argparse
import calendar
import datetime as dt
import re
import sys
import traceback
from pathlib import Path

try:
    import openpyxl  # noqa: F401
except ImportError:
    sys.exit("openpyxl is not installed on this computer. Ask IT to install it: pip install openpyxl")

from pbid import billing, levels, office, output, radio
from pbid.common import QUARTER, Exceptions, Settings, Stop, hm


def find(folder, pattern, what, needed=True):
    files = sorted(p for p in folder.glob(pattern) if p.is_file() and not p.name.startswith("~$"))
    if not files and needed:
        raise Stop(f"No {what} in {folder}. Looked for a file named like {pattern}.")
    return files


def radio_notes(info, stations, exc, first, last):
    """What the receiver itself noted, and the state of the radio file."""
    bad = [b for b in info["bad"] if b[0] is None or first <= b[0] < last + dt.timedelta(hours=3)]
    if bad:
        exc.add("all", None, None,
                f"{len(bad)} damaged lines out of {info['total']:,} in the radio file (they fail Tessel's check code). "
                f"{info['copies']} more were second copies of a message heard twice.",
                "Threw them out. Each reading is sent twice, so nothing is lost unless two lines in a row are damaged; "
                "any gap is listed under its station.", "Nobody, unless the count climbs")
    down = None
    for n in info["notes"]:
        m = re.match(r"# (\S+Z) (.*)", n)
        if not m:
            continue
        try:
            t = dt.datetime.strptime(m[1], "%Y-%m-%dT%H:%M:%SZ") - info["utc"]
        except ValueError:
            continue
        if "link DOWN" in m[2]:
            down = t
        elif "link UP" in m[2] and down:
            exc.add("all", down, t, "The radio repeater was down (receiver's own note).",
                    "The loggers held their readings and sent them when it came back. Put each one at the time it was "
                    "made, not the time it arrived.", "Bobby: for information. Stations that lost power are listed on their own")
            down = None
    if down:
        exc.add("all", down, None, "The repeater went down and had not come back by the end of the radio file.",
                "Hours with no readings are ESTIMATED.", "Bobby / Laura: run again once the held readings are in", True)
    by = {}
    for f in info["frames"]:
        by.setdefault(f.station, []).append(f)
    for st, fs in sorted(by.items()):
        fs.sort(key=lambda f: f.heard)
        for a, b in zip(fs, fs[1:]):
            if a.firmware != b.firmware:
                odd = []
                if b.metric:
                    odd.append("sends millimetres")
                if b.daylight:
                    odd.append("keeps daylight time, an hour ahead")
                if not b.keyed and b.firmware >= 400:
                    odd.append("has no sensor depth keyed in")
                exc.add(st, a.heard, b.heard,
                        f"The logger changed from version {a.firmware / 100:.2f} to {b.firmware / 100:.2f}."
                        + (" It " + (", ".join(odd[:-1]) + " and " if odd[1:] else "") + odd[-1] + "." if odd else " Sensor depths are keyed in."),
                        "Read each message by the rules for its own version and allowed for all of this. Checked against "
                        "the painted gauge.", "Karen: put it in the station register"
                        + (". Laura: factory settings are still in it; safe to leave, the program reads them" if odd else ""))
        low = [f for f in fs if f.low_battery and first <= f.heard < last]
        if len(low) >= 3:
            exc.add(st, low[0].heard, low[-1].heard,
                    f"The logger sent a low battery warning {len(low)} times on {len({f.heard.date() for f in low})} days. "
                    f"The voltage it reports is {min(f.volts for f in low)} to {max(f.volts for f in low)}, which is not low.",
                    "Nothing. The readings are good.", "Bobby: test the battery at the next visit before it quits")
        if fs[-1].heard < last:
            exc.add(st, fs[-1].heard, last, "The radio file has nothing from this station after this.",
                    "Filled in the rest as ESTIMATED.",
                    "Yolanda: export the radio file again, through 2:00 a.m. on the first of the next month", True)


def run_month(month, folder, out, post=False):
    try:
        first = dt.datetime.strptime(month, "%Y-%m")
    except ValueError:
        raise Stop("Write the month like 2026-08.")
    if not folder.is_dir():
        raise Stop(f"There is no folder {folder}.")
    last = first + dt.timedelta(days=calendar.monthrange(first.year, first.month)[1])
    if post:
        billing.not_yet_posted(month)
    s, exc = Settings(), Exceptions()
    rates = s.rates(first.year)
    get = lambda k, what, needed=True: find(folder, s.files[k], what, needed)

    visits = office.read_gate_log(get("gate_log", "gate log"), s, exc)
    orders = office.read_orders(get("orders", "orders file"), s, exc)
    accounts, heading = office.read_accounts(get("accounts", "account list"), first.year, first.month, exc)
    if not any(first <= v.when < last for v in visits):
        raise Stop(f"The gate log has nothing in {first:%B %Y}. Is the right gate log in {folder}?")
    readings, info = radio.read_exports(get("radio", "radio file"), s, exc)
    info["utc"] = s.utc
    everything = [t for d in readings.values() for t in d if t.year > 2001]
    if not any(first < t <= last for t in everything):
        raise Stop(f"The radio file has nothing in {first:%B %Y}. Is the right radio file in {folder}?")

    runs = office.build_runs(visits, orders, readings, s, exc, first, last, min(last, max(everything)))
    # Runs that closed before this month were billed then; runs that close later are billed later.
    runs = [r for r in runs if r.off >= first and r.on < last]
    # Start early enough for runs already open on the 1st, and look back a week when last
    # month's files are in the folder, so a sensor already drifting is not seen fresh.
    start = min([first] + [r.on for r in runs])
    if min(everything) < first:
        start = min(start, max(min(everything) - QUARTER, first - dt.timedelta(days=7)))
    stations = {}
    for n in s.stations:
        sm = levels.StationMonth(n, readings[n], runs, visits, s, exc, start + dt.timedelta(seconds=1), last)
        billing.share_water(sm)
        sm.report_gaps(first, last)
        billing.report_no_run(sm, first, last)
        billing.report_dry_runs(sm, first, last)
        stations[n] = sm
    billing.report_small_water(stations, s, exc)
    runs = [r for r in runs if first <= r.off < last]
    for r in runs:
        r.change = ""
        billing.bill(r, s)
        r.name = accounts.get(r.account, (r.name,))[0]
        if r.lateral != s.lateral(r.station):
            r.lateral = s.lateral(r.station)
        if abs(r.hours - r.asked_hours) > s.hours_off / 100 * r.asked_hours:
            exc.add(r.station, r.on, r.off, f"{r.order} ({r.name}) ran {r.hours:g} hours; {r.asked_hours:g} were ordered.",
                    "Went by the gate log (Rules 7.2 and 7.3).", "Front desk: check the ON and OFF against the paper book",
                    True)
        if abs(r.percent) > s.big_diff and r.billed_on != "ESTIMATE":
            exc.add(r.station, r.on, r.off, f"{r.order} ({r.name}) got {r.avg_mi:.0f} miner's inches on average against "
                    f"{r.rate:g} ordered, {r.percent:+.0f}%.",
                    "Billed the water delivered (Rules 7.4).", "Bobby: worth knowing before the grower calls")
    was_posted = billing.hold_posted(runs, month, exc)
    for r in runs:
        r.explanation = billing.explain(r, s) + r.change
    totals = billing.charge_accounts(runs, accounts, rates, exc)
    office.read_register(get("register", "station register", False), s, exc, last)
    radio_notes(info, stations, exc, first, last)

    out.mkdir(parents=True, exist_ok=True)
    book, table = out / f"Deliveries_{month}.xlsx", out / f"Readings_{month}.csv"
    rows = exc.in_month(first, last)
    output.workbook(book, runs, totals, stations, rows, s, first, last, heading)
    output.readings_file(table, stations, first, last)

    print(f"{first:%B %Y}: {len(runs)} runs, {sum(a['af'] for a in totals):,.2f} AF billed, "
          f"${sum(a['charge'] for a in totals):,.2f} in charges.")
    print(f"Wrote {book}\n      {table}")
    urgent = [r for r in rows if r["urgent"]]
    if was_posted:
        print(f"{month} is already posted. Billed numbers are held at what was posted.")
    if urgent:
        print(f"\nLOOK AT THESE BEFORE MAILING ({len(urgent)}, yellow at the top of the Exceptions sheet):")
        for e in urgent:
            print(f"  Station {e['station']}: {e['found']}\n     -> {e['who']}")
    if post:
        path = billing.post(runs, month)
        print(f"\nPosted. {path} now holds the billed numbers for {month}.")
    return runs, totals, stations, rows


def main():
    p = argparse.ArgumentParser(description="Water delivered and what to bill for one month.")
    p.add_argument("--month", required=True, help="like 2026-08")
    p.add_argument("--in", dest="folder", required=True, help="folder with the month's files")
    p.add_argument("--out", required=True, help="folder for the workbook and the readings file")
    p.add_argument("--post", action="store_true", help="lock the billed numbers, after the statements are mailed")
    a = p.parse_args()
    try:
        run_month(a.month, Path(a.folder), Path(a.out), a.post)
    except Stop as e:
        sys.exit(f"STOPPED. {e}")
    except Exception:
        note = Path(a.out) / "program_error.txt"
        note.parent.mkdir(parents=True, exist_ok=True)
        note.write_text(traceback.format_exc(), encoding="utf-8")
        sys.exit(f"STOPPED. Something in the files is in a shape the program has not met. Send {note} to IT, "
                 "with the input folder.")


if __name__ == "__main__":
    main()
