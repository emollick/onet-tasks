-- Position under Agreement RS-2026-009 for any Measurement Date.
-- sqlite3 verdigris_collateral_repository.db
-- .headers on
-- .mode column
-- .parameter set :measurement_date "'2026-07-31'"
-- .read position_query.sql
-- In a tool without parameters, put the date in quotes in place of :measurement_date.

-- 1. By borrower
SELECT * FROM v_position WHERE measurement_date = :measurement_date ORDER BY loan_no;

-- 2. By borrower and grain
SELECT * FROM v_position_grain WHERE measurement_date = :measurement_date ORDER BY borrower, grain;

-- 3. By receipt, each with the ledger events behind it
SELECT * FROM v_position_receipt WHERE measurement_date = :measurement_date ORDER BY borrower, receipt_id;

-- 4. Subsequent Entries (clause 3.1)
SELECT * FROM v_subsequent_entry WHERE measurement_date = :measurement_date ORDER BY borrower, receipt_id;
