# Code dialysis sessions for hypotension endpoint

[All jobs](../../../README.md) › [Management](../../README.md) › [Clinical Research Coordinators](../README.md) › everyday assignment for O\*NET task 15609

> **O\*NET task:** Code, evaluate, or interpret collected study data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read blood pressures and nursing notes for 144 dialysis sessions, code each for low blood pressure events under the study manual, and summarize results by subject. |
|:---|:---|
| Employer (invented) | Trihaven Kidney Care, Clinical Research Services, Columbus, OH |
| To hand over | Excel workbook |
| Time a person needs from scratch | **13 hours** (three estimates: 13, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janet OBrien, Clinical Affairs, Calloway Renal Systems, Inc.  
> **To:** Ruth Cooper, Clinical Research Coordinator, TKC Clinical Research Services, Columbus <ruth.cooper@trihavenkidney.com>  
> **Date:** Tuesday, February 10, 2026, 8:12 AM  
> **Subject:** STEADY-HD (CRS-BV-104), Cohort 2 session coding, due February 19
>
> Ruth,
>
> Your Cohort 2 extract came through on Friday and passed our completeness check. Please now code it for intradialytic hypotension.
>
> I need form CRS-BV104-F07 completed for all 12 subjects and all 144 scheduled sessions, in the Excel file attached:
>
> 1. **Session_Coding.** One finished row per scheduled session, including sessions that were not run.
> 2. **Subject_Summary.** All 12 subjects, the Cohort 2 row and the response class counts.
>
> Code to version 2.1 of the Endpoint Coding Manual, attached. Version 2.0 is superseded. Read the nursing notes for every session. Do not code from the blood pressures alone.
>
> Please be strict about three things:
>
> - The rationale line must be filled in wherever section 10 asks for it, and it must cite the time you relied on. I returned eleven rows in Cohort 1 for "see notes."
> - Use only the codes on the Code_List tab.
> - Do not rename, reorder or add columns or tabs. Our statistician loads the file by position.
>
> Save it as STEADY-HD_C2_F07_coded.xlsx and return that one file by end of day Thursday, February 19. The numbers go to our safety review committee the next morning, so I will be checking rows against the extract when it arrives.
>
> Regards,
>
> Janet OBrien  
> Clinical Affairs Manager  
> Calloway Renal Systems, Inc., Minneapolis, MN
>
> Attachments:
> - STEADY-HD_C2_treatment_extract_2026-02-06.xlsx
> - CRS-BV104-CM_Endpoint_Coding_Manual_v2.1.pdf
> - CRS-BV104-F07_Coding_Sheet_Cohort2.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CRS-BV104-CM\_Endpoint\_Coding\_Manual\_v2.1.pdf](inputs/CRS-BV104-CM_Endpoint_Coding_Manual_v2.1.pdf) · PDF, 11 KB
- [CRS-BV104-F07\_Coding\_Sheet\_Cohort2.xlsx](inputs/CRS-BV104-F07_Coding_Sheet_Cohort2.xlsx) · Excel workbook, 18 KB
- [STEADY-HD\_C2\_treatment\_extract\_2026-02-06.xlsx](inputs/STEADY-HD_C2_treatment_extract_2026-02-06.xlsx) · Excel workbook, 126 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [STEADY-HD\_C2\_F07\_coded.xlsx](output/STEADY-HD_C2_F07_coded.xlsx) · Excel workbook, 27 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Janet,
>
> Form F07 for Cohort 2 is complete: all 144 sessions, all 12 subjects, the Cohort 2 row and the class counts. I coded to manual v2.1 and read the nursing notes for every session. Tabs, columns and row order are unchanged.
>
> **Status:** 137 sessions are evaluable, 2 were run but not evaluable (205-B2, 211-G5), and 5 were not run (202-G3, 206-B5, 209-G3, G4 and G5).
>
> | Cohort 2 | Baseline | Guided |
> |---|---|---|
> | Evaluable sessions | 70 | 67 |
> | IDH-N | 22 (31.4%) | 9 (13.4%) |
> | IDH-S | 28 (40.0%) | 14 (20.9%) |
> | Grade 3 | 5 | 0 |
>
> The change in IDH-S rate is -47.8%. Response classes are RES 5, NR 4, WOR 1 (STD-207), NBE 1 (STD-208) and NC 1 (STD-209, only 3 guided evaluable sessions).
>
> **Rows you may question when checking**
> - **206-B4:** only 95 of 210 minutes were delivered, but it is evaluable because IDH was met before it ended.
> - **202-G6:** dizzy with a 25 mmHg fall, but only the controller lowered UF, so IDH-S is 0.
> - **203-B6 and 206-G6:** one faulty reading is excluded in each (78 and 71).
> - **203-G6 and 211-B1:** there are two pre-HD readings, and I used the later one (174 and 158).
> - **206-G5:** the UF rate shows 13.0 with the flag at 1, because the unrounded rate is 13.05.
> - **210-G3:** this is a make-up session run January 24, before the next scheduled session, so it counts.
> - **208-B2 and 210-B6:** nausea that predated treatment and dizziness after treatment are not coded. Section 10 asks for no rationale there, so it is blank.
>
> **My conventions, where the manual is silent**
> - Saline is blank, not 0, where no bolus was coded.
> - Multiple codes follow Code_List order, separated by a semicolon with no space.
>
> **To complete or confirm**
> 1. "Coded by" and "Date coded" are blank for the responsible coder to fill in.
> 2. Please confirm before the committee meets that safety reports exist for three events: 204-B4 (loss of consciousness), 206-B4 (ED transfer and hospital stay) and STD-209's pneumonia admission. F07 has no field for these, and the files I had don't show whether they were reported.
> 3. In 209-B1, epoetin is charted twice (06:42 and 07:39). It doesn't affect the coding, but the site should check it.
>
> The file is output/STEADY-HD_C2_F07_coded.xlsx.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 1 minute | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 minute**. All 144 sessions and the subject totals agree with the treatment records and the coding manual, and explanations cite times as asked. Only the coder's name and date are missing, which a clinical study form needs before it goes out.
  - Fill in the blank "Coded by" and "Date coded" boxes at the top of the session sheet, so the form shows who coded it and when. (1 minute)
- **1 minute** (counts). All 144 sessions and the summary figures agree with the clinic records and the coding rules, and the form's layout is unchanged. Only the coder's name and the date are missing, which a trial record needs.
  - Fill in the blank "Coded by" and "Date coded" boxes at the top of the session sheet, so the trial form shows who coded it and when. (1 minute)
- **2 minutes**. All 144 sessions and 12 patient summaries are filled in. The readings, notes and rates I checked against the clinic records agree with the manual. Only the coder's name and date are missing from the form.
  - Fill in the blank "Coded by" and "Date coded" boxes at the top of the session sheet, so the form shows who coded it and when. (2 minutes)

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Coded by" and "Date coded" boxes at the top of the session sheet are still blank. A completed form should name the coder and give the date, so Ruth Cooper must fill both in before sending it. *(missing)*

The verdict: All 144 sessions and the 12-subject summary are coded correctly against the treatment records and the manual, with clear, time-cited reasons and the form's layout unchanged. The only gap is that the coder's name and coding date are blank.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 144 sessions are coded correctly against the manual, including the tricky notes, with short rationales citing the exact reading and note times. | All 144 sessions are coded correctly to manual version 2.1, including the tricky nursing-note cases, with a timed rationale wherever one is required. | All 144 sessions are coded correctly to the manual, including the tricky ones, with short rationales that cite the exact time relied on. |
| What holds it back | The "Coded by" and "Date coded" boxes are blank, so Ruth must fill them in before sending. | The "Coded by" and "Date coded" boxes are blank, so Ruth must complete them before returning the form. | The "Coded by" and "Date coded" boxes are blank, so Ruth must complete them before returning the form. |
| Why this grade | I recomputed the measurements and read the nursing notes for every session and found no coding errors. Most coordinators hand-coding 144 sessions would miss a few traps. Only the name and date boxes are unfilled. | Hand-coding 144 sessions usually leaves several errors. My checks against the source records found none, the totals are consistent, and the form layout is unchanged. Only the coder's name and date are missing. | Most people hand-coding 144 sessions would miss a few traps, such as automatic pump changes or faulty readings. This has no coding errors, correct totals and checkable reasons. Only the coder's name and date are missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 144 sessions match the blood pressures and nursing notes under the manual's rules. The totals add up, explanations cite times, and the form layout is unchanged. The blank coder name and date are a flagged signing formality.
- **Nothing** (counts). All 144 sessions match the blood pressures, nursing notes and coding rules. Totals and response classes add up, required explanations cite times, and the layout is unchanged. Only the coder's name and date are blank, openly left for signing.
- **Nothing**. All 144 sessions match the blood pressure records and nursing notes under the current manual. The totals add up, the layout is unchanged and required explanations cite times. Only the coder's name and date are blank, and that is flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 144 treatment sessions are coded correctly against the manual, and the subject and cohort totals follow from them. Explanations cite real charted times, the form's layout is intact, and the message flags the points to confirm. Nothing wrong was found.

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
| What it does best | All 144 sessions are coded correctly against the manual, including the trap cases, with short rationales that cite the exact reading and note times. | All 144 sessions are coded correctly against the manual and nursing notes, with specific, timed rationales wherever the manual requires them. | All 144 sessions are coded correctly against the manual, including the traps, and every required rationale cites a specific time. |
| What holds it back | The "Coded by" and "Date coded" fields are left blank, so the form still needs a sign-off before it is formally complete. | The "Coded by" and "Date coded" fields are left blank, so the form needs a sign-off before filing. | "Coded by" and "Date coded" are left blank, so the form still needs someone to complete it before filing. |
| Why this grade | I checked the rows against the source records and found no coding errors across 144 sessions. Most professionals would slip on a few. The message also flags the judgment calls and possible unreported safety events. | Readings, rates and codes matched the source records when rechecked, including the deliberate traps. The form layout is untouched, and the message flags debatable rows and possible unreported safety events. Most professionals would slip on several rows. | I rechecked the readings, rates and notes against the source records and found no errors. Most professionals would slip on a few of 144 rows. The message also flags the tricky rows and possible safety reports. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed pre-HD SBP, valid and excluded reading counts, nadir and max fall for all 139 sessions that were run: every value matched.
- Recomputed UF rate and the >13 flag for all 139 run sessions, including 206-G5 (13.049, flag 1): every value matched.
- Checked IDH-N with the 90/100 limit by pre-HD SBP for every evaluable row: all matched.
- Read the nursing notes for every session against symptom codes, intervention codes, saline volumes and IDH-S: no miscoded row found. This included controller-only UF cuts, a circuit flush, a restroom pause, OT symptoms, and pre- and post-treatment symptoms.
- Checked session status: 137 EV, 2 NE (205-B2, 211-G5), 5 MS. 206-B4 is correctly EV, and the 210-G3 make-up is dated January 24.
- Checked severity grades, including the five grade 3 rows (201-B4, 204-B4, 206-B4, 209-B5, 212-B5), and the time of first IDH reading: all correct.
- Checked that a rationale is present exactly where section 10 requires it, and that cited times and values match the extract: no gaps or errors.
- Rebuilt Subject\_Summary, the Cohort 2 row (70/22/28/5 and 67/9/14/0, change -47.8%) and the response classes (RES 5, NR 4, WOR 1, NBE 1, NC 1): all matched.
- Compared the file with the blank F07: tabs, headers, row order, number formats, validations and frozen panes are unchanged, and only listed codes are used.
- Checked the claims in the message against the extract, including the row notes, the 209-B1 duplicate epoetin entry and the safety events: all true.

Inspector 2:

- Read all 144 sessions' treatment summary, flowsheet and nursing notes against the submitted row: status, symptom codes, intervention codes and saline volumes all agree with manual v2.1
- Recalculated pre-HD SBP, valid and excluded reading counts, nadir and max fall for every session run: no differences
- Re-derived IDH-N with the 90/100 limit, and IDH-S with the 15-minute window and the controller, flush, access and OT exclusions: no differences
- Checked severity grades and time of first IDH reading. The five grade 3 sessions (201-B4, 204-B4, 206-B4, 209-B5, 212-B5) are supported. 207-B3 at 09:37 is right because the 09:06 fall of 20 has no symptom within 15 minutes
- Recalculated UF rate and the >13 flag for all 139 sessions run, including 206-G5 (13.049, shown as 13.0, flag 1): all match
- Checked the edge cases: 206-B4 is EV through IDH, 205-B2 and 211-G5 are NE, there are five MS rows, 210-G3 is a make-up session, 203-G6 and 211-B1 have two PRE readings, 203-B6 and 206-G6 have an excluded reading, 208-B2 has pre-existing nausea, 210-B6 has post-treatment dizziness: all handled correctly
- Checked that a rationale is present exactly where section 10 requires it, and that every time cited exists in the flowsheet or notes: all pass
- Rebuilt Subject\_Summary: counts, rates, changes, response classes, the Cohort 2 row (70/22/28/5 and 67/9/14/0, -47.8%) and class counts (5/4/1/1/1) all match
- Compared the workbook with the blank form: tabs, columns, row order, pre-filled cells, dropdowns and number formats are unchanged, and only Code\_List codes are used
- Checked the figures and flagged items in the message against the files, including the duplicate epoetin entry in 209-B1 and the three safety events: all true

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Session status: 137 EV (70 baseline, 67 guided), 2 NE (205-B2 stopped at 40 min for infiltration; 211-G5 stopped at 70 min for machine fault), 5 MS (202-G3, 206-B5, 209-G3, 209-G4, 209-G5). 206-B4 ran only 95 of 210 min but is EV because IDH occurred before it ended; 210-G3 is a make-up run 2026-01-24 and is EV.
   - The work **agrees**
2. IDH-S (primary) is met in 42 sessions, 28 baseline and 14 guided: 201-B1, 201-B2, 201-B4, 201-B6, 201-G3, 202-B1, 202-B4, 202-B5, 202-G4, 203-B2, 203-B4, 203-G1, 203-G3, 204-B2, 204-B4, 205-B3, 205-G2, 206-B1, 206-B2, 206-B4, 206-B6, 206-G1, 206-G4, 207-B3, 207-G2, 207-G4, 209-B1, 209-B3, 209-B5, 209-G2, 210-B1, 210-B2, 210-B4, 210-G1, 210-G5, 211-B2, 211-B4, 211-G3, 212-B1, 212-B3, 212-B5, 212-G3. Each has SBP at least 20 below pre-HD with a qualifying symptom and staff intervention within 15 minutes.
   - The work **agrees**
3. IDH-N is met in 31 sessions, 22 baseline and 9 guided: 201-B2, 201-B4, 201-B5, 202-B1, 202-B2, 202-B4, 202-G2, 203-B1, 203-B2, 203-G1, 203-G5, 204-B4, 205-B5, 206-B1, 206-B3, 206-B4, 206-G3, 206-G4, 207-G2, 208-B4, 209-B1, 209-B4, 209-B5, 210-B2, 210-G4, 210-G5, 211-B4, 212-B1, 212-B2, 212-B5, 212-G2. Limit is below 90, or below 100 when pre-HD SBP is 160 or higher (so 203-B3, pre 156 and nadir 96, is not met).
   - The work **agrees**
4. Cohort 2 pooled IDH-S rate: baseline 28/70 = 40.0%, guided 14/67 = 20.9%, change -47.8%. Pooled IDH-N rate: 22/70 = 31.4% and 9/67 = 13.4%.
   - The work **agrees**
5. Response class and change in IDH-S rate: RES (5) 201 -75.0%, 202 -60.0%, 204 -100.0%, 206 -58.3%, 212 -66.7%; NR (4) 203 0.0%, 205 -16.7%, 210 -33.3%, 211 -40.0%; WOR (1) 207 +100.0%; NBE (1) 208 blank; NC (1) 209 blank, only 3 evaluable guided sessions.
   - The work **agrees**
6. Severity: grade 3 in 5 sessions, all baseline: 201-B4, 209-B5 and 212-B5 (ended over 15 min early because of the event), 204-B4 (loss of consciousness), 206-B4 (ended early, ED transfer). Grade 2 in 37, grade 1 in 13 (201-B5, 202-B2, 202-G2, 203-B1, 203-G5, 205-B5, 206-B3, 206-G3, 208-B4, 209-B4, 210-G4, 212-B2, 212-G2), grade 0 in the other 82 evaluable sessions.
   - The work **agrees**
7. Not IDH-S despite a symptom, action or low value: 201-G5, 207-B5, 211-B6 (cramp and intervention with fall under 20), 205-G4 (cramp, no fall or intervention), 202-G6 (dizzy, automatic controller change only), 202-B6, 204-G2, 208-G5 (OT complaints), 208-B2 (nausea predates treatment), 204-G5 (circuit flush), 210-B6 (dizzy after treatment). One reading each is excluded as faulty in 203-B6 (78) and 206-G6 (71).
   - The work **agrees**
8. UF rate above 13 mL/kg/h in 11 sessions, from UF removed / delivered hours / post-HD weight: 202-G4, 204-G1, 205-G4, 206-G4, 206-G5, 208-B1, 208-G1, 208-G4, 212-B4, 212-G1, 212-G4 (206-G5 rounds to 13.0 but is flagged on the unrounded value). Saline coded totals 3,700 mL baseline and 1,200 mL guided.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
