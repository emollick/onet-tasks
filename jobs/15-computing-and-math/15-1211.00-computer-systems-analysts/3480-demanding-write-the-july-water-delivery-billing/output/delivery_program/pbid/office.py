"""Read the gate log, the orders and the account list, and build the runs."""
import csv
import datetime as dt
import re

import openpyxl

from .common import SETTINGS, Stop, hm, parse_when, read_csv

DAY = dt.timedelta(days=1)


class Visit:
    """One line of the gate log."""
    def __init__(self, **k):
        self.__dict__.update(k)


class Run:
    """One delivery. spells = [(opened, closed), ...]; nearly always just one."""
    def __init__(self, order, spells):
        self.__dict__.update(order)
        self.spells = spells
        self.notes = []

    on = property(lambda s: s.spells[0][0])
    off = property(lambda s: s.spells[-1][1])
    hours = property(lambda s: sum((b - a).total_seconds() for a, b in s.spells) / 3600)


def open_book(path):
    try:
        return openpyxl.load_workbook(path, data_only=True)
    except PermissionError:
        raise Stop(f"{path.name} is open in Excel. Close it and run again.")
    except Exception as e:
        raise Stop(f"Cannot open {path.name} as an Excel file ({e}).")


def table(ws, must_have):
    """Rows under the heading row that holds all of must_have, as dicts with lower-case keys."""
    rows = list(ws.iter_rows(values_only=True))
    for i, r in enumerate(rows):
        heads = [str(c).strip().lower() if c is not None else "" for c in r]
        if all(any(h.startswith(m) for h in heads) for m in must_have):
            return [(i + 2 + k, dict(zip(heads, row))) for k, row in enumerate(rows[i + 1:])
                    if any(c not in (None, "") for c in row)]
    return None


def pick(row, start):
    for k, v in row.items():
        if k.startswith(start):
            return v
    return None


def read_time(value, where):
    """0600, 600, 6:00, 06:00, an Excel time, or a number. Returns hours and minutes as a timedelta."""
    if isinstance(value, dt.datetime):
        value = value.time()
    if isinstance(value, dt.time):
        return dt.timedelta(hours=value.hour, minutes=value.minute)
    if isinstance(value, float):
        if 0 < value < 1:
            return dt.timedelta(minutes=round(value * 1440))
        value = int(value)
    text = re.sub(r"[^\d]", "", ":".join(str(value).split(":")[:2]))
    if text and len(text) <= 4:
        h, m = int(text.zfill(4)[:2]), int(text.zfill(4)[2:])
        if h <= 24 and m < 60:
            return dt.timedelta(hours=h, minutes=m)
    raise Stop(f"{where}: cannot read the time '{value}'. Fix it in the gate log and run again.")


def read_gate_log(paths, settings, exc):
    visits, seen = [], set()
    for path in paths:
        found = False
        for ws in open_book(path):
            t = table(ws, ("date", "time", "sta", "event"))
            if t is None:
                continue
            found = True
            for n, r in t:
                where = f"{path.name}, row {n}"
                day, sta = pick(r, "date"), pick(r, "sta")
                if day in (None, "") or sta in (None, ""):
                    continue
                day = day if isinstance(day, dt.datetime) else (
                    dt.datetime.combine(day, dt.time()) if isinstance(day, dt.date) else parse_when(day, where))
                digits = re.search(r"\d+", str(sta))
                number = int(digits[0]) if digits else None
                if number not in settings.stations:
                    raise Stop(f"{where}: station '{sta}' is not one of ours. Fix it and run again.")
                gauge = pick(r, "staff")
                try:
                    gauge = None if gauge in (None, "") else float(gauge)
                except ValueError:
                    raise Stop(f"{where}: cannot read the gauge reading '{gauge}'.")
                v = Visit(when=day.replace(hour=0, minute=0, second=0) + read_time(pick(r, "time"), where),
                          station=number, event=str(pick(r, "event") or "").strip().upper(),
                          order=str(pick(r, "wo") or "").strip(), gauge=gauge, by=pick(r, "by") or "",
                          remark=str(pick(r, "remarks") or "").strip(), row=n, file=path.name, at=None)
                key = (v.when, v.station, v.event, v.order, v.gauge, v.remark)
                if key not in seen:
                    seen.add(key)
                    visits.append(v)
        if not found:
            raise Stop(f"{path.name} has no sheet with the headings Date, Time, Sta, Event. Is it the gate log?")
    for v in visits:
        low = v.remark.lower()
        v.moved = any(w in low for w in settings.moved_words)
        v.meter = None
        if any(w in low for w in settings.meter_words):
            m = re.search(r"(\d+(?:\.\d+)?)\s*cfs", low)
            v.meter = float(m[1]) if m else None
    fixes = {}
    for r in read_csv(SETTINGS / "gate_log_fixes.csv"):
        fixes[(r["work_order"], r["event"].upper())] = (parse_when(r["correct_time"], "gate_log_fixes.csv"), r)
    for v in visits:
        fix = fixes.get((v.order, v.event))
        if fix and fix[0] != v.when:
            exc.add(v.station, min(v.when, fix[0]), max(v.when, fix[0]),
                    f"{v.order} {v.event} is {hm(v.when)} in the gate log.",
                    f"Used {hm(fix[0])} from settings/gate_log_fixes.csv: {fix[1]['reason']} ({fix[1]['asked_by']}).",
                    "Yolanda: for information")
            v.when = fix[0]
    return visits


def read_orders(paths, settings, exc):
    """The last revision of every work order."""
    best = {}
    numbers = {s[-1].lateral.lower(): n for n, s in settings.stations.items()}
    for path in paths:
        with open(path, newline="", encoding="utf-8-sig") as f:
            for n, r in enumerate(csv.DictReader(f), 2):
                r = {(k or "").strip(): (v or "").strip() for k, v in r.items() if isinstance(v, str)}
                where = f"{path.name}, row {n}"
                try:
                    o = dict(order=r["wo_no"], rev=int(r["rev"] or 0), account=int(float(r["acct_no"])),
                             name=r["acct_name"], lateral=r["lateral"], planned=parse_when(r["start"], where),
                             asked_hours=float(r["req_hours"]), rate=float(r["rate_mi"]),
                             state=r["status"].upper(), note=r.get("note", ""))
                except KeyError as e:
                    raise Stop(f"{path.name} has no column {e}. Export the orders again with the usual columns.")
                except ValueError:
                    raise Stop(f"{where}: a number is missing or cannot be read.")
                o["station"] = numbers.get(o["lateral"].lower())
                if o["station"] is None:
                    raise Stop(f"{where}: '{o['lateral']}' is not one of our laterals.")
                if o["order"] not in best or o["rev"] >= best[o["order"]]["rev"]:
                    best[o["order"]] = o
    return best


def read_accounts(paths, year, month, exc):
    """{account: (name, base allotment)}. The allotment column has to be the month's own."""
    name = dt.date(year, month, 1).strftime("%B").lower()
    mine = [p for p in paths if str(year) in p.name] or paths
    accounts, used = {}, None
    for path in mine:
        for ws in open_book(path):
            t = table(ws, ("acct", "name"))
            if not t:
                continue
            heads = [h for h in t[0][1] if "base allotment" in h]
            right = [h for h in heads if name in h]
            plain = [h for h in heads if not any(
                dt.date(2000, k, 1).strftime("%B").lower() in h for k in range(1, 13))]
            column = (right or plain or heads or [None])[0]
            if column is None:
                raise Stop(f"{path.name} has no base allotment column.")
            used = column
            if not right and not plain:
                exc.add("office", None, None,
                        f"The account list has no base allotment for {name.title()}. Its column is headed '{column}'.",
                        "Used that column so there would be a charge to look at. The charges may be wrong.",
                        f"Yolanda: DO NOT MAIL until the list has a '{name.title()} base allotment (AF)' column, then run again",
                        True)
            for n, r in t:
                a = pick(r, "acct")
                if not isinstance(a, (int, float)) and not str(a or "").strip().isdigit():
                    continue
                try:
                    accounts[int(a)] = (str(pick(r, "name")).strip(), float(r[column]))
                except (TypeError, ValueError):
                    raise Stop(f"{path.name}, row {n}: no base allotment for account {a}.")
    if not accounts:
        raise Stop("No accounts found in the account list.")
    return accounts, used


def build_runs(visits, orders, readings, settings, exc, first, last, data_end):
    """Put ON and OFF together for each work order."""
    runs, by_order = [], {}
    for v in visits:
        if v.event in ("ON", "OFF"):
            if not v.order:
                exc.add(v.station, v.when, v.when, f"{v.event} in the gate log with no work order number.",
                        "Left it out.", "Yolanda / front desk: find the number, fix the log, run again", True)
                continue
            by_order.setdefault(v.order, []).append(v)
    for number, vs in by_order.items():
        o = orders.get(number)
        where = vs[0]
        if o is None or o["state"] in ("CANCELLED", "CANCELED"):
            if where.when >= first - DAY:
                exc.add(where.station, vs[0].when, vs[-1].when,
                        f"Gate log has {number} but the order " + ("is not in the orders file." if o is None
                                                                  else "was cancelled."),
                        "Not billed. Its water is counted as water with no run open.",
                        "Yolanda: find whose water it was", True)
            continue
        wrong = [v for v in vs if v.station != o["station"]]
        if wrong:
            exc.add(wrong[0].station, wrong[0].when, wrong[-1].when,
                    f"{number} was ordered for {o['lateral']} but logged at station {wrong[0].station}.",
                    f"Went by the gate log (Rules 7.2) and measured it at station {wrong[0].station}.",
                    "Yolanda / Bobby: which is right?", True)
            o = dict(o, station=vs[0].station, lateral=settings.lateral(vs[0].station))
        runs += pair(number, o, vs, orders, by_order, readings, settings, exc, last, data_end)
    for number, o in orders.items():
        if number not in by_order and o["state"] == "DELIVERED" and first <= o["planned"] < last:
            exc.add(o["station"], o["planned"], o["planned"] + dt.timedelta(hours=o["asked_hours"]),
                    f"{number} ({o['name']}) is marked delivered but the gate log has no ON or OFF for it.",
                    "Not billed: without a gate time there is no run (Rules 7.2).",
                    "Yolanda / front desk: find the times in the paper book, add them to the gate log, run again", True)
    runs.sort(key=lambda r: (r.on, r.station))
    for st in settings.stations:
        mine = sorted((a, b, r) for r in runs if r.station == st for a, b in r.spells)
        for (a1, b1, r1), (a2, b2, r2) in zip(mine, mine[1:]):
            if a2 < b1 and r1 is not r2:
                exc.add(st, a2, b1, f"{r1.order} and {r2.order} are both open in the gate log. Only one account "
                        "is served at a time (Rules 6.1).", "Split the water between them by the minute.",
                        "Yolanda / front desk: fix the time in the gate log and run again", True)
    return runs


def dry_time(readings, station, after, before, settings):
    """First time after 'after' that the logger shows the lateral dry for half an hour."""
    need = 0
    s = settings.station(station, after)
    for t in sorted(readings[station]):
        if t <= after + dt.timedelta(minutes=45) or t > before:
            continue
        r = readings[station][t]
        ha = None if r.raw_a is None or r.qa != 0 else r.raw_a - (0 if r.keyed else s.depth_a)
        need = need + 1 if ha is not None and ha < 0.2 else 0
        if need == 2:
            return t - dt.timedelta(minutes=30)
    return None


def pair(number, o, vs, orders, by_order, readings, settings, exc, last, data_end):
    ons = [v for v in vs if v.event == "ON"]
    offs = [v for v in vs if v.event == "OFF"]
    # A date keyed wrong shows up as OFF before ON. Move whole days only, never the time of day.
    if len(ons) == 1 and len(offs) == 1 and offs[0].when <= ons[0].when:
        on, off = ons[0], offs[0]
        new = off.when
        while new <= on.when:
            new += DAY
        hours = (new - on.when).total_seconds() / 3600
        dry = dry_time(readings, on.station, on.when, new + DAY, settings)
        logger = dry is not None and abs((dry - new).total_seconds()) <= 1800
        sure = logger or abs(hours - o["asked_hours"]) <= 1
        exc.add(on.station, on.when, new,
                f"{number} ({o['name']}) closes before it opens in the gate log: ON {hm(on.when)}, OFF {hm(off.when)}. "
                "The date was keyed wrong.",
                f"Used OFF {hm(new)}. That makes {hours:g} hours against {o['asked_hours']:g} ordered"
                + (f", and the logger shows the water stopping about {hm(dry)}." if logger else
                   ". The logger could not confirm it."),
                "Front desk: check the paper book and fix the log" + ("" if sure else ". Yolanda: before mailing"),
                not sure)
        off.when = new
        off.note = "date corrected"
    spells, open_on = [], None
    for v in sorted(ons + offs, key=lambda v: (v.when, v.event == "ON")):
        if v.event == "ON":
            if open_on is None:
                open_on = v
        elif open_on is not None:
            spells.append((open_on.when, v.when))
            open_on = None
        else:
            if spells and v.when > spells[-1][1]:
                continue
            exc.add(v.station, o["planned"], v.when, f"{number} ({o['name']}) has an OFF but no ON in the gate log.",
                    f"Used the ordered start, {hm(o['planned'])}.",
                    "Yolanda: if it opened last month, put last month's gate log and radio file in the folder too and "
                    "run again. Otherwise find the time in the paper book", True)
            if o["planned"] < v.when:
                spells.append((o["planned"], v.when))
    notes = []
    if open_on is not None:
        later = sorted(v.when for q, w in by_order.items() if q != number for v in w
                       if v.station == open_on.station and v.event == "ON" and v.when > open_on.when)
        limit = later[0] if later else data_end
        dry = dry_time(readings, open_on.station, open_on.when, limit, settings)
        if dry is None and not later:
            exc.add(open_on.station, open_on.when, None, f"{number} ({o['name']}) was still open at the end of the month.",
                    "Not billed this month. A run is billed in the month it ends (Rules 8.2).",
                    "Yolanda: keep this month's files in the folder for next month's run")
            return []
        end = dry or limit
        exc.add(open_on.station, open_on.when, end, f"{number} ({o['name']}) has an ON but no OFF in the gate log.",
                f"Used {hm(end)}, " + ("when the logger shows the water stop." if dry else "when the next run opened."),
                "Yolanda / front desk: find the time in the paper book, fix the log, run again", True)
        spells.append((open_on.when, end))
    if not spells:
        return []
    run = Run(o, spells)
    run.visits = vs
    return [run]


def read_register(paths, settings, exc, when):
    """Say so when the engineering register and the program's settings disagree."""
    for path in paths:
        for ws in open_book(path):
            t = table(ws, ("station", "throat"))
            if not t:
                continue
            for _, r in t:
                try:
                    n = int(pick(r, "station"))
                except (TypeError, ValueError):
                    continue
                if n not in settings.stations:
                    continue
                s, off = settings.station(n, when), []
                for label, start, mine, unit in (
                        ("throat", "throat", s.width, " ft"),
                        ("Ha sensor", "ha sensor", s.depth_a, " ft below crest"),
                        ("Hb sensor", "hb sensor", s.depth_b if s.has_hb else None, " ft below crest")):
                    v = pick(r, start)
                    if isinstance(v, (int, float)) and mine is not None and abs(v - mine) > 0.004:
                        off.append(f"{label} {v:g}, program {mine:g}{unit}")
                if off:
                    exc.add(n, None, None, f"The station register ({path.name}) does not match the program: "
                            + "; ".join(off) + ".",
                            "Used the program's figures. The reason is in settings/stations.csv.",
                            "Karen: bring the register up to date, or tell Laura the program is wrong")
