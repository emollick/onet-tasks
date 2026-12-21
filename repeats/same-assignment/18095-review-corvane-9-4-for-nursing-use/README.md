# Review Corvane 9.4 for nursing use

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 18095 of [Health Informatics Specialists](../../../jobs/15-computing-and-math/15-1211.01-health-informatics-specialists/README.md)

> **O\*NET task:** Analyze computer and information technologies to determine applicability to nursing practice, education, administration, and research.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second attempt at the same assignment.** The agent did not know of [the first one](../../../jobs/15-computing-and-math/15-1211.01-health-informatics-specialists/18095-everyday-review-corvane-9-4-for-nursing-use/README.md). Both were graded in the same way at first, by different graders. The first one was graded again later, with the covering note.

| What was asked | Review all 37 items in a dosing software upgrade for a methadone clinic's nurses and hand over a workbook of decisions, settings, tasks, tests and training. |
|:---|:---|
| Employer (invented) | Moores Run Treatment Services, Inc., Baltimore, MD |
| To hand over | Excel workbook |
| Time a person needs from scratch | **18 hours** (three estimates: 16, 18, 18) |
| Left for a person after the AI | **10 minutes**, so 99.1% of a person's time is saved (three judges: 5 minutes, 10 minutes, 10 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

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

- [Corvane\_9.4\_Nursing\_Release\_Review.xlsx](output/Corvane_9.4_Nursing_Release_Review.xlsx) · Excel workbook, 39 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Nancy,
>
> The Corvane 9.4 review workbook is ready. It uses the 9.3 tabs, columns and disposition terms, plus one tab for the holds and tickets. TEST does not open until Monday the 14th, so nothing has been tested yet.
>
> **What would stop dosing on Monday the 11th**
> - **Window 3:** the pump firmware is too old for 9.4, and the spare pump has the same firmware. David needs to update and calibrate both.
> - **Window 4:** the workstation runs Windows 10 and will not open 9.4. All 56 buprenorphine patients are dosed there.
> - **Two permissions:** by default only a practitioner can release a missed-dose hold, and only an RN can witness waste. Before 07:00 we have only LPNs.
> - **Training:** LPN 1, 2 and 3 open alone on Monday, so all three must finish training on January 6. LPN 4 is on leave and cannot work a window until trained on Tuesday the 12th.
>
> **Act before the meeting:** Corvane Assist arrives switched on in TEST and TRAINING on the 14th. It sends chart text to an outside AI company we have no agreement with. I have it going off that morning, and Off in production needs Denise's approval.
>
> **Totals**
> - **Dispositions:** 12 adopt, 12 adopt with a changed setting, 4 hold, 3 route, 6 do not apply.
> - **Settings:** 20 lines for Corvane. You approve 12, Dr. Hudson 4, David 3 and Denise 1. Send the tab only after all four have approved in writing. I set December 28, two days before Corvane's cutoff.
> - **Training:** 14.7 nurse-hours, not counting teaching time or the two practitioners.
> - **Holds and tickets:** 9.4 settles the waste witness hold; the vital-signs graph stays off. Of 14 open tickets, it settles 8 and part of 1, and 5 stay open.
>
> **Questions for you**
> 1. Can Samantha work Sunday the 10th after the upgrade, and from 05:00 on Monday? Both are outside her usual hours, and the plan assumes yes.
> 2. Should Nurse Managers be able to release holds and witness waste? I left them out because neither of you doses at a window. If you want it, add the role before the 28th.
> 3. What is Joe's role? He is not in any of the files, so he has no tasks.
>
> I set the task dates without checking anyone's calendar. David has the most, and several fall in the holiday weeks, so please confirm his on Thursday.
>
> The workbook is `output/Corvane_9.4_Nursing_Release_Review.xlsx`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **5 minutes**. All 37 items, settings, approvers, training hours and dosing risks match the source files. One step is missing: the new withdrawal form is inactive in the live system, so the planned switch could fail on upgrade day.
  - Add a dated, owned task to switch on the standard withdrawal-scoring form in the live system, and check it on upgrade day; it is now planned only for the practice systems. (5 minutes)
- **10 minutes** (counts). The review covers all 37 items, catches what would stop dosing, and its settings match policy. One go-live step is missing: the new withdrawal form is never switched on in the live system.
  - Add a task, with an owner and date, to switch on the standard withdrawal-scoring form in the live system, where it is currently inactive, before the new setting takes effect. (10 minutes)
- **10 minutes**. The review is thorough and its settings, dates and dosing risks match the source files. One step is missing: the new withdrawal form is never switched on in the live system, so that planned change could fail.
  - Add a task, with an owner and date, to switch on the standard withdrawal-scoring form in the live system before the January 10 changeover. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The plan switches withdrawal scoring to the standard form on January 10 but activates that form only in the test and training systems. It is inactive in the live system, so a production activation step with an owner and date is needed. *(missing)*

Slips that would do no harm:

1. Task 19 includes giving new nurse LPN 6 the part 1 training, but its item list leaves out four of the five part 1 topics (9.4-01, 02, 05 and 12). The Training tab has them right. *(fact or figure)*

The verdict: A thorough, accurate review: it puts the threats to Monday dosing first, and its settings, approvers, tests and training follow clinic policy. One real gap: nobody is assigned to activate the new withdrawal-scoring form in the live system before the switch.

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
| What it does best | It puts the five things that could stop Monday dosing first, each tied to the clinic's own equipment, staffing and policy, with a fix, owner and date. | It ties every item to the clinic's own policies, equipment and shifts, and puts the real Monday dosing stoppers first with owners and dates. | It finds every real threat to Monday dosing, including the spare pump's old firmware and the LPN-only early shift, and gives each an owner and date. |
| What holds it back | The plan never activates the standard withdrawal-scoring form in the live system, so that one setting change could fail on upgrade day. | It never schedules activating the standard withdrawal form in the live system, so that one switch could fail on upgrade day. | It never schedules activating the standard withdrawal-scoring form in the live system, so that switch could fail on upgrade day. |
| Why this grade | All 37 items are reviewed against the clinic's own facts, with settings, tests, training and policy wording nearly ready to use. The missed form activation needs one added task, would not stop dosing, and Sunday's settings check should catch it. | All 37 items, exact settings, approvers, tests and a workable training plan are there, and the dosing risks are caught. The missed form activation needs one added line, would not stop dosing, and Sunday's settings check should expose it. | All 37 items are tied to the clinic's own policies, equipment and staffing, and the settings are ready to send. One missing activation step needs adding, but Sunday's production check should catch it and dosing is not affected. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Item Review: all 37 items have a row. Names, changes, defaults and known issues match the release notes. Dispositions recount to 12/12/4/3/6 = 37.
- Settings tab: 18 settings and 2 permissions checked against RN-94-02 for exact name, allowed range and default, and against the policy extracts for value and approver. All correct.
- Take-home Custom table matches NUR-11 2.3. The boundary test cases at days 14, 15, 30, 31, 90 and 91 have the right expected results.
- Workstations: 4 of 21 fail 24H2 (WIN-04, NUR-02, CNS-03, FRT-02) and all have 8 GB or more. This matches the work.
- Pumps: window 3 and the spare are on 2.9.4 and windows 1 and 2 on 3.4.1. This matches the work.
- Downtime list age at 20:00 is 9.5 h on weekdays and 10 h on Saturday, inside the 12 h limit. The 16:00 default gives 13.5 h. Correct.
- Training: 880 minutes = 14.7 nurse-hours by topic and by nurse. It fits the 45-minute meetings and the roster, including LPN 4's leave, LPN 6's start and LPN 7 per diem.
- Tickets: 14 open, of which 8 are settled, 1 partly settled and 5 stay open. Both 9.3 holds are handled correctly.
- Before Upgrade: every task has one owner and a date, and dates checked against the roster and Corvane's 12/14, 12/30 and 1/4 dates hold. The six policy wording changes match the extracts.
- COWS form change traced from configuration to settings to tasks: the step to activate the form in production is missing.
- Test Cases: every item with a changed setting or permission has at least one case, and results are blank.
- Page images: the Summary prints on one page with the dosing stoppers first. No clipped or overlapping text found on the pages viewed.

Inspector 2:

- Item Review: all 37 items are there. Recount gives 12 Adopt, 12 Adopt with change, 4 Hold, 3 Route and 6 Does not apply, matching the Summary.
- Settings tab: 18 settings and 2 permissions checked against the release notes for name, default, range and policy value. All are correct, and the approvers are reasonable.
- Pumps and workstations checked against the configuration export: the window 3 pump and the spare are on 2.9.4. WIN-04, NUR-02, CNS-03 and FRT-02 fail, and 17 of 21 pass. Correct.
- Figures recalculated: 63/4/59 photos, 21 against 11 callbacks, 15% OBS misses, 91/48/7 QTc, 200 mg variance, downtime list age of 9.5, 10 and 13.5 hours. All correct.
- Training: 880 minutes is 14.7 hours. The totals by topic and by nurse agree, and the sessions fit the 45-minute meetings, the roster, leave and the new hire.
- Policy wording: every extract read against 9.4. The six sections listed are the ones that become untrue, and the quotations match.
- Holds and tickets: 14 open tickets recounted as 8 settled, 1 partly settled and 5 open. One of the two 9.3 holds is settled. Correct.
- Test cases: every item with a changed setting or permission has at least one case, boundary values are right, and results are blank.
- Dates and weekdays checked against Corvane's key dates and staff hours: consistent.
- Page images and a fresh render: the Summary fits one page, and no text is cut off on the pages viewed.
- COWS form change traced from the configuration export through the settings, task and test tabs: there is no step to activate the form in production.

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
   - The work **differs, and the work is right**: Only take-home limits differ: Hudson alone approves. Mendoza's brief says medical decisions are not hers; Hudson co-owns NUR-11.
7. Before upgrade also includes: build RPT-240 and RPT-246 schedules to replace RPT-118 and RPT-142 between 1/4 and 1/10; Patapsco test file; make NA-COWS active; allow media.corvanesystems.com on WIN-01 to 04 and NUR-03; policy edits to NUR-07 3.6, NUR-11 5.1, NUR-12 5.1, NUR-14 2.2, NUR-18 2.2 and IT-02 2. Nine split-dose patients need new orders once 9.4 is live.
   - The work **differs, and the work is wrong**: All covered except NA-COWS, which is made active only in TEST and TRAINING, never in production.
8. Training: 60 minutes of window topics for each of 10 dosing nurses (3 RNs, 7 LPNs) is 10.0 hours; with COWS, callback and dashboard topics about 11 nurse-hours. It does not fit one 45-minute meeting. LPN 4 is away 12/28 to 1/11 and must be trained by 12/23; LPN 6 starts 1/4; LPN 7 first works Saturday 1/16. Held items and tickets: 9.3-07 settled by 9.4-22; 9.3-12 stays held. Settled: CV-1121, 1126, 1138, 1144, 1147, 1152, 1158, 1160; CV-1171 mostly (the second check of bottle fills stays by hand). Open: CV-1169, 1175, 1179, 1183, 1186.
   - The work **differs, and the work is right**: 14.7 hours adds the required return demonstration; LPN 4 trains 1/12 before working a window, which NUR-20 allows. Tickets match.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
