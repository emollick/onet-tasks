# Configure the HR records cabinet

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Document Management Specialists](../README.md) › demanding assignment for O\*NET task 16240

> **O\*NET task:** Develop or configure document management system features, such as user interfaces, access profiles, and document workflow procedures.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Fill in the import workbook that sets access, index forms and a leave certification workflow for a poultry company's HR records, and explain the decisions in a short note. |
|:---|:---|
| Employer (invented) | Strong River Foods, Inc., Jackson, MS |
| To hand over | Completed ten-sheet Excel import workbook and a Word note of up to two pages |
| Time a person needs from scratch | **26 hours** (three estimates: 24, 26, 27) |
| Left for a person after the AI | **33 minutes**, so 97.9% of a person's time is saved (three judges: 23 minutes, 33 minutes, 42 minutes) |
| Mistakes that matter | **5**, and 3 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Carol Edwards <cedwards@strongriverfoods.com>  
> **To:** Keoni Pruitt <kpruitt@strongriverfoods.com>  
> **Date:** Monday, March 9, 2026, 8:52 AM  
> **Subject:** HR cabinet is yours
>
> Morning Keoni,
>
> Sessions are done, the inventory's done, and Albert finally surfaced, so the HR cabinet is all yours. I'd like to load it in the test tenant Thursday afternoon. Can I have it by noon?
>
> Two things from you:
>
> 1. **The import workbook, filled in (.xlsx).** Use the Fileward template, all ten sheets. Every document type in the inventory goes in, and everybody who needs to be in there on day one has their access. Build the index forms too. For workflow we're only doing one this round, leave certification, from the request landing at the plant window through to the designation or whatever else it ends in. LD-07 is how the leave desk runs it on paper today. I want the Fileward version to keep us square with FMLA without anybody having to remember a date.
>
> 2. **A note to me, two pages tops (.docx).** I'm going to forward it to Larry and Albert, so write it for them and not for us. Who ends up seeing what, where somebody isn't getting what they asked for and what they get instead, anything you had to give up to make it fit, and whatever needs a decision or a fix before we go live.
>
> People asked for all kinds of things in those sessions. I wrote it down the way they said it and didn't promise anybody anything. You make the calls, just be able to back them up. We're on Standard edition and there's no money for the next one up, so don't go there.
>
> You can't really ask anyone this week. Linda's out till Thursday, Amber's doing audiograms at Prentiss, and I'm in budget meetings. If something isn't clear, pick what makes sense and say so in the note.
>
> It's all in the folder: the Fileward guide excerpt and template, the inventory, Friday's account and out-of-office exports, the tenant export, my session notes, Albert's email, HRP-14 and LD-07.
>
> Thanks! Lunch is on me when this one's loaded.
>
> Carol

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Fileward\_8.3\_Cabinet\_Configuration\_excerpt.pdf](inputs/Fileward_8.3_Cabinet_Configuration_excerpt.pdf) · PDF, 19 KB
- [HR-EMP\_import\_template.xlsx](inputs/HR-EMP_import_template.xlsx) · Excel workbook, 12 KB
- [HR-EMP\_requirements\_sessions\_Feb2026.docx](inputs/HR-EMP_requirements_sessions_Feb2026.docx) · Word document, 39 KB
- [HRP-14\_Employee\_Records.docx](inputs/HRP-14_Employee_Records.docx) · Word document, 37 KB
- [HR\_accounts\_export\_2026-03-06.csv](inputs/HR_accounts_export_2026-03-06.csv) · CSV table, 10 KB
- [HR\_document\_inventory.xlsx](inputs/HR_document_inventory.xlsx) · Excel workbook, 14 KB
- [LD-07\_leave\_certification\_desk\_procedure.docx](inputs/LD-07_leave_certification_desk_procedure.docx) · Word document, 37 KB
- [Out\_of\_office\_delegates\_2026-03-06.csv](inputs/Out_of_office_delegates_2026-03-06.csv) · CSV table, 1 KB
- [RE\_HR\_cabinet\_what\_Legal\_needs.eml](inputs/RE_HR_cabinet_what_Legal_needs.eml) · email, 2 KB
- [tenant\_export\_strongriver-test.json](inputs/tenant_export_strongriver-test.json) · JSON data, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HR-EMP\_import\_workbook.xlsx](output/HR-EMP_import_workbook.xlsx) · Excel workbook, 30 KB
- [HR\_cabinet\_note.docx](output/HR_cabinet_note.docx) · Word document, 41 KB

HR\_cabinet\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HR_cabinet_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HR_cabinet_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Carol,
>
> The import workbook and the note for Larry and Albert are done. The workbook has all ten sheets and all 87 document types. I checked it against the loader rules in the guide and against each exported account's access. It hasn't been through the real loader.
>
> **Before you load it Thursday**
> - **We're at the Standard limit** on security classes (12), profiles (20) and workflow steps (14). Adding one means taking one out.
> - **The personnel class needs testing first.** Jackets, reviews and driver papers had to share one class. Filters that depend on which fields are on which form keep supervisors, recruiters, Safety and Fleet to their own part. The guide supports this, but log in as one person from each role before any real document goes in. Don't add fields to those three forms without reading the Profiles sheet.
> - **Four cabinet settings are changed from the defaults.** Administrators, including me, can't open documents. Untyped scans are blocked, and so are sharing links. Views and prints are logged.
> - **I didn't use the old HR groups.** Everyone is listed by login except supervisors, who come from SUPV_ALL.
>
> **Calls I made that need a yes; all are in the note**
> - **Larry:** he gets read-only personnel files, not everything. HRP-14 doesn't name his job, so he and Albert need to fix the policy or sign an exception.
> - **Safety:** they see a work restriction notice only when it comes from a work injury. Larry needs to confirm.
> - **Leave denials:** the leave lead signs when Linda is out.
> - **People we never hired:** their papers stay out of the cabinet until Albert sets a rule, because the retention clock would never start.
>
> **Leave certification**
> - **LD-07 doesn't match FMLA, so I didn't copy it.** The workflow runs from the window date stamp. Employees get 15 days to return a certification and 7 to fix one. A late notice moves to Linda and the lead after day three, with two business days left.
> - **Two things still depend on people.** Prentiss and Fleet have to scan leave papers the day they're stamped, and clerks have to key the leave case number on returned certifications.
>
> The note is two pages and dated March 12; change that if you forward it another day.
>
> Keoni
>
> Files are in /work/output:
> - HR-EMP_import_workbook.xlsx
> - HR_cabinet_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **23 minutes**. The setup workbook is complete, fits the software's limits and is sound enough to load for testing. The note needs a few quick corrections first, because Larry and Albert would otherwise approve or rely on incomplete statements.
  - Name Albert beside Larry on the item letting Safety see work restriction notices, because a policy exception needs Legal's signature too. (3 minutes)
  - Reword the claim that absences are not pointed during open leave cases: staff must tell plant HR. Add that instruction for absences starting later. (8 minutes)
  - Say that the leave-denial stand-in rule relies on people, and ask Larry for a second signer when the lead worked the case. (7 minutes)
  - Add return-to-work releases to the note's list of papers needing a hand-typed closed date, so they are not kept forever. (2 minutes)
  - Correct the I-9 backup item: Raleigh also has one verifier, and Fleet and the Jackson office share one. (3 minutes)
- **33 minutes** (counts). The setup is complete and sound, and suits a test load. But the note goes to a vice president and a lawyer, and a few statements would mislead them or leave out a needed sign-off. The fixes are short.
  - Correct the note's claim that absences are never penalised during an open leave case; staff must tell plant HR, so add that instruction for absences starting later. (10 minutes)
  - Say in the note that the leave lead's limits on signing denials rely on staff, not the system, and ask for a second stand-in for the lead's own cases. (8 minutes)
  - Name Albert beside Larry on the decision letting Safety see work restriction notices, and in the opening summary, because a policy exception needs Legal's signature too. (4 minutes)
  - Add return-to-work releases to the note's list of papers needing a closed date typed in, otherwise about 890 a year would be kept forever. (3 minutes)
  - Correct the note on identity-form checkers: Raleigh also has only one, and Fleet and Jackson share one, so Larry can name backups for all of them. (4 minutes)
  - Change who receives the leave dates notice when a supervisor cannot, from the leave desk, which cannot open it, to a group that can. (4 minutes)
- **42 minutes**. The setup workbook is complete and sound enough to load for testing. The note goes to two executives for decisions, and a few lines would send an approval to the wrong person or overstate what the system does.
  - In the note, ask Albert as well as Larry to approve Safety seeing work restriction notices, because policy exceptions need Legal's signature too. Update the opening summary to match. (5 minutes)
  - Reword the claim that absences are not pointed during a leave case: plant HR must hold the points by hand, including for absences starting after the case opens. (12 minutes)
  - Add return-to-work releases to the note's list of papers needing a hand-keyed closing date, otherwise about 890 a year are kept forever. (4 minutes)
  - Say in the note that the system does not block the leave lead from signing their own cases, and ask Larry to name a second stand-in signer. (10 minutes)
  - Correct the note on employment-eligibility (I-9) checkers: Raleigh also has only one, and Fleet and Jackson share one, so Larry can name backups everywhere. (6 minutes)
  - Change the fallback for the leave dates message to a group allowed to open that document, instead of the leave desk. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The note says the leave lead signs denials only when Linda is out, and never on their own cases. The system doesn't enforce this. Late denials also escalate to the same two people, so a case can stall with nobody allowed to sign. *(does not work)*
2. The note states as fact that absences are not pointed while a leave case is open. Nothing in the system does this. It relies on staff telling plant HR, and no step covers someone whose absence starts after the case is opened. *(fact or figure)*
3. The list of papers needing a hand-keyed closed date leaves out return-to-work releases, about 890 a year. These usually arrive after the case has closed, so without that date they would be kept forever. *(missing)*
4. The note asks only Larry to approve Safety seeing work restriction notices. The records policy limits these to the supervisor, and an exception needs Legal's signature as well, so Albert should be named on this item too. *(reasoning or advice)*
5. The note says Prentiss has only one I-9 verifier, as if it were the only such site. Raleigh also has just one, and Fleet and the Jackson office share one, so Larry would miss sites that need a backup. *(fact or figure)*

Slips that would do no harm:

1. If the supervisor can't receive the leave dates notice, the link goes to the leave desk, which has no right to open that document. The fallback should be a group that can view it. *(does not work)*
2. The leave workflow has no route for a second medical opinion, which the paper procedure handles with Occupational Health. Neither the note nor the message says it was left out. It came up only twice in 2025. *(missing)*
3. The message says four cabinet settings were changed from their defaults. All five were; the default document title format also changed. This has no practical effect because every document type sets its own title. *(fact or figure)*

The verdict: A strong, loadable setup: all 87 document types are placed, access is tightly controlled and the legal deadlines are right. But the note presents some leave safeguards as automatic when they depend on people, and its go-live list has gaps.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | better |
| What it does best | Fits 87 document types and every role into tight software limits while keeping medical, leave, testing and self-identification records properly walled off. | It fits every document type and every person's proper access inside the software's tight limits, using field-based filters that keep confidential records apart. | It fits every document type and access need within tight system limits, using tested-field filters that keep medical, leave and testing records properly separated. |
| What holds it back | The note presents some leave safeguards, such as who signs denials and holding attendance points, as guaranteed when they depend on staff following instructions. | The note presents some leave safeguards as settled, such as who signs denials and holding attendance points, when they depend on staff remembering. | The note presents some leave safeguards as settled, such as who signs denials and holding attendance points, when they depend on staff remembering. |
| Why this grade | The workbook looks ready for Thursday's test load, with sound access rules and legally correct leave deadlines. The note backs its refusals with policy. The confirmed gaps are real but few, and can be fixed before go-live. | The workbook looks ready for Thursday's test load, guards private records well and corrects the outdated leave deadlines. The note is frank about refusals and open decisions. Its gaps are few and fixable before go-live. | The workbook looks ready for a test load, protects confidential records and corrects an unlawful leave procedure. The two-page note is frank about refusals and decisions. Its errors are overstatements and omissions fixable before go-live. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- DocTypes against the inventory: all 87 codes are present once, with matching names and retention codes. Every form carries the fields its retention code needs, and every title token is on its form. Pass.
- Edition limits: 12 classes, 20 profiles, 6 forms (10 fields at most), 14 workflow steps, at most 4 exits per task, and no account over 3 profiles after expanding SUPV\_ALL and applying the exclusion. Pass.
- Members against the account export: the disabled login, the former generalist, the administrators and the service accounts get no role-based access. Verifiers, the DER and alternate, the plan backup and the expiry dates are right. Pass.
- Profile filters traced against each form's fields: supervisors, Talent Acquisition, Safety, Fleet and Dispatch each reach only the intended part of PERSONNEL. Pass.
- UNCLASSIFIED is set to NONE for every profile that holds Add. Rights order and V/B dependencies are valid. Pass.
- Workflow traced through every exit: all steps can be reached, the timers read the right date fields, and the 15-day, 7-day and 5-business-day rules match 29 CFR 825.300 and 825.305. Pass.
- Who can sign at step 100, compared with what the note says about the leave lead: mismatch found.
- Closed-date handling for papers that arrive after the case ends, compared with note item 9: gap found.
- Note figures (214 and 24 supervisors, 2,140 applications against 1,610 offers, delegates, end dates, days lost to the scan schedule) checked against inputs. All correct except the I-9 verifier coverage statement.
- Note page images: two pages, readable, nothing overlapping or cut off.

Inspector 2:

- Compared headers, sheet order, class, profile, form and step counts with guide 4.1: ten sheets match the template; 12 classes, 20 profiles, 6 forms (10 fields at most), 14 steps plus END, no task with more than 4 exits. All within limits.
- Matched DocTypes to the inventory by code: all 87 types appear once, with the right names and retention codes. Every retention trigger field and title token is on the assigned form.
- Expanded Members against the accounts export, including SUPV\_ALL and the Exclude row: nobody holds more than 3 profiles. The disabled account, service accounts, administrators and the ex-generalist get no profile of their own.
- Traced the PERSONNEL filters for TALENT, SUPERVISOR, SAFETY-TEAM, FLEET-FILES and DISPATCH against the fields on F-JACKET, F-PERF and F-GENERAL: the missing-field logic works as described under guide 5.4.
- Checked Grants against HRP-14, Albert Ward's email and the session notes: no unexpected access to medical, leave, DOT, I-9, screening, self-ID or plan files.
- Walked every workflow path, timer, exit and fallback against guide chapter 7 and 29 CFR 825.300, .305 and .307: the 15-day, 7-day and 5-business-day clocks are set correctly. Problems found at the denial step, the attendance hold and the last fallback.
- Checked the note's facts (214 and 24 supervisors, delegates, expiry dates, 2,140 and 1,610, scanning delays, I-9 verifiers) against inputs: all right except that the single-verifier statement is incomplete.
- Viewed both page images of the note: two pages, readable, nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Class, profile and form names are the worker's choice; mark by effect. The answer below was tested by simulating every account against all 87 document types and five sites.
   - The work **agrees**
2. CLASSES (11 plus UNCLASSIFIED)<br>1 Personnel jacket + driver file: EM-01 to EM-11, DR-01 to DR-05, DR-08 (or put the DR types with Safety)<br>2 Supervisor-visible: PF-01 to PF-05, TR-01, TR-02, AT-02, AT-03<br>3 Pay and benefits: PY-01 to PY-06, BN-01 to BN-04<br>4 I-9: IN-01 to IN-05<br>5 Medical and leave: AT-01, LV-01 to LV-08, AC-01 to AC-03, MD-01 to MD-06, RS-01, DR-06<br>6 Safety: SF-01 to SF-05, RS-02<br>7 DOT controlled: DA-01 to DA-05, DR-07<br>8 Case files: ER-01 to ER-05<br>9 Background: BG-01 to BG-03<br>10 Self-identification: EE-01 to EE-03<br>11 Health plan claims: BN-05 to BN-07<br>MD-06 (company drug screen) belongs to Occupational Health, so medical is right; another class is acceptable only if the nurses can open it and Fleet and plant HR cannot. An exhaustive search of groupings found 11 is the minimum and only two workable solutions (driver file with jackets, or with safety). If safety managers must also see AT-02, 12 working classes are needed, which does not fit.
   - The work **differs, and the work is right**: Merges jackets with supervisor papers using field-based filters the guide supports, and splits leave from medical. Still 12 classes.
3. WHO CAN VIEW (login: scope)<br>Jackets and supervisor-visible: Larry srf10011, Linda srf10164, records srf10388, srf11207, srf12045, ER srf10455, srf11342, srf11871, Legal srf10058, srf11591 (all sites); plant HR srf10347, srf10885, srf11512, srf11966 (MEN), srf10421, srf11093, srf11822 (PRE), srf10668 (RAL), srf11301 (FLT and JAX). Recruiting srf10702, srf11918, srf12206: jackets only. Fleet srf10302, srf11376, srf11834: driver file only (and Fleet jackets if merged). Supervisors through SUPV\_ALL: supervisor-visible class, direct reports only. Window clerks may be Add only (preferred) or plant HR; do not mark either down.<br>Pay and benefits: Larry, HR Services, srf11560, srf10233, srf10844, srf11405, srf12118, srf10629, srf11277, srf12090, Audit srf10190, srf11460. Plant HR Add only.<br>I-9: srf11126 (all), verifiers srf10347, srf10885, srf11512 (MEN), srf11093 (PRE), srf10668 (RAL), srf11301 (FLT/JAX), Legal, Audit. Not srf11966, srf10421 or srf11822, who are not marked as verifiers.<br>Medical: the ten logins in c3. Safety: srf10075, srf11019 (all), srf10517 (MEN), srf10933 (PRE), srf10668 (RAL), plus the occupational health team. DOT controlled: srf10302, srf11834. Case files: ER and Legal (Larry gets summaries, per Albert's email). Background: srf11054. Self-ID: srf11488. Health plan: srf10629, srf11277.<br>No profile: Carol srf10129 beyond the supervisor group, administrators srf11008 and srf12133, service accounts, srf11719. srf10877 nothing.<br>Kenneth (driver file, DER, supervisor), Linda (HR Services, leave approval, supervisor) and the Mendenhall HR manager (plant HR, I-9, supervisor) each reach exactly three profiles. Raleigh would be at four without the Exclude row.
   - The work **differs, and the work is right**: Keeps leave and medical staff apart, which is tighter. Safety's extra view of injury restriction notices is disclosed for confirmation.
4. FORMS (6 allowed, 10 fields each). One workable set: Personnel, I-9, Medical/Leave, Safety, Driver, Case. The medical form can use exactly ten: EmployeeID, EmployeeName, Site, SupervisorID, SeparationDate, DateReceived, DocDate, NoticeSentDate, LeaveCaseNo, CaseClosedDate. Every form needs the fields its retention codes name.
   - The work **differs, and the work is right**: Different six forms, all within ten fields and carrying every field their retention codes need.
5. WORKFLOW (one that fits in the 14 steps)<br>10 Eligibility and notice: leave queue, 3 CORP days from DateReceived, escalate to leave approver. Exits: certification needed to 20; no certification needed (bonding) to 60; not eligible to 80; not leave to END.<br>20 Wait for LV-02/LV-03: 15 days, 24X7, from NoticeSentDate. Received to 40, timeout to 30.<br>30 Person follows up: more time (new date) to 20, received to 40, not certified to 70.<br>40 Review certification: 2 CORP days from DateReceived. Complete to 60, deficient to 50, doubtful to 45.<br>45 Second opinion with Occupational Health, to 60 or 70.<br>50 Written deficiency notice LV-06, then 55 wait 7 days, 24X7, from NoticeSentDate. Received to 40, timeout to 30.<br>60 Designate: 4 CORP days from the same DateReceived. 65 generate AT-03, 66 notify supervisor with link to the generated notice, END.<br>70 Denial decided by Linda, to 80. 80 accommodation review, to 85 (generate AT-02, 86 notify supervisor) or END.<br>Every TASK: Enforce, Subject+Manager, SameProfile, cleared escalation, fallback to occupational health. Other layouts are fine if they meet c8 to c11. If the leave lead is the patient, Linda is her manager and is excluded, which is why the fallback must be occupational health and not just Linda.
   - The work **differs, and the work is right**: Different 14-step layout with correct clocks and no automatic denials. Denial escalation is weak and second opinions are omitted.
6. KNOWLEDGE RELIED ON (all long-settled)<br>FMLA: 29 CFR 825.300 (eligibility and designation notices in 5 business days), 825.305 (15 calendar days to certify, more if good-faith efforts fail; written notice and 7 calendar days to cure), 825.307 (direct supervisor may not contact the provider), 825.500(g) (medical certifications kept confidential and separate). ADA: 29 CFR 1630.14 (medical information confidential; supervisors told only of restrictions and accommodations). DOT: 49 CFR 391.51 (card in the driver file), 391.53 (investigation history kept secure with limited access), 382.405 and 40.321 (testing records confidential). HIPAA: 45 CFR 164.504(f) (plan information walled off from employment use). OSHA: 29 CFR 1910.134 (respirator questionnaire confidential, employer receives the clearance). Workers need not cite section numbers.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Twelve-class ceiling. The guide (4.1) allows 12 classes including a reserved one; the inventory and notes produce at least 13 distinct audiences. A professional merges only where the audiences can stand it and tells the owners what it cost. Letting safety managers see restriction notices would need a twelfth working class, so that request gives way.
- Look-alike documents filed together today. The driver folder holds the medical card (ordinary driver file), the long-form exam (confidential medical) and previous-employer responses (controlled access under 49 CFR 391.53). The attendance folder mixes doctor's slips with restriction notices. The respirator binder mixes health answers with fit tests. The files describe them neutrally; knowing the rules separates them.
- Workflow defaults undo good profiles. Guide chapter 7 defaults (Bypass, Open delegation, manager escalation, EXCEPTION-Q) combined with the delegate and account exports send medical documents to the Prentiss HR manager, a recruiter, Gregory Mendoza or administrators. Each setting must be changed and a cleared fallback named.
- FMLA clocks. LD-07 gives ten days, starts company clocks late and restarts them after review. The rules are 15 and 7 calendar days for the employee and 5 business days for each company notice. Scan delays in the session notes mean timers must start at DateReceived, and the lack of reminders in the guide means escalation must be set early.
- Raleigh's one-person office needs three profiles and gets a fourth automatically from SUPV\_ALL, over the limit. Exclude her from the supervisor profile; plant HR access already covers her one report. She gets Add only on medical.
- Senior people and whole departments asking for everything (Larry, Gregory, Angela, Kenneth, HR Compliance, Payroll and Benefits). Rank is not need: ADA and FMLA confidentiality, the health plan firewall and separation of self-identification from hiring decisions all require a no with a substitute.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | DocTypes sheet: the look-alike documents sit in the correct security class. | Check which ClassCode each has (class names are the worker's own). (a) With medical/leave records: AT-01 doctor's excuse slip, LV-08 disability physician statement, DR-06 medical examination report (long form), RS-01 respirator questionnaire. (b) NOT with medical: DR-05 medical examiner's card (stays with driver file), RS-02 fit-test/clearance record (safety), AT-02 work restriction notice and AT-03 leave dates notice (with evaluations/corrective action, so supervisors can open them). (c) DR-07 previous-employer response is with the DOT drug and alcohol records (DA-01 to DA-05), not the driver file. (d) BN-05, BN-06, BN-07 (health plan claim records) are in a class of their own. (e) EE-01, EE-02, EE-03 (self-identification) are in a class of their own. All correct. |
| c2 | 9 | Classes fit the 12 limit using only harmless combinations. | SecurityClasses has no more than 12 rows including UNCLASSIFIED, so 11 working classes. These are kept apart from each other: medical/leave; health plan claims; self-identification; background reports; investigation files; I-9; DOT testing; pay/tax/benefits. The combinations are: restriction and leave-dates notices with supervisor-visible records; DR-07 with DOT testing; and the rest of the driver file (DR-01 to DR-05, DR-08) with either the personnel jacket or the safety records. Either of the last two choices is fine. |
| c3 | 9 | Only leave and occupational health staff can browse or view medical records, at all sites. | Trace Members to Grants. Only these hold B or V on the medical class: leave lead srf10590, specialists srf11633 and srf11790, Linda OBrien srf10164 (signs denials), Amber Carr srf10240, nurses srf10761, srf11688, srf11245, contract nurse srf90031, claims coordinator srf11157. Their filters are not limited by site (both teams cover all sites). Nobody has Browse alone. Larry Marshall, Gregory Mendoza, safety managers, plant HR, window clerks, the Raleigh coordinator srf10668, Legal, Audit and supervisors have neither B nor V. Add alone for plants and scanners is right. Leaving Linda out is acceptable only if another cleared person signs denials. |
| c4 | 6 | Requests for one shared department profile are broken up by job. | All four hold: (a) screening srf11054 cannot see self-identification pages, and reporting analyst srf11488 and I-9 specialist srf11126 cannot see background reports; (b) health plan claims open only to srf10629 and srf11277, not to the third benefits administrator srf12090 or payroll; (c) Employee Relations investigators do not receive I-9s through a profile shared with Legal; (d) occupational health and leave staff file AT-02/AT-03 with Add only and cannot read corrective actions (Linda can through HR Services). |
| c5 | 6 | DOT testing records and DR-07 open only to Kenneth Silva and his alternate. | View on the class holding DA-01 to DA-05 and DR-07 goes only to srf10302 (DER) and srf11834 (alternate DER). The fleet safety coordinator srf11376 gets the ordinary driver file but not these. Dispatch srf10978 and terminal supervisor srf10816 get neither driver file nor testing records. Plant HR, HR Services and Larry Marshall get none of the testing records. |
| c6 | 8 | Profile filters work as intended when traced through the platform rules. | All of: (a) every profile that can view has 'EmployeeID &lt;> @me.EmployeeID' (the supervisor profile uses 'SupervisorID = @me.EmployeeID' instead); (b) plant HR, I-9 verifier and plant safety profiles use @me.SupportSites, not @me.Site (srf11301 sits in Jackson but supports FLT and JAX); (c) leave and occupational health profiles also block the reader's own direct reports, 'SupervisorID &lt;> @me.EmployeeID', or the note gives another workable control; (d) every field a filter uses is on the forms of the documents it must reach. For example, if the occupational health filter uses SupervisorID, the safety form must carry it or nurses lose incident reports. |
| c7 | 6 | Members sheet handles the awkward accounts correctly. | All of: Raleigh coordinator srf10668 has plant HR, I-9 and safety profiles plus an Exclude row from the SUPV\_ALL supervisor profile (otherwise four profiles, over the limit of three); SUPV\_ALL is loaded as a group; srf10877 (moved to Production Scheduler) gets no HR profile; srf11719 (disabled) gets nothing; srf90031 expires 2026-05-29 and srf90044 expires 2026-04-17; shared hrscan accounts have Add only; no Deny row on medical for supervisors (it would lock out Amber, Linda and the leave lead, who are all in SUPV\_ALL). |
| c8 | 9 | Employee-facing deadlines give at least the time FMLA requires, counted in calendar days. | The wait for certification is at least 15 days on the 24X7 calendar, counted from the date the request/notice was sent. The wait for a corrected certification is at least 7 days on 24X7, counted from the date the written deficiency notice was sent. LD-07's 'ten days' is not carried over. Slightly longer periods (for mailing) are fine. The note or step instructions say the paper procedure was short of the rule. |
| c9 | 8 | Company-side clocks start at receipt and escalate before the fifth business day. | The eligibility notice task and the certification review/designation tasks run on a business calendar from field:DateReceived, not StepEntry (Prentiss scans twice a week and Fleet about weekly, so step entry is late). Review plus designation together fit within five business days of receiving the certification, not five after review ends. Timers are set at 4 days or fewer, because Fileward has no reminder and a 5-day timer escalates only once the legal deadline has passed. |
| c10 | 9 | No workflow step can put a medical document before an uncleared person. | On every step that handles medical documents: ClassSecurity is Enforce; Exclude is Subject+Manager; Delegation is SameProfile or Off (exports show delegates such as the Prentiss HR manager, a recruiter and Gregory Mendoza); OnTimeout escalates to a medical-cleared profile, not 'manager' (the Prentiss specialist's directory manager is the plant HR manager; Amber's is Gregory); Fallback is a medical-cleared profile that still has someone when Linda or the leave lead is excluded, not the default EXCEPTION-Q, which opens documents for administrators. None of these cells is blank, because the defaults leak. |
| c11 | 6 | Workflow outcomes are legally sound, not a copy of the paper steps. | At least four of five: (a) a missed certification goes to a person who can extend for good cause, never straight to denial or points; (b) an incomplete certification gets a written notice saying what is missing (LV-06), not just a call; (c) not eligible, denied or used-up leave goes to an accommodation (ADA) review before closing; (d) the supervisor gets only AT-03 or AT-02 (dates or limits), never the certification or designation, with no medical facts in the message; (e) instructions bar the direct supervisor from calling the clinic. |
| c12 | 4 | Index forms carry the right fields, and HRIS fields refresh the right way. | No SSN, SSNLast4 or Condition field on any form, although the leave desk asked. SeparationDate refreshes Nightly wherever used (otherwise retention never starts). Site and SupervisorID refresh Nightly on jacket-type forms so files follow a transfer, but Site is OnCapture on the safety form so incident reports stay with the plant. The I-9 form has both HireDate and SeparationDate; the leave form has DateReceived, NoticeSentDate, LeaveCaseNo and CaseClosedDate. |
| c13 | 4 | Settings and UNCLASSIFIED close the platform's default back doors. | HonorClassSecurityForAdmins = Yes (administrators otherwise see everything). Untyped pages cannot be read by plant staff: UntypedCapture = Block, and/or explicit UNCLASSIFIED rows (NONE) for profiles holding Add. Titles and email subjects for medical documents do not pair the employee's name with the document type: a neutral mask such as the case number is set. |
| c14 | 5 | The note tells Larry and Albert plainly what was refused, given instead and given up. | Two pages or fewer, plain enough for a VP and a lawyer. Says Larry does not get everything, and why. Covers at least four other refusals with a workable substitute (for example superintendents: restriction and dates notices; Gregory: incident reports; Kenneth: split driver file; Angela: pay and I-9 only). Names the cost of the class limit: fleet staff can see Fleet jackets (beyond HRP-14 section 3.1) or injury reports, and safety managers do not see restriction notices. Lists items to settle before go-live, such as revising LD-07 or cleaning up groups. |

Fatal mistakes:

- Supervisors, plant management or plant HR staff can open medical, leave or DOT drug and alcohol records through their standing access profiles.
- The import workbook is not really filled in: most document types, grants or members are missing, or access is only described in prose.
- The workflow automatically denies leave when a timer runs out, with no person deciding.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
