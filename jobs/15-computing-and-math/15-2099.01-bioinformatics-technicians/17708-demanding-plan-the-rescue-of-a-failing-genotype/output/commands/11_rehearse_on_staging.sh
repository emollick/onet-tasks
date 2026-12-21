#!/bin/bash
# STEP 11  Rehearse the 21 November work on the restored copy.   Host: kr-bio-stg01 ONLY
#   Sat 14 Nov 08:00   ./11_rehearse_on_staging.sh build     ~14 h, unattended
#   Sun 15 Nov 09:00   ./11_rehearse_on_staging.sh switch    ~4 h, includes going back and forward again
# The TIMING lines are what goes to Omar and Stephanie on Monday 16 November.
. "$(dirname "$0")/common.sh"
[ "$HOST" = kr-bio-stg01 ] || die "staging only. You are on $HOST"; need_tmux
export REHEARSAL=1 BR_REPO=/pgdata; cd "$HERE"
run() { local t=$(date +%s); "$@"; say "TIMING $*: $(( ($(date +%s)-t)/60 )) min"; }
case "${1:-}" in
build)
  run ./05_stuck_transactions.sh <<<$'COMMIT\nROLLBACK'      # the restored copy has the same two stuck transactions
  run ./08_freeze.sh
  run ./21_minor_update.sh <<<RESTART
  run ./16_build_old_years.sh 2023 2024
  run ./16_build_old_years.sh 2025
  run ./18_build_2026.sh ;;
switch)
  run ./19_window_open.sh <<<HELD
  run ./20_bring_across_and_compare.sh
  run ./22_swap.sh <<<SWAP
  run ./23_after_swap.sh
  run ./22R_swap_back.sh <<<BACK
  run ./22_swap.sh <<<SWAP
  run ./23_after_swap.sh
  db -At -f "$HERE/report_test.sql"
  run ./24_drop_originals.sh <<<DROP ;;
*) die "say build or switch" ;;
esac
ok "$1 rehearsal complete. The times are in $LOG"
