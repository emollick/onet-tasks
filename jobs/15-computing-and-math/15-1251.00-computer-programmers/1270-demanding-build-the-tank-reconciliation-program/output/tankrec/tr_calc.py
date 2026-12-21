"""The reconciliation itself (TR-114 section 4).

A "unit" is what is reconciled: one tank, or two tanks joined by a siphon bar.
All quantities are net gallons at 60 F, kept to a tenth.
"""
import bisect
import calendar
import datetime as dt
import json
import re
from collections import defaultdict

from tr_correct import BOL_FIELDS, KINDS, same, split_record
from tr_db import unstamp

ROLLOVER = 1000000.0
MAX_DAY = 15000.0        # no single nozzle grade passes more than this in a day
TEST_PCT, TEST_GAL = 0.01, 130.0          # 40 CFR 280.43(a)
IDLE_DAYS, IDLE_LOSS = 5, 4.8             # 0.2 gal/hr, the 280.43(d) rate, over a day
EXPANSION = {"gasoline": 0.00069, "diesel": 0.00046}   # per F; the factors the consoles use
DROP_WINDOW = dt.timedelta(hours=24)      # longest time allowed from rack to drop

DATE = dt.date.fromisoformat
ONE = dt.timedelta(days=1)


def month_days(month):
    y, m = int(month[:4]), int(month[5:7])
    return dt.date(y, m, 1), dt.date(y, m, calendar.monthrange(y, m)[1])


def us(d):
    return d.strftime("%m/%d/%Y")


def ust(s):
    return unstamp(s).strftime("%m/%d/%Y %H:%M")


def octane(text):
    m = re.search(r"\b(8[5-9]|9[0-4])\b", text)
    return int(m.group(1)) if m else None


def family(product):
    return "gasoline" if octane(product) else "diesel"


def fuel(text):
    """One name for a product however the source writes it: '85', 'DSL', 'DYE'."""
    t = text.upper()
    if octane(t):
        return str(octane(t))
    if "DYE" in t:
        return "DYE"
    if "DSL" in t or "ULSD" in t or "DIESEL" in t:
        return "DSL"
    return t.strip()


class Calc:
    def __init__(self, con):
        self.con = con
        self.sites = {r["site"]: r["name"] for r in con.execute("SELECT * FROM sites")}
        self.tanks = {(r["site"], r["tank"]): dict(r) for r in
                      con.execute("SELECT * FROM tanks ORDER BY site, tank")}
        if not self.tanks:
            raise RuntimeError("The tank master has not been loaded")
        self.units = defaultdict(list)
        for (s, t), r in self.tanks.items():
            self.units[s, r["unit"]].append(t)
        self.chart = defaultdict(list)
        for r in con.execute("SELECT * FROM charts ORDER BY site, tank, height"):
            self.chart[r["site"], r["tank"]].append((r["height"], r["gallons"]))
        self.corr = [dict(r) for r in con.execute(
            "SELECT * FROM corrections WHERE withdrawn_at IS NULL ORDER BY corr_id")]
        self.closed = {r["month"]: json.loads(r["snapshot"]) for r in
                       con.execute("SELECT * FROM closed_months ORDER BY month")}
        self.used = defaultdict(list)     # corr_id -> [(unit, day, gallons)]
        self.where_from = {}              # corr_id -> source record it applies to
        self.notes = []                   # exceptions, each with the dates it belongs to
        self._polls()
        self._totals()
        self._bills()
        self._others()

    # ------------------------------------------------------------ helpers
    def note(self, category, day, site, where, detail, gallons=None, source="", last=None, **kw):
        self.notes.append(dict(kw, category=category, day=day, last=last or day, site=site,
                               where=where, detail=detail, gallons=gallons, source=source))

    def unit_of(self, site, tank):
        return site, self.tanks[site, tank]["unit"]

    def tank_for(self, site, code):
        for (s, t), r in self.tanks.items():
            if s == site and fuel(r["product"]) == code:
                return t       # the lowest numbered; at a siphon pair that is the pumped tank
        return None

    def gallons_at(self, site, tank, h):
        c = self.chart.get((site, tank))
        if not c:
            return None
        i = bisect.bisect_right(c, (h, float("inf")))
        if i == 0:
            return 0.0
        if i == len(c):
            return c[-1][1]
        (h0, g0), (h1, g1) = c[i - 1], c[i]
        return g0 + (h - h0) * (g1 - g0) / (h1 - h0)

    def factor(self, site, tank, day):
        """Gallons as pumped to gallons at 60 F, at the tank temperature of that
        night's poll. If that poll is missing, the last one before it."""
        days = self.temp_days[site, tank]
        i = bisect.bisect_right(days, day)
        if not days:
            return 1.0
        t = self.temps[site, tank][days[max(i - 1, 0)]]
        return 1 - EXPANSION[family(self.tanks[site, tank]["product"])] * (t - 60)

    # ------------------------------------------------------------ physical readings
    def _polls(self):
        best, self.last_poll = {}, {}
        for p in self.con.execute("SELECT * FROM polls ORDER BY taken_at, poll_id"):
            p, d = dict(p), DATE(p["bday"])
            src = "%s: %s" % (p["file"], p["member"])
            if not p["complete"]:
                self.note("Record not used", d, p["site"], "Console",
                          "Capture taken %s is incomplete (no POLL COMPLETE line)" % ust(p["taken_at"]),
                          source=src)
                continue
            old = best.get((p["site"], d))
            if old:
                self.note("Record not used", d, p["site"], "Console",
                          "Capture taken %s replaced by a later complete one for the same day"
                          % ust(old["taken_at"]), source="%s: %s" % (old["file"], old["member"]))
            if p["taken_at"][:10] != p["bday"]:
                self.note("Note", d, p["site"], "Console", "Poll taken %s, before 1:00 AM; counted for %s"
                          % (ust(p["taken_at"]), us(d)), source=src)
            best[p["site"], d] = p
            self.last_poll[p["site"]] = unstamp(p["taken_at"])
        if not best:
            raise RuntimeError("No complete console polls have been loaded")
        for s in sorted({s for s, _ in best} - set(self.sites)):
            days = sorted(d for x, d in best if x == s)
            self.note("Could not be matched", days[0], s, "Console",
                      "Polls are arriving for a site that is not in the tank master. Not reported.", last=days[-1])
        self.maxday = max(d for _, d in best)
        self.minday = min(d for _, d in best)
        lines = defaultdict(dict)
        for r in self.con.execute("SELECT * FROM poll_tanks"):
            lines[r["poll_id"]][r["tank"]] = r
        fixes = [c for c in self.corr if c["kind"] in ("console_capacity", "reading")]
        self.phys = {}                        # (unit, day) -> [gallons at 60, {corr ids}]
        self.temps = defaultdict(dict)
        parts, setup = defaultdict(dict), defaultdict(list)
        for s in self.sites:
            first = min([d for (x, d) in best if x == s], default=None)
            d = first
            while d and d <= self.maxday:
                p = best.get((s, d))
                if not p:
                    self.note("Gap", d, s, "All tanks",
                              "No complete console poll for this day. Activity carried to the next good reading.")
                for (x, t), k in self.tanks.items():
                    if x != s or not p:
                        continue
                    r = lines[p["poll_id"]].get(t)
                    src = "%s: %s" % (p["file"], p["member"])
                    if r is None:
                        self.note("Gap", d, s, "T%d" % t, "The console gave no reading for this tank.", source=src)
                        continue
                    self.temps[s, t][d] = r["temp"]
                    vol, tc, ids = r["volume"], r["tc"], set()
                    a = EXPANSION[family(k["product"])]
                    size, at_h = r["volume"] + r["ullage"], self.gallons_at(s, t, r["height"])
                    fix = [c for c in fixes if c["site"] == s and int(c["tank"]) == t]
                    cap = [c for c in fix if c["kind"] == "console_capacity" and c["date"] <= d.isoformat()
                           and abs(float(c["original"]) - size) <= 1]
                    if cap and at_h is not None:
                        vol = round(at_h)
                        tc = round(vol * (1 - a * (r["temp"] - 60)))
                        ids.add(cap[0]["corr_id"])
                        self.where_from.setdefault(cap[0]["corr_id"], "from " + src)
                        self.used[cap[0]["corr_id"]].append((self.unit_of(s, t), d, tc - r["tc"]))
                    elif abs(size - k["capacity"]) > 1:
                        setup[s, t, "Console is set up as a %s gal tank; the tank master says %s. The reading was"
                              " used as it stands and should not be relied on." % (
                                  format(size, ",.0f"), format(k["capacity"], ",.0f"))].append((d, src))
                    elif at_h is not None and abs(at_h - vol) > max(25, 0.005 * k["capacity"]):
                        setup[s, t, "Console gallons do not agree with the tank chart at the height shown."].append((d, src))
                    if not cap and abs(tc - vol * (1 - a * (r["temp"] - 60))) > 3 + 0.001 * vol:
                        setup[s, t, "TC VOLUME does not agree with VOLUME and TEMP. Check the thermal"
                              " coefficient in the console set-up."].append((d, src))
                    for c in fix:
                        if c["kind"] == "reading" and c["date"] == d.isoformat():
                            ids.add(c["corr_id"])
                            self.where_from[c["corr_id"]] = src
                            self.used[c["corr_id"]].append((self.unit_of(s, t), d, float(c["corrected"]) - tc))
                            tc = float(c["corrected"])
                    parts[self.unit_of(s, t), d][t] = (tc, ids)
                d += ONE
        self.temp_days = defaultdict(list, {k: sorted(v) for k, v in self.temps.items()})
        for (u, d), got in parts.items():
            if len(got) == len(self.units[u]):      # both tanks of a pair, or no reading
                self.phys[u, d] = [sum(g[0] for g in got.values()), set().union(*(g[1] for g in got.values()))]
        for (s, t, text), seen in setup.items():
            self.note("Check the console", seen[0][0], s, "T%d" % t, text + " %d readings, %s to %s."
                      % (len(seen), us(seen[0][0]), us(seen[-1][0])), source=seen[0][1], last=seen[-1][0])

    # ------------------------------------------------------------ totalizers
    def _totals(self):
        self.nozzle = defaultdict(dict)       # nozzle -> {day: (value, {corr ids}, source)}
        for r in self.con.execute("SELECT * FROM totals ORDER BY read_at, total_id"):
            n, d = (r["site"], r["disp"], r["grade"]), DATE(r["bday"])
            src = "%s line %d" % (r["file"], r["line"])
            old = self.nozzle[n].get(d)
            if old and old[0] != r["value"]:
                self.note("Record not used", d, n[0], "Disp %s %s" % n[1:],
                          "Totalizer reading %.1f replaced by a later reading, %.1f (%s)"
                          % (old[0], r["value"], src), source=old[2])
            self.nozzle[n][d] = (r["value"], set(), src)
        for c in self.corr:
            if c["kind"] == "totalizer":
                n, d = (c["site"], c["disp"], c["grade"]), DATE(c["date"])
                old = self.nozzle[n].get(d)
                if old and same(old[0], c["original"]):
                    self.nozzle[n][d] = (float(c["corrected"]), {c["corr_id"]}, old[2])
                    self.where_from[c["corr_id"]] = old[2]
                    self.used[c["corr_id"]] += [(u, d, None) for u in self._nozzle_units(n)]
        missing = defaultdict(list)
        for n, v in self.nozzle.items():
            d = min(v)
            while d <= self.maxday:
                if d not in v:
                    nxt = min([x for x in v if x > d], default=None)
                    missing[n[0], n[1], d, nxt].append(n[2])
                d += ONE
        self.unread = defaultdict(list)       # (unit, day) -> dispensers not read
        self.caught_up = defaultdict(list)    # (unit, day) -> dispensers whose sales cover more than a day
        for (s, disp, d, nxt), grades in missing.items():
            self.note("Gap", d, s, "Disp %s" % disp, "Totalizer not read (%s). Sales carried to %s."
                      % (", ".join(grades), us(nxt) if nxt else "the next reading, not yet received"))
            for u in {u for g in grades for u in self._nozzle_units((s, disp, g))}:
                self.unread[u, d].append(disp)
                if nxt and disp not in self.caught_up[u, nxt]:
                    self.caught_up[u, nxt].append(disp)
        for n in self.nozzle:
            if not self.split(n[0], n[2]):
                self.note("Could not be matched", min(self.nozzle[n]), n[0], "Disp %s %s" % n[1:],
                          "No tank at this site holds or blends this grade. Sales not charged to any tank.",
                          last=self.maxday)

    def split(self, site, grade):
        """Tanks a grade is drawn from: [(tank, share)]. A grade with no tank of
        its own is blended, and the shares follow from the octanes: 87 from 85
        and 91 is two parts in three 85 and one part in three 91."""
        code = fuel(grade)
        t = self.tank_for(site, code)
        if t is not None:
            return [(t, 1.0)]
        if octane(code):
            have = {octane(r["product"]): t for (s, t), r in self.tanks.items()
                    if s == site and octane(r["product"])}
            lo = [o for o in have if o < int(code)]
            hi = [o for o in have if o > int(code)]
            if lo and hi:
                lo, hi = max(lo), min(hi)
                f = (int(code) - lo) / (hi - lo)
                return [(have[lo], 1 - f), (have[hi], f)]
        return []

    def _nozzle_units(self, n):
        return {self.unit_of(n[0], t) for t, _ in self.split(n[0], n[2])}

    def sales(self, closures, quiet):
        """Daily sales by unit. closures: months whose figures are already fixed."""
        swaps = defaultdict(list)
        for c in self.corr:
            if c["kind"] == "meter_change":
                swaps[c["site"], c["disp"], c["grade"]].append(c)
        out, ids = defaultdict(float), defaultdict(set)
        for n, v in self.nozzle.items():
            frozen = {m: snap["nozzles"].get("|".join(n)) for m, snap in closures.items()}
            days = [d for d in sorted(v) if not self._after_close(d, frozen)]
            for a, b in zip(days, days[1:]):
                q, why = v[b][0] - v[a][0], v[a][1] | v[b][1]
                for c in swaps[n]:
                    if a < DATE(c["date"]) <= b:
                        q = (float(c["original"]) - v[a][0]) + (v[b][0] - float(c["corrected"]))
                        why = why | {c["corr_id"]}
                        self.where_from[c["corr_id"]] = v[b][2]
                        if not quiet:
                            self.used[c["corr_id"]] += [(u, b, q) for u in self._nozzle_units(n)]
                if q < 0 and q + ROLLOVER <= MAX_DAY * (b - a).days:
                    q += ROLLOVER
                    if not quiet:
                        self.note("Note", b, n[0], "Disp %s %s" % n[1:],
                                  "Totalizer turned over at 1,000,000: %.1f to %.1f" % (v[a][0], v[b][0]),
                                  q, v[b][2])
                if not 0 <= q <= MAX_DAY * (b - a).days:
                    if not quiet:
                        self.note("Could not be matched", b, n[0], "Disp %s %s" % n[1:],
                                  "Totalizer went from %.1f to %.1f, which cannot be sales. Nothing charged to the"
                                  " tank. Enter a correction." % (v[a][0], v[b][0]), source=v[b][2])
                    continue
                for t, share in self.split(n[0], n[2]):
                    u = self.unit_of(n[0], t)
                    out[u, b] += q * share * self.factor(n[0], t, b)
                    ids[u, b] |= why
        return out, ids

    @staticmethod
    def _after_close(day, frozen):
        """True if the day is in a closed month but later than the last reading that
        month was closed on. Its activity already belongs to the next month."""
        m = day.isoformat()[:7]
        return bool(frozen.get(m)) and day.isoformat() > frozen[m]

    # ------------------------------------------------------------ receipts
    def _bills(self):
        self.receipts = defaultdict(float)    # (unit, day) -> gallons
        self.rec_ids = defaultdict(set)
        groups = defaultdict(list)
        for r in self.con.execute("SELECT * FROM bol ORDER BY rev, entered, bol_id"):
            groups[r["bol_no"], r["product"]].append(dict(r))
        for r in self.con.execute("SELECT b.*, x.file f2, x.line l2 FROM bol_repeats x JOIN bol b USING (bol_id)"):
            self.note("Record not used", unstamp(r["load_at"]).date(), r["site"], "Bill of lading",
                      "Same line keyed twice. Counted once.", r["net"], "%s line %d" % (r["f2"], r["l2"]),
                      reference="%s rev %d, %s" % (r["bol_no"], r["rev"], r["product"]))
        bills = defaultdict(list)
        for rows in groups.values():
            keep = rows[-1]
            void = [r for r in rows if r["rev"] == keep["rev"] and r["status"] == "VOID"]
            if void:
                keep = void[-1]
            for r in rows:
                r["src"] = "%s line %d" % (r["file"], r["line"])
                r["ref"] = "%s rev %d, %s" % (r["bol_no"], r["rev"], r["product"])
                if r is keep and r["status"] != "VOID":
                    continue
                if r["status"] == "VOID":
                    why = "Marked VOID"
                elif keep["status"] == "VOID":
                    why = "Bill later marked VOID"
                elif r["rev"] < keep["rev"]:
                    why = "Replaced by rev %d (%s gal net)" % (keep["rev"], format(keep["net"], ",.0f"))
                else:
                    why = "Same bill, revision and product keyed again with different figures. The later was used; check the bill."
                self.note("Record not used", unstamp(r["load_at"]).date(), r["site"], "Bill of lading",
                          why, r["net"], r["src"], reference=r["ref"])
            if keep["status"] == "VOID":
                continue
            keep["ids"] = set()
            keep["drop"], keep["tank"] = None, None
            for c in self.corr:
                if c["kind"] not in ("bol_value", "bol_drop") or c["product"] != keep["product"]:
                    continue
                if split_record(c["record"]) != (keep["bol_no"], keep["rev"]):
                    continue
                if c["kind"] == "bol_drop":
                    keep["drop"] = DATE(c["corrected"])
                    keep["tank"] = int(c["tank"]) if c["tank"] else None
                else:
                    f = BOL_FIELDS[c["field"]]
                    if not same(keep[f], c["original"]):
                        continue
                    if c["field"] == "site":     # the tank it is taken out of is also marked
                        t = self.tank_for(keep["site"], fuel(keep["product"]))
                        keep["was"] = self.unit_of(keep["site"], t) if t else None
                    keep[f] = type(keep[f])(c["corrected"])
                keep["ids"].add(c["corr_id"])
                self.where_from[c["corr_id"]] = keep["src"]
            t = keep["tank"] or self.tank_for(keep["site"], fuel(keep["product"]))
            keep["load"] = unstamp(keep["load_at"])
            if t is None or (keep["site"], t) not in self.tanks:
                self.note("Could not be matched", keep["load"].date(), keep["site"], "Bill of lading",
                          "No tank at this site holds this product. Not counted.", keep["net"], keep["src"],
                          reference=keep["ref"])
                continue
            bills[self.unit_of(keep["site"], t)].append(keep)

        drops = defaultdict(dict)             # unit -> {start: drop}
        for r in self.con.execute("SELECT * FROM deliveries ORDER BY start_at"):
            if (r["site"], r["tank"]) not in self.tanks:
                continue
            a, b = (self.gallons_at(r["site"], r["tank"], r[h]) for h in ("start_ht", "end_ht"))
            q = r["end_gal"] - r["start_gal"] if a is None else b - a
            u = self.unit_of(r["site"], r["tank"])
            d = drops[u].setdefault(r["start_at"], dict(
                start=unstamp(r["start_at"]), end=unstamp(r["end_at"]), gal=0.0, bill=None,
                src="%s: %s" % (r["file"], r["member"])))
            d["gal"] += q
        moved = [c for c in self.corr if c["kind"] == "transfer"]
        for u in self.units:
            dl = list(drops[u].values())
            for c in moved:                   # a transfer shows on the console as a delivery
                if u == self.unit_of(c["to_site"], int(c["to_tank"])):
                    for d in dl:
                        if d["start"].date() == DATE(c["date"]) and abs(d["gal"] - float(c["corrected"])) < 100:
                            d["bill"] = c["corr_id"]
                            break
            match([b for b in bills[u] if not b["drop"]], [d for d in dl if not d["bill"]])
            for d in dl:
                if not d["bill"]:
                    self.note("Could not be matched", d["start"].date(), u[0], "T%s" % u[1],
                              "Console shows a delivery of about %s gal at %s with no bill of lading. Not counted as a"
                              " receipt." % (format(d["gal"], ",.0f"), d["start"].strftime("%H:%M")), d["gal"], d["src"])
            for b in bills[u]:
                self._receive(u, b)

    def _receive(self, u, b):
        day, where = b["drop"], "T%s" % u[1]
        if day is None and b.get("match"):
            day = b["match"]["end"].date()
        load = b["load"].date()
        if day is None:
            last = self.last_poll.get(u[0])
            if last is None or b["load"] + DROP_WINDOW > last:
                self.note("Not yet in the tank", load, u[0], where,
                          "Left the rack %s. No delivery on the console yet. Not counted." % ust(b["load_at"]),
                          b["net"], b["src"], reference=b["ref"])
            else:
                self.note("Could not be matched", load, u[0], where,
                          "Left the rack %s. The console shows no such delivery here. Not counted." % ust(b["load_at"]),
                          b["net"], b["src"], reference=b["ref"])
            return
        self.receipts[u, day] += b["net"]
        self.rec_ids[u, day] |= b["ids"]
        for i in b["ids"]:
            self.used[i].append((u, day, b["net"]))
            if b.get("was") and b["was"] != u:
                self.used[i].append((b["was"], day, -b["net"]))
                self.rec_ids[b["was"], day].add(i)
        if day.isoformat()[:7] != load.isoformat()[:7]:
            self.note("Not yet in the tank", load, u[0], where,
                      "Left the rack %s, dropped %s. Counts in the later month." % (ust(b["load_at"]), us(day)),
                      b["net"], b["src"], reference=b["ref"])
        m = b.get("match")
        if m and abs(b["gross"] - m["gal"]) > max(150, 0.06 * b["gross"]):
            self.note("Note", day, u[0], where, "Bill says %s gal gross; the console measured %s. Sales during the drop"
                      " account for some of this." % (format(b["gross"], ",.0f"), format(m["gal"], ",.0f")),
                      b["gross"] - m["gal"], b["src"], reference=b["ref"])

    # ------------------------------------------------------------ other movements
    def _others(self):
        self.other = defaultdict(float)
        self.oth_ids = defaultdict(set)
        for c in self.corr:
            if c["kind"] not in ("meter_test", "transfer"):
                continue
            s, t, d = c["site"], int(c["tank"]), DATE(c["date"])
            net = float(c["corrected"]) * self.factor(s, t, d)
            moves = [((s, t), net)]
            if c["kind"] == "transfer":
                moves = [((s, t), -net), ((c["to_site"], int(c["to_tank"])), net)]
            for key, q in moves:
                u = self.unit_of(*key)
                self.other[u, d] += q
                self.oth_ids[u, d].add(c["corr_id"])
                self.used[c["corr_id"]].append((u, d, q))

    # ------------------------------------------------------------ a month
    def month(self, month, quiet=False):
        """Everything on the report for one month, from the records as they stand now."""
        first, end = month_days(month)
        closures = {m: s for m, s in self.closed.items() if m < month}
        if not quiet:
            self.notes = [n for n in self.notes if not n.get("from_sales")]
            for k in [c["corr_id"] for c in self.corr if c["kind"] == "meter_change"]:
                self.used[k] = []
            mark = len(self.notes)
        sales, sale_ids = self.sales(closures, quiet)
        if not quiet:
            for n in self.notes[mark:]:
                n["from_sales"] = True
        summary, daily, bases = [], [], {}
        for u, tanks in self.units.items():
            frozen = {m: s["units"].get("|".join(u)) for m, s in closures.items()}
            good = sorted(d for (x, d) in self.phys if x == u and not self._after_close(d, frozen))
            before = [d for d in good if d < first]
            inside = [d for d in good if first <= d <= end]
            product = self.tanks[u[0], tanks[0]]["product"]
            row = dict(site=u[0], name=self.sites.get(u[0], ""), tank=u[1], product=product,
                       opening=None, receipts=None, sales=None, other=None, book=None,
                       physical=None, variance=None, limit=None, result="No readings", corrected="", note="")
            summary.append(row)
            if not before and not inside:
                continue
            if before:
                start, remarks = before[-1], []
                if start != first - ONE:
                    remarks.append("Opens with the reading of %s" % us(start))
            else:
                start, inside = inside[0], inside[1:]
                remarks = ["First reading on file is %s; opens there" % us(start)]
            bases["|".join(u)] = start.isoformat()
            opening, ids = self.phys[u, start][0], set(self.phys[u, start][1])
            carried = set(ids)         # corrections the opening figure of the day rests on
            run, tot = opening, dict(receipts=0.0, sales=0.0, other=0.0)
            close = inside[-1] if inside else None
            d = start + ONE
            while d <= min(end, self.maxday):
                k = (u, d)
                day = dict(date=d.isoformat(), site=u[0], tank=u[1], product=product, opening=round(run, 1),
                           receipts=round(self.receipts.get(k, 0), 1), sales=round(sales.get(k, 0), 1),
                           other=round(self.other.get(k, 0), 1), physical=None, variance=None)
                day["book"] = round(day["opening"] + day["receipts"] - day["sales"] + day["other"], 1)
                di = carried | self.rec_ids.get(k, set()) | sale_ids.get(k, set()) | self.oth_ids.get(k, set())
                txt = []
                if k in self.phys and (close and d <= close):
                    day["physical"], pi = self.phys[k][0], self.phys[k][1]
                    day["variance"] = round(day["physical"] - day["book"], 1)
                    di = di | pi
                    run, carried = day["physical"], set(pi)
                else:
                    txt.append("No reading; carried to the next good reading")
                    run, carried = day["book"], set(di)
                if self.unread.get(k):
                    txt.append("Disp %s not read; those sales fall on the next reading, so read this variance"
                               " with it" % ", ".join(sorted(self.unread[k])))
                if self.caught_up.get(k):
                    txt.append("Disp %s: sales include the day(s) not read" % ", ".join(sorted(self.caught_up[k])))
                if close and d <= close:
                    ids |= di
                    for f in tot:
                        tot[f] += day[f]
                elif close or d.isoformat()[:7] == month:
                    txt.append("not in this month's totals")
                day["corrected"], day["note"] = "Y" if di else "", ". ".join(txt)
                day["ids"] = sorted(di)
                daily.append(day)
                d += ONE
            if not close:
                row.update(opening=opening, note="; ".join(remarks))
                continue
            row.update({f: round(v, 1) for f, v in tot.items()})
            row.update(opening=opening, physical=self.phys[u, close][0])
            row["book"] = round(opening + row["receipts"] - row["sales"] + row["other"], 1)
            row["variance"] = round(row["physical"] - row["book"], 1)
            row["limit"] = round(TEST_PCT * row["sales"] + TEST_GAL, 1)
            row["result"] = "Pass" if abs(row["variance"]) <= row["limit"] else "Fail"
            if self.maxday < end:
                row["result"] = "Not complete"
                remarks.append("Readings to %s only" % us(close))
            elif close < end:
                remarks.append("No reading at month end; closes with %s" % us(close))
            if self.unread.get((u, close)):
                remarks.append("Disp %s not read on the closing day; its sales fall in the next month"
                               % ", ".join(self.unread[u, close]))
            row["corrected"] = "Y" if ids else ""
            row["note"] = "; ".join(remarks)
            row["ids"] = sorted(ids)
            bases["|".join(u)] = close.isoformat()
        summary.sort(key=lambda r: (r["site"], r["tank"]))
        daily.sort(key=lambda r: (r["site"], r["tank"], r["date"]))
        nozzles = {}
        for n, v in self.nozzle.items():
            frozen = {m: s["nozzles"].get("|".join(n)) for m, s in closures.items()}
            ok = [d for d in v if d <= end and not self._after_close(d, frozen)]
            # sales count only up to the unit's closing reading, so the base can be no later
            lim = [DATE(bases["|".join(u)]) for u in self._nozzle_units(n) if "|".join(u) in bases]
            ok = [d for d in ok if not lim or d <= min(lim)]
            if ok:
                nozzles["|".join(n)] = max(ok).isoformat()
        return dict(month=month, through=min(end, self.maxday).isoformat(), complete=self.maxday >= end,
                    summary=summary, daily=daily, units=bases, nozzles=nozzles,
                    exceptions=[] if quiet else self._exceptions(month, summary, daily))

    # ------------------------------------------------------------ exceptions
    def _exceptions(self, month, summary, daily):
        first, end = month_days(month)
        rows = []

        def add(n, **kw):
            r = dict(category="", site="", where="", date="", reference="", detail="", original="",
                     corrected="", gallons=None, reason="", entered="", source="")
            r.update({k: v for k, v in n.items() if k in r})
            r.update(kw)
            if r["gallons"] is not None:
                r["gallons"] = round(r["gallons"], 1)
            rows.append(r)

        for n in self.notes:
            if n["day"] <= end and n["last"] >= first:
                add(n, date=n["day"].isoformat())
        for site, where, d0, d1, loss, n in idle(daily):
            add({}, category="Loss while idle", site=site, where="T" + where, date=d0, gallons=loss,
                detail="Nothing sold or received from %s to %s, yet the tank went down %.0f gal (%.1f a day). A tank at"
                       " rest should hold steady. Treat as a possible release." % (
                           us(DATE(d0)), us(DATE(d1)), -loss, -loss / n))
        for r in self.con.execute("SELECT r.*, f.loaded_at FROM rejects r JOIN files f USING (file_id)"):
            if r["loaded_at"][:10] >= first.isoformat():
                add({}, category="Record not used", detail="Rejected when loaded: %s: %s" % (r["reason"], r["content"]),
                    source="%s line %s" % (r["file"], r["line"]))
        for c in self.corr:
            hits = self.used.get(c["corr_id"], [])
            here = [h for h in hits if first <= h[1] <= end]
            title, where = KINDS[c["kind"]][1], ""
            if c["disp"]:
                where = "Disp %s %s" % (c["disp"], c["grade"])
            units = sorted({h[0] for h in (here or hits)})
            where = where or ", ".join("S%s T%s" % u for u in units)
            if hits and not here:
                continue
            if not hits:
                if (c["date"] or first.isoformat()) > end.isoformat():
                    continue
                add({}, category="Correction not applied", site=c["site"], where=where,
                    date=c["date"], reference="%s  %s %s" % (c["corr_id"], c["record"], c["product"]),
                    detail=title + ". The record it was entered against has changed or is not in use. Review it.",
                    original=c["original"], corrected=c["corrected"], reason=c["reason"] + " EVIDENCE: " + c["evidence"],
                    entered="%s, %s" % (c["entered_by"], c["entered_at"]))
                continue
            gal = None if c["kind"] in ("totalizer",) else here[-1][2]
            if c["kind"] == "transfer":
                gal = max(h[2] for h in here)
            elif c["kind"] == "bol_value" and gal is not None:
                gal = abs(gal)
            extra = ""
            if c["kind"] == "console_capacity":
                extra = ". %d readings, %s to %s; gallons shown are the change to the last of them" % (
                    len(here), us(here[0][1]), us(here[-1][1]))
            add({}, category="Correction applied", site=c["site"] or here[0][0][0], where=where,
                date=here[0][1].isoformat(),
                reference=("%s  %s %s" % (c["corr_id"], c["record"], c["product"])).strip(),
                detail=title + (" (%s)" % c["field"] if c["field"] else "") + extra,
                original=c["original"], corrected=c["corrected"], gallons=gal,
                reason=c["reason"] + " EVIDENCE: " + c["evidence"],
                source=self.where_from.get(c["corr_id"], "Service ticket only; see evidence"),
                entered="%s, %s" % (c["entered_by"], c["entered_at"]))
        order = ["Closed month changed", "Loss while idle", "Correction not applied", "Check the console",
                 "Could not be matched", "Gap", "Not yet in the tank", "Record not used", "Correction applied", "Note"]
        rows.sort(key=lambda r: (order.index(r["category"]), r["site"], r["date"], r["where"], r["reference"]))
        return rows

    def closed_changes(self):
        """Closed months that would come out differently on the records held now."""
        out = []
        for m, snap in self.closed.items():
            live = {(r["site"], r["tank"]): r for r in self.month(m, quiet=True)["summary"]}
            for r in snap["summary"]:
                n = live.get((r["site"], r["tank"]))
                if not n:
                    continue
                diff = {f: round((n[f] or 0) - (r[f] or 0), 1) for f in
                        ("opening", "receipts", "sales", "other", "book", "physical", "variance")}
                if any(diff.values()) or n["result"] != r["result"]:
                    out.append(dict(month=m, site=r["site"], tank=r["tank"], diff=diff,
                                    old=r["variance"], new=n["variance"], old_result=r["result"],
                                    new_result=n["result"]))
        return out


def idle(daily):
    """Runs of days with nothing sold and nothing received in which the tank went
    down faster than 0.2 gallon an hour."""
    out, runs = [], defaultdict(list)
    for r in daily:
        runs[r["site"], r["tank"]].append(r)
    for (site, tank), rows in runs.items():
        run = []
        for r in rows + [None]:
            quiet = r and not (r["sales"] or r["receipts"] or r["other"]) and r["physical"] is not None \
                and "not read" not in r["note"]
            if quiet:
                run.append(r)
                continue
            if len(run) >= IDLE_DAYS:
                loss = run[-1]["physical"] - run[0]["opening"]
                if loss <= -IDLE_LOSS * len(run):
                    out.append((site, tank, run[0]["date"], run[-1]["date"], loss, len(run)))
            run = []
    return out


# ---------------------------------------------------------------- bills to drops

def match(bills, drops):
    """Pairs each bill with the console delivery it must be, by gallons and time.
    Only the date is taken from the console; the quantity stays the bill's.
    Finds the assignment of least total cost in each cluster of candidates."""
    drops = sorted(drops, key=lambda d: d["start"])
    starts = [d["start"] for d in drops]
    edges = defaultdict(dict)
    for i, b in enumerate(bills):
        lo = bisect.bisect_left(starts, b["load"] - dt.timedelta(minutes=15))
        hi = bisect.bisect_right(starts, b["load"] + DROP_WINDOW)
        for j in range(lo, hi):
            off = abs(b["gross"] - drops[j]["gal"])
            if off <= max(400, 0.08 * b["gross"]):
                h = (starts[j] - b["load"]).total_seconds() / 3600
                edges[i][j] = off + 2 * h * h
    seen = set()
    back = defaultdict(list)
    for i in edges:
        for j in edges[i]:
            back[j].append(i)
    for i0 in list(edges):
        if i0 in seen:
            continue
        bs, ds, todo = {i0}, set(), [i0]
        while todo:
            for j in edges[todo.pop()]:
                if j not in ds:
                    ds.add(j)
                    for i in back[j]:
                        if i not in bs:
                            bs.add(i)
                            todo.append(i)
        seen |= bs
        bs, ds = sorted(bs), sorted(ds)
        big = 1e5
        cost = [[edges[i].get(j, big) for j in ds] + [big] * len(bs) for i in bs]
        for r, c in enumerate(assign(cost)):
            if c < len(ds) and cost[r][c] < big:
                bills[bs[r]]["match"] = drops[ds[c]]
                drops[ds[c]]["bill"] = bills[bs[r]]["bol_no"]


def assign(cost):
    """Least-cost assignment, rows <= columns (Hungarian method)."""
    n, m = len(cost), len(cost[0])
    u, v, p, way = [0.0] * (n + 1), [0.0] * (m + 1), [0] * (m + 1), [0] * (m + 1)
    for i in range(1, n + 1):
        p[0], j0 = i, 0
        least, done = [float("inf")] * (m + 1), [False] * (m + 1)
        while True:
            done[j0] = True
            i0, delta, j1 = p[j0], float("inf"), 0
            for j in range(1, m + 1):
                if not done[j]:
                    c = cost[i0 - 1][j - 1] - u[i0] - v[j]
                    if c < least[j]:
                        least[j], way[j] = c, j0
                    if least[j] < delta:
                        delta, j1 = least[j], j
            for j in range(m + 1):
                if done[j]:
                    u[p[j]] += delta
                    v[j] -= delta
                else:
                    least[j] -= delta
            j0 = j1
            if p[j0] == 0:
                break
        while j0:
            p[j0] = p[way[j0]]
            j0 = way[j0]
    out = [0] * n
    for j in range(1, m + 1):
        if p[j]:
            out[p[j] - 1] = j - 1
    return out
