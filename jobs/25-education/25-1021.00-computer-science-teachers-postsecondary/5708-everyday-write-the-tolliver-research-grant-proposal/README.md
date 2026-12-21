# Write the Tolliver research grant proposal

[All jobs](../../../README.md) › [Education](../../README.md) › [Computer Science Teachers, Postsecondary](../README.md) › everyday assignment for O\*NET task 5708

> **O\*NET task:** Write grant proposals to procure external research funding.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a complete two-year foundation grant proposal for research on unreliable software tests, using pilot data and college rates, and fill in the funder's budget form. |
|:---|:---|
| Employer (invented) | Hallidie College, San Francisco, CA |
| To hand over | Grant proposal (Word) and completed budget form (Excel) |
| Time a person needs from scratch | **25 hours** (three estimates: 24, 25, 28) |
| Left for a person after the AI | **40 minutes**, so 97.3% of a person's time is saved (three judges: 40 minutes, 40 minutes, 40 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Victoria George, Chair, Computing and Information Science, Hallidie College  
> **To:** Gabriel Alvarez  
> **Date:** Monday, March 9, 2026  
> **Subject:** Tolliver proposal: full draft by Friday, March 20
>
> Gabriel,
>
> The dean has cleared us to go for the Tolliver Foundation's Small Colleges Computing Research award with your flaky-test project. You're PI. Please write the full proposal, ready to submit.
>
> I need two files by end of day Friday, March 20:
>
> 1. The proposal as one Word document: cover page, project summary, narrative, references, budget justification, in the order the foundation sets out and within its page limits.
> 2. The foundation's budget form, filled in, in Excel.
>
> Monique will append your CV, make the PDF and upload it, so leave that part to her. She needs the final by March 26. The deadline is April 2.
>
> Everything is in the folder:
>
> - the foundation's guidelines and blank budget form
> - your working notes, pilot data and reading list
> - Monique's budget rates, which include the cover page details
> - Willie's email on cloud costs
> - your CV, for the personnel section
>
> Keep the scope you set in your notes: two years, two students each year, 300 projects and then 100. Budget what that plan costs. Don't pad it up to the maximum.
>
> Two of the three reviewers are computer scientists, but maybe not testing people. The third is from another discipline. Write it so all three can follow it. Use the real pilot numbers, include a figure or table of them, and be plain about what the pilot doesn't show.
>
> I'll read it over that weekend and get back to you Monday.
>
> Victoria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Alvarez\_CV\_2026.docx](inputs/Alvarez_CV_2026.docx) · Word document, 37 KB
- [Alvarez\_working\_notes\_flaky\_tests.docx](inputs/Alvarez_working_notes_flaky_tests.docx) · Word document, 40 KB
- [HC\_Budget\_Rates\_SP-26-031.pdf](inputs/HC_Budget_Rates_SP-26-031.pdf) · PDF, 39 KB
- [RE\_cloud\_rates\_Tolliver\_budget.eml](inputs/RE_cloud_rates_Tolliver_budget.eml) · email, 2 KB
- [Tolliver\_SCCR\_2026\_Budget\_Form.xlsx](inputs/Tolliver_SCCR_2026_Budget_Form.xlsx) · Excel workbook, 8 KB
- [Tolliver\_SCCR\_2026\_Guidelines.pdf](inputs/Tolliver_SCCR_2026_Guidelines.pdf) · PDF, 43 KB
- [flaky\_pilot\_data.xlsx](inputs/flaky_pilot_data.xlsx) · Excel workbook, 429 KB
- [flaky\_tests.bib](inputs/flaky_tests.bib) · BIB file, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Tolliver\_Proposal\_Alvarez\_2026.docx](output/Tolliver_Proposal_Alvarez_2026.docx) · Word document, 205 KB
- [Tolliver\_SCCR\_2026\_Budget\_Form\_Hallidie.xlsx](output/Tolliver_SCCR_2026_Budget_Form_Hallidie.xlsx) · Excel workbook, 8 KB

Tolliver\_Proposal\_Alvarez\_2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Tolliver_Proposal_Alvarez_2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Tolliver_Proposal_Alvarez_2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Victoria,
>
> The full Tolliver proposal and the completed budget form are ready for you to read. The request is **\$137,131**, which is what the plan costs and is under the \$140,000 cap.
>
> | | Amount | Foundation rule |
> |---|---|---|
> | Year 1 / Year 2 | \$62,684 / \$74,447 | – |
> | PI pay, share of direct costs | 40.1% | 45% at most |
> | Undergraduates, share of direct costs | 49.1% | 40% at least |
> | Indirect costs | 12%, rounded down each year | 12% at most |
>
> The narrative is five pages, the budget justification two, and the summary 241 words. I checked page counts in LibreOffice, so Monique should confirm them in Word.
>
> **The pilot is weaker than its headline number.** Rerunning the top-ranked 20% of tests finds 84% of the flaky ones. But those tests take 26% of test running time, before setup is counted. The proposal says plainly that the pilot does not show we can meet the 80%-for-20% target.
>
> **Please check these before March 26:**
> 1. **A possible missing citation.** I recall a 2023 paper by Parry, Kapfhammer, Hilton and McMinn in *Empirical Software Engineering*, describing a method called CANNIER. It combines prediction with reruns to cut cost on Python projects. It isn't on the reading list and I couldn't look it up offline, so it isn't cited. A testing specialist would expect to see it. If it checks out, add it to "What is known" and say how our work differs: we update after each result and decide when to stop.
> 2. **The CV's margins.** Its top and bottom margins are 0.9 inch and the foundation requires one inch. It still fits two pages when corrected. Please tell Monique.
>
> **I added these details beyond the working notes:**
> - Success thresholds: rater agreement (kappa) of at least 0.7, and a clear gain over the best fixed ranking.
> - A tougher comparison ranking, weighted by running time.
> - The two students as the labelers, at about 210 hours each in Year 1.
> - Maintainer reports sent by April 30, 2028, so the 90 days end before the award does.
> - The first data release leaves out anything that identifies a project, because maintainers can't be contacted until the IRB approves.
> - Mentoring meetings through all ten summer weeks.
>
> **One question for you:** should we add a live test of the scheduler on the 100 held-out projects? The plan only replays stored logs, which is weakest for tests that fail because of the order they run in. The proposal admits this. A live test would add roughly \$140 at most, including indirect costs. I left it out to keep to the agreed scope, but I'd recommend it.
>
> Files are in output/:
> - Tolliver_Proposal_Alvarez_2026.docx
> - Tolliver_SCCR_2026_Budget_Form_Hallidie.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The proposal follows the foundation's order and page limits. The pilot figures I recalculated match the data, the budget follows the college's rates and matches the form, and the pilot's limits are stated plainly.
- **Nothing** (counts). The proposal follows the foundation's order, page limits and budget rules. Its pilot figures match the data where I recalculated them, the two files agree on costs, and it is frank about what the pilot cannot show.
- **Nothing**. Both files are complete and within the foundation's page, word and spending limits. The budget matches the college's rates, the main pilot figures match the data, and the pilot's limits are stated plainly.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The proposal and budget form are ready to submit: the figures match the pilot data and college rates, the two files agree, and every foundation limit is met. It explains the project plainly and is candid about what the pilot does not show.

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
| What it does best | It reports the real pilot numbers with unusually honest limits, including that setup cost could break the 20% target, and builds the plan around them. | It reports real pilot numbers correctly and says plainly what they do not prove, including that setup costs could sink the 20% target. | It reports the pilot honestly, showing that setup costs could sink the 20% target, then designs the research plan around that weakness. |
| What holds it back | The scheduler and evaluation paragraphs are dense, so the reviewer from another discipline will have to work to follow them. | The research plan is dense, and the scheduler and evaluation paragraphs will still be hard going for the reviewer from another discipline. | The research plan is dense in places, and the reviewer from another discipline will have to work through the scheduler and evaluation paragraphs. |
| Why this grade | Ready to submit: every required section is in order and within limits, the budget matches the form and the college's rates, and the pilot results are correct, clearly shown and candid about what they do not prove. | Both files are ready to submit. The page limits are met, the budget matches the form and the college's rates, and the pilot figures I recomputed were right. It is unusually candid and readable for a grant draft. | Both files are ready to submit. The budget matches the college's rates and the form, every page limit is met, and the pilot's limits are stated plainly. Most professors would leave more errors or gaps. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **40 minutes**. The budget, pilot figures and page limits hold up, and the plan is clear and candid. But its claim to be new overlooks a closely related study that an expert reviewer could know, and originality carries the most marks.
  - Look up the 2023 paper on combining prediction with reruns, cite it in the background section and reference list, and explain how this project differs from it. (40 minutes)
- **40 minutes** (counts). The budget, page limits and pilot results hold up, and the writing is clear. But the claim to be new overlooks a closely related study the author knew of, and originality carries the most weight in scoring.
  - Look up the 2023 CANNIER paper, cite it in the proposal, explain how this project differs, and soften the claim that no such study was found. (40 minutes)
- **40 minutes**. The budget, pilot figures and foundation rules all check out, and the proposal reads clearly. But its central claim to be new overlooks a closely related study the author knows of, which an expert reviewer could hold against it.
  - Look up the 2023 paper on combining prediction with reruns, cite it, and reword the claim of novelty to say how this project differs, keeping to five pages. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The proposal says no study treats finding flaky tests as a spending decision, but omits a 2023 paper that combines prediction with reruns to cut cost on Python projects. The author flagged it only in the message; the proposal should cite it and explain the difference. *(missing)*

The verdict: A clear, well-organized proposal with a correct budget, accurate pilot figures and honest limits, all within the foundation's rules. Its one real weakness is the claim to be new, which leaves out the closest earlier study and needs fixing before submission.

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
| What it does best | It reports the real pilot numbers correctly and says plainly that they do not yet show the 80%-for-20% target can be met. | Pilot figures and budget match the source files, and it says plainly that the pilot does not show the 80%-for-20% target can be met. | Pilot figures and budget match the source files, and the proposal says plainly that the pilot does not prove the 80%-for-20% target. |
| What holds it back | Its claim to novelty leaves out a closely related 2023 paper, which is flagged only in the cover message and not in the proposal. | The novelty claim leaves out a closely related 2023 paper on combining prediction with reruns, which is flagged only in the cover message. | The claim that no study treats detection as a spending decision omits a close 2023 paper, flagged only in the message. |
| Why this grade | The proposal follows the foundation's rules, the budget adds up and matches the form, and non-specialists can follow it. One related study is missing, but the author warned about it and it is quick to add. | It follows the funder's order and limits, the budget is correct, and non-specialists can follow it. One related study is missing from the proposal, but the author warned the chair and suggested a fix before the deadline. | Complete, within every limit, correctly budgeted, readable by outsiders and unusually honest about weak evidence. One important related paper is missing from the proposal, but the chair is told and the fix takes a few sentences before submission. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Budget rebuilt from the rates sheet, cloud email and notes: every line matches, including salary, fringe, wages, travel, compute, storage and indirect. Total is \$137,131 (\$62,684 + \$74,447).
- Budget form compared cell by cell with the blank: only input cells were filled, formulas are intact, and all five limit checks read OK. Form, justification, cover page and message agree.
- Sponsor rules: PI share 40.1%, undergraduate share 49.1%, indirect rounded down each year, publication charges \$1,000, grantee meeting \$1,500 a year. All comply, and no cost share is shown.
- Pilot figures recalculated from the raw data: 73 of 7,297 tests, 18 of 26 projects, cause counts, 62 of 73 agreement, kappa 0.79, median first failure at run 16, 61 by run 100, 68 by run 200. All match.
- Ranking replay recalculated: top 10% finds 46 (63%) at 15% of test time, and top 20% finds 61 (84%) at 26%. The 17% and 51% setup-cost figures and the 34% setup share also match.
- Resampling by project repeated: 0.6% to 1.4% prevalence and 75% to 90% for the replay, as stated. The three-to-four-point interval for 100 projects also holds.
- Format: letter size, one-inch margins, 11-point Calibri body, numbered pages. Cover is 1 page, summary 241 words, narrative 5 pages, justification 2 pages, and the title is 13 words.
- The seven narrative headings and the document order match the guidelines.
- All 16 references checked against the reading list and CV: authors, titles, pages and years match, and each is cited. The Gruber figures match the notes.
- Dates, names, college facts, PI history, student hours, labeling hours and the 90-day clock (April 30 to July 29, 2028) are consistent with the inputs.
- All page images and the figure viewed: plotted labels match the data, and nothing overlaps or is cut off.
- Message claims checked: the CV's top and bottom margins are 0.9 inch as stated, and the live-test estimate of about \$140 is right (20% of Year 2 compute plus indirect is about \$136).

Inspector 2:

- Rebuilt every budget line from the rates sheet, Willie's email, pilot data and notes: all entries match, total \$137,131 (\$62,684 + \$74,447)
- Checked the budget form against the blank: formulas intact, only yellow cells changed, all limit checks OK, and the form matches the justification line by line
- Recomputed the pilot results from the raw sheets: 73 of 7,297 flaky, 18 of 26 projects, cause counts, 62/73 agreement, kappa 0.793, median run 16, 61 by run 100. All match
- Replayed the ranking at 10% and 20%: 46 and 61 tests found, at 14.6% and 25.5% of test time. Matches the table, figure and text
- Recomputed setup share (34%), the 17% and 51% cost cases, and the bootstrap intervals (0.6-1.4%, 75-90%): all match
- Checked derived plan figures (840 flaky tests, about 70 qualifying projects, 210 labeling hours, 590 hours a year, July 29 clock end, one day of compute): all correct
- Checked format rules: title 13 words, summary 241 words, narrative 5 pages, justification 2 pages, 1-inch margins, 11 pt body, table text above 9 pt, pages numbered, seven headings in order
- Checked references against the .bib file and the CV, and names, titles and emails against the rates sheet: no errors
- Looked at all page images: nothing overlaps or is cut off, and the figure agrees with the data
- Confirmed the CV's top and bottom margins are 0.9 inch, as the message says
- Looked up the paper the message recalls: it exists (Parry, Kapfhammer, Hilton, McMinn, Empirical Software Engineering, 2023, DOI 10.1007/s10664-023-10307-w)

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Total requested is \$137,131: Year 1 \$62,684 and Year 2 \$74,447, under the \$140,000 maximum. Direct costs are \$55,968 + \$66,471 = \$122,439. Indirect at the sponsor's 12% cap, rounded down each year, is \$6,716 + \$7,976 = \$14,692 (the 41% federal rate does not apply).
   - The work **agrees**
2. PI compensation is \$49,053, 40.1% of direct (limit 45%). Summer salary \$13,596 / \$14,004 (\$118,800 base raised 3% once, then twice, divided by 9); course release \$9,400 / \$9,680; fringe at 8.6% on summer salary only, \$1,169 / \$1,204.
   - The work **agrees**
3. Undergraduate wages and fringe are \$27,582 / \$28,523. Term wages are 2 x 8 h x 30 wk (\$10,560 / \$10,920); summer wages 2 x 35 h x 10 wk (\$15,400 / \$15,925); fringe at 1.8% term and 9.3% summer (\$1,622 / \$1,678). With \$4,052 student travel the undergraduate share is 49.1% of direct (minimum 40%).
   - The work **agrees**
4. Travel is \$1,500 in Year 1 (grantee meeting) and \$8,003 in Year 2: grantee meeting \$1,500, PI conference \$2,451 (\$1,601 trip + \$850 registration), two students at \$2,026 each. Year 2 also has \$2,250 for 30 interviews at \$75 and \$1,000 for publication.
   - The work **agrees**
5. Computing is \$1,821 / \$607. Mean pilot suite time is 6.09 vCPU-minutes, so 300 and 100 projects x 1,000 runs x 1.15 overhead give about 35,022 and 11,674 vCPU-hours at \$0.052. Storage is \$900 / \$1,200 (3 TB and 4 TB x 12 months x \$25).
   - The work **agrees**
6. Pilot prevalence: 73 of 7,297 tests (1.0%) were flaky, in 18 of the 26 projects analyzed (27 recruited, P14 dropped). One project, P25, holds 20 of the 73. Causes: order dependency 36 (49%), async/timing 10, network 10, concurrency 5, randomness 4, date/time 4, resource leak 2, unclear 2. Raters agreed on 62 of 73 (85%), Cohen's kappa 0.79.
   - The work **agrees**
7. Reruns needed: 31 of 73 flaky tests (42%) had failed by run 10, 53 (73%) by run 50, 61 (84%) by run 100, and 8 first failed after run 150. 35 of 73 never failed in default order, including 30 of the 36 order-dependent ones.
   - The work **agrees**
8. Ranking replay: the top 10% of tests in each project held 46 of 73 flaky tests (63%) for 14.6% of test CPU time; the top 20% held 61 (84%) for 25.5%. This falls short of the main-study target (80% of flaky tests at 20% of CPU time), excludes setup time and the cost of exposing order-dependent tests, and does not test adaptive scheduling.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
