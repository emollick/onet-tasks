-- Luckie Street Merchant Services
-- ledger database, tables used by the payout path
-- dumped 18 August 2026, server PostgreSQL 16.3, comments added by Platform

CREATE TABLE merchants (
    merchant_id   text          PRIMARY KEY,
    dba_name      text          NOT NULL,
    min_combined  numeric(12,2) NOT NULL DEFAULT 0   -- lowest total allowed across the merchant's accounts
);

CREATE TABLE accounts (
    acct_no       text          PRIMARY KEY,
    merchant_id   text          NOT NULL REFERENCES merchants,
    kind          text          NOT NULL CHECK (kind IN ('OPERATING', 'DEFERRED')),
    balance       numeric(12,2) NOT NULL
);
CREATE INDEX accounts_merchant_idx ON accounts (merchant_id);

CREATE TABLE payouts (
    payout_id     text          PRIMARY KEY,
    merchant_id   text          NOT NULL REFERENCES merchants,
    acct_no       text          NOT NULL REFERENCES accounts,
    amount        numeric(12,2) NOT NULL CHECK (amount > 0),
    status        text          NOT NULL CHECK (status IN ('PAID', 'DECLINED', 'REVERSED')),
    settle_date   date          NOT NULL
);
CREATE INDEX payouts_settle_idx ON payouts (settle_date, status);

CREATE TABLE ledger_entries (
    entry_id      bigserial     PRIMARY KEY,
    acct_no       text          NOT NULL REFERENCES accounts,
    amount        numeric(12,2) NOT NULL,
    kind          text          NOT NULL,            -- OPENING, MONTHLY_FEE, CHARGEBACK_REV, REFUND
    entered_by    text          NOT NULL,            -- 'batch' or employee ID
    entered_at    timestamptz   NOT NULL DEFAULT now()
);

-- Account numbers ending in 1 more than the operating account are the deferred account.
