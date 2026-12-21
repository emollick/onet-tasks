# Build the obligor risk rating model

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Risk Specialists](../README.md) › everyday assignment for O\*NET task 21613

> **O\*NET task:** Develop or implement risk-assessment models or methodologies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn an equipment lender's approved risk rating methodology into a working Excel model, grade 41 borrowers, set default and loss rates, and summarize expected loss for the credit committee. |
|:---|:---|
| Employer (invented) | Unaweep Equipment Finance, LLC, Grand Junction, CO |
| To hand over | Excel workbook (live rating model with printable committee summary) |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 24) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janice Fields <jfields@unaweepfinance.com>  
> **To:** Latoya Herrera <lherrera@unaweepfinance.com>  
> **Date:** Wednesday, February 11, 2026, 8:17 AM  
> **Subject:** the rating model, finally!
>
> Hi Latoya,
>
> Good news, committee signed off on the new risk rating methodology last month, so now it has to become an actual model. Could you build it in Excel and run the 12/31/25 book through it? It goes to credit committee Thursday the 19th, so I'd love to have it by end of day Tuesday the 17th.
>
> Attached:
> - the approved methodology (v1.0, please stick to it as written)
> - the scored book from Joshua, obligors and contracts
> - his financial spreads
> - the back-scored history, 2015 to 2024, for the PDs
> - Bobby's recovery log, for the LGDs
>
> What I need back is one workbook (.xlsx). Grade every obligor, set the PDs and LGDs, work out expected loss, and put a summary up front with the five things in section 9. Virginia will want to flip through the summary on paper, so please make that part print nicely.
>
> Oh, and Joshua will be pasting in the 3/31 book in April and running it himself. So live formulas please, with the weights, cut points and so on sitting somewhere he can find them and not buried in formulas. A few lines in there on how to refresh it would be lovely.
>
> The PD curve is your call. The history is thin at the top and it wobbles in the middle, you'll see. Smooth it however you think is sensible, and jot down what you did and why in the workbook, because Opal will ask.
>
> Speaking of Opal, the general reserve right now is a flat 1.75% of net investment. That's the one to put next to the grades 1 to 7 expected loss. We're not changing the reserve off this yet, she just wants to see how far apart they are.
>
> Thank you!! I owe you a Palisade peach pie, when it's peach season again.
>
> Janice

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Backscore\_Cohorts\_2015-2024.csv](inputs/Backscore_Cohorts_2015-2024.csv) · CSV table, 59 KB
- [Financial\_Spreads.xlsx](inputs/Financial_Spreads.xlsx) · Excel workbook, 21 KB
- [Recovery\_Log.xlsx](inputs/Recovery_Log.xlsx) · Excel workbook, 12 KB
- [Risk\_Rating\_Methodology\_v1.0.docx](inputs/Risk_Rating_Methodology_v1.0.docx) · Word document, 40 KB
- [Scored\_Book\_2025-12-31.xlsx](inputs/Scored_Book_2025-12-31.xlsx) · Excel workbook, 35 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Risk\_Rating\_Model\_2025-12-31.xlsx](output/Risk_Rating_Model_2025-12-31.xlsx) · Excel workbook, 386 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Janice,
>
> The rating model is ready: one Excel workbook with all 41 obligors graded and the 12/31/25 book run through it. I rebuilt the grades and expected loss separately as a check, and every obligor matched.
>
> **What it shows**
>
> | | Obligors | Exposure (EAD) | Expected loss (EL) |
> |---|---|---|---|
> | Grades 1 to 7 | 39 | \$33.05M | \$356,757 (1.08% of EAD) |
> | Grade 8, shown apart | 2 | \$1.59M | \$699,367 |
>
> - **Reserve:** For Opal, 1.75% of net investment on grades 1 to 7 is \$572,387, which is \$215,629 more than the expected loss. Expected loss covers 12 months only. If the reserve is meant to cover the life of the contracts, the real gap is smaller.
> - **Grade 7:** Four obligors make up 59% of the grades 1 to 7 expected loss. One of them, High Desert Flatbed (\$1.18M), was a B under the old ratings.
> - **Adjustments:** Nine obligors end up at a different grade than their score alone would give. The Summary lists each one with the reason.
>
> **PD curve:** I fitted one smooth curve to all ten years and applied the 0.25% floor. The PDs run from 0.25% at grade 1 to 16.83% at grade 7 and pass all three section 6 tests. The choice matters most at grade 7, where the observed rate was 22.22%. Using that instead raises expected loss to about \$424,000, still under the reserve. At the top of grade 7's plausible range (about 37%), expected loss would pass the reserve by about \$29,000. The reasoning is on the PD tab.
>
> **Questions before the 19th**
> 1. Were the two contract modifications made for credit reasons? The file gives dates only, so I assumed yes. That moves North Fork Orchard from 4 to 5. Orchard City Cider stays a 6 either way.
> 2. Who back-scored the 12/31/2024 history? 37 of the 39 current obligors in it carry exactly their 12/31/25 scores, so later information may have been used. I left that year in. Without it, expected loss is \$316,381.
>
> **For Joshua:** The refresh steps are on the Read Me tab, and the weights and cut points are on Inputs. I tested it with made-up books dated 3/31/26 and the results held. The Checks tab flags a bad paste. It needs Excel 2019 or later. I recalculated and print-checked it in LibreOffice, not Excel, so please look at the print preview before giving Virginia the three-page Summary.
>
> The file is `output/Risk_Rating_Model_2025-12-31.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | 30 minutes | 1 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated every grade, loss rate and expected loss from the source files and all matched. The summary prints cleanly. The two known faults touch only later quarters: one is cosmetic, the other is covered by the written refresh steps.
- **Nothing** (the middle answer). I regraded all 41 customers independently and every grade matched. The summary covers all five required items and prints cleanly. The two known faults affect only later quarters: one is cosmetic, the other needs columns pasted out of order, against instructions.
- **Nothing**. I recalculated all 41 grades and the expected losses independently and they matched. The summary prints cleanly and the judgment calls are explained. The two known faults leave December's figures untouched, and the refresh steps already require unchanged column order.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Extend the column check on the Checks tab to test the heading of every pasted column the model uses, then swap a few columns to confirm it fails.
- **30 minutes** (counts). Extend the column check on the Checks tab to compare every heading the model uses on each pasted tab, then test it by moving a few columns.
- **30 minutes**. Extend the column check on the Checks tab to test the heading of every pasted column the model uses, then swap some columns in a copy to confirm it warns.

**Confirmed mistakes**

Mistakes that matter:

1. The check that pasted columns are in the right places tests only some headings. If the late-payment count or owner-distribution columns moved in a later quarter, grades and expected loss would be wrong while the summary still said all checks passed. December's figures are unaffected. *(does not work)*

Slips that would do no harm:

1. Turning off the first-run-only table of old ratings, as the refresh steps instruct, leaves an empty dark blue bar across page 1 of the printed summary. The bar should disappear with the table. *(layout or craft)*

The verdict: The December grades, default rates, loss rates and expected loss are right, clearly explained and follow the approved method. The weak spot is future quarters: the check on pasted columns misses many of them, so a shifted column could give wrong results unnoticed.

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
| What it does best | Every grade follows the approved methodology exactly, and the default-rate curve is live, well explained and tested against alternatives. | Every one of the 41 grades matches an independent recalculation, and the default-rate curve is clearly explained, tested and shown against history. | Every one of the 41 grades follows the approved rules exactly, with live formulas and a three-page summary committee can read on paper. |
| What holds it back | The pasted-column check covers only some headings, so a moved late-payment or owner-distribution column could pass unnoticed in a later quarter. | The pasted-column check covers only some headings, so a moved column in a later quarter could give wrong grades while still showing OK. | The check on pasted columns tests only some headings, so a moved late-payment or distributions column could pass unnoticed in a later quarter. |
| Why this grade | My own recalculation matched all 41 grades. The summary prints cleanly and covers all five items, and it flags suspicious history data most would miss. The column-check gap matters only if a later file's layout changes. | December's grades are right, all five committee items print cleanly, and the model is live with settings in one place. It also flags suspect history data. The gap in one check matters only if later files change layout. | I recalculated all 41 grades independently and they matched. The default-rate curve is sensible and honestly explained, and the summary has all five required items. The flaws affect only future refreshes, and the instructions already say to keep column order. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. An independent rebuild matched every grade, loss rate and expected loss figure. The workbook follows the approved rules, updates itself when the data changes, prints cleanly, and states its assumptions and open questions openly.
- **Nothing** (counts). I rebuilt every grade, loss rate and expected loss from the source files and all matched. The approved rules are followed, formulas are live, the summary prints cleanly, and the judgment calls are clearly explained.
- **Nothing**. I recalculated every grade, loss rate and expected loss from the source files and all matched. The default rates pass the approved tests, the summary prints cleanly, and the assumptions and refresh steps are written down.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook grades all 41 customers correctly under the approved rules, and its loss rates, expected loss and reserve comparison hold up when recalculated. It refreshes with live formulas, prints cleanly and explains its default-rate choice openly; no real mistakes were found.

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
| What it does best | Every obligor is graded correctly under the approved rules, in a live, refreshable workbook with a well-reasoned default curve. | It grades all 41 obligors correctly under the approved rules, in a live workbook with a documented, self-solving default curve. | Applies the approved methodology exactly in live formulas, with a self-solving default curve, 28 data checks and clear reasons for every grade change. |
| What holds it back | It was never opened in Excel itself, and the curve sits below observed defaults at grade 7, where most of the loss falls. | It was never opened in Excel itself, so Janice must check the print layout, and some working tabs are dense. | It was never opened in Excel itself, and the long formulas and statistical notes may be hard for Joshua or Opal to follow. |
| Why this grade | My own regrading matched all 41 customers. The summary covers all five required items and prints cleanly, refresh steps and 28 checks help Joshua, and it flags suspicious history most analysts would miss. | My own recalculation matched every grade. All five committee items print on three clean pages, settings are easy to find, and it flags suspicious history and the unstated reasons for contract changes, which many professionals would miss. | Grades, loss rates and expected loss follow the approved rules with no significant error found. The summary prints cleanly, refresh steps are practical, and it spots suspicious 2024 history that most people would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 41 obligors in separate code from the inputs. Every score, score grade, final grade and EAD matched the workbook.
- Recomputed class LGDs from the 67 closed files. All matched, with no loss below zero and PK using the all-class 31.77% because only 2 files are closed.
- Recounted the 1,526 obligor-years and 34 defaults and re-fitted the logistic curve. PDs, the chi-square of 7.2 and the three section 6 tests matched.
- Checked the text claims on the PD tab: bend test p = 0.15, 37 of 39 repeated scores, 30 of 36 prior-year differences, cohort default rates, and EL of \$316,381 without 2024. All held.
- Recomputed EL on grades 1 to 7 (\$356,757), the reserve (\$572,387) and the gap (\$215,629). All matched. Grade 8 is kept apart at \$699,367.
- Compared the five data tabs with the input files cell by cell. No differences.
- Checked that formulas on Ratios, Grades, Contract EL and LGD are the same down every row. No breaks or typed-over cells found.
- Rolled the rating date to 3/31/26 in LibreOffice with the old-rating switch off. The model recalculated, the first-run table blanked and all checks passed.
- Added an extra yearly cohort, removed a modification date, and left a days-past-due cell blank. PDs re-solved, C-1354 went back to grade 4, and the blank was flagged.
- Viewed the three Summary pages. All five section 9 items are there, readable and match the figures; the message's figures agree with the workbook.

Inspector 2:

- Rebuilt all 41 obligors independently in Python (ratios, seven factor scores, score grade, notches, limits, default): every one matches the Grades tab.
- Recomputed EAD (\$34,639,412), group EAD, net investment and grade counts by grade: all match the Summary.
- Recomputed class LGDs from the recovery log, with the zero floor, paid-in-full files kept in, and PK using the all-class 31.77%: all match.
- Refitted the logistic PD curve: selected PDs run 0.25% to 16.83%, the weighted average is 2.237% against 2.228% observed, and all three section 6 tests pass.
- Recomputed expected loss: \$356,757 on grades 1 to 7 and \$699,367 on grade 8. The reserve is \$572,387 and the gap \$215,629. All match.
- Checked the PD tab and message claims: chi-square 7.2 (p = 0.20), bend p = 0.15, 37 of 39 repeated scores, 30 of 36 with different prior-year points, \$316,381 without the 2024 cohort, about \$424,000 with grade 7 at its observed rate, and a \$29,000 shortfall at the top of its range. All are correct.
- Compared the data tabs cell by cell with the four input sheets and the history CSV: the Obligors, Contracts, Spreads and Recovery Log tabs are identical, and the Backscore ID, score, grade and default columns match.
- Ran three randomised 3/31/26 books through the workbook in LibreOffice, with edge cases on dates, days past due, FICO, TNW and groups: no grade differed from my independent model, and the Checks tab flagged the bad data I planted.
- Reviewed the page images: the Summary prints on three clean landscape pages with all five section 9 items, and the old-rating table and the 6/7/8 and changed-grade lists are correct.
- Checked the Read Me refresh steps, the Inputs values against methodology v1.0, and the hidden rows and columns: consistent and usable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Exposure: 41 obligors, 210 contracts, total EAD \$34,639,412 (net investment \$34,299,681 + unfunded commitments - security deposits).
   - The work **agrees**
2. Final grades, obligors and EAD: G1 7 / \$7,799,915; G2 6 / \$5,567,167; G3 7 / \$6,860,505; G4 5 / \$3,051,436; G5 5 / \$3,053,503; G6 5 / \$3,360,926; G7 4 / \$3,359,148; G8 2 / \$1,586,813. Grade 6: Fourmile Siteworks, Fourmile Trucking, Whitewater Hill, Hubbard Canyon, Orchard City Cider. Grade 7: High Desert Flatbed, Parachute Vac, Escalante Freight, Mesa Lakes Timber. Grade 8: Piceance Pressure Pumping, Cameo Station Hotshot.
   - The work **agrees**
3. Final grade differs from score grade for 9 obligors: Monument Canyon 3 to 5 (stale statement plus company-prepared with Castle Draw group EAD \$1,424,093); Fourmile Siteworks 5 to 6 and Fourmile Trucking 5 to 6 (tax returns, group EAD \$1,182,534); Escalante 6 to 7 (stale); Battlement 3 to 4 (tax return, EAD over \$1mm); North Fork 4 to 5 (modified 5/15/2025); Whitewater Hill 5 to 6 (64 days past due); Piceance and Cameo Station 7 to 8 (default).
   - The work **agrees**
4. Observed default rates from 1,526 obligor-years and 34 defaults (2.23% overall): G1 0/130 = 0%; G2 2/253 = 0.79%; G3 3/372 = 0.81%; G4 8/368 = 2.17%; G5 4/271 = 1.48%; G6 9/96 = 9.38%; G7 8/36 = 22.22%.
   - The work **agrees**
5. Selected PDs are a judgment: strictly rising, none below 0.25%, and history-weighted average between 2.13% and 2.33%. One valid curve, a logistic fit on grade floored at 0.25%: 0.25%, 0.33%, 0.74%, 1.68%, 3.75%, 8.15%, 16.83% (average 2.24%). Pooling grades 4 and 5 and splitting them is also valid.
   - The work **agrees**
6. LGD by class, dollar-weighted with each contract floored at zero: yellow iron 19.1% (15 contracts), trucks and trailers 35.0% (18), shop 36.9% (10), oilfield 46.3% (11), agriculture 16.9% (11). Processing and packing has only 2 closed contracts, so it takes the all-class 31.8%.
   - The work **agrees**
7. Expected loss on grades 1 to 7 depends on the PD curve: \$356,769 with the logistic curve, about \$428,000 with pooled rates; most sensible curves fall roughly between \$330,000 and \$520,000. Grade 8 EL, shown separately, is \$699,367 whatever the curve.
   - The work **agrees**
8. General reserve on grades 1 to 7 is 1.75% x net investment of \$32,707,812 = \$572,387, which is higher than the modeled EL by about \$216,000 on the logistic curve.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
