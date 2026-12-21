#!/bin/bash
# STEP 22R  ONLY if step 23 fails: put the original tables back.   Host: kr-bio-db02   ~25 min: the old tables are re-read as they go back
# Works until the loader or recaller is started again. After that the originals are out of date: do not use it.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
[ "$(writers)" = 0 ] || die "loader or recaller is running"
A=$(q "SELECT count(*) FROM pg_class WHERE relname='geno_call_2026_old'"); [ "$A" = 1 ] || die "there is nothing to put back"
N=$(q "SELECT (SELECT max(call_id) FROM geno.geno_call_2026) = (SELECT max(call_id) FROM geno.geno_call_2026_old)"); [ "$N" = t ] || die "calls have been loaded since the swap. Do not go back: call Aisha"
confirm BACK "Put the original 32-bit tables back?"
PGX="-c lock_timeout=10s" db -q -f "$HERE/22R_swap_back.sql"
ok "originals are back in place. The new copies are kept as geno_call_YYYY_new"
