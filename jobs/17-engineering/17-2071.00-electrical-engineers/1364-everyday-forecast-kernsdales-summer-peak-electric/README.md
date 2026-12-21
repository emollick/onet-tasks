# Forecast Kernsdale's summer peak electric load

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical Engineers](../README.md) › everyday assignment for O\*NET task 1364

> **O\*NET task:** Collect data relating to commercial or residential development, population, or power system interconnection to determine operating efficiency of electrical systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a workbook forecasting summer peak load through 2031 for a small borough's substation, transformers and feeders, and show when any of them goes over its limit. |
|:---|:---|
| Employer (invented) | Little Lehigh Power Engineers, Allentown, PA (consultant to Kernsdale Borough Electric) |
| To hand over | Excel workbook with live formulas, a one-page summary, a chart and backup sheets |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Gregory Oliver, P.E. <goliver@littlelehighpower.com>  
> **To:** Soo-ah Vega <svega@littlelehighpower.com>  
> **Date:** Monday, July 20, 2026, 8:41 AM  
> **Subject:** FW: Kernsdale load forecast, 2026 update
>
> Soo-ah,
>
> Debra's data for the annual Kernsdale forecast is in, see below. Please do the 2026 through 2031 summer peak forecast for the six feeders, both transformers and the substation, per their planning criteria (Rev. 4).
>
> I need one Excel workbook, with formulas left live so we can roll it forward next year:
>
> - A summary sheet that prints on one 11x17 page. For each feeder, transformer and the station with one transformer out: kW, kVA and percent of limit by year, and the first year over the limit, if any. Put the 2025 load factor and solar penetration there too, and the housing check Debra asks for.
> - A chart of station kVA against the one-transformer-out limit.
> - Backup sheets for the base peaks and weather adjustment, new load by project, and solar.
>
> Forecast and loading only. Fixes and costs are a separate job. I'd like it by Thursday so I can look it over before it goes to Debra on Friday.
>
> Greg
>
> ---------- Forwarded message ----------  
> **From:** Debra Williams, Electric Superintendent, Kernsdale Borough  
> **Date:** Friday, July 17, 2026, 3:12 PM  
> **Subject:** Kernsdale load forecast, 2026 update
>
> Greg,
>
> Files for this year's forecast are attached: 2025 hourly SCADA, 2025 weather from the sewer plant, system data with the switching log, the one-line, the planning office's development list, our interconnection log, and the criteria we adopted in March. I'm presenting the summary sheet to Council on the 28th.
>
> They will ask whether our new housing count is reasonable. Please compare the homes we are counting from 2025 to 2030 with the regional household projections, also attached, and say in a line or two what the difference means for the forecast.
>
> Thanks,  
> Debra

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DER\_Interconnection\_Log\_2026-07.xlsx](inputs/DER_Interconnection_Log_2026-07.xlsx) · Excel workbook, 9 KB
- [Development\_Tracker\_2026-07.xlsx](inputs/Development_Tracker_2026-07.xlsx) · Excel workbook, 9 KB
- [KBE-PLN-02\_Planning\_Criteria\_Rev4.docx](inputs/KBE-PLN-02_Planning_Criteria_Rev4.docx) · Word document, 39 KB
- [KBE\_One-Line\_Kernsdale\_Sub.pdf](inputs/KBE_One-Line_Kernsdale_Sub.pdf) · PDF, 4 KB
- [KBE\_SCADA\_hourly\_2025.csv](inputs/KBE_SCADA_hourly_2025.csv) · CSV table, 582 KB
- [KBE\_System\_Data.xlsx](inputs/KBE_System_Data.xlsx) · Excel workbook, 10 KB
- [TRRPC\_Household\_Projections\_2025\_Series.pdf](inputs/TRRPC_Household_Projections_2025_Series.pdf) · PDF, 3 KB
- [WWTP\_weather\_daily\_2025.csv](inputs/WWTP_weather_daily_2025.csv) · CSV table, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Kernsdale\_Load\_Forecast\_2026-2031.xlsx](output/Kernsdale_Load_Forecast_2026-2031.xlsx) · Excel workbook, 1.8 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Greg,
>
> The Kernsdale forecast workbook is ready for your review. Two limits are passed, both first in 2028.
>
> | | 2026 | 2027 | 2028 | 2031 | First year over |
> |---|---|---|---|---|---|
> | Station, one transformer out (28,750 kVA) | 90.8% | 97.0% | 101.9% | 104.9% | 2028 |
> | F21 Ridge Ave (6,318 kVA) | 95.1% | 97.0% | 101.6% | 105.5% | 2028 |
>
> - **Other feeders:** none goes over. F22 is closest, at 96.5% in 2031.
> - **Transformers:** with both in service, T1 peaks at 51% of nameplate and T2 at 69%.
> - **Solar penetration:** F13 (44%) and F23 (33%) are over the 15% mark.
>
> **Both 2028 results are close.** Each moves to 2029 if one project with only final plan approval drops out. For the station that is the EV fast charge plaza (672 kW counted). For F21 it is the Ridge Ave Elementary addition (122 kW). These tests are at the bottom of the Forecast sheet, not on the Summary, so you can decide whether Debra should have them before Council.
>
> **Housing check:** we count 481 homes from 2025 to 2030, and the region projects 395 households. I called our count reasonable, because 356 of the 481 are already built, under construction or permitted. At the regional number, the 2030 station load would be about 170 kVA lower (0.6% of the limit), and no first year over a limit would change. Fox Hollow is not counted because it is in PPL territory.
>
> **Judgment calls to check:**
> - **Switching days:** I left out July 8–9 for F11 and F12, and August 11–13 for F21 and F23. If kept, F21 would have peaked at 8,143 kW instead of 5,825.
> - **Load letters:** I used 60% of the letter kW, then applied the status weight.
> - **Landfill solar:** it is credited from summer 2027 on a planned April 15, 2027 start. If it slips past June 1, 2027, the station is at 98.4% that year, still under.
> - **2026 figures:** these are forecast, since no readings from this summer were in the files.
>
> The station kVA chart is on the Summary, which fits one 11x17 page. Formulas are live, and the Notes sheet has the checks and roll-forward steps. It needs Excel 2019 or later. I checked it in LibreOffice, not Excel, so please look at the print preview before it goes to Debra.
>
> The workbook is `output/Kernsdale_Load_Forecast_2026-2031.xlsx`.
>
> Soo-ah

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Base peaks, weather adjustment, new load and solar match the source files and the borough's rules. The summary fits one page, the formulas are live, and the housing question is answered plainly.
- **Nothing** (counts). The forecast follows the Borough's written rules, and my own recalculation of the starting figures matched. The one-page summary, chart, housing answer and backup sheets are all there, with working formulas.
- **Nothing**. The starting peaks and weather adjustments matched my own recalculation, and the forecast follows the town's rules. The one-page summary, chart, housing answer and backup sheets are all there, with working formulas for next year.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook follows the borough's planning rules and correctly finds that the Ridge Ave feeder and the one-transformer-out station limit are both first exceeded in 2028. Every requested item is there, formulas are live, and checking turned up no real mistakes.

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
| What it does best | Applies the planning criteria correctly throughout, avoids the traps in the data, and puts the 2028 overloads in plain words at the top. | Every criteria rule is applied correctly in live formulas, and a one-page summary states plainly what goes over its limit and when. | It applies the utility's planning rules correctly throughout, avoiding the data traps, and puts the council's answers on one clear page with live formulas behind it. |
| What holds it back | Small print on the Council sheet, and the sensitivity of the 2028 dates to single projects appears only on a backup sheet. | Backup sheets are dense, with small print and wide project tables split across pages, so checking them on paper is slow. | Backup sheets are dense and print awkwardly, and the test of how firm the 2028 overloads are is buried below the forecast calculations. |
| Why this grade | Every item asked for is there, no mistake that matters was found, and formulas stay live with checks and roll-forward steps. The one-page summary is ready for Council, which is more than most engineers would deliver. | My recalculation of base peaks, weather adjustment and power factors matched. It avoids the traps in the data, answers the housing question with a tested effect, and gives a Council-ready page plus useful checks on close calls. | Everything requested is there and no significant error was found. Temporary switching, the closed mill and out-of-territory homes are handled correctly. The summary is ready for Council, and self-checks and roll-forward steps exceed what most engineers would supply. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The base peaks match my own calculation from the raw meter data, and the town's planning rules are followed throughout. The one-page summary, chart, housing check and live backup sheets are all there, and close calls are flagged.
- **Nothing** (counts). I recalculated the peaks, weather adjustment, new load, solar and housing figures from the source files and they match. The summary prints on one page, formulas are live, and the close calls are openly flagged.
- **Nothing**. I recomputed the starting loads from the raw readings and they match. The method follows the utility's rules, the summary is clear on one page, and close calls and assumptions are openly flagged for the reviewer.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The forecast follows the Borough's planning rules, and its figures hold up when recalculated from the source data. It correctly shows the station and the Ridge Ave feeder first passing their limits in 2028, and nothing was found wrong with it.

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
| What it does best | It applies the borough's planning rules correctly to messy data, with live formulas from hourly readings to a clear one-page summary. | It applies the planning criteria correctly throughout, avoids every trap in the data, and traces each result through live formulas. | It applies the Borough's criteria correctly throughout, avoiding the traps in the data, and puts the answer on one clear, live-formula summary page. |
| What holds it back | The Council-facing summary does not say the 2028 overloads hinge on single unpermitted projects; that appears only in the message and a backup sheet. | The Summary page does not say that both 2028 overloads are close and depend on single unpermitted projects. | The sensitivity of both 2028 results to single unpermitted projects is missing from the Summary, and some backup sheets print small or awkwardly. |
| Why this grade | It avoids the traps in the files, such as temporary switching days, a closed mill and homes served by another utility. Everything asked for is there, checked and reusable next year, and close calls are flagged to the reviewer. | My recalculation of the base peaks and weather adjustment matched. Everything requested is there on a clean one-page summary, with live formulas, built-in checks, roll-forward steps and an honest note on how close the 2028 results are. | Every requested item is there and no significant error was found. It handles switching days, closed loads and out-of-territory homes correctly, tests how firm the 2028 results are, and can be reused next year. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the whole forecast in Python from the raw SCADA, weather, tracker, interconnection log and Rev. 4 criteria. All kW, kVA, percent-of-limit and first-year results for the six feeders, T1, T2 and station match.
- Base peaks, peak dates and hours, WT, slopes, normalized peaks, power factors and coincidence factors match. Switching-day, weekday and holiday exclusions are right, including the EPT/EST offset.
- New load by project matches: load letter 60% times status weight, occupancy running totals less 6/1/2025, Fox Hollow excluded, sketch and withdrawn projects at zero.
- The transfer (410 kW, F21 to F22) and the closure (436 kW, F12) are applied with the right sign and timing.
- Solar credit start years and penetration match the log: F13 44.1%, F23 32.8%, station 15.9%. Batteries and under-review applications are excluded.
- Load factors match the annual average over the measured base peak, with telemetry blanks left out.
- Housing check: 480.8 homes counted against 395 regional, 356 firm, about 170 kVA effect in 2030. No first year over a limit changes when homes are scaled. All confirmed.
- Sensitivity tests confirmed: without the EV plaza the station is at 99.5% in 2028, without the school addition F21 is at 99.6%, and without landfill solar the station is at 98.4% in 2027.
- Full recalculation in LibreOffice gave no differences from the stored values and no error cells.
- Roll-forward trial with base year 2026, shifted data and shifted tracker columns: years, dates, closures and checks all updated correctly.
- Summary is set to 11x17 landscape, fit to one page, and renders on one page with the station kVA chart and limit line. The requested backup sheets are present.
- Figures and claims in the cover message agree with the workbook and the source files.

Inspector 2:

- Computed the whole forecast independently in Python from the raw SCADA, weather, tracker, DER log and criteria. All feeder, T1, T2 and station kW, kVA and percent-of-limit figures match for 2026 to 2031.
- Compared the pasted SCADA (8,760 hours) and weather (365 days) sheets with the source files: no differences.
- Base peaks, exclusion days, WT, slopes, normalized peaks, power factors and coincidence factors all match my own fit.
- Checked new load by project: Table 1 rates, 60% of load letters, status weights, June 1 2025 occupancy netted out, Fox Hollow (PPL) excluded. All match.
- Checked solar credits and penetration against the log, including in-service dates against June 1, withdrawn and under-review cases, and batteries. All match; F13 44.1% and F23 32.8% are marked.
- Checked the 410 kW transfer from F21 to F22, the 436 kW knitting mill closure and the feeder and transformer limits against system data and the one-line. Correct.
- Load factors recomputed from all telemetered hours: match.
- Housing check: 480.8 homes counted, 395 regional, 356 built, under construction or permitted, about 170 kVA effect in 2030, no change in first year over. All confirmed.
- Message claims confirmed: 2028 moves to 2029 without the EV plaza or the school addition, 98.4% if the landfill solar slips, 8,143 kW on F21 if the switching days are kept.
- Full recalculation in LibreOffice: no difference from saved values, no error cells, all nine workbook checks read OK.
- Set the EV plaza and school to withdrawn: tables, first-year-over cells and summary sentences updated correctly.
- Rolled the base year to 2026 with shifted data: the forecast rolled correctly. Only the housing check gave errors, because it needs 2025 and 2030 columns in the tracker, which the Notes sheet says.
- Kept July 9 in the fit: no result moved by 1 kW, as the Notes sheet states.
- Rendered the workbook: the Summary prints on one 11x17 landscape page, the chart is readable and its data matches the table. The requested backup sheets are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Measured 2025 base peaks in normal configuration, kW: F11 4,497; F12 3,356; F13 4,212; F21 5,825 (7/30/2025); F22 3,869; F23 3,202 (all others 6/24/2025). The raw SCADA maximums on F11 (5,479 on 7/8) and F21 (8,143 on 8/12) are left out because the switching log shows other feeders' load on them those days.
   - The work **agrees**
2. Peaks normalized to a weighted temperature of 86.0 F, kW: F11 about 4,630; F12 3,449; F13 4,276; F21 6,124; F22 3,981; F23 3,258. Slopes are about 92, 64, 44, 127, 77 and 38 kW per degree F, from straight-line fits on normal-configuration weekdays with WT of 72 F or more.
   - The work **agrees**
3. F21 is the only feeder that goes over its limit of 6,318 kVA (75% of 390 A at 12.47 kV). It is at about 6,127 kVA (97%) in 2027, 6,418 kVA (102%) in 2028 and 6,667 kVA (106%) in 2031. This is after moving 410 kW from F21 to F22 in March 2026.
   - The work **agrees**
4. The station goes over the one-transformer-out limit of 28,750 kVA (115% of 25 MVA) first in 2028. Station kVA for 2026 to 2031 is about 26,110; 27,890; 29,280; 29,840; 30,050; 30,160, using a coincidence factor of 0.975 and a power factor of 0.954.
   - The work **agrees**
5. With both transformers in service, T1 and T2 stay within 25 MVA. In 2031 T1 is about 12,860 kVA (51%) and T2 about 17,300 kVA (69%).
   - The work **agrees**
6. Forecast kVA in 2031 for the other feeders: F11 about 5,065 (80% of limit); F12 3,548 (66% of its 5,346 kVA limit); F13 4,612 (73%); F22 6,095 (96%); F23 4,963 (79%). F12 includes the loss of 436 kW from the closed knitting plant. F23 includes 1,410 kW for the cold storage, 60% of its 2,350 kW load letter.
   - The work **agrees**
7. 2025 load factor: F11 0.50, F12 0.51, F13 0.60, F21 0.49, F22 0.47, F23 0.57, station 0.53. Solar penetration: F11 3.0%, F12 0.8%, F13 44.1%, F21 9.8%, F22 5.7%, F23 32.8%, station 15.9%. F13 and F23 are marked as over 15%. The 2,000 kW Kern Rd project is under review and not counted.
   - The work **agrees**
8. Housing check: about 481 weighted new homes counted from June 2025 to June 2030 (584 before weighting, leaving out the sketch plan and the township project that PPL serves), against a projected gain of 395 households (4,930 to 5,325). The forecast is about 86 homes higher, worth roughly 170 kW or 0.6% of station load, which does not change either 2028 result.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
