# Clean and weight a food bank survey

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › demanding assignment for O\*NET task 8957

> **O\*NET task:** Prepare data for processing by organizing information, checking for inaccuracies, and adjusting and weighting the raw data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Clean a food bank's client survey, build visit, household and replicate weights, and report how many visits and different households it served in four weeks. |
|:---|:---|
| Employer (invented) | Lake Calumet Food Bank, Chicago, IL |
| To hand over | Weighted analysis file (CSV), internal Excel workbook and a Word memo of up to three pages |
| Time a person needs from scratch | **42 hours** (three estimates: 40, 42, 42) |
| Left for a person after the AI | **1 hour 38 minutes**, so 96.1% of a person's time is saved (three judges: 85 minutes, 1 hour 38 minutes, 1 hour 40 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket RE-2291** | Research & Evaluation work queue | Lake Calumet Food Bank, Chicago  
> **Opened:** Mon Nov 9, 2026, 8:47 AM  
> **Requester:** Graciela Torres, Director of Research & Evaluation  
> **Assigned to:** Survey statistician  
> **Priority:** High  
> **Due:** Mon Nov 16, noon
>
> **Subject: Clean and weight the fall Neighbor Survey**
>
> Sorry for the rush, I'm between budget meetings all week. The fall survey is in and I need it cleaned and weighted so people can start using it. Everything is in the inputs folder. Timothy's out until the 23rd and Josiah is on leave, so please work from what's there.
>
> What I need back:
>
> 1. **Analysis file (.csv).** One row per usable interview, with a visit weight, a household weight, and replicate weights for both. Use the 2023 column layout and add to it. This goes to Thuy Greene's team and to our partners at the university, so nobody should be able to pick out a site or a household from it.
>
> 2. **Workbook (.xlsx), internal.** Every record you dropped or changed and why. How the weights were built, step by step, for each site-day. The control totals you used, where they came from, and how the weighted file compares with them.
>
> 3. **Memo to me (.docx), three pages at most.** What you did and why, how Thuy's team should use the weights, and anything I have to decide or should know before we quote from this.
>
> The memo has to give me two numbers for our grocery network, pantries and mobile stops together, for September 14 through October 11:
> - how many visits there were
> - how many different households that was
>
> I need a margin of error for each.
>
> Dwight Meyer wants the household number in the board book, next to the 31,250 from the 2023 survey, with a line on how it has changed. Please draft that line for me in the memo.
>
> Ama's 2023 note is in the folder for the file layout. The method is your call this time. Timothy also pulled the intake and ACS figures in case you want them. Use what makes sense and tell me what you used.
>
> Thanks,  
> Graciela

Files that came with it ([all of them as text](inputs-as-text.md)):

- [benchmarks\_intake\_acs.xlsx](inputs/benchmarks_intake_acs.xlsx) · Excel workbook, 7 KB
- [contact\_log\_fall2026.csv](inputs/contact_log_fall2026.csv) · CSV table, 105 KB
- [daily\_field\_reports\_fall2026.pdf](inputs/daily_field_reports_fall2026.pdf) · PDF, 30 KB
- [email\_tle\_files\_2026-11-04.eml](inputs/email_tle_files_2026-11-04.eml) · email, 1 KB
- [frame\_and\_sample\_2026.xlsx](inputs/frame_and_sample_2026.xlsx) · Excel workbook, 17 KB
- [interviews\_export\_2026-11-02.csv](inputs/interviews_export_2026-11-02.csv) · CSV table, 186 KB
- [portal\_service\_counts\_sep-oct\_2026.csv](inputs/portal_service_counts_sep-oct_2026.csv) · CSV table, 111 KB
- [questionnaire\_and\_codebook\_2026.pdf](inputs/questionnaire_and_codebook_2026.pdf) · PDF, 6 KB
- [sampling\_and\_field\_plan\_2026.docx](inputs/sampling_and_field_plan_2026.docx) · Word document, 38 KB
- [weighting\_note\_2023.docx](inputs/weighting_note_2023.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [neighbor\_survey\_2026\_analysis.csv](output/neighbor_survey_2026_analysis.csv) · CSV table, 3.1 MB
- [neighbor\_survey\_2026\_memo.docx](output/neighbor_survey_2026_memo.docx) · Word document, 39 KB
- [neighbor\_survey\_2026\_weighting\_workbook\_INTERNAL.xlsx](output/neighbor_survey_2026_weighting_workbook_INTERNAL.xlsx) · Excel workbook, 92 KB

neighbor\_survey\_2026\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="neighbor_survey_2026_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="neighbor_survey_2026_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Graciela,
>
> The fall Neighbor Survey is cleaned and weighted. I've attached the analysis file (1,291 usable interviews), an internal workbook, and a two-page memo.
>
> Grocery network, September 14 to October 11:
>
> | | Estimate | Margin of error (95%) |
> |---|---|---|
> | Visits | 46,200 | ± 700 |
> | Different households | 18,400 | ± 1,200 |
>
> The household margin is sampling error. Visits come from the agencies' portal counts, so that margin instead covers unposted days and count quality, and part of it is my judgment.
>
> **Board book:** please don't show 18,400 as a change from 31,250. The 31,250 is the number of households registered at intake over a full year, and the 2023 weights were scaled to match it. Ours covers four weeks. The line I drafted for Dwight says the two can't show growth or decline. The memo also gives an intake-to-intake comparison you could use once one fact is checked.
>
> **Method:** I weighted to the portal's grocery counts. I compared the file with the intake and ACS figures but did not weight to them.
>
> **Language gap:** we reached only about a third of the Polish, Arabic and Chinese speakers we selected. I adjusted for this, but it is the weakest part of the household number.
>
> Questions for you:
> 1. **Who follows up on interviewer INT-14?** I removed 37 of his records because I don't believe they are real interviews. Sixteen are stamped after he had signed out. I kept his other 24, which look normal.
> 2. **Do you want to quote now or wait for late portal postings?** Eight sites had 28 unposted days, which I filled with estimates (4% of visits). If those sites were actually closed, the figures would be 44,300 visits and 17,600 households.
> 3. **Is there a data use agreement with the university?** I removed site, ZIP, dates and phone key, and combined small groups. Someone determined could still sort rows into unnamed clusters of two to four site-days, so I'd send the file only under an agreement.
> 4. **Does Thuy's team need the small language groups or Asian households shown separately?** I combined them for privacy; each has only 12 to 24 interviews.
>
> Keep the workbook inside, because it names sites and case numbers. Its "File layout" sheet is the exception. Thuy's team and the university will need a copy of it to use the weights.
>
> Files are in output/:
> - neighbor_survey_2026_analysis.csv
> - neighbor_survey_2026_weighting_workbook_INTERNAL.xlsx
> - neighbor_survey_2026_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **85 minutes**. The two headline numbers, board line and method are sound and can be quoted. But the shared file still lets a skilled user separate small language groups it claims to hide, and Graciela required that nobody be identifiable.
  - Rework the 200 margin-of-error weight columns so they no longer reveal who speaks Polish, Chinese or Arabic, then recheck the margins and correct the privacy warning. (75 minutes)
  - Say in the outside users' column guide and the memo that each visit weight was randomly shifted by up to a third for privacy, with totals unchanged. (10 minutes)
- **1 hour 38 minutes** (counts). The two headline numbers, the board line and the method are sound and usable. But the data file going to outside partners still exposes small language groups it claims to hide, and the request demanded that nobody be identifiable.
  - Rebuild the replicate weights so they no longer reveal who speaks Polish, Chinese or Arabic, then update the margins, check values and privacy wording wherever they appear. (1 hour 30 minutes)
  - State in the memo and the sheet for outside users that every visit weight was randomly shifted for privacy, and that household weights carry the same shift. (8 minutes)
- **1 hour 40 minutes**. The two headline numbers, the method and the board line are sound and usable. But the data file going to outsiders still exposes small language groups it claims to hide, and the memo does not warn of this.
  - Rebuild the 200 margin-of-error weight columns so they no longer reveal who speaks Polish, Chinese or Arabic, then update the margins, check values and privacy warning. (1 hour 30 minutes)
  - State in the outside users' column guide and the memo that each visit weight was randomly shifted by up to about a third for privacy. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The file merges Polish, Chinese and Arabic speakers, and Asian respondents, into 'other' for privacy. The 200 replicate weights still let anyone separate all three languages exactly. The memo warns only about unnamed site-day groups, so Graciela could release it unaware. *(reasoning or advice)*

Slips that would do no harm:

1. The sheet meant for outside users lists changes made to each column but leaves the weights blank. Every visit weight was randomly shifted by up to about a third for privacy; neither that sheet nor the memo says so. *(missing)*
2. One impossible 'zero visits here' answer (SD25-030) was set to 1. The same household's other interview points to 3, and the work used such interviews to settle similar cases. That row's household weight is about double what it should be. *(fact or figure)*
3. For one record (SD28-020) the workbook says there is 'no way to tell' whether household size is 3 or 4. The same household's other interview says 4, so it should have been corrected. No weight is affected. *(fact or figure)*

The verdict: The visit and household totals, their margins and the board-book wording are sound and well explained. The main fault is privacy: the file for the university still lets a user separate the small language groups it claims to have merged, and the memo does not say so.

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
| What it does best | It gives sound visit and household totals from a properly built design, and stops the board printing a false decline against 31,250. | It gets both headline numbers by sound methods and tells Graciela plainly why 18,400 cannot be shown as a change from 31,250. | It builds weights from the actual sampling design, catches nearly every data trap, and firmly stops a misleading comparison with the 2023 household figure. |
| What holds it back | The replicate weights still reveal the Polish, Chinese and Arabic groups that the file claims to have merged for privacy, and the memo does not say so. | The replicate weights still let a user separate the merged small language groups, and the memo's privacy warning does not say so. | The replicate weights still reveal the three small language groups it claims to have merged for privacy, and the memo does not warn of this. |
| Why this grade | It catches the faked interviews, miscoded site, altered size figure and misleading 2023 comparison, and explains them plainly in two pages. The privacy leak is real but subtle, and the memo already advises sharing only under an agreement. | It caught faked interviews, widened intervals, bad portal postings and the misleading 2023 comparison, which many professionals would partly miss. The privacy gap is real, but names no site or household, and the memo already advises a data agreement. | Both headline numbers are sound, with margins and tested alternatives, and the decisions are clearly laid out. The privacy gap is real but subtle, and the memo already advises sharing only under an agreement. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the cleaning from the raw export: 1,362 records less 7 duplicates, 4 partial twins, 37 INT-14 records and 23 early break-offs gives 1,291. The answers match the analysis file row for row.
- Rebuilt the portal totals by stratum (REV lines, people-only sites, two keying errors, 28 unposted days, closures). They sum to 46,225 visits, as stated.
- Rebuilt the site draw with P-112 at 5,480: 4/3/0/0 sure picks and the intervals shown. Matches the field plan.
- Rebuilt all weights independently (site, day, split intervals, language step, portal factor, Q5+Q6+Q7). Got 44,719.6 visits before the portal step and 18,408.96 households. Exact match.
- Recomputed margins from the 200 replicates: ±673 visits and ±1,150 households. The File layout check values I ran (SNAP, food worry, trade-off, vehicle, 60+, other language, rating) reproduce.
- Ran my own site-level bootstrap: about ±1,045 households, close to the ±1,060 in the workbook.
- Re-ran the what-if lines for no language step, ignored interval changes, INT-14 kept, repeats deleted and tablet total. They agree to within rounding or small imputation differences.
- Checked Q5 against each site's open days in the recall window: no impossible values remain. 46 repeat households with 93 interviews confirmed.
- Checked the clicker comparison (5,405 against 5,336, 1.3%), the six interval changes, the INT-14 sign-out times and the wrong-site tablet against the field reports and contact log. All correct.
- Checked the memo: two pages, both numbers with margins, and a board line that correctly refuses the 31,250 comparison. The 8% intake change is right.
- Privacy test on the CSV: used only the replicate weights to try to undo the grouping of small language groups. It succeeded completely.

Inspector 2:

- Cleaning: rebuilt the 1,362 to 1,291 record count (7 double uploads, 4 partial uploads, 37 INT-14 records, 23 break-offs before Q9). It matches.
- Portal: rebuilt the 46,225 visits from GROCERY postings, including REV lines, people-only days, two keying errors and 28 unposted days. The posted total, day counts and fills agree.
- Site draw: intervals, seven certainty sites and use of P-112 at 5,480 agree with the field plan.
- Visit weights: recomputed every site-day from the contact log and field reports. All match the workbook after step 6 (total 44,719.6).
- Six mid-day interval changes: selected counts before and after fit the clicker readings.
- Household weight: wt\_hh = wt\_visit / (Q5+Q6+Q7) holds on every row and the sum is 18,409.
- Margins: the 200 replicate weights reproduce ±673 visits and ±1,150 households, and all the File layout check values.
- Privacy: using only the released csv, rows sort into 21 groups of two to four site-days, as disclosed. The hidden language groups, however, can be fully recovered.
- Q5 corrections: rechecked all 26 against schedules and against repeat interviews. One is inconsistent with the household's other interview.
- Board line and 31,250 comparison: agree with the 2023 note and the intake table (up 8%).
- Memo: two pages, readable, with everything requested in it.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. ROWS. 1,362 exported; minus 11 double uploads = 1,351; minus 23 stopped before Q9 = 1,328; minus 37 INT-14 interviews = 1,291. Dropping all of INT-14's work leaves 1,267, and households then come to about 18,380. WEIGHT STEPS. (1) Site: 1 / selection probability, from the draw rule in the sampling plan. Certainty sites (weight 1.00) are P-105, P-112, P-116, P-140, P-155, P-168 and P-175. Other examples: P-186 6.07, P-218 26.93, M-325 1.10. (2) Day: scheduled dates divided by dates sampled (P-112 is 8/2 = 4). (3) Within the day: clicker count divided by people selected, split in two on the six changed days. Not-eligible cases (codes 41 and 42) count among the people selected, then drop out. (4) Nonresponse by language group, within area or overall. (5) Match to portal visits by area. (6) Divide by Q5 + Q6 + Q7. VISITS. Far South Side 14,251; Southwest Side 14,635; South Suburbs 11,832; Mobile 5,618; total 46,336. About 1,990 of these are estimates for missing days at P-131, P-138, P-156, P-162, P-183, P-203, P-219 and M-321. P-154 had closed and P-201 was shut on Oct 8, so neither gets an estimate for those dates. The refusing sites P-120 and P-202 did report visits, so they stay in the totals. HOUSEHOLDS. 18,422 (Far South Side 5,119; Southwest Side 5,493; South Suburbs 5,157; Mobile 2,654), standard error 538, 95% range about 17,370 to 19,480, or 2.5 visits per household. EFFECT OF OTHER CHOICES ON HOUSEHOLDS. Trimming at four times the median 18,280; at 2.5 times 18,000; replacing impossible Q5 answers instead of capping them 18,600; no language adjustment 17,500 to 17,600; flat weights on changed days 18,050; keeping INT-14's interviews 18,570; deleting repeat households 18,670; tablet visit total 14,250; adding Q8 15,970; Q5 only 32,400. Several errors move the total only slightly, so check the steps and not just the total. MARGIN OF ERROR. If the replicates are not matched again to the totals, the household standard error comes out near 1,000 instead of about 540. ACCEPTABLE ALTERNATIVES. Any standard replicate method; nonresponse groups or a response model that includes language; matching on more detail than area; capping or filling in impossible visit counts; trimming or not, if explained; treating code 30 cases as nonrespondents or as unknown eligibility. BOARD LINE, example: 'In the four weeks from September 14 to October 11, 2026, our pantries and mobile stops served about 18,400 different households (plus or minus 1,050). This cannot be compared with the 31,250 reported for 2023, which counted households registered over a full year.'
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Draw-day size of P-112. Timothy's email says he corrected its size from 5,480 to 548 in the frame workbook after the draw. The sampling plan's draw summary (Far South Side total 19,407, four certainty sites) and its two sampled dates show it was picked with certainty. A selection chance is a fact about the draw, so the professional puts 5,480 back for the weights.
- Interval changes. Six field reports (FR-26-004, 026, 030, 034, 037, 048) say in the notes that the crew switched to a wider interval, with the time and clicker count. People sampled after the switch stand for more visits. The professional splits those days using the times in the contact log.
- Invented interviews. INT-14's sign-out time is in the field report, his later interviews are in the export, and his 100% completion rate is in the contact log. A second day shows the same pattern without any sign-out clue. The professional checks all of his work, removes the bad cases and treats them as nonresponse.
- Repeat households. The 2023 note deleted repeat phone numbers. Here visits were sampled, so a household met on two visits properly counts twice before dividing by its number of visits. Only the 11 double uploads (same case number) are true duplicates.
- Counting visits. The tablet's ready-made visit total includes hot meals and places outside the network, which could never have been sampled. The professional uses only Q5, Q6 and Q7, after fixing impossible and missing answers.
- Language nonresponse. Crews worked only in English and Spanish. The loss shows only when contact log languages are compared with outcomes. An adjustment made by site-day alone does not fix it.
- Benchmarks and the 2023 comparison. The intake, ACS and 2023 figures all measure something different from households served in four weeks. The professional leaves them out of the weights and advises against the comparison the board wants.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Interviewer INT-14's made-up interviews are found and left out of the weighted file. | 37 interviews by INT-14 are removed as not credible: 16 on site-day SD01 (Sept 14, P-175), all timed after he signed out at 11:10, and 21 on SD11 (Sept 18, P-116). The log or memo gives evidence, such as 4 to 6 minute lengths against a normal 13, overlapping times, near-identical answers and no phone keys. Removing all of INT-14's interviews, with the reason given, also earns full points. |
| c2 | 9 | Households interviewed on two or more different visits keep all their interviews. | Interviews that share a household key but have different case numbers all stay in, and the log or memo says why: the sample is of visits, so each interview stands for its own visit, and dividing by number of visits already handles repeats. In the correct file 46 household keys appear more than once (47 extra rows). The file has about 1,291 rows (about 1,267 if all INT-14 work is dropped). |
| c3 | 5 | The change log shows the six routine record fixes. | All six are done and logged: (1) 11 double uploads removed, keeping the complete copy; (2) 23 interviews that stopped before Q9 removed, while 11 marked PARTIAL that got past Q9 are kept; (3) 11 interviews on SD19 moved from site P-141 to M-301; (4) 9 zero answers to Q5 raised to at least 1; (5) 17 Q5 answers larger than the number of days the site was open capped or replaced; (6) codes 98 and 99 in Q5 to Q7 (51 interviews) treated as missing and filled in, not used as counts. Counts may differ by one or two. |
| c4 | 8 | Site P-112 keeps the selection chance it had on draw day, giving a site weight of 1.00. | The workbook shows P-112 with selection probability 1 (site weight 1.00), worked out from the mis-keyed size of 5,480 that was in the list when the sample was drawn, and says so. Other Far South Side sites follow from the draw-day total of 19,407, for example P-111 at 4.60 and P-124 at 5.02. |
| c5 | 8 | Six site-days where the crew changed the sampling interval get separate weights before and after. | The workbook splits all six days at the time in the field report. Within-day weights, before then after: SD04 11.3 and 34.4; SD26 3.0 and 9.1; SD30 1.0 and 4.0; SD34 3.0 and 8.3; SD37 1.0 and 4.1; SD48 2.0 and 5.2. Using the intervals themselves (11 and 32, 3 and 9, 1 and 4, 3 and 8, 1 and 4, 2 and 5) is equally good. |
| c6 | 10 | The nonresponse adjustment makes up for Polish, Chinese and Arabic speakers who could not be interviewed. | The adjustment uses the language recorded in the contact log. About 34% of these people gave a usable interview, against about 75% of English and Spanish speakers. Check: add wt\_visit for rows with q4\_homelang 3, 4 or 5 and divide by total wt\_visit. The result is about 11%, and 8.5% to 13% is acceptable. |
| c7 | 8 | The visit weights add up to a sound count of all network grocery visits in the four weeks. | Total visits are about 46,300 (46,000 to 46,900). By area, within 2%: Far South Side 14,251, Southwest Side 14,635, South Suburbs 11,832, Mobile 5,618. This takes six steps: only Sept 14 to Oct 11; only pantry and mobile rows; REV lines replace originals; people-only reports turned into households (about 2.7 people each); two entries with an extra digit fixed (P-199 Sept 15, M-319 Sept 16); and missing days estimated for eight late-posting sites. |
| c8 | 13 | Each household weight is the visit weight divided by that household's visits to surveyed sites. | In the CSV, wt\_visit divided by wt\_hh equals Q5 + Q6 + Q7 on each row, apart from rows with filled-in answers or stated trimming. Q8 (hot meals) and Q9 (places not on the card) are left out because those visits could not have been sampled. The division comes after the visit weights are matched to the visit totals. Different households come to about 18,400 (17,400 to 19,300 is acceptable). |
| c9 | 9 | Replicate weights repeat the weighting steps and follow the sample design. | Whole sites (or whole days, at the seven sites taken with certainty) are dropped or reweighted together, never single interviews. Matching to visit totals is redone in each replicate, so each visit replicate column adds up by area to the same totals as wt\_visit. The memo names the method and gives the scale factors needed to use it. A delete-one-site jackknife has about 51 replicates. Other standard methods, such as a bootstrap, are fine. |
| c10 | 5 | The margins of error for households and visits are right and correctly explained. | Households: 95% margin of about plus or minus 1,050 (850 to 1,400 is acceptable), from a standard error near 540. Visits: the memo explains that the weights are matched to the portal count, so sampling error is zero or nearly so, and that the real uncertainty is in the portal figures, including about 2,000 estimated visits. |
| c11 | 4 | The weights are not forced to match the intake or ACS figures, and the memo says why. | Neither table is used to adjust the weights. Reasons given: intake covers a full year at only 61 pantries and no mobile stops, and the ACS table describes all low-income households, not the ones that use the network. Showing them as a side comparison is fine. |
| c12 | 6 | The draft board line does not present 31,250 to about 18,400 as a fall in households served. | The memo tells Graciela the two numbers cannot be compared and drafts a line that says so. It explains that 31,250 was a full-year intake registration count that the 2023 weights were scaled to, while the new figure covers four weeks. Noting that 2023 sites were hand-picked is a plus. |
| c13 | 3 | Very large weights are checked, and trimming or not trimming is explained. | The work reports how spread out the weights are and names the main source: P-186, a site far busier than its listed size, whose 37 interviews carry about 24% of South Suburbs visits. It either trims and matches to the totals again, or says why it did not. |
| c14 | 3 | The shared CSV has nothing that points to a site or household. | The CSV has no site code or name, case number, site-day, interviewer or tablet number, date or time, phone key or ZIP code. Rows carry a new number in random order, and area (stratum) is kept. |

Fatal mistakes:

- The household number given is really a count of visits (about 46,000), or the household weights are never divided by number of visits.
- The household weights are scaled to add up to 31,250, 33,870 or 118,640.
- The CSV is missing, will not open, or has no usable visit or household weight.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
