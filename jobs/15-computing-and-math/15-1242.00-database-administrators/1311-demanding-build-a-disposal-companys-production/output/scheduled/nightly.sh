#!/bin/bash
# nightly.sh   on BISTPG01, user postgres, 3:30 in the morning Central, every day.
# (After the Sunday 2:00 NAS update, before the 5:30 shift change.)
#   1. copy new photos to the NAS
#   2. clear readings past their keeping time (pump/tank/battery 90 days, contract 36 months)
#   3. if the data disk is over 85%, take the oldest month of photos off the screen,
#      never one with a photo under six months old or without a checked NAS copy
#   4. count contract readings, yesterday and the nine days before
#   5. on the 12th to 20th: repack last month's contract index (saves ~2 GB a month)
#   6. Sundays: refresh photo statistics; drop monitor history over 180 days old
# Each step is logged in dba.job_log. A failed step shows up in the morning email.
# By hand:  nightly.sh      Safe to run twice.
set -u
HERE=$(cd "$(dirname "$0")" && pwd)
export DB=${DB:-swdprod} NAS=${NAS:-/mnt/nas}; DEST=${DEST:-$NAS/photo_archive}
PGDATA_DISK=${PGDATA_DISK:-/pgdata}; PHOTO_TRIM_PCT=${PHOTO_TRIM_PCT:-85}
exec 9>"/tmp/swddb_nightly.$(id -u).lock"; flock -n 9 || { echo "already running"; exit 0; }
q() { psql -X -q -At -d "$DB" -v ON_ERROR_STOP=1 "$@"; }
allok=true
step() {  # step NAME COMMAND...
  local name=$1 out ok=true; shift
  out=$("$@" 2>&1) || { ok=false; allok=false; }
  out=${out//$'\n'/ | }
  printf '%s  %-15s ok=%s  %s\n' "$(TZ=America/Chicago date '+%F %T')" "$name" "$ok" "$out"
  q -v job="$name" -v ok="$ok" -v d="${out:0:1000}" <<<"INSERT INTO dba.job_log (job, ok, detail) VALUES (:'job', :'ok', :'d');" || allok=false
}
pct() { df -B1 --output=used,avail "$PGDATA_DISK" | awk 'NR==2 {printf "%.1f", 100*$1/($1+$2)}'; }
over() { awk -v a="$1" -v b="$PHOTO_TRIM_PCT" 'BEGIN {exit !(a > b)}'; }

trim_photos() {
  local p piece month want have removed=0
  p=$(pct)
  while over "$p"; do
    IFS='|' read -r piece month < <(q -c "SELECT piece, month_start FROM dba.next_photo_month()") || true
    [ -n "${piece:-}" ] || { echo "disk at $p% but no photo month may be removed yet"; return 1; }
    # look at the NAS itself, not just our own list
    mountpoint -q "$NAS" || { echo "NAS not mounted, nothing removed"; return 1; }
    want=$(q -c "SELECT a.file_path || ' ' || a.bytes FROM $piece p JOIN dba.photo_archive a USING (photo_id)" | sort)
    have=$(cut -d/ -f1-2 <<<"$want" | sort -u | while read -r ym; do find "$DEST/$ym" -name '*.jpg' -printf '%P %s\n' | sed "s#^#$ym/#"; done | sort)
    [ -n "$want" ] && [ -z "$(comm -23 <(echo "$want") <(echo "$have"))" ] \
      || { echo "some $month photos are missing or damaged on the NAS, nothing removed"; return 1; }
    q -c "SELECT dba.remove_photo_month('$piece')" || return 1
    removed=$((removed+1)); piece=''; sleep "${TRIM_PAUSE:-5}"; p=$(pct)
  done
  echo "disk at $p%, $removed month(s) removed"
}

repack() {
  local d piece; d=$(TZ=America/Chicago date +%-d)
  [ "${FORCE_REPACK:-}" ] || { [ "$d" -ge 12 ] && [ "$d" -le 20 ]; } || { echo "not due"; return 0; }
  # leave it for tomorrow if files are not reaching the NAS: this writes about 2 GB of them
  [ "$(q -c "SELECT count(*) FROM pg_ls_archive_statusdir() WHERE name LIKE '%.ready'")" -lt 20 ] || { echo "waiting for the NAS to catch up"; return 0; }
  q -c "SELECT format('DROP INDEX IF EXISTS %s', indexrelid::regclass) FROM pg_index WHERE NOT indisvalid AND indexrelid::regclass::text ~ '_ccnew' " | q || return 1
  piece=$(q -c "SELECT i.indexrelid::regclass FROM dba.month_piece m JOIN pg_index i ON i.indrelid = m.piece AND i.indisprimary
                JOIN pg_class c ON c.oid = i.indexrelid
                WHERE m.kind = 'contract' AND m.has_rows AND m.month_end + 11 <= (now() AT TIME ZONE 'America/Chicago')::date
                  AND NOT coalesce(c.reloptions @> '{fillfactor=100}', false) ORDER BY m.month_start LIMIT 1")
  [ -n "$piece" ] || { echo "already done"; return 0; }
  q -c "ALTER INDEX $piece SET (fillfactor = 100)" || return 1
  if q -c "REINDEX INDEX CONCURRENTLY $piece"; then echo "repacked $piece"
  else q -c "ALTER INDEX $piece RESET (fillfactor)"; return 1; fi
}

step "photo copy"      "$HERE/photo_copy.sh"
step "clear old data"  q -c "SELECT dba.expire_readings()"
step "photo trim"      trim_photos
step "contract count"  q -c "SELECT dba.count_contract_readings()"
step "index repack"    repack
if [ "$(TZ=America/Chicago date +%u)" = 7 ]; then
  step "weekly tidy"   q -c "ANALYZE ticket_photo" \
                         -c "DELETE FROM dba.check_history WHERE checked_at < now() - interval '180 days'" \
                         -c "DELETE FROM dba.job_log WHERE finished_at < now() - interval '2 years'"
fi
$allok && q -c "INSERT INTO dba.job_log (job, ok, detail) VALUES ('nightly', true, 'all steps done')"
$allok
