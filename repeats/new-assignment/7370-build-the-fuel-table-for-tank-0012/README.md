# Build the fuel table for tank 0012

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 7370 of [Mathematicians](../../../jobs/15-computing-and-math/15-2021.00-mathematicians/README.md)

> **O\*NET task:** Perform computations and apply methods of numerical analysis to data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/15-computing-and-math/15-2021.00-mathematicians/7370-everyday-reduce-the-cr-26-14-thermometer-calibration/README.md).

| What was asked | Reduce a fuel tank calibration log to volumes and heights, then build and check the lookup table that the aircraft's fuel quantity computer will load. |
|:---|:---|
| Employer (invented) | Fourche Bend Aviation, Inc., Little Rock, AR |
| To hand over | Loadable CSV fuel table and Excel data package |
| Time a person needs from scratch | **11 hours** (three estimates: 9, 11, 11) |
| Left for a person after the AI | **15 minutes**, so 97.7% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 15 minutes, 15 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Walter Vasquez, Applied Mathematics <w.vasquez@fourchebend.com>  
> **Date:** Friday, July 17, 2026, 9:12 AM  
> **Subject:** FW: AFT-1 S/N 0012 fuel quantity table, stand log attached
>
> This one is yours. Reduce the log and build the table to ANP-0640 Rev C. I need two files back:
>
> 1. `FQT_AFT1_SN0012.csv`, the table file, ready to load
> 2. `CAL-26-0417_data_package.xlsx`, the section 7 workbook
>
> Send both to me by noon Tuesday, July 21. I'll sign them and pass them to Maxine and to Anita Howard in Quality.
>
> This is our first -3 tank. The heights we used on S/N 0011 were picked for the -1, so choose a new set. The 0011 file is attached for format.
>
> Walter
>
> ---
>
> **From:** Maxine Hunt, Fuel Systems Engineering <m.hunt@fourchebend.com>  
> **Sent:** Thursday, July 16, 2026, 4:47 PM  
> **To:** Walter Vasquez  
> **Cc:** Bobby Lane; Anita Howard  
> **Subject:** AFT-1 S/N 0012 fuel quantity table, stand log attached
>
> Walter,
>
> Bobby and Aaron finished the stand runs on S/N 0012 this morning. There are five calibration attitudes and a check run at +3.5. We need the fuel quantity table for the FQC. It gets loaded Wednesday morning, ahead of the Shipset 12 ground fueling test.
>
> The -3 is longer than the -1 and has the heater duct running through it, so the volume curve changes slope partway up. The duct is on the tank data sheet.
>
> Attached:
>
> - `CAL-26-0417_stand_log.xlsx`: stand log, all six runs
> - `MC-26-1183_probe_2296.pdf`: probe certificate
> - `AFT1-3_tank_data_sheet.pdf`: tank data sheet
> - `ANP-0640_RevC.pdf`: the procedure
> - `FQT_AFT1_SN0011.csv`: table file for the last tank
>
> Bobby's remarks are on the run sheets.
>
> Maxine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AFT1-3\_tank\_data\_sheet.pdf](inputs/AFT1-3_tank_data_sheet.pdf) · PDF, 4 KB
- [ANP-0640\_RevC.pdf](inputs/ANP-0640_RevC.pdf) · PDF, 6 KB
- [CAL-26-0417\_stand\_log.xlsx](inputs/CAL-26-0417_stand_log.xlsx) · Excel workbook, 21 KB
- [FQT\_AFT1\_SN0011.csv](inputs/FQT_AFT1_SN0011.csv) · CSV table, 1 KB
- [MC-26-1183\_probe\_2296.pdf](inputs/MC-26-1183_probe_2296.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CAL-26-0417\_data\_package.xlsx](output/CAL-26-0417_data_package.xlsx) · Excel workbook, 155 KB
- [FQT\_AFT1\_SN0012.csv](output/FQT_AFT1_SN0012.csv) · CSV table, 1 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders did not see it.

> Walter,
>
> The table file and the data package for S/N 0012 are ready for your signature. The table passes every section 6 check:
>
> | Item | Check | Result | Limit |
> |---|---|---|---|
> | 6.1 | Largest table minus measured, 221 calibration points | 0.43 gal | ± 0.60 gal |
> | 6.2 | RMS, worst run | 0.15 gal | 0.30 gal |
> | 6.3 | Largest table minus measured, check run at +3.5° | 0.69 gal | ± 2.69 gal |
> | 6.4 | Level volume at 30.00 in: 538.8 gal, against 541.0 design | −0.41 % | ± 1.0 % |
> | 6.5 | Table and file rules | All met | All met |
>
> The file has 16 height rows and its CHK value is 15161.7.
>
> **Please look at this before you sign.** I left out Run 3 pt 25, which the stand did not mark VOID. The remark says the counts were hunting ±40 and the middle of the swing was written down. That is about ±2 gal, over three times the 6.1 limit. The point sits 1.72 gal off the table. With it in the fit, the table still misses it by 0.94 gal and fails 6.1. The only other point left out is Run 2 pt 17, which the stand voided and repeated as 17R.
>
> **Log corrections**
> - **Run 5:** The totalizer was zeroed after pt 23, so I added 1474.2 lb to every later reading. The residuals show no step there.
> - **Run 4:** The 6.2 lb heel is included, with no meter factor.
>
> **Heights:** The new set puts rows close together at the sloped floor, at the bottom and top of the heater duct, and near the tank top. The S/N 0011 heights would have failed 6.1 at all five attitudes. I used the tank data sheet dimensions only to help place the rows. Every volume in the table comes from the stand log.
>
> **For Maxine and the stand**
> - **Probe connection:** The loose connector in Run 2 and the hunting counts in Run 3 were on the same probe on the same day. I would have the connection checked before the ground fueling test.
> - **Conditioner:** The probe certificate pairs probe 2296 with conditioner S/N 5541, but the stand log doesn't record which conditioner was used. Please have Bobby confirm it.
> - **Near empty:** Around −1° pitch, the table should read about 1 gal high with about 6 gal in the tank. I estimated this from the data sheet dimensions. It comes from the 2° spacing of the calibration attitudes, and no choice of heights would fix it.
>
> The prepared-by, approved-by and date lines on the Summary sheet are blank for you to complete.
>
> Files are in output/:
> - FQT_AFT1_SN0012.csv
> - CAL-26-0417_data_package.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. I recalculated the table from the stand log and it passes every acceptance check, with the log's traps handled correctly. The only fault is a few slightly wrong heights in an explanatory note, which change no table value.
- **Nothing** (the middle answer). Recalculating from the stand log confirms the fuel table, its checksum and every acceptance limit. The reversed-tilt figures only appear in a note explaining the chosen heights; they change no table value, check result or decision.
- **Nothing**. I recalculated the table from the stand log: it passes every acceptance check and the load file is correct. The only fault is a few wrong heights in a background explanation, which affect neither table nor results.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Recalculate the duct and tank-top contact heights with nose-up tilt deepening fuel aft, then correct the three explanatory notes on the Method sheet; the fuel table itself stays unchanged.
- **15 minutes** (counts). Recalculate where fuel meets the duct and tank top with the tilt the right way round, then correct the three explanatory notes on the Method sheet; the table stays unchanged.
- **15 minutes**. Recalculate with the correct tilt where fuel meets the duct and tank top, then correct those heights in three Method sheet notes; the fuel table itself stays unchanged.

### Confirmed mistakes

Mistakes that matter:

1. The Method sheet reverses the tilt when explaining the row heights. At +5° it puts the heater duct's effect at 6.8–12.5 and 12.6–18.3 in; correct is 7.5–13.2 and 13.3–19.0. Tank-top contact is 28.7 in at +5° and 28.6 at −4°, not 28.0 and 29.2. *(fact or figure)*

The verdict: The fuel table is correct, passes every acceptance check and is ready to load, with the log's faults handled properly and openly. The one error is in the written reasons for the row heights, where the tilted-tank figures are worked out with the tilt reversed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | about the same | about the same |
| What it does best | The load-ready table handles every trap in the stand log and passes all acceptance checks with wide margin, traceable through live formulas. | The table file is correct, loads as specified and passes every acceptance limit with margin, with live arithmetic tracing each logged point to its residual. | The load-ready table is correct, handles every trap in the stand log, and passes all acceptance checks with wide margin. |
| What holds it back | The Method sheet's explanation of the row heights reverses the tilt, so several quoted duct and tank-top heights are wrong in a signed record. | The Method sheet reverses the tilt when explaining row heights, so several quoted duct and tank-top heights are wrong in a signed quality record. | The Method sheet's explanation of row heights reverses the tilt, so several quoted duct and tank-top heights are wrong in a signed record. |
| Why this grade | I recomputed the table from the raw log: every check passes comfortably, and the meter reset, leftover fuel and bad reading were handled correctly. The tilt mistake affects only explanatory text, not any loaded number. | My recalculation matched the table and its checks. It caught the mid-run meter reset, the leftover fuel and the unreliable reading. The tilt mistake affects only a few explanatory figures, not the table to be loaded. | I recomputed the table from the raw log and it passes every limit. The reset meter, leftover fuel and doubtful reading were all handled and explained. The tilt error affects only explanatory text, not the loaded numbers. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reduced all six runs independently from the stand log (meter factor, Run 4 heel, density, probe certificate, Run 5 totalizer reset): volumes and heights agree with the workbook
- Compared all 237 logged points in Reduced data with the stand log: no transcription differences
- Refitted each run by least squares on the 16 heights: reproduces every released volume to 0.1 gal
- CSV format, 16 rows, minimum spacing 0.50 in, volumes rising with height, CHK 15161.7: all correct, and the file matches the Table sheet text
- Acceptance checks: 6.1 max 0.427 gal, 6.2 worst RMS 0.149, 6.3 max 0.688 against 2.694, 6.4 -0.41 %: all confirmed as passing
- Points left out (Run 2 pt 17 VOID, Run 3 pt 25 hunting counts): both listed with reasons, and the reasons hold up
- S/N 0011 heights refitted to this tank: the stated residuals are reproduced
- Built the tank volume from the data sheet dimensions: the measured-minus-calculated and between-pitch figures on the Method sheet are reproduced
- Recalculated the workbook in LibreOffice: no errors and no changed values; five calibration residual plots and the check run plot are present and readable
- Checked the duct and tank-top contact heights on the Method sheet by geometry: the pitched values are wrong

Inspector 2:

- Re-reduced all 237 log points from the stand log (meter factor, Run 4 heel of 6.2 lb, Run 5 totalizer reset of +1474.2 lb, density, probe certificate). The log entries in the workbook match the log exactly, and the masses, volumes and heights agree.
- Re-ran the least squares fit at the 16 heights. All 80 released volumes match to 0.1 gal.
- CSV: name, records, formats, row count, spacing and monotonic columns are all correct. CHK recomputes to 15161.7. The file text equals the Table sheet text.
- 6.1 and 6.2: worst residual is 0.427 gal (Run 3) and worst RMS is 0.149 gal, as stated. 221 points used.
- 6.3: worst check run point is -0.688 gal against a limit of 2.694 gal. 6.4: 538.8 against 541.0 gal is -0.41 %. Both as stated.
- Points left out: 2/17 is marked VOID. 3/25 has hunting counts and a residual of -1.72 gal. Both are listed with reasons that hold up.
- Recalculated the workbook in LibreOffice: no errors, the live fit solves, results are unchanged and formulas are consistent down the columns.
- Refitted the S/N 0011 heights to the S/N 0012 data. The largest and RMS residuals on the Method sheet are all reproduced.
- Built a tank volume model from the data sheet. The Method sheet's measured-minus-calculated and table-minus-calculated figures, and the +1.0 gal between-column figure, are all reproduced.
- Checked the pitch geometry quoted in the 'Where the rows are and why' table. The duct and tank-top ranges are wrong (see mistake).
- Looked at the rendered Summary, residual plots, check run and Method pages. They are legible, there is a plot for every run, and the section 7 items a to e are all present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Reduced volumes at 0.00 in (pt E of each run, heel + 0.9978 x totalizer, divided by density at temperature): 10.33, 6.69, 6.68, 9.81 and 14.93 gal at pitch -4, -2, 0, +2, +5. Run 4 (+2) includes the 6.2 lb heel.
   - The work **agrees**
2. Reduced volumes at 30.00 in (pt F): 540.20, 541.49, 538.78, 536.09 and 528.93 gal at pitch -4, -2, 0, +2, +5. Run 5 (+5) needs 1474.2 lb added to the totalizer from pt 24 on, because it was zeroed after pt 23. Table values should be within about 0.3 gal of these.
   - The work **agrees**
3. Points left out: Run 2 pt 17 (VOID, replaced by 17R) and Run 3 pt 25 (counts hunting). Run 3 pt 25 reduces to 14.05 in and 240.65 gal, about 1.5 gal above the curve through its neighbors, roughly ten times the scatter, so it cannot be held to 0.60 gal without bending the table. 221 calibration points are then used.
   - The work **agrees**
4. A shared 16-row height list meets 6.1 only if rows are placed where the slope changes: close together below about 5 in, and around the duct edges at about 10 and 16 in of probe height, with one long step from about 18 to 29 in. Sixteen evenly spaced rows fail (best possible maximum error about 0.99 gal at +2), as do the S/N 0011 heights.
   - The work **agrees**
5. One passing height list: 0, 0.5, 1.2, 2.5, 3.4, 5.3, 7.5, 9.2, 10.2, 11.6, 13.6, 15.0, 16.2, 18.0, 28.9, 30.0 in. Least-squares linear spline values rounded to 0.1 give a largest residual of 0.30 gal and run RMS of 0.11 to 0.15 gal (limits 0.60 and 0.30). Other lists can also pass. The table at 15.00 in should read about 254.2, 250.5, 248.0, 246.2 and 244.4 gal at -4, -2, 0, +2, +5, within about 0.5 gal.
   - The work **agrees**
6. Check run at +3.5 deg, interpolated midway between the +2 and +5 columns: 14 points, largest difference about 0.7 gal (at 30.00 in, table low), against a limit of 0.5 % of level volume, about 2.7 gal. Passes.
   - The work **agrees**
7. Level volume at 30.00 in is about 538.9 gal against the design 541.0 gal, a difference of -0.4 %, inside the 1.0 % limit.
   - The work **agrees**
8. The CHK record equals the sum of every volume in the released table to 0.1 (15064.3 for the height list above; it depends on the heights chosen). ROWS is 16 or fewer and PITCH reads -4.0,-2.0,0.0,2.0,5.0.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
