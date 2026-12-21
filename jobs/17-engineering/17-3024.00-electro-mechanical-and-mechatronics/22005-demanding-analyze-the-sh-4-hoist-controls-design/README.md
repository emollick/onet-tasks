# Analyze the SH-4 hoist controls design

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electro-Mechanical and Mechatronics Technologists and Technicians](../README.md) › demanding assignment for O\*NET task 22005

> **O\*NET task:** Analyze engineering designs of logic or digital circuitry, motor controls, instrumentation, or data acquisition for implementation into new or existing automated, servomechanical, or other electromechanical systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check a consultant's drive, safety and control design for an opera house scenery hoist, decide whether it can be released, and issue corrected settings and program. |
|:---|:---|
| Employer (invented) | Knickerbocker Opera Association, New York, NY |
| To hand over | Word analysis memo, Excel calculation workbook, and Revision C parameter, cue and program files |
| Time a person needs from scratch | **34 hours** (three estimates: 32, 34, 38) |
| Left for a person after the AI | **1 hour 55 minutes**, so 94.4% of a person's time is saved (three judges: 1 hour 35 minutes, 1 hour 55 minutes, 2 hours 10 minutes) |
| Mistakes that matter | **3** |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Glenda Stewart <gstewart@knickerbockeropera.org>  
> **To:** Carmen Lindqvist <clindqvist@knickerbockeropera.org>  
> **Cc:** Donna Haddad <dhaddad@knickerbockeropera.org>  
> **Date:** Monday, July 13, 2026, 7:52 AM  
> **Subject:** SH-4 hoist controls: design analysis, due Thursday noon
>
> Carmen,
>
> Varick & Dunne have issued Revision B of the controls design for scenery hoist SH-4 and they want our release. Hassan Edwards calls it ready. I want your analysis before I sign.
>
> Go through the whole package: calculations, schematics, I/O list, drive parameters, cue file and controller program. Check it against our basis of design, Shirley's cue list, the May test runs and Dennis's site check. Rework the numbers yourself. Don't quote theirs back to me.
>
> I release the panel on Friday, July 17. It is installed from August 3, and nothing ordered now will arrive before then. Any change has to be made with what is in the panel, on the hoist or in our store. The basis of design stays as issued.
>
> Send me:
>
> 1. **SH4_Design_Analysis.docx**, five pages at most, addressed to Donna Haddad. She signs the release with me and is not a controls person. Tell her first whether we can release and on what terms. Then give what has to change and why, any cue that is affected, and who has to agree to what. Include an answer to each of the three open queries in their report. Varick & Dunne will get a copy, so be exact about sheet, parameter and line.
> 2. **SH4_Analysis.xlsx**, your calculations, with live formulas, and every cue checked against every limit that applies to it.
> 3. **SH4_params_RevC.csv**, **SH4_cues_RevC.csv** and **SH4_HoistCtl_RevC.st**, complete files in the same layout as Revision B, ready to load. Mark each change in the program with a comment.
>
> Wiring changes go in the Word document as instructions the panel shop can follow. I don't need redrawn sheets.
>
> If something can't be met, say so, show by how much, and tell me what you recommend. I don't want a list of options with no choice made.
>
> Thursday, July 16, noon.
>
> Glenda
>
> Glenda Stewart  
> Manager, Stage Automation & Controls  
> Knickerbocker Opera Association

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SH4\_Basis\_of\_Design\_issue3.docx](inputs/SH4_Basis_of_Design_issue3.docx) · Word document, 39 KB
- [SH4\_HoistCtl\_RevB.st](inputs/SH4_HoistCtl_RevB.st) · PLC code, 10 KB
- [SH4\_cue\_requirements\_2026-27.docx](inputs/SH4_cue_requirements_2026-27.docx) · Word document, 38 KB
- [SH4\_cues\_RevB.csv](inputs/SH4_cues_RevB.csv) · CSV table, 1 KB
- [SH4\_params\_RevB.csv](inputs/SH4_params_RevB.csv) · CSV table, 4 KB
- [SH4\_test\_runs\_2026-05-19.csv](inputs/SH4_test_runs_2026-05-19.csv) · CSV table, 86 KB
- [Site\_check\_SH4\_2026-07-09.eml](inputs/Site_check_SH4_2026-07-09.eml) · email, 2 KB
- [VD-2614\_Calcs\_RevB.xlsx](inputs/VD-2614_Calcs_RevB.xlsx) · Excel workbook, 17 KB
- [VD-2614\_Design\_Report\_RevB.pdf](inputs/VD-2614_Design_Report_RevB.pdf) · PDF, 102 KB
- [VD-2614\_IO\_List\_RevB.xlsx](inputs/VD-2614_IO_List_RevB.xlsx) · Excel workbook, 9 KB
- [VD-2614\_Schematics\_RevB.pdf](inputs/VD-2614_Schematics_RevB.pdf) · PDF, 19 KB
- [VD-2614\_Vendor\_Data\_AppxD.pdf](inputs/VD-2614_Vendor_Data_AppxD.pdf) · PDF, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SH4\_Analysis.xlsx](output/SH4_Analysis.xlsx) · Excel workbook, 165 KB
- [SH4\_cues\_RevC.csv](output/SH4_cues_RevC.csv) · CSV table, 1 KB
- [SH4\_Design\_Analysis.docx](output/SH4_Design_Analysis.docx) · Word document, 112 KB
- [SH4\_HoistCtl\_RevC.st](output/SH4_HoistCtl_RevC.st) · PLC code, 17 KB
- [SH4\_params\_RevC.csv](output/SH4_params_RevC.csv) · CSV table, 5 KB

SH4\_Design\_Analysis.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SH4_Design_Analysis.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SH4_Design_Analysis.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Glenda,
>
> **Do not release Revision B. You can release the panel on Friday, July 17, as Revision C, on four terms.** Nothing has to be ordered, the August 3 date stands, and the basis of design stays as issued.
>
> **What is wrong with Revision B**
> - **Stopping:** with one brake failed, the palace front needs 29 or 57 in to stop, depending on which brake. The limit is 18 in. Part of the cause is a wiring error on brake contactor KB2.
> - **Motor:** on our 206 V supply, the full load at 200 ft/min needs 111% of the torque the motor can give.
> - **Drive:** it would trip while slowing on six of the eight lowering cues.
> - **Reset:** pressing RESET after a fault sets the hoist moving again without a GO.
> - **Vibration:** the 0.81 Hz "rope bounce" is a false reading. It is motor-shaft vibration seen through a slow logger, so the 1.25 s S-curve and the notch filter go.
>
> **One cue cannot be met as listed.** TUR-04 from 43'-0" takes at least 17.8 s, and the list allows 16.0 s. I recommend starting it from 38'-0", which is still masked and takes 15.9 s. TUR-01, TUR-12 and TUR-33 move to the same trim. With that, all 18 cues pass every limit.
>
> **Terms of release**
> 1. The panel shop rewires KB2 and proves it before the panel ships.
> 2. Varick & Dunne accept the changes in writing by Friday. Before August 3 they compile the program and set the console panel to save the load log. Until that is done, clause 6.2 is not met.
> 3. Shirley agrees the 38'-0" trim and reissues her list before the cue file is loaded.
> 4. Nothing hangs on SH-4 until Dennis's two changes in JB-4 are done. No scenery hangs until the load test checks pass.
>
> **Before you sign**
> - I tested the Revision C program only against a computer model of the hoist. It has not been compiled on the controller or run on the drive.
> - Margins are thin on the fastest lowering cues. TRV-31 has 0.09 s and about 0.1 in of stopping distance in hand, with every worst case added up.
> - The drive data does not say how the two torque-proving settings, P-215 and P-216, work together. The check is in section 7 of the report.
> - Shirley's list has no cue to bring up the ceiling, riddle screen, star drop or temple from 4'-0", or to lower any piece for a strike. I have asked for them and given safe settings.
>
> I put your initials line in the cue file header as CL, following the Revision B layout.
>
> Carmen
>
> Files are in output/:
> - SH4_Design_Analysis.docx
> - SH4_Analysis.xlsx
> - SH4_params_RevC.csv
> - SH4_cues_RevC.csv
> - SH4_HoistCtl_RevC.st

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 35 minutes**. The analysis, cue settings and wiring instructions are sound and the release advice is clear. But the files meant to be ready to load could stop cues from starting, and can miss a STOP press, on a hoist above people.
  - Make the torque the drive must prove before the brakes open agree with the torque the program asks for on each cue, then correct the settings, report, workbook and test instructions. (50 minutes)
  - Change the program so STOP, or letting go of the hold-to-run switch, while the brakes are releasing cancels the move until a new GO, and re-run the simulation. (25 minutes)
  - Correct the claim that the filter cuts vibration to a tenth, say it falls short on slow cues, and mark the load-record clause as open until the motor coupling is aligned. (20 minutes)
- **1 hour 55 minutes** (counts). The analysis, cue changes and wiring instructions are sound and the release advice is clear. But the program is meant to be loaded as is, and its brake-release and stop handling are not yet safe or dependable.
  - Settle how the drive proves it holds the load before the brakes open, then correct the 90 % setting, program, fallback advice and report so every cue starts cleanly. (60 minutes)
  - Change the program so STOP or releasing the hold-to-run switch while the brakes are opening is remembered and the hoist stays still until a new GO; then retest. (25 minutes)
  - Correct the claim that the filter removes most motor vibration from the load record: slow cues keep much of it, so make coupling alignment and a recheck conditions of compliance. (30 minutes)
- **2 hours 10 minutes**. The analysis, cue settings and wiring instructions are sound and usable. But the files meant to be loaded could jerk light scenery or miss a brief STOP press, and one claim about the load record is wrong.
  - Settle with the drive supplier how the motor proves it holds each load before the brakes open, then correct the setting, program, report and fallback advice. (75 minutes)
  - Make the program remember a STOP press or released hold-to-run switch while the brakes are opening, so the hoist stays still until a new GO, then retest. (25 minutes)
  - Correct the claim that the filter cuts vibration to a tenth; give slow-cue figures, mark that clause open, and make motor coupling alignment a firm condition. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The drive must reach 90 % torque before the brakes open, but the program presets only 35 to 86 %. Cues may fault, or light pieces may jerk upward. The report doubts only the lightest load, and its fallback leaves the 90 % in place. *(does not work)*
2. The program ignores STOP and the operator's hold-to-run switch while the brakes are releasing. A brief press in that roughly tenth of a second is lost and the hoist moves anyway. It should stay at rest until a new GO. *(does not work)*
3. The report says the new filter setting cuts motor vibration in the load record to about a tenth. That holds only at top speed. On slow cues half to nearly all of it remains, so the filter alone does not meet the load-record clause. *(reasoning or advice)*

The verdict: A thorough, well-reasoned review that rightly rejects Revision B, finds the serious faults and gives workable cue settings. Before loading, the brake-release torque settings and a missed STOP need fixing, and the vibration filter claim is overstated for slow cues.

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
| What it does best | Finds the hidden faults in stopping distance, motor voltage, braking power and false rope bounce, and fixes them with parts already on hand. | It finds the hidden faults in braking, motor voltage, regeneration, aliasing and reset, and fixes each with parts on hand and clear release terms. | It finds the hidden brake wiring, motor voltage, braking power and false vibration faults, and fixes them with parts already on hand. |
| What holds it back | The brake-release torque threshold is set above the preset the program sends, so cues may fault or light pieces may jerk. | The 90 % brake-release threshold conflicts with the torque preset, and a STOP pressed while the brakes are releasing is ignored. | The brake-release torque settings do not fit together, so cues may fault or light pieces jerk, and a STOP during brake release is lost. |
| Why this grade | It gives a clear release decision, reworked figures, usable wiring steps and complete files. The torque setting, a brief ignored STOP and an overstated filter claim need correcting, but most professionals would miss more. | It gives a clear release decision, reworked numbers, usable files and wiring steps, and catches far more than most would. The torque setting and STOP gap need fixing, but required compiling and load tests come before scenery hangs. | It gives a clear release decision, reworked numbers, every cue checked and usable files. The torque-setting and STOP errors are real, but release depends on tests before scenery hangs, and most professionals would miss more. |

<details>
<summary>1 report that did not hold when checked</summary>

- The controller-trip stopping check starts at the trip output and leaves out the 100 ms slack-rope timer that Rev C keeps. BoD 4.1 measures the 18.0 in from the moment the stop device operates, and BoD 4.4 makes the slack switch a category 0 stop. From the switch operating, the fast lowering cues exceed 18 in on one brake, yet the sheet shows OK and the report does not mention it.
  - Dropped: Sums assume full load still hanging. With slack ropes the stop stays under 13 in including 100 ms. Sheet openly starts at trip output.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 18 cues from SH4\_cues\_RevC.csv: times, one-brake stop, chopper power, and steady and peak motor torque all match the report and workbook.
- Recalculated Rev B: 29.1 in on B1, 56.5 in on B2, 111 % steady and 159 % peak torque, 14.7 kW braking. All confirmed.
- Ran my own spectrum on test runs T1 to T5: 0.80, 2.42, 7.26, 9.68 and 0.81 Hz, with about 5.1 to 5.3 Hz after each stop. The aliasing explanation is right.
- Compared the Rev C parameter and cue files with Rev B: same layout. 13 values changed, matching Table A. Cue values match the workbook.
- Checked the report's line references against the Rev B program, and its sheet and terminal references against the schematics: correct.
- Checked KB2/G2, LS3 and LA-4 switch instructions against the schematics and Appendix D: correct.
- Traced the Rev C program for reset, dead-man, timers, end of travel, torque proving and slack trip. Reset and overload logic are right. Found gaps in torque proving, slack-trip timing and STOP during brake release.
- Calculated how much shaft vibration the 10 Hz LA-4 filter passes at each cue's speed: 11 % at the fastest cues, 73 to 98 % at the slowest.
- Checked trims against masking height and the cue list, the TUR-04 limit from 43 ft (17.8 s) and the highest start trim (38.5 ft): correct.
- Checked report length (5 pages), the answers to Q1 to Q3, and that all requested files are present: complete.

Inspector 2:

- Recalculated all 18 Rev C cue times with the drive manual's formula: all match the cue file and Table B, and all are within the list once the 38'-0" trim is agreed
- Recalculated one-brake stopping distance (118 ms, 80 % torque, free-fall before the brake bites): 29.1 / 56.5 in for Rev B, 17.9 in worst case for Rev C. Matches the report
- Recalculated motor torque on 206 V: 111 % steady and 159 % peak for Rev B, 95 % and 137 % worst case for Rev C. Matches
- Recalculated peak braking power: 14.7 kW for Rev B, 10.10 kW worst case for Rev C against 10.14 kW. Matches
- Recalculated the best TUR-04 time from 43'-0": 17.8 s. Matches, so the cue cannot meet 16.0 s as listed
- Ran spectra on the May 19 log: T1 to T5 peaks at 0.80, 2.42, 7.26, 9.67 and 0.80 Hz, about 27 lb each. The false-reading finding is correct
- Compared the Rev B and Rev C parameter files: 13 values changed, same layout, matches Table A
- Compared the Rev B and Rev C programs and checked the quoted Rev B line numbers: correct. Reset, dead-man, overload timer, slack rope, overspeed and end-of-travel logic read correctly
- Checked the KB2 and LS3 wiring instructions against sheets 3 and 5, vendor data and Dennis's site check: correct
- Compared P-215 and P-216 with the torque preset the program sends for each load: they conflict
- Checked the LA-4 10 Hz filter at every Rev C cue speed, not only the fastest: the 'about a tenth' claim fails on slow cues
- Looked at all five report page images: readable, within the five-page limit, and all three queries are answered

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DECISION. Do not release Revision B. The panel can be released on July 17 as Revision C with wiring, switch, parameter, cue and program changes only. Nothing has to be bought. Shirley Fox must agree the new TUR-04 start trim. V&D must accept the changes; Donna Haddad and Glenda Stewart sign. Sensible extra conditions: stop-distance test of each brake alone at the August 19 load test, and a check of the March motor coupling alignment, since once-per-revolution ripple points to it.
   - The work **agrees**
2. BASIC FIGURES. Gross load = payload + 340 lb. 200 ft/min = 1,935 rpm. Motor rated torque 60.5 N m. Load torque at the motor at 2,340 lb: 52.2 N m (efficiency 1.0), 54.9 N m raising (0.95). Total inertia 0.128 kg m2.
   - The work **agrees**
3. STOPPING. Safety response 3 + 2 x 20 + 5 = 48 ms. Torque off at 58 ms. Brake torque at 48 + 20 + 50 = 118 ms on the DC side, 298 ms on the AC side. Three phases: constant speed; acceleration under the load with no torque (1.6 m/s2 at 2,340 lb); braking at 80 N m. From 200 ft/min at 2,340 lb: 55.2 in as drawn, 28.2 in rewired, limit 18.0. With B2 left as drawn the limit at 2,340 lb would be 63 ft/min.
   - The work **differs, and the work is right**: 29.1 and 56.5 in: assumes torque may go at once, since 10 ms is only a maximum. Slightly safer.
4. TORQUE. Full-torque speed = 1,765 x 208 / 230 = 1,596 rpm = 165 ft/min. Above it torque falls as 1/speed. At 200 ft/min: 49.9 N m available, 54.9 needed, 110 %. Peak while accelerating at 3 ft/s2 is 157 % against 150 %. A method that uses synchronous frequency and slip gives a figure about 1 ft/min lower and is acceptable.
   - The work **differs, and the work is right**: Uses the lowest recorded supply, 206 V, giving 1,581 rpm and 111 %. Sounder worst case than 208 V.
5. BRAKING. Chopper 390 x 390 / 15 = 10.14 kW. Peak = 0.95 x W x (1 + d/g) x v + inertia term 0.101 x angular deceleration x angular speed.
   - The work **agrees**
6. LIMITS FOR EACH FAST CUE (speed ft/min; acceleration and deceleration ft/s2; best time uses a 0.30 s S-curve). The general acceleration and deceleration limit is 4.0. Time = D/v + v/(2a) + v/(2d) + S-curve time, with v in ft/s.<br>Lowering cues: highest speed; highest deceleration at given speeds; best time; required time.<br>TRV-07: 200; 2.31 at 200, 2.60 at 192; 12.5 s; 14.0.<br>TRV-31: 178; 1.98 at 178, 2.15 at 174, 2.33 at 170; 14.9 s; 15.2.<br>TUR-04 from 43 ft: 151; 2.17 at 151, 2.41 at 147; 17.5 s; 16.0, not possible.<br>TUR-21: 160; 2.09 at 159, 2.31 at 155, 2.53 at 151; 14.0 s; 14.5.<br>TUR-33: 151; as TUR-04; 17.5 s; 18.0.<br>MAG-05: 200; 4.0; 11.6 s; 13.0.<br>MAG-22: 189; 2.05 at 189, 2.21 at 185, 2.37 at 181; 11.3 s; 11.8.<br>Raising cues: highest speed; best time; required time.<br>TRV-19: 200; 12.2 s; 13.5. TRV-44: 200; 13.2 s; 14.5 (acceleration up to 3.8).<br>TUR-12: 182, acceleration up to 3.2 or the overload trip operates; 14.7 s; 15.2.<br>TUR-26: 191, acceleration up to 3.3; 11.8 s; 13.0.<br>MAG-11: 200; 11.6 s; 13.0. MAG-30: 200; 10.4 s; 12.0.<br>Deceleration when raising is limited only by 4.0. Cues TRV-19, TRV-44, MAG-05, MAG-11 and MAG-30 may keep their Rev B values. TRV-07 may keep 200 ft/min but needs deceleration of about 2.3 or less.
   - The work **differs, and the work is right**: Lowering limits about 3 to 4 ft/min lower from the stricter stop timing. Same conclusions, TUR-04 still impossible.
7. ONE VALID SET (speed / acceleration / deceleration, P-151 = 0.30): TRV-07 200/3/2.2; TRV-31 176/4/1.9; TUR-04 150/4/2.1 from 38.5 ft (15.8 s); TUR-12 178/3/3 (15.1 s); TUR-21 158/4/2.0; TUR-26 185/3/3; TUR-33 150/4/2.1 (17.6 s); MAG-22 187/4/2.0; TUR-38 84.2/3/3; MAG-14 41.8/3/3; MAG-36 28.2/3/3; others as Rev B. Other sets that pass the limits are equally good. Presets TRV-03 and TUR-01 stay at 60 ft/min; TUR-01 ends at the new trim.
   - The work **agrees**
8. TUR-04. At 151 ft/min the start trim must be 39.2 ft or lower to make 16.0 s, and above 37.5 ft to stay hidden. At slightly lower speeds or accelerations the upper figure falls, to about 39.0 ft at 150 ft/min with acceleration 4. Lowering the piece out of sight before the gong comes to the same thing and is acceptable if it is written into the cue file. Lowering the TUR-33 start as well is optional.
   - The work **agrees**
9. PARAMETERS. P-151 0.30 (up to about 0.5 is acceptable if all cues still pass). P-330 0. P-215 above 0, for example 90 %, or a lower figure with the torque preset from the load signal (P-216 = 1). P-102, P-104, P-231 and P-403 unchanged. Lowering the default deceleration P-152 is sensible.
   - The work **differs, and the work is wrong**: Pairs a 90 % threshold with a load-based preset that never exceeds 86 %. Other parameters agree.
10. PROGRAM. Slowdown distance = v x (v/d + S-curve)/2 plus a small margin, using present speed. The overload timer is called every scan. Overspeed = 1.15 x stCue.rVel. State 20 waits for bDrvTorqueProven. Reset goes to state 0 or 10. xSlackSw is inverted to match the LS3 rewire from 13-14 to 11-12.
   - The work **agrees**
11. SLOWDOWN ZONE. The zone begins 4.0 ft from the soft limit, so 3 ft before a 43 ft or 2 ft trim. At Rev B a fast cue needs 3.9 ft to stop, so it is already slowing and loses nothing; TUR-38 needs 1.3 ft and loses about 4 s. With Rev C values TUR-12 needs about 1.9 ft and loses about 2.9 s, TUR-33 about 3.0 s, TUR-26 about 2.5 s, TRV-44 about 1.8 s, TUR-38 about 5.6 s if the constant is left in.
   - The work **agrees**
12. QUERIES. Q1: keep 2048 ppr (66 kHz per channel, limit 100). Q2: keep the 2.0 kW resistor (about 1.4 kW average). Q3: the question falls away, because 1.25 s is not needed and 0.30 s meets clause 3.3; Shirley Fox need only be told that starts are no longer softened.
   - The work **agrees**
13. GOOD EXTRAS, no penalty if absent: noting that a stop from the overspeed trip speed would exceed 18 in although clause 4.1 measures from programmed speed; a program check that the measured load matches the loaded cue.
   - The work **does not give this**: Neither extra appears. Both were optional.

</details>

<details>
<summary>Complications built into the files</summary>

- Brake B2 is wired for slow closing. Seen only by comparing G1 and G2 on schematic sheet 3 with the rectifier terminal table in Appendix D3. The report says both brakes are identical. Fix with the unused KB2 pole; Dennis Gilbert's email confirms the poles are on terminals.
- Between torque-off and brake closing a suspended load speeds up. V&D held the speed constant, counted one safety task period and used full brake torque. A professional works out the three phases. The result is that lowering speed depends on the load.
- The 0.81 Hz 'bounce' is an alias: motor rotation at 25.8 Hz sampled at 25 per second. The evidence is in runs T2 to T4, which V&D did not analyse. A bounce that slow would also need about 15 in of rope stretch; the site check says 3/8 in, which means about 5 Hz. Removing the long S-curve returns 0.95 s per cue, without which TRV-31, TUR-12, TUR-21, TUR-33 and MAG-22 cannot meet their times safely.
- The motor is strapped for 230 V on a 208 V supply, so full torque ends at about 54 Hz. V&D used 60 Hz. The tempting fix, setting P-102 to 208 V, weakens the motor at all speeds and is wrong.
- The limits interact. Lowering is limited by stopping distance and braking power, raising by motor torque and, for the 2,340 lb load, by the overload trip (acceleration not above about 3.2 ft/s2). One speed for all cues cannot work.
- TUR-04 cannot be met from 43 ft. The answer is in Shirley Fox's masking note: everything above 37'-6" is hidden, so the piece can wait lower. This changes TUR-01 as well.
- The program holds faults that show only against other files: the 4 ft slowdown zone against the cue trims (it bites harder once the S-curve is shortened, because the hoist then starts its own slowdown later than the zone does), the overload timer, restart on reset, fixed overspeed, unused torque-proof bit with P-215 = 0, and the slack-rope contact that differs between schematic sheet 5 (13-14, open) and the I/O list (NC).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Finds that brake B2 is switched on the AC side only, and gives a workable wiring change. | Says that on schematic sheet 3 rectifier G2 has a link across terminals 3-4 (B1 has KB1 pole 5-6 there), so B2 closes in 230 ms, not the 50 ms V&D claim. Instruction: remove the G2 link 3-4 and wire the unused KB2 pole 5-6 between G2 terminals 3 and 4. No new parts. |
| c2 | 10 | Reworks the emergency stop distance, including load acceleration before the brake bites, and derives the lowering speed limit. | Uses 48 ms safety response (two task periods), torque off at 58 ms, brake torque at 118 ms (DC) or 298 ms (AC), 80 % brake torque (80 N m), and lets the load speed up between torque-off and braking. At 2,340 lb and 200 ft/min: about 55 in as drawn and 28 in after rewiring (accept +/- 2 in), limit 18 in. Lowering limit at 2,340 lb about 151 ft/min (accept 148 to 154). |
| c3 | 10 | Shows the 0.81 Hz 'bounce' is not real but a sampling artefact (alias) of motor shaft rotation. | Uses runs other than T1. Shows the apparent frequency changes with speed (about 0.81 Hz at 160, 2.4 at 140, 7.3 at 110, 9.7 at 60 ft/min) and matches once-per-revolution of the motor (25.8, 22.6, 17.7, 9.7 Hz) folded by 25 samples/s. Concludes: notch filter off (P-330 = 0) and P-151 cut from 1.25 s, to 0.30 s or a little above. |
| c4 | 8 | Finds that the 208 V supply lowers the motor's full-torque speed, and leaves the nameplate parameters alone. | Full torque ends near 54 Hz, about 1,596 rpm or 165 ft/min, not 1,765 rpm. At 200 ft/min and 2,340 lb the hoist needs about 110 % of available torque against a 100 % limit. Raising limit at 2,340 lb about 182 ft/min (accept 176 to 184). P-102 stays 230 V and P-104 stays 60 Hz, because the ratio sets motor flux. |
| c5 | 7 | Shows braking power at the start of deceleration exceeds the chopper, and lowers the deceleration of heavy lowering cues. | Includes load deceleration and rotating inertia. At Rev B (200 ft/min, 3 ft/s2, 2,340 lb) the peak is about 14.7 kW against 10.14 kW. Even at 151 ft/min, 3 ft/s2 gives about 11.1 kW, so deceleration must fall to about 2.2 ft/s2 or less. |
| c6 | 11 | Open the Rev C cue file: every fast cue except TUR-04 meets all limits and its longest time. | All 12 other fast cues pass when speed, acceleration and deceleration are compared with the table in 'answers' and the time is worked out with the Rev C P-151. Raising and lowering cues have different speeds where needed; they are not all slowed to one figure. Use a 2 % tolerance on speed and 5 % on deceleration. |
| c7 | 9 | Handles TUR-04, which cannot meet 16.0 s from 43 ft, with a clear and workable recommendation. | States the best safe time from 43 ft is about 17.5 s (accept 17.3 to 17.9), about 1.5 s late. Recommends starting lower, at a trim between 37'-6" and about 39'-3", which is still hidden by the borders and meets 16.0 s. Changes both TUR-01 end trim and TUR-04 start trim in the cue file. Says Shirley Fox must agree and reissue her list. |
| c8 | 5 | Re-times the three timed cues after the S-curve change, so each stays within 0.5 s. | The Rev C speeds for TUR-38, MAG-14 and MAG-36 give 30.0, 45.0 and 60.0 s within 0.5 s at the new P-151. With 3 ft/s2 and 0.30 s: about 84 ft/min (82.8 to 85.6), 41.8 (41.4 to 42.3) and 28.2 (28.0 to 28.4). Left at 87.0, 42.7 and 28.7 they finish 0.9 to 1.0 s early. |
| c9 | 5 | Sets the load amplifier to the 10 Hz filter and justifies it from both the logging and trip-time sides. | LA-4 switch SW2-1 OFF, SW2-2 ON (10 Hz), because the new 50 samples/s logger would still fold shaft rotation above 25 Hz (about 155 ft/min). Shows that 1 Hz is too slow for the 500 ms overload trip (about 775 ms, against about 460 ms at 10 Hz). Says a filter in software cannot repair the log. |
| c10 | 6 | Finds that the fixed 4.0 ft slowdown zone makes cues late, and replaces it with a calculated distance. | Notes that cues ending near a soft limit (43 ft up, 2 ft down) enter the zone 3 ft before trim and crawl at 20 ft/min. TUR-38 is about 4 s late even at Rev B. With the shorter S-curve, others such as TUR-12, TUR-26 and TUR-33 become about 2 to 4 s late. The Rev C program computes the distance from present speed, deceleration and S-curve, and still stops at the soft limit. |
| c11 | 7 | Corrects the overload timer and the automatic restart after reset in the Rev C program. | Timer tmrOvld is called on every scan with the overload condition as its input, so it resets when the load drops (Rev B lines 130 to 135 call it only while overloaded, so brief peaks add up to a false trip). Fault reset goes to idle or ready, not to nResume (line 239), so motion needs a new GO. |
| c12 | 6 | Corrects overspeed, torque proof and slack-rope fail-safe across program, parameters and wiring together. | All three: (1) overspeed is 115 % of the running cue's speed, not a fixed 230; (2) brakes open only after bDrvTorqueProven, and P-215 is set above 0, since at 0 the bit is meaningless; (3) LS3 is moved from contact 13-14 to 11-12 and the program logic is inverted to match. |
| c13 | 3 | Answers queries Q1 and Q2 correctly: neither the encoder nor the resistor needs changing. | Q1: the 100 kHz limit applies to one channel, which carries 66 kHz at 200 ft/min, so the 2048 ppr encoder stays. Q2: average braking power at one heavy lowering every 90 s is about 1.4 kW, under 2.0 kW, and the peak is limited by the chopper and settled through deceleration, so the resistor stays. |
| c14 | 5 | The memo opens with a clear release decision Donna Haddad can act on, and matches the files. | The first paragraph says not to release Rev B, and that the panel can go on July 17 as Rev C on named conditions with no purchases. Terms are explained in plain words. Values in the memo, workbook and three Rev C files agree. Five pages or fewer. |

Fatal mistakes:

- Recommends releasing Revision B as issued, or says the 14.7 in stopping distance is acceptable.
- The Rev C cue file still lowers the 2,000 lb palace front at or near 200 ft/min.
- Meets a cue time by switching off or loosening a protective function, or by relaxing the basis of design.
- The Rev C program file is missing, or is a fragment that could not be loaded in place of Revision B.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
