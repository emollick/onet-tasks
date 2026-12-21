# Independently check July month-end trade valuations

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › everyday assignment for O\*NET task 15996

> **O\*NET task:** Devise or apply independent models or tools to help verify results of analytical systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a separate pricing workbook for a public power pool's open energy deals, compare it with the trading system's July values, and trace every break. |
|:---|:---|
| Employer (invented) | Tolt Basin Power Pool, Seattle, WA |
| To hand over | Excel workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 15, 16, 16) |
| Left for a person after the AI | **10 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 9 minutes, 10 minutes, 11 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathryn Dominguez <kdominguez@toltbasinpower.org>  
> **To:** Oscar Long <olong@toltbasinpower.org>  
> **Date:** Tuesday, August 4, 2026, 11:52 AM  
> **Subject:** FW: July month-end MTM extract
>
> Oscar,
>
> Between meetings, so quick. Carl's July numbers are below and I need them checked before Shirley books them. Please do the RM-07 independent check on the whole book.
>
> Don't roll Rachel's old spreadsheet. It borrows volumes and discount factors from the system and can't do heat rate options, so it isn't much of a check. Build a fresh one from the confirms and the marks.
>
> What I need back is one Excel workbook:
>
> - your own value and deltas for every open deal, by delivery month
> - side by side with the ETRM by deal and by book, pass/break per RM-07
> - a break list: what caused each one, how many dollars, and the re-run showing the cause is right. If a deal has two causes, split the dollars.
> - the book totals you think Shirley should use, on the front tab
>
> Keep the formulas live and the inputs on their own tabs so we can drop in August's files next month. No memo. The front tab has to stand on its own because I'm showing it at Risk Oversight Thursday, and Carl will open fix tickets straight from the break list.
>
> End of day tomorrow please.
>
> KD
>
> ---------- Forwarded message ----------  
> **From:** Carl Morgan <cmorgan@toltbasinpower.org>  
> **To:** Kathryn Dominguez  
> **Cc:** Shirley Bailey, Rachel Jordan, Kelly Johnson  
> **Date:** Tuesday, August 4, 2026, 8:20 AM  
> **Subject:** July month-end MTM extract
>
> Kathryn,
>
> July month-end valuation is attached, final run ME0731-02. One line per deal, leg and delivery month. August option months have dropped off as usual. Kelly's confirm log and Rachel's marks sheet are attached too.
>
> Carl
>
> **Attachments:**  
> ETRM_MTM_extract_20260731.csv  
> Confirm_log_open_deals_2026-07-31.xlsx  
> Month_end_marks_2026-07-31.xlsx  
> RM-07_Independent_Valuation_Check.docx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Confirm\_log\_open\_deals\_2026-07-31.xlsx](inputs/Confirm_log_open_deals_2026-07-31.xlsx) · Excel workbook, 11 KB
- [ETRM\_MTM\_extract\_20260731.csv](inputs/ETRM_MTM_extract_20260731.csv) · CSV table, 20 KB
- [Month\_end\_marks\_2026-07-31.xlsx](inputs/Month_end_marks_2026-07-31.xlsx) · Excel workbook, 9 KB
- [RM-07\_Independent\_Valuation\_Check.docx](inputs/RM-07_Independent_Valuation_Check.docx) · Word document, 39 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RM-07\_Independent\_Check\_2026-07-31.xlsx](output/RM-07_Independent_Check_2026-07-31.xlsx) · Excel workbook, 1.6 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kathryn,
>
> The RM-07 check workbook is done. The ETRM overstates the portfolio by \$137,875, and 22 of 38 deal lines break. Shirley should book the check-model totals, not run ME0731-02:
>
> | Book | Book this | ETRM | ETRM minus check | Lines that break |
> |---|---|---|---|---|
> | LOAD | \$619,194 | \$679,895 | \$60,701 | 10 of 17 |
> | HYDRO | \$757,546 | \$759,540 | \$1,995 | 4 of 6 |
> | GENGAS | \$246,921 | \$313,496 | \$66,575 | 5 of 10 |
> | CAPACITY | \$3,417,402 | \$3,426,007 | \$8,605 | 3 of 5 |
> | **Total** | **\$5,041,063** | **\$5,178,938** | **\$137,875** | **22 of 38** |
>
> Don't take comfort from the small HYDRO and CAPACITY differences. The errors offset each other, and without netting they come to about \$805,000.
>
> Every break is traced, and each re-run comes back inside tolerance. Net effect of each cause on the ETRM total:
>
> - **T1, 2027 holidays (+\$56,303):** The ETRM has no 2027 NERC holidays loaded.
> - **T2, Sumas gas vols (–\$125,975):** The ETRM is still using the June 30 vols.
> - **T3, TB-26-0015 (+\$155,965):** The signed June amendment, which cuts Nov and Dec volume, was never entered.
> - **T4, TB-26-0062 (+\$51,962):** This deal was confirmed July 31 but is not in the ETRM. It is worth a \$51,962 loss, and I included it in LOAD.
> - **T5, discount interpolation (–\$380):** The ETRM does not interpolate the way RM-07 says. No deal breaks because of it.
>
> With all five applied, my model matches every ETRM line to within a cent.
>
> **My calls where RM-07 is silent**
> - A book shows "Break" if any line in it breaks, because RM-07 has no book-level tolerance.
> - Where T1 and T2 hit the same deal, I shared their small joint effect equally. The largest is \$836.
> - Heat rate options use Kirk. A separate numerical check puts all four deals inside tolerance.
>
> **Worth asking Carl:** Did the June 30 run have the same holiday gap? Most of the affected 2027 deals were already on the books. I had no June extract to test.
>
> **For August:** The steps are on the Control tab. Set the five causes to N before you start, and rewrite the cause wording, which is typed. I tested the roll with made-up August files and it worked. I recalculated the workbook in LibreOffice, not Excel, so please open it once in Excel before Thursday.
>
> The workbook is `output/RM-07_Independent_Check_2026-07-31.xlsx`. The front tab prints on one page, and Carl's tickets are on the Breaks tab.
>
> Oscar

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 2 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I revalued all 38 deal lines separately and matched every figure. The breaks are explained, split in dollars and proven by re-run. The one formula flaw doesn't touch July and would show up later as an obvious zero-dollar false alarm.
- **Nothing** (counts). An independent rebuild matched every deal value and book total, and every break is traced and proven. The one formula flaw leaves July untouched. Next month it could only flag an obviously empty, expired deal.
- **Nothing**. My own revaluation matched every deal and book total. All breaks are traced with dollars and re-runs, and the front page stands alone. The one known flaw leaves July untouched and needs an expired deal still on the open-deals log.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The pass/break formula marks any deal absent from the trading system as a break, even when all its option months have expired. If a later deal log still lists such a deal, the front tab shows a false, untraced break. July is unaffected. *(does not work)*

The verdict: The July check is sound: book totals, all 22 breaks, their causes, dollar splits and re-runs hold up, and the front tab is clear. The one flaw is for later months: a fully expired deal left in the log would show as a false break.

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
| What it does best | Its values are right, and five identified causes explain every trading-system line to within a cent, with live re-runs proving each one. | It finds all five causes, splits the dollars where two overlap, and reproduces every trading-system line to within a cent. | It finds all five causes of difference and proves them by reproducing every trading-system line to within a cent. |
| What holds it back | The workbook is large and formula-heavy, and next month an expired deal missing from the system could show as a false break. | The front tab is dense for a committee, and a fully expired deal in a later month could show as a false break. | The workbook is dense, and a fully expired deal left in a later month's log would show as a false break. |
| Why this grade | I rebuilt the valuation separately and matched all four book totals. Every break is traced, priced and proven, including a tiny discounting error many would miss. The front page stands alone, and the fix tickets are ready to use. | The book totals are right, every break is explained and proven by a re-run, and the formulas stay live for August. Most professionals would miss the small discounting error or explain the overlapping causes less cleanly. | Book totals are right, every break is traced, deals with two causes have their dollars split, and re-runs prove each cause. The front page stands alone and August's files can be dropped in. Most professionals would miss something. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The July book totals, pass/break results and break list are right and proven: adding the five errors reproduces the trading system to the cent. The faults are a loose sentence in the message and wording that matters only next month.
- **Nothing** (the middle answer). I rebuilt the valuation separately and got the same book totals. Every break is traced, priced and proved by re-run, and the front tab is correct for July. The faults are one loose message sentence and small next-month wording points.
- **Nothing**. I rebuilt every deal's value separately and the book totals matched to the dollar. All breaks are explained and proven by re-run. The faults are one loose sentence in the message and small wording points for August.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **9 minutes**
  - Add up the un-netted errors by book, then reword the cover message to give about \$169,000 for HYDRO and CAPACITY and \$805,000 for all four books. (5 minutes)
  - Add an instruction to the month-end steps on the Control tab, and to the message's August paragraph, to retype or clear the scope note in cell C8. (4 minutes)
- **10 minutes** (counts)
  - Add up the un-netted errors for HYDRO and CAPACITY from the Split tab, then reword the message: about \$169,000 in those two books, \$805,000 across all four. (6 minutes)
  - Add a month-end step on the Control tab telling the user to retype or clear the scope note in cell C8, and mention it in the message's August instructions. (4 minutes)
- **11 minutes**
  - Add up the un-netted errors for HYDRO and CAPACITY alone, then correct the message sentence to about \$169,000, giving \$805,000 only as the four-book total. (6 minutes)
  - Add an instruction to the month-end steps on the Control tab to retype or clear the scope note in cell C8, and mention it in the message's August paragraph. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The cover message says the hidden, un-netted errors behind the small HYDRO and CAPACITY differences come to about \$805,000. That is the total for all four books. Those two books hold about \$169,000; most of the rest is in GENGAS. *(fact or figure)*
2. The month-end steps never say to retype the scope note that prints on the front tab. Following them for August leaves a sentence about the exercised August 2026 month and deal TB-26-0061, which would no longer be in scope. *(missing)*

Slips that would do no harm:

1. The front tab's line "With all five causes applied" is fixed wording that ignores which causes are switched on. It is true for July, but in a later month it can claim five causes were applied when most are off. *(does not work)*
2. The number of breaks caused by the discount interpolation issue is a typed zero, though the workbook says everything outside the yellow cells is calculated. Zero is right for July but would not update in a later month. *(does not work)*

The verdict: The valuation is sound: book totals, all 22 breaks, their causes and the dollar splits are right and proven by re-runs. The cover message misattributes an \$805,000 error figure to two books, and a few typed items could go stale in August.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | about the same |
| What it does best | It traces all 22 breaks to specific causes, and the re-run with those causes matches every trading-system line to within a cent. | Book totals are right to the cent, and every break is traced, split by cause and proved by a live re-run. | It rebuilds every deal independently, then explains the whole gap to the system by cause, matching every system line to within a cent. |
| What holds it back | The cover message gives the \$805,000 gross error for all four books as if it belonged to HYDRO and CAPACITY alone. | The cover message pins the whole portfolio's \$805,000 of un-netted errors on two books that hold only about \$169,000 of it. | The cover message credits two books with \$805,000 of offsetting errors that belongs to all four, and the August steps omit updating a front-tab note. |
| Why this grade | The totals to book are right, every difference is explained and proven in dollars, and tickets can be opened directly. The mistakes are one misattributed figure in the message and some wording needing care next month. | A separate recalculation matched all four book totals. It finds every cause, even a tiny one many would miss, and gives ready fix tickets. The errors are in the message and August instructions, not July's numbers. | The book totals are right, every break is traced, split and proven by re-run, and the fix tickets are usable. The slips sit in the cover message and next month's wording, not in the numbers. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built a separate Python model from the confirms, amendments, marks and RM-07. All 38 deal-line MTMs and the four book totals agree with the workbook (619,194 / 757,546 / 246,921 / 3,417,402; total 5,041,063).
- Compared my values with the ETRM extract: difference 137,875 and 22 of 38 lines break, with the same lines breaking as in the workbook.
- Re-ran each cause on its own: no 2027 holidays +56,303; June 30 Sumas vols -125,975; missed amendment +155,965; missing deal +51,962. All match the break list, including the equal split of joint effects (largest joint effect 836).
- With all causes applied and zero-rate interpolation, my model matches all 152 ETRM lines to within a cent. This supports T5.
- Checked the holiday, option expiry and payment date statements in ticket T1 (5/27 v 5/28, 11/26 v 11/25). They are correct.
- Compared the IN\_ tabs cell by cell with the source files: no differences in the confirms, amendments, both marks sheets or the ETRM extract.
- Recalculated the whole workbook in LibreOffice: no changed values and no error cells.
- Rolled the workbook to August 31 with made-up files. Every deal with open months matched my August values to within about a cent.
- Read the heat rate numerical check: all four deals are inside tolerance, as stated.
- Looked at the front tab, break list and by-deal page images: readable, and the front tab fits on one page.

Inspector 2:

- Rebuilt the whole book in Python from the confirm log, amendments, marks and RM-07. Check MTM came to \$5,041,063.09 in total and matched the workbook for all 38 lines and all 4 books.
- Pass/break test on every line gave the same 22 breaks of 38: LOAD 10, HYDRO 4, GENGAS 5, CAPACITY 3.
- Re-ran the causes (no 2027 holidays, June 30 Sumas vols, amendment ignored, zero-rate interpolation). Every ETRM line was reproduced to within half a cent, and the T1/T2 dollar splits matched.
- Ticket counts, joint effects (largest \$836), months affected, and the June-27 expiry and Oct-27 payment date shifts all check out.
- Valued three heat rate months with separate numerical integration. Results matched the HR\_Check tab.
- Compared the input tabs cell by cell with the confirm log and marks files: no differences. ETRM total and run ID agree with the extract.
- Recalculated the workbook in LibreOffice: front-tab figures unchanged, all 21 checks OK, no formula errors.
- Switched all causes to N, then rolled to a made-up August 31 month end. The model recalculated without errors, but the front-tab scope note stayed on the July text.
- Viewed images of the front tab, Breaks, By\_Deal and the first By\_Month pages: readable and consistent with the cells.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Check-model MTM at 7/31/2026 is about \$5,041,063, against \$5,178,938 in the ETRM (ETRM higher by about \$137,875). The book has 38 deal lines (collar legs counted separately) and 155 deal-months; the extract has 37 lines and 152 rows. Using a numerical method for heat rate options instead of Kirk moves a deal by about \$1,000 or less.
   - The work **agrees**
2. Check-model MTM by book, with ETRM in brackets: LOAD \$619,194 (\$679,895); HYDRO \$757,546 (\$759,540); GENGAS \$246,921 (\$313,496); CAPACITY \$3,417,402 (\$3,426,007). The check-model figures are the totals to book.
   - The work **agrees**
3. 22 of 38 lines break under RM-07: 20 on MTM (one of them the deal missing from the ETRM) and 2 on delta only (TB-25-0101 and TB-25-0102, inside \$2,500 but 1.3% and 1.7% off in volume).
   - The work **agrees**
4. Cause 1, volume or calendar: the ETRM has no 2027 NERC holidays, so Jan, May, Jul, Sep, Nov and Dec 2027 on-peak months are 16 hours too long and off-peak months 16 hours too short. It drives 16 breaks (13 alone, 3 together with cause 2). Net effect about +\$56,400, for example TB-25-0063 +\$9,241, TB-25-0064 -\$9,898, TB-26-0037 +\$52,372. TB-26-0004 leg 2 is touched (-\$1,448) but inside tolerance. TB-26-0019 gets a trivial \$156 from a one-day expiry shift.
   - The work **agrees**
5. Cause 2, market data: the ETRM is using the 6/30 Sumas gas vols, not 7/31. Putting the 6/30 gas vols in the check model reproduces the ETRM. Net about -\$125,800: TB-25-0090 leg 1 -\$150,930 and leg 2 +\$120,973, TB-26-0019 -\$81,607, TB-26-0044 +\$22,116, TB-26-0011 -\$56,528, TB-26-0055 +\$22,717, TB-26-0037 -\$2,481. Power vols, correlations and forwards are the correct 7/31 marks. TB-25-0096 is touched (-\$109) but inside tolerance.
   - The work **agrees**
6. Cause 3, deal terms: TB-26-0015 amendment 1 (8,000 to 5,000 MMBtu/d for Nov-Dec 2026) is not in the ETRM. ETRM volume is 183,000 MMBtu too high and its MTM about \$155,965 too high. The other two amendments are fine: TB-26-0031 is already at 30 MW, and TB-26-0049 has no valuation effect.
   - The work **agrees**
7. Cause 4, missing deal: TB-26-0062 (25 MW on-peak, Oct-Dec 2026 at \$56.85, traded 7/30) is not in the ETRM. Check value about -\$51,962 on 30,800 MWh.
   - The work **agrees**
8. Three heat rate deals have two causes, calendar and gas vol: TB-26-0011 (+\$5,102 / -\$56,528), TB-26-0037 (+\$52,372 / -\$2,481) and TB-26-0055 (-\$12,076 / +\$22,717), each with a cross term under \$900. With all causes fed in, every deal in the ETRM comes back within about \$211, the rest being interpolation differences in the discount curve.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
