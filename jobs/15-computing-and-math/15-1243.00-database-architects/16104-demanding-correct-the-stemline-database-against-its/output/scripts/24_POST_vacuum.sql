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
