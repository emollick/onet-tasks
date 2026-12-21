#!/bin/bash
# STEP 16  Build 64-bit copies of earlier years beside the originals. Nobody is locked out.   Host: kr-bio-db02
#   Mon 16 Nov 20:15   ./16_build_old_years.sh 2023 2024     ~3 h
#   Tue 17 Nov 20:15   ./16_build_old_years.sh 2025          ~3 h 10
# Safe to stop and run again: it starts that year's copy from the beginning.
. "$(dirname "$0")/common.sh"; . "$HERE/convert_lib.sh"
need_host kr-bio-db02; need_tmux
[ $# -ge 1 ] || die "which year? e.g. 2023 2024"
for y in "$@"; do case "$y" in 2023|2024|2025) ;; *) die "this step is for 2023, 2024 and 2025";; esac; done
setup_log; for y in "$@"; do build_year "$y"; done
