# Run the December common stock dividend

[All jobs](../../../README.md) › [Office support](../../README.md) › [Brokerage Clerks](../README.md) › everyday assignment for O\*NET task 8151

> **O\*NET task:** Compute total holdings, dividends, interest, transfer taxes, brokerage fees, or commissions and allocate appropriate payments to customers.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out each registered shareholder's December 2026 dividend, tax withheld, reinvested shares and cash payment, then prepare the register, funding recap and bank payment file. |
|:---|:---|
| Employer (invented) | Kern Sierra Water Service Company, Bakersfield, CA |
| To hand over | Excel dividend register workbook and CSV payment file |
| Time a person needs from scratch | **7 hours** (three estimates: 6.5, 7, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Nadia Daniels, Manager, Shareholder Services <ndaniels@kernsierrawater.com>  
> **To:** Bobby Crawford  
> **Date:** Friday, December 11, 2026, 9:12 AM  
> **Subject:** FW: Dividend No. 271, payable 12/15
>
> Bobby,
>
> Larry's request is below. Run the common dividend from start to finish under SS-12. I need two files by 10:00 AM Monday:
>
> 1. The register workbook (.xlsx), with the Register, Late items and DD-4 tabs set out as in SS-12 section 7. Keep the formulas live. Internal Audit traces them.
> 2. The payment file (.csv), in the section 8 layout.
>
> Some transfers in good order by the record date were posted after the extract was cut. Noah's journal has them. Move those back and leave the rest alone.
>
> Shares tie to Shirley's certificate exactly, not approximately. Every dollar of gross is accounted for on the DD-4. Any difference is shown on its own line with its cause in the Notes column. Do not plug anything.
>
> Use the form as it stands. Do not renumber or drop lines. I sign it and it goes straight to Larry, so no cover memo.
>
> Nadia
>
> ---------- Forwarded message ----------  
> **From:** Larry Lawson, Treasurer <llawson@kernsierrawater.com>  
> **To:** Nadia Daniels  
> **Cc:** Joan Ray  
> **Date:** Friday, December 11, 2026, 8:37 AM  
> **Subject:** Dividend No. 271, payable 12/15
>
> Nadia,
>
> I need the funding recap and the payment file for the December 15 common dividend on Monday morning. Joan releases the ACH and check file to the bank at noon and sets up the Cede & Co. wire for Tuesday.
>
> The plan agent finished buying yesterday. Its confirmation is attached. The next dividend check number is 418201.
>
> I will fund the exact figures on the DD-4, so they need to be final when I get them.
>
> Larry
>
> **Attachments:**  
> KSWS_Holder_Extract_20261130.xlsx  
> Transfer_Journal_1123-120426.pdf  
> Secretary_Certificate_Q4_Dividend.pdf  
> Plan_Agent_Confirm_Dec2026.pdf  
> SS-12_Dividend_Run_Procedure.docx  
> Form_DD-4_Funding_Recap_blank.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Form\_DD-4\_Funding\_Recap\_blank.xlsx](inputs/Form_DD-4_Funding_Recap_blank.xlsx) · Excel workbook, 7 KB
- [KSWS\_Holder\_Extract\_20261130.xlsx](inputs/KSWS_Holder_Extract_20261130.xlsx) · Excel workbook, 93 KB
- [Plan\_Agent\_Confirm\_Dec2026.pdf](inputs/Plan_Agent_Confirm_Dec2026.pdf) · PDF, 3 KB
- [SS-12\_Dividend\_Run\_Procedure.docx](inputs/SS-12_Dividend_Run_Procedure.docx) · Word document, 38 KB
- [Secretary\_Certificate\_Q4\_Dividend.pdf](inputs/Secretary_Certificate_Q4_Dividend.pdf) · PDF, 3 KB
- [Transfer\_Journal\_1123-120426.pdf](inputs/Transfer_Journal_1123-120426.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [KSWDIV\_20261215.csv](output/KSWDIV_20261215.csv) · CSV table, 24 KB
- [KSWS\_Dividend\_271\_Register.xlsx](output/KSWS_Dividend_271_Register.xlsx) · Excel workbook, 294 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Nadia,
>
> The register workbook and payment file for Dividend No. 271 are ready. Shares tie to Shirley's certificate exactly, at 31,486,207.0000. Every dollar of the \$9,052,284.70 gross is accounted for on the DD-4.
>
> **Amounts for Larry and Joan**
>
> | Item | Amount |
> |---|---|
> | Cede & Co. wire (31,059,107 shares) | \$8,929,493.26 |
> | ACH, 217 credits | \$35,231.82 |
> | Checks, 162 (nos. 418201 to 418362) | \$24,427.68 |
> | Unpaid dividends account (held items plus \$0.76 for the plan nominee) | \$1,841.92 |
> | Tax deposits | \$1,757.94 |
> | Plan agent | \$59,056.20 |
> | Plan service fees | \$724.67 |
> | **Total to be funded** | **\$9,052,533.49** |
>
> **Differences on the DD-4, each with its cause in Notes**
> - **Line 8, \$0.19:** 621 accounts are each rounded to the cent, while line 6 rounds once.
> - **Line 28, 5.9830 shares:** the agent bought 1,420 shares and 1,414.0170 were credited. The excess goes to the plan nominee.
> - **Line 39, \$248.79:** this is the company's advance for those nominee shares. Larry funds it on top of the gross.
>
> **Late items**
> - I moved back seven items, 26-2882 through 26-2888. They raise the Cede wire by a net 125 shares over the extract.
> - Six items, 26-2889 through 26-2894, stay with the old holder. One of them, 26-2891, was received 11/27, but its medallion guarantee did not arrive until 12/02, so it was not in good order by the record date.
>
> **Before you sign**
> - The "Prepared by" and "Reviewed by" lines on the DD-4 are blank.
> - I added three supporting tabs behind the required three: Positions, Account master and Inputs. The formulas draw on them, so Internal Audit can trace every figure to its source. Please leave them in the workbook.
> - PLAN balances on the register are as of the record date. Martin Bidart's 300-share plan withdrawal (26-2892) is not reflected in his balance.
>
> Files are in output/:
> - KSWS_Dividend_271_Register.xlsx
> - KSWDIV_20261215.csv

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

- **Nothing**. I recalculated all 621 accounts and every one matched. Shares tie exactly to the certificate, every dollar is accounted for, and the payment file agrees with the register. The form is unchanged and ready to sign.
- **Nothing** (counts). I recalculated every shareholder's dividend, tax, reinvestment and payment, and all matched. Shares agree exactly with the certificate, the right seven late transfers were moved back, formulas are live, and the bank file agrees with the funding form.
- **Nothing**. I recalculated all 621 accounts from the source records and every figure matched. Shares tie exactly to the certificate, the right late transfers were moved, the payment file agrees with the form, and differences are explained.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The dividend run is correct and ready to sign: shares match the certificate exactly, every account, check number and payment recalculates, and the funding form explains each difference. Formulas are live, and the bank file matches the register. No mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | better | better |
| What it does best | Every account, check number and funding line recomputes exactly, with live formulas tracing back to the extracts and keyed source figures. | Every account, check number and funding total recomputes to the cent, shares tie exactly to the certificate, and all formulas are live for audit. | Every account, check number and payment recomputes exactly, and the live formulas trace from the source extracts through to the funding form. |
| What holds it back | The register's long repeated lookup formulas are slow for an auditor to read, and the prepared-by line is left blank. | The prepared-by line is blank and three extra supporting tabs sit behind the required ones, both trivial in use. | Long lookup formulas and two source-data tabs beyond the three requested make the workbook a little heavy to trace. |
| Why this grade | I recalculated all 621 accounts and the payment file independently and found no differences. The right seven late transfers were moved back, shares tie exactly, and each difference is explained. It can be signed and funded as it stands. | I recalculated all 621 accounts and 379 payments independently and found no differences. The right seven late transfers were moved, each difference is explained, and the manager could sign and send it without changes. | I recalculated all 621 accounts and 379 payments independently and found no differences. The right seven late transfers were moved, shares tie exactly, and each difference is explained. Most clerks would slip somewhere in a run this detailed. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated all 621 accounts from the source files: every amount, hold and check number matched. Shares tie to the certificate, the payment file agrees with the form, and each difference is explained. It only needs signing.
- **Nothing** (counts). I recalculated all 621 accounts from the source files and every payment, tax, share and check number matched. The shares agree with the certificate, the funding form balances, and the payment file is in the required layout.
- **Nothing**. I recalculated every account from the source files: shares, tax, reinvestment, cash and check numbers all agree. The payment file matches line for line, the form balances, and each difference is explained. It is ready to sign.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The register, funding form and payment file are correct and ready to use. Shares match the certificate exactly, every dollar is accounted for, the right late transfers were moved back, and the formulas are live. No mistakes were found.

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
| What it does best | Every share, dollar and check number recomputes exactly from the source files, with live formulas an auditor can trace. | Every share, dollar, withholding amount, check number and payment line recomputes exactly, with live formulas an auditor can trace back to the source. | Every account, total, check number and payment line matched my independent recalculation, and live formulas trace back to the source records. |
| What holds it back | Three extra supporting tabs and long lookup formulas make the workbook heavier than the three-tab layout the procedure describes. | Three extra supporting tabs and dense lookup formulas make the workbook longer than the three-tab layout the procedure describes. | Three extra supporting tabs and long lookup formulas make the workbook heavier than the three-tab layout the procedure describes. |
| Why this grade | An independent recalculation matched every total and all 379 payments. The right late transfers were moved, each difference is explained on the form, and the manager can sign and release it without rework. | I recalculated all 621 accounts and the whole payment file, and everything matched. The right late transfers were moved back, every difference is explained, and the form is intact. Most professionals would slip somewhere in a run this detailed. | Shares match the certificate exactly, the right seven late transfers were moved back, and all money is accounted for with causes explained. Most clerks would slip somewhere across 621 accounts; this can be signed and funded. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole run independently from the extract, journal, certificate, agent confirmation and SS-12. All 621 accounts matched on every column: shares by position, gross, rate, withholding, net, reinvested, fee, invested, credited and cash. The one exception was the nominee's PLAN balance after credit, where my script left out the 5.9830 excess; the register's 8.6332 is right.
- Shares: 31,486,207.0000 per the register equals the certificate. The extract and late-item net (0) also agree.
- Late items: 26-2882 to 26-2888 are the only items in good order by 11/30 and posted later. Accounts, position types, certificates and shares match the journal. 26-2889 to 26-2894 are correctly left with the old holder, including 26-2891 (medallion guarantee 12/02).
- Gross is 9,052,284.70 against certified x rate of 9,052,284.51; the 0.19 rounding difference is confirmed.
- Withholding: BWH 888.40 (26 accounts) and NRA 869.54 (30 accounts), with treaty and non-treaty rates correct.
- Plan: price 41.5889, fees 724.67, invested 58,807.41, credited 1,414.0170, excess 5.9830, nominee balance after 8.6332. All confirmed.
- DD-4: every line recomputed and agreed, including held L 916.18, E 558.69, X 366.29, total to fund 9,052,533.49 and advance 248.79. All form labels and line numbers are unchanged from the blank.
- Check numbers 418201 to 418362 run in account order, with none given to held or zero items.
- Payment CSV: 379 detail rows match my expected file exactly (217 ACH, 162 checks). Header, trailer, leading zeros and payee format follow section 8.
- Workbook formulas are live and consistent down each column. A full recalculation in LibreOffice changed no values. The Positions and Account master tabs are identical to the extract.
- Viewed the page images for the first Register page, the DD-4 and the first Positions pages: legible, with the difference causes shown in Notes.
- Figures and statements in message.md agree with the files and the inputs.

Inspector 2:

- Rebuilt the whole run from the holder extract, journal, certificate and agent confirmation in separate exact-decimal code: 621 accounts, 31,486,207.0000 shares, gross \$9,052,284.70. All agree with the submission.
- Compared the Register's 621 rows with my rebuild, every column except paid/held, which I tallied by method and status: no errors. The one difference is the plan nominee balance of 8.6332, which correctly includes the 5.9830 excess shares.
- Late items: 26-2882 to 26-2888 are moved back and 26-2889 to 26-2894 are left with the old holder. Accounts, position types, certificates, dates and shares match the journal. 26-2891 is correctly excluded (good order 12/02).
- Withholding: W9 foreign addresses, treaty Y and N, and backup rates are all applied per SS-12. Backup is \$888.40 on 26 accounts and nonresident is \$869.54 on 30.
- Plan: price 41.5889, fees \$724.67 on 316 accounts, \$58,807.41 invested, 1,414.0170 shares credited, 5.9830 over, advance \$248.79. All agree.
- DD-4: all 39 lines recomputed and agree, including the \$0.19 rounding difference and the \$9,052,533.49 to be funded. Form labels and line numbers are unchanged from the blank.
- Payment file: all 379 detail rows match my rebuild on account, method, check number, payee and amount. The trailer reads 217 / 35,231.82 / 162 / 24,427.68 with an empty sixth field. Checks run 418201 to 418362.
- Formulas: live and consistent down every Register column. A full recalculation in LibreOffice gave no differences from the saved values and no error cells.
- The Positions and Account master tabs match the supplied extract row for row. The Inputs tab matches the certificate, SS-12 and the agent confirmation.
- Viewed the page images for the first Register page, Late items, DD-4 and Positions: readable, with no overlaps that hide figures.
- Message figures and statements checked against the files: all are supported.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Late items: exactly seven journal lines, 26-2882 to 26-2888, were in good order by 11/30/2026 but posted later, so they move back to the record date (200, 450, 200, 250, 250, 537 and 325 shares). 26-2871 to 26-2881 are already in the extract; 26-2889 to 26-2894 (including 26-2891, received 11/27 but in good order 12/02) are left alone. Net effect is zero shares.
   - The work **agrees**
2. Record date shares are 31,486,207.0000, equal to the Secretary's certificate, in 621 register rows (CERT 94,679; BOOK 31,199,444; PLAN 190,810; UNEX 1,274). Account 3000017031 drops out, 3000031228 and 3000031265 come in; 3000031286 and 3000031295 get nothing.
   - The work **agrees**
3. Gross dividend at \$0.2875, rounded per account, is \$9,052,284.70, against \$9,052,284.51 for certified shares x rate: a \$0.19 rounding difference.
   - The work **agrees**
4. Withholding is \$1,757.94: backup at 24% \$888.40 on 26 accounts, and nonresident at 10/15/25/30% \$869.54 on 30 accounts.
   - The work **agrees**
5. Plan price is \$41.5889 (\$58,999.40 plus \$56.80 commission = \$59,056.20, over 1,420 shares). 316 participants reinvest \$59,532.08; less service fees of \$724.67, \$58,807.41 is invested for 1,414.0170 shares. The 5.9830 excess takes the plan nominee balance from 2.6502 to 8.6332.
   - The work **agrees**
6. Cash: Cede & Co. wire \$8,929,493.26; ACH 217 items \$35,231.82; checks 162 items \$24,427.68, numbered 418201 to 418362; plan nominee journal entry \$0.76; held L \$916.18 (9 accounts with cash), E \$558.69 (7), X \$366.29 (12). With withholding, fees and amount invested these total the gross, so DD-4 line 21 is zero.
   - The work **agrees**
7. Funding total is \$9,052,533.49: DTC wire \$8,929,493.26, disbursing \$59,659.50, unpaid dividends \$1,841.92, tax deposit \$1,757.94, plan agent \$59,056.20, plan administration \$724.67. Less the gross, the company advance is \$248.79.
   - The work **agrees**
8. Payment file KSWDIV\_20261215.csv has 379 payment rows plus a header and the trailer TRL,217,35231.82,162,24427.68, with an empty sixth field.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
