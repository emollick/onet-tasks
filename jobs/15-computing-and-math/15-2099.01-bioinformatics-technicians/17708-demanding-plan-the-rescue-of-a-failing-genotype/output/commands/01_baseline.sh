#!/bin/bash
# STEP 01  Baseline. Read-only, safe at any time.            Host: kr-bio-db02     ~5 min
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
say "Connection as postgres"; q "SELECT 'connected to '||current_database()||' on '||version()"
say "Scheduled jobs that start a backup (note the file; step 19 needs it)"
grep -rn pgbackrest /etc/cron.d /etc/crontab /var/spool/cron 2>/dev/null || echo "    none found on this host: ask Dylan where the Saturday 21:00 backup is scheduled"
say "Age of each database, oldest first. Writes stop when left_before_stop reaches 0"
db -c "SELECT datname, age(datfrozenxid) AS age, 2147483647-3000000-age(datfrozenxid) AS left_before_stop FROM pg_database ORDER BY 2 DESC"
say "Everything that holds old rows in place"
db -f "$HERE/holders.sql"
say "Call numbers left before the 32-bit limit"
q "SELECT 2147483647 - last_value FROM geno.geno_call_call_id_seq"
say "Disk"; df -h /pgdata /backup
say "Log files waiting to be archived"; q "SELECT count(*) FROM pg_ls_archive_statusdir() WHERE name LIKE '%.ready'"
say "Baseline saved in $LOG"
