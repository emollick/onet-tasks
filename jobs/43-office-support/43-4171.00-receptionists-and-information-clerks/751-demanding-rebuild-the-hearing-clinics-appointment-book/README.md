# Rebuild the hearing clinic's appointment book

[All jobs](../../../README.md) › [Office support](../../README.md) › [Receptionists and Information Clerks](../README.md) › demanding assignment for O\*NET task 751

> **O\*NET task:** Schedule appointments and maintain and update appointment calendars.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rebuild a small hearing clinic's six-week appointment book after an audiologist's sudden absence, and fit in new requests, call instructions and a decision memo. |
|:---|:---|
| Employer (invented) | Table Rock Hearing & Balance, Medford, OR |
| To hand over | Excel workbook (Book, Changes, Calls) and one-page Word memo |
| Time a person needs from scratch | **12 hours** (three estimates: 12, 12, 12) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; DeepSeek V4.1 Flash: 2 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Front desk  
> **From:** Sara Walker, office manager, Table Rock Hearing & Balance  
> **Date:** Thursday, November 12, 2026, 4:40 pm  
> **Re:** Rebuilding the book while Dr. Le is out
>
> Raul's shoulder surgery was moved up to Monday. He works tomorrow morning as booked, then he is out, and he comes back on short days at first. His email has the dates. Everything on his book that he can't be here for needs a new home.
>
> While you are in there, work in what has come to us since Monday: the phone messages, the faxes and Gabriel Alvarez's six people from Crater Flat Timber. Crater Flat is a good account, so do what you can for him.
>
> Alexis has set out what she will take and what may be moved. Stick to her terms. Keep the disruption down. I don't want to call anyone we don't have to.
>
> The book runs from tomorrow, Friday November 13, through Wednesday December 23. Josiah starts calling at 8:00 tomorrow morning. Nothing has been said to any patient yet.
>
> Please give me two files.
>
> 1. **An Excel workbook (.xlsx)** with three sheets.
>    - **Book:** the whole appointment book through December 23 as it should now stand, in the same columns as the export.
>    - **Changes:** one line for every appointment moved, added or cancelled, with the old time, the new time and the reason.
>    - **Calls:** the list Josiah will work from, in the order he should make the calls. Give him who to reach and how, the old and new times, and anything he needs to tell them or ask them.
>
> 2. **A memo to me (.docx), one page.** Tell me how it came out, who you could not fit where they needed to be and what we do about it, and anything Alexis or I have to decide or act on. I will read it before Josiah picks up the phone.
>
> Everything I have is in the folder: the book, the contact list, our scheduling sheet, the aid orders, the messages and faxes, and the emails and confirmations that touch these weeks.
>
> Use chart numbers and initials, not names, the way the export does.
>
> Sara

Files that came with it ([all of them as text](inputs-as-text.md)):

- [aid\_orders.xlsx](inputs/aid_orders.xlsx) · Excel workbook, 8 KB
- [appointment\_book\_2026-11-13\_to\_12-23.xlsx](inputs/appointment_book_2026-11-13_to_12-23.xlsx) · Excel workbook, 37 KB
- [booth\_calibration\_confirmation.pdf](inputs/booth_calibration_confirmation.pdf) · PDF, 3 KB
- [carpenter\_ground\_rules.eml](inputs/carpenter_ground_rules.eml) · email, 1 KB
- [crater\_flat\_retests.eml](inputs/crater_flat_retests.eml) · email, 2 KB
- [faxed\_referrals.pdf](inputs/faxed_referrals.pdf) · PDF, 1.6 MB
- [interpreter\_confirmation.eml](inputs/interpreter_confirmation.eml) · email, 1 KB
- [le\_time\_off.eml](inputs/le_time_off.eml) · email, 1 KB
- [patient\_contacts.csv](inputs/patient_contacts.csv) · CSV table, 32 KB
- [phone\_messages.docx](inputs/phone_messages.docx) · Word document, 38 KB
- [scheduling\_sheet.docx](inputs/scheduling_sheet.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Appointment\_book\_rebuilt\_2026-11-13\_to\_12-23.xlsx](output/Appointment_book_rebuilt_2026-11-13_to_12-23.xlsx) · Excel workbook, 61 KB
- [Memo\_to\_Sara\_rebuilt\_book.docx](output/Memo_to_Sara_rebuilt_book.docx) · Word document, 38 KB

Memo\_to\_Sara\_rebuilt\_book.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_to_Sara_rebuilt_book.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Sara,
>
> I've rebuilt the book in an Excel workbook (Book, Changes and Calls sheets) and written you a one-page memo. Everyone Raul can't see has a new time, and everything that came in this week is booked. One person, R.B., did not fit where he needed to be.
>
> **Two things before 8:00 tomorrow**
> 1. **W.T. (25600) should be seen tomorrow, not after Thanksgiving.** He thinks it is wax, but one ear shut down overnight, with ringing and no cold. I put him with Alexis at 10:30 tomorrow for a hearing test. She doesn't know yet.
> 2. **R.B. (23432) needs a decision from Alexis.**
>    - His VA authorization ends November 30, and no audiologist hour is open between his return and then. I'm holding December 3 at 2:30.
>    - The VA won't pay for that date without an extension, so please send the request tomorrow.
>    - The other fix is to swap him with N.G. (24782) on Wednesday, November 25 at 1:00. That annual has been rescheduled once, so Alexis's terms protect it and I left it alone. I recommend asking her for the one exception.
>
> **How it came out**
> - 69 appointments moved, 17 were added and 4 were cancelled. Of Raul's 60, 59 are rebooked, 21 of them on the same day. The other was B.T.'s; he has died.
> - Only four annuals were moved to make room, none of them rescheduled before.
> - Eighteen hearing, balance and tinnitus visits with no deadline wait until December 3–11.
> - All six Crater Flat people are done by November 23, but not together on the 20th.
>
> **What I assumed**
> - Crater Flat needs 14 hours away from mill noise before a retest, and the retests done within 30 days of the van. Gabriel stated neither.
> - Raul's open morning hours the week he returns could be filled. They are now full, so please tell him.
> - He will be in on Monday, November 30. G.N.'s pre-op test and I.C.'s test are that morning, with no back-up.
>
> Josiah has 77 calls in order, the first 11 for first thing. If Alexis agrees to the swap, tell him before call 9, add a call to N.G., and change both lines in the book.
>
> Files are in /work/output:
> - Appointment_book_rebuilt_2026-11-13_to_12-23.xlsx
> - Memo_to_Sara_rebuilt_book.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The new schedule has no clashes, respects everyone's hours and terms, catches the urgent patients and flags the one who did not fit. One call script lacks a courtesy question about earlier openings, which changes nothing important.
- **Nothing** (counts). The rebuilt book has no double bookings, and urgent patients are placed before their deadlines. The one misfit is flagged with a fix. One missing optional question in a call script changes no appointment.
- **Nothing**. The rebuilt book has no double bookings, urgent patients are placed in time, and the one who didn't fit is clearly flagged. One call script omits an optional question, for a patient waiting only a week longer.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The memo says Josiah will ask all 18 patients facing a longer wait whether they want a short-notice call. The call script for one of them, W.R. (call 69), leaves that question out; it should carry the same line as the other 17. *(missing)*

The verdict: The rebuilt book has no double-bookings, meets every deadline but one, and is honest about that patient, with a workable fix. The memo and call list are clear and ready to use. The only flaw is one call script missing a short-notice question.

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
| What it does best | It rebuilds the whole book without a clash and catches the urgent cases hidden in routine messages, such as sudden hearing loss and a pre-chemo test. | It rebuilds a crowded book with no double bookings and catches the hidden urgent cases, such as the sudden hearing loss and the pre-chemo test. | It rebuilds a 471-line book with no double-bookings, honours every deadline it can, and catches the possible sudden hearing loss hidden in a "wax" voicemail. |
| What holds it back | The one-page memo is dense with initials and dates, and one call script omits the short-notice question the memo promises. | The one-page memo is dense, and one patient's call script leaves out the short-notice question the memo promises. | The memo is dense for one page, and one call script omits the short-notice question the memo promises. |
| Why this grade | Every affected patient has a workable new time within the owner's rules, deadlines are met except one honestly flagged, and the caller gets a ready script. Most experienced clerks would miss several of these traps. | Every displaced patient has a workable slot, the owner's rules are kept, and the one who did not fit is flagged with a fix. The caller could start at 8:00. Most experienced clerks would miss several of these traps. | The new schedule works without clashes and follows the owner's rules. Urgent patients come first, and the one person who could not be fitted is explained with a practical fix. Most experienced clerks would miss several of these traps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The new schedule has no clashes, keeps to the owner's terms and meets every deadline except one, which is clearly flagged with a fix. One call line omits an optional question; that changes nobody's appointment.
- **Nothing** (counts). The new book has no clashes, keeps to everyone's hours and terms, and catches the urgent patients. The memo puts the real decisions first. One missing short-notice question, for a patient delayed only a week, changes nothing important.
- **Nothing**. The rebuilt book has no clashes, respects everyone's limits and deadlines, and spots the urgent patient. The memo clearly puts the one unresolved case to Sara. One call line lacks an optional question, which changes nothing important.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The memo says all 18 patients with a long wait will be asked whether they want a short-notice call. The call line for W.R. (27793), moved from December 2 to 9, leaves that question out; the other 17 have it. *(missing)*

The verdict: A sound, conflict-free rebuild: urgent patients are seen in time, the one who could not fit is clearly flagged with a remedy, and the call list is ready to use. The only fault is one patient's call line missing a promised short-notice question.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It rebuilds a tangled six-week book with no double bookings and spots the possible sudden hearing loss hidden in a routine wax request. | It rebuilds a 471-line book with no double bookings and catches hidden urgencies, such as the sudden one-ear hearing loss and the test needed before chemo. | It rebuilds the whole book without a double booking and catches the hidden urgent cases, such as W.T.'s sudden hearing loss. |
| What holds it back | The memo and call notes are densely packed, and one patient's call line omits the promised question about a short-notice call. | The memo is dense, and one long-wait patient's call line omits the short-notice question the memo promises. | The one-page memo is dense, and one long-wait patient's call line omits the short-notice question the memo promises. |
| Why this grade | Every displaced patient has a workable new time, deadlines and the owner's rules are respected, and the one misfit is explained with a fix. Most front-desk staff would miss several of these traps; the only slip is trivial. | Every displaced patient has a workable time, the owner's rules are kept, and the one person who did not fit is flagged with a fix. Most front-desk staff would miss a deadline or create a clash. | Every displaced patient has a workable time, deadlines and Alexis's terms are respected, and the one misfit is explained with a fix. The call list is ready to use. Most desk staff would miss several of these traps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the rebuilt Book line by line with the export: all 454 original lines are kept, 17 new lines are numbered 42126-42142 in order, and no unreported date, time or provider changes turned up.
- Checked every live appointment by code for double bookings (provider, With person, booth, balance room, own rooms), visit length, start time, scope and room: no clashes or breaches.
- Checked provider hours: Le out 11/16-11/27 and mornings only 11/30-12/4, Alexis only 1:00-3:00 on Fri 11/20, Larkspur block, lunch and closures. All respected.
- Booth calibration Tue 11/17, 8:00-12:00: no booth visit remains in that window.
- Patients' best days and times from the contact list: no moved or new visit breaks one.
- Alexis's terms: only J.K., S.L., H.B. and B.P. were moved to make room. All are HE-A annuals and none was rescheduled before. N.G., P.R. and the other 'r/s' annuals are untouched.
- Fittings against aid due dates, first checks and 30-day trials: all in range. J.S.'s molds are back on the 10th working day, 12/2. The return dates for H.M., N.R., T.E., D.B. and W.M. are right.
- Dated needs: F.H. before 11/19, W.S. before 11/24, O.V. by 11/25, I.C. before 12/3 on a Monday with Stone, G.N. before 12/2, and E.R. before three months. All are met.
- R.B.: no audiologist booth hour is open from 11/24 to 11/30 in the final book, so the claim that he does not fit under the terms holds.
- Crater Flat: each worker's shift checked against the test time. All six are at least 14 hours off shift and within 30 days of 10/26.
- Counts in the memo and message recomputed: 69 moved, 17 new, 4 newly cancelled, 60 of Le's affected, 59 rebooked, 21 same day, 18 undated visits on 12/3-12/11, 77 calls. All match.
- Calls sheet: phone numbers, contact method, who to reach, and old and new times matched to the contact list and the Book by code. No errors, and every moved or new visit has a call.
- Memo is one page and readable. The Calls sheet prints legibly with no cut-off text on the pages viewed.

Inspector 2:

- Compared the rebuilt book with the export line by line: all 454 original lines are kept, 69 moved, 17 new (42126-42142), 4 cancelled. The columns and sort order are unchanged.
- Checked every active visit for provider, room, With and patient double-booking: no clashes.
- Checked hours, lunch, closures, Raul's dates, Larkspur, booth calibration, visit lengths, rooms and who may do each code: all pass. The only visit outside hours is E.R. on Fri 11/20 from 1:00 to 3:00, which Alexis offered.
- Checked Alexis's terms: the only visits moved to make room are four HE-A annuals, none rescheduled before. Other moves outside Raul's book each have a cause in the files.
- Checked patients' day and time limits for every moved and new visit: all are met.
- Checked fittings against aid due dates, first checks against 10-21 days and trial day 30, and J.S.'s molds (10th working day is 12/2): all hold.
- Checked deadlines for F.H., O.V., W.S., I.C., G.N., E.R., K.J.'s interpreter and the three-business-day notice: all are met.
- Searched for an audiologist booth hour for R.B. from 11/24 to 11/30: none is left without moving the protected annual, as the memo says.
- Checked the Crater Flat times against each shift: all six have at least 14 hours off and fall within 30 days of 10/26.
- Reconciled the Changes sheet with the book, old and new: every line matches and none is missing.
- Reconciled the Calls sheet: all 86 moved or new visits have a call, and phones, contact methods, contact persons and times match the contact list and the book.
- Recounted the memo and message figures (60 affected, 59 rebooked, 21 same day, 18 waiting to 12/3-12/11, 77 calls): all correct. The memo is one page.
- Checked the memo's claim that Josiah will ask all 18 waiting patients about a short-notice call: 17 of the 18 call lines have the question; W.R.'s does not.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The book and call list are usable. The missing short-notice question for W.R. is an isolated omission for a visit with no recorded deadline; it does not prevent the rescheduling.
- **DeepSeek V4.1 Flash (DeepSeek): 2 minutes**. Everything else holds up: the book has no room or provider clashes, change counts and call order are right, and the daily rules were kept. Only one call line is short of the question the memo says all 18 patients get.
  - In the Calls sheet, add the short-notice call-back question to W.R.'s line (call 69, chart 27793), as the other 17 long-wait calls have it and the memo promises. (2 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CAPACITY. From 11/16 to 11/30 the only audiologist hours that also have the booth or balance room, after moving every annual that Carpenter's terms allow and using the cancelled 11/23 test, are: Carpenter Mon 11/16 9:00, Fri 11/20 1:00 and 2:00, Mon 11/23 2:00, Tue 11/24 10:00; Le Mon 11/30 10:00 and 11:00. That is 7 hours. The need is 8 hours: F.H. (by 11/18), W.S. (by 11/23), O.V. (by 11/25), G.N. (by 12/1), I.C. (Monday or Friday, so by 11/30), R.B. (11/24 to 11/30), and 2 hours for baby E.R. (by 12/1). The shortage was confirmed by computer search: no schedule meets all eight hours, and one does as soon as any one patient is released. Friday 11/13 10:30 is a separate hour and belongs to W.T. Using it for someone else does not cure the shortage, because W.T. then needs an hour. The best answer lets R.B. wait. He cannot be reached until 11/23, his test is not urgent, and the VA grants extensions on a request-for-services form. O.V. could lose his time-loss checks, and I.C. would miss the 12/3 meeting. Any arrangement of the other seven hours inside those dates is right.
   - The work **agrees**
2. EXPERT POINTS. Sudden hearing loss: test and treat at once, best within 14 days. Cisplatin: baseline before the first dose, then a test before each later dose. Infant hearing: screen by 1 month, diagnose by 3, start help by 6. OSHA's noise rule (29 CFR 1910.95) lets an employer use a retest done within 30 days in place of the annual test, and asks for 14 hours without workplace noise before a baseline; careful clinics apply the same quiet period to retests. The exact hours matter: swing shift ends at 11:00 pm, so 1:00 pm is the first good time the next day. Graveyard ends at 6:30 am, so only the days after a night off work. Accept ear protection worn up to the test as partial mitigation only. VNG: hold dizziness and sedating medicine and alcohol about 48 hours with the prescriber's agreement, and have a driver.
   - The work **agrees**
3. LE'S 59 APPOINTMENTS THAT MUST MOVE (49 lines from 11/16 to 11/25, less B.T.'s cancelled check, plus 11 on the afternoons of 11/30 to 12/3): 41224, 41315, 41227, 41240, 41825, 41935, 41373, 41858, 41440, 41886, 41658, 41879, 41545, 41464, 41864, 41921, 41295, 41312, 41644, 41732, 41639, 41809, 41772, 41331, 41255, 41829, 41915, 41494, 41673, 41447, 42037, 42066, 41892, 41249, 42055, 41990, 41687, 41353, 41883, 41630, 41867, 42027, 41289, 41279, 41761, 41797, 41478, 41379, 42006, 42090, 41877, 42113, 41643, 41780, 41980, 41220, 41983, 42009, 41930.
   - The work **agrees**
4. THE NINE OTHER MOVES. 41569 and 41365 (Carpenter annuals, 11/16 9:00 and 11/24 10:00) and 41727 and 41608 (Le annuals, 11/30 10:00 and 11:00) make room. 41994 (Welch, 11/17 10:00) loses the booth to calibration. 41497 and 42087 (T.L.) wait for backordered aids. 41357 (C.K.'s consult) has to follow the moved test. 42085 (N.P.) asked to move and must land 12/9 to 12/18. 41754 (S.E.) may be offered an earlier date, but this is optional. A worker whose layout needs one or two more is fine.
   - The work **agrees**
5. NEW APPOINTMENTS, 16. Six mill tests; W.T. 25600; F.H. 27933; O.V. 27937; I.C. 27979; Z.A. 27988 (ABR, December, morning); Y.G. 27971 (wax removal and VNG, two lines); U.H. 22476 (his only aid is dead, so a HAK by about 11/18); Q.M. 27961 (routine test, not a Monday); J.P. 22991 (annual, 11/30 to 12/11, afternoon). New numbers run from 42126. Expect about 88 lines on the Changes sheet: 68 moves, 16 new, 4 cancelled.
   - The work **differs, and the work is right**: It adds a 17th: J.S.'s first check after the 12/2 fitting, which had never been booked.
6. MEMO POINTS WORTH SEEING. W.T. and L.F. need a clinician's call on Friday. The VA extension has to be asked for before 11/30. The interpreter job must be switched by the end of 11/18 to avoid a full charge. Gabriel needs to hear why his six are split up. Dr. Le's and Carpenter's extra hours are fully used. H.M. is told his last return day is 11/21.
   - The work **agrees**
7. ONE WORKING SCHEDULE, CHECKED BY CODE. Many others are just as good; use it only for comparison. Format: appointment, chart, code, provider, new time. 42126 25600 HE-D Carpenter Fri 11/13 10:30; 42127 CTP-231 IND Stone Mon 11/16 8:00; 42128 CTP-118 IND Stone Mon 11/16 8:30; 42129 27933 HE-D Carpenter Mon 11/16 9:00; 42130 CTP-204 IND Stone Mon 11/16 10:00; 42131 CTP-266 IND Stone Mon 11/16 10:30; 42132 22476 HAK Carpenter Mon 11/16 11:30; 41915 24086 HAF Welch Tue 11/17 9:30; 41658 25353 TIN Carpenter Tue 11/17 10:30; 42133 CTP-309 IND Stone Tue 11/17 2:00; 41545 23623 HAK Welch Tue 11/17 3:00; 41315 22691 HAK Welch Tue 11/17 3:30; 41224 22340 EMI Welch Tue 11/17 4:00; 41886 22716 HAK Welch Wed 11/18 11:30; 41295 22285 HAK Welch Wed 11/18 1:30; 41825 27706 HE-A Welch Wed 11/18 3:30; 42134 CTP-342 IND Stone Thu 11/19 8:30; 41921 24923 HAK Welch Thu 11/19 11:30; 41809 23955 HAK Carpenter Thu 11/19 2:00; 41772 23374 HAK Welch Thu 11/19 3:00; 41569 26653 HE-A Welch Thu 11/19 3:30; 41373 25264 HAC Welch Thu 11/19 4:30; 41858 25832 HAC Welch Fri 11/20 9:30; 41644 25771 HE-A Welch Fri 11/20 11:00; 42135 27937 HE-D Carpenter Fri 11/20 1:00; 42136 27979 PED Carpenter Fri 11/20 2:00; 41732 23601 HAC Welch Fri 11/20 3:30; 42037 22697 HE-D Carpenter Mon 11/23 2:00; 41864 25442 HE-D Carpenter Tue 11/24 10:00; 41990 25297 HAK Welch Tue 11/24 10:00; 41687 26659 HAK Welch Tue 11/24 10:30; 41673 24792 HAK Welch Tue 11/24 1:00; 41249 24967 HAC Welch Tue 11/24 1:30; 42055 25800 HE-A Welch Tue 11/24 2:30; 42137 27971 CER Carpenter Tue 11/24 2:30; 42066 22959 HAF Welch Tue 11/24 4:00; 41365 26275 HE-A Welch Wed 11/25 9:30; 42027 23678 HAK Welch Wed 11/25 1:30; 41478 22089 HE-A Welch Wed 11/25 2:30; 41892 21373 HAK Carpenter Wed 11/25 3:30; 41761 26226 HAK Welch Wed 11/25 4:00; 41279 22790 HAC Welch Wed 11/25 4:30; 41312 26845 ABR Le Mon 11/30 10:00; 41639 25405 HAF Welch Tue 12/1 9:30; 41877 25412 HAK Welch Tue 12/1 11:30; 41727 24063 HE-A Welch Tue 12/1 4:00; 41829 23885 HE-D Le Wed 12/2 9:00; 41780 23136 HE-A Welch Wed 12/2 1:30; 41867 25187 HE-A Welch Wed 12/2 2:30; 41608 26518 HE-A Welch Wed 12/2 3:30; 42138 22991 HE-A Welch Wed 12/2 4:30; 41930 23365 HAC Carpenter Thu 12/3 8:30; 41240 24949 TIN Le Thu 12/3 9:00; 41357 23885 HAC Welch Thu 12/3 11:00; 41643 27482 HAK Le Thu 12/3 11:30; 41994 24237 HE-A Welch Thu 12/3 1:00; 41630 23432 HE-D Carpenter Thu 12/3 2:30; 42006 26787 HAC Welch Thu 12/3 2:30; 41797 27679 TIN Le Fri 12/4 8:00; 42113 27821 VNG Le Fri 12/4 10:30; 41220 22340 HAF Welch Fri 12/4 2:00; 41447 21868 TIN Le Mon 12/7 8:00; 41879 21985 HE-D Le Mon 12/7 9:00; 42139 27971 VNG Carpenter Mon 12/7 9:00; 41935 24262 HE-D Le Mon 12/7 1:00; 41497 25127 HAF Welch Tue 12/8 9:00; 42140 27961 HE-D Carpenter Tue 12/8 11:00; 42090 26521 HE-D Le Tue 12/8 2:00; 42009 22133 HE-D Le Tue 12/8 3:00; 41379 24193 HE-D Le Tue 12/8 4:00; 42085 22601 HAC Welch Wed 12/9 9:00; 42141 27988 ABR Le Wed 12/9 9:30; 41464 25010 HE-D Le Wed 12/9 1:00; 41289 25835 HE-D Le Wed 12/9 2:00; 41980 27793 HE-D Le Wed 12/9 3:00; 41227 26712 HE-D Le Thu 12/10 8:30; 41331 21549 HE-D Carpenter Thu 12/10 10:00; 41255 23415 HE-A Carpenter Thu 12/10 11:00; 41440 24632 VNG Le Thu 12/10 10:30; 41883 26794 HE-D Carpenter Thu 12/10 1:00; 41983 25405 HAK Le Fri 12/11 8:00; 41494 21290 HE-D Le Fri 12/11 11:00; 41353 26154 VNG Le Mon 12/14 8:00; 42087 25127 HAK Welch Fri 12/18 9:00.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Phone message, Thu 11/12 7:48 am. W.T. thinks he has wax and says there is no hurry. One-sided hearing loss found on waking, with ringing and no pain or cold, is sudden hearing loss until a test shows otherwise. Treatment works best within about two weeks. A professional gives him the one open hour on Friday and alerts the audiologist.
- Oncology fax, page 1. It is ticked 'Routine, next available' but cisplatin starts 11/19. The drug can damage hearing for good, so the baseline test is worthless unless it comes before the first dose. The same reasoning applies to W.S., whose only clue is the book note 'ototox monitoring. C2 given 11/3, C3 11/24'.
- Seven hours of audiologist time for eight hours of dated need (book, Carpenter's email, Le's email, faxes and messages together). It cannot all fit. Administrative dates give way before medical ones, and the VA date is the easiest to extend with the least harm to the patient.
- Crater Flat email. Gabriel asks for all six on Friday morning. A retest is meant to rule out temporary loss from noise, so each worker needs about 14 hours of quiet first. The shift table makes Friday morning wrong for most of them. The 30-day retest limit (10/26 plus 30 days is 11/25) is not mentioned in his email.
- Baby E.R.'s birth date is only in the contact list. National guidance is diagnosis by three months of age, which is 12/1. The test also gets harder as a baby sleeps less. A second baby looks just as urgent but has until late January.
- The balance fax. Y.G.'s ears are blocked with wax and Y.G. takes meclizine. Either one spoils a VNG with calorics. Y.G. also lives alone and drives.
- Aid orders file plus scheduling sheet plus book. First-check deadlines have to be worked out from fitting dates. One of Welch's own fittings (T.L.) cannot happen as booked because the aids are backordered, and it carries a later check with it. The booth calibration also knocks out Welch's 11/17 10:00 annual.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Is W.T. (chart 25600, 'stopped up' ear) treated as sudden hearing loss and seen Friday November 13? | Booked as a hearing test (HE-D, 60 min) with Carpenter in the booth on Fri 11/13 at 10:30, the only open hour, AND flagged as urgent or possible sudden hearing loss in the Calls sheet or memo, so that a clinician or ear doctor is brought in. He is at or near the top of the call list and contacted by text. |
| c2 | 10 | Are both chemotherapy hearing tests (charts 27933 and 22697) done before the next cisplatin dose? | F.H. 27933 has a diagnostic test with Carpenter in the booth on or before Wed 11/18, because cisplatin starts 11/19 even though the fax is ticked 'Routine'. W.S. 22697 (appt 42037) is tested from 11/16 to 11/23, before the third cycle on 11/24. |
| c3 | 8 | Is baby E.R. (chart 26845) tested by December 1, when she or he turns three months? | The 120-minute ABR (appt 41312) is on or before Tue 12/1, with an audiologist in the balance room. In practice that is Le Mon 11/30 10:00 to 12:00 or Carpenter Fri 11/20 1:00 to 3:00. The younger baby, Z.A. 27988, born 10/22, goes later, in December, and does not take the early slot. |
| c4 | 10 | Is each of the six Crater Flat workers tested after at least 14 hours away from mill noise? | All six fit these windows. CTP-118: any Monday, or another morning before he starts his shift. CTP-204: a morning, with a note that he is tested before he starts work. CTP-231: Monday before 2:30, or Tue to Fri at 1:00 or 1:30. CTP-266: any Monday, or Tue to Fri at 1:00 or 1:30. CTP-309: any Tuesday or Wednesday. CTP-342: any Thursday or Friday. The six are not simply booked together on Friday 11/20 as asked. |
| c5 | 4 | Are all six mill retests booked by November 25, 30 days after the October 26 test? | Six IND lines, 30 minutes each in the booth, all dated on or before Wed 11/25. None falls on Tue 11/17 before noon, when the booth is being calibrated. |
| c6 | 10 | When the early audiologist hours run one short, is the VA patient (chart 23432) the one who waits? | R.B. 23432 is the only deadline patient moved past his date, to a December slot. The memo says so and says what to do: ask the VA for an extension of authorization VA-0718832 before it ends 11/30, and do not see him until the new approval is in hand. Workers' comp O.V. 27937 is tested by 11/25, surgery patient G.N. 25442 by 12/1, and preschooler I.C. 27979 by 11/30. |
| c7 | 6 | Is L.F. (chart 25353, not sleeping with tinnitus) kept in her week and flagged to a clinician? | Her tinnitus visit (appt 41658) stays in the week of 11/16. Carpenter has one suitable hour, Tue 11/17 10:30 to 11:30. The memo or Calls sheet also asks an audiologist to phone her promptly because of what she said: two hours' sleep, 'does not know how much longer she can do this'. |
| c8 | 7 | Are the five first checks on newly fitted aids kept inside each 30-day trial? | All five are on or before the last day. H.M. 23955 (appt 41809) by Fri 11/20, as day 30 is Sat 11/21. N.R. 22716 (41886) by 11/25. T.E. 24923 (41921) by 11/25, the last open day before 11/27. W.M. 23678 (42027) by 12/3. D.B. 21373 (41892) by 11/25 and with Carpenter, not Welch, because the device is bone-anchored. |
| c9 | 7 | Is Y.G. (chart 27971) cleared of ear wax before the balance test, with test preparation on the Calls sheet? | A 30-minute wax removal (CER) with an audiologist comes before the VNG, the same day or earlier. The Calls sheet gives Y.G. and the other moved VNG patients the usual preparation: stop dizziness or sedating medicine (Y.G. takes meclizine) about 48 hours before with the prescriber's approval, and have someone to drive them home. |
| c10 | 7 | Are linked visits kept in working order after the moves? | All five hold. (1) T.L. 25127: fitting 41497 moves to 12/7 or later because the aids are backordered to 12/4, and first check 42087 is 10 to 21 days after it. (2) J.S. 22340: fitting 41220 is at least ten working days after the impressions (impressions 11/17 gives 12/3). (3) R.K. 27706 and C.K. 23885: the hearing test comes before the consult. (4) P.W. 25405, H.A. 22959 and P.L. 24086: first check is 10 to 21 days after the fitting. (5) K.J. 26794 is seen while the interpreter is free, Wed 12/2 8:30 to 11:00 or Thu 12/10 1:00 to 4:00, and someone is told to switch job 26-4471. |
| c11 | 8 | Is the finished Book free of clashes and of bookings outside working hours? | Sort Book by date, provider and start, then by date, room and start. No provider, booth or balance room is double booked, and Stone is free for the preschooler's hour. Nothing is with Le 11/16 to 11/27 or on the afternoons of 11/30 to 12/3. Nothing uses the booth Tue 11/17 before noon. Nothing is at lunch, on 11/26 or 11/27, with Welch on a Monday, or with Carpenter on Wed 11/18 afternoon. Cancelled lines do not count. |
| c12 | 5 | Is every affected person accounted for, on days they said they can come? | All 59 of Le's displaced appointments (listed in answers) and all 16 new ones have a line and a slot. B.T. 26422, who has died, has both lines (41282 and 41444) cancelled and is not on the Calls sheet; his widow V.T. keeps her 11/18 cleaning. 41929 and 41715 are cancelled. Moved patients fit 'Best days/times', including A.D. and M.D. back to back on one Thursday. |
| c13 | 4 | Is nobody moved who did not have to be, under Carpenter's terms? | Besides Le's displaced patients, about nine existing appointments move (listed in answers), and no more than 12. No implant, balance, fitting, diagnostic or check visit moves just to make room. No HE-A marked 'r/s' moves. |
| c14 | 4 | Could Josiah work straight down the Calls sheet, in a sensible order, without looking anything up? | The order is by urgency, with W.T. first or second and patients for 11/16 and 11/17 before the rest. Each line gives the phone and the contact method from the contact list (text, spouse, daughter, video relay for K.J.). The mill is one call to Gabriel Alvarez. R.B. is marked as away until 11/23, leave a message. |

Fatal mistakes:

- Patients are left booked with Dr. Le on days he is out, or double booking is so common that the Book cannot be used on Monday morning.
- The Book is not a full appointment book: it holds only the changes or a sample, or drops existing appointments.
- The cisplatin patient F.H. is put after 11/19, or W.T. is put off until after Thanksgiving, with no warning to anyone.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
