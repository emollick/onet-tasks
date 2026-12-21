# Estimate a mentor program's effect on turnover

[All jobs](../../../README.md) › [Science](../../README.md) › [Social Science Research Assistants](../README.md) › demanding assignment for O\*NET task 12955

> **O\*NET task:** Perform descriptive and multivariate statistical analyses of data, using computer software.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Analyze HR, enrollment and survey records to estimate how much a mentoring program cuts new-hire turnover, and answer a funder's four questions. |
|:---|:---|
| Employer (invented) | Halvorsen Homes & Services, Minneapolis, MN |
| To hand over | Two-page Word memo, Excel results workbook and analysis code |
| Time a person needs from scratch | **30 hours** (three estimates: 28, 30, 32) |
| Left for a person after the AI | **55 minutes**, so 96.9% of a person's time is saved (three judges: nothing, nothing, 25 minutes; three more on the confirmed mistakes: 48 minutes, 55 minutes, 67 minutes) |
| Mistakes that matter | **4** |
| The AI worked for | 1 hour 59 minutes, in 2 goes: the first was cut off after 70 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Applied Research service desk, Halvorsen Homes & Services**
>
> **Ticket:** AR-2026-0387  
> **Opened:** Tue Nov 10, 2026, 11:52 AM  
> **Requester:** Judy Contreras, Director of Applied Research  
> **Assigned to:** Research Assistant queue  
> **Priority:** High  
> **Due:** Wed Nov 18, end of day  
> **Subject:** FYT turnover analysis for the Ostby renewal
>
> Between meetings, so this is short. The Ostby Family Foundation is deciding on the second First Year Together grant and wants our numbers, not just Henry's. Vernon's email is attached and has the panel's four questions. His slides are in there too.
>
> What I need from you:
>
> 1. A descriptive profile of the direct-care hires: who joined, who didn't, how many left and when.
> 2. 12-month retention by hire year, 2022 through 2025.
> 3. How much FYT changes turnover. One headline estimate with a range, and what it means at 12 months and in departures prevented per year. I have to defend this in front of Ngozi Fisher, so run whatever you need to be sure of it.
> 4. The shift question, yes or no. Henry wants to put the whole second grant into evenings and nights.
>
> Control for the usual things: age, experience, job, shift, hours, pay. Put the 90-day pulse score in too, since Vernon's people like it.
>
> If our number doesn't match Henry's, tell me why in words I can repeat to him. He'll be in the room.
>
> Send back:
>
> - **Memo to me, Word (.docx), two pages max.** Answers first. I'll lift sentences from it for my reply to Vernon.
> - **Results workbook, Excel (.xlsx).** Every number in the memo should be findable in it, plus the models behind them and whatever checks you ran.
> - **Your analysis code**, whatever you use (.R, .py, .do, .sas), so someone else can rerun it.
>
> Malia pulled the HR extract on Oct 19, and her data dictionary covers all three data files. Everything else is from Henry's shared drive. I'm in budget hearings through Thursday and won't see messages, so make the calls you need to make and tell me what they were.
>
> Thanks, JC
>
> **Attachments (9):** HRIS_direct_care_extract_2026-10-19.csv, HRIS_data_dictionary.xlsx, FYT_enrollment_log.csv, pulse_90day_responses.csv, FYT_community_tracker.xlsx, FYT_program_manual_v2.1.docx, FYT_start_order_memo_2023-05-19.pdf, FYT_results_slides_Oct2026.pptx, Ostby_Foundation_panel_questions.eml

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FYT\_community\_tracker.xlsx](inputs/FYT_community_tracker.xlsx) · Excel workbook, 7 KB
- [FYT\_enrollment\_log.csv](inputs/FYT_enrollment_log.csv) · CSV table, 104 KB
- [FYT\_program\_manual\_v2.1.docx](inputs/FYT_program_manual_v2.1.docx) · Word document, 38 KB
- [FYT\_results\_slides\_Oct2026.pptx](inputs/FYT_results_slides_Oct2026.pptx) · PowerPoint slides, 46 KB
- [FYT\_start\_order\_memo\_2023-05-19.pdf](inputs/FYT_start_order_memo_2023-05-19.pdf) · PDF, 4 KB
- [HRIS\_data\_dictionary.xlsx](inputs/HRIS_data_dictionary.xlsx) · Excel workbook, 8 KB
- [HRIS\_direct\_care\_extract\_2026-10-19.csv](inputs/HRIS_direct_care_extract_2026-10-19.csv) · CSV table, 892 KB
- [Ostby\_Foundation\_panel\_questions.eml](inputs/Ostby_Foundation_panel_questions.eml) · email, 2 KB
- [pulse\_90day\_responses.csv](inputs/pulse_90day_responses.csv) · CSV table, 84 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FYT\_analysis.py](output/FYT_analysis.py) · Python code, 72 KB
- [FYT\_results\_workbook.xlsx](output/FYT_results_workbook.xlsx) · Excel workbook, 107 KB
- [FYT\_turnover\_analysis.py](output/FYT_turnover_analysis.py) · Python code, 58 KB
- [FYT\_turnover\_memo.docx](output/FYT_turnover_memo.docx) · Word document, 41 KB
- [FYT\_turnover\_results.xlsx](output/FYT_turnover_results.xlsx) · Excel workbook, 60 KB

FYT\_turnover\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FYT_turnover_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="FYT_turnover_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Judy, the memo (two pages), results workbook and analysis code are done.
>
> **Answers for Vernon**
> 1. **Effect on turnover:** Opening FYT at a community lowers the rate at which new direct-care hires leave in their first year by about 15% (95% range: 3% to 25%).
> 2. **In people:** About 61 of 100 new hires are still here at twelve months with FYT, against about 57 without. That is roughly 65 fewer departures a year (range: about 10 to 120).
> 3. **Trend:** Retention rose from 45% for 2023 hires to 59% for 2025 hires, and FYT explains about 3 of those 14 points. Henry's 70% for 2022 is wrong, because our HR file leaves out anyone who quit before January 1, 2023. My estimate is about 42%, on thin data.
> 4. **Evenings and nights only:** No. The difference between shifts could easily be chance, and nights look like days.
>
> **Why we don't match Henry:** Graduates have already lasted about seven months. Among people who got that far, 88% of graduates reach twelve months, and so do 87% of those who never enrolled. The memo has wording you can repeat to him.
>
> **Calls I made**
> - **Pulse score:** I left it out of the headline, though you asked for it. It is sent on day 90, after 59% of first-year leavers have gone, and FYT itself raises it. The version with it is in the workbook.
> - **Start dates:** I used the May 2023 lottery order. Victory Terrace was moved up because its exits were high, and Coon Rapids started a year late. Actual dates would give 22%, but I wouldn't quote that. Tell Ngozi about both before she finds them.
> - **Pay and hours:** I used the figures at hire, not current ones.
>
> **Two sets of results in the folder:** `output/` also holds `FYT_turnover_analysis.py` and `FYT_turnover_results.xlsx`, an earlier analysis of this ticket that I didn't write.
> - It puts the effect at 17% and about 85 departures a year, mostly because it leaves out 2022 hires. It also finds no proven shift difference.
> - I left both files alone. Please don't mix its numbers with mine.
> - Its workbook mentions a memo I couldn't find. If that memo had the same filename as mine, I may have saved over it.
>
> **Before you reply:** ask Malia whether 2022 separations can be pulled from the system used before HRIS. That is the only way to get a true 2022 figure.
>
> Files are in output/:
> - FYT_turnover_memo.docx
> - FYT_results_workbook.xlsx
> - FYT_analysis.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All four panel questions get clear, cautious, traceable answers. The lottery-date choice and the alternative results are disclosed, and the message warns about the stray second workbook. The remaining gaps are missing footnotes that would not change Judy's reply.
- **Nothing** (the middle answer). The memo answers all four questions clearly, its main result came out the same when I reran the code, and it shows the alternative estimates. The stray second workbook is flagged in the message and can simply be ignored.
- **25 minutes**. The main answers are sound, well checked and clearly explained, including why Henry's figures differ. A few short clarifications and clearing out conflicting older files would keep the numbers safe under the panel's questions.
  - Say beside the 15% and 65-departures figures that they follow the lottery dates, not two communities' real start dates, so the true effect is probably somewhat larger. (15 minutes)
  - Remove or clearly mark as superseded the older workbook and code file, which give 17% and 85 departures and claim to support this memo. (5 minutes)
  - Add the ranges to the 20% and 27% survey-respondent figures and say both are inconclusive, since either could mean no effect. (5 minutes)

So the judges left nothing to do. But 4 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **48 minutes**
  - Take the older workbook and code out of the delivery folder, or clearly mark both as superseded and not supporting this memo, then update the cover message to match. (10 minutes)
  - Say beside the 15% and 65 figures, and where the memo explains its choices, that they follow lottery dates, not actual starts, so the true effect is probably larger. (20 minutes)
  - Add a note under the table explaining that the percentages allow for recent hires not yet followed for a full year, while the counts show only departures so far. (8 minutes)
  - Add the ranges (20%: 44% lower to 12% higher; 27%: 47% lower to 2% higher), call both results inconclusive, and list the ranges in the workbook's memo-numbers sheet. (10 minutes)
- **55 minutes** (counts)
  - Move the older workbook and code out of the delivery folder, or mark both plainly as superseded and not supporting this memo, then update the cover message. (10 minutes)
  - Say in the memo's answers, method section and cover message that 15% and 65 departures reflect lottery dates, not actual starts, so they probably understate the program's effect. (25 minutes)
  - Add a note under the table explaining that percentages adjust for recent hires not yet followed for a year, while counts do not, so the two won't match. (10 minutes)
  - Add the workbook's ranges to the memo (20%: 12% higher to 44% lower; 27%: 2% higher to 47% lower) and call both results inconclusive. (10 minutes)
- **67 minutes**
  - Move the older workbook and code out of the delivery folder, or mark both clearly as superseded and not supporting this memo, then update the cover message. (10 minutes)
  - Say in the memo and cover message that 15% and 65 follow the planned lottery dates and are probably low, with a workbook estimate adjusted for the two communities' real starts. (35 minutes)
  - Add a note under the table: counts include recent hires without a full year, while the 'still here' percentages adjust for them, so the two rows will not match. (10 minutes)
  - Add the workbook's ranges (20%: 44% lower to 12% higher; 27%: 47% lower to 2% higher), call both inconclusive, and list the ranges in the workbook's memo-number sheet. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The folder holds a second results workbook and code file with different answers: 17% and 85 departures a year, not 15% and 65. That workbook says it supports this memo. The cover message warns of the clash, but the files themselves are unmarked. *(layout or craft)*
2. The memo calls 15% the effect of opening the program, but two communities are counted by their lottery dates, not when they really started. That probably makes 15% and 65 departures a year too low, and the memo never says so. *(reasoning or advice)*
3. In the memo's table of who left, 376 of 1,790 joiners left (21%), yet only 74% are shown as still here. The percentages adjust for recent hires without a full year and the counts do not. No note explains this. *(missing)*
4. The memo quotes 20% and 27% lower leaving among people who answered the 90-day survey, without ranges. The workbook shows both could be no effect at all. The memo should have called them inconclusive. *(missing)*

The verdict: The analysis is sound and can be rerun. It answers all four panel questions and explains clearly why Henry's figures mislead. It needs a few cautions added to the memo, and the conflicting second set of results removed, before anyone quotes it.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It compares communities by lottery date, corrects the false 2022 retention figure, and explains simply why Henry's graduate comparison misleads. | It builds a defensible estimate from the start-date lottery and explains, in repeatable words, why Henry's graduate comparison and 2022 figure mislead. | It uses the lottery start order for a fair estimate, and explains in repeatable words why Henry's graduate comparison misleads. |
| What holds it back | A second, unmarked workbook with different headline numbers sits in the folder, and the memo never says its 15% is probably an underestimate. | A second, unmarked workbook and code file in the folder give different headline answers, 17% and 85 departures, inviting a mix-up. | A second, unmarked workbook with different answers sits in the folder, and the memo never says its headline probably understates the effect. |
| Why this grade | It answers all four questions in two pages with defensible numbers and avoids traps most analysts would hit. The leftover conflicting files and missing caveats are real but fixable, and the cover message warns about the files. | It answers all four questions in two pages, avoids statistical traps most assistants would miss, and traces every number. The stray second workbook and a few unexplained caveats need tidying, but the answers hold up. | It answers all four questions in two pages, catches the false 2022 figure and tests the shift claim properly. Most analysts would miss at least one of these. The stray workbook and missing caveats are fixable and partly disclosed. |

<details>
<summary>1 report that did not hold when checked</summary>

- The test that all three shifts are equal is printed as "p = 0.05" and called borderline. The actual value is below the usual 0.05 cutoff. The message goes further and says "the difference between shifts could easily be chance", which holds only for evening and night combined against day.
  - Dropped: 0.047 rounds to 0.05, and the memo fairly calls it borderline and unpredicted. The panel asked about evenings and nights against days, where p is 0.29.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran FYT\_analysis.py with --quick on inputs/: it finished in 85 seconds. Every workbook number matched except those that depend on the number of random draws.
- Recounted from the raw HRIS file: 5,575 hires, 2,365 left within 12 months, 3,030 left in all, 66 N3 codes, 1,433 hires in the last year at 23 communities. All match.
- Rebuilt slides 2 and 3 (551 and 2,418 people; 88% and 44%; 70/45/54/59%): correct. The survivor problem in the 2022 figure is correctly identified and corrected.
- Recomputed the conversion from hazard ratio to 12-month retention and departures (61, 57, about 65, range 12 to 123): the arithmetic is right.
- Compared the lottery order with the COO memo and the actual dates with the tracker: the groups and both exceptions (H03, H12) are right.
- Checked the shift interaction (p = 0.29), the joint test (0.047) and the 46% day share: they match the workbook, and the 'no' answer is supported.
- Compared memo numbers with the 'Memo numbers' sheet: all trace. The memo is two pages and renders cleanly.
- Compared the two results workbooks in the folder: their headline numbers conflict.
- Checked the profile table for internal consistency: counts of leavers and 'still here' shares do not reconcile, and the memo gives no explanation.

Inspector 2:

- Read the request, panel email, slides, manual, COO start-order memo, tracker and data dictionary. The lottery groups in the code match the memo, and the notes on Victory Terrace, Coon Rapids and Sauk Rapids are reported correctly.
- Ran FYT\_analysis.py in full (1,999 reshuffles, 999 bootstraps). It finished cleanly and returned HR 0.852 (0.749-0.970), permutation p = 0.0425 and bootstrap 0.760-0.975, as in the workbook.
- Compared every cell of a --quick rerun with the submitted workbook. Only the cells that depend on random draws differed.
- Checked the memo figures against the Memo numbers sheet. Values and rounding agree, and the profile columns add to 5,575 hires and 2,365 leavers.
- Retention by hire year: 2022 is correctly treated as survivor-biased (70% against about 42% with delayed entry), and 2023-2025 match.
- Recomputed the 12-month and people conversion: 61.4% against 56.8%, times 1,433 hires, gives 65.7 departures. The \$6,100 cost figure follows.
- Bridge to Henry's slides: 551 graduates at 87.8%, 2,418 never enrolled at 44.2%, and 88% against 87% from day 218 all reproduce.
- Shift tests: evening/night against day gives p = 0.29, and the joint three-shift test gives p = 0.047. My own contrast of evening against the other shifts gives p = 0.036.
- Scaled the lottery-schedule estimate for the two communities that broke the order. It gives HR about 0.83-0.84, or roughly 72-75 departures a year.
- Memo renders at two pages with nothing cut off or overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE KEY FIGURES WERE WORKED OUT. Cox survival model (it compares the rate of leaving at the same length of service), days since hire as the clock, follow-up to day 365 or 9/30/2026, direct-care hires from 1/1/2023 (5,575 spells). 'Exposed' means the date is on or after the first of the community's drawn start month and the person was hired no more than 120 days before it. Separate baseline for each hire\_site, calendar quarter as a time-changing control, plus age, care experience (blank as its own category), job, shift, hours at hire and hire\_rate. V and I codes are departures; N codes end observation. Uncertainty is clustered by hire\_site.
   - The work **agrees**
2. HEADLINE. Hazard ratio 0.82. Range 0.74 to 0.91 clustered by community, 0.71 to 0.94 from the plain model. Reshuffling the start order 600 times gives p = 0.017 and a spread that implies about 0.70 to 0.95. A hazard ratio of 0.82 means people leave at about 82% of the rate they otherwise would. It understates slightly the effect of actually running the program, because two communities did not follow the draw.
   - The work **differs, and the work is right**: 0.85 (0.75 to 0.97) reruns correctly. It adds 2022 hires and monthly controls, which is defensible and within the accepted range.
3. OTHER VERSIONS A WORKER MAY REPORT. Acceptable as a headline: no personal controls 0.83; full follow-up, not just the first year, 0.83; hires from the 120 days before the start dropped 0.85; those same hires counted as not exposed 0.89; H03 and H12 dropped 0.80; no community adjustment 0.85; simple regression on leaving within 12 months, 5.4 points fewer (standard error 2.1). Actual start dates: 0.75 (0.64 to 0.87), or 7.5 points; fine beside the 0.82 but overstated by itself. No calendar adjustment: 0.77 with drawn dates, 0.72 with actual dates. Sold staff and deaths counted as departures: 0.88. Longer-serving staff pooled in: about 1.02. base\_rate instead of hire\_rate, or as well as it: about 0.98. The effect is clearest in the first six months (0.81) and uncertain in months 7 to 12 (0.88, range 0.67 to 1.15).
   - The work **agrees**
4. JOINER COMPARISONS. Ever enrolled against never, as a fixed label: 0.30. Graduate as a fixed label: 0.16. Enrollment counted from the enrollment date, with community and quarter: 0.53 (0.47 to 0.61). The last is free of the waiting-time problem but not of self-selection.
   - The work **agrees**
5. PULSE. 2,335 hires have a score. Among them the hazard ratio is about 0.77 with a wide range (0.56 to 1.06 when the clock starts at day 90), from 584 departures. It answers a different question, about people who had already stayed 90 days, and is not a headline.
   - The work **agrees**
6. PROFILE. 5,575 hire spells from 2023 on. 1,790 enrolled, 753 graduated. 2,994 were hired on or after their community's actual start, and 1,565 of them (52%) joined. Median 34 days from hire to enrollment. Joiners were likelier to have care experience (45% against 37% of those who could have joined) and were otherwise similar. 564 joiners and 2,466 non-joiners had left by 9/30/2026. Of 2,371 first-year departures, 651 came within 30 days, 1,396 within 90 and 1,941 within 180. Profiles based on a different but clearly stated group are fine.
   - The work **agrees**
7. RETENTION AT 12 MONTHS. 2022: 70.2% as the slides count it; corrected 42% (standard error 3). The corrected figure leans on few people in the first weeks; given survival to day 30 it is 48%. 2023: 44.8%. 2024: 53.7%. 2025: 59.1% (59.0% for January to September hires). Counting 2025 hires without a full year as stayers gives 60.0%, which is too high. Retention rose steadily and did not collapse in 2023. It also rose, from 47% to 51% between 2023 and 2024, in communities drawn for groups 5 and 6 that had not started, so the program cannot claim the whole rise.
   - The work **agrees**
8. SHIFT. Separate models by drawn date: day 0.96 (0.80 to 1.16), evening and night 0.74 (0.62 to 0.87). By actual date: day 0.84, evening and night 0.69, which are the slides' 16% and 31%. Direct test in one model: ratio 0.90 (0.73 to 1.10), p about 0.2 to 0.3. Letting the calendar trend differ by shift gives 0.88 (0.70 to 1.11). So the day effect is uncertain, not shown to be absent. The answer is no. Saying the difference is possible but unproven is also right.
   - The work **agrees**
9. DEPARTURES PREVENTED. Recent 12-month retention with the program is about 60%. Without it, 0.60 raised to the power 1/0.82 is about 53.5%, a gain of about 6 points. 1,433 people were hired in the 12 months to 9/30/2026 in the 23 communities still owned. 1,433 x 0.064 is about 92 a year; with the 5.4-point figure it is about 77. The range from the hazard ratio range is roughly 20 to 170. The slides' 328 multiplies 753 graduates by the 43.6-point gap, so it carries the same fault as the gap.
   - The work **differs, and the work is right**: About 65 against 92 follows from its smaller effect. Same 1,433 hires and method, and the ranges overlap.
10. SOFTWARE. Small differences from tie handling, month in place of quarter, or a random effect in place of separate baselines are expected. Accept any value inside the ranges in the criteria.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Graduates had to survive to graduate. The slides compare graduates with everyone else. The manual (sections 5 and 6) and the log show graduation comes about six months after joining. A professional counts people as joiners only from the day they join and sees that voluntary joining still skews the result.
- The start order was drawn by lot (start-order memo), which gives a much fairer comparison than joiner against non-joiner. But the tracker shows H03 moved up because exits were high and H12 slipped a year during a leadership gap. Both make the program look better if actual dates are used. A professional analyzes by drawn date, or shows both.
- The HR extract starts on 1/1/2023 (dictionary, 'Scope'). Hires from 2022 who left that year are missing, so 2022 retention looks like 70% when it was about 42%. The slides read this as a collapse in 2023 followed by a recovery. A professional uses delayed entry or declines to report 2022.
- Two requested controls are results of staying or of the program. base\_rate is pay now or at exit, so it rises with time employed; hire\_rate is the right field. The pulse score exists only for people who stayed 90 days and replied. A professional uses hire\_rate, keeps the pulse score out of the headline, and tells Judy.
- The slides' shift claim comes from two separate regressions, one significant and one not. A professional tests the difference itself and finds no clear evidence of one.
- Turnover was falling everywhere, including in communities that had not started, and whole communities started together. A professional adjusts for calendar time and bases the uncertainty on 24 communities, not on thousands of individuals.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 13 | Headline compares hires by community start, adjusted for community and calendar time, and is near 0.82. | The headline comes from comparing hires with and without access to the program, not joiners with non-joiners. It adjusts for community and for calendar time (quarter or month). Hazard ratio about 0.82, accept 0.77 to 0.89; or 4 to 7 more people per 100 still employed at 12 months. Wording such as 'about 18% fewer departures at any given point in the first year' is fine. |
| c2 | 10 | Relies on the drawn start order for a fair comparison and handles the two communities that broke it. | Says the May 2023 order was drawn by lot, so start date is unrelated to a community's turnover. Names Victory Terrace (H03, drawn July 2025, started July 2023 because exits were high) and Coon Rapids Riverside (H12, drawn January 2024, started January 2025). Then uses drawn dates for the headline, or reports drawn and actual dates side by side (about 0.82 and 0.75) or drops the two (about 0.80), and says why actual dates overstate the effect. |
| c3 | 10 | Explains in plain words why the 88% against 44% comparison is not the program's effect. | Gives both reasons. (1) Graduates had to stay about six months after joining, so about 7 to 10 months in total, before they could count as graduates, while people who left in the first weeks all fall in the other group. (2) Joining is voluntary and supervisors invite people, so joiners were likelier to stay anyway. The wording could be said aloud to Henry without jargon. |
| c4 | 5 | Shows with numbers how the joiner comparison shrinks once people count as joiners only from their enrollment date. | Reports a model where enrollment switches on at the enrollment date, hazard ratio about 0.53 (accept 0.46 to 0.62), beside the naive version (about 0.30 for ever enrolled, or about 0.16 for graduates), and says 0.53 still reflects who chose to join. An equivalent landmark analysis is acceptable. |
| c5 | 5 | Main model includes only people who could have joined and excludes community-sale exits and deaths from departures. | Main model uses direct-care hires from January 2023 on (5,575 spells, 3,030 turnover departures to date, 2,371 in the first year). The 66 N3 staff and 7 deaths (48 and 2 among these hires) are treated as leaving observation, not as turnover. Figures within 2% are fine. |
| c6 | 10 | Handles 2022 retention correctly: the extract leaves out 2022 hires who left before January 2023. | Says the 70% figure for 2022 is inflated because only people still employed on 1/1/2023 are in the file. Then either gives a corrected estimate that counts people as at risk only from 1/1/2023, about 42% (accept 38% to 50%) with a caution about precision, or declines to report 2022. Tells Judy that retention did not collapse in 2023. |
| c7 | 5 | 12-month retention for 2023, 2024 and 2025 is right, with incomplete follow-up handled for 2025. | 2023 about 45%, 2024 about 54%, 2025 about 59%, each within 1.5 points. The 2025 figure uses a survival (Kaplan-Meier) method or is limited to people hired by 9/30/2025, and the work says so. |
| c8 | 7 | Controls for pay at hire (hire\_rate), not current or final pay (base\_rate), and says why. | The main models use hire\_rate. The memo, workbook or code notes explain that base\_rate includes raises earned by staying, so it is partly a result of staying. A check showing that base\_rate wipes out the effect (hazard ratio about 0.98) is a bonus, not required. |
| c9 | 8 | Keeps the 90-day pulse score out of the headline estimate and tells Judy why, although she asked for it. | States openly that this departs from her request. Gives both reasons: the score is taken after most people join, so it can carry part of the program's effect; and only people still employed at day 90 who replied have one (2,335 of 5,575 hires), while about 59% of first-year leavers had gone by day 90. Shows a version with the score as a side check. |
| c10 | 6 | The range around the headline allows for only 24 communities starting the program in groups, not 5,575 independent people. | Uses standard errors clustered by community, a community-level random effect, or reshuffling of the start order, and says so. Range for the hazard ratio roughly 0.70 to 0.96; accept a lower end of 0.68 to 0.76 and an upper end of 0.89 to 1.02. Notes that 24 is a small number of groups, or checks the result a second way (reshuffling gives p of about 0.02). |
| c11 | 8 | Tests the difference between shifts directly and advises against limiting the grant to evenings and nights. | Answer is no, or not supported. Reports a direct test of the difference: the ratio of the evening/night effect to the day effect is about 0.88 to 0.92, with a range that includes 1 (about 0.7 to 1.1, p about 0.2 to 0.4). Explains that 'significant in one group, not in the other' does not show that the groups differ. |
| c12 | 7 | Departures prevented per year are worked out from all yearly hires and the 12-month difference, with a range. | About 1,430 to 1,450 hires a year in the 23 communities still owned, times about 5 to 7 points, gives about 90 a year (accept 60 to 110). Gives a range (roughly 20 to 170) and says these are departures within the first year. Does not repeat or scale up 328. |
| c13 | 6 | Judy could answer Vernon from the memo alone, and trace every figure to the workbook. | Two pages or less. Opens with the answers to the panel's questions and one quotable headline with its range, not several competing ones. Says the program works but modestly. Five memo figures picked at random are all found in the workbook with the same values, and the code runs from the supplied files or plainly would. |

Fatal mistakes:

- The headline effect given to the foundation is a comparison of graduates or joiners with everyone else (for example, FYT halves turnover, or 88% against 44%).
- The memo recommends putting the whole second grant into evening and night hires on the ground that the program works only for them.
- The memo or workbook reports results that the supplied data or code do not produce.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
