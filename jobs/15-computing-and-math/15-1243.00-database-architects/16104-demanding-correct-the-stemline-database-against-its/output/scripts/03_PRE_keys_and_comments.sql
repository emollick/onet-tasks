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
