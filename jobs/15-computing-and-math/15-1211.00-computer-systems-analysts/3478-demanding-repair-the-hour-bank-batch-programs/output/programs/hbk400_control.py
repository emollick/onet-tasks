"""
HBK400  -  Hour bank control report
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

Last step of the run.  Production Control releases the coverage file on
IN BALANCE.

The run is in balance only when every check on the report is clean.  The checks
start from what the contractors sent (report_batch, report_line), not from what
HBK200 posted, and cover every run since the certified opening balances.

Change history
  2021-11-08  RTM      Converted from AS/400 RPG (HBK400R)
  2023-06-01  A.Mendez Traveler and suspense counts added at the foot
  2026-10-22           CR no. to be assigned.  The old report compared the hours
                       file with the ledger HBK300 builds from it, so an error in
                       HBK200 balanced.  Now proved back to the report lines.
"""
import hbk_common as hc

STEP = "HBK400"

# Every place a line of this plan's batches has been put.  Built once, then
# indexed, so the hours file is read one time only.
SQL_PLACED = """
    CREATE TEMP TABLE placed AS
    SELECT 'H' AS file, run_month, batch_id, line_no, hours FROM hours_posted
     WHERE batch_id IN (SELECT batch_id FROM report_batch WHERE plan_cd = :plan)
    UNION ALL
    SELECT 'R', run_month, batch_id, line_no, hours FROM recip_hours
     WHERE batch_id IN (SELECT batch_id FROM report_batch WHERE plan_cd = :plan)
    UNION ALL
    SELECT 'S', run_month, batch_id, line_no, hours FROM suspense
     WHERE batch_id IN (SELECT batch_id FROM report_batch WHERE plan_cd = :plan)
"""

# Report lines received from :since up to this run's cutoff; this_run = 1 when
# received in this run's own window.
SQL_DUE = """
    CREATE TEMP TABLE due AS
    SELECT r.batch_id, r.line_no, r.member_id AS raw_id, r.hours,
           datetime(b.received_at) >= datetime(:prev) AS this_run
      FROM report_batch b JOIN report_line r ON r.batch_id = b.batch_id
     WHERE b.plan_cd = :plan
       AND datetime(b.received_at) >= datetime(:since)
       AND datetime(b.received_at) <  datetime(:cut)
"""


def one(con, sql, args=()):
    return con.execute(sql, args).fetchone()


def build(con, run_month, plan_cd):
    """Work tables for the checks.  Opening balances are certified through the
    December cutoff, so reports are proved from there forward."""
    as_of = one(con, "SELECT MAX(as_of) AS d FROM opening_balance")["d"]
    for t in ("placed", "due"):
        con.execute(f"DROP TABLE IF EXISTS temp.{t}")
    con.execute(SQL_PLACED, {"plan": plan_cd})
    con.execute("CREATE INDEX temp.ix_placed ON placed (batch_id, line_no)")
    con.execute(SQL_DUE, {"plan": plan_cd, "since": hc.cutoff_utc(as_of[:7]),
                          "prev": hc.cutoff_utc(hc.add_months(run_month, -1)),
                          "cut": hc.cutoff_utc(run_month)})
    con.execute("CREATE INDEX temp.ix_due ON due (batch_id, line_no)")


def line_checks(con, run_month, plan_cd):
    n = lambda sql, args=(): one(con, sql, args)[0]
    missing = """SELECT COUNT(*) FROM due d WHERE this_run = ? AND NOT EXISTS
                 (SELECT 1 FROM placed p WHERE p.batch_id = d.batch_id AND p.line_no = d.line_no)"""
    return [
        ("LINES RECEIVED FOR THIS RUN AND NOT PLACED", n(missing, (1,))),
        ("LINES RECEIVED FOR AN EARLIER RUN AND NOT PLACED", n(missing, (0,))),
        ("LINES PLACED MORE THAN ONCE", n(
            """SELECT COUNT(*) FROM (SELECT 1 FROM due d JOIN placed p USING (batch_id, line_no)
                                      GROUP BY d.batch_id, d.line_no HAVING COUNT(*) > 1)""")),
        ("LINES OF THIS RUN PLACED UNDER ANOTHER RUN", n(
            """SELECT COUNT(*) FROM due d JOIN placed p USING (batch_id, line_no)
                WHERE d.this_run = 1 AND p.run_month <> ?""", (run_month,))),
        ("LINES OF ANOTHER RUN PLACED UNDER THIS RUN", n(
            """SELECT COUNT(*) FROM placed p WHERE p.run_month = ? AND NOT EXISTS
                 (SELECT 1 FROM due d WHERE d.this_run = 1
                     AND d.batch_id = p.batch_id AND d.line_no = p.line_no)""", (run_month,))),
        ("TRAVELER LINES ON THE HOURS FILE", n(
            """SELECT COUNT(*) FROM due d JOIN placed p USING (batch_id, line_no)
                WHERE p.file = 'H' AND UPPER(TRIM(d.raw_id)) LIKE '%T'""")),
        ("BATCHES NOT AGREEING WITH THEIR OWN TOTALS", n(
            """SELECT COUNT(*) FROM report_batch b
                WHERE b.plan_cd = :plan
                  AND datetime(b.received_at) >= datetime(:prev) AND datetime(b.received_at) < datetime(:cut)
                  AND (b.line_count  <> (SELECT COUNT(*) FROM report_line r WHERE r.batch_id = b.batch_id)
                   OR ABS(b.total_hours - (SELECT COALESCE(SUM(r.hours),0) FROM report_line r
                                            WHERE r.batch_id = b.batch_id)) > 0.005)""",
            {"plan": plan_cd, "prev": hc.cutoff_utc(hc.add_months(run_month, -1)),
             "cut": hc.cutoff_utc(run_month)})),
    ]


def bank_checks(con, run_month, plan_cd):
    """Every member's ledger row, worked again from its parts in hundredths."""
    charge = hc.hundredths(hc.charge_for(hc.coverage_month(run_month))[0])
    maximum = hc.hundredths(hc.charge_for(hc.coverage_month(run_month))[1])
    rows = con.execute(
        """SELECT m.member_id, l.member_id AS led, l.opening, l.credited, l.adjusted, l.available,
                  l.charged, l.covered, l.closing,
                  COALESCE(p.closing, o.hours, 0) AS prior,
                  (SELECT COALESCE(SUM(h.hours),0) FROM hours_posted h
                    WHERE h.member_id = m.member_id AND h.run_month = :run) AS posted
             FROM member m
             LEFT JOIN bank_ledger l ON l.member_id = m.member_id AND l.run_month = :run
             LEFT JOIN bank_ledger p ON p.member_id = m.member_id AND p.run_month = :prev
             LEFT JOIN opening_balance o ON o.member_id = m.member_id
            WHERE m.plan_cd = :plan""",
        {"run": run_month, "prev": hc.add_months(run_month, -1), "plan": plan_cd}).fetchall()
    c = hc.hundredths
    no_row = opening = hours = cover = 0
    for r in rows:
        if r["led"] is None:
            no_row += 1
            continue
        opening += c(r["opening"]) != c(r["prior"])
        hours += c(r["credited"]) != c(r["posted"])
        avail = c(r["opening"]) + c(r["credited"]) + c(r["adjusted"])
        covered = int(avail >= charge)
        cover += (r["covered"] != covered or c(r["charged"]) != charge * covered
                  or c(r["closing"]) != min(avail - charge * covered, maximum))
    return [
        ("MEMBERS WITH NO LEDGER ROW", no_row),
        ("OPENING BANK NOT THE CLOSING BANK OF LAST RUN", opening),
        ("LEDGER HOURS NOT AGREEING WITH HOURS FILE", hours),
        ("COVERAGE, CHARGE OR CLOSING NOT PER THE RULES", cover),
    ]


def suspense_on_file(con, plan_cd):
    """Information only: lines still in suspense whose ID is on the member file."""
    members = {r[0] for r in con.execute("SELECT member_id FROM member")}
    return sum(hc.clean_id(r[0]) in members for r in con.execute(
        """SELECT d.raw_id FROM due d JOIN placed p USING (batch_id, line_no) WHERE p.file = 'S'"""))


def run(con, run_month, plan_cd):
    started = hc.stamp()
    attempt = hc.next_attempt(con, run_month, plan_cd, STEP)
    build(con, run_month, plan_cd)

    due = one(con, "SELECT COUNT(*) AS n, COALESCE(SUM(hours),0) AS hrs FROM due WHERE this_run = 1")
    put = {f: one(con, "SELECT COUNT(*) AS n, COALESCE(SUM(hours),0) AS hrs FROM placed "
                       "WHERE file = ? AND run_month = ?", (f, run_month)) for f in "HRS"}
    ledger = one(con, """SELECT COUNT(*) AS n, COALESCE(SUM(l.credited),0) AS hrs,
                                COALESCE(SUM(l.adjusted),0) AS adj,
                                COALESCE(SUM(l.charged),0) AS chg,
                                COALESCE(SUM(l.opening),0) AS opn,
                                COALESCE(SUM(l.closing),0) AS cls,
                                COALESCE(SUM(l.covered),0) AS cov
                           FROM bank_ledger l JOIN member m ON m.member_id = l.member_id
                          WHERE l.run_month = ? AND m.plan_cd = ?""", (run_month, plan_cd))
    n_diff = due["n"] - sum(p["n"] for p in put.values())
    h_diff = due["hrs"] - sum(p["hrs"] for p in put.values())
    if abs(h_diff) < 0.005:
        h_diff = 0.0

    checks = line_checks(con, run_month, plan_cd) + bank_checks(con, run_month, plan_cd)
    bad = [c for c in checks if c[1]]
    ok = not bad and n_diff == 0 and h_diff == 0.0

    hc.say("\f")
    hc.say("HBK400              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE   1")
    hc.say(f"RUN {run_month}         PLAN {plan_cd}  HOUR BANK CONTROL REPORT               {hc.now():%m/%d/%Y}")
    hc.say()
    hc.say(f"   RECEIVED      LINES {due['n']:>9,}     HOURS {due['hrs']:>14,.2f}")
    for f, name in (("H", "HOURS FILE   "), ("R", "TRAVELER     "), ("S", "SUSPENSE     ")):
        hc.say(f"   {name} LINES {put[f]['n']:>9,}     HOURS {put[f]['hrs']:>14,.2f}")
    hc.say(f"   DIFFERENCE    LINES {n_diff:>9,}     HOURS {h_diff:>14,.2f}")
    hc.say()
    hc.say(f"   OPENING BANK  {ledger['opn']:>14,.2f}")
    hc.say(f"   HOURS         {ledger['hrs']:>14,.2f}")
    hc.say(f"   ADJUSTMENTS   {ledger['adj']:>14,.2f}")
    hc.say(f"   CHARGED       {ledger['chg']:>14,.2f}")
    hc.say(f"   CLOSING BANK  {ledger['cls']:>14,.2f}")
    hc.say(f"   LEDGER ROWS   {ledger['n']:>11,}")
    hc.say(f"   COVERED       {ledger['cov']:>11,}")
    hc.say()
    for text, count in checks:
        hc.say(f"   {text:<50} {count:>7,}" + ("   <<<" if count else ""))
    hc.say()
    hc.say(f"   FOR ELIGIBILITY - IN SUSPENSE, MEMBER IS ON FILE   {suspense_on_file(con, plan_cd):>7,}")
    hc.say()
    hc.say("   " + ("IN BALANCE" if ok else "*** OUT OF BALANCE - DO NOT RELEASE THE COVERAGE FILE ***"))
    hc.say()
    rc = 0 if ok else 8
    hc.msg(STEP, f"ENDED RC={rc:04d}")
    hc.log_step(con, run_month, plan_cd, STEP, attempt, started, rc,
                "IN BALANCE" if ok else "OUT OF BALANCE " + "; ".join(f"{t} {n}" for t, n in bad))
    return rc
