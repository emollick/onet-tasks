"""
HBK300  -  Roll the hour bank and set coverage for the coming month
HBK310  -  Termination listing (members covered last month and not this month)
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

Input   hours_posted, bank_adj, prior month bank_ledger (or opening_balance)
Output  bank_ledger, HBK310 listing

Change history
  2021-11-08  RTM      Converted from AS/400 RPG (HBK300R, HBK310R)
  2022-09-19  RTM      Ledger rows for the month are rebuilt on a rerun
  2026-05-27  A.Mendez CR-2254  charge and maximum from HBK COMMON
  2026-08-24  A.Mendez CR-2291  match on number, not text
  2026-10-22           CR no. to be assigned.  Back to matching on the key as text
                       (HBK200 now stores our own form of the ID), so the
                       index is used again.  Bank is figured in whole
                       hundredths.  Charge by coverage month.  HBK310 shows
                       hundredths.
"""
import hbk_common as hc

STEP = "HBK300"

SQL_MEMBERS = "SELECT member_id, name FROM member WHERE plan_cd = ? ORDER BY member_id"

SQL_HOURS = """
    SELECT hours
      FROM hours_posted
     WHERE member_id = ?
       AND run_month = ?
"""

SQL_ADJ = "SELECT hours FROM bank_adj WHERE member_id = ? AND run_month = ?"

SQL_PRIOR = "SELECT closing, covered FROM bank_ledger WHERE member_id = ? AND run_month = ?"

SQL_OPENING = "SELECT hours, covered FROM opening_balance WHERE member_id = ?"

SQL_LEDGER = """
    INSERT INTO bank_ledger
           (run_month, member_id, opening, credited, adjusted, available, charged, covered, closing)
    VALUES (?,?,?,?,?,?,?,?,?)
"""


def prior_bank(con, member_id, run_month):
    row = con.execute(SQL_PRIOR, (member_id, hc.add_months(run_month, -1))).fetchone()
    if row:
        return row["closing"], row["covered"]
    row = con.execute(SQL_OPENING, (member_id,)).fetchone()
    return (row["hours"], row["covered"]) if row else (0.0, 0)


def total(rows):
    """Sum in whole hundredths."""
    return sum(hc.hundredths(r["hours"]) for r in rows)


def roll(opening, credited, adjusted, charge, maximum):
    """One member, one month, all in whole hundredths.
    Returns available, charged, covered, closing."""
    available = opening + credited + adjusted
    if available >= charge:
        charged, covered = charge, 1
    else:
        charged, covered = 0, 0
    closing = min(available - charged, maximum)
    return available, charged, covered, closing


def run(con, run_month, plan_cd):
    started = hc.stamp()
    attempt = hc.next_attempt(con, run_month, plan_cd, STEP)
    cover = hc.coverage_month(run_month)
    charge_hours, max_hours = hc.charge_for(cover)
    charge, maximum = hc.hundredths(charge_hours), hc.hundredths(max_hours)
    hc.msg(STEP, f"PLAN {plan_cd} RUN {run_month} COVERAGE MONTH {cover}")

    con.execute("DELETE FROM bank_ledger WHERE run_month = ? AND member_id IN "
                "(SELECT member_id FROM member WHERE plan_cd = ?)", (run_month, plan_cd))

    members = con.execute(SQL_MEMBERS, (plan_cd,)).fetchall()
    terms, n_cov = [], 0
    for m in members:
        mid = m["member_id"]
        opening, was_covered = prior_bank(con, mid, run_month)
        opening = hc.hundredths(opening)
        credited = total(con.execute(SQL_HOURS, (mid, run_month)))
        adjusted = total(con.execute(SQL_ADJ, (mid, run_month)))
        available, charged, covered, closing = roll(opening, credited, adjusted, charge, maximum)
        con.execute(SQL_LEDGER, (run_month, mid, opening / 100, credited / 100, adjusted / 100,
                                 available / 100, charged / 100, covered, closing / 100))
        n_cov += covered
        if was_covered and not covered:
            terms.append((mid, m["name"], opening / 100, credited / 100, adjusted / 100, available / 100))
    con.commit()

    hc.msg(STEP, f"MEMBERS ROLLED {len(members):>8,}")
    hc.msg(STEP, f"COVERED        {n_cov:>8,}")
    hc.msg(STEP, f"NOT COVERED    {len(members) - n_cov:>8,}")
    hc.msg(STEP, f"TERMINATIONS   {len(terms):>8,}   SEE HBK310")
    hc.msg(STEP, "ENDED RC=0000")
    hc.log_step(con, run_month, plan_cd, STEP, attempt, started, 0,
                f"MEMBERS {len(members)} COVERED {n_cov} TERM {len(terms)}")
    list_terms(run_month, plan_cd, cover, charge_hours, terms)
    return 0


def list_terms(run_month, plan_cd, cover, charge_hours, terms):
    page = 0
    for i, (mid, name, opening, credited, adjusted, available) in enumerate(terms):
        if i % 45 == 0:
            page += 1
            hc.say("\f")
            hc.say(f"HBK310              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE {page:>3}")
            hc.say(f"RUN {run_month}         PLAN {plan_cd}  TERMINATIONS EFFECTIVE {cover}-01         {hc.now():%m/%d/%Y}")
            hc.say()
            hc.say(" MEMBER   NAME                      OPENING   REPORTED  ADJUSTED  AVAILABLE   CHARGE")
            hc.say(" -------  ------------------------  --------  --------  --------  ---------  -------")
        hc.say(f" {mid}  {name:<24.24}  {opening:8.2f}  {credited:8.2f}  {adjusted:8.2f}"
               f"  {available:9.2f}  {charge_hours:7.2f}")
    hc.say()
    hc.say(f" TOTAL TERMINATIONS {len(terms):,}")
    hc.say()
