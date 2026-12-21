# Value an estate and compare estate tax

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Accountants and Auditors](../README.md) › everyday assignment for O\*NET task 21522

> **O\*NET task:** Evaluate taxpayer finances to determine tax liability, using knowledge of interest and discount rates, annuities, valuation of stocks and bonds, and amortization valuation of depletable assets.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Value every asset of a New York estate at death and six months later, compute federal and state estate tax both ways, and advise on electing alternate valuation. |
|:---|:---|
| Employer (invented) | Ferguson Hollis LLP, trusts and estates law firm, New York, NY |
| To hand over | Excel workbook |
| Time a person needs from scratch | **20 hours** (three estimates: 16, 20, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ferguson Hollis LLP**  
> **Estate of James Rose (25-0318): notes of matter meeting, Wednesday, January 21, 2026**
>
> Present: Ingrid Ferguson, Lisa Herrera, Bradley Gonzalez  
> Notes by: Lisa Herrera (l.herrera@fergusonhollis.com)
>
> The alternate valuation date passed on January 12, and the pricing report and appraisals are now in. Ms. Ferguson will speak with the executor, Tariq Salazar, on January 29 about whether to elect alternate valuation under section 2032. Mr. Salazar also wishes to know how much cash to hold for the April payments.
>
> **Decisions**
>
> 1. The retired partner payments are to be carried at their date-of-death value on both dates. Only the passage of time has affected them.
> 2. The Jason George note is to be carried without a discount on either date.
> 3. The expense figures in Mr. Gonzalez's inventory are to be used as they stand, estimates included.
>
> **Action item: Estate Accounting, due Tuesday, January 27**
>
> Please prepare the valuation and estate tax workbook for this estate, as one Excel file (.xlsx) with working formulas. It should contain:
>
> - a summary on one printed page, for Ms. Ferguson to use in the call: gross estate, deductions, taxable estate, and federal and New York estate tax on each basis, with the difference and your recommendation on the election;
> - a valuation of every asset at the date of death and at the alternate valuation date, showing unit values, accrued interest and dividends, and the basis for any item valued at a date other than January 12;
> - supporting schedules for the note and the retired partner payments;
> - the computation of federal and New York estate tax on each basis.
>
> The returns themselves will be prepared later from this workbook, so please do not draft forms. Sales, redemptions and transfers since death are in the custodian's activity file. Everything else is in the matter folder, including our reference sheet for 2025 deaths.
>
> Ms. Ferguson will review the workbook on January 28.
>
> L.H.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Coop\_9C\_Appraisal\_Letter.pdf](inputs/Coop_9C_Appraisal_Letter.pdf) · PDF, 4 KB
- [FH\_Estate\_Tax\_Reference\_2025\_Deaths.pdf](inputs/FH_Estate_Tax_Reference_2025_Deaths.pdf) · PDF, 4 KB
- [Ledgerstone\_Pricing\_Report\_LPS-260120-0417.xlsx](inputs/Ledgerstone_Pricing_Report_LPS-260120-0417.xlsx) · Excel workbook, 15 KB
- [Promissory\_Note\_Jason\_George\_and\_Letter.pdf](inputs/Promissory_Note_Jason_George_and_Letter.pdf) · PDF, 4 KB
- [Rose\_Activity\_2025-07-12\_to\_2026-01-12.csv](inputs/Rose_Activity_2025-07-12_to_2026-01-12.csv) · CSV table, 7 KB
- [Rose\_DOD\_Position\_Report\_7714-20938.pdf](inputs/Rose_DOD_Position_Report_7714-20938.pdf) · PDF, 5 KB
- [Rose\_Estate\_Inventory\_and\_Deductions.xlsx](inputs/Rose_Estate_Inventory_and_Deductions.xlsx) · Excel workbook, 9 KB
- [Selwyn\_Bancroft\_Letter\_Retired\_Partner\_Payments.pdf](inputs/Selwyn_Bancroft_Letter_Retired_Partner_Payments.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Rose\_25-0318\_Valuation\_and\_Estate\_Tax\_Workbook.xlsx](output/Rose_25-0318_Valuation_and_Estate_Tax_Workbook.xlsx) · Excel workbook, 61 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> The Rose valuation and estate tax workbook is ready for Ms. Ferguson's review on January 28. **I recommend electing alternate valuation, which saves \$342,590 in estate tax.**
>
> | | Date of death | Alternate | Difference |
> |---|---|---|---|
> | Gross estate | \$18,218,072 | \$17,527,366 | (\$690,706) |
> | Deductions before New York tax | \$1,156,379 | \$1,156,379 | – |
> | Federal taxable estate (after New York tax) | \$14,865,022 | \$14,284,829 | (\$580,193) |
> | Federal estate tax | \$520,009 | \$287,932 | (\$232,077) |
> | New York estate tax | \$2,196,671 | \$2,086,158 | (\$110,513) |
> | **Total estate tax** | **\$2,716,680** | **\$2,374,090** | **(\$342,590)** |
>
> **Decision 1 needs another look before the call.** I carried the retired partner payments at their date-of-death value on both dates, as decided. However, Treas. Reg. 20.2032-1(f) appears to exclude obligations to pay money from the lapse-of-time rule.
> - **Effect:** Revaluing the payments to January 12 would add about \$6,900 of tax at the July 2025 rate of 5.0%. The election would still save about \$335,700.
> - **To switch:** Change one cell on the Inputs sheet. The January 2026 section 7520 rate is not in the folder and must be entered first.
>
> **Cash for April:** Mr. Salazar should hold **\$2,415,390** if the election is made, or \$2,757,980 if not. Both figures include the \$41,300 estimate for Mr. Rose's final income taxes, which I took as due April 15.
> - **Shortfall:** I can trace only about \$2.28 million of cash by April 13, so about \$132,000 of securities would have to be sold.
> - **Not counted:** The shortfall would grow with any unpaid part of the \$600,000 in charitable bequests and \$460,000 in fees and commissions. Apartment maintenance and the estate's own income tax would add to it as well.
>
> **Questions for Mr. Salazar**
> - What is the balance of the estate account, and which bequests and expenses have been paid? No estate account statement is in the folder, so my cash figure is an estimate from the other records.
> - Does he know how the election affects Dylan Cox? Mr. Cox's tax basis in the Ostrander shares falls by \$35,160, while the tax saving goes to the residue.
>
> **Before anyone relies on the citations:** the folder held no legal sources beyond the reference sheet. The regulation above and the other outside authorities, listed on the Notes sheet, are from general knowledge and need a cite-check.
>
> The workbook is in output/:
> - Rose_25-0318_Valuation_and_Estate_Tax_Workbook.xlsx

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

- **Nothing**. Every requested part is there, the figures agree with the source files, and the recommendation is sound. It follows the meeting's decisions, flags the doubtful one with its small tax effect, and says what cash information is missing.
- **Nothing** (counts). The values, schedules and both tax computations agree with the source files and recalculate cleanly. The partners' decisions are followed, the recommendation is sound, and the doubtful legal point is flagged with its small effect.
- **Nothing**. Every asset is valued on both dates, the tax figures recompute correctly, and the one-page summary is ready for the call. It follows the partners' decisions and clearly flags the one that may need rethinking.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook values every asset correctly on both dates, computes both taxes correctly and rightly recommends the election, which saves \$342,590. Its formulas work, the summary fits one page, and it flags the open legal and cash questions. No mistakes were found.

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
| What it does best | It values every asset correctly under the special alternate-date rules and flags that the partner-payment decision appears to conflict with the regulation, with the tax effect shown. | Values every asset correctly on both dates, and flags with a dollar effect that the partner-payment decision appears to conflict with the regulation. | Every asset is correctly valued on both dates, and it follows the partner's decision on the retirement payments while flagging, and pricing, the regulation against it. |
| What holds it back | The one-page summary is dense, and the legal authorities are cited from general knowledge, so someone must check them before relying on them. | The one-page summary is dense, and the cash shortfall rests on traced figures because the estate account balance was not in the folder. | The one-page summary is dense, and the cash-to-hold figure leaves bequests and fees in a note instead of a fuller total. |
| Why this grade | The tax figures hold up, the tricky valuations are handled correctly, and the April cash question is answered. It follows the partner's decisions but warns, with numbers, where one looks legally wrong. Most professionals would miss something here. | The figures hold up, including the weekend pricing, stock split, untraded stock and post-death income. It follows the partner's decisions, questions the doubtful one, answers the April cash question and gives a clear, supported recommendation. | The tax figures and recommendation are right and traceable through live formulas. It avoids the usual traps: weekend pricing, stock split, sold shares and untraded stock. It also warns the partner about a doubtful decision and a cash shortfall. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The values, tax figures and recommendation agree with the source files, and the partners' decisions were followed with one openly questioned. The incomplete "all checks" flag changes no figure, since every individual check is shown and passes.
- **Nothing** (counts). The values, taxes and recommendation agree with the source files, the decisions were followed, and doubts are clearly flagged. The overall check omits six quantity checks, but all pass and are shown, so nothing changes.
- **Nothing**. The values and tax figures agree with the source files, the partner's decisions are followed, and doubtful points are clearly flagged. The overall check skips six quantity tests, but all pass today, so no figure or decision changes.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The "All checks" flag, repeated on the summary page as "Workbook checks: OK", ignores the six share and bond quantity checks. A later quantity error would still show OK. It should cover both groups; all checks pass today. *(does not work)*

The verdict: The workbook values every asset correctly, computes both taxes correctly and soundly recommends the election, saving \$342,590. It also usefully questions one meeting decision. The only flaw is an overall check flag that skips the holdings checks; no current figure is affected.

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
| What it does best | Values every asset correctly on both dates, and flags that the partner-payment decision may conflict with the regulation, with the tax effect worked out. | It values every asset correctly on both dates, and follows the partner-payment decision while showing it may be legally wrong and what that would cost. | It gets every valuation trap right, follows the partner's decisions, and flags with a priced alternative that one of them may conflict with the regulation. |
| What holds it back | The summary page is dense, and its overall "checks OK" flag leaves out the six share and bond quantity checks. | The summary page is dense for a phone call, and the overall "checks OK" flag leaves out the six share and bond quantity checks. | The summary's "Workbook checks: OK" flag leaves out the six share and bond quantity checks, and the one-page summary is text-heavy. |
| Why this grade | The figures trace to the source files, and the difficult valuation points are handled correctly. The one-page summary gives a clear recommendation and April cash need, and the work questions a doubtful decision while still following it. | The tax figures, asset values and recommendation hold up, with working formulas throughout. It also answers the cash question, shows a likely shortfall and questions a doubtful partner decision. Most professionals would miss at least one of these. | The figures trace to the source files, the tax is right on both bases, and the recommendation is clear. It also answers the cash question and raises a legal doubt most preparers would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole valuation and both tax computations from inputs/ in Python before comparing. Gross estate of \$18,218,071.68 and \$17,527,365.87 matched to the cent.
- Stocks and bonds: date-of-death means of high/low and bid/ask for July 11 and 14, the January 12 values, and the 3:2 no-trade weighting for Penfield Valley (34.86) all agree with the pricing report.
- Mutual funds: the July 11 NAV is used for the Saturday death and the January 12 NAV for the alternate date. Both are correct.
- Sales, maturity, call, distribution and split: trade-date prices, par proceeds, the November 18 mean for Ostrander and 4,800 split shares of Granger all agree with the activity file.
- Accrued interest on nine bonds, the CD and the sweep fund, plus the four dividends of record at death, was recomputed and matched. Post-death income is correctly excluded.
- Jason George note: re-amortized over 76 and 82 payments. Principal of \$335,325.64 and accrued interest of \$384.23 match.
- Retired partner payments: 22 installments discounted at 5.0% come to \$576,172.21, which matches. They are held at that value on both dates as decision 1 directs.
- The warning about Treas. Reg. 20.2032-1(f) agrees with my knowledge of the regulation.
- New York tax (\$2,196,671 and \$2,086,158), federal tax (\$520,009 and \$287,932) and the saving of \$342,590 were recomputed and match. The 2018 gift and the section 2058 deduction are handled correctly.
- Deductions agree to the inventory: \$556,378.76 of expenses and debts plus \$600,000 of charitable bequests.
- April cash: the payments due, traced cash of \$2,283,471.59 and the \$131,918 shortfall were checked against the sources and agree.
- Recalculated the workbook in LibreOffice. There were no error values, and switching the partner payments to treatment 2 flows through to Valuation, Tax, Cash and Summary.
- Page images: the Summary prints on one page and is legible. Every item the brief asked for is present, and the figures in the message match the workbook.

Inspector 2:

- Compared all custodian activity rows with the CSV: no differences in dates, quantities, prices, amounts or balances.
- Compared every July 11, July 14 and alternate-date high/low and bid/ask with the pricing report: all agree. The weekend averaging, the PFVB 3:2 weighting (34.86) and the July 11 NAVs for the funds are right.
- Checked alternate dates and quantities: LRMR and KSTL sales at trade-date price, GRSC at 4,800 shares after the split, OSTM at November 18, the matured Treasury and called Port Harmon bond at par. All right.
- Checked accrued interest day counts, the record-date test for dividends and the exclusion of post-death income: right.
- Traced the note amortization: \$335,325.64 principal plus \$384.23 interest at death, with the same total on the alternate basis. Right.
- Checked the partner payments: 22 installments discounted at 5.0%, total \$576,172.21. Decision 1 was followed and the conflict with Reg. 20.2032-1(f) was flagged and sized. Right.
- Worked out New York and federal tax on both bases: \$2,716,680 against \$2,374,090, a saving of \$342,590. It matches the workbook and the message.
- Checked the April cash schedule: taxes plus \$41,300, against traced cash of \$2,283,471.59. It adds up and its limits are disclosed.
- Recalculated in LibreOffice: no values changed and there were no errors. Switching to treatment 2 at 4.6% flows through every sheet. Raising the alternate value turns the recommendation to 'do not elect'.
- Changed the KSTL shares held from 3,200 to 3,300: the holdings check failed but the Summary still reported the checks as OK.
- Reviewed the printed pages: the Summary fits on one page, with no clipped figures.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Gross estate: \$18,218,071.68 at 12 July 2025 and \$17,527,365.87 on the alternate basis, \$690,705.81 lower. Small cent differences from rounding are fine.
   - The work **agrees**
2. Deductions are \$1,156,378.76 on both bases: funeral, administration and debts \$556,378.76 plus charitable bequests \$600,000. Taxable estate before the state death tax deduction: \$17,061,692.92 and \$16,370,987.11.
   - The work **agrees**
3. New York estate tax: \$2,196,671 at date of death and \$2,086,158 alternate. This is \$1,082,800 plus 16% over \$10,100,000, with no credit (above 105% of the exclusion) and no add-back of the 2018 gift (more than three years before death).
   - The work **agrees**
4. Federal estate tax: \$520,009 and \$287,932. New York tax is deducted under section 2058, the \$425,000 adjusted taxable gift of 2018 is added, and 40% applies over \$13,990,000.
   - The work **agrees**
5. Combined tax \$2,716,680 versus \$2,374,090, saving \$342,590. Elect alternate valuation: both the gross estate and the tax fall, as section 2032(c) requires. Cash to hold for 13 April 2026 is about \$2,374,090. The cost is a lower income tax basis.
   - The work **agrees**
6. Individual stocks \$7,796,608.63 and \$7,350,246.50. Death fell on a Saturday, so use the average of Friday and Monday high-low means. Alternate: Lorimer \$250,345 and 1,000 Kestrel at sale prices; Ostrander \$433,160 at its 18 Nov 2025 transfer date; Granger on 4,800 post-split shares, \$819,504; Penfield \$34.86 a share from trades 2 trading days before and 3 after, \$296,310. Funds use Friday NAV at death: \$842,677.05 and \$865,203.62.
   - The work **agrees**
7. Bonds \$2,075,896.00 and \$2,075,325.75, with the matured Treasury and called Port Harmon issue at par on the alternate basis. Accrued interest to death \$21,751.01 and four dividends of record before death but unpaid \$12,849.50 (Allerton, Fairhaven, Harwick preferred, Northgate) count on both bases. Later interest and dividends are excluded.
   - The work **agrees**
8. Jason George note: \$335,325.64 unpaid after 76 payments plus 11 days' interest \$384.23, \$335,709.87 on both bases. Retired partner payments: 22 of \$30,000 discounted at 5.0% to the date of death, \$576,172.21 on both bases.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
