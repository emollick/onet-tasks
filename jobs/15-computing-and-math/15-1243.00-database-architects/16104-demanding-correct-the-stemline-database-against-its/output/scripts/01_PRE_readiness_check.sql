-- ============================================================================
-- 01_PRE_readiness_check.sql
-- ============================================================================
-- Purpose      : Read-only test that the data is as the later scripts expect
--                it. Nothing is changed. It lists every problem it finds and
--                then stops with an error, so that there is time to put it
--                right before the outage.
-- Objects      : All tables whose keys, types or constraints are changed by
--                scripts 02 to 26.
-- Rules        : CH-04 (and KY-01, KY-03, KY-04, KY-06, DT-01, DT-02, DT-04,
--                DT-05 for what it tests)
-- Run          : Monday 19 October 2026, after 21:00, applications up. Run it
--                again on Friday 23 October.
-- Expected time: about 6 minutes: reads 39.9 GB (order_line 24.5, scan_event
--                9.4, invoice 3.1, outbox 2.9) at 7 GB a minute, and small
--                tables
-- Locks        : ACCESS SHARE only. Blocks nothing.
-- Back out     : Nothing to back out. The script only reads.
-- Note         : Figures on the lines marked REPORT are for reading and do not
--                stop the script.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 01_PRE_readiness_check.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN TRANSACTION READ ONLY;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;

\echo '--- Credit-hold flags that are not Y or N today. See the memorandum, decision 2.'
\echo '--- Accounts marked y go ON hold in script 26; accounts with no mark stay off hold.'
SELECT account_no, customer_name, coalesce(on_credit_hold::text, '(none)') AS mark
  FROM sales.customer
 WHERE on_credit_hold IS DISTINCT FROM 'Y' AND on_credit_hold IS DISTINCT FROM 'N'
 ORDER BY on_credit_hold NULLS LAST, account_no;

\echo '--- Claims whose grower is no longer in ref.grower'
SELECT c.grower_id, m.new_grower_id AS merged_into, m.merged_on, count(*) AS claims,
       count(*) FILTER (WHERE c.opened_at::date > m.merged_on) AS opened_after_merge
  FROM sales.claim c
  LEFT JOIN ref.grower_merge m ON m.old_grower_id = c.grower_id
 WHERE c.grower_id IS NOT NULL
   AND NOT EXISTS (SELECT 1 FROM ref.grower g WHERE g.grower_id = c.grower_id)
 GROUP BY 1, 2, 3 ORDER BY 1;

DO $$
DECLARE
  bad  integer := 0;
  n    bigint;
  n2   bigint;
  v    text;

BEGIN
  -- Environment -------------------------------------------------------------
  IF current_setting('server_version_num')::int < 160000 THEN
    RAISE WARNING 'STOP   PostgreSQL 16 or later is needed, this is %', current_setting('server_version'); bad := bad + 1;
  END IF;
  SELECT count(*) INTO n FROM pg_roles
   WHERE rolname IN ('stemline_owner','app_rw','bi_ro','etl_rw','coldchain_rw','portal_ro','portal_svc','jrichards','cgordon');
  IF n <> 9 THEN RAISE WARNING 'STOP   % of 9 expected roles exist', n; bad := bad + 1; END IF;
  IF NOT (SELECT rolsuper FROM pg_roles WHERE rolname = session_user) THEN
    RAISE WARNING 'STOP   run these scripts as postgres: % cannot change objects owned by jrichards', session_user; bad := bad + 1;
  END IF;

  -- Time zones used to convert handheld clocks (script 11) --------------------
  SELECT string_agg(site_code || '=' || time_zone, ', ' ORDER BY site_code) INTO v FROM ref.site;
  RAISE NOTICE 'REPORT site time zones: %', v;
  SELECT count(*) INTO n FROM ref.site s WHERE NOT EXISTS (SELECT 1 FROM pg_timezone_names z WHERE z.name = s.time_zone);
  IF n > 0 THEN RAISE WARNING 'STOP   % sites have an unknown time zone', n; bad := bad + 1; END IF;

  -- Keys to be added ----------------------------------------------------------
  SELECT count(*) INTO n FROM (SELECT 1 FROM procure."GrowerForecast" GROUP BY grower_code, week_start, variety_code HAVING count(*) > 1) d;
  IF n > 0 THEN RAISE WARNING 'STOP   GrowerForecast: % repeated keys', n; bad := bad + 1; END IF;
  SELECT count(*) INTO n FROM (SELECT 1 FROM inbound.flight_arrival_tmp GROUP BY flight_no, flight_date HAVING count(*) > 1 OR flight_no IS NULL OR flight_date IS NULL) d;
  IF n > 0 THEN RAISE WARNING 'STOP   flight_arrival_tmp: % repeated or empty keys', n; bad := bad + 1; END IF;

  SELECT count(*), count(DISTINCT invoice_no) INTO n, n2 FROM sales.invoice;
  RAISE NOTICE 'REPORT sales.invoice: % rows (11,843,102 in production on 9 October)', n;
  IF n <> n2 THEN RAISE WARNING 'STOP   invoice: % repeated invoice numbers', n - n2; bad := bad + 1; END IF;

  SELECT count(*), coalesce(sum(c - 1), 0) INTO n, n2
    FROM (SELECT count(*) AS c FROM inbound.shipment GROUP BY awb_no, flight_no, flight_date HAVING count(*) > 1) d;
  RAISE NOTICE 'REPORT inbound.shipment: % waybills loaded more than once for the same flight, % surplus rows', n, n2;
  SELECT count(*) INTO n FROM (
    SELECT 1 FROM inbound.shipment GROUP BY awb_no, flight_no, flight_date
    HAVING count(*) > 1 AND (count(DISTINCT (carrier_id, origin_site, boxes_manifested)) > 1 OR count(DISTINCT arrived_at) > 1)) d;
  IF n > 0 THEN RAISE WARNING 'STOP   shipment: % repeated waybill/flight/date groups do not agree in their other columns; settle them by hand before script 14', n; bad := bad + 1; END IF;

  -- Foreign keys to be added ----------------------------------------------------
  SELECT count(*) INTO n FROM inbound.customs_entry c WHERE NOT EXISTS (SELECT 1 FROM inbound.shipment s WHERE s.shipment_id = c.shipment_id);
  IF n > 0 THEN RAISE WARNING 'STOP   customs_entry: % rows without a shipment', n; bad := bad + 1; END IF;
  SELECT count(*) INTO n FROM coldchain.probe_check p WHERE NOT EXISTS (SELECT 1 FROM inbound.scan_event s WHERE s.scan_event_id = p.scan_ref);
  IF n > 0 THEN RAISE WARNING 'STOP   probe_check: % rows without a scan', n; bad := bad + 1; END IF;
  WITH RECURSIVE chain AS (
      SELECT old_grower_id AS id, new_grower_id AS now_id, 1 AS depth FROM ref.grower_merge
      UNION ALL
      SELECT c.id, m.new_grower_id, c.depth + 1 FROM chain c JOIN ref.grower_merge m ON m.old_grower_id = c.now_id WHERE c.depth < 20)
  SELECT count(*), count(*) FILTER (WHERE c.grower_id <> 0 AND NOT EXISTS (
           SELECT 1 FROM chain x JOIN ref.grower g ON g.grower_id = x.now_id WHERE x.id = c.grower_id))
    INTO n, n2
    FROM sales.claim c
   WHERE c.grower_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM ref.grower g WHERE g.grower_id = c.grower_id);
  RAISE NOTICE 'REPORT sales.claim: % rows with a grower that is gone (1,212 in production on 9 October)', n;
  IF n2 > 0 THEN RAISE WARNING 'STOP   claim: % rows have a grower that ref.grower_merge does not explain', n2; bad := bad + 1; END IF;

  -- Order lines: new check constraint and type (scripts 07 and 19) -------------
  SELECT count(*) FILTER (WHERE NOT (quantity > 0 OR (quantity = 0 AND line_status = 'CX'))),
         count(*) FILTER (WHERE unit_price::numeric <> round(unit_price::numeric, 4))
    INTO n, n2 FROM sales.order_line;
  IF n  > 0 THEN RAISE WARNING 'STOP   order_line: % rows have quantity 0 or less and are not cancelled', n; bad := bad + 1; END IF;
  IF n2 > 0 THEN RAISE WARNING 'STOP   order_line: % unit prices have more than 4 decimals', n2; bad := bad + 1; END IF;

  -- Amounts that must not change when they become numeric ----------------------
  SELECT count(*) INTO n FROM sales.invoice
   WHERE total_amount::numeric <> round(total_amount::numeric, 2) OR freight_amount::numeric <> round(freight_amount::numeric, 2);
  IF n > 0 THEN RAISE WARNING 'STOP   invoice: % rows are not whole cents', n; bad := bad + 1; END IF;
  SELECT count(*) INTO n FROM sales."tblCreditMemo" WHERE memo_amount::numeric <> round(memo_amount::numeric, 2);
  IF n > 0 THEN RAISE WARNING 'STOP   tblCreditMemo: % rows are not whole cents', n; bad := bad + 1; END IF;
  SELECT count(*) INTO n FROM procure.purchase_order_line WHERE unit_cost::numeric <> round(unit_cost::numeric, 4);
  IF n > 0 THEN RAISE WARNING 'STOP   purchase_order_line: % unit costs have more than 4 decimals', n; bad := bad + 1; END IF;
  SELECT count(*) INTO n FROM sales.price_list_item WHERE unit_price::numeric <> round(unit_price::numeric, 4);
  IF n > 0 THEN RAISE WARNING 'STOP   price_list_item: % unit prices have more than 4 decimals', n; bad := bad + 1; END IF;

  -- Flags and codes -------------------------------------------------------------
  SELECT count(*) INTO n FROM sales.customer WHERE upper(on_credit_hold) NOT IN ('Y', 'N');
  SELECT count(*) INTO n2 FROM ref.grower WHERE upper(is_active) NOT IN ('Y', 'N');
  IF n + n2 > 0 THEN RAISE WARNING 'STOP   customer/grower: % flags are neither Y, N nor empty', n + n2; bad := bad + 1; END IF;

  -- Times ------------------------------------------------------------------------
  SELECT count(*) INTO n FROM sales.invoice WHERE created_at >= '2017-01-01'
     AND (created_at AT TIME ZONE 'America/New_York') <> ((created_at - interval '1 hour') AT TIME ZONE 'America/New_York') + interval '1 hour'
     AND created_at::time < '02:00' AND extract(month FROM created_at) = 11;
  RAISE NOTICE 'REPORT sales.invoice: % rows created in the repeated hour when clocks go back (taken as standard time)', n;
  SELECT count(*) INTO n FROM sales.invoice WHERE posted_at::time NOT BETWEEN '03:30' AND '07:00';
  RAISE NOTICE 'REPORT sales.invoice: % rows posted outside the nightly UTC hours 03:30 to 07:00', n;
  SELECT count(*) INTO n FROM inbound.shipment
   WHERE loaded_at AT TIME ZONE 'UTC' <> created_at AND loaded_at AT TIME ZONE 'America/New_York' <> created_at;
  IF n > 0 THEN RAISE WARNING 'STOP   shipment: % rows where loaded_at matches created_at in neither UTC nor Eastern time', n; bad := bad + 1; END IF;
  SELECT count(*) FILTER (WHERE s.scanned_at AT TIME ZONE t.time_zone > s.received_at + interval '5 minutes'
                            AND (s.scanned_at AT TIME ZONE t.time_zone - interval '1 hour') AT TIME ZONE t.time_zone = s.scanned_at),
         count(*) FILTER (WHERE s.scanned_at AT TIME ZONE t.time_zone > s.received_at + interval '5 minutes'
                            AND (s.scanned_at AT TIME ZONE t.time_zone - interval '1 hour') AT TIME ZONE t.time_zone <> s.scanned_at)
    INTO n, n2
    FROM inbound.scan_event s JOIN ref.site t USING (site_code);
  RAISE NOTICE 'REPORT scan_event: % scans fall in the first pass of the repeated hour and are placed by received_at', n;
  RAISE NOTICE 'REPORT scan_event: % scans are dated more than 5 minutes after they were received (handheld clock wrong); kept as the clock said', n2;

  -- JSON (script 21) ---------------------------------------------------------------
  SELECT count(*) INTO n FROM notify.outbox WHERE jsonb_typeof(body::jsonb) IS NULL;

  -- Number of scan ids left ----------------------------------------------------------
  SELECT last_value INTO n FROM inbound.scan_event_scan_event_id_seq;
  RAISE NOTICE 'REPORT scan_event ids: % used, % left, % per cent of the integer maximum', n, 2147483647 - n, round(n * 100.0 / 2147483647, 1);

  IF bad > 0 THEN
    RAISE EXCEPTION 'READINESS CHECK FAILED: % item(s) marked STOP above. Do not go on with the scripts until they are settled.', bad;
  END IF;
  RAISE NOTICE 'READINESS CHECK PASSED';
END $$;

COMMIT;
