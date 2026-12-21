#!/bin/bash
# STEP 22  Put the 64-bit tables in place. One transaction: all of it happens or none of it.   Host: kr-bio-db02   ~5 min
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
[ "$(writers)" = 0 ] || die "loader or recaller still writing: step 04 first"
[ "$(q "SELECT count(DISTINCT load_year) FROM ops.call_compare WHERE same AND checked_at > now()-interval '12 hours'")" = 4 ] || die "the comparison (step 20) has not passed for all four years tonight"
if [ "${REHEARSAL:-0}" != 1 ]; then
  # a long read on db03 would make the breeders' app wait behind the switch, for up to 30 minutes
  W="backend_type='client backend' AND pid<>pg_backend_pid() AND xact_start < now()-interval '2 minutes'"
  L=$(q3 "SELECT pid, usename, xact_start, left(query,60) FROM pg_stat_activity WHERE $W")
  if [ -n "$L" ]; then echo "$L"; confirm END "End these long reads on db03? (clause 6.1 allows it; tell the analyst afterwards)"; q3 "SELECT pg_terminate_backend(pid) FROM pg_stat_activity WHERE $W"; fi
fi
confirm SWAP "Stephanie has said go?"
for i in $(seq 1 20); do
  T=$(mktemp)
  if PGX="-c lock_timeout=10s" db -q -f "$HERE/22_swap.sql" > "$T" 2>&1; then
    db -c "SELECT attrelid::regclass AS table, format_type(atttypid,atttypmod) AS call_id_type FROM pg_attribute WHERE attname='call_id' AND attrelid IN (SELECT inhrelid FROM pg_inherits WHERE inhparent='geno.geno_call'::regclass UNION SELECT 'geno.geno_call'::regclass UNION SELECT 'geno.geno_call_override'::regclass) ORDER BY 1"
    ok "swapped. The originals are kept as geno_call_YYYY_old until step 24"; exit 0
  fi
  cat "$T"; grep -q 'lock timeout' "$T" || die "nothing has changed, and trying again will not help: read the line above"
  say "a reader had the table; nothing changed; trying again in 15 s"; sleep "${NAP:-15}"
done
die "could not get the table for 20 tries. Nothing has changed"
