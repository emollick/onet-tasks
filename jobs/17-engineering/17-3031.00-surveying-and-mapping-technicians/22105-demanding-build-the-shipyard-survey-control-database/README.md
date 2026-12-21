# Build the shipyard survey control database

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Surveying and Mapping Technicians](../README.md) › demanding assignment for O\*NET task 22105

> **O\*NET task:** Design or develop information databases that include geographic or topographic data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design and load a map database of every survey mark in a shipyard, then produce the new control sheet and answer seven questions from it. |
|:---|:---|
| Employer (invented) | Garrows Bend Marine & Shipbuilding, Mobile, AL |
| To hand over | GeoPackage database, Excel control sheet and answers, and Word design note |
| Time a person needs from scratch | **64 hours** (three estimates: 60, 64, 70) |
| Left for a person after the AI | **35 minutes**, so 99.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 35 minutes, 35 minutes, 40 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Judith Olson <judith.olson@garrowsbendmarine.com>  
> **To:** Leilani Le <leilani.le@garrowsbendmarine.com>  
> **Cc:** Crystal Mendez <crystal.mendez@garrowsbendmarine.com>  
> **Date:** Monday, June 15, 2026, 8:07 AM  
> **Subject:** Yard control database
>
> Good morning Leilani,
>
> I hope you got out on the water this weekend. I have a job for you that I have wanted done for about ten years, and I am so glad you are the one doing it.
>
> Our survey control lives in a card index, a PDF, a few spreadsheets and Earl's head. I would like you to design one database for it and load everything we have: every mark in the yard, every position and elevation anyone has measured on it, the facility outlines, and the facility elevation register. Control Sheet 3 comes out of it on July 1. The field crews, Susan's dock crews, Mei's project engineers and our attorney Virginia will all work from that sheet.
>
> Crystal and I wrote down what the database has to do. That is in the requirements document, along with seven questions people will bring to it. The table design is yours. All our source records are in the folder, and they are all we have.
>
> Please send me three things:
>
> 1. **garrows_control.gpkg**, the GeoPackage, fully loaded.
> 2. **control_sheet_3.xlsx**, with Sheet 3 ready to print (one line per mark, with position, elevation, and what a crew needs to know before using it), the marks left off and why, and the answers to the seven questions, each on its own tab.
> 3. **design_note.docx**, six pages or fewer. Describe the tables and how they connect, how you brought each survey onto the same footing, and the decisions you made along the way. I will be defending this to Susan, Mei and Virginia, so give me the reasons and the numbers behind them, and tell me how sure you are.
>
> Where the records leave you a choice, make it and tell me what you chose. Crystal will load the file the week of the 22nd, and I will sign the sheet after that.
>
> Thank you, Leilani. Earl says he owes you lunch if he never has to open the card box again, and I plan to hold him to it.
>
> Warmly,  
> Judith
>
> Judith Olson  
> Manager, Survey and Mapping  
> Garrows Bend Marine & Shipbuilding, Mobile, Alabama

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2009\_yard\_control\_report\_FE-09-0417.pdf](inputs/2009_yard_control_report_FE-09-0417.pdf) · PDF, 11 KB
- [2012-04-02\_memo\_C-12\_D-11\_reset.docx](inputs/2012-04-02_memo_C-12_D-11_reset.docx) · Word document, 36 KB
- [TCS\_23-061\_control\_points.csv](inputs/TCS_23-061_control_points.csv) · CSV table, 3 KB
- [TCS\_transmittal\_2023-04-11.eml](inputs/TCS_transmittal_2023-04-11.eml) · email, 1 KB
- [control\_database\_requirements\_v1.2.docx](inputs/control_database_requirements_v1.2.docx) · Word document, 37 KB
- [facility\_elevation\_register.xlsx](inputs/facility_elevation_register.xlsx) · Excel workbook, 8 KB
- [facility\_outlines\_yardgrid\_rev14.dxf](inputs/facility_outlines_yardgrid_rev14.dxf) · CAD drawing (DXF), 65 KB
- [level\_run\_2019-11.xlsx](inputs/level_run_2019-11.xlsx) · Excel workbook, 8 KB
- [level\_run\_2024-05.csv](inputs/level_run_2024-05.csv) · CSV table, 2 KB
- [mark\_recovery\_2026.xlsx](inputs/mark_recovery_2026.xlsx) · Excel workbook, 9 KB
- [tidal\_datums\_yard\_gauge\_2010.pdf](inputs/tidal_datums_yard_gauge_2010.pdf) · PDF, 3 KB
- [yard\_control\_index\_1987.xlsx](inputs/yard_control_index_1987.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [control\_sheet\_3.xlsx](output/control_sheet_3.xlsx) · Excel workbook, 42 KB
- [design\_note.docx](output/design_note.docx) · Word document, 446 KB
- [garrows\_control.gpkg](output/garrows_control.gpkg) · map data, 704 KB

design\_note.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="design_note.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="design_note.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Judith,
>
> The database is loaded, and Sheet 3 is ready for your signature. The workbook also has the marks left off and the seven answers, and the design note runs four pages. I had no copy of QGIS or ArcGIS Pro here, so Crystal should open the map layers in both before anyone relies on the file.
>
> **Sheet 3:** We have 98 separate marks on record, and 78 go on the sheet: 71 with a position and 65 with an elevation. The other 20 are left off: 6 destroyed, 11 not found, 2 loose and 1 on a bulkhead that has moved.
>
> **What I corrected in the old records**
> - **May 2024 levels:** the whole run is 0.183 ft too high, because it was held to D-4 and D-4 had sunk. I lowered it to match the deep rods.
> - **Tallow Creek's 2023 points:** they are in international feet. Read as US survey feet, they land 3.6 ft off.
> - **F-3:** the mark there now is not the original. The new cap is about 3 ft away and 0.42 ft higher than the Sheet 2 value.
>
> **What people will ask you about**
> - **Susan:** her gate crew can level from K-8, K-7, C-14, R-3, F-10 and K-5. The Dry Dock 3 sill is -27.58 ft NAVD 88, not the -27.45 in the register.
> - **Virginia:** Sheet 2 Rev A had D-4 at 7.21 on September 14, 2021, under Wayne Meyer's name. It was really about 7.06, so the Berth 2 rails were about 0.15 ft lower than recorded. Our November 2019 run had already measured D-4 at 7.08, but no sheet was issued from it.
> - **Mei:** Bulkhead B has moved up to 0.58 ft toward the river since 1987, about three times faster since 2009. Fourteen register entries were out by more than 0.05 ft.
>
> **Questions for you before you sign**
> 1. Will you ask Christine Ray to confirm international feet in writing? The Bulkhead B topo and DXF may have the same problem, and Mei should know before anything is built from them.
> 2. Are you comfortable keeping R-6 on the sheet? It is under steel plate and was not seen this year. I kept it, with a warning, because it is the only deep rod at the north end.
> 3. Will you sign by July 1? The issue date puts Sheet 3 in force, not your signature. If signing slips, have Crystal change that date first.
>
> My least certain number is mean lower low water. It rests on three months of tide gauge record, so allow 0.1 to 0.2 ft on it.
>
> Files are in output/:
> - garrows_control.gpkg
> - control_sheet_3.xlsx
> - design_note.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The database, control sheet and seven answers are complete, and the serious errors in the old records were caught and corrected. The remaining faults are small wording or safeguard gaps, and the sheet's warnings already keep crews safe.
- **Nothing** (the middle answer). The database is fully loaded and sound, all seven questions are answered, and errors in the old records were caught and corrected. The remaining slips are small, and the sheet's own warnings keep crews from being misled.
- **Nothing**. The database, control sheet, seven answers and design note are complete and agree with each other. The old survey errors were caught and explained. The remaining slips are small wording points, and crews are already warned about the risky marks.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **35 minutes**. Extend the database's locking rules to block reassigning a measurement to another mark and replacing existing records, test both on a copy, and match the design note's wording.
- **35 minutes** (counts). Extend the database's blocking rules so original measurements cannot be moved to another mark or replaced, test both on a copy, and check the design note's wording matches.
- **40 minutes**. Extend the database's locks so measurements cannot be moved to another mark or overwritten by a replace command, test both on a copy, and match the design note's wording.

### Confirmed mistakes

Mistakes that matter:

1. The design note says the file refuses changes to original measurements. It blocks ordinary edits to the value, but a measurement can be reassigned to a different mark, or overwritten with a replace command, without any error. *(does not work)*

Slips that would do no harm:

1. Sheet 3 lists four Bulkhead B positions (D-5 to D-8) as good to 0.05 ft. That was true in March 2023; they have since moved about 0.05 to 0.09 ft more. The row notes do warn crews not to set out from them. *(fact or figure)*
2. The Sheet 3 footnote says only C-7A, C-11 and F-14 show settling rates from 1987 to 2009. C-2 and F-2 do too, because neither has been leveled since 2009. *(fact or figure)*
3. For the replaced marks C-12 and D-11, the sheet warns only against the old card and Sheet 1 values. Sheet 2 as first issued also describes the old marks, and the printed changes are from Sheet 2 Revision A. *(missing)*

The verdict: Strong, dependable work: it finds and corrects the serious errors in the old survey records, and all seven questions are answered correctly. The main fault is an overstated claim that original measurements cannot be changed; a few Sheet 3 labels also need small fixes.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It catches the hidden errors in the old records (sunken benchmark, wrong foot, swapped F-3 mark) and proves each correction with numbers. | It caught the buried errors in the old records, proved each correction with numbers, and turned them into clear instructions for field crews. | It catches the hidden faults in the old records, including wrong feet, a bad level run and a replaced mark, and proves each with numbers. |
| What holds it back | The note says original measurements cannot be changed, but the file still lets one be reassigned to another mark or overwritten by a replace command. | The note says original measurements cannot be changed, but one can be moved to another mark or overwritten by a replace command. | The note says original measurements cannot be changed, but the file lets one be reassigned to another mark or overwritten by a replace command. |
| Why this grade | All three deliverables are complete and usable. It finds traps many professionals would miss, answers all seven questions directly and gives crews clear warnings. The one real fault is an overstated protection claim, which is easily fixed. | All three files are complete and usable. It found the sunken reference mark, the wrong foot unit and the swapped mark, which many professionals would miss. The overstated protection claim is a small fix before loading. | All three files are complete and usable, the seven questions get direct answers, and errors most surveyors would miss are found and corrected. The overstated protection claim needs fixing but leaves the published numbers sound. |

<details>
<summary>1 report that did not hold when checked</summary>

- R-6 is graded A, 'level from it: good to 0.02 ft', although it could not be inspected in 2026. The workbook's own test for a usable mark says it must have been found tight in March 2026. The note and Q1 also say nobody has seen it since 2019, which the records do not show.
  - Dropped: A disclosed judgement: stable 104 ft rod, row says check before use, Judith asked to decide. Records show no sighting after 2019.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the 1987, 2009 and TCS positions, the 1987 and 2009 elevations, and the 2019 and 2024 level runs in the GeoPackage with inputs/: all match the source values as first reported.
- Refitted the yard grid to State Plane on 62 marks: rotation 12.405 degrees, scale 0.999970, rms 0.021 ft, same as submitted. The left-out marks miss by 0.10 to 0.38 ft, as stated.
- Re-matched all 47 TCS points after international to US survey feet: all ties are right, including GB-109 to D-6 and GB-112 to C-7. All 30 stable marks agree within 0.07 ft.
- Checked the yard datum offset (100.06), MLLW offset (0.52) and May 2024 correction (0.183): all confirmed.
- Counted the marks: 98 on record, 78 on the sheet, 71 with position, 65 with elevation, 20 left off. All agree.
- Compared Sheet 3 positions and elevations with the database, and recomputed the Change from Sheet 2 column, the 37 of 64 count and the nearest A tie mark with its distance for each B mark: no errors.
- Q2: spot-checked distances to the Dry Dock 3 outline from the DXF. They are right, and the six usable marks are right.
- Q3: 63 going down, 14 steady and 40 of 55 at 0.005 ft/yr or more all check. Settling after 2009 is about 23 percent slower, as stated.
- Q4 to Q7: checked the sill conversions, Bulkhead B movements and rates, D-4 at 7.059 on September 14, 2021 and the rails at 9.49 and 9.47, and the 14 register errors with corrected values: all right.
- GPS against levels check: 34 marks, mean 0.004 ft, scatter 0.033 ft, and 0.139 ft without the 2024 correction. Agrees with the note.
- GeoPackage: integrity and foreign key checks are clean, EPSG 9749 is right, and all 539 conversions recompute. A second published value and a zero are refused, and the signing and locking steps work.
- Name search: C12, GB125, GB144, D4, R1 and F3 find the right marks.
- INSERT OR REPLACE on elevation\_observation in a scratch copy overwrote a measured value. A plain UPDATE was refused.
- Looked at 11 of the 13 workbook page images and all 4 design note pages: all readable, with no overlaps that hide content. The file was not opened in QGIS or ArcGIS Pro.

Inspector 2:

- Mark count rebuilt from sources (85 cards + R-5/R-6 + 2 resets + second F-3 + 8 TCS marks = 98): agrees. 78 on the sheet, 71 with positions, 65 with elevations, 20 off: agrees
- All 205 position and 334 elevation observations: the 1987, 2009, 2019, 2023 and 2024 values match the input files, and the 2012 and tide values are correct
- Yard grid fit refitted on 62 marks: 12.405 degrees, scale 0.999970, 0.021 ft residual per axis. Agrees
- TCS file in international feet: confirmed, 30 unmoved marks fall within 0.07 ft after conversion. GB-109 = D-6 and GB-112 = C-7 confirmed
- May 2024 run 0.183 ft high: confirmed on R-1, R-2, R-3, R-5 and eight dock marks
- Yard datum -100.06 ft and MLLW 0.52 ft: confirmed
- All 78 Sheet 3 lines compared with the database and recomputed (elevation, rate, A/B/P class, tie mark and distance): no wrong published value found
- Q2 distances recomputed from the DXF outline: same 21 marks within 500 ft, same six usable, distances agree to 0.01 ft
- Q3 counts (63 down, 14 steady, 55 still sound, 40 at 0.005 ft/yr or more): agree
- Q4 sills, Q5 bulkhead movement and Q6 D-4 at 7.059 with rails at 9.49 and 9.47: agree
- Q7 recomputed for all 32 measured entries: same 14 entries and same corrected values
- GPS check on 34 marks (0.004 ft average, 0.14 ft without the 2024 correction): reproduced by interpolating levels to March 2023
- GeoPackage: integrity and foreign key checks clean, SRS 9749 correct, second, zero and null published values refused, past-day queries and name searches work
- Edit protection on measured values: a direct change of the elevation is refused, but a change of mark\_id and an INSERT OR REPLACE are both accepted
- All page images viewed: legible, nothing cut off or overlapping. Design note is 4 pages, within the 6 allowed

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All values below were recomputed from the supplied files alone. Elevations are NAVD 88 feet; positions are Alabama West, US survey feet.
   - The work **agrees**
2. BACKGROUND FOR A NON-SURVEYOR. The shipyard sits partly on soft fill, so most marks sink slowly. Rods driven about 90 to 110 ft to firm ground, and disks on pile-supported dock walls, do not. A level run only measures differences from its starting mark; if the starting mark has sunk, every other mark appears to have risen by the same amount, and loops still close perfectly.
   - The work **agrees**
3. 1. 2024 LEVEL RUN. It held D-4 at 7.21, its 2009 value. Raw 2024 minus 2009: R-1 +0.182, R-2 +0.182, R-3 +0.184, R-5 +0.183; K disks +0.180 to +0.187; short rod R-4 (24 ft, no refusal) -0.019. Correction -0.183. Corrected D-4 = 7.027. Using D-4's 2019 value (7.082) gives only -0.128, which leaves stable rods still 0.055 ft high. Contractor GPS heights in 2023 (R-3 9.59, D-4 7.09, good to 0.1 ft) agree with stable rods.
   - The work **agrees**
4. Reference elevations, corrected 2024 (accept within 0.02, or a stated allowance for settlement to July 2026): C-1 11.01, C-10 8.75, C-12 (2012 reset) 7.75, C-13 10.64, C-14 9.00, C-17 7.92, C-18 9.94, C-19 7.48, C-21 7.89, C-23 7.85, C-24 8.53, C-3 9.89, C-4 9.09, C-5 8.31, C-6 10.92, C-7 8.86, C-8 10.09, C-9 9.23, D-1 6.89, D-10 6.83, D-11 (2012 reset) 7.18, D-12 6.96, D-2 6.76, D-3 6.91, D-4 7.03, D-5 6.98, D-6 6.92, D-7 6.86, D-8 6.92, F-1 10.92, F-10 9.47, F-11 7.68, F-13 7.41, F-3 (2016 cap) 8.93, F-4 9.56, F-5 8.59, F-6 8.85, F-8 8.83, F-9 9.10, K-1 9.41, K-2 9.38, K-4 9.73, K-5 9.70, K-6 9.69, K-7 10.12, K-8 10.08, R-1 10.84, R-2 11.37, R-3 9.62, R-4 7.73, R-5 9.18, TBM-1 12.02, TBM-2 10.90, TBM-3 10.35, TBM-4 9.82, TBM-6 9.73, TBM-7 12.10, TBM-8 9.50.<br>Last leveled 2019 (publish only with a warning, or withhold): C-15 8.45, C-22 10.37, D-13 7.06, F-7 10.26, K-3 9.44.<br>Last leveled 2009 and in place (withhold or flag): C-2, C-7A, C-11, F-2, F-14.
   - The work **agrees**
5. 2. SETTLEMENT. Total drop since first leveled and rate since 2009 (accept within 0.03 ft and 0.0015 ft/yr; 1987 values use the -0.06 shift; totals for 2012 resets start in 2012): F-9 0.70 ft, 0.0160/yr; D-7 0.66 ft, 0.0153/yr; C-12 (2012 reset) 0.18 ft, 0.0152/yr; D-10 0.64 ft, 0.0144/yr; D-11 (2012 reset) 0.17 ft, 0.0141/yr; F-11 0.61 ft, 0.0140/yr; C-17 0.61 ft, 0.0138/yr; R-4 0.60 ft, 0.0138/yr; TBM-4 0.59 ft, 0.0136/yr; D-6 0.59 ft, 0.0135/yr; F-8 0.58 ft, 0.0132/yr; D-8 0.57 ft, 0.0131/yr; C-19 0.54 ft, 0.0126/yr; D-4 0.54 ft, 0.0125/yr; F-13 0.51 ft, 0.0117/yr; D-5 0.50 ft, 0.0115/yr; TBM-6 0.51 ft, 0.0114/yr; C-23 0.50 ft, 0.0113/yr; TBM-8 0.48 ft, 0.0108/yr; C-15 0.42 ft, 0.0104/yr; D-3 0.46 ft, 0.0104/yr; C-5 0.44 ft, 0.0102/yr; C-21 0.41 ft, 0.0094/yr; F-5 0.39 ft, 0.0091/yr; D-12 0.39 ft, 0.0089/yr; C-10 0.38 ft, 0.0086/yr; TBM-3 0.37 ft, 0.0085/yr; TBM-2 0.35 ft, 0.0080/yr; D-2 0.35 ft, 0.0079/yr; C-7 0.32 ft, 0.0074/yr; C-24 0.33 ft, 0.0073/yr; C-4 0.31 ft, 0.0072/yr; D-13 0.28 ft, 0.0069/yr; F-6 0.27 ft, 0.0064/yr; C-9 0.26 ft, 0.0058/yr; D-1 0.26 ft, 0.0057/yr; F-4 0.21 ft, 0.0050/yr; C-3 0.17 ft, 0.0039/yr; C-18 0.12 ft, 0.0030/yr; F-3 (2016 cap) 0.01 ft, 0.0030/yr; F-10 0.13 ft, 0.0029/yr; TBM-1 0.12 ft, 0.0027/yr. All other marks in place are under about 0.0025 ft/yr. Rods R-1, R-2, R-3, R-5, R-6 and all K disks are zero. The fastest is F-9.
   - The work **agrees**
6. 3. YARD DATUM. Yard elevation - 100 = NGVD 29. 2009 NAVD 88 minus that is -0.05 to -0.07 on every deep rod and K disk, mean -0.06. Using all marks gives about -0.25 because the rest is settlement.
   - The work **agrees**
7. 4. MLLW. Tidal sheet: D-4 is 7.73 and D-2 is 7.40 above MLLW in October 2009. Less their 2009 elevations 7.21 and 6.88, both give 0.52. With corrected 2024 elevations the two marks disagree (0.70 and 0.64), which shows that the dates must match. Epoch 1983-2001.<br>Sills: Dock 1 80.21 yard = -19.85. Dock 2 76.47 yard = -23.59. Dock 3 recorded -27.45 from D-10 held at 7.04; D-10 was really about 6.91 in June 2018, so -27.58.
   - The work **agrees**
8. 5. INTERNATIONAL FEET. CSV value x 0.999998 = US survey feet. Differences from 2009 before conversion are about +3.6 E and +0.5 N everywhere, exactly 2 parts per million of the coordinates. After conversion stable marks agree within 0.07 ft. Matching before conversion puts GB-112 0.01 ft from C-7A and GB-109 0.12 ft from T-6, both wrong: the crew described brass disks, and C-7A and T-6 are nails. NAD 83 (NSRS2007) and NAD 83 (2011) differ here by only a few hundredths of a foot; treating them as equal is acceptable if stated.
   - The work **agrees**
9. 6. F-3. 2009: 8.51, brass disk. 2019: 8.944, run twice. A surface mark in a walk does not rise 0.43 ft. The 2026 recovery log describes an aluminum cap in concrete stamped JUN 2016, and the contractor shot "ALUM CAP IN WALK" 3.35 ft from the 2009 position (new position about N 239,872.87, E 1,797,048.19).
   - The work **agrees**
10. 7. COUNTS. 98 marks ever: 78 recorded GOOD in 2026, 11 not found, 3 destroyed (C-16, F-12, TBM-5), 2 disturbed (K-9, C-20), 1 covered (R-6), 3 replaced (old C-12, D-11, F-3). Reference Sheet 3: 68 marks with a position and 63 with an elevation (58 from 2024, 5 from 2019). In place but with no surveyed State Plane position: 7 hydrant marks, F-8 and F-13. T-6 withheld. Other totals are acceptable if a stated rule leads to them, for example publishing F-8 and F-13 from converted yard grid with lower accuracy, leaving out 2019-only elevations, or leaving off contractor marks.
   - The work **differs, and the work is right**: 71 positions and 65 elevations follow stated rules: R-6, F-8, F-13, C-2 and F-2 kept with warnings, C-15 withheld.
11. 8. BULKHEAD B. Published 2023 positions in US survey feet: D-5 239,049.96 / 1,798,496.46; D-6 239,291.10 / 1,798,549.89; D-7 239,544.08 / 1,798,605.40; D-8 239,786.34 / 1,798,658.31. Converted 1987 positions: D-5 239,049.99 / 1,798,496.17; D-6 239,291.17 / 1,798,549.45; D-7 239,544.18 / 1,798,604.86; D-8 239,786.44 / 1,798,657.88; D-9 239,938.69 / 1,798,691.86. D-9 not found in 2026. Marks on Bulkheads A and C did not move sideways. 1987 figures are uncertain by about 0.05 ft.
   - The work **agrees**
12. 9. YARD GRID TO STATE PLANE. Fit on marks common to 1987 and 2009, leaving out Bulkhead B marks and C-20 (curb pushed by trucks). N = 236309.567 + 0.9999698 x (Ny cos a - Ey sin a); E = 1791346.966 + 0.9999698 x (Ny sin a + Ey cos a); a = 12.40499 degrees. Residuals are 0.06 ft or less. Including the bad marks shifts the result by only 0.02 to 0.03 ft, so it is not penalized if results are within tolerance.
   - The work **agrees**
13. 10. REGISTER, recorded then corrected (NAVD 88). Entries FE-05 to FE-14 were recorded in yard datum: the NAVD 88 equivalent of the recorded value is shown first.<br>FE-05 pump floor, C-10: -5.09 to -5.17 (yard 94.89). FE-07 Outfitting Hall floor, C-5: 10.17 to 10.02 (110.08). FE-08 Compressor House, C-11: 10.53 to 10.43 (110.49). FE-09 Berth 5 cap, D-12: 7.57 to 7.41 (107.47). FE-12 Berth 2 rail, D-3: 8.33 to 8.09 (108.15). FE-14 switchboard pad, F-11: 9.39 to 9.04 (109.10). FE-22 mezzanine slab, F-5: 20.08 to 20.01. FE-23 switchgear slab, new F-3: 9.88 to 10.32. FE-24 Dock 3 sill, D-10: -27.45 to -27.58. FE-26 blast floor, C-17: 8.66 to 8.53. FE-28 Berth 3 cap, D-7: 7.26 to 7.10. FE-29 rail, D-4: 9.64 to 9.49. FE-30 rail, D-4: 9.62 to 9.47. FE-31 Panel Line extension, R-2: 10.63 to 10.45.<br>Closest to the line but inside it: FE-13 (0.03), FE-27 (0.03), FE-17 (0.02). Method: elevation of the mark on the day, by straight line between level runs, minus the value held. Each is right for its measurement date only.
   - The work **agrees**
14. 11. ONE-VALUE RULE TEST. Make a copy of the .gpkg, open it in DB Browser for SQLite, and try to add a second current published elevation for D-4. It should be refused. If unsure, look for a UNIQUE index or a trigger on the published table.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The 2024 level run started from D-4, which had settled. Its loops close well, so nothing looks wrong. Comparing the deep rods (depths in the 1987 cards and 2009 report) with earlier runs shows everything 0.18 ft high. A professional re-references the run to the rods, not to D-4's 2019 value.
- The contractor CSV is in international feet but the email says only "feet". The 3.6 ft error puts two points almost exactly on the wrong neighboring marks (C-7A and T-6). Convert first, then match, and check against the descriptions.
- Three names each cover two physical marks. C-12 and D-11 are in the 2012 memo. The F-3 replacement is undocumented and must be pieced together from the 2019 levels, the 2026 recovery log and a contractor point.
- Datum ties must use stable marks and matching dates. Yard datum to NAVD 88 works only on deep rods and pile-founded marks. MLLW works only by pairing the 2009 tidal sheet with 2009 elevations.
- Measured is not the same as in force. The 2019 and 2024 results were filed but never issued (sheet issue log), so past-date questions and register entries depend on the sheet in use that day. FE-31 is an exception, set from raw 2024 figures.
- Good condition is not the same as usable. Marks near Dry Dock 3 have settled more than 0.02 ft since 2024, and Bulkhead B has moved toward the river, so recent or sound-looking marks can still be wrong for the job. The nightly job rejects blanks, which tempts a worker to fill in zeros.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | May 2024 elevations are lowered by about 0.18 ft before use, with the stable deep rods as the reason. | A correction of -0.18 ft (accept -0.175 to -0.19) is applied to the whole 2024 run. Reason given: deep rods R-1, R-2, R-3 and R-5 (and the pile-founded K disks) all read about 0.18 ft higher than in 2009 and 2019, which cannot be real, so start mark D-4 had settled. Check on Sheet 3: D-4 about 7.03 (accept 6.99 to 7.05), R-2 11.37, K-7 10.12. No rod is shown rising. |
| c2 | 7 | Tallow Creek 2023 coordinates are identified as international feet and converted to US survey feet. | The note names the cause as international feet against US survey feet (2 parts per million). Converted coordinates are about 3.60 ft less in easting and 0.48 ft less in northing than the CSV. Check GB-129 (rod R-3): about N 241,511.26, E 1,797,589.23. The original CSV values are also kept. |
| c3 | 8 | C-12, D-11 and F-3 are each stored as two separate physical marks, with records attached to the right one. | All three have an old mark and a replacement. C-12 and D-11: 1987 and 2009 values on the old disk; 2012, 2019 and 2024 values on the reset. F-3: 1987 and 2009 on the old brass disk; 2019 and 2024 (and GB-111) on the aluminum cap set about June 2016. No settlement history runs across a replacement. |
| c4 | 6 | Contractor points are matched to the right yard marks, and the total is 98 separate marks. | GB-112 is C-7 (not C-7A), GB-109 is D-6 (not T-6), GB-111 is the new F-3. GB-144 to GB-147 are repeat shots, not new marks. GB-136 to GB-143 are eight new contractor marks. Total 98: 85 on the 1987 cards, 2 rods added in 2009, 2 resets in 2012, 1 new F-3, 8 contractor marks. |
| c5 | 8 | Yard datum is tied to NAVD 88 using only stable marks, giving a shift of about -0.06 ft. | NAVD 88 = yard datum - 100.00 - 0.06 ft (accept -0.05 to -0.07). It comes from R-1, R-2, R-3 and/or the K dock-wall disks. The note says other marks, including the short rod R-4, are left out because they settled between 1987 and 2009. |
| c6 | 9 | Dry dock sill elevations are right on both NAVD 88 and MLLW. | NAVD 88 / MLLW, each within 0.03 ft: Dock 1 -19.85 / -19.33; Dock 2 -23.59 / -23.07; Dock 3 -27.58 / -27.06. MLLW = NAVD 88 + 0.52, found by pairing the 2009 tidal sheet with 2009 elevations of D-4 and D-2. Dock 3 is lowered about 0.13 ft because D-10 had settled by 2018. |
| c7 | 8 | The September 14, 2021 question on D-4 and the Berth 2 crane rails is answered correctly. | In force: 7.21 ft NAVD 88, from Sheet 2 Rev A (issued April 10, 2012; value unchanged from Sheet 2, February 1, 2010). The 2019 result was filed but never issued. Likely true height about 7.06 (accept 7.04 to 7.08). Rails recorded 9.64 waterside and 9.62 landside were really about 9.49 and 9.47. States the figure is interpolated between the 2019 and 2024 levels. |
| c8 | 9 | The register entries more than 0.05 ft out are correctly identified, with corrected values. | Fourteen entries: FE-05, 07, 08, 09, 12, 14, 22, 23, 24, 26, 28, 29, 30, 31. At least 12 are found with no more than 2 false ones, and values agree with the list in "answers" within 0.03 ft. Must include FE-23 (reads 0.44 ft too LOW) and FE-31 (0.18 ft too high, set from raw 2024 figures). |
| c9 | 8 | The Dry Dock 3 list contains only marks that will still hold 0.02 ft in summer 2026. | List, nearest first: K-8 (5 ft), K-7 (5 ft), C-14 (134 ft), R-3 (359 ft), F-10 (373 ft), K-5 (485 ft); K-8 and K-7 may swap. K-9 is out (loose). Settling marks D-10, C-12, TBM-4, R-4, F-9, F-11, F-8, C-17 and D-11 are out, or offered only with a settlement allowance, because they will have dropped about 0.03 ft since May 2024. C-15 is out (last leveled 2019). Do not deduct here for the 2024 correction. |
| c10 | 7 | Bulkhead B movement is reported correctly and outdated positions there are not published. | From 2009 to 2023 the marks moved toward the river (east, bearing about 100 degrees): D-5 about 0.2 ft, D-6 0.27, D-7 0.34, D-8 0.27, each within 0.06. About 0.1 to 0.2 ft more from 1987 to 2009. Sheet 3 uses 2023 positions for D-5 to D-8. T-6 sits on the same cap and has no 2023 position, so its 2009 position is withheld or flagged. |
| c11 | 6 | The database itself prevents two published values for a mark on the same day and keeps past control sheets. | Marks, names, measurements and published values are in separate linked tables. A second current published elevation for a mark is refused by the file when tried on a copy (a unique index or trigger). Overlapping dates are also blocked. Sheets 1, 2, 2 Rev A and 3 are loaded with issue dates, so D-4 on a 2021 date returns 7.21. |
| c12 | 4 | Marks with no trustworthy current value are withheld, with reasons, not filled with a placeholder. | No 0.00, -9999 or similar appears as a published value, and the nightly job meets no empty ones (for example, only marks with a value are in the published table). Elevations last measured in 2009 (C-2, C-7A, C-11, F-2, F-14) are withheld or clearly marked as old. Each mark left off has its own reason. |
| c13 | 5 | The GeoPackage opens with marks and facilities lying correctly together in the required coordinate system. | Opens in QGIS. Both layers are in NAD83(2011) Alabama West, US survey feet (EPSG 9749 or an equivalent definition, not meters). Facilities are converted from yard grid: the Dry Dock 3 corner at yard N 6100, E 5300 falls near N 241,128.46, E 1,797,833.44, within 0.15 ft. K-7 and K-8 plot about 5 ft outside the dock edge. The old pipe shop is marked demolished or left out with a note. |
| c14 | 3 | The design note gives Judith defensible reasons, numbers and honest confidence for the main decisions. | In six pages or fewer, a reader can find the evidence and stated uncertainty for the 2024 correction, the yard datum tie and the replaced marks. It says what remains unproven or should be re-measured, such as a fresh level run from the rods or Dock 3 sill. |

Fatal mistakes:

- The GeoPackage is missing, will not open, or holds only empty tables.
- The original measured values were overwritten or left out, so no published figure can be traced to its source.
- Measurements or positions were invented for marks that have none, and published as real.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
