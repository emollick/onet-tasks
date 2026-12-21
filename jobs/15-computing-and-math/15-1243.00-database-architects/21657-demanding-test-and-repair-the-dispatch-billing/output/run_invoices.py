"""run_invoices.py - twice-monthly invoice run
BM  4/2024, last touched 3/2026

    python run_invoices.py  dispatch.db  2026-03-01  2026-03-15  2026-03-23
                            (db)         (from)      (to)        (invoice date)

Picks up every finished job through the 'to' date that isn't on an invoice yet,
so anything that missed the last run goes on this one. 'from' is only printed
on the invoice.

Also settles past lines that were wrong. Where invoice_lines.due_amount is
filled in, the difference goes on this invoice as its own line and the old
invoice stays as it was sent. To correct a job later (a late timesheet, say),
put the right amount in due_amount and a few words in due_reason on the
original line; the next run does the rest.

Credits always go out. A new charge, or an increase, is left off once it is
older than the customer's late-billing limit (late_bill_days).

It is all or nothing: if it stops with an error, no invoice was made.
"""
import sqlite3
import sys
from collections import defaultdict
from datetime import date


def next_no(cur):
    # as a number: as text, BSL-999 sorts after BSL-1000
    cur.execute("SELECT MAX(CAST(SUBSTR(invoice_no, 5) AS INTEGER)) FROM invoices WHERE invoice_no LIKE 'BSL-%'")
    return "BSL-%d" % ((cur.fetchone()[0] or 0) + 1)


def too_late(start_ts, limit, inv_date):
    age = (date.fromisoformat(inv_date) - date.fromisoformat(start_ts[:10])).days
    return limit is not None and age > limit


def job_lines(cur, cust_id, limit, d_from, d_to, inv_date, skipped):
    """Invoice lines for this customer's finished jobs that were never billed."""
    cur.execute(
        "SELECT b.job_id, b.start_ts, b.bill_min, b.hourly, b.prem_pct, b.amount, "
        "       j.language, j.mode, j.site, j.patient_ref, j.status, b.engage_id, b.mins "
        "FROM v_unbilled u JOIN v_job_billable b ON b.job_id = u.job_id JOIN jobs j ON j.job_id = u.job_id "
        "WHERE u.customer_id = ? AND date(u.start_ts) <= ? ORDER BY b.start_ts, b.job_id", (cust_id, d_to))
    new = cur.fetchall()
    cur.execute(
        "SELECT b.engage_id, b.job_id, b.start_ts, b.amount, b.bill_min, "
        "       (SELECT SUM(l.amount) FROM invoice_lines l WHERE l.job_id = b.job_id) "
        "FROM v_job_billable b WHERE b.customer_id = ? ORDER BY b.start_ts, b.job_id", (cust_id,))
    groups = defaultdict(list)          # back-to-back visits billed as one
    for g in cur.fetchall():
        groups[g[0]].append(g[1:])
    out, settled, late = [], set(), []
    for (job, start, mins, rate, prem, amt, lang, mode, site, ref, status, eng, worked) in new:
        group = groups[eng]
        if amt is None:
            skipped.append("%s  job %s  no rate keyed in for %s %s" % (start, job, lang, mode))
            continue
        if worked <= 0:
            skipped.append("%s  job %s  ends before it starts" % (start, job))
            continue
        if too_late(start, limit, inv_date):
            late.append(amt)
            continue
        descr = "%s %s %s %s %s" % (start, lang, mode, site, ref or "")
        descr = descr.strip()
        if status == "LCX":
            descr += " (late cancel)"
        if len(group) > 1:
            pos = [g[0] for g in group].index(job) + 1
            descr += " (%d min worked; back-to-back visit %d of %d, billed together)" % (worked, pos, len(group))
            billed = [g[4] for g in group if g[4] is not None]
            if billed:
                # the rest of the engagement has gone out already: bill what is left of it
                amt = 0.0
                if eng not in settled:
                    amt = round(group[0][2] - sum(billed), 2)
                    descr += ", balance of the engagement"
            settled.add(eng)
        if prem and amt:
            descr += " +%d%%" % prem
        if start[:10] < d_from:
            descr += " (not billed before)"
        out.append((start[:10] < d_from, job, descr, mins, rate, amt, None))
    if late:
        skipped.append("%d unbilled job(s), %.2f, past the %d-day limit" % (len(late), sum(late), limit))
    return sorted(out, key=lambda r: r[0])      # this period first, then earlier ones


def correction_lines(cur, cust_id, limit, inv_date, skipped):
    """Invoice lines that put right what this customer was billed before."""
    cur.execute(
        "SELECT l.line_id, l.job_id, l.descr, l.amount, l.due_amount, l.due_reason, i.invoice_no, "
        "       COALESCE(j.start_ts, i.invoice_date), j.customer_id, j.language, j.mode, "
        "       (SELECT COALESCE(SUM(c.amount), 0) FROM invoice_lines c WHERE c.corrects_line_id = l.line_id) "
        "FROM invoice_lines l JOIN invoices i ON i.invoice_id = l.invoice_id "
        "LEFT JOIN jobs j ON j.job_id = l.job_id "
        "WHERE i.customer_id = ? AND l.due_amount IS NOT NULL ORDER BY 8, l.line_id", (cust_id,))
    out, late = [], []
    for (line, job, descr, was, due, why, no, start, job_cust, lang, mode, done) in cur.fetchall():
        diff = round(due - was - done, 2)
        if diff == 0:
            continue
        if diff > 0 and too_late(start, limit, inv_date):
            late.append(diff)
            continue
        if job is not None and job_cust != cust_id:
            descr = "%s %s %s" % (start, lang, mode)    # someone else's visit: no site, no patient number
        out.append((None, job, "%s on %s: %s. Was %.2f, should be %.2f: %s" % (
            "Credit" if diff < 0 else "Correction", no, descr, was + done, due, why or "corrected"),
            None, None, diff, line))
    if late:
        skipped.append("%d increase(s) to old invoices, %.2f, past the %d-day limit" % (len(late), sum(late), limit))
    return out


def run(dbfile, d_from, d_to, inv_date):
    for d in (d_from, d_to, inv_date):
        if date.fromisoformat(d).isoformat() != d:
            raise SystemExit("Dates have to look like 2026-03-15.")
    if not d_from <= d_to:
        raise SystemExit("The 'from' date is after the 'to' date.")
    db = sqlite3.connect(dbfile, isolation_level=None, timeout=30)
    try:
        db.execute("PRAGMA foreign_keys = ON")
        cur = db.cursor()
        if "due_amount" not in [r[1] for r in cur.execute("PRAGMA table_info(invoice_lines)")]:
            raise SystemExit("This database does not have the March 2026 patch. Run patch_dispatch.py first.")
        cur.execute("BEGIN IMMEDIATE")
        if cur.execute("PRAGMA foreign_key_check").fetchone():
            raise SystemExit("Some jobs, rates or payments do not belong to any customer or invoice. "
                             "Run test_dispatch.py to see which. No invoices were made.")
        notes = []
        grand = made = 0
        cur.execute("SELECT customer_id, name, late_bill_days, schedule_no FROM customers ORDER BY name")
        for cust_id, name, limit, schedule in cur.fetchall():
            skipped = []
            jobs = job_lines(cur, cust_id, limit, d_from, d_to, inv_date, skipped)
            fixes = correction_lines(cur, cust_id, limit, inv_date, skipped)
            if (jobs or fixes) and not schedule:
                notes.append((name, ["HELD, NOT INVOICED: %d job(s). Its billing terms are still the defaults. Key in the terms "
                                     "from the signed schedule, put the schedule number in schedule_no, and run again."
                                     % len(jobs)]))
                continue
            if skipped:
                notes.append((name, skipped))
            lines = jobs + fixes
            if not lines:
                continue
            no = next_no(cur)
            total = round(sum(r[5] for r in lines), 2)
            cur.execute(
                "INSERT INTO invoices "
                "(invoice_no, customer_id, bill_to_name, period_from, period_to, invoice_date, total) "
                "VALUES (?,?,?,?,?,?,?)", (no, cust_id, name, d_from, d_to, inv_date, total))
            inv_id = cur.lastrowid
            for (_, job, descr, mins, rate, amt, corrects) in lines:
                cur.execute(
                    "INSERT INTO invoice_lines (invoice_id, job_id, descr, minutes, rate, amount, corrects_line_id) "
                    "VALUES (?,?,?,?,?,?,?)", (inv_id, job, descr, mins, rate, amt, corrects))
                if corrects is None:
                    cur.execute("UPDATE jobs SET invoice_id = ? WHERE job_id = ?", (inv_id, job))
            grand += total
            made += 1
            print("%-9s %-42s %4d jobs %4d corrections  %10.2f%s" % (
                no, name, len(jobs), len(fixes), total, "  CREDIT" if total < 0 else ""))
        cur.execute("COMMIT")
        print("%-9s %-42s %32.2f" % ("", "Total", grand) if made else "Nothing to invoice.")
        if notes:
            print("\nNot on these invoices:")
            for name, what in notes:
                print("  " + name)
                for w in what:
                    print("    " + w)
    finally:
        if db.in_transaction:
            db.execute("ROLLBACK")
        db.close()


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    run(*sys.argv[1:5])
