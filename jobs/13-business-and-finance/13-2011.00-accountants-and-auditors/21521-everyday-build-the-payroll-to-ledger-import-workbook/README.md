# Build the payroll-to-ledger import workbook

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Accountants and Auditors](../README.md) › everyday assignment for O\*NET task 21521

> **O\*NET task:** Develop, implement, modify, and document recordkeeping and accounting systems, making use of current computer technology.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a reusable Excel workbook that turns a new payroll provider's export into a ledger entry, plus the first import file and a written procedure. |
|:---|:---|
| Employer (invented) | Tenney Linen & Uniform Supply, Inc., Madison, WI |
| To hand over | Excel workbook, journal import file (.csv) and written procedure (Word) |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Monday, October 5, 2026
>
> Hi Noah,
>
> You're getting payroll-to-GL from me, sorry and thank you! I start over in plant operations tomorrow, and this one is only half out of my head.
>
> Short version: we moved from Regent Street Payroll to Stratwell, and 10/2 was the first Stratwell check date. I used to key the payroll entry by hand off Regent's reports. Maxine wants that gone. Stratwell gives us a detail export, LedgerLine takes an import file, and we need the piece in the middle.
>
> What I'd love you to build:
>
> 1. **An Excel workbook** that turns the export into the payroll entry. Paste in the new export each payday, and out comes the entry plus the rows for the LedgerLine import. Keep the mapping of codes and cost centers on its own tab where people can see it and change it. It should cover every code in the Stratwell setup, not only the ones that got used this time. It also needs to check itself against Stratwell's summary and complain loudly if something turns up that isn't mapped. No macros, IT blocks them. Load it with 10/2.
> 2. **The import file for 10/2** (.csv), ready to go. That payroll isn't booked yet, and Maxine Lawrence (controller) will release it once she's looked it over.
> 3. **A written procedure** (Word, two pages or so) for Barbara Hansen. She runs payroll and will be doing this every other Friday, starting with 10/16. She's sharp and fine in Excel but not an accountant. Include what to do when there's a new code or it won't tie.
>
> My notes have everything Maxine and I settled, so go with those. The 9/18 entry is in the folder so you can see which accounts we've used, but that was the old way. My notes say what changes.
>
> Oh, and the export leaves names off on purpose, so it can live on the accounting share.
>
> Maxine would like it all by Friday the 9th. I think everything you need is in the folder.
>
> Thanks a million,  
> Kai

Files that came with it ([all of them as text](inputs-as-text.md)):

- [LedgerLine\_Chart\_of\_Accounts.xlsx](inputs/LedgerLine_Chart_of_Accounts.xlsx) · Excel workbook, 10 KB
- [LedgerLine\_Journal\_Import\_Layout.pdf](inputs/LedgerLine_Journal_Import_Layout.pdf) · PDF, 3 KB
- [Payroll\_to\_GL\_Notes\_Kai.docx](inputs/Payroll_to_GL_Notes_Kai.docx) · Word document, 37 KB
- [Posted\_JE\_PR091826.xlsx](inputs/Posted_JE_PR091826.xlsx) · Excel workbook, 8 KB
- [Stratwell\_Code\_Setup.xlsx](inputs/Stratwell_Code_Setup.xlsx) · Excel workbook, 8 KB
- [Stratwell\_PayDetail\_100226.csv](inputs/Stratwell_PayDetail_100226.csv) · CSV table, 190 KB
- [Stratwell\_Payroll\_Summary\_100226.pdf](inputs/Stratwell_Payroll_Summary_100226.pdf) · PDF, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Payroll\_to\_GL\_PR100226.xlsx](output/Payroll_to_GL_PR100226.xlsx) · Excel workbook, 1.2 MB
- [Payroll\_to\_GL\_Procedure.docx](output/Payroll_to_GL_Procedure.docx) · Word document, 40 KB
- [PR100226.csv](output/PR100226.csv) · CSV table, 4 KB

Payroll\_to\_GL\_Procedure.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Payroll_to_GL_Procedure.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Payroll_to_GL_Procedure.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Hi Kai,
>
> The workbook, the 10/2 import file and Barbara's procedure are done. The 10/2 entry ties to the penny to Stratwell's summary: gross, deductions, taxes, net and all three draws. It has 56 lines, with debits and credits of \$337,475.73 each.
>
> I tested the workbook with a new code, a new cost center, a partial paste, last payday's totals and a mock 10/16 payroll. Each bad one turned the banner red and switched off the import rows. I ran it in LibreOffice rather than Excel, and I couldn't test the file in LedgerLine. The first real test is **Validate**, which loads nothing if a line fails.
>
> **For Maxine to confirm (neither affects 10/2):**
> 1. Should a pay advance we issue (ADP) go to 1250? Your notes don't cover it, so I used the account where repayments go.
> 2. Should 401(k) catch-up (4CU) go to 2150? I put it with the other 401(k) money. Both rows are marked orange on the Mapping tab.
>
> **What she'll notice on 10/2 compared with 9/18:**
> - **Route commissions:** 5314 appears for the first time, at \$4,152.54. Regent's entry had nothing there.
> - **Union dues:** \$1,713.69 goes to 2145, because this is the first check of the month.
> - **Accounts no longer used:** nothing goes to 2121–2126 or 2140, per your notes.
>
> **My choices:**
> - **Reimbursements:** mileage, tools and phone follow the person's home department. On 10/2, home and charged are the same for all of them.
> - **Union pension:** if it turns up on someone outside the two route departments, the workbook stops instead of picking an account.
> - **Batch support:** the procedure has Barbara attach PDFs, not the workbook or the export. Those show pay by employee number, and your notes keep employee numbers out of the GL.
>
> Before 10/16, someone should check that Barbara has rights to import and post to batch in LedgerLine.
>
> Good luck tomorrow!
>
> Files are in output/:
> - Payroll_to_GL_PR100226.xlsx
> - PR100226.csv
> - Payroll_to_GL_Procedure.docx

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

- **Nothing**. The 10/2 entry matches my own rebuild to the cent and ties to Stratwell's summary. The workbook blocks unmapped codes, and the procedure is clear. Two unused codes marked for confirmation already point to sensible accounts.
- **Nothing** (counts). The 10/2 import file matches an independent rebuild to the cent and ties to Stratwell's summary. The workbook blocks unmapped codes, and the procedure is clear. Two unused codes marked for confirmation already point to sensible accounts.
- **Nothing**. The 10/2 entry matches my own rebuild to the cent and follows the agreed rules. The workbook blocks bad or unmapped data, and the procedure is clear. Two unused codes marked for confirmation have sensible accounts and change nothing now.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The procedure tells Barbara every account decision is already made. The workbook still marks two codes, pay advances issued and 401(k) catch-up, as needing the controller's confirmation, and nothing prompts her when they appear. The accounts chosen are sensible and neither code was used on 10/2. *(missing)*

The verdict: The 10/2 payroll entry and import file are correct to the cent, and the workbook blocks the import when a code is unmapped. The only flaw is that the procedure calls all account choices settled while two unused codes still await the controller's confirmation.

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
| What it does best | The workbook builds a correct entry, ties it to Stratwell's summary, and shuts off the import rows whenever a code or total fails. | The 10/2 entry is right to the cent, and the workbook blocks the import and names the problem when anything is unmapped. | The entry is right to the cent, and the workbook blocks the import rows and names the problem when a code or cost center is unmapped. |
| What holds it back | Two unused codes still need the controller's confirmation, but only a note on the Mapping tab says so; the procedure implies everything is settled. | Two unused codes still need the controller's confirmation, but only a note on the mapping tab says so; the procedure implies everything is settled. | Two unused codes still need the controller's confirmation, but that sits only in Mapping tab notes while the procedure says all account decisions are made. |
| Why this grade | I rebuilt the 10/2 entry independently and all 56 lines matched. Test changes to the workbook triggered clear stop warnings, and a new pay date rolled through properly. The two-page procedure is practical for a non-accountant. | I rebuilt the entry from the raw export and every line matched. Planted bad codes triggered a red stop and switched off the import. The two-page guide suits a non-accountant. Most professionals would deliver weaker safeguards. | I rebuilt the 10/2 entry from the raw export and every line matched. Planted bad codes turned the workbook red and shut off the import. The two-page procedure is one a non-accountant can follow. Only trivial gaps remain. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I rebuilt the 10/2 entry from the raw export and every line matched, to the penny. The workbook covers every code and blocks bad data, and the procedure is clear. Leftover amounts on an optional troubleshooting tab don't affect the entry.
- **Nothing** (counts). I rebuilt the 10/2 entry from the raw export and all 56 lines matched to the penny. The workbook blocks bad data and the procedure is clear. Leftover amounts on an optional troubleshooting tab cannot affect the entry.
- **Nothing**. I rebuilt the 10/2 entry from the raw export and all 56 lines matched. The workbook covers every code and blocks bad data, and the procedure is clear. The leftover amounts sit on an optional troubleshooting tab and cannot affect the entry.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The optional By Code troubleshooting tab still holds the 10/2 amounts, and nothing tells Barbara to clear them. On 10/16, with no union dues, it would wrongly flag dues as a difference. The payroll entry and import are unaffected. *(missing)*

The verdict: The 10/2 payroll entry and import file are correct to the penny, every pay code is mapped, and the workbook's checks work. The one slip is that an optional troubleshooting tab keeps old amounts and can raise a false flag.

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
| What it does best | The 10/2 entry ties to the penny, and the workbook blocks the import rows whenever anything is unmapped or does not match Stratwell's summary. | The 10/2 entry ties to the penny to every Stratwell total, and the workbook blocks the import whenever something is unmapped or off. | The entry ties to the payroll summary to the penny, and the workbook blocks the import whenever something is unmapped or does not agree. |
| What holds it back | The optional By Code tab keeps the 10/2 amounts with no instruction to clear them, which could briefly confuse Barbara while troubleshooting. | The optional By Code tab keeps the 10/2 amounts with no instruction to clear them, so it could raise a false difference on 10/16. | The optional By Code troubleshooting tab keeps old 10/2 amounts, and nothing tells Barbara to clear them before reusing it. |
| Why this grade | All three pieces are ready to use. The entry is right and follows the settled notes, the workbook refuses bad data, Barbara's two-page guide is practical, and the two open account questions are flagged for Maxine. Only a trivial slip remains. | All three pieces are ready to use, the figures agree exactly, and the settled rules are followed. Two unsettled accounts are flagged for the controller. Most professionals would deliver weaker checks or a thinner procedure. | All three pieces are ready to use and follow the settled notes. The figures agree exactly, errors stop the import, open account questions are flagged, and the two-page procedure suits a non-accountant. The only slip is trivial. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the 10/2 entry independently from the 1,910-row export using Kai's notes: all 56 account/department/amount lines match PR100226.csv and net to 0.00
- Compared export totals by code with the Stratwell PDF: earnings, deductions, taxes, net, employer taxes, contributions, the three ACH draws and live checks all agree
- Checked the CSV against the LedgerLine layout: header, ref, date, 3-digit depts, descriptions of 27 characters or fewer, active accounts, no zero or total lines; passes
- Checked the Mapping tab against the Stratwell setup: every pay code and all 17 cost centers are present and follow the notes; the two codes the notes don't cover are flagged
- Recalculated the workbook in LibreOffice: 20 of 20 checks pass and the Import rows match the submitted CSV exactly
- Added an unmapped code, then an unmapped cost center: banner turned red, the problem was listed and the import rows switched off; both cleared once mapped as the procedure says
- Tried a partial paste, mixed runs and dates, and union pension in dept 410: each one stopped the import
- Ran a mock 10/16 export with text dates: ref PR101626, correct dates and file rows, and unexpected union dues flagged LOOK
- Added lines for codes not used on 10/2 (ADP, DT, HOL, BRV, JUR, 4CU) and a negative line: they posted to the expected accounts and the entry balanced
- Read the procedure against the workbook and notes: dates, refs, dues timing, steps, new-code pattern and troubleshooting table are consistent; two pages
- Checked the message's claims (line count, \$337,475.73 totals, 5314 at \$4,152.54, dues, home = charged for reimbursements): all true

Inspector 2:

- Rebuilt the 10/2 entry from the raw export using Kai's rules: all 56 account/department lines match PR100226.csv, and debits and credits are each 337,475.73
- Checked the import file against the LedgerLine layout (headers, ref, dates, 3-digit depts, descriptions of 30 characters or fewer, zero sum): passes, and it is identical to the Import tab rows
- Compared the Export tab with the source CSV row by row, and the LL Accounts tab with the chart of accounts: no differences
- Compared the Mapping tab with the Stratwell setup: all 49 codes and all 17 cost centers are present and follow the notes; ADP and 4CU are flagged orange as stated
- Recalculated in LibreOffice with new codes, a new charged cost center, a new home cost center and a partial paste: the banner went red and the import rows switched off each time
- Ran the codes not used on 10/2 (DT, HOL, BRV, JUR, ADP, 4CU): they posted to the expected accounts and the entry balanced
- Ran a mock 10/16 payroll without dues: green, ref PR101626, balanced; the By Code tab showed a false red line for union dues
- Added a reopened account to the LL Accounts tab as the procedure says: Row check returned OK
- Checked the procedure's dates, draw days, refs, dues timing, count of 12 yellow cells and LedgerLine menu steps against inputs: correct
- Checked the message's figures (5314 at 4,152.54, dues at 1,713.69, 56 lines): correct

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The 10/2/2026 entry (REF PR100226, journal PR, post date 10/02/2026) has total debits and credits of 337,475.73 each: earnings 306,409.56 + employer taxes 22,743.87 + employer contributions 8,322.30. GTL 133.70 is imputed and not posted.
   - The work **agrees**
2. 1015 Payroll Clearing is credited on three separate lines that match the Stratwell draws: net pay direct deposit 223,716.78; taxes 70,833.76 (employee 48,089.89 + employer 22,743.87); garnishments 1,717.34 (CHS 950.78 + GRN 621.56 + LVY 145.00). Total 296,267.88. Nothing posts to 2121-2126 or 2140.
   - The work **agrees**
3. 1012 Payroll Checking is credited 9,015.33 for the seven live checks.
   - The work **agrees**
4. Other credits: 2150 12,332.24 (401 6,529.51 + ROT 2,086.82 + 4LN 412.74 + 4MT 3,303.17); 2155 2,090.00 (1,630.00 + 460.00); 2160 10,290.35; 2146 4,559.13; 2145 1,713.69; 2164 398.65; 2162 288.46; 1250 215.00; 1255 195.00; 2148 110.00.
   - The work **agrees**
5. Regular wage lines use Charged CC: 5110 dept 110 39,416.09, dept 120 56,422.38, dept 130 28,850.15; 5210/140 24,240.04; 5310 dept 210 45,803.83, dept 220 21,588.35; 6110/310 26,922.81; 6210/410 40,115.16. Total 283,358.81 = REG + SAL + PTO + PTP + RET.
   - The work **agrees**
6. Overtime and premium (OT + SHF) totals 8,453.46: 5112 1,917.88 / 2,360.90 / 1,280.87 (110/120/130), 5212 672.68, 5312 1,443.64 / 691.99 (210/220), 6112 85.50. Commissions and bonus total 12,869.99: 5314 2,839.64 / 1,312.90 and 6114 8,717.45.
   - The work **agrees**
7. At one line per account and department, with 1015 on three lines, the import file has 56 journal lines plus the header and AMOUNT sums to 0.00. Splitting other balance sheet lines by code would add lines and is still valid for LedgerLine.
   - The work **agrees**
8. The mapping covers all 49 Stratwell codes and 17 cost centers, including six codes not used on 10/2: HOL, BRV and JUR to xx10; DT to xx12; ADP to 1250 as a debit; 4CU to 2150. Cost center 2102 maps to dept 210, 1402 to 140, 2202 to 220 and 4102 to 410.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
