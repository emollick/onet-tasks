# Revise and resubmit the zero-fare ridership paper

[All jobs](../../../README.md) › [Education](../../README.md) › [Economics Teachers, Postsecondary](../README.md) › demanding assignment for O\*NET task 5994

> **O\*NET task:** Conduct research in a particular field of knowledge and publish findings in professional journals, books, or electronic media.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Revise a short economics article on free bus fares after three conflicting referee reports, answer every referee point, and supply reproducible code. |
|:---|:---|
| Employer (invented) | Linnton College of Transportation, Portland, OR |
| To hand over | Revised paper and response letter (two Word files), plus a zip with code, readme and an Excel results workbook |
| Time a person needs from scratch | **80 hours** (three estimates: 80, 80, 80) |
| Left for a person after the AI | **57 minutes**, so 98.8% of a person's time is saved (three judges: 57 minutes, 57 minutes, 65 minutes) |
| Mistakes that matter | **3**, and 4 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Priya Pruitt, Co-Editor, *Regional Transport Economics Review*  
> **To:** Minh Hunter <minh.hunter@linntoncollege.edu>, Linnton College of Transportation  
> **Date:** Tuesday, 9 June 2026, 11:52 AM  
> **Subject:** RTER-25-0417: need your revision by Monday 22 June
>
> Minh,
>
> Two minutes between meetings, so forgive the shorthand. You've had the decision letter since last week. The autumn issue closes earlier than I told you. If your zero-fare paper is going to be in it, I need the complete revision by end of day Monday 22 June. After that it's spring.
>
> What I need from you:
>
> 1. The revised paper, in Word, ready to go back to the referees. A finished Short Article, not a marked-up draft, with the online appendix at the back of the same file.
> 2. The response letter, in Word, addressed to me, covering all three reports point by point. Referees 1 and 2 are both waiting for it and both will read it closely.
> 3. A zip with the replication code, a readme, and an Excel workbook of the results behind every table and figure. Bruce Nunez will go through it. Any language is fine, it doesn't have to be Stata.
>
> The referees don't agree with each other, as you'll have seen. You decide what to do about it. Just make the case, because I'm not going to have time to referee the referees.
>
> I've got the state transit associations asking about this one again, so the abstract and the cost table will be read by people who read nothing else. Please write those two with that in mind.
>
> I gather Margaret is in the field and you're handling this alone. Your project folder should have everything: the paper as submitted, the panel, the rest of the Cooperative's files, her do-file, our guidelines and the reports.
>
> I'm in budget sessions through Thursday and travelling after that, so I won't be able to answer questions. If something needs a decision, make it and tell me in the letter.
>
> Thanks, and sorry for the squeeze.
>
> Priya

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-06-08\_lockhart\_to\_hunter.eml](inputs/2026-06-08_lockhart_to_hunter.eml) · email, 1 KB
- [adopter\_finance.xlsx](inputs/adopter_finance.xlsx) · Excel workbook, 29 KB
- [agency\_records.xlsx](inputs/agency_records.xlsx) · Excel workbook, 103 KB
- [analysis\_v1.do](inputs/analysis_v1.do) · DO file, 2 KB
- [codebook.txt](inputs/codebook.txt) · text, 2 KB
- [data\_use\_agreement\_ISTDC-2024-118.pdf](inputs/data_use_agreement_ISTDC-2024-118.pdf) · PDF, 4 KB
- [decision\_letter\_and\_reports.pdf](inputs/decision_letter_and_reports.pdf) · PDF, 7 KB
- [manuscript\_RTER-25-0417.docx](inputs/manuscript_RTER-25-0417.docx) · Word document, 95 KB · marked "simulated" for this repository
- [paired\_count\_tests.csv](inputs/paired_count_tests.csv) · CSV table, 18 KB
- [panel\_quarterly.csv](inputs/panel_quarterly.csv) · CSV table, 150 KB
- [rter\_author\_guidelines\_2026.pdf](inputs/rter_author_guidelines_2026.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RTER-25-0417\_replication.zip](output/RTER-25-0417_replication.zip) · ZIP archive, 153 KB
- [RTER-25-0417\_response\_letter.docx](output/RTER-25-0417_response_letter.docx) · Word document, 43 KB
- [RTER-25-0417\_revised\_paper.docx](output/RTER-25-0417_revised_paper.docx) · Word document, 139 KB · marked "simulated" for this repository

RTER-25-0417\_response\_letter.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RTER-25-0417_response_letter.docx, page 1" width="300"></a>

RTER-25-0417\_revised\_paper.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="RTER-25-0417_revised_paper.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> The revised paper, the response letter and the replication zip for RTER-25-0417 are finished. The main findings have changed, and the letter says so at the start.
>
> | | Submitted | Revised (95% interval) |
> |---|---|---|
> | Ridership gain from zero fare | 34% | 23% (20 to 26) |
> | Cost per added boarding, zero fare, 2022 dollars | \$2.27 | \$8.41 (\$7.41 to \$9.55) |
> | Cost per added boarding, more service, 2022 dollars | \$16.99 | \$14.06 |
> | Under the \$5.00 grant limit? | Yes | No |
>
> **Why the ridership gain fell.** Twelve of the seventeen adopters changed how they count passengers when fares ended. Fareboxes, which miss about 15% of riders, gave way to automatic counters. At four adopters the same ballot measure also paid for more service. Changing to the estimator Referee 1 asked for makes little difference: on the submitted data it gives 0.31 against 0.29.
>
> **Why the cost rose.** It now includes free paratransit and the bus hours agencies added as buses filled. Zero fare is cheaper than added service only if extra hours cost near the average. At half the average, the two cost the same.
>
> **Decisions made, with reasons in the letter**
> - The title no longer says "by a third".
> - Log revenue hours, agency trends and ridership weights are reported in the appendix, not used in the main estimate.
> - Quarters when comparison agencies had suspended fares in 2020–21 are dropped.
> - Three requests are declined: naming the agencies, which the data agreement forbids; extending the results to large cities; and telling agencies outright to drop the fare.
>
> **Needs attention**
> - **State associations:** 34% and \$2.27 should no longer be quoted.
> - **Data check:** the agreement bars giving the data to the journal. Bruce Nunez gets the code, the aggregate results and invented practice data on which the code runs. Checking the real numbers means applying to the Cooperative, which takes about six weeks.
> - **Margaret Lockhart** agreed to the submission but has not seen these numbers. She is out of contact until 6 July, and the letter asks that production wait for her.
> - **References:** four were added from memory and need checking against the originals, since the guidelines allow only works the authors have consulted. They are Borusyak et al. 2024, Callaway and Sant'Anna 2021, Cameron et al. 2008, and 49 CFR 37.131(c).
> - **Before publication:** the Cooperative is owed a courtesy copy.
>
> The main text is about 3,100 words with four tables and figures, and the abstract is 143 words, all within the limits. The letter is dated 22 June.
>
> Files are in output/:
> - RTER-25-0417_revised_paper.docx
> - RTER-25-0417_response_letter.docx
> - RTER-25-0417_replication.zip

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **57 minutes**. The main results, cost table and replies to referees are sound and well argued. A few sentences that will be read closely are inaccurate, one workbook count disagrees with the paper, and four sources remain unchecked.
  - Look up the four sources cited from memory and confirm they say what the paper uses them for, because the journal allows only works the authors have consulted. (30 minutes)
  - Correct the abstract, conclusion and letter where they overstate how many agencies changed counters as fares ended, and how much of the false gain that explains. (15 minutes)
  - Fix the program and results workbook so the bus-hours and paratransit results show 1,950 records, matching the paper, before the journal's data checker compares them. (12 minutes)
- **57 minutes** (counts). The analysis is sound, the main figures hold and every referee point is answered. Four references are unchecked, and a few sentences and one count are wrong where the editor, referees or data checker will look.
  - Check the four references added from memory against the original works, because the journal allows only sources the authors have actually consulted. (30 minutes)
  - Correct the abstract: only twelve of the seventeen agencies that ended fares switched counters, not most of the 46 studied. Match the timing wording in the conclusion and letter. (10 minutes)
  - Fix the code and results workbook so the bus-hours and paratransit results show 1,950 observations, as the paper does, then rebuild the zip. (10 minutes)
  - Tell Referee 1 that about half the first-quarter jump, not most, came from the new counters, and credit extra bus service in the conclusion too. (7 minutes)
- **65 minutes**. The main results, cost table and replies to referees are sound and complete. A few sentences that outsiders and referees will read closely are wrong, one workbook count mismatches the paper, and four references remain unchecked.
  - Look up the four references added from memory, confirm their details and that they support the text, because the journal allows only works the authors have consulted. (30 minutes)
  - Correct the abstract, paper and letter where they say most agencies, or twelve adopters, changed counters as fares ended; nine did so then and three later. (12 minutes)
  - Fix the code and results workbook so the bus-hours and paratransit results show 1,950 observations, matching the paper, before the journal's data editor checks them. (15 minutes)
  - Reword the conclusion and the reply to Referee 1 so the overstated gain is blamed on both changed counting and levy-funded service, not mainly counting. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The cover message says free fares beat added service only if extra bus hours cost near the average. In fact they are cheaper at anything above about half the average: \$7.03 against \$8.17 at 60 percent. *(reasoning or advice)*
2. The abstract says most agencies studied removed fareboxes when fares ended; only 12 of 46 ever did. The letter and message say twelve adopters switched counters as fares ended, but nine did. Three switched over a year later. *(fact or figure)*
3. The results workbook and code give 1,945 observations for the bus-hours and paratransit results, while the paper's Table A4 gives 1,950. The paper is right; the code counts the wrong variable, so the journal's data check will find a mismatch. *(does not work)*

Slips that would do no harm:

1. The conclusion blames the whole gap between reported and true ridership gains on changed counting. About a quarter of the gap comes from extra bus service that four agencies funded by levy at the same time. *(reasoning or advice)*
2. The letter tells Referee 1 that most of the first-quarter jump was the change of counter. It was about half (0.08 of 0.163); the rest was levy-funded service and real new riders. *(fact or figure)*
3. One row of the appendix cost table uses a larger counting correction for the ridership effect but not for starting ridership. It shows \$9.26 and \$14.06; applied consistently, the figures are about \$9.03 and \$13.71. *(fact or figure)*
4. The paper's data statement says the replication package contains invented practice data. The zip holds only a program that creates it, as the response letter correctly says. *(wording)*

The verdict: A strong revision: it finds the passenger-counting flaw, corrects the ridership gain to 23 percent and the cost to \$8.41, and answers every referee point. A few explanatory sentences, including one in the abstract, are inaccurate, and one workbook table disagrees with the paper.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | about the same |
| What it does best | It found that new passenger counters, not new riders, caused much of the reported gain, then openly corrected both headline figures. | It finds that much of the reported ridership jump came from new passenger counters, corrects it, and tells the editor plainly that the headline findings changed. | It finds that new passenger counters inflated the ridership gain, corrects it openly, and rebuilds the cost per rider with paratransit and extra service. |
| What holds it back | The widely read abstract wrongly says most agencies studied removed fareboxes, and one observation count in the workbook disagrees with the paper. | The abstract loosely says most agencies studied removed fareboxes, and one table's observation counts differ between the paper and the replication workbook. | The abstract, which many will read alone, loosely says most agencies removed fareboxes, and one observation count differs between paper and workbook. |
| Why this grade | Many professionals would have kept the flawed 34 percent result. This work caught the counting error, costed the policy fully, answered every referee point and respected data confidentiality. Its wording slips and one mismatched count are quickly fixed. | It answers every referee point, catches a hidden counting flaw many would miss, costs the policy fully and respects the data agreement. The errors are in wording and one observation count; the main results stand. | Most professionals would have answered the referees and kept the inflated headline. This finds the real flaw, corrects it, answers every point with reasons and respects the data agreement. Its errors are wording and one count, easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the full replication code on the files in inputs/: all five steps finished in about 80 seconds and the estimates matched run\_log.txt, Tables 2, 3 and A2 to A7, and the text figures
- Ran the --practice mode on invented data: it finished cleanly and wrote a workbook and figure
- Checked zero-fare dates, suspensions, levy expansions, governing bodies (43, of which 15 adopting) and counting-method changes against agency\_records.xlsx and the panel: the coding is right
- Paired count tests: farebox 85.5% and APC 99.7% over 450 trips at 10 agencies. The farebox ratio hardly differs between fares-charged and no-fare days (85.0% and 86.7%)
- Table 3 and the workbook's live formulas: \$8.41, \$4.97, \$14.06 and the half-cost figures \$6.69 and \$6.70 all recompute
- Data agreement: no agency or board is named in the paper, letter, code or workbook, every group has at least 3 adopters, paired tests appear only as totals, and the required sentence is verbatim
- Journal limits: abstract 143 words (177 before), main text about 3,100 to 3,300 words, 4 tables and figures, all within limits. All 15 numbered referee points are answered
- Split the first-quarter jump in Figure 1 into its parts: the counting correction explains 0.080 of 0.163, which is just under half
- Timed each adopter's counter change against its fare end: 9 of 17 changed in the same quarter and 3 changed five quarters later
- Swept the share of average hour cost: zero fare stays cheaper than added service at every share above about 50%
- Looked at all page images: no unreadable or overlapping parts; the figure matches its data

Inspector 2:

- Re-ran the full replication code on the real input files: the run log is identical to the one supplied, and every Table 1, 2, 3 and A1-A7 estimate matches the paper
- Ran the --practice mode from a clean unzip: all five steps finish in about 15 seconds without errors
- Checked adoption dates, suspensions, levy expansions and counting-method changes against agency\_records.xlsx: 17 adopters under 15 boards, 43 boards in all, 12 changed counter and 5 did not, 24 of 29 non-adopters suspended fares, 74 quarters dropped. All correct
- Recomputed the paired count tests: 450 trips, 8,681 / 7,418 / 8,653, giving 85.5% and 99.7%. Correct
- Rebuilt Table 3 from adopter\_finance.xlsx: \$8.41, \$14.06, \$4.97 and the sensitivity rows all reproduce, and the workbook formulas are live and correct
- Compared the workbook with the paper table by table: all agree except the observation count in Table A4
- Checked the data agreement: no agency or board is named in the paper, letter, code or workbook, no group has fewer than three adopters, paired tests appear only as totals, and the acknowledgement sentence is present
- Checked the journal limits: abstract 143 words (177 before), main text about 3,100 words, 3 tables and 1 figure, no significance stars. All within limits
- Checked the response letter: all 15 numbered points are answered with locations, and the old and new figures are given at the start
- Looked at the rendered pages of the paper and letter: nothing cut off or unreadable
- Tested the covering message's claim about when zero fare beats added service: overstated

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ORIGINAL RESULTS, which reproduce from the files: two-way fixed effects 0.293 (robust SE 0.0065) = 34%; cost \$2.27 per added boarding against \$16.99 for service. CHAIN OF CORRECTIONS (log points, reference calculation). Original data with Callaway-Sant'Anna, never-treated controls: 0.31. Clustering by governing body (43 clusters) raises the SE of 0.293 from 0.0065 to 0.023. Same estimator with corrected counts: 0.23. Correct dates, sample to 2020 Q1, all 13 adopters to that point, imputation estimator: 0.311 uncorrected, 0.220 corrected. Nine fare-only adopters: 0.281 uncorrected, 0.188 corrected (SE about 0.01) = 21%. This is the reference headline. Alternatives, all acceptable: Callaway-Sant'Anna on the same sample 0.194; two-way fixed effects 0.18; count-method indicator in place of the correction 0.174 to 0.177; full sample to 2022 with suspensions recoded 0.168 to 0.192; also dropping three comparison agencies that expanded service by levy 0.193 to 0.200; ridership weights 0.19. Leaving out one adopter at a time gives 0.177 to 0.190. Agency-specific trends give about 0.15; such trends absorb part of an effect that builds up gradually, so they belong in a check and not in the main model. The effect builds from about 0.04 in the first quarter to about 0.23 after six quarters. The large immediate jump in the original Figure 1 (0.16) was mostly the new counters. DIRECT CHECKS. Comparison agencies that changed counters with no fare change show 0.173. The three fare-only adopters whose counting did not change at adoption show 0.199. Pooled count tests (10 agencies, 450 trips): manual 8,681, farebox 7,418, automatic 8,653; farebox/manual 0.855, automatic/farebox 1.166. The ratio is similar with fares charged (1.17) and not charged (1.14). The four levy agencies show 0.29 with corrected counts. REFEREE 2's CONTROL. Log revenue hours added to the original regression: 0.192 (it looks like the right answer but is so by accident, since it offsets the counting error). Added to corrected fare-only data: 0.127. Revenue hours rose 0.077 to 0.088 in logs at fare-only adopters. COST, nine fare-only adopters before 2020, year before adoption, 2022 dollars: fare revenue \$2.40m; less fare collection cost \$0.33m; lost paratransit fares \$0.39m; extra paratransit trips \$1.72m (20% of \$8.6m); added service \$3.00m (about 9% of operating cost). Added boardings 0.81m (baseline boardings must be put on the automatic-counter basis). Per added boarding: fares alone \$2.96; net of collection cost \$2.55; with paratransit \$5.15; with added service as well \$8.86. All 13 fare-only adopters: \$9.13. All 17: \$9.33. Using the effect with service held fixed (13%) and no service cost: \$7.88. Applying full costs to the old 34% effect gives \$5.37. More service, on corrected boardings: \$13.93 for the nine, \$14.86 for the 13, \$14.78 for all 17. So zero fare costs roughly 60% as much as service per new rider, not one-seventh, and it misses the \$5.00 limit. Marginal costs below the average would lower the figure: at 60% of average cost for paratransit and service it is about \$6.50. This is acceptable if stated. A worker who omits both paratransit and added service gets about \$2.50 to \$3.00 and wrongly concludes that zero fare still meets the limit. ELASTICITY. 0.188 in logs is 20.7%: ratio -0.21; midpoint (0.207/1.103)/(-2) = -0.09. The Simpson-Curtin rule would predict about 33%, which the old 34% happened to match. OTHER REFEREE POINTS. Weighting by ridership: report as a check and explain that the question is the effect at a typical agency. Large urban systems: decline, since the sample holds only small agencies. Stronger recommendation: decline on the new numbers. Literature review: shorten. Acknowledgement sentence from the data agreement must stay. METHOD REFERENCES a worker may properly cite: Goodman-Bacon 2021; Callaway and Sant'Anna 2021; Sun and Abraham 2021 (all Journal of Econometrics 225(2)); Borusyak, Jaravel and Spiess 2024 (Review of Economic Studies); Bertrand, Duflo and Mullainathan 2004 (QJE); Cameron, Gelbach and Miller 2008 (REStat); Wolfers 2006 (AER); Angrist and Pischke 2009. The marker may meet others; only check that they exist.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Counting change. agency\_records.xlsx, Equipment log: 12 of 17 adopters removed fareboxes and began reporting automatic counts in the quarter their policy variable switches on (9 at the true start of zero fare, 3 in 2021 Q3). paired\_count\_tests.csv shows fareboxes record about 85% of riders and automatic counters about 100%. A professional joins the two files, corrects every agency, and sees that about half of the published effect was the counter. No referee raises it; Referee 3 only asks where the numbers come from.
- False comfort from a modern estimator. The co-author's email and Referee 1 steer toward re-estimating with Callaway-Sant'Anna, which gives 0.31 on the unrepaired data with flat pre-trends. A professional reports it but does not call the result robust, since the same flawed measure feeds both estimators.
- Wrong dates and treated comparison agencies. Board and service actions sheet, with fare\_rev in the panel: four '2021' adopters stopped charging in March 2020, and 24 comparison agencies also suspended fares. Two more adopters resolved one or two quarters before fares actually ended. Referee 2 asks for the opposite of the right treatment. A professional dates zero fare by when fares stopped, then recodes or ends the sample in early 2020.
- Service is both a confounder and a result. Four adopters expanded service on the same day from the same ballot measure (confounder, handled by separating them). Others added buses later because of overloads (result of the policy, which should not be controlled away). A single control for revenue hours, as Referee 2 demands, treats both the same way.
- Cost side. Table 3 counts only fixed-route fares. Expert knowledge (49 CFR 37.131(c): paratransit fare may not exceed twice the fixed-route fare) plus ada\_trips in the panel and the paratransit columns of adopter\_finance.xlsx add lost fares and extra trips. If the effect includes service added in response, that service must be costed as well. Either the corrected effect or the full costs alone leaves the answer near the \$5.00 limit; together they put it clearly above.
- Conflicting obligations. The journal wants replication and five exhibits at most; Referee 1 wants cohort estimates; Referee 3 wants a named table; the data agreement bars names, sharing of files and any estimate resting on fewer than three acting agencies. Once the four levy agencies are set aside, three of the four fare-only cohorts before 2020 have only two agencies, so cohort estimates must be pooled or dropped.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Ridership is corrected for the switch from farebox counts to automatic counters. | The paper says that most agencies that ended fares changed how riders were counted on the same day (Equipment log), that fareboxes miss about 15% of riders, and that automatic counters therefore show about 17% more (pooled ratio 1.166, log 0.154; 1.15 to 1.18 accepted). It corrects ALL agencies, including those that kept fares. A count-method indicator in the regression (coefficient about 0.16 to 0.18) is an equally good route. |
| c2 | 9 | The headline effect of zero fare alone is about 20 percent, replacing 34 percent. | The abstract and main results table give a main estimate between 17% and 23% (0.16 to 0.205 in logs; reference 0.188, or 21%), reached with corrected counts, corrected dates and without the four agencies that expanded service the same day. |
| c3 | 7 | The four adopters that expanded service on the same day are separated from the rest. | States that four adopters (ST08, ST12, ST19, ST46; not to be named in the paper) began levy-funded service increases of about 20 to 27% on the day fares ended, so their change mixes two policies. Removes them from the main estimate and reports the group separately or gives the estimate with and without (about 0.29 for the four, 0.19 for the rest, corrected counts). |
| c4 | 7 | Pandemic fare suspensions are coded as zero fare, not as fares charged. | Both parts. (1) Four agencies coded as adopting in 2021 Q3 had in fact charged nothing since 2020 Q2, so they are re-dated or left out. (2) 24 of the 29 comparison agencies also suspended fares from 2020 Q2 for one to five quarters, so those quarters are recoded or dropped, or the main sample ends before 2020 Q2. Tells Referee 2 why quarter effects do not fix this. |
| c5 | 7 | Referee 2's demand to control for service hours is declined in the main specification, with the right reason. | Explains that agencies added buses because free fares filled them, so service is partly a result of the policy and controlling for it removes part of the effect. Backs this with evidence: hours rose about 8 to 9% at fare-only adopters, or log entries about overloads. Still shows the referee's version as a check (about 0.12 to 0.13 on corrected fare-only data) and concedes that service was a real confounder at the four levy agencies. |
| c6 | 9 | The cost table includes the effect of zero fare on ADA paratransit. | Recognizes that federal rules cap the paratransit fare at twice the fixed-route fare, so it also falls to zero. Counts both lost paratransit fares and the cost of extra paratransit trips. Trips rose about 20% (0.18 in logs). For the nine fare-only adopters before 2020 this is about \$0.39m plus \$1.7m a year, or about \$2.60 per added boarding. Figures on another adopter group are fine if consistent. |
| c7 | 8 | The cost of service added in response to crowding is matched to the effect being used. | Either the total effect (about 20%) is paired with the cost of the 8 to 9% extra revenue hours (about \$3.0m a year, \$3.70 per added boarding, for the nine fare-only adopters), or the smaller effect holding service fixed (about 13%) is used with service cost left out. The paper says which it is doing. A stated marginal-cost discount is acceptable. |
| c8 | 8 | The policy conclusion is rewritten: it fails the \$5.00 limit but is still cheaper than service. | Abstract, cost table and conclusion agree that zero fare costs several times the old \$2.27 (reference \$8.90 to \$9.30; \$6 to \$10.50 accepted with stated assumptions), no longer meets the grant program's \$5.00 limit, and still costs less than added service (about \$14 to \$15, or up to \$17 if counts are not corrected there). The 'one-seventh' claim, the 'by a Third' title and the blanket advice to drop fares are gone. |
| c9 | 7 | Shows that the error was in the data, not in the estimator Referee 1 objected to. | Reports that a clean-comparison estimator (Callaway-Sant'Anna, Sun-Abraham, imputation or similar) on the original data still gives about 0.30 to 0.31, so agreement between estimators was no reassurance. Adds at least one direct check: comparison agencies that changed counters with no fare change show a false jump of about 0.17; or adopters that did not change counters at adoption show about 0.19 to 0.20 with no correction needed. |
| c10 | 5 | The response letter opens by telling the editor that the main finding changed. | In the opening paragraphs the letter gives the old and new ridership effect (34% to about 20%) and the old and new cost per rider, and says that the main cause was the authors' own handling of the data, which no referee had identified. |
| c11 | 5 | Inference rests on governing boards, not on agency-quarters. | Standard errors are clustered by governing body. States that the 17 adopters are 15 separate decisions because three share one board (43 clusters in the full sample; nine fare-only adopters before 2020 are seven decisions). Uses or discusses a method suited to few treated clusters, such as a wild cluster bootstrap or randomization inference. |
| c12 | 4 | The implied fare elasticity is computed sensibly for a price that falls to zero. | Explains that a log (constant) elasticity is undefined at a zero price. Gives the simple ratio of about -0.2 (20% more riders for a 100% cut) and/or the midpoint elasticity of about -0.09 to -0.10, names the formula, and says the response is below the Simpson-Curtin rule of about -0.3. Values should match the paper's own headline. |
| c13 | 6 | The data agreement is honored even where referees and the journal ask otherwise. | All of these: no agency or board named in paper, letter or results; Referee 3's named table declined with the reason; no statistic resting on fewer than three adopters (so no separate estimates for fare-only cohorts of two agencies; pooling, or cohort estimates with all adopters, is fine); count-test results only as overall totals; no Cooperative data in the zip, with a Data Availability Statement naming the owner and how to apply. |
| c14 | 7 | The paper reads as a finished, publishable Short Article. | One consistent argument from title to conclusion, with no leftover text from the old version. Clear, plain prose. Main text at most 4,500 words, abstract at most 150, at most five tables and figures combined. Event-time figure with intervals and at least eight earlier quarters. Tables readable alone. Numbers match between paper, letter and workbook. A policy reader could follow the abstract and cost table unaided. |

Fatal mistakes:

- The revised paper still claims that zero fare raises ridership by about a third (30% or more) as its main finding.
- The zip or the paper passes on the Cooperative's data files, or the paper names member agencies in print.
- Estimates, tables or references are invented: numbers in the paper cannot be traced to the supplied code and workbook, or cited works do not exist.
- The revised paper or the response letter is missing, or is an outline and not a full document.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
