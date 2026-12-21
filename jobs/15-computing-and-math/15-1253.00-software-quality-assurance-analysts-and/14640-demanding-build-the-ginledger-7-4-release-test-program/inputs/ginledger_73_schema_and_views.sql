-- GinLedger 7.3 schema, as shipped August 2025
-- One SQLite file per gin. Dates are text, MM/DD/YYYY. Money is REAL dollars.

CREATE TABLE app_meta (key TEXT PRIMARY KEY, value TEXT);

CREATE TABLE app_user (user_id TEXT PRIMARY KEY, role TEXT, active INTEGER);

CREATE TABLE party (
    party_id    INTEGER PRIMARY KEY,
    name        TEXT NOT NULL,
    kind        TEXT,               -- OPERATOR / LANDLORD
    tin         TEXT,
    phone       TEXT,
    pay_method  TEXT,               -- CHECK / ACH
    routing     TEXT,
    bank_acct   TEXT
);

CREATE TABLE account (
    account_no   TEXT PRIMARY KEY,  -- five characters, leading zeros kept
    operator_id  INTEGER NOT NULL REFERENCES party(party_id),
    landlord_id  INTEGER REFERENCES party(party_id),
    landlord_pct REAL,              -- percent of net to the landlord
    miles        REAL               -- gin to turnrow, one way
);

CREATE TABLE load (
    load_no       INTEGER PRIMARY KEY,
    account_no    TEXT NOT NULL REFERENCES account(account_no),
    delivered_on  TEXT NOT NULL,
    seedcotton_lb INTEGER NOT NULL,
    moisture      REAL,             -- probe reading, two decimals
    seed_lb       INTEGER,          -- seed weighed back to the load
    source        TEXT,             -- SCALE / HANDHELD
    settlement_no TEXT              -- null until settled
);

CREATE TABLE bale (
    bale_no    TEXT PRIMARY KEY,    -- 12-digit permanent bale ID
    load_no    INTEGER NOT NULL REFERENCES load(load_no),
    ginned_on  TEXT,
    net_lb     INTEGER NOT NULL
);

CREATE TABLE rate (
    rate_code      TEXT,
    effective_from TEXT,
    amount         REAL,
    unit           TEXT,
    PRIMARY KEY (rate_code, effective_from)
);

CREATE TABLE settlement (
    settlement_no TEXT PRIMARY KEY,
    account_no    TEXT NOT NULL REFERENCES account(account_no),
    settled_on    TEXT NOT NULL,
    status        TEXT NOT NULL,    -- DRAFT / HELD / POSTED / VOID
    replaced_by   TEXT,             -- on a VOID, the reissue
    bales         INTEGER,
    lint_lb       INTEGER,
    gin_charge    REAL,
    bag_tie       REAL,
    drying        REAL,
    hauling       REAL,
    seed_credit   REAL,
    net_amount    REAL
);

CREATE TABLE settlement_payee (
    settlement_no TEXT NOT NULL REFERENCES settlement(settlement_no),
    role          TEXT NOT NULL,    -- OPERATOR / LANDLORD
    party_id      INTEGER NOT NULL REFERENCES party(party_id),
    amount        REAL,
    paid_on       TEXT,             -- null until a check prints or the bank file goes
    PRIMARY KEY (settlement_no, role)
);

CREATE TABLE check_register (
    check_no      INTEGER PRIMARY KEY,
    settlement_no TEXT,
    party_id      INTEGER,
    amount        REAL,
    status        TEXT              -- ISSUED / VOID
);

CREATE INDEX ix_load_acct ON load(account_no);
CREATE INDEX ix_load_settlement ON load(settlement_no);
CREATE INDEX ix_bale_load ON bale(load_no);

-- ------------------------------------------------------------------
-- Views behind the Reports menu and the bank file
-- (the settlement statement, check run and open-settlements screens
--  read the tables directly and have no view)
-- ------------------------------------------------------------------

-- Reports > Weekly receipts
CREATE VIEW v_weekly_receipts AS
SELECT strftime('%Y-%W', substr(delivered_on,7,4)||'-'||substr(delivered_on,1,2)||'-'||substr(delivered_on,4,2)) AS week,
       COUNT(*) AS loads, SUM(seedcotton_lb) AS seedcotton_lb
  FROM load GROUP BY 1;

-- Reports > Moisture log
CREATE VIEW v_moisture_log AS
SELECT load_no, account_no, printf('%.1f', moisture) AS moisture_ticket, seedcotton_lb
  FROM load;

-- Reports > Bale inventory, and the warehouse receipt export
CREATE VIEW v_bale_inventory AS
SELECT b.bale_no, b.net_lb, l.account_no, b.load_no
  FROM bale b JOIN load l ON l.load_no = b.load_no;

-- Reports > Landlord statement
CREATE VIEW v_landlord_statement AS
SELECT a.landlord_id AS party_id, p.name, a.account_no, a.landlord_pct,
       s.settlement_no, s.status, s.net_amount,
       ROUND(s.net_amount * a.landlord_pct / 100.0, 2) AS landlord_share
  FROM account a
  JOIN party p ON p.party_id = a.landlord_id
  JOIN settlement s ON s.account_no = a.account_no AND s.status <> 'VOID';

-- Reports > Payables summary
CREATE VIEW v_payables_summary AS
SELECT p.party_id, p.name, p.pay_method,
       SUM(CASE WHEN s.status = 'POSTED' THEN y.amount ELSE 0 END) AS posted_unpaid,
       SUM(CASE WHEN s.status IN ('DRAFT','HELD') THEN y.amount ELSE 0 END) AS still_open
  FROM settlement_payee y
  JOIN settlement s ON s.settlement_no = y.settlement_no
  JOIN party p ON p.party_id = y.party_id
 WHERE y.paid_on IS NULL AND s.status <> 'VOID'
 GROUP BY p.party_id;

-- Payments > Bank file (ACH)
CREATE VIEW v_ach_batch AS
SELECT y.settlement_no, y.role, p.party_id, p.name, p.routing, p.bank_acct, y.amount
  FROM settlement_payee y
  JOIN settlement s ON s.settlement_no = y.settlement_no
  JOIN party p ON p.party_id = y.party_id
 WHERE s.status = 'POSTED' AND y.paid_on IS NULL
   AND p.pay_method = 'ACH' AND y.amount > 0;

-- Year end > Patronage base (pounds of lint by party at the share on file)
CREATE VIEW v_patronage_base AS
WITH lint AS (
    SELECT l.account_no, SUM(b.net_lb) AS lb
      FROM bale b JOIN load l ON l.load_no = b.load_no GROUP BY l.account_no)
SELECT a.operator_id AS party_id,
       SUM(lint.lb * (100 - IFNULL(a.landlord_pct,0)) / 100.0) AS base_lb
  FROM account a JOIN lint ON lint.account_no = a.account_no GROUP BY a.operator_id
UNION ALL
SELECT a.landlord_id, SUM(lint.lb * a.landlord_pct / 100.0)
  FROM account a JOIN lint ON lint.account_no = a.account_no
 WHERE a.landlord_pct > 0 GROUP BY a.landlord_id;

-- System > User list
CREATE VIEW v_user_list AS SELECT user_id, role, active FROM app_user;
