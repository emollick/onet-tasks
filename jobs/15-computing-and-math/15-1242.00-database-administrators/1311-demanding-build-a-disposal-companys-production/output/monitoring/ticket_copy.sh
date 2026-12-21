#!/bin/bash
# ticket_copy.sh   on BISTADM01, every 5 minutes.
# Keeps the last three days of tickets on a second machine. The files going to the NAS
# already hold loss to about 5 minutes; this covers the times the NAS is not there:
# its Sunday 2:00 update, or a weekend like June 13-15.
# Keeps the latest copy and one for each hour of the last day. To use one: ticket_restore.sql
set -u
DBHOST=${DBHOST:-BISTPG01}; DBNAME=${DBNAME:-swdprod}; DBUSER=${DBUSER:-monitor}; COPIES=${COPIES:-$HOME/ticket_copies}
mkdir -p "$COPIES"; umask 077
export PGCONNECT_TIMEOUT=10 PGOPTIONS='-c statement_timeout=60000'
tmp="$COPIES/.new.$$"; trap 'rm -f "$tmp"' EXIT
psql -X -q -h "$DBHOST" -U "$DBUSER" -d "$DBNAME" -v ON_ERROR_STOP=1 \
     -c 'COPY (SELECT * FROM dba.recent_tickets()) TO STDOUT WITH (FORMAT csv, HEADER)' >"$tmp" || exit 1
[ -s "$tmp" ] || exit 1
cp "$tmp" "$COPIES/tickets_hour_$(date -u +%H).csv"
mv "$tmp" "$COPIES/tickets_latest.csv"
