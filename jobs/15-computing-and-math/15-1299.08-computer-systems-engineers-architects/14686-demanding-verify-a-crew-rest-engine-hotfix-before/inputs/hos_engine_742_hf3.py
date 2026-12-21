#!/usr/bin/env python3
"""
CrewDesk HOS rules engine                              build 7.4.2 HF3
Kestner Rail Software, Inc.        Licensed to Great Lakes Midland Railway
Rule source is supplied readable under section 9 of the licence (audit).

Reads the duty feed, works out time on duty, limbo time, the rest each
employee needs after every tour, and the earliest time the employee may be
put back on duty.  Crew calling reads "avail_local" and nothing else.

    python hos_engine_742_hf3.py --config hos_config.json --roster crew_roster.csv
        --events duty_feed.csv --counters counters.csv
        [--since "2026-11-24 00:00"] --out results.csv

--since   only tours released at or after this time are added to the month
          counters.  Every tour in the feed is worked out again and reported
          on every run.  Leave it off and every tour is added.
--counters is read at start and rewritten at the end of a good run.

HF3 corrections are each under a switch in the "switches" section of the
config file, Y or N.  A switch that is not present is taken as Y.
"""
import argparse
import csv
import json
import logging
import os
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

BUILD = "7.4.2-HF3"
log = logging.getLogger("hos")

REST_BASE = 600          # 10 h
DUTY_LIMIT = 720         # 12 h
REST_SIXTH = 2880        # 48 h
REST_SEVENTH = 4320      # 72 h
INTERIM_MIN = 240        # 4 h
MONTH_CAP = 276 * 60

COVERED = ("TRN", "YRD", "DHT")
LIMBO = ("WTG", "DHR")
FMT = "%Y-%m-%d %H:%M"
SWITCHES = ("HF3_UTC", "HF3_INTERIM", "HF3_LIMBO_REST", "HF3_CONTACT",
            "HF3_MONTH_SPLIT", "HF3_CONSEC7", "HF3_TOLERANT")

RESULT_COLS = ["tour_id", "emp_id", "report_local", "report_term",
               "release_local", "release_term", "tod_min", "limbo_min",
               "day_no", "rest_req_min", "avail_local", "avail_ind",
               "mtd_min", "status"]


class HOSDataError(Exception):
    pass


def minutes(a, b):
    return int((b - a).total_seconds() // 60)


def first_of_next_month(d):
    return datetime(d.year + (d.month == 12), d.month % 12 + 1, 1)


class Clock:
    """Turns feed times into one time line and back again.
    HF3_UTC = Y: everything is carried in UTC.  N: wall time, as 7.4.2."""
    def __init__(self, terms, utc):
        self.utc = utc
        self.zone = {c: ZoneInfo(t["tz"]) for c, t in terms.items()}

    def to_line(self, wall, term):
        if not self.utc:
            return wall
        z = wall.replace(tzinfo=self.zone[term])
        return z.astimezone(timezone.utc).replace(tzinfo=None)

    def to_wall(self, t, term):
        if not self.utc:
            return t
        z = t.replace(tzinfo=timezone.utc).astimezone(self.zone[term])
        return z.replace(tzinfo=None)

    def ind(self, t, term):
        if not self.utc:
            return ""
        z = t.replace(tzinfo=timezone.utc).astimezone(self.zone[term])
        return "D" if z.dst() else "S"


class Seg:
    def __init__(self, row, clock):
        self.rec_id = row["rec_id"]
        self.seq = int(row["seq"])
        self.act = row["act"]
        self.start_term = row["start_term"]
        self.end_term = row["end_term"]
        self.start_local = datetime.strptime(row["start_local"], FMT)
        self.end_local = datetime.strptime(row["end_local"], FMT)
        self.start = clock.to_line(self.start_local, self.start_term)
        self.end = clock.to_line(self.end_local, self.end_term)


class Contact:
    def __init__(self, row, clock):
        self.start = clock.to_line(datetime.strptime(row["start_local"], FMT),
                                   row["start_term"])
        self.end = clock.to_line(datetime.strptime(row["end_local"], FMT),
                                 row["end_term"])
        self.disturbs = row["init_by"] == "C" and row["emerg"] != "Y"


class Tour:
    def __init__(self, emp_id, tour_id, segs):
        self.emp_id = emp_id
        self.tour_id = tour_id
        self.segs = sorted(segs, key=lambda s: (s.seq, s.rec_id))
        first, last = self.segs[0], self.segs[-1]
        self.start, self.end = first.start, last.end
        self.report_local, self.report_term = first.start_local, first.start_term
        self.release_local, self.release_term = last.end_local, last.end_term
        self.covered = any(s.act in COVERED for s in self.segs)

    def check(self):
        prev = None
        for s in self.segs:
            if s.end <= s.start:
                raise HOSDataError("tour %s rec %s: end not after start"
                                   % (self.tour_id, s.rec_id))
            if prev is not None and s.start < prev.end:
                raise HOSDataError("tour %s rec %s: overlaps rec %s"
                                   % (self.tour_id, s.rec_id, prev.rec_id))
            prev = s


class Engine:
    def __init__(self, cfg, roster, counters):
        self.cfg = cfg
        self.terms = cfg["terminals"]
        self.roster = roster
        self.mtd = counters            # {(emp_id, "YYYY-MM"): minutes}
        self.read = 0
        sw = cfg.get("switches", {})
        self.sw = {k: sw.get(k, "Y") == "Y" for k in SWITCHES}
        self.clock = Clock(self.terms, self.sw["HF3_UTC"])
        self.contacts = {}             # {emp_id: [Contact, ...]}

    # ---- input ---------------------------------------------------------
    def build(self, rows):
        groups = {}
        for r in rows:
            if r["act"] == "CNT":
                c = Contact(r, self.clock)
                if c.disturbs:
                    self.contacts.setdefault(r["emp_id"], []).append(c)
                continue
            groups.setdefault((r["emp_id"], r["tour_id"]), []).append(
                Seg(r, self.clock))
        by_emp = {}
        for (emp, tid), segs in groups.items():
            by_emp.setdefault(emp, []).append(Tour(emp, tid, segs))
            self.read += 1
        for tours in by_emp.values():
            tours.sort(key=lambda t: t.start)
        for cl in self.contacts.values():
            cl.sort(key=lambda c: c.start)
        return by_emp

    # ---- rules ---------------------------------------------------------
    def duty_minutes(self, tour):
        tod = limbo = other = 0
        for s in tour.segs:
            m = minutes(s.start, s.end)
            if s.act in COVERED:
                tod += m
            elif s.act in LIMBO:
                limbo += m
            elif s.act == "OTH":
                if tour.covered:
                    tod += m
                else:
                    other += m
            elif s.act == "INT":
                # interim release is off duty only at a designated terminal
                # and only when it is long enough                  CMS-4388
                if self.sw["HF3_INTERIM"] and not (
                        m >= INTERIM_MIN
                        and self.terms[s.start_term]["designated"]):
                    tod += m
            else:
                raise HOSDataError("tour %s rec %s: activity %s"
                                   % (tour.tour_id, s.rec_id, s.act))
        return tod, limbo, other

    def day_number(self, tour, st):
        """consecutive days on which an on-duty period was started"""
        if not tour.covered:
            return st.get("day_no", 0)
        d = tour.report_local.date()
        if self.sw["HF3_CONSEC7"]:     # same time line as the rest clock
            d = tour.start.date()
        last = st.get("day")
        if last is None or (d - last).days > 1:
            st["day_no"] = 1
        elif (d - last).days == 1:
            st["day_no"] += 1
        st["day"] = d
        return st["day_no"]

    def rest_required(self, tour, tod, limbo, day_no):
        total = tod + limbo if self.sw["HF3_LIMBO_REST"] else tod
        rest = REST_BASE + max(0, total - DUTY_LIMIT)             # CMS-4402
        at_home = tour.release_term == self.roster[tour.emp_id]["home_term"]
        if tour.covered and day_no >= 6 and at_home:
            if day_no >= 7 and self.sw["HF3_CONSEC7"]:            # CMS-4430
                rest = max(rest, REST_SEVENTH)
            rest = max(rest, REST_SIXTH)
        return rest

    def rest_restart(self, tour):
        """end of the last carrier contact that broke the rest period, or None.
        Looks again after each restart, so repeat contacts are caught."""
        begin, hit = tour.end, None
        for c in self.contacts.get(tour.emp_id, ()):
            if begin <= c.start < begin + timedelta(minutes=REST_BASE):
                begin = hit = c.end
        return hit

    def snap(self, t):
        """whole steps for the call board"""
        step = int(self.cfg.get("avail_snap_min", 15))
        if step <= 1:
            return t
        base = t.replace(hour=0, minute=0)
        return base + timedelta(
            minutes=(minutes(base, t) + step // 2) // step * step)

    def post_month(self, tour, tod, limbo, other):
        if not self.sw["HF3_MONTH_SPLIT"]:
            key = (tour.emp_id, tour.report_local.strftime("%Y-%m"))
            self.mtd[key] = self.mtd.get(key, 0) + tod + limbo + other
            return
        for s in tour.segs:                                       # CMS-4459
            if s.act == "INT" and not (self.sw["HF3_INTERIM"] and not (
                    minutes(s.start, s.end) >= INTERIM_MIN
                    and self.terms[s.start_term]["designated"])):
                continue
            a = s.start
            while a < s.end:
                b = min(s.end, first_of_next_month(a))
                key = (tour.emp_id, a.strftime("%Y-%m"))
                self.mtd[key] = self.mtd.get(key, 0) + minutes(a, b)
                a = b

    def evaluate(self, tour, st, post=True):
        tour.check()
        tod, limbo, other = self.duty_minutes(tour)
        day_no = self.day_number(tour, st)
        rest = self.rest_required(tour, tod, limbo, day_no)
        avail = tour.end + timedelta(minutes=rest)
        if self.sw["HF3_CONTACT"]:                                # CMS-4415
            again = self.rest_restart(tour)
            if again is not None:
                avail = max(avail, again + timedelta(minutes=REST_BASE))
        if post:
            self.post_month(tour, tod, limbo, other)
        mtd = self.mtd.get((tour.emp_id, tour.release_local.strftime("%Y-%m")), 0)
        status = "OK"
        if tod > DUTY_LIMIT:
            status = "EXCESS"
        if mtd >= MONTH_CAP:
            status = "STOP"
            avail = max(avail, self.clock.to_line(
                first_of_next_month(tour.release_local), tour.release_term))
        avail = self.snap(avail)
        return {"tour_id": tour.tour_id, "emp_id": tour.emp_id,
                "report_local": tour.report_local.strftime(FMT),
                "report_term": tour.report_term,
                "release_local": tour.release_local.strftime(FMT),
                "release_term": tour.release_term,
                "tod_min": tod, "limbo_min": limbo, "day_no": day_no,
                "rest_req_min": rest,
                "avail_local": self.clock.to_wall(
                    avail, tour.release_term).strftime(FMT),
                "avail_ind": self.clock.ind(avail, tour.release_term),
                "mtd_min": mtd, "status": status}

    # ---- batch ---------------------------------------------------------
    def run(self, rows, since=None):
        out = []
        for emp, tours in sorted(self.build(rows).items()):
            st = {}
            for t in tours:
                post = since is None or t.release_local >= since
                try:
                    res = self.evaluate(t, st, post)
                except HOSDataError as e:
                    if not self.sw["HF3_TOLERANT"]:
                        raise
                    log.debug("record set aside: %s", e)          # CMS-4466
                    continue
                out.append(res)
        log.info("batch complete: %d tours read, %d results written",
                 self.read, len(out))
        return out


# ---- files ---------------------------------------------------------------
def load_rows(path):
    with open(path, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load_roster(path):
    return {r["emp_id"]: r for r in load_rows(path)}


def load_counters(path):
    """emp_id, period, time.  Takes the 7.4.2 file (hours) or ours (minutes)"""
    out = {}
    if path and os.path.exists(path):
        with open(path, newline="", encoding="utf-8") as f:
            rd = csv.reader(f)
            head = next(rd, None) or []
            unit = 60 if "mtd_hours" in head else 1
            for r in rd:
                if r:
                    out[(r[0], r[1])] = int(round(float(r[2]) * unit))
    return out


def save_counters(path, mtd):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["emp_id", "period", "mtd_min"])
        for (emp, per), m in sorted(mtd.items()):
            w.writerow([emp, per, m])


def main(argv=None):
    ap = argparse.ArgumentParser(description="HOS engine " + BUILD)
    ap.add_argument("--config", required=True)
    ap.add_argument("--roster", required=True)
    ap.add_argument("--events", required=True)
    ap.add_argument("--counters")
    ap.add_argument("--since")
    ap.add_argument("--out", required=True)
    a = ap.parse_args(argv)
    logging.basicConfig(level=logging.INFO, stream=sys.stderr,
                        format="%(asctime)s %(levelname)s %(message)s")
    with open(a.config, encoding="utf-8") as f:
        cfg = json.load(f)
    log.info("HOS engine %s site %s", BUILD, cfg.get("site"))
    eng = Engine(cfg, load_roster(a.roster), load_counters(a.counters))
    since = datetime.strptime(a.since, FMT) if a.since else None
    try:
        res = eng.run(load_rows(a.events), since)
    except HOSDataError as e:
        log.error("BATCH ABORTED %s", e)
        return 2
    with open(a.out, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, RESULT_COLS)
        w.writeheader()
        w.writerows(res)
    if a.counters:
        save_counters(a.counters, eng.mtd)
    return 0


if __name__ == "__main__":
    sys.exit(main())
