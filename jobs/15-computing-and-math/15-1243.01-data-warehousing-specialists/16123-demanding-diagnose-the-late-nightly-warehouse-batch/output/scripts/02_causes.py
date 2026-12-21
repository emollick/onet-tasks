"""Split the finish time of P_BUYDESK by cause, night by night, and price each change request
on the ten late nights of 3-13 February."""
import sys
from itertools import combinations
from math import factorial
from common import *

inp, out = Path(sys.argv[1]), Path(sys.argv[2])
h, p, L = load(inp)
S, M = Sched(inp), Model(p)
CAUSES = {"tempdb": "tempdb on the slow tier", "data": "data files on faster disks", "fleet": "fleet jobs ahead of the Buy Desk",
          "boundary": "missing month boundary", "file": "late order file after server patching", "retry": "failed jobs and retries"}
C = list(CAUSES)
CALENDAR = ["tempdb", "data", "fleet", "boundary", "file", "retry"]
k_read = M.rate[("read", "old")] / M.rate[("read", "new")]
TEN = ("2026-02-03", "2026-02-13")


def night(d, on, prio=None, slots=4, hold=False, scale=None, read_factor=1.0, full=False):
    """Replay night d from its logged job times, keeping only the causes in `on`."""
    g = p[p.batch_date == d]
    feb = L[GAP_ON:d].sum() / L["2026-01-01":d].sum() if d >= GAP_ON else 1.0
    dur = {}
    for r in g.itertuples():
        j = r.job_id
        if j in FLEET and "fleet" not in on:
            continue
        cpu, read, temp, other = r.cpu_s, r.data_read_wait_s, r.tempdb_wait_s, r.other_wait_s
        if j in OPEN_MONTH and "boundary" not in on and feb < 1:
            _, a, b = M.cpu[j]
            cpu2 = cpu * (a + b * r.rows_processed * feb) / (a + b * r.rows_processed)
            other *= (cpu2 + read * feb) / (cpu + read)
            cpu, read = cpu2, read * feb
        if "data" not in on:
            read *= k_read
        if "tempdb" not in on:
            temp = r.tempdb_gb * M.rate[("temp", "old")]
        s = cpu + read * read_factor + temp + other
        s *= (scale or {}).get(j, (scale or {}).get("*", 1.0))
        dur[j] = s + (r.slot_s - r.elapsed_s if "retry" in on else 0)
    file_s = g[g.job_id == "NX010"].rel.iloc[0]
    rel = {j: 0 for j in S.clock if j in dur}
    rel["NX010"] = file_s if "file" in on or file_s < 3600 else M.file_normal
    pred = S.pred
    if hold:
        pred = {**S.pred, "NX120": ["NP020"]}
    st, en, rl, why = replay(dur, rel, prio or S.prio, pred, slots)
    return (st, en, rl, why, dur, rel) if full else en["NP020"]


# ---- causes, every night since the cutover -------------------------------------------------
rows = []
n = len(C)
for d in L.index[L.index >= CUTOVER]:
    V = {frozenset(c): night(d, set(c)) for k in range(n + 1) for c in combinations(C, k)}
    every, none = frozenset(C), frozenset()
    act = p[(p.batch_date == d) & (p.job_id == "NP020")].en.iloc[0]
    assert abs(V[every] - act) < 1e-6
    r = dict(batch_date=d, finish_s=act, without_causes_s=V[none])
    for c in C:
        r[c] = sum(factorial(len(s)) * factorial(n - len(s) - 1) / factorial(n) * (V[s | {c}] - V[s]) for s in V if c not in s) / 60
    for c in C:
        r[c + "_undone_alone"] = (V[every] - V[every - {c}]) / 60
    cur = none
    for c in CALENDAR:
        r[c + "_calendar_order"] = (V[cur | {c}] - V[cur]) / 60
        cur = cur | {c}
    r["check"] = sum(r[c] for c in C) - (act - V[none]) / 60
    assert abs(r["check"]) < 1e-6
    rows.append(r)
a = pd.DataFrame(rows)
a.to_csv(out / "causes.csv", index=False)
for nm, lo, hi in (("11-18 Jan", CUTOVER, "2026-01-18"), ("19-30 Jan", FLEET_ON, "2026-01-30"), ("ten late nights", *TEN)):
    x = a[a.batch_date.between(lo, hi)]
    print(f"{nm} ({len(x)}): finish {hhmm(x.finish_s.mean())}, without causes {hhmm(x.without_causes_s.mean())};",
          "; ".join(f"{c} {x[c].mean():+.1f} (alone {x[c + '_undone_alone'].mean():+.1f}, calendar {x[c + '_calendar_order'].mean():+.1f})" for c in C))

# ---- plain ledger: order-file path, straight from the logs ---------------------------------
PATH = ["NX010", "NF010", "NA010", "NM010", "NM020", "NP010", "NP020"]
rows = []
for d, g in p.groupby("batch_date"):
    g = g.set_index("job_id")
    r, prev = dict(batch_date=d, file_s=g.rel["NX010"]), g.rel["NX010"]
    for j in PATH:
        r["wait_before_" + j] = g.slot_from[j] - prev
        r["run_" + j] = g.slot_s[j]
        prev = g.en[j]
    r["finish_s"] = prev
    r["tempdb_wait_on_path"] = g.tempdb_wait_s[PATH].sum()
    r["read_wait_on_path"] = g.data_read_wait_s[PATH].sum()
    rows.append(r)
pd.DataFrame(rows).to_csv(out / "path_ledger.csv", index=False)

# ---- each change request, replayed on the ten late nights ----------------------------------
tr = pd.read_csv(out / "slot_trial.csv")
cpu6, read6 = tr.cpu_factor.iloc[0], tr.read_factor.iloc[0]
ahead = {j: (5 if j in S.buydesk_chain else q) for j, q in S.prio.items()}
EVERY = set(C)


def slots_case(d, slots):
    """Slow-down measured at 6 slots. At 8 it is stretched on the trial's finding that the
    server gets through no more work in total: jobs run 8/6 as long again."""
    g = p[p.batch_date == d]
    up = 1.0 if slots == 6 else slots / 6
    dur = {r.job_id: r.cpu_s * cpu6 * up + r.data_read_wait_s * read6 * up + r.tempdb_wait_s + r.other_wait_s * cpu6 * up
           + r.slot_s - r.elapsed_s for r in g.itertuples()}
    rel = {j: 0 for j in S.clock if j in dur}
    rel["NX010"] = g[g.job_id == "NX010"].rel.iloc[0]
    return replay(dur, rel, S.prio, S.pred, slots)[1]


def both(x):
    return x[1]["NP020"], x[1]["NP060"], x[1]["NP050"]


rows = []
for d in L.index[(L.index >= TEN[0]) & (L.index <= TEN[1])]:
    k = dict(full=True)
    s6, s8 = slots_case(d, 6), slots_case(d, 8)
    cases = {
        "as logged": both(night(d, EVERY, **k)),
        "CR-0412 all-flash, full 60% on data files": both(night(d, EVERY, read_factor=0.4, **k)),
        "CR-0415 tempdb back to local NVMe": both(night(d, EVERY - {"tempdb"}, **k)),
        "CR-0416 at 6 slots (measured slow-down)": (s6["NP020"], s6["NP060"], s6["NP050"]),
        "CR-0416 at 8 slots (estimate)": (s8["NP020"], s8["NP060"], s8["NP050"]),
        "CR-0418 month boundaries": both(night(d, EVERY - {"boundary"}, **k)),
        "CR-0419 A_INV_SNAPSHOT at 35%": both(night(d, EVERY, scale={"NA050": 0.35}, **k)),
        "CR-0421 as written: fleet waits for P_BUYDESK": both(night(d, EVERY, hold=True, **k)),
        "CR-0421 as changed: Buy Desk path at priority 5": both(night(d, EVERY, prio=ahead, **k)),
        # every source closes its day at 22:30 and the order file follows, so no release time moves
        "CR-0422 calendar start 21:45": both(night(d, EVERY, **k)),
        "CR-0423 A_PRICE_WATERFALL at 50%": both(night(d, EVERY, scale={"NA040": 0.5}, **k)),
        "Plan: 0418 + 0421 changed + 0423 + 0415": both(night(d, EVERY - {"boundary", "tempdb"}, prio=ahead, scale={"NA040": 0.5}, **k)),
    }
    for c, (b, disp, inv) in cases.items():
        rows.append(dict(batch_date=d, case=c, buydesk_s=b, dispatch_s=disp, inventory_s=inv))
q = pd.DataFrame(rows)
q.to_csv(out / "requests_ten_nights.csv", index=False)
base = q[q.case == "as logged"].set_index("batch_date")
print("\nMean change on the ten late nights, minutes (minus = earlier)")
for c, g in q.groupby("case", sort=False):
    g = g.set_index("batch_date")
    print(f"  {c:50} Buy Desk {((g.buydesk_s - base.buydesk_s) / 60).mean():+6.1f} -> {hhmm(g.buydesk_s.mean())}"
          f"  late {sum(g.buydesk_s > READY_BY['NP020']):2}/10  dispatch {hhmm(g.dispatch_s.mean())} missed {sum(g.dispatch_s > READY_BY['NP060'])}"
          f"  inventory {((g.inventory_s - base.inventory_s) / 60).mean():+6.1f}")
