"""
HBK COMMON  -  shared routines for the Hour Bank batch (HBK200 / HBK300 / HBK400)
Knickerbocker Allied Crafts Benefit Funds - Benefits Systems

Change history
  2021-11-08  RTM      Converted from AS/400 RPG (HBKCPY, HBKCLP)
  2022-03-14  RTM      Checkpoint table replaces HBKCTL data area
  2024-02-20  A.Mendez Run calendar moved here from each program
  2026-05-27  A.Mendez CR-2254  new hourly charge and bank maximum
  2026-10-22           CR no. to be assigned.  Plan 14 hour bank corrections:
                       charge and maximum by coverage month, hours in whole
                       hundredths, cutoff at New York midnight, one ID routine
"""
import sqlite3
import sys
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo

# ---- plan parameters -------------------------------------------------------
# Rules guide, Appendix A.  First coverage month, monthly charge, bank maximum.
# When the Trustees change the charge ADD a row, do not edit the old ones:
# a rerun of an earlier month has to use the charge of that month.
CHARGE_TABLE = [
    ("2022-01", 130.0, 780.0),
    ("2026-07", 140.0, 840.0),          # CR-2254
]
CUTOFF_DAY = 15

# ---- batch parameters ------------------------------------------------------
CHECKPOINT_EVERY = 250         # commit and checkpoint together
NEW_YORK = ZoneInfo("America/New_York")


def now():
    """Wall clock, New York, for listings and the run log."""
    return datetime.now(timezone.utc).astimezone(NEW_YORK)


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


def cutoff_utc(run_month):
    """First moment too late for the run, in UTC to match RECEIVED_AT.

    Guide 3.2: in the run if received by 11:59 p.m. New York time on the 15th,
    so the line is drawn at midnight New York, which is 04:00 or 05:00 UTC.
    """
    y, m = int(run_month[:4]), int(run_month[5:7])
    edge = datetime(y, m, CUTOFF_DAY, tzinfo=NEW_YORK) + timedelta(days=1)
    return edge.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def charge_for(cover_month):
    """Monthly charge and bank maximum in force for a coverage month."""
    found = None
    for first, charge, maximum in CHARGE_TABLE:
        if cover_month >= first:
            found = (charge, maximum)
    if found is None:
        raise ValueError(f"no charge on the table for coverage month {cover_month}")
    return found


# ---- hours -----------------------------------------------------------------
# Guide 2.4: hours are kept to the hundredth.  The file holds them as floating
# point, where 78.4 + 61.6 can come out a hair under 140.  Add and compare in
# whole hundredths.

def hundredths(hours):
    return int(round(hours * 100))


# ---- member IDs ------------------------------------------------------------

def clean_id(raw):
    """The ID as our files hold it: no blanks around it, leading zeros put back.

    Only an all-digit ID is padded.  A traveler number (digits and a T) is
    never turned into one of ours.
    """
    text = raw.strip().upper()
    return text.zfill(7) if text.isdigit() else text


def is_traveler(member_id):
    return member_id.endswith("T")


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
