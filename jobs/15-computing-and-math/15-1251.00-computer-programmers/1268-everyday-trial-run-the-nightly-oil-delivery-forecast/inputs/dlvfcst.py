#!/usr/bin/env python3
# ----------------------------------------------------------------------
# DLVFCST    Nightly delivery forecast (degree-day / K-factor)
# Kingsland Avenue Fuel & Burner Service - Information Systems
#
# Author     B. Carter
# Spec       DLVFCST Program Specification, rev 1.3
#
# Reads      customers.csv, deliveries.csv, weather.csv, dlvfcst.ini
# Writes     dlvlist_YYYYMMDD.csv   delivery list for dispatch
#            except_YYYYMMDD.csv    exceptions
#            kfactor_YYYYMMDD.csv   K-factor / tank updates for the master
#            dlvfcst_YYYYMMDD.txt   run report
#
# 2026-10-05 BC  0.1  first cut, forecast only
# 2026-10-26 BC  0.5  ticket posting and K-factor recalculation
# 2026-11-16 BC  0.7  exceptions file, return codes
# 2026-12-07 BC  0.9  run report, --rerun; for trial run
# ----------------------------------------------------------------------
import argparse
import configparser
import csv
import math
import os
import sys
from datetime import date, datetime, timedelta

VERSION = "0.9"
STATIONS = ("LGA", "JFK")
BASE_TEMP = 65


class RunError(Exception):
    """Anything that stops the run (RC 8)."""


# ---------------------------------------------------------------- helpers

def parse_date(text):
    return datetime.strptime(text.strip(), "%Y-%m-%d").date()


def to_num(text):
    try:
        return float(text)
    except (TypeError, ValueError):
        return 0.0


def half_up(x, places=0):
    m = 10 ** places
    return math.floor(x * m + 0.5 + 1e-9) / m


def read_csv(path):
    if not os.path.exists(path):
        raise RunError("input file not found: " + path)
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def write_csv(path, fields, rows):
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


# ---------------------------------------------------------------- weather

class Weather:
    def __init__(self, rows, log):
        self.temps = {}
        self.log = log
        self.warned = set()
        for r in rows:
            key = (r["station"].strip(), parse_date(r["date"]))
            self.temps[key] = (float(r["high"]), float(r["low"]))

    def hdd(self, station, day):
        t = self.temps.get((station, day))
        if t is None:
            other = STATIONS[1] if station == STATIONS[0] else STATIONS[0]
            t = self.temps.get((other, day))
            if t is None:
                raise RunError("no weather for %s at either station" % day)
            if (station, day) not in self.warned:
                self.warned.add((station, day))
                self.log("W01", "", "%s reading missing for %s, used %s"
                         % (station, day, other))
        return max(0.0, BASE_TEMP - (t[0] + t[1]) / 2)

    def total(self, station, first, last):
        tot = 0.0
        d = first
        while d <= last:
            tot += self.hdd(station, d)
            d += timedelta(days=1)
        return tot

    def average(self, station, last, days):
        return self.total(station, last - timedelta(days=days - 1), last) / days


# ---------------------------------------------------------------- program

class Forecast:
    def __init__(self, run_date, cfg):
        self.run_date = run_date
        p = cfg["forecast"]
        self.lead_days = p.getint("lead_days")
        self.avg_days = p.getint("avg_days")
        self.fill_pct = p.getfloat("fill_pct") / 100
        self.min_drop = p.getint("min_drop")
        k = cfg["kfactor"]
        self.k_weight = k.getfloat("weight_pct") / 100
        self.k_limit = k.getfloat("limit_pct") / 100
        self.k_min_hdd = k.getfloat("min_hdd")
        self.reserve_pct = {c.upper(): float(v) / 100
                            for c, v in cfg["reserve"].items()}
        self.exceptions = []
        self.listed = []
        self.kupdates = []
        self.count = dict.fromkeys(
            ("read", "bypassed", "rejected", "held", "mindrop", "notdue",
             "listed"), 0)
        self.tcount = dict.fromkeys(
            ("read", "applied", "bypassed", "rejected"), 0)

    def log(self, code, acct, text):
        self.exceptions.append({"code": code, "acct": acct, "message": text})

    # -- tickets
    def load_tickets(self, rows, accounts):
        tickets = {}
        for r in rows:
            self.tcount["read"] += 1
            acct = r["acct"].strip()
            if acct not in accounts:
                self.log("E05", acct, "ticket %s: account not on master"
                         % r["ticket"])
                self.tcount["rejected"] += 1
                continue
            if parse_date(r["date"]) != self.run_date:
                self.log("E06", acct, "ticket %s dated %s, not applied"
                         % (r["ticket"], r["date"]))
                self.tcount["rejected"] += 1
                continue
            tickets[acct] = {"gallons": float(r["gallons"]),
                             "full": r["fill"].strip() == "F"}
        return tickets

    # -- edit checks
    def edit(self, c):
        if to_num(c["k_factor"]) <= 0:
            return "E01", "K-factor missing or not above zero"
        if to_num(c["tank_qty"]) <= 0 or to_num(c["tank_gal"]) <= 0:
            return "E02", "tank quantity or size missing"
        if parse_date(c["last_dlv_date"]) > self.run_date:
            return "E03", "last delivery date missing or after run date"
        if c["station"].strip() not in STATIONS:
            return "E04", "unknown weather station " + c["station"]
        return None

    # -- gallons burned from the day after 'since' through the run date
    def burned(self, c, k, since, wx):
        first = since + timedelta(days=1)
        days = (self.run_date - since).days
        hdd = wx.total(c["station"].strip(), first, self.run_date)
        return hdd / k + to_num(c["hw_gpd"]) * days, hdd, days

    def post_ticket(self, c, t, k, since, on_hand, usable, wx):
        """Apply today's delivery. Returns new K and gallons on hand."""
        used, hdd, days = self.burned(c, k, since, wx)
        new_k, actual, note = k, "", ""
        if t["full"]:
            heat_gal = (on_hand + t["gallons"] - usable
                        - to_num(c["hw_gpd"]) * days)
            if hdd < self.k_min_hdd or heat_gal <= 0:
                note = "NOT RECALC"
                self.log("W03", c["acct"], "K-factor not recalculated "
                         "(%.1f degree days)" % hdd)
            else:
                actual = hdd / heat_gal
                new_k = k * (1 - self.k_weight) + actual * self.k_weight
                high = k * (1 + self.k_limit)
                if new_k > high:
                    new_k = high
                    note = "LIMIT"
                new_k = half_up(new_k, 3)
                actual = "%.3f" % half_up(actual, 3)
            on_hand = usable
        else:
            note = "PARTIAL"
            left = max(0.0, on_hand - used)
            on_hand = min(usable, half_up(left + t["gallons"]))
        self.kupdates.append({
            "acct": c["acct"], "old_k": "%.3f" % k, "actual_k": actual,
            "new_k": "%.3f" % new_k, "last_dlv_date": self.run_date,
            "oh_after": int(on_hand), "note": note})
        return new_k, on_hand

    def do_account(self, c, t, wx):
        self.count["read"] += 1
        status = c["status"].strip()
        if status in ("W", "C"):
            self.count["bypassed"] += 1
            if t:
                self.tcount["bypassed"] += 1
            return
        bad = self.edit(c)
        if bad:
            self.log(bad[0], c["acct"], bad[1])
            self.count["rejected"] += 1
            if t:
                self.tcount["rejected"] += 1
            return

        k = to_num(c["k_factor"])
        capacity = to_num(c["tank_qty"]) * to_num(c["tank_gal"])
        usable = math.floor(capacity * self.fill_pct + 1e-9)
        on_hand = to_num(c["oh_after"])
        since = parse_date(c["last_dlv_date"])

        if t:
            k, on_hand = self.post_ticket(c, t, k, since, on_hand, usable, wx)
            self.tcount["applied"] += 1
        else:
            on_hand -= self.burned(c, k, since, wx)[0]
        on_hand = int(half_up(on_hand))
        if on_hand <= 0:
            on_hand = 0
            self.log("W04", c["acct"], "estimated empty")

        cls = c["class"].strip()
        reserve = math.ceil(capacity * self.reserve_pct[cls] - 1e-9)
        daily = half_up(wx.average(c["station"].strip(), self.run_date,
                                   self.avg_days) / k
                        + to_num(c["hw_gpd"]), 1)
        if on_hand <= reserve:
            days = 0
        elif daily == 0:
            days = 999
        else:
            days = math.floor((on_hand - reserve) / daily + 1e-9)

        if on_hand > reserve and days >= self.lead_days:
            self.count["notdue"] += 1
            return
        if on_hand <= reserve:
            prio = 1
        elif days <= 1:
            prio = 2
        else:
            prio = 3

        if status == "H":
            self.log("W02", c["acct"], "due, on credit hold")
            self.count["held"] += 1
            return

        gallons = math.floor((usable - on_hand) / 10) * 10
        if gallons < self.min_drop and prio > 1:
            self.log("W05", c["acct"], "due, %d gal is under minimum drop"
                     % gallons)
            self.count["mindrop"] += 1
            return

        self.count["listed"] += 1
        self.listed.append({
            "zone": c["zone"].strip(), "priority": prio,
            "days_to_reserve": days, "acct": c["acct"], "name": c["name"],
            "class": cls, "product": c["product"].strip(),
            "est_on_hand": on_hand, "reserve": reserve, "daily_use": daily,
            "order_gal": gallons})

    def run(self, customers, ticket_rows, wx):
        accounts = {c["acct"].strip() for c in customers}
        tickets = self.load_tickets(ticket_rows, accounts)
        for c in customers:
            c["acct"] = c["acct"].strip()
            self.do_account(c, tickets.get(c["acct"]), wx)
        self.listed.sort(key=lambda r: (r["zone"], r["priority"],
                                        r["days_to_reserve"], r["acct"]))

    # -- run report
    def report(self):
        n = self.count
        t = self.tcount
        out = []
        out.append("DLVFCST %s   DELIVERY FORECAST RUN REPORT" % VERSION)
        out.append("RUN DATE %s   LEAD DAYS %d" % (self.run_date,
                                                   self.lead_days))
        out.append("")
        out.append("DELIVERY LIST BY ZONE        STOPS     GALLONS")
        zone, stops, gals = None, 0, 0
        for r in self.listed:
            if zone is not None and r["zone"] != zone:
                out.append("  ZONE %-18s %9d %11s"
                           % (zone, stops, format(gals, ",")))
                stops, gals = 0, 0
            zone = r["zone"]
            stops += 1
            gals += r["order_gal"]
        out.append("  %-23s %9d %11s" % (
            "ALL ZONES", len(self.listed),
            format(sum(r["order_gal"] for r in self.listed), ",")))
        out.append("")
        out.append("GALLONS BY PRODUCT")
        for p in sorted({r["product"] for r in self.listed}):
            out.append("  %-33s %11s" % (p, format(
                sum(r["order_gal"] for r in self.listed
                    if r["product"] == p), ",")))
        out.append("")
        out.append("CUSTOMER RECORDS")
        for label, key in (("READ", "read"),
                           ("WILL-CALL / CLOSED", "bypassed"),
                           ("REJECTED", "rejected"),
                           ("NOT DUE", "notdue"),
                           ("HELD FOR CREDIT", "held"),
                           ("UNDER MINIMUM DROP", "mindrop"),
                           ("ON DELIVERY LIST", "listed")):
            out.append("  %-23s %9d" % (label, n[key]))
        ok = n["read"] == sum(v for k, v in n.items() if k != "read")
        out.append("  " + ("IN BALANCE" if ok else "OUT OF BALANCE"))
        out.append("")
        out.append("DELIVERY TICKETS")
        for label, key in (("READ", "read"), ("APPLIED", "applied"),
                           ("WILL-CALL / CLOSED", "bypassed"),
                           ("REJECTED", "rejected")):
            out.append("  %-23s %9d" % (label, t[key]))
        out.append("")
        out.append("EXCEPTIONS WRITTEN         %7d" % len(self.exceptions))
        return "\n".join(out) + "\n"


# ---------------------------------------------------------------- main

def main():
    ap = argparse.ArgumentParser(prog="dlvfcst.py")
    ap.add_argument("--run-date", required=True, help="YYYY-MM-DD")
    ap.add_argument("--config", default="dlvfcst.ini")
    ap.add_argument("--rerun", action="store_true",
                    help="replace output already written for this date")
    args = ap.parse_args()

    try:
        try:
            run_date = parse_date(args.run_date)
        except ValueError:
            raise RunError("run date must be YYYY-MM-DD")
        cfg = configparser.ConfigParser()
        if not cfg.read(args.config):
            raise RunError("config file not found: " + args.config)
        in_dir = cfg["files"]["in_dir"]
        out_dir = cfg["files"]["out_dir"]
        os.makedirs(out_dir, exist_ok=True)
        stamp = run_date.strftime("%Y%m%d")
        paths = {n: os.path.join(out_dir, "%s_%s.%s" % (n, stamp, ext))
                 for n, ext in (("dlvlist", "csv"), ("except", "csv"),
                                ("kfactor", "csv"), ("dlvfcst", "txt"))}
        if not args.rerun and any(os.path.exists(p) for p in paths.values()):
            raise RunError("output for %s already exists, use --rerun"
                           % run_date)

        customers = read_csv(os.path.join(in_dir, "customers.csv"))
        tickets = read_csv(os.path.join(in_dir, "deliveries.csv"))
        f = Forecast(run_date, cfg)
        wx = Weather(read_csv(os.path.join(in_dir, "weather.csv")), f.log)
        f.run(customers, tickets, wx)

        write_csv(paths["dlvlist"],
                  ["zone", "priority", "days_to_reserve", "acct", "name",
                   "class", "product", "est_on_hand", "reserve", "daily_use",
                   "order_gal"], f.listed)
        write_csv(paths["except"], ["code", "acct", "message"], f.exceptions)
        write_csv(paths["kfactor"],
                  ["acct", "old_k", "actual_k", "new_k", "last_dlv_date",
                   "oh_after", "note"], f.kupdates)
        with open(paths["dlvfcst"], "w", encoding="utf-8") as fh:
            fh.write(f.report())
        rc = 4 if f.exceptions else 0
    except RunError as e:
        print("DLVFCST stopped: %s" % e)
        rc = 8
    print("DLVFCST ended RC=%d" % rc)
    return rc


if __name__ == "__main__":
    sys.exit(main())
