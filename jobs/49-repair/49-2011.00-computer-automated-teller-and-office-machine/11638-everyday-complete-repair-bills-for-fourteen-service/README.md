# Complete repair bills for fourteen service calls

[All jobs](../../../README.md) › [Repair](../../README.md) › [Computer, Automated Teller, and Office Machine Repairers](../README.md) › everyday assignment for O\*NET task 11638

> **O\*NET task:** Complete repair bills, shop records, time cards, or expense reports.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a field technician's two weeks of service reports into 14 finished customer repair bills and a batch register, applying contract, warranty, rate and tax rules. |
|:---|:---|
| Employer (invented) | Brannock Technical Services, Inc., Norfolk Branch 214, Norfolk, VA |
| To hand over | Excel workbook of 14 repair bills with register, and a mail-ready PDF of the bills |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6, 6.5, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket BTS-214-91627**  
> **Queue:** Norfolk Branch 214, Service Billing  
> **Opened:** Monday, October 19, 2026, 07:52  
> **Requested by:** Latoya Vargas, Service Billing (latoya.vargas@brannocktechnical.com)  
> **Assigned to:** Kai Wright, Tech 2147  
> **Copy:** Randy Ramos, Branch Service Manager  
> **Due:** Tuesday, October 20, 2026, 12:00  
> **Subject:** Repair bills for your closed calls, October 5 to 16
>
> Kai,
>
> You have 14 closed work orders from October 5 to 16 and none of them has a repair bill. Complete a bill for every one, including the calls where the customer owes nothing.
>
> Use Form SB-12 and bill strictly to SBS-214. Use bill numbers 214-R-07731 through 214-R-07744, in work order sequence, all dated October 19, 2026. Put your name and tech number in "Prepared by". Take stock numbers and descriptions from the price book, not from your own shorthand. Your truck stock log for the two weeks is attached so you can match them up.
>
> Fill in the register as well. Its totals must agree with the bills to the cent.
>
> Send back two files:
>
> 1. `repair_bills_2147_1019.xlsx`: one SB-12 tab per bill, named by work order number, with the completed register as the first tab.
> 2. `repair_bills_2147_1019.pdf`: the 14 bills only, one page each, in bill number order, ready to mail.
>
> Randy reads the batch on Tuesday afternoon and it goes to customers on Wednesday. The customer's copy is the only explanation they get, so the work performed section has to stand on its own.
>
> Attached:
> - service_reports_wright_1005-1016.pdf
> - truck_stock_2147_1005-1016.csv
> - accounts_and_contract_equipment.xlsx
> - price_book_2026Q4.xlsx
> - SBS-214_billing_schedule.pdf
> - SB-12_repair_bill_form.xlsx
>
> Latoya Vargas

Files that came with it ([all of them as text](inputs-as-text.md)):

- [SB-12\_repair\_bill\_form.xlsx](inputs/SB-12_repair_bill_form.xlsx) · Excel workbook, 8 KB
- [SBS-214\_billing\_schedule.pdf](inputs/SBS-214_billing_schedule.pdf) · PDF, 7 KB
- [accounts\_and\_contract\_equipment.xlsx](inputs/accounts_and_contract_equipment.xlsx) · Excel workbook, 9 KB
- [price\_book\_2026Q4.xlsx](inputs/price_book_2026Q4.xlsx) · Excel workbook, 9 KB
- [service\_reports\_wright\_1005-1016.pdf](inputs/service_reports_wright_1005-1016.pdf) · PDF, 33 KB
- [truck\_stock\_2147\_1005-1016.csv](inputs/truck_stock_2147_1005-1016.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [repair\_bills\_2147\_1019.pdf](output/repair_bills_2147_1019.pdf) · PDF, 102 KB
- [repair\_bills\_2147\_1019.xlsx](output/repair_bills_2147_1019.xlsx) · Excel workbook, 54 KB

repair\_bills\_2147\_1019.pdf (the first 2 of 14 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="repair_bills_2147_1019.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="repair_bills_2147_1019.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Latoya,
>
> All 14 repair bills and the register are done. The batch totals **\$5,221.11**, and the register agrees with the bills to the cent.
>
> **One question for Randy before mailing: bill 07743 (Peninsula, WO 214-048869)**
> - **The issue:** This job took two visits, 50 minutes and 1 hour 55 minutes. SBS-214 doesn't say clearly how the 1-hour minimum works when a job has a return visit.
> - **What I billed:** I added the two visits under section 1.2, which gives 2.75 hours and a total of \$600.83.
> - **The other reading:** If section 1.3 means the short first visit counts as a full hour, labor is 3.00 hours (\$426.00). The bill becomes \$636.33 and the batch \$5,256.61. The labor sentence on the bill and its PDF page would also need changing.
>
> | Bill | Work order | Customer | Total due | Basis |
> |---|---|---|---|---|
> | 07731 | 214-048812 | Tidewater Anchor | \$0.00 | Fully covered |
> | 07732 | 214-048815 | Carraway & Stroud | \$71.00 | Repair covered; 30 minutes of email setup is not |
> | 07733 | 214-048821 | Bayline | \$478.54 | No contract |
> | 07734 | 214-048822 | Bayline | \$145.74 | No contract; same visit as 048821, so no trip or minimum |
> | 07735 | 214-048830 | Peninsula | \$342.38 | Labor Only plan; parts billed |
> | 07736 | 214-048837 | St. Brendan's | \$732.00 | Damage from inkjet labels, not covered |
> | 07737 | 214-048838 | St. Brendan's | \$135.00 | Repair covered; ink and master roll billed |
> | 07738 | 214-048846 | Tidewater Anchor | \$275.00 | Fault was in the customer's router, not covered |
> | 07739 | 214-048851 | Tidewater Anchor | \$569.00 | Saturday at customer's request; card reader covered |
> | 07740 | 214-048855 | Kiptopeke | \$944.55 | No contract; includes \$22.00 toll |
> | 07741 | 214-048860 | Carraway & Stroud | \$148.40 | Repair covered; customer kept the drive, so core charge plus tax |
> | 07742 | 214-048864 | Bayline | \$253.34 | Recall and parts warranty; only toner billed |
> | 07743 | 214-048869 | Peninsula | \$600.83 | No contract; see question above |
> | 07744 | 214-048873 | Carraway & Stroud | \$525.33 | No contract; labor split at 5:00 p.m. |
>
> **Other points for Randy's read**
> - **07739:** Time on site was 1 hour 40 minutes. I billed the 2-hour after-hours minimum because labor on this visit isn't covered.
> - **07740:** October 12 was Columbus Day. It isn't on the SBS-214 holiday list, so I billed regular rates.
> - **07734 and 07742:** Bayline will get both together. The first charges for the roller set that failed a week later; the second shows its free replacement.
>
> **How the bills are set up**
> - Covered lines show the normal price with an amount of 0.00.
> - "T&M" in the register's Plan column means the machine has no contract.
> - I made the work performed box on the form slightly taller so the explanations fit.
> - The truck stock log matches the service reports. The power supply returned unused on 048855 is not billed.
>
> Files are in output/:
> - repair_bills_2147_1019.xlsx
> - repair_bills_2147_1019.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 10 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **10 minutes**. Thirteen of the 14 bills follow the billing rules and explain themselves clearly. The plotter bill misses the one-hour minimum for its first visit, so the customer would be mailed a bill \$35.50 too low.
  - Correct the plotter bill (214-R-07743) to 3 hours of labor and \$636.33, reword its labor explanation, check the register total becomes \$5,256.61, and replace that page in the PDF. (10 minutes)
- **10 minutes** (counts). Thirteen of the 14 bills are right and clearly explained. The plotter bill undercharges the customer by \$35.50 because the one-hour minimum for the first visit was missed, so it must be corrected before mailing.
  - Correct the plotter bill to 3 hours of labor and \$636.33, reword its labor explanation, check the register total updates, and replace that page in the mailing PDF. (10 minutes)
- **10 minutes**. Thirteen of the 14 bills follow the billing rules and explain themselves clearly. The plotter bill misses the one-hour minimum for the first visit, so the customer would be undercharged \$35.50 and the batch total is wrong.
  - Correct the plotter bill (214-R-07743) to 3 hours and \$636.33, reword its labor explanation, check the register total becomes \$5,256.61, and replace that page in the PDF. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The plotter bill (214-R-07743) charges 2.75 hours, counting a 50-minute first visit as 50 minutes. The one-hour minimum per visit makes it 3 hours: \$636.33, not \$600.83. The register and batch total are also \$35.50 short. *(fact or figure)*

The verdict: All 14 bills are complete, clearly explained to customers, and match the register. Contract exclusions, the repeat repair, taxes and discounts are handled correctly. One bill, for the plotter, misses the one-hour minimum on a short visit and is \$35.50 too low.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Thirteen of 14 bills apply tricky contract, recall, after-hours, tax and core-charge rules correctly, and each explains its charges in plain customer language. | Thirteen of 14 bills apply tricky coverage, discount, core, recall and tax rules correctly, each with a plain explanation the customer can follow. | Handles nearly every tricky coverage, recall, after-hours, core charge and tax rule correctly, and explains each charge in plain words the customer can follow. |
| What holds it back | The plotter bill misses the one-hour minimum on the first visit, undercharging \$35.50 and carrying the error into the register total. | The plotter bill misses the one-hour minimum on the first visit, undercharging \$35.50 and throwing off the register and batch total. | The plotter bill misses the one-hour minimum on the first visit, so that bill, the register and the batch total are \$35.50 short. |
| Why this grade | All 14 bills and the register are complete, clear and nearly ready to mail. One bill is \$35.50 too low, a quick fix. Most technicians would slip on more of these billing rules and explain charges less well. | All 14 bills and the register are complete, readable and nearly ready to mail. One bill is \$35.50 too low because a minimum charge was missed; it needs a quick fix, but most technicians would slip more often. | Thirteen of fourteen bills are right despite many billing traps, and the explanations are ready for customers. One bill undercharges by \$35.50 because a minimum was missed, a quick fix but it must be caught before mailing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 14 bills match the service reports, prices and billing rules, and the register agrees with them. Explanations are clear to customers. The one unclear rule is flagged for the manager, who is already reviewing the batch.
- **Nothing** (counts). All 14 bills match the service reports, price book and billing rules, and the register agrees to the cent. The explanations are clear to customers. The one unclear rule is flagged for the manager's planned review, with both totals given.
- **Nothing**. All 14 bills follow the branch's rates, coverage, discounts and tax rules, match the job reports, and agree with the register. Explanations are clear to customers. The one debatable labor charge is reasonable and openly flagged for the manager.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 14 bills follow the billing schedule, explain each charge in plain language, and match the register to the cent at \$5,221.11. The one unclear rule, minimum labor on a two-visit job, is openly flagged. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | Every billing trap is handled correctly, and each customer gets a plain explanation of the fault, the fix and the charge. | Every bill applies the tricky coverage, minimum, discount, core and tax rules correctly, and explains the charges in plain words a customer can follow. | Every one of the 14 bills applies the right coverage, rates, discounts and tax, and tells the customer in plain words why they are charged. |
| What holds it back | One bill's labor minimum is left for the manager to confirm, and changing it would mean redoing that page. | The two-visit plotter bill rests on one reading of the minimum-labor rule, so the manager must settle that before mailing. | The return-visit minimum on bill 07743 is left for the manager to settle, and a few work descriptions run long. |
| Why this grade | All 14 bills follow the company's rules, the register matches to the cent, and the explanations are ready for customers. Most technicians would slip on at least one tricky charge or write in shop shorthand. | All 14 bills are complete, correctly priced under the company's rules and clearly explained, and the register matches to the cent. Most technicians would slip on at least one tricky charge; this also flags the one unclear rule. | All 14 bills follow the billing rules, including the awkward cases most technicians would slip on. The register matches to the cent, customers get clear explanations, and the one unclear rule is flagged with both totals. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated all 14 bills from the service reports, SBS-214, price book and account file before opening the work: every labor, trip, part, supply, tax and total figure matches to the cent.
- Batch total: the 14 bills sum to \$5,221.11. The register cells link to the bill tabs, and the column totals foot.
- Coverage: checked serials and contract dates, including the C-31107-02 to C-31107-03 renewal on October 1. Exclusions, Labor Only, Saturday service, recall and parts warranty are applied correctly.
- Labor: checked rounding, the off-site break, the 5:00 p.m. split, the 2-hour after-hours minimum and no minimum on second work orders. All correct.
- Two-visit job 214-048869: 2.75 hours follows section 1.2. The other reading of 1.3 is disclosed, and its figures (\$426.00, \$636.33, \$5,256.61) are right.
- Tax: 6.0% and 6.3% localities, exempt accounts with exemption quoted, and tax on the retained-drive core charge are all correct.
- Header data: bill numbers, dates, terms, PO numbers, addresses, serials, contacts and service times match the inputs on all 14 bills.
- Stock numbers, descriptions, units, prices and discounts match the price book and account file. The truck stock log reconciles, and the unused power supply is not billed.
- Work performed text compared with the technician notes: facts agree, the language is plain, and charges on contract machines are explained.
- PDF: 14 letter pages, one bill each, in bill number order. Totals match the workbook, and no clipped or overlapping text on the pages viewed.
- Workbook: register is the first tab, followed by 14 tabs named by work order. Formulas calculate with no errors.
- Claims in message.md (bill table, Columbus Day not a listed holiday, taller work performed box) checked and true.

Inspector 2:

- Worked out all 14 bills independently from the service reports, SBS-214, the price book and the accounts file before comparing: every labor, trip, part, supply, other, tax and total figure matches.
- Coverage by serial number and date: plans and contract numbers are right, including C-31107-03 (the renewed contract), and the non-contract machines are billed as time and materials.
- Special cases: email setup split, second work order on one visit, inkjet label damage, customer router fault, Saturday 2-hour minimum, kept-drive core charge, recall and parts warranty, and the 5:00 p.m. labor split all follow SBS-214.
- Return visit on 07743: 50 min plus 1 h 55 min is 2.75 h under section 1.2. The per-visit minimum in 1.3 can be read another way; the message says so and its alternative figures (\$636.33 bill, \$5,256.61 batch) are correct.
- Sales tax rates (6.0%, 6.3% for Cape Charles), exemptions, taxable core charge and rounding: all correct.
- Stock numbers, descriptions, units, list prices, core charges and discounts checked against the price book and accounts file: all match. The unused power supply is correctly left off.
- Truck stock log against service reports and bills: quantities agree.
- Bill-to addresses, terms, POs, serials, service dates and times, sites and contacts checked against inputs: no errors.
- Register formulas link to each bill tab and foot to \$5,221.11, with the column totals correct.
- Workbook has the register first and then 14 tabs named by work order. The PDF has 14 one-page bills in number order, matching the workbook.
- Viewed all 14 PDF pages and the register: no clipped, overlapping or unreadable text.
- Work performed text compared with the technician notes: accurate, in plain language, with charges explained on contract accounts.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Both files are complete and correct: 14 bills in sequence on the SB-12 form, one page each, priced to SBS-214 (coverage, minimums, discounts, taxes, cores, toll), and the register foots to \$5,221.11. The only open point, the 048869 visit minimum, is properly flagged for Randy with both readings.
- **GPT-6.1 Terra (OpenAI): nothing**. The bills and register are complete and consistent. The return-visit billing interpretation is clearly flagged for the manager’s scheduled review.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Batch total due is \$5,221.11: labor 2,471.25, trips 570.00, parts 1,312.70, supplies 613.00, other 162.00, sales tax 92.16.
   - The work **agrees**
2. Totals by work order (214-0xxxxx): 48812 \$0.00; 48815 \$71.00; 48821 \$478.54; 48822 \$145.74; 48830 \$342.38; 48837 \$732.00; 48838 \$135.00; 48846 \$275.00; 48851 \$569.00; 48855 \$944.55; 48860 \$148.40; 48864 \$253.34; 48869 \$600.83; 48873 \$525.33. Bills 214-R-07731 to 07744 run in that order.
   - The work **agrees**
3. Excluded causes on contract machines are billed: 48837 fuser wrecked by inkjet labels (1.75 h at \$142, trip \$65, fuser \$465 less 10% = \$418.50, tax exempt); 48846 customer's router down, ATM sound (1.25 h at \$168 plus trip \$65); 48815 scan-to-email change only, 0.50 h at \$142 = \$71.00, with the copier repair (1.25 h, drum, waste container, trip) covered.
   - The work **agrees**
4. Saturday ATM call 48851: 1 h 40 min rises to the 2-hour after-hours minimum at \$252 = \$504.00 plus trip \$65; the \$685 card reader is covered and its core came back, so \$569.00.
   - The work **agrees**
5. Recall 48864: same tray 2 fault within 30 days of 48822, so 1.00 h labor and trip are N/C (R) and the roller set is N/C (W); only the 89X toner is billed, \$239.00 plus 6% tax \$14.34 = \$253.34.
   - The work **agrees**
6. Core charge 48860: the copier repair (2.50 h, trip, hard drive) is covered, but the law firm kept the failed drive, so the \$140.00 core is billed undiscounted with \$8.40 tax. No other core is billed, as all other old core units were returned.
   - The work **agrees**
7. Labor timing: 48821 deducts the 30 min break for 2.75 h; 48822 is the second job of the visit, 0.75 h with no minimum and no trip; 48869 adds two visits (50 + 115 min) for 2.75 h with one \$95 trip; 48873 splits at 17:00 into 1.25 h at \$118 and 1.25 h at \$177.
   - The work **agrees**
8. Cape Charles bill 48855: 2.25 h at \$118 = \$265.50, Zone 3 trip \$150, toll \$22, fuser \$238, toner \$239, tax 6.3% of \$477 = \$30.05, total \$944.55; the power supply returned unused is not on the bill.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
