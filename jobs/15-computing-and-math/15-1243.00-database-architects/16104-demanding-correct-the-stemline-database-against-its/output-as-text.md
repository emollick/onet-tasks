# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CAB\_memorandum\_stemline.docx

[Open the file](output/CAB_memorandum_stemline.docx) · Word document, 41 KB

**Memorandum**

**To:** Pamela Franklin, Chair, and members of the Change Advisory Board

**From:** Leilani Scott, Database Architect

**Copy:** Keith Knight; Michelle Salazar; Justin Morris

**Date:** October 12, 2026, for the meeting of Friday, October 16

**Subject:** Corrections to the stemline database before the customer audit of November 9

**We ask the Board to approve one outage, on the night of Saturday, October 24, and work on six weeknights while the systems run.** Stemline holds our orders, receiving, invoices and cold-chain records. We compared it with our own standard and found 75 departures. By November 5 we would have corrected 64. Three have waivers in force. Eight must wait and need new waivers.

**One correction cannot wait.** Every handheld scan takes a number, and the numbers are 96.5 percent used. At last season’s pace they run out about December 25. From then on no box could be scanned, and the holiday freeze bars a repair. This work comes first on October 24.

#### Decisions we need

|     | **Decision**                                                                                                                                                                                                                                                                                        | **Who**                    | **By** |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------|--------|
| 1   | Approve the outage and the six weeknights below.                                                                                                                                                                                                                                                    | The Board                  | Oct 16 |
| 2   | **Six customers are marked “on hold” with a small y.** The system reads only a capital Y, so it does not stop their orders. From November 5 it will. Confirm each hold, or clear it in the application. With no answer, the holds take effect. Justin Morris will send the six names on October 20. | The Board’s finance member | Oct 30 |
| 3   | Grant eight waivers (register, sheet “Waivers”) and consider three changes to the standard. The audit would otherwise find these items open with no cover.                                                                                                                                          | Michelle Salazar           | Nov 6  |

#### What will change, when and for how long

| **Night**                       | **Work**                                                                                                                                                                                 | **What people will notice**                                                                 | **Time**       |
|---------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------|----------------|
| Mon, Oct 19                     | Check the data. Close access that is too wide. Make ledger posting report its errors.                                                                                                    | Nothing                                                                                     | 11 min         |
| Tue, Oct 20                     | Protect invoice numbers; correct the rules on order and invoice lines.                                                                                                                   | Order lines can be canceled to quantity 0, which is refused today                           | 17 min         |
| Wed, Oct 21                     | Prepare cold-chain storage for December to June. There is none after November 30.                                                                                                        | Nothing                                                                                     | 12 min         |
| **Sat, Oct 24**, 22:15 to 00:15 | Scan numbers 23 min; claims, shipments and small tables 4; invoices 6; orders and customer portal 5; order-line prices 40; messages and cold chain 8; standing orders 20; final check 1. | **Systems down from 22:00. Operations test from 00:15 to 01:00; farms post again at 02:00** | 107 of 120 min |
| Mon, Oct 26                     | Tidy up after the outage.                                                                                                                                                                | Nothing                                                                                     | 10 min         |
| Wed, Nov 4                      | Move the daily sales summary off a personal login.                                                                                                                                       | Nothing                                                                                     | 1 min          |
| Thu, Nov 5                      | Store credit holds and grower status as true or false. Final check.                                                                                                                      | The six holds above take effect                                                             | 2 min          |

October 22 and 23 and November 6 are spare. The times are calculated from speeds Justin Morris measured on the standby hardware. All scripts, and the scripts that reverse them, ran from first to last on the test copy, where each nightly job and login gave the same results before and after, apart from the changes described here. Nothing has been run on production.

For customers, the main change is on the portal. Today only the portal program keeps one customer from seeing another’s orders and invoices. From October 24 the database does so too.

#### What could go wrong

- **The outage runs late.** We have 13 minutes to spare. The last long job, standing orders, is dropped if it cannot start by 23:50, and order-line prices if not by 23:25. Either can wait until February under a waiver.

- **The test fails.** Justin Morris restores the copy taken at 22:15. That must be decided by 01:00, because after 02:00 a restore would lose the farms’ scans.

- **A program misreads the new formats.** Amounts become exact decimals and times carry a time zone. We assume the application and the portal need no change for this. Patrick Ford is to confirm this on the test copy by October 21. The portal change can be reversed in a minute.

- **Nightly jobs meet the outage.** Invoice posting at 23:30 and the 01:00 bank count are held and run by hand after the test. Cold-chain paging is held too, or it could page for every logger.

- **An invoice fails to post.** Until now it was skipped without a word. From October 19 it stops that night’s posting with a message, and the job must be run again.

- **Disk space.** The lowest point is about 64 GB free; the limit is 40.

#### Work outside the database

| **Who**        | **What**                                                                                                                                                                                                                           | **By**         |

… (the rest is in the original file)

## scripts/01\_PRE\_readiness\_check.sql

[Open the file](output/scripts/01_PRE_readiness_check.sql) · SQL code, 11 KB

```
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

… (the rest is in the original file)
```

## scripts/02\_PRE\_access\_and\_ownership.sql

[Open the file](output/scripts/02_PRE_access_and_ownership.sql) · SQL code, 4 KB

```
-- ============================================================================
-- 02_PRE_access_and_ownership.sql
-- ============================================================================
-- Purpose      : Take away what PUBLIC and two personal logins hold directly,
--                and move the arrival board table from a personal login to
--                stemline_owner. Every present user keeps access through a
--                group role.
-- Objects      : ref.fx_rate, inbound.flight_arrival_tmp, sales.invoice,
--                sales.customer_contact, new group role marketing_ro
-- Rules        : SC-01, SC-02, SC-03
-- Run          : Monday 19 October 2026, after 21:00, applications up.
-- Expected time: under 1 minute; catalog changes only
-- Locks        : ACCESS EXCLUSIVE on inbound.flight_arrival_tmp for
--                milliseconds; waits at most 4 seconds for it.
-- Back out     : backout/02_PRE_access_and_ownership_backout.sql
-- Note         : Job B-02 writes to flight_arrival_tmp as jrichards. He is a
--                member of app_rw, which holds SELECT, INSERT, UPDATE and
--                DELETE on it, so the job runs unchanged. R-02 (cgordon) reads
--                customer_contact through marketing_ro. The contact list holds
--                personal data, so it is not opened to bi_ro.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 02_PRE_access_and_ownership.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;

-- A group role for the marketing contact list (R-02). Roles belong to the whole
-- server, so the role may already exist if UAT shares a server with another copy.
DO $$ BEGIN
  IF NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = 'marketing_ro') THEN
    CREATE ROLE marketing_ro NOLOGIN;
  END IF;
END $$;
COMMENT ON ROLE marketing_ro IS 'Reads sales.customer_contact for the monthly marketing list (interface R-02). Personal data.';

-- SC-02: the arrival board table leaves the personal login.
ALTER TABLE inbound.flight_arrival_tmp OWNER TO stemline_owner;

-- SC-01: PUBLIC.
REVOKE ALL ON TABLE ref.fx_rate FROM PUBLIC;
REVOKE ALL ON TABLE inbound.flight_arrival_tmp FROM PUBLIC;

-- SC-03: login roles. jrichards keeps UPDATE on sales.invoice through app_rw.
REVOKE UPDATE ON TABLE sales.invoice FROM jrichards;
GRANT SELECT ON TABLE sales.customer_contact TO marketing_ro;
GRANT marketing_ro TO cgordon WITH INHERIT TRUE;
REVOKE SELECT ON TABLE sales.customer_contact FROM cgordon;

-- Nobody in the interface inventory may have lost access.
DO $$
DECLARE missing text;
BEGIN
  SELECT string_agg(who || ' ' || priv || ' ' || obj, '; ') INTO missing
    FROM (VALUES ('jrichards','INSERT','inbound.flight_arrival_tmp'), ('jrichards','UPDATE','inbound.flight_arrival_tmp'),
                 ('jrichards','DELETE','inbound.flight_arrival_tmp'), ('jrichards','SELECT','inbound.flight_arrival_tmp'),
                 ('stemline_app','SELECT','inbound.flight_arrival_tmp'), ('jrichards','UPDATE','sales.invoice'),
                 ('cgordon','SELECT','sales.customer_contact'), ('etl_loader','INSERT','ref.fx_rate'),
                 ('bi_tableau','SELECT','ref.fx_rate'), ('stemline_app','SELECT','ref.fx_rate')) t(who, priv, obj)
   WHERE NOT has_table_privilege(who, obj, priv);
  IF missing IS NOT NULL THEN RAISE EXCEPTION 'Access lost: %', missing; END IF;
  IF has_table_privilege('bi_tableau', 'sales.customer_contact', 'SELECT') THEN
    RAISE EXCEPTION 'bi_tableau can read sales.customer_contact; it could not before';
  END IF;
  RAISE NOTICE 'Access check passed';
END $$;

COMMIT;
```

## scripts/03\_PRE\_keys\_and\_comments.sql

[Open the file](output/scripts/03_PRE_keys_and_comments.sql) · SQL code, 2 KB

```
-- ============================================================================
-- 03_PRE_keys_and_comments.sql
-- ============================================================================
-- Purpose      : Give two tables the primary key they lack, and four tables
--                the comment they lack.
-- Objects      : procure."GrowerForecast", inbound.flight_arrival_tmp,
--                coldchain.probe_check, sales.claim_photo,
--                sales.price_list_item
-- Rules        : KY-01, DC-01
-- Run          : Monday 19 October 2026, after 21:00, applications up.
-- Expected time: under 1 minute; the larger table has 31,208 rows
-- Locks        : ACCESS EXCLUSIVE on the two tables for well under a second.
-- Back out     : backout/03_PRE_keys_and_comments_backout.sql
-- Note         : The forecast key uses the three columns the vendor already
--                sends. No column is added, because J-03 runs COPY without a
--                column list and an extra column would break it. If AgroVista
--                ever sends the same grower, week and variety twice, the load
--                now stops with an error.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 03_PRE_keys_and_comments.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE procure."GrowerForecast"
  ADD CONSTRAINT "GrowerForecast_pkey" PRIMARY KEY (grower_code, week_start, variety_code);

ALTER TABLE inbound.flight_arrival_tmp
  ADD CONSTRAINT flight_arrival_tmp_pkey PRIMARY KEY (flight_no, flight_date);

COMMENT ON TABLE inbound.flight_arrival_tmp IS 'One row per flight and flight date shown on the dock arrival board. Kept current every five minutes by the flight status feed (B-02).';
COMMENT ON TABLE coldchain.probe_check      IS 'One row per temperature probe reading taken by hand at a scan.';
COMMENT ON TABLE sales.claim_photo          IS 'One row per photo attached to a customer claim.';
COMMENT ON TABLE sales.price_list_item      IS 'One row per variety on a price list, with its price per stem.';

COMMIT;
```

## scripts/04\_PRE\_posting\_and\_extract\_functions.sql

[Open the file](output/scripts/04_PRE_posting_and_extract_functions.sql) · SQL code, 3 KB

```
-- ============================================================================
-- 04_PRE_posting_and_extract_functions.sql
-- ============================================================================
-- Purpose      : Make the ledger posting function report its errors, and make
--                the extract count function safe against injected SQL.
-- Objects      : sales.fn_post_invoice, util.fn_run_extract
-- Rules        : PR-02, PR-04
-- Run          : Monday 19 October 2026, after 21:00, applications up.
-- Expected time: under 1 minute; definitions only
-- Locks        : None that blocks reads or writes of a table.
-- Back out     : backout/04_PRE_posting_and_extract_functions_backout.sql
-- Note         : J-05: an invoice that cannot be posted now stops the posting
--                statement with its number. Nothing is posted until the cause
--                is removed and the job is run again. Before, it was skipped
--                without a word. J-07: the function now counts by the Eastern
--                day whatever the time zone of the login. etl_loader works in
--                UTC, and without this the claim count would shift by four or
--                five hours once opened_at becomes timestamptz in script 13.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 04_PRE_posting_and_extract_functions.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

CREATE OR REPLACE FUNCTION sales.fn_post_invoice(p_invoice_id bigint) RETURNS void
    LANGUAGE plpgsql
    AS $$
BEGIN
  UPDATE sales.invoice SET invoice_status = 'POSTED', posted_at = now() WHERE invoice_id = p_invoice_id AND invoice_status = 'OPEN';
EXCEPTION WHEN OTHERS THEN
  RAISE EXCEPTION 'invoice % could not be posted: %', p_invoice_id, SQLERRM USING ERRCODE = SQLSTATE;
END $$;

CREATE OR REPLACE FUNCTION util.fn_run_extract(p_table text, p_column text, p_from date, p_to date) RETURNS bigint
    LANGUAGE plpgsql
    SET "TimeZone" TO 'America/New_York'
    AS $$
DECLARE
  v_rows bigint;
BEGIN
  -- Row count for the extract manifest. The cast to regclass accepts only the name of an
  -- existing table, %I quotes the column, and the dates are bound. Days are Eastern days.
  EXECUTE format('SELECT count(*) FROM %s WHERE %I >= $1 AND %I < $2', p_table::regclass, p_column, p_column)
     INTO v_rows USING p_from, p_to;
  RETURN v_rows;
END $$;

-- The three counts J-07 asks for must run.
SELECT util.fn_run_extract('sales.invoice', 'invoice_date', current_date - 1, current_date)         AS invoices,
       util.fn_run_extract('sales.claim', 'opened_at', current_date - 1, current_date)              AS claims,
       util.fn_run_extract('inbound.customs_entry', 'entry_date', current_date - 1, current_date)   AS customs_entries;

COMMIT;
```

## scripts/05\_PRE\_drop\_indexes.sql

[Open the file](output/scripts/05_PRE_drop_indexes.sql) · SQL code, 3 KB

```
-- ============================================================================
-- 05_PRE_drop_indexes.sql
-- ============================================================================
-- Purpose      : Remove one invalid index, two indexes that repeat another,
--                and one index built on a function that was wrongly declared
--                IMMUTABLE.
-- Objects      : inbound.ix_box_packed_on_ccnew, inbound.ix_box_barcode,
--                sales.ix_invoice_line_invoice, sales.ix_invoice_usd
-- Rules        : IX-02, IX-03, PR-03
-- Run          : Monday 19 October 2026, after 21:00, applications up.
-- Expected time: under 2 minutes; frees 5.4 GB (0.74 + 1.3 + 3.0 + 0.36)
-- Locks        : SHARE UPDATE EXCLUSIVE. Reads and writes go on.
-- Back out     : backout/05_PRE_drop_indexes_backout.sql
-- Note         : DROP INDEX CONCURRENTLY cannot run in a transaction (CH-03).
--                It waits for old queries to end and blocks nobody while it
--                waits, so lock_timeout is 30 minutes here.
--                ix_box_packed_on_ccnew is in production but not in the UAT
--                copy, because pg_dump leaves out invalid indexes; there the
--                first statement only prints a notice. Kept on purpose:
--                ix_box_barcode_like (text_pattern_ops, serves LIKE searches,
--                188,204 scans this year) and ix_sales_order_open (partial).
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 05_PRE_drop_indexes.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

SET lock_timeout = '30min';
SET statement_timeout = 0;
SET ROLE stemline_owner;

-- IX-03: left behind by a failed REINDEX CONCURRENTLY. No query has used it.
DROP INDEX CONCURRENTLY IF EXISTS inbound.ix_box_packed_on_ccnew;

-- IX-02: the same as uq_box_barcode.
DROP INDEX CONCURRENTLY IF EXISTS inbound.ix_box_barcode;

-- IX-02: the leading part of uq_invoice_line (invoice_id, line_no).
DROP INDEX CONCURRENTLY IF EXISTS sales.ix_invoice_line_invoice;

-- PR-03: holds dollar values worked out from whatever rates were loaded at the time.
-- Used 12 times since January. Script 16 could not change total_amount while it exists.
DROP INDEX CONCURRENTLY IF EXISTS sales.ix_invoice_usd;

DO $$
DECLARE n integer;
BEGIN
  SELECT count(*) INTO n FROM pg_class c JOIN pg_namespace s ON s.oid = c.relnamespace
   WHERE (s.nspname, c.relname) IN (('inbound','ix_box_packed_on_ccnew'), ('inbound','ix_box_barcode'), ('sales','ix_invoice_line_invoice'), ('sales','ix_invoice_usd'));
  IF n > 0 THEN RAISE EXCEPTION '% of the four indexes still exist', n; END IF;
  RAISE NOTICE 'The four indexes are gone';
END $$;

RESET ROLE;
RESET lock_timeout;
```

## scripts/06\_PRE\_build\_indexes.sql

[Open the file](output/scripts/06_PRE_build_indexes.sql) · SQL code, 2 KB

```
-- ============================================================================
-- 06_PRE_build_indexes.sql
-- ============================================================================
-- Purpose      : Build three indexes while the applications run: one to
--                protect the invoice number, two for foreign keys that have
--                none.
-- Objects      : sales.invoice, sales.claim, sales.invoice_line
-- Rules        : KY-03, IX-01
-- Run          : Tuesday 20 October 2026, after 21:00, applications up.
-- Expected time: about 6 minutes: 3.4 GB (0.36 + 0.01 + 3.0) at 0.6 GB a
--                minute
-- Locks        : SHARE UPDATE EXCLUSIVE. Reads and writes go on.
-- Back out     : backout/06_PRE_build_indexes_backout.sql
-- Note         : CREATE INDEX CONCURRENTLY cannot run in a transaction
--                (CH-03). It waits for old queries to end and blocks nobody
--                while it waits, so lock_timeout is 30 minutes here. If the
--                script is interrupted, run it again: it first removes any
--                half-built index.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 06_PRE_build_indexes.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

SET lock_timeout = '30min';
SET statement_timeout = 0;
SET ROLE stemline_owner;

-- Clear half-built indexes from an earlier attempt, if any.
SELECT format('DROP INDEX CONCURRENTLY %s', i.indexrelid::regclass)
  FROM pg_index i
 WHERE NOT i.indisvalid
   AND i.indexrelid IN (to_regclass('sales.uq_invoice_no'), to_regclass('sales.ix_claim_evidence_scan'), to_regclass('sales.ix_invoice_line_order_line'))
\gexec

CREATE UNIQUE INDEX CONCURRENTLY IF NOT EXISTS uq_invoice_no ON sales.invoice (invoice_no);
CREATE INDEX CONCURRENTLY IF NOT EXISTS ix_claim_evidence_scan ON sales.claim (evidence_scan_id);
CREATE INDEX CONCURRENTLY IF NOT EXISTS ix_invoice_line_order_line ON sales.invoice_line (order_line_id);

DO $$
DECLARE n integer;
BEGIN
  SELECT count(*) INTO n FROM pg_index
   WHERE indisvalid AND indexrelid IN (to_regclass('sales.uq_invoice_no'), to_regclass('sales.ix_claim_evidence_scan'), to_regclass('sales.ix_invoice_line_order_line'));
  IF n <> 3 THEN RAISE EXCEPTION 'Only % of 3 indexes are valid. Run this script again.', n; END IF;
  RAISE NOTICE 'Three indexes built and valid';
END $$;

RESET ROLE;
RESET lock_timeout;
```

## scripts/07\_PRE\_constraints\_add.sql

[Open the file](output/scripts/07_PRE_constraints_add.sql) · SQL code, 3 KB

```
-- ============================================================================
-- 07_PRE_constraints_add.sql
-- ============================================================================
-- Purpose      : Put the corrected constraints in place. New rows are checked
--                from this moment. Existing rows are checked by script 08,
--                which is separate so that no blocking lock is held while the
--                large tables are read.
-- Objects      : sales.invoice, sales.invoice_line, sales.order_line,
--                inbound.customs_entry
-- Rules        : KY-03, KY-04, KY-05, KY-06
-- Run          : Tuesday 20 October 2026, after 21:00, applications up.
-- Expected time: under 1 minute; no table is read
-- Locks        : ACCESS EXCLUSIVE on sales.invoice, sales.invoice_line and
--                sales.order_line, and SHARE ROW EXCLUSIVE on
--                inbound.customs_entry and inbound.shipment, for milliseconds.
--                Waits at most 4 seconds, then fails without harm; run it
--                again.
-- Back out     : backout/07_PRE_constraints_add_backout.sql
-- Note         : The old rule "quantity > 0" can never hold: cancelled lines
--                are kept with status CX and quantity 0 (318,406 in
--                production). The new rule says what the table comment says.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 07_PRE_constraints_add.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

-- KY-03: invoice number, using the index built by script 06.
ALTER TABLE sales.invoice ADD CONSTRAINT uq_invoice_no UNIQUE USING INDEX uq_invoice_no;

-- KY-05: invoice lines no longer disappear with their invoice. The rebuild tool that
-- needed the cascade was retired on 12 May 2026 and waiver W-016 ended on 30 June 2026.
ALTER TABLE sales.invoice_line DROP CONSTRAINT fk_invoice_line_invoice;
ALTER TABLE sales.invoice_line ADD CONSTRAINT fk_invoice_line_invoice
  FOREIGN KEY (invoice_id) REFERENCES sales.invoice (invoice_id) NOT VALID;

-- KY-06: a check that describes the data the business keeps.
ALTER TABLE sales.order_line DROP CONSTRAINT ck_order_line_quantity;
ALTER TABLE sales.order_line ADD CONSTRAINT ck_order_line_quantity
  CHECK (quantity > 0 OR (quantity = 0 AND line_status = 'CX')) NOT VALID;

-- KY-04: customs entries belong to a shipment.
ALTER TABLE inbound.customs_entry ADD CONSTRAINT fk_customs_entry_shipment
  FOREIGN KEY (shipment_id) REFERENCES inbound.shipment (shipment_id) NOT VALID;

COMMIT;
```

## scripts/08\_PRE\_constraints\_validate.sql

[Open the file](output/scripts/08_PRE_constraints_validate.sql) · SQL code, 2 KB

```
-- ============================================================================
-- 08_PRE_constraints_validate.sql
-- ============================================================================
-- Purpose      : Check all existing rows against four constraints, so that
--                none is left NOT VALID.
-- Objects      : inbound.box (fk_box_grower), inbound.customs_entry,
--                sales.order_line, sales.invoice_line
-- Rules        : KY-04, KY-05, KY-06
-- Run          : Tuesday 20 October 2026, after 21:00, applications up.
-- Expected time: about 10 minutes: reads 65.6 GB (box 4.9, order_line 24.5,
--                invoice_line 36.2) at 7 GB a minute
-- Locks        : SHARE UPDATE EXCLUSIVE. Reads and writes go on.
-- Back out     : Nothing to reverse: a validated constraint does what it did
--                before. Script 07 has its own back-out.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 08_PRE_constraints_validate.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE inbound.customs_entry VALIDATE CONSTRAINT fk_customs_entry_shipment;
ALTER TABLE inbound.box           VALIDATE CONSTRAINT fk_box_grower;
ALTER TABLE sales.order_line      VALIDATE CONSTRAINT ck_order_line_quantity;
ALTER TABLE sales.invoice_line    VALIDATE CONSTRAINT fk_invoice_line_invoice;

DO $$
DECLARE v text;
BEGIN
  SELECT string_agg(conrelid::regclass || '.' || conname, ', ') INTO v FROM pg_constraint WHERE NOT convalidated;
  IF v IS NOT NULL THEN RAISE EXCEPTION 'Still NOT VALID: %', v; END IF;
  RAISE NOTICE 'No constraint is NOT VALID';
END $$;

COMMIT;
```

## scripts/09\_PRE\_temp\_reading\_partitions.sql

[Open the file](output/scripts/09_PRE_temp_reading_partitions.sql) · SQL code, 2 KB

```
-- ============================================================================
-- 09_PRE_temp_reading_partitions.sql
-- ============================================================================
-- Purpose      : Create the monthly partitions for December 2026 to June 2027.
--                The last one that exists is November 2026. There is no
--                default partition, so from 00:00 UTC on 1 December every
--                logger reading would be refused, in the middle of the freeze.
-- Objects      : coldchain.temp_reading
-- Rules        : None. Not a deviation; needed so that the cold chain goes on
--                working through the freeze.
-- Run          : Wednesday 21 October 2026, after 21:00, applications up.
-- Expected time: under 1 minute; the partitions are empty
-- Locks        : ACCESS EXCLUSIVE on coldchain.temp_reading and SHARE ROW
--                EXCLUSIVE on coldchain.logger, for milliseconds. Waits at
--                most 4 seconds, then fails without harm; run it again.
-- Back out     : backout/09_PRE_temp_reading_partitions_backout.sql
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 09_PRE_temp_reading_partitions.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

CREATE TABLE coldchain.temp_reading_2026_12 PARTITION OF coldchain.temp_reading FOR VALUES FROM ('2026-12-01 00:00:00') TO ('2027-01-01 00:00:00');
CREATE TABLE coldchain.temp_reading_2027_01 PARTITION OF coldchain.temp_reading FOR VALUES FROM ('2027-01-01 00:00:00') TO ('2027-02-01 00:00:00');
CREATE TABLE coldchain.temp_reading_2027_02 PARTITION OF coldchain.temp_reading FOR VALUES FROM ('2027-02-01 00:00:00') TO ('2027-03-01 00:00:00');
CREATE TABLE coldchain.temp_reading_2027_03 PARTITION OF coldchain.temp_reading FOR VALUES FROM ('2027-03-01 00:00:00') TO ('2027-04-01 00:00:00');
CREATE TABLE coldchain.temp_reading_2027_04 PARTITION OF coldchain.temp_reading FOR VALUES FROM ('2027-04-01 00:00:00') TO ('2027-05-01 00:00:00');
CREATE TABLE coldchain.temp_reading_2027_05 PARTITION OF coldchain.temp_reading FOR VALUES FROM ('2027-05-01 00:00:00') TO ('2027-06-01 00:00:00');
CREATE TABLE coldchain.temp_reading_2027_06 PARTITION OF coldchain.temp_reading FOR VALUES FROM ('2027-06-01 00:00:00') TO ('2027-07-01 00:00:00');

COMMIT;
```

## scripts/10\_PRE\_temp\_reading\_index.sql

[Open the file](output/scripts/10_PRE_temp_reading_index.sql) · SQL code, 7 KB

```
-- ============================================================================
-- 10_PRE_temp_reading_index.sql
-- ============================================================================
-- Purpose      : Index the logger key on the temperature readings, one
--                partition at a time, while the loggers go on reporting.
-- Objects      : coldchain.temp_reading
-- Rules        : IX-01
-- Run          : Wednesday 21 October 2026, after 21:00, applications up.
-- Expected time: about 11 minutes: 6.4 GB at 0.6 GB a minute. The size comes
--                from a trial on PostgreSQL 16 (7.05 bytes a row for 1,204
--                loggers, 902 million rows).
-- Locks        : SHARE UPDATE EXCLUSIVE on each partition. The first and last
--                steps take SHARE and ACCESS EXCLUSIVE locks on index or
--                parent for milliseconds.
-- Back out     : backout/10_PRE_temp_reading_index_backout.sql
-- Note         : CREATE INDEX CONCURRENTLY cannot run in a transaction
--                (CH-03). If the script is interrupted, run the back-out and
--                then this script again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 10_PRE_temp_reading_index.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

SET lock_timeout = '4s';
SET statement_timeout = 0;
SET ROLE stemline_owner;

-- The parent index is empty and not valid until every partition is attached.
CREATE INDEX ix_temp_reading_logger ON ONLY coldchain.temp_reading (logger_id);

-- A concurrent build waits for old queries and blocks nobody while it waits.
SET lock_timeout = '30min';
CREATE INDEX CONCURRENTLY temp_reading_2025_07_logger_id_idx ON coldchain.temp_reading_2025_07 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2025_08_logger_id_idx ON coldchain.temp_reading_2025_08 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2025_09_logger_id_idx ON coldchain.temp_reading_2025_09 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2025_10_logger_id_idx ON coldchain.temp_reading_2025_10 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2025_11_logger_id_idx ON coldchain.temp_reading_2025_11 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2025_12_logger_id_idx ON coldchain.temp_reading_2025_12 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_01_logger_id_idx ON coldchain.temp_reading_2026_01 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_02_logger_id_idx ON coldchain.temp_reading_2026_02 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_03_logger_id_idx ON coldchain.temp_reading_2026_03 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_04_logger_id_idx ON coldchain.temp_reading_2026_04 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_05_logger_id_idx ON coldchain.temp_reading_2026_05 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_06_logger_id_idx ON coldchain.temp_reading_2026_06 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_07_logger_id_idx ON coldchain.temp_reading_2026_07 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_08_logger_id_idx ON coldchain.temp_reading_2026_08 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_09_logger_id_idx ON coldchain.temp_reading_2026_09 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_10_logger_id_idx ON coldchain.temp_reading_2026_10 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_11_logger_id_idx ON coldchain.temp_reading_2026_11 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2026_12_logger_id_idx ON coldchain.temp_reading_2026_12 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2027_01_logger_id_idx ON coldchain.temp_reading_2027_01 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2027_02_logger_id_idx ON coldchain.temp_reading_2027_02 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2027_03_logger_id_idx ON coldchain.temp_reading_2027_03 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2027_04_logger_id_idx ON coldchain.temp_reading_2027_04 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2027_05_logger_id_idx ON coldchain.temp_reading_2027_05 (logger_id);
CREATE INDEX CONCURRENTLY temp_reading_2027_06_logger_id_idx ON coldchain.temp_reading_2027_06 (logger_id);

SET lock_timeout = '4s';
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2025_07_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2025_08_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2025_09_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2025_10_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2025_11_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2025_12_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_01_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_02_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_03_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_04_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_05_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_06_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_07_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_08_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_09_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_10_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_11_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2026_12_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2027_01_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2027_02_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2027_03_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2027_04_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2027_05_logger_id_idx;
ALTER INDEX coldchain.ix_temp_reading_logger ATTACH PARTITION coldchain.temp_reading_2027_06_logger_id_idx;

DO $$ BEGIN
  IF NOT (SELECT indisvalid FROM pg_index WHERE indexrelid = 'coldchain.ix_temp_reading_logger'::regclass) THEN
    RAISE EXCEPTION 'ix_temp_reading_logger is not valid: a partition is missing';
  END IF;
  RAISE NOTICE 'ix_temp_reading_logger is valid on every partition';
END $$;

RESET ROLE;
RESET lock_timeout;
```

## scripts/11\_OUT\_scan\_event\_bigint.sql

[Open the file](output/scripts/11_OUT_scan_event_bigint.sql) · SQL code, 11 KB

```
-- ============================================================================
-- 11_OUT_scan_event_bigint.sql
-- ============================================================================
-- Purpose      : Widen the scan number from integer to bigint before it runs
--                out (96.5 per cent used on 9 October; it would run out in
--                late December, inside the freeze), in the scan table and in
--                everything that holds a scan number. In the same rewrite,
--                store the scan time as an instant.
-- Objects      : inbound.scan_event, inbound.box_exceptions,
--                coldchain.probe_check, sales.claim.evidence_scan_id,
--                inbound.fn_record_scan, inbound.fn_open_exception,
--                portal.fn_submit_claim, inbound.v_receiving_today,
--                inbound.v_exception_aging
-- Rules        : KY-02, KY-04, DT-01, PR-01
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15. First script of the outage. It must not be left out.
-- Expected time: about 23 minutes: rewrite 9.4 GB at 0.85 GB a minute = 11.1;
--                indexes 7.6 GB at 1.5 = 5.1; counts before and after 2 x 1.3;
--                three foreign key checks, at most 4
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/11_OUT_scan_event_bigint_backout.sql
-- Note         : The handheld sends its own clock, set to the local time of
--                its site, so each scan is converted with the time zone of its
--                site. In the hour that repeats when clocks go back, a scan is
--                put in the first pass if it would otherwise be dated after it
--                was received. Function arguments keep their order, and J-02
--                still sends its clock as a plain timestamp; the function does
--                the conversion. J-02 and P-01 need no change.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 11_OUT_scan_event_bigint.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

-- 1. Before: rows, and the sum of all clock readings as they stand ---------------------
SELECT set_config('chg.rows',  count(*)::text, true) AS rows_before,
       set_config('chg.clock', coalesce(sum(extract(epoch FROM scanned_at)), 0)::text, true) AS clock_sum_before
  FROM inbound.scan_event;
SELECT last_value AS seq_last, is_called AS seq_called FROM inbound.scan_event_scan_event_id_seq \gset

-- 2. Take off what depends on the columns ----------------------------------------------
DROP VIEW inbound.v_exception_aging;
DROP VIEW inbound.v_receiving_today;
ALTER TABLE inbound.box_exceptions DROP CONSTRAINT fk_box_exceptions_scan;
ALTER TABLE sales.claim            DROP CONSTRAINT fk_claim_scan;
-- A cast from timestamptz to date depends on the session time zone and cannot be indexed.
DROP INDEX inbound.ix_scan_event_day;
ALTER TABLE inbound.scan_event ALTER COLUMN scan_event_id DROP DEFAULT;
DROP SEQUENCE inbound.scan_event_scan_event_id_seq;

-- 3. One rewrite for both columns --------------------------------------------------------
DO $$
DECLARE
  tz  text;   -- the time zone of the site of the row
  std text;   -- the clock reading as an instant; in the repeated hour, the second pass
BEGIN
  SELECT 'CASE site_code ' || string_agg(format('WHEN %L THEN %L', site_code, time_zone), ' ' ORDER BY site_code) || ' END'
    INTO tz FROM ref.site;
  std := format('(scanned_at AT TIME ZONE %s)', tz);
  EXECUTE format($q$
    ALTER TABLE inbound.scan_event
      ALTER COLUMN scan_event_id TYPE bigint,
      ALTER COLUMN scanned_at TYPE timestamptz USING
        CASE WHEN %1$s > received_at + interval '5 minutes'
              AND (%1$s - interval '1 hour') AT TIME ZONE %2$s = scanned_at
             THEN %1$s - interval '1 hour'
             ELSE %1$s END $q$, std, tz);
END $$;

ALTER TABLE inbound.scan_event ALTER COLUMN scan_event_id ADD GENERATED BY DEFAULT AS IDENTITY (SEQUENCE NAME inbound.scan_event_scan_event_id_seq);
SELECT setval('inbound.scan_event_scan_event_id_seq', :seq_last, :'seq_called') AS next_scan_number_follows;
GRANT USAGE ON SEQUENCE inbound.scan_event_scan_event_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE inbound.scan_event_scan_event_id_seq TO etl_rw;
COMMENT ON COLUMN inbound.scan_event.scanned_at IS 'Instant of the scan, worked out from the clock on the handheld and the time zone of its site.';

-- Serves v_receiving_today in place of ix_scan_event_day.
CREATE INDEX ix_scan_event_site_scanned ON inbound.scan_event (site_code, scanned_at);

-- 4. Every other column that holds a scan number ------------------------------------------
ALTER TABLE inbound.box_exceptions ALTER COLUMN scan_event_id    TYPE bigint;
ALTER TABLE coldchain.probe_check  ALTER COLUMN scan_ref         TYPE bigint;
ALTER TABLE sales.claim            ALTER COLUMN evidence_scan_id TYPE bigint;
ANALYZE inbound.scan_event;
ANALYZE inbound.box_exceptions;
ANALYZE coldchain.probe_check;
ANALYZE sales.claim;
ALTER TABLE inbound.box_exceptions ADD CONSTRAINT fk_box_exceptions_scan FOREIGN KEY (scan_event_id) REFERENCES inbound.scan_event (scan_event_id);
ALTER TABLE sales.claim            ADD CONSTRAINT fk_claim_scan FOREIGN KEY (evidence_scan_id) REFERENCES inbound.scan_event (scan_event_id);
ALTER TABLE coldchain.probe_check  ADD CONSTRAINT fk_probe_check_scan FOREIGN KEY (scan_ref) REFERENCES inbound.scan_event (scan_event_id);

-- 5. Functions that pass a scan number -------------------------------------------------------
DROP FUNCTION inbound.fn_record_scan(text, text, bigint, text, text, timestamp without time zone);
CREATE FUNCTION inbound.fn_record_scan(p_site_code text, p_device_id text, p_device_seq bigint, p_barcode text, p_event_type text, p_scanned_at timestamp without time zone) RETURNS bigint
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO pg_catalog, pg_temp
    AS $$
DECLARE
  v_box_id bigint;
  v_scan_id bigint;
  v_time_zone text;
  v_scanned_at timestamptz;
BEGIN
  SELECT box_id INTO STRICT v_box_id FROM inbound.box WHERE box_barcode = p_barcode;
  SELECT time_zone INTO STRICT v_time_zone FROM ref.site WHERE site_code = p_site_code;
  -- p_scanned_at is the handheld clock, set to the local time of its site. In the hour that
  -- repeats when clocks go back, take the first pass if the second is still to come.
  v_scanned_at := p_scanned_at AT TIME ZONE v_time_zone;
  IF v_scanned_at > now() + interval '5 minutes'
     AND (v_scanned_at - interval '1 hour') AT TIME ZONE v_time_zone = p_scanned_at THEN
    v_scanned_at := v_scanned_at - interval '1 hour';
  END IF;
  -- handhelds re-post the whole buffer until they get an ack
  INSERT INTO inbound.scan_event (site_code, device_id, device_seq, box_id, event_type, scanned_at)
  VALUES (p_site_code, p_device_id, p_device_seq, v_box_id, p_event_type, v_scanned_at)
  ON CONFLICT (site_code, device_id, device_seq) DO NOTHING
  RETURNING scan_event_id INTO v_scan_id;
  IF v_scan_id IS NULL THEN
    SELECT scan_event_id INTO v_scan_id FROM inbound.scan_event
     WHERE site_code = p_site_code AND device_id = p_device_id AND device_seq = p_device_seq;
  END IF;
  RETURN v_scan_id;
END $$;
REVOKE ALL ON FUNCTION inbound.fn_record_scan(text, text, bigint, text, text, timestamp without time zone) FROM PUBLIC;
GRANT EXECUTE ON FUNCTION inbound.fn_record_scan(text, text, bigint, text, text, timestamp without time zone) TO app_rw;

DROP FUNCTION inbound.fn_open_exception(integer, text, text);
CREATE FUNCTION inbound.fn_open_exception(p_scan_event_id bigint, p_reason_code text, p_note text) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_id bigint;
BEGIN

… (the rest is in the original file)
```

## scripts/12\_OUT\_box\_exception\_rename.sql

[Open the file](output/scripts/12_OUT_box_exception_rename.sql) · SQL code, 3 KB

```
-- ============================================================================
-- 12_OUT_box_exception_rename.sql
-- ============================================================================
-- Purpose      : Give the table its singular name, and keep the old name as a
--                view so that the application, the handhelds and Tableau go on
--                working.
-- Objects      : inbound.box_exceptions (becomes inbound.box_exception),
--                inbound.fn_open_exception
-- Rules        : NM-01
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15.
-- Expected time: under 1 minute; no data is moved
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/12_OUT_box_exception_rename_backout.sql
-- Note         : The view is simple, so PostgreSQL passes SELECT, INSERT,
--                UPDATE and DELETE through it. It stays until A-01 and R-01
--                use the new name, and at least one release (NM-01).
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 12_OUT_box_exception_rename.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE inbound.box_exceptions RENAME TO box_exception;
COMMENT ON TABLE inbound.box_exception IS 'One row per damaged, short or held box found at scan.';

CREATE VIEW inbound.box_exceptions AS
 SELECT box_exception_id, scan_event_id, reason_code, note, resolved_at, created_at FROM inbound.box_exception;
-- Same default as the table, so that an INSERT through the old name behaves the same.
ALTER VIEW inbound.box_exceptions ALTER COLUMN created_at SET DEFAULT now();
COMMENT ON VIEW inbound.box_exceptions IS 'Former name of inbound.box_exception, kept for A-01 and Tableau (NM-01). Remove once neither uses it.';
GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE inbound.box_exceptions TO app_rw;
GRANT SELECT, INSERT, UPDATE ON TABLE inbound.box_exceptions TO etl_rw;
GRANT SELECT ON TABLE inbound.box_exceptions TO bi_ro;

CREATE OR REPLACE FUNCTION inbound.fn_open_exception(p_scan_event_id bigint, p_reason_code text, p_note text) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_id bigint;
BEGIN
  INSERT INTO inbound.box_exception (scan_event_id, reason_code, note) VALUES (p_scan_event_id, p_reason_code, p_note)
  RETURNING box_exception_id INTO v_id;
  RETURN v_id;
END $$;

COMMIT;
```

## scripts/13\_OUT\_claim\_grower.sql

[Open the file](output/scripts/13_OUT_claim_grower.sql) · SQL code, 6 KB

```
-- ============================================================================
-- 13_OUT_claim_grower.sql
-- ============================================================================
-- Purpose      : Point claims at growers that exist, keep it so with a foreign
--                key, and store opened_at as an instant.
-- Objects      : sales.claim, new table util.claim_grower_repair, new
--                functions ref.fn_current_grower and
--                sales.fn_claim_resolve_grower
-- Rules        : KY-04, DT-01, DC-01
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15.
-- Expected time: under 1 minute; 318,440 rows, 0.09 GB
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/13_OUT_claim_grower_backout.sql
-- Note         : Growers folded into another record are followed through
--                ref.grower_merge to the record that exists today (412 goes to
--                518 and on to 733). Grower 0 means "not known" and becomes
--                empty. Programs still send merged numbers: the orphans in the
--                UAT copy were opened after the merge. So a trigger makes the
--                same translation on every new claim; without it the foreign
--                key would refuse those claims. The trigger that e-mails
--                customers and the one that stamps updated_at are off during
--                the repair, so nobody is e-mailed.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 13_OUT_claim_grower.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

SELECT set_config('chg.rows', count(*)::text, true) AS claims_before,
       set_config('chg.orphans', count(*) FILTER (WHERE c.grower_id IS NOT NULL AND g.grower_id IS NULL)::text, true) AS without_grower_before,
       set_config('chg.mails', (SELECT last_value::text FROM notify.outbox_outbox_id_seq), true) AS last_mail_before
  FROM sales.claim c LEFT JOIN ref.grower g USING (grower_id);

CREATE FUNCTION ref.fn_current_grower(p_grower_id bigint) RETURNS bigint
    LANGUAGE sql STABLE
    AS $$
  WITH RECURSIVE chain AS (
      SELECT p_grower_id AS id, 0 AS depth
      UNION ALL
      SELECT m.new_grower_id, c.depth + 1 FROM chain c JOIN ref.grower_merge m ON m.old_grower_id = c.id WHERE c.depth < 20)
  SELECT id FROM chain ORDER BY depth DESC LIMIT 1
$$;
COMMENT ON FUNCTION ref.fn_current_grower(bigint) IS 'Follows ref.grower_merge from a grower number to the record that stands for it today.';

-- What was changed, for the auditors and for the back-out.
CREATE TABLE util.claim_grower_repair (
    claim_no          text PRIMARY KEY,
    former_grower_id  bigint NOT NULL,
    repaired_at       timestamptz NOT NULL DEFAULT now()
);
COMMENT ON TABLE util.claim_grower_repair IS 'One row per claim whose grower was corrected on 24 October 2026, with the grower number it held before. That number is no longer in ref.grower.';

INSERT INTO util.claim_grower_repair (claim_no, former_grower_id)
SELECT c.claim_no, c.grower_id FROM sales.claim c
 WHERE c.grower_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM ref.grower g WHERE g.grower_id = c.grower_id);

ALTER TABLE sales.claim DISABLE TRIGGER trg_claim_notify;
ALTER TABLE sales.claim DISABLE TRIGGER trg_claim_touch;
UPDATE sales.claim c
   SET grower_id = CASE WHEN r.former_grower_id = 0 THEN NULL ELSE ref.fn_current_grower(r.former_grower_id) END
  FROM util.claim_grower_repair r
 WHERE r.claim_no = c.claim_no;
ALTER TABLE sales.claim ENABLE TRIGGER trg_claim_notify;
ALTER TABLE sales.claim ENABLE TRIGGER trg_claim_touch;

SELECT former_grower_id, CASE WHEN former_grower_id = 0 THEN NULL ELSE ref.fn_current_grower(former_grower_id) END AS now_grower_id, count(*) AS claims
  FROM util.claim_grower_repair GROUP BY 1, 2 ORDER BY 1;

ALTER TABLE sales.claim ADD CONSTRAINT fk_claim_grower FOREIGN KEY (grower_id) REFERENCES ref.grower (grower_id);
COMMENT ON COLUMN sales.claim.grower_id IS 'Grower charged with the claim. Empty when not known.';

CREATE FUNCTION sales.fn_claim_resolve_grower() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  IF NEW.grower_id = 0 THEN
    NEW.grower_id := NULL;                                  -- 0 is sent for "not known"
  ELSIF NEW.grower_id IS NOT NULL AND NOT EXISTS (SELECT 1 FROM ref.grower g WHERE g.grower_id = NEW.grower_id) THEN
    NEW.grower_id := ref.fn_current_grower(NEW.grower_id);  -- merged grower; the foreign key refuses any other
  END IF;
  RETURN NEW;
END $$;
CREATE TRIGGER trg_claim_resolve_grower BEFORE INSERT OR UPDATE OF grower_id ON sales.claim
  FOR EACH ROW EXECUTE FUNCTION sales.fn_claim_resolve_grower();

-- DT-01. opened_at and created_at were stamped in the same moment in Eastern time. Where they
-- agree, created_at settles which pass of the repeated autumn hour is meant.
ALTER TABLE sales.claim
  ALTER COLUMN opened_at DROP DEFAULT,
  ALTER COLUMN opened_at TYPE timestamptz USING
    CASE WHEN created_at AT TIME ZONE 'America/New_York' = opened_at THEN created_at
         ELSE opened_at AT TIME ZONE 'America/New_York' END,
  ALTER COLUMN opened_at SET DEFAULT now();
ANALYZE sales.claim;

DO $$
DECLARE n bigint; o bigint; r bigint; m bigint;
BEGIN
  SELECT count(*), count(*) FILTER (WHERE c.grower_id IS NOT NULL AND g.grower_id IS NULL) INTO n, o
    FROM sales.claim c LEFT JOIN ref.grower g USING (grower_id);
  SELECT count(*) INTO r FROM util.claim_grower_repair;
  SELECT last_value INTO m FROM notify.outbox_outbox_id_seq;
  RAISE NOTICE 'claims after: %, without a grower record: %, corrected: %', n, o, r;
  IF n <> current_setting('chg.rows')::bigint THEN RAISE EXCEPTION 'claim rows changed from % to %', current_setting('chg.rows'), n; END IF;
  IF o <> 0 THEN RAISE EXCEPTION '% claims still have no grower record', o; END IF;
  IF r <> current_setting('chg.orphans')::bigint THEN RAISE EXCEPTION '% claims to correct, % corrected', current_setting('chg.orphans'), r; END IF;
  IF m <> current_setting('chg.mails')::bigint THEN RAISE EXCEPTION 'customer e-mails were queued by the repair'; END IF;
END $$;

COMMIT;
```

## scripts/14\_OUT\_shipment\_duplicates.sql

[Open the file](output/scripts/14_OUT_shipment_duplicates.sql) · SQL code, 7 KB

```
-- ============================================================================
-- 14_OUT_shipment_duplicates.sql
-- ============================================================================
-- Purpose      : Remove waybills that were loaded twice for the same flight,
--                stop it happening again, and store loaded_at as an instant.
-- Objects      : inbound.shipment, inbound.box, inbound.customs_entry,
--                inbound.usda_inspection, new table util.shipment_duplicate
-- Rules        : KY-03, IX-02, DT-01, DC-01
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15.
-- Expected time: under 1 minute; 212,480 rows, 0.04 GB
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/14_OUT_shipment_duplicates_backout.sql
-- Note         : A rerun of J-01 by hand loads a waybill a second time. The
--                first row is kept; boxes, customs entries and inspections on
--                the second are moved to it. A split arrival (same waybill,
--                another flight or date) and a waybill number the airline has
--                used again are real and stay, so the waybill number alone
--                cannot be unique: see the register, KY-03. J-01 must add ON
--                CONFLICT DO NOTHING before this script, or a rerun by hand
--                will fail.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 14_OUT_shipment_duplicates.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

SELECT set_config('chg.rows', count(*)::text, true) AS shipments_before,
       set_config('chg.surplus', (count(*) - count(DISTINCT (awb_no, flight_no, flight_date)))::text, true) AS surplus_before
  FROM inbound.shipment;
SELECT (SELECT count(*) FROM inbound.customs_entry) AS customs_entries_before, (SELECT count(*) FROM inbound.usda_inspection) AS inspections_before;

-- History of the rows removed (KY-04 exempts such a table), enough to put them back.
CREATE TABLE util.shipment_duplicate (
    shipment_id         bigint PRIMARY KEY,
    kept_shipment_id    bigint NOT NULL,
    awb_no              text NOT NULL,
    carrier_id          smallint NOT NULL,
    flight_no           text NOT NULL,
    flight_date         date NOT NULL,
    origin_site         text NOT NULL,
    boxes_manifested    integer NOT NULL,
    arrived_at          timestamptz,
    loaded_at           timestamptz NOT NULL,
    created_at          timestamptz NOT NULL,
    moved_box_ids       bigint[] NOT NULL,
    moved_customs_ids   bigint[] NOT NULL,
    moved_inspection_ids bigint[] NOT NULL,
    removed_at          timestamptz NOT NULL DEFAULT now()
);
COMMENT ON TABLE util.shipment_duplicate IS 'One row per shipment row removed on 24 October 2026 because the same waybill had been loaded twice for the same flight and date.';

INSERT INTO util.shipment_duplicate (shipment_id, kept_shipment_id, awb_no, carrier_id, flight_no, flight_date, origin_site, boxes_manifested, arrived_at, loaded_at, created_at,
                                     moved_box_ids, moved_customs_ids, moved_inspection_ids)
SELECT s.shipment_id, s.kept, s.awb_no, s.carrier_id, s.flight_no, s.flight_date, s.origin_site, s.boxes_manifested, s.arrived_at, s.loaded_at AT TIME ZONE 'UTC', s.created_at,
       ARRAY(SELECT b.box_id FROM inbound.box b WHERE b.shipment_id = s.shipment_id),
       ARRAY(SELECT c.customs_entry_id FROM inbound.customs_entry c WHERE c.shipment_id = s.shipment_id),
       ARRAY(SELECT u.usda_inspection_id FROM inbound.usda_inspection u WHERE u.shipment_id = s.shipment_id)
  FROM (SELECT x.*, min(shipment_id) OVER (PARTITION BY awb_no, flight_no, flight_date) AS kept FROM inbound.shipment x) s
 WHERE s.shipment_id <> s.kept;

-- A pair must agree in every other column, or it is not a double load.
DO $$
DECLARE n bigint;
BEGIN
  SELECT count(*) INTO n FROM util.shipment_duplicate d JOIN inbound.shipment k ON k.shipment_id = d.kept_shipment_id
   WHERE (d.carrier_id, d.origin_site, d.boxes_manifested) <> (k.carrier_id, k.origin_site, k.boxes_manifested) OR d.arrived_at IS DISTINCT FROM k.arrived_at;
  IF n > 0 THEN RAISE EXCEPTION '% repeated waybills differ in other columns. Nothing was changed.', n; END IF;
END $$;

UPDATE inbound.box             b SET shipment_id = d.kept_shipment_id FROM util.shipment_duplicate d WHERE b.shipment_id = d.shipment_id;
UPDATE inbound.customs_entry   c SET shipment_id = d.kept_shipment_id FROM util.shipment_duplicate d WHERE c.shipment_id = d.shipment_id;
UPDATE inbound.usda_inspection u SET shipment_id = d.kept_shipment_id FROM util.shipment_duplicate d WHERE u.shipment_id = d.shipment_id;
DELETE FROM inbound.shipment s USING util.shipment_duplicate d WHERE s.shipment_id = d.shipment_id;

ALTER TABLE inbound.shipment ADD CONSTRAINT uq_shipment_awb_flight UNIQUE (awb_no, flight_no, flight_date);
DROP INDEX inbound.ix_shipment_awb;    -- IX-02: now the leading part of the new unique index

-- DT-01. J-01 loads as etl_loader, whose sessions run in UTC. created_at is stamped in the same
-- moment and settles the rows that were loaded by hand from a session in Eastern time.
ALTER TABLE inbound.shipment
  ALTER COLUMN loaded_at DROP DEFAULT,
  ALTER COLUMN loaded_at TYPE timestamptz USING
    CASE WHEN created_at AT TIME ZONE 'UTC' = loaded_at OR created_at AT TIME ZONE 'America/New_York' = loaded_at THEN created_at
         ELSE loaded_at AT TIME ZONE 'UTC' END,
  ALTER COLUMN loaded_at SET DEFAULT now();
COMMENT ON TABLE inbound.shipment IS 'One row per air waybill and flight. A split arrival has one row per flight, and an airline may use a waybill number again after some months.';
ANALYZE inbound.shipment;

DO $$
DECLARE n bigint; d bigint;
BEGIN
  SELECT count(*) INTO n FROM inbound.shipment;
  SELECT count(*) INTO d FROM util.shipment_duplicate;
  RAISE NOTICE 'shipments after: %, removed: %, boxes moved: %, customs entries moved: %, inspections moved: %', n, d,
    (SELECT coalesce(sum(cardinality(moved_box_ids)), 0) FROM util.shipment_duplicate),
    (SELECT coalesce(sum(cardinality(moved_customs_ids)), 0) FROM util.shipment_duplicate),
    (SELECT coalesce(sum(cardinality(moved_inspection_ids)), 0) FROM util.shipment_duplicate);
  IF d <> current_setting('chg.surplus')::bigint OR n <> current_setting('chg.rows')::bigint - d THEN
    RAISE EXCEPTION 'Expected to remove % of % shipments, removed %', current_setting('chg.surplus'), current_setting('chg.rows'), d;
  END IF;
END $$;
SELECT (SELECT count(*) FROM inbound.customs_entry) AS customs_entries_after, (SELECT count(*) FROM inbound.usda_inspection) AS inspections_after;

COMMIT;
```

## scripts/15\_OUT\_small\_tables.sql

[Open the file](output/scripts/15_OUT_small_tables.sql) · SQL code, 7 KB

```
-- ============================================================================
-- 15_OUT_small_tables.sql
-- ============================================================================
-- Purpose      : Correct types, keys and missing created_at columns on eight
--                small tables.
-- Objects      : procure.purchase_order, procure.purchase_order_line,
--                sales.price_list_item, sales."tblCreditMemo",
--                inbound.customs_entry, inbound.usda_inspection,
--                sales.claim_photo, coldchain.probe_check
-- Rules        : KY-02, DT-01, DT-02, DT-03, AU-01
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15.
-- Expected time: about 1 minute: 0.16 GB of tables and 0.08 GB of indexes
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/15_OUT_small_tables_backout.sql
-- Note         : created_at on usda_inspection and price_list_item is new.
--                Rows already there carry the moment of this script, and the
--                column comment says so: the true date was never recorded and
--                is not invented. purchase_order.created_at was written by the
--                application in Eastern time.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 15_OUT_small_tables.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

CREATE TEMP TABLE before_change ON COMMIT DROP AS
SELECT 'procure.purchase_order' AS table_name, count(*) AS n, NULL::numeric AS amount FROM procure.purchase_order
UNION ALL SELECT 'procure.purchase_order_line' AS table_name, count(*) AS n, sum(unit_cost::numeric) AS amount FROM procure.purchase_order_line
UNION ALL SELECT 'sales.price_list_item' AS table_name, count(*) AS n, sum(unit_price::numeric) AS amount FROM sales.price_list_item
UNION ALL SELECT 'sales."tblCreditMemo"' AS table_name, count(*) AS n, sum(memo_amount::numeric) AS amount FROM sales."tblCreditMemo"
UNION ALL SELECT 'inbound.customs_entry' AS table_name, count(*) AS n, sum(duty_amount::numeric + mpf_amount::numeric) AS amount FROM inbound.customs_entry
UNION ALL SELECT 'inbound.usda_inspection' AS table_name, count(*) AS n, NULL::numeric AS amount FROM inbound.usda_inspection
UNION ALL SELECT 'sales.claim_photo' AS table_name, count(*) AS n, NULL::numeric AS amount FROM sales.claim_photo
UNION ALL SELECT 'coldchain.probe_check' AS table_name, count(*) AS n, NULL::numeric AS amount FROM coldchain.probe_check;

ALTER TABLE procure.purchase_order
  ALTER COLUMN created_at DROP DEFAULT,
  ALTER COLUMN created_at TYPE timestamptz USING created_at AT TIME ZONE 'America/New_York',
  ALTER COLUMN created_at SET DEFAULT now(),
  ALTER COLUMN incoterm TYPE text;
ALTER TABLE procure.purchase_order_line ALTER COLUMN unit_cost TYPE numeric(12,4);
ALTER TABLE sales.price_list_item
  ALTER COLUMN unit_price TYPE numeric(12,4),
  ADD COLUMN created_at timestamptz NOT NULL DEFAULT now();
ALTER TABLE sales."tblCreditMemo" ALTER COLUMN memo_amount TYPE numeric(14,2);
ALTER TABLE inbound.customs_entry ALTER COLUMN duty_amount TYPE numeric(14,2), ALTER COLUMN mpf_amount TYPE numeric(14,2);
ALTER TABLE inbound.usda_inspection
  ALTER COLUMN result_code TYPE text,
  ADD COLUMN created_at timestamptz NOT NULL DEFAULT now();
COMMENT ON COLUMN sales.price_list_item.created_at   IS 'When the row was inserted. Rows older than this column carry 24 October 2026, the date it was added.';
COMMENT ON COLUMN inbound.usda_inspection.created_at IS 'When the row was inserted. Rows older than this column carry 24 October 2026, the date it was added.';

-- KY-02: serial integer keys become bigint identity. Sequence name, position and grants are kept.
SELECT last_value AS seq_last, is_called AS seq_called FROM sales.claim_photo_claim_photo_id_seq \gset
ALTER TABLE sales.claim_photo ALTER COLUMN claim_photo_id DROP DEFAULT;
DROP SEQUENCE sales.claim_photo_claim_photo_id_seq;
ALTER TABLE sales.claim_photo ALTER COLUMN claim_photo_id TYPE bigint;
ALTER TABLE sales.claim_photo ALTER COLUMN claim_photo_id ADD GENERATED BY DEFAULT AS IDENTITY (SEQUENCE NAME sales.claim_photo_claim_photo_id_seq);
SELECT setval('sales.claim_photo_claim_photo_id_seq', :seq_last, :'seq_called');
GRANT USAGE ON SEQUENCE sales.claim_photo_claim_photo_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.claim_photo_claim_photo_id_seq TO etl_rw;

SELECT last_value AS seq_last, is_called AS seq_called FROM coldchain.probe_check_probe_check_id_seq \gset
ALTER TABLE coldchain.probe_check ALTER COLUMN probe_check_id DROP DEFAULT;
DROP SEQUENCE coldchain.probe_check_probe_check_id_seq;
ALTER TABLE coldchain.probe_check ALTER COLUMN probe_check_id TYPE bigint;
ALTER TABLE coldchain.probe_check ALTER COLUMN probe_check_id ADD GENERATED BY DEFAULT AS IDENTITY (SEQUENCE NAME coldchain.probe_check_probe_check_id_seq);
SELECT setval('coldchain.probe_check_probe_check_id_seq', :seq_last, :'seq_called');
GRANT USAGE ON SEQUENCE coldchain.probe_check_probe_check_id_seq TO app_rw;

ANALYZE procure.purchase_order;
ANALYZE procure.purchase_order_line;
ANALYZE sales.price_list_item;
ANALYZE inbound.customs_entry;

CREATE TEMP TABLE after_change ON COMMIT DROP AS
SELECT 'procure.purchase_order' AS table_name, count(*) AS n, NULL::numeric AS amount FROM procure.purchase_order
UNION ALL SELECT 'procure.purchase_order_line' AS table_name, count(*) AS n, sum(unit_cost::numeric) AS amount FROM procure.purchase_order_line
UNION ALL SELECT 'sales.price_list_item' AS table_name, count(*) AS n, sum(unit_price::numeric) AS amount FROM sales.price_list_item
UNION ALL SELECT 'sales."tblCreditMemo"' AS table_name, count(*) AS n, sum(memo_amount::numeric) AS amount FROM sales."tblCreditMemo"
UNION ALL SELECT 'inbound.customs_entry' AS table_name, count(*) AS n, sum(duty_amount::numeric + mpf_amount::numeric) AS amount FROM inbound.customs_entry
UNION ALL SELECT 'inbound.usda_inspection' AS table_name, count(*) AS n, NULL::numeric AS amount FROM inbound.usda_inspection
UNION ALL SELECT 'sales.claim_photo' AS table_name, count(*) AS n, NULL::numeric AS amount FROM sales.claim_photo
UNION ALL SELECT 'coldchain.probe_check' AS table_name, count(*) AS n, NULL::numeric AS amount FROM coldchain.probe_check;
SELECT table_name, b.n AS rows_before, a.n AS rows_after, b.amount AS amount_before, a.amount AS amount_after
  FROM before_change b JOIN after_change a USING (table_name) ORDER BY 1;
DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM before_change b JOIN after_change a USING (table_name) WHERE a.n <> b.n OR a.amount IS DISTINCT FROM b.amount) THEN
    RAISE EXCEPTION 'A row count or an amount changed. See the table above.';
  END IF;
END $$;

COMMIT;
```

## scripts/16\_OUT\_invoice.sql

[Open the file](output/scripts/16_OUT_invoice.sql) · SQL code, 4 KB

```
-- ============================================================================
-- 16_OUT_invoice.sql
-- ============================================================================
-- Purpose      : Store invoice amounts as exact decimals and invoice times as
--                instants, and declare the dollar conversion function
--                truthfully.
-- Objects      : sales.invoice, ref.fn_to_usd, sales.v_invoice_margin,
--                portal.v_invoice
-- Rules        : DT-01, DT-02, AU-01, PR-03
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15.
-- Expected time: about 6 minutes: rewrite 3.1 GB at 0.85 = 3.7; indexes 1.2 GB
--                at 1.5 = 0.8; totals before and after 2 x 0.5
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/16_OUT_invoice_backout.sql
-- Note         : The two times in this table were written on different clocks.
--                created_at is stamped by the application in Eastern time.
--                posted_at is stamped by J-05 as etl_loader, whose sessions
--                run in UTC (in the UAT copy every one falls at 23:30
--                Eastern). Each is converted from its own clock. invoice_line
--                is not touched: see the register.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 16_OUT_invoice.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

SELECT set_config('chg.rows',    count(*)::text, true) AS invoices_before,
       set_config('chg.total',   sum(total_amount::numeric)::text, true) AS total_before,
       set_config('chg.freight', sum(freight_amount::numeric)::text, true) AS freight_before
  FROM sales.invoice;

DROP VIEW portal.v_invoice;
DROP VIEW sales.v_invoice_margin;
DROP FUNCTION ref.fn_to_usd(double precision, text, date);

ALTER TABLE sales.invoice
  ALTER COLUMN total_amount   TYPE numeric(14,2),
  ALTER COLUMN freight_amount TYPE numeric(14,2),
  ALTER COLUMN freight_amount SET DEFAULT 0,
  ALTER COLUMN posted_at      TYPE timestamptz USING posted_at AT TIME ZONE 'UTC',
  ALTER COLUMN created_at     DROP DEFAULT,
  ALTER COLUMN created_at     TYPE timestamptz USING created_at AT TIME ZONE 'America/New_York',
  ALTER COLUMN created_at     SET DEFAULT now();
ANALYZE sales.invoice;

-- PR-03: the function reads ref.fx_rate, so it is STABLE. It now works in exact decimals.
CREATE FUNCTION ref.fn_to_usd(p_amount numeric, p_currency text, p_date date) RETURNS numeric
    LANGUAGE sql STABLE
    AS $$
  SELECT CASE WHEN p_currency = 'USD' THEN p_amount
              ELSE p_amount * (SELECT r.rate_to_usd::numeric FROM ref.fx_rate r WHERE r.currency_code = p_currency AND r.rate_date <= p_date ORDER BY r.rate_date DESC LIMIT 1) END
$$;

CREATE VIEW sales.v_invoice_margin AS
 SELECT i.invoice_id, i.invoice_no, i.customer_id, i.invoice_date, i.currency_code,
        sum(l.line_amount) AS net_amount,
        sum(l.discount_amount) AS discount_amount,
        i.freight_amount, i.total_amount,
        ref.fn_to_usd(i.total_amount, i.currency_code::text, i.invoice_date) AS total_usd
   FROM sales.invoice i
   JOIN sales.invoice_line l USING (invoice_id)
  GROUP BY i.invoice_id;
GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE sales.v_invoice_margin TO app_rw;
GRANT SELECT, INSERT, UPDATE ON TABLE sales.v_invoice_margin TO etl_rw;
GRANT SELECT ON TABLE sales.v_invoice_margin TO bi_ro;

CREATE VIEW portal.v_invoice AS
 SELECT i.invoice_id, i.invoice_no, i.customer_id, o.customer_po, i.invoice_date, i.currency_code, i.total_amount, i.invoice_status
   FROM sales.invoice i
   JOIN sales.sales_order o USING (sales_order_id);
GRANT SELECT ON TABLE portal.v_invoice TO portal_ro;

DO $$
DECLARE n bigint; t numeric; f numeric;
BEGIN
  SELECT count(*), sum(total_amount), sum(freight_amount) INTO n, t, f FROM sales.invoice;
  RAISE NOTICE 'invoices after: %, total %, freight %', n, t, f;
  IF n <> current_setting('chg.rows')::bigint OR t IS DISTINCT FROM nullif(current_setting('chg.total'), '')::numeric OR f IS DISTINCT FROM nullif(current_setting('chg.freight'), '')::numeric THEN
    RAISE EXCEPTION 'The invoice count or an invoice total changed';
  END IF;
END $$;

COMMIT;
```

## scripts/17\_OUT\_sales\_order.sql

[Open the file](output/scripts/17_OUT_sales_order.sql) · SQL code, 2 KB

```
-- ============================================================================
-- 17_OUT_sales_order.sql
-- ============================================================================
-- Purpose      : Store the order time as an instant.
-- Objects      : sales.sales_order, portal.v_order_status
-- Rules        : DT-01
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15.
-- Expected time: about 4 minutes: rewrite 2.4 GB at 0.85 = 2.8; indexes 0.7 GB
--                at 1.5 = 0.5; counts before and after 2 x 0.35
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/17_OUT_sales_order_backout.sql
-- Note         : ordered_at was stamped in Eastern time. Where it shows the
--                same moment as created_at, created_at is used, which settles
--                the hour that repeats in autumn.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 17_OUT_sales_order.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

SELECT set_config('chg.rows', count(*)::text, true) AS orders_before,
       set_config('chg.clock', coalesce(sum(extract(epoch FROM ordered_at)), 0)::text, true) AS clock_sum_before
  FROM sales.sales_order;

DROP VIEW portal.v_order_status;
ALTER TABLE sales.sales_order
  ALTER COLUMN ordered_at DROP DEFAULT,
  ALTER COLUMN ordered_at TYPE timestamptz USING
    CASE WHEN created_at AT TIME ZONE 'America/New_York' = ordered_at THEN created_at
         ELSE ordered_at AT TIME ZONE 'America/New_York' END,
  ALTER COLUMN ordered_at SET DEFAULT now();
ANALYZE sales.sales_order;
CREATE VIEW portal.v_order_status AS
 SELECT sales_order_id, order_no, customer_id, customer_po, order_status, ship_on, ordered_at
   FROM sales.sales_order o;
GRANT SELECT ON TABLE portal.v_order_status TO portal_ro;

DO $$
DECLARE n bigint; c numeric;
BEGIN
  SELECT count(*), coalesce(sum(extract(epoch FROM ordered_at AT TIME ZONE 'America/New_York')), 0) INTO n, c FROM sales.sales_order;
  RAISE NOTICE 'orders after: %, clock sum %', n, c;
  IF n <> current_setting('chg.rows')::bigint OR c <> current_setting('chg.clock')::numeric THEN
    RAISE EXCEPTION 'The order count or an order time changed';
  END IF;
END $$;

COMMIT;
```

## scripts/18\_OUT\_portal\_row\_security.sql

[Open the file](output/scripts/18_OUT_portal_row_security.sql) · SQL code, 4 KB

```
-- ============================================================================
-- 18_OUT_portal_row_security.sql
-- ============================================================================
-- Purpose      : Make the database itself confine each portal customer to its
--                own orders and invoices. Today only the portal program does
--                so.
-- Objects      : sales.invoice, portal.v_invoice, portal.v_order_status
-- Rules        : SC-04
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15.
-- Expected time: under 1 minute; catalog changes only
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/18_OUT_portal_row_security_backout.sql
-- Note         : Row security was switched on for sales_order but did nothing,
--                because the portal views ran with the rights of their owner.
--                It was written for invoice but never switched on. The views
--                now run with the rights of the portal login. portal_ro
--                receives SELECT on the columns the views show and no others,
--                and has no right to use the sales schema directly. Staff,
--                Tableau and the nightly jobs get a policy that lets them see
--                every row, as now; without it J-05 would find no invoices to
--                post.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 18_OUT_portal_row_security.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

CREATE POLICY pol_invoice_internal ON sales.invoice TO app_rw, bi_ro, etl_rw USING (true) WITH CHECK (true);
ALTER TABLE sales.invoice ENABLE ROW LEVEL SECURITY;

GRANT SELECT (invoice_id, invoice_no, customer_id, sales_order_id, invoice_date, currency_code, total_amount, invoice_status) ON sales.invoice TO portal_ro;
GRANT SELECT (sales_order_id, order_no, customer_id, customer_po, order_status, ship_on, ordered_at) ON sales.sales_order TO portal_ro;

ALTER VIEW portal.v_invoice      SET (security_invoker = true);
ALTER VIEW portal.v_order_status SET (security_invoker = true);

-- Try it as the portal for the customer with the most recent invoice, without the filter the portal adds.
SELECT customer_id AS try_customer FROM sales.invoice ORDER BY invoice_id DESC LIMIT 1 \gset
SELECT set_config('app.customer_id', :'try_customer', true) AS trying_customer;
RESET ROLE;
SET LOCAL ROLE portal_svc;
DO $$
DECLARE other bigint; own bigint;
BEGIN
  SELECT count(*) FILTER (WHERE customer_id <> current_setting('app.customer_id')::bigint), count(*) FILTER (WHERE customer_id = current_setting('app.customer_id')::bigint)
    INTO other, own FROM portal.v_invoice;
  IF other > 0 OR own = 0 THEN RAISE EXCEPTION 'portal.v_invoice shows % rows of other customers and % of its own', other, own; END IF;
  RAISE NOTICE 'portal.v_invoice: % own rows, none of other customers', own;
  SELECT count(*) FILTER (WHERE customer_id <> current_setting('app.customer_id')::bigint), count(*) INTO other, own FROM portal.v_order_status;
  IF other > 0 OR own = 0 THEN RAISE EXCEPTION 'portal.v_order_status shows % rows of other customers of % in all', other, own; END IF;
  RAISE NOTICE 'portal.v_order_status: % own rows, none of other customers', own;
END $$;
-- Try it as the ledger job.
RESET ROLE;
SET LOCAL ROLE etl_loader;
DO $$ BEGIN
  IF NOT EXISTS (SELECT 1 FROM sales.invoice) THEN RAISE EXCEPTION 'etl_loader sees no invoices: J-05 would post nothing'; END IF;
END $$;
RESET ROLE;

COMMIT;
```

## scripts/19\_OUT\_order\_line.sql

[Open the file](output/scripts/19_OUT_order_line.sql) · SQL code, 3 KB

```
-- ============================================================================
-- 19_OUT_order_line.sql
-- ============================================================================
-- Purpose      : Store order prices and extended amounts as exact decimals.
-- Objects      : sales.order_line, sales."vwOpenOrders"
-- Rules        : DT-02
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15. DO NOT START IT AFTER 23:25. It can be left out
--                without harm to the others: DT-02 for this table then stays
--                open until 27 February 2027.
-- Expected time: about 40 minutes: rewrite 24.5 GB at 0.85 = 28.8; indexes 5.0
--                GB at 1.5 = 3.3; totals before and after 2 x 3.5. Needs 29.5
--                GB of disk while it runs.
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/19_OUT_order_line_backout.sql
-- Note         : PostgreSQL will not change the type of a column that a
--                generated column uses, so extended_amount is dropped and
--                added again in the same rewrite and becomes the last column.
--                It is now rounded to the cent on each line, as DT-02 asks.
--                The open orders report adds quantity times price before
--                rounding, so its figures stay what they were and match what
--                will be billed.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 19_OUT_order_line.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

SELECT set_config('chg.rows',  count(*)::text, true) AS lines_before,
       set_config('chg.price', coalesce(sum(unit_price::numeric), 0)::text, true) AS price_sum_before
  FROM sales.order_line;

DROP VIEW sales."vwOpenOrders";
ALTER TABLE sales.order_line
  DROP COLUMN extended_amount,
  ALTER COLUMN unit_price TYPE numeric(12,4),
  ADD COLUMN extended_amount numeric(14,2) GENERATED ALWAYS AS (quantity * unit_price) STORED;
ANALYZE sales.order_line;
CREATE VIEW sales."vwOpenOrders" AS
 SELECT o.sales_order_id, o.order_no, o.customer_id, o.ship_on, count(*) AS lines,
        round(sum(ol.quantity * ol.unit_price), 2) AS open_amount
   FROM sales.sales_order o
   JOIN sales.order_line ol USING (sales_order_id)
  WHERE o.order_status = ANY (ARRAY['NEW'::text, 'PICK'::text]) AND ol.line_status <> 'CX'::text
  GROUP BY o.sales_order_id;
GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE sales."vwOpenOrders" TO app_rw;
GRANT SELECT, INSERT, UPDATE ON TABLE sales."vwOpenOrders" TO etl_rw;
GRANT SELECT ON TABLE sales."vwOpenOrders" TO bi_ro;

DO $$
DECLARE n bigint; p numeric; w bigint;
BEGIN
  SELECT count(*), coalesce(sum(unit_price), 0), count(*) FILTER (WHERE extended_amount IS NULL) INTO n, p, w FROM sales.order_line;
  RAISE NOTICE 'order lines after: %, price sum %', n, p;
  IF n <> current_setting('chg.rows')::bigint OR p <> current_setting('chg.price')::numeric OR w > 0 THEN
    RAISE EXCEPTION 'The order line count or a price changed';
  END IF;
END $$;

COMMIT;
```

## scripts/20\_OUT\_utc\_columns.sql

[Open the file](output/scripts/20_OUT_utc_columns.sql) · SQL code, 4 KB

```
-- ============================================================================
-- 20_OUT_utc_columns.sql
-- ============================================================================
-- Purpose      : Store four times that are already in UTC as instants, and
--                give the job table a bigint identity key.
-- Objects      : coldchain.logger_message, coldchain.v_silent_logger,
--                etl.edi_message, etl.job_run
-- Rules        : DT-01, KY-02
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15.
-- Expected time: about 3 minutes: PostgreSQL converts timestamp to timestamptz
--                without rewriting the table when the session runs in UTC, so
--                only the index on received_at is rebuilt (4.1 GB at 1.5 GB a
--                minute). A rewrite of logger_message would need 85 GB of disk
--                and 94 minutes.
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/20_OUT_utc_columns_backout.sql
-- Note         : The line SET LOCAL TimeZone must stay: it makes the
--                conversion correct as well as quick. received_at in
--                logger_message was stamped in UTC by its default; the other
--                three were stamped in UTC because etl_loader works in UTC.
--                The silent logger view compared received_at with UTC wall
--                time; it now compares instants. No row is changed or removed,
--                so the first and last times are compared instead of counts.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 20_OUT_utc_columns.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;
SET LOCAL TimeZone = 'UTC';

SELECT set_config('chg.first', min(received_at)::text, true) AS first_message_before, set_config('chg.last', max(received_at)::text, true) AS last_message_before FROM coldchain.logger_message;
SELECT set_config('chg.jobs', count(*)::text, true) AS job_runs_before FROM etl.job_run;

DROP VIEW coldchain.v_silent_logger;
ALTER TABLE coldchain.logger_message
  ALTER COLUMN received_at DROP DEFAULT,
  ALTER COLUMN received_at TYPE timestamptz,
  ALTER COLUMN received_at SET DEFAULT now();
CREATE VIEW coldchain.v_silent_logger AS
 SELECT g.logger_id, g.serial_no, g.site_code, max(m.received_at) AS last_message_at
   FROM coldchain.logger g
   LEFT JOIN coldchain.logger_message m USING (logger_id)
  GROUP BY g.logger_id
 HAVING max(m.received_at) IS NULL OR max(m.received_at) < (now() - interval '2 hours');
GRANT SELECT ON TABLE coldchain.v_silent_logger TO bi_ro;
GRANT SELECT ON TABLE coldchain.v_silent_logger TO app_rw;
GRANT SELECT ON TABLE coldchain.v_silent_logger TO coldchain_rw;

ALTER TABLE etl.edi_message
  ALTER COLUMN received_at DROP DEFAULT,
  ALTER COLUMN received_at TYPE timestamptz,
  ALTER COLUMN received_at SET DEFAULT now();

ALTER TABLE etl.job_run
  ALTER COLUMN started_at DROP DEFAULT,
  ALTER COLUMN started_at TYPE timestamptz,
  ALTER COLUMN started_at SET DEFAULT now(),
  ALTER COLUMN finished_at TYPE timestamptz;
SELECT last_value AS seq_last, is_called AS seq_called FROM etl.job_run_job_run_id_seq \gset
ALTER TABLE etl.job_run ALTER COLUMN job_run_id DROP DEFAULT;
DROP SEQUENCE etl.job_run_job_run_id_seq;
ALTER TABLE etl.job_run ALTER COLUMN job_run_id TYPE bigint;
ALTER TABLE etl.job_run ALTER COLUMN job_run_id ADD GENERATED BY DEFAULT AS IDENTITY (SEQUENCE NAME etl.job_run_job_run_id_seq);
SELECT setval('etl.job_run_job_run_id_seq', :seq_last, :'seq_called');
GRANT USAGE ON SEQUENCE etl.job_run_job_run_id_seq TO etl_rw;

DO $$
DECLARE a timestamptz; b timestamptz; j bigint;
BEGIN
  SELECT min(received_at), max(received_at) INTO a, b FROM coldchain.logger_message;
  SELECT count(*) INTO j FROM etl.job_run;
  RAISE NOTICE 'first and last logger message after: % and %; job runs %', a, b, j;
  IF (a AT TIME ZONE 'UTC') IS DISTINCT FROM nullif(current_setting('chg.first'), '')::timestamp OR (b AT TIME ZONE 'UTC') IS DISTINCT FROM nullif(current_setting('chg.last'), '')::timestamp THEN
    RAISE EXCEPTION 'A logger message time changed';
  END IF;
  IF j <> current_setting('chg.jobs')::bigint THEN RAISE EXCEPTION 'The number of job runs changed'; END IF;
END $$;

COMMIT;
```

## scripts/21\_OUT\_outbox\_jsonb.sql

[Open the file](output/scripts/21_OUT_outbox_jsonb.sql) · SQL code, 2 KB

```
-- ============================================================================
-- 21_OUT_outbox_jsonb.sql
-- ============================================================================
-- Purpose      : Store the body of customer e-mails as jsonb.
-- Objects      : notify.outbox, sales.fn_claim_notify
-- Rules        : DT-04
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15.
-- Expected time: about 5 minutes: rewrite 2.9 GB at 0.85 = 3.4; indexes 0.3 GB
--                at 1.5 = 0.2; counts before and after 2 x 0.4
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/21_OUT_outbox_jsonb_backout.sql
-- Note         : J-08 reads the same keys and values. The order of the keys
--                and the spacing in the text may differ. etl.edi_message stays
--                json on purpose: its signed digest is worked out over the
--                exact text, which jsonb does not keep. In the UAT copy all 60
--                messages would fail the digest check.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 21_OUT_outbox_jsonb.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

SELECT set_config('chg.rows', count(*)::text, true) AS mails_before, set_config('chg.unsent', count(*) FILTER (WHERE sent_at IS NULL)::text, true) AS unsent_before FROM notify.outbox;

ALTER TABLE notify.outbox ALTER COLUMN body TYPE jsonb;
ANALYZE notify.outbox;
CREATE OR REPLACE FUNCTION sales.fn_claim_notify() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  INSERT INTO notify.outbox (template_code, customer_id, body)
  VALUES ('CLAIM_UPDATE', NEW.customer_id, jsonb_build_object('claim_no', NEW.claim_no, 'status', NEW.claim_status));
  RETURN NULL;
END $$;

DO $$
DECLARE n bigint; u bigint;
BEGIN
  SELECT count(*), count(*) FILTER (WHERE sent_at IS NULL) INTO n, u FROM notify.outbox;
  RAISE NOTICE 'mails after: %, unsent %', n, u;
  IF n <> current_setting('chg.rows')::bigint OR u <> current_setting('chg.unsent')::bigint THEN RAISE EXCEPTION 'The number of mails changed'; END IF;
END $$;

COMMIT;
```

## scripts/22\_OUT\_standing\_allocation.sql

[Open the file](output/scripts/22_OUT_standing_allocation.sql) · SQL code, 3 KB

```
-- ============================================================================
-- 22_OUT_standing_allocation.sql
-- ============================================================================
-- Purpose      : Give the table a bigint identity key and store allocated_at
--                as an instant, in one rewrite.
-- Objects      : sales.standing_allocation
-- Rules        : KY-02, DT-01
-- Run          : Saturday 24 October 2026, in the outage, between 22:15 and
--                00:15. Last of the long scripts. DO NOT START IT AFTER 23:50.
--                If it is left out, the other scripts still hold together;
--                scripts 23 and 27 then stop and name its two items, and they
--                move to 27 February 2027.
-- Expected time: about 20 minutes: rewrite 9.8 GB at 0.85 = 11.5; indexes 7.8
--                GB at 1.5 = 5.2; counts before and after 2 x 1.4. Needs 17.6
--                GB of disk while it runs.
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : backout/22_OUT_standing_allocation_backout.sql
-- Note         : The key is only 5.5 per cent used, so nothing breaks if this
--                waits.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 22_OUT_standing_allocation.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

SELECT set_config('chg.rows', count(*)::text, true) AS allocations_before,
       set_config('chg.clock', coalesce(sum(extract(epoch FROM allocated_at)), 0)::text, true) AS clock_sum_before
  FROM sales.standing_allocation;
SELECT last_value AS seq_last, is_called AS seq_called FROM sales.standing_allocation_standing_allocation_id_seq \gset

ALTER TABLE sales.standing_allocation ALTER COLUMN standing_allocation_id DROP DEFAULT;
DROP SEQUENCE sales.standing_allocation_standing_allocation_id_seq;
ALTER TABLE sales.standing_allocation
  ALTER COLUMN standing_allocation_id TYPE bigint,
  ALTER COLUMN allocated_at DROP DEFAULT,
  ALTER COLUMN allocated_at TYPE timestamptz USING
    CASE WHEN created_at AT TIME ZONE 'America/New_York' = allocated_at THEN created_at
         ELSE allocated_at AT TIME ZONE 'America/New_York' END,
  ALTER COLUMN allocated_at SET DEFAULT now();
ALTER TABLE sales.standing_allocation ALTER COLUMN standing_allocation_id ADD GENERATED BY DEFAULT AS IDENTITY (SEQUENCE NAME sales.standing_allocation_standing_allocation_id_seq);
SELECT setval('sales.standing_allocation_standing_allocation_id_seq', :seq_last, :'seq_called') AS next_number_follows;
GRANT USAGE ON SEQUENCE sales.standing_allocation_standing_allocation_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.standing_allocation_standing_allocation_id_seq TO etl_rw;
ANALYZE sales.standing_allocation;

DO $$
DECLARE n bigint; c numeric;
BEGIN
  SELECT count(*), coalesce(sum(extract(epoch FROM allocated_at AT TIME ZONE 'America/New_York')), 0) INTO n, c FROM sales.standing_allocation;
  RAISE NOTICE 'allocations after: %, clock sum %', n, c;
  IF n <> current_setting('chg.rows')::bigint OR c <> current_setting('chg.clock')::numeric THEN RAISE EXCEPTION 'The allocation count or a time changed'; END IF;
END $$;

COMMIT;
```

## scripts/23\_OUT\_acceptance\_check.sql

[Open the file](output/scripts/23_OUT_acceptance_check.sql) · SQL code, 14 KB

```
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

… (the rest is in the original file)
```

## scripts/24\_POST\_vacuum.sql

[Open the file](output/scripts/24_POST_vacuum.sql) · SQL code, 1 KB

```
-- ============================================================================
-- 24_POST_vacuum.sql
-- ============================================================================
-- Purpose      : Tidy the tables rewritten in the outage, so that index-only
--                reads are as quick as before. Waiting for autovacuum could
--                take days.
-- Objects      : sales.order_line, sales.standing_allocation,
--                inbound.scan_event, sales.invoice, sales.sales_order,
--                notify.outbox, sales.claim, inbound.shipment
-- Rules        : None
-- Run          : Monday 26 October 2026, after 21:00, applications up.
-- Expected time: about 10 minutes: reads 52 GB at 7 GB a minute, and writes a
--                little
-- Locks        : SHARE UPDATE EXCLUSIVE. Reads and writes go on.
-- Back out     : Nothing to back out.
-- Note         : VACUUM cannot run in a transaction (CH-03).
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 24_POST_vacuum.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

SET lock_timeout = '4s';
SET statement_timeout = 0;
SET ROLE stemline_owner;

VACUUM (ANALYZE) sales.order_line;
VACUUM (ANALYZE) sales.standing_allocation;
VACUUM (ANALYZE) inbound.scan_event;
VACUUM (ANALYZE) sales.invoice;
VACUUM (ANALYZE) sales.sales_order;
VACUUM (ANALYZE) notify.outbox;
VACUUM (ANALYZE) sales.claim;
VACUUM (ANALYZE) inbound.shipment;

RESET ROLE;
RESET lock_timeout;
```

## scripts/25\_POST\_daily\_sales\_owner.sql

[Open the file](output/scripts/25_POST_daily_sales_owner.sql) · SQL code, 2 KB

```
-- ============================================================================
-- 25_POST_daily_sales_owner.sql
-- ============================================================================
-- Purpose      : Move the daily sales summary from a personal login to
--                stemline_owner, and give job J-06 a function to refresh it
--                with.
-- Objects      : sales.mv_daily_sales, new function
--                sales.fn_refresh_daily_sales
-- Rules        : SC-02, PR-01
-- Run          : Wednesday 4 November 2026, after 21:00, applications up. Only
--                when Jacob Richards is back (2 November) and ready to change
--                J-06 the same evening.
-- Expected time: under 1 minute
-- Locks        : ACCESS EXCLUSIVE on sales.mv_daily_sales for milliseconds.
-- Back out     : backout/25_POST_daily_sales_owner_backout.sql
-- Note         : PostgreSQL 16 lets only the owner refresh a materialized
--                view. From this script on, J-06 must run SELECT
--                sales.fn_refresh_daily_sales(); in place of the REFRESH
--                statement, before its next run at 05:10. J-06 can keep its
--                login.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 25_POST_daily_sales_owner.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;

ALTER MATERIALIZED VIEW sales.mv_daily_sales OWNER TO stemline_owner;

SET LOCAL ROLE stemline_owner;
CREATE FUNCTION sales.fn_refresh_daily_sales() RETURNS void
    LANGUAGE plpgsql SECURITY DEFINER
    SET search_path TO pg_catalog, pg_temp
    AS $$
BEGIN
  REFRESH MATERIALIZED VIEW CONCURRENTLY sales.mv_daily_sales;
END $$;
COMMENT ON FUNCTION sales.fn_refresh_daily_sales() IS 'Refreshes sales.mv_daily_sales for job J-06.';
REVOKE ALL ON FUNCTION sales.fn_refresh_daily_sales() FROM PUBLIC;
GRANT EXECUTE ON FUNCTION sales.fn_refresh_daily_sales() TO app_rw;
GRANT EXECUTE ON FUNCTION sales.fn_refresh_daily_sales() TO etl_rw;
RESET ROLE;

DO $$ BEGIN
  IF NOT has_function_privilege('jrichards', 'sales.fn_refresh_daily_sales()', 'EXECUTE') THEN RAISE EXCEPTION 'J-06 (jrichards) cannot run the refresh function'; END IF;
  IF NOT has_table_privilege('bi_tableau', 'sales.mv_daily_sales', 'SELECT') THEN RAISE EXCEPTION 'Tableau lost sales.mv_daily_sales'; END IF;
END $$;

COMMIT;
```

## scripts/26\_POST\_yes\_no\_flags.sql

[Open the file](output/scripts/26_POST_yes_no_flags.sql) · SQL code, 4 KB

```
-- ============================================================================
-- 26_POST_yes_no_flags.sql
-- ============================================================================
-- Purpose      : Store two yes/no flags as true and false, never empty.
-- Objects      : sales.customer.on_credit_hold, ref.grower.is_active,
--                sales.fn_can_ship
-- Rules        : DT-05
-- Run          : Thursday 5 November 2026, after 21:00, applications up. Only
--                with the release of the Stemline application that reads and
--                writes these two columns as true/false (Patrick Ford).
-- Expected time: under 1 minute; 5,639 and 641 rows
-- Locks        : ACCESS EXCLUSIVE on sales.customer and ref.grower for well
--                under a second.
-- Back out     : backout/26_POST_yes_no_flags_backout.sql
-- Note         : Credit hold: Y and y become true. An empty flag becomes
--                false, because today it does not stop an order. A small y
--                does not stop an order today either, and after this script it
--                will: six customers in production. Finance confirms or clears
--                them in the application by 30 October (memorandum, decision
--                2). Grower: empty becomes active, the column default; the
--                growers concerned still have boxes arriving in the UAT copy.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 26_POST_yes_no_flags.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

\echo '--- Accounts whose orders will stop being released from now on'
SELECT account_no, customer_name FROM sales.customer WHERE on_credit_hold = 'y' ORDER BY 1;

SELECT set_config('chg.customers', count(*)::text, true) AS customers_before,
       set_config('chg.hold', count(*) FILTER (WHERE on_credit_hold IN ('Y','y'))::text, true) AS y_before,
       count(*) FILTER (WHERE on_credit_hold = 'y') AS of_which_small_y,
       count(*) FILTER (WHERE on_credit_hold IS NULL) AS empty_before
  FROM sales.customer;
SELECT set_config('chg.growers', count(*)::text, true) AS growers_before,
       set_config('chg.inactive', count(*) FILTER (WHERE is_active IN ('N','n'))::text, true) AS n_before,
       count(*) FILTER (WHERE is_active IS NULL) AS empty_before
  FROM ref.grower;

DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM sales.customer WHERE upper(on_credit_hold) NOT IN ('Y','N')) OR EXISTS (SELECT 1 FROM ref.grower WHERE upper(is_active) NOT IN ('Y','N')) THEN
    RAISE EXCEPTION 'A flag holds something other than Y, N or nothing';
  END IF;
END $$;

ALTER TABLE sales.customer
  ALTER COLUMN on_credit_hold TYPE boolean USING coalesce(upper(on_credit_hold) = 'Y', false),
  ALTER COLUMN on_credit_hold SET DEFAULT false,
  ALTER COLUMN on_credit_hold SET NOT NULL;
ALTER TABLE ref.grower
  ALTER COLUMN is_active DROP DEFAULT,
  ALTER COLUMN is_active TYPE boolean USING coalesce(upper(is_active) = 'Y', true),
  ALTER COLUMN is_active SET DEFAULT true,
  ALTER COLUMN is_active SET NOT NULL;
COMMENT ON COLUMN sales.customer.on_credit_hold IS 'True stops the release of orders (sales.fn_can_ship).';

CREATE OR REPLACE FUNCTION sales.fn_can_ship(p_customer_id bigint) RETURNS boolean
    LANGUAGE plpgsql STABLE
    AS $$
DECLARE
  v_hold boolean;
BEGIN
  SELECT c.on_credit_hold INTO v_hold FROM sales.customer c WHERE c.customer_id = p_customer_id;
  RETURN NOT coalesce(v_hold, false);
END $$;

DO $$
DECLARE c bigint; h bigint; g bigint; i bigint;
BEGIN
  SELECT count(*), count(*) FILTER (WHERE on_credit_hold) INTO c, h FROM sales.customer;
  SELECT count(*), count(*) FILTER (WHERE NOT is_active) INTO g, i FROM ref.grower;
  RAISE NOTICE 'customers after: %, on hold %; growers %, not active %', c, h, g, i;
  IF c <> current_setting('chg.customers')::bigint OR h <> current_setting('chg.hold')::bigint
     OR g <> current_setting('chg.growers')::bigint OR i <> current_setting('chg.inactive')::bigint THEN
    RAISE EXCEPTION 'The counts after the change are not those expected';
  END IF;
END $$;

COMMIT;
```

## scripts/27\_POST\_final\_check.sql

[Open the file](output/scripts/27_POST_final_check.sql) · SQL code, 13 KB

```
-- ============================================================================
-- 27_POST_final_check.sql
-- ============================================================================
-- Purpose      : Read-only check after the last change: owner, grants and
--                comments are as the standard and the interface inventory call
--                for, and the only items open against DBS-100 are those the
--                register shows as Waived or Deferred. Its output can be
--                handed to the auditors.
-- Objects      : All
-- Rules        : CH-05
-- Run          : Thursday 5 November 2026, after 21:00, applications up. Run
--                it again on the morning of 9 November.
-- Expected time: under 1 minute; reads the catalog only
-- Locks        : ACCESS SHARE only.
-- Back out     : Nothing to back out.
-- Note         : PR-02 and PR-04 are tested by looking for the faulty pattern
--                in the source. Plural table names (NM-01) and missing foreign
--                keys (KY-04) cannot be found by a program alone; the query
--                tests those the review found.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 27_POST_final_check.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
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

… (the rest is in the original file)
```

## scripts/backout/02\_PRE\_access\_and\_ownership\_backout.sql

[Open the file](output/scripts/backout/02_PRE_access_and_ownership_backout.sql) · SQL code, 1 KB

```
-- ============================================================================
-- 02_PRE_access_and_ownership_backout.sql
-- ============================================================================
-- Purpose      : Give back the direct privileges and the ownership as they
--                were.
-- Objects      : ref.fx_rate, inbound.flight_arrival_tmp, sales.invoice,
--                sales.customer_contact
-- Rules        : SC-01, SC-02, SC-03
-- Run          : Only if script 02 has to be reversed.
-- Expected time: under 1 minute
-- Locks        : As script 02.
-- Back out     : Run 02_PRE_access_and_ownership.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 02_PRE_access_and_ownership_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;

ALTER TABLE inbound.flight_arrival_tmp OWNER TO jrichards;
GRANT ALL ON TABLE inbound.flight_arrival_tmp TO PUBLIC;
GRANT ALL ON TABLE ref.fx_rate TO PUBLIC;
GRANT UPDATE ON TABLE sales.invoice TO jrichards;
GRANT SELECT ON TABLE sales.customer_contact TO cgordon;
REVOKE SELECT ON TABLE sales.customer_contact FROM marketing_ro;
REVOKE marketing_ro FROM cgordon;
-- The empty role marketing_ro is left. Drop it by hand if no other database uses it.
COMMIT;
```

## scripts/backout/03\_PRE\_keys\_and\_comments\_backout.sql

[Open the file](output/scripts/backout/03_PRE_keys_and_comments_backout.sql) · SQL code, 1 KB

```
-- ============================================================================
-- 03_PRE_keys_and_comments_backout.sql
-- ============================================================================
-- Purpose      : Remove the two primary keys and the four comments.
-- Objects      : As script 03.
-- Rules        : KY-01, DC-01
-- Run          : Only if script 03 has to be reversed, for example if a vendor
--                file with repeated keys must be loaded at once.
-- Expected time: under 1 minute
-- Locks        : As script 03.
-- Back out     : Run 03_PRE_keys_and_comments.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 03_PRE_keys_and_comments_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE procure."GrowerForecast" DROP CONSTRAINT "GrowerForecast_pkey";
ALTER TABLE inbound.flight_arrival_tmp DROP CONSTRAINT flight_arrival_tmp_pkey;
ALTER TABLE inbound.flight_arrival_tmp ALTER COLUMN flight_no DROP NOT NULL, ALTER COLUMN flight_date DROP NOT NULL;
COMMENT ON TABLE inbound.flight_arrival_tmp IS NULL;
COMMENT ON TABLE coldchain.probe_check IS NULL;
COMMENT ON TABLE sales.claim_photo IS NULL;
COMMENT ON TABLE sales.price_list_item IS NULL;
COMMIT;
```

## scripts/backout/04\_PRE\_posting\_and\_extract\_functions\_backout.sql

[Open the file](output/scripts/backout/04_PRE_posting_and_extract_functions_backout.sql) · SQL code, 2 KB

```
-- ============================================================================
-- 04_PRE_posting_and_extract_functions_backout.sql
-- ============================================================================
-- Purpose      : Put back the two functions as they were on 9 October.
-- Objects      : sales.fn_post_invoice, util.fn_run_extract
-- Rules        : PR-02, PR-04
-- Run          : Only if script 04 has to be reversed.
-- Expected time: under 1 minute
-- Locks        : None.
-- Back out     : Run 04_PRE_posting_and_extract_functions.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 04_PRE_posting_and_extract_functions_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

CREATE OR REPLACE FUNCTION sales.fn_post_invoice(p_invoice_id bigint) RETURNS void
    LANGUAGE plpgsql
    AS $$
BEGIN
  UPDATE sales.invoice SET invoice_status = 'POSTED', posted_at = now() WHERE invoice_id = p_invoice_id AND invoice_status = 'OPEN';
EXCEPTION WHEN OTHERS THEN
  NULL;
END $$;
CREATE OR REPLACE FUNCTION util.fn_run_extract(p_table text, p_column text, p_from date, p_to date) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_rows bigint;
BEGIN
  -- row count for the extract manifest
  EXECUTE 'SELECT count(*) FROM ' || p_table || ' WHERE ' || p_column || ' >= ''' || p_from || ''' AND ' || p_column || ' < ''' || p_to || '''' INTO v_rows;
  RETURN v_rows;
END $$;
COMMIT;
```

## scripts/backout/05\_PRE\_drop\_indexes\_backout.sql

[Open the file](output/scripts/backout/05_PRE_drop_indexes_backout.sql) · SQL code, 1 KB

```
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
```

## scripts/backout/06\_PRE\_build\_indexes\_backout.sql

[Open the file](output/scripts/backout/06_PRE_build_indexes_backout.sql) · SQL code, 1 KB

```
-- ============================================================================
-- 06_PRE_build_indexes_backout.sql
-- ============================================================================
-- Purpose      : Drop the three indexes.
-- Objects      : As script 06.
-- Rules        : KY-03, IX-01
-- Run          : Only if script 06 has to be reversed. Run the back-out of
--                script 07 first.
-- Expected time: under 1 minute
-- Locks        : Reads and writes go on.
-- Back out     : Run 06_PRE_build_indexes.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 06_PRE_build_indexes_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

SET lock_timeout = '30min';
SET ROLE stemline_owner;
DROP INDEX CONCURRENTLY IF EXISTS sales.uq_invoice_no;
DROP INDEX CONCURRENTLY IF EXISTS sales.ix_claim_evidence_scan;
DROP INDEX CONCURRENTLY IF EXISTS sales.ix_invoice_line_order_line;
RESET ROLE;
RESET lock_timeout;
```

## scripts/backout/07\_PRE\_constraints\_add\_backout.sql

[Open the file](output/scripts/backout/07_PRE_constraints_add_backout.sql) · SQL code, 2 KB

```
-- ============================================================================
-- 07_PRE_constraints_add_backout.sql
-- ============================================================================
-- Purpose      : Put back the former constraints.
-- Objects      : As script 07.
-- Rules        : KY-03, KY-04, KY-05, KY-06
-- Run          : Only if script 07 has to be reversed.
-- Expected time: under 1 minute for the locks; the cascade key is added NOT
--                VALID and then checked, 5 minutes
-- Locks        : As script 07. The final check blocks nobody.
-- Back out     : Run 07_PRE_constraints_add.sql again.
-- Note         : This back-out uses two transactions so that the long check
--                does not hold the blocking lock.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 07_PRE_constraints_add_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE inbound.customs_entry DROP CONSTRAINT fk_customs_entry_shipment;
ALTER TABLE sales.order_line DROP CONSTRAINT ck_order_line_quantity;
ALTER TABLE sales.order_line ADD CONSTRAINT ck_order_line_quantity CHECK (quantity > 0) NOT VALID;
ALTER TABLE sales.invoice_line DROP CONSTRAINT fk_invoice_line_invoice;
ALTER TABLE sales.invoice_line ADD CONSTRAINT fk_invoice_line_invoice
  FOREIGN KEY (invoice_id) REFERENCES sales.invoice (invoice_id) ON DELETE CASCADE NOT VALID;
-- Dropping the constraint drops its index. Script 06 must be run again before script 07.
ALTER TABLE sales.invoice DROP CONSTRAINT uq_invoice_no;
COMMIT;

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL ROLE stemline_owner;
ALTER TABLE sales.invoice_line VALIDATE CONSTRAINT fk_invoice_line_invoice;
COMMIT;
```

## scripts/backout/09\_PRE\_temp\_reading\_partitions\_backout.sql

[Open the file](output/scripts/backout/09_PRE_temp_reading_partitions_backout.sql) · SQL code, 1 KB

```
-- ============================================================================
-- 09_PRE_temp_reading_partitions_backout.sql
-- ============================================================================
-- Purpose      : Drop the seven new partitions, if they are still empty.
-- Objects      : coldchain.temp_reading
-- Rules        : None
-- Run          : Only if script 09 has to be reversed, and before 1 December
--                2026.
-- Expected time: under 1 minute
-- Locks        : As script 09.
-- Back out     : Run 09_PRE_temp_reading_partitions.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 09_PRE_temp_reading_partitions_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

DO $$ BEGIN
  IF EXISTS (SELECT 1 FROM coldchain.temp_reading WHERE reading_at >= '2026-12-01') THEN
    RAISE EXCEPTION 'The new partitions hold readings. They are not dropped.';
  END IF;
END $$;
DROP TABLE coldchain.temp_reading_2026_12;
DROP TABLE coldchain.temp_reading_2027_01;
DROP TABLE coldchain.temp_reading_2027_02;
DROP TABLE coldchain.temp_reading_2027_03;
DROP TABLE coldchain.temp_reading_2027_04;
DROP TABLE coldchain.temp_reading_2027_05;
DROP TABLE coldchain.temp_reading_2027_06;
COMMIT;
```

## scripts/backout/10\_PRE\_temp\_reading\_index\_backout.sql

[Open the file](output/scripts/backout/10_PRE_temp_reading_index_backout.sql) · SQL code, 3 KB

```
-- ============================================================================
-- 10_PRE_temp_reading_index_backout.sql
-- ============================================================================
-- Purpose      : Drop the logger index on every partition, also when the
--                script stopped half-way.
-- Objects      : coldchain.temp_reading
-- Rules        : IX-01
-- Run          : Only if script 10 has to be reversed or stopped half-way.
-- Expected time: under 1 minute
-- Locks        : ACCESS EXCLUSIVE on coldchain.temp_reading for milliseconds.
-- Back out     : Run 10_PRE_temp_reading_index.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 10_PRE_temp_reading_index_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;
DROP INDEX IF EXISTS coldchain.ix_temp_reading_logger;
DROP INDEX IF EXISTS coldchain.temp_reading_2025_07_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2025_08_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2025_09_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2025_10_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2025_11_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2025_12_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_01_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_02_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_03_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_04_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_05_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_06_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_07_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_08_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_09_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_10_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_11_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2026_12_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2027_01_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2027_02_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2027_03_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2027_04_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2027_05_logger_id_idx;
DROP INDEX IF EXISTS coldchain.temp_reading_2027_06_logger_id_idx;
COMMIT;
```

## scripts/backout/11\_OUT\_scan\_event\_bigint\_backout.sql

[Open the file](output/scripts/backout/11_OUT_scan_event_bigint_backout.sql) · SQL code, 7 KB

```
-- ============================================================================
-- 11_OUT_scan_event_bigint_backout.sql
-- ============================================================================
-- Purpose      : Put the scan number back to integer, the scan time back to
--                the plain handheld clock, and the functions and views back as
--                they were.
-- Objects      : As script 11.
-- Rules        : KY-02, KY-04, DT-01, PR-01
-- Run          : Only in the outage, and only while the scan number is below
--                2,147,483,647. Run the back-outs of scripts 13 and 12 first.
-- Expected time: about 21 minutes, as script 11 without the counts
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 11_OUT_scan_event_bigint.sql again.
-- Note         : Back-outs are run in reverse order of the scripts. In the
--                outage, restoring the 22:15 snapshot is quicker than this if
--                several large scripts have run.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 11_OUT_scan_event_bigint_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

DROP VIEW inbound.v_exception_aging;
DROP VIEW inbound.v_receiving_today;
ALTER TABLE coldchain.probe_check DROP CONSTRAINT fk_probe_check_scan;
ALTER TABLE inbound.box_exceptions DROP CONSTRAINT fk_box_exceptions_scan;
ALTER TABLE sales.claim DROP CONSTRAINT fk_claim_scan;
DROP INDEX inbound.ix_scan_event_site_scanned;
SELECT last_value AS seq_last, is_called AS seq_called FROM inbound.scan_event_scan_event_id_seq \gset
ALTER TABLE inbound.scan_event ALTER COLUMN scan_event_id DROP IDENTITY;
DO $$
DECLARE tz text;
BEGIN
  SELECT 'CASE site_code ' || string_agg(format('WHEN %L THEN %L', site_code, time_zone), ' ' ORDER BY site_code) || ' END' INTO tz FROM ref.site;
  EXECUTE format('ALTER TABLE inbound.scan_event ALTER COLUMN scan_event_id TYPE integer, ALTER COLUMN scanned_at TYPE timestamp USING scanned_at AT TIME ZONE %s', tz);
END $$;
CREATE SEQUENCE inbound.scan_event_scan_event_id_seq AS integer OWNED BY inbound.scan_event.scan_event_id;
SELECT setval('inbound.scan_event_scan_event_id_seq', :seq_last, :'seq_called');
ALTER TABLE inbound.scan_event ALTER COLUMN scan_event_id SET DEFAULT nextval('inbound.scan_event_scan_event_id_seq');
GRANT USAGE ON SEQUENCE inbound.scan_event_scan_event_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE inbound.scan_event_scan_event_id_seq TO etl_rw;
COMMENT ON COLUMN inbound.scan_event.scanned_at IS 'Clock on the handheld at the moment of the scan.';
CREATE INDEX ix_scan_event_day ON inbound.scan_event USING btree (((scanned_at)::date), site_code);
ALTER TABLE inbound.box_exceptions ALTER COLUMN scan_event_id TYPE integer;
ALTER TABLE coldchain.probe_check ALTER COLUMN scan_ref TYPE integer;
ALTER TABLE sales.claim ALTER COLUMN evidence_scan_id TYPE integer;
ALTER TABLE inbound.box_exceptions ADD CONSTRAINT fk_box_exceptions_scan FOREIGN KEY (scan_event_id) REFERENCES inbound.scan_event (scan_event_id);
ALTER TABLE sales.claim ADD CONSTRAINT fk_claim_scan FOREIGN KEY (evidence_scan_id) REFERENCES inbound.scan_event (scan_event_id);
DROP FUNCTION inbound.fn_record_scan(text, text, bigint, text, text, timestamp without time zone);
CREATE FUNCTION inbound.fn_record_scan(p_site_code text, p_device_id text, p_device_seq bigint, p_barcode text, p_event_type text, p_scanned_at timestamp without time zone) RETURNS integer
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
DECLARE
  v_box_id bigint;
  v_scan_id integer;
BEGIN
  SELECT box_id INTO STRICT v_box_id FROM inbound.box WHERE box_barcode = p_barcode;
  -- handhelds re-post the whole buffer until they get an ack
  INSERT INTO inbound.scan_event (site_code, device_id, device_seq, box_id, event_type, scanned_at)
  VALUES (p_site_code, p_device_id, p_device_seq, v_box_id, p_event_type, p_scanned_at)
  ON CONFLICT (site_code, device_id, device_seq) DO NOTHING
  RETURNING scan_event_id INTO v_scan_id;
  IF v_scan_id IS NULL THEN
    SELECT scan_event_id INTO v_scan_id FROM inbound.scan_event
     WHERE site_code = p_site_code AND device_id = p_device_id AND device_seq = p_device_seq;
  END IF;
  RETURN v_scan_id;
END $$;
DROP FUNCTION inbound.fn_open_exception(bigint, text, text);
CREATE FUNCTION inbound.fn_open_exception(p_scan_event_id integer, p_reason_code text, p_note text) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_id bigint;
BEGIN
  INSERT INTO inbound.box_exceptions (scan_event_id, reason_code, note) VALUES (p_scan_event_id, p_reason_code, p_note)
  RETURNING box_exception_id INTO v_id;
  RETURN v_id;
END $$;
DROP FUNCTION portal.fn_submit_claim(bigint, bigint, bigint, numeric);
CREATE FUNCTION portal.fn_submit_claim(p_invoice_line_id bigint, p_grower_id bigint, p_evidence_scan_id integer, p_amount numeric) RETURNS text
    LANGUAGE plpgsql SECURITY DEFINER
    AS $$
DECLARE
  v_customer_id bigint := current_setting('app.customer_id')::bigint;
  v_no text;
BEGIN
  PERFORM 1 FROM sales.invoice_line l JOIN sales.invoice i USING (invoice_id) WHERE l.invoice_line_id = p_invoice_line_id AND i.customer_id = v_customer_id;
  IF NOT FOUND THEN RAISE EXCEPTION 'invoice line % is not on this account', p_invoice_line_id; END IF;
  INSERT INTO sales.claim (claim_no, customer_id, invoice_line_id, grower_id, evidence_scan_id, claim_status, claimed_amount)
  VALUES ('CL-' || to_char(now(), 'YYMMDDHH24MISSMS'), v_customer_id, p_invoice_line_id, p_grower_id, p_evidence_scan_id, 'OPEN', p_amount)
  RETURNING claim_no INTO v_no;
  RETURN v_no;
END $$;
CREATE VIEW inbound.v_exception_aging AS
 SELECT e.box_exception_id, e.reason_code, s.site_code, s.box_id, now() - e.created_at AS age
   FROM inbound.box_exceptions e
   JOIN inbound.scan_event s USING (scan_event_id)
  WHERE e.resolved_at IS NULL;
GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE inbound.v_exception_aging TO app_rw;
GRANT SELECT, INSERT, UPDATE ON TABLE inbound.v_exception_aging TO etl_rw;
GRANT SELECT ON TABLE inbound.v_exception_aging TO bi_ro;
CREATE VIEW inbound.v_receiving_today AS
 SELECT site_code, count(*) AS boxes_received
   FROM inbound.scan_event s
  WHERE event_type = 'RECV'::text AND scanned_at::date = CURRENT_DATE
  GROUP BY site_code;
GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE inbound.v_receiving_today TO app_rw;
GRANT SELECT, INSERT, UPDATE ON TABLE inbound.v_receiving_today TO etl_rw;
GRANT SELECT ON TABLE inbound.v_receiving_today TO bi_ro;
ANALYZE inbound.scan_event;
COMMIT;
```

## scripts/backout/12\_OUT\_box\_exception\_rename\_backout.sql

[Open the file](output/scripts/backout/12_OUT_box_exception_rename_backout.sql) · SQL code, 1 KB

```
-- ============================================================================
-- 12_OUT_box_exception_rename_backout.sql
-- ============================================================================
-- Purpose      : Give the table its former name again.
-- Objects      : As script 12.
-- Rules        : NM-01
-- Run          : Only if script 12 has to be reversed.
-- Expected time: under 1 minute
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 12_OUT_box_exception_rename.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 12_OUT_box_exception_rename_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

DROP VIEW inbound.box_exceptions;
ALTER TABLE inbound.box_exception RENAME TO box_exceptions;
COMMENT ON TABLE inbound.box_exceptions IS 'Damaged, short or held boxes found at scan.';
CREATE OR REPLACE FUNCTION inbound.fn_open_exception(p_scan_event_id bigint, p_reason_code text, p_note text) RETURNS bigint
    LANGUAGE plpgsql
    AS $$
DECLARE
  v_id bigint;
BEGIN
  INSERT INTO inbound.box_exceptions (scan_event_id, reason_code, note) VALUES (p_scan_event_id, p_reason_code, p_note)
  RETURNING box_exception_id INTO v_id;
  RETURN v_id;
END $$;
COMMIT;
```

## scripts/backout/13\_OUT\_claim\_grower\_backout.sql

[Open the file](output/scripts/backout/13_OUT_claim_grower_backout.sql) · SQL code, 2 KB

```
-- ============================================================================
-- 13_OUT_claim_grower_backout.sql
-- ============================================================================
-- Purpose      : Give the corrected claims their former grower numbers and
--                take off the foreign key and the trigger.
-- Objects      : As script 13.
-- Rules        : KY-04, DT-01
-- Run          : Only if script 13 has to be reversed.
-- Expected time: under 1 minute
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 13_OUT_claim_grower.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 13_OUT_claim_grower_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE sales.claim DROP CONSTRAINT fk_claim_grower;
DROP TRIGGER trg_claim_resolve_grower ON sales.claim;
DROP FUNCTION sales.fn_claim_resolve_grower();
COMMENT ON COLUMN sales.claim.grower_id IS NULL;
ALTER TABLE sales.claim DISABLE TRIGGER trg_claim_notify;
ALTER TABLE sales.claim DISABLE TRIGGER trg_claim_touch;
UPDATE sales.claim c SET grower_id = r.former_grower_id FROM util.claim_grower_repair r WHERE r.claim_no = c.claim_no;
ALTER TABLE sales.claim ENABLE TRIGGER trg_claim_notify;
ALTER TABLE sales.claim ENABLE TRIGGER trg_claim_touch;
ALTER TABLE sales.claim
  ALTER COLUMN opened_at DROP DEFAULT,
  ALTER COLUMN opened_at TYPE timestamp USING opened_at AT TIME ZONE 'America/New_York',
  ALTER COLUMN opened_at SET DEFAULT now();
DROP TABLE util.claim_grower_repair;
DROP FUNCTION ref.fn_current_grower(bigint);
COMMIT;
```

## scripts/backout/14\_OUT\_shipment\_duplicates\_backout.sql

[Open the file](output/scripts/backout/14_OUT_shipment_duplicates_backout.sql) · SQL code, 2 KB

```
-- ============================================================================
-- 14_OUT_shipment_duplicates_backout.sql
-- ============================================================================
-- Purpose      : Put the removed shipment rows back and move their boxes,
--                customs entries and inspections back to them.
-- Objects      : As script 14.
-- Rules        : KY-03, IX-02, DT-01
-- Run          : Only if script 14 has to be reversed.
-- Expected time: under 1 minute
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 14_OUT_shipment_duplicates.sql again.
-- Note         : PostgreSQL will not alter a table that has foreign key checks
--                waiting in the same transaction, so this back-out uses two.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 14_OUT_shipment_duplicates_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE inbound.shipment DROP CONSTRAINT uq_shipment_awb_flight;
CREATE INDEX ix_shipment_awb ON inbound.shipment USING btree (awb_no);
INSERT INTO inbound.shipment (shipment_id, awb_no, carrier_id, flight_no, flight_date, origin_site, boxes_manifested, arrived_at, loaded_at, created_at)
SELECT shipment_id, awb_no, carrier_id, flight_no, flight_date, origin_site, boxes_manifested, arrived_at, loaded_at, created_at FROM util.shipment_duplicate;
UPDATE inbound.box             b SET shipment_id = d.shipment_id FROM util.shipment_duplicate d WHERE b.box_id = ANY (d.moved_box_ids);
UPDATE inbound.customs_entry   c SET shipment_id = d.shipment_id FROM util.shipment_duplicate d WHERE c.customs_entry_id = ANY (d.moved_customs_ids);
UPDATE inbound.usda_inspection u SET shipment_id = d.shipment_id FROM util.shipment_duplicate d WHERE u.usda_inspection_id = ANY (d.moved_inspection_ids);
COMMIT;

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL ROLE stemline_owner;
ALTER TABLE inbound.shipment
  ALTER COLUMN loaded_at DROP DEFAULT,
  ALTER COLUMN loaded_at TYPE timestamp USING loaded_at AT TIME ZONE 'UTC',
  ALTER COLUMN loaded_at SET DEFAULT now();
COMMENT ON TABLE inbound.shipment IS 'One row per air waybill arrival. A split arrival has one row per flight.';
DROP TABLE util.shipment_duplicate;
COMMIT;
```

## scripts/backout/15\_OUT\_small\_tables\_backout.sql

[Open the file](output/scripts/backout/15_OUT_small_tables_backout.sql) · SQL code, 3 KB

```
-- ============================================================================
-- 15_OUT_small_tables_backout.sql
-- ============================================================================
-- Purpose      : Put back the former types, keys and columns.
-- Objects      : As script 15.
-- Rules        : As script 15.
-- Run          : Only if script 15 has to be reversed.
-- Expected time: about 1 minute
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 15_OUT_small_tables.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 15_OUT_small_tables_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE procure.purchase_order
  ALTER COLUMN created_at DROP DEFAULT,
  ALTER COLUMN created_at TYPE timestamp USING created_at AT TIME ZONE 'America/New_York',
  ALTER COLUMN created_at SET DEFAULT now(),
  ALTER COLUMN incoterm TYPE character(10);
ALTER TABLE procure.purchase_order_line ALTER COLUMN unit_cost TYPE double precision;
ALTER TABLE sales.price_list_item ALTER COLUMN unit_price TYPE real, DROP COLUMN created_at;
ALTER TABLE sales."tblCreditMemo" ALTER COLUMN memo_amount TYPE double precision;
ALTER TABLE inbound.customs_entry ALTER COLUMN duty_amount TYPE money, ALTER COLUMN mpf_amount TYPE money;
ALTER TABLE inbound.usda_inspection ALTER COLUMN result_code TYPE character(8), DROP COLUMN created_at;
SELECT last_value AS seq_last, is_called AS seq_called FROM sales.claim_photo_claim_photo_id_seq \gset
ALTER TABLE sales.claim_photo ALTER COLUMN claim_photo_id DROP IDENTITY;
ALTER TABLE sales.claim_photo ALTER COLUMN claim_photo_id TYPE integer;
CREATE SEQUENCE sales.claim_photo_claim_photo_id_seq AS integer OWNED BY sales.claim_photo.claim_photo_id;
SELECT setval('sales.claim_photo_claim_photo_id_seq', :seq_last, :'seq_called');
ALTER TABLE sales.claim_photo ALTER COLUMN claim_photo_id SET DEFAULT nextval('sales.claim_photo_claim_photo_id_seq');
GRANT USAGE ON SEQUENCE sales.claim_photo_claim_photo_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.claim_photo_claim_photo_id_seq TO etl_rw;
SELECT last_value AS seq_last, is_called AS seq_called FROM coldchain.probe_check_probe_check_id_seq \gset
ALTER TABLE coldchain.probe_check ALTER COLUMN probe_check_id DROP IDENTITY;
ALTER TABLE coldchain.probe_check ALTER COLUMN probe_check_id TYPE integer;
CREATE SEQUENCE coldchain.probe_check_probe_check_id_seq AS integer OWNED BY coldchain.probe_check.probe_check_id;
SELECT setval('coldchain.probe_check_probe_check_id_seq', :seq_last, :'seq_called');
ALTER TABLE coldchain.probe_check ALTER COLUMN probe_check_id SET DEFAULT nextval('coldchain.probe_check_probe_check_id_seq');
GRANT USAGE ON SEQUENCE coldchain.probe_check_probe_check_id_seq TO app_rw;
COMMIT;
```

## scripts/backout/16\_OUT\_invoice\_backout.sql

[Open the file](output/scripts/backout/16_OUT_invoice_backout.sql) · SQL code, 3 KB

```
-- ============================================================================
-- 16_OUT_invoice_backout.sql
-- ============================================================================
-- Purpose      : Put back the former types, the former function and the two
--                views.
-- Objects      : As script 16.
-- Rules        : DT-01, DT-02, AU-01, PR-03
-- Run          : Only in the outage. Run the back-out of script 18 first if 18
--                has been run.
-- Expected time: about 5 minutes
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 16_OUT_invoice.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 16_OUT_invoice_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

DROP VIEW portal.v_invoice;
DROP VIEW sales.v_invoice_margin;
DROP FUNCTION ref.fn_to_usd(numeric, text, date);
ALTER TABLE sales.invoice
  ALTER COLUMN total_amount   TYPE double precision,
  ALTER COLUMN freight_amount TYPE double precision,
  ALTER COLUMN posted_at      TYPE timestamp USING posted_at AT TIME ZONE 'UTC',
  ALTER COLUMN created_at     DROP DEFAULT,
  ALTER COLUMN created_at     TYPE timestamp USING created_at AT TIME ZONE 'America/New_York',
  ALTER COLUMN created_at     SET DEFAULT now();
CREATE FUNCTION ref.fn_to_usd(p_amount double precision, p_currency text, p_date date) RETURNS double precision
    LANGUAGE sql IMMUTABLE
    AS $$
  SELECT CASE WHEN p_currency = 'USD' THEN p_amount
              ELSE p_amount * (SELECT r.rate_to_usd FROM ref.fx_rate r WHERE r.currency_code = p_currency AND r.rate_date <= p_date ORDER BY r.rate_date DESC LIMIT 1) END
$$;
CREATE VIEW sales.v_invoice_margin AS
 SELECT i.invoice_id, i.invoice_no, i.customer_id, i.invoice_date, i.currency_code,
        sum(l.line_amount) AS net_amount,
        sum(l.discount_amount) AS discount_amount,
        i.freight_amount, i.total_amount,
        ref.fn_to_usd(i.total_amount, i.currency_code::text, i.invoice_date) AS total_usd
   FROM sales.invoice i
   JOIN sales.invoice_line l USING (invoice_id)
  GROUP BY i.invoice_id;
GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE sales.v_invoice_margin TO app_rw;
GRANT SELECT, INSERT, UPDATE ON TABLE sales.v_invoice_margin TO etl_rw;
GRANT SELECT ON TABLE sales.v_invoice_margin TO bi_ro;
CREATE VIEW portal.v_invoice AS
 SELECT i.invoice_id, i.invoice_no, i.customer_id, o.customer_po, i.invoice_date, i.currency_code, i.total_amount, i.invoice_status
   FROM sales.invoice i
   JOIN sales.sales_order o USING (sales_order_id);
GRANT SELECT ON TABLE portal.v_invoice TO portal_ro;
ANALYZE sales.invoice;
COMMIT;
```

## scripts/backout/17\_OUT\_sales\_order\_backout.sql

[Open the file](output/scripts/backout/17_OUT_sales_order_backout.sql) · SQL code, 1 KB

```
-- ============================================================================
-- 17_OUT_sales_order_backout.sql
-- ============================================================================
-- Purpose      : Put the order time back to a plain Eastern timestamp.
-- Objects      : As script 17.
-- Rules        : DT-01
-- Run          : Only in the outage. Run the back-out of script 18 first if 18
--                has been run.
-- Expected time: about 4 minutes
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 17_OUT_sales_order.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 17_OUT_sales_order_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

DROP VIEW portal.v_order_status;
ALTER TABLE sales.sales_order
  ALTER COLUMN ordered_at DROP DEFAULT,
  ALTER COLUMN ordered_at TYPE timestamp USING ordered_at AT TIME ZONE 'America/New_York',
  ALTER COLUMN ordered_at SET DEFAULT now();
CREATE VIEW portal.v_order_status AS
 SELECT sales_order_id, order_no, customer_id, customer_po, order_status, ship_on, ordered_at
   FROM sales.sales_order o;
GRANT SELECT ON TABLE portal.v_order_status TO portal_ro;
ANALYZE sales.sales_order;
COMMIT;
```

## scripts/backout/18\_OUT\_portal\_row\_security\_backout.sql

[Open the file](output/scripts/backout/18_OUT_portal_row_security_backout.sql) · SQL code, 2 KB

```
-- ============================================================================
-- 18_OUT_portal_row_security_backout.sql
-- ============================================================================
-- Purpose      : Switch row security off for invoices and let the portal views
--                run with the rights of their owner again. The portal then
--                relies on its own filter, as it does today.
-- Objects      : As script 18.
-- Rules        : SC-04
-- Run          : If the portal cannot show orders or invoices after script 18.
-- Expected time: under 1 minute
-- Locks        : ACCESS EXCLUSIVE on sales.invoice for milliseconds.
-- Back out     : Run 18_OUT_portal_row_security.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 18_OUT_portal_row_security_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER VIEW portal.v_invoice      RESET (security_invoker);
ALTER VIEW portal.v_order_status RESET (security_invoker);
REVOKE SELECT (invoice_id, invoice_no, customer_id, sales_order_id, invoice_date, currency_code, total_amount, invoice_status) ON sales.invoice FROM portal_ro;
REVOKE SELECT (sales_order_id, order_no, customer_id, customer_po, order_status, ship_on, ordered_at) ON sales.sales_order FROM portal_ro;
ALTER TABLE sales.invoice DISABLE ROW LEVEL SECURITY;
DROP POLICY pol_invoice_internal ON sales.invoice;
COMMIT;
```

## scripts/backout/19\_OUT\_order\_line\_backout.sql

[Open the file](output/scripts/backout/19_OUT_order_line_backout.sql) · SQL code, 2 KB

```
-- ============================================================================
-- 19_OUT_order_line_backout.sql
-- ============================================================================
-- Purpose      : Put back the former types and view.
-- Objects      : As script 19.
-- Rules        : DT-02
-- Run          : Only in an outage with 35 minutes to spare.
-- Expected time: about 33 minutes
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 19_OUT_order_line.sql again.
-- Note         : extended_amount comes back as the last column of the table.
--                Before script 19 it stood before created_at.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 19_OUT_order_line_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

DROP VIEW sales."vwOpenOrders";
ALTER TABLE sales.order_line
  DROP COLUMN extended_amount,
  ALTER COLUMN unit_price TYPE double precision,
  ADD COLUMN extended_amount double precision GENERATED ALWAYS AS (((quantity)::double precision * unit_price)) STORED;
CREATE VIEW sales."vwOpenOrders" AS
 SELECT o.sales_order_id, o.order_no, o.customer_id, o.ship_on, count(*) AS lines,
        sum(ol.extended_amount) AS open_amount
   FROM sales.sales_order o
   JOIN sales.order_line ol USING (sales_order_id)
  WHERE o.order_status = ANY (ARRAY['NEW'::text, 'PICK'::text]) AND ol.line_status <> 'CX'::text
  GROUP BY o.sales_order_id;
GRANT SELECT, INSERT, UPDATE, DELETE ON TABLE sales."vwOpenOrders" TO app_rw;
GRANT SELECT, INSERT, UPDATE ON TABLE sales."vwOpenOrders" TO etl_rw;
GRANT SELECT ON TABLE sales."vwOpenOrders" TO bi_ro;
ANALYZE sales.order_line;
COMMIT;
```

## scripts/backout/20\_OUT\_utc\_columns\_backout.sql

[Open the file](output/scripts/backout/20_OUT_utc_columns_backout.sql) · SQL code, 3 KB

```
-- ============================================================================
-- 20_OUT_utc_columns_backout.sql
-- ============================================================================
-- Purpose      : Put the four columns back to plain UTC timestamps and the job
--                table key back to a serial integer.
-- Objects      : As script 20.
-- Rules        : DT-01, KY-02
-- Run          : Only in an outage.
-- Expected time: about 3 minutes
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 20_OUT_utc_columns.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 20_OUT_utc_columns_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;
SET LOCAL TimeZone = 'UTC';
DROP VIEW coldchain.v_silent_logger;
ALTER TABLE coldchain.logger_message
  ALTER COLUMN received_at DROP DEFAULT,
  ALTER COLUMN received_at TYPE timestamp,
  ALTER COLUMN received_at SET DEFAULT (now() AT TIME ZONE 'UTC'::text);
CREATE VIEW coldchain.v_silent_logger AS
 SELECT g.logger_id, g.serial_no, g.site_code, max(m.received_at) AS last_message_at
   FROM coldchain.logger g
   LEFT JOIN coldchain.logger_message m USING (logger_id)
  GROUP BY g.logger_id
 HAVING max(m.received_at) IS NULL OR max(m.received_at) < ((now() AT TIME ZONE 'UTC'::text) - interval '2 hours');
GRANT SELECT ON TABLE coldchain.v_silent_logger TO bi_ro;
GRANT SELECT ON TABLE coldchain.v_silent_logger TO app_rw;
GRANT SELECT ON TABLE coldchain.v_silent_logger TO coldchain_rw;

ALTER TABLE etl.edi_message ALTER COLUMN received_at DROP DEFAULT, ALTER COLUMN received_at TYPE timestamp, ALTER COLUMN received_at SET DEFAULT now();
ALTER TABLE etl.job_run
  ALTER COLUMN started_at DROP DEFAULT, ALTER COLUMN started_at TYPE timestamp, ALTER COLUMN started_at SET DEFAULT now(),
  ALTER COLUMN finished_at TYPE timestamp;
SELECT last_value AS seq_last, is_called AS seq_called FROM etl.job_run_job_run_id_seq \gset
ALTER TABLE etl.job_run ALTER COLUMN job_run_id DROP IDENTITY;
ALTER TABLE etl.job_run ALTER COLUMN job_run_id TYPE integer;
CREATE SEQUENCE etl.job_run_job_run_id_seq AS integer OWNED BY etl.job_run.job_run_id;
SELECT setval('etl.job_run_job_run_id_seq', :seq_last, :'seq_called');
ALTER TABLE etl.job_run ALTER COLUMN job_run_id SET DEFAULT nextval('etl.job_run_job_run_id_seq');
GRANT USAGE ON SEQUENCE etl.job_run_job_run_id_seq TO etl_rw;
COMMIT;
```

## scripts/backout/21\_OUT\_outbox\_jsonb\_backout.sql

[Open the file](output/scripts/backout/21_OUT_outbox_jsonb_backout.sql) · SQL code, 1 KB

```
-- ============================================================================
-- 21_OUT_outbox_jsonb_backout.sql
-- ============================================================================
-- Purpose      : Put the body back to json. The former spacing and key order
--                are not restored.
-- Objects      : As script 21.
-- Rules        : DT-04
-- Run          : Only in an outage.
-- Expected time: about 4 minutes
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 21_OUT_outbox_jsonb.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 21_OUT_outbox_jsonb_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;
ALTER TABLE notify.outbox ALTER COLUMN body TYPE json;
CREATE OR REPLACE FUNCTION sales.fn_claim_notify() RETURNS trigger
    LANGUAGE plpgsql
    AS $$
BEGIN
  INSERT INTO notify.outbox (template_code, customer_id, body)
  VALUES ('CLAIM_UPDATE', NEW.customer_id, json_build_object('claim_no', NEW.claim_no, 'status', NEW.claim_status));
  RETURN NULL;
END $$;
COMMIT;
```

## scripts/backout/22\_OUT\_standing\_allocation\_backout.sql

[Open the file](output/scripts/backout/22_OUT_standing_allocation_backout.sql) · SQL code, 2 KB

```
-- ============================================================================
-- 22_OUT_standing_allocation_backout.sql
-- ============================================================================
-- Purpose      : Put back the serial integer key and the plain Eastern
--                timestamp.
-- Objects      : As script 22.
-- Rules        : KY-02, DT-01
-- Run          : Only in an outage with 20 minutes to spare.
-- Expected time: about 17 minutes
-- Locks        : ACCESS EXCLUSIVE on the tables named. Applications are
--                stopped.
-- Back out     : Run 22_OUT_standing_allocation.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 22_OUT_standing_allocation_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '30s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

SELECT last_value AS seq_last, is_called AS seq_called FROM sales.standing_allocation_standing_allocation_id_seq \gset
ALTER TABLE sales.standing_allocation ALTER COLUMN standing_allocation_id DROP IDENTITY;
ALTER TABLE sales.standing_allocation
  ALTER COLUMN standing_allocation_id TYPE integer,
  ALTER COLUMN allocated_at DROP DEFAULT,
  ALTER COLUMN allocated_at TYPE timestamp USING allocated_at AT TIME ZONE 'America/New_York',
  ALTER COLUMN allocated_at SET DEFAULT now();
CREATE SEQUENCE sales.standing_allocation_standing_allocation_id_seq AS integer OWNED BY sales.standing_allocation.standing_allocation_id;
SELECT setval('sales.standing_allocation_standing_allocation_id_seq', :seq_last, :'seq_called');
ALTER TABLE sales.standing_allocation ALTER COLUMN standing_allocation_id SET DEFAULT nextval('sales.standing_allocation_standing_allocation_id_seq');
GRANT USAGE ON SEQUENCE sales.standing_allocation_standing_allocation_id_seq TO app_rw;
GRANT USAGE ON SEQUENCE sales.standing_allocation_standing_allocation_id_seq TO etl_rw;
COMMIT;
```

## scripts/backout/25\_POST\_daily\_sales\_owner\_backout.sql

[Open the file](output/scripts/backout/25_POST_daily_sales_owner_backout.sql) · SQL code, 1 KB

```
-- ============================================================================
-- 25_POST_daily_sales_owner_backout.sql
-- ============================================================================
-- Purpose      : Give the summary back to the login of J-06.
-- Objects      : As script 25.
-- Rules        : SC-02
-- Run          : If J-06 cannot be changed in time for its 05:10 run.
-- Expected time: under 1 minute
-- Locks        : As script 25.
-- Back out     : Run 25_POST_daily_sales_owner.sql again.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 25_POST_daily_sales_owner_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
DROP FUNCTION sales.fn_refresh_daily_sales();
ALTER MATERIALIZED VIEW sales.mv_daily_sales OWNER TO jrichards;
COMMIT;
```

## scripts/backout/26\_POST\_yes\_no\_flags\_backout.sql

[Open the file](output/scripts/backout/26_POST_yes_no_flags_backout.sql) · SQL code, 2 KB

```
-- ============================================================================
-- 26_POST_yes_no_flags_backout.sql
-- ============================================================================
-- Purpose      : Put the flags back to Y and N.
-- Objects      : As script 26.
-- Rules        : DT-05
-- Run          : If the application cannot work with the new flags.
-- Expected time: under 1 minute
-- Locks        : As script 26.
-- Back out     : Run 26_POST_yes_no_flags.sql again.
-- Note         : Flags that were empty come back as N (customer) or Y
--                (grower), and a small y comes back as Y. The output of script
--                26 lists the accounts that had a small y.
-- Run as       : postgres, from the shell:  psql -X -d <database> -f 26_POST_yes_no_flags_backout.sql
-- ============================================================================

\set ON_ERROR_STOP on
\pset pager off

BEGIN;
SET LOCAL lock_timeout = '4s';
SET LOCAL statement_timeout = 0;
SET LOCAL ROLE stemline_owner;

ALTER TABLE sales.customer
  ALTER COLUMN on_credit_hold DROP DEFAULT,
  ALTER COLUMN on_credit_hold DROP NOT NULL,
  ALTER COLUMN on_credit_hold TYPE character(1) USING CASE WHEN on_credit_hold THEN 'Y' ELSE 'N' END;
COMMENT ON COLUMN sales.customer.on_credit_hold IS NULL;
ALTER TABLE ref.grower
  ALTER COLUMN is_active DROP DEFAULT,
  ALTER COLUMN is_active DROP NOT NULL,
  ALTER COLUMN is_active TYPE character(1) USING CASE WHEN is_active THEN 'Y' ELSE 'N' END,
  ALTER COLUMN is_active SET DEFAULT 'Y'::bpchar;
CREATE OR REPLACE FUNCTION sales.fn_can_ship(p_customer_id bigint) RETURNS boolean
    LANGUAGE plpgsql STABLE
    AS $$
DECLARE
  v_hold char(1);
BEGIN
  SELECT c.on_credit_hold INTO v_hold FROM sales.customer c WHERE c.customer_id = p_customer_id;
  RETURN coalesce(v_hold, 'N') <> 'Y';
END $$;
COMMIT;
```

## stemline\_DBS-100\_deviation\_register.xlsx

[Open the file](output/stemline_DBS-100_deviation_register.xlsx) · Excel workbook, 35 KB

**Sheet: Summary**

| Summary of the stemline review |   |   |   |   |
|---|---|---|---|---|
| Counted from the sheet Register. |   |   |   |   |
| Severity | Corrected | Waived | Deferred | Total |
| Critical | 15 | 0 | 2 | 17 |
| Major | 25 | 2 | 3 | 30 |
| Minor | 24 | 1 | 3 | 28 |
| Total | 64 | 3 | 8 | 75 |
| What matters most |   |   |   |   |
| 1.  Scan numbers run out in late December, inside the freeze. Script 11 on 24 October must not be left out. |   |   |   |   |
| 2.  Nothing stops a portal customer from seeing the orders and invoices of others but the portal program itself. Script 18 makes the database enforce it. |   |   |   |   |
| 3.  Two critical items stay open on 9 November: exchange rates (DT-02) and invoice lines (DT-02). In both, the rule as written would damage the data. Each needs a waiver. |   |   |   |   |
| 4.  Five entries in the waiver register no longer protect anything: W-011 (condition broken), W-016, W-021 and W-023 (expired) and W-020 (never granted). See the sheet Waivers. |   |   |   |   |
| 5.  Logger readings would have been refused from 1 December: no partition exists after November. Not a deviation, but corrected by script 09. |   |   |   |   |
| Sheets |   |   |   |   |
| Register | The 75 deviations |   |   |   |
| Run plan | Order, nights, calculated times, latest starts and disk |   |   |   |
| Waivers | State of the present waivers, and the eight being asked for |   |   |   |
| Program changes | What must change outside the database, who makes the change and by when |   |   |   |
| Assumptions and notes | Assumptions, matters found in order, and observations outside the standard |   |   |   |

**Sheet: Register**

| Deviation register: stemline against DBS-100 version 4.2 |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| State of production reviewed: 9 October 2026 (schema and globals dumps, catalog extract, UAT copy). Form: DBS-100 section 10, one line for each object and rule. |   |   |   |   |   |   |   |   |   |   |   |   |
| Corrected means: put right by the script shown, on the night given in the Run plan. No script has been run on production yet; all were run from first to last on the UAT copy. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Schema | Object | Rule | Columns or items affected | What was found | Severity | Disposition | Script or waiver number | Remarks | Reason (if deferred) | Target date | Waiver being asked for |
| 1 | inbound | customs\_entry | DT-02 | duty\_amount, mpf\_amount | money. | Critical | Corrected | 15 | To numeric(14,2). Totals compared before and after. |   |   |   |
| 2 | procure | purchase\_order\_line | DT-02 | unit\_cost | double precision. | Critical | Corrected | 15 | To numeric(12,4). No value has more than 4 decimals in UAT; script 01 tests production. |   |   |   |
| 3 | ref | fx\_rate | DT-02 | rate\_to\_usd | double precision. Rates carry up to 8 decimals (Colombian peso 0.00025018). | Critical | Deferred | None yet | The column is left as it is. At numeric(12,4) the peso rate would become 0.0003, 20 per cent too high, and 593 of the 625 rates in the UAT copy would change. ref.fn\_to\_usd now works in exact decimals from the stored rate (script 16). | Meeting the rule would do harm: four decimals are too few for low-value currencies. | 2027-02-27 | WR-1: DT-02, ref.fx\_rate, to 30 June 2027. Asked for with it: amend DT-02 so that exchange rates are numeric(18,10). The change of type then takes seconds. |
| 4 | sales | invoice | DT-02 | total\_amount, freight\_amount | double precision. | Critical | Corrected | 16 | To numeric(14,2). Every production amount is a whole number of cents (key check of 9 October), so no amount changes. |   |   |   |
| 5 | sales | invoice\_line | DT-02 | unit\_price, discount\_amount, line\_amount | double precision. Waiver W-021 ended on 31 August 2026; the ledger interface phase 2 it waited for went live on 17 August. | Critical | Deferred | None yet | The application keeps unrounded lines (51.56125) and bills the rounded sum. If line\_amount were rounded to cents, 214 of the 590 invoices with lines in the UAT copy would no longer equal their total and J-05 would leave such invoices OPEN. The rewrite itself takes about 49 minutes and needs 46 GB … | numeric(14,2) on the amounts would stop ledger posting; and the rewrite does not fit in the October outage. | 2027-02-27 | WR-2: DT-02, sales.invoice\_line. All three columns to 31 March 2027; discount\_amount and line\_amount to stay at numeric(18,8) for as long as A-01 bills the rounded sum of unrounded lines. |
| 6 | sales | order\_line | DT-02 | unit\_price, extended\_amount | double precision; extended\_amount is generated from unit\_price. | Critical | Corrected | 19 | To numeric(12,4) and numeric(14,2). extended\_amount becomes the last column of the table. The open orders report is worked out before rounding, so its figures do not move. If the outage runs late this script can be left out; see Run plan. |   |   |   |
| 7 | sales | price\_list\_item | DT-02 | unit\_price | real. | Critical | Corrected | 15 | To numeric(12,4). |   |   |   |
| 8 | sales | tblCreditMemo | DT-02 | memo\_amount | double precision. | Critical | Corrected | 15 | To numeric(14,2). Waiver W-009 covers the name only, not this rule. |   |   |   |
| 9 | inbound | scan\_event | KY-02 | scan\_event\_id; scan numbers in box\_exceptions, probe\_check, claim and three functions | integer from a serial sequence, 96.5 per cent used (2,071,306,418 of 2,147,483,647). At last season's pace it runs out about 25 December 2026; at other recent rates between 16 and 29 December. | Critical | Corrected | 11 | Severity raised from Minor: when the numbers run out no box can be scanned, and it would happen inside the freeze. Waiver W-011 no longer holds; its condition (under 70 per cent) was already broken in October 2025 (78.5 per cent). |   |   |   |
| 10 | inbound | fn\_record\_scan | PR-01 | search\_path; EXECUTE | SECURITY DEFINER without its own search\_path, and PUBLIC may execute it. | Critical | Corrected | 11 | Only app\_rw may execute it (J-02 runs as stemline\_app). |   |   |   |
| 11 | portal | fn\_submit\_claim | PR-01 | search\_path; EXECUTE | SECURITY DEFINER without its own search\_path, and PUBLIC may execute it. | Critical | Corrected | 11 | Only portal\_ro may execute it (P-01 runs as portal\_svc). |   |   |   |
| 12 | util | fn\_run\_extract | PR-02 | EXECUTE statement | Builds SQL by joining strings from its arguments. | Critical | Corrected | 04 | Waiver W-020 was asked for and returned, never granted. Now uses format(), regclass and bound dates. The three J-07 calls give the same counts for every day from 1 October 2025 to 12 October 2026. |   |   |   |
| 13 | inbound | flight\_arrival\_tmp | SC-01 | ALL to PUBLIC | Any login could read, change or empty the table. | Critical | Corrected | 02 | Users of B-01 and B-02 keep access through app\_rw. |   |   |   |
| 14 | ref | fx\_rate | SC-01 | ALL to PUBLIC | Any login could read, change or delete exchange rates. | Critical | Corrected | 02 | etl\_rw, app\_rw and bi\_ro keep the rights they hold by name. |   |   |   |
| 15 | portal | v\_invoice | SC-04 | view rights | The view runs with the rights of its owner, so row security does not apply. In the UAT copy the portal login sees all 591 invoices of 90 customers if the program leaves out its filter. | Critical | Corrected | 18 | security\_invoker on; portal\_ro receives SELECT on the eight columns used. Tried after the change: own rows only. |   |   |   |
| 16 | portal | v\_order\_status | SC-04 | view rights | The same: the policy on sales.sales\_order is never applied. The portal login sees all 620 orders in the UAT copy. | Critical | Corrected | 18 | As above. |   |   |   |
| 17 | sales | invoice | SC-04 | row level security | Policy pol\_invoice\_portal exists but row security was never switched on. | Critical | Corrected | 18 | A policy for app\_rw, bi\_ro and etl\_rw is added in the same script. Without it J-05, Tableau and the application would see no invoices. |   |   |   |
| 18 | coldchain | logger\_message | DT-01 | received\_at | timestamp; stamped in UTC by its default. | Major | Corrected | 20 | Changed in a UTC session, which needs no rewrite of the 71.8 GB table; only the index on the column is rebuilt. View v\_silent\_logger (L-02) is changed with it, or it would compare UTC with Eastern time. |   |   |   |
| 19 | coldchain | temp\_reading | DT-01 | reading\_at | timestamp; the logger clock is UTC. It is the partition key. | Major | Deferred | None yet | PostgreSQL cannot change a partition key in place. A copy would need about 79 GB of disk. Plan for February: detach the 24 partitions, change each in a UTC session without rewriting it, rebuild the index (27.1 GB, 18 minutes), attach to a new parent (8 minutes). L-01 must send the reading time as … | Needs about 26 minutes of outage that are not free on 24 October, a change to L-01 with two weeks of lead time, and the disk that arrives in January. | 2027-02-27 | WR-5: DT-01, coldchain.temp\_reading, to 31 March 2027. |
| 20 | etl | edi\_message | DT-01 | received\_at | timestamp; stamped in UTC because etl\_loader works in UTC. | Major | Corrected | 20 | Changed in a UTC session without a rewrite. The document text is not touched; J-09 still finds no digest errors. |   |   |   |
| 21 | etl | job\_run | DT-01 | started\_at, finished\_at | timestamp; stamped in UTC because only etl\_rw may write here. | Major | Corrected | 20 | Read as UTC. The text shown changes for a session in Eastern time, the instant does not. |   |   |   |
| 22 | inbound | scan\_event | DT-01 | scanned\_at | timestamp; the clock of the handheld in the local time of its site (four time zones in five sites). | Major | Corrected | 11 | Each scan is converted with the zone of its site. In the hour that repeats in autumn, received\_at decides. After the change all 1,790 UAT scans were received 20 seconds to 9 minutes after they were made; 8 of them would have been an hour wrong with a plain conversion. |   |   |   |
| 23 | inbound | shipment | DT-01 | loaded\_at | timestamp; stamped in UTC because J-01 runs as etl\_loader. | Major | Corrected | 14 | Agrees with created\_at to the microsecond in every UAT row. A row loaded by hand from an Eastern session is recognised by created\_at. |   |   |   |
| 24 | procure | purchase\_order | DT-01 | created\_at | timestamp; stamped in Eastern time by the application. | Major | Corrected | 15 | Assumption A3. updated\_at, which has a zone, is never earlier. |   |   |   |
| 25 | sales | claim | DT-01 | opened\_at | timestamp; stamped in Eastern time. | Major | Corrected | 13 | Agrees with created\_at in every UAT row. J-07 counts claims by this column; script 04 makes it count Eastern days whatever the login, so the manifest does not shift. |   |   |   |
| 26 | sales | invoice | DT-01 | posted\_at, created\_at | timestamp, on two different clocks: created\_at Eastern (application), posted\_at UTC (J-05 as etl\_loader). | Major | Corrected | 16 | Each is converted from its own clock. In the UAT copy every posted\_at falls at 23:30 Eastern once read as UTC. |   |   |   |
| 27 | sales | invoice\_line | DT-01 | created\_at | timestamp; stamped in Eastern time by the application. | Major | Deferred | None yet | Goes with the DT-02 rewrite of the same table, so that 36 GB is rewritten once and not twice. | The table must be rewritten (36 GB, about 49 minutes), which does not fit in the October outage. | 2027-02-27 | WR-3: DT-01, sales.invoice\_line, to 31 March 2027. |
| 28 | sales | sales\_order | DT-01 | ordered\_at | timestamp; stamped in Eastern time. | Major | Corrected | 17 | Agrees with created\_at in every UAT row. |   |   |   |
| 29 | sales | standing\_allocation | DT-01 | allocated\_at | timestamp; stamped in Eastern time. | Major | Corrected | 22 | Agrees with created\_at in every UAT row. If script 22 is left out for lack of time, this moves to 27 February 2027. |   |   |   |
| 30 | coldchain | temp\_reading | KY-01 | (no primary key) | No primary key. | Major | Waived | W-014 | In force to 30 June 2027. Due for review in February, when the partitions are rebuilt. |   |   |   |
| 31 | inbound | flight\_arrival\_tmp | KY-01 | flight\_no, flight\_date | No primary key. Waiver W-023 ended on 4 May 2025. | Major | Corrected | 03 | No repeated or empty key on 9 October. |   |   |   |
| 32 | procure | GrowerForecast | KY-01 | grower\_code, week\_start, variety\_code | No primary key. | Major | Corrected | 03 | The key uses columns the vendor already sends. A new key column would break J-03, which loads without a column list. |   |   |   |
| 33 | inbound | shipment | KY-03 | awb\_no | Air waybill number is not unique: 212,480 rows, 212,197 numbers. | Major | Deferred | 14 (partly) | Most repeats are real: split arrivals, which the table comment describes, and numbers an airline has used again after a year or more. Some are waybills loaded twice by a rerun of J-01 (3 in the UAT copy). Script 14 removes those and makes waybill, flight and date together unique. The removed rows … | Meeting the rule would do harm: real arrivals would be refused or deleted. | 2027-06-30 | WR-6: KY-03, inbound.shipment, to 30 June 2027. Asked for with it: change the identifier in Appendix B to waybill number, flight number and flight date. No database work is then left. |
| 34 | sales | invoice | KY-03 | invoice\_no | No unique constraint. | Major | Corrected | 06, 07 | 11,843,102 rows and as many numbers on 9 October. |   |   |   |
| 35 | coldchain | probe\_check | KY-04 | scan\_ref | Holds a scan number without a foreign key. No orphans. | Major | Corrected | 11 |   |   |   |   |
| 36 | inbound | customs\_entry | KY-04 | shipment\_id | No foreign key. No orphans. | Major | Corrected | 07, 08 |   |   |   |   |
| 37 | sales | claim | KY-04 | grower\_id | No foreign key. 1,212 claims name a grower that is no longer there: 1,193 were merged into another, 19 hold 0. | Major | Corrected | 13 | Merges are followed to the grower that exists today (412 by way of 518 to 733); 0 becomes empty. The former number is kept in util.claim\_grower\_repair. Programs still send merged numbers, so a trigger translates new claims too. Customer e-mails are held off during the repair. |   |   |   |
| 38 | sales | claim\_photo | KY-05 | fk\_claim\_photo\_claim | Cascading delete. | Major | Waived | W-018 | In force to 31 March 2027. |   |   |   |
| 39 | sales | invoice\_line | KY-05 | fk\_invoice\_line\_invoice | Cascading delete. Waiver W-016 ended on 30 June 2026 and the tool that needed it was retired on 12 May. | Major | Corrected | 07, 08 | An invoice with lines can no longer be deleted in one step. |   |   |   |
| 40 | inbound | box | KY-06 | fk\_box\_grower | NOT VALID. No orphans. | Major | Corrected | 08 |   |   |   |   |
| 41 | sales | order\_line | KY-06 | ck\_order\_line\_quantity | NOT VALID, and cannot be validated: 318,406 cancelled lines have quantity 0, as the table comment says they should. As it stands it also refuses a new cancellation to quantity 0. | Major | Corrected | 07, 08 | The rule now allows quantity 0 on a cancelled line and on no other. |   |   |   |
| 42 | ref | fn\_to\_usd | PR-03 | volatility; index sales.ix\_invoice\_usd | Declared IMMUTABLE but reads ref.fx\_rate. An index was built on it and can hold out-of-date values. | Major | Corrected | 05, 16 | Now STABLE. The index is dropped; it was used 12 times this year. |   |   |   |
| 43 | sales | fn\_post\_invoice | PR-04 | WHEN OTHERS | Swallows every error: an invoice that fails stays OPEN and nobody is told. | Major | Corrected | 04 | Raises the error with the invoice number. J-05 then stops and posts nothing until it is run again (see Program changes). |   |   |   |

… (the rest is in the original file)
