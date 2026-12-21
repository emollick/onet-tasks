#!/bin/bash
# kc_dbstat.sh - morning numbers, mailed to Vikram
# cron: postgres @ kc-db1, 06:15 daily
# 2026-07 PostgreSQL 17: psql and log path; checkpoint counters moved to pg_stat_checkpointer
set -uo pipefail

PSQL="/usr/lib/postgresql/17/bin/psql -X -p 5432 -d flowdata"
PGLOG=/var/log/postgresql/postgresql-17-main.log
TO=vikram@kannahflow.com
TMP=$(mktemp)

{
echo "kc-db1 $(date '+%a %F %H:%M')"
echo
$PSQL <<'SQL'
\pset footer off
\echo == size
SELECT pg_size_pretty(pg_database_size('flowdata')) AS flowdata;

\echo == readings last 24h (should be about 1,000,000)
SELECT count(*) AS readings_24h FROM reading WHERE ts > now() - interval '24 hours' AND ts <= now();

\echo == checkpoints and background writer
SELECT c.num_timed AS checkpoints_timed, c.num_requested AS checkpoints_req,
       round(100.0 * c.num_requested / nullif(c.num_timed + c.num_requested, 0), 1) AS pct_req,
       c.buffers_written AS buffers_checkpoint, b.buffers_clean, b.maxwritten_clean,
       c.stats_reset::date AS since
  FROM pg_stat_checkpointer c CROSS JOIN pg_stat_bgwriter b;

\echo == cache hit
SELECT round(100.0 * blks_hit / nullif(blks_hit + blks_read, 0), 1) AS hit_pct,
       temp_files, pg_size_pretty(temp_bytes) AS temp_bytes
  FROM pg_stat_database WHERE datname = 'flowdata';

\echo == top 5 by total time
SELECT calls, round(total_exec_time/1000) AS total_s, round(mean_exec_time) AS mean_ms,
       left(regexp_replace(query, '\s+', ' ', 'g'), 70) AS query
  FROM pg_stat_statements ORDER BY total_exec_time DESC LIMIT 5;
SQL
echo
echo "== errors in the log"
grep -cE 'ERROR|FATAL' "$PGLOG"
echo
df -h /var/lib/postgresql /backup
} > "$TMP" 2>&1

mail -s "kc-db1 $(date +%F)" "$TO" < "$TMP"
rm -f "$TMP"
