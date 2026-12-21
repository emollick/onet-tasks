-- 20_new_server.sql
-- RUN ON: NEW (cdc-wes-db1n) connected to "postgres". Not in production, so allowed during the freeze.
--   psql -X -d postgres -f 20_new_server.sql     then:  sudo systemctl restart postgresql-16
-- passwords.sql (mode 0600, never mailed) holds one line per login:   \set pw_flowdeck_app 'the-current-password'
\ir 00_settings.sql
\i :pwfile

-- 1. Settings carried over from the old server. The new cluster was left "as installed", which means UTC and 100 connections.
ALTER SYSTEM SET timezone = 'America/New_York';      -- 55 time columns carry no zone and FlowDeck schedules by server time: UTC would shift them 5 hours
ALTER SYSTEM SET log_timezone = 'America/New_York';
ALTER SYSTEM SET datestyle = 'iso, mdy';
ALTER SYSTEM SET bytea_output = 'escape';            -- LabelWright needs it
ALTER SYSTEM SET max_connections = 400;
ALTER SYSTEM SET work_mem = '32MB';
ALTER SYSTEM SET effective_cache_size = '512GB';
ALTER SYSTEM SET shared_preload_libraries = 'pg_stat_statements';
ALTER SYSTEM SET checkpoint_timeout = '15min';
ALTER SYSTEM SET max_wal_size = '64GB';
ALTER SYSTEM SET autovacuum_max_workers = 6;
ALTER SYSTEM SET autovacuum_vacuum_cost_limit = 2000;
ALTER SYSTEM SET log_min_duration_statement = 2000;
ALTER SYSTEM SET jit = off;                          -- on by default since version 12; FlowDeck has always run without it
-- 2. For the move itself, the way back and the Statesville standby
ALTER SYSTEM SET wal_level = 'logical';
ALTER SYSTEM SET max_wal_senders = 12;
ALTER SYSTEM SET max_replication_slots = 12;
ALTER SYSTEM SET max_worker_processes = 24;
ALTER SYSTEM SET max_logical_replication_workers = 8;
ALTER SYSTEM SET max_sync_workers_per_subscription = 1;   -- one table at a time: at most 38 MB/s, under the 40 MB/s the floor can stand
ALTER SYSTEM SET max_parallel_maintenance_workers = 4;
ALTER SYSTEM SET maintenance_work_mem = '8GB';            -- 2GB again after the move, see 70_cleanup.sql
ALTER SYSTEM SET wal_keep_size = '32GB';
ALTER SYSTEM SET max_slot_wal_keep_size = '500GB';        -- /pgwal is 900 GB
ALTER SYSTEM SET archive_mode = on;
ALTER SYSTEM SET archive_command = '/bin/true';           -- PLACEHOLDER. Kwame sets the real one with the backup job; 23_new_check.sql warns until then
-- Not carried over, because version 16 does not have them and would not start:
--   default_with_oids, operator_precedence_warning, stats_temp_directory, wal_keep_segments (now wal_keep_size)
-- Left as built and signed: FIPS, ssl, password_encryption (SCRAM), pg_hba.conf "hostssl all all 10.0.0.0/8 scram-sha-256".
-- pg_hba.conf needs one more line of the same kind on each new server, for the standby ("all" does not include replication):
--   cdc-wes-db1n:  hostssl replication repl 10.60.4.31/32 scram-sha-256
--   cdc-wes-db2n:  hostssl replication repl 10.40.12.31/32 scram-sha-256

-- 3. Logins, with the passwords they already use, stored as SCRAM
SET log_statement = 'none';
SET log_min_duration_statement = -1;
SET password_encryption = 'scram-sha-256';
SELECT format('CREATE ROLE %I', r) FROM unnest(ARRAY['flowdeck_owner','flowdeck_app','rf_gateway','plc_bridge','labelwright','voxpick','host_erp',
       'ugs_bi','yardapp','claims_portal','slotting','monitor','repl','fd_move']) r
 WHERE NOT EXISTS (SELECT 1 FROM pg_roles WHERE rolname = r) \gexec
ALTER ROLE flowdeck_owner LOGIN CREATEDB    PASSWORD :'pw_flowdeck_owner';
ALTER ROLE flowdeck_app   LOGIN             PASSWORD :'pw_flowdeck_app';
ALTER ROLE rf_gateway     LOGIN             PASSWORD :'pw_rf_gateway';
ALTER ROLE plc_bridge     LOGIN             PASSWORD :'pw_plc_bridge';
ALTER ROLE labelwright    LOGIN             PASSWORD :'pw_labelwright';
ALTER ROLE voxpick        LOGIN             PASSWORD :'pw_voxpick';        -- used by the voice relay, which speaks SCRAM for it
ALTER ROLE host_erp       LOGIN             PASSWORD :'pw_host_erp';
ALTER ROLE ugs_bi         LOGIN             PASSWORD :'pw_ugs_bi';
ALTER ROLE yardapp        LOGIN             PASSWORD :'pw_yardapp';
ALTER ROLE claims_portal  LOGIN             PASSWORD :'pw_claims_portal';
ALTER ROLE slotting       LOGIN             PASSWORD :'pw_slotting';
ALTER ROLE monitor        LOGIN             PASSWORD :'pw_monitor';
ALTER ROLE repl           LOGIN REPLICATION PASSWORD :'pw_repl';
ALTER ROLE fd_move        LOGIN REPLICATION PASSWORD :'pw_fd_move';
GRANT flowdeck_owner, flowdeck_app TO fd_move;

SELECT rolname, CASE WHEN rolpassword LIKE 'SCRAM-SHA-256$%' THEN 'ok' ELSE 'NOT SCRAM' END AS password FROM pg_authid WHERE rolcanlogin AND rolname <> 'postgres' ORDER BY 1;
\echo 'Restart PostgreSQL 16 now.'
