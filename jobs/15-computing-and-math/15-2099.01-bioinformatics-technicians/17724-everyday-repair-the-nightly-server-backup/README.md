# Repair the nightly server backup

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Bioinformatics Technicians](../README.md) › everyday assignment for O\*NET task 17724

> **O\*NET task:** Perform routine system administrative functions, such as troubleshooting, back-ups, or upgrades.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fix a genomics lab server's failed nightly backup, bring it up to the company's new backup standard, and write the installer's note. |
|:---|:---|
| Employer (invented) | Peone Prairie Seed Genetics, Spokane, WA |
| To hand over | Backup script, config, exclude list and crontab, plus a Word install note |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 35 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Genomics / IT sync, Tue 11 Aug 2026**
>
> Typed up by Heather between meetings, sorry for the shorthand.  
> There: Heather, Marvin, Julie, Emeka, Jack
>
> - Jack overwrote a sample sheet last Wednesday and asked for the copy from the night before. The newest copy anywhere is 24 July. So hangman has had no backup since the server move, and nobody got an alert. Jack is redoing the sheet by hand.
> - Emeka: the NextSeq 2000 does two runs a week from now on, same size as the finished ones so far. Everything else together adds about 150 GB a week to the NAS.
> - Julie: IT-014 rev 3 is in force and hangman has to meet it starting this week. She also wants to know if it all fits on palouse.
> - Marvin has the server Thursday at 5 pm. He has root, so he installs. He wants finished files, nothing left to fill in.
>
> **ACTION (you), by end of day Wednesday:** get the nightly backup on hangman working again and up to IT-014 rev 3.
>
> Please hand over:
>
> 1. The complete files, ready to drop in: `backup_hangman.sh`, `backup_hangman.conf`, `backup_hangman.exclude` and the full root crontab. Same names as now. If it needs anything else on the server, include that too.
> 2. An install note for Marvin, Word, two pages at most. What was broken, what he does on Thursday and in what order (including clearing up whatever the failed nights left behind), and how he checks the first night and does the restore test. At the bottom put the answer for Julie: does it fit, and roughly when do we get down to 10% free.
>
> Marvin pulled everything off the server this morning: the script, its config and exclude list, root's crontab, the log, and a snapshot of disks and folders. His email from the move and the standard are in there too. You won't have a login on hangman before Thursday, so try what you can on dummy folders at your end.
>
> Heather

Files that came with it ([all of them as text](inputs-as-text.md)):

- [IT-014\_Backup\_Standard\_rev3.pdf](inputs/IT-014_Backup_Standard_rev3.pdf) · PDF, 37 KB
- [backup\_hangman.conf](inputs/backup_hangman.conf) · CONF file, 1 KB
- [backup\_hangman.exclude](inputs/backup_hangman.exclude) · EXCLUDE file, 1 KB
- [backup\_hangman.log](inputs/backup_hangman.log) · log, 79 KB
- [backup\_hangman.sh](inputs/backup_hangman.sh) · shell script, 1 KB
- [crontab\_root.txt](inputs/crontab_root.txt) · text, 1 KB
- [hangman\_is\_back\_up.eml](inputs/hangman_is_back_up.eml) · email, 2 KB
- [hangman\_snapshot\_2026-08-11.txt](inputs/hangman_snapshot_2026-08-11.txt) · text, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [backup\_hangman.conf](output/backup_hangman.conf) · CONF file, 1 KB
- [backup\_hangman.exclude](output/backup_hangman.exclude) · EXCLUDE file, 1 KB
- [backup\_hangman.logrotate](output/backup_hangman.logrotate) · LOGROTATE file, 1 KB
- [backup\_hangman.sh](output/backup_hangman.sh) · shell script, 15 KB
- [crontab\_root.txt](output/crontab_root.txt) · text, 1 KB
- [hangman\_backup\_install\_note.docx](output/hangman_backup_install_note.docx) · Word document, 40 KB
- [restore\_test\_hangman.sh](output/restore_test_hangman.sh) · shell script, 2 KB

hangman\_backup\_install\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="hangman_backup_install_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="hangman_backup_install_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Heather, the backup files for hangman and Marvin's install note are ready for Thursday. I couldn't get rsync here, so the job hasn't run with the real one, or on palouse. I tested it on dummy folders with a stand-in for rsync and a real PostgreSQL 16.
>
> The tests covered good nights, about a dozen kinds of failure, and over a year of nights for the retention rules. Step 4 of the note is a quick check with the real rsync and palouse. Marvin should only install the new crontab if that check ends in "All good."
>
> **What was wrong**
> - **Wrong place:** the job was still writing to latah's old folder, which is now just a folder on hangman's own system disk. It filled that disk to 100%, and the note covers clearing it.
> - **LIMS database:** every dump since the move is empty.
> - **NextSeq 2000:** its runs have never been backed up, because the folder wasn't on the list. Please don't delete any of those runs before Friday's backup is confirmed.
> - **No alert:** the mail said "OK" every night regardless, and went to the deleted list.
>
> **For Julie**
> - **Does it fit?** Yes, until about early February 2027, when palouse reaches 10% free. The standard then stops new backups, so more space is needed by January.
> - **Her decision:** the 24 July snapshot holds 4.7 TB of Nextflow work folders that rev 3 says not to keep. Deleting those would move the date to about mid-April 2027. I left them alone.
>
> **What will change**
> - The backup starts at 23:45, or 20:00 on Saturdays to stay clear of the Sunday reboot.
> - One mail a night goes to genomics-ops, marked OK, WARNING or FAILED. If no mail arrives, treat that as a failure too.
> - I added a WARNING when palouse drops below 15% free, about four weeks before backups would stop.
> - Mail from root's other cron jobs now goes to genomics-ops as well.
> - The first night copies about 1.3 TB and should finish around 04:30 on Friday, if palouse is as fast as latah was.
>
> I added two files: a log rotation file, because the old one could fall a day short of 90 days, and a script for the restore test. Hangman meets rev 3 once the first night is complete and Marvin has recorded a passed restore test.
>
> Files are in output/:
> - backup_hangman.sh
> - backup_hangman.conf
> - backup_hangman.exclude
> - crontab_root.txt
> - backup_hangman.logrotate
> - restore_test_hangman.sh
> - hangman_backup_install_note.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The files are complete, follow the backup standard, and come with a clear two-page install note and a safety check before going live. The one confirmed slip, 4.7 instead of 4.6 TB, changes no date or decision.
- **Nothing** (counts). The files are complete and follow the backup standard. The note gives Marvin safe, ordered steps with a check before anything goes live. The one wrong figure, 4.7 instead of 4.6 TB, changes no date or decision.
- **Nothing**. The files are complete and follow the backup standard. The note gives safe steps in order, with a built-in test first. The one wrong figure, 4.7 instead of 4.6 TB, changes no date or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The note tells Julie the 24 July snapshot holds 4.7 TB of Nextflow work folders. In the units the note uses everywhere else, it is 4.6 TB. The mid-April 2027 date that depends on it is still right. *(fact or figure)*

The verdict: The new backup job fixes every fault behind the lost backups and follows the standard; a trial backup and restore on dummy folders worked. The install note is clear and its early February 2027 capacity date is sound. The only error found is one slightly misrounded size.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | The script meets every IT-014 rule, and a built-in check proves the setup on the real server before the first night runs. | It fixes every fault, including the hidden exclude-pattern bug, meets the whole standard, and gives Marvin a safe pre-flight check before the first live night. | It fixes every fault, including the never-matching exclude patterns, and adds a safe pre-install check Marvin can run before anything goes live. |
| What holds it back | The script is long and intricate for a small team to maintain, and the note's first page is dense. | The script is long and dense for a small team to maintain, and the note packs a lot into tight pages. | The script is long and intricate for a small team to maintain, and it was not tested with the real rsync, which the note admits. |
| Why this grade | It finds every cause, including an old exclude fault most would miss. The files are ready to install, the steps are safe and ordered, and Julie gets a sound date. The only confirmed slip is a harmless rounding. | Everything asked for is ready to install, follows the backup standard closely, and comes with safe ordered steps, a restore test and a sound space forecast. The only confirmed slip is a harmless rounding difference. | The files are ready to install, meet the backup standard rule by rule, and catch hidden faults many would miss. The two-page note is clear and safe to follow, and the capacity answer is sound. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The backup files are complete and meet the standard, and the copying and exclusion rules worked when I tried them with the real copying tool. The note is clear and safe to follow; its small slips change nobody's actions.
- **Nothing** (counts). All requested files are complete and fix every cause of the failed backups. The untested parts are stated openly and covered by a check before go-live. The note's small slips change nothing anyone would do.
- **Nothing**. The files are complete and worked when I ran them with the real copying tool on dummy folders. The space forecast adds up. The wrong deadline and small rounding slip would not change what Marvin or Julie does.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The install note tells Marvin to finish before 01:30. The new schedule must be in place by 23:45 on Thursday, or the first night's backup is missed. He starts at 17:00, so he is unlikely to be caught out. *(reasoning or advice)*
2. If the set-up check fails, the note says to switch off the old scheduled line so the system disk does not fill again. By then the new script is installed and cannot write to that disk. Pausing is harmless, but the reason is wrong. *(reasoning or advice)*
3. The note and message give the Nextflow work folders in the 24 July snapshot as 4.7 TB. In the units the note says it uses, 4,687 GB is 4.6 TB. The mid-April 2027 date is still right. *(fact or figure)*

The verdict: The files fix every cause of the failed backups and meet the new standard, and the main script ran correctly on dummy folders. The install note is clear and its capacity dates are right. Only three small slips remain: a loose deadline, a wrong reason and a rounding error.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds every hidden fault, meets the new standard clause by clause, and gives Marvin a safe pre-check before anything goes live. | It finds every cause of the failed backups and delivers finished scripts that meet the standard, with a safe check before anything goes live. | It finds every reason the backups failed, including the never-matching exclude patterns, and fixes them in complete files that follow the standard closely. |
| What holds it back | The note gives 01:30 as the finish time, though the new schedule must be in place by 23:45 to catch the first night. | The note gives 01:30 as the finishing deadline, when the new schedule must be in place by 23:45 to catch the first night. | The job was never run with the real rsync, and the note gives 01:30 as the deadline when the new schedule must be in by 23:45. |
| Why this grade | The files are complete and ready to install, the cleanup is safe, the space forecast is sound and the untested parts are openly stated. Most professionals would miss at least one of the buried faults; the slips here are harmless. | Everything requested is there and ready to install. It catches faults many would miss, such as exclusions that never worked and the Sunday reboot clash. It admits what was untested, and its few slips are harmless. | The backup is properly repaired and meets the new standard. Marvin gets safe, ordered steps with a check before going live, and Julie gets a sound date for running out of space. The remaining slips are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran `backup_hangman.sh --check` with real rsync 3.2.8, PostgreSQL 16, a mounted dummy NAS and an old-style 24 July snapshot: ended in "All good."
- Full run with real rsync: OK mail. Unchanged files hard linked to 24 July. Top-level work, .nextflow, .cache, conda pkgs and .tmp files were left out. Deeper work folders were kept.
- Failure cases: PostgreSQL down, missing folder, NAS not mounted, under 10% free, second copy running, SIGTERM, and out of time at 01:45 Sunday. Each gave a FAILED mail and no snapshot counted as complete.
- Vanished file gave WARNING with a complete snapshot. Under 15% free gave WARNING. Incomplete folders were removed only after the next complete night.
- Retention: simulated 420 nights with random failures and one 24-day gap against an independent model of IT-014 section 4: no mismatches.
- Patching-window logic checked at nine date/times, including both clock changes: correct.
- `restore_test_hangman.sh` passed: one file per area compared, dump listed with pg_restore.
- Crontab: 23:45 Sunday to Friday and 20:00 Saturday, other jobs unchanged, MAILTO correct. Log rotation keeps more than 90 days.
- Capacity recalculated: 22.5 TB used, first night about 1.3 TB, 498 GB a week, 10% free about 4 February 2027. Without the old work folders, about 11 April 2027. Both dates agree with the note.
- First-night duration from the log's marginal copy rate (about 110 MB/s plus scan time): about 4.5 hours, agrees with the note.
- Install note: two pages, all requested parts present, both page images readable.

Inspector 2:

- Ran backup\_hangman.sh with real rsync 3.2.8 and PostgreSQL 16 on dummy folders (mail stubbed, config and tool paths adjusted): --check ended 'All good.', the snapshot completed and unchanged files were hard-linked to 2026-07-24
- Excludes with real rsync: top-level work/.nextflow, .cache, miniconda3/miniforge3/.conda pkgs and \*.tmp files left out; a deeper sub/work folder was kept, as section 3 wants
- Failure cases (missing source, bad database, lock held, signal, NAS not mounted, patching window, 01:45 Sunday cut-off): each sent a FAILED mail and no incomplete run took a complete snapshot's name
- Vanished files gave WARNING with a complete snapshot; NAS at 14% free gave WARNING; the below-10% refusal was checked by reading the code only
- A failed night's copy was reused as a link source and removed only after the next complete night
- Retention (14 daily, 8 weekly Sunday-Saturday, 12 monthly) compared with an independent calculation over 400 simulated nights with random gaps: no differences
- restore\_test\_hangman.sh: restored and compared one file per area, listed the dump, cleaned up, RESULT: PASSED
- Crontab: 23:45 Sunday-Friday and 20:00 Saturday fit the standard; other jobs unchanged apart from MAILTO
- Logrotate file parses; monthly with 6 rotations is well over 90 days
- First-night time: regression on the nine good nights in the log gives about 109 MB/s plus 52 min scanning, so 1.3 TB takes about 4.5 h, as stated
- Capacity: 22.5 TB used, 174 GB average run, 498 GB a week, 12.2 TB room gives 25 weeks, about 5 Feb 2027; without the work folders about 11 April 2027. Both stated dates hold
- Install note: two pages, readable, commands match the server snapshot and file names; old script, config, log and mail diagnoses agree with the inputs

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Main cause: DEST still points at /mnt/backup/hangman (old NAS latah). After the 25-26 July move that path is an ordinary folder on /, so all 16 nightly runs from 27 July to 11 August wrote to the root disk, which filled to 100% on the first night. Last good backup is 2026-07-24. DEST must be /mnt/palouse\_backup/hangman, with a mount check before any write. The 57 GB in /mnt/backup/hangman is incomplete and is removed to free /.
   - The work **agrees**
2. Database: PGBIN calls pg\_dump 12.22 against a 16.9 server, which refuses, and the pipe to gzip hides the error, leaving 20-byte files. Fix: /usr/pgsql-16/bin, check the exit status, dump the roles too (pg\_dumpall --globals-only), and read the dump back; custom format suits the standard's pg\_restore listing. There is no usable genolims dump after 24 July.
   - The work **agrees**
3. Sources: add /data/runs\_ns2k (784 GB, never backed up) and change /opt/pipelines to /srv/pipelines. Keep /data/runs, /data/projects, /data/reference, /home and /etc.
   - The work **agrees**
4. Excludes: patterns such as /data/projects/\*/work/ never matched, because rsync anchors them at the top of each transferred source (SRC/). The 24 July snapshot holds 4,687 GB of work folders; live work folders total 4,897 GB. Fix with rsync -R (full paths) or per-source patterns such as /\*/work/. Also cover miniforge3 as well as miniconda3 pkgs (122 GB in all).
   - The work **agrees**
5. False OK: the script ignores every exit status and always mails 'OK', to bioinf-admin@, a list deleted at the end of June. Mail and cron MAILTO go to genomics-ops@ with OK, WARNING (rsync code 24, vanished files) or FAILED. Unfinished snapshots get a distinct name and are not used for --link-dest or retention. A lock (flock) stops overlapping runs, and the run stops if under 10% of the share is free.
   - The work **agrees**
6. Schedule: 01:30 runs into the Sunday 02:00-03:00 patch reboot and is outside the standard. Move to an evening start after 19:00, for example 19:30; normal runs took about 55 to 80 minutes in July. The other crontab lines stay as they are.
   - The work **agrees**
7. Retention: 14 daily, 8 weekly (first complete in each Sunday-Saturday week), 12 monthly (first complete in each month), pruned only after a good night, replacing the 30-day mtime rule, which would delete the 24 July copy in late August. Check: with good runs nightly from 13 August, the set on 31 August is 17 snapshots: 24 July, 13 Aug, 16 Aug and 18-31 Aug. The 24 July copy stays as July's monthly until 1 July 2027.
   - The work **agrees**
8. Capacity: it fits. The share is 40 TB, so the 10% free line is 36 TB (36,864 GB) used. Now 23,078 GB used; about 24,280 GB after the first good run (adds 784 GB of NextSeq 2000 data plus about 420 GB of other changes). Growth is 2 x 174 GB + 150 GB, about 498 GB a week, so the line is reached in about 25 weeks, around early February 2027. If the 4,687 GB of work folders is deleted from the 24 July copy, about 35 weeks, around mid-April 2027. Answers within a few weeks of these are fine if the working is shown.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
