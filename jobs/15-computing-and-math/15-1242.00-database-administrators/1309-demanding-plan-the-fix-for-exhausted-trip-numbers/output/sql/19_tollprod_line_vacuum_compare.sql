-- 19  tollprod  Vacuum and analyze the copy of billing.invoice_line and compare it with the original. Online.
-- CHG0051877.  Run as postgres on tollprod-db1. Planned 1 h 28 min + 46 min.
\set ON_ERROR_STOP on
\timing on
VACUUM (FREEZE, ANALYZE) chg_new.invoice_line;

CREATE OR REPLACE PROCEDURE chg_ctl.compare_line() LANGUAGE plpgsql AS $$
DECLARE lo bigint := 0; step bigint := 50000000; top bigint; v_bad int;
BEGIN
  SELECT last_value + step INTO top FROM billing.invoice_line_invoice_line_id_seq;
  DELETE FROM chg_ctl.compare WHERE tbl = 'billing.invoice_line';
  WHILE lo < top AND lo < 2147483647 LOOP
    INSERT INTO chg_ctl.compare(tbl, part, rows_old, rows_new, cents_old, cents_new, fingerprint_old, fingerprint_new, ok)
    SELECT 'billing.invoice_line', lpad((lo / 1000000)::text, 4, '0') || 'M', o.n, w.n, o.c, w.c, o.f, w.f, (o.n, o.c, o.f) IS NOT DISTINCT FROM (w.n, w.c, w.f)
      FROM (SELECT count(*) n, sum(amount_cents) c, sum(hashint8extended(invoice_line_id::bigint, trip_id::bigint * 1000 + ascii(line_status))::numeric) f
              FROM billing.invoice_line WHERE invoice_line_id > lo::int AND invoice_line_id <= least(lo + step, 2147483647)::int) o,
           (SELECT count(*) n, sum(amount_cents) c, sum(hashint8extended(invoice_line_id, trip_id * 1000 + ascii(line_status))::numeric) f
              FROM chg_new.invoice_line WHERE invoice_line_id > lo AND invoice_line_id <= least(lo + step, 2147483647)) w;
    COMMIT;
    lo := lo + step;
  END LOOP;
  SELECT count(*) INTO v_bad FROM chg_ctl.compare WHERE tbl = 'billing.invoice_line' AND NOT ok;
  IF v_bad > 0 THEN RAISE EXCEPTION '% ranges do not agree, see chg_ctl.compare. Do not swap.', v_bad; END IF;
END $$;
CALL chg_ctl.compare_line();
SELECT count(*) AS ranges, count(*) FILTER (WHERE ok) AS agree, sum(rows_old) AS rows_old, sum(rows_new) AS rows_new FROM chg_ctl.compare WHERE tbl = 'billing.invoice_line';
INSERT INTO chg_ctl.milestone(name) VALUES ('line copy verified') ON CONFLICT (name) DO UPDATE SET at = clock_timestamp(), lsn = pg_current_wal_lsn();
\echo '== GATE for script 20: under 1 GB'
SELECT pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(), restart_lsn)) AS reporting_backlog FROM pg_replication_slots WHERE slot_name = 'sub_rpt';
