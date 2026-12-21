r"""test_dispatch.py - tests for the dispatch database, the patch and both scripts

    python test_dispatch.py  C:\BSL\data\dispatch.db

Keep it in the same folder as run_invoices.py, sync_customers.py and
patch_dispatch.py. It never writes to the file you name: everything is done on
copies in a temporary folder. Standard library only.

Given a database that HAS the patch, it checks the data in it, then tries out
Desk's saves, the nightly sync and the invoice run on made-up customers.

Given a database that does NOT have the patch yet, it first rehearses the patch
on two copies, one as it is and one put through a rough few days (the old sync,
note edits, late timesheets). With --as-is it skips the patch, so you can see
what fails without it.

Each line is PASS or FAIL. The exit code is the number of failures.
"""
import contextlib
import io
import os
import shutil
import sqlite3
import sys
import tempfile
from datetime import date, datetime, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import run_invoices
import sync_customers

# Signed schedules: number, on-site min, remote min, increment, premium %, late-billing days.
# WHEN A SCHEDULE IS RENEWED, CHANGE IT HERE TOO.
SIGNED = {
    "BSO": ("BSL-C-2025-02", 60, 30, 15, 25, 60), "CHP": ("BSL-C-2024-08", 60, 15, 15, 25, 90),
    "CWP": ("BSL-C-2025-08", 60, 30, 30, 0, None), "DVS": ("BSL-C-2025-09", 60, 30, 30, 0, 90),
    "HPT": ("BSL-C-2025-12", 60, 15, 15, 25, 90), "KFH": ("BSL-C-2025-03", 90, 30, 15, 25, None),
    "MTN": ("BSL-C-2024-05", 120, 15, 15, 50, None), "PPB": ("BSL-C-2025-01", 120, 30, 15, 50, 60),
    "SBH": ("BSL-C-2025-07", 120, 30, 15, 50, 60), "SCE": ("BSL-C-2024-06", 60, 15, 15, 25, 90),
    "TVL": ("BSL-C-2024-07", 60, 30, 6, 0, None), "UMH": ("BSL-C-2024-11", 60, 15, 15, 25, 90),
    "WRD": ("BSL-C-2024-10", 60, 15, 15, 25, None),
}
failures = []


def check(name, ok, detail=""):
    print("%s  %s%s" % ("PASS" if ok else "FAIL", name, "" if ok else "   <-- %s" % str(detail)[:300]))
    if not ok:
        failures.append(name)


def same(name, got, want):
    check(name, got == want, "got %r, wanted %r" % (got, want))


def rows(db, sql, args=()):
    return db.execute(sql, args).fetchall()


def one(db, sql, args=()):
    r = db.execute(sql, args).fetchone()
    return r[0] if r else None


def quietly(f, *a):
    with contextlib.redirect_stdout(io.StringIO()) as out:
        f(*a)
    return out.getvalue()


# ---------------------------------------------------------------------------
# A second opinion on every price, worked out here and not by the database
def to_dt(s):
    return datetime.strptime(s, "%Y-%m-%d %H:%M")


def nth_sunday(year, month, n):
    d = datetime(year, month, 1)
    return d + timedelta(days=(6 - d.weekday()) % 7 + 7 * (n - 1), hours=2)


def minutes(start, end):
    a, b = to_dt(start), to_dt(end)
    m = int((b - a).total_seconds() // 60)
    spring, fall = nth_sunday(b.year, 3, 2), nth_sunday(b.year, 11, 1)
    if a < spring and b >= spring + timedelta(hours=1):
        m -= 60
    if a < fall and b >= fall:
        m += 60
    return m


def second_opinion(db):
    """{job: price}, plus {job: first job of its engagement}"""
    cust = {r[0]: r[1:] for r in rows(db, "SELECT customer_id, min_onsite, min_remote, increment_min, premium_pct, "
                                          "engage_gap_min, engage_from FROM customers")}
    rates = rows(db, "SELECT customer_id, tier, mode, hourly, effective_from, COALESCE(effective_to, '9999-12-31') FROM rates")
    own = {r[0] for r in rates}
    tier = dict(rows(db, "SELECT language, tier FROM languages"))
    hol = {r[0] for r in rows(db, "SELECT hol_date FROM holidays")}
    jobs = rows(db, "SELECT job_id, customer_id, site, interpreter, language, mode, start_ts, end_ts, status FROM jobs "
                    "WHERE status IN ('COMP','LCX') ORDER BY start_ts, job_id")
    groups, last = [], {}
    for j in jobs:
        job, cid, site, who, lang, mode, start, end, status = j
        gap, since = cust[cid][4:]
        joined = False
        if gap is not None and mode == "ONS" and status == "COMP" and start[:10] >= since and who:
            key = (cid, site, who, start[:10])
            g = last.get(key)
            if g and to_dt(start) - max(to_dt(x[7]) for x in g) <= timedelta(minutes=gap):
                g.append(j)
                joined = True
            else:
                last[key] = g = [j]
                groups.append(g)
                joined = True
        if not joined:
            groups.append([j])
    price, head = {}, {}
    for g in groups:
        job, cid, site, who, lang, mode, start, end, status = g[0]
        ons, rem, inc, pct = cust[cid][:4]
        least = ons if mode == "ONS" else rem
        mins = sum(minutes(x[6], x[7]) for x in g)
        bill = least if status == "LCX" else max(least, -(-mins // inc) * inc)
        day = start[:10]
        r = [x[3] for x in rates if x[0] == (cid if cid in own else None) and x[1] == tier.get(lang)
             and x[2] == mode and x[4] <= day <= x[5]]
        t = to_dt(start)
        pct = pct if t.hour < 7 or t.hour >= 18 or t.weekday() >= 5 or day in hol else 0
        for x in g:
            price[x[0]] = 0.0 if r else None
            head[x[0]] = job
        if r:
            price[job] = round(bill * r[0] * (100 + pct) / 6000.0, 2)
    return price, head


# ---------------------------------------------------------------------------
def check_data(path, when):
    """Things that must be true of the real data at any time."""
    print("\n-- The data (%s)" % when)
    db = sqlite3.connect(path)
    same("file is sound", one(db, "PRAGMA integrity_check"), "ok")
    bad = rows(db, "PRAGMA foreign_key_check")
    check("every job, rate, line and payment belongs to something", not bad, "%d do not, e.g. %s" % (len(bad), bad[:3]))
    bad = rows(db, "SELECT invoice_no FROM invoices WHERE customer_id NOT IN (SELECT customer_id FROM customers)")
    check("every invoice belongs to a customer", not bad, "%d do not" % len(bad))
    bad = rows(db, "SELECT job_id FROM jobs j JOIN customers c ON c.cust_code = substr(j.site, 1, 3) WHERE c.customer_id <> j.customer_id")
    check("every job is under the customer its site belongs to", not bad, "%d are not, e.g. %s" % (len(bad), bad[:3]))
    has = [r[1] for r in rows(db, "PRAGMA table_info(customers)")]
    cols = "min_onsite, min_remote, increment_min, premium_pct, late_bill_days"
    wrong = []
    for code, t in SIGNED.items():
        got = rows(db, "SELECT %s, %s FROM customers WHERE cust_code = ?" % ("schedule_no" if "schedule_no" in has else "NULL", cols), (code,))
        if not got or got[0][1:] != t[1:] or ("schedule_no" in has and got[0][0] != t[0]):
            wrong.append(code)
    check("billing terms match the signed schedules", not wrong, wrong)
    bad = rows(db, "SELECT a.rate_id, b.rate_id FROM rates a JOIN rates b ON a.rate_id < b.rate_id AND a.customer_id IS b.customer_id "
                   "AND a.tier = b.tier AND a.mode = b.mode AND a.effective_from <= COALESCE(b.effective_to, '9999') "
                   "AND b.effective_from <= COALESCE(a.effective_to, '9999')")
    check("no two rates cover the same day", not bad, bad[:5])
    bad = rows(db, "SELECT i.invoice_no FROM invoices i LEFT JOIN invoice_lines l ON l.invoice_id = i.invoice_id "
                   "GROUP BY i.invoice_id HAVING ABS(i.total - COALESCE(SUM(l.amount), 0)) > 0.005 "
                   "AND ABS(i.total - SUM(CASE WHEN l.job_id IS NOT NULL THEN l.amount ELSE 0 END)) > 0.005")
    check("every invoice total is the sum of its lines (translation lines may be typed in after)", not bad, bad[:5])
    nos = [int(r[0][4:]) for r in rows(db, "SELECT invoice_no FROM invoices WHERE invoice_no LIKE 'BSL-%'")]
    check("no gaps in the invoice numbers", max(nos) - min(nos) + 1 == len(nos), "%d missing" % (max(nos) - min(nos) + 1 - len(nos)))

    n = one(db, "SELECT COUNT(*) FROM jobs WHERE status IN ('COMP','LCX')")
    same("Preview shows every finished job (ticket 38)", one(db, "SELECT COUNT(*) FROM v_job_billable"), n)
    done = {r[0] for r in rows(db, "SELECT job_id FROM jobs WHERE status IN ('COMP','LCX')")}
    if "due_amount" not in [r[1] for r in rows(db, "PRAGMA table_info(invoice_lines)")]:
        on = {r[0] for r in rows(db, "SELECT job_id FROM invoice_lines WHERE job_id IS NOT NULL")}
        same("Unbilled shows every finished job not on an invoice (ticket 37)", {r[0] for r in rows(db, "SELECT job_id FROM v_unbilled")}, done - on)
        twice = rows(db, "SELECT job_id FROM invoice_lines WHERE job_id IS NOT NULL GROUP BY 1 HAVING COUNT(*) > 1")
        check("no job is billed twice (ticket 34)", not twice, "%d are" % len(twice))
        bad = rows(db, "SELECT j.job_id FROM jobs j JOIN invoice_lines l ON l.job_id = j.job_id WHERE j.invoice_id IS NULL")
        check("every billed job knows its invoice", not bad, "%d have lost it and will be billed again" % len(bad))
        db.close()
        return
    price, head = second_opinion(db)
    view = {r[0]: r[1:] for r in rows(db, "SELECT job_id, amount, engage_id FROM v_job_billable")}
    off = [j for j in price if view[j][0] != price[j] or view[j][1] != head[j]]
    check("all %d prices agree with a separate calculation (tickets 31, 42)" % n, not off, "%d differ, e.g. %s" % (len(off), off[:5]))
    none = [j for j in price if price[j] is None]
    check("every finished job has a rate", not none, none[:5])

    # what each job has been billed in all, against its price
    lines, counts = {}, {}
    for job, line, amt, due, corr, cust in rows(db, "SELECT l.job_id, l.line_id, l.amount, l.due_amount, l.corrects_line_id, i.customer_id "
                                                    "FROM invoice_lines l JOIN invoices i ON i.invoice_id = l.invoice_id WHERE l.job_id IS NOT NULL"):
        if corr is None and due != 0:
            counts[job] = counts.get(job, 0) + 1
    twice = [j for j, c in counts.items() if c > 1]
    check("no job is billed twice (ticket 34)", not twice, twice[:5])
    same("Unbilled shows every finished job not on an invoice (ticket 37)",
         {r[0] for r in rows(db, "SELECT job_id FROM v_unbilled")}, done - set(counts))
    bad = rows(db, "SELECT job_id FROM jobs WHERE invoice_id IS NOT NULL")
    same("every billed job knows its invoice", {r[0] for r in bad}, set(counts))
    over = rows(db, "SELECT l.line_id FROM invoice_lines l WHERE l.due_amount IS NOT NULL AND ROUND(l.due_amount - l.amount "
                    "- (SELECT COALESCE(SUM(c.amount), 0) FROM invoice_lines c WHERE c.corrects_line_id = l.line_id), 2) < 0")
    print("      (%d credits are waiting for the next invoice run)" % len(over))

    ar = {r[1]: r[4:7] for r in rows(db, "SELECT * FROM v_ar_open")}
    want = {}
    for inv, no in rows(db, "SELECT invoice_id, invoice_no FROM invoices"):
        b = round(sum(r[0] for r in rows(db, "SELECT amount FROM invoice_lines WHERE invoice_id = ?", (inv,))), 2)
        p = round(sum(r[0] for r in rows(db, "SELECT amount FROM payments WHERE invoice_id = ?", (inv,))), 2)
        if abs(b - p) > 0.005:
            want[no] = (b, p, round(b - p, 2))
    check("Open A/R agrees with invoices less payments, one by one (ticket 33)", ar == want,
          {k: (ar.get(k), want.get(k)) for k in set(ar) | set(want) if ar.get(k) != want.get(k)})

    for view_name, first in (("v_job_billable", "job_id customer_id cust_code start_ts mode status mins bill_min hourly prem_pct amount"),
                             ("v_unbilled", "job_id customer_id site start_ts end_ts language mode status"),
                             ("v_ar_open", "invoice_id invoice_no name invoice_date billed paid balance")):
        got = [d[0] for d in db.execute("SELECT * FROM %s LIMIT 1" % view_name).description]
        same("%s keeps Desk's columns in Desk's order" % view_name, got[:len(first.split())], first.split())
    same("jobs keeps Desk's columns in Desk's order", " ".join(r[1] for r in rows(db, "PRAGMA table_info(jobs)")),
         "job_id customer_id site dept interpreter language mode start_ts end_ts status patient_ref note created_at updated_at invoice_id")
    same("Desk still finds the 8 tables it looks for", one(db, "SELECT COUNT(*) FROM sqlite_master WHERE type = 'table'"), 8)
    db.close()


# ---------------------------------------------------------------------------
FIELDS = "job_id customer_id site dept interpreter language mode start_ts end_ts status patient_ref note created_at updated_at".split()


def desk_save(db, **kw):
    """Save a job exactly the way Desk 2.6 does (desk_trace_2026-03-16.txt)."""
    if kw.get("job_id"):
        now = dict(zip(FIELDS, db.execute("SELECT %s FROM jobs WHERE job_id = ?" % ", ".join(FIELDS), (kw["job_id"],)).fetchone()))
    else:
        now = dict.fromkeys(FIELDS)
        now.update(dept="Clinic", interpreter="T-01", language="Spanish", mode="ONS", status="COMP", created_at="2026-01-01 08:00")
    now.update(kw)
    cur = db.execute("INSERT OR REPLACE INTO jobs (%s) VALUES (%s)" % (", ".join(FIELDS), ",".join("?" * 14)), [now[f] for f in FIELDS])
    db.commit()
    return cur.lastrowid


def refused(db, f, *a, **kw):
    db.commit()
    try:
        f(*a, **kw)
        return None
    except sqlite3.IntegrityError as e:
        db.rollback()
        return str(e)


HEAD = "cust_code,name,bill_addr,city,state,zip,ap_email,terms_days,status\n"


def sync(path, folder, *lines):
    csvf = os.path.join(folder, "delta.csv")
    with open(csvf, "w", encoding="utf-8") as f:
        f.write(HEAD + "".join(x + "\n" for x in lines))
    sync_customers.LOG = os.path.join(folder, "sync.log")
    sync_customers.sync(path, csvf)


def new_customer(db, code, **terms):
    """Key in terms the way Jennifer would, with its own simple rates."""
    terms.setdefault("schedule_no", "TEST-" + code)
    db.execute("UPDATE customers SET %s WHERE cust_code = ?" % ", ".join(k + " = ?" for k in terms), list(terms.values()) + [code])
    cid = one(db, "SELECT customer_id FROM customers WHERE cust_code = ?", (code,))
    for tier, r in (("A", 60), ("B", 80), ("C", 100)):
        for mode in ("ONS", "VRI", "OPI"):
            for d_from, d_to, up in (("2025-01-01", "2025-12-31", 0), ("2026-01-01", "2026-12-31", 20)):
                db.execute("INSERT INTO rates (customer_id, tier, mode, hourly, effective_from, effective_to) VALUES (?,?,?,?,?,?)",
                           (cid, tier, mode, r + up, d_from, d_to))
    db.commit()
    return cid


def check_behaviour(path, folder):
    """Try everything out on made-up customers ZZA to ZZE in a throw-away copy."""
    print("\n-- The nightly sync")
    db = sqlite3.connect(path)
    sync(path, folder, "ZZA,Test A,1 Main St,Utica,NY,13501,a@test.example,45,Active", "ZZB,Test B,,,,,,,Active",
         "ZZC,Test C,,,,,,30,Active", "ZZD,Test D,,,,,,30,Active", "ZZE,Test E,,,,,,30,Active")
    same("a new customer is added", rows(db, "SELECT name, terms_days, active FROM customers WHERE cust_code IN ('ZZA','ZZB') ORDER BY 1"),
         [("Test A", 45, 1), ("Test B", 30, 1)])
    a = new_customer(db, "ZZA", min_onsite=60, min_remote=30, increment_min=15, premium_pct=50, late_bill_days=60)
    b = new_customer(db, "ZZB", min_onsite=120, min_remote=30, increment_min=15, premium_pct=50,
                     engage_gap_min=30, engage_from="2026-03-01")
    c = new_customer(db, "ZZC", min_onsite=60, min_remote=15, increment_min=6, premium_pct=0)
    d = new_customer(db, "ZZD", min_onsite=60, late_bill_days=90)
    e = one(db, "SELECT customer_id FROM customers WHERE cust_code = 'ZZE'")      # terms never keyed in
    same("every standard customer starts with its own number", len({a, b, c, d, e}), 5)

    def add(cust, start, end, **kw):
        site = {a: "ZZA-1", b: "ZZB-1", c: "ZZC-1", d: "ZZD-1", e: "ZZE-1"}[cust]
        return desk_save(db, **dict(dict(customer_id=cust, site=site, start_ts=start, end_ts=end), **kw))

    first = add(a, "2026-03-03 10:00", "2026-03-03 11:00")
    before = rows(db, "SELECT * FROM customers WHERE cust_code = 'ZZA'")[0]
    jobs_before = one(db, "SELECT COUNT(*) FROM jobs"), one(db, "SELECT COUNT(*) FROM rates")
    sync(path, folder, "ZZA,Test A renamed,2 Main St,Rome,NY,13440,new@test.example,30,Active")
    after = rows(db, "SELECT * FROM customers WHERE cust_code = 'ZZA'")[0]
    same("a changed customer keeps its number and billing terms (tickets 36, 38)", (after[0],) + after[10:], (before[0],) + before[10:])
    same("... and gets the new address, email and payment terms", after[2:10],
         ("Test A renamed", "2 Main St", "Rome", "NY", "13440", "new@test.example", 30, 1))
    sync(path, folder, "ZZA,Test A,,,,,,30,Closed")
    same("a closed customer is kept, inactive", one(db, "SELECT active FROM customers WHERE customer_id = ?", (a,)), 0)
    same("... with all its jobs and rates", (one(db, "SELECT COUNT(*) FROM jobs"), one(db, "SELECT COUNT(*) FROM rates")), jobs_before)
    sync(path, folder, "ZZA,Test A,,,,,,30,Active")
    same("a customer that reopens is the same customer", rows(db, "SELECT customer_id, active FROM customers WHERE cust_code = 'ZZA'"), [(a, 1)])
    db.execute("PRAGMA foreign_keys = ON")
    check("the database refuses to replace a customer (the old sync's way)", refused(
        db, db.execute, "INSERT OR REPLACE INTO customers (cust_code, name) VALUES ('ZZA', 'x')"))
    check("the database refuses to delete a customer with jobs", refused(db, db.execute, "DELETE FROM customers WHERE customer_id = ?", (a,)))
    db.execute("PRAGMA foreign_keys = OFF")     # as Desk leaves it

    print("\n-- Pricing (worked by hand; rates are $60/$80/$100 in 2025, $80/$100/$120 in 2026)")

    def price(job):
        return rows(db, "SELECT bill_min, hourly, prem_pct, amount FROM v_job_billable WHERE job_id = ?", (job,))[0]
    wrong = []
    for h in range(7, 17):                      # every start minute: an hour is an hour
        for m in range(60):
            s = datetime(2026, 2, 4, h, m)
            x = add(c, s.strftime("%Y-%m-%d %H:%M"), (s + timedelta(minutes=60)).strftime("%Y-%m-%d %H:%M"))
            if price(x)[0] != 60:
                wrong.append(s)
            db.execute("DELETE FROM jobs WHERE job_id = ?", (x,))
    db.commit()
    check("an hour is billed as an hour at all 600 start times (ticket 31)", not wrong, "%d are not" % len(wrong))
    for name, args, kw, want in (
        ("one minute over goes to the next quarter", (a, "2026-02-04 10:00", "2026-02-04 11:01"), {}, (75, 80, 0, 100)),
        ("six-minute increment", (c, "2026-02-04 10:00", "2026-02-04 11:07"), {}, (72, 80, 0, 96)),
        ("on-site minimum", (a, "2026-02-04 10:00", "2026-02-04 10:20"), {}, (60, 80, 0, 80)),
        ("half-hour phone minimum stays a half hour (ticket 39)", (a, "2026-02-04 10:00", "2026-02-04 10:08"), dict(mode="OPI"), (30, 80, 0, 40)),
        ("late cancel is billed at the minimum", (a, "2026-02-04 10:00", "2026-02-04 13:00"), dict(status="LCX"), (60, 80, 0, 80)),
        ("7:00 a.m. is not after hours", (a, "2026-02-04 07:00", "2026-02-04 08:00"), {}, (60, 80, 0, 80)),
        ("6:59 a.m. is", (a, "2026-02-04 06:59", "2026-02-04 07:59"), {}, (60, 80, 50, 120)),
        ("6:00 p.m. is", (a, "2026-02-04 18:00", "2026-02-04 19:00"), {}, (60, 80, 50, 120)),
        ("Saturday is", (a, "2026-02-07 10:00", "2026-02-07 11:00"), {}, (60, 80, 50, 120)),
        ("a holiday is", (a, "2026-02-16 10:00", "2026-02-16 11:00"), {}, (60, 80, 50, 120)),
        ("last day of a rate uses that rate", (a, "2025-12-31 10:00", "2025-12-31 11:00"), {}, (60, 60, 0, 60)),
        ("first day of the next uses the next", (a, "2026-01-02 10:00", "2026-01-02 11:00"), {}, (60, 80, 0, 80)),
        ("clocks go forward: 10 p.m. to 6 a.m. is 7 hours", (a, "2026-03-07 22:00", "2026-03-08 06:00"), {}, (420, 80, 50, 840)),
        ("clocks go back: 10 p.m. to 6 a.m. is 9 hours", (a, "2025-11-01 22:00", "2025-11-02 06:00"), {}, (540, 60, 50, 810)),
        ("any other night it is 8", (a, "2026-03-10 22:00", "2026-03-11 06:00"), {}, (480, 80, 50, 960)),
        ("no rate for the date gives no price, not the standard card", (a, "2027-02-03 10:00", "2027-02-03 11:00"), {}, (60, None, 0, None)),
    ):
        x = add(*args, **kw)
        same(name, price(x), want)
        db.execute("DELETE FROM jobs WHERE job_id = ?", (x,))
        db.commit()

    print("\n-- Back-to-back visits (ticket 42; two-hour minimum, $80/$100/$120)")

    def day(n, *visits):
        """visits: (start, end, changes) on March n, by interpreter T-n. Returns amounts in order."""
        ids = []
        for s, t, kw in visits:
            ids.append(add(b, "2026-03-%02d %s" % (n, s), "2026-03-%02d %s" % (n, t), **dict(dict(interpreter="T-%02d" % n), **kw)))
        return [price(i)[3] for i in ids], ids
    same("30 minutes apart is one engagement", day(2, ("09:00", "09:45", {}), ("10:15", "11:00", {}))[0], [160, 0])
    same("31 minutes apart is two", day(3, ("09:00", "09:45", {}), ("10:16", "11:00", {}))[0], [160, 160])
    same("minutes are added, then rounded once", day(4, ("09:00", "09:50", {}), ("10:00", "10:50", {}), ("11:00", "11:51", {}))[0], [220, 0, 0])
    same("another site is not joined", day(5, ("09:00", "09:45", {}), ("10:00", "10:45", dict(site="ZZB-2")))[0], [160, 160])
    same("another interpreter is not joined", day(6, ("09:00", "09:45", {}), ("10:00", "10:45", dict(interpreter="T-99")))[0], [160, 160])
    same("a late cancel is billed alone and joins nothing", day(9, ("09:00", "09:40", {}), ("09:45", "10:15", dict(status="LCX")), ("10:20", "11:05", {}))[0], [160, 160, 160])
    same("a video call between two visits does not split them", day(10, ("09:00", "09:40", {}), ("09:42", "09:58", dict(mode="VRI")), ("10:05", "11:00", {}))[0], [160, 40, 0])
    same("first visit sets the language tier", day(11, ("09:00", "10:30", {}), ("10:40", "11:40", dict(language="Karen")))[0], [200, 0])
    same("first visit sets the premium (before 7)", day(12, ("06:30", "07:30", {}), ("07:40", "08:40", {}))[0], [240, 0])
    same("first visit sets the premium (after 6)", day(13, ("17:00", "17:50", {}), ("18:10", "19:20", {}))[0], [160, 0])
    x = [add(b, "2026-02-27 09:00", "2026-02-27 09:45", interpreter="T-77"), add(b, "2026-02-27 10:00", "2026-02-27 10:45", interpreter="T-77")]
    same("before March 1 each visit is billed alone", [price(i)[3] for i in x], [160, 160])

    print("\n-- The invoice run")
    late = add(b, "2026-03-13 19:40", "2026-03-13 20:40", interpreter="T-13", status="SCHED")   # its timesheet is not in yet
    on_limit = add(a, "2026-01-22 10:00", "2026-01-22 11:00")
    past_limit = add(a, "2026-01-21 10:00", "2026-01-21 11:00")
    short, long_, twice = [add(a, "2026-02-%02d 10:00" % n, "2026-02-%02d 11:00" % n) for n in (10, 11, 12)]
    held = add(e, "2026-03-03 10:00", "2026-03-03 11:00")
    desk_save(db, job_id=add(a, "2026-03-04 10:00", "2026-03-04 11:00"), status="CXL")
    db.execute("INSERT INTO invoices (invoice_no, customer_id, bill_to_name, invoice_date, total) VALUES ('BSL-%d', ?, 'Test A', '2026-02-17', 0)"
               % (max(int(r[0][4:]) for r in rows(db, "SELECT invoice_no FROM invoices WHERE invoice_no LIKE 'BSL-%'")) + 1), (a,))
    old = one(db, "SELECT last_insert_rowid()")

    def old_line(job, amount, due, why):
        db.execute("INSERT INTO invoice_lines (invoice_id, job_id, descr, minutes, rate, amount, due_amount, due_reason) VALUES (?,?,?,60,80,?,?,?)",
                   (old, job, "old line", amount, due, why))
    old_line(short, 60, 80, "too little")
    old_line(long_, 100, 80, "too much")
    old_line(twice, 80, None, None)
    db.commit()
    check("the database refuses a second bill for the same job (ticket 34)", refused(db, old_line, twice, 80, None, None))
    db.execute("DROP TRIGGER trg_lines_once")                 # make a duplicate like the old ones
    old_line(twice, 80, 0, "already billed")
    db.execute("UPDATE jobs SET invoice_id = ? WHERE job_id IN (?,?,?)", (old, short, long_, twice))
    db.commit()
    sent = rows(db, "SELECT * FROM invoices"), rows(db, "SELECT * FROM invoice_lines"), rows(db, "SELECT * FROM payments")
    top = one(db, "SELECT MAX(CAST(SUBSTR(invoice_no, 5) AS INTEGER)) FROM invoices")

    out = quietly(run_invoices.run, path, "2026-03-01", "2026-03-15", "2026-03-23")
    new = rows(db, "SELECT invoice_no, customer_id, total FROM invoices WHERE CAST(SUBSTR(invoice_no, 5) AS INTEGER) > ? ORDER BY invoice_id", (top,))
    same("invoice numbers run on, with no reuse past BSL-999", [r[0] for r in new], ["BSL-%d" % (top + 1 + i) for i in range(len(new))])
    check("one invoice per customer", len({r[1] for r in new}) == len(new), new)
    check("no invoice, line or payment from before was changed (ticket 40)",
          set(sent[0]) <= set(rows(db, "SELECT * FROM invoices")) and set(sent[1]) <= set(rows(db, "SELECT * FROM invoice_lines"))
          and sent[2] == rows(db, "SELECT * FROM payments"))

    def billed(job):
        return [r[0] for r in rows(db, "SELECT amount FROM invoice_lines WHERE job_id = ? ORDER BY line_id", (job,))]
    same("60 days old: billed", billed(on_limit), [80])
    same("61 days old: not billed", billed(past_limit), [])
    same("undercharge: the difference is billed", billed(short), [60, 20])
    same("overcharge: the difference is credited", billed(long_), [100, -20])
    same("billed twice: the second one is credited in full", billed(twice), [80, 80, -80])
    check("a customer whose terms were never keyed in is held, and it says so", not billed(held) and "HELD" in out, out[-600:])
    inv = one(db, "SELECT invoice_id FROM jobs WHERE job_id = ?", (first,))
    same("test customer A adds up", one(db, "SELECT total FROM invoices WHERE invoice_id = ?", (inv,)), 80 + 80 + 20 - 20 - 80)
    same("every visit of an engagement is listed", one(db, "SELECT COUNT(*) FROM invoice_lines l JOIN jobs j ON j.job_id = l.job_id WHERE j.customer_id = ? AND l.descr LIKE '%back-to-back%'", (b,)), 2 + 3 + 2 + 2 + 2 + 2)
    n = one(db, "SELECT COUNT(*) FROM invoices")
    quietly(run_invoices.run, path, "2026-03-01", "2026-03-15", "2026-03-23")
    same("running the same period again makes nothing", one(db, "SELECT COUNT(*) FROM invoices"), n)
    desk_save(db, job_id=late, status="COMP")
    quietly(run_invoices.run, path, "2026-03-16", "2026-03-31", "2026-04-02")
    same("a visit that joins an engagement already billed adds only the difference", billed(late), [80.0])
    check("after the runs, no job is billed under two invoices", not rows(
        db, "SELECT job_id FROM invoice_lines WHERE job_id IS NOT NULL AND corrects_line_id IS NULL AND COALESCE(due_amount, 1) <> 0 "
            "GROUP BY 1 HAVING COUNT(*) > 1"))

    print("\n-- Desk and jobs already on an invoice (tickets 34, 41)")
    desk_save(db, job_id=first, note="records request", dept="Peds", updated_at="2026-03-24 09:00")
    same("a note saves", one(db, "SELECT note FROM jobs WHERE job_id = ?", (first,)), "records request")
    same("... and the job stays on its invoice", one(db, "SELECT invoice_id FROM jobs WHERE job_id = ?", (first,)), inv)
    quietly(run_invoices.run, path, "2026-03-16", "2026-03-31", "2026-04-02")
    same("... and is not billed again", billed(first), [80])
    for field, val in (("start_ts", "2026-03-03 09:00"), ("end_ts", "2026-03-03 12:00"), ("customer_id", c), ("interpreter", "T-55"),
                       ("language", "Karen"), ("mode", "VRI"), ("site", "ZZA-2"), ("status", "CXL")):
        msg = refused(db, desk_save, db, job_id=first, **{field: val})
        msg2 = refused(db, db.execute, "UPDATE jobs SET %s = ? WHERE job_id = ?" % field, (val, first))
        check("changing %s is refused, from Desk and from DB Browser" % field, bool(msg and msg2), (msg, msg2))
    same("... and nothing was lost", rows(db, "SELECT start_ts, end_ts, customer_id, interpreter, language, mode, site, status, note, invoice_id FROM jobs WHERE job_id = ?", (first,)),
         [("2026-03-03 10:00", "2026-03-03 11:00", a, "T-01", "Spanish", "ONS", "ZZA-1", "COMP", "records request", inv)])
    x = add(a, "2026-03-25 10:00", "2026-03-25 11:00", status="SCHED")
    desk_save(db, job_id=x, start_ts="2026-03-25 09:30", end_ts="2026-03-25 11:30", status="COMP")
    same("a job not yet billed can still be changed", price(x)[3], 160)
    db.execute("INSERT INTO payments (invoice_id, paid_on, amount) VALUES (?, '2026-04-01', 30)", (inv,))
    db.execute("INSERT INTO payments (invoice_id, paid_on, amount) VALUES (?, '2026-04-02', 20)", (inv,))
    db.commit()
    same("two part-payments leave the right balance on Open A/R (ticket 33)", rows(db, "SELECT billed, paid, balance FROM v_ar_open WHERE invoice_id = ?", (inv,)), [(80, 50, 30)])
    db.close()


# ---------------------------------------------------------------------------
def old_sync(db, code, name, email, closed=False):
    """What the sync did before it was fixed."""
    if closed:
        db.execute("DELETE FROM customers WHERE cust_code = ?", (code,))
    else:
        db.execute("INSERT OR REPLACE INTO customers (cust_code, name, ap_email, terms_days, active) VALUES (?,?,?,30,1)", (code, name, email))
    db.commit()


def rough_days(path):
    """The kind of thing the live file can go through before Sunday night."""
    db = sqlite3.connect(path)
    old_sync(db, "UMH", "Upper Mohawk Community Health", "ap@test.example")
    old_sync(db, "ZZF", "Brand New Clinic", "x@test.example")
    old_sync(db, "SCE", "", "", closed=True)
    old_sync(db, "SBH", "St. Brendan's Hospital", "ap@test.example")
    umh = one(db, "SELECT customer_id FROM customers WHERE cust_code = 'UMH'")
    notes = rows(db, "SELECT job_id, end_ts, invoice_id FROM jobs WHERE invoice_id IS NOT NULL AND start_ts > '2026-02-01' ORDER BY job_id LIMIT 7")
    for job, _, _ in notes[:6]:
        desk_save(db, job_id=job, note="records request")
    job, end, _ = notes[6]
    desk_save(db, job_id=job, end_ts=(to_dt(end) + timedelta(minutes=60)).strftime("%Y-%m-%d %H:%M"), note="TS rec'd")
    new = desk_save(db, customer_id=umh, site="UMH-CATH", start_ts="2026-03-13 10:00", end_ts="2026-03-13 11:00")
    db.close()
    return [n[0] for n in notes], new


def rehearse(source, folder):
    import patch_dispatch as p
    print("\n-- Rehearsing the patch")
    calm, rough = os.path.join(folder, "calm.db"), os.path.join(folder, "rough.db")
    shutil.copy(source, calm)
    shutil.copy(source, rough)
    edited, new = rough_days(rough)
    data = open(calm, "rb").read()
    quietly(p.patch, calm, True)
    check("a dry run changes nothing", open(calm, "rb").read() == data)
    broken = os.path.join(folder, "broken.db")
    shutil.copy(source, broken)
    good, p.check = p.check, lambda *a: (_ for _ in ()).throw(p.Stop("made to fail"))
    try:
        quietly(p.patch, broken)
        stopped = False
    except p.Stop:
        stopped = True
    p.check = good
    check("if a check fails, the file is left exactly as it was", stopped and
          list(sqlite3.connect(broken).iterdump()) == list(sqlite3.connect(source).iterdump()))
    for path in (calm, rough):
        quietly(p.patch, path)
    dump = list(sqlite3.connect(calm).iterdump())
    quietly(p.patch, calm)
    check("a second run does nothing", list(sqlite3.connect(calm).iterdump()) == dump)
    db = sqlite3.connect(rough)
    same("a customer the old sync deleted is back, inactive, with its jobs", rows(
        db, "SELECT active, (SELECT COUNT(*) FROM jobs j WHERE j.customer_id = c.customer_id) > 0 FROM customers c WHERE cust_code = 'SCE'"), [(0, 1)])
    same("a note edited this week did not unhook the job from its invoice",
         one(db, "SELECT COUNT(*) FROM jobs WHERE invoice_id IS NOT NULL AND job_id IN (%s)" % ",".join("?" * 7), edited), 7)
    check("a timesheet corrected this week is picked up", one(db, "SELECT due_amount > amount FROM invoice_lines WHERE job_id = ? ORDER BY line_id LIMIT 1", edited[6:]))
    db.close()
    check_data(calm, "patched, as it is")
    check_data(rough, "patched, after some rough days")
    # same money either way, apart from the two things that really changed
    totals = []
    for path in (calm, rough):
        copy = path + ".run"
        shutil.copy(path, copy)
        quietly(run_invoices.run, copy, "2026-03-01", "2026-03-15", "2026-03-23")
        db = sqlite3.connect(copy)
        t = {}
        for code, job, amt in rows(db, "SELECT c.cust_code, l.job_id, l.amount FROM invoice_lines l JOIN invoices i ON i.invoice_id = l.invoice_id "
                                       "JOIN customers c ON c.customer_id = i.customer_id WHERE i.invoice_date = '2026-03-23'"):
            if job not in (edited[6], new):
                t[code] = round(t.get(code, 0) + amt, 2)
        totals.append(t)
        db.close()
    same("the rough days make no difference to anyone's invoice", totals[1], totals[0])
    check_data(calm + ".run", "patched, with the invoices run")
    return calm


def main(args):
    as_is = "--as-is" in args
    args = [a for a in args if a != "--as-is"]
    if len(args) != 1 or not os.path.isfile(args[0]):
        sys.exit(__doc__)
    with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as folder:
        source = os.path.join(folder, "source.db")
        a, b = sqlite3.connect(args[0]), sqlite3.connect(source)
        a.backup(b)
        patched = "due_amount" in [r[1] for r in b.execute("PRAGMA table_info(invoice_lines)")]
        a.close()
        b.close()
        if not patched and not as_is:
            print("This database does not have the patch. Testing the patch on copies of it.")
            source = rehearse(source, folder)
        else:
            check_data(source, "as it is")
        if patched or not as_is:
            check_behaviour(source, folder)
    print("\n%s" % ("ALL PASSED" if not failures else "%d FAILED" % len(failures)))
    return len(failures)


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
