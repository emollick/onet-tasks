# Compile historical drilling and geophysics for Stenner

[All jobs](../../../README.md) › [Science](../../README.md) › [Geological Technicians, Except Hydrologic Technicians](../README.md) › everyday assignment for O\*NET task 22269

> **O\*NET task:** Read and study reports in order to compile information and data for geological and geophysical prospecting.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read three old exploration reports and compile their drill holes, assays and geophysical anomalies into one database workbook, flagging which anomalies have never been tested by drilling. |
|:---|:---|
| Employer (invented) | Cosumnes Geophysical Services, Sacramento, CA |
| To hand over | Excel workbook (completed data template) |
| Time a person needs from scratch | **14 hours** (three estimates: 13, 14, 15) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** Jessica Weber, jweber@cosumnesgeophysical.com  
> **Cc:** Jeremy Sanders, jsanders@cosumnesgeophysical.com  
> **From:** Nicole Hughes, Exploration Manager, Blue Oak Exploration Company  
> **Date:** Wednesday, August 12, 2026  
> **Subject:** Stenner project: historical data for the fall IP/EM survey
>
> Jessica,
>
> Jeremy said you would be doing the data compilation for our Stenner project in Calaveras County before he lays out the fall IP and EM lines. Three old reports cover the property: 1957, 1974 and 1983. I have scanned all three. None of the data has ever been put in digital form.
>
> Please read the reports and fill in our template, one Excel workbook, with all 15 drill holes and all the IP anomalies and EM conductors. I need every tab completed: collars, surveys, lithology, assays, intercepts and anomalies. Everything should be in metres, UTM NAD83 and true azimuth. Our conventions are on the ReadMe tab. Keep hole names and sample numbers as the reports print them.
>
> The reports use two local grids. Scott Ivanova was on site in June and picked up four grid points and five drill casings with GPS. His sheet is attached, and it has what you need to convert the rest.
>
> The Anomalies tab matters most to Jeremy and me. For each anomaly, I want to know whether a drill hole has actually tested it, which hole, and what the hole cut. The reports were written years apart, so please check all the holes against all the anomalies and don't rely on what each author says about his or her own drilling. We will put survey lines over whatever is still open.
>
> Please send the finished workbook to me and Jeremy by Friday, August 21. Name it STN_Historical_Data.xlsx.
>
> Attached:
> - 1957_Stenner_Mine_Diamond_Drilling.pdf
> - 1974_Western_Slope_IP_and_Drilling.pdf
> - 1983_Norcal_HLEM_and_Drilling.pdf
> - STN_2026_GPS_Control.xlsx
> - STN_Historical_Data_Template.xlsx
>
> Thanks,  
> Nicole
>
> Nicole Hughes  
> Exploration Manager  
> Blue Oak Exploration Company

Files that came with it ([all of them as text](inputs-as-text.md)):

- [1957\_Stenner\_Mine\_Diamond\_Drilling.pdf](inputs/1957_Stenner_Mine_Diamond_Drilling.pdf) · PDF, 268 KB
- [1974\_Western\_Slope\_IP\_and\_Drilling.pdf](inputs/1974_Western_Slope_IP_and_Drilling.pdf) · PDF, 231 KB
- [1983\_Norcal\_HLEM\_and\_Drilling.pdf](inputs/1983_Norcal_HLEM_and_Drilling.pdf) · PDF, 324 KB
- [STN\_2026\_GPS\_Control.xlsx](inputs/STN_2026_GPS_Control.xlsx) · Excel workbook, 6 KB
- [STN\_Historical\_Data\_Template.xlsx](inputs/STN_Historical_Data_Template.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [STN\_Historical\_Data.xlsx](output/STN_Historical_Data.xlsx) · Excel workbook, 33 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Nicole, Jeremy,
>
> I've filled in every tab of the Stenner workbook. It has all 15 holes, 72 samples, and the 11 anomalies: 5 IP and 6 EM.
>
> **Two targets are still open for survey lines**
>
> | Target | Status | Why it is open | UTM, south end to north end |
> |---|---|---|---|
> | C-5, same source as IP anomaly D | UNTESTED | SR83-06 was planned here but never drilled. No other hole passes under it. | 686854.6 E, 4230253.5 N to 686750.7 E, 4230424.3 N |
> | C-6 | MISSED | SR83-05 passed under the axis at 49 m; the conductor top is at 80 m. | 686179.8 E, 4231247.3 N to 686127.8 E, 4231332.7 N |
>
> - **C-5 and D:** run lines farther south. Both stop at the last line of their surveys. The 1983 report says C-5 dies out within the grid, but no line south of it shows that.
> - **C-6:** run lines farther north, where it is open. The 1983 crew saw it only with a 200 m cable.
>
> **The other eight anomalies are TESTED**
> - **A and C-1:** Stenner lode. The best hole is SR83-01, with 4.80 m at 2.42% Cu and 4.45% Zn.
> - **B and C-2:** the 1974 report leaves B untested, but SR83-03 and SR83-04 both pass under it. SR83-03 cut 6.00 m at 0.67% Cu and 5.35% Zn. There is no hole on the northern 90 to 100 m of the axis.
> - **C and C-3:** graphitic slate in S-74-1, with no significant values.
> - **E:** disseminated pyrite in S-74-2, with 4.57 m at 0.55% Cu. This hole does not test C-6, which starts at the north end of E.
> - **C-4:** pyrrhotite-pyrite stringers in SR83-02, with nothing above cutoff.
>
> **Please also note**
> - **S-74-4 is moved 100 ft south.** The 1983 report corrects the 1974 northing from 10,600 to 10,500 N, and Scott's GPS agrees. The hole is about 31 m past the north end of A, so it doesn't count as a test. It still cut 3.66 m at 1.00% Cu and 1.60% Zn, so the sulfides continue north of both A and C-1.
> - **DDH-2 is entered as GRID** because its casing was not found. It plots 0.5 m from the DDH-1 GPS point, although both holes were drilled from one set-up.
> - **Azimuths are true, as you asked.** Subtract 1.3° if you plot them against UTM north.
> - **Depths under the axes** assume level ground between the collar and the axis. Each TESTED or MISSED call clears the reported top by more than 20 m.
> - **Sample and intercept lengths** are To minus From after rounding, so some differ by 0.01 m from a direct conversion of the footage.
>
> The grid fit matches the four control points within 0.2 m and the five casings within 0.7 m.
>
> I added two tabs after yours: Drill_Check shows every hole against every anomaly, and Grid_Fit has the conversion. You can delete either without affecting the rest. I also widened some columns.
>
> The file is output/STN_Historical_Data.xlsx.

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

- **Nothing**. All 15 holes and 11 anomalies are in. Positions, grades and intercepts matched my recalculation, the misplaced 1974 hole is corrected, and the open targets (D with C-5, and C-6) are clearly flagged for laying out survey lines.
- **Nothing** (counts). All 15 holes and 11 anomalies are in. The assays, averages and hole positions I recalculated match the old reports, the known location error is corrected, and the open targets are clearly and correctly identified.
- **Nothing**. Every tab is complete. Positions, grades and drill-hole checks agreed with the old reports when recalculated. It catches the misplaced 1974 hole and clearly shows which targets remain open, so survey lines can be planned from it.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The workbook is complete and reliable: holes, logs, assays, positions and ore intervals all match the old reports. It correctly shows which targets were drilled and which remain open (D with C-5, and C-6). Checking found no errors.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | about the same | about the same |
| What it does best | It checks every hole against every anomaly with traced depths, correctly leaving D, C-5 and C-6 as the open targets. | It checks every hole against every anomaly with measured depths and offsets, correcting the misplaced 1974 hole and showing which targets are still open. | It checks every hole against every anomaly with computed depths, correctly leaving D, C-5 and C-6 as the open targets. |
| What holds it back | The Anomalies tab is dense, with long text cells, and the open targets are not pulled into a short summary. | The Anomalies tab packs long results and comments into small, crowded cells, and no short summary of the open targets is given. | The Anomalies tab is dense, with long result and comment cells, and no short summary of the open targets up front. |
| Why this grade | Every tab is complete and the figures I checked match the old reports. It catches the misplaced 1974 hole, converts units and directions correctly, and shows which targets remain undrilled, with checks most professionals would not include. | Every tab is complete, the conversions match the old reports, and the drilled-or-not verdicts are right and backed by a full cross-check. Most experienced people would slip on at least one of the traps here. | All tabs are complete and no error that matters was found. It catches the misplaced 1974 hole, converts magnetic bearings, and shows which targets were truly drilled, with a checking table most professionals would not supply. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 15 holes and 11 anomalies are in, the figures I checked match the old reports, the 1974 position error is corrected, and the targets still open for survey lines are clearly and correctly identified.
- **Nothing** (counts). Every tab is filled. The positions and averaged grades I recalculated agree, the misplaced 1974 hole is corrected, and each target is checked against every hole. The two open targets are clearly identified for planning survey lines.
- **Nothing**. Every tab is filled in and agrees with the old reports. The misplaced 1974 hole is corrected, and every hole was checked against every target. The two places still open for survey lines are clearly named.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The workbook carries all three old reports into the template accurately, corrects a misplaced 1974 hole, and checks every hole against every anomaly. It correctly shows which targets remain open for the survey; no errors were found.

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
| What it does best | It checks every hole against every anomaly geometrically, correctly showing only C-5/D and C-6 remain open, with depths and coordinates. | Checks every hole against every anomaly by calculated depth and gives defensible tested, missed and untested calls, including those the old reports got wrong. | It checks every hole against every anomaly by geometry and correctly shows which targets remain open, with coordinates for the survey lines. |
| What holds it back | Intercepts, hole-to-anomaly depths and grid conversions are typed values rather than live formulas, and the Anomalies cells are dense to read. | The Anomalies tab packs long results and comments into single cells, so key points take some digging. | The Anomalies tab and the message are dense, with long comment cells that take effort to read. |
| Why this grade | All holes, samples and anomalies are entered correctly under the client's rules. It catches the misplaced 1974 hole and later holes testing older targets, and tells the client exactly where survey lines are still needed. | All tabs are complete, and the samples, conversions and corrected hole position I checked match the reports. It correctly names the two targets still open and shows the reasoning. Most professionals would slip somewhere in this much transcription and geometry. | Every tab is complete and the figures I compared match the old reports. It catches the misplaced 1974 hole and the magnetic bearings, corrects outdated claims about untested targets, and tells the manager where to survey next. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted the mine grid to UTM from GP-1 to GP-4: same coefficients as Grid\_Fit, rotation 31.31 deg, convergence 1.32 deg. Correct.
- Recomputed all 15 collars (coordinates, elevations, lengths, dates, GPS or GRID): all match. S-74-4 correctly uses 10,500 N and the GPS casing.
- Checked Surveys against the three reports: depths, dips, S 60 W = 240 and magnetic + 16 E all correct.
- Compared all 104 lithology intervals with the report logs: depths and the opening text of each description match, no gaps, and every hole ends at its stated length. The codes fit the ReadMe definitions.
- Rebuilt all 72 assays from the report tables, including oz to g/t, Tr/Nil, half detection limits and Table 5 over-limits: no differences.
- Recomposited the intercepts with the 0.5% Cu / 1.0% Zn cutoff and the 2 m waste rule: same intervals and grades. The only difference is DDH-2 Ag, 29.75 from rounded metres and 29.79 from feet, entered as 29.8, which is acceptable. NSV lines are correct.
- Recomputed the axis end points, strike lengths, depths and geophysical values for all 11 anomalies: all match to rounding.
- Desurveyed every hole against every axis: depths under axes and all TESTED, MISSED and UNTESTED calls reproduce, including DDH-5 (under A, off C-1), S-74-4 off the north end, and SR83-05 at 49 m above the 80 m top.
- Compared the headers, ReadMe, Lith\_Codes and dropdowns with the template: all preserved, and every requested tab is filled in.
- Checked the claims in message.md (open targets, coordinates, GPS residuals, clearances, S-74-4 and DDH-2 notes) against the files: all supported.
- Viewed the report figures and a sample of the workbook page images: figures agree with the tables, and nothing on the pages viewed was cut off or overlapping.

Inspector 2:

- Grid fit: refitted the mine grid to the four GPS points by least squares and got the same coefficients. All 10 GRID collars match to 0.1 m, and the 5 GPS collars match the control sheet.
- Elevations, lengths, dates and hole details: checked against the report tables. The S-74-4 correction to 10,500 N is applied and noted.
- Surveys: all 34 rows match the reports. The 16° E declination is applied to the 1983 magnetic azimuths, and acid tests carry the collar azimuth down.
- Lithology: all 104 intervals match the logs on depth and description. They are continuous from 0 to end of hole, and the codes fit the code list.
- Assays: all 72 samples recalculated from the report text. Footage, oz/ton to g/t, ppm and ppb conversions, over-limit values, half limits, and Tr, Nil and blank entries all agree.
- Intercepts: cutoff, 2 m waste rule and length weighting recalculated. All 11 composites and 5 NSV lines agree. The 0.01 m rounding differences in length are disclosed and harmless.
- Anomalies: axis end coordinates, strike lengths, depths to top and geophysical values recalculated for all 11. They agree to 0.1 m.
- Drill status: traced all 15 holes through their surveys against all 11 axes. Crossing depths and the TESTED, MISSED and UNTESTED calls agree, including B tested by the 1983 holes, S-74-4 off the end of A, and C-6 missed at 49 m.
- Message: counts, coordinates, the 1.3° convergence, fit residuals, the clearance of more than 20 m, and the open-target statements all agree with the files.
- Template: headers, tab order, ReadMe and code list are unchanged. The sheets I viewed and the text of the Anomalies tab are complete.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Row counts: 15 collars totalling 1,484.5 m (1,553 ft + 1,152 ft + 660 m); 34 survey rows (15 collar, 8 acid tests, 11 Tropari); 104 lithology intervals; 72 assays; 11 anomalies (5 IP, 6 EM). DDH-3 and its redrill DDH-3A are separate holes; SR83-06 was never drilled.
   - The work **agrees**
2. Mine grid north is N30W true, about 328.7 degrees in UTM after fitting the four GPS grid points (convergence 1.3 degrees); scale 0.3048 m/ft. Example converted collars, +/-1 m: DDH-5 686585.8E 4230656.5N, S-74-2 686277.4E 4231175.2N, SR83-05 686196.5E 4231316.0N. Elevation = (ft - 1000) x 0.3048 + 226.3, e.g. S-74-2 240.9 m. Five holes take GPS positions: DDH-1, S-74-1, S-74-4, SR83-01, SR83-03.
   - The work **agrees**
3. S-74-4 collar is at mine grid 10,500N, not 10,600N as the 1974 report says: corrected on p.2 of the 1983 report and confirmed by the 2026 GPS casing, 686449.3E 4230887.8N.
   - The work **agrees**
4. True collar azimuth is 240 for all 1957 and 1974 holes (S60W) and for 1983 holes at 224 magnetic + 16 east; SR83-04 is 236 (220 + 16). Tropari azimuths also get +16.
   - The work **agrees**
5. Intercepts (0.5% Cu or 1.0% Zn, up to 2 m waste): DDH-1 50.29-56.24 m (5.94 m) 1.88% Cu, 3.26% Zn, 25.2 g/t Ag, 0.81 g/t Au; DDH-2 65.53-70.41 m (4.88 m) 2.07% Cu, 3.47% Zn, 29.8 g/t Ag, 0.92 g/t Au; DDH-3A 57.00-60.35 m (3.35 m) 1.34% Cu, 2.25% Zn, 17.7 g/t Ag, 0.56 g/t Au; DDH-4 26.82-27.74 m (0.91 m) 0.68% Cu, 0.40% Zn, 5.1 g/t Ag, 0.00 g/t Au; DDH-4 47.24-50.60 m (3.35 m) 1.76% Cu, 2.73% Zn, 24.5 g/t Ag, 0.72 g/t Au; DDH-5 60.66-61.87 m (1.22 m) 0.56% Cu, 1.15% Zn, 6.2 g/t Ag, 0.34 g/t Au; S-74-2 65.53-70.10 m (4.57 m) 0.55% Cu, 0.27% Zn, 4.7 g/t Ag, Au not assayed; S-74-4 63.70-67.36 m (3.66 m) 1.00% Cu, 1.60% Zn, 12.5 g/t Ag, Au not assayed; SR83-01 119.00-123.80 m (4.80 m) 2.42% Cu, 4.45% Zn, 29.6 g/t Ag, 0.71 g/t Au; SR83-03 80.50-86.50 m (6.00 m) 0.67% Cu, 5.35% Zn, 23.3 g/t Ag, 0.40 g/t Au; SR83-04 81.50-83.70 m (2.20 m) 0.42% Cu, 3.93% Zn, 15.1 g/t Ag, 0.20 g/t Au. NSV: DDH-3 and S-74-3 (not sampled), S-74-1, SR83-02, SR83-05.
   - The work **agrees**
6. Tested anomalies: IP-A by DDH-1, 2, 3A, 4, 5 and SR83-01; C-1 by the same holes except DDH-5, which is about 16 m beyond its south end; IP-B and C-2 by SR83-03 and SR83-04 (S-74-3 stopped short at 43.28 m); IP-C and C-3 by S-74-1 (graphitic slate); IP-E by S-74-2 (pyritic sericite schist, 4.57 m at 0.55% Cu); C-4 by SR83-02 (pyrrhotite-pyrite stringers, Cu below 0.5%).
   - The work **agrees**
7. Still open: IP-D and C-5 (the same target, no hole drilled) are UNTESTED; C-6 is MISSED because SR83-05 passed under the axis at about 49-50 m vertical depth, above the 80 m top of the conductor, and S-74-2 is off its south end.
   - The work **agrees**
8. Axis ends in UTM (south, north), +/-1 m: IP-D 686860.6E 4230245.9N to 686733.9E 4230454.2N; C-5 686854.6E 4230253.5N to 686750.7E 4230424.3N; C-6 686179.8E 4231247.3N to 686127.8E 4231332.7N.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
