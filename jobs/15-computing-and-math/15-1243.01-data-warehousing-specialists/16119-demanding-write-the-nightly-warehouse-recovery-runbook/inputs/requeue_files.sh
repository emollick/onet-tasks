#!/bin/bash
# requeue_files.sh YYYY-MM-DD - put a day's ComEd files back in inbound from the archive
set -u
. "${KREDW_ENV:-/etc/kredw/kredw.env}"
[ $# -eq 1 ] || { echo "usage: requeue_files.sh YYYY-MM-DD"; exit 64; }
YMD=${1//-/}; n=0
[ -d "$KREDW_DATA/archive/$YMD" ] || { echo "no archive folder for $1"; exit 1; }
for f in "$KREDW_DATA/archive/$YMD"/COMED_867I_"$YMD"_*.csv; do
  [ -e "$f" ] && mv "$f" "$KREDW_DATA/inbound/" && n=$((n+1))
done
echo "$n file(s) moved to inbound"
