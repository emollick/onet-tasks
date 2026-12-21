#!/usr/bin/env python3
"""
Simulation of the outage message path: meter -> head end -> topic -> worker -> OMS database.

Every message is followed one at a time. The rules are those in OPS-SD-114 rev 7:
  * The head end has one outbound queue, first in first out, and sends at most `rate` a second.
  * partition = CRC-32(key) mod partitions; partitions = 4 x workers per node.
  * Partition p is read by worker p mod (workers running). A worker does one message at a time, in the order sent.
  * If a message is not posted within `timeout` seconds of a send, another copy joins the back of the
    outbound queue, up to three times. Copies already sent stay where they are.
  * A copy of a message that is already posted is looked up, marked as a duplicate and dropped.

Run  python outage_path_model.py --help  for the options, or see README.txt.
Needs Python 3.9 or later, numpy and openpyxl. No other packages.
"""
import argparse, csv, datetime as dt, heapq, json, math, os, sys, zlib
from collections import deque
import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
TYPES = ("LAST_GASP", "MOMENTARY", "POWER_UP")
NODES = 4


# ------------------------------------------------------------------ inputs
def load_params(path=None):
    """Numbers that are measured, not chosen. The file says where each one came from."""
    with open(path or os.path.join(HERE, "model_inputs.json")) as f:
        raw = json.load(f)
    return {k: v["value"] for k, v in raw.items()}


def load_incidents(path, sheet):
    """Read a storm sheet in the Emergency Planning layout. Times become seconds after midnight of day one."""
    import openpyxl
    ws = openpyxl.load_workbook(path, read_only=True, data_only=True)[sheet]
    rows = ws.iter_rows(values_only=True)
    col = {str(h).strip(): i for i, h in enumerate(next(rows)) if h is not None}
    need = ["Start", "Restored", "Substation", "Feeder", "Type", "Meters affected"]
    missing = [c for c in need if c not in col]
    if missing:
        raise SystemExit(f"Sheet {sheet!r} has no column {missing}")
    raw = [r for r in rows if r[col["Start"]] is not None]
    day = min(r[col["Start"]] for r in raw).replace(hour=0, minute=0, second=0, microsecond=0)
    out = []
    for r in raw:
        g = lambda c: r[col[c]]
        rest = g("Restored")
        out.append(dict(start=(g("Start") - day).total_seconds(),
                        restored=None if rest in (None, "") else (rest - day).total_seconds(),
                        substation=str(g("Substation")).zfill(4), feeder=str(g("Feeder")),
                        type=str(g("Type")).strip(), meters=int(g("Meters affected"))))
    return out


def relocate(incidents, feeders_csv, n):
    """The same storm with every substation swapped for another one at random. n picks the shuffle."""
    with open(feeders_csv, newline="") as f:
        subs = sorted({r["substation"] for r in csv.DictReader(f)})
    to = dict(zip(subs, np.random.default_rng([99, n]).permutation(subs)))
    return [dict(i, substation=str(to[i["substation"]]), feeder=str(to[i["substation"]]) + i["feeder"][4:])
            for i in incidents]


# ------------------------------------------------------------------ messages
def make_messages(incidents, p, seed=1, end=86400.0):
    """Draw the messages the meters get out, and when each one reaches the head end."""
    rng = np.random.default_rng([seed, 11])
    feeders = sorted({i["feeder"] for i in incidents})
    fx = {f: n for n, f in enumerate(feeders)}
    mt, fd, ty = [], [], []

    def add(when, inc, t):
        n = rng.binomial(inc["meters"], p["reach_" + TYPES[t]])
        mt.append(when + rng.uniform(0, p["meter_time_spread_s"], n))
        fd.append(np.full(n, fx[inc["feeder"]]))
        ty.append(np.full(n, t))

    for i in incidents:
        if i["type"].lower().startswith("mom"):
            add(i["start"], i, 1)
        else:
            add(i["start"], i, 0)
            if i["restored"] is not None and i["restored"] < end:
                add(i["restored"], i, 2)
    mt, fd, ty = map(np.concatenate, (mt, fd, ty))
    mesh = np.empty(len(mt))
    for t, name in enumerate(TYPES):
        k = ty == t
        mesh[k] = rng.lognormal(p[f"mesh_mu_{name}"], p[f"mesh_sigma_{name}"], k.sum())
    arr = mt + mesh
    o = np.argsort(arr, kind="stable")
    # service-time scatter, one value for each message and each possible copy, mean 1
    s = p["service_sigma"]
    noise = np.random.default_rng([seed, 12]).lognormal(-s * s / 2, s, (4, len(o)))
    return dict(meter_time=mt[o], arrive=arr[o], feeder=fd[o], type=ty[o], feeders=feeders, noise=noise)


# ------------------------------------------------------------------ service times
def service_tables(p, n_workers, site, contention="full"):
    """Mean ms for a posted message and for a duplicate, by number of busy workers (index 0 unused)."""
    rtt = p["rtt_appleton_ms"] if site == "Appleton" else p["rtt_milwaukee_ms"]
    xs = [float(k) for k in p["contention_ms"]]
    ys = [float(v) for v in p["contention_ms"].values()]
    top = (ys[-1] - ys[-2]) / (xs[-1] - xs[-2])

    def extra(n):
        return ys[-1] + top * (n - xs[-1]) if n > xs[-1] else float(np.interp(n, xs, ys))

    post_db, dup_db = p["post_db_ms"] + p["app_ms"], p["dup_db_ms"] + p["app_ms"]
    post_net, dup_net = p["post_round_trips"] * rtt, p["dup_round_trips"] * rtt
    ref = post_db + p["post_round_trips"] * p["rtt_milwaukee_ms"]
    post, dup = [0.0], [0.0]
    for n in range(1, n_workers + 1):
        if contention == "diluted" and site == "Appleton":
            # less waiting, because workers are on the link and not in the database for part of the time
            m = float(n)
            for _ in range(200):
                e = extra(max(1.0, m))
                m = 0.5 * m + 0.5 * n * (ref + e) / (post_db + post_net + e)
            e = extra(max(1.0, m))
        else:
            e = extra(n)
        e *= p.get("contention_scale", 1.0)
        post.append(post_db + post_net + e)
        dup.append(dup_db + dup_net + p["dup_contention_share"] * e)
    return post, dup


# ------------------------------------------------------------------ the path
def simulate(msgs, p, workers=6, key="substation", timeout=120.0, rate=90.0, nodes_out=0,
             site="Milwaukee", contention="full", loss=0.0, seed=1, trace=False):
    """Run one storm through the path. Returns a dict of arrays, one entry for each message."""
    parts = NODES * workers
    running = (NODES - nodes_out) * workers
    names = msgs["feeders"]
    kf = (lambda f: f) if key == "feeder" else (lambda f: f.split("-")[0])
    fpart = np.array([zlib.crc32(kf(f).encode()) % parts for f in names])
    part = fpart[msgs["feeder"]]
    wk = (part % running).tolist()
    arrive = msgs["arrive"].tolist()
    noise = [a.tolist() for a in msgs["noise"]]
    post_ms, dup_ms = service_tables(p, running, site, contention)
    post_s, dup_s = [x / 1000 for x in post_ms], [x / 1000 for x in dup_ms]
    N = len(arrive)
    gap, maxsend, INF = 1.0 / rate, 1 + p["max_redeliveries"], math.inf
    posted = [INF] * N
    first_sent = [0.0] * N
    sends = [0] * N
    queue = [deque() for _ in range(running)]
    idle = [True] * running
    copies, timers, fin = deque(), deque(), []
    push, pop = heapq.heappush, heapq.heappop
    lost = None
    if loss > 0:
        lost = (np.random.default_rng([seed, 13]).random((4, N)) < loss).tolist()
    i, busy, free_at = 0, 0, -INF
    log_send, log_done = [], []
    while True:
        # next send: the older of the next new message and the next copy
        a = arrive[i] if i < N else INF
        c = copies[0][0] if copies else INF
        q = a if a <= c else c
        ts = q if q > free_at else free_at
        tf = fin[0][0] if fin else INF
        tt = timers[0][0] if timers else INF
        if tf <= ts and tf <= tt:
            if tf == INF:
                break
            _, w, m, snd, start = pop(fin)
            dupe = posted[m] < INF
            if not dupe:
                posted[m] = tf
            if trace:
                log_done.append((snd, start, tf, m, dupe))
            busy -= 1
            if queue[w]:
                m, snd, k = queue[w].popleft()
                busy += 1
                d = (post_s if posted[m] == INF else dup_s)[busy] * noise[k][m]
                push(fin, (tf + d, w, m, snd, tf))
            else:
                idle[w] = True
        elif tt <= ts:
            _, m = timers.popleft()
            if posted[m] == INF and sends[m] < maxsend:
                copies.append((tt, m))
        else:
            if ts == INF:
                break
            if a <= c:
                m = i
                i += 1
                first_sent[m] = ts
            else:
                m = copies.popleft()[1]
            free_at = ts + gap
            k = sends[m]
            sends[m] = k + 1
            if trace:
                log_send.append((q, ts, m))
            timers.append((ts + timeout, m))
            if lost is not None and lost[k][m]:
                continue
            w = wk[m]
            if idle[w]:
                idle[w] = False
                busy += 1
                d = (post_s if posted[m] == INF else dup_s)[busy] * noise[k][m]
                push(fin, (ts + d, w, m, ts, ts))
            else:
                queue[w].append((m, ts, k))
    r = dict(posted=np.array(posted), first_sent=np.array(first_sent), sends=np.array(sends), part=part,
             worker=np.array(wk), running=running, partitions=parts)
    r["latency"] = r["posted"] - msgs["meter_time"]
    if trace:
        r["log_send"], r["log_done"] = np.array(log_send), np.array(log_done)
    return r


# ------------------------------------------------------------------ SR-009 objectives
def hhmm(sec):
    sec = int(sec)
    return f"{sec // 3600 % 24:02d}:{sec // 60 % 60:02d}"


def score(msgs, r):
    """Objectives A and B of SR-009 rev 4."""
    lat, mt = r["latency"], msgs["meter_time"]
    win = (mt // 900).astype(int)
    windows = []
    for w in np.unique(win):
        k = win == w
        n = int(k.sum())
        windows.append(dict(window=hhmm(w * 900), messages=n, judged=n >= 200,
                            pct_5min=100.0 * float((lat[k] <= 300).mean()),
                            p95_min=float(np.percentile(lat[k], 95)) / 60, max_min=float(lat[k].max()) / 60,
                            over_15=int((lat[k] > 900).sum())))
    judged = [w for w in windows if w["judged"]]
    worst = min(judged, key=lambda w: w["pct_5min"])
    sub = np.array([f.split("-")[0] for f in msgs["feeders"]])[msgs["feeder"]]
    subs = []
    late = lat > 300
    for s in np.unique(sub[late]):
        k = sub == s
        l = k & late
        subs.append(dict(substation=str(s), messages=int(k.sum()), late_5=int(l.sum()),
                         late_15=int((lat[k] > 900).sum()), max_min=float(lat[k].max()) / 60,
                         partitions=" ".join(map(str, sorted({int(x) for x in r["part"][l]}))),
                         first_late=hhmm(mt[l].min()), last_late=hhmm(mt[l].max())))
    subs.sort(key=lambda d: -d["late_5"])
    im = int(np.argmax(lat))
    wait = r["posted"] - r["first_sent"]
    return dict(A_met=worst["pct_5min"] >= 95.0, B_met=bool(lat.max() <= 900),
                worst_window=worst["window"], worst_pct=worst["pct_5min"],
                windows_failed=sum(w["pct_5min"] < 95 for w in judged), windows_judged=len(judged),
                failed_list=" ".join(w["window"] for w in judged if w["pct_5min"] < 95),
                late_5=int(late.sum()), late_15=int((lat > 900).sum()), max_min=float(lat.max()) / 60,
                max_at=hhmm(mt[im]), max_substation=str(sub[im]), p99_min=float(np.percentile(lat, 99)) / 60,
                messages=len(lat), duplicates=int(r["sends"].sum() - len(lat)),
                max_headend_min=float((r["first_sent"] - msgs["arrive"]).max()) / 60,
                max_wait_s=float(wait.max()), windows=windows, substations=subs)


def run_case(incidents, p, seeds=(1,), **settings):
    """One case, one score for each seed."""
    out = []
    for s in seeds:
        m = make_messages(incidents, p, s)
        out.append(score(m, simulate(m, p, seed=s, **settings)))
    return out


# ------------------------------------------------------------------ command line
def main():
    a = argparse.ArgumentParser(description="Run one storm through the outage message path.")
    a.add_argument("--storm", required=True, help="workbook with the storm, e.g. planning_storms_2026.xlsx")
    a.add_argument("--sheet", required=True, help='sheet name, e.g. "Level 4"')
    a.add_argument("--workers", type=int, default=6, help="workers per node: 6, 9 or 12 (default 6)")
    a.add_argument("--key", choices=["substation", "feeder"], default="substation")
    a.add_argument("--timeout", type=float, default=120, help="acknowledgement timeout, s (60 to 900)")
    a.add_argument("--rate", type=float, default=90, help="head-end forward rate, a second (30 to 200)")
    a.add_argument("--nodes-out", type=int, default=0, choices=[0, 1, 2, 3])
    a.add_argument("--site", choices=["Milwaukee", "Appleton"], default="Milwaukee")
    a.add_argument("--contention", choices=["full", "diluted"], default="full",
                   help="lock waits when running from Appleton; see README.txt")
    a.add_argument("--loss", type=float, default=0.0, help="share of sends lost on the way (default 0)")
    a.add_argument("--seeds", type=int, default=3, help="number of repeats with fresh random draws (default 3)")
    a.add_argument("--relocate", type=int, metavar="N",
                   help="swap the substations at random (shuffle number N); needs --feeders")
    a.add_argument("--feeders", help="path to feeders.csv, for --relocate")
    a.add_argument("--inputs", help="another model_inputs.json")
    a.add_argument("--csv", help="write the 15-minute windows and substations to this file")
    v = a.parse_args()
    if v.workers not in (6, 9, 12) or not 60 <= v.timeout <= 900 or not 30 <= v.rate <= 200:
        print("Note: these settings are outside the ranges in OPS-SD-114.", file=sys.stderr)
    p = load_params(v.inputs)
    inc = load_incidents(v.storm, v.sheet)
    if v.relocate is not None:
        if not v.feeders:
            raise SystemExit("--relocate needs --feeders feeders.csv")
        inc = relocate(inc, v.feeders, v.relocate)
    res = run_case(inc, p, range(1, v.seeds + 1), workers=v.workers, key=v.key, timeout=v.timeout, rate=v.rate,
                   nodes_out=v.nodes_out, site=v.site, contention=v.contention, loss=v.loss)
    print(f"{v.sheet}: {v.site}, {NODES - v.nodes_out} nodes, {v.workers} workers a node, {v.key} key, "
          f"timeout {v.timeout:g} s, rate {v.rate:g}/s")
    for s, r in enumerate(res, 1):
        print(f"  repeat {s}: A {'met' if r['A_met'] else 'NOT MET'} (worst window {r['worst_window']}, "
              f"{r['worst_pct']:.1f}% in 5 min, {r['windows_failed']} of {r['windows_judged']} windows below 95%)  "
              f"B {'met' if r['B_met'] else 'NOT MET'} (latest {r['max_min']:.1f} min, meter time {r['max_at']}, "
              f"substation {r['max_substation']}; {r['late_15']} over 15 min)  "
              f"{r['messages']} messages, {r['duplicates']} extra copies")
    r = res[0]
    print("  Substations with messages over 5 minutes, repeat 1:")
    for d in r["substations"][:15]:
        print(f"    {d['substation']}: {d['late_5']} of {d['messages']} late, latest {d['max_min']:.1f} min, "
              f"meter times {d['first_late']} to {d['last_late']}")
    if not r["substations"]:
        print("    none")
    if v.csv:
        with open(v.csv, "w", newline="") as f:
            w = csv.writer(f)
            for name in ("windows", "substations"):
                if r[name]:
                    w.writerow(["repeat"] + list(r[name][0]))
                    for s, x in enumerate(res, 1):
                        w.writerows([s] + list(d.values()) for d in x[name])
                    w.writerow([])
        print("  Wrote", v.csv)


if __name__ == "__main__":
    main()
