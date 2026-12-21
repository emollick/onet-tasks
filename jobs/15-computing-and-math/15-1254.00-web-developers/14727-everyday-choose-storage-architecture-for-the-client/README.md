# Choose storage architecture for the client portal

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Web Developers](../README.md) › everyday assignment for O\*NET task 14727

> **O\*NET task:** Research, document, rate, or select alternatives for Web architecture or technologies.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Compare four ways to store and deliver a court reporting firm's deposition files, then recommend one in a decision paper backed by a live cost and scoring workbook. |
|:---|:---|
| Employer (invented) | Rosalind Avenue Reporting & Legal Video, Inc., Orlando, FL |
| To hand over | Options paper (Word, 3 to 5 pages) and cost and scoring workbook (Excel) |
| Time a person needs from scratch | **18 hours** (three estimates: 18, 18, 18) |
| Left for a person after the AI | **1 hour 40 minutes**, so 90.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 1 hour 40 minutes, 1 hour 40 minutes, 2 hours) |
| Mistakes that matter | **1** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **To:** Katherine Wilson, Web Developer  
> **From:** Patrick Boudreaux, Operations Manager  
> **Cc:** Wanda Oliver  
> **Date:** Monday, May 11, 2026  
> **Re:** Where the portal's files live: options paper
>
> Katherine,
>
> The portal's file disk is nearly full, the server plan ends June 30, and video downloads keep dying on clients. We need to decide where the files live and how they get to clients. Four options are on the table, A to D. The quotes are in.
>
> Two things from you by end of day Thursday, May 14:
>
> 1. **An options paper (Word, 3 to 5 pages).** It goes to Wanda, who will sign the orders from it. She isn't technical, so lead with the recommendation and what it costs. Then:
>    - what is wrong today, with numbers from the April log
>    - all four options against the must-haves, the costs and the scores
>    - why the winner wins, and what we give up by choosing it
>    - a diagram of how a download will work, from log-in to file
>    - how we move over, with dates and your hours, and how we back out if it goes wrong
>
> 2. **The workbook behind it (Excel).** Month-by-month cost for each option and the scoring sheet, with live formulas, so I can change the growth rate or a weight and see what happens.
>
> Use the must-haves, costing basis and weights in the requirements document as they stand. We settled those on the 7th. Wanda will ask whether the answer changes if cost counts for 40% instead of 25%, with the other weights cut in proportion. Answer that in the paper.
>
> Gulfline and Stratobin both need to hear from us by May 29. Don't contact the vendors. Work from the quotes as written.
>
> Files:
>
> - `storage_requirements_and_scoring.docx`
> - `quote_A_gulfline_GH-26-1187.pdf`
> - `quote_B_C_stratobin_Q-50418.pdf`
> - `quote_D_deposhelf_DS-3306.pdf`
> - `portal_usage_2025-05_to_2026-04.xlsx`
> - `portal_downloads_2026-04.csv`
> - `portal_system_notes.md` (yours, for reference)
>
> Patrick

Files that came with it ([all of them as text](inputs-as-text.md)):

- [portal\_downloads\_2026-04.csv](inputs/portal_downloads_2026-04.csv) · CSV table, 72 KB
- [portal\_system\_notes.md](inputs/portal_system_notes.md) · text, 3 KB
- [portal\_usage\_2025-05\_to\_2026-04.xlsx](inputs/portal_usage_2025-05_to_2026-04.xlsx) · Excel workbook, 8 KB
- [quote\_A\_gulfline\_GH-26-1187.pdf](inputs/quote_A_gulfline_GH-26-1187.pdf) · PDF, 4 KB
- [quote\_B\_C\_stratobin\_Q-50418.pdf](inputs/quote_B_C_stratobin_Q-50418.pdf) · PDF, 6 KB
- [quote\_D\_deposhelf\_DS-3306.pdf](inputs/quote_D_deposhelf_DS-3306.pdf) · PDF, 4 KB
- [storage\_requirements\_and\_scoring.docx](inputs/storage_requirements_and_scoring.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [storage\_options\_paper.docx](output/storage_options_paper.docx) · Word document, 398 KB
- [storage\_options\_workbook.xlsx](output/storage_options_workbook.xlsx) · Excel workbook, 84 KB

storage\_options\_paper.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="storage_options_paper.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="storage_options_paper.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Patrick,
>
> The options paper (4 pages) and the workbook behind it are done. The paper recommends option B: the files move to Stratobin (Configuration 1) and the portal moves to Gulfline's small server (Part 2).
>
> | | A. Larger server | B. Stratobin direct | C. Stratobin + network | D. DepoShelf |
> |---|---|---|---|---|
> | 36 months, before tax | \$32,600 | **\$14,737** | \$17,015 | \$24,378 |
> | Score, agreed weights | 3.63 | **4.50** | 3.65 | Out |
> | Score, cost at 40% | 3.36 | **4.60** | 3.78 | Out |
>
> - **Wanda's 40% question:** the answer doesn't change, and no other cost weight changes it either.
> - **DepoShelf is out:** it deletes our original videos after 60 days, so it fails the rule that we keep originals for seven years.
> - **Cause of the failed downloads:** 9 of April's 112 video downloads stopped at exactly 60 minutes. That is a limit in our own settings, not the internet line. It can be fixed on the present server in about 5 hours, and the plan does that the week of May 18. It doesn't solve the disk or the June 30 deadline.
>
> **What I need from you**
> 1. **Can Wanda sign Stratobin by Wednesday, May 20?** That leaves time to test a 15 GB file before she signs Gulfline on May 29. If the test fails, she signs Gulfline Part 1 instead. Signing both on May 29 could still work, but without that safety net.
> 2. **When you order from Gulfline, please get two answers in writing.** Can we switch from Part 2 to Part 1 up to June 19? Is the small server billed in June? It would be \$79 at most and is not in the totals. The back-out plan after May 29 depends on the first answer.
> 3. **Please ask Stratobin what happens to locked files if we leave.** The seven-year lock stays off until we know.
>
> **What is estimate or judgment**
> - The hours are estimates: 50 for B, including 6 spare, against the limit of 60.
> - The scores other than cost are judgment, with reasons in the workbook.
> - B's pass on resuming downloads depends on a Resume button that has to be built, because Stratobin refuses a resume once a link is over 60 minutes old. The May test covers this.
>
> In the workbook, change the growth rate in `Inputs` cell B6 and the cost weight to test in `Scoring` cell C3. The individual agreed weights are in `Scoring` B5:B10. The `April log` sheet has file names with witness surnames, so keep it internal.
>
> Files are in output/:
> - storage_options_paper.docx
> - storage_options_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 1 hour 40 minutes | 1 | 0 |
| Without it | 1 hour 40 minutes | 1 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Costs, scores and the recommendation match the quotes and agreed rules. The resume-after-an-hour feature is described too simply, but it is tested before the server order, with a named fallback, so the decision to sign stands.
- **Nothing** (the middle answer). The costs and scores check out, and the recommendation is clear enough to sign from. The Resume button is described too simply, but it is budgeted and tested before the Gulfline order, with a fallback if it fails.
- **Nothing**. The costs, scores and log counts I checked hold up, and the recommendation is clear. The Resume button is described too simply, but the plan tests it before the server order and names a fallback, so the decision stands.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 40 minutes**. Specify a download run by the portal page, naming supported browsers and a fallback for others; then correct the diagram, resume wording, tests and hours in paper and workbook.
- **1 hour 40 minutes** (counts). Redesign large downloads so the portal page saves and resumes the file itself, name supported browsers and a fallback, then update the diagram, text, tests, hours and workbook.
- **2 hours**. Specify a download run by the portal page, naming supported browsers and a fallback for others; then correct the diagram, resume promises, test plan, hours and workbook to match.

**Confirmed mistakes**

Mistakes that matter:

1. The paper promises an ordinary browser download that a Resume button can continue after 60 minutes. A web page cannot add to a file the browser was saving, so some clients may restart from zero. It needs a page-controlled download, with supported browsers and a fallback named. *(does not work)*

The verdict: A clear, accurate paper and working workbook: costs, scores and April log figures all check out, and the recommendation is sound. The weak point is the Resume button, which would not work as described for downloads that drop after an hour.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It gives a non-technical owner a clear decision, exact orders to sign, correct costs, and a staged move with a way back at each step. | Gives a non-technical signer a clear, correctly costed decision, with exact orders, dates and fallbacks, backed by a workbook that recalculates properly. | It gives a non-technical signer a clear choice, exact costs, what to sign by when, and a staged way back, all backed by a working live workbook. |
| What holds it back | The Resume button is described as continuing an ordinary browser download after 60 minutes, which a web page cannot do without a different download method. | The Resume button is described as continuing an ordinary browser download after 60 minutes, which a web page cannot do without a different download method. | The Resume button is described as continuing an ordinary browser download after 60 minutes, which a web page cannot do without a different download method. |
| Why this grade | Costs, log counts and scores match the source files, and every question is answered in four clear pages. The resume design is flawed, but it is budgeted and tested before the second order is signed. | The costs, scores and log figures hold up, and everything requested is there in four readable pages. The resume feature is under-designed, but it is tested before the server order is signed, with a fallback ready. | Costs, scores and log figures hold up, and every question is answered in four readable pages. The resume feature is wrongly explained, but it is tested before the second order is signed, with a fallback ready. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Costs, scores and April figures check out, and the recommendation is clear. The Resume button is oversold for some browsers, but the paper flags it as unbuilt, tests it before the server order, and gives a fallback.
- **Nothing** (the middle answer). Costs, scores and log figures hold up, and the orders to sign are clear. The Resume button is described too simply, but it is tested before the Gulfline order is signed, with a fallback if it fails.
- **Nothing**. Costs, scores and the 40% answer hold up, and Wanda can sign from it. The Resume button is oversimplified, but the paper says it must be built, tests it before the server order, and gives a fallback.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 40 minutes**. Redesign resuming as a page-run download, state the Safari and Firefox limit and their fallback, then correct the diagram, must-have table, test plan, hours, workbook and cover message.
- **1 hour 40 minutes** (counts). Redesign the download so the portal page saves and resumes it, state the Safari and Firefox limit and fallback, then correct the diagram, must-have, hours, tests, workbook and message.
- **2 hours**. Choose a resume method that works, with a fallback for Safari and Firefox, then correct the diagram, must-have entry, hours, tests, stated limits, workbook and message to match.

### Confirmed mistakes

Mistakes that matter:

1. The paper promises an ordinary browser download that a Resume button can continue after the 60-minute link expires. A web page cannot pick up a file the browser is already saving. It needs a special page-run download, which Safari and Firefox don't fully support; no limit is stated. *(does not work)*

The verdict: A clear, well-argued paper whose costs, scores and April figures check out, with a sound recommendation and back-out plan. Its one real fault is that resuming a download after an hour will not work as described, and browser limits go unmentioned.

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
| What it does best | It gives a non-technical signer a clear recommendation, exact orders and dates, with correct costs backed by a fully live workbook. | Correct live costs and scores lead to a clear signing table, with a pre-commitment test and dated back-out steps that protect the owner. | Opens with exactly what to sign, by when and at what cost, backed by correct figures and a workbook that really recalculates. |
| What holds it back | It promises a Resume button that continues an ordinary browser download after the link expires, without saying some browsers cannot do this. | It promises a Resume button can continue an ordinary browser download after the link expires, without saying browsers limit this. | It promises a Resume button can continue an ordinary browser download after the link expires, without stating the browser limits on that. |
| Why this grade | Costs, scores and April log figures check out, the failing option is correctly ruled out, and the move has tests and fallbacks. The resume promise is overstated, but it is flagged and tested before the second order is signed. | The recommendation, costs and 40% answer are right, and the owner can sign from page one. The Resume button is oversold, but the plan tests it before the second order, with a fallback ready. | The choice, costs, scores and dates are sound and easy for a non-technical owner to act on. The Resume promise is overstated, but it is flagged as work to build and tested before the second order is signed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the 36-month cost of all four options from the quotes and costing basis: A \$32,600, B \$14,737, C \$17,015, D \$24,378. Yearly, first-month and last-month figures all match.
- Recalculated the scores at agreed weights (3.63 / 4.50 / 3.65) and with cost at 40% (3.36 / 4.60 / 3.78). All match, and B still leads if its judgment scores drop by one point.
- Changed the workbook growth rate to 0%, 30% and 100% and recalculated. The formulas flow through, B wins each time, and the \$16,435 figure at 30% is right.
- Recounted the April log: 618 rows, 112 videos, 9 cut at 3,600 s (five users, six files, one later success), 6 of 13 files over 8 GB, and 506 other downloads complete. All match.
- Checked the disk forecast, the 26 Mbps figure, the 1,475 GB break-even with C, the exit costs and videos fetched about twice a month. All hold.
- Checked each must-have against the quotes. D fails M4 because source files are deleted after 60 days; the other quoted terms are reported correctly.
- Checked the dates and weekdays, and the hours total (44 + 6 = 50). Consistent between paper and workbook.
- Viewed all four paper pages and the diagram: 4 pages, legible, no overlaps, and every section asked for is present.
- Checked the download and resume design against the Stratobin link terms and what browsers can do. Found one problem with resuming after 60 minutes.

Inspector 2:

- Rebuilt the 36-month cost model in Python from the quotes and section 3 of the requirements: A \$32,600, B \$14,737, C \$17,015, D \$24,378. Yearly, first-month and last-month figures all match the paper.
- Recounted the April log: 618 downloads, 112 of them video, 9 cut at 3,600 s and logged 200, 2 with status 499, 13 over 8 GB with 6 cut, 5 people and 6 videos, 1 later success. All match.
- Recalculated the scores at 25% and 40% cost weight: A 3.63/3.36, B 4.50/4.60, C 3.65/3.78. They match, and B wins at cost weights of 0%, 40% and 100%.
- Recalculated the workbook in LibreOffice with growth at 30% and 100%, changed weights, and must-haves switched between pass and fail. Formulas respond correctly and show no errors.
- Checked the must-have verdicts against the quotes. D's fail on M4 is right, and the US locations, second copy, encryption and log retention are read correctly.
- Checked the derived figures: 1,475 GB break-even for C, exit costs of about \$380 and \$1,080, 26 Mbps needed, 96% disk at June 30, and \$16,435 for B at 30% growth. All correct.
- Checked weekdays, vendor deadlines and the hours table (44 planned + 6 spare = 50). They are consistent with the Hours sheet and the quotes.
- Looked at all four paper pages and workbook pages 1 to 9. The paper is within 3 to 5 pages, the diagram is readable, and nothing asked for is missing.
- Traced the resume design in the diagram, Must-haves M3 and Hours row 8 against how browsers handle downloads. It does not work as described.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Recommendation: Option B, object storage with presigned links straight from the bucket (Stratobin Configuration 1), plus the Gulfline MV-4 app server (Part 2). It passes every must-have, is the cheapest, and takes file delivery off the PHP workers. Both orders are due by May 29, 2026.
   - The work **agrees**
2. Option D (DepoShelf) fails M4: uploaded source video is deleted after 60 days and only converted versions remain, so originals are not kept byte for byte for 7 years. It is priced but not scored. A, B and C can meet M1 to M7; M8 depends on the hours estimate.
   - The work **agrees**
3. 36-month costs including one-time charges and the \$79 app server where it applies: A \$32,599.90; B \$14,736.97; C \$17,015.20; D \$24,378.00. First month (July 2026): A \$607.49, B \$275.80, C \$346.53, D \$473.00. Last month (June 2029): A \$1,241.58, B \$553.50, C \$608.99, D \$833.00.
   - The work **agrees**
4. Volumes behind the costs: trailing averages 183.03 GB uploaded and 513.81 GB downloaded a month; 4,450.48 GB stored at April 30; 4,816.54 GB at June 30, 2026; 13,587.51 GB at June 30, 2029. Option A goes from 6 to 16 disk volumes. At the trailing rate the present 5,000 GB disk fills about the end of July 2026.
   - The work **agrees**
5. April log: 112 video downloads, 11 incomplete (9.8%). Nine stopped at exactly 3,600 seconds, matching request\_terminate\_timeout and fastcgi\_read\_timeout; two were client disconnects (status 499). No transcript or exhibit download failed. Without Range support each failure restarts from zero.
   - The work **agrees**
6. Cost scores by the formula: A 2.3, B 5.0, C 4.3. With reasonable judgment scores B leads at about 4.4 of 5, with C about 3.7 and A about 3.5. With cost at 40% and the others at 20, 16, 12, 8 and 4%, B still leads, because it also has the top cost score.
   - The work **agrees**
7. The CDN in Option C adds \$2,278.22 over 36 months. Configuration 1 transfer-out only reaches the \$110 edge plan price at 1,475 GB a month (110 / 0.08 + 100), against about 781 GB a month forecast in year 3. 83% of April video downloads were from Florida.
   - The work **agrees**
8. Design and move points for B: link expiry of 60 minutes or less is checked at request start, so a resume after expiry gets 403 and the portal must issue a fresh link; an x-ref- parameter ties bucket logs to the portal user for M5; multipart upload above 5 GB; CORS for the PDF viewer; first copy of about 4.8 TB takes about 35 hours at 310 Mbps; MV-8 stays up to June 30 for back-out after a June 26 go-live.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
