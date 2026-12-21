# Revise a research note for journal resubmission

[All jobs](../../../README.md) › [Education](../../README.md) › [Business Teachers, Postsecondary](../README.md) › everyday assignment for O\*NET task 5681

> **O\*NET task:** Conduct research in a particular field of knowledge and publish findings in professional journals, books, or electronic media.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The study in this assignment and its results are invented. They are not evidence of anything.

| What was asked | Reanalyze survey and employment data on hotel work schedules, revise the research note as two peer reviewers asked, and write the point-by-point response. |
|:---|:---|
| Employer (invented) | Olmos Basin College of Hospitality, San Antonio, TX |
| To hand over | Revised manuscript and response to reviewers, two Word documents |
| Time a person needs from scratch | **22 hours** (three estimates: 20, 22, 24) |
| Left for a person after the AI | **57 minutes**, so 95.7% of a person's time is saved (three judges: 42 minutes, 57 minutes, 60 minutes) |
| Mistakes that matter | **4**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Beverly Garza  
> **To:** Wei Marshall  
> **Date:** Tuesday, September 15, 2026, 8:14 AM  
> **Subject:** Good news from HWR (and a favor)
>
> Morning Wei!
>
> You saw Regina Oliver's letter, I'm sure. Minor revision! I did a small dance in the hallway outside the teaching kitchen.
>
> Could you take the revision from here? Russell is on leave through December, so the reanalysis falls to you too. What I need is the two things we upload: the revised manuscript, finished and ready to go, and the response to reviewers. Both in Word, named the way their guidelines ask. If I could have them by Tuesday the 22nd I'll read them on the plane to Dallas, and that still gets us in by Friday the 25th.
>
> Everything should be in the folder: the letter, our May submission, their guidelines, Russell's data file with the codebook, his do-file, and the field log from last fall (that's where the invited and returned counts live). The do-file matches the tables we sent. Use whatever stats software you like, I don't mind which.
>
> A few thoughts, in no order. I'm not wedded to the title. If the supervisor support finding doesn't hold up once the hotels are clustered, then it doesn't, and we say so. I'd rather have a smaller paper that's right. On Reviewer 2's second wave of data: we can't. The hotel agreements ended in April and I'm not going back to 24 GMs. So a polite no, and own it in the limitations.
>
> Oh, and the practical implications bit was mine, written at 11 at night, and Reviewer 2 is correct about it. Please fix it without mercy.
>
> Coffee's on me when this is in.
>
> Beverly
>
> Beverly Garza, Ph.D.  
> Chair, Department of Business and Management  
> Olmos Basin College of Hospitality, San Antonio  
> beverly.garza@olmosbasin.edu

Files that came with it ([all of them as text](inputs-as-text.md)):

- [HWR-26-0147\_decision\_letter.eml](inputs/HWR-26-0147_decision_letter.eml) · email, 6 KB · marked "simulated" for this repository
- [HWR-26-0147\_manuscript.docx](inputs/HWR-26-0147_manuscript.docx) · Word document, 101 KB · marked "simulated" for this repository
- [HWR\_revision\_guidelines\_2026.pdf](inputs/HWR_revision_guidelines_2026.pdf) · PDF, 4 KB
- [codebook\_v4.xlsx](inputs/codebook_v4.xlsx) · Excel workbook, 7 KB
- [field\_log\_2025.xlsx](inputs/field_log_2025.xlsx) · Excel workbook, 9 KB
- [sched\_notice\_analytic\_v4.csv](inputs/sched_notice_analytic_v4.csv) · CSV table, 22 KB
- [turnover\_models\_v4.do](inputs/turnover_models_v4.do) · DO file, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HWR-26-0147.R1\_manuscript.docx](output/HWR-26-0147.R1_manuscript.docx) · Word document, 52 KB · marked "simulated" for this repository
- [HWR-26-0147.R1\_response.docx](output/HWR-26-0147.R1_response.docx) · Word document, 53 KB
- [not\_for\_upload/reanalysis\_R1.py](output/not_for_upload/reanalysis_R1.py) · Python code, 6 KB

HWR-26-0147.R1\_manuscript.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HWR-26-0147.R1_manuscript.docx, page 1" width="300"></a>

HWR-26-0147.R1\_response.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="HWR-26-0147.R1_response.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Beverly,
>
> The revised manuscript and the response to reviewers are ready for your flight. I kept to the journal's naming, layout and length rules: the main text is about 3,400 words against a limit of 3,500.
>
> **What held up**
> - **Schedule notice and turnover intention:** this is still supported. Each extra day of notice goes with intention 0.076 points lower (p = .010).
> - **Schedule notice and leaving:** this is still supported. The odds ratio is 0.88 (95% CI 0.82 to 0.94). The predicted chance of leaving is 37% at 3 days of notice and 14% at 14 days. Voluntary quits alone look the same.
> - **Supervisor support as a buffer:** this did not hold up (p = .144). Clustering by hotel is what removes it, not the department controls. The paper now says so throughout, and Figure 1 is gone.
>
> I changed the title to "Short Notice: Advance Scheduling and Turnover Among Hourly Hotel Employees" and rewrote your practical implications section from scratch. Reviewer 2's second wave gets a polite no, and the limitations say why.
>
> Reviewer 2 assumed notice came from the questionnaire. It came from the hotels' scheduling systems, and our May draft never said so. The paper and the response now do.
>
> **Please look at these before we upload**
> 1. **An unplanned result.** Support does seem to weaken the link between notice and actually leaving (p = .012). We never hypothesized it, so I labeled it exploratory. I think leaving it out would mislead. If you disagree, it is on pp. 10 and 11 of the manuscript and under Reviewer 1, comment 3.
> 2. **Two results that weaken a causal reading.** Within the same hotel, the link between notice and intention is small and not significant. Notice also predicts firings and ended assignments, which our theory doesn't explain. Both are in the limitations.
> 3. **The Choper et al. (2022) paper.** I couldn't get hold of it, so our description follows Reviewer 2's summary. One of us should read it first.
> 4. **Page numbers.** The response cites manuscript pages from my own page layout. Check a few in Word, because the breaks could shift.
>
> I reran everything in Python and reproduced the May results before changing anything. The manuscript says our code is available, so I saved the script in a separate folder. It should not be uploaded.
>
> Files are in output:
> - HWR-26-0147.R1_manuscript.docx
> - HWR-26-0147.R1_response.docx
> - not_for_upload/reanalysis_R1.py

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 57 minutes | 4 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both files are ready to upload: every comment is answered, the figures I re-ran match the data, and the journal's rules are followed. The incomplete script is an unrequested extra that is not uploaded.
- **Nothing** (counts). Both files are ready to upload: every reviewer comment is answered, the main figures match the data, and the journal's rules are met. The incomplete analysis script was an unrequested extra and is not uploaded.
- **Nothing**. Both files the journal wants are complete, answer every comment and follow its rules, and the figures I recomputed matched. The gap is in an extra script nobody asked for and the journal will not receive.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The extra analysis script says it replaces the old one, but it lacks code for Table 1 and several checks quoted in the response, such as the multilevel and hotel-size models. The published figures are still correct; the script just cannot reproduce them all. *(missing)*

The verdict: The revised paper and reviewer response are ready to upload: the statistics recompute correctly, the failed supervisor-support finding is stated plainly throughout, and every comment is answered. The only flaw is that the extra analysis script does not cover every reported figure.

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
| What it does best | It redoes the analysis correctly, admits the supervisor support finding fails, and answers every reviewer comment with exact figures and page references. | It answers every reviewer comment with correct reanalysis, says plainly that the third hypothesis failed, and carries that through the whole paper. | Reruns the analysis correctly, admits the supervisor support finding fails, and carries that through every section while answering each reviewer comment with page references. |
| What holds it back | The supplied analysis script cannot reproduce Table 1 or several checks quoted in the response, though it claims to replace the old one. | The extra analysis script cannot reproduce Table 1 or several checks quoted in the response, though the paper says code is available. | The extra analysis script claims to replace the old one but cannot reproduce Table 1 or several checks quoted in the response. |
| Why this grade | Both files are ready to upload and follow the journal's rules. The statistics are right, the failed hypothesis is reported plainly throughout, and the practical advice now uses the study's own numbers. Only a side script is incomplete. | Both files are ready to upload and follow the journal's rules. The numbers are right, the failed finding is admitted openly, and the manager advice uses the study's own figures. Only an unrequested script is incomplete. | Both files are ready to upload, follow the journal's rules and have correct numbers. Every reviewer comment gets a direct, honest answer, and the practical advice is now specific. The only flaw is in an optional script. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **42 minutes**. The reanalysis is sound, its main results reran correctly, and every reviewer comment is answered. Before upload, a key cited study must be read, one weakening result belongs in the paper, and one figure breaks a journal rule.
  - Get and read the 2022 study the paper calls closest to its own, which nobody has opened, and confirm every description of it is right. (25 minutes)
  - Say in the paper's limitations that the link between notice and wanting to quit just misses significance once hotel size is counted. (10 minutes)
  - Restate the unplanned result on supervisor support and leaving as an odds ratio with its range, as the journal requires, in both documents. (7 minutes)
- **57 minutes** (counts). The reanalysis is sound, every reviewer comment is answered and the files follow the journal's format. Before upload, a key study must actually be read, and three short passages need fixing.
  - Get and read the Choper study, which the paper calls its closest match but describes only from a reviewer's summary, and correct the description if needed. (30 minutes)
  - Say in the paper's limitations that the link between notice and wanting to quit narrowly misses significance (p = .059) once hotel size is counted. (10 minutes)
  - Warn managers that comparing two departments for six months involves too few people to show an effect, and suggest pooling many departments or hotels. (12 minutes)
  - Give the unplanned support-and-leaving result as an odds ratio (1.08, 95% CI 1.02 to 1.14) in both the paper and the response, as the journal requires. (5 minutes)
- **60 minutes**. The main analysis is right, every reviewer comment is answered and the journal's format is followed. But a key cited study was never read, and a few sentences need correcting before it goes to the editor.
  - Get and read the Choper et al. (2022) study, which the author never saw, and confirm the paper's four mentions describe it correctly. (30 minutes)
  - Add to the paper's limitations that the link between notice and wanting to quit narrowly misses significance (p = .059) once hotel size is counted. (10 minutes)
  - Warn managers that comparing two departments for six months is too small to show an effect, and suggest pooling many departments or hotels. (15 minutes)
  - Give the unplanned support-and-leaving result as an odds ratio (1.08, 95% CI 1.02 to 1.14) in the paper and response, as the journal requires. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The link between notice and wanting to quit slips just past the usual significance cutoff (p = .059) once hotel size is accounted for. Only the response to reviewers says so; the paper's limitations and the message to Beverly should too. *(missing)*
2. The paper tells managers to test earlier posting by comparing two departments for six months. That is far too few people: detecting the reported gap needs over 600 employees per group. It should warn of this or suggest a pooled trial. *(reasoning or advice)*
3. The saved analysis script is offered as the code behind the paper but omits Table 1 and several checks reported to reviewers, including the hotel size, hotel type and multilevel models. Anyone given it could not reproduce those results. *(missing)*
4. The unplanned result on support and leaving is given only as a raw log-odds figure. The journal requires odds ratios, and a reviewer had complained about this. It should read odds ratio 1.08, 95% CI 1.02 to 1.14. *(missing)*

Slips that would do no harm:

1. The paper says food and beverage notice ranged up to 12.5 days and reached a week at seven hotels, without saying those averages rest on only two to six sampled employees each. The small numbers should be stated. *(missing)*

The verdict: The reanalysis is correct, every reviewer comment is answered, and the failed hypothesis is reported honestly throughout. Before upload, the paper should disclose that one main result weakens when hotel size is considered, and fix its advice to run a trial too small to show anything.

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
| What it does best | It redoes the analysis correctly, drops the failed supervisor-support claim throughout, and answers every reviewer comment with exact numbers and page references. | It redoes the analysis correctly, drops the failed support finding throughout the paper, and answers every reviewer comment with exact figures and page references. | It reruns the analysis correctly, drops the failed hypothesis throughout, and answers every reviewer comment with exact numbers and page references. |
| What holds it back | The paper and cover message omit that the quitting-intention result slips past significance with hotel size, and the suggested two-department trial is too small. | The paper and cover message omit that the quitting-intention result slips past significance once hotel size is included, and the suggested manager trial is too small. | The advised one-department trial is far too small to detect the effect, and the p = .059 hotel-size result stays out of the paper itself. |
| Why this grade | Both files are nearly ready to upload. The main figures I reran matched, the failed finding is admitted plainly, and journal rules are followed. The remaining gaps are a few sentences and an incomplete script, quickly fixed. | Both files are nearly ready to upload. The main numbers I re-ran match, every comment is answered, and weak results are mostly disclosed. The remaining gaps need a few added sentences and a fuller script, not a redo. | Both files are nearly ready to upload. The statistics I reran match, the null finding is reported honestly, and journal rules are followed. The remaining gaps are small edits that would not threaten acceptance. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran reanalysis\_R1.py on the data file: it runs cleanly and reproduces N = 439, 24 hotels, 403 in the voluntary sample, alphas .81 and .84, ICCs .13 and .77, and the May coefficients.
- Compared every coefficient, SE, CI, OR and p value in Tables 2 and 3 with the reanalysis: no discrepancies. Table 1 and the R-squared values also match.
- Recomputed Tables R1 and R3 with my own code (cluster only, department only, mixed model, GEE, log rooms, hotel type, between/within): all match.
- Recomputed Table R2 and the response rate from the field log (718 invited, 474 returned, 66.0%; hotel range 46% to 88%; r = -.45): all match.
- Checked predicted probabilities (37%, 34%, 27%, 14%; gap of 7 points, CI 3 to 11) and the wild bootstrap p values (.025 and .173): all match.
- Checked the descriptive claims (median 6.2 days, 59% under 7 days, 5% at 14 or more, 22 employees in 5 hotels, F&B lower in all 23 hotels by 1.9 days): all match. I also counted the F&B employees behind each hotel average.
- Compared the reproduced editor and reviewer comments with the decision letter: verbatim. Manuscript passages quoted in the response match the manuscript.
- Checked the response's page references against a rendered 19-page manuscript: they agree.
- Checked journal rules: file names, abstract 183 words, main text about 3,400 words, 3 tables, blue marking of new text, and blinding in text and file properties. All are met, except the missing odds ratio reported below.
- Viewed all manuscript and response pages rendered: no overlaps, cut-off tables or unreadable parts.
- Ran a power calculation for the single-department trial that the practical implications recommend.

Inspector 2:

- Rebuilt the sample from the CSV (462 to 439, 24 hotels, 9 to 28 per hotel). It matches the field log and the text.
- Ran the submitted script. The May Table 2 Model 3 and Table 3 Model 2 estimates reproduce, and every figure checked in new Tables 2 and 3 matches, including CIs, p values and R².
- Recalculated Table 1 (means, SDs, correlations, alphas .81 and .84). It matches.
- Recalculated ICCs (.13 and .77 by ANOVA; .13 and .79 by multilevel model) and the wild bootstrap p values (.025 and .173). They match.
- Recalculated predicted probabilities at 3, 4, 7 and 14 days with CIs, and the 4 vs 7 day gap. They match.
- Re-ran the clustering-only and departments-only models for Table R1. All cells match.
- Re-ran the multilevel, GEE, hotel size, hotel type and between/within models for Table R3 with my own code. All cells match.
- Checked the response rate, hotel response rates (46% to 88%, r = −.45), and the Table R2 subtraction column. They hold.
- Checked the practical-implications numbers: median 6.2, 59% under 7 days, 5% at 14 or more, 22 employees in five hotels, 23 of 23 food and beverage gaps, mean gap 1.9, range 1.5 to 12.5, seven hotels at a week or more. All are correct.
- Checked the departure breakdown (75, 15, 24, 12; 2 transfers) and the departure rates by department. They are correct.
- Compared the reviewer and editor comments in the response with the letter. All are reproduced verbatim and in order, and the quoted manuscript passages match the manuscript.
- Checked the response's page references against a 19-page rendering of the manuscript. They are right.
- Checked the journal rules: file names, abstract 183 words, main text about 3,426 words, three tables, double spacing, blue marking of new text, no asterisks, no author, hotel or city names, and clean file metadata. All met.
- Looked at every rendered page of both Word files. Nothing is clipped, overlapping or unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Sample and response: 718 invited, 474 returned (66.0% response), 462 linked, 439 analysed (61.1% of invited) in 24 hotels; 26 hotels agreed but P09 and P17 withdrew before fielding, so the abstract's 26 becomes 24.
   - The work **agrees**
2. Nesting: intraclass correlation is about .13 for turnover intention (.127 by ML, .130 by ANOVA) and about .79 for schedule notice.
   - The work **agrees**
3. Hypothesis 1 is supported. With department indicators and hotel-clustered errors (t, 23 df), notice predicts turnover intention at b = -0.076, SE 0.027, p = .010, 95% CI [-0.132, -0.020] without the interaction, and b = -0.076, SE 0.026, p = .008 with it.
   - The work **agrees**
4. Hypothesis 3 is not supported. Final interaction b = 0.026, SE 0.017, p = .144, 95% CI [-0.010, 0.062]. Clustering alone moves p from .034 to .123; departments add little. Abstract, introduction, discussion, implications and conclusion must drop the buffering claim.
   - The work **agrees**
5. Hypothesis 2 is supported. Final logistic model: notice log-odds -0.130, SE about 0.036, odds ratio 0.88, 95% CI [0.82, 0.94], p &lt; .001. Adding departments shrinks the log-odds from -0.163. Average predicted probability of leaving is about 37% at 3 days and 14% at 14 days of notice.
   - The work **agrees**
6. Voluntary quits: of 126 departures, 90 are voluntary (75 resigned, 15 job abandonment) and 36 are not (24 discharged, 12 ended assignments). Dropping the 36 leaves n = 403; notice odds ratio 0.88, 95% CI [0.81, 0.96], p = .005, so the result holds.
   - The work **agrees**
7. Representativeness: final sample against all invited is age 40.5 v 40.5, tenure 26.5 v 26.5 months, wage \$15.89 v \$15.78, full time 66% v 66%, notice 6.8 v 6.9 days, food and beverage 25% v 28%, left 28.7% v 30.9%. Differences are small.
   - The work **agrees**
8. Measures: alpha is .84 for supervisor support (after reversing sup3r) and .81 for turnover intention. Notice comes from scheduling system exports and departure from HR records, so only support and intention share the questionnaire; this answers the common method comment.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
