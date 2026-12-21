# Plan the fix for exhausted trip numbers

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Database Administrators](../README.md) › demanding assignment for O\*NET task 1309

> **O\*NET task:** Review procedures in database management system manuals to make changes to database.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Prepare the change plan, database scripts and a plain-English client note for widening a toll system's trip numbers before they run out. |
|:---|:---|
| Employer (invented) | Corvane Mobility Services, Austin, TX |
| To hand over | Word change plan, numbered SQL scripts and a one-page Word note to the client |
| Time a person needs from scratch | **50 hours** (three estimates: 50, 50, 56) |
| Left for a person after the AI | **2 hours 45 minutes**, so 94.5% of a person's time is saved (three judges: 2 hours 40 minutes, 2 hours 45 minutes, 3 hours) |
| Mistakes that matter | **8**, and 2 harmless slips |
| The AI worked for | 45 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Priya Mendez, Toll Systems Manager, Blackland Corridor Mobility Authority  
> **To:** tuan.salazar@corvanemobility.com  
> **Date:** Tuesday, October 13, 2026, 9:12 AM  
> **Subject:** running out of trip numbers
>
> Hi Tuan,
>
> Rebecca tells me you're the one who's going to sort out our trip number thing. Thanks for taking it on!
>
> So, as you probably know, trip numbers in tollprod are going to hit a ceiling. We post about 26 million trips a month, so by my napkin math that lands a week or so before Christmas. I'd really like it fixed for good before anyone's thinking about holidays.
>
> What I'm after is the full change package, the kind your manual asks for, ready for the October 22 change board. That means:
>
> - the change plan as a Word doc, covering tollprod and the reporting database
> - the SQL to go with it, as .sql files, numbered in the order they run
> - a one-page note to me, also in Word. Plain English please. I'll be forwarding it to my executive director, who doesn't know what a database is and shouldn't have to. Tell us what's happening, when, what we'll notice, and anything you need from us.
>
> A few wishes from our side. In a perfect world it's all done in one night, nobody notices, and reporting stays current the whole way through. Trips that already have a number have to keep it, since those are printed on statements and they're in front of judges. If you can't give me all of that, fine, just tell me what gives and why you picked it.
>
> Samuel also had an idea about going back and using up a block of numbers that got skipped in 2021. Sounded nice and easy to me! If that's the smarter way to go, or good to have as a plan B, go for it. Your call.
>
> Rebecca's put everything in the change folder: the manual, both database layouts, sizes, Samuel's rehearsal log, the calendar, the interop file spec and an email thread with what the other teams said. She needs the package with Gerald by noon next Tuesday, the 20th.
>
> I'm around if you want to say hi, but honestly everything I know is in there.
>
> Thanks a bunch,  
> Priya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Database\_Platform\_Manual\_r9.pdf](inputs/Database_Platform_Manual_r9.pdf) · PDF, 12 KB
- [FW\_BCMA\_trip\_number\_ceiling.eml](inputs/FW_BCMA_trip_number_ceiling.eml) · email, 4 KB
- [LSIH\_Trip\_File\_Spec\_v3.2.pdf](inputs/LSIH_Trip_File_Spec_v3.2.pdf) · PDF, 8 KB
- [change\_calendar\_Q4\_2026.xlsx](inputs/change_calendar_Q4_2026.xlsx) · Excel workbook, 9 KB
- [rehearsal\_tollstg\_2026-10.log](inputs/rehearsal_tollstg_2026-10.log) · log, 14 KB
- [relation\_sizes\_2026-10-12.csv](inputs/relation_sizes_2026-10-12.csv) · CSV table, 22 KB
- [sequence\_samples\_tollprod.csv](inputs/sequence_samples_tollprod.csv) · CSV table, 851 KB
- [servers\_and\_settings\_2026-10-12.txt](inputs/servers_and_settings_2026-10-12.txt) · text, 4 KB
- [tollprod\_schema\_2026-10-12.sql](inputs/tollprod_schema_2026-10-12.sql) · SQL code, 448 KB
- [tollrpt\_schema\_2026-10-12.sql](inputs/tollrpt_schema_2026-10-12.sql) · SQL code, 191 KB
- [trip\_number\_code\_scan.csv](inputs/trip_number_code_scan.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHG0051877\_Change\_Plan.docx](output/CHG0051877_Change_Plan.docx) · Word document, 141 KB
- [Note\_to\_Priya\_Mendez.docx](output/Note_to_Priya_Mendez.docx) · Word document, 38 KB
- [sql/01\_tollprod\_preflight.sql](output/sql/01_tollprod_preflight.sql) · SQL code, 8 KB
- [sql/02\_tollrpt\_feed\_to\_text.sql](output/sql/02_tollrpt_feed_to_text.sql) · SQL code, 1 KB
- [sql/03\_tollprod\_trip\_build\_copy.sql](output/sql/03_tollprod_trip_build_copy.sql) · SQL code, 9 KB
- [sql/04\_tollprod\_trip\_copy\_rows.sql](output/sql/04_tollprod_trip_copy_rows.sql) · SQL code, 4 KB
- [sql/05\_tollprod\_trip\_indexes.sql](output/sql/05_tollprod_trip_indexes.sql) · SQL code, 2 KB
- [sql/06\_tollprod\_trip\_vacuum\_compare.sql](output/sql/06_tollprod_trip_vacuum_compare.sql) · SQL code, 3 KB
- [sql/07\_tollrpt\_trip\_widen.sql](output/sql/07_tollrpt_trip_widen.sql) · SQL code, 4 KB
- [sql/08\_tollprod\_w1\_stop\_work.sql](output/sql/08_tollprod_w1_stop_work.sql) · SQL code, 2 KB
- [sql/09\_tollprod\_w1\_trip\_swap.sql](output/sql/09_tollprod_w1_trip_swap.sql) · SQL code, 18 KB
- [sql/10\_tollprod\_w1\_small\_tables.sql](output/sql/10_tollprod_w1_small_tables.sql) · SQL code, 2 KB
- [sql/11\_tollprod\_w1\_check.sql](output/sql/11_tollprod_w1_check.sql) · SQL code, 4 KB
- [sql/12\_tollprod\_w1\_resume.sql](output/sql/12_tollprod_w1_resume.sql) · SQL code, 1 KB
- [sql/13\_tollrpt\_feed\_resume\_w1.sql](output/sql/13_tollrpt_feed_resume_w1.sql) · SQL code, 1 KB
- [sql/14\_tollprod\_w1\_validate\_keys.sql](output/sql/14_tollprod_w1_validate_keys.sql) · SQL code, 1 KB
- [sql/15\_tollprod\_trip\_release\_old.sql](output/sql/15_tollprod_trip_release_old.sql) · SQL code, 2 KB
- [sql/16\_tollprod\_line\_build\_copy.sql](output/sql/16_tollprod_line_build_copy.sql) · SQL code, 4 KB
- [sql/17\_tollprod\_line\_copy\_rows.sql](output/sql/17_tollprod_line_copy_rows.sql) · SQL code, 3 KB
- [sql/18\_tollprod\_line\_indexes.sql](output/sql/18_tollprod_line_indexes.sql) · SQL code, 1 KB
- [sql/19\_tollprod\_line\_vacuum\_compare.sql](output/sql/19_tollprod_line_vacuum_compare.sql) · SQL code, 2 KB
- [sql/20\_tollrpt\_line\_and\_rest\_widen.sql](output/sql/20_tollrpt_line_and_rest_widen.sql) · SQL code, 5 KB
- [sql/21\_tollrpt\_feed\_resume\_w2.sql](output/sql/21_tollrpt_feed_resume_w2.sql) · SQL code, 1 KB
- [sql/22\_tollprod\_w2\_stop\_work.sql](output/sql/22_tollprod_w2_stop_work.sql) · SQL code, 2 KB
- [sql/23\_tollprod\_w2\_line\_swap.sql](output/sql/23_tollprod_w2_line_swap.sql) · SQL code, 5 KB
- [sql/24\_tollprod\_w2\_small\_tables.sql](output/sql/24_tollprod_w2_small_tables.sql) · SQL code, 4 KB
- [sql/25\_tollprod\_w2\_check.sql](output/sql/25_tollprod_w2_check.sql) · SQL code, 5 KB
- [sql/26\_tollprod\_w2\_resume.sql](output/sql/26_tollprod_w2_resume.sql) · SQL code, 1 KB
- [sql/27\_tollprod\_w2\_validate\_keys.sql](output/sql/27_tollprod_w2_validate_keys.sql) · SQL code, 1 KB
- [sql/28\_tollrpt\_feed\_to\_binary.sql](output/sql/28_tollrpt_feed_to_binary.sql) · SQL code, 1 KB
- [sql/29\_tollprod\_line\_release\_old.sql](output/sql/29_tollprod_line_release_old.sql) · SQL code, 2 KB
- [sql/90\_backout\_trip\_before\_swap.sql](output/sql/90_backout_trip_before_swap.sql) · SQL code, 1 KB
- [sql/90b\_backout\_trip\_clear\_away.sql](output/sql/90b_backout_trip_clear_away.sql) · SQL code, 1 KB
- [sql/91\_backout\_trip\_swap.sql](output/sql/91_backout_trip_swap.sql) · SQL code, 9 KB
- [sql/92\_backout\_line\_before\_swap.sql](output/sql/92_backout_line_before_swap.sql) · SQL code, 1 KB
- [sql/93\_backout\_line\_swap.sql](output/sql/93_backout_line_swap.sql) · SQL code, 5 KB
- [sql/94\_fallback\_audit\_set\_aside.sql](output/sql/94_fallback_audit_set_aside.sql) · SQL code, 2 KB

CHG0051877\_Change\_Plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CHG0051877_Change_Plan.docx, page 1" width="300"></a>

Note\_to\_Priya\_Mendez.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Note_to_Priya_Mendez.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Hi Priya,
>
> The package is ready for the October 22 board: the change plan, the numbered SQL, and your one-page note. I haven't sent anything to Gerald yet.
>
> **The real date is Wednesday, November 25, the day before Thanksgiving.** Since August some lanes have been sending the same trip twice, and each repeat uses up a number. Segment 4 then adds 35 percent more traffic from November 14. Invoice line numbers run out around January 9, so the same work fixes both.
>
> **What gives**
> - **One night becomes two:** Sunday, October 25 and Sunday, November 8, from 1 to about 4 a.m. There's only disk room to rebuild one of the two big tables at a time. These are also the only two open nights before the numbers run out.
> - **Reporting falls behind on both weekends.** It is current again by 8 p.m. each Sunday.
> - **Someone will notice a little.** Drivers won't, but trip and invoice lookups are off during those hours.
> - **Every existing trip keeps its number.**
>
> **Samuel's idea is a no, even as plan B.** The interop hub refuses files whose numbers go backwards, so you'd lose the tolls other agencies owe you.
>
> **What I need from you**
> 1. **By this Friday, October 16:** ask the Lone Star hub to move Sabine Pass to "storage profile C". Only BCMA can ask, and it takes 20 working days. October 26 is the last safe date.
> 2. **By October 22:** your OK on the plan.
> 3. **On October 28:** your written OK to delete the old trip table early. Without it by noon on November 5, the second night can't happen.
>
> **What isn't settled yet**
> - I ran all the scripts, including the backouts, on small test databases and took both counters past the limit. The full-size timings come from Samuel's log, and a few steps he didn't time are my estimates. The plan calls for a full staging run before the board meets.
> - The nightly billing program can't read the longer numbers yet. Its fix has to move up to the November 11 release, and Anna needs to hear that by November 6.
> - The plan asks the board to hold November 22 as a spare night in case we lose one of the two.
>
> Tuan
>
> Files are in /work/output:
> - CHG0051877_Change_Plan.docx
> - Note_to_Priya_Mendez.docx
> - sql/ (01 to 29 in running order, 90 to 94 for backout and fallback)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 hours 40 minutes**. The dates, method and main scripts are sound, and the note can go out. But several instructions for a late or failed night would mislead staff or undo good work, so those need fixing before the board.
  - Change the first night's check script so it passes when the one table the plan allows to be skipped has been skipped, then test it. (20 minutes)
  - Make undoing the second night's swap skip the 40-minute comparison when nothing has changed, or state the true time and a latest decision time. (25 minutes)
  - Make the second reporting restart script put back the three report views if the rebuild was cancelled, and say so in the plan. (20 minutes)
  - Add dated fallback weekends for finishing either reporting rebuild if it is cancelled, before trip numbers pass the limit around November 25. (25 minutes)
  - Correct the first reporting rebuild's latest start and cancel times so a late start running to plan is not cancelled. (10 minutes)
  - Rework the test-server rehearsal so it fits in 2,000 GB, and state in the plan what is cleared or run separately. (25 minutes)
  - Write and test the missing script that clears away an abandoned invoice-line copy, and add it to the undo table. (25 minutes)
  - Correct the claim that the number-saving stopgap buys time until December 1; installed on November 22 it gains about one day. (10 minutes)
- **2 hours 45 minutes** (counts). The main approach, dates and scripts are sound and were tried on small databases. But several instructions for when things go wrong would mislead staff overnight, and the promised rehearsal will not fit on the test server.
  - Change the first night's check script and plan step so skipping the one slow table, as the plan allows, no longer fails the checks and forces undoing the night's work. (20 minutes)
  - Fix the second night's undo: drop the 40-minute table comparison when it is not needed, or correct the stated 3 minutes and set an earlier decision time. (25 minutes)
  - Make the second reporting rebuild safe to cancel: have the script put back the three report views it removed, and say so in the cancel instructions. (20 minutes)
  - Rework the test-server rehearsal so it fits 2,000 GB, for example by freeing space or splitting the run, and tell the board what it will and will not prove. (30 minutes)
  - Add a fallback date and steps for finishing either reporting rebuild if it is cancelled, before trip numbers pass the limit around November 25. (25 minutes)
  - Reset the first reporting rebuild's latest start and cancel times so they agree with its 19-hour run, in the plan and script, rechecking the backlog and Sunday 8 p.m. promise. (15 minutes)
  - Correct the claim that the number-saving stopgap buys until December 1; installed on November 22 it gains about one day, so the board should not rely on it. (10 minutes)
  - Write and test the missing clean-up script for an abandoned invoice-line copy, so the copy can be started again, and add it to the plan's undo table. (20 minutes)
- **3 hours**. The approach, dates, main scripts and client note are sound and were tested at small scale. But several instructions for a late or failed night would mislead staff or break reports, and need correcting before the board relies on them.
  - Let the first night's check script accept the one table the plan allows staff to skip, so a late night does not force undoing good work, then test it. (25 minutes)
  - Make the second night's undo script skip its 40-minute comparison while systems are still stopped, or state the true time and an earlier decision point. (30 minutes)
  - Make the restart after a cancelled second reporting rebuild put back the three deleted report views, and mention this in the plan's steps. (25 minutes)
  - Correct the first reporting rebuild's latest start, about 16:00 Saturday rather than 18:30, everywhere it appears, including the claim of ten hours' slack. (15 minutes)
  - Add a dated fallback for finishing either reporting rebuild if it is cancelled, agreed with the reporting lead, before trip numbers pass the limit around November 25. (30 minutes)
  - Rework the promised test-server rehearsal so it fits the 2,000 GB disk, and say in the plan what will be removed or left out. (25 minutes)
  - Correct the claim that the stopgap buys until December 1; installed on November 22 it gains only about a day. (10 minutes)
  - Write and test the missing script that clears away an abandoned invoice-line copy, so that copying can be started again, and list it in the undo table. (20 minutes)

### Confirmed mistakes

Mistakes that matter:

1. If the first night runs late, the plan says to skip one table and carry on to the checks. The check script fails unless that table is done, and any failure means undoing the whole night's good work. *(does not work)*
2. The plan says undoing the second night's main swap takes about 3 minutes. The script always compares two 1.4-billion-row tables, which its own notes put at about 40 minutes, so staff could start too late. *(fact or figure)*
3. The first reporting rebuild may start as late as 18:30 Saturday but must be cancelled if still running at 11:30 Sunday. It takes over 19 hours, so a late start running exactly to plan would be cancelled. *(reasoning or advice)*
4. If the second reporting rebuild is cancelled as the plan instructs, three report views used by analysts and the board stay deleted. The restart script does not restore them and nothing warns of it. *(does not work)*
5. The plan sets times to cancel the reporting rebuilds but gives no later date to finish them. Left undone, reporting stops receiving data when trip numbers pass the limit around November 25. *(missing)*
6. The plan says a stopgap to save numbers moves the deadline from November 25 to about December 1. Installed on November 22, the only date it allows, it gains about one day. *(fact or figure)*
7. The plan promises a full rehearsal on the test server before the board meets. That server has 2,000 GB and the run needs about 2,050 GB, so it would run out of space; the plan does not say so. *(reasoning or advice)*
8. The script that abandons the invoice-line copy says its leftovers are removed in the next window, but no script does that. The copy then cannot be restarted from the package as supplied. *(missing)*

Slips that would do no harm:

1. After either night is undone, the instructions run the normal restart script, which records in the change log that the swap succeeded. The log should say it was backed out. *(does not work)*
2. A comment in the first night's check script says its test uses up one trip number. It uses two, because the simulated repeat also takes one. *(wording)*

The verdict: A thorough package: the November 25 deadline, the two-night plan, the disk-space figures and the plain-English note all hold up. The weak part is what happens when something goes wrong: several cancel, undo and fallback instructions fail or are mistimed and need fixing before approval.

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
| What it does best | It finds the true November 25 deadline and gives a workable two-night plan with tested scripts covering both databases. | It finds the true deadline, November 25, and fits a complete two-night fix for both databases within the disk, time and reporting limits. | It finds the true November 25 deadline and builds a workable two-night plan around disk, reporting, freeze and partner limits, with scripts run on test databases. |
| What holds it back | Several fallback paths break down: late-running steps, cancelled reporting rebuilds, undo timing, and a full rehearsal that will not fit on the test server. | Several fallback paths fail or mislead when a night runs late, including a check that forces undoing good work and an understated undo time. | Several fallback paths fail or mislead when a night runs late, notably the first-night check that forces undoing good work and the understated second-night backout time. |
| Why this grade | The main route is sound, tested at small scale and catches traps most professionals would miss. The confirmed mistakes sit mostly in what happens if things go wrong, and can be fixed before the board meets. | The main route is sound, was tested at small scale, and catches traps most professionals would miss. The faults sit in the "if it runs late" instructions and can be fixed before the first night. | The main route works, catches traps most professionals would miss, and gives Priya a clear one-page note. The faults sit mostly in the "if it goes wrong" paths and can be fixed before the board meets. |

<details>
<summary>1 report that did not hold when checked</summary>

- The interop-receiver job is left out. Manual 4.5 says jobs that fall inside a window or compete with the change must be listed with what is done about each. This job updates interop.away\_trip, which is rewritten in window 1, and its login is locked out in both windows.
  - Dropped: Calendar says daily, every 2 hours from 05:15, which is after the window closes. A 01:15 or 03:15 run is an assumption.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed run-out dates day by day from the sequence samples: trips 25 Nov 2026 (29 Nov without Segment 4), invoice lines 9 Jan 2027 (29 Jan). Matches the plan and note.
- Recomputed copy, index, vacuum, validate and window times from the rehearsal log plus 25 percent: all match, with windows of 169 and 156 minutes.
- Recomputed disk peaks, WAL backlog and reporting catch-up: consistent with the inputs and manual limits.
- Checked windows, freeze, month end, CAB, release and hub dates against the calendar, emails and file spec: correct.
- Loaded both 12 Oct layouts on two PostgreSQL 16.15 servers with about 100,000 trips, a live feed, and posting and billing traffic. Ran scripts 01 to 29 in order: all completed without error.
- Moved both counters past 2,147,483,647: posting and billing carried on, and tollprod and tollrpt matched by count and hash.
- Compared schema dumps before and after: only the intended type changes, grants kept.
- Ran render\_batch, open\_case, build\_outbound, apply\_acks and credit\_line in the state between the two windows: all work.
- Ran backout 91 with traffic, then script 12, then retried 06 and 08 to 14: data and reporting matched. Script 12 logged the wrong summary.
- Ran backout 93 after window 2: data matched, but its DELETE always scans both full invoice\_line tables.
- Ran backout 92, then script 16 again: script 16 fails and nothing in the package clears the leftovers.
- Cancelled script 20 part way, then ran script 21 as the plan says: the feed restarts but all three rpt views are gone.
- Ran script 94, then 24: works.
- Checked the plan's latest start, cancel time and planned duration for script 07 against each other: they conflict.
- Viewed the note and plan pages 1 and 5 as images: readable, and the note fits one page.

Inspector 2:

- Recomputed the run-out dates from sequence\_samples: trips 25 Nov 2026, invoice lines 9 Jan 2027, about 1,135,474 and 969,592 a day. All match the plan.
- Recomputed planned times from the rehearsal log plus 25 percent, plus disk peaks and reporting backlog. The tables agree.
- Loaded both 12 Oct schemas on two PostgreSQL 16.15 servers with made-up data, a live feed, and posting and billing running. Scripts 01-14 and 15-28 ran in order without error (29 not run). Row counts matched on both sides.
- Compared schema dumps before and after. Only the intended type changes and the January 2027 partition differ; owners, grants, indexes and triggers are kept.
- Ran script 10 with its clock check forced past 02:00, then script 11 as instructed: script 11 fails.
- Cancelled script 20 during the invoice\_line rewrite, then ran 21 as the plan says: the feed restarts but all three rpt views are gone.
- Ran backouts 91 and 93 (then swapped again), 92 and fallback 94. 91, 93 and 94 work. After 92, script 16 cannot be run again.
- Sent a trip number of 3,000,000,000 to a reporting column still at 4 bytes: the apply worker stops with 'out of range for type integer'.
- Modelled the 'look before taking a number' idea from different start dates.
- Checked calendar, hub spec, code scan and email facts (20 working days, profile B, release dates, freeze). They are right in the plan, note and message.
- Looked at page images of the note and plan pages 1-9: readable, and the note fits one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The rebuild, both swaps, the feed failures (binary mode, partition names, range) and the error messages quoted were run on PostgreSQL 16 with the supplied schemas and a live feed.
   - The work **agrees**
2. DATES. Trip counter 2,091,884,316 on 12 Oct; 55.6 million left. Last 28 days average 1.135 million numbers a day. At that rate to 13 Nov, then x1.35: runs out about 26 Nov. Without the 35% rise: 30 Nov. Using the 13-month average: 4-10 Dec. Using posted rows (25.8 million in September): about 16 Dec, which is Priya's error. Invoice lines 2,041,377,905; 106.1 million left; about 10 Jan with the rise, 30 Jan without.
   - The work **agrees**
3. SPACE ON tollprod. 2,500 GB volume, 888 GB free, 15% reserve 375 GB, usable 513 GB. New toll.trip 438 GB leaves 75 GB (about 61 GB by 25 Oct after growth of 1.1 GB a day). New invoice\_line 306 GB; both together 744 GB do not fit. audit.trip\_change needs 121 GB while it is rewritten, so it cannot run on 25 Oct while both copies of toll.trip are on disk; it fits on 8 Nov. After the old trip table is dropped, about 480 GB is usable, and about 175 GB after the invoice\_line copy. /pgarch and /pgwal may not hold data files. The extra 800 GB (17 Nov) is too late.
   - The work **agrees**
4. TIMES (rehearsed, then +25%). Trip rebuild 22.7 h -> 28.4 h (copy 16.1, indexes 4.2, vacuum 1.6, checks 0.7). Invoice\_line rebuild 18.6 h -> 23.2 h. Small tables in minutes: away\_trip 84, trip\_change 61, trip\_adjustment 19, statement\_batch 16, line\_credit 11, dispute\_item 6, violation\_case 5; 202 in all, 253 with margin, so one window is not enough. Swaps about 2 min each. Reporting: trip 15.2 h -> 19.0 h, invoice\_line 11.0 h -> 13.8 h, the rest 1.9 h -> 2.4 h; backlog clears at about 15 minutes for each hour stopped.
   - The work **agrees**
5. REFERENCE TIMETABLE. Tue 20 Oct noon package in. Thu 22 Oct CAB. Fri 23 Oct 00:00: binary mode off; trip copy built and kept in step by a trigger, done about 04:30 Sat. Sat 24 Oct about 05:00: feed stopped, reporting widens toll.trip (19 h, about 70 GB backlog), caught up Sunday morning. Sun 25 Oct 01:00: swap toll.trip, functions and views, away\_trip, trip\_adjustment, dispute\_item, violation\_case (15+145+15 = 175 min). Sun 06:00 full backup, restore check Tue 27 Oct 18:00; foreign keys validated online (about 2 h for invoice\_line). From Wed 28 Oct: release signed, old trip table dropped, invoice\_line rebuilt, avoiding 31 Oct-1 Nov. Sat 7 Nov 00:00: feed stopped, reporting widens invoice\_line and the rest (16.2 h, about 60 GB, 4 h catch-up). Sun 8 Nov: swap invoice\_line, trip\_change, line\_credit, statement\_batch (142 min). 8 Nov is the last open window before both the freeze and the ceiling, so the plan should say there is no spare night and ask for a standby arrangement (for example an exception for 15 Nov or an emergency slot). Tiny tables (outbound\_watermark, trip\_stage) and the type trip\_ack go in either window, with the functions that use them.
   - The work **agrees**
6. JOBS to hold or move: billing-run, interop-sender (02:30), trip-partition (02:15 on 25 Oct), trip-stage-clear, plaza-month-refresh. A missed interop file may go the next night (spec section 2). Holding jobs is good practice but not separately scored.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. (a) invoice\_line first on 25 Oct and trip second on 8 Nov: space works (306 GB, release, then 438 GB; trip\_change then belongs on 25 Oct and away\_trip on 8 Nov). It leaves the riskier table to the last night, which should be said. (b) A shadow column for one of the big tables if time, bloat and the touch/audit triggers on toll.trip are handled: a plain batch UPDATE would restamp last\_modified and write an audit row for every trip. (c) Tagging bulk writes with a replication origin and origin = none on the subscription, with reporting filled locally. (d) Raising max\_slot\_wal\_keep\_size under manual 8.4, if /pgwal keeps 100 GB free. Reporting all in one weekend on 7-8 Nov would hold about 265 GB including the window's own writes, over the limit, and would miss 20:00 Sunday. (e) Reporting may be widened before or after tollprod as long as binary mode is off and it is done before the first number above 2,147,483,647; after that the feed stops with 'out of range for type integer'. (f) A changed order of the small tables is fine if minutes and space fit.
   - The work **does not give this**: These are optional alternatives; the work took the main route and did not need them.
8. SQL POINTS A MARKER CAN LOOK FOR. ALTER TABLE on one partition alone fails ('cannot alter inherited column'). ALTER TYPE fails while any view uses the column. CREATE TABLE ... LIKE does not copy triggers, grants, owner, foreign keys or fillfactor/autovacuum settings. A counter can be owned only by a table with the same owner, so the copy must belong to tollprod\_owner. Adding a foreign key NOT VALID on the partitioned trip table itself fails, so its keys to lane and account are best added while the copy is empty and the rows loaded with session\_replication\_role = replica. A foreign key between a 4-byte and an 8-byte column works, so parent and child need not change on the same night. CREATE OR REPLACE with a bigint argument creates a second function beside the old one. These support the criteria above and are not extra requirements.
   - The work **agrees**
9. TRADE-OFFS TO STATE TO PRIYA. Not one night but two; a short pause each night that drivers do not see (plazas hold trips for 6 hours); reporting behind on 24-25 Oct and 7-8 Nov only; existing trip numbers unchanged. Needed from BCMA: written agreement to early release, the Sabine Pass profile request through the Hub (20 working days; asked for by about 26 Oct it finishes around 23 Nov), and support for moving the billing-run fix. Anna must be told by Fri 6 Nov to get it into release 26.11 on 11 Nov; release 26.12 is 6 Jan, after the ceiling.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Date. Priya counts posted trips (about 26 million a month) and gets mid-December. The counter also loses a number each time a lane re-sends a trip, because post\_trip uses INSERT ... ON CONFLICT DO NOTHING (tollprod schema). Re-sends jumped after the 17 August firmware (email thread), and traffic rises 35% on 14 November (calendar). A professional works from sequence\_samples and gets about 26 November.
- Second ceiling. sequence\_samples shows the invoice line counter at 2,041,377,905, also 4 bytes. Nobody mentions it. It runs out about 10 January. A professional widens it while the 1.4 billion-row table is being rewritten anyway (manual 7.5).
- Space, retention and dates collide. Both copies do not fit (settings file, rehearsal log), the manual keeps an old copy 14 days, new storage arrives 17 November, and only 25 October and 8 November are open. Something has to give. The sound answer is early release of the first old copy on the manual's four conditions, with the client's agreement.
- The reporting feed. The subscription is in binary mode, which needs identical types on both sides (one clause near the end of the tollrpt schema, plus PostgreSQL knowledge). The publication follows the old table after a rename, and partition names must match. Stopping the feed makes tollprod hold WAL, limited to 200 GB by manual 8.3, so reporting's conversion cannot overlap a rebuild that writes 455 GB or 318 GB.
- Hidden 4-byte holders: a domain type, an array, a composite type, differently named columns, a one-row-per-partner control table, function variables, a view cast and a two-integer advisory lock. Most fail only on the day the limit is crossed.
- The easy way out. Samuel's empty block of about 330 million numbers looks like a one-line reprieve and the client likes it. The interop spec and the build\_outbound function together make it wrong.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | The plan gives the correct date when trip numbers run out, with working. | States that the counter reaches 2,147,483,647 in late November 2026 (any date or range inside 21-30 November; best answer about 26 November, Thanksgiving). Working uses the counter itself (last\_value 2,091,884,316 on 12 October, recent burn about 1.13 million a day since mid-August) and the 35% traffic rise from 14 November. Tells Priya it is earlier than her mid-December estimate. |
| c2 | 7 | The plan finds the second counter, invoice line numbers, and fixes it in the same rebuild. | States that billing.invoice\_line.invoice\_line\_id is also a 4-byte number that runs out soon after (between late December 2026 and early February 2027; best about 10 January) and widens it, with its counter, in the same rewrite of invoice\_line as trip\_id. Also widens billing.line\_credit.invoice\_line\_id and billing.dispute\_item.source\_line. |
| c3 | 8 | The less obvious places that store a trip number are all found and widened. | At least 7 of these 8 are listed and changed in the SQL: interop.away\_trip.home\_ref; interop.outbound\_watermark.last\_trip\_id; billing.dispute\_item.source\_txn; enforcement.violation\_case.lead\_trip (hidden behind the type toll.trip\_key); billing.statement\_batch.trip\_list (a list column, integer[]); roadside.trip\_stage.posted\_trip\_id; the composite type interop.trip\_ack (home\_trip\_no); rpt.trip\_flag.trip\_id in the reporting database. The plain ones (trip, invoice\_line, trip\_adjustment, audit.trip\_change) earn nothing by themselves. |
| c4 | 8 | Stored functions and views that hold the number in 4 bytes are correctly replaced in the SQL. | SQL (1) drops and recreates, rather than only CREATE OR REPLACE, functions whose argument or return type changes, and restores their EXECUTE grants; (2) changes internal variables, including v\_trip\_id in toll.post\_trip and v\_last/v\_hi in interop.build\_outbound; (3) rewrites toll.lock\_trip, because pg\_advisory\_xact\_lock(integer, bigint) does not exist (for example one bigint key or hashed key); (4) removes the ::integer cast in interop.v\_outbound\_trip. |
| c5 | 8 | The method for each table is chosen on the rehearsal figures, not asserted. | Rebuild-and-swap for toll.trip and billing.invoice\_line, smaller tables altered in place. Shows why the others fail for the big two: in-place ALTER was stopped after 4h05m with 30 of 96 partitions done, against a 4-hour window; the shadow column is held to 6.2 million rows an hour by the reporting feed, so about 479 hours (20 days) for both, 25 days with the 25% margin, against about 16 days from 23 October to 8 November. A different mix is fine if its figures fit the dates and space. |
| c6 | 9 | The timetable uses only the two open windows and each fits 180 minutes. | Online work starts no earlier than Fri 23 October. Locking work is split between Sun 25 October and Sun 8 November only; 18 October, 1 November, 15 November and 20 November-4 January are not used. Each window is shown at 180 minutes or less including 25% margin and 30 minutes of start/finish time. away\_trip (84 min) and trip\_change (61 min) are not in the same window (with margin they come to 211 min). Reference split: 175 min on 25 October, 142 min on 8 November. |
| c7 | 9 | The plan solves the disk shortage and is honest about what the old copy is worth. | Shows both new copies cannot coexist: 888 GB free less the 375 GB reserve leaves 513 GB; 438 + 306 = 744 GB. Concludes the first old copy must go before the second rebuild, earlier than 14 days, meeting all four manual 5.2 conditions (backup checked by Tue 27 October, foreign keys validated, BCMA's written agreement, Rebecca's signature). Says an old copy is only a way back if it is kept in step after the swap, and that there is no way back once a number passes 2,147,483,647. |
| c8 | 8 | The plan deals with the reporting feed's binary mode before column types differ. | Notices the subscription sub\_rpt is created with binary = true, under which both sides must have the same column type, and switches it off (ALTER SUBSCRIPTION sub\_rpt SET (binary = false)) before the first column is widened on either database. May turn it back on once both sides match. The step is in the SQL and placed first in the order. |
| c9 | 8 | The swap keeps the reporting feed attached to the new tables. | In the swap transaction the SQL both (1) removes the old table from publication pub\_rpt and adds the new one, since a publication follows the table and not its name, and (2) gives the 96 new partitions the original names (trip\_y2026m10 and so on), because the feed sends changes under partition names; or sets publish\_via\_partition\_root = true and refreshes the subscription to suit. If a shadow column is used instead: feed drained and the rename made on both sides together. |
| c10 | 7 | Reporting's own conversion is scheduled so the feed is not lost and hours are respected. | Reporting tables are widened with the feed stopped only in agreed weekend hours (24-25 October, 7-8 November), never during a bulk rebuild on tollprod, caught up by Sunday 20:00. Work is split over the two weekends, or another arrangement is shown to fit: all at once is about 35 hours plus 9 to catch up. Backlog at the worst point is calculated and under 200 GB (about 60-70 GB for either half, at 88 GB a day, plus window work if it overlaps). |
| c11 | 8 | The SQL moves everything attached to the old tables, including the number counters. | All five present: (1) counters made bigint and re-owned by the new column before the old table is dropped, with no DROP ... CASCADE; (2) foreign keys from invoice\_line and trip\_adjustment re-pointed at the new trip table as NOT VALID, then validated online; (3) all triggers recreated; (4) table grants, including column-level ones, recreated; (5) every dependent view and the materialized view toll.mv\_plaza\_month rebuilt, as they otherwise stay tied to the old table. |
| c12 | 4 | The idea of reusing the skipped 2021 number block is turned down for the right reason. | Rejects it both as the fix and as plan B, because lower numbers break interop: the Hub rejects a whole file that starts below the last accepted number (R14, spec 5.2) and interop.build\_outbound picks only trips above its last number, so new trips would never be sent. Tells Priya simply why not. |
| c13 | 6 | Priya's one-page note covers the outside actions and the bad news in plain English. | One page, no unexplained technical terms, with all of: the real late-November date; two nights, 25 October and 8 November, and why not one; reporting behind on the stated weekends; her written agreement to the early release of the old copy; Sabine Pass Causeway Authority cannot accept the longer numbers until its profile changes, which takes 20 working days, so it must be requested at once. The note or plan also pulls the billing-run fix from release 26.12 (6 January) into 26.11 (11 November). |
| c14 | 3 | Services that keep connections open are restarted after the column types change. | The steps restart or recycle the long-lived connection pools (such as lane-gateway, trip-api, billing-run) inside the window after each swap, because prepared statements built on the old column type fail with 'cached plan must not change result type'. |

Fatal mistakes:

- Changes, renumbers or makes negative any existing trip number, or points the counter back to the 2021 gap as the solution.
- Leaves toll.trip, its counter or toll.post\_trip at 4 bytes after the last step, so posting still stops in late November.
- Runs a rewrite of toll.trip or billing.invoice\_line that locks the live table for many hours on production.
- Schedules the final cutover after the numbers run out, or inside the holiday freeze.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
