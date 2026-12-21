#!/bin/bash
# nightly-backup.sh    Shilshole Choral Editions, for vps-sea3-0122
# Replaces backup/nightly.sh (N. Rice, 2024-2025).
#
# INSTALL (Sunday, once the shop is running on the new server):
#     sudo bash nightly-backup.sh --install
#   copies itself to /usr/local/sbin/shilshole-nightly, writes the timetable
#   (2:15 a.m. Pacific, half an hour before the office PC collects), takes the
#   first backup and tests it. "BACKUP OK" at the end is the sign that it worked.
#
# RUN BY HAND:   sudo shilshole-nightly
#
# WHAT IT LEAVES in /srv/www/shilshole/backup, for the office PC to collect:
#   site-YYYYMMDD.tar.gz     every night, complete in itself: database, settings (.env),
#                            program, scores, covers, previews, newsletters, and the nginx,
#                            cron and supervisor files. Not the recordings.
#   tracks-YYYYMMDD.tar.gz   the recordings, only on a night when one has changed. The
#                            newest is always kept. The office needs it together with the
#                            newest site- file.
#   LAST-RESULT.txt          OK or FAILED, with the last order number.
#
# HOW IT DIFFERS FROM THE OLD SCRIPT
#   - The database is copied by SQLite's own backup command while the shop runs. The old
#     script copied database.sqlite and, five minutes later, database.sqlite-wal. On June 10
#     the shop tidied its database between the two and the pair no longer matched.
#   - It includes .env, the paid files in app/private and the server settings. The old one
#     did not, so nothing it made could have put the shop back.
#   - Every archive is whole. The old one took "files newer than last night", which misses
#     a file uploaded with an older date on it, and brings deleted files back.
#   - An error stops it, is written down, and leaves the older archives alone.
#
# LEFT OUT ON PURPOSE: vendor/ and storage/framework/ (the software makes them again), logs,
#   customer exports, files of withdrawn editions, and any .php file in an upload folder.
set -Eeuo pipefail
export LC_ALL=C.UTF-8 PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin:/sbin:/bin
umask 027

ROOT=/srv/www/shilshole
OUT=$ROOT/backup
KEEP_DAYS=14                      # on this server. The office deletes after 35 days.
GROUP=shilshole                   # the login the office PC uses
LOG=$OUT/nightly.log
STORE=$ROOT/shared/storage/app
DAY=$(TZ=America/Los_Angeles date +%Y%m%d)
NAME=site-$DAY

[ "$(id -u)" = 0 ] || { echo "Run this with sudo."; exit 1; }
[ -f "$ROOT/shared/database/database.sqlite" ] || { echo "No shop database under $ROOT. Nothing was done."; exit 1; }
install -d -o root -g "$GROUP" -m 750 "$OUT"

say() { echo "$(date -u +'%Y-%m-%d %H:%M:%SZ') $*" >>"$LOG"; [ -t 1 ] && echo "$*" || true; }
result() { printf '%s\n' "$@" >"$OUT/.result"; chgrp "$GROUP" "$OUT/.result"; chmod 640 "$OUT/.result"; mv -f "$OUT/.result" "$OUT/LAST-RESULT.txt"; }
fail() {
    trap - ERR
    say "FAILED: $*"; logger -t shilshole-nightly -p user.err "FAILED: $*" 2>/dev/null || true
    result "FAILED  $DAY" "$*" "The older archives are untouched. Log: $LOG"
    echo "BACKUP FAILED: $*" >&2; exit 1
}
trap 'fail "line $LINENO: $BASH_COMMAND"' ERR

# ------------------------------------------------------------------- --install
if [ "${1:-}" = --install ]; then
    for t in sqlite3 php tar gzip sha256sum flock; do command -v $t >/dev/null || { echo "$t is not installed on this server."; exit 1; }; done
    [ "$(readlink -f "$0")" = /usr/local/sbin/shilshole-nightly ] || install -o root -g root -m 755 "$0" /usr/local/sbin/shilshole-nightly
    # cron uses the server's own clock. 9:15 UTC is 2:15 a.m. in summer and 1:15 in winter.
    case "$(date +%Z)" in PDT|PST) at="15 2";; UTC|GMT) at="15 9";; *) echo "The server clock is set to $(date +%Z), which was not expected."; exit 1;; esac
    printf '%s\n' '# Nightly copy of the web shop. See /usr/local/sbin/shilshole-nightly' "$at * * * root /usr/local/sbin/shilshole-nightly" >/etc/cron.d/shilshole-backup
    chmod 644 /etc/cron.d/shilshole-backup
    echo "Installed. Timetable: $at ($(date +%Z)), every night. Taking the first backup now ..."
    exec /usr/local/sbin/shilshole-nightly
fi

# ----------------------------------------------------------------- the backup
exec 9>"$OUT/.lock"; flock -n 9 || fail "another backup is still running"
renice -n 19 $$ >/dev/null 2>&1 || true; ionice -c3 -p $$ 2>/dev/null || true
say "start"
find "$OUT" -maxdepth 1 -name '.stage.*' -mtime +0 -exec rm -rf {} +
STAGE=$(mktemp -d "$OUT/.stage.XXXXXX"); trap 'rm -rf "$STAGE"' EXIT
S=$STAGE/$NAME; install -d "$S/site/shared/database" "$S/site/shared/storage/app" "$S/server-config"
WARN=0; warn() { WARN=$((WARN+1)); say "WARNING: $*"; echo "WARNING: $*" >>"$STAGE/warnings"; }

free=$(df -Pk "$OUT" | awk 'NR==2{print $4}')
need=$(( $(du -sk "$STORE" | cut -f1) * 2 + 200000 ))
[ "$free" -gt "$need" ] || fail "not enough disk space: $((free/1024)) MB free, $((need/1024)) MB wanted"

# 1. Database: a consistent copy of the running database, then tested.
DB=$S/site/shared/database/database.sqlite
sqlite3 "$ROOT/shared/database/database.sqlite" ".timeout 30000" ".backup '$DB'"
sqlite3 "$DB" 'PRAGMA journal_mode=DELETE' >/dev/null
[ "$(sqlite3 "$DB" 'PRAGMA integrity_check')" = ok ] || fail "the copy of the database did not pass its test"
q() { sqlite3 -separator $'\t' "$DB" "$1"; }
LAST=$(q "SELECT number FROM orders ORDER BY id DESC LIMIT 1"); ORDERS=$(q "SELECT count(*) FROM orders")
[ "$ORDERS" -gt 0 ] || fail "the copy of the database has no orders in it"
say "database: $ORDERS orders, last $LAST"

# 2. Settings. Without APP_KEY the customers' tax numbers can never be read again.
[ -s "$ROOT/shared/.env" ] && grep -q '^APP_KEY=.\{20,\}' "$ROOT/shared/.env" || fail "shared/.env is missing or has no APP_KEY"
cp -p "$ROOT/shared/.env" "$S/site/shared/.env"

# 3. The program: the release that "current" points to, under its own name.
REL=$(readlink -f "$ROOT/current"); [ -f "$REL/artisan" ] || fail "\"current\" does not lead to a release"
[ -s "$REL/public/build/manifest.json" ] || fail "public/build is missing from the release"
install -d "$S/site/releases/$(basename "$REL")"
tar -C "$REL" --exclude=./vendor --exclude='./bootstrap/cache/*.php' --exclude=./node_modules --exclude=./storage --exclude=./public/storage --exclude=./.env -cf - . |
    tar -C "$S/site/releases/$(basename "$REL")" -xpf -
echo "releases/$(basename "$REL")" >"$S/site/CURRENT.txt"

# 4. Uploaded files. Withdrawn editions are left out: we may not keep copies of them.
q "SELECT CASE disk WHEN 'public' THEN 'public/' ELSE 'private/' END || path FROM edition_files f JOIN editions e ON e.id = f.edition_id WHERE e.status = 'withdrawn'" |
    sed 's#^#./#' >"$STAGE/withdrawn"
q "SELECT CASE disk WHEN 'public' THEN 'public/' ELSE 'private/' END || path FROM edition_files f JOIN editions e ON e.id = f.edition_id WHERE e.status <> 'withdrawn' ORDER BY 1" >"$STAGE/wanted"
(cd "$STORE" && find . -type f -not -path './private/exports/*' -not -path './private/tracks/*' -not -iname '*.php*' -not -iname '*.phtml' -not -iname '*.phar' | { grep -vxFf "$STAGE/withdrawn" || true; } | sort) >"$STAGE/files"
tar -C "$STORE" --no-recursion --verbatim-files-from -T "$STAGE/files" -cf - | tar -C "$S/site/shared/storage/app" -xpf -
while IFS= read -r f; do warn "program file in an upload folder: ${f#"$ROOT"/}. Somebody may have broken in. Not copied."
done < <(find "$STORE" "$ROOT/shared/storage/logs" -type f \( -iname '*.php*' -o -iname '*.phtml' -o -iname '*.phar' \))
while IFS= read -r f; do [ -f "$STORE/$f" ] || warn "the shop lists a file that is not on the server: $f"; done <"$STAGE/wanted"
while IFS= read -r a; do warn "shop administrator added in the last 7 days: $a"
done < <(q "SELECT email FROM users WHERE is_admin = 1 AND is_active = 1 AND created_at > datetime('now','-7 days')")

# 5. Server settings that live outside the account.
for f in /etc/nginx/sites-available/shilshole.conf /etc/cron.d/shilshole /etc/cron.d/shilshole-backup /etc/supervisor/conf.d/shilshole-worker.conf; do
    if [ -f "$f" ]; then cp -p "$f" "$S/server-config/$(echo "${f#/}" | tr / _)"; else warn "$f is not on the server"; fi
done

# 6. Recordings: a new archive only when a recording has been added, changed or removed.
(cd "$STORE" && { [ ! -d private/tracks ] || find ./private/tracks -type f -name '*.mp3'; } | { grep -vxFf "$STAGE/withdrawn" || true; } | sort | tr '\n' '\0' | xargs -0 -r sha256sum) >"$STAGE/tracks.sha256"
cp "$STAGE/tracks.sha256" "$S/TRACKS-SHA256.txt"
T=$(ls -1 "$OUT"/tracks-*.tar.gz 2>/dev/null | tail -1 || true)
if [ ! -s "$STAGE/tracks.sha256" ]; then T=; warn "there are no recordings on the server"
elif [ -z "$T" ] || ! cmp -s "$STAGE/tracks.sha256" "$OUT/.tracks.sha256"; then
    T=$OUT/tracks-$DAY.tar.gz
    cut -c67- "$STAGE/tracks.sha256" >"$STAGE/tracklist"
    tar -C "$STORE" --no-recursion --verbatim-files-from -T "$STAGE/tracklist" --transform "s,^\./,tracks-$DAY/site/shared/storage/app/," -cf - | gzip -1 >"$STAGE/tracks.tar.gz"
    [ "$(tar -tzf "$STAGE/tracks.tar.gz" | wc -l)" = "$(wc -l <"$STAGE/tracklist")" ] || fail "the archive of recordings is not complete"
    chgrp "$GROUP" "$STAGE/tracks.tar.gz"; mv -f "$STAGE/tracks.tar.gz" "$T"; cp "$STAGE/tracks.sha256" "$OUT/.tracks.sha256"
    find "$OUT" -maxdepth 1 -name 'tracks-*.tar.gz' ! -name "$(basename "$T")" -delete
    say "recordings: $(wc -l <"$STAGE/tracklist") files, new archive $(basename "$T")"
else say "recordings: no change since $(basename "$T")"; fi

# 7. Contents list, archive, test.
[ -f "$STAGE/warnings" ] && cp "$STAGE/warnings" "$S/WARNINGS.txt"
{ echo "Shilshole web shop, nightly copy of $DAY"; echo "Orders: $ORDERS, last $LAST"; echo "Release: $(basename "$REL")"; echo "Recordings are in: ${T:+$(basename "$T")}"
  echo "To unpack on Windows, keep the .tar.gz as it is: three pairs of covers differ only in capital letters."; } >"$S/README.txt"
(cd "$S" && find . -type f ! -name SHA256SUMS.txt -printf '%P\0' | sort -z | xargs -0 sha256sum >SHA256SUMS.txt)
tar -C "$STAGE" -cf - "$NAME" | gzip -6 >"$STAGE/$NAME.tar.gz"
mkdir "$STAGE/test"; tar -C "$STAGE/test" -xzf "$STAGE/$NAME.tar.gz"
(cd "$STAGE/test/$NAME" && sha256sum -c --quiet SHA256SUMS.txt >/dev/null) || fail "the finished archive did not pass its test"
[ "$(sqlite3 "$STAGE/test/$NAME/site/shared/database/database.sqlite" 'SELECT count(*) FROM orders')" = "$ORDERS" ] || fail "the database in the finished archive is not right"
chgrp "$GROUP" "$STAGE/$NAME.tar.gz"; mv -f "$STAGE/$NAME.tar.gz" "$OUT/$NAME.tar.gz"
say "$NAME.tar.gz $(stat -c %s "$OUT/$NAME.tar.gz") bytes, tested"

# 8. Only now, with a good new copy in place, remove old ones.
find "$OUT" -maxdepth 1 -name 'site-*.tar.gz' -mtime "+$KEEP_DAYS" ! -name "$NAME.tar.gz" -delete
chgrp "$GROUP" "$LOG"; chmod 640 "$LOG"
result "OK  $DAY" "$ORDERS orders, last order $LAST" "$NAME.tar.gz ${T:+and $(basename "$T")}" "Warnings: $WARN (listed in WARNINGS.txt inside the archive)"
say "finished"
echo "BACKUP OK   $NAME.tar.gz, $ORDERS orders, last order $LAST, warnings: $WARN"
