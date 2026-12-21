#!/usr/bin/env python3
"""
HF60 pool simulation - Harlem River Biomedical Services

What it does: plays the HF60 pool forward one request, one van run and one bench job at a
time, many times over, and reports how often each option meets the co-op service level.

    python hf60_sim.py                       every mix of options inside the budget, plus back-test
    python hf60_sim.py --try 15 1 0 0        one mix: units, agency techs, Saturdays (0/1), extra van (0/1)
    python hf60_sim.py --quick               same as the first, 200 winters instead of 2,000
    python hf60_sim.py --no-backtest         skip the comparison with past winters
    python hf60_sim.py --stress              also re-run the leading mixes under what-if conditions (up to an hour)

Everything you are likely to change is in settings.ini. Needs Python 3.9+, pandas, numpy, openpyxl.
"""
import argparse, configparser, heapq, math, os, re, sys, time, copy
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
DAY = 1440  # everything inside the simulation is in minutes
TAIL = pd.Timedelta(days=21)  # keep running three weeks past the season so late units finish and are timed properly


# ---------------------------------------------------------------------------------- settings
def load_settings(path=None):
    cp = configparser.ConfigParser()
    if not cp.read(path or HERE / "settings.ini"):
        sys.exit("settings.ini not found next to hf60_sim.py")
    return cp


def hm(text):
    h, m = text.split(":")
    return int(h) * 60 + int(m)


def ints(text):
    return [int(x) for x in text.split(",") if x.strip()]


def holidays(y0, y1):
    """Days the bench and van are closed. Deliveries still go."""
    out = set()
    for y in range(y0, y1 + 1):
        out |= {pd.Timestamp(y, 12, 25), pd.Timestamp(y, 1, 1), pd.Timestamp(y, 7, 4)}
        d = pd.Timestamp(y, 9, 1);  out.add(d + pd.Timedelta(days=(0 - d.dayofweek) % 7))        # Labor Day
        d = pd.Timestamp(y, 11, 1); out.add(d + pd.Timedelta(days=(3 - d.dayofweek) % 7 + 21))   # Thanksgiving
        d = pd.Timestamp(y, 5, 31); out.add(d - pd.Timedelta(days=d.dayofweek))                  # Memorial Day
    return out


# ---------------------------------------------------------------------------------- read the exports
CUST = {"inwood": "H03", "cosmas": "H07", "gramercy": "H04", "st": "H01", "convent": "N03", "queensboro": "H05",
        "morningside": "H02", "astoria": "N04", "tremont": "H06", "dyckman": "H08", "riverside": "N01",
        "claremont": "N02", "holy": "N05", "pelham": "N06"}


class Data:
    """The five exports, cleaned, plus everything the simulation draws from."""

    def __init__(self, cp):
        self.cp = cp
        f = cp["files"]
        folder = Path(f["input_folder"])
        folder = folder if folder.is_absolute() else HERE / folder
        self.orders = pd.read_csv(folder / f["orders"], parse_dates=["requested", "first_delivery"])
        self.moves = pd.read_csv(folder / f["unit_moves"], parse_dates=["delivered", "called_off", "picked_up", "docked"])
        self.bench = pd.read_csv(folder / f["bench_log"], parse_dates=["received", "parts_in", "started", "finished", "released"])
        t = pd.read_excel(folder / f["turndown_log"], sheet_name=0)
        t["ts"] = pd.to_datetime(t["Date"].dt.strftime("%Y-%m-%d") + " " + t["Time"].str.upper(), format="%Y-%m-%d %I:%M%p")
        reg = pd.read_excel(folder / f["register"], header=2)
        reg.columns = ["serial", "mfr", "model", "in_service", "po", "cost", "status", "notes"]
        self.register, self.turndowns = reg, t
        self.closed = [x.strip() for x in cp["season"]["closed_members"].split(",") if x.strip()]
        self.asof = pd.Timestamp(cp["season"]["export_date"]) + pd.Timedelta(hours=23, minutes=59)
        self.hol = holidays(2023, 2035)
        self._demand()
        self._stays()
        self._bench_times()
        self._van()

    # ---- what was asked for, counted the way the agreement counts it (Art. 1.6, 1.7)
    def _demand(self):
        o, t = self.orders.copy(), self.turndowns
        def who(w):
            for k, v in CUST.items():
                if w.lower().startswith(k):
                    return v
            raise ValueError(f"Turndown log: do not know who '{w}' is - add them to CUST in hf60_sim.py")
        t["cust"] = t["Who"].map(who)
        note = t["Notes"].fillna("")
        t["callback"] = note.str.contains(r"\d(?:nd|rd|th) call|same need|same pt|still short|still looking|again|calling back", case=False)
        o["callback"] = o["order_note"].fillna("").str.contains(r"turndown|we were short|short on", case=False)
        cb_sent = set(map(tuple, t.loc[t.callback & (t.Sent > 0), ["cust", "ts"]].values.tolist()))
        in_log = np.array([(c, r) in cb_sent for c, r in zip(o.cust_id, o.requested)])
        o["callback"] = o["callback"].to_numpy() | in_log
        self.orders = o
        a = o.loc[~o.callback, ["requested", "cust_id", "units_shipped"]].set_axis(["ts", "cust", "ontime"], axis=1)
        b = t.loc[~t.callback, ["ts", "cust", "Short"]].set_axis(["ts", "cust", "short"], axis=1)
        need = pd.concat([a, b]).fillna(0).groupby(["ts", "cust"], as_index=False).sum().sort_values("ts")
        need["n"] = (need.ontime + need.short).astype(int)
        need["hosp"] = need.cust.str.startswith("H")
        self.need = need
        # callbacks: of every unit we turned away, how many were asked for again (next day, as a rule)
        asked_again = t.loc[t.callback, "Asked for"].sum() + o.loc[o.callback & ~in_log, "units_shipped"].sum()
        self.p_callback = float(asked_again / t["Short"].sum())

        # daily request rates by month: hospitals by calendar month, nursing homes winter / rest of year
        n = need[~need.cust.isin(self.closed)].copy()
        days = pd.date_range(need.ts.min().normalize().replace(day=1), self.asof.normalize())
        n["day"] = n.ts.dt.normalize()
        winters = ints(self.cp["season"]["demand_winters"])
        ok = [d for d in days if d.month not in (12, 1, 2) or (d.year if d.month == 12 else d.year - 1) in winters]
        okset = set(ok)
        n = n[n.day.isin(okset)]
        idx = pd.Series(1, index=pd.DatetimeIndex(ok))
        H, S = n[n.hosp], n[~n.hosp]
        self.rate_h = {m: len(H[H.ts.dt.month == m]) / max(1, (idx.index.month == m).sum()) for m in range(1, 13)}
        wint = idx.index.month.isin([12, 1, 2]); sw = S.ts.dt.month.isin([12, 1, 2])
        self.rate_s = {m: (sw.sum() / wint.sum()) if m in (12, 1, 2) else ((~sw).sum() / (~wint).sum()) for m in range(1, 13)}
        hw = H.ts.dt.month.isin([12, 1, 2])
        self.size_h = {m: H[hw if m in (12, 1, 2) else ~hw].n.to_numpy() for m in range(1, 13)}
        self.size_s = {m: S.n.to_numpy() for m in range(1, 13)}
        dow = H.groupby(H.ts.dt.dayofweek).size() / pd.Series(idx.index.dayofweek).value_counts().sort_index()
        # weight by rate so the season does not bias it
        self.dow = (dow / dow.mean()).reindex(range(7)).to_numpy()
        self.tod = (need.ts.dt.hour * 60 + need.ts.dt.minute).to_numpy()
        self.units_by_month = n.assign(M=n.ts.dt.to_period("M")).groupby(["M", "hosp"]).n.sum().unstack()

    # ---- how long units stay out. Only units delivered inside the export window: the older ones
    #      in the file are there because they were still out, so they run long.
    def _stays(self):
        m = self.moves
        start = self.orders.requested.min().normalize()
        m = m[(m.delivered >= start) & ~m.cust_id.isin(self.closed)].copy()
        m["days"] = (m.called_off.dt.normalize() - m.delivered.dt.normalize()).dt.days
        hosp = m.cust_id.str.startswith("H")
        co = m.called_off.dropna(); self.calloff_tod = (co.dt.hour * 60 + co.dt.minute).to_numpy()
        end = self.asof
        def km(x):
            """Length-of-stay distribution allowing for units still out on the export date."""
            obs = x.days.notna()
            length = np.where(obs, x.days, (end - x.delivered).dt.total_seconds() / 86400)
            order = np.lexsort((~obs.to_numpy(), length))
            length, obs = length[order], obs.to_numpy()[order]
            S, n, vals, pr = 1.0, len(length), [], []
            for i in range(n):
                if obs[i] or i == n - 1:
                    p = S / (n - i); S -= p; vals.append(int(round(length[i]))); pr.append(p)
            pr = np.array(pr); return np.array(vals), pr / pr.sum()
        self.stay_h, self.stay_s = km(m[hosp]), km(m[~hosp])
        wint = m.delivered.dt.month.isin([12, 1, 2]); self.stay_h_winter = km(m[hosp & wint])   # only used if hospital_stays = winter
        self.mean_stay_h, self.mean_stay_s, self.mean_stay_hw = [float((v * p).sum()) for v, p in (self.stay_h, self.stay_s, self.stay_h_winter)]
        self.lead = ((self.moves.merge(self.orders[["order_no", "requested"]], on="order_no").pipe(
            lambda d: d.delivered - d.requested)).dt.total_seconds() / 60).to_numpy()

    # ---- bench: clock time from scan-on to scan-off, because that is what ties up a tech
    def _bench_times(self):
        b = self.bench
        b["span"] = (b.finished - b.started).dt.total_seconds() / 60
        new = pd.Timestamp(self.cp["bench"]["new_procedure_from"]); self.new_proc = new
        d = b[b.span.notna()]
        turn = d[d.code == "HFTURN"]
        self.turn_old = turn[turn.started < new].span.to_numpy(); self.turn_new = turn[turn.started >= new].span.to_numpy()
        self.hands_old = turn[turn.started < new].labor_min.mean(); self.hands_new = turn[turn.started >= new].labor_min.mean()
        self.repair = d[d.code == "HFREP"].span.to_numpy()
        self.incoming = d[d.code == "HFINC"].span.to_numpy()
        self.p_fail = float(turn.remarks.fillna("").str.contains("HFREP").mean())
        r = b[(b.code == "HFREP") & b.parts_in.notna()]
        self.parts_days = (r.parts_in.dt.normalize() - r.received.dt.normalize()).dt.days.to_numpy()
        self.parts_tod = (r.parts_in.dt.hour * 60 + r.parts_in.dt.minute).to_numpy()
        # other equipment: keep whole days together (how many jobs, when they came in, how long they took)
        oth = b[~b.code.str.startswith("HF")].copy()
        oth["span"] = oth["span"].fillna(oth["span"].median())
        oth["day"] = oth.received.dt.normalize(); oth["tod"] = oth.received.dt.hour * 60 + oth.received.dt.minute
        self.other_by_day = {k: list(zip(g.tod, g.span)) for k, g in oth.groupby("day")}
        d0 = self.orders.requested.min().normalize().replace(day=1)
        self.other_days = {w: [self.other_by_day.get(x, []) for x in pd.date_range(d0, self.asof.normalize())
                               if x.dayofweek == w and x not in self.hol] for w in range(5)}
        n = sum(len(x) for w in self.other_days.values() for x in w); k = sum(len(w) for w in self.other_days.values())
        self.other_jobs_per_day = n / k
        self.other_min_per_day = sum(s for w in self.other_days.values() for x in w for _, s in x) / k

    def _van(self):
        m = self.moves.dropna(subset=["picked_up"])
        cut = hm(self.cp["van"]["leaves_at"]); days = ints(self.cp["van"]["regular_days"])
        miss = runs = 0
        for c, p in zip(m.called_off, m.picked_up):
            d = c.normalize() + pd.Timedelta(days=0 if c.hour * 60 + c.minute < cut else 1)
            while True:
                if d.dayofweek in days and d not in self.hol:
                    runs += 1
                    if d >= p.normalize(): break
                    miss += 1
                d += pd.Timedelta(days=1)
        self.p_miss = miss / runs

    # ---- where every rentable unit was at the end of a given day
    def state(self, day, actual_calloffs):
        ts = pd.Timestamp(day) + pd.Timedelta(hours=23, minutes=59)
        m, b = self.moves, self.bench[self.bench.asset.str.startswith("HF-")]
        bad = self.register[~self.register.status.isin(["Shelf", "On rent", "Called off, at facility", "Bench rack", "Bench - parts hold"])].serial
        st = {"shelf": 0, "out": [], "waiting_van": 0, "rack": [], "parts": [], "drying": 0, "serials": []}
        for _, r in self.register.iterrows():
            s = r.serial
            if r.in_service > ts: continue
            mv = m[(m.serial == s)]
            if s in set(bad):
                # retired/donor/lost: only counts while it was still working for us
                later = mv[(mv.delivered > ts) | (mv.docked > ts)]
                if later.empty: continue
            st["serials"].append(s)
            mv = mv[mv.delivered <= ts].sort_values("delivered")
            bj = b[(b.asset == s) & (b.received <= ts)].sort_values("received")
            last = mv.iloc[-1] if len(mv) else None
            if last is not None and not (last.docked <= ts):
                if last.called_off <= ts: st["waiting_van"] += 1
                else: st["out"].append((last.cust_id.startswith("H"), (ts - last.delivered).total_seconds() / 86400,
                                        (last.called_off - ts).total_seconds() / 60 if actual_calloffs and pd.notna(last.called_off) else None))
                continue
            if len(bj):
                j = bj.iloc[-1]
                if not (j.released <= ts):
                    if j.code == "HFREP" and not (j.parts_in <= ts):
                        st["parts"].append((j.parts_in - ts).total_seconds() / 60 if actual_calloffs and pd.notna(j.parts_in) else None)
                        continue
                    if j.finished <= ts and "HFREP" not in str(j.remarks): st["drying"] += 1; continue
                    st["rack"].append(((ts - j.received).total_seconds() / 60, j.code)); continue
            st["shelf"] += 1
        return st


# ---------------------------------------------------------------------------------- one winter
class Plan:
    """One set-up to test."""
    def __init__(self, units=0, agency=0, saturday=0, van=0):
        self.units, self.agency, self.saturday, self.van = int(units), int(agency), int(saturday), int(van)

    def cost(self, cp):
        return (self.units * cp["fleet"].getfloat("new_unit_cost") + self.agency * cp["agency_tech"].getfloat("cost_each")
                + self.saturday * cp["saturday_bench"].getfloat("cost_total") + self.van * cp["van"].getfloat("extra_cost_total"))

    @property
    def name(self):
        p = ([f"{self.units} units"] if self.units else []) + (["agency tech"] if self.agency == 1 else [f"{self.agency} agency techs"] if self.agency else []) \
            + (["Saturdays"] if self.saturday else []) + (["extra van"] if self.van else [])
        return " + ".join(p) if p else "Do nothing"

    @property
    def key(self): return (self.units, self.agency, self.saturday, self.van)


class Clock:
    """Calendar lookups for one run, worked out once."""
    def __init__(self, data, start, end, plan, cp, history=False):
        self.start, self.n = start, (end - start).days + 1
        self.dates = [start + pd.Timedelta(days=i) for i in range(self.n + 60)]
        self.month = [d.month for d in self.dates]; self.ym = [d.year * 100 + d.month for d in self.dates]
        self.dow = [d.dayofweek for d in self.dates]
        B, V = cp["bench"], cp["van"]
        closed = [d in data.hol for d in self.dates]
        ag0, ag1 = pd.Timestamp(cp["agency_tech"]["first_day"]), pd.Timestamp(cp["agency_tech"]["last_day"])
        s0, s1 = pd.Timestamp(cp["saturday_bench"]["first_day"]), pd.Timestamp(cp["saturday_bench"]["last_day"])
        v0, v1 = pd.Timestamp(V["extra_first_day"]), pd.Timestamp(V["extra_last_day"])
        reg, ext = ints(V["regular_days"]), ints(V["extra_days"])
        out = getattr(plan, "tech_out", None)
        self.shift, self.van = [], []
        R, A = B.getint("regular_techs"), plan.agency if not history else 0
        wk = (hm(B["weekday_start"]), hm(B["weekday_last_start"]))
        sa = (hm(cp["saturday_bench"]["start"]), hm(cp["saturday_bench"]["last_start"]))
        for d, w, c in zip(self.dates, self.dow, closed):
            if w < 5 and not c:
                r = R - (1 if out and pd.Timestamp(out[0]) <= d <= pd.Timestamp(out[1]) else 0)
                self.shift.append((r, A if ag0 <= d <= ag1 else 0) + wk)
            elif w == 5 and not c and plan.saturday and not history and s0 <= d <= s1:
                self.shift.append((min(R, cp["saturday_bench"].getint("techs")), 0) + sa)
            else: self.shift.append((0, 0, 0, 0))
            self.van.append(not c and (w in reg or (plan.van and not history and w in ext and v0 <= d <= v1)))


REQ, CALLBACK, CALLOFF, VAN, DOCK, OTHER, PARTS, SHELF, OPEN, DONE, NEWUNITS = range(11)


def simulate(data, cp, plan, state, start, end, seed, history=None, detail=False, clock=None, replay=None):
    """
    Play the pool from the morning of `start` to the night of `end`.
    history: for the back-test - a frame of actual first requests and the actual other-equipment jobs.
    replay:  a past winter's requests moved onto this winter's calendar (everything else as planned for this winter).
    Random draws for demand, stays and calendar events are tied to the seed, so every plan faces the same winters.
    """
    rs = [np.random.default_rng([seed, k]) for k in range(8)]
    rd, rstay, rbench, rvan, roth, rcb, rnew, rinit = rs
    C = clock or Clock(data, start, end, plan, cp, history is not None)
    B, S = cp["bench"], cp["season"]
    horizon = C.n * DAY
    new_proc_min = (data.new_proc - start).total_seconds() / 60
    dry, shelf_at, cut = B.getfloat("dry_hours") * 60, hm(B["shelf_time"]), hm(cp["van"]["leaves_at"])
    no_shelf = ints(B["no_shelf_days"])
    tf, af = B.getfloat("hf_turn_time_factor"), cp["agency_tech"].getfloat("time_factor")
    ev, seq = [], 0
    def push(t, kind, x=None):
        nonlocal seq
        seq += 1; heapq.heappush(ev, (t, kind, seq, x))

    # ---- pre-drawn pools (python lists are faster than single numpy draws)
    def pool(rng, arr, n, p=None): return iter(rng.choice(arr, n, p=p).tolist())
    SH = data.stay_h_winter if S.get("hospital_stays", "all").strip() == "winter" else data.stay_h
    stay_h = pool(rstay, SH[0], 6000, SH[1]); stay_s = pool(rstay, data.stay_s[0], 3000, data.stay_s[1])
    off_tod = pool(rstay, data.calloff_tod, 9000); lead = pool(rstay, data.lead, 9000)
    turn_o = pool(rbench, data.turn_old, 4000); turn_n = pool(rbench, data.turn_new, 4000)
    rep = pool(rbench, data.repair, 1500); inc = pool(rbench, data.incoming, 400) if len(data.incoming) else None
    u_fail = iter(rbench.random(9000).tolist()); ipart = iter(rbench.integers(0, len(data.parts_days), 1500).tolist())
    u_miss = iter(rvan.random(30000).tolist()); u_dock = iter((rvan.random(9000) * 35).tolist())
    u_cb = iter(rcb.random(9000).tolist()); t_cb = pool(rcb, data.tod, 9000)
    nm = cp["new_member"]; nm_mean = nm.getfloat("average_days_on_rent"); nm_scale = nm_mean / data.mean_stay_s

    # ---- requests
    ntod = len(data.tod)
    if history is None:
        level = S.getfloat("demand_level") * math.exp(rd.normal(0, 1) * S.getfloat("winter_swing"))
        r0 = r1 = C.n
        if replay is not None:
            mins = (replay.ts - start).dt.total_seconds() / 60; r0, r1 = int(mins.min() // DAY), int(mins.max() // DAY)
            for t, n, h in zip(mins, replay.n, replay.hosp):
                if t >= 0: push(t, REQ, (int(n), "H" if h else "S"))
        for i in range(C.n):
            if r0 <= i <= r1: continue
            mo = C.month[i]
            for hosp, lam, sizes in ((True, data.rate_h[mo] * data.dow[C.dow[i]] * level, data.size_h[mo]), (False, data.rate_s[mo] * level, data.size_s[mo])):
                for _ in range(rd.poisson(lam)):
                    push(i * DAY + int(data.tod[rd.integers(ntod)]), REQ, (int(sizes[rd.integers(len(sizes))]), "H" if hosp else "S"))
        for i in range(C.n):
            if C.shift[i][0] and C.dow[i] < 5:
                for tod, span in data.other_days[C.dow[i]][int(roth.integers(len(data.other_days[C.dow[i]])))]: push(i * DAY + tod, OTHER, span)
        if nm.getint("starting_units") > 0 and end >= pd.Timestamp(nm["start"]):
            t0 = (pd.Timestamp(nm["start"]) - start).total_seconds() / 60
            push(t0, REQ, (nm.getint("starting_units"), "E0"))
            lam = nm.getfloat("average_in_use") / nm_mean
            for i in range(int(t0 // DAY), C.n):
                for _ in range(rnew.poisson(lam)): push(max(i * DAY + int(data.tod[rnew.integers(ntod)]), t0 + 1), REQ, (1, "E"))
    else:
        for ts, n, h in zip(history["need"].ts, history["need"].n, history["need"].hosp):
            push((ts - start).total_seconds() / 60, REQ, (int(n), "H" if h else "S"))
        for t, span in history["other"]: push(t, OTHER, span)

    def calloff(t_delivered, kind):
        if kind == "H": d = next(stay_h)
        elif kind == "S": d = next(stay_s)
        elif kind == "E": d = max(1, next(stay_s) * nm_scale)
        else:  # already on therapy when they join: longer stays are over-represented, and we catch them part-way
            v, p = data.stay_s; q = p * v; d = max(1, rinit.choice(v, p=q / q.sum()) * nm_scale * rinit.random())
        t = (t_delivered // DAY + int(round(d))) * DAY + next(off_tod)
        return t if t > t_delivered + 360 else t + DAY

    # ---- starting position
    shelf = state["shelf"] + (cp["fleet"].getint("adjust_units") if history is None else 0)
    waiting = [-1.0] * state["waiting_van"]
    rack = []; rack_n = 0     # (time in, sequence, kind, span or None)
    def to_rack(t, kind, span=None, t_dock=None):
        nonlocal rack_n
        rack_n += 1; heapq.heappush(rack, (t, rack_n, kind, span, t if t_dock is None else t_dock))
    for age, code in state["rack"]: to_rack(-age, "R" if code == "HFREP" else "T")
    for hosp, age, co in state["out"]:
        if co is None:
            v, p = SH if hosp else data.stay_s
            k = v >= age
            d = rinit.choice(v[k], p=p[k] / p[k].sum()) if k.any() else age + rinit.choice(v, p=p)
            co = max(0, int(d - age)) * DAY + next(off_tod)
        push(co, CALLOFF)
    for t in state["parts"]: push(t if t is not None else int(rinit.integers(2, 15)) * DAY + 660, PARTS, None)
    if state["drying"]: push(shelf_at, SHELF, state["drying"])
    if plan.units and history is None: push((pd.Timestamp(cp["fleet"]["new_unit_delivery"]) - start).total_seconds() / 60, NEWUNITS, plan.units)
    for i in range(C.n):
        if C.shift[i][0] or C.shift[i][1]: push(i * DAY + C.shift[i][2], OPEN, i)
        if C.van[i]: push(i * DAY + cut, VAN)

    # ---- tallies by calendar month
    tall = {}
    def rec(ym):
        if ym not in tall: tall[ym] = dict(requested=0, ontime=0, late=0, again=0, turns=0, d2s=0.0, back=0, jobs=0, max_rack=0)
        return tall[ym]
    idle_r = idle_a = 0; last_start = -1; daily = []
    dock_time = {}

    def start_jobs(t):
        nonlocal idle_r, idle_a
        while rack and (idle_r or idle_a) and t <= last_start:
            _, _, kind, span, tdock = heapq.heappop(rack)
            new = t >= new_proc_min
            if kind == "T": span = (next(turn_n) if new else next(turn_o)) * (tf if new else 1)
            elif kind == "R": span = next(rep)
            elif kind == "I": span = next(inc) if inc else next(turn_n)
            ag = not idle_r
            if ag: idle_a -= 1; span *= af
            else: idle_r -= 1
            push(t + span, DONE, (kind, ag, tdock))

    def ship(n, kind, t, first):
        nonlocal shelf
        got = min(n, shelf); shelf -= got
        r = rec(C.ym[int(t // DAY)])
        if first: r["requested"] += n; r["ontime"] += got
        else: r["late"] += got
        for _ in range(got): push(calloff(t + next(lead), kind), CALLOFF)
        short = n - got
        if short:
            r["again"] += short
            again = sum(next(u_cb) < data.p_callback for _ in range(short)) if kind != "E0" else short
            if again: push((t // DAY + 1) * DAY + next(t_cb), CALLBACK, (again, kind))

    while ev:
        t, what, _, x = heapq.heappop(ev)
        if t >= horizon: break
        if what == REQ: ship(x[0], x[1], t, True)
        elif what == CALLBACK: ship(x[0], x[1], t, False)
        elif what == CALLOFF: waiting.append(t)
        elif what == VAN:
            left = []
            for c in waiting:
                if c < t and next(u_miss) >= data.p_miss: push((t // DAY) * DAY + 840 + next(u_dock), DOCK)
                else: left.append(c)
            waiting = left
        elif what == DOCK: rec(C.ym[int(t // DAY)])["back"] += 1; to_rack(t, "T"); start_jobs(t)
        elif what == OTHER: to_rack(t, "O", x); start_jobs(t)
        elif what == PARTS: to_rack(t, "R"); start_jobs(t)
        elif what == NEWUNITS:
            for _ in range(x): to_rack(t, "I")
            start_jobs(t)
        elif what == SHELF: shelf += x
        elif what == OPEN:
            idle_r, idle_a, _, ls = C.shift[x]; last_start = x * DAY + ls; start_jobs(t)
            rec(C.ym[x])["max_rack"] = max(rec(C.ym[x])["max_rack"], sum(1 for j in rack if j[2] != "O"))
        elif what == DONE:
            kind, ag, tdock = x
            if ag: idle_a += 1
            else: idle_r += 1
            if kind != "O": rec(C.ym[int(t // DAY)])["jobs"] += 1
            if kind == "T" and next(u_fail) < data.p_fail:
                k = next(ipart); push((t // DAY + int(data.parts_days[k])) * DAY + int(data.parts_tod[k]), PARTS)
            elif kind in "TR":
                if t >= new_proc_min:
                    ready = t + dry; up = (ready // DAY) * DAY + shelf_at
                    if up < ready: up += DAY
                    while C.dow[int(up // DAY)] in no_shelf: up += DAY
                else: up = t + 9
                push(up, SHELF, 1)
                if kind == "T" and up < horizon:
                    r = rec(C.ym[min(int(tdock // DAY), C.n - 1)] if tdock >= 0 else C.ym[0]); r["turns"] += 1; r["d2s"] += (up - tdock) / DAY
            elif kind == "I": push(t + 9, SHELF, 1)
            start_jobs(t)
        if detail and what == OPEN: daily.append((x, sum(1 for j in rack if j[2] != "O"), shelf))
    return (tall, daily) if detail else tall


# ---------------------------------------------------------------------------------- many winters
_D = {}
def _init(cp):
    _D["data"] = Data(cp); _D["cp"] = cp

def _job(a):
    plan, replay, start, end, state, seeds, hist, over, months = a
    data, cp = _D["data"], _D["cp"]
    if over:
        cp = copy.deepcopy(cp)
        for (s, k), v in over.items(): cp[s][k] = str(v)
    rows = []; clock = Clock(data, start, end, plan, cp, hist is not None)
    for s in seeds:
        tall = simulate(data, cp, plan, state, start, end, s, hist, clock=clock, replay=replay)
        for ym in months:
            r = tall.get(ym, {})
            rows.append((s, ym) + tuple(r.get(k, 0) for k in ("requested", "ontime", "late", "again", "turns", "d2s", "back", "jobs", "max_rack")))
    return rows

COLS = ["winter", "month", "requested", "ontime", "late", "shortcalls", "turns", "d2s", "back", "jobs", "max_rack"]

def run_many(pool, cores, n, seed0, **kw):
    chunks = np.array_split(np.arange(seed0 * 100000, seed0 * 100000 + n), max(1, min(cores * 2, n // 20 or 1)))
    jobs = [(kw["plan"], kw.get("replay"), kw["start"], kw["end"], kw["state"], [int(s) for s in c], kw.get("hist"), kw.get("over"), kw["months"]) for c in chunks]
    return [pool.submit(_job, j) for j in jobs]

def gather(futs):
    d = pd.DataFrame([r for f in futs for r in f.result()], columns=COLS)
    d["sl"] = d.ontime / d.requested.where(d.requested > 0)
    return d

def season_months(a, b): return [p.year * 100 + p.month for p in pd.period_range(a, b, freq="M")]

def summarize(d, target):
    ok = (d.sl >= target - 1e-12).astype(int)
    per = d.assign(ok=ok).groupby("winter").agg(ok=("ok", "sum"), n=("ok", "size"), req=("requested", "sum"), on=("ontime", "sum"))
    m = d.assign(ok=ok).groupby("month").agg(service=("sl", "mean"), low=("sl", lambda x: x.quantile(.1)), high=("sl", lambda x: x.quantile(.9)),
          chance=("ok", "mean"), requested=("requested", "mean"), ontime=("ontime", "mean"), units_back=("back", "mean"), bench_jobs=("jobs", "mean"), d2s=("d2s", "sum"), tn=("turns", "sum"), rack=("max_rack", "mean"))
    m["turned_away"] = m.requested - m.ontime; m["dock_to_shelf"] = m.d2s / m.tn
    tot = dict(all_months=(per.ok == per.n).mean(), miss1=((per.n - per.ok) == 1).mean(), miss2=((per.n - per.ok) >= 2).mean(),
               service=per.on.sum() / per.req.sum(), turned_away=(per.req - per.on).mean())
    return tot, m


def extra_plans(cp):
    return [Plan(*[int(v) for v in x.split()]) for x in cp["budget"]["also_show"].split(",") if x.strip()]


def all_plans(cp):
    F, lim = cp["fleet"], cp["budget"].getfloat("limit")
    out = [Plan(u, a, s, v) for u in range(0, F.getint("max_new_units") + 1, F.getint("lot_size"))
           for a in range(cp["agency_tech"].getint("max_techs") + 1) for s in (0, 1) for v in (0, 1)]
    return [p for p in out if p.cost(cp) <= lim]


def stress_list(cp):
    """What-if conditions, each as a change to the settings. Dates follow the season in settings.ini."""
    y = pd.Timestamp(cp["season"]["first_day"]).year
    later = lambda sec, key, days, fmt="%Y-%m-%d": (pd.Timestamp(cp[sec][key]) + pd.Timedelta(days=days)).strftime(fmt)
    nm, lvl = cp["new_member"], cp["season"].getfloat("demand_level")
    L = [("Busy winter: 10% more requests", {("season", "demand_level"): lvl * 1.1}),
         ("Very busy winter: 20% more requests", {("season", "demand_level"): lvl * 1.2}),
         ("Quiet winter: 10% fewer requests", {("season", "demand_level"): lvl * 0.9}),
         ("Winters swing twice as much as assumed", {("season", "winter_swing"): cp["season"].getfloat("winter_swing") * 2})]
    L += [(f"Exact repeat of winter {w}-{(w + 1) % 100} requests", {"replay": w}) for w in ints(cp["season"]["demand_winters"])]
    if nm.getint("starting_units") > 0:
        L.append((f"{nm['name']} runs 2 units higher than they say", {("new_member", "starting_units"): nm.getint("starting_units") + 2, ("new_member", "average_in_use"): nm.getfloat("average_in_use") + 2}))
    L += [("Agency tech takes 25% longer per job than ours", {("agency_tech", "time_factor"): 1.25}),
          ("Agency tech starts two weeks late", {("agency_tech", "first_day"): later("agency_tech", "first_day", 14)}),
          ("One of our own techs out for two weeks in January", {"tech_out": (f"{y + 1}-01-04", f"{y + 1}-01-15")}),
          ("Saturday crew stops starting jobs at 11:00", {("saturday_bench", "last_start"): "11:00"}),
          ("Nobody puts finished units up on Sundays", {("bench", "no_shelf_days"): "6"}),
          ("Three more units lost before December", {("fleet", "adjust_units"): cp["fleet"].getint("adjust_units") - 3}),
          ("New units arrive a month late", {("fleet", "new_unit_delivery"): later("fleet", "new_unit_delivery", 31, "%Y-%m-%d %H:%M")}),
          ("HF60 turns 10% quicker than logged", {("bench", "hf_turn_time_factor"): cp["bench"].getfloat("hf_turn_time_factor") * 0.9}),
          ("Techs work another job during the unattended heat cycle", {("bench", "hf_turn_time_factor"): "HANDS_ON"}),
          ("Hospital stays as short as in past winters", {("season", "hospital_stays"): "winter"})]
    return L


def inputs_used(data, cp, state, start):
    """Everything the model used that came out of the exports, for the workbook."""
    W = {12: "Dec", 1: "Jan", 2: "Feb"}; days = {12: 31, 1: 31, 2: 28}
    f = cp["files"]; r = data.register.status.value_counts()
    rows = [("Fleet", "Units on the register", len(data.register), "units", f["register"], "Every serial, rentable or not"),
            ("Fleet", "Not rentable", len(data.register) - len(state["serials"]), "units", f["register"], "; ".join(f"{r[k]} {k.lower()}" for k in r.index if k in ("RETIRED", "PARTS DONOR", "NOT RECOVERED"))),
            ("Fleet", "Rentable units at the start", len(state["serials"]), "units", "Register, unit moves and bench log agree", f"Shelf {state['shelf']}, on rent {len(state['out'])}, waiting for the van {state['waiting_van']}, rack {len(state['rack'])}, drying {state['drying']}, parts hold {len(state['parts'])}")]
    for m in (12, 1, 2):
        rows.append(("Requests", f"Hospitals, {W[m]}", data.rate_h[m] * data.size_h[m].mean() * days[m], "units a month", "Orders + turndown log", "Average of the past winters in settings.ini. First requests only: callbacks taken out, units we turned away put back"))
    rows += [("Requests", "Nursing homes now on service, each winter month", data.rate_s[1] * data.size_s[1].mean() * 30, "units per 30 days", "Orders + turndown log", "Dec-Feb average. Closed members left out: " + ", ".join(data.closed)),
             ("Requests", "Hospital order size in winter", data.size_h[1].mean(), "units an order", f["orders"], "Actual order sizes are drawn, 1 to 4 units"),
             ("Requests", "Turned-away units asked for again", data.p_callback, "share", "Turndown log notes + order notes", "Usually the next day. Never counted as a new request or as on time"),
             ("Stays", "Hospital stay", data.mean_stay_h, "days (average)", f["unit_moves"], "Actual stays are drawn. Only units delivered inside the export window, with units still out allowed for. " + f"Dec-Feb deliveries alone average {data.mean_stay_hw:.1f} days; the gap is small enough to be chance, so the longer figure is used. What-ifs has a run on the shorter one"),
             ("Stays", "Nursing home stay", data.mean_stay_s, "days (average)", f["unit_moves"], "Same. Units delivered before the export window are left out: they are on file only because they stayed long"),
             ("Delivery", "Request to delivery when a unit is on the shelf", data.lead.mean() / 60, "hours (average)", "Orders + unit moves", f"Longest on record {data.lead.max() / 60:.1f} hours, so if it is on the shelf it is on time"),
             ("Pickup", "Unit missed on a van run", data.p_miss, "share of runs", f["unit_moves"], "Called off before the 10:00 run but not on it; waits for the next one"),
             ("Bench", "HF60 clean & check, old procedure", data.turn_old.mean(), "minutes on the bench", f["bench_log"], f"Scan-on to scan-off. Hands-on time keyed in: {data.hands_old:.0f} min. Used for the back-test only"),
             ("Bench", "HF60 clean & check, since the Norvane bulletin", data.turn_new.mean(), "minutes on the bench", f["bench_log"], f"{len(data.turn_new)} turns since {data.new_proc:%B} {data.new_proc.day}, {data.new_proc.year}. Hands-on time keyed in: {data.hands_new:.0f} min. Used for this winter"),
             ("Bench", "Share failing check and going to parts hold", data.p_fail, "share", f["bench_log"], "Both procedures pooled"),
             ("Bench", "Wait for parts", data.parts_days.mean(), "days (average)", f["bench_log"], f"{data.parts_days.min()} to {data.parts_days.max()} days on record"),
             ("Bench", "HF60 repair", data.repair.mean(), "minutes on the bench", f["bench_log"], "")]
    if len(data.incoming): rows.append(("Bench", "Incoming inspection, new unit", data.incoming.mean(), "minutes on the bench", f["bench_log"], f"{len(data.incoming)} units received in May 2026"))
    rows += [("Bench", "Other equipment coming in", data.other_jobs_per_day, "jobs a weekday", f["bench_log"], "Pumps, wound vacs, monitors and the rest; whole days from the log are drawn"),
             ("Bench", "Other equipment bench time", data.other_min_per_day / 60, "hours a weekday", f["bench_log"], "")]
    return pd.DataFrame(rows, columns=["group", "input", "value", "unit", "source", "note"])


def backtest_actual(data, winter):
    o, t, b = data.orders, data.turndowns, data.bench
    rows = []
    for p in pd.period_range(f"{winter}-12", f"{winter+1}-02", freq="M"):
        n = data.need[data.need.ts.dt.to_period("M") == p]
        h = b[(b.code == "HFTURN") & (b.received.dt.to_period("M") == p) & b.released.notna()]
        rows.append(dict(month=p.year * 100 + p.month, requested=int(n.n.sum()), ontime=int(n.ontime.sum()), turned_away=int(n.short.sum()),
                         service=n.ontime.sum() / n.n.sum(), shortcalls=int(t[t.ts.dt.to_period("M") == p].Short.sum()),
                         turns=len(b[(b.code == "HFTURN") & (b.received.dt.to_period("M") == p)]),
                         dock_to_shelf=(h.released - h.received).dt.total_seconds().mean() / 86400))
    return pd.DataFrame(rows).set_index("month")


def main():
    ap = argparse.ArgumentParser(description="HF60 pool simulation"); ap.add_argument("--settings")
    ap.add_argument("--try", dest="one", nargs=4, type=int, metavar=("UNITS", "AGENCY", "SATURDAYS", "VAN"))
    ap.add_argument("--quick", action="store_true"); ap.add_argument("--no-backtest", action="store_true"); ap.add_argument("--stress", action="store_true")
    a = ap.parse_args()
    cp = load_settings(a.settings); t0 = time.time()
    data = Data(cp); S = cp["season"]; target = S.getfloat("target")
    N, NB = (200, 200) if a.quick else (cp["run"].getint("winters"), cp["run"].getint("backtest_winters"))
    cores = min(60, cp["run"].getint("cores") or os.cpu_count() or 1); seed = cp["run"].getint("seed")
    out = Path(cp["files"]["results_folder"]); out = out if out.is_absolute() else HERE / out; out.mkdir(exist_ok=True)
    start = pd.Timestamp(S["export_date"]) + pd.Timedelta(days=1); end = pd.Timestamp(S["last_day"]); months = season_months(S["first_day"], S["last_day"])
    state = data.state(S["export_date"], False)
    print(f"Rentable units {len(state['serials'])}: shelf {state['shelf']}, out {len(state['out'])}, waiting for van {state['waiting_van']}, "
          f"rack {len(state['rack'])}, drying {state['drying']}, parts hold {len(state['parts'])}")
    print(f"HF60 turn on the bench: {data.turn_old.mean():.0f} min before the Norvane bulletin, {data.turn_new.mean():.0f} min since")
    inputs_used(data, cp, state, start).to_csv(out / "inputs_used.csv", index=False)
    with ProcessPoolExecutor(cores, initializer=_init, initargs=(cp,)) as ex:
        if a.one:
            p = Plan(*a.one); tot, m = summarize(gather(run_many(ex, cores, N, seed, plan=p, start=start, end=end + TAIL, state=state, months=months)), target)
            print(f"\n{p.name}   ${p.cost(cp):,.0f}" + ("   OVER BUDGET" if p.cost(cp) > cp["budget"].getfloat("limit") else ""))
            print(f"All months at {target:.0%}: {tot['all_months']:.0%}    two or more missed: {tot['miss2']:.0%}")
            print((m[["service", "chance", "turned_away", "dock_to_shelf"]]).round(3).to_string()); return
        # --- options
        futs = {p.key: (p, run_many(ex, cores, N, seed, plan=p, start=start, end=end + TAIL, state=state, months=months)) for p in {q.key: q for q in all_plans(cp) + extra_plans(cp)}.values()}
        opt, mon = [], []
        for k, (p, f) in futs.items():
            d = gather(f); tot, m = summarize(d, target)
            opt.append(dict(option=p.name, units=p.units, agency=p.agency, saturday=p.saturday, van=p.van, cost=p.cost(cp), **tot))
            mon.append(m.reset_index().assign(option=p.name))
            print(f"{p.name:48s} ${p.cost(cp):>8,.0f}  all months {tot['all_months']:5.1%}  " + "  ".join(f"{x:.1%}" for x in m.service), flush=True)
        opt = pd.DataFrame(opt); opt["in_budget"] = opt.cost <= cp["budget"].getfloat("limit"); opt = opt.sort_values(["in_budget", "all_months", "cost"], ascending=[False, False, True]); mon = pd.concat(mon)
        opt.to_csv(out / "options.csv", index=False); mon.to_csv(out / "options_by_month.csv", index=False)
        # --- back-test
        if not a.no_backtest:
            rows = []
            for w in ints(S["demand_winters"]):
                s0 = pd.Timestamp(w, 10, 1); e0 = pd.Timestamp(w + 1, 3, 1) - pd.Timedelta(days=1); s1 = s0 + pd.Timedelta(days=1)
                st = data.state(s0, True); mths = season_months(f"{w}-12-01", e0)
                nd = data.need[(data.need.ts >= s1) & (data.need.ts < e0 + TAIL + pd.Timedelta(days=1))]
                oth = [((d - s1).days * DAY + tod, sp) for d, L in data.other_by_day.items() if s1 <= d <= e0 + TAIL for tod, sp in L]
                d = gather(run_many(ex, cores, NB, seed + 1, plan=Plan(), start=s1, end=e0 + TAIL, state=st, months=mths, hist=dict(need=nd[["ts", "n", "hosp"]], other=oth)))
                d["turned"] = d.requested - d.ontime; d["days"] = d.d2s / d.turns.where(d.turns > 0); act = backtest_actual(data, w)
                for ym in mths + [0]:
                    x = d[d.month == ym] if ym else d.groupby("winter")[["requested", "ontime", "turned", "shortcalls", "turns", "back", "d2s"]].sum().assign(
                        sl=lambda z: z.ontime / z.requested, days=lambda z: z.d2s / z.turns)
                    r = act.loc[ym] if ym else pd.Series(dict(requested=act.requested.sum(), turned_away=act.turned_away.sum(), service=act.ontime.sum() / act.requested.sum(),
                        shortcalls=act.shortcalls.sum(), turns=act.turns.sum(), dock_to_shelf=(act.dock_to_shelf * act.turns).sum() / act.turns.sum()))
                    q = lambda c: (x[c].mean(), x[c].quantile(.1), x[c].quantile(.9))
                    rows.append(dict(winter=f"{w}-{(w+1)%100}", month=ym, fleet=len(st["serials"]), requested=r.requested, actual_service=r.service, model_service=q("sl")[0], model_lo=q("sl")[1], model_hi=q("sl")[2],
                        actual_away=r.turned_away, model_away=q("turned")[0], away_lo=q("turned")[1], away_hi=q("turned")[2], actual_calls=r.shortcalls, model_calls=q("shortcalls")[0],
                        actual_turns=r.turns, model_turns=q("back")[0], actual_days=r.dock_to_shelf, model_days=q("days")[0]))
            # bench on its own, new procedure: April 6 to the export date
            s0 = data.new_proc - pd.Timedelta(days=1); e0 = pd.Timestamp(S["export_date"]); st = data.state(s0, True); s1 = s0 + pd.Timedelta(days=1)
            nd = data.need[data.need.ts >= s1]; oth = [((d - s1).days * DAY + tod, sp) for d, L in data.other_by_day.items() if s1 <= d for tod, sp in L]
            mths = season_months(s1, e0); d = gather(run_many(ex, cores, NB, seed + 2, plan=Plan(), start=s1, end=e0, state=st, months=mths, hist=dict(need=nd[["ts", "n", "hosp"]], other=oth)))
            b = data.bench; h = b[(b.code == "HFTURN") & (b.received >= s1) & b.released.notna()]
            for ym in mths:
                hh = h[h.received.dt.year * 100 + h.received.dt.month == ym]; x = d[d.month == ym]
                rows.append(dict(winter="Since bulletin", month=ym, fleet=len(st["serials"]), requested=nd[nd.ts.dt.year * 100 + nd.ts.dt.month == ym].n.sum(), actual_service=1.0, model_service=x.sl.mean(),
                    actual_away=0, model_away=(x.requested - x.ontime).mean(), actual_turns=((b.code == "HFTURN") & (b.received.dt.year * 100 + b.received.dt.month == ym) & (b.received >= s1)).sum(), model_turns=x.back.mean(),
                    actual_days=(hh.released - hh.received).dt.total_seconds().mean() / 86400, model_days=x.d2s.sum() / x.turns.sum()))
            bt = pd.DataFrame(rows); bt.to_csv(out / "backtest.csv", index=False); print("\nBack-test"); print(bt.round(3).to_string())
        # --- what-ifs
        if a.stress:
            lead_ = [Plan(*k) for k in opt[opt.in_budget].head(5)[["units", "agency", "saturday", "van"]].itertuples(index=False)]
            for extra in [p for p in all_plans(cp) if not (p.agency or p.saturday or p.van)][-1:] + [Plan(0, 1, 1, 1)] + [p for p in extra_plans(cp) if p.cost(cp) > cp["budget"].getfloat("limit")][:1]:
                if extra.key not in [p.key for p in lead_]: lead_.append(extra)
            rows = []; futs = []
            for label, over in stress_list(cp):
                for p in lead_:
                    q = copy.copy(p); ov = dict(over)
                    ov = {k: (data.hands_new / data.turn_new.mean() if v == "HANDS_ON" else v) for k, v in ov.items()}
                    if "tech_out" in ov: q.tech_out = ov.pop("tech_out")
                    w = ov.pop("replay", None); rp = None
                    if w:   # same weekdays: move by whole weeks
                        shift = pd.Timedelta(days=364 * (pd.Timestamp(S["first_day"]).year - w))
                        nd = data.need[(data.need.ts >= pd.Timestamp(w, 10, 1)) & (data.need.ts < pd.Timestamp(w + 1, 3, 25)) & ~data.need.cust.isin(data.closed)]
                        rp = nd[["ts", "n", "hosp"]].assign(ts=nd.ts + shift)
                    futs.append((label, p, run_many(ex, cores, N, seed, plan=q, start=start, end=end + TAIL, state=state, months=months, over=ov, replay=rp)))
            for label, p, f in futs:
                tot, m = summarize(gather(f), target); rows.append(dict(what_if=label, option=p.name, **tot, worst_month=m.service.min()))
            st_ = pd.DataFrame(rows); st_.to_csv(out / "what_ifs.csv", index=False)
            base = opt[opt.option.isin([p.name for p in lead_])]
            st_ = pd.concat([base.assign(what_if="Base case")[["what_if"] + [c for c in st_.columns if c in base.columns and c != "what_if"]], st_]); st_.to_csv(out / "what_ifs.csv", index=False)
            print("\nChance every month meets the target"); print(st_.pivot(index="what_if", columns="option", values="all_months").reindex(["Base case"] + [s[0] for s in stress_list(cp)])[[p.name for p in lead_]].round(2).to_string())
    print(f"\nDone in {time.time()-t0:.0f} s. Results are in {out}")


if __name__ == "__main__":
    main()
