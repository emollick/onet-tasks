#!/bin/bash
# nightly.sh - KRE warehouse batch driver
# usage: nightly.sh [-d YYYY-MM-DD] [-s STEP] [-f]
#   -d  batch date (= usage date). Default is yesterday, Chicago time.
#   -s  run this one step only. Dependencies are not checked.
#   -f  force: run even if the step is already logged SUCCESS.
# With no -s it walks etl.step_config in seq order, leaves out steps already logged
# SUCCESS for the date and runs the rest. Run it again to pick up where it stopped.
# rhudson 2024-02; steps moved out to steps.sh 2024-11; new host 2026-03
set -u -o pipefail
. "${KREDW_ENV:-/etc/kredw/kredw.env}"
STEPS="$KREDW_HOME/bin/steps.sh"
WHO="${SUDO_USER:-cron}"
BATCH_DATE=$(date -d yesterday +%F); ONLY=""; FORCE=0
while getopts "d:s:f" o; do
  case $o in
    d) BATCH_DATE=$OPTARG ;;
    s) ONLY=$OPTARG ;;
    f) FORCE=1 ;;
    *) sed -n '3,8p' "$0"; exit 64 ;;
  esac
done
export BATCH_DATE
LOG="$KREDW_LOG/nightly_${BATCH_DATE//-/}.log"

q()    { psql -X -qAt -v ON_ERROR_STOP=1 "$KREDW_DSN" -c "$1"; }
log()  { echo "$(date '+%F %T') $*" | tee -a "$LOG"; }
page() { echo "$*" | $PAGER_CMD; }
last() { q "select status from etl.v_step_status where batch_date='$BATCH_DATE' and step_code='$1'"; }

busy=$(q "select batch_date from etl.batch where status='RUNNING' limit 1") || { page "kredw: cannot reach database"; exit 70; }
if [ -n "$busy" ]; then
  log "REFUSED: batch $busy is RUNNING"; page "kredw: nightly.sh refused to start, batch $busy is RUNNING"; exit 75
fi
state=$(q "select status from etl.batch where batch_date='$BATCH_DATE'")
if [ "$state" = COMPLETE ] && [ $FORCE -eq 0 ]; then log "batch $BATCH_DATE is COMPLETE, nothing to do"; exit 0; fi
q "insert into etl.batch (batch_date) values ('$BATCH_DATE') on conflict (batch_date) do update set status='RUNNING'"

run_step() {   # code retries timeout
  local code=$1 tries=$(( $2 + 1 )) tmo=$3 a id rc out rows note
  for (( a=1; a<=tries; a++ )); do
    id=$(q "insert into etl.step_run (batch_date,step_code,attempt,status,forced,run_by) values ('$BATCH_DATE','$code',$a,'RUNNING',$FORCE::int::boolean,'$WHO') returning run_id")
    log "step $code attempt $a start"
    out=$(timeout "${tmo}m" "$STEPS" "$code" 2>>"$LOG"); rc=$?
    rows=$(sed -n 's/^ROWS=//p' <<<"$out" | tail -1)
    if [ $rc -eq 0 ]; then
      q "update etl.step_run set status='SUCCESS', finished_at=clock_timestamp(), exit_code=0, rows_affected=${rows:-null} where run_id=$id"
      log "step $code SUCCESS rows=${rows:-}"
      return 0
    fi
    note=$(grep -E 'ERROR|FATAL|closed|files' "$LOG" | tail -1 | tr -d "'" | cut -c1-180)
    [ $rc -eq 124 ] && note="timeout after $tmo min"
    q "update etl.step_run set status='FAILED', finished_at=clock_timestamp(), exit_code=$rc, note='$note' where run_id=$id"
    log "step $code attempt $a FAILED rc=$rc"
    [ $a -lt $tries ] && sleep "${RETRY_WAIT:-60}"
  done
  page "kredw: $BATCH_DATE step $code FAILED rc=$rc"
  return 1
}

while IFS='|' read -r code deps onfail retries tmo <&3; do
  if [ -n "$ONLY" ]; then
    [ "$code" = "$ONLY" ] || continue
  else
    blocked=""
    for d in $deps; do [ "$(last "$d")" = SUCCESS ] || blocked="$blocked $d"; done
    if [ $FORCE -eq 0 ] && [ "$(last "$code")" = SUCCESS ]; then continue; fi
    if [ -n "$blocked" ]; then
      q "insert into etl.step_run (batch_date,step_code,status,finished_at,run_by,note) values ('$BATCH_DATE','$code','SKIPPED',clock_timestamp(),'$WHO','waiting on$blocked')"
      log "step $code SKIPPED, waiting on$blocked"; continue
    fi
  fi
  if [ -n "$ONLY" ] && [ $FORCE -eq 0 ] && [ "$(last "$code")" = SUCCESS ]; then log "step $code already SUCCESS, use -f"; continue; fi
  run_step "$code" "$retries" "$tmo" || { [ "$onfail" = STOP ] && { log "stopping at $code"; break; }; }
done 3< <(q "select step_code,depends_on,on_fail,max_retries,timeout_min from etl.step_config where enabled order by seq")

left=$(q "select count(*) from etl.step_config c left join etl.v_step_status s on s.step_code=c.step_code and s.batch_date='$BATCH_DATE' where c.enabled and s.status is distinct from 'SUCCESS'")
if [ "$left" -eq 0 ]; then
  q "update etl.batch set status='COMPLETE', closed_at=now() where batch_date='$BATCH_DATE'"; log "batch $BATCH_DATE COMPLETE"
else
  q "update etl.batch set status='INCOMPLETE' where batch_date='$BATCH_DATE'"; log "batch $BATCH_DATE INCOMPLETE, $left step(s) outstanding"; exit 1
fi
