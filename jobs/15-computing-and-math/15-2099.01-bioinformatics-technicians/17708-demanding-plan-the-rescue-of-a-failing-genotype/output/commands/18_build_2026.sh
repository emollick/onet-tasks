#!/bin/bash
# STEP 18  Build the 64-bit copy of 2026.   Host: kr-bio-db02   Fri 20 Nov 20:15, ~7 h
# Nothing has to be stopped. If a batch is still loading, the script waits for the gap after it, up to 4 h.
. "$(dirname "$0")/common.sh"; . "$HERE/convert_lib.sh"
need_host kr-bio-db02; need_tmux
for y in 2023 2024 2025; do [ "$(q "SELECT count(*) FROM pg_class WHERE oid=to_regclass('geno.geno_call_${y}_new') AND reltuples>=0")" = 1 ] || die "copy of $y is missing: step 16 first"; done
setup_log
build_year 2026
