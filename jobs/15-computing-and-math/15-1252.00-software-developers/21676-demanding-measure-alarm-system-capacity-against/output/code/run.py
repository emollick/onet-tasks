#!/usr/bin/env python3
"""python3 run.py [inputs folder] [output folder]
Builds capability.sqlite from the inputs folder and works out every number in the memo."""
import csv
import math
import pathlib
import random
import sqlite3
import statistics as st
import sys

from load import load_exports, load_files, load_prospect, put
from simulate import CallModel, run_event

HERE = pathlib.Path(__file__).resolve().parent
SRC = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent.parent / "inputs"
OUT = pathlib.Path(sys.argv[2]) if len(sys.argv) > 2 else HERE.parent
CUSTOMER = "HFP"
GROWER_LIST = "harpers_ford_growers.xlsx"

# Schedule B, Rev 2, section 3, as numbers. Read off the PDF by hand.
REQUIREMENTS = [
    (CUSTOMER, "B-1", "First ring after the start of the condition", 180, "seconds", 95, "% of farm alarms a month"),
    (CUSTOMER, "B-2", "Person reached after the start of the condition", 600, "seconds", 90, "% of farm alarms a month"),
    (CUSTOMER, "B-3", "B-1 and B-2 in each regional event, up to the design event", 40, "% of all farms in 10 minutes", None, None),
    (CUSTOMER, "B-4", "Alarm and clear messages lost, over 12 months", 1, "per 1,000", None, None),
    (CUSTOMER, "B-5", "Lost house found and call started", 30, "minutes", 100, "% of houses"),
    (CUSTOMER, "B-6", "Alarm and call records kept", 24, "months", 100, "% of records")]
DESIGN_SHARE, DESIGN_SECONDS = 0.40, 600
MESSAGE_V4_FROM = "2026-06-09 12:00:00"      # 08:00 Eastern. Calls got shorter, so hold times are from here on
DESK_PHONES = 3                              # three desk numbers call out on the same trunk
RUNS = 500

# ---------------------------------------------------------------- build
db = OUT / "capability.sqlite"
db.unlink(missing_ok=True)
con = sqlite3.connect(db)
con.executescript((HERE / "schema.sql").read_text())
loaded = load_exports(con, SRC)
loaded.update(load_prospect(con, CUSTOMER, SRC / GROWER_LIST))
load_files(con, SRC, loaded)
put(con, "requirement", REQUIREMENTS)
con.commit()
con.executescript((HERE / "views.sql").read_text())


def q(sql, *a):
    return con.execute(sql, a).fetchall()


def one(sql, *a):
    return q(sql, *a)[0][0]


def setting(key):
    return float(one("SELECT value FROM setting WHERE key = ?", key))


# ---------------------------------------------------------------- checks: stop if the exports don't agree
def check(what, sql, want=0):
    got = one(sql)
    if got != want:
        raise SystemExit(f"CHECK FAILED: {what}: got {got}, expected {want}")
    print(f"  ok  {what}")


print("Checks")
check("foreign keys hold", "SELECT COUNT(*) FROM pragma_foreign_key_check")
check("a resend never differs from the first copy", """SELECT COUNT(*) FROM (SELECT 1 FROM alarm_message
      GROUP BY controller_id, boot, seq HAVING COUNT(DISTINCT msg || kind || raised_at_as_logged) > 1)""")
check("time zones line up: first call is due 20 s after the first alarm arrives, every time", f"""
      SELECT COUNT(*) FROM farm_alarm f JOIN (SELECT incident_id, MIN(queued_at) q FROM dial_attempt GROUP BY 1)
      USING (incident_id) WHERE strftime('%s', q) - strftime('%s', first_received_at) <> {setting('ingest.coalesce_s'):.0f}""")
check("every dispatcher call since the cutover has its carrier record, same second, same phone", """
      SELECT COUNT(*) FROM dial_attempt d LEFT JOIN trunk_call t USING (call_ref) WHERE d.started_at >= '2026-03-24 10:00:00'
      AND (t.cdr_id IS NULL OR t.invite_at <> d.started_at OR t.to_number <> '+1' || REPLACE(d.phone, '-', ''))""")
check("every carrier alarm call has a dispatcher row",
      "SELECT COUNT(*) FROM trunk_call WHERE call_ref IS NOT NULL AND call_ref NOT IN (SELECT call_ref FROM dial_attempt)")
check("every incident ended", "SELECT COUNT(*) FROM farm_alarm WHERE ended_at IS NULL")
check("grower list: houses on the farm sheet match the house sheet",
      "SELECT COUNT(*) FROM v_prospect_farm WHERE houses <> houses_stated")
check("a farm is all wired or all cellular, with one power delay", """SELECT COUNT(*) FROM (SELECT farm_id FROM house
      GROUP BY farm_id HAVING COUNT(DISTINCT link) + COUNT(DISTINCT power_delay_s) > 2 UNION ALL SELECT farm_no FROM prospect_house
      GROUP BY customer, farm_no HAVING COUNT(DISTINCT link) + COUNT(DISTINCT power_delay_s) + COUNT(DISTINCT heartbeat_min) > 3)""")

# ---------------------------------------------------------------- results
results = []


def add(line, measure, value, unit, basis, source):
    results.append((len(results) + 1, line, measure, value, unit, basis, source))


# --- size
ours = one("SELECT COUNT(*) FROM farm WHERE status = 'active'")
our_houses = one("SELECT COUNT(*) FROM house JOIN farm USING (farm_id) WHERE status = 'active'")
theirs = one("SELECT COUNT(*) FROM prospect_farm WHERE customer = ?", CUSTOMER)
their_houses = one("SELECT COUNT(*) FROM prospect_house WHERE customer = ?", CUSTOMER)
both = one("SELECT COUNT(*) FROM prospect_farm p JOIN farm f ON f.farm_id = p.our_farm_id WHERE customer = ? AND status = 'active'", CUSTOMER)
both_gone = one("SELECT COUNT(*) FROM prospect_farm p JOIN farm f ON f.farm_id = p.our_farm_id WHERE customer = ? AND status = 'cancelled'", CUSTOMER)
both_houses = one("""SELECT COUNT(*) FROM house h JOIN prospect_farm p ON p.our_farm_id = h.farm_id JOIN farm f USING (farm_id)
                     WHERE customer = ? AND status = 'active'""", CUSTOMER)
both_stated = one("SELECT SUM(houses_stated) FROM prospect_farm p JOIN farm f ON f.farm_id = p.our_farm_id WHERE customer = ? AND status = 'active'", CUSTOMER)
total = ours - both + theirs
P = "prospect_farm, farm (premises ID)"
add("size", "Active farms on our service", ours, "farms", "count", "farm")
add("size", "Active houses on our service", our_houses, "houses", "count", "house")
add("size", "Harpers Ford farms", theirs, "farms", "count", "prospect_farm")
add("size", "Harpers Ford houses", their_houses, "houses", "count", "prospect_house")
add("size", "Harpers Ford farms we already serve", both, "farms", "count", P)
add("size", "Harpers Ford farms that cancelled with us", both_gone, "farms", "count", P)
add("size", "Houses we have at the farms we already serve", both_houses, "houses", "count", P)
add("size", "Houses Harpers Ford lists at those same farms", both_stated, "houses", "count", P)
add("size", "Farms on the service with all Harpers Ford farms on", total, "farms", "worked out", P)
for link in ("wired", "cell"):
    f_, h_ = q("SELECT COUNT(*), SUM(houses) FROM v_prospect_farm WHERE customer = ? AND link = ?", CUSTOMER, link)[0]
    add("size", f"Harpers Ford {link} farms", f_, "farms", "count", "v_prospect_farm")
    add("size", f"Harpers Ford {link} houses", h_, "houses", "count", "v_prospect_farm")
for phone, name, farms in q("SELECT phone, name, farms FROM v_shared_phone WHERE who = ? AND contact_no = 2 ORDER BY farms DESC", CUSTOMER):
    add("size", f"Farms with '{name}' as 2nd call", farms, "farms", "count", "v_shared_phone")
two = one("SELECT COUNT(*) FROM v_prospect_farm WHERE customer = ? AND contacts = 2", CUSTOMER)
add("size", "Harpers Ford farms with only two contacts", two, "farms", "count", "v_prospect_farm")

# --- B-1, B-2 today
months = q("SELECT * FROM v_b1_b2_by_month")
add("B-1", "Months measured (first and last are part months)", len(months), "months", "count", "v_b1_b2_by_month")
add("B-1", "Months at or over 95%", sum(m[2] >= 95 for m in months), "months", "measured", "v_b1_b2_by_month")
add("B-2", "Months at or over 90%", sum(m[3] >= 90 for m in months), "months", "measured", "v_b1_b2_by_month")
for m in months:
    how = "measured" if m[5] else "worked out (no carrier record before 2026-03-24)"
    add("B-1", f"Today, {m[0]} ({m[1]} farm alarms)", m[2], "%", how, "v_b1_b2_by_month")
    add("B-2", f"Today, {m[0]} ({m[1]} farm alarms)", m[3], "%", "measured", "v_b1_b2_by_month")
a, b, c = q("SELECT COUNT(*), AVG(COALESCE(to_first_ring_s <= 180, 0)) * 100, AVG(COALESCE(to_reached_s <= 600, 0)) * 100 FROM farm_alarm WHERE counts")[0]
add("B-2", "Today, whole record", round(c, 1), "%", "measured", "farm_alarm")
add("B-2", "Today, share of farm alarms where nobody was ever reached",
    round(100 * one("SELECT AVG(reached_at IS NULL) FROM farm_alarm WHERE counts"), 1), "%", "measured", "farm_alarm")

# --- B-1, B-2 with their settings and their call lists, on days without a regional event: our own farm
# alarms since Sept 2025, each call moved later by the difference between their delay and the delay the
# alarm really had. A call that would then start after the power was back is taken out.
PD, OD = q("SELECT MAX(power_delay_s), MAX(other_delay_s) FROM prospect_house WHERE customer = ?", CUSTOMER)[0]
replay = {}
for month, n_contacts, ring_s, ack_s in q("""
  WITH x AS (SELECT f.*, CASE WHEN kind = 'POWER' THEN ? ELSE ? END - delay_s AS shift,
                    (SELECT COUNT(*) FROM farm_contact c WHERE c.farm_id = f.farm_id) AS contacts
             FROM farm_alarm f WHERE counts AND date(started_at_local) NOT IN (SELECT event_date FROM v_regional_event)),
  d AS (SELECT x.incident_id, MIN(CASE WHEN t.cdr_id IS NOT NULL THEN strftime('%s', t.ring_at)
                 WHEN d.outcome NOT IN ('BUSY','FAILED') THEN strftime('%s', d.started_at) + 3 END) + shift AS ring,
               MIN(strftime('%s', d.ack_at)) + shift AS ack
        FROM x JOIN dial_attempt d USING (incident_id) LEFT JOIN trunk_call t USING (call_ref)
        WHERE strftime('%s', d.queued_at) + shift < CAST(strftime('%s', x.closed_at) AS INTEGER) GROUP BY x.incident_id)
  SELECT month_local, contacts, ring - strftime('%s', started_at), ack - strftime('%s', started_at)
  FROM x LEFT JOIN d USING (incident_id)""", PD, OD):
    replay.setdefault((month, n_contacts), []).append((ring_s is not None and ring_s <= 180, ack_s is not None and ack_s <= 600, ring_s))
share2 = two / theirs


def mixed(k, month=None):                    # weighted to the Harpers Ford mix of two- and three-contact farms
    tot = 0
    for n_contacts, w in ((2, share2), (3, 1 - share2)):
        v = [r[k] for (m, c_), rr in replay.items() if c_ == n_contacts and month in (None, m) for r in rr]
        tot += w * sum(v) / len(v)
    return 100 * tot


R = "replay of our alarms with their delays and contact counts"
quiet1, quiet2 = mixed(0), mixed(1)
add("B-1", "Harpers Ford on, day with no regional event", round(quiet1, 1), "%", "worked out", R)
add("B-2", "Harpers Ford on, day with no regional event", round(quiet2, 1), "%", "worked out", R)
bym = {m[0]: mixed(1, m[0]) for m in months}
add("B-2", "Harpers Ford on, months under 90% before any storm", sum(v < 90 for v in bym.values()), "months", "worked out", R)
for m, v in sorted(bym.items(), key=lambda x: x[1])[:3]:
    add("B-2", f"Harpers Ford on, {m}, no storm day", round(v, 1), "%", "worked out", R)
v3 = [r[1] for (m, c_), rr in replay.items() if c_ == 3 for r in rr]
v2 = [r[1] for (m, c_), rr in replay.items() if c_ == 2 for r in rr]
add("B-2", "Their delays, farms with three contacts", round(100 * sum(v3) / len(v3), 1), "%", "worked out", R)
add("B-2", "Their delays, farms with two contacts", round(100 * sum(v2) / len(v2), 1), "%", "worked out", R)
late3 = {m[0]: [r[1] for r in replay.get((m[0], 3), [])] for m in months}
add("B-2", "Their delays, three contacts, lowest month", round(min(100 * sum(v) / len(v) for v in late3.values()), 1), "%", "worked out", R)
add("B-1", "Their power delay plus our joining wait, before we can place a call", PD + setting("ingest.coalesce_s"), "seconds", "setting", "prospect_house, setting")

# --- B-3: what happened in our own regional events
add("B-3", "10% of active farms", math.ceil(0.10 * ours), "farms", "worked out", "farm")
for e in q("SELECT * FROM v_regional_event"):
    add("B-3", f"{e[0]}: farms that lost power", e[1], "farms", "measured", "v_regional_event")
    add("B-3", f"{e[0]}: farms in the worst 60 minutes", e[2], "farms", "measured", "v_regional_event")
    how = "measured" if e[0] >= "2026-03-24" else "worked out"
    add("B-3", f"{e[0]}: first ring within 3 minutes", e[4], "%", how, "v_regional_event")
    add("B-3", f"{e[0]}: person reached within 10 minutes", e[5], "%", "measured", "v_regional_event")
ev = q("SELECT * FROM v_regional_event WHERE event_date = '2026-08-27'")[0]
add("B-3", "2026-08-27: farm alarms that count", ev[3], "farm alarms", "measured", "v_regional_event")
add("B-3", "2026-08-27: farms whose first ring came after 3 minutes", ev[6], "farms", "measured", "v_regional_event")
add("B-3", "2026-08-27: longest wait for the first ring", ev[7], "seconds", "measured", "v_regional_event")
add("B-3", "2026-08-27: calls refused by the carrier", ev[8], "calls", "measured", "v_trunk_load")
aug = [r[0] for r in q("SELECT strftime('%s', started_at) + 0 FROM farm_alarm JOIN regional_event_alarm USING (incident_id) WHERE event_date = '2026-08-27' ORDER BY 1")]
add("B-3", "2026-08-27: farms down in the worst five minutes", max(sum(a <= x < a + 300 for x in aug) for a in aug), "farms", "measured", "farm_alarm")
lines_now = one("SELECT MAX(lines_in_use) FROM v_trunk_load")
add("B-3", "Most calls the trunk has ever carried at once", lines_now, "lines", "measured", "v_trunk_load")
add("B-3", "Calls refused while fewer than that were in use", one("SELECT COUNT(*) FROM v_trunk_load WHERE sip_code = 503 AND lines_in_use < ?", lines_now), "calls", "measured", "v_trunk_load")
max_calls_now = int(setting("dispatch.max_calls"))
add("B-3", "max_calls, the number the dispatcher thinks it has", max_calls_now, "calls", "setting", "setting")

# --- the September load test
lt = [(a, b) for a, b in q("SELECT strftime('%s', dial_at_local) + 0, strftime('%s', hangup_at_local) + 0 FROM loadtest_call")]
add("test", "Load test: average time a call held a line", round(st.mean(b - a for a, b in lt), 1), "seconds", "measured", "loadtest_call")
add("test", "Load test: most calls at once", max(sum(a <= t < b for a, b in lt) for t, _ in lt), "calls", "measured", "loadtest_call")
hold = q(f"""SELECT d.outcome, strftime('%s', t.end_at) - strftime('%s', t.invite_at) FROM dial_attempt d JOIN trunk_call t USING (call_ref)
             WHERE d.outcome <> 'FAILED' AND d.started_at >= '{MESSAGE_V4_FROM}'""")
add("test", "Real alarm calls since June 9: average time a call holds a line", round(st.mean(h for _, h in hold), 1), "seconds", "measured", "trunk_call")
add("test", "Real calls: average when nobody presses 1 (voicemail mostly)", round(st.mean(h for o, h in hold if o == "NO_ACK"), 1), "seconds", "measured", "trunk_call")
add("test", "Real alarms: first call answered and accepted", round(100 * one("SELECT AVG(outcome = 'ACK') FROM dial_attempt WHERE contact_no = 1 AND pass_no = 1 AND outcome <> 'FAILED'"), 1), "%", "measured", "dial_attempt")
add("test", "Load test: first call answered and accepted", 100 * one("SELECT COUNT(ack_at_local) FROM loadtest_call") // len(lt), "%", "measured", "loadtest_call")

# ---------------------------------------------------------------- the storm model
outcomes, shapes = {}, {}
for c_, p_, o, n in q("SELECT contact_no, pass_no, outcome, COUNT(*) FROM dial_attempt WHERE outcome <> 'FAILED' GROUP BY 1, 2, 3"):
    outcomes.setdefault((c_, p_), {})[o] = n
for o, a, b, h in q(f"""SELECT d.outcome, strftime('%s', t.ring_at) - strftime('%s', t.invite_at), strftime('%s', d.ack_at) - strftime('%s', t.invite_at),
       strftime('%s', t.end_at) - strftime('%s', t.invite_at) FROM dial_attempt d JOIN trunk_call t USING (call_ref)
       WHERE d.outcome <> 'FAILED' AND d.started_at >= '{MESSAGE_V4_FROM}' ORDER BY d.call_ref"""):
    shapes.setdefault(o, []).append((a, b, h))
calls = CallModel(outcomes, shapes)
cfg = dict(poll=int(setting("dispatch.poll_interval_s")), coalesce=setting("ingest.coalesce_s"),
           wait_next=setting("dispatch.next_contact_wait_s"), retry=setting("dispatch.setup_retry_s"),
           passes=int(setting("dispatch.passes")))
transit = {}                                 # seconds from the controller's alarm to the first message in
for link, t in q("""SELECT link, strftime('%s', first_received_at) - strftime('%s', started_at) - delay_s
                    FROM farm_alarm WHERE kind = 'POWER' AND NOT clock_was_dead ORDER BY incident_id"""):
    transit.setdefault(link, []).append(t)

contact = {}
for who, farm, phone in q("""SELECT 'W', farm_id, phone FROM (SELECT * FROM farm_contact ORDER BY farm_id, contact_no)
        UNION ALL SELECT customer, farm_no, phone FROM (SELECT * FROM prospect_contact ORDER BY customer, farm_no, contact_no)"""):
    contact.setdefault((who, farm), []).append(phone)
W = [dict(who="W", id=f, delay=d, link=l, phones=tuple(contact["W", f]), also_theirs=bool(x)) for f, d, l, x in q("""
        SELECT farm_id, MIN(power_delay_s), MIN(link), farm_id IN (SELECT our_farm_id FROM prospect_farm WHERE customer = ? AND our_farm_id IS NOT NULL)
        FROM house JOIN farm USING (farm_id) WHERE status = 'active' GROUP BY farm_id ORDER BY farm_id""", CUSTOMER)]
H = [dict(who="H", no=n, our_id=o, delay=d, link=l, complex=x, phones=tuple(contact[CUSTOMER, n])) for n, o, d, l, x in q(
        "SELECT farm_no, our_farm_id, power_delay_s, link, complex FROM v_prospect_farm WHERE customer = ? ORDER BY farm_no", CUSTOMER)]
OTHERS = [f for f in W if not f["also_theirs"]]


def storm(name, hf, others, lines, max_calls, runs=RUNS, share=DESIGN_SHARE, starts=None):
    """Average over many storms. Scores Harpers Ford farms if any are on, otherwise our own."""
    rows = []
    for seed in range(runs):
        rng = random.Random(f"{seed}")
        down = rng.sample(hf, round(share * len(hf))) + rng.sample(others, round(share * len(others)))
        rng.shuffle(down)
        inc = []
        for i, f in enumerate(down):
            t = rng.choice(starts) if starts else DESIGN_SECONDS * (i + rng.random()) / len(down)
            inc.append(dict(start=t, arrive=t + f["delay"] + rng.choice(transit[f["link"]]), phones=f["phones"]))
        ring, ack, refused, peak = run_event(inc, calls, cfg, lines, max_calls, rng)
        ix = [i for i, f in enumerate(down) if f["who"] == "H"] or range(len(down))
        rows.append((100 * sum(ring[i] is not None and ring[i] <= 180 for i in ix) / len(ix),
                     100 * sum(ack[i] is not None and ack[i] <= 600 for i in ix) / len(ix), refused, peak))
    b1, b2, ref, pk = zip(*rows)
    low = lambda v: sorted(v)[int(0.05 * len(v))]
    r = dict(b1=st.mean(b1), b2=st.mean(b2), b1low=low(b1), b2low=low(b2), p1=100 * st.mean(x >= 95 for x in b1),
             p2=100 * st.mean(x >= 90 for x in b2), refused=st.mean(ref), peak=max(pk), down=len(down))
    con.execute("INSERT OR REPLACE INTO sim_result VALUES (?,?,?,?,?,?,?,?,?,?,?,?,?,?,?,?)",
                (name, "Harpers Ford farms" if hf else "our farms", len(hf) + len(others), len(hf) or len(others), len(down),
                 lines, max_calls, runs, *(round(r[k], 1) for k in ("b1", "b2", "b1low", "b2low", "p1", "p2", "refused")), r["peak"]))
    print(f"  {name:<58} lines {lines:>3}  B-1 {r['b1']:5.1f}%  B-2 {r['b2']:5.1f}%  (low {r['b1low']:.1f} / {r['b2low']:.1f})")
    return r


S = "sim_result"
print("Storm model")
# 1. Is the model any good? Play back August 27 with the arrivals and the answers it really had.
inc, real = [], []
for i, s0, arr, ring_s in q("""SELECT incident_id, strftime('%s', started_at) + 0, strftime('%s', first_received_at) + 0, to_first_ring_s
        FROM farm_alarm WHERE date(started_at_local) = '2026-08-27' AND counts ORDER BY incident_id"""):
    script = [tuple(r) for r in q("""SELECT d.outcome, strftime('%s', t.ring_at) - strftime('%s', t.invite_at), strftime('%s', d.ack_at) - strftime('%s', t.invite_at),
              strftime('%s', t.end_at) - strftime('%s', t.invite_at) FROM dial_attempt d JOIN trunk_call t USING (call_ref)
              WHERE incident_id = ? AND outcome <> 'FAILED' ORDER BY d.started_at""", i)]
    if script:
        inc.append(dict(start=s0, arrive=arr, phones=("x",), script=script)); real.append(ring_s)
ring, ack, refused, _ = run_event(inc, calls, cfg, lines_now, max_calls_now, random.Random(0))
add("model", "August 27 played back: calls refused, model", refused, "calls", "modelled", "simulate.py")
add("model", "August 27 played back: farms first rung after 3 minutes, model", sum(r > 180 for r in ring), "farms", "modelled", "simulate.py")
add("model", "August 27, whole day: farms first rung after 3 minutes, real", sum(r > 180 for r in real), "farms", "measured", "farm_alarm")
print(f"  August 27 played back: {refused} refused, {sum(r > 180 for r in ring)} late; really {ev[8]} refused, {sum(r > 180 for r in real)} late")

# 2. The design event as we are, then with everyone on.
t0 = storm("design event, our farms, as we are", [], W, lines_now, max_calls_now)
t1 = storm("design event, all Harpers Ford on, as we are", H, OTHERS, lines_now, max_calls_now)
add("B-3", "Design event: farms that lose power, today", t0["down"], "farms", "worked out", "farm")
add("B-3", "Design event: farms that lose power, all Harpers Ford on", t1["down"], "farms", "worked out", P)
for k, what, r in (("today", "our farms", t0), ("all Harpers Ford on", "Harpers Ford farms", t1)):
    add("B-3", f"Design event, {k}: first ring within 3 minutes ({what})", round(r["b1"]), "%", "modelled", S)
    add("B-3", f"Design event, {k}: person reached within 10 minutes ({what})", round(r["b2"]), "%", "modelled", S)
few = storm("design event, 20 Harpers Ford farms on, as we are", H[::20], OTHERS, lines_now, max_calls_now)
add("B-3", "Design event, 20 of their farms on, as we are: first ring within 3 minutes", round(few["b1"]), "%", "modelled", S)

# August 27 again, same share of farms, same timing, everyone on.
first = aug[0]
again = storm("August 27 again, all Harpers Ford on, as we are", H, OTHERS, lines_now, max_calls_now, share=ev[1] / ours, starts=[a - first for a in aug])
add("B-3", "August 27 again with all Harpers Ford on: first ring within 3 minutes", round(again["b1"]), "%", "modelled", S)
add("B-3", "August 27 again with all Harpers Ford on: person reached within 10 minutes", round(again["b2"]), "%", "modelled", S)
quiet_aug = one("SELECT COUNT(*) FROM farm_alarm WHERE counts AND month_local = '2026-08' AND date(started_at_local) <> '2026-08-27'") * theirs / ours
storm_aug = theirs * ev[1] / ours
for line, k, qt in (("B-1", "b1", quiet1), ("B-2", "b2", quiet2)):
    add(line, "Harpers Ford on, a month like August 2026", round((quiet_aug * qt + storm_aug * again[k]) / (quiet_aug + storm_aug)), "%", "modelled", "replay + sim_result")

# 3. How many farms 24 lines can carry, our kind of farm, our delays.
fit = 0
for n in range(250, ours + 1, 25):
    r = storm(f"design event, {n} farms like ours, as we are", [], random.Random(7).sample(W, n), lines_now, max_calls_now, runs=200)
    if r["p1"] < 95 or r["p2"] < 95:
        break
    fit = n
add("B-3", "Farms like ours that 24 lines can carry through the design event", fit, "farms", "modelled", S)

# 4. What it would have to be. A set-up passes when at least 95 of 100 modelled storms pass.
backup = [dict(f, phones=(f["phones"][0], f"own backup {f['no']}", f["phones"][1])) for f in H]     # grower, own backup, duty phone


def lines_needed(label, hf, others, lo, hi):
    for n in range(lo, hi, 2):
        r = storm(f"{label}, {n} lines", hf, others, n, n)
        if r["p1"] >= 95 and (r["p2"] >= 95 or hf is H):
            return n, r


n_own, _ = lines_needed("design event, our farms", [], W, 26, 60)
n_all, r_all = lines_needed("design event, all on, own backups", backup, OTHERS, 52, 90)
need = n_all + DESK_PHONES
add("B-3", "Lines needed for alarm calls, our farms alone", n_own, "lines", "modelled", S)
add("B-3", "Lines needed for alarm calls, all Harpers Ford on", n_all, "lines", "modelled", S)
add("B-3", "Desk phones that share the trunk", DESK_PHONES, "lines", "count", "trunk_call (from_number)")
add("B-3", "Lines needed in all, our farms alone", n_own + DESK_PHONES, "lines", "modelled", S)
add("B-3", "Lines needed in all, all Harpers Ford on", need, "lines", "modelled", S)
as_listed = storm(f"design event, all on, their lists as sent, {n_all} lines", H, OTHERS, n_all, n_all)
plenty = storm("design event, all on, their lists as sent, 400 lines", H, OTHERS, 400, 400)
add("B-3", "Enough lines, their call lists as sent: first ring within 3 minutes", round(as_listed["b1"]), "%", "modelled", S)
add("B-3", "Enough lines, their call lists as sent: person reached within 10 minutes", round(as_listed["b2"]), "%", "modelled", S)
add("B-3", "400 lines, their call lists as sent: person reached within 10 minutes", round(plenty["b2"]), "%", "modelled", S)
add("B-3", "Enough lines, own backup second and duty phone third: first ring", round(r_all["b1"]), "%", "modelled", S)
add("B-3", "Enough lines, own backup second and duty phone third: person reached", round(r_all["b2"]), "%", "modelled", S)
more = [dict(f, no=f["no"] + 10000, phones=(f"new {f['no']}", f"new backup {f['no']}", f["phones"][2])) for f in random.Random(3).sample(backup, 100)]
n_more, _ = lines_needed("design event, all on and 100 more, own backups", backup + more, OTHERS, n_all, 100)
add("B-3", "Extra lines if Harpers Ford adds another 100 farms", n_more - n_all, "lines", "modelled", S)
down = {c: round(DESIGN_SHARE * n) for c, n in q("SELECT complex, COUNT(*) FROM prospect_farm WHERE customer = ? GROUP BY 1", CUSTOMER)}
for c, n in down.items():
    add("B-3", f"Design event: farms sharing the {c} duty phone", n, "farms", "worked out", "prospect_farm")

# 5. Wired farms only: no change to their check-ins needed.
wired, wired_b = [f for f in H if f["link"] == "wired"], [f for f in backup if f["link"] == "wired"]
OTH_W = [f for f in W if f["id"] not in {h["our_id"] for h in wired}]
add("take", "Farms on the service with the wired Harpers Ford farms on", len(OTH_W) + len(wired), "farms", "worked out", P)
n_w, r_w = lines_needed("design event, wired farms, own backups", wired_b, OTH_W, 30, 70)
add("take", "Lines needed for alarm calls, wired Harpers Ford farms on", n_w, "lines", "modelled", S)
add("take", "Lines needed in all, wired Harpers Ford farms on", n_w + DESK_PHONES, "lines", "modelled", S)
add("take", "Wired farms, own backups: first ring within 3 minutes", round(r_w["b1"]), "%", "modelled", S)
add("take", "Wired farms, own backups: person reached within 10 minutes", round(r_w["b2"]), "%", "modelled", S)
r_wl = storm("design event, all wired farms, their lists as sent", wired, OTH_W, 80, 80)
add("take", "All wired farms, their lists as sent: person reached within 10 minutes", round(r_wl["b2"]), "%", "modelled", S)
for n in range(10, len(wired) + 1, 10):      # spread over both duty phones, averaged over several picks
    runs = []
    for k in range(5):
        rng = random.Random(k)
        a = [f for f in wired if f["complex"] == "Robbins"]; b = [f for f in wired if f["complex"] != "Robbins"]
        runs.append(storm(f"design event, {n} wired farms, lists as sent, pick {k + 1}", rng.sample(a, n // 2) + rng.sample(b, n - n // 2), OTH_W, 80, 80, runs=200)["b2"])
    if st.mean(runs) < 90:
        break
    listed, listed_b2 = n, st.mean(runs)
add("take", "Wired farms we could carry with their lists as sent (averages 90%, no margin)", listed, "farms", "modelled", S)
add("take", "... person reached within 10 minutes at that number", round(listed_b2, 1), "%", "modelled", S)

# With few farms on, a month holds few alarms, and B-2 can miss by chance alone.
per_farm = st.mean(len(v2_) for v2_ in ([r for (m, _), rr in replay.items() if m == x[0] for r in rr] for x in months[1:-1])) / ours
p3 = sum(v3) / len(v3)
for n_farms in (len(wired), theirs):
    for span in (1, 3):
        n_al = round(per_farm * n_farms * span)
        allowed = math.floor(0.10 * n_al + 1e-9)
        miss_p = 1 - sum(math.comb(n_al, i) * (1 - p3) ** i * p3 ** (n_al - i) for i in range(allowed + 1))
        add("take", f"{n_farms} farms, {span} month(s) with no storm: farm alarms to expect", n_al, "farm alarms", "worked out", R)
        add("take", f"{n_farms} farms, {span} month(s): chance B-2 comes in under 90% by luck, three contacts", round(100 * miss_p), "%", "worked out", R)

# --- B-4
b4 = {l: (h, a, x) for l, h, a, x in q("SELECT * FROM v_b4_12_months")}
sent = sum(a + x for _, a, x in b4.values()); lost = sum(x for *_, x in b4.values())
V = "v_b4_12_months"
add("B-4", "Messages sent by our controllers, 12 months", sent, "messages", "measured", V)
add("B-4", "Messages lost, 12 months", lost, "messages", "measured", V)
add("B-4", "Lost per 1,000, all our houses", round(1000 * lost / sent, 2), "per 1,000", "measured", V)
rate, vol = {}, {}
for l, (h, a, x) in b4.items():
    rate[l], vol[l] = x / (a + x), (a + x) / h
    add("B-4", f"Messages sent, {l} houses", a + x, "messages", "measured", V)
    add("B-4", f"Messages lost, {l} houses", x, "messages", "measured", V)
    add("B-4", f"Lost per 1,000, {l} houses", round(1000 * rate[l], 1), "per 1,000", "measured", V)
hw = dict(q("SELECT link, COUNT(*) FROM prospect_house WHERE customer = ? GROUP BY 1", CUSTOMER))
ow = dict(q("""SELECT link, COUNT(*) FROM house JOIN farm USING (farm_id) WHERE status = 'active' AND farm_id NOT IN
               (SELECT our_farm_id FROM prospect_farm WHERE customer = ? AND our_farm_id IS NOT NULL) GROUP BY 1""", CUSTOMER))


def lost_per_1000(houses, r=rate):
    m = {l: houses.get(l, 0) * vol[l] for l in vol}
    return 1000 * sum(m[l] * r[l] for l in m) / sum(m.values())


everyone = {l: hw[l] + ow[l] for l in hw}
add("B-4", "Lost per 1,000 with all Harpers Ford on, whole service", round(lost_per_1000(everyone), 1), "per 1,000", "worked out", "rates by link x houses")
add("B-4", "Lost per 1,000, Harpers Ford houses alone", round(lost_per_1000(hw), 1), "per 1,000", "worked out", "rates by link x houses")
mc = everyone["cell"] * vol["cell"]; mw = everyone["wired"] * vol["wired"]
add("B-4", "Cellular loss that would bring the whole service to 1 in 1,000", round(1000 * ((mc + mw) / 1000 - mw * rate["wired"]) / mc, 1), "per 1,000", "worked out", "rates by link x houses")
add("B-4", "Cellular share of houses, today", round(100 * b4["cell"][0] / our_houses), "%", "count", "house")
add("B-4", "Cellular share of houses, all Harpers Ford on", round(100 * everyone["cell"] / sum(everyone.values())), "%", "worked out", "house, prospect_house")
k_, n_ = b4["cell"][2], b4["cell"][1] + b4["cell"][2]      # 95% range on a count this small (exact binomial)
at_most = lambda k, n, p: sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k + 1))


def solve(f, lo, hi):                        # f rises from below zero to above it
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < 0 else (lo, mid)
    return lo


low_end = solve(lambda p: 0.975 - at_most(k_ - 1, n_, p), 0, k_ / n_)
high_end = solve(lambda p: 0.025 - at_most(k_, n_, p), k_ / n_, 10 * k_ / n_)
for what, p in (("low", low_end), ("high", high_end)):
    add("B-4", f"Cellular loss, {what} end of the 95% range", round(1000 * p, 1), "per 1,000", "worked out", V)
    add("B-4", f"... whole service with all Harpers Ford on, at that {what} end", round(lost_per_1000(everyone, {**rate, "cell": p}), 1), "per 1,000", "worked out", V)
wired_on = {"wired": ow["wired"] + hw["wired"], "cell": ow["cell"]}
add("B-4", "Lost per 1,000 with only the wired Harpers Ford farms on", round(lost_per_1000(wired_on), 1), "per 1,000", "worked out", "rates by link x houses")
add("B-4", "Farm alarms that got no call because of a lost message", one("""SELECT COUNT(*) FROM v_message_lost l WHERE NOT EXISTS
     (SELECT 1 FROM farm_alarm f WHERE f.farm_id = l.farm_id AND f.started_at < l.seen_at AND f.closed_at > datetime(l.seen_at, '-10 minutes') AND f.calls > 0)"""), "farm alarms", "measured", "v_message_lost")
fl, lm = q("SELECT MIN(seen_at), SUM(lost) FROM v_message_lost")[0]
add("B-4", f"Messages lost since {fl[:10]} (the first one)", lm, "messages", "measured", "v_message_lost")
add("B-4", "Lost per 1,000 since March 24", round(1000 * lm / (lm + one("SELECT COUNT(*) FROM v_message WHERE received_at >= '2026-03-24 10:00:00'")), 1), "per 1,000", "measured", "v_message_lost")
add("B-4", "Rows in the alarm log that are resends, not new messages", one("SELECT SUM(is_resend) FROM alarm_message"), "rows", "count", "alarm_message")

# --- B-5
add("B-5", "Longest time to the call, our houses", round(one("SELECT MAX(longest_min) FROM v_b5_house WHERE who = 'ours'"), 1), "minutes", "worked out", "v_b5_house")
for l in ("wired", "cell"):
    add("B-5", f"Longest time to the call, Harpers Ford {l} houses", round(one("SELECT MAX(longest_min) FROM v_b5_house WHERE who = ? AND link = ?", CUSTOMER, l), 1), "minutes", "worked out", "v_b5_house")
miss, sweep, tick = q("SELECT * FROM v_b5_rule")[0]
cellhb = one("SELECT MAX(heartbeat_min) FROM prospect_house WHERE customer = ?", CUSTOMER)
add("B-5", "Shortest time to the call, Harpers Ford cellular houses", round((miss - 1) * cellhb + setting("ingest.coalesce_s") / 60, 1), "minutes", "worked out", "v_b5_rule")
add("B-5", "Longest check-in interval that meets 30 minutes, three missed", math.floor((30 - sweep - tick) / miss), "minutes", "worked out", "v_b5_rule")
add("B-5", "Longest check-in interval that meets 30 minutes, two missed", math.floor((30 - sweep - tick) / 2), "minutes", "worked out", "v_b5_rule")
add("B-5", "Time to the call at a 5-minute check-in", round(miss * 5 + sweep + tick, 1), "minutes", "worked out", "v_b5_rule")
add("B-5", "Calls in the record for a lost house", one("SELECT COUNT(*) FROM dial_attempt WHERE incident_id NOT IN (SELECT incident_id FROM farm_alarm)"), "calls", "measured", "dial_attempt")

# --- B-6
add("B-6", "Alarm log kept", int(setting("retention.alarm_log_days")), "days", "setting", "setting")
add("B-6", "Call records kept", int(setting("retention.dial_attempts_days")), "days", "setting", "setting")
add("B-6", "Days in 24 months", 731, "days", "worked out", "leap year included")
add("B-6", f"Oldest alarm on file: {one('SELECT MIN(received_at) FROM alarm_message')[:10]}", None, "", "measured", "alarm_message")
add("B-6", f"Oldest carrier record on file: {one('SELECT MIN(invite_at) FROM trunk_call')[:10]}", None, "", "measured", "trunk_call")

# ---------------------------------------------------------------- write out
put(con, "result", results)
con.commit()
con.execute("ANALYZE"); con.commit(); con.execute("VACUUM"); con.close()
with open(OUT / "memo_numbers.csv", "w", newline="") as fh:
    w = csv.writer(fh)
    w.writerow(["n", "line", "measure", "value", "unit", "basis", "source"])
    w.writerows(results)
print("\nNumbers")
for n, line, measure, value, unit, basis, _ in results:
    print(f"  {line:<6}{measure:<86}{'' if value is None else value:>8} {unit:<12} {basis}")
print(f"\nWrote {db} and {OUT / 'memo_numbers.csv'}")
