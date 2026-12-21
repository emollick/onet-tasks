# Analyze the 2025 water customer survey

[All jobs](../../../README.md) › [Science](../../README.md) › [Survey Researchers](../README.md) › everyday assignment for O\*NET task 7547

> **O\*NET task:** Analyze data from surveys, old records, or case studies, using statistical software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Run the weighted tables, trends and awareness model for a water district's household survey, and write a findings report that helps choose between two rebate outreach plans. |
|:---|:---|
| Employer (invented) | Guadalupe Basin Water District, San Jose, CA |
| To hand over | Excel table book (20 tables) and a Word findings report of up to four pages |
| Time a person needs from scratch | **30 hours** (three estimates: 30, 30, 32) |
| Left for a person after the AI | **15 minutes**, so 99.2% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 14 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ingrid Miller, Manager, Customer Research & Evaluation <imiller@guadalupebasinwater.org>  
> **To:** Carmen Kelly  
> **Cc:** Virginia Gilbert  
> **Date:** Monday, January 12, 2026  
> **Subject:** RCS 2025: tables and findings report, due Tuesday, January 20, noon
>
> Carmen,
>
> The 2025 Residential Customer Survey file is final. Please run the analysis and send me two things:
>
> 1. **RCS2025_tables.xlsx**: the full table book, Tables 1 to 20, as laid out in the tab and analysis plan. One table per sheet, with an index and a notes sheet that states the software, the variance method and the test you used.
> 2. **RCS2025_findings.docx**: a findings report of no more than four pages, charts included. It goes to Mark Barnes in Water Conservation Programs, and then into the committee packet. Mark is not a statistician. Write it so he can use it without calling you.
>
> The report must answer these, in this order:
>
> - Has awareness of the Landscape Rebate Program changed since 2022, and for whom?
> - How many households with yards have received a rebate, has that changed, and what stops the ones who know about it and haven't applied?
> - How many more say they are likely to apply in the next 12 months?
> - Is low awareness on the East Side about the East Side, or about who lives there?
> - Which of Mark's two outreach options do the data support, and how firmly? Take a position. Say what the survey can't tell him.
>
> Follow the plan's definitions and reporting conventions exactly. Every number in the report must match a table in the book, or be footnoted with how you got it. Check your 2022 figures against the published topline before you compute a single change. I will check them too.
>
> Put anything that isn't about the rebate program in one short paragraph at the end, and only if it is significant.
>
> Files attached: both data files, codebook with the 2022 crosswalk, annotated questionnaire, tab and analysis plan, methods note, 2022 topline.
>
> Ingrid

Files that came with it ([all of them as text](inputs-as-text.md)):

- [RCS2022\_final.csv](inputs/RCS2022_final.csv) · CSV table, 70 KB
- [RCS2022\_topline\_published.pdf](inputs/RCS2022_topline_published.pdf) · PDF, 47 KB
- [RCS2025\_final.csv](inputs/RCS2025_final.csv) · CSV table, 140 KB
- [RCS2025\_methods\_note.docx](inputs/RCS2025_methods_note.docx) · Word document, 38 KB
- [RCS2025\_questionnaire\_annotated.pdf](inputs/RCS2025_questionnaire_annotated.pdf) · PDF, 50 KB
- [RCS2025\_tab\_and\_analysis\_plan.docx](inputs/RCS2025_tab_and_analysis_plan.docx) · Word document, 39 KB
- [RCS\_codebook\_2025\_2022.xlsx](inputs/RCS_codebook_2025_2022.xlsx) · Excel workbook, 16 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RCS2025\_findings.docx](output/RCS2025_findings.docx) · Word document, 312 KB
- [RCS2025\_tables.xlsx](output/RCS2025_tables.xlsx) · Excel workbook, 123 KB

RCS2025\_findings.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RCS2025_findings.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RCS2025_findings.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Ingrid,
>
> The table book (Tables 1 to 20) and the four-page findings report for Mark are finished. Before computing any change I checked the 2022 figures: all 55 published percentages and their bases tie (sheet "2022 check").
>
> **What the report says, for households with yards**
> - **Awareness:** it rose from 39% to 53%. The rise is significant in English-speaking households and every zone but the East Side. It is not significant in Spanish- or Vietnamese-speaking households.
> - **Rebates received:** 8% have had one, up from 5%, or about 9,700 households. Up-front cost is the main reason people who know about it haven't applied (44%). Not knowing if they qualify (33%) and a complicated-looking application (28%) come next.
> - **Likely to apply:** your question assumes an increase, and there isn't one. It was 42% in 2022 and is 38% now, which is no significant change.
> - **East Side:** 40% are aware, against 54% to 59% elsewhere. The gap disappears once language, tenure, age, years at address and income are accounted for.
> - **Position:** Option B. It is firm that low awareness follows language, not zone. The survey did not test whether outreach will work, and the report says so.
>
> **Check these before it goes to Mark**
> 1. **Paper questionnaire:** it was new in 2025, and paper respondents were more aware. I re-weighted without them, and the awareness rise holds (+12 points). The rise in rebates received only just does (+2.5 points, p = 0.047). Both are footnoted.
> 2. **Rebate counts:** these are self-reported. I suggest comparing the 9,700 with program records before the committee sees it.
> 3. **Likely applicants as a count:** the fall from 49,900 to 42,000 households is significant (p = 0.038), though the percentage change is not. I followed the plan, which tests percentages, and footnoted the count.
> 4. **Rounding:** changes are calculated before rounding, so 5% to 8% is reported as 4 points.
>
> **Method and additions**
> - Tests are design-based, with zone as the stratum. The plan's z-test is used only for the 11 comparisons where a cell is exactly 0% or 100%. If you recheck with the z-test throughout, 57 of 1,885 column comparisons will differ, but none in Tables 18 or 19.
> - I added a Supplement sheet for the footnoted figures that are not in Tables 1 to 20.
> - Support for more rebate spending (57% support, 35% oppose, Table 17) is not in the report because none of your questions asked for it. The committee may want it.
>
> Files are in output/:
> - RCS2025_tables.xlsx
> - RCS2025_findings.docx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 15 minutes | 1 | 3 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers every question in order, takes a clear and cautious position, and the main figures matched the data when recomputed. The omitted under-35 rise shows in the chart just below, and the missing table letters change nothing.
- **Nothing** (counts). Key figures I recalculated match the survey data, all five questions are answered in order, and the recommendation is clear and careful. The omitted young-adult rise appears in the chart directly below; the missing table letters change nothing.
- **Nothing**. The main figures match the survey data, every question is answered in order, and the recommendation is clear and honest about its limits. The omitted young-adult rise appears in the chart beside the text and changes no decision.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The paragraph on whose awareness rose leaves out people aged 18–34. Their rise, from 15% to 35%, is significant and the largest of any group. It should be mentioned with a small-sample caution; the chart just below does show it. *(missing)*
2. In Table 7, the letters marking a significant difference are missing between households with and without yards (100% against 0%). The notes say these comparisons were tested. The result is true by definition, so no finding changes. *(missing)*

The verdict: The report answers every question in order, its main figures match the survey data, and it backs Option B with honest limits. The only faults are small: the text omits the rise among 18–34s, and one table lacks two significance marks.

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
| What it does best | It takes a clear position on Option B, separates what is firm from what is untested, and traces every number to a table or footnote. | It takes a clear position on Option B, backs it with sound modelling, and says plainly which parts are firm and which are unproven. | It backs Option B firmly, sizes both audiences side by side, and says plainly what the survey proves and what it cannot. |
| What holds it back | The text on whose awareness rose omits the 18–34 group's large increase, and the many dense footnotes may slow a lay reader. | The awareness paragraph leaves out the significant rise among people aged 18–34, and eighteen technical footnotes make the report dense for a non-statistician. | The text on whose awareness rose omits adults 18–34, the largest significant gain, and eighteen footnotes make it dense for a lay reader. |
| Why this grade | All five questions are answered in order with correct figures and a usable recommendation. It also checks whether the new paper questionnaire distorted the trends, which many professionals would miss. The slips found change no conclusion. | All twenty tables are there, the 2022 figures match the published results, and every question is answered in order. It tests whether the new paper questionnaire distorted the trends, which many professionals would miss. The slips change nothing. | Every question is answered in order within four pages, all 55 published 2022 figures were matched first, and the numbers trace to tables. It also tests the new paper questionnaire's effect, which many professionals would miss. The slips are harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Every question is answered in order with a clear, properly limited recommendation, and the main figures I recalculated from the survey data match. The wording gaps are small, mostly visible in the chart or tables, and change no decision.
- **Nothing** (the middle answer). The figures I recalculated match the survey data, every question is answered in order, and the recommendation is clear and suitably cautious. The known faults are small wording gaps; the chart shows most of the detail, and none changes the decision.
- **Nothing**. It answers every question in order, takes a clear and well-supported position, and the key awareness figures I recalculated from the 2025 data match. The remaining faults are small wording gaps that would not change Mark's decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Rewrite the section 1 paragraph using Table 19's ranges: changes well over 10 points could be missed, and Vietnamese-speaking households rose 13 points, like everyone overall, narrowly missing significance.
- **15 minutes** (counts). Rewrite the section 1 caution using Table 19: the survey could miss changes well over 10 points, and Vietnamese-speaking households' 13-point rise matched the overall rise, narrowly missing significance.
- **15 minutes**. Rewrite the caution in section 1 to say changes over 10 points could be missed, and that Vietnamese-speaking households rose 13 points, like everyone overall, narrowly missing significance.

### Confirmed mistakes

Mistakes that matter:

1. For groups with "no significant change", the report says the survey can miss a change of "several points". It could miss well over 10. Vietnamese-speaking households rose 13 points, as much as everyone overall, and only just missed significance; the text should say so. *(reasoning or advice)*

Slips that would do no harm:

1. The paragraph listing who became more aware leaves out people aged 18–34, whose 20-point rise was significant and the largest of any group. The chart below shows it with a small-sample caution, but the text never mentions it. *(missing)*
2. The last paragraph says the value-for-money rating fell "from 46% to 40%, down 5 points", which looks like a subtraction error. The figure is right before rounding (5.5 points), but nothing there explains that. *(wording)*
3. The table book's notes say all 11 comparisons involving 0% or 100% were tested with a backup method. Two of them, yard against no yard in Table 7, show no result. The note should say they were left untested because they are true by definition. *(fact or figure)*

The verdict: The figures are accurate, every question is answered in order, and the case for Spanish and Vietnamese outreach is sound and honest about its limits. Its one notable fault is understating how large a change the survey could miss in smaller groups, notably Vietnamese-speaking households.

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
| What it does best | It takes a clear position on Option B, backs it with correct design-based tests and models, and says plainly what the survey cannot show. | It takes a clear position on Option B, backs it with a model and household counts, and says honestly what the survey cannot show. | It answers every question in order, with a clear, well-supported choice of Option B and honest limits that trace back to the tables. |
| What holds it back | It understates how large a change the survey could miss in small groups, so the Vietnamese-speaking rise of 13 points goes unmentioned in the text. | It understates how large a change the survey could miss in small groups, so Mark may misread the 13-point Vietnamese-speaking rise as nothing. | It understates how large a change the survey could miss in small groups, especially the 13-point rise among Vietnamese-speaking households. |
| Why this grade | All five questions are answered in order within four pages, and the key figures I recomputed match the data. It catches the new paper questionnaire's effect, which many would miss. The wording slips don't change the recommendation. | All five questions are answered in order within four pages. Figures I recomputed matched, every 2022 figure ties, and the recommendation is sound. The wording slips are quick to fix and do not change the decision. | The awareness figures I recomputed match, the recommendation is sound, and it checks whether the new paper questionnaire distorted results, which many would miss. The understated uncertainty and small wording gaps do not change the decision. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The report calls it 'Firm' that the gap follows language, 'not zone'. The language half is firm. The 'not zone' half is only a failure to find a zone effect, with a wide interval. The only caution is in footnote 8, which calls the possible zone effect 'modest'. The report also quotes the within-language comparison that supports its case and leaves out the one that points the other way.
  - Dropped: Adjusted gap is zero (odds ratio 0.99), and no zone effect appears within either language group. Footnote 8 states the uncertainty; S11 is non-significant and in the Supplement.
- The report advises leading the Spanish and Vietnamese outreach with 'who qualifies and how to apply' without saying that this rests almost entirely on answers from other households. Just above, it says the survey cannot tell why aware Spanish-speaking households have not applied. The advice should carry that caution.
  - Dropped: The Spanish-speaker gap is stated four lines above. Among the 58 Spanish and Vietnamese cases, 60% cite qualifying or complexity, so the advice holds.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed every percentage, base, effective base, suppression, asterisk and significance letter in Tables 1 to 17 from the 2025 file: all match, apart from four rows in Tables 14 that were spot-checked on totals only
- Recomputed the main rows of Tables 18 and 19 (both years, changes, p-values) with zone-stratified linearized variances: all match
- Checked the 2022 figures against the published topline: those I recomputed tie, and the count of 55 published percentages is right
- Refitted both awareness models in Table 20: odds ratios, intervals, p-values and adjusted percentages all match
- Re-raked the 2025 file: the full-sample raking reproduces WTHH, and the figures without paper questionnaires (S1 to S5) match, including p = 0.047 for rebates received
- Recomputed Supplement lines S6, S7, S9 to S14, S16 to S18 and household counts H1 to H12: all match
- Ran the fallback z-test on Tables 18 and 19: no change gains or loses significance, as the message says
- Traced the report's figures, footnotes and three charts to the table book: all agree
- Checked the report against the brief: four pages, questions in the order asked, a position taken, limits stated, and one closing paragraph on other topics
- Looked at all four report pages and sample table pages: readable, with no overlaps

Inspector 2:

- Recomputed every percentage, unweighted base, effective base and household base in Tables 1-17 from the 2025 file: all match.
- Recomputed the significance letters in Tables 1-17 with stratified linearized variances: all match apart from cells involving an exact 0%, where the book uses its stated z-test fallback. The total of 1,885 comparisons and the 11 fallback cases were confirmed.
- Recomputed the main Table 18 trends and all of Table 19 (changes, intervals, p-values): all match. Rechecking both tables with the z-test changes no significance result, as claimed.
- Refitted Models 1 and 2 and the adjusted percentages in Table 20: odds ratios, intervals, p-values and adjusted percentages match.
- Re-raked the 2025 file without paper cases: Supplement lines S1-S5 reproduce (awareness +12.4 points, participation +2.5 points with p = 0.047).
- Recomputed Supplement household counts H1-H12 and the shares S9-S14, S16 and S17: all match.
- Compared the 2022 check sheet with the published topline: the 55 percentages and bases agree.
- Checked skip patterns in the 2025 file and field dates in both files: consistent with the notes and the report.
- Looked at all four report pages: within the limit, questions in the order asked, charts readable and in line with the tables.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Awareness among yard households (Q4=1, Q7=1, code 9 excluded, weighted): 52.5% in 2025 (n=908) vs 39.4% in 2022 (n=729), up 13 points, significant (z about 4.7). All households: 41.8% vs 32.1%, up about 10 points, significant. The 2022 figures tie to the published topline (39%, 32%).
   - The work **agrees**
2. Who changed (yard households): English 50.0% to 65.0%, +15, significant; Spanish 19.1% to 21.1%, no significant change; Vietnamese 21.5% to 34.8%, +13 but just short of significance (z 1.95 linearized, 1.85 on effective bases); owners 46.0% to 60.0%, significant; renters 21.8% to 30.9%, not significant; East Side 31.3% to 39.5%, not significant, while the other three zones rose 13 to 16 points, all significant. Ages 18-34 have flagged bases (57 and 38).
   - The work **agrees**
3. Participation rate among all yard households: 8.1% in 2025 (n=896), about 9,700 households, vs 4.5% in 2022, up 3.6 points, significant (z 3.0 linearized, 2.5 on effective bases). Take-up among aware yard households: 15.6% vs 11.5%, no significant change, so the gain fits wider awareness rather than a proven rise in take-up.
   - The work **agrees**
4. Reasons for not applying, aware yard households that never applied (n=405): up-front cost 44%, don't know if qualify 33%, application looks complicated 28%, like yard as is 23%, no time 18%, need owner's permission 12% (63% among renters, n=42, flagged). Spanish column n=27 must be suppressed; Vietnamese n=31 flagged.
   - The work **agrees**
5. Likely to apply in 12 months (Q11=1 or 2, yard households without a rebate, n=815): 38.5%, about 42,000 households, of which very likely 16.5%, about 18,000; no significant change from 42.2% in 2022. Interest is about the same by language: English 38%, Spanish 40%, Vietnamese 42%. Stated intent far exceeds the roughly 9,700 households that have ever received a rebate.
   - The work **agrees**
6. Awareness models: East Side vs West Valley odds ratio is 0.46 (95% CI 0.31-0.68) with zone only (n=908; 39.5% vs 58.8%) and 0.99 (0.61-1.60, p about 0.95) in Model 2 (n=899). Model-adjusted awareness is 53% for both zones. Model 2 odds ratios: Spanish 0.14 (0.09-0.24), Vietnamese 0.29 (0.17-0.49), other language 0.55 (0.35-0.88), renters 0.42 (0.26-0.69). The East Side gap is explained by who lives there, mainly language and tenure.
   - The work **agrees**
7. Outreach: the data support Option B (in-language, all zones). Of about 23,500 Spanish- and Vietnamese-speaking yard households that are not aware, about half (11,800) live outside the East Side. About 16,600 unaware yard households are on the East Side, and 11,800 (71%) of them speak Spanish or Vietnamese, whom English mail would reach poorly. Limits: the survey did not test either campaign's effect or cost per application, intent is not behavior, about as many unaware yard households speak English (about 23,800), and renters need owners' permission.
   - The work **agrees**
8. Other significant changes: excellent/good rating for value 45.7% to 40.2% (-5.5 points, z -2.3); very concerned about water supply 49.6% to 33.0% (-17 points). Taste, reliability and bill clarity show no significant change. Q1 is not trended because the 2022 wording differed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
