# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## IT-014\_Backup\_Standard\_rev3.pdf

[Open the file](inputs/IT-014_Backup_Standard_rev3.pdf) · PDF, 37 KB

```
--- page 1 of 2 ---
Peone Prairie Seed Genetics   IT-014 rev 3   Internal
Page 1
Backup Standard: Research Computing
Document
IT-014
Revision
3
In force from
1 August 2026
Replaces
Rev 2, 12 February 2024
Owner
Julie Jensen, IT Manager
Approved
Charles Kealoha, Director of Operations, 17 July
2026
1. Scope
This standard covers the nightly backup of the genomics analysis server (hangman) to the backup NAS. Office file
shares and laptops are covered by IT-011.
2. What is backed up every night
Area
What it covers
Raw sequencer runs
Every folder a sequencer writes to, complete run folders
Projects
All project folders under /data/projects, less the items in section 3
Reference
Genome assemblies, annotation and index files under /data/reference
Home folders
/home, less the items in section 3
Server configuration
/etc
Pipelines
The folder that holds the production pipelines and their settings
LIMS database
A dump of genolims taken the same night, with the database roles
3. What is not backed up
These can be made again or downloaded again and are left out so that they do not fill the NAS:
•
/data/scratch
•
the work and .nextflow folders that Nextflow leaves at the top of each project folder
•
conda package caches (pkgs) and .cache in home folders, whichever conda installer the person used
•
files ending in .tmp
4. How long snapshots are kept
Kind
Which snapshot
How many
Daily
Every complete nightly snapshot
The 14 most recent
Weekly
The first complete snapshot of each week, Sunday to Saturday
The 8 most recent
Monthly
The first complete snapshot of each calendar month
The 12 most recent
One snapshot may count as more than one kind. A snapshot is removed only when it no longer counts as any of
them. Rev 2 kept daily snapshots for 30 days and had no weekly or monthly ones.
A snapshot belongs to the date on which it started.
5. How the job must behave
1
It starts after 19:00, is normally finished by 06:00, and does not run into the server's patching window.

--- page 2 of 2 ---
Peone Prairie Seed Genetics   IT-014 rev 3   Internal
Page 2
2
It confirms that the NAS is mounted before it writes anything.
3
It does not start a snapshot when less than 10% of the NAS share is free.
4
Two copies of the job never run at the same time.
5
A snapshot is complete only when every area in section 2 has copied without error and the database dump has
been read back. An incomplete snapshot has a name that shows it is incomplete, and it does not count
towards section 4.
6
Files that disappear while the copy is running, such as temporary pipeline files, are reported as a warning. They
do not make the snapshot incomplete.
7
Old snapshots are removed only after that night's snapshot is complete.
8
It sends one message a night to genomics-ops@peoneprairieseed.com. The subject line says OK, WARNING or
FAILED.
9
Its logs are kept for at least 90 days.
6. Restore tests
After any change to the backup job, and once a quarter otherwise, one file from each file area is restored to a
scratch folder and compared with the original, and the database dump is listed with pg_restore. The person who
does the test records the date and result in the IT change log.
7. Revision history
Rev
Date
Change
1
9 March 2021
First issue
2
12 February 2024
Daily snapshots kept 30 days instead of 60. Exclusions added
3
1 August 2026
Weekly and monthly snapshots. Section 5 rewritten. Covers the new NAS and the second
sequencer
```

## backup\_hangman.conf

[Open the file](inputs/backup_hangman.conf) · CONF file, 1 KB

```
# /etc/backup_hangman.conf - read by /usr/local/sbin/backup_hangman.sh

# backup NAS (latah)
DEST=/mnt/backup/hangman

# what to back up
SOURCES="/data/runs /data/projects /data/reference /home /etc /opt/pipelines"
EXCLUDES=/etc/backup_hangman.exclude

# LIMS database
PGBIN=/usr/pgsql-12/bin
PGDB=genolims

KEEP_DAYS=30
MAILTO=bioinf-admin@peoneprairieseed.com
```

## backup\_hangman.exclude

[Open the file](inputs/backup_hangman.exclude) · EXCLUDE file, 1 KB

```
# /etc/backup_hangman.exclude
# stuff we don't want on the NAS  (aray 2024-02)
/data/scratch/
/data/projects/*/work/
/data/projects/*/.nextflow/
/home/*/.cache/
/home/*/miniconda3/pkgs/
*.tmp
.DS_Store
```

## backup\_hangman.log

[Open the file](inputs/backup_hangman.log) · log, 79 KB

```
==== Thu Jul 16 01:30:01 PDT 2026 starting backup to /mnt/backup/hangman/2026-07-16 (last: 2026-07-15)
could not change directory to "/root": Permission denied
-- genolims dump done
-- /data/runs

Number of files: 2,976,091 (reg: 2,914,203, dir: 61,877, link: 11)
Number of created files: 61,876 (dir: 61,876)
Number of deleted files: 0
Number of regular files transferred: 0
Total file size: 12,273,083,796,684 bytes
Total transferred file size: 0 bytes
Literal data: 0 bytes
Matched data: 0 bytes
File list size: 4,915,200
File list generation time: 0.003 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 110,116,211
Total bytes received: 2,537,307

sent 110,116,211 bytes  received 2,537,307 bytes  162,767.24 bytes/sec
total size is 12,273,083,796,684  speedup is 108,945.41
-- /data/projects

Number of files: 6,530,859 (reg: 6,126,541, dir: 402,444, link: 1,874)
Number of created files: 408,566 (reg: 6,123, dir: 402,443)
Number of deleted files: 0
Number of regular files transferred: 6,123
Total file size: 10,255,663,281,400 bytes
Total transferred file size: 81,959,499,000 bytes
Literal data: 81,959,499,000 bytes
Matched data: 0 bytes
File list size: 10,747,904
File list generation time: 0.009 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 82,221,594,547
Total bytes received: 16,617,095

sent 82,221,594,547 bytes  received 16,617,095 bytes  35,531,314.35 bytes/sec
total size is 10,255,663,281,400  speedup is 124.71
-- /data/reference

Number of files: 19,747 (reg: 18,442, dir: 1,209, link: 96)
Number of created files: 1,208 (dir: 1,208)
Number of deleted files: 0
Number of regular files transferred: 0
Total file size: 1,429,472,490,291 bytes
Total transferred file size: 0 bytes
Literal data: 0 bytes
Matched data: 0 bytes
File list size: 65,536
File list generation time: 0.008 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 731,171
Total bytes received: 50,321

sent 731,171 bytes  received 50,321 bytes  170,173.47 bytes/sec
total size is 1,429,472,490,291  speedup is 1,829,158.19
-- /home

Number of files: 2,497,538 (reg: 2,205,050, dir: 262,270, link: 30,218)
Number of created files: 263,672 (reg: 1,403, dir: 262,269)
Number of deleted files: 0
Number of regular files transferred: 1,403
Total file size: 608,010,552,776 bytes
Total transferred file size: 2,181,443,139 bytes
Literal data: 2,181,443,139 bytes
Matched data: 0 bytes
File list size: 4,128,768
File list generation time: 0.005 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 2,274,472,129
Total bytes received: 10,780,287

sent 2,274,472,129 bytes  received 10,780,287 bytes  3,802,281.67 bytes/sec
total size is 608,010,552,776  speedup is 266.06
-- /etc

Number of files: 3,514 (reg: 2,614, dir: 498, link: 402)
Number of created files: 500 (reg: 3, dir: 497)
Number of deleted files: 0
Number of regular files transferred: 3
Total file size: 33,202,205 bytes
Total transferred file size: 23,583 bytes
Literal data: 23,583 bytes
Matched data: 0 bytes
File list size: 65,536
File list generation time: 0.008 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 154,309
Total bytes received: 20,784

sent 154,309 bytes  received 20,784 bytes  214,198.36 bytes/sec
total size is 33,202,205  speedup is 189.63
-- /opt/pipelines

Number of files: 47,209 (reg: 41,877, dir: 5,120, link: 212)
Number of created files: 5,119 (dir: 5,119)
Number of deleted files: 0
Number of regular files transferred: 0
Total file size: 39,513,699,123 bytes
Total transferred file size: 0 bytes
Literal data: 0 bytes
Matched data: 0 bytes
File list size: 131,072
File list generation time: 0.001 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 1,746,972
Total bytes received: 210,450

sent 1,746,972 bytes  received 210,450 bytes  178,290.47 bytes/sec
total size is 39,513,699,123  speedup is 20,186.60
==== Thu Jul 16 02:35:16 PDT 2026 finished
==== Fri Jul 17 01:30:01 PDT 2026 starting backup to /mnt/backup/hangman/2026-07-17 (last: 2026-07-16)
could not change directory to "/root": Permission denied
-- genolims dump done
-- /data/runs

Number of files: 2,996,288 (reg: 2,934,080, dir: 62,197, link: 11)
Number of created files: 82,073 (reg: 19,877, dir: 62,196)
Number of deleted files: 0
Number of regular files transferred: 19,877
Total file size: 12,339,577,796,329 bytes
Total transferred file size: 66,493,999,645 bytes
Literal data: 66,493,999,645 bytes
Matched data: 0 bytes
File list size: 4,915,200
File list generation time: 0.001 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 66,622,366,274
Total bytes received: 2,928,483

sent 66,622,366,274 bytes  received 2,928,483 bytes  51,198,946.32 bytes/sec
total size is 12,339,577,796,329  speedup is 185.21
-- /data/projects

Number of files: 6,537,543 (reg: 6,133,020, dir: 402,649, link: 1,874)
Number of created files: 409,127 (reg: 6,479, dir: 402,648)
Number of deleted files: 0
Number of regular files transferred: 6,479
Total file size: 10,340,507,636,092 bytes
Total transferred file size: 84,844,354,692 bytes
Literal data: 84,844,354,692 bytes
Matched data: 0 bytes
File list size: 10,747,904
File list generation time: 0.008 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 85,107,426,657
Total bytes received: 16,632,129

sent 85,107,426,657 bytes  received 16,632,129 bytes  37,257,943.92 bytes/sec
total size is 10,340,507,636,092  speedup is 121.48
-- /data/reference

Number of files: 19,747 (reg: 18,442, dir: 1,209, link: 96)
Number of created files: 1,208 (dir: 1,208)
Number of deleted files: 0
Number of regular files transferred: 0
Total file size: 1,429,472,490,291 bytes
Total transferred file size: 0 bytes
Literal data: 0 bytes
Matched data: 0 bytes
File list size: 65,536
File list generation time: 0.008 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 730,871
Total bytes received: 50,178

sent 730,871 bytes  received 50,178 bytes  170,077.01 bytes/sec
total size is 1,429,472,490,291  speedup is 1,830,195.66
-- /home

Number of files: 2,497,860 (reg: 2,205,296, dir: 262,346, link: 30,218)
Number of created files: 263,822 (reg: 1,477, dir: 262,345)
Number of deleted files: 0
Number of regular files transferred: 1,477
Total file size: 608,090,792,531 bytes
Total transferred file size: 641,918,044 bytes
Literal data: 641,918,044 bytes
Matched data: 0 bytes
File list size: 4,128,768
File list generation time: 0.003 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 734,586,849
Total bytes received: 10,785,072

sent 734,586,849 bytes  received 10,785,072 bytes  1,270,489.89 bytes/sec
total size is 608,090,792,531  speedup is 815.82
-- /etc

Number of files: 3,516 (reg: 2,616, dir: 498, link: 402)
Number of created files: 499 (reg: 2, dir: 497)
Number of deleted files: 0
Number of regular files transferred: 2
Total file size: 33,210,917 bytes
Total transferred file size: 8,712 bytes
Literal data: 8,712 bytes
Matched data: 0 bytes
File list size: 65,536
File list generation time: 0.001 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 139,675
Total bytes received: 20,793

sent 139,675 bytes  received 20,793 bytes  196,229.54 bytes/sec
total size is 33,210,917  speedup is 206.96
-- /opt/pipelines

Number of files: 47,209 (reg: 41,877, dir: 5,120, link: 212)
Number of created files: 5,119 (dir: 5,119)
Number of deleted files: 0
Number of regular files transferred: 0
Total file size: 39,513,699,123 bytes
Total transferred file size: 0 bytes
Literal data: 0 bytes
Matched data: 0 bytes
File list size: 131,072
File list generation time: 0.005 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 1,747,160
Total bytes received: 210,456

sent 1,747,160 bytes  received 210,456 bytes  178,308.14 bytes/sec
total size is 39,513,699,123  speedup is 20,184.60
==== Fri Jul 17 02:44:38 PDT 2026 finished
==== Sat Jul 18 01:30:01 PDT 2026 starting backup to /mnt/backup/hangman/2026-07-18 (last: 2026-07-17)
could not change directory to "/root": Permission denied
-- genolims dump done
-- /data/runs

Number of files: 3,014,821 (reg: 2,952,291, dir: 62,519, link: 11)
Number of created files: 80,729 (reg: 18,211, dir: 62,518)
Number of deleted files: 0
Number of regular files transferred: 18,211
Total file size: 12,409,764,817,251 bytes
Total transferred file size: 70,187,020,922 bytes
Literal data: 70,187,020,922 bytes
Matched data: 0 bytes
File list size: 4,980,736
File list generation time: 0.005 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 70,316,876,282
Total bytes received: 2,910,128

sent 70,316,876,282 bytes  received 2,910,128 bytes  52,050,137.00 bytes/sec
total size is 12,409,764,817,251  speedup is 176.48
-- /data/projects

Number of files: 6,537,614 (reg: 6,133,091, dir: 402,649, link: 1,874)
Number of created files: 402,719 (reg: 71, dir: 402,648)
Number of deleted files: 0
Number of regular files transferred: 71
Total file size: 10,342,890,519,803 bytes
Total transferred file size: 2,382,883,711 bytes
Literal data: 2,382,883,711 bytes
Matched data: 0 bytes
File list size: 10,747,904
File list generation time: 0.002 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 2,625,364,453
Total bytes received: 16,510,162

sent 2,625,364,453 bytes  received 16,510,162 bytes  1,713,665.71 bytes/sec
total size is 10,342,890,519,803  speedup is 3,914.98
-- /data/reference

Number of files: 19,747 (reg: 18,442, dir: 1,209, link: 96)
Number of created files: 1,208 (dir: 1,208)
Number of deleted files: 0
Number of regular files transferred: 0
Total file size: 1,429,472,490,291 bytes
Total transferred file size: 0 bytes
Literal data: 0 bytes
Matched data: 0 bytes
File list size: 65,536
File list generation time: 0.004 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 731,114
Total bytes received: 50,433

sent 731,114 bytes  received 50,433 bytes  170,185.45 bytes/sec
total size is 1,429,472,490,291  speedup is 1,829,029.46
-- /home

Number of files: 2,497,987 (reg: 2,205,423, dir: 262,346, link: 30,218)
Number of created files: 263,112 (reg: 767, dir: 262,345)
Number of deleted files: 0
Number of regular files transferred: 767
Total file size: 608,557,826,563 bytes
Total transferred file size: 3,736,272,262 bytes
Literal data: 3,736,272,262 bytes
Matched data: 0 bytes
File list size: 4,128,768
File list generation time: 0.003 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 3,829,660,622
Total bytes received: 10,771,490

sent 3,829,660,622 bytes  received 10,771,490 bytes  6,239,305.98 bytes/sec
total size is 608,557,826,563  speedup is 158.46
-- /etc

Number of files: 3,516 (reg: 2,616, dir: 498, link: 402)
Number of created files: 497 (dir: 497)
Number of deleted files: 0
Number of regular files transferred: 0
Total file size: 33,210,917 bytes
Total transferred file size: 0 bytes
Literal data: 0 bytes
Matched data: 0 bytes
File list size: 65,536
File list generation time: 0.002 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 130,222
Total bytes received: 20,997

sent 130,222 bytes  received 20,997 bytes  184,937.91 bytes/sec
total size is 33,210,917  speedup is 219.62
-- /opt/pipelines

Number of files: 47,209 (reg: 41,877, dir: 5,120, link: 212)
Number of created files: 5,119 (dir: 5,119)
Number of deleted files: 0
Number of regular files transferred: 0
Total file size: 39,513,699,123 bytes
Total transferred file size: 0 bytes
Literal data: 0 bytes
Matched data: 0 bytes
File list size: 131,072
File list generation time: 0.009 seconds
File list transfer time: 0.000 seconds
Total bytes sent: 1,747,697
Total bytes received: 210,112

sent 1,747,697 bytes  received 210,112 bytes  178,325.72 bytes/sec
total size is 39,513,699,123  speedup is 20,182.61
==== Sat Jul 18 02:33:16 PDT 2026 finished
==== Sun Jul 19 01:30:01 PDT 2026 starting backup to /mnt/backup/hangman/2026-07-19 (last: 2026-07-18)
could not change directory to "/root": Permission denied
-- genolims dump done

… (the rest is in the original file)
```

## backup\_hangman.sh

[Open the file](inputs/backup_hangman.sh) · shell script, 1 KB

```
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
```

## crontab\_root.txt

[Open the file](inputs/crontab_root.txt) · text, 1 KB

```
# crontab -l -u root   hangman   pulled 2026-08-11 mwest
MAILTO=bioinf-admin@peoneprairieseed.com
PATH=/usr/local/sbin:/usr/local/bin:/usr/sbin:/usr/bin

# nightly backup to NAS
30 1 * * *     /usr/local/sbin/backup_hangman.sh >> /var/log/backup_hangman.log 2>&1

# RAID scrub, first Saturday
0 6 1-7 * *    [ "$(date +\%u)" = 6 ] && echo check > /sys/block/md0/md/sync_action

# genotyping pipeline on whatever came off the sequencers (usually done by 23:30)
0 22 * * 1-5   su - pipeline -c '/srv/pipelines/ampgeno/run_nightly.sh' >> /var/log/ampgeno_nightly.log 2>&1

# plate reader export from the seed lab PC
*/15 6-19 * * 1-5   /usr/local/bin/pull_plates.sh > /dev/null

# clear scratch over 45 days
15 4 * * 6     find /data/scratch -type f -mtime +45 -delete
```

## hangman\_is\_back\_up.eml

[Open the file](inputs/hangman_is_back_up.eml) · email, 2 KB

```
From: Marvin West <mwest@peoneprairieseed.com>
To: Genomics Ops <genomics-ops@peoneprairieseed.com>
Cc: Julie Jensen <jjensen@peoneprairieseed.com>
Date: Mon, 27 Jul 2026 07:52:18 -0700
Subject: hangman is back up - what changed this weekend

Morning all,

hangman came back at about 16:30 Sunday. It was down from 18:00 Friday.
Please log in and kick the tires. What is different:

- OS: Rocky 8.10 to Rocky 9.6.

- Postgres: genolims went from 12 to 16.9 with pg_upgrade. Same port, same
  logins, LIMS is talking to it. The version 12 client programs are still
  installed until I'm sure nothing calls them, I'll take them off in
  September.

- Backup NAS: latah is retired. The new one is palouse, 40 TB for hangman,
  mounted at /mnt/palouse_backup. I copied the last good snapshot off
  latah (Friday 24 July) to /mnt/palouse_backup/hangman/2026-07-24 with
  hard links, owners and times kept, and checked it against the original.
  Root on hangman is root on the share, so ownership will carry over.
  Older snapshots on latah went to tape with Julie's group and they hold
  those for a year.

- Pipelines: /opt/pipelines moved to /srv/pipelines because / was getting
  tight. Emeka has updated the paths in the pipelines themselves.

- NextSeq 2000: it writes to /data/runs_ns2k, not /data/runs. The old
  NextSeq 550 still goes to /data/runs.

- Patching: hangman now patches itself and reboots every Sunday at 02:00.
  Allow until 03:00.

- Mail: reminder that the bioinf-admin list was deleted at the end of
  June. Use genomics-ops@ for anything automated.

I did not go through the cron jobs or any of the genomics scripts beyond
checking that the pipeline one runs. Those are yours.

Marvin

Marvin West
Systems Administrator, IT
Peone Prairie Seed Genetics
Spokane, WA
```

## hangman\_snapshot\_2026-08-11.txt

[Open the file](inputs/hangman_snapshot_2026-08-11.txt) · text, 8 KB

```
hangman - pulled for Heather, Tue 2026-08-11, as root, starting 08:41   (mwest)

# cat /etc/rocky-release; uname -r; uptime -s
Rocky Linux release 9.6 (Blue Onyx)
5.14.0-570.28.1.el9_6.x86_64
2026-08-09 02:17:44

# df -hT -x tmpfs -x devtmpfs
Filesystem                             Type  Size  Used Avail Use% Mounted on
/dev/mapper/rl-root                    xfs    70G   70G  214M 100% /
/dev/nvme0n1p2                         xfs   960M  412M  549M  43% /boot
/dev/mapper/rl-var                     xfs   120G   31G   90G  26% /var
/dev/mapper/rl-home                    xfs   1.5T  584G  952G  39% /home
/dev/md0                               xfs    62T   30T   33T  47% /data
palouse:/volume1/hangman_backup        nfs4   40T   23T   18T  57% /mnt/palouse_backup

# grep -v '^$' /etc/fstab | tail -5
/dev/mapper/rl-home      /home                 xfs    defaults                      0 0
UUID=6a0e2b1c-93d7-4c55-8f0e-2d1b7a44c9e3 /data xfs   defaults,noatime              0 0
palouse:/volume1/hangman_backup /mnt/palouse_backup nfs4 rw,hard,noatime,_netdev    0 0
# latah retired 2026-07-25
#latah:/volume2/hangman   /mnt/backup           nfs    rw,hard,vers=3,_netdev        0 0

# mountpoint /mnt/backup; mountpoint /mnt/palouse_backup
/mnt/backup is not a mountpoint
/mnt/palouse_backup is a mountpoint

# du -sh /mnt/backup/hangman; ls -l /mnt/backup/hangman
57G	/mnt/backup/hangman
total 0
drwxr-xr-x. 7 root root 62 Jul 27 01:42 2026-07-27
drwxr-xr-x. 7 root root 62 Jul 28 01:32 2026-07-28
drwxr-xr-x. 7 root root 62 Jul 29 01:32 2026-07-29
drwxr-xr-x. 7 root root 62 Jul 30 01:32 2026-07-30
drwxr-xr-x. 7 root root 62 Jul 31 01:31 2026-07-31
drwxr-xr-x. 7 root root 62 Aug  1 01:32 2026-08-01
drwxr-xr-x. 7 root root 62 Aug  2 01:32 2026-08-02
drwxr-xr-x. 7 root root 62 Aug  3 01:31 2026-08-03
drwxr-xr-x. 7 root root 62 Aug  4 01:31 2026-08-04
drwxr-xr-x. 7 root root 62 Aug  5 01:32 2026-08-05
drwxr-xr-x. 7 root root 62 Aug  6 01:31 2026-08-06
drwxr-xr-x. 7 root root 62 Aug  7 01:31 2026-08-07
drwxr-xr-x. 7 root root 62 Aug  8 01:32 2026-08-08
drwxr-xr-x. 7 root root 62 Aug  9 01:31 2026-08-09
drwxr-xr-x. 7 root root 62 Aug 10 01:32 2026-08-10
drwxr-xr-x. 7 root root 62 Aug 11 01:31 2026-08-11

# ls -l /mnt/backup/hangman/*/db/ | grep gz | tail -4
-rw-r--r--. 1 root root 20 Aug  8 01:30 genolims_2026-08-08.sql.gz
-rw-r--r--. 1 root root 20 Aug  9 01:30 genolims_2026-08-09.sql.gz
-rw-r--r--. 1 root root 20 Aug 10 01:30 genolims_2026-08-10.sql.gz
-rw-r--r--. 1 root root 20 Aug 11 01:30 genolims_2026-08-11.sql.gz

# ls -l /mnt/palouse_backup/hangman
total 0
drwxr-xr-x. 7 root root 62 Jul 24 01:34 2026-07-24

# ls -l /mnt/palouse_backup/hangman/2026-07-24/db
total 1503412
-rw-r--r--. 1 root root 1539493207 Jul 24 01:34 genolims_2026-07-24.sql.gz

# cd /mnt/palouse_backup/hangman/2026-07-24; du -s -BG data/* home etc opt/pipelines db
9665G	data/projects
1331G	data/reference
11471G	data/runs
571G	home
1G	etc
37G	opt/pipelines
2G	db

# du -s -BG data/projects/*/work      (same folder)
171G	data/projects/BAR_AmpSeq_2025/work
96G	data/projects/BAR_MaltQTL/work
188G	data/projects/CP_Ascochyta_GBS/work
322G	data/projects/HRS_FHB_panel/work
204G	data/projects/LEN_Aphanomyces_GWAS/work
118G	data/projects/PEA_SeedProtein/work
702G	data/projects/SWW_GBS_2024/work
884G	data/projects/SWW_GBS_2025/work
968G	data/projects/SWW_GBS_2026/work
371G	data/projects/SWW_StripeRust_Yr/work
486G	data/projects/WW_Exome_parents/work
177G	data/projects/ampgeno_nightly/work

# ls /data; ls /srv; ls /opt
projects  reference  runs  runs_ns2k  scratch
pipelines
illumina  nvidia

# du -s -BG /data/* /home /etc /srv/pipelines
10106G	/data/projects
1331G	/data/reference
11612G	/data/runs
784G	/data/runs_ns2k
5904G	/data/scratch
580G	/home
1G	/etc
38G	/srv/pipelines

# du -s -BG /data/runs_ns2k/*          (260810 still running)
164G	/data/runs_ns2k/260728_VH01187_1_AAG7KT2M5
177G	/data/runs_ns2k/260730_VH01187_2_AAG7KW3M5
181G	/data/runs_ns2k/260803_VH01187_3_AAGCL4VM5
174G	/data/runs_ns2k/260806_VH01187_4_AAGCN8HM5
88G	/data/runs_ns2k/260810_VH01187_5_AAGD26YM5

# du -s -BG /data/projects/*
402G	/data/projects/BAR_AmpSeq_2025
288G	/data/projects/BAR_MaltQTL
344G	/data/projects/CP_Ascochyta_GBS
121G	/data/projects/DUR_Cadmium_Cdu1
617G	/data/projects/HRS_FHB_panel
455G	/data/projects/LEN_Aphanomyces_GWAS
263G	/data/projects/PEA_SeedProtein
1384G	/data/projects/SWW_GBS_2024
1721G	/data/projects/SWW_GBS_2025
1938G	/data/projects/SWW_GBS_2026
836G	/data/projects/SWW_StripeRust_Yr
1092G	/data/projects/WW_Exome_parents
548G	/data/projects/ampgeno_nightly
97G	/data/projects/seedlot_purity_QC

# du -s -BG /data/projects/*/work
171G	/data/projects/BAR_AmpSeq_2025/work
96G	/data/projects/BAR_MaltQTL/work
188G	/data/projects/CP_Ascochyta_GBS/work
322G	/data/projects/HRS_FHB_panel/work
239G	/data/projects/LEN_Aphanomyces_GWAS/work
118G	/data/projects/PEA_SeedProtein/work
702G	/data/projects/SWW_GBS_2024/work
884G	/data/projects/SWW_GBS_2025/work
1127G	/data/projects/SWW_GBS_2026/work
371G	/data/projects/SWW_StripeRust_Yr/work
486G	/data/projects/WW_Exome_parents/work
193G	/data/projects/ampgeno_nightly/work

# du -s -BG /home/*; du -s -BG /home/*/mini*/pkgs
64G	/home/aray
118G	/home/cowens
97G	/home/ewright
41G	/home/hkelly
156G	/home/jnichols
71G	/home/pipeline
33G	/home/tmunoz
11G	/home/aray/miniconda3/pkgs
19G	/home/cowens/miniconda3/pkgs
23G	/home/ewright/miniforge3/pkgs
7G	/home/hkelly/miniconda3/pkgs
34G	/home/jnichols/miniforge3/pkgs
28G	/home/pipeline/miniforge3/pkgs

# ls -d /usr/pgsql-*; systemctl is-active postgresql-16 postgresql-12
/usr/pgsql-12
/usr/pgsql-16
active
inactive

# sudo -u postgres /usr/pgsql-16/bin/psql -c 'select version()' -At; ... -c '\l+' | cut -c1-70
PostgreSQL 16.9 on x86_64-pc-linux-gnu, compiled by gcc (GCC) 11.5.0 20240719 (Red Hat 11.5.0-5), 64-bit
 genolims  | lims_owner | UTF8 | 9871 MB
 postgres  | postgres   | UTF8 | 7501 kB
 template0 | postgres   | UTF8 | 7345 kB
 template1 | postgres   | UTF8 | 7573 kB

# sudo -u postgres /usr/pgsql-16/bin/psql -Atc 'select rolname from pg_roles' | grep -v ^pg_
postgres
lims_owner
lims_app
lims_ro
ampgeno

# rpm -q rsync s-nail util-linux-core postgresql16 postgresql12
rsync-3.2.5-3.el9.x86_64
s-nail-14.9.22-6.el9.x86_64
util-linux-core-2.37.4-21.el9.x86_64
postgresql16-16.9-1PGDG.rhel9.x86_64
postgresql12-12.22-1PGDG.rhel8.x86_64

# ls -l /usr/local/sbin /etc/backup_hangman* /var/log/backup_hangman.log
-rw-r--r--. 1 root root    202 Feb  6  2024 /etc/backup_hangman.exclude
-rw-r--r--. 1 root root    362 Feb  6  2024 /etc/backup_hangman.conf
-rw-r--r--. 1 root root 80514 Aug 11 01:31 /var/log/backup_hangman.log

/usr/local/sbin:
-rwxr-xr-x. 1 root root   1125 Feb  6  2024 backup_hangman.sh

# cat /etc/logrotate.d/backup_hangman
/var/log/backup_hangman.log {
    monthly
    rotate 3
    compress
    missingok
}

# grep bioinf-admin /var/log/maillog | tail -3
Aug  9 01:31:47 hangman postfix/smtp[56684]: 22432E1F36: to=<bioinf-admin@peoneprairieseed.com>, relay=mx1.peoneprairieseed.com[10.20.0.25]:25, delay=0.4, dsn=5.1.1, status=bounced (host mx1.peoneprairieseed.com[10.20.0.25] said: 550 5.1.1 <bioinf-admin@peoneprairieseed.com>: Recipient address rejected: User unknown (in reply to RCPT TO command))
Aug 10 01:32:03 hangman postfix/smtp[237444]: 2E61E9F73E: to=<bioinf-admin@peoneprairieseed.com>, relay=mx1.peoneprairieseed.com[10.20.0.25]:25, delay=0.3, dsn=5.1.1, status=bounced (host mx1.peoneprairieseed.com[10.20.0.25] said: 550 5.1.1 <bioinf-admin@peoneprairieseed.com>: Recipient address rejected: User unknown (in reply to RCPT TO command))
Aug 11 01:31:49 hangman postfix/smtp[130992]: 03A6770D70: to=<bioinf-admin@peoneprairieseed.com>, relay=mx1.peoneprairieseed.com[10.20.0.25]:25, delay=0.5, dsn=5.1.1, status=bounced (host mx1.peoneprairieseed.com[10.20.0.25] said: 550 5.1.1 <bioinf-admin@peoneprairieseed.com>: Recipient address rejected: User unknown (in reply to RCPT TO command))
```
