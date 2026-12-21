# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## model/model\_inputs.json

[Open the file](output/model/model_inputs.json) · JSON data, 4 KB

```
{
 "reach_LAST_GASP": {
  "value": 0.735,
  "unit": "share of meters affected",
  "source": "storm_2025-07-29_message_sample.csv: 4,227 first sends in a 1-in-25 meter sample, against 143,777 meters affected in the Incidents sheet (Restored before midnight for power-ups)"
 },
 "reach_MOMENTARY": {
  "value": 0.523,
  "unit": "share of meters affected",
  "source": "storm_2025-07-29_message_sample.csv: 3,642 first sends in a 1-in-25 meter sample, against 174,060 meters affected in the Incidents sheet (Restored before midnight for power-ups)"
 },
 "reach_POWER_UP": {
  "value": 0.957,
  "unit": "share of meters affected",
  "source": "storm_2025-07-29_message_sample.csv: 4,322 first sends in a 1-in-25 meter sample, against 112,948 meters affected in the Incidents sheet (Restored before midnight for power-ups)"
 },
 "mesh_mu_LAST_GASP": {
  "value": 2.089,
  "unit": "ln seconds",
  "source": "storm_2025-07-29_message_sample.csv: headend_received minus meter_time, lognormal fit, median 8.1 s"
 },
 "mesh_sigma_LAST_GASP": {
  "value": 0.74,
  "unit": "ln seconds",
  "source": "Same fit"
 },
 "mesh_mu_MOMENTARY": {
  "value": 3.239,
  "unit": "ln seconds",
  "source": "storm_2025-07-29_message_sample.csv: headend_received minus meter_time, lognormal fit, median 25.5 s"
 },
 "mesh_sigma_MOMENTARY": {
  "value": 0.505,
  "unit": "ln seconds",
  "source": "Same fit"
 },
 "mesh_mu_POWER_UP": {
  "value": 3.582,
  "unit": "ln seconds",
  "source": "storm_2025-07-29_message_sample.csv: headend_received minus meter_time, lognormal fit, median 36.0 s"
 },
 "mesh_sigma_POWER_UP": {
  "value": 0.449,
  "unit": "ln seconds",
  "source": "Same fit"
 },
 "meter_time_spread_s": {
  "value": 2.0,
  "unit": "s",
  "source": "storm_2025-07-29_message_sample.csv: meter times fall 0 to 2 s after the incident's Start or Restored time"
 },
 "post_db_ms": {
  "value": 65.3,
  "unit": "ms",
  "source": "sql_trace_2026-06-17.txt: 65.30 s at the database for 1,000 posted messages"
 },
 "dup_db_ms": {
  "value": 21.7,
  "unit": "ms",
  "source": "sql_trace_2026-06-17.txt: 21.70 s at the database for 1,000 duplicates"
 },
 "post_round_trips": {
  "value": 17,
  "unit": "per message",
  "source": "sql_trace_2026-06-17.txt: 17,000 for 1,000 posted messages"
 },
 "dup_round_trips": {
  "value": 4,
  "unit": "per message",
  "source": "sql_trace_2026-06-17.txt: 4,000 for 1,000 duplicates"
 },
 "rtt_milwaukee_ms": {
  "value": 0.2,
  "unit": "ms",
  "source": "BC-27 rev 3 section 5; same figure in sql_trace_2026-06-17.txt"
 },
 "rtt_appleton_ms": {
  "value": 4.0,
  "unit": "ms",
  "source": "BC-27 rev 3 section 5, measured 24 February 2026"
 },
 "app_ms": {
  "value": 1.5,
  "unit": "ms",
  "source": "Remainder: storm_2025-07-29_message_sample.csv shows 70.2 ms a posted message and 24.0 ms a duplicate with one worker busy; the trace plus round trips gives 68.7 and 22.5"
 },
 "service_sigma": {
  "value": 0.473,
  "unit": "ln",
  "source": "storm_2025-07-29_message_sample.csv: spread of finished minus started for posted messages, lognormal. The load test percentiles give the same shape"
 },
 "contention_ms": {
  "value": {
   "1": 0.0,
   "2": 1.3,
   "4": 3.1,
   "8": 11.2,
   "12": 22.0,
   "16": 37.1,
   "20": 55.8,
   "24": 77.5,
   "30": 118.8,
   "36": 169.4,
   "42": 224.6,
   "48": 292.2
  },
  "unit": "ms added, by workers busy",
  "source": "load_test_2026-05.xlsx, Runs: mean at each worker count less the mean at one worker. Checked against the storm up to 8 busy (storm slope 1.07 +/- 0.22 times the test)"
 },
 "dup_contention_share": {
  "value": 0.46,
  "unit": "share of the posted figure",
  "source": "storm_2025-07-29_message_sample.csv: slope of duplicate time on workers busy"
 },
 "max_redeliveries": {
  "value": 3,
  "unit": "per message",
  "source": "settings_export_2026-08-03.json; OPS-SD-114 section 5, fixed"
 }
}
```

## model/outage\_path\_model.py

[Open the file](output/model/outage_path_model.py) · Python code, 16 KB

```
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
```

## model/README.txt

[Open the file](output/model/README.txt) · text, 3 KB

```
OUTAGE MESSAGE PATH MODEL

What you need
  Python 3.9 or later with numpy and openpyxl (pip install numpy openpyxl).
  Keep the files in this folder together.

Files
  outage_path_model.py   the model
  model_inputs.json      measured inputs (service times, lock waits, delays), each with its source
  run_review_cases.py    repeats the runs in the report

Run one storm
  python outage_path_model.py --storm planning_storms_2026.xlsx --sheet "Level 4"
      today's settings, all nodes running in Milwaukee

  python outage_path_model.py --storm planning_storms_2026.xlsx --sheet "Level 4" --nodes-out 1
         --workers 12 --key feeder --timeout 480 --rate 120          (type it on one line)
      the recommended settings with one node out

  Option        Meaning                                         Default
  --workers     workers per node (6, 9 or 12)                   6
  --key         substation or feeder                            substation
  --timeout     acknowledgement timeout, 60 to 900 s            120
  --rate        head-end forward rate, 30 to 200 a second       90
  --nodes-out   application nodes out from the start            0
  --site        Milwaukee or Appleton                           Milwaukee
  --seeds       repeats with fresh random draws                 3
  --csv FILE    write the 15-minute windows and substations
  --loss        share of sends lost on the way, e.g. 0.002      0
  --contention  full or diluted, see below                      full
  --relocate N --feeders feeders.csv
                the same storm over other substations, picked at random (shuffle number N)
  --inputs      another inputs file in place of model_inputs.json

  Level 3 takes about 2 seconds a repeat and Level 4 about 5 (longer with today's settings from Appleton).

Run another storm
  Put it in a sheet laid out like the planning storms, with these column names in row 1:
      Start, Restored, Substation, Feeder, Type, Meters affected
  Start and Restored are dates with times. Leave Restored empty for a momentary. Type is Sustained or
  Momentary. Feeder is written as in feeders.csv, e.g. 0746-03. Power returning after midnight of the first
  day is left out. Example, last year's storm on today's settings:
      python outage_path_model.py --storm storm_2025-07-29_operations.xlsx --sheet Incidents

  To check the July 2025 run, use --workers 4: there were 16 workers then.

Repeat the report
  python run_review_cases.py --data FOLDER --out results --seeds 5
      FOLDER holds planning_storms_2026.xlsx and storm_2025-07-29_operations.xlsx. About 20 minutes.
      The same seeds give the same numbers as the workbook.
      To try other settings in every case, add a line to SETS near the top of the script.

Change an input
  Copy model_inputs.json, edit the "value", and pass it with --inputs. post_round_trips is the number of
  trips to the database for each message, which a release that batches its statements would change.
  Add "contention_scale": {"value": 1.5} to raise all lock waits by half.

Lock waits from Appleton
  The load test gives the waits by number of busy workers, with the workers next to the database.
  "full" uses the same waits in Appleton. "diluted" lowers them because workers there spend part of each
  message on the link and not in the database. Nobody has measured it. The report uses "full", which gives
  later messages.

Not in the model
  The 20-minute move to Appleton, a node failing partway through a storm, loss of the database, and other
  work on the database.
```

## model/run\_review\_cases.py

[Open the file](output/model/run_review_cases.py) · Python code, 4 KB

```
#!/usr/bin/env python3
"""
Repeats the runs behind the storm readiness report: July 29, 2025, then the five review cases under each
combination of settings in SETS. Writes runs.csv, windows.csv and substations.csv to the --out folder.

  python run_review_cases.py --data FOLDER_WITH_STORM_WORKBOOKS --out results --seeds 5

About 20 to 30 minutes for everything at 5 seeds. Use --sets "Today" "Recommended" for just those two.
"""
import argparse, csv, os, time
from outage_path_model import load_params, load_incidents, make_messages, simulate, score

# case: (storm sheet, nodes out, site)
CASES = {1: ("Level 3", 0, "Milwaukee"), 2: ("Level 4", 0, "Milwaukee"), 3: ("Level 4", 1, "Milwaukee"),
         4: ("Level 3", 0, "Appleton"), 5: ("Level 4", 0, "Appleton")}
# name: (workers per node, key, acknowledgement timeout s, forward rate a second)
SETS = {
    "Today": (6, "substation", 120, 90),
    "Recommended": (12, "feeder", 480, 120),
    # one change at a time
    "Only 12 workers": (12, "substation", 120, 90),
    "Only rate 150": (6, "substation", 120, 150),
    "12 workers and rate 150": (12, "substation", 120, 150),
    "Only feeder key": (6, "feeder", 120, 90),
    "Only rate 120": (6, "substation", 120, 120),
    "Only timeout 480 s": (6, "substation", 480, 90),
    # the recommended set with one part put back to today's value
    "Set without feeder key": (12, "substation", 480, 120),
    "Set without 12 workers": (6, "feeder", 480, 120),
    "Set without timeout 480 s": (12, "feeder", 120, 120),
    "Set without rate 120": (12, "feeder", 480, 90),
    # near alternatives
    "Feeder key and rate 120": (6, "feeder", 120, 120),
    "Set with 9 workers": (9, "feeder", 480, 120),
    "Set with rate 150": (12, "feeder", 480, 150),
}


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--data", required=True, help="folder with the two storm workbooks")
    a.add_argument("--out", default="results")
    a.add_argument("--seeds", type=int, default=5)
    a.add_argument("--sets", nargs="*", help="only these sets")
    v = a.parse_args()
    os.makedirs(v.out, exist_ok=True)
    p = load_params()
    plan = os.path.join(v.data, "planning_storms_2026.xlsx")
    july = load_incidents(os.path.join(v.data, "storm_2025-07-29_operations.xlsx"), "Incidents")
    storms = {s: load_incidents(plan, s) for s in ("Level 3", "Level 4")}
    runs, wins, subs = [], [], []

    def keep(name, case, seed, W, K, T, R, out, site, msgs, r):
        s = score(msgs, r)
        head = dict(set=name, case=case, seed=seed)
        for d in s.pop("windows"):
            wins.append({**head, **d})
        for d in s.pop("substations"):
            subs.append({**head, **d})
        runs.append({**head, "workers_per_node": W, "key": K, "timeout_s": T, "rate_per_s": R, "nodes_out": out,
                     "site": site, **s})

    t0 = time.time()
    for seed in range(1, v.seeds + 1):
        if not v.sets:
            m = make_messages(july, p, seed)
            keep("As run July 2025", "July 2025", seed, 4, "substation", 120, 90, 0, "Milwaukee", m,
                 simulate(m, p, workers=4))
        for level in ("Level 3", "Level 4"):
            m = make_messages(storms[level], p, seed)
            for name, (W, K, T, R) in SETS.items():
                if v.sets and name not in v.sets:
                    continue
                for c, (lv, out, site) in CASES.items():
                    if lv == level:
                        r = simulate(m, p, workers=W, key=K, timeout=T, rate=R, nodes_out=out, site=site, seed=seed)
                        keep(name, c, seed, W, K, T, R, out, site, m, r)
        print(f"seed {seed} done, {time.time() - t0:.0f} s", flush=True)
        for fn, rows in (("runs", runs), ("windows", wins), ("substations", subs)):
            with open(os.path.join(v.out, fn + ".csv"), "w", newline="") as f:
                w = csv.DictWriter(f, list(rows[0]))
                w.writeheader()
                w.writerows(rows)


if __name__ == "__main__":
    main()
```

## outage\_message\_path\_report.docx

[Open the file](output/outage_message_path_report.docx) · Word document, 202 KB

For the storm readiness review, August 20, 2026. Objectives A and B are those in SR-009 rev 4.

#### The answer

**Today's settings miss objective A in all five cases**, and miss B in all but Case 1. In a Level 4 storm some messages would be 35 minutes late, and 111 minutes late from Appleton.

**One set of allowed settings meets both objectives in Cases 1 to 4: feeder key, 12 workers a node, forward rate 120 a second, acknowledgement timeout 480 seconds.** This is the recommended set for the August 30 window.

**Case 5, Level 4 from Appleton, misses A with any settings we are allowed.** On the recommended set its worst 15-minute window has 77% posted within 5 minutes, 18 points short. B is on its limit: the latest message took 14 to 16 minutes across five repeats.

| **Case**                  | **Today: A, worst window** | **Today: B, latest** | **Recommended: A, worst window** | **Recommended: B, latest** |
|---------------------------|----------------------------|----------------------|----------------------------------|----------------------------|
| 1\. Level 3, all nodes    | Missed, 85%                | Met, 13 min          | Met, 100%                        | Met, 7 min                 |
| 2\. Level 4, all nodes    | Missed, 0%                 | Missed, 35 min       | Met, 100%                        | Met, 8 min                 |
| 3\. Level 4, one node out | Missed, 0%                 | Missed, 40 min       | Met, 98%                         | Met, 8 min                 |
| 4\. Level 3, Appleton     | Missed, 66%                | Missed, 44 min       | Met, 97%                         | Met, 8 min                 |
| 5\. Level 4, Appleton     | Missed, 0%                 | Missed, 111 min      | Missed, 77%                      | Missed, 16 min (limit)     |

Worst window is the lowest share posted within 5 minutes in any 15-minute window; A needs 95%. B needs the latest message at 15 minutes or less. Figures are the worst of five repeats.

**Settings to install on August 30**

| **Setting**             | **Now**           | **Recommended**    | **Needed for**                          |
|-------------------------|-------------------|--------------------|-----------------------------------------|
| Topic key               | Substation        | Feeder             | All five cases                          |
| Forward rate            | 90 a second       | 120 a second       | Level 4: Cases 2, 3 and 5               |
| Workers per node        | 6 (24 partitions) | 12 (48 partitions) | One node out: Case 3. Also helps Case 5 |
| Acknowledgement timeout | 120 s             | 480 s              | Case 5 only                             |

**Why it happens.** All messages with the same key go to one worker, and one worker posts about 14 messages a second, or 7 from Appleton. The key is the substation, so when a substation is lost its thousands of messages queue for a single worker while others sit idle. In the July 2025 message sample, no more than 8 of the 16 workers were ever busy at once. Messages that wait longer than the timeout are then sent again, up to three times, which lengthens the same queue.

#### Today's settings, case by case

| **No.** | **Windows below 95% (start times)**             | **Latest message**        | **Over 15 min**    | **Substations affected**                                                                                           |
|---------|-------------------------------------------------|---------------------------|--------------------|--------------------------------------------------------------------------------------------------------------------|
| 1       | 2 of 30: 17:00 and 17:45                        | 13 min, meter time 17:48  | None               | 0335, lost at 17:08, and five that share partition 23 with it: 0595, 0218, 0377, 0581, 0611                        |
| 2       | 8 of 30: 17:00 to 18:45                         | 35 min, meter time 18:02  | 171,000 of 879,000 | Nearly all of the 138. Worst: 0534 and 0148, both lost at 17:09 and both in partition 11; then 0324, 0902 and 0954 |
| 3       | 10 of 30: 16:45 to 19:00                        | 40 min, meter time 18:02  | 295,000            | Nearly all. The same five are worst                                                                                |
| 4       | 8 of 30: 17:00 to 18:00, 18:30, 18:45 and 19:30 | 44 min, meter time 17:58  | 18,000 of 392,000  | 45\. Worst: partition 23 (0335, 0377, 0218, 0611, 0595) and partition 21 (0937, 0246, 0204, 0826, 0619)            |
| 5       | 19 of 30: 16:45 to 20:45, 21:15 and 21:30       | 111 min, meter time 18:02 | 539,000 of 879,000 | All 138. Worst: 0534, 0148, 0324, 0902                                                                             |

**Share of messages posted within 5 minutes, by 15-minute window**

(picture)

#### What each change does

| **Settings**                                | **Case 1** | **Case 2** | **Case 3** | **Case 4** | **Case 5** |
|---------------------------------------------|------------|------------|------------|------------|------------|
| Today                                       | 85 / 13    | 0 / 35     | 0 / 40     | 66 / 44    | 0 / 111    |
| Raul: 12 workers only                       | 89 / 13    | 0 / 33     | 0 / 34     | 83 / 27    | 0 / 93     |
| Sean: rate 150 only                         | 85 / 14    | 58 / 62    | 0 / 72     | 66 / 48    | 0 / 142    |
| Both of these                               | 89 / 14    | 71 / 50    | 70 / 50    | 83 / 29    | 0 / 130    |
| Step 1: feeder key                          | 100 / 7    | 0 / 15.4   | 0 / 20     | 97 / 8     | 0 / 37     |
| Step 2: and rate 120                        | 100 / 7    | 97 / 9     | 4 / 37     | 97 / 8     | 0 / 37     |
| Step 3: and 12 workers                      | 100 / 7    | 100 / 8    | 97 / 9     | 97 / 8     | 0 / 27     |
| **Step 4: and timeout 480 s (recommended)** | 100 / 7    | 100 / 8    | 98 / 8     | 97 / 8     | 77 / 16    |
| Recommended, with 9 workers                 | 100 / 7    | 98 / 7     | 97 / 8     | 97 / 8     | 77 / 19    |

Each cell: worst window, % within 5 minutes / latest message, minutes. Green meets A and B in all five repeats.

- **Feeder key.** It is needed in every case, and it is enough by itself for Cases 1 and 4. With the substation key no combination we are allowed meets A in any case. With it, a lost substation is shared among several workers, and each feeder's messages stay in order as OPS-SD-114 requires.

- **Forward rate 120.** It is needed for Level 4, where 90 a second leaves messages waiting nearly 9 minutes at the head end. Sean is right that the head end holds us back there. Raised alone, though, it only moves the queue to the busiest workers, and more messages time out and are sent again: the latest message goes from 35 to 62 minutes. Any rate from 105 to 200 works in Cases 1 to 4. The set uses 120 because that is below the 132 a second that 48 busy workers can post.

- **12 workers.** Raul is right that we need more, for Case 3: with a node out and 6 workers a node, A reaches only 88%. Nine a node also passes Cases 1 to 4, but only just in Case 3. It fails there if database work is 10% slower or there are 10% more messages; 12 holds in both. In Case 5, 12 workers cuts messages over 15 minutes from about 3,200 to one at most.

- **Timeout 480 seconds.** Cases 1 to 4 pass without it. It is there for Case 5, where it brings the latest message from 27 to 16 minutes and stops about 250,000 repeat sends. If you want one change fewer, this is the one to leave out. It stops at 480 because a message lost once on the way can then still post within 15 minutes in Cases 1 to 4.

#### How far Case 5 misses

On the recommended set, 7 or 8 of the 30 windows fall below 95%, all between 16:45 and 19:15. About 76,000 of 879,000 messages take more than 5 minutes, spread over some 100 substations. 0148, 0608, 0534, 0617 and 0322 have the most. The latest are from power lost or restored at about 17:30 to 17:37. The highest A reaches anywhere in the allowed ranges is 83%. Each message makes 17 trips to the database in Milwaukee, at 4.0 ms a trip from Appleton against 0.2 ms. In the model, cutting the trips to 8 would meet both objectives. That is a software change, so it is one for after the winter.

#### Does the model reproduce July 29, 2025?

Yes. It was run as the path was that day, with 16 workers, and compared with the logs.

| **Measure**                                            | **Logs**            | **Model, five repeats**             |
|--------------------------------------------------------|---------------------|-------------------------------------|
| Messages sent, with repeat copies                      | 345,429             | 345,676 to 346,015                  |
| Most messages waiting in partition 6 (substation 0746) | 24,881              | 25,101 to 25,596                    |
| Oldest message waiting in partition 6                  | 13.4 min            | 13.5 to 13.7 min                    |
| Posted within 5 min, windows 17:15 and 18:00           | 85% and 75%         | 85% and 73 to 74%                   |
| Latest last gasp and latest power-up from 0746         | 10.2 and 13.1 min\* | 10.2 to 10.5 and 12.0 to 14.7 min\* |

\* Both from a sample of 1 meter in 25.

**Messages waiting in partition 6, July 29, 2025**

(picture)

This also answers Ingrid's question about what is different this year. Run on today's settings, the same storm still has its worst window at 77% and its latest message at about 15 minutes. March's extra workers did not help 0746. On the recommended set every message posts within 5 minutes.

#### How far the predictions can be trusted

- **Well supported: today's settings fail, and the key is the reason.** The model matches July closely. The share of meters that report, radio delays and posting times were measured from that storm, so the message total is not an independent check. The queues, the late messages and the repeat sends were not fitted.

- **Less certain: exact figures with many workers busy.** The July sample never shows more than 8 busy. Beyond that the model relies on the May load test, which spread messages evenly and used a smaller database. The model adds the extra time production takes: 70 ms a message against 54 with one worker busy. With lock waits 50% higher, database work 20% slower, or 10% more messages, Cases 1 to 4 still pass (A stays at 95.8% or better). Case 5 falls to between 33% and 68%.

- **Least certain: Appleton.** The only real run there posted 41 messages. If workers there wait less for locks, which is plausible, Case 5 reaches 90% and 11 minutes. It still misses A.

- **A real storm will hit other substations.** The planning storms were also run over other substations, picked at random, 40 times. The recommended set met Cases 1 to 3 all 40 times and Case 4 in 33. With 9 workers a node, Cases 1 to 4 passed 40, 39, 30 and 29 times.

- **Not in the model:** the move to Appleton, a node failing partway through a storm, or slower radio traffic in a storm larger than July's.

#### What needs to happen

- **At the review:** approve the four settings for August 30, and accept that Case 5 misses SR-009 this winter.

- **Before August 30:** a Level 3 storm would miss A on today's settings. Ask Paul Jenkins whether the window can come forward.

- **In the window:** change the four standby nodes in Appleton too. The settings export lists them separately, at 6 workers. After the restart, check for 48 partitions and that feeder 0746-03 lands in partition 4.

- **Tell Storm Response:** BC-27 allows 20 minutes for the move to Appleton, and posting stops for most of it. A move during a storm would very likely miss B whatever the settings. Cases 4 and 5 assume the path is already there.

## outage\_message\_path\_results.xlsx

[Open the file](output/outage_message_path_results.xlsx) · Excel workbook, 344 KB

**Sheet: Read me**

| Outage message path: results and inputs |   |
|---|---|
| For the storm readiness review, August 20, 2026 |   |
| Sheet | What it holds |
| Summary | The five cases on today's settings and on the recommended set |
| Contributions | What each setting does alone, added in turn, and when left out |
| Runs | Every main run, one line for each repeat |
| July 2025 check | The model against the logs of July 29, 2025 |
| Windows | Every 15-minute window behind objective A |
| Substations | Late messages by substation |
| Settings search | 216 combinations of the allowed settings |
| Sensitivity | Results if the inputs are wrong |
| Other storm tracks | The planning storms over other substations |
| Inputs | Every model input with its source, and the assumptions |
| Terms |   |
| Recommended | 12 workers a node, feeder key, timeout 480 s, forward rate 120 a second |
| Repeat | The same storm with fresh random draws for which meters get through, how long messages take and how long posting takes |
| Worst window | The 15-minute window with the lowest share of messages posted within 5 minutes |
| Extra copies | Copies the head end sends when the acknowledgement timeout passes |

**Sheet: Summary**

| Five cases, today's settings and the recommended set |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Five repeats of each run with fresh random draws. The figures come from the Runs sheet by formula. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Objective A: at least 95% posted within 5 minutes in every 15-minute window. Objective B: nothing posted after 15 minutes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings | Case no. | Case | Objective A | Worst window, lowest % | Worst window, highest % | Windows below 95% (most) | Windows below 95% (repeat 1) | Objective B | Latest, lowest (min) | Latest, highest (min) | Meter time of latest (repeat 1) | Its substation (repeat 1) | Messages over 5 min (mean) | Messages over 15 min (mean) | Messages (mean) |
| Today | 1 | Level 3, all nodes | Missed | 84.7388 | 85.1025 | 2 | 17:00 17:45 | Met | 11.7742 | 13.2434 | 17:48 | 0335 | 9245.8 | 0 | 392128 |
| Today | 2 | Level 4, all nodes | Missed | 0 | 0 | 8 | 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 | Missed | 34.2362 | 35.0242 | 18:02 | 0534 | 451163 | 171261 | 878595 |
| Today | 3 | Level 4, one node out | Missed | 0 | 0 | 10 | 16:45 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 19:00 | Missed | 38.4522 | 39.5222 | 18:02 | 0534 | 503709 | 294906 | 878595 |
| Today | 4 | Level 3, Appleton | Missed | 65.5902 | 66.2463 | 8 | 17:00 17:15 17:30 17:45 18:00 18:30 18:45 19:30 | Missed | 42.8278 | 44.124 | 17:58 | 0218 | 46282.2 | 18150.2 | 392128 |
| Today | 5 | Level 4, Appleton | Missed | 0 | 0 | 19 | 16:45 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 19:00 19:15 19:30 19:45 20:00 20:15 20:30 20:45 21:15 21:30 | Missed | 109.181 | 110.714 | 18:02 | 0534 | 673922 | 538523 | 878595 |
| Recommended | 1 | Level 3, all nodes | Met | 99.9588 | 100 | 0 | None | Met | 4.1471 | 7.0157 | 20:37 | 0897 | 0.6 | 0 | 392128 |
| Recommended | 2 | Level 4, all nodes | Met | 99.988 | 99.9962 | 0 | None | Met | 5.8458 | 7.7021 | 17:45 | 0148 | 11.4 | 0 | 878595 |
| Recommended | 3 | Level 4, one node out | Met | 97.9406 | 98.6017 | 0 | None | Met | 7.0086 | 7.8388 | 17:04 | 0468 | 1866 | 0 | 878595 |
| Recommended | 4 | Level 3, Appleton | Met | 97.1523 | 97.8103 | 0 | None | Met | 6.6687 | 7.8641 | 17:10 | 0814 | 931 | 0 | 392128 |
| Recommended | 5 | Level 4, Appleton | Missed | 77.3216 | 77.8224 | 8 | 16:45 17:00 17:15 17:30 17:45 18:00 18:30 19:00 | Missed | 14.135 | 16.2422 | 17:37 | 0211 | 75722.4 | 0.4 | 878595 |
| Case 5 on the recommended set: objective B is on its limit. One message went over 15 minutes in each of repeats 2 and 3, none in the others. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Contributions**

| What each setting does |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lowest figure for A and latest message for B over five repeats, from the Runs sheet by formula. Green: met in all five repeats. Red: missed in at least one. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | 1 | 2 | 3 | 4 | 5 | 1 | 2 | 3 | 4 | 5 |
| Settings | Workers per node | Topic key | Timeout (s) | Rate (a second) | Case 1: A, worst window % | Case 2: A, worst window % | Case 3: A, worst window % | Case 4: A, worst window % | Case 5: A, worst window % | Case 1: B, latest (min) | Case 2: B, latest (min) | Case 3: B, latest (min) | Case 4: B, latest (min) | Case 5: B, latest (min) |
| Today's settings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Today | 6 | substation | 120 | 90 | 84.7388 | 0 | 0 | 65.5902 | 0 | 13.2434 | 35.0242 | 39.5222 | 44.124 | 110.714 |
| One change at a time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Only 12 workers | 12 | substation | 120 | 90 | 88.7598 | 0 | 0 | 82.9837 | 0 | 13.3052 | 33.4616 | 33.5866 | 27.4615 | 92.8607 |
| Only rate 150 | 6 | substation | 120 | 150 | 84.6986 | 58.2861 | 0 | 65.6934 | 0 | 13.6555 | 62.3214 | 71.5667 | 48.2304 | 142.453 |
| 12 workers and rate 150 | 12 | substation | 120 | 150 | 88.715 | 70.69 | 69.6613 | 82.6836 | 0 | 13.723 | 50.2792 | 49.9718 | 28.8897 | 129.683 |
| Only feeder key | 6 | feeder | 120 | 90 | 99.9588 | 0 | 0 | 97.1523 | 0 | 7.0165 | 15.396 | 19.5557 | 8.0413 | 37.3496 |
| Only rate 120 | 6 | substation | 120 | 120 | 84.7057 | 6.4423 | 0 | 66.7167 | 0 | 13.6136 | 50.5959 | 51.0806 | 47.4976 | 124.277 |
| Only timeout 480 s | 6 | substation | 480 | 90 | 86.2679 | 0 | 0 | 76.0039 | 0 | 10.9237 | 26.9418 | 27.4238 | 21.1897 | 101.829 |
| Building up the recommended set |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Only feeder key | 6 | feeder | 120 | 90 | 99.9588 | 0 | 0 | 97.1523 | 0 | 7.0165 | 15.396 | 19.5557 | 8.0413 | 37.3496 |
| Feeder key and rate 120 | 6 | feeder | 120 | 120 | 99.9588 | 97.1787 | 3.7562 | 97.0698 | 0 | 7.0157 | 9.1818 | 37.0946 | 8.241 | 36.6784 |
| Set without timeout 480 s | 12 | feeder | 120 | 120 | 99.9588 | 99.988 | 97.2265 | 97.1523 | 0 | 7.0157 | 7.7881 | 9.2175 | 7.8642 | 26.7318 |
| Recommended | 12 | feeder | 480 | 120 | 99.9588 | 99.988 | 97.9406 | 97.1523 | 77.3216 | 7.0157 | 7.7021 | 7.8388 | 7.8641 | 16.2422 |
| Recommended set with one part put back to today |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set without feeder key | 12 | substation | 480 | 120 | 88.715 | 73.306 | 73.304 | 83.0215 | 49.9019 | 10.9631 | 23.8056 | 23.7579 | 21.2464 | 113.485 |
| Set without 12 workers | 6 | feeder | 480 | 120 | 99.9588 | 97.4046 | 87.7689 | 97.1523 | 47.4688 | 7.0157 | 9.113 | 12.4401 | 7.8614 | 27.2418 |
| Set without timeout 480 s | 12 | feeder | 120 | 120 | 99.9588 | 99.988 | 97.2265 | 97.1523 | 0 | 7.0157 | 7.7881 | 9.2175 | 7.8642 | 26.7318 |
| Set without rate 120 | 12 | feeder | 480 | 90 | 99.9588 | 0 | 0 | 97.1523 | 0 | 7.0165 | 12.8954 | 12.9044 | 7.864 | 17.2645 |
| Near alternatives |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set with 9 workers | 9 | feeder | 480 | 120 | 99.9588 | 98.1595 | 96.8285 | 97.1523 | 76.7998 | 7.0157 | 7.4112 | 7.8594 | 7.8606 | 18.996 |
| Set with rate 150 | 12 | feeder | 480 | 150 | 99.9588 | 99.988 | 97.8779 | 97.1523 | 81.7927 | 7.0155 | 7.7903 | 7.9485 | 7.8645 | 17.0262 |

**Sheet: July 2025 check**

| July 29, 2025: the model against the logs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Model run as the path was that day: 16 workers (4 a node), substation key, timeout 120 s, rate 90. Five repeats. |   |   |   |   |   |   |
| Sample figures come from 1 meter in 25, so the latest message in the sample is expected to be a little earlier than in the full set. |   |   |   |   |   |   |
| Measure | Logs | Model, mean | Model, lowest | Model, highest | Model less logs | Where the log figure comes from |
| Messages sent by the head end, all copies | 345429 | 345847 | 345676 | 346015 | 0.0012 | Head end by minute |
| Messages, first copies | 304775 | 304628 | 304330 | 305104 | -0.0005 | Message sample x 25 |
| Extra copies | 40654 | 41219 | 40868 | 41542 | 0.0139 | Log total less first copies |
| Most messages waiting at the head end | 5116 | 5091.6 | 5059 | 5159 | -0.0048 | Head end by minute |
| Most messages waiting in partition 6 | 24881 | 25321 | 25101 | 25596 | 0.0177 | Partitions by minute |
| Oldest message waiting in partition 6 (s) | 805 | 814.074 | 811.065 | 819.363 | 0.0113 | Partitions by minute |
| Busiest minute, average workers busy of 16 | 4.72 | 4.6772 | 4.5852 | 4.802 | -0.0091 | Application by minute |
| Window 17:15, % within 5 min | 85.163 | 84.8194 | 84.5458 | 85.0091 | -0.004 | Message sample |
| Window 18:00, % within 5 min | 75 | 73.7738 | 73.4705 | 73.8832 | -0.0163 | Message sample |
| Window 18:15, % within 5 min | 95.6989 | 95.3699 | 95.1894 | 95.5085 | -0.0034 | Message sample |
| Half of messages posted within (s) | 38.23 | 37.9598 | 37.8827 | 38.0439 | -0.0071 | Message sample |
| 90% posted within (s) | 118.129 | 121.284 | 120.73 | 121.794 | 0.0267 | Message sample |
| 95% posted within (s) | 204.291 | 217.133 | 215.727 | 219.303 | 0.0629 | Message sample |
| 99% posted within (s) | 592.946 | 611.405 | 607.891 | 615.424 | 0.0311 | Message sample |
| Latest last gasp, substation 0746 (min) | 10.2193 | 10.443 | 10.3326 | 10.5733 | 0.0219 | Message sample |
| Latest power-up, substation 0746 (min) | 13.1221 | 14.8167 | 14.6254 | 15.2793 | 0.1291 | Message sample |
| Latest message of all (min) | 14.688 | 15.617 | 15.002 | 17.167 | 0.0632 | Message sample |
| Messages sent twice | 6400 | 6212.6 | 6127 | 6275 | -0.0293 | Message sample x 25 |
| Messages sent three times | 3700 | 4146.6 | 4130 | 4167 | 0.1207 | Message sample x 25 |
| Messages sent four times | 8700 | 8904.4 | 8817 | 8991 | 0.0235 | Message sample x 25 |
| Correlation by minute, 16:00 to midnight: messages sent 1.000, workers busy 0.999. |   |   |   |   |   |   |
| Like for like with the sample: drawing 1 meter in 25 from the model 500 times gives a latest power-up from 0746 of 12.0 to 14.7 min and a latest last gasp of 10.2 to 10.5 min (95% of draws). |   |   |   |   |   |   |
| Partition 6 by minute (model: repeat 1) |   |   |   |   |   |   |
| Minute | Waiting, logs | Waiting, model | Oldest (s), logs | Oldest (s), model |   |   |
| 17:20 | 0 | 0 | 0 | 0 |   |   |
| 17:21 | 3300 | 3308 | 37 | 37 |   |   |
| 17:22 | 7189 | 7118 | 88 | 88 |   |   |
| 17:23 | 7898 | 7804 | 138 | 138 |   |   |
| 17:24 | 11624 | 11542 | 188 | 189 |   |   |
| 17:25 | 11480 | 11348 | 239 | 240 |   |   |
| 17:26 | 14594 | 14467 | 290 | 290 |   |   |
| 17:27 | 14457 | 14275 | 340 | 340 |   |   |
| 17:28 | 15520 | 15338 | 391 | 391 |   |   |
| 17:29 | 15406 | 15159 | 441 | 441 |   |   |
| 17:30 | 14573 | 14345 | 490 | 491 |   |   |
| 17:31 | 13287 | 12896 | 490 | 487 |   |   |
| 17:32 | 10952 | 10589 | 518 | 515 |   |   |
| 17:33 | 8539 | 8154 | 546 | 543 |   |   |
| 17:34 | 6113 | 5731 | 515 | 511 |   |   |
| 17:35 | 3671 | 3315 | 542 | 539 |   |   |
| 17:36 | 1359 | 1058 | 487 | 483 |   |   |
| 17:37 | 0 | 0 | 0 | 0 |   |   |
| 17:38 | 0 | 0 | 0 | 0 |   |   |
| 17:39 | 0 | 0 | 0 | 0 |   |   |
| 17:40 | 925 | 871 | 25 | 25 |   |   |
| 17:41 | 145 | 77 | 72 | 66 |   |   |
| 17:42 | 0 | 0 | 0 | 0 |   |   |
| 17:43 | 0 | 0 | 0 | 0 |   |   |
| 17:44 | 0 | 0 | 0 | 0 |   |   |
| 17:45 | 0 | 0 | 0 | 0 |   |   |
| 17:46 | 0 | 0 | 0 | 0 |   |   |
| 17:47 | 0 | 0 | 0 | 0 |   |   |
| 17:48 | 0 | 0 | 0 | 0 |   |   |
| 17:49 | 0 | 0 | 0 | 0 |   |   |
| 17:50 | 0 | 0 | 0 | 0 |   |   |
| 17:51 | 0 | 0 | 0 | 0 |   |   |

… (88 more rows in the original file)

(1 chart on this sheet)

**Sheet: Runs**

| Every main run, one line for each repeat |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Run with run\_review\_cases.py. Workers, key, timeout and rate are the settings used. "As run July 2025" is the check against the storm: 16 workers. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| "July 2025 storm" under Today and Recommended is last year's storm on this year's settings. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Settings | Case | Repeat | Workers per node | Topic key | Timeout (s) | Forward rate (a second) | Nodes out | Site | Objective A | Worst window, % within 5 min | Worst window starts | Windows below 95% | Windows judged | Windows below 95% (start times) | Objective B |
| Today | 1 | 1 | 6 | substation | 120 | 90 | 0 | Milwaukee | Missed | 84.8675 | 17:45 | 2 | 30 | 17:00 17:45 | Met |
| Today | 1 | 2 | 6 | substation | 120 | 90 | 0 | Milwaukee | Missed | 84.7545 | 17:45 | 2 | 30 | 17:00 17:45 | Met |
| Today | 1 | 3 | 6 | substation | 120 | 90 | 0 | Milwaukee | Missed | 85.0119 | 17:45 | 2 | 30 | 17:00 17:45 | Met |
| Today | 1 | 4 | 6 | substation | 120 | 90 | 0 | Milwaukee | Missed | 85.1025 | 17:45 | 2 | 30 | 17:00 17:45 | Met |
| Today | 1 | 5 | 6 | substation | 120 | 90 | 0 | Milwaukee | Missed | 84.7388 | 17:45 | 2 | 30 | 17:00 17:45 | Met |
| Today | 2 | 1 | 6 | substation | 120 | 90 | 0 | Milwaukee | Missed | 0 | 17:15 | 8 | 30 | 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 | Missed |
| Today | 2 | 2 | 6 | substation | 120 | 90 | 0 | Milwaukee | Missed | 0 | 17:15 | 8 | 30 | 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 | Missed |
| Today | 2 | 3 | 6 | substation | 120 | 90 | 0 | Milwaukee | Missed | 0 | 17:15 | 8 | 30 | 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 | Missed |
| Today | 2 | 4 | 6 | substation | 120 | 90 | 0 | Milwaukee | Missed | 0 | 17:15 | 8 | 30 | 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 | Missed |
| Today | 2 | 5 | 6 | substation | 120 | 90 | 0 | Milwaukee | Missed | 0 | 17:15 | 8 | 30 | 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 | Missed |
| Today | 3 | 1 | 6 | substation | 120 | 90 | 1 | Milwaukee | Missed | 0 | 17:15 | 10 | 30 | 16:45 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 19:00 | Missed |
| Today | 3 | 2 | 6 | substation | 120 | 90 | 1 | Milwaukee | Missed | 0 | 17:15 | 10 | 30 | 16:45 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 19:00 | Missed |
| Today | 3 | 3 | 6 | substation | 120 | 90 | 1 | Milwaukee | Missed | 0 | 17:15 | 10 | 30 | 16:45 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 19:00 | Missed |
| Today | 3 | 4 | 6 | substation | 120 | 90 | 1 | Milwaukee | Missed | 0 | 17:15 | 10 | 30 | 16:45 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 19:00 | Missed |
| Today | 3 | 5 | 6 | substation | 120 | 90 | 1 | Milwaukee | Missed | 0 | 17:15 | 10 | 30 | 16:45 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 19:00 | Missed |
| Today | 4 | 1 | 6 | substation | 120 | 90 | 0 | Appleton | Missed | 65.9496 | 17:45 | 8 | 30 | 17:00 17:15 17:30 17:45 18:00 18:30 18:45 19:30 | Missed |
| Today | 4 | 2 | 6 | substation | 120 | 90 | 0 | Appleton | Missed | 66.2463 | 17:45 | 8 | 30 | 17:00 17:15 17:30 17:45 18:00 18:30 18:45 19:30 | Missed |
| Today | 4 | 3 | 6 | substation | 120 | 90 | 0 | Appleton | Missed | 65.5902 | 17:45 | 8 | 30 | 17:00 17:15 17:30 17:45 18:00 18:30 18:45 19:30 | Missed |
| Today | 4 | 4 | 6 | substation | 120 | 90 | 0 | Appleton | Missed | 66.0991 | 17:45 | 8 | 30 | 17:00 17:15 17:30 17:45 18:00 18:30 18:45 19:30 | Missed |
| Today | 4 | 5 | 6 | substation | 120 | 90 | 0 | Appleton | Missed | 65.8919 | 17:45 | 8 | 30 | 17:00 17:15 17:30 17:45 18:00 18:30 18:45 19:30 | Missed |
| Today | 5 | 1 | 6 | substation | 120 | 90 | 0 | Appleton | Missed | 0 | 17:00 | 19 | 30 | 16:45 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 19:00 19:15 19:30 19:45 20:00 20:15 20:30 20:45 21:15 21:30 | Missed |
| Today | 5 | 2 | 6 | substation | 120 | 90 | 0 | Appleton | Missed | 0 | 17:00 | 19 | 30 | 16:45 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 19:00 19:15 19:30 19:45 20:00 20:15 20:30 20:45 21:15 21:30 | Missed |
| Today | 5 | 3 | 6 | substation | 120 | 90 | 0 | Appleton | Missed | 0 | 17:00 | 19 | 30 | 16:45 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 19:00 19:15 19:30 19:45 20:00 20:15 20:30 20:45 21:15 21:30 | Missed |
| Today | 5 | 4 | 6 | substation | 120 | 90 | 0 | Appleton | Missed | 0 | 17:00 | 19 | 30 | 16:45 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 19:00 19:15 19:30 19:45 20:00 20:15 20:30 20:45 21:15 21:30 | Missed |
| Today | 5 | 5 | 6 | substation | 120 | 90 | 0 | Appleton | Missed | 0 | 17:00 | 19 | 30 | 16:45 17:00 17:15 17:30 17:45 18:00 18:15 18:30 18:45 19:00 19:15 19:30 19:45 20:00 20:15 20:30 20:45 21:15 21:30 | Missed |
| Today | July 2025 storm | 1 | 6 | substation | 120 | 90 | 0 | Milwaukee | Missed | 77.34 | 18:00 | 3 | 30 | 17:15 18:00 18:15 | Missed |
| Today | July 2025 storm | 2 | 6 | substation | 120 | 90 | 0 | Milwaukee | Missed | 77.4456 | 18:00 | 3 | 30 | 17:15 18:00 18:15 | Met |
| Today | July 2025 storm | 3 | 6 | substation | 120 | 90 | 0 | Milwaukee | Missed | 77.0988 | 18:00 | 3 | 30 | 17:15 18:00 18:15 | Met |
| Today | July 2025 storm | 4 | 6 | substation | 120 | 90 | 0 | Milwaukee | Missed | 77.157 | 18:00 | 3 | 30 | 17:15 18:00 18:15 | Met |
| Today | July 2025 storm | 5 | 6 | substation | 120 | 90 | 0 | Milwaukee | Missed | 77.3193 | 18:00 | 3 | 30 | 17:15 18:00 18:15 | Met |
| Recommended | 1 | 1 | 12 | feeder | 480 | 120 | 0 | Milwaukee | Met | 99.9898 | 20:30 | 0 | 30 |   | Met |
| Recommended | 1 | 2 | 12 | feeder | 480 | 120 | 0 | Milwaukee | Met | 100 | 16:30 | 0 | 30 |   | Met |
| Recommended | 1 | 3 | 12 | feeder | 480 | 120 | 0 | Milwaukee | Met | 99.9977 | 17:45 | 0 | 30 |   | Met |
| Recommended | 1 | 4 | 12 | feeder | 480 | 120 | 0 | Milwaukee | Met | 100 | 16:30 | 0 | 30 |   | Met |
| Recommended | 1 | 5 | 12 | feeder | 480 | 120 | 0 | Milwaukee | Met | 99.9588 | 23:15 | 0 | 30 |   | Met |
| Recommended | 2 | 1 | 12 | feeder | 480 | 120 | 0 | Milwaukee | Met | 99.9922 | 21:00 | 0 | 30 |   | Met |
| Recommended | 2 | 2 | 12 | feeder | 480 | 120 | 0 | Milwaukee | Met | 99.988 | 19:00 | 0 | 30 |   | Met |
| Recommended | 2 | 3 | 12 | feeder | 480 | 120 | 0 | Milwaukee | Met | 99.9962 | 16:45 | 0 | 30 |   | Met |
| Recommended | 2 | 4 | 12 | feeder | 480 | 120 | 0 | Milwaukee | Met | 99.988 | 19:00 | 0 | 30 |   | Met |
| Recommended | 2 | 5 | 12 | feeder | 480 | 120 | 0 | Milwaukee | Met | 99.9962 | 16:45 | 0 | 30 |   | Met |
| Recommended | 3 | 1 | 12 | feeder | 480 | 120 | 1 | Milwaukee | Met | 98.3866 | 17:00 | 0 | 30 |   | Met |
| Recommended | 3 | 2 | 12 | feeder | 480 | 120 | 1 | Milwaukee | Met | 98.6017 | 17:00 | 0 | 30 |   | Met |
| Recommended | 3 | 3 | 12 | feeder | 480 | 120 | 1 | Milwaukee | Met | 97.9406 | 17:00 | 0 | 30 |   | Met |
| Recommended | 3 | 4 | 12 | feeder | 480 | 120 | 1 | Milwaukee | Met | 98.4723 | 17:00 | 0 | 30 |   | Met |
| Recommended | 3 | 5 | 12 | feeder | 480 | 120 | 1 | Milwaukee | Met | 98.4286 | 17:00 | 0 | 30 |   | Met |
| Recommended | 4 | 1 | 12 | feeder | 480 | 120 | 0 | Appleton | Met | 97.8103 | 18:30 | 0 | 30 |   | Met |
| Recommended | 4 | 2 | 12 | feeder | 480 | 120 | 0 | Appleton | Met | 97.412 | 18:30 | 0 | 30 |   | Met |
| Recommended | 4 | 3 | 12 | feeder | 480 | 120 | 0 | Appleton | Met | 97.5265 | 18:30 | 0 | 30 |   | Met |
| Recommended | 4 | 4 | 12 | feeder | 480 | 120 | 0 | Appleton | Met | 97.1523 | 18:30 | 0 | 30 |   | Met |
| Recommended | 4 | 5 | 12 | feeder | 480 | 120 | 0 | Appleton | Met | 97.486 | 18:30 | 0 | 30 |   | Met |
| Recommended | 5 | 1 | 12 | feeder | 480 | 120 | 0 | Appleton | Missed | 77.3216 | 17:45 | 8 | 30 | 16:45 17:00 17:15 17:30 17:45 18:00 18:30 19:00 | Met |
| Recommended | 5 | 2 | 12 | feeder | 480 | 120 | 0 | Appleton | Missed | 77.8224 | 17:45 | 7 | 30 | 16:45 17:00 17:30 17:45 18:00 18:30 19:00 | Missed |
| Recommended | 5 | 3 | 12 | feeder | 480 | 120 | 0 | Appleton | Missed | 77.6201 | 17:45 | 8 | 30 | 16:45 17:00 17:15 17:30 17:45 18:00 18:30 19:00 | Missed |
| Recommended | 5 | 4 | 12 | feeder | 480 | 120 | 0 | Appleton | Missed | 77.7806 | 17:45 | 8 | 30 | 16:45 17:00 17:15 17:30 17:45 18:00 18:30 19:00 | Met |
| Recommended | 5 | 5 | 12 | feeder | 480 | 120 | 0 | Appleton | Missed | 77.5993 | 17:45 | 7 | 30 | 16:45 17:00 17:30 17:45 18:00 18:30 19:00 | Met |
| Recommended | July 2025 storm | 1 | 12 | feeder | 480 | 120 | 0 | Milwaukee | Met | 100 | 16:30 | 0 | 30 |   | Met |

… (334 more rows and more columns in the original file)

**Sheet: Windows**

| Every 15-minute window, today's settings, the recommended set and the July 2025 check |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Windows with fewer than 200 messages are not judged on objective A. run\_review\_cases.py writes the same table for the other settings. |   |   |   |   |   |   |   |   |   |
| Settings | Case | Repeat | Window starts | Messages | Judged on A | % within 5 min | 95% posted within (min) | Latest (min) | Messages over 15 min |
| Today | 1 | 1 | 16:30 | 5725 | Yes | 100 | 1.5499 | 2.5457 | 0 |
| Today | 1 | 1 | 16:45 | 26526 | Yes | 100 | 1.4921 | 3.255 | 0 |
| Today | 1 | 1 | 17:00 | 43222 | Yes | 93.7971 | 5.6293 | 8.5795 | 0 |
| Today | 1 | 1 | 17:15 | 28733 | Yes | 99.9965 | 1.4216 | 5.0731 | 0 |
| Today | 1 | 1 | 17:30 | 34748 | Yes | 99.9942 | 3.0396 | 5.3466 | 0 |
| Today | 1 | 1 | 17:45 | 42161 | Yes | 84.8675 | 8.6583 | 11.7742 | 0 |
| Today | 1 | 1 | 18:00 | 31117 | Yes | 99.7975 | 2.6961 | 5.2371 | 0 |
| Today | 1 | 1 | 18:15 | 19734 | Yes | 100 | 1.8677 | 3.144 | 0 |
| Today | 1 | 1 | 18:30 | 11600 | Yes | 100 | 2.3277 | 3.037 | 0 |
| Today | 1 | 1 | 18:45 | 21043 | Yes | 100 | 2.4132 | 4.1318 | 0 |
| Today | 1 | 1 | 19:00 | 8131 | Yes | 100 | 1.9516 | 2.7825 | 0 |
| Today | 1 | 1 | 19:15 | 11179 | Yes | 100 | 1.7484 | 3.2381 | 0 |
| Today | 1 | 1 | 19:30 | 14587 | Yes | 100 | 2.9516 | 4.0009 | 0 |
| Today | 1 | 1 | 19:45 | 7196 | Yes | 100 | 1.5522 | 2.7384 | 0 |
| Today | 1 | 1 | 20:00 | 6948 | Yes | 100 | 1.6148 | 2.3549 | 0 |
| Today | 1 | 1 | 20:15 | 5718 | Yes | 100 | 1.1303 | 2.6924 | 0 |
| Today | 1 | 1 | 20:30 | 9782 | Yes | 99.9898 | 1.9808 | 6.1184 | 0 |
| Today | 1 | 1 | 20:45 | 5327 | Yes | 100 | 2.0222 | 3.8731 | 0 |
| Today | 1 | 1 | 21:00 | 6784 | Yes | 100 | 1.5319 | 3.0748 | 0 |
| Today | 1 | 1 | 21:15 | 6387 | Yes | 100 | 1.3221 | 2.6648 | 0 |
| Today | 1 | 1 | 21:30 | 3194 | Yes | 100 | 1.3889 | 2.9391 | 0 |
| Today | 1 | 1 | 21:45 | 6948 | Yes | 100 | 1.3311 | 3.9599 | 0 |
| Today | 1 | 1 | 22:00 | 5841 | Yes | 100 | 1.5644 | 3.3728 | 0 |
| Today | 1 | 1 | 22:15 | 3809 | Yes | 100 | 1.5904 | 2.8799 | 0 |
| Today | 1 | 1 | 22:30 | 5933 | Yes | 100 | 1.8097 | 3.1342 | 0 |
| Today | 1 | 1 | 22:45 | 6836 | Yes | 100 | 1.5179 | 3.9563 | 0 |
| Today | 1 | 1 | 23:00 | 1161 | Yes | 100 | 1.2238 | 2.8935 | 0 |
| Today | 1 | 1 | 23:15 | 2445 | Yes | 100 | 1.2615 | 2.5358 | 0 |
| Today | 1 | 1 | 23:30 | 6840 | Yes | 100 | 1.771 | 3.3449 | 0 |
| Today | 1 | 1 | 23:45 | 2032 | Yes | 100 | 1.2429 | 2.8313 | 0 |
| Today | 1 | 2 | 16:30 | 5726 | Yes | 100 | 1.5813 | 3.2035 | 0 |
| Today | 1 | 2 | 16:45 | 26486 | Yes | 100 | 1.445 | 3.0401 | 0 |
| Today | 1 | 2 | 17:00 | 43220 | Yes | 93.5539 | 5.8088 | 8.7491 | 0 |
| Today | 1 | 2 | 17:15 | 28823 | Yes | 99.9931 | 1.4036 | 5.1768 | 0 |
| Today | 1 | 2 | 17:30 | 34776 | Yes | 99.9971 | 3.0614 | 5.2032 | 0 |
| Today | 1 | 2 | 17:45 | 42419 | Yes | 84.7545 | 8.7321 | 12.4435 | 0 |
| Today | 1 | 2 | 18:00 | 31242 | Yes | 99.7919 | 2.6274 | 5.3237 | 0 |
| Today | 1 | 2 | 18:15 | 19908 | Yes | 100 | 1.8494 | 3.086 | 0 |
| Today | 1 | 2 | 18:30 | 11592 | Yes | 100 | 2.3515 | 3.0569 | 0 |
| Today | 1 | 2 | 18:45 | 21296 | Yes | 100 | 2.3912 | 3.9329 | 0 |
| Today | 1 | 2 | 19:00 | 8152 | Yes | 100 | 1.9638 | 3.0046 | 0 |
| Today | 1 | 2 | 19:15 | 11086 | Yes | 100 | 1.7816 | 2.6614 | 0 |
| Today | 1 | 2 | 19:30 | 14619 | Yes | 100 | 2.9447 | 3.8389 | 0 |
| Today | 1 | 2 | 19:45 | 7141 | Yes | 100 | 1.5804 | 4.7565 | 0 |
| Today | 1 | 2 | 20:00 | 6922 | Yes | 100 | 1.6106 | 3.0981 | 0 |
| Today | 1 | 2 | 20:15 | 5735 | Yes | 100 | 1.1419 | 2.9803 | 0 |
| Today | 1 | 2 | 20:30 | 9781 | Yes | 100 | 1.9597 | 2.7309 | 0 |
| Today | 1 | 2 | 20:45 | 5356 | Yes | 100 | 1.9597 | 3.5294 | 0 |
| Today | 1 | 2 | 21:00 | 6762 | Yes | 100 | 1.5455 | 3.9458 | 0 |
| Today | 1 | 2 | 21:15 | 6403 | Yes | 100 | 1.313 | 2.9688 | 0 |
| Today | 1 | 2 | 21:30 | 3185 | Yes | 100 | 1.3942 | 2.8959 | 0 |
| Today | 1 | 2 | 21:45 | 6968 | Yes | 100 | 1.301 | 3.3435 | 0 |
| Today | 1 | 2 | 22:00 | 5868 | Yes | 100 | 1.5951 | 2.567 | 0 |
| Today | 1 | 2 | 22:15 | 3810 | Yes | 100 | 1.63 | 2.7361 | 0 |
| Today | 1 | 2 | 22:30 | 5929 | Yes | 100 | 1.8147 | 2.7141 | 0 |
| Today | 1 | 2 | 22:45 | 6854 | Yes | 100 | 1.5033 | 3.1543 | 0 |
| Today | 1 | 2 | 23:00 | 1129 | Yes | 100 | 1.2229 | 3.2131 | 0 |

… (1,593 more rows in the original file)

**Sheet: Substations**

| Substations with messages posted after 5 minutes |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Means over five repeats. Latest is the highest of the five. Substations with no late message in any repeat are left out. |   |   |   |   |   |   |   |   |   |   |   |
| Settings | Case | Substation | District | Partitions with late messages | Messages | Over 5 min (mean) | Over 15 min (mean) | Latest (min) | First late meter time | Last late meter time | Repeats with late messages |
| Today | 1 | 0335 | Brookfield | 23 | 15610 | 7037.2 | 0 | 13.2434 | 17:08 | 17:49 | 5 |
| Today | 1 | 0595 | Wauwatosa | 23 | 1751.8 | 1023.2 | 0 | 12.7642 | 17:53 | 17:53 | 5 |
| Today | 1 | 0218 | Milwaukee North | 23 | 3924.6 | 395 | 0 | 9.7129 | 17:58 | 17:58 | 5 |
| Today | 1 | 0377 | Wauwatosa | 23 | 7851.6 | 279 | 0 | 9.491 | 17:58 | 17:58 | 5 |
| Today | 1 | 0581 | Brookfield | 23 | 584.8 | 247.2 | 0 | 10.6781 | 17:11 | 17:50 | 5 |
| Today | 1 | 0611 | West Allis | 23 | 2766 | 207.6 | 0 | 11.495 | 17:50 | 17:50 | 5 |
| Today | 1 | 0892 | Watertown | 23 | 3653.8 | 53.8 | 0 | 5.4116 | 18:03 | 18:03 | 5 |
| Today | 1 | 0625 | Brookfield | 21 | 2097.25 | 1 | 0 | 5.1768 | 17:29 | 17:29 | 4 |
| Today | 1 | 0246 | Wauwatosa | 21 | 4201.5 | 0.6 | 0 | 5.3466 | 17:32 | 17:32 | 2 |
| Today | 1 | 0191 | Brookfield | 2 | 621 | 0.2 | 0 | 5.3499 | 17:08 | 17:08 | 1 |
| Today | 1 | 0619 | Wauwatosa | 21 | 2899 | 0.2 | 0 | 5.176 | 17:29 | 17:29 | 1 |
| Today | 1 | 0722 | Milwaukee North | 9 | 4214 | 0.2 | 0 | 5.3326 | 23:15 | 23:15 | 1 |
| Today | 1 | 0894 | Milwaukee South | 18 | 6323 | 0.2 | 0 | 9.0822 | 17:56 | 17:56 | 1 |
| Today | 1 | 0897 | Oconomowoc | 0 | 6380 | 0.2 | 0 | 6.1184 | 20:37 | 20:37 | 1 |
| Today | 1 | 0937 | Wauwatosa | 21 | 6070 | 0.2 | 0 | 5.2247 | 17:31 | 17:31 | 1 |
| Today | 2 | 0534 | Brookfield | 11 | 24108.2 | 23280.6 | 18224.6 | 35.0242 | 17:09 | 18:34 | 5 |
| Today | 2 | 0324 | Milwaukee North | 16 | 23074.4 | 23074.4 | 14379.4 | 26.7797 | 17:33 | 18:25 | 5 |
| Today | 2 | 0148 | Brookfield | 11 | 17842.6 | 17255.6 | 11633.6 | 26.7178 | 17:09 | 18:39 | 5 |
| Today | 2 | 0902 | Milwaukee North | 9 | 15251.4 | 15251.4 | 7909.4 | 23.1337 | 17:30 | 18:28 | 5 |
| Today | 2 | 0954 | Waukesha | 17 | 14229 | 9972.4 | 5932.2 | 24.4292 | 16:52 | 17:45 | 5 |
| Today | 2 | 0572 | West Allis | 2 | 11107 | 8984.4 | 2938.6 | 19.962 | 17:20 | 18:39 | 5 |
| Today | 2 | 0157 | Waukesha | 19 | 18012.4 | 7899 | 1787.2 | 19.7744 | 16:59 | 18:47 | 5 |
| Today | 2 | 0608 | Watertown | 18 | 13197.6 | 7697.6 | 990 | 18.9251 | 17:01 | 20:31 | 5 |
| Today | 2 | 0617 | Wauwatosa | 10 | 8282 | 6703 | 154.6 | 19.5816 | 17:29 | 18:35 | 5 |
| Today | 2 | 0384 | Milwaukee South | 18 | 11271 | 6515.8 | 4658.2 | 22.4151 | 17:45 | 20:30 | 5 |
| Today | 2 | 0860 | Brookfield | 12 | 12354.6 | 6429.6 | 1969 | 20.4675 | 17:03 | 18:17 | 5 |
| Today | 2 | 0842 | West Allis | 18 | 11594 | 6224.2 | 1030 | 21.72 | 17:20 | 18:29 | 5 |
| Today | 2 | 0690 | West Allis | 17 | 8049.6 | 6152.6 | 389 | 21.8947 | 17:11 | 18:26 | 5 |
| Today | 2 | 0611 | West Allis | 23 | 8128.2 | 6135.6 | 2.8 | 17.1493 | 17:18 | 18:47 | 5 |
| Today | 2 | 0493 | Wauwatosa | 5 | 11505.2 | 6059.6 | 834 | 19.4034 | 17:26 | 21:01 | 5 |
| Today | 2 | 0118 | Oconomowoc | 22 | 15832.2 | 5913.6 | 2588.8 | 20.4816 | 17:00 | 18:16 | 5 |
| Today | 2 | 0836 | Wauwatosa | 12 | 6383.2 | 5666.4 | 1578.2 | 20.096 | 17:29 | 18:34 | 5 |
| Today | 2 | 0850 | West Allis | 7 | 8119.8 | 5406.4 | 2547.6 | 19.9335 | 17:15 | 18:37 | 5 |
| Today | 2 | 0995 | West Allis | 11 | 9745.8 | 5307.2 | 4947.2 | 23.9594 | 17:19 | 18:26 | 5 |
| Today | 2 | 0722 | Milwaukee North | 9 | 9387.6 | 5103 | 3451.4 | 21.1482 | 17:37 | 18:00 | 5 |
| Today | 2 | 0894 | Milwaukee South | 18 | 9042.4 | 4981.2 | 4040.8 | 23.2435 | 17:44 | 18:28 | 5 |
| Today | 2 | 0746 | Wauwatosa | 22 | 7558.2 | 4764.4 | 932.4 | 19.816 | 17:25 | 18:41 | 5 |
| Today | 2 | 0853 | Brookfield | 13 | 6364 | 4751.2 | 465.4 | 20.7864 | 17:10 | 18:37 | 5 |
| Today | 2 | 0322 | Waukesha | 21 | 15970.2 | 4698.8 | 491.6 | 19.5442 | 16:59 | 18:49 | 5 |
| Today | 2 | 0654 | Waukesha | 4 | 9035.8 | 4603.8 | 2310.8 | 21.7427 | 17:02 | 18:15 | 5 |
| Today | 2 | 0225 | Wauwatosa | 1 | 6055.2 | 4597.2 | 134.6 | 18.1113 | 17:22 | 18:48 | 5 |
| Today | 2 | 0706 | Watertown | 18 | 10483.2 | 4442.8 | 1583 | 21.5461 | 17:55 | 18:33 | 5 |
| Today | 2 | 0619 | Wauwatosa | 21 | 5868 | 4428.6 | 411.8 | 19.2285 | 17:25 | 18:30 | 5 |
| Today | 2 | 0783 | Wauwatosa | 5 | 7368 | 4428.4 | 235 | 20.79 | 17:28 | 18:19 | 5 |
| Today | 2 | 0377 | Wauwatosa | 23 | 5533.2 | 4416.4 | 1683.2 | 20.369 | 17:23 | 18:31 | 5 |
| Today | 2 | 0246 | Wauwatosa | 21 | 6319.4 | 4414.6 | 231.4 | 18.745 | 17:31 | 18:49 | 5 |
| Today | 2 | 0436 | West Allis | 0 | 6052.8 | 4396 | 0 | 14.9413 | 17:19 | 17:33 | 5 |
| Today | 2 | 0261 | Waukesha | 4 | 6530.2 | 4307.2 | 2372.4 | 23.28 | 17:03 | 18:45 | 5 |
| Today | 2 | 0192 | Milwaukee North | 8 | 6373.6 | 4301.2 | 1639.4 | 21.3739 | 17:37 | 18:26 | 5 |
| Today | 2 | 0710 | Wauwatosa | 14 | 5912.8 | 4255 | 475.8 | 19.9327 | 17:29 | 17:56 | 5 |
| Today | 2 | 0444 | Milwaukee North | 11 | 8306.8 | 4158.4 | 4158.4 | 33.9164 | 17:37 | 18:03 | 5 |
| Today | 2 | 0468 | Waukesha | 18 | 8768.8 | 4112.6 | 1397.6 | 21.6845 | 17:04 | 18:52 | 5 |
| Today | 2 | 0126 | West Allis | 18 | 7096 | 4076.8 | 47.2 | 18.773 | 17:15 | 20:30 | 5 |
| Today | 2 | 0155 | Wauwatosa | 7 | 6373.2 | 4064.4 | 33.6 | 17.1063 | 17:24 | 18:29 | 5 |
| Today | 2 | 0704 | Brookfield | 6 | 4410 | 4063.6 | 1281.8 | 19.8301 | 17:12 | 18:46 | 5 |
| Today | 2 | 0348 | Watertown | 5 | 16193 | 3969.4 | 2093.6 | 20.1449 | 17:04 | 18:00 | 5 |
| Today | 2 | 0677 | Brookfield | 4 | 5968.2 | 3952.4 | 1314.8 | 20.1228 | 17:11 | 18:31 | 5 |

… (605 more rows in the original file)

**Sheet: Settings search**

| Search over the ranges in OPS-SD-114, one repeat of each |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 216 combinations in all five cases. The last rows repeat Case 5 with fewer lock waits from Appleton (the "diluted" option in the model). |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run on a compiled copy of the model for speed. All 375 five-case runs on the Runs sheet were repeated on it and gave identical results. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Topic key | Workers per node | Timeout (s) | Rate (a second) | Case | Lock waits | Objective A | Objective B | Both | Worst window, % within 5 min | Windows below 95% | Latest (min) | Messages over 15 min | Extra copies |
| substation | 6 | 60 | 60 | 1 | full | Missed | Met | Missed | 85.05 | 2 | 12.27 | 0 | 49337 |
| substation | 6 | 60 | 60 | 2 | full | Missed | Missed | Missed | 0 | 17 | 73.44 | 604535 | 150465 |
| substation | 6 | 60 | 60 | 3 | full | Missed | Missed | Missed | 0 | 17 | 77.35 | 631012 | 186222 |
| substation | 6 | 60 | 60 | 4 | full | Missed | Missed | Missed | 0 | 10 | 29.69 | 9885 | 235751 |
| substation | 6 | 60 | 60 | 5 | full | Missed | Missed | Missed | 0 | 23 | 108.74 | 740271 | 414051 |
| substation | 6 | 60 | 90 | 1 | full | Missed | Missed | Missed | 84.96 | 2 | 15.35 | 1 | 72993 |
| substation | 6 | 60 | 90 | 2 | full | Missed | Missed | Missed | 0 | 10 | 42.34 | 309796 | 207088 |
| substation | 6 | 60 | 90 | 3 | full | Missed | Missed | Missed | 0 | 12 | 45.92 | 398701 | 267718 |
| substation | 6 | 60 | 90 | 4 | full | Missed | Missed | Missed | 62.41 | 10 | 46.88 | 22690 | 319846 |
| substation | 6 | 60 | 90 | 5 | full | Missed | Missed | Missed | 0 | 20 | 108.2 | 587572 | 605460 |
| substation | 6 | 60 | 105 | 1 | full | Missed | Missed | Missed | 84.92 | 2 | 15.99 | 116 | 76462 |
| substation | 6 | 60 | 105 | 2 | full | Missed | Missed | Missed | 0 | 8 | 39.76 | 147114 | 266560 |
| substation | 6 | 60 | 105 | 3 | full | Missed | Missed | Missed | 0 | 10 | 39.97 | 294078 | 342255 |
| substation | 6 | 60 | 105 | 4 | full | Missed | Missed | Missed | 64.06 | 10 | 48.7 | 24237 | 340498 |
| substation | 6 | 60 | 105 | 5 | full | Missed | Missed | Missed | 0 | 21 | 115.04 | 543863 | 707472 |
| substation | 6 | 60 | 120 | 1 | full | Missed | Missed | Missed | 84.87 | 2 | 16.27 | 321 | 78209 |
| substation | 6 | 60 | 120 | 2 | full | Missed | Missed | Missed | 0 | 8 | 46.87 | 55346 | 351368 |
| substation | 6 | 60 | 120 | 3 | full | Missed | Missed | Missed | 0 | 13 | 40.57 | 226551 | 474020 |
| substation | 6 | 60 | 120 | 4 | full | Missed | Missed | Missed | 63.82 | 10 | 50.26 | 25390 | 352591 |
| substation | 6 | 60 | 120 | 5 | full | Missed | Missed | Missed | 0 | 24 | 120.32 | 490566 | 814103 |
| substation | 6 | 60 | 150 | 1 | full | Missed | Missed | Missed | 84.82 | 2 | 16.49 | 504 | 81084 |
| substation | 6 | 60 | 150 | 2 | full | Missed | Missed | Missed | 25.16 | 6 | 60.81 | 46646 | 470190 |
| substation | 6 | 60 | 150 | 3 | full | Missed | Missed | Missed | 0 | 17 | 75.38 | 170414 | 695995 |
| substation | 6 | 60 | 150 | 4 | full | Missed | Missed | Missed | 63.84 | 10 | 51.5 | 26078 | 357990 |
| substation | 6 | 60 | 150 | 5 | full | Missed | Missed | Missed | 0 | 26 | 143.22 | 396015 | 1025461 |
| substation | 6 | 60 | 200 | 1 | full | Missed | Missed | Missed | 84.82 | 2 | 16.58 | 591 | 82376 |
| substation | 6 | 60 | 200 | 2 | full | Missed | Missed | Missed | 44.13 | 9 | 69.21 | 82994 | 675913 |
| substation | 6 | 60 | 200 | 3 | full | Missed | Missed | Missed | 5.99 | 17 | 85.56 | 210642 | 1007979 |
| substation | 6 | 60 | 200 | 4 | full | Missed | Missed | Missed | 63.3 | 10 | 51.98 | 26553 | 357503 |
| substation | 6 | 60 | 200 | 5 | full | Missed | Missed | Missed | 0 | 27 | 162.88 | 352344 | 1389062 |
| substation | 6 | 120 | 60 | 1 | full | Missed | Met | Missed | 84.99 | 2 | 11.26 | 0 | 20747 |
| substation | 6 | 120 | 60 | 2 | full | Missed | Missed | Missed | 0 | 15 | 69.58 | 564889 | 74994 |
| substation | 6 | 120 | 60 | 3 | full | Missed | Missed | Missed | 0 | 16 | 72.01 | 580125 | 98781 |
| substation | 6 | 120 | 60 | 4 | full | Missed | Missed | Missed | 8.82 | 9 | 32.24 | 12605 | 136876 |
| substation | 6 | 120 | 60 | 5 | full | Missed | Missed | Missed | 0 | 21 | 101.82 | 682628 | 287589 |
| substation | 6 | 120 | 90 | 1 | full | Missed | Met | Missed | 84.87 | 2 | 11.77 | 0 | 32413 |
| substation | 6 | 120 | 90 | 2 | full | Missed | Missed | Missed | 0 | 8 | 35.02 | 172123 | 112618 |
| substation | 6 | 120 | 90 | 3 | full | Missed | Missed | Missed | 0 | 10 | 39.52 | 297841 | 158586 |
| substation | 6 | 120 | 90 | 4 | full | Missed | Missed | Missed | 65.95 | 8 | 43.18 | 17835 | 169209 |
| substation | 6 | 120 | 90 | 5 | full | Missed | Missed | Missed | 0 | 19 | 110.23 | 539946 | 476200 |
| substation | 6 | 120 | 105 | 1 | full | Missed | Met | Missed | 84.85 | 2 | 12.17 | 0 | 34300 |
| substation | 6 | 120 | 105 | 2 | full | Missed | Missed | Missed | 0 | 7 | 41.08 | 50226 | 190708 |
| substation | 6 | 120 | 105 | 3 | full | Missed | Missed | Missed | 0 | 10 | 36.29 | 170476 | 248840 |
| substation | 6 | 120 | 105 | 4 | full | Missed | Missed | Missed | 67.28 | 8 | 44.76 | 18929 | 172580 |
| substation | 6 | 120 | 105 | 5 | full | Missed | Missed | Missed | 0 | 21 | 114.36 | 452529 | 573976 |
| substation | 6 | 120 | 120 | 1 | full | Missed | Met | Missed | 84.84 | 2 | 12.58 | 0 | 35568 |
| substation | 6 | 120 | 120 | 2 | full | Missed | Missed | Missed | 6.47 | 7 | 50.49 | 44280 | 254934 |
| substation | 6 | 120 | 120 | 3 | full | Missed | Missed | Missed | 0 | 13 | 48.94 | 126561 | 403903 |
| substation | 6 | 120 | 120 | 4 | full | Missed | Missed | Missed | 66.91 | 8 | 45.98 | 19110 | 175257 |
| substation | 6 | 120 | 120 | 5 | full | Missed | Missed | Missed | 0 | 24 | 124.2 | 406253 | 685861 |
| substation | 6 | 120 | 150 | 1 | full | Missed | Met | Missed | 84.82 | 2 | 12.67 | 0 | 36666 |
| substation | 6 | 120 | 150 | 2 | full | Missed | Missed | Missed | 58.29 | 6 | 62.32 | 44067 | 299112 |
| substation | 6 | 120 | 150 | 3 | full | Missed | Missed | Missed | 0 | 16 | 70.05 | 137954 | 584887 |
| substation | 6 | 120 | 150 | 4 | full | Missed | Missed | Missed | 66.27 | 8 | 46.82 | 19188 | 175984 |
| substation | 6 | 120 | 150 | 5 | full | Missed | Missed | Missed | 0 | 26 | 142.45 | 301067 | 886170 |
| substation | 6 | 120 | 200 | 1 | full | Missed | Met | Missed | 84.82 | 2 | 12.69 | 0 | 37220 |

… (1,096 more rows in the original file)

**Sheet: Sensitivity**

| What happens if the inputs are wrong |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Feeder key, timeout 480 s, rate 120, with 12 or 9 workers a node. Three repeats of each. A is the lowest of the three, B the latest. |   |   |   |   |   |   |   |   |   |   |   |   |
| Green: met in all three. Red: missed in at least one. Every repeat is listed below the summary. |   |   |   |   |   |   |   |   |   |   |   |   |
| Change | How to run it | Workers per node | Case 1: A, % | Case 2: A, % | Case 3: A, % | Case 4: A, % | Case 5: A, % | Case 1: B, min | Case 2: B, min | Case 3: B, min | Case 4: B, min | Case 5: B, min |
| Base | As model\_inputs.json | 9 | 99.99 | 98.16 | 96.83 | 97.41 | 76.99 | 7.02 | 7.38 | 7.86 | 7.86 | 19 |
| Base | As model\_inputs.json | 12 | 99.99 | 99.99 | 97.94 | 97.41 | 77.32 | 7.02 | 7.7 | 7.84 | 7.86 | 16.24 |
| Lock waits 30% higher | contention\_scale 1.3 | 9 | 99.99 | 96.98 | 95.3 | 97.36 | 55.83 | 7.02 | 8.2 | 8.57 | 7.91 | 33.95 |
| Lock waits 30% higher | contention\_scale 1.3 | 12 | 99.99 | 99.86 | 96.96 | 97.36 | 57.81 | 7.02 | 8.17 | 8.38 | 7.91 | 24.87 |
| Lock waits 50% higher | contention\_scale 1.5 | 9 | 99.99 | 96.47 | 94.17 | 97.34 | 30.07 | 7.02 | 8.87 | 9.12 | 7.94 | 45.08 |
| Lock waits 50% higher | contention\_scale 1.5 | 12 | 99.99 | 99.6 | 96.48 | 97.34 | 33.18 | 7.02 | 8.53 | 8.83 | 7.94 | 35.25 |
| Lock waits 30% lower | contention\_scale 0.7 | 9 | 99.99 | 99.21 | 97.91 | 97.48 | 86.23 | 7.02 | 6.73 | 7.24 | 7.81 | 16.54 |
| Lock waits 30% lower | contention\_scale 0.7 | 12 | 99.99 | 99.99 | 99.05 | 97.48 | 86.29 | 7.02 | 7.37 | 7.43 | 7.82 | 12.91 |
| Fewer lock waits from Appleton | --contention diluted | 9 | 99.99 | 98.16 | 96.83 | 97.51 | 88.97 | 7.02 | 7.38 | 7.86 | 7.76 | 14.9 |
| Fewer lock waits from Appleton | --contention diluted | 12 | 99.99 | 99.99 | 97.94 | 97.51 | 90.29 | 7.02 | 7.7 | 7.84 | 7.76 | 11.07 |
| Database work 10% slower | post\_db\_ms, dup\_db\_ms x 1.1 | 9 | 99.99 | 96.79 | 94.72 | 96.59 | 69.21 | 7.02 | 8.49 | 8.85 | 7.99 | 25.99 |
| Database work 10% slower | post\_db\_ms, dup\_db\_ms x 1.1 | 12 | 99.99 | 99.6 | 96.78 | 96.59 | 72.76 | 7.02 | 8.23 | 8.46 | 7.99 | 19.13 |
| Database work 20% slower | post\_db\_ms, dup\_db\_ms x 1.2 | 9 | 99.99 | 95.98 | 92.79 | 95.8 | 61.89 | 7.02 | 9.65 | 9.87 | 8.12 | 31.12 |
| Database work 20% slower | post\_db\_ms, dup\_db\_ms x 1.2 | 12 | 99.99 | 98.9 | 96.01 | 95.8 | 68.37 | 7.02 | 8.71 | 9.59 | 8.12 | 22.16 |
| 3% more messages | all three reach figures x 1.03 | 9 | 99.98 | 97.53 | 96.21 | 96.73 | 68.72 | 7.02 | 7.89 | 8.24 | 7.09 | 24.26 |
| 3% more messages | all three reach figures x 1.03 | 12 | 99.98 | 99.98 | 97.47 | 96.73 | 72.31 | 7.02 | 7.62 | 7.85 | 7.1 | 15.71 |
| 10% more messages | last gasp and momentary x 1.1, power-up x 1.04 | 9 | 100 | 96.72 | 94.36 | 96.69 | 42.71 | 7.02 | 8.86 | 10.71 | 7.73 | 33.9 |
| 10% more messages | last gasp and momentary x 1.1, power-up x 1.04 | 12 | 100 | 99.75 | 96.73 | 96.69 | 57.16 | 7.02 | 7.89 | 8.87 | 7.74 | 24.15 |
| Appleton round trip 5 ms | rtt\_appleton\_ms x 1.25 | 9 | 99.99 | 98.16 | 96.83 | 95.37 | 57.97 | 7.02 | 7.38 | 7.86 | 8.2 | 33.59 |
| Appleton round trip 5 ms | rtt\_appleton\_ms x 1.25 | 12 | 99.99 | 99.99 | 97.94 | 95.37 | 63.3 | 7.02 | 7.7 | 7.84 | 8.2 | 23.57 |
| 0.2% of sends lost | --loss 0.002 | 9 | 99.56 | 97.99 | 96.68 | 97.24 | 76.98 | 16.74 | 18.79 | 19.23 | 16.74 | 25.32 |
| 0.2% of sends lost | --loss 0.002 | 12 | 99.56 | 99.69 | 97.79 | 97.24 | 77.23 | 16.74 | 18.79 | 18.79 | 16.74 | 22.29 |
| Case 5 with fewer trips to the database for each message (a software change, not possible before winter) |   |   |   |   |   |   |   |   |   |   |   |   |
| Round trips per message | A, worst window % | B, latest (min) |   |   |   |   |   |   |   |   |   |   |
| 17 | 77.32 | 16.24 |   |   |   |   |   |   |   |   |   |   |
| 13 | 87.6 | 11.79 |   |   |   |   |   |   |   |   |   |   |
| 11 | 90.91 | 10.82 |   |   |   |   |   |   |   |   |   |   |
| 10 | 92.85 | 10.5 |   |   |   |   |   |   |   |   |   |   |
| 9 | 94.59 | 10.2 |   |   |   |   |   |   |   |   |   |   |
| 8 | 96.24 | 9.89 |   |   |   |   |   |   |   |   |   |   |
| 7 | 97.33 | 9.59 |   |   |   |   |   |   |   |   |   |   |
| 6 | 97.78 | 9.28 |   |   |   |   |   |   |   |   |   |   |
| Every repeat |   |   |   |   |   |   |   |   |   |   |   |   |
| Change | Case | Workers per node | Repeat | Worst window % | Latest (min) | Over 15 min |   |   |   |   |   |   |
| Base | 1 | 9 | 1 | 99.99 | 6.12 | 0 |   |   |   |   |   |   |
| Base | 2 | 9 | 1 | 98.32 | 7.04 | 0 |   |   |   |   |   |   |
| Base | 3 | 9 | 1 | 97.23 | 7.86 | 0 |   |   |   |   |   |   |
| Base | 4 | 9 | 1 | 97.81 | 6.65 | 0 |   |   |   |   |   |   |
| Base | 5 | 9 | 1 | 77.24 | 18.89 | 4012 |   |   |   |   |   |   |
| Base | 1 | 12 | 1 | 99.99 | 6.12 | 0 |   |   |   |   |   |   |
| Base | 2 | 12 | 1 | 99.99 | 6.13 | 0 |   |   |   |   |   |   |
| Base | 3 | 12 | 1 | 98.39 | 7.01 | 0 |   |   |   |   |   |   |
| Base | 4 | 12 | 1 | 97.81 | 6.67 | 0 |   |   |   |   |   |   |
| Base | 5 | 12 | 1 | 77.32 | 14.9 | 0 |   |   |   |   |   |   |
| Base | 1 | 9 | 2 | 100 | 4.76 | 0 |   |   |   |   |   |   |
| Base | 2 | 9 | 2 | 98.63 | 7.38 | 0 |   |   |   |   |   |   |
| Base | 3 | 9 | 2 | 96.83 | 7.78 | 0 |   |   |   |   |   |   |
| Base | 4 | 9 | 2 | 97.41 | 6.92 | 0 |   |   |   |   |   |   |
| Base | 5 | 9 | 2 | 76.99 | 18.78 | 2286 |   |   |   |   |   |   |
| Base | 1 | 12 | 2 | 100 | 4.76 | 0 |   |   |   |   |   |   |
| Base | 2 | 12 | 2 | 99.99 | 5.96 | 0 |   |   |   |   |   |   |
| Base | 3 | 12 | 2 | 98.6 | 7.4 | 0 |   |   |   |   |   |   |
| Base | 4 | 12 | 2 | 97.41 | 6.93 | 0 |   |   |   |   |   |   |
| Base | 5 | 12 | 2 | 77.82 | 15.92 | 1 |   |   |   |   |   |   |
| Base | 1 | 9 | 3 | 100 | 7.02 | 0 |   |   |   |   |   |   |
| Base | 2 | 9 | 3 | 98.16 | 7.07 | 0 |   |   |   |   |   |   |

… (308 more rows in the original file)

**Sheet: Other storm tracks**

| The same storms over other substations |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The planning storms with every substation swapped for another at random, 40 times. Feeder key, timeout 480 s, rate 120. Run with --relocate. |   |   |   |   |   |   |   |   |
| Workers per node | Case | Storms | Met A | Met B | Worst window %, middle storm | Worst window %, lowest | Latest (min), middle storm | Latest (min), highest |
| 9 | 1 | 40 | 40 | 40 | 99.99 | 99.97 | 6.12 | 6.19 |
| 9 | 2 | 40 | 39 | 40 | 99.18 | 92.75 | 7.03 | 10.43 |
| 9 | 3 | 40 | 30 | 40 | 96.925 | 87.38 | 8.36 | 13.8 |
| 9 | 4 | 40 | 29 | 40 | 96.37 | 83.91 | 7.325 | 11.63 |
| 9 | 5 | 40 | 0 | 5 | 69.72 | 59.8 | 20.34 | 71.88 |
| 12 | 1 | 40 | 40 | 40 | 99.99 | 99.99 | 6.12 | 6.19 |
| 12 | 2 | 40 | 40 | 40 | 99.68 | 98.14 | 6.095 | 8.8 |
| 12 | 3 | 40 | 40 | 40 | 98.52 | 96.08 | 7.27 | 9.83 |
| 12 | 4 | 40 | 33 | 40 | 97.63 | 77.9 | 6.97 | 9.9 |
| 12 | 5 | 40 | 0 | 13 | 79.46 | 71.5 | 16.175 | 47.33 |
| Workers per node | Case | Shuffle N | Objective A | Objective B | Worst window % | Latest (min) |   |   |
| 9 | 1 | 0 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 1 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 2 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 3 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 4 | Met | Met | 99.99 | 6.19 |   |   |
| 9 | 1 | 5 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 6 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 7 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 8 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 9 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 10 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 11 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 12 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 13 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 14 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 15 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 16 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 17 | Met | Met | 99.97 | 6.12 |   |   |
| 9 | 1 | 18 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 19 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 20 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 21 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 22 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 23 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 24 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 25 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 26 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 27 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 28 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 29 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 30 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 31 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 32 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 33 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 34 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 35 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 36 | Met | Met | 99.98 | 6.12 |   |   |
| 9 | 1 | 37 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 38 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 1 | 39 | Met | Met | 99.99 | 6.12 |   |   |
| 9 | 2 | 0 | Met | Met | 99.8 | 6.75 |   |   |
| 9 | 2 | 1 | Met | Met | 99.55 | 6.16 |   |   |
| 9 | 2 | 2 | Met | Met | 99.77 | 6.53 |   |   |
| 9 | 2 | 3 | Met | Met | 97.04 | 8.59 |   |   |
| 9 | 2 | 4 | Met | Met | 99.69 | 6.19 |   |   |
| 9 | 2 | 5 | Met | Met | 96.76 | 8.55 |   |   |

… (354 more rows in the original file)

**Sheet: Inputs**

| Model inputs and where each one came from |   |   |   |   |
|---|---|---|---|---|
| Values as in model\_inputs.json. Storm data, settings and rules are below. |   |   |   |   |
| Input | Value | Unit | Name in the file | Source |
| Last gasps that get out | 0.735 | share of meters affected | reach\_LAST\_GASP | storm\_2025-07-29\_message\_sample.csv: 4,227 first sends in a 1-in-25 meter sample, against 143,777 meters affected in the Incidents sheet (Restored before midnight for power-ups) |
| Momentaries that get out | 0.523 | share of meters affected | reach\_MOMENTARY | storm\_2025-07-29\_message\_sample.csv: 3,642 first sends in a 1-in-25 meter sample, against 174,060 meters affected in the Incidents sheet (Restored before midnight for power-ups) |
| Power-ups that get out | 0.957 | share of meters affected | reach\_POWER\_UP | storm\_2025-07-29\_message\_sample.csv: 4,322 first sends in a 1-in-25 meter sample, against 112,948 meters affected in the Incidents sheet (Restored before midnight for power-ups) |
| Meter to head end, last gasp, log mean | 2.089 | ln seconds | mesh\_mu\_LAST\_GASP | storm\_2025-07-29\_message\_sample.csv: headend\_received minus meter\_time, lognormal fit, median 8.1 s |
| Meter to head end, last gasp, log spread | 0.74 | ln seconds | mesh\_sigma\_LAST\_GASP | Same fit |
| Meter to head end, momentary, log mean | 3.239 | ln seconds | mesh\_mu\_MOMENTARY | storm\_2025-07-29\_message\_sample.csv: headend\_received minus meter\_time, lognormal fit, median 25.5 s |
| Meter to head end, momentary, log spread | 0.505 | ln seconds | mesh\_sigma\_MOMENTARY | Same fit |
| Meter to head end, power-up, log mean | 3.582 | ln seconds | mesh\_mu\_POWER\_UP | storm\_2025-07-29\_message\_sample.csv: headend\_received minus meter\_time, lognormal fit, median 36.0 s |
| Meter to head end, power-up, log spread | 0.449 | ln seconds | mesh\_sigma\_POWER\_UP | Same fit |
| Spread of meter times in an incident | 2 | s | meter\_time\_spread\_s | storm\_2025-07-29\_message\_sample.csv: meter times fall 0 to 2 s after the incident's Start or Restored time |
| Database time to post a message | 65.3 | ms | post\_db\_ms | sql\_trace\_2026-06-17.txt: 65.30 s at the database for 1,000 posted messages |
| Database time for a duplicate | 21.7 | ms | dup\_db\_ms | sql\_trace\_2026-06-17.txt: 21.70 s at the database for 1,000 duplicates |
| Round trips to post a message | 17 | per message | post\_round\_trips | sql\_trace\_2026-06-17.txt: 17,000 for 1,000 posted messages |
| Round trips for a duplicate | 4 | per message | dup\_round\_trips | sql\_trace\_2026-06-17.txt: 4,000 for 1,000 duplicates |
| Round trip from Milwaukee | 0.2 | ms | rtt\_milwaukee\_ms | BC-27 rev 3 section 5; same figure in sql\_trace\_2026-06-17.txt |
| Round trip from Appleton | 4 | ms | rtt\_appleton\_ms | BC-27 rev 3 section 5, measured 24 February 2026 |
| Time on the application node | 1.5 | ms | app\_ms | Remainder: storm\_2025-07-29\_message\_sample.csv shows 70.2 ms a posted message and 24.0 ms a duplicate with one worker busy; the trace plus round trips gives 68.7 and 22.5 |
| Scatter of posting time | 0.473 | ln | service\_sigma | storm\_2025-07-29\_message\_sample.csv: spread of finished minus started for posted messages, lognormal. The load test percentiles give the same shape |
| Lock and block waits, by workers busy | see table below | ms added, by workers busy | contention\_ms | load\_test\_2026-05.xlsx, Runs: mean at each worker count less the mean at one worker. Checked against the storm up to 8 busy (storm slope 1.07 +/- 0.22 times the test) |
| Share of those waits a duplicate sees | 0.46 | share of the posted figure | dup\_contention\_share | storm\_2025-07-29\_message\_sample.csv: slope of duplicate time on workers busy |
| Redeliveries | 3 | per message | max\_redeliveries | settings\_export\_2026-08-03.json; OPS-SD-114 section 5, fixed |
| Lock and block waits |   |   |   |   |
| Workers busy | Added wait (ms) | Milwaukee, ms a message | Milwaukee, messages a second | Appleton, ms a message (messages a second in brackets) |
| 1 | 0 | 70.2 | 14.245 | 135 ms (7 a second) |
| 2 | 1.3 | 71.5 | 27.972 | 136 ms (15 a second) |
| 4 | 3.1 | 73.3 | 54.5703 | 138 ms (29 a second) |
| 8 | 11.2 | 81.4 | 98.2801 | 146 ms (55 a second) |
| 12 | 22 | 92.2 | 130.152 | 157 ms (77 a second) |
| 16 | 37.1 | 107.3 | 149.115 | 172 ms (93 a second) |
| 20 | 55.8 | 126 | 158.73 | 191 ms (105 a second) |
| 24 | 77.5 | 147.7 | 162.492 | 212 ms (113 a second) |
| 30 | 118.8 | 189 | 158.73 | 254 ms (118 a second) |
| 36 | 169.4 | 239.6 | 150.25 | 304 ms (118 a second) |
| 42 | 224.6 | 294.8 | 142.47 | 359 ms (117 a second) |
| 48 | 292.2 | 362.4 | 132.45 | 427 ms (112 a second) |
| Settings |   |   |   |   |
| Setting | Today | Recommended | Allowed | Source |
| Workers per node | 6 | 12 | 6, 9 or 12 | settings\_export\_2026-08-03.json; OPS-SD-114 section 5 |
| Partitions | 24 | 48 | Follow the workers | Same |
| Topic key | Substation | Feeder | Substation or feeder | Same |
| Acknowledgement timeout (s) | 120 | 480 | 60 to 900 | Same |
| Forward rate (a second) | 90 | 120 | 30 to 200 | Same |
| July 29, 2025: workers per node | 4 |   |   | change\_records.csv, CHG-20260314-07; the partition numbers in the message sample match 16 partitions |
| July 29, 2025: forward rate | 90 |   |   | change\_records.csv, CHG-20250603-02 |
| Storms |   |   |   |   |
| Measure | July 29, 2025 | Level 3 | Level 4 | Source |
| Incidents | 544 | 715 | 1426 | storm\_2025-07-29\_operations.xlsx, Incidents; planning\_storms\_2026.xlsx, rev C |
| Meters losing power | 143777 | 190778 | 412244 | storm\_2025-07-29\_operations.xlsx, Incidents; planning\_storms\_2026.xlsx, rev C |
| Of these, back before midnight | 112948 | 139795 | 322408 | storm\_2025-07-29\_operations.xlsx, Incidents; planning\_storms\_2026.xlsx, rev C |
| Momentaries: meters | 174060 | 225466 | 510549 | storm\_2025-07-29\_operations.xlsx, Incidents; planning\_storms\_2026.xlsx, rev C |
| Messages in the model (mean of five repeats) | 304628 | 392128 | 878595 | Runs sheet |
| Rules |   |   |   |   |
| Rule | Source |   |   |   |
| Head-end queue, timer, copies, partitions, worker order, duplicates | OPS-SD-114 rev 7, sections 2 and 3. Checked in the message sample: partition right for all 13,787 sends, a further copy sent in exactly the cases the timer rule gives |   |   |   |
| Objectives, windows, 200-message minimum | SR-009 rev 4, section 2 |   |   |   |
| Window 16:00 to midnight; later restorations left out | planning\_storms\_2026.xlsx, Notes |   |   |   |
| Waits for lock and block access in Appleton are the same as in Milwaukee for the same number of busy workers | Assumed. The contended lock is taken and released inside one database call (sql\_trace\_2026-06-17.txt), so the link does not lengthen it. The option "diluted" lowers the waits |   |   |   |

… (3 more rows in the original file)
