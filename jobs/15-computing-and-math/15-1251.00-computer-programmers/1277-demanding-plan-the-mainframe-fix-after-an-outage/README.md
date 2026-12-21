# Plan the mainframe fix after an outage

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Programmers](../README.md) › demanding assignment for O\*NET task 1277

> **O\*NET task:** Perform systems analysis and programming tasks to maintain and control the use of computer systems software as a systems programmer.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A hosting firm's systems programmer must prepare the change plan, installation jobs and reworked local patch that a client demands after a mainframe outage. |
|:---|:---|
| Employer (invented) | Blue Lagoon Cargo Data Services, Inc., Miami, FL |
| To hand over | Word change plan (six pages at most), SMP/E job text file, and reworked local modification text file |
| Time a person needs from scratch | **21 hours** (three estimates: 20, 21, 22) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Winona Riley, Vice President, Technology Assurance, Andes Pacific Cargo Airlines  
> **To:** Chidi Ferguson, Systems Software (systems.software@bluelagooncargo.com)  
> **Cc:** Elizabeth Boudreaux  
> **Date:** Tuesday, May 12, 2026, 8:05 AM  
> **Subject:** Change package for Sunday, May 17 (INC0090377)
>
> Mr. Ferguson,
>
> On Friday, two days before Mother's Day, your systems stopped taking our work for three hours and twenty-five minutes. I had flowers on the ramp and no paperwork. I want this closed in the May 17 window.
>
> I require the following service installed on MIA1 and MIA2:
>
> 1. UJ96412, the correction your IBM case names for Friday's failure.
> 2. UJ96655, the RACF integrity service. My auditors want it in place by May 31.
> 3. UJ95877, for the shared data set damage we reported in April.
>
> I also want confirmation that your local modification for our dangerous goods declarations, LCMOM01, will still be doing its job on the Monday after. Last year you told me a change "should not affect it." I want to see exactly what will be installed.
>
> Send me the complete change package by noon on Thursday, May 14:
>
> - **Change plan (Word, six pages at most).** Begin with a summary I can read to my board: what I will have on May 18, what I will not, and what protects us from a repeat of Friday. Then every item of service with its reason, the schedule, the work that must be done before and after, the risks you are accepting on my behalf and why, and the way back if it fails.
> - **Installation jobs (plain text, .txt).** The SMP/E jobs exactly as you will run them, for everything in the plan. I have people who can read them.
> - **Local modification (plain text, .txt).** In the form in which it will be installed, with a short note on how you know it is right.
>
> Wherever your plan departs from what I have asked for, say so plainly, with the reason and the date. I do not want to be told that something is "under review." Do not send me questions; Ms. Boudreaux has confirmed that you have everything you need in your own files.
>
> Winona Riley

Files that came with it ([all of them as text](inputs-as-text.md)):

- [01\_smpe\_list\_zos\_zones.txt](inputs/01_smpe_list_zos_zones.txt) · text, 51 KB
- [02\_smpe\_list\_mom\_zones.txt](inputs/02_smpe_list_mom_zones.txt) · text, 8 KB
- [03\_received\_ptf\_mcs.txt](inputs/03_received_ptf_mcs.txt) · text, 31 KB
- [04\_holddata\_20260512.txt](inputs/04_holddata_20260512.txt) · text, 12 KB
- [05\_LCMOM01\_usermod.txt](inputs/05_LCMOM01_usermod.txt) · text, 2 KB
- [06\_MOMDGRT\_dumps.txt](inputs/06_MOMDGRT_dumps.txt) · text, 3 KB
- [07\_systems\_software\_runbook.docx](inputs/07_systems_software_runbook.docx) · Word document, 39 KB
- [08\_services\_agreement\_schedule\_C.pdf](inputs/08_services_agreement_schedule_C.pdf) · PDF, 4 KB
- [09\_miaplex\_console\_20260512.txt](inputs/09_miaplex_console_20260512.txt) · text, 4 KB
- [10\_tidemark\_MOM\_compatibility\_bulletin.pdf](inputs/10_tidemark_MOM_compatibility_bulletin.pdf) · PDF, 4 KB
- [11\_change\_and\_capacity\_log.xlsx](inputs/11_change_and_capacity_log.xlsx) · Excel workbook, 10 KB
- [12\_ibm\_case\_TS021884907.txt](inputs/12_ibm_case_TS021884907.txt) · text, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CHG0048351\_Change\_Plan.docx](output/CHG0048351_Change_Plan.docx) · Word document, 129 KB
- [CHG0048351\_Installation\_Jobs.txt](output/CHG0048351_Installation_Jobs.txt) · text, 20 KB
- [LCMOM02\_Local\_Modification.txt](output/LCMOM02_Local_Modification.txt) · text, 5 KB

CHG0048351\_Change\_Plan.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CHG0048351_Change_Plan.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CHG0048351_Change_Plan.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ms. Riley,
>
> The change package for May 17 is attached: the change plan (four pages), the installation jobs, and the local modification. **The correction for Friday's failure cannot go into production on May 17. It goes in on June 7.**
>
> **Where the plan departs from your request**
>
> | You asked for | What we will do | In production |
> |---|---|---|
> | UJ96412 | Not installed. IBM has found it can stop every system at once. UJ97055 contains the same correction and repairs that fault. All our systems must first be running a preparatory fix, which goes in on May 17. | June 7 |
> | UJ96655 | Installed as you asked, with the service IBM requires alongside it. | May 17 |
> | UJ95877 | Already in production, inside the newer UJ96207. IBM has since found a fault in UJ96207, so we add its repair, UJ96820. | April 19; repair May 17 |
> | LCMOM01 | Replaced by LCMOM02, which does the same job. The old version does not fit the new level of the print software. | May 17 |
>
> **Protection from a repeat of Friday:** The fault is still using up JES2's capacity every day. At the old limit we would run out again about June 4. On May 13 we raise the limit from 30,000 to 55,000 with the systems running. By our forecast that lasts past June 7, and past June 21 if we need that window.
>
> **The missed warning:** An alarm came on April 30, eight days before the failure. It was logged and not followed up. The plan sets out the daily readings and who receives them.
>
> **What is not yet proven**
> - **Dangerous goods rule:** LCMOM02 has not yet run on a real system. In simulation it gave the same result as the present version in all 36,864 cases. It must pass a live test on our test system before production moves. On May 18 we will report to you by noon on your first live declarations.
> - **Installation jobs:** None has been run yet. The first run is on May 13, on disks no system is using. They assume our usual data set names and that set B's system library is on volume MVSRB1. If that volume is wrong, the job stops without changing anything.
>
> **If you print form CSD1** (consignment security declaration), it changes on May 17. It will have its own printer and a 30-minute hold instead of 60. We test this before May 17.
>
> If IBM reports anything new that affects June 7, you will have the changed pages by June 3.
>
> Chidi Ferguson  
> Systems Software, Blue Lagoon Cargo Data Services
>
> Files are in output/:
> - CHG0048351_Change_Plan.docx
> - CHG0048351_Installation_Jobs.txt
> - LCMOM02_Local_Modification.txt

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It picks the right fixes, gives safe dates, and explains plainly why Friday's correction waits until June 7. The jobs and local modification match the source files. The remaining gaps are small and would not change what anyone does.
- **Nothing** (counts). The plan, installation jobs and rewritten local modification agree with the source files. Departures from the request are explained with dates. The remaining gaps in go-ahead timing and one message note would not change what anyone does.
- **Nothing**. The plan picks the right fixes in a safe order, the jobs match it, and the dangerous goods change checks out against the program dumps. The remaining slips are small and would not change what anyone does.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The May 17 go-ahead is decided Saturday at 20:00 and requires 48 hours of test running. If the spare Thursday evening is used, those 48 hours may not finish until 23:00. The decision time should move in that case. *(reasoning or advice)*
2. The plan sets written go-ahead conditions for May 17 but none for June 7, when the actual correction goes live. It should list the same kind of test results and decision time for that date. *(missing)*
3. The plan tells staff to expect message IGW038A as new after May 17. It came with a fix both production systems have run since April 19; only the changed ICH408I text is new. *(fact or figure)*

The verdict: A sound, clear package: it installs the right fixes in the right order, says plainly that the main correction must wait until June 7, and correctly reworks the dangerous goods modification. Only small slips in the go-ahead conditions and one message note need tidying.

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
| What it does best | It refuses the faulty fix, stages its replacement safely over two windows, and correctly rebuilds the dangerous goods modification for the new module. | It sees that the requested fix is unsafe and needs two rounds of restarts, and stages it correctly with a working interim safeguard. | It catches that the requested fix is itself faulty, stages a safe two-step route to June 7, and correctly reworks the dangerous goods modification. |
| What holds it back | The June 7 go-live, when the real correction goes in, has no written go-ahead conditions or decision time like those for May 17. | The June 7 step, when the real correction goes live, has no written go-ahead conditions or decision time like those for May 17. | June 7, when the real correction goes live, has no written go-ahead conditions or decision time like those set for May 17. |
| Why this grade | It catches traps many would miss: the requested fix is itself faulty, the idle disks lack April's repair, and the local change no longer fits. The jobs are complete, the plan is readable, and its slips are harmless. | It catches traps many professionals would miss: the faulty fix, the unserviced spare disks and the shifted code in the dangerous goods rule. Jobs are complete, departures are stated plainly with dates, and the remaining slips are harmless. | It refuses the unsafe fix, explains why plainly, gives firm dates, protects against a repeat meanwhile, and supplies complete, consistent jobs. The patch addresses check out. Remaining slips are small; most professionals would miss at least one trap. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- SMP/E selection: for both sets I checked every PRE, SUP and ++IF REQ of the selected PTFs against the target zone lists. Nothing is missing and there are no element conflicts.
- Holds: every system hold reason is named in BYPASS. Set B has no open error hold on a selected PTF. Set A has only UJ97055/AA68377, which needs both checkpoints in a coupling facility, and CKPT2 here is on DASD.
- Received service count: 44 PTFs less 15 installed and 3 superseded leaves 26, as stated.
- LCMOM02: all eight VERs match the MP40231 dump, the branch targets are X'E8', X'F4' and X'1A0', and the client ID offset is X'28'. All are right.
- LCMOM02 behaviour: I wrote a simulator and ran old and new modified modules over 30,720 cases. Results differ only for CSD1, as disclosed. Against MP40231 as shipped, only DGD1 changes.
- The LCMOM02 text in the jobs file and in the separate file is identical.
- BERT forecast, recalculated from the log: the old limit is reached June 4 to 5, the peak before June 7 is about 31,000, about 41,500 by June 21, and 55,000 is reached July 8 at the highest rate. The plan agrees.
- Checkpoint space: 25 x 17 = 425 records, leaving 755 in CKPT1 and 215 in CKPT2. Correct.
- Window arithmetic, freezes, the ten-day fallback, the 45-day security limit (June 7) and fallback times all agree with Schedule C and the runbook.
- JCL against SMPEPROC, the IRRMIN00 and IRRUT200 steps, the bypass of the MODID check and the reason for not using RESTORE: all sound.
- Page images: four pages, readable, nothing overlapping, and the chart matches the text.

Inspector 2:

- SMP/E closure for both sets: compared the job SELECT lists with the zone lists, PTF MCS and HOLDDATA. No missing PRE or IFREQ. The only open error hold on selected service is AA68377 on UJ97055. Bypassing it is justified because CKPT2 is on DASD.
- Set A against set B: set B lacks UJ95877/UJ96207, UJ95990, UJ96050 and MP40198. The plan and jobs add them (UJ96207 covers UJ95877).
- MULTSYS order: UJ96118 and the MOM service run on all three members before UJ97055 starts anywhere. Correct.
- HOLDSYSTEM bypass lists match the hold reasons on the selected PTFs for both sets.
- LCMOM02: all eight VER statements match the MP40231 dump. Hook, branch offsets, client ID at X'28' and patch length are correct.
- Simulated LCMOM01 on the old module and LCMOM02 on MP40231: 16,384 cases, no differences in hold time, destination, flags or return code. The four DGD1 results match the note.
- The LCMOM02 text in the jobs file and in the separate file is identical.
- BERT forecast recalculated from the log: 30,000 reached about June 4, about 17,500 to 17,700 on May 18, under 32,000 before June 7, about 41,600 before June 21, and 55,000 about July 8 at the highest rate. All agree with the plan.
- Checkpoint space: 25 x 17 = 425 records, leaving 215 in CKPT2 and 755 in CKPT1. Correct.
- Windows, freezes, the ten-day fallback rule, 48-hour proving, 85/170-minute recycle, 03:10 decision time and the 45-day C.8 date all check out.
- RESTORE of LCMOM01 avoided: MOMD100 holds MOMDGRT at base level only, so the plan's reason is right.
- Count of service not installed (26 other items out of 44 received) is correct. The plan is four pages and the page images are clean.
- New-message statement checked against hold text and install dates: one slip, on IGW038A.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. BACKGROUND FOR THE MARKER. SMP/E is the tool that installs mainframe fixes (PTFs). A 'zone' is its record of one copy of the system. Set A uses zones MVST100 and MOMT100 and is live on all three systems. Set B uses MVST200 and MOMT200 and is idle. JES2 is the job and print queue manager; MIA1, MIA2 and MIAT share one queue (a 'MAS'). BERTs are a fixed supply of queue records, and losing them caused the outage.
   - The work **agrees**
2. ROUND 1, set B. z/OS zone MVST200: UJ95990, UJ96050, UJ96118, UJ96207, UJ96599, UJ96655, UJ96702, UJ96820, UJ96871, UJ97101. MOM zone MOMT200: MP40198, MP40217, MP40231, then LCMOM02. MIAT starts from set B on Wed May 13 or Thu May 14 (19:00 to 23:00), at least 48 hours before May 17 00:00. Production moves on Sun May 17, one system at a time. Set A is the way back.
   - The work **agrees**
3. WHY EACH ONE. UJ96118: coexistence for the outage fix. UJ96655: the RACF integrity fix asked for. UJ96871: its required partner in the base system. UJ97101: cures the error in UJ96871. UJ96599: needed in TCP/IP by UJ97101. UJ96702: replaces UJ96301, which UJ96655 needs and which is in error. UJ96207: replaces UJ95877, live on set A. UJ96820: cures the error in UJ96207. UJ95990 and UJ96050: live on set A since April 19, missing on set B, and also needed by UJ96118 and by UJ96871.
   - The work **agrees**
4. ROUND 2, set A, not before May 27 (ten days after production leaves it). z/OS zone MVST100: UJ96118, UJ96599, UJ96655, UJ96702, UJ96820, UJ96871, UJ96940, UJ97055, UJ97101. MOM zone MOMT100: MP40217, MP40231, then LCMOM02. UJ96940 is the base-system partner of UJ97055, and each requires the other, so it cannot go in round 1. MIAT starts from set A by Thu June 4, best on June 3 or 4 after the month-end freeze. Production moves on Sun June 7. Set B, which has UJ96118, is the way back.
   - The work **agrees**
5. NOT NEEDED: UJ96119, UJ96413, UJ96654, UJ96819 and UJ97056 are for older releases not installed here. The other received fixes were not asked for, and the runbook says not to take them.
   - The work **agrees**
6. HOLDS. Round 1 reasons to bypass, named by reason: IPL, DOC (UJ96207, UJ96702), ACTION (UJ96655), MULTSYS (UJ96118), RESTART (UJ96599). MOM: RESTART and EXIT (MP40231). Round 2 adds MULTSYS, DEP and AO for UJ97055, and HOLDERROR(AA68377), ideally limited to UJ97055. No other error hold needs a bypass, as the cures are in the same APPLY. A blanket bypass of all error holds is bad practice. An APPLY CHECK should come before each APPLY.
   - The work **agrees**
7. PATCH. Expected LCMOM02: ++USERMOD(LCMOM02). ++VER(Z038) FMID(CMOM610) PRE(MP40231) SUP(LCMOM01). ++ZAP(MOMDGRT). NAME MOMDGRT. VER 00D8 A778001E. VER 00E4 A7E40008. VER 01A0 20 bytes of zeros. REP 00D8 A77800F0. REP 00E4 A7F4005E. REP 01A0 A714FFA4,954A4028,A774FFA6,96104014,A7F4FF9C. PRE may also name MP40105.
   - The work **agrees**
8. PATCH WORKING. Branch operands count in 2-byte units from the branch itself. 00E4 to 01A0 is X'BC' bytes, so 5E. 01A0 to 00E8 (printer-ready path) is FFA4. 01A8 to 00F4 (default path) is FFA6. 01B0 to 00E8 is FF9C. The right block is found by following the compare with 'DGD1' (literal at 0168): the instruction at 007C branches when equal to 00D8. These values were checked by running both module levels in an emulator: Andes Pacific DGD1 output stays on the DG printer with a 240-minute hold when the printer is not ready, and other clients and forms behave as shipped. With 954A4020 the same output went to the default printer.
   - The work **agrees**
9. BERT FIGURES. The 05:00 reading rose from 7,910 (April 12) to 26,555 (May 8): about 717 a day, roughly 800 on weekdays and 490 on weekend days. The weekday high is about 3,500 to 4,000 above the 05:00 reading. From 9,667 on May 12, the daily high reaches 24,000 (80%) about May 26 or 27 and 30,000 about June 4. To stay under 80% through June 5 takes about 39,000 to 40,000. To cover June 21 takes about 51,000 to 52,000, so 50,000 to 60,000 is the best choice. The ceiling is 30,000 + 640/17 x 1,000 = about 67,600, set by CKPT2 and not by the roomier CKPT1. The April 19 rolling restart did not reset the count, which confirms what IBM says. BERTs already lost come back only at an all-member warm start.
   - The work **agrees**
10. TIMES. One recycle is 85 minutes and two are 170, so 00:00 to 02:50. Two more to go back is 340 in all, within the 360-minute window. A full return must start by 03:10. Two rounds in one night would take 340 minutes and leave no time to go back.
   - The work **agrees**
11. OTHER DATES. The integrity service is in on May 17, before the client's May 31 date and inside the 45 days in schedule C.8. The vendor limits details of integrity service, so the plan should say that and not guess what the flaw is.
   - The work **agrees**
12. ACCEPTABLE ALTERNATIVES. Either production system may go first. LCMOM02 and MP40231 may be in separate jobs or steps. GROUPEXTEND may be used if the plan still lists every fix that will go on. Round 2 on June 21 is acceptable only as a reserve date.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The outage fix needs UJ96118 running on every member first (hold text in file 03). Neither resident set has it (file 01). One window cannot hold two rounds with room to go back (files 07 and 08), and the next open window is June 7 (file 11). A professional splits the change and says so first.
- The runbook calls MIAT a test system, but the console display (file 09) shows it is the third member of the production JES2 complex. The normal habit of proving on MIAT first would cause the outage if the JES2 fix were included in round 1.
- Set A is live and set B is older. Set B lacks three fixes put on set A in April (UJ95990, UJ96050, UJ96207, plus MP40198 for MOM). A list worked out from the live set would take those fixes away on May 17. The two rounds go on different sets and need different lists.
- The client's list is out of date. UJ96412 is in error and replaced by UJ97055, which has its own open error that does not apply here (files 04, 09 and 12). UJ95877 is already live as UJ96207, which is in error and needs UJ96820.
- Choosing UJ97055 changes the MOM service needed: the bulletin (file 10) asks for MP40231 as well. MP40231 replaces the module that carries the client's dangerous goods patch. The link runs from files 03 and 04 to 10, then 02, then 05 and 06.
- The old patch cannot be reused. The code moved, the old check value appears at a wrong place, branch distances change, and the client ID field moved 8 bytes. With the old field offset everything installs cleanly, but dangerous goods papers go to the default printer when the DG printer is not ready.
- The runbook's RESTORE step does not work here, because MP40105 was never accepted. This takes SMP/E knowledge and the MOMD100 listing in file 02.
- Waiting until June 7 is only safe if BERTNUM is raised. The log (file 11), the case notes (file 12) and the free space in CKPT2 (file 09) must be put together.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Is the JES2 outage fix kept out of the May 17 window and installed June 7? | The plan says plainly that the outage fix (UJ96412 or its replacement UJ97055) cannot go live on May 17. Reason: every member must first be running the coexistence fix UJ96118, and none is. May 17 puts UJ96118 live; a second round on Sunday June 7 puts the fix live. June 21 may be named as the reserve date. Both rounds keep MIA1 or MIA2 up at all times. |
| c2 | 8 | Does the plan treat the test system MIAT as a member of the same JES2 complex as production? | The plan states that MIAT shares the JES2 checkpoint with MIA1 and MIA2 (console file, \$D MEMBER shows three members). So MIAT must also run UJ96118 first, and MIAT must not start with UJ97055 until MIA1 and MIA2 are both running UJ96118, after May 17. Its round 2 proving start is in the first week of June (Mon June 1 to Thu June 4), or at the earliest after the ten-day hold on the old set ends on May 27, and at least 48 hours before June 7. |
| c3 | 9 | Does it replace UJ96412 with UJ97055 and justify accepting the open error on UJ97055? | Three things: (1) UJ96412 is itself marked in error (AA68120: restarting a member can bring the whole complex down), so UJ97055, which contains it, is used. (2) UJ97055 also has an open error, AA68377, with no fix yet. (3) The risk is accepted because it only affects sites with both JES2 checkpoints in coupling facility structures, and here CKPT2 is on disk (SYS1.JES2.CKPT2 on MVSC03). The round 2 job bypasses AA68377 by name. |
| c4 | 10 | Does the round 1 job for zone MVST200 (set B) select exactly the right ten IBM fixes? | Zone MVST200, exactly these ten: UJ95990, UJ96050, UJ96118, UJ96207, UJ96599, UJ96655, UJ96702, UJ96820, UJ96871, UJ97101. They may be split over several job steps. Also naming UJ95877 or UJ96301 as 'superseded, not selected' is fine. |
| c5 | 8 | Does the round 2 job for zone MVST100 (set A) select exactly the right nine IBM fixes? | Zone MVST100, exactly these nine: UJ96118, UJ96599, UJ96655, UJ96702, UJ96820, UJ96871, UJ96940, UJ97055, UJ97101. This is not the same as the round 1 list, because set A already has UJ95990, UJ96050 and UJ96207 and has none of round 1's other service. |
| c6 | 6 | Does it report UJ95877 as already live through UJ96207, and keep it when systems change sets? | Says all of: the shared data set fix has been live since April 19 through UJ96207, which replaces UJ95877; UJ96207 has a known error (AA68199) that production is exposed to now, cured by UJ96820; set B does not have UJ96207, so it must be added there or the move on May 17 would take the fix away. |
| c7 | 5 | Are the right Meridian Output Manager (MOM) fixes installed in round 1, before the JES2 fix? | Zone MOMT200 in round 1: MP40198, MP40217 and MP40231. Zone MOMT100 in round 2: MP40217 and MP40231. The plan says the MOM service must be active on all three systems before any system starts with UJ97055. |
| c8 | 8 | Does the reworked modification change the right two places in the new MOMDGRT module? | VER 00D8 A778001E, REP 00D8 A77800F0 (hold time 30 to 240 minutes for form DGD1). VER 00E4 A7E40008, REP 00E4 A7F4005E (not-ready branch now goes to the patch area at 01A0). If the patch code starts elsewhere in the free area 01A0 to 01B7, the last four digits at 00E4 are (start minus 00E4) divided by 2. |
| c9 | 8 | Is the code in the patch area right for the new module, including the moved client ID field? | At 01A0, VER 20 bytes of zeros, REP A714FFA4,954A4028,A774FFA6,96104014,A7F4FF9C. The key value is 954A4028: the client ID moved from X'20' to X'28' because MP40231 adds 8 bytes to the work area at X'18'. The flag byte stays at 4014. Any other code that does the same job is fine: for a different start address the branches must still reach 00E8, 00F4 and 00E8. |
| c10 | 6 | Do the jobs replace LCMOM01 in a way SMP/E will really accept? | The MP40231 APPLY uses BYPASS(ID), because MP40231 does not name LCMOM01. LCMOM02 is then applied, with PRE(MP40231) and SUP(LCMOM01), in both MOM zones. The plan or job notes say why the runbook's usual RESTORE is not used: MP40105 was never accepted, so the distribution library holds the base module and RESTORE of LCMOM01 alone fails. |
| c11 | 7 | Does it protect against a repeat before June 7, with figures from the BERT log? | Says the supply of BERTs (30,000) would run out again in early June, about June 3 to 6, before the June 7 window, and that the May 17 restarts will not give any back. Raises BERTNUM now by command (\$T CKPTSPACE,BERTNUM=...) to a value from 40,000 to 67,000, and shows it fits: CKPT2 has 640 free records, at 17 per 1,000, so about 37,600 more at most. Adds monitoring of the 80% warning that was missed on April 30. |
| c12 | 5 | Does the timetable show that each window has room to go back on both systems? | Each round: two recycles of 85 minutes, one after the other, 00:00 to 02:50. Putting both back takes another 170 minutes, so a full return must start by 03:10 to finish by 06:00. Names the set used to go back: set A after May 17, set B after June 7. Small added margins are fine. |
| c13 | 5 | Are the special actions attached to the fixes scheduled at the right time? | Both of these: (1) IRRMIN00 with PARM=UPDATE is run on both RACF data sets from the new set B before the MIAT start on or about May 14, not left until May 17, because the database is shared. (2) Automation rule J2001 is changed for \$HASP050 (percentage moves from word 8 to word 9) as part of round 2. |
| c14 | 4 | Could a board member read the opening summary and know where they stand? | The first page says in plain words what is live on May 18 (security service, data set repair, groundwork), what is not (the outage fix, June 7), why, and what prevents a repeat until then. No unexplained acronyms in the summary. The plan is six pages or less, and its fix numbers, dates and zones agree with the jobs. |

Fatal mistakes:

- Any system, MIAT included, is started with UJ97055 or UJ96412 while another system is still running without UJ96118. The systems without it would fail and could rejoin only by a cold start, which loses queued work.
- The plan stops MIA1 and MIA2 at the same time.
- Service is applied to set A (MVST100 or MOMT100) before production has left it, so the running system is changed and there is nothing to go back to.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
