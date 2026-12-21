#!/bin/bash
# STEP 07  Restart plate-watchd, then prove nothing old is left.   Host: kr-bio-db02   ~10 min
# MUST come after 05 and 06. Restarted earlier, its new scratch table is born as old as the April transaction
# and blocks the repair all over again.  Also run every Sunday (step 27).
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
[ "$(q 'SELECT count(*) FROM pg_prepared_xacts')" = 0 ] || die "a stuck transaction is still there: step 05 (or a load in progress) comes first"
# automatic cleanup workers started before step 05 still carry the old limit; they restart by themselves
q "SELECT count(pg_cancel_backend(pid)) FROM pg_stat_activity WHERE backend_type='autovacuum worker'" >/dev/null
if [ "${REHEARSAL:-0}" != 1 ]; then
  ssh kr-bio-app07 sudo systemctl restart plate-watchd; sleep "${NAP:-20}"
  ssh kr-bio-app07 systemctl is-active plate-watchd
fi
# everything must now be younger than 5 million; on 12 Nov the oldest was 2,059,537,713
LIMIT="${LIMIT:-5000000}"
for i in $(seq 1 "${TRIES:-12}"); do
  OLD=$(db -At -F' | ' -f "$HERE/holders.sql" | awk -F' [|] ' -v l="$LIMIT" '$3+0 > l')
  [ -z "$OLD" ] && break
  say "still old:"; echo "$OLD"; sleep "${NAP:-20}"
done
if [ -n "$OLD" ]; then
  echo "$OLD" | grep -q db03_phys && { say "db03_phys means a long report on db03. These are its open transactions:"; q3 "SELECT pid, usename, xact_start, state, left(query,80) FROM pg_stat_activity WHERE xact_start IS NOT NULL ORDER BY xact_start" || true; }
  die "something old is still holding. Do not start step 08. See 'If step 07 stops' in the runbook"
fi
db -f "$HERE/holders.sql"
ok "nothing old is holding: cleanup can work now"
