# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## backup01-survey.txt

[Open the file](inputs/backup01-survey.txt) · text, 3 KB

```
backup01 survey
A. Collins, Mon Jan 12 2026

root@backup01:~# date; cat /etc/debian_version; timedatectl | grep zone
Mon Jan 12 10:31:07 EST 2026
12.12
                Time zone: America/New_York (EST, -0500)

root@backup01:~# df -h /srv/backups; findmnt -no FSTYPE /srv/backups
Filesystem                  Size  Used Avail Use% Mounted on
/dev/mapper/vg0-backups     1.8T  1.6T  118G  94% /srv/backups
ext4

root@backup01:~# ls -la /srv/backups
total 36
drwxr-xr-x 6 root root  4096 Jan 12 10:20 .
drwxr-xr-x 3 root root  4096 Feb 11  2021 ..
drwxr-x--- 9 root root  4096 Jan 12 02:38 fileserver
drwx------ 2 root root 16384 Feb 11  2021 lost+found
drwx------ 2 root root  4096 Jan 12 10:20 web
drwxr-x--- 2 root root  4096 Aug 17 02:51 web-old

# web/ is yours, empty, made it today. Please keep it under 60 GB.
# web-old/ is Richard's tarballs from the old host. I'll clear those out end of the month.

root@backup01:~# ls -lh /srv/backups/web-old
total 41G
-rw-r--r-- 1 root root 6.7G Jul 13  2025 wwwbackup-2025-07-13.tar.gz
-rw-r--r-- 1 root root 6.7G Jul 20 02:49 wwwbackup-2025-07-20.tar.gz
-rw-r--r-- 1 root root 6.8G Jul 27 02:50 wwwbackup-2025-07-27.tar.gz
-rw-r--r-- 1 root root 6.8G Aug  3 02:50 wwwbackup-2025-08-03.tar.gz
-rw-r--r-- 1 root root 6.8G Aug 10 02:51 wwwbackup-2025-08-10.tar.gz
-rw-r--r-- 1 root root 6.8G Aug 17 02:51 wwwbackup-2025-08-17.tar.gz

root@backup01:~# crontab -l
30 1 * * * /usr/local/sbin/fileserver-pull.sh
0 5 * * * /usr/local/sbin/offsite.sh
# off 9/2/25 AC, old host is gone
#15 2 * * 0 /root/bin/pull_site.sh

root@backup01:~# grep rsync /usr/local/sbin/offsite.sh
rsync -aH --delete --numeric-ids /srv/backups/ offsite:/data/nf/

root@backup01:~# cat /root/.ssh/config
Host web01-backup
    HostName web01.normanskillfuel.com
    Port 2222
    User webbackup
    IdentityFile /root/.ssh/webbackup_ed25519
    IdentitiesOnly yes

Host web01-deploy
    HostName web01.normanskillfuel.com
    Port 2222
    User webdeploy
    IdentityFile /root/.ssh/webdeploy_ed25519
    IdentitiesOnly yes

Host offsite
    HostName nf-offsite.adkvault.example
    User nfbackup
    IdentityFile /root/.ssh/offsite_ed25519

root@backup01:~# ssh web01-backup whoami; ssh web01-deploy whoami
webbackup
webdeploy

root@backup01:~# bash --version | head -1; rsync --version | head -1; python3 --version
GNU bash, version 5.2.15(1)-release (x86_64-pc-linux-gnu)
rsync  version 3.2.7  protocol version 31
Python 3.11.2

root@backup01:~# echo "test from backup01" | mail -s "test" webteam@normanskillfuel.com
# got it, mail works (bsd-mailx through msmtp)

root@backup01:~# getent group sudo
sudo:x:27:acollins,jbutler,paguilar,htidwell

# My own stuff lives in /usr/local/sbin with configs in /etc, same is fine for yours.
# No mariadb client on this box. Can add it if you want it, but dumps run fine over ssh.
```

## december-outage.eml

[Open the file](inputs/december-outage.eml) · email, 2 KB

```
From: Graciela Johnston <gjohnston@normanskillfuel.com>
To: Jerry Okafor <jokafor@normanskillfuel.com>
Cc: Arthur Collins <acollins@normanskillfuel.com>, Jordan Butler <jbutler@normanskillfuel.com>
Date: Wed, 10 Dec 2025 11:26:44 -0500
Subject: Re: What happened with the website yesterday

Hi Jerry,

Short version: a plugin update on the main site went bad and we had no copy of our own to go back to.

10:40 AM   I updated the contact form plugin on www. The whole main site went to a white screen. Orders and SDS were fine.
10:55 AM   Tried to put the old plugin version back. No luck, it had already changed its database tables.
11:30 AM   Called Hollis Street. All they have is a snapshot of the entire server from 1:00 AM. They can't pull one site out of it.
12:45 PM   Gave up and told them to roll the whole server back.
1:55 PM    Everything up again.

So the main site was down 3 hours and 15 minutes. Because the rollback took orders back to 1 AM too, we lost 31 delivery orders customers had put in that morning. Janice's people re-keyed all 31 from the confirmation emails by the end of the day, and Emeka held two trucks while they did it.

If we'd had last night's copy of just the main site and its database sitting here, this would have been a 15 minute fix and nobody would have lost an order. That's what I want to set up in January once the holiday rush is over. Arthur has room for it on backup01.

Two things I'd do differently next time, backups or not: put back only the site that's broken, and keep a copy of the broken version before we overwrite it. We never did find out what the plugin changed.

Graciela


> From: Jerry Okafor
> Sent: Wednesday, December 10, 2025 8:35 AM
> To: Graciela Johnston
> Subject: What happened with the website yesterday
>
> Morning. I had two customers ask me about the site being down and
> Emeka says dispatch was missing orders. Can you tell me what went
> on, and what it takes so we don't do that again in the middle of
> heating season?
>
> Jerry
```

## pull\_site.sh

[Open the file](inputs/pull_site.sh) · shell script, 1 KB

```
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
```

## web01-notes.md

[Open the file](inputs/web01-notes.md) · text, 5 KB

# web01 notes

Graciela Johnston, last updated Jan 12, 2026

web01 is our VPS at Hollis Street Hosting. Debian 12, Apache, PHP 8.2, MariaDB 10.11. All three public sites have lived here since August 23, 2025.

## The sites

| Short name | Address | What it is | Files | Database |
|---|---|---|---|---|
| main | https://www.normanskillfuel.com | WordPress. Prices, service areas, contact forms | `/var/www/normanskillfuel.com` | `nf_wp` |
| orders | https://orders.normanskillfuel.com | Our own Laravel app. Customers order deliveries and look up old tickets | `/var/www/orders` and `/srv/orders-data` | `nf_orders` |
| sds | https://sds.normanskillfuel.com | Static pages with the safety data sheet PDFs | `/var/www/sds.normanskillfuel.com` | none |

`/srv/orders-data` is outside the web root on purpose because it has customer paperwork in it. The app reaches it through two symlinks in `storage/app`. It holds:

- `tickets/` signed delivery tickets, PDF, filed by year and month. These are the only copies.
- `gauge-photos/` tank gauge pictures customers upload. File names are whatever the customer's phone called them.
- `export/` the nightly file for the dispatch system. Dispatch asks for old ones now and then.

The orders code is in Git here at the office, but `.env` isn't, and neither is `vendor/`. I'd like the backup to have everything the site needs to run without a build step.

## Stuff we don't need to keep

- `wp-content/cache/` on main. Page cache, rebuilds itself.
- `wp-content/updraft/` on main. Leftover zips from a backup plugin we turned off in September. Jerry wants to hang on to them on web01 until the spring, so don't clear them off the server, just don't bring them down.
- `storage/logs/` and `storage/framework/` on orders. Logs, sessions and compiled views. Laravel does need the empty folders to be there (`logs`, `framework/cache/data`, `framework/sessions`, `framework/views`).
- `/var/www/old-store`. The accessory shop we closed in 2024. Already archived on the file server.
- `/var/www/html`. Debian's default page.
- Let's Encrypt certificates. Certbot reissues them.

Do bring down the Apache site configs in `/etc/apache2/sites-available`. They're tiny, and I had to rewrite them from memory in August.

## Getting in from backup01

Arthur set up two accounts, both by key, both for root on backup01. The aliases are in root's ssh config on backup01 (see his survey).

- **`web01-backup`** logs in as `webbackup`. Read only. It's in the `www-data` group so it can read everything listed above, including `.env` and `wp-config.php`. Its `~/.my.cnf` has a database login that can dump both databases and nothing else.
- **`web01-deploy`** logs in as `webdeploy`. This is the one for putting things back. It can run `sudo rsync` and `sudo systemctl reload php8.2-fpm` with no password. Its `~/.my.cnf` has full rights on `nf_wp` and `nf_orders`.

Site files are a mix of `webdeploy:www-data` (code) and `www-data:www-data` (uploads, tickets, photos). If ownership comes back wrong, uploads stop working. The user and group numbers on backup01 don't match web01.

## Timing

web01's clock is on UTC. backup01 is on Eastern.

The orders export runs at 07:00 UTC, which is 2 AM here in winter and 3 AM in summer, and takes 15 to 20 minutes. It marks orders as sent in `nf_orders` and writes the file to `export/`, so the backup should start after it's done, all year round.

On backup01, the file server pull is finished by about 2:45 AM, and Arthur's offsite copy starts at 5:00 AM and takes everything under `/srv/backups`.

The first pull will be the long one. Arthur gets around 12 MB/s from web01. After that it's only what changed. Tickets and photos add about 40 MB on a busy winter day.

## After putting something back

- **main:** `cd /var/www/normanskillfuel.com && wp cache flush`, then empty `wp-content/cache/`. Check the home page and `/service-areas/`.
- **orders:** `cd /var/www/orders && php artisan optimize:clear`, then `sudo systemctl reload php8.2-fpm`. `https://orders.normanskillfuel.com/health` should say `ok`.
- **sds:** nothing to clear. Open the site and click any PDF.

Run those as `webdeploy`.

Putting back `nf_orders` drops every order placed since that backup. Call these two **before** you do it:

- Janice Delgado, customer service, ext. 231 (cell 518-555-0142). Her desk re-keys missing orders from the confirmation emails in the orders@ mailbox.
- Emeka Ellis, dispatch, ext. 214 (dispatch desk is staffed from 5 AM, 518-555-0117).

Files only, or the main site's database, doesn't need a call. For anything else, or if a restore doesn't take: me, ext. 220, cell 518-555-0168. Hollis Street support is 518-555-0190, account NF-20817.

## web01-sample.tar.gz

[Open the file](inputs/web01-sample.tar.gz) · GZ file, 41 KB

GZ file (41 KB).

## web01-survey.txt

[Open the file](inputs/web01-survey.txt) · text, 6 KB

```
web01 survey for Graciela / Jordan
A. Collins, Mon Jan 12 2026. Run as root, trimmed a bit.

root@web01:~# date; uname -sr; cat /etc/debian_version
Mon Jan 12 15:04:21 UTC 2026
Linux 6.1.0-41-amd64
12.12

root@web01:~# df -h / 
Filesystem      Size  Used Avail Use% Mounted on
/dev/vda1        79G   32G   44G  42% /

root@web01:~# du -sm /var/www/* /srv/orders-data /etc/apache2/sites-available
1       /var/www/html
11102   /var/www/normanskillfuel.com
1890    /var/www/old-store
416     /var/www/orders
243     /var/www/sds.normanskillfuel.com
9608    /srv/orders-data
1       /etc/apache2/sites-available

root@web01:~# du -m --max-depth=1 /var/www/normanskillfuel.com/wp-content
1126    /var/www/normanskillfuel.com/wp-content/cache
9       /var/www/normanskillfuel.com/wp-content/languages
1       /var/www/normanskillfuel.com/wp-content/mu-plugins
312     /var/www/normanskillfuel.com/wp-content/plugins
47      /var/www/normanskillfuel.com/wp-content/themes
3174    /var/www/normanskillfuel.com/wp-content/updraft
1       /var/www/normanskillfuel.com/wp-content/upgrade
6348    /var/www/normanskillfuel.com/wp-content/uploads
11018   /var/www/normanskillfuel.com/wp-content

root@web01:~# du -m --max-depth=1 /var/www/orders
3       /var/www/orders/app
1       /var/www/orders/bootstrap
1       /var/www/orders/config
1       /var/www/orders/database
8       /var/www/orders/public
4       /var/www/orders/resources
1       /var/www/orders/routes
301     /var/www/orders/storage
96      /var/www/orders/vendor
416     /var/www/orders

root@web01:~# du -m --max-depth=1 /var/www/orders/storage
1       /var/www/orders/storage/app
60      /var/www/orders/storage/framework
240     /var/www/orders/storage/logs
301     /var/www/orders/storage

root@web01:~# du -m --max-depth=1 /srv/orders-data
88      /srv/orders-data/export
1534    /srv/orders-data/gauge-photos
7986    /srv/orders-data/tickets
9608    /srv/orders-data

root@web01:~# ls -la /var/www/orders/storage/app
total 8
drwxrwsr-x 2 webdeploy www-data 4096 Aug 23 18:10 .
drwxrwsr-x 5 webdeploy www-data 4096 Aug 23 18:10 ..
lrwxrwxrwx 1 webdeploy www-data   43 Aug 23 18:10 gauge-photos -> ../../../../../srv/orders-data/gauge-photos
lrwxrwxrwx 1 webdeploy www-data   38 Aug 23 18:10 tickets -> ../../../../../srv/orders-data/tickets

root@web01:~# ls -l /var/www/orders/.env /var/www/normanskillfuel.com/wp-config.php
-rw-r----- 1 webdeploy www-data 3318 Nov 18 19:22 /var/www/normanskillfuel.com/wp-config.php
-rw-r----- 1 webdeploy www-data 1147 Nov 18 19:31 /var/www/orders/.env

root@web01:~# id webbackup; id webdeploy; id www-data
uid=1002(webbackup) gid=1002(webbackup) groups=1002(webbackup),33(www-data)
uid=1001(webdeploy) gid=1001(webdeploy) groups=1001(webdeploy),33(www-data)
uid=33(www-data) gid=33(www-data) groups=33(www-data)

root@web01:~# sudo -l -U webdeploy | tail -3
User webdeploy may run the following commands on web01:
    (root) NOPASSWD: /usr/bin/rsync
    (root) NOPASSWD: /usr/bin/systemctl reload php8.2-fpm

root@web01:~# rsync --version | head -1; mariadb-dump --version; php -v | head -1; wp --version --allow-root
rsync  version 3.2.7  protocol version 31
mariadb-dump from 10.11.14-MariaDB, client 10.19 for debian-linux-gnu (x86_64)
PHP 8.2.29 (cli) (built: Jul  3 2025 16:07:44) (NTS)
WP-CLI 2.12.0

root@web01:~# mariadb -t -e "SELECT table_schema AS db, engine, COUNT(*) AS tables, ROUND(SUM(data_length+index_length)/1048576) AS mb FROM information_schema.tables WHERE table_schema LIKE 'nf\_%' AND table_type='BASE TABLE' GROUP BY 1,2"
+-----------+--------+--------+------+
| db        | engine | tables | mb   |
+-----------+--------+--------+------+
| nf_orders | InnoDB |     23 | 1312 |
| nf_wp     | InnoDB |     31 |  408 |
+-----------+--------+--------+------+

root@web01:~# mariadb -t -e "SELECT trigger_schema, trigger_name, definer FROM information_schema.triggers; SELECT table_schema, table_name, definer FROM information_schema.views WHERE table_schema LIKE 'nf\_%'; SELECT COUNT(*) AS routines FROM information_schema.routines WHERE routine_schema LIKE 'nf\_%'; SELECT COUNT(*) AS events FROM information_schema.events"
+----------------+-------------------------+---------------------+
| trigger_schema | trigger_name            | definer             |
+----------------+-------------------------+---------------------+
| nf_orders      | delivery_orders_touched | webdeploy@localhost |
+----------------+-------------------------+---------------------+
+--------------+---------------+---------------------+
| table_schema | table_name    | definer             |
+--------------+---------------+---------------------+
| nf_orders    | v_open_orders | webdeploy@localhost |
+--------------+---------------+---------------------+
+----------+
| routines |
+----------+
|        0 |
+----------+
+--------+
| events |
+--------+
|      0 |
+--------+

root@web01:~# mariadb -e "SHOW GRANTS FOR webbackup@localhost; SHOW GRANTS FOR webdeploy@localhost" | sed 's/IDENTIFIED BY PASSWORD .*/IDENTIFIED BY PASSWORD .../'
Grants for webbackup@localhost
GRANT USAGE ON *.* TO `webbackup`@`localhost` IDENTIFIED BY PASSWORD ...
GRANT SELECT, LOCK TABLES, SHOW VIEW, EVENT, TRIGGER ON `nf_wp`.* TO `webbackup`@`localhost`
GRANT SELECT, LOCK TABLES, SHOW VIEW, EVENT, TRIGGER ON `nf_orders`.* TO `webbackup`@`localhost`
Grants for webdeploy@localhost
GRANT USAGE ON *.* TO `webdeploy`@`localhost` IDENTIFIED BY PASSWORD ...
GRANT ALL PRIVILEGES ON `nf_wp`.* TO `webdeploy`@`localhost`
GRANT ALL PRIVILEGES ON `nf_orders`.* TO `webdeploy`@`localhost`

# tried a dump by hand as webbackup, no errors. nf_wp took 9 sec, nf_orders 41 sec
webbackup@web01:~$ ls -l --block-size=M /tmp/*.sql.gz
-rw-r--r-- 1 webbackup webbackup 214M Jan 12 15:22 /tmp/nf_orders.sql.gz
-rw-r--r-- 1 webbackup webbackup  68M Jan 12 15:20 /tmp/nf_wp.sql.gz
webbackup@web01:~$ rm /tmp/*.sql.gz

root@web01:~# crontab -l -u www-data
# server is UTC
*/10 * * * * cd /var/www/normanskillfuel.com && wp cron event run --due-now --quiet
# dispatch export, 2am Eastern (3am in summer)
0 7 * * * cd /var/www/orders && php artisan dispatch:export >> storage/logs/export.log 2>&1

root@web01:~# a2query -s
orders.normanskillfuel.com (enabled by site administrator)
sds.normanskillfuel.com (enabled by site administrator)
www.normanskillfuel.com (enabled by site administrator)
```
