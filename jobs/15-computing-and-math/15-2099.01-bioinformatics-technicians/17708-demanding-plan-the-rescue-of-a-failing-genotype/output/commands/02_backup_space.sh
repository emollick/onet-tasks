#!/bin/bash
# STEP 02  Make room on /backup so log archiving restarts.   Host: kr-bio-db02     ~45 min
# Removes: the failed 8 Nov backup (never completed) and the two oldest full backups, 11 and 18 Oct.
# Keeps:   the two most recent completed full backups, 25 Oct and 1 Nov (Schedule HD-07 clause 5.2).
. "$(dirname "$0")/common.sh"
need_host kr-bio-db02
CONF="${BR_CONF:-/etc/pgbackrest/pgbackrest.conf}"; REPO="${BR_REPO:-/backup}"; BAD=20261108-070003F
br() { sudo -u postgres pgbackrest --stanza=pfg "$@"; }

say "Completed backups now"
INFO="$(br info)"; echo "$INFO"
for b in 20261025-070004F 20261101-070004F; do grep -q "full backup: $b" <<<"$INFO" || die "backup $b is missing: nothing may be deleted"; done
grep -q "$BAD" <<<"$INFO" && die "$BAD is listed as a completed backup. It should not be. Call Aisha"
pgrep -f 'pgbackrest.* backup' >/dev/null && die "a backup is running: wait for it to end"

confirm DELETE "Delete failed backup $BAD and full backups 20261011 and 20261018?"
# The failed one goes first: pgbackrest needs a little free space before it can expire anything.
[ -d "$REPO/backup/pfg/$BAD" ] && sudo -u postgres rm -rf -- "$REPO/backup/pfg/$BAD"
ok "failed backup removed, $(free_gib "$REPO") GiB free"

cp -p "$CONF" "$CONF.before_20261113"
sed -i 's/^repo1-retention-full=.*/repo1-retention-full=2/' "$CONF"
grep -q '^repo1-retention-archive=' "$CONF" || sed -i '/^repo1-retention-full=/a repo1-retention-archive=1' "$CONF"
grep '^repo1-retention' "$CONF"
br expire
say "Completed backups kept"; br info | grep -E 'full backup|wal archive'
[ "$(br info | grep -c 'full backup:')" -ge 2 ] || die "fewer than two full backups left: call Aisha now"

say "Waiting for the log backlog to clear (626 files on 12 Nov)"
for i in $(seq 1 "${TRIES:-90}"); do
  n=$(q "SELECT count(*) FROM pg_ls_archive_statusdir() WHERE name LIKE '%.ready'")
  say "$n files waiting, $(free_gib "$REPO") GiB free on /backup"
  [ "$n" -le 2 ] && break; sleep "${NAP:-60}"
done
[ "$n" -le 2 ] || die "backlog not cleared in 90 min. Archiving may just be slow: if the count is falling, wait and run 'pgbackrest --stanza=pfg check'. If it is not falling, call Aisha"
br check
ok "archiving works again. Recovery to any moment since the 1 Nov backup is possible from now"
