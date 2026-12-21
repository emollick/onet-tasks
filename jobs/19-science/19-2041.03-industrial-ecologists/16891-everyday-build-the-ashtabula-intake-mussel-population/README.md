# Build the Ashtabula intake mussel population model

[All jobs](../../../README.md) › [Science](../../README.md) › [Industrial Ecologists](../README.md) › everyday assignment for O\*NET task 16891

> **O\*NET task:** Create complex and dynamic mathematical models of population, community, or ecological systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build an Excel population model of mussels in a factory's lake water intake, check it against two years of monitoring, and compare four treatment schedules. |
|:---|:---|
| Employer (invented) | Kestner Water Technologies, Inc., Cleveland, OH |
| To hand over | Excel workbook |
| Time a person needs from scratch | **45 hours** (three estimates: 42, 45, 45) |
| Left for a person after the AI | **25 minutes**, so 99.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 25 minutes, 30 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Winona Oliver, Manager, Utilities, Arden Pigments Corporation, Ashtabula Works  
> **To:** Josiah Henry, Applied Ecology Group, Kestner Water Technologies, Inc., Cleveland, OH <jhenry@kestnerwater.com>  
> **Cc:** Jorge Gardner <jgardner@kestnerwater.com>  
> **Date:** Monday, October 19, 2026  
> **Subject:** Mussel population model for the Ashtabula raw water intake
>
> Dear Mr. Henry,
>
> Further to our agreement with Mr. Gardner, I am writing to request the population model of the mussels in our intake tunnel and pump bay. We will use it to choose the molluscicide schedule for 2027 and 2028.
>
> Please build the model in Excel, on a daily or weekly step, from the November 2024 cleaning through December 31, 2028. It should follow settlement, growth, natural death and treatment kill, with rates drawn from our monitoring records and your firm's side-stream trial. Please show how well it reproduces the 2025 and 2026 plate counts and this month's dive survey.
>
> Please then run it for the four candidate schedules and for no treatment, under both average and warm conditions. For each run and year we need:
>
> - the highest density of live mussels 9.5 mm and longer, and its date
> - the highest live weight in the tunnel and pump bay
> - the weight killed by each treatment
> - whether both operating limits are met
>
> Please state which schedule meets both limits with the fewest treatments.
>
> Our engineers will want to try their own dates. Treatment dates, hours and the choice of water conditions should therefore be inputs, and the workbook should recalculate from them with ordinary formulas and no macros. One sheet should set out the equations, the parameter values and where each came from.
>
> The single workbook (.xlsx) is all we require. I would be grateful to have it by Friday, October 30, ahead of our budget meeting.
>
> The following are enclosed:
>
> - Intake mussel monitoring, 2025–2026 (.xlsx)
> - Treatment log, 2025–2026 (.csv)
> - Trial results KWT-25-118 (.xlsx)
> - Dive survey HMS-2026-87 (.pdf)
> - System data, limits and schedules, AW-UTL-2026-041 (.docx)
>
> Yours sincerely,
>
> Winona Oliver  
> Manager, Utilities  
> Arden Pigments Corporation, Ashtabula Works

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AW-UTL-2026-041\_Intake\_System\_Limits\_Schedules.docx](inputs/AW-UTL-2026-041_Intake_System_Limits_Schedules.docx) · Word document, 38 KB
- [HMS-2026-87\_Intake\_Dive\_Survey\_Oct2026.pdf](inputs/HMS-2026-87_Intake_Dive_Survey_Oct2026.pdf) · PDF, 5 KB
- [Intake\_Mussel\_Monitoring\_2025-2026.xlsx](inputs/Intake_Mussel_Monitoring_2025-2026.xlsx) · Excel workbook, 32 KB
- [KWT-25-118\_Side-stream\_Trial\_Results.xlsx](inputs/KWT-25-118_Side-stream_Trial_Results.xlsx) · Excel workbook, 8 KB
- [Treatment\_Log\_2025-2026.csv](inputs/Treatment_Log_2025-2026.csv) · CSV table, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Ashtabula\_Intake\_Mussel\_Model.xlsx](output/Ashtabula_Intake_Mussel_Model.xlsx) · Excel workbook, 5.7 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dear Ms. Oliver,
>
> The mussel population model is attached as one Excel workbook, with no macros.
>
> **Schedule 3 meets both limits with the fewest treatments.** It is three 12-hour treatments a year, on 22 June, 10 August and 5 October. It passes in 2027 and 2028, in average and warm water. These are the worst values over the two years and both water conditions:
>
> | Schedule | Highest 9.5 mm and longer, per m² (limit 400) | Largest kill by one treatment, kg (limit 800) | Both limits met |
> |---|---|---|---|
> | No treatment | 4,546 | – | No |
> | 1 | 1,418 | 4,278 | No |
> | 2 | 299 | 1,900 | No |
> | **3** | **141** | **383** | **Yes** |
> | 4 | 119 | 258 | Yes |
>
> Schedule 2 stays under the density limit. It fails because its October treatment would kill 1.5 to 1.9 tonnes at once. Results for each run and year, with dates, are on the Results sheet.
>
> **How well the model reproduces your records**
> - **Biobox plates, 2025–2026:** the model averages 8% below the 13 counts, with a typical error of 14% on any one date. These plates were not used to set the rates.
> - **October dive:** the model gives 1,195 live mussels per m². The dive gives 1,219 when weighted by wall area; the report's 1,230 is a plain average.
> - **Margin:** Schedule 3's largest kill is less than half the limit, so an error of this size does not change the answer. Settlement would have to be a little over twice the recorded level to break the limit. Higher settlement, weaker kill and faster growth together bring it to about 800 kg. The Sensitivity sheet shows these cases.
>
> **A two-treatment option worth checking.** Two 24-hour treatments, about 13 July and 7 September, also pass in the model. The highest values are 224 per m² and 563 kg. This is fewer treatments than Schedule 3 but more dosing hours (48 a year against 36), and it has less margin. It fails if the kill is weaker than in the trial or if settlement doubles. I left it on the Own_Schedule sheet as the starting example.
>
> **Trying other dates.** Your engineers can enter dates, hours and water conditions on Own_Schedule. It also checks the entries against your discharge approval. The four candidate schedules can be edited on Inputs.
>
> **Choices I made that you may wish to confirm**
> - The biobox stands for the tunnel walls, as your laboratory treats it. Forebay plates collect about three times the settlement, so they were used only to set rates.
> - The 14 July 2026 treatment is entered at the 9 hours dosed, not the 12 planned.
> - Weight killed is the live weight on the walls on the treatment date. The model does not predict how quickly shells reach the strainers.
>
> The Method sheet gives the equations, the parameter values and their sources. I checked the workbook in LibreOffice rather than Excel. Excel may take a few moments to recalculate when it first opens.
>
> Yours sincerely,
>
> Applied Ecology Group  
> Kestner Water Technologies, Inc.
>
> Attachment: `output/Ashtabula_Intake_Mussel_Model.xlsx`

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 1 |
| Without it | 25 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It names Schedule 3, gives every figure requested, matches plates and dive survey well, and recalculates correctly. The confirmed faults affect only unusual edits or optional refitting, and the sheet for trying dates blocks bad entries.
- **Nothing** (the middle answer). It names Schedule 3 with wide margins, matches the plate counts and dive survey closely, and lets engineers test their own dates with proper warnings. The confirmed faults touch only rare edits and do not change the answer.
- **Nothing**. It names Schedule 3, with comfortable margins, and closely matches the plate counts and dive survey. The own-dates sheet withholds its verdict on bad dates. The confirmed faults touch only unusual edits and refitting, not the schedule choice.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Link the Results sheet's existing date check to its kill figures, pass/fail cells and headline, so a date clash shows "Check dates" instead of a verdict, then test it.
- **25 minutes** (counts). Make the existing date check control the Results sheet, so clashing dates show "Check dates" instead of 0 kg, pass marks and a named schedule, then test with clashing dates.
- **30 minutes**. Link the existing date check to the Results sheet, so clashing dates show "Check dates" instead of 0 kg, pass marks or a named winner, then test with clashing dates.

**Confirmed mistakes**

Mistakes that matter:

1. If someone edits a candidate schedule so two treatments fall in the same model week, their kill shows as 0 kg. The Results sheet can then name a failing schedule as the answer, with only a small warning line. It should withhold the verdict. *(does not work)*

Slips that would do no harm:

1. The instructions for refitting the growth and kill rates tell the user to run Excel's Solver on one sheet while changing cells on another. Solver does not allow that; the rates need to be on the same sheet as the target cell. *(does not work)*
2. The own-dates sheet refuses a treatment on 31 December 2028, although it says any date in 2027–2028 is allowed. The entry limit stops at 30 December and the last day ignores treatments. *(does not work)*

The verdict: A sound, well-documented model that matches the plate counts and dive survey and correctly picks Schedule 3. Its main weakness is that editing a candidate schedule with two treatments in one week can make the headline name a failing schedule.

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
| What it does best | It clearly names Schedule 3, backed by a formula-driven model that closely matches plate counts and a dive survey not used to set its rates. | It names Schedule 3 clearly and backs it with a live weekly model that closely matches independent plate counts and the October dive survey. | It names the right schedule and proves the model against biobox plates and the dive survey that were not used to set its rates. |
| What holds it back | If an edited candidate schedule puts two treatments in one week, the headline can still name a failing schedule, with only a small warning. | If a candidate schedule is edited to put two treatments in one week, the headline can name a failing schedule with only a small warning. | If someone edits a candidate schedule so two treatments share a week, Results can name a failing schedule with only a small warning. |
| Why this grade | Every requested result is there, the answer is clear, and the model is tested against independent field data. The confirmed faults affect unusual edits and refitting, not the results supplied or the recommendation. | Every requested figure is there, the answer is clear, and the model is tested against data it was not tuned to. The main flaw arises only when users ignore a printed seven-day spacing instruction. | It answers every question with live formulas, reproduces the dive count within about 2%, and tests how far the answer holds. The main fault appears only if someone edits treatments into the same week, which the sheet warns against. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers everything asked, matches the plate counts and dive survey well, and recalculates correctly. The sheet for trying own dates blocks bad entries; the remaining gaps affect only unusual edits elsewhere and do not change the schedule choice.
- **Nothing** (the middle answer). It answers every question asked, matches the plate counts and dive survey closely, and recalculates correctly. The sheet meant for trying new dates blocks clashing treatments; the remaining faults concern unlikely edits and a thin note.
- **Nothing**. It answers every question asked, matches the plate counts and dive survey well, and recommends a schedule with ample margin. The sheet for trying dates blocks invalid entries; the remaining gaps affect only unlikely entries and optional re-checks.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Link the hidden date check to each schedule's verdicts and the headline so clashing dates show "Check dates" and cannot be recommended, make the warning red, and test it.
- **25 minutes** (counts). Link the existing date check to every pass/fail cell and the headline on Results, so a clashing schedule shows "Check dates" and cannot be recommended, then test with clashing dates.
- **30 minutes**. On Results, make the existing date check show "Check dates" instead of kill figures and pass verdicts, bar that schedule from the headline, highlight the warning, and test with clashing dates.

### Confirmed mistakes

Mistakes that matter:

1. If an engineer edits a candidate schedule so two treatments fall in the same week, Results shows 0 kg killed for both, still marks the limits as met, and can recommend that schedule in its headline. Only a small grey note warns; the verdict should be blocked. *(does not work)*

Slips that would do no harm:

1. The Sensitivity sheet says any row can be repeated by changing a value, but never says the weaker-kill rows cut the kill constant from 1.912 to 1.412. It also omits that the shortened-dose row needs hours changed on two other sheets. *(missing)*

The verdict: The model is sound, matches the plate counts and dive survey well, and correctly picks Schedule 3. Its main weakness is that entering two treatments in one week on the Inputs sheet can produce a false pass and a wrong recommendation.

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
| What it does best | It gives a clear schedule choice from a live model, tested against plate counts and a dive survey that were not used to set it. | A live, macro-free model that reproduces untouched plate counts and the dive survey closely, then names Schedule 3 and shows how robust that choice is. | It names Schedule 3 clearly and backs it with a live cohort model tested against plate counts and a dive survey not used for fitting. |
| What holds it back | Editing a candidate schedule so two treatments share a week gives zero kill and a false pass, with only a small grey warning. | If candidate dates on Inputs fall in the same week, Results shows zero kill and still passes the schedule, with only a small grey warning. | Two treatments entered in the same week on a candidate schedule show zero kill and a false pass, with only a small grey warning. |
| Why this grade | Everything requested is there, the model matches the field records closely, and the recommendation is clear and stress-tested. The false pass arises only from an unusual edit; the sheet meant for trying dates blocks it properly. | It answers every question asked, tests itself against independent records and gives a clear, well-supported choice. The date fault affects only unusual edits to the candidate table; the sheet meant for trying dates blocks them properly. | It answers every question asked, matches the field records closely and tests how far the answer holds. The same-week fault affects only edited candidate schedules; the sheet meant for trying dates blocks it, and the issued results stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built a separate daily cohort model from inputs/ using the workbook's parameters. It gives the same yes or no for all five runs under both water conditions. Peaks and kills differ by a few percent: Schedule 3 warm largest kill 375 kg against 383, Schedule 2 warm 1,836 against 1,900.
- Refitted the parameters from the raw data. Kill: 1.912, -0.534, 0.267, 2.224, control 0.033. Growth: L∞ 29.7, g 0.00023, T₀ 5.8. Death rate: 0.0024. Biobox settlement: about 17.5. All match the Method sheet.
- Compared every copied record (temperature, larvae, short plates, season plates, growth cages, cage survival, length–weight, trial) with inputs/. No mismatches.
- Checked wall area (7,691 m²), limits, schedule dates and hours, approval limits and the treatment log, including 9 h actual on 14 July 2026. All correct.
- Checked the dive survey weighting (1,219 per m² against the plain mean of 1,230) and the size classes. Correct.
- Recalculated the whole workbook in LibreOffice. Stored results reproduce, and the message table matches the Results sheet.
- Re-ran every row of the Sensitivity sheet. All figures reproduce once the right change is found. Schedule 3 passes 800 kg at between 2.2 and 2.3 times recorded settlement, as stated.
- Entered all four schedules and no treatment on Own\_Schedule, in average and warm water. Results are identical to the Results sheet.
- Tested odd entries on Own\_Schedule: same-week dates, blank or zero hours, over 24 h, outside 2027–2028, cold water. Each is flagged.
- Moved the two-treatment example by a week either way, in both water conditions. It still passes, as claimed.
- Added new 2026 larvae and temperature readings and an extra 2026 treatment. The history and average conditions update.
- Viewed most of the page images, including the Results, Own\_Schedule, Inputs, Method and Fit pages. Tables and charts are readable and match the cells. No macros are present.

Inspector 2:

- Built an independent daily cohort model from inputs/ and ran all five cases in average and warm water. Peaks, dates and kills agree with the Results sheet to about 1–3%. Schedule 3 is the passing schedule with the fewest treatments.
- Refitted the trial kill curve by maximum likelihood (1.912, -0.534, 0.267, 2.224, control 0.033), growth (29.7, 0.00023, 5.8), pooled cage mortality (0.00242) and biobox settlement (17.5). All match the Method sheet.
- Compared the model with the 13 biobox plate dates and the dive survey. The 8% low average, 14% typical error, 1,195 against 1,219 per m², and the area weighting all hold.
- Checked the temperature and larvae records against inputs/ with no differences. The average and warm rules, the 9 h actual dose on 14 July 2026, wall area, limits and schedule dates are all correct.
- Recalculated the workbook in LibreOffice: no error cells, and the same figures as issued.
- Changed own dates, hours, water, settlement multiplier, rates and an extra 2026 treatment. All flowed through the formulas correctly. Own\_Schedule flags dates that clash, hours over the approval and cold water.
- Re-ran the sensitivity rows. They reproduce, and the weaker-kill rows match when b0 is cut by 0.5. The two-treatment example still passes with either date moved a week, in both water conditions.
- Looked at the page images of the main sheets. Tables and charts are readable and match the figures.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Schedule 3 (22 June, 10 August, 5 October, 12 h each, 36 h a year) is the schedule that meets both limits with the fewest treatments, under average and warm conditions. Schedule 4 also meets both limits but uses four treatments. Margins are wide, so reasonable calibration differences do not change this.
   - The work **agrees**
2. Schedule 1 fails both limits in both years. Average conditions: about 650-900 mussels per m² of 9.5 mm and longer just before the 12 October treatment (limit 400), and about 3,000-3,200 kg killed (limit 800). Warm conditions: about 1,200-1,400 per m² and 4,000-4,100 kg.
   - The work **agrees**
3. Schedule 2 meets L1 but fails L2. Peak of 9.5 mm and longer is about 145-240 per m²; the October treatment kills about 1,400 kg (average) or 1,800 kg (warm). The July treatment kills about 280-460 kg.
   - The work **agrees**
4. Schedule 3 peaks at about 125-135 per m² of 9.5 mm and longer in 2027 (21 June, before the first treatment) and 60-75 in 2028; kills are about 180-310 kg per treatment (average) and up to about 385 kg (warm); peak live weight is about 0.35-0.42 t. Schedule 4: peak about 100-112 per m² in 2027, 23-29 in 2028; kills about 60-240 kg.
   - The work **agrees**
5. No treatment, average conditions: 9.5 mm and longer reaches about 1,650 per m² in late 2027 and 3,500 in late 2028; peak live weight about 4.7 t in 2027 and 15.4 t in 2028. Warm: about 2,400 and 4,500 per m²; 6 t and 19 t. L1 fails.
   - The work **agrees**
6. Rates from the files: von Bertalanffy growth on degree-days with asymptotic length about 30 mm, rate about 0.00023 per degree C-day, growth threshold about 6 deg C (growth cages); adult death about 0.017 per week (cage survival); death of mussels under about 3 mm about 0.11-0.13 per week (fitted to FB season plates); live wet weight in mg about 0.2 x L^2.8.
   - The work **agrees**
7. Treatment kill from KWT-25-118 after control correction (about 3%): logit = -8.9 + 2.2 ln(hours) + 0.27 x deg C, less about 0.5 for mussels 10 mm and up. The 14 July 2026 treatment ran 9 h, not 12 h. Settlement in the tunnel and pump bay (BX plates) is about one third of the forebay rate.
   - The work **agrees**
8. Treated area is 2,900 ft x pi x 8 ft + 9,900 ft² = 82,785 ft² = 7,691 m². Run from a clean start, the model gives about 1,200 live mussels per m² on 7 October 2026 against 1,230 in the dive survey, and BX season plates within roughly 25% on most dates.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
