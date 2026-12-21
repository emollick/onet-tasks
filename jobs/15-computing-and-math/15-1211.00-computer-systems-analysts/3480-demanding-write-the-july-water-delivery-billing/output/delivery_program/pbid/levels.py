"""From levels as sent to levels used and flow. Decides MEASURED, CORRECTED or ESTIMATED."""
import bisect
import datetime as dt

from .common import CORRECTED, ESTIMATED, MEASURED, QUARTER, hm, rounded
from .radio import GOOD, NO_READING, OUT_OF_RANGE, QUALITY, REPEAT, Reading

HALF = QUARTER / 2


def free_flow(width, ha):
    """Parshall rating, report CBH-26-014 section 3."""
    return 4 * width * ha ** (1.522 * width ** 0.026)


def share(settings, ratio):
    """Share of free flow at a submergence, Table 3, straight line between rows."""
    t = settings.submergence
    if ratio <= t[0][0]:
        return t[0][1]
    for (r1, s1), (r2, s2) in zip(t, t[1:]):
        if ratio <= r2:
            return s1 + (s2 - s1) * (ratio - r1) / (r2 - r1)
    return t[-1][1]


def line(points, t):
    """Straight line through [(time, value)], level beyond either end."""
    if t <= points[0][0]:
        return points[0][1]
    if t >= points[-1][0]:
        return points[-1][1]
    i = bisect.bisect_right([p[0] for p in points], t)
    (t1, v1), (t2, v2) = points[i - 1], points[i]
    return v1 if t2 == t1 else v1 + (v2 - v1) * ((t - t1) / (t2 - t1))


def ceil_quarter(t):
    base = t.replace(minute=t.minute // 15 * 15, second=0, microsecond=0)
    return base if base == t else base + QUARTER


def blocks(stamps):
    """Group quarter hours that follow one another: [(first, last), ...]."""
    out = []
    for t in sorted(stamps):
        if out and t - out[-1][1] == QUARTER:
            out[-1][1] = t
        else:
            out.append([t, t])
    return [tuple(b) for b in out]


def span(a, b):
    return f"{(b - a + QUARTER).total_seconds() / 3600:g} hours"


class StationMonth:
    """All the work for one station."""

    def __init__(self, number, readings, runs, visits, settings, exc, start, end):
        self.n, self.s, self.exc = number, settings, exc
        self.spells = sorted((a, b, r) for r in runs if r.station == number for a, b in r.spells)
        self.visits = sorted((v for v in visits if v.station == number), key=lambda v: v.when)
        self.r = {}
        t = ceil_quarter(start)
        while t <= end:
            self.r[t] = readings.get(t) or Reading(t)
            t += QUARTER
        self.stamps = list(self.r)
        self.first_levels()
        self.find_stuck()
        self.gauge_times()
        self.follow_gauge()
        self.fill_gaps()
        self.work_out_flow()

    # ---- step 1: level over the crest ------------------------------------------------
    def first_levels(self):
        for t, r in self.r.items():
            st = self.s.station(self.n, t)
            r.source = "logger"
            r.ok = r.qa == GOOD
            r.okb = r.qb == GOOD
            r.status = MEASURED
            if r.ok:
                r.ha = r.raw_a - (0 if r.keyed else st.depth_a)
            if r.okb and st.has_hb:
                r.hb = r.raw_b - (0 if r.keyed else st.depth_b)
            if r.retimed and (r.ok or r.okb):
                r.status = CORRECTED
                r.reasons.append("Logger clock was wrong; time taken from the receiver's clock")
            for what, attr in (("HA_OFFSET", "ha"), ("HB_OFFSET", "hb")):
                for a in self.s.adjust(self.n, t, what):
                    if getattr(r, attr) is not None:
                        setattr(r, attr, getattr(r, attr) + a["value"])
                        r.status = CORRECTED
                        r.reasons.append(f"{attr.title()} moved {a['value']:+.3f} ft: {a['reason']} ({a['by']})")
        for a in self.s.adjustments:
            if a["station"] == self.n:
                self.exc.add(self.n, a["start"], a["end"],
                             f"An adjustment is in settings/adjustments.csv: {a['what']} {a['value']:g}. {a['reason']}",
                             "Applied it.", f"For information (asked for by {a['by']})")

    # ---- step 2: a sensor that never moves -------------------------------------------
    def find_stuck(self):
        same = []
        for t in self.stamps + [None]:
            r = self.r[t] if t else None
            if r and r.ok and r.ha >= self.s.min_head and (not same or self.r[same[-1]].na == r.na) and \
                    (not same or t - same[-1] == QUARTER):
                same.append(t)
                continue
            if len(same) >= self.s.stuck:
                for q in same[1:]:
                    self.r[q].ok = False
                    self.r[q].reasons = ["Logger sent the same level without any change; sensor taken as stuck"]
                self.exc.add(self.n, same[0] - QUARTER, same[-1],
                             f"The level did not move by a thousandth of a foot for {span(same[0], same[-1])}.",
                             "Took the sensor as stuck and estimated those hours.", "Bobby: check the sensor", True)
            same = [t] if r and r.ok and r.ha >= self.s.min_head else []

    # ---- step 3: painted gauge against logger ----------------------------------------
    def gauge_times(self):
        """Which quarter hour each gauge reading belongs to."""
        for v in self.visits:
            if v.gauge is None or v.event == "NOTE":
                v.at = None
                continue
            when = v.when + (self.s.after_on if v.event == "ON" else dt.timedelta())
            v.read_at = when
            v.at = ceil_quarter(when)
            if v.event == "OFF" and v.at != when:
                v.at -= QUARTER

    def compare(self):
        """[(visit, difference)] for visits where a fair comparison can be made."""
        out, bouncing = [], []
        for v in self.visits:
            if v.at is None or v.at not in self.r or not self.r[v.at].ok or \
                    self.s.adjust(self.n, v.at, "NO_GAUGE_CHECK"):
                continue
            near = [v.at - QUARTER, v.at, v.at + QUARTER]
            near = near[1:] if v.event == "ON" else near[:2] if v.event == "OFF" else near
            level = [self.r[t].ha for t in near if t in self.r and self.r[t].ok]
            if max(level) - min(level) > self.s.steady:
                bouncing.append(v)
            else:
                out.append((v, self.r[v.at].ha - v.gauge))
        return out, bouncing

    def follow_gauge(self):
        seen, bouncing = self.compare()
        if bouncing:
            for group in self.by_spell(bouncing):
                a, b, run, _ = group[0]
                self.exc.add(self.n, a, b,
                             f"The level was jumping about during {run.order}; the painted gauge "
                             f"({', '.join(f'{v.gauge:.2f}' for _, _, _, v in group)}) and the logger catch it at different "
                             "moments." + "".join(f" Gate log: \"{v.remark}\"." for v in self.visits if v.order == run.order
                                                  and v.event == "ON" and v.remark),
                             "Worked the flow out every quarter hour and added it up. Did not move the logger to those "
                             "gauge readings.", "Bobby: for information. An average gauge reading cannot be used for this run")
        tol, n = self.s.gauge_tol, len(seen)
        i, used = 0, set()
        while i < n:
            if abs(seen[i][1]) <= tol:
                i += 1
                continue
            sign = 1 if seen[i][1] > 0 else -1
            j = i
            while j + 1 < n and seen[j + 1][1] * sign > self.s.gauge_ok:
                j += 1
            bad = [k for k in range(i, j + 1) if seen[k][1] * sign > tol]
            if len(bad) >= self.s.gauge_visits:
                k = i
                while k > 0 and k - 1 not in used and seen[k - 1][1] * sign > self.s.gauge_ok:
                    k -= 1
                used.update(range(k, j + 1))
                self.correct(seen, k, j)
            else:
                v, d = seen[i]
                self.exc.add(self.n, v.when, v.when,
                             f"One gauge reading does not fit: {v.gauge:.2f} ft written, logger {v.gauge + d:.2f} ft and "
                             "steady" + (f" ({v.order})" if v.order else "") + ". The readings before and after it agree.",
                             "Kept the logger. One odd reading does not move it.",
                             "Front desk: check the paper book, it may be a slip of the pen or a keying mistake")
                j = i
            i = j + 1

    def by_spell(self, visits):
        groups = {}
        for v in visits:
            for a, b, run in self.spells:
                if a <= v.at - HALF and v.at - HALF <= b:
                    groups.setdefault(a, []).append((a, b, run, v))
                    break
        return list(groups.values())

    def step_between(self, t1, t2, size):
        """A jump of about 'size' in the level between two visits that is not a gate being moved."""
        gates = [x for a, b, _ in self.spells for x in (a, b)]
        stamps = [t for t in self.stamps if t1 < t <= t2 and self.r[t].ok]
        best = None
        for p, q in zip(stamps, stamps[1:]):
            if any(p - 2 * QUARTER <= g <= q + QUARTER for g in gates):
                continue
            d = self.r[q].ha - self.r[p].ha
            if d * size > 0 and abs(d - size) <= max(0.015, 0.3 * abs(size)) and (
                    best is None or abs(d - size) < abs(best[1] - size)):
                best = (q, d)
        return best[0] if best else None

    def correct(self, seen, i, j):
        """Make the logger follow the painted gauge from visit i to visit j."""
        points, steps = [], []          # points: (time, amount to take off)
        before = seen[i - 1] if i > 0 else None
        after = seen[j + 1] if j + 1 < len(seen) else None
        chain = ([before] if before else []) + seen[i:j + 1] + ([after] if after else [])
        value = lambda x: 0.0 if x is before or x is after else x[1]
        for k, x in enumerate(chain):
            t = x[0].at
            if k:
                p = chain[k - 1]
                change = value(x) - value(p)
                if abs(change) >= 0.04:
                    q = self.step_between(p[0].at, t, change)
                    if q:
                        points += [(q - QUARTER, value(p)), (q - QUARTER + dt.timedelta(seconds=1), value(x))]
                        steps.append(q - QUARTER)
            points.append((t, value(x)))
        start = before[0].at + QUARTER if before else self.stamps[0]
        stop = after[0].at if after else self.stamps[-1]
        if before and steps and steps[0] < seen[i][0].at:
            start = steps[0] + QUARTER
        if after and steps and steps[-1] >= seen[j][0].at:
            stop = steps[-1]
        biggest = 0
        for t in self.stamps:
            r = self.r[t]
            if start <= t <= stop and r.ok:
                d = line(points, t)
                if abs(d) < 0.0005:
                    continue
                biggest = max(biggest, abs(d))
                r.ha -= d
                r.status = CORRECTED
                r.reasons.append(f"Logger read {abs(d):.3f} ft {'high' if d > 0 else 'low'} against the painted gauge; "
                                 "moved to the gauge")
        d1, d2 = seen[i][1], seen[j][1]
        clean = [v for v in self.visits if v.event == "NOTE" and v.when <= stop + 2 * QUARTER
                 and seen[j][0].when <= v.when]
        runs = [r.order for a, b, r in self.spells if a < stop and b > start - QUARTER]
        self.exc.add(self.n, start - QUARTER, stop,
                     f"The logger moved away from the painted gauge: {abs(d1):.2f} ft {'high' if d1 > 0 else 'low'} at the "
                     f"{hm(seen[i][0].when)} visit, {abs(d2):.2f} ft {'high' if d2 > 0 else 'low'} at {hm(seen[j][0].when)}."
                     + (f" It ended with: \"{clean[0].remark}\" ({hm(clean[0].when)})." if clean else "")
                     + (" It had not come back by the last visit." if not after else ""),
                     "Went by the painted gauge. Took the difference off the logger, sliding from one visit to the next. "
                     "Marked CORRECTED." + (f" Runs: {', '.join(runs)}." if runs else ""),
                     "Bobby: " + ("clean it again before it builds up" if clean else "check and clean the sensor, or see "
                                  "whether it has been moved"))

    # ---- step 4: quarter hours with no valid level -------------------------------------
    def interval(self, t):
        """The stretch between gate movements that holds most of quarter hour t: (from, to, run, minutes open)."""
        a0 = t - QUARTER
        best = None
        for a, b, run in self.spells:
            over = min(b, t) - max(a, a0)
            if over > dt.timedelta() and (best is None or over > best[3]):
                best = (a, b, run, over)
        if best:
            return best
        lo = max([b for a, b, _ in self.spells if b <= a0], default=self.stamps[0] - QUARTER)
        hi = min([a for a, b, _ in self.spells if a >= t], default=self.stamps[-1])
        return lo, hi, None, dt.timedelta()

    def anchors(self, a, b, run):
        """Everything known about the level between two gate movements: [(time, ha, ratio, what)]."""
        pts = []
        lead = QUARTER if run else 2 * QUARTER      # skip the quarter hour in which the gate moved
        i, j = bisect.bisect_left(self.stamps, a + lead + QUARTER), bisect.bisect_right(self.stamps, b)
        for t in self.stamps[i:j]:
            r = self.r[t]
            if r.ok:
                ratio = r.hb / r.ha if r.okb and r.hb is not None and r.ha >= self.s.min_head else None
                pts.append((t - HALF, r.ha, ratio, "logger"))
        if run:
            for v in self.visits:
                if v.at is None or not a <= v.when <= b or v.at not in self.r or self.r[v.at].ok:
                    continue
                when = min(v.read_at, b)
                if v.moved:
                    earlier = [p for p in pts if p[0] < when]
                    if earlier:
                        pts.append((when - dt.timedelta(seconds=1), max(earlier)[1], None, "held"))
                pts.append((when, v.gauge, None, "gauge"))
                pts.sort(key=lambda p: p[0])
        return sorted(pts, key=lambda p: p[0])

    def fill_gaps(self):
        cache = {}
        for t in self.stamps:
            r = self.r[t]
            st = self.s.station(self.n, t)
            need_b = st.has_hb and r.hb is None
            if r.ok and not need_b:
                continue
            a, b, run, over = self.interval(t)
            if (a, b) not in cache:
                cache[(a, b)] = self.anchors(a, b, run)
            pts = cache[(a, b)]
            middle = (max(a, t - QUARTER) + (min(b, t) - max(a, t - QUARTER)) / 2)
            why = r.reasons if r.reasons and not r.ok else []
            what = {REPEAT: "Sensor did not answer; the logger repeated its last good level",
                    OUT_OF_RANGE: "Logger sent a level outside the sensor's range",
                    NO_READING: "Logger had no reading", None: "Nothing received from the logger"}.get(r.qa)
            if r.ok:
                what = "No Hb reading"
            why = why + ([what] if what and not why else [])
            r.status = ESTIMATED
            ratios = [(p[0], p[2]) for p in pts if p[2] is not None]
            if not r.ok and pts:
                r.ha = line([(p[0], p[1]) for p in pts], middle)
                r.source = self.evidence(pts, middle)
                why.append({"logger": "straight line between logger readings before and after",
                            "held": "held at the last level until the gate was moved at the next visit",
                            "gauge": "painted gauge readings in the gate log"}[r.source])
                if not run:
                    why[-1] += ", no run open"
            elif not r.ok and run:
                r.ha, r.from_order, r.source = None, True, "order"
                r.flow = run.rate / self.s.mi_per_cfs * (over / QUARTER)
                why.append("no reading and no gauge, so the ORDERED rate was used. This is not a measurement")
            elif not r.ok:
                r.ha, r.flow, r.source = None, 0.0, "closed"
                why.append("gate closed in the gate log, taken as no flow")
            if st.has_hb and r.ha is not None and r.hb is None:
                r.hb = r.ha * line(ratios, middle) if ratios else None
                if not ratios and r.ha >= self.s.min_head:
                    why.append("no Hb to go by, taken as free flow")
            r.reasons = why
            r.part = over / QUARTER if run else 1.0

    @staticmethod
    def evidence(pts, t):
        before = [p for p in pts if p[0] <= t]
        after = [p for p in pts if p[0] > t]
        near = {p[3] for p in before[-1:] + after[:1]}
        if "held" in near and after and after[0][3] == "held":
            return "held"
        return "gauge" if "gauge" in near else "logger"

    # ---- step 5: flow ------------------------------------------------------------------
    def work_out_flow(self):
        self.drowned, self.backed = [], []
        for t in self.stamps:
            r = self.r[t]
            st = self.s.station(self.n, t)
            for x in ("ha", "hb"):
                if getattr(r, x) is not None:
                    setattr(r, x, round(getattr(r, x), 3) + 0.0)
            typed = self.s.adjust(self.n, t, "FLOW_CFS")
            if typed:
                r.flow, r.status, r.source, r.from_order = typed[-1]["value"], ESTIMATED, "by hand", False
                r.reasons = [f"Flow entered by hand: {typed[-1]['reason']} ({typed[-1]['by']})"]
                continue
            if r.flow is not None:
                r.flow = round(r.flow, 3)
                continue
            if r.ha < self.s.min_head:
                r.flow = 0.0
                continue
            r.flow = free_flow(st.width, r.ha)
            if st.has_hb and r.hb is not None:
                ratio = r.hb / r.ha
                if ratio > self.s.submergence[-1][0]:
                    self.drowned.append(t)
                elif ratio > self.s.submergence[0][0]:
                    self.backed.append(t)
                r.flow *= share(self.s, ratio)
            part = r.part if r.status == ESTIMATED and not r.ok else 1.0
            if part < 1:
                r.flow *= part
                r.reasons.append(f"gate open {part * 15:.0f} of the 15 minutes")
            r.flow = round(r.flow, 3)
        self.estimate_drowned()

    def estimate_drowned(self):
        """Above the end of the submergence table the flume does not measure."""
        top = self.s.submergence[-1][0]
        for a, b in blocks(self.drowned):
            hour = dt.timedelta(hours=1)
            run = self.interval(a + (b - a) / 2)[2] if self.interval(a)[2] is None else self.interval(a)[2]
            meters = [(v.when, v.meter) for v in self.visits if v.meter is not None
                      and a - QUARTER - hour <= v.when <= b + hour]
            for t in self.stamps[self.stamps.index(a):self.stamps.index(b) + 1]:
                r = self.r[t]
                r.status = ESTIMATED
                ratio = r.hb / r.ha
                why = f"Flume under water (Hb/Ha {ratio:.2f}, rating ends at {top:.2f})"
                if meters:
                    r.flow = round(line(meters, t - HALF), 3)
                    r.source = "current meter"
                    why += "; flow from the zanjeros' current meter readings"
                else:
                    r.source = "table end"
                    why += f"; used the last row of the table, so the flow is likely lower than this"
                r.reasons = [x for x in r.reasons if "Logger" in x] + [why]
            if run is None and not meters and b - a < hour:
                continue                  # a few minutes of draining after a gate closes
            self.exc.add(self.n, a - QUARTER, b,
                         f"Water backed up through the flume for {span(a, b)}. Hb was more than {top:.0%} of Ha, past the "
                         "end of the flume company's table, so the flume was not measuring."
                         + (f" Run {run.order}." if run else ""),
                         ("Used the current meter readings in the gate log ("
                          + ", ".join(f"{v:.1f} cfs {hm(t)}" for t, v in meters) + "). " if meters else
                          "No current meter reading in the gate log. Used the last row of the table, which gives too much "
                          "rather than too little. ") + "Marked ESTIMATED.",
                         "Bobby: " + ("confirm the estimate" if meters else "any other evidence of the flow?")
                         + ". Keep boards out of the ditch below while a run is open", bool(run))
        if self.backed:
            by = {}
            for t in self.backed:
                run = self.interval(t)[2]
                if run:
                    by.setdefault(run.order, []).append(t)
            by = {k: v for k, v in by.items() if len(v) >= 4}
            if by:
                cut = []
                for k, ts in by.items():
                    full = sum(free_flow(self.s.station(self.n, t).width, self.r[t].ha) for t in ts)
                    cut.append((k, 100 * (1 - sum(self.r[t].flow for t in ts) / full)))
                all_t = [t for v in by.values() for t in v]
                self.exc.add(self.n, min(all_t) - QUARTER, max(all_t),
                             "Water below the flume was high enough to hold the flow back (Hb more than 70% of Ha).",
                             "Took off the flume company's allowance: " + ", ".join(f"{k} {c:.0f}%" for k, c in cut)
                             + ". Still MEASURED.",
                             "Bobby: moss or check boards below the flume. It gets worse until the ditch is cleared")

    def report_gaps(self, first, last):
        """One exception for each stretch without a valid level."""
        names = {REPEAT: "The sensor stopped answering and the logger kept sending its last good level",
                 OUT_OF_RANGE: "The logger sent a level outside the sensor's range",
                 NO_READING: "The logger had no readings", None: "Nothing was received from the logger"}
        singles, groups = [], []
        lost = [t for t in self.stamps if first < t <= last and not self.r[t].ok
                and not (self.r[t].qa == GOOD)]
        for a, b in blocks(lost):
            ts = self.stamps[self.stamps.index(a):self.stamps.index(b) + 1]
            (singles if len(ts) <= 2 and self.r[a].qa == OUT_OF_RANGE else groups).append(ts)
        if singles:
            all_t = [t for ts in singles for t in ts]
            self.exc.add(self.n, all_t[0] - QUARTER, all_t[-1],
                         f"The logger sent a level outside the sensor's range {len(all_t)} times, a quarter hour or two "
                         "at a time: " + ", ".join(hm(t) for t in all_t) + ".",
                         "Drew a straight line across each one. Marked ESTIMATED.",
                         "Bobby: look at the Ha sensor and its cable if it keeps happening")
        for ts in groups:
            kinds = []
            for t in ts:
                if self.r[t].qa not in kinds:
                    kinds.append(self.r[t].qa)
            a, b = ts[0], ts[-1]
            runs = list(dict.fromkeys(x[2] for x in map(self.interval, ts) if x[2]))
            notes = [v for v in self.visits if v.event in ("NOTE", "CHECK", "OFF") and v.remark
                     and a - QUARTER <= v.when <= b + 2 * QUARTER]
            used = []
            for t in ts:
                x = self.r[t]
                label = {"logger": "a straight line between good readings" if x.flow or runs else
                         "no flow, as before and after", "gauge": "the painted gauge readings",
                         "held": "the last good level up to the visit when the gate was moved",
                         "order": "THE ORDERED RATE (not a measurement)", "closed": "no flow, gate closed",
                         "current meter": "current meter readings", "table end": "the end of the flume table",
                         "by hand": "a flow entered in settings/adjustments.csv"}[x.source]
                if label not in used:
                    used.append(label)
            worst = max((self.estimated_percent(r) for r in runs), default=0)
            self.exc.add(self.n, a - QUARTER, b,
                         "; then ".join(names[k] if i == 0 else names[k][0].lower() + names[k][1:]
                                        for i, k in enumerate(kinds)) + f" ({span(a, b)})."
                         + (f" Runs affected: {', '.join(r.order for r in runs)}." if runs else " No run was open.")
                         + (" Gate log: " + "; ".join(f"\"{v.remark}\"" for v in notes) + "." if notes else ""),
                         "Filled in with " + ", then ".join(used) + ". Marked ESTIMATED.",
                         "Bobby: " + ("confirm the estimate" if worst > self.s.estimated_run else "for information"),
                         worst > self.s.estimated_run)

    def estimated_percent(self, run):
        bad = sum((min(b, t) - max(a, t - QUARTER)).total_seconds() / 3600 for a, b in run.spells
                  for t in self.r if min(b, t) > max(a, t - QUARTER) and self.r[t].status == ESTIMATED)
        return 100 * bad / run.hours
