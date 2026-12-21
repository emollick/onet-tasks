#!/bin/bash
# STEP 15  Did the full backup finish, and are logs flowing?   Host: kr-bio-db02   ~5 min
# Usage: ./15_backup_check.sh 20261115     Backup names are in UTC: Saturday 21:00 HST carries Sunday's date.
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
WANT="${1:?date, e.g. 20261115}"
INFO="$(sudo -u postgres pgbackrest --stanza=pfg info)"; echo "$INFO"
LAST=$(grep -oP 'full backup: \K[0-9]{8}' <<<"$INFO" | tail -1)
[ "$LAST" -ge "$WANT" ] || die "newest full backup is $LAST, expected $WANT or later"
[ "$(grep -c 'full backup:' <<<"$INFO")" -ge 2 ] || die "fewer than two full backups on site"
n=$(q "SELECT count(*) FROM pg_ls_archive_statusdir() WHERE name LIKE '%.ready'"); [ "$n" -lt 50 ] || die "$n log files are waiting"
sudo -u postgres pgbackrest --stanza=pfg check
df -h /backup; ok "backup $LAST complete, logs flowing"
