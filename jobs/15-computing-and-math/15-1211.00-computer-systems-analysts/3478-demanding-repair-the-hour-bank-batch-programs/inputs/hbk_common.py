"""
HBK COMMON  -  shared routines for the Hour Bank batch (HBK200 / HBK300 / HBK400)
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

Change history
  2021-11-08  RTM      Converted from AS/400 RPG (HBKCPY, HBKCLP)
  2022-03-14  RTM      Checkpoint table replaces HBKCTL data area
  2024-02-20  A.Mendez Run calendar moved here from each program
  2026-05-27  A.Mendez CR-2254  new hourly charge and bank maximum
"""
import sqlite3
import sys
from datetime import datetime, timezone
from zoneinfo import ZoneInfo

# ---- plan parameters -------------------------------------------------------
CHARGE_HOURS = 140.0          # CR-2254  was 130.0
BANK_CAP = 840.0              # CR-2254  was 780.0
CUTOFF_DAY = 15

# ---- batch parameters ------------------------------------------------------
COMMIT_EVERY = 50
CHECKPOINT_EVERY = 250


def now():
    """Wall clock, New York, for listings and the run log."""
    return datetime.now(timezone.utc).astimezone(ZoneInfo("America/New_York"))


def stamp():
    return now().strftime("%Y-%m-%d %H:%M:%S")


def say(text=""):
    sys.stdout.write(text + "\n")


def msg(step, text):
    say(f"{now():%H:%M:%S} {step}  {text}")


def open_db(path):
    con = sqlite3.connect(path, timeout=20)
    con.row_factory = sqlite3.Row
    return con


# ---- run calendar ----------------------------------------------------------
# A run is known by the month it is run in, 'YYYY-MM'.
#   run 2026-10  reports through 10/15/2026  work month 2026-09  coverage 2026-11

def add_months(yyyymm, n):
    y, m = int(yyyymm[:4]), int(yyyymm[5:7])
    k = y * 12 + (m - 1) + n
    return f"{k // 12:04d}-{k % 12 + 1:02d}"


def work_month(run_month):
    return add_months(run_month, -1)


def coverage_month(run_month):
    return add_months(run_month, 1)


def cutoff_date(run_month):
    return f"{run_month}-{CUTOFF_DAY:02d}"


# ---- checkpoint / restart --------------------------------------------------

def read_checkpoint(con, run_month, plan_cd, step):
    row = con.execute(
        "SELECT last_count FROM checkpoint WHERE run_month=? AND plan_cd=? AND step=?",
        (run_month, plan_cd, step)).fetchone()
    return row["last_count"] if row else 0


def write_checkpoint(con, run_month, plan_cd, step, count):
    con.execute(
        "INSERT OR REPLACE INTO checkpoint (run_month, plan_cd, step, last_count, written_at) "
        "VALUES (?,?,?,?,?)", (run_month, plan_cd, step, count, stamp()))


# ---- run log ---------------------------------------------------------------

def log_step(con, run_month, plan_cd, step, attempt, started, rc, text):
    con.execute(
        "INSERT INTO run_log (run_month, plan_cd, step, attempt, started_at, ended_at, rc, message) "
        "VALUES (?,?,?,?,?,?,?,?)",
        (run_month, plan_cd, step, attempt, started, stamp(), rc, text))
    con.commit()


def next_attempt(con, run_month, plan_cd, step):
    row = con.execute(
        "SELECT COALESCE(MAX(attempt),0) + 1 FROM run_log WHERE run_month=? AND plan_cd=? AND step=?",
        (run_month, plan_cd, step)).fetchone()
    return row[0]
