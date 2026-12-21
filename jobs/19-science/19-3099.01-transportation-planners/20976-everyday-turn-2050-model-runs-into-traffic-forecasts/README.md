# Turn 2050 model runs into traffic forecasts

[All jobs](../../../README.md) › [Science](../../README.md) › [Transportation Planners](../README.md) › everyday assignment for O\*NET task 20976

> **O\*NET task:** Interpret data from traffic modeling software, geographic information systems, or associated databases.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Adjust raw traffic model output to street counts, forecast 2050 volumes on 25 street segments, and map where traffic goes if Western Avenue gets bus lanes. |
|:---|:---|
| Employer (invented) | South Basin Mobility Authority, Los Angeles, CA |
| To hand over | Excel forecast workbook and one 11x17 PDF map |
| Time a person needs from scratch | **19 hours** (three estimates: 18, 19, 20) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Deborah Gonzales, Planning Manager  
> **To:** Nancy Yang  
> **Date:** Tuesday, September 15, 2026, 8:12 AM  
> **Subject:** FW: Western Ave bus lanes: 2050 runs are in  
> **Attachments:** 7 files
>
> Nancy,
>
> This one is yours. I need two files by noon Friday:
>
> 1. Excel workbook. Adjusted AM peak hour, PM peak hour and daily volumes for all 25 segments by direction: Existing, 2050 No Build, 2050 Build. Include v/c and LOS for the peak hours and the model-to-count checks. Follow TP-07 exactly. Put the answers to Darnell's four questions on the first sheet, in plain sentences with the numbers.
> 2. Map. One 11x17 sheet, PDF, AM and PM side by side, showing the two-way change from No Build to Build on every segment. Label each segment with its change. Mark the ones Darnell asks about in question 2.
>
> Both go into the TAC packet as you send them, and Carl loads the workbook volumes into the signal timing files. No raw model volumes presented as forecasts. I want no recommendation on the bus lanes in either file.
>
> Deborah
>
> ---------- Forwarded message ----------  
> **From:** Darnell Riley <driley@southbasinmobility.org>  
> **To:** Deborah Gonzales <dgonzales@southbasinmobility.org>  
> **Date:** Monday, September 14, 2026, 4:47 PM  
> **Subject:** Western Ave bus lanes: 2050 runs are in
>
> Deborah,
>
> Logan has closed the 2050 runs. His export, the count file and TP-07 are attached. The TAC meets September 24 and will ask:
>
> 1. How much traffic comes off Western at each screenline, where does it go, and how much doesn't turn up on any of the parallel streets?
> 2. Which segments are at LOS D or better in No Build and fall to E or F in Build? Which direction, which peak?
> 3. Which parallel segments gain 100 or more vehicles in a peak hour, both directions together, or 10 percent or more?
> 4. How well does the model match the counts, and where should we be careful with it?
>
> Darnell Riley  
> Project Manager, South Basin Mobility Authority

Files that came with it ([all of them as text](inputs-as-text.md)):

- [README\_model\_export.txt](inputs/README_model_export.txt) · text, 2 KB
- [SBMA\_count\_stations\_2026.xlsx](inputs/SBMA_count_stations_2026.xlsx) · Excel workbook, 12 KB
- [TP-07\_Post-Processing\_Rev3.pdf](inputs/TP-07_Post-Processing_Rev3.pdf) · PDF, 49 KB
- [WesternBL\_links.geojson](inputs/WesternBL_links.geojson) · map data, 47 KB
- [flow\_2019BASE\_r14.csv](inputs/flow_2019BASE_r14.csv) · CSV table, 12 KB
- [flow\_2050BD\_r22.csv](inputs/flow_2050BD_r22.csv) · CSV table, 12 KB
- [flow\_2050NB\_r21.csv](inputs/flow_2050NB_r21.csv) · CSV table, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Western\_Ave\_change\_map\_11x17.pdf](output/Western_Ave_change_map_11x17.pdf) · PDF, 159 KB
- [Western\_Ave\_TP07\_volumes.xlsx](output/Western_Ave_TP07_volumes.xlsx) · Excel workbook, 151 KB

Western\_Ave\_change\_map\_11x17.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Western_Ave_change_map_11x17.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Deborah,
>
> The workbook and the map are ready for the TAC packet. Both follow TP-07 Rev. 3, and neither makes a recommendation.
>
> **Darnell's four questions**
> 1. **Diversion:** Inside the bus lane limits, Western loses 440 to 640 vehicles in a peak hour. Normandie picks up the most. Of the loss, 110 to 150 vehicles (21% to 27%) don't turn up on any parallel street. Freeway links aren't in Logan's export, so any shift to I-110 or I-105 is inside that number.
> 2. **Falling from LOS D to E:** None reaches F.
>    - Van Ness, Florence to Manchester: northbound AM and southbound PM
>    - Normandie, Manchester to Century: southbound PM
>    - Vermont, Florence to Manchester: southbound PM
> 3. **Gains of 100 or more, or 10%:** Eight segments, all in both peaks:
>    - Normandie, Slauson to Imperial (four)
>    - Vermont, Florence to Imperial (three)
>    - Van Ness, Florence to Manchester (one)
> 4. **Model fit:** Four of the five screenlines are within 2% of the daily counts. Imperial to El Segundo is 12.7% high, outside the 10% tolerance. Both files say so wherever its numbers appear.
>
> **Before the TAC meets**
> - **Vermont could change the answer to question 2.** The 2050 runs take a lane each way off Vermont, and TP-07's interpolation puts part of that drop into the count year. If those lanes were still open when the counts were taken, Vermont from Florence to Manchester comes off the list. Manchester to Century, southbound PM, goes on. I kept the TP-07 result and showed the check in the workbook. Do you or Darnell know whether the Vermont lanes were still open on the count dates?
> - **One label may draw a question.** Van Ness, Manchester to Century, shows +100 in the AM but is +96 before rounding, so it doesn't meet the question 3 test. The map has a note.
>
> **For Carl**
> - He should load from the Forecasts sheet, where the column headings are in row 7.
> - These are segment volumes, not turning movements.
> - Four peak-hour directions are marked yellow because the model was far enough from the count that TP-07 calls for one adjustment method alone.
>
> The raw model volumes are on their own sheet, marked as not forecasts, because TP-07 requires a trace back to link and run. The Calc sheet also shows them in grey input columns. Both files are dated September 18.
>
> Nancy
>
> Files are in output/:
> - Western_Ave_TP07_volumes.xlsx
> - Western_Ave_change_map_11x17.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every volume, capacity ratio and grade from the source files and all matched. The four questions are answered plainly with numbers, the map agrees with the workbook, weak spots are flagged, and no recommendation is made.
- **Nothing** (counts). I recalculated all 25 segments from the source files and every volume, ratio and grade matched. The four questions are answered plainly with correct numbers, the map agrees with the workbook, and weak spots are flagged without any recommendation.
- **Nothing**. I recalculated every volume and service grade from the source files and all matched. The four questions are answered plainly, the map agrees with the workbook, weak spots are flagged, and no recommendation is made.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook and map can go into the packet as they stand. The volumes, service levels and model checks match a fresh calculation from the source files, all four questions are answered plainly with the right cautions, and no mistakes were found.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | Every adjusted volume and v/c follows the agency procedure correctly, with live formulas traceable from count and model link through to level of service. | Every forecast I recomputed matches the required procedure, with live formulas tracing each figure from count and model run through to level of service. | Every adjusted volume, level of service and change I recomputed from the raw files matched, with live formulas tracing each figure back to its source. |
| What holds it back | The answers sheet is dense, repeating screenline figures in both sentences and a table, and the Vermont caution is hard to follow. | The first sheet is dense, running to two printed pages with many numbers packed into sentences that partly repeat the table. | The first sheet is dense, repeating screenline numbers in both sentences and a table, and the Vermont caveat is hard for committee members to follow. |
| Why this grade | My independent recalculation matched its volumes and ratios apart from rounding ties. It answers all four questions plainly, warns where the model is weak, makes no recommendation, and the map can go straight into the packet. | My independent recalculation matched its volumes, service-level failures and model checks. It answers all four questions plainly, warns where results are fragile, makes no recommendation, and includes a clear map ready for the committee packet. | It follows the agency's procedure exactly, avoids traps such as outdated counts and mixed link directions, answers all four questions with correct numbers, and supplies a clear, complete map. It could go out as sent. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated every forecast, service level and map figure from the source files and all matched. The four questions are answered clearly. The missing warning is only on a workings sheet; the sheets people will use carry it.
- **Nothing** (counts). I recalculated all the volumes and service levels and they match. The four answers and the map agree. The missing warning is only on a background calculation sheet; the answers, forecasts, changes, diversion and map all carry it.
- **Nothing**. I recalculated every volume and service level from the source files and all matched. The four answers and the map agree. The missing warning is only on the back-up calculation sheet; every sheet people will use carries it.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The message says both files warn about the Imperial to El Segundo screenline, where the model runs 12.7% high, wherever its numbers appear. The workbook's Calc sheet shows that screenline's forecasts and service levels with no warning; the procedure asks for one. *(missing)*

The verdict: The volumes, service levels, diversion figures and map all check out against the source files, and the four questions are answered clearly with sensible cautions. The only flaw is a missing accuracy warning on the workbook's calculation sheet, which the message says is there.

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
| What it does best | Every forecast follows the required procedure and traces by live formula back to count, link and run, with the four questions answered plainly up front. | Follows the adjustment procedure exactly with traceable live formulas, then flags how Vermont's lane drop could change which streets fall to LOS E. | It follows the agency's adjustment procedure correctly, with live formulas from count to service level, and answers all four questions with numbers. |
| What holds it back | The calculation sheet omits the required warning about the one screenline where the model runs high, though the message says it appears everywhere. | The calculation sheet shows Imperial to El Segundo results without the required warning that the model runs 12.7% high there. | The calculation sheet shows the Imperial to El Segundo figures without the required warning that the model runs high there. |
| Why this grade | No error that matters was found, both files can go straight into the packet, and it spots that Vermont's lane reduction could change one answer. Most professionals would miss that or leave more slips. | All four questions are answered in plain sentences with correct numbers, the map is ready to print, and the weak spots are disclosed. Most professionals would slip on direction, rounding or the Vermont issue. The one gap is harmless. | Testing found no mistake that matters, the map is clear and ready for the committee, and it spots that Vermont's lane loss could change one answer. Most professionals would miss that or slip somewhere in the calculations. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed TP-07 from the raw inputs for all 25 segments, 2 directions, and AM, PM and daily (Mc, ratio/difference/average, the 0.60 and 1.50 rules, rounding): every volume, v/c, LOS and count year on the Forecasts sheet matched
- Checked NB/SB against link geometry, link IDs against street name and counter location, and that the latest count is used: all correct
- Compared the raw model sheet with the three flow CSVs: no differences
- Question 1: Western losses, parallel gains and the unaccounted share by screenline (AM, PM, daily) all matched my figures
- Question 2: found the same four direction and peak cases going from D to E (VN-02 NB AM, VN-02 SB PM, NO-03 SB PM, VE-02 SB PM), and none reaching F
- Question 3: found the same eight segments, with VN-03 AM at +96.1 correctly left out; only VN-02 PM and NO-02 PM pass 10%
- Question 4: screenlines -1.9, -1.5, -1.4, +0.6 and +12.7%, RMSE 9.3%, and the four single-method flags all reproduced
- Vermont sensitivity with Mc held at 2019: VE-02 SB PM goes D to D and VE-03 SB PM goes D to E, as stated
- Recalculated the workbook in LibreOffice: no differences from the saved values and no errors; formulas are live from model volume and count through to LOS
- Map: 11x17, one page; all 50 change labels, the Question 2 markings, the scale bar and the TP-07 8.2 items are correct and readable
- Message claims checked against the files: consistent, and no recommendation on the bus lanes in either file

Inspector 2:

- Recomputed all 25 stations x 2 directions x AM/PM/daily from the raw CSVs, counts, link geometry and TP-07. All 1,050 volumes, v/c and LOS values on the Forecasts sheet match.
- Checked AB/BA direction from node latitudes, and that each station's link ID sits where the counter location says. All agree.
- Checked that the most recent count is used at the stations with two counts (CR-05, VN-04, WE-02, WE-03, NO-03, VE-02). Correct.
- Recomputed the one-method-alone cases: VN-01 NB AM 0.55, VN-04 SB PM 0.56, NO-05 SB AM 1.57, VE-05 NB PM 1.54. These are the only four, and the right method is used in each.
- Question 1: recomputed the Western loss, the gain on each parallel street, the part not found and its share for all five screenlines, peaks and daily. All match.
- Question 2: searched every direction and peak for LOS D or better going to E or F. Only VN-02 NB AM, VN-02 SB PM, NO-03 SB PM and VE-02 SB PM qualify, as stated.
- Question 3: tested two-way gains unrounded. The same eight segments pass in both peaks, and VN-03 AM is 96.1, so it is rightly excluded.
- Question 4: screenline checks (-1.9%, -1.5%, -1.4%, +0.6%, +12.7%) and percent RMSE of 9.25 all reproduce.
- Recomputed the Vermont check with Mc held at 2019. VE-02 SB PM becomes 0.84/0.90 (D/D) and VE-03 becomes 0.90/0.95 (D/E), as stated.
- Traced the Calc formulas. They are consistent down all 150 rows and live from raw volume and count to LOS.
- Map: page is 17x11 in. All 50 change labels, the Question 2 marks and callouts, the line widths, the scale bar and the items TP-07 8.2 requires are correct and legible.
- Looked for a recommendation or raw volumes presented as forecasts. Found neither; the raw sheet is clearly labelled.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Method: for each of 25 stations x 2 directions x AM/PM/daily, latest count C and the AB or BA flow matched to NB/SB from line geometry; period volume x 0.38 (AM) or 0.28 (PM); Mc interpolated 2019-2050 to count year; forecast = average of ratio and difference. Four single-method cases: VN-01 NB AM (Mc/C 0.55, difference, No Build 545, Build 587), VN-04 SB PM (0.56, difference, 747 / 788), NO-05 SB AM (1.57, ratio, 540 / 546), VE-05 NB PM (1.54, ratio, 943 / 950).
   - The work **agrees**
2. Q1 loss on Western, Build minus No Build, two-way, SL-1 to SL-5: AM peak hour -439, -553, -613, -489, -123; PM peak hour -450, -636, -641, -518, -136; daily about -4,500, -6,200, -6,400, -5,200, -1,300 (14 to 18 percent of daily No Build inside the project limits, about 5 percent south of Imperial).
   - The work **agrees**
3. Q1 where it goes: inside the limits (SL-1 to SL-4) the four parallels pick up 72 to 79 percent of the loss. Normandie takes most (25 to 31 percent), then Vermont (17 to 23), Van Ness (14 to 19), Crenshaw (9 to 14). Not found on any parallel: AM 106, 126, 148, 107, 53; PM 123, 131, 143, 133, 50; daily about 1,300, 1,300, 1,500, 1,300, 500. The volumes alone do not say whether this is mode, route, destination or time shift.
   - The work **agrees**
4. Q2 segments going from D or better to E/F: four, all to E and none to F. Van Ness Florence-Manchester NB AM (v/c 0.88 to 0.96) and SB PM (0.88 to 0.99); Normandie Manchester-Century SB PM (0.83 to 0.92); Vermont Florence-Manchester SB PM (0.86 to 0.92). Vermont Manchester-Century SB PM is E in both (0.92 to 0.97), so it is not newly failing. Western stays at D or better everywhere in Build with one lane fewer.
   - The work **agrees**
5. Q3 parallel segments gaining 100+ veh/h two-way: 16 segment-peaks on 8 segments, AM / PM: Normandie SL-1 137 / 132, SL-2 157 / 178, SL-3 178 / 196, SL-4 131 / 132; Van Ness SL-2 102 / 120; Vermont SL-2 108 / 133, SL-3 121 / 136, SL-4 112 / 106. Only Van Ness SL-2 PM also reaches 10 percent (10.8). Crenshaw never qualifies; nothing qualifies south of Imperial.
   - The work **differs, and the work is right**: Same 16 segment-peaks, but Normandie SL-2 PM also passes 10 percent: 178 on 1,725 is 10.3 percent.
6. Q4 daily screenline model vs count: SL-1 -1.9, SL-2 -1.5, SL-3 -1.4, SL-4 +0.6, SL-5 +12.7 percent. SL-5 (Imperial to El Segundo) is outside the 10 percent tolerance, model high. Daily %RMSE is 9.3 over 25 segments, well under 30.
   - The work **agrees**
7. Q4 care points: screenline totals hide offsetting errors by street. The model runs low on Van Ness (-20, -16, -13, -16, -7 percent daily, SL-1 to SL-5) and somewhat low on Normandie SL-1 to SL-4 (-4 to -11), and high on Crenshaw and Vermont in SL-5 (+17 each). Van Ness is where a new LOS E is forecast.
   - The work **agrees**
8. Existing to No Build: Vermont volumes fall about 10 percent because the BRT takes it from 3 to 2 lanes each way, yet its v/c rises (for example SL-3 SB PM 0.69 to 0.92).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
