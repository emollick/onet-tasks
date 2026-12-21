# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-014\_Web\_Backup\_and\_Recovery\_Plan\_v2.1.docx

[Open the file](inputs/IT-014_Web_Backup_and_Recovery_Plan_v2.1.docx) · Word document, 42 KB

| **Document** | **Version** | **Date**        | **Prepared by**                        | **Approved by**         |
|--------------|-------------|-----------------|----------------------------------------|-------------------------|
| IT-014       | 2.1         | August 22, 2025 | Roger Rivera, Senior Web Administrator | Diana Wells, IT Manager |

#### 1. Purpose and scope

This plan says how the company web sites are backed up and how to bring them back if something goes wrong. It is written for whoever is on call, who may not be the person who built the sites.

It covers the online store, the company site, the spec sheet library and the staff hub, and the two servers they run on. It does not cover the ERP, phones, email or the office network. Those are in the infrastructure recovery plan (IT-011), kept by the Network and Systems Administrator.

#### 2. Sites and servers

| **Site**           | **Address**                             | **Owner**       | **Server** | **Data**                                  |
|--------------------|-----------------------------------------|-----------------|------------|-------------------------------------------|
| Online store       | shop.harrisburgrestsupply.com           | Beatriz Gordon  | hq-web1    | Database shop (4.6 GB), uploads (33 GB)   |
| Company site       | www.harrisburgrestsupply.com            | Gloria Taylor   | hq-web1    | Database www (0.3 GB), uploads (5 GB)     |
| Spec sheet library | docs.harrisburgrestsupply.com           | Deborah Collins | hq-web1    | PDF files (31 GB)                         |
| Staff hub          | hub.harrisburgrestsupply.com (internal) | Jeffrey Olson   | hq-web2    | Database hub (0.2 GB), site folder (3 GB) |

hq-web1 is a physical server (Ubuntu 18.04). hq-web2 is a virtual machine on hq-hv1. Both are in the ground floor server room at Harrisburg Blvd. The backup storage, hq-nas1, is in the same room.

#### 3. People and vendors

| **Who**                                         | **Part in recovery**                                       | **Phone**    |
|-------------------------------------------------|------------------------------------------------------------|--------------|
| Roger Rivera, Senior Web Administrator          | Leads web recovery, first call                             | 713-555-0119 |
| Liam Marquez, Network and Systems Administrator | Second call. Hardware, network, virtual machines, NAS      | 713-555-0163 |
| Diana Wells, IT Manager                         | Declares the incident, tells the owners, approves spending | 713-555-0142 |
| Jeffrey Olson, VP Operations                    | Declares if Diana cannot be reached                        | 713-555-0104 |
| Marlin DNS, account MD-20871                    | Domain and public DNS                                      | 888-555-0109 |
| Bayou Fiber Business                            | Internet line at Harrisburg Blvd, circuit BF-30266         | 888-555-0191 |

#### 4. Recovery objectives

The time to be back up runs from when the incident is declared. The most we can lose is the time between one good backup and the next.

| **Site**           | **Back up within** | **Lose no more than** | **What we get today**       | **Met?**                 |
|--------------------|--------------------|-----------------------|-----------------------------|--------------------------|
| Online store       | 24 hours           | 24 hours              | About 1 day, nightly backup | Yes, if the NAS survives |
| Company site       | 48 hours           | 24 hours              | About 1 day, nightly backup | Yes, if the NAS survives |
| Spec sheet library | 5 days             | 7 days                | About 1 day, nightly backup | Yes                      |
| Staff hub          | 5 days             | 24 hours              | About 1 day, nightly backup | Yes, if the NAS survives |

If the building is lost the only copy is the Friday USB drive, so the loss is up to 7 days for every site. See gap 1.

#### 5. Backups

##### 5.1 What runs and when

| **Job**      | **Server** | **When**     | **What**                                     | **Goes to**                             | **Kept**                 |
|--------------|------------|--------------|----------------------------------------------|-----------------------------------------|--------------------------|
| web1-nightly | hq-web1    | Daily 23:00  | Databases shop and www, uploads, PDF library | hq-nas1                                 | 14 days                  |
| hub-backup   | hq-web2    | Daily 22:30  | Database hub, site folder                    | hq-nas1                                 | 14 days                  |
| usb-weekly   | hq-nas1    | Friday 12:00 | Copy of everything above to USB drive        | San Antonio branch, on the Friday truck | 2 drives, swapped weekly |

##### 5.2 Checking that they ran

A failed job sends an email to the Senior Web Administrator. He looks over the job log on the first Monday of the month.

##### 5.3 Passwords and keys

Everything needed is in the password manager, vault "Web Infrastructure". Do not write passwords in this document. It gets printed.

#### 6. Recovery procedures

##### 6.1 Declaring an incident

1.  Whoever notices calls the first person on the list in section 3. No answer in 15 minutes, call the next.

2.  That person takes a first look (30 minutes at most) and calls Diana Wells. If she cannot be reached in 15 minutes, call Jeffrey Olson.

3.  Diana or Jeffrey declares the incident. Write down the time, the recovery clock starts here.

4.  Diana tells the site owners what is down and when to expect the next update, at least every 2 hours.

##### 6.2 One site is broken, server is fine

Who: Senior Web Administrator. Time: about 1 hour.

1.  Copy the broken site folder and database to /root/incident-\<date\> before changing anything.

2.  Find the last good copy in /mnt/nas/webbackup/\<site\>/.

3.  Unpack the files over the site folder and load the database dump.

4.  Open the site, check the home page, log in, send a test form or order.

5.  Tell Diana the site is back, and from what date and time.

##### 6.3 Loss of hq-web1

Who: Senior Web Administrator with the Network and Systems Administrator. Time: about 1 day. No spare hardware is held, a temporary virtual machine on hq-hv1 is used.

1.  Liam makes a virtual machine from the Ubuntu template on hq-hv1 and gives it the address of hq-web1.

2.  Install nginx, PHP and MySQL. Copy the configuration from /mnt/nas/webbackup/hq-web1/etc/.

3.  Restore the store first, then the company site, then the spec sheet library.

4.  Request new certificates for shop, www and docs. The private keys are not in the backup.

5.  Check each site as in 6.2. Beatriz Gordon confirms before the store reopens.

##### 6.4 Loss of the server room

Who: everyone in section 3. Time: 3 to 5 days, depending on hardware.

1.  Get the USB drive from the San Antonio branch manager.

2.  Rent or borrow a server, or use a machine at the San Antonio branch.

3.  Rebuild as in 6.3 from the USB drive. Orders since the last Friday are keyed in again from the ERP.

4.  Change the public DNS records at Marlin DNS to the new address.

##### 6.5 Before a storm

Start when the National Weather Service puts Harris County under a tropical storm or hurricane watch, or when Jeffrey Olson says so.

| **When**              | **Step**                                                                                                | **Who**       |
|-----------------------|---------------------------------------------------------------------------------------------------------|---------------|
| 48 hours before       | Run an extra backup of hq-web1 and hq-web2 to the NAS, check both finished                              | Roger         |
| 48 hours before       | Copy /mnt/nas/webbackup to the USB drive. Test that it opens on a laptop                                | Roger         |
| 36 hours before       | Send the USB drive to San Antonio with a driver, get a text when it arrives                             | Liam          |
| 24 hours before       | Post the storm hours banner on shop and www                                                             | Gloria Taylor |
| 24 hours before       | Raise the NAS and hq-web1 off the bottom shelf. Check the UPS                                           | Liam          |
| When Jeffrey calls it | Shut down hq-web1, hq-web2, then the NAS. The web sites go dark until the building reopens              | Roger, Liam   |
| After                 | Liam checks the room before anything is switched on. NAS first, then servers. Check each site as in 6.2 | Liam, Roger   |

##### 6.6 Closing the incident

1.  Run a full backup of whatever was restored and check it finished.

2.  Each owner confirms their site is working.

3.  Write down what happened, what was lost and how long it took. Update this plan if a step was wrong.

#### 7. Known gaps

| **No.** | **Gap**                                                       | **What it means**                                                     | **Suggested fix**                                                     | **Who** | **Due**            |
|---------|---------------------------------------------------------------|-----------------------------------------------------------------------|-----------------------------------------------------------------------|---------|--------------------|
| 1       | Only off-site copy is the weekly USB drive                    | Building lost: up to 7 days of orders and changes lost for every site | Move the public sites to hosted servers, back up off-site every night | Roger   | In the 2026 budget |
| 2       | Restoring the store has never been tried from start to finish | The 1 day in 6.3 is a guess                                           | Full restore test after the move                                      | Roger   | Q2 2026            |
| 3       | Certificate private keys are not backed up                    | New certificates needed after a rebuild, adds an hour or two          | Include the certificate folder in the backup                          | Roger   | Q4 2025            |

#### 8. Review and sign-off

Reviewed every August and after any change of server, host or backup method.

| **Version** | **Date**        | **Who**      | **Change**                                                           |
|-------------|-----------------|--------------|----------------------------------------------------------------------|
| 1.0         | June 14, 2023   | Roger Rivera | First version                                                        |
| 2.0         | August 16, 2024 | Roger Rivera | Added staff hub, USB rotation, storm checklist after Hurricane Beryl |
| 2.1         | August 22, 2025 | Roger Rivera | Phone numbers, sizes, gaps list                                      |

| **Approved by**         | **Signature**              | **Date**        |
|-------------------------|----------------------------|-----------------|
| Diana Wells, IT Manager | Signed, original in binder | August 22, 2025 |

## Recovery\_targets\_for\_the\_web\_plan\_2026-07-30.eml

[Open the file](inputs/Recovery_targets_for_the_web_plan_2026-07-30.eml) · email, 7 KB

```
From: Diana Wells <diana.wells@harrisburgrestsupply.com>
To: Roger Rivera <roger.rivera@harrisburgrestsupply.com>
Cc: Liam Marquez <liam.marquez@harrisburgrestsupply.com>
Date: Thu, 30 Jul 2026 15:47:12 -0500
Subject: Recovery targets for the web plan, agreed

Roger,

I've now been around to all five site owners and Jeffrey has agreed the numbers, so these replace section 4 of the old plan:

Site                       Owner             Back up within  Lose no more than  Go back at least
-------------------------  ----------------  --------------  -----------------  ----------------
Online store               Beatriz Gordon    4 hours         1 hour             30 days
Service portal             Sophia Gonzales   8 hours         4 hours            30 days
Company site (www)         Gloria Taylor     24 hours        24 hours           30 days
Spec sheet library (docs)  Deborah Collins   3 days          7 days             8 weeks
Staff hub                  Jeffrey Olson     3 days          24 hours           14 days

How I explained it to them, so we all mean the same thing:

- "Back up within" starts when the incident is declared, nights and weekends included.
- "Lose no more than" is orders, tickets, form entries and so on. For uploaded pictures and files a day is fine everywhere except the service portal. Sophia needs the technicians' job photos inside the 4 hours too, because they are the proof of work for warranty claims.
- Every site needs at least one copy kept somewhere other than where it runs.

For the new version of the plan I'd like:

1. Step by step recovery for four situations: (a) one site is broken or hacked but the servers are fine, (b) we lose one Trinity server, (c) we lose Trinity's Dallas data center altogether, (d) we lose the server room at Harrisburg Blvd. Plus the storm checklist, cut down to what still applies.
2. For each of those, how long it should really take, based on your June test, and whether that meets the numbers above.
3. A single page at the front I can pull out and tape inside the cabinet door: who to call, who decides, what comes back first, where the backups are.
4. An honest gaps list with a suggested fix and who would do it. Leave the due date column empty, I'll fill it in when I know what we can spend.

No passwords or keys in it, please, just where to find them. It gets printed.

Order of recovery if several sites are down at once: store, service portal, www, docs, hub. Beatriz and Sophia have shaken hands on that.

The ERP, phones and office network stay in Liam's infrastructure plan, not this one.

The binder goes to the printer on Monday August 24, so I need to have it signed before that weekend.

Diana

Diana Wells
IT Manager
Harrisburg Restaurant Supply Co.
713-555-0142
```

## backup\_config\_2026-08-12.txt

[Open the file](inputs/backup_config_2026-08-12.txt) · text, 5 KB

```
##############################################################################
# Backup configuration as running, collected 2026-08-12 16:40 CDT  (rrivera)
# All servers are set to America/Chicago. Keys and passwords removed.
# restic 0.18.0 on db01, web01, app01
##############################################################################


=============================== db01 =========================================

--- root crontab -------------------------------------------------------------
MAILTO=roger.rivera@harrisburgrestsupply.com
# min hour dom mon dow
5,35 *  *  *  *   /opt/backup/backup-db.sh shop
30   1  *  *  *   /opt/backup/backup-db.sh nightly
0    5  *  *  6   /opt/backup/prune.sh
0    4  1  *  *   /opt/backup/check.sh

--- /etc/restic/env ----------------------------------------------------------
RESTIC_REPOSITORY=s3:https://s3.den.coldbrookstorage.com/hrs-web-backup/db01
RESTIC_PASSWORD_FILE=/etc/restic/pw
AWS_ACCESS_KEY_ID=[removed]
AWS_SECRET_ACCESS_KEY=[removed]

--- /opt/backup/backup-db.sh -------------------------------------------------
#!/bin/bash
# Database dumps straight to the off-site repo. Nothing is kept on this server.
# Quiet when it works. Any output gets mailed by cron.
set -a; . /etc/restic/env; set +a
. /opt/backup/lib.sh          # run_job: runs, times it, writes the job log

dump() {
  run_job "db-$1" restic backup --quiet --retry-lock 10m --tag "$1" \
    --stdin-filename "$1.sql" --stdin-from-command -- \
    mariadb-dump --single-transaction --routines --triggers "$1"
}

case "$1" in
  shop)
    dump shop_prod
    restic forget --quiet --retry-lock 10m --tag shop_prod --group-by host,tags \
      --keep-within 2d --keep-daily 30 --keep-monthly 12
    ;;
  nightly)
    for db in www_prod service_prod; do
      dump "$db"
      restic forget --quiet --retry-lock 10m --tag "$db" --group-by host,tags \
        --keep-daily 30 --keep-monthly 12
    done
    ;;
esac


=============================== web01 ========================================

--- root crontab -------------------------------------------------------------
MAILTO=roger.rivera@harrisburgrestsupply.com
15   2  *  *  *   /opt/backup/backup-files.sh
10   5  *  *  6   /opt/backup/prune.sh
20   4  1  *  *   /opt/backup/check.sh

--- /etc/restic/env ----------------------------------------------------------
RESTIC_REPOSITORY=s3:https://s3.den.coldbrookstorage.com/hrs-web-backup/web01
(rest as db01)

--- /opt/backup/backup-files.sh ----------------------------------------------
#!/bin/bash
set -a; . /etc/restic/env; set +a
. /opt/backup/lib.sh

# shared/ = uploads + wp-config.php. Code comes from git, not from here.
run_job files-shop  restic backup --quiet --retry-lock 10m --tag shop-files /var/www/shop/shared
run_job files-www   restic backup --quiet --retry-lock 10m --tag www-files  /var/www/www/shared
run_job certs-web01 restic backup --quiet --retry-lock 10m --tag certs      /etc/letsencrypt

restic forget --quiet --retry-lock 10m --group-by host,tags --keep-daily 30 --keep-monthly 12


=============================== app01 ========================================

--- root crontab -------------------------------------------------------------
MAILTO=roger.rivera@harrisburgrestsupply.com
45   2  *  *  *   /opt/backup/backup-files.sh
0    3  *  *  0   /opt/backup/backup-docs.sh
20   5  *  *  6   /opt/backup/prune.sh
40   4  1  *  *   /opt/backup/check.sh

--- /etc/restic/env ----------------------------------------------------------
RESTIC_REPOSITORY=s3:https://s3.den.coldbrookstorage.com/hrs-web-backup/app01
(rest as db01)

--- /opt/backup/backup-files.sh ----------------------------------------------
#!/bin/bash
set -a; . /etc/restic/env; set +a
. /opt/backup/lib.sh

# job photos and attachments
run_job files-service restic backup --quiet --retry-lock 10m --tag service-files /srv/service-portal/shared/storage
run_job certs-app01   restic backup --quiet --retry-lock 10m --tag certs         /etc/letsencrypt

for t in service-files certs; do
  restic forget --quiet --retry-lock 10m --tag "$t" --group-by host,tags --keep-daily 30 --keep-monthly 12
done

--- /opt/backup/backup-docs.sh -----------------------------------------------
#!/bin/bash
set -a; . /etc/restic/env; set +a
. /opt/backup/lib.sh
run_job files-docs restic backup --quiet --retry-lock 10m --tag docs-files /srv/docs
restic forget --quiet --retry-lock 10m --tag docs-files --group-by host,tags --keep-weekly 8 --keep-monthly 6


--- /opt/backup/prune.sh and check.sh (same on db01, web01, app01) ------------
prune.sh :  run_job prune-$(hostname) restic prune --quiet --retry-lock 10m
check.sh :  run_job check-$(hostname) restic check --quiet --retry-lock 10m --read-data-subset=5%


=============================== hq-web2 ======================================

--- root crontab -------------------------------------------------------------
MAILTO=roger.rivera@harrisburgrestsupply.com
30  22  *  *  *   /root/hub-backup.sh

--- mount --------------------------------------------------------------------
//hq-nas1/webbackup  on  /mnt/nas/webbackup  type cifs

--- /root/hub-backup.sh ------------------------------------------------------
#!/bin/bash
# hub to the NAS, 14 days
. /opt/backup/lib.sh
OUT=/mnt/nas/webbackup/hub
DAY=$(date +%F)
set -o pipefail
dumphub() { mariadb-dump --single-transaction hub | gzip > $OUT/hub_$DAY.sql.gz; }
run_job hub-db    dumphub
run_job hub-files tar -czf $OUT/hub_${DAY}_files.tar.gz -C / var/www/hub etc/nginx/sites-available/hub
find $OUT -type f -mtime +14 -delete
# Friday USB copy went with hq-web1 (June 30 2026), removed from cron
```

## backup\_jobs\_2026-07-30\_to\_2026-08-12.csv

[Open the file](inputs/backup_jobs_2026-07-30_to_2026-08-12.csv) · CSV table, 74 KB

| job | server | start | end | source\_mb | added\_mb | status | exit\_code | destination | snapshot | message |
|---|---|---|---|---|---|---|---|---|---|---|
| db-shop\_prod | db01 | 2026-07-30 00:05:02 | 2026-07-30 00:06:46 | 5791 | 10.7 | ok | 0 | coldbrook | 098e5460 |   |
| db-shop\_prod | db01 | 2026-07-30 00:35:01 | 2026-07-30 00:36:58 | 5791 | 11.9 | ok | 0 | coldbrook | d69f27d5 |   |
| db-shop\_prod | db01 | 2026-07-30 01:05:02 | 2026-07-30 01:07:06 | 5789 | 12.1 | ok | 0 | coldbrook | fe157fa4 |   |
| db-www\_prod | db01 | 2026-07-30 01:30:01 | 2026-07-30 01:30:16 | 406 | 2.8 | ok | 0 | coldbrook | 5a1d6917 |   |
| db-service\_prod | db01 | 2026-07-30 01:30:18 | 2026-07-30 01:31:03 | 1880 | 29.7 | ok | 0 | coldbrook | 571b1f28 |   |
| db-shop\_prod | db01 | 2026-07-30 01:35:01 | 2026-07-30 01:36:54 | 5791 | 15.1 | ok | 0 | coldbrook | e64797dd |   |
| db-shop\_prod | db01 | 2026-07-30 02:05:02 | 2026-07-30 02:06:41 | 5790 | 15.8 | ok | 0 | coldbrook | 841f37b1 |   |
| files-shop | web01 | 2026-07-30 02:15:01 | 2026-07-30 02:18:11 | 41900 | 21.9 | ok | 0 | coldbrook | 348f3f97 |   |
| files-www | web01 | 2026-07-30 02:18:12 | 2026-07-30 02:18:45 | 6080 | 2.9 | ok | 0 | coldbrook | 1e306d66 |   |
| certs-web01 | web01 | 2026-07-30 02:18:46 | 2026-07-30 02:18:49 | 0.4 | 0.0 | ok | 0 | coldbrook | 68ad7dd2 |   |
| db-shop\_prod | db01 | 2026-07-30 02:35:01 | 2026-07-30 02:37:01 | 5791 | 15.5 | ok | 0 | coldbrook | 874a3020 |   |
| files-service | app01 | 2026-07-30 02:45:01 | 2026-07-30 02:49:24 | 63050 | 113.4 | ok | 0 | coldbrook | a86230be |   |
| certs-app01 | app01 | 2026-07-30 02:49:25 | 2026-07-30 02:49:29 | 0.3 | 0.0 | ok | 0 | coldbrook | 64320428 |   |
| db-shop\_prod | db01 | 2026-07-30 03:05:01 | 2026-07-30 03:06:50 | 5790 | 11.9 | ok | 0 | coldbrook | 5e6642b0 |   |
| db-shop\_prod | db01 | 2026-07-30 03:35:01 | 2026-07-30 03:36:43 | 5791 | 15.2 | ok | 0 | coldbrook | fe74fa2d |   |
| db-shop\_prod | db01 | 2026-07-30 04:05:02 | 2026-07-30 04:07:05 | 5791 | 13.4 | ok | 0 | coldbrook | 1068865d |   |
| db-shop\_prod | db01 | 2026-07-30 04:35:02 | 2026-07-30 04:36:39 | 5792 | 9.1 | ok | 0 | coldbrook | d9f6a88b |   |
| db-shop\_prod | db01 | 2026-07-30 05:05:01 | 2026-07-30 05:06:56 | 5791 | 12.1 | ok | 0 | coldbrook | 2149f741 |   |
| db-shop\_prod | db01 | 2026-07-30 05:35:01 | 2026-07-30 05:36:55 | 5790 | 15.1 | ok | 0 | coldbrook | 9118b860 |   |
| db-shop\_prod | db01 | 2026-07-30 06:05:02 | 2026-07-30 06:06:46 | 5792 | 16.6 | ok | 0 | coldbrook | 037c7473 |   |
| db-shop\_prod | db01 | 2026-07-30 06:35:01 | 2026-07-30 06:37:04 | 5792 | 13.5 | ok | 0 | coldbrook | a0959089 |   |
| db-shop\_prod | db01 | 2026-07-30 07:05:01 | 2026-07-30 07:06:53 | 5792 | 18.6 | ok | 0 | coldbrook | 3feb8c29 |   |
| db-shop\_prod | db01 | 2026-07-30 07:35:01 | 2026-07-30 07:36:55 | 5791 | 16.6 | ok | 0 | coldbrook | 583381b6 |   |
| db-shop\_prod | db01 | 2026-07-30 08:05:02 | 2026-07-30 08:06:56 | 5792 | 19.7 | ok | 0 | coldbrook | 12f3207e |   |
| db-shop\_prod | db01 | 2026-07-30 08:35:01 | 2026-07-30 08:36:40 | 5792 | 23.7 | ok | 0 | coldbrook | bc943344 |   |
| db-shop\_prod | db01 | 2026-07-30 09:05:02 | 2026-07-30 09:06:43 | 5791 | 25.7 | ok | 0 | coldbrook | d3a660ea |   |
| db-shop\_prod | db01 | 2026-07-30 09:35:02 | 2026-07-30 09:36:39 | 5791 | 30.3 | ok | 0 | coldbrook | 89ab07ce |   |
| db-shop\_prod | db01 | 2026-07-30 10:05:02 | 2026-07-30 10:06:49 | 5792 | 36.3 | ok | 0 | coldbrook | d7b310b7 |   |
| db-shop\_prod | db01 | 2026-07-30 10:35:01 | 2026-07-30 10:36:41 | 5792 | 37.0 | ok | 0 | coldbrook | b86f2aaa |   |
| db-shop\_prod | db01 | 2026-07-30 11:05:01 | 2026-07-30 11:06:38 | 5792 | 32.3 | ok | 0 | coldbrook | 84551825 |   |
| db-shop\_prod | db01 | 2026-07-30 11:35:02 | 2026-07-30 11:36:40 | 5793 | 38.4 | ok | 0 | coldbrook | 08b393a1 |   |
| db-shop\_prod | db01 | 2026-07-30 12:05:01 | 2026-07-30 12:06:42 | 5793 | 29.0 | ok | 0 | coldbrook | 707c79a1 |   |
| db-shop\_prod | db01 | 2026-07-30 12:35:02 | 2026-07-30 12:36:49 | 5792 | 37.2 | ok | 0 | coldbrook | 6cb0b412 |   |
| db-shop\_prod | db01 | 2026-07-30 13:05:01 | 2026-07-30 13:07:11 | 5792 | 32.7 | ok | 0 | coldbrook | 737f6e7f |   |
| db-shop\_prod | db01 | 2026-07-30 13:35:01 | 2026-07-30 13:36:39 | 5793 | 42.8 | ok | 0 | coldbrook | c1acbc9b |   |
| db-shop\_prod | db01 | 2026-07-30 14:05:01 | 2026-07-30 14:06:48 | 5793 | 35.0 | ok | 0 | coldbrook | d9717abd |   |
| db-shop\_prod | db01 | 2026-07-30 14:35:01 | 2026-07-30 14:36:40 | 5793 | 37.8 | ok | 0 | coldbrook | 0e62e7aa |   |
| db-shop\_prod | db01 | 2026-07-30 15:05:01 | 2026-07-30 15:06:40 | 5793 | 24.9 | ok | 0 | coldbrook | 94eafd05 |   |
| db-shop\_prod | db01 | 2026-07-30 15:35:02 | 2026-07-30 15:36:49 | 5793 | 30.5 | ok | 0 | coldbrook | 257c1656 |   |
| db-shop\_prod | db01 | 2026-07-30 16:05:02 | 2026-07-30 16:07:02 | 5793 | 22.4 | ok | 0 | coldbrook | 65336559 |   |
| db-shop\_prod | db01 | 2026-07-30 16:35:01 | 2026-07-30 16:36:58 | 5793 | 37.4 | ok | 0 | coldbrook | 4b0ab27e |   |
| db-shop\_prod | db01 | 2026-07-30 17:05:01 | 2026-07-30 17:06:42 | 5794 | 30.0 | ok | 0 | coldbrook | 69125ada |   |
| db-shop\_prod | db01 | 2026-07-30 17:35:01 | 2026-07-30 17:37:10 | 5793 | 26.1 | ok | 0 | coldbrook | b369acfd |   |
| db-shop\_prod | db01 | 2026-07-30 18:05:01 | 2026-07-30 18:07:04 | 5793 | 19.3 | ok | 0 | coldbrook | 7c5b0747 |   |
| db-shop\_prod | db01 | 2026-07-30 18:35:02 | 2026-07-30 18:37:12 | 5793 | 19.1 | ok | 0 | coldbrook | 913ec4c7 |   |
| db-shop\_prod | db01 | 2026-07-30 19:05:02 | 2026-07-30 19:06:45 | 5794 | 16.5 | ok | 0 | coldbrook | 69fa2efd |   |
| db-shop\_prod | db01 | 2026-07-30 19:35:01 | 2026-07-30 19:36:44 | 5794 | 24.7 | ok | 0 | coldbrook | 1e1db970 |   |
| db-shop\_prod | db01 | 2026-07-30 20:05:01 | 2026-07-30 20:07:10 | 5793 | 12.3 | ok | 0 | coldbrook | 51ea6b22 |   |
| db-shop\_prod | db01 | 2026-07-30 20:35:01 | 2026-07-30 20:37:04 | 5794 | 20.0 | ok | 0 | coldbrook | ae8b937e |   |
| db-shop\_prod | db01 | 2026-07-30 21:05:01 | 2026-07-30 21:07:11 | 5793 | 14.7 | ok | 0 | coldbrook | 705e6e41 |   |
| db-shop\_prod | db01 | 2026-07-30 21:35:01 | 2026-07-30 21:36:45 | 5794 | 14.6 | ok | 0 | coldbrook | 5ba2d05a |   |
| db-shop\_prod | db01 | 2026-07-30 22:05:01 | 2026-07-30 22:07:05 | 5795 | 9.6 | ok | 0 | coldbrook | 7d891176 |   |
| hub-db | hq-web2 | 2026-07-30 22:30:01 | 2026-07-30 22:30:09 | 210 | 31.4 | ok | 0 | hq-nas1 |   |   |
| hub-files | hq-web2 | 2026-07-30 22:30:10 | 2026-07-30 22:33:35 | 3610 | 3291.4 | ok | 0 | hq-nas1 |   |   |
| db-shop\_prod | db01 | 2026-07-30 22:35:02 | 2026-07-30 22:36:43 | 5794 | 13.5 | ok | 0 | coldbrook | 034f83a6 |   |
| db-shop\_prod | db01 | 2026-07-30 23:05:01 | 2026-07-30 23:06:57 | 5794 | 11.3 | ok | 0 | coldbrook | 6b02b1ed |   |
| db-shop\_prod | db01 | 2026-07-30 23:35:01 | 2026-07-30 23:36:49 | 5795 | 9.7 | ok | 0 | coldbrook | 7645c545 |   |
| db-shop\_prod | db01 | 2026-07-31 00:05:01 | 2026-07-31 00:06:59 | 5795 | 10.2 | ok | 0 | coldbrook | 514d1407 |   |
| db-shop\_prod | db01 | 2026-07-31 00:35:01 | 2026-07-31 00:37:10 | 5795 | 11.6 | ok | 0 | coldbrook | 9bc38748 |   |

… (752 more rows in the original file)

## dns\_zone\_2026-08-12.txt

[Open the file](inputs/dns_zone_2026-08-12.txt) · text, 1 KB

```
;
; Zone export  harrisburgrestsupply.com
; Marlin DNS   account MD-20871   exported 2026-08-12 16:22 CDT
;
$ORIGIN harrisburgrestsupply.com.
$TTL 3600
@         IN  SOA   ns1.marlindns.net. hostmaster.marlindns.net. (
                    2026070903 ; serial
                    7200       ; refresh
                    900        ; retry
                    1209600    ; expire
                    300 )      ; negative cache
@         IN  NS    ns1.marlindns.net.
@         IN  NS    ns2.marlindns.net.

; web01, Trinity Cloud DAL1
@         3600  IN  A      198.51.100.21
www       3600  IN  A      198.51.100.21
shop       300  IN  A      198.51.100.21

; app01, Trinity Cloud DAL1
service   3600  IN  A      198.51.100.34
docs      3600  IN  A      198.51.100.34

; office
vpn       3600  IN  A      203.0.113.66

; mail
@         3600  IN  MX 10  mx1.postlane-inbound.com.
@         3600  IN  MX 20  mx2.postlane-inbound.com.
@         3600  IN  TXT    "v=spf1 include:_spf.postlane.com -all"
pl._domainkey  3600 IN CNAME  pl.dkim.postlane.com.
_dmarc    3600  IN  TXT    "v=DMARC1; p=quarantine; rua=mailto:postmaster@harrisburgrestsupply.com"

; certificates
@         3600  IN  CAA    0 issue "letsencrypt.org"

; hub.harrisburgrestsupply.com is internal only: 10.1.4.22, on the HQ DNS server, not in this zone
```

## restore\_test\_notes\_2026-06-17.txt

[Open the file](inputs/restore_test_notes_2026-06-17.txt) · text, 6 KB

```
RESTORE TEST - Wed June 17 2026
Roger (Liam on the VPN side)

Idea: pretend Dallas is gone, build everything in Trinity's Atlanta site (ATL1) from the
off-site copies only. One person, one thing at a time, so these are honest times.
Didn't touch live DNS, checked everything through a hosts file on my laptop.
ERP connector was pointed at the ERP TEST company.

  start  end    what
  -----  -----  ---------------------------------------------------------------
  08:40  08:55  new VM for db01
  08:55  09:10  config playbook, db01 (MariaDB, users + grants, restic)
  09:10  09:35  shop_prod pulled and loaded
  09:35  09:50  new VM for web01
  09:50  10:10  config playbook, web01 (nginx, PHP, restic, connector)
  10:10  11:05  shop files (41 GB) + certs
  11:05  11:15  deploy shop code
  11:15  11:50  ERP connector, full sync (all prices + stock)
  11:50  12:05  shop checks  --> store would have been ready here, bar DNS
                lunch
  13:00  13:15  new VM for app01
  13:15  13:35  config playbook, app01
  13:35  13:45  service_prod pulled and loaded
  13:45  15:10  job photos (62 GB) + certs
  15:10  15:20  deploy service portal code
  15:20  15:30  portal checks
  15:35  15:38  www_prod pulled and loaded
  15:38  15:48  www files (6 GB)
  15:48  15:53  deploy www code
  15:53  16:03  www checks
  16:05  16:55  docs files (38 GB)
  16:55  17:00  opened ten PDFs, all fine

DNS not in the times. Figure 5 min to change the record at Marlin and then wait out
the TTL. Deleted the Atlanta VMs at end of day.


THINGS THAT BIT ME

* Service portal .env. It isn't in git (rightly) and it isn't in the backup either. I
  copied it off the live app01, which is cheating. If app01 was really gone we'd be
  retyping every setting, and the APP_KEY in there can't be recreated. Without the old
  key the gate codes and alarm codes customers saved in the portal can't be read, they
  would have to be collected again. Meant to fix. Haven't.
* Same data center: the public IPs are reserved, so you just attach the old IP to the new
  server and DNS stays as it is. They do NOT move between Dallas and Atlanta. Going to
  Atlanta means new IPs and DNS changes.
* db01 has no public IP. The sites find it at 10.20.0.12 in Dallas, and that address can
  be given to the replacement too. Atlanta network is 10.30.0.0/24, inventory/atl in the
  server-config repo already has it right.
* Mail relay (Postlane) only takes mail from IPs on its list. New IP = no order emails
  until you add it in their console. Two minutes. Did it during the shop checks.
* Connector reaches the ERP through the office VPN. In Atlanta, Liam has to bring up the
  tunnel to ATL1 from the HQ firewall. He did it while the shop files were copying, so
  no time added.
* Order numbers! Restore an older shop database and the store starts handing out numbers
  it already used, and the ERP rejects them as duplicates. Before reopening, get the last
  web order number from the ERP and move the counter past it (command below, I add 500).
* Orders taken after the last good backup: get them from the Corduroy Payments transaction
  list plus the ERP, give the list to Beatriz's team to key in.


COMMANDS  (from a laptop with the server-config repo and the Ansible vault password)

  build / configure a server
    ansible-playbook -i inventory/prod site.yml --limit web01
    (Atlanta: -i inventory/atl)

  deploy code / go back one release
    ansible-playbook -i inventory/prod deploy.yml   -e site=shop -e version=<tag>
    ansible-playbook -i inventory/prod rollback.yml -e site=shop
    site = shop | www | service. Last live tag for each is in the repo's Releases page.
    rollback.yml only swaps code. It doesn't touch the database.

  on the server, as root. Load the settings first:
    set -a; . /etc/restic/env; set +a

  what have we got
    restic snapshots --tag shop_prod

  load a database (on db01)
    restic dump --tag shop_prod latest /shop_prod.sql | mariadb shop_prod
    use a snapshot ID in place of "latest" to go further back

  put files back (web01 / app01)
    restic restore latest --tag shop-files --target /
    restic restore latest --tag certs --target /

  shop: closed sign on / off (web01)
    cd /var/www/shop/current && sudo -u www-data wp maintenance-mode activate
    cd /var/www/shop/current && sudo -u www-data wp maintenance-mode deactivate

  connector: stop, full sync, start (web01)
    systemctl stop erp-connector.timer
    sudo -u erpsync /opt/erp-connector/bin/sync --full
    systemctl start erp-connector.timer

  shop order counter (db01)
    mariadb shop_prod -e "ALTER TABLE wp_posts AUTO_INCREMENT = <last ERP web order no. + 500>;"


CHECKS I RAN

  shop     home + 3 category pages, log in with the test customer, test order with the
           Corduroy test card, order email arrives, order shows up in ERP, 5 prices
           against ERP
  service  log in as test customer, open an old ticket with photos, new ticket + photo,
           saved gate code displays
  www      home, locations page, quote request form arrives in sales@
  docs     ten random PDFs, search box


HUB
  Not part of this. Last did it for real in January when the disk died: 2 h 15 min from
  Liam making the VM to people logging in, newest copy on the NAS was from the night
  before. Steps were: Liam makes an Ubuntu VM from his template on the HQ host, gives it
  10.1.4.22, mounts the NAS share, then

    apt install nginx mariadb-server php-fpm php-mysql php-gd php-xml php-mbstring php-curl
    mariadb -e "CREATE DATABASE hub"          (+ the hub user, details in wp-config.php)
    zcat /mnt/nas/webbackup/hub/hub_<date>.sql.gz | mariadb hub
    tar -xzf /mnt/nas/webbackup/hub/hub_<date>_files.tar.gz -C /
    (nginx site file comes out of the same tar)  nginx -t && systemctl restart nginx
```

## web\_inventory\_2026-08.xlsx

[Open the file](inputs/web_inventory_2026-08.xlsx) · Excel workbook, 13 KB

**Sheet: Sites**

| Web sites and applications |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Updated 2026-08-12 RR |   |   |   |   |   |   |   |   |   |   |   |
| Site | Address | Owner | What it does | Platform | Runs on | Database (GB) | Files that are not in git (GB) | Code repo | Certificate | Needs | Notes |
| Online store | shop.harrisburgrestsupply.com | Beatriz Gordon (E-commerce) | Public store and contractor accounts. About 130 orders on a weekday | WordPress 6.8 / WooCommerce 10, PHP 8.3 | web01 | shop\_prod (5.8) | /var/www/shop/shared<br>uploads, wp-config.php (42) | shop-site | Let's Encrypt | db01, ERP connector, Postlane, Corduroy Payments | Paid plugins are kept in the repo as zips |
| Service portal | service.harrisburgrestsupply.com | Sophia Gonzales (Service) | Repair tickets, technician job photos, customer gate and alarm codes. Live since February 2026 | Laravel 12, PHP 8.3 | app01 | service\_prod (1.9) | /srv/service-portal/shared<br>storage/ = job photos (64)<br>.env = settings | service-portal | Let's Encrypt | db01, Postlane | Gate and alarm codes are encrypted in the database with the APP\_KEY |
| Company site | www.harrisburgrestsupply.com<br>(bare domain redirects here) | Gloria Taylor (Marketing) | Public site, locations, quote request form | WordPress 6.8, PHP 8.3 | web01 | www\_prod (0.4) | /var/www/www/shared<br>uploads, wp-config.php (6) | www-site | Let's Encrypt | db01, Postlane | Form entries are stored in www\_prod as well as mailed to sales@ |
| Spec sheet library | docs.harrisburgrestsupply.com | Deborah Collins (Purchasing) | Manufacturer PDFs, cut sheets and manuals. Store product pages link to it | Static files, nginx | app01 | none | /srv/docs<br>PDFs, index pages, search index (38) | none, everything is in /srv/docs | Let's Encrypt | nothing | New PDFs loaded by Purchasing, mostly Thursdays |
| Staff hub | hub.harrisburgrestsupply.com<br>(internal only) | Jeffrey Olson (Operations) | Staff news, HR forms, holiday calendar | WordPress 6.7, PHP 8.3 | hq-web2 | hub on hq-web2 (0.2) | /var/www/hub<br>whole site (3.6) | none, whole folder is in the backup | none (http, internal) | HQ network, hq-nas1 | Stayed at HQ in the May move. No config playbook for it |
| ERP connector (repo erp-connector) is not a site but the store depends on it. It runs on web01 every 15 min: prices and stock from the ERP to the store, new orders from the store to the ERP. |   |   |   |   |   |   |   |   |   |   |   |
| If it cannot reach the ERP the store stays open on the last prices and stock it has. Orders wait in the store and go across at the next good run. Keeps no data of its own. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Servers**

| Servers |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Updated 2026-08-12 RR |   |   |   |   |   |   |   |   |   |   |
| Server | Location | Public IP | Private IP | OS | Size | Runs | Configured by | Off-site backup | In service | Notes |
| web01 | Trinity Cloud, Dallas (DAL1) | 198.51.100.21 (reserved) | 10.20.0.11 | Ubuntu 24.04 | 4 vCPU, 16 GB, 160 GB disk | Online store, www, ERP connector | server-config repo, role web01 | Coldbrook, Denver | 2026-05-16 |   |
| db01 | Trinity Cloud, Dallas (DAL1) | none | 10.20.0.12 | Ubuntu 24.04, MariaDB 10.11 | 4 vCPU, 32 GB, 80 GB disk | Databases for store, www and service portal | server-config repo, role db01 | Coldbrook, Denver | 2026-01-26 | Set up for the service portal, store and www databases moved here 2026-05-16. Database users and grants are made by the playbook, not the dumps |
| app01 | Trinity Cloud, Dallas (DAL1) | 198.51.100.34 (reserved) | 10.20.0.13 | Ubuntu 24.04 | 2 vCPU, 8 GB, 250 GB disk | Service portal, docs | server-config repo, role app01 | Coldbrook, Denver | 2026-01-26 | Service portal from the start, docs moved here 2026-05-17. Role covers the docs nginx site too |
| hq-web2 | HQ server room, 5100 block Harrisburg Blvd, ground floor | none | 10.1.4.22 | Ubuntu 22.04 VM on hq-hv1 | 2 vCPU, 4 GB, 60 GB disk | Staff hub | by hand | none | 2023-09-11 | Rebuilt January 2026 after disk failure. Backs up to hq-nas1, two racks over |
| hq-web1 | (was HQ server room) |   |   | Ubuntu 18.04 |   | nothing |   |   |   | RETIRED 2026-06-30. Disks wiped, went to recycling 2026-07-08 |
| Trinity sells its own server images as an add-on. We do not buy it, so the only backups of the Trinity servers are the ones we make. |   |   |   |   |   |   |   |   |   |   |
| Admin access to Trinity servers is SSH over WireGuard straight from our laptops, it does not go through HQ. Trinity web console is the fallback. |   |   |   |   |   |   |   |   |   |   |

**Sheet: People**

| People |   |   |   |   |
|---|---|---|---|---|
| Updated 2026-08-12 RR |   |   |   |   |
| Name | Job | Cell | Email | Part in web recovery |
| Josiah Thompson | Web Administrator (from 2026-08-10) | 713-555-0187 | josiah.thompson@harrisburgrestsupply.com | Leads web recovery, first call |
| Roger Rivera | Senior Web Administrator, moving to ERP project | 713-555-0119 | roger.rivera@harrisburgrestsupply.com | Second call through 2026-12-31. Away 2026-08-14 to 08-23 |
| Liam Marquez | Network and Systems Administrator | 713-555-0163 | liam.marquez@harrisburgrestsupply.com | Third call. Anything at HQ, VPN, the HQ firewall, virtual machines, NAS |
| Diana Wells | IT Manager | 713-555-0142 | diana.wells@harrisburgrestsupply.com | Declares the incident, tells the owners, approves spending. Plan owner |
| Jeffrey Olson | VP Operations | 713-555-0104 | jeffrey.olson@harrisburgrestsupply.com | Owner, staff hub. Declares if Diana cannot be reached |
| Beatriz Gordon | E-commerce Manager | 713-555-0156 | beatriz.gordon@harrisburgrestsupply.com | Owner, online store. Decides when the store reopens |
| Sophia Gonzales | Service Manager | 713-555-0171 | sophia.gonzales@harrisburgrestsupply.com | Owner, service portal |
| Gloria Taylor | Marketing Manager | 713-555-0138 | gloria.taylor@harrisburgrestsupply.com | Owner, www. Posts customer notices on social media |
| Deborah Collins | Purchasing Manager | 713-555-0125 | deborah.collins@harrisburgrestsupply.com | Owner, docs |

**Sheet: Vendors**

| Vendors |   |   |   |   |   |
|---|---|---|---|---|---|
| Updated 2026-08-12 RR |   |   |   |   |   |
| Vendor | What for | Account | Support | Hours | Who can call |
| Trinity Cloud Hosting | Servers: web01, db01, app01 (Dallas DAL1). Second site Atlanta ATL1, open to our account, nothing running there | TC-55190 | 888-555-0133, option 2<br>support@trinitycloudhosting.com | 24/7 | Josiah, Roger, Liam, Diana |
| Coldbrook Storage | Off-site backup copies, bucket hrs-web-backup, Denver | CB-HRS-4417 | 888-555-0176<br>help@coldbrookstorage.com | 24/7 for outages, otherwise Mon-Fri 8-6 MT | Josiah, Roger, Diana |
| Marlin DNS | Domain registration and public DNS | MD-20871 | 888-555-0109 | Mon-Fri 7-7 CT, web console any time | Josiah, Roger, Liam |
| Postlane | Outgoing mail from the sites, incoming company mail | PL-7730-H | support@postlane.com | 24/7 by ticket | Josiah, Roger, Liam |
| Corduroy Payments | Card payments in the store | Merchant 4480-112-903 | 888-555-0158 | 24/7 | Beatriz, Diana |
| GitHub | Code repos, organization harrisburg-supply | harrisburg-supply | web ticket only |   | Josiah, Roger |

**Sheet: Keys and access**

| Where the keys are (no secrets in this file!) |   |   |
|---|---|---|
| Updated 2026-08-12 RR |   |   |
| What | Where it is kept | Who has it |
| Backup repository passwords (one each for db01, web01, app01). Without them the backups cannot be opened | Password manager, vault "Web Infrastructure", items "restic db01 / web01 / app01". Also on each server in /etc/restic/pw | Josiah, Roger, Liam, Diana |
| Coldbrook storage keys and console login | Same vault, "Coldbrook" | Josiah, Roger, Liam, Diana |
| Ansible vault password (needed to run the config and deploy playbooks) | Same vault, "Ansible vault" | Josiah, Roger, Liam |
| Trinity console login | Same vault, "Trinity console". Second factor is on each person's phone | Josiah, Roger, Liam, Diana |
| Marlin DNS, Postlane and GitHub logins | Same vault, one item each | Josiah, Roger, Liam |
| Root password for hq-web2 | Same vault, "hq-web2" | Roger, Liam |
| Emergency kit for the password manager | Sealed envelope, fire safe, San Antonio branch office | Diana, Jeffrey |
| The password manager is a cloud service. It works from any laptop or phone and does not depend on HQ or Trinity. |   |   |
