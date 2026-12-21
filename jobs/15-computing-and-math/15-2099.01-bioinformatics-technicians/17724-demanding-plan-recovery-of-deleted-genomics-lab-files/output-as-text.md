# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## mirror\_nightly.sh

[Open the file](output/mirror_nightly.sh) · shell script, 5 KB

```
#!/bin/bash
# mirror_nightly.sh - pull /data from finley. gasconade root crontab, 01:30 nightly
# 2023-11-05 replaces mirror_push.sh on finley
# 2026-07-20  CORRECTED. DO NOT SWITCH BACK ON until every restored file is home on finley.
#   Old behaviour: files missing on finley were deleted here, 350 a night, every night, and
#   hitting the 350 limit (rsync code 25) was reported as "mirror OK" with no mail.
#   Now: more than MAX_DELETE missing files means nothing at all is deleted and a mail goes
#   out, every night until someone has looked. Smaller deletions are moved to /mirror/held
#   for 30 days, not erased.
#   Every change below is marked CHANGED.
#
# Normal use:               mirror_nightly.sh
# See what would be deleted: mirror_nightly.sh --dry-run
# After someone has checked a large, genuine clear-out, once, by hand:
#                           mirror_nightly.sh --allow-deletes 600

CONF=/etc/sysconfig/genlab
LOG=/var/log/genlab/mirror_nightly.log
ALERT=genomics-sys@sacriverproducers.coop   # CHANGED: works even if the settings file is lost
MAX_DELETE=350
MOUNT=/mirror                               # CHANGED: checked below
HELD=/mirror/held                           # CHANGED: deleted and replaced files are kept here
KEEP_HELD_DAYS=30
SSH="ssh -i /root/.ssh/mirror_ed25519"
host=$(hostname -s)

DRYRUN=0
while [ $# -gt 0 ]; do
    case "$1" in
        --dry-run)       DRYRUN=1 ;;
        --allow-deletes) MAX_DELETE="$2"; shift ;;
        *)               echo "unknown option $1" >&2; exit 2 ;;
    esac
    shift
done

say()   { echo "$(date '+%F %T') mirror_nightly: $1" >> "$LOG"; }
alert() { echo "$2" | mail -s "$1 on $host" "$ALERT" || logger -p user.err "$1: $2"; }
fail()  { say "$1"; alert "mirror FAILED" "$1 See $LOG"; echo "$1" >&2; exit 1; }

case "$MAX_DELETE" in ''|*[!0-9]*) fail "Delete limit '$MAX_DELETE' is not a number." ;; esac

# CHANGED: never run two copies at once. A catch-up copy can take longer than a day.
exec 9> /var/lock/mirror_nightly.lock
flock -n 9 || fail "The previous mirror run is still going. This run was skipped."

# CHANGED: settings and the mirror disk must really be there.
[ -r "$CONF" ] || fail "Settings file $CONF is missing or unreadable."
unset MIRROR_SRC MIRROR_DST
. "$CONF"
[ -n "$MIRROR_SRC" ] && [ -n "$MIRROR_DST" ] || fail "MIRROR_SRC or MIRROR_DST is not set in $CONF."
mountpoint -q "$MOUNT" || fail "$MOUNT is not mounted."
case "$MIRROR_DST" in "$MOUNT"/?*) ;; *) fail "MIRROR_DST=$MIRROR_DST is not below $MOUNT/." ;; esac

# CHANGED: practice run first, to count what would be deleted. Nothing is touched here.
plan=$(mktemp) || fail "Cannot make a temporary file."
trap 'rm -f "$plan"' EXIT
rsync -aHn --delete --out-format='%o|%n' -e "$SSH" "$MIRROR_SRC" "$MIRROR_DST" > "$plan" 2>>"$LOG"
rc=$?
[ $rc -eq 0 ] || fail "Could not compare with finley (rsync rc=$rc). Nothing copied or deleted."
ndel=$(grep -c '^del\.|' "$plan")
where=$(grep '^del\.|' "$plan" | cut -d'|' -f2- | cut -d/ -f1-2 | sort | uniq -c | sort -rn | head -30)

if [ "$DRYRUN" -eq 1 ]; then
    echo "$ndel deletions waiting, limit $MAX_DELETE"; echo "$where"; exit 0
fi

# CHANGED: anything deleted or replaced goes to a dated folder, not straight in the bin.
TODAY=$HELD/$(date +%F)
KEEP=(--backup --backup-dir="$TODAY")

if [ "$ndel" -gt "$MAX_DELETE" ]; then
    # CHANGED: over the limit. Copy new files, delete NOTHING, and tell people.
    rsync -aH "${KEEP[@]}" --log-file="$LOG" -e "$SSH" "$MIRROR_SRC" "$MIRROR_DST"
    rc=$?
    state=HELD
    msg="mirror DELETIONS HELD"
    body="$ndel files on the mirror are no longer on finley. The limit is $MAX_DELETE, so none were deleted.
New files were copied (rsync rc=$rc).

Find out why they have gone from finley BEFORE allowing this. By folder:
$where

If it is a genuine clear-out, run once by hand:  mirror_nightly.sh --allow-deletes $ndel"
else
    rsync -aH --delete --max-delete="$MAX_DELETE" "${KEEP[@]}" --log-file="$LOG" \
          -e "$SSH" "$MIRROR_SRC" "$MIRROR_DST"
    rc=$?
    # CHANGED: only 0 is OK. Code 25 (delete limit reached) is no longer treated as OK.
    if [ $rc -eq 0 ]; then
        state=OK;     msg="mirror OK"
    else
        state=FAILED; msg="mirror FAILED"
        body="rc=$rc, see $LOG"
    fi
fi
say "rc=$rc deletions_waiting=$ndel $msg"

if [ "$state" != OK ]; then
    alert "$msg" "$body"
elif [ "$(date +%u)" -eq 1 ]; then
    # CHANGED: one "still working" mail each Monday, so that silence means something is wrong.
    alert "mirror OK, weekly note" "Mirror is running. Last night: $ndel deletions, kept in $HELD for $KEEP_HELD_DAYS days."
fi

# CHANGED: empty held folders after 30 days. Only touches folders named as dates, only on a good night.
if [ "$state" = OK ] && [ -d "$HELD" ]; then
    cutoff=$(date -d "$KEEP_HELD_DAYS days ago" +%F)
    for d in "$HELD"/20[0-9][0-9]-[0-9][0-9]-[0-9][0-9]; do
        [ -d "$d" ] || continue
        if [[ "$(basename "$d")" < "$cutoff" ]]; then
            rm -rf -- "$d" && say "removed held folder $d"
        fi
    done
fi
[ "$state" = OK ]
```

## recovery\_memo.docx

[Open the file](output/recovery_memo.docx) · Word document, 39 KB

**Getting the files back on finley**

To: Dana Walker, for everyone on the thread From: Jordan Perez Monday, July 20, 2026

Nearly everything is coming back, most of it by Wednesday evening. The main loss is food safety: the reads for 20 of the 24 isolates in Rachel’s June 9 run. Nothing has been restored yet.

#### Needed today

**Dana: please forward this before 2 pm.** The first item can’t wait, and if Darnell is away you, Terry or I can place the order.

| **Who**     | **What**                                                                                                                                                                                                                                 | **By**   |
|-------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------|
| **Darnell** | Order five tapes from the vault: **GL0402L7, GL0288L6, GL0319L6, GL0352L7, GL0401L7**. One trip, \$48.                                                                                                                                   | **2 pm** |
| **Darnell** | Take the old tape drive, with its cable and power supply, **off tomorrow’s surplus pickup** and put it in Room 114. It is the only one we have that can read the tapes with Willie’s five projects.                                      | 5 pm     |
| **Keoni**   | Copy run folders 260605 and 260610 from the NovaSeq to finley (about 2 hours). They are the only way back to those two runs, and tomorrow’s 2 pm run would erase the first. **Please don’t start that run until I confirm both copies.** | 5 pm     |
| **Jordan**  | Switch off the jobs still deleting or about to overwrite files: the nightly mirror, the weekly clean-up and the tape jobs.                                                                                                               | 5 pm     |
| **Sergio**  | Ask KVSU to resend two files, KV1037.bam and KV1118.bam.                                                                                                                                                                                 | 5 pm     |
| **Rachel**  | Decide with Keoni whether to sequence 20 isolates again, and when (see below).                                                                                                                                                           | 5 pm     |

**Everyone:** finley will be off tomorrow from 7:00 to about 8:10 am. Until I say otherwise, please don’t delete, tidy or copy anything back yourselves.

#### What happened

The disks are fine. When finley was rebuilt on July 11, one small settings file was left behind. It tells the weekly clean-up which temporary folder to tidy. Without it, the clean-up tidied the main data folder instead and removed whatever it could that was dated more than three weeks back: 3,087 files on Sunday, July 12, and 223 more **yesterday**. That is why it looked patchy. It also means some things that were there on Friday have since gone: KVSU batch 2, JE26H and the Holstein joint calls.

We can’t just copy it all back from gasconade. It copies finley every night, deletions included, and has been removing up to 350 files a night while reporting “OK”. The job switched off on Friday was an old, unused one, so the real one has kept running. Of the 3,328 missing files, gasconade has 524 good ones left. Most of the rest are on tape.

#### What you get back, and when

| **Who**    | **What**                                                                                                                                                                                                                                                   | **When**     |
|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------|
| **Soo-ah** | **Everything on your list except two KVSU animals:** HO26E, HO26F, the cattle reference, HO_joint_current and 138 of the 140 KVSU batch 1 animals. Please take **KV1037 and KV1118** out of the pedigree file. I’ll email you on Tuesday night to confirm. | Tue 8 pm     |
|            | AN25B, AN26C, BS25A, CH26A, JE26H and the other joint calls. The Angus panel is Thursday, 9 am.                                                                                                                                                            | Tue 8 pm     |
| **Willie** | BLK24B at 1 pm, then RED24C and SIM24A at 4 pm, then BRG23B at 5 pm (tight, with about 20 minutes to spare).                                                                                                                                               | Wed, by 5 pm |
|            | **HER23A misses your 5 o’clock.** You’ll have it that evening, before the auditors come.                                                                                                                                                                   | Wed 7 pm     |
|            | JER25C.                                                                                                                                                                                                                                                    | Thu 10 am    |
| **Rachel** | Run 260609: all 24 assemblies, and the reads for **4 of the 24 isolates. The other 20 are lost, see below.** Also all of runs 260617 and 260624.                                                                                                           | Tue 10 am    |
|            | Your seven older runs, March 11 to June 2, complete.                                                                                                                                                                                                       | Thu 9 am     |
| **Keoni**  | Customer runs 260605 and 260610, remade from the sequencer’s own data.                                                                                                                                                                                     | Wed 5 pm     |
|            | Customer run 260606, remade from the AN26C alignments.                                                                                                                                                                                                     | Thu noon     |
|            | All other runs: 260618 and 260623 Tuesday, 260528 and the last of 260521 Thursday, the rest Wednesday.                                                                                                                                                     | Tue to Thu   |
| **Sergio** | KVSU batch 1 (less the two animals) and batch 2. Your trial demux stays gone.                                                                                                                                                                              | Tue 10 am    |

These times assume every tape reads cleanly. The one to watch is HO26E: its only copy is on two tapes that have never been tested. If either gives trouble on Tuesday, Soo-ah will hear from me that day.

#### What is not coming back

**Rachel: the reads for 20 of the 24 isolates in the June 9 run (260609), SRF26-0304 to SRF26-0323, are lost.** I’m sorry. The finley copy went on July 12, the gasconade copy last night, the June tape has been reused and the MiSeq has cleared the run. (Half of 0304 survives, which is no use by itself. The run’s sample sheet is lost too.) You won’t have them by Thursday, so please tell your consultant now. The four complete ones are SRF26-0300 to SRF26-0303. The isolates are in the freezer, box FS-118, so they can be sequenced again, but those will be new reads, not the originals. I’ll also try to recover the deleted files from gasconade on Tuesday and tell you by 5 pm. Please don’t count on it. These are quality records, so please treat this as the written notice of a record loss.

**Sergio and Soo-ah: KV1037.bam and KV1118.bam** are damaged on gasconade and were never on tape. KVSU has to resend them.

**Keoni: your three customer runs will be remade, not the original files.** For 260605 and 260610 we use the same software version as before. For 260606 the reads are the same but in a different order, and its sample sheet and run statistics file are lost. Please look all three over before you start Friday’s 3 pm run, because it erases the data 260610 came from.

#### So it doesn’t happen again

Terry puts in three corrected scripts on Thursday. The clean-up will stop if its settings are missing, and can only touch temporary space. The mirror will delete nothing, and email us, if too many files vanish at once. The tape job won’t overwrite a tape we still need, and will tell us when it fails. A fresh full backup starts Friday. The file-by-file list and timetable are in recovery_plan.xlsx.

## recovery\_plan.xlsx

[Open the file](output/recovery_plan.xlsx) · Excel workbook, 367 KB

**Sheet: Summary**

| finley recovery plan: what is missing and where it comes from |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| File lists compared: finley 20 July 07:42 against the 10 July manifest, the tape catalog, and gasconade as it stands after last night's run. |   |   |   |   |   |   |   |   |   |   |   |
| Outcome | Files | TB | What it means |   |   |   |   |   |   |   |   |
| Original | 3114 | 21.6983 | Comes back exactly as it was (md5 checked) |   |   |   |   |   |   |   |   |
| Remade | 152 | 1.0221 | Remade from other data, labelled as regenerated (SOP 4.4) |   |   |   |   |   |   |   |   |
| Lost | 44 | 0.052 | No good copy left. See "Not coming back" |   |   |   |   |   |   |   |   |
| Not wanted | 18 | 0.1262 | Sergio's trial demux, removed on purpose |   |   |   |   |   |   |   |   |
| Missing in all | 3328 | 22.8986 |   |   |   |   |   |   |   |   |   |
| Folder under /data | Owner | Missing files | TB | Original | Remade | Lost | Not wanted | Step | Where from | Last file ready by | Note |
| (top level) | Pipeline account | 4 | 0 | 4 | 0 | 0 | 0 | T2 | GL0405L7 | 2026-07-21 20:00 |   |
| closed/2023/BRG23B | Willie Simpson | 92 | 0.761 | 92 | 0 | 0 | 0 | T5 | GL0288L6 | 2026-07-22 17:00 | Wed 17:00 is tight: about 20 minutes to spare |
| closed/2023/HER23A | Willie Simpson | 112 | 0.9518 | 112 | 0 | 0 | 0 | T5 | GL0288L6 | 2026-07-22 19:00 | Misses Willie's Wed 17:00 by up to 2 hours |
| closed/2024/BLK24B | Willie Simpson | 128 | 1.0956 | 128 | 0 | 0 | 0 | T4 | GL0319L6 | 2026-07-22 13:00 | Auditors start with this one, Thu 09:00 |
| closed/2024/RED24C | Willie Simpson | 76 | 0.6384 | 76 | 0 | 0 | 0 | T4 | GL0319L6 | 2026-07-22 16:00 |   |
| closed/2024/SIM24A | Willie Simpson | 84 | 0.7113 | 84 | 0 | 0 | 0 | T4 | GL0319L6 | 2026-07-22 16:00 |   |
| closed/2025/JER25C | Willie Simpson | 104 | 0.8977 | 104 | 0 | 0 | 0 | T7 | GL0352L7 | 2026-07-23 10:00 | Not part of the audit |
| cram/AN25B | Soo-ah Evans | 162 | 1.4378 | 162 | 0 | 0 | 0 | T2 | GL0405L7 | 2026-07-21 20:00 |   |
| cram/AN26C | Soo-ah Evans | 50 | 0.1698 | 50 | 0 | 0 | 0 | T2 | GL0405L7 | 2026-07-21 20:00 | One copy left, on GL0405L7. Run 260606 is remade from it |
| cram/BS25A | Soo-ah Evans | 82 | 0.7197 | 82 | 0 | 0 | 0 | T2 | GL0405L7 | 2026-07-21 20:00 |   |
| cram/CH26A | Soo-ah Evans | 154 | 1.3596 | 154 | 0 | 0 | 0 | T2 | GL0405L7 | 2026-07-21 20:00 |   |
| cram/HO26E | Soo-ah Evans | 242 | 2.1844 | 242 | 0 | 0 | 0 | T2 | GL0405L7, GL0406L7 | 2026-07-21 20:00 | Needed Wed 08:00. One copy left, on GL0405L7 and GL0406L7 |
| cram/HO26F | Soo-ah Evans | 194 | 1.7546 | 194 | 0 | 0 | 0 | T2 | GL0406L7 | 2026-07-21 20:00 | Needed Wed 08:00 |
| cram/JE26H | Soo-ah Evans | 42 | 0.3537 | 42 | 0 | 0 | 0 | T1 | GL0413L7 | 2026-07-21 11:00 | Went on Sunday 19 July, after the thread |
| fastq/260324\_A01288\_0198\_AH7WKJDRX5 | Keoni Rahman | 50 | 0.4002 | 50 | 0 | 0 | 0 | T2 | GL0406L7 | 2026-07-22 09:00 | 120-day limit falls about 24 July. Keoni to say if it should be kept |
| fastq/260402\_VH00902\_0097\_AAG2LV7M5 | Keoni Rahman | 30 | 0.2129 | 30 | 0 | 0 | 0 | T2 | GL0406L7 | 2026-07-22 09:00 |   |
| fastq/260409\_A01288\_0201\_BH7WMCDRX5 | Keoni Rahman | 54 | 0.4365 | 54 | 0 | 0 | 0 | T2 | GL0406L7 | 2026-07-22 09:00 |   |
| fastq/260416\_VH00902\_0101\_AAG2M4KM5 | Keoni Rahman | 30 | 0.2279 | 30 | 0 | 0 | 0 | T2 | GL0406L7 | 2026-07-22 09:00 |   |
| fastq/260423\_A01288\_0204\_AHC3N2DRX5 | Keoni Rahman | 54 | 0.4254 | 54 | 0 | 0 | 0 | T2 | GL0406L7 | 2026-07-22 09:00 |   |
| fastq/260430\_A01288\_0205\_BHC3NFDRX5 | Keoni Rahman | 50 | 0.3977 | 50 | 0 | 0 | 0 | T2 | GL0406L7 | 2026-07-22 09:00 |   |
| fastq/260507\_VH00902\_0106\_AAGC7TTM5 | Keoni Rahman | 30 | 0.2182 | 30 | 0 | 0 | 0 | T2 | GL0406L7 | 2026-07-22 09:00 |   |
| fastq/260514\_A01288\_0208\_AHC5YGDRX5 | Keoni Rahman | 54 | 0.42 | 54 | 0 | 0 | 0 | T2 | GL0406L7 | 2026-07-22 09:00 |   |
| fastq/260521\_A01288\_0210\_BHC5YKDRX5 | Keoni Rahman | 50 | 0.4065 | 50 | 0 | 0 | 0 | T2, T6 | GL0406L7, GL0402L7 | 2026-07-23 09:00 | 45 files from GL0406L7, last 5 from GL0402L7 (July full was cut off here) |
| fastq/260528\_VH00902\_0111\_AAGC8F3M5 | Keoni Rahman | 30 | 0.2151 | 30 | 0 | 0 | 0 | T6 | GL0402L7 | 2026-07-23 09:00 |   |
| fastq/260605\_A01288\_0212\_AHF2LNDRX5 | Keoni Rahman | 54 | 0.4139 | 0 | 54 | 0 | 0 | R1 | Sequencer run folder (NovaSeq D:) | 2026-07-22 17:00 | Promised Fri 24 July. Remade from the NovaSeq run folder |
| fastq/260606\_VH00902\_0114\_AAGF31WM5 | Keoni Rahman | 50 | 0.2174 | 0 | 48 | 2 | 0 | R2 | cram/AN26C (from step T2) | 2026-07-23 12:00 | Promised Fri 24 July. Remade from cram/AN26C. Sample sheet and stats file lost |
| fastq/260610\_A01288\_0213\_BHF2MTDRX5 | Keoni Rahman | 50 | 0.3908 | 0 | 50 | 0 | 0 | R1 | Sequencer run folder (NovaSeq D:) | 2026-07-22 17:00 | Promised Fri 24 July. Remade from the NovaSeq run folder |
| fastq/260616\_A01288\_0215\_AHF6C7DRX5 | Keoni Rahman | 50 | 0.3882 | 50 | 0 | 0 | 0 | T3 | GL0412L7 | 2026-07-22 09:00 |   |
| fastq/260618\_VH00902\_0118\_AAGF9KHM5 | Keoni Rahman | 30 | 0.2103 | 30 | 0 | 0 | 0 | T1 | GL0413L7 | 2026-07-21 11:00 |   |
| fastq/260623\_A01288\_0216\_BHF6CDDRX5 | Keoni Rahman | 50 | 0.4024 | 50 | 0 | 0 | 0 | T1 | GL0413L7 | 2026-07-21 11:00 |   |
| fastq/260629\_VH00902\_0121\_AAGF9PLM5\_dmxtest | Keoni Rahman | 18 | 0.1262 | 0 | 0 | 0 | 18 | - | - | - |   |
| foodsafety/260311\_M04211\_0371\_000000000-LM4KD | Rachel Taylor | 74 | 0.0072 | 74 | 0 | 0 | 0 | T6 | GL0402L7 | 2026-07-23 09:00 |   |
| foodsafety/260325\_M04211\_0374\_000000000-LM4KT | Rachel Taylor | 74 | 0.0069 | 74 | 0 | 0 | 0 | T6 | GL0402L7 | 2026-07-23 09:00 |   |
| foodsafety/260408\_M04211\_0376\_000000000-LM7CR | Rachel Taylor | 68 | 0.0067 | 68 | 0 | 0 | 0 | T6 | GL0402L7 | 2026-07-23 09:00 |   |
| foodsafety/260422\_M04211\_0379\_000000000-LM7F2 | Rachel Taylor | 74 | 0.0072 | 74 | 0 | 0 | 0 | T6 | GL0402L7 | 2026-07-23 09:00 |   |
| foodsafety/260506\_M04211\_0381\_000000000-LN2BG | Rachel Taylor | 74 | 0.0073 | 74 | 0 | 0 | 0 | T6 | GL0402L7 | 2026-07-23 09:00 |   |
| foodsafety/260520\_M04211\_0384\_000000000-LN2DV | Rachel Taylor | 74 | 0.0071 | 74 | 0 | 0 | 0 | T6 | GL0402L7 | 2026-07-23 09:00 |   |
| foodsafety/260602\_M04211\_0386\_000000000-LN7WK | Rachel Taylor | 62 | 0.0059 | 62 | 0 | 0 | 0 | T6 | GL0402L7 | 2026-07-23 09:00 |   |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | Rachel Taylor | 74 | 0.0072 | 34 | 0 | 40 | 0 | M1 | Mirror (gasconade) | 2026-07-21 10:00 | Both read files for 4 of 24 isolates, and all 24 assemblies. Reads for 20 isolates lost |
| foodsafety/260617\_M04211\_0389\_000000000-LN9PH | Rachel Taylor | 74 | 0.0068 | 74 | 0 | 0 | 0 | M1 | Mirror (gasconade) | 2026-07-21 10:00 |   |
| foodsafety/260624\_M04211\_0391\_000000000-LN9R4 | Rachel Taylor | 74 | 0.0073 | 74 | 0 | 0 | 0 | M1 | Mirror (gasconade) | 2026-07-21 10:00 |   |
| partner/KVSU\_batch1 | Sergio Guzman | 281 | 3.6146 | 279 | 0 | 2 | 0 | M3 | Mirror (gasconade) | 2026-07-21 10:00 | Needed Wed 08:00. KV1037.bam and KV1118.bam damaged on the mirror, ask KVSU |
| partner/KVSU\_batch2 | Sergio Guzman | 25 | 0.3097 | 25 | 0 | 0 | 0 | M4 | Mirror (gasconade) | 2026-07-21 10:00 | Went on Sunday 19 July, after the thread. Not in the 10 July manifest |
| refs | Sergio Guzman | 18 | 0.0153 | 18 | 0 | 0 | 0 | M2 | Mirror (gasconade) | 2026-07-21 10:00 | Needed Wed 08:00. The rebuilt (8 June) version |
| vcf/joint | Soo-ah Evans | 18 | 0.2971 | 18 | 0 | 0 | 0 | M2, T1 | Mirror (gasconade), GL0413L7 | 2026-07-21 11:00 | HO\_joint\_current needed Wed 08:00. Mirror copy is damaged, so it comes from tape GL0413L7 |
| vcf/panels | Soo-ah Evans | 4 | 0.0475 | 4 | 0 | 0 | 0 | M2, T6 | Mirror (gasconade), GL0402L7 | 2026-07-23 09:00 | AN\_imputed\_panel\_v7 is damaged on the mirror, comes from tape GL0402L7 |
| Total |   | 3328 | 22.8986 | 3114 | 152 | 44 | 18 |   |   |   |   |
| Not missing: /data/arrays (114 files). The clean-up account cannot delete there. Files dated after about 26 June also survived. |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Timetable**

| Who does what and when, Monday 20 to Friday 24 July |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Room 114 is open 07:00 to 19:00. Tape times are worked out on the "Tape reads" sheet. Red rows have a hard deadline. |   |   |   |   |   |   |
| Day | From | To | Who | What | Done when | If it slips |
| Mon 20 | now | 14:00 | Darnell | Order from the vault: GL0402L7, GL0288L6, GL0319L6, GL0352L7, and GL0401L7 as a spare. One trip, \$48. Jordan, Terry or Dana can also place it. | Vault confirms delivery Wed by 10:00 | After 14:00 they come Thursday, and Willie has nothing before the auditors start |
| Mon 20 | now | 17:00 | Jordan | gasconade: switch off mirror\_nightly.sh in root's crontab and set /mirror read-only. The job switched off on Friday was an old one on finley; this one is still running. | crontab -l shows the line commented out | At 01:30 tonight it deletes another 350 of the 528 missing files it still holds. Next in line are the last 34 from run 260609, then the KVSU animals |
| Mon 20 | now | 17:00 | Jordan | finley: switch off scratch\_clean.sh (genpipe) and weekly\_tape.sh (root), and cancel the booked tape job with atrm 7. | atq is empty, both lines commented out | Fri 22:00 the booked job overwrites GL0405L7 and GL0406L7, the only copy of HO26E. Sat 05:00 the weekly job goes to GL0412L7. Sun 03:15 the clean-up removes 164 more files, and any restored ones |
| Mon 20 | now | 17:00 | Darnell | Take the old LTO-7 drive (serial CZ33910F2R), its cable and power supply out of cage B and the surplus list (SUR-3316). Put it in Room 114. | Drive is in Room 114 | If it goes on the truck at 08:30 Tuesday, nothing can read the LTO-6 tapes: five closed projects |
| Mon 20 | 15:00 | 17:05 | Keoni | Copy run folders 260605 (418 GB) and 260610 (396 GB) from the NovaSeq to /data/restore/bcl on finley. Compare file counts and sizes. | Jordan confirms both copies are complete | Second chance Tue 08:15 to 10:20. The Tuesday 14:00 run deletes 260605, Friday's deletes 260610 |
| Mon 20 | 15:00 | 01:30 | Jordan | Steps M1 to M4: copy 524 files (4.13 TB) from the mirror to /data/restore. Food safety first. | rsync ends with code 0 | Must finish before finley goes down Tue 07:00. rsync can be started again and carries on |
| Mon 20 | today | 17:00 | Sergio | Ask the KVSU genomics data desk (agreement KV-2026-04) to resend KV1037.bam and KV1118.bam. | Request sent | Soo-ah goes ahead with 138 of 140 animals |
| Mon 20 | today | 17:00 | Darnell | Slide the write-protect tab on every cartridge before it is loaded. Put GL0411L7 aside, out of the pool, and do not write to it again (see "Not coming back"). | Tabs set, GL0411L7 labelled HOLD |   |
| Mon 20 | today | 17:00 | Rachel, Keoni | Decide on re-sequencing the 20 isolates from run 260609, and agree a date. | Date agreed | Every day of delay moves the new reads by a day |
| Tue 21 | 07:00 | 08:10 | Terry | Check Keoni's and Jordan's copies have finished. Shut finley down, take the new drive off, fit the old one, start up. Everyone is off finley for this. | Old drive listed by lsscsi, /data mounted | If the old drive does not work, refit the new one (70 minutes) and go on with LTO-7 tapes. HO26E and HO26F are still in time |
| Tue 21 | 08:15 | 09:29 | Terry | Step T1: GL0413L7, all of it. HO\_joint\_current, JE26H, runs 260618 and 260623. | 123 files in /data/restore |   |
| Tue 21 | 08:15 | 10:00 | Jordan | Check md5 for M1 to M4 and move to their home folders (83 minutes). Tell Rachel what is back. | All match |   |
| Tue 21 | 08:30 |   | Darnell | Surplus truck. Monitors and plate sealer only. The tape drive stays. |   |   |
| Tue 21 | 08:30 | Wed 17:00 | Sergio | Step R1: remake FASTQ for 260605, then 260610, with bcl-convert 4.2.7 (not 4.3.13) and the sample sheet in each run folder. Time is an estimate. | 54 and 50 files, md5 compared with the manifest | Two days spare before Keoni's Friday promise |
| Tue 21 | 09:40 | 16:31 | Terry | Step T2, first cartridge: GL0405L7, all of it. AN25B, AN26C, BS25A, CH26A, most of HO26E. | tar asks for the next volume | Latest start for both cartridges before the room closes: about 12:00 |
| Tue 21 | 10:00 | 16:00 | Jordan | Long shot for Rachel: try to undelete the 40 lost files on gasconade. They were deleted at 01:30 on Monday and nothing has been written there since. Write what comes out to another disk. md5 proves a good one. | Rachel told by 17:00 either way | No promise. Does not hold anything else up |
| Tue 21 | before | 14:00 | Keoni, Jordan | NovaSeq can be loaded only once Jordan has confirmed both run folder copies. | Jordan says go | Hold the run |
| Tue 21 | 16:40 | 23:29 | Terry | Step T2, second cartridge: GL0406L7. HO26F is complete at about 18:41. The rest runs overnight, unattended. | Read ends after seq 1529 | Must be loaded before 19:00 |
| Tue 21 | 16:35 | 20:00 | Jordan | Check HO26E, HO26F and HO\_joint\_current, move them home, email Soo-ah the final list. | Email sent by 20:30 | 12 hours spare. Overnight reads carry on meanwhile |
| Tue 21 | evening |   | Soo-ah | Take KV1037 and KV1118 out of the pedigree file, unless Sergio has had them resent. |   |   |
| Wed 22 | 07:00 | 07:35 | Terry | Take out GL0406L7. Step T3: GL0412L7, stop after seq 53. Run 260616. | 50 files |   |
| Wed 22 | 07:00 | 09:00 | Jordan | Check and move the overnight FASTQ (nine run folders) and 260616. | All match |   |
| Wed 22 | 08:00 |   | Soo-ah | University cluster slot opens. Everything on her list is in place except the two KVSU animals. |   |   |
| Wed 22 | 10:00 | 10:15 | Darnell | Vault cartridges from the dock to Room 114. | Five cartridges in hand | Up to 35 minutes late still lets GL0402L7 load before 19:00 |
| Wed 22 | 10:15 | 14:50 | Terry | Step T4: GL0319L6. BLK24B is off at about 12:18, RED24C 13:30, SIM24A 14:50. | 288 files |   |
| Wed 22 | 12:20 | 15:10 | Jordan | Check each project as it comes off and move it home. BLK24B first. | Willie told: BLK24B 13:00, other two 16:00 |   |
| Wed 22 | 15:00 | 18:13 | Terry | Step T5: GL0288L6. BRG23B is off at about 16:26, HER23A 18:13. | 204 files |   |
| Wed 22 | 16:30 | 19:00 | Jordan | Check BRG23B (by 17:00) and HER23A (by 19:00). | Willie told: all five are back | HER23A is the one that misses 17:00 |
| Wed 22 | 18:25 | 00:57 | Terry | Step T6: GL0402L7, loaded before the room closes, runs overnight. Seven older food safety runs, 260528, the end of 260521, AN panel. | Read ends after seq 1953 | If not loaded by 19:00, load Thu 07:00 and it is done by 13:35 |
| Wed 22 | by | 17:00 | Keoni, Sergio | Look over the remade 260605 and 260610. Start step R2: FASTQ for 260606 from cram/AN26C and the rebuilt reference. | Read counts agree with the CRAMs |   |
| Thu 23 | 07:00 | 08:15 | Terry | Take out GL0402L7. Step T7: GL0352L7, JER25C. | 104 files |   |
| Thu 23 | 07:00 | 10:00 | Jordan | Check and move T6 and T7. | All match |   |
| Thu 23 | 09:00 |   | Willie | Auditors. Nobody restarts finley today. |   |   |
| Thu 23 | 12:00 |   | Sergio | Remade 260606 ready for Keoni. | 24 pairs of files | One day spare |
| Thu 23 | 13:00 | 15:00 | Jordan | Full count: list /data again and compare with the "Files" sheet. Mark 260605, 260606 and 260610 as regenerated in the dataset register. | 3,266 files back, 44 lost, 18 not wanted |   |
| Thu 23 | 13:00 | 16:00 | Terry | Put in the three corrected scripts and copy /etc/sysconfig/genlab from gasconade to finley (see "Commands"). Run the --dry-run checks. Check gasconade's disk: four files changed on it without anyone writing to them. | Dry runs look right | Leave all three jobs off until this is done |
| Fri 24 | 07:00 | 08:10 | Terry | Shut finley down and refit the new LTO-8 drive. Agree the time with Soo-ah and Keoni first. | Drive answers, /data mounted |   |
| Fri 24 | 08:30 | 19:57 | Terry, Darnell | Full backup to new cartridges GL0501L8 and GL0502L8 (about 20 TB). The second goes in on Saturday if Darnell can open up, otherwise Monday 07:00. | First cartridge full | Keep every LTO-7 cartridge until this has finished and read back |
| Fri 24 | 09:30 | Sun | Jordan | Mirror: move the four damaged copies aside, set /mirror writable, --dry-run (expect 0 deletions), then run by hand. About 18.5 TB, 47 hours. | Dry run shows 0 waiting | Do not start before Thursday's count is agreed |
| Fri 24 | before | 15:00 | Keoni | Confirm the remade 260605, 260606 and 260610 are good before loading the next NovaSeq run. | Keoni says go | That run deletes the 260610 run folder |
| Fri 24 | by | 17:00 | Jordan | Turn scratch\_clean.sh back on. Leave weekly\_tape.sh off until the full has finished, and the nightly mirror line off until the catch-up copy has finished (Sunday). Vault tapes go back on the Friday collection. | Crontabs checked by a second person | If in doubt leave scratch\_clean.sh off. Scratch has 5.9 TB free |

**Sheet: Tape reads**

| Tape reads, in loading order |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| All on the old LTO-7 drive, which reads both LTO-7 and LTO-6. The new LTO-8 drive cannot read LTO-6. One swap on Tuesday covers the week. |   |   |   |   |   |   |   |   |   |   |   |
| Step | Cartridge | Where it is now | Files to pull | TB to read through | MB/s | Hours | Start | Off the tape at | Last file needed (seq) | What comes off | Remark |
| T1 | GL0413L7 | Lab safe | 123 | 1.075 | 242 | 1.2339 | 2026-07-21 08:15 | 2026-07-21 09:29 | 203 | JE26H, 260618, 260623, HO\_joint\_current | Read back fine on 29 June, so a fair test of the drive |
| T2 | GL0405L7 | Lab safe | 691 | 5.9667 | 242 | 6.8488 | 2026-07-21 09:40 | 2026-07-21 16:30 | 805 | AN25B, AN26C, BS25A, CH26A, HO26E, pipeline account settings | Never read-tested. Speed taken from the other LTO-7 tapes. HO-014541.cram runs over onto GL0406L7 |
| T2 | GL0406L7 | Lab safe | 594 | 5.9269 | 242 | 6.8031 | 2026-07-21 16:40 | 2026-07-21 23:28 | 1529 | End of HO26E, HO26F, FASTQ 260324 to 260514 and 45 files of 260521 | Never read-tested. Seq 1530 is cut off, do not use it. HO26G and 260305 are also on here and are not wanted |
| T3 | GL0412L7 | Lab safe | 50 | 0.3906 | 242 | 0.4484 | 2026-07-22 07:05 | 2026-07-22 07:31 | 53 | 260616 | Stop after seq 53 |
| T4 | GL0319L6 | Vault | 288 | 2.4453 | 148 | 4.5894 | 2026-07-22 10:15 | 2026-07-22 14:50 | 288 | BLK24B, RED24C, SIM24A | Only copy |
| T5 | GL0288L6 | Vault | 204 | 1.7128 | 148 | 3.2147 | 2026-07-22 15:00 | 2026-07-22 18:12 | 204 | BRG23B, HER23A | Only copy |
| T6 | GL0402L7 | Vault | 536 | 5.6924 | 242 | 6.534 | 2026-07-22 18:25 | 2026-07-23 00:57 | 1953 | 260521 (5 files), 260528, food safety 260311 to 260602, AN\_imputed\_panel\_v7 | Second cartridge of the June full. tar complains about the first file on it and carries on. Ignore refs and joint calls here, they are old versions |
| T7 | GL0352L7 | Vault | 104 | 0.8977 | 242 | 1.0304 | 2026-07-23 07:10 | 2026-07-23 08:11 | 104 | JER25C |   |
| spare | GL0401L7 | Vault | 0 |   | 242 |   |   |   |   | Nothing planned | Only if GL0405L7 or GL0406L7 will not read: has AN25B, BS25A, CH26A and the start of HO26F. Its HO26E is the old February version |
| Never write to these tapes this week. Write-protect tabs on. |   |   |   |   |   |   |   |   |   |   |   |
| Do not use GL0411L7 for 260605, 260606, 260609, 260610, AN26C or HO26E. The catalog still lists them there, but that tape was overwritten on 18 July. |   |   |   |   |   |   |   |   |   |   |   |
| Times allow 10 minutes or so to change a cartridge. Checking is 20 minutes per TB (SOP 4.2). |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Files**

| Step | Folder | File | Bytes | File date (keep) | Owner (keep) | Outcome | Get it from | Cartridge or place | Path for pull list | Order on tape | Ready by | md5 to match | Second source | Note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | Demultiplex\_Stats.csv | 2411 | 2026-06-11 12:00 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/Demultiplex\_Stats.csv |   | 2026-07-21 10:00 | f8e815639753aa8c3e7f183ac9e7ece8 | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0300\_S1\_R1\_001.fastq.gz | 157007703 | 2026-06-11 10:01 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/SRF26-0300\_S1\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | aa2bd650540139cfd172336457565bd1 | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0300\_S1\_R2\_001.fastq.gz | 164325695 | 2026-06-11 10:02 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/SRF26-0300\_S1\_R2\_001.fastq.gz |   | 2026-07-21 10:00 | 8c664318d888d753db3a94ebe21caf7a | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0301\_S2\_R1\_001.fastq.gz | 172404049 | 2026-06-11 10:04 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/SRF26-0301\_S2\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | c7e9e02a6626f8813e18c83d52cd83b1 | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0301\_S2\_R2\_001.fastq.gz | 175976896 | 2026-06-11 10:05 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/SRF26-0301\_S2\_R2\_001.fastq.gz |   | 2026-07-21 10:00 | bb3fc162d835e395a33cc00901c8acdf | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0302\_S3\_R1\_001.fastq.gz | 148604507 | 2026-06-11 10:07 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/SRF26-0302\_S3\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | bc03e9f9f7fcb40bf670908f53e8b9bc | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0302\_S3\_R2\_001.fastq.gz | 153266710 | 2026-06-11 10:08 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/SRF26-0302\_S3\_R2\_001.fastq.gz |   | 2026-07-21 10:00 | 91562d8abcfcbf5842f1a8e1662411dc | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0303\_S4\_R1\_001.fastq.gz | 157564672 | 2026-06-11 10:10 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/SRF26-0303\_S4\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | 364dbd05857a1f9af942fdccefaf752c | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0303\_S4\_R2\_001.fastq.gz | 162746687 | 2026-06-11 10:11 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/SRF26-0303\_S4\_R2\_001.fastq.gz |   | 2026-07-21 10:00 | 983ec0c9493016f5bdad18f93394eaca | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0304\_S5\_R1\_001.fastq.gz | 145944572 | 2026-06-11 10:13 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/SRF26-0304\_S5\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | cd4627c262447f45965104242fe9c922 | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0300.contigs.fasta | 2969649 | 2026-06-11 17:14 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0300.contigs.fasta |   | 2026-07-21 10:00 | 6a1974e9e2a594061112a5a90d41bedf | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0301.contigs.fasta | 2946528 | 2026-06-11 16:06 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0301.contigs.fasta |   | 2026-07-21 10:00 | 29373e0ebf196f6c578346c13513bfd9 | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0302.contigs.fasta | 3098200 | 2026-06-11 16:50 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0302.contigs.fasta |   | 2026-07-21 10:00 | 64f3579e48e00edaeea77aa1c4bf35ca | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0303.contigs.fasta | 2895429 | 2026-06-11 16:52 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0303.contigs.fasta |   | 2026-07-21 10:00 | db4ff22ffb1024d1706f8e249d85ada1 | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0304.contigs.fasta | 3006712 | 2026-06-11 16:16 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0304.contigs.fasta |   | 2026-07-21 10:00 | ccbffebf289b8145758c80ced7879a07 | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0305.contigs.fasta | 3084528 | 2026-06-11 16:44 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0305.contigs.fasta |   | 2026-07-21 10:00 | fce33fbc6dd9ebd5f679a09f229798bc | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0306.contigs.fasta | 2915708 | 2026-06-11 16:43 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0306.contigs.fasta |   | 2026-07-21 10:00 | 4258dc6f51fea6e4eb9d3c791c9be3fb | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0307.contigs.fasta | 2944862 | 2026-06-11 17:04 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0307.contigs.fasta |   | 2026-07-21 10:00 | 178f30c29325f4550a208be1e4dd5f83 | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0308.contigs.fasta | 2930218 | 2026-06-11 17:18 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0308.contigs.fasta |   | 2026-07-21 10:00 | 30ebd1f4ece7f35473f8a8bceabd1ded | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0309.contigs.fasta | 2889463 | 2026-06-11 16:36 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0309.contigs.fasta |   | 2026-07-21 10:00 | 1b626f9399299530588ee8d44095c642 | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0310.contigs.fasta | 2977806 | 2026-06-11 16:47 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0310.contigs.fasta |   | 2026-07-21 10:00 | 7737136ead339f8aa950e2bea24fadca | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0311.contigs.fasta | 2922322 | 2026-06-11 17:07 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0311.contigs.fasta |   | 2026-07-21 10:00 | ddeafce44920715436415932113cc872 | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0312.contigs.fasta | 2932741 | 2026-06-11 17:09 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0312.contigs.fasta |   | 2026-07-21 10:00 | 29d80b632c54134d67bb23b3959dd985 | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0313.contigs.fasta | 2948768 | 2026-06-11 16:07 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0313.contigs.fasta |   | 2026-07-21 10:00 | 0e165598fa8c16512440381a354c9254 | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0314.contigs.fasta | 2961948 | 2026-06-11 17:11 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0314.contigs.fasta |   | 2026-07-21 10:00 | b5194321d204a7703609d2d16c5fecfb | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0315.contigs.fasta | 2889568 | 2026-06-11 16:21 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0315.contigs.fasta |   | 2026-07-21 10:00 | 9042c75185c0a933ac0385093f1feecc | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0316.contigs.fasta | 2967390 | 2026-06-11 17:18 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0316.contigs.fasta |   | 2026-07-21 10:00 | ac019cb3a389cc86eb80c423d788eb6b | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0317.contigs.fasta | 2973968 | 2026-06-11 16:59 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0317.contigs.fasta |   | 2026-07-21 10:00 | 2076469259df8ca782d4bbc0f076ed3a | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0318.contigs.fasta | 3094231 | 2026-06-11 17:11 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0318.contigs.fasta |   | 2026-07-21 10:00 | 6dd24c580cd3398eeb1f71f21b4efadc | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0319.contigs.fasta | 2884371 | 2026-06-11 16:27 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0319.contigs.fasta |   | 2026-07-21 10:00 | fe9de2b548c8cffe1026a1f02eecb8ae | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0320.contigs.fasta | 3059271 | 2026-06-11 17:16 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0320.contigs.fasta |   | 2026-07-21 10:00 | 9a0e00e48033bc4b77873be59a2b5b70 | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0321.contigs.fasta | 3053157 | 2026-06-11 17:04 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0321.contigs.fasta |   | 2026-07-21 10:00 | 51b0c60acd3bccf29e85576a83f3936b | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0322.contigs.fasta | 2918708 | 2026-06-11 16:01 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0322.contigs.fasta |   | 2026-07-21 10:00 | e36a622d2d8f96ae1d849f1cbf8e25b8 | None |   |
| M1 | foodsafety/260609\_M04211\_0388\_000000000-LN7XB | assemblies/SRF26-0323.contigs.fasta | 3104238 | 2026-06-11 17:29 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260609\_M04211\_0388\_000000000-LN7XB/assemblies/SRF26-0323.contigs.fasta |   | 2026-07-21 10:00 | f4d1688f8608a429355264bacc3fa9e3 | None |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | Demultiplex\_Stats.csv | 3339 | 2026-06-19 11:00 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/Demultiplex\_Stats.csv |   | 2026-07-21 10:00 | b575f2707313235a81fbae055a2424e3 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0329\_S1\_R1\_001.fastq.gz | 136838811 | 2026-06-19 09:01 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0329\_S1\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | b57893fc64e5304c0237f5c154437cf4 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0329\_S1\_R2\_001.fastq.gz | 145050653 | 2026-06-19 09:02 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0329\_S1\_R2\_001.fastq.gz |   | 2026-07-21 10:00 | 8246da0f2280fa5fb2666fd24fd2fbe0 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0330\_S2\_R1\_001.fastq.gz | 120451703 | 2026-06-19 09:04 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0330\_S2\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | d27b7f21408314accdcf63c7e64933e5 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0330\_S2\_R2\_001.fastq.gz | 125823587 | 2026-06-19 09:05 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0330\_S2\_R2\_001.fastq.gz |   | 2026-07-21 10:00 | 5cdf3ae7eecb2a5b91c3595822c7e309 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0331\_S3\_R1\_001.fastq.gz | 128651054 | 2026-06-19 09:07 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0331\_S3\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | edaf172fc1234274a5929a494c065581 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0331\_S3\_R2\_001.fastq.gz | 135212369 | 2026-06-19 09:08 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0331\_S3\_R2\_001.fastq.gz |   | 2026-07-21 10:00 | be975bf452b46c95201a7d0f6a95a9f8 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0332\_S4\_R1\_001.fastq.gz | 126682275 | 2026-06-19 09:10 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0332\_S4\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | ab8be90982f71950934d8f3719e5f5ea | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0332\_S4\_R2\_001.fastq.gz | 134014086 | 2026-06-19 09:11 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0332\_S4\_R2\_001.fastq.gz |   | 2026-07-21 10:00 | d0f4f5d94f0b47917563163715b4974c | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0333\_S5\_R1\_001.fastq.gz | 141643481 | 2026-06-19 09:13 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0333\_S5\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | 67faaa5982d7bd6dc7b932fd59be0ce1 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0333\_S5\_R2\_001.fastq.gz | 149566664 | 2026-06-19 09:14 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0333\_S5\_R2\_001.fastq.gz |   | 2026-07-21 10:00 | 08becbb2f75bd3a30f6967fee9d7b1a2 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0334\_S6\_R1\_001.fastq.gz | 122055179 | 2026-06-19 09:16 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0334\_S6\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | 7f1d926ab43bd6f2fd3df9645c5b181b | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0334\_S6\_R2\_001.fastq.gz | 124842526 | 2026-06-19 09:17 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0334\_S6\_R2\_001.fastq.gz |   | 2026-07-21 10:00 | d587a29accb0b2e48ee5e53a3c412e70 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0335\_S7\_R1\_001.fastq.gz | 151821748 | 2026-06-19 09:19 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0335\_S7\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | 1c90ac68cc5e3eac39947450b09f7a4b | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0335\_S7\_R2\_001.fastq.gz | 157456269 | 2026-06-19 09:20 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0335\_S7\_R2\_001.fastq.gz |   | 2026-07-21 10:00 | 384ec2609867902ab42675641053de77 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0336\_S8\_R1\_001.fastq.gz | 161585991 | 2026-06-19 09:22 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0336\_S8\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | c193a94d4022af0d9e978e5d2cdb3bbe | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0336\_S8\_R2\_001.fastq.gz | 173005932 | 2026-06-19 09:23 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0336\_S8\_R2\_001.fastq.gz |   | 2026-07-21 10:00 | a164b574ea081228a1163f83a15d2af6 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0337\_S9\_R1\_001.fastq.gz | 115862206 | 2026-06-19 09:25 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0337\_S9\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | 4f446ee1d61da0af361480675f115f96 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0337\_S9\_R2\_001.fastq.gz | 122187034 | 2026-06-19 09:26 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0337\_S9\_R2\_001.fastq.gz |   | 2026-07-21 10:00 | 16dfa4b5637501eeb5d25711f44452fd | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0338\_S10\_R1\_001.fastq.gz | 149878814 | 2026-06-19 09:28 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0338\_S10\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | 94af204f3b803fab3270918e079baaa2 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0338\_S10\_R2\_001.fastq.gz | 155630622 | 2026-06-19 09:29 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0338\_S10\_R2\_001.fastq.gz |   | 2026-07-21 10:00 | d7845ec56ea5329a81ee2152b720c514 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0339\_S11\_R1\_001.fastq.gz | 129703559 | 2026-06-19 09:31 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0339\_S11\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | 56b78d8e6bc5356b1109a2e280f8b125 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0339\_S11\_R2\_001.fastq.gz | 133994313 | 2026-06-19 09:32 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0339\_S11\_R2\_001.fastq.gz |   | 2026-07-21 10:00 | 13a6f59e5afa6fb6ebd13e67ee508a92 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0340\_S12\_R1\_001.fastq.gz | 165614868 | 2026-06-19 09:34 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0340\_S12\_R1\_001.fastq.gz |   | 2026-07-21 10:00 | 39281d81437a362bcd43f71759adca55 | GL0412L7 |   |
| M1 | foodsafety/260617\_M04211\_0389\_000000000-LN9PH | SRF26-0340\_S12\_R2\_001.fastq.gz | 176080397 | 2026-06-19 09:35 | genpipe | Original | Mirror (gasconade) | /mirror/data | ./foodsafety/260617\_M04211\_0389\_000000000-LN9PH/SRF26-0340\_S12\_R2\_001.fastq.gz |   | 2026-07-21 10:00 | 85e51f5b800d6e5bd4d0e68ad58b9cae | GL0412L7 |   |

… (3,269 more rows in the original file)

**Sheet: Not coming back**

| Not coming back, or not as the original |   |   |   |   |   |
|---|---|---|---|---|---|
| This sheet with the memo is the written notice to owners that SOP section 5 asks for. |   |   |   |   |   |
| Folder | File | Bytes | Owner of the data | What happened to the copies | What can be done |
| fastq/260606\_VH00902\_0114\_AAGF31WM5 | Demultiplex\_Stats.csv | 3835 | Keoni Rahman | Removed from finley 12 July, then from the mirror. The 13 June tape was overwritten 18 July. The NextSeq was cleared 26 June. | Run statistics, cannot be remade from alignments |
| fastq/260606\_VH00902\_0114\_AAGF31WM5 | SampleSheet.csv | 1696 | Keoni Rahman | Removed from finley 12 July, then from the mirror. The 13 June tape was overwritten 18 July. The NextSeq was cleared 26 June. | NextSeq was cleared 26 June. Keoni to re-type the sample sheet if needed |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0304\_S5\_R2\_001.fastq.gz | 149570372 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 (the other half of this pair, R1, is safe) |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0305\_S6\_R1\_001.fastq.gz | 171000364 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0305\_S6\_R2\_001.fastq.gz | 179271886 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0306\_S7\_R1\_001.fastq.gz | 120167344 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0306\_S7\_R2\_001.fastq.gz | 129206176 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0307\_S8\_R1\_001.fastq.gz | 171159801 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0307\_S8\_R2\_001.fastq.gz | 176893322 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0308\_S9\_R1\_001.fastq.gz | 149541630 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0308\_S9\_R2\_001.fastq.gz | 159152402 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0309\_S10\_R1\_001.fastq.gz | 130140908 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0309\_S10\_R2\_001.fastq.gz | 140495908 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0310\_S11\_R1\_001.fastq.gz | 126366481 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0310\_S11\_R2\_001.fastq.gz | 131209160 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0311\_S12\_R1\_001.fastq.gz | 121483968 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0311\_S12\_R2\_001.fastq.gz | 126960313 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0312\_S13\_R1\_001.fastq.gz | 142834628 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0312\_S13\_R2\_001.fastq.gz | 154288022 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0313\_S14\_R1\_001.fastq.gz | 162204086 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0313\_S14\_R2\_001.fastq.gz | 172192466 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0314\_S15\_R1\_001.fastq.gz | 163825354 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0314\_S15\_R2\_001.fastq.gz | 171742769 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0315\_S16\_R1\_001.fastq.gz | 133792244 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0315\_S16\_R2\_001.fastq.gz | 138441342 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0316\_S17\_R1\_001.fastq.gz | 121312689 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0316\_S17\_R2\_001.fastq.gz | 125121199 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0317\_S18\_R1\_001.fastq.gz | 124287931 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0317\_S18\_R2\_001.fastq.gz | 128619758 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0318\_S19\_R1\_001.fastq.gz | 115683406 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0318\_S19\_R2\_001.fastq.gz | 123118047 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0319\_S20\_R1\_001.fastq.gz | 153975268 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0319\_S20\_R2\_001.fastq.gz | 167103221 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0320\_S21\_R1\_001.fastq.gz | 147766057 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0320\_S21\_R2\_001.fastq.gz | 153481810 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0321\_S22\_R1\_001.fastq.gz | 154088723 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0321\_S22\_R2\_001.fastq.gz | 165197271 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0322\_S23\_R1\_001.fastq.gz | 141344234 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0322\_S23\_R2\_001.fastq.gz | 145173723 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0323\_S24\_R1\_001.fastq.gz | 151711239 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SRF26-0323\_S24\_R2\_001.fastq.gz | 155657824 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-sequence from the stored isolate, box FS-118 |
| foodsafety/260609\_M04211\_0388\_000000000-LN7XB | SampleSheet.csv | 2398 | Rachel Taylor | Removed from finley 12 July and from the mirror last night. The 13 June tape was overwritten 18 July. The MiSeq has cleared the run. | Re-type from lab records |
| partner/KVSU\_batch1 | KV1037.bam | 22366195207 | Sergio Guzman | Removed from finley 12 July. The mirror copy is damaged. Never on tape, because the incremental skips files that arrive with old dates. | KVSU to resend. Compare with their md5 file |
| partner/KVSU\_batch1 | KV1118.bam | 23919096782 | Sergio Guzman | Removed from finley 12 July. The mirror copy is damaged. Never on tape, because the incremental skips files that arrive with old dates. | KVSU to resend. Compare with their md5 file |
| Back, but remade (152 files): FASTQ for 260605 and 260610 from the NovaSeq run folders, and for 260606 from the AN26C alignments. Labelled as regenerated in the dataset register. |   |   |   |   |   |
| Not restoring (18 files): 260629 trial demux. Sergio removed it on purpose on 15 July. |   |   |   |   |   |
| Long shot 1: undelete on gasconade, Tuesday. The 40 files from 260609 went at 01:30 on Monday and nothing has been written to that disk since. |   |   |   |   |   |
| Long shot 2: GL0411L7. The July job wrote 1.04 TB over the start of it. The 260609 files sat at about 3.4 TB, so they may still be on the tape beyond the point a normal drive can read. A data recovery firm could say. Cost and time not known. This is why GL0411L7 must not be written to again. |   |   |   |   |   |

**Sheet: Commands**

| Commands |   |
|---|---|
| For Jordan and Terry. Run as root. Not yet run on finley or gasconade, so read each one before you press Enter. |   |
| MAKE SAFE, MONDAY |   |
| gasconade: stop the mirror | crontab -e        # put # in front of the mirror\_nightly.sh line<br>pgrep -af mirror\_nightly        # should show nothing<br>mount -o remount,ro /mirror |
| finley: stop the clean-up and the tape jobs | crontab -u genpipe -e        # put # in front of scratch\_clean.sh<br>crontab -e        # put # in front of weekly\_tape.sh<br>atrm 7 ; atq        # atq should then be empty |
| PULL LISTS |   |
| Make a list for one step | On the "Files" sheet filter Step (for example T2), copy the "Path for pull list" column without its heading, and paste into /root/pull/T2.txt<br>On the server: sed -i 's/\\r\$//' /root/pull/T2.txt ; wc -l /root/pull/T2.txt        # T2 should be 1285 |
| RESTORE |   |
| M1 to M4, run on gasconade | ssh -i /root/.ssh/mirror\_ed25519 finley "mkdir -p -m 755 /data/restore"<br>rsync -aH --files-from=/root/pull/M1.txt -e "ssh -i /root/.ssh/mirror\_ed25519" /mirror/data/ finley:/data/restore/<br>No --delete, ever. If that key only allows reading, start the copy from finley instead. |
| Any tape step, run on finley | mt -f /dev/nst0 rewind<br>tar -x -v -p --same-owner -b 1024 -M --occurrence=1 -f /dev/nst0 -C /data/restore -T /root/pull/T1.txt 2&gt;&amp;1 \| tee /root/pull/T1.log<br>mt -f /dev/nst0 offline |
| T2 runs over two cartridges | Start with GL0405L7. When tar asks for volume 2, load GL0406L7 and press Enter. Run it in screen or tmux so a dropped connection does not stop it. |
| T6 starts on a second cartridge | tar says "Cannot extract -- file is continued from another volume" for the first file and ends with code 2. That is expected. The md5 check decides. |
| CHECK AND MOVE HOME |   |
| Check md5, run on niangua or finley | awk -F, 'NR==FNR{w\[\$1\];next} ("." substr(\$1,6)) in w{print \$5 "  ." substr(\$1,6)}' T1.txt finley\_manifest\_2026-07-10.csv &gt; T1.md5<br>wc -l T1.txt T1.md5        # same number of lines<br>cd /data/restore &amp;&amp; md5sum -c --quiet /root/pull/T1.md5 &amp;&amp; echo ALL GOOD |
| KVSU batch 2 (M4) is not in the manifest | Use the md5 column on the "Files" sheet, and KVSU's own file: partner/KVSU\_batch2/md5sums\_KVSU\_batch2.txt |
| Move home, only after ALL GOOD | cd /data/restore &amp;&amp; while IFS= read -r f; do if \[ -e "/data/\$f" \]; then echo "ALREADY THERE \$f"; else mv "\$f" "/data/\$f"; fi; done &lt; /root/pull/T1.txt<br>File dates and owners stay as they were. Nothing is overwritten. |
| REMAKE |   |
| R1, on niangua (260605, then 260610) | module load bcl-convert/4.2.7<br>bcl-convert --bcl-input-directory RUNFOLDER --output-directory /data/restore/remade/260605\_A01288\_0212\_AHF2LNDRX5 --sample-sheet RUNFOLDER/SampleSheet.csv<br>Use the same options as the first time. Sergio has them. |
| R2, on niangua (260606, one sample shown) | samtools collate -u -O --reference /data/refs/bovine/REFERENCE.fa AN-011460.cram /data/restore/tmp\_AN-011460 \| samtools fastq -n -F 0x900 -1 AN-011460\_S1\_R1\_001.fastq.gz -2 AN-011460\_S1\_R2\_001.fastq.gz -0 /dev/null -s /dev/null -<br>REFERENCE.fa is the one named in cram/AN26C/README.txt. Take it … |
| PUT RIGHT, THURSDAY AND FRIDAY |   |
| Settings file, run on gasconade | scp -p -i /root/.ssh/mirror\_ed25519 /etc/sysconfig/genlab finley:/etc/sysconfig/genlab<br>On finley: cat /etc/sysconfig/genlab        # SCRATCH\_DIR=/scratch/genpipe |
| Put in the scripts | Keep the old ones: cp -p NAME NAME.2026-07-20. Then: install -m 755 NAME /opt/genlab/bin/NAME<br>scratch\_clean.sh and weekly\_tape.sh go on finley, mirror\_nightly.sh on gasconade. |
| Before weekly\_tape.sh is used | echo 2026-06-06 &gt; /var/lib/genlab/last\_full\_ok<br>printf "GL0403L7\\nGL0408L7\\nGL0412L7\\nGL0413L7\\n" &gt; /var/lib/genlab/incr\_pool        # GL0411L7 stays out. Four cartridges, so each is kept four weeks<br>echo "GL0503L8 GL0504L8" &gt; /var/lib/genlab/full\_next        # for the 1 August full |
| Test without deleting | sudo -u genpipe /opt/genlab/bin/scratch\_clean.sh --dry-run        # every path must start with /scratch/genpipe<br>/opt/genlab/bin/mirror\_nightly.sh --dry-run        # on gasconade, expect 0 deletions<br>echo test \| mail -s test genomics-sys@sacriverproducers.coop        # on both machines. finley … |
| Mirror back on, gasconade | mount -o remount,rw /mirror ; mkdir -p /mirror/damaged ; cd /mirror/data<br>mv partner/KVSU\_batch1/KV1037.bam partner/KVSU\_batch1/KV1118.bam vcf/joint/HO\_joint\_current.vcf.gz vcf/panels/AN\_imputed\_panel\_v7.vcf.gz /mirror/damaged/<br>/opt/genlab/bin/mirror\_nightly.sh --dry-run ; … |
| New full, finley | rm -r /data/restore/bcl        # only after Keoni has passed 260605 and 260610<br>/opt/genlab/bin/weekly\_tape.sh --full --tapes "GL0501L8 GL0502L8" |

**Sheet: Checks and assumptions**

| How the numbers were checked, and what is assumed |   |
|---|---|
| CHECKS |   |
| Files in the 10 July manifest, not on finley today | 3,303. Plus 25 KVSU batch 2 files that arrived on 14 July and have since gone: 3,328 |
| Files the clean-up says it removed | 3,087 on 12 July and 223 on 19 July: 3,310. Plus Sergio's 18: 3,328. Agrees |
| Missing files still on the mirror | 17 July list less the 1,050 deleted on the last three nights leaves 528. The mirror log also says 528. Four are damaged, so 524 are usable |
| Where each file comes from | A source counts only if its md5 is the same as in the 10 July manifest. Same name is not enough: HO26E, HO\_joint\_current and the cattle reference exist in older versions on the June full |
| Files still on finley | 486. Of these, 310 agree with the manifest on size and date, and 176 arrived after it. Their md5 has not been checked again |
| ASSUMED |   |
| Nothing has changed since the lists were made | finley list 07:42 today, mirror log to 01:30 today |
| Copy speeds | Mirror 110 MB/s (the log shows about 112). Instrument 110 MB/s (Keoni). Tape speeds from the register |
| Time to remake FASTQ | Not in any of the papers. Estimated at about half a day per run |
| AN26C holds every read of 260606 | The dataset register says so, and the 24 sample names match |
| GL0405L7 and GL0406L7 can be read | They have never been tested. HO26E, AN26C and, through it, 260606 exist nowhere else |
| Order on Wednesday | Audit projects go before the seven older food safety runs. SOP 4.5 puts tier 1 first where requests compete, but nobody has asked for those runs. Rachel's request (260609) goes first on Monday |
| TO SETTLE LATER |   |
| On finley, and not on any tape | 126 files: FASTQ 260630, food safety 260701, JE\_joint\_2026-07. The only other copy is the mirror, until Friday's full |
| Four files changed on gasconade's disk | No write caused it. Worth a disk check now and an md5 comparison every month |
| Closed projects from 2023 and 2024 | Each was on one LTO-6 tape and the mirror. A second tape copy would be wise before the old drive is let go |
| genpipe has /data as its home folder | This is why a missing setting landed there. Worth giving it its own home folder |
| SOP GSL-IT-007 section 3 | The line about the mirror stopping at 350 a night needs rewording once the new script is in |
| mirror\_push.sh in finley's crontab | Retired in November 2023. Take the line out so nobody mistakes it for the live job |

## scratch\_clean.sh

[Open the file](output/scratch_clean.sh) · shell script, 3 KB

```
#!/bin/bash
# scratch_clean.sh - weekly tidy of pipeline scratch. genpipe crontab, Sun 03:15
# sguzman 2023-02-20  first version
# sguzman 2024-03-06  settings moved to /etc/sysconfig/genlab
# 2026-07-20  CORRECTED after files were removed from /data on 12 and 19 July.
#   Old behaviour: /etc/sysconfig/genlab was missing after the rebuild and the error was
#   hidden, so SCRATCH_DIR was empty. A bare "cd" goes to the home folder, which for
#   genpipe is /data, and the find then deleted from there.
#   Every change below is marked CHANGED. If any check fails, nothing is deleted.
#
# Normal use:   scratch_clean.sh
# Look only:    scratch_clean.sh --dry-run
# Bigger tidy:  scratch_clean.sh --max 3000     (by hand, after a --dry-run)

CONF=/etc/sysconfig/genlab
LOG=/var/log/genlab/scratch_clean.log

# CHANGED: address is written here as well, so an alert still goes out if the settings file is lost.
ALERT=genomics-sys@sacriverproducers.coop

# CHANGED: upper limit on one run. A normal week is 97 to 211 files.
MAX_REMOVE=1000
DRYRUN=0
while [ $# -gt 0 ]; do
    case "$1" in
        --dry-run) DRYRUN=1 ;;
        --max)     MAX_REMOVE="$2"; shift ;;
        *)         echo "unknown option $1" >&2; exit 2 ;;
    esac
    shift
done

# CHANGED: one way out when something is wrong. Log it, mail it, delete nothing.
stop() {
    echo "$(date '+%F %T') scratch_clean: STOPPED, nothing removed. $1" >> "$LOG"
    echo "scratch_clean on $(hostname -s) stopped and removed nothing: $1" >&2
    echo "$1 Nothing was removed. See $LOG" | mail -s "scratch_clean STOPPED on $(hostname -s)" "$ALERT" \
        || logger -p user.err "scratch_clean STOPPED: $1"
    exit 1
}

# CHANGED: the settings file must be there. The old line hid the error with 2>/dev/null.
[ -r "$CONF" ] || stop "Settings file $CONF is missing or unreadable."
unset SCRATCH_DIR SCRATCH_DAYS
. "$CONF"

# CHANGED: the folder must be named, must exist, and must be below /scratch/.
[ -n "$SCRATCH_DIR" ] || stop "SCRATCH_DIR is not set in $CONF."
DIR=$(realpath -e -- "$SCRATCH_DIR" 2>/dev/null) || stop "SCRATCH_DIR=$SCRATCH_DIR does not exist."
case "$DIR" in
    /scratch/?*) ;;
    *) stop "SCRATCH_DIR=$SCRATCH_DIR is really $DIR, which is not below /scratch/." ;;
esac

# CHANGED: the day count and the limit must be plain numbers.
DAYS=${SCRATCH_DAYS:-21}
case "$DAYS" in ''|*[!0-9]*) stop "SCRATCH_DAYS='$DAYS' is not a number." ;; esac
case "$MAX_REMOVE" in ''|*[!0-9]*) stop "--max '$MAX_REMOVE' is not a number." ;; esac

# CHANGED: stop if the cd fails. The old script carried on wherever it happened to be.
cd -- "$DIR" || stop "Cannot cd to $DIR."

# CHANGED: count first. If it is far more than usual, leave it for a person to look at.
would=$(find "$DIR" -xdev -type f -mtime +"$DAYS" -print 2>/dev/null | wc -l)
[ "$would" -le "$MAX_REMOVE" ] || stop "$would files are due for removal in $DIR, limit is $MAX_REMOVE."

if [ "$DRYRUN" -eq 1 ]; then
    find "$DIR" -xdev -type f -mtime +"$DAYS" -print
    echo "dry run: $would files in $DIR would be removed"
    exit 0
fi

# CHANGED: find is given the folder by name, not ".", and -xdev keeps it on the scratch disk.
n=$(find "$DIR" -xdev -type f -mtime +"$DAYS" -delete -print 2>>"$LOG" | wc -l)
echo "$(date '+%F %T') scratch_clean: dir=$DIR removed=$n" >> "$LOG"
```

## weekly\_tape.sh

[Open the file](output/weekly_tape.sh) · shell script, 6 KB

```
#!/bin/bash
# weekly_tape.sh [--full] [--tapes "BARCODE BARCODE ..."] [--force]    finley root crontab, Sat 05:00
# First Saturday of the month is a full, other Saturdays incremental. closed/ is on the archive tapes.
# 2026-07-20  CORRECTED. Four faults put right, each marked CHANGED:
#   1. After a failed run the "last run" date was moved on anyway, so the files that had not
#      been written were never picked up again.
#   2. A failed run told nobody. The 4 July full stopped part way and only the log knew.
#   3. A cartridge could be overwritten while it held the only tape copy. GL0411L7 was reused
#      on 18 July although the full that should have replaced it had failed.
#   4. Files copied in with their old dates (rsync -a, as with KVSU batch 1) were never
#      written to an incremental, because it looked at the file date, not the arrival date.
#
# BEFORE FIRST USE, once only, as root:   echo 2026-06-06 > /var/lib/genlab/last_full_ok
#   That is the date of the last full that finished. The script keeps it up to date from then on.
# --force skips the cartridge check. By hand only, after checking the tape register.

SRC=/data
TAPE=/dev/nst0
LIB=/var/lib/genlab
LOG=/var/log/genlab/weekly_tape.log
ALERT=genomics-sys@sacriverproducers.coop    # CHANGED (2)
INCR_KEEP_DAYS=28                            # CHANGED (3): SOP GSL-IT-007 sec 3, four weeks
FULL_KEEP_DAYS=56                            # CHANGED (3): two months, first Saturday to first Saturday
START=$(date '+%F %T'); DAY=$(date +%F)
MODE=INCR; [ "$(date +%-d)" -le 7 ] && MODE=FULL
VOLS=""
FORCE=0
while [ $# -gt 0 ]; do
    case "$1" in
        --full)  MODE=FULL ;;
        --tapes) VOLS="$2"; shift ;;
        --force) FORCE=1 ;;
        *)       echo "unknown option $1" >&2; exit 2 ;;
    esac
    shift
done
SET=$MODE-$DAY
LIST=$LIB/$SET.list

# CHANGED (2): every problem is logged AND mailed.
alert() {
    echo "$(date '+%F %T') $SET ALERT $1" >> "$LOG"
    echo "weekly_tape $SET: $1" >&2
    echo "$1 See $LOG" | mail -s "tape backup PROBLEM on $(hostname -s): $SET" "$ALERT" \
        || logger -p user.err "weekly_tape $SET: $1"
}

# CHANGED: only one tape job at a time. A full waiting for its next cartridge must not have
# the Saturday job rewind the drive underneath it.
exec 9> /var/lock/weekly_tape.lock
flock -n 9 || { alert "Another tape job is still running. This one was not started."; exit 1; }

cd $SRC || { alert "Cannot cd to $SRC. Nothing written."; exit 1; }

if [ $MODE = FULL ]; then
    [ -z "$VOLS" ] && VOLS=$(cat $LIB/full_next)
else
    [ -z "$VOLS" ] && VOLS=$(head -1 $LIB/incr_pool)
fi
[ -n "$VOLS" ] || { alert "No cartridge named for this run. Nothing written."; exit 1; }

# CHANGED (3): look each cartridge up in the catalog before writing over it. It may be reused only if
#   - it has never been used, or
#   - what it holds is old enough (SOP) AND a full backup has finished since it was written.
# Archive tapes (ARCH-) are never reused.
LAST_FULL=$(cat $LIB/last_full_ok 2>/dev/null)
may_overwrite() {
    local vol=$1 old olddate keep age
    old=$(awk -F, -v v="$vol" '{n=split($2,a,"+"); for(i=1;i<=n;i++) if(a[i]==v) s=$1} END{print s}' \
          $LIB/tape_catalog.csv)
    [ -z "$old" ] && return 0
    case "$old" in
        INCR-*) keep=$INCR_KEEP_DAYS ;;
        FULL-*) keep=$FULL_KEEP_DAYS ;;
        *)      WHY="$vol holds $old, which is never overwritten."; return 1 ;;
    esac
    olddate=${old#*-}
    age=$(( ( $(date -d "$DAY 12:00" +%s) - $(date -d "$olddate 12:00" +%s) + 43200 ) / 86400 ))
    if [ "$age" -lt "$keep" ]; then
        WHY="$vol holds $old, only $age days old. It is kept for $keep days."; return 1
    fi
    if [ -z "$LAST_FULL" ] || [[ ! "$LAST_FULL" > "$olddate" ]]; then
        WHY="$vol holds $old and no full backup has finished since (last good full: ${LAST_FULL:-not recorded})."
        return 1
    fi
    echo "$(date '+%F %T') $SET overwriting $vol, was $old" >> "$LOG"
    return 0
}
if [ ! -r $LIB/tape_catalog.csv ] && [ $FORCE -eq 0 ]; then
    alert "Tape catalog is missing, cannot check the cartridges. Nothing written."; exit 1
fi
for v in $VOLS; do
    [ $FORCE -eq 1 ] && break
    may_overwrite "$v" || { alert "NOT WRITTEN. $WHY Load another cartridge and name it with --tapes."; exit 1; }
done

if [ $MODE = FULL ]; then
    find . -path ./closed -prune -o -type f -print | LC_ALL=C sort > $LIST
else
    [ -e $LIB/last_tape_run ] || { alert "$LIB/last_tape_run is missing. Run a full instead."; exit 1; }
    # CHANGED (4): -cnewer, not -newer. Picks up anything that ARRIVED since the last good run,
    # whatever date the file itself carries.
    find . -path ./closed -prune -o -type f -cnewer $LIB/last_tape_run -print | LC_ALL=C sort > $LIST
fi

echo "$START $SET start, vols $VOLS" >> $LOG
mt -f $TAPE rewind || { alert "Tape drive did not respond to rewind. Nothing written."; exit 1; }   # CHANGED (2)
export VOLS SET LOG
tar -c -v -R -b 1024 -M -F /opt/genlab/bin/next_vol.sh -f $TAPE -T $LIST > $LIB/$SET.done 2>> $LOG
rc=$?
/opt/genlab/bin/catalog_add.py --set $SET --vols "$VOLS" $LIB/$SET.done >> $LIB/tape_catalog.csv
word=done; [ $rc -ne 0 ] && word="ended early"
echo "$(date '+%F %T') $SET $word, $(/opt/genlab/bin/settotal.py $LIB/$SET.done), rc=$rc" >> $LOG

# CHANGED (1)(2): the date moves on, and the cartridge goes to the back of the pool, only
# if the run finished. Otherwise the next run starts again from the last good date.
if [ $rc -ne 0 ]; then
    alert "Backup did NOT finish (tar rc=$rc): $(wc -l < $LIB/$SET.done) of $(wc -l < $LIST) files listed as written. The last one listed may be incomplete. Keep the older tapes until this has been re-run."
    exit $rc
fi
touch -d "$START" $LIB/last_tape_run
[ $MODE = FULL ] && echo "$DAY" > $LIB/last_full_ok
if [ $MODE = INCR ] && [ "$VOLS" = "$(head -1 $LIB/incr_pool)" ]; then
    # used cartridge goes to the back of the pool
    { tail -n +2 $LIB/incr_pool; echo $VOLS; } > $LIB/incr_pool.new && mv $LIB/incr_pool.new $LIB/incr_pool
fi
exit 0
```
