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
  2026-10-22           CR no. to be assigned.  Replaces the CR-2291 match: the ID is put
                       in our form first, then looked up as text on the key.
                       Travelers are taken out before the member lookup.
                       A line already placed is never placed again, so a
                       restart or a rerun is safe.  Cutoff is New York time.
"""
import hbk_common as hc

STEP = "HBK200"

SQL_LINES = """
    SELECT r.batch_id, r.line_no, b.employer_no, r.member_id AS raw_id,
           r.work_month, r.job_no, r.hours
      FROM report_batch b
      JOIN report_line  r ON r.batch_id = b.batch_id
     WHERE b.plan_cd = ?
       AND datetime(b.received_at) >= datetime(?)
       AND datetime(b.received_at) <  datetime(?)
     ORDER BY b.employer_no, r.batch_id, r.line_no
"""

SQL_MEMBER = """
    SELECT member_id
      FROM member
     WHERE member_id = ?
"""

# Lines of this plan's batches that are already in one of the three files.
SQL_PLACED = """
    SELECT batch_id, line_no FROM hours_posted
     WHERE batch_id IN (SELECT batch_id FROM report_batch WHERE plan_cd = :plan)
    UNION
    SELECT batch_id, line_no FROM recip_hours
     WHERE batch_id IN (SELECT batch_id FROM report_batch WHERE plan_cd = :plan)
    UNION
    SELECT batch_id, line_no FROM suspense
     WHERE batch_id IN (SELECT batch_id FROM report_batch WHERE plan_cd = :plan)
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
    member_id = hc.clean_id(raw_id)
    tail = (rec["employer_no"], rec["work_month"], rec["hours"], rec["batch_id"], rec["line_no"])

    # Guide 4.4: a traveler number has no connection with our member numbers,
    # so it is set aside before anything is looked up.
    if hc.is_traveler(member_id):
        con.execute(SQL_RECIP, (run_month, attempt, member_id) + tail)
        tally["recip"] += 1
    elif con.execute(SQL_MEMBER, (member_id,)).fetchone():
        con.execute(SQL_POST, (run_month, attempt, member_id) + tail)
        tally["posted"] += 1
        tally["hours"] += rec["hours"]
    else:
        con.execute(SQL_SUSPENSE, (run_month, attempt, raw_id) + tail)
        tally["suspense"] += 1


def run(con, run_month, plan_cd, restart=False):
    started = hc.stamp()
    attempt = hc.next_attempt(con, run_month, plan_cd, STEP)
    tally = {"posted": 0, "hours": 0.0, "recip": 0, "suspense": 0}

    prev_month = hc.add_months(run_month, -1)
    lines = con.execute(SQL_LINES, (plan_cd, hc.cutoff_utc(prev_month),
                                    hc.cutoff_utc(run_month))).fetchall()
    placed = {(r["batch_id"], r["line_no"]) for r in con.execute(SQL_PLACED, {"plan": plan_cd})}
    todo = [r for r in lines if (r["batch_id"], r["line_no"]) not in placed]

    hc.msg(STEP, f"PLAN {plan_cd} RUN {run_month} ATTEMPT {attempt}" + ("   RESTART" if restart else ""))
    hc.msg(STEP, f"REPORT LINES SELECTED {len(lines):>8,}   RECEIVED AFTER "
                 f"{hc.cutoff_date(prev_month)} THRU {hc.cutoff_date(run_month)} NEW YORK TIME")
    if len(todo) < len(lines):
        hc.msg(STEP, f"ALREADY PLACED, SKIPPED {len(lines) - len(todo):>6,}")

    # The checkpoint is a progress mark only.  What is left to do is worked out
    # from the files, never from a line position: reports keyed between two
    # attempts move every position after them.
    count = 0
    try:
        for rec in todo:
            count += 1
            post_one(con, run_month, attempt, rec, tally)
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

