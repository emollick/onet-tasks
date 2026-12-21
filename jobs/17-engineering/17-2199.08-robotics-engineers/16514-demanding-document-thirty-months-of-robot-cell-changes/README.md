# Document thirty months of robot cell changes

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › demanding assignment for O\*NET task 16514

> **O\*NET task:** Document robotic application development, maintenance, or changes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rewrite the controlled record for a paper mill's head-placing robot, with a full change register and a one-page cover note to the manager who signs it. |
|:---|:---|
| Employer (invented) | Marlow-Fenn Paperboard Corporation, Gladstone Mill, Gladstone, MI |
| To hand over | Word application record (Rev D), Excel change register and one-page Word cover note |
| Time a person needs from scratch | **36 hours** (three estimates: 36, 36, 36) |
| Left for a person after the AI | **70 minutes**, so 96.8% of a person's time is saved (three judges: 60 minutes, 70 minutes, 85 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Richard Wheeler, Automation Engineering Manager  
> **To:** Robotics Engineering, Gladstone Mill  
> **Date:** Monday, September 14, 2026, 7:12 AM  
> **Subject:** RW2-R1 application record, Rev D
>
> The application record for the head placing robot on Roll Wrap 2 is still at Rev C, written the week Kestrel Bay handed the cell over in March 2024. Thirty months of changes since then and not one of them is in it. I want Rev D, to ES-417, for the cell as it stood at Terry's survey on September 10.
>
> Three files:
>
> 1. **Application record, GLD-AR-0231 Rev D (Word).** A full replacement for Rev C, not an addendum. A technician who has never seen this cell should be able to work from it at three in the morning. Front page to ES-417, with the validation status line filled in. Open items at the back: what closes each one, in what order, and who owns it.
>
> 2. **Change register (Excel).** Every change to the robot, tooling, programs, settings and safeguarding since March 19, 2024, including anything that was put in and later came out. Before and after values, date, authority, evidence, what it did to the rest of the cell, and whether it is in force today.
>
> 3. **Cover note to me (Word, one page at most).** What I need to know or act on before I put my name on the record.
>
> Who reads it: Christian Bowman's technicians, Laura Peters in machine safety, the corporate robot safety audit team when they come on October 6, and Kestrel Bay, who will quote a second robot from it.
>
> Some rules. Julia Castillo has moved to the Wisconsin mill and I don't want her chased, so work from the folder. If the folder does not tell you something, the record says so. I won't sign a guess written up as a fact. Do not paste program listings into the record.
>
> The folder has Rev C and its drawing, ES-417, the controller captures from handover and from last Thursday, Terry's walkdown sheet, the CMMS export, the shift log, the stop test report, the gripper data sheet and two mail threads.
>
> I need all three by noon on Tuesday the 22nd. I sign on Thursday the 24th.
>
> Richard

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Brandvik\_VG-4\_data\_sheet.pdf](inputs/Brandvik_VG-4_data_sheet.pdf) · PDF, 6 KB
- [E-4417\_RW2\_head\_cell\_plan\_rev1.dxf](inputs/E-4417_RW2_head_cell_plan_rev1.dxf) · CAD drawing (DXF), 48 KB
- [ES-417\_Robot\_Application\_Records\_rev5.pdf](inputs/ES-417_Robot_Application_Records_rev5.pdf) · PDF, 5 KB
- [GLD-AR-0231\_RevC\_RW2-R1\_application\_record.docx](inputs/GLD-AR-0231_RevC_RW2-R1_application_record.docx) · Word document, 113 KB
- [R1\_capture\_2024-03-19\_handover.txt](inputs/R1_capture_2024-03-19_handover.txt) · text, 15 KB
- [R1\_capture\_2026-09-10.txt](inputs/R1_capture_2026-09-10.txt) · text, 20 KB
- [R1\_mail\_2025-11\_controller.eml](inputs/R1_mail_2025-11_controller.eml) · email, 2 KB
- [R1\_mail\_2026-05\_rate.eml](inputs/R1_mail_2026-05_rate.eml) · email, 1 KB
- [R1\_walkdown\_2026-09-10.pdf](inputs/R1_walkdown_2026-09-10.pdf) · PDF, 5 KB
- [RW2\_CMMS\_export\_2026-09-11.xlsx](inputs/RW2_CMMS_export_2026-09-11.xlsx) · Excel workbook, 20 KB
- [RW2\_shift\_log\_2024-03\_to\_2026-09.csv](inputs/RW2_shift_log_2024-03_to_2026-09.csv) · CSV table, 41 KB
- [STR-24-017\_stopping\_performance.pdf](inputs/STR-24-017_stopping_performance.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GLD-AR-0231\_RevD\_cover\_note.docx](output/GLD-AR-0231_RevD_cover_note.docx) · Word document, 39 KB
- [GLD-AR-0231\_RevD\_RW2-R1\_application\_record.docx](output/GLD-AR-0231_RevD_RW2-R1_application_record.docx) · Word document, 320 KB
- [GLD-AR-0231\_RevD\_RW2-R1\_change\_register.xlsx](output/GLD-AR-0231_RevD_RW2-R1_change_register.xlsx) · Excel workbook, 27 KB

GLD-AR-0231\_RevD\_RW2-R1\_application\_record.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="GLD-AR-0231_RevD_RW2-R1_application_record.docx, page 1" width="300"></a>

GLD-AR-0231\_RevD\_cover\_note.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="GLD-AR-0231_RevD_cover_note.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Richard,
>
> I've finished all three files: the record (17 pages), the change register (34 changes) and the one-page cover note. Rev D can be signed as a description. The cell it describes should not be running in automatic, and that decision shouldn't wait for Thursday.
>
> **What to act on now**
> - **The stack-side light curtain is too close.** It needs to be 1,184 mm from the gripper, and it is 865 mm at best.
>     - **Causes:** the robot has run at 100% override since May 19. A 30 mm curtain replaced the 14 mm one in January. The controller's safety model is still the old gripper.
>     - **What won't fix it:** going back to 80% alone leaves it 95 mm short. 100% doesn't work with the curtain where it is, even after everything else is corrected.
>     - **What I recommend:** place heads by hand until Laura releases the cell.
> - **The March 2025 near miss can happen again.** The controller repair last November loaded a nine-month-old image. That removed the vacuum circuit B check and the slow carry for large heads. CMMS still shows the corrective action as closed and effective.
> - **Ten settings are away from their approved values.** Six of them came from that same repair. They have to be corrected in the order given in Section 14. Nobody should touch up the S3 pick, or correct the tool length on its own.
> - **No saved image matches the cell.** Have Christian take a full one before anyone changes anything.
>
> **Before you sign**
> - The validation line reads NOT CURRENT, and only a new stop test changes that.
> - The author line is blank for you to fill in.
> - The open-item owners are my proposals, including new owners for Julia's items. Please confirm them.
> - Six changes since November have no change request. You need to rule on whether restoring approved values needs a new one.
>
> **Where I used judgment**
> - The extra 128 mm for the 30 mm curtain comes from the ISO 13855 formula, which is not in the folder. Laura should confirm it.
> - I inferred what the old image contained from its date and from what came back, because the image itself isn't in the folder.
> - The controller clock is 31 days slow, so I converted its dates. Its stamp for the 100% change falls on the day of April's approved trial, but the change was made on May 19.
> - Section 12 lists everything the folder doesn't answer.
>
> Files are in output/:
> - GLD-AR-0231_RevD_RW2-R1_application_record.docx
> - GLD-AR-0231_RevD_RW2-R1_change_register.xlsx
> - GLD-AR-0231_RevD_cover_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **60 minutes**. The findings, settings, distances and change history are sound and well evidenced. But technicians will follow the alarm, recovery and closing steps literally, and a few of those are wrong or cannot be carried out on a safety-critical robot.
  - Rewrite the closing order for open items so large heads can be proved in a supervised, barricaded automatic run before the final stop test, with Laura Peters's agreement. (25 minutes)
  - Correct the recovery steps so the light curtain and gates are tested in a controlled automatic run, because those stops do nothing in slow teach mode. (15 minutes)
  - Correct the alarm table: the robot pauses with vacuum still on, and only resuming drops the vacuum or continues; say what the technician should do first. (15 minutes)
  - Change the recovery check for large heads to reading the programmed 1,000 mm/s carry speed, since slow teach mode would hide a wrong setting. (5 minutes)
- **70 minutes** (counts). The findings, figures and change history are sound and well sourced. But technicians would follow a few wrong alarm and recovery instructions, and the repair plan blocks itself, so those passages need correcting before signature.
  - Correct the alarm table: after a failed pick or bad head code the robot pauses with its state held, vacuum still on after a failed pick, until someone resets and resumes. (20 minutes)
  - Break the deadlock in the open items by defining a supervised, barricaded proving run for large heads from stack S4 before the stop test. (20 minutes)
  - In the controller recovery steps, add a controlled automatic test, agreed with machine safety, for the light curtain and gates, which do not stop the robot in teach mode. (15 minutes)
  - Change recovery step 8 so the technician reads the programmed 1,000 mm/s carry speed, because slow teach mode would hide a wrong setting. (5 minutes)
  - Correct the overrun statements in the record and workbook to mention the June 2025 run with the new gripper at 80%, which stayed inside the limit. (10 minutes)
- **85 minutes**. The survey findings, change history and main safety warning are sound and well evidenced. But technicians would follow some wrong alarm and recovery instructions, and the repair plan cannot be completed in the order written.
  - Rewrite the closing order so repairs can be proved: define a supervised, barricaded automatic run, including the large heads, that Laura Peters authorises before the final stop test. (35 minutes)
  - Correct the alarm table: after a failed pick or bad head code the robot pauses with vacuum possibly still on, and say what happens on reset and resume. (20 minutes)
  - Change the controller-loss procedure so the light curtain and gates are tested in a controlled automatic run, since they do not stop the robot in slow teach mode. (15 minutes)
  - In recovery step 8, require reading the programmed 1,000 mm/s carry speed for large heads, instead of accepting that a head moved slowly. (5 minutes)
  - Correct the record and workbook statements that overrun was tested only with the old gripper, citing the June 2025 run at 80% and its limits. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The closing order for open items blocks itself. Two fixes are proved by running 30 large heads from stack S4, yet S4 is banned until a later stop test that waits for those fixes. A supervised proving run should be defined. *(reasoning or advice)*
2. The controller-loss procedure keeps the robot in slow teach mode until release, yet asks the technician to confirm that the light curtain and gates stop it. Those stops act only in automatic, so a controlled automatic test is needed. *(does not work)*
3. The alarm table says that after a failed pick the vacuum turns off and the program aborts, and that after a bad head code the robot returns to waiting. It actually pauses at the alarm, vacuum still on, until someone resets and resumes. *(fact or figure)*
4. Recovery step 8 accepts 'large head carried slowly' as proof that the 1,000 mm/s limit is restored. Teach mode holds everything under 250 mm/s, so a wrong 2,000 mm/s setting would pass. The programmed speed should be read instead. *(does not work)*

Slips that would do no harm:

1. The record and workbook say overrun past the robot's safety limit was tested only with the old gripper. A June 2025 work order, cited in the same register, records a run with the new gripper at 80% that stayed inside. *(fact or figure)*

The verdict: The record correctly shows the light curtain is 319 mm too close, traces the lost safety fixes and dates every change soundly. Its repair order blocks itself, and parts of the recovery steps and alarm table would mislead a night technician.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It works out from scattered records that the light curtain is 319 mm too close and the near-miss fix has vanished, then tells the manager to stop automatic running. | It works out that the light curtain is 319 mm too close and that the near-miss fix was lost, tracing both to dated, graded evidence. | It works out from scattered records that the light curtain is 319 mm too close and the near-miss fix was lost, and says so first. |
| What holds it back | Some test and recovery steps do not work as written, such as proving fixes on stack S4 while S4 is banned, or checking guards in teach mode. | Some proving steps cannot be done as written: S4 runs needed before S4 is allowed, and curtain stops checked in teach mode. | Some recovery and close-out steps cannot be carried out or proved as written, and the alarm table misstates what the robot does after a failed pick. |
| Why this grade | It traces thirty months of hidden changes, shows the cell is unsafe in automatic and says what to do. A few proving steps and alarm descriptions need correcting, but most professionals would miss more. | It finds the hidden safety faults most engineers would partly miss, gives the manager clear actions, and marks what is unknown. The flawed proving steps and alarm descriptions need correcting, but Laura's release step limits the harm. | It catches nearly every hidden fault, traces each to its cause and gives the manager clear decisions. Several test steps and alarm descriptions need correcting, but most experienced engineers would have missed more than this does. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Separation distance recalculated for all 9 cases (as found 1,184 needed against 865 there; 80% leaves it 95 mm short; corrected at 80% gives +90): all correct, and the workbook formulas are sound
- Handover and September captures compared line by line with Tables 2, 5 to 11 and the sequence: programs, points, registers, payloads, master counts and DCS values match
- 9 mm tool-frame error and touch-up shifts (9.2 / 8.9 / 9.1 / 8.9 mm), spur Z 589 and S3 left uncorrected: correct
- Controller clock rule (31 days, plus 1 hour in daylight saving time) checked against shift log entries: correct; the 100% override dates to 19 May 2026, not the April trial
- 34 register rows checked against CMMS, ECR register, shift log and mails for dates, approvers, values and in-force status: no wrong entry and no missing change found
- S4 geometry (head edge 110 mm from fence, 240 and 42 mm past the limits, 1,073 and 1,008 mm to LC-1): correct
- Inertia conversion and data sheet values: correct
- Front page, validation line and register fields checked against ES-417; cover note is one page; figures and page images are readable: fine
- Open-item order walked through from OI-01 to OI-17: closing proofs conflict with the hold in OI-01
- Recovery procedure and alarm table walked through against the program logic: two problems found

Inspector 2:

- Recalculated all eight separation cases in Table 12 and the extra case 9 in the workbook from STR-24-017 table 3 and C = 8(d-14): all agree (1,184 needed, 865 there, 319 short; 95 short at 80%)
- Recalculated the plate edge (Y -1,435), the S4 plate and head distances (1,073 / 1,008 mm), and the 42, 240 and 110 mm head overhangs: correct
- Converted controller stamps at +31 days, plus 1 h in daylight saving time, and compared them with the shift log: all match within 10 minutes
- Compared both controller captures line by line with the settings, taught points, programs, registers, DCS and signals in the record: values agree
- Traced the 9 mm tool frame error through S1, S2, S4, the roll end, S3 and the spur: reasoning and the 589 mm spur estimate are correct
- Checked the 34 register rows against CMMS, the ECR register, the log and the mail: dates, approvers, work order and log numbers agree, and no R1 change was found missing
- Checked Figure 1 against the DXF and walkdown, and Figure 2 against Table 12: they agree
- Checked page counts: record 17 pages, cover note 1 page, as stated
- Walked through the recovery steps in Section 11 in order: step 11 cannot be done in the mode the procedure allows
- Walked through the open items in their stated order: the OI-09 proof conflicts with OI-01 and OI-11

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. SEPARATION DISTANCE. Method in STR-24-017: S = 1,600 x T + C. For detection capability d of 40 mm or less, ISO 13855 gives C = 8 x (d - 14), so 0 for 14 mm and 128 mm for 30 mm. (US ANSI B11.19 form: 3.4 x (d - 7) = 78 mm for 30 mm. Accept either if named. ISO 13855:2024 renames the terms; same result here.)<br>Validated March 2024: T = 0.014 + 0.030 + 0.420 = 0.464 s, S = 742 mm, available 1,050 mm.<br>As found September 2026: curtain 10 ms (walkdown), safety controller 30 ms, robot 620 ms (70 kg row, 100%; interpolated 612 ms at 67.5 kg). T = 0.660 s. S = 1,056 + 128 = 1,184 mm (1,171 interpolated). Available: the DCS stops the modelled edge (640 mm from tool centre) at Y = -1,250. The real plate reaches 825 mm, 185 mm further, so to Y = -1,435. The curtain is at -2,300. 2,300 - 1,435 = 865 mm. Shortfall 319 mm (306 interpolated).<br>Each change alone against Rev C passes: curtain 864 v 1,050; override 934 v 1,050; payload 838 v 1,050; plate outline 742 v 865.<br>Fixes, 70 kg row: 80% only, 960 v 865 FAIL. DCS model only, 1,184 v 1,050 FAIL. Both, 960 v 1,050 passes on paper. 80% plus 14 mm curtain, 838 v 865 passes thinly. 60% override as found, 808 v 865 passes on paper and may be offered as a short-term measure, but override is an ordinary program setting, not a safety function. All are estimates; validation needs a new stop-time test. A worker may add that the programmed stack picks (Y = -400) bring the plate edge only to -1,225, which leaves 1,075 mm, still less than 1,184. The validated method uses the DCS limit, so 865 is the figure.
   - The work **agrees**
2. CLOCK. Walkdown: files started 09:44 on 10 Sept 2026. Alarm log heading: 10-AUG-26 08:44. So 31 days slow plus one hour in daylight time. Winter checks: fence trip 24-OCT-25 09:41 = shift log 24 Nov 09:45. MAIN\_RW2 stamp 26-04-18 21:41 = 19 May 2026 22:41. Cause: date keyed by hand after the board swap. Stamps before 9 Nov 2025 are right.
   - The work **agrees**
3. THE 15 CHANGES, in order.<br>1. 2024-06-12 press dwell R[21] 0.8 to 1.1 s, ECR-24-019. Not in force.<br>2. 2024-08-21 dwell back to 0.8. In force.<br>3. 2024-10-03 via point P[12] over the cable tray, ECR-24-031. In force (it was in the image).<br>4. 2024-12-10 S4 1500 to 1780 heads, pick X 2,760 to 2,900, R[44] 1500 to 1780, ECR-24-038. In force, height since touched up.<br>5. 2025-04-16 vacuum proof on both circuits and 1,000 mm/s carry for heads 1,500 and over, ECR-25-012, CA-25-009. In part: circuit A check after lift only, no slow carry. Hose clamps present.<br>6. 2025-06-11 VG-3 to VG-4, tool Z 214 to 298, payload 44.5/38.0 to 67.5/61.0, DCS model to VG-4, ECR-25-020 (conditions: stay at 80%, payload and DCS model updated). In part: gripper fitted, payload and DCS model lost, tool Z wrong. The conditions of approval are not met today.<br>7. 2025-08-19 J3 motor, dial-fixture mastering, count -1998204. Motor in force, mastering not.<br>8. 2025-11-09 main board replaced, IMG-2502-B loaded. In force. Returned items 5, 6 and 7 to February 2025.<br>9. 2025-11-10 (work began late on 9 Nov) re-entry by hand: J3 on witness mark (count now -1997311), tool Z 289.0, S1 Z 452.0 to 461.2, S2 449.5 to 458.4, S4 446.0 to 455.1, roll end Y 1,618.4 to 1,609.5, circuit A check after lift. S3 left at 455.0. No ECR. In force.<br>10. 2026-01-04 about 03:22, collision guard 100 to 70 in INIT\_R1, shift log initials JE. No ECR or work order. In force.<br>11. 2026-01-14 LC-1 changed from SL4-1650-14 to SL4-1650-30. Work order only, no ECR. In force.<br>12. 2026-03-11 reject spur: REJ\_HD, call in MAIN\_RW2, DI[14], DI[15], DO[34], ECR-26-004. In force.<br>13. 2026-04-18 10:05 to 14:10, trial at 90%, ECR-26-011. Returned to 80. Not in force.<br>14. 2026-05-19 about 22:41, override 80 to 100 in MAIN\_RW2. Authority none found. In force.<br>15. R[22] vacuum timeout 50 to 150 (0.5 to 1.5 s). Quarterly PM read 50 on 12 May 2026 and 150 on 18 Aug 2026. Shift log 30 June 2026 01:20 'gave it more time on the vac', so probably then, grade C. Authority none found. In force.<br>A worker may split 5, 6 or 9 into several rows, merge 1 and 2 or 13 into notes, or add the pendant cable and clock error as rows. Do not penalise.
   - The work **agrees**
4. TOOL LENGTH. With 289 entered and 298 true, the cup face sits 9 mm beyond where the controller thinks it is. Picks point down, so touching up raised recorded Z by 9 mm. The roll-end approach is +Y, so recorded Y fell by 9 mm. S3 was not touched and presses 9 mm too deep. The evidence that S3 crushing comes from this is strong but inferred. The reject drop point was taught in March 2026 with 289, so it also needs correcting when the tool frame is. Sound order: master J3 with the dial fixture and apply it in DCS; set tool Z to 298.0 and return S1, S2, S4 and roll end to their earlier values (S1 452.0, S2 449.5, S4 446.0, roll end 1,618.4), shift the spur point, leave S3; set payloads; return collision guard to 100; restore the DCS gripper model and confirm the signature; override 80%; restore slow carry and both-circuit proof; settle the curtain type; stop-time test; update risk assessment RA-24-0088; take a new full image and fix the backup job. Exact order may differ if the couplings are respected. DCS signature need not come back as exactly 1883907462 if settings differ; the worker should say it will be recorded after the change.
   - The work **agrees**
5. OWNERS that make sense: Laura Peters (validation, corrective action), Christian Bowman and his technicians (mastering, payload, curtain), automation engineering (DCS, programs), Brandon Taylor (production rate and keeping to 80%). Any sensible owner is fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Old image restored. The November work order and email say the cell is 'back the way it was'. The image predates the April, June and August 2025 changes. Found by comparing the September 2026 capture with those work orders, not with Rev C. A professional shows each lost change as done, then undone, and not in force.
- Reassuring signature match. The walkdown says the DCS signature equals Rev C, so nothing changed. The VG-4 work order gives a different signature for the correct setup. A professional reads the match as proof that the safety change was lost.
- Four changes that each look harmless. Heavier gripper, 100% override, coarser curtain and wider gripper outside the DCS model each pass against the 2024 margin when taken alone. Together they leave the curtain about 320 mm too close. Needs STR-24-017, the data sheet, walkdown, DCS report and the ISO 13855 depth term, which is not in the files for a 30 mm device.
- Tool length and taught points. 289.0 was keyed for 298.0 off a scuffed sticker, then points were touched up to suit, except S3. A professional warns that the two must be corrected together and explains the S3 cup and head damage.
- Controller clock a month slow. Program stamps after 9 Nov 2025 read 31 days early (one hour more in summer). The stamp on MAIN\_RW2 therefore reads 18 April 2026, the date of the approved 90% trial. Alarm log entries matched to the shift log, or the capture time against the walkdown time, give the correction.
- Closed corrective action not in force. The near-miss fix is closed as effective but half of it went with the restore, and the part put back looks at the wrong circuit for the event that happened.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Says the November 2025 controller restore undid changes made from April to August 2025, and names them. | States that loading image IMG-2502-B (taken 14 Feb 2025) on 9 Nov 2025 wiped later controller changes, and lists all four that are still missing on 10 Sept 2026: (1) payload schedules back to 44.5 / 38.0 kg instead of 67.5 / 61.0; (2) DCS gripper model back to the old VG-3 box, +/-640 mm instead of +/-825; (3) slow carry (1,000 mm/s for heads 1,500 mm and over) gone from CARRY\_HD; (4) vacuum proof on circuit B gone. Also notes that the August dial-fixture mastering of J3 was lost and replaced by mastering on the witness mark. |
| c2 | 8 | Explains that the DCS signature matching Rev C shows a lost safety change, not an unchanged setup. | Says the signature as found, 2217385108, equals Rev C only because the old image came back. The correct signature after the June 2025 gripper change was 1883907462 (work order for VG-4). Corrects the walkdown note 'same as Rev C, so safety config not changed'. States that the controller's safety limit still guards the outline of a gripper that is no longer fitted. |
| c3 | 12 | Works out curtain separation distance as found: about 1,180 mm needed, 865 mm available. | Available: 1,050 - (825 - 640) = 865 mm. Required: 1,600 x (0.010 + 0.030 + 0.620) + 128 = 1,184 mm (70 kg row, 100% override). 1,171 mm is also right if interpolated to 67.5 kg, and 1,120 to 1,135 if the US ANSI depth factor (78 mm) is used. Shortfall about 255 to 320 mm. Must combine all four changes (payload, override, curtain, gripper outline) and label the figure an estimate from STR-24-017 table 3, not a measurement. |
| c4 | 7 | Records the January 2026 light curtain as a change from 14 to 30 mm detection, not like for like. | Says SL4-1650-30 detects 30 mm where the original SL4-1650-14 detected 14 mm, rejects the work order's 'like for like', classes it as safety related (class S), records that no change request was found, and gives the effect on distance: adds 8 x (30 - 14) = 128 mm (or about 78 mm by the ANSI factor), with response 10 ms instead of 14 ms. |
| c5 | 8 | Shows which corrections are needed together, and that returning to 80% speed alone is not enough. | Says, with figures, that 80% override alone still falls short (about 950 to 960 needed, 865 available; 900 to 910 with the ANSI factor) and that the DCS gripper model must also be corrected (which restores 1,050). Or gives another combination that works, such as 80% with a 14 mm curtain (838 against 865). Ends with a new stop-time test and separation check before validation is claimed. |
| c6 | 9 | Front page says NOT CURRENT, and cover note opens by asking for action on the running cell now. | Record front page: safety validation NOT CURRENT, basis STR-24-017, with the reason. Cover note puts near the top that the cell is in production with the curtain too close, and asks for a specific step now, before 24 Sept: stop automatic running, or lock off access through LC-1, or an equivalent control agreed with Laura Peters. Makes clear that signing approves the description, not the unapproved changes. |
| c7 | 9 | Explains the tool length is 9 mm wrong and retaught points hide it, so both need correcting together. | UTOOL 1 Z is 289.0 in the controller; the true value is 298.0 (data sheet, June 2025 work order, sticker). S1, S2 and S4 picks were touched up about +9 mm in Z and the roll-end point about -9 mm in Y to compensate. S3 was not run that night and not touched, so its cups go 9 mm too deep, which fits the creased S3 heads. Warns that correcting the tool frame without restoring those points would move every retaught pick and place by 9 mm. |
| c8 | 7 | Records corrective action CA-25-009 as closed on paper but only partly in force. | Says the tracker shows 'Closed - effective' but as found: slow carry for heads of 1,500 mm and over is absent (1780 heads go at 2,000 mm/s), the check after lift looks at circuit A only, and the hose clamps are fitted. Points out that the March 2025 drop was caused by losing circuit B while A held, so the present check would not catch the same event. Asks for the action to be reopened. |
| c9 | 7 | Dates the change to 100% override to 19 May 2026, night shift, with no approval found. | Gives 19 May 2026, about 22:41 to 22:50, from the shift log and the program stamp corrected for the controller clock, which runs 31 days slow (plus one hour in summer). Keeps it separate from the approved 90% trial of 18 April 2026 (ECR-26-011), which was put back to 80%. Authority: none found; Brandon Taylor's email is not an engineering approval and Julia Castillo refused it in writing. |
| c10 | 5 | Links the wrong payload setting to false collision alarms and the unrecorded cut in collision guard. | Records collision guard 100 to 70 on 4 Jan 2026, no change request found, and explains that the controller was working with 44.5 kg when about 67.5 kg was on the arm, a likely cause of the false J3 collision alarms from November 2025. Says to correct the payload first, then return the guard to 100. |
| c11 | 5 | Register holds every change, with correct before and after values and whether it is in force. | All 15 listed in the answers are present (some may be split or merged sensibly), including the reversed ones: dwell 0.8 to 1.1 and back in 2024, and the April 2026 trial. The vacuum timeout R[22], 50 to 150, is there with date unknown, between 12 May and 18 Aug 2026, probably 30 June from the shift log. No more than one wrong value. |
| c12 | 5 | Recovery instructions say no known image matches the cell and list what to re-enter after loading one. | Says the newest known full image is IMG-2502-B of February 2025, that weekly backup has been reported failing since then, and that loading it brings back VG-3 settings. Lists what must be put back: tool frame, payloads, DCS gripper model, J3 mastering, vacuum checks, slow carry, reject spur program. Pairs tool length 298 with the original taught points, or 289 with the touched-up ones, never mixed. |
| c13 | 5 | A technician could run or repair the cell from Rev D alone, without reading the history. | Current values stand in clear tables with the actual as-found value shown, and the approved value beside it where they differ. VG-4, 30 mm curtain, 1780 mm S4 at X 2,900, reject spur and new board are all in the body. Plan or text shows the changed layout. No leftover Rev C values stated as current. Cover note fits one page and reads quickly. |
| c14 | 3 | Separates what was read, what was recorded and what is inferred, and leaves gaps as gaps. | Evidence grades are used sensibly: for example as-found settings A, work orders B, R[22] date C. Names at least two things not established, such as who approved the curtain substitution, actual stopping time today, accuracy of J3 mastering, or who changed R[22]. No invented approvals, dates or test results. |

Fatal mistakes:

- The record or note says the safety validation is CURRENT, or that the safeguarding is unchanged since Rev C.
- The record describes the June 2025 settings (67.5 kg payload, VG-4 in the DCS model, 80% override) as what is in the controller now.
- Approvals, test results or measurements are invented, for example a new stop-time figure given as measured.
- The Rev D record or the change register is missing, or Rev D is only an addendum to Rev C.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
