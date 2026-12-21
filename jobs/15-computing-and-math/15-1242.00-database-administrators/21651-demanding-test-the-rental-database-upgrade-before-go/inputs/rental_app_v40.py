"""Rental app data layer, version 4.0 (live since August 2023).

Nightly job:   python rental_app_v40.py bill --db rentals.db [--date YYYY-MM-DD]
"""
import argparse
import calendar
import datetime as dt

from dbconn import connect, DB_PATH

LATE_FEE = 7.50          # tax included
LATE_DAYS = 10
CREDIT_CAP = 0.75        # share of retail price that rent credit can reach


def money(v):
    """Prices keyed at the counter sometimes carry a $ or a comma."""
    if isinstance(v, str):
        v = v.replace("$", "").replace(",", "").strip()
    return float(v)


def tax_rate(con, area, on):
    return con.execute(
        "SELECT rate FROM tax_rates WHERE tax_area=? AND effective_from<=? "
        "ORDER BY effective_from DESC LIMIT 1", (area, on)).fetchone()[0]


# ---------------------------------------------------------------- nightly job
def run_billing(con, as_of):
    """Monthly charges for contracts whose billing day is today, then late fees.

    Returns (monthly charges written, late fees written).
    """
    d = dt.date.fromisoformat(as_of)
    last_dom = calendar.monthrange(d.year, d.month)[1]
    period = as_of[:7]
    n_rent = 0
    with con:
        rows = con.execute(
            "SELECT c.*, f.tax_area FROM contracts c JOIN families f USING (family_id) "
            "WHERE c.status='ACTIVE' AND c.start_date<=?", (as_of,)).fetchall()
        for c in rows:
            if min(c["bill_day"], last_dom) != d.day:
                continue
            if c["last_billed_on"] and c["last_billed_on"][:7] == period:
                continue
            base = c["monthly_rent"] + c["maint_fee"]
            tax = round(base * tax_rate(con, c["tax_area"], as_of), 2)
            con.execute(
                "INSERT INTO charges (contract_id, period, kind, charge_date, rent, maint, tax, total, status) "
                "VALUES (?,?,'RENT',?,?,?,?,?,?)",
                (c["contract_id"], period, as_of, c["monthly_rent"], c["maint_fee"], tax,
                 round(base + tax, 2), "OPEN" if base else "PAID"))
            con.execute("UPDATE contracts SET last_billed_on=? WHERE contract_id=?",
                        (as_of, c["contract_id"]))
            n_rent += 1
        cur = con.execute(
            "INSERT INTO charges (contract_id, period, kind, charge_date, rent, maint, tax, total, status) "
            "SELECT r.contract_id, r.period, 'LATE', ?, 0, 0, 0, ?, 'OPEN' FROM charges r "
            "WHERE r.kind='RENT' AND r.status='OPEN' AND r.charge_date=date(?, ?) "
            "AND NOT EXISTS (SELECT 1 FROM charges x WHERE x.contract_id=r.contract_id "
            "                AND x.period=r.period AND x.kind='LATE')",
            (as_of, LATE_FEE, as_of, f"-{LATE_DAYS} days"))
    return n_rent, cur.rowcount


def card_batch(con, as_of):
    """Today's open charges that go to the card processor (stored card on the contract)."""
    return con.execute(
        "SELECT h.charge_id, h.contract_id, h.total, k.cardholder, k.processor_token "
        "FROM charges h JOIN autopay_cards k ON k.contract_id=h.contract_id AND k.active=1 "
        "WHERE h.charge_date=? AND h.status='OPEN' ORDER BY h.charge_id", (as_of,)).fetchall()


# -------------------------------------------------------------- counter screen
def post_payment(con, charge_id, amount, method, paid_on, ref=None):
    """Trigger trg_payment_posted marks the charge PAID once it is covered."""
    with con:
        con.execute("INSERT INTO payments (charge_id, paid_on, amount, method, ref) VALUES (?,?,?,?,?)",
                    (charge_id, paid_on, amount, method, ref))


def new_contract(con, contract_no, family_id, student_id, instrument_id, plan_code, start_date,
                 maint=True, monthly_rent=None):
    p = con.execute("SELECT * FROM rate_plans WHERE plan_code=?", (plan_code,)).fetchone()
    rent = p["monthly_rent"] if monthly_rent is None else monthly_rent
    with con:
        cur = con.execute(
            "INSERT INTO contracts (contract_no, family_id, student_id, instrument_id, plan_code, created_on, "
            "start_date, bill_day, monthly_rent, maint_fee, status) VALUES (?,?,?,?,?,?,?,?,?,?,'ACTIVE')",
            (contract_no, family_id, student_id, instrument_id, plan_code, start_date, start_date,
             int(start_date[8:]), rent, p["maint_fee"] if maint else 0))
        con.execute("UPDATE instruments SET status='OUT' WHERE instrument_id=?", (instrument_id,))
    return cur.lastrowid


def set_status(con, contract_id, status, on):
    """ACTIVE / HOLD / CLOSED. Closing returns the instrument (trg_contract_closed)."""
    with con:
        con.execute("UPDATE contracts SET status=?, end_date=? WHERE contract_id=?",
                    (status, on if status == "CLOSED" else None, contract_id))
        con.execute("INSERT INTO contract_events (contract_id, event, event_date) VALUES (?,?,?)",
                    (contract_id, {"ACTIVE": "RESUME"}.get(status, status), on))


def void_contract(con, contract_id):
    """Contract written up by mistake: take it out altogether."""
    with con:
        con.execute("UPDATE instruments SET status='IN' WHERE instrument_id="
                    "(SELECT instrument_id FROM contracts WHERE contract_id=?)", (contract_id,))
        con.execute("DELETE FROM charges WHERE contract_id=?", (contract_id,))
        con.execute("DELETE FROM contracts WHERE contract_id=?", (contract_id,))


def quote_buyout(con, contract_id):
    """Price before tax to buy the instrument today."""
    retail = money(con.execute(
        "SELECT i.retail_price FROM contracts c JOIN instruments i USING (instrument_id) "
        "WHERE c.contract_id=?", (contract_id,)).fetchone()[0])
    rent = con.execute("SELECT COALESCE(SUM(rent),0) FROM charges WHERE contract_id=? "
                       "AND kind='RENT' AND status='PAID'", (contract_id,)).fetchone()[0]
    adj = con.execute("SELECT COALESCE(SUM(amount),0) FROM credit_adjustments WHERE contract_id=?",
                      (contract_id,)).fetchone()[0]
    return round(retail - min(retail * CREDIT_CAP, rent + adj), 2)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["bill"])
    ap.add_argument("--db", default=DB_PATH)
    ap.add_argument("--date", default=dt.date.today().isoformat())
    a = ap.parse_args()
    con = connect(a.db)
    r, l = run_billing(con, a.date)
    print(f"{a.date}  v4.0  monthly charges {r}  late fees {l}  card batch {len(card_batch(con, a.date))}")
    con.close()
