# Process April employee prescription plan claims

[All jobs](../../../README.md) › [Health support](../../README.md) › [Pharmacy Aides](../README.md) › everyday assignment for O\*NET task 2058

> **O\*NET task:** Process medical insurance claims, posting bill amounts and calculating copayments.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Price and post a month of employee prescription claims, work out each copay, and prepare the payroll deduction list and the group invoice. |
|:---|:---|
| Employer (invented) | Sheyenne Care Pharmacy, Inc., Fargo, ND |
| To hand over | Excel claims register with accumulators, Excel payroll deduction list, and PDF invoice |
| Time a person needs from scratch | **7.5 hours** (three estimates: 7.5, 7.5, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 5 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Graciela Porter, Benefits and Payroll, Hjelmstad Senior Living <gporter@hjelmstadsenior.com>  
> **To:** Thuy Rios, Group Billing, Sheyenne Care Pharmacy <trios@sheyennecarerx.com>  
> **Cc:** Walter Lewis <wlewis@sheyennecarerx.com>  
> **Date:** Monday, May 11, 2026, 8:12 AM  
> **Subject:** Group 4471: April claims, due Thursday noon
>
> Thuy,
>
> My eligibility file as of May 1 is attached. Please process the April claims for our employee prescription plan and send me the following by noon on Thursday, May 14.
>
> 1. **April close workbook (.xlsx).** The posted claims register, with the allowed amount, member copay and plan payment on every claim, and the member accumulators through April 30. Use the same two sheets and columns as March.
> 2. **Payroll deduction list (.xlsx), in its own file.** One line per employee, dependents rolled in, subtotaled by campus as in March. I forward this to the campus payroll clerks, so no drug names, prescription numbers or dependent detail on it. The pay dates are May 22 and June 5. A net deduction of \$100.00 or less comes out on May 22. Anything over \$100.00 is split evenly over the two, with any odd cent on May 22. Leave off employees who net to zero. An employee who has left us has no May check, so list that person under the separated heading with the net amount only. I will collect it myself.
> 3. **Invoice (.pdf).** Same layout as March, next number in sequence, dated May 14.
>
> Price and apply copays from Exhibit B and the first-half price file. Jordan Carr tells me your April claims export is in the group folder with both of those and the three March files.
>
> I tie the register, the deduction list and the invoice to each other to the cent before anything goes to payroll or accounts payable. If they do not agree, all three come back to you.
>
> Graciela Porter  
> Benefits and Payroll Manager  
> Hjelmstad Senior Living

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Exhibit\_B\_Benefit\_and\_Pricing\_2026.pdf](inputs/Exhibit_B_Benefit_and_Pricing_2026.pdf) · PDF, 6 KB
- [GRP4471\_March\_2026\_close.xlsx](inputs/GRP4471_March_2026_close.xlsx) · Excel workbook, 19 KB
- [GRP4471\_claims\_2026-04.csv](inputs/GRP4471_claims_2026-04.csv) · CSV table, 11 KB
- [GRP4471\_price\_file\_2026H1.xlsx](inputs/GRP4471_price_file_2026H1.xlsx) · Excel workbook, 9 KB
- [Hjelmstad\_eligibility\_2026-05-01.xlsx](inputs/Hjelmstad_eligibility_2026-05-01.xlsx) · Excel workbook, 12 KB
- [Hjelmstad\_payroll\_deductions\_2026-03.xlsx](inputs/Hjelmstad_payroll_deductions_2026-03.xlsx) · Excel workbook, 7 KB
- [Invoice\_G4471-2603.pdf](inputs/Invoice_G4471-2603.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [GRP4471\_April\_2026\_close.xlsx](output/GRP4471_April_2026_close.xlsx) · Excel workbook, 24 KB
- [Hjelmstad\_payroll\_deductions\_2026-04.xlsx](output/Hjelmstad_payroll_deductions_2026-04.xlsx) · Excel workbook, 7 KB
- [Invoice\_G4471-2604.pdf](output/Invoice_G4471-2604.pdf) · PDF, 3 KB

Invoice\_G4471-2604.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Invoice_G4471-2604.pdf, page 1" width="300"></a>

Covering note. The graders had it too.

> Graciela,
>
> The April close workbook, payroll deduction list and invoice G4471-2604 are ready. All three agree to the cent.
>
> | | Register | Deduction list | Invoice |
> |---|---|---|---|
> | Member pay | 2,749.53 | 2,749.53 | 2,749.53 |
> | Plan share | 40,506.36 | – | 40,506.36 |
> | Admin fee (86 net paid claims) | 193.50 | – | 193.50 |
> | **Total due June 3** | **43,449.39** | – | **43,449.39** |
>
> The deductions come out as 1,872.09 on May 22 and 833.77 on June 5. You collect the other 43.67 yourself.
>
> **When you tie out**
> - **Fargo will look 43.67 apart.** The invoice shows Fargo member pay of 930.59, and the deduction list subtotal is 886.92. The difference is H10412, whose coverage ended April 10 and who is under the separated heading. The "All campuses" line includes that amount.
> - **One March claim was reversed in April.** Claim 2603-0836 (H10483) is credited at its original amounts, which takes 60.00 off that employee's deduction. The net is 45.00, so it all comes out on May 22.
> - **Two April claims were also reversed in April.** They belong to H40151 and H30142, and each nets to zero.
> - **H20114 is not on the deduction list.** This member reached the \$1,500.00 out-of-pocket maximum in March, so the plan paid those April claims in full. H10355 reached it in April and owes only 10.00.
>
> **Rejected claims**  
> These five are on the register at zero. They are not billed to you or deducted, and the pharmacy bills the employee directly.
>
> | Claim | Employee | Reason |
> |---|---|---|
> | 2604-0752 | H10412 (dependent) | Filled April 17, after coverage ended April 10 |
> | 2604-1118 | H10412 | Filled April 30, after coverage ended April 10 |
> | 2604-1054 | H30188 (dependent) | Filled April 27, before coverage began May 1 |
> | 2604-0394 | H20177 | Product not covered |
> | 2604-1078 | H10439 | Product not covered |
>
> If either coverage date in your May 1 file is wrong, please tell us before you release payroll, because all three files would change.
>
> Please forward only the deduction list to the campus clerks. It has no drug names, prescription numbers or dependent detail. The close workbook has all three.
>
> I tested the pricing and copay calculations by re-running March, and every claim and member balance matched your March close.
>
> Files are in output/:
> - GRP4471_April_2026_close.xlsx
> - Hjelmstad_payroll_deductions_2026-04.xlsx
> - Invoice_G4471-2604.pdf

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

- **Nothing**. The register, deduction list and invoice agree to the cent. The tricky claims I checked follow the pricing agreement, the departed employee is listed correctly, and the layouts match March. It can go straight to payroll and accounts payable.
- **Nothing** (counts). I recalculated every claim from the contract and price file, and charges match, following March's method. Register, payroll list and invoice agree to the cent; the departed employee, pay-date splits and privacy limits are handled as asked.
- **Nothing**. I recalculated all 97 claims from the contract and price list, and every amount matched. The register, deduction list and invoice agree to the cent, and the pay splits, departed employee and layout follow the request.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The register, payroll deduction list and invoice are ready to use. Every claim was priced correctly under the contract, the three files agree to the cent, and they follow the March layout. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | Every claim is priced and shared correctly under the contract rules, and the register, deduction list and invoice agree to the cent. | Every claim is priced and split correctly under the contract, and the register, deduction list and invoice agree to the cent. | Every claim is priced correctly under the contract, and the register, deduction list and invoice agree to the cent. |
| What holds it back | No short note flags the five rejected claims, the departed employee or the member who reached the yearly maximum. | It comes with no short note pointing out the rejected claims, the March reversal credit or the departed employee's balance. | Nothing in the files points out the rejected claims, the March reversal or the employee who reached the yearly maximum. |
| Why this grade | I recalculated all the claims independently and found no differences. The three files agree to the cent and follow March's layout. Most experienced billers would slip on at least one of the many pricing, refund or eligibility rules. | I recalculated every claim and member balance and found no errors. The three files agree exactly and match March's layout. Most experienced billers would slip on at least one of the many copay, reversal or eligibility rules. | I repriced all the claims and found no differences. Tricky reversals, rejections, yearly caps and the departed employee are handled correctly, and all three files tie. Most people would slip somewhere in a job this detailed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 97 claims from the contract and price file. Every charge and member balance holds under March's method, and the register, deduction list and invoice agree to the cent. Layout, dates and privacy limits follow the request.
- **Nothing** (counts). I recalculated every claim, member balance and paycheck deduction from the source files and all matched. The register, deduction list and invoice agree to the cent, follow March's layout, and the clerks' list has no private details.
- **Nothing**. I recalculated every April claim from the contract and price file. All amounts owed match, the balances follow March's method, and the register, deduction list and invoice agree to the cent. The payroll list shows no private health details.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: All 97 claims, the member balances, the payroll deductions and the invoice are correct under the contract's pricing rules, and the three files agree to the cent. The covering message explains the reversals, rejections and separated employee accurately. Nothing needs correcting.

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
| What it does best | Every tricky claim is priced correctly, and the register, deduction list and invoice agree to the cent at 2,749.53 member pay and 43,449.39 total. | Every claim is priced to the contract, and the register, deduction list and invoice agree to the cent, including reversals, out-of-pocket caps and rejects. | All three files agree to the cent, with the tricky copay, reversal, secondary-coverage and termination cases handled as the contract says. |
| What holds it back | Totals are typed values rather than formulas, so the client cannot trace the sums inside the workbooks. | Totals are typed values without formulas, and rejection reasons appear on the register only as codes, so the message must explain them. | Totals are typed values rather than formulas, and the cover message is fairly dense for a routine monthly close. |
| Why this grade | All three files match March's format, agree to the cent and handle the reversals, rejected claims and departed employee correctly. The message explains the one apparent mismatch before the client finds it. Most professionals would slip somewhere. | All three files match March's format and tie exactly. Tricky cases are handled correctly, and the message explains the one difference the client would stumble on. Most experienced billers would slip on at least one claim. | Nearly a hundred claims are priced under fiddly rules with no mistake that matters. The files match March's layout, and the message explains the one difference the client would trip over. Most professionals would slip somewhere. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Repriced all 97 April transactions from Exhibit B and the price file with my own code: ingredient cost, fee, U&C, allowed, deductible, copay, DAW 2 difference, OOP adjustment, member pay, plan pay and admin fee match the register on every claim
- Ran the same code on the 66 March transactions: no differences and the March accumulators reproduced, so the rule reading agrees with the March precedent and the message's re-run claim is plausible
- Checked claim number, dates, Rx, fill, employee, person, campus, NDC, drug, quantity, days supply, DAW and reversal reference against the claims export and eligibility file: all match and no claim is missing
- Rejects: 0752 and 1118 (69), 1054 (67), 0394 and 1078 (70) are correct and carried at zero as in March
- Reversals: 0335, 1005 and the March claim 2603-0836 are credited in full at original amounts, with fee and accumulators backed out
- Accumulators: every member's opening, April and closing deductible and out-of-pocket figures match my calculation, and no member is missing
- Deduction list: every employee's net, the \$100 threshold, the even split, the odd cent (H20162 78.12/78.11), campus subtotals and grand totals are correct; H20114 is correctly left off; H10412 is under the separated heading at 43.67
- Privacy: the deduction list has no drug names, prescription numbers, dependent detail, or hidden sheets, rows or columns
- Invoice: campus counts and amounts, 86 net claims, 193.50 admin fee and 43,449.39 total recomputed and correct; number G4471-2604, date 05/14/2026 and due date 06/03/2026 are correct; layout matches March
- Register, deduction list and invoice tie at member pay 2,749.53; the Fargo 43.67 difference is correctly explained in the message
- Sheet names, columns, headings and number formats match the March files; the invoice and deduction list page images are clean

Inspector 2:

- Re-adjudicated all 97 April claims from the claims export, price file, eligibility file and Exhibit B: every register amount (ingredient, fee, allowed, other payer, deductible, copay, DAW 2 difference, out-of-pocket adjustment, member, plan, admin fee) matched, 0 differences
- Compared register claim number, transaction, dates, Rx, fill, employee, person, campus, NDC, drug, quantity, days supply, DAW, tier, status, reject code, U&C and reversal reference with the inputs: 0 differences
- Rejects: 69 for 2604-0752 and 2604-1118, 67 for 2604-1054, 70 for 2604-0394 and 2604-1078, all correct and at zero
- Reversals: March claim 2603-0836 credited at its original amounts; April claims 2604-0325 and 2604-0328 backed out in full; all correct
- Special cases checked: DAW 2 capped at the allowed amount, secondary coverage, insulin at two copays for 50 days, deductible then copay, specialty 200.00 maximum, 1,500.00 out-of-pocket cap for H10355 and H20114; all correct
- Accumulators: all 48 member rows match my opening, April and closing figures; no member is missing
- Deduction list: net per employee, the 100.00 split rule, odd cent on May 22, zero-net employee left off, H10412 under the separated heading, campus subtotals and grand total all match; no drug, Rx or dependent detail
- Invoice: campus counts, amounts, fees, total 43,449.39, number G4471-2604, date 05/14/2026 and due date 06/03/2026 are right, and the layout matches March
- Register, deduction list and invoice agree to the cent: member pay 2,749.53, plan share 40,506.36, admin fee 193.50
- Message: figures, the Fargo 43.67 explanation and the reject table are correct; re-running March with the same rules reproduced every March claim and balance, as it claims
- Sheets, columns, number formats, freeze panes and print setup match the March files; page images of the deduction list and invoice are readable with nothing overlapping

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Register: 97 lines in the April export post as 89 paid, 3 reversals and 5 rejects. Net: allowed \$44,155.46, other payer \$899.57, member pay \$2,749.53, plan pay \$40,506.36.
   - The work **agrees**
2. Rejects at zero: 2604-0394 (Wegovy) and 2604-1078 (sildenafil), code 70, tier NC; 2604-0752 and 2604-1118 (H10412, coverage ended 04/10), code 69; 2604-1054 (H30188, coverage starts 05/01), code 67.
   - The work **agrees**
3. Invoice G4471-2604, dated 05/14/2026, due 06/03/2026: plan share \$40,506.36 + admin fee \$193.50 (89 paid less 3 reversals = 86 x \$2.25) + member pay \$2,749.53 = \$43,449.39.
   - The work **agrees**
4. Campus totals due: Fargo \$25,228.98, West Fargo \$11,705.12, Casselton \$3,053.73, Valley City \$3,461.56. Member pay by campus: \$930.59, \$660.30, \$582.58, \$576.06.
   - The work **agrees**
5. Payroll list: 34 employees net to \$2,749.53. May 22 \$1,872.09, June 5 \$833.77, separated H10412 \$43.67. Eight are split: H10307 210.00, H10551 350.00, H20162 156.23 (78.12/78.11), H20258 230.00, H30127 230.00, H30155 199.78, H40106 110.00, H40187 181.54. H20114 and H30188 net to zero and are left off.
   - The work **agrees**
6. Out-of-pocket maximum: H10355-01 starts April at \$1,490.00, so claim 2604-0293 (Xarelto) costs \$10.00 and the member's later claims \$0.00. H20114-01 reached \$1,500.00 in March and pays \$0.00 all month.
   - The work **agrees**
7. Deductible and DAW claims: H30127 Ozempic 2604-0172 is \$150.00 + \$35.00 = \$185.00; H10551 Enbrel 2604-0465 is \$150.00 + \$200.00 = \$350.00; H30155-02 Libre 2604-0727 is the full allowed \$164.78. DAW 2 brands are capped at the allowed amount: 2604-0194 \$62.85, 2604-0551 \$144.27, 2604-0900 \$181.54.
   - The work **agrees**
8. Reversals: March claim 2603-0836 (Nurtec, H10483) is credited in April at its original \$1,019.83 allowed, \$60.00 member and \$959.83 plan; 2604-0325 and 2604-0328 net to zero. Closing accumulators cover 48 members: deductible \$3,250.84, out-of-pocket \$11,150.09.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
