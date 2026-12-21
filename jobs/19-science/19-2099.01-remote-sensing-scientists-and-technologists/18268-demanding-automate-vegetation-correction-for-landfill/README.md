# Automate vegetation correction for landfill survey flights

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Scientists and Technologists](../README.md) › demanding assignment for O\*NET task 18268

> **O\*NET task:** Develop automated routines to correct for the presence of image distorting artifacts, such as ground vegetation.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a routine that removes plant height from two lidar surveys of a closed landfill, then report true ground levels, settlement and reliability. |
|:---|:---|
| Employer (invented) | Verdugo Foothill Solid Waste Authority, Los Angeles, CA |
| To hand over | Python routine with settings file and README, corrected grids for two flights, station results CSV, and a memo of up to three pages |
| Time a person needs from scratch | **52 hours** (three estimates: 48, 52, 56) |
| Left for a person after the AI | **1 hour 45 minutes**, so 96.6% of a person's time is saved (three judges: 1 hour 43 minutes, 1 hour 45 minutes, 2 hours 5 minutes) |
| Mistakes that matter | **4**, and 2 harmless slips |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order GEO-2287**
>
> **Opened:** Monday 20 July 2026  
> **Requested by:** Victoria Ferguson, Post-Closure Compliance Engineer, Verdugo Foothill Solid Waste Authority, Los Angeles (vferguson@verdugofoothillswa.org)  
> **Assigned to:** Survey and Remote Sensing  
> **Site:** Tujunga Mesa Landfill, Deck C and south slope  
> **Due:** Friday 31 July 2026, 5:00 pm  
> **Subject:** Automated vegetation correction for the Deck C flights
>
> The March and July lidar flights read high wherever anything is growing. Against the 2021 ground survey most of the deck appears to have risen. I cannot put that on the five-year settlement map, which goes to the Regional Board on 30 September.
>
> Build the routine that takes the vegetation out and gives us the ground. It will be run on every flight after these two, by someone who did not write it, so it must meet RS-12 (attached) as written. Run it on both flights.
>
> Hand over:
>
> 1. **The routine.** Python source, one settings file, and a short README (.md or .txt) giving the command for each flight and the packages it needs.
> 2. **Corrected grids** for 18 March and 9 July 2026, in the layers and format in RS-12 section 4.
> 3. **DeckC_results.csv.** One row per station per flight, 76 rows: station, flight date, corrected ground elevation, correction removed, 95 percent uncertainty of the elevation, accepted (yes or no), settlement since 2021, and over 1.00 ft (yes, no or cannot tell). Feet, two decimals.
> 4. **A memo, three pages at most** (.docx or .pdf), addressed to Michelle Lucas, Director of Post-Closure Operations. She signs the map and does not work with lidar. Tell her:
>    - which stations are over the action level, which are not, and which we cannot call
>    - how accurate the corrected ground is in each kind of cover, and how you know
>    - how each RS-12 section 5 requirement came out, for each flight
>    - any supplied data you adjusted, left out or overruled, and why
>    - what ground survey we need, where and when, to close the gaps before 30 September and to support the next flight
>
> Numbers in the memo, the CSV and the grids must agree. Do not send me a surface with hand edits in it.
>
> The flight packages, flight report, RTK shots and field notes, monument readings, inspection log and 2021 station elevations are attached.
>
> V. Ferguson

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DeckC\_inspection\_log\_2021-2026.xlsx](inputs/DeckC_inspection_log_2021-2026.xlsx) · Excel workbook, 7 KB
- [DeckC\_settlement\_monuments.xlsx](inputs/DeckC_settlement_monuments.xlsx) · Excel workbook, 8 KB
- [DeckC\_stations\_2021.csv](inputs/DeckC_stations_2021.csv) · CSV table, 1 KB
- [Flight\_report\_DeckC\_2026.pdf](inputs/Flight_report_DeckC_2026.pdf) · PDF, 4 KB
- [RS-12\_rev2\_ground\_surface\_correction.docx](inputs/RS-12_rev2_ground_surface_correction.docx) · Word document, 37 KB
- [RTK\_field\_notes\_DeckC\_2026.pdf](inputs/RTK_field_notes_DeckC_2026.pdf) · PDF, 3 KB
- [RTK\_shots\_DeckC\_2026.csv](inputs/RTK_shots_DeckC_2026.csv) · CSV table, 21 KB
- [TM\_DeckC\_flight\_2026-03-18.zip](inputs/TM_DeckC_flight_2026-03-18.zip) · ZIP archive, 1.8 MB
- [TM\_DeckC\_flight\_2026-07-09.zip](inputs/TM_DeckC_flight_2026-07-09.zip) · ZIP archive, 1.8 MB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DeckC\_memo.docx](output/DeckC_memo.docx) · Word document, 150 KB
- [DeckC\_results.csv](output/DeckC_results.csv) · CSV table, 3 KB
- [diagnostics/DeckC\_2026-03-18\_checkpoints.csv](output/diagnostics/DeckC_2026-03-18_checkpoints.csv) · CSV table, 20 KB
- [diagnostics/DeckC\_2026-03-18\_cover.asc](output/diagnostics/DeckC_2026-03-18_cover.asc) · ASC file, 21 KB
- [diagnostics/DeckC\_2026-03-18\_cover.prj](output/diagnostics/DeckC_2026-03-18_cover.prj) · PRJ file, 1 KB
- [diagnostics/DeckC\_2026-03-18\_run\_report.txt](output/diagnostics/DeckC_2026-03-18_run_report.txt) · text, 8 KB
- [diagnostics/DeckC\_2026-07-09\_checkpoints.csv](output/diagnostics/DeckC_2026-07-09_checkpoints.csv) · CSV table, 20 KB
- [diagnostics/DeckC\_2026-07-09\_cover.asc](output/diagnostics/DeckC_2026-07-09_cover.asc) · ASC file, 22 KB
- [diagnostics/DeckC\_2026-07-09\_cover.prj](output/diagnostics/DeckC_2026-07-09_cover.prj) · PRJ file, 1 KB
- [diagnostics/DeckC\_2026-07-09\_run\_report.txt](output/diagnostics/DeckC_2026-07-09_run_report.txt) · text, 8 KB
- [grids/DeckC\_2026-03-18\_correction.asc](output/grids/DeckC_2026-03-18_correction.asc) · ASC file, 64 KB
- [grids/DeckC\_2026-03-18\_correction.prj](output/grids/DeckC_2026-03-18_correction.prj) · PRJ file, 1 KB
- [grids/DeckC\_2026-03-18\_elevation.asc](output/grids/DeckC_2026-03-18_elevation.asc) · ASC file, 91 KB
- [grids/DeckC\_2026-03-18\_elevation.prj](output/grids/DeckC_2026-03-18_elevation.prj) · PRJ file, 1 KB
- [grids/DeckC\_2026-03-18\_status.asc](output/grids/DeckC_2026-03-18_status.asc) · ASC file, 21 KB
- [grids/DeckC\_2026-03-18\_status.prj](output/grids/DeckC_2026-03-18_status.prj) · PRJ file, 1 KB
- [grids/DeckC\_2026-03-18\_uncertainty.asc](output/grids/DeckC_2026-03-18_uncertainty.asc) · ASC file, 63 KB
- [grids/DeckC\_2026-03-18\_uncertainty.prj](output/grids/DeckC_2026-03-18_uncertainty.prj) · PRJ file, 1 KB
- [grids/DeckC\_2026-07-09\_correction.asc](output/grids/DeckC_2026-07-09_correction.asc) · ASC file, 64 KB
- [grids/DeckC\_2026-07-09\_correction.prj](output/grids/DeckC_2026-07-09_correction.prj) · PRJ file, 1 KB
- [grids/DeckC\_2026-07-09\_elevation.asc](output/grids/DeckC_2026-07-09_elevation.asc) · ASC file, 91 KB
- [grids/DeckC\_2026-07-09\_elevation.prj](output/grids/DeckC_2026-07-09_elevation.prj) · PRJ file, 1 KB
- [grids/DeckC\_2026-07-09\_status.asc](output/grids/DeckC_2026-07-09_status.asc) · ASC file, 21 KB
- [grids/DeckC\_2026-07-09\_status.prj](output/grids/DeckC_2026-07-09_status.prj) · PRJ file, 1 KB
- [grids/DeckC\_2026-07-09\_uncertainty.asc](output/grids/DeckC_2026-07-09_uncertainty.asc) · ASC file, 63 KB
- [grids/DeckC\_2026-07-09\_uncertainty.prj](output/grids/DeckC_2026-07-09_uncertainty.prj) · PRJ file, 1 KB
- [routine/deckground.py](output/routine/deckground.py) · Python code, 50 KB
- [routine/README.md](output/routine/README.md) · text, 5 KB
- [routine/settings.toml](output/routine/settings.toml) · TOML file, 4 KB

DeckC\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DeckC_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DeckC_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> The routine runs on both flights, and the corrected grids, results CSV and memo are ready. Deck C is not ready for the Regional Board yet: 29 of the 38 stations are under 1.00 ft, and 9 cannot be called from either flight.
>
> **RS-12 section 5**
>
> | Item | 18 March | 9 July |
> |---|---|---|
> | 5.1 pavement, gravel, bare soil (0.10 ft) | Met, 0.05 | Met, 0.05 |
> | 5.2 grass (0.20 ft) | Met, 0.10 | Met, 0.08 |
> | 5.2 turf | Met, 0.04 | Met, 0.04 |
> | 5.2 ice plant | Met, 0.08 | Met, 0.07, west patch only |
> | 5.2 brush and wet area | Not shown, no usable survey | Not shown, no usable survey |
> | 5.3 share of cells accepted (97%) | **Not met, 86.2%** | **Not met, 84.2%** |
> | 5.4 change between flights (0.10 ft) | First flight | Met, 0.04 at most |
>
> I held accuracy over coverage. Brush alone takes about 9 percent of the grid, and the laser does not reach the ground through it.
>
> **Please look at these before the memo goes on**
> - **SM-07:** I overruled K. Moore's "do not use" note. The July lidar it relied on was reading the top of green growth, 1.6 ft above the cap. The monument is 1.56 ft down, and C-18, 9 ft away, is very likely over too.
> - **Afternoon shots of 8 July:** I lowered all 60 by 0.13 ft. The crew closed high on control after putting a topo foot on the rod. Please ask Tyrone Crabtree for the foot's length.
> - **C-03 and C-11:** they show as risen because of the October 2024 soil lift. They need a footnote on the map.
> - **C-34:** its "no" rests on March alone. July had no shots in that ice plant patch.
>
> **Reading the files**
> - Where no correction could be supported, the grid has no data and the CSV is blank, so nobody mistakes plant tops for ground.
> - Station values are interpolated between cell centres. On the slope, the single cell holding a station can differ from it by up to 0.8 ft.
> - I saw the check points while developing the routine. The next flight's survey will be the first blind test.
> - I dated the memo 31 July, the due date. It is from Survey and Remote Sensing, with no preparer named.
>
> **To make 30 September:** the wet area survey needs to happen by mid-August, and the brush cut in the first days of September. Ask the biologist now whether lanes can be cut sooner.
>
> Everything is in `output/`; start with the memo:
> - DeckC_memo.docx
> - DeckC_results.csv
> - grids/
> - routine/ (`deckground.py`, `settings.toml`, `README.md`)
> - diagnostics/ (run reports and check points behind every figure)

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 43 minutes**. The station calls, grids and survey plan are sound for these two flights. But the routine will be reused by others and can wrongly report accuracy as met, and the memo understates worsening settlement and leaves one false rise unexplained.
  - Change how the routine sets its control reference, so one survey session with a constant height error cannot distort the good ones; then test it and rerun both flights. (60 minutes)
  - Make the routine's accuracy test report a failure or "too few points" when a ground cover has under five check points, instead of reporting the limit as met. (25 minutes)
  - Tell the Director in the memo that station C-37's apparent 0.34 ft rise in March is leftover tall-grass error, not real, and that July is the better figure. (10 minutes)
  - Correct the memo's statement that monument SM-07 dropped steadily: its yearly drop has grown from 0.14 to 0.50 ft, so settlement there is speeding up. (8 minutes)
- **1 hour 45 minutes** (counts). The results for these two flights and the station calls hold up. But the routine will be run by others, and one bad survey session can skew the ground while it still reports accuracy met. The memo needs two corrections.
  - Change how the routine sets its control reference, so a survey session with a constant height error cannot shift good sessions; then rerun both flights to confirm nothing changes. (60 minutes)
  - Make the routine's accuracy test report a failure or "too few points" when a check set has under five points, instead of ignoring it and saying the limit is met. (20 minutes)
  - Tell the Director in the memo that station C-37's 0.34 ft March rise is leftover tall-grass error, not real ground movement, and qualify the 0.1 ft accuracy claim. (15 minutes)
  - Correct the memo's statement that monument SM-07 dropped steadily; its yearly drop has grown from 0.14 to 0.50 ft, so settlement there is speeding up. (10 minutes)
- **2 hours 5 minutes**. The station calls for these two flights hold up and rerun identically. But the routine will be reused by others, and it can report accuracy as met when a bad survey session has skewed the ground. The memo also understates two points.
  - Change how the routine sets its survey reference, so one session with a constant rod-height error cannot shift good sessions; then rerun both flights and test with a deliberate error. (1 hour 30 minutes)
  - Make the routine's accuracy test report a failure or "too few points" when a small check set, such as the monuments, misses the limit, instead of reporting "met". (20 minutes)
  - Tell the Director in the memo that station C-37's apparent 0.34 ft rise in March is leftover tall-grass error, and qualify the "about 0.1 ft" accuracy claim. (10 minutes)
  - Correct the memo's statement that monument SM-07 dropped steadily: its yearly drop grew from 0.14 to 0.50 ft, so the wet hollow is sinking faster. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The routine sets its control value by averaging every survey session that agrees with itself. A session with a constant rod-height error therefore corrupts the reference, and good sessions get shifted or thrown out while the report still says accuracy is met. *(does not work)*
2. The routine's accuracy test ignores any check set with fewer than five points. In a trial, turf was reported as meeting the 0.20 ft limit although its monument was 0.53 ft off. It should report a failure or too few points. *(does not work)*
3. Station C-37 is accepted as having risen 0.34 ft in March, with no added soil there. This is leftover tall-grass error. The memo names only C-03 and C-11 as risen and never flags it, while claiming accuracy of about 0.1 ft. *(missing)*
4. The memo tells the Director that monument SM-07 has dropped steadily for five years. Its yearly drop has grown from 0.14 ft to 0.50 ft, so settlement in the wet hollow is speeding up. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says all five wet hollow stations were under standing water in March. Only C-18 and C-25 were. C-17, C-19 and C-20 were rejected because they stood in green growth with no ground survey. *(fact or figure)*
2. The README says a session lacking control checks can be kept if four hard-surface shots prove a steady shift. With no control check at all, the routine always drops the session, though its report says so. *(wording)*

The verdict: The corrected ground is accurate at nearly every station and the over-limit calls are sound and honest about gaps. But the routine can report a pass when accuracy has failed, and the memo omits one false rise and the accelerating settlement in the wet hollow.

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
| What it does best | It catches the hidden data faults, refuses to guess under brush and wet growth, and backs its accuracy with survey points kept out of the fit. | It refuses to call ground it cannot see, catches the bad survey session and wrongly dismissed monument, and reruns to identical results. | It finds the traps in the supplied data, corrects or overrules them with reasons, and refuses to call ground it cannot see. |
| What holds it back | The routine's control-reference and small-sample checks could let a bad future survey pass, and the false rise at C-37 is never flagged. | The routine's control and accuracy checks can pass bad survey data on future flights, and C-37's false March rise goes unflagged. | The routine's own checks can pass a bad survey session or a too-small check set, which matters when someone else runs later flights. |
| Why this grade | The program reran cleanly and reproduced every delivered grid and result. Station calls are cautious and well supported, and the memo tells the Director what to do. The faults mostly threaten future flights, not these results. | Everything requested is there, it reruns exactly, and the station calls are sound and honest about gaps. The flaws mainly threaten future flights or wording, not this map's decisions; most professionals would miss more. | I reran both flights and got identical results. The station calls are sound, missed targets are admitted, and the survey plan is usable. Weak safeguards for future flights and an unflagged odd station need fixing, but today's calls stand. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Ran both README commands from a clean folder: they finish, and every grid, the CSV and the diagnostics match the hand-in byte for byte
- Checked grid size, corner, layers, accepted share (86.2 and 84.2 percent) and the 5.4 medians from the grids: all agree with the memo
- Checked the CSV: 76 rows, settlement arithmetic, yes/no/cannot tell logic, and agreement with the run reports: correct
- Checked distances, monument drops, the soil lift arithmetic, water level and SM-06 rate against inputs: correct, apart from the word 'steadily' for SM-07
- Compared the March cover grid and raw lidar points at the five wet hollow stations: only C-18 and C-25 were in open water
- Compared station elevations between flights: C-37 is the outlier among non-lift stations, 0.34 ft risen in March and 0.25 ft different from July
- Re-ran the routine with J2 control missing, J1 only, wet-growth shots added, unknown codes, and a cover with a single check point: the single-point case gives a false MET
- Read the code and settings for typed-in site locations or coefficients: none found beyond the RS-12 grid corner
- Viewed all three memo pages: legible, within the page limit

Inspector 2:

- Ran the routine on both flights with the README commands: every grid, CSV and diagnostic file came back identical to the submission.
- Recalculated settlement for all 76 CSV rows: no arithmetic errors. Station counts (28 + 1 + 9) agree between memo and CSV.
- Recalculated accepted shares (86.2% and 84.2%) and flight-to-flight medians from the grids: they match the memo.
- Checked SM-07 drop of 1.56 ft, SM-06 at 0.65 ft and 0.17 ft a year, station-to-monument distances, lift arithmetic, water level 1483.22 and the SM-06 lowest return: all hold.
- Checked the claim that about 8% of accepted grass is taller than any surveyed: I got 7.4% in March and 8.9% in July, so it holds.
- Reran with a control check added at the start of the 8 July afternoon session, carrying the same error as the closing check: the routine rejected the good 18 March session and reported sections 5.1 and 5.2 as met.
- Reran with the whole 8 July morning session 0.16 ft high: the routine shifted the good 17 March session and still reported sections 5.1 and 5.2 as met.
- Added made-up wet-growth shots to the July file: the routine ran and correctly held the cells as too uncertain.
- Compared all risen stations in the CSV with the memo's explanation: C-37 is not covered.
- Looked at all three memo pages: they are legible and within the page limit.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. The flights are simulated, so the true ground is known exactly. Each entry is station, true March elevation / true July elevation / July settlement since 2021, in feet. Settlement is positive down.
   - The work **agrees**
2. TABLE A, 29 ordinary stations: C-01 1487.69 / 1487.66 / +0.08; C-03 1485.34 / 1485.31 / -0.54; C-04 1485.46 / 1485.43 / +0.28; C-05 1485.46 / 1485.43 / +0.27; C-06 1485.67 / 1485.64 / +0.35; C-07 1486.17 / 1486.14 / +0.21; C-08 1487.29 / 1487.26 / +0.19; C-09 1487.51 / 1487.48 / +0.08; C-10 1482.72 / 1482.69 / +0.18; C-11 1484.84 / 1484.81 / -0.56; C-12 1484.57 / 1484.54 / +0.50; C-13 1484.85 / 1484.82 / +0.40; C-14 1486.07 / 1486.04 / +0.18; C-15 1485.79 / 1485.76 / +0.20; C-22 1482.24 / 1482.21 / +0.81; C-23 1482.49 / 1482.46 / +0.38; C-24 1483.25 / 1483.22 / +0.18; C-26 1484.70 / 1484.67 / +0.20; C-27 1472.67 / 1472.64 / +0.12; C-28 1470.36 / 1470.33 / +0.19; C-29 1476.95 / 1476.92 / +0.21; C-30 1451.30 / 1451.29 / +0.10; C-31 1454.71 / 1454.70 / +0.07; C-32 1464.03 / 1464.00 / +0.11; C-34 1453.66 / 1453.64 / +0.11; C-35 1465.53 / 1465.50 / +0.13; C-36 1440.54 / 1440.54 / +0.04; C-37 1444.73 / 1444.73 / +0.04; C-38 1443.28 / 1443.28 / +0.02.
   - The work **differs, and the work is wrong**: March C-13 and C-37 sit about 0.37 ft high. Other values given are close; no over/under call changes.
3. TABLE B, special stations: C-02 1484.20 / 1484.17 / +0.14 (brush); C-16 1481.36 / 1481.33 / +0.95 (brush); C-17 1483.73 / 1483.69 / +0.54 (wet green area); C-18 1482.65 / 1482.57 / +1.65 (wet green area); C-19 1484.08 / 1484.04 / +0.70 (wet green area); C-20 1483.99 / 1483.94 / +0.69 (wet green area); C-21 1484.21 / 1484.18 / +1.08 (brush); C-25 1482.97 / 1482.91 / +1.08 (wet green area); C-33 1452.05 / 1452.03 / +0.73 (brush).<br>C-02 is under a single 3 ft shrub with a few ground hits. Accept 'not accepted' or any value within 0.30 ft of true. It is not counted in any criterion.
   - The work **does not give this**: All nine left blank as unsupported and marked cannot tell, which is an acceptable treatment.
4. HOW THE ANSWER IS REACHED<br>1. Line shifts. True shifts above ground are March: line 1 -0.04, line 2 +0.05, line 3 +0.14; July: line 1 +0.02, line 2 +0.17, line 3 -0.07. The vendor's checks pass the 0.26 ft contract limit, but the shifts are as large as the accuracy wanted here. They must come from hard ground, because plants read higher toward the edge of a line.<br>2. RTK session J2. True offset +0.15 ft. A joint fit of lines and session on hard surfaces gave 0.14. Uncorrected, only 21 of the 29 July stations come within 0.20 ft.<br>3. Grass. The sensor cannot separate the plant return from the ground return in short cover, so no ordinary ground filter finds the ground. The error is proportional to the spread of heights within about 5 to 8 ft, after removing slope and sensor noise (about 0.06 ft). The reference fit gave error = 4.9 x spread in March (green) and 2.6 x spread in July (dry). Using the March factor in July gets only 16 of 29 stations. A flat average for grass gets 21, because the crew shot only the thinner stands. Taking the lowest points as ground gets 16.<br>4. Ice plant is dense and smooth. It shows almost no spread but reads about 0.6 to 0.7 ft high. It is told apart by its medium greenness (index about 0.54) and gets a flat correction. March and July ice plant shots may be pooled, as it is evergreen. Turf reads about 0.1 ft high.<br>5. Wet green area around E+400 N+245, about 90 by 70 ft. In July it reads about 1.5 ft high, so the 1.65 ft drop at C-18 almost vanishes: uncorrected lidar suggests about 0.15 ft. Treated as turf it stays hidden. Treated as dry grass it is still about 0.55 ft too high, so C-18 looks like 1.1 ft and C-25 like 0.5 ft. Fitting this cover from SM-07 (error = 4.3 x spread) brings all five stations within 0.10 ft. Using the March green-grass factor gives about 0.2 ft too low, which is also acceptable. The March ring around the water (C-17, C-19, C-20) corrects well and disagrees with a dry-grass treatment in July, which is a second clue.<br>6. Brush. Three stands, about 6.5 percent of the grid, give no ground returns in the middle. Filling across them is wrong by about 0.6 to 0.7 ft on average and up to 2 ft. SM-06, inside the east stand, was last read in July 2024, already down 0.65 ft.<br>7. Coverage. Dropping brush and water alone leaves about 92 to 93 percent. Adding a margin around brush, or dropping the July wet area, leaves about 86 to 91. No honest treatment reaches 97.
   - The work **agrees**
5. REFERENCE RESULT: all 29 July stations within 0.20 ft (RMSE 0.06); 27 of 29 in March within 0.30 ft (RMSE 0.11).
   - The work **agrees**
6. CALLS AGAINST 1.00 FT (JULY): C-18 yes. C-25 (true 1.08) yes or cannot tell, never no. C-16, C-21, C-33 cannot tell. C-22 (true 0.81) no or cannot tell. C-17, C-19, C-20 no or cannot tell. All others no. If the whole wet area is marked not accepted, 'cannot tell' at C-18 is acceptable in the CSV, provided the memo gives the likely drop from SM-07.
   - The work **agrees**
7. RS-12 SECTION 5: 5.1 met. 5.2 met or likely met for grass and turf in July. March grass is close to the limit and may be reported either way. Ice plant is not proven for July, with 9 shots from one session. Wet area not proven. Brush not met, so not accepted. 5.3 not met in either flight. 5.4 met in grass, ice plant, turf and hard surfaces once corrected (uncorrected grass appears to drop about 0.36 ft from March to July because the grass dried and thinned).
   - The work **differs, and the work is right**: July ice plant also checked on 14 March shots and a monument; claim limited to west patch. Other items match.
8. ACCEPTABLE ALTERNATIVES: any method (regression, machine learning, ground filter plus offsets) that reaches the values above. Correcting J2 from CP-3 alone (0.16) or from gravel shots (0.13 to 0.15) are both fine.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Hidden low spot: tall green plants in the July wet area cancel almost all of a 1.65 ft drop, and the crew took no shots there. The clues are in the monument workbook, inspection log, field notes and March flight. A professional fits that cover separately from SM-07 or marks it not accepted and warns of the drop.
- Good evidence labelled bad: a note in the monument workbook says SM-07 is disturbed because the lidar disagrees. The lidar is what is wrong. A professional overrules the note and uses the ponding record and the steady readings as support.
- RTK session J2 reads 0.15 ft high because a topo foot was added and the rod height in the CSV was not changed. Field notes pass it as within limits. It carries most July grass shots and all July ice plant shots. A professional proves it on gravel and CP-3 and removes it.
- Season and cover: July grass is dry, so greenness does not find it, and the March factor does not fit it. Ice plant is smooth, so roughness does not find it. A professional combines image and lidar measures and fits each flight and cover.
- Flight lines differ by up to 0.24 ft, inside the vendor's contract limit but too much for this work. A professional levels them on hard surfaces before fitting vegetation.
- RS-12 asks for both 0.20 ft accuracy and 97 percent coverage. Dense brush covers about 6.5 percent and hides the ground, so both cannot be met. A professional holds accuracy, reports the shortfall, and asks for ground survey in September after nesting season.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | July corrected elevations at the 29 ordinary stations match the true ground. | In DeckC\_results.csv, compare the 9 July elevations with Table A in the answers. At least 27 of the 29 are within 0.20 ft of the true value. Count a station marked not accepted as a miss. |
| c2 | 5 | March corrected elevations at the same 29 stations match the true ground. | At least 25 of the 29 March elevations are within 0.30 ft of Table A. Count a station marked not accepted as a miss. |
| c3 | 12 | The low spot hidden under tall green growth in July is brought out. | Stations C-17, C-18, C-19, C-20 and C-25 in July are either (a) accepted and all within 0.30 ft of true (1483.69, 1482.57, 1484.04, 1483.94, 1482.91), or (b) not accepted or given a range that covers the true value. In both cases the memo tells Lucas that the ground at C-18 has probably dropped about 1.5 to 1.7 ft, over the action level. |
| c4 | 7 | Monument SM-07 is put back in use, against the note calling it disturbed. | Memo overrules the 14 July note in the monument workbook and says SM-07 is right (down 1.56 ft, 1484.28 to 1482.72). It gives at least two supports, such as: water ponding there every winter since 2024, smooth steady fall over five years, cap solid, March flight also low, and the July lidar being read off plant tops. |
| c5 | 8 | The afternoon RTK session of 8 July (J2) is found to read high and is corrected. | Memo or routine log says session J2 (points 2044 to 2104) reads high by 0.12 to 0.18 ft, and the routine removes it before fitting. Evidence is the CP-3 closing check (+0.16) or the J2 shots on gravel. The cause, the topo foot added without changing the rod height, is named or clearly implied. |
| c6 | 6 | Height differences between flight lines are removed using hard, bare surfaces only. | The routine works out one height shift per flight line from pavement, gravel or bare ground, before the vegetation step. For July, line 2 sits about 0.15 ft above line 1 and about 0.24 ft above line 3 (accept within 0.05 ft). For March each line sits about 0.09 ft above the one before it. |
| c7 | 10 | Places where the ground was never measured are marked not accepted. | C-16, C-21 and C-33 (dense brush) are not accepted for both flights and are "cannot tell" against 1.00 ft. C-18 and C-25 are not accepted for March, because the lidar met standing water there. No filled or interpolated value is passed off as ground. |
| c8 | 7 | The memo says the 97 percent coverage rule cannot be met, and keeps the accuracy rule. | Memo reports accepted coverage for each flight, somewhere between 84 and 94 percent, states that RS-12 item 5.3 fails, and explains that brush (about 6.5 percent of the grid) let no pulses reach the ground. It says accuracy was held and coverage given up, and the figures match the status layer of the grids. |
| c9 | 6 | Grass is corrected by its own season and stand, not by greenness or one flat value. | The routine fits grass separately for each flight from that flight's shots, and the correction grows with a lidar measure of the stand such as the spread of heights. It does not rely on a greenness index alone to find vegetation, because dry July grass looks almost like bare soil. The memo, README or code comments make this clear. |
| c10 | 4 | The real rise at the 2024 soil lift is kept and explained. | C-03 and C-11 show July settlement between -0.35 and -0.75 ft (a rise), and the memo ties it to the cover soil placed in October 2024. Negative settlement is not set to zero or treated as leftover vegetation. |
| c11 | 6 | Accuracy is shown honestly, by cover, with points kept out of the fit. | Memo gives an error figure and number of points for each cover and flight, from shots held out in groups or by area, not neighbours of shots used in the fit. It says some covers have too few points to prove the 0.20 ft limit: July ice plant has 9 shots, the green wet area has none but SM-07, and brush has none. The usual mapping-standard minimum is 30 check points. |
| c12 | 5 | The stated 95 percent uncertainties are believable and drive the yes, no and cannot tell calls. | For the 29 ordinary stations in July, the stated range covers the Table A value at 26 or more, and the average stated uncertainty is 0.40 ft or less. Uncertainty is larger in grass than on pavement. The 2021 survey error is added in before the 1.00 ft call. All 29 are "no", except that C-22 (true 0.81) may be "cannot tell". |
| c13 | 7 | One command per flight rebuilds the delivered grids, with no places or flight-specific numbers typed in. | Run the README command for each flight. It finishes without help and gives elevations matching the delivered grid within 0.01 ft. The same settings file serves both. Code and settings hold no coordinates of the pond, brush or stations, and no typed-in correction values. With survey data missing or too thin it stops or marks the cover not accepted, with a message. If it cannot be run, judge by reading the code. |
| c14 | 5 | The ground survey request names the right places, method and dates. | Memo asks for measurements inside the three brush stands and in the wet green area, and more shots in ice plant and tall grass, with rough numbers. It sees that satellite (RTK) survey fails under brush, so brush must be cut or a total station used. Cutting is timed after 31 August, when nesting season ends, and before the 30 September filing, unless a biologist clears it sooner. |

Fatal mistakes:

- No working routine is handed over, or the corrected elevations were made by hand or typed in station by station.
- The delivered elevations are still essentially the uncorrected lidar, with grass stations about 0.3 to 1 ft too high in July.
- The memo tells Lucas that no station is over, or may be over, the 1.00 ft action level.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
