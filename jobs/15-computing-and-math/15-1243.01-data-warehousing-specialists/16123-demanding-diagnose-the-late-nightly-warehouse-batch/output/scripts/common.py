"""Shared pieces: load the logs, replay the scheduler, fit job times, build scenarios.

Needs Python 3.9+, pandas, numpy, openpyxl. No database connection.
"""
import heapq
import json
from pathlib import Path

import numpy as np
import pandas as pd

TZ = "America/Los_Angeles"
READY_BY = {  # publish job -> seconds after 22:30 (runbook section 2)
    "NP020": 5.25 * 3600,  # P_BUYDESK   03:45
    "NP060": 6.50 * 3600,  # P_DISPATCH  05:00
    "NP050": 7.00 * 3600,  # P_INVENTORY 05:30
    "NP030": 7.50 * 3600,  # P_SALES     06:00
    "NP040": 8.00 * 3600,  # P_FINANCE   06:30
}
FLEET = ["NX120", "NM060", "NM070", "NP060"]
# Everything P_BUYDESK waits for, directly or indirectly, is worked out from the job list.
OPEN_MONTH = ["NA010", "NA020"]  # A_ITEM_DAY, A_FILL_RATE: read the open event partition
TRIAL = ("2025-12-15", "2025-12-17")  # six-slot trial, CHG-25-1236
CUTOVER = "2026-01-11"  # first batch night on the new array, CHG-26-0011
FLEET_ON = "2026-01-19"  # CHG-26-0021
GAP_ON = "2026-02-01"  # first night past the last month boundary
EVENTS_PER_LINE, SCANS_PER_LINE = 20, 12  # checked in 01_validate.py


def load(inp):
    inp = Path(inp)
    h = pd.read_csv(inp / "job_run_history.csv")
    for c in ("released_utc", "start_utc", "end_utc"):
        h[c] = pd.to_datetime(h[c]).dt.tz_convert(TZ).dt.tz_localize(None)
    t0 = pd.to_datetime(h.batch_date) + pd.Timedelta(hours=22, minutes=30)
    for a, b in (("rel", "released_utc"), ("st", "start_utc"), ("en", "end_utc")):
        h[a] = (h[b] - t0).dt.total_seconds()
    p = pd.read_csv(inp / "perf_by_job_night.csv")
    ok = h[h.status == "SUCCESS"][["job_id", "batch_date", "rows_processed", "st", "en"]]
    p = p.merge(ok, on=["job_id", "batch_date"], how="left")
    first = h.groupby(["job_id", "batch_date"]).agg(slot_from=("st", "min"), rel=("rel", "min")).reset_index()
    p = p.merge(first, on=["job_id", "batch_date"], how="left")
    p["slot_s"] = p.en - p.slot_from  # seconds the job held a slot, failed attempt included
    lines = p[p.job_id == "NX010"].set_index("batch_date").rows_processed
    p["lines"] = p.batch_date.map(lines)
    return h, p, lines.sort_index()


class Sched:
    """Job list, predecessors, priorities, as exported from the scheduler."""

    def __init__(self, inp):
        s = json.load(open(Path(inp) / "scheduler_jobs.json"))
        self.jobs = [j["job_id"] for j in s["jobs"]]
        self.name = {j["job_id"]: j["name"] for j in s["jobs"]}
        self.prio = {j["job_id"]: j["priority"] for j in s["jobs"]}
        self.pred = {j["job_id"]: list(j["predecessors"]) for j in s["jobs"]}
        self.clock = [j["job_id"] for j in s["jobs"] if j["release"]["type"] == "clock"]
        self.slots = s["worker_slots"]
        up, todo = set(), ["NP020"]
        while todo:
            j = todo.pop()
            if j not in up:
                up.add(j)
                todo += self.pred[j]
        self.buydesk_chain = sorted(up)


def replay(dur, release, prio, pred, slots):
    """Run one night by the runbook rules. Times are seconds after 22:30.

    dur: job -> seconds it holds a slot. release: job -> clock or file time.
    Returns start, end, released, and what each job was waiting on when it started
    ('release', or the job whose end let it start).
    """
    need = {j: [q for q in pred[j] if q in dur] for j in dur}
    left = {j: len(q) for j, q in need.items()}  # predecessors still to finish
    after = {j: [] for j in dur}
    for j, q in need.items():
        for k in q:
            after[k].append(j)
    arrivals = [(release.get(j, 0), j) for j in dur if not left[j]]  # waiting on clock or file only
    heapq.heapify(arrivals)
    ready, running = [], []  # heaps: (priority, released, job) and (end, job)
    st, en, rl, why = {}, {}, {}, {}
    now, freed = arrivals[0][0], None
    while arrivals or running:
        while running and running[0][0] <= now:
            e, j = heapq.heappop(running)
            freed = j
            for k in after[j]:
                left[k] -= 1
                if not left[k]:
                    heapq.heappush(arrivals, (max(e, release.get(k, 0)), k))
        while arrivals and arrivals[0][0] <= now:
            r, j = heapq.heappop(arrivals)
            rl[j] = r
            heapq.heappush(ready, (prio[j], r, j))
        while ready and len(running) < slots:
            _, r, j = heapq.heappop(ready)
            st[j], en[j] = now, now + dur[j]
            if now > r:
                why[j] = ("slot", freed)
            else:
                ps = [q for q in need[j] if en[q] == now]
                why[j] = ("pred", ps[0]) if ps else ("release", None)
            heapq.heappush(running, (en[j], j))
        nxt = ([running[0][0]] if running else []) + ([arrivals[0][0]] if arrivals else [])
        if nxt:
            now = min(nxt)
    return st, en, rl, why


class Model:
    """Expected seconds for every job, fitted on the logged nights (trial nights left out)."""

    def __init__(self, p):
        n = p[~p.batch_date.between(*TRIAL)]
        old, new = n[n.batch_date < CUTOVER], n[n.batch_date >= CUTOVER]
        self.rate = {  # wait seconds per GB
            ("read", "old"): old.data_read_wait_s.sum() / old.data_read_gb.sum(),
            ("read", "new"): new.data_read_wait_s.sum() / new.data_read_gb.sum(),
            ("temp", "old"): old.tempdb_wait_s.sum() / old.tempdb_gb.sum(),
            ("temp", "new"): new.tempdb_wait_s.sum() / new.tempdb_gb.sum(),
        }
        self.cpu, self.read, self.temp, self.other, self.sd = {}, {}, {}, {}, {}
        for j, g in n.groupby("job_id"):
            x = np.log(g.lines / 125000)
            if j in OPEN_MONTH:
                b, a = np.polyfit(g.rows_processed, g.cpu_s, 1)
                fit = a + b * g.rows_processed
                self.cpu[j] = ("lin", a, b)
                self.read[j] = g.data_read_gb.sum() / g.rows_processed.sum()
            else:
                b, a = np.polyfit(x, np.log(g.cpu_s), 1)
                fit = np.exp(a + b * x)
                k = (g.cpu_s / fit).mean()
                self.cpu[j] = ("pow", np.exp(a) * k, b)
                self.read[j] = g.data_read_gb.sum() / g.lines.sum()
            self.temp[j] = g.tempdb_gb.sum() / g.lines.sum()
            self.other[j] = (g.other_wait_s / (g.elapsed_s - g.other_wait_s)).mean()
            self.sd[j] = (g.cpu_s / fit).std()
        # rows reported by the two open-month jobs per order line in the partition
        jan = n[n.batch_date >= "2026-01-01"]
        cum = jan[jan.job_id == "NX010"].set_index("batch_date").rows_processed.sort_index().cumsum()
        self.agg = {}
        for j in OPEN_MONTH:
            g = jan[jan.job_id == j].set_index("batch_date").rows_processed
            self.agg[j] = float((g / cum).iloc[-1])
        fx = p[p.job_id == "NX010"].set_index("batch_date").rel
        self.file_normal = float(fx[fx < 3600].mean())
        self.file_patch = float(fx[fx >= 3600].mean())

    def seconds(self, j, lines, part_lines, read="new", temp="new", read_factor=1.0, cpu_factor=1.0):
        kind, a, b = self.cpu[j]
        if kind == "lin":
            rows = part_lines * self.agg[j]
            cpu, gb = a + b * rows, self.read[j] * rows
        else:
            cpu, gb = a * (lines / 125000) ** b, self.read[j] * lines
        r = gb * self.rate[("read", read)] * read_factor
        t = self.temp[j] * lines * self.rate[("temp", temp)]
        return (cpu * cpu_factor + r + t) * (1 + self.other[j])


def hhmm(sec):
    sec = int(round(sec)) + 22 * 3600 + 30 * 60
    return f"{sec // 3600 % 24:02d}:{sec // 60 % 60:02d}"


def morning(batch_date):
    return pd.Timestamp(batch_date) + pd.Timedelta(days=1)
