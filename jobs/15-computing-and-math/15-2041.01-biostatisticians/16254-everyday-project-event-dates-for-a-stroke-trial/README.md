# Project event dates for a stroke trial

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Biostatisticians](../README.md) › everyday assignment for O\*NET task 16254

> **O\*NET task:** Draw conclusions or make predictions, based on data summaries or statistical analyses.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Predict from blinded summary tables when a stroke trial will reach its interim and final event counts, and advise its steering committee on extending follow-up or enrolling more patients. |
|:---|:---|
| Employer (invented) | Crabtree Vascular Research Institute, Raleigh, NC |
| To hand over | Word memo and supporting Excel workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **29 minutes**, so 97% of a person's time is saved (three judges: 28 minutes, 29 minutes, 42 minutes) |
| Judges from other companies say | GPT-6.1 Terra: 65 minutes; DeepSeek V4.1 Flash: 75 minutes |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Marvin Ward, Director of Biostatistics  
> **To:** Leilani Fields  
> **Date:** Monday, March 9, 2026, 11:52 AM  
> **Subject:** TIDEWATER event projection for Thursday
>
> Leilani,
>
> Between meetings, so this is quick. The TIDEWATER steering committee meets Thursday and Carl Garcia needs a new event projection. Lawrence ran the blinded summary at the 28 February cut. It's attached with your October memo, section 9 of the protocol, and emails from Terry (sites, DSMB dates) and Vernon (award end, costs).
>
> Please send me two things by noon Wednesday:
>
> 1. A memo to Carl for the committee (Word, two to three pages). Use the October layout and method, so they can compare the two.
> 2. The workbook behind it (Excel), with your inputs, rates and monthly projection laid out so Lawrence can check it.
>
> The memo has to answer these:
>
> - When do we expect events 150 and 250, and how sure are we?
> - What moved since October, and why? Carl will have the old memo open.
> - Which DSMB date should we keep, 20 October or 8 December?
> - What are the chances of getting to 250 before the money runs out? I need that for four cases: 1,240 or 1,400 patients, each with and without the six-month extension.
> - If we do none of that and stop on 31 December 2027, about how many events will we have, and what does that do to our power?
>
> Then say which way you'd go. Beverly is taking this to the board in April and the numbers have to carry it. Carl is a neurologist and half the committee aren't statisticians, so put the answer first and keep the method at the back.
>
> Everything stays pooled and blinded. Nobody needs a hazard ratio guess.
>
> Thanks. I'm in budget review all afternoon.
>
> Marvin
>
> Attachments:
> - TIDEWATER_blinded_summary_28Feb2026.xlsx
> - TIDEWATER_event_projection_memo_14Oct2025.docx
> - TIDEWATER_protocol_v4.0_section9_excerpt.pdf
> - Email_Payne_enrollment_outlook_06Mar2026.eml
> - Email_Henderson_award_end_05Mar2026.eml

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Email\_Henderson\_award\_end\_05Mar2026.eml](inputs/Email_Henderson_award_end_05Mar2026.eml) · email, 2 KB
- [Email\_Payne\_enrollment\_outlook\_06Mar2026.eml](inputs/Email_Payne_enrollment_outlook_06Mar2026.eml) · email, 2 KB
- [TIDEWATER\_blinded\_summary\_28Feb2026.xlsx](inputs/TIDEWATER_blinded_summary_28Feb2026.xlsx) · Excel workbook, 18 KB
- [TIDEWATER\_event\_projection\_memo\_14Oct2025.docx](inputs/TIDEWATER_event_projection_memo_14Oct2025.docx) · Word document, 89 KB
- [TIDEWATER\_protocol\_v4.0\_section9\_excerpt.pdf](inputs/TIDEWATER_protocol_v4.0_section9_excerpt.pdf) · PDF, 45 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TIDEWATER\_event\_projection\_memo\_11Mar2026.docx](output/TIDEWATER_event_projection_memo_11Mar2026.docx) · Word document, 162 KB
- [TIDEWATER\_event\_projection\_workbook\_11Mar2026.xlsx](output/TIDEWATER_event_projection_workbook_11Mar2026.xlsx) · Excel workbook, 1.5 MB

TIDEWATER\_event\_projection\_memo\_11Mar2026.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TIDEWATER_event_projection_memo_11Mar2026.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TIDEWATER_event_projection_memo_11Mar2026.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Marvin,
>
> The memo to Carl (three pages, October layout) and the workbook for Lawrence are ready.
>
> **Answers**
> - **Event 150:** about 15 August 2026 (80% interval 8 July to 2 October).
> - **Event 250:** about 20 May 2028 (24 November 2027 to 24 January 2029). October said 25 December 2027.
> - **What moved:** nearly all of it is one planned change. We said we would switch to the observed event rate after month 12 once we had 20 confirmed events there. We have 22, and the rate is 0.44 per 100 person-months, not the protocol's 0.60. Enrollment and events to date are close to the October forecast.
> - **DSMB:** keep 8 December. There is an 89% chance of having 150 events in time, against 45% for 20 October.
> - **Stopping on 31 December 2027 at 1,240:** about 233 events, and power of about 77% instead of 80%.
>
> | Chance of reaching 250 | No extension | Six-month extension |
> |---|---|---|
> | 1,240 patients | 17% | 60% (\$640,000) |
> | 1,400 patients | 44% (\$832,000) | 89% (\$1,472,000) |
>
> **Which way I'd go:** request the extension, due 1 June, and stay at 1,240 for now. I'd look at 1,400 again in August; a vote by early September avoids an enrollment gap.
>
> **Before Beverly takes this to the board:** the extension greatly improves the odds of reaching 250, but it adds only about 2 points of power on average. The memo says so plainly, because someone on the board may ask.
>
> **Please check**
> 1. **Final significance level.** I assumed the final analysis uses all the remaining alpha if we stop short of 250. Protocol 9.3 could be read more strictly, which would make power at 233 events about 75%. Both are on the Power sheet.
> 2. **Combined cost.** The \$1,472,000 is Vernon's two figures added together. Following 160 more patients for six extra months may cost more, so please ask him.
> 3. **New sites.** I assumed each starts a month after activation at 1 to 1.5 patients a month. If they add no one, the dates move by only a few days.
> 4. **October comparison.** The October simulation files weren't in what I had, so I rebuilt that run. It matches the October median dates within three days.
> 5. **Your review.** The October memo said "reviewed by Marvin Ward". I left that off until you've read this one.
>
> The workbook's expected counts update if Lawrence changes an input. The intervals and chances don't: they come from the 5,000 simulated runs, and the program is on the Code sheet. All data are pooled and blinded. The 0.70 hazard ratio appears only as the protocol's design assumption for power.
>
> Leilani
>
> Files are in output/:
> - TIDEWATER_event_projection_memo_11Mar2026.docx
> - TIDEWATER_event_projection_workbook_11Mar2026.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 29 minutes | 1 | 2 |
| Without it | 25 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The dates, chances and recommendation hold up and every question is answered. But the board is told stopping early costs little, while the author's own workbook shows a bigger loss under the protocol's wording.
  - Tell the committee that the protocol's stricter rule gives lower power if the trial stops early (about 75%, or 66% in a low result), and soften "costs little power". (25 minutes)
- **25 minutes** (counts). The dates, chances and recommendations are sound and clearly explained. But the board will weigh \$640,000 partly on how much stopping early hurts, and the memo leaves out a less favorable figure its own workbook holds.
  - Tell the committee that a stricter reading of the protocol cuts power to about 75%, or 66% in a low result, and soften the claim that falling short costs little. (25 minutes)
- **25 minutes**. The dates, chances and recommendations hold up and answer every question asked. But the memo reassures the board about stopping early without mentioning its own workbook's less favorable figures, which follow from a plausible reading of the protocol.
  - Settle which reading of the protocol's final-test rule applies, then give the committee the stricter power figures (about 75%, or 66% in a low result) and soften "costs little power". (25 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The memo says stopping short of 250 events "costs little power" (77% at 233 events). Its own workbook shows a stricter reading of the trial protocol giving about 75%, and 66% in a low result. The committee is never told. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says every simulated case uses the same random draws, so rows can be compared. The slower-enrollment case and three of the "what moved" steps use different draws. Row comparisons mean nothing, though the overall dates and chances hold. *(fact or figure)*
2. The memo says "Finance expects to find money for only one" option. The source email says Beverly Hollis thinks they could find money for one, and that both would be a hard conversation with the board. *(fact or figure)*

The verdict: The memo answers every question clearly, and its dates, chances and recommendations hold up against the files. Its main fault is telling the board that stopping early costs little power, without disclosing the lower figures its own workbook calculates under a stricter reading of the protocol.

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
| What it does best | It traces the five-month delay to one cause, the lower event rate after month 12, and turns that into clear, costed advice. | It answers every question up front, traces the five-month slip to one changed event rate, and backs it with a workbook Lawrence can check. | It answers every question up front, and traces the five-month slip to one cause: the lower event rate after the first year. |
| What holds it back | It tells the board that falling short costs little power, without saying a stricter protocol reading in its own workbook gives lower figures. | It tells the committee that stopping short costs little power, without saying a stricter protocol reading gives 75%, or 66% in a low result. | It tells the committee that falling short costs little power, without disclosing the lower figures its own workbook shows under a stricter protocol reading. |
| Why this grade | Every question is answered up front, the October method is followed and the workbook can be checked line by line. The unmentioned lower power figure needs a sentence added, but dates, chances and advice hold. | Dates, odds, costs and advice are sound, clearly laid out and cross-checked in the workbook. The power figure for stopping early is somewhat rosy, and the stricter figure stays in the workbook, but the recommendations still hold. | Dates, odds, costs and advice are sound, cross-checked and easy for non-statisticians to follow. The undisclosed stricter power figure (about 75% rather than 77%) needs a sentence added, but it does not change the recommendation. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **28 minutes**. The dates, chances and recommendation are sound and well checked. But the memo tells the board that stopping short costs little power, without saying that a plausible reading of the protocol makes the loss noticeably larger.
  - Settle how the protocol sets the final significance level, then correct or qualify the memo's power figures and its claim that falling short of 250 costs little. (25 minutes)
  - Reword the funding sentence: neither option is budgeted, and Beverly only thinks money for one could be found. (3 minutes)
- **29 minutes** (counts). The dates, chances and recommendations are sound and well supported. But the board will weigh \$640,000 on a claim that falling short costs little, which depends on an undisclosed choice, and the funding outlook is overstated.
  - Settle how the protocol sets the final significance test if events fall short, then state in the memo the lower power and larger extension benefit under the stricter reading. (25 minutes)
  - Correct the sentence saying Finance expects to find money for one option; neither is budgeted, and Beverly only thinks one might be funded. (4 minutes)
- **42 minutes**. The dates, chances and recommendation are sound and well checked. But the board would be told that falling short costs little power without hearing that a stricter protocol reading gives a noticeably worse answer, and two statements are wrong.
  - Settle which reading of the protocol's final significance rule applies, then correct or qualify the memo's power figures and its claim that falling short of 250 costs little. (30 minutes)
  - Correct the row blaming a short delay on site changes: say enrollment slowed from about 29 to 26 a month, partly offset by the new sites. (8 minutes)
  - Reword the funding sentence: neither option is in the budget, and Beverly thinks money might be found for one. (4 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says falling short of 250 events costs little power and the extension adds about 2 points. On a stricter reading of the protocol, worked out in its own workbook, a low result gives 66%, not 74%, and the extension adds nearly 5. The memo never says so. *(missing)*

Slips that would do no harm:

1. The table of what moved since October blames a 3 to 4 day delay on one site closing and three opening. Those changes add patients. The delay comes from enrollment slowing from about 29 to 26 a month, which the memo never states. *(reasoning or advice)*
2. The memo says Finance expects to find money for only one option. The source email says neither is in the budget and that Beverly thinks money could be found for one, which is more tentative and not Finance's view. *(fact or figure)*

The verdict: The dates, chances and recommendations are sound, clearly put and backed by a checkable workbook. The main flaw is that the memo gives the board only the favorable power figures, though a stricter protocol reading makes stopping short costlier and the extension worth more.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It answers every question up front, and traces the five-month slip to one pre-announced change in the later event rate, backed by a checkable workbook. | It applies October's own 20-event rule, traces the five-month slip to that change, and backs every figure with a checkable workbook. | It answers every question up front and traces the five-month slip to the planned switch to the observed later event rate, with a checkable workbook. |
| What holds it back | The memo tells the board that falling short costs little power without saying a stricter protocol reading makes the loss clearly larger. | The memo tells the board that falling short costs little power without saying a stricter protocol reading gives noticeably lower power. | The memo says falling short costs little power without telling the committee that a stricter protocol reading gives noticeably lower power. |
| Why this grade | The dates, chances and recommendations are sound, clear and checked two ways. The power caveat is missing from the memo, but the cover note flags it to Marvin, who can add a sentence before it goes out. | Every question is answered up front, with sound dates, odds and a clear recommendation. The power claim is somewhat rosy, but the cover note flags the other reading to Marvin, and one added sentence would fix it. | Dates, chances and recommendations are sound, clearly set out and independently checked. The power caveat is missing from the memo, but the cover message flags it to the boss, and one added sentence fixes it. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reran the simulation on the Code sheet with Table 6: the 150th and 250th medians and 80% intervals, DSMB chances (45%, 89%) and four-case chances (17%, 60%, 44%, 89%) all reproduce to within a day or a rounding step
- Checked the workbook's source tables, rates, person-months, credited events and six-month enrollment averages against the blinded summary: they match
- Checked DSMB cut-off dates (11 Aug, 29 Sep), costs, award and extension dates, and site dates against the two emails: correct
- Recomputed power and final critical values with a bivariate normal: the memo's 77% at 233 is right only if all remaining alpha is spent; the stricter reading gives about 75% at 233 and about 66-67% at 213
- Weighted the workbook's own stricter power column by its simulated completions: 73.7% without the extension and 78.3% with it, a gain of 4.7 points, not 2
- Split bridge step 3 into pace change and site changes: the delay comes entirely from the slower pace at existing sites
- Reran the fixed late-rate sensitivity (0.35, 0.44, 0.55, 0.60): matches the Options sheet
- Recalculated the workbook in LibreOffice: no differences and no errors; expected counts respond when inputs are changed
- Viewed all three memo pages: readable, no overlaps, three pages as asked

Inspector 2:

- Recalculated the rates from Table 5: 1.61, 0.86 and 0.44 per 100 person-months, loss 0.44. All agree; the 20-event rule is met with 22 confirmed.
- Compared the Source and Enrollment sheets with the blinded summary cell by cell: no differences.
- Ran the program on the Code sheet with the stated seed: event counts match the Sims sheet in all 5,000 rows for all four cases. The dates, DSMB chances (45%, 89%) and chances of 250 (17%, 60%, 44%, 89%) also match.
- Reran the fixed-rate sensitivity (0.35, 0.442, 0.55, 0.60): matches the Options sheet to within 0.2 points.
- Checked the DSMB cut-offs: 70 days before 20 October and 8 December gives 11 August and 29 September. When the later date is missed, the median shortfall is 3 events, as the memo implies.
- Recalculated the workbook in LibreOffice: no formula errors, and all checks show OK.
- Recomputed power independently from the bivariate normal: 77.4% at 233 events if all remaining alpha is spent, 74.5% if alpha is spent at D/250. Both match the Power sheet.
- Reran the enrollment step of the bridge with the observed all-site pace (26.2 a month) before applying the site changes: the delay comes from the lower pace, not the site changes.
- Checked costs, deadlines, site dates and October figures against the emails, protocol and October memo: they agree, apart from the funding remark listed below.
- Looked at all three memo pages and the chart: readable, consistent with the tables, and within the three-page limit.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **GPT-6.1 Terra (OpenAI): 65 minutes**. The memo omits a material protocol-based power sensitivity, the workbook invites invalid simulation-row comparisons, and the funding statement overstates Finance’s position.
  - Resolve the final-analysis spending rule, show its effect on power, and update the memo’s and workbook’s power comparisons and conclusions. (45 minutes)
  - Correct the shared-draw claim, warn against row-by-row comparisons, and qualify small changes attributed to individual projection steps. (15 minutes)
  - Revise the funding statement to reflect Beverly’s view that one option might be affordable, while both would be a difficult board discussion. (5 minutes)
- **DeepSeek V4.1 Flash (DeepSeek): 75 minutes**. The dates, chances and costs are sound, but the power message relies on a reading of protocol 9.3 the protocol does not permit, Beverly's position is misquoted, and the workbook promises paired draws it does not have.
  - State power on the protocol's own rule: with the final level recalculated from the spending function at the actual event count, 233 events gives about 75% (not 77%) and the low case about 66% (not 74%). Rewrite the bottom line, the four-case power column, the "falling short costs little power" passage, the low-end and average-power sentences, and the "still a sound trial" judgement. (40 minutes)
  - Correct the money sentence: Vernon Henderson wrote that Beverly Hollis thinks they could find money for one and that both would be a hard conversation with the board, not that "Finance expects to find money for only one". (10 minutes)
  - Make the workbook's promise of a common set of random draws true or accurate (Sims note and Code docstring): rerun the slower case and the three bridge steps on the same draws, or say plainly which columns are paired, so Lawrence's row-by-row check is valid; the memo's dates and chances do not move. (25 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Rates at the 28 Feb 2026 cut: 120 events credited (111 confirmed + 0.9 x 10 pending). Pooled rates per 100 person-months are about 1.61 (months 0-3), 0.86 (months 3-12) and 0.44 (after month 12); loss 0.44. The observed rate after month 12 replaces the protocol's 0.60 because there are now 22 confirmed events there, past the 20 set in the October memo.
   - The work **agrees**
2. 150th event: median about 15 Aug 2026, 80% prediction interval about early July to end of September 2026. Barely moved from October's 4 Aug 2026.
   - The work **agrees**
3. 250th event with 1,240 patients: median about mid to late May 2028, 80% interval about late Nov 2027 to Jan/Feb 2029. October said 25 Dec 2027, so it is about 5 months later.
   - The work **agrees**
4. Why it moved: the lower rate after month 12 (0.44 against 0.60). Keeping 0.60 gives about late Nov 2027. Events so far are slightly ahead of October's projection (120 against 117) and enrollment slightly behind (955 against 964), so neither explains the slip.
   - The work **agrees**
5. DSMB date: keep 8 December 2026. Ten weeks before 20 October is 11 August, with only about a 45-50% chance of 150 events by then; ten weeks before 8 December is 29 September, about 90%.
   - The work **agrees**
6. Chance of 250 events in time: 1,240 patients by 31 Dec 2027 about 16%; 1,400 by 31 Dec 2027 about 45% (42-49%); 1,240 with the extension to 30 Jun 2028 about 60%; 1,400 with the extension about 90%. With 1,400 the median is about mid January 2028, roughly 4 months earlier.
   - The work **agrees**
7. Stopping on 31 Dec 2027 with 1,240 patients gives about 233 events (80% interval about 212 to 255). Power for a hazard ratio of 0.70 is about 77% against 80% at 250 (about 73% at 212 events).
   - The work **agrees**
8. Recommendation is a judgment. If only one is funded, the six-month extension (\$640,000) buys a better chance than 160 more patients (\$832,000), 60% against 45%, and its request is due 1 June 2026. The small loss of power from stopping on time should be weighed openly; doing both is the only option near 90%.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
