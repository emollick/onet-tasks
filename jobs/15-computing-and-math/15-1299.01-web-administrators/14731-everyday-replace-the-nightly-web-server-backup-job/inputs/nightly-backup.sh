#!/bin/bash
# nightly backup - web01
# T. Bergstrom  3/2022
#  8/2022 TB  added members
#  9/2023 TB  NAS path changed, was /mnt/nas/web
DEST=/mnt/nas-web/backups
D=$(date +%F)
DBPW='xxxxxxxx'     # blanked in this copy

echo "=== $D start $(date +%T)"

cd /srv/www
for S in www members fair2021; do
  echo "$(date +%T) files $S"
  tar czf $DEST/$S-$D.tar.gz $S
done

for DB in smbc_wp smbc_members smbc_fair2021; do
  echo "$(date +%T) db $DB"
  mysqldump -u root -p"$DBPW" $DB | gzip > $DEST/$DB-$D.sql.gz
done

# TODO nginx conf + certs

find $DEST -name '*.gz' -mtime +14 -delete

du -m $DEST/*-$D.*
echo "=== $D backup complete $(date +%T)"
