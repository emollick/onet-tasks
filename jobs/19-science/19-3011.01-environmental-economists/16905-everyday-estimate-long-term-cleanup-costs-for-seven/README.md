# Estimate long-term cleanup costs for seven sites

[All jobs](../../../README.md) › [Science](../../README.md) › [Environmental Economists](../README.md) › everyday assignment for O\*NET task 16905

> **O\*NET task:** Examine the exhaustibility of natural resources or the long-term costs of environmental rehabilitation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a live-formula workbook and short memo estimating what a gas utility will spend over 30 years and beyond to clean up and care for seven former gas plant sites. |
|:---|:---|
| Employer (invented) | Huron Straits Gas Company, Detroit, MI |
| To hand over | Excel cost estimate workbook and two-page Word memo |
| Time a person needs from scratch | **26 hours** (three estimates: 22, 26, 26) |
| Left for a person after the AI | **20 minutes**, so 98.7% of a person's time is saved (three judges: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **HURON STRAITS GAS COMPANY**  
> **MEMORANDUM**
>
> **To:** Minh Huang, Environmental Economist  
> **From:** Kathleen McCoy, Manager, Environmental Remediation  
> **cc:** Jason Montgomery, Danielle Boyd  
> **Date:** August 10, 2026  
> **Subject:** 2026 long-term cost estimate, former MGP sites
>
> Please prepare this year's long-term remediation cost estimate for our seven former gas plant sites, as of June 30, 2026. Terry Harrison needs it to review the environmental reserve for the September close.
>
> Last year's estimate came from Corrigan Hale, and all they gave us was a PDF. We are doing it ourselves from now on, so I need a workbook we can update next year by changing the inputs.
>
> Please send me two things by Wednesday, August 19:
>
> 1. **The estimate, as an Excel workbook with live formulas.** Include:
>    - the cost of each register line in mid-2026 dollars
>    - the year-by-year base schedule by site, EY2027 to EY2056
>    - low, base and high totals by site
>    - present value, with the rate sensitivity
>    - the cost beyond year 30
>    - the expected recovery from Lakeport
>    - the roll-forward from the 2025 estimate, by site
>
> 2. **A memo from me to Terry, in Word, two pages at most.** Tell him the number and the range, why it moved from last year, and what the 30-year cutoff leaves out. He knows accounting but not the sites. I will sign it.
>
> Follow ENV-214 Rev. 4. The beyond-year-30 figure is new in this revision, and Terry will ask which sites drive it.
>
> Attached:
>
> - ENV-214 Rev. 4
> - Jason's scope register, Rev 3, July 31
> - Danielle's notes from the July 22 site review
> - Cost index and Treasury rates
> - Project ledger, July 2025 to June 2026
> - The 2025 estimate as issued
>
> Jason has checked the register against the review notes, so use its dates and quantities as they stand.
>
> Kathleen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cost\_index\_and\_rates\_2026Q2.xlsx](inputs/Cost_index_and_rates_2026Q2.xlsx) · Excel workbook, 7 KB
- [ENV-214\_Long-term\_cost\_estimates\_Rev4.docx](inputs/ENV-214_Long-term_cost_estimates_Rev4.docx) · Word document, 38 KB
- [MGP\_2025\_estimate\_issued.pdf](inputs/MGP_2025_estimate_issued.pdf) · PDF, 14 KB
- [MGP\_project\_ledger\_Jul25-Jun26.csv](inputs/MGP_project_ledger_Jul25-Jun26.csv) · CSV table, 19 KB
- [MGP\_scope\_register\_2026-07-31.xlsx](inputs/MGP_scope_register_2026-07-31.xlsx) · Excel workbook, 14 KB
- [MGP\_site\_review\_notes\_2026-07-22.docx](inputs/MGP_site_review_notes_2026-07-22.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MGP\_2026\_cost\_estimate.xlsx](output/MGP_2026_cost_estimate.xlsx) · Excel workbook, 227 KB
- [MGP\_2026\_estimate\_memo\_to\_Controller.docx](output/MGP_2026_estimate_memo_to_Controller.docx) · Word document, 40 KB

MGP\_2026\_estimate\_memo\_to\_Controller.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="MGP_2026_estimate_memo_to_Controller.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="MGP_2026_estimate_memo_to_Controller.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Kathleen,
>
> The estimate workbook and your two-page memo to Terry are ready. The 30-year base is **\$54.6 million**, with a range of \$36.1 million to \$83.3 million. Last year's was \$52.6 million.
>
> | | Base | Nominal rate 1 pt lower | Nominal rate 1 pt higher |
> |---|---|---|---|
> | Present value, 30 years | \$44.9M | \$48.5M | \$41.9M |
> | Beyond year 30, present value (not added) | \$6.8M | \$13.4M | \$4.1M |
>
> - **Change from last year, up \$2.0 million:** spending took off \$5.4 million. Prices added \$1.7 million, the new thirtieth year \$0.7 million, and revisions \$4.9 million. Half of the revisions are Wyandotte's later shutdown.
> - **Beyond year 30:** Port Huron is \$2.7 million and Delray \$2.3 million, together 74% of the total. Most of Delray's share is the pumping behind the wall, counted at 30% probability.
> - **Lakeport recovery:** \$7.3 million on the base, shown separately and not netted.
>
> I used Jason's dates and quantities unchanged. The 2025 estimate, rebuilt line by line from the PDF, matches the issued site totals to within \$1. I also ran a mock 2027 update and the workbook's checks passed. I tested it in LibreOffice, not Excel. The yearly update steps are on the Notes sheet.
>
> **Please settle before you sign.** None of these is in the numbers or in the memo:
>
> 1. **Is Wyandotte's shutdown EY2036 or EY2037?** Recovery has actually fallen about 6.3% a year, not the 6.5% in the notes. At that rate EY2036 ends at about 4,126 gallons, just above the 4,100 trigger. One more year adds about \$0.5 million.
> 2. **Should non-routine O&M be added?** The ledger shows carbon changeouts and repairs billed on top of the monthly rates, and the register leaves them out. At last year's level that is about \$0.9 million over 30 years at Port Huron and \$0.2 million at Wyandotte. Contingency may cover part of it.
> 3. **Is Delray missing closeout costs?** None of the three alternatives has a well abandonment or closeout line, though ENV-214 includes closeout.
> 4. **Does the DEL-01 price cover what EGLE asked for?** It comes from a 2025 proposal, but EGLE's letter is dated June 2, 2026.
>
> Two things to know about the memo:
> - I dated it August 19; change that if you sign on another day.
> - It tells Terry that the \$342,000 Monroe retainage is in the estimate and has not been charged to 228.4. He should check that it isn't already recorded elsewhere.
>
> Files are in output/:
> - MGP_2026_cost_estimate.xlsx
> - MGP_2026_estimate_memo_to_Controller.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 2 | 1 |
| Without it | 35 minutes | 2 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The figures follow the company procedure, agree between memo and workbook, and everything requested is there. The loose wording on two sites and the order of next year's update steps would not change the reserve review.
- **Nothing** (the middle answer). I recalculated the main totals from the source files and they match. The memo fits two pages and answers every question asked. The loose wording and the update-step order change no figure or decision in this year's review.
- **Nothing**. I recalculated the costs, ranges and present values independently and they match. The two-page memo answers what was asked. The loose wording on Delray and Adrian, and the order of next year's update steps, change no figure or decision.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**
  - Rewrite the memo's Delray sentence to say about \$5 million comes from the unchosen cleanup method and about \$11 million from rough early cost estimates, which would remain after a choice. (10 minutes)
  - Reorder the yearly update steps on the Notes sheet so the first is saving the 2026 results and line costs as plain values, before changing the date, and match the Prior\_2025 instruction. (15 minutes)
- **35 minutes** (counts)
  - Reword the memo's Delray sentence to split the \$16.2 million: about \$5 million from the undecided cleanup method, about \$11 million from rough early cost estimates that would remain afterwards. (15 minutes)
  - Reorder the yearly steps on the Notes sheet so saving this year's results as plain values comes first, match the Prior\_2025 instruction, and test the order on a copy. (20 minutes)
- **35 minutes**
  - Reword the memo's Delray sentence to split the \$16.2 million: about \$5 million from the undecided cleanup method, about \$11 million from rough early cost estimates that remains after a choice. (15 minutes)
  - Rewrite the yearly update steps so the first is saving 2026 results and line costs as fixed values, before changing any date or probability, then check the order on a copy. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo says Delray adds \$16.2 million to the high case because no cleanup method has been chosen. That explains only about \$5 million. The other \$11 million is uncertainty in rough early cost estimates, which would remain after a choice. *(reasoning or advice)*
2. The yearly update steps change the valuation date before telling the user to copy this year's results forward. Those results are live formulas, so they turn into errors or wrong figures. The steps should say to save the 2026 values first. *(does not work)*

Slips that would do no harm:

1. The memo describes the other five sites' costs after year 30 as cap and cover inspections and repairs. It omits Adrian's recurring river bank repair, about \$0.25 million and the largest part of that site's figure. *(wording)*

The verdict: The estimate is sound: every total, present value, recovery and year-on-year change checks out, and the memo is clear and short. But it misexplains why Delray's high case is so high, and the workbook's update steps would overwrite figures needed next year.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | about the same | better |
| What it does best | Every headline figure recomputes exactly from the source files, and the change from last year is traced line by line to its causes. | Every headline figure recomputes exactly from the source files, and the workbook ties spending, revisions and beyond-year-30 costs together with working checks. | Every headline figure I recomputed from the source files matched, in a live workbook with cross-checks and a line-by-line explanation of the year's change. |
| What holds it back | The memo blames Delray's whole high-side gap on the unchosen remedy, and the yearly update steps would break the carried-forward figures if followed in order. | The memo blames Delray's whole \$16.2 million high-side gap on the unchosen remedy, when most of it is rough early pricing. | The memo blames Delray's whole high-side gap on the unchosen remedy, and the yearly update steps would break this year's figures before they are saved. |
| Why this grade | I recalculated the totals, range, present values and post-2056 costs, and all matched. The memo is short, clear and signable. One overstated explanation and one badly ordered update step are easy to fix and change no figure. | All requested numbers are right and follow company policy, and the two-page memo explains them plainly. One misattributed cause and a misordered update step need quick fixes, but most professionals would deliver less. | The numbers are right, everything requested is there, and the two-page memo answers the Controller's likely questions. One misattributed cause and a misordered update step need quick fixes, but most professionals would leave more to correct. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The figures are sound and follow the company's procedure. But the memo gives the Controller a wrong reason for the largest part of the range, and the update steps would trip up next year's user. Both are quick fixes.
  - Correct the memo's explanation of Delray's high figure: most of the gap is allowance for rough early cost estimates, and would remain even after a cleanup method is chosen. (10 minutes)
  - Rewrite the workbook's yearly update steps so this year's totals and line costs are saved as fixed values before the date is changed. (10 minutes)
- **20 minutes** (counts). The figures are right and match an independent recalculation. But the memo gives the Controller a wrong reason for the largest part of the range, and the update steps would spoil next year's comparison. Both are quick wording fixes.
  - In the memo, correct why Delray's high figure is \$16.2 million above base: about \$11.2 million is the allowance for rough early cost estimates, not the undecided cleanup method. (10 minutes)
  - Reorder the workbook's yearly update steps so this year's totals and line costs are saved as fixed values before the valuation date is changed. (10 minutes)
- **20 minutes**. The figures are sound, follow the company's procedure and cover everything asked. But the memo gives the Controller the wrong main reason for the largest uncertainty, and next year's update instructions fail if followed in order.
  - Correct the memo's explanation of Delray's high figure: most of the gap is allowance for rough early cost estimates, and would remain after a cleanup method is chosen. (12 minutes)
  - Reorder the workbook's yearly update steps so this year's totals and line costs are saved as fixed values before the date or price index is changed. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo blames Delray's \$16.2 million gap between base and high on no cleanup method being chosen. About \$11.2 million is the allowance for rough early cost estimates, which the memo never mentions and which would remain if full excavation were chosen. *(reasoning or advice)*
2. The workbook's yearly update steps change the date first, then tell the user to copy this year's totals and line costs. Those figures have already recalculated to errors or wrong amounts. The steps should say to save them first. *(does not work)*

Slips that would do no harm:

1. The memo describes the other five sites' \$1.8 million after year 30 as cap and cover inspections and repairs. About \$0.25 million is river bank repair at Adrian and \$0.4 million is covenant inspection at Monroe and Mount Clemens. The total is right. *(wording)*

The verdict: The estimate is sound: every total, range, present value and year-on-year change checks out, and the memo is clear and short. But it misexplains Delray's upside risk, and the workbook's update steps would overwrite figures needed next year.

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
| What it does best | Every headline figure checks out on independent recalculation, and the year-on-year change is traced line by line to its causes. | Every headline figure recomputes exactly from the register and procedure, including costs beyond year 30, with the year's change split by cause. | Every headline figure recomputes exactly from the register, in a live, self-checking workbook, with a roll-forward that explains each site's change. |
| What holds it back | The memo wrongly explains most of Delray's high-side gap, and next year's update steps would lose figures if followed in order. | The memo wrongly puts Delray's whole upside gap down to no cleanup method being chosen, when most of it is early-estimate uncertainty. | The memo wrongly blames Delray's whole high-side gap on the unchosen remedy, and the yearly update steps run in the wrong order. |
| Why this grade | The totals, present values and recovery are right, the workbook is live and self-checking, and useful questions are raised before signing. One misleading explanation and one badly ordered instruction are quick to fix. | The numbers are right, everything requested is there, and the manager gets sharp questions to settle before signing. One misleading explanation and badly ordered update steps need quick fixes, but most professionals would slip more. | All requested pieces are there and the totals are right. It raises useful questions before signature. One explanation of the range and the update instructions need correcting, but both are quick fixes and the estimate stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 55 register lines in Python from inputs/: low, base and high totals by site and in total (36.135 / 54.562 / 83.268M) match to the dollar.
- Recomputed present value and the beyond-year-30 figure at 4.9%, 3.9% and 5.9% nominal, with forever lines run out over 4,000 years: 44.93 / 48.49 / 41.89M and 6.81 / 13.41 / 4.09M all match, by site and by line.
- Summed account 228.4 in the ledger by site (total 5,371,122) and rebuilt the five roll-forward steps for each site: all match.
- Checked the Lakeport 30% share against quarterly ledger billings, and the 7.35M undiscounted, 5.65M present value and 0.82M beyond-year-30 figures: all match.
- Compared the workbook's 2025 line detail, issued site totals, index, rates and register with inputs/: no transcription errors found.
- Checked the Wyandotte decline (6.3% a year, 4,126 gal in EY2036), the Port Huron benzene trend (EY2061) and the non-routine O&M amounts given in the message: correct.
- Read the formulas and recalculated the workbook in LibreOffice: values are live, all checks read OK and there are no errors.
- Ran a mock 2027 update using prior-year values saved before changing anything: every check passed. Ran it again following the Notes steps in their written order: the prior-year figures were lost (see mistakes).
- Viewed both memo pages and the workbook page images: the memo fits two pages, is readable, and its tables match the workbook.
- Split the Delray base-to-high gap into remedy choice and cost range: the memo's stated cause explains less than a third of it (see mistakes).

Inspector 2:

- Rebuilt all 55 register lines in separate code. Base, low, high, PV at three rates, beyond-year-30 and the yearly schedule all match the workbook to the dollar (\$54.56M / \$36.13M / \$83.27M / PV \$44.93M / beyond \$6.81M).
- Compared the workbook's Register sheet with Jason's Rev 3, cell by cell: no differences.
- Rebuilt the roll-forward from the ledger (account 228.4, with reversals and accruals). All five steps match for every site.
- Checked the Lakeport recovery at 30%: \$7.35M undiscounted, \$5.65M PV and \$0.82M beyond year 30 all match.
- Checked the memo's dollar claims, the Delray alternatives, the dredging net effect and the Monroe and Mount Clemens splits. The amounts are right, but one stated cause is not (see mistakes).
- Checked the message's side points: 6.3% decline, 4,126 gal in EY2036, +\$0.5M for one more year, and non-routine O&M of \$0.9M and \$0.2M. All correct.
- Recalculated the workbook in LibreOffice: no errors, and all checks read OK.
- Ran a mock 2027 roll-over two ways. It works if this year's results are saved first. It fails if the Notes steps are followed in the order written.
- Looked at the memo page images and most of the workbook pages: the memo is two pages, both tables are readable, and nothing is missing from the brief's list.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 30-year base estimate (EY2027-EY2056, undiscounted mid-2026 dollars, contingency in, gross): \$54,561,904, about \$54.6M. By site: DEL 13,723,825; WYN 7,150,652; MON 1,469,903; PTH 24,498,711; MTC 6,341,734; ADR 902,554; LAP 474,524. Each line = qty x unit cost x 126.8 / basis-quarter composite x (1 + class contingency). Delray weighted 30/50/20 over A 13,393,100, B 10,777,573, C 17,947,316.
   - The work **agrees**
2. Range, simple sum of sites: low \$36,134,596, high \$83,267,664. Low by site: DEL 7,419,456 (uses B); WYN 3,965,626; MON 1,184,239; PTH 17,574,685; MTC 4,918,148; ADR 678,929; LAP 393,513. High: DEL 29,894,055 (uses C); WYN 13,690,823; MON 1,952,904; PTH 27,481,592; MTC 8,388,334; ADR 1,280,197; LAP 579,759. Low/high register dates plus class range applied to cost with contingency.
   - The work **agrees**
3. Present value of the 30-year base: \$44,931,659 at a real rate of 2.3415% (1.049/1.025 - 1), mid-year. With nominal 3.9%: \$48,487,979 (real 1.3659%). With nominal 5.9%: \$41,887,194 (real 3.3171%).
   - The work **agrees**
4. Present value of base costs after EY2056: \$6,814,426 at 4.9% nominal (\$13.41M at 3.9%, \$4.09M at 5.9%), not added to the 30-year figure. PTH 2,722,196 (of which 2.34M is dated work: pump-and-treat to EY2061, sampling to EY2066, a 2057 equipment replacement and closeout); DEL 2,304,573 (mostly alternative A's perpetual pumping; A unweighted is 6.48M); WYN 649,178; ADR 418,219; LAP 309,866; MTC 221,336; MON 189,058. Port Huron and Delray are about 74%.
   - The work **agrees**
5. Expected Lakeport recovery: 30% of Port Huron, \$7,349,613 on the 30-year undiscounted base, shown separately and not netted. 30% of Port Huron's post-year-30 present value is \$816,659.
   - The work **agrees**
6. EY2026 spending from the ledger, account 228.4 only, net of accruals and reversals: \$5,371,122.35. DEL 608,172.00; WYN 484,027.60; MON 3,248,331.25; PTH 646,770.50; MTC 285,921.00; ADR 26,440.00; LAP 71,460.00. Excludes 930.2 expense items and 143 reimbursements.
   - The work **agrees**
7. Roll-forward, total: prior 52,605,075; spending -5,371,122; price level (126.8/122.4) +1,697,953; added year EY2056 +749,398; scope and estimate revisions +4,880,601; current 54,561,904. Revisions by site: DEL 477,980; WYN 2,475,357; MON 722,956; PTH 17,188; MTC 1,207,987; ADR -2,852; LAP -18,017.
   - The work **agrees**
8. Main reasons for the revisions: Wyandotte product recovery now runs to EY2036 instead of EY2031 (about \$1.9M of O&M, disposal and sampling on lines WYN-01, 02 and 04, before the year's spending and added-year effects); Monroe excavation overrun, 21,350 vs 17,500 tons, including \$412,000 still to pay; Mount Clemens vapor mitigation (MTC-04 and 05, \$779,000) and larger source volume (\$535,000); Delray added RI (\$334,000) and the 5-point probability shift from A to C (about \$228,000). Port Huron's higher dredging price is nearly offset by contingency falling from 25% to 5% on award.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
