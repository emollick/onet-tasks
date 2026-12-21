-- GinLedger 7.3 -> 7.4 data upgrade
-- upgrade_73_to_74.sql   DRAFT 3   E. Kowalski   2026-01-09
-- Run by the installer:  sqlite3 <gin>.db < upgrade_73_to_74.sql
-- Installer takes a copy of the gin file first; going back = put the copy back.

-- ---------------------------------------------------------------
-- 1. Dates to YYYY-MM-DD, converted in place
-- ---------------------------------------------------------------
UPDATE load       SET delivered_on   = substr(delivered_on,7,4)  ||'-'||substr(delivered_on,1,2)  ||'-'||substr(delivered_on,4,2);
UPDATE bale       SET ginned_on      = substr(ginned_on,7,4)     ||'-'||substr(ginned_on,1,2)     ||'-'||substr(ginned_on,4,2);
UPDATE settlement SET settled_on     = substr(settled_on,7,4)    ||'-'||substr(settled_on,1,2)    ||'-'||substr(settled_on,4,2);
UPDATE rate       SET effective_from = substr(effective_from,7,4)||'-'||substr(effective_from,1,2)||'-'||substr(effective_from,4,2);

-- ---------------------------------------------------------------
-- 2. Money to whole cents
--    Old dollar columns stay in the file for one release (rollback).
--    7.4 does not write to them.
-- ---------------------------------------------------------------
ALTER TABLE settlement ADD COLUMN gin_cents     INTEGER;
ALTER TABLE settlement ADD COLUMN bagtie_cents  INTEGER;
ALTER TABLE settlement ADD COLUMN drying_cents  INTEGER;
ALTER TABLE settlement ADD COLUMN hauling_cents INTEGER;
ALTER TABLE settlement ADD COLUMN seed_cents    INTEGER;
ALTER TABLE settlement ADD COLUMN net_cents     INTEGER;
UPDATE settlement SET
       gin_cents     = CAST(gin_charge  * 100 AS INTEGER),
       bagtie_cents  = CAST(bag_tie     * 100 AS INTEGER),
       drying_cents  = CAST(drying      * 100 AS INTEGER),
       hauling_cents = CAST(hauling     * 100 AS INTEGER),
       seed_cents    = CAST(seed_credit * 100 AS INTEGER),
       net_cents     = CAST(net_amount  * 100 AS INTEGER);

ALTER TABLE settlement_payee ADD COLUMN amount_cents INTEGER;
UPDATE settlement_payee SET amount_cents = CAST(amount * 100 AS INTEGER);

-- ---------------------------------------------------------------
-- 3. Shares: one row per party, in basis points (25% = 2500)
--    account.landlord_id / landlord_pct stay for one release, as above.
-- ---------------------------------------------------------------
CREATE TABLE account_share (
    account_no  TEXT    NOT NULL REFERENCES account(account_no),
    party_id    INTEGER NOT NULL REFERENCES party(party_id),
    role        TEXT    NOT NULL CHECK (role IN ('OPERATOR','LANDLORD')),
    share_bp    INTEGER,
    PRIMARY KEY (account_no, role)
);
INSERT INTO account_share (account_no, party_id, role, share_bp)
SELECT account_no, operator_id, 'OPERATOR', CAST(ROUND((100 - landlord_pct) * 100) AS INTEGER) FROM account;
INSERT INTO account_share (account_no, party_id, role, share_bp)
SELECT account_no, landlord_id, 'LANDLORD', CAST(ROUND(landlord_pct * 100) AS INTEGER)
  FROM account WHERE landlord_pct > 0;

-- ---------------------------------------------------------------
-- 4. Flag settlements for the Recalculate batch
-- ---------------------------------------------------------------
ALTER TABLE settlement ADD COLUMN recalc_due INTEGER NOT NULL DEFAULT 0;
UPDATE settlement SET recalc_due = 1 WHERE status <> 'VOID';

-- ---------------------------------------------------------------
-- 5. Version stamp
-- ---------------------------------------------------------------
UPDATE app_meta SET value = '7.4' WHERE key = 'schema_version';
