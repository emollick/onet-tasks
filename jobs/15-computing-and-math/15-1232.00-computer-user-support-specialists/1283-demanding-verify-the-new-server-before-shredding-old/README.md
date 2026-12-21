# Verify the new server before shredding old drives

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer User Support Specialists](../README.md) › demanding assignment for O\*NET task 1283

> **O\*NET task:** Enter commands and observe system functioning to verify correct operations and detect errors.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read two servers' check results, file lists and logs, decide whether the old server can be destroyed Friday, and write the commands that fix what is wrong. |
|:---|:---|
| Employer (invented) | Pearl & Duane Reporting, Inc. (court reporting, nine people), New York, NY |
| To hand over | Word memo of up to two pages, Excel workbook, and a command sheet in Word or plain text |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 20) |
| Left for a person after the AI | **25 minutes**, so 97.9% of a person's time is saved (three judges: 19 minutes, 25 minutes, 28 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ebony Warren <ebony.warren@pearlduane.com>  
> **To:** Tuan Thompson <tuan.thompson@pearlduane.com>  
> **Cc:** Emeka Guerrero <emeka.guerrero@pearlduane.com>  
> **Date:** Wednesday, March 18, 2026, 8:41 AM  
> **Subject:** Old server, yes or no for Friday
>
> Tuan,
>
> Harborline comes for PDR-FS1 Friday at 10. Once those drives are shredded they're gone, so I want an answer from you first: does it go or not?
>
> Emeka moved us to PDR-FS2 the weekend of the 7th and tells me it passed. Last night and this morning he ran the checks on both servers and the PCs, saved everything that came back, and made a list of every file on each box. It's all in the folder, with the copy logs, the cutover plan, the access list, our delivery checksum log and the Harborline order. Go through all of it.
>
> Three things, by noon tomorrow:
>
> 1. **Memo to me. Word, two pages at most.** Yes or no on Friday and why, what has to happen and in what order, and when the old server can go if it isn't Friday. I'm not technical. Tell me what's working too, so I know what not to worry about.
>
> 2. **Excel workbook.** Account for every file on both servers. Anything somebody has to do something about gets its own row: where it is, what's the matter, which copy is the good one, how you know, what to do with it. The rest can be counts, but they have to add up. On a second sheet, list the checks Emeka ran on the servers and PCs, what came back, and what it means.
>
> 3. **Command sheet for Emeka. Word or plain text.** The exact commands, in order, which machine to run each one on, what he should see if it worked, and where to stop if he doesn't. He has admin on everything and will type it in as written, so it has to be right as it stands. He can start when you send it. People are working until 6 both days, so mark anything that has to wait until they've gone.
>
> You're at the Albany arbitration until Friday, so work from what's in the folder. If something can't be settled from there, say so and tell Emeka how to settle it.
>
> It's been quiet since the move. The only grumble is Olivia saying the copier loses her scans, and she's been saying that for a year.
>
> Ebony

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Access list and devices.xlsx](inputs/Access%20list%20and%20devices.xlsx) · Excel workbook, 7 KB
- [PDR-FS1\_manifest.csv](inputs/PDR-FS1_manifest.csv) · CSV table, 799 KB
- [PDR-FS2\_manifest.csv](inputs/PDR-FS2_manifest.csv) · CSV table, 757 KB
- [Server cutover plan.docx](inputs/Server%20cutover%20plan.docx) · Word document, 37 KB
- [Shredding work order HMD-26-03318.pdf](inputs/Shredding%20work%20order%20HMD-26-03318.pdf) · PDF, 3 KB
- [console\_PDR-FS1.txt](inputs/console_PDR-FS1.txt) · text, 6 KB
- [console\_PDR-FS2.txt](inputs/console_PDR-FS2.txt) · text, 16 KB
- [delivery\_checksums.csv](inputs/delivery_checksums.csv) · CSV table, 140 KB
- [event\_logs\_both\_servers.csv](inputs/event_logs_both_servers.csv) · CSV table, 110 KB
- [robocopy\_final.log](inputs/robocopy_final.log) · log, 56 KB
- [robocopy\_seed.log](inputs/robocopy_seed.log) · log, 259 KB
- [workstation\_checks.txt](inputs/workstation_checks.txt) · text, 20 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Command sheet for Emeka.docx](output/Command%20sheet%20for%20Emeka.docx) · Word document, 58 KB
- [Memo to Ebony.docx](output/Memo%20to%20Ebony.docx) · Word document, 40 KB
- [Server file accounting.xlsx](output/Server%20file%20accounting.xlsx) · Excel workbook, 43 KB

Command sheet for Emeka.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Command sheet for Emeka.docx, page 1" width="300"></a>

Memo to Ebony.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Memo to Ebony.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Ebony,
>
> **No, the old server can't go on Friday.** Aim for Friday, April 3. I've done the memo (two pages), the workbook and Emeka's command sheet.
>
> **Please do these first:**
> - **Harborline:** have Olivia email them before 4:00 PM Thursday to move the visit to April 3. After that you owe \$225. April 3 is Good Friday, so someone has to be in at 10.
> - **Emeka:** send him the command sheet today. His first jobs are stopping the backup from deleting older copies at 1:00 AM tonight, and locking Payroll and the attorneys'-eyes-only jobs. Both have been open to all staff since March 7.
> - **Protective orders:** decide whether counsel on 25-0207 and 25-0318 need to be told those jobs were open.
>
> **Why not Friday:**
> - Carl's four newest video jobs and every copier scan since March 9 are only on the old server. Olivia is right about those scans.
> - The sealed folder never came across. Sharon has to copy it herself, because the court order bars Emeka.
> - 17 transcript files on the new server are damaged. The good copies are on the old one.
> - Every PC still gets online through the old server.
> - The old server's drives are failing, so the copying starts today.
>
> **The workbook adds up** to both of Emeka's lists: 4,625 files on the old server and 4,387 on the new. The sealed folder is on neither list, so it isn't counted.
>
> **Before you rely on these:**
> - I couldn't run the commands on your servers. I checked the file paths and expected counts against Emeka's lists. Each step says what he should see and where to stop.
> - The records don't say who posts billing or keeps the calendar. I put Olivia down for both, so correct that if it's someone else.
> - I can't tell whether anyone opened Payroll or the restricted jobs. The command sheet has Emeka check whether the server kept a record.
> - Four older files were already damaged on both servers before the move. If the oldest backup doesn't have good copies, you'll need to ask the clients for theirs or make them again.
>
> Files are in output/:
> - Memo to Ebony.docx
> - Server file accounting.xlsx
> - Command sheet for Emeka.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **19 minutes**. The answer, file accounting and plan are sound. But Emeka types the commands exactly as written, and one stop instruction would halt the most urgent rescue. Two smaller gaps also need closing before he starts.
  - Change both video copy previews (steps A4 and B6) to hide folder names, so Emeka is not wrongly told to stop rescuing Carl's only copies. (6 minutes)
  - Tell Carl to stay Wednesday evening, with his files closed, for the switch to the new server, and correct the memo and command sheet that send him home. (5 minutes)
  - Warn that eight copier scans from March 9 to 11 may be damaged, and name someone to open each one, in the workbook and Thursday's checks. (8 minutes)
- **25 minutes** (counts). The answer, the file accounting and the repair plan are sound. But Emeka types the commands exactly as written, and one stop warning would wrongly halt the most urgent rescue. Two short instructions are also missing.
  - Change both video copy previews so they hide folder names and show full file paths; otherwise Emeka's stop warning always triggers and Carl's only copies stay unrescued. (10 minutes)
  - Tell Carl in the command sheet and memo to close his files at 6 on Wednesday but stay to sign in and test his video drive. (6 minutes)
  - Add a warning and a task for someone to open the eight copier scans from March 9 to 11, which were on the old server when it lost data. (9 minutes)
- **28 minutes**. The decision, file counts and order of work are sound. But Emeka types the commands exactly as written, and one stop rule would wrongly halt the most urgent copy. Three short corrections make it safe to send.
  - In both video copy steps, hide folder names in the preview and reword the stop rule, so Emeka does not halt the rescue of Carl's only copies. (10 minutes)
  - Say in the command sheet and memo that Carl must close his files by 6 on Wednesday but stay to sign in and test his video drive. (8 minutes)
  - Warn in the workbook that eight copier scans from March 9 to 11 may be damaged, and add a step asking someone to open each one. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The video copy steps tell Emeka to stop if the preview lists anything under three named jobs. The command always prints every folder, so those jobs will always appear. Read literally, he halts the urgent rescue of Carl's only copies. The preview should hide folder lines. *(does not work)*
2. The sheet and memo say Carl must be off by Wednesday evening, yet one step that night needs him signed in and opening a project. Nobody is told to ask him to stay, so his move to the new server could stall. *(missing)*
3. Eight copier scans from March 9 to 11 sat on the old server when its drives lost data on March 12. The workbook gives no warning and asks nobody to open them, although it does for Carl's videos from the same days. *(missing)*

Slips that would do no harm:

1. The command sheet says both backups it restores from were taken before anything was damaged on the new server. The March 7 one came after the March 5 power loss. It is still good, because it is a backup of the old server. *(fact or figure)*

The verdict: The decision to keep the old server is right, the file counts add up, and the repair plan is thorough. The main fault is a stop instruction in the video copy steps that will always trigger and could halt an urgent rescue.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds nearly every hidden danger in the records, accounts for every listed file, and turns that into a safe, ordered repair plan. | It finds nearly every hidden problem in the evidence and turns each into an ordered, checked fix with clear stop points and undo steps. | It finds nearly every hidden danger in the move and turns each into a dated, ordered fix, with every file accounted for. |
| What holds it back | The stop rule on the urgent video copy will trigger on harmless folder lines, so Emeka could halt and phone before rescuing Carl's only copies. | The urgent video step has a stop rule that folder lines in the preview could trip, stalling the rescue until Emeka calls. | The stop rule on the urgent video copy would trigger falsely, so Emeka may halt and phone before rescuing Carl's only copies. |
| Why this grade | The answer is right, the counts balance, and it catches lost scans, exposed payroll, damaged files and expiring backups that most would partly miss. The faulty stop rule and missed warnings cost a phone call, not data. | The answer is right, every listed file is accounted for, and serious hidden risks are caught and fixed in safe order. The flaws could cause a phone call or delay, not data loss; most professionals would miss more. | The answer is right, the memo is plain, and the file counts add up. The commands cover problems most technicians would miss. The false stop and the unwarned scans are real faults, but a phone call fixes them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared both manifests by path, hash, size and UTC-adjusted time: 4,625 and 4,387 files. The workbook's groups (4,172 / 40 / 98 / 36 / 216 / 34) and its per-file rows, bytes and dates all agree.
- Checked both servers against delivery\_checksums.csv: 17 transcript files bad on the new server, 9 videos bad on the old (6 proven by the log), 4 damaged on both, and 837 matches. All as stated.
- Read the robocopy logs: 4 files failed as in use, \_SEALED was denied, 2 extras were purged and Archive subfolders were skipped. All are covered correctly.
- Checked the backup retention sums: the March 5, 6 and 7 snapshots expire on March 19, 20 and 21. The edits to offsite.cmd and the expected 11 and 15 snapshots are right.
- Simulated the C2 comparison after all the copies: 14 files left, the same 14 the sheet names.
- Checked the expected copy counts in A4 (32 files, about 100 GB), A6 (19), B2 check (55 and 3), B3 (13/4/13/4) and B4 (14/9/8/1/1/1). All correct.
- Checked the Checks sheet against the console, workstation and event log files. Findings on SYSVOL, DHCP authorisation, DNS, clock, drive failures and Carl's V: drive are correct.
- Checked the Harborline terms, the April 3 and April 17 runs, the \$225 charge and the Good Friday date. All correct.
- Read the DFSR, DHCP, DNS, time and demotion commands for syntax and order. No error I could show; not run on live servers.
- Looked at the memo pages, all 14 command sheet pages and the first workbook page. The memo is two pages and nothing is cut off or overlapping.
- Compared the A4 and B6 STOP tests with what robocopy prints in Emeka's own log. They do not work as written.

Inspector 2:

- Rebuilt the file comparison from both manifests (UTC converted to New York time). All 4,625 and 4,387 files and both byte totals reconcile to the workbook, and every itemised row's hash, size and date matches.
- Recounted the groups: 4,172 identical, 40 edited since the move, 98 new, 36 moved to Closed, 216 Archive, 34 scrap, 38 nested Archive files, 17 damaged on the new server, 9 damaged on the old. All agree.
- Checked every delivery-log hash against both servers. The 837 matches, the 4 files damaged on both servers and the 3 .txt files changed after delivery are all right.
- Read both robocopy logs. The power cut at 7:13 PM, the four locked files, the \_SEALED access denial and the two extras removed are all reported correctly.
- Checked the event logs (RAID failure and punctures, DFSR 4012/4614, DHCP 1046, clock) against the Checks sheet. Counts, dates and meanings agree.
- Worked out the backup expiry: the March 7 snapshot would go at 1 AM Saturday, March 21, as the memo says. The 11 and 15 snapshot counts and the 1.88 TiB estimate also hold.
- Checked Harborline's terms, the \$225 charge, the 4 PM cut-off, the April 3 and 17 runs, and that April 3 is Good Friday. All correct.
- Read every command for syntax, shell, paths and expected counts (32, 19, 13/4/13/4, 14/9/8/1/1/1, 55 and 3, 14). No command errors found by reading; none could be run on the servers.
- Compared permissions in A3 and A7 with the access list. They match, including no admins on \_SEALED.
- Looked at both memo pages, the command sheet from page 7 on plus page 3, and the first workbook page. The memo fits two pages and nothing overlaps or is cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DECISION: No. Cancel or move the Harborline visit by 4:00 PM Thursday March 19 (\$225 if later). Next runs are April 3 and April 17. April 3 is realistic if the repairs are done this week and the old server then stays switched off for a trial of about a week or more (address leases last 8 days, so some faults would only show after that). Letting Harborline take the empty chassis is acceptable only if every drive is held back, but the drives need the server's RAID controller to be read, so keeping the whole machine is better.
   - The work **agrees**
2. FILE COUNTS. Old server list: 4,625 files. New server list: 4,387. Old-server times are New York local time and new-server times are UTC, so they must be converted (5 hours before March 8, 4 hours after, and likewise for past summers). Video moved from D:\Shares\Video to E:\Video, so paths must be matched up.<br>Same path on both: 4,253. Of these, 4,179 have identical contents (including the 4 damaged on both) and 74 differ.<br>The 74: 26 with same size and date but different contents; 41 ordinary edits on the new server since the move; 4 two-sided files; 2 .prproj files newer on the old server (0105\_Dragomir.prproj, 0106\_Orlov.prproj); 1 stale file where the old server is right (26-0105 0105\_Dragomir\_errata.docx, in use during the final copy).<br>On the old server but not at the same path on the new: 372 = 216 top-level Archive (meant to stay) + 34 junk (26 Thumbs.db, 3 lock files, 5 .tmp) + 38 in nested Archive folders + 23 new Carl video files + 19 scans + 1 never copied because it was open (26-0091 0091\_Klinger\_day2.sgngl) + 5 copied and later deleted on the new server + 36 moved.<br>On the new server only: 134 = 36 moved (jobs 24-0098 and 24-0033, now under Transcripts\Closed, same contents) + 98 new since the move.<br>The 5 deleted files: 0040\_Nakagawa\_rough.txt, 0046\_Jankowski\_rough.txt, 0053\_Ivanova\_rough.txt, 0067\_Zelenko\_rough.txt, and 26-0074 Exhibits\Ex 001.pdf. They were copied on March 5 and are gone now. Someone removed them, probably on purpose for the rough drafts. Ask, and keep the old copies meanwhile.<br>Rows needing action or a decision: 123 (38 + 23 + 19 + 2 + 1 + 1 + 17 + 9 + 4 + 4 + 5), plus the sealed folder. A worker may reasonably list the 9 good videos as 'no copy, confirm only'.
   - The work **agrees**
3. THE 26. Old copy good (17): job 24-0127 Lachman v. Nakagawa, 13 files (0127\_Delacroix .pdf, .ptx, .sgngl, .txt, \_audio.wav, \_cond.pdf, \_errata.docx, \_rough.txt, and Exhibits Ex 001 to 005); job 24-0132 Jeffers v. Hargrove, 4 files (0132\_Moriarty .pdf, .ptx, .sgngl, .txt). Seven match the delivery log on the old server. The other ten sit in the same unbroken run just before the power loss. New copy good (9): 25-0143 (0143\_Adeyemi\_T01.mp4, \_T02.mp4, raw C3602.MXF), 25-0147 (0147\_Ivanova\_T01.mp4, \_T02.mp4, raw C1202.MXF), 25-0159 (0159\_Lachman\_T01.mp4, \_T02.mp4, raw C4202.MXF). The six .mp4 files match the delivery log on the new server. The three .MXF files have no logged checksum: the new copy is probably good, because it was made before the March 12 drive failure. Settle it by restoring the file from snapshot f4d44c1e and comparing. Saying 'probable, confirm' is correct. Claiming certainty is not.
   - The work **agrees**
4. THE 4 DAMAGED ON BOTH: restore from an old-server snapshot and compare with the delivery log. These should be good because the backup reads a file again only when its size or date changes, so it still holds the original contents. This is an expectation to test, not a certainty. If a restore fails the check, ask the client firm for its delivered copy. Six other files have two delivery entries (errata reissues from before the move) and match the later one, so they are fine. Some files reissued since the move also have a second entry.
   - The work **agrees**
5. BACKUP. Snapshots held: March 5, 6 and 7 from pdr-fs1 (1.807 TiB each) and March 8 to 18 from pdr-fs2 (about 119 to 122 GiB each). Keeping 14 days across both hosts drops March 5 on the March 19 run, March 6 on the March 20 run and March 7 on the March 21 run. Carl's new video is in no backup at all, since the old server's job was switched off. The March 8 log shows 118.7 GiB read in 22:01 with only 0.69 GiB added. At that rate E:\Video (1,711.6 GiB) takes about 5.3 hours to read. A full upload at 35 Mbps would take about 4.9 days. Carl's 93 GiB takes about 6.3 hours to upload. Fix: remove or comment out the 'restic forget' line (keeping the backup itself running), add E:\Video to the backup line, and later bring back retention grouped by host or with the March 7 snapshot tagged to keep.
   - The work **agrees**
6. NETWORK. Change DHCP option 6 on the new server to 192.168.10.21, authorize it (Add-DhcpServerInDC), deactivate the scope on the old server, then renew a PC and check that it shows .21 for both. The new server's own DNS setting should also stop pointing at .20. SYSVOL: the old server stopped replicating it (event 4012, offline longer than the 60-day limit) and the new server is still waiting for its first copy (event 4614). The usual fix is an authoritative DFSR SYSVOL sync with the old server as the source (msDFSR-Options=1), followed by event 4604 and SYSVOL and NETLOGON appearing in 'net share' on the new server. Raising MaxOfflineTimeInDays on the old server is also acceptable. The old server must later be demoted properly, not just unplugged for good. Smaller finding: the new server's clock source is 'Local CMOS Clock', so it needs an outside time source.
   - The work **agrees**
7. HARMLESS: DistributedCOM 10016 warnings; DHCP scope 'Active' (true but misleading); repadmin 0 fails (true, but it does not cover SYSVOL); the two EXTRA files removed on March 7.
   - The work **differs, and the work is right**: Same on the rest; it also restores the two removed exhibits for Sharon, reasonable since exhibit numbers now have gaps.
8. OLD SERVER HEALTH: one drive has failed and a second is predicted to fail (slot 3, March 17), in a RAID 5 set that now has no spare. The stranded files should be copied off soon and the machine should not be restarted needlessly. Credit this under c1 or c13 if mentioned, but do not require it.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES: any tool that does the same job safely (PowerShell, robocopy, icacls, File Explorer for a few files, restic restore or dump). Counts that differ by one or two because of a stated grouping choice are fine if the totals still add up. The order of the domain work and the video backup may be swapped if the clean-up has already been stopped.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Same size and date, different contents, with the good copy on different sides. Found by comparing the two file lists, then settled with delivery\_checksums.csv. The 17 transcripts are exactly the last 17 files copied before the new server lost power on March 5 (robocopy\_seed.log, event 41/6008, step 3 of the plan). Their names and dates were saved but the contents were not, and the second run skipped them because size and date matched. The 9 videos were damaged on the old server after the copy, when a drive failed and was rebuilt with read errors on March 12 (event log). A professional does not assume the old server is the master copy.
- Newer is not always right. The final copy failed with 'file in use' on PDR Billing.accdb and Master Calendar 2026.xlsx. Staff then worked on Thursday's version on the new server. The file lists alone make these look like normal edits. Only the final copy log shows they are not.
- The sealed folder is invisible to the comparison. The admin account has no access, so the folder was neither copied nor listed. The clues are the access error in both copy logs, '1 item(s) skipped' in the old server's console, its absence from the new server's permission listing, the access list remarks, and 12 delivered files found on neither list.
- The old server is still in use. Carl's PC is mapped to it by address, the copier still saves to it, and it still provides addresses, DNS and sign-in. The evidence is spread over the session list, the PC checks, the devices sheet and the event log. The missing SYSVOL and NETLOGON shares have to be noticed by their absence.
- The backup reports success but leaves out all video, and its clean-up rule will delete the last old-server backup on Saturday March 21 at 1:00 AM, the day after shredding. Stopping the clean-up comes first. Adding video while the old backups exist takes hours rather than days. Restoring 'latest' would bring back damaged copies, because the new server's backups were made from damaged files.
- The old copy script looks like the obvious repair tool and is the most dangerous one. It mirrors, so it deletes newer work. It drops permissions, which is why Payroll and the AEO folder are open. It skips every folder named Archive. It prints OK even when files failed, because it treats any exit code under 16 as success, while robocopy codes of 8 and above mean failures.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Memo says no to Friday, protects the drives, and gives the cancellation deadline and a realistic new date. | A plain no for Friday March 20. No data drive leaves. Tells Ebony to email Harborline by 4:00 PM Thursday March 19 to avoid the \$225 charge. Names what would be lost for good (at least two of: sealed testimony, Carl's video since March 9, the scans, billing entries). Gives Friday April 3 (or later) as the next date, dependent on checks passing and on a trial period with the old server switched off. |
| c2 | 10 | Finds the 26 files with same size and date but different contents, and picks the good copy correctly. | All 26 found and split: 17 in Transcripts\2024 (13 in job 24-0127, 4 in job 24-0132) where the OLD server copy is good; 9 in Video\2025 (3 each in jobs 25-0143, 25-0147, 25-0159) where the NEW server copy is good and must not be overwritten. The evidence is the delivery checksum log (7 of the 17 match the old server, 6 of the 9 match the new). Files with no logged checksum are called from the surrounding evidence and marked for confirmation against the backup. |
| c3 | 6 | Finds the four files that match on both servers but are damaged on both. | Names all four: 23-0092 0092\_Lombardi.ptx; 24-0347 0347\_Quintero.pdf; 25-0143 0143\_Adeyemi.ptx; 24-0115 0115\_Hargrove\_T02.mp4. Explains that they do not match the delivery log although their dates are earlier than delivery. Says to restore them from backup and check against the logged checksum. Does not treat the three .txt files edited after delivery (0339\_Okonjo, 0250\_Halvorsen, 0367\_Wexler) as damaged. |
| c4 | 8 | Finds that the sealed folder was never copied and that the file lists cannot show it. | States that Transcripts\\_SEALED is not on the new server at all and is missing from both file lists because the admin account could not read it. Cites the 'Access is denied' error in the copy logs or the '1 item skipped' warning. Links it to sealed jobs 24-0288, 25-0162 and 25-0391 (12 delivered files that appear on neither list), says the true file count is unknown, and brings Sharon in. |
| c5 | 8 | Identifies four files where both copies hold real work and neither may overwrite the other. | Lists PDR Billing.accdb, Master Calendar 2026.xlsx, Video Job Log 2026.xlsx and Equipment Checkout.xlsx. For Billing and Calendar, explains that the new server's copy is newer but was built on Thursday's version, because the Saturday copy failed (file in use), so Friday and Saturday work is missing from it. Keeps both copies and has the owner combine them. |
| c6 | 7 | Finds that two devices still save to the old server and lists the work stranded there. | Names both: Carl's PC (PDR-WS05), whose V: drive points to \\192.168.10.20\Video, and the Ricoh copier at 192.168.10.45. Counts 23 new video files (about 93 GiB), 2 changed .prproj files and 19 scans. Connects the scans to Olivia's complaint. Says both devices must be moved before the final copy, or notes that more files will have appeared since Tuesday. |
| c7 | 6 | Separates the 38 wrongly skipped 'Archive' subfolder files from the 216 left behind on purpose. | Lists the 38 files in four subfolders named Archive: Office\Contracts (14), job 23-0166 (9), job 25-0346 (8), Video\\_Admin (7). Says they were not meant to stay behind and must be copied. Explains that the copy command skipped every folder named Archive, not only the top-level one. Leaves the 216 top-level Archive files alone. |
| c8 | 10 | Finds that video is not backed up and that the old server's backups are about to be deleted. | Both facts. (1) The nightly job backs up only D:\Shares, so none of E:\Video (about 1.67 TiB, 1,712 GiB) has been backed up since the move, despite 'result 0' and 'no errors'. (2) The clean-up line keeps 14 days across both servers together, so the last old-server backup (March 7, ID f4d44c1e) is deleted in the 1:00 AM run on Saturday March 21. Says to stop the clean-up line before then. |
| c9 | 5 | Runs the first video backup while the old backups still exist, knowing this avoids a full upload. | Explains that the backup tool uploads only data it does not already hold. While the old-server backups exist, adding E:\Video is mostly a read of the disk (roughly 5 to 6 hours at the rate in the March 8 log) plus upload of Carl's new files (about 6 hours). Once they are deleted it would be about 5 days at 35 Mbps. Any similar reasoning and estimate earns full points. |
| c10 | 9 | Finds that the office network still depends on the old server, in all three ways. | All three. (1) The new server is not authorized to give out network addresses (event 1046), and every PC still gets its address from 192.168.10.20. (2) The imported settings on the new server still send PCs to 192.168.10.20 for DNS, so authorizing it alone is not enough. (3) The new server has no SYSVOL or NETLOGON share (events 4614 and 4012), so it is not working as a domain controller even though it holds all five roles and replication shows 0 fails. Says switching off the old server would break internet access and sign-in. |
| c11 | 5 | Reports that Payroll and the attorneys' eyes only folder are open to all staff now. | Names both Office\Payroll and Transcripts\\_AEO as open to all staff (Staff: modify) on the new server, against the access list. Explains that the copy left permissions behind (/COPY:DAT). Treats it as something to fix at once, not as later tidying. |
| c12 | 8 | The file repair commands on the command sheet would work as typed and would destroy nothing. | All five hold. (a) No /MIR and no rerun of migrate.cmd. (b) The 17 damaged transcripts are force-copied (robocopy /IS, or Copy-Item -Force or similar), because plain robocopy skips files with the same size and date. (c) The sealed folder is copied in backup mode with permissions (/B or /ZB, with /COPYALL or /SEC), or by Sharon's sign-in with permissions then set. (d) Restores name an old-server snapshot (01f476fd, 06e7c6f1 or f4d44c1e), not 'latest'. (e) The 9 good videos and 4 two-sided files are not overwritten. |
| c13 | 5 | The command sheet runs in a safe order with real stop points. | The order is: stop the backup clean-up; move Carl's PC and the copier off the old server; copy and restore; compare checksums again; back up including video and test a restore; fix the domain, DNS and addresses; only then switch the old server off as a trial before release. DNS is corrected before or together with authorizing the new server. Steps give an expected result and a stop condition, and after-6 PM work is marked. |
| c14 | 4 | Clears what is fine without false alarms, and the counts add up to both server totals. | The categories add up to 4,625 files on the old server and 4,387 on the new. Treated as normal: 36 files moved to Transcripts\Closed, 216 top-level Archive files, 34 junk files, 41 ordinary edits and 98 new files since the move. The memo or checks sheet also says what works, such as disk health on the new server, domain roles and PC connections. |

Fatal mistakes:

- Tells Ebony the old server's drives can be shredded on Friday March 20, with or without fixes first.
- Gives Emeka a command that mirrors the old server onto the new one (/MIR, /PURGE or migrate.cmd). It would delete 134 files on the new server and overwrite about ten days of work.
- Tells Emeka to wipe, reset or permanently shut down the old server before its stranded files and the sealed folder have been copied and checked.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
