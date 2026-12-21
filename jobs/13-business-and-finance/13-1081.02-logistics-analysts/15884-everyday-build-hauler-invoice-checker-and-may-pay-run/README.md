# Build hauler invoice checker and May pay run

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Logistics Analysts](../README.md) › everyday assignment for O\*NET task 15884

> **O\*NET task:** Develop or maintain payment systems to ensure accuracy of vendor payments.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel workbook that checks contract hauler invoices against scale tickets and agreed rates, run early May through it, and produce the accounts payable import file. |
|:---|:---|
| Employer (invented) | Agate Flat Fiber Co., Medford, OR |
| To hand over | Excel workbook and AP import CSV |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 25 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER 26-0341**  
> **Opened:** Mon 05/18/2026, 11:42 AM  
> **From:** Natalie Harrison, Controller (nharrison@agateflatfiber.com)  
> **Assigned to:** Vikram Baker, Logistics Analyst  
> **Cc:** Jessica Santos, AP  
> **Priority:** High  
> **Needed by:** Wed 05/20, noon. Haulers get paid Thursday 5/21.  
> **Subject:** Hauler pay checker + May first-half run
>
> Vikram, quick one between meetings, sorry. We can't keep checking hauler invoices with a calculator. The new rates started May 1, half the haulers are billing their own version of them, and Jessica spent two days on the last run.
>
> I need two things:
>
> 1. **An Excel workbook that checks hauler invoices for us.** Rates, fuel, minimums, accessorials and the \$2 tolerance go in tables we can edit. Jessica pastes in tickets, invoice lines and the paid register each half, and the formulas re-rate every line and say pay, adjust, hold or deny, and why. Please no rates typed into formulas. Load it with the May 1-15 run (HP2605A) so it's finished and ready for me to approve. I need to see:
>    - every invoice line with billed, contract and what we pay
>    - totals by hauler and by invoice
>    - the lines we cut, held or denied, plus the underbilled ones, sorted by hauler with a plain reason. Jessica sends each hauler their part with the remittance.
>    - loads nobody has billed yet
>
> 2. **The AP import file for HP2605A**, CSV, same layout as last run's (attached). It has to tie to the workbook.
>
> The rules are in AP-07 and the hauling agreement schedules. Jessica keyed the invoices this morning and the totals match the paper. Timothy's ticket export goes back to 4/16 because a couple of haulers always bill late.
>
> Put a few lines in the workbook on how to run it next time, since Jessica will be doing 05B while you're out.
>
> Thx, N.
>
> **Attachments:** AP-07_Hauler_Pay_Procedure.docx, Hauling_Agreement_2026_Schedules_A-C.pdf, scale_tickets_0416-0515.csv, hauler_invoices_2026-05A.xlsx, paid_tickets_register.csv, diesel_index_log.csv, hauler_vendors.csv, APIMPORT_HP2604B.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AP-07\_Hauler\_Pay\_Procedure.docx](inputs/AP-07_Hauler_Pay_Procedure.docx) · Word document, 38 KB
- [APIMPORT\_HP2604B.csv](inputs/APIMPORT_HP2604B.csv) · CSV table, 2 KB
- [Hauling\_Agreement\_2026\_Schedules\_A-C.pdf](inputs/Hauling_Agreement_2026_Schedules_A-C.pdf) · PDF, 7 KB
- [diesel\_index\_log.csv](inputs/diesel_index_log.csv) · CSV table, 1 KB
- [hauler\_invoices\_2026-05A.xlsx](inputs/hauler_invoices_2026-05A.xlsx) · Excel workbook, 24 KB
- [hauler\_vendors.csv](inputs/hauler_vendors.csv) · CSV table, 1 KB
- [paid\_tickets\_register.csv](inputs/paid_tickets_register.csv) · CSV table, 36 KB
- [scale\_tickets\_0416-0515.csv](inputs/scale_tickets_0416-0515.csv) · CSV table, 44 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [APIMPORT\_HP2605A.csv](output/APIMPORT_HP2605A.csv) · CSV table, 2 KB
- [Hauler\_Pay\_Check\_HP2605A.xlsx](output/Hauler_Pay_Check_HP2605A.xlsx) · Excel workbook, 2.0 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Natalie, HP2605A is loaded and ready for you to approve: **\$117,060.92** to pay on \$120,714.81 billed. The AP import file has 24 rows and ties to the workbook to the cent, by invoice and by GL account. I re-rated all 219 lines separately as a check and every line matched.
>
> | Hauler | Billed | We pay | What changed |
> |---|---|---|---|
> | Crabtree | 8,381.97 | 8,129.97 | Detention on 3 loads billed without taking off the free hour |
> | Howell | 30,071.43 | 29,486.85 | One ticket already paid in HP2604B (\$475.99), one multiplication error (\$100.80), two loads billed on origin weight |
> | Little Butte | 43,002.76 | 41,344.16 | One ticket billed twice (\$689.07), one with no such ticket (\$506.44), and 5 cuts: wrong minimum, redirect paid at the wrong lane, May rates on April loads, live floor at the yard |
> | Sams Valley | 17,002.68 | 16,951.34 | Fuel billed at 11% instead of 10% from 5/12. Pays to Siskiyou (2940). |
> | Evans Creek | 22,255.97 | 21,148.60 | April rates used through 5/8, and one load that is on Howell's ticket (\$949.48, held) |
>
> **Underbilled:** 16 lines are short by \$225.74 in total, mostly Evans Creek. They are paid as billed.
>
> **Not billed yet:** 6 loads, up to \$3,001.87. One goes back to 4/29.
>
> **Please look at these before you approve:**
> 1. **Ticket 61637:** Howell and Evans Creek both billed it. The ticket shows Howell's truck, and both Evans Creek trucks on file were on Canyon loads at that time. I paid Howell \$951.46 and held Evans Creek.
> 2. **Crabtree ticket 16645:** I corrected it to 61645. Hauler, date, lane and tons all match that one unbilled load. It pays \$247.10.
>
> **Questions for you before Jessica runs 05B:**
> 1. How should we handle rebills of underbilled loads? AP-07 lets haulers rebill the difference, but it also denies any ticket already paid. The workbook will deny them, so Jessica needs your answer.
> 2. Is the pay date still 6/6? It falls on a Saturday. Settings has a cell to override it.
>
> The How_To sheet has Jessica's steps. The paid register must include this run before she starts 05B. To send each hauler its part, she picks the hauler number on the Hauler_Notice sheet and prints it.
>
> I tested the workbook in LibreOffice, not Excel. When you open it in Excel, confirm the Summary still shows \$117,060.92 and all 17 checks say OK.
>
> Files are in output/:
> - Hauler_Pay_Check_HP2605A.xlsx
> - APIMPORT_HP2605A.csv

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | 30 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated all 219 lines independently and matched every payment and the \$117,060.92 total; the import file ties. The old-load gap still pays nothing, affects no line now, and the instructions mention how such loads show.
- **Nothing** (the middle answer). I recalculated all 219 invoice lines independently and every payment matched, as did the \$117,060.92 import file. The one known gap affects only very old repeat bills, which are still held unpaid, so no money goes out wrongly.
- **Nothing**. I recalculated all 219 lines separately and got the same \$117,060.92, and the payment file matches. The one known gap only mislabels very old repeat bills; they are still not paid.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Make every billed line check the paid register directly by ticket number, deny it as paid before testing for a missing ticket, correct the reason and instructions, then test.
- **30 minutes** (counts). Make the line formulas look up the billed ticket number directly in the paid register, deny matches as already paid, correct Jessica's instructions, and test with an old paid ticket.
- **30 minutes**. Make the line check look up each billed ticket directly in the paid register, deny matches with the right reason, correct the instructions, and test with an old paid ticket.

**Confirmed mistakes**

Mistakes that matter:

1. The workbook checks for earlier payment only when a load is also in the pasted ticket export. An older, already-paid load billed again is held as "no scale ticket" instead of denied as paid, and the instructions don't warn Jessica. No May 1-15 line is affected. *(does not work)*

The verdict: The May 1-15 run is right: all 219 lines re-rate correctly, \$117,060.92 is approved, and the payment file ties to it. The one flaw affects later runs: an old load already paid can be held as \"no ticket\" instead of denied.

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
| What it does best | Every one of the 219 lines is paid correctly, and the \$117,060.92 total ties across lines, invoices, haulers and the import file. | Every line is re-rated correctly from editable tables, with exact plain reasons, and the \$117,060.92 total ties to the AP import file. | Every one of 219 lines is correctly re-rated from editable tables, and the \$117,060.92 total ties exactly to the AP import file. |
| What holds it back | An old paid load missing from the ticket export is held as "no scale ticket" instead of denied as already paid, with no warning. | An old paid load missing from the pasted ticket export is held as "no scale ticket" rather than denied as already paid. | An old, already-paid load billed again after dropping off the ticket export shows as "no scale ticket" instead of denied as paid. |
| Why this grade | My own recalculation matched every payment. The controller can approve it now, haulers get plain reasons, and next time's steps are clear. The one logic gap pays nobody wrongly and touches no line in this run. | My own re-rating matched the contract figure on every ticketed line, and the pay file ties. It adds hauler notices, 17 checks and specific next-run advice. The one gap pays nobody wrongly and doesn't touch this run. | My own recalculation matched every payment and the total. The controller can approve it now, Jessica gets ready-made hauler notices and clear steps, and the one real flaw still stops payment and affects no line this run. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Recalculating all 219 lines from the tickets and contract gave the same \$117,060.92, and the payment file matches. Everything requested is there. The one known fault is a misworded reason that affects no line in this run.
- **Nothing** (counts). I independently recalculated all 219 invoice lines and matched every payment and the \$117,060.92 total. The payment file ties to it. The one known fault is a misworded explanation that affects no line or amount here.
- **Nothing**. My own re-rating of all 219 lines matched every status and the \$117,060.92 total. The payment file ties, the rates are editable, and the reasons are clear. The one known wording fault touches no line in this run.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. If a hauler bills a redirect fee on a ticket not marked as redirected, the workbook cuts it correctly but blames the delivery location. It should say the ticket is not marked as a redirect. No line in this run is affected. *(wording)*

The verdict: The workbook and payment file are correct: all 219 invoice lines, the \$117,060.92 total and the account split hold up when recalculated. The one flaw is a wrongly worded reason for disallowed redirect fees, which could appear in future runs but not this one.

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
| What it does best | It re-rates all 219 invoice lines from editable tables, gives plain reasons for each change, and ties to the payment file to the cent. | It re-rates all 219 invoice lines from editable tables, gives plain reasons for each change, and ties the payment file to the cent. | Every one of 219 invoice lines is re-rated correctly from editable tables, with plain reasons, and the payment file ties to the cent. |
| What holds it back | It was tested only in LibreOffice, so the controller must confirm the totals herself when she opens it in Excel. | The workbook is large, with many visible calculation tabs, and was tested in LibreOffice only, so Excel behaviour still needs a quick check. | It was never opened in Excel, and some sheets may print many blank pages unless the print area adjusts properly. |
| Why this grade | The pay total is right, the traps in the invoices were caught, and the payment file matches. Haulers get clear notices, the next user gets real instructions, and the controller gets the few decisions she must make. | The controller can approve and pay from this now. It catches the billing traps, flags the two judgment calls, includes printable hauler notices and built-in checks, and gives Jessica clear steps. The one known slip affects nothing here. | My own recalculation matched every contract amount that has a ticket. The controller can approve now, the traps were caught, haulers get clear notices, and the next-run instructions foresee real problems. Few professionals would deliver this much so cleanly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-rated all 219 invoice lines in my own code from Schedules A-C, the tickets, the diesel log and the register: billed \$120,714.81, pay \$117,060.92, same as the workbook.
- Compared statuses and exceptions: 29 cut, 16 underbilled (\$225.74), 2 held and 2 denied, all on the same tickets and amounts I got.
- Compared all 24 AP import rows with my own invoice-by-account split: every amount matches, and the pay-to (2126 to 2940), dates, batch ID, description and column layout are right.
- Unbilled loads: the same 6 tickets, at most \$3,001.87; void tickets are left out.
- Input sheets compared with the source files: same data, with ticket numbers on In\_Lines stored as text, which the formulas handle.
- Rate, fuel, minimum, accessorial and GL tables checked against the agreement and AP-07: correct, and the formulas read from the tables with no typed rates.
- Recalculated in LibreOffice: total unchanged and all 17 checks OK; the Hauler\_Notice sheet worked for 2126 and 2133, including the factor pay-to note.
- Ran a synthetic HP2605B (midnight detention, scale down, dry-shavings minimum, ticket typo, rebill of a paid ticket, late April load): all came out right, and batch, dates and CSV text rolled forward.
- Checked the message's claims against the tickets (61637 truck and times, 16645 to 61645, detention on 3 loads, origin weights, 6/6 being a Saturday): all true.
- Read the page images and rendered the Summary and Hauler\_Notice at larger size: legible, nothing cut off or overlapping.

Inspector 2:

- Re-rated all 219 lines in my own code from the tickets, Schedules A-C, AP-07 and the diesel log: \$120,714.81 billed and \$117,060.92 to pay. The total and all five hauler totals match.
- Compared every exception line: 29 adjusted, 16 underbilled (\$225.74), 2 denied, 2 held and 1 corrected ticket number. Statuses, codes, amounts and reasons all agree with the tickets.
- AP import CSV: all 24 rows match my invoice and account totals. Pay-to 2940, invoice dates, due date, description, column order and line endings are right, and the file matches the workbook text.
- Pasted input sheets match the source files cell for cell. Rate, fuel, minimum, accessorial and location tables match the schedules.
- Unbilled loads: the same 6 tickets and \$3,001.87 that I get.
- Message claims checked and true: Evans Creek trucks were on Canyon loads at the time of ticket 61637, 16645 corrects to 61645, 6/6/2026 is a Saturday, and there are 17 checks.
- Formulas are consistent down every calculation column, with no error values and no rates typed into formulas.
- Simulated the 05B run in LibreOffice with late bills, a repeat bill, a duplicate on a later invoice, another hauler's ticket, a void ticket, a midnight crossing, a down scale, the 5/26 fuel change and an underbilled rebill. All statuses and amounts were right and the totals tied. One reason text was wrong.
- Rendered Hauler\_Notice for 2118 and 2133: readable, complete, correct totals, and no other hauler named.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Run HP2605A: 219 invoice lines on 8 invoices, billed \$120,714.81, approved to pay \$117,060.92, not paid \$3,653.89 (adjusted \$1,032.91 on 29 lines; denied \$1,165.06 on 2; held \$1,455.92 on 2). Re-rate each ticket by delivery date, governing scale weight, minimum, fuel week and accessorials, then apply the \$2.00 tolerance in AP-07.
   - The work **agrees**
2. Approved by hauler: 2104 Crabtree \$8,129.97; 2111 Howell \$29,486.85; 2118 Little Butte \$41,344.16; 2126 Sams Valley \$16,951.34; 2133 Evans Creek \$21,148.60. By invoice: 0526-1 8,129.97; 8841 15,918.67; 8857 13,568.18; LBT-26-0508 25,708.66; LBT-26-0515 15,635.50; 3306 9,248.72; 3310 7,702.62; EC1194 21,148.60.
   - The work **agrees**
3. Fuel surcharge is 12% for loads delivered 4/28-5/4, 11% for 5/5-5/11 and 10% for 5/12-5/15 (Monday price applies from Tuesday through the next Monday). Sams Valley invoice 3310 used 11% all week, so 10 lines are cut by \$51.34 in all; five short-haul lines stay within \$2.00 and are paid as billed.
   - The work **agrees**
4. Denied: ticket 61477 on Howell 8841 (\$475.99, already paid in HP2604B) and ticket 61598 on LBT-26-0515 (\$689.07, already billed on LBT-26-0508). Held: 69117 on LBT-26-0515 (\$506.44, no such ticket) and 61637 on EC1194 (\$949.48, ticket belongs to Howell, whose own line on 8857 is paid at \$951.46). Crabtree ticket 16645 is a typo for 61645 and is paid at \$247.10.
   - The work **agrees**
5. Other adjusted lines: rate or lane, 11 lines, \$346.67 (Evans Creek old lane 07 rate on 8 May loads, April tickets 61437 and 61438 billed at May rates, redirected ticket 61536 paid \$496.26 as lane 11 plus \$60); weight or minimum, 3 lines, \$242.10 (61525 at 14.00 not 22.00 tons, 61685, 61698); detention or accessorial, 4 lines, \$292.00 (61507, 61543, 61589 billed without the free hour; 61649 live floor at AFY); multiplication error 61514, \$100.80.
   - The work **agrees**
6. 16 lines are underbilled by more than \$2.00 (13 on EC1194, 3 on 8857), \$225.74 in total. They are paid as billed and listed for the haulers with code UB.
   - The work **agrees**
7. Unbilled completed tickets, neither paid nor billed: 61472 (Evans Creek, 4/29), 61575 (Howell, 5/7), 61692 (Sams Valley, 5/14), 61707, 61710 and 61713 (Little Butte, 5/15). Four void tickets are excluded.
   - The work **agrees**
8. AP import file has 24 rows (3 accounts on each of 8 invoices), batch HP2605A, due 05/21/2026, total \$117,060.92: 5110 \$29,130.55, 5120 \$84,827.37, 5130 \$3,103.00. Sams Valley rows carry PAYTO\_NO 2940 (factor); all others equal the vendor number.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
