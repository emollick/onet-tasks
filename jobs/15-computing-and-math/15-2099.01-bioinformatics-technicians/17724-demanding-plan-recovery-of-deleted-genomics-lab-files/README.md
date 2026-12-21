# Plan recovery of deleted genomics lab files

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › demanding assignment for O\*NET task 17724

> **O\*NET task:** Perform routine system administrative functions, such as troubleshooting, back-ups, or upgrades.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out why thousands of lab files vanished after a server rebuild, plan how to recover each one, and fix the scripts responsible. |
|:---|:---|
| Employer (invented) | Sac River Producers Cooperative, Genomics Services Laboratory, Springfield, MO |
| To hand over | Excel recovery plan, two-page Word memo and corrected shell scripts |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 13) |
| Left for a person after the AI | **63 minutes**, so 91.2% of a person's time is saved (three judges: 57 minutes, 63 minutes, 65 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Dana Walker <dwalker@sacriverproducers.coop>  
> **To:** Jordan Perez <jperez@sacriverproducers.coop>  
> **Date:** Monday, July 20, 2026, 8:52 AM  
> **Subject:** the empty folders on finley, need your plan
>
> Morning Jordan! Hope the lake was nice. You missed a fun Friday.
>
> Short version: a lot of what was in /data on finley isn't there any more. The whole back-and-forth is in the email thread. Terry thinks we can copy it all back from gasconade, Sergio thinks it's the disks, and I've now got four people asking me when they get their files. Nothing has been restored yet, and I've told everyone to leave it alone until we hear from you.
>
> Could you work out what happened, exactly what's missing, and how we get it back? I'd like these by end of day:
>
> 1. **recovery_plan.xlsx**. Every missing file, with where we're getting it from (Terry will pull files straight off your list, so down to the file please, with a summary by folder on top). And a timetable of who does what and when, through Friday. Terry's on site from 7 tomorrow and will do the hands-on part, Darnell has the tapes.
> 2. **recovery_memo.docx**. Two pages at most, something I can forward to the whole thread as it is. What happened, what each of them gets back and when, and anything they're not getting or not getting on time. Most of them aren't computer people, so plain English.
> 3. **Corrected copies of whichever of our scripts need changing**, as .sh files, so this can't happen again. Terry will put them in, so a comment wherever you changed something would help him.
>
> If there's anything you need from me or the others today, put it right at the top of the memo. I'm in budget meetings until 1 but I'll read it on my phone.
>
> Everything I could round up is in the folder: the thread, Terry's change record, his dump of the settings and scripts, the file lists, the mirror log, the tape and dataset registers, Keoni's storage report and our backup SOP. The lists are long, sorry!
>
> Oh, and don't worry about who's to blame. I just want it back.
>
> Thanks so much,  
> Dana

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CHG0048817\_finley\_rebuild.docx](inputs/CHG0048817_finley_rebuild.docx) · Word document, 38 KB
- [SOP\_GSL-IT-007\_backup\_and\_recovery.pdf](inputs/SOP_GSL-IT-007_backup_and_recovery.pdf) · PDF, 5 KB
- [config\_dump\_finley\_gasconade.txt](inputs/config_dump_finley_gasconade.txt) · text, 9 KB
- [dataset\_register.xlsx](inputs/dataset_register.xlsx) · Excel workbook, 10 KB
- [finley\_listing\_2026-07-20.txt](inputs/finley_listing_2026-07-20.txt) · text, 49 KB
- [finley\_manifest\_2026-07-10.csv](inputs/finley_manifest_2026-07-10.csv) · CSV table, 451 KB
- [mirror\_md5\_sweep\_2026-07-17.csv](inputs/mirror_md5_sweep_2026-07-17.csv) · CSV table, 280 KB
- [mirror\_nightly.log](inputs/mirror_nightly.log) · log, 278 KB
- [sequencer\_storage\_2026-07-20.txt](inputs/sequencer_storage_2026-07-20.txt) · text, 2 KB
- [tape\_catalog.csv](inputs/tape_catalog.csv) · CSV table, 712 KB
- [tape\_register.xlsx](inputs/tape_register.xlsx) · Excel workbook, 8 KB
- [thread\_folders\_empty\_on\_finley.eml](inputs/thread_folders_empty_on_finley.eml) · email, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [mirror\_nightly.sh](output/mirror_nightly.sh) · shell script, 5 KB
- [recovery\_memo.docx](output/recovery_memo.docx) · Word document, 39 KB
- [recovery\_plan.xlsx](output/recovery_plan.xlsx) · Excel workbook, 367 KB
- [scratch\_clean.sh](output/scratch_clean.sh) · shell script, 3 KB
- [weekly\_tape.sh](output/weekly_tape.sh) · shell script, 6 KB

recovery\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="recovery_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="recovery_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dana, the recovery plan, memo and three corrected scripts are ready. **Please forward the memo before 2 pm.** Darnell has to order five tapes from the vault by then, or Willie has nothing when the auditors start on Thursday. Nothing has been ordered, switched off or restored yet.
>
> **What happened:** The disks are fine. The July 11 rebuild left out one small settings file, so the weekly clean-up ran on `/data` instead of temporary space. It ran on July 12 and again yesterday, so KVSU batch 2, JE26H and the Holstein joint calls have gone since the thread.
>
> **Terry's idea of copying it all back from gasconade won't work.** The job he switched off on Friday was an old, unused one. The real mirror is still deleting, and the next round is at 1:30 tonight.
>
> | Missing files | Count |
> |---|---|
> | Come back as the originals | 3,114 |
> | Remade from other data (Keoni's three customer runs) | 152 |
> | Lost | 44 |
> | Sergio's trial folder, staying gone | 18 |
> | **Total** | **3,328** |
>
> - **Rachel:** reads for 20 of the 24 isolates in the June 9 run are lost. You may want to call her before she reads it.
> - **Soo-ah:** everything on her list should be back by Tuesday 8 pm, except two KVSU animals, KV1037 and KV1118. Her HO26E files exist only on two tapes that have never been test-read.
> - **Willie:** four of his five projects by 5 pm Wednesday, the last of them with only about 20 minutes to spare. HER23A follows about 7 pm.
> - **Keoni:** all three customer runs before Friday. He must not start tomorrow's 2 pm run until two run folders are copied off the sequencer.
>
> **For Terry, on the scripts:** I tested the safety checks and the tape logic on stand-in files. I have not run the parts that delete files, or the mirror script against a real copy. He should do the `--dry-run` checks on the Commands sheet first, and follow the set-up steps there before using the tape script.
>
> **My assumptions:**
> - Remaking each customer run takes about half a day. Nothing in the folder gives a figure.
> - Willie's audit projects go ahead of seven older food safety runs nobody has asked for. Those are due Thursday 9 am.
>
> Files are in output/:
> - recovery_plan.xlsx
> - recovery_memo.docx
> - scratch_clean.sh
> - mirror_nightly.sh
> - weekly_tape.sh

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **57 minutes**. The diagnosis, file list and rescue order are sound, and the urgent steps are right. But one script can stop weekly backups after a failure, and a few promises lack a warning, a time slot or workable instructions.
  - Correct the weekly tape script so that after a failed backup it moves to the next usable tape instead of refusing for weeks, then test it. (25 minutes)
  - Tell Keoni in the memo that run 260606 depends on an untested tape and that the remake times are estimates, so he can warn customers. (8 minutes)
  - Give Jordan a Tuesday slot to check and move the seven promised folders that nobody is assigned, and confirm the 8 pm promise still holds. (12 minutes)
  - Change the check and move instructions to use one list per folder, so folders can be released while the tape is still being read. (12 minutes)
- **63 minutes** (counts). The cause, the file list and the rescue order are sound, and today's urgent actions are right. A few gaps would leave a customer promise unwarned, Tuesday folders unchecked and weekly backups stuck after one failure.
  - Tell Keoni in the memo that run 260606 depends on an untested tape and that the remake times for his three runs are estimates, so he can warn customers. (8 minutes)
  - Add timetable slots on Tuesday, with a named person, for checking and moving home the seven promised folders nobody is assigned to. (15 minutes)
  - Change the check and move commands to use one list per folder, so finished folders can be released while the rest of a tape is still being read. (15 minutes)
  - Change the tape backup script so a failed weekly run moves on to the next usable cartridge, then test it on stand-in files. (25 minutes)
- **65 minutes**. The diagnosis, file list, sources and urgent actions are sound and can be relied on. A few short fixes are needed: one missing warning, one gap in Tuesday's timetable, the checking commands, and a backup script that can get stuck.
  - Tell Keoni in the memo that run 260606 depends on an untested tape and that the remake times are estimates, so his Friday customer promise carries some risk. (8 minutes)
  - Add a named person and time on Tuesday for checking and moving home the seven promised folders that the timetable leaves out, and confirm 8 pm still holds. (12 minutes)
  - Change the check and move instructions to work one folder at a time, so early folders can be released while the rest of the tape is still being read. (15 minutes)
  - Correct the weekly tape script so that after a failed backup it moves on to the next usable tape instead of refusing the same one each week, then test it. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. After one failed weekly tape backup, the corrected script keeps choosing the same cartridge and refusing to overwrite it, so no scheduled weekly backup is written for weeks. It should move on to the next usable cartridge. *(does not work)*
2. The timetable gives nobody the job of checking and moving home seven folders promised for Tuesday: AN25B, AN26C, BS25A, CH26A, JE26H and runs 260618 and 260623. That is about 93 minutes of checking with no slot. *(missing)*
3. The memo warns only Soo-ah about untested tapes. Keoni's customer run 260606 depends on one of the same tapes, and the remake times are guesses. The memo tells him neither, though he has promised customers Friday. *(missing)*

Slips that would do no harm:

1. The check and move commands handle a whole tape step at once, but the timetable releases some folders while others are still being read. The check would report missing files; it needs a separate list for each folder. *(does not work)*
2. The timetable says the mirror would next delete the last 34 files of run 260609, then the KVSU animals. Runs 260617 and 260624, 148 food safety files, come in between. Switching the job off is still right. *(fact or figure)*

The verdict: The cause, the file-by-file recovery list and the tape timings are right, and the memo is clear about what is lost. But the new tape script can jam after one failure, some Tuesday checks have no slot, and Keoni is not warned of a risk.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the real cause, the mirror job still deleting files, and the old tape drive about to be hauled away, and turns these into deadlines for today. | It finds the real cause and the mirror job still deleting files, then puts the 2 pm tape order and old drive rescue first. | It finds the real cause, the mirror job still deleting files and the old tape drive about to be scrapped, and traces every missing file. |
| What holds it back | The corrected tape script can stick on one cartridge for weeks after a failed run, and seven folders promised for Tuesday have no checking slot. | After one failed weekly backup, the corrected tape script keeps refusing the same cartridge, so weekly backups stop until someone steps in. | The corrected tape script can stall on one cartridge after a failed run, and seven folders promised for Tuesday have no checking slot. |
| Why this grade | Every missing file is traced to a source, hidden deadlines are caught and losses are stated honestly. The tape script fault sends an email alert, and the timetable gaps are fixable. Most professionals would miss at least one critical trap. | It accounts for all 3,328 missing files, meets nearly every deadline and is honest about losses. Most professionals would miss some of these traps. The tape script fault sends email alerts, and the unscheduled checking fits into Tuesday. | It catches urgent traps most people would miss, accounts for all 3,328 files and gives each person honest dates in two pages. The tape script and timetable gaps are real, but emailed alerts and spare time make them fixable. |

<details>
<summary>1 report that did not hold when checked</summary>

- The memo announces only Tuesday's shutdown. The plan also takes finley down on Friday from 07:00 to 08:10 to refit the new drive, and the people on the thread are not told.
  - Dropped: Friday's outage is in the timetable, with a note to agree the time with Soo-ah and Keoni first. The request did not ask for it in the memo.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the missing list from manifest, finley listing, mirror sweep and mirror log: 3,328 files (3,303 in the manifest plus 25 KVSU batch 2). It matches the Files sheet exactly, with no extras or omissions.
- Checked source, md5, size, date, owner and tape sequence for every row. All are right, including the four damaged mirror copies, the overwritten GL0411L7, the old June versions of HO26E, and the cut-off file on GL0406L7.
- Recounted outcomes: 3,114 original, 152 remade, 44 lost, 18 not wanted. Formulas and folder totals agree.
- Recalculated tape times from catalog order and register speeds: BLK24B 12:18, SIM24A 14:50, BRG23B 16:26, HER23A 18:13, HO26F 18:42. All agree with the plan.
- Recalculated other figures: mirror pull 4.13 TB, catch-up 18.6 TB and 47 hours, next clean-up 164 files, 126 files on no tape. All agree.
- Checked vault deadline, drive compatibility, surplus pickup, NovaSeq auto-delete, booked tape job 7 and the still-running gasconade mirror. All handled correctly.
- Ran the tar restore commands on a stand-in multi-volume set, including a start on volume 2. They behave as the Commands sheet says.
- Ran the md5-list awk command: line counts match for T1, T2, T4 and M1 to M3.
- Ran mirror\_nightly.sh on stand-in folders: normal run, dry run, over-limit hold, allow-deletes and missing settings all work.
- Ran scratch\_clean.sh with missing settings, blank folder and /data as folder: it stops and deletes nothing. Could not test the actual delete because /scratch could not be created here.
- Ran weekly\_tape.sh over simulated dates. Normal rotation and overwrite protection work. After one failed incremental it refuses to write for the following weeks.
- Compared the timetable's check-and-move rows with every restore step: several datasets have no row.
- Looked at the memo pages and a sample of the workbook page images (Summary, Timetable, one Files page): memo is two pages and readable, nothing overlaps in a way that loses content.

Inspector 2:

- Rebuilt the missing list from the manifest, finley listing, mirror sweep and mirror log: 3,328 files. It matches the Files sheet path for path (3,303 from the manifest plus 25 KVSU batch 2)
- Checked bytes, date, owner and md5 for all 3,328 rows against inputs: no differences
- Checked every 'Original' source (mirror less the last 3 nights' deletions, tape catalog less the overwritten GL0411L7 set): each has a copy with the right md5 at the stated seq
- Looked for surviving copies of the 44 'Lost' files: none found. The 20 isolates and the 2 KVSU BAMs are right
- Recalculated tape read times, off-tape times, check times, mirror copy (4.13 TB) and catch-up copy (18.6 TB): all agree
- Checked vault cut-off, drive compatibility, NovaSeq space and clean-up order, room hours and surplus pickup: right
- Ran the restore tar command (occurrence, two volumes, starting on volume 2) on stand-in archives with GNU tar 1.35: works, with the warning the sheet predicts
- Ran weekly\_tape.sh with stand-in drive and mail: a failed incremental blocks the following scheduled runs
- Read scratch\_clean.sh and mirror\_nightly.sh line by line: logic sound. mirror\_nightly.sh was not run because rsync was not available here
- Looked at both memo page images and the first two workbook page images: memo is two pages and readable
- Traced each restore step to a check-and-move row in the Timetable: some folders have none

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CONTROL TOTALS. Manifest 3,613 files. Missing from the 20 July listing: 3,303. Less 18 trial demux files (fastq/260629...\_dmxtest, removed by Sergio on purpose) = 3,285 (22.46 TB). Plus 25 files of partner/KVSU\_batch2 (12 BAM, 12 BAI, 1 md5 list, 0.31 TB; seen in the 15 July mirror log and the 17 July mirror list) = 3,310 files, 22.77 TB. Check: clean-up log 3,087 (12 July) + 223 (19 July) = 3,310.
   - The work **agrees**
2. WHERE GOOD COPIES ARE (3,310 files). Tape only: 2,590 files, 17.56 TB. Mirror only: 346 files, 3.89 TB. Both: 178 files, 0.25 TB. No good copy: 196 files, 1.07 TB.
   - The work **agrees**
3. SOURCE BY FOLDER (any listed source is acceptable):<br>- closed/2023 BRG23B (92) and HER23A (112): GL0288L6 only.<br>- closed/2024 BLK24B (128), RED24C (76), SIM24A (84): GL0319L6 only.<br>- closed/2025 JER25C (104): GL0352L7.<br>- cram/AN25B (162), BS25A (82), CH26A (154): GL0405L7 (on site) or GL0401L7 (vault).<br>- cram/AN26C (50): GL0405L7 only.<br>- cram/HO26E (242): GL0405L7, with the last few files on GL0406L7 (HO-014541.cram runs across both tapes). No other good copy.<br>- cram/HO26F (194): GL0406L7, or GL0401L7/GL0402L7.<br>- cram/JE26H (42): GL0406L7 or GL0413L7.<br>- fastq runs 260324 to 260514 (8 runs, 352 files): GL0406L7 or GL0402L7. Run 260521 (50): GL0402L7; 45 of these are also on GL0406L7. The last file catalogued on GL0406L7, CH-017185\_S23\_R2, continues on the failed GL0407L7, so it must come from GL0402L7. Run 260528 (30): GL0402L7.<br>- fastq 260605 (54) and 260610 (50): no copy; regenerate from the NovaSeq. fastq 260606 (50): no copy; rebuild from cram/AN26C.<br>- fastq 260616 (50): GL0412L7 only. fastq 260618 (30) and 260623 (50): GL0413L7. Runs 260616 and 260623 also have raw data on the NovaSeq as a fallback.<br>- foodsafety 260311 to 260602 (7 runs, 500 files): GL0402L7. Run 260617 (74): mirror or GL0412L7. Run 260624 (74): mirror or GL0413L7.<br>- foodsafety 260609 (74): 34 files on the mirror (24 assemblies, 9 FASTQ, Demultiplex\_Stats.csv). 40 have no copy (39 FASTQ and SampleSheet.csv).<br>- partner/KVSU\_batch1 (281): mirror only. 279 good, KV1037.bam and KV1118.bam damaged. partner/KVSU\_batch2 (25): mirror only. It is not in the manifest, so check it against the partner's md5 file in the folder or the 17 July mirror md5.<br>- refs (18): mirror. The 8 ARS-UCD1.2\_srpc files are good only on the mirror.<br>- vcf (22): mirror or GL0402L7, except HO\_joint\_current.vcf.gz (GL0413L7 only) and AN\_imputed\_panel\_v7.vcf.gz (GL0402L7 only). HO\_joint\_current.vcf.gz.tbi: mirror or GL0413L7.<br>- Four settings files in the top of /data (.bashrc and so on): GL0405L7 or GL0401L7.<br>iScan arrays were never deleted because a different account owns them.
   - The work **agrees**
4. MIRROR. The 17 July list has 2,064 files; 1,050 were deleted on 18, 19 and 20 July, leaving 1,014. Of these 528 are gone from finley, which matches '528 skipped' in the last log entry. If the job runs again at 01:30 Tuesday it deletes 350 more: what is left of 260609, all of 260617 and 260624, and 168 files of KVSU\_batch1. 201 of them are good files with no other copy.
   - The work **agrees**
5. STILL AT RISK ON FINLEY. 164 files (0.72 TB: HO26G, run 260630, food safety run 260701 and the July JE call set) would pass the age limit on Sunday 26 July at 03:15. 126 of them have no tape copy. Mentioning this is a bonus, not required.
   - The work **agrees**
6. MONDAY ACTIONS. (1) Stop the mirror job on gasconade. Jordan has sudo and can do it now. (2) Stop scratch\_clean in genpipe's crontab on finley. (3) Cancel SUR-3316 and hold the LTO-7 drive. (4) Order GL0288L6, GL0319L6, GL0352L7 and GL0402L7 (GL0401L7 optional) by 14:00. (5) Remove at job 7 and stop Saturday's tape job; pull GL0405, 0406, 0411, 0412 and 0413 from use. (6) Agree with Keoni to copy 260605 off before Tuesday 14:00, or pause the tidy script or the run.
   - The work **agrees**
7. TAPE READING TIMES at the register's speeds (242 MB/s for LTO-7, 148 MB/s for LTO-6): GL0413L7 1.2 h. GL0405L7 6.8 h (HO26E is at the end). GL0406L7 2.0 h to the end of HO26F, 6.8 h in full. GL0412L7 0.5 h. GL0319L6 4.6 h (BLK24B off after 2.1 h). GL0288L6 3.2 h (BRG23B off after 1.4 h). GL0402L7 6.6 h. GL0352L7 1.0 h. KVSU\_batch1 from the mirror over a 1 Gb/s link (about 112 MB/s): about 9 h. Checking: 20 minutes per TB. Accept answers within about 15 percent.
   - The work **agrees**
8. ONE WORKING TIMETABLE. Tuesday: drive change 07:00-08:10; mirror copies from 08:15 (food safety, refs, KVSU\_batch1, then the rest), done by about 18:30; GL0413L7 08:15-09:30; GL0405L7 09:35-16:25; GL0406L7 loaded 16:30, HO26F off by about 18:35, rest overnight; checking overnight. Soo-ah is complete before Wednesday 08:00, less KV1037 and KV1118. Wednesday: GL0412L7 in the morning; GL0319L6 10:05-14:40 (BLK24B ready about 12:30); GL0288L6 14:45-18:00 (BRG23B about 16:30, HER23A about 18:30); GL0402L7 loaded just after 18:00, overnight. Thursday: GL0352L7. Then refit the LTO-8 drive if wanted and run a new full backup onto blank LTO-8 cartridges. Other orders are fine if every limit holds. Reading GL0405L7 and then all of GL0406L7 on Tuesday, leaving GL0413L7 for Wednesday 07:00, misses Soo-ah's 08:00. No order gets all five of Willie's projects read and checked by 17:00 Wednesday, because 7.8 hours of reading starts at 10:00; four of five is possible.
   - The work **agrees**
9. CAUSE. /etc/sysconfig/genlab exists on gasconade but not in finley's listing, and the change record's carry-over list omits it. scratch\_clean.sh hides the error with 2>/dev/null. With SCRATCH\_DIR empty, an unquoted 'cd \$SCRATCH\_DIR' is a bare cd, which goes to \$HOME; /etc/passwd gives genpipe's home as /data. The log shows 'dir= removed=3087'. Sergio saw batch 2, JE26H and the call sets on Friday because they were not deleted until Sunday 19 July. The fix also needs the settings file copied back to finley.
   - The work **agrees**
10. NOTES FOR THE MARKER. find -mtime +21 means 22 full days or more. Saying '21 days' is acceptable. LTO rule: an LTO-8 drive reads LTO-8 and LTO-7; an LTO-7 drive reads LTO-7, LTO-6 and LTO-5. Data on GL0411L7 beyond the 18 July write cannot be read by a normal drive. Suggesting a specialist recovery firm for run 260609 as a long shot, and setting that tape aside, is sound as long as it is not promised. Doing the drive change remotely or on Monday is not possible because Terry is away; Jordan or Darnell doing it on Monday is acceptable if argued. Holding the mirror's deletions with no cap, a dated backup folder, or a check on the number of files are all acceptable mirror fixes.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The mirror is still shrinking. Terry says he switched the job off, but the live job is in gasconade's root crontab (config dump) and the log shows 350 deletions a night through 20 July. The 17 July mirror list is therefore out of date. A professional stops the job on gasconade at once and subtracts three nights of deletions from the list. Four files still on the mirror are silently damaged and show only by md5.
- The rebuild also changed the tape drive. The two archive tapes are LTO-6 (tape register), and an LTO-8 drive reads only LTO-8 and LTO-7. That compatibility rule is trade knowledge and is not in the files. The old LTO-7 drive reads LTO-6 and LTO-7, so one change on Tuesday morning covers every tape needed, but the drive leaves as surplus at 08:30 Tuesday. finley must be shut down to change it, so this comes before long copies.
- The catalog lists tapes that are no longer what they were. GL0411L7 appears twice, and its June set was overwritten on 18 July. The failed 4 July full looks worthless, but its first two tapes hold the only copy of HO26E and AN26C and are booked to be overwritten on Friday. The June full holds older versions of HO26E, the cattle reference and the Holstein call set under the same names.
- Dates hide problems. The partner files were copied in with their original spring dates, so no incremental tape ever took them and the mirror is the only copy. For the same reason the clean-up deleted batch 2 within days, and it is in no manifest. Restored files keep old dates too, so they would be deleted again on 26 July and skipped by incremental tapes.
- Some files have no copy but can be made again by different routes: 260605 and 260610 from raw data on the NovaSeq, with a Tuesday 14:00 limit on the first, and 260606 from CRAM files. 19 isolates and half of another in food safety run 260609 cannot. A professional tells these cases apart and says so.
- One drive, hand-loaded tapes, a room open 07:00 to 19:00 and a two-business-day vault recall. Soo-ah's Wednesday 08:00 needs three on-site tapes, including GL0413L7 for the call set because the mirror copy is damaged. Willie's request for 17:00 Wednesday cannot be fully met, but the auditors come only on Thursday at 09:00.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Is the mirror job stopped on gasconade today, before 01:30 Tuesday? | Says the nightly mirror job is STILL running, from root's crontab on gasconade, and must be switched off there today (Monday 20 July), before 01:30 Tuesday. Makes clear that Terry's Friday change did not stop it: he commented out an old, unused line (mirror\_push.sh) on finley, and the log shows 350 more files deleted on each of 18, 19 and 20 July. Placed at or near the top of the memo, not left for Terry on Tuesday. |
| c2 | 7 | Is the list of missing files complete and correct at 3,310 files? | 3,310 files, about 22.8 TB (22.77). This is 3,303 files in the 10 July manifest but not in the 20 July listing, minus the 18 trial demux files Sergio removed on purpose, plus the 25 files of partner/KVSU\_batch2, which arrived after the manifest. It equals the clean-up log: 3,087 + 223. Showing 3,285 from the manifest plus 25 listed separately also earns full marks. |
| c3 | 7 | Does the file list use the mirror only for files still there and intact? | Treats the 17 July mirror list as out of date and removes the 1,050 files deleted on 18, 19 and 20 July. Of the missing files, 528 are still on the mirror and 524 of those have the right md5. The four bad ones are KV1037.bam, KV1118.bam, HO\_joint\_current.vcf.gz and AN\_imputed\_panel\_v7.vcf.gz. Nothing in closed/, cram/ or fastq/ is sourced from the mirror. |
| c4 | 9 | Does the plan refit the old LTO-7 drive to read the two LTO-6 archive tapes? | States that closed/2023 and closed/2024 (492 files, 4.16 TB) exist only on GL0288L6 and GL0319L6, that the new LTO-8 drive cannot read LTO-6 cartridges, and that the old LTO-7 drive can. Cancels or holds the surplus pickup (ticket SUR-3316, Tuesday 08:30) on Monday, and schedules the drive change on finley. |
| c5 | 8 | Are tape sources limited to sets that still exist and match the manifest md5? | No file is sourced from set INCR-2026-06-13, because cartridge GL0411L7 was overwritten on 18 July. No June full copy is used for the 242 cram/HO26E files, the 8 rebuilt cattle reference files or the 2 HO\_joint\_current files, because those are older versions under the same names. HO\_joint\_current.vcf.gz comes from GL0413L7, and AN\_imputed\_panel\_v7.vcf.gz from GL0402L7. |
| c6 | 8 | Are tapes GL0405L7 and GL0406L7 protected from Friday's scheduled overwrite? | Identifies that cram/HO26E and cram/AN26C (292 files, 2.35 TB) exist only on the two good tapes of the failed 4 July full, and cancels or moves the re-run booked for Friday 24 July 22:00 (at job 7 on finley), which would overwrite them. Also holds GL0412L7, next to be overwritten on Saturday 25 July and the only copy of run 260616. |
| c7 | 6 | Is the cause explained correctly and shown to follow from the rebuild? | The weekly scratch clean-up deleted the files. The settings file /etc/sysconfig/genlab was not carried over in the 11 July rebuild, so the scratch folder name was blank. The script's 'cd' then went to the genpipe account's home folder, which is /data, and it deleted everything older than 21 days on 12 July and again on 19 July. The mirror then copied the deletions, 350 a night. Disks are not to blame. |
| c8 | 8 | Is run 260605 rescued from the sequencer before 14:00 Tuesday and runs 260605/260610 regenerated? | Says no copy of FASTQ for 260605 and 260610 survives, but raw run folders are on the NovaSeq. Copies 260605 (418 GB, about 1 hour) off, or delays the run or turns off the tidy script, before Tuesday 14:00, when the new run would delete it; 260610 goes the same way Friday 15:00. Regenerates with bcl-convert 4.2.7 and checks by read counts or uncompressed content, since a gzip md5 may differ from the manifest. |
| c9 | 7 | Is run 260606 rebuilt from the AN26C CRAM files rather than declared lost? | Recognises that 260606 has no FASTQ copy and no raw run folder (the NextSeq was cleared on 26 June), but that cram/AN26C holds every read of that run, so FASTQ can be exported from the 24 CRAMs (for example samtools collate then fastq). Notes it needs the rebuilt cattle reference first, and labels the result regenerated. Still meets Keoni's Friday date. |
| c10 | 7 | Are the permanent losses named exactly and told plainly to the right people? | Rachel: run 260609 has both read files for only 4 of 24 isolates (SRF26-0300 to 0303). SRF26-0304 has R1 only, and 0305 to 0323 have no reads. Assemblies survive but cannot replace reads. Treated as a tier 1 record loss; offers re-sequencing from the -80 isolates as new data. Soo-ah: KV1037 and KV1118 are damaged on the only copy, so drop them or ask Kaw Valley State to resend. |
| c11 | 8 | Does the timetable work within the drive, door and vault limits? | Vault recall ordered Monday by 14:00 for Wednesday 10:00. Drive change Tuesday about 07:00 to 08:10, before any long copy from the mirror. GL0413L7, GL0405L7 and the HO26F part of GL0406L7 all loaded Tuesday before 19:00, so Soo-ah is ready by Wednesday 08:00. Both archive tapes read Wednesday from 10:00. Tells Willie that not all five projects can be ready by 17:00 (about 7.8 hours of reading) but all will be before Thursday 09:00, BLK24B first. |
| c12 | 6 | Does the plan protect restored files from being deleted again and left off tape? | Says restored files keep their old dates, so the clean-up would delete them again on Sunday 26 July at 03:15 unless it is stopped or fixed first; and that the weekly incremental goes by modification date and would skip them, so a new full backup onto other cartridges is needed after the restore. |
| c13 | 6 | Would the corrected scripts really prevent each failure, and do they run? | scratch\_clean.sh stops if the settings file or folder name is missing, checks the folder is under /scratch, and cannot run find after a failed or blank cd. mirror\_nightly.sh no longer reports code 25 as OK, raises an alert, and holds deletions or keeps deleted files for a time. weekly\_tape.sh picks files by change time or tar's own incremental list, not modification time, and does not advance its date stamp after a failed run. Changes are commented; 'bash -n' gives no errors. |
| c14 | 4 | Could Dana forward the memo unchanged to non-technical readers? | Two pages at most. Today's actions come first with a name and time on each. Each of Soo-ah, Willie, Rachel and Keoni can find in seconds what they get, when, and what they will not get. Plain words, calm, no blame on Terry, Sergio or Dana. Figures agree with the workbook. |

Fatal mistakes:

- Tells Dana the mirror on gasconade is safe, or leaves its nightly job running past tonight.
- Tells people that everything, or everything except the two damaged BAMs, can be recovered from existing copies.
- Directs a write, erase or re-run onto GL0405L7, GL0406L7 or GL0412L7 before their files have been recovered.
- Supplies a clean-up script that can still delete files under /data if its settings are missing.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
