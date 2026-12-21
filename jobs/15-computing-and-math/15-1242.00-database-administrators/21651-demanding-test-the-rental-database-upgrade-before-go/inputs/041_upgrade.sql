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
