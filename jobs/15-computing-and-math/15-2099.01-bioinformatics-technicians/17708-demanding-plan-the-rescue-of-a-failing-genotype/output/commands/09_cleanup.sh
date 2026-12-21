#!/bin/bash
# STEP 09  Remove the dead rows so the report can trust its index again.   Host: kr-bio-db02   ~80 min
# Nobody is locked out while it runs. Safe to stop with Ctrl-C and run again.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02; need_tmux
F=$(backup_room)
[ "$F" -ge "${MINFREE:-400}" ] || die "only $F GiB free on /backup, 400 needed. Run this step on Sunday 15 Nov at 08:00 instead, with MINFREE=250 ./09_cleanup.sh"
[ "$(q "SELECT max(age(relfrozenxid)) < 1000000000 FROM pg_class WHERE relkind='r' AND relfrozenxid<>'0'")" = t ] || die "step 08 has not worked: cleanup would be skipped"
PGX="-c maintenance_work_mem=1GB"
for t in geno_call_2026 geno_call_2025 geno_call_2024 geno_call_2023 sample plate batch geno_call_override; do
  say "$t"
  T=$(mktemp)
  db -c "VACUUM (INDEX_CLEANUP ON, TRUNCATE OFF, VERBOSE, ANALYZE) geno.$t" > "$T" 2>&1 || { tail -20 "$T"; die "cleanup of $t failed"; }
  grep -E 'index scans|tuples:|found .* removable|cannot be removed|not yet removable|failsafe' "$T" || true; rm -f "$T"
done
db -c "VACUUM (INDEX_CLEANUP ON, ANALYZE) ops.recall_queue"
db -c "SELECT relname, relpages, relallvisible, round(100.0*relallvisible/nullif(relpages,0),1) AS pct_clean FROM pg_class WHERE relname ~ '^geno_call_20..\$' AND relkind='r' ORDER BY 1"
P=$(q "SELECT coalesce(round(100.0*relallvisible/nullif(relpages,0)),100) FROM pg_class WHERE oid='geno.geno_call_2026'::regclass")
[ "$P" -ge 95 ] || die "only $P% of geno_call_2026 is clean, wanted 95 or more. Run step 07 again to find what is holding, then this step"
ok "$P% of geno_call_2026 is clean"
