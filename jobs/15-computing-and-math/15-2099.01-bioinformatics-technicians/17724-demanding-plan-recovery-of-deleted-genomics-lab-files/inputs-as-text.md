# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CHG0048817\_finley\_rebuild.docx

[Open the file](inputs/CHG0048817_finley_rebuild.docx) · Word document, 38 KB

#### Change record CHG0048817

finley: operating system rebuild and tape drive replacement

| **Field**    | **Entry**                                                                                             |
|--------------|-------------------------------------------------------------------------------------------------------|
| Requested by | Dana Walker, Genomics Data Systems                                                                    |
| Implementer  | Terry Murphy, Infrastructure Services                                                                 |
| Window       | Fri 10 Jul 2026 18:00 to Sat 11 Jul 2026 18:00                                                        |
| Systems      | finley (Rocky Linux 8.10 to 9.6, clean install on the system disk). gasconade and niangua not touched |
| Status       | Closed, successful. 11 Jul 2026 15:40                                                                 |

##### What was done

| **When**  | **Step**                                                                                                                                    |
|-----------|---------------------------------------------------------------------------------------------------------------------------------------------|
| Fri 17:20 | File manifest for /data refreshed and saved (3,613 files, md5 redone for anything changed since the last one)                               |
| Fri 18:05 | Users out. Services stopped. /data unmounted                                                                                                |
| Fri 18:30 | Carry-over files copied to niangua (list below)                                                                                             |
| Sat 08:10 | Saturday tape job skipped. System disk image taken, then wiped                                                                              |
| Sat 10:45 | Rocky 9.6 installed from the standard corporate kickstart                                                                                   |
| Sat 12:20 | Carry-over files put back. Volume group imported, /data mounted                                                                             |
| Sat 12:30 | LTO-7 drive removed, LTO-8 drive fitted. 70 minutes in all: shutdown, cabling, firmware check, boot, write and read test on a new cartridge |
| Sat 14:30 | Post checks. Users back in at 15:40                                                                                                         |

##### Carried over from the old system

| **Item**                                                                 | **Checked** |
|--------------------------------------------------------------------------|-------------|
| /etc/fstab, /etc/exports, /etc/hosts                                     | Yes         |
| Local accounts and groups (genpipe, iscansvc, lab staff), /etc/sudoers.d | Yes         |
| root and genpipe crontabs                                                | Yes         |
| /opt/genlab (scripts)                                                    | Yes         |
| /var/lib/genlab (tape catalog, pool list, stamps), /var/log/genlab       | Yes         |
| SSH host keys, root authorized_keys                                      | Yes         |

Everything else on the system disk is stock Rocky 9.6. The image of the old disk was kept for 7 days and then released, per Infrastructure standard.

##### Hardware

External SAS card has two connectors. One runs the /data disk shelf, the other the tape drive, so finley takes one tape drive at a time. finley must be shut down to change it. gasconade and niangua have no SAS connector.

New drive is a single unit with no autoloader. Cartridges are changed by hand. Old drive boxed and sent to cage B as surplus.

##### Post checks

| **Check**                                   | **Result**               |
|---------------------------------------------|--------------------------|
| /data mounted, space used                   | 21.5 TiB, matches Friday |
| File count under /data                      | 3,613, matches manifest  |
| Array status                                | Optimal, no rebuild      |
| NFS from niangua                            | OK                       |
| Cron running                                | OK, crond active         |
| Tape write and read (GL0501L8, then erased) | OK, 291 MB/s             |
| Sample pipeline run by S. Guzman            | OK                       |

##### Follow-up

- July full (failed 4 Jul on GL0407L7) to be re-run. Booked with at for Fri 24 Jul 22:00. Uses GL0405, GL0406, GL0408 and GL0403.

- GL0407L7 withdrawn.

- Old LTO-7 drive to surplus, ticket SUR-3316.

- gasconade to move to Rocky 9 in September.

## SOP\_GSL-IT-007\_backup\_and\_recovery.pdf

[Open the file](inputs/SOP_GSL-IT-007_backup_and_recovery.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
GSL-IT-007 rev 5
Page 1
Backup and Recovery of Laboratory Data
Sac River Producers Cooperative, Genomics Services Laboratory  |  SOP GSL-IT-007, revision 5  |  Effective 2
March 2026  |  Owner: Dana Walker
1. Scope
All files under /data on finley. Pipeline scratch (/scratch) is not backed up. Home directories are covered by
Infrastructure Services.
2. Data tiers
Tier
What it covers
Kept for
1
Food safety sequencing. These are quality records and may be asked for by
customers, auditors or regulators
5 years
2
Alignments, call sets, references, partner data, array data, and closed projects
with a royalty agreement
Life of the project plus 7
years
3
Run FASTQ from the livestock sequencers
120 days after reporting
3. Copies made
Copy
When
Covers
Kept
Mirror on gasconade
Nightly 01:30
All of /data
Current state only
Full tape set
First Saturday, 05:00
/data except closed/
Two months
Incremental tape
Other Saturdays, 05:00
Files changed since the previous tape
run, except closed/
Four weeks, then the
cartridge goes back in
the pool
Archive tape
January
closed/ projects finished the year before.
Written once
As tier 2
 
The mirror job stops deleting once it has removed 350 files in a night, so that a mistake on finley cannot empty
the mirror in one go.
4. Restoring files
4.1 Restore into /data/restore/ first. Move files to their home folder after they have been checked.
4.2 Compare the md5 of each restored file with the last manifest before releasing it. Allow 20 minutes per TB for
this on niangua. Checking may run overnight unattended.
4.3 Restored files keep their original owner and modification time. Retention is worked out from the modification
time.
4.4 A file that is made again from other data is labelled as regenerated in the dataset register. It is not passed
off as the original.
4.5 Where requests compete, tier 1 goes first, then work with an outside party waiting, then internal work.
5. Lost data
If a file cannot be recovered, tell its owner in writing within one business day: which files, how it happened, and
what can be done instead. For tier 1 the notice goes to Food Safety and Quality as a record loss, even if a

--- page 2 of 2 ---
GSL-IT-007 rev 5
Page 2
replacement can be made.
6. Server room and tape handling
Room 114 is open 07:00 to 19:00, Monday to Friday. Cartridges are changed only in those hours. A read or
write that is already running may carry on overnight, one cartridge, unattended. Weekend changes for the
monthly full are arranged with Darnell Grant.
Tape reads can be stopped once the files needed have come off. Files come off in catalog order (seq).
7. Contacts
Area
Name
Genomics Data Systems
Dana Walker, Jordan Perez
Servers and network
Terry Murphy, Infrastructure Services
Tapes, vault, surplus equipment
Darnell Grant, Records and Assets
Pipelines
Sergio Guzman
Sequencing lab
Keoni Rahman
Food Safety and Quality
Rachel Taylor
```

## config\_dump\_finley\_gasconade.txt

[Open the file](inputs/config_dump_finley_gasconade.txt) · text, 9 KB

```
Collected 2026-07-20 07:50 by tmurphy with sudo, for Jordan. finley first, gasconade at the bottom.

################################################################
##  finley   (primary storage, Genomics Services Lab)
################################################################

$ cat /etc/redhat-release ; uptime
Rocky Linux release 9.6 (Blue Onyx)
 07:50:12 up 8 days, 18:21,  2 users,  load average: 0.21, 0.18, 0.11

$ df -hT /data /scratch
Filesystem                  Type  Size  Used Avail Use% Mounted on
/dev/mapper/vg_data-lv_data xfs    44T  1.7T   42T   4% /data
/dev/nvme1n1p1              xfs   7.0T  1.2T  5.9T  17% /scratch

$ sudo xfs_info /data | head -2
meta-data=/dev/mapper/vg_data-lv_data isize=512    agcount=44, agsize=268435455 blks
         =                       sectsz=4096  attr=2, projid32bit=1

$ lsscsi -g
[0:2:0:0]    disk    BROADCOM MR9560-16i       5.23  /dev/sda   /dev/sg0
[0:2:1:0]    disk    BROADCOM MR9560-16i       5.23  /dev/sdb   /dev/sg1
[7:0:0:0]    tape    HPE      Ultrium 8-SCSI   R3G3  /dev/st0   /dev/sg2

$ ethtool ens2f0 | grep -i speed
        Speed: 10000Mb/s

$ grep -E 'genpipe|iscansvc|sguzman' /etc/passwd
genpipe:x:5012:5010:pipeline service account:/data:/bin/bash
iscansvc:x:5013:5010:iScan transfer account:/home/iscansvc:/bin/bash
sguzman:x:5021:5010:Sergio Guzman:/home/sguzman:/bin/bash

$ ls -l /data
drwxr-xr-x. 40 iscansvc genlab  4096 Jul  9 16:12 arrays
drwxrwxr-x.  5 genpipe  genlab    42 Jan 17 08:40 closed
drwxrwxr-x. 11 genpipe  genlab   142 Jul 15 09:02 cram
drwxrwxr-x. 22 genpipe  genlab  4096 Jul 16 12:00 fastq
drwxrwxr-x. 14 genpipe  genlab  4096 Jul 16 09:01 foodsafety
drwxrwxr-x.  4 genpipe  genlab    44 Jul 14 13:19 partner
drwxrwxr-x.  5 genpipe  genlab    76 Feb  6  2024 refs
drwxrwxr-x.  4 genpipe  genlab    34 May 11 15:02 vcf

$ ls -l /etc/sysconfig | tail -n +2
-rw-r--r--. 1 root root   46 Jul 11 10:48 anaconda
-rw-r--r--. 1 root root  432 May 14  2025 atd
-rw-r--r--. 1 root root  150 Apr  2  2025 chronyd
-rw-r--r--. 1 root root  110 Mar 18  2025 cpupower
-rw-r--r--. 1 root root  110 Nov 11  2024 crond
-rw-r--r--. 1 root root   73 May  5  2025 firewalld
-rw-r--r--. 1 root root 1079 Jul 11 11:20 kdump
lrwxrwxrwx. 1 root root   17 Jul 11 10:46 selinux -> ../selinux/config
-rw-r--r--. 1 root root  247 Apr  9  2025 smartmontools
-rw-r--r--. 1 root root  224 Jan 21  2025 sshd

$ sudo crontab -l -u root
# finley root
MAILTO=genomics-sys@sacriverproducers.coop
#30 1 * * *   /opt/genlab/bin/mirror_push.sh      # off, tmurphy 7/17 16:20
0  5 * * 6    /opt/genlab/bin/weekly_tape.sh
40 5 * * 1    /usr/sbin/smartctl -a /dev/sda > /var/log/genlab/smart_sda.txt 2>&1

$ sudo crontab -l -u genpipe
# genpipe
MAILTO=""
15 3 * * 0    /opt/genlab/bin/scratch_clean.sh
*/20 * * * *  /opt/genlab/bin/runwatch.py --quiet

$ sudo atq
7       Fri Jul 24 22:00:00 2026 a root
$ sudo at -c 7 | tail -1
/opt/genlab/bin/weekly_tape.sh --full --tapes "GL0405L7 GL0406L7 GL0408L7 GL0403L7"

$ cat /var/lib/genlab/incr_pool
GL0412L7
GL0413L7
GL0411L7

$ cat /opt/genlab/bin/scratch_clean.sh
#!/bin/bash
# scratch_clean.sh - weekly tidy of pipeline scratch. genpipe crontab, Sun 03:15
# sguzman 2023-02-20  first version
# sguzman 2024-03-06  settings moved to /etc/sysconfig/genlab
. /etc/sysconfig/genlab 2>/dev/null
LOG=/var/log/genlab/scratch_clean.log
cd $SCRATCH_DIR
n=$(find . -type f -mtime +${SCRATCH_DAYS:-21} -delete -print 2>/dev/null | wc -l)
echo "$(date '+%F %T') scratch_clean: dir=$SCRATCH_DIR removed=$n" >> $LOG

$ tail -7 /var/log/genlab/scratch_clean.log
2026-06-07 03:15:03 scratch_clean: dir=/scratch/genpipe removed=164
2026-06-14 03:15:02 scratch_clean: dir=/scratch/genpipe removed=97
2026-06-21 03:15:03 scratch_clean: dir=/scratch/genpipe removed=211
2026-06-28 03:15:02 scratch_clean: dir=/scratch/genpipe removed=188
2026-07-05 03:15:03 scratch_clean: dir=/scratch/genpipe removed=142
2026-07-12 03:15:22 scratch_clean: dir= removed=3087
2026-07-19 03:15:04 scratch_clean: dir= removed=223

$ cat /opt/genlab/bin/weekly_tape.sh
#!/bin/bash
# weekly_tape.sh [--full] [--tapes "BARCODE BARCODE ..."]    finley root crontab, Sat 05:00
# First Saturday of the month is a full, other Saturdays incremental. closed/ is on the archive tapes.
SRC=/data
TAPE=/dev/nst0
LIB=/var/lib/genlab
LOG=/var/log/genlab/weekly_tape.log
START=$(date '+%F %T'); DAY=$(date +%F)
MODE=INCR; [ "$(date +%-d)" -le 7 ] && MODE=FULL
VOLS=""
while [ $# -gt 0 ]; do
    case "$1" in
        --full)  MODE=FULL ;;
        --tapes) VOLS="$2"; shift ;;
    esac
    shift
done
SET=$MODE-$DAY
LIST=$LIB/$SET.list
cd $SRC || exit 1
if [ $MODE = FULL ]; then
    [ -z "$VOLS" ] && VOLS=$(cat $LIB/full_next)
    find . -path ./closed -prune -o -type f -print | LC_ALL=C sort > $LIST
else
    [ -z "$VOLS" ] && VOLS=$(head -1 $LIB/incr_pool)
    find . -path ./closed -prune -o -type f -newer $LIB/last_tape_run -print | LC_ALL=C sort > $LIST
    # used cartridge goes to the back of the pool
    { tail -n +2 $LIB/incr_pool; echo $VOLS; } > $LIB/incr_pool.new && mv $LIB/incr_pool.new $LIB/incr_pool
fi
echo "$START $SET start, vols $VOLS" >> $LOG
mt -f $TAPE rewind
export VOLS SET LOG
tar -c -v -R -b 1024 -M -F /opt/genlab/bin/next_vol.sh -f $TAPE -T $LIST > $LIB/$SET.done 2>> $LOG
rc=$?
/opt/genlab/bin/catalog_add.py --set $SET --vols "$VOLS" $LIB/$SET.done >> $LIB/tape_catalog.csv
word=done; [ $rc -ne 0 ] && word="ended early"
echo "$(date '+%F %T') $SET $word, $(/opt/genlab/bin/settotal.py $LIB/$SET.done), rc=$rc" >> $LOG
touch -d "$START" $LIB/last_tape_run

$ tail -24 /var/log/genlab/weekly_tape.log
2026-06-06 05:00:04 FULL-2026-06-06 start, vols GL0401L7 GL0402L7 GL0403L7
2026-06-06 11:53:40 FULL-2026-06-06 GL0401L7 full, waiting for GL0402L7
2026-06-06 12:04:18 FULL-2026-06-06 GL0402L7 loaded
2026-06-06 18:40:51 FULL-2026-06-06 done, 1956 files 11.672 TB, rc=0
2026-06-13 05:00:03 INCR-2026-06-13 start, vol GL0411L7
2026-06-13 08:54:29 INCR-2026-06-13 done, 534 files 3.396 TB, rc=0
2026-06-20 05:00:03 INCR-2026-06-20 start, vol GL0412L7
2026-06-20 05:28:10 INCR-2026-06-20 done, 127 files 0.397 TB, rc=0
2026-06-27 05:00:03 INCR-2026-06-27 start, vol GL0413L7
2026-06-27 06:14:37 INCR-2026-06-27 done, 204 files 1.075 TB, rc=0
2026-07-04 05:00:04 FULL-2026-07-04 start, vols GL0405L7 GL0406L7 GL0407L7 GL0408L7
2026-07-04 11:54:02 FULL-2026-07-04 GL0405L7 full, waiting for GL0406L7
2026-07-04 12:01:33 FULL-2026-07-04 GL0406L7 loaded
2026-07-04 18:55:10 FULL-2026-07-04 GL0406L7 full, waiting for GL0407L7
2026-07-04 18:58:46 FULL-2026-07-04 GL0407L7 loaded
2026-07-04 18:59:02 FULL-2026-07-04 tar: /dev/nst0: Wrote only 0 of 524288 bytes
2026-07-04 18:59:02 FULL-2026-07-04 tar: Error is not recoverable: exiting now
2026-07-04 18:59:03 FULL-2026-07-04 ended early, 1530 files 11.900 TB, rc=2
2026-07-11 -------- skipped, CHG0048817
2026-07-18 05:00:03 INCR-2026-07-18 start, vol GL0411L7
2026-07-18 06:12:26 INCR-2026-07-18 done, 208 files 1.040 TB, rc=0

$ tail -3 /var/log/genlab/mirror_push.log
2023-11-02 01:55:40 mirror_push: rc=0
2023-11-03 01:49:12 mirror_push: rc=0
2023-11-04 01:52:37 mirror_push: rc=0

$ sudo grep -iE 'xfs|sdb|megaraid' /var/log/messages | tail -4
Jul 11 13:29:55 finley kernel: megaraid_sas 0000:65:00.0: FW now in Ready state
Jul 11 13:30:02 finley kernel: XFS (dm-3): Mounting V5 Filesystem
Jul 11 13:30:03 finley kernel: XFS (dm-3): Ending clean mount
Jul 17 11:02:41 finley kernel: XFS (dm-3): Ending clean mount

################################################################
##  gasconade   (mirror, Republic Road building)
################################################################

$ cat /etc/redhat-release
Rocky Linux release 8.10 (Green Obsidian)

$ df -hT /mirror
Filesystem     Type  Size  Used Avail Use% Mounted on
/dev/sdb1      xfs    44T  5.6T   38T  13% /mirror

$ ethtool eno1 | grep -i speed
        Speed: 1000Mb/s

$ ls -l /etc/sysconfig/genlab
-rw-r--r--. 1 root root 212 Mar  6  2024 /etc/sysconfig/genlab

$ cat /etc/sysconfig/genlab
# genlab site settings - same file on every lab host
SCRATCH_DIR=/scratch/genpipe
SCRATCH_DAYS=21
MIRROR_SRC=finley:/data/
MIRROR_DST=/mirror/data/
SYSMAIL=genomics-sys@sacriverproducers.coop
LAB_TZ=America/Chicago

$ sudo crontab -l -u root
# gasconade root
MAILTO=""
30 1 * * *    /opt/genlab/bin/mirror_nightly.sh
0  4 1 * *    /usr/sbin/xfs_scrub -n /mirror > /var/log/genlab/scrub.txt 2>&1

$ cat /opt/genlab/bin/mirror_nightly.sh
#!/bin/bash
# mirror_nightly.sh - pull /data from finley. gasconade root crontab, 01:30 nightly
# 2023-11-05 replaces mirror_push.sh on finley
. /etc/sysconfig/genlab
LOG=/var/log/genlab/mirror_nightly.log
rsync -aH --delete --max-delete=350 --log-file=$LOG \
      -e "ssh -i /root/.ssh/mirror_ed25519" $MIRROR_SRC $MIRROR_DST
rc=$?
# 25 = hit the delete cap. Happens after a big FASTQ purge, catches up next night. dwalker 2024-03
if [ $rc -eq 0 ] || [ $rc -eq 25 ]; then
    msg="mirror OK"
else
    msg="mirror FAILED"
    echo "rc=$rc, see $LOG" | mail -s "$msg on gasconade" $SYSMAIL
fi
echo "$(date '+%F %T') mirror_nightly: rc=$rc $msg" >> $LOG
```

## dataset\_register.xlsx

[Open the file](inputs/dataset_register.xlsx) · Excel workbook, 10 KB

**Sheet: Datasets**

| Dataset register, Genomics Services Lab. Counts as of 2026-07-10. New arrivals are added at month end |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Folder under /data | Kind | Owner | Tier | Files | TB | From run(s) | Demux | Remarks |
| arrays | iScan array data | Keoni Rahman | 2 | 114 | 0.0954 |   |   |   |
| closed/2023/BRG23B | Closed project | Willie Simpson | 2 | 92 | 0.761 |   |   | Royalty agreement R-121 |
| closed/2023/HER23A | Closed project | Willie Simpson | 2 | 112 | 0.9518 |   |   | Royalty agreement R-118 |
| closed/2024/BLK24B | Closed project | Willie Simpson | 2 | 128 | 1.0956 |   |   | Royalty agreement R-126 |
| closed/2024/RED24C | Closed project | Willie Simpson | 2 | 76 | 0.6384 |   |   | Royalty agreement R-126 |
| closed/2024/SIM24A | Closed project | Willie Simpson | 2 | 84 | 0.7113 |   |   | Royalty agreement R-130 |
| closed/2025/JER25C | Closed project | Willie Simpson | 2 | 104 | 0.8977 |   |   | No royalty agreement |
| cram/AN25B | Alignments | Soo-ah Evans | 2 | 162 | 1.4378 | outside lab, 2025 |   |   |
| cram/AN26C | Alignments | Soo-ah Evans | 2 | 50 | 0.1698 | 260606\_VH00902\_0114 |   | 24 animals, whole run. Aligned 11-12 Jun to the rebuilt reference |
| cram/BS25A | Alignments | Soo-ah Evans | 2 | 82 | 0.7197 | outside lab, 2025 |   |   |
| cram/CH26A | Alignments | Soo-ah Evans | 2 | 154 | 1.3596 | outside lab, 2026 |   |   |
| cram/HO26E | Alignments | Soo-ah Evans | 2 | 242 | 2.1844 | outside lab, 2025 |   | Realigned 9-12 Jun to the rebuilt reference, replaces the February files of the same names |
| cram/HO26F | Alignments | Soo-ah Evans | 2 | 194 | 1.7546 | outside lab, 2025-26 |   |   |
| cram/HO26G | Alignments | Soo-ah Evans | 2 | 38 | 0.3122 | 260616\_A01288\_0215 and others |   |   |
| cram/JE26H | Alignments | Soo-ah Evans | 2 | 42 | 0.3537 | outside lab, 2026 |   |   |
| fastq/260324\_A01288\_0198\_AH7WKJDRX5 | Run FASTQ | Keoni Rahman | 3 | 50 | 0.4002 | 260324\_A01288\_0198\_AH7WKJDRX5 | bcl-convert 4.2.7 | Reported to customer |
| fastq/260402\_VH00902\_0097\_AAG2LV7M5 | Run FASTQ | Keoni Rahman | 3 | 30 | 0.2129 | 260402\_VH00902\_0097\_AAG2LV7M5 | bcl-convert 4.2.7 | Reported to customer |
| fastq/260409\_A01288\_0201\_BH7WMCDRX5 | Run FASTQ | Keoni Rahman | 3 | 54 | 0.4365 | 260409\_A01288\_0201\_BH7WMCDRX5 | bcl-convert 4.2.7 | Reported to customer |
| fastq/260416\_VH00902\_0101\_AAG2M4KM5 | Run FASTQ | Keoni Rahman | 3 | 30 | 0.2279 | 260416\_VH00902\_0101\_AAG2M4KM5 | bcl-convert 4.2.7 | Reported to customer |
| fastq/260423\_A01288\_0204\_AHC3N2DRX5 | Run FASTQ | Keoni Rahman | 3 | 54 | 0.4254 | 260423\_A01288\_0204\_AHC3N2DRX5 | bcl-convert 4.2.7 | Reported to customer |
| fastq/260430\_A01288\_0205\_BHC3NFDRX5 | Run FASTQ | Keoni Rahman | 3 | 50 | 0.3977 | 260430\_A01288\_0205\_BHC3NFDRX5 | bcl-convert 4.2.7 | Reported to customer |
| fastq/260507\_VH00902\_0106\_AAGC7TTM5 | Run FASTQ | Keoni Rahman | 3 | 30 | 0.2182 | 260507\_VH00902\_0106\_AAGC7TTM5 | bcl-convert 4.2.7 | Reported to customer |
| fastq/260514\_A01288\_0208\_AHC5YGDRX5 | Run FASTQ | Keoni Rahman | 3 | 54 | 0.42 | 260514\_A01288\_0208\_AHC5YGDRX5 | bcl-convert 4.2.7 | Reported to customer |
| fastq/260521\_A01288\_0210\_BHC5YKDRX5 | Run FASTQ | Keoni Rahman | 3 | 50 | 0.4065 | 260521\_A01288\_0210\_BHC5YKDRX5 | bcl-convert 4.2.7 | Reported to customer |
| fastq/260528\_VH00902\_0111\_AAGC8F3M5 | Run FASTQ | Keoni Rahman | 3 | 30 | 0.2151 | 260528\_VH00902\_0111\_AAGC8F3M5 | bcl-convert 4.2.7 | Reported to customer |
| fastq/260605\_A01288\_0212\_AHF2LNDRX5 | Run FASTQ | Keoni Rahman | 3 | 54 | 0.4139 | 260605\_A01288\_0212\_AHF2LNDRX5 | bcl-convert 4.2.7 | Customer re-analysis open |
| fastq/260606\_VH00902\_0114\_AAGF31WM5 | Run FASTQ | Keoni Rahman | 3 | 50 | 0.2174 | 260606\_VH00902\_0114\_AAGF31WM5 | bcl-convert 4.2.7 | Customer re-analysis open. Aligned as cram/AN26C |
| fastq/260610\_A01288\_0213\_BHF2MTDRX5 | Run FASTQ | Keoni Rahman | 3 | 50 | 0.3908 | 260610\_A01288\_0213\_BHF2MTDRX5 | bcl-convert 4.2.7 | Customer re-analysis open |
| fastq/260616\_A01288\_0215\_AHF6C7DRX5 | Run FASTQ | Keoni Rahman | 3 | 50 | 0.3882 | 260616\_A01288\_0215\_AHF6C7DRX5 | bcl-convert 4.2.7 |   |
| fastq/260618\_VH00902\_0118\_AAGF9KHM5 | Run FASTQ | Keoni Rahman | 3 | 30 | 0.2103 | 260618\_VH00902\_0118\_AAGF9KHM5 | bcl-convert 4.2.7 |   |
| fastq/260623\_A01288\_0216\_BHF6CDDRX5 | Run FASTQ | Keoni Rahman | 3 | 50 | 0.4024 | 260623\_A01288\_0216\_BHF6CDDRX5 | bcl-convert 4.2.7 |   |
| fastq/260629\_VH00902\_0121\_AAGF9PLM5\_dmxtest | Run FASTQ | Keoni Rahman | 3 | 18 | 0.1262 | 260629\_VH00902\_0121\_AAGF9PLM5\_dmxtest | bcl-convert 4.3.13 | Trial demux, 4.3.13 against 4.2.7 |
| fastq/260630\_A01288\_0218\_AHG1R4DRX5 | Run FASTQ | Keoni Rahman | 3 | 50 | 0.3843 | 260630\_A01288\_0218\_AHG1R4DRX5 | bcl-convert 4.3.13 |   |
| fastq/260707\_VH00902\_0123\_AAGH2M6M5 | Run FASTQ | Keoni Rahman | 3 | 30 | 0.2227 | 260707\_VH00902\_0123\_AAGH2M6M5 | bcl-convert 4.3.13 |   |
| foodsafety/260311\_M04211\_0371\_000000000-LM4KD | Pathogen WGS | Rachel Taylor | 1 | 74 | 0.0072 | 260311\_M04211\_0371\_000000000-LM4KD | on instrument | Routine environmental and product isolates |
| foodsafety/260325\_M04211\_0374\_000000000-LM4KT | Pathogen WGS | Rachel Taylor | 1 | 74 | 0.0069 | 260325\_M04211\_0374\_000000000-LM4KT | on instrument | Routine environmental and product isolates |
| foodsafety/260408\_M04211\_0376\_000000000-LM7CR | Pathogen WGS | Rachel Taylor | 1 | 68 | 0.0067 | 260408\_M04211\_0376\_000000000-LM7CR | on instrument | Routine environmental and product isolates |
| foodsafety/260422\_M04211\_0379\_000000000-LM7F2 | Pathogen WGS | Rachel Taylor | 1 | 74 | 0.0072 | 260422\_M04211\_0379\_000000000-LM7F2 | on instrument | Routine environmental and product isolates |
| foodsafety/260506\_M04211\_0381\_000000000-LN2BG | Pathogen WGS | Rachel Taylor | 1 | 74 | 0.0073 | 260506\_M04211\_0381\_000000000-LN2BG | on instrument | Routine environmental and product isolates |
| foodsafety/260520\_M04211\_0384\_000000000-LN2DV | Pathogen WGS | Rachel Taylor | 1 | 74 | 0.0071 | 260520\_M04211\_0384\_000000000-LN2DV | on instrument | Routine environmental and product isolates |
| foodsafety/260602\_M04211\_0386\_000000000-LN7WK | Pathogen WGS | Rachel Taylor | 1 | 62 | 0.0059 | 260602\_M04211\_0386\_000000000-LN7WK | on instrument | Routine environmental and product isolates |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | Pathogen WGS | Rachel Taylor | 1 | 74 | 0.0072 | 260609\_M04211\_0388\_000000000-LN7XB | on instrument | Environmental swabs, Lebanon and Cabool plants, Listeria. 24 isolates. Isolates held at -80, box FS-118 |
| foodsafety/260617\_M04211\_0389\_000000000-LN9PH | Pathogen WGS | Rachel Taylor | 1 | 74 | 0.0068 | 260617\_M04211\_0389\_000000000-LN9PH | on instrument | Routine environmental and product isolates |
| foodsafety/260624\_M04211\_0391\_000000000-LN9R4 | Pathogen WGS | Rachel Taylor | 1 | 74 | 0.0073 | 260624\_M04211\_0391\_000000000-LN9R4 | on instrument | Routine environmental and product isolates |
| foodsafety/260701\_M04211\_0392\_000000000-LP3GG | Pathogen WGS | Rachel Taylor | 1 | 74 | 0.0073 | 260701\_M04211\_0392\_000000000-LP3GG | on instrument | Routine environmental and product isolates |
| partner/KVSU\_batch1 | Partner data | Sergio Guzman | 2 | 281 | 3.6146 |   |   | Kaw Valley State University, 140 animals. Received 15 Jun. Contact: genomics data desk, agreement KV-2026-04 |
| refs | References | Sergio Guzman | 2 | 18 | 0.0153 |   |   | Cattle reference rebuilt 8 Jun under the same file names: Y contigs and spike-in controls added. Older CRAMs still read against it; CRAMs made after 8 Jun need it |
| vcf/joint | Call sets | Soo-ah Evans | 2 | 22 | 0.3463 |   |   | HO\_joint\_current is replaced in place at each joint call, last 24 Jun |
| vcf/panels | Call sets | Soo-ah Evans | 2 | 4 | 0.0475 |   |   | Imputation panels |

**Sheet: File conventions**

| Item | Convention |
|---|---|
| FASTQ | One R1 and one R2 per sample, gzip. Removed 120 days after the run is reported |
| Demux | bcl-convert 4.2.7 to 23 Jun 2026, 4.3.13 from 24 Jun. Both installed on niangua (module load bcl-convert/&lt;version&gt;). The sample sheet is also kept in the run folder on the instrument |
| CRAM | CRAM 3.0, reference not embedded. Every read in the run is kept, unmapped reads included. Duplicates flagged, not removed. Reads not trimmed, base qualities as delivered |
| Pathogen WGS | FASTQ from the MiSeq. assemblies/ holds one contig file per isolate, made the same day. Reads are not aligned or kept in any other form |
| Sample names | Same sample ID in FASTQ, CRAM and VCF |

## finley\_listing\_2026-07-20.txt

[Open the file](inputs/finley_listing_2026-07-20.txt) · text, 49 KB

```
# finley  2026-07-20 07:42  tmurphy
# find /data -type f -printf '%s\t%TY-%Tm-%Td %TH:%TM:%.2TS\t%u\t%p\n' | sort -k4
587765951	2026-06-12 10:32:01	iscansvc	/data/arrays/207402831883/207402831883_gtc.tar
1976320326	2026-06-12 09:34:57	iscansvc	/data/arrays/207402831883/207402831883_idat.tar
3233	2026-06-12 08:55:16	iscansvc	/data/arrays/207402831883/SampleSheet_207402831883.csv
623030200	2026-03-08 13:52:06	iscansvc	/data/arrays/207402868030/207402868030_gtc.tar
1859982662	2026-03-08 11:15:30	iscansvc	/data/arrays/207402868030/207402868030_idat.tar
3485	2026-03-08 08:57:16	iscansvc	/data/arrays/207402868030/SampleSheet_207402868030.csv
600648349	2026-06-08 13:08:03	iscansvc	/data/arrays/207403692695/207403692695_gtc.tar
1775250370	2026-06-08 13:20:24	iscansvc	/data/arrays/207403692695/207403692695_idat.tar
3613	2026-06-08 08:51:09	iscansvc	/data/arrays/207403692695/SampleSheet_207403692695.csv
620639360	2026-05-02 15:47:27	iscansvc	/data/arrays/207405292245/207405292245_gtc.tar
1856843583	2026-05-02 13:41:03	iscansvc	/data/arrays/207405292245/207405292245_idat.tar
3347	2026-05-02 08:24:51	iscansvc	/data/arrays/207405292245/SampleSheet_207405292245.csv
594266416	2026-02-08 09:19:32	iscansvc	/data/arrays/207406700701/207406700701_gtc.tar
1844421766	2026-02-08 15:38:29	iscansvc	/data/arrays/207406700701/207406700701_idat.tar
3722	2026-02-08 08:41:47	iscansvc	/data/arrays/207406700701/SampleSheet_207406700701.csv
578805162	2026-04-18 10:14:22	iscansvc	/data/arrays/207413378874/207413378874_gtc.tar
1913316698	2026-04-18 15:06:31	iscansvc	/data/arrays/207413378874/207413378874_idat.tar
3230	2026-04-18 08:52:22	iscansvc	/data/arrays/207413378874/SampleSheet_207413378874.csv
591696029	2026-02-04 11:54:33	iscansvc	/data/arrays/207413702127/207413702127_gtc.tar
1830607380	2026-02-04 14:24:28	iscansvc	/data/arrays/207413702127/207413702127_idat.tar
3871	2026-02-04 08:12:47	iscansvc	/data/arrays/207413702127/SampleSheet_207413702127.csv
618217795	2026-04-09 15:13:28	iscansvc	/data/arrays/207414243145/207414243145_gtc.tar
1784960204	2026-04-09 10:48:20	iscansvc	/data/arrays/207414243145/207414243145_idat.tar
4094	2026-04-09 08:06:35	iscansvc	/data/arrays/207414243145/SampleSheet_207414243145.csv
650469090	2026-03-17 14:35:01	iscansvc	/data/arrays/207416459658/207416459658_gtc.tar
1899140956	2026-03-17 12:45:45	iscansvc	/data/arrays/207416459658/207416459658_idat.tar
3416	2026-03-17 08:50:25	iscansvc	/data/arrays/207416459658/SampleSheet_207416459658.csv
627550337	2026-03-03 10:17:10	iscansvc	/data/arrays/207419297793/207419297793_gtc.tar
2011969175	2026-03-03 13:15:58	iscansvc	/data/arrays/207419297793/207419297793_idat.tar
3381	2026-03-03 08:09:20	iscansvc	/data/arrays/207419297793/SampleSheet_207419297793.csv
632229673	2026-04-04 10:26:18	iscansvc	/data/arrays/207420909046/207420909046_gtc.tar
1842544148	2026-04-04 13:47:08	iscansvc	/data/arrays/207420909046/207420909046_idat.tar
3666	2026-04-04 08:10:41	iscansvc	/data/arrays/207420909046/SampleSheet_207420909046.csv
654559146	2026-01-12 09:03:00	iscansvc	/data/arrays/207422157486/207422157486_gtc.tar
1781900451	2026-01-12 13:20:01	iscansvc	/data/arrays/207422157486/207422157486_idat.tar
3902	2026-01-12 08:57:54	iscansvc	/data/arrays/207422157486/SampleSheet_207422157486.csv
630592422	2026-02-13 10:10:59	iscansvc	/data/arrays/207429565673/207429565673_gtc.tar
1995100814	2026-02-13 14:33:10	iscansvc	/data/arrays/207429565673/207429565673_idat.tar
3756	2026-02-13 08:08:39	iscansvc	/data/arrays/207429565673/SampleSheet_207429565673.csv
608098000	2026-02-17 15:39:13	iscansvc	/data/arrays/207431153057/207431153057_gtc.tar
1998629531	2026-02-17 11:24:21	iscansvc	/data/arrays/207431153057/207431153057_idat.tar
3595	2026-02-17 08:38:23	iscansvc	/data/arrays/207431153057/SampleSheet_207431153057.csv
587587066	2026-05-16 12:28:20	iscansvc	/data/arrays/207431199978/207431199978_gtc.tar
1811300590	2026-05-16 11:02:56	iscansvc	/data/arrays/207431199978/207431199978_idat.tar
3447	2026-05-16 08:15:39	iscansvc	/data/arrays/207431199978/SampleSheet_207431199978.csv
626816912	2026-05-25 09:27:00	iscansvc	/data/arrays/207431491102/207431491102_gtc.tar
1854626664	2026-05-25 11:56:50	iscansvc	/data/arrays/207431491102/207431491102_idat.tar
3004	2026-05-25 08:49:06	iscansvc	/data/arrays/207431491102/SampleSheet_207431491102.csv
640102394	2026-01-30 13:33:14	iscansvc	/data/arrays/207433167075/207433167075_gtc.tar
1914788432	2026-01-30 10:53:01	iscansvc	/data/arrays/207433167075/207433167075_idat.tar
3981	2026-01-30 08:47:01	iscansvc	/data/arrays/207433167075/SampleSheet_207433167075.csv
579036258	2026-07-01 10:36:34	iscansvc	/data/arrays/207435325390/207435325390_gtc.tar
1889432981	2026-07-01 15:21:50	iscansvc	/data/arrays/207435325390/207435325390_idat.tar
3998	2026-07-01 08:37:09	iscansvc	/data/arrays/207435325390/SampleSheet_207435325390.csv
631678632	2026-03-31 13:17:51	iscansvc	/data/arrays/207435378678/207435378678_gtc.tar
2007174497	2026-03-31 10:33:03	iscansvc	/data/arrays/207435378678/207435378678_idat.tar
3961	2026-03-31 08:12:41	iscansvc	/data/arrays/207435378678/SampleSheet_207435378678.csv
610371958	2026-01-25 10:44:10	iscansvc	/data/arrays/207441297970/207441297970_gtc.tar
1796774055	2026-01-25 14:19:39	iscansvc	/data/arrays/207441297970/207441297970_idat.tar
3864	2026-01-25 08:07:58	iscansvc	/data/arrays/207441297970/SampleSheet_207441297970.csv
585446165	2026-05-11 11:58:22	iscansvc	/data/arrays/207442523005/207442523005_gtc.tar
1935324290	2026-05-11 12:21:04	iscansvc	/data/arrays/207442523005/207442523005_idat.tar
3979	2026-05-11 08:33:08	iscansvc	/data/arrays/207442523005/SampleSheet_207442523005.csv
618543648	2026-06-03 14:51:23	iscansvc	/data/arrays/207444045886/207444045886_gtc.tar
1936104711	2026-06-03 10:01:26	iscansvc	/data/arrays/207444045886/207444045886_idat.tar
3541	2026-06-03 08:31:00	iscansvc	/data/arrays/207444045886/SampleSheet_207444045886.csv
583022088	2026-05-30 12:54:39	iscansvc	/data/arrays/207444177393/207444177393_gtc.tar
1788588615	2026-05-30 14:57:04	iscansvc	/data/arrays/207444177393/207444177393_idat.tar
3072	2026-05-30 08:36:15	iscansvc	/data/arrays/207444177393/SampleSheet_207444177393.csv
600610397	2026-02-27 12:27:23	iscansvc	/data/arrays/207445058706/207445058706_gtc.tar
1873412952	2026-02-27 09:52:59	iscansvc	/data/arrays/207445058706/207445058706_idat.tar
3978	2026-02-27 08:35:33	iscansvc	/data/arrays/207445058706/SampleSheet_207445058706.csv
603271481	2026-04-23 15:03:52	iscansvc	/data/arrays/207445246876/207445246876_gtc.tar
1952146677	2026-04-23 13:01:34	iscansvc	/data/arrays/207445246876/207445246876_idat.tar
3651	2026-04-23 08:12:36	iscansvc	/data/arrays/207445246876/SampleSheet_207445246876.csv
649562478	2026-06-26 12:26:45	iscansvc	/data/arrays/207447515808/207447515808_gtc.tar
1917400575	2026-06-26 14:37:10	iscansvc	/data/arrays/207447515808/207447515808_idat.tar
3095	2026-06-26 08:21:29	iscansvc	/data/arrays/207447515808/SampleSheet_207447515808.csv
607339805	2026-06-17 09:18:38	iscansvc	/data/arrays/207453137165/207453137165_gtc.tar
1815807361	2026-06-17 10:53:45	iscansvc	/data/arrays/207453137165/207453137165_idat.tar
3801	2026-06-17 08:11:20	iscansvc	/data/arrays/207453137165/SampleSheet_207453137165.csv
634524755	2026-02-22 14:20:28	iscansvc	/data/arrays/207456441846/207456441846_gtc.tar
2004017536	2026-02-22 11:44:07	iscansvc	/data/arrays/207456441846/207456441846_idat.tar
3314	2026-02-22 08:39:15	iscansvc	/data/arrays/207456441846/SampleSheet_207456441846.csv
650769911	2026-04-14 12:48:56	iscansvc	/data/arrays/207464601746/207464601746_gtc.tar
1959341967	2026-04-14 10:25:13	iscansvc	/data/arrays/207464601746/207464601746_idat.tar
3435	2026-04-14 08:30:28	iscansvc	/data/arrays/207464601746/SampleSheet_207464601746.csv
584379720	2026-03-12 15:20:25	iscansvc	/data/arrays/207468563055/207468563055_gtc.tar
1960605504	2026-03-12 13:28:51	iscansvc	/data/arrays/207468563055/207468563055_idat.tar
3653	2026-03-12 08:28:54	iscansvc	/data/arrays/207468563055/SampleSheet_207468563055.csv
655845110	2026-04-27 13:34:57	iscansvc	/data/arrays/207468565331/207468565331_gtc.tar
1770357339	2026-04-27 14:16:11	iscansvc	/data/arrays/207468565331/207468565331_idat.tar
3108	2026-04-27 08:14:00	iscansvc	/data/arrays/207468565331/SampleSheet_207468565331.csv
622251939	2026-05-06 15:30:45	iscansvc	/data/arrays/207468728333/207468728333_gtc.tar
1793524741	2026-05-06 10:44:26	iscansvc	/data/arrays/207468728333/207468728333_idat.tar
3513	2026-05-06 08:37:13	iscansvc	/data/arrays/207468728333/SampleSheet_207468728333.csv
607370587	2026-06-22 12:13:16	iscansvc	/data/arrays/207469807390/207469807390_gtc.tar
1960362164	2026-06-22 13:27:06	iscansvc	/data/arrays/207469807390/207469807390_idat.tar
3692	2026-06-22 08:31:53	iscansvc	/data/arrays/207469807390/SampleSheet_207469807390.csv
585480209	2026-01-21 09:20:34	iscansvc	/data/arrays/207471392282/207471392282_gtc.tar
1905197742	2026-01-21 09:51:12	iscansvc	/data/arrays/207471392282/207471392282_idat.tar
3117	2026-01-21 08:15:28	iscansvc	/data/arrays/207471392282/SampleSheet_207471392282.csv
617722696	2026-03-26 12:49:16	iscansvc	/data/arrays/207472068111/207472068111_gtc.tar
1977326622	2026-03-26 12:35:53	iscansvc	/data/arrays/207472068111/207472068111_idat.tar
3228	2026-03-26 08:11:35	iscansvc	/data/arrays/207472068111/SampleSheet_207472068111.csv
588175089	2026-01-16 15:58:57	iscansvc	/data/arrays/207472583025/207472583025_gtc.tar
1993479595	2026-01-16 12:06:50	iscansvc	/data/arrays/207472583025/207472583025_idat.tar
3896	2026-01-16 08:31:34	iscansvc	/data/arrays/207472583025/SampleSheet_207472583025.csv
649467347	2026-05-20 13:58:48	iscansvc	/data/arrays/207479672083/207479672083_gtc.tar
1894757539	2026-05-20 14:37:16	iscansvc	/data/arrays/207479672083/207479672083_idat.tar
3309	2026-05-20 08:58:15	iscansvc	/data/arrays/207479672083/SampleSheet_207479672083.csv
621306240	2026-03-22 15:36:15	iscansvc	/data/arrays/207481771025/207481771025_gtc.tar
1944207921	2026-03-22 09:11:27	iscansvc	/data/arrays/207481771025/207481771025_idat.tar
3582	2026-03-22 08:24:14	iscansvc	/data/arrays/207481771025/SampleSheet_207481771025.csv
15249561857	2026-07-01 08:13:49	genpipe	/data/cram/HO26G/HO-015010.cram
1640974	2026-07-01 08:20:49	genpipe	/data/cram/HO26G/HO-015010.cram.crai
16739223244	2026-07-01 10:07:21	genpipe	/data/cram/HO26G/HO-015011.cram
1570650	2026-07-01 10:16:21	genpipe	/data/cram/HO26G/HO-015011.cram.crai
17313122327	2026-07-01 11:51:36	genpipe	/data/cram/HO26G/HO-015012.cram
1658577	2026-07-01 12:00:36	genpipe	/data/cram/HO26G/HO-015012.cram.crai
15011011538	2026-07-01 13:36:22	genpipe	/data/cram/HO26G/HO-015013.cram
1125350	2026-07-01 13:44:22	genpipe	/data/cram/HO26G/HO-015013.cram.crai
17815562414	2026-07-01 15:29:40	genpipe	/data/cram/HO26G/HO-015016.cram
1416483	2026-07-01 15:36:40	genpipe	/data/cram/HO26G/HO-015016.cram.crai
18520906696	2026-07-01 17:36:56	genpipe	/data/cram/HO26G/HO-015018.cram
1257618	2026-07-01 17:43:56	genpipe	/data/cram/HO26G/HO-015018.cram.crai
18282463024	2026-07-01 19:29:46	genpipe	/data/cram/HO26G/HO-015019.cram
1147874	2026-07-01 19:34:46	genpipe	/data/cram/HO26G/HO-015019.cram.crai
19200077426	2026-07-01 21:05:00	genpipe	/data/cram/HO26G/HO-015023.cram
1299067	2026-07-01 21:12:00	genpipe	/data/cram/HO26G/HO-015023.cram.crai
15222656080	2026-07-01 23:17:52	genpipe	/data/cram/HO26G/HO-015026.cram
1116077	2026-07-01 23:20:52	genpipe	/data/cram/HO26G/HO-015026.cram.crai
19282277711	2026-07-02 01:02:34	genpipe	/data/cram/HO26G/HO-015029.cram
1569520	2026-07-02 01:08:34	genpipe	/data/cram/HO26G/HO-015029.cram.crai
16359335653	2026-07-02 02:41:37	genpipe	/data/cram/HO26G/HO-015030.cram
1497865	2026-07-02 02:47:37	genpipe	/data/cram/HO26G/HO-015030.cram.crai
15192966990	2026-07-02 04:43:13	genpipe	/data/cram/HO26G/HO-015033.cram
1425093	2026-07-02 04:51:13	genpipe	/data/cram/HO26G/HO-015033.cram.crai
19686532643	2026-07-02 06:36:07	genpipe	/data/cram/HO26G/HO-015036.cram
1154026	2026-07-02 06:45:07	genpipe	/data/cram/HO26G/HO-015036.cram.crai
18410894448	2026-07-02 08:32:25	genpipe	/data/cram/HO26G/HO-015039.cram
1654503	2026-07-02 08:38:25	genpipe	/data/cram/HO26G/HO-015039.cram.crai
20680720397	2026-07-02 10:18:22	genpipe	/data/cram/HO26G/HO-015042.cram
1638006	2026-07-02 10:25:22	genpipe	/data/cram/HO26G/HO-015042.cram.crai
14913118178	2026-07-02 12:06:12	genpipe	/data/cram/HO26G/HO-015044.cram
1334173	2026-07-02 12:12:12	genpipe	/data/cram/HO26G/HO-015044.cram.crai
18449053425	2026-07-02 14:08:59	genpipe	/data/cram/HO26G/HO-015046.cram
1407567	2026-07-02 14:11:59	genpipe	/data/cram/HO26G/HO-015046.cram.crai
15876028089	2026-07-02 16:06:50	genpipe	/data/cram/HO26G/HO-015050.cram
1397198	2026-07-02 16:14:50	genpipe	/data/cram/HO26G/HO-015050.cram.crai
1896	2026-07-02 19:36:00	genpipe	/data/cram/HO26G/README.txt
1314	2026-07-02 19:40:00	genpipe	/data/cram/HO26G/samples.csv
19897571184	2026-07-15 09:15:11	genpipe	/data/cram/HO26I/HO-015210.cram
1186179	2026-07-15 09:20:11	genpipe	/data/cram/HO26I/HO-015210.cram.crai
14597114987	2026-07-15 11:11:22	genpipe	/data/cram/HO26I/HO-015211.cram
1132266	2026-07-15 11:20:22	genpipe	/data/cram/HO26I/HO-015211.cram.crai
17649822012	2026-07-15 12:52:47	genpipe	/data/cram/HO26I/HO-015212.cram
1201998	2026-07-15 13:01:47	genpipe	/data/cram/HO26I/HO-015212.cram.crai
20032910318	2026-07-15 14:59:10	genpipe	/data/cram/HO26I/HO-015216.cram
1424057	2026-07-15 15:06:10	genpipe	/data/cram/HO26I/HO-015216.cram.crai
14626452730	2026-07-15 16:56:13	genpipe	/data/cram/HO26I/HO-015220.cram
1269379	2026-07-15 17:05:13	genpipe	/data/cram/HO26I/HO-015220.cram.crai
20449963847	2026-07-15 18:42:13	genpipe	/data/cram/HO26I/HO-015224.cram
1552467	2026-07-15 18:47:13	genpipe	/data/cram/HO26I/HO-015224.cram.crai
17986470802	2026-07-15 20:50:45	genpipe	/data/cram/HO26I/HO-015225.cram
1383585	2026-07-15 20:54:45	genpipe	/data/cram/HO26I/HO-015225.cram.crai
17145874394	2026-07-15 22:49:11	genpipe	/data/cram/HO26I/HO-015227.cram
1573961	2026-07-15 22:56:11	genpipe	/data/cram/HO26I/HO-015227.cram.crai
20329402481	2026-07-16 00:23:47	genpipe	/data/cram/HO26I/HO-015231.cram
1374490	2026-07-16 00:32:47	genpipe	/data/cram/HO26I/HO-015231.cram.crai
17843419930	2026-07-16 02:20:36	genpipe	/data/cram/HO26I/HO-015234.cram
1481378	2026-07-16 02:25:36	genpipe	/data/cram/HO26I/HO-015234.cram.crai
1373	2026-07-16 06:12:00	genpipe	/data/cram/HO26I/README.txt
700	2026-07-16 06:16:00	genpipe	/data/cram/HO26I/samples.csv
3229	2026-07-02 15:00:00	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/Demultiplex_Stats.csv
6805776814	2026-07-02 13:01:18	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018250_S1_R1_001.fastq.gz
7386018046	2026-07-02 13:02:11	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018250_S1_R2_001.fastq.gz
7154706050	2026-07-02 13:04:12	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018254_S2_R1_001.fastq.gz
7765173695	2026-07-02 13:05:30	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018254_S2_R2_001.fastq.gz
7474917259	2026-07-02 13:07:27	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018256_S3_R1_001.fastq.gz
7659891381	2026-07-02 13:08:27	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018256_S3_R2_001.fastq.gz
9617037225	2026-07-02 13:10:12	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018260_S4_R1_001.fastq.gz
10395133002	2026-07-02 13:11:13	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018260_S4_R2_001.fastq.gz
6658132050	2026-07-02 13:13:15	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018261_S5_R1_001.fastq.gz
7247631175	2026-07-02 13:14:36	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018261_S5_R2_001.fastq.gz
9667999914	2026-07-02 13:16:29	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018265_S6_R1_001.fastq.gz
10237151315	2026-07-02 13:17:17	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018265_S6_R2_001.fastq.gz
7186199765	2026-07-02 13:19:32	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018267_S7_R1_001.fastq.gz
7749603808	2026-07-02 13:20:08	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018267_S7_R2_001.fastq.gz
6401332693	2026-07-02 13:22:31	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018268_S8_R1_001.fastq.gz
6918293142	2026-07-02 13:23:46	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018268_S8_R2_001.fastq.gz
9202671314	2026-07-02 13:25:29	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018270_S9_R1_001.fastq.gz
9694043253	2026-07-02 13:26:08	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018270_S9_R2_001.fastq.gz
8606597861	2026-07-02 13:28:11	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018273_S10_R1_001.fastq.gz
9149522488	2026-07-02 13:29:09	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018273_S10_R2_001.fastq.gz
8197850132	2026-07-02 13:31:43	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018277_S11_R1_001.fastq.gz
8538304104	2026-07-02 13:32:21	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018277_S11_R2_001.fastq.gz
7651070620	2026-07-02 13:34:18	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018281_S12_R1_001.fastq.gz
8338380280	2026-07-02 13:35:40	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018281_S12_R2_001.fastq.gz
7494594374	2026-07-02 13:37:37	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018284_S13_R1_001.fastq.gz
8121659755	2026-07-02 13:38:03	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018284_S13_R2_001.fastq.gz
7493990429	2026-07-02 13:40:19	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018285_S14_R1_001.fastq.gz
7998011841	2026-07-02 13:41:33	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018285_S14_R2_001.fastq.gz
7023984822	2026-07-02 13:43:40	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018289_S15_R1_001.fastq.gz
7183854437	2026-07-02 13:44:38	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018289_S15_R2_001.fastq.gz
7323796418	2026-07-02 13:46:02	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018293_S16_R1_001.fastq.gz
7475396110	2026-07-02 13:47:19	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018293_S16_R2_001.fastq.gz
6742271922	2026-07-02 13:49:39	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018295_S17_R1_001.fastq.gz
6958873990	2026-07-02 13:50:05	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018295_S17_R2_001.fastq.gz
8471410845	2026-07-02 13:52:41	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018296_S18_R1_001.fastq.gz
9154575009	2026-07-02 13:53:05	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018296_S18_R2_001.fastq.gz
8984224672	2026-07-02 13:55:16	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018299_S19_R1_001.fastq.gz
9371704822	2026-07-02 13:56:10	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018299_S19_R2_001.fastq.gz
6332259330	2026-07-02 13:58:03	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018301_S20_R1_001.fastq.gz
6607785848	2026-07-02 13:59:20	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018301_S20_R2_001.fastq.gz
6714621610	2026-07-02 14:01:29	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018305_S21_R1_001.fastq.gz
7014402182	2026-07-02 14:02:15	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018305_S21_R2_001.fastq.gz
8784486651	2026-07-02 14:04:28	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018307_S22_R1_001.fastq.gz
9155613060	2026-07-02 14:05:09	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018307_S22_R2_001.fastq.gz
7885628779	2026-07-02 14:07:13	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018311_S23_R1_001.fastq.gz
8115645317	2026-07-02 14:08:31	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018311_S23_R2_001.fastq.gz
8998481409	2026-07-02 14:10:28	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018314_S24_R1_001.fastq.gz
9212451724	2026-07-02 14:11:30	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/HO-018314_S24_R2_001.fastq.gz
1886	2026-07-02 11:00:00	genpipe	/data/fastq/260630_A01288_0218_AHG1R4DRX5/SampleSheet.csv

… (the rest is in the original file)
```

## finley\_manifest\_2026-07-10.csv

[Open the file](inputs/finley_manifest_2026-07-10.csv) · CSV table, 451 KB

| path | bytes | mtime | owner | md5 |
|---|---|---|---|---|
| /data/.bash\_logout | 18 | 2023-02-14 09:11:48 | genpipe | 1e5fff286c8c689644eea69e569cd689 |
| /data/.bash\_profile | 141 | 2023-02-14 09:11:57 | genpipe | 89e4c77ae8330bf1d5dbeedf29153bdd |
| /data/.bashrc | 1126 | 2023-02-14 09:11:19 | genpipe | 04acba83c7dffd00cc5ddcf8d62b2a29 |
| /data/.condarc | 388 | 2023-02-14 09:11:09 | genpipe | 7265c69ef8c19332bf19c7e33dee20fd |
| /data/arrays/207402831883/207402831883\_gtc.tar | 587765951 | 2026-06-12 10:32:01 | iscansvc | 5b693bb3abc39f69b868d415fbe760fd |
| /data/arrays/207402831883/207402831883\_idat.tar | 1976320326 | 2026-06-12 09:34:57 | iscansvc | 65e040decebaf113dd4be40bd3fe024b |
| /data/arrays/207402831883/SampleSheet\_207402831883.csv | 3233 | 2026-06-12 08:55:16 | iscansvc | 99ae07e54fad505554850a375ab7b17a |
| /data/arrays/207402868030/207402868030\_gtc.tar | 623030200 | 2026-03-08 13:52:06 | iscansvc | 90c2459db50b492e2e9c208b18e69f52 |
| /data/arrays/207402868030/207402868030\_idat.tar | 1859982662 | 2026-03-08 11:15:30 | iscansvc | 4192ba7c849b97eca64bf7ce481da8db |
| /data/arrays/207402868030/SampleSheet\_207402868030.csv | 3485 | 2026-03-08 08:57:16 | iscansvc | 8400602884ee32fe139e897d2b665f77 |
| /data/arrays/207403692695/207403692695\_gtc.tar | 600648349 | 2026-06-08 13:08:03 | iscansvc | 03a11f40d62659816e126e58c2a6a7d0 |
| /data/arrays/207403692695/207403692695\_idat.tar | 1775250370 | 2026-06-08 13:20:24 | iscansvc | 5e4b43505838a5efc84963961474668f |
| /data/arrays/207403692695/SampleSheet\_207403692695.csv | 3613 | 2026-06-08 08:51:09 | iscansvc | 5da746b230dd4dcbe29eb63dd4309415 |
| /data/arrays/207405292245/207405292245\_gtc.tar | 620639360 | 2026-05-02 15:47:27 | iscansvc | a3e553d055426403ce52729eb85b47e8 |
| /data/arrays/207405292245/207405292245\_idat.tar | 1856843583 | 2026-05-02 13:41:03 | iscansvc | 3b87996a7725087aaceb695c25f274fc |
| /data/arrays/207405292245/SampleSheet\_207405292245.csv | 3347 | 2026-05-02 08:24:51 | iscansvc | 2eb9f3ec331d9bdf10d9083702cdb264 |
| /data/arrays/207406700701/207406700701\_gtc.tar | 594266416 | 2026-02-08 09:19:32 | iscansvc | b88328593ab45841b96e40a1eca8273a |
| /data/arrays/207406700701/207406700701\_idat.tar | 1844421766 | 2026-02-08 15:38:29 | iscansvc | 4db9e7bdb5ca9660e513b63ef1412817 |
| /data/arrays/207406700701/SampleSheet\_207406700701.csv | 3722 | 2026-02-08 08:41:47 | iscansvc | fd0a7480dc1dabce76ca084ce414a14c |
| /data/arrays/207413378874/207413378874\_gtc.tar | 578805162 | 2026-04-18 10:14:22 | iscansvc | c10d9e73145a522844d910a52de7eedc |
| /data/arrays/207413378874/207413378874\_idat.tar | 1913316698 | 2026-04-18 15:06:31 | iscansvc | 27695d2912aefa36af33b02e7b40161b |
| /data/arrays/207413378874/SampleSheet\_207413378874.csv | 3230 | 2026-04-18 08:52:22 | iscansvc | 6273f7d0f798d0198d188391ec94b9b7 |
| /data/arrays/207413702127/207413702127\_gtc.tar | 591696029 | 2026-02-04 11:54:33 | iscansvc | 610ec46c706f81210787ed9926a432ed |
| /data/arrays/207413702127/207413702127\_idat.tar | 1830607380 | 2026-02-04 14:24:28 | iscansvc | 01b9a51ea789d25ad68aca4416d1437f |
| /data/arrays/207413702127/SampleSheet\_207413702127.csv | 3871 | 2026-02-04 08:12:47 | iscansvc | 7908762008f8061884375d1e0a49afc6 |
| /data/arrays/207414243145/207414243145\_gtc.tar | 618217795 | 2026-04-09 15:13:28 | iscansvc | 9d0878c3fb504e496d9d6cf9dab5f68e |
| /data/arrays/207414243145/207414243145\_idat.tar | 1784960204 | 2026-04-09 10:48:20 | iscansvc | f79f2a5c8d16a7d52e3813072c94b975 |
| /data/arrays/207414243145/SampleSheet\_207414243145.csv | 4094 | 2026-04-09 08:06:35 | iscansvc | 4c897f6d34a6b783deed1cd64004bb6f |
| /data/arrays/207416459658/207416459658\_gtc.tar | 650469090 | 2026-03-17 14:35:01 | iscansvc | 109b61a0b9446c177639532f018c3069 |
| /data/arrays/207416459658/207416459658\_idat.tar | 1899140956 | 2026-03-17 12:45:45 | iscansvc | c540e6965d309483b4c485c1100b67d3 |
| /data/arrays/207416459658/SampleSheet\_207416459658.csv | 3416 | 2026-03-17 08:50:25 | iscansvc | ff338ff9e8eecde118c166be2fce538e |
| /data/arrays/207419297793/207419297793\_gtc.tar | 627550337 | 2026-03-03 10:17:10 | iscansvc | 9c22d3071a617e3941f131ef0368eefc |
| /data/arrays/207419297793/207419297793\_idat.tar | 2011969175 | 2026-03-03 13:15:58 | iscansvc | f15857fad2068a06a186386e4b09404d |
| /data/arrays/207419297793/SampleSheet\_207419297793.csv | 3381 | 2026-03-03 08:09:20 | iscansvc | e66b1621c9847b9513082b7ab01e37d5 |
| /data/arrays/207420909046/207420909046\_gtc.tar | 632229673 | 2026-04-04 10:26:18 | iscansvc | 5715fbf8507801aa43a7bd4c9c42c18f |
| /data/arrays/207420909046/207420909046\_idat.tar | 1842544148 | 2026-04-04 13:47:08 | iscansvc | 9392733857f8a254430dd72f328588cc |
| /data/arrays/207420909046/SampleSheet\_207420909046.csv | 3666 | 2026-04-04 08:10:41 | iscansvc | b74f862038c5799f9dea78fece0dd501 |
| /data/arrays/207422157486/207422157486\_gtc.tar | 654559146 | 2026-01-12 09:03:00 | iscansvc | 4d619df50a0c074ee00f27dceb9f1b33 |
| /data/arrays/207422157486/207422157486\_idat.tar | 1781900451 | 2026-01-12 13:20:01 | iscansvc | 5094036031526d54d5351ca97eed3681 |
| /data/arrays/207422157486/SampleSheet\_207422157486.csv | 3902 | 2026-01-12 08:57:54 | iscansvc | 80da8a16bb8c1ca1310a0dabd7253bf9 |
| /data/arrays/207429565673/207429565673\_gtc.tar | 630592422 | 2026-02-13 10:10:59 | iscansvc | 57aa70846616cec84f4fdda4699ac742 |
| /data/arrays/207429565673/207429565673\_idat.tar | 1995100814 | 2026-02-13 14:33:10 | iscansvc | 766302312ab220ca91cf5be8574e302f |
| /data/arrays/207429565673/SampleSheet\_207429565673.csv | 3756 | 2026-02-13 08:08:39 | iscansvc | 82b479265b1b23857d9d1432e3cf1848 |
| /data/arrays/207431153057/207431153057\_gtc.tar | 608098000 | 2026-02-17 15:39:13 | iscansvc | 969d3df1acac891856196a04ec2868e7 |
| /data/arrays/207431153057/207431153057\_idat.tar | 1998629531 | 2026-02-17 11:24:21 | iscansvc | 08a64111dd83561ca8123df57e7a4765 |
| /data/arrays/207431153057/SampleSheet\_207431153057.csv | 3595 | 2026-02-17 08:38:23 | iscansvc | 94b51b030d1ef6c8ee7cf567894e2728 |
| /data/arrays/207431199978/207431199978\_gtc.tar | 587587066 | 2026-05-16 12:28:20 | iscansvc | d0b27d5e8568c9c5dc0740b0812d81a9 |
| /data/arrays/207431199978/207431199978\_idat.tar | 1811300590 | 2026-05-16 11:02:56 | iscansvc | 3a02769a0dfaa1864aca9d3986bd46f5 |
| /data/arrays/207431199978/SampleSheet\_207431199978.csv | 3447 | 2026-05-16 08:15:39 | iscansvc | 5b5ec854e476ecc8eb6e88fcf0f25ddb |
| /data/arrays/207431491102/207431491102\_gtc.tar | 626816912 | 2026-05-25 09:27:00 | iscansvc | a3a34ac65651b3aedc38f66c6b56866d |
| /data/arrays/207431491102/207431491102\_idat.tar | 1854626664 | 2026-05-25 11:56:50 | iscansvc | 716fb01ced33d9b1e587094c3f9e187e |
| /data/arrays/207431491102/SampleSheet\_207431491102.csv | 3004 | 2026-05-25 08:49:06 | iscansvc | 16a71e4f7e28b821281b011c6323bec2 |
| /data/arrays/207433167075/207433167075\_gtc.tar | 640102394 | 2026-01-30 13:33:14 | iscansvc | 27e9c91f27eb5726edeae1cc40537850 |
| /data/arrays/207433167075/207433167075\_idat.tar | 1914788432 | 2026-01-30 10:53:01 | iscansvc | 22c9b8c35325ccd559c88d3fc9e3da39 |
| /data/arrays/207433167075/SampleSheet\_207433167075.csv | 3981 | 2026-01-30 08:47:01 | iscansvc | 7efac08f736cea4889561ff66e8ef145 |
| /data/arrays/207435325390/207435325390\_gtc.tar | 579036258 | 2026-07-01 10:36:34 | iscansvc | be44b65094f9afe03b4f894bc7e0b00f |
| /data/arrays/207435325390/207435325390\_idat.tar | 1889432981 | 2026-07-01 15:21:50 | iscansvc | a02a78ae0c1a8cb288ddfa0820553efd |
| /data/arrays/207435325390/SampleSheet\_207435325390.csv | 3998 | 2026-07-01 08:37:09 | iscansvc | 52682706eba6543cd1510f0974341ada |
| /data/arrays/207435378678/207435378678\_gtc.tar | 631678632 | 2026-03-31 13:17:51 | iscansvc | df9acfc63d755e97090661449859cf32 |

… (3,554 more rows in the original file)

## mirror\_md5\_sweep\_2026-07-17.csv

[Open the file](inputs/mirror_md5_sweep_2026-07-17.csv) · CSV table, 280 KB

| bytes | mtime | md5 | path |
|---|---|---|---|
| 587765951 | 2026-06-12 10:32:01 | 5b693bb3abc39f69b868d415fbe760fd | /mirror/data/arrays/207402831883/207402831883\_gtc.tar |
| 1976320326 | 2026-06-12 09:34:57 | 65e040decebaf113dd4be40bd3fe024b | /mirror/data/arrays/207402831883/207402831883\_idat.tar |
| 3233 | 2026-06-12 08:55:16 | 99ae07e54fad505554850a375ab7b17a | /mirror/data/arrays/207402831883/SampleSheet\_207402831883.csv |
| 623030200 | 2026-03-08 13:52:06 | 90c2459db50b492e2e9c208b18e69f52 | /mirror/data/arrays/207402868030/207402868030\_gtc.tar |
| 1859982662 | 2026-03-08 11:15:30 | 4192ba7c849b97eca64bf7ce481da8db | /mirror/data/arrays/207402868030/207402868030\_idat.tar |
| 3485 | 2026-03-08 08:57:16 | 8400602884ee32fe139e897d2b665f77 | /mirror/data/arrays/207402868030/SampleSheet\_207402868030.csv |
| 600648349 | 2026-06-08 13:08:03 | 03a11f40d62659816e126e58c2a6a7d0 | /mirror/data/arrays/207403692695/207403692695\_gtc.tar |
| 1775250370 | 2026-06-08 13:20:24 | 5e4b43505838a5efc84963961474668f | /mirror/data/arrays/207403692695/207403692695\_idat.tar |
| 3613 | 2026-06-08 08:51:09 | 5da746b230dd4dcbe29eb63dd4309415 | /mirror/data/arrays/207403692695/SampleSheet\_207403692695.csv |
| 620639360 | 2026-05-02 15:47:27 | a3e553d055426403ce52729eb85b47e8 | /mirror/data/arrays/207405292245/207405292245\_gtc.tar |
| 1856843583 | 2026-05-02 13:41:03 | 3b87996a7725087aaceb695c25f274fc | /mirror/data/arrays/207405292245/207405292245\_idat.tar |
| 3347 | 2026-05-02 08:24:51 | 2eb9f3ec331d9bdf10d9083702cdb264 | /mirror/data/arrays/207405292245/SampleSheet\_207405292245.csv |
| 594266416 | 2026-02-08 09:19:32 | b88328593ab45841b96e40a1eca8273a | /mirror/data/arrays/207406700701/207406700701\_gtc.tar |
| 1844421766 | 2026-02-08 15:38:29 | 4db9e7bdb5ca9660e513b63ef1412817 | /mirror/data/arrays/207406700701/207406700701\_idat.tar |
| 3722 | 2026-02-08 08:41:47 | fd0a7480dc1dabce76ca084ce414a14c | /mirror/data/arrays/207406700701/SampleSheet\_207406700701.csv |
| 578805162 | 2026-04-18 10:14:22 | c10d9e73145a522844d910a52de7eedc | /mirror/data/arrays/207413378874/207413378874\_gtc.tar |
| 1913316698 | 2026-04-18 15:06:31 | 27695d2912aefa36af33b02e7b40161b | /mirror/data/arrays/207413378874/207413378874\_idat.tar |
| 3230 | 2026-04-18 08:52:22 | 6273f7d0f798d0198d188391ec94b9b7 | /mirror/data/arrays/207413378874/SampleSheet\_207413378874.csv |
| 591696029 | 2026-02-04 11:54:33 | 610ec46c706f81210787ed9926a432ed | /mirror/data/arrays/207413702127/207413702127\_gtc.tar |
| 1830607380 | 2026-02-04 14:24:28 | 01b9a51ea789d25ad68aca4416d1437f | /mirror/data/arrays/207413702127/207413702127\_idat.tar |
| 3871 | 2026-02-04 08:12:47 | 7908762008f8061884375d1e0a49afc6 | /mirror/data/arrays/207413702127/SampleSheet\_207413702127.csv |
| 618217795 | 2026-04-09 15:13:28 | 9d0878c3fb504e496d9d6cf9dab5f68e | /mirror/data/arrays/207414243145/207414243145\_gtc.tar |
| 1784960204 | 2026-04-09 10:48:20 | f79f2a5c8d16a7d52e3813072c94b975 | /mirror/data/arrays/207414243145/207414243145\_idat.tar |
| 4094 | 2026-04-09 08:06:35 | 4c897f6d34a6b783deed1cd64004bb6f | /mirror/data/arrays/207414243145/SampleSheet\_207414243145.csv |
| 650469090 | 2026-03-17 14:35:01 | 109b61a0b9446c177639532f018c3069 | /mirror/data/arrays/207416459658/207416459658\_gtc.tar |
| 1899140956 | 2026-03-17 12:45:45 | c540e6965d309483b4c485c1100b67d3 | /mirror/data/arrays/207416459658/207416459658\_idat.tar |
| 3416 | 2026-03-17 08:50:25 | ff338ff9e8eecde118c166be2fce538e | /mirror/data/arrays/207416459658/SampleSheet\_207416459658.csv |
| 627550337 | 2026-03-03 10:17:10 | 9c22d3071a617e3941f131ef0368eefc | /mirror/data/arrays/207419297793/207419297793\_gtc.tar |
| 2011969175 | 2026-03-03 13:15:58 | f15857fad2068a06a186386e4b09404d | /mirror/data/arrays/207419297793/207419297793\_idat.tar |
| 3381 | 2026-03-03 08:09:20 | e66b1621c9847b9513082b7ab01e37d5 | /mirror/data/arrays/207419297793/SampleSheet\_207419297793.csv |
| 632229673 | 2026-04-04 10:26:18 | 5715fbf8507801aa43a7bd4c9c42c18f | /mirror/data/arrays/207420909046/207420909046\_gtc.tar |
| 1842544148 | 2026-04-04 13:47:08 | 9392733857f8a254430dd72f328588cc | /mirror/data/arrays/207420909046/207420909046\_idat.tar |
| 3666 | 2026-04-04 08:10:41 | b74f862038c5799f9dea78fece0dd501 | /mirror/data/arrays/207420909046/SampleSheet\_207420909046.csv |
| 654559146 | 2026-01-12 09:03:00 | 4d619df50a0c074ee00f27dceb9f1b33 | /mirror/data/arrays/207422157486/207422157486\_gtc.tar |
| 1781900451 | 2026-01-12 13:20:01 | 5094036031526d54d5351ca97eed3681 | /mirror/data/arrays/207422157486/207422157486\_idat.tar |
| 3902 | 2026-01-12 08:57:54 | 80da8a16bb8c1ca1310a0dabd7253bf9 | /mirror/data/arrays/207422157486/SampleSheet\_207422157486.csv |
| 630592422 | 2026-02-13 10:10:59 | 57aa70846616cec84f4fdda4699ac742 | /mirror/data/arrays/207429565673/207429565673\_gtc.tar |
| 1995100814 | 2026-02-13 14:33:10 | 766302312ab220ca91cf5be8574e302f | /mirror/data/arrays/207429565673/207429565673\_idat.tar |
| 3756 | 2026-02-13 08:08:39 | 82b479265b1b23857d9d1432e3cf1848 | /mirror/data/arrays/207429565673/SampleSheet\_207429565673.csv |
| 608098000 | 2026-02-17 15:39:13 | 969d3df1acac891856196a04ec2868e7 | /mirror/data/arrays/207431153057/207431153057\_gtc.tar |
| 1998629531 | 2026-02-17 11:24:21 | 08a64111dd83561ca8123df57e7a4765 | /mirror/data/arrays/207431153057/207431153057\_idat.tar |
| 3595 | 2026-02-17 08:38:23 | 94b51b030d1ef6c8ee7cf567894e2728 | /mirror/data/arrays/207431153057/SampleSheet\_207431153057.csv |
| 587587066 | 2026-05-16 12:28:20 | d0b27d5e8568c9c5dc0740b0812d81a9 | /mirror/data/arrays/207431199978/207431199978\_gtc.tar |
| 1811300590 | 2026-05-16 11:02:56 | 3a02769a0dfaa1864aca9d3986bd46f5 | /mirror/data/arrays/207431199978/207431199978\_idat.tar |
| 3447 | 2026-05-16 08:15:39 | 5b5ec854e476ecc8eb6e88fcf0f25ddb | /mirror/data/arrays/207431199978/SampleSheet\_207431199978.csv |
| 626816912 | 2026-05-25 09:27:00 | a3a34ac65651b3aedc38f66c6b56866d | /mirror/data/arrays/207431491102/207431491102\_gtc.tar |
| 1854626664 | 2026-05-25 11:56:50 | 716fb01ced33d9b1e587094c3f9e187e | /mirror/data/arrays/207431491102/207431491102\_idat.tar |
| 3004 | 2026-05-25 08:49:06 | 16a71e4f7e28b821281b011c6323bec2 | /mirror/data/arrays/207431491102/SampleSheet\_207431491102.csv |
| 640102394 | 2026-01-30 13:33:14 | 27e9c91f27eb5726edeae1cc40537850 | /mirror/data/arrays/207433167075/207433167075\_gtc.tar |
| 1914788432 | 2026-01-30 10:53:01 | 22c9b8c35325ccd559c88d3fc9e3da39 | /mirror/data/arrays/207433167075/207433167075\_idat.tar |
| 3981 | 2026-01-30 08:47:01 | 7efac08f736cea4889561ff66e8ef145 | /mirror/data/arrays/207433167075/SampleSheet\_207433167075.csv |
| 579036258 | 2026-07-01 10:36:34 | be44b65094f9afe03b4f894bc7e0b00f | /mirror/data/arrays/207435325390/207435325390\_gtc.tar |
| 1889432981 | 2026-07-01 15:21:50 | a02a78ae0c1a8cb288ddfa0820553efd | /mirror/data/arrays/207435325390/207435325390\_idat.tar |
| 3998 | 2026-07-01 08:37:09 | 52682706eba6543cd1510f0974341ada | /mirror/data/arrays/207435325390/SampleSheet\_207435325390.csv |
| 631678632 | 2026-03-31 13:17:51 | df9acfc63d755e97090661449859cf32 | /mirror/data/arrays/207435378678/207435378678\_gtc.tar |
| 2007174497 | 2026-03-31 10:33:03 | 6623816a168eb62db86f5c683a1b448d | /mirror/data/arrays/207435378678/207435378678\_idat.tar |
| 3961 | 2026-03-31 08:12:41 | 0c165a09921f2fdc6fc2acd9f8260e64 | /mirror/data/arrays/207435378678/SampleSheet\_207435378678.csv |
| 610371958 | 2026-01-25 10:44:10 | 7d303efc0fe65df99abea6ce47241638 | /mirror/data/arrays/207441297970/207441297970\_gtc.tar |
| 1796774055 | 2026-01-25 14:19:39 | 0e599cd0cf989ec5ce1651a411c7ceb3 | /mirror/data/arrays/207441297970/207441297970\_idat.tar |

… (2,005 more rows in the original file)

## mirror\_nightly.log

[Open the file](inputs/mirror_nightly.log) · log, 278 KB

```
2026/07/06 01:30:05 [22896] receiving file list
2026/07/06 01:30:18 [22896] sent 126888 bytes  received 490814 bytes  total size 23794275122104
2026-07-06 01:30:19 mirror_nightly: rc=0 mirror OK
2026/07/07 01:30:06 [24446] receiving file list
2026/07/07 01:30:17 [24446] sent 91987 bytes  received 407064 bytes  total size 23794275122104
2026-07-07 01:30:18 mirror_nightly: rc=0 mirror OK
2026/07/08 01:30:05 [26938] receiving file list
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/SampleSheet.csv
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/Demultiplex_Stats.csv
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015262_S24_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015262_S24_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015260_S23_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015260_S23_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015257_S22_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015257_S22_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015254_S21_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015254_S21_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015253_S20_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015253_S20_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015249_S19_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015249_S19_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015246_S18_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015246_S18_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015245_S17_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015245_S17_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015242_S16_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015242_S16_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015240_S15_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015240_S15_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015236_S14_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015236_S14_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015233_S13_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015233_S13_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015231_S12_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015231_S12_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015227_S11_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015227_S11_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015224_S10_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015224_S10_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015221_S9_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015221_S9_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015217_S8_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015217_S8_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015214_S7_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015214_S7_R1_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015212_S6_R2_001.fastq.gz
2026/07/08 01:30:17 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015212_S6_R1_001.fastq.gz
2026/07/08 01:30:18 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015208_S5_R2_001.fastq.gz
2026/07/08 01:30:18 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015208_S5_R1_001.fastq.gz
2026/07/08 01:30:18 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015207_S4_R2_001.fastq.gz
2026/07/08 01:30:18 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015207_S4_R1_001.fastq.gz
2026/07/08 01:30:18 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015204_S3_R2_001.fastq.gz
2026/07/08 01:30:18 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015204_S3_R1_001.fastq.gz
2026/07/08 01:30:18 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015202_S2_R2_001.fastq.gz
2026/07/08 01:30:18 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015202_S2_R1_001.fastq.gz
2026/07/08 01:30:18 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015200_S1_R2_001.fastq.gz
2026/07/08 01:30:18 [26938] *deleting   fastq/260305_A01288_0195_BH7WHKDRX5/CH-015200_S1_R1_001.fastq.gz
2026/07/08 01:30:20 [26938] sent 123400 bytes  received 454615 bytes  total size 23407994650425
2026-07-08 01:30:21 mirror_nightly: rc=0 mirror OK
2026/07/09 01:30:03 [29538] receiving file list
2026/07/09 01:34:35 [29538] >f+++++++++ vcf/joint/CH_joint_2026-07.vcf.gz
2026/07/09 01:34:35 [29538] >f+++++++++ vcf/joint/CH_joint_2026-07.vcf.gz.tbi
2026/07/09 01:34:37 [29538] sent 91187 bytes  received 29303380462 bytes  total size 23437297550425
2026-07-09 01:34:38 mirror_nightly: rc=0 mirror OK
2026/07/10 01:30:05 [31141] receiving file list
2026/07/10 01:30:18 [31141] cd+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/
2026/07/10 01:30:18 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/Demultiplex_Stats.csv
2026/07/10 01:31:31 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018390_S1_R1_001.fastq.gz
2026/07/10 01:32:49 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018390_S1_R2_001.fastq.gz
2026/07/10 01:33:49 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018394_S2_R1_001.fastq.gz
2026/07/10 01:34:53 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018394_S2_R2_001.fastq.gz
2026/07/10 01:36:13 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018398_S3_R1_001.fastq.gz
2026/07/10 01:37:35 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018398_S3_R2_001.fastq.gz
2026/07/10 01:38:37 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018400_S4_R1_001.fastq.gz
2026/07/10 01:39:41 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018400_S4_R2_001.fastq.gz
2026/07/10 01:40:45 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018402_S5_R1_001.fastq.gz
2026/07/10 01:41:50 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018402_S5_R2_001.fastq.gz
2026/07/10 01:43:01 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018406_S6_R1_001.fastq.gz
2026/07/10 01:44:14 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018406_S6_R2_001.fastq.gz
2026/07/10 01:45:31 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018407_S7_R1_001.fastq.gz
2026/07/10 01:46:52 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018407_S7_R2_001.fastq.gz
2026/07/10 01:47:59 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018408_S8_R1_001.fastq.gz
2026/07/10 01:49:11 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018408_S8_R2_001.fastq.gz
2026/07/10 01:50:18 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018409_S9_R1_001.fastq.gz
2026/07/10 01:51:28 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018409_S9_R2_001.fastq.gz
2026/07/10 01:52:50 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018412_S10_R1_001.fastq.gz
2026/07/10 01:54:18 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018412_S10_R2_001.fastq.gz
2026/07/10 01:55:37 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018416_S11_R1_001.fastq.gz
2026/07/10 01:57:02 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018416_S11_R2_001.fastq.gz
2026/07/10 01:58:07 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018419_S12_R1_001.fastq.gz
2026/07/10 01:59:16 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018419_S12_R2_001.fastq.gz
2026/07/10 02:00:10 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018420_S13_R1_001.fastq.gz
2026/07/10 02:01:09 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018420_S13_R2_001.fastq.gz
2026/07/10 02:02:17 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018424_S14_R1_001.fastq.gz
2026/07/10 02:03:32 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/JE-018424_S14_R2_001.fastq.gz
2026/07/10 02:03:32 [31141] >f+++++++++ fastq/260707_VH00902_0123_AAGH2M6M5/SampleSheet.csv
2026/07/10 02:03:34 [31141] sent 74882 bytes  received 222679721149 bytes  total size 23659976840240
2026-07-10 02:03:35 mirror_nightly: rc=0 mirror OK
2026/07/11 01:30:06 [32504] receiving file list
2026/07/11 01:30:19 [32504] sent 72134 bytes  received 438310 bytes  total size 23659976840240
2026-07-11 01:30:20 mirror_nightly: rc=0 mirror OK
2026/07/12 01:30:03 [34956] receiving file list
2026/07/12 01:30:18 [34956] sent 119692 bytes  received 437976 bytes  total size 23659976840240
2026-07-12 01:30:19 mirror_nightly: rc=0 mirror OK
2026/07/13 01:30:05 [37396] receiving file list
2026/07/13 01:30:19 [37396] *deleting   .condarc
2026/07/13 01:30:19 [37396] *deleting   .bashrc
2026/07/13 01:30:19 [37396] *deleting   .bash_profile
2026/07/13 01:30:19 [37396] *deleting   .bash_logout
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/samples.csv
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/README.txt
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BRG23B_final.vcf.gz.tbi
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BRG23B_final.vcf.gz
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001310.cram.crai
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001310.cram
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001307.cram.crai
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001307.cram
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001303.cram.crai
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001303.cram
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001302.cram.crai
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001302.cram
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001298.cram.crai
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001298.cram
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001297.cram.crai
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001297.cram
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001296.cram.crai
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001296.cram
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001294.cram.crai
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001294.cram
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001291.cram.crai
2026/07/13 01:30:19 [37396] *deleting   closed/2023/BRG23B/BG-001291.cram

… (the rest is in the original file)
```

## sequencer\_storage\_2026-07-20.txt

[Open the file](inputs/sequencer_storage_2026-07-20.txt) · text, 2 KB

```
SEQUENCER LOCAL STORAGE  -  Mon 20 Jul 2026 07:15          K. Rahman, Sequencing Lab
Sizes in GB (decimal). "Sent" = transfer to finley / demux completed.

NovaSeq 6000  A01288        D:  3200 total      236 free
------------------------------------------------------------------------------
run folder                            BCL    sent          status
260605_A01288_0212_AHF2LNDRX5         418    08 Jun 08:40  Complete
260610_A01288_0213_BHF2MTDRX5         396    12 Jun 13:30  Complete
260616_A01288_0215_AHF6C7DRX5         392    18 Jun 11:20  Complete
260623_A01288_0216_BHF6CDDRX5         401    25 Jun 13:10  Complete
260630_A01288_0218_AHG1R4DRX5         395    02 Jul 12:15  Complete
260710_A01288_0220_BHG1RJDRX5         404    13 Jul 09:05  Complete
(service, reagent and software folders 558)

  runs_tidy.ps1 fires when a run is started. If D: has less than the run
  needs it removes the oldest "Complete" run folder, then the next oldest,
  until there is room. No recycle bin.

  Booked:  Tue 21 Jul 14:00   S2 flow cell, 2x151    needs 510
           Fri 24 Jul 15:00   S2 flow cell, 2x151    needs 510

  Copying a run folder off D: to finley runs about 110 MB/s.

NextSeq 2000  VH00902       local store  6300 total     4870 free
------------------------------------------------------------------------------
260629_VH00902_0121_AAGF9PLM5         238    01 Jul 14:50  Complete
260707_VH00902_0123_AAGH2M6M5         231    09 Jul 09:10  Complete
260714_VH00902_0125_AAGH3C2M5         229    16 Jul 10:55  Complete
(cleared by field service 26 Jun when the control software was reinstalled)

MiSeq  M04211               D:  650 total       471 free
------------------------------------------------------------------------------
260624_M04211_0391_000000000-LN9R4     14    26 Jun 08:30  Complete
260701_M04211_0392_000000000-LP3GG     14    03 Jul 08:25  Complete
260714_M04211_0394_000000000-LP3HT     14    16 Jul 08:20  Complete
(keeps the last three runs)
```

## tape\_catalog.csv

[Open the file](inputs/tape_catalog.csv) · CSV table, 712 KB

| set\_id | volume | seq | path | bytes | mtime | md5 |
|---|---|---|---|---|---|---|
| ARCH-2023 | GL0288L6 | 1 | ./closed/2023/BRG23B/BG-001207.cram | 15202388123 | 2023-09-18 00:00:53 | 562b453fac379927cc59a5139b19d80b |
| ARCH-2023 | GL0288L6 | 2 | ./closed/2023/BRG23B/BG-001207.cram.crai | 1617647 | 2023-09-18 00:08:53 | dbdfba6127d2f68290350d268f1c50d0 |
| ARCH-2023 | GL0288L6 | 3 | ./closed/2023/BRG23B/BG-001208.cram | 16516546591 | 2023-09-18 05:11:54 | af9000c5079cf4efa5d43a097d8a56eb |
| ARCH-2023 | GL0288L6 | 4 | ./closed/2023/BRG23B/BG-001208.cram.crai | 1294789 | 2023-09-18 05:17:54 | 4bc7f594e7bd64d3fcd27178cde352a7 |
| ARCH-2023 | GL0288L6 | 5 | ./closed/2023/BRG23B/BG-001212.cram | 16269454388 | 2023-09-18 09:53:46 | e37a18ded3b961c137857fa202ef65f2 |
| ARCH-2023 | GL0288L6 | 6 | ./closed/2023/BRG23B/BG-001212.cram.crai | 1564160 | 2023-09-18 10:00:46 | e125caa67124d3369a2a561ea131dd04 |
| ARCH-2023 | GL0288L6 | 7 | ./closed/2023/BRG23B/BG-001213.cram | 14754299098 | 2023-09-18 14:53:31 | bd7fc22e11aff15968fc510202e2c575 |
| ARCH-2023 | GL0288L6 | 8 | ./closed/2023/BRG23B/BG-001213.cram.crai | 1440355 | 2023-09-18 14:59:31 | 160c391194eb75e03b6ac47d2f8290d6 |
| ARCH-2023 | GL0288L6 | 9 | ./closed/2023/BRG23B/BG-001214.cram | 19268177332 | 2023-09-18 19:56:04 | f1eee5d2943ec721ef4c8d0753464365 |
| ARCH-2023 | GL0288L6 | 10 | ./closed/2023/BRG23B/BG-001214.cram.crai | 1191769 | 2023-09-18 20:00:04 | 2ad427db82bb694a22e008f565ddbfcd |
| ARCH-2023 | GL0288L6 | 11 | ./closed/2023/BRG23B/BG-001216.cram | 19100464222 | 2023-09-19 00:40:26 | fb4d91eddbe85bf8462e0c4583c62404 |
| ARCH-2023 | GL0288L6 | 12 | ./closed/2023/BRG23B/BG-001216.cram.crai | 1359018 | 2023-09-19 00:47:26 | 10fc3f88332017d7ef43328b668c79cb |
| ARCH-2023 | GL0288L6 | 13 | ./closed/2023/BRG23B/BG-001220.cram | 17885830021 | 2023-09-19 05:49:41 | 0c9944bbe9d17a005adc0cfbea3c9f54 |
| ARCH-2023 | GL0288L6 | 14 | ./closed/2023/BRG23B/BG-001220.cram.crai | 1559854 | 2023-09-19 05:57:41 | e92f5ba76973d6d1a8f6c8bf5a9f9930 |
| ARCH-2023 | GL0288L6 | 15 | ./closed/2023/BRG23B/BG-001221.cram | 18917423153 | 2023-09-19 10:36:02 | 193a69e9eb95401b5c512c8cab3fdda6 |
| ARCH-2023 | GL0288L6 | 16 | ./closed/2023/BRG23B/BG-001221.cram.crai | 1153334 | 2023-09-19 10:42:02 | 1b601242aad93f51cd9afa553fa9684a |
| ARCH-2023 | GL0288L6 | 17 | ./closed/2023/BRG23B/BG-001225.cram | 15689462210 | 2023-09-19 15:22:52 | e6e0002599df6fb21bfd3c1b3e3397e0 |
| ARCH-2023 | GL0288L6 | 18 | ./closed/2023/BRG23B/BG-001225.cram.crai | 1512753 | 2023-09-19 15:27:52 | d80c19e8ef644e205b91b71c4801a2af |
| ARCH-2023 | GL0288L6 | 19 | ./closed/2023/BRG23B/BG-001227.cram | 18933734095 | 2023-09-19 20:28:45 | 0d039e7dc5ca9ff8f04f782a8f904c03 |
| ARCH-2023 | GL0288L6 | 20 | ./closed/2023/BRG23B/BG-001227.cram.crai | 1417470 | 2023-09-19 20:37:45 | 4a1e278e31f7281b248764865fe53765 |
| ARCH-2023 | GL0288L6 | 21 | ./closed/2023/BRG23B/BG-001229.cram | 14656352109 | 2023-09-20 01:19:53 | 155a2749904a597b2098efd4d48305b9 |
| ARCH-2023 | GL0288L6 | 22 | ./closed/2023/BRG23B/BG-001229.cram.crai | 1671273 | 2023-09-20 01:22:53 | 711c11dec67c3acf33c18e0af4ece791 |
| ARCH-2023 | GL0288L6 | 23 | ./closed/2023/BRG23B/BG-001231.cram | 15013685221 | 2023-09-20 06:21:02 | 1b673bce55e34b43783fc7ab8f1650b4 |
| ARCH-2023 | GL0288L6 | 24 | ./closed/2023/BRG23B/BG-001231.cram.crai | 1198715 | 2023-09-20 06:25:02 | f76e7d482501d2594a6c378990705cd1 |
| ARCH-2023 | GL0288L6 | 25 | ./closed/2023/BRG23B/BG-001235.cram | 16499853532 | 2023-09-20 11:01:26 | 7385190e86d5feee70f9a124b1fe7cf6 |
| ARCH-2023 | GL0288L6 | 26 | ./closed/2023/BRG23B/BG-001235.cram.crai | 1570548 | 2023-09-20 11:09:26 | 187ade0e0968ca5cf3d7e2a0f5add4f1 |
| ARCH-2023 | GL0288L6 | 27 | ./closed/2023/BRG23B/BG-001236.cram | 14243538460 | 2023-09-20 16:06:56 | 4cce1101807b6d315cdc9051d82aec0d |
| ARCH-2023 | GL0288L6 | 28 | ./closed/2023/BRG23B/BG-001236.cram.crai | 1330510 | 2023-09-20 16:09:56 | 4887cb6ea2ae0d1e1ccb217129f15603 |
| ARCH-2023 | GL0288L6 | 29 | ./closed/2023/BRG23B/BG-001240.cram | 14240551389 | 2023-09-20 20:46:30 | 3a093189da019ad1dea33e1aae6163a6 |
| ARCH-2023 | GL0288L6 | 30 | ./closed/2023/BRG23B/BG-001240.cram.crai | 1351050 | 2023-09-20 20:53:30 | 410ad2061fc4e6bf7270e95be063ebd7 |
| ARCH-2023 | GL0288L6 | 31 | ./closed/2023/BRG23B/BG-001241.cram | 18739752759 | 2023-09-21 02:00:00 | 1fd22a4ff9c8d4c760a946a45506207c |
| ARCH-2023 | GL0288L6 | 32 | ./closed/2023/BRG23B/BG-001241.cram.crai | 1361027 | 2023-09-21 02:04:00 | 171a27279fd04fc6dba9d15588c92c1a |
| ARCH-2023 | GL0288L6 | 33 | ./closed/2023/BRG23B/BG-001243.cram | 17083852236 | 2023-09-21 06:49:14 | c7c2b90b8dd229f064ed3773caf6e880 |
| ARCH-2023 | GL0288L6 | 34 | ./closed/2023/BRG23B/BG-001243.cram.crai | 1696488 | 2023-09-21 06:54:14 | 4c6adaebd873727e9afe799cf23685d7 |
| ARCH-2023 | GL0288L6 | 35 | ./closed/2023/BRG23B/BG-001246.cram | 13965422545 | 2023-09-21 11:51:09 | 7425510308aee2bb1ab5c244f655e880 |
| ARCH-2023 | GL0288L6 | 36 | ./closed/2023/BRG23B/BG-001246.cram.crai | 1134198 | 2023-09-21 11:58:09 | 5c621ee62b9f2bf0db1fc2d5dd5be2d2 |
| ARCH-2023 | GL0288L6 | 37 | ./closed/2023/BRG23B/BG-001248.cram | 14815973084 | 2023-09-21 16:24:02 | d8b1f5ce411912573c193c5f488cba01 |
| ARCH-2023 | GL0288L6 | 38 | ./closed/2023/BRG23B/BG-001248.cram.crai | 1381501 | 2023-09-21 16:31:02 | f00da4bceecc4a803c584ee219d5080c |
| ARCH-2023 | GL0288L6 | 39 | ./closed/2023/BRG23B/BG-001250.cram | 15780979277 | 2023-09-21 21:33:06 | 4c097f0dea12094aad7cf7f9925f9302 |
| ARCH-2023 | GL0288L6 | 40 | ./closed/2023/BRG23B/BG-001250.cram.crai | 1581032 | 2023-09-21 21:38:06 | 225c2f4c78741ec0de1aad048f505b45 |
| ARCH-2023 | GL0288L6 | 41 | ./closed/2023/BRG23B/BG-001254.cram | 19120466848 | 2023-09-22 02:29:33 | 3f4ddc6c21e4480b331b3ef528810f95 |
| ARCH-2023 | GL0288L6 | 42 | ./closed/2023/BRG23B/BG-001254.cram.crai | 1109813 | 2023-09-22 02:35:33 | 43eaeb38fbecbd0a9def90dac154be4f |
| ARCH-2023 | GL0288L6 | 43 | ./closed/2023/BRG23B/BG-001257.cram | 16029870635 | 2023-09-22 07:13:30 | 90cd16467eb53866a73f55daac0f2805 |
| ARCH-2023 | GL0288L6 | 44 | ./closed/2023/BRG23B/BG-001257.cram.crai | 1649752 | 2023-09-22 07:19:30 | 5f92228dda185c112f12df250fe603d0 |
| ARCH-2023 | GL0288L6 | 45 | ./closed/2023/BRG23B/BG-001258.cram | 17459037499 | 2023-09-22 12:19:10 | 14b43ff46538e9783cfef746619cbe8d |
| ARCH-2023 | GL0288L6 | 46 | ./closed/2023/BRG23B/BG-001258.cram.crai | 1595054 | 2023-09-22 12:24:10 | 02f7f05fd45212c81a675599efe50336 |
| ARCH-2023 | GL0288L6 | 47 | ./closed/2023/BRG23B/BG-001261.cram | 17959431408 | 2023-09-22 17:08:14 | 6e1bf15de453ddf6f17062912fab3532 |
| ARCH-2023 | GL0288L6 | 48 | ./closed/2023/BRG23B/BG-001261.cram.crai | 1316599 | 2023-09-22 17:13:14 | 434fc562dcf7763671e5f348dd9a5cf0 |
| ARCH-2023 | GL0288L6 | 49 | ./closed/2023/BRG23B/BG-001262.cram | 14090676294 | 2023-09-22 21:52:49 | aabe16b93880b80e44136067a9a49790 |
| ARCH-2023 | GL0288L6 | 50 | ./closed/2023/BRG23B/BG-001262.cram.crai | 1412374 | 2023-09-22 21:59:49 | 500aca91d2f6057a7b4a68c2bf0b9641 |
| ARCH-2023 | GL0288L6 | 51 | ./closed/2023/BRG23B/BG-001266.cram | 18453110850 | 2023-09-23 02:55:07 | 6430c6abddfae249cca6b600f163f843 |
| ARCH-2023 | GL0288L6 | 52 | ./closed/2023/BRG23B/BG-001266.cram.crai | 1540152 | 2023-09-23 03:04:07 | 6ed6d76a249d6df6bdc079c7ce2de1e1 |
| ARCH-2023 | GL0288L6 | 53 | ./closed/2023/BRG23B/BG-001270.cram | 19794748670 | 2023-09-23 07:44:18 | 5a1702f7ab7b504d495d6bad8303ae47 |
| ARCH-2023 | GL0288L6 | 54 | ./closed/2023/BRG23B/BG-001270.cram.crai | 1599075 | 2023-09-23 07:48:18 | ecb3e08d21cdc9dc73ebfb14b73b4a0c |
| ARCH-2023 | GL0288L6 | 55 | ./closed/2023/BRG23B/BG-001271.cram | 15566515820 | 2023-09-23 12:57:10 | 0d52977f672744cd265cd0a2087c80f2 |
| ARCH-2023 | GL0288L6 | 56 | ./closed/2023/BRG23B/BG-001271.cram.crai | 1663575 | 2023-09-23 13:05:10 | c7fa9e38bdff58618eae00f0fb0f7cd6 |
| ARCH-2023 | GL0288L6 | 57 | ./closed/2023/BRG23B/BG-001274.cram | 17100120370 | 2023-09-23 17:32:09 | 49e5f650b220643949848f19be798648 |
| ARCH-2023 | GL0288L6 | 58 | ./closed/2023/BRG23B/BG-001274.cram.crai | 1645792 | 2023-09-23 17:38:09 | 6765deac8548a5b9e06f0c196a724010 |
| ARCH-2023 | GL0288L6 | 59 | ./closed/2023/BRG23B/BG-001276.cram | 16164040975 | 2023-09-23 22:22:58 | d2af1d14849d1230ccce51f46e7c84a2 |

… (5,096 more rows in the original file)

## tape\_register.xlsx

[Open the file](inputs/tape_register.xlsx) · Excel workbook, 8 KB

**Sheet: Cartridges**

| Genomics Services Lab tape register. Kept by D. Grant. Updated 2026-07-20 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Barcode | Cartridge | Last written | Set now on tape | Vol | TB | Location | Last read test | Read MB/s | Remarks |
| GL0231L6 | Ultrium 6 | 2023-01-21 | ARCH-2022 | 1/1 | 1.934 | Vault (Boonville Ave) | 2025-02-11 | 146 | Datasets removed from finley Jan 2024 |
| GL0288L6 | Ultrium 6 | 2024-01-20 | ARCH-2023 | 1/1 | 1.713 | Vault (Boonville Ave) | 2025-02-11 | 148 | Second copy not made |
| GL0319L6 | Ultrium 6 | 2025-01-18 | ARCH-2024 | 1/1 | 2.445 | Vault (Boonville Ave) | 2025-02-12 | 148 | Second copy not made |
| GL0352L7 | Ultrium 7 | 2026-01-17 | ARCH-2025 | 1/1 | 0.898 | Vault (Boonville Ave) | 2026-01-19 | 242 |   |
| GL0401L7 | Ultrium 7 | 2026-06-06 | FULL-2026-06-06 | 1/2 | 5.95 | Vault (Boonville Ave) | 2026-06-08 | 242 |   |
| GL0402L7 | Ultrium 7 | 2026-06-06 | FULL-2026-06-06 | 2/2 | 5.722 | Vault (Boonville Ave) | 2026-06-08 | 243 |   |
| GL0403L7 | Ultrium 7 |   |   |   |   | Lab safe, rm 114 |   |   | Blank |
| GL0405L7 | Ultrium 7 | 2026-07-04 | FULL-2026-07-04 | 1/4 | 5.95 | Lab safe, rm 114 |   |   | Kept on site for the re-run |
| GL0406L7 | Ultrium 7 | 2026-07-04 | FULL-2026-07-04 | 2/4 | 5.95 | Lab safe, rm 114 |   |   | Kept on site for the re-run |
| GL0407L7 | Ultrium 7 | 2026-07-04 | FULL-2026-07-04 | 3/4 | 0 | Lab safe, rm 114 |   |   | Write error 7/4. Withdrawn |
| GL0408L7 | Ultrium 7 |   |   |   |   | Lab safe, rm 114 |   |   | Blank |
| GL0411L7 | Ultrium 7 | 2026-07-18 | INCR-2026-07-18 | 1/1 | 1.04 | Lab safe, rm 114 | 2026-07-20 | 243 | Incremental pool |
| GL0412L7 | Ultrium 7 | 2026-06-20 | INCR-2026-06-20 | 1/1 | 0.397 | Lab safe, rm 114 | 2026-06-22 | 242 | Incremental pool. Next up 7/25 |
| GL0413L7 | Ultrium 7 | 2026-06-27 | INCR-2026-06-27 | 1/1 | 1.075 | Lab safe, rm 114 | 2026-06-29 | 242 | Incremental pool |
| GL0501L8 | Ultrium 8 |   |   |   |   | Lab safe, rm 114 |   |   | Blank, came with the new drive |
| GL0502L8 | Ultrium 8 |   |   |   |   | Lab safe, rm 114 |   |   | Blank, came with the new drive |
| GL0503L8 | Ultrium 8 |   |   |   |   | Lab safe, rm 114 |   |   | Blank, came with the new drive |
| GL0504L8 | Ultrium 8 |   |   |   |   | Lab safe, rm 114 |   |   | Blank, came with the new drive |
| GL0505L8 | Ultrium 8 |   |   |   |   | Lab safe, rm 114 |   |   | Blank, came with the new drive |
| GL0506L8 | Ultrium 8 |   |   |   |   | Lab safe, rm 114 |   |   | Blank, came with the new drive |
| CLNU01CU | Cleaning |   |   |   |   | Lab safe, rm 114 |   |   | 11 of 50 uses |

**Sheet: Drives**

| Drive | Serial | Status | Where | Remarks |
|---|---|---|---|---|
| HPE StoreEver Ultrium 30750 (LTO-8, SAS, external) | CZ36140K7P | In service since 2026-07-11 | finley, external SAS port | CHG0048817 |
| HPE StoreEver Ultrium 15000 (LTO-7, SAS, external) | CZ33910F2R | Removed 2026-07-11, working | Equipment cage B, tagged surplus | Wrote everything in the register from 2024-02 to 2026-07. Cable and power supply in the box. Surplus pickup 2026-07-21 08:30, ticket SUR-3316 |
| HPE StoreEver Ultrium 6250 (LTO-6, SAS, external) | HU19487T0C | Disposed 2025-03-28 | - | Certificate on file |

**Sheet: Vault terms**

| Item | Terms |
|---|---|
| Vault | Ozark Records &amp; Media Vault, Boonville Ave. Account 20817 |
| Recall | Order in by 14:00 on a business day, cartridges at our dock by 10:00 on the second business day. No same-day or next-day service on our contract. |
| Order by | Darnell Grant, or anyone on the authorised list (D. Walker, J. Perez, T. Murphy) |
| Return | Regular Friday collection |
| Charge | \$48 per trip, up to 20 cartridges |

## thread\_folders\_empty\_on\_finley.eml

[Open the file](inputs/thread_folders_empty_on_finley.eml) · email, 6 KB

```
From: Darnell Grant <dgrant@sacriverproducers.coop>
To: Dana Walker <dwalker@sacriverproducers.coop>, Terry Murphy <tmurphy@sacriverproducers.coop>
Cc: Jordan Perez <jperez@sacriverproducers.coop>, Soo-ah Evans <sevans@sacriverproducers.coop>, Keoni Rahman <krahman@sacriverproducers.coop>, Sergio Guzman <sguzman@sacriverproducers.coop>, Rachel Taylor <rtaylor@sacriverproducers.coop>, Willie Simpson <wsimpson@sacriverproducers.coop>
Date: Mon, 20 Jul 2026 08:21:44 -0500
Subject: RE: RE: RE: folders empty on finley??

Dana, two things from my side.

Tapes: what's in the lab safe and what's at the vault is in the register, I updated it this morning. GL0411 from Saturday read back fine. If you want anything out of the vault I need the barcodes before 2 today to have them here Wednesday by 10. After 2 it's Thursday.

Surplus: the truck comes tomorrow 8:30 for cage B. That's the old tape drive, two monitors and the broken plate sealer. Nobody has to do anything, I'll let them in.

Darnell

Darnell Grant | Records and Assets | Sac River Producers Cooperative

-----Original Message-----
From: Willie Simpson <wsimpson@sacriverproducers.coop>
Sent: Monday, July 20, 2026 8:04 AM
To: Dana Walker; Terry Murphy
Cc: Jordan Perez; Soo-ah Evans; Keoni Rahman; Sergio Guzman; Rachel Taylor; Darnell Grant
Subject: RE: RE: folders empty on finley??

Morning. Just seen this and had a look, and closed/ is empty for me too, every year of it. That's bad timing. The breed association's royalty auditors are in our conference room Thursday at 9 and they go through the five projects with royalty agreements, starting with BLK24B. I'd like all five back by 5 on Wednesday so I can look them over the evening before. JER25C isn't part of it, that one can wait.

Willie

-----Original Message-----
From: Rachel Taylor <rtaylor@sacriverproducers.coop>
Sent: Monday, July 20, 2026 7:36 AM
To: Dana Walker; Terry Murphy
Cc: Jordan Perez; Soo-ah Evans; Keoni Rahman; Sergio Guzman
Subject: RE: RE: folders empty on finley??

Please don't forget food safety in all this. I need the raw reads for the June 9 MiSeq run (260609), all 24 isolates. Our outside sanitation consultant is re-comparing the Lebanon and Cabool swabs and wants reads, not assemblies, and I told them Thursday. The folder is there but when I open it there's nothing in it.

If some of it is gone I'd rather hear it from you now than find out Thursday.

Rachel

-----Original Message-----
From: Sergio Guzman <sguzman@sacriverproducers.coop>
Sent: Friday, July 17, 2026 5:12 PM
To: Terry Murphy; Dana Walker
Cc: Jordan Perez; Soo-ah Evans; Keoni Rahman
Subject: RE: folders empty on finley??

Checked my own stuff. The only thing I've removed lately is the trial demux folder from the June 29 run (18 files, Wednesday afternoon), and that can stay gone.

KVSU batch 1 is gone. Batch 2 is fine, I was in it an hour ago. That's the 12 extra animals, came Tuesday, pulled in with rsync -a same as the first lot. JE26H and the HO joint calls are still there too. So it isn't everything, it's patchy, which is what makes me think disk.

Sergio

-----Original Message-----
From: Terry Murphy <tmurphy@sacriverproducers.coop>
Sent: Friday, July 17, 2026 4:31 PM
To: Dana Walker; Soo-ah Evans
Cc: Jordan Perez; Keoni Rahman; Sergio Guzman
Subject: RE: folders empty on finley??

I've been through the hardware. Array is optimal, no failed or rebuilding disks, and xfs_repair -n came back clean when I had it unmounted for ten minutes this morning. Post checks on the 11th matched the manifest to the file. So I don't think it's the rebuild, but I can't tell you what it is.

The good news is we have gasconade. I ran md5 over the whole mirror today, finished 3:52, the file is in the share. I've switched off the mirror job in cron so nothing more goes across and that copy stays as it is. Worst case we copy it all back.

I'm in Kansas City Monday, back on site Tuesday at 7. I can get on remotely Monday if it's quick. Jordan has sudo on both boxes and is on the list for the vault.

Terry

-----Original Message-----
From: Keoni Rahman <krahman@sacriverproducers.coop>
Sent: Friday, July 17, 2026 2:20 PM
To: Dana Walker; Terry Murphy
Cc: Soo-ah Evans; Jordan Perez; Sergio Guzman
Subject: RE: folders empty on finley??

Same here for FASTQ. Most of the run folders are there with nothing inside. The ones with customers waiting are 260605, 260606 and 260610, all three have re-analysis open and I've promised them Friday the 24th end of day. The rest just needs to come back when it can.

We're loading the next NovaSeq run Tuesday at 2 as planned unless someone tells me not to. I'll send a storage report for the instruments Monday.

Keoni

-----Original Message-----
From: Dana Walker <dwalker@sacriverproducers.coop>
Sent: Friday, July 17, 2026 10:47 AM
To: Terry Murphy; Soo-ah Evans
Cc: Jordan Perez; Keoni Rahman; Sergio Guzman
Subject: RE: folders empty on finley??

Terry can you look at the array first please? The mirror emails have been quiet all week, so at least that's working.

Dana

-----Original Message-----
From: Soo-ah Evans <sevans@sacriverproducers.coop>
Sent: Friday, July 17, 2026 10:12 AM
To: Dana Walker
Subject: folders empty on finley??

Hi Dana, I went to stage the files for the Holstein evaluation and cram/HO26E is empty. The folder's there, no files. HO26F too.

Our slot on the university cluster opens Wednesday at 8 in the morning and the next one isn't until August 3, which is after the national evaluation closes on July 31, so this one can't slip. What I need in place by then: HO26E and HO26F CRAMs, the cattle reference, the KVSU batch 1 BAMs, and HO_joint_current. If one or two animals are missing I can drop them, I just need to know which by Tuesday night so I can fix the pedigree file.

Soo-ah
```
