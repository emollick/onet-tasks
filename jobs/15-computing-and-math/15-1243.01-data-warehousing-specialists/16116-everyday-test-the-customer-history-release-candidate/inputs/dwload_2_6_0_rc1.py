#!/usr/bin/env python3
"""
dwload - nightly customer and delivery load, Chisholm Plains Propane warehouse
Version 2.6.0-rc1   (CR-0417, customer price plan and route history)

usage:
    python dwload_2_6_0_rc1.py upgrade --db FILE
    python dwload_2_6_0_rc1.py load    --db FILE --date YYYY-MM-DD
    python dwload_2_6_0_rc1.py status  --db FILE

Change history
  2.4.0  2025-04-12  bsilva   credit_hold added to dim_customer
  2.5.0  2025-09-27  bsilva   landing tables replace flat files
  2.5.2  2025-12-06  bsilva   duplicate accounts in extract: latest last_mod_ts wins
  2.5.3  2026-02-21  bsilva   refuse dates earlier than last load (CR-0398)
  2.6.0  2026-06-12  bsilva   dim_customer keeps price plan / route history (CR-0417)
"""
import argparse
import datetime as dt
import sqlite3
import sys

VERSION = "2.6.0-rc1"
LOW_DATE = "1900-01-01"
HIGH_DATE = "9999-12-31"


class LoadError(Exception):
    pass


def connect(path):
    con = sqlite3.connect(f"file:{path}?mode=rw", uri=True)
    con.isolation_level = None          # we issue BEGIN / COMMIT ourselves
    return con


STAGE_CUSTOMER = """
CREATE TEMP TABLE stg_customer AS
SELECT customer_no, customer_name, address, city, zip, phone,
       price_plan_cd, route_cd, tank_gal, status_cd, credit_hold, open_dt
FROM (
    SELECT TRIM(customer_no)                       AS customer_no,
           TRIM(customer_name)                     AS customer_name,
           NULLIF(TRIM(address), '')               AS address,
           NULLIF(TRIM(city), '')                  AS city,
           NULLIF(TRIM(zip), '')                   AS zip,
           NULLIF(TRIM(phone), '')                 AS phone,
           NULLIF(UPPER(TRIM(price_plan_cd)), '')  AS price_plan_cd,
           NULLIF(UPPER(TRIM(route_cd)), '')       AS route_cd,
           tank_gal,
           UPPER(TRIM(status_cd))                  AS status_cd,
           UPPER(TRIM(credit_hold))                AS credit_hold,
           open_dt,
           ROW_NUMBER() OVER (PARTITION BY TRIM(customer_no)
                              ORDER BY last_mod_ts DESC) AS rn
    FROM land_customer
    WHERE extract_dt = :d
) x
WHERE rn = 1
"""

UPGRADE = [
    "ALTER TABLE dim_customer ADD COLUMN eff_from TEXT",
    "ALTER TABLE dim_customer ADD COLUMN eff_to TEXT",
    "ALTER TABLE dim_customer ADD COLUMN current_flag TEXT",
    f"UPDATE dim_customer SET eff_from = '{LOW_DATE}', eff_to = '{HIGH_DATE}', current_flag = 'Y'",
    "DROP INDEX ux_dim_customer_no",
    "CREATE UNIQUE INDEX ux_dim_customer_no_eff ON dim_customer (customer_no, eff_from)",
    "ALTER TABLE load_audit ADD COLUMN cust_new_version INTEGER",
    "DROP VIEW v_customer_lookup",
    """CREATE VIEW v_customer_lookup AS
SELECT customer_no, customer_name, address, city, zip, phone,
       price_plan_cd, route_cd, tank_gal, status_cd
FROM dim_customer
WHERE customer_key > 0
  AND current_flag = 'Y'""",
    "DROP VIEW v_credit_hold",
    """CREATE VIEW v_credit_hold AS
SELECT customer_no, customer_name, city, phone, route_cd
FROM dim_customer
WHERE customer_key > 0
  AND credit_hold = 'Y'
  AND status_cd = 'A'
  AND current_flag = 'Y'""",
]

INSERT_NEW_CUSTOMER = """
INSERT INTO dim_customer
      (customer_key, customer_no, customer_name, address, city, zip, phone,
       price_plan_cd, route_cd, tank_gal, status_cd, credit_hold, open_dt, updated_dt,
       eff_from, eff_to, current_flag)
SELECT (SELECT MAX(customer_key) FROM dim_customer)
           + ROW_NUMBER() OVER (ORDER BY s.customer_no),
       s.customer_no, s.customer_name, s.address, s.city, s.zip, s.phone,
       s.price_plan_cd, s.route_cd, s.tank_gal, s.status_cd, s.credit_hold, s.open_dt, :d,
       :low, :high, 'Y'
FROM stg_customer s
WHERE NOT EXISTS (SELECT 1 FROM dim_customer d WHERE d.customer_no = s.customer_no)
"""

# accounts whose price plan or route moved since the current version was opened
STAGE_CHANGED = """
CREATE TEMP TABLE stg_changed AS
SELECT s.*
FROM stg_customer s
JOIN dim_customer d
  ON d.customer_no = s.customer_no
 AND d.current_flag = 'Y'
WHERE d.price_plan_cd <> s.price_plan_cd
   OR d.route_cd      <> s.route_cd
"""

CLOSE_VERSION = """
UPDATE dim_customer
SET eff_to       = :prev,
    current_flag = 'N',
    updated_dt   = :d
WHERE current_flag = 'Y'
  AND customer_no IN (SELECT customer_no FROM stg_changed)
"""

OPEN_VERSION = """
INSERT INTO dim_customer
      (customer_key, customer_no, customer_name, address, city, zip, phone,
       price_plan_cd, route_cd, tank_gal, status_cd, credit_hold, open_dt, updated_dt,
       eff_from, eff_to, current_flag)
SELECT (SELECT MAX(customer_key) FROM dim_customer)
           + ROW_NUMBER() OVER (ORDER BY s.customer_no),
       s.customer_no, s.customer_name, s.address, s.city, s.zip, s.phone,
       s.price_plan_cd, s.route_cd, s.tank_gal, s.status_cd, s.credit_hold, s.open_dt, :d,
       :d, :high, 'Y'
FROM stg_changed s
"""

# everything that is overwritten rather than versioned
UPDATE_CUSTOMER = """
UPDATE dim_customer
SET customer_name = s.customer_name,
    address       = s.address,
    city          = s.city,
    zip           = s.zip,
    phone         = s.phone,
    tank_gal      = s.tank_gal,
    status_cd     = s.status_cd,
    credit_hold   = s.credit_hold,
    updated_dt    = :d
FROM stg_customer s
WHERE dim_customer.customer_no = s.customer_no
  AND dim_customer.current_flag = 'Y'
"""

INSERT_DELIVERY = """
INSERT INTO fact_delivery
      (ticket_no, customer_key, delivery_dt, plant_cd, truck_no, gallons,
       price_per_gal, cost_per_gal, revenue_amt, margin_amt, load_dt)
SELECT t.ticket_no,
       COALESCE(d.customer_key, -1),
       t.delivery_dt, t.plant_cd, t.truck_no, t.gallons,
       t.price_per_gal, t.cost_per_gal,
       ROUND(t.gallons * t.price_per_gal, 2),
       ROUND(t.gallons * (t.price_per_gal - t.cost_per_gal), 2),
       :d
FROM land_delivery t
LEFT JOIN dim_customer d
       ON d.customer_no = TRIM(t.customer_no)
      AND t.delivery_dt >= d.eff_from
      AND t.delivery_dt <  d.eff_to
WHERE t.extract_dt = :d
  AND NOT EXISTS (SELECT 1 FROM fact_delivery f WHERE f.ticket_no = t.ticket_no)
"""


def scalar(cur, sql, args=()):
    return cur.execute(sql, args).fetchone()[0]


def check_date(cur, d):
    try:
        dt.date.fromisoformat(d)
    except ValueError:
        raise LoadError(f"bad date {d!r}, expected YYYY-MM-DD")
    last = scalar(cur, "SELECT MAX(business_dt) FROM load_audit")
    if last and d < last:
        raise LoadError(f"{d} is earlier than last loaded date {last}")
    if scalar(cur, "SELECT COUNT(*) FROM land_customer WHERE extract_dt = ?", (d,)) == 0:
        raise LoadError(f"no customer extract landed for {d}")


def is_upgraded(cur):
    return any(r[1] == "current_flag" for r in cur.execute("PRAGMA table_info(dim_customer)"))


def upgrade(con):
    cur = con.cursor()
    if is_upgraded(cur):
        raise LoadError("warehouse is already at 2.6, nothing to do")
    cur.execute("BEGIN")
    try:
        for stmt in UPGRADE:
            cur.execute(stmt)
        cur.execute("COMMIT")
    except Exception:
        cur.execute("ROLLBACK")
        raise
    print(f"dwload {VERSION}  upgrade complete, "
          f"{scalar(cur, 'SELECT COUNT(*) FROM dim_customer')} customer rows converted")


def load(con, d):
    cur = con.cursor()
    if not is_upgraded(cur):
        raise LoadError("warehouse has not been upgraded, run 'upgrade' first")
    check_date(cur, d)
    prev = (dt.date.fromisoformat(d) - dt.timedelta(days=1)).isoformat()
    p = {"d": d, "prev": prev, "low": LOW_DATE, "high": HIGH_DATE}
    cur.execute("BEGIN")
    try:
        cur.execute("DROP TABLE IF EXISTS temp.stg_customer")
        cur.execute("DROP TABLE IF EXISTS temp.stg_changed")
        cur.execute(STAGE_CUSTOMER, p)
        cust_read = scalar(cur, "SELECT COUNT(*) FROM land_customer WHERE extract_dt = ?", (d,))
        cust_new = cur.execute(INSERT_NEW_CUSTOMER, p).rowcount
        cur.execute(STAGE_CHANGED)
        cur.execute(CLOSE_VERSION, p)
        cust_new_version = cur.execute(OPEN_VERSION, p).rowcount
        cust_updated = cur.execute(UPDATE_CUSTOMER, p).rowcount

        tkt_read = scalar(cur, "SELECT COUNT(*) FROM land_delivery WHERE extract_dt = ?", (d,))
        before = scalar(cur, "SELECT COUNT(*) FROM fact_delivery WHERE customer_key = -1")
        tkt_loaded = cur.execute(INSERT_DELIVERY, p).rowcount
        tkt_unknown = scalar(cur, "SELECT COUNT(*) FROM fact_delivery WHERE customer_key = -1") - before

        cur.execute("""INSERT INTO load_audit
            (business_dt, loader_version, cust_read, cust_new, cust_new_version,
             cust_updated, tkt_read, tkt_loaded, tkt_unknown)
            VALUES (?,?,?,?,?,?,?,?,?)""",
            (d, VERSION, cust_read, cust_new, cust_new_version, cust_updated, tkt_read, tkt_loaded, tkt_unknown))
        cur.execute("COMMIT")
    except Exception:
        cur.execute("ROLLBACK")
        raise
    print(f"dwload {VERSION}  {d}  customers read {cust_read}, new {cust_new}, "
          f"new versions {cust_new_version}, updated {cust_updated}; tickets read {tkt_read}, loaded {tkt_loaded}, unknown {tkt_unknown}")


def status(con):
    cur = con.cursor()
    print("last load     ", scalar(cur, "SELECT MAX(business_dt) FROM load_audit"))
    print("dim_customer  ", scalar(cur, "SELECT COUNT(*) FROM dim_customer"))
    print("fact_delivery ", scalar(cur, "SELECT COUNT(*) FROM fact_delivery"))


def main():
    ap = argparse.ArgumentParser(prog="dwload")
    ap.add_argument("command", choices=["upgrade", "load", "status"])
    ap.add_argument("--db", required=True)
    ap.add_argument("--date")
    a = ap.parse_args()
    con = connect(a.db)
    try:
        if a.command == "status":
            status(con)
        elif a.command == "upgrade":
            upgrade(con)
        else:
            if not a.date:
                raise LoadError("--date is required for load")
            load(con, a.date)
    except LoadError as e:
        print(f"dwload: {e}", file=sys.stderr)
        return 2
    finally:
        con.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
