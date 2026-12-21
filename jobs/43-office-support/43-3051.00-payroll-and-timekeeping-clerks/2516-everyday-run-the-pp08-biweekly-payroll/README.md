# Run the PP08 biweekly payroll

[All jobs](../../../README.md) › [Office support](../../README.md) › [Payroll and Timekeeping Clerks](../README.md) › everyday assignment for O\*NET task 2516

> **O\*NET task:** Compute wages and deductions, and enter data into computers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compute gross-to-net pay for 18 laundry employees for one biweekly period, then produce the payroll register and the accounting system's import file. |
|:---|:---|
| Employer (invented) | Kearsley Linen & Uniform Service, Flint, MI |
| To hand over | Excel payroll register and CSV payroll import file |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Graciela Montgomery <gmontgomery@kearsleylinen.com>  
> **To:** Silvia Nunez <snunez@kearsleylinen.com>  
> **Date:** Monday, April 13, 2026, 11:42 AM  
> **Subject:** Fwd: PP08 hours
>
> Hey Silvia,
>
> Hours are in, so PP08 is all yours. Period is 3/29 to 4/11, checks dated Friday the 17th. Douglas's note is below.
>
> Can you run everybody, gross down to net, and send me the usual two things:
>
> 1. The payroll register in Excel. Same columns and the same two parts as the PP07 one, with totals. Please leave the formulas in so I can click on a number and see where it came from.
> 2. The import file for Ledgerline, PR2026-08.csv, set up the way the layout sheet says.
>
> I put the route sales in there too so you can do the drivers' commission. The pay master is current as of this morning, and rates and tax tables are in the desk reference like always. This one's the second check of the month, so life insurance comes out.
>
> If I have both by end of day Tuesday I'll post Wednesday morning and we're in good shape for direct deposit.
>
> Thanks!  
> Graciela
>
> Attached: PP08_approved_hours.xlsx, PP08_route_sales.csv, Employee_pay_master.xlsx, Payroll_desk_reference_2026.docx, Import_layout_PRBATCH.txt, PP07_payroll_register.pdf
>
> ---------- Forwarded message ----------  
> **From:** Douglas Rivera <drivera@kearsleylinen.com>  
> **To:** Graciela Montgomery <gmontgomery@kearsleylinen.com>  
> **Date:** Monday, April 13, 2026, 9:15 AM  
> **Subject:** PP08 hours
>
> Morning. Both weeks attached, all checked and signed off. Good Friday is in there as the holiday, plus the hours for the crew that came in to get the hospital linen out. Renee covered Maxine's route on Thursday the 9th. Terrence turned in his boot receipt, that's on the last tab.
>
> Busy week after Easter so there's some overtime.
>
> Doug

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Employee\_pay\_master.xlsx](inputs/Employee_pay_master.xlsx) · Excel workbook, 12 KB
- [Import\_layout\_PRBATCH.txt](inputs/Import_layout_PRBATCH.txt) · text, 2 KB
- [PP07\_payroll\_register.pdf](inputs/PP07_payroll_register.pdf) · PDF, 11 KB
- [PP08\_approved\_hours.xlsx](inputs/PP08_approved_hours.xlsx) · Excel workbook, 10 KB
- [PP08\_route\_sales.csv](inputs/PP08_route_sales.csv) · CSV table, 3 KB
- [Payroll\_desk\_reference\_2026.docx](inputs/Payroll_desk_reference_2026.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PP08\_payroll\_register.xlsx](output/PP08_payroll_register.xlsx) · Excel workbook, 62 KB
- [PR2026-08.csv](output/PR2026-08.csv) · CSV table, 10 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Graciela,
>
> PP08 is done for all 18 people. The register and the Ledgerline import file are ready for you to post Wednesday.
>
> | | PP08 |
> |---|---|
> | Gross | 34,396.54 |
> | Boot reimbursement (non-taxable) | 84.99 |
> | Taxes | 5,005.84 |
> | Deductions | 4,185.99 |
> | **Net pay** | **25,289.70** |
>
> The first two tabs of the register are the same Part 1 and Part 2 as PP07. The tabs behind them hold the hours, route sales, rates and tax steps the formulas read from. Hours tie to Doug's totals, and the import file ties to the register by code. I also ran the PP07 gross figures through the same tax and deduction rules, and every PP07 net came out to the penny.
>
> **Please confirm before you post**
> - **Andre's pay advance:** I took \$30.00 instead of the usual \$50.00, because the pay master shows a \$30.00 balance after the 4/3 check. If he has paid \$50 on each of the three checks since 2/20, he would still owe \$50.00. If \$50.00 is right, the other \$20.00 can come out on PP09.
> - **Terrence's boots:** The \$84.99 is under the \$100 yearly limit, but I can't see whether he was reimbursed for boots earlier this year.
>
> **How I handled a few things**
> - **Good Friday:** Full-time hourly staff got 8 holiday hours, and the crew's hours worked are on top. Holiday, PTO and sick hours don't count toward overtime. Dawn is part-time, so she got no holiday pay.
> - **Renee and Maxine:** Thursday 4/9 Route 1 sales went to Renee and were added to her own route for the week's commission. Maxine has 8 hours of PTO that day.
> - **Aisha and Marcus:** They worked both shifts, so I combined their two lines for overtime. The 2nd shift premium is only on their 2nd shift hours.
> - **Patrice's garnishment:** It is \$265.79 this check, 25% of her disposable earnings.
>
> **After you post**
> - Update the pay master: Patrice's balance drops to \$879.63, and Andre's advance is paid off if \$30.00 was right.
> - I left the prepared and posted dates and the posted-by name blank on the register for you to fill in.
>
> Files are in output/:
> - PP08_payroll_register.xlsx
> - PR2026-08.csv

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

- **Nothing**. I recalculated every paycheck from the source files, and all 222 import lines matched to the cent. The register agrees with the import file, follows last period's format and keeps working formulas, so it can be posted.
- **Nothing** (counts). I recalculated every employee's pay from the source files and all 222 import rows matched to the cent. The register follows last period's layout with working formulas, and the import file follows the layout sheet.
- **Nothing**. Everyone's pay, taxes and deductions follow the company's rules, the formulas are live, and the import file matches the register to the cent. It can be posted as it stands.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The payroll is right for all 18 employees, from hours and commission through taxes, deductions and net pay. The register keeps working formulas and last period's layout, and the import file follows the layout sheet and matches it. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every pay, tax, deduction and net figure is right for all 18 people, and the import file matches the register to the cent. | Every paycheck is calculated correctly by live formulas traced back to hours, rates and tax tables, and the import file matches to the cent. | Every employee's pay is right from gross to net, with live formulas tracing back to hours, rates and tax tables. |
| What holds it back | No short note points out the unusual items, such as the final \$30 advance repayment or the changed garnishment amount. | No short cover note points out this period's unusual items, such as the final advance repayment or the split route commission. | No short note points out the unusual items, such as the final advance repayment, the garnishment and the boot reimbursement. |
| Why this grade | I recalculated the whole payroll and all 222 import rows matched. The tricky items were handled correctly, every number traces back through live formulas, and the manager could post it without fixing anything. | All 18 paychecks are right, including tricky overtime, commission, garnishment and final-advance cases. The register matches last period's format, numbers can be traced by clicking, and the import file balances and is ready to post. | All 18 paychecks are correct, including tricky overtime, commission, tax and court-order rules. The import file balances for every employee and follows the layout. Most clerks would slip somewhere or leave a thinner calculation trail. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 18 people's pay from the source files and every figure in the import file matched to the cent. The register has live formulas and the familiar layout, and the small judgement calls are clearly flagged.
- **Nothing** (counts). I recalculated all 18 paychecks from the source files, and all 222 import lines matched to the penny. The register follows last period's layout with working formulas, and the message flags the two points worth confirming.
- **Nothing**. I recalculated all 18 paychecks from the source files and every amount matched to the penny. The import file follows the layout, the register has working formulas, and the two uncertain items are clearly flagged.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The payroll is right for all 18 people, to the penny. The register keeps working formulas and last period's layout, the import file follows the layout sheet, and the note flags a doubtful pay-advance balance. Nothing was found wrong.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every pay, tax, deduction and net amount for all 18 people is correct, and live formulas trace each one to its source. | Every paycheck amount, from overtime and commission to taxes and garnishment, is right to the cent, and live formulas trace each back to its source. | Every paycheck traces by live formula from approved hours to net pay, and the import file ties to the register by code. |
| What holds it back | The formulas lean on long lookups across many supporting tabs, so tracing one number takes several clicks. | The register formulas are long lookups across several tabs, so tracing one number takes a few clicks, and the prepared date is left blank. | The import-file comparison figures on the Checks tab are typed in, so they would not catch a later change to the import file. |
| Why this grade | I recalculated the payroll independently and all 222 import amounts matched. The tricky overtime, commission, garnishment and pay advance cases were handled correctly, and the two real doubts were raised before posting. Most clerks would slip somewhere. | I recalculated all 18 paychecks and every amount matched. The import file follows its layout, the register mirrors last period's, and the message flags a doubtful pay advance balance most clerks would miss. | All 18 paychecks follow the company's rules, including tricky overtime, commission and garnishment. The import file is ready to load, and the note flags the doubtful pay-advance balance. Most clerks would slip somewhere or explain less. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 18 employees from gross to net with separate code, working only from inputs/. Every hour, amount and taxable wage matched the 222 rows of PR2026-08.csv with no differences.
- Overtime: weekly hours over 40, with both shift lines combined for Aisha and Marcus, and a regular rate that includes shift premium and commission to 4 decimals. All OTP lines matched.
- Route commission: weekly 1.5% / 2.5% tiers on net sales by the driver who ran the route, with the 4/9 Route 1 sales credited to Renee. All COM lines matched.
- Holiday, PTO and sick hours: 8 holiday hours for full-time hourly staff, none for part-time Dawn, and none counted toward overtime. Correct.
- FIT, SS, MCR, MI and Flint taxes (old and new W-4s, Step 2(c) tables, credits, extra withholding, nonresident Flint share) all matched to the cent.
- Deductions: pre-tax treatment, life insurance on the 2nd check, child support of 168.00, and garnishment of 265.79 leaving a balance of 879.63. All correct.
- Andre's advance: 30.00 agrees with the pay master balance, and the conflict with the 50.00-per-check history is correctly flagged for confirmation.
- Import file: header, field order, date format, batch number, E/T/D/N order, five T rows per employee and no zero E or D rows follow the layout sheet. E - T - D = N for all 18 employees.
- Register workbook: recalculated in LibreOffice with no value changes. The formulas trace to the source tabs, and the Pay master and Deductions tabs match the originals.
- Register columns and the two-part layout match the PP07 PDF, totals are present, and the page images checked are readable.
- Message claim that PP07 nets reproduce to the penny: re-ran PP07 gross figures through the same rules and all 18 nets matched.
- Message totals (gross 34,396.54, taxes 5,005.84, deductions 4,185.99, net 25,289.70) agree with the register and the import file.

Inspector 2:

- Recomputed all 18 employees gross to net from the original inputs: gross 34,396.54, RMB 84.99, taxes 5,005.84, deductions 4,185.99, net 25,289.70. All match the register and the message.
- Compared every hours, earnings, taxable wage, tax, deduction and net cell in Part 1 and Part 2 with my own figures: no differences.
- Compared all 222 rows of PR2026-08.csv with my own figures (hours, amount, taxable wages): no differences.
- Checked the import layout: header, batch number, check date, E/T/D/N order, five T rows per person and no duplicate codes all follow the layout sheet. Zero E and D rows are left out, and E - T - D = N for everyone.
- Recalculated the workbook in LibreOffice: the stored values match, there are no errors, and the formulas are live and consistent down each column.
- Checked overtime: weekly 40-hour test, holiday/PTO/sick excluded, both shift lines combined for Aisha and Marcus, and shift premium and commission in the regular rate. All correct.
- Checked commission: weekly tiers on net sales, with Route 1 on 4/9 credited to Renee. Correct.
- Checked the rates and federal tables against the desk reference, including 2019-or-earlier W-4s, Step 2(c), 4(a), 4(b), credits and extra withholding. Correct.
- Checked Patrice's garnishment: 25% of 1,063.17 = 265.79, leaving a balance of 879.63. Marcus's support of 168.00 is under the 50% limit. Both correct.
- Checked Andre's advance: 30.00 matches the pay master balance, and the conflict with three 50.00 repayments on 200.00 is correctly raised in the message.
- Reran PP07 gross through the same rules: all 18 PP07 nets match to the cent, as the message claims.
- Compared the register columns and two-part layout with PP07: same structure, with totals. The page images I opened (Part 1, Part 2, Weekly, Tax calc, Orders, Hours, Pay master, Rates, Checks) are readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Gross wages for 18 employees are \$34,396.54 (SAL 8,673.08, REG 21,184.84, SHF 230.36, COM 1,228.00, OTP 578.26, HOL 2,094.00, PTO 152.00, SICK 256.00), plus a non-taxable \$84.99 boot reimbursement to Whitlock. Hours worked 1,131.50, overtime hours 55.00.
   - The work **agrees**
2. Total net pay is \$25,289.70 = gross 34,396.54 + reimbursement 84.99 - taxes 5,005.84 - deductions 4,185.99.
   - The work **agrees**
3. Taxes: FIT 1,335.71, SS 2,002.77, MCR 468.40, MI 975.63, FLT 223.33. Taxable wages: SS/Medicare 32,302.49, federal/MI 31,124.95, Flint 28,195.94. A cent or two per person from rounding order is fine.
   - The work **agrees**
4. Deductions: MED 1,849.50, DEN 244.55, 401K 1,177.54, ROTH 122.51, LIFE 71.10, CU 240.00, GIVE 17.00, ADV 30.00, CS 168.00, GARN 265.79. LIFE is taken because 4/17 is the second April check; Simmons's advance takes only the remaining \$30.00.
   - The work **agrees**
5. Tackett (1041): commission 110.75 + 195.06 = 305.81, including Route 1 on 4/9; week 2 regular rate with commission is 21.6948, 6.5 overtime hours give OTP 70.51; gross 1,903.20, net 1,412.25.
   - The work **agrees**
6. Holloway (1040): garnishment 265.79 = 25% of disposable earnings 1,063.17 (gross 1,252.13 less 188.96 in taxes); it leaves more than the protected 435.00 and is under the 1,145.42 balance; net 797.38.
   - The work **agrees**
7. Drummond (1015): 2019-or-earlier Single W-4 with 1 allowance and \$10 extra gives FIT 187.90; Flint nonresident tax on 35% of wages gives FLT 3.41; commission 389.55; net 1,576.41.
   - The work **agrees**
8. PR2026-08.csv has a header plus 222 detail rows (all five T rows for everyone, zero E and D rows left out, one NET row each), and E - T - D = N for every employee. Net by employee: 1003 2,435.48; 1007 1,776.33; 1009 1,418.37; 1012 2,097.24; 1015 1,576.41; 1018 2,203.23; 1021 1,121.14; 1024 1,363.63; 1026 1,197.86; 1029 1,549.07; 1031 1,099.04; 1033 1,118.35; 1034 1,110.98; 1036 1,381.36; 1037 512.14; 1039 1,119.44; 1040 797.38; 1041 1,412.25.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
