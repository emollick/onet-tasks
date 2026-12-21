"""
HBK REPAIR  -  put a plan's 2026 hour bank right, from the report lines up
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

    Trial, on a copy (the source is opened read only):
      python hbk_repair.py HBANK.db 14 2026-10 --out HBANK_fixed.db

    For real, after the trial has been looked at and HBANK.db backed up:
      python hbk_repair.py HBANK.db 14 2026-10 --in-place

Run it with the 2026-10-22 versions of hbk_common, hbk200_post, hbk300_bank and
hbk400_control in the same folder.  It can be run again; the second time it
finds nothing to change.  If it is stopped part way, run it again.

What it does
  1  Every report line received since the certified opening balances goes in one
     place, once, under the run its receipt date puts it in (guide 3.2, 4.4-4.6).
     Lines already right are not touched.
  2  Pay stub credits whose hours are now credited from an employer report are
     taken out in full, in the run they were entered in (guide 5.1).  The credit
     is not deleted; an equal and opposite entry is added to BANK_ADJ.
     A credit whose note cannot be read is left standing and listed.
  3  HBK300 and HBK400 are run again for every month through the run named.

It does not touch MEMBER, OPENING_BALANCE, REPORT_BATCH or REPORT_LINE.

Files written next to the database:
  <name>_repair_log.csv    one row for each line moved and each credit reversed
  <name>_repair_print.txt  HBK300, HBK310 and HBK400 output for every month

Return code  0 all months in balance   4 in balance, something to look at by hand
             8 a month is out of balance   12 stopped

Change history
  2026-10-22           CR no. to be assigned.  New
"""
import argparse
import contextlib
import csv
import os
import re
import sqlite3
import sys

import hbk_common as hc
import hbk200_post
import hbk300_bank
import hbk400_control

FILES = {"H": ("hours_posted", "post_id"), "R": ("recip_hours", "recip_id"), "S": ("suspense", "susp_id")}
NAMES = {"H": "HOURS FILE", "R": "TRAVELER FILE", "S": "SUSPENSE", "-": "NOT PLACED"}
LOG_HEAD = ["action", "member_or_traveler_id", "id_as_received", "employer_no", "work_month", "hours",
            "batch_id", "line_no", "file_before", "run_before", "file_after", "run_after", "reason"]


def run_of(received_at, first, last):
    """The run a report belongs to: the first whose cutoff it beats."""
    r = first
    while r <= last:
        if received_at < hc.cutoff_utc(r):
            return r
        r = hc.add_months(r, 1)
    return None                                     # a later run will take it


def fix_lines(con, plan, first, last, log):
    """Step 1.  Returns lines that have to be looked at by hand."""
    review = []
    members = {r[0] for r in con.execute("SELECT member_id FROM member")}
    now = {}
    for f, (table, key) in FILES.items():
        for r in con.execute(f"""SELECT {key} AS k, run_month, batch_id, line_no FROM {table}
                                  WHERE batch_id IN (SELECT batch_id FROM report_batch WHERE plan_cd = ?)
                                  ORDER BY {key}""", (plan,)):
            now.setdefault((r["batch_id"], r["line_no"]), []).append((f, r["run_month"], r["k"]))
    lines = con.execute("""SELECT r.*, b.employer_no,
                                  strftime('%Y-%m-%dT%H:%M:%SZ', b.received_at) AS got
                             FROM report_batch b JOIN report_line r ON r.batch_id = b.batch_id
                            WHERE b.plan_cd = ? ORDER BY b.received_at, r.batch_id, r.line_no""",
                        (plan,)).fetchall()
    certified = hc.cutoff_utc(hc.add_months(first, -1))
    attempts = {}
    for r in lines:
        where = now.get((r["batch_id"], r["line_no"]), [])
        if r["got"] < certified:
            # Already in the certified balance.  Nothing here should be in a 2026 run.
            if any(run >= first for _, run, _ in where):
                review.append(f"BATCH {r['batch_id']} LINE {r['line_no']}: received before the certified "
                              f"cutoff but posted in a 2026 run.  Not changed.")
            continue
        run = run_of(r["got"], first, last)
        if run is None:
            if where:
                review.append(f"BATCH {r['batch_id']} LINE {r['line_no']}: belongs to a run after {last} "
                              f"but is already posted.  Not changed.")
            continue
        mid = hc.clean_id(r["member_id"])
        want = "R" if hc.is_traveler(mid) else "H" if mid in members else "S"

        keep = next((w for w in where if w[:2] == (want, run)), None)
        if keep and len(where) == 1:
            continue
        for f, old_run, k in where:
            if (f, old_run, k) != keep:
                con.execute(f"DELETE FROM {FILES[f][0]} WHERE {FILES[f][1]} = ?", (k,))
        if not keep:
            if run not in attempts:
                attempts[run] = hc.next_attempt(con, run, plan, "HBK200")
            tail = (r["employer_no"], r["work_month"], r["hours"], r["batch_id"], r["line_no"])
            sql = {"H": hbk200_post.SQL_POST, "R": hbk200_post.SQL_RECIP, "S": hbk200_post.SQL_SUSPENSE}[want]
            con.execute(sql, (run, attempts[run], r["member_id"] if want == "S" else mid) + tail)

        why = []
        if not where:
            why.append("RECEIVED IN TIME, NEVER PLACED")
        if len(where) > 1:
            why.append("POSTED TWICE BY A RESTART")
        if where and all(w[0] == "S" for w in where) and want == "H":
            why.append("MEMBER ID WITHOUT LEADING ZEROS OR WITH A TRAILING BLANK")
        if any(w[0] == "H" for w in where) and want == "R":
            why.append("TRAVELER HOURS PUT IN A MEMBER'S BANK")
        if where and all(w[1] != run for w in where):
            why.append("RECEIVED THE EVENING OF THE 15TH, POSTED A RUN LATE")
        log.append(["LINE", mid, r["member_id"], r["employer_no"], r["work_month"], f"{r['hours']:.2f}",
                    r["batch_id"], r["line_no"],
                    " + ".join(NAMES[w[0]] for w in where) or NAMES["-"], " + ".join(w[1] for w in where),
                    NAMES[want], run, "; ".join(why) or "OTHER"])
    for run, att in attempts.items():
        t = hc.stamp()
        hc.log_step(con, run, plan, "HBK200", att, t, 0, "HBK REPAIR - LINES PUT RIGHT, SEE REPAIR LOG")
    return review


def read_stub(con, note):
    """Employer, work month and job (or None) from the note on a stub credit."""
    job = re.search(r"\bjob\s+(\w+)", note or "", re.I)
    rest = note.replace(job.group(0), " ") if job else (note or "")
    emps = {e for e in re.findall(r"(?<![\d./])(\d{4})(?![\d./])", rest)
            if con.execute("SELECT 1 FROM employer WHERE employer_no = ?", (e,)).fetchone()}
    months = set(re.findall(r"(?<![\d/])(0[1-9]|1[0-2])/(\d\d)(?![\d/])", rest))
    if len(emps) != 1 or len(months) != 1:
        return None
    (mm, yy), = months
    return emps.pop(), f"20{yy}-{mm}", job.group(1) if job else None


def fix_stubs(con, plan, last, log):
    """Step 2.  Returns credits that have to be looked at by hand."""
    review = []
    done = {int(m.group(1)) for r in con.execute("SELECT note FROM bank_adj WHERE note LIKE 'REVERSES ADJ %'")
            for m in [re.match(r"REVERSES ADJ (\d+)", r["note"])] if m}
    for a in con.execute("""SELECT a.* FROM bank_adj a JOIN member m ON m.member_id = a.member_id
                             WHERE m.plan_cd = ? AND a.reason_cd = 'STB' AND a.run_month <= ?
                               AND COALESCE(a.note,'') NOT LIKE 'REVERSES ADJ %'
                             ORDER BY a.adj_id""", (plan, last)).fetchall():
        if a["adj_id"] in done:
            continue
        key = read_stub(con, a["note"])
        if key is None:
            review.append(f"STUB CREDIT {a['adj_id']} MEMBER {a['member_id']}: cannot read employer and work "
                          f"month from the note.  Left standing.  \"{a['note']}\"")
            continue
        emp, month, job = key
        hit = con.execute("""SELECT h.batch_id, SUM(h.hours) AS hrs
                               FROM hours_posted h JOIN report_line r USING (batch_id, line_no)
                              WHERE h.member_id = ? AND h.employer_no = ? AND h.work_month = ?
                                AND h.run_month <= ? AND (? IS NULL OR r.job_no = ?)
                              GROUP BY h.batch_id""",
                          (a["member_id"], emp, month, last, job, job)).fetchall()
        if not hit:
            continue                                # no report for those hours: the stub stands
        batches = ", ".join(h["batch_id"] for h in hit)
        hrs = sum(h["hrs"] for h in hit)
        con.execute("""INSERT INTO bank_adj (member_id, run_month, hours, reason_cd, note, entered_by, entered_on)
                       VALUES (?,?,?,'STB',?,'REPAIR',?)""",
                    (a["member_id"], a["run_month"], -a["hours"],
                     f"REVERSES ADJ {a['adj_id']} - {hrs:.2f} hrs reported by {emp} for {month}, batch {batches}",
                     hc.stamp()[:10]))
        log.append(["STUB CREDIT REVERSED", a["member_id"], a["member_id"], emp, month, f"{-a['hours']:.2f}",
                    batches, "", f"BANK_ADJ {a['adj_id']}", a["run_month"], "BANK_ADJ REVERSAL", a["run_month"],
                    f"REPORT GOVERNS, {hrs:.2f} HOURS REPORTED"])
    con.commit()
    return review


def main(argv=None):
    ap = argparse.ArgumentParser(description="Put a plan's 2026 hour bank right")
    ap.add_argument("db")
    ap.add_argument("plan_cd")
    ap.add_argument("last_run", help="last run to put right, YYYY-MM")
    how = ap.add_mutually_exclusive_group(required=True)
    how.add_argument("--out", help="make a corrected copy here and leave DB alone")
    how.add_argument("--in-place", action="store_true", help="correct DB itself; back it up first")
    a = ap.parse_args(argv)

    target = a.db
    if not os.path.exists(a.db):
        sys.exit(f"{a.db} not found")
    if a.out:
        if os.path.exists(a.out):
            sys.exit(f"{a.out} is already there; name a new file")
        src = sqlite3.connect(f"file:{os.path.abspath(a.db)}?mode=ro", uri=True)
        dst = sqlite3.connect(a.out)
        src.backup(dst)
        src.close()
        dst.close()
        target = a.out

    con = hc.open_db(target)
    opening = con.execute("SELECT COUNT(*), SUM(hours), SUM(covered) FROM opening_balance").fetchone()
    as_of = con.execute("SELECT MAX(as_of) FROM opening_balance").fetchone()[0]
    first = hc.add_months(as_of[:7], 1)

    log, base = [], os.path.splitext(target)[0]
    try:
        review = fix_lines(con, a.plan_cd, first, a.last_run, log)
        review += fix_stubs(con, a.plan_cd, a.last_run, log)
    except Exception:
        con.rollback()
        raise
    with open(base + "_repair_log.csv", "w", newline="") as fh:
        w = csv.writer(fh)
        w.writerow(LOG_HEAD)
        w.writerows(log)

    worst, results = 0, []
    with open(base + "_repair_print.txt", "w") as fh, contextlib.redirect_stdout(fh):
        run = first
        while run <= a.last_run:
            hbk300_bank.run(con, run, a.plan_cd)
            rc = hbk400_control.run(con, run, a.plan_cd)
            worst = max(worst, rc)
            results.append((run, con.execute(
                """SELECT SUM(l.covered), SUM(l.closing) FROM bank_ledger l JOIN member m USING (member_id)
                    WHERE l.run_month = ? AND m.plan_cd = ?""", (run, a.plan_cd)).fetchone(), rc))
            run = hc.add_months(run, 1)
    same = opening == con.execute("SELECT COUNT(*), SUM(hours), SUM(covered) FROM opening_balance").fetchone()

    hc.say(f"HBK REPAIR  PLAN {a.plan_cd}  RUNS {first} THRU {a.last_run}  ON {target}")
    tally = {}
    for row in log:
        k = row[-1] if row[0] == "LINE" else "PAY STUB CREDIT REVERSED, REPORT GOVERNS"
        n, h = tally.get(k, (0, 0.0))
        tally[k] = (n + 1, h + float(row[5]))
    for k, (n, h) in tally.items():
        hc.say(f"   {n:>6,}  {h:>12,.2f} HOURS   {k}")
    if not log:
        hc.say("   NOTHING TO CHANGE")
    for run, (cov, cls), rc in results:
        hc.say(f"   RUN {run}   COVERED {cov:>6,}   CLOSING BANK {cls:>14,.2f}   "
               + ("IN BALANCE" if rc == 0 else "*** OUT OF BALANCE ***"))
    hc.say("   OPENING BALANCES " + ("NOT CHANGED" if same else "*** CHANGED ***"))
    if review:
        hc.say("   TO BE LOOKED AT BY HAND:")
        for t in review:
            hc.say("     " + t)
    con.close()
    return max(worst, 4 if review else 0, 0 if same else 12)


if __name__ == "__main__":
    sys.exit(main())
