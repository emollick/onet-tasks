# Customize the equipment checkout workbook for loaners

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer User Support Specialists](../README.md) › everyday assignment for O\*NET task 1296

> **O\*NET task:** Modify and customize commercial programs for internal needs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Adapt a purchased Excel equipment checkout workbook to a company's IT loaner pool rules, branding and loan slip, then load its devices and 2026 loans. |
|:---|:---|
| Employer (invented) | Dunstan & Hale Building Supply (regional building-supply chain, over 5,000 employees), Portland, ME |
| To hand over | Customized Excel workbook (DH\_Loaner\_Pool.xlsx), loaded with data |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **30 minutes**, so 96.9% of a person's time is saved (three judges: nothing, nothing, 20 minutes; three more on the confirmed mistake: 25 minutes, 30 minutes, 30 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Teresa Wright <teresa.wright@dunstanhale.com>  
> **To:** Jessica Moore <jessica.moore@dunstanhale.com>  
> **Cc:** Tunde Miller <tunde.miller@dunstanhale.com>  
> **Date:** Tuesday, March 17, 2026, 8:12 AM  
> **Subject:** Gridwell checkout workbook, set up for the loaner pool
>
> Jessica,
>
> We bought the Gridwell Equipment Checkout workbook for the loaner pool. Out of the box it doesn't fit how we lend. Please customize it and load our data so the four counters can start using it Monday, March 23.
>
> Tunde wrote up what has to change after talking to the other sites. Work from his list. I've approved all of it.
>
> Attached:
>
> - Gridwell_Equipment_Checkout_4.2.xlsx, the workbook as purchased
> - Gridwell_Quick_Guide_4.2.pdf, their admin guide
> - Loaner_Workbook_Changes.docx, Tunde's list
> - AssetExport_LoanerPool_20260316.csv, the pool from the asset system
> - Loaner_signout_2026.xlsx, the sign-out spreadsheet through close of business Monday the 16th
> - DH_logo.png
>
> Send me one finished workbook, DH_Loaner_Pool.xlsx, with our devices and this year's loans in it. Build it from the Gridwell file, don't start over. It has to work in desktop Excel. No macros, since policy blocks them on the shared site.
>
> Set the as-of date to March 16, 2026 so I can check the counts against Tunde's. I'll clear it before we go live. Leave the loan slip on L26-0188 so I can print one and see how it looks.
>
> I need it by end of day Thursday. The sign-out spreadsheet stays in use until then, and Tunde will add this week's loans to yours on Friday.
>
> Teresa
>
> Teresa Wright  
> Manager, IT Service Desk  
> Dunstan & Hale Building Supply, Portland, ME

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AssetExport\_LoanerPool\_20260316.csv](inputs/AssetExport_LoanerPool_20260316.csv) · CSV table, 16 KB
- [DH\_logo.png](inputs/DH_logo.png) · picture, 28 KB
- [Gridwell\_Equipment\_Checkout\_4.2.xlsx](inputs/Gridwell_Equipment_Checkout_4.2.xlsx) · Excel workbook, 43 KB
- [Gridwell\_Quick\_Guide\_4.2.pdf](inputs/Gridwell_Quick_Guide_4.2.pdf) · PDF, 6 KB
- [Loaner\_Workbook\_Changes.docx](inputs/Loaner_Workbook_Changes.docx) · Word document, 39 KB
- [Loaner\_signout\_2026.xlsx](inputs/Loaner_signout_2026.xlsx) · Excel workbook, 20 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DH\_Loaner\_Pool.xlsx](output/DH_Loaner_Pool.xlsx) · Excel workbook, 564 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Teresa,
>
> DH_Loaner_Pool.xlsx is ready. It is built from the Gridwell file with all of Tunde's list done, no macros, the as-of date set to March 16, and the slip on L26-0188.
>
> I had no copy of Excel here, so I checked the calculations and print layout in LibreOffice. Before you share it, please open it in desktop Excel, type a tag that is already on loan (DH-20135) into the first empty log row to see it refused, and print the slip.
>
> **Counts as of March 16, to check against Tunde's**
>
> | Devices | Available | On loan | Needs wipe | In repair |
> |---|---|---|---|---|
> | 128 | 67 | 52 | 4 | 5 |
>
> - **Overdue:** 13 of the 52 on loan are overdue: 3 at Reminder, 6 at Manager notice and 4 at Report to Security.
> - **Loans:** All 230 are in, L26-0001 to L26-0230. I recalculated every due date, status and stage separately from the source files, and they matched.
> - **Left out:** 11 devices marked Disposed. None of them appear in this year's loans.
> - **Cleaned up:** 16 asset tags are now in DH-20417 style.
>
> **For Tunde on Friday**
> - Enter returns and wipes before new loans. DH-20400, DH-20560, DH-20755 and DH-20835 are waiting for a wipe, and the log refuses them until a wiped date is in.
> - Excel does not check pasted entries. I added a "Check this row" column to the log that flags bad ones, and it is empty for all 230 loans now. Paste values only, with techs' full names.
>
> **Good to know**
> - **Going live:** Clear the as-of date on Settings (cell C10). Until you do, Dashboard shows "fixed on Settings" beside the date.
> - **Loan days:** Changing them on Settings also moves the due dates of loans already out.
> - **Retiring a device:** Tunde's list has no "retired" state, so techs clear the device's row on Inventory. Its old loans stay in the log but show "Not in Inventory" and lose their due dates.
> - **Loan numbers:** I also made the log refuse a number that has already been used, because the slip looks loans up by number.
>
> **Question for you**
> - Should the note on L26-0112 stay? It reads "Borrower out sick, picked up by manager", next to an employee ID. I loaded all notes as written, but HR may not want that one in a shared file.
>
> Jessica

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 30 minutes | 1 | 0 |
| Without it | 15 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All 128 devices and 230 loans match the source files, and due dates and counts recalculate correctly. The missed check needs a pasted, already-returned loan with a wrong tag, and that row still shows "Not in Inventory".
- **Nothing** (the middle answer). All 230 loans and 128 devices match the source files, and the rules, dashboard and slip follow the list. The check misses mistyped tags on returned loans, but those rows still visibly say "Not in Inventory".
- **Nothing**. All 230 loans and 128 devices match the source files, and the rules, slip and dashboard work as asked. The missed check only affects pasted, already returned loans, and a mistyped tag still shows "Not in Inventory" beside it.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Make the row check flag unknown asset tags on returned loans too, copy it down all 1,500 rows, test it, and reword the instructions about old loans of retired devices.
- **15 minutes** (counts). Make the row check flag unknown asset tags on returned loans too, copy it down all 1,500 rows, explain retired devices' old loans in the instructions, and test.
- **20 minutes**. Make "Check this row" flag unknown asset tags on returned loans too, in all 1,500 rows; test it, and explain in the instructions how retired devices' old loans will show.

**Confirmed mistakes**

Mistakes that matter:

1. Instructions say an empty "Check this row" means pasted loans are clean. A loan already returned with a mistyped asset tag also shows empty, so the error is missed and a laptop needing a wipe is never flagged. The check should cover returned loans too. *(does not work)*

The verdict: The workbook loads every device and loan correctly, and its counts, due dates, overdue list and loan slip all hold up. One flaw: its check on pasted loans misses wrong asset tags on devices already returned, which could hide a needed wipe.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All 128 devices and 230 loans carried over correctly, and every due date, status and overdue count matched an independent recalculation. | All 128 devices and 230 loans are loaded correctly, with due dates, extensions, holidays and follow-up stages calculating exactly as the change list asks. | All 230 loans and 128 devices carried over correctly, with due dates, statuses and overdue stages calculating exactly as Tunde's list asks. |
| What holds it back | The pasted-row check stays blank for a returned loan with a wrong asset tag, so a needed wipe could be missed. | The paste check stays blank for a returned loan with a mistyped asset tag, so a laptop needing a wipe could be missed. | The row check ignores mistyped asset tags on already returned loans, so a pasted error could hide a laptop that needs wiping. |
| Why this grade | Everything on the change list is built and the loaded data is right. Bad entries are refused, and the slip and dashboard print cleanly. The one real gap affects only pasted, already-returned loans, which still show "Not in Inventory" beside the tag. | Every requested change is in place, and the data and due dates matched the source files when recalculated. The one real gap affects only pasted, already returned loans, where the row still reads "Not in Inventory". | Every loan, device and due date I checked against the source files matched, and every requested change is there. One gap in the paste check needs fixing, but "Not in Inventory" still shows on that row. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All devices and loans match the source files, and typed mistakes are refused as requested. The gap is in an extra check for pasted rows, and a mistyped tag still shows "Not in Inventory" beside it.
- **Nothing** (the middle answer). Every listed change is in, devices and loans match the source files, and bad typed entries are refused. The incomplete paste check is an unrequested extra, and a mistyped tag still visibly shows "Not in Inventory".
- **20 minutes**. The data, counts, slip and dashboard are sound. But Friday's loans will probably be pasted in, and the column meant to catch bad pastes misses mistyped tags on returned loans, so an unwiped laptop could be lent.
  - Correct the log's "Check this row" formula, in every row, to flag unrecognized asset tags on returned loans, Extended entries other than Y, and unlisted technicians; then test it. (20 minutes)

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Extend the check formula to flag unknown tags on returned loans, any Extended entry except Y, and unlisted techs; copy it to all 1,500 rows, test, and align the instructions.
- **30 minutes** (counts). Extend the check formula on all 1,500 log rows to flag unknown tags on returned loans, Extended entries other than Y, and unlisted techs; test it and update the retired-device guidance.
- **30 minutes**. Extend the check formula on all 1,500 log rows to flag unknown tags on returned loans, non-Y extensions and unlisted techs, then test it and update the retired-device instructions.

### Confirmed mistakes

Mistakes that matter:

1. The "Check this row" column is said to flag bad pasted entries, but it misses mistyped asset tags on returned loans, so an unwiped laptop can show as Available. It also passes "Yes" under Extended and unlisted techs. It should flag all of these. *(does not work)*

The verdict: The workbook is accurate and complete: all devices, loans, due dates, overdue stages and the loan slip match the source files. Its one real fault is the check for pasted entries, which misses some bad ones although staff are told to rely on it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | All 230 loans and 128 devices load correctly, and due dates, statuses, refusals, dashboard and slip follow Tunde's list almost to the letter. | All 230 loans and 128 devices load correctly, and due dates, statuses, refusals, Dashboard and slip follow Tunde's list closely. | All 230 loans and 128 devices load correctly, with due dates, statuses and overdue stages that match the source files and Tunde's rules. |
| What holds it back | The added "Check this row" column misses mistyped tags on returned loans, so a pasted error could show an unwiped laptop as Available. | The added "Check this row" column misses some bad pasted entries, including mistyped tags on returned loans, though the message says it flags them. | The added paste-check column misses mistyped tags on returned loans, "Yes" under Extended and unlisted techs, though the message says it flags bad entries. |
| Why this grade | Everything requested is there, and the loaded data matches the source files. The message gives counts, handover steps and limits honestly. The one real fault is in an extra safety check for pasted rows, which nobody requested. | The data matches the source files, the requested changes are in place, and the message gives counts and useful warnings. The main flaw is in an extra paste check nobody requested; typed entries are still refused properly. | Everything on the approved list is built and the numbers check out. The message is candid and useful. The faulty paste check is an unrequested extra; it needs fixing before Friday's paste, but typed entries are still properly refused. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-derived all 230 loans from the three sign-out sheets (tag, IDs, ticket, tech, dates, due date, days late, status, stage): all match, including 5 loans marked with a lowercase y
- Rebuilt Inventory from the asset export: 128 devices match on every field, and the 11 Disposed devices are left out
- Recomputed the totals: 67 available, 52 on loan, 13 overdue (3/6/4 by stage), 4 needing a wipe, 5 in repair. All match the Dashboard and the message
- Checked 16 cleaned-up tags and the four waiting-for-wipe tags named in the message: correct
- Read every validation rule, named range, lock setting and filled-down formula: consistent through row 304 on Inventory and row 1504 on the log
- Blanked the as-of date, then added a spare device type and a spare site and recalculated in LibreOffice: Dashboard picks them up
- Tested the holiday rule with a hotspot out April 13: due April 21, which is correct
- Rendered the Dashboard, Loan Slip, Start Here and Settings: one page each, nothing cut off, and the slip terms match word for word
- Simulated Friday's paste with bad rows: open loans with bad tags are flagged, but returned loans with bad tags are not

Inspector 2:

- Rebuilt the inventory from the asset export: 128 devices, 11 Disposed left out, and every field, status, borrower and due date matches (0 differences).
- Rebuilt all 230 loans from the three sign-out tabs with the weekend and holiday rule and one extension: due dates, days late, status, stage, tech names, tags and notes all match (0 differences).
- Headline counts 67 available, 52 on loan, 4 needs wipe, 5 in repair and 13 overdue (3/6/4) match my own calculation, as do the splits by type and site.
- Overdue list, available-now grid and chart values agree with the recalculated data.
- Settings (organization, sites, types, loan days, wipe flags, techs, 11 holidays) match Tunde's list, and spare lines are present.
- Loan slip on L26-0188: all fields correct, terms match word for word, logo in proportion, prints on one letter page.
- Dashboard prints on one page in LibreOffice with nothing cut off. No macros, late fees or Gridwell samples remain, and the copyright line is kept.
- Read the validation rules for tag, employee ID, cost center, ticket and return date: the logic is sound for typed entries. Not run in desktop Excel.
- Added pasted-style rows to the log and recalculated: open loans with a bad tag, a double loan, a repair or an unwiped device are flagged, but returned loans with a bad tag are not.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Data loaded: 128 devices in Inventory (139 in the asset export less 11 marked Disposed) and 230 loans, L26-0001 to L26-0230 (Jan 91, Feb 81, Mar 58), with every asset tag in DH-nnnnn form and matching an Inventory row.
   - The work **agrees**
2. Dashboard totals as of 3/16/2026: 128 devices; 52 on loan, 5 in repair, 4 needs wipe, 67 available; 13 overdue. Status priority is On loan, In repair, Needs wipe, Available. The needs-wipe devices are DH-20400, DH-20560, DH-20755 and DH-20835 (laptop, tablet or smartphone returned with no wiped date).
   - The work **agrees**
3. Overdue by stage: 3 Reminder (1-3 days), 6 Manager notice (4-9), 4 Report to Security (10+). The four are L26-0143 (18 days), L26-0091 (14), L26-0163 (14), L26-0138 (13), all at Scarborough DC.
   - The work **agrees**
4. Due back = checkout + loan days for the type (twice if extended), then moved to the next day that is not a weekend or listed holiday. Examples: L26-0096, laptop out 2/3, falls on 2/17, unchanged; L26-0093, laptop out 2/2, falls on the 2/16 holiday, due 2/17; L26-0091, docking station out 1/30, falls on Sunday 3/1, due 3/2; L26-0098, docking station out 2/3, extended, falls on Saturday 4/4, due Monday 4/6.
   - The work **agrees**
5. By site (pool / on loan / available / needs wipe / in repair): Portland HQ 52/23/24/2/3; Scarborough DC 25/17/8/0/0; Bangor 20/3/17/0/0; Manchester 31/9/18/2/2.
   - The work **agrees**
6. Available by type: laptop 17 (Portland 5, Scarborough 2, Bangor 6, Manchester 4), tablet 9, smartphone 8, mobile hotspot 11, projector 4 (all Manchester), speakerphone 4, barcode scanner 8, docking station 6.
   - The work **agrees**
7. Loan slip for L26-0188: speakerphone DH-20301, Manchester, issued by Emma Moretti, out 3/5/2026, extended, due back 3/11/2026 (5 days late, Manager notice); five HR terms word for word, no late-fee wording, one letter page.
   - The work **agrees**
8. Late fees, borrower names, emails and phones are gone from every sheet; the Gridwell copyright line stays on Start Here; formulas, named ranges, validation and formatting reach 300 devices and 1,500 loans; no macros; sheets protected with no password.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
