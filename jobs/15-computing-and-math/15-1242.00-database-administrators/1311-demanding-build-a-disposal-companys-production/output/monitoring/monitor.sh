#!/bin/bash
# monitor.sh   on BISTADM01, every 5 minutes. It runs there and not on BISTPG01
# because a dead server cannot tell anyone it is dead.
#
# Sends a text only for the rules marked TEXT in dba.alarm_rule (06_monitoring.sql),
# once when the trouble starts and not again until it has cleared. Everything else
# is kept for morning_email.sh.
set -u
DBHOST=${DBHOST:-BISTPG01}; DBNAME=${DBNAME:-swdprod}; DBUSER=${DBUSER:-monitor}
STATE=${STATE:-$HOME/swd_monitor}; TEXTOUT=${TEXTOUT:-/usr/local/bin/textout}
NO_ANSWER_CHECKS=2                      # two failed checks in a row = down 5 to 10 minutes
mkdir -p "$STATE"
exec 9>"$STATE/lock"; flock -n 9 || exit 0
export PGCONNECT_TIMEOUT=10 PGOPTIONS='-c statement_timeout=60000'

now() { TZ=America/Chicago date '+%a %b %d %H:%M'; }
# alarm RULE CHECKS_NEEDED MESSAGE  /  clear RULE
alarm() {
  local f="$STATE/$1" n=0; [ -f "$f.count" ] && n=$(<"$f.count"); n=$((n+1)); echo "$n" >"$f.count"
  if [ "$n" -ge "$2" ] && [ ! -f "$f.texted" ]; then
    local m="BISTINEAU DB: $3"; m=${m:0:140}
    if "$TEXTOUT" "$m"; then now >"$f.texted"; echo "$(date +%s)|$(now)|$m" >>"$STATE/texts.log"; fi
  fi
}
clear_alarm() {
  local f="$STATE/$1"
  [ -f "$f.texted" ] && echo "$(date +%s)|$(now)|cleared: $1 (text was sent $(<"$f.texted"))" >>"$STATE/texts.log"
  rm -f "$f.count" "$f.texted"
}

if [ "$(psql -X -At -h "$DBHOST" -U "$DBUSER" -d "$DBNAME" -c 'SELECT dba.can_save()' 2>"$STATE/last_error")" != t ]; then
  alarm no_answer $NO_ANSWER_CHECKS "The ticket database is not answering, so drivers cannot open tickets. Duane: check BISTPG01 now."
  exit 0
fi
clear_alarm no_answer

if ! out=$(psql -X -At -F '|' -h "$DBHOST" -U "$DBUSER" -d "$DBNAME" -v ON_ERROR_STOP=1 \
      -c "SELECT rule, in_a_row, bad, detail FROM dba.run_checks() WHERE channel = 'TEXT'" 2>"$STATE/last_error"); then
  echo "$(date +%s)|$(now)|the checks themselves failed: $(head -1 "$STATE/last_error")" >>"$STATE/check_errors.log"; exit 1
fi
while IFS='|' read -r rule need bad detail; do
  if [ "$bad" = t ]; then alarm "$rule" "$need" "$detail"; else clear_alarm "$rule"; fi
done <<<"$out"
