-- ---------------------------------------------------------------------
-- CIST 2247, section LSM-01, Fall 2026.  Homework 4 load script.
--
-- Run it in Window A with:   \i hw4_load.sql
--
-- It makes four small tables in your own schema and fills them. You can run
-- it again at any time, and it puts everything back to the start.
-- All the tables begin with hw4_, so nothing from earlier homework is touched.
--
-- Names and numbers of merchants, accounts and payouts are invented.
-- ---------------------------------------------------------------------

\set ON_ERROR_STOP off
\set QUIET on

-- End any transaction left open in this window.
SET client_min_messages = error;
ROLLBACK;
SET client_min_messages = warning;

-- If your other window still has a transaction open on these tables, this
-- block disconnects it. Its unfinished work is rolled back by the server.
-- You do not need to read or change this block.
DO $$
DECLARE
  t text;
BEGIN
  PERFORM set_config('lock_timeout', '2s', true);
  FOREACH t IN ARRAY ARRAY['hw4_ledger_entries', 'hw4_payouts', 'hw4_accounts', 'hw4_merchants'] LOOP
    IF to_regclass(t) IS NOT NULL THEN
      EXECUTE format('LOCK TABLE %I IN ACCESS EXCLUSIVE MODE', t);
    END IF;
  END LOOP;
EXCEPTION WHEN lock_not_available THEN
  PERFORM pg_terminate_backend(pid)
     FROM pg_stat_activity
    WHERE usename = current_user
      AND pid <> pg_backend_pid();
  PERFORM pg_sleep(0.5);
  RAISE WARNING 'Your other window had a transaction open, so it was disconnected. Press Enter there until you see a prompt, then paste its settings again (Set-up, step 2).';
END $$;

\set ON_ERROR_STOP on

BEGIN;

DROP TABLE IF EXISTS hw4_ledger_entries, hw4_payouts, hw4_accounts, hw4_merchants;

CREATE TABLE hw4_merchants (
    merchant_id   text          PRIMARY KEY,
    dba_name      text          NOT NULL,
    min_combined  numeric(12,2) NOT NULL DEFAULT 0   -- lowest total allowed across the merchant's accounts
);

CREATE TABLE hw4_accounts (
    acct_no       text          PRIMARY KEY,
    merchant_id   text          NOT NULL REFERENCES hw4_merchants,
    kind          text          NOT NULL CHECK (kind IN ('OPERATING', 'DEFERRED')),
    balance       numeric(12,2) NOT NULL
);

CREATE TABLE hw4_payouts (
    payout_id     text          PRIMARY KEY,
    merchant_id   text          NOT NULL REFERENCES hw4_merchants,
    acct_no       text          NOT NULL REFERENCES hw4_accounts,
    amount        numeric(12,2) NOT NULL CHECK (amount > 0),
    status        text          NOT NULL CHECK (status IN ('PAID', 'DECLINED', 'REVERSED')),
    settle_date   date          NOT NULL
);

CREATE TABLE hw4_ledger_entries (
    entry_id      bigint        GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    acct_no       text          NOT NULL REFERENCES hw4_accounts,
    amount        numeric(12,2) NOT NULL,
    kind          text          NOT NULL             -- OPENING, MONTHLY_FEE, CHARGEBACK_REV
);

INSERT INTO hw4_merchants VALUES
    ('MX-611', 'Tamarack Music Hall', 35000.00),
    ('MX-734', 'Larkspur Florist',        0.00),
    ('MX-582', 'Quillfeather Books',   8000.00);

INSERT INTO hw4_accounts VALUES
    ('A-8301', 'MX-611', 'OPERATING', 31250.00),
    ('A-8302', 'MX-611', 'DEFERRED',  28400.00),
    ('A-9415', 'MX-734', 'OPERATING', 14820.50),
    ('A-6207', 'MX-582', 'OPERATING', 22310.00),
    ('A-6208', 'MX-582', 'DEFERRED',   4905.00);

INSERT INTO hw4_ledger_entries (acct_no, amount, kind)
SELECT acct_no, balance, 'OPENING' FROM hw4_accounts ORDER BY acct_no;

COMMIT;

\set ON_ERROR_STOP off
RESET client_min_messages;

\echo
\echo 'Homework 4 is loaded. Check that you see the five accounts below, and 0 payouts.'
\echo
SELECT m.dba_name, a.merchant_id, a.acct_no, a.kind, a.balance, m.min_combined
  FROM hw4_accounts a JOIN hw4_merchants m USING (merchant_id)
 ORDER BY a.merchant_id, a.acct_no;
SELECT count(*) AS payouts FROM hw4_payouts;
\set QUIET off
