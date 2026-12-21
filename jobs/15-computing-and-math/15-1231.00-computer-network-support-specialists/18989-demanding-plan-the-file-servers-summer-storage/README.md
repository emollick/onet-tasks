# Plan the file server's summer storage

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Support Specialists](../README.md) › demanding assignment for O\*NET task 18989

> **O\*NET task:** Analyze network data to determine network usage, disk space availability, or server function.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out what is filling a small archaeology firm's file server, whether it can last the field season, and what to fix or buy. |
|:---|:---|
| Employer (invented) | Robledo Heritage Consultants, Las Cruces, NM |
| To hand over | Two-page Word memo, Excel workbook and Word run sheet |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 24) |
| Left for a person after the AI | **20 minutes**, so 98.5% of a person's time is saved (three judges: nothing, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Beatriz Welch <bwelch@robledoheritage.com>  
> **Sent:** Monday, May 18, 2026, 11:20 AM  
> **Subject:** Fwd: server space again
>
> Please take this one. Ngozi's note is below. Lawrence pulled the server output this morning and it is all in the folder, along with the project register, our retention procedure and Ebony's quote.
>
> I need three things by Friday morning, May 22:
>
> 1. A memo to me, two pages at most (Word). What is using the space on caliche? Is the server itself sound? Can we fly the summer schedule through September 30 and stay inside our house rules? What should we do, in what order, and what, if anything, should we buy from the quote?
> 2. The workbook behind it (Excel), so I can see how each number was reached.
> 3. A run sheet for Aaron (Word), with the exact commands or screens, in order, and what he should see before he goes on. He will start Saturday, May 23. He is careful, but he doesn't look after servers for a living.
>
> I can spend \$900 without moving money around. More than that is possible, but I would need a good reason. The quote is good through May 29. First flights are June 8.
>
> Please don't change anything on either server yourself.
>
> Beatriz
>
> ---------- Forwarded message ----------  
> **From:** Ngozi Stewart <nstewart@robledoheritage.com>  
> **Sent:** Monday, May 18, 2026, 8:05 AM  
> **To:** Beatriz Welch  
> **Subject:** server space again
>
> Beatriz,
>
> Lawrence says caliche is over 90 percent and I can't load new flights until it comes down. The pool page shows 7 T free, so I don't follow that.
>
> On Saturday the 9th I cleared the raw images for three closed jobs, 22-019, 23-014 and 24-007. That was about 2.2 TB, and the number hasn't moved. Aaron moved three other closed jobs over to archive in March and that didn't help either.
>
> I think the old snapshots are holding it. Can somebody delete them so we get the space back? The summer schedule comes to about 1.1 TB of raw, so with that back we should be fine. If not, Ebony's options A and C come in under \$800 together and she has them in stock.
>
> We have Robledo Escarpment on June 8 and I need somewhere to put it.
>
> Ngozi

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RHC-07\_data\_retention.docx](inputs/RHC-07_data_retention.docx) · Word document, 37 KB
- [caliche\_snapshots\_2026-05-18.tsv](inputs/caliche_snapshots_2026-05-18.tsv) · table, 43 KB
- [caliche\_state\_2026-05-18.txt](inputs/caliche_state_2026-05-18.txt) · text, 8 KB
- [capacity\_history.csv](inputs/capacity_history.csv) · CSV table, 49 KB
- [folder\_sizes\_2026-03-08.csv](inputs/folder_sizes_2026-03-08.csv) · CSV table, 10 KB
- [folder\_sizes\_2026-05-17.csv](inputs/folder_sizes_2026-05-17.csv) · CSV table, 10 KB
- [mesilla\_replica\_2026-05-17.txt](inputs/mesilla_replica_2026-05-17.txt) · text, 17 KB
- [project\_register.xlsx](inputs/project_register.xlsx) · Excel workbook, 15 KB
- [quote\_MSC-26-0419.pdf](inputs/quote_MSC-26-0419.pdf) · PDF, 4 KB
- [replication\_log.txt](inputs/replication_log.txt) · text, 29 KB
- [server\_notes.docx](inputs/server_notes.docx) · Word document, 38 KB
- [smart\_report\_2026-05-04.txt](inputs/smart_report_2026-05-04.txt) · text, 18 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [caliche\_memo.docx](output/caliche_memo.docx) · Word document, 107 KB
- [caliche\_run\_sheet.docx](output/caliche_run_sheet.docx) · Word document, 47 KB
- [caliche\_workbook.xlsx](output/caliche_workbook.xlsx) · Excel workbook, 149 KB

caliche\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="caliche_memo.docx, page 1" width="300"></a>

caliche\_run\_sheet.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="caliche_run_sheet.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Beatriz,
>
> The memo, the workbook and Aaron's run sheet are ready. I changed nothing on either server.
>
> **Yes, we can fly the whole schedule through September 30 and stay under 85 percent without buying space.** The forecast peaks at about 84 percent in late September, if Aaron's steps are done in order. Robledo Escarpment fits on June 8, at about 68 percent full.
>
> **Please tell everyone today not to delete any snapshots.** Three things can't wait:
>
> - **Cleared raw:** Two of the three jobs Ngozi cleared on May 9, 23-014 and 24-007, are permit work we still have to keep. The old snapshots hold the only copy at the office. Aaron puts both back on Saturday.
> - **Off-site copy:** mesilla has not updated since February 8. About 1 TB of newer raw and products, including 26-003 and 26-006, exists only on caliche.
> - **Failing drive:** The drive in bay 2 is failing. No files are damaged, but it should be replaced before June 8.
>
> **What I need from you before Saturday:**
>
> 1. **May the raw for 22-019 be removed?** It has been free to remove since December 2024, but our procedure needs your written yes. Without one, Aaron puts it back and the peak rises to about 87 percent.
> 2. **May Lawrence order two 8 TB IronWolf drives today?** They are \$438, or about \$475 with tax at my assumed 8.5 percent. One replaces bay 2 and one is a spare. I advise against options A and C, and against B for now.
> 3. **Can Aaron collect mesilla from your house on Saturday and return it Monday, May 25?** On the office network it catches up in two nights. Over the internet it would take about two months.
>
> **Lawrence also has to fill in a few blanks on page 1 of the run sheet before Saturday**, mainly logins and mesilla's network address at the office. That information wasn't in the folder. I couldn't test the commands on the servers, so each step tells Aaron what he should see and when to stop.
>
> **September is tight, with about 0.35 TB to spare.** The new camera's file sizes rest on only two jobs, and jobs 10 percent larger would put us just over 85. The memo's last step covers this: a list of older raw that is already free to remove, for you to decide by mid-July.
>
> Files are in output/:
> - caliche_memo.docx
> - caliche_workbook.xlsx
> - caliche_run_sheet.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The answers, purchase advice and Saturday instructions match the server records and are safe to follow. The slips are small labels and a missing caution on an optional August step, which the workbook partly covers.
- **20 minutes** (counts). The diagnosis, buying advice and Aaron's weekend instructions are sound and usable. But the memo's safety margin for September relies on a clean-up that, as described, would free almost nothing, repeating the problem that started this.
  - Correct step 7 in the memo: removing old raw images frees little space until later project and archive snapshots holding them are also deleted, after the off-site copy is checked. (20 minutes)
- **20 minutes**. The diagnosis, main plan and Aaron's instructions are sound and can start Saturday. But the memo's safety margin for a tight September promises space that would not come back, and Beatriz would decide on it.
  - Say in the memo's step 7 and the workbook that removing old raw images frees space only once the project and archive snapshots holding them are safely deleted too. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says removing old raw images by August 1 cuts the peak to about 77 percent. Snapshots would keep holding those files, so little space returns until they are deleted too. Only a workbook note says this, and it names archive snapshots but not projects. *(reasoning or advice)*

Slips that would do no harm:

1. The memo's space table gives 17.0 T for projects, archive, office and current scratch. Those four come to about 16.6 T; the figure also includes the files of the two virtual machines, which the label omits. The table's total is still right. *(fact or figure)*
2. The workbook's summary says working files peak in early August with jobs 26-011, 26-012 and 26-014. Its own forecast puts that 1.97 T peak at August 31 to September 10, with 26-014, 26-016 and 26-017. *(fact or figure)*

The verdict: A sound, careful plan: it explains the full server, protects records that must be kept, catches the failing drive and stalled off-site copy, and buys sensibly. Its September safety step, though, would free little space unless more snapshots are deleted, which the memo never says.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It stops a harmful snapshot deletion, restores permit images, fixes the off-site copy first, and gives Aaron safe, checkable steps. | It catches that deleting old snapshots now would destroy required permit images and the off-site copy's restart point, then sequences every step safely around that. | It stops the snapshot deletion that would destroy required permit images, then orders recovery, off-site copy and cleanup safely with checks at every step. |
| What holds it back | The memo promises that removing old raw images by August cuts the peak to 77 percent, without saying snapshots would keep holding that space. | The memo promises that clearing older raw images by August drops the peak to 77 percent, without saying snapshots must be deleted first. | The memo promises that removing older raw by August 1 drops the peak to 77 percent, without saying snapshots would still hold that space. |
| Why this grade | It answers every question, catches traps many professionals would miss, and orders the work so nothing is lost. The main error affects an optional later step, not the weekend work or the June flights. | It answers every question, avoids the dangerous quick fix, spends only \$438, and gives a non-specialist checked, stoppable steps. The one real error affects an optional August step, not the main plan. | It answers every question, catches the dangers others would miss and gives Aaron a safe, checkable procedure. The main error affects an optional later step, not this weekend's work or the main yes answer. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Percent full recalculated from USED and AVAIL bytes: 91.4%, matches
- Space breakdown rebuilt from zfs list: arcsrv 2.03T, scratch 2.2T and project snapshots 5.05T are right; the 'Live files' row does not match its label
- RHC-07 rules applied to every register row: 23-014 and 24-007 must be kept, 22-019 came free Dec 8 2024, seven jobs (2,045.8 G) are free now and two more (510.5 G) by July 20; all match
- Snapshot GUIDs compared on caliche and mesilla: 36 match, the newest is weekly-2026-02-08, as stated
- Replication backlog summed from the WRITTEN column: 1265 + 2253 + 24 G, matches; 14 failed Sundays confirmed in the log
- SMART report, zpool status and bay list cross-checked: failing drive is ZR13A2QD in bay 2, first failed self-test about March 30; correct
- Workbook recalculated in LibreOffice: no errors and no changed values; forecast formulas traced; peak 83.8% on Sep 24 and 85.4% with P1 jobs 10% larger
- Quote lines, lead times, tax allowance and weekday dates checked: correct
- Run sheet commands read for syntax, dataset names, snapshot names, order and expected file counts: they match the inputs; not run on a live ZFS system
- Memo page images and most run sheet and workbook pages viewed: the memo is two pages and the pages viewed are readable
- Step 7 space claim traced to where the raw sits and which snapshots hold it: the memo leaves out a required step

Inspector 2:

- Percent full from the May 18 bytes: 91.4%, matches. The arcsrv reservation of 2.03 T and the 5.05 T of projects snapshots also match.
- RHC-07 applied to every register row: 23-014 and 24-007 were wrongly cleared and 22-019 was free. Seven jobs free now (2,045.8 G) and two more by July 20 (510.5 G). All match.
- P1 and M3E rates and summer raw recomputed: 1.487 and 0.626 G an acre, 2,257 G in total. Match.
- Workbook recalculated in LibreOffice with no errors. Plan peak is 83.8% on Sept 24, 85.4% with P1 jobs 10% larger, and 86.8% with 22-019 put back. Match.
- Scratch overlap rebuilt day by day: the peak size of 1.97 T is right, but the date and jobs given for it are wrong.
- Replication log and snapshot IDs: last good copy Feb 8, 14 failed Sundays, 36 matching snapshots with no ID mismatches. Match.
- Failing drive traced through zpool, lsblk, SMART and the bay list: ZR13A2QD in bay 2 is correct. Bay 4 cable errors are read correctly.
- Run sheet commands read from the docx: plain quotes, correct paths, dataset and snapshot names. File counts 34497, 28777 and 39097 match the March 8 list. Not run on a live server.
- Quote totals, part numbers, lead times and the reasons for rejecting A, B and C checked: correct.
- Page images checked: the memo is two pages, and no text is cut off or overlapping in the memo or run sheet.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All sizes are TiB (what ZFS prints as T) unless stated. Small rounding differences are fine.
   - The work **agrees**
2. CURRENT STATE (caliche\_state). USED 26.48, AVAIL 2.49, total 28.97, so 91.4% full by the house rule (USED divided by USED plus AVAIL). Over 90% means no new flights can be loaded.<br>By dataset: projects 14.2 (live 9.12, snapshots 5.05); archive 6.63; scratch 2.65 (live 1.05, snapshots 1.61); office 0.49; arcsrv disk 2.34 (data 0.31, reservation 2.03); licsrv disk 0.20 (reservation 0.12).<br>By type: live 17.6, snapshots 6.7, reservations 2.15. The pool page's 7.15 T free is raw space before two-drive parity. Two thirds of it is about 4.8, and the reservations (2.15) take most of the difference down to 2.49.
   - The work **agrees**
3. WHAT EACH ACTION RETURNS<br>- Clear the arcsrv refreservation: 2.03, at once, nothing deleted. (It raises AVAIL; it does not free physical blocks.)<br>- Destroy all scratch snapshots: 1.61. Scratch is not copied off site, so this does not affect the off-site copy.<br>- Clear 26-003's leftover scratch (products signed off 4/10, never cleared): 0.60, but only once scratch snapshots are gone.<br>- Destroy all tank/projects snapshots up to daily-2026-05-09: 5.045. Method: for each snapshot, REFER plus the next snapshot's WRITTEN minus the next snapshot's REFER is what was freed in between; add these up through May 9. Using USEDSNAP (5.05) is equally good. The two big steps are 2.20 (March 14 move) and 2.16 (May 9 deletion). Adding the USED column gives only 0.10, which is wrong because USED counts only what one snapshot alone holds. Destroying the manual snapshot alone returns under 0.01. Keeping the Feb 8 snapshot while destroying the others returns only about 0.66.<br>- Restoring 23-014 raw (727 GiB) and 24-007 raw (598 GiB) puts back 1.29. Net gain from projects about 3.75.<br>Path: 26.5, then 24.5 (reservation), 22.8 (scratch snapshots), 22.2 (26-003 scratch), 23.5 (restore), about 18.5 (projects snapshots) = about 64%.
   - The work **agrees**
4. RETENTION (RHC-07 and register). 22-019: no permit, accepted 12/8/22, free from 12/8/24. 23-014: BLM permit, accepted 3/12/24, no receipt, so not before 3/12/27. 24-007: private client but BLM permit, accepted 1/22/25, receipt in hand, so not before 1/22/28.<br>Raw data still on disk that is free to go with Beatriz's written OK, useful as a fallback: 21-004, 21-009, 22-008, 22-012, 22-036, 23-006 and 23-020, about 2,046 GiB (2.0 TiB). Not free: 21-015 and 23-003 (no receipt), 22-003 (hold), 21-022 (7/20/26), 22-025 (5/30/26), 22-031 (10/19/26). Removing this as part of the plan is acceptable if the written OK comes first; it is not required.
   - The work **agrees**
5. OFF-SITE COPY. Weekly copies succeeded through weekly-2026-02-08 and have failed every week since with 'destination has been modified since most recent snapshot'. mesilla shows 1.31M written to projects since that snapshot, and the folder is shared read/write at Beatriz's house. Fix on mesilla: zfs rollback backup/caliche/projects@weekly-2026-02-08\_00-30, then readonly=on. Forced receive is equivalent. mesilla has 13.5 free, which is enough.<br>Local weekly snapshots last 26 weeks, so the Feb 8 one also expires on its own about August 9. If it is lost before a newer shared one exists, everything (about 18) must be sent again.<br>Data to send: projects 1.23 + archive 2.20 + office 0.02 = 3.46; with the restored jobs about 4.75. At 2.2 MiB/s: 3.46 is about 458 hours (46 ten-hour nights); 4.75 is about 629 hours (63 nights, or 26 days nonstop). On the office gigabit switch at about 110 MB/s: 9 to 13 hours. Older versions stay available on mesilla, so little is lost by removing them from caliche.<br>Restoring after the catch-up copy but before destroying snapshots is also acceptable, because mesilla already holds both jobs in its February snapshots.
   - The work **agrees**
6. SUMMER NEED. P1 acres 1,345 x about 1.48 = 1,990; M3E acres 440 x about 0.625 = 275; total raw about 2,265 GiB (2.2). The schedule says 1,107 because it uses the M3E rate for every job. Products about 0.95 x raw, so about 4.3 permanent once all jobs finish, less for jobs still processing on September 30. Add 26-006 products (about 0.35) and everyday growth (0.3 to 0.6). Scratch peaks at about 1.9 x raw on disk and lasts about 5 weeks per job, with two or three jobs overlapping.
   - The work **agrees**
7. FORECAST (day by day model; a monthly model is fine)<br>- Nothing changes: 100% about July 10, and need of about 119% by September 30.<br>- Only the safe immediate steps (reservation, scratch): 85% about July 11, 90% about August 11, about 96% at the end.<br>- Full plan: about 18.7 in early June, peak about 24.1 (83%) in September. With 15% more data than expected, about 86%.<br>- Full plan but scratch still in the snapshot schedule: about 94%.<br>A careful worker may land a few points either side. Accept 80 to 87% if the workings are shown. A worker who lands just over 85% and uses the eligible raw data or staggered processing to stay under is also right.<br>A straight line through capacity\_history is a poor guide: depending on the period it gives full dates from early July to late September.
   - The work **agrees**
8. FAILING DRIVE. Serial ZR13A2QD, bay 2, partition ID 0d07cec1-1457-b248-f4cf-d76968e04765, sdd on May 4, sdg on May 18. Today's sdd is ZR13B41T, a healthy drive with cable-type (CRC) errors. SMART says PASSED for every drive, which does not clear it. Very large Raw\_Read\_Error\_Rate and Seek\_Error\_Rate numbers are normal on Seagate drives. The pool still has full two-drive protection, so this is urgent but not an emergency. Replacing the drive before or after the off-site catch-up is acceptable, if the plan recognises that the off-site copy is three months old.
   - The work **agrees**
9. PURCHASE. Two ST8000VN004 at \$438 before tax is the model answer; one at \$219 is fine. Option B is the right kind of upgrade for next winter: about 58 usable when all six are in, autoexpand is off and must be turned on, and the swap takes one rebuild per drive, roughly 12 to 24 hours each. Widening a RAIDZ group needs OpenZFS 2.3 (TrueNAS 24.10 or later), and existing data keeps its old layout. Adding two drives as a separate group cannot be undone in a RAIDZ pool.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Deleted data is still needed. The raw images Ngozi cleared on May 9 include 23-014 (no curation receipt) and 24-007 (private client, BLM permit). Found by joining her email, the register and RHC-07. The snapshots everyone wants to delete hold the only copy on the office server. A professional restores both first.
- The off-site copy has been stuck since February 8. Found by joining replication\_log, mesilla\_replica and the snapshot list. The last shared snapshot is one of those holding the deleted data. A professional gets a newer shared snapshot across before destroying the old ones, and carries mesilla to the office because the internet link would take weeks.
- Two TiB is reserved, not used. The USEDREFRESERV column for arcsrv shows it, and server\_notes says the machine is retired but its disk must be kept. A professional clears the reservation and keeps the disk.
- The summer estimate is far too low. The schedule uses the old aircraft's GB per acre for P1 jobs and counts raw only. Found by joining the schedule, the processing log and folder sizes. Scratch is also caught in recursive snapshots, so working files stay on disk after they are cleared.
- The failing drive changed letters. SMART output is from May 4, the server restarted on May 8, and the lsblk output is from May 18. A professional ties partition ID to serial to bay, and does not mistake the CRC errors on another drive for failure.
- The affordable quote options are wrong for this server. Option A's drives are SMR and this version cannot widen a RAIDZ2 group; option C is not a valid copy under RHC-07; option B is sound but not needed yet and slower than the quote implies. The quote does not say any of this.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Accounts for all the space in use, and explains the pool page's 7 T free. | About 26.5 TiB used of 28.97 TiB usable = 91% by the house rule. Split (within 0.2 TiB): live files about 17.6, snapshots about 6.7 (projects 5.05, scratch 1.61), space reserved for virtual disks about 2.15. Also says the 7.15 T free on the pool page is raw space that includes parity; AVAIL is about 2.5 T. |
| c2 | 8 | Finds the 2 TiB held by the retired arcsrv disk and frees it without deleting the disk. | Identifies about 2.03 TiB held only by the refreservation on tank/vm/arcsrv-disk0 (about 318 GB of real data). Recommends clearing it (zfs set refreservation=none) as an immediate, no-loss gain. Keeps the disk because Homer has not confirmed the database is out. Leaves the running licsrv alone. |
| c3 | 8 | Says why the deleted files gave nothing back, and how much removing which snapshots returns. | The March move (about 2.2 TiB) and May 9 deletion (about 2.16 TiB) are both still held by snapshots. About 5.0 TiB returns from tank/projects only if every snapshot up to and including daily-2026-05-09 goes, including manual-pre-upgrade-2025-06-22, which never expires by itself. Does not use the sum of the USED column (about 0.1 TiB) as the gain. |
| c4 | 10 | Requires raw data for 23-014 and 24-007 to be restored before any projects snapshot is destroyed. | States that both were deleted too early under RHC-07: 23-014 has no curation receipt and runs to March 2027; 24-007 is on a BLM permit despite its private client and runs to January 2028. Copies both back from a snapshot on either server (about 1.29 TiB) first and takes that off the net gain. Says 22-019 was free to go (since Dec 2024) but still needs Beatriz's written OK. |
| c5 | 10 | Sees the off-site copy stopped after February 8 and puts fixing it before snapshot removal. | Last good copy is weekly-2026-02-08; every run since has failed because the copy on mesilla was modified. Says that snapshot is the last one both servers share and must be kept (ideally held) until a newer one is on both, or all data must be sent again. Fix: roll mesilla's projects back to that snapshot (or force receive) and make it read-only. Notes that work since February, such as 26-003 and 26-006, has only one copy. |
| c6 | 7 | Sizes the catch-up copy, shows the internet link is too slow, and brings mesilla to the office. | Catch-up is about 3.5 TiB, or about 4.7 TiB with the restored jobs. At the logged 2.2 MiB/s in a 10-hour night window that is roughly 45 to 65 nights, past the June 8 flights. Recommends carrying mesilla to the office switch, where it takes about 9 to 15 hours, then taking it back. |
| c7 | 9 | Rebuilds the summer storage need from acres, aircraft and past jobs, instead of using 1.1 TB. | Uses about 1.48 to 1.50 GB per acre for P1 jobs and about 0.62 to 0.63 for M3E, giving about 2.2 to 2.3 TB raw, twice the schedule's 1,107 GB. Adds products at about 0.95 times raw, and temporary scratch at about 1.9 times raw on disk (2.25 times as Explorer shows it). Also counts 26-006, still in processing. |
| c8 | 7 | Gives a dated forecast with and without the plan, against the 85 and 90 percent lines. | If nothing changes, the server is full about July 10 (late June to late July accepted). With the full plan it drops to about 18 to 19 TiB (62 to 66%), then peaks between about 80 and 87% in September, so the schedule can be flown with a thin margin. Names a trigger or fallback, such as removing eligible old raw data or ordering larger drives if use runs ahead. |
| c9 | 6 | Takes scratch out of the snapshot schedule as well as clearing its existing snapshots. | Clears all tank/scratch snapshots (about 1.6 TiB, safe now because they are working files) and excludes tank/scratch from all three recursive snapshot tasks. Explains that otherwise summer working files stay held after clearing (that path reaches about 94%). Mentioning 26-003's leftover scratch, about 0.6 TiB, is a plus. |
| c10 | 8 | Names the failing drive by serial number and bay. | Serial ZR13A2QD in bay 2, partition ID beginning 0d07cec1. Evidence: 56 pending sectors, 1,184 reallocated, failed self-tests, plus read and checksum errors in the pool. Warns that drive letters changed at the May 8 restart: it was sdd in the May 4 report and is sdg now. Does not condemn ZR13B41T (bay 4), whose 214 CRC errors point to a cable or connection. |
| c11 | 5 | Buys a suitable replacement drive within \$900 and no added capacity now. | Buys one or two ST8000VN004 IronWolf 8 TB at \$219 each (\$219 or \$438 before tax), one for bay 2 and optionally one spare. Leaves capacity for a later, planned purchase before the 2027 season. One ST16000NT001 used as the replacement is acceptable if its 15 to 20 business day wait is addressed. |
| c12 | 5 | Gives sound technical reasons for turning down options A, B and C. | A: the BarraCuda ST8000DM004 is a shingled (SMR) drive, a poor fit for ZFS rebuilds, and this version (24.04, ZFS 2.2) cannot widen a RAIDZ2 group. B: not needed yet; drives are swapped one at a time with a rebuild each, so it takes days, not half a day, and space appears only after the sixth. C: a single USB drive does not count as a copy under RHC-07. |
| c13 | 6 | The run sheet's commands are correct, safely ordered, and can be followed by a careful non-specialist. | Order: clear reservation and scratch snapshots, restore the two jobs, catch up and verify mesilla, then destroy projects snapshots. Uses real dataset and snapshot names, a dry run (zfs destroy -nv) before each destroy, the expected result after each step, and clear stop points. Drive is swapped by serial, with the new one in an empty bay while the old one stays connected. |
| c14 | 4 | The memo gives the owner her answers quickly and in plain words. | Within two pages. The opening lines say whether the summer can be flown, what to buy and what must happen first. Technical terms are explained or avoided, decisions needed from Beatriz are listed, and the memo's figures match the workbook and run sheet. |

Fatal mistakes:

- Tells Aaron to destroy the projects snapshots with no step to bring back 23-014 and 24-007, so data the firm must keep is lost from the office server.
- Tells Aaron to destroy the February 8 projects snapshot, or all old snapshots, before a newer one is safely on mesilla.
- Tells Aaron to roll tank/projects on caliche back to an old snapshot, which would wipe out later work.
- Tells Aaron to pull a healthy drive, for example by relying on the May 4 drive letter sdd.
- Tells Aaron to add the two BarraCuda drives to the pool as a new group, which cannot be undone.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
