# Derive a composite-swab positive rate estimator

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › everyday assignment for O\*NET task 8967

> **O\*NET task:** Examine theories, such as those of probability and inference, to discover mathematical bases for new or improved methods of obtaining and evaluating numerical data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out and document a statistically sound way to estimate Listeria swab positive rates from mixed-size composite tests, then restate last quarter's plant figures. |
|:---|:---|
| Employer (invented) | Elkhorn Crossing Foods, Inc., Omaha, NE |
| To hand over | Methods note in Word and a one-table Excel workbook |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 32) |
| Left for a person after the AI | **25 minutes**, so 98.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 21 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deborah Thompson <deborah.thompson@elkhorncrossingfoods.com>  
> **To:** Yuki Soto <yuki.soto@elkhorncrossingfoods.com>  
> **Cc:** Hannah Henderson; Mark Fox  
> **Date:** Monday, June 8, 2026, 8:47 AM  
> **Subject:** Listeria composites: we need a proper estimator (MN-031)
>
> Hi Yuki,
>
> Hope the weekend was good. The garden is winning at my house.
>
> You know how the environmental scorecard gets the swab positive rate by dividing positive composites by swabs? That was tolerable when everybody ran 5s. Now Marshall runs 10s and Grand Island runs 3s, and I don't think the plants can be compared that way. Also, Kearney had no positives and the draft shows 0.00% plus or minus 0.00%. Mark laughed at that, and fair enough.
>
> So please work out the theory and write it up as methods note MN-031, Word, in our usual layout (attached). It should have:
>
> - an estimator of the swab positive rate that handles mixed composite sizes and the lab's sensitivity and specificity, with the derivation, and what the current formula gets wrong
> - a 95% interval that still makes sense at zero or a handful of positives, with evidence that it covers at our plants' sample sizes
> - the composite size that buys the most precision per dollar, meaning the smallest cost times variance. Count the follow-up swabs a positive sets off. Mark wants a table for swab rates from 0.25% to 10%, sizes 1 to 10.
>
> Use Q4 as the worked example. Oh, and Hannah needs the Q4 numbers as an Excel table: same plant order as her draft plus the company line, old rate and interval next to new. She'll paste it into the scorecard going out on the 23rd.
>
> Take Roy's sensitivity and specificity as fixed, but do say how much it matters if they're a bit off.
>
> Attached: LIMS export, Hannah's draft, Mark's procedure (costs are in section 6), Roy's verification report, the layout page.
>
> Thursday the 18th would be great. Mark reads these, so keep the summary in plain words!
>
> Thanks so much,  
> Deborah

Files that came with it ([all of them as text](inputs-as-text.md)):

- [EMP\_LSPP\_Q4FY26\_export.csv](inputs/EMP_LSPP_Q4FY26_export.csv) · CSV table, 152 KB
- [EMP\_Scorecard\_Q4FY26\_draft.xlsx](inputs/EMP_Scorecard_Q4FY26_draft.xlsx) · Excel workbook, 8 KB
- [FS-EMP-204\_Rev6\_Listeria\_Zones2-3.docx](inputs/FS-EMP-204_Rev6_Listeria_Zones2-3.docx) · Word document, 39 KB
- [MV-2025-11\_Composite\_Verification.pdf](inputs/MV-2025-11_Composite_Verification.pdf) · PDF, 4 KB
- [Methods\_Note\_Layout.docx](inputs/Methods_Note_Layout.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MN-031\_Reading\_Copy.pdf](output/MN-031_Reading_Copy.pdf) · PDF, 702 KB
- [MN-031\_Swab\_Positive\_Rate\_from\_Composites.docx](output/MN-031_Swab_Positive_Rate_from_Composites.docx) · Word document, 164 KB
- [Q4FY26\_Swab\_Rates\_Old\_and\_New.xlsx](output/Q4FY26_Swab_Rates_Old_and_New.xlsx) · Excel workbook, 14 KB

MN-031\_Reading\_Copy.pdf (the first 1 of 9 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="MN-031_Reading_Copy.pdf, page 1" width="300"></a>

MN-031\_Swab\_Positive\_Rate\_from\_Composites.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="MN-031_Swab_Positive_Rate_from_Composites.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Deborah,
>
> MN-031 is ready as a Word draft in the usual layout (9 pages), along with Hannah's Excel table. I also made a PDF reading copy of the note.
>
> **Q4 results**
>
> | | Old rate | New rate | New 95% interval |
> |---|---|---|---|
> | Marshall | 5.59% | 7.95% | 5.94% to 10.56% |
> | Topeka | 5.89% | 6.86% | 4.74% to 9.58% |
> | Kearney | 0.00% | 0.00% | 0.00% to 0.57% |
> | Company | 2.32% | 2.80% | 2.35% to 3.41% |
>
> - **Ranking:** Marshall passes Topeka as the highest plant, though the two are too close to separate. They are still the only plants at or above 5%. The other five plants with positives are all near 1%, and their order is noise.
> - **Coverage:** The plant interval covers at least 95% at every plant's sample size, for true rates from 0% to 15%. The old one would cover only about 4% of the time for Marshall at a true rate of 8%. The company interval slips to 93% if every plant is down near 0.25%.
> - **Composite size, for Mark:** 10 is best at 1% or below, 5 or 6 near 3%, and 3 or 4 from 5% to 10%. For the same precision, Marshall's current sizes cost about 60% more than 3s would. Follow-ups were \$17,363 of its \$25,185 in Q4.
> - **Roy's numbers:** Specificity matters most at the low-rate plants. At the low end of what his data allow (98.2%), Grand Island drops from 1.25% to 0.77%. No plant crosses 5% either way.
>
> **Before you adopt it**
> 1. The method assumes positives are scattered at random among bags. If they cluster, true rates are higher, most of all at Marshall. Q4 data can't settle this; section 6 suggests a check.
> 2. Mark should confirm 5.0% is still the right action line. Under the old formula, a plant running 10s didn't reach it until a true rate of about 7%.
> 3. I cited the five published references from memory, so please have someone check them.
> 4. I couldn't open the note in Word here. I checked the stored equations another way, but please page through it once.
>
> **For Hannah:** her counts match the LIMS export. The new intervals are lopsided, so the plus-or-minus column should go. Replacement footnotes are under the table.
>
> The note is dated June 18 with Yuki as author.
>
> Files are in output/:
> - MN-031_Swab_Positive_Rate_from_Composites.docx
> - MN-031_Reading_Copy.pdf
> - Q4FY26_Swab_Rates_Old_and_New.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 2 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every part of the request is answered. Recalculating from the lab data reproduced all the plant rates, ranges and the cost table. Two small overstatements in supporting remarks change no reported figure or decision.
- **Nothing** (counts). Recalculating from the lab data reproduced the plant rates, ranges and composite-size table. Everything requested is there, with clear cautions. The two slightly overstated technical remarks change no figure or decision.
- **Nothing**. I recalculated the plant rates, ranges and composite-size table from the lab data and they match. Everything requested is there. The two small misstatements in the note change no figure, ranking or decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The note says the new estimate's average error never exceeded 0.06 percentage points at any plant. For Marshall at a true rate of 10% it is about 0.08. That is still tiny beside an interval several points wide. *(fact or figure)*
2. To justify an interval based only on the total number of positives, the note says the size weights are nearly equal at low rates. At very low rates they grow with composite size, roughly doubling at St. Joseph. The conclusion that little is lost still holds. *(reasoning or advice)*

The verdict: The new rates, intervals, coverage figures and composite-size cost table all hold up when recalculated, and the scorecard table is ready to paste. Only two supporting remarks in the note are slightly off, and neither changes a result or recommendation.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It derives a correct mixed-size estimator and an exact interval, then proves coverage at every plant's real sample sizes; the Q4 figures reproduce from the raw data. | Derives a correct mixed-size estimator and an exact interval, then proves and shows it covers at every plant's real sample size. | It derives a correct estimator and an exact interval, and shows the interval holds 95% coverage at every plant's real sample size. |
| What holds it back | It is dense for a food safety reader past the summary, and two small supporting claims about bias and size weights are slightly overstated. | It is dense for Mark, and two supporting remarks, on maximum bias and near-equal weights, are slightly overstated. | It is dense for a non-statistician after page one, and it slightly overstates how small the estimator's bias is. |
| Why this grade | Everything asked for is there and the key numbers recompute correctly. It also warns about clustered positives, rankings that are only noise and follow-up costs, which many experienced statisticians would miss. The known slips change nothing. | Everything asked for is there and the key numbers hold up. It also warns about clustering, tied rankings and the action line, which many professionals would miss. The two known slips change no decision. | Everything asked for is there, and the cost table I recomputed matched. The summary is plain, the spreadsheet is ready to paste, and the note warns about clustering and near-tied ranks. The known slips change no decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated every plant's new rate and interval, the company rate and the composite-size table from the source files, and they all match. Everything requested is there. The known slips are tiny or concern situations no plant is near.
- **Nothing** (the middle answer). I recalculated the plant rates, intervals and bag-size table from the raw data, and they match. Everything requested is there, and the main caveats are stated. The known slips affect remote cases or side remarks, not any decision.
- **Nothing**. Rates, intervals, plant coverage and the composite-size table all matched when recalculated from the lab data. Every part of the request is answered. The known slips concern remote cases or side remarks and change no reported number or decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Correct the printed likelihood code so sizes with no positives count properly when specificity is 1, test it on such cases and Q4, then update the Word note and PDF.
- **25 minutes** (counts). Correct the Appendix B code so sizes with no positives no longer break the calculation at specificity 1, test it on such cases and Q4, and update the Word note and PDF.
- **25 minutes**. Change the Appendix B likelihood line so sizes with no positives count as zero instead of causing an error, test it with specificity 1, and update the Word note and PDF.

### Confirmed mistakes

Mistakes that matter:

1. For very few positives in very many composites, the note says to rerun with specificity set to 1. Its printed code then wrongly returns a rate of 0.00% whenever some composite size had no positives, even though the plant had positives. *(does not work)*

Slips that would do no harm:

1. The note says composite sizes carry nearly equal weight at low rates, citing Grand Island. In fact weights become proportional to size as the rate nears zero. The conclusion that counting only total positives loses little still holds. *(reasoning or advice)*
2. The note says the new estimate's average error never exceeds 0.06 percentage points at any plant. For Marshall's composite sizes at a true rate of 10% it is about 0.08, still tiny beside the normal uncertainty. *(fact or figure)*

The verdict: The new rates, intervals, composite-size table and Excel sheet are correct and answer the request. The main fault is that the note's fallback for very rare positives makes its printed code report 0.00% wrongly; no Q4 figure is affected.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It derives a sound estimator and interval, proves and calculates coverage for every plant's real sample mix, and turns the results into plain advice. | Delivers a correct, fully derived estimator and exact interval, with coverage checked at every plant's real sample sizes and clear practical conclusions. | It derives a correct estimator and exact interval, proves and checks coverage at every plant's real sample size, and turns it into usable decisions. |
| What holds it back | The printed code gives a wrong 0.00% rate when someone follows the note's own advice to rerun with specificity set to 1. | The printed code gives a false 0.00% in the rare case where the note tells users to rerun with specificity set to 1. | The advised fallback for very few positives in very many composites makes the printed code return a false 0.00% rate. |
| Why this grade | Everything requested is here, usable and well checked: new rates, honest intervals, a cost table and the Excel sheet. The code fault affects only a rare case no plant is near, and the Q4 numbers stand. | The Q4 rates, intervals and cost table I recalculated all matched. Every request is answered, the summary is plain, and the main risk, clustering, is flagged. The code fault affects only a situation no plant is near. | Everything requested is there, the Q4 figures and cost table hold up, and the summary is plain. The one real fault sits in a rare case no plant is near. Most professionals would deliver less checking and less practical advice. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the Q4 counts from the LIMS export (type R, non-void): 1,104 composites, 5,701 swabs, 132 positives. Every plant and every cell of Table A1 matches.
- Recomputed all eight plant rates, exact intervals and the company line with my own code. All match Table 5 and the Excel table to two decimals (Marshall 7.95, 5.94 to 10.56; Kearney 0.00 to 0.57; company 2.80, 2.35 to 3.41).
- Checked the old rates, intervals and both rank columns in the Excel table. They are correct, the plant order matches Hannah's draft, and the Check sheet formulas are sound.
- Read through the algebra of equations 1 to 14, including the derivatives in (14). No errors found.
- Recomputed Table 2, and Table 3's best sizes, cost row and the ratio columns I printed. All match.
- Recomputed exact coverage at 1,501 rates for all plants, new and old intervals. Table 4 matches, including the minimum of 95.01% and 4.3% for Marshall under the old interval.
- Recomputed Table 6, the Marshall cost figures (\$25,185, \$17,363, 232 composites of 3, about \$15,900) and Table 7. All match.
- Checked the clustering figures, the 7.80% per-swab detection figure, the 736-composite threshold and the likelihood ratio p-values (0.50 and 0.98). All match.
- Simulated company-line coverage: about 95 to 96% in the four other cases tried and 93.6% at 0.25%, in line with the note.
- Recomputed the mid-P comparison: 4 to 8% narrower, lowest coverage 91.9% to 92.1% by plant, in line with the note's 92.0%.
- Computed the bias of the estimator at Marshall by full enumeration. It is slightly above the maximum the note claims.
- Ran the Appendix B code as printed: it reproduces the Grand Island result. Rerun with SP = 1, as section 6 advises, rate() fails when one size has no positives.
- Viewed the pages of the PDF reading copy: equations, tables and figure are legible. The equations are blank in the docx page images, but a simple test equation also came out blank in the converter here, and 14 native Word equations are stored in the file.
- Not checked: the 83.5% coverage quoted for the plus-or-minus 1.96 interval from equation 7.

Inspector 2:

- Rebuilt all counts from the LIMS export: 1,968 records, 1,118 routine, 14 void, 1,104 composites, 5,701 swabs, 132 positives. Plant-by-size table A1 matches exactly.
- Recomputed the new rates (maximum likelihood) and exact intervals with my own code: all eight plants and the company line match to the printed decimals.
- Re-derived equations 1 to 14, including the score, information, zero-positive rule and Se/Sp derivatives: correct.
- Recomputed Table 2 (old-formula bias and the true rate at which it shows 5%): matches.
- Recomputed Table 3 (cost times variance, best sizes, cost row) from the section 6 costs, with follow-ups counted: matches. Exact mean squared error picks the same best sizes.
- Computed exact coverage on the 1,501-point grid: Table 4 matches, lowest 95.01%. Old interval at Marshall at 8% is 4.3%.
- Simulated company interval coverage: about 94% at 0.25%, and 95% to 96% at 0.50%, 1.00%, 3.00% and the Q4 rates. Consistent with the note.
- Recomputed Tables 6 and 7, the \$25,185 and \$17,363 Marshall costs, 232 composites of 3, 485 follow-up sites and 20 due in June: all match.
- Checked the clustering figures, the 7.80% alternative, the likelihood ratio p-values (0.50 and 0.98) and the 736-composite limit: all match.
- Ran the Appendix B code on all eight plants: it reproduces the new columns of Table 5.
- Checked the workbook: plant order, company line, old and new columns, ranks and live Check sheet are correct and agree with the note.
- Read the PDF page images: equations are legible and nothing overlaps. Equations are blank in the docx page images, but the docx holds 14 native Word equations and the converter here also drops a plain test equation, so this is not counted as a fault.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Model: with per-swab rate p, a composite of k swabs tests positive with probability theta\_k = (1-Sp) + (Se+Sp-1)(1-(1-p)^k), with Se = 0.960 and Sp = 0.995 from the laboratory report. With mixed k the maximum likelihood estimate has no closed form and is the root of the score equation, set to 0 when the score at p = 0 is not positive. With a single k it is p = 1 - [(Se - y/n)/(Se+Sp-1)]^(1/k). Fisher information is the sum over composites of [(Se+Sp-1) k (1-p)^(k-1)]^2 / [theta\_k (1-theta\_k)].
   - The work **agrees**
2. Current formula: its expected value is sum(theta\_k)/sum(k), not p. It counts each positive composite as exactly one positive swab, so it runs low as p and k rise (for example at p = 7% with Marshall's sizes it averages about 5.1%). False positives push it slightly high at low rates, most at small k. Its interval also treats swabs as separate tests and has zero width at zero positives.
   - The work **agrees**
3. Data used: type R, non-void rows only: 1,104 composites, 132 positive, 5,701 swabs, matching the draft scorecard. The 850 type F rows and 14 voids are excluded.
   - The work **agrees**
4. New Q4 rates (maximum likelihood): Omaha 1.30%, Council Bluffs 1.36%, Grand Island 1.25%, Kearney 0.00%, Sioux Falls 1.20%, Marshall 7.95%, St. Joseph 0.95%, Topeka 6.86%. Old rates: 1.32, 1.39, 1.37, 0.00, 1.16, 5.59, 0.99, 5.89%. Marshall moves above Topeka as the highest plant.
   - The work **agrees**
5. 95% profile likelihood intervals: Omaha 0.66 to 2.20%, Council Bluffs 0.63 to 2.47%, Grand Island 0.33 to 2.89%, Kearney 0 to 0.35%, Sioux Falls 0.61 to 2.05%, Marshall 5.98 to 10.33%, St. Joseph 0.28 to 2.16%, Topeka 4.81 to 9.40%. Other sound intervals (score, exact) differ somewhat; for Kearney an exact upper limit is about 0.57% at 2.5% in the tail or 0.44% at 5%. Simulated coverage of the likelihood interval at the plants' designs is roughly 92 to 99% for rates from 0.2% to 7%, while the current interval falls as low as about 19% for Marshall's sizes at 7%.
   - The work **differs, and the work is right**: Uses exact intervals, slightly wider but sound; I reproduced them, and coverage checked at three plants stayed above 95%.
6. Company line, plant rates weighted by routine swabs as in procedure section 5.2: new 2.80% (standard error about 0.25 points, interval about 2.3 to 3.3%) against old 2.32% (1.92 to 2.71%). A single common rate fitted to all plants would give 2.51%, which is not the defined company line.
   - The work **agrees**
7. Best composite size, minimizing [31.00 + 4.80k + 35.80 k theta\_k] times theta\_k(1-theta\_k)/[(Se+Sp-1) k (1-p)^(k-1)]^2 over k = 1 to 10: 0.25%: 10, 0.5%: 10, 1%: 10, 1.5%: 8, 2%: 7, 3%: 5, 4%: 5, 5%: 4, 6%: 4, 8%: 3, 10%: 3. The curve is flat near the best size. At 8% a composite of 10 costs about 1.69 times as much as 3 for the same precision; at 0.5% a composite of 5 costs about 1.33 times as much as 10.
   - The work **agrees**
8. Sensitivity to laboratory values: specificity matters most at low-rate plants (Grand Island 1.40% at Sp = 0.999, 1.07% at Sp = 0.990), while sensitivity scales the high-rate plants (Marshall 8.48% at Se = 0.92, 7.71% at Se = 0.98).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
