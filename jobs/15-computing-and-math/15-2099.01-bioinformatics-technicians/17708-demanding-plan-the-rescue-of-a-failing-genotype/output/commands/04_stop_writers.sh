#!/bin/bash
# STEP 04  Stop the loader and the recaller, prove nothing is in flight.   Host: kr-bio-db02   ~10 min
# Used again in steps 18 and 19. If ssh from here is refused, log in to app09 and app10 and run the same systemctl line.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
if [ "${REHEARSAL:-0}" != 1 ]; then
  say "Batches still loading (must be none)"
  n=$(q "SELECT count(*) FROM pg_stat_activity WHERE application_name LIKE 'krslims-loader%' AND backend_xid IS NOT NULL")
  [ "$n" = 0 ] || die "the loader is in the middle of a batch (up to 3 h each). Let it finish, then run this again"
  ssh kr-bio-app09 sudo systemctl stop krslims-loader
  ssh kr-bio-app10 sudo systemctl stop gq-recaller
fi
for i in $(seq 1 30); do n=$(writers); [ "$n" = 0 ] && break; say "$n writing sessions still open"; sleep "${NAP:-10}"; done
[ "$n" = 0 ] || die "writing sessions still open after 5 min: call Natalie. Do not kill them"
ok "loader and recaller stopped, nothing in flight"
