#!/bin/bash
# STEP 20  Bring Saturday's changes across, then compare every row of all four years.   Host: kr-bio-db02   ~75 min
. "$(dirname "$0")/common.sh"; . "$HERE/convert_lib.sh"
need_host kr-bio-db02; need_tmux
[ "$(writers)" = 0 ] || die "loader or recaller still writing: step 04 first"
for y in 2023 2024 2025 2026; do sync_year $y; done
[ "$(q 'SELECT count(*) FROM ops.call_change_log')" = 0 ] || die "changes still arriving: something is writing"
q "DELETE FROM ops.call_compare"
for y in 2023 2024 2025 2026; do compare_year $y; done
# the few pages touched just now need tidying before readers arrive
for y in 2023 2024 2025 2026; do db -qc "VACUUM (INDEX_CLEANUP ON, ANALYZE) geno.geno_call_${y}_new"; done
ok "all four copies are identical to the originals"
