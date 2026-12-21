-- CylTrack  schema.sql      go-live 01/02/2026
-- Builds an empty cyltrack.db.  sqlite3 cyltrack.db < schema.sql

CREATE TABLE branch (
  branch_id   TEXT PRIMARY KEY,
  name        TEXT NOT NULL,
  address     TEXT,
  city        TEXT,
  state       TEXT,
  phone       TEXT
);

CREATE TABLE customer (
  cust_no     TEXT PRIMARY KEY,
  name        TEXT NOT NULL,
  branch_id   TEXT NOT NULL REFERENCES branch(branch_id),
  class       TEXT NOT NULL,              -- IND industrial, MED medical, LAB
  status      TEXT NOT NULL DEFAULT 'A',  -- A active, C closed
  status_date TEXT NOT NULL,
  terms       TEXT
);

CREATE TABLE product (
  product_code TEXT PRIMARY KEY,
  description  TEXT NOT NULL,
  gas_group    TEXT NOT NULL,
  cyl_per_unit INTEGER NOT NULL DEFAULT 1 -- cradles are handled as one unit
);

CREATE TABLE rent_rate (
  rate_id     INTEGER PRIMARY KEY,
  cust_no     TEXT REFERENCES customer(cust_no),  -- NULL = list price
  gas_group   TEXT NOT NULL,
  daily_rate  NUMERIC NOT NULL,                   -- dollars per cylinder per day
  eff_from    TEXT NOT NULL,
  eff_to      TEXT                                -- last day in force, NULL = open
);

CREATE TABLE lease (
  lease_id    INTEGER PRIMARY KEY,
  cust_no     TEXT NOT NULL REFERENCES customer(cust_no),
  gas_group   TEXT NOT NULL,
  qty         INTEGER NOT NULL,                   -- cylinders
  start_date  TEXT NOT NULL,
  end_date    TEXT NOT NULL,                      -- last day in force
  contract_no TEXT
);

CREATE TABLE device (
  device_id   TEXT PRIMARY KEY,
  branch_id   TEXT NOT NULL REFERENCES branch(branch_id),
  model       TEXT,
  serial_no   TEXT
);

-- One row for every line the sync service receives from a handheld.
CREATE TABLE scan_raw (
  raw_id          INTEGER PRIMARY KEY,
  device_id       TEXT NOT NULL REFERENCES device(device_id),
  seq             INTEGER NOT NULL,       -- line counter on the handheld
  scan_uuid       TEXT NOT NULL,
  ticket_no       TEXT NOT NULL,
  cust_no         TEXT NOT NULL,
  product_code    TEXT,
  direction       TEXT NOT NULL CHECK (direction IN ('D','R','V')), -- deliver, return, void ticket
  qty             INTEGER NOT NULL,
  scanned_at_utc  TEXT NOT NULL,
  received_at_utc TEXT NOT NULL,
  posted_batch    INTEGER
);
CREATE INDEX ix_raw_uuid   ON scan_raw(scan_uuid);
CREATE INDEX ix_raw_ticket ON scan_raw(ticket_no);

CREATE TABLE batch_run (
  batch_id    INTEGER PRIMARY KEY,
  started_at  TEXT NOT NULL,
  finished_at TEXT,
  status      TEXT NOT NULL,
  rows_read   INTEGER,
  rows_posted INTEGER
);

CREATE TABLE period (
  period      TEXT PRIMARY KEY,           -- YYYY-MM
  status      TEXT NOT NULL CHECK (status IN ('OPEN','CLOSED')),
  closed_at   TEXT
);

-- The books. Balance on any day = sum of qty with move_date up to that day.
CREATE TABLE ledger (
  ledger_id    INTEGER PRIMARY KEY,
  raw_id       INTEGER REFERENCES scan_raw(raw_id),
  cust_no      TEXT NOT NULL REFERENCES customer(cust_no),
  product_code TEXT NOT NULL REFERENCES product(product_code),
  move_date    TEXT NOT NULL,
  qty          INTEGER NOT NULL,          -- + to customer, - from customer, in units
  type         TEXT NOT NULL CHECK (type IN ('OPEN','MOVE','ADJ','REV')),
  period       TEXT NOT NULL REFERENCES period(period),
  batch_id     INTEGER REFERENCES batch_run(batch_id),
  posted_at    TEXT NOT NULL,
  posted_by    TEXT NOT NULL,
  note         TEXT,
  reverses_id  INTEGER REFERENCES ledger(ledger_id)
);
CREATE INDEX ix_ledger_cust ON ledger(cust_no, product_code, move_date);
CREATE INDEX ix_ledger_raw  ON ledger(raw_id);

-- What the counter screen shows.
CREATE TABLE balance (
  cust_no      TEXT NOT NULL REFERENCES customer(cust_no),
  product_code TEXT NOT NULL REFERENCES product(product_code),
  on_hand      INTEGER NOT NULL,
  updated_at   TEXT NOT NULL,
  PRIMARY KEY (cust_no, product_code)
);

CREATE TABLE rent_line (
  rent_line_id INTEGER PRIMARY KEY,
  period       TEXT NOT NULL REFERENCES period(period),
  cust_no      TEXT NOT NULL REFERENCES customer(cust_no),
  gas_group    TEXT NOT NULL,
  cyl_days     INTEGER NOT NULL,          -- billable, after leases
  amount       NUMERIC NOT NULL,
  status       TEXT NOT NULL CHECK (status IN ('DRAFT','INVOICED')),
  run_at       TEXT NOT NULL
);
CREATE INDEX ix_rent_line ON rent_line(period, cust_no);

CREATE TABLE job_param (                  -- one row, set by cyljob.py
  batch_id INTEGER,
  period   TEXT,
  run_at   TEXT
);
INSERT INTO job_param VALUES (NULL, NULL, NULL);

CREATE TRIGGER trg_ledger_no_update BEFORE UPDATE ON ledger
BEGIN
  SELECT RAISE(ABORT, 'ledger is append-only');
END;

CREATE TRIGGER trg_ledger_no_delete BEFORE DELETE ON ledger
BEGIN
  SELECT RAISE(ABORT, 'ledger is append-only');
END;

-- Keeps closed months closed.
CREATE TRIGGER trg_ledger_closed BEFORE INSERT ON ledger
WHEN (SELECT status FROM period WHERE period = NEW.period) = 'CLOSED'
BEGIN
  SELECT RAISE(IGNORE);
END;
