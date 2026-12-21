#!/bin/bash
# pull_site.sh - weekly copy of the web site to backup01
# R. Sorensen 3/14/2021
# 6/2/2022 RS - added orders db
# 11/9/2023 RS - keep 6, was filling the disk

HOST=nfuel@cp14.easternhost.example
DEST=/srv/backups/web-old
D=`date +%Y-%m-%d`

cd $DEST
mkdir tmp
scp -r $HOST:public_html tmp/
scp -r $HOST:orders tmp/

# dbs
ssh $HOST "mysqldump -u nfuel_bk -p'XXXXXXXX' nfuel_wp" > tmp/wp.sql
ssh $HOST "mysqldump -u nfuel_bk -p'XXXXXXXX' nfuel_orders" > tmp/orders.sql

tar czf wwwbackup-$D.tar.gz tmp
rm -rf tmp

# keep newest 6
ls -t wwwbackup-*.tar.gz | tail -n +7 | xargs rm -f

# to restore: untar and scp it back up, import the sql in phpMyAdmin
