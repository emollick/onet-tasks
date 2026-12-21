#!/usr/bin/env python3
"""
Acceptance test for the CrewDesk HOS rules engine, against FS-CREW-014 rev F.

It runs the engine from the command line the way the scheduler does, with the
config file you intend to put in production, and compares what comes out with
answers worked out from the specification.  It uses none of the engine's own
code and only the Python standard library (3.9 or later).  It never writes to
the engine, config, feed, roster or counters files you point it at.

1. THE TEST TO RUN ON EVERY BUILD (about 10 seconds)

     python test_hos_engine.py --engine hos_engine_NEW.py --config hos_config_prod.json
            --previous hos_engine_742.py

   --config    use the file that will go in, not a UAT one.  The settings are
               part of what is being tested.
   --previous  the build you would back out to.  Adds the back-out test.

2. THE SAME, PLUS A REAL FEED (strongly recommended)

     ... --feed duty_feed.csv --roster crew_roster.csv

   Works out every tour in the feed separately and lists each one where the
   engine disagrees, in differences.csv (--diff-out to rename it).

3. CHECK A RESULTS FILE THE LIVE BATCH HAS ALREADY WRITTEN

     python test_hos_engine.py --results results.csv --feed duty_feed.csv
            --roster crew_roster.csv --latest

   --latest looks only at each employee's last tour, which is what the call
   board is using now.  EARLY means the board frees him too soon.  NOT HELD
   means he should be on HOLD and a time is showing.  MISSING means his tour
   never reached the results file.  DUTY TIME means the availability is right
   but the hours are not; those are only in the file, not on the screen.

4. WORK OUT THE MONTH COUNTERS FROM THE FEED

     python test_hos_engine.py --feed duty_feed.csv --roster crew_roster.csv
            --counters-out corrected.csv --before "2026-12-09 00:00"

   Written in hours, which both 7.4.2 and HF3 can read.  Only months that
   begin inside the feed are written.  Tours on HOLD are left out and listed.
   --before leaves out tours released at or after that time by their own clock.
   Give the engine the same time as --since on its first run with the new file
   and every tour is counted once.  Without it, Eastern tours released just
   after midnight would be counted twice.

5. CHECK THE LIVE MONTH COUNTERS AGAINST THE FEED

     python test_hos_engine.py --feed duty_feed.csv --roster crew_roster.csv
            --counters counters.csv

READING THE ANSWER
   PASS        matches the specification
   FAIL known  wrong, and HF3 gets it wrong too, as shipped or with our
               settings.  The number (D1, D2 ...) is the row on the
               "HF3 defects" sheet of the workbook.  If HF4 is said to fix
               it, it should now say PASS.
   FAIL NEW    wrong, and not on that list.  Stop and look.
   Exit code   0 all passed, 1 known failures only or differences in a real
               feed (read the list), 2 something new, 3 could not be run.

ADDING A CASE: copy one in cases() below.  Work the expected answer out by hand
from the specification, never from the engine.
"""
import argparse
import csv
import json
import os
import subprocess
import sys
import tempfile
from collections import defaultdict
from datetime import datetime, timedelta

FMT = "%Y-%m-%d %H:%M"
H = 60
BASE_REST, DUTY_LIMIT, MONTH_CAP = 10 * H, 12 * H, 276 * H
ON_DUTY, LIMBO = ("TRN", "YRD", "DHT"), ("WTG", "DHR")
CENTRAL, EASTERN = -6 * H, -5 * H

# FS-CREW-014 section 11: standard-time offset from UTC in minutes, designated
TERMINALS = {
    "BLU": (CENTRAL, True), "GAL": (CENTRAL, True), "CHM": (CENTRAL, True),
    "MKE": (CENTRAL, True), "KEW": (CENTRAL, False), "PTG": (CENTRAL, False),
    "JOL": (CENTRAL, False), "MDT": (CENTRAL, False),
    "TOL": (EASTERN, True), "BUF": (EASTERN, True), "FTW": (EASTERN, True),
    "WAU": (EASTERN, False), "GSH": (EASTERN, False), "ERI": (EASTERN, False)}
TZ_NAMES = {"America/Chicago": CENTRAL, "America/New_York": EASTERN,
            "America/Indiana/Indianapolis": EASTERN}
FEED_COLS = ["rec_id", "emp_id", "tour_id", "seq", "act", "start_local",
             "start_ind", "start_term", "end_local", "end_ind", "end_term",
             "job_symbol", "init_by", "emerg"]
# section 10
PUBLISHED = ["tour_id", "emp_id", "report_local", "report_term",
             "release_local", "release_term", "tod_min", "limbo_min", "day_no",
             "rest_req_min", "avail_local", "mtd_min", "status"]


# ==========================================================================
#  Time (section 3)
# ==========================================================================
def parse(s):
    return datetime.strptime(s, FMT)


def mins(a, b):
    return int((b - a).total_seconds() // 60)


def plus(t, m):
    return t + timedelta(minutes=m)


def moment(wall, ind, term):
    """Wall time + D/S indicator + terminal -> UTC (3.1)."""
    if ind not in ("D", "S"):
        raise ValueError("indicator %r is not D or S" % ind)
    return plus(wall, -(TERMINALS[term][0] + (H if ind == "D" else 0)))


def _sunday(year, month, n):
    d = datetime(year, month, 1)
    return d + timedelta(days=(6 - d.weekday()) % 7 + 7 * (n - 1))


def wall_at(utc, term):
    """UTC -> (wall time, D or S) at a terminal.  US rule: second Sunday of
    March 02:00 to first Sunday of November 02:00."""
    off = TERMINALS[term][0]
    begins = plus(_sunday(utc.year, 3, 2), 2 * H - off)
    ends = plus(_sunday(utc.year, 11, 1), 2 * H - (off + H))
    day = begins <= utc < ends
    return plus(utc, off + (H if day else 0)), ("D" if day else "S")


def first_of_next(d):
    return datetime(d.year + d.month // 12, d.month % 12 + 1, 1)


def midnight_utc(wall_midnight, term):
    t = plus(wall_midnight, -TERMINALS[term][0])
    return t if wall_at(t, term)[0] == wall_midnight else plus(t, -H)


# ==========================================================================
#  What the specification says the answer is (sections 4 to 9)
# ==========================================================================
class Tour:
    pass


def drop_resends(rows):
    """9.1: a repeat in every field but rec_id is a resend."""
    seen, keep, dropped = set(), [], []
    for r in rows:
        key = tuple(r[c] for c in FEED_COLS if c != "rec_id")
        (dropped if key in seen else keep).append(r)
        seen.add(key)
    return keep, dropped


def interim_is_off_duty(seg, contacts):
    """5.2: designated terminal, and 4 h in one piece clear of contact."""
    if not TERMINALS[seg["start_term"]][1]:
        return False
    cur, best = seg["s"], 0
    for a, b in contacts:
        if b <= seg["s"] or a >= seg["e"]:
            continue
        best, cur = max(best, mins(cur, max(a, cur))), max(cur, b)
    return max(best, mins(cur, seg["e"])) >= 4 * H


def rest_begins(release, need, contacts, until=None):
    """7.3: each carrier contact before the rest is complete restarts it."""
    begin, hits = release, 0
    for a, b in contacts:
        if until is not None and a >= until:
            break
        if b > begin and a < plus(begin, need):
            begin, hits = b, hits + 1
    return begin, hits


def work_out(rows, home):
    """rows: feed rows.  home: {emp_id: home terminal}.
    Returns ({(emp, tour): Tour}, {(emp, 'YYYY-MM'): minutes}, resends)."""
    rows, resends = drop_resends(rows)
    groups, contacts = defaultdict(list), defaultdict(list)
    for r in rows:
        r = dict(r)
        r["s"] = moment(parse(r["start_local"]), r["start_ind"], r["start_term"])
        r["e"] = moment(parse(r["end_local"]), r["end_ind"], r["end_term"])
        if r["act"] == "CNT":
            if r["init_by"] == "C" and r["emerg"] != "Y":
                contacts[r["emp_id"]].append((r["s"], r["e"]))
        else:
            groups[(r["emp_id"], r["tour_id"])].append(r)
    for c in contacts.values():
        c.sort()
    by_emp = defaultdict(list)
    for (emp, tid), segs in groups.items():
        segs.sort(key=lambda r: (int(r["seq"]), r["rec_id"]))
        t = Tour()
        t.emp, t.tid, t.segs = emp, tid, segs
        t.start, t.end = segs[0]["s"], segs[-1]["e"]
        t.report_term, t.release_term = segs[0]["start_term"], segs[-1]["end_term"]
        t.report, t.release = parse(segs[0]["start_local"]), parse(segs[-1]["end_local"])
        t.covered = any(r["act"] in ON_DUTY for r in segs)
        t.bad = (any(r["e"] <= r["s"] for r in segs)
                 or any(b["s"] < a["e"] for a, b in zip(segs, segs[1:])))
        by_emp[emp].append(t)

    tours, month = {}, defaultdict(int)
    for emp, lst in by_emp.items():
        lst.sort(key=lambda t: t.start)
        con = contacts.get(emp, [])
        count, last_day, hold, long_until = 0, None, False, None
        for i, t in enumerate(lst):
            t.next = lst[i + 1] if i + 1 < len(lst) else None
            hold = hold or t.bad                                       # 9.2
            t.hold = hold
            t.tod = t.limbo = t.other = 0
            t.interim_broken = False
            counted = []
            for s in t.segs:
                m = mins(s["s"], s["e"])
                if s["act"] in LIMBO:
                    t.limbo += m
                elif s["act"] == "OTH" and not t.covered:
                    t.other += m                                       # 5.3
                elif s["act"] == "INT":
                    if interim_is_off_duty(s, con):
                        continue
                    t.interim_broken |= (TERMINALS[s["start_term"]][1]
                                         and m >= 4 * H)
                    t.tod += m
                else:
                    t.tod += m
                counted.append(s)
            if t.covered:                                              # 7.4
                d = t.report.date()
                gap = (d - last_day).days if last_day else 99
                count = 1 if gap > 1 else count + (gap == 1)
                last_day = d
            t.day_no = count
            t.need = BASE_REST + max(0, t.tod + t.limbo - DUTY_LIMIT)  # 7.1 7.2
            t.long = 0
            if t.covered and count >= 6 and t.release_term == home[emp]:
                t.long = 72 * H if count >= 7 else 48 * H
            t.rest_req = max(t.need, t.long)

            def available(until):
                begin, hits = rest_begins(t.end, t.need, con, until)
                a = max(plus(begin, t.need), plus(t.end, t.long))
                # 7.5: rules class or paperwork in the middle of a 48 or 72
                # does not finish it early
                if not t.covered and long_until:
                    a = max(a, long_until)
                return a, hits
            t.avail, t.contacts = available(None)
            # as it stood when the employee next reported
            t.avail_then = available(t.next.start if t.next else None)[0]
            if t.covered:
                long_until = plus(t.end, t.long) if t.long else None
            t.month = wall_at(t.end, t.report_term)[0].strftime("%Y-%m")
            if not t.bad:
                for s in counted:                                      # 8.1 8.2
                    a = s["s"]
                    while a < s["e"]:
                        w = wall_at(a, t.report_term)[0]
                        b = min(s["e"], midnight_utc(first_of_next(w), t.report_term))
                        month[(emp, w.strftime("%Y-%m"))] += mins(a, b)
                        a = b
            tours[(emp, t.tid)] = t
    return tours, month, resends


# ==========================================================================
#  Running the engine
# ==========================================================================
def read_csv(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_csv(path, cols, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, cols)
        w.writeheader()
        w.writerows(rows)


def read_counters(path):
    """Either format, told apart by the heading.  Minutes."""
    if not os.path.exists(path):
        return {}
    with open(path, newline="", encoding="utf-8") as f:
        rd = csv.reader(f)
        unit = 60 if "mtd_hours" in (next(rd, None) or []) else 1
        return {(r[0], r[1]): int(round(float(r[2]) * unit)) for r in rd if r}


class Run:
    """One batch in a scratch folder."""
    def __init__(self, engine, config, feed, roster, work, since=None):
        out = os.path.join(work, "results.csv")
        if os.path.exists(out):
            os.remove(out)
        cmd = [sys.executable, "-B", os.path.abspath(engine),
               "--config", os.path.abspath(config), "--roster", roster,
               "--events", feed, "--counters", os.path.join(work, "counters.csv"),
               "--out", out]
        if since:
            cmd += ["--since", since]
        try:
            p = subprocess.run(cmd, capture_output=True, text=True, timeout=300,
                               cwd=work)
            self.rc, self.log = p.returncode, p.stderr
        except subprocess.TimeoutExpired:
            self.rc, self.log = -1, "no answer in 300 seconds"
        self.rows = read_csv(out) if self.rc == 0 and os.path.exists(out) else []
        self.counters = read_counters(os.path.join(work, "counters.csv"))

    def why(self):
        lines = [x for x in self.log.strip().splitlines() if x.strip()]
        return "batch stopped (code %s): %s" % (self.rc, lines[-1] if lines else "")


# ==========================================================================
#  Fixed cases.  Expected answers are worked by hand from the specification.
# ==========================================================================
def seg(act, start, end):
    """seg("TRN", "11-10 06:00 S BLU", "11-10 14:00 S GAL").  Year 2026 unless
    the date carries one.  D or S is the indicator in the feed."""
    def side(x):
        d, t, ind, term = x.split()
        return ("%s %s" % (d if len(d) == 10 else "2026-" + d, t), ind, term)
    a, b = side(start), side(end)
    return {"act": act, "start_local": a[0], "start_ind": a[1], "start_term": a[2],
            "end_local": b[0], "end_ind": b[1], "end_term": b[2],
            "job_symbol": "TEST", "init_by": "", "emerg": ""}


def call(start, end, by="C", emerg="N"):
    r = seg("CNT", start, end)
    r.update(job_symbol="", init_by=by, emerg=emerg)
    return r


def yard(day, start="08:00", end="16:00", term="BLU", ind="S"):
    return [seg("YRD", "%s %s %s %s" % (day, start, ind, term),
                "%s %s %s %s" % (day, end, ind, term))]


class Case:
    """tours     list of tours, each a list of seg()
       calls     list of call()
       expect    for the LAST tour: column -> value.  'avail' is
                 "YYYY-MM-DD HH:MM" at the release terminal
       month     {'YYYY-MM': minutes} expected in the counters afterwards
       known     the HF3 defect that makes it fail, '' if HF3 passes"""
    def __init__(self, cid, clause, what, tours, expect=None, calls=(), home="BLU",
                 month=None, known="", start_counter=None, special=None, ticket=""):
        self.__dict__.update(locals())
        del self.__dict__["self"]

    def rows(self):
        out, n = [], 0
        for i, t in enumerate(self.tours):
            k = 0
            for s in t:
                r = dict(s)
                n += 1
                k += 1
                r.setdefault("seq", str(k))
                r.update(rec_id="9%07d" % n, emp_id="E900001", tour_id="T9%07d" % (i + 1))
                out.append(r)
        for c in self.calls:
            n += 1
            out.append(dict(c, rec_id="9%07d" % n, emp_id="E900001", tour_id="", seq=""))
        return out


def cases():
    C = []

    def add(*a, **k):
        C.append(Case(*a, **k))

    # ---- worked examples, section 12 -------------------------------------
    add("A", "12", "Worked example A: yard 07:00 to 15:30",
        [yard("11-10", "07:00", "15:30")],
        {"tod_min": 510, "limbo_min": 0, "rest_req_min": 600, "status": "OK",
         "avail": "2026-11-11 01:30"})
    add("B", "12", "Worked example B: 10:30 duty, 3:30 limbo",
        [[seg("TRN", "11-10 06:00 S GAL", "11-10 16:30 S KEW"),
          seg("WTG", "11-10 16:30 S KEW", "11-10 17:20 S KEW"),
          seg("DHR", "11-10 17:20 S KEW", "11-10 20:00 S BLU")]],
        {"tod_min": 630, "limbo_min": 210, "rest_req_min": 720,
         "avail": "2026-11-11 08:00"}, ticket="CMS-4402")
    add("C", "12", "Worked example C: Blue Island to Toledo",
        [[seg("TRN", "11-10 08:00 S BLU", "11-10 18:30 S TOL")]],
        {"tod_min": 570, "avail": "2026-11-11 04:30"}, ticket="CMS-4471")
    add("D", "12", "Worked example D: interim 4:20 at Champaign",
        [[seg("TRN", "11-10 05:30 S BLU", "11-10 09:30 S CHM"),
          seg("INT", "11-10 09:30 S CHM", "11-10 13:50 S CHM"),
          seg("TRN", "11-10 13:50 S CHM", "11-10 18:00 S BLU")]],
        {"tod_min": 490, "avail": "2026-11-11 04:00"}, ticket="CMS-4388")

    # ---- time, section 3 --------------------------------------------------
    add("T1", "3.2", "Tour runs over the November change",
        [[seg("TRN", "10-31 22:00 D BLU", "11-01 08:00 S GAL")]],
        {"tod_min": 660, "avail": "2026-11-01 18:00"}, ticket="CMS-4471")
    add("T2", "3.2", "Rest runs over the November change",
        [yard("10-31", "13:00", "21:30", ind="D")],
        {"tod_min": 510, "avail": "2026-11-01 06:30"}, ticket="CMS-4471")
    add("T3", "3.2", "Westbound over the time line, 12:16 on duty",
        [[seg("TRN", "11-10 13:10 S FTW", "11-11 00:26 S BLU")]],
        {"tod_min": 736, "status": "EXCESS", "rest_req_min": 616,
         "avail": "2026-11-11 10:42"}, ticket="CMS-4471")
    add("T4", "3.1", "Released 01:30 S, the second 01:30 that night",
        [[seg("TRN", "10-31 20:00 D BLU", "11-01 01:30 S GAL")]],
        {"tod_min": 390, "avail": "2026-11-01 11:30"}, ticket="CMS-4471", known="D9")
    add("T5", "3.1", "Starts 01:40 S in the repeated hour",
        [[seg("TRN", "11-01 01:40 S BLU", "11-01 09:40 S GAL")]],
        {"tod_min": 480, "avail": "2026-11-01 19:40"}, ticket="CMS-4471", known="D9")
    add("T6", "3.1", "Segment 01:50 D to 01:10 S is 20 minutes, not backwards",
        [[seg("TRN", "10-31 20:00 D BLU", "11-01 01:50 D GAL"),
          seg("DHR", "11-01 01:50 D GAL", "11-01 01:10 S GAL")]],
        {"tod_min": 350, "limbo_min": 20, "avail": "2026-11-01 11:10"},
        ticket="CMS-4471", known="D9")
    add("T7", "3.2", "Tour runs over the March change",
        [[seg("TRN", "2027-03-13 22:00 S BLU", "2027-03-14 08:00 D GAL")]],
        {"tod_min": 540, "avail": "2027-03-14 18:00"}, ticket="CMS-4471")
    add("T8", "3.2", "Short westbound hop, wall clock does not move forward",
        [[seg("DHT", "11-10 08:30 S FTW", "11-10 08:20 S CHM"),
          seg("TRN", "11-10 08:20 S CHM", "11-10 15:00 S BLU")]],
        {"tod_min": 450, "avail": "2026-11-11 01:00"}, ticket="CMS-4471")
    add("P1", "3.3", "Published to the minute, :07 past",
        [yard("11-10", "07:00", "15:07")],
        {"avail": "2026-11-11 01:07"}, known="D2")
    add("P2", "3.3", "Published to the minute, :08 past",
        [yard("11-10", "07:00", "15:08")],
        {"avail": "2026-11-11 01:08"}, known="D2")

    # ---- interims, 5.2 ----------------------------------------------------
    def interim(hhmm, term):
        return [[seg("TRN", "11-10 05:00 S BLU", "11-10 09:00 S " + term),
                 seg("INT", "11-10 09:00 S " + term, "11-10 %s S %s" % (hhmm, term)),
                 seg("TRN", "11-10 %s S %s" % (hhmm, term), "11-10 19:00 S BLU")]]
    add("I1", "5.2", "Interim 3:59 at a designated terminal counts",
        interim("12:59", "CHM"), {"tod_min": 840, "rest_req_min": 720,
                                  "avail": "2026-11-11 07:00"}, ticket="CMS-4388")
    add("I2", "5.2", "Interim 4:00 at a designated terminal does not",
        interim("13:00", "CHM"), {"tod_min": 600, "avail": "2026-11-11 05:00"},
        ticket="CMS-4388", month={"2026-11": 600})
    add("I3", "5.2", "Interim 5:00, not a designated terminal, counts",
        interim("14:00", "KEW"), {"tod_min": 840, "rest_req_min": 720,
                                  "avail": "2026-11-11 07:00"},
        ticket="CMS-4388", month={"2026-11": 840})
    add("I4", "5.2", "Interim 5:00, our call leaves no clear 4 hours: all counts",
        interim("14:00", "CHM"), {"tod_min": 840, "rest_req_min": 720,
                                  "avail": "2026-11-11 07:00"},
        calls=[call("11-10 11:30 S CHM", "11-10 11:35 S CHM")],
        ticket="CMS-4388", known="D8", month={"2026-11": 840})
    add("I5", "5.2", "Interim 5:00, our call leaves 4:25 clear: does not count",
        interim("14:00", "CHM"), {"tod_min": 540, "avail": "2026-11-11 05:00"},
        calls=[call("11-10 09:30 S CHM", "11-10 09:35 S CHM")], ticket="CMS-4388")
    add("I6", "5.2", "Interim 5:00, employee rings us: does not count",
        interim("14:00", "CHM"), {"tod_min": 540, "avail": "2026-11-11 05:00"},
        calls=[call("11-10 11:30 S CHM", "11-10 11:35 S CHM", by="E")],
        ticket="CMS-4388")

    # ---- rest, 7.1 and 7.2 ------------------------------------------------
    def limbo(duty_end, release):
        return [seg("TRN", "11-10 04:00 S BLU", "11-10 %s S KEW" % duty_end),
                seg("DHR", "11-10 %s S KEW" % duty_end, "11-10 %s S BLU" % release)]
    add("R1", "7.2", "Total exactly 12:00, no extra rest", [limbo("14:00", "16:00")],
        {"rest_req_min": 600, "avail": "2026-11-11 02:00"}, ticket="CMS-4402")
    add("R2", "7.2", "Total 12:01, one minute extra", [limbo("14:00", "16:01")],
        {"rest_req_min": 601, "avail": "2026-11-11 02:02"}, ticket="CMS-4402")
    add("R3", "5.3", "Rules class only: no duty time, 10 hours off, month counts",
        [[seg("OTH", "11-10 08:00 S BLU", "11-10 16:00 S BLU")]],
        {"tod_min": 0, "rest_req_min": 600, "avail": "2026-11-11 02:00"},
        month={"2026-11": 480})

    # ---- contacts, 7.3 ----------------------------------------------------
    y = [yard("11-10", "07:00", "16:00")]
    add("K1", "7.3", "Our call 3 hours into a 10-hour rest", y,
        {"avail": "2026-11-11 05:05"},
        calls=[call("11-10 19:00 S BLU", "11-10 19:05 S BLU")], ticket="CMS-4415")
    add("K2", "7.3", "Two calls, the second only inside the restarted rest", y,
        {"avail": "2026-11-11 13:04"},
        calls=[call("11-10 23:00 S BLU", "11-10 23:05 S BLU"),
               call("11-11 03:00 S BLU", "11-11 03:04 S BLU")], ticket="CMS-4415")
    add("K3", "7.3", "Employee rings us", y, {"avail": "2026-11-11 02:00"},
        calls=[call("11-10 19:00 S BLU", "11-10 19:05 S BLU", by="E")], ticket="CMS-4415")
    add("K4", "7.3", "Emergency call", y, {"avail": "2026-11-11 02:00"},
        calls=[call("11-10 19:00 S BLU", "11-10 19:05 S BLU", emerg="Y")],
        ticket="CMS-4415")
    add("K5", "7.3", "Our call at the minute the rest is complete", y,
        {"avail": "2026-11-11 02:00"},
        calls=[call("11-11 02:00 S BLU", "11-11 02:05 S BLU")], ticket="CMS-4415")
    long_day = [limbo("15:00", "18:00")]          # 14:00 total, 12:00 rest
    add("K6", "7.3", "12-hour rest, our call 2 hours in: all 12 start again",
        long_day, {"rest_req_min": 720, "avail": "2026-11-11 08:05"},
        calls=[call("11-10 20:00 S BLU", "11-10 20:05 S BLU")],
        ticket="CMS-4415", known="D7")
    add("K7", "7.3", "12-hour rest, our call 11 hours in", long_day,
        {"rest_req_min": 720, "avail": "2026-11-11 17:05"},
        calls=[call("11-11 05:00 S BLU", "11-11 05:05 S BLU")],
        ticket="CMS-4415", known="D7")
    add("K8", "7.3", "Two of our calls overlap, the later one ends last", y,
        {"avail": "2026-11-11 05:20"},
        calls=[call("11-10 19:00 S BLU", "11-10 19:10 S BLU"),
               call("11-10 19:05 S BLU", "11-10 19:20 S BLU")],
        ticket="CMS-4415", known="D12")

    # ---- consecutive days, 7.4 --------------------------------------------
    def days(ds, start="08:00", end="16:00", last_end_term="BLU"):
        ts = [yard(d, start, end) for d in ds]
        if last_end_term != "BLU":
            a = "%s %s S BLU" % (ds[-1], start)
            ts[-1] = [seg("TRN", a, "%s %s S %s" % (ds[-1], end, last_end_term))]
        return ts
    six = ["11-%02d" % d for d in range(9, 15)]
    add("S1", "7.4", "Sixth day, day shift, home", days(six),
        {"day_no": 6, "rest_req_min": 2880, "avail": "2026-11-16 16:00"},
        ticket="CMS-4430")
    add("S2", "7.4", "Sixth day, first start 19:00 and the rest at 15:00",
        [yard("11-09", "19:00", "23:00")] + days(six[1:], "15:00", "23:00"),
        {"day_no": 6, "rest_req_min": 2880, "avail": "2026-11-16 23:00"},
        ticket="CMS-4430", known="D1")
    add("S3", "7.4", "Sixth day, start times drift over 18:00 Central",
        days(six[:3]) + days(six[3:], "19:00", "23:30"),
        {"day_no": 6, "rest_req_min": 2880, "avail": "2026-11-16 23:30"},
        ticket="CMS-4430", known="D1")
    add("S4", "7.4", "A day off sets the count back, evening start before it",
        [yard("11-09", "19:00", "23:00")]
        + days(["11-11", "11-12", "11-13", "11-14", "11-15"]),
        {"day_no": 5, "rest_req_min": 600, "avail": "2026-11-16 02:00"},
        ticket="CMS-4430", known="D1")
    add("S5", "7.4", "Sixth day, released away: 10 hours", days(six, last_end_term="GAL"),
        {"day_no": 6, "rest_req_min": 600, "avail": "2026-11-15 02:00"},
        ticket="CMS-4430")
    seventh = (days(six, last_end_term="GAL")
               + [[seg("TRN", "11-15 08:00 S GAL", "11-15 16:00 S BLU")]])
    add("S6", "7.4", "Seventh day, back home: 72 hours", seventh,
        {"day_no": 7, "rest_req_min": 4320, "avail": "2026-11-18 16:00"},
        ticket="CMS-4430", known="D1")
    add("S7", "7.4", "Two starts on one day are one day",
        days(six[:4]) + [yard("11-13", "00:30", "02:30"), yard("11-13", "13:00", "17:00")],
        {"day_no": 5, "rest_req_min": 600, "avail": "2026-11-14 03:00"})
    add("S8", "7.4", "Our call does not restart the 48 hours", days(six),
        {"rest_req_min": 2880, "avail": "2026-11-16 16:00"},
        calls=[call("11-14 20:00 S BLU", "11-14 20:05 S BLU")])
    add("S9", "7.5", "Rules class during the 48 hours does not end it early",
        days(six) + [[seg("OTH", "11-15 09:00 S BLU", "11-15 11:00 S BLU")]],
        {"avail": "2026-11-16 16:00"}, known="D11")

    # ---- month, section 8 -------------------------------------------------
    add("M1", "8.2", "Tour over midnight on 30 November",
        [[seg("YRD", "11-30 20:00 S BLU", "12-01 05:00 S BLU")]],
        month={"2026-11": 240, "2026-12": 300}, ticket="CMS-4459", known="D10")
    add("M2", "8.2", "Evening tour on 30 November stays in November",
        [yard("11-30", "15:00", "23:00")],
        month={"2026-11": 480, "2026-12": 0}, ticket="CMS-4459", known="D10")
    add("M3", "8.2", "Tour inside the month", [yard("11-10")],
        month={"2026-11": 480}, ticket="CMS-4459")
    add("M4", "8.3", "Month reaches 276:00 exactly: STOP to the first",
        [yard("11-10")], {"status": "STOP", "mtd_min": 16560,
                          "avail": "2026-12-01 00:00"},
        start_counter=268 * H)
    add("M5", "8.3", "Month at 275:59: not stopped", [yard("11-10")],
        {"status": "OK", "mtd_min": 16559, "avail": "2026-11-11 02:00"},
        start_counter=268 * H - 1)
    add("M7", "3.4 8.3", "STOP lifts at midnight where the tour reported",
        [[seg("TRN", "11-30 04:00 S BLU", "11-30 13:00 S TOL")]],
        {"status": "STOP", "avail": "2026-12-01 01:00"},
        start_counter=270 * H, known="D14")
    add("M6", "2", "A second batch does not add the same tour again",
        [yard("11-10"), yard("11-11")], month={"2026-11": 960}, special="second")

    # ---- bad records, section 9 -------------------------------------------
    base = [yard("11-09"), [seg("TRN", "11-10 08:00 S BLU", "11-10 19:00 S KEW"),
                            seg("DHR", "11-10 19:00 S KEW", "11-10 22:00 S BLU")]]
    resend = [base[0], base[1] + [dict(base[1][0], seq="1")]]
    add("X1", "9.1", "Segment sent twice: later copy ignored, tour still worked out",
        resend, {"tod_min": 660, "limbo_min": 180, "day_no": 2, "rest_req_min": 720,
                 "avail": "2026-11-11 10:00"}, month={"2026-11": 1320},
        ticket="CMS-4466", known="D5")
    overlap = [base[0], [base[1][0], dict(base[1][1], start_local="2026-11-10 18:30")]]
    add("X2", "9.2", "Overlap: HOLD, and the earlier tour's time is not left showing",
        overlap, special="hold", ticket="CMS-4466", known="D6")
    backwards = [base[0], [seg("YRD", "11-10 15:00 S BLU", "11-10 07:00 S BLU")]]
    add("X3", "9.2", "Segment ends before it starts: HOLD", backwards, special="hold",
        ticket="CMS-4466", known="D6")
    add("X4", "9.2", "HOLD stays on through a later good tour",
        overlap + [yard("11-12")], special="hold", ticket="CMS-4466", known="D6")
    add("X5", "9.2", "A bad record does not stop everyone else", overlap,
        special="others", ticket="CMS-4466")
    unknown = [base[0], [seg("TRN", "11-10 08:00 S BLU", "11-10 19:00 S KEW")]]
    unknown[1][0]["end_term"] = "ZZZ"
    add("X6", "CMS-4466", "Terminal not in the config does not stop everyone else",
        unknown, special="others", ticket="CMS-4466", known="D13")
    return C


def second_employee():
    """A plain tour on every case's feed, to show the batch went on."""
    r = yard("11-10", "07:00", "15:30")[0]
    return dict(r, rec_id="99000001", emp_id="E900002", tour_id="T99000001", seq="1")


def held_ok(rows, emp, held_tours):
    """9.2: True when no availability is showing for the employee.
    held_tours: the bad tour and every tour after it."""
    mine = [r for r in rows if r["emp_id"] == emp]
    live = [r for r in mine if r["avail_local"].strip()]
    if not live:
        return True, "no availability showing"
    mine.sort(key=lambda r: r["release_local"])
    after = [r for r in live if r["tour_id"] in held_tours]
    if not after and mine[-1]["tour_id"] in held_tours:
        return True, "last row has no availability"
    r = max(live, key=lambda r: r["release_local"])
    return False, "shows %s from tour %s" % (r["avail_local"], r["tour_id"])


def run_case(c, engine, config, tmp):
    work = tempfile.mkdtemp(dir=tmp)
    feed, roster = os.path.join(work, "feed.csv"), os.path.join(work, "roster.csv")
    rows = c.rows() + [second_employee()]
    write_csv(roster, ["emp_id", "craft", "home_term", "pool", "hos_class"],
              [{"emp_id": e, "craft": "CON", "home_term": c.home, "pool": "T",
                "hos_class": "FRT"} for e in ("E900001", "E900002")])
    with open(os.path.join(work, "counters.csv"), "w", newline="") as f:
        f.write("emp_id,period,mtd_hours\n")
        if c.start_counter is not None:
            f.write("E900001,2026-11,%.2f\n" % (c.start_counter / 60.0))
    if c.special == "second":
        write_csv(feed, FEED_COLS, [r for r in rows if r["tour_id"] != "T90000002"])
        Run(engine, config, feed, roster, work)
        write_csv(feed, FEED_COLS, rows)
        r = Run(engine, config, feed, roster, work, "2026-11-11 00:00")
    else:
        write_csv(feed, FEED_COLS, rows)
        r = Run(engine, config, feed, roster, work)
    if r.rc != 0:
        return False, r.why()
    if c.special == "hold":
        return held_ok(r.rows, "E900001", ("T90000002", "T90000003"))
    if c.special == "others":
        ok = any(x["emp_id"] == "E900002" and x["avail_local"] == "2026-11-11 01:30"
                 for x in r.rows)
        return ok, "other employee %s" % ("published" if ok else "missing or wrong")
    wrong, got = [], []
    if c.expect:
        last = "T9%07d" % len(c.tours)
        mine = [x for x in r.rows if x["tour_id"] == last and x["emp_id"] == "E900001"]
        if not mine:
            return False, "tour not in the results file"
        for k, want in c.expect.items():
            have = mine[0].get("avail_local" if k == "avail" else k, "(no column)")
            got.append("%s %s" % (k, have))
            if str(have) != str(want):
                wrong.append("%s is %s, should be %s" % (k, have, want))
                if k == "avail" and not c.known and len(wrong) == 1:
                    off = abs(mins(parse(have), parse(want))) if have.strip() else 99
                    if off <= 7 and parse(have).minute % 15 == 0:
                        c.known = "D2"          # only the 15-minute rounding
    for per, want in (c.month or {}).items():
        have = r.counters.get(("E900001", per), 0)
        got.append("%s %d" % (per, have))
        if have != want:
            wrong.append("%s counter is %d min, should be %d" % (per, have, want))
    return not wrong, "; ".join(wrong or got)


def check_config(path):
    """Section 11 against the config that will go in."""
    with open(path, encoding="utf-8") as f:
        cfg = json.load(f)
    wrong = []
    for code, (off, des) in TERMINALS.items():
        t = cfg.get("terminals", {}).get(code)
        if t is None:
            wrong.append(code + " missing")
        elif TZ_NAMES.get(t["tz"]) != off or bool(t["designated"]) != des:
            wrong.append(code + " differs")
    return cfg, (not wrong, "; ".join(wrong) or "14 terminals match section 11")


def check_columns(engine, config, tmp):
    work = tempfile.mkdtemp(dir=tmp)
    feed, roster = os.path.join(work, "f.csv"), os.path.join(work, "r.csv")
    write_csv(feed, FEED_COLS, [second_employee()])
    write_csv(roster, ["emp_id", "home_term"], [{"emp_id": "E900002", "home_term": "BLU"}])
    r = Run(engine, config, feed, roster, work)
    if r.rc != 0:
        return False, r.why()
    miss = [c for c in PUBLISHED if not r.rows or c not in r.rows[0]]
    return not miss, ("missing: " + ", ".join(miss)) if miss else "all 13 published columns"


def check_backout(engine, previous, config, tmp):
    """Run the new build, then the old one on the counters it leaves."""
    work = tempfile.mkdtemp(dir=tmp)
    feed, roster = os.path.join(work, "f.csv"), os.path.join(work, "r.csv")
    write_csv(feed, FEED_COLS, [second_employee()])
    write_csv(roster, ["emp_id", "home_term"], [{"emp_id": "E900002", "home_term": "BLU"}])
    with open(os.path.join(work, "counters.csv"), "w") as f:
        f.write("emp_id,period,mtd_hours\nE900002,2026-11,100.00\n")
    a = Run(engine, config, feed, roster, work)
    b = Run(previous, config, feed, roster, work, "2026-11-12 00:00")
    if a.rc or b.rc or not b.rows:
        return False, (a if a.rc else b).why()
    have, want = int(b.rows[0]["mtd_min"]), 6510
    return have == want, "previous build reads %d:%02d for the month, should read 108:30%s" % (
        have // 60, have % 60, "; everyone goes to STOP" if b.rows[0]["status"] == "STOP" else "")


# ==========================================================================
#  A real feed
# ==========================================================================
def hhmm(m):
    return "%s%d:%02d" % ("-" if m < 0 else "", abs(m) // 60, abs(m) % 60)


def reason(t):
    if t.hold:
        return "HOLD (9.2)"
    why = []
    if t.long == 72 * H:
        why.append("seventh day, 72 hours (7.4)")
    elif t.long:
        why.append("sixth day, 48 hours (7.4)")
    if t.interim_broken:
        why.append("call broke a 4-hour interim (5.2)")
    if t.contacts:
        why.append("carrier call during rest (7.3)")
    if t.need > BASE_REST:
        why.append("rest longer than 10 hours (7.2)")
    return "; ".join(why) or "plain 10-hour rest"


def compare(rows, tours, latest=False):
    """Engine results against the specification, one line per difference."""
    got = {(r["emp_id"], r["tour_id"]): r for r in rows}
    out = []
    held = defaultdict(list)
    for key, t in tours.items():
        if t.hold:
            held[t.emp].append(t)
            continue
        if latest and t.next is not None:
            continue
        want, ind = wall_at(t.avail, t.release_term)
        line = {"emp_id": t.emp, "tour_id": t.tid, "release_local": t.release.strftime(FMT),
                "release_term": t.release_term, "spec_avail": want.strftime(FMT),
                "spec_tod": t.tod, "spec_day_no": t.day_no, "spec_rest_min": t.rest_req,
                "about": reason(t)}
        r = got.get(key)
        if r is None:
            out.append(dict(line, problem="MISSING", engine_avail="", minutes_early=""))
            continue
        have = parse(r["avail_local"]) if r["avail_local"].strip() else None
        if have is None:
            out.append(dict(line, problem="NO TIME", engine_avail="", minutes_early=""))
            continue
        if r.get("avail_ind") in ("D", "S"):
            early = mins(moment(have, r["avail_ind"], t.release_term), t.avail)
        else:
            early = mins(have, want)
        line.update(engine_avail=r["avail_local"], minutes_early=early)
        if early:
            out.append(dict(line, problem="EARLY" if early > 0 else "LATE"))
        elif (int(r["tod_min"]), int(r["limbo_min"])) != (t.tod, t.limbo):
            out.append(dict(line, problem="DUTY TIME"))
    for emp, ts in held.items():
        first = ts[0]
        ok, note = held_ok(rows, emp, {t.tid for t in ts})
        if not ok:
            out.append({"emp_id": emp, "tour_id": first.tid, "problem": "NOT HELD",
                        "release_local": first.release.strftime(FMT),
                        "release_term": first.release_term, "spec_avail": "HOLD",
                        "engine_avail": note, "minutes_early": "", "about": reason(first),
                        "spec_tod": "", "spec_day_no": first.day_no, "spec_rest_min": ""})
    out.sort(key=lambda d: (d["release_local"], d["emp_id"]))
    return out


DIFF_COLS = ["problem", "emp_id", "tour_id", "release_local", "release_term",
             "engine_avail", "spec_avail", "minutes_early", "spec_tod", "spec_day_no",
             "spec_rest_min", "about"]


def whole_months(rows):
    """Months that begin after the feed does."""
    first = min(r["start_local"] for r in rows)
    return {r["start_local"][:7] for r in rows if r["start_local"][:7] > first[:7]} | (
        {first[:7]} if first[8:10] == "01" else set())


# ==========================================================================
def main():
    ap = argparse.ArgumentParser(
        description="Test an HOS engine build against FS-CREW-014 rev F",
        epilog="Full instructions are at the top of this file.")
    ap.add_argument("--engine")
    ap.add_argument("--config")
    ap.add_argument("--previous", help="build you would back out to")
    ap.add_argument("--feed")
    ap.add_argument("--roster")
    ap.add_argument("--results", help="check this results file, do not run an engine")
    ap.add_argument("--latest", action="store_true", help="last tour of each employee only")
    ap.add_argument("--diff-out", default="differences.csv")
    ap.add_argument("--counters-out", help="write month totals worked out from the feed")
    ap.add_argument("--counters", help="compare this counters file with the feed")
    ap.add_argument("--before", help='with --counters-out: "YYYY-MM-DD HH:MM"')
    ap.add_argument("--only", help="run one fixed case, by its ID")
    a = ap.parse_args()
    for p in (a.engine, a.config, a.previous, a.feed, a.roster, a.results, a.counters):
        if p and not os.path.exists(p):
            print("Cannot find", p)
            return 3
    if bool(a.feed) != bool(a.roster):
        print("--feed and --roster go together")
        return 3
    if a.engine and not a.config:
        print("--engine needs --config: use the file that will go in to production")
        return 3
    if not a.engine and not a.feed:
        ap.print_help()
        return 3
    if a.only and a.only not in [c.cid for c in cases()]:
        print("No case", a.only, "- cases are", " ".join(c.cid for c in cases()))
        return 3
    if a.results and a.engine:
        print("Give --results or --engine, not both")
        return 3
    if a.results and not a.feed:
        print("--results needs --feed and --roster")
        return 3

    new = known = passed = 0
    with tempfile.TemporaryDirectory() as tmp:
        if a.engine:
            cfg, conf = check_config(a.config)
            print("Engine  ", a.engine)
            print("Config  ", a.config, "site", cfg.get("site"))
            print("Switches", ", ".join("%s=%s" % kv for kv in cfg.get("switches", {}).items())
                  or "none in the file (HF3 takes all as Y)")
            print("Rounding avail_snap_min =", cfg.get("avail_snap_min",
                  "not in the file (HF3 then rounds to 15 minutes)"))
            print()
            todo = [(c.cid, c.clause, c.what, c,
                     (lambda c=c: run_case(c, a.engine, a.config, tmp)))
                    for c in cases() if not a.only or c.cid == a.only]
            if not a.only:
                todo.insert(0, ("G1", "11", "Terminals in the config", "", lambda: conf))
                todo.insert(1, ("G2", "10", "Published columns", "",
                                lambda: check_columns(a.engine, a.config, tmp)))
                if a.previous:
                    todo.append(("B1", "back-out", "Previous build can read the counters", "D3",
                                 lambda: check_backout(a.engine, a.previous, a.config, tmp)))
                else:
                    print("Back-out test left out: give --previous to run it.\n")
            for cid, clause, what, k, fn in todo:
                ok, note = fn()
                k = k.known if isinstance(k, Case) else k
                if ok:
                    passed += 1
                    print("PASS        %-3s %-8s %s" % (cid, clause, what))
                else:
                    known, new = known + bool(k), new + (not k)
                    print("FAIL %-6s %-3s %-8s %s\n%26s%s" % (
                        "known" if k else "NEW", cid, clause, what, "",
                        note + (" [%s]" % k if k else "")))
            print("\n%d cases: %d passed, %d known failures, %d NEW failures"
                  % (len(todo), passed, known, new))

        if a.feed and not a.only:
            rows = read_csv(a.feed)
            home = {r["emp_id"]: r["home_term"] for r in read_csv(a.roster)}
            unread = [r for r in rows if r["start_term"] not in TERMINALS
                      or r["end_term"] not in TERMINALS]
            if unread:
                print("Terminal not in section 11:", ", ".join(r["rec_id"] for r in unread))
                return 3
            tours, month, resends = work_out(rows, home)
            hold = [t for t in tours.values() if t.bad]
            print("\nFeed     %d tours, %d employees, first %s" % (
                len(tours), len({t.emp for t in tours.values()}),
                min(r["start_local"] for r in rows)))
            for r in resends:
                print("Resend   %s tour %s rec %s (later copy)" % (
                    r["emp_id"], r["tour_id"], r["rec_id"]))
            for t in hold:
                print("On HOLD  %s from tour %s released %s" % (
                    t.emp, t.tid, t.release.strftime(FMT)))
            got = read_csv(a.results) if a.results else None
            if a.engine:
                work = tempfile.mkdtemp(dir=tmp)
                r = Run(a.engine, a.config, os.path.abspath(a.feed),
                        os.path.abspath(a.roster), work)
                if r.rc:
                    print("FAIL NEW  real feed:", r.why())
                    return 2
                got = r.rows
                bad = [(k, r.counters.get(k, 0) - m) for k, m in month.items()
                       if k[1] in whole_months(rows) and r.counters.get(k, 0) != m]
                print("Month counters built from the feed: %d of %d employee-months differ"
                      " (%d over, %d under)" % (
                          len(bad), sum(k[1] in whole_months(rows) for k in month),
                          sum(d > 0 for _, d in bad), sum(d < 0 for _, d in bad)))
            if got is not None:
                diff = compare(got, tours, a.latest)
                write_csv(a.diff_out, DIFF_COLS, diff)
                n = defaultdict(int)
                for d in diff:
                    n[d["problem"]] += 1
                print("Compared %s: %s" % ("last tour of each employee" if a.latest
                      else "every tour", ", ".join("%d %s" % (v, k) for k, v in sorted(n.items()))
                      or "no differences"))
                print("Differences are in", a.diff_out)
                if a.results:
                    times = [d for d in diff if d["problem"] != "DUTY TIME"]
                    for d in times[:60]:
                        print("  %-9s %s %s board %s, should be %s  (%s)" % (
                            d["problem"], d["emp_id"], d["tour_id"], d["engine_avail"] or "-",
                            d["spec_avail"], d["about"]))
                if diff:
                    known += 1        # read the list; exit code says look
            if a.counters:
                have, keep = read_counters(a.counters), whole_months(rows)
                bad = sorted((have.get(k, 0) - m, k) for k, m in month.items()
                             if k[1] in keep and have.get(k, 0) != m)
                print("Counters file: %d of %d employee-months differ from the feed" % (
                    len(bad), sum(k[1] in keep for k in month)))
                for d, (e, per) in bad:
                    print("  %s %s file has %s, feed gives %s, %s %s" % (
                        e, per, hhmm(have.get((e, per), 0)), hhmm(month[(e, per)]),
                        hhmm(abs(d)), "short" if d < 0 else "over"))
                known += bool(bad)
            if a.counters_out:
                keep = whole_months(rows)
                if a.before:
                    cut = parse(a.before)
                    late = {k for k, t in tours.items() if t.release >= cut}
                    _, month, _ = work_out([r for r in rows if (r["emp_id"], r["tour_id"])
                                            not in late], home)
                    print("Left out, released %s or later: %d tours" % (a.before, len(late)))
                with open(a.counters_out, "w", newline="", encoding="utf-8") as f:
                    w = csv.writer(f)
                    w.writerow(["emp_id", "period", "mtd_hours"])
                    for (e, per), m in sorted(month.items()):
                        if per in keep:
                            w.writerow([e, per, "%.2f" % (m / 60.0)])
                print("Counters written to", a.counters_out)
                for t in hold:
                    print("  not included: %s tour %s, add it when the record is settled"
                          % (t.emp, t.tid))
    return 2 if new else 1 if known else 0


if __name__ == "__main__":
    sys.exit(main())
