"""
HBK RUN  -  driver for the monthly Hour Bank batch
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

    python hbk_run.py HBANK.db 2026-10 14
    python hbk_run.py HBANK.db 2026-10 14 --restart HBK200

Production Control submits this once for each plan, 11 then 14, 17 and 22.
--restart picks the run up at the named step.  HBK200 places only the lines not
yet placed, so it can be restarted, or run again for the same month, at any time.

Change history
  2021-11-08  RTM      Converted from AS/400 CL (HBKRUNC)
  2022-03-14  RTM      --restart
  2026-10-22           CR no. to be assigned.  Comments only
"""
import argparse
import sys

import hbk_common as hc
import hbk200_post
import hbk300_bank
import hbk400_control

STEPS = ["HBK200", "HBK300", "HBK400"]


def main(argv=None):
    ap = argparse.ArgumentParser(description="Monthly Hour Bank run")
    ap.add_argument("db")
    ap.add_argument("run_month", help="YYYY-MM")
    ap.add_argument("plan_cd")
    ap.add_argument("--restart", choices=STEPS)
    a = ap.parse_args(argv)

    con = hc.open_db(a.db)
    first = STEPS.index(a.restart) if a.restart else 0
    rc = 0
    try:
        for step in STEPS[first:]:
            if step == "HBK200":
                rc = hbk200_post.run(con, a.run_month, a.plan_cd, restart=(a.restart == "HBK200"))
            elif step == "HBK300":
                rc = hbk300_bank.run(con, a.run_month, a.plan_cd)
            else:
                rc = hbk400_control.run(con, a.run_month, a.plan_cd)
            if rc > 4:
                break
    except Exception as exc:
        hc.say(f"HBKRUN  JOB ENDED ABNORMALLY - {exc}")
        rc = 12
    finally:
        con.close()
    return rc


if __name__ == "__main__":
    sys.exit(main())
