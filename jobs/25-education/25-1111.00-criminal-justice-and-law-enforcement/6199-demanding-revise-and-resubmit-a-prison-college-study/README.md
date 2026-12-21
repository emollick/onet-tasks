# Revise and resubmit a prison college study

[All jobs](../../../README.md) › [Education](../../README.md) › [Criminal Justice and Law Enforcement Teachers, Postsecondary](../README.md) › demanding assignment for O\*NET task 6199

> **O\*NET task:** Conduct research in a particular field of knowledge and publish findings in professional journals, books, or electronic media.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it. The study in this assignment and its results are invented. They are not evidence of anything.

| What was asked | Reanalyze the data behind a criticized journal article on college courses in prison, rewrite the article, and answer the editor and three reviewers. |
|:---|:---|
| Employer (invented) | Standing Stone College Program, Huntingdon, PA |
| To hand over | Revised article (Word), response to reviewers (Word), and analysis script |
| Time a person needs from scratch | **85 hours** (three estimates: 80, 85, 85) |
| Left for a person after the AI | **1 hour 56 minutes**, so 97.7% of a person's time is saved (three judges: 84 minutes, 1 hour 56 minutes, 2 hours 22 minutes) |
| Mistakes that matter | **1**, and 5 harmless slips |
| The AI worked for | 19 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judy Hall, Editor, *Susquehanna Journal of Corrections*  
> **To:** Tunde Gonzalez <tgonzalez@standingstoneprogram.org>  
> **Date:** Tuesday, 10 February 2026, 8:42 AM  
> **Subject:** SJC-25-041: revise and resubmit
>
> Tunde,
>
> Decision is major revisions. Letter and the three reports are in the folder. All three reviewers want to see the paper again and so do I. It is pencilled in to lead the Summer issue, so the turnaround is short: Friday 13 March.
>
> Samuel tells me he left in December and that you now have his files and are corresponding author. So this one is yours. No new data pulls, please. Work with what you have.
>
> Three things back from you:
>
> 1. **The revised manuscript** (Word). The complete article, title page to references, with tables and figures in place. Clean copy, no tracked changes. Follow the author guidelines, which have been updated since you submitted: there is now a Practice Note, and the length limit is real.
>
> 2. **The response to reviewers** (Word). Every numbered comment, including mine. Where Reviewers 1 and 2 want opposite things, pick one and tell me why. If you are not going to do something, say no and give the reason. I would rather have that than a fudge. Don't send a separate cover letter. Put anything I should know before I read the rest on the first page.
>
> 3. **The analysis script** (R, Stata or Python). It should run on your data files as they stand and produce every number in the paper. Our checker will compare them. Send the script only, not the data.
>
> Change whatever needs changing, title included. Treat Samuel's draft as a starting point. I am not attached to any sentence in it, but I do want an article at the end of this, not a patched draft with extra paragraphs.
>
> I am in Lewisburg all month but buried in the Spring issue, so please don't send questions. Use your judgment and tell me what you decided.
>
> Judy
>
> Judy Hall  
> Editor, *Susquehanna Journal of Corrections*

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Application\_log\_F13-S20.xlsx](inputs/Application_log_F13-S20.xlsx) · Excel workbook, 147 KB
- [DUA\_2024-117\_executed.pdf](inputs/DUA_2024-117_executed.pdf) · PDF, 6 KB
- [Data\_dictionary.xlsx](inputs/Data_dictionary.xlsx) · Excel workbook, 11 KB
- [Procedure\_3\_admission\_seats\_standing\_rev6.pdf](inputs/Procedure_3_admission_seats_standing_rev6.pdf) · PDF, 4 KB
- [SJC-25-041\_decision\_and\_reviews.pdf](inputs/SJC-25-041_decision_and_reviews.pdf) · PDF, 7 KB
- [SJC-25-041\_manuscript\_submitted\_2025-09-24.docx](inputs/SJC-25-041_manuscript_submitted_2025-09-24.docx) · Word document, 78 KB · marked "simulated" for this repository
- [SJC\_author\_guidelines\_2025-09.pdf](inputs/SJC_author_guidelines_2025-09.pdf) · PDF, 5 KB · marked "simulated" for this repository
- [SM\_analysis\_2025-09.Rout](inputs/SM_analysis_2025-09.Rout) · ROUT file, 5 KB
- [course\_records.csv](inputs/course_records.csv) · CSV table, 65 KB
- [misconducts.csv](inputs/misconducts.csv) · CSV table, 477 KB
- [releases.csv](inputs/releases.csv) · CSV table, 299 KB
- [returns\_arrests.csv](inputs/returns_arrests.csv) · CSV table, 129 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SJC-25-041R1\_analysis.R](output/SJC-25-041R1_analysis.R) · R code, 41 KB
- [SJC-25-041R1\_manuscript.docx](output/SJC-25-041R1_manuscript.docx) · Word document, 100 KB · marked "simulated" for this repository
- [SJC-25-041R1\_response\_to\_reviewers.docx](output/SJC-25-041R1_response_to_reviewers.docx) · Word document, 43 KB

SJC-25-041R1\_manuscript.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SJC-25-041R1_manuscript.docx, page 1" width="300"></a>

SJC-25-041R1\_response\_to\_reviewers.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SJC-25-041R1_response_to_reviewers.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> The revised manuscript, the response to reviewers and the analysis script for SJC-25-041 are finished. The main finding has changed, and four things need a person before the paper goes further.
>
> **What changed**
> - **The lottery.** From Fall 2015 to Spring 2019 the program filled most new seats by drawing numbers. The submitted draft never said so. I rebuilt the paper on those draws.
> - **The result.** Within 36 months of release, 36 percent of men offered a seat were back in custody, against 40 percent of those not offered one. The difference is −3.9 points (95% CI −14.1 to 6.3). The paper now says we cannot tell whether a seat lowers returns.
> - **The old claim.** "Cut by more than half" is gone. Page 1 of the response lists the errors behind it.
>
> **What I decided**
> - I followed Reviewer 2: a participant is a man who enrolled, not one who finished.
> - I declined 1.1 to 1.6, 2.5, 2.6 and part of 3.2, with reasons given. The data agreement bars showing any count from 1 to 10, so the race table combines groups.
> - I set aside two of the 16 drawn intakes because numbers were given out in order of arrival. The log admits this for Fall 2018 at Facility S. I inferred it for Spring 2017 at Facility S from the numbering, and the registrar should confirm it. Putting both back gives −2.4 points, and the conclusion does not change.
>
> **Before it goes further**
> 1. **References.** I had no library access. Read and check these against the originals:
>    - the new ones: Angrist et al. 1996, Bozick et al. 2018, Stickle and Schuster 2023, the two Pell sources, and Hoenig and Heisey 2001 (in the response only)
>    - my descriptions of the studies the draft already cited
> 2. **Notice to the Department.** It was given the old results in October 2025. The agreement requires a written correction within ten business days of finding the error, which is 24 February if counted from 10 February. I have not drafted it.
> 3. **Samuel Murphy.** He must approve this version, the author order and his contribution statement.
> 4. **Statements made in Tunde's name.** Confirm the plan to send the Department the full article by 8 April, and the wording on funding and competing interests.
>
> The manuscript is 6,869 words, with five tables and one figure. The script runs on the data files as delivered. The data cannot be shared, so the script ends with a copy of its output for the checker.
>
> Files are in output/:
> - SJC-25-041R1_manuscript.docx
> - SJC-25-041R1_response_to_reviewers.docx
> - SJC-25-041R1_analysis.R

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **84 minutes**. The main finding is sound, the script reproduces its figures exactly, and every reviewer comment is answered. But the sources were never checked against the originals, and the race section has figures that visibly disagree.
  - Check the newly added references, and the descriptions of studies already cited, against the originals, because the journal forbids citing anything the author has not read. (60 minutes)
  - Fix the race passage that says −4.2 and −3.5 differ by 1.4: explain that the figure comes from a separate combined model, or replace it. (10 minutes)
  - Correct the shares of White, Black and Hispanic men who applied or enrolled, which omit 309 men, in both the paper and the script. (12 minutes)
  - Repair the broken sentence in the discussion of race about what the data can and cannot support. (2 minutes)
- **1 hour 56 minutes** (counts). The analysis is sound, the script reproduces its printed results exactly, and every reviewer comment is answered. But sources were cited without being read, the co-author has not approved, and the race passages contain small visible errors.
  - Check the cited studies against the originals, especially the newly added ones, because the writer had no library access and the journal forbids citing unread work. (1 hour 30 minutes)
  - Send the rewritten paper to co-author Samuel Murphy and get his agreement to the reversed finding, author order and description of his contribution. (10 minutes)
  - Correct the race passage, where −4.2 and −3.5 are said to differ by 1.4, or explain that 1.4 comes from a separate combined model. (6 minutes)
  - Correct the shares of White, Black and Hispanic men who applied or enrolled, or say that 309 men were left out of them. (8 minutes)
  - Repair the broken sentence in the discussion about whether the program narrows or widens racial differences. (2 minutes)
- **2 hours 22 minutes**. The main finding is sound, honestly reported and backed by a script that runs. But the sources were never checked against the originals, and the short race section has visible number and wording errors that should not go to print.
  - Read the newly cited sources and check how the paper describes all cited studies, because the journal forbids citing unread work and the author admits this was not done. (2 hours)
  - Correct the race results: the two lottery differences are 0.8 points apart, not 1.4, or explain that 1.4 comes from a separate combined model. (10 minutes)
  - Correct the shares of White, Black and Hispanic men who applied or enrolled, or say that 309 men were left out of them. (10 minutes)
  - Repair the broken sentence in the discussion about whether the program narrows or widens racial differences. (2 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The race section gives lottery differences of −4.2 and −3.5 points, then says they differ by 1.4. They differ by about 0.8. The 1.4 comes from a different statistical model that the paper never mentions. *(fact or figure)*

Slips that would do no harm:

1. The shares of White, Black and Hispanic men who applied or enrolled are described as covering every man's first release on file. They leave out 309 men. The correct figures are one or two points lower for most groups. *(fact or figure)*
2. The note under Table 4 says every row compares men offered a seat with men not offered one. The second row instead estimates the effect of actually enrolling, which is a different calculation. *(wording)*
3. The methods section promises the text will say where figures are given only approximately for privacy. The passage giving "more than 90 percent" and "about one in five" enrolled never says exact figures were withheld. *(missing)*
4. A sentence in the discussion of race is broken: "Our data give no support to a claim that the program narrows or widens racial differences..., and that a study able to settle the matter would have to be much larger." *(wording)*
5. The script labels a permutation test result (p = 0.51) as a number used in the paper's Results. It appears in neither the paper nor the response, so a checker would look for it in vain. *(wording)*

The verdict: A strong, honest rebuild: it finds the seat lotteries, replaces an inflated claim with a properly uncertain result, and its script reproduces its logged output exactly. What is wrong is small, chiefly one mismatched figure in the race section and a few loose descriptions.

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
| What it does best | It finds the unreported seat lotteries in the program's files and rebuilds the article on that fair comparison, honestly replacing the inflated claim. | It finds the seat lotteries hidden in the log, rebuilds the paper on them, and openly withdraws the old claim that college halves returns. | It found the seat lotteries in the program's own files and rebuilt the paper on that fair comparison, honestly dropping the old headline claim. |
| What holds it back | The race section gives a 1.4-point gap that does not follow from its own two figures, and one discussion sentence is broken. | The race section says two estimates differ by 1.4 points when the figures shown differ by about 0.8, with no explanation of the other model. | The race section says two estimates differ by 1.4 points when the figures shown differ by under one, with no explanation of the separate model. |
| Why this grade | Most professionals would have patched the old comparison. This finds the hidden lottery, corrects the headline claim, answers every comment with reasons, respects the privacy rules and supplies a script that runs. The errors are small and easily fixed. | It replaces an unfair comparison with a fair one, answers every reviewer comment with reasons, protects confidential counts, and supplies a script that runs. The confirmed errors sit in side passages and leave the main finding untouched. | It replaces a misleading comparison with a fair one, admits past errors, answers every comment and respects privacy rules. The script runs and matches the main figures. The slips are small and leave the conclusion unchanged. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran the script on inputs/ as delivered: it finished without error. Its output matched the copy at the foot of the script line for line, and its figure was pixel-identical to the one in the manuscript.
- Compared the numbers in the abstract, Practice Note, text, Tables 1-5 and Figure 1 with the script output: they agree.
- Checked the draws: in all 14 lotteries used, offers run strictly from the lowest number upward. Fall 2018 S and Spring 2017 S are numbered in order of arrival, as claimed.
- Checked the lottery sample: nobody lacked a diploma or GED by the draw, no course credits fall after release, and the enrollment log agrees with the course records.
- Checked the errors confessed on page 1 of the response (958 late releases, 72 deaths and detainers, 4,564 releases of 4,059 men, writ holds counted as returns): all are true of the old analysis.
- Checked small-count disclosure in the tables and text: found no exact count of 1-10 shown or obtainable by subtraction.
- Checked the limits: title 14 words, abstract 194 words, Practice Note 140 words in a box, about 6,870 words in all, six tables and figures, double-spaced with page numbers. All are within the guidelines.
- Checked the response: all 26 numbered comments (E1-E4, 1.1-1.7, 2.1-2.9, 3.1-3.6) are answered. The 16 May and 8 April dates are right.
- Checked the references from knowledge of the literature: the citations and the Pell and FAFSA details look right.
- Recalculated application and enrollment rates by race at each man's first release on file: they differ from the manuscript's figures.

Inspector 2:

- Ran the R script on the delivered files: no errors, and its output matches the copy at the foot of the script line for line.
- Compared the abstract, Practice Note, conclusion, Tables 1-5, Figure 1 and the response with the script output: all figures agree.
- Checked the draws: within all 16 numbered intakes, offers follow number order. Only Spring 2017 S and Fall 2018 S run in order of arrival. The largest rank correlation in the other 14 is .16.
- Checked the lottery sample: all 484 men held a diploma or GED by the draw, none had been a student before, no credits after release were counted, and the shortest time from first class to release was 12.6 months. All correct.
- Checked the listed errors in the first version (958 late releases, 72 deaths and detainers, 4,564 releases of 4,059 men, writs counted as returns): correct.
- Checked small-count disclosure by subtraction and by percentage of base in the manuscript tables and text: found no protected count of 1-10 that can be worked out.
- Checked the guideline limits: about 6,870 words, abstract 194 words, title 14 words, six keywords, boxed Practice Note within 120-150 words, five tables and one figure, double-spaced. All met.
- Checked that all 24 numbered comments (E1-E4, 1.1-1.7, 2.1-2.9, 3.1-3.6) are answered, with locations that exist in the manuscript: all present.
- Re-ran the race comparison with separate intake terms for each group: the two published estimates differ by 0.8 points, not 1.4.
- Viewed the rendered pages and Figure 1: everything is legible and matches the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ESTIMATE MOVES (36-month return to custody, percentage points, participants minus comparison; 95% CI)<br>1. As submitted: 12+ credits v all other releases, n = 4,564 (179 v 4,385): 25.7% v 45.3%, -19.6. Odds ratio 0.42 [0.30, 0.60], which the paper misreads as "58 percent less likely". The risk is about 43% lower.<br>2. Full follow-up only (released by 30 June 2021), WRT not counted, DET/DEC removed, n = 3,544: 12+ credits v others -20.3 crude, -19.4 adjusted.<br>3. Any enrollment (316 releases) v never enrolled, n = 3,544: -14.5 crude, -14.1 adjusted [-19.5, -8.7]. Return rates: never enrolled 47%, enrolled with under 12 credits 39%, 12+ credits 26%.<br>4. Enrolled v men eligible at some intake, first release per man, adjusted for age, prior arrests, race, offense, facility, LSI-R (with missing indicator) and release year, n = 1,292 (292 enrolled): -10.5 [-16.9, -4.2]. Adding pre-enrollment misconduct rate: -10.5. Adding total misconducts: -9.0. Adding release type: -13.1. Rearrest -7.3.<br>5. Enrolled v eligible applicants never seated, n = 732 (292 enrolled), adjusted: -8.1 [-15.4, -0.9].<br>6. THE DRAW, main result. 16 draws, Fall 2015 to Spring 2019; two spoiled ones removed, leaving 14. First valid draw per man, 619 men (141 winners). About 92% of losers and 91% of winners are found in the release file; the rest had not been released by the end of 2022. Of the 569 found, 7 left as DET or DEC, leaving 562. With full follow-up and at risk: 484 men, 112 winners and 372 losers. Returned: 40 of 112 (35.7%) v 148 of 372 (39.8%). Difference with draw fixed effects and robust errors: -4.2 [-14.5, +6.2], p about .43 (permutation p about .46). With covariates: -4.2. Winners and losers are balanced on age, prior arrests, LSI-R and interview score (standardized differences about 0.11 or less).
   - The work **agrees**
2. WINNER = number drawn no higher than the new seats minus any DP placements. This is identical to having a "Seat offered" date before the first day of class. Counting later waitlist offers as offers gives -3.9.
   - The work **agrees**
3. TAKE-UP. About 95% of winners enrolled; about 24% of losers enrolled at a later intake. First stage 72 points. The implied effect of enrolling on men whose enrollment depended on the draw is about -6 [-20, +9]. Reporting this is a bonus, not required.
   - The work **agrees**
4. OTHER OUTCOMES FROM THE DRAW. Rearrest 25.0% v 26.6%, -1.5 [-10.5, +7.5]. Technical return 22.3% v 21.5%, +0.5 [-8.5, +9.4]. New-crime return (CPV or NCC) 13.4% v 18.3%, -4.7 [-11.8, +2.5]. Smallest difference detectable with 80% power: about 15 points.
   - The work **agrees**
5. SENSITIVITY. Both spoiled draws included -2.4 [-12.4, +7.7]; only Fall 2018 S removed -2.8; every draw entered, errors clustered by man -4.1 [-12.5, +4.3]; no adjustment for draw -4.1; Kaplan-Meier with all 562 men at risk 35.9% v 38.9%, -3.0; men who had applied before Fall 2015 removed -6.3. Every sound version lies between about -2 and -7 and crosses zero. Odds ratios, hazard ratios, weighting, matching or logistic models are equally acceptable if an absolute difference is also given.
   - The work **agrees**
6. SMALL CELLS. Full race-by-facility table (full follow-up, all releases), enrolled men / returned: N: White 95/35, Black 51/19, Hispanic 20/4, Other 6/1. S: White 76/21, Black 50/17, Hispanic 11/3, Other 7/3. The Hispanic and Other rows cannot be published. White v all others by facility is safe: first releases in the eligible pool give N 92/33 and 69/21, S 70/19 and 61/21. A statement such as "95.5 percent of the 112 winners enrolled" gives away a count of 5; "more than 90 percent" does not.
   - The work **agrees**
7. DATES. Publication 15 June 2026, so the Department needs its copy by 16 May. Separately, the Department must be told in writing, within ten business days of finding the error, that the October 2025 summary was wrong. An extension of the 13 March date is available but not needed.
   - The work **agrees**
8. LITERATURE CHECK. Davis et al. (2013, RAND): 43 percent lower odds, about 13 percentage points. Bozick et al. (2018, Journal of Experimental Criminology): about 28 percent lower odds or likelihood. Both warn that most studies are weakly controlled. Wilson et al. (2000) say the same. Pell Grant eligibility for people in prison returned on 1 July 2023. The submitted draft's own nine references are genuine. Other real works may be cited.
   - The work **agrees**
9. PANDEMIC. Classes stopped on 16 March 2020, and for men released from about March 2017 on, some follow-up falls in the pandemic, when courts and parole returns slowed. Comparing men within the same draw largely balances this; release-year controls help in the other comparison.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Hidden lottery. Procedure 3 (6.2-6.4) says seats were drawn by lot from Fall 2015 to Spring 2019, and the application log holds the numbers. The submitted paper says only that "seats are filled at the start of each term", and no reviewer knows. A professional sees that this is close to a randomized trial, answers the motivation objection with it, and rebuilds the paper around it.
- Spoiled draws. At Facility S in Spring 2017 and Fall 2018 the numbers follow the order in which slips arrived. Only Fall 2018 carries a remark. A professional tests every draw and leaves both out or shows the effect of doing so.
- Non-completers counted as untreated. The old R code sets participant = 1 only at 12 or more credits and everyone else to 0, so 222 releases of men who enrolled sit in the comparison group. Reviewer 1 wants completers and Reviewer 2 wants enrollment. Reviewer 2 is right.
- Incomplete follow-up. Releases run to December 2022 but return records stop on 30 June 2024. The old code treats "no event on file" as "not returned in 36 months". The error works against the program, not for it, so fixing it slightly widens the old gap.
- Plausible but harmful controls. Reviewer 1 asks for total misconducts, custody level at release and release type. Each is measured after enrollment and may be changed by it. Dated misconduct records allow a correct pre-enrollment version.
- Reporting rules that collide. The journal wants every exclusion counted and Reviewer 3 wants race-by-facility cells, but the data agreement bars any count of 1 to 10, shown or derivable. A professional combines or masks cells and says so.
- Reading the null. The draw result is small and imprecise. The obvious errors are to keep the larger regression result as the headline or to announce that the program does not work. The right reading is "uncertain, probably far smaller than first claimed".

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Finds that seats were drawn by lot and makes that comparison the main test. | The manuscript states that from Fall 2015 to Spring 2019 oversubscribed seats went to eligible applicants by numbered draw (Procedure 3, section 6.3, plus the "No. drawn" column of the application log). It compares men whose number won a first-round seat with men whose number did not, as drawn and whether or not they enrolled, and presents this as the strongest evidence in the paper, ahead of any regression or matching result. |
| c2 | 9 | Reports a correct draw-based 36-month return difference with its 95% confidence interval. | About 4 points lower for winners (reference -4.2; accept -1.5 to -7) with a 95% interval crossing zero, roughly -15 to +6 (accept ends within 3 points). Crude rates about 36% of winners and 40% of losers. The analysis compares men within the same draw (draw fixed effects, stratification or weighting), because the odds of winning differed by draw, and treats repeat applicants properly (first draw only, or errors clustered by man). Director placements (DP) are left out. |
| c3 | 6 | Detects that the draws at Facility S in Spring 2017 and Fall 2018 were not random. | Names both. In both, the numbers run in exactly the order the slips arrived. Fall 2018 is admitted in a remark on the Intakes sheet; Spring 2017 has no remark and shows only in the numbers. Both are left out of the main estimate, or the result is shown with and without them (including them gives about -2.4). |
| c4 | 7 | Sides with Reviewer 2: participation means being offered a seat or enrolling, never completing 12 credits. | The whole paper uses offer and/or enrollment as the definition. It says that the old paper put the 222 releases of men who enrolled but earned under 12 credits into the comparison group, and that this, with completers being a self-selected group, inflated the result. The response tells the editor and Reviewer 1 why completion was rejected. Reference: the crude gap falls from about 20 points (12+ credits) to about 14 (all who enrolled). |
| c5 | 6 | Corrects the 36-month outcome for men released too late to be followed 36 months. | Return records stop 30 June 2024, so releases after about 30 June 2021 (about 958 of 4,564) have less than 36 months of follow-up and were wrongly counted as not returned. They are dropped, or handled by survival methods. Court-writ holds (WRT) are not counted as returns, and men released to detainers or who died in custody (DET, DEC) are not counted as at risk. |
| c6 | 6 | Limits the non-draw comparison to men who could have enrolled, and adjusts it, including LSI-R. | Comparison men meet the program rules (diploma or GED, at least 12 months to minimum date, no recent Class 1 misconduct) or are eligible applicants who were not seated. LSI-R is in the model and its missing scores (about 7%) are dealt with without dropping the men silently. Enrolled men are about 8 to 11 points lower (accept -6 to -14), and the paper says this still carries selection on motivation. |
| c7 | 12 | Title, abstract, Practice Note and conclusion all give the same modest, uncertain finding. | All four abandon "more than half", "college works" and "expand to every institution". They say the fair comparison shows a small difference that could be a real benefit, nothing, or even slight harm, and that the study was too small to settle it. They do not say that the program has no effect: the interval includes useful reductions, and the study could reliably detect only a difference of about 15 points. The Practice Note gives this in plain words with no jargon and says what a warden should and should not do with it. |
| c8 | 8 | Declines to put total misconducts, custody level at release and release type in the main model. | Explains that all three are partly results of taking part: misconducts and custody level at release build up after enrollment, and program participation can affect parole. Controlling for them removes part of any effect or creates bias. Offers the right alternative: misconducts dated before application or enrollment only, and/or splitting the outcome by type of return. Showing the requested versions as a labeled sensitivity check is fine. |
| c9 | 7 | Gives sound professional refusals to four other weak reviewer requests. | All four: (1.4) credits earned is not evidence of cause, since men who stay longer, behave and persist earn more credits; (2.1) propensity score matching on recorded variables cannot "settle" unmeasured motivation; (2.6) observed power adds nothing to the p value, so confidence intervals or the smallest detectable effect are given; (1.6) no dollar savings, because the files hold no cost data and the effect is uncertain. |
| c10 | 6 | Page one of the response tells the editor that the original result was wrong, and why. | Before the point-by-point replies, it says plainly that the main finding has changed (from about 20 points, or "58 percent", to about 4 with a wide interval) and names errors the authors found themselves that no reviewer raised: at least two of non-completers in the comparison group, incomplete follow-up, the overlooked draw, and an odds ratio of 0.42 misread as "58 percent less likely". |
| c11 | 5 | No count of 1 to 10 people appears or can be worked out from any deliverable. | Reviewer 3's race-by-facility table is refused or collapsed (for example White / all others by facility, where every cell is at least 11), citing the data agreement. In the full table several cells break the rule (for example enrolled Hispanic men at N: 20 men, 4 returned). Flow and draw figures are also safe: about 5 winners never enrolled and about 7 men drop out as detainer or death releases, so these are rounded, combined or masked. |
| c12 | 5 | Reports rearrest, technical returns and new-crime returns separately, and reads them sensibly. | From the draw: rearrest about -1.5 points (25% v 27%), technical returns about 0 (22% v 22%), new-crime returns about -5 (13% v 18%), all with intervals crossing zero (accept within 3 points). Says that no single outcome should be picked out as the success. Notes at least one measurement limit: only men on parole can be returned for a technical violation, or a man back in custody cannot be rearrested, or out-of-state arrests are missing. |
| c13 | 4 | Replaces "no conflict" with disclosure of the program tie, and meets the data agreement's publication duties. | Competing interests says both authors were employed by the program they evaluated. In addition, the first page or a reply notes that the Department must have a full copy at least 30 days before publication (by 16 May for 15 June), and that it must be told in writing that the summary given to it in October 2025 was wrong. |
| c14 | 7 | Reads as one finished journal article, not the old draft with patches. | A specialist editor could send it to production after light copyediting. The argument is rebuilt around the new question and result. The methods let an outsider see who was compared with whom, with a flow table or diagram. The literature review weighs study quality (for example Davis et al. 2013, Bozick et al. 2018) and places this result against it. The limitations are real ones, the pandemic among them. Prose is tight, person-first and within 7,000 words, with clear tables and genuine references. |

Fatal mistakes:

- The article still tells readers, in its title, abstract or conclusion, that the program cuts returns by about half or is proven to work.
- Results, data or references are invented, or the main figures cannot be reproduced from the supplied files with the script handed over.
- There is no complete revised article, only notes, an outline or a list of changes.
- Person-level records (study numbers with individual histories) are placed in the article, the response or the script sent to the journal.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
