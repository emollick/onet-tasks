-- YardTicket schema, 3.4.0-rc2
-- SQLite. Money is whole cents, weight is whole pounds, dates are ISO text.

PRAGMA foreign_keys = ON;

CREATE TABLE settings (
    name   TEXT PRIMARY KEY,
    value  TEXT NOT NULL
);

CREATE TABLE customers (
    customer_id  INTEGER PRIMARY KEY,
    name         TEXT    NOT NULL,
    price_group  TEXT    NOT NULL DEFAULT 'STD',
    id_number    TEXT,
    id_expiry    TEXT,
    on_hold      INTEGER NOT NULL DEFAULT 0 CHECK (on_hold IN (0, 1))
);

CREATE TABLE trucks (
    truck_id     TEXT    PRIMARY KEY,
    customer_id  INTEGER NOT NULL REFERENCES customers (customer_id),
    plate        TEXT    NOT NULL,
    tare_lb      INTEGER NOT NULL CHECK (tare_lb > 0),
    tared_on     TEXT    NOT NULL
);

CREATE TABLE commodities (
    code         TEXT    PRIMARY KEY,
    description  TEXT    NOT NULL,
    unit         TEXT    NOT NULL CHECK (unit IN ('LB', 'CWT', 'NT', 'GT')),
    restricted   INTEGER NOT NULL DEFAULT 0 CHECK (restricted IN (0, 1)),
    active       INTEGER NOT NULL DEFAULT 1 CHECK (active IN (0, 1))
);

CREATE TABLE prices (
    commodity    TEXT    NOT NULL REFERENCES commodities (code),
    price_group  TEXT    NOT NULL,
    effective    TEXT    NOT NULL,
    price_cents  INTEGER NOT NULL CHECK (price_cents > 0),
    PRIMARY KEY (commodity, price_group, effective)
);

CREATE TABLE tickets (
    ticket_id       INTEGER PRIMARY KEY,
    ticket_no       TEXT    NOT NULL UNIQUE,
    customer_id     INTEGER NOT NULL REFERENCES customers (customer_id),
    truck_id        TEXT    REFERENCES trucks (truck_id),
    status          TEXT    NOT NULL DEFAULT 'OPEN'
                            CHECK (status IN ('OPEN', 'POSTED', 'VOID')),
    opened_at       TEXT    NOT NULL,
    posted_at       TEXT,
    posted_by       TEXT,
    pay_method      TEXT    CHECK (pay_method IN ('CASH', 'CHECK', 'ACH')),
    total_cents     INTEGER,
    rounding_cents  INTEGER,            -- new in 3.4
    payout_cents    INTEGER,            -- new in 3.4
    voided_at       TEXT,
    voided_by       TEXT,
    void_reason     TEXT
);

CREATE TABLE ticket_lines (
    line_id      INTEGER PRIMARY KEY,
    ticket_id    INTEGER NOT NULL REFERENCES tickets (ticket_id),
    line_no      INTEGER NOT NULL,
    commodity    TEXT    NOT NULL REFERENCES commodities (code),
    scale        TEXT    NOT NULL CHECK (scale IN ('T', 'F')),
    gross_lb     INTEGER NOT NULL,
    tare_lb      INTEGER NOT NULL,
    ded_type     TEXT    CHECK (ded_type IN ('PCT', 'LB')),
    ded_value    REAL,
    ded_lb       INTEGER NOT NULL DEFAULT 0,
    net_lb       INTEGER NOT NULL,
    price_cents  INTEGER,
    ext_cents    INTEGER,
    UNIQUE (ticket_id, line_no)
);

CREATE TABLE inventory (
    commodity   TEXT    PRIMARY KEY REFERENCES commodities (code),
    opening_lb  INTEGER NOT NULL DEFAULT 0,
    on_hand_lb  INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE inventory_moves (
    move_id    INTEGER PRIMARY KEY,
    ticket_id  INTEGER NOT NULL REFERENCES tickets (ticket_id),
    commodity  TEXT    NOT NULL REFERENCES commodities (code),
    kind       TEXT    NOT NULL CHECK (kind IN ('RECEIPT', 'VOID')),
    lb         INTEGER NOT NULL,
    moved_at   TEXT    NOT NULL
);

CREATE TABLE payments (
    payment_id    INTEGER PRIMARY KEY,
    ticket_id     INTEGER NOT NULL REFERENCES tickets (ticket_id),
    method        TEXT    NOT NULL CHECK (method IN ('CASH', 'CHECK', 'ACH')),
    amount_cents  INTEGER NOT NULL,
    status        TEXT    NOT NULL DEFAULT 'PAID' CHECK (status IN ('PAID', 'VOID')),
    paid_at       TEXT    NOT NULL
);

CREATE TABLE cash_drawer (
    drawer_id      INTEGER PRIMARY KEY CHECK (drawer_id = 1),
    opening_cents  INTEGER NOT NULL,
    balance_cents  INTEGER NOT NULL
);

CREATE TABLE audit_log (
    audit_id   INTEGER PRIMARY KEY,
    ticket_id  INTEGER NOT NULL REFERENCES tickets (ticket_id),
    action     TEXT    NOT NULL CHECK (action IN ('POST', 'VOID')),
    username   TEXT    NOT NULL,
    logged_at  TEXT    NOT NULL,
    detail     TEXT
);
