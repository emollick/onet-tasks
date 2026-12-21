#!/bin/bash
# backup_hangman.sh - nightly snapshot of hangman to the backup NAS
# 2021-03-09 cowens  first version
# 2022-11-14 cowens  add genolims dump, LIMS is on postgres now
# 2024-02-06 aray    exclude file, keep 30 days instead of 60
# runs from root's crontab
#
# restore = just copy the file back out of the dated folder

. /etc/backup_hangman.conf

TODAY=$(date +%F)
LAST=$(ls -1 $DEST | grep '^20' | grep -v $TODAY | tail -1)

echo "==== $(date) starting backup to $DEST/$TODAY (last: $LAST)"
mkdir -p $DEST/$TODAY/db

# LIMS database first
sudo -u postgres $PGBIN/pg_dump $PGDB | gzip > $DEST/$TODAY/db/${PGDB}_$TODAY.sql.gz
echo "-- $PGDB dump done"

# files. anything unchanged since the last snapshot is hard linked, not copied
for SRC in $SOURCES; do
    echo "-- $SRC"
    mkdir -p $DEST/$TODAY$SRC
    rsync -aH --stats --exclude-from=$EXCLUDES \
        --link-dest=$DEST/$LAST$SRC \
        $SRC/ $DEST/$TODAY$SRC/
done

# drop old ones
find $DEST -maxdepth 1 -type d -name '20*' -mtime +$KEEP_DAYS -exec rm -rf {} \;

echo "==== $(date) finished"
df -h $DEST | mail -s "hangman backup $TODAY OK" $MAILTO
