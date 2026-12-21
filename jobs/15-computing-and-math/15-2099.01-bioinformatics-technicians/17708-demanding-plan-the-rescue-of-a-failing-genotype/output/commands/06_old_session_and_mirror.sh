#!/bin/bash
# STEP 06  End the abandoned analyst session, remove the retired Ames mirror.   Host: kr-bio-db02   ~15 min
# Frees about 400 GiB on /pgdata.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
say "Analyst sessions left open inside a transaction for more than an hour"
db -c "SELECT pid, usename, client_addr, xact_start, state FROM pg_stat_activity WHERE usename='tbradley_ro' AND state LIKE 'idle in transaction%' AND xact_start < now()-interval '1 hour'"
db -c "SELECT pid, pg_terminate_backend(pid) AS ended FROM pg_stat_activity WHERE usename='tbradley_ro' AND state LIKE 'idle in transaction%' AND xact_start < now()-interval '1 hour'"
db -c "ALTER ROLE tbradley_ro SET idle_in_transaction_session_timeout='30min'"

say "Replication slots"
db -c "SELECT slot_name, slot_type, active, wal_status, pg_size_pretty(pg_wal_lsn_diff(pg_current_wal_lsn(),restart_lsn)) AS log_held FROM pg_replication_slots"
[ "$(q "SELECT count(*) FROM pg_replication_slots WHERE slot_name='db03_phys'")" = 1 ] || die "db03_phys is missing: call Aisha"
if [ "$(q "SELECT count(*) FROM pg_replication_slots WHERE slot_name='pfg_ames_mirror'")" = 1 ]; then
  [ "$(q "SELECT active FROM pg_replication_slots WHERE slot_name='pfg_ames_mirror'")" = f ] || die "the Ames mirror slot is ACTIVE. Somebody is using it: call Aisha"
  confirm DROP "Remove slot pfg_ames_mirror? (NOT db03_phys, which feeds the breeders' server)"
  q "SELECT pg_drop_replication_slot('pfg_ames_mirror')"
fi
ok "mirror slot gone"
for p in $(q "SELECT quote_ident(pubname) FROM pg_publication"); do
  confirm DROP "Publication $p was for the mirror. Remove it?"; db -c "DROP PUBLICATION $p"
done
[ "$(q "SELECT count(*) FROM pg_replication_slots")" = 1 ] || die "unexpected slots left: call Aisha"
q "ALTER SYSTEM SET max_slot_wal_keep_size='200GB'"; q "SELECT pg_reload_conf()"

say "Releasing the disk space (two checkpoints)"
db -c CHECKPOINT; sleep "${NAP:-20}"; q "SELECT pg_switch_wal()" >/dev/null; db -c CHECKPOINT
say "Log on disk: $(q "SELECT pg_size_pretty(sum(size)) FROM pg_ls_waldir()") (was 421 GB)"; df -h /pgdata
