-- ticket_restore.sql     Only after a restore from the NAS. Puts back any tickets that are in
-- BISTADM01's copy but newer than the restored database. From the folder holding tickets_latest.csv,
-- on BISTPG01 as postgres:     psql -d swdprod -f ticket_restore.sql
\set ON_ERROR_STOP on
BEGIN;
CREATE TEMP TABLE t (LIKE run_ticket INCLUDING DEFAULTS);
\copy t FROM 'tickets_latest.csv' WITH (FORMAT csv, HEADER)
INSERT INTO run_ticket SELECT * FROM t
ON CONFLICT (ticket_id) DO UPDATE
   SET gauge_close_in = excluded.gauge_close_in, net_bbl = excluded.net_bbl,
       unloaded_at = excluded.unloaded_at, status = excluded.status
   WHERE run_ticket.unloaded_at IS NULL AND excluded.unloaded_at IS NOT NULL;
SELECT setval('run_ticket_ticket_id_seq', (SELECT max(ticket_id) FROM run_ticket));
SELECT count(*) AS tickets_in_copy, min(arrived_at) AS oldest, max(arrived_at) AS newest FROM t;
COMMIT;
