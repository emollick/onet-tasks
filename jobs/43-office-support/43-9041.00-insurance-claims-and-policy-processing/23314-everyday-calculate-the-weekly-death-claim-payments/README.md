# Calculate the weekly death claim payments

[All jobs](../../../README.md) › [Office support](../../README.md) › [Insurance Claims and Policy Processing Clerks](../README.md) › everyday assignment for O\*NET task 23314

> **O\*NET task:** Calculate amount of claim.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Calculate what a fraternal life insurer owes on 12 approved death-claim certificates, completing a worksheet for each and one payment register for the run. |
|:---|:---|
| Employer (invented) | Gate City Railwaymen's Benefit Association, Atlanta, GA |
| To hand over | Excel workbook with 12 death proceeds worksheets and a payment register |
| Time a person needs from scratch | **6 hours** (three estimates: 5.5, 6, 6) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 3 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Life Claims, Weekly Run** (chat thread, Tuesday, August 18, 2026)
>
> **Glenda Berry, Manager, Life Claims** (9:06 AM)  
> Good morning, Rosa. Run D26-34 is ready for computation: 11 approved death claims on 12 certificates. Please calculate the amount payable on each, using a payment date of Friday, August 21, 2026.
>
> **Glenda Berry** (9:08 AM)  
> I would ask for one Excel workbook, built on the attached forms:
> - a completed CL-14 for each certificate, on its own tab named with the certificate number
> - one completed CL-15 payment register for the whole run
>
> Please show the working in the basis column of every CL-14, so that Minh can check each figure without rebuilding it. Section 7 of the Claims Manual governs. Kindly name the file Run_D26-34_Death_Proceeds.xlsx.
>
> **Minh Roberts, Senior Claims Examiner** (9:15 AM)  
> Good morning. My approval sheets are attached. Coverage, beneficiaries and shares are settled on all 12 certificates, so only the computation remains. The certificate inquiry and loan ledger were both run this morning. I have also included the WL98 rate page, which you will need for the Colquitt claim.
>
> **Olga Stewart, Treasury** (9:22 AM)  
> Good morning, all. I shall release payments from the CL-15, one per line. I would be grateful to have the workbook by noon on Thursday, August 20.
>
> **Glenda Berry** (9:24 AM)  
> Thank you, Olga. Rosa, please send the workbook to Minh and Olga together, with a copy to me at gberry@gatecityrailwaymen.org.
>
> *Attachments:*  
> Approval_Sheets_Run_D26-34.pdf  
> Certificate_Inquiry_20260818.txt  
> Loan_Ledger_20260818.csv  
> Claims_Manual_Section_7.pdf  
> Rate_Page_WL98_Female.pdf  
> Forms_CL-14_CL-15.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Approval\_Sheets\_Run\_D26-34.pdf](inputs/Approval_Sheets_Run_D26-34.pdf) · PDF, 9 KB
- [Certificate\_Inquiry\_20260818.txt](inputs/Certificate_Inquiry_20260818.txt) · text, 13 KB
- [Claims\_Manual\_Section\_7.pdf](inputs/Claims_Manual_Section_7.pdf) · PDF, 9 KB
- [Forms\_CL-14\_CL-15.xlsx](inputs/Forms_CL-14_CL-15.xlsx) · Excel workbook, 8 KB
- [Loan\_Ledger\_20260818.csv](inputs/Loan_Ledger_20260818.csv) · CSV table, 2 KB
- [Rate\_Page\_WL98\_Female.pdf](inputs/Rate_Page_WL98_Female.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Run\_D26-34\_Death\_Proceeds.xlsx](output/Run_D26-34_Death_Proceeds.xlsx) · Excel workbook, 41 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> **To:** Minh Roberts, Olga Stewart  
> **Copy:** Glenda Berry  
> **Subject:** Run D26-34 death proceeds, payment date August 21, 2026
>
> Good morning. The workbook for Run D26-34 is ready for Minh's check and Olga's release. The CL-15 register is the first tab, followed by the 12 CL-14s, each named by certificate number.
>
> | | Amount |
> |---|---|
> | Proceeds | \$504,781.28 |
> | Interest | \$1,940.11 |
> | **Total, 20 payments** | **\$506,721.39** |
>
> The register total agrees with the sum of line 16 on the CL-14s; the difference is 0.00.
>
> **Minh: these are the claims where the amount is not simply face plus the usual items**
> - **Prather (90-098417), \$17,814.05:**
>   - Payment falls 50 days after proof was complete, so 20 days of additional interest at 10% are due (\$95.23).
>   - The 2025 settlement rate, 3.00%, applies for the whole period.
>   - I disregarded the 03/08/2026 loan interest charge of \$225.45 because it is after the date of death. Policy Accounting will need to reverse it.
> - **Greenlee (25-302284), \$1,828.84:** This was a natural death in certificate year 2. The base amount is premiums paid plus 10% (\$1,821.38), not the \$15,000 face.
> - **Colquitt (02-168845), \$26,850.34:** The true issue age is 46, not 43. The base amount adjusts from \$30,000.00 to \$26,600.40.
> - **Nichols (15-251730), \$50,169.18:** Only the spouse rider is payable. The base certificate and its loan are untouched. Policy Service should adjust the rider premium on the next billing.
> - **Bennett (08-203911), \$183,316.80:** This includes \$75,000 accidental death benefit and \$32,000 decreasing term, after 17 annual reductions.
> - **Tillery (11-224067), \$37,981.60:** One month's unpaid premium (\$78.60) is deducted because death fell in the grace period.
>
> **Olga: for release**
> - **Two payments to one payee:** Delia Moreno has two lines, 18 and 19, one for each certificate.
> - **Funeral assignment:** Tate & Murrow Funeral Home (line 4) is paid its stated \$9,847.50 with no interest. All the interest on the Ivey claim goes to the two daughters.
> - **Payment date:** The interest is computed to August 21 only. If the date moves, please return the workbook so lines 14 and 15 and the register can be recomputed.
>
> The "Prepared by", "Examiner check" and "Released by" spaces are blank for signature.
>
> The file is `output/Run_D26-34_Death_Proceeds.xlsx`.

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

- **Nothing**. All 12 certificates are worked out under the manual's rules, with day counts, rates, loans and shares correct. Each figure shows its working, and the payment list agrees to the cent. Only the usual sign-offs remain.
- **Nothing** (counts). Recalculating all twelve certificates gave the same amounts, to the cent. The payment list matches the approved people and shares, its total agrees with the worksheets, and the working is shown. Only the usual sign-offs remain.
- **Nothing**. I recalculated all 12 certificates from the source records and every amount matched, including the \$506,721.39 total. Each payee has a payment line, the working is shown, and the association's own forms were used.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: All 12 death claim worksheets follow the manual, show their working clearly and come to the right amounts. The payment register lists all 20 payments and matches the worksheets at \$506,721.39. No mistakes were found, and it can go forward for checking and payment.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | All 12 certificates are computed correctly under the manual, with dates, day counts, rates and reasons shown on every line for the examiner to check. | All 12 certificates are computed correctly under the manual, with dates, day counts and rates written out so the examiner can check each line. | All 12 certificates are computed correctly, with dates, day counts, rates and manual references shown so the examiner can check each figure. |
| What holds it back | The "Prepared by / date" line is blank on every form, and no short note points Minh to the unusual claims. | The "Prepared by / date" lines are left blank on every form, and nothing tells the preparer to sign them. | The "Prepared by / date" line is blank on every form, and no short note points Minh to the unusual claims. |
| Why this grade | Every payment agrees with the manual and source records, including the tricky loan, misstated-age, grace-period and late-payment cases. The register ties to the worksheets to the cent. Most experienced clerks would slip on at least one. | Every payment is right, including the tricky cases such as late-payment interest, misstated age, graded benefit and a spouse rider. The register ties to the cent and Treasury could pay from it. Most clerks would slip somewhere. | Every payment is right, including the tricky ones: late-payment interest, wrong age, loan changes and a spouse rider. The register balances to the cent. Most experienced clerks would slip on at least one of these. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 12 worksheets follow the manual, the amounts, day counts and shares check out, and the payment list agrees with them. The cover note leaves two claims off a summary list, but their worksheets explain them, so no payment changes.
- **Nothing** (counts). Every payment follows the manual and matches the records, the working is shown line by line, and the register balances. The message leaves two reduced-amount claims off a list, but their worksheets explain them clearly.
- **Nothing**. All 12 worksheets follow the manual, the payments are right, and the register matches them to the cent. The cover note leaves two claims off its special-cases list, but their worksheets explain both, so no payment changes.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The cover message lists the claims not paid on plain face amount but omits two: Haskins (36,850 paid, face 40,000) and Moreno's second certificate (8,740 paid, face 15,000). The worksheets pay and explain both correctly. *(missing)*

The verdict: All 12 worksheets and the 20-line payment register are correct to the cent, with clear working, and total \$506,721.39. The only slip is in the cover message, whose list of claims not paid at face amount leaves out two certificates.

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
| What it does best | Every one of the 12 certificates is computed correctly under the manual, with dates, rates and day counts written out so the examiner can check quickly. | Every one of the 12 certificates is computed correctly under the manual, with dates, day counts and rates written out beside each figure. | All 12 certificates are computed correctly under the manual, with the dates, rates and arithmetic written beside every figure for the examiner. |
| What holds it back | The cover message's list of claims not paid at plain face omits Haskins and the second Moreno certificate, though their worksheets explain both. | The cover message's list of claims not paid at plain face amount leaves out Haskins and Moreno's second certificate. | The cover message's list of unusual base amounts leaves out Haskins and Moreno's second certificate, though both worksheets explain them. |
| Why this grade | All 20 payments are right to the cent despite many traps, such as late interest, a wrong age and a rider-only death. Most experienced clerks would slip on at least one. The register ties out and is ready for release. | All 20 payments are right and the register ties to the worksheets. The many traps, such as wrong age, late payment and loan changes, were handled correctly. Most experienced clerks would slip on at least one. | Every payment is right, including the tricky ones involving late payment, wrong age, a spouse rider and loans. The register balances, and the checker can follow each figure. Most clerks would slip somewhere across twelve such calculations. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed all 12 CL-14s independently with exact fractions from the inquiry, ledger, approval sheets and Section 7: every line from 1 to 16 matches to the cent
- Run totals recomputed: proceeds 504,781.28, interest 1,940.11, total 506,721.39, all matching the register and the message
- Day counts, certificate months, premium refunds and the Tillery grace-period deduction (78.60): all correct
- Loan principal and stretch-by-stretch loan interest for Prather, Boudreaux, Ivey and Moreno: correct, and the post-death Prather charge is rightly disregarded
- Special cases: Prather 2025 rate and 20 days at 10%, Greenlee graded benefit, Colquitt age 46 at rate 20.12, Bennett decreasing term after 17 reductions, Haskins extended term, Moreno reduced paid-up and waiver, Nichols rider only: all correct
- Payee names, relationships, shares, odd-cent handling and the Ivey funeral assignment without interest: agree with the approval sheets and 7.8
- Register: 20 lines, each linked to the right CL-14 payee row; the cross-foot formula covers all 12 tabs and the difference is 0.00
- Compared the workbook with the blank forms: all form labels and built-in formulas kept, tabs named by certificate number, file name as asked
- Viewed the page images of the register and five of the CL-14s: legible, with no cut-off text
- Checked the message's statements against the files: figures and line references are right, but the list of claims not paid at face is incomplete

Inspector 2:

- Recomputed all 12 CL-14s in separate code from the approval sheets, inquiry, ledger and Section 7: every line 1 to 16 agrees to the cent.
- Recomputed each payee's proceeds and interest split, including the odd-cent rule and the Ivey funeral assignment: all 20 payments agree.
- Register totals 504,781.28 proceeds + 1,940.11 interest = 506,721.39, equal to the sum of line 16 on the CL-14s; difference 0.00.
- Colquitt: true issue age is 46 and the WL98 female NT rates are 17.84 and 20.12, giving 26,600.40; correct.
- Prather: 2025 rate of 3.00%, 237 days, 20 extra days at 10%, and the post-death 03/08/2026 loan charge disregarded; correct.
- Loan interest by stretch for Boudreaux (21 + 18 days) and Ivey (215 + 89 + 18 days) is correct against the ledger.
- Bennett decreasing term (17 reductions, 32,000), Greenlee graded benefit (1,821.38), Tillery grace-period premium (78.60) and Nichols rider only (50,000) are all correct.
- Names, claim and certificate numbers, dates, statuses, payees and shares match the inputs.
- Form labels and formulas are kept from the CL-14 and CL-15 forms. Tabs are named by certificate number, the file name is as asked, and the basis column is filled on every form.
- Viewed the register and three of the CL-14 page images (Prather, Ivey, Colquitt): all text is readable and nothing is cut off.
- Compared message.md with the workbook: the amounts and line numbers are right, but one list is incomplete.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Run total payable is \$506,721.39 on 20 payment lines: net proceeds \$504,781.28 plus interest \$1,940.11. The CL-15 total equals the sum of line 16 over the 12 CL-14s.
   - The work **agrees**
2. Total payable (line 16) by certificate: 90-098417 Prather \$17,814.05; 94-117302 Boudreaux \$53,665.72; 08-203911 Bennett \$183,316.80; 05-187340 Ivey \$22,809.23; R-41876 Vandenberg \$9,800.04; 97-131560 Haskins \$36,938.59; 25-302284 Greenlee \$1,828.84; 02-168845 Colquitt \$26,850.34; 15-251730 Nichols \$50,169.18; 11-224067 Tillery \$37,981.60; 99-146218 Moreno \$56,783.65; 84-072955 Moreno \$8,763.35.
   - The work **agrees**
3. Bennett: net proceeds \$182,650.00 = face 75,000 + accidental death 75,000 + decreasing term 32,000 (17 full years of 25 elapsed on 100,000) + dividend 228.80 (262 days) + 3 months' premium refund 421.20. Settlement interest is 666.80 (41 days at 3.25%).
   - The work **agrees**
4. Colquitt: base amount adjusted for age is \$26,600.40 = 30,000 x 17.84 / 20.12. Stated issue age is 43 and true issue age is 46, both age nearest birthday. Dividend 147.47 and one month's premium refund 49.98 bring net proceeds to \$26,797.85.
   - The work **agrees**
5. Prather: net proceeds \$17,380.26 use the loan as it stood at death on 12/27/2025 (principal 2,818.13, interest 181.60 for 294 days), ignoring the 03/08/2026 interest entry, and a 6-month premium refund of 229.20. Interest is 338.56 (237 days at the 2025 rate of 3.00%) plus 95.23 (20 days beyond the 30th at 10%).
   - The work **agrees**
6. Ivey: loan principal 2,309.86 and interest 146.11, computed on three balances (215, 89 and 18 days) because of the two automatic premium loans. Net proceeds are \$22,720.22. The funeral home is paid \$9,847.50; the daughters receive \$6,480.87 and \$6,480.86 including interest.
   - The work **agrees**
7. Greenlee: graded benefit is total premiums 1,655.80 x 110% = \$1,821.38, not the \$15,000 face, because death was natural and in certificate year 2. Nichols: only the \$50,000 spouse rider plus 169.18 interest is payable, with no base certificate values or loan.
   - The work **agrees**
8. Tillery: one month of the unpaid quarterly premium, \$78.60, is deducted for death in the grace period, leaving net proceeds of \$37,927.57. Moreno 99-146218: no refund of waived premium; loan 8,558.15 plus interest 316.53 leaves net proceeds of \$56,632.37.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
