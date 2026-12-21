# Rewrite the cask cooling surveillance procedure

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Nuclear Engineers](../README.md) › everyday assignment for O\*NET task 5387

> **O\*NET task:** Write operational instructions to be used in nuclear plant operation or nuclear fuel or waste handling and disposal.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the operating procedure and data sheets crews use to check daily that stored spent fuel casks are cooling properly, and to respond when they are not. |
|:---|:---|
| Employer (invented) | Willamette Northern Electric Company (Halvorsen Point ISFSI), Portland, OR |
| To hand over | Word procedure with attached data sheets |
| Time a person needs from scratch | **28 hours** (three estimates: 24, 28, 28) |
| Left for a person after the AI | **30 minutes**, so 98.2% of a person's time is saved (three judges: 30 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **3**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lisa Jenkins, Manager, ISFSI Engineering  
> **To:** Noah Mendez  
> **Cc:** Sophia James, Miguel Aguilar  
> **Date:** Tuesday, September 15, 2026  
> **Subject:** ISFSI-OP-07 Revision 12
>
> Noah,
>
> Please write Revision 12 of ISFSI-OP-07. Amendment 9 lets us meet SR 3.1.2.1 with outlet air temperatures, and the new temperature monitoring system passed commissioning in August. From Monday, October 5, the crews at Halvorsen Point will take the daily surveillance from the CTMS workstation, and the visual walk becomes the backup.
>
> It is a full rewrite. The new title is "Storage Cask Heat Removal System Surveillance". It needs to cover:
>
> - the daily temperature reading
> - the visual inspection, for when the CTMS or a single cask reading isn't usable
> - what to do on an alert, on a reading over the limit, and on blocked vents, including the LCO 3.1.2 actions
> - snow and severe events, carried over from Revision 11
>
> Work out the limit and the two alert values for each of the 26 fuel casks and put them on the data sheet. Use the October 1, 2028 decay heats so the numbers hold until the next periodic review. The two GTCC casks come out of the daily surveillance and stay on the monthly walkdown in OP-09.
>
> The people using this are ISFSI Specialists on a 12-hour shift, often at 0400 and sometimes in bad weather. Miguel has sent you what the crews asked for. Please follow the AP-102 format.
>
> I need one Word file (.docx), complete with attachments and data sheets and ready for review. Please get it to me by Friday, September 25. It goes to the Station Review Committee on September 29. Judy Fontenot will do the 72.48 screening from your draft, so you don't need to write that.
>
> The files are attached: the Tech Spec pages, Selam's calculation, the cask register, the CTMS guide, the pad survey with the RWPs, AP-102, Revision 11 and Miguel's email.
>
> Thanks,  
> Lisa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-09-11\_Aguilar\_OP-07\_crew\_requests.eml](inputs/2026-09-11_Aguilar_OP-07_crew_requests.eml) · email, 2 KB
- [AP-102\_Rev6\_Procedure\_Writers\_Guide\_extract.pdf](inputs/AP-102_Rev6_Procedure_Writers_Guide_extract.pdf) · PDF, 6 KB
- [Calc\_HP-M-041\_Rev1\_CTMS\_limits.pdf](inputs/Calc_HP-M-041_Rev1_CTMS_limits.pdf) · PDF, 6 KB
- [HP-REG-01\_Cask\_Register\_Rev14.xlsx](inputs/HP-REG-01_Cask_Register_Rev14.xlsx) · Excel workbook, 10 KB
- [HPS-26-118\_Pad\_Survey\_and\_RWPs.pdf](inputs/HPS-26-118_Pad_Survey_and_RWPs.pdf) · PDF, 121 KB
- [HP\_ISFSI\_TechSpecs\_Amd9\_LCO\_3.1.2.pdf](inputs/HP_ISFSI_TechSpecs_Amd9_LCO_3.1.2.pdf) · PDF, 9 KB
- [ISFSI-OP-07\_Rev11\_Daily\_Vent\_Inspection.docx](inputs/ISFSI-OP-07_Rev11_Daily_Vent_Inspection.docx) · Word document, 41 KB
- [VM-CTMS-01\_Operator\_Guide.pdf](inputs/VM-CTMS-01_Operator_Guide.pdf) · PDF, 50 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [ISFSI-OP-07\_Rev12\_Storage\_Cask\_Heat\_Removal\_System\_Surveillance.docx](output/ISFSI-OP-07_Rev12_Storage_Cask_Heat_Removal_System_Surveillance.docx) · Word document, 261 KB

ISFSI-OP-07\_Rev12\_Storage\_Cask\_Heat\_Removal\_System\_Surveillance.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="ISFSI-OP-07_Rev12_Storage_Cask_Heat_Removal_System_Surveillance.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="ISFSI-OP-07_Rev12_Storage_Cask_Heat_Removal_System_Surveillance.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Lisa,
>
> ISFSI-OP-07 Revision 12 is ready for review: 16 pages in AP-102 format, including three data sheets. The effective date, signatures, and reviewer and approver names are blank. I checked the layout in LibreOffice, not Word, and no crew has walked it through at WS-1 yet. I recommend one walkthrough before September 29.
>
> **Limits**
> - SC-03, SC-06 and SC-07 drop a heat load group by October 1, 2028, so they carry the lower limit now.
> - SC-06 has the least room, with a high alert of 41 °F and a limit of 43 °F.
> - Attachment 5 shows the basis for all 26 casks.
>
> **Points to know before the committee**
> 1. **The 8-hour clock is tight at 0400.** Confirming readings must wait 2 hours after clearing and can't be taken after 1000. After a 0400 reading over the limit, the vents must therefore be clear before 0800. Otherwise, restoring the cask before 1200 depends on a Duty Engineer evaluation. For that reason, 8.4 calls the RP Technician, the lift crew and the Duty Engineer immediately.
> 2. **One subtraction remains at 0400.** The CTMS does not compare its two ambient sensors, so the crew checks that they agree within 5 °F. If they don't, all 26 casks are walked.
> 3. **The GTCC casks stay in the snow and severe event inspections.** Commitments C-1999-03 and C-2009-02 cover all casks.
> 4. **Clearing snow from vents needs the RP Technician.** That work falls under RWP 26-007, which Revision 11 did not mention.
>
> **My additions, for you to accept or strike**
> - The LAST SCAN time counts as the reading time and starts the LCO clock.
> - Casks showing VALID can be used when the system status is DEGRADED.
> - Supplemental cooling equipment is brought to the cask when 2 hours remain on the 8-hour clock.
> - The Duty Engineer gives instructions before any reading with blowers running.
> - An alert gets a Condition Report unless an open one already covers it.
>
> **Questions for you**
> - When will the last Revision 11 inspection be done? The first CTMS reading at 0400 on October 5 should come within 24 hours of it.
> - Can Sophia confirm that OP-09 covers the GTCC vents? Revision 11 describes that walkdown as concrete, lids and coatings only.
>
> The CTMS calibration is due February 12, 2028, before the limits expire. Once it lapses, the procedure sends crews back to the visual walk.
>
> Noah
>
> Files are in output/:
> - ISFSI-OP-07_Rev12_Storage_Cask_Heat_Removal_System_Surveillance.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 3 | 2 |
| Without it | 35 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The limits and alert values for all 26 casks are correct, and the daily routine works. Two less common paths, deep snow and a missed check, would leave crews without the right next step, but both are quick wording fixes.
  - Change the deep-snow step so crews return from the blocked-vent section to clear the other casks and repeat the inspection every eight hours. (5 minutes)
  - For a missed daily check, add starting the clock record and making the calls, and let a late but clear visual inspection end the repair condition. (20 minutes)
- **35 minutes** (counts). The limits and alert values for all 26 casks are right and the daily routine is sound. Two less common paths, deep snow and a missed check, leave crews without correct directions on licence-related duties.
  - In the deep-snow section, make step 8.8.3 send crews to the blocked-vent section and then back to 8.8.4, so other casks are cleared and 8-hourly checks continue. (10 minutes)
  - For a missed daily check, add starting the clock record and making the calls, and let a late but clear visual inspection end the repair condition; adjust the matching record form. (25 minutes)
- **40 minutes**. All 26 casks' limits and alert values are right and the daily routine works. But in deep snow the instructions lead crews away from a promised safety inspection, and a missed check starts no deadline record.
  - Change the deep-snow step so crews return from the blocked-vent section, clear the remaining casks and repeat the inspection every 8 hours. (10 minutes)
  - For a missed daily check, add the clock record and calls, and let a clear late visual inspection end the repair condition; update the record sheet to match. (30 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. In deep snow, step 8.8.3 sends the crew to the blocked-vent section and never brings them back. Clearing the other casks and the promised 8-hourly repeat inspection could be missed. It should say to perform that section and return to 8.8.4. *(reasoning or advice)*
2. When a missed check forces entry into the 8-hour repair condition, step 8.2.8 starts no clock record or calls. The restoration rules also do not let a late but clear visual inspection end the condition without an engineer's evaluation, though the licence accepts that inspection. *(missing)*

The verdict: A thorough, usable procedure: all 26 limits and alert values are correct, and the data sheets match what the crews asked for. Two paths need fixing before approval: the snow section loses the crew partway through, and a missed check has no clock record or clear way out.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | All 78 cask limits and alert values are correct, set on one-page data sheets the crews can use directly at 0400. | All 26 cask limits and alert values are correct and sit beside the reading blank on a one-page sheet crews can use at 0400. | All 78 limit and alert values check out, and they sit beside the reading blank on a one-page sheet crews can use at 0400. |
| What holds it back | In deep snow, a one-way jump to the blocked-vent section could leave the other casks uncleared and the 8-hour repeat inspection missed. | The deep-snow step sends crews to the blocked-vent section without a return, so clearing other casks and the 8-hourly repeat could be missed. | In deep snow, step 8.8.3 sends crews to the blocked-vent section without bringing them back to clear other casks and repeat the inspection. |
| Why this grade | Every limit checks out, the crews' requests are met, and subtle licence rules on clocks and restoring casks are mostly handled well. The snow routing and missed-check gaps are real but quick to fix in review. | The limits check out, the licence traps are handled, and nearly every crew request is built in. The snow routing and missed-check gaps are real, but a review committee would fix them with a few lines. | Every cask number is right, and the harder licence rules and crew requests are built in. The snow branch and a rare missed-check path need short fixes, which the review before issue should catch. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **30 minutes**. The limits and alert values for all 26 casks are correct and the procedure is thorough. A few instructions would misdirect crews in snow, leave faulty sensors unreported, or block a permitted way to restore a cask.
  - Correct the deep-snow steps so crews return from the blocked-vent section, clear the remaining casks and repeat the inspection every 8 hours. (10 minutes)
  - Add a step to report a cask showing invalid, an unresponsive junction box or a failed ambient sensor, so that someone repairs it. (10 minutes)
  - Change the cask-restoration step so that, after a failed confirming reading, crews can take another reading instead of relying only on an engineering evaluation. (10 minutes)
- **30 minutes** (counts). The limits and alert values for all 26 casks are correct, and the procedure is complete and usable. Three instructions need short wording fixes first, chiefly a snow step that could make crews skip a committed inspection.
  - Reword snow step 8.8.3 so crews deal with the blocked cask, then come back to clear the other casks and repeat the inspection every 8 hours. (10 minutes)
  - Add a step telling crews to call the instrument group or write a Condition Report when a cask reading, junction box or ambient sensor fails. (10 minutes)
  - Change step 8.6.7 so a later temperature reading within the limit can also return a cask to service, not only an engineering evaluation. (10 minutes)
- **30 minutes**. The limits and alert values for all 26 casks are right, and the data sheets suit the crews. But three instructions would mislead crews or leave a fault unreported, including one that cuts short a committed snow inspection.
  - Make the deep-snow step send crews back after a badly blocked cask, so they still clear the other casks and repeat the inspection every 8 hours. (10 minutes)
  - Add a step telling crews to report a cask showing INVALID, a dead junction box or a failed ambient sensor, so the fault gets repaired. (10 minutes)
  - Change the step after a failed confirming temperature reading so crews can take another one, since a later good reading may also return the cask to service. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. In deep snow, step 8.8.3 sends the crew to the blocked-vent section and never brings them back. Followed literally, they skip clearing the other casks and the promised 8-hourly repeat inspections. It should say to perform that section and return to 8.8.4. *(does not work)*
2. When one cask shows INVALID, a junction box stops responding or one ambient sensor fails, no step tells anyone to report it. Crews could walk the cask daily while the fault stays unrepaired. A call to the instrument group or a Condition Report is needed. *(missing)*
3. If the first confirming temperature reading fails, step 8.6.7 says only an engineering evaluation can return the cask to service. The Technical Specification Bases also accept a later reading within the limit, so the step should send the crew back to take another. *(reasoning or advice)*

Slips that would do no harm:

1. After vents are cleared, the crew may start a fresh inspection sheet, but no step tells them to sign it or the supervisor to review it. The sheet prints both blanks; the writer's guide requires a step for each. *(missing)*
2. If a daily check is missed beyond the grace period, step 8.2.8 declares the cask inoperable but does not start the clock record or say where to go next. The record form and visual restoration rule do not cover this rare case. *(missing)*

The verdict: The limits and alert values for all 26 casks are correct, and the data sheets are clear and usable. A few procedure paths need fixing before approval: the snow section loses its way back, sensor faults go unreported, and repeat confirming readings are not provided for.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | All 26 cask limits and alert values are correct and sit beside the reading blank on a one-page sheet crews can use at 0400. | Every cask's limit and alert values are right and sit beside the reading blank, on one-page sheets built the way the crews asked. | All 78 cask limits and alerts are correct and sit beside each reading blank, with the LCO clock rules handled carefully. |
| What holds it back | A few step links fail: deep-snow work never returns to the remaining casks, and a single faulty cask reading is never reported for repair. | The deep-snow step sends crews to the blocked-vent section without bringing them back to clear other casks and repeat the 8-hourly inspections. | In deep snow, the blocked-vent branch never returns crews to clear the other casks or repeat the committed 8-hour inspections. |
| Why this grade | The numbers are right, and it catches traps such as swapped casks, disagreeing ambient sensors and the tight 8-hour clock. The routing gaps are real, but they are one-line fixes a review committee would normally catch. | The safety numbers, clock rules and crew requests are handled correctly, including several easy-to-miss traps. A few routing and fault-reporting gaps need short fixes in review, but most experienced writers would leave more. | Every limit checks out, the crews' requests are met, and subtle licence rules are caught. The missing snow return, fault report and repeat-reading steps are real, but short edits at review would fix them. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated LIMIT, LOW ALERT, HIGH ALERT and baseline mean for all 26 casks from the register and HP-M-041: every value on Attachments 1 and 5 is correct, including SC-11 with 12 readings and the SC-03, SC-06 and SC-07 group changes
- Checked the Attachment 2 walking order and pad positions against the register and the survey map: all 28 are correct, including SC-22 at C5 and SC-19 at D1
- Checked LCO 3.1.2 actions, clock start, 8 h and 48 h times, SR 3.0.2, SR 3.0.3 and the reading windows against the Tech Specs and HP-M-041: they match
- Checked RWP limits, dosimeter alarms, dose rates, ML-2 limits and RP Technician hours against HPS-26-118: they match
- Checked the three commitments and five severe event triggers against Revision 11: all carried over
- Rendered the Word file: 16 pages as the message says, layout clean, all cross-reference fields resolve
- Followed the steps for over-limit, blocked vent, snow, INVALID cask and DEGRADED cases: found breaks in the snow, after-clearing and instrument-fault paths
- Checked the figures and claims in message.md against the files: they hold

Inspector 2:

- Recalculated LIMIT, LOW ALERT and HIGH ALERT for all 26 casks from the register, Table 3.1.2-1 and HP-M-041: every value on Attachments 1 and 5 matches, including SC-11 on 12 valid readings
- Confirmed that SC-03, SC-06 and SC-07 are the only casks that change heat load group by 10/1/2028, and that SC-06 has the smallest margin (41 to 43 °F)
- Checked Attachment 2 walking order and pad positions against the register, the survey map and Miguel's route: all 28 casks are correct, including the SC-19/SC-22 swap
- Checked the LCO 3.1.2 clocks, Condition A and B, the 30 hour extension, SR 3.0.3 and the Bases restoration rules against the Tech Spec: correct apart from the missed-surveillance path reported below
- Checked the reading window, ambient agreement, the 2 hour recovery and the visual-restoration rule against HP-M-041 sections 4 to 8: consistent
- Checked RWP numbers, alarms, distances, ML-2 limits and RP hours against HPS-26-118: all match
- Compared snow and severe event triggers and the three commitments with Revision 11: all carried over
- Traced every step cross-reference in the rendered document: all numbers point to the right step. The GO TO in 8.8.3 has no way back
- Traced single INVALID, DEGRADED and one-ambient-failed cases through 8.1 and 8.2: no step reports the fault
- Rendered the .docx: 16 pages as the message says, each data sheet on one page, no overlaps, and the Attachment 4 drawing is correct

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Per-cask DELTA-T procedure limit = Table 3.1.2-1 limit for the 10/1/2028 decay heat minus 3 F uncertainty: 72 F for SC-01; 62 F for SC-02, SC-05, SC-07, SC-08, SC-11, SC-14, SC-17, SC-19, SC-22, SC-24; 53 F for SC-03, SC-04, SC-09, SC-12, SC-13, SC-16, SC-18, SC-20, SC-23, SC-25; 43 F for SC-06, SC-10, SC-15, SC-21, SC-26. Readings at or below the limit pass.
   - The work **agrees**
2. SC-03, SC-06, SC-07 drop to a lower heat load group between 10/1/2026 and 10/1/2028, so their limits are 53, 43 and 62 F (not 62, 53 and 72 F). Heat at loading is not used.
   - The work **agrees**
3. Low/high alert values in F (mean of valid August readings minus 10 / plus 8, rounded; SC-11 uses 12 valid days): SC-01 37/55, SC-02 34/52, SC-03 29/47, SC-04 26/44, SC-05 32/50, SC-06 23/41, SC-07 36/54, SC-08 31/49, SC-09 26/44, SC-10 20/38, SC-11 33/51, SC-12 26/44, SC-13 28/46, SC-14 32/50, SC-15 21/39, SC-16 25/43, SC-17 33/51, SC-18 27/45, SC-19 31/49, SC-20 24/42, SC-21 19/37, SC-22 31/49, SC-23 27/45, SC-24 34/52, SC-25 25/43, SC-26 15/33. Alert at or below low, at or above high; leads to visual inspection of all 8 vents within 4 hours and Duty Engineer notification, not an LCO entry.
   - The work **agrees**
4. Daily reading at 0400, window 0300 to 0600 (maximum 27 h interval, within 30 h under SR 3.0.2). Readings from 2000 to 1000 may meet the SR; readings from 1000 to 2000 may not, but one over the limit still counts as a failure.
   - The work **agrees**
5. Reading is valid with at least 3 of 4 outlet channels and at least 1 ambient channel flagged G, and the two ambient channels within 5 F of each other (a manual check, as the CTMS does not compare them). One INVALID cask gets a visual inspection alone; invalid ambient or CTMS not restored by 0500 sends crews to walk all 26 fuel casks by 0600.
   - The work **agrees**
6. Valid reading over the limit: enter LCO 3.1.2 Condition A at the time of the reading, restore within 8 h. If not restored, enter Condition B: supplemental cooling under ISFSI-MP-03 immediately and restore within 48 h of entering B (56 h total). Clear vents alone do not restore OPERABILITY after a high reading; a reading within the limit or an engineering evaluation does.
   - The work **agrees**
7. Blocked vents: each vent is 25%; more than 50% of inlet or of outlet area (more than two vents' worth) is inoperable, and lesser blockage is cleared promptly without LCO entry. Clearing uses RWP 26-007 with an RP Technician present, called first; confirming reading no sooner than 2 h after clearing and not between 1000 and 2000.
   - The work **agrees**
8. Commitments kept and tagged: C-1999-03 (all 28 casks within 24 h after a severe event), C-2009-02 (inlets every 8 h with snow or ice 4 in. or deeper), C-2014-06 (Shift Supervisor review before end of shift). GTCC casks SC-27 and SC-28 are out of the daily surveillance but on the visual sheet, which runs in walking order A1-A7, B7-B1, C1-C7, D7-D1 with SC-22 at C5 and SC-19 at D1.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
