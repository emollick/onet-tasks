"""Rental app data layer, version 4.1 (release candidate, build of 16 Feb 2026).

Needs a database that has been through 041_upgrade.sql. All money is whole cents.

Nightly job:   python rental_app_v41.py bill --db rentals.db [--date YYYY-MM-DD]
"""
import argparse
import datetime as dt

from dbconn import connect, DB_PATH

LATE_FEE_CENTS = 750     # tax included
LATE_DAYS = 10
SIBLING_PCT = 20         # off the rent of the 2nd and later instrument on a contract


def tax_rate(con, area, on):
    """Rate in hundred-thousandths: 9100 = 9.1%."""
    return con.execute(
        "SELECT rate_e5 FROM tax_rates WHERE tax_area=? AND effective_from<=? "
        "ORDER BY effective_from DESC LIMIT 1", (area, on)).fetchone()[0]


def tax_cents(base_cents, rate_e5):
    return (base_cents * rate_e5 + 50000) // 100000


# ---------------------------------------------------------------- nightly job
def run_billing(con, as_of):
    """Monthly charges for every contract due on or before as_of, then late fees.

    Returns (monthly charges written, late fees written).
    """
    n_rent = 0
    with con:
        due = con.execute(
            "SELECT c.contract_id, c.next_bill_on, f.tax_area FROM contracts c JOIN families f USING (family_id) "
            "WHERE c.status='ACTIVE' AND c.next_bill_on<=?", (as_of,)).fetchall()
        for c in due:
            rate = tax_rate(con, c["tax_area"], as_of)
            for ln in con.execute(
                    "SELECT * FROM contract_lines WHERE contract_id=? AND line_start<=? AND line_end IS NULL "
                    "ORDER BY line_no", (c["contract_id"], as_of)).fetchall():
                base = ln["rent_cents"] + ln["maint_cents"]
                if base == 0:
                    continue
                tax = tax_cents(base, rate)
                cur = con.execute(
                    "INSERT OR IGNORE INTO charges (contract_id, line_id, period, kind, charge_date, "
                    "rent_cents, maint_cents, tax_cents, total_cents, status) "
                    "VALUES (?,?,?,'RENT',?,?,?,?,?,'OPEN')",
                    (c["contract_id"], ln["line_id"], c["next_bill_on"][:7], as_of,
                     ln["rent_cents"], ln["maint_cents"], tax, base + tax))
                n_rent += cur.rowcount
            con.execute("UPDATE contracts SET last_billed_on=?, next_bill_on=date(next_bill_on,'+1 month') "
                        "WHERE contract_id=?", (as_of, c["contract_id"]))
        # ux_charges_once keeps a second run from charging anything twice
        cur = con.execute(
            "INSERT OR IGNORE INTO charges (contract_id, line_id, period, kind, charge_date, "
            "rent_cents, maint_cents, tax_cents, total_cents, status) "
            "SELECT contract_id, NULL, period, 'LATE', ?, 0, 0, 0, ?, 'OPEN' FROM charges "
            "WHERE kind='RENT' AND status='OPEN' AND charge_date=date(?, ?)",
            (as_of, LATE_FEE_CENTS, as_of, f"-{LATE_DAYS} days"))
    return n_rent, cur.rowcount


def card_batch(con, as_of):
    """Today's open charges that go to the card processor (stored card on the contract)."""
    return con.execute(
        "SELECT h.charge_id, h.contract_id, h.total_cents, k.cardholder, k.processor_token "
        "FROM charges h JOIN autopay_cards k ON k.contract_id=h.contract_id AND k.active=1 "
        "WHERE h.charge_date=? AND h.status='OPEN' ORDER BY h.charge_id", (as_of,)).fetchall()


# -------------------------------------------------------------- counter screen
def post_payment(con, charge_id, amount_cents, method, paid_on, ref=None):
    """Trigger trg_payment_posted marks the charge PAID once it is covered."""
    with con:
        con.execute("INSERT INTO payments (charge_id, paid_on, amount_cents, method, ref) VALUES (?,?,?,?,?)",
                    (charge_id, paid_on, amount_cents, method, ref))


def new_contract(con, contract_no, family_id, start_date, items):
    """items: list of dicts - student_id, instrument_id, plan_code, maint (True/False), in the order signed."""
    with con:
        cur = con.execute(
            "INSERT INTO contracts (contract_no, family_id, created_on, start_date, next_bill_on, status) "
            "VALUES (?,?,?,?,?,'ACTIVE')", (contract_no, family_id, start_date, start_date, start_date))
        cid = cur.lastrowid
        for it in items:
            _add_line(con, cid, start_date, **it)
    return cid


def add_instrument(con, contract_id, line_start, student_id, instrument_id, plan_code, maint=True):
    with con:
        return _add_line(con, contract_id, line_start, student_id, instrument_id, plan_code, maint)


def _add_line(con, contract_id, line_start, student_id, instrument_id, plan_code, maint=True):
    p = con.execute("SELECT * FROM rate_plans WHERE plan_code=?", (plan_code,)).fetchone()
    n = con.execute("SELECT COALESCE(MAX(line_no),0) FROM contract_lines WHERE contract_id=?",
                    (contract_id,)).fetchone()[0]
    rent = p["rent_cents"] if n == 0 else (p["rent_cents"] * (100 - SIBLING_PCT) + 50) // 100
    cur = con.execute(
        "INSERT INTO contract_lines (contract_id, line_no, student_id, instrument_id, plan_code, "
        "rent_cents, maint_cents, line_start) VALUES (?,?,?,?,?,?,?,?)",
        (contract_id, n + 1, student_id, instrument_id, plan_code, rent,
         p["maint_cents"] if maint else 0, line_start))
    con.execute("UPDATE instruments SET status='OUT' WHERE instrument_id=?", (instrument_id,))
    return cur.lastrowid


def return_instrument(con, line_id, on):
    """Ends the line; trg_line_ended puts the instrument back in stock. Last one back closes the contract."""
    with con:
        con.execute("UPDATE contract_lines SET line_end=? WHERE line_id=?", (on, line_id))
        con.execute(
            "UPDATE contracts SET status='CLOSED', end_date=? WHERE contract_id="
            "(SELECT contract_id FROM contract_lines WHERE line_id=?) AND NOT EXISTS "
            "(SELECT 1 FROM contract_lines x WHERE x.contract_id=contracts.contract_id AND x.line_end IS NULL)",
            (on, line_id))


def set_status(con, contract_id, status, on):
    """ACTIVE / HOLD."""
    with con:
        con.execute("UPDATE contracts SET status=? WHERE contract_id=?", (status, contract_id))
        con.execute("INSERT INTO contract_events (contract_id, event, event_date) VALUES (?,?,?)",
                    (contract_id, {"ACTIVE": "RESUME"}.get(status, status), on))


def void_contract(con, contract_id):
    """Contract written up by mistake: take it out altogether."""
    with con:
        con.execute("UPDATE instruments SET status='IN' WHERE instrument_id IN "
                    "(SELECT instrument_id FROM contract_lines WHERE contract_id=?)", (contract_id,))
        con.execute("DELETE FROM charges WHERE contract_id=?", (contract_id,))
        con.execute("DELETE FROM contract_lines WHERE contract_id=?", (contract_id,))
        con.execute("DELETE FROM contracts WHERE contract_id=?", (contract_id,))


def quote_buyout(con, line_id):
    """Price before tax, in cents, to buy this instrument today."""
    return con.execute("SELECT buyout_cents FROM v_buyout WHERE line_id=?", (line_id,)).fetchone()[0]


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["bill"])
    ap.add_argument("--db", default=DB_PATH)
    ap.add_argument("--date", default=dt.date.today().isoformat())
    a = ap.parse_args()
    con = connect(a.db)
    r, l = run_billing(con, a.date)
    print(f"{a.date}  v4.1  monthly charges {r}  late fees {l}  card batch {len(card_batch(con, a.date))}")
    con.close()
