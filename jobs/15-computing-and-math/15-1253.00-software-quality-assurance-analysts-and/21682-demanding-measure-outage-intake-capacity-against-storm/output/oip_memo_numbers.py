#!/usr/bin/env python3
"""Recalculates every number in the OIP storm readiness memo from oip_capacity.db.

Run:   python3 oip_memo_numbers.py [path to oip_capacity.db]
Needs: Python 3.8 or later. No extra packages. Takes about a minute.

It opens the database read-only. Each line shows what was calculated, then the figure
printed in the memo. A line that does not agree is marked DIFFERS, and the script ends with a count.
To test another assumption, change it in the database (tables parameters, growth_factors,
prod_config, options) and run this again.

The parts are in the same order as the memo:
  1 design storm   2 the nine requirements today   3 how big a storm   4 what to buy   5 assumptions
"""
import datetime as dt
import heapq
import itertools
import os
import pathlib
import random
import sqlite3
import statistics
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DB = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "oip_capacity.db")
if not os.path.exists(DB):
    sys.exit("Database not found: " + DB)
con = sqlite3.connect(pathlib.Path(DB).resolve().as_uri() + "?mode=ro", uri=True)


def rows(sql, *a):
    return con.execute(sql, a).fetchall()


def one(sql, *a):
    return con.execute(sql, a).fetchone()[0]


def param(name):
    return one("SELECT value FROM parameters WHERE name=?", name)


def prod(path):
    return one("SELECT value FROM prod_config WHERE path=?", path)


def test(path):
    return one("SELECT value FROM test_config WHERE path=?", path)


checked = differs = 0


def head(t):
    print("\n" + t + "\n" + "-" * len(t))


def show(what, value, memo=None):
    """Print a figure. If the memo prints it, compare with the memo's text."""
    global checked, differs
    if memo is None:
        print("  %-86s %s" % (what, value))
        return
    checked += 1
    ok = str(value) == memo
    differs += not ok
    print("  %-86s %-28s memo: %-28s %s" % (what, value, memo, "ok" if ok else "DIFFERS"))


def pctile(values, p):
    """Percentile, linear between neighbours."""
    v = sorted(values)
    k = (len(v) - 1) * p / 100.0
    i = int(k)
    return v[i] + (v[min(i + 1, len(v) - 1)] - v[i]) * (k - i)


# =============================================================== settings
LIMIT = float(param("cpu_limit_pct"))
TICKET_S = float(param("ticket_limit_s"))
LOOKUP_S = float(param("lookup_limit_s"))
ONTIME = float(param("percent_on_time"))
GATE_NOW = float(prod("gateway/routes/POST /v2/reports/rate_limit_per_s"))
BURST = float(prod("gateway/routes/POST /v2/reports/burst"))
RESENDS = int(prod("gateway/client_resend_on_429"))
GATE_H = float(param("option_h_rate_per_s"))
PARTS_NOW = int(prod("messaging/topics/customer-reports/partitions"))
PARTS_B = int(param("option_b_partitions"))
NODES = int(prod("app_tier/nodes"))
APP_V = float(prod("app_tier/vcpu_per_node"))
DB_V = float(prod("database/primary/vcpu"))
CREW = float(prod("database/schemas/crew_dispatch/cpu_vcpu_avg_storm"))
F_EXTRA = float(param("option_f_extra_vcpu"))
G_CUT = float(param("option_g_last_gasp_cut"))
GROW = dict(rows("SELECT stream, factor FROM growth_factors"))
T_DB = one("SELECT value FROM test_environment WHERE item='db_vcpu'")
T_APPV = one("SELECT value FROM test_environment WHERE item='app_vcpu_per_node'")

# =============================================================== 1 design storm
storm = rows("SELECT interval_start_local, reports_per_s, lookups_per_s, last_gasp_per_s "
             "FROM v_design_storm_5min ORDER BY 1")
T = [r[0] for r in storm]
REP, LOOK, GASP = ([r[i] for r in storm] for i in (1, 2, 3))


def busiest(series, n):
    """Highest average over n consecutive 5-minute intervals, and the index where it starts."""
    best = max(range(len(series) - n + 1), key=lambda i: sum(series[i:i + n]))
    return sum(series[best:best + n]) / n, best


def clock(i):
    h = 13 * 60 + 5 * i
    return "%02d:%02d" % (h // 60 % 24, h % 60)


rep5, _ = busiest(REP, 1)
rep15, i15 = busiest(REP, 3)
rep60, i60 = busiest(REP, 12)
look15, iL = busiest(LOOK, 3)
gasp15, iG = busiest(GASP, 3)

head("1. The design storm (storm of record, resends taken out, times growth)")
show("Customer reports, busiest 15 min, per second (from %s)" % clock(i15), "%.1f" % rep15, "14.6")
show("Customer reports, busiest 60 min, per second (%s to %s)" % (clock(i60), clock(i60 + 12)), "%.1f" % rep60)
show("Customer reports, busiest 5 min, per second", "%.2f" % rep5)
show("Status lookups, busiest 15 min, per second (from %s)" % clock(iL), "%.0f" % look15, "151")
show("Last gasp, busiest 15 min, per second (from %s)" % clock(iG), "%.0f" % gasp15, "913")
acc5 = one("SELECT MAX(accepted)/300.0 FROM v_storm_5min")
show("July test rate for reports = most Storm Desk let in x growth", "%.1f" % (acc5 * GROW["customer_reports"]), "10.8")
show("Design storm busiest 15 min, full size reports, count", "%d" % round(rep15 * 900))

# =============================================================== lanes (partitions)
def murmur2(b):
    """The hash the production partitioner uses (prod_config: 'murmur2 (default)')."""
    m, mask, n = 0x5BD1E995, 0xFFFFFFFF, len(b)
    h = (0x9747B28C ^ n) & mask
    for i in range(0, n - n % 4, 4):
        k = int.from_bytes(b[i:i + 4], "little") * m & mask
        k = (k ^ k >> 24) * m & mask
        h = (h * m & mask) ^ k
    tail = b[n - n % 4:]
    if tail:
        h = (h ^ int.from_bytes(tail, "little")) * m & mask
    h = (h ^ h >> 13) * m & mask
    return h ^ h >> 15


def partition(key, n):
    return (murmur2(key.encode()) & 0x7FFFFFFF) % n


wrong = sum(partition(k, PARTS_NOW) != p for p, ks in
            rows("SELECT partition, keys_seen_30d FROM prod_topic_partitions WHERE keys_seen_30d IS NOT NULL")
            for k in ks.split())
feeders = rows("SELECT feeder_id, district_code, reports_excl_resends FROM storm_feeders_1655_1755")
hour_total = sum(f[2] for f in feeders)
DNAME = dict(rows("SELECT district_code, service_district FROM storm_districts"))


def hottest(key, n):
    """Share of the busiest hour's reports that falls on the busiest lane."""
    load = {}
    for f, d, c in feeders:
        p = partition(d if key == "district" else f, n)
        load[p] = load.get(p, 0) + c
    p = max(load, key=load.get)
    return load[p] / hour_total, p


handling = [r[0] for r in rows("SELECT handling_s FROM v_r104_reports WHERE ticket_id IS NOT NULL")]
svc = sum(handling) / len(handling)
lane_rate = 1 / svc


def lane_size(key, n):
    """Storm size, percent, at which the busiest lane is full over the busiest 60 minutes."""
    return 100 * lane_rate / (hottest(key, n)[0] * rep60)


# =============================================================== storm replay
district = {(t, d): n for t, d, n in
            rows("SELECT interval_start_local, district_code, received-resends FROM storm_reports_5min")}
dist_hour = {}
for f, d, c in feeders:
    dist_hour[d] = dist_hour.get(d, 0) + c
HOUR_A, HOUR_B = i60 * 300, (i60 + 12) * 300
DELAY = float(param("resend_delay_s"))


def replay(size, key, n, gate, seed):
    """Plays the design storm at 'size' through the gateway limit and the lanes.
    Reports arrive at random within each 5 minutes. Handling times are drawn from R-104.
    Each lane does one report at a time, in order.
    Returns (% of busiest-hour reports ticketed in time, longest wait from 30 min after, list of
    (received s, lane, ticketed s), reports refused at first try in busiest 15 min)."""
    rng = random.Random(seed)
    share = {}
    for f, d, c in feeders:
        p = partition(d if key == "district" else f, n)
        s = share.setdefault(d, {})
        s[p] = s.get(p, 0) + c / dist_hour[d]
    arrive = []
    for i, t in enumerate(T):
        rate = {}
        for d, s in share.items():
            for p, v in s.items():
                rate[p] = rate.get(p, 0) + district[t, d] * GROW["customer_reports"] * size * v / 300
        for p, lam in rate.items():
            if lam > 0:
                u = i * 300 + rng.expovariate(lam)
                while u < (i + 1) * 300:
                    arrive.append((u, p, 0))
                    u += rng.expovariate(lam)
    heapq.heapify(arrive)
    tokens, last, free, out, refused = BURST, 0.0, {}, [], 0
    a15, b15 = i15 * 300, (i15 + 3) * 300
    while arrive:
        t, p, k = heapq.heappop(arrive)
        tokens, last = min(BURST, tokens + (t - last) * gate), t
        if tokens >= 1:
            tokens -= 1
            end = max(t, free.get(p, 0)) + handling[int(rng.random() * len(handling))]
            free[p] = end
            out.append((t, p, end))
        else:
            refused += k == 0 and a15 <= t < b15
            if k < RESENDS:
                heapq.heappush(arrive, (t + DELAY, p, k + 1))
    hour = [e - t <= TICKET_S for t, p, e in out if HOUR_A <= t < HOUR_B]
    after = max((e - t for t, p, e in out if t >= HOUR_B + 1800), default=0)
    return 100 * sum(hour) / len(hour), after, out, refused


SEEDS = range(11)

# =============================================================== processor model
runs = rows("SELECT run_id, reports_ticketed_per_s, lookups_completed_per_s, last_gasp_per_s, "
            "db_cpu_pct/100.0*?, app_cpu_pct/100.0*app_nodes_up*? FROM perf_metrics_1min", T_DB, T_APPV)


def fit(col):
    """Least squares: processors used = idle + a*reports + b*lookups + c*last gasp (per second).
    Fitted on the three single-stream runs only, so R-104 can be used to check it."""
    data = [((1.0, r[1], r[2], r[3]), r[col]) for r in runs if r[0] != "R-104"]
    m = [[sum(x[i] * x[j] for x, _ in data) for j in range(4)] + [sum(x[i] * y for x, y in data)] for i in range(4)]
    for i in range(4):
        piv = max(range(i, 4), key=lambda r: abs(m[r][i]))
        m[i], m[piv] = m[piv], m[i]
        m[i] = [v / m[i][i] for v in m[i]]
        for r in range(4):
            if r != i:
                m[r] = [a - m[r][i] * b for a, b in zip(m[r], m[i])]
    return [m[i][4] for i in range(4)]


DBC, APC = fit(4), fit(5)


def cpu_db(size=1.0, opts=(), reports=None):
    """Worst 15 minutes on the database primary: (percent of its processors, start index)."""
    v = float(param("option_e_db_vcpu")) if "E" in opts else DB_V
    fixed = DBC[0] + CREW + (F_EXTRA if "F" in opts else 0)
    r = reports or [q * size for q in REP]
    s = [fixed + DBC[1] * r[i] + (0 if "D" in opts else DBC[2] * LOOK[i] * size)
         + DBC[3] * GASP[i] * size * ((1 - G_CUT) if "G" in opts else 1) for i in range(len(T))]
    worst, at = busiest(s, 3)
    return 100 * worst / v, at


def cpu_app(size=1.0, nodes=NODES - 1):
    """Worst 15 minutes on the application nodes. Idle load is per node."""
    idle = APC[0] / one("SELECT value FROM test_environment WHERE item='app_nodes'") * nodes
    s = [idle + size * (APC[1] * REP[i] + APC[2] * LOOK[i] + APC[3] * GASP[i]) for i in range(len(T))]
    return 100 * busiest(s, 3)[0] / (nodes * APP_V)


def size_at_limit(f):
    """Storm size, percent, at which f(size) reaches the CPU limit. CPU rises in a straight line."""
    a, b = f(0.5), f(1.0)
    return 100 * (0.5 + 0.5 * (LIMIT - a) / (b - a))


# =============================================================== 2 the nine, today
head("2. The nine requirements, production as it is today, full design storm")
short = 100 * (1 - (GATE_NOW * 900 + BURST) / (rep15 * 900))
show("CAP-01  gateway limit on customer reports, per second", "%.0f" % GATE_NOW, "12")
show("CAP-01  share of busiest-15-min reports that cannot get in, at least", "%.0f%%" % short, "17%")

hot, hp = hottest("district", PARTS_NOW)
hot_keys = sorted({DNAME[d] for f, d, c in feeders if partition(d, PARTS_NOW) == hp})
show("CAP-02  production keys this hash puts on the wrong partition (0 = hash is right)", wrong)
show("CAP-02  busiest lane carries", " and ".join(hot_keys), "Detroit West and Downriver")
show("CAP-02  reports arriving on that lane, busiest hour, per second", "%.1f" % (hot * rep60), "2.6")
show("CAP-02  average time to handle one report in R-104, seconds", "%.1f" % svc, "1.7")
show("CAP-02  reports one lane can handle, per second", "%.1f" % lane_rate, "0.6")
used = one("SELECT COUNT(*) FROM prod_topic_partitions WHERE messages_30d>0")
show("CAP-02  lanes in production / lanes that get any reports", "%d / %d" % (PARTS_NOW, used), "24 / 15")
show("CAP-02  lanes that get none", PARTS_NOW - used, "9")
today = [replay(1.0, "district", PARTS_NOW, GATE_NOW, s) for s in SEEDS]
show("CAP-02  storm replay: accepted reports ticketed within 60 s, busiest hour", "%.0f%%" % statistics.median(r[0] for r in today), "13%")

# lookups: injector threads waited for the answer before sending again, so a freeze hid the
# lookups that should have been sent during it. Put one back for each 3 s of waiting.
pace = float(test("scenarios/status_lookups/pacing_s")) * 1000
raw = [(r[0], r[1]) for r in rows("SELECT elapsed_ms, http_status FROM r104_lookups_inj3")]
full = []
for e, _ in raw:
    while e > 0:
        full.append(e)
        e -= pace
p95raw = pctile([e for e, _ in raw], 95) / 1000
within = 100 * sum(e <= LOOKUP_S * 1000 for e in full) / len(full)
freezes = rows("SELECT MIN(start_ms), MAX(start_ms+elapsed_ms) FROM r104_lookups_inj3 WHERE elapsed_ms>10000 "
               "GROUP BY start_ms/300000")
length = statistics.mean((b - a) / 1000 for a, b in freezes)
show("CAP-03  p95 as logged, seconds (July summary's figure)", "%.2f" % p95raw)
show("CAP-03  answered within 2.0 s once the hidden lookups are put back", "%.0f%%" % within, "90%")
show("CAP-03  p95 once the hidden lookups are put back, seconds", "%.0f" % (pctile(full, 95) / 1000))
show("CAP-03  freezes in the 40-minute run / minutes between them", "%d / %d" % (len(freezes), int(prod("database/scheduled_jobs/refresh_outage_status/every_s")) // 60), "8 / 5")
show("CAP-03  average length of a freeze, seconds", "%.0f" % length, "32")
show("CAP-03  95 percent answered within, outside the freezes, seconds", "%.1f" % (pctile([e for e, _ in raw if e <= 10000], 95) / 1000), "0.6")

g12 = rows("SELECT MAX(last_gasp_lag_p95_s), AVG(last_gasp_per_s) FROM perf_metrics_1min WHERE run_id='R-103' AND step='last gasp 1200/s'")[0]
g4 = rows("SELECT MAX(last_gasp_lag_p95_s), AVG(last_gasp_per_s) FROM perf_metrics_1min WHERE run_id='R-104'")[0]
show("CAP-04  last gasp alone, R-103 top step, per second", "%d" % round(g12[1], -2), "1200")
show("CAP-04  p95 in the worst minute of that step, seconds", "%.0f" % g12[0], "43")
show("CAP-04  last gasp rate in R-104, all three together, per second", "%.0f" % round(g4[1], -1), "450")

lost = one("SELECT COUNT(*) FROM v_r104_reports v WHERE ticket_id IS NULL AND \"offset\" < "
           "(SELECT MAX(\"offset\") FROM r104_worker w WHERE w.partition=v.partition)")
nolog = one("SELECT COUNT(*) FROM v_r104_reports WHERE ticket_id IS NULL")
show("CAP-05  accepted reports in R-104 without a ticket", nolog, "49")
show("CAP-05  of those, overtaken by later reports in the same lane: lost for good", lost, "12")
show("CAP-05  still in the queue when logging stopped", nolog - lost, "37")
show("CAP-05  same, from the per-minute file (last minute's queue)", one("SELECT report_queue_depth FROM perf_metrics_1min WHERE run_id='R-104' ORDER BY minute_utc DESC LIMIT 1"))

inv = one("SELECT COUNT(*) FROM (SELECT ticketed_ms, LAG(ticketed_ms) OVER (PARTITION BY partition ORDER BY \"offset\") p FROM r104_worker) WHERE ticketed_ms<p")
tick = one("SELECT COUNT(*) FROM r104_worker")
late_f = one("SELECT COUNT(*) FROM (SELECT ticketed_ms, MAX(ticketed_ms) OVER (PARTITION BY feeder_id ORDER BY received_ms, report_id "
             "ROWS BETWEEN UNBOUNDED PRECEDING AND 1 PRECEDING) p FROM v_r104_reports WHERE ticket_id IS NOT NULL) WHERE ticketed_ms<p")
show("CAP-06  tickets out of order within a lane, R-104", inv, "0")
show("CAP-06  tickets in R-104", "{:,}".format(tick), "25,718")
show("CAP-06  out of order within a feeder, R-104 (random key, not production's)", late_f, "783")
show("CAP-06  key in production / key in R-104", prod("messaging/topics/customer-reports/message_key") + " / " + test("scenarios/customer_reports/message_key"))

pred = DBC[0] + sum(k * one("SELECT AVG(%s) FROM perf_metrics_1min WHERE run_id='R-104'" % c) for k, c in
                    zip(DBC[1:], ("reports_ticketed_per_s", "lookups_completed_per_s", "last_gasp_per_s")))
real = one("SELECT AVG(db_cpu_pct)/100.0 FROM perf_metrics_1min WHERE run_id='R-104'") * T_DB
show("CAP-07  database processors per report/s, lookup/s, last gasp/s", "%.3f, %.4f, %.5f" % tuple(DBC[1:]))
show("CAP-07  check: R-104 database use predicted / measured, processors", "%.1f / %.1f" % (pred, real), "13.9 / 14.0")
show("CAP-07  the estimate is off by less than 1 percent", "yes" if abs(pred / real - 1) < 0.01 else "no", "yes")
d0, at = cpu_db()
show("CAP-07  database primary, worst 15 min (from %s), reports ticketed as they arrive" % clock(at), "%.0f%%" % d0, "76%")
show("CAP-07  of which crew dispatch, processors (not in the July runs)", "%.1f" % CREW, "4.8")
show("CAP-07  without crew dispatch", "%.0f%%" % (d0 - 100 * CREW / DB_V))
done = [0] * len(T)
for t, p, e in today[0][2]:
    if e < len(T) * 300:
        done[int(e // 300)] += 1 / 300
choked, at2 = cpu_db(reports=done)
show("CAP-07  same, with tickets held back by today's queue (from %s)" % clock(at2), "%.0f%%" % choked, "66%")
show("CAP-07  application tier, worst 15 min, one node out", "%.0f%%" % cpu_app(), "33%")

waits = [max(e - t for t, p, e in r[2] if HOUR_B + 1800 <= t < HOUR_B + 2100) / 3600 for r in today]
show("CAP-08  replay: longest wait for a report received 30 min after the peak, hours", "%.0f" % statistics.median(waits), "6")
show("CAP-08  replay: longest wait at any time after that, hours", "%.0f" % (statistics.median(r[1] for r in today) / 3600))

err = rows("SELECT SUM(lookup_errors), SUM(lookups_completed_per_s*60) FROM perf_metrics_1min WHERE run_id='R-104'")[0]
show("CAP-09  server errors, R-104, all injectors", "%.1f%%" % (100 * err[0] / err[1]), "0.2%")
show("CAP-09  lookup rate it was tested at, per second", test("scenarios/status_lookups/target_rate_per_s"), "75")
show("CAP-09  most lookups the test could have waiting at once", int(test("scenarios/status_lookups/injectors")) * int(test("scenarios/status_lookups/threads_per_injector")), "225")
show("CAP-09  lookups that would be waiting at the end of a freeze, design storm", "{:,.0f}".format(round(look15 * length, -2)), "4,800")
show("CAP-09  database connection limit", prod("database/settings/max_connections"), "600")

# =============================================================== 3 how big a storm
REC = ("B", "C", "D", "F", "H")
head("3. How big a storm, percent of the design storm")
lanes_now, lanes_rec = lane_size("district", PARTS_NOW), lane_size("feeder", PARTS_B)
gate_now, gate_rec = 100 * GATE_NOW / rep5, 100 * GATE_H / rep5
db_now, db_rec = size_at_limit(lambda s: cpu_db(s)[0]), size_at_limit(lambda s: cpu_db(s, REC)[0])
app_sz = size_at_limit(cpu_app)
show("Ticketing lanes, today", "%.0f%%" % lanes_now, "23%")
show("Ticketing lanes, after B and C", "%.0f%%" % lanes_rec, "116%")
show("Gateway limit, today (against the busiest 5 minutes)", "%.0f%%" % gate_now, "80%")
show("Gateway limit, after H", "%.0f%%" % gate_rec, "120%")
show("Database primary at 70 percent, today", "%.0f%%" % db_now, "90%")
show("Database primary at 70 percent, after D and F", "%.0f%%" % db_rec, "109%")
show("Application tier at 70 percent, one node out, today and after", "over 200%" if app_sz > 200 else "%.0f%%" % app_sz, "over 200%")
show("SIZE WE CAN CARRY TODAY", "%.0f%%" % min(lanes_now, gate_now, db_now, app_sz), "23%")
show("SIZE WE CAN CARRY AFTER (smallest of the four)", "%.0f%%" % min(lanes_rec, gate_rec, db_rec, app_sz), "109%")
spare = (LIMIT - cpu_db(1, REC)[0]) / 100 * DB_V
show("Database room left at 100 percent after the changes, processors", "%.1f" % spare, "1.4")
per = db_rec - 100 * (db_rec / 100 - 1 / ((cpu_db(1, REC)[0] - cpu_db(0.5, REC)[0]) * 2 / 100 * DB_V))
show("One processor more of other work takes off this many points", "%.0f" % per, "7")
print("  Replay as a cross-check, %d random replays each, median percent on time in the busiest hour:" % len(SEEDS))
for pc in (20, 21, 22, 23, 24, 25):
    r = [replay(pc / 100, "district", PARTS_NOW, GATE_NOW, s)[0] for s in SEEDS]
    show("  today, storm at %d%%: median on time, and replays that pass" % pc, "%.1f%%, %d of %d" % (statistics.median(r), sum(v >= ONTIME for v in r), len(r)))
for pc in (100, int(db_rec)):
    r = [replay(pc / 100, "feeder", PARTS_B, GATE_H, s) for s in SEEDS]
    show("  after, storm at %d%%: worst on time / longest late wait s / refused" % pc, "%.1f%% / %.0f / %d" % (min(v[0] for v in r), max(v[1] for v in r), max(v[3] for v in r)))
    if pc == 100:
        show("CAP-02 after: on time in the worst replay, over", "%d%%" % min(99, int(min(v[0] for v in r))), "99%")
        show("CAP-08 after: longest wait from 30 min after the peak, under 30 s", "yes" if max(v[1] for v in r) < 30 else "no", "yes")

# =============================================================== 4 what to buy
head("4. What to buy")
opt = {o: (p, w, t) for o, p, w, t in rows("SELECT option, price_usd, weeks, team FROM options")}
budget = int(param("budget_usd"))
d8 = dt.date.fromisoformat
start, by, fz1, fz2 = (d8(param(k)) for k in ("work_start", "live_by", "freeze_first_day", "freeze_last_day"))


def live(order):
    """Go-live dates for one team's items done back to back. Work ends on a Friday; anything that
    ends in the freeze goes live on the first day after it."""
    day, out = start, {}
    for o in order:
        day += dt.timedelta(weeks=opt[o][1])
        ready = day - dt.timedelta(days=3)
        out[o] = fz2 + dt.timedelta(days=1) if fz1 <= ready <= fz2 else ready
    return out


sched = {}
for team in (("F", "D"), ("C", "B")):
    sched.update(live(team))
fmt = lambda x: "%s %d" % (x.strftime("%b"), x.day)
for o, price, date in (("B", "$18,000", "Jan 4"), ("C", "$64,000", "Nov 20"), ("D", "$112,000", "Jan 4"), ("F", "$22,000", "Oct 23")):
    show("Option %s price" % o, "${:,}".format(opt[o][0]), price)
    show("Option %s can go live (C before B, F before D)" % o, fmt(sched[o]), date)
cost = sum(opt[o][0] for o in REC)
show("Total", "${:,}".format(cost), "$216,000")
show("Budget", "${:,}".format(budget), "$250,000")
show("Left over", "${:,}".format(budget - cost), "$34,000")
show("Weeks from the last go-live to 1 March", (by - max(sched.values())).days // 7, "8")
show("Weeks the Intake team has free between B and 1 March", (by - start).days // 7 - opt["C"][1] - opt["B"][1], "11")
show("Storm size with C in and B not yet (24 lanes by feeder)", "%.0f%%" % lane_size("feeder", PARTS_NOW), "70%")
show("Storm size with B alone (48 lanes by district)", "%.0f%%" % lane_size("district", PARTS_B), "23%")
show("Database after B, C, D, F, H", "%.0f%%" % cpu_db(1, REC)[0], "66%")
show("Database with B, C, F, H only", "%.0f%%" % cpu_db(1, ("F",))[0], "80%")
show("Database with G in place of D", "%.0f%%" % cpu_db(1, ("F", "G"))[0], "74%")
show("Database with D but not F (lookups still freeze)", "%.0f%%" % cpu_db(1, ("D",))[0])
show("Option A price", "${:,}".format(opt["A"][0]), "$164,000")
show("Option G price", "${:,}".format(opt["G"][0]), "$88,000")
show("Saved by taking G in place of D", "${:,}".format(opt["D"][0] - opt["G"][0]), "$24,000")
show("Option E price", "${:,}".format(opt["E"][0]), "$395,000")
show("Option E ready", fmt(live(("E",))["E"]), "Mar 12")

# every combination of A to H: which fit the money and the date and pass CAP-01, 02, 03, 07 and 08?
passes = []
for n in range(9):
    for s in itertools.combinations("ABCDEFGH", n):
        price = sum(opt[o][0] for o in s)
        teams = {}
        for o in s:
            teams.setdefault(opt[o][2], []).append(o)
        if price > budget or any(max(live(v).values()) > by for v in teams.values()):
            continue
        lanes = lane_size("feeder" if "C" in s else "district", PARTS_B if "B" in s else PARTS_NOW)
        nodes = NODES - 1 + (4 if "A" in s else 0)
        if lanes >= 100 and (GATE_H if "H" in s else GATE_NOW) >= rep5 and "F" in s \
                and cpu_db(1, s)[0] <= LIMIT and cpu_app(1, nodes) <= LIMIT:
            passes.append("".join(s))
show("Of all 256 combinations, those that fit money and date and pass", ", ".join(passes), "BCDFH")

# =============================================================== 5
head("5. Assumptions")
show("Crew dispatch in a storm, processors (drill, not a storm)", "%.1f" % CREW, "4.8")
show("Option F extra load, processors", "%.1f" % F_EXTRA, "1.2")
show("Reports at risk when a node fails, today: lanes per node x 5", int(-(-PARTS_NOW // NODES)) * int(prod("messaging/consumers/report-ticketer/max_poll_records")))
show("Reports at risk when a node fails, after B: lanes per node x 5", int(-(-PARTS_B // NODES)) * int(prod("messaging/consumers/report-ticketer/max_poll_records")), "25")

show("Work starts", fmt(start), "Sep 28")

print("\n%d memo figures checked, %d differ." % (checked, differs))
sys.exit(1 if differs else 0)
