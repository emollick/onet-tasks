# Review Corvane 9.4 for nursing use

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Health Informatics Specialists](../README.md) › everyday assignment for O\*NET task 18095

> **O\*NET task:** Analyze computer and information technologies to determine applicability to nursing practice, education, administration, and research.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review all 37 items in a dosing software upgrade for a methadone clinic's nurses and hand over a workbook of decisions, settings, tasks, tests and training. |
|:---|:---|
| Employer (invented) | Moores Run Treatment Services, Inc., Baltimore, MD |
| To hand over | Excel workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **5 minutes**, so 99.5% of a person's time is saved (three judges: 5 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nancy Mendoza, RN, Director of Nursing <nmendoza@mooresruntreatment.org>  
> **To:** Samantha Black, RN, Clinical Informatics <sblack@mooresruntreatment.org>  
> **Date:** Friday, December 11, 2026, 8:42 AM  
> **Subject:** Corvane 9.4 nursing release review, due Wednesday 12/16 at noon
>
> Samantha,
>
> Corvane 9.4 goes into production Sunday, January 10. I need the nursing release review as one Excel workbook by noon Wednesday the 16th. I will read it that afternoon and take it to the Clinical Systems Meeting on Thursday the 17th. Dr. Hudson, David, Denise, Latoya, Tammy, Reggie and Joe will be there.
>
> Use the 9.3 review as the model: same tabs, same columns, same disposition terms. Please hold to the following.
>
> 1. Every one of the 37 items gets a row, including the ones that have nothing to do with us.
> 2. "Why, for us" means our policy, our equipment, our patients, our staffing. Do not hand me Corvane's description back.
> 3. The settings tab has to be ready to send to Corvane as it stands: exact setting name, exact value, every role for a permission. Put the person who has to approve each one. If it is a medical or compliance decision, it is not mine.
> 4. The "Before Upgrade" tab covers everything that has to be finished by January 10, with one owner and a date for each task. Include any policy wording that will no longer be true.
> 5. Test cases for every item where we change a setting or a permission. Leave the results blank.
> 6. Training has to fit the January roster and the Wednesday meetings. Give me the total nurse-hours.
> 7. Add one tab for the two items we held in 9.3 and for the open tickets. Say which ones 9.4 settles and which stay open.
>
> The summary tab should fit on one printed page. I want to see first anything that would stop us dosing on Monday the 11th.
>
> Nancy
>
> Attached:
> - Corvane_OTP_9.4_Release_Notes.pdf
> - MRTS_Corvane_Configuration_2026-12-04.xlsx
> - Policy_Extracts_for_9.4.docx
> - Corvane_Ticket_Log.xlsx
> - Nursing_Roster_January_2027.xlsx
> - Corvane_9.3_Nursing_Release_Review.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvane\_9.3\_Nursing\_Release\_Review.xlsx](inputs/Corvane_9.3_Nursing_Release_Review.xlsx) · Excel workbook, 14 KB
- [Corvane\_OTP\_9.4\_Release\_Notes.pdf](inputs/Corvane_OTP_9.4_Release_Notes.pdf) · PDF, 27 KB
- [Corvane\_Ticket\_Log.xlsx](inputs/Corvane_Ticket_Log.xlsx) · Excel workbook, 7 KB
- [MRTS\_Corvane\_Configuration\_2026-12-04.xlsx](inputs/MRTS_Corvane_Configuration_2026-12-04.xlsx) · Excel workbook, 16 KB
- [Nursing\_Roster\_January\_2027.xlsx](inputs/Nursing_Roster_January_2027.xlsx) · Excel workbook, 8 KB
- [Policy\_Extracts\_for\_9.4.docx](inputs/Policy_Extracts_for_9.4.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Corvane\_9.4\_Nursing\_Release\_Review.xlsx](output/Corvane_9.4_Nursing_Release_Review.xlsx) · Excel workbook, 38 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Nancy,
>
> The 9.4 review is done, in one workbook: the six tabs from 9.3 plus one for held items and open tickets. All 37 items have a row.
>
> **What would stop dosing on Monday, January 11**
> 1. **Window 4 computer.** It runs Windows 10, and 9.4 will not open on it. Window 4 is our only buprenorphine window, with 56 patients.
> 2. **Window 3 pump.** Its firmware is too old to connect to 9.4, and so is the spare's. Both can be updated now.
> 3. **Patients locked at 3 missed days.** As shipped, only a practitioner can unlock them. We open at 05:30; practitioners start at 08:00.
> 4. **Waste before 07:00.** As shipped, only an RN can witness, and no RN is in yet.
> 5. **Untrained nurses.** LPN 1, 2 and 3 are the only nurses in before 07:00 that day, so all three must be trained and checked.
>
> Items 3 and 4 are fixed by permission changes, which must reach Corvane by December 30. I planned them for December 22. Please ask David to start on 1 and 2 before Thursday's meeting; the holidays could slow hardware.
>
> **Also urgent**
> - **Corvane Assist** ships turned on and sends chart text to an outside AI company. We have no signed agreement for it, so we send Off. It also comes on in TEST this Monday, the 14th.
> - **QTc:** Seven patients above 120 mg have no QTc in the last 12 months. That is outside NUR-06 now.
>
> **Tickets and training**
> - **Tickets:** 9.4 settles 8 of the 14 open tickets. Of the two items held in 9.3, the waste witness is settled and the vital-signs graph stays off.
> - **Training:** 14.8 nurse-hours, not counting trainer time. LPN 4 is on leave until January 12 and cannot take a window until checked that morning.
>
> **Please check**
> - The settings tab names who must approve each line. Nobody has approved anything yet.
> - I gave the Nurse Manager role both new permissions, because it already gives doses and records waste.
> - I took Dr. Hudson to be the Medical Director.
> - Corvane may draw callbacks from everyone holding a bottle, not only the 214 our policy means. That could be up to 41 calls a month instead of about 21. The question is on the task list.
> - Joe is not in any of the files, so he has no tasks.
> - The due dates and the new policy wording are my proposals. I left the preparer's name off.
>
> The file is `output/Corvane_9.4_Nursing_Release_Review.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 0 |
| Without it | 9 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **9 minutes**. The settings, stop-dosing risks, tests and nurse training match the source files and are ready to use. Two lines in the task list need fixing so Saturday patients are not stranded and practitioner training is not missed.
  - Change the on-call task so Saturday, January 16 is covered for all dosing hours, 06:00 to 10:00, and match the note in the item review. (5 minutes)
  - Add the January 7 training for Dr. Hudson and the nurse practitioner to the Before Upgrade list, with one owner and the date. (4 minutes)
- **9 minutes** (counts). The review is complete, and the settings match the clinic's policies and equipment. Two lines in the task list need fixing first: a Saturday gap could leave a patient without a dose, and one training session has no owner.
  - Change the on-call task so that on Saturday, January 16 a practitioner can be reached until dosing ends at 10:00, not just until 08:00. (5 minutes)
  - Add the January 7 training for Dr. Hudson and the nurse practitioner to the Before Upgrade list, with one named owner and the date. (4 minutes)
- **9 minutes**. The settings, counts, policy changes and training hours agree with the source files. Two small corrections matter: Saturday on-call cover ends too early, which could leave a patient undosed, and one training task is missing from the deadline list.
  - Correct the on-call task and its matching note so a practitioner is on call through the end of Saturday dosing at 10:00, not just until 08:00. (5 minutes)
  - Add the January 7 training for Dr. Hudson and the nurse practitioner to the Before Upgrade list, with one named owner and the date. (4 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The on-call task asks for cover only from 05:30 to 08:00, including Saturday, January 16. No practitioner works Saturdays and dosing runs 06:00 to 10:00, so a locked patient arriving after 08:00 may have nobody to authorize a dose. *(reasoning or advice)*
2. Training for Dr. Hudson and the nurse practitioner on January 7 appears only in a footnote on the Training tab, with no owner. The Before Upgrade tab was meant to list everything due by January 10, so it could be missed. *(missing)*

The verdict: A thorough, accurate review: all 37 items, the settings, permissions and dosing risks match the source files. Two gaps need fixing: Saturday on-call cover is written to end at 08:00, and practitioner training is missing from the pre-upgrade task list.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It ties every item to the clinic's own policies, equipment and roster, and puts the real threats to Monday's dosing first with workable fixes. | It ties all 37 items to the clinic's own policies, equipment and staffing, and puts the real threats to Monday's dosing first with fixes. | It finds every real threat to Monday dosing and gives exact settings, roles, approvers and dated fixes tied to the clinic's own policies. |
| What holds it back | The on-call task stops at 08:00 even on Saturday, when no practitioner works, so a patient locked later could wait without an order. | The on-call task stops at 08:00 even on Saturday, when no practitioner works and dosing runs to 10:00. | The on-call task stops at 08:00 on Saturday, when no practitioner works and dosing runs until 10:00. |
| Why this grade | All 37 items are covered, the settings can be sent as written, and it catches the computer, pump and permission problems that would stop dosing. The Saturday on-call hours and practitioner training task are quick corrections. | The settings list can be sent as it stands, and it catches the failing pump, its equally outdated spare, the old computer and the early-morning permission gaps. The Saturday on-call hours and practitioner training task are quick corrections. | All 37 items are judged against the clinic's own policies, equipment and staffing, and the settings sheet is ready to send. The Saturday on-call gap and footnoted doctor training are real but quick to fix. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. The workbook covers everything asked, and its settings, dates and totals match the source files. One task line would leave patients locked out of dosing after 08:00 on the first Saturday with nobody listed to call.
  - Correct the on-call task so a practitioner is posted for the whole Saturday, January 16 session, 06:00 to 10:00, not just until 08:00. (5 minutes)
- **5 minutes** (counts). The review is complete, matches the source files and catches what would stop dosing. One task is wrong: it posts Saturday doctor cover only until 08:00, so a locked patient arriving later would have nobody to call.
  - Correct the on-call task so Saturday, January 16 has a practitioner on call for the whole 06:00 to 10:00 session, and match the related note about confirming cover. (5 minutes)
- **5 minutes**. The review is complete and accurate, and its settings can be sent once approved. One task is wrong: after 08:00 on the first Saturday, staff would have no posted practitioner to call for a locked patient.
  - Correct the on-call task so a practitioner is posted for all of Saturday, January 16, 06:00 to 10:00, and match the note under the missed-dose item. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The task list posts on-call practitioner cover only from 05:30 to 08:00, including Saturday, January 16. No practitioner works Saturdays, so cover must run the whole session, 06:00 to 10:00, or a locked patient after 08:00 has no posted contact. *(reasoning or advice)*

The verdict: A thorough, accurate review: all 37 items are covered, the settings are ready to send, and the threats to Monday dosing come first. One task needs correcting: Saturday on-call cover stops at 08:00, though dosing runs until 10:00 with no practitioner on site.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It ties all 37 items to the clinic's own policies, equipment and roster, and puts the five real threats to Monday dosing first. | It puts the five things that would stop dosing on January 11 first, each with a fix, an owner and a date. | It puts the five real threats to Monday dosing first, each tied to the clinic's own equipment, policies and roster, with an owner and date. |
| What holds it back | The on-call task covers Saturday only from 05:30 to 08:00, though no practitioner works that day and dosing runs until 10:00. | The on-call task covers only 05:30 to 08:00, so Saturday patients locked after 08:00 have no posted practitioner contact. | The on-call task covers only 05:30 to 08:00, leaving Saturday, January 16 without a posted practitioner after 08:00 for locked patients. |
| Why this grade | Settings, permissions, approvers, policy wording, tests and training hours match the source files and are nearly ready to use. The Saturday on-call gap matters but is a one-line fix; most professionals would miss more. | All 37 items are tied to the clinic's own policies, equipment and staffing. The settings list is nearly ready to send, and the training hours add up. The Saturday on-call gap is real but takes one line to fix. | All seven requests are met: 37 reasoned rows, settings ready to send, named approvers, dated tasks, policy wording and training that fits the roster. The Saturday on-call gap is real but takes one line to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out every setting value and role from the release notes, policies and configuration before opening the work: all 20 setting lines match on name, default and value
- Counted the Item Review rows: all 37 are there, in 12 / 12 / 4 / 3 / 6 by disposition, and the summary formulas agree
- Recalculated training: 890 minutes = 14.8 nurse-hours. Sessions fit the 45-minute Wednesday meetings, the leave dates and the LPN 6 start date
- Checked workstations, pumps and label printers against the configuration: 4 PCs fail, window 3 and the spare pump fail, and printers 1 and 3 are 203 dpi. All are stated correctly
- Checked the downtime list at 20:00: 9.5 hours old on weekdays and 10 on Saturday, within the 12-hour policy and outside the 02:00-04:00 backup time
- Checked the ticket log: 14 open, 8 settled and 6 staying open is supported. Both items held in 9.3 are covered
- Checked policy wording that stops being true: NUR-07 3.6, NUR-11 5.1, NUR-12 5.1, NUR-14 2.2, NUR-18 2.2 and IT-02 2 are all covered
- Checked test cases: every item with a changed setting or permission has at least one, boundary values are right, and results are blank
- Checked task dates and owners against weekdays, S. Black's hours, the 12/30 cut-off and the 1/4 report-schedule date: no impossible dates found
- Viewed the rendered pages: the summary fits one page, and no cut-off text was found on the pages viewed
- Checked on-call cover for the missed-dose hold against dosing hours: the Saturday hours are short (see mistakes)

Inspector 2:

- Item Review: all 37 items have a row, and names and Corvane defaults match RN-94-02. Disposition counts recomputed as 12/12/4/3/6 = 37, and the Summary formulas agree.
- Settings tab: all 20 lines checked against the release notes (exact names, ranges, defaults) and the policy extracts. Values and section numbers are right. Approver split is 12 Mendoza, 4 Hudson, 3 Moretti, 1 Nunez, as the Summary says.
- Permissions: the roles for Release dosing hold and Witness waste match NUR-09 2.2, NUR-12 5.1 and the roles that now hold Give dose and Record waste.
- Dosing stoppers: WIN-04 is on Windows 10. The window 3 and spare pumps are on firmware 2.9.4, below the 3.2 minimum. No RN or practitioner is in at opening. All confirmed in the configuration export and roster.
- Workstations: 4 of 21 fail (WIN-04, NUR-02, CNS-03, FRT-02), 17 pass, and all have at least 8 GB memory, as stated.
- Downtime list: a 20:00 print is 9.5 hours old at the weekday opening and 10 hours on Saturday, within the 12-hour limit. The 16:00 default would be 13.5 hours.
- Counts checked: 4 and 63 old photos, 48 and 91 QTc-range orders, 7 without a QTc, callbacks about 21 and up to 41, 61 of 400 doses without OBS. All correct.
- Training: total recalculated as 890 minutes = 14.8 hours. Each Wednesday session fits in 45 minutes. The LPN 4 leave, LPN 6 start and LPN 7 per diem constraints are respected.
- Before Upgrade: each task has one owner and a date. Dates checked against weekdays, S. Black's hours, the December 30 deadline and the January 4 schedule-build date. All six outdated policy passages are covered.
- Test Cases: every item with a changed setting or permission has at least one case, boundary values are right, and the Result column is blank.
- Held and Open Tickets: 14 open tickets confirmed in the log. 8 settled and 6 open agrees with the release notes, and both items held in 9.3 are correctly resolved.
- Layout: the Summary is set to one page and renders on one. The page images I viewed (9 of 12) showed no unreadable text.
- Message: its figures and claims match the workbook, and Joe does not appear in the input files.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Dispositions for 37 items: Adopt 12 (04, 05, 06, 07, 08, 19, 23, 24, 25, 30, 31, 34); Adopt, change setting 12 (01, 02, 03, 09, 11, 12, 13, 15, 21, 22, 32, 33); Hold 4 (10 two 203 dpi printers, 17 Caretone 340 unsupported, 18 no Addendum C, 26 no data use agreement); Route 3 (20 Hayes, 27 Nunez, 35 Fisher); Does not apply 6 (14, 16, 29, 36, 37 unlicensed; 28 MD not listed). One or two reasoned shifts between neighboring dispositions are defensible.
   - The work **agrees**
2. Dosing on Monday 1/11 at risk: window 3 pump firmware is 2.9.4 and needs 3.2 (the spare is also 2.9.4), and WIN-04, the buprenorphine window, is on Windows 10 and cannot run 9.4. Unfixed, only windows 1 and 2 open. The pump needs full calibration after the update. NUR-02 and CNS-03 (Windows 10) and FRT-02 (Windows 11 23H2) also fall short: four workstations in all.
   - The work **agrees**
3. Settings to send by 12/30, each from the policy extracts: PHOTO\_MAX\_AGE\_MO 12; MISSED\_DOSE\_HOLD 3; FIRST\_DAY\_MAX\_MG 40; TH\_LIMIT\_TABLE Custom (days 1-14: 2; 15-30: 7; 31-90: 14; 91 on: 28); CALLBACK\_WORKLIST On; CALLBACK\_PCT 10; VO\_SIGN\_HRS 48; QTC\_PROMPT On; QTC\_PROMPT\_MG 120; COWS\_FORM NA-COWS; ASSIST\_ENABLED Off; INV\_VAR\_LIMIT\_ML 10; DOWNTIME\_LIST On; DOWNTIME\_LIST\_PC NUR-03; TIMEOUT\_DOSING 5; TIMEOUT\_NURSING 10 (equals default); TIMEOUT\_OTHER 15.
   - The work **agrees**
4. DOWNTIME\_LIST\_TIME must give a list no more than 12 hours old at 05:30 on weekdays and 06:00 on Saturday: 18:00 or later, or 04:00 up to opening, and not between 02:00 and 04:00. The default of 16:00 fails (13.5 to 14 hours old).
   - The work **agrees**
5. Permissions: Witness waste must go to RN and LPN, because the default is RN only and no RN is on from 05:15 to 07:00 on weekdays (NUR-12 5.1). Release dosing hold must go to RN and LPN as well as Provider (NUR-09 2.2).
   - The work **agrees**
6. Approvers: Hudson for first-day total, QTc and, with Mendoza, take-home limits; Nunez for Corvane Assist and the cohort export; Moretti for time-outs; Mendoza for the nursing settings.
   - The work **differs, and the work is right**: Only take-home limits differ: work names Hudson alone, which fits Mendoza's rule that medical decisions are not hers.
7. Before upgrade also includes: build RPT-240 and RPT-246 schedules to replace RPT-118 and RPT-142 between 1/4 and 1/10; Patapsco test file; make NA-COWS active; allow media.corvanesystems.com on WIN-01 to 04 and NUR-03; policy edits to NUR-07 3.6, NUR-11 5.1, NUR-12 5.1, NUR-14 2.2, NUR-18 2.2 and IT-02 2. Nine split-dose patients need new orders once 9.4 is live.
   - The work **agrees**
8. Training: 60 minutes of window topics for each of 10 dosing nurses (3 RNs, 7 LPNs) is 10.0 hours; with COWS, callback and dashboard topics about 11 nurse-hours. It does not fit one 45-minute meeting. LPN 4 is away 12/28 to 1/11 and must be trained by 12/23; LPN 6 starts 1/4; LPN 7 first works Saturday 1/16. Held items and tickets: 9.3-07 settled by 9.4-22; 9.3-12 stays held. Settled: CV-1121, 1126, 1138, 1144, 1147, 1152, 1158, 1160; CV-1171 mostly (the second check of bottle fills stays by hand). Open: CV-1169, 1175, 1179, 1183, 1186.
   - The work **differs, and the work is right**: 14.8 hours includes the return demonstrations NUR-20 requires; LPN 4 finishes 1/12 before taking a window. Tickets match.

</details>

### Done a second time

Another agent did this assignment again, without knowing of the first attempt: [second attempt](../../../../repeats/same-assignment/18095-review-corvane-9-4-for-nursing-use/README.md). Another author wrote a different assignment for the same O\*NET task, and it was done too: [second assignment](../../../../repeats/new-assignment/18095-review-an-ehr-release-for-nursing/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
