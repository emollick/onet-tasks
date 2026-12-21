# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 041\_upgrade.sql

[Open the file](inputs/041_upgrade.sql) · SQL code, 8 KB

```
-- 041_upgrade.sql   rental database 4.0 -> 4.1
-- S. Gonzalez   build of 2026-02-16
-- Several instruments per contract, money in whole cents, new billing date, buyout view.
-- All or nothing: one transaction, user_version goes to 41 at the end.

BEGIN IMMEDIATE;
PRAGMA foreign_keys=OFF;      -- tables are rebuilt below

DROP VIEW v_monthly_revenue;
DROP VIEW v_open_balances;
DROP TRIGGER trg_payment_posted;

-- ---------------------------------------------------------------- price lists
ALTER TABLE rate_plans ADD COLUMN rent_cents INTEGER;
ALTER TABLE rate_plans ADD COLUMN maint_cents INTEGER;
UPDATE rate_plans SET rent_cents  = CAST(ROUND(monthly_rent*100) AS INTEGER),
                      maint_cents = CAST(ROUND(maint_fee*100) AS INTEGER);

ALTER TABLE tax_rates ADD COLUMN rate_e5 INTEGER;
UPDATE tax_rates SET rate_e5 = CAST(ROUND(rate*100000) AS INTEGER);

-- retail_price stays for one release, nothing reads it after this
ALTER TABLE instruments ADD COLUMN retail_cents INTEGER;
UPDATE instruments SET retail_cents = CAST(ROUND(CAST(retail_price AS REAL)*100) AS INTEGER);

-- ------------------------------------------------------------------ contracts
-- the per-instrument columns move to contract_lines; park them while contracts is rebuilt
CREATE TEMP TABLE line_src AS
SELECT contract_id, student_id, instrument_id, plan_code, monthly_rent, maint_fee, start_date, end_date
FROM contracts;

CREATE TABLE contracts_new (
    contract_id    INTEGER PRIMARY KEY,
    contract_no    TEXT NOT NULL UNIQUE,
    family_id      INTEGER NOT NULL REFERENCES families(family_id),
    created_on     TEXT NOT NULL,
    start_date     TEXT NOT NULL,
    last_billed_on TEXT,
    next_bill_on   TEXT,
    status         TEXT NOT NULL CHECK (status IN ('ACTIVE','HOLD','CLOSED')),
    end_date       TEXT,
    note           TEXT
);
INSERT INTO contracts_new (contract_id, contract_no, family_id, created_on, start_date,
                           last_billed_on, next_bill_on, status, end_date, note)
SELECT contract_id, contract_no, family_id, created_on, start_date,
       last_billed_on, date(last_billed_on, '+1 month'), status, end_date, note
FROM contracts;
DROP TABLE contracts;
ALTER TABLE contracts_new RENAME TO contracts;
CREATE INDEX idx_contracts_family ON contracts(family_id);
CREATE INDEX idx_contracts_next_bill ON contracts(next_bill_on) WHERE status='ACTIVE';

CREATE TABLE contract_lines (
    line_id       INTEGER PRIMARY KEY,
    contract_id   INTEGER NOT NULL REFERENCES contracts(contract_id),
    line_no       INTEGER NOT NULL,
    student_id    INTEGER NOT NULL REFERENCES students(student_id),
    instrument_id INTEGER NOT NULL REFERENCES instruments(instrument_id),
    plan_code     TEXT NOT NULL REFERENCES rate_plans(plan_code),
    rent_cents    INTEGER NOT NULL CHECK (rent_cents >= 0),
    maint_cents   INTEGER NOT NULL CHECK (maint_cents >= 0),
    line_start    TEXT NOT NULL,
    line_end      TEXT,
    UNIQUE (contract_id, line_no)
);
INSERT INTO contract_lines (contract_id, line_no, student_id, instrument_id, plan_code,
                            rent_cents, maint_cents, line_start, line_end)
SELECT contract_id, 1, student_id, instrument_id, plan_code,
       CAST(ROUND(monthly_rent*100) AS INTEGER), CAST(ROUND(maint_fee*100) AS INTEGER),
       start_date, end_date
FROM line_src ORDER BY contract_id;
DROP TABLE line_src;
CREATE INDEX idx_lines_instrument ON contract_lines(instrument_id);

-- -------------------------------------------------------------------- charges
CREATE TABLE charges_new (
    charge_id   INTEGER PRIMARY KEY,
    contract_id INTEGER NOT NULL REFERENCES contracts(contract_id),
    line_id     INTEGER REFERENCES contract_lines(line_id),   -- empty for late fees
    period      TEXT NOT NULL,
    kind        TEXT NOT NULL CHECK (kind IN ('RENT','LATE')),
    charge_date TEXT NOT NULL,
    rent_cents  INTEGER NOT NULL,
    maint_cents INTEGER NOT NULL,
    tax_cents   INTEGER NOT NULL,
    total_cents INTEGER NOT NULL,
    status      TEXT NOT NULL CHECK (status IN ('OPEN','PAID','WRITEOFF'))
);
INSERT INTO charges_new
SELECT h.charge_id, h.contract_id, CASE h.kind WHEN 'RENT' THEN l.line_id END, h.period, h.kind, h.charge_date,
       CAST(ROUND(h.rent*100) AS INTEGER), CAST(ROUND(h.maint*100) AS INTEGER),
       CAST(ROUND(h.tax*100) AS INTEGER), CAST(ROUND(h.total*100) AS INTEGER), h.status
FROM charges h JOIN contract_lines l ON l.contract_id = h.contract_id;
DROP TABLE charges;
ALTER TABLE charges_new RENAME TO charges;
CREATE INDEX idx_charges_contract ON charges(contract_id, kind, status);
CREATE INDEX idx_charges_date ON charges(charge_date);
-- one charge per instrument per month, however often the job runs
CREATE UNIQUE INDEX ux_charges_once ON charges(contract_id, line_id, period, kind);

-- ------------------------------------------------------------------- payments
CREATE TABLE payments_new (
    payment_id   INTEGER PRIMARY KEY,
    charge_id    INTEGER NOT NULL REFERENCES charges(charge_id),
    paid_on      TEXT NOT NULL,
    amount_cents INTEGER NOT NULL CHECK (amount_cents > 0),
    method       TEXT NOT NULL CHECK (method IN ('CARD','CHECK','CASH')),
    ref          TEXT
);
INSERT INTO payments_new
SELECT payment_id, charge_id, paid_on, CAST(ROUND(amount*100) AS INTEGER), method, ref FROM payments;
DROP TABLE payments;
ALTER TABLE payments_new RENAME TO payments;
CREATE INDEX idx_payments_charge ON payments(charge_id);

-- --------------------------------------------------------------- rent credits
CREATE TABLE credit_adjustments_new (
    adj_id       INTEGER PRIMARY KEY,
    contract_id  INTEGER NOT NULL REFERENCES contracts(contract_id) ON DELETE CASCADE,
    line_id      INTEGER NOT NULL REFERENCES contract_lines(line_id) ON DELETE CASCADE,
    adj_date     TEXT NOT NULL,
    amount_cents INTEGER NOT NULL,
    reason       TEXT,
    entered_by   TEXT
);
INSERT INTO credit_adjustments_new
SELECT a.adj_id, a.contract_id, l.line_id, a.adj_date, CAST(ROUND(a.amount*100) AS INTEGER), a.reason, a.entered_by
FROM credit_adjustments a JOIN contract_lines l ON l.contract_id = a.contract_id AND l.line_no = 1;
DROP TABLE credit_adjustments;
ALTER TABLE credit_adjustments_new RENAME TO credit_adjustments;
CREATE INDEX idx_adj_line ON credit_adjustments(line_id);

-- ------------------------------------------------------------------- triggers
CREATE TRIGGER trg_line_ended AFTER UPDATE OF line_end ON contract_lines
WHEN NEW.line_end IS NOT NULL AND OLD.line_end IS NULL
BEGIN
    UPDATE instruments SET status='IN' WHERE instrument_id=NEW.instrument_id;
END;

CREATE TRIGGER trg_payment_posted AFTER INSERT ON payments
BEGIN
    UPDATE charges SET status='PAID'
    WHERE charge_id=NEW.charge_id AND NEW.amount_cents >= total_cents;
END;

-- ---------------------------------------------------------------------- views
CREATE VIEW v_monthly_revenue AS
SELECT substr(h.charge_date,1,7) AS month, f.tax_area, COUNT(*) AS charges,
       SUM(h.rent_cents) AS rent_cents, SUM(h.maint_cents) AS maint_cents, SUM(h.tax_cents) AS tax_cents,
       SUM(CASE h.kind WHEN 'LATE' THEN h.total_cents ELSE 0 END) AS late_cents, SUM(h.total_cents) AS total_cents
FROM charges h JOIN contracts c USING (contract_id) JOIN families f USING (family_id)
GROUP BY 1, 2;

CREATE VIEW v_open_balances AS
SELECT c.contract_no, f.family_name, COUNT(*) AS open_charges, SUM(h.total_cents) AS owed_cents,
       MIN(h.charge_date) AS oldest
FROM charges h JOIN contracts c USING (contract_id) JOIN families f USING (family_id)
WHERE h.status='OPEN' GROUP BY c.contract_id;

-- buyout = retail less rent credit; credit = rent paid + adjustments, up to 75% of retail
CREATE VIEW v_buyout AS
SELECT l.line_id, l.contract_id, c.contract_no, l.instrument_id, i.retail_cents,
       MIN(i.retail_cents*75/100,
           COALESCE(SUM(p.rent_paid),0) + COALESCE(SUM(a.amount_cents),0)) AS credit_cents,
       i.retail_cents - MIN(i.retail_cents*75/100,
           COALESCE(SUM(p.rent_paid),0) + COALESCE(SUM(a.amount_cents),0)) AS buyout_cents
FROM contract_lines l
JOIN contracts c   ON c.contract_id = l.contract_id
JOIN instruments i ON i.instrument_id = l.instrument_id
LEFT JOIN (SELECT contract_id, SUM(rent_cents) AS rent_paid FROM charges
           WHERE kind='RENT' AND status='PAID' GROUP BY contract_id) p ON p.contract_id = l.contract_id
LEFT JOIN credit_adjustments a ON a.line_id = l.line_id
WHERE l.line_end IS NULL
GROUP BY l.line_id;

PRAGMA user_version=41;
COMMIT;
PRAGMA foreign_keys=ON;
```

## January\_2026\_close.xlsx

[Open the file](inputs/January_2026_close.xlsx) · Excel workbook, 10 KB

**Sheet: January 2026**

| Rental billing, January 2026 - CLOSED |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Hangman Creek Band &amp; Strings. Closed Feb 4, 2026, J. Lawson. Figures from the rental app (4.0), state return filed from these. |   |   |   |   |   |   |   |
| Tax area | Monthly charges | Late fees (count) | Rent | Maintenance | Sales tax | Late fees (\$) | Total billed |
| Spokane (SPOK) | 628 | 30 | 18136.4 | 2489 | 1876.64 | 225 | 22727 |
| Spokane Valley (VALY) | 283 | 23 | 8208.8 | 1246 | 850.58 | 172.5 | 10477.9 |
| County (CNTY) | 129 | 6 | 3656.1 | 517 | 346.45 | 45 | 4564.55 |
| Total | 1040 | 59 | 30001.3 | 4252 | 3073.67 | 442.5 | 37769.5 |
| Money received in January (by date paid) |   |   |   |   |   |   |   |
| Card | 663 |   | 24045.7 |   |   |   |   |
| Cash | 137 |   | 4794.08 |   |   |   |   |
| Check | 280 |   | 8482.13 |   |   |   |   |
| Total | 1080 |   | 37321.9 |   |   |   |   |

**Sheet: Late fees Jan**

| Contract | Family | For month | Fee date | Fee |
|---|---|---|---|---|
| R24-0545 | Spalding | 2025-12 | 2026-01-01 | 7.5 |
| R25-0162 | Hargrove | 2025-12 | 2026-01-01 | 7.5 |
| R25-0206 | Stoddard | 2025-12 | 2026-01-03 | 7.5 |
| R25-0559 | Ibarra | 2025-12 | 2026-01-03 | 7.5 |
| R24-0226 | Soderberg | 2025-12 | 2026-01-04 | 7.5 |
| R25-0045 | Jarvis | 2025-12 | 2026-01-04 | 7.5 |
| R25-0615 | Vance | 2025-12 | 2026-01-04 | 7.5 |
| R25-0617 | Weaver | 2025-12 | 2026-01-06 | 7.5 |
| R24-0255 | Norquist | 2025-12 | 2026-01-07 | 7.5 |
| R25-0112 | Weaver | 2025-12 | 2026-01-07 | 7.5 |
| R25-0242 | Ramsey | 2025-12 | 2026-01-07 | 7.5 |
| R25-0247 | Blaine | 2025-12 | 2026-01-07 | 7.5 |
| R23-0103 | Takahashi | 2025-12 | 2026-01-09 | 7.5 |
| R24-0055 | Weaver | 2025-12 | 2026-01-09 | 7.5 |
| R25-0653 | Tran | 2025-12 | 2026-01-09 | 7.5 |
| R25-0270 | Sorensen | 2025-12 | 2026-01-10 | 7.5 |
| R24-0276 | Sinclair | 2026-01 | 2026-01-11 | 7.5 |
| R25-0116 | Engstrom | 2026-01 | 2026-01-11 | 7.5 |
| R25-0320 | Kowalski | 2026-01 | 2026-01-11 | 7.5 |
| R25-0575 | Quinlan | 2026-01 | 2026-01-11 | 7.5 |
| R23-0124 | Rhodes | 2026-01 | 2026-01-14 | 7.5 |
| R24-0657 | Heaton | 2026-01 | 2026-01-14 | 7.5 |
| R25-0062 | Stoddard | 2026-01 | 2026-01-15 | 7.5 |
| R25-0374 | Sutter | 2026-01 | 2026-01-15 | 7.5 |
| R25-0316 | Abbott | 2026-01 | 2026-01-16 | 7.5 |
| R25-0319 | Quinlan | 2026-01 | 2026-01-16 | 7.5 |
| R25-0659 | Spalding | 2026-01 | 2026-01-16 | 7.5 |
| R25-0065 | Farley | 2026-01 | 2026-01-18 | 7.5 |
| R25-0347 | Quigley | 2026-01 | 2026-01-18 | 7.5 |
| R25-0355 | Stoddard | 2026-01 | 2026-01-18 | 7.5 |
| R25-0359 | Dunham | 2026-01 | 2026-01-18 | 7.5 |
| R25-0385 | Winslow | 2026-01 | 2026-01-19 | 7.5 |
| R23-0381 | Monroe | 2026-01 | 2026-01-20 | 7.5 |
| R24-0379 | Garrity | 2026-01 | 2026-01-20 | 7.5 |
| R25-0401 | Mercer | 2026-01 | 2026-01-20 | 7.5 |
| R25-0408 | Quigley | 2026-01 | 2026-01-20 | 7.5 |
| R25-0588 | Sawyer | 2026-01 | 2026-01-20 | 7.5 |
| R23-0223 | Dobson | 2026-01 | 2026-01-21 | 7.5 |
| R23-0248 | Yoder | 2026-01 | 2026-01-22 | 7.5 |
| R25-0157 | Espinoza | 2026-01 | 2026-01-22 | 7.5 |
| R25-0439 | Maddox | 2026-01 | 2026-01-22 | 7.5 |
| R25-0441 | Holcomb | 2026-01 | 2026-01-22 | 7.5 |
| R26-0022 | Burkhart | 2026-01 | 2026-01-22 | 7.5 |
| R23-0449 | Nguyen | 2026-01 | 2026-01-23 | 7.5 |
| R25-0447 | Danforth | 2026-01 | 2026-01-23 | 7.5 |
| R24-0457 | Chandler | 2026-01 | 2026-01-24 | 7.5 |
| R23-0281 | Carver | 2026-01 | 2026-01-25 | 7.5 |
| R25-0482 | Ingram | 2026-01 | 2026-01-25 | 7.5 |
| R25-0494 | Knutson | 2026-01 | 2026-01-25 | 7.5 |
| R25-0502 | Edmonds | 2026-01 | 2026-01-26 | 7.5 |
| R25-0505 | Spalding | 2026-01 | 2026-01-26 | 7.5 |
| R24-0036 | Blaine | 2026-01 | 2026-01-27 | 7.5 |
| R25-0172 | Roth | 2026-01 | 2026-01-27 | 7.5 |
| R25-0513 | Kowalski | 2026-01 | 2026-01-27 | 7.5 |
| R25-0520 | Holcomb | 2026-01 | 2026-01-27 | 7.5 |
| R25-0524 | Wakefield | 2026-01 | 2026-01-28 | 7.5 |
| R23-0027 | Eckhart | 2026-01 | 2026-01-31 | 7.5 |
| R24-0667 | Ingram | 2026-01 | 2026-01-31 | 7.5 |
| R26-0040 | Kimura | 2026-01 | 2026-01-31 | 7.5 |

## Release\_4.1\_notes.docx

[Open the file](inputs/Release_4.1_notes.docx) · Word document, 38 KB

Hangman Creek Band & Strings \| Sven Gonzalez \| February 16, 2026 \| Build 2026-02-16

4.1 is mainly about letting a family rent more than one instrument on a single contract, in time for the Second Horn offer on March 2. While the tables were open I also moved money to whole cents and tidied up how billing dates work. The rental agreement has not changed. Apart from the items in this note, what a family is charged, when they are charged and what they would pay to buy the instrument should all be the same as in 4.0.

##### 1. More than one instrument on a contract

- Each instrument is a line on the contract (new table contract_lines). Every existing contract becomes a contract with one line.

- The second and any later instrument gets 20% off its rent. Maintenance is full price. A line keeps the rent it was signed at, even if the first instrument goes back.

- A line added to a running contract joins in at the next billing date.

- Each instrument earns its own rent credit and has its own buyout price, so a family can buy the clarinet and go on renting the cello.

- The 19 families who already have the sibling rate stay on separate contracts. Lisa keyed those by hand as a lower monthly rent and they carry over as they are.

##### 2. Whole cents

- Rent, maintenance, tax, totals, payments, credits and retail prices are stored as whole cents instead of decimals. Closed months must come out exactly as Joyce closed them.

##### 3. Sales tax rounding

- 4.0 left rounding to Python, which sometimes took an exact half cent down. 4.1 always rounds a half cent up, as Joyce asked. Some families will see one cent more tax a month. Past charges are not touched.

##### 4. Billing date

- contracts.bill_day is retired. Each contract now carries next_bill_on, and the job bills whatever is due on or before today, then moves the date on a month. If the server misses a morning, the next run picks it up.

##### 5. No double charges

- A unique index on charges (ux_charges_once) means the job can be run as many times a day as we like without charging anyone twice.

##### 6. Scholarship loans

- 4.0 wrote a \$0.00 charge every month for the boosters scholarship loans. 4.1 does not write a charge when there is nothing to charge.

##### 7. Buyout price

- The calculation moves from Python into a view (v_buyout), so the counter screen and the statements read the same number. The rule is the same: retail price, less rent paid and credit adjustments, with the credit stopping at 75% of retail.

##### Table changes at a glance

| Table or view                                               | In 4.0                                                    | In 4.1                                                                                 |
|-------------------------------------------------------------|-----------------------------------------------------------|----------------------------------------------------------------------------------------|
| contracts                                                   | One instrument, rent, maintenance and bill_day on the row | Family, dates and status only; next_bill_on added                                      |
| contract_lines                                              | \-                                                        | New: student, instrument, plan, rent, maintenance                                      |
| charges                                                     | One row per contract per month, plus late fees            | One row per line per month, plus late fees (late fees belong to the contract, no line) |
| payments                                                    | amount                                                    | amount_cents                                                                           |
| credit_adjustments                                          | By contract, amount                                       | By contract and line, amount_cents                                                     |
| contract_events, autopay_cards, families, students, schools |                                                           | No change                                                                              |
| instruments                                                 | retail_price                                              | retail_cents added, retail_price kept for one release                                  |
| v_monthly_revenue, v_open_balances                          | Dollars                                                   | Same columns, in cents                                                                 |
| v_buyout                                                    | \-                                                        | New                                                                                    |
| idx_contracts_bill_day                                      | Index on bill_day                                         | Gone with bill_day, replaced by idx_contracts_next_bill                                |

##### Not in this release

- Purchases through the app (Lisa still writes those up by hand), the school pickup list, text reminders.

## Rental\_Agreement\_RA-7.pdf

[Open the file](inputs/Rental_Agreement_RA-7.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Form RA-7, rev. January 2026
Page 1
Hangman Creek Band & Strings
Instrument Rental Agreement
Spokane, Washington  |  509-555-0148  |  rentals@hangmancreekband.com
Contract no.
Start date
Family name
Phone
Student
School / grade
Instrument / tag
Retail price
Monthly rent
Maintenance (optional)
1. The rental
You are renting the instrument or instruments listed above, month to month. You may return an instrument on any
day we are open. There is no minimum term and no refund for part of a month.
2. Monthly payment
Your monthly payment is the rent, plus maintenance if you chose it, plus sales tax at the rate for your home address.
The first payment is due on the start date.
3. Second instrument
When a family rents more than one instrument on a contract, the rent on the second and each further instrument is
reduced by 20%. Maintenance is not reduced.
4. Billing date
We charge your monthly payment on the same day of every month as your start date, or on another day we have
agreed with you and noted on your contract. In a month that does not have that day, we charge on the last day of that
month. The month after, your usual day applies again.
You will never be charged before your billing date, or more than once for the same month.
5. Putting a rental on hold
If your student cannot play for a while (injury, a semester without band), bring the instrument in and ask us to put
the contract on hold. Nothing is charged for a month whose billing date falls while you are on hold, and no rent
credit builds up. Charges start again on your first usual billing date after you resume. We do not go back and charge
for the months on hold.
6. Late payments
If your monthly payment has not been received in full before the tenth day after the billing date, we add one late fee
of $7.50, tax included, for that month. It is one fee for the contract, however many instruments are on it.
Two people may share a payment, for example parents in separate households. The payment counts as made once
the pieces add up to the full amount.
7. Automatic payment
If you store a card with us, we charge it on your billing date. We use a stored card only for the contract it was given
for.

--- page 2 of 2 ---
Form RA-7, rev. January 2026
Page 2
8. Rent credit and buying the instrument
All the rent you have paid on an instrument counts toward buying that same instrument. Maintenance, tax and late
fees do not count. Credit we carried over for you from an exchange, and any other credit noted on your contract,
counts as well.
Total credit stops at 75% of the retail price. The price to buy on any day is the retail price less your credit, plus sales
tax. Credit earned on one instrument cannot be used on another, except when we exchange it for you.
9. Care, loss and damage
Keep the instrument in its case when not being played. With maintenance, normal repairs and adjustments are
included. Without it, repairs are charged at our posted bench rate. Loss and theft are your responsibility up to the
buyout price on the day of loss.
10. Ending the contract
The contract ends when every instrument on it has been returned or bought and any balance is paid. Balances more
than 90 days old may be written off and sent to collection.
Signature
Date
For the shop
Date
```

## dbconn.py

[Open the file](inputs/dbconn.py) · Python code, 2 KB

```
"""Shared database connection for the rental app, plus the upgrade command.

    python dbconn.py upgrade --db rentals.db --script 041_upgrade.sql
"""
import argparse
import sqlite3
import sys

DB_PATH = "/srv/rentals/rentals.db"


def connect(path=DB_PATH):
    """Everything in the app (counter screen, nightly job, upgrades) connects through here."""
    con = sqlite3.connect(path, timeout=10)
    con.row_factory = sqlite3.Row
    con.execute("PRAGMA journal_mode=WAL")
    con.execute("PRAGMA foreign_keys=ON")
    return con


def upgrade(path, script, expect=40):
    con = connect(path)
    ver = con.execute("PRAGMA user_version").fetchone()[0]
    if ver != expect:
        con.close()
        sys.exit(f"database is at version {ver}, expected {expect} - nothing done")
    with open(script, encoding="utf-8") as f:
        sql = f.read()
    try:
        con.executescript(sql)
    except sqlite3.Error as e:
        con.close()          # open transaction is rolled back
        sys.exit(f"UPGRADE FAILED, nothing changed: {e}")
    print("version now", con.execute("PRAGMA user_version").fetchone()[0])
    for t in ("contracts", "contract_lines", "charges", "payments"):
        print(f"  {t:<16}{con.execute(f'SELECT COUNT(*) FROM {t}').fetchone()[0]:>8}")
    con.close()


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["upgrade"])
    ap.add_argument("--db", default=DB_PATH)
    ap.add_argument("--script", required=True)
    a = ap.parse_args()
    upgrade(a.db, a.script)
```

## rental\_app\_v40.py

[Open the file](inputs/rental_app_v40.py) · Python code, 6 KB

```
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
```

## rental\_app\_v41.py

[Open the file](inputs/rental_app_v41.py) · Python code, 7 KB

```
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
```

## rentals\_copy\_2026-02-17.db

[Open the file](inputs/rentals_copy_2026-02-17.db) · SQLite database, 4.0 MB

**Table: schools** (14 rows)

| school\_id | name | district |
|---|---|---|
| 1 | Ponderosa Ridge Middle School | Spokane |
| 2 | Cliff Park Middle School | Spokane |
| 3 | Northtown Middle School | Spokane |
| 4 | Bluff Street Elementary | Spokane |
| 5 | Garland Elementary | Spokane |
| 6 | South Perry Elementary | Spokane |
| 7 | Valley View Middle School | Spokane Valley |
| 8 | Dishman Middle School | Spokane Valley |
| 9 | Sprague Avenue Elementary | Spokane Valley |
| 10 | Four Lakes Middle School | Cheney |
| 11 | Fish Lake Elementary | Cheney |
| 12 | Palouse Prairie High School | Spokane |
| 13 | Lilac City High School | Spokane |
| 14 | Homeschool co-op |   |

**Table: tax\_rates** (5 rows)

| tax\_area | effective\_from | rate |
|---|---|---|
| SPOK | 2023-01-01 | 0.09 |
| SPOK | 2025-04-01 | 0.091 |
| VALY | 2023-01-01 | 0.089 |
| VALY | 2025-04-01 | 0.09 |
| CNTY | 2023-01-01 | 0.083 |

**Table: families** (1,529 rows)

| family\_id | family\_name | contact | phone | email | tax\_area | since | note |
|---|---|---|---|---|---|---|---|
| 1 | Espinoza | Luis | 509-555-0179 | luis.espinoza1@example.com | SPOK | 2023-08-15 |   |
| 2 | Wilcox | Scott | 509-555-0115 | scott.wilcox2@example.com | SPOK | 2023-08-15 |   |
| 3 | Larkin | Pete | 509-555-0146 | pete.larkin3@example.com | SPOK | 2023-08-16 |   |
| 4 | Bertelsen | Erin | 509-555-0195 | erin.bertelsen4@example.com | VALY | 2023-08-16 |   |
| 5 | Jensen | Tina | 509-555-0139 | tina.jensen5@example.com | VALY | 2023-08-17 |   |
| 6 | Benning | Carla | 509-555-0145 | carla.benning6@example.com | SPOK | 2023-08-18 |   |
| 7 | Gustafson | Carla | 509-555-0163 | carla.gustafson7@example.com | VALY | 2023-08-18 |   |
| 8 | Ellison | Elena | 509-555-0186 | elena.ellison8@example.com | CNTY | 2023-08-18 |   |
| 9 | Rasmussen | Olga | 509-555-0106 | olga.rasmussen9@example.com | SPOK | 2023-08-18 |   |
| 10 | Oakley | Rachel | 509-555-0171 | rachel.oakley10@example.com | SPOK | 2023-08-18 |   |
| 11 | Renner | Luis | 509-555-0129 | luis.renner11@example.com | VALY | 2023-08-19 |   |
| 12 | McCabe | Derek | 509-555-0121 | derek.mccabe12@example.com | SPOK | 2023-08-19 |   |
| 13 | Ridgeway | Neil | 509-555-0162 | neil.ridgeway13@example.com | VALY | 2023-08-19 |   |
| 14 | Talbot | Denise | 509-555-0108 | denise.talbot14@example.com | CNTY | 2023-08-19 |   |
| 15 | Dahlgren | Luis | 509-555-0193 | luis.dahlgren15@example.com | VALY | 2023-08-20 |   |

… (1,514 more rows in the original file)

**Table: students** (1,890 rows)

| student\_id | family\_id | first\_name | grade | school\_id |
|---|---|---|---|---|
| 1 | 1 | Fiona | 11 | 7 |
| 2 | 2 | Henry | 4 | 8 |
| 3 | 3 | Eli | 4 | 9 |
| 4 | 4 | Finn | 6 | 4 |
| 5 | 5 | Piper | 4 | 4 |
| 6 | 6 | Milo | 9 | 12 |
| 7 | 7 | Amos | 6 | 10 |
| 8 | 1 | Milo | 10 | 6 |
| 9 | 8 | Wes | 10 | 7 |
| 10 | 9 | Eli | 11 | 6 |
| 11 | 10 | Kai | 4 | 12 |
| 12 | 11 | Pearl | 9 | 10 |
| 13 | 12 | Kai | 8 | 8 |
| 14 | 13 | Kira | 4 | 3 |
| 15 | 14 | June | 4 | 5 |

… (1,875 more rows in the original file)

**Table: instruments** (1,197 rows)

| instrument\_id | tag | kind | make | model | serial\_no | retail\_price | acquired\_on | status |
|---|---|---|---|---|---|---|---|---|
| 1 | TB-0001 | Trombone | Bach | TB301 | H24601 | 1095 | 2022-09-16 | OUT |
| 2 | CL-0002 | Clarinet | Buffet | Prodige | 145876 | \$845 | 2022-12-23 | OUT |
| 3 | AS-0003 | Alto saxophone | Jupiter | JAS710 | 530675 | 1495 | 2022-11-30 | OUT |
| 4 | AS-0004 | Alto saxophone | Selmer | AS400 | 884328 | 1495 | 2023-03-11 | OUT |
| 5 | AS-0005 | Alto saxophone | Selmer | AS400 | 772092 | 1495 | 2022-08-16 | IN |
| 6 | VA-0006 | Viola | Scherl &amp; Roth | SR42 | A86892 | 545 | 2022-10-15 | OUT |
| 7 | CL-0007 | Clarinet | Yamaha | YCL-255 | 992042 | 845 | 2022-11-20 | OUT |
| 8 | TS-0008 | Tenor saxophone | Jupiter | JTS710 | 644718 | 2495 | 2023-08-06 | OUT |
| 9 | VN-0009 | Violin | Scherl &amp; Roth | SR41 | 153278 | 595 | 2023-07-14 | OUT |
| 10 | AS-0010 | Alto saxophone | Jupiter | JAS710 | A80985 | 2495 | 2023-07-06 | OUT |
| 11 | CL-0011 | Clarinet | Buffet | Prodige | K69719 | 695 | 2023-06-05 | OUT |
| 12 | AS-0012 | Alto saxophone | Jupiter | JAS710 | 726035 | 2495 | 2023-05-20 | OUT |
| 13 | AS-0013 | Alto saxophone | Selmer | AS400 | 786329 | 1495 | 2022-08-27 | OUT |
| 14 | VN-0014 | Violin | Howard Core | A11 | 315767 | 895 | 2022-11-10 | OUT |
| 15 | FL-0015 | Flute | Pearl | 505 | 321601 | 695 | 2023-08-03 | OUT |

… (1,182 more rows in the original file)

**Table: rate\_plans** (13 rows)

| plan\_code | kind | description | monthly\_rent | maint\_fee |
|---|---|---|---|---|
| FL | Flute | Flute rent-to-own, month to month | 24 | 5 |
| CL | Clarinet | Clarinet rent-to-own, month to month | 25 | 5 |
| TP | Trumpet | Trumpet rent-to-own, month to month | 25 | 5 |
| TB | Trombone | Trombone rent-to-own, month to month | 27.5 | 5 |
| AS | Alto saxophone | Alto saxophone rent-to-own, month to month | 42 | 8 |
| TS | Tenor saxophone | Tenor saxophone rent-to-own, month to month | 56 | 9 |
| HN | French horn | French horn rent-to-own, month to month | 62.5 | 9 |
| OB | Oboe | Oboe rent-to-own, month to month | 58 | 9 |
| PK | Bell and snare kit | Bell and snare kit rent-to-own, month to month | 18 | 3.5 |
| VN | Violin | Violin rent-to-own, month to month | 19.5 | 4.5 |
| VA | Viola | Viola rent-to-own, month to month | 22 | 4.5 |
| CE | Cello | Cello rent-to-own, month to month | 38 | 7 |
| SCH | Any | Band boosters scholarship loan, no charge | 0 | 0 |

**Table: contracts** (1,890 rows)

| contract\_id | contract\_no | family\_id | student\_id | instrument\_id | plan\_code | created\_on | start\_date | bill\_day | monthly\_rent | maint\_fee | last\_billed\_on | status | end\_date | note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | R23-0001 | 1 | 1 | 1 | TB | 2023-08-15 | 2023-08-15 | 15 | 27.5 | 0 | 2026-02-15 | ACTIVE |   |   |
| 2 | R23-0002 | 2 | 2 | 2 | CL | 2023-08-15 | 2023-08-15 | 15 | 25 | 0 | 2024-08-15 | CLOSED | 2024-09-13 |   |
| 3 | R23-0003 | 3 | 3 | 3 | AS | 2023-08-16 | 2023-08-16 | 16 | 42 | 8 | 2025-05-16 | CLOSED | 2025-05-22 |   |
| 4 | R23-0004 | 4 | 4 | 4 | AS | 2023-08-16 | 2023-08-16 | 16 | 42 | 8 | 2024-09-16 | CLOSED | 2024-10-07 |   |
| 5 | R23-0005 | 5 | 5 | 5 | AS | 2023-08-17 | 2023-08-17 | 17 | 42 | 8 | 2025-04-17 | CLOSED | 2025-04-24 |   |
| 6 | R23-0006 | 6 | 6 | 6 | VA | 2023-08-18 | 2023-08-18 | 18 | 22 | 4.5 | 2026-01-18 | ACTIVE |   |   |
| 7 | R23-0007 | 7 | 7 | 7 | CL | 2023-08-18 | 2023-08-18 | 18 | 25 | 0 | 2025-08-18 | CLOSED | 2025-08-20 |   |
| 8 | R23-0008 | 1 | 8 | 8 | TS | 2023-08-18 | 2023-08-18 | 18 | 56 | 9 | 2023-11-18 | CLOSED | 2023-11-21 |   |
| 9 | R23-0009 | 8 | 9 | 9 | VN | 2023-08-18 | 2023-08-18 | 18 | 19.5 | 4.5 | 2026-01-18 | ACTIVE |   |   |
| 10 | R23-0010 | 9 | 10 | 10 | AS | 2023-08-18 | 2023-08-18 | 18 | 42 | 8 | 2025-04-18 | CLOSED | 2025-04-24 |   |
| 11 | R23-0011 | 10 | 11 | 11 | CL | 2023-08-18 | 2023-08-18 | 18 | 25 | 5 | 2023-11-18 | CLOSED | 2023-11-22 |   |
| 12 | R23-0012 | 11 | 12 | 12 | AS | 2023-08-19 | 2023-08-19 | 19 | 42 | 8 | 2024-07-19 | CLOSED | 2024-08-12 |   |
| 13 | R23-0013 | 12 | 13 | 13 | AS | 2023-08-19 | 2023-08-19 | 19 | 42 | 8 | 2025-07-19 | CLOSED | 2025-07-24 |   |
| 14 | R23-0014 | 13 | 14 | 14 | VN | 2023-08-19 | 2023-08-19 | 19 | 15.6 | 0 | 2026-01-19 | ACTIVE |   | Sibling, 2nd instrument 20% off rent per Lisa |
| 15 | R23-0015 | 14 | 15 | 15 | FL | 2023-08-19 | 2023-08-19 | 19 | 24 | 0 | 2026-01-19 | ACTIVE |   |   |

… (1,875 more rows in the original file)

**Table: contract\_events** (1,108 rows)

| event\_id | contract\_id | event | event\_date | detail |
|---|---|---|---|---|
| 1 | 30 | CLOSED | 2023-10-16 |   |
| 2 | 82 | CLOSED | 2023-11-01 |   |
| 3 | 188 | CLOSED | 2023-11-05 |   |
| 4 | 262 | CLOSED | 2023-11-07 |   |
| 5 | 232 | CLOSED | 2023-11-10 |   |
| 6 | 8 | CLOSED | 2023-11-21 |   |
| 7 | 107 | CLOSED | 2023-11-21 |   |
| 8 | 11 | CLOSED | 2023-11-22 |   |
| 9 | 90 | CLOSED | 2023-11-22 |   |
| 10 | 67 | CLOSED | 2023-11-24 |   |
| 11 | 357 | CLOSED | 2023-12-01 |   |
| 12 | 235 | CLOSED | 2023-12-10 |   |
| 13 | 176 | CLOSED | 2023-12-11 |   |
| 14 | 302 | CLOSED | 2023-12-13 |   |
| 15 | 246 | CLOSED | 2023-12-15 |   |

… (1,093 more rows in the original file)

**Table: charges** (22,554 rows)

| charge\_id | contract\_id | period | kind | charge\_date | rent | maint | tax | total | status |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 2023-08 | RENT | 2023-08-15 | 27.5 | 0 | 2.48 | 29.98 | PAID |
| 2 | 2 | 2023-08 | RENT | 2023-08-15 | 25 | 0 | 2.25 | 27.25 | PAID |
| 3 | 3 | 2023-08 | RENT | 2023-08-16 | 42 | 8 | 4.5 | 54.5 | PAID |
| 4 | 4 | 2023-08 | RENT | 2023-08-16 | 42 | 8 | 4.45 | 54.45 | PAID |
| 5 | 5 | 2023-08 | RENT | 2023-08-17 | 42 | 8 | 4.45 | 54.45 | PAID |
| 6 | 6 | 2023-08 | RENT | 2023-08-18 | 22 | 4.5 | 2.38 | 28.88 | PAID |
| 7 | 7 | 2023-08 | RENT | 2023-08-18 | 25 | 0 | 2.23 | 27.23 | PAID |
| 8 | 8 | 2023-08 | RENT | 2023-08-18 | 56 | 9 | 5.85 | 70.85 | PAID |
| 9 | 9 | 2023-08 | RENT | 2023-08-18 | 19.5 | 4.5 | 1.99 | 25.99 | PAID |
| 10 | 10 | 2023-08 | RENT | 2023-08-18 | 42 | 8 | 4.5 | 54.5 | PAID |
| 11 | 11 | 2023-08 | RENT | 2023-08-18 | 25 | 5 | 2.7 | 32.7 | PAID |
| 12 | 12 | 2023-08 | RENT | 2023-08-19 | 42 | 8 | 4.45 | 54.45 | PAID |
| 13 | 13 | 2023-08 | RENT | 2023-08-19 | 42 | 8 | 4.5 | 54.5 | PAID |
| 14 | 14 | 2023-08 | RENT | 2023-08-19 | 15.6 | 0 | 1.39 | 16.99 | PAID |
| 15 | 15 | 2023-08 | RENT | 2023-08-19 | 24 | 0 | 1.99 | 25.99 | PAID |

… (22,539 more rows in the original file)

**Table: payments** (22,634 rows)

| payment\_id | charge\_id | paid\_on | amount | method | ref |
|---|---|---|---|---|---|
| 1 | 2 | 2023-08-15 | 27.25 | CARD |   |
| 2 | 5 | 2023-08-17 | 54.45 | CARD |   |
| 3 | 6 | 2023-08-18 | 28.88 | CARD |   |
| 4 | 7 | 2023-08-18 | 27.23 | CARD |   |
| 5 | 9 | 2023-08-18 | 25.99 | CARD |   |
| 6 | 10 | 2023-08-18 | 54.5 | CARD |   |
| 7 | 4 | 2023-08-19 | 54.45 | CHECK | 7362 |
| 8 | 8 | 2023-08-19 | 70.85 | CHECK | 5049 |
| 9 | 12 | 2023-08-19 | 54.45 | CARD |   |
| 10 | 13 | 2023-08-19 | 54.5 | CARD |   |
| 11 | 14 | 2023-08-19 | 16.99 | CARD |   |
| 12 | 15 | 2023-08-19 | 25.99 | CARD |   |
| 13 | 17 | 2023-08-19 | 23.98 | CARD |   |
| 14 | 18 | 2023-08-20 | 21.24 | CARD |   |
| 15 | 22 | 2023-08-20 | 77.43 | CARD |   |

… (22,619 more rows in the original file)

**Table: credit\_adjustments** (409 rows)

| adj\_id | contract\_id | adj\_date | amount | reason | entered\_by |
|---|---|---|---|---|---|
| 1 | 1 | 2023-08-15 | 336 | Exchange, credit carried from R24-0682 | LH |
| 2 | 6 | 2023-08-18 | 216 | Exchange, credit carried from R24-0096 | JL |
| 3 | 10 | 2023-08-18 | 420 | Exchange, credit carried from R23-0017 | JL |
| 4 | 22 | 2023-08-20 | 96 | Exchange, credit carried from R24-0422 | JL |
| 5 | 23 | 2023-08-21 | 78 | Exchange, credit carried from R23-0256 | LH |
| 6 | 40 | 2023-08-25 | 144 | Exchange, credit carried from R23-0028 | LH |
| 7 | 44 | 2023-08-25 | 75 | Exchange, credit carried from R24-0515 | DB |
| 8 | 58 | 2023-08-26 | 175.5 | Exchange, credit carried from R23-0625 | LH |
| 9 | 59 | 2023-08-26 | 275 | Exchange, credit carried from R24-0188 | LH |
| 10 | 64 | 2023-08-27 | 110 | Exchange, credit carried from R24-0236 | DB |
| 11 | 66 | 2023-08-27 | 462 | Exchange, credit carried from R24-0223 | JL |
| 12 | 69 | 2023-08-27 | 144 | Exchange, credit carried from R24-0032 | LH |
| 13 | 74 | 2023-08-27 | 97.5 | Exchange, credit carried from R24-0064 | DB |
| 14 | 75 | 2023-08-28 | 192 | Exchange, credit carried from R23-0315 | LH |
| 15 | 77 | 2023-08-28 | 210 | Exchange, credit carried from R23-0528 | DB |

… (394 more rows in the original file)

**Table: autopay\_cards** (1,264 rows)

| contract\_id | cardholder | processor\_token | brand | last4 | exp | added\_on | active |
|---|---|---|---|---|---|---|---|
| 2 | Scott Wilcox | tok\_nvw4p3p2nvu5eqzg | MC | 3708 | 03/28 | 2023-08-15 | 0 |
| 5 | Tina Jensen | tok\_hvgc8aa69derv9c8 | MC | 5661 | 10/28 | 2023-08-17 | 0 |
| 6 | Carla Benning | tok\_mxksga4r5dcgpvv3 | MC | 3459 | 12/28 | 2023-08-18 | 1 |
| 7 | Carla Gustafson | tok\_whsjseqwpj6hyv2s | VISA | 7330 | 12/27 | 2023-08-18 | 0 |
| 9 | Elena Ellison | tok\_gcg5psrxcpahj8by | DISC | 0252 | 10/27 | 2023-08-18 | 1 |
| 10 | Olga Rasmussen | tok\_rkmfpbxvcxu83pdj | MC | 9378 | 12/29 | 2023-08-18 | 0 |
| 12 | Luis Renner | tok\_pf2k8j4t82kh2at5 | MC | 9990 | 10/29 | 2023-08-19 | 0 |
| 13 | Derek McCabe | tok\_4fr89e8dpufzt75s | AMEX | 9422 | 08/28 | 2023-08-19 | 0 |
| 14 | Neil Ridgeway | tok\_qzp4guzj6pxezzp2 | MC | 4755 | 12/26 | 2023-08-19 | 1 |
| 15 | Denise Talbot | tok\_p5g72nn4yp48xggz | MC | 0217 | 03/26 | 2023-08-19 | 1 |
| 17 | Pete Larkin | tok\_4uvq8b356g849avw | VISA | 3869 | 05/30 | 2023-08-19 | 0 |
| 18 | Luis Dahlgren | tok\_h39wc2bqjxfz62m6 | VISA | 7831 | 10/29 | 2023-08-20 | 0 |
| 22 | Scott Eckhart | tok\_dr984w6mer7nvwrw | VISA | 0856 | 12/26 | 2023-08-20 | 1 |
| 23 | Wendy Nguyen | tok\_f8tp3ej386zu2gmw | VISA | 6317 | 07/26 | 2023-08-21 | 1 |
| 24 | Scott Sandoval | tok\_hrygc2b7cuxkucy2 | MC | 2877 | 07/28 | 2023-08-21 | 0 |

… (1,249 more rows in the original file)

## server\_notes.txt

[Open the file](inputs/server_notes.txt) · text, 2 KB

```
RENTAL SERVER - HOW IT RUNS                              last touched 2026-02-18 SG

Box
  Small Ubuntu 24.04 machine on the shelf in the back office, "treble".
  Python 3.12, SQLite 3.45. Counter app runs as a service (rental-counter), two
  tablets and Joyce's PC talk to it all day. It keeps its database connection open.
  Database: /srv/rentals/rentals.db   (WAL mode, so the job and the counter don't block each other)
  Code:     /srv/rentals/current  ->  /srv/rentals/app-4.0

Cron (user rentals)
  0  2 * * *   sqlite3 /srv/rentals/rentals.db ".backup /srv/rentals/nightly/rentals_$(date +\%u).db"
  0  5 * * *   cd /srv/rentals/current && python3 rental_app.py bill
  30 5 * * *   cd /srv/rentals/current && python3 rental_app.py bill
               # second pass because Ubuntu sometimes reboots itself for updates around 5.
               # Normal mornings the second one finds nothing to do.
  45 5 * * *   card batch goes to the processor, results post back as payments by 6

  (rental_app.py in each app folder is the rental_app_v40 / rental_app_v41 file in this share)

Counter
  Mon-Fri 10-6, Sat 10-5, closed Sunday. A few contracts get voided most months, nearly
  always the same day they were written. Feb 16-17 we voided four practice ones.

Upgrade plan for 4.1, Saturday Feb 28
  20:00  1. cp /srv/rentals/rentals.db /srv/rentals/before_41.db
         2. python3 dbconn.py upgrade --db /srv/rentals/rentals.db --script 041_upgrade.sql
         3. row counts it prints should match the day's counts for contracts, charges, payments
         4. point "current" at app-4.1, restart rental-counter
            (counter app can stay up until this step, the upgrade takes a couple of seconds)
  05:00  First 4.1 billing run, Sunday Mar 1
  Going back: cp /srv/rentals/before_41.db /srv/rentals/rentals.db, point "current" at
  app-4.0, restart rental-counter. We can do that any time in the first week if
  something looks off.

Test copies
  The file on the share (rentals_copy_2026-02-17.db) was taken with .backup on Tuesday Feb 17
  after closing. Family names, phones, emails and card tokens are swapped for made-up ones,
  everything else is as it was. dbconn.py is the same file live and in the 4.1 folder.
```

## sven\_test\_notes.txt

[Open the file](inputs/sven_test_notes.txt) · text, 2 KB

```
4.1 TEST NOTES - Sven, Tue Feb 17 (evening), on my laptop

$ cp rentals_copy_2026-02-17.db t41.db
$ time sqlite3 t41.db < 041_upgrade.sql
real    0m0.38s      no errors

user_version: 41     integrity_check: ok     foreign_key_check: (nothing)

rows                       4.0     4.1
contracts                 1890    1890
charges                  22554   22554
payments                 22634   22634
credit_adjustments         409     406
families                  1529    1529
students                  1890    1890
instruments               1197    1197
contract_lines               -    1890

January by tax area, v_monthly_revenue (rent|maint|tax|late|total)
4.0
CNTY|3656.1|517.0|346.45|45.0|4564.55
SPOK|18136.4|2489.0|1876.64|225.0|22727.04
VALY|8208.8|1246.0|850.58|172.5|10477.88
4.1 (cents)
CNTY|365610|51700|34645|4500|456455
SPOK|1813640|248900|187664|22500|2272704
VALY|820880|124600|85058|17250|1047788
Matches Joyce's close.

Buyout, a handful picked from the list (4.0 / 4.1)
  R23-0407      325.00      325.00
  R24-0483      580.00      580.00
  R24-0485      600.00      600.00
  R25-0217      595.00      595.00
  R25-0354      923.50      923.50

Two instruments on one contract
  TEST-1 signed 2026-03-02, CL-0062 + CE-0334, contract_id 1930
  line 1  rent 2500  maint 500
  line 2  rent 3040  maint 700
  bill --date 2026-03-02, charges on TEST-1:
   2026-03  2500  500  270  3270  OPEN
   2026-03  3040  700  337  4077  OPEN
  ran it again: still 2 charges
  paid the first one by check: status PAID

All good from my side.
```
