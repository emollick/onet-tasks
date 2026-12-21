# Evaluate jumbo mortgage rate futures for hedging

[All jobs](../../../README.md) › [Business and finance](../../README.md) › [Financial Quantitative Analysts](../README.md) › everyday assignment for O\*NET task 15986

> **O\*NET task:** Research new financial products or analytics to determine their usefulness.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Decide whether a newly launched futures contract on jumbo mortgage rates is a useful hedge for a lender's loan pipeline, and how much of it to use. |
|:---|:---|
| Employer (invented) | Alvarado Canyon Mortgage Company, San Diego, CA |
| To hand over | Word evaluation paper (up to four pages) and supporting Excel workbook |
| Time a person needs from scratch | **25 hours** (three estimates: 22, 25, 26) |
| Left for a person after the AI | **28 minutes**, so 98.1% of a person's time is saved (three judges: 27 minutes, 28 minutes, 35 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Priya Fields, Quantitative Analyst, Capital Markets Analytics  
> **From:** Keith Jensen  
> **Date:** Monday, August 10, 2026  
> **Re:** Evaluation of LFX Jumbo Mortgage Rate futures (JMR)
>
> Priya,
>
> As I move to Servicing this week, I am handing over the evaluation of the JMR contract. The data is complete, but I have not begun the analysis.
>
> We hedge our mandatory jumbo pipeline by selling UMBS 5.5 TBA. Jumbo rates have drifted away from conforming rates several times, and the hedge has not covered that. Lakeshore Futures Exchange launched a futures contract on jumbo lock rates in January. The Hedge Committee wishes to know whether it would be useful to us, and if so, how much of the hedge it should carry.
>
> Please prepare:
>
> 1. The evaluation paper required by Section 7 of the Hedge Policy, as a Word document of no more than four pages. It should give a clear recommendation under 7.4, and the position and trades that would follow at the August 7 pipeline.
> 2. The supporting workbook, in Excel, with working formulas wherever practical.
>
> The paper is for Madison Gutierrez, who chairs the Committee, and its members. They know the pipeline well, but most have never traded futures. Anita Webb will look closely at the cash requirement. Papers are circulated on Friday, August 14, for the meeting on Thursday, August 20.
>
> The following files are in the folder:
>
> - `LFX_JMR_product_guide.pdf`: the exchange's guide
> - `LFX_JMR_daily_settlements.csv`: every settlement from launch to August 7
> - `Jumbo_price_history.xlsx`: our daily prices since January 2025, with definitions
> - `Jumbo_pipeline_2026-08-07.xlsx`: loans, pull-through factors and the open hedge
> - `Hedge_Policy_CM-04_extract.docx`: the policy sections that apply
> - `JMR_clearing_terms_and_TBA_costs.eml`: Noah Peterson's note on costs, margin and account opening
>
> Thank you for taking this on.
>
> Keith Jensen

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Hedge\_Policy\_CM-04\_extract.docx](inputs/Hedge_Policy_CM-04_extract.docx) · Word document, 39 KB
- [JMR\_clearing\_terms\_and\_TBA\_costs.eml](inputs/JMR_clearing_terms_and_TBA_costs.eml) · email, 2 KB
- [Jumbo\_pipeline\_2026-08-07.xlsx](inputs/Jumbo_pipeline_2026-08-07.xlsx) · Excel workbook, 13 KB
- [Jumbo\_price\_history.xlsx](inputs/Jumbo_price_history.xlsx) · Excel workbook, 22 KB
- [LFX\_JMR\_daily\_settlements.csv](inputs/LFX_JMR_daily_settlements.csv) · CSV table, 49 KB
- [LFX\_JMR\_product\_guide.pdf](inputs/LFX_JMR_product_guide.pdf) · PDF, 46 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [JMR\_evaluation\_paper.docx](output/JMR_evaluation_paper.docx) · Word document, 152 KB
- [JMR\_evaluation\_workbook.xlsx](output/JMR_evaluation_workbook.xlsx) · Excel workbook, 198 KB

JMR\_evaluation\_paper.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="JMR_evaluation_paper.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="JMR_evaluation_paper.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Keith,
>
> The evaluation paper (four pages) and the supporting workbook are ready for circulation on Friday.
>
> **Recommendation: approve with limits under 7.4(b), with a maximum of 280 JMR contracts sold and UMBS 5.5 TBA for the rest.** That puts about two-fifths of the hedge in JMR.
>
> | | JMR as whole hedge (649 contracts) | Proposed (280 contracts) |
> |---|---|---|
> | A. R-squared, at least 0.80 | 0.89 | Tested on JMR itself |
> | B. Residual risk reduction, at least 15% | 38% | 30% |
> | C. Share of open interest, at most 10% | 22.5%, **fails** | 9.7% |
> | C. Days to close, at most 5 | 8.6, **fails** | 3.7 |
> | D. Extra cost per 100, at most 0.025 | 0.018 | 0.009 |
> | E. Cash, at most \$1,000,000 | \$1,648,460, **fails** | \$711,200 |
>
> - **Trades at August 7:** sell 280 September JMR and buy back \$24 million of TBA, which takes the TBA short from \$69 million to \$45 million. Hedged par is \$65.6 million.
> - **Timing:** these trades are illustrative. With no futures account yet, the earliest start is about the week of September 21, probably in the October contract.
>
> **Before it circulates**
> - **Anita:** Test E passes, but it covers only five days. A repeat of the ten-day fall in jumbo rates in January 2025 would need about \$1.1 million. The paper asks for that amount to be available for same-day wires. The files had no margin terms for our TBA trades, so the cash figures cover JMR only.
> - **Today's hedge:** with TBA alone, the measured ratios call for \$71 million to \$75 million sold, against \$69 million now. The desk should look at this whatever the Committee decides.
>
> **My judgments, for you to confirm or change**
> - The tests allow 288 contracts. I rounded down to 280 because open interest moves daily.
> - I chose December 17 for the review, before the market-maker program ends on December 31.
> - The \$800,000 cash reporting trigger and the leads and dates in Section 7 are proposals. Nobody named there has agreed to them.
> - The paper goes out under Priya's name, so she should read it first.
>
> Files are in output/:
> - JMR_evaluation_paper.docx
> - JMR_evaluation_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 28 minutes | 2 | 1 |
| Without it | 35 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **33 minutes**. The recommendation, test results and trades hold up. But the cash reserve the Committee would set aside falls about \$160,000 short of the event it is meant to cover, and the terms for raising the limit omit one test.
  - Raise the recommended \$1.1 million cash reserve to about \$1.26 million, covering the full early-2025 rate fall, everywhere it appears in the paper and workbook. (25 minutes)
  - Add to the conditions for a higher limit that daily trading volume must also grow, to at least 393 or 530 contracts. (8 minutes)
- **35 minutes** (counts). The recommendation, test results and trades are sound. But the cash reserve the committee would set aside is about \$160,000 short for the very event it is meant to cover, and one condition for raising the limit is missing.
  - Raise the recommended cash reserve from \$1.1 million to about \$1.26 million or more, covering the whole early-2025 rate fall, in the paper's cash section, conditions table and workbook. (25 minutes)
  - Add that daily trading volume must also grow, to at least 393 or 530 contracts, to the paper's conditions for raising the limit. (10 minutes)
- **40 minutes**. The recommendation, test results and trades are sound and match the source data. But the cash reserve advised would run short in the very episode it cites, and the conditions for raising the limit omit one required test.
  - Recalculate the cash reserve using January 2025's full rate fall to February 5, about \$1.26 million, and change the \$1.1 million advice throughout the paper and workbook. (30 minutes)
  - Add to the conditions for raising the limit that average daily trading must also reach at least 393 contracts, or 530 for the larger position. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The paper advises keeping \$1.1 million ready for a repeat of January 2025, but counts only ten business days of that fall. Rates kept falling until February 5, within the usual 38-day hold, so about \$1.26 million would be needed. *(reasoning or advice)*
2. The conditions for raising the limit to 393 contracts, or to 530, leave out daily trading volume. Today's volume allows only 379, so volume must also grow to at least 393 or 530, or the liquidity test fails. *(missing)*

Slips that would do no harm:

1. The workbook invites users to try other position sizes, but its summary always says 'Approve with limits'. Entering 350 contracts still shows approval while the open-interest test below it reads FAIL. The text is correct at the submitted 280. *(does not work)*
2. The paper says the workbook's index gives the source cell for each figure, but several are missing, including the 22.5% and 9.7% open-interest shares and the \$288,800 of cash room. The figures are correct and sit elsewhere in the workbook. *(missing)*

The verdict: The recommendation, test results and trades are correct, clearly explained and backed by a working spreadsheet. However, the suggested cash reserve is about \$160,000 too low for the episode it cites, and the conditions for raising the limit omit trading volume.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It runs every policy test correctly and turns the results into a clear, limited recommendation with exact trades that futures newcomers can follow. | It gives a clear, policy-based recommendation of at most 280 contracts, backed by correct tests, exact trades and a live, traceable workbook. | It applies every policy test correctly and turns the results into a clear 280-contract limit, exact trades and plain explanations for non-traders. |
| What holds it back | The suggested \$1.1 million cash reserve understates a repeat of January 2025, which would need about \$1.26 million over a normal holding period. | The recommended \$1.1 million cash reserve understates a repeat of January 2025, which would need about \$1.26 million over the usual holding period. | The suggested \$1.1 million cash reserve understates a January 2025 repeat, and the conditions for raising the limit omit trading volume. |
| Why this grade | I recomputed the main figures and they match. The decision, the 280-contract limit and the trades are sound and plainly explained. The cash reserve is too low and one growth condition is missing, but neither changes the decision. | Every required test, the position size and the trades are right and explained for non-traders within four pages. The cash reserve and the conditions for raising the limit need correcting, but the decision itself stands. | The recommendation, test results and trades are right and traceable to a live workbook, within four pages a newcomer can follow. The cash reserve and limit-raising slips need correcting but do not change the decision. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **27 minutes**. The recommendation, test results and trades are sound, and I reproduced the main figures. But the cash reserve falls short in the very episode it names, and the conditions for a larger position omit a policy limit.
  - Raise the recommended cash reserve from \$1.1 million to about \$1.3 million, covering the whole early-2025 rate fall, in the paper, workbook and cover message. (20 minutes)
  - Add the missing trading-volume condition for raising the maximum: average daily volume of at least 393 contracts, or 530 for the larger position. (7 minutes)
- **28 minutes** (counts). The recommendation, test results and trades are sound and clearly explained. But the cash reserve the treasurer would set aside falls short of the event it names, and the Committee would adopt incomplete conditions for a larger position.
  - Raise the recommended \$1.1 million cash reserve to about \$1.3 million, because the January 2025 fall lasted longer than the ten days counted; update the paper, workbook and cover note. (20 minutes)
  - Add the missing trading-volume condition for raising the maximum: average daily volume must reach at least 393 contracts, or 530 for the larger position. (8 minutes)
- **35 minutes**. The recommendation, test results and trades are sound. But the committee would set aside too little cash for the very event the paper names, and would approve conditions for a bigger position that omit one policy limit.
  - Raise the recommended \$1.1 million cash reserve to about \$1.26 million, covering the full January–February 2025 rate fall, in the paper, workbook and covering message. (25 minutes)
  - Add the missing trading-volume condition for raising the limit: average daily volume of at least 393 contracts for the first step, and 530 for the larger position. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The paper recommends keeping \$1.1 million ready for a repeat of January 2025, but counts only ten business days of that fall. Rates kept falling to February 5, within the usual 38-day hold, which would need about \$1.26 million. *(reasoning or advice)*
2. The conditions for raising the maximum to 393 contracts, or reaching 530, leave out trading volume. The policy's five-day exit rule caps the position at 379 today, so average daily volume must also rise to at least 393 or 530. *(missing)*

Slips that would do no harm:

1. The paper says the workbook's Paper\_map sheet gives the source cell for each figure. Several have no entry, including the 22.5% and 9.7% open-interest shares and the 1,270 review trigger. The figures themselves are correct and appear elsewhere in the workbook. *(wording)*

The verdict: The recommendation, test results, position and trades are correct, clearly explained and backed by a working workbook. Two points need fixing before the Committee relies on it: the suggested cash reserve is about \$159,000 short, and the conditions for a larger position omit trading volume.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It applies every policy test correctly and turns the results into a clear 280-contract limit, exact trades and a live, traceable workbook. | Applies every policy test correctly and turns the results into a clear, sized recommendation with exact trades that non-traders can follow. | It applies every policy test correctly, finds the real limit, and turns it into a clear capped position with exact trades and live formulas. |
| What holds it back | The \$1.1 million cash reserve understates a full repeat of January 2025, which would need about \$1.26 million over a normal holding period. | The \$1.1 million cash reserve understates a full repeat of January 2025, which would need about \$1.26 million over the usual holding period. | The recommended cash reserve stops at ten days of the January 2025 fall, and the conditions for raising the cap omit trading volume. |
| Why this grade | The recommendation, tests, position and trades are right and explained for people new to futures. The cash reserve is somewhat low and one condition for growth is missing, but neither changes the decision. | The recommendation, test results, trades and policy cash figure are right and traceable to live formulas. The stress reserve is somewhat low and one condition for growth is missing, but neither changes the decision. | The recommendation, test results, position and trades are right and explained for people new to futures. The cash reserve is somewhat low and one condition for growth is missing, but neither changes the decision being asked for. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 139 five-day windows from the CSV and price history under the 7.2(b) contract rule: JMR slope 4.945, R-squared 0.893, residual 0.213; TBA slope 1.149, R-squared 0.723, residual 0.343. All match.
- Refitted the 280-contract mix: residual 0.239, 30.3% reduction, TBA \$45.3 million. Matches. The best mix of 530 contracts with \$18.5 million TBA and the 127-contract minimum for Test B also match.
- Recomputed hedged par from the loan file: 48 loans, \$75,249,500 face, \$65,609,310 weighted; CA 73%, AZ 20%. Matches.
- Test C: 20-day average open interest 2,889.95 and volume 379; limits of 288 and 379 contracts; 8.6 and 3.7 days to close. Matches.
- Test D: average width 0.00775; costs 0.0583 and 0.0404; difference 0.0179; break-even width 0.0092. Matches.
- Test E: worst five-day rise 0.32; \$711,200 at 280 contracts and \$1,648,460 at 649. Matches.
- 7.2(e) regressions over 394 windows: 5.210 / 0.899 / 0.235 and 1.084 / 0.792 / 0.338. Matches.
- Two-week illustration, miss counts (21 and 9), worst misses, non-overlapping samples, half-sample ratios and one-day R-squared all reproduce.
- Ran the cash stress over longer periods inside the 38-day hold: the 15-business-day fall in LMJ30 is larger than the ten-day case the paper uses.
- Checked the conditions for raising the maximum against all Test C limits: the volume condition is missing.
- Workbook: formulas are live, there are no error values, and the settlement data match the CSV.
- Page images: four pages, chart and tables readable, nothing overlapping.

Inspector 2:

- Rebuilt hedged par from the lock report: 48 J30F mandatory loans, \$75,249,500 gross, \$65,609,310 after pull-through. Agrees.
- Rebuilt all 139 five-day windows under 7.2(b) from the settlement CSV and refitted the regressions: JMR R2 0.893, slope 4.945, residual 0.213; TBA 0.723, 1.149, 0.343. Agrees.
- Refitted the combined hedge at 280 contracts: residual 0.239, 30.3% reduction, TBA \$45.3 million. Agrees.
- Test C: 20-day average open interest 2,889.95 and volume 379; maxima 288 and 379. Agrees.
- Test D: average width 0.00775, JMR cost 0.0583, TBA 0.0404, difference 0.0179. Agrees.
- Test E: worst five-day rise 0.32 (March 24 to 31), \$2,540 per contract, \$711,200 at 280 and \$1,648,460 at 649. Agrees.
- 7.2(e) history: 394 windows, LMJ30 R2 0.899 and slope 5.210, TBA 0.792 and 1.084. Agrees.
- Two-week example, largest one-day wire, one-day R2, half-sample ratios, non-overlapping samples and miss counts recomputed. All agree.
- Checked the raise conditions in Section 8 against every part of Test C: the daily-volume condition is missing.
- Extended the cash stress beyond ten business days within the 38-day hold: the January 2025 fall needs \$1,258,600, more than the \$1.1 million recommended.
- Compared the workbook's JMR data sheet with the CSV: no differences. Recalculated the workbook in LibreOffice: no value changed.
- Checked the Word paper: four pages, opens with the recommendation, nothing unreadable or overlapping.
- Checked Paper\_map against the paper: several figures have no entry.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recommendation: approve with limits (policy 7.4(b)). JMR meets tests A, B and D. As the whole hedge it would need about 649 contracts, which fails C and E; capped at 288 contracts it meets both.
   - The work **agrees**
2. Hedged par is \$65.6 million (\$65,609,310): the 48 mandatory J30F loans (\$75,249,500 gross) times pull-through by stage and purpose, with closed unsold loans at 100%. Best-efforts loans are excluded.
   - The work **agrees**
3. Tests A and B, 139 overlapping 5-day windows within one contract month: JMR R-squared 0.893, hedge ratio 4.95, residual risk 0.213 per 100; UMBS 5.5 TBA R-squared 0.723, ratio 1.149, residual 0.343. JMR alone cuts residual risk by 37.8% (standard 15%).
   - The work **agrees**
4. Test C: 20-day average open interest is 2,890, so 10% caps the position at 288 contracts. Average volume of 379 allows 379 contracts over five days, so open interest binds. Full size would need open interest near 6,500.
   - The work **agrees**
5. Combined hedge at the cap: sell 288 JMR (September, JMRU26, or spread across eligible months) and hold about \$44.4 million short TBA (refitted ratio 0.677). Residual risk 0.237, or 31.0% below TBA alone, about \$155,000 against \$225,000 per one-standard-deviation week. From the current \$69.0 million short, buy back about \$24.5 million of UMBS 5.5.
   - The work **differs, and the work is right**: Uses 280, deliberately rounded down from 288; \$45 million TBA, \$24 million buyback and 30% reduction recompute correctly.
6. Test D: JMR costs about \$58.93 per contract (average width 0.00775 = \$38.75, half the roll width \$12.50, four sides of fees \$7.68), or 0.058 per 100 of hedged par. TBA costs 0.040. The excess of 0.018 is within the 0.025 limit.
   - The work **agrees**
7. Test E at 288 contracts: initial margin \$270,720 plus \$460,800 for the worst 5-day adverse move (futures up 0.32, March 24 to 31, 2026) is \$731,520, under \$1,000,000. At 649 contracts it would be about \$1.65 million and fail.
   - The work **agrees**
8. Index regression over the full history since January 2025 (394 windows, for information): LMJ30 R-squared 0.899 with residual 0.235, against TBA 0.792 with residual 0.338. Remaining risks include under seven months of futures history, the market maker program ending December 31, 2026, a national index against a mostly California pipeline, same-day cash calls, and no futures account yet (three to four weeks; risk system load September 12).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
