# Phase the 2026 environmental budget by month

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Environmental Engineers](../README.md) › everyday assignment for O\*NET task 1378

> **O\*NET task:** Assist in budget implementation, forecasts, or administration.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a cement plant's approved 2026 environmental budget item by item and month by month, moving optional work to 2027 so the total fits. |
|:---|:---|
| Employer (invented) | Keeling Continental Cement, Black Hills Plant, Rapid City, SD |
| To hand over | Excel workbook (three completed tabs) |
| Time a person needs from scratch | **7.5 hours** (three estimates: 7, 7.5, 8) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 4 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Chat: Environmental / Plant Finance, Keeling Continental Cement, Black Hills Plant**  
> **Wednesday, January 14, 2026**
>
> **Rosemary Lindqvist, 8:52 AM**  
> Cheyenne, the 2026 budget for cost center 4410 is approved. Donna needs it split by month before she can load it. Can you build it in her template and send us the finished Excel file by noon Friday?
>
> **Rosemary Lindqvist, 8:55 AM**  
> Build it up item by item from your activity calendar, Monique's price file and the stack test quote. For drum counts and gas cylinders, use what we actually used in 2025, from the ledger.
>
> **Rosemary Lindqvist, 8:57 AM**  
> Your calendar months were set in November, before Vincent moved the kiln outage. His email is in the folder. Please check everything that depends on the kiln against the new dates and fix the months.
>
> **Donna Perry, 9:06 AM**  
> My approval memo has the rules for tax, timing and rounding. Fill in all three tabs: Upload, Line detail, and Deferred to 2027. Please keep formulas live so I can trace a number. The total has to come in at or under the approved amount.
>
> **Rosemary Lindqvist, 9:11 AM**  
> I expect the full list to run over. If it does, move enough of the "Plant choice" items to 2027 to get under, and no more than you need to. Nothing with a permit, a rule or a signed contract behind it moves. Keep the pond study in 2026, because DANR asked about that pond in September. The rest is your call. Give the reason for each one on the Deferred tab, because Donald will ask me.
>
> **Donna Perry, 9:14 AM**  
> Also fill in the reason column for any account more than \$5,000 over. One or two sentences each is plenty.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CC4410\_2025\_ledger.csv](inputs/CC4410_2025_ledger.csv) · CSV table, 16 KB
- [CC4410\_2026\_budget\_approval.pdf](inputs/CC4410_2026_budget_approval.pdf) · PDF, 4 KB
- [CC4410\_2026\_phasing\_template.xlsx](inputs/CC4410_2026_phasing_template.xlsx) · Excel workbook, 12 KB
- [ENV\_activity\_calendar\_2026.xlsx](inputs/ENV_activity_calendar_2026.xlsx) · Excel workbook, 9 KB
- [ENV\_contracts\_and\_prices\_2026.xlsx](inputs/ENV_contracts_and_prices_2026.xlsx) · Excel workbook, 9 KB
- [Kiln\_outage\_moved.eml](inputs/Kiln_outage_moved.eml) · email, 1 KB
- [Quote\_PPST-26-0117\_rev1.pdf](inputs/Quote_PPST-26-0117_rev1.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CC4410\_2026\_budget\_by\_month.xlsx](output/CC4410_2026_budget_by_month.xlsx) · Excel workbook, 25 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Rosemary, Donna,
>
> The 2026 monthly budget for cost center 4410 is finished in Donna's template. It totals **\$509,214**, which is \$2,286 under the approved \$511,500. All three tabs are filled in with live formulas.
>
> **Moved to 2027**
>
> The full list came to \$552,346, or \$40,846 over. I moved three "Plant choice" items, \$43,132 with tax:
>
> | Item | Amount | From | To |
> |---|---|---|---|
> | EMS gap audit | \$20,390 | Sep 2026 | May 2027 |
> | Haul road dust camera pilot | \$17,842 | May 2026 | May 2027 |
> | Air and waste conference, 2 people | \$4,900 | Jun 2026 | Jun 2027 |
>
> - **Why all three:** The audit and camera alone leave us \$2,614 over. Sending one person to the conference still leaves us \$164 over.
> - **Kept in 2026:** The pond study stays, as you asked. I also kept the spare mercury CEMS converter, because the monitor was down 19 days last July waiting on that part.
> - **2027 months:** These are my proposals, so change them if others suit better.
>
> **Months changed from the November calendar**
>
> - **Performance tests:** March to April 7–10, the dates in the revised quote.
> - **Q1 CEMS gas audit:** March to February. The kiln must be running and audits must be two months apart, so it has to run February 9–20.
> - **Heated sample line:** The parts move from January to February, and the installation from February to March.
> - **No change:** The June RATA and the Q3 and Q4 gas audits are clear of the outage.
>
> **Accounts more than \$5,000 over**
>
> - **Source testing (6410), \$32,943 over:** The 30-month dioxin/furan and HCl tests fall due this year.
> - **Monitoring parts (6470), \$14,265 over:** This is the spare converter.
>
> **Dates to watch**
>
> - **By February 6:** The 60-day notice for the April 7 tests has to go out. The test protocol arrives January 30.
> - **February 9–20:** Dakota Stack needs to be booked for the Q1 gas audit.
> - **By February 20:** The spare converter has to be ordered to arrive in May.
> - **April 18:** The dioxin/furan and HCl tests are due, eight days after the planned test dates. If the kiln restart slips by much more than a week, we miss that deadline.
> - **By June 1:** The pond study has to be ordered before the quote expires.
>
> The July Title V fee of \$23,021 uses tons from the draft 2025 report, so it will change if those tons do.
>
> The file is `output/CC4410_2026_budget_by_month.xlsx`.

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

- **Nothing**. The budget comes in \$2,286 under the approved total. Prices, counts, tax and months match the source files, kiln-dependent work is correctly moved, and the postponed items are the smallest workable set, with reasons given.
- **Nothing** (counts). Prices, quantities, tax and months match the source files. Kiln-dependent work is moved correctly, the total is \$2,286 under the limit, the fewest dollars were deferred, and every required reason is given.
- **Nothing**. The budget comes in \$2,286 under the limit. Prices, quantities, tax and months match the source files, kiln-dependent work fits the new outage, and the smallest workable set of optional items was postponed, with reasons given.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The budget is ready to load: it totals \$509,214 against \$511,500 approved, with kiln-dependent work moved to the right months and formulas live. It defers only what is needed and gives clear reasons. Checking against the source files turned up no mistakes.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It moves every kiln-dependent job to a workable month, including the gas audit that fits only a narrow February window. | Every kiln-dependent item lands in the right month, including the first-quarter gas audit pulled forward to February, with traceable formulas behind each number. | It moves every kiln-dependent cost to the right month and proves the three deferred items are the smallest set that gets under budget. |
| What holds it back | The line detail tab is dense, and urgent actions such as ordering the converter by February 20 sit only in row notes. | No short summary tells Rosemary and Donna which months changed or that the gas audit and converter order need action in February. | Actions with deadlines, such as the February gas audit and ordering the converter by February 20, sit in small timing notes and are easily missed. |
| Why this grade | Prices, counts, tax and months match the source files, and the total lands \$2,286 under the limit. It defers the smallest workable set of items, shows the alternatives tested, and keeps every number traceable. | Prices, tax, counts and months match the source files. The total is \$2,286 under the limit, using the smallest set of deferrals that works, and it proves the alternatives fail. Most professionals would slip somewhere. | The total is right and under the limit, formulas trace back to each item, and the hard timing traps were caught. Deferral reasons are ready for the plant manager. Most professionals would slip somewhere here. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The budget comes in under the approved total. Prices, tax, counts and months match the source files, kiln-dependent work is moved correctly, and only the minimum was deferred, with clear reasons. Donna can load it as it is.
- **Nothing** (counts). The budget comes in under the approved total. Prices, tax, months and 2025 quantities match the source files, kiln-dependent work is correctly moved, and the fewest optional items were deferred, with reasons. It can be loaded as it is.
- **Nothing**. Quantities, prices, tax and months agree with the source files. Work affected by the kiln is correctly rescheduled, the total is under the limit, and the smallest workable set of optional items was deferred with reasons.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The budget is ready to load: \$509,214 against \$511,500 approved, with prices, tax and months matching the source files and live formulas. It moves only the three optional items needed, reschedules the kiln-dependent work correctly and explains each choice. No mistakes were found.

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
| What it does best | Every cost traces by live formula to the right price, count and month, and the deferral choice is proven to be the smallest that works. | Every cost lands in the right month after the outage move, and the smallest workable set of deferrals is proven with live formulas. | It moves every kiln-dependent job to the right month, including the gas audit into February, and defers the smallest workable set of items. |
| What holds it back | The line detail tab is long and dense, with many small waste rows and some notes that take effort to scan. | The line detail is dense, and the cover message is somewhat long for a simple budget hand-off. | The line detail is dense, with long timing notes and small print, so it takes effort to read on paper. |
| Why this grade | The budget lands under the limit, kiln-dependent work is correctly moved, including the easily missed February gas audit, and each deferral is justified with tested alternatives. The controller could load it as it stands. | The budget totals correctly, follows the controller's rules, and catches the hidden schedule traps, including the February gas audit. It defers no more than needed and warns of real deadlines. Finance could load it as is. | Prices, counts, tax and months match the source files, the total is under the limit, and formulas are live. It tests alternative deferrals and warns of deadlines that many professionals would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the full list independently from the calendar, price file, quote and ledger: \$552,349 unrounded against the \$552,346 shown (monthly rounding); every account total matches within a few dollars
- Recalculated the workbook in LibreOffice: no difference from the saved values; all 120 Upload month formulas point to the right account, month and full row range; every line's months add to its total
- Sales tax: 6.2% on vendor items, none on government fees or the conference estimate, as the memo requires
- Ledger counts: drums 3/4/3/4 solvent and 6/7/5/8 oily debris, 2 boxes each quarter, and cylinders 6/7/6/7 all match 2025; the one-time diesel cleanup is left out
- Title V fee: 2,318 tons x \$9.50 + \$1,000 = \$23,021, correct; CEMS monthly fee rises 3.5% from April, correct
- Kiln-dependent months: performance tests April, report May, Q1 gas audit February (after Feb 9, before Feb 23), sample line parts February and install March; all agree with the outage email, quote and PO file
- Deferral choice: tried every combination of the four movable Plant choice items; audit + camera + conference (\$43,132) is the smallest set that covers the \$40,846 overrun; pond study kept
- Alternatives shown on the Deferred tab (\$2,614, \$164, \$(11,617), \$1,325) all recompute correctly
- Dates in the message: 60 days before April 7 is Feb 6; 14 weeks from Feb 20 is May 29; 30-month tests due April 18; all correct
- Reason column is filled for both accounts more than \$5,000 over (6410 and 6470), and the \$32,603 and \$14,231 figures are right
- All three tabs are complete and the page images show no overlapping or cut-off text

Inspector 2:

- Rebuilt the whole budget independently from the calendar, price file, quote, ledger and memo: \$509,217 unrounded against \$509,214 in the file; every account and month matches to within rounding
- Recalculated the workbook in LibreOffice: all Upload values are unchanged, and the SUMIF ranges cover every Line detail row
- Checked quantities against the 2025 ledger: drums, boxes and cylinders match quarter by quarter, and the one-time August diesel cleanup is left out
- Checked tax: 6.2% on vendor lines, none on government fees or the travel estimate
- Checked the 3.5% CEMS fee increase from April and the Title V fee (2,318 tons x \$9.50 + \$1,000 = \$23,021): both right
- Checked kiln-dependent items against the Feb 23 to Mar 27 outage: tests in April, Q1 gas audit in February, sample line parts in February and installation in March; all right
- Tried the combinations of Plant choice items with the pond study kept: audit + camera + conference (\$43,132) is the smallest set that covers the \$40,846 overrun
- Checked the dates in the message: 60-day notice Feb 6, converter order by Feb 20 (14 weeks gives May 29), D/F and HCl due Apr 18, Title V renewal due Sep 15; all right
- Checked the over-\$5,000 reasons: only 6410 and 6470 need one, both are filled in, and the \$32,603 and \$14,231 figures are right
- Compared with the template: all headings, accounts and approved amounts are intact, and all three tabs are filled in with live formulas
- Looked at all four page images: nothing overlaps or is unreadable in a way that affects use

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The full list of 2026 items, with 6.2% tax on vendor services and materials only, comes to about \$552,349 against \$511,500 approved, so it is about \$40,849 over. Required and contracted items alone are about \$468,967.
   - The work **agrees**
2. The smallest set of deferrals that fits, with the pond study kept: EMS gap audit \$20,390, dust camera \$17,842 and conference \$4,900, total \$43,132. The 2026 plan is then about \$509,217, or \$2,283 under. Deferring the spare Hg converter (\$14,231) in place of the conference also fits (about \$499,886) but moves more than needed. The audit and the camera must both go in any set that fits.
   - The work **agrees**
3. With that set, account totals are about: 6410 \$88,942; 6415 \$151,650; 6420 \$13,853; 6430 \$41,949; 6440 \$13,598; 6450 \$27,521; 6460 \$56,435; 6470 \$31,764; 6480 \$78,641; 6490 \$4,864. Rounding differences of a few dollars are fine.
   - The work **agrees**
4. With that set, month totals are about: Jan \$15,797, Feb \$43,750, Mar \$24,189, Apr \$84,267, May \$61,616, Sep \$30,242, Oct \$30,453, Nov \$18,110, Dec \$16,914. June to August make up the remaining \$183,879 or so.
   - The work **agrees**
5. Outage moves: PM, D/F and HCl tests go from March to April 7-10, ahead of the 4/18/2026 30-month due date, with the protocol in January and the report in May. The Q1 gas audit goes from March 11 to February, after 2/9 (2 months from the 12/9 audit) and before kiln feed stops on 2/23. Sample line material lands in February (on site 2/16) and installation in March (3/9-13). The RATA stays in June with its report in July.
   - The work **agrees**
6. The April test campaign is \$51,750 before tax, about \$54,958 with tax: one mobilization 6,850, kiln PM 2 x 4,900, cooler PM 4,400, D/F 2 x 9,750, HCl 2 x 5,600. Two conditions come from raw mill on and raw mill off.
   - The work **agrees**
7. CEMS O&M is \$9,480.00 a month for Jan-Mar and \$9,811.80 for Apr-Dec before tax, about \$123,984 for the year with tax. The Title V fee is 2,318 tons x \$9.50 + \$1,000 = \$23,021 in July, with no tax.
   - The work **agrees**
8. Accounts more than \$5,000 over with that set: 6410 by about \$32,942, because the 30-month D/F and HCl tests were not in the 2025 base; and 6470 by about \$14,264, because of the spare Hg converter. The one-time August 2025 diesel cleanup is left out of 6440, which ends about \$23,402 under.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
