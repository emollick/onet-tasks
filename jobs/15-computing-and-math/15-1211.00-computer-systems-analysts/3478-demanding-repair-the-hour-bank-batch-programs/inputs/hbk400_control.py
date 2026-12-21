"""
HBK400  -  Hour bank control report
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

Last step of the run.  Production Control releases the coverage file on
IN BALANCE.

Change history
  2021-11-08  RTM      Converted from AS/400 RPG (HBK400R)
  2023-06-01  A.Mendez Traveler and suspense counts added at the foot
"""
import hbk_common as hc

STEP = "HBK400"


def one(con, sql, args):
    return con.execute(sql, args).fetchone()


def run(con, run_month, plan_cd):
    started = hc.stamp()
    attempt = hc.next_attempt(con, run_month, plan_cd, STEP)

    posted = one(con, """SELECT COUNT(*) AS n, COALESCE(SUM(h.hours),0) AS hrs
                           FROM hours_posted h JOIN member m ON m.member_id = h.member_id
                          WHERE h.run_month = ? AND m.plan_cd = ?""", (run_month, plan_cd))
    ledger = one(con, """SELECT COUNT(*) AS n, COALESCE(SUM(l.credited),0) AS hrs,
                                COALESCE(SUM(l.adjusted),0) AS adj,
                                COALESCE(SUM(l.charged),0) AS chg,
                                COALESCE(SUM(l.opening),0) AS opn,
                                COALESCE(SUM(l.closing),0) AS cls
                           FROM bank_ledger l JOIN member m ON m.member_id = l.member_id
                          WHERE l.run_month = ? AND m.plan_cd = ?""", (run_month, plan_cd))
    recip = one(con, """SELECT COUNT(*) AS n, COALESCE(SUM(x.hours),0) AS hrs
                          FROM recip_hours x JOIN report_batch b ON b.batch_id = x.batch_id
                         WHERE x.run_month = ? AND b.plan_cd = ?""", (run_month, plan_cd))
    susp = one(con, """SELECT COUNT(*) AS n, COALESCE(SUM(x.hours),0) AS hrs
                         FROM suspense x JOIN report_batch b ON b.batch_id = x.batch_id
                        WHERE x.run_month = ? AND b.plan_cd = ?""", (run_month, plan_cd))

    diff = posted["hrs"] - ledger["hrs"]
    ok = abs(diff) < 0.5

    hc.say("\f")
    hc.say("HBK400              KNICKERBOCKER ALLIED CRAFTS BENEFIT FUNDS            PAGE   1")
    hc.say(f"RUN {run_month}         PLAN {plan_cd}  HOUR BANK CONTROL REPORT               {hc.now():%m/%d/%Y}")
    hc.say()
    hc.say(f"   HOURS FILE    LINES {posted['n']:>9,}     HOURS {posted['hrs']:>14,.2f}")
    hc.say(f"   BANK LEDGER   ROWS  {ledger['n']:>9,}     HOURS {ledger['hrs']:>14,.2f}")
    hc.say(f"   DIFFERENCE                           {diff:>14,.2f}     "
           + ("IN BALANCE" if ok else "*** OUT OF BALANCE ***"))
    hc.say()
    hc.say(f"   OPENING BANK  {ledger['opn']:>14,.2f}")
    hc.say(f"   ADJUSTMENTS   {ledger['adj']:>14,.2f}")
    hc.say(f"   CHARGED       {ledger['chg']:>14,.2f}")
    hc.say(f"   CLOSING BANK  {ledger['cls']:>14,.2f}")
    hc.say()
    hc.say(f"   TRAVELER      LINES {recip['n']:>9,}     HOURS {recip['hrs']:>14,.2f}")
    hc.say(f"   SUSPENSE      LINES {susp['n']:>9,}     HOURS {susp['hrs']:>14,.2f}")
    hc.say()
    rc = 0 if ok else 8
    hc.msg(STEP, f"ENDED RC={rc:04d}")
    hc.log_step(con, run_month, plan_cd, STEP, attempt, started, rc,
                "IN BALANCE" if ok else f"OUT OF BALANCE {diff:.2f}")
    return rc
