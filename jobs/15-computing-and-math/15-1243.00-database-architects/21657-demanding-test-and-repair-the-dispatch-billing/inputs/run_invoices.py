"""run_invoices.py - twice-monthly invoice run
BM  4/2024

    python run_invoices.py  dispatch.db  2026-02-16  2026-02-28  2026-03-02
                            (db)         (from)      (to)        (invoice date)

Picks up every finished job through the 'to' date that isn't on an invoice yet,
so anything that missed the last run goes on this one. 'from' is only printed
on the invoice.
"""
import sqlite3
import sys


def next_no(cur):
    cur.execute("SELECT MAX(invoice_no) FROM invoices")
    last = cur.fetchone()[0]
    return "BSL-%d" % (int(last.split("-")[1]) + 1)


def run(dbfile, d_from, d_to, inv_date):
    db = sqlite3.connect(dbfile)
    cur = db.cursor()
    cur.execute("SELECT customer_id, name FROM customers ORDER BY name")
    for cust_id, name in cur.fetchall():
        cur.execute(
            "SELECT b.job_id, b.start_ts, b.bill_min, b.hourly, b.prem_pct, b.amount, "
            "       j.language, j.mode, j.site, j.patient_ref, j.status "
            "FROM v_job_billable b JOIN jobs j ON j.job_id = b.job_id "
            "WHERE b.customer_id = ? AND j.invoice_id IS NULL AND date(j.start_ts) <= ? "
            "ORDER BY b.start_ts", (cust_id, d_to))
        # no amount = rate not keyed in yet, leave it for next time
        rows = [r for r in cur.fetchall() if r[5] is not None]
        if not rows:
            continue
        no = next_no(cur)
        total = round(sum(r[5] for r in rows), 2)
        cur.execute(
            "INSERT OR REPLACE INTO invoices "
            "(invoice_no, customer_id, bill_to_name, period_from, period_to, invoice_date, total) "
            "VALUES (?,?,?,?,?,?,?)", (no, cust_id, name, d_from, d_to, inv_date, total))
        inv_id = cur.lastrowid
        for (job, start, mins, rate, prem, amt, lang, mode, site, ref, status) in rows:
            descr = "%s %s %s %s %s" % (start, lang, mode, site, ref or "")
            if status == "LCX":
                descr += " (late cancel)"
            if prem:
                descr += " +%d%%" % prem
            cur.execute(
                "INSERT INTO invoice_lines (invoice_id, job_id, descr, minutes, rate, amount) "
                "VALUES (?,?,?,?,?,?)", (inv_id, job, descr.strip(), mins, rate, amt))
            cur.execute("UPDATE jobs SET invoice_id = ? WHERE job_id = ?", (inv_id, job))
        db.commit()
        print("%s  %-45s %4d jobs  %10.2f" % (no, name, len(rows), total))
    db.close()


if __name__ == "__main__":
    run(*sys.argv[1:5])
