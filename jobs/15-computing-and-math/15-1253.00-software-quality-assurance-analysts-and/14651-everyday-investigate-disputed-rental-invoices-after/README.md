# Investigate disputed rental invoices after upgrade

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Software Quality Assurance Analysts and Testers](../README.md) › everyday assignment for O\*NET task 14651

> **O\*NET task:** Investigate customer problems referred by technical support.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | A software QA analyst must find why a rental company's invoices are wrong after an upgrade, explain it in a report, and list every correction. |
|:---|:---|
| Employer (invented) | Natoma Rental Systems, Inc., Sacramento, CA |
| To hand over | Written findings report (Word or PDF) and Excel workbook of corrections |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Beverly James, Controller, Mokelumne Equipment Rental Co.  
> **To:** Arjun Morales, Quality Assurance Analyst, Natoma Rental Systems, Inc., Sacramento, CA  
> **Cc:** Tamika Collins, Technical Support  
> **Date:** Monday, June 15, 2026  
> **Subject:** Case NRS-26-03187: disputed invoices since the version 8.4 upgrade
>
> Dear Mr. Morales,
>
> Ms. Collins informs me that our case has been referred to you. Her case record and the billing data we released on Friday are attached.
>
> Since your upgrade was installed on May 3, seven of our accounts have disputed invoices, and my branch managers no longer trust the totals. Our printed terms allow one hour of grace at every branch, and our rate book has not changed this year.
>
> I would be grateful to receive two items by Thursday, June 18:
>
> 1. A written report of your findings, in Word or PDF, that I can share with my four branch managers. Please state what caused each of the seven disputed invoices, and whether the invoice is right or wrong. Please also tell us whether our April invoices can be relied upon, and what the branches should do now so that further invoices are correct. Several of these managers are not technical people.
>
> 2. An Excel workbook listing every invoice in the data that was billed incorrectly, not only the seven. For each one, please show the branch, account, cause, amount billed, correct amount and difference, with the rental, damage waiver, environmental fee and sales tax shown separately. My staff will issue credit memos directly from this list. Please include on a second sheet any contracts still open that will be billed incorrectly unless we act before closing them.
>
> We have asked the branches to hold all credits until we hear from you.
>
> Respectfully,
>
> Beverly James  
> Controller  
> Mokelumne Equipment Rental Co.  
> Stockton, California

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Case\_NRS-26-03187.pdf](inputs/Case_NRS-26-03187.pdf) · PDF, 6 KB
- [Counter\_8.4\_Release\_Notes.pdf](inputs/Counter_8.4_Release_Notes.pdf) · PDF, 4 KB
- [Counter\_User\_Guide\_Ch7\_Rental\_Charges.pdf](inputs/Counter_User_Guide_Ch7_Rental_Charges.pdf) · PDF, 6 KB
- [contract\_lines.csv](inputs/contract_lines.csv) · CSV table, 163 KB
- [invoices.csv](inputs/invoices.csv) · CSV table, 85 KB
- [rate\_trace\_20260610.log](inputs/rate_trace_20260610.log) · log, 9 KB
- [setup\_audit.csv](inputs/setup_audit.csv) · CSV table, 3 KB
- [setup\_tables.xlsx](inputs/setup_tables.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [NRS-26-03187\_Findings\_Report.docx](output/NRS-26-03187_Findings_Report.docx) · Word document, 42 KB
- [NRS-26-03187\_Invoice\_Corrections.xlsx](output/NRS-26-03187_Invoice_Corrections.xlsx) · Excel workbook, 34 KB

NRS-26-03187\_Findings\_Report.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="NRS-26-03187_Findings_Report.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="NRS-26-03187_Findings_Report.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Ms. James,
>
> I have prepared the written report for your branch managers and the Excel workbook for your credit memos.
>
> **Findings**
> - **The seven disputed invoices:** five are wrong and were billed \$2,754.08 too high in all. Two are right: 118729 (Brannan Slough) and 118741 (Grant Line Masonry).
> - **All invoices:** of the 740 from April 1 to June 12, 32 were billed too high, by \$13,319.02 in total. None was billed too low.
> - **Cause 1, \$7,872.40 on 15 invoices at all four branches:** this is a fault in our 8.4 software. When a driver records an equipment exchange in the Driver App, the customer is charged for two rentals instead of one.
> - **Cause 2, \$5,446.62 on 17 invoices at Lodi:** Lodi's grace period was changed from 60 minutes to 0 on May 11.
> - **April:** your April invoices can be relied upon. All 288 recalculate to the cent.
>
> **Please act first on these**
> 1. Have Lodi's grace period set back to 60 minutes before Lodi closes another contract.
> 2. Link the five open driver exchanges before closing those contracts. They are on the workbook's second sheet, with the 15 open Lodi contracts that depend on the grace setting.
>
> **For you rather than the branch managers**
> - The Lodi change was saved under user ID `pmitchell`, together with Saturday hours and a telephone extension. It looks accidental, but please confirm. I left the ID out of the report.
> - Brannan Slough's 15% agreement ended April 30, so I treated rate book prices as correct. If you renew it back to May 1, a further \$2,035.68 would be due on 12 invoices. They are listed on the last sheet.
> - San Joaquin Underground's agreement ends June 30.
>
> **Limits**
> - Invoices posted after 6:00 p.m. on June 12 are not in the data. The report says which ones to check.
> - The linking step comes from our User Guide. I have not tested it on a driver-recorded exchange, so staff should confirm the result with F9 before closing.
> - I have no date yet for the software correction.
> - I left the ten invoices where your staff entered their own amount as they were.
> - The report is dated June 18, your due date.
>
> Respectfully,
>
> Arjun Morales  
> Quality Assurance Analyst  
> Natoma Rental Systems, Inc.
>
> Files are in output/:
> - NRS-26-03187_Findings_Report.docx
> - NRS-26-03187_Invoice_Corrections.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating all 740 invoices gave the same 32 wrong ones and the same credits to the cent. Causes, April answer, branch steps and open contracts are sound. One vague "he" in a table misleads nobody.
- **Nothing** (counts). I recalculated all 740 invoices and got the same 32 errors and the same credits to the cent. Causes, April answer and branch steps are sound. One loosely worded "he" in a table misleads nobody.
- **Nothing**. An independent recalculation of all 740 invoices gave the same 32 errors and the same \$13,319.02 in credits. Causes, April answer and branch steps are sound. The unclear "He is correct" misleads nobody about the result.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. In the table of disputed invoices, the entry for 118675 begins "He is correct" without saying who "he" is or what he complained of. It should say the customer was right that he was charged for two backhoes. *(wording)*

The verdict: The report and workbook correctly explain all seven disputes, find all 32 overbilled invoices with credits right to the cent, and give branches workable steps. A full recalculation of the 740 invoices matched; the only flaw is one unclear phrase.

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
| What it does best | It finds exactly the 32 wrongly billed invoices, with credits split by charge that staff can issue straight from the sheet. | It finds both causes, lists all 32 wrong invoices with credits split by charge, and warns which invoices must not be credited. | It finds both causes and gives a credit list, exact to the cent and split by charge, that staff can issue from directly. |
| What holds it back | One table entry says "He is correct" without saying who, and the wide credit sheet prints very small. | One table entry says "He is correct" without naming who complained or about what, and the main workbook sheet is very wide. | The entry for invoice 118675 says "He is correct" without saying who or what complaint is meant. |
| Why this grade | Both causes are right and a separate recalculation matched all 32 invoices and their rental credits. It answers every question plainly, gives branches workable steps, and lists invoices that look wrong but need no credit. Few professionals would be this complete. | Every question is answered plainly and no error that matters was found. Staff can issue credits straight from the workbook, and branch managers get clear steps. Most professionals would miss some invoices, overlaps or open contracts. | Every question is answered plainly, all 740 invoices were recalculated, and the 32 credits can be used as they stand. It also warns about open contracts, invoices not to credit and an expiring price agreement. Only one sentence is unclear. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 740 invoices independently. The same 32 came out wrong, with identical corrected amounts and the same \$13,319.02 total. The report answers every question plainly, and the open contracts list is complete.
- **Nothing** (counts). I recalculated all 740 invoices independently and got the same 32 wrong ones, with every credit matching to the cent. The report answers each question plainly, and the workbook is ready for issuing credits.
- **Nothing**. Recalculating all 740 invoices independently gave the same 32 wrong ones and the same \$13,319.02. The report answers every question in plain terms, and staff can issue credits straight from the workbook.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The report and workbook correctly explain all seven disputed invoices, find all 32 overbilled ones (\$13,319.02) and give clear steps for the branches. Recalculating all 740 invoices from the source data matched every credit to the cent, and nothing was found wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | Finds both real causes and gives a correct, charge-by-charge credit list of 32 invoices that staff can use directly. | It finds both hidden causes, recalculates all 740 invoices to the cent, and gives staff a credit list they can use directly. | It recalculated all 740 invoices, separated two distinct causes, and gives credit figures by charge that staff can use directly. |
| What holds it back | The corrections sheet is very wide and dense, and the linking fix is untested, a limit stated only in the cover message. | The credit sheet is very wide and prints tiny, and the report is somewhat dense for non-technical branch managers. | The linking workaround was not tested on a driver-recorded exchange, and only the covering message says so, not the report. |
| Why this grade | Every question is answered plainly, the recalculated amounts hold up, and credits can be issued straight from the workbook. It also separates harmless cases, lists open contracts at risk and is honest about its limits. | Every question is answered correctly, with exact credits and clear branch steps. It also lists look-alike invoices that should not be credited, flags open contracts at risk and states its limits honestly. Few professionals would be this thorough. | Every question is answered plainly and no mistake that matters was found. It catches traps many would miss, such as invoices with a fault but the right total, and gives managers clear steps to stop further errors. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the charge calculation from User Guide Ch. 7 and the setup tables: with Lodi grace at 0 from May 11 and driver exchanges unlinked, it matched all 740 posted invoices to the cent, with no mismatches.
- Re-ran with 60 minutes of grace at Lodi and every driver exchange linked: 32 invoices overbilled by 13,319.02 and none underbilled, the same list and total as the submission.
- Split by cause (15 driver exchange, 7,872.40; 17 Lodi grace, 5,446.62) and by branch (1,159.31 / 1,877.76 / 9,930.21 / 351.74): all agree.
- Checked all 32 credit rows for account, contract, date, status, and billed, correct and credit amounts for rental, waiver, environmental fee, delivery, tax and total: every cell agrees.
- Checked all 67 rows of the Line detail sheet for units, times, rates, days and rental against contract\_lines.csv and my recalculation: all agree.
- Seven disputed invoices: five wrong (2,754.08 in all), with 118729 and 118741 right. Causes agree with the rating trace and the price agreement dates.
- April: 288 invoices totalling 336,669.39, plus 28 invoices on May 1 and 2. None is affected by either fault. Staff overrides are disclosed in the report.
- Open contracts: 71 open, 5 with unlinked driver exchanges and 15 at Lodi, 19 in all. The example charges and the return-time windows recalculate correctly.
- The 11 'right in total' invoices are the same 11 I found, including 118880, which was corrected by hand.
- Brannan Slough what-if: 12 invoices and 2,035.68 both confirmed.
- Branch instructions (F7 link, F9 estimate, GRACE\_MIN, credit memo only) agree with the User Guide. The audit log and Driver App dates quoted are right.
- Viewed the report pages and the workbook page images except the second Line detail page: nothing cut off, overlapping or inconsistent with the text.

Inspector 2:

- Rebuilt the User Guide ch. 7 calculation in code and re-rated all 740 invoices with the faults left in. Every line, billed-day count and total matched what was posted, with 0 mismatches, so the report's claim holds.
- Re-rated all invoices with 60 minutes of grace at Lodi and every driver exchange linked. Got 32 overbilled, none underbilled, total 13,319.02. This matches the submission.
- Split by cause: 15 driver-exchange invoices at 7,872.40 and 17 Lodi-grace invoices at 5,446.62. Branch subtotals are 1,159.31, 1,877.76, 9,930.21 and 351.74. All match.
- Seven disputed invoices: five wrong (2,754.08 in all) and two right (118729 and 118741). Causes agree with the rating trace, the agreement dates and the week-rate cap.
- Compared all 32 credit rows field by field with my own figures: rental, damage waiver, environmental fee, delivery, tax, totals, credits, account, contract, status and date. No differences.
- Line detail sheet: all 67 equipment lines match the source data on units, times, rates, billed days and billed rental, and no line of the 32 invoices is missing.
- April: 288 invoices totalling 336,669.39, all correct. The 28 invoices of May 1 and 2 are also correct.
- Open contracts: 71 in all, 15 at Lodi and 5 with an unlinked driver exchange, with R041787 in both lists, giving 19. Recalculated the five worked examples and spot-checked the grace windows. All right.
- All 26 driver exchanges lack the original line number, and all 57 counter exchanges carry it. Both claims are true.
- 'Checked - no credit' sheet: the 11 invoices with a problem but the right total are the complete set. 118636 was also tested and is not affected.
- Brannan Slough renewal scenario: 12 invoices and 2,035.68, reproduced exactly.
- Setup audit facts (May 11 14:22 change, user ID, Saturday hours, telephone extension, Driver App dates) and the F7/F9 steps match the inputs.
- Viewed all four report pages and workbook pages 1, 2, 3 and 5. Nothing is cut off, overlapping or unreadable, and everything the brief asked for is present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Cause 1 (software): exchanges recorded in the Driver App, new in 8.4, add the replacement line (EXCH, ENTRY\_SRC DRV) with ORIG\_LINE blank, so the rate engine opens a second rental period instead of extending the first. Every DRV exchange is unlinked; every counter exchange is linked and billed correctly. This is why Support's counter-keyed test did not reproduce it.
   - The work **agrees**
2. Cause 2 (setup, not software): Lodi GRACE\_MIN was changed from 60 to 0 on 05/11/2026 14:22 by pmitchell in the same save as the Saturday hours (setup\_audit.csv). Lodi contracts closed after that are charged an extra day for 1 to 60 minutes over. The customer's terms give 60 minutes at every branch.
   - The work **agrees**
3. The seven: 118675, 118698 and 118750 are wrong through the unlinked field exchange (credits 781.63, 875.64, 284.30). 118668 and 118859 are wrong through Lodi grace 0 (credits 464.15, 348.36). 118729 is right: Brannan Slough agreement PA-0118 ended 04/30/2026, contract opened 05/21. 118741 is right: 5 days at 265.00 = 1,325.00 is capped at the week rate of 940.00.
   - The work **agrees**
4. Whole population: 32 of 740 invoices are wrong, all overbilled, total credit 13,319.02 (billed 52,725.98, correct 39,406.96). Field exchange: 15 invoices, 7,872.40. Lodi grace: 17 invoices, 5,446.62. No invoice has both causes. Credit split: rental 11,386.05, damage waiver 860.50, environmental fee 115.61, sales tax 956.86.
   - The work **agrees**
5. By branch: Stockton 3 invoices 1,159.31; Manteca 4 invoices 1,877.76; Lodi 23 invoices 9,930.21 (6 exchange 4,483.59 and 17 grace 5,446.62); Tracy 2 invoices 351.74. 21 are OPEN (9,247.08) and 11 PAID (4,071.94).
   - The work **agrees**
6. April is reliable: all 288 April invoices, and all 316 posted before 05/04/2026, recalculate to the cent from the guide's rules. Lines with an override reason are intentional and need no credit; 118880 (Tracy field exchange) was already corrected by a manager override before closing. Field exchanges 118640, 118655 and 118848 come to the same total either way.
   - The work **agrees**
7. Five open contracts have an unlinked field exchange: R041515, R041669 and R041720 (Stockton), R041599 (Tracy), R041787 (Lodi). In addition all 15 open Lodi contracts are exposed to the zero grace period until it is reset.
   - The work **agrees**
8. Actions now: set Lodi GRACE\_MIN back to 60 before closing more contracts; link each replacement with F7 Link to Original and check with F9 before closing; key exchanges at the counter, not in the Driver App, until the software is corrected; issue credit memos for posted invoices because they cannot be re-rated.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
