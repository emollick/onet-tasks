# Review two days of MRI orders

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Magnetic Resonance Imaging Technologists](../README.md) › everyday assignment for O\*NET task 23974

> **O\*NET task:** Review physicians' orders to confirm prescribed exams.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check 28 patients' MRI orders against bookings, screening calls and protocols, then complete the review worksheet and write clarification requests to the ordering providers. |
|:---|:---|
| Employer (invented) | Makiki Ridge Orthopaedic & Spine Associates, Honolulu, HI |
| To hand over | Completed Excel order review worksheet (two days) and one Word file of six clarification requests |
| Time a person needs from scratch | **4.5 hours** (three estimates: 4.5, 4.5, 4.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing; Gemini 4 Hydrogen: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Frances Kelley <fkelley@makikiridgeortho.com>  
> **To:** Dwight Mitchell <dmitchell@makikiridgeortho.com>  
> **Cc:** Carmen Martinez <cmartinez@makikiridgeortho.com>  
> **Date:** Tuesday, October 13, 2026, 7:34 AM  
> **Subject:** Order review for Thursday and Friday
>
> Hi Dwight,
>
> Happy Tuesday! Can you do the order review for Thursday and Friday today? I know Friday is a day early, but I'm out tomorrow and you're on the magnet all day, so let's just get both done. 28 patients, one of them with two exams.
>
> Carmen pulled everything this morning: the orders (Dr. Burns's faxes are mixed in, in schedule order), the MR1 schedule, and her pre-screen calls. She cut the names to initials since it's all going by email, so go by MRN and DOB. I threw in the order review procedure and the protocol guide too, plus the two blank forms.
>
> What I need back by end of day:
>
> 1. The MR-07A worksheet, filled in for both days (Excel). Every patient gets a row with the exam we're actually running, the protocol, contrast and dose if there is any, minutes, prep, and a status.
> 2. The clarification requests for whatever has to go back to a provider, on the MR-07B form, one page each, all in one Word file. Date them today. Carmen will fax them first thing tomorrow, so they should be ready to go as is. Just type your name on the requested-by line.
>
> Don't move anybody on the schedule, please. Carmen does that from your sheet once she sees which ones need more time. Dr. Bryant and I will go through the HOLDs from the sheet too, so no separate note for us.
>
> Oh, and the coffee machine is fixed, finally. Thank you!!
>
> Frances
>
> Frances Kelley  
> Imaging Manager, MR Safety Officer  
> Makiki Ridge Orthopaedic & Spine Associates

Files that came with it ([all of them as text](inputs-as-text.md)):

- [MR-07A\_order\_review\_worksheet\_BLANK.xlsx](inputs/MR-07A_order_review_worksheet_BLANK.xlsx) · Excel workbook, 9 KB
- [MR-07B\_clarification\_request\_BLANK.docx](inputs/MR-07B_clarification_request_BLANK.docx) · Word document, 37 KB
- [MR-07\_order\_review\_procedure.docx](inputs/MR-07_order_review_procedure.docx) · Word document, 38 KB
- [MR1\_schedule\_2026-10-15\_and\_16.xlsx](inputs/MR1_schedule_2026-10-15_and_16.xlsx) · Excel workbook, 9 KB
- [MRI\_exam\_and\_protocol\_guide.pdf](inputs/MRI_exam_and_protocol_guide.pdf) · PDF, 11 KB
- [MRI\_orders\_2026-10-15\_and\_16.pdf](inputs/MRI_orders_2026-10-15_and_16.pdf) · PDF, 433 KB
- [prescreen\_calls.csv](inputs/prescreen_calls.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MR-07A\_order\_review\_2026-10-15\_and\_16.xlsx](output/MR-07A_order_review_2026-10-15_and_16.xlsx) · Excel workbook, 14 KB
- [MR-07B\_clarification\_requests\_2026-10-13.docx](output/MR-07B_clarification_requests_2026-10-13.docx) · Word document, 39 KB

MR-07B\_clarification\_requests\_2026-10-13.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MR-07B_clarification_requests_2026-10-13.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="MR-07B_clarification_requests_2026-10-13.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Frances,
>
> Both days are reviewed. The worksheet has all 28 patients, one tab per day, and the six clarification requests are dated today and ready for Carmen to fax.
>
> | Status | Count | Patients |
> |---|---|---|
> | CONFIRMED | 15 | Ready to scan |
> | FIX BOOKING | 5 | L.N., S.H. (Thu); H.I., Y.T., Z.M. (Fri) |
> | CLARIFY | 6 | D.A., V.C., B.M. (Thu); A.D., O.R., J.U. (Fri) |
> | HOLD | 2 | R.F. (Thu); U.A. (Fri) |
>
> **HOLDs**
> - **R.F., Thursday 12:30:** His eGFR is 26 and the order is with contrast, so Dr. Bryant has to decide. You're out tomorrow, so can you catch her today? If she drops the contrast, Aisha Little has to sign an amended order before we scan.
> - **U.A., Friday 12:30:** He has a spinal cord stimulator and doesn't know the make or model. Carmen should start on the implant card and the outside facility's records now.
>
> **Clarification requests**
> - **D.A. (Dr. Morales):** The question is recurrent disc vs scar, but the order is without contrast.
> - **V.C. (Dr. Burns):** A shoulder was ordered for a pec major tear.
> - **B.M. (Dr. Hunter):** The order says right knee; everything else says left.
> - **A.D. (Dr. Burns):** The order isn't signed.
> - **O.R. (Dr. Burns):** The order says "with contrast" for a labral tear but doesn't say arthrogram. Please keep the 09:30 injection hold.
> - **J.U. (Dr. Hicks):** The order will be 199 days old on the scan date.
>
> **For Carmen**
> - **Thursday replies:** These are due by noon tomorrow, so D.A., V.C. and B.M. should go out first. All three would also need an authorization change once signed.
> - **Start now:** Authorization changes for S.H., H.I., Y.T. and Z.M. don't depend on a provider. H.I. is the patient with two exams; only the L-spine was booked.
> - **Need more time:** D.A., L.N., V.C. and S.H. on Thursday, and H.I. and Y.T. on Friday. I moved nobody.
> - **Thursday is tight:** If everything goes as proposed, it needs 540 minutes, which is all the magnet time we have. The morning alone is 45 minutes over.
>
> **Please note**
> - Contrast doses use the weights patients gave on the pre-screen calls, so we'll confirm them on arrival.
> - I put H.I.'s IV in the left arm because of her right mastectomy. That's my call, not from the guide.
> - The faxes show initials, DOB and MRN, same as the copies I was sent.
>
> Files are in output/:
> - MR-07A_order_review_2026-10-15_and_16.xlsx
> - MR-07B_clarification_requests_2026-10-13.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 28 patients are covered. Exams, contrast doses, times and statuses match the orders, schedule and clinic rules. The six fax requests go to the right doctors with correct details and are ready to send.
- **Nothing** (counts). All 28 patients are covered, and exams, sides, doses, times and statuses match the orders and house rules. The six provider requests are correctly addressed, dated and ready to fax.
- **Nothing**. Every patient has a complete row. Exams, sides, contrast doses, times and statuses match the orders, schedule, calls and clinic rules. The six provider requests are correct, one page each, and ready to fax.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 28 patients are reviewed correctly, including the wrong-side knee, the unsigned and expired orders, the kidney and stimulator holds, and the contrast doses. The six provider requests are accurate and ready to fax. No mistakes were found.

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
| What it does best | It catches every order, booking and safety problem across 28 patients, with correct statuses, doses, times and authorization changes. | Every one of the 28 patients gets the right status, protocol, dose and time, with the hidden order and booking conflicts all caught. | It catches every mismatch between orders, bookings and patient calls, gives each the right status, and works out contrast doses correctly. |
| What holds it back | Some worksheet notes are dense and the print is small, so the front desk must read closely to pull out each booking fix. | Notes on the problem rows are dense, and the wide worksheet prints in very small type. | Some notes cells pack several instructions into small, dense text, so the front desk must read closely to pick out its own tasks. |
| Why this grade | Wrong-side, unsigned, expired and wrong-exam orders were all caught and sent to the right person. Contrast doses check out, and the six faxes are ready to send. Most technologists would miss or mislabel something across 28 patients. | It catches the wrong-side knee, unsigned and expired orders, missing spine booking, kidney risk and unknown stimulator. Contrast doses check out, and the six fax pages can go out as they are. Most technologists would miss something. | All 28 patients are handled correctly, including the wrong-side knee, unsigned and expired orders, kidney risk and unidentified stimulator. The six fax pages can go out as they are. Most technologists would miss or misfile something. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 28 patients are reviewed correctly against orders, bookings and phone screens. Doses, times and safety holds check out, and the six fax requests are complete, correctly addressed and ready to send.
- **Nothing** (counts). All 28 patients are covered. Exams, doses, times and statuses match the orders, bookings and clinic rules. The six one-page provider requests are accurate, dated and ready to fax.
- **Nothing**. All 28 patients are reviewed correctly against the orders, bookings and safety calls. Doses and times check out, the right cases are held or queried, and the six one-page requests are ready to fax.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 28 patients are reviewed correctly: every wrong booking, unclear order and safety hold is caught, and the contrast doses and scan times check out. The six provider requests are accurate and ready to fax. No mistakes were found.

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
| What it does best | It catches every order, booking and safety problem across 28 patients and sends each to the person who can fix it. | It catches every order, booking and safety problem across 28 patients and sends each to the right person under the department's own rules. | It catches every order, booking, safety and expiry problem across 28 patients and sends each to the right person with the right fix. |
| What holds it back | Some notes and prep cells are packed with text, so the front desk has to read closely to pull out each action. | Some worksheet notes are long and print very small, so the front desk must read closely to pick out its own actions. | Some worksheet notes are dense in small cells, and the arthrogram request leaves out the separate injection procedure codes. |
| Why this grade | Exams, doses, times and statuses match the orders and clinic rules, and the six faxes are ready to send. Most technologists reviewing 28 patients in a day would miss or misfile at least one item. | Statuses, contrast doses, scan times and authorization changes match the source files. The six fax forms are ready to send. The message flags urgent decisions and the overfull Thursday morning, which many busy technologists would miss. | Every patient has the right exam, dose, time and status. The six provider requests can be faxed as they are. Most working technologists would miss or misroute at least one of these traps. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read all 28 orders, including the five scanned Burns faxes as images, and worked out code, protocol, contrast, status and auth flag for each: all 28 rows agree with the worksheet.
- Compared time, initials, provider, order number, booked code and booked minutes with the MR1 schedule by script: no differences.
- Recalculated gadoterate doses from pre-screen weights at 0.2 mL/kg, rounded to 0.5 mL: 17.0, 19.0, 15.5, 12.5 and 14.0 mL, all correct and under 20 mL.
- Checked day totals: 480 booked and 540 needed Thursday, 480 booked and 525 needed Friday. The formulas are intact.
- Checked the message's capacity claim: 540 magnet minutes Thursday, and a morning need of 315 against 270, which is 45 over. Correct.
- Checked order ages: J.U. is 199 days on the scan date, all others are within 180. A.D. is the only unsigned order.
- Checked arrival times (15, 30 or 45 minutes early, 30 for the sedative), CGM removal, implants and eGFR date against the procedure and guide: correct.
- Checked the six MR-07B pages for fax numbers, DOB, MRN, order numbers and dates, quoted text, reply deadlines and suggested exams: all match the sources.
- Checked status counts and patient lists in the message (15, 5, 6 and 2): they match the worksheet.
- Rendered both files: one page per day sheet and one page per request, with no clipped or overlapping text.

Inspector 2:

- Matched all 28 patients' initials, DOB, MRN, order number, provider, time, booked code and booked minutes across the orders, schedule, pre-screen calls and worksheet with code: no mismatches (Dr. Burns's 5 faxes read by eye)
- Worked out the status of every patient from MR-07 independently: 15 CONFIRMED, 5 FIX BOOKING, 6 CLARIFY, 2 HOLD, the same as handed in
- Checked code, CPT, side, minutes and protocol on every row against the exam and protocol guide: all agree
- Recalculated the IV gadoterate doses at 0.1 mmol/kg, rounded to 0.5 mL: 17.0, 19.0, 15.5, 12.5 and 14.0 mL, all correct; arthrogram volumes of 12 mL are correct
- Checked arrival times (15, 30 and 45 min early), sedative, glucose sensor, implant and allergy handling: all follow the procedure and guide
- Checked the authorization change flags and authorization numbers against the schedule, with Medicare as N: correct
- Traced the day totals: 480/540 for Thursday and 480/525 for Friday, with formulas intact; Thursday morning 315 min against 270 available is 45 over, as the message says
- Checked the age of J.U.'s order: 199 days, over the 180-day limit; all other orders are in date, and only A.D.'s is unsigned
- Compared the six MR-07B requests with the orders and the contact table: quotes, fax numbers, order dates, reply deadlines and suggested exams are right, with one page each and the technologist's name typed
- Looked at a fresh render of both worksheet tabs and at the request form pages: no cut-off or overlapping text found

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **Gemini 4 Hydrogen (Google): nothing**. All 28 patients' orders, safety checks, contrast doses, schedules, and insurance needs are accurately reviewed across both days, and all six provider clarification forms are complete, properly formatted, and ready to fax as is.

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. All 28 worksheet rows and six clarification forms match the orders, schedule, protocol guide and pre-screen; codes, sides, contrast doses, minutes, prep and statuses are correct, and the forms are complete and ready to fax.
- **GPT-6.1 Terra (OpenAI): nothing**. The worksheet covers both days and identifies the necessary booking corrections, holds and provider clarifications. The six completed requests are ready to fax.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Status counts over 28 patients: 15 CONFIRMED, 5 FIX BOOKING, 6 CLARIFY, 2 HOLD (Thursday 8/2/3/1, Friday 7/3/3/1).
   - The work **agrees**
2. CLARIFY, six requests: D.A. 198306 L-spine ordered without contrast for recurrent disc vs scar after L4-5 microdiscectomy, suggest LS-WWO 72158, 45 min, 17 mL; V.C. 210051 shoulder ordered but reason is pectoralis tear, suggest CHEST-PEC 71550, 45 min; B.M. 192874 order and booking say right knee but diagnosis, reason and patient say left, suggest left KNEE-WO; A.D. 210058 left knee referral unsigned; O.R. 210062 left hip 'with contrast' for labral tear does not say arthrogram, suggest HIP-ARTH 73722; J.U. 168835 order dated 03/31/2026 is 199 days old at scan (limit 180), needs renewal.
   - The work **agrees**
3. FIX BOOKING, five: L.N. 151920 HIP-WO to HIP-MARS left, 30 to 45 min, same CPT 73721; S.H. 200619 right hip to HIP-BIL 73721-50, 30 to 45 min; H.I. 179940 add missing TS-WWO 72157 to LS-WWO, 45 to 75 min; Y.T. 207092 THIGH-WO 73718 to LE-MASS 73720, 30 to 45 min; Z.M. 209803 HAND-WO 73218 to DIGIT-WO 73221, stays 30 min.
   - The work **agrees**
4. HOLD, two: R.F. 187265 left foot without and with contrast, eGFR 26 on 10/05/2026, goes to Dr. Bryant for the contrast decision; U.A. 194703 spinal cord stimulator of unknown make and model, goes to MR Safety Officer Frances Kelley until device make, model and 1.5T conditions are on file.
   - The work **agrees**
5. IV gadoterate at 0.2 mL/kg from weight in lb, rounded to 0.5 mL: E.V. 78.0 kg 15.5 mL; H.I. 62.1 kg 12.5 mL, a single dose covering both spine regions; Y.T. 70.8 kg 14 mL; R.F. 96.2 kg 19 mL if Dr. Bryant approves; D.A. 83.9 kg 17 mL if the order is amended. J.K. gets 12 mL intra-articular, no IV.
   - The work **agrees**
6. Protocols chosen within the booked code, no provider contact needed: M.O. forefoot; C.P. Achilles; N.L. hamstring origin; W.G. elbow distal biceps with FABS view; I.N. midfoot for Lisfranc; Q.E. SI joints under PEL-WO 72195; L.K. C-spine hardware; X.B. tib-fib stress.
   - The work **agrees**
7. Minutes booked are 480 each day. Minutes needed with the proposed exams are 540 Thursday (D.A., L.N., V.C., S.H. +15 each) and 525 Friday (H.I. +30, Y.T. +15).
   - The work **agrees**
8. Authorization change Y for seven: D.A. 72148 to 72158, V.C. 73221 to 71550, B.M. RT to LT, S.H. one side to both, H.I. add 72157, Y.T. 73718 to 73720, Z.M. 73218 to 73221. N for all others, including the Medicare patients. Clarification replies are due noon 10/14 for Thursday scans and noon 10/15 for Friday scans.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
