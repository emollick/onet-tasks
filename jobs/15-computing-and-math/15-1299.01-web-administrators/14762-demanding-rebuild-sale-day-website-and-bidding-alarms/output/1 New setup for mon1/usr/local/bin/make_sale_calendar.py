#!/usr/bin/env python3
"""Turn the sale calendar (sales.csv) into numbers Prometheus can use.

  make_sale_calendar.py            read sales.csv and write the calendar for mon1
  make_sale_calendar.py --check    read it, say what is wrong or list the sales, write nothing

Runs from cron every ten minutes, so normally you only edit
/etc/prometheus/calendar/sales.csv and wait. One line per sale:

  barn,type,start_local,close_local,timezone,hours,what
  hatcreek,ring,2026-10-29 08:30,,America/Denver,11,Feature calf sale
  hatcreek,timed,2026-11-20 08:00,2026-11-23 20:00,America/Denver,,Bred heifers

Times are the BARN'S OWN local time. Daylight saving is worked out here.
If there is a mistake anywhere the old calendar is left alone, and an email goes out.
Needs nothing but Python 3.9 or newer.
"""
import argparse
import csv
import os
import sys
import tempfile
from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

BARNS = {
    "aspinwall", "bigsioux", "boyerbend", "buffaloridge", "crossk", "danishhills",
    "elkhornfork", "grandriver", "hatcreek", "soldiervalley", "threerivers", "westfork",
}
ZONES = {"America/Chicago", "America/Denver"}
CENTRAL = ZoneInfo("America/Chicago")
CSV = "/etc/prometheus/calendar/sales.csv"
OUTDIR = "/var/lib/node_exporter/textfile"
COLUMNS = ["barn", "type", "start_local", "close_local", "timezone", "hours", "what"]


def local(text, zone):
    t = datetime.strptime(text.strip(), "%Y-%m-%d %H:%M")
    return t.replace(tzinfo=ZoneInfo(zone))


def report_due(day):
    """Noon Central on the next business day, Monday to Friday (agreement 1.4, 5.5)."""
    day += timedelta(days=1)
    while day.weekday() > 4:
        day += timedelta(days=1)
    return datetime.combine(day, time(12, 0), tzinfo=CENTRAL)


def read(path):
    sales, problems, seen = [], [], set()
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        if reader.fieldnames != COLUMNS:
            return [], [f"first line must be: {','.join(COLUMNS)}"]
        for row in reader:
            n = reader.line_num
            try:
                barn, kind, zone = row["barn"].strip(), row["type"].strip(), row["timezone"].strip()
                if not barn or barn.startswith("#"):
                    continue
                if barn not in BARNS:
                    raise ValueError(f"no barn called {barn!r}")
                if zone not in ZONES:
                    raise ValueError("timezone must be America/Chicago or America/Denver")
                start = local(row["start_local"], zone)
                if kind == "ring":
                    hours = float(row["hours"])
                    if not 0 < hours <= 16:
                        raise ValueError("hours must be between 1 and 16")
                    watch_from = start.timestamp() - 3600          # agreement 1.3
                    watch_until = start.timestamp() + hours * 3600
                    due = report_due(start.date())
                elif kind == "timed":
                    close = local(row["close_local"], zone)
                    if close <= start:
                        raise ValueError("close_local is not after start_local")
                    watch_from = start.timestamp()
                    watch_until = close.timestamp() + 1800         # soft close
                    due = None                                     # 5.5 is ring sales only
                else:
                    raise ValueError("type must be ring or timed")
                name = start.strftime("%Y-%m-%d")
                if (barn, name) in seen:
                    name = start.strftime("%Y-%m-%d_%H%M")
                if (barn, name) in seen:
                    raise ValueError("this sale is in the file twice")
                seen.add((barn, name))
                sales.append((barn, name, kind, int(watch_from), int(watch_until), due, start, row["what"] or ""))
            except (ValueError, KeyError, AttributeError, TypeError) as e:
                problems.append(f"line {n}: {e}")
    if not sales and not problems:
        problems.append("there are no sales in the file")
    return sales, problems


def write(path, text):
    fd, tmp = tempfile.mkstemp(dir=os.path.dirname(path), prefix=".calendar")
    with os.fdopen(fd, "w") as f:
        f.write(text)
    os.chmod(tmp, 0o644)
    os.replace(tmp, path)


def render(sales):
    out = []
    for metric, text, pick in (
        ("srss_sale_watch_from_seconds", "When Sale Time begins (agreement 1.3).", 3),
        ("srss_sale_watch_until_seconds", "When to stop expecting a sale that never opened.", 4),
    ):
        out += [f"# HELP {metric} {text}", f"# TYPE {metric} gauge"]
        out += [f'{metric}{{barn="{s[0]}",sale="{s[1]}",type="{s[2]}"}} {s[pick]}' for s in sales]
    metric = "srss_report_due_timestamp_seconds"
    out += [f"# HELP {metric} Market report due, noon Central next business day (agreement 5.5).", f"# TYPE {metric} gauge"]
    out += [f'{metric}{{barn="{s[0]}",sale="{s[1]}",type="{s[2]}"}} {int(s[5].timestamp())}' for s in sales if s[5]]
    return "\n".join(out) + "\n"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--csv", default=CSV)
    ap.add_argument("--outdir", default=OUTDIR)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--quiet", action="store_true")
    a = ap.parse_args()
    try:
        sales, problems = read(a.csv)
    except OSError as e:
        sales, problems = [], [str(e)]
    if not a.check:
        write(os.path.join(a.outdir, "srss_calendar_status.prom"),
              "# HELP srss_calendar_problem 1 if sales.csv could not be used.\n"
              "# TYPE srss_calendar_problem gauge\n"
              f"srss_calendar_problem {1 if problems else 0}\n")
    if problems:
        print("sales.csv was NOT used. The calendar from before is still in force.", *problems, sep="\n  ", file=sys.stderr)
        return 1
    if not a.check:
        write(os.path.join(a.outdir, "srss_calendar.prom"), render(sales))
    if not a.quiet:
        for s in sorted(sales, key=lambda s: s[3]):
            c = datetime.fromtimestamp(s[3], CENTRAL)
            print(f"{s[0]:14}{s[2]:6} starts {s[6]:%a %b %d %I:%M %p} {s[6].tzname()}   watched from {c:%a %I:%M %p} {c.tzname()}   {s[7]}")
        print(f"{len(sales)} sales")
    return 0


if __name__ == "__main__":
    sys.exit(main())
