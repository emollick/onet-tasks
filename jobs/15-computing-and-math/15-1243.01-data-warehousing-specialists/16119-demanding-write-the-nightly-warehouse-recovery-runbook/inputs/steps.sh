#!/bin/bash
# steps.sh CODE - one function per warehouse step, called by nightly.sh with BATCH_DATE set
# Last line of output is ROWS=n, nightly.sh logs it.
set -u -o pipefail
. "${KREDW_ENV:-/etc/kredw/kredw.env}"
YMD=${BATCH_DATE//-/}
IN="$KREDW_DATA/inbound"; ARC="$KREDW_DATA/archive"; OUT="$KREDW_DATA/outbound"
SQL="psql -X -qAt -v ON_ERROR_STOP=1 $KREDW_DSN"
fn() { local n; n=$($SQL -c "select $1") || return 3; echo "ROWS=$n"; }

step_010() { echo "ROWS=1"; }        # batch row is opened by nightly.sh; kept so the numbering holds

step_020() {                         # ComEd 867 interval files from GridBridge
  local want have i
  mkdir -p "$IN" "$ARC/$YMD"
  for i in $(seq 1 "${POLL_MAX:-12}"); do
    printf 'lcd %s\ncd /outbound/KRE\n-get COMED_867I_%s.manifest\n-get COMED_867I_%s_*.csv\n' "$IN" "$YMD" "$YMD" | sftp -q -b - "$GRIDBRIDGE" >&2
    want=$(sed -n 's/^files=//p' "$IN/COMED_867I_$YMD.manifest" 2>/dev/null)
    have=$(ls "$IN"/COMED_867I_"$YMD"_*.csv 2>/dev/null | wc -l)
    [ -n "$want" ] && [ "$have" -eq "$want" ] && { echo "ROWS=$have"; return 0; }
    sleep "${POLL_WAIT:-300}"
  done
  echo "files: have $have, manifest says ${want:-nothing}" >&2; return 4
}

step_030() {                         # files to stg.interval_raw
  local f b n
  $SQL -c "truncate stg.interval_raw" || return 3
  for f in "$IN"/COMED_867I_"$YMD"_*.csv; do
    [ -e "$f" ] || continue
    b=$(basename "$f")
    if [ -n "$($SQL -c "select 1 from etl.file_registry where file_name='$b'")" ]; then
      echo "$b already registered, not loaded" >&2; mv "$f" "$ARC/$YMD/"; continue
    fi
    $SQL -c "\copy stg.interval_raw from '$f' with (format csv, header true)" || return 3
    n=$(( $(wc -l < "$f") - 1 ))
    $SQL -c "insert into etl.file_registry (file_name,batch_date,row_count) values ('$b','$BATCH_DATE',$n)" || return 3
    mv "$f" "$ARC/$YMD/"
  done
  echo "ROWS=$($SQL -c 'select count(*) from stg.interval_raw')"
}

step_040() { fn "stg.snap_crm()"; }
step_050() { fn "dw.load_dim_account('$BATCH_DATE')"; }
step_060() { fn "dw.load_fact_interval('$BATCH_DATE')"; }
step_070() { local n; n=$($SQL -c "call etl.load_lmp('$BATCH_DATE')") || return 3; echo "ROWS=$n"; }
step_080() { fn "dw.load_weather('$BATCH_DATE')"; }
step_090() { fn "mart.load_exposure('$BATCH_DATE')"; }

step_100() {                         # daily totals per account
  psql -X -q "$KREDW_DSN" <<SQL
\set d '$BATCH_DATE'
DELETE FROM mart.agg_daily WHERE usage_date = :'d';
INSERT INTO mart.agg_daily (usage_date, account_key, account_no, kwh, peak_kwh)
SELECT usage_date, min(account_key), account_no, sum(kwh), max(kwh)
  FROM dw.fact_interval_usage
 WHERE usage_date = :'d'
 GROUP BY usage_date, account_no;
\echo ROWS=:ROW_COUNT
SQL
}

step_110() { fn "mart.load_mtd('$BATCH_DATE')"; }
step_120() { fn "mart.build_forecast('$BATCH_DATE')"; }

step_130() {                         # forecast to the supply desk share
  local f="$OUT/KRE_LOADFCST_CURRENT.csv" t
  t=$(date -d "$BATCH_DATE +2 days" +%F)
  $SQL -c "\copy (select target_date, hour_no, mwh from mart.load_forecast where target_date='$t' order by hour_no) to '$f' with (format csv, header true)" || return 3
  cp "$f" "$SUPPLY_SHARE/KRE_LOADFCST_CURRENT.csv" || return 5
  echo "ROWS=$(( $(wc -l < "$f") - 1 ))"
}

step_140() { fn "mart.build_billing_export('$BATCH_DATE')"; }

step_150() {                         # billing file to Ledgerline
  local c f
  c=$($SQL -c "select max(control_no) from mart.billing_export_hdr where batch_date='$BATCH_DATE'") || return 3
  [ -n "$c" ] || { echo "ERROR no billing export for $BATCH_DATE" >&2; return 6; }
  f="$OUT/KRE_USAGE_$c.csv"
  $SQL -c "\copy (select control_no, account_no, usage_date, kwh from mart.billing_export_dtl where control_no=$c order by account_no, usage_date) to '$f' with (format csv, header true)" || return 3
  printf 'cd /in/KRE\nput %s\n' "$f" | sftp -q -b - "$LEDGERLINE" >&2 || return 5
  $SQL -c "update mart.billing_export_hdr set sent_at=now() where control_no=$c" || return 3
  echo "ROWS=$(( $(wc -l < "$f") - 1 ))"
}

step_160() {
  $SQL -c "refresh materialized view mart.mv_mtd_dashboard" && $SQL -c "refresh materialized view mart.mv_exposure" || return 3
  echo "ROWS=2"
}

step_170() {                         # archive folders and logs
  local d cut n=0
  cut=$(date -d "$BATCH_DATE -14 days" +%Y%m%d)
  for d in "$ARC"/2*; do
    [ -d "$d" ] && [[ "$(basename "$d")" < "$cut" ]] && { rm -rf "$d"; n=$((n+1)); }
  done
  find "$KREDW_LOG" -name 'nightly_*.log' -mtime +60 -delete
  echo "ROWS=$n"
}

"step_$1"
