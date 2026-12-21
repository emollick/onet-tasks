# Review feasibility of a bearing-defect classifier project

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer and Information Research Scientists](../README.md) › everyday assignment for O\*NET task 14625

> **O\*NET task:** Evaluate project plans and proposals to assess feasibility issues.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Review whether a planned trackside system that detects faulty train wheel bearings can meet its requirements, and report the findings to the company's research committee. |
|:---|:---|
| Employer (invented) | Black River Wayside Systems, Inc., Watertown, NY |
| To hand over | Completed feasibility review form (Word) and supporting calculation workbook (Excel) |
| Time a person needs from scratch | **26 hours** (three estimates: 26, 26, 26) |
| Left for a person after the AI | **3 hours 40 minutes**, so 85.9% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistakes: 3 hours 40 minutes, 3 hours 40 minutes, 5 hours 20 minutes) |
| Mistakes that matter | **5**, and 4 harmless slips |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Ingrid Whitfield, Director of Research <i.whitfield@blackriverwayside.com>  
> **To:** Kelly Tran, Senior Research Scientist <k.tran@blackriverwayside.com>  
> **Cc:** Janet Cooper <j.cooper@blackriverwayside.com>  
> **Date:** Monday, March 16, 2026, 8:42 AM  
> **Subject:** Gate 1 feasibility review, Project 26-04
>
> Dear Dr. Tran,
>
> The R&D Steering Committee meets on Tuesday, March 24, to decide whether Project 26-04 (on-site bearing defect classification for the WD-400) should pass Gate 1. You have had no part in preparing the proposal, and I would like you to serve as its technical reviewer.
>
> Please assess whether the project, as Mr. Diaz has planned it, can meet requirements R1 to R7 in Section 2 of the proposal. The review should cover processing on site, data and evaluation, communications, power and site constraints, and schedule and staffing. Where something will not work as proposed, please state what would have to change and whether that change is practical. Finance is examining the cost estimate separately, so you may leave it aside.
>
> Please send me two files by the end of Friday, March 20:
>
> 1. The completed review on Form RD-11, as a Word document. It will go to the committee as you send it. The members are engineers and managers, and most do not work in machine learning.
> 2. An Excel workbook with the calculations behind your figures, so that Mr. Diaz's team can check them.
>
> I attach the following:
>
> - 26-04_Proposal_Rev2.docx
> - 26-04_Schedule_and_Staffing.xlsx
> - E40_Bench_Results_TR-26-017.xlsx (Mr. Hunter's tests, completed after the proposal was written)
> - Bearing_Label_Inventory_2026-02-28.xlsx
> - SNRR_Train_Log_2025Q4.csv
> - Pilot_Site_Data_Sheets.pdf (the last page explains the train log fields)
> - RD-11_Gate1_Feasibility_Review_Form.docx
>
> Thank you for taking this on.
>
> Sincerely,
>
> Ingrid Whitfield  
> Director of Research  
> Black River Wayside Systems, Inc.  
> Watertown, New York

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-04\_Proposal\_Rev2.docx](inputs/26-04_Proposal_Rev2.docx) · Word document, 104 KB
- [26-04\_Schedule\_and\_Staffing.xlsx](inputs/26-04_Schedule_and_Staffing.xlsx) · Excel workbook, 12 KB
- [Bearing\_Label\_Inventory\_2026-02-28.xlsx](inputs/Bearing_Label_Inventory_2026-02-28.xlsx) · Excel workbook, 116 KB
- [E40\_Bench\_Results\_TR-26-017.xlsx](inputs/E40_Bench_Results_TR-26-017.xlsx) · Excel workbook, 11 KB
- [Pilot\_Site\_Data\_Sheets.pdf](inputs/Pilot_Site_Data_Sheets.pdf) · PDF, 10 KB
- [RD-11\_Gate1\_Feasibility\_Review\_Form.docx](inputs/RD-11_Gate1_Feasibility_Review_Form.docx) · Word document, 38 KB
- [SNRR\_Train\_Log\_2025Q4.csv](inputs/SNRR_Train_Log_2025Q4.csv) · CSV table, 207 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-04\_Gate1\_Review\_Calculations.xlsx](output/26-04_Gate1_Review_Calculations.xlsx) · Excel workbook, 858 KB
- [26-04\_RD-11\_Gate1\_Feasibility\_Review.docx](output/26-04_RD-11_Gate1_Feasibility_Review.docx) · Word document, 131 KB

26-04\_RD-11\_Gate1\_Feasibility\_Review.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-04_RD-11_Gate1_Feasibility_Review.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="26-04_RD-11_Gate1_Feasibility_Review.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Dear Dr. Whitfield,
>
> I attach the completed Form RD-11 (six pages) and the workbook with the calculations behind it.
>
> **My recommendation is "Revise and resubmit."** The aim looks achievable, but Rev 2 cannot meet R1, R2, R3, R5, R6 or R7 as written. All five areas are rated Amber, because I found a workable change for each.
>
> - **Detection (R1):** The 1,946 recordings come from 236 bearings, and only 128 of those were confirmed defective at teardown. The prototype's 96.4% comes almost entirely from bearings it had also been trained on. A valid test can be built from the existing data.
> - **False alarms (R2):** The proposed target allows about 40 false alarms per 50 trains, and R2 allows one.
> - **Schedule (R7):** The processor modules take 20 weeks, not 8, and Emma Yang is available 40% until August, not full time. Either error alone moves the report to 27 August 2027.
> - **Alarm time, upload and winter power at Gouverneur (R3, R5, R6):** All three fail as designed, but can be fixed on the chosen hardware.
>
> **Decisions for the committee on March 24:**
> 1. Release the order for the four modules by March 27. An order placed after April 17 loses the February 26, 2027 date. I have not considered cost, so Finance may wish to comment.
> 2. Release the label audit and a three-week retest of the prototype, both starting April 6.
> 3. Hold all other work until Rev 3 arrives with the retest result, and decide by May 1.
>
> **Points to know before you send it on:**
> - Nobody yet knows whether the classifier can meet R1 and R2. The retest will give the first real answer. If it finds fewer than about 90% of the confirmed bearings, I would advise against committing to R7; that threshold is my judgment.
> - My revised schedule meets February 26, 2027 with no spare time and no allowance for holidays.
> - The R1 and R2 changes need SNRR's written agreement. I named Minh Chavez to obtain it because he holds the signed requirements. I have not discussed this, or the other owners and dates in Section 5, with the people named.
>
> Sincerely,  
> Kelly Tran
>
> Files are in output/:
> - 26-04_RD-11_Gate1_Feasibility_Review.docx
> - 26-04_Gate1_Review_Calculations.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 3 hours 40 minutes | 5 | 4 |
| Without it | 1 hour 55 minutes | 4 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The recommendation is right, the main figures trace to the source files, and the fixes are practical. The gaps are unstated cautions; they would not change the committee's decision, and the plan returns for review anyway.
- **Nothing** (the middle answer). The review reaches a sound, well-supported recommendation, finds the proposal's serious errors and gives practical fixes with dates and owners. The gaps are missing caveats and one harmless rounding slip. None would change the committee's decision.
- **Nothing**. It catches the plan's serious errors, backs them with traceable figures, and gives the committee a clear, sound recommendation. The remaining gaps are missing caveats that would not change the decision and can be settled in the revised plan.

So the judges left nothing to do. But 4 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 40 minutes**
  - Calculate the much stricter alarm setting needed for a realistic chance of passing, and the detection it costs, then add both to the workbook, Finding 2 and the conditions. (35 minutes)
  - Calculate from past opening times how many late-pilot alarms would stay unconfirmed, about a third, then qualify the February 2027 claim everywhere and require faster openings or an agreed cut-off. (30 minutes)
  - State in Finding 1 and the uncertainties that the test judges five stand-in classifiers, not the installed one, and reuses bearings from the retest and development; have the customer accept this. (20 minutes)
  - List as an assumption that five training runs fit the original 10 person-weeks, have Emma Yang confirm it, and say in the schedule finding and workbook that any overrun delays the report. (15 minutes)
- **1 hour 55 minutes** (counts)
  - Calculate the pass odds and the stricter setting needed for a good chance of passing, then state both, with the further loss of detection, in Finding 2 and the workbook. (40 minutes)
  - Calculate the share of late-pilot alarms left unconfirmed by 19 February, then qualify the recovered date wherever it appears and add a remedy, such as agreed faster bearing openings. (35 minutes)
  - State in Finding 1 and the uncertainties section that the test judges the training method, not the installed classifier, and that reusing the same bearings may flatter the result. (20 minutes)
  - List as an assumption that five training runs fit within the original 10 person-weeks, have Emma Yang confirm it, and show how extra weeks would delay the report. (20 minutes)
- **1 hour 55 minutes**
  - Calculate the much stricter alarm setting needed for a realistic chance of passing, and the detection it costs, then add both to the workbook, Finding 2 and the conditions. (40 minutes)
  - Calculate the share of late-pilot alarms still unopened on 19 February, then qualify the recovered date wherever it appears and require faster bearing openings or a stated cut-off. (35 minutes)
  - State in Finding 1 and the uncertainties that the pooled result covers the training method, not the installed classifier, and that reusing the same bearings may flatter it. (20 minutes)
  - List the unchanged 10 person-weeks for five training runs as an assumption, have Emma Yang confirm it, and show how extra weeks would delay the report. (20 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The false alarm test demands no alarms in 121,000 normal recordings. A classifier that only just meets the limit would pass about 5% of the time. The review never says a much stricter setting is needed, or that this would cut detection further. *(reasoning or advice)*
2. The revised plan is said to recover 26 February 2027, but it still allows only 28 days after the pilot to open bearings. Most past ones took longer, so roughly a third of alarms from the last four weeks would be unconfirmed. The review does not say so. *(reasoning or advice)*
3. The detection test trains five separate classifiers and pools their results, so it does not directly test the one to be installed. The same bearings are also used for the earlier retest and development. The review should have stated these limits. *(reasoning or advice)*
4. The review asks for five training runs instead of one, yet its schedule keeps the original 10 person-weeks for that task. It does not list this as an assumption, although the plan has no spare time. *(missing)*

Slips that would do no harm:

1. The review says the bench tests ran on 'this module'. They used a commercial-temperature development kit, not the industrial version to be ordered. That should have been disclosed, because the speed and thin battery margin rest on those tests. *(missing)*
2. Results are required for each defect type, but the report never says there are only 67 cup, 38 cone and 23 roller bearings confirmed. Even a perfect score on 23 rollers would show only about 88% detection. These figures appear only in the workbook. *(missing)*
3. The report says the average added load at Gouverneur falls to 1.8 W. That is the figure for the busiest four days; the average is 1.7 W. The slip is on the cautious side. *(fact or figure)*
4. The committee is asked to hold all other work until it decides by 1 May, but the review's own schedule starts classifier preparation on 27 April. The dates still hold if that week is lost. *(reasoning or advice)*

The verdict: The review finds every major flaw in the proposal, its figures check out, and its 'revise and resubmit' advice is sound. Its own fixes are presented too confidently: the false alarm test, the detection test and the recovered February 2027 date carry risks it does not disclose.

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
| What it does best | It finds every major flaw in the plan, backs each with traceable figures, and gives a practical fix with an owner and date. | It finds every major flaw in the plan, from reused test bearings to module lead time, and gives each a costed, practical fix. | It finds every major flaw in the plan, backs each with traceable figures, and gives a practical fix with an owner and a date. |
| What holds it back | Its own recovery plan is tighter than it admits, on the zero-alarm test, five training runs and the 28 days for opening bearings. | The recovered schedule and the false alarm test are tighter than it admits, with late teardowns, repeated training and low pass odds left unstated. | Its replacement tests and recovered schedule are tighter and less certain than it admits, especially the zero-false-alarm test and the 28-day teardown period. |
| Why this grade | It reaches the right recommendation, shows with live calculations why six requirements fail, and tells the committee exactly what to release now. The gaps understate risk in the revised plan but do not change the decision. | It reaches the right decision, explains it plainly to non-specialists and backs it with a live, traceable workbook. The gaps concern how hard its own fixes are, and it already warns of no spare time and unproven detection. | The committee gets the right decision, clear reasons and workable fixes, with a live workbook behind them. The gaps concern how hard the revised plan will be, and the review already calls it uncertain and without slack. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The review finds the proposal's real failures, backs them with checkable figures and gives the committee clear decisions. It openly says classifier performance is unproven and the schedule has no slack. The remaining gaps would not change the recommendation.
- **Nothing** (the middle answer). It finds the proposal's serious errors, supports them with checkable figures and gives the committee clear decisions. The confirmed faults concern the revised plan's details, which come back for approval, and would not change the recommendation.
- **Nothing**. The review catches the plan's serious errors, backs them with checkable figures and asks for sensible decisions. Its gaps would not change those decisions. It admits there is no spare time, and the plan returns to the committee by May.

So the judges left nothing to do. But 5 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 hours 40 minutes**
  - Estimate the added training, testing and April work, assign it to people, rerun the schedule, then correct the date and workload claims in the form, workbook and message. (85 minutes)
  - Calculate the odds of passing the false alarm test at several true alarm rates, add larger tests that allow a few alarms, and state the chosen test and its odds. (35 minutes)
  - Say plainly that the five rounds test the training method, not the installed classifier, and set out how that one will be proven and what the railroad must accept. (35 minutes)
  - Explain beside the 90% stop figure that passing needs 126 of 128 bearings, and tell the committee what results between 90% and 98% mean, in form and message. (25 minutes)
  - Replace the typed availability, task dates and finish date with formulas driven by the staffing table, then change her availability to check that the report date moves. (40 minutes)
- **3 hours 40 minutes** (counts)
  - Add the five trainings, the 121,000-recording test and Karen Li's April tasks to the schedule and staffing sheets, rerun them, then correct the date and workload claims everywhere. (1 hour 30 minutes)
  - Calculate the chance of passing the false alarm test at several true rates, choose a workable recording count and alarm allowance, and state both in review and workbook. (30 minutes)
  - Explain that the five rounds test the training method, not the installed classifier, and set out how that one will be proved and what the railroad must accept. (35 minutes)
  - Put the 98.4% pass mark beside the 90% stop figure in the review and message, explain the gap, and say what a result in between means. (20 minutes)
  - Replace the typed availability figures, work periods and classifier finish date with formulas reading the staffing table, then change her availability to check the report date moves. (45 minutes)
- **5 hours 20 minutes**
  - Estimate the added training, testing and April work, put it in the schedule and staffing sheets, then correct the finish date and the no-overload claim wherever they appear. (2 hours 30 minutes)
  - Calculate the odds of passing the false alarm test at several true alarm rates, consider a larger test allowing a few alarms, and state the odds and chosen test. (45 minutes)
  - Explain that the five rounds test the training method, not the installed classifier, and say what evidence will cover the installed one and what the railroad must accept. (45 minutes)
  - Set the 90% stop figure beside the 98.4% pass mark, give the odds of passing in between, and tell the committee what to do with such results. (30 minutes)
  - Replace the typed availability shares and classifier dates with formulas that add up weekly work from the staffing table, then change her availability to check the report date moves. (50 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The review says its revised plan recovers 26 February 2027 with nobody overloaded. It leaves out work the review itself adds: five trainings instead of one, a test on 121,000 recordings, and new April tasks for Karen Li, who is already fully booked. *(reasoning or advice)*
2. The false alarm test demands no alarms in 121,000 normal recordings. A classifier that only just meets the requirement would fail it about 95% of the time. The review gives pass odds for detection but not for this test. *(reasoning or advice)*
3. The review says five rounds of training and testing let all 128 bearings count as proof of detection. It does not say this tests five different models, none of them the one installed, which would have no unseen bearings left to prove it. *(missing)*
4. The only stop figure given to the committee is a retest result below about 90%. The review's own test needs about 98.4%, so a result in the low 90s could look acceptable yet would almost certainly fail. The gap is not explained. *(reasoning or advice)*
5. In the workbook, Emma Yang's availability and the classifier finish date are typed into the schedule, not linked to the staffing table. If the project team changes her availability, the report date does not move, so they cannot test the key result. *(does not work)*

Slips that would do no harm:

1. The review asks the committee to hold all work except the order, label audit and retest until it decides by 1 May. Its own schedule starts classifier preparation on 27 April. Dropping that week would still leave enough time. *(reasoning or advice)*
2. The review says the bench tests ran on 'this module'. They ran on a commercial-temperature development kit not meant for field use, while the order is for the industrial version. The committee is not told of the difference. *(fact or figure)*
3. The detection requirement also asks for results by defect type. The workbook shows only 23 confirmed roller defects, too few to prove 95% even with a perfect score, but the report never tells the committee. *(missing)*
4. The review says the average added power load falls to 1.8 W with sleep between trains. The workbook's average is 1.7 W; 1.8 W is the figure for the busiest four days. *(fact or figure)*

The verdict: The review finds every major flaw in the proposal, with accurate figures, workable fixes and a sound 'revise and resubmit' recommendation. It is too confident about its own remedies: the recovered February 2027 date omits added work, and the limits of its proposed tests go unexplained.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | about the same | better | better |
| Coverage | better | better | better |
| Judgment | better | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It finds every major flaw in the plan, puts a checked figure on each, and gives the committee a practical fix and a clear decision. | It finds the real flaws in all five areas, backs each with checked figures, and turns them into three clear committee decisions. | It finds the plan's real failures in every area, proves each from the source files, and gives a specific fix in plain language. |
| What holds it back | Its recovery schedule claims nobody is overloaded but leaves out work the review itself adds, so the February 2027 date is less secure than stated. | Its rescue plan for February 2027 leaves out the extra training and testing the review itself demands, so that date is overstated. | Its rescue schedule claims nobody is overloaded but leaves out the extra training and testing the review itself demands. |
| Why this grade | The recommendation is right and well supported, and non-specialists can follow it. Most reviewers would miss some of these flaws. The recovery plan and proposed tests are too optimistic, but the committee's decision would not change. | It catches nearly every serious flaw in the proposal, explains them plainly and gives the right recommendation. The recovery schedule and proof tests are too optimistic, but the committee's immediate decisions still hold. | The committee gets the right recommendation, sound evidence and clear decisions in six pages. The recovery date is too optimistic and the test odds are only partly explained, but most reviewers would have missed more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the train log: 3,830 trains without the TEST rows, mean 405 axles, longest 768. 61.4% meet 90 s at 55 °C and 95.5% at 25 °C. Matches the review.
- Recomputed streamed alarm times: 9.9 s worst logged train, 15.6 s for 800 axles at 50 mph, 50% processing margin. Matches.
- Recounted the label inventory: 236 bearings, 128 confirmed, 94 never opened, 14 NDF, 86 WD-300, 8 with one recording, median 6. Matches.
- Recomputed the statistics: 98.6% leakage, 59 and 124 bearings needed, 89% best limit on 26, 53% and 86% pass chances. Matches.
- Recomputed false alarms: 41 and 36 per 50 trains, 99.9975% target, 121,336 recordings, about 2,550 in the pilot. Matches.
- Recomputed audio volumes: 237 to 254 GB raw and 37 to 40 GB of clips a month, limits reached in 11 and 5 days. Matches.
- Recomputed SN-107 power: 9.27 W added, 3.54 days, -16 and -125 Wh a day, 4.18 to 4.20 days suspended. Matches, apart from one mislabelled average.
- Re-ran the schedule logic: the 20-week lead time alone and Yang's availability alone each give 27 August 2027. The 17 April last order date follows from the review's own plan.
- Recalculated the whole workbook in LibreOffice: no differences and no error cells.
- Changed Emma Yang's availability in the workbook to 20%: the finish and report dates did not move.
- Checked the form: all sections filled, recommendation about 190 words, six pages, guidance text removed, all pages legible.

Inspector 2:

- Label inventory recounted: 1,946 recordings, 236 bearings, 128 confirmed, 14 NDF, 94 unopened, 42 confirmed on WD-400 stations. 98.6% train/test overlap confirmed by simulation. All match.
- Binomial figures (59/0, 124/2, 89% from 26, 53% and 86% pass chances) match.
- Train log re-run with TEST rows excluded: 3,830 trains, mean 405 axles, 61.4% within 90 s at 55 °C and 95.5% at 25 °C, longest streamed alarm 9.9 s. All match.
- 800-axle timing (154 s as proposed, about 16 s streamed) matches the bench record.
- Audio volumes (about 250 GB raw, 39 GB clips, 14 GB at 20%) and days to the LTE caps match.
- SN-107 power: 9.3 W added, 3.5 days, shortfalls of 16 and 125 Wh/day, 4.2 days with suspend. All match.
- Schedule cases B, C and D all end 27 Aug 2027, and the 17 April last order date is correct.
- R2 acceptance rule tested: a classifier exactly at the recommended target passes the zero-alarm test only 5% of the time.
- Staffing sheet for revision E compared with the added tasks in Section 5: several carry no hours.
- Workbook recalculated in LibreOffice: no differences from stored values and no error cells.
- All six report pages viewed: form complete, recommendation 192 words (limit 200), nothing unreadable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Processing time (R3): not met as proposed. The proposal's 0.6 ms per window assumes the full 40 TOPS. Best measured INT8 rate is about 238 windows/s at 25 °C and 158 windows/s at 55 °C (batch 32), so a 412-axle train takes about 60 s or 81 s (12 windows/bearing, plus 18 ms front end per bearing and 4 s message), not 6 s. On the Q4 log, excluding TEST rows, about 95% of trains finish in 90 s at 25 °C and about 63% at 55 °C, against 99% required. The cut-off is about 629 axles at 25 °C and 458 at 55 °C; an 800-axle train takes about 113 s or 154 s.
   - The work **differs, and the work is right**: Recount gives 61.4% at 55 °C; a 458-axle train takes 90.06 s, so it just fails. Other figures match.
2. Processing fix: process bearings while the train is passing, since axle times and speeds are available at once. Work per bearing (68 to 94 ms) is less than passing time for practically every logged train, so any backlog at the last axle is a few seconds and R3 is met. A lighter network is another option.
   - The work **agrees**
3. Detection evidence (R1): 1,946 recordings come from only 236 physical bearings; 142 were opened, 128 confirmed condemnable (67 cup, 38 cone, 23 roller), 14 were NDF, and 94 were never opened. A random split by recording puts the same bearing in training and test, so 96.4% is optimistic. A 20% hold-out by bearing is about 26 confirmed bearings; even 26 of 26 gives a one-sided 95% lower bound of about 89%. At least 59 with no miss are needed. Using all 128 in grouped cross-validation, at most 2 misses would show 95%. About 23 bearings were confirmed at the three pilot stations in the past 12 months, so a 12-week pilot adds only about 5.
   - The work **agrees**
4. False alarms (R2): trains average about 810 bearings, so 1 false alarm per 50 trains means about 1 in 40,500 bearings (99.9975% correctly passed). The 99.9% target allows about 40 per 50 trains and the prototype's 36 in 40,000 gives about 36. The target must be tightened by about 40 times, for instance with confirmation across passes or stations. The 40,000 normal recordings cannot prove it (about 121,000 with no false alarm are needed), but the pilot, with about 3,500 train passes, can.
   - The work **agrees**
5. Communications (R5): the proposal counted 1 channel instead of 16. Raw audio is 4.608 MB/s, or about 242 GB per station per month from the log, not 18 GB. This exceeds the 100 GB limit at SN-082 and 50 GB at SN-107, each with 6 GB already used; SN-058 on fiber is fine. Sending the beamformed one-channel clips is about 38 GB per month, which fits; sending alarms plus a sample of normals is less.
   - The work **agrees**
6. Power (R6): at SN-107 the module idles at 9.1 W all day, adding about 220 Wh/day, not under 1 W average. December yield is 800 × 1.9 × 0.68 = 1,034 Wh/day against a load of about 1,158 Wh (short by about 125); November is short by about 15. Battery autonomy falls from 4.4 to about 3.5 days, below the 4 required. Suspending the module between trains (1.1 W, 3 s resume) restores a small December surplus and about 4.2 days. SN-058 and SN-082 are fine.
   - The work **agrees**
7. Schedule (R7): the plan has no slack to 26 Feb 2027. Module lead time is 20 weeks, not 8, so ordering on 1 June gives delivery on 16 Oct and burn-in to 20 Nov, after trackside work closes on 13 Nov. Installation moves to April 2027 and the report to about 27 Aug 2027. Ordering must be separated from task 1.2 and placed by about 20 April 2026.
   - The work **agrees**
8. Staffing and overall result: E. Yang is planned at 100% on task 2.1 but is available at 40% to 31 July and 80% after. The 10 person-weeks then finish about 18 Sept, not 24 July, which alone also misses the 13 Nov cut-off and gives about the same August 2027 finish. She must be released or supported. The aim is achievable but not as planned. 'Revise and resubmit' fits best; 'Proceed with conditions' is defensible if the hardware order, staffing and R1 evidence are firm conditions. 'Proceed' is not supported.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
