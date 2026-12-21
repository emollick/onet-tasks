# Prepare the biweekly houseboat plant payroll

[All jobs](../../../README.md) › [Office support](../../README.md) › [Bookkeeping, Accounting, and Auditing Clerks](../README.md) › everyday assignment for O\*NET task 18561

> **O\*NET task:** Prepare and process payroll information.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn two weeks of clock data, absences and HR changes into a finished payroll register, journal entry and payment schedule for 64 employees. |
|:---|:---|
| Employer (invented) | Laurel Fork Cruisers, Inc. (houseboat builder), Otter Gap, KY |
| To hand over | Excel payroll workbook: hours by week, register, journal entry, payments |
| Time a person needs from scratch | **8 hours** (three estimates: 8, 8, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Opal Bryant <obryant@laurelforkcruisers.com>  
> **To:** Samantha Green <sgreen@laurelforkcruisers.com>  
> **Date:** Monday, July 13, 2026, 9:12 AM  
> **Subject:** PR14, paid Thursday
>
> Samantha,
>
> Please run PR14 today. Period is 6/29 to 7/12, pay date Thursday 7/16. All 64 people, hourly and salaried.
>
> I want one Excel workbook, PR14_Register_2026-07-16.xlsx, with the same four tabs and columns as PR13:
>
> 1. Hours by Week
> 2. Register, by department, with totals and YTD carried forward
> 3. Journal Entry
> 4. Payments, with amounts and due dates
>
> Keep live formulas in it so I can trace a number. Gross to net has to foot and the entry has to balance before it comes to me.
>
> Attached:
>
> - Clock export for both weeks
> - Carl's missed punches and absence log
> - Graciela's change notice. There's a lot on it this time: a new hire, Bernice's final check, raises, and Logan's garnishment.
> - Payroll master (employees, deductions, 2026 rates, GL accounts). It's still as of PR13. Use Graciela's changes in your run but leave the master alone. I'll update it after I sign off.
> - Payroll rules
> - PR13 register, for layout and YTD
>
> The July 3 holiday is in week 1, so check who qualifies.
>
> Paper checks start at 4217. Number them in register order.
>
> I'll review it first thing tomorrow and Silvia releases the bank file Wednesday.
>
> Opal
>
> Opal Bryant  
> Controller, Laurel Fork Cruisers, Inc.  
> Otter Gap, Kentucky

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HR\_Change\_Notice\_PR14.pdf](inputs/HR_Change_Notice_PR14.pdf) · PDF, 5 KB
- [PR13\_Register\_2026-07-02.xlsx](inputs/PR13_Register_2026-07-02.xlsx) · Excel workbook, 29 KB
- [Payroll\_Master\_2026.xlsx](inputs/Payroll_Master_2026.xlsx) · Excel workbook, 23 KB
- [Payroll\_Rules\_Office\_Copy.docx](inputs/Payroll_Rules_Office_Copy.docx) · Word document, 37 KB
- [TimeClock\_Export\_2026-06-29\_to\_2026-07-12.csv](inputs/TimeClock_Export_2026-06-29_to_2026-07-12.csv) · CSV table, 35 KB
- [Time\_Exceptions\_PR14.xlsx](inputs/Time_Exceptions_PR14.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PR14\_Register\_2026-07-16.xlsx](output/PR14_Register_2026-07-16.xlsx) · Excel workbook, 80 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Opal,
>
> PR14 is ready for your review in PR14_Register_2026-07-16.xlsx. All 64 people are in, gross to net foots, and the entry balances at \$129,799.20. As a test, I ran PR13's hours through the same pay and tax rules, and all 63 people matched the PR13 register to the cent.
>
> | | PR13 | PR14 |
> |---|---|---|
> | Gross | 115,710.78 | 119,074.54 |
> | Deductions | 29,765.96 | 30,973.42 |
> | Net | 85,944.82 | 88,101.12 |
>
> Net pay is \$76,105.10 in direct deposit (53 people) and \$11,996.02 in 11 paper checks, 4217–4227.
>
> **Needed before release**
> 1. **Logan's garnishment payee.** Graciela's notice says to pay the creditor's attorneys but doesn't name the firm. It should be on the court order in his HR file. The check is \$313.20, which is 25% of his \$1,252.79 disposable earnings. I assumed it goes out as check 4228 on pay date.
> 2. **Sanjay Snyder's bank details.** He is new to direct deposit, so his account needs to be in the file before Silvia releases it Wednesday. His net is \$823.83.
>
> **July 3 holiday: 53 people paid, 4 hourly people not**
> - **Jeremy Frogge:** he had an unexcused no-show on 7/2, the last scheduled day before the holiday. This costs him \$150.40, so he may ask.
> - **Jesse Rexroat:** he had 46 days of service and needs 60.
> - **Sanjay Snyder:** he started 7/6.
> - **Janice Redmon:** she is part-time.
> - **Bobby Pruitt:** he was paid. His 7/6 absence was unpaid but excused.
>
> Claywell, Gossage and Keeton each worked 5 hours that day. They get those hours, which were overtime, plus the 8 holiday hours.
>
> **Graciela's changes**
> - **Bernice's final check:** it is \$2,064.63 gross and \$1,509.22 net, including 27.50 hours of PTO (\$570.63).
> - **Raises:** they start in week 2, so week 1 and the holiday are at the old rates. The register's Base Rate column shows the new rate.
> - **Tool advances:** Jared Huddleston's last deduction was \$18.40, all he had left. Dalton Irvin owes \$134.90 after this pay.
>
> **Due dates**
> - **Federal deposit:** \$22,391.65, due Wednesday 7/22.
> - **Kentucky withholding:** \$3,499.65, due Monday 8/10. A 7/16 pay date falls in the second half of the month.
> - **Quarterly items:** due 10/31, which is a Saturday.
>
> **Tracing a number**
> - The four tabs and their columns match PR13. The inputs behind the formulas are to the right of the Hours and Register columns and don't print.
> - I added 12 tie-out checks under the journal entry, and all show OK.
> - The payroll master is unchanged. The yellow cells and the PR14 Notes column show what to update after you sign off.
>
> Samantha

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 64 people's pay from the source files and every figure matched. The accounting entry balances, the payment dates are right, the formulas are live, and the one unknown, the law firm's name, is clearly flagged.
- **Nothing** (counts). I recalculated pay for all 64 people from the time records and change notice, and every figure matched to the cent. The accounting entry balances, the due dates are right, and formulas are live.
- **Nothing**. An independent recalculation of all 64 paychecks from the time records, HR changes and tax rates matched to the cent. The journal entry balances, formulas are live, and payment amounts, due dates and check numbers are right.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The payroll is right and ready for review: hours, holiday pay, raises, the final check and the garnishment all follow the source files. Gross ties to net, the entry balances at 129,799.20, and formulas are live. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every hour, rate change, holiday exception and the garnishment is handled correctly, with live formulas tracing from daily punches through to the journal entry. | Every pay change, missed punch, holiday test and the garnishment is handled correctly, with live formulas and twelve tie-out checks that all agree. | Every tricky pay change, holiday test, tax and garnishment is calculated correctly with live formulas, and the journal entry balances with twelve tie-out checks. |
| What holds it back | Employee inputs, tax tables and notes sit in wide support columns off to the right, and no short summary lists what changed this pay. | Explanations and tax workings sit in wide, non-printing columns far to the right, with no short summary of exceptions for the controller. | Employee notes sit far to the right in a non-printing area, and lost or denied holiday pay is not explained there for the reviewer. |
| Why this grade | A payroll with many traps came out right for all 64 people. It balances, keeps last period's layout, and includes twelve visible checks. Most clerks would slip on at least one item or leave less of a trail. | A payroll with many traps came out right: mid-period raises, holiday eligibility, final check, garnishment and tax caps. It balances, can be traced by formula, and the controller could approve it as delivered. | All 64 people are paid correctly through a pay period full of traps, totals tie out and due dates are right. Most experienced clerks would slip somewhere; the controller could approve this with little or no rework. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated pay for all 64 people from the source files and every amount matched. The entry balances and formulas are live. The message overlooks some updated tool-loan balances, but the workbook shows them correctly.
- **Nothing** (counts). I recalculated pay for all 64 people from the source files and every figure matched. The entry balances and due dates are right. The unnamed law firm is clearly flagged, and updated tool balances are in the register.
- **Nothing**. Hours, rates, deductions and year-to-date figures agree with the source files, and the totals balance. The missing law-firm name is clearly flagged. The unmentioned tool-loan balances are already correct in the register.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says the yellow cells and notes show what to update in the payroll master. They skip seven employees whose tool-loan balances dropped this pay. The correct new balances are in the register's "Tool Balance after PR14" column, which the message should have mentioned. *(missing)*

The verdict: The payroll is right to the cent for all 64 people, the entry balances, and the due dates and open questions are clearly set out. The one slip is an update guide that leaves out seven changed tool-loan balances, which the workbook shows correctly elsewhere.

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
| What it does best | Every tricky pay item is handled correctly with traceable formulas, and the totals are proved by twelve tie-out checks and a rerun of last period. | Every HR change, missed punch and holiday exception is handled correctly, with live formulas and twelve tie-out checks that let the controller trace any number. | Every tricky pay item, including holiday eligibility, mid-period raises, the garnishment and the final check, is right, traceable by formula and tied out. |
| What holds it back | The note on updating the payroll master skips seven routine tool-loan balances, though the correct figures are in the register. | The note on updating the payroll master omits seven employees whose tool-loan balances also dropped, though the correct balances are in the register. | The message's guide to updating the payroll master leaves out seven employees whose tool-loan balances also dropped this pay. |
| Why this grade | The payroll is correct for all 64 people, balances, and follows last period's layout. It handles holiday, raise, garnishment and final-pay rules properly, and flags two items to settle before release. Most clerks would slip somewhere. | The payroll is right, balances and follows last period's layout. It handles the tricky raises, garnishment, final check and holiday rules. It also flags the two items needed before release; most clerks would slip somewhere. | All 64 people are paid correctly, the entry balances and due dates are right. It also flags the missing garnishment payee and new-hire bank details before release. Most clerks would slip somewhere on a payroll with this many changes. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 64 pays independently from the clock export, missed punches, absence log, HR notice, master and rules: every register column matched to the cent, including gross 119,074.54, deductions 30,973.42 and net 88,101.12
- Traced 798 daily hour cells to the clock export and missed-punch corrections: no differences; 4,141.75 + 48.50 = 4,190.25 hours confirmed
- July 3 holiday eligibility: 53 paid; Frogge, Rexroat, Snyder and Redmon not paid; Pruitt paid as an excused absence. All agree with the rules
- HR changes: raises from week 2, Wallace's second shift in week 2, Hadley's and Vincent's W-4s, 401(k) changes, Irvin's tool advance, Bernice's 27.50 hr payout and Snyder's hire are all applied correctly
- Hoover garnishment: disposable 1,252.79 x 25% = 313.20, less than the amount over the 435 floor. Correct
- Federal tables and rates in the Register support area match the payroll master
- Employer taxes, 401(k) match, FUTA 12.47 and KY UI 104.36 recomputed; journal entry lines match and balance at 129,799.20
- Payments: 53 direct deposits for 76,105.10 and 11 checks for 11,996.02, numbered 4217-4227 in register order; due dates 7/22, 8/10 and 10/31 (a Saturday) are right
- YTD gross and YTD FLSA OT premium carry forward correctly from PR13 for every employee
- Ran PR13 hours through the same rules, with the register's rounding order: all 63 match PR13, so the claim in the message holds
- Full recalculation of the workbook in LibreOffice: no value changed and all 12 tie-out checks show OK
- Page images checked: four tabs in the PR13 layout, nothing cut off or overlapping

Inspector 2:

- I rebuilt hours from the clock export, the 6 signed punch corrections and the absence log. Total hours worked are 4,190.25 and match the Hours tab.
- I compared the HRS column with the rounded punches for all 505 unflagged rows. There were no differences and no duplicate rows.
- I independently computed gross, every deduction, net, YTD, FLSA premium, match, FUTA and KY UI for all 64 people. All matched the Register to the cent: gross 119,074.54, deductions 30,973.42, net 88,101.12.
- Holiday eligibility: 53 of 57 hourly people were paid. Frogge, Rexroat, Snyder and Redmon were correctly excluded, and Pruitt was correctly paid.
- All the HR notice changes were applied correctly: week-2 raises, Wallace's second-shift differential, Hadley's and Vincent's W-4s, the 401(k) changes, Irvin's tool advance and Bernice's final check.
- Hoover garnishment: disposable earnings are 1,252.79 and 25% is 313.20, which is less than the 817.79 over the floor. Correct.
- The journal entry balances at 129,799.20, the accounts match the GL list, and the plant/office split is correct.
- Payments: 53 direct deposits at 76,105.10 and 11 checks (4217-4227) at 11,996.02. The 7/22 federal and 8/10 Kentucky due dates are right under the filer-status table.
- PR13 re-run claim: using the workbook's credit rounding, PR13's pay, taxes and child support reproduce. My own rounding method differed by one cent on two people, so the claim holds.
- I checked formula consistency down the columns I compared and did a full LibreOffice recalculation. There were no broken formulas and no changed values.
- Layout: the four tabs and their headers match PR13. The support columns are outside the print areas, and the four page images I viewed were not cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Hours (57 hourly employees, after six missed-punch corrections, OT only on hours worked over 40 each week): regular 4,031.00, overtime 159.25, holiday 424.00, PTO 163.50 (136.00 from the log plus 27.50 payout to Martinez; Fox's 8 PTO hours are salaried, log only).
   - The work **agrees**
2. Holiday pay: 53 hourly employees get 8 hours. Not paid: Frogge (unexcused absence 7/2), Rexroat (46 days of service), Redmon (part-time), Snyder (hired 7/6). Claywell, Gossage and Keeton also get 5 worked hours for July 3, taking week 1 to 45 worked.
   - The work **agrees**
3. Company gross pay 119,074.54; net pay 88,101.12; total deductions 30,973.42. Rounding order may move totals by some cents. Direct deposit 76,105.10 (53 people); paper checks 11,996.02 (11 checks, 4217-4227).
   - The work **agrees**
4. Withholding totals: federal 5,192.43, Social Security 6,969.62, Medicare 1,629.99, Kentucky 3,499.65, city license fee 1,190.78 (1% of full gross). 941 deposit 22,391.65 = FIT + 2 x (SS + Medicare), semiweekly depositor paid on a Thursday, due Wednesday 7/22/2026. Kentucky is due 8/10/2026.
   - The work **agrees**
5. Hoover garnishment 313.20: gross 1,509.38 less FIT 85.95, SS 89.60, Medicare 20.95, KY 45.00 and city 15.09 = disposable 1,252.79; 25% is less than the 817.79 over the 435.00 floor. Hoover net 819.15.
   - The work **agrees**
6. Martinez final check: gross 2,064.63 (64 regular hours 1,328.00, holiday 166.00, 27.50 PTO 570.63), net 1,509.22.
   - The work **agrees**
7. Wallace gross 1,894.00: week 1 40 x 19.75 = 790.00 plus holiday 158.00 at the old rate; week 2 40 x 21.00 = 840.00, shift differential 40.00, 2 OT hours x 33.00 = 66.00. Snyder gross 972.88 (40 regular and 3.5 OT hours at 21.50), net 823.83.
   - The work **agrees**
8. Journal entry balances at 129,799.20. Employer cost: SS/Medicare match 8,599.61, Kentucky UI 104.36 and FUTA 12.47 (UI on Pyles up to the 12,000 base, York, Rexroat, Redmon and Snyder; FUTA on Rexroat and Snyder only), 401(k) match 2,008.22; 401(k) remittance 6,160.17.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
