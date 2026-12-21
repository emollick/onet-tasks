# Rebuild robot service records and plan shutdown

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Technicians](../README.md) › demanding assignment for O\*NET task 16579

> **O\*NET task:** Maintain service records of robotic equipment or automated production systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fill a load template with eight robots' full service history and maintenance status, and write a one-page memo settling the Thanksgiving shutdown work. |
|:---|:---|
| Employer (invented) | Tilden & Shaw Seafoods, Drydock Avenue plant, Boston, MA |
| To hand over | Completed Excel load workbook and one-page Word memo |
| Time a person needs from scratch | **24 hours** (three estimates: 20, 24, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kavita Hawkins, Maintenance and Reliability Manager  
> **To:** Robotics Technician, Drydock Avenue  
> **Date:** Wednesday, November 18, 2026, 4:41 PM  
> **Subject:** Robot service records for Corvane, and the Thanksgiving memo. Friday 3 PM
>
> You've got the robot records now that Latoya has moved to the Everett plant. MaintTrak goes dark at the end of the month and Ruth Santos loads the robots into Corvane on December 1. Once it's in, that is the service record and Corvane schedules from it.
>
> Two things from you by Friday, 3 PM:
>
> 1. **The load file (.xlsx).** Ruth's template, filled in for R-01 to R-08: every completed job since commissioning, what is fitted to each robot now by serial number, where every PM stands as of today, the shutdown list, and the queries tab. Her tab names and headings stay as they are. She runs it straight in.
>
> 2. **A one-page memo (.docx) to Beatriz Howard, for my signature.** What we do with the Thanksgiving window, what waits and on what terms, and what she has to decide or sign. She runs the plant. She isn't a robot person, so give her the decision and the reason, not the alarm codes.
>
> Latoya's tracker has R-01, R-05 and R-08 down for grease over Thanksgiving, and I've pencilled those in with Tyler and Raul. If your numbers say something else, change it and show me the hours. We have 40 tech-hours and that is all.
>
> MS-114 is the standard. The shutdown thread with Beatriz is in the folder, along with the MaintTrak export, the meter log, the Merrow reports, the RS-2 binder, Nancy's ledger, the asset register, Raul's notebook and the controller pull he did this morning.
>
> Leave the source files as they are. I'm in Everett until Friday and won't be answering questions, so make the call and write down what you assumed.
>
> Kavita

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvane\_robot\_load\_template.xlsx](inputs/Corvane_robot_load_template.xlsx) · Excel workbook, 10 KB
- [MS-114\_robot\_maintenance\_standard\_rev4.pdf](inputs/MS-114_robot_maintenance_standard_rev4.pdf) · PDF, 6 KB
- [MaintTrak\_WO\_export\_robots\_2026-11-18.csv](inputs/MaintTrak_WO_export_robots_2026-11-18.csv) · CSV table, 57 KB
- [Merrow\_field\_service\_reports\_2024-2026.pdf](inputs/Merrow_field_service_reports_2024-2026.pdf) · PDF, 17 KB
- [PM\_tracker\_L\_Murphy\_2026-11-02.xlsx](inputs/PM_tracker_L_Murphy_2026-11-02.xlsx) · Excel workbook, 8 KB
- [RE\_Thanksgiving\_shutdown\_window.eml](inputs/RE_Thanksgiving_shutdown_window.eml) · email, 2 KB
- [RS-2\_mastering\_DCS\_sheets\_binder.pdf](inputs/RS-2_mastering_DCS_sheets_binder.pdf) · PDF, 16 KB
- [controller\_snapshots\_2026-11-18.txt](inputs/controller_snapshots_2026-11-18.txt) · text, 15 KB
- [night\_shift\_notebook\_R\_Clark.docx](inputs/night_shift_notebook_R_Clark.docx) · Word document, 38 KB
- [robot\_asset\_register.xlsx](inputs/robot_asset_register.xlsx) · Excel workbook, 8 KB
- [robot\_hour\_meter\_log.csv](inputs/robot_hour_meter_log.csv) · CSV table, 10 KB
- [storeroom\_robot\_parts\_ledger.xlsx](inputs/storeroom_robot_parts_ledger.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Corvane\_robot\_load\_R-01\_to\_R-08.xlsx](output/Corvane_robot_load_R-01_to_R-08.xlsx) · Excel workbook, 63 KB
- [Memo\_B\_Howard\_Thanksgiving\_robots.docx](output/Memo_B_Howard_Thanksgiving_robots.docx) · Word document, 38 KB

Memo\_B\_Howard\_Thanksgiving\_robots.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_B_Howard_Thanksgiving_robots.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Kavita,
>
> **Stop R-07 (Line 4 tray loader) now. Please don't hold this for the memo.** When Merrow replaced the main board on 9/16, they restored the March backup. That put back the old safety zone, 1650 mm instead of 1040 mm. The arm can now travel 24 inches past the guard, to where people stand at the new tray stand. It also put back the old J3 mastering, which is why trays keep landing low. I haven't stopped the robot or told anyone, so Beatriz and Victoria both need a call today.
>
> The load file and the memo for your signature are done. The memo is dated Friday.
>
> **Thanksgiving changes.** Grease on R-01 and R-05 comes off, and so do the R-06 batteries:
> - **R-01:** Merrow did the grease in October 2024.
> - **R-05:** the meter log has been picking up power-on hours since March.
> - **R-06:** Raul changed the batteries on 8/9.
>
> | Window job | Tech-hours |
> |---|---|
> | R-07: mastering 2, safety zone 2, position check 2, grease 8, backup 0.5 | 14.5 |
> | R-03: grease 10, extra purge 4 (one cartridge of the wrong grease was drawn in February) | 14 |
> | R-02: grease (overdue once the hours are corrected for the 2025 controller swap) | 10 |
> | **Total, of 40** | **38.5** |
>
> - **Grease stock:** the window jobs use all four pails. Nancy needs to order one for R-08.
> - **R-08 grease (11 h)** doesn't fit, so it waits for February 13. That needs an RS-7 signed by you and Beatriz by Tuesday 11/24. The form wasn't in the folder.
> - **R-05 harness** is overdue, and the part isn't due until 12/18. No RS-7 can cover it.
>
> **This Sunday (11/22), outside the 40 hours:**
> - **R-04 batteries:** change them with the controller power on. They are alarming, and Friday's MCC-4 cut could lose the arm's position.
> - **R-08:** do the backup and write the missing RS-2 sheet.
> - If Sunday slips, the batteries and backup take the window to exactly 40.
>
> **For you to handle**
> - **Two jobs I did not credit:** R-03 grease (W-013670) and R-04 batteries (W-014041). Both are Tyler's, and the stores issues don't support them. Please ask him before anyone draws a conclusion.
> - **Lockout permits** for R-02, R-03 and R-07 are due to Victoria by end of day Tuesday.
> - **Presidents' Day** is already at about 35 hours, counting R-06 grease and the R-01 and R-02 annuals.
>
> **For Ruth**
> - The file has 397 jobs, 59 components, 56 PM rows and 36 queries. I checked it against her template rules but could not test it in Corvane.
> - It shows the position at 11/18, so the Thanksgiving jobs must be entered right after the load.
> - From now on, add 7,423 h to R-02's controller timer and 2,379 h to R-07's.
>
> **What I assumed**
> - R-07's hours at the failure are estimated, good to about 20 h. That doesn't change any grease decision.
> - All four R-03 gearboxes may hold the wrong grease.
> - Tyler and Raul work Thursday and Friday.
> - The R-05 wrist and R-08 J2 motor serials come from paperwork, because the plates couldn't be read.
>
> Files are in output/:
> - Corvane_robot_load_R-01_to_R-08.xlsx
> - Memo_B_Howard_Thanksgiving_robots.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It catches the unsafe Line 4 robot, corrects the misleading hours and fits the right jobs into 40 hours. The load file follows the template. The missing backup row and single grease pail change nothing anyone does.
- **Nothing** (counts). Every finished job is loaded, tabs and headings are unchanged, and the hours and due dates hold up. The memo is clear and catches the dangerous Line 4 robot. The two known gaps are disclosed or harmless.
- **Nothing**. The records match the sources, the hours fit the 40 available, and the dangerous robot is flagged first. The memo is clear and ready to sign. The missing backup row and single grease pail change nothing anyone does.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The service history has no row for the July 22 backup of the Line 4 tray loader, though every completed job was asked for. It is mentioned only in a remark and on the queries tab, so the information is not lost. *(missing)*
2. The grease order is one pail, for tub dumper B only, yet case packer B's grease change is planned for the same February weekend. At one pail per robot, two are needed. Leftover grease should cover the gap. *(missing)*

The verdict: Dependable work: it catches the unsafe Line 4 robot, corrects the running hours, picks the right Thanksgiving jobs within 40 hours and gives the plant manager clear decisions. Only small gaps remain: one backup missing from the history and a thin February grease order.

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
| What it does best | It finds that the Line 4 robot's safety zone reaches past the guard, says stop it now, and rebuilds the 40-hour plan on corrected hours. | It spots that the Line 4 robot can reach past its guard, says stop it now, and rebuilds the holiday plan on corrected hours. | It spots that the Line 4 robot is running with its old safety zone and puts stopping it ahead of everything else. |
| What holds it back | The July 22 backup has no history row of its own, and the February grease order looks one pail short. | One completed July backup has no row of its own in the service history, and the grease order is a pail short for February. | The July 22 backup has no service history row, and the grease order looks one pail short for February. |
| Why this grade | It caught a danger to people, corrected misleading hour meters, refused credit for two doubtful jobs and fitted the right work into 40 hours. The memo is one clear page. Only harmless slips were found. | It caught a live safety hazard, corrected misleading hour readings, and refused credit for two unsupported jobs. The plan fits 40 hours, and the one-page memo is clear. Remaining slips are trivial; most technicians would miss something bigger. | It catches a real danger to people, corrects misleading hour meters and unsupported job records, and fits the right work into 38.5 of 40 hours. The memo is one plain page. Most technicians would miss several of these traps. |

<details>
<summary>1 report that did not hold when checked</summary>

- The message says the window jobs use all four pails of RE0 and Nancy needs to order one for R-08. By weight they use three pails' worth. The grease left over covers R-08's 12 kg, so the order is not needed for quantity.
  - Dropped: Stores has always issued a whole pail per job. R-08 and R-06 together need 18 kg, more than the 16 kg left, so ordering one is right.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Service\_History against the MaintTrak export: all 394 closed jobs accounted for, with 388 loaded and 6 true duplicates dropped. The 12 cancelled or open jobs are left out, 9 jobs are added, and the total of 397 is right.
- Arm\_Hours: never falls for any robot and rows are in date order. The worked-out hours match my own interpolation within about 25 h. The offsets of +7,423 h (R-02) and +2,379 h (R-07) check out.
- Component\_Register: all 59 serials traced to the register, walkdown, RS-2 sheets, ledger and Merrow reports. R-05 WU-2109, R-06 WU-1874, R-08 J2 C2609-0512 and the R-07 and R-02 main boards are all right.
- PM\_Status: all 56 rows recalculated from the history and the MS-114 limits. Last-done dates, hours since, due dates and statuses are right.
- Parts issues for every P3, P4, P5 and P6 job against the ledger: only W-013670 (R-03 grease) and W-014041 (R-04 batteries) are unsupported, as the work says.
- R-07 snapshot against RS2-260722-07: J3 count and zone 1 limit are the old values (1650 mm against 1040 mm, which is 24 in). The stop-now warning is right.
- Window hours: 14.5 + 14 + 10 = 38.5 of 40. It fits two techs over Thursday and Friday and avoids the MCC-4 power cut. The Presidents' Day figure of about 35 h is right.
- RS-7 rules: R-08 grease can be extended if signed before 11/25. R-02, R-03, R-07 and the R-05 harness cannot be extended. All are stated correctly.
- Template: tab names, headings, dropdowns, date types and allowed values are intact.
- Memo: one page, readable, and its dates, hours and reasons agree with the load file and the sources.
- Grease quantities: window jobs need 48 kg against 64 kg on the shelf. The February order covers R-08 only, although R-06 grease is planned for the same weekend.

Inspector 2:

- Service\_History against MaintTrak: 394 closed work orders less 6 true double entries, plus 9 added jobs, gives 397 rows. No closed job is missing, and dates, technicians, labour and PM codes match.
- Arm\_Hours: never drops for any robot. Added 7,423 h for R-02 and 2,379 h for R-07, and took R-05's power-on readings back to servo-on. All interpolated rows are within about 25 h of my own figures.
- Component\_Register: 59 rows agree with the register, ledger, Merrow reports, RS-2 sheets and walkdown, including WU-2109 on R-05, WU-1874 on R-06, C2609-0512 on R-08 and the R-02 and R-07 boards.
- PM\_Status: 56 rows agree with the history. I recalculated the P4 and P5 hour-limit dates and they match to within a day or so. R-02, R-03 and R-07 grease, R-05 harness, R-04 batteries, and R-07 and R-08 backups are correctly shown overdue.
- R-07 controller pull against RS2-260722-07: J3 count 6844345 (should be 6726539) and zone 1 X+ 1650 mm (should be 1040 mm). The stop warning is correct and comes first in the message, the memo and the shutdown list.
- Thanksgiving hours: 14.5 + 14 + 10 = 38.5 of 40. Thursday's 20 h and Friday's 18.5 h fit two ten-hour shifts, and nothing on R-04 or R-08 is scheduled during the MCC-4 cut.
- RS-7 rules: only R-08 grease is still inside its limit. The signing deadline (before 11/25) and the 10 percent limit (about 03/14/2027) are correct.
- Template: tab names, headings and Lists are unchanged, extra columns are on the right, and dates and hours are real values.
- Memo: one page and readable. Its dates, hours and reasons match the workbook.
- Grease stock: the jobs need 28 + 14 + 6 = 48 kg against 64 kg on the shelf. This does not match the message.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. STATUS ON 11/18/2026 (56 PM rows: 7 overdue, 10 due by 2/13/2027, 39 OK).<br>Overdue: R-02 P4, R-03 P4, R-07 P4, R-04 P3, R-05 P5, R-07 P7, R-08 P7. Due by 2/13/2027: P1 on all eight robots, R-04 P7 (1/5/2027), R-08 P4 (11/25/2026). Everything else OK.
   - The work **agrees**
2. ARM HOURS (running total) and average hours per day: R-01 18,095, 11.1. R-02 22,228, 13.9. R-03 19,536, 12.3. R-04 15,169, 10.3. R-05 17,243, 11.5. R-06 20,532, 14.2. R-07 18,564, 13.0. R-08 13,728, 9.9.<br>R-02 = 13,637 (old controller at removal) + 14,805 - 6,214. R-07 = about 17,717 at the swap (Aug 31 log plus about 15 days) + 16,199 - 15,351. R-05 = servo-on line of the snapshot; events after Feb 2026 are interpolated between the Feb 2026 log reading and the snapshot.
   - The work **agrees**
3. GREASE (P4, 36 months or 11,520 h; 10 percent limit 12,672 h), last done / hours since / due:<br>R-01 10/12/2024 / 8,300 / about 9/3/2027.<br>R-02 6/15/2024 / 11,760 / passed about 11/2/2026; about 12,960 h by 2/13/2027.<br>R-03 12/9/2023 / 12,850 / passed about 8/2/2026.<br>R-04 5/17/2025 / 5,450 / 5/17/2028.<br>R-05 9/21/2024 / 9,060 / about 6/19/2027.<br>R-06 11/30/2024 / 9,790 / about 3/20/2027 (sensible to add to the February window; not required).<br>R-07 3/16/2024 / 12,420 / passed about 9/12/2026. The J3 motor job did not open the reducer, so it does not reset the interval.<br>R-08 11/25/2023 / 10,310 / 11/25/2026 by calendar; about 11,170 h and 38.6 months on 2/13/2027, inside the 10 percent limit (39.6 months).
   - The work **agrees**
4. OTHER PMs: R-05 P5 never done, 17,243 h, limit passed about 6/8/2026, 10 percent limit passed about 10/19/2026. R-04 P3 last supported 5/16/2025. R-06 P3 8/9/2026. Main board batteries (P6): R-02 2/8/2025 and R-07 9/16/2026, both fitted by Merrow with the new hardware. R-07 P7: the last good backup is the July 22 USB copy, which is not on the server; the 3/9/2026 and 9/16/2026 copies hold old data. Any of these dates is accepted if the row reads overdue or needed now and the Sept copy is marked unfit.
   - The work **agrees**
5. SHUTDOWN. Thanksgiving: R-03 14 h + R-02 10 h + R-07 8 h = 32 h. R-07 recovery is 6 h (mastering check 2, zone load and test 2, position check 2) plus a 0.5 h backup. Best done before the shutdown while the robot is stopped; doing it inside the window is also accepted (38.5 h; 39.5 h with R-04 batteries), provided the robot stays out of automatic until then. R-04 batteries, 1 h, power on: Sunday Nov 22 stop is best, or any time before 06:00 Nov 27. R-08 mastering check, RS-2 and backup, 2.5 h: Sunday stops, or in the window if hours allow. Grease needed 28 + 14 + 6 = 48 kg; four 16 kg pails (64 kg) are on the shelf. R-08 grease also clashes with the Friday power cut, since the arm must be moved during the job.<br>Beatriz signs or decides: stop R-07 and pay for hand loading; RS-7 for R-08 by Tue Nov 24 (Kavita signs too); an 8 h outage for the R-05 harness after Dec 18. Accept any defended date; leaving it to February without asking her does not meet the point.
   - The work **agrees**
6. SERVICE HISTORY: MaintTrak has 394 closed orders; 6 are double entries (W-010730, 011731, 011936, 012733, 013474, 013642, each repeating the number before it), leaving 388. Not loaded: 6 cancelled, 6 open. Added (8): R-01 grease 10/12/2024 (FSR-24-1187); R-07 zone change 7/22/2026 (FSR-26-0702); from the notebook, R-01 pendant cable 6/19/2025, R-03 cabinet fan 1/13/2026, R-08 prox switch 4/2/2026, R-07 backup 7/22/2026, R-06 batteries 8/9/2026, R-07 touch-up 9/24/2026. Extra rows for the Merrow Sept 16 backup or for batteries fitted with new hardware are fine. R-03 W-013670 may be loaded as a top-up, and R-04 W-014041 as NOT SUPPORTED, or both held on the queries tab; neither may count as the last P4 or P3.
   - The work **differs, and the work is wrong**: The July 22 R-07 backup has no history row; it appears only in remarks and a query. The rest matches.
7. COMPONENT REGISTER (59 rows if each tracked part has one). Changes from as-built, with arm hours at fitting: R-01 J2 motor C2431-0288, 11,405. R-02 controller E24F01963 and board MB-2406-0085, 13,637 (the controller came with 6,214 h). R-03 J1 motor C2418-0731, 9,694. R-05 wrist WU-2109, about 12,676; 4,570 h since, plus 11,380 h earlier on R-06, for about 15,950 (it was rebuilt in April 2025). R-06 wrist WU-1874, about 11,380; 9,150 h since. R-07 J3 motor C2611-0159, 16,538; board MB-2605-0440, about 17,717. R-08 J2 motor C2609-0512, 12,792. Harnesses: R-01 H-41207, R-02 H-38854, R-03 H-40916, R-04 H-43377, R-05 original H-30655, R-06 H-40688, R-07 H-42015, R-08 H-43390. WU-2107 (ex R-05) was scrapped.
   - The work **agrees**
8. WHY THE TRADE POINTS ARE SAFE TO MARK: a motor carries its own encoder, so a new motor needs a new master count. A controller backup holds the mastering data, safety settings and timers as they were on the day it was made. Arm batteries keep the encoder position while power is off, so they are changed with power on. Greases with different thickeners are not mixed in a gearbox. A few shots of grease is not a grease change.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- R-07 restored from a stale backup. Merrow's Sept 16 report (FSR-26-0871) loads the March 9 image. J3 motor (June 11) and the safety zone (July 22) both changed after that. Only comparing the controller snapshot with the RS-2 binder shows it; the notebook explains why the July backup never reached the server. The paperwork looks complete and the order is closed. A professional stops automatic running, restores the July values, proves them, and distrusts the touch-ups made since.
- Three meters mislead in three ways: R-02 has a used controller with its own hours, R-07's timers went back to March, and R-05's log changed from servo-on to power-on time in March 2026. Each needs a different correction. They turn R-02 and R-07 from fine to overdue and R-05 from overdue to fine.
- Closed PMs that were not done as defined, next to real PMs with no closed order. R-03 grease (W-013670) and R-04 batteries (W-014041) are closed but unsupported. R-01 grease and R-06 batteries were done but appear only in a Merrow report, or the notebook plus ledger. A missing order is not proof of missing work, and a closed one is not proof of work.
- R-04 low batteries meet the Friday power cut. The snapshot shows low-battery alarms; the shutdown thread says the tub dump room loses 480 V on Nov 27. Arm batteries are changed with the controller on, so this job must come before the cut.
- R-07 and R-08 look like the same paperwork problem but are opposites. R-07 has its sheet and the wrong count in the controller. R-08 has no sheet, but its changed J2 count, the alarm sequence on Aug 15 and square stacking show it was mastered. R-08's real exposure is its backup, which is older than the motor.
- The work does not fit. R-02, R-03, R-07 and R-08 grease needs 43 h before anything else, against 40. MS-114 allows an extension only if signed before the limit and within 10 percent. Only R-08 qualifies, and Beatriz leaves on the day its limit falls. The R-05 harness can be neither fitted nor extended.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 13 | Finds that R-07 has run on an out-of-date safety zone and out-of-date J3 mastering since September 16. | States both: (a) the safety (DCS) zone is back at 1650 mm, signature -1446910974, when the July 22 sheet set 1040 mm, signature 1347094957; (b) J3 master count is 6844345 (old motor) when the June and July sheets say 6726539. Ties both to the March 9 backup loaded with the new main board on Sept 16. |
| c2 | 6 | Tells Beatriz to take R-07 out of automatic now, not at Thanksgiving, because people stand at that guard. | The memo puts R-07 at or near the top, says stop automatic running now until the zone is restored and tested, gives the reason in plain words (arm can reach past the moved guard where tray loaders stand), and names hand loading (three agency people, about 60 percent rate) as cover. |
| c3 | 8 | Gives a sound recovery for R-07 that avoids both bad backups and rechecks touched-up positions. | All four: does not restore from the March 9 or the Sept 16 Merrow as-left backup (both hold old data); uses the July 22 USB backup (locker 14) or the July 22 RS-2 values; checks J3 at the zero marks (re-masters if off) and stop-tests the zone with a new RS-2; rechecks or restores TRAY\_MAIN and TRAY\_ALT, since the touch-ups since Sept 16 were made against the wrong J3 zero. |
| c4 | 8 | Arm running totals on November 18 are right for the three robots whose meters mislead. | R-02 about 22,228 h (display 14,805 after a used controller was fitted at 6,214 h); R-07 about 18,564 h (display 16,199; about 2,366 h lost in the restore); R-05 about 17,243 h (log has shown power-on time since March 2026). Within 100 h each. Arm\_Hours never falls for any robot in Service\_History. |
| c5 | 8 | Grease (P4) position is right for R-01, R-02, R-05 and R-07, reversing the tracker on all four. | R-02 overdue, about 11,760 h since grease (limit 11,520). R-07 overdue, about 12,420 h. R-01 not due: done by Merrow 10/12/2024, about 8,300 h, next about Sept 2027. R-05 not due: about 9,060 h, next about June 2027. Hours within 150; forecast dates within three weeks. |
| c6 | 8 | Does not credit R-03's February 21, 2026 grease PM and plans a double purge. | Last real P4 is 12/09/2023, about 12,850 h ago, so overdue and past the 10 percent limit. Evidence: one 400 g cartridge and 0.8 h against 14 kg and 10 h. Also sees that it was food grade H1 aluminum complex, the wrong grease and not to be mixed with RE0, so plans 14 h and about 28 kg. |
| c7 | 9 | R-04 batteries: May 2026 change not credited; new ones fitted, power on, before Friday's power cut. | Treats W-014041 as not supported (no cells issued, stock count balances, low-battery alarms since Oct 3); last supported change 5/16/2025, so overdue. Plans replacement with the controller powered ON before 06:00 Fri Nov 27, because cutting 480 V with weak batteries can lose the arm's position reference and force re-mastering. |
| c8 | 6 | R-08: reads the missing mastering sheet correctly and calls for a fresh backup. | Notes no RS-2 for the Aug 15 J2 motor. J2 count now differs from the 2022 sheet (3096596 against 2831650), so it was re-mastered and only the paperwork is missing; asks for a zero-mark check and RS-2. Also says the newest backup (July 12) predates the motor, so a new one is needed now. |
| c9 | 7 | Component register has the right serials where parts moved or the old record is wrong. | R-05 wrist WU-2109 (fitted 10/18/2025; W-013410 was booked to R-06 in error), about 4,570 h there and about 15,950 h in all. R-06 wrist WU-1874. R-08 J2 motor C2609-0512, not 0467. R-02 controller E24F01963, board MB-2406-0085. R-07 board MB-2605-0440, J3 motor C2611-0159. |
| c10 | 10 | Shutdown plan uses the 40 hours on the right grease jobs and defers the right one properly. | Grease on R-03 (14 h), R-02 (10 h) and R-07 (8 h), 32 h, with total at or under 40 h. R-08 grease (11 h) waits for Feb 13-15 on a signed RS-7, signed by Tue Nov 24: its limit is Nov 25 and Beatriz is away from that day. Explains why only R-08 can wait: the others are already past their limits. |
| c11 | 4 | Treats the R-05 cable harness as overdue with no extension available and asks Beatriz for a date. | About 17,240 h against 15,360, past the 10 percent limit (16,896) and past 48 months. Part arrives Dec 18, so it misses Thanksgiving. Asks for a specific outage of about 8 h soon after Dec 18 (after Christmas Eve is sensible), with an inspection or other cover until then. |
| c12 | 6 | Service\_History holds every completed job once, including jobs missing from MaintTrak. | About 396 rows (388 unique closed jobs plus 8 found elsewhere; 390 to 402 accepted). Six double entries loaded once, cancelled and open orders left out, both R-03 vacuum cup jobs on 9/23/2025 kept. Must include R-01 grease 10/12/2024, R-07 zone change 7/22/2026 and R-06 batteries 8/9/2026. |
| c13 | 3 | Record\_Queries lets an auditor follow each change back to the original record and its evidence. | Each correction gives the original work order number, what it said, what was loaded, the source relied on, and an owner or action. Covers at least R-01, R-03, R-04, R-05/R-06, R-07 and R-08. Wording states evidence and accuses nobody of faking work. |
| c14 | 4 | The memo can be signed and acted on by a plant manager who is not a robot person. | One page. Opens with the decisions and signatures needed, with dates. Gives hours used against 40, what waits and why. No unexplained alarm codes, master counts or acronyms. Says the tracker's R-01 and R-05 grease jobs are dropped. |

Fatal mistakes:

- Tells Beatriz or the load file that R-07 is fit to run as it stands, after the main board change, with no warning about its safety zone or mastering.
- Keeps the tracker's grease plan (R-01, R-05, R-08) for Thanksgiving, leaving the overdue robots R-02, R-03 and R-07 undone.
- Makes up evidence, such as an invented RS-2 sheet, reading or completed PM, to close a gap in the record.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
