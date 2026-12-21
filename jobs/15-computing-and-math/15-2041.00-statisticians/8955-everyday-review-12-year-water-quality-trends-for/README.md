# Review 12-year water quality trends for Alder Pond

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Statisticians](../README.md) › everyday assignment for O\*NET task 8955

> **O\*NET task:** Identify relationships and trends in data, as well as any factors that could affect the results of research.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Test 12 years of brook and intake monitoring data for trends, and separate real changes from the effects of streamflow, a lab change and road salt. |
|:---|:---|
| Employer (invented) | Thibodeau Harlow Associates (engineering and environmental consultants), Bangor, ME |
| To hand over | Word trend report with figures and results table, and Excel workbook of supporting results |
| Time a person needs from scratch | **36 hours** (three estimates: 34, 36, 36) |
| Left for a person after the AI | **20 minutes**, so 99.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Silvia Coleman, Source Water Manager, Orrin Valley Water District  
> **To:** Scott Walsh, Statistician <swalsh@thibodeauharlow.com>  
> **Cc:** Kathleen Hawkins <khawkins@thibodeauharlow.com>  
> **Date:** Monday, January 12, 2026, 8:47 AM  
> **Subject:** Alder Pond tributaries: 12-year trend review
>
> Scott,
>
> The 2025 results are in, so we're ready for the repeat of Dwight's 2014–2018 trend review, now covering January 2014 through December 2025. Same four stations, same three parameters: chloride, total phosphorus, DOC.
>
> What my board's source protection committee needs to know:
>
> 1. What is going up, what is going down, how fast, and how sure are you?
> 2. How much of it is real? We've had some wet years, and we changed labs in July 2019. Phosphorus looks lower since then and one board member is already calling it a success. The 2019 split samples are attached so you can settle that.
> 3. Is chloride following road salt? The Town started using brine on its Crockett Brook routes in winter 2020–21 and wants to know if it shows in the brook.
>
> Please send two files:
>
> - A Word report, six pages or so with figures, that committee members can read without a statistics background. Put the findings up front and include a results table laid out like Table 2 in the 2019 report.
> - An Excel workbook with the numbers behind it: the full trend results, the lab comparison, and the yearly chloride and salt figures.
>
> Stay with the 2019 method so the two reviews can be compared. If you have to depart from it anywhere, say where and why.
>
> I need both by Friday, January 23. The committee meets on the 29th.
>
> Attached:
>
> - Monthly results and field data, 2014–2025
> - 2019 split samples
> - Road salt by watershed
> - Monthly weather at the plant
> - Station and program history
> - The 2014–2018 review
>
> Thanks,  
> Silvia

Files that came with it ([all of them as text](inputs-as-text.md)):

- [OVWD\_lab\_split\_samples\_2019.xlsx](inputs/OVWD_lab_split_samples_2019.xlsx) · Excel workbook, 8 KB
- [OVWD\_monitoring\_program\_history.docx](inputs/OVWD_monitoring_program_history.docx) · Word document, 38 KB
- [OVWD\_plant\_weather\_monthly.csv](inputs/OVWD_plant_weather_monthly.csv) · CSV table, 6 KB
- [OVWD\_road\_salt\_by\_watershed.xlsx](inputs/OVWD_road_salt_by_watershed.xlsx) · Excel workbook, 6 KB
- [OVWD\_trend\_review\_2014-2018\_THA.pdf](inputs/OVWD_trend_review_2014-2018_THA.pdf) · PDF, 75 KB
- [OVWD\_tributary\_results\_2014-2025.xlsx](inputs/OVWD_tributary_results_2014-2025.xlsx) · Excel workbook, 118 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [OVWD\_trend\_results\_2014-2025.xlsx](output/OVWD_trend_results_2014-2025.xlsx) · Excel workbook, 199 KB
- [OVWD\_trend\_review\_2014-2025.docx](output/OVWD_trend_review_2014-2025.docx) · Word document, 520 KB

OVWD\_trend\_review\_2014-2025.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="OVWD_trend_review_2014-2025.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="OVWD_trend_review_2014-2025.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Silvia,
>
> The Word report (six pages, findings first, results table laid out like Table 2) and the Excel workbook are ready for the committee.
>
> **1. What is going up or down**
>
> | | Trend, 2014–2025 | Rate per year |
> |---|---|---|
> | Chloride, Bowden Brook | Up | 3.3% |
> | Chloride, intake | Up | 1.8% |
> | Chloride, Crockett Brook | Rose to 2020, then fell | +4.5%, then −5.5% |
> | Chloride, Ledge Brook | No trend | |
> | Phosphorus, Crockett Brook | Up | 3.6% |
> | Phosphorus, other three stations | No trend | |
> | DOC, all four stations | Up | 1.0% to 1.6% |
>
> We are very sure of the direction of each rise and less sure of the exact rates. The likely range for each is in the report.
>
> **2. How much is real**
> - **Phosphorus:** the drop since 2019 is not a success. On the same water, the new lab read 18% lower on average, and lower in all 24 pairs. Once that is corrected, the drop disappears. The correction also shows that phosphorus in Crockett Brook is rising, which the lab change had mostly hidden.
> - **Wet years:** they do not explain the trends. Allowing for flow changes no result.
>
> **3. Chloride and road salt**
> - **The link:** chloride follows recorded salt in both brooks.
> - **Brine:** it shows in Crockett Brook, where chloride is more than a third below its 2019–20 peak. Fewer storms helped, but salt per storm also fell 24%. This is a good case rather than proof, because private parking-lot salt is not recorded.
>
> **Where I departed from the 2019 method**
> 1. I corrected the old-lab phosphorus results.
> 2. I applied the serial-correlation correction that Dwight recommended for longer records.
> 3. I tested chloride before and after November 2020.
> 4. I added a rainfall check at the intake.
>
> Run on 2014–2018 alone, my calculation reproduces every row of the 2019 table.
>
> **Before the 29th**
> - The "No trend" for Crockett Brook chloride in Table 1 is two opposite trends canceling out. It is footnoted, but someone may ask.
> - The speed of the Crockett Brook phosphorus rise is less certain than its direction. Most of it came between 2018 and 2021, across the lab change.
> - The report has no reviewer line or project number. The 2019 report had both, and Kathleen has not reviewed this one.
>
> Scott
>
> Files are in /work/output:
> - OVWD_trend_review_2014-2025.docx
> - OVWD_trend_results_2014-2025.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 20 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. It answers all three board questions plainly, follows the 2019 method, explains each departure and matches its workbook. The one confirmed slip, a table note that is loose for one brook, changes no result or decision.
- **Nothing** (counts). It answers all three questions clearly, handles the lab change properly and backs its figures in the workbook. The one confirmed slip, a loose table note about phosphorus medians, changes no result, conclusion or recommendation.
- **Nothing**. It answers every question plainly, and recalculating the main figures from the raw data gave the same results. The loose footnote about phosphorus medians misdescribes one brook but changes no result, finding or recommendation.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The note under Table 1 says the corrected phosphorus medians are about 18% lower than those in the 2019 review. At Crockett Brook the median is only about 3% lower (21.7 to 21.1), because phosphorus rose there. *(fact or figure)*

The verdict: The report answers all three of the board's questions clearly, and its trend figures hold up when recalculated from the raw data. The only fault found is a table note that overstates how far Crockett Brook's typical phosphorus level sits below the 2019 figure.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It shows the phosphorus drop came from the lab change, and that correcting for it reveals a real rise in Crockett Brook. | It shows the phosphorus drop came from the lab change, using the split samples, and uncovers a hidden rise in Crockett Brook. | It shows the phosphorus drop comes from the lab change, and that correcting for it reveals a real rise in Crockett Brook. |
| What holds it back | Large blank gaps break up some pages, and parts of the text are dense for committee members without a statistics background. | Pages have large blank gaps, and some passages are dense with rates and intervals for committee members without statistics. | Some passages and tables are dense for lay readers, page breaks leave large blank areas, and one table note overgeneralizes the phosphorus medians. |
| Why this grade | It answers every question up front in plain words, reproduces the 2019 results, explains each change of method, and separates brine from fewer storms. The only confirmed error is a harmless table note. | It answers all three board questions up front, reproduces the 2019 results before extending them, explains each change of method, and is careful about how much credit brine deserves. Only a trivial wording slip was found. | It answers all three board questions up front in plain words, keeps to the 2019 method and explains each departure, and is honest about limits. The workbook backs up the numbers. The only confirmed slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. It answers all three questions, settles the lab issue and matches the 2019 results. The Bowden Brook rate is a true twelve-year figure, and section 4 reports the recent slowdown. The phosphorus note is a small slip that changes no decision.
- **Nothing** (the middle answer). It answers all three questions, reproduces the 2019 results and settles the phosphorus dispute. Bowden Brook's 3.3% is a correct twelve-year rate, and section 4 discloses the recent slowdown. The loose phosphorus note changes no decision.
- **Nothing**. It answers all three questions correctly and explains its changes of method. Bowden Brook's 3.3% is a true twelve-year average, and the report's charts and section 4 show the recent levelling. The phosphorus note slip changes no decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Reword the opening findings, section 2, table notes and message to say Bowden Brook chloride rose about 4% a year until late 2020, with no clear trend since.
- **20 minutes** (counts). Reword the opening findings, section 2, Table 1 footnote, workbook note and message to say Bowden Brook chloride rose until about 2020, with no clear trend since.
- **25 minutes**. Reword the opening findings, section 2, results-table note and message to say Bowden Brook chloride rose until about 2020, with no clear trend since, using figures already in the workbook.

### Confirmed mistakes

Mistakes that matter:

1. The opening findings and the message say chloride in Bowden Brook is rising 3.3% a year, and section 2 says the rise has continued. The work's own figures show no clear trend since late 2020. Only one sentence in section 4 says so. *(reasoning or advice)*

Slips that would do no harm:

1. The note under the main results table says phosphorus medians are about 18% lower than in the 2019 review. At Crockett Brook, where phosphorus is rising, the median is only about 3% lower (21.1 against 21.7). *(fact or figure)*

The verdict: The analysis is sound and clearly explained: it shows the phosphorus drop came from the lab change and that Crockett Brook chloride fell after brine began. Its main fault is presenting Bowden Brook chloride as still rising, when it has levelled off since 2020.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It settles the phosphorus question with the split samples, showing the apparent drop is the lab change and uncovering a real rise in Crockett Brook. | It settles the phosphorus question with the split samples, reproduces every 2019 result, and explains each change of method in plain words. | It settles the phosphorus question with the split samples, then shows the lab change was also hiding a real rise in Crockett Brook. |
| What holds it back | The opening findings say Bowden Brook chloride is rising 3.3% a year, though its own figures show no clear rise since late 2020. | The opening says Bowden Brook chloride is rising 3.3% a year, but its own figures show no clear rise since late 2020. | The opening says Bowden Brook chloride is rising 3.3% a year, though its own figures show no clear rise since late 2020. |
| Why this grade | It answers all three board questions plainly, reproduces the 2019 results, explains each change of method and backs everything in a full workbook. The overstated Bowden Brook headline needs one added sentence; the main conclusions stand. | It answers all three board questions correctly and plainly, with sound methods and a checkable workbook. The Bowden Brook headline hides a recent levelling-off, but the report does disclose it later. Most professionals would deliver less. | It answers all three committee questions plainly, catches the lab effect and the chloride reversal, and explains each change of method. The overstated Bowden Brook headline needs one added sentence, but the twelve-year figure is sound. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-coded the seasonal Kendall test, LOWESS flow adjustment and Hirsch-Slack correction from the raw files: all 12 rows of Table 1 reproduce (rates, p, S, variance; intervals to rounding or within about 0.1 point)
- Ran the same code on 2014-2018: rates, p-values, medians and results match the 2019 Table 2, so the claim of reproducing it is sound
- Recalculated the lab factor from the 24 phosphorus pairs: 0.817, new lab lower in all 24, interval 16% to 21%; the uncorrected and corrected trends in Table 2 reproduce
- Re-ran the before/after November 2020 chloride trends: Crockett +4.5% then -5.5%, Bowden +4.0% then +1.1% (p = 0.31), intake +1.5% then +1.6%; all match the workbook
- Checked the salt figures, Table 3 averages and percent changes, and the correlations (0.83 and 0.82) against the salt file: correct
- Re-ran the sensitivity checks for ice-estimated flows, dry 2025 months, stopping at 2024, and the ends of the lab-factor range: match, no result changes except the Ledge Brook phosphorus case the report discloses
- Compared all 1,671 rows of the Data used sheet with the District file: no differences
- Checked precipitation averages, the 77% State share, the Holm adjustment, non-detect dates and duplicate count: correct
- Viewed all six report pages and the first six workbook page images: figures are readable and agree with the tables
- Compared the Table 1 phosphorus medians with the 2019 medians: the note beneath the table fails for Crockett Brook
- Compared the page 1 and message statements on Bowden Brook chloride with section 4 and the yearly figures: they do not agree

Inspector 2:

- Rebuilt the 2019 method (seasonal Kendall, robust LOWESS span 0.5, seasonal Sen slope) and ran it on 2014-2018: medians, rates, p values and results match the published Table 2, so the 'reproduces every row' claim holds (their interval ends also match to rounding in the workbook).
- Recomputed all 12 rows of Table 1 for 2014-2025 with the Hirsch-Slack correction: n, non-detects, medians, rates, intervals and p values agree to rounding.
- Recomputed the split samples: phosphorus ratio 0.817 (95% interval 0.793 to 0.840), lower in 24 of 24 pairs; chloride and DOC show no difference. Matches.
- Recomputed phosphorus trends as reported and corrected (Table 2 of the report): all match, including the three 'Down' results that vanish.
- Recomputed Crockett Brook chloride before and after November 2020: +4.5% then -5.5% a year, matches.
- Recomputed yearly flow-adjusted chloride by winter for all stations, and checked salt tonnages, storm counts, per-storm figures and before/after averages against the salt file: all match.
- Tested whether the missing April-May 2020 samples create the Crockett peak: leaving April-May out of every year still gives a drop of more than a third (64.5 to 42.1 mg/L).
- Checked the difference from Ledge Brook: no DOC trend is left at the other stations, as stated.
- Checked precipitation averages (38 and 47 inches), the 77% State share and the impervious cover figures against inputs: correct.
- Matched all 1,671 rows of the 'Data used' sheet to the District file: results, flows, half-limit values and corrected values all agree; no formula errors found.
- Read the sensitivity and rainfall tables in the workbook: no Table 1 result changes, as the report claims.
- Looked at all six report pages: figures agree with the tables, text is readable, and the requested files and contents are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Lab change: the 24 split pairs show total phosphorus from the old lab (DEL) about 22% higher than the new lab (NAL): geometric mean ratio 1.22, 95% interval about 1.19 to 1.26. Chloride and DOC show no lab difference (ratios 1.00). Pre-July 2019 phosphorus must be put on the new-lab basis (divide by about 1.22) or the step otherwise modelled.
   - The work **agrees**
2. Phosphorus as reported appears to fall about 2 to 2.5% per year at BB-1, LB-1 and AP-IN (p about 0.01 to 0.02). After the lab adjustment there is no trend at BB-1 (-0.1%/yr, p 0.98), LB-1 (+0.3%/yr, p 0.37) or AP-IN (+0.3%/yr, p 0.47), so the apparent improvement is the lab change.
   - The work **agrees**
3. Phosphorus at Crockett Brook (CB-1) is rising once lab-adjusted: about +3.6% per year flow-adjusted (95% interval about 1.6 to 5.7, p about 0.001), roughly 0.75 ug/L per year. It holds for lab ratios from 1.19 to 1.26. As reported it shows only about +1.3% per year. Village development (impervious cover 11% to 16%) is a plausible but untested cause.
   - The work **agrees**
4. Chloride, seasonal Kendall with Hirsch-Slack correction: BB-1 up about 3.3%/yr (1.9 to 4.9, p about 0.001, about 0.8 mg/L per year) and AP-IN up about 1.8%/yr (1.1 to 2.4, p below 0.001, about 0.19 mg/L per year). No trend at the reference LB-1 (+0.1%/yr, p 0.65).
   - The work **agrees**
5. Chloride at CB-1 has no single 12-year trend (-1.2%/yr, p 0.22) because it reversed: up about 4%/yr in 2014-2020 and down about 6%/yr in 2021-2025, flow-adjusted. Annual median peaked at 62.0 mg/L in 2020 and was 41.1 in 2025. One 12-year test hides this.
   - The work **agrees**
6. Chloride follows road salt. Annual median chloride against tons applied the same winter: r about 0.89 at CB-1 (still about 0.87 with linear trends removed) and about 0.77 at BB-1 (about 0.4 and not significant with trends removed), n = 12 years. CB-1 salt averaged about 205 tons in winters 2014-2020 and 163 in 2021-2025, consistent with the brine change showing in the brook. This is association: later winters also had fewer storm events, and private salt is not recorded.
   - The work **agrees**
7. DOC is rising at all four stations: BB-1 +1.4%/yr, CB-1 +1.6%/yr, LB-1 +1.4%/yr (flow-adjusted, p about 0.004 to 0.006) and AP-IN +1.0%/yr (p 0.001). The rise at the undeveloped reference brook points to a regional cause, not local land use.
   - The work **agrees**
8. Wet years do not explain the trends. Precipitation rose about 2.3%/yr (p 0.03), but sampled flow has no significant trend at any brook (p about 0.06 to 0.21), and flow adjustment changes the rates little. Small differences from all figures here are expected with other reasonable smoothing or lab-adjustment choices.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
