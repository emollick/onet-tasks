#!/bin/bash
# STEP 19  Window opens: last checks before anything is stopped.   Host: kr-bio-db02   Sat 21 Nov 18:00, ~10 min
# Then run 04_stop_writers.sh. Also holds the 20:30 nightly cleanup, which would block the switch.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
[ "$(q "SELECT count(*) FROM pg_class WHERE relname ~ '^geno_call_202[3-6]_new\$'")" = 4 ] || die "the four copies are not all there"
[ "$(q "SELECT count(*) FROM pg_index i JOIN pg_class c ON c.oid=i.indrelid WHERE c.relname ~ '^geno_call_202[3-6]_new\$' AND i.indisvalid")" = 17 ] || die "an index is missing on a copy"
[ "$(q 'SELECT count(*) FROM pg_prepared_xacts')" = 0 ] || die "a load is in progress or stuck"
[ "$(q "SELECT count(*) FROM pg_stat_replication WHERE application_name='kr-bio-db03' AND state='streaming'")" = 1 ] || [ "${REHEARSAL:-0}" = 1 ] || die "db03 is not following"
say "Changes waiting to be brought across"; db -c "SELECT load_year, count(*) FROM ops.call_change_log GROUP BY 1 ORDER BY 1"
df -h /pgdata /backup
C=${CRON_FILE:-/etc/cron.d/pfg_nightly_cleanup}; [ -f "$C" ] && mv "$C" "$HERE/pfg_nightly_cleanup.held" && say "nightly cleanup held until step 24"
grep -rn pgbackrest /etc/cron.d /etc/crontab /var/spool/cron 2>/dev/null || true
confirm HELD "Tonight's 21:00 backup is commented out in the schedule above?"
ok "ready: run 04_stop_writers.sh"
