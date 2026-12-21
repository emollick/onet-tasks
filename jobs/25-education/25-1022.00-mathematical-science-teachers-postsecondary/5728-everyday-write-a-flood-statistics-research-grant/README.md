# Write a flood statistics research grant proposal

[All jobs](../../../README.md) › [Education](../../README.md) › [Mathematical Science Teachers, Postsecondary](../README.md) › everyday assignment for O\*NET task 5728

> **O\*NET task:** Write grant proposals to procure external research funding.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a complete research grant proposal and two-year budget asking a water foundation to fund new statistical methods for estimating flood flows at 41 stream gauges. |
|:---|:---|
| Employer (invented) | Boylan Polytechnic University, Raleigh, NC |
| To hand over | Grant proposal (Word) and completed budget form (Excel) |
| Time a person needs from scratch | **26 hours** (three estimates: 25, 26, 28) |
| Left for a person after the AI | **45 minutes**, so 97.1% of a person's time is saved (three judges: 40 minutes, 45 minutes, 50 minutes) |
| Mistakes that matter | **2** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Frank Huang  
> **From:** Barbara Carpenter, Chair, Mathematics and Statistics  
> **Cc:** Elizabeth Lopez; Steven Chavez, Sponsored Programs  
> **Date:** 19 May 2026  
> **Re:** Full proposal to the Neuse-Pamlico Water Research Foundation, NPW-26-03
>
> Frank,
>
> The flood project is invited. You are PI, so you write it. I need the complete proposal by Friday 29 May. I will read it over the weekend, and Steven needs the final by 5 June to make the Foundation's 12 June deadline.
>
> Hand over two files:
>
> 1. **The proposal, one Word document.** Parts A to E of the RFP in order: project summary, narrative, references, data and code plan, budget justification. Finished text, inside the page limits, ready to submit.
> 2. **The budget, in Excel.** The Foundation's form, filled in for both years.
>
> Steven is handling the CVs, current and pending support, and the portal. Carol OBrien's letter is already in, so leave the attachments alone.
>
> The science and staffing are settled. Work from Elizabeth's notes of 12 May and don't reopen them. Pull the preliminary results from her pilot workbook. Donna Kowalski's invitation lists four points from the panel. The same people will score the full proposal, so make sure each one is answered.
>
> One of the three reviewers is a water manager, not a statistician. Write the need and the use of results for that person, and the methods for the other two.
>
> In the folder:
>
> - NPW-26-03_RFP.pdf
> - NPW-26-03_budget_form.xlsx
> - Kowalski_invitation_24Apr.eml
> - Planning_notes_12May.docx
> - pilot_results.xlsx
> - references.bib
> - Cooperative_support_letter.pdf
> - OSP_rates_FY27.xlsx
>
> Barbara

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cooperative\_support\_letter.pdf](inputs/Cooperative_support_letter.pdf) · PDF, 4 KB
- [Kowalski\_invitation\_24Apr.eml](inputs/Kowalski_invitation_24Apr.eml) · email, 2 KB
- [NPW-26-03\_RFP.pdf](inputs/NPW-26-03_RFP.pdf) · PDF, 7 KB
- [NPW-26-03\_budget\_form.xlsx](inputs/NPW-26-03_budget_form.xlsx) · Excel workbook, 7 KB
- [OSP\_rates\_FY27.xlsx](inputs/OSP_rates_FY27.xlsx) · Excel workbook, 6 KB
- [Planning\_notes\_12May.docx](inputs/Planning_notes_12May.docx) · Word document, 40 KB
- [pilot\_results.xlsx](inputs/pilot_results.xlsx) · Excel workbook, 35 KB
- [references.bib](inputs/references.bib) · BIB file, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Huang\_NPW-26-03\_budget.xlsx](output/Huang_NPW-26-03_budget.xlsx) · Excel workbook, 8 KB
- [Huang\_NPW-26-03\_proposal.docx](output/Huang_NPW-26-03_proposal.docx) · Word document, 189 KB

Huang\_NPW-26-03\_proposal.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Huang_NPW-26-03_proposal.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Huang_NPW-26-03_proposal.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Barbara,
>
> The proposal (Parts A to E) and the Foundation's budget form are ready for your weekend read. We request **\$146,248**: \$69,716 in Year 1 and \$76,532 in Year 2. Student support is 49% of direct costs, against the 25% minimum. Every part is inside its page limit, and the summary is 293 words.
>
> **The panel's four points**
>
> | Panel's question | Where it is answered |
> |---|---|
> | What we add to Bulletin 17C, and how we will know it is better | Need, Objective 3, Test 2 in Methods |
> | What drives the change, and what conditions the flows refer to | Methods, "What drives change" and "What the design flows refer to" |
> | Storms that hit most gauges at once | Methods, "Storms that hit many gauges at once" |
> | What students will do | Team and student roles |
>
> **What I added to the 12 May notes.** The model and pass marks are unchanged. Elizabeth should check these:
> - **Holdout test:** Our model sees each held-out year's rainfall and 17C does not. A specialist will notice, so we also report scores with rainfall averaged out.
> - **Distance:** In the pilot data, correlation between gauges barely falls with distance (0.50 for the nearest quarter of pairs, 0.47 for the farthest). I added a parameter to the storm-dependence model so it can fit that.
> - **Paving and rare floods:** Our model raises all four design flows by the same percentage, but Hollis (1975), whom we cite, found smaller effects on rarer floods. The proposal says so and explains how the test would show it.
> - **Missed coverage:** If the intervals miss the simulation pass mark, the table and web tool will state the coverage actually achieved.
>
> **To settle before Steven's 5 June date**
> 1. **Can the gauge peaks be published?** The data plan releases them under CC BY. Carol's letter clears only the catchment totals, so we need her written yes.
> 2. **What supports the \$1,200 a year for cloud computing?** The notes give 400 core-hours, which looks small for that sum. I described the rest as reruns and the untimed copula fits. Elizabeth should supply a provider rate.
> 3. **Are GitHub and Zenodo acceptable?** The RFP asks where we will deposit, and the notes name no service, so I chose these.
> 4. **Who hosts the web tool after August 2028?** The notes don't say. The proposal promises only that its source code will be archived.
>
> The web tool is finished the summer after the May 2028 workshop. The proposal therefore has the workshop teach the table and gather comments for the tool.
>
> I checked page counts in LibreOffice, not Word. The narrative has about half a page to spare, but please glance at the page breaks in Word.
>
> Frank
>
> Files are in output/:
> - Huang_NPW-26-03_proposal.docx
> - Huang_NPW-26-03_budget.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 45 minutes | 2 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The proposal is complete, inside every page limit, matches the agreed plan and pilot figures, and answers all four panel questions. The budget follows the Foundation's rules, adds up and agrees with the written justification.
- **Nothing** (counts). All required parts are there and within the page limits. The budget adds up and follows the funder's rules, the pilot figures I checked match the source data, and all four panel questions are answered.
- **Nothing**. Both files are complete and within the Foundation's page, word and budget limits. The figures I checked match the source files, all four panel questions are answered, and the budget adds up and agrees with the text.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: A complete proposal and budget, ready to submit. The figures match the source files, the \$146,248 request is the same throughout, page limits are met, and all four panel questions are answered with the pilot's weaknesses stated openly. No mistakes were found.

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
| What it does best | It answers all four panel points inside the narrative, with checkable tests, honest pilot limits and figures that match the source files. | It answers all four panel points inside the narrative, with checkable pass marks and honest limits, while staying readable for the water manager. | It answers all four panel points inside the narrative, with checkable pass marks, honest pilot limits and a budget that reconciles exactly. |
| What holds it back | The methods pages are dense and plainly laid out, so the water manager on the panel will find the middle hard going. | The methods pages are dense and plainly laid out, and half a page of allowed narrative space goes unused. | The methods pages are dense, and nothing flags for the chair the few choices added beyond the planning notes. |
| Why this grade | It is ready to submit: every part is present and within limits, the budget follows the rules and adds up, the reviewers' questions are answered directly, and it openly states what the pilot has not shown. | Both files are ready to submit. The budget follows every rule and matches the text, page limits are met, pilot figures match the source data, and each reviewer concern gets a specific, candid answer. | The proposal is ready to submit: every part is present and within page limits, figures match the source files, the budget follows the rules, and reviewers' questions are answered plainly. Most professionals would leave more gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The proposal is complete, within limits, adds up and answers the panel's four questions. But its key test could be passed through an unfair advantage, and one cost lacks the working the funder requires. Both are short fixes.
  - State in the objectives and the test section that the scores with rainfall averaged out decide whether the new method beats the current standard. (15 minutes)
  - Get a cloud provider's hourly price and estimate hours for reruns and the heavier model, then show how \$1,200 a year was reached in the justification and budget form. (25 minutes)
- **45 minutes** (counts). The proposal is complete, accurate, within limits and answers the panel. But its key test could be passed through an unfair advantage, and one budget line lacks the calculation the funder requires. Both are short fixes.
  - State in Objective 3 and Test 2 that the rainfall-averaged scores decide whether the new method beats the current standard, and get the co-investigator's agreement. (20 minutes)
  - Get a cloud provider's hourly price and estimate hours for reruns and the heavier model, then show how \$1,200 a year was reached in the justification and budget form. (25 minutes)
- **50 minutes**. The proposal is complete, within its limits and adds up. But its main test could be passed through an unfair advantage, on a point the reviewers raised, and one budget line lacks the calculation the funder requires.
  - State in the objective and the test section that the rainfall-averaged scores decide whether the new method beats the current standard, and get the co-investigator's agreement. (20 minutes)
  - Get a cloud provider's hourly price and estimated hours for reruns and the heavier model, then show how \$1,200 a year is reached in the justification and budget form. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The test against the current standard lets the new model see each test year's actual rainfall, which the standard does not use. Fairer rainfall-averaged scores are promised, but the proposal never says they decide success, so the model could pass on that advantage alone. *(reasoning or advice)*
2. The \$1,200 a year for cloud computing is called only 'an annual allowance', with no price per hour or hours for reruns. The funder requires each budget line to show how its figure was reached. The cover message admits this gap. *(missing)*

The verdict: A complete, clearly written proposal with accurate pilot figures and a budget that adds up and follows the funder's rules. Two gaps need fixing: which score decides whether the method beats the current standard, and how the cloud computing cost was worked out.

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
| What it does best | It answers all four panel questions where they belong, with pilot figures and budget sums that match the source files. | Answers all four panel points inside the page limits, with correct pilot figures, a clean budget and frank statements of what is unproven. | It answers all four panel points inside the narrative, with candid limits, checkable pass marks and a budget that follows the funder's rules. |
| What holds it back | The pass mark against Bulletin 17C does not say the fairer rainfall-averaged scores decide success, so a specialist reviewer could call the test lopsided. | The pass mark against Bulletin 17C does not say the fairer rainfall-averaged scores decide success, so a specialist could challenge the main test. | The pass mark against Bulletin 17C never says whether the fairer rainfall-averaged scores decide success, so a specialist could question the key test. |
| Why this grade | A complete, nearly submittable proposal within the limits, with correct numbers and honest statements of what is unproven. The rainfall advantage is disclosed and the cloud cost flagged; each needs only a sentence or two to fix. | A complete, nearly submittable proposal with sound figures and a budget that adds up. Both confirmed faults come from the team's settled notes, were flagged to the chair, and need only a sentence or a price to fix. | A complete, nearly ready proposal within the limits, clear to a water manager and rigorous for specialists. Its two real gaps need a sentence each; the cover message flags the cloud cost and the rainfall advantage. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the budget from the OSP rates, planning notes and RFP rules: every line, subtotal, indirect base, the 15% cap and the totals (\$69,716, \$76,532, \$146,248) agree. Student share is 49.3%.
- Compared the submitted budget with the blank form cell by cell: all original form formulas and labels are intact, and only the entry cells and the three header lines were filled in.
- Recomputed the pilot figures from the workbook: 1,281 peaks; 19 of 41 and 10 of 26 gauges up 5 points or more; 9 of the 15 short gauges among the 19; at most 12 years by WY2007; growth range 0.7 to 16.6 points. All match.
- Recomputed the trend results: means 9.7% and 2.4% per decade, 8 of 10 and 4 of 16 significant, 1% flow 12% to 46% above the no-change fit, Upper Harrow interval 5,310 to 44,800 cfs. All match.
- Recomputed the simulation claims: error cut of 28% to 39%, coverage 86.5% to 87.9%, bias of 10% to 15% low. All match, and the Figure 1 points, bars and labels agree with the workbook.
- Recomputed storm dependence: mean Spearman correlation 0.49, nearest quarter 0.50, farthest quarter 0.47, and 24 of 26 gauges above their median in WY2017. All match.
- Checked the holdout and simulation arithmetic: 260 gauge-years, about 5 expected exceedances at 0.98, coverage standard error about 0.97 points with 500 networks, 75 rainfall years. All correct.
- Checked the model, priors, tests, pass marks, fallback, calendar, staffing and products against the 12 May notes: they are consistent, and additions are disclosed in the message.
- Checked facts and the quotation against the Cooperative's letter, and the parcel-data limits: accurate.
- Matched citations to the reference list: 15 works cited, the same 15 listed, with details agreeing with references.bib.
- Checked RFP format: headings in order, summary 293 words on 1 page, narrative 5 pages, data plan 1 page, justification 2 pages, 11-point body, 9-point tables, 1-inch margins. All within limits.
- Checked that the panel's four points are answered in the places the message names: all four are.
- Viewed page images 1 to 6, 8 and 10 and the budget sheet: no overlaps, cut-off text or unreadable equations.

Inspector 2:

- Rebuilt the whole budget from OSP rates, the RFP and the notes: every line, subtotal and indirect cost matches, as do the totals of \$69,716, \$76,532 and \$146,248. The form's formulas are intact.
- RFP budget rules: under \$150,000, one summer month per senior person, student support 49.3%, indirect 15% less tuition, New Bern in both years. All are met.
- Part E figures against the Excel form: all agree.
- Recomputed the pilot claims from the workbook: 1,281 peaks, 19/10/9 fast-changing gauges, trends of 9.7% and 2.4%, 8 of 10 and 4 of 16 significant, 12% to 46% higher flows, 28% to 39% error cut, coverage 86.5% to 87.9%. All are correct.
- Recomputed the storm-dependence figures: mean rank correlation 0.49, nearest quarter 0.50, farthest 0.47, and 24 of 26 gauges above median in WY2017. All are correct.
- Figure 1 points, bars and coverage labels against the Fits and Simulation sheets: they match and are legible.
- Model, covariates, design-flow definition, copula, fallback, simulation and holdout design against the 12 May notes: consistent. The additions are disclosed in the message.
- Equations (1) to (3), the simulation standard error (about 0.97 points) and the expected 0.98 exceedances (about 5 in 260): correct.
- Citations against references.bib: every work cited is listed, none is uncited, and the details match.
- Page limits, rendered: A is 1 page and under 300 words, B is 5 pages, D is 1 page, E is 2 pages. Margins are 1 inch and the headings are in RFP order.
- Facts and quotation from the Cooperative letter, dates, names and the four panel points: accurate, and each point is addressed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Total request is \$146,248, under the \$150,000 cap: Year 1 \$69,716 and Year 2 \$76,532 (a few dollars either way from rounding lines separately). The same total must appear in the summary, justification and form.
   - The work **agrees**
2. Total direct costs are \$61,718 in Year 1 and \$67,689 in Year 2 (\$129,407). Indirect is 15% of direct less tuition: \$7,998 and \$8,843. The \$3,400 workstation is supplies, not equipment, and the 41% federal rate does not apply.
   - The work **agrees**
3. Key lines, Year 1 / Year 2: Huang \$10,900 / \$11,227; Lopez \$9,200 / \$9,476; MS student \$15,300 / \$15,759; undergraduates (2 x 8 weeks x 30 h) \$7,680 / \$7,910; tuition \$8,400 / \$8,736; New Bern \$653 each year; Smithfield \$168 each year; conference \$0 / \$3,800; open-access fee \$0 / \$2,900; workshop \$0 / \$900.
   - The work **agrees**
4. Student support (stipends, wages, tuition) is \$63,785, or 49.3% of direct costs, against the 25% minimum.
   - The work **agrees**
5. Pilot fits: 12 of 26 gauges show a trend at the unadjusted 5% level, all upward. They include 8 of the 10 gauges where impervious cover rose 5 points or more from 2001 to 2021, and 4 of the other 16. At those 12, the 1% flow for 2024 conditions is 14% to 46% above the stationary estimate, median about 26%.
   - The work **differs, and the work is right**: Same counts (8 of 10, 4 of 16); its 12% to 46% range correctly describes the ten fast-paving gauges instead.
6. Pilot simulation: with 20-year records and a trend, pooling cuts RMSE of the 1% flow from 23.9% (single-site trend) to 15.0%; with 30 years, 20.5% to 13.3%. The stationary fit runs low when there is a trend (mean error -14.6% at 50 years, coverage 82.1%).
   - The work **agrees**
7. What the pilot has not shown: the pooled two-stage intervals cover only about 87% rather than 95%, which is the case for the fully Bayesian model. The simulation also treats gauges as independent, uses time rather than land cover, and makes no comparison with Bulletin 17C.
   - The work **agrees**
8. The panel's four points are answered in the narrative: gain over Bulletin 17C with holdout and simulation tests and pass marks; impervious cover and rainfall as drivers, with flows for current or stated land cover, never an extended trend; Student-t copula for shared storms (rank correlation 0.49) with a block-bootstrap fallback; specific student tasks each year.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
