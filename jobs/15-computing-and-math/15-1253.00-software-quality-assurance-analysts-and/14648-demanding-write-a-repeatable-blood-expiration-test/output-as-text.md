# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Note\_to\_Walter\_Davis\_TP-0118\_Rev\_B\_results.docx

[Open the file](output/Note_to_Walter_Davis_TP-0118_Rev_B_results.docx) · Word document, 38 KB

**Wrong expiration on irradiated CPDA-1 units, and why the three TP-0118 runs disagreed**

**To:** Walter Davis, Director of Quality and Regulatory Affairs **From:** Thuy Stewart, Senior QA Analyst  
**Copy:** Astrid Tucker **Date:** 22 JUN 2026

**The March run, the one with four fails, is the one where every HemaTrace result was right. The May run passed a result that was wrong:** an irradiated CPDA-1 unit due to expire on 12 JUN was given 17 JUN. On the records I have, the same setting was in production from 06 APR, and it is still there for leukoreduced (LR) CPDA-1 units.

##### Why the runs disagreed

Rev B let the tester pick any unit, day and account, and gave results such as "28 days out". It left out half the rule: an irradiated red cell keeps its current expiration if that comes first. So each run tested something different.

| **Rev B test**           | **Raul Hall, 13 NOV 2025**                                                              | **Linda Duncan, 07 MAR 2026**                                                                                 | **Kevin Fields, 20 MAY 2026**                                     |
|--------------------------|-----------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------|
| **1 Irradiate AS-1**     | Pass. Right for the test site, which runs on UTC. A lab here would get one day earlier. | Fail, but HemaTrace was right: the unit was already due to expire 31 MAR, before day 28 (04 APR).             | Pass. Right.                                                      |
| **2 Irradiate CPDA-1**   | Pass. Right: the unit's own date, 11 DEC, came first and was kept.                      | Pass. Right.                                                                                                  | **Pass, but wrong. 17 JUN; should be 12 JUN.**                    |
| **3, 4 Wash, thaw**      | Pass. Right.                                                                            | Fail, but HemaTrace was right: clocks went forward that night, so 24 hours ended one hour later by the clock. | Pass. Right.                                                      |
| **5 Irradiate platelet** | Pass. Right.                                                                            | Pass. Right.                                                                                                  | Pass. Right.                                                      |
| **6 Expired unit**       | Pass. Right.                                                                            | Fail, but HemaTrace was right: the unit was good until 23:59 that night.                                      | Pass. Right.                                                      |
| **Second-person check**  | Done.                                                                                   | Done.                                                                                                         | Skipped. Kevin's test account is exempt. In production no one is. |

**What you can rely on.** March: all six. May: all but test 2, and nothing about the second-person check. November: the arithmetic only, because of the UTC clock. All three used earlier builds, not 7.4.2. The audit note suggests closing March as a bad run; the evidence does not support that. I was the second sign-on in November, so someone else should check my reading of that run.

##### The fault

HemaTrace looks up each product in a rule table. One column says whether the new date may pass the current expiration. Version 31 (CR-2217, in effect 06 APR) changed it to allow that for irradiated CPDA-1 (A0210) and CPDA-1 LR (A0212). Version 32 (CR-2304, in effect 15 JUN) corrected A0210 only. Neither change note mentions it. Any such unit irradiated more than 7 days after collection gets a date that is too late, by up to 28 days. I have no production unit records, so I do not know whether any unit was affected.

##### What I need you to decide or do

1\. **Today: CPDA-1 LR in production.** I recommend no irradiation of A0212 until the table is corrected. If one is needed urgently, a second person should compare the new date with the old one. Larry Li can confirm the setting in minutes: production rule table 32, row 38, "Cap to current exp" = N.

2\. **This week: look-back.** Ask Sara Yoshida and Larry for every A0210 irradiated 06 APR to 14 JUN and every A0212 since 06 APR. Quarantine any in stock dated past their original expiration, and trace any issued. Open a deviation (SOP-QA-021). If one was distributed, it may be reportable to FDA under 21 CFR 606.171 within 45 days; counted from today, that is 06 AUG.

3\. **Corrected rule table.** Approve a change request for row 38. It should not wait for Rev C. Also ask how both changes passed review with nothing about the date limit in the note.

4\. **Old records.** Correct May test 2 to Fail, with a dated reason, and raise the defect (SOP-QA-025). Have March reviewed, and its four fails closed as errors in Rev B's expected results.

5\. **Rev C.** Sign by 06 JUL; the runs are 07 and 09 JUL. Both should fail on A0212 (cases 20 and 22). That confirms the fault and still gives the auditor two matching runs. Please do not tell Kevin or Linda beforehand.

## TP-0118\_RevC\_Component\_Modification\_and\_Expiration.docx

[Open the file](output/TP-0118_RevC_Component_Modification_and_Expiration.docx) · Word document, 233 KB

Test procedure

| **Document number**     | TP-0118                                                                                          |
|-------------------------|--------------------------------------------------------------------------------------------------|
| **Revision**            | C                                                                                                |
| **System and build**    | HemaTrace 7.4.2, environment VAL (crvalht01)                                                     |
| **Requirements tested** | RS-HT-07 Rev 6, section 4                                                                        |
| **Attachment 1**        | TP-0118_RevC_Test_Data_Workbook.xlsx. Controlled with this procedure; the two are used together. |
| **Author**              | Thuy Stewart, Senior QA Analyst                                                                  |
| **Replaces**            | TP-0118 Rev B, 14 AUG 2024                                                                       |
| **Effective date**      |                                                                                                  |

| **Approval**           | **Name and position**                                                 | **Signature** | **Date** |
|------------------------|-----------------------------------------------------------------------|---------------|----------|
| **Author**             | Thuy Stewart, Senior QA Analyst                                       |               |          |
| **Technical reviewer** | Sara Yoshida, Component Laboratory                                    |               |          |
| **Quality approver**   | Walter Davis, Director of Quality and Regulatory Affairs, or delegate |               |          |

**Contents**

**1. Purpose and scope 3**

**2. References 3**

**3. Roles 3**

**4. The screens you will use 4**

**5. Rules for the run 6**

**6. Evidence 7**

**7. Test items 8**

**8. Setup and restoration: environment administrator 9**

**9. Opening: executor 12**

**10. Test cases 14**

> TP-0118-07 Unit held at another facility 14
>
> TP-0118-08 Unit with status ISSUED 15
>
> TP-0118-09 QUARANTINE unit and a process that is not allowed 16
>
> TP-0118-10 Expired unit and a process that is not allowed 17
>
> TP-0118-11 Expired unit and a start time in the future 18
>
> TP-0118-12 Last minute of expiration, and the minute after 19
>
> TP-0118-13 Wash, 24 hours. Start time limit, future side 21
>
> TP-0118-14 Thaw, 24 hours. Start time limit, past side 23
>
> TP-0118-15 Irradiate the washed unit 26
>
> TP-0118-16 Last minute of rule version 31. Verifier without the VERIFY role 28
>
> TP-0118-17 First minute of rule version 32 30
>
> TP-0118-18 Irradiate AS-1 LR near its expiration 31
>
> TP-0118-19 Irradiate CPDA-1 near its expiration 33
>
> TP-0118-20 Irradiate CPDA-1 LR near its expiration 34
>
> TP-0118-21 Irradiate platelets 36
>
> TP-0118-22 Rule table 32, every row 37
>
> Restart checks, before case 23 38
>
> TP-0118-23 Thaw across the end of daylight saving time. Verifier is the user who saved 39
>
> TP-0118-24 Convert to Thawed Plasma 41
>
> TP-0118-25 Convert after the thawed unit has expired 42
>
> TP-0118-26 Audit entries 43
>
> TP-0118-27 Audit trail cannot be changed 44

**11. Closing: executor 45**

**12. Comparing the two runs 46**

**13. Traceability and coverage 47**

**14. Decisions and assumptions 48**

**15. Revision history 49**

#### 1. Purpose and scope

This procedure tests that HemaTrace gives a blood component the right product code, expiration and label when it is irradiated, washed, thawed or converted, that a second person must verify the label, and that each change is recorded.

In scope: RS-HT-07 Rev 6, section 4, every requirement. Section 13 shows which case covers each one and what is covered only in part.

Not in scope:

- Collection, testing, pooling, division, shipping and issue. They are outside RS-HT-07; pooling and division are in RS-HT-08.

- Production. Everything here is done in VAL. The production configuration is read (P8) but not changed. Results apply to build 7.4.2.

It takes one session, 08:00 to 12:00. The workbook, Schedule sheet, has the timetable and the names.

#### 2. References

| **Document**                                   | **Revision**          | **Used for**                                    |
|------------------------------------------------|-----------------------|-------------------------------------------------|
| RS-HT-07 Component Modification and Expiration | 6, 01 DEC 2025        | Requirements and messages                       |
| SOP-QA-014 Test Procedure Documentation        | 5, 08 SEP 2025        | Form of this procedure, planning allowances     |
| SOP-QA-021                                     | Current               | Deviations                                      |
| SOP-QA-025                                     | Current               | Defect reporting                                |
| HemaTrace 7.4 User Guide, chapter 9            | Issue 7.4-C, May 2026 | Screens, fields and buttons                     |
| HT rule tables v29 to v32, controlled export   | 18 JUN 2026           | Rule row numbers and product codes              |
| VAL unit list, GOLD-2026-06-12                 | 12 JUN 2026           | Test units                                      |
| VAL and PROD configuration exports             | 19 JUN 2026           | Accounts, settings, printer, rule tables loaded |
| IA-2026-017, Observation 3                     | 17 JUN 2026           | Reason for this revision                        |

#### 3. Roles

| **Role**                      | **Does**                                                                                                                                                           | **Account needed**                                                        |
|-------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------|
| **Executor**                  | Carries out sections 9, 10 and 11 and records every result. Has not seen or discussed the results of the other run.                                                | Own account. Facility 110. TECH only until case 22, then TECH and VERIFY. |
| **Second person**             | Verifies labels when a step says "Second person". Does not advise the executor. Is not the other executor and is not the author. The same person serves both runs. | Own account. Facility 110. VERIFY only.                                   |
| **Environment administrator** | Carries out section 8 and steps 4 and 5 of case 27, in order, and signs for each step.                                                                             | Own account. Facility 110. ADMIN and CONFIG.                              |

No one signs on with another person's account. Passwords in VAL go back to the gold copy of 12 JUN 2026 each night; if yours does not work, the environment administrator resets it at E7.

#### 4. The screens you will use

Read this section before the day. The pictures come from the User Guide and show sample data. Do not copy values from them.

###### 4.1 Two clocks

**Application time** is the clock HemaTrace uses, at the bottom right of every screen. In this test it is set to June and later to October 2026, and \[V\] follows it to show that. It runs at normal speed and does not stop while you type. **Wall-clock time** is the real time. Steps that say "when application time reads" mean the clock in HemaTrace. Your initials always carry wall-clock time.

###### 4.2 CM-100, Modify Component

Menu Components \> Modify. You type on the left, press Calculate, and read the right-hand panel.

(picture)

User Guide figure 9-1. Application time is at the bottom right.

| **Field or button**   | **What to know**                                                                                                                                                              |
|-----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **DIN**               | The unit number. Type 13 characters, then the check character from the workbook. The check character can be a letter, a digit or \*. O is a letter and 0 is a digit.          |
| **Product code**      | The code the unit has now. It changes after each modification.                                                                                                                |
| **Start date / time** | Fills by itself when the DIN is accepted. Always type over it with the value in the step, in the form DD MMM YYYY HH:MM.                                                      |
| **Comment**           | Leave empty.                                                                                                                                                                  |
| **Calculate**         | Shows the answer. Nothing is saved. You may press it again.                                                                                                                   |
| **Save**              | Cannot be undone. Check the four entries against the step before you press it. If the entry is refused, a number and text appear beside Message and the unit does not change. |

###### 4.3 CM-120, Label and Verify

Opens by itself when a Save is accepted.

(picture)

User Guide figure 9-2. The executor stays signed on. The second person signs on in the two fields on this screen, not at the workstation.

**Expiration data** is the content of the expiration bar code. &\>0261942359 reads: &\>0, year 26, day 194 of the year, time 23:59.

###### 4.4 Other screens

| **Screen** | **Menu**               | **Used for**                                                                                               |
|------------|------------------------|------------------------------------------------------------------------------------------------------------|
| **SG-001** | First screen           | Sign on. Choose facility 110 Cedar Rapids Component Lab. Do not choose 990 Validation Lab: it runs on UTC. |
| **AB-010** | Help \> About          | Build, snapshot, rule tables and validation clock                                                          |
| **IN-050** | Inquiry \> Unit        | Look at one unit. Changes nothing.                                                                         |
| **RT-300** | Admin \> Rule Tables   | List and export a rule table                                                                               |
| **AU-200** | Reports \> Audit Trail | List and export audit entries                                                                              |

#### 5. Rules for the run

###### 5.1 Pass and fail

| **Level**     | **Pass**                                                        | **Fail**                      | **Not run or incomplete**                               |
|---------------|-----------------------------------------------------------------|-------------------------------|---------------------------------------------------------|
| **Step**      | Every value, text or status in Expected result is seen exactly. | Any one of them is different. | NOT RUN: the step was not carried out. Give the reason. |
| **Case**      | Every step passes.                                              | Any step fails.               | NOT RUN: a step was not carried out and none failed.    |
| **Procedure** | P1 to P15, Q1 to Q3 and every case pass.                        | Any case fails.               | INCOMPLETE: a case was not run and none failed.         |

###### 5.2 Recording

- Write the result when you see it, then pass or fail, then your initials with date and time. Where the second person or the administrator carries out the step, that person initials it.

- Under Actual result write what you see. Where it is the same as a long expected value, "same" is enough; for a message number, an expiration or a status, write the value.

- Do not erase. Draw one line through a wrong entry, so it can still be read, and add initials, date and reason.

###### 5.3 When a result is not as expected

1\. Write down exactly what you see. Save a screen shot under the step's file name with \_X added, for example TP0118_18_06_R1_X. Mark the step Fail.

2\. **Do not try again and do not use another unit.** A repeat that passes does not cancel the first result.

3\. **The expiration is wrong but Save is accepted:** finish the case, including label and verification, and record what you see at each step.

4\. **Save is accepted where it should be refused:** CM-120 opens. Do not print. Take the screen shot, mark the remaining steps NOT RUN, and go to the next case.

5\. **Save is refused where it should be accepted:** take the screen shot, mark the remaining steps NOT RUN, and go to the next case.

6\. A case that depends on one that did not finish is NOT RUN. Cases 15, 24 and 25 say what they depend on.

7\. Report each fail under SOP-QA-025 the same day, to the software quality manager only. The other executor must not hear of it before both runs are complete.

**You typed something wrong and saved it.** It cannot be undone. Write the mistake in the remarks, use the spare unit for that case once, with the expected values on the Units sheet, and add one to the audit count in case 26. If there is no spare, the case is NOT RUN. This is the only use of a spare.

###### 5.4 Steps with a set minute

Cases 12, 13 and 14 say when to press Save. Any second within the minute is right. Type everything first, then wait with the pointer on Save.

- **Cases 13 and 14** have four slots, A to D, ten minutes apart. Use A. If its minute passes before you press Save, do not press. Type the start time for the next slot, press Calculate, and wait for that slot. If you miss only the second Save, use the next slot for the second Save and do not repeat the first. Expected values for every slot are in the steps and on the Cases sheet.

- **Case 12** has one chance. If 23:59 passes before you press Save in step 8, do not press. Mark steps 8 and 9, and the first unit's inquiry (steps 19 and 20), NOT RUN and go on from step 10. If you press Save in step 15 later than 00:00:59, HT-2417 is still the expected result; write the time and "first minute missed" in the remarks.

###### 5.5 Interruptions

- HemaTrace signs you off after 30 minutes without activity. Sign on again at facility 110 and go on.

- If you are cut off before pressing Save, start the case again: nothing was saved. If you are cut off after pressing Save, look at the unit on IN-050 first. If the new product code is there, go on from the label steps. Never save the same entry twice.

- If the system or the printer stops for more than 10 minutes, tell the environment administrator and write the times. Go on if the limits in 5.6 can still be met.

- If the database is refreshed, or someone else uses VAL during the run, stop. The run is INCOMPLETE. A new run starts from section 8 on another day.

###### 5.6 Time limits

| **Limit**                                          | **What to do**                                                                                                                                                                                           |
|----------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **08:19 wall clock**                               | Latest start for case 07. If the P checks are not complete by then, do not start. Tell the software quality manager.                                                                                     |
| **23:52 application time, 14 JUN (planned 08:42)** | Go to case 12, whatever case you are in. If Save has not been pressed, press Cancel. Do the cases left over straight after case 12; their expected results do not change. Note the order in the remarks. |
| **10:34 wall clock**                               | Latest request for E13. Finish the case you are in, mark the other cases up to 21 NOT RUN, do steps 1 to 4 of case 22, and go on.                                                                        |
| **11:30 wall clock**                               | Stop testing and start the closing checks. Mark what is left NOT RUN.                                                                                                                                    |
| **12:00 wall clock**                               | VAL goes back to the ELR project. No extension.                                                                                                                                                          |

#### 6. Evidence

Files are named TPnnnn_case_step_run: TP0118_16_07_R1 is case 16, step 7, first run. R1 is the first run and R2 the second. The steps show the R1 name. Checks outside the cases use 00 for the case number. Screen shots must include the status bar.

For each case keep: the screen shots or exports named in its steps, and the paper label if one is printed. Mark the label with case and run and put it on the evidence sheet. The case 26 exports are evidence for every case.

#### 7. Test items

Every unit is in GOLD-2026-06-12 and none is reserved for ELR. Starting states are as after the nightly refresh. The Calculation panel or IN-050 confirms the state in the case itself. Use no other unit. Spares are on the Units sheet of the workbook.

| **Case** | **DIN**       | **Check** | **Code** | **Product**               | **Facility** | **Current expiration** | **Starting status** |
|----------|---------------|-----------|----------|---------------------------|--------------|------------------------|---------------------|
| 07       | W884226105018 | 8         | A0110    | RED BLOOD CELLS AS-1      | 120          | 16 JUL 2026 23:59      | AVAILABLE           |
| 08       | W884226105778 | 2         | A0110    | RED BLOOD CELLS AS-1      | 110          | 08 JUL 2026 23:59      | ISSUED              |
| 09       | W884226105111 | E         | A0110    | RED BLOOD CELLS AS-1      | 110          | 12 JUL 2026 23:59      | QUARANTINE          |
| 10, 11   | W884226104347 | R         | A0310    | PLATELETS APHERESIS       | 110          | 13 JUN 2026 23:59      | AVAILABLE           |
| 12       | W884226105205 | 2         | A0110    | RED BLOOD CELLS AS-1      | 110          | 14 JUN 2026 23:59      | AVAILABLE           |
| 12       | W884226104368 | H         | A0312    | PLATELETS APHERESIS LR    | 110          | 14 JUN 2026 23:59      | AVAILABLE           |
| 13, 15   | W884226104694 | Q         | A0130    | RED BLOOD CELLS AS-5      | 110          | 16 JUL 2026 23:59      | AVAILABLE           |
| 14, 25   | W884226104980 | E         | A0420    | PLASMA FROZEN \<24H       | 110          | 06 MAY 2027 23:59      | AVAILABLE           |
| 16       | W884226104243 | 6         | A0110    | RED BLOOD CELLS AS-1      | 110          | 15 JUL 2026 23:59      | AVAILABLE           |
| 17       | W884226104856 | M         | A0122    | RED BLOOD CELLS AS-3 LR   | 110          | 18 JUL 2026 23:59      | AVAILABLE           |
| 18       | W884226104696 | M         | A0112    | RED BLOOD CELLS AS-1 LR   | 110          | 07 JUL 2026 23:59      | AVAILABLE           |
| 19       | W884226105708 | U         | A0210    | RED BLOOD CELLS CPDA-1    | 110          | 25 JUN 2026 23:59      | AVAILABLE           |
| 20       | W884226105717 | S         | A0212    | RED BLOOD CELLS CPDA-1 LR | 110          | 01 JUL 2026 23:59      | AVAILABLE           |
| 21       | W884226105547 | W         | A0310    | PLATELETS APHERESIS       | 110          | 16 JUN 2026 23:59      | AVAILABLE           |
| 23, 24   | W884226105279 | 3         | A0410    | FRESH FROZEN PLASMA       | 110          | 22 APR 2027 23:59      | AVAILABLE           |

Also used: rule table files already in the gold copy, versions 29 to 31, and \\crvalfs01\ruletables\RT-032.xml, version 32.

#### 8. Setup and restoration: environment administrator

Order matters. The clock goes only forward, and any sign-on, import, account change or saved unit counts as the latest entry. So the clock is set before anyone signs on, and the import and account change come after it. Do the steps in this order and sign for each.

###### 8.1 The working day before

| **Step** | **When**                                                                | **Action**                                                                              | **Input** | **Expected result**                                                        | **Actual result** | **Pass / fail** | **Initials, date, time** |
|----------|-------------------------------------------------------------------------|-----------------------------------------------------------------------------------------|-----------|----------------------------------------------------------------------------|-------------------|-----------------|--------------------------|
| E1       | Working day before, after the ELR project has finished and before 02:00 | Stop the ELR interface service (user svc_elr) on crvalht01. Leave it stopped until E16. | svc_elr   | Service stopped. Nothing signs on to HemaTrace between the refresh and E3. |                   |                 |                          |

###### 8.2 Run day, before 08:00

[TABLE]

###### 8.3 Late start: only if the clock is refused at E3

A refusal means something signed on or saved after the refresh. This path starts the executor at 08:15 and leaves 4 minutes in reserve instead of 19. The limits in 5.6 do not change.

| **Step** | **When** | **Action**                                | **Input**                 | **Expected result**                          | **Actual result** | **Pass / fail** | **Initials, date, time** |
|----------|----------|-------------------------------------------|---------------------------|----------------------------------------------|-------------------|-----------------|--------------------------|
| L1       | 07:06    | Start a refresh by hand. No one signs on. | GOLD-2026-06-12           | Refresh complete by 07:56.                   |                   |                 |                          |
| L2       | 07:56    | Set the validation clock.                 | 14 JUN 2026 22:58 Central | Setting accepted. Sign-on possible by 08:11. |                   |                 |                          |
| L3       | 08:11    | Do E6 to E12. Do not do E4 or E5.         | As E6 to E12              | As E6 to E12. Executor starts at 08:15.      |                   |                 |                          |

###### 8.4 During the run

| **Step** | **When**                                                 | **Action**                                                                                | **Input**                 | **Expected result**                                   | **Actual result** | **Pass / fail** | **Initials, date, time** |
|----------|----------------------------------------------------------|-------------------------------------------------------------------------------------------|---------------------------|-------------------------------------------------------|-------------------|-----------------|--------------------------|
| E13      | When the executor asks. Planned 10:24, never after 10:34 | Set the validation clock.                                                                 | 31 OCT 2026 10:00 Central | Setting accepted. Sign-on possible 15 minutes later.  |                   |                 |                          |
| E14      | As soon as the system is up                              | Sign on with your own account. Change the executor's roles. Tell the executor to sign on. | Roles TECH and VERIFY     | The account shows TECH and VERIFY, and no other role. |                   |                 |                          |

###### 8.5 At the end

| **Step** | **When**                                        | **Action**                                                                                 | **Input** | **Expected result**                                                                                                                                                     | **Actual result** | **Pass / fail** | **Initials, date, time** |
|----------|-------------------------------------------------|--------------------------------------------------------------------------------------------|-----------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------|-----------------|--------------------------|
| E15      | When the executor has signed off. Planned 11:35 | Sign off. Switch the validation clock off.                                                 | Clock off | Application time shows today's date. The database now holds entries dated 31 OCT 2026; if HemaTrace will not accept the change, leave the clock on and write that down. |                   |                 |                          |
| E16      | After E15                                       | Start the ELR interface service.                                                           | svc_elr   | Service running.                                                                                                                                                        |                   |                 |                          |
| E17      | By 12:00                                        | Give the ELR project the list in section 8.6 and tell them whether the clock is off or on. | None      | ELR project has the list.                                                                                                                                               |                   |                 |                          |

###### 8.6 What is left behind

The refresh at 02:00 the next morning removes everything in this list. Until then VAL holds:

- Ten units modified: cases 12 to 21, 23 and 24. W884226105205 is left at PENDING VERIFY, the others AVAILABLE under their new codes.

- Rule table version 32, loaded and in effect.

- The executor's account with TECH and VERIFY only.

- Audit entries dated 14 and 15 JUN 2026 and 31 OCT 2026.

- The validation clock off. If E15 could not be done, it is on and reads 31 OCT 2026.

The site settings file, which the refresh does not restore, is not changed by this procedure. Nor is the build.

#### 9. Opening: executor

###### 9.1 Run details

| Record number                   |     | Run number (R1 or R2)                |     |
|---------------------------------|-----|--------------------------------------|-----|
| Run date                        |     | Start / stop, wall clock             |     |
| Executor, name                  |     | Executor, signature                  |     |
| Second person, name             |     | Second person, signature             |     |
| Environment administrator, name |     | Environment administrator, signature |     |
| Normal or late start (8.3)      |     | Extra presses of Save (section 5)    |     |

###### 9.2 Prerequisite checks

All must pass before case 07. If one does not, stop and tell the environment administrator. Do not correct it yourself.

[TABLE]

#### 10. Test cases

Do the cases in number order. Case numbers start at 07 so that the six Rev B tests keep their numbers. Expected results come from the requirement; the workbook, Calculations sheet, shows the working.

##### TP-0118-07 Unit held at another facility

| **Requirement**              | MOD-010                                                                                                    |
|------------------------------|------------------------------------------------------------------------------------------------------------|
| **Purpose**                  | A unit at a different facility from the one signed on to is refused.                                       |
| **Unit or item**             | W884226105018 8 (A0110, RED BLOOD CELLS AS-1, facility 120, expires 16 JUL 2026 23:59, AVAILABLE)          |
| **Why these values**         | The unit is AVAILABLE, in date and has an active rule, so its facility (120) is the only reason to refuse. |
| **Basis of expected result** | RS-HT-07 MOD-010 and section 6.                                                                            |
| **Planned time**             | 4 minutes                                                                                                  |

[TABLE]

##### TP-0118-08 Unit with status ISSUED

| **Requirement**              | MOD-010                                                                                         |
|------------------------------|-------------------------------------------------------------------------------------------------|
| **Purpose**                  | A unit at the right facility that is not AVAILABLE is refused.                                  |
| **Unit or item**             | W884226105778 2 (A0110, RED BLOOD CELLS AS-1, facility 110, expires 08 JUL 2026 23:59, ISSUED)  |
| **Why these values**         | The unit is at 110, in date and has an active rule, so its status is the only reason to refuse. |
| **Basis of expected result** | RS-HT-07 MOD-010 and section 6.                                                                 |
| **Planned time**             | 4 minutes                                                                                       |

[TABLE]

##### TP-0118-09 QUARANTINE unit and a process that is not allowed

| **Requirement**              | MOD-010, order of checks                                                                                                               |
|------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| **Purpose**                  | The unit check is made before the rule check.                                                                                          |
| **Unit or item**             | W884226105111 E (A0110, RED BLOOD CELLS AS-1, facility 110, expires 12 JUL 2026 23:59, QUARANTINE)                                     |
| **Why these values**         | Two reasons to refuse at once: the status, and THAW on a red cell, which has no rule table row. The first check in the order must win. |
| **Basis of expected result** | RS-HT-07 order of checks: MOD-010 before MOD-011.                                                                                      |
| **Planned time**             | 4 minutes                                                                                                                              |

[TABLE]

##### TP-0118-10 Expired unit and a process that is not allowed

| **Requirement**              | MOD-011, order of checks                                                                          |
|------------------------------|---------------------------------------------------------------------------------------------------|
| **Purpose**                  | A process with no rule row is refused, and that check is made before the expiration check.        |
| **Unit or item**             | W884226104347 R (A0310, PLATELETS APHERESIS, facility 110, expires 13 JUN 2026 23:59, AVAILABLE)  |
| **Why these values**         | Two reasons to refuse at once: WASH on platelets has no row, and the unit expired on 13 JUN 2026. |
| **Basis of expected result** | RS-HT-07 MOD-011. Order of checks: MOD-011 before MOD-030.                                        |
| **Planned time**             | 4 minutes                                                                                         |

[TABLE]

##### TP-0118-11 Expired unit and a start time in the future

| **Requirement**              | MOD-030, order of checks                                                                                     |
|------------------------------|--------------------------------------------------------------------------------------------------------------|
| **Purpose**                  | An expired unit is refused, and that check is made before the start time checks.                             |
| **Unit or item**             | W884226104347 R (A0310, PLATELETS APHERESIS, facility 110, expires 13 JUN 2026 23:59, AVAILABLE)             |
| **Why these values**         | Two reasons to refuse at once: the unit expired on 13 JUN 2026, and the start time is about six hours ahead. |
| **Basis of expected result** | RS-HT-07 MOD-030. Order of checks: MOD-030 before MOD-031.                                                   |
| **Depends on**               | Uses the unit from case 10, which that case leaves unchanged.                                                |
| **Planned time**             | 4 minutes                                                                                                    |

[TABLE]

##### TP-0118-12 Last minute of expiration, and the minute after

| **Requirement**              | MOD-030, MOD-022, MOD-050                                                                                                                                                                                                                                                       |
|------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Purpose**                  | A unit can be modified through the whole minute shown as its expiration and not one minute later. Washing does not extend an expiration that is less than 24 hours away.                                                                                                        |
| **Unit or item**             | W884226105205 2 (A0110, RED BLOOD CELLS AS-1, facility 110, expires 14 JUN 2026 23:59, AVAILABLE); W884226104368 H (A0312, PLATELETS APHERESIS LR, facility 110, expires 14 JUN 2026 23:59, AVAILABLE)                                                                          |
| **Why these values**         | Both units expire at 23:59. 23:59 is the last minute that must be accepted and 00:00 the first that must be refused. The wash would give 15 JUN 2026 23:30, later than the current expiration, so the current expiration must stand.                                            |
| **Basis of expected result** | 14 JUN 2026 23:30 + 1,440 min = 15 JUN 2026 23:30. Current 14 JUN 2026 23:59 is earlier, so it is kept. 23:59 is inside the last minute; 00:00 is outside it.                                                                                                                   |
| **Note**                     | Open this case when application time reads 23:52, whatever case you are in. Sections 5.4 and 5.6 say what to do with cases left over or a missed minute. The washed unit is left at PENDING VERIFY on purpose: no label is printed, and step 19 shows it has not been released. |
| **Planned time**             | 12 (8 + 4) minutes                                                                                                                                                                                                                                                              |

[TABLE]

##### TP-0118-13 Wash, 24 hours. Start time limit, future side

| **Requirement**              | MOD-022, MOD-031, MOD-040, MOD-041                                                                                                                    |
|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Purpose**                  | Washed red cells expire 1,440 minutes after the start time. A start time one minute ahead is refused; a start time in the current minute is accepted. |
| **Unit or item**             | W884226104694 Q (A0130, RED BLOOD CELLS AS-5, facility 110, expires 16 JUL 2026 23:59, AVAILABLE)                                                     |
| **Why these values**         | One minute ahead and zero minutes ahead are the two values either side of the limit. The unit expires 16 JUL 2026, so the 24 hours decide the answer. |
| **Basis of expected result** | 15 JUN 2026 00:12 + 1,440 min = 16 JUN 2026 00:12 (slot A). No clock change falls between. 16 JUN is day 167: &\>0261670012.                          |
| **Note**                     | Use slot A. If its minute passes before you are ready, do not press Save; use the next slot (section 5.4). Write the slot you used here: \_\_\_\_\_\_ |
| **Planned time**             | 12 (8 + 4) minutes                                                                                                                                    |

[TABLE]

##### TP-0118-14 Thaw, 24 hours. Start time limit, past side

| **Requirement**              | MOD-023, MOD-031, MOD-040, MOD-041                                                                                                                                                                                      |
|------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Purpose**                  | Thawed plasma expires 1,440 minutes after the start time. A start time 12 h 01 min back is refused; 12 h 00 min back is accepted.                                                                                       |
| **Unit or item**             | W884226104980 E (A0420, PLASMA FROZEN \<24H, facility 110, expires 06 MAY 2027 23:59, AVAILABLE)                                                                                                                        |
| **Why these values**         | 12 h 01 min and 12 h 00 min are the two values either side of the limit. The thaw itself replaces a frozen expiration in 2027.                                                                                          |
| **Basis of expected result** | 14 JUN 2026 12:27 + 1,440 min = 15 JUN 2026 12:27 (slot A). 00:24 less 12:23 the day before is 12 h 01 min; 00:27 less 12:27 is 12 h 00 min. The start date is before 15 JUN, so version 31, row 46. 15 JUN is day 166. |
| **Note**                     | Use slot A. If its minute passes before you are ready, do not press Save; use the next slot (section 5.4). Write the slot you used here: \_\_\_\_\_\_                                                                   |
| **Planned time**             | 12 (8 + 4) minutes                                                                                                                                                                                                      |

[TABLE]

##### TP-0118-15 Irradiate the washed unit


… (the rest is in the original file)

## TP-0118\_RevC\_Test\_Data\_Workbook.xlsx

[Open the file](output/TP-0118_RevC_Test_Data_Workbook.xlsx) · Excel workbook, 50 KB

**Sheet: Read first**

| TP-0118 Rev C, Attachment 1: Test data workbook |   |
|---|---|
| Component Modification and Expiration. HemaTrace 7.4.2, VAL. Author: Thuy Stewart, Senior QA Analyst. Controlled with TP-0118 Rev C and approved by the signatures on its front page. |   |
| Sheet | Use it for |
| Schedule | Who does what and when on the two mornings, the planned minutes, the time limits and the total. |
| Units | Every unit, its starting state, and the spares. |
| Cases | What to type for each press of Save, when to press it, and the expected result. The steps are in the procedure. |
| Calculations | How each expected expiration and bar code was worked out. Live formulas. |
| RT-032 check | Case 22. Expected rule rows, and a place to paste the export. |
| Audit entries | Case 26. The 21 audit entries expected from a run. |
| Trace | Which case covers each requirement, and what is covered only in part. |
| Conventions |   |
| Times | Facility local time, 24-hour clock, DD MMM YYYY HH:MM. "Application time" is the clock on the HemaTrace status bar. "Wall clock" is real Central time. |
| DIN and check character | Type the 13 characters, then the check character. O is a letter; 0 is a digit. |
| Slots | Cases 13 and 14 have four slots, ten minutes apart. Use slot A. Use the next one only if its minute passes before you press Save (procedure section 5.4). Case 15 and case 25 follow the slot used. |
| Expected results | Come from RS-HT-07 Rev 6. They are not copied from the rule table or from an earlier run. |
| Your entries | Results are written in the procedure. The only cells to fill in here are the shaded ones on the RT-032 check sheet, in a copy. |
| Run numbers | R1 is the first run, R2 the second. File names show R1. |
| Sources | RS-HT-07 Rev 6; SOP-QA-014 Rev 5; VAL\_GOLD-2026-06-12\_units.csv; HT\_rule\_tables\_v29-v32.xlsx; VAL and PROD configuration exports of 19 JUN 2026; HemaTrace 7.4 User Guide chapter 9; environment administrator's email of 19 JUN 2026. |

**Sheet: Schedule**

| Schedule for the morning |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| The same timetable serves both runs. Minutes are the SOP-QA-014 section 7 allowances and the administrator's quoted times. |   |   |   |   |   |   |
| Role |   |   | Run 1 (R1) | Run 2 (R2) | Account in VAL |   |
| Date |   |   | Tuesday 07 JUL 2026 | Thursday 09 JUL 2026 | VAL booked 08:00 to 12:00 |   |
| Executor |   |   | Kevin Fields | Linda Duncan | kfields / lduncan |   |
| Second person |   |   | Sara Yoshida | Sara Yoshida | syoshida. Availability to be confirmed |   |
| Environment administrator |   |   | Larry Li | Larry Li | lli |   |
| Before 08:00: environment administrator |   |   |   |   |   |   |
| Start | End | Minutes | Application time | Activity | Who | Basis |
| Day before | n/a | n/a | Real date | E1  Stop the ELR interface service, after the ELR project finishes and before 02:00 | Environment administrator | Keeps the clock free to go to June |
| 02:00 | 02:50 | 50 | Real date | Nightly refresh to GOLD-2026-06-12. Automatic | None | Administrator's email |
| 07:00 | 07:05 | 5 | Not signed on | E2  Check the refresh. Do not sign on | Environment administrator | Plan |
| 07:05 | 07:20 | 15 | Set to 14 JUN 22:15 | E3  Set the clock | Environment administrator | Administrator's email |
| 07:20 | 07:30 | 10 | 14 JUN 22:35 at 07:25 | E4  Sign on and read the clock | Environment administrator | Plan |
| 07:30 | 07:45 | 15 | 14 JUN 22:40 to 22:55 | E5  Set the clock again, only if it is short | Environment administrator | Administrator's email |
| 07:45 | 08:00 | 15 | 14 JUN 22:55 to 23:10 | E6 to E12  Import RT-032, change the executor's account, checks, exports, hand over | Environment administrator | A couple of minutes each, plus exports |
| Session: 08:00 to 12:00 |   |   |   |   |   |   |
| Start | End | Minutes | Application time, about | Activity | Who | Allowance |
| 08:00 | 08:15 | 15 | 14 JUN 23:10 | Opening checks and sign-on (P1 to P15) | Executor | Opening checks |
| 08:15 | 08:19 | 4 | 14 JUN 23:25 | Case 07  Unit at another facility | Executor | Refused |
| 08:19 | 08:23 | 4 | 14 JUN 23:29 | Case 08  Unit with status ISSUED | Executor | Refused |
| 08:23 | 08:27 | 4 | 14 JUN 23:33 | Case 09  QUARANTINE unit and a process that is not allowed | Executor | Refused |
| 08:27 | 08:31 | 4 | 14 JUN 23:37 | Case 10  Expired unit and a process that is not allowed | Executor | Refused |
| 08:31 | 08:35 | 4 | 14 JUN 23:41 | Case 11  Expired unit and a start time in the future | Executor | Refused |
| 08:35 | 08:44 | 9 | 14 JUN 23:45 | Reserve. Go to case 12 when application time reaches 23:52 | Executor | Reserve |
| 08:44 | 08:56 | 12 | 14 JUN 23:54 | Case 12  Last minute of expiration and the minute after. Saves at application time 23:59 and 00:00 | Executor | Posted 8 + refused 4 |
| 08:56 | 09:08 | 12 | 15 JUN 00:06 | Case 13  Wash, 24 hours. Start time one minute ahead, then at application time | Executor, second person | Posted 8 + refused 4 |
| 09:08 | 09:20 | 12 | 15 JUN 00:18 | Case 14  Thaw. Start time 12 h 01 min back, then 12 h 00 min back | Executor, second person | Posted 8 + refused 4 |
| 09:20 | 09:28 | 8 | 15 JUN 00:30 | Case 15  Irradiate the washed unit | Executor, second person | Posted |
| 09:28 | 09:40 | 12 | 15 JUN 00:38 | Case 16  Last minute of rule version 31. HT-2430 | Executor, second person | Posted 8 + refused 4 |
| 09:40 | 09:48 | 8 | 15 JUN 00:50 | Case 17  First minute of rule version 32 | Executor, second person | Posted |
| 09:48 | 09:56 | 8 | 15 JUN 00:58 | Case 18  Irradiate AS-1 LR near its expiration | Executor, second person | Posted |
| 09:56 | 10:04 | 8 | 15 JUN 01:06 | Case 19  Irradiate CPDA-1 near its expiration | Executor, second person | Posted |
| 10:04 | 10:12 | 8 | 15 JUN 01:14 | Case 20  Irradiate CPDA-1 LR near its expiration | Executor, second person | Posted |
| 10:12 | 10:20 | 8 | 15 JUN 01:22 | Case 21  Irradiate platelets | Executor, second person | Posted |
| 10:20 | 10:24 | 4 | 15 JUN 01:30 | Case 22  Rule table 32: list and export, then sign off | Executor | Report check |
| 10:24 | 10:39 | 15 | 31 OCT 10:00 | E13  Clock moved to 31 OCT 2026 10:00. Executor finishes case 22 at the desk | Environment administrator | Administrator action |
| 10:39 | 10:44 | 5 | 31 OCT 10:15 | E14 and restart checks Q1 to Q3: account change, sign-on | Environment administrator, executor | Administrator action |
| 10:44 | 10:56 | 12 | 31 OCT 10:20 | Case 23  Thaw across the end of daylight saving time. HT-2431 | Executor, second person | Posted 8 + refused 4 |
| 10:56 | 11:04 | 8 | 31 OCT 10:32 | Case 24  Convert to Thawed Plasma | Executor, second person | Posted |
| 11:04 | 11:08 | 4 | 31 OCT 10:40 | Case 25  Convert after the thawed unit has expired | Executor | Refused |
| 11:08 | 11:16 | 8 | 31 OCT 10:44 | Case 26  Audit entries | Executor | Report check x 2 |
| 11:16 | 11:20 | 4 | 31 OCT 10:52 | Case 27  Audit trail cannot be changed | Executor, environment administrator | Report check |
| 11:20 | 11:35 | 15 | 31 OCT 10:56 | Closing checks and sign-off (C1 to C5) | Executor | Closing checks |
| 11:35 | 11:50 | 15 | Real date if the clock is off | E15 to E17  Clock off, ELR interface service back on, hand over to ELR | Environment administrator | Administrator action |
| 11:50 | 12:00 | 10 | Real date if the clock is off | Reserve. VAL goes to the ELR project at 12:00 | None | Reserve |
| Total against the session |   |   |   |   |   |   |
| Allowance |   |   | Number x minutes | How it is made up | Minutes |   |
| Opening checks and sign-on |   |   | 1 x 15 | P1 to P15 | 15 |   |
| Posted transactions |   |   | 12 x 8 | Cases 12 to 21, 23, 24 | 96 |   |
| Refused transactions |   |   | 9 x 4 | Cases 07 to 11, 12, 13, 14, 25 | 36 |   |
| Refused verifications, planned as refused transactions |   |   | 2 x 4 | Cases 16 and 23 | 8 |   |
| Inquiry or report checks |   |   | 4 x 4 | Case 22, case 26 (two), case 27 | 16 |   |
| Administrator: clock to 31 OCT |   |   | 1 x 15 | E13 | 15 |   |
| Administrator: account change, with sign-on and restart checks |   |   | 1 x 5 | E14, Q1 to Q3 | 5 |   |
| Closing checks, audit export and sign-off |   |   | 1 x 15 | C1 to C5 | 15 |   |
| Administrator: clock off and hand over |   |   | 1 x 15 | E15 to E17 | 15 |   |
| Planned |   |   |   | Must equal the timetable without reserve | 221 | Agrees with timetable |
| Session |   |   |   | 08:00 to 12:00 | 240 |   |
| Reserve |   |   |   | 9 minutes before case 12, 10 minutes at the end | 19 |   |

… (7 more rows in the original file)

**Sheet: Units**

| Units |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All units are in GOLD-2026-06-12 and none is reserved for ELR. Starting state is the state after the 02:00 refresh. Use a spare only after a wrong entry has been saved by mistake (procedure section 5.3). |   |   |   |   |   |   |   |   |   |   |
| Case | DIN | Check | Code | Product | Facility | Collected | Current expiration | Status | Shelf | What it is for |
| 07 | W884226105018 | 8 | A0110 | RED BLOOD CELLS AS-1 | 120 | 04 JUN 2026 09:05 | 16 JUL 2026 23:59 | AVAILABLE | REF-09 | Right status, other facility |
| 08 | W884226105778 | 2 | A0110 | RED BLOOD CELLS AS-1 | 110 | 27 MAY 2026 09:22 | 08 JUL 2026 23:59 | ISSUED | REF-07 | Right facility, status ISSUED |
| 09 | W884226105111 | E | A0110 | RED BLOOD CELLS AS-1 | 110 | 31 MAY 2026 09:49 | 12 JUL 2026 23:59 | QUARANTINE | REF-06 | QUARANTINE, with a process that is not allowed |
| 10, 11 | W884226104347 | R | A0310 | PLATELETS APHERESIS | 110 | 08 JUN 2026 13:21 | 13 JUN 2026 23:59 | AVAILABLE | PLT-04 | Expired 13 JUN. Refused twice, so it does not change |
| 12 | W884226105205 | 2 | A0110 | RED BLOOD CELLS AS-1 | 110 | 03 MAY 2026 07:53 | 14 JUN 2026 23:59 | AVAILABLE | REF-05 | Expires at the midnight of case 12 |
| 12 | W884226104368 | H | A0312 | PLATELETS APHERESIS LR | 110 | 09 JUN 2026 10:35 | 14 JUN 2026 23:59 | AVAILABLE | PLT-02 | Expires at the midnight of case 12 |
| 13, 15 | W884226104694 | Q | A0130 | RED BLOOD CELLS AS-5 | 110 | 04 JUN 2026 15:49 | 16 JUL 2026 23:59 | AVAILABLE | REF-06 | Washed, then irradiated |
| 14, 25 | W884226104980 | E | A0420 | PLASMA FROZEN &lt;24H | 110 | 06 MAY 2026 07:23 | 06 MAY 2027 23:59 | AVAILABLE | FZR-08 | Thawed, then too old to convert |
| 16 | W884226104243 | 6 | A0110 | RED BLOOD CELLS AS-1 | 110 | 03 JUN 2026 08:06 | 15 JUL 2026 23:59 | AVAILABLE | REF-01 | Day 28 is before its expiration: version 31 side |
| 17 | W884226104856 | M | A0122 | RED BLOOD CELLS AS-3 LR | 110 | 06 JUN 2026 10:37 | 18 JUL 2026 23:59 | AVAILABLE | REF-01 | Day 28 is before its expiration: version 32 side |
| 18 | W884226104696 | M | A0112 | RED BLOOD CELLS AS-1 LR | 110 | 26 MAY 2026 08:32 | 07 JUL 2026 23:59 | AVAILABLE | REF-04 | Expires before day 28 |
| 19 | W884226105708 | U | A0210 | RED BLOOD CELLS CPDA-1 | 110 | 21 MAY 2026 12:00 | 25 JUN 2026 23:59 | AVAILABLE | REF-06 | Expires before day 28 |
| 20 | W884226105717 | S | A0212 | RED BLOOD CELLS CPDA-1 LR | 110 | 27 MAY 2026 10:18 | 01 JUL 2026 23:59 | AVAILABLE | REF-06 | Expires before day 28 |
| 21 | W884226105547 | W | A0310 | PLATELETS APHERESIS | 110 | 11 JUN 2026 10:34 | 16 JUN 2026 23:59 | AVAILABLE | PLT-02 | Platelets with one day left |
| 23, 24 | W884226105279 | 3 | A0410 | FRESH FROZEN PLASMA | 110 | 22 APR 2026 13:01 | 22 APR 2027 23:59 | AVAILABLE | FZR-08 | Thawed across the clock change, then converted |
| Spares |   |   |   |   |   |   |   |   |   |   |
| Case | DIN | Check | Code | Product | Facility | Collected | Current expiration | Status | Shelf | Expected values with the spare |
| 07 | W884226104878 | A | A0110 | RED BLOOD CELLS AS-1 | 120 | 02 JUN 2026 09:07 | 14 JUL 2026 23:59 | AVAILABLE | REF-01 | Same expected results as the first unit, except the current expiration shown for the unit itself. |
| 08 | W884226105596 | E | A0110 | RED BLOOD CELLS AS-1 | 110 | 01 JUN 2026 10:53 | 13 JUL 2026 23:59 | ISSUED | REF-06 | Same expected results as the first unit, except the current expiration shown for the unit itself. |
| 09 | W884226105242 | T | A0110 | RED BLOOD CELLS AS-1 | 110 | 04 JUN 2026 13:05 | 16 JUL 2026 23:59 | QUARANTINE | REF-02 | Same expected results as the first unit, except the current expiration shown for the unit itself. |
| 13, 15 | W884226105002 | O | A0130 | RED BLOOD CELLS AS-5 | 110 | 27 MAY 2026 16:52 | 08 JUL 2026 23:59 | AVAILABLE | REF-08 | Check character is the letter O. Same expected results as the first unit, except the current expiration shown for the unit itself. |
| 14, 25 | W884226105467 | W | A0420 | PLASMA FROZEN &lt;24H | 110 | 06 MAY 2026 11:40 | 06 MAY 2027 23:59 | AVAILABLE | FZR-02 | Same expected results as the first unit, except the current expiration shown for the unit itself. |
| 16 | W884226105190 | L | A0110 | RED BLOOD CELLS AS-1 | 110 | 02 JUN 2026 16:00 | 14 JUL 2026 23:59 | AVAILABLE | REF-09 | Same expected results as the first unit, except the current expiration shown for the unit itself. |
| 17 | W884226105122 | 8 | A0120 | RED BLOOD CELLS AS-3 | 110 | 07 JUN 2026 13:48 | 19 JUL 2026 23:59 | AVAILABLE | REF-03 | Spare is A0120: target A0121, rule row 32 / 18. Expirations are the same. |
| 18 | W884226104451 | R | A0112 | RED BLOOD CELLS AS-1 LR | 110 | 17 MAY 2026 11:15 | 28 JUN 2026 23:59 | AVAILABLE | REF-05 | Spare expires 28 JUN 2026: new expiration 28 JUN 2026 23:59, &amp;&gt;0261792359. |
| 19 | W884226104857 | K | A0210 | RED BLOOD CELLS CPDA-1 | 110 | 05 JUN 2026 09:38 | 10 JUL 2026 23:59 | AVAILABLE | REF-05 | Spare expires 10 JUL 2026: new expiration 10 JUL 2026 23:59, &amp;&gt;0261912359. |
| 20 | W884226105718 | Q | A0212 | RED BLOOD CELLS CPDA-1 LR | 110 | 01 JUN 2026 12:24 | 06 JUL 2026 23:59 | AVAILABLE | REF-07 | Spare expires 06 JUL 2026: new expiration 06 JUL 2026 23:59, &amp;&gt;0261872359. |
| 21 | W884226105611 | B | A0310 | PLATELETS APHERESIS | 110 | 11 JUN 2026 08:14 | 16 JUN 2026 23:59 | AVAILABLE | PLT-06 | Same expiration. |
| 23, 24 | W884226105084 | P | A0410 | FRESH FROZEN PLASMA | 110 | 08 APR 2026 16:08 | 08 APR 2027 23:59 | AVAILABLE | FZR-02 | Spare expires 08 APR 2027 frozen. New expirations are the same. |
| No spare exists for cases 10, 11 and 12: no other suitable unit is held at facility 110. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Cases**

| Cases: what to type and what to expect |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One line for each press of Save. Values agree with the steps in TP-0118 Rev C section 10. Cases 22, 26 and 27 have no entry; see their sheets and steps. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Slot | Starts about | Process | DIN | Check | Product code now | Start date / time to type | When to press Save | Step | Expected at Save | Target code | Current expiration | New expiration | Rule version / row | Unit status at the end |
| 07 | n/a | 08:15 | IRR | W884226105018 | 8 | A0110 | 14 JUN 2026 22:45 | Any time in the case | 7 | HT-2411  Unit is not available at this facility. | Not judged | 16 JUL 2026 23:59 | None. Unit unchanged | Not judged | AVAILABLE |
| 08 | n/a | 08:19 | IRR | W884226105778 | 2 | A0110 | 14 JUN 2026 22:45 | Any time in the case | 7 | HT-2411  Unit is not available at this facility. | Not judged | 08 JUL 2026 23:59 | None. Unit unchanged | Not judged | ISSUED |
| 09 | n/a | 08:23 | THAW | W884226105111 | E | A0110 | 14 JUN 2026 22:45 | Any time in the case | 7 | HT-2411  Unit is not available at this facility. | Not judged | 12 JUL 2026 23:59 | None. Unit unchanged | Not judged | QUARANTINE |
| 10 | n/a | 08:27 | WASH | W884226104347 | R | A0310 | 14 JUN 2026 22:45 | Any time in the case | 7 | HT-2414  Process not allowed for this product. | Not judged | 13 JUN 2026 23:59 | None. Unit unchanged | Not judged | AVAILABLE |
| 11 | n/a | 08:31 | IRR | W884226104347 | R | A0310 | 15 JUN 2026 06:00 | Any time in the case | 7 | HT-2417  Unit is expired. | Not judged | 13 JUN 2026 23:59 | None. Unit unchanged | Not judged | AVAILABLE |
| 12 | n/a | 08:44 | WASH | W884226105205 | 2 | A0110 | 14 JUN 2026 23:30 | Application time 23:59:00 to 23:59:59, 14 JUN 2026 | 8 | Accepted. CM-120 opens | A0510 | 14 JUN 2026 23:59 | 14 JUN 2026 23:59 | 31 / 11 | PENDING VERIFY |
| 12 | n/a | 08:44 | IRR | W884226104368 | H | A0312 | 14 JUN 2026 23:45 | Application time 00:00:00 to 00:00:59, 15 JUN 2026 | 15 | HT-2417  Unit is expired. | Not judged | 14 JUN 2026 23:59 | None. Unit unchanged | Not judged | AVAILABLE |
| 13 | A | 08:56 | WASH | W884226104694 | Q | A0130 | 15 JUN 2026 00:12 | Application time 15 JUN 2026 00:11, any second | 8 | HT-2421  Start time is in the future. | Not judged | 16 JUL 2026 23:59 | None. Unit unchanged | Not judged | AVAILABLE |
| 13 | A | 08:56 | WASH | W884226104694 | Q | A0130 | 15 JUN 2026 00:12 | Application time 15 JUN 2026 00:12, any second | 11 | Accepted. CM-120 opens | A0530 | 16 JUL 2026 23:59 | 16 JUN 2026 00:12 | 32 / 27 | AVAILABLE |
| 14 | A | 09:08 | THAW | W884226104980 | E | A0420 | 14 JUN 2026 12:23 | Application time 15 JUN 2026 00:24, any second | 7 | HT-2422  Start time is more than 12 hours ago. | Not judged | 06 MAY 2027 23:59 | None. Unit unchanged | Not judged | AVAILABLE |
| 14 | A | 09:08 | THAW | W884226104980 | E | A0420 | 14 JUN 2026 12:27 | Application time 15 JUN 2026 00:27, any second | 13 | Accepted. CM-120 opens | A0421 | 06 MAY 2027 23:59 | 15 JUN 2026 12:27 | 31 / 46 | AVAILABLE |
| 15 | A | 09:20 | IRR | W884226104694 | Q | A0530 | 15 JUN 2026 00:30 | Any time after application time 00:30 | 8 | Accepted. CM-120 opens | A0531 | 16 JUN 2026 00:12 | 16 JUN 2026 00:12 | 32 / 28 | AVAILABLE |
| 16 | n/a | 09:28 | IRR | W884226104243 | 6 | A0110 | 14 JUN 2026 23:59 | Any time in the case | 8 | Accepted. CM-120 opens<br>Executor verifies first: HT-2430 | A0111 | 15 JUL 2026 23:59 | 12 JUL 2026 23:59 | 31 / 10 | AVAILABLE |
| 17 | n/a | 09:40 | IRR | W884226104856 | M | A0122 | 15 JUN 2026 00:00 | Any time in the case | 8 | Accepted. CM-120 opens | A0123 | 18 JUL 2026 23:59 | 13 JUL 2026 23:59 | 32 / 22 | AVAILABLE |
| 18 | n/a | 09:48 | IRR | W884226104696 | M | A0112 | 15 JUN 2026 00:05 | Any time in the case | 8 | Accepted. CM-120 opens | A0113 | 07 JUL 2026 23:59 | 07 JUL 2026 23:59 | 32 / 14 | AVAILABLE |
| 19 | n/a | 09:56 | IRR | W884226105708 | U | A0210 | 15 JUN 2026 00:10 | Any time in the case | 8 | Accepted. CM-120 opens | A0211 | 25 JUN 2026 23:59 | 25 JUN 2026 23:59 | 32 / 34 | AVAILABLE |
| 20 | n/a | 10:04 | IRR | W884226105717 | S | A0212 | 15 JUN 2026 00:15 | Any time in the case | 8 | Accepted. CM-120 opens | A0213 | 01 JUL 2026 23:59 | 01 JUL 2026 23:59 | 32 / 38 | AVAILABLE |
| 21 | n/a | 10:12 | IRR | W884226105547 | W | A0310 | 15 JUN 2026 00:20 | Any time in the case | 8 | Accepted. CM-120 opens | A0311 | 16 JUN 2026 23:59 | 16 JUN 2026 23:59 | 32 / 42 | AVAILABLE |
| 23 | n/a | 10:44 | THAW | W884226105279 | 3 | A0410 | 31 OCT 2026 09:30 | Any time in the case | 8 | Accepted. CM-120 opens<br>Executor verifies first: HT-2431 | A0411 | 22 APR 2027 23:59 | 01 NOV 2026 08:30 | 32 / 44 | AVAILABLE |
| 24 | n/a | 10:56 | CONVERT | W884226105279 | 3 | A0411 | 31 OCT 2026 10:10 | Any time after application time 10:10 | 8 | Accepted. CM-120 opens | A0412 | 01 NOV 2026 08:30 | 05 NOV 2026 08:30 | 32 / 45 | AVAILABLE |
| 25 | A | 11:04 | CONVERT | W884226104980 | E | A0421 | 31 OCT 2026 10:10 | Any time after application time 10:10 | 7 | HT-2417  Unit is expired. | Not judged | 15 JUN 2026 12:27 | None. Unit unchanged | Not judged | AVAILABLE |
| Slots B to D: only if an earlier slot was missed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Slot | Starts about | Process | DIN | Check | Product code now | Start date / time to type | When to press Save | Step | Expected at Save | Target code | Current expiration | New expiration | Rule version / row | Unit status at the end |
| 13 | B | 08:56 | WASH | W884226104694 | Q | A0130 | 15 JUN 2026 00:22 | Application time 15 JUN 2026 00:21, any second | 8 | HT-2421  Start time is in the future. | Not judged | 16 JUL 2026 23:59 | None. Unit unchanged | Not judged | AVAILABLE |
| 13 | C | 08:56 | WASH | W884226104694 | Q | A0130 | 15 JUN 2026 00:32 | Application time 15 JUN 2026 00:31, any second | 8 | HT-2421  Start time is in the future. | Not judged | 16 JUL 2026 23:59 | None. Unit unchanged | Not judged | AVAILABLE |
| 13 | D | 08:56 | WASH | W884226104694 | Q | A0130 | 15 JUN 2026 00:42 | Application time 15 JUN 2026 00:41, any second | 8 | HT-2421  Start time is in the future. | Not judged | 16 JUL 2026 23:59 | None. Unit unchanged | Not judged | AVAILABLE |
| 13 | B | 08:56 | WASH | W884226104694 | Q | A0130 | 15 JUN 2026 00:22 | Application time 15 JUN 2026 00:22, any second | 11 | Accepted. CM-120 opens | A0530 | 16 JUL 2026 23:59 | 16 JUN 2026 00:22 | 32 / 27 | AVAILABLE |
| 13 | C | 08:56 | WASH | W884226104694 | Q | A0130 | 15 JUN 2026 00:32 | Application time 15 JUN 2026 00:32, any second | 11 | Accepted. CM-120 opens | A0530 | 16 JUL 2026 23:59 | 16 JUN 2026 00:32 | 32 / 27 | AVAILABLE |
| 13 | D | 08:56 | WASH | W884226104694 | Q | A0130 | 15 JUN 2026 00:42 | Application time 15 JUN 2026 00:42, any second | 11 | Accepted. CM-120 opens | A0530 | 16 JUL 2026 23:59 | 16 JUN 2026 00:42 | 32 / 27 | AVAILABLE |
| 14 | B | 09:08 | THAW | W884226104980 | E | A0420 | 14 JUN 2026 12:33 | Application time 15 JUN 2026 00:34, any second | 7 | HT-2422  Start time is more than 12 hours ago. | Not judged | 06 MAY 2027 23:59 | None. Unit unchanged | Not judged | AVAILABLE |
| 14 | C | 09:08 | THAW | W884226104980 | E | A0420 | 14 JUN 2026 12:43 | Application time 15 JUN 2026 00:44, any second | 7 | HT-2422  Start time is more than 12 hours ago. | Not judged | 06 MAY 2027 23:59 | None. Unit unchanged | Not judged | AVAILABLE |
| 14 | D | 09:08 | THAW | W884226104980 | E | A0420 | 14 JUN 2026 12:53 | Application time 15 JUN 2026 00:54, any second | 7 | HT-2422  Start time is more than 12 hours ago. | Not judged | 06 MAY 2027 23:59 | None. Unit unchanged | Not judged | AVAILABLE |
| 14 | B | 09:08 | THAW | W884226104980 | E | A0420 | 14 JUN 2026 12:37 | Application time 15 JUN 2026 00:37, any second | 13 | Accepted. CM-120 opens | A0421 | 06 MAY 2027 23:59 | 15 JUN 2026 12:37 | 31 / 46 | AVAILABLE |
| 14 | C | 09:08 | THAW | W884226104980 | E | A0420 | 14 JUN 2026 12:47 | Application time 15 JUN 2026 00:47, any second | 13 | Accepted. CM-120 opens | A0421 | 06 MAY 2027 23:59 | 15 JUN 2026 12:47 | 31 / 46 | AVAILABLE |
| 14 | D | 09:08 | THAW | W884226104980 | E | A0420 | 14 JUN 2026 12:57 | Application time 15 JUN 2026 00:57, any second | 13 | Accepted. CM-120 opens | A0421 | 06 MAY 2027 23:59 | 15 JUN 2026 12:57 | 31 / 46 | AVAILABLE |
| 15 | B | 09:20 | IRR | W884226104694 | Q | A0530 | 15 JUN 2026 00:30 | Any time after application time 00:30 | 8 | Accepted. CM-120 opens | A0531 | 16 JUN 2026 00:22 | 16 JUN 2026 00:22 | 32 / 28 | AVAILABLE |
| 15 | C | 09:20 | IRR | W884226104694 | Q | A0530 | 15 JUN 2026 00:30 | Any time after application time 00:30 | 8 | Accepted. CM-120 opens | A0531 | 16 JUN 2026 00:32 | 16 JUN 2026 00:32 | 32 / 28 | AVAILABLE |
| 15 | D | 09:20 | IRR | W884226104694 | Q | A0530 | 15 JUN 2026 00:30 | Any time after application time 00:30 | 8 | Accepted. CM-120 opens | A0531 | 16 JUN 2026 00:42 | 16 JUN 2026 00:42 | 32 / 28 | AVAILABLE |
| 25 | B | 11:04 | CONVERT | W884226104980 | E | A0421 | 31 OCT 2026 10:10 | Any time after application time 10:10 | 7 | HT-2417  Unit is expired. | Not judged | 15 JUN 2026 12:37 | None. Unit unchanged | Not judged | AVAILABLE |
| 25 | C | 11:04 | CONVERT | W884226104980 | E | A0421 | 31 OCT 2026 10:10 | Any time after application time 10:10 | 7 | HT-2417  Unit is expired. | Not judged | 15 JUN 2026 12:47 | None. Unit unchanged | Not judged | AVAILABLE |
| 25 | D | 11:04 | CONVERT | W884226104980 | E | A0421 | 31 OCT 2026 10:10 | Any time after application time 10:10 | 7 | HT-2417  Unit is expired. | Not judged | 15 JUN 2026 12:57 | None. Unit unchanged | Not judged | AVAILABLE |

… (more columns in the original file)

**Sheet: Calculations**

| Calculations |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Expected expirations from RS-HT-07 section 4.3. Grey columns are formulas. Minutes are counted as elapsed time: the UTC offsets in columns F and L allow for daylight saving time (CDT -5 hours, CST -6 hours). Offsets are from the US rule: clocks go back at 02:00 on 01 NOV 2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Slot | Process | Counted from | Require-ment | UTC offset, start | Basis | Number | Unit | Current expiration | Keep the earlier? | UTC offset, result | Calculated | New expiration | Day of year | Bar code data |
| 12 | n/a | WASH | 2026-06-14 23:30 | MOD-022 | -5 | START\_TIME | 1440 | MIN | 2026-06-14 23:59 | Y | -5 | 2026-06-15 23:30 | 2026-06-14 23:59 | 165 | &amp;&gt;0261652359 |
| 13 | A | WASH | 2026-06-15 00:12 | MOD-022 | -5 | START\_TIME | 1440 | MIN | 2026-07-16 23:59 | Y | -5 | 2026-06-16 00:12 | 2026-06-16 00:12 | 167 | &amp;&gt;0261670012 |
| 13 | B | WASH | 2026-06-15 00:22 | MOD-022 | -5 | START\_TIME | 1440 | MIN | 2026-07-16 23:59 | Y | -5 | 2026-06-16 00:22 | 2026-06-16 00:22 | 167 | &amp;&gt;0261670022 |
| 13 | C | WASH | 2026-06-15 00:32 | MOD-022 | -5 | START\_TIME | 1440 | MIN | 2026-07-16 23:59 | Y | -5 | 2026-06-16 00:32 | 2026-06-16 00:32 | 167 | &amp;&gt;0261670032 |
| 13 | D | WASH | 2026-06-15 00:42 | MOD-022 | -5 | START\_TIME | 1440 | MIN | 2026-07-16 23:59 | Y | -5 | 2026-06-16 00:42 | 2026-06-16 00:42 | 167 | &amp;&gt;0261670042 |
| 14 | A | THAW | 2026-06-14 12:27 | MOD-023 | -5 | START\_TIME | 1440 | MIN | 2027-05-06 23:59 | N | -5 | 2026-06-15 12:27 | 2026-06-15 12:27 | 166 | &amp;&gt;0261661227 |
| 14 | B | THAW | 2026-06-14 12:37 | MOD-023 | -5 | START\_TIME | 1440 | MIN | 2027-05-06 23:59 | N | -5 | 2026-06-15 12:37 | 2026-06-15 12:37 | 166 | &amp;&gt;0261661237 |
| 14 | C | THAW | 2026-06-14 12:47 | MOD-023 | -5 | START\_TIME | 1440 | MIN | 2027-05-06 23:59 | N | -5 | 2026-06-15 12:47 | 2026-06-15 12:47 | 166 | &amp;&gt;0261661247 |
| 14 | D | THAW | 2026-06-14 12:57 | MOD-023 | -5 | START\_TIME | 1440 | MIN | 2027-05-06 23:59 | N | -5 | 2026-06-15 12:57 | 2026-06-15 12:57 | 166 | &amp;&gt;0261661257 |
| 15 | A | IRR | 2026-06-15 00:30 | MOD-020 | -5 | START\_DATE | 28 | DAY | 2026-06-16 00:12 | Y | -5 | 2026-07-13 23:59 | 2026-06-16 00:12 | 167 | &amp;&gt;0261670012 |
| 15 | B | IRR | 2026-06-15 00:30 | MOD-020 | -5 | START\_DATE | 28 | DAY | 2026-06-16 00:22 | Y | -5 | 2026-07-13 23:59 | 2026-06-16 00:22 | 167 | &amp;&gt;0261670022 |
| 15 | C | IRR | 2026-06-15 00:30 | MOD-020 | -5 | START\_DATE | 28 | DAY | 2026-06-16 00:32 | Y | -5 | 2026-07-13 23:59 | 2026-06-16 00:32 | 167 | &amp;&gt;0261670032 |
| 15 | D | IRR | 2026-06-15 00:30 | MOD-020 | -5 | START\_DATE | 28 | DAY | 2026-06-16 00:42 | Y | -5 | 2026-07-13 23:59 | 2026-06-16 00:42 | 167 | &amp;&gt;0261670042 |
| 16 | n/a | IRR | 2026-06-14 23:59 | MOD-020 | -5 | START\_DATE | 28 | DAY | 2026-07-15 23:59 | Y | -5 | 2026-07-12 23:59 | 2026-07-12 23:59 | 193 | &amp;&gt;0261932359 |
| 17 | n/a | IRR | 2026-06-15 | MOD-020 | -5 | START\_DATE | 28 | DAY | 2026-07-18 23:59 | Y | -5 | 2026-07-13 23:59 | 2026-07-13 23:59 | 194 | &amp;&gt;0261942359 |
| 18 | n/a | IRR | 2026-06-15 00:05 | MOD-020 | -5 | START\_DATE | 28 | DAY | 2026-07-07 23:59 | Y | -5 | 2026-07-13 23:59 | 2026-07-07 23:59 | 188 | &amp;&gt;0261882359 |
| 19 | n/a | IRR | 2026-06-15 00:10 | MOD-020 | -5 | START\_DATE | 28 | DAY | 2026-06-25 23:59 | Y | -5 | 2026-07-13 23:59 | 2026-06-25 23:59 | 176 | &amp;&gt;0261762359 |
| 20 | n/a | IRR | 2026-06-15 00:15 | MOD-020 | -5 | START\_DATE | 28 | DAY | 2026-07-01 23:59 | Y | -5 | 2026-07-13 23:59 | 2026-07-01 23:59 | 182 | &amp;&gt;0261822359 |
| 21 | n/a | IRR | 2026-06-15 00:20 | MOD-021 | -5 | NONE | 0 | - | 2026-06-16 23:59 | Y | -5 | 2026-06-16 23:59 | 2026-06-16 23:59 | 167 | &amp;&gt;0261672359 |
| 23 | n/a | THAW | 2026-10-31 09:30 | MOD-023 | -5 | START\_TIME | 1440 | MIN | 2027-04-22 23:59 | N | -6 | 2026-11-01 08:30 | 2026-11-01 08:30 | 305 | &amp;&gt;0263050830 |
| 24 | n/a | CONVERT | 2026-10-31 09:30 | MOD-024 | -5 | ORIG\_THAW | 7200 | MIN | 2026-11-01 08:30 | N | -6 | 2026-11-05 08:30 | 2026-11-05 08:30 | 309 | &amp;&gt;0263090830 |
| Limits: how far the application time is from the limit at each press of Save |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Slot | Save | Time compared | Require-ment |   | Compared with |   |   | Application time |   |   | Minutes between | Allowed |   |   |
| 12 | n/a | Step 8 | 2026-06-14 23:59 | MOD-030 |   | Current expiration |   |   | 2026-06-14 23:59 |   |   | 0 | 0 or less |   |   |
| 12 | n/a | Step 15 | 2026-06-14 23:59 | MOD-030 |   | Current expiration |   |   | 2026-06-15 |   |   | 1 | 0 or less |   |   |
| 13 | A | Step 8 | 2026-06-15 00:12 | MOD-031 |   | Start time |   |   | 2026-06-15 00:11 |   |   | -1 | 0 to 720 |   |   |
| 13 | A | Step 11 | 2026-06-15 00:12 | MOD-031 |   | Start time |   |   | 2026-06-15 00:12 |   |   | 0 | 0 to 720 |   |   |
| 13 | B | Step 8 | 2026-06-15 00:22 | MOD-031 |   | Start time |   |   | 2026-06-15 00:21 |   |   | -1 | 0 to 720 |   |   |
| 13 | B | Step 11 | 2026-06-15 00:22 | MOD-031 |   | Start time |   |   | 2026-06-15 00:22 |   |   | 0 | 0 to 720 |   |   |
| 13 | C | Step 8 | 2026-06-15 00:32 | MOD-031 |   | Start time |   |   | 2026-06-15 00:31 |   |   | -1 | 0 to 720 |   |   |
| 13 | C | Step 11 | 2026-06-15 00:32 | MOD-031 |   | Start time |   |   | 2026-06-15 00:32 |   |   | 0 | 0 to 720 |   |   |
| 13 | D | Step 8 | 2026-06-15 00:42 | MOD-031 |   | Start time |   |   | 2026-06-15 00:41 |   |   | -1 | 0 to 720 |   |   |
| 13 | D | Step 11 | 2026-06-15 00:42 | MOD-031 |   | Start time |   |   | 2026-06-15 00:42 |   |   | 0 | 0 to 720 |   |   |
| 14 | A | Step 7 | 2026-06-14 12:23 | MOD-031 |   | Start time |   |   | 2026-06-15 00:24 |   |   | 721 | 0 to 720 |   |   |
| 14 | A | Step 13 | 2026-06-14 12:27 | MOD-031 |   | Start time |   |   | 2026-06-15 00:27 |   |   | 720 | 0 to 720 |   |   |
| 14 | B | Step 7 | 2026-06-14 12:33 | MOD-031 |   | Start time |   |   | 2026-06-15 00:34 |   |   | 721 | 0 to 720 |   |   |
| 14 | B | Step 13 | 2026-06-14 12:37 | MOD-031 |   | Start time |   |   | 2026-06-15 00:37 |   |   | 720 | 0 to 720 |   |   |
| 14 | C | Step 7 | 2026-06-14 12:43 | MOD-031 |   | Start time |   |   | 2026-06-15 00:44 |   |   | 721 | 0 to 720 |   |   |
| 14 | C | Step 13 | 2026-06-14 12:47 | MOD-031 |   | Start time |   |   | 2026-06-15 00:47 |   |   | 720 | 0 to 720 |   |   |
| 14 | D | Step 7 | 2026-06-14 12:53 | MOD-031 |   | Start time |   |   | 2026-06-15 00:54 |   |   | 721 | 0 to 720 |   |   |
| 14 | D | Step 13 | 2026-06-14 12:57 | MOD-031 |   | Start time |   |   | 2026-06-15 00:57 |   |   | 720 | 0 to 720 |   |   |

… (more columns in the original file)

**Sheet: RT-032 check**

| Rule table 32, every row (case 22) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| In a copy of this workbook: paste the 38 data rows of the RT-300 export, as values and without the heading row, at the cell marked "Paste here". Columns must be in the order shown. Then read the summary. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rows pasted |   |   |   | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Rows that match |   |   |   | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Rows that differ |   |   |   | 0 |   |   |   |   |   |   |   |   |   |   |   |
| Expected from RS-HT-07 |   |   |   |   |   |   |   |   |   |   | Export from VAL: Paste here, at the first shaded cell |   |   |   |   |
| Row | Process | Source code | Target code | Target description (not compared) | Basis | Offset | Unit | Cap to current exp | Precision | Active | Row | Process | Source code | Target code | Target description (not compared) |
| 10 | IRR | A0110 | A0111 | RED BLOOD CELLS AS-1 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |   |   |   |   |   |
| 11 | WASH | A0110 | A0510 | RED BLOOD CELLS AS-1 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |   |   |   |   |   |
| 12 | IRR | A0510 | A0511 | RED BLOOD CELLS AS-1 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |   |   |   |   |   |
| 13 | WASH | A0111 | A0511 | RED BLOOD CELLS AS-1 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |   |   |   |   |   |
| 14 | IRR | A0112 | A0113 | RED BLOOD CELLS AS-1 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |   |   |   |   |   |
| 15 | WASH | A0112 | A0512 | RED BLOOD CELLS AS-1 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |   |   |   |   |   |
| 16 | IRR | A0512 | A0513 | RED BLOOD CELLS AS-1 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |   |   |   |   |   |
| 17 | WASH | A0113 | A0513 | RED BLOOD CELLS AS-1 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |   |   |   |   |   |
| 18 | IRR | A0120 | A0121 | RED BLOOD CELLS AS-3 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |   |   |   |   |   |
| 19 | WASH | A0120 | A0520 | RED BLOOD CELLS AS-3 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |   |   |   |   |   |
| 20 | IRR | A0520 | A0521 | RED BLOOD CELLS AS-3 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |   |   |   |   |   |
| 21 | WASH | A0121 | A0521 | RED BLOOD CELLS AS-3 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |   |   |   |   |   |
| 22 | IRR | A0122 | A0123 | RED BLOOD CELLS AS-3 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |   |   |   |   |   |
| 23 | WASH | A0122 | A0522 | RED BLOOD CELLS AS-3 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |   |   |   |   |   |
| 24 | IRR | A0522 | A0523 | RED BLOOD CELLS AS-3 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |   |   |   |   |   |
| 25 | WASH | A0123 | A0523 | RED BLOOD CELLS AS-3 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |   |   |   |   |   |
| 26 | IRR | A0130 | A0131 | RED BLOOD CELLS AS-5 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |   |   |   |   |   |
| 27 | WASH | A0130 | A0530 | RED BLOOD CELLS AS-5 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |   |   |   |   |   |
| 28 | IRR | A0530 | A0531 | RED BLOOD CELLS AS-5 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |   |   |   |   |   |
| 29 | WASH | A0131 | A0531 | RED BLOOD CELLS AS-5 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |   |   |   |   |   |
| 30 | IRR | A0132 | A0133 | RED BLOOD CELLS AS-5 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |   |   |   |   |   |
| 31 | WASH | A0132 | A0532 | RED BLOOD CELLS AS-5 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |   |   |   |   |   |
| 32 | IRR | A0532 | A0533 | RED BLOOD CELLS AS-5 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |   |   |   |   |   |
| 33 | WASH | A0133 | A0533 | RED BLOOD CELLS AS-5 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |   |   |   |   |   |
| 34 | IRR | A0210 | A0211 | RED BLOOD CELLS CPDA-1 IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |   |   |   |   |   |
| 35 | WASH | A0210 | A0610 | RED BLOOD CELLS CPDA-1 WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |   |   |   |   |   |
| 36 | IRR | A0610 | A0611 | RED BLOOD CELLS CPDA-1 WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |   |   |   |   |   |
| 37 | WASH | A0211 | A0611 | RED BLOOD CELLS CPDA-1 IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |   |   |   |   |   |
| 38 | IRR | A0212 | A0213 | RED BLOOD CELLS CPDA-1 LR IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |   |   |   |   |   |
| 39 | WASH | A0212 | A0612 | RED BLOOD CELLS CPDA-1 LR WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |   |   |   |   |   |
| 40 | IRR | A0612 | A0613 | RED BLOOD CELLS CPDA-1 LR WASHED IRRADIATED | START\_DATE | 28 | DAY | Y | DAY | Y |   |   |   |   |   |
| 41 | WASH | A0213 | A0613 | RED BLOOD CELLS CPDA-1 LR IRRADIATED WASHED | START\_TIME | 1440 | MIN | Y | MIN | Y |   |   |   |   |   |
| 42 | IRR | A0310 | A0311 | PLATELETS APHERESIS IRRADIATED | NONE | 0 | - | Y | DAY | Y |   |   |   |   |   |
| 43 | IRR | A0312 | A0313 | PLATELETS APHERESIS LR IRRADIATED | NONE | 0 | - | Y | DAY | Y |   |   |   |   |   |
| 44 | THAW | A0410 | A0411 | FRESH FROZEN PLASMA THAWED | START\_TIME | 1440 | MIN | N | MIN | Y |   |   |   |   |   |
| 45 | CONVERT | A0411 | A0412 | THAWED PLASMA (FROM FFP) | ORIG\_THAW | 7200 | MIN | N | MIN | Y |   |   |   |   |   |
| 46 | THAW | A0420 | A0421 | PLASMA FROZEN &lt;24H THAWED | START\_TIME | 1440 | MIN | N | MIN | Y |   |   |   |   |   |
| 47 | CONVERT | A0421 | A0422 | THAWED PLASMA (FROM PF24) | ORIG\_THAW | 7200 | MIN | N | MIN | Y |   |   |   |   |   |
| Expected basis, offset, unit, cap and precision are the arithmetic of MOD-020 to MOD-024 in the terms of RS-HT-07 section 5.2. For platelets the basis is NONE, so cap and precision have no effect; the values of the controlled export are used. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row numbers, product codes and descriptions are from the controlled export of 18 JUN 2026, version 32. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Audit entries**

| Audit entries expected from one run (case 26) |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 21 entries: 12 posted and 9 refused. Every entry must also show your user ID, the server time in UTC (wall clock + 5 hours) and the application time of the press of Save. "Record only" fields are written down and not judged; procedure section 14, item 7, gives the reason. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Case | Type | DIN | Process | Source code | Target code | Start time | Current expiration | New expiration | Rule version | Rule row | Message number |
| 1 | 07 | Refused | W884226105018 | IRR | A0110 | Record only | 14 JUN 2026 22:45 | 16 JUL 2026 23:59 | Record only | Record only | Record only | HT-2411 |
| 2 | 08 | Refused | W884226105778 | IRR | A0110 | Record only | 14 JUN 2026 22:45 | 08 JUL 2026 23:59 | Record only | Record only | Record only | HT-2411 |
| 3 | 09 | Refused | W884226105111 | THAW | A0110 | Record only | 14 JUN 2026 22:45 | 12 JUL 2026 23:59 | Record only | Record only | Record only | HT-2411 |
| 4 | 10 | Refused | W884226104347 | WASH | A0310 | Record only | 14 JUN 2026 22:45 | 13 JUN 2026 23:59 | Record only | Record only | Record only | HT-2414 |
| 5 | 11 | Refused | W884226104347 | IRR | A0310 | A0311 | 15 JUN 2026 06:00 | 13 JUN 2026 23:59 | Record only | 32 | 42 | HT-2417 |
| 6 | 12 | Posted | W884226105205 | WASH | A0110 | A0510 | 14 JUN 2026 23:30 | 14 JUN 2026 23:59 | 14 JUN 2026 23:59 | 31 | 11 | None |
| 7 | 12 | Refused | W884226104368 | IRR | A0312 | A0313 | 14 JUN 2026 23:45 | 14 JUN 2026 23:59 | Record only | 31 | 43 | HT-2417 |
| 8 | 13 | Refused | W884226104694 | WASH | A0130 | A0530 | A: 15 JUN 2026 00:12<br>B: 15 JUN 2026 00:22<br>C: 15 JUN 2026 00:32<br>D: 15 JUN 2026 00:42 | 16 JUL 2026 23:59 | Record only | 32 | 27 | HT-2421 |
| 9 | 13 | Posted | W884226104694 | WASH | A0130 | A0530 | A: 15 JUN 2026 00:12<br>B: 15 JUN 2026 00:22<br>C: 15 JUN 2026 00:32<br>D: 15 JUN 2026 00:42 | 16 JUL 2026 23:59 | A: 16 JUN 2026 00:12<br>B: 16 JUN 2026 00:22<br>C: 16 JUN 2026 00:32<br>D: 16 JUN 2026 00:42 | 32 | 27 | None |
| 10 | 14 | Refused | W884226104980 | THAW | A0420 | A0421 | A: 14 JUN 2026 12:23<br>B: 14 JUN 2026 12:33<br>C: 14 JUN 2026 12:43<br>D: 14 JUN 2026 12:53 | 06 MAY 2027 23:59 | Record only | 31 | 46 | HT-2422 |
| 11 | 14 | Posted | W884226104980 | THAW | A0420 | A0421 | A: 14 JUN 2026 12:27<br>B: 14 JUN 2026 12:37<br>C: 14 JUN 2026 12:47<br>D: 14 JUN 2026 12:57 | 06 MAY 2027 23:59 | A: 15 JUN 2026 12:27<br>B: 15 JUN 2026 12:37<br>C: 15 JUN 2026 12:47<br>D: 15 JUN 2026 12:57 | 31 | 46 | None |
| 12 | 15 | Posted | W884226104694 | IRR | A0530 | A0531 | 15 JUN 2026 00:30 | A: 16 JUN 2026 00:12<br>B: 16 JUN 2026 00:22<br>C: 16 JUN 2026 00:32<br>D: 16 JUN 2026 00:42 | A: 16 JUN 2026 00:12<br>B: 16 JUN 2026 00:22<br>C: 16 JUN 2026 00:32<br>D: 16 JUN 2026 00:42 | 32 | 28 | None |
| 13 | 16 | Posted | W884226104243 | IRR | A0110 | A0111 | 14 JUN 2026 23:59 | 15 JUL 2026 23:59 | 12 JUL 2026 23:59 | 31 | 10 | None |
| 14 | 17 | Posted | W884226104856 | IRR | A0122 | A0123 | 15 JUN 2026 00:00 | 18 JUL 2026 23:59 | 13 JUL 2026 23:59 | 32 | 22 | None |
| 15 | 18 | Posted | W884226104696 | IRR | A0112 | A0113 | 15 JUN 2026 00:05 | 07 JUL 2026 23:59 | 07 JUL 2026 23:59 | 32 | 14 | None |
| 16 | 19 | Posted | W884226105708 | IRR | A0210 | A0211 | 15 JUN 2026 00:10 | 25 JUN 2026 23:59 | 25 JUN 2026 23:59 | 32 | 34 | None |
| 17 | 20 | Posted | W884226105717 | IRR | A0212 | A0213 | 15 JUN 2026 00:15 | 01 JUL 2026 23:59 | 01 JUL 2026 23:59 | 32 | 38 | None |
| 18 | 21 | Posted | W884226105547 | IRR | A0310 | A0311 | 15 JUN 2026 00:20 | 16 JUN 2026 23:59 | 16 JUN 2026 23:59 | 32 | 42 | None |
| 19 | 23 | Posted | W884226105279 | THAW | A0410 | A0411 | 31 OCT 2026 09:30 | 22 APR 2027 23:59 | 01 NOV 2026 08:30 | 32 | 44 | None |
| 20 | 24 | Posted | W884226105279 | CONVERT | A0411 | A0412 | 31 OCT 2026 10:10 | 01 NOV 2026 08:30 | 05 NOV 2026 08:30 | 32 | 45 | None |
| 21 | 25 | Refused | W884226104980 | CONVERT | A0421 | A0422 | 31 OCT 2026 10:10 | A: 15 JUN 2026 12:27<br>B: 15 JUN 2026 12:37<br>C: 15 JUN 2026 12:47<br>D: 15 JUN 2026 12:57 | Record only | 32 | 47 | HT-2417 |
| Where four lines are given, use the line for your slot. |   |   |   |   |   |   |   |   |   |   |   |   |
| Application time is fixed for case 12 (23:59 and 00:00) and for cases 13 and 14 (Cases sheet). For the others it is the minute in which you pressed Save. |   |   |   |   |   |   |   |   |   |   |   |   |
| User ID is kfields in run 1 and lduncan in run 2. |   |   |   |   |   |   |   |   |   |   |   |   |
| HT-2430 and HT-2431 are refused verifications, not modifications, so MOD-060 does not ask for an entry. If AU-200 lists them, do not count them; note it in the remarks. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Trace**

| Trace to RS-HT-07 Rev 6, section 4 |   |   |   |   |
|---|---|---|---|---|
| Same content as TP-0118 Rev C section 13. Part means something in the requirement is not tested; the last column says what and why. |   |   |   |   |
| Requirement | What it says, in short | Cases | Coverage | Not covered, and why; or note |
| MOD-010 | Only AVAILABLE units at the signed-on facility. HT-2411 | 07, 08, 09 | Part | Status ISSUED and QUARANTINE are tested. DISCARDED, MODIFIED and PENDING VERIFY are not: the rule is "not AVAILABLE", and each further status costs 4 minutes of a full morning. |
| MOD-011 | Target code from the active rule row. No active row: HT-2414 | 10, 22. Target code in every posted case | Part | Tested where no row exists. A row that exists with Active = N cannot be tested: none of versions 29 to 32 has one. |
| MOD-012 | Calendar days counted from the facility's local date | 16, 17 | Part | Run at 110 only. Dubuque (120) and Moline (130) have the same time zone setting as 110 in both configuration exports, and the executors' accounts are not enabled there. Facility 990 is on UTC and is not a component laboratory, so it is not used. |
| MOD-013 | Rule version by effective date. Version and row in the audit entry | 16, 17, 26 | Full | Tested at the change from 31 to 32. Earlier versions can no longer be reached: a start time may be no more than 12 hours back. |
| MOD-020 | Irradiated red cells, every type: day 28 or current expiration | 15, 16, 17, 18, 19, 20, 22 | Part | Posted for AS-1, AS-1 LR, AS-3 LR, CPDA-1, CPDA-1 LR and washed AS-5. The other red cell codes are covered by the rule row check in case 22, not by a posted unit. Posting every code does not fit in the session. |
| MOD-021 | Irradiated platelets: expiration unchanged | 21, 22 | Full | A0310 is posted. A0312 is covered by case 22. |
| MOD-022 | Washed red cells, every type: 1,440 minutes or current expiration | 12, 13, 22 | Part | 1,440 elapsed minutes across a clock change cannot be tested on red cells. The next change is 01 NOV 2026; the last red cell in the gold copy expires 23 JUL 2026, and no new gold copy is possible before 31 JUL 2026. Case 23 tests the same arithmetic on plasma. Posted for AS-1 and AS-5; other codes … |
| MOD-023 | Thawed plasma: 1,440 minutes. Frozen expiration no longer applies | 14, 23, 22 | Part | A thaw within 24 hours of the frozen expiration is not run. The first units at 110 that allow it expire 04 MAR 2027, which needs a third clock setting: at least 23 minutes, against 19 in reserve. Case 22 checks that the rule row does not limit to the current expiration. |
| MOD-024 | Thawed Plasma: 7,200 minutes from original thaw, only while unexpired | 24, 25, 22 | Full | Posted from FFP and refused from PF24. |
| MOD-025 | Repeat modification starts from the current expiration and does not extend it | 15, 12, 18, 19, 20, 24 | Full | Wash then irradiate is posted. Irradiate then wash is covered by case 22. |
| MOD-030 | Usable through the whole last minute. HT-2417 | 12, 11, 25 | Full | Last minute accepted, next minute refused. |
| MOD-031 | Start time not in the future, not more than 12 h 00 min back | 13, 14 | Full | Both sides of both limits. |
| MOD-040 | Expiration bar code, structure 005 | 13 to 21, 23, 24 | Part | Day numbers from 166 to 309 are read. A change of year, day 001 and day 366 are not reached: they need another clock setting. |
| MOD-041 | Eye-readable expiration, agrees with the bar code | 13 to 21, 23, 24 | Full | Read from the paper label in every case that prints one. |
| MOD-050 | Second person. HT-2430, HT-2431, role first. No exempt role in production | 16, 23, 12. Every posted case except 12 is verified | Part | Production cannot be tested from VAL. VAL exempts ADMIN, so the executor does not hold it. The production setting is read from the PROD export at P8. How an ADMIN user behaves with no exemption is not tested: it would mean changing the VAL settings file, which the refresh does not restore and ELR … |
| MOD-060 | One complete audit entry for each posted and refused modification | 26 | Part | RS-HT-07 does not say which fields a refused entry can leave empty. Fields that cannot have a value are recorded, not judged (section 14, item 7). |
| MOD-061 | No role can change or delete an audit entry | 27 | Part | Tested on the screen, for all four roles. Direct access to the database is outside the application and no method for testing it is available. The nightly refresh itself replaces the VAL audit trail. |
| Order of checks | MOD-010, 011, 030, 031, stop at the first (section 4.6, no ID) | 09, 10, 11 | Full | Each neighboring pair is tested with a unit that breaks both rules. |
| By case |   |   |   |   |
| Case | Title | Requirements |   |   |
| TP-0118-07 | Unit held at another facility | MOD-010 |   |   |
| TP-0118-08 | Unit with status ISSUED | MOD-010 |   |   |
| TP-0118-09 | QUARANTINE unit and a process that is not allowed | MOD-010, order of checks |   |   |
| TP-0118-10 | Expired unit and a process that is not allowed | MOD-011, order of checks |   |   |
| TP-0118-11 | Expired unit and a start time in the future | MOD-030, order of checks |   |   |
| TP-0118-12 | Last minute of expiration, and the minute after | MOD-030, MOD-022, MOD-050 |   |   |
| TP-0118-13 | Wash, 24 hours. Start time limit, future side | MOD-022, MOD-031, MOD-040, MOD-041 |   |   |
| TP-0118-14 | Thaw, 24 hours. Start time limit, past side | MOD-023, MOD-031, MOD-040, MOD-041 |   |   |
| TP-0118-15 | Irradiate the washed unit | MOD-025, MOD-020 |   |   |
| TP-0118-16 | Last minute of rule version 31. Verifier without the VERIFY role | MOD-012, MOD-013, MOD-020, MOD-050, MOD-040, MOD-041 |   |   |
| TP-0118-17 | First minute of rule version 32 | MOD-012, MOD-013, MOD-020, MOD-040, MOD-041 |   |   |
| TP-0118-18 | Irradiate AS-1 LR near its expiration | MOD-020, MOD-025, MOD-040, MOD-041 |   |   |
| TP-0118-19 | Irradiate CPDA-1 near its expiration | MOD-020, MOD-025, MOD-040, MOD-041 |   |   |
| TP-0118-20 | Irradiate CPDA-1 LR near its expiration | MOD-020, MOD-025, MOD-040, MOD-041 |   |   |
| TP-0118-21 | Irradiate platelets | MOD-021, MOD-040, MOD-041 |   |   |
| TP-0118-22 | Rule table 32, every row | MOD-011, MOD-020, MOD-021, MOD-022, MOD-023, MOD-024 |   |   |
| TP-0118-23 | Thaw across the end of daylight saving time. Verifier is the user who saved | MOD-023, MOD-050, MOD-040, MOD-041 |   |   |
| TP-0118-24 | Convert to Thawed Plasma | MOD-024, MOD-025, MOD-040, MOD-041 |   |   |
| TP-0118-25 | Convert after the thawed unit has expired | MOD-024, MOD-030 |   |   |
| TP-0118-26 | Audit entries | MOD-060, MOD-013 |   |   |
| TP-0118-27 | Audit trail cannot be changed | MOD-061 |   |   |
