# Complete the Burns-Wright 2025 1040 and 540

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Tax Preparers](../README.md) › everyday assignment for O\*NET task 7358

> **O\*NET task:** Compute taxes owed or overpaid, using adding machines or personal computers, and complete entries on forms, following tax form instructions and tax tables.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out a Los Angeles film-crew couple's 2025 federal and California income tax and complete every form line in the workbook used for e-filing. |
|:---|:---|
| Employer (invented) | Brandt Loring Business Management LLP (about 650 staff), Los Angeles, CA |
| To hand over | Excel workbook of completed form entries |
| Time a person needs from scratch | **6.5 hours** (three estimates: 6, 6.5, 7) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; DeepSeek V4.1 Flash: 2 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> Hey,
>
> I'm over on the touring accounts from Monday, so Burns/Wright is yours. Gregory Burns and Sophia Wright, key grip and costume designer, married filing jointly, 2025 return on extension to October 15. The fun part is all that's left.
>
> Latoya did the intake and I've been through it since. The docs are all in and the judgment calls are made (see the Notes tab in the workpapers). What nobody has done is run the numbers. I need you to figure the federal and California tax, work out whether they owe or overpaid on each, and fill in the form entry workbook all the way through: the 1040 and its schedules and forms, then the 540 and Schedule CA. The e-file desk keys straight from it, line by line.
>
> It's all in the folder:
>
> - `Burns-Wright_2025_source_docs.pdf`: W-2s, 1099s, 1098
> - `Burns-Wright_2025_workpapers.xlsx`: client sheet, notes, Sophia's books, Schedule A support, tax payments, prior year
> - `2025_rate_card_1040_540.pdf`: our rates and limits for the year
> - `Burns-Wright_2025_form_entries_BLANK.xlsx`: the one to fill in
>
> Save the finished one as `Burns-Wright_2025_form_entries.xlsx`. Just the one Excel file is fine, no memo. Fill in the Cover tab too, since that's the page Piotr Alvarado looks at before he calls the clients. Leave the "Reviewed by" line for Wanda Santiago, who has it on her list for Thursday the 20th, so get it to her by end of day Wednesday if you can.
>
> Payments for both years are mixed together on the Payments tab because that's how the client account prints. Sorry about that.
>
> Nice people, tidy records. You'll be fine.
>
> Beatriz
>
> Beatriz Pena  
> Client Tax Group, Brandt Loring Business Management LLP  
> bpena@brandtloring.com  
> Thursday, August 13, 2026

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2025\_rate\_card\_1040\_540.pdf](inputs/2025_rate_card_1040_540.pdf) · PDF, 6 KB
- [Burns-Wright\_2025\_form\_entries\_BLANK.xlsx](inputs/Burns-Wright_2025_form_entries_BLANK.xlsx) · Excel workbook, 34 KB
- [Burns-Wright\_2025\_source\_docs.pdf](inputs/Burns-Wright_2025_source_docs.pdf) · PDF, 22 KB
- [Burns-Wright\_2025\_workpapers.xlsx](inputs/Burns-Wright_2025_workpapers.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Burns-Wright\_2025\_form\_entries.xlsx](output/Burns-Wright_2025_form_entries.xlsx) · Excel workbook, 38 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Beatriz,
>
> Burns/Wright is figured and the form entry workbook is filled in through the 540 and Schedule CA. **Federal is overpaid by \$1,745, and California has \$616 due.**
>
> | | Federal 1040 | California 540 |
> |---|---|---|
> | Adjusted gross income | \$312,757 | \$312,066 |
> | Taxable income | \$239,874 | \$275,440 |
> | Total tax | \$49,805 | \$18,187 |
> | Total payments | \$51,550 | \$17,571 |
> | Result | **\$1,745 overpaid, all applied to 2026** | **\$616 owed** |
>
> **For Piotr's call:** the federal overpayment can't cover the California \$616, so the clients need to pay that separately. It was due April 15, and interest runs until it's paid, so they shouldn't wait for October. The interest and penalty lines are blank, per your note.
>
> **For Wanda's review:**
> - **Overtime:** income is over \$300,000, so the \$12,759 of overtime premium is cut by \$1,200, to \$11,559.
> - **Excess social security:** Gregory's five employers together withheld \$2,447 too much. It's claimed on Schedule 3, line 11.
> - **Property tax:** I took out the direct assessments (\$286.40 and \$291.15), which leaves \$8,343.
> - **State tax on Schedule A:** this is withholding, SDI and the four payments made to California during 2025. The January and April 2026 payments count only as 540 payments.
> - **Municipal bond fund:** only 11.2% of its exempt-interest dividends come from California, so all \$1,919 is taxable there. The \$2,610 of Treasury interest comes off.
> - **California job costs:** \$9,106 of dues, tools and safety gear plus \$1,450 of tax prep leaves \$4,301 after the 2% floor.
>
> **My assumptions:**
> - Sophia's cell line is on Schedule C under utilities, and her website is under advertising.
> - I answered "Yes" to the Subaru being available for personal use, based on its 6,480 other miles.
>
> **For the e-file desk:** amount cells are mostly live formulas, so Wanda can click one to see how it was built. The short-term loss on Schedule D is entered as a minus number, but the template displays it in parentheses.
>
> "Prepared by" is blank for whoever signs as preparer, and "Reviewed by" is blank for Wanda. I haven't sent her the file, so please forward it by Wednesday.
>
> The file is `output/Burns-Wright_2025_form_entries.xlsx`.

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

- **Nothing**. Federal and California figures match the source papers and the firm's rates, and agree from form to form. The blank preparer line on the cover changes no number and would not stop review or filing.
- **Nothing** (counts). Every figure I checked against the source papers and rate card holds, and amounts agree from form to form. The blank "Prepared by" line is a signature the preparer adds on handover; it changes no number.
- **Nothing**. I rechecked the figures against the client's documents and they hold: \$1,745 overpaid federally, \$616 owed to California. The forms agree with each other. The blank "Prepared by" line changes nothing for the reviewer or the filing desk.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The "Prepared by / date" line on the Cover tab is blank and not flagged. The request was to fill in the Cover and leave only the "Reviewed by" line. No tax figure is affected. *(missing)*

The verdict: The federal and California returns are complete and correct: \$1,745 overpaid federally, applied to 2026, and \$616 owed to California. Figures match the source documents and agree from form to form. The only gap is the blank preparer sign-off on the cover.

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
| What it does best | Every federal and California figure traces to the documents and agrees between forms, including the easily missed items that usually catch preparers. | Every federal and California figure ties to the source documents and from form to form, including the easily missed state tax and Social Security items. | Both returns are figured correctly on every tab, with the traps in payments, property tax, excess social security and California adjustments all handled properly. |
| What holds it back | The "Prepared by / date" line on the Cover is left blank without saying so, so someone must complete it before review. | The "Prepared by / date" line on the Cover is blank, and nothing tells the reviewer it was left open. | The "Prepared by / date" line on the Cover is left blank with no mention, though the request was to fill in that page. |
| Why this grade | Both returns come out right: \$1,745 overpaid federally and applied forward, \$616 owed to California. Most preparers would slip on at least one buried trap. The only gap is an unsigned preparer line. | The returns come out right: \$1,745 overpaid federally and \$616 owed to California. It avoids the traps in the mixed payments, wage forms and California rules that catch many preparers. Only a preparer signature line is missing. | The federal overpayment of \$1,745 and the California balance due of \$616 hold up, and amounts agree from form to form. Many experienced preparers would slip on at least one trap here. Only a sign-off line is missing. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I checked the figures against the tax slips, payment records and rate card, and they agree from form to form. Only the preparer's name and date are blank; the message says so, and signing takes seconds.
- **Nothing** (counts). The figures agree with the source documents, the firm's rates and each other, and both results are right. The only gap is the preparer's signature line, openly left for whoever signs, which changes no number.
- **Nothing**. The figures I checked match the client's documents and the firm's rates, and amounts agree from form to form. The blank preparer signature is openly flagged and gets filled when someone signs.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The "Prepared by / date" line on the Cover tab is blank. The request was to fill in the Cover and leave only the reviewer's line open. The message says so openly, and it takes seconds to complete. *(missing)*

The verdict: The federal and California returns are figured correctly and filled in line by line, matching the source documents: \$1,745 overpaid federally and \$616 owed to California. The only gap is a blank \"Prepared by\" line on the cover, which the message points out.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | Every trap in the file is handled correctly, and the figures agree from form to form through both the federal and California returns. | Both returns are figured correctly through every schedule, with the mixed payments, excess social security and overtime phase-out all handled properly. | Every figure ties from form to form, and the traps in the file, such as excess social security and property assessments, are handled correctly. |
| What holds it back | The "Prepared by / date" line on the Cover is left blank although the request asked for the Cover to be filled in. | The "Prepared by / date" line on the Cover is left blank, though only the reviewer's line was meant to stay open. | The "Prepared by / date" line on the Cover is left blank, though the request left only the reviewer's line open. |
| Why this grade | Both tax results are right, including the easily missed items such as excess social security, bond fund income and mixed-year payments. The message gives the reviewer and account manager what they need. Only a signature line is missing. | Every figure checked agrees with the source papers, and the common traps were avoided. The message tells the reviewer and the client manager what they need. Most experienced preparers would slip somewhere in a return this involved. | Both returns come out right, with no error that matters across about sixteen linked forms. Most preparers would slip somewhere. The message tells the reviewer and the client's manager what they need; only a signature line is blank. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Figured both returns independently in code from the W-2s, 1099s, 1098, workpapers and rate card. Every main figure matched: AGI 312,757, federal taxable income 239,874, total tax 49,805, payments 51,550, overpaid 1,745; CA AGI 312,066, taxable income 275,440, tax 18,187, payments 17,571, owed 616.
- Recalculated the whole workbook in LibreOffice. All stored values matched, with no errors.
- Compared the submission with the blank template. All tabs and line labels are intact, and the only label changes are the payer names on Schedule B.
- Traced formulas between forms (Sch C, SE, 1, 1-A, 2, 3, A, B, D, QDCG, 8959, 8960, 8995, 1040, Sch CA, 540, Cover). Amounts agree from form to form.
- Checked the payments split by year. 2025 federal estimates are 10,400 plus 1,500 with the extension; California is 2,400 plus 600. 2024 and 2026 payments are correctly left out.
- Checked state tax on Schedule A: withholding, SDI and the four California payments made in 2025 come to 21,395. The January 2026 payment is correctly left out.
- Checked property tax: direct assessments are removed, leaving 8,343.
- Checked excess social security: Gregory's five W-2s only, 13,364.79 less 10,918.20 gives 2,447.
- Checked the overtime phase-out: 12 full thousands over 300,000 cuts 12,759 to 11,559.
- Checked Schedule C: receipts of 73,075, mileage plus parking 3,202, meals at 50%, home office 1,200, net profit 48,753.
- Checked SE tax 6,889, Additional Medicare Tax 467, net investment income tax 884 and QBI deduction 7,604. All are right.
- Checked Schedule CA: Treasury interest is subtracted, all of the municipal fund dividend is added back under the 50% rule, state tax is removed, and job costs over the 2% floor are 4,301. All are right.
- Checked the safe-harbor note against the payments. It holds for both federal and California.
- Checked the message's figures and claims against the workbook. They agree, and the blank 'Prepared by' line is disclosed.
- Looked at the Cover page and a contact sheet of the page images. Nothing is cut off, overlapping or unreadable.

Inspector 2:

- Rebuilt the federal return from the W-2s, 1099s, 1098, books and rate card: AGI 312,757, taxable income 239,874, tax 41,651, total tax 49,805, payments 51,550, overpaid 1,745. All agree with the workbook.
- Rebuilt the California return: AGI 312,066, itemized deductions 36,626, taxable income 275,440, tax 18,187 after exemption credits, payments 17,571, owed 616. All agree.
- Schedule C: every book account traced to a line; mileage 4,120 x \$0.70 plus 318 parking, meals at 50%, home office 240 x \$5, net profit 48,753. Agrees.
- Schedule SE 6,889, half deduction 3,445 and Form 8995 deduction 7,604 (QBI reduced by half of SE tax and the SEP). Agree. The \$7,500 SEP is under her limit of about \$9,062.
- Overtime deduction: 12,759 less 1,200 phase-out is 11,559. Agrees.
- Excess social security: Gregory's five employers withheld 13,364.79 against the 10,918.20 maximum, so 2,447. Agrees.
- Schedule A: state tax 21,395 uses withholding, SDI and only the four FTB payments made in 2025; property tax 8,343 excludes direct assessments. Agree.
- Payments tab: 2024, 2025 and 2026 payments sorted correctly, federal 10,400 plus 1,500 and California 3,000. Agree.
- Form 8959 (467), Form 8960 (884), Schedule D (13,524) and the qualified dividend worksheet recalculated. All agree.
- Schedule CA: Treasury interest 2,610 subtracted, muni fund 1,919 added back (California share 11.2%, under 50%), job costs 4,301 after the 2% floor. Agree.
- Compared every cell with the blank template: no labels, line numbers or number formats altered apart from the payer names filled in on Schedule B; cross-form links point to the right lines and cached values are present.
- Checked the figures and statements in message.md against the workbook and inputs. They hold.
- Viewed the page images for the Cover, the 1040, Schedules 1, 1-A, 2, 3, A, B, C, D and SE, and the dividend worksheet: no cut-off or overflowing figures.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The return entries and handoff are usable as supplied. The missing preparer sign-off is disclosed and does not prevent the reviewer or e-file desk from using the workbook.
- **DeepSeek V4.1 Flash (DeepSeek): 2 minutes**. The federal and California returns are complete and the figures tie throughout; the only gap is the preparer's name and date on the Cover sign-off, which the request required.
  - Fill in the 'Prepared by / date' line on the Cover tab with the preparer's name and preparation date; leave the 'Reviewed by / date' line blank for Wanda. (2 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Federal AGI (1040 line 11a) = 312,757: wages 251,685 (seven W-2 box 1 amounts) + interest 3,894 + dividends 5,846 + net capital gain 13,524 + Schedule C net profit 48,753, less half of SE tax 3,445 and SEP 7,500.
   - The work **agrees**
2. Schedule C net profit = 48,753: receipts 73,075 (1099-NECs 66,300, kit rental 4,875, private clients 1,900) less expenses 23,122 (car 4,120 miles x \$0.70 plus \$318 parking = 3,202; meals at 50% = 371) less home office 240 sq ft x \$5 = 1,200. SE tax = 6,889.
   - The work **agrees**
3. Federal taxable income (line 15) = 239,874: AGI less itemized 53,720 (state tax 21,395 = withholding + SDI + FTB payments made in calendar 2025; property tax 8,343 net of direct assessments; mortgage 20,947; gifts 3,035), overtime deduction 11,559 (12,759 less 1,200 phase-out, Schedule 1-A) and QBI deduction 7,604.
   - The work **agrees**
4. Federal tax (line 16) = 41,651 from the Qualified Dividends and Capital Gain Tax Worksheet: 38,964 on 221,960 plus 15% of 17,914 = 2,687.
   - The work **agrees**
5. Federal total tax (line 24) = 49,805: 41,651 less foreign tax credit 86, plus SE tax 6,889, Additional Medicare Tax 467 (62 on wages + 405 on SE income) and net investment income tax 884 (3.8% of 23,264).
   - The work **agrees**
6. Federal overpayment (line 34) = 1,745, all applied to 2026 estimates (line 36): payments 51,550 = withholding 37,203 + 2025 estimates 10,400 + extension payment 1,500 + excess social security 2,447 (Gregory only, 13,364.79 withheld less 10,918.20).
   - The work **agrees**
7. California taxable income (540 line 19) = 275,440: California AGI 312,066 (federal AGI less Treasury interest 2,610 plus exempt-interest dividends 1,919 from a fund under the 50% test) less itemized 36,626 (federal 53,720 less state income tax 21,395 plus job expenses and tax preparation 10,556 over the 2% floor of 6,255 = 4,301).
   - The work **agrees**
8. California amount owed (540 line 111) = 616: tax 18,493 by Schedule Y less exemption credits 306 = 18,187 total tax, less withholding 14,571 and estimates plus extension payment 3,000 (the two 2024 and two 2026 FTB payments are excluded). A difference of a dollar or two from rounding order is fine on any of these answers.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
