#!/bin/bash
# backup_nightly.sh  -  D. Peters, 2024-11-08, last touched 2025-11-19
# cron calls this twice a night as root:   files  (22:30)  and   db  (02:15)
# the office NAS pulls /backup at 04:00

DEST=/backup/startline
APP=/var/www/startline
DAY=$(date +%F)
LOG=/var/log/startline_backup.log

say() { echo "$(date '+%F %T %z') $*" >> "$LOG"; }

mkdir -p "$DEST"

case "$1" in

files)
    say "files: start"
    tar -czf "$DEST/startline_code_$DAY.tar.gz" --exclude=storage --exclude=.git -C /var/www startline

    cd "$APP" || exit 1
    tar -cf "$DEST/waivers_$DAY.tar" storage/waivers
    tar -tvf "$DEST/waivers_$DAY.tar" > "$DEST/waivers_$DAY.lst"
    tar -czf "$DEST/docs_results_$DAY.tar.gz" storage/docs storage/results storage/chipreads
    rsync -a storage/photos/original/ "$DEST/photos_original/"

    {
        echo "storage usage  $(date '+%F %T %z')"
        echo
        printf '%15s %8s  %s\n' bytes files path
        /usr/local/sbin/usage_table "$APP"
    } > "$DEST/storage_usage_$DAY.txt"
    say "files: done"
    ;;

db)
    say "db: start"
    mysqldump --defaults-extra-file=/root/.my.cnf \
        --single-transaction --quick --net-buffer-length=16384 \
        --databases startline > "$DEST/startline_db_$DAY.sql"
    say "db: done, $(stat -c %s "$DEST/startline_db_$DAY.sql") bytes"

    # two weeks is plenty
    find "$DEST" -maxdepth 1 -type f -mtime +14 -delete
    ;;

*)
    echo "usage: $0 files|db" >&2
    exit 2
    ;;
esac
