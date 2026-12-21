"""patch_dispatch.py - one-time repair of dispatch.db, for the night of March 22, 2026

    python patch_dispatch.py  C:\\BSL\\data\\dispatch.db              apply it
    python patch_dispatch.py  C:\\BSL\\data\\dispatch.db  --dry-run   show what it would do, change nothing

HOW_TO_RUN.txt has the steps and what to do if it goes wrong.

It backs the file up first, then does everything in one transaction. If any
check fails, nothing is changed. Running it a second time does nothing.

It works from whatever is in the file on the night, not from a list of job
numbers, so a few more days of bookings, notes and customer syncs are fine.
Standard library only. Views and triggers use nothing newer than SQLite 3.22,
because Dispatch Desk has to read them.
"""
import os
import sqlite3
import sys
from collections import Counter, defaultdict
from datetime import datetime

# ---------------------------------------------------------------------------
# Billing terms, from the signed schedules (billing binder, March 12, 2026)
# code: schedule no., on-site min, remote min, increment, premium %, late-billing days
TERMS = {
    "BSO": ("BSL-C-2025-02", 60, 30, 15, 25, 60),
    "CHP": ("BSL-C-2024-08", 60, 15, 15, 25, 90),
    "CWP": ("BSL-C-2025-08", 60, 30, 30, 0, None),
    "DVS": ("BSL-C-2025-09", 60, 30, 30, 0, 90),
    "HPT": ("BSL-C-2025-12", 60, 15, 15, 25, 90),
    "KFH": ("BSL-C-2025-03", 90, 30, 15, 25, None),
    "MTN": ("BSL-C-2024-05", 120, 15, 15, 50, None),
    "PPB": ("BSL-C-2025-01", 120, 30, 15, 50, 60),
    "SBH": ("BSL-C-2025-07", 120, 30, 15, 50, 60),
    "SCE": ("BSL-C-2024-06", 60, 15, 15, 25, 90),
    "TVL": ("BSL-C-2024-07", 60, 30, 6, 0, None),
    "UMH": ("BSL-C-2024-11", 60, 15, 15, 25, 90),
    "WRD": ("BSL-C-2024-10", 60, 15, 15, 25, None),
}
# Back-to-back visits: St. Brendan's Amendment No. 2
ENGAGE = {"SBH": (30, "2026-03-01")}

# Hourly rates: (from, to, {tier: (on-site, video, phone)}).  None = standard card
RATES = {
    None: [("2025-01-01", "2025-12-31", {"A": (64, 52, 44), "B": (72, 60, 48), "C": (88, 72, 60), "D": (100, 84, None)}),
           ("2026-01-01", None, {"A": (68, 56, 48), "B": (76, 64, 52), "C": (92, 76, 64), "D": (104, 88, None)})],
    "SBH": [("2025-07-01", "2026-06-30", {"A": (56, 44, 36), "B": (64, 52, 40), "C": (80, 64, 52), "D": (92, 76, None)})],
    "UMH": [("2024-11-01", "2025-10-31", {"A": (56, 44, 36), "B": (64, 52, 40), "C": (80, 64, 52), "D": (92, 76, None)}),
            ("2025-11-01", None, {"A": (60, 48, 40), "B": (68, 56, 44), "C": (84, 68, 56), "D": (96, 80, None)})],
    "DVS": [("2025-09-01", "2026-06-30", {"A": (56, 44, 36), "B": (60, 48, 40), "C": (76, 60, 52), "D": (88, 72, None)})],
    "KFH": [("2025-03-01", None, {"A": (60, 48, 40), "B": (68, 52, 44), "C": (80, 64, 56), "D": (92, 80, None)})],
    "PPB": [("2025-01-01", "2025-12-31", {"A": (60, 48, 40), "B": (68, 56, 44), "C": (84, 68, 56), "D": (96, 80, None)}),
            ("2026-01-01", "2026-12-31", {"A": (64, 52, 44), "B": (72, 60, 48), "C": (88, 72, 60), "D": (100, 84, None)})],
}

# Customer records as of March 17. Used only to put back a customer the old
# sync has deleted since then. Anyone put back this way comes back inactive.
MASTER = {
    "BSO": ("Burrstone Orthopedics", "1729 Burrstone Rd", "New Hartford", "NY", "13413", "payables@burrstoneortho.example", 30),
    "CHP": ("Cornhill Pediatrics", "1012 James St", "Utica", "NY", "13501", "billing@cornhillpeds.example", 30),
    "CWP": ("Canal Corridor Workforce Partners", "209 Elizabeth St", "Utica", "NY", "13501", "fiscal@canalcorridorwp.example", 45),
    "DVS": ("Deerfield Valley Central School District", "5902 Walker Rd, Business Office", "Deerfield", "NY", "13502", "businessoffice@deerfieldvalleycsd.example", 30),
    "HPT": ("Harbor Point Physical Therapy", "18 Wurz Ave", "Utica", "NY", "13502", "admin@harborpointpt.example", 30),
    "KFH": ("Kernan Family Health", "88 Kernan Ave", "Utica", "NY", "13502", "billing@kernanfamily.example", 30),
    "MTN": ("Mohawk Terrace Nursing & Rehabilitation", "2250 Burrstone Rd", "New Hartford", "NY", "13413", "ap@mohawkterrace.example", 45),
    "PPB": ("Proctor Park Behavioral Health", "640 Culver Ave, Suite 2", "Utica", "NY", "13501", "ap@proctorparkbh.example", 30),
    "SBH": ("St. Brendan's Hospital", "1400 Champlin Hill Rd, Accounts Payable, Bldg C", "Utica", "NY", "13502", "ap-invoices@stbrendanshospital.example", 45),
    "SCE": ("Sauquoit Creek Eye Associates", "33 Oneida St", "Sauquoit", "NY", "13456", "office@sauquoitcreekeye.example", 30),
    "TVL": ("Tri-Valley Legal Assistance", "120 Bleecker St, Ste 300", "Utica", "NY", "13501", "accounts@trivalleylegal.example", 30),
    "UMH": ("Upper Mohawk Community Health", "211 Catherine St", "Utica", "NY", "13501", "invoices@uppermohawkhealth.example", 30),
    "WRD": ("Whitesboro Road Dental Group", "471 Whitesboro Rd", "Utica", "NY", "13502", "manager@whitesbororoaddental.example", 30),
}
# Customer numbers the sync threw away before March 17 (from sync_customers.log)
OLD_IDS = {1: "SBH", 2: "UMH", 3: "DVS", 4: "KFH", 9: "PPB", 16: "SBH"}

# ---------------------------------------------------------------------------
NEW_COLUMNS = [
    # all at the right-hand end, where Desk ignores them
    ("customers", "schedule_no", "TEXT"),          # signed schedule; blank = terms not keyed in yet
    ("customers", "engage_gap_min", "INTEGER"),    # back-to-back visits: longest gap. blank = not offered
    ("customers", "engage_from", "TEXT"),          # ... for dates of service on and after this
    ("invoice_lines", "due_amount", "REAL"),       # what this line should have been. blank = it is right
    ("invoice_lines", "due_reason", "TEXT"),       # printed on the correction
    ("invoice_lines", "corrects_line_id", "INTEGER"),  # this line is a correction to that one
]

# A line that really bills its job: not a correction, and not a line that
# should never have existed (due_amount 0).
BILLS = "l.corrects_line_id IS NULL AND (l.due_amount IS NULL OR l.due_amount <> 0)"

SAME_INTERP = """x.interpreter = j.interpreter AND x.customer_id = j.customer_id AND x.site = j.site
           AND x.mode = 'ONS' AND x.status = 'COMP' AND x.start_ts >= date(j.start_ts)"""

VIEWS = [("v_job_time", """
CREATE VIEW v_job_time AS
-- One row per finished job: real elapsed minutes, and the first job of the
-- back-to-back engagement it belongs to (itself, when it stands alone).
-- Times are wall-clock, so a job running through a clock change is an hour
-- shorter (2nd Sunday of March) or longer (1st Sunday of November) than it looks.
SELECT j.job_id, j.customer_id,
       (strftime('%s', j.end_ts) - strftime('%s', j.start_ts)) / 60
       - CASE WHEN j.start_ts <  date(strftime('%Y', j.end_ts) || '-03-08', 'weekday 0') || ' 02:00'
               AND j.end_ts   >= date(strftime('%Y', j.end_ts) || '-03-08', 'weekday 0') || ' 03:00'
              THEN 60 ELSE 0 END
       + CASE WHEN j.start_ts <  date(strftime('%Y', j.end_ts) || '-11-01', 'weekday 0') || ' 02:00'
               AND j.end_ts   >= date(strftime('%Y', j.end_ts) || '-11-01', 'weekday 0') || ' 02:00'
              THEN 60 ELSE 0 END AS mins,
       CASE WHEN c.engage_gap_min IS NOT NULL AND j.mode = 'ONS' AND j.status = 'COMP'
                 AND date(j.start_ts) >= c.engage_from
            THEN COALESCE((
              SELECT h.job_id FROM jobs h
               WHERE """ + SAME_INTERP.replace("x.", "h.") + """
                 AND (h.start_ts, h.job_id) <= (j.start_ts, j.job_id)
                 AND NOT EXISTS (
                   SELECT 1 FROM jobs g
                    WHERE """ + SAME_INTERP.replace("x.", "g.") + """
                      AND (g.start_ts, g.job_id) < (h.start_ts, h.job_id)
                      AND g.end_ts >= strftime('%Y-%m-%d %H:%M', h.start_ts, '-' || c.engage_gap_min || ' minutes'))
               ORDER BY h.start_ts DESC, h.job_id DESC LIMIT 1), j.job_id)
            ELSE j.job_id END AS engage_id
FROM jobs j
JOIN customers c ON c.customer_id = j.customer_id
WHERE j.status IN ('COMP','LCX')
"""), ("v_job_billable", """
CREATE VIEW v_job_billable AS
-- First ten columns are what Desk's Preview expects, in its order.
-- In an engagement the first job carries the whole price; the rest show 0.
SELECT p.job_id, p.customer_id, p.cust_code, p.start_ts, p.mode, p.status,
       p.mins, p.bill_min, p.hourly, p.prem_pct,
       ROUND(p.bill_min * p.hourly * (100 + p.prem_pct) / 6000.0, 2) AS amount,
       p.engage_id, p.engage_jobs, p.engage_mins
FROM (
  SELECT q.*,
         CASE WHEN q.engage_jobs IS NULL THEN 0
              WHEN q.status = 'LCX' THEN q.min_min
              ELSE MAX(q.min_min,
                       (q.engage_mins + q.increment_min - 1) / q.increment_min * q.increment_min)
              END AS bill_min,
         -- own rates if the customer has any, otherwise the standard card.
         -- own rates that do not cover the date give no price, not the card price.
         CASE WHEN EXISTS (SELECT 1 FROM rates r WHERE r.customer_id = q.customer_id)
              THEN (SELECT r.hourly FROM rates r
                     WHERE r.customer_id = q.customer_id AND r.tier = q.tier AND r.mode = q.mode
                       AND date(q.start_ts) BETWEEN r.effective_from AND COALESCE(r.effective_to, '9999-12-31')
                     ORDER BY r.effective_from DESC LIMIT 1)
              ELSE (SELECT r.hourly FROM rates r
                     WHERE r.customer_id IS NULL AND r.tier = q.tier AND r.mode = q.mode
                       AND date(q.start_ts) BETWEEN r.effective_from AND COALESCE(r.effective_to, '9999-12-31')
                     ORDER BY r.effective_from DESC LIMIT 1)
              END AS hourly
  FROM (
    SELECT j.job_id, j.customer_id, c.cust_code, j.start_ts, j.mode, j.status, l.tier,
           c.increment_min, t.mins * 1.0 AS mins, t.engage_id,
           e.mins AS engage_mins, e.n AS engage_jobs,
           CASE WHEN j.mode = 'ONS' THEN c.min_onsite ELSE c.min_remote END AS min_min,
           CASE WHEN time(f.start_ts) < '07:00:00' OR time(f.start_ts) >= '18:00:00'
                  OR strftime('%w', f.start_ts) IN ('0','6')
                  OR date(f.start_ts) IN (SELECT hol_date FROM holidays)
                THEN c.premium_pct ELSE 0 END AS prem_pct
    FROM v_job_time t
    JOIN jobs j           ON j.job_id = t.job_id
    JOIN jobs f           ON f.job_id = t.engage_id      -- first job sets the rate and premium
    JOIN customers c      ON c.customer_id = j.customer_id
    LEFT JOIN languages l ON l.language = f.language
    LEFT JOIN (SELECT engage_id, SUM(mins) AS mins, COUNT(*) AS n
                 FROM v_job_time GROUP BY engage_id) e ON e.engage_id = t.job_id
  ) q
) p
"""), ("v_unbilled", """
CREATE VIEW v_unbilled AS
-- bill_by: last day the customer's schedule lets us bill it (blank = no limit)
SELECT j.job_id, j.customer_id, j.site, j.start_ts, j.end_ts, j.language, j.mode, j.status,
       date(j.start_ts, '+' || c.late_bill_days || ' days') AS bill_by
FROM jobs j
LEFT JOIN customers c ON c.customer_id = j.customer_id
WHERE j.status IN ('COMP','LCX')
  AND NOT EXISTS (SELECT 1 FROM invoice_lines l WHERE l.job_id = j.job_id AND """ + BILLS + """)
ORDER BY j.start_ts
"""), ("v_ar_open", """
CREATE VIEW v_ar_open AS
-- Lines and payments are each added up on their own before they meet.
-- Credits still to be used show as a negative balance.
SELECT i.invoice_id, i.invoice_no, c.name, i.invoice_date,
       ROUND(COALESCE(l.amt, 0), 2)                        AS billed,
       ROUND(COALESCE(p.amt, 0), 2)                        AS paid,
       ROUND(COALESCE(l.amt, 0) - COALESCE(p.amt, 0), 2)   AS balance
FROM invoices i
JOIN customers c ON c.customer_id = i.customer_id
LEFT JOIN (SELECT invoice_id, SUM(amount) AS amt FROM invoice_lines GROUP BY invoice_id) l ON l.invoice_id = i.invoice_id
LEFT JOIN (SELECT invoice_id, SUM(amount) AS amt FROM payments GROUP BY invoice_id) p      ON p.invoice_id = i.invoice_id
WHERE ABS(COALESCE(l.amt, 0) - COALESCE(p.amt, 0)) > 0.005
ORDER BY c.name, i.invoice_date
""")]

LOCKED = "customer_id start_ts end_ts interpreter language mode site status".split()
CHANGED = " OR ".join("%s.{0} IS NOT NEW.{0}".format(c) for c in LOCKED)
LOCK_MSG = "This job is already on an invoice. The note can be changed, but not the times, customer, interpreter, language, type, site or status."

TRIGGERS = [("trg_jobs_locked", """
CREATE TRIGGER trg_jobs_locked BEFORE UPDATE ON jobs
WHEN OLD.invoice_id IS NOT NULL
 AND (OLD.job_id IS NOT NEW.job_id OR OLD.invoice_id IS NOT NEW.invoice_id OR """ + CHANGED.replace("%s", "OLD") + """)
BEGIN
  SELECT RAISE(ABORT, '""" + LOCK_MSG + """');
END"""), ("trg_jobs_locked_desk", """
CREATE TRIGGER trg_jobs_locked_desk BEFORE INSERT ON jobs
-- Desk saves an edit as INSERT OR REPLACE, which an UPDATE trigger never sees
WHEN EXISTS (SELECT 1 FROM jobs o WHERE o.job_id = NEW.job_id AND o.invoice_id IS NOT NULL
              AND (""" + CHANGED.replace("%s", "o") + """))
BEGIN
  SELECT RAISE(ABORT, '""" + LOCK_MSG + """');
END"""), ("trg_jobs_keep_invoice", """
CREATE TRIGGER trg_jobs_keep_invoice AFTER INSERT ON jobs
-- ... and leaves invoice_id out of the save, so put it back
WHEN NEW.invoice_id IS NULL
BEGIN
  UPDATE jobs SET invoice_id = (SELECT l.invoice_id FROM invoice_lines l
                                 WHERE l.job_id = NEW.job_id AND """ + BILLS + """
                                 ORDER BY l.line_id LIMIT 1)
   WHERE job_id = NEW.job_id
     AND EXISTS (SELECT 1 FROM invoice_lines l WHERE l.job_id = NEW.job_id AND """ + BILLS + """);
END"""), ("trg_lines_once", """
CREATE TRIGGER trg_lines_once BEFORE INSERT ON invoice_lines
WHEN NEW.job_id IS NOT NULL AND NEW.corrects_line_id IS NULL
 AND EXISTS (SELECT 1 FROM invoice_lines l WHERE l.job_id = NEW.job_id AND """ + BILLS + """)
BEGIN
  SELECT RAISE(ABORT, 'This job is already on an invoice.');
END"""), ("trg_customers_no_replace", """
CREATE TRIGGER trg_customers_no_replace BEFORE INSERT ON customers
WHEN EXISTS (SELECT 1 FROM customers c WHERE c.cust_code = NEW.cust_code OR c.customer_id = NEW.customer_id)
BEGIN
  SELECT RAISE(ABORT, 'This customer already exists. Update the row; replacing it loses its jobs, rates and terms.');
END"""), ("trg_customers_no_delete", """
CREATE TRIGGER trg_customers_no_delete BEFORE DELETE ON customers
WHEN EXISTS (SELECT 1 FROM jobs     WHERE customer_id = OLD.customer_id)
  OR EXISTS (SELECT 1 FROM invoices WHERE customer_id = OLD.customer_id)
  OR EXISTS (SELECT 1 FROM rates    WHERE customer_id = OLD.customer_id)
BEGIN
  SELECT RAISE(ABORT, 'This customer has jobs, invoices or rates. Set active to 0 instead of deleting.');
END""")]

INDEXES = [
    "CREATE INDEX IF NOT EXISTS ix_lines_job    ON invoice_lines(job_id)",
    "CREATE INDEX IF NOT EXISTS ix_lines_inv    ON invoice_lines(invoice_id)",
    "CREATE INDEX IF NOT EXISTS ix_pay_inv      ON payments(invoice_id)",
    "CREATE INDEX IF NOT EXISTS ix_jobs_interp  ON jobs(interpreter, start_ts)",
]


class Stop(Exception):
    pass


def say(s=""):
    print(s)


def columns(db, table):
    return [r[1] for r in db.execute("PRAGMA table_info(%s)" % table)]


def money_already_sent(db):
    """Everything customers have been sent or have paid. Must not change."""
    return (db.execute("SELECT invoice_id, invoice_no, bill_to_name, period_from, period_to, invoice_date, total "
                       "FROM invoices ORDER BY 1").fetchall(),
            db.execute("SELECT line_id, invoice_id, job_id, descr, minutes, rate, amount FROM invoice_lines ORDER BY 1").fetchall(),
            db.execute("SELECT * FROM payments ORDER BY 1").fetchall())


def job_facts(db):
    """What Desk typed about every job. Must not change."""
    return db.execute("SELECT job_id, site, dept, interpreter, language, mode, start_ts, end_ts, status, patient_ref, "
                      "note, created_at, updated_at FROM jobs ORDER BY 1").fetchall()


# --- customers --------------------------------------------------------------
def fix_customers(db):
    say("Customers")
    # A job's site code starts with its customer's code. That never got lost.
    site_ids = defaultdict(Counter)
    id_sites = defaultdict(Counter)
    for cid, pre, n in db.execute("SELECT customer_id, substr(site, 1, 3), COUNT(*) FROM jobs GROUP BY 1, 2"):
        site_ids[pre][cid] += n
        id_sites[cid][pre] += n
    live = {r[0]: r[1] for r in db.execute("SELECT cust_code, customer_id FROM customers")}

    for code, m in sorted(MASTER.items()):
        if code in live:
            continue
        taken = set(live.values())
        free = [cid for cid, _ in site_ids[code].most_common() if cid not in taken]
        cid = free[0] if free else db.execute("SELECT MAX(customer_id) + 1 FROM customers").fetchone()[0]
        db.execute("INSERT INTO customers (customer_id, cust_code, name, bill_addr, city, state, zip, ap_email, "
                   "terms_days, active) VALUES (?,?,?,?,?,?,?,?,?,0)", (cid, code) + m)
        live[code] = cid
        say("  %s  put back as inactive, number %d (the sync had deleted it)" % (code, cid))

    names = "min_onsite min_remote increment_min premium_pct late_bill_days".split()
    for code, t in sorted(TERMS.items()):
        was = db.execute("SELECT %s FROM customers WHERE cust_code = ?" % ", ".join(names), (code,)).fetchone()
        diff = ["%s %s -> %s" % (n, a, b) for n, a, b in zip(names, was, t[1:]) if a != b]
        if diff:
            say("  %s  terms set from the signed schedule: %s" % (code, ", ".join(diff).replace("None", "no limit")))
        db.execute("UPDATE customers SET schedule_no=?, min_onsite=?, min_remote=?, increment_min=?, premium_pct=?, "
                   "late_bill_days=? WHERE cust_code=?", t + (code,))
    for code, (gap, since) in ENGAGE.items():
        db.execute("UPDATE customers SET engage_gap_min=?, engage_from=? WHERE cust_code=?", (gap, since, code))

    # which customer did each thrown-away number belong to?
    ids = set(live.values())
    old = {}
    for cid, c in id_sites.items():
        if cid not in ids and c.most_common(1)[0][0] in live:
            old[cid] = c.most_common(1)[0][0]
    for cid, code in OLD_IDS.items():
        if cid not in ids:
            old.setdefault(cid, code)
    for (code,) in db.execute("SELECT cust_code FROM customers WHERE schedule_no IS NULL ORDER BY 1"):
        say("  %s  is new and has no signed schedule keyed in. The invoice run will hold it until it does." % code)
    return live, old


def rekey(db, live, old):
    moved = Counter()
    for job, cid, site in db.execute("SELECT job_id, customer_id, COALESCE(site, '') FROM jobs").fetchall():
        code = site[:3] if site[:3] in live else old.get(cid)
        if code is None:
            if cid in live.values():
                continue
            raise Stop("job %s (site %r, customer number %s) does not belong to any customer I know" % (job, site, cid))
        if live[code] != cid:
            db.execute("UPDATE jobs SET customer_id = ? WHERE job_id = ?", (live[code], job))
            moved[code] += 1
    say("Jobs reattached to their customer: %s" % (", ".join("%s %d" % x for x in sorted(moved.items())) or "none"))

    by_name = {m[0]: code for code, m in MASTER.items()}
    for code, name in db.execute("SELECT cust_code, name FROM customers"):
        by_name.setdefault(name, code)
    moved = Counter()
    for inv, no, cid, name in db.execute("SELECT invoice_id, invoice_no, customer_id, bill_to_name FROM invoices").fetchall():
        code = by_name.get(name) or old.get(cid)
        if code is None:
            if cid in live.values():
                continue
            raise Stop("invoice %s (%s) does not belong to any customer I know" % (no, name))
        if live[code] != cid:
            db.execute("UPDATE invoices SET customer_id = ? WHERE invoice_id = ?", (live[code], inv))
            moved[code] += 1
    say("Invoices reattached to the customer they were sent to: %s" % (", ".join("%s %d" % x for x in sorted(moved.items())) or "none"))


def fix_rates(db, live, old):
    for rid, cid in db.execute("SELECT rate_id, customer_id FROM rates WHERE customer_id IS NOT NULL").fetchall():
        if cid in live.values():
            continue
        if cid not in old:
            raise Stop("rate %s is for customer number %s, which I cannot place" % (rid, cid))
        db.execute("UPDATE rates SET customer_id = ? WHERE rate_id = ?", (live[old[cid]], rid))
    n = Counter()
    for code, periods in RATES.items():
        cid = live[code] if code else None
        for d_from, d_to, card in periods:
            for tier, three in card.items():
                for mode, hourly in zip(("ONS", "VRI", "OPI"), three):
                    if hourly is None:
                        continue
                    have = db.execute("SELECT rate_id, hourly, effective_to FROM rates WHERE customer_id IS ? AND tier = ? "
                                      "AND mode = ? AND effective_from = ? ORDER BY rate_id", (cid, tier, mode, d_from)).fetchall()
                    if not have:
                        db.execute("INSERT INTO rates (customer_id, tier, mode, hourly, effective_from, effective_to) "
                                   "VALUES (?,?,?,?,?,?)", (cid, tier, mode, hourly, d_from, d_to))
                        n["added"] += 1
                        continue
                    for extra in have[1:]:
                        db.execute("DELETE FROM rates WHERE rate_id = ?", (extra[0],))
                        n["duplicates removed"] += 1
                    if have[0][1:] != (hourly, d_to):
                        db.execute("UPDATE rates SET hourly = ?, effective_to = ? WHERE rate_id = ?", (hourly, d_to, have[0][0]))
                        n["corrected"] += 1
    say("Rates reattached and checked against the signed schedules%s" % (": " + str(dict(n)) if n else ", all agree"))


# --- what was billed against what should have been ----------------------------
def mark_lines(db):
    """Write the right amount next to every invoice line that was wrong.
    The line itself is left alone. run_invoices.py bills the difference."""
    right = {r[0]: r[1:] for r in db.execute("SELECT job_id, amount, bill_min, hourly, prem_pct FROM v_job_billable")}
    job = {r[0]: r[1:] for r in db.execute("SELECT job_id, customer_id, status FROM jobs")}
    lines = defaultdict(list)
    for r in db.execute("SELECT l.job_id, l.line_id, l.amount, l.minutes, l.rate, i.customer_id, i.invoice_no, l.invoice_id "
                        "FROM invoice_lines l JOIN invoices i ON i.invoice_id = l.invoice_id "
                        "WHERE l.job_id IS NOT NULL ORDER BY l.line_id"):
        lines[r[0]].append(r[1:])
    n, tot = Counter(), Counter()

    def mark(line, due, why, kind):
        db.execute("UPDATE invoice_lines SET due_amount = ?, due_reason = ? WHERE line_id = ?", (due, why, line[0]))
        n[kind] += 1
        tot[kind] += due - line[1]

    for j, ls in sorted(lines.items()):
        if j not in job:
            say("  look at job %s: it is on %s but is no longer in the database" % (j, ls[0][5]))
            continue
        cid, status = job[j]
        mine = [l for l in ls if l[4] == cid]
        for l in ls:
            if l[4] != cid:
                mark(l, 0, "not your appointment, billed to you in error", "billed to the wrong customer")
        for l in mine[1:]:
            mark(l, 0, "already billed on %s" % mine[0][5], "billed more than once")
        if mine:
            line = mine[0]
            if status not in ("COMP", "LCX"):
                mark(line, 0, "appointment was cancelled, not billable", "cancelled after billing")
            elif right[j][0] is None:
                say("  look at job %s: no rate on file, cannot check it" % j)
            elif abs(right[j][0] - line[1]) > 0.005:
                amount, mins, hourly, prem = right[j]
                was = round(line[1] / (line[2] * line[3] / 60.0) * 100 - 100) if line[2] and line[3] else 0
                why = []
                if mins != line[2]:
                    why.append("%d min billed, %d due" % (line[2] or 0, mins))
                if hourly != line[3]:
                    why.append("$%.2f an hour billed, $%.2f due" % (line[3] or 0, hourly))
                if prem != was:
                    why.append("after-hours premium %d%% billed, %d%% due" % (was, prem))
                mark(line, amount, "; ".join(why) or "price corrected",
                     "billed too little" if amount > line[1] else "billed too much")
        db.execute("UPDATE jobs SET invoice_id = (SELECT l.invoice_id FROM invoice_lines l WHERE l.job_id = jobs.job_id AND "
                   + BILLS + " ORDER BY l.line_id LIMIT 1) WHERE job_id = ?", (j,))
    say("Past invoice lines that were wrong (the invoices themselves are not touched)")
    for k in sorted(n):
        say("  %-30s %4d lines  %10.2f" % (k, n[k], tot[k]))
    db.execute("UPDATE jobs SET invoice_id = NULL WHERE invoice_id IS NOT NULL AND job_id NOT IN "
               "(SELECT job_id FROM invoice_lines WHERE job_id IS NOT NULL)")
    say("Finished jobs not on any invoice yet: %d" % db.execute("SELECT COUNT(*) FROM v_unbilled").fetchone()[0])


# --- checks before it is made permanent ---------------------------------------
def check(db, sent, facts):
    def none(what, sql):
        rows = db.execute(sql).fetchall()
        if rows:
            raise Stop("check failed: %s, e.g. %s" % (what, rows[:5]))
    if money_already_sent(db) != sent:
        raise Stop("check failed: an invoice, line or payment already sent would have changed")
    if job_facts(db) != facts:
        raise Stop("check failed: a job's details would have changed")
    none("rows pointing at nothing", "PRAGMA foreign_key_check")
    none("invoice without a customer", "SELECT invoice_no FROM invoices WHERE customer_id NOT IN (SELECT customer_id FROM customers)")
    none("job under the wrong customer", "SELECT j.job_id FROM jobs j JOIN customers c ON c.cust_code = substr(j.site, 1, 3) "
                                         "WHERE c.customer_id <> j.customer_id")
    none("job billed twice", "SELECT l.job_id FROM invoice_lines l WHERE l.job_id IS NOT NULL AND " + BILLS
         + " GROUP BY 1 HAVING COUNT(*) > 1")
    for v, _ in VIEWS:
        db.execute("SELECT * FROM %s" % v).fetchall()
    n = db.execute("SELECT COUNT(*) FROM jobs WHERE status IN ('COMP','LCX')").fetchone()[0]
    if n != db.execute("SELECT COUNT(*) FROM v_job_billable").fetchone()[0]:
        raise Stop("check failed: Preview does not show every finished job")
    if db.execute("PRAGMA integrity_check").fetchone()[0] != "ok":
        raise Stop("check failed: SQLite integrity check")
    for r in db.execute("SELECT job_id, start_ts FROM v_job_billable WHERE amount IS NULL"):
        say("  look at job %s on %s: there is no rate for it" % r)


def patch(path, dry_run=False):
    if not os.path.isfile(path):
        raise Stop("there is no file at %s" % path)
    db = sqlite3.connect(path, isolation_level=None, timeout=5)
    try:
        tables = {r[0] for r in db.execute("SELECT name FROM sqlite_master WHERE type = 'table'")}
        if not {"customers", "jobs", "invoices", "invoice_lines", "payments", "rates", "holidays", "languages"} <= tables:
            raise Stop("%s is not the dispatch database" % path)
        if "due_amount" in columns(db, "invoice_lines"):
            say("This database already has the patch. Nothing to do.")
            return
        if not dry_run:
            backup = "%s.before-patch-%s" % (path, datetime.now().strftime("%Y%m%d-%H%M%S"))
            b = sqlite3.connect(backup)
            db.backup(b)
            ok = b.execute("PRAGMA integrity_check").fetchone()[0]
            b.close()
            if ok != "ok":
                raise Stop("the backup copy did not come out clean")
            say("Backup: %s\n" % backup)
        db.execute("PRAGMA foreign_keys = OFF")
        db.execute("BEGIN EXCLUSIVE")
        try:
            sent, facts = money_already_sent(db), job_facts(db)
            db.execute("DROP TRIGGER IF EXISTS trg_jobs_locked")
            for v, _ in VIEWS:
                db.execute("DROP VIEW IF EXISTS %s" % v)
            for table, col, typ in NEW_COLUMNS:
                db.execute("ALTER TABLE %s ADD COLUMN %s %s" % (table, col, typ))
            live, old = fix_customers(db)
            rekey(db, live, old)
            fix_rates(db, live, old)
            for sql in INDEXES + [v[1].strip() for v in VIEWS]:
                db.execute(sql)
            mark_lines(db)
            for _, sql in TRIGGERS:
                db.execute(sql.strip())
            check(db, sent, facts)
        except BaseException:
            db.execute("ROLLBACK")
            raise
        if dry_run:
            db.execute("ROLLBACK")
            say("\nDRY RUN. All checks passed. Nothing was changed.")
        else:
            db.execute("COMMIT")
            say("\nDONE. All checks passed. The patch is in.")
    finally:
        db.close()


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--dry-run"]
    if len(args) != 1:
        sys.exit(__doc__)
    try:
        patch(args[0], "--dry-run" in sys.argv)
    except (Stop, sqlite3.Error) as e:
        sys.exit("\nSTOPPED, nothing was changed: %s" % e)
