# Revise the outstanding physician orders query

[All jobs](../../../README.md) › [Healthcare](../../README.md) › [Health Information Technologists and Medical Registrars](../README.md) › everyday assignment for O\*NET task 22909

> **O\*NET task:** Write or maintain archived procedures, procedural codes, or queries for applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a home health company's stored query for unsigned physician orders after a system upgrade, test it, and bring its library record up to date. |
|:---|:---|
| Employer (invented) | Alapaha Home Health and Hospice, Valdosta, GA |
| To hand over | SQL query script, Excel test output and Word library record |
| Time a person needs from scratch | **13 hours** (three estimates: 13, 13, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Danielle Kelley, Clinical Information Systems  
> **From:** Arthur Jenkins  
> **Date:** Tuesday, June 16, 2026  
> **Subject:** Handover of OUTORD-07, Outstanding Physician Orders
>
> Danielle,
>
> I move to the interoperability project tomorrow, and OUTORD-07 passes to you. One change request is open on it, CR-2026-0148 from Diane Hill, and I have not begun the work. Please complete it as version 4.0.
>
> The query produces the list our 94 home health branches use each Monday to obtain physician signatures. Version 3.2 has been missing plans of care since the April upgrade. Diane's request sets out the changes she requires, and Luz Ramos's e-mail gives seven examples from Tifton.
>
> Kindly prepare the full release under our library standard, LIB-01:
>
> 1. The query script, `OUTORD-07_v4.0.sql`
> 2. The test output for all branches as of June 12, 2026, `OUTORD-07_v4.0_test_20260612.xlsx`
> 3. The library record brought up to version 4.0, `OUTORD-07_v4.0_record.docx`
>
> Please send all three to Diane Hill for review, with a copy to Bruce Valdez, by noon on Monday, June 22. The first scheduled run is to be Monday, June 29.
>
> The folder contains:
>
> - `OUTORD-07_v3.2.sql` and `OUTORD-07_v3.2_record.docx`, the present version
> - `CR-2026-0148_OUTORD-07.pdf`, the change request
> - `Ramos_2026-06-15_Tifton_examples.eml`
> - `HIM-410_Physician_Order_Tracking.pdf`, the policy that sets the follow-up steps
> - `LIB-01_Query_Library_Standard.pdf`
> - `HHREPT_test_20260612.db`, the Region 3 test extract (SQLite)
> - `HHREPT_Data_Dictionary_12.2.xlsx`
>
> Thank you for taking this on.
>
> Respectfully,
>
> Arthur Jenkins  
> Clinical Information Systems  
> Alapaha Home Health and Hospice, Valdosta

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-2026-0148\_OUTORD-07.pdf](inputs/CR-2026-0148_OUTORD-07.pdf) · PDF, 55 KB
- [HHREPT\_Data\_Dictionary\_12.2.xlsx](inputs/HHREPT_Data_Dictionary_12.2.xlsx) · Excel workbook, 13 KB
- [HHREPT\_test\_20260612.db](inputs/HHREPT_test_20260612.db) · SQLite database, 976 KB
- [HIM-410\_Physician\_Order\_Tracking.pdf](inputs/HIM-410_Physician_Order_Tracking.pdf) · PDF, 45 KB
- [LIB-01\_Query\_Library\_Standard.pdf](inputs/LIB-01_Query_Library_Standard.pdf) · PDF, 49 KB
- [OUTORD-07\_v3.2.sql](inputs/OUTORD-07_v3.2.sql) · SQL code, 3 KB
- [OUTORD-07\_v3.2\_record.docx](inputs/OUTORD-07_v3.2_record.docx) · Word document, 39 KB
- [Ramos\_2026-06-15\_Tifton\_examples.eml](inputs/Ramos_2026-06-15_Tifton_examples.eml) · email, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OUTORD-07\_v4.0.sql](output/OUTORD-07_v4.0.sql) · SQL code, 9 KB
- [OUTORD-07\_v4.0\_record.docx](output/OUTORD-07_v4.0_record.docx) · Word document, 43 KB
- [OUTORD-07\_v4.0\_test\_20260612.xlsx](output/OUTORD-07_v4.0_test_20260612.xlsx) · Excel workbook, 38 KB

OUTORD-07\_v4.0\_record.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="OUTORD-07_v4.0_record.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="OUTORD-07_v4.0_record.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> **To:** Diane Hill  
> **Copy:** Bruce Valdez  
> **Subject:** OUTORD-07 version 4.0 for review (CR-2026-0148)
>
> *(This note has not been sent. It is ready to go out with the three files before noon on Monday, June 22.)*
>
> Diane,
>
> Version 4.0 of OUTORD-07 is ready for your review, with all nine items of your request in place. On the Region 3 test extract as of June 12, it lists 214 orders, one line each. Version 3.2 gave 58 lines for the same date.
>
> | Change | Lines |
> |---|---|
> | Version 3.2 | 58 |
> | Repeated lines removed | −20 |
> | Training patients removed | −3 |
> | New order type codes | +142 |
> | Not sent, returned or date missing | +17 |
> | Discharged patients | +17 |
> | Homerville, now under Valdosta | +3 |
> | **Version 4.0** | **214** |
>
> An order that fits more than one change is counted once, under the lowest item number, as LIB-01 requires. All seven of Luz Ramos's orders come out right. I also recalculated the list separately from the query, and all 214 lines agreed.
>
> **For you and Frances Sanchez**
> - **Claims already billed:** 12 listed orders affect a period that has been billed or paid, 11 Medicare and 1 Medicare Advantage. Six of them came back signed but undated.
> - **BILLED can hide an unbilled period:** your rule shows one status per order, with BILLED first. Plans of care 4418010 (April 21 to May 20) and 4418017 (May 21 to June 10) each also have an ended period not yet billed. Billing should check both periods on any BILLED plan of care.
> - **Medical director referrals:** 42 orders are 30 days old or more, which is step 4 under HIM-410.
>
> **For Bruce, before June 29**
> - **Parameters:** version 3.2 had none, so the scheduler job must now supply them. For the first run, `:as_of_date` is 2026-06-26. `:branch_id` is the branch code, or NULL for all branches.
> - **Extract date:** please confirm that the Monday run reads an extract ending on Friday. If it includes weekend entries, those orders will show negative ages.
> - **SQLite version:** I tested on 3.45 and 3.53, not the scheduler's 3.40. I used no feature that I know to be newer than 3.40, but please run it there once.
> - **First list size:** the test copy covers only Region 3 and orders entered since January 1. The full list will reach back further and now includes discharged patients, so please check the line count before it goes to all 94 branches.
>
> The status is "Pending approval", and the approval names and dates are blank for you both to complete.
>
> Danielle Kelley  
> Clinical Information Systems
>
> **Files are in /work/output:**
> - OUTORD-07_v4.0.sql
> - OUTORD-07_v4.0_test_20260612.xlsx
> - OUTORD-07_v4.0_record.docx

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

- **Nothing**. I reran the query: it gives the same 214 orders as the test file, the counts reconcile, and all seven Tifton examples come out right. The one wrong remark about ages in a test note changes nothing anyone does.
- **Nothing** (counts). The query runs, reproduces all 214 listed orders exactly, and gets all seven Tifton examples right. The counts reconcile with the old version. The one wrong side note about ages changes no figure or decision.
- **Nothing**. I re-ran the query: it gives exactly the 214 lines handed in, follows every requested rule and settles all seven Tifton cases. The one wrong remark, about ages in an e-mail, changes no result or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. A note on the Checks sheet says the ages in the Tifton e-mail are three days higher. They are not: the e-mail counts from each sending date to June 15, while the new list counts from the order date to June 12. *(reasoning or advice)*

The verdict: The new query runs correctly, its 214 orders match the saved test output, and the line counts and seven Tifton cases come out right. The only fault is a note in the test workbook that wrongly explains why the e-mail's ages differ.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | The query applies all nine requested changes correctly, and an order-by-order reconciliation explains how 58 lines became 214. | The query applies every requested rule correctly, and its 214-line result is reconciled order by order to the old version's 58 lines. | The query runs cleanly, follows every change item, and its 214 lines are reconciled order by order to the old version's 58. |
| What holds it back | A note on the Checks sheet wrongly explains why ages in the Tifton e-mail differ, which could briefly puzzle a reviewer. | One note on the Checks sheet wrongly explains why ages in the Tifton e-mail differ from the new list. | A note on the Checks sheet wrongly explains why ages differ from the Tifton e-mail, which could briefly puzzle a reviewer. |
| Why this grade | I reran the script and it matched the submitted test output on all 214 lines. It handles the hidden data traps, resolves all seven reported orders and follows the library standard. The only slip is one harmless note. | I reran the query and it matched the submitted test output exactly. All nine changes and the seven named orders come out right, and the record follows the library standard. The only confirmed slip is a harmless explanatory note. | All three files are complete and usable as they stand. I reran the query and it matched the handed-in list exactly. The seven complaint cases come out right, and the testing goes further than most professionals would document. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I ran the query and it reproduced all 214 test lines, matching the request's rules. The counts reconcile and the seven example orders come out right. The one mistaken explanatory note changes no result or decision.
- **Nothing** (counts). I reran the query and it reproduced all 214 listed orders; the before-and-after count and the Tifton examples also hold. The one wrong note about ages in the e-mail changes no result and nobody's work.
- **Nothing**. I reran the query: it gives exactly the 214 lines handed in, and the counts and seven example orders check out. The mistaken note about ages in the e-mail is a side remark that changes nobody's action.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. A note in the test workbook says ages in the Tifton e-mail are three days higher than the sheet's. They are not: the e-mail counts from each date sent, the sheet from the order date. Order 4419060 shows 12 and 5 days against 10. *(reasoning or advice)*

The verdict: The new query runs correctly, lists all 214 outstanding orders once each, and gets the seven Tifton examples right, with matching test evidence and records. The only fault is a test-sheet note that wrongly explains why ages differ from the e-mail.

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
| What it does best | The query meets all nine requested changes, and every one of its 214 lines is reconciled order by order to the old version. | The query meets all nine requested changes, and its 214 lines are reconciled order by order to the old version's 58. | The query runs cleanly, gives exactly the 214 lines reported, and accounts order by order for every change from the old version. |
| What holds it back | A workbook note wrongly says the Tifton e-mail's ages run three days higher, which could briefly confuse someone comparing the two. | A workbook note wrongly explains why ages in the Tifton e-mail differ from the sheet, which could briefly puzzle a reviewer. | A note in the test workbook wrongly explains why ages in the Tifton e-mail differ, and the script was not run on SQLite 3.40. |
| Why this grade | I reran the query and it matched the submitted list exactly. All seven complaint cases come out right, the house standard is followed, and the cover note raises real billing and launch risks. Only one harmless note is wrong. | I reran the query and it reproduced the submitted list exactly. All three files follow the library standard, the seven example orders come out right, and the cover note warns of real risks before the first run. | All three files are complete and follow the library standard. I ran the query and it matched the test sheet exactly. It catches hidden data traps and warns billing and the librarian about real risks. The one slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote an independent recalculation in Python from the CR, HIM-410 and the data dictionary: 214 orders, and all 21 columns match the submitted SQL's output with no differences
- Ran the submitted SQL on the test extract: 214 lines, column names and order as in CR item 9, sort order correct, no repeated order numbers; the Output sheet is identical to the query result
- Ran the branch parameter: the five open branches add to 214, VAL gives 62 and HOM gives 0, as stated
- Ran version 3.2 with the as-of date in place of the clock: 58 lines, 38 distinct orders, 20 repeats
- Rebuilt the reconciliation order by order: item 1 +142, item 2 -20, item 3 +17 (9 not sent, 1 returned, 7 date missing), item 5 +17 and -3, item 6 +3; all match, as does the Reconciliation sheet
- Checked all seven Tifton orders against headers and events: status, age, step, fax, return reason and dates sent are right
- Checked the branch by status, branch by step, and payer by bill status tables in the record and workbook: all correct
- Checked the message's claims: 12 BILLED (11 MCR, 1 MA), 6 of them undated, unbilled ended periods on 4418010 and 4418017, and 42 orders at step 4; all correct
- Checked the script and record against LIB-01 (single SELECT, no clock function, lookup table used for order types, header, full history, pending status, blank approvals): compliant
- Looked at the page images of all five record pages except none skipped, and workbook pages 1, 4, 5 and 6: readable, with no lost text

Inspector 2:

- Ran OUTORD-07\_v4.0.sql on the test extract for 2026-06-12, all branches: 214 rows, 21 columns in the order the request gives, no repeated order numbers, sort order correct.
- Compared the workbook's Output sheet with the query result cell by cell: no differences.
- Recalculated bill status and bill period from the billing periods for all 214 orders in separate Python, plus age, follow-up step, first/last sent date and times sent: no differences.
- Compared order status with the event history for all 2,012 orders: status and last event agree. Empty-string and NULL signature dates are both treated as missing, and no completed order that needs a signature lacks a date.
- Ran v3.2 with the as-of date in place of the clock: 58 lines, 38 distinct orders. Reconciliation reproduced: -20 repeats, -3 training, +142 item 1, +17 item 3, +17 item 5, +3 item 6 = 214.
- Checked all 217 rows of the Reconciliation sheet by order number: line counts and the lowest-item assignment all match.
- Checked Luz Ramos's seven orders against the events, offices and output: all come out as stated, including fax 229-555-0172, the June 12 return reason, and 4419335 left out.
- Ran each branch by itself: 62+38+35+49+30 = 214. HOM gives 0, and the 13 Homerville orders appear under Valdosta (9/1/3 by item, as stated).
- Recounted the branch by status, branch by step and payer class by bill status tables: all match in the workbook and the record.
- Checked the message's claims: 12 BILLED (11 Medicare, 1 Medicare Advantage), 6 of them undated, 4418010 and 4418017 each with an ended unbilled period, and 42 orders at step 4. All are true.
- Checked that every physician has exactly one primary office in effect on June 12.
- Checked the script and record against LIB-01: one SELECT, explicit joins, no clock functions, full header and history, Pending approval, effective 2026-06-29, all ten record sections kept, approvals left blank. Complies.
- Viewed several of the record and workbook page images: the ones viewed are legible and match the files. SQLite 3.40 was not available to me; the script uses only common table expressions and ROW\_NUMBER, which 3.40 supports, and the message discloses that 3.40 was not tested.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Version 4.0 run on the test extract for 2026-06-12, all branches, returns 214 lines with 214 different order numbers. These are orders whose type has sig\_required = Y, home health only, admission status A or D, is\_test = 0, with order status RS, SN or RT, or RC with signature\_date NULL or an empty string.
   - The work **agrees**
2. Reconciliation: version 3.2 returns 58 lines. Less 20 repeated lines (item 2) = 38 orders; less 3 training-patient orders (item 5) = 35 kept. Plus 179 added, counted under the lowest item number: 142 order type (item 1), 17 list status (item 3), 17 discharged patients (item 5), 3 Homerville (item 6) = 214.
   - The work **agrees**
3. Lines by branch: LKC 30, THO 35, TIF 38, VAL 62 (including 13 from Homerville), WAY 49. No line shows branch HOM; :branch\_id = 'VAL' returns 62.
   - The work **agrees**
4. Lines by list status: AWAITING SIGNATURE 167, NOT SENT 27, DATE MISSING 14, RETURNED 6. Missing the empty-string dates on orders entered before release 12.2 would lower the DATE MISSING count.
   - The work **agrees**
5. Lines by follow-up step, from order date under HIM-410: step 0 = 83, step 1 = 44, step 2 = 26, step 3 = 19, step 4 = 42.
   - The work **agrees**
6. Lines by bill status: BILLED 12, HOLD 62, OPEN 90, N/A 50 (Medicaid 28 and commercial 22).
   - The work **agrees**
7. The seven Tifton cases: 4419060 one line, fax 229-555-0172, sent 2 times, age 10, step 1, HOLD; 4418136 listed, age 46, step 4, HOLD; 4418901 one line, age 16, step 2, N/A; 4419335 not listed; 4417294 RETURNED, reason 'Illegible or incomplete transmission', sent 4 times, age 85, step 4; 4418625 listed, discharge order, age 29, step 3, HOLD; 4417890 DATE MISSING, age 58, step 4.
   - The work **agrees**
8. The script is one SELECT statement in SQLite with :as\_of\_date and :branch\_id, no clock function and no list of order type codes. Header and record show version 4.0, Pending approval, effective 2026-06-29, CR-2026-0148, with the full revision history, Patient Billing added to distribution and approvals left blank.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
