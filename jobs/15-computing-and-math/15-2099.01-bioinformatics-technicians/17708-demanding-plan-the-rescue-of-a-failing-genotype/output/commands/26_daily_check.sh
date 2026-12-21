#!/bin/bash
# STEP 26  Daily check, 05:30 HST, from Sat 14 Nov to Fri 18 Dec. Read-only.   Host: kr-bio-db02   ~2 min
# Every line must say ok. Exit code is the number of lines that do not.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
BAD=0
t() { # name value limit (value must be at or below the limit; with a 4th word 'min', at or above)
  local r=ok; if [ "${4:-max}" = min ]; then [ "$2" -ge "$3" ] || r=ALARM; else [ "$2" -le "$3" ] || r=ALARM; fi
  [ $r = ok ] || BAD=$((BAD+1)); printf '%-6s %-52s %15s   (%s %s)\n' "$r" "$1" "$2" "$([ "${4:-max}" = min ] && echo 'at least' || echo 'at most')" "$3"; }
t "oldest database age"                      "$(q 'SELECT max(age(datfrozenxid)) FROM pg_database')" 400000000
if [ "$(q "SELECT atttypid='int4'::regtype FROM pg_attribute WHERE attrelid='geno.geno_call'::regclass AND attname='call_id'")" = t ]; then
t "call numbers left before the 32-bit limit" "$(q 'SELECT 2147483647-last_value FROM geno.geno_call_call_id_seq')" 40000000 min; fi
t "stuck transactions older than 4 h"        "$(q "SELECT count(*) FROM pg_prepared_xacts WHERE prepared < now()-interval '4 hours'")" 0
t "replication slots"                        "$(q 'SELECT count(*) FROM pg_replication_slots')" 1
t "sessions idle in a transaction over 1 h"  "$(q "SELECT count(*) FROM pg_stat_activity WHERE state LIKE 'idle in transaction%' AND xact_start<now()-interval '1 hour'")" 0
t "scratch tables, oldest age"               "$(q "SELECT coalesce(max(age(relfrozenxid)),0) FROM pg_class WHERE relpersistence='t' AND relkind='r'")" 400000000
t "log files waiting for the archive"        "$(q "SELECT count(*) FROM pg_ls_archive_statusdir() WHERE name LIKE '%.ready'")" 100
t "db03 behind, bytes"                       "$(q "SELECT coalesce(max(pg_wal_lsn_diff(pg_current_wal_lsn(),replay_lsn))::bigint,999999999999) FROM pg_stat_replication WHERE application_name='kr-bio-db03'")" 1000000000
t "/pgdata free, GiB"                        "$(free_gib /pgdata)" 60 min
t "/backup free, GiB"                        "$(free_gib /backup)" 80 min
t "hours since the newest full backup"       "$(( ( $(date +%s) - $(date -ud "$(sudo -u postgres pgbackrest --stanza=pfg info | grep -oP 'full backup: \K[0-9]{8}' | tail -1)" +%s) ) / 3600 ))" 216
t "hours since 2026 calls were last cleaned" "$(q "SELECT coalesce(extract(epoch FROM now()-greatest(last_vacuum,last_autovacuum))::int/3600,9999) FROM pg_stat_user_tables WHERE relid='geno.geno_call_2026'::regclass")" 30
R=$(ssh kr-bio-db03 "sudo -u postgres psql -X -At -v ON_ERROR_STOP=1 -d pfg_geno" < "$HERE/report_test.sql") || R=""
t "family report on db03, ms"                "$(grep -oP 'Execution Time: \K[0-9]+' <<<"$R" | tail -1 || echo 999999)" 10000
q "SELECT 'sent last night: '||file_name||', '||rows_sent||' calls' FROM ops.export_state WHERE feed='pfg_delta' ORDER BY run_at DESC LIMIT 1"
[ $BAD = 0 ] && ok "all clear" || { say "$BAD alarm(s): see runbook step 26"; exit $BAD; }
