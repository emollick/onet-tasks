#!/bin/bash
# morning_email.sh   on BISTADM01. Cron starts it every hour; it sends only in the
# 6 o'clock hour Central, so it is right summer and winter whatever clock the box keeps.
# It goes out EVERY day, all clear or not. If it does not arrive, that is the alarm:
# BISTADM01 itself is down and nobody is watching.      Test:  morning_email.sh now
set -u
[ "$(TZ=America/Chicago date +%H)" = 06 ] || [ "${1:-}" = now ] || exit 0
DBHOST=${DBHOST:-BISTPG01}; DBNAME=${DBNAME:-swdprod}; DBUSER=${DBUSER:-monitor}
STATE=${STATE:-$HOME/swd_monitor}; MAILOUT=${MAILOUT:-/usr/local/bin/mailout}; COPIES=${COPIES:-$HOME/ticket_copies}
export PGCONNECT_TIMEOUT=10 PGOPTIONS='-c statement_timeout=120000'
mkdir -p "$STATE"; since=$(( $(date +%s) - 86400 ))

report=$(psql -X -At -h "$DBHOST" -U "$DBUSER" -d "$DBNAME" -v ON_ERROR_STOP=1 -c 'SELECT * FROM dba.morning_report()' 2>&1) \
  || report="! The database did not answer this morning: ${report%%$'\n'*}"
last_texts=$(awk -F'|' -v s="$since" '$1 >= s {print "  " $2 "  " $3}' "$STATE/texts.log" 2>/dev/null)
errs=$(awk -F'|' -v s="$since" '$1 >= s' "$STATE/check_errors.log" 2>/dev/null | tail -1 | cut -d'|' -f2-)
[ -n "$errs" ] && report="! The monitor had trouble: $errs"$'\n'"$report"
if [ -z "$(find "$COPIES/tickets_latest.csv" -mmin -30 2>/dev/null)" ]; then
  report="! The five-minute ticket copy on BISTADM01 is not running."$'\n'"$report"; fi

n=$(grep -c '^!' <<<"$report")
case $n in 0) subject="Bistineau database: all clear";; 1) subject="Bistineau database: 1 thing to look at";;
           *) subject="Bistineau database: $n things to look at";; esac
{ if [ "$n" -gt 0 ]; then echo "TO LOOK AT"; grep '^!' <<<"$report" | sed 's/^! /  - /'; echo; fi
  echo "TEXTS IN THE LAST 24 HOURS"; echo "${last_texts:-  none}"; echo
  echo "THE NUMBERS"; grep -v '^!' <<<"$report" | sed 's/^/  /'
} | "$MAILOUT" "$subject"
