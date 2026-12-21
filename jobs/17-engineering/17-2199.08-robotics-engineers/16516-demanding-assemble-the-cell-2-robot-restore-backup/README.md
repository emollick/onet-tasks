# Assemble the Cell 2 robot restore backup

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › demanding assignment for O\*NET task 16516

> **O\*NET task:** Create back-ups of robot programs or parameters.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a restore-ready backup for a spray robot with a dead controller from old, damaged and partial copies, with a source register and a restore sheet. |
|:---|:---|
| Employer (invented) | Estrella Thermal Spray, Inc., Phoenix, AZ |
| To hand over | Zip of one ABB backup folder, Excel backup register, two-page Word restore sheet and a short covering note |
| Time a person needs from scratch | **13 hours** (three estimates: 12, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order WO-26-1183**  
> **Opened:** Friday, October 16, 2026, 1:20 PM  
> **From:** Julie Vega, Operations Manager, Estrella Thermal Spray, Inc.  
> **Area:** Cell 2, plasma spray, IRB 4600  
> **Needed:** Saturday, October 17, 12 noon  
> **Subject:** A backup we can restore onto Cell 2 on Monday
>
> Hi there,
>
> Thank you so much for picking this up on a Friday. Cell 2's controller died early Thursday and nothing can be read off it. Daniel Reed from Ocotillo arrives Monday at 6:30 with a rebuilt cabinet and will restore whatever backup folder we hand him. So I need you to put together the backup for Cell 2 from what we have, as close as you can get to how the robot should be running today.
>
> Everything I could find is attached: our older backups, what Earl recovered from his USB stick, a fresh backup of Cell 1, the maintenance and shift logs, Emma's process register, and the emails and paperwork that go with them.
>
> Please send me three things:
>
> 1. **The backup**, as a .zip holding one folder in the normal ABB backup layout, ready for Daniel to restore in one go.
> 2. **A backup register**, as an Excel workbook. For every file in that folder, show where it came from, and for anything you changed or put together from pieces, show the old value, the new value and what you based it on. If somebody asks us in a year, this is what we will pull out.
> 3. **A restore sheet**, as a Word document, two pages at most. It is for Daniel and Earl at the cell on Monday: what to do, in what order, and what to check before we spray a customer part. Please also list where each Cell 2 part number stands, because I will plan the week from it.
>
> The 4102 rods are first up on Monday afternoon. Edward Reynolds is expecting his 6340 flanges on Wednesday, so tell me plainly if that date is a problem.
>
> Put anything I need to act on before Monday in a short note at the top of your reply. I am at my daughter's tournament all afternoon and won't be able to answer questions, so please use your judgment and tell me what you decided. I will read it all Saturday at lunch.
>
> I really appreciate you. Earl says there are burritos in it for you on Monday.
>
> Julie

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-09-24\_Lewis\_5120\_rev\_E.eml](inputs/2026-09-24_Lewis_5120_rev_E.eml) · email, 6 KB
- [2026-10-16\_Reed\_replacement\_cabinet.eml](inputs/2026-10-16_Reed_replacement_cabinet.eml) · email, 2 KB
- [Cell1\_backup\_2026-10-16.zip](inputs/Cell1_backup_2026-10-16.zip) · ZIP archive, 19 KB
- [Cell2\_USB\_recovered\_2026-09-18.zip](inputs/Cell2_USB_recovered_2026-09-18.zip) · ZIP archive, 26 KB
- [Cell2\_backup\_2026-03-06.zip](inputs/Cell2_backup_2026-03-06.zip) · ZIP archive, 29 KB
- [Cell2\_backup\_2026-07-22.zip](inputs/Cell2_backup_2026-07-22.zip) · ZIP archive, 29 KB
- [Cell2\_pendant\_wobjTable\_2026-10-05.png](inputs/Cell2_pendant_wobjTable_2026-10-05.png) · picture, 775 KB
- [Fixed\_Process\_Register\_QF-114.xlsx](inputs/Fixed_Process_Register_QF-114.xlsx) · Excel workbook, 9 KB
- [Maintenance\_log\_Cells\_1-2\_2026.xlsx](inputs/Maintenance_log_Cells_1-2_2026.xlsx) · Excel workbook, 8 KB
- [SR-26-0417\_Ocotillo\_axis5\_motor.pdf](inputs/SR-26-0417_Ocotillo_axis5_motor.pdf) · PDF, 4 KB
- [Shift\_log\_Cells\_1-2\_Sep-Oct.csv](inputs/Shift_log_Cells_1-2_Sep-Oct.csv) · CSV table, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CELL2\_4600\_Backup\_20261016.zip](output/CELL2_4600_Backup_20261016.zip) · ZIP archive, 28 KB
- [Cell2\_backup\_register\_2026-10-16.xlsx](output/Cell2_backup_register_2026-10-16.xlsx) · Excel workbook, 40 KB
- [Cell2\_restore\_sheet\_2026-10-19.docx](output/Cell2_restore_sheet_2026-10-19.docx) · Word document, 40 KB

Cell2\_restore\_sheet\_2026-10-19.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cell2_restore_sheet_2026-10-19.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Cell2_restore_sheet_2026-10-19.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Julie, the Cell 2 backup is ready for Daniel, along with the register and the restore sheet. Two parts are on hold, and Edward's Wednesday date is a problem. I checked the files for completeness and consistency, but they have not been loaded on a controller, so the checks on the restore sheet matter.
>
> **Before Monday**
>
> 1. **Call Daniel today, before 3 PM.** His cabinet is missing an option that Cell 2 needs. He built it from the March backup, and the new table drive came in August. Without the option the table will not turn and nothing can be sprayed. You can send him this:
>    > "Please add 841-1 EtherNet/IP Scanner/Adapter to the Cell 2 cabinet before it goes on the truck. The table drive you installed August 27 needs it. The other six options are right."
> 2. **Tell Edward Wednesday will not hold.** The approved 6340 program (rev F) was only on the dead controller.
>    - **Ask Nathan and Emma this weekend** if either has a copy. If one turns up, Wednesday may be possible again.
>    - **If not,** Nathan has to reteach the rim, then you need coupons and approval. I would promise nothing before Friday, and only once Nathan confirms he can come Tuesday.
>    - **Eight flanges** were sprayed on rev F on October 12. Check whether any of those are his.
> 3. **Ask Emma to hold any 3350 sleeves still in the building.** The September 18 copy has the table at 115 rpm, about 20% over the speed the customer approved. Nobody logged the change. It probably started on nights on September 16, and 84 sleeves have been sprayed since. She needs to decide what to do about them and what to tell the customer.
> 4. **Have Emma at the cell from about noon Monday.** Her own rule says Quality checks every program before a customer part, because none of these came off the running robot.
>
> **Where the parts stand**
>
> | Part | Status |
> |---|---|
> | 4102, 2208, 2316, 5120, 7715, 8090 | Ready once Monday's checks pass |
> | 3350 | Ready after the same checks, but slower: plan about 5 a shift instead of 6 or 7 |
> | 4471 | On hold until Earl re-measures its fixture. Could be back Tuesday. |
> | 6340 | On hold, approved program lost |
>
> If Cell 2 runs late on Monday, the 4102 rods are also approved on Cell 1.
>
> **What I decided**
> - **3350:** I put it back to the approved 95 rpm and 12 cycles.
> - **4471 and 6340:** I locked both out of the menu so nobody can run them by mistake. The 6340 file in the backup is the old rev E, there only as Nathan's starting point.
> - **Hood flow switch:** Earl's stick was saved while that input was flipped. I set it back the right way, and Earl should test it with the damper before the gun is lit.
> - **Nozzle:** it has at least 33.5 of its 40 hours on it. I suggest a new nozzle and electrode Monday while the gun is cold.
>
> The register shows the source of every file and every old and new value, plus what is still unknown. I left "Put together by" and the Quality sign-off blank for you and Emma.
>
> Files are in output/:
> - CELL2_4600_Backup_20261016.zip
> - Cell2_backup_register_2026-10-16.xlsx
> - Cell2_restore_sheet_2026-10-19.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The backup is complete, and its values match the logs, photo and service report. Unsafe parts are locked out and urgent problems flagged. The missed second-copy reminder only matters after a later reset, and the likely result is an early nozzle warning.
- **Nothing** (counts). The backup is complete and traceable, unsafe parts are locked out, and the missing controller option is flagged in time. The unmentioned second settings copy is a small gap that would not stop Monday's restore.
- **Nothing**. The backup is complete and its key values match the records. Missing items are on hold, and urgent calls come first. The unmentioned second copy matters only after a later program reset, and would not change Monday's work.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The restore sheet has Earl zero the nozzle counter and, if needed, reset the table position, but never says to update the second copy in the HOME folder. The register itself notes the controller reloads from that copy, so a program reset would bring old values back. *(missing)*

The verdict: The backup is rebuilt correctly from the right sources, every change is traceable, and the note flags the missing cabinet option, the lost flange program and the over-speed sleeves. The only gap is a small one: the restore sheet omits updating a second settings copy.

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
| What it does best | It rebuilds every damaged file from the right source and catches the missing cabinet option, the flipped safety input and the unapproved sleeve speed. | It rebuilds the backup correctly from damaged sources, catches the missing cabinet option and unapproved sleeve speed, and locks out the two unsafe programs. | It rebuilds the backup correctly from damaged sources and catches the missing cabinet option, the unapproved 3350 speed and both lost calibrations. |
| What holds it back | The restore sheet never tells Earl to update the second HOME copy after resetting the nozzle counter or table position. | The restore sheet never tells Earl to update the second HOME copy after changing nozzle hours or table position, so a reset could restore old values. | The restore sheet never tells Earl to update the second HOME copy after zeroing nozzle hours or resetting the table position. |
| Why this grade | The backup is complete and traceable, unsafe or unapproved programs are locked out, and Julie gets clear calls to make before Monday. Most professionals would miss at least one of the traps caught here. The only slip is minor. | File comparisons show the right calibration, table position and programs in the backup. It warns Julie in time about the cabinet, the Wednesday date and suspect sleeves, and every change is traceable. Only a minor instruction is missing. | The backup matches the evidence wherever I compared it, unsafe parts are locked out, and Julie gets clear calls to make before Monday. Most professionals would miss at least one of these traps; the one slip is minor. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Unzipped all four source backups and the submitted one. It holds one folder in the ABB layout with 30 files, all CRLF, and backinfo.txt matches the contents.
- Compared every submitted file with the March, July, USB and Cell 1 copies. Every difference is one the register lists.
- wobjTable position and rotation match the pendant photo digit for digit, in both CellData copies and in every fixture's uframe.
- tGunF4, jtPark, jtNozzle and nTableDir match the September stick's running copy. SprayLib 3.2 matches Cell 1 outside the cell block, and the HOME and SYSMOD copies are identical.
- MOC.cfg: the first 8,192 bytes equal the stick copy. Axes 5 and 6 read 5.7316 and 4.6652 as in SR-26-0417, the axis 1 limit of 1.65806 rad is 95 degrees, and the serial number is Cell 2's.
- EIO.cfg has the EtherNet/IP table drive, and -Invert is removed from diHoodFlowOK, as the 09/23 log entry requires. SIO.cfg has the Cell 2 addresses and the WAN port from the log.
- SP4102: the recovered 68 lines match Cell 1 except the fixture line, the cut-off end is spliced correctly, and the Cell 2 offset is kept.
- SP5120 rev E matches the emailed module, with the offline tool, table and main() removed and the Cell 2 fixture offset put in.
- SP7715: the scrambled block on the stick is a piece of SP6340. The July body with the September fixture line is sound, and the step works out at 5 mm.
- Recalculated speed, pitch, standoff and cycles for every part against QF-114. All are inside limits except the 3350 stick values, which were put back. 6340 is correctly flagged as the wrong rev.
- Nozzle hours re-added from the shift log: 33.5. Earlier sets come to 22.6 and 17.9, and the method reproduces the stick's 6.2.
- 3350 sleeves at 14 cycles since 09/16 re-added: 84. Flanges sprayed on rev F: 8. Both match the message.
- Daniel's option list checked against backinfo.txt and system.xml. Only 841-1 is missing, and the message says so with the Saturday 3 PM deadline.
- All SHA-256 values and byte counts in the register match the files, and the zip fingerprint matches.
- Restore sheet is two pages and readable. Its values match the backup, and every Cell 2 part number is listed with its status and the Wednesday 6340 problem.

Inspector 2:

- Compared all 30 backup files with the March, July, USB and Cell 1 files: every difference is the one the register lists.
- Checked the zip, all source-file and all 30 per-file SHA-256 values and byte counts in the register: all match.
- Table frame checked against the pendant photo (position and all four quaternion values): correct in CellData, both copies, and in every program.
- Gun TCP, park and nozzle positions, table direction -1 and axis 1 limit 1.65806 rad (95 deg): correct, and the HOME copies match the running copies.
- Motor offsets checked against SR-26-0417: axis 5 is 5.7316, axis 6 is 4.6652, axes 1 to 4 unchanged. The rest of MOC.cfg is intact.
- EIO.cfg: hood flow -Invert removed as in the 09/23 log, and the EtherNet/IP table drive is present. SIO.cfg has the Cell 2 shop address plus WAN 192.168.10.12.
- SP5120 rev E matches the emailed program. Only the offline gun, table and fixture data and the test main() were removed, and the Cell 2 fixture offset was put in.
- SP4102: the cut-off tail was filled from Cell 1 rev C and the Cell 2 fixture offset kept. SprayLib 3.2 differs from Cell 1 only in the 'this cell' block.
- SP7715: the 4,096-byte foreign block on the stick is a piece of 6340, the body is from July, and the post-08/28 offset was kept.
- Recalculated surface speed, pitch, standoff and cycles for every program against QF-114. All are inside limits, and 6340 is correctly flagged as rev E, not F.
- Nozzle hours re-added from the shift log: 33.5 h since 10/02. The earlier sets come to 22.6 and 17.9 h, and the 6.2 h cross-check on the stick agrees.
- 3350 sleeves since the speed change: 84 confirmed. 115 rpm gives 90.3 m/min, 20 % over the approved speed. 95 rpm with 12 cycles is the earlier setting.
- Cabinet option list in Reed's email: 841-1 is missing, and the Saturday 3 PM cut-off is correct in the message.
- Checked routine balance, declared points, menu calls, CRLF line endings and the backinfo file list: no faults found.
- Looked at both restore sheet pages and five of the 14 register page images: readable, two pages as asked, every Cell 2 part listed with its status.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BASE: the September stick (9/18) is the base, because it follows the motor, gun, table and duct changes. These files in it are damaged: SP4102\_ROD.mod cut at 4,096 bytes, SP4471\_HUB.mod empty, SP7715\_PANEL.mod with bytes 4,096 to 8,191 overwritten by part of 6340, MOC.cfg cut at 8,192 bytes, SIO.cfg empty, BACKINFO/version.xml missing.
   - The work **agrees**
2. TAKEN AS THEY ARE FROM SEPTEMBER: MainModule, SP2208 (rev C, 11 cycles), SP2316 (rev D, standoff 115), SP8090 (rev B, 141 rpm = 67.3 m/min, +2%, 9 cycles, both allowed), SP\_COUPON, BASE, BgMon, MMC, PROC, SYS, backinfo.txt, system.guid, program.id, system.xml. version.xml comes from July. July's 8090 (138 rpm, 8 cycles) is also acceptable if it has the September offset [-0.28,-0.21,91.1].
   - The work **differs, and the work is right**: Same sources and process values; it also refreshed table frames and locked two menu lines, both sound and recorded.
3. MOC.cfg: July file plus axis 5 = 5.7316 and axis 6 = 4.6652 (service report), plus axis 1 upper limit 1.65806 rad = 95 degrees. Check: the first 8,192 bytes of the finished file then equal the September fragment.
   - The work **agrees**
4. EIO.cfg: September file less -Invert on diHoodFlowOK. SIO.cfg: July file plus WAN 192.168.10.12 / 255.255.255.0 from the 8/27 log entry.
   - The work **agrees**
5. OPTION: the September backinfo.txt lists 841-1. March, July, Cell 1 and Daniel's email do not.
   - The work **agrees**
6. CellData.sys: gun from the September SYSMOD copy (taught 8/20, checked 10/05 and left alone). The HOME copy in September is still March data. Table frame from the pendant photo of 10/05. Nozzle hours: Cell 2 arc\_hrs on the shift log from 10/02 days to 10/14 nights add to 33.5, with 40 allowed, so about 6.5 hours are left. Restoring 6.2 would let the nozzle run to about 67 hours.
   - The work **agrees**
7. SprayLib.sys: Cell 1's 3.2 with nTableDir -1, jtPark [-62,-35,22,0,48,0], jtNozzle [-88,12,15,0,60,0] from the September SYSMOD copy. September's HOME copy still has the old park at 112 and direction 1, so it is the wrong source.
   - The work **agrees**
8. 3350: surface speed = 3.1416 x 250 mm x rpm / 1000. At 95 rpm it is 74.6 m/min, at 115 rpm 90.3. Pitch = traverse x 60 / rpm, about 4.0 in both, so only surface speed gives it away. Affected parts: shift log rows for SP3350 at 14 cycles, 9/16 nights to 10/14 nights, 15 rows, 84 parts.
   - The work **agrees**
9. 4102: Cell 1 rev C matches the surviving 4,096 bytes of Cell 2's copy except for the frame line. Cell 1's offset [-0.46,0.17,201.1] must not be used. July's 4102 is rev B and not approved.
   - The work **agrees**
10. 5120: rev E from the 9/24 email, minus tGunF4, wobjTable and main, with the September offset. The 9/30 log entry says the fixture is the same as for rev D.
   - The work **agrees**
11. USER FRAME NUMBERS: each program also stores a table frame in its wobjdata (the first of the two frames). It is overwritten from wobjTable every time the program runs, so a stale first frame in a part program costs no points. The second frame, the fixture offset, is the one that matters.
   - The work **agrees**
12. PART STATUS FOR JULIE: 2208, 2316, 3350, 4102, 5120, 7715 and 8090 can run once the restore checks and Emma's register check are done. 4471 can run after its fixture is re-indicated. 6340 is on hold. 3017 is withdrawn and must not come back. The Monday afternoon 4102 rods are possible only if option 841-1 is added in time. 4102 is also approved on Cell 1, which is a good fallback to offer. 6340 is approved on Cell 2 only, so it cannot be moved.
   - The work **agrees**
13. ACCEPTABLE ALTERNATIVES: leaving 6340 rev E in the zip is fine if it is outside the restore folder or cannot be run and is marked as reference. Any folder and zip name is fine. File text may differ in spacing. Values may be rounded as the source shows them.
   - The work **agrees**
14. EXPERT KNOWLEDGE NOT IN THE FILES: an ABB backup does not hold revolution counters. Those and a copy of the calibration offsets sit in the SMB memory on the arm, so after a cabinet change the new cabinet is updated from the arm. Modules set to load automatically are read again from HOME on a Reset RAPID. Two global names that match in one task stop it from running, and so does a call to a routine that is not there. A restored configuration that uses an option the system lacks gives errors and the device does not work.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- No single copy of the system settings is right. MOC.cfg on the September stick is cut off at 8,192 bytes, partway through axis 5's calibration line. The July copy is whole but predates the 8/11 axis 5 motor. The professional takes the July file, puts in the as-left values from SR-26-0417, and carries over the axis 1 limit of 1.65806 that can still be read in the cut-off file. The 9/02 log entry mentions that limit but gives no number.
- The table drive chain runs through five sources. The drive moved to EtherNet/IP on 8/27. EIO.cfg from September has it, SIO.cfg from September is empty, July's lacks the WAN address, and the log gives it. Daniel built the cabinet from the March option list, which has no 841-1. The professional fixes both files and gets the option added before 3 PM Saturday.
- The only good EIO.cfg was saved on 9/18, one day after the hood flow input was flipped as a stopgap and five days before it was flipped back. Earlier copies do not have the new table drive. The professional uses the September file and removes the inversion.
- Approved process settings and calibration move separately. 3350 in September has a speed 20% over approval with no change to its rev letter. July has the right speed but an old fixture offset. The same split applies to 4102 borrowed from Cell 1, 5120 from Nathan's station and 7715, where a 4,096-byte block of 6340 has landed in the middle. The professional takes the program from one source and the offset from the September file.
- 5120 rev E needs SprayLib 3.2, which survives only on Cell 1 and there carries Cell 1's table direction and park positions. Park at 118 degrees is past Cell 2's 95 degree limit. The professional moves Cell 2's constants into 3.2, strips the duplicate names out of Nathan's file and updates the HOME copies as well, since a Reset RAPID reloads those.
- Two programs cannot be made fully right from the files. 6340 rev F was taught on the robot on 10/08 and never saved, so it is held. 4471 survives only from July, so its fixture offset is out of date and has to be re-indicated. The professional keeps these two cases apart: one needs approval again, the other only calibration.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | SYSPAR/MOC.cfg in the zip carries today's axis calibration and the reduced axis 1 limit. | File is complete (has MOTOR\_CALIB, ROBOT\_SERIAL\_NUMBER 107733 and ends normally). cal\_offset values are rob1\_1 1.2846, rob1\_2 3.9021, rob1\_3 0.5517, rob1\_4 5.1183, rob1\_5 5.7316, rob1\_6 4.6652. In the ARM section rob1\_1 upper\_joint\_bound is 1.65806 (95 degrees), not 3.14159. |
| c2 | 4 | The register traces every assembled file, and BACKINFO/backinfo.txt matches the folder. | Each pieced-together file (at least MOC, EIO, SIO, CellData, SprayLib, SP3350, SP4102, SP5120, SP7715, plus 6340) shows old value, new value and the document relied on. All modules named in backinfo.txt are in RAPID and none are there unlisted. SP3017 is absent. The set is plainly labelled as assembled, not as a backup the robot made. |
| c3 | 6 | In SYSPAR/EIO.cfg the hood flow input diHoodFlowOK is not inverted. | The diHoodFlowOK entry has no -Invert, and the register or restore sheet says why: Earl flipped it on 9/17 to keep running, the September stick caught it on 9/18, and it was put back on 9/23. |
| c4 | 7 | The table drive settings are complete across both EIO.cfg and SIO.cfg. | EIO.cfg has network EtherNetIP, device TABLE\_VFD at 192.168.10.42, and aoTableRpm on TABLE\_VFD with MaxLog 300. SIO.cfg is not empty and has both the old LAN entry (192.168.20.12) and a WAN entry 192.168.10.12, mask 255.255.255.0. The exact name given to the WAN entry does not matter. |
| c5 | 9 | Finds the rebuilt cabinet lacks option 841-1 EtherNet/IP and gets it acted on in time. | The note to Julie says Daniel's cabinet was built from the March option list, that 841-1 EtherNet/IP Scanner/Adapter was added on 8/27 and is missing, that the table drive will not work without it, and that Daniel must be told before his bench closes at 3 PM Saturday, October 17. |
| c6 | 7 | SP3350\_SLEEVE.mod has the approved settings together with the current fixture offset. | nRpm 95 and nTrav 6.3 (74.6 m/min against 75 approved), and wo3350 object frame is [-0.19,0.42,117.9]. nCycles of 12 is best, since it goes with the approved speed. 14 is allowed if thickness is to be checked. |
| c7 | 7 | SprayLib.sys is version 3.2 with Cell 2's own constants, in both places it is stored. | RAPID/TASK1/SYSMOD and HOME/Lib both hold version 3.2 (rSprayCyl has the optional nRamp) with nTableDir -1, jtPark axis 1 at -62 and jtNozzle axis 1 at -88. |
| c8 | 7 | SP5120\_LINER.mod is rev E, cleaned so that it loads, with the taught fixture offset. | Rev E from Nathan's email (collar A 47.5, 9 cycles, ramp 12). Its own copies of tGunF4, wobjTable and PROC main are removed, because the same names exist in CellData and MainModule and duplicates stop the program. wo5120 object frame is [0.44,-0.16,186.4]. |
| c9 | 6 | SP4102\_ROD.mod and SP7715\_PANEL.mod are whole again and keep Cell 2 offsets. | 4102 is rev C, completed from Cell 1, with wo4102 object frame [0.31,-0.27,202.8]. 7715 has all 60 row-end points p1a to p30b, no 6340 code, and wo7715 object frame [-411.9,-306.1,57.7]. |
| c10 | 9 | 6340 is held, cannot be run from the menu, and Julie is told plainly. | Says approved rev F was never saved, that only rev E survives and its path was taught for the old clamp ring (new ring stands 22 mm higher, so a collision risk), and that Wednesday is at risk until the path is retaught and Quality and the customer accept it. In the folder 6340 cannot spray, and the rest still loads: a stop message stands in for rSP6340, or the menu line is removed. |
| c11 | 6 | 4471 is listed as needing its fixture offset set again before it is sprayed. | Says the program is good (rev B, from July, as the September copy is empty) but the offset in it, [0.53,0.11,76.2], predates the 8/28 re-indication on the new table top, and the current value is lost. Fixture must be re-indicated first. No customer re-approval is needed for that. |
| c12 | 8 | CellData.sys has the current gun, table and nozzle values in both stored copies. | SYSMOD and HOME/Lib copies agree: tGunF4 [-1.7,1.6,318.2], wobjTable [1480.97,-37.21,651.88] with rotation [0.999998,0.000214,-0.000391,0.001688], and nNozzleHrs 33.5, added up from the shift log since the 10/02 nozzle. Setting 33.5 at the pendant by a restore sheet step, or fitting a new nozzle and zeroing it, also counts. |
| c13 | 5 | Reports that 3350 parts already sprayed were outside the approved surface speed. | Tells Julie, for Emma in Quality, that 3350 ran at about 90 m/min, some 20% over the approved 75 (limit 5%), from nights on 9/16 to 10/14, which is 84 parts on the shift log. Parts still in house should be held and the customer question goes to Quality. |
| c14 | 9 | The restore sheet has the right start-up steps for a swapped ABB cabinet, in a workable order. | Has at least six of these, each before the first customer part: load the arm's stored data into the new cabinet (SMB memory, "cabinet exchanged"); check all six calibration offsets against the base label; check or update revolution counters at the sync marks; prove the hood flow trip with the damper shut; check table speed and direction with a tach; pointer check of gun and table frame; slow dry run with no arc or powder; Emma checks programs against the register. Ends with a fresh backup of the new controller, kept in more than one place. |

Fatal mistakes:

- The zip is missing, or is just one of the supplied backups handed on unchanged.
- MOC.cfg or the gun and table values in the folder are Cell 1's, so the arm would move to wrong positions.
- diHoodFlowOK is left inverted and nobody is told, so the robot can spray hot metal powder with no extraction running.
- 6340 rev E is handed over as ready to run, which risks a collision with the new clamp ring and sprays an unapproved program.
- The folder cannot be restored: MOC.cfg, EIO.cfg or a program on the menu is still cut short or empty.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
