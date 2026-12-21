-- ============================================================================
-- 05_PRE_drop_indexes_backout.sql
-- ============================================================================
-- Purpose      : Build the three valid indexes again. The invalid one is not
--                rebuilt.
-- Objects      : inbound.ix_box_barcode, sales.ix_invoice_line_invoice,
--                sales.ix_invoice_usd
-- Rules        : IX-02, PR-03
-- Run          : Only if script 05 has to be reversed, on a weeknight. Run the
--                back-out of script 16 first if 16 has been run.
-- Expected time: about 8 minutes: 4.7 GB at 0.6 GB a minute
-- Locks        : Reads and writes go on.
-- Back out     : Run 05_PRE_drop_indexes.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 05_PRE_drop_indexes_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

SET lock_timeout = '30min';
SET statement_timeout = 0;
SET ROLE stemline_owner;
CREATE INDEX CONCURRENTLY ix_box_barcode ON inbound.box USING btree (box_barcode);
CREATE INDEX CONCURRENTLY ix_invoice_line_invoice ON sales.invoice_line USING btree (invoice_id);
CREATE INDEX CONCURRENTLY ix_invoice_usd ON sales.invoice USING btree (ref.fn_to_usd(total_amount, (currency_code)::text, invoice_date));
RESET ROLE;
RESET lock_timeout;
