"""
HBK200  -  Post employer report lines to the hours file
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

Input   report_batch, report_line   (loaded through the day by HBK100)
Output  hours_posted                hours credited to a member
        recip_hours                 traveler hours, paid over to the home fund
        suspense                    ID not on file, worked by Eligibility

Change history
  2021-11-08  RTM      Converted from AS/400 RPG (HBK200R)
  2022-03-14  RTM      Restart from checkpoint
  2023-06-01  A.Mendez Traveler lines to RECIP_HOURS
  2026-08-24  A.Mendez CR-2291  match on number, not text - IDs arriving without
                       their leading zeros were going to suspense
"""
import hbk_common as hc

STEP = "HBK200"

SQL_LINES = """
    SELECT r.batch_id, r.line_no, b.employer_no, r.member_id AS raw_id,
           r.work_month, r.job_no, r.hours
      FROM report_batch b
      JOIN report_line  r ON r.batch_id = b.batch_id
     WHERE b.plan_cd = ?
       AND date(b.received_at) >  ?
       AND date(b.received_at) <= ?
     ORDER BY b.employer_no, r.batch_id, r.line_no
"""

SQL_MEMBER = """
    SELECT member_id
      FROM member
     WHERE CAST(member_id AS INTEGER) = CAST(? AS INTEGER)
"""

SQL_POST = """
    INSERT INTO hours_posted
           (run_month, attempt, member_id, employer_no, work_month, hours, batch_id, line_no)
    VALUES (?,?,?,?,?,?,?,?)
"""

SQL_RECIP = """
    INSERT INTO recip_hours
           (run_month, attempt, traveler_id, employer_no, work_month, hours, batch_id, line_no)
    VALUES (?,?,?,?,?,?,?,?)
"""

SQL_SUSPENSE = """
    INSERT INTO suspense
           (run_month, attempt, raw_id, employer_no, work_month, hours, batch_id, line_no, reason)
    VALUES (?,?,?,?,?,?,?,?,'ID NOT ON FILE')
"""


def post_one(con, run_month, attempt, rec, tally):
    raw_id = rec["raw_id"]
    tail = (rec["employer_no"], rec["work_month"], rec["hours"], rec["batch_id"], rec["line_no"])

    hit = con.execute(SQL_MEMBER, (raw_id,)).fetchone()
    if hit:
        con.execute(SQL_POST, (run_month, attempt, hit["member_id"]) + tail)
        tally["posted"] += 1
        tally["hours"] += rec["hours"]
    elif raw_id.strip().endswith("T"):
        con.execute(SQL_RECIP, (run_month, attempt, raw_id.strip()) + tail)
        tally["recip"] += 1
    else:
        con.execute(SQL_SUSPENSE, (run_month, attempt, raw_id) + tail)
        tally["suspense"] += 1


def run(con, run_month, plan_cd, restart=False):
    started = hc.stamp()
    attempt = hc.next_attempt(con, run_month, plan_cd, STEP)
    tally = {"posted": 0, "hours": 0.0, "recip": 0, "suspense": 0}

    prev_cut = hc.cutoff_date(hc.add_months(run_month, -1))
    this_cut = hc.cutoff_date(run_month)
    lines = con.execute(SQL_LINES, (plan_cd, prev_cut, this_cut)).fetchall()
    hc.msg(STEP, f"PLAN {plan_cd} RUN {run_month} ATTEMPT {attempt}")
    hc.msg(STEP, f"REPORT LINES SELECTED {len(lines):>8,}   RECEIVED AFTER {prev_cut} THRU {this_cut}")

    start_at = hc.read_checkpoint(con, run_month, plan_cd, STEP) if restart else 0
    if restart:
        hc.msg(STEP, f"RESTART - POSITIONING PAST LINE {start_at:,}")

    count = 0
    try:
        for rec in lines:
            count += 1
            if count <= start_at:
                continue
            post_one(con, run_month, attempt, rec, tally)
            if count % hc.COMMIT_EVERY == 0:
                con.commit()
            if count % hc.CHECKPOINT_EVERY == 0:
                hc.write_checkpoint(con, run_month, plan_cd, STEP, count)
                con.commit()
                hc.msg(STEP, f"CHECKPOINT AT LINE {count:,}")
        con.commit()
    except Exception as exc:
        con.rollback()
        hc.msg(STEP, f"*** ABEND AT LINE {count:,} - {exc}")
        hc.log_step(con, run_month, plan_cd, STEP, attempt, started, 12, f"LINE {count}: {exc}")
        raise

    hc.msg(STEP, f"LINES POSTED {tally['posted']:>8,}   HOURS {tally['hours']:>12,.2f}")
    hc.msg(STEP, f"TRAVELER     {tally['recip']:>8,}")
    hc.msg(STEP, f"SUSPENSE     {tally['suspense']:>8,}")
    hc.msg(STEP, "ENDED RC=0000")
    hc.log_step(con, run_month, plan_cd, STEP, attempt, started, 0,
                f"POSTED {tally['posted']} RECIP {tally['recip']} SUSPENSE {tally['suspense']}")
    return 0

