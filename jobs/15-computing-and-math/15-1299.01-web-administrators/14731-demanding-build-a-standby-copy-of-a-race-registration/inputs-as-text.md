# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Dome\_30K\_what\_we\_need.eml

[Open the file](inputs/Dome_30K_what_we_need.eml) · email, 2 KB

```
From: Edward Stewart <edward@bellvuedometrailrunners.org>
To: Judith Scott <judith@soapstonetiming.com>
Cc: Yasmin Weaver <yasmin@soapstonetiming.com>
Date: Thu, 04 Jun 2026 20:47:12 -0600
Subject: Dome 30K, what we need from you if the site goes down again

Judith,

Good to see you both at the shop last week. The tablets worked a treat, I think
we got close to 40 people to sign their waivers that night between the beer and
the pizza. That's 40 fewer standing in line on the Friday.

You asked what actually matters to us if we get another morning like Spring
Runoff (three hours of nothing, and half my board was there to see it). I talked
it over with Alexander, who does our insurance, and with the medical lead. In
order:

1. Packet pickup, Friday June 19, 2 to 7 pm. Your people scan the code off the
   runner's phone and see paid / waiver signed. Alexander's line is that nobody
   starts without a waiver we can put our hands on, and if a runner gets hurt he
   wants the actual signed PDF that day, not next week.

2. The medical tent sheet. Dr. Reynolds wants it printed at 5:30 Saturday
   morning. She has used it twice for real, once for a bee allergy.

3. Online entry right up to the cut-off, which is Wednesday June 17 at 11:59 pm.
   Our crowd is hopeless and half of them do it after supper on the last day.
   Every one of those is $90 to the club.

4. Results during the race, start is 7:00.

Photos are lovely but nobody sues over photos.

If we're dark more than about two hours during any of 1 to 3 I'd need to be able
to tell the board what the fallback was. Doesn't have to be pretty.

Ed

Edward Stewart
Race Director, Bellvue Dome 30K
Bellvue Dome Trail Runners
```

## Duane\_handover\_notes.docx

[Open the file](inputs/Duane_handover_notes.docx) · Word document, 37 KB

#### startline: handover notes

Duane Peters, April 24, 2026. For whoever looks after this next. I am off to Patagonia until October and will not have a signal for most of it.

##### The server

One VPS, Ubuntu 22.04, Apache, PHP 8.3, MySQL 8.0. Everything is in /var/www/startline. It is a plain PHP app, no framework.

Times are Mountain time everywhere. The server is set to America/Denver, so is php.ini, and the app just uses NOW() and date(). We have never timed a race outside Colorado and I did not see the point of anything cleverer.

Secrets are in /etc/startline: env.ini, medical.key and the htpasswd for the admin pages. Stripe keys can be rolled from the Stripe dashboard if they ever get lost. Judith has that login.

##### Where things come in

- Web entries. The app writes the entry first as a “hold”, then Stripe tells us it was paid through the webhook at /stripe/webhook. I send Stripe an idempotency key with the entry number in it, because people double-click.

- Relay teams. Deposit at sign-up, the balance goes on the captain’s card on the due date. If the card is declined it tries again every morning until it works.

- Waivers. Web ones are written as PDFs straight after checkout. The tablets at the pickup table sync theirs to /srv/kiosk/waivers with Syncthing, and they show up under storage/waivers/kiosk so the admin page finds both kinds in the same place.

- Race day. The timing trailer drops CSV files into storage/chipreads/inbox over SFTP.

- Photos. The photographer uploads full-size files, and a web-size copy is made. The small crops are made when somebody first looks at them. Nobody except the photographer needs the full-size ones, and she keeps her own copies.

##### Looking things up

Bib pickup uses the four-character code in the confirmation email, as a QR code or typed in. I keep it at four because that is what fits on the two-inch label. Confirmation numbers are SRT- plus the entry number, and Judith uses those when she looks for a payment in Stripe (it is in the metadata) to do a refund.

##### Backups

backup_nightly.sh runs twice a night and the NAS in the office takes a copy at 4. I have restored the database from it onto my laptop (also MySQL 8) and that worked.

##### Setting up a server from nothing

Install Apache, PHP and MySQL, restore the database, unpack the code, put /etc/startline back, then run db/routines.sql as root. Last time, with the same versions of everything, it took me an afternoon.

## MedicineBow\_account\_sheet.pdf

[Open the file](inputs/MedicineBow_account_sheet.pdf) · PDF, 38 KB

```
Medicine Bow Hosting  ·  Cheyenne, Wyoming  ·  Account sheet MB-20417
Page 1
Medicine Bow Hosting
Account sheet MB-20417, opened June 8, 2026 for Soapstone Race Timing LLC. Plan: Starter 10, $11.95 a month, paid to
June 2027.
Your account
Account user and home folder
soapston, /home/soapston
Server
cheyenne3.medicinebowhosting.com, 198.51.100.77. IPv4 only on Starter plans.
Server clock
UTC. This applies to scheduled jobs and to the database as well.
Database
MariaDB 10.6, one database included: soapston_startline, user soapston_app. All
database and user names start with soapston_.
PHP
8.1 on Starter (also 7.4 and 8.0). 8.2 and later come with Business plans, from $39.95 a
month.
Shell
SSH on port 2222 with a key, inside your own home folder only. rsync and scp work.
What the plan includes
Disk
10 GB. Files, databases and mail all count. At 100% the account can read but not write,
and that includes the database.
Files
50,000 files and folders (inodes). New files are refused above this number.
Scheduled jobs
Set up under Cron Jobs or with crontab. The shortest interval is 5 minutes; anything
shorter is removed without notice.
Outgoing mail
Port 25 is closed. Send through mail.medicinebowhosting.com, port 587, STARTTLS,
with the user name and password of a mailbox on your account. 300 messages an hour;
messages above that are rejected, not queued. SPF:
include:spf.medicinebowhosting.com
Backups by us
Weekly, kept 14 days, best effort.
What we do not allow on shared servers
Database accounts have no SUPER, SET USER, BINLOG ADMIN or EVENT privilege, and the event scheduler is off for
everybody. Views, triggers and stored procedures are fine when you create them under your own database user.
Processes that stay running in the background are stopped after 10 minutes.
We cannot change files outside your home folder or add links to it from elsewhere on the server.
Adding a web address
1. In Domains, choose Create a New Domain and type the full host name. You can do this before the name points to us.
The document root can be any folder inside /home/soapston; the default is public_html.
2. At your DNS provider, point the name to 198.51.100.77. Your DNS stays with your provider.
3. AutoSSL checks every few hours for names that now point to us and installs a free certificate. Our AutoSSL certificates
are issued by Sectigo. You can also paste in a certificate and key of your own at any time under SSL/TLS, Manage SSL
Sites; AutoSSL leaves it alone until it is close to expiry.
Until a name is moved, you can look at the site on standby.soapstonetiming.com, which your administrator has already
pointed here.
Help
support@medicinebowhosting.com, weekdays 8 to 6 Mountain. Out of hours we look at whole-server problems only.
Changes to plan take effect the next working day.
```

## backup\_nightly.sh

[Open the file](inputs/backup_nightly.sh) · shell script, 1 KB

```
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
```

## crontab\_production.txt

[Open the file](inputs/crontab_production.txt) · text, 1 KB

```
# /etc/cron.d/startline   (register.soapstonetiming.com, America/Denver)
SHELL=/bin/bash
PATH=/usr/local/sbin:/usr/local/bin:/sbin:/bin:/usr/sbin:/usr/bin
MAILTO=web@soapstonetiming.com

# m   h  dom mon dow  user      command
0     6   *   *   *   www-data  php /var/www/startline/jobs/charge_balances.php >> /var/www/startline/storage/logs/balances.log 2>&1
0     8   *   *   *   www-data  php /var/www/startline/jobs/send_reminders.php  >> /var/www/startline/storage/logs/reminders.log 2>&1
*     4-20 *  *   6   www-data  php /var/www/startline/jobs/import_chipreads.php >> /var/www/startline/storage/logs/chip.log 2>&1
*/2   4-20 *  *   6   www-data  php /var/www/startline/jobs/build_results.php    >> /var/www/startline/storage/logs/results.log 2>&1
40    3   *   *   0   www-data  php /var/www/startline/jobs/purge_sessions.php
30    22  *   *   *   root      /usr/local/sbin/backup_nightly.sh files
15    2   *   *   *   root      /usr/local/sbin/backup_nightly.sh db
```

## soapstonetiming.com.zone

[Open the file](inputs/soapstonetiming.com.zone) · ZONE file, 1 KB

```
; Zone export  soapstonetiming.com   2026-06-08 16:41 UTC
; Registrar account: judith@soapstonetiming.com
$ORIGIN soapstonetiming.com.
$TTL 86400
@               IN  SOA   ns1.larkspurdns.net. hostmaster.larkspurdns.net. (
                          2026051402 ; serial
                          7200       ; refresh
                          1800       ; retry
                          1209600    ; expire
                          3600 )     ; negative cache
@               IN  NS    ns1.larkspurdns.net.
@               IN  NS    ns2.larkspurdns.net.

@               IN  A     192.0.2.61
www             IN  A     192.0.2.61

register        IN  A     203.0.113.24
register        IN  AAAA  2001:db8:4a:19::24
standby   3600  IN  A     198.51.100.77

@               IN  MX 10 mx1.larkspurmail.net.
@               IN  MX 20 mx2.larkspurmail.net.
@               IN  TXT   "v=spf1 ip4:203.0.113.24 ip6:2001:db8:4a:19::24 include:_spf.larkspurmail.net -all"
_dmarc          IN  TXT   "v=DMARC1; p=quarantine; rua=mailto:web@soapstonetiming.com"

@               IN  CAA   0 issue "letsencrypt.org"
@               IN  CAA   0 iodef "mailto:web@soapstonetiming.com"
```

## standby\_shell\_check.txt

[Open the file](inputs/standby_shell_check.txt) · text, 3 KB

```
Yasmin W, Mon June 8, pasted from the Terminal page in the new hosting account
(support walked me through which commands to type)

[soapston@cheyenne3 ~]$ date
Mon Jun  8 19:22:40 UTC 2026

[soapston@cheyenne3 ~]$ pwd
/home/soapston

[soapston@cheyenne3 ~]$ which bash php mysql mysqldump rsync tar gzip git composer
/usr/bin/bash
/usr/local/bin/php
/usr/bin/mysql
/usr/bin/mysqldump
/usr/bin/rsync
/usr/bin/tar
/usr/bin/gzip
/usr/bin/git
/usr/bin/which: no composer in (/usr/local/bin:/usr/bin:/bin)

[soapston@cheyenne3 ~]$ php -v
PHP 8.1.33 (cli) (built: Jul  9 2025 14:02:11) (NTS)
Copyright (c) The PHP Group
Zend Engine v4.1.33, Copyright (c) Zend Technologies

[soapston@cheyenne3 ~]$ php -i | grep -E "date.timezone|upload_max|memory_limit"
date.timezone => UTC => UTC
memory_limit => 256M => 256M
upload_max_filesize => 64M => 64M

[soapston@cheyenne3 ~]$ php -m | tr '\n' ' '
[PHP Modules] bcmath calendar Core ctype curl date dom exif fileinfo filter ftp gd hash iconv json libxml mbstring mysqli mysqlnd openssl pcre PDO pdo_mysql pdo_sqlite Phar posix readline Reflection session SimpleXML sodium SPL sqlite3 standard tokenizer xml xmlreader xmlwriter zip zlib [Zend Modules]

[soapston@cheyenne3 ~]$ quota
Disk quotas for user soapston (uid 1184):
     Filesystem      used     limit     inodes    limit
     /home         412 MB    10 GB        1906    50000

[soapston@cheyenne3 ~]$ mysql -u soapston_app -p soapston_startline
Enter password:
Welcome to the MariaDB monitor.  Commands end with ; or \g.
Server version: 10.6.22-MariaDB-cll-lve MariaDB Server

MariaDB [soapston_startline]> SHOW TABLES;
Empty set (0.000 sec)

MariaDB [soapston_startline]> SHOW GRANTS;
+----------------------------------------------------------------------------------------------------------------------+
| Grants for soapston_app@localhost                                                                                    |
+----------------------------------------------------------------------------------------------------------------------+
| GRANT USAGE ON *.* TO `soapston_app`@`localhost` IDENTIFIED BY PASSWORD '*(hidden)'                                  |
| GRANT SELECT, INSERT, UPDATE, DELETE, CREATE, DROP, REFERENCES, INDEX, ALTER, CREATE TEMPORARY TABLES, LOCK TABLES,  |
|   EXECUTE, CREATE VIEW, SHOW VIEW, CREATE ROUTINE, ALTER ROUTINE, TRIGGER ON `soapston\_startline`.* TO              |
|   `soapston_app`@`localhost`                                                                                         |
+----------------------------------------------------------------------------------------------------------------------+

MariaDB [soapston_startline]> SHOW VARIABLES WHERE Variable_name IN ('event_scheduler','log_bin','time_zone','system_time_zone','max_allowed_packet','lower_case_table_names');
+------------------------+----------+
| Variable_name          | Value    |
+------------------------+----------+
| event_scheduler        | OFF      |
| log_bin                | OFF      |
| lower_case_table_names | 0        |
| max_allowed_packet     | 67108864 |
| system_time_zone       | UTC      |
| time_zone              | SYSTEM   |
+------------------------+----------+

MariaDB [soapston_startline]> SELECT CONVERT_TZ('2026-06-08 12:00:00','UTC','America/Denver') AS t;
+------+
| t    |
+------+
| NULL |
+------+

MariaDB [soapston_startline]> exit
Bye
```

## startline\_backup.log

[Open the file](inputs/startline_backup.log) · log, 1 KB

```
2026-06-07 22:30:01 -0600 files: start
2026-06-07 22:30:57 -0600 files: done
2026-06-08 02:15:01 -0600 db: start
2026-06-08 02:15:04 -0600 db: done, 1493426 bytes
2026-06-08 22:30:01 -0600 files: start
2026-06-08 22:31:02 -0600 files: done
2026-06-09 02:15:01 -0600 db: start
2026-06-09 02:15:04 -0600 db: done, 1521083 bytes
2026-06-09 22:30:01 -0600 files: start
2026-06-09 22:30:59 -0600 files: done
2026-06-10 02:15:01 -0600 db: start
2026-06-10 02:15:04 -0600 db: done, 1560297 bytes
```

## startline\_code\_2026-06-09.tar.gz

[Open the file](inputs/startline_code_2026-06-09.tar.gz) · GZ file, 12 KB

GZ file (12 KB).

## startline\_db\_2026-06-10.sql

[Open the file](inputs/startline_db_2026-06-10.sql) · SQL code, 1.5 MB

```
-- MySQL dump 10.13  Distrib 8.0.42, for Linux (x86_64)
--
-- Host: localhost    Database: startline
-- ------------------------------------------------------
-- Server version	8.0.42-0ubuntu0.22.04.1

/*!40101 SET @OLD_CHARACTER_SET_CLIENT=@@CHARACTER_SET_CLIENT */;
/*!40101 SET @OLD_CHARACTER_SET_RESULTS=@@CHARACTER_SET_RESULTS */;
/*!40101 SET @OLD_COLLATION_CONNECTION=@@COLLATION_CONNECTION */;
/*!50503 SET NAMES utf8mb4 */;
/*!40103 SET @OLD_TIME_ZONE=@@TIME_ZONE */;
/*!40103 SET TIME_ZONE='+00:00' */;
/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
SET @MYSQLDUMP_TEMP_LOG_BIN = @@SESSION.SQL_LOG_BIN;
SET @@SESSION.SQL_LOG_BIN= 0;

--
-- GTID state at the beginning of the backup 
--

SET @@GLOBAL.GTID_PURGED=/*!80000 '+'*/ '7c1d4e2a-1f0b-11ef-9c53-0242ac1f0003:1-2841177';

--
-- Current Database: `startline`
--

CREATE DATABASE /*!32312 IF NOT EXISTS*/ `startline` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_0900_ai_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;

USE `startline`;


--
-- Table structure for table `events`
--

DROP TABLE IF EXISTS `events`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `events` (
  `id` int unsigned NOT NULL AUTO_INCREMENT,
  `slug` varchar(60) NOT NULL,
  `name` varchar(120) NOT NULL,
  `event_date` date NOT NULL,
  `reg_opens` datetime NOT NULL,
  `reg_closes` datetime NOT NULL,
  `capacity` smallint unsigned NOT NULL,
  `reg_count` smallint unsigned NOT NULL DEFAULT '0',
  `price_cents` int unsigned NOT NULL DEFAULT '0',
  `status` enum('draft','open','past') NOT NULL DEFAULT 'draft',
  `page_blocks` longtext,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uq_event_slug` (`slug`)
) ENGINE=InnoDB AUTO_INCREMENT=22 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `events`
--

LOCK TABLES `events` WRITE;
/*!40000 ALTER TABLE `events` DISABLE KEYS */;
INSERT INTO `events` VALUES (14,'bellvue-dome-30k-2025','Bellvue Dome 30K 2025','2025-06-21','2025-02-01 08:00:00','2025-06-18 23:59:00',750,655,8500,'past','a:3:{i:0;a:4:{s:5:\"title\";s:10:\"The course\";s:4:\"text\";s:114:\"One big loop around the Dome: 1,140 m of climbing, two aid stations, a creek crossing that is usually dry by June.\";s:8:\"map_file\";s:62:\"/var/www/startline/storage/docs/maps/bellvue-dome-30k-2025.pdf\";s:4:\"link\";s:58:\"https://register.soapstonetiming.com/bellvue-dome-30k-2025\";}i:1;a:3:{s:5:\"title\";s:13:\"Packet pickup\";s:4:\"text\";s:91:\"Friday 2–7 pm at Dome Outfitters, 2nd floor. Bring the code from your confirmation email.\";s:4:\"link\";s:0:\"\";}i:2;a:3:{s:5:\"title\";s:8:\"Sponsors\";s:4:\"text\";s:67:\"Thank you to Café Columbine, Ridgeline Physio and Dos Ríos Bikes.\";s:5:\"image\";s:72:\"/var/www/startline/storage/docs/logos/bellvue-dome-30k-2025_sponsors.png\";}}'),(15,'long-draw-relay-2025','Long Draw Relay 2025','2025-07-19','2025-02-15 08:00:00','2025-07-09 23:59:00',720,291,0,'past','a:3:{i:0;a:4:{s:5:\"title\";s:10:\"The course\";s:4:\"text\";s:89:\"Six legs, 58 miles. Vans must stay off the Forest Service road between exchanges 3 and 4.\";s:8:\"map_file\";s:61:\"/var/www/startline/storage/docs/maps/long-draw-relay-2025.pdf\";s:4:\"link\";s:57:\"https://register.soapstonetiming.com/long-draw-relay-2025\";}i:1;a:3:{s:5:\"title\";s:13:\"Packet pickup\";s:4:\"text\";s:61:\"Friday 2–7 pm. Bring the code from your confirmation email.\";s:4:\"link\";s:0:\"\";}i:2;a:3:{s:5:\"title\";s:8:\"Sponsors\";s:4:\"text\";s:67:\"Thank you to Café Columbine, Ridgeline Physio and Dos Ríos Bikes.\";s:5:\"image\";s:71:\"/var/www/startline/storage/docs/logos/long-draw-relay-2025_sponsors.png\";}}'),(16,'laporte-harvest-half-2025','Laporte Harvest Half 2025','2025-10-04','2025-05-15 08:00:00','2025-10-01 23:59:00',600,495,7000,'past','a:3:{i:0;a:4:{s:5:\"title\";s:10:\"The course\";s:4:\"text\";s:56:\"Flat and fast through the orchards. Cider at the finish.\";s:8:\"map_file\";s:66:\"/var/www/startline/storage/docs/maps/laporte-harvest-half-2025.pdf\";s:4:\"link\";s:62:\"https://register.soapstonetiming.com/laporte-harvest-half-2025\";}i:1;a:3:{s:5:\"title\";s:13:\"Packet pickup\";s:4:\"text\";s:61:\"Friday 2–7 pm. Bring the code from your confirmation email.\";s:4:\"link\";s:0:\"\";}i:2;a:3:{s:5:\"title\";s:8:\"Sponsors\";s:4:\"text\";s:67:\"Thank you to Café Columbine, Ridgeline Physio and Dos Ríos Bikes.\";s:5:\"image\";s:76:\"/var/www/startline/storage/docs/logos/laporte-harvest-half-2025_sponsors.png\";}}'),(17,'thaw-out-10k-2026','Thaw Out 10K 2026','2026-03-14','2025-11-15 08:00:00','2026-03-11 23:59:00',450,368,4500,'past','a:3:{i:0;a:4:{s:5:\"title\";s:10:\"The course\";s:4:\"text\";s:79:\"Out and back on the river path. If there is ice we run the school loop instead.\";s:8:\"map_file\";s:58:\"/var/www/startline/storage/docs/maps/thaw-out-10k-2026.pdf\";s:4:\"link\";s:54:\"https://register.soapstonetiming.com/thaw-out-10k-2026\";}i:1;a:3:{s:5:\"title\";s:13:\"Packet pickup\";s:4:\"text\";s:61:\"Friday 2–7 pm. Bring the code from your confirmation email.\";s:4:\"link\";s:0:\"\";}i:2;a:3:{s:5:\"title\";s:8:\"Sponsors\";s:4:\"text\";s:67:\"Thank you to Café Columbine, Ridgeline Physio and Dos Ríos Bikes.\";s:5:\"image\";s:68:\"/var/www/startline/storage/docs/logos/thaw-out-10k-2026_sponsors.png\";}}'),(18,'spring-runoff-half-2026','Spring Runoff Half 2026','2026-05-02','2025-12-15 08:00:00','2026-04-29 23:59:00',500,436,7000,'past','a:3:{i:0;a:4:{s:5:\"title\";s:10:\"The course\";s:4:\"text\";s:55:\"Net downhill along the ditch road, so check your quads.\";s:8:\"map_file\";s:64:\"/var/www/startline/storage/docs/maps/spring-runoff-half-2026.pdf\";s:4:\"link\";s:60:\"https://register.soapstonetiming.com/spring-runoff-half-2026\";}i:1;a:3:{s:5:\"title\";s:13:\"Packet pickup\";s:4:\"text\";s:61:\"Friday 2–7 pm. Bring the code from your confirmation email.\";s:4:\"link\";s:0:\"\";}i:2;a:3:{s:5:\"title\";s:8:\"Sponsors\";s:4:\"text\";s:67:\"Thank you to Café Columbine, Ridgeline Physio and Dos Ríos Bikes.\";s:5:\"image\";s:74:\"/var/www/startline/storage/docs/logos/spring-runoff-half-2026_sponsors.png\";}}'),(19,'bellvue-dome-30k-2026','Bellvue Dome 30K 2026','2026-06-20','2026-02-01 08:00:00','2026-06-17 23:59:00',750,550,9000,'open','a:3:{i:0;a:4:{s:5:\"title\";s:10:\"The course\";s:4:\"text\";s:100:\"Same loop as last year with the new switchbacks above the second aid station. Cut-off is 5 h 30 min.\";s:8:\"map_file\";s:62:\"/var/www/startline/storage/docs/maps/bellvue-dome-30k-2026.pdf\";s:4:\"link\";s:58:\"https://register.soapstonetiming.com/bellvue-dome-30k-2026\";}i:1;a:3:{s:5:\"title\";s:13:\"Packet pickup\";s:4:\"text\";s:91:\"Friday 2–7 pm at Dome Outfitters, 2nd floor. Bring the code from your confirmation email.\";s:4:\"link\";s:0:\"\";}i:2;a:3:{s:5:\"title\";s:8:\"Sponsors\";s:4:\"text\";s:67:\"Thank you to Café Columbine, Ridgeline Physio and Dos Ríos Bikes.\";s:5:\"image\";s:72:\"/var/www/startline/storage/docs/logos/bellvue-dome-30k-2026_sponsors.png\";}}'),(20,'long-draw-relay-2026','Long Draw Relay 2026','2026-07-18','2026-02-15 08:00:00','2026-07-08 23:59:00',720,240,0,'open','a:3:{i:0;a:4:{s:5:\"title\";s:10:\"The course\";s:4:\"text\";s:71:\"Six legs, 58 miles. Exchange 2 has moved to the fire station this year.\";s:8:\"map_file\";s:61:\"/var/www/startline/storage/docs/maps/long-draw-relay-2026.pdf\";s:4:\"link\";s:57:\"https://register.soapstonetiming.com/long-draw-relay-2026\";}i:1;a:3:{s:5:\"title\";s:13:\"Packet pickup\";s:4:\"text\";s:61:\"Friday 2–7 pm. Bring the code from your confirmation email.\";s:4:\"link\";s:0:\"\";}i:2;a:3:{s:5:\"title\";s:8:\"Sponsors\";s:4:\"text\";s:67:\"Thank you to Café Columbine, Ridgeline Physio and Dos Ríos Bikes.\";s:5:\"image\";s:71:\"/var/www/startline/storage/docs/logos/long-draw-relay-2026_sponsors.png\";}}'),(21,'laporte-harvest-half-2026','Laporte Harvest Half 2026','2026-10-03','2026-06-01 08:00:00','2026-09-30 23:59:00',600,58,7500,'open','a:3:{i:0;a:4:{s:5:\"title\";s:10:\"The course\";s:4:\"text\";s:78:\"Flat and fast through the orchards. Cider at the finish, kids’ mile at 8:15.\";s:8:\"map_file\";s:66:\"/var/www/startline/storage/docs/maps/laporte-harvest-half-2026.pdf\";s:4:\"link\";s:62:\"https://register.soapstonetiming.com/laporte-harvest-half-2026\";}i:1;a:3:{s:5:\"title\";s:13:\"Packet pickup\";s:4:\"text\";s:61:\"Friday 2–7 pm. Bring the code from your confirmation email.\";s:4:\"link\";s:0:\"\";}i:2;a:3:{s:5:\"title\";s:8:\"Sponsors\";s:4:\"text\";s:67:\"Thank you to Café Columbine, Ridgeline Physio and Dos Ríos Bikes.\";s:5:\"image\";s:76:\"/var/www/startline/storage/docs/logos/laporte-harvest-half-2026_sponsors.png\";}}');
/*!40000 ALTER TABLE `events` ENABLE KEYS */;
UNLOCK TABLES;

--
-- Table structure for table `payments`
--

DROP TABLE IF EXISTS `payments`;
/*!40101 SET @saved_cs_client     = @@character_set_client */;
/*!50503 SET character_set_client = utf8mb4 */;
CREATE TABLE `payments` (
  `id` int unsigned NOT NULL AUTO_INCREMENT,
  `registration_id` int unsigned DEFAULT NULL,
  `team_id` int unsigned DEFAULT NULL,
  `kind` enum('entry','deposit','balance','refund') NOT NULL,
  `amount_cents` int NOT NULL,
  `stripe_pi` varchar(40) CHARACTER SET ascii COLLATE ascii_bin NOT NULL,
  `created_at` datetime NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `uq_pay_pi` (`stripe_pi`),
  KEY `ix_pay_reg` (`registration_id`),
  KEY `ix_pay_team` (`team_id`)
) ENGINE=InnoDB AUTO_INCREMENT=11964 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_0900_ai_ci;
/*!40101 SET character_set_client = @saved_cs_client */;

--
-- Dumping data for table `payments`
--

LOCK TABLES `payments` WRITE;
/*!40000 ALTER TABLE `payments` DISABLE KEYS */;

… (the rest is in the original file)
```

## storage\_usage\_2026-06-09.txt

[Open the file](inputs/storage_usage_2026-06-09.txt) · text, 1 KB

```
storage usage  2026-06-09 22:30:58 -0600

          bytes    files  path
          33046       40  . (code, without storage)
     1437204118    37912  storage/cache
     1482216450      212  storage/chipreads
     1204331776     1184  storage/docs
     5108442907        9  storage/exports
     2203118044       31  storage/logs
    22817446310     7420  storage/photos/original/2025
    18604331025     6105  storage/photos/original/2026
      451200873    22260  storage/photos/thumb/2025
      372446190    18315  storage/photos/thumb/2026
     3334618220     7420  storage/photos/web/2025
     2790113640     6105  storage/photos/web/2026
      441387205     3266  storage/results
        9120044     8944  storage/sessions
      558734484     2913  storage/waivers
    60814744332   122136  total
```

## waivers\_2026-06-09.lst

[Open the file](inputs/waivers_2026-06-09.lst) · LST file, 258 KB

```
drwxr-x--- www-data/www-data         0 2026-06-01 06:12 storage/waivers/
drwxr-x--- www-data/www-data         0 2025-02-28 22:13 storage/waivers/2025-02/
-rw-r----- www-data/www-data    181125 2025-02-01 09:01 storage/waivers/2025-02/10312.pdf
-rw-r----- www-data/www-data    190717 2025-02-01 10:59 storage/waivers/2025-02/10315.pdf
-rw-r----- www-data/www-data    200962 2025-02-10 22:19 storage/waivers/2025-02/10316.pdf
-rw-r----- www-data/www-data    173862 2025-02-01 12:05 storage/waivers/2025-02/10317.pdf
-rw-r----- www-data/www-data    179521 2025-02-01 12:39 storage/waivers/2025-02/10318.pdf
-rw-r----- www-data/www-data    173313 2025-02-01 13:13 storage/waivers/2025-02/10319.pdf
-rw-r----- www-data/www-data    198374 2025-02-12 22:26 storage/waivers/2025-02/10320.pdf
-rw-r----- www-data/www-data    163081 2025-02-01 14:04 storage/waivers/2025-02/10321.pdf
-rw-r----- www-data/www-data    161086 2025-02-06 03:00 storage/waivers/2025-02/10322.pdf
-rw-r----- www-data/www-data    186315 2025-02-01 15:47 storage/waivers/2025-02/10323.pdf
-rw-r----- www-data/www-data    210421 2025-02-01 16:32 storage/waivers/2025-02/10325.pdf
-rw-r----- www-data/www-data    221124 2025-02-01 16:49 storage/waivers/2025-02/10326.pdf
-rw-r----- www-data/www-data    228128 2025-02-01 18:56 storage/waivers/2025-02/10327.pdf
-rw-r----- www-data/www-data    227376 2025-02-11 06:07 storage/waivers/2025-02/10328.pdf
-rw-r----- www-data/www-data    179170 2025-02-01 19:34 storage/waivers/2025-02/10329.pdf
-rw-r----- www-data/www-data    158610 2025-02-05 04:13 storage/waivers/2025-02/10330.pdf
-rw-r----- www-data/www-data    182125 2025-02-04 08:12 storage/waivers/2025-02/10331.pdf
-rw-r----- www-data/www-data    167067 2025-02-01 21:52 storage/waivers/2025-02/10332.pdf
-rw-r----- www-data/www-data    220861 2025-02-01 22:03 storage/waivers/2025-02/10333.pdf
-rw-r----- www-data/www-data    230660 2025-02-01 22:35 storage/waivers/2025-02/10334.pdf
-rw-r----- www-data/www-data    234654 2025-02-02 08:36 storage/waivers/2025-02/10336.pdf
-rw-r----- www-data/www-data    174231 2025-02-05 10:20 storage/waivers/2025-02/10337.pdf
-rw-r----- www-data/www-data    213617 2025-02-02 10:12 storage/waivers/2025-02/10338.pdf
-rw-r----- www-data/www-data    148318 2025-02-02 10:34 storage/waivers/2025-02/10339.pdf
-rw-r----- www-data/www-data    184692 2025-02-02 10:39 storage/waivers/2025-02/10340.pdf
-rw-r----- www-data/www-data    151716 2025-02-02 11:44 storage/waivers/2025-02/10341.pdf
-rw-r----- www-data/www-data    213162 2025-02-02 12:07 storage/waivers/2025-02/10342.pdf
-rw-r----- www-data/www-data    158000 2025-02-05 20:06 storage/waivers/2025-02/10343.pdf
-rw-r----- www-data/www-data    173064 2025-02-02 13:10 storage/waivers/2025-02/10344.pdf
-rw-r----- www-data/www-data    170633 2025-02-02 13:07 storage/waivers/2025-02/10345.pdf
-rw-r----- www-data/www-data    214494 2025-02-02 13:43 storage/waivers/2025-02/10346.pdf
-rw-r----- www-data/www-data    191106 2025-02-07 00:37 storage/waivers/2025-02/10347.pdf
-rw-r----- www-data/www-data    198928 2025-02-02 15:01 storage/waivers/2025-02/10348.pdf
-rw-r----- www-data/www-data    171969 2025-02-02 15:45 storage/waivers/2025-02/10350.pdf
-rw-r----- www-data/www-data    191448 2025-02-02 18:57 storage/waivers/2025-02/10352.pdf
-rw-r----- www-data/www-data    190137 2025-02-02 20:18 storage/waivers/2025-02/10353.pdf
-rw-r----- www-data/www-data    163375 2025-02-02 20:41 storage/waivers/2025-02/10354.pdf
-rw-r----- www-data/www-data    159427 2025-02-02 20:54 storage/waivers/2025-02/10355.pdf
-rw-r----- www-data/www-data    223060 2025-02-12 07:21 storage/waivers/2025-02/10356.pdf
-rw-r----- www-data/www-data    217988 2025-02-04 08:17 storage/waivers/2025-02/10357.pdf
-rw-r----- www-data/www-data    220219 2025-02-02 23:27 storage/waivers/2025-02/10360.pdf
-rw-r----- www-data/www-data    149676 2025-02-12 22:33 storage/waivers/2025-02/10361.pdf
-rw-r----- www-data/www-data    209559 2025-02-04 10:55 storage/waivers/2025-02/10362.pdf
-rw-r----- www-data/www-data    174866 2025-02-04 11:25 storage/waivers/2025-02/10363.pdf
-rw-r----- www-data/www-data    177569 2025-02-04 13:00 storage/waivers/2025-02/10364.pdf
-rw-r----- www-data/www-data    173124 2025-02-04 15:32 storage/waivers/2025-02/10365.pdf
-rw-r----- www-data/www-data    157421 2025-02-04 22:17 storage/waivers/2025-02/10366.pdf
-rw-r----- www-data/www-data    221413 2025-02-05 10:56 storage/waivers/2025-02/10367.pdf
-rw-r----- www-data/www-data    214062 2025-02-15 01:05 storage/waivers/2025-02/10368.pdf
-rw-r----- www-data/www-data    205362 2025-02-05 15:26 storage/waivers/2025-02/10369.pdf
-rw-r----- www-data/www-data    226029 2025-02-05 18:15 storage/waivers/2025-02/10370.pdf
-rw-r----- www-data/www-data    218614 2025-02-05 19:48 storage/waivers/2025-02/10371.pdf
-rw-r----- www-data/www-data    175792 2025-02-06 11:26 storage/waivers/2025-02/10373.pdf
-rw-r----- www-data/www-data    159503 2025-02-07 10:54 storage/waivers/2025-02/10374.pdf
-rw-r----- www-data/www-data    160441 2025-02-07 11:23 storage/waivers/2025-02/10375.pdf
-rw-r----- www-data/www-data    223614 2025-02-07 15:39 storage/waivers/2025-02/10376.pdf
-rw-r----- www-data/www-data    208455 2025-02-08 09:06 storage/waivers/2025-02/10377.pdf
-rw-r----- www-data/www-data    158398 2025-02-08 20:54 storage/waivers/2025-02/10379.pdf
-rw-r----- www-data/www-data    218513 2025-02-09 05:57 storage/waivers/2025-02/10380.pdf
-rw-r----- www-data/www-data    161956 2025-02-09 13:09 storage/waivers/2025-02/10381.pdf
-rw-r----- www-data/www-data    183641 2025-02-09 21:55 storage/waivers/2025-02/10382.pdf
-rw-r----- www-data/www-data    206295 2025-02-09 23:06 storage/waivers/2025-02/10383.pdf
-rw-r----- www-data/www-data    230191 2025-02-10 11:12 storage/waivers/2025-02/10384.pdf
-rw-r----- www-data/www-data    220358 2025-02-10 11:59 storage/waivers/2025-02/10385.pdf
-rw-r----- www-data/www-data    163922 2025-02-10 12:25 storage/waivers/2025-02/10386.pdf
-rw-r----- www-data/www-data    194060 2025-02-10 17:55 storage/waivers/2025-02/10387.pdf
-rw-r----- www-data/www-data    217431 2025-02-10 19:39 storage/waivers/2025-02/10388.pdf
-rw-r----- www-data/www-data    155391 2025-02-10 20:01 storage/waivers/2025-02/10389.pdf
-rw-r----- www-data/www-data    224351 2025-02-11 06:00 storage/waivers/2025-02/10390.pdf
-rw-r----- www-data/www-data    217595 2025-02-11 14:08 storage/waivers/2025-02/10392.pdf
-rw-r----- www-data/www-data    180480 2025-02-12 01:56 storage/waivers/2025-02/10393.pdf
-rw-r----- www-data/www-data    176725 2025-02-12 06:20 storage/waivers/2025-02/10394.pdf
-rw-r----- www-data/www-data    209903 2025-02-12 16:53 storage/waivers/2025-02/10396.pdf
-rw-r----- www-data/www-data    200775 2025-02-12 19:11 storage/waivers/2025-02/10397.pdf
-rw-r----- www-data/www-data    166132 2025-02-12 20:33 storage/waivers/2025-02/10398.pdf
-rw-r----- www-data/www-data    152600 2025-02-13 23:09 storage/waivers/2025-02/10399.pdf
-rw-r----- www-data/www-data    154846 2025-02-14 08:35 storage/waivers/2025-02/10400.pdf
-rw-r----- www-data/www-data    212987 2025-02-14 10:28 storage/waivers/2025-02/10401.pdf
-rw-r----- www-data/www-data    230899 2025-02-14 10:45 storage/waivers/2025-02/10402.pdf
-rw-r----- www-data/www-data    153171 2025-02-14 12:03 storage/waivers/2025-02/10403.pdf
-rw-r----- www-data/www-data    194930 2025-02-14 17:42 storage/waivers/2025-02/10404.pdf
-rw-r----- www-data/www-data    204728 2025-02-14 18:20 storage/waivers/2025-02/10405.pdf
-rw-r----- www-data/www-data    163453 2025-02-14 18:22 storage/waivers/2025-02/10406.pdf
-rw-r----- www-data/www-data    181559 2025-02-14 19:06 storage/waivers/2025-02/10407.pdf
-rw-r----- www-data/www-data    221769 2025-02-15 07:49 storage/waivers/2025-02/10408.pdf
-rw-r----- www-data/www-data    212077 2025-02-15 09:54 storage/waivers/2025-02/10409.pdf
-rw-r----- www-data/www-data    155334 2025-02-16 10:28 storage/waivers/2025-02/10410.pdf
-rw-r----- www-data/www-data    233282 2025-02-16 18:21 storage/waivers/2025-02/10411.pdf
-rw-r----- www-data/www-data    209802 2025-02-17 00:04 storage/waivers/2025-02/10414.pdf
-rw-r----- www-data/www-data    233789 2025-02-17 05:15 storage/waivers/2025-02/10415.pdf
-rw-r----- www-data/www-data    160476 2025-02-17 08:43 storage/waivers/2025-02/10417.pdf
-rw-r----- www-data/www-data    167321 2025-02-17 11:54 storage/waivers/2025-02/10418.pdf
-rw-r----- www-data/www-data    187090 2025-02-17 20:24 storage/waivers/2025-02/10419.pdf
-rw-r----- www-data/www-data    217622 2025-02-17 21:22 storage/waivers/2025-02/10420.pdf
-rw-r----- www-data/www-data    160035 2025-02-17 21:28 storage/waivers/2025-02/10421.pdf
-rw-r----- www-data/www-data    197697 2025-02-26 17:59 storage/waivers/2025-02/10422.pdf
-rw-r----- www-data/www-data    150250 2025-02-19 08:06 storage/waivers/2025-02/10424.pdf
-rw-r----- www-data/www-data    211638 2025-02-19 10:51 storage/waivers/2025-02/10425.pdf
-rw-r----- www-data/www-data    167550 2025-02-24 23:00 storage/waivers/2025-02/10426.pdf
-rw-r----- www-data/www-data    194261 2025-02-20 06:20 storage/waivers/2025-02/10428.pdf
-rw-r----- www-data/www-data    202457 2025-02-20 11:24 storage/waivers/2025-02/10430.pdf
-rw-r----- www-data/www-data    223442 2025-02-20 12:30 storage/waivers/2025-02/10431.pdf
-rw-r----- www-data/www-data    148093 2025-02-20 13:26 storage/waivers/2025-02/10432.pdf
-rw-r----- www-data/www-data    161507 2025-02-27 16:46 storage/waivers/2025-02/10433.pdf
-rw-r----- www-data/www-data    156152 2025-02-20 16:55 storage/waivers/2025-02/10434.pdf
-rw-r----- www-data/www-data    211101 2025-02-21 00:45 storage/waivers/2025-02/10435.pdf
-rw-r----- www-data/www-data    167193 2025-02-21 07:59 storage/waivers/2025-02/10436.pdf
-rw-r----- www-data/www-data    151503 2025-02-21 09:24 storage/waivers/2025-02/10437.pdf
-rw-r----- www-data/www-data    149075 2025-02-21 10:08 storage/waivers/2025-02/10438.pdf
-rw-r----- www-data/www-data    179444 2025-02-21 17:20 storage/waivers/2025-02/10439.pdf
-rw-r----- www-data/www-data    159556 2025-02-21 17:44 storage/waivers/2025-02/10440.pdf
-rw-r----- www-data/www-data    235366 2025-02-21 22:53 storage/waivers/2025-02/10441.pdf
-rw-r----- www-data/www-data    209114 2025-02-22 10:54 storage/waivers/2025-02/10442.pdf
-rw-r----- www-data/www-data    162870 2025-02-22 15:54 storage/waivers/2025-02/10443.pdf
-rw-r----- www-data/www-data    199151 2025-02-23 05:43 storage/waivers/2025-02/10444.pdf
-rw-r----- www-data/www-data    210377 2025-02-23 16:55 storage/waivers/2025-02/10445.pdf
-rw-r----- www-data/www-data    161515 2025-02-23 18:21 storage/waivers/2025-02/10446.pdf
-rw-r----- www-data/www-data    165776 2025-02-23 19:46 storage/waivers/2025-02/10447.pdf
-rw-r----- www-data/www-data    179375 2025-02-23 20:52 storage/waivers/2025-02/10448.pdf
-rw-r----- www-data/www-data    182278 2025-02-24 10:44 storage/waivers/2025-02/10449.pdf
-rw-r----- www-data/www-data    175516 2025-02-24 16:36 storage/waivers/2025-02/10450.pdf
-rw-r----- www-data/www-data    159266 2025-02-24 17:31 storage/waivers/2025-02/10451.pdf
-rw-r----- www-data/www-data    169171 2025-02-24 20:33 storage/waivers/2025-02/10452.pdf
-rw-r----- www-data/www-data    169528 2025-02-24 22:57 storage/waivers/2025-02/10453.pdf
-rw-r----- www-data/www-data    151289 2025-02-25 14:54 storage/waivers/2025-02/10455.pdf
-rw-r----- www-data/www-data    154621 2025-02-25 20:13 storage/waivers/2025-02/10457.pdf
-rw-r----- www-data/www-data    235873 2025-02-25 20:44 storage/waivers/2025-02/10458.pdf
-rw-r----- www-data/www-data    178585 2025-02-25 20:33 storage/waivers/2025-02/10459.pdf
-rw-r----- www-data/www-data    213734 2025-02-26 17:56 storage/waivers/2025-02/10462.pdf
-rw-r----- www-data/www-data    223570 2025-02-26 22:05 storage/waivers/2025-02/10463.pdf
-rw-r----- www-data/www-data    226788 2025-02-26 22:46 storage/waivers/2025-02/10464.pdf
-rw-r----- www-data/www-data    202698 2025-02-26 23:33 storage/waivers/2025-02/10465.pdf
-rw-r----- www-data/www-data    212162 2025-02-27 08:36 storage/waivers/2025-02/10466.pdf
-rw-r----- www-data/www-data    214373 2025-02-27 10:00 storage/waivers/2025-02/10467.pdf
-rw-r----- www-data/www-data    183101 2025-02-27 14:43 storage/waivers/2025-02/10468.pdf
-rw-r----- www-data/www-data    226415 2025-02-27 15:42 storage/waivers/2025-02/10469.pdf
-rw-r----- www-data/www-data    209795 2025-02-27 17:49 storage/waivers/2025-02/10470.pdf
-rw-r----- www-data/www-data    229498 2025-02-27 21:34 storage/waivers/2025-02/10473.pdf
-rw-r----- www-data/www-data    202396 2025-02-28 21:43 storage/waivers/2025-02/10476.pdf
-rw-r----- www-data/www-data    186671 2025-02-28 22:13 storage/waivers/2025-02/10477.pdf
drwxr-x--- www-data/www-data         0 2025-03-31 23:03 storage/waivers/2025-03/
-rw-r----- www-data/www-data    184209 2025-03-01 11:22 storage/waivers/2025-03/10423.pdf
-rw-r----- www-data/www-data    218903 2025-03-01 09:19 storage/waivers/2025-03/10479.pdf
-rw-r----- www-data/www-data    185700 2025-03-01 13:25 storage/waivers/2025-03/10480.pdf
-rw-r----- www-data/www-data    207472 2025-03-01 17:17 storage/waivers/2025-03/10481.pdf
-rw-r----- www-data/www-data    172787 2025-03-01 18:17 storage/waivers/2025-03/10482.pdf
-rw-r----- www-data/www-data    150398 2025-03-01 20:22 storage/waivers/2025-03/10484.pdf
-rw-r----- www-data/www-data    225573 2025-03-02 13:43 storage/waivers/2025-03/10485.pdf
-rw-r----- www-data/www-data    211767 2025-03-02 20:04 storage/waivers/2025-03/10486.pdf
-rw-r----- www-data/www-data    157273 2025-03-03 09:35 storage/waivers/2025-03/10487.pdf
-rw-r----- www-data/www-data    152672 2025-03-03 10:31 storage/waivers/2025-03/10489.pdf
-rw-r----- www-data/www-data    150465 2025-03-03 18:17 storage/waivers/2025-03/10490.pdf
-rw-r----- www-data/www-data    166523 2025-03-03 18:27 storage/waivers/2025-03/10491.pdf
-rw-r----- www-data/www-data    149156 2025-03-03 21:01 storage/waivers/2025-03/10492.pdf
-rw-r----- www-data/www-data    188525 2025-03-13 09:05 storage/waivers/2025-03/10493.pdf
-rw-r----- www-data/www-data    159788 2025-03-04 14:47 storage/waivers/2025-03/10494.pdf
-rw-r----- www-data/www-data    234328 2025-03-04 15:07 storage/waivers/2025-03/10495.pdf
-rw-r----- www-data/www-data    162324 2025-03-04 15:10 storage/waivers/2025-03/10496.pdf
-rw-r----- www-data/www-data    174742 2025-03-04 19:13 storage/waivers/2025-03/10497.pdf
-rw-r----- www-data/www-data    214898 2025-03-04 19:13 storage/waivers/2025-03/10498.pdf
-rw-r----- www-data/www-data    158890 2025-03-04 21:14 storage/waivers/2025-03/10499.pdf
-rw-r----- www-data/www-data    203727 2025-03-05 19:38 storage/waivers/2025-03/10500.pdf
-rw-r----- www-data/www-data    169672 2025-03-05 21:38 storage/waivers/2025-03/10501.pdf
-rw-r----- www-data/www-data    162219 2025-03-05 22:21 storage/waivers/2025-03/10502.pdf
-rw-r----- www-data/www-data    235049 2025-03-05 23:38 storage/waivers/2025-03/10503.pdf
-rw-r----- www-data/www-data    198371 2025-03-06 00:33 storage/waivers/2025-03/10504.pdf
-rw-r----- www-data/www-data    185198 2025-03-06 07:20 storage/waivers/2025-03/10506.pdf
-rw-r----- www-data/www-data    208325 2025-03-06 09:36 storage/waivers/2025-03/10507.pdf
-rw-r----- www-data/www-data    212005 2025-03-06 11:36 storage/waivers/2025-03/10508.pdf
-rw-r----- www-data/www-data    217799 2025-03-06 17:06 storage/waivers/2025-03/10509.pdf
-rw-r----- www-data/www-data    200723 2025-03-06 20:15 storage/waivers/2025-03/10510.pdf
-rw-r----- www-data/www-data    173427 2025-03-07 05:07 storage/waivers/2025-03/10511.pdf
-rw-r----- www-data/www-data    233191 2025-03-07 18:45 storage/waivers/2025-03/10512.pdf
-rw-r----- www-data/www-data    204113 2025-03-07 21:55 storage/waivers/2025-03/10513.pdf
-rw-r----- www-data/www-data    180903 2025-03-08 01:02 storage/waivers/2025-03/10514.pdf
-rw-r----- www-data/www-data    185161 2025-03-08 09:49 storage/waivers/2025-03/10515.pdf
-rw-r----- www-data/www-data    159290 2025-03-09 11:53 storage/waivers/2025-03/10516.pdf
-rw-r----- www-data/www-data    216631 2025-03-09 14:15 storage/waivers/2025-03/10517.pdf
-rw-r----- www-data/www-data    190398 2025-03-09 17:06 storage/waivers/2025-03/10518.pdf
-rw-r----- www-data/www-data    189289 2025-03-09 18:28 storage/waivers/2025-03/10519.pdf
-rw-r----- www-data/www-data    173405 2025-03-10 05:10 storage/waivers/2025-03/10520.pdf
-rw-r----- www-data/www-data    184838 2025-03-10 18:50 storage/waivers/2025-03/10521.pdf
-rw-r----- www-data/www-data    196256 2025-03-10 19:40 storage/waivers/2025-03/10522.pdf
-rw-r----- www-data/www-data    210661 2025-03-11 02:35 storage/waivers/2025-03/10523.pdf
-rw-r----- www-data/www-data    233914 2025-03-11 07:31 storage/waivers/2025-03/10524.pdf
-rw-r----- www-data/www-data    216736 2025-03-11 12:26 storage/waivers/2025-03/10525.pdf
-rw-r----- www-data/www-data    199626 2025-03-11 15:06 storage/waivers/2025-03/10526.pdf
-rw-r----- www-data/www-data    214102 2025-03-11 22:08 storage/waivers/2025-03/10527.pdf
-rw-r----- www-data/www-data    218056 2025-03-12 14:15 storage/waivers/2025-03/10529.pdf
-rw-r----- www-data/www-data    200482 2025-03-12 15:31 storage/waivers/2025-03/10530.pdf
-rw-r----- www-data/www-data    181411 2025-03-12 19:37 storage/waivers/2025-03/10531.pdf
-rw-r----- www-data/www-data    197614 2025-03-12 21:03 storage/waivers/2025-03/10532.pdf
-rw-r----- www-data/www-data    221643 2025-03-12 22:19 storage/waivers/2025-03/10533.pdf
-rw-r----- www-data/www-data    234340 2025-03-13 02:24 storage/waivers/2025-03/10534.pdf
-rw-r----- www-data/www-data    158340 2025-03-13 17:40 storage/waivers/2025-03/10536.pdf
-rw-r----- www-data/www-data    183949 2025-03-13 23:01 storage/waivers/2025-03/10537.pdf
-rw-r----- www-data/www-data    161515 2025-03-14 15:10 storage/waivers/2025-03/10539.pdf
-rw-r----- www-data/www-data    167010 2025-03-14 19:32 storage/waivers/2025-03/10540.pdf
-rw-r----- www-data/www-data    166030 2025-03-14 20:13 storage/waivers/2025-03/10541.pdf
-rw-r----- www-data/www-data    232825 2025-03-20 01:32 storage/waivers/2025-03/10542.pdf
-rw-r----- www-data/www-data    195128 2025-03-15 00:23 storage/waivers/2025-03/10543.pdf
-rw-r----- www-data/www-data    154422 2025-03-15 08:09 storage/waivers/2025-03/10544.pdf
-rw-r----- www-data/www-data    175802 2025-03-15 08:41 storage/waivers/2025-03/10545.pdf
-rw-r----- www-data/www-data    225183 2025-03-15 09:48 storage/waivers/2025-03/10546.pdf
-rw-r----- www-data/www-data    229679 2025-03-15 12:22 storage/waivers/2025-03/10547.pdf
-rw-r----- www-data/www-data    201043 2025-03-21 00:58 storage/waivers/2025-03/10549.pdf
-rw-r----- www-data/www-data    159357 2025-03-19 12:32 storage/waivers/2025-03/10551.pdf
-rw-r----- www-data/www-data    221535 2025-03-16 06:31 storage/waivers/2025-03/10552.pdf
-rw-r----- www-data/www-data    211702 2025-03-27 13:45 storage/waivers/2025-03/10553.pdf
-rw-r----- www-data/www-data    227314 2025-03-16 07:26 storage/waivers/2025-03/10554.pdf
-rw-r----- www-data/www-data    223989 2025-03-16 11:39 storage/waivers/2025-03/10555.pdf
-rw-r----- www-data/www-data    155466 2025-03-16 23:53 storage/waivers/2025-03/10556.pdf
-rw-r----- www-data/www-data    217167 2025-03-17 00:04 storage/waivers/2025-03/10557.pdf
-rw-r----- www-data/www-data    150898 2025-03-17 10:32 storage/waivers/2025-03/10558.pdf
-rw-r----- www-data/www-data    224876 2025-03-17 12:53 storage/waivers/2025-03/10559.pdf
-rw-r----- www-data/www-data    163714 2025-03-17 14:11 storage/waivers/2025-03/10560.pdf
-rw-r----- www-data/www-data    231815 2025-03-17 18:56 storage/waivers/2025-03/10561.pdf
-rw-r----- www-data/www-data    164754 2025-03-17 21:08 storage/waivers/2025-03/10562.pdf
-rw-r----- www-data/www-data    169095 2025-03-18 12:53 storage/waivers/2025-03/10563.pdf
-rw-r----- www-data/www-data    183512 2025-03-18 12:49 storage/waivers/2025-03/10564.pdf

… (the rest is in the original file)
```
