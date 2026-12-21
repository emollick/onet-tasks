-- ============================================================================
-- 23_OUT_acceptance_check.sql
-- ============================================================================
-- Purpose      : Read-only check at the end of the outage: every inventoried
--                program still has its access, the ledger job would still pick
--                the recent invoices, the scan number has room, and nothing is
--                open against the standard except what is planned.
-- Objects      : All
-- Rules        : CH-05
-- Run          : Saturday 24 October 2026, in the outage, after the last
--                change script, before Operations test.
-- Expected time: about 1 minute: reads sales.invoice (3.1 GB) once
-- Locks        : ACCESS SHARE only.
-- Back out     : Nothing to back out. If it fails, do not open the
--                applications; decide by 01:00 whether to correct or to
--                restore the 22:15 snapshot.
-- Note         : If script 19 was left out for lack of time, this script stops
--                and names DT-02 sales.order_line; if script 22 was left out,
--                KY-02 and DT-01 sales.standing_allocation. That is
--                acceptable. Anything else it names is not. Script 27 then
--                does the same.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 23_OUT_acceptance_check.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
CREATE TEMP TABLE open_item ON COMMIT DROP AS
WITH t AS (   -- tables in scope; partitions follow their parent
  SELECT c.oid, n.nspname AS s, c.relname AS r, format('%s.%s', n.nspname, c.relname) AS obj, c.relowner, c.relrowsecurity
    FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
   WHERE c.relkind IN ('r','p') AND NOT c.relispartition AND n.nspname IN ('coldchain','etl','inbound','notify','portal','procure','ref','sales','util')),
col AS (
  SELECT t.*, a.attname, a.atttypid, a.atttypmod, a.attnotnull, a.attidentity, a.attnum, format_type(a.atttypid, a.atttypmod) AS ty, pg_get_expr(d.adbin, d.adrelid) AS def
    FROM t JOIN pg_attribute a ON a.attrelid = t.oid AND a.attnum > 0 AND NOT a.attisdropped
    LEFT JOIN pg_attrdef d ON d.adrelid = t.oid AND d.adnum = a.attnum),
ix AS (SELECT i.*, t.obj, t.s, c.relname AS iname FROM pg_index i JOIN t ON t.oid = i.indrelid JOIN pg_class c ON c.oid = i.indexrelid),
fn AS (SELECT p.*, format('%s.%s', n.nspname, p.proname) AS obj FROM pg_proc p JOIN pg_namespace n ON n.oid = p.pronamespace
        WHERE n.nspname IN ('coldchain','etl','inbound','notify','portal','procure','ref','sales','util')),
rel AS (SELECT c.oid, c.relkind, c.relowner, c.relacl, c.reloptions, n.nspname AS s, c.relname AS r, format('%s.%s', n.nspname, c.relname) AS obj
          FROM pg_class c JOIN pg_namespace n ON n.oid = c.relnamespace
         WHERE c.relkind IN ('r','p','v','m','S') AND NOT c.relispartition AND n.nspname IN ('coldchain','etl','inbound','notify','portal','procure','ref','sales','util')),
acl AS (SELECT rel.obj, rel.relkind, rel.relowner, x.grantee FROM rel, aclexplode(rel.relacl) x
        UNION SELECT rel.obj, rel.relkind, rel.relowner, x.grantee FROM rel JOIN pg_attribute a ON a.attrelid = rel.oid, aclexplode(a.attacl) x
        UNION SELECT fn.obj, 'f', fn.proowner, x.grantee FROM fn, aclexplode(fn.proacl) x),
ident(tab, c) AS (VALUES ('ref.grower','grower_code'), ('ref.variety','variety_code'), ('procure.purchase_order','po_no'), ('inbound.shipment','awb_no'),
        ('inbound.box','box_barcode'), ('inbound.customs_entry','entry_no'), ('sales.customer','account_no'), ('sales.sales_order','order_no'),
        ('sales.invoice','invoice_no'), ('sales.tblCreditMemo','memo_no'), ('sales.claim','claim_no')),
keycol(tab, c) AS (VALUES ('inbound.customs_entry','shipment_id'), ('coldchain.probe_check','scan_ref'), ('sales.claim','grower_id'))
SELECT 'NM-01' AS rule, obj FROM rel WHERE relkind IN ('r','p','v','m') AND obj <> 'sales.vwOpenOrders'   -- named before 1 March 2021
       AND (r !~ '^[a-z][a-z0-9_]*$' OR r ~ '^(tbl|vw)' OR (r = 'box_exceptions' AND relkind = 'r')
            OR (relkind = 'm' AND r !~ '^mv_') OR (relkind = 'v' AND r !~ '^v_' AND r <> 'box_exceptions'))   -- box_exceptions: former name kept as a view
UNION SELECT 'KY-01', obj FROM t WHERE NOT EXISTS (SELECT 1 FROM pg_constraint k WHERE k.conrelid = t.oid AND k.contype = 'p')
UNION SELECT 'KY-02', col.obj FROM col JOIN pg_constraint k ON k.conrelid = col.oid AND k.contype = 'p' AND k.conkey = ARRAY[col.attnum]
       WHERE col.s <> 'ref' AND (col.atttypid IN ('int4'::regtype, 'int2'::regtype) OR col.def LIKE 'nextval%')
UNION SELECT 'KY-03', tab FROM ident WHERE NOT EXISTS (SELECT 1 FROM col JOIN pg_constraint k ON k.conrelid = col.oid AND k.contype IN ('u','p') AND k.conkey = ARRAY[col.attnum] WHERE col.obj = ident.tab AND col.attname = ident.c)
UNION SELECT 'KY-04', tab FROM keycol WHERE NOT EXISTS (SELECT 1 FROM col JOIN pg_constraint k ON k.conrelid = col.oid AND k.contype = 'f' AND k.conkey = ARRAY[col.attnum] WHERE col.obj = keycol.tab AND col.attname = keycol.c)
UNION SELECT 'KY-05', t.obj FROM t JOIN pg_constraint k ON k.conrelid = t.oid AND k.contype = 'f' AND k.confdeltype = 'c'
UNION SELECT 'KY-06', t.obj FROM t JOIN pg_constraint k ON k.conrelid = t.oid AND NOT k.convalidated
UNION SELECT 'DT-01', obj FROM col WHERE atttypid = 'timestamp'::regtype
UNION SELECT 'DT-02', obj FROM col WHERE attname ~ '(amount|price|cost|limit|rate_to_usd)' AND attname !~ '_(id|code)$' AND ty NOT IN ('numeric(14,2)', 'numeric(12,4)')
UNION SELECT 'DT-03', obj FROM col WHERE atttypid = 'bpchar'::regtype AND ty NOT IN ('character(1)', 'character(2)', 'character(3)')
UNION SELECT 'DT-04', obj FROM col WHERE atttypid = 'json'::regtype
UNION SELECT 'DT-05', obj FROM col WHERE ty = 'character(1)' OR (atttypid = 'bool'::regtype AND NOT attnotnull)
UNION SELECT 'IX-01', t.obj FROM t JOIN pg_constraint k ON k.conrelid = t.oid AND k.contype = 'f' AND k.conparentid = 0
        JOIN pg_class pc ON pc.oid = k.confrelid JOIN pg_namespace pn ON pn.oid = pc.relnamespace
       WHERE pn.nspname <> 'ref' AND NOT EXISTS (SELECT 1 FROM ix WHERE ix.indrelid = t.oid AND ix.indkey[0] = k.conkey[1] AND ix.indpred IS NULL)
UNION SELECT 'IX-02', a.obj FROM ix a JOIN ix b ON a.indrelid = b.indrelid AND a.indexrelid <> b.indexrelid AND NOT a.indisunique AND a.indpred IS NULL AND a.indexprs IS NULL AND b.indpred IS NULL
        AND a.indisvalid AND b.indisvalid AND (b.indkey::text || ' ') LIKE (a.indkey::text || ' %') AND (b.indclass::text || ' ') LIKE (a.indclass::text || ' %')
UNION SELECT 'IX-03', obj FROM ix WHERE NOT indisvalid
UNION SELECT 'PR-01', obj FROM fn WHERE prosecdef AND (NOT EXISTS (SELECT 1 FROM unnest(proconfig) c WHERE c LIKE 'search_path=%') OR proacl IS NULL OR EXISTS (SELECT 1 FROM aclexplode(proacl) x WHERE x.grantee = 0))
UNION SELECT 'PR-02', obj FROM fn WHERE prosrc ~* 'execute\s+''[^;]*\|\|'
UNION SELECT 'PR-03', obj FROM fn WHERE provolatile = 'i'
UNION SELECT 'PR-04', obj FROM fn WHERE prosrc ~* 'when\s+others\s+then\s+null'
UNION SELECT 'SC-01', obj FROM acl WHERE grantee = 0 AND relkind IN ('r','p','v','m')
UNION SELECT 'SC-02', obj FROM rel WHERE relowner <> 'stemline_owner'::regrole
UNION SELECT 'SC-02', obj FROM fn WHERE proowner <> 'stemline_owner'::regrole
UNION SELECT 'SC-03', obj FROM acl JOIN pg_roles g ON g.oid = acl.grantee WHERE g.rolcanlogin AND acl.grantee <> acl.relowner
UNION SELECT 'SC-04', obj FROM rel WHERE s = 'portal' AND relkind = 'v' AND NOT coalesce(reloptions::text ~ 'security_invoker=(true|on|1)', false)
UNION SELECT 'SC-04', obj FROM t WHERE NOT relrowsecurity AND EXISTS (SELECT 1 FROM pg_policy p WHERE p.polrelid = t.oid)
UNION SELECT 'AU-01', obj FROM t WHERE s IN ('procure','inbound','sales') AND r <> 'GrowerForecast'
        AND NOT EXISTS (SELECT 1 FROM col WHERE col.oid = t.oid AND col.attname = 'created_at' AND col.atttypid = 'timestamptz'::regtype AND col.attnotnull AND col.def = 'now()')
UNION SELECT 'DC-01', obj FROM t WHERE obj_description(oid, 'pg_class') IS NULL
;
CREATE TEMP TABLE expected_item ON COMMIT DROP AS
  SELECT * FROM (VALUES
         ('KY-01', 'coldchain.temp_reading', 'Waived'),
         ('KY-05', 'sales.claim_photo', 'Waived'),
         ('NM-01', 'sales.tblCreditMemo', 'Waived'),
         ('DT-02', 'ref.fx_rate', 'Deferred, see register'),
         ('DT-02', 'sales.invoice_line', 'Deferred, see register'),
         ('DT-01', 'sales.invoice_line', 'Deferred, see register'),
         ('AU-01', 'sales.invoice_line', 'Deferred, see register'),
         ('DT-01', 'coldchain.temp_reading', 'Deferred, see register'),
         ('KY-03', 'inbound.shipment', 'Deferred, see register'),
         ('DT-04', 'etl.edi_message', 'Deferred, see register'),
         ('NM-01', 'procure.GrowerForecast', 'Deferred, see register'),
         ('SC-02', 'sales.mv_daily_sales', 'Corrected on 4 and 5 November'),
         ('DT-05', 'sales.customer', 'Corrected on 4 and 5 November'),
         ('DT-05', 'ref.grower', 'Corrected on 4 and 5 November')) v(rule, obj, why);

\echo '--- Items still open against DBS-100, and why'
SELECT o.rule, o.obj AS object, coalesce(e.why, 'NOT EXPECTED') AS why FROM open_item o LEFT JOIN expected_item e USING (rule, obj) ORDER BY 3, 1, 2;

\echo '--- Recent and open invoices the ledger job would refuse (must be none)'
CREATE TEMP TABLE unposted ON COMMIT DROP AS
SELECT i.invoice_id, i.invoice_no, i.total_amount
  FROM sales.invoice i
 WHERE (i.invoice_status = 'OPEN' OR i.invoice_date >= current_date - 45)
   AND round((SELECT sum(l.line_amount) FROM sales.invoice_line l WHERE l.invoice_id = i.invoice_id)::numeric + i.freight_amount::numeric, 2) <> round(i.total_amount::numeric, 2);
SELECT * FROM unposted LIMIT 20;

DO $$
DECLARE v text; n bigint;
BEGIN
  SELECT string_agg(m, '; ') INTO v FROM (
    SELECT format('%s has no %s on %s', job, priv, obj) AS m
      FROM (VALUES
        ('J-01 etl_loader',   'etl_loader',   'INSERT', 'inbound.shipment'),        ('J-03 etl_loader',   'etl_loader',   'TRUNCATE','procure."GrowerForecast"'),
        ('J-03 etl_loader',   'etl_loader',   'INSERT', 'procure."GrowerForecast"'),('J-04 etl_loader',   'etl_loader',   'INSERT', 'ref.fx_rate'),
        ('J-05 etl_loader',   'etl_loader',   'UPDATE', 'sales.invoice'),           ('J-05 etl_loader',   'etl_loader',   'SELECT', 'sales.invoice_line'),
        ('J-07 etl_loader',   'etl_loader',   'SELECT', 'sales.claim'),             ('J-07 etl_loader',   'etl_loader',   'SELECT', 'inbound.customs_entry'),
        ('J-08 etl_loader',   'etl_loader',   'UPDATE', 'notify.outbox'),           ('J-09 etl_loader',   'etl_loader',   'INSERT', 'etl.edi_message'),
        ('R-01 bi_tableau',   'bi_tableau',   'SELECT', 'sales.v_invoice_margin'),  ('R-01 bi_tableau',   'bi_tableau',   'SELECT', 'sales."vwOpenOrders"'),
        ('R-01 bi_tableau',   'bi_tableau',   'SELECT', 'sales.mv_daily_sales'),    ('R-01 bi_tableau',   'bi_tableau',   'SELECT', 'sales.invoice'),
        ('R-01 bi_tableau',   'bi_tableau',   'SELECT', 'inbound.box_exceptions'),  ('R-02 cgordon',      'cgordon',      'SELECT', 'sales.customer_contact'),
        ('P-01 portal_svc',   'portal_svc',   'SELECT', 'portal.v_order_status'),   ('P-01 portal_svc',   'portal_svc',   'SELECT', 'portal.v_invoice'),
        ('L-01 logger_gw',    'logger_gw',    'INSERT', 'coldchain.logger_message'),('L-01 logger_gw',    'logger_gw',    'INSERT', 'coldchain.temp_reading'),
        ('L-02 logger_gw',    'logger_gw',    'SELECT', 'coldchain.v_silent_logger'),
        ('B-02 jrichards',    'jrichards',    'INSERT', 'inbound.flight_arrival_tmp'),('B-02 jrichards',  'jrichards',    'UPDATE', 'inbound.flight_arrival_tmp'),
        ('B-02 jrichards',    'jrichards',    'DELETE', 'inbound.flight_arrival_tmp'),('B-01 stemline_app','stemline_app','SELECT', 'inbound.flight_arrival_tmp'),
        ('A-01 stemline_app', 'stemline_app', 'UPDATE', 'inbound.box_exceptions'),  ('A-01 stemline_app', 'stemline_app', 'INSERT', 'sales.claim'),
        ('A-01 stemline_app', 'stemline_app', 'INSERT', 'sales.sales_order'),       ('A-01 stemline_app', 'stemline_app', 'UPDATE', 'sales.order_line')) v(job, who, priv, obj)
     WHERE NOT has_table_privilege(who, obj, priv)
    UNION ALL
    SELECT format('%s cannot run %s', job, f)
      FROM (VALUES
        ('J-02 stemline_app', 'stemline_app', 'inbound.fn_record_scan(text,text,bigint,text,text,timestamp)'),
        ('J-02 stemline_app', 'stemline_app', 'inbound.fn_open_exception(bigint,text,text)'),
        ('A-01 stemline_app', 'stemline_app', 'sales.fn_can_ship(bigint)'),
        ('B-01 stemline_app', 'stemline_app', 'inbound.fn_arrival_board()'),
        ('J-05 etl_loader',   'etl_loader',   'sales.fn_post_invoice(bigint)'),
        ('J-07 etl_loader',   'etl_loader',   'util.fn_run_extract(text,text,date,date)'),
        ('P-01 portal_svc',   'portal_svc',   'portal.fn_submit_claim(bigint,bigint,bigint,numeric)')) v(job, who, f)
     WHERE NOT has_function_privilege(who, f, 'EXECUTE')) x;
  IF v IS NOT NULL THEN RAISE EXCEPTION 'Access missing: %', v; END IF;

  SELECT count(*) INTO n FROM unposted;
  IF n > 0 THEN RAISE EXCEPTION '% invoices would not post', n; END IF;

  SELECT max_value INTO n FROM pg_sequences WHERE schemaname = 'inbound' AND sequencename = 'scan_event_scan_event_id_seq';
  IF n < 9223372036854775807 THEN RAISE EXCEPTION 'The scan number still ends at %', n; END IF;

  SELECT string_agg(o.rule || ' ' || o.obj, ', ' ORDER BY 1) INTO v FROM open_item o LEFT JOIN expected_item e USING (rule, obj) WHERE e.rule IS NULL;
  IF v IS NOT NULL THEN RAISE EXCEPTION 'Open against DBS-100 and not planned: %', v; END IF;

  RAISE NOTICE 'ACCEPTANCE CHECK PASSED';
END $$;

ROLLBACK;
