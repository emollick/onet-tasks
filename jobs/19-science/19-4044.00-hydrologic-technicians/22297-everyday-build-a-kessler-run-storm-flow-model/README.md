# Build a Kessler Run storm flow model

[All jobs](../../../README.md) › [Science](../../README.md) › [Hydrologic Technicians](../README.md) › everyday assignment for O\*NET task 22297

> **O\*NET task:** Develop computer models for hydrologic predictions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build a calibrated Excel model that predicts stream flow from forecast rain, so a stream restoration crew knows when its bypass pumps will be overwhelmed. |
|:---|:---|
| Employer (invented) | Wingohocking Stream Restoration, Inc., Philadelphia, PA |
| To hand over | Excel workbook model with a one-page printable trigger table |
| Time a person needs from scratch | **20 hours** (three estimates: 20, 20, 21) |
| Left for a person after the AI | **12 minutes**, so 99% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 12 minutes, 12 minutes, 15 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Kathryn Butler <kbutler@wingohockingstream.com>  
> **To:** Malia OBrien <mobrien@wingohockingstream.com>  
> **Date:** Tuesday, October 20, 2026, 7:12 AM  
> **Subject:** FW: Kessler Run, when do we pull out?
>
> Malia,
>
> See Joe's note below. Build him a rain-to-flow model for Kessler Run in Excel. One workbook, to me by end of day Wednesday.
>
> - Our usual setup: SCS curve number, SCS unit hydrograph, 15-minute step, flow at KR-1. Opal's downloads and the discharge measurements are attached, so you'll need a rating first.
> - Fit it to the storms on record. Hold back 9/27 and 10/8 and show me how it does on those two.
> - Two ground conditions, normal and wet. Call it wet if an inch or more fell in the five days before.
> - Joe has to be able to type in an hourly forecast, pick the ground condition, and see the hydrograph, the peak, when flow passes what the duty pumps carry, and when it drops back under.
> - One tab he can print on a single page and tape up in the trailer: 1, 3, 6 and 12 hour rains, 0.5 to 3 inches by quarter inch, both ground conditions, rain spread evenly. Give peak flow, hours from start of rain until the pumps are beat, and hours until we're back under. Put the trigger rain for each duration at the top, to the nearest 0.05 inch.
> - Run Thursday's forecast (attached) and leave it loaded. I want to compare it with the gauge on Friday, before we set cofferdams.
>
> Kathryn
>
> ---------- Forwarded message ----------  
> **From:** Joe Romero  
> **To:** Kathryn Butler  
> **Date:** Monday, October 19, 2026, 4:48 PM  
> **Subject:** Kessler Run, when do we pull out?
>
> Kathryn, we start pumping Monday. I need to know how much rain floods us out, and how long I've got once it starts. Takes us two hours to get the machines and pumps up the bank. Also how long before we can get back in. Last job we pulled out three times for nothing and got caught once. Something I can read off the wall would be great.
>
> Joe

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2614\_BP-1\_bypass\_plan.pdf](inputs/2614_BP-1_bypass_plan.pdf) · PDF, 4 KB
- [KR-1\_discharge\_measurements.xlsx](inputs/KR-1_discharge_measurements.xlsx) · Excel workbook, 7 KB
- [KR-1\_stage\_15min\_2026-10-19.csv](inputs/KR-1_stage_15min_2026-10-19.csv) · CSV table, 261 KB
- [KR-RG\_rain\_15min\_2026-10-19.csv](inputs/KR-RG_rain_15min_2026-10-19.csv) · CSV table, 213 KB
- [Kessler\_Run\_basin\_data.xlsx](inputs/Kessler_Run_basin_data.xlsx) · Excel workbook, 8 KB
- [QPF\_hourly\_2026-10-20.csv](inputs/QPF_hourly_2026-10-20.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Kessler\_Run\_rain\_to\_flow\_model.xlsx](output/Kessler_Run_rain_to_flow_model.xlsx) · Excel workbook, 1.1 MB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Kathryn,
>
> The Kessler Run workbook is done, with Thursday's forecast loaded. As forecast, Thursday's rain would have flooded the work area.
>
> **Thursday 10/22 (1.55 in, normal ground)**
> - Flow passes the duty pumps (21.8 cfs) about 5:20 PM.
> - It peaks near 51 cfs at 7:15 PM and drops back under about 10:40 PM.
> - It would take only about 1.15 in, with the same timing, to beat the pumps.
> - The forecast was saved Tuesday at 6:20 AM, so check for a newer one.
> - If that rain falls, the ground counts as wet until mid-afternoon Tuesday 10/27. Joe should start Monday on the wet row.
>
> **Trigger rain (inches), steady rain**
>
> | Ground | 1 hr | 3 hr | 6 hr | 12 hr |
> |---|---|---|---|---|
> | Normal | 0.85 | 0.85 | 0.95 | 1.10 |
> | Wet | 0.50 | 0.50 | 0.60 | 0.70 |
>
> These are best estimates with no safety margin. In 1-hour rains, and most 3-hour rains, the pumps are beat within two hours of the first drop. Joe has to pull out on the forecast for those; they are the black boxes on his sheet. All hours on it count from the start of rain.
>
> **Held-back storms**
>
> | Storm | Peak, measured / model (cfs) | Pumps beat, measured / model (hr) | Back under, measured / model (hr) |
> |---|---|---|---|
> | 9/27, wet | 157 / 129 | 2.6 / 2.8 | 6.3 / 6.1 |
> | 10/8, normal | 65 / 61 | 2.9 / 2.9 | 5.6 / 5.4 |
>
> - **Wet side is weaker:** it rests on two fitted storms and ran 17% low on the 9/27 peak. Matching 9/27 would lower the wet triggers by a bit under 0.1 in. I did not adjust for it.
> - **Whole record:** given measured rain, the model called flood or no flood correctly on all 21 storms of 0.10 in or more.
>
> **Judgment calls**
> - **Curve numbers:** the fit gave 78 normal and 87.5 wet. Land cover gives 76 and 88.
> - **Lag:** 0.82 hr fitted, against 1.18 from the SCS equation. I put the difference down to the storm sewers.
> - **Rating:** I left out the 9/17 measurement because leaves on the riffle held the gauge 0.07 ft high. I shifted that stretch of record to match; no flood storm falls in it.
> - **High flows:** above 85 cfs the rating rests on the 8/19 slope-area measurement alone. That does not affect the triggers, but the biggest peaks on Joe's sheet are rough.
> - **Season:** the fit is all July to October storms. Recheck it after the first November storm.
>
> For Friday, I added a "Friday check" tab with Thursday's forecast saved separately, so it stays put if Joe runs another. Paste in the gauge heights and gauge rain, and it shows forecast error apart from model error. Have Opal clear the riffle first.
>
> I checked the workbook in LibreOffice, not Excel, so print Joe's "Trailer sheet" tab once before it goes up.
>
> The file is `output/Kessler_Run_rain_to_flow_model.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 12 minutes | 1 | 1 |
| Without it | 12 minutes | 1 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the forecast, a sample of wall-sheet figures and all the trigger rains, and they hold up. The half-inch mismatch is rounding on the cautious side; the other slips are wording. None changes when Joe pulls out.
- **Nothing** (the middle answer). Everything requested is there and works: the forecast tool, one-page wall sheet, held-back storm checks and Thursday's forecast. The confirmed faults are a borderline rounding mismatch and two wording slips; none would change when the crew pulls out.
- **Nothing**. I re-ran the model separately and got the same flood triggers, peaks and Thursday forecast. Everything asked for is there. The one clashing table cell comes from the rounding she requested, and the trigger box errs safe.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Change the table's "edge" rule so any rain at or over the posted trigger shows "edge", copy it through both tables, reword the footnote to match, and check the one-page print.
- **12 minutes** (counts). Make the table show "edge" wherever rain reaches the rounded trigger, including half an inch in 3 hours on wet ground, then reword the key and check the printed page.
- **12 minutes**. Make the table show "edge" whenever the rain reaches the rounded trigger, reword the note defining "edge" to match, then check the other rows and the one-page print.

**Confirmed mistakes**

Mistakes that matter:

1. The wall sheet contradicts itself for half an inch of rain in 3 hours on wet ground. The trigger box says plan on flooding, but the table row shows "-", meaning the pumps hold. It should be marked "edge" or the rounding explained. *(reasoning or advice)*

Slips that would do no harm:

1. The wall sheet and the Model tab say the model was fitted to storms from July to October. The fitted storms end on September 24, and the October 8 storm was held back as a test. It should say July to September. *(fact or figure)*
2. The wall sheet headline has "Two duty pumps" typed in as fixed text. If someone changes the pump count to one, it reads "Two duty pumps carry 10.9 cfs". The capacity updates but the pump count does not. *(does not work)*

The verdict: A sound, complete model: the gauge rating, storm fit, held-back tests, Thursday forecast and wall table all hold up when recalculated. The one fault that matters is on the wall sheet, which gives opposite answers for half an inch in 3 hours on wet ground.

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
| What it does best | A live, well-fitted model feeds a one-page wall sheet that tells the superintendent when to pull out and flags storms giving too little warning. | A live model that predicts both held-back storms well and gives Joe a one-page wall sheet showing when he has no time to pull out. | A live, well-fitted model that calls both held-back storms correctly and gives the crew a readable one-page flood sheet with a two-hour pull-out warning. |
| What holds it back | For half an inch in 3 hours on wet ground, the trigger box says flooding while the table says the pumps hold. | For half an inch in 3 hours on wet ground, the wall sheet's trigger says flood while its table says the pumps hold. | On the wall sheet, half an inch in 3 hours on wet ground reads as flooding in the trigger box but as pumps holding in the table. |
| Why this grade | Everything requested is there and working. It handles the debris-affected gauge reading, tests honestly against both held-back storms, and adds a ready Friday comparison. The one wall-sheet contradiction is a borderline rounding case that errs toward caution. | Everything asked for is there and works. It leaves out the standby pump, corrects the debris-affected reading and tests honestly against held-back storms. The one contradictory table cell is borderline, and the trigger above it errs safe. | Everything asked for is there and works. It caught the leaf-clogged gauge reading, left out the standby pump, and added a ready Friday comparison. The one contradiction sits at a borderline rainfall, and the trigger box errs toward safety. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The model matches past storms well, Thursday's forecast is loaded, and the wall sheet prints on one page. The one conflicting cell is a borderline rounding case, and the trigger box above it already says plan on flooding.
- **Nothing** (the middle answer). The workbook does everything asked, matches the held-back storms well and has the right forecast loaded. The one wall-sheet mismatch is a borderline rain, the top box errs safe, and the sheet says near-trigger rains could go either way.
- **Nothing**. The model matches the recorded storms, Thursday's forecast is loaded, and the wall sheet is clear. The half-inch mismatch comes from rounding, and the large trigger box gives the safer answer. The message slip doesn't affect Joe's correct sheet.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **12 minutes**. Change the table's warning rule so any rain at or above the top-box trigger shows "edge" instead of a dash, reword the footnote explaining "edge", and recheck the one-page print.
- **12 minutes** (counts). Change the table's warning rule so any rain at or above the top-box trigger shows "edge", copy it through both tables, reword the footnote to match, and recheck the printout.
- **15 minutes**. Change the table's warning rule so any rain at or near the top-box trigger shows "edge" instead of a dash, reword the note explaining "edge", then recheck the printed page.

### Confirmed mistakes

Mistakes that matter:

1. The wall sheet contradicts itself for half an inch of rain over 3 hours on wet ground. The top box says plan on flooding; the table shows a dash, meaning the pumps hold. That cell should carry a warning. *(reasoning or advice)*

Slips that would do no harm:

1. The message says the black boxes, where pumps are beat within two hours, are the 1-hour and most 3-hour rains. Seven 6-hour rains are black too, including wet ground from 1.75 inches up. The wall sheet marks them correctly. *(missing)*

The verdict: A sound, working flood model that fits the recorded storms, admits its weak spots and has Thursday's forecast loaded correctly. One fix is needed before the wall sheet goes up: it gives opposite answers for half an inch in 3 hours on wet ground.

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
| What it does best | It turns gauge records into a working, honestly tested flood model with a one-page wall sheet the superintendent can act on. | A live, well-fitted model that tests honestly on the held-back storms and gives the superintendent a clear one-page wall sheet. | A live, well-fitted model that catches the leaf-fouled gauge reading and gives the superintendent clear pull-out times on one printable page. |
| What holds it back | On wet ground, half an inch over three hours shows as "pumps hold" although the trigger box above says plan on flooding. | On the wall sheet, half an inch over three hours on wet ground reads as flooding in one place and pumps holding in another. | On the wall sheet, half an inch in 3 hours on wet ground reads "plan on flooding" at the top but "pumps hold" in the table. |
| Why this grade | Everything asked for is there and works: forecast tool, wall sheet, held-back storm test and Thursday's run. It caught the leaf-blocked gauge reading and left out the standby pump. One borderline table cell conflicts with its trigger. | Everything requested is there and works. It caught the leaf-fouled gauge reading, left out the standby pump and admits the wet-ground side is weaker. One borderline wall-sheet cell contradicts the trigger box, but that is quickly fixed. | Everything asked for is there and works, tested honestly against two held-back storms, with limits stated. One borderline table cell conflicts with the trigger box, but the trigger box errs toward caution. Most professionals would deliver less. |

<details>
<summary>1 report that did not hold when checked</summary>

- It says 'Peaks over about 220 cfs are bigger than anything measured here and are rough.' The largest discharge measured is 198 cfs, a slope-area estimate rated poor, and the largest current-meter measurement is 84.8 cfs. The 220 is the fitted curve's own reading of the 8/19 peak. The sheet therefore tells the reader that peaks from about 85 to 220 cfs are backed by measurement, while the cover message says the rating above 85 cfs rests on that one estimate.
  - Dropped: The note is true: nothing measured exceeds 220 cfs. The recorded 4.35 ft peak converts to 219 cfs. It never says lower peaks are well measured.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rating refitted from the 11 usable discharge measurements: C 16.66, b 1.809, pumps beat at GH 1.36 ft. Matches.
- Pump capacity 2 x 4,900 gpm = 21.83 cfs, P-3 not counted. Matches BP-1.
- All 9,887 stage and rain rows in the Record tab compared with the CSVs: no differences. The 9/15-9/17 debris shift fits the record, and no flood storm falls in it.
- Storm list rebuilt from the rain record: 21 storms of 0.10 in or more. Totals, prior 5-day rain and normal/wet classes match.
- CN and lag refitted independently on the 7 storms: 77.7 / 87.4 / 0.81 h. Matches the stated best fit.
- Held-back storms re-run: 9/27 gives 157 measured / 129 model cfs, 10/8 gives 65 / 61. Times over and under match.
- Thursday forecast re-run: peak 50.7 cfs at 7:15 PM, over at 5:20 PM, under at 10:40 PM, break-even about 1.14 in. Matches.
- All 88 trailer-table storms recomputed: peaks, beat hours and under hours match.
- Trigger rains solved directly: normal 0.858/0.873/0.930/1.078 in, wet 0.501/0.519/0.575/0.714 in. They round to the sheet's values.
- Trailer sheet triggers compared with the table below them: they conflict at wet ground, 0.50 in, 3 hours.
- Sensitivity of triggers to the rating above 85 cfs: they move by 0.02 in or less, so the message's claim holds.
- Composite CN 76.0, ARC III 87.9 and SCS lag 1.18 h recomputed. They match.
- Wet-ground expiry after Thursday's rain: about 3:45 PM Tuesday 10/27. Matches the message.
- Forecast tab run in LibreOffice with two storms, a blank grid, text in a cell and changed pump count: all handled properly.
- Friday check tab run with the 10/8 gauge data pasted in: works and gives the right peaks and times.
- Page images checked: the trailer sheet fits one page and is readable.

Inspector 2:

- Pump capacity: 2 x 4,900 gpm = 21.83 cfs, P-3 correctly left out; matches BP-1.
- Rating: refit inputs and residuals checked against the measurement file; No. 9 debris shift window matches the logger record; staff reading at capacity is 1.36 ft. OK.
- Record tab: all 9,887 rows of stage and rain match the two CSV downloads; no mismatches.
- Independent SCS curve number / unit hydrograph model in Python reproduced the storm peaks and crossing times to within about 0.3 cfs and 0.02 hr.
- Refit on the seven storms gave CN 77.7 / 87.4 and lag 0.81 hr, against 78 / 87.5 / 0.82 used. OK.
- Held-back storms 9/27 and 10/8: peaks, beat times, back-under times and ground class reproduced as reported.
- Storm list: all 21 rains of 0.10 in or more are included; prior 5-day totals and wet/normal class are right.
- Thursday forecast: hourly values and hour-ending placement match the QPF file; 50.7 cfs at 7:15 PM, over at about 5:20 PM, under at about 10:40 PM reproduced.
- Message claims on 1.15 in to beat the pumps, wet until mid-afternoon 10/27, and the wet trigger shift for 9/27 all check out.
- Trigger rains solved directly: 0.858, 0.873, 0.930, 1.078 normal and 0.501, 0.519, 0.575, 0.714 wet; the rounding shown is right.
- Recalculated the Forecast tab in LibreOffice with wet ground, two bursts, late rain, small rain and no rain: answers are sensible in every case.
- Friday check tab: pasted the 10/8 gauge record and rain; measured and gauge-rain model columns filled correctly.
- Trailer sheet: prints on one page, black boxes are applied correctly; compared the trigger block with the table rows and found one conflict.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Duty pump capacity: 2 x 4,900 = 9,800 gpm = 21.8 cfs (P-3 is standby, not counted). On the rating this is about 1.35-1.37 ft gauge height at KR-1.
   - The work **agrees**
2. Rating at KR-1: about Q = 16.6(GH - 0.20)^1.79 with the surveyed zero-flow point, or about 18.2(GH - 0.24)^1.70 if the offset is fitted; either fits within about 7%. Measurement 9 (9/17) needs its GH lowered 0.07 ft for debris on the control, as does the stage record from about 9/15 to 9/17 10:30.
   - The work **agrees**
3. Curve numbers fitted to the seven normal-ground and three wet-ground storms less the two held back: normal about 78 (76.5-80), wet about 87-88 (86-89.5). Land cover table gives a composite TR-55 starting value of about 76.
   - The work **agrees**
4. Fitted lag about 0.8-0.85 hr (0.75-0.95 acceptable), time to peak about 0.95 hr at a 15-min step, drainage area 1.42 sq mi; base flow about 1.7-2 cfs. The SCS lag equation from the basin sheet gives a longer start value, about 1.2 hr; the record supports the shorter one.
   - The work **agrees**
5. Held-back storms, calibrated on the rest: 9/27 (wet, 1.08 in) modeled peak about 125 cfs against about 146 observed, roughly 14% low; 10/8 (normal, 1.24 in) about 58 against about 64 observed, roughly 8% low; Nash-Sutcliffe about 0.96 for both.
   - The work **agrees**
6. Trigger rain, spread evenly, normal ground: 1 h about 0.85, 3 h 0.90, 6 h 0.95, 12 h 1.10 in. Wet ground: 1 h about 0.50, 3 h 0.55, 6 h 0.60, 12 h 0.75 in. Within about 0.10 in depending on fit.
   - The work **agrees**
7. Thursday 10/22 forecast: 1.55 in over 14 h from 10:00, normal ground (no rain in the prior five days). Peak about 49 cfs (43-60) near 19:15-19:30, about 2.0 ft at KR-1; passes 21.8 cfs about 17:30 (17:00-18:00), back under about 22:45.
   - The work **agrees**
8. Sample table cells: normal ground, 1.5 in: 1 h about 155-160 cfs, 6 h about 80 cfs passing capacity about 4 h after rain starts and back under at about 7.5 h. For 1-hour rains, and for many 3-hour rains, capacity is passed less than the 2 hours needed to pull out, so the crew must act on the forecast, not on the rain starting.
   - The work **agrees**

</details>

### Checks on the graders

This assignment was also used to test the graders: a second grading by fresh graders, a hurried version of this work, a version with three planted mistakes. See [22297-everyday](../../../../grader-tests/22297-everyday/README.md).

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
