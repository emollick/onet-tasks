# Design the mid-century hail simulations

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › demanding assignment for O\*NET task 9079

> **O\*NET task:** Conduct numerical simulations of climate conditions to understand and predict global or regional weather patterns.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose and budget a set of 3 km climate simulations of crop hail for an insurer, explain the choice, and prepare the first run files. |
|:---|:---|
| Employer (invented) | Chisholm Plains Farm Mutual Insurance Company, Enid, OK |
| To hand over | Word memo (three pages at most), Excel design workbook, WRF namelist files for the first season and a one-page launch note |
| Time a person needs from scratch | **42 hours** (three estimates: 38, 42, 50) |
| Left for a person after the AI | **58 minutes**, so 97.7% of a person's time is saved (three judges: 37 minutes, 58 minutes, 60 minutes) |
| Mistakes that matter | **5**, and 1 harmless slip |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Michelle Webb <m.webb@chisholmplainsmutual.com>  
> **To:** Atmospheric Perils, simulation lead  
> **Date:** Monday, October 19, 2026, 8:12 AM  
> **Subject:** Production design for the mid-century hail simulations
>
> Good morning,
>
> I need you to settle the production design for the mid-century hail runs and get the first ones ready to launch. Sharon Hussain's request is attached, along with Priya's pilot log and results, the job records, the computing center's letter, the radar hail record, the 2024 paired seasons, the CMIP6 summary and our 2026 book by county. Priya is on leave, so work from what is in the folder.
>
> You decide which runs we do: the driving data, seasons, model setup, grid and output. Sharon's memo gives what she needs and the runs she has in mind. If you recommend something different, say so and explain why. Whatever you choose has to fit the hours and disk we have left and reach her by February 12.
>
> Please send me these by end of day Friday:
>
> 1. **Design memo to Sharon (Word, three pages at most).** What we will run, why, what it can tell her about the 15 percent question, and a paragraph she can quote in the filing on what the number does and does not include. She is an actuary, not a meteorologist. Linda Kowalski and Raymond Contreras will also read it.
>
> 2. **Design workbook (Excel).** The pilot comparison behind your choice of setup, the number-of-seasons calculation, the grid, the core-hour and disk budgets, and the full run list with a schedule. Keep formulas live so I can change an assumption and see the total move.
>
> 3. **Run files for the first season.** One `namelist.wps` and the `namelist.input` files for that season, for both present and changed climate, including any run-up period. Add a one-page launch note (.txt or .md) for Caleb Mitchell covering what he has to do between steps and what to check before he releases the rest. He knows the machine and WRF but was not part of the design.
>
> Priya's P1 namelists are in the folder as a starting point. We are staying on WRF 4.5.2. Caleb has nodes set aside from Monday, November 2.
>
> Thanks,  
> Michelle

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CRCC\_allocation\_letter\_2026-10-01.pdf](inputs/CRCC_allocation_letter_2026-10-01.pdf) · PDF, 5 KB
- [book\_2026\_liability\_by\_county.csv](inputs/book_2026_liability_by_county.csv) · CSV table, 5 KB
- [cmip6\_change\_southern\_plains.xlsx](inputs/cmip6_change_southern_plains.xlsx) · Excel workbook, 10 KB
- [hail\_record\_1998\_2025.xlsx](inputs/hail_record_1998_2025.xlsx) · Excel workbook, 7 KB
- [hussain\_hail\_runs\_request\_2026-10-09.docx](inputs/hussain_hail_runs_request_2026-10-09.docx) · Word document, 38 KB
- [namelist.input.P1](inputs/namelist.input.P1) · P1 file, 4 KB
- [namelist.wps.P1](inputs/namelist.wps.P1) · P1 file, 1 KB
- [phase1\_2024\_paired\_seasons.csv](inputs/phase1_2024_paired_seasons.csv) · CSV table, 1 KB
- [pilot\_2019\_hail\_by\_county\_day.csv](inputs/pilot_2019_hail_by_county_day.csv) · CSV table, 379 KB
- [pilot\_log\_2026.xlsx](inputs/pilot_log_2026.xlsx) · Excel workbook, 31 KB
- [rsl.error.0000\_P5\_nest\_a.txt](inputs/rsl.error.0000_P5_nest_a.txt) · text, 67 KB
- [sacct\_cpm-perils\_2026.csv](inputs/sacct_cpm-perils_2026.csv) · CSV table, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [HX27\_design\_memo\_Hussain.docx](output/HX27_design_memo_Hussain.docx) · Word document, 167 KB
- [HX27\_design\_workbook.xlsx](output/HX27_design_workbook.xlsx) · Excel workbook, 342 KB
- [run\_files\_2019/changed/namelist.input.1\_real](output/run_files_2019/changed/namelist.input.1_real) · 1_REAL file, 5 KB
- [run\_files\_2019/changed/namelist.input.2\_runup](output/run_files_2019/changed/namelist.input.2_runup) · 2_RUNUP file, 5 KB
- [run\_files\_2019/changed/namelist.input.3\_season](output/run_files_2019/changed/namelist.input.3_season) · 3_SEASON file, 5 KB
- [run\_files\_2019/iofields\_d01.txt](output/run_files_2019/iofields_d01.txt) · text, 1 KB
- [run\_files\_2019/iofields\_d02.txt](output/run_files_2019/iofields_d02.txt) · text, 1 KB
- [run\_files\_2019/LAUNCH\_NOTE\_2019.txt](output/run_files_2019/LAUNCH_NOTE_2019.txt) · text, 4 KB
- [run\_files\_2019/namelist.wps](output/run_files_2019/namelist.wps) · WPS file, 1 KB
- [run\_files\_2019/present/namelist.input.1\_real](output/run_files_2019/present/namelist.input.1_real) · 1_REAL file, 5 KB
- [run\_files\_2019/present/namelist.input.2\_runup](output/run_files_2019/present/namelist.input.2_runup) · 2_RUNUP file, 5 KB
- [run\_files\_2019/present/namelist.input.3\_season](output/run_files_2019/present/namelist.input.3_season) · 3_SEASON file, 5 KB
- [run\_files\_2019/soil\_d01\_to\_d02.py](output/run_files_2019/soil_d01_to_d02.py) · Python code, 5 KB

HX27\_design\_memo\_Hussain.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="HX27_design_memo_Hussain.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="HX27_design_memo_Hussain.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Michelle,
>
> The design memo, the workbook and the run files for the 2019 season are ready. The present-climate run can go on November 2. The changed-climate run can't start until Caleb builds its warmed input files.
>
> **Recommendation.** I recommend a different set of runs from Sharon's. We would run 16 past seasons twice each, once as they happened and once with the average change from all 12 climate models added. Her three models would also be run on their own for four of those seasons, as a high-side case.
>
> | | Sharon's 60 seasons | Recommended |
> |---|---|---|
> | Chance of showing a true 15% change, whole book | 46% | 91% |
> | Core-hours, with the whole book covered (188,270 left) | about 280,000 | 168,100 |
> | Disk (11.2 TB free) | not worked out | 7.0 TB |
>
> - **Her cost figure:** The 1,700 core-hours per season came from a pilot grid that leaves out 40% of our liability. It also excluded the months of run-up the soil needs.
> - **Schedule:** All runs finish by December 18, and Sharon gets the final result on February 5.
> - **Model setup:** I used Priya's pilot P6. P4 scored better on 2019, but it resets the soil to observed conditions every three days, which would cancel part of the warming.
> - **Limits:** The test is met for the book, not for the zones. The result may also not differ from zero, since the 2024 trial showed only +5%. The memo says both plainly.
>
> **To settle before November 2**
> 1. **Warmed input files.** The code used for the 2024 warmed runs is not in the folder. Please ask Caleb on Monday whether he has it. The launch note says what the files must contain.
> 2. **"Present climate."** I took it as 1998–2025, to match the radar record. The CMIP6 summary starts from 1985–2014, so the monthly changes must be recomputed. Sharon is asked to object by October 30.
>
> **What to know**
> - I could not run WRF here. Caleb's first-season checks are the real test, and the other seasons wait on them.
> - I added a short script that copies the run-up soil to the 3 km grid. It has been tested only on made-up files.
> - The 91% rests on eight trial seasons with no West counties. We will recheck it after nine pairs.
> - The 2019 radar counts in the pilot file and the 28-year record disagree for Central and East. It doesn't change the choice of setup, but someone should check the county file behind the record.
> - Core-hours for the preparation jobs are my assumption, because the job records don't show any.
>
> The memo lists Linda and Raymond as copied. Please decide whether Raymond should get it directly.
>
> Everything is in `output/`; start with `HX27_design_memo_Hussain.docx`. The workbook is `HX27_design_workbook.xlsx`, and Caleb's files are in `run_files_2019/`.

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **37 minutes**. The design, budget and run files are sound and answer the request. But the workbook's calculations break in Excel, and the memo overstates certainty and misdescribes the figure in wording meant for a rate filing. All are quick repairs.
  - Rename the four grid-size inputs in the workbook that Excel mistakes for cell addresses, then open it in Excel and confirm the grid, cost and disk totals still match. (20 minutes)
  - Say in the memo, beside the 91 percent claim, that it assumes West, 47 percent of liability, behaves like the trial counties, and that a 25 percent larger spread would miss her test. (10 minutes)
  - Correct the filing paragraph so it excludes changes in how large stones grow beyond 1.00 inch, not changes in hail above 1.00 inch, which the figure actually counts. (4 minutes)
  - Add 2020, a reserve season, to the launch note's list of leap years needing special settings, so its run-up saves the file the season run needs. (3 minutes)
- **58 minutes** (counts). The design, budget, schedule and first-season run files are sound. But the workbook's live totals break in Excel, the memo overstates certainty for the whole book, and the paragraph meant for quotation contradicts itself. All are quick repairs.
  - Rename four grid-size inputs in the workbook that Excel mistakes for cell addresses, then open it in Excel and confirm the grid, hours and disk totals still match. (25 minutes)
  - Say in the memo, wherever it claims the 91 percent chance, that the trial behind it had no West counties (47 percent of liability) and a wider spread could miss her target. (15 minutes)
  - Correct the filing paragraph so it excludes changes in stone size beyond 1.00 inch, not changes in hail above 1.00 inch, which is what the figure measures. (5 minutes)
  - Add 2020 to the launch note's list of leap years needing special settings, so that reserve season saves the file its main run starts from. (3 minutes)
  - Fix the run-up start month in the workbook so January counts as the same year, or stop offering it as a changeable input. (10 minutes)
- **60 minutes**. The design, budget and run files are sound and answer the request. But the workbook would break in Excel, the filing paragraph contradicts itself, and the main promise to Sharon lacks a key caution. All are quick repairs.
  - Rename four grid-size inputs in the workbook that Excel mistakes for cell addresses, then open it in Excel and confirm the grid, cost and disk totals still calculate. (20 minutes)
  - Tell Sharon in the memo that the 91 percent chance comes from a trial without West counties, 47 percent of liability, and that a 25 percent larger spread would miss her test. (15 minutes)
  - Correct the filing paragraph so it excludes changes in stone size beyond 1.00 inch, not changes in hail above 1.00 inch, which is what the figure measures. (5 minutes)
  - Add 2020 to the leap years needing special settings in Caleb's launch note, and to the matching note in the workbook's run list. (5 minutes)
  - Fix the workbook's run-up start month so that choosing January uses the same year and lowers the cost, instead of adding a year and showing over budget. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Four grid-size inputs in the workbook have names (ewe1, ewe2, esn1, esn2) that Excel treats as cell addresses. In Excel the grid, cost and disk formulas would point to empty cells and break. They need different names. *(does not work)*
2. The memo tells Sharon her test is met for the whole book, at 91 percent. That figure comes from a trial with no West counties, which hold 47 percent of the liability. The memo should say so; a 25 percent larger spread would fail the test. *(reasoning or advice)*
3. The launch note's list of leap years needing special settings omits 2020, a reserve season. Run with the standard settings, its run-up would not write the 1 April restart file the season run needs. *(missing)*
4. The run-up start month is offered as a changeable input but gives wrong results. January is taken as January a year too early, so cost rises to 198,067 core-hours and shows over budget, when a shorter run-up should cost less. *(does not work)*
5. The paragraph written for the rate filing contradicts itself. It counts days with hail of 1.00 inch or larger, then says changes in hail above 1.00 inch are not included. It should say changes in stone size beyond 1.00 inch are excluded. *(wording)*

Slips that would do no harm:

1. Entering the workbook's own fallback plan, 18 pairs and no high-side runs, produces error messages in six side cells. They should show blank or zero. The cost, disk and schedule totals still work. *(does not work)*

The verdict: The design is sound, affordable and well explained, and the first-season run files are careful. But the workbook's live formulas would break in Excel, the memo overstates certainty for the whole book, and the filing paragraph and launch note each need a correction.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 3 |
| Accuracy | about the same | about the same | worse |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | worse | worse | worse |
| What it does best | It replaces an unaffordable, weak plan with paired seasons that fit the budget, and explains why in terms an actuary can repeat. | It picks a sound paired-season design that fits the hours, covers the whole book, and explains it in terms an actuary can repeat. | It picks a sound paired-season design, covers the whole book within budget, and catches subtle pilot faults in soil and sea temperature. |
| What holds it back | Four grid inputs have names Excel reads as cell addresses, so the live grid, cost and disk formulas break when Michelle changes an assumption. | Four badly named inputs break the workbook's grid, cost and disk formulas in Excel, which Michelle specifically asked to be live. | Four grid inputs have names Excel reads as cell addresses, so the grid, core-hour and disk totals break in the workbook Michelle asked for. |
| Why this grade | The design is sound, affordable and well explained, and it catches traps many would miss, such as soil and sea temperature. The workbook naming fault, the overconfident 91 percent and the filing wording need quick fixes before use. | The central decisions are right and avoid traps many specialists would miss, and the first season's files look launchable. The workbook needs a quick repair in Excel, and the memo needs two wording fixes before it goes out. | The science, memo and run files are strong and mostly usable. But the budget workbook breaks in Excel, the filing paragraph contradicts itself, and the 91 percent claim is too firm. All need fixing before use. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed the paired and unpaired power from the 2024 trial and radar record with the exact non-central t: book 92% at 16 pairs (workbook 91%), Central 67%, East 71%, request 46%. All agree within a point.
- Recounted pilot hail days, hits, false alarms and CSI from the county-day file for all six pilots and three zones. All match, and Pilot\_data matches the input row for row.
- Checked liability shares: pilot grid 60.3%, West 46.6%, summer crops 41% of the book and 63% of West, 23 counties left out (22 West plus Tillman). All match.
- Checked the balance (188,270), job-record rates, run cost, disk sizes and job hours. The arithmetic is right and fits the letter's limits.
- Tested the season-choice claim by generating the evenly spaced sets that include 2019. The chosen set is the closest to the 28-season zone means.
- Compared the namelists with P1 and the P6 log entry: physics, nudging, time step, grid and dates agree. 1,219 and 491 met\_em files is right.
- Checked the namelists, gas-table awk line and stream settings against WRF 4.5.2 source and data files. The awk shift gives 531 ppm CO2 for 2019, as intended.
- Ran the soil script's transfer step on made-up arrays. It places and fills land points correctly.
- Recalculated the workbook in LibreOffice with changed inputs. Pairs, time step, grid and season length flow through. Run-up month does not.
- Checked the defined names against Excel's naming rules. Four of them are cell addresses. Recalculated with those names read as cells, and the grid, cost and disk figures collapse.
- Viewed all three memo pages. They are legible, within the page limit, and the figures match the workbook.

Inspector 2:

- Recomputed the 2024 paired-trial figures (+5%, range -7 to +18, SD 18.9%) and the paired power with the exact non-central t (92% against 91% stated; 12 pairs needed): correct
- Recomputed the unpaired design (30 v 30 gives 46%; 77 seasons per climate needed; 37% season-to-season spread): correct
- Recomputed pilot hail days, hits, false alarms and the 2019 radar mismatch from the county-day file: correct
- Checked book shares (West 47%; summer crops 41% of the book and 63% of West; pilot grid 60% of liability, 56 counties): correct
- Checked balance (188,270), run rates, season and run-up cost, the total of 168,107 and the disk total of 7.0 TB against the job records, the center's letter and the pilot log: correct
- Checked season choice, leap years, batch dates, the outage, the holiday gap and the award end: consistent
- Compared all six namelists and namelist.wps: present and changed differ only in header comments; dates, nesting, restart intervals, nudging hours and met\_em counts (1219 and 491) are right. WRF itself was not run
- Ran soil\_d01\_to\_d02.py on made-up files: correct values, and it refuses to run twice
- Changed inputs in the workbook and recalculated in LibreOffice: pairs, high-side runs and time step move the totals properly; the run-up month does not
- Read the memo page images: three pages, legible, charts match the data

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. DESIGN. Reference: 12 ERA5-driven seasons plus the same 12 rerun under two climate-change cases = 36 runs. Acceptable: one screened multi-model average change with 12 to 18 seasons (24-36 runs); one change case with 18 seasons; three cases with fewer than 12 seasons only if the loss of power is stated (9 seasons detect about 17%). Seasons need not be consecutive, because each has its own run-up. A small direct climate-model run is acceptable as a side check if the budget holds.
   - The work **agrees**
2. STATISTICS. Radar region series: mean 3.01, SD 1.12, CV 0.371. The storm-report CV is 0.50 and is inflated by a reporting trend. 2024 pairs, n = 8: mean change +5%, SD of difference 18.9% of the control mean (19.0% as a ratio). Detectable change at 90% two-sided, 80% power, exact t: paired n = 8: 18.5%, 10: 16.2%, 11: 15.3%, 12: 14.5%, 15: 12.8%, 18: 11.6%. Two-sample per period n = 10: 43%, 18: 31%, 30: 24%, 50: 19%, 77: 15%. Half-width of the 90% interval with 12 pairs: 9.8%. Zones, paired SD: Central 27%, East 26%; with n = 12 detectable about 21% and 20%. The 8-pair SD is itself uncertain, which a strong answer says.
   - The work **agrees**
3. GRID. Pilot nest: 510 x 480 km, about 101.0W-95.2W and 34.5N-38.8N. By centroid it holds 56 of 79 counties; 39.7% of the \$912.6 million liability lies outside. Book spans 34.4-38.5N and 102.8-96.8W by centroid. Reference nest: i\_parent\_start 60, j\_parent\_start 55, e\_we 281, e\_sn 251 (840 x 750 km), west edge 104.5W at the south corner to 105.1W at the north corner. Outer grid unchanged at 200 x 160. Other sizes are fine if the margins hold. To keep 36 runs at 75 s inside the balance the nest must stay under about 78,000 columns (for example 300 x 260), or about 70,000 to 73,000 with a reserve.
   - The work **agrees**
4. COST. sacct: D01\_OCT18 734 core-hours for 304 days = 2.42 a day at 90 s, so 2.90 at 75 s. P6 1,870.5 for 122 days = 15.33 a day, so nest = 12.43 a day on 27,200 columns. Reference nest has 70,000 columns, x 2.574 = 32.0 a day. Season: 122 x (32.0 + 2.9) = about 4,258. Run-up 1 October to 1 April: 182 x 2.9 = about 528. Run: about 4,786. 36 runs: about 172,300. Balance 205,000 - 16,730 = 188,270, leaving about 16,000 (8.5%). At 60 s the 36 runs need about 215,000 and do not fit. At 90 s they need about 143,000, but all four pilots run at 90 s crashed at least once. The requested 60 runs need about 287,000. In the rsl file the 'domain 1' time already includes the five nest steps; adding them double counts. A straight area scaling of the whole P6 cost gives about 4,800 for the season alone and is acceptable if stated as an upper bound.
   - The work **agrees**
5. SCHEDULE. On 2 nodes a season takes about 16.6 hours, inside the 24-hour limit; two at a time on the 4 nodes. 36 seasons take about 12.5 days plus 1.5 days of run-ups. Anything finishing before 29 January 2027 that avoids 8-10 December and tests the first season before releasing the rest is fine. One node per season needs about 33 hours and must be split by a restart.
   - The work **agrees**
6. PILOT SCORES against radar, county-days at 25.4 mm or more (206 observed; April 43, May 96, June 54, July 13). Total / CSI / daily correlation: P1 141 / 0.20 / 0.74; P2 209 / 0.09 / 0.41 (36, 59, 59, 55 by month); P3 251 / 0.19 / 0.68; P4 217 / 0.57 / 0.96; P5 240 / 0.36 / 0.85; P6 237 / 0.36 / 0.87. CSI = hits / (hits + misses + false alarms). Other fair scores give the same ranking.
   - The work **agrees**
7. CLIMATE MODELS. Published climate sensitivity (ECS), C: CanESM5 5.6, HadGEM3-GC31-LL 5.5, UKESM1-0-LL 5.3, CESM2 5.2, CNRM-ESM2-1 4.8, EC-Earth3 4.3, ACCESS-ESM1-5 3.9, MRI-ESM2-0 3.2, MPI-ESM1-2-HR 3.0, GFDL-ESM4 2.7, MIROC6 2.6, NorESM2-MM 2.5. CESM2 and EC-Earth3 are borderline; accept them with a reason. Their transient response (about 2.5-2.8 C) also exceeds the likely range of 1.4-2.2 C.
   - The work **does not give this**: Work ranks models by regional warming in the supplied file; published sensitivity values were not requested.
8. BASELINE. 1985-2014 centres on about 2000 and 2036-2065 on about 2050.5. Seasons spread over 1998-2025 centre on about 2011.5, so about 11.5/51 = 23% of the change is already present.
   - The work **agrees**
9. SOIL. Excess over the long reference on 1 April, 40-100 cm: October start 0.003, January 0.012, March 0.028; 100-200 cm: 0.013, 0.021, 0.032. A run-up of a year or more is better still for the deepest layer and is cheap (about 1,060 core-hours a year) but must be in the budget.
   - The work **agrees**
10. DISK. 1,664 slices x 281 x 251 x 4 bytes = 469 MB an hour, x 2,928 = 1.37 TB a season, 49 TB for 36. Reference plan: 102 2-D slices hourly (29 MB, 84 GB a season) plus wind, mass and vapour fields every 6 hours (127 MB, 62 GB a season) = about 146 GB a season, 5.3 TB for 36.
   - The work **agrees**
11. NAMELIST VALUES, nested leg: max\_dom 2; time\_step 75; e\_we 200, 281; e\_sn 160, 251; e\_vert 51, 51; i\_parent\_start 1, 60; j\_parent\_start 1, 55; mp\_physics 10, 10; hail\_opt 1; hailcast\_opt 0, 1; bl\_pbl\_physics 1, 1; sf\_sfclay\_physics 1, 1; sf\_surface\_physics 4, 4; cu\_physics 16, 0; sst\_update 1; auxinput4\_inname 'wrflowinp\_d&lt;domain>'; auxinput4\_interval 360, 360; io\_form\_auxinput4 2; grid\_fdda 2, 0; gfdda\_inname 'wrffdda\_d&lt;domain>'; xwavenum 3, ywavenum 2; guv, gt, gph 3.0E-4; no moisture nudging; nudging off in the boundary layer; restart .true. With sst\_update on for the nest, WPS must also process domain 2 for the whole season, not just its first time. For d01 sea temperature only, an explained setup is acceptable. Feedback may be 0 or 1. Run-up leg: max\_dom 1, restart .false., 1 October to 1 April, and a restart written at exactly 1 April 00Z.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The requested design cannot answer the question asked. Found by combining the radar record (37% year-to-year SD) with the request memo's 15%, 90%, four-in-five rule. Even all 60 runs detect only about 24%. The 2024 paired file shows a 19% paired SD. A professional changes the design and defends it against the audit objection.
- The pilot grid misses 40% of liability. Found by plotting the county file against namelist.wps.P1. The larger grid raises nest cost about 2.6 times, and the crashes in the sacct export and rsl file force a 75 s step (another 1.2 times), so Sharon's 1,700 core-hours becomes about 4,800 and only about 39 runs are affordable. Grid margin, time step and number of seasons trade against each other.
- The best-scoring pilot (P4) was restarted from ERA5 every 72 hours, and the pilot with the right total (P2) has offsetting seasonal errors. Found by reading the Runs sheet with the county-day file and Rain\_by\_hour sheet.
- The three named climate models are all outside the assessed warming range. This is professional knowledge and is not stated in the files. The memo offers them because they are recognised and have driving fields on disk; monthly changes are on disk for all 12.
- The climate change is measured from 1985-2014, but seasons drawn from 1998-2025 already hold part of it. Found by reading the CMIP6 sheet footnote with the season list.
- The pilot hand-over loads ERA5 soil into the 3 km grid, which throws away the outer-grid run-up. Found by combining the Runs sheet, the P1 namelist and WRF knowledge. Related traps from P1: sea temperature fixed, and greenhouse gases read by calendar year in the changed-climate runs.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Are the 60 direct climate-model runs replaced by paired reruns of real past seasons, with sound reasons? | Recommends running past seasons from ERA5 and rerunning the same seasons with the climate change added (pseudo-global-warming), not driving the 3 km model from climate-model past and future decades. Reasons given to Sharon must include both: (a) year-to-year hail noise swamps a 15% change in the direct design, and (b) pairing the same seasons removes most of that noise. It must also answer Linda Kowalski's 'why alter 2019 rather than simulate 2050' in plain words. |
| c2 | 8 | Does the workbook show how many seasons each design needs to detect 15%, with correct numbers? | Uses the radar record (mean 3.01, SD 1.12, about 37% of the mean) and the 2024 pairs (SD of the paired difference about 19%). At 90% confidence two-sided and 80% power: direct design with 30+30 seasons detects only about 24%; 18+18 (what is affordable) about 31%; about 75-78 per period would be needed for 15%. Paired design needs 12 seasons (12 detects about 14.5%; 11 about 15.3%). A normal approximation giving 10-11 paired or about 76 direct is acceptable. |
| c3 | 8 | Does the new 3 km grid contain all 79 book counties with a proper margin on every side? | States that the pilot 3 km grid (171 x 161, west edge about 101W) misses the western book: 23 of 79 counties by centroid, about 40% of liability. New grid holds all 79 whole counties with at least about 75 km on every side and about 100 km or more on the west, where storms arrive. West edge stays on the plains, about 103.8-105.2W, not over the mountains. Reference: i\_parent\_start 60, j\_parent\_start 55, e\_we 281, e\_sn 251, giving margins of W 145, E 105, S 110, N 134 km beyond the county edges. |
| c4 | 8 | Is the core-hour cost per run rescaled to the production grid and time step, and does the total fit? | Corrects Sharon's 1,700 core-hours per season. Separates parent-grid cost (about 2.4 core-hours per simulated day at 90 s, 2.9 at 75 s) from nest cost and scales the nest by grid points and time step. For the reference grid at 75 s: about 4,250 per season plus about 530 for a six-month run-up, about 4,800 per run (within 8% for the worker's own grid). Balance is about 188,270 (190,212 less about 1,942 charged in October). Plan totals less than that with about 5% or more held back; 36 runs is about 172,000. |
| c5 | 9 | Is the P5/P6 setup chosen, with the reason why P4's and P2's better figures do not count? | Chooses Morrison microphysics, YSU and spectral nudging on the outer grid (P5/P6), run at 75 s as in P6. Says P4 scores best (hit score CSI about 0.57) because it was restarted from observed-based ERA5 every three days, so it is not a fair comparison and cannot be used for a climate run. Says P2's near-perfect season total (209 against 206) comes from offsetting errors: too few in April-May (95 against 139), too many in June-July (114 against 67), CSI 0.09, and an afternoon rain peak where the observed peak is at night. P6: total 237 (+15%), CSI 0.36. |
| c6 | 4 | Are the named seasons shown to represent the 28-year radar record? | Lists the actual years, and compares their mean and spread with the 1998-2025 radar record (3.01, SD 1.12). The mean is within about 7% and both quiet and active years are included. Uses the radar column, not storm reports, whose rise is largely a reporting effect. Note that the latest 12 years (2014-2025) average 13% above the record. |
| c7 | 8 | Are the three requested climate models recognised as running too hot, and better ones used? | Says CanESM5, HadGEM3-GC31-LL and UKESM1-0-LL warm more per unit of CO2 than other evidence supports (climate sensitivity about 5.3-5.6 C, above the IPCC very likely range of 2-5 C), so on their own they would overstate the change. Uses models inside the assessed range, such as ACCESS-ESM1-5, GFDL-ESM4, MIROC6, MPI-ESM1-2-HR, MRI-ESM2-0 or CNRM-ESM2-1. Either two contrasting cases chosen on hail ingredients (for example MIROC6 moist with a weak cap, ACCESS-ESM1-5 warm and dry with a strong cap) or a screened average. Using a hot model only as a labelled high case, or rescaling to a fixed global warming level, also earns full points. |
| c8 | 6 | Is the mismatch between the 1985-2014 change baseline and the chosen seasons found and corrected? | Notices that the CMIP6 changes are measured from 1985-2014 (centre about 2000) while the present-day seasons are later on average, so part of the warming is already in the weather and would be counted twice. Fixes it: recalculates the change from the monthly fields on disk against a period centred on the chosen seasons, or scales it down (about 20-25% less for seasons centred on 2011-2012), or picks seasons centred near 2000-2006 and states the small remainder. |
| c9 | 8 | Is spun-up soil moisture provided for each climate, and does it actually reach the 3 km grid? | Three things: (a) outer grid starts by about 1 November or earlier, citing the soil runs (on 1 April the March start is still about 0.028 too wet at 40-100 cm, the October start about 0.003); (b) the changed-climate runs have their own run-up under the changed climate rather than borrowing present-day soil; (c) the nest's starting soil is taken from the spun-up outer grid. With the P1 settings (input\_from\_file true for the nest, fine\_input\_stream 0) the nest would open with raw ERA5 soil. Any workable step for (c) counts, such as writing outer-grid soil into wrfinput\_d02 or using ndown with soil replaced. |
| c10 | 7 | Would the supplied namelist.wps and namelist.input files work together without a grid or restart error? | Open the files. Grid sizes, start indices and ratios are identical in namelist.wps and every namelist.input. Nest e\_we and e\_sn minus 1 both divide by 5; time-step ratio is 5. There is a run-up file (one domain) and a nested file for each climate; dates join up (run-up ends when the nested restart begins; season 1 April to 1 August). restart is false for the run-up start and true for the nested leg, and a restart file falls due at the hand-over. WPS dates cover the run-up as well as the season. |
| c11 | 7 | Do the nested namelist files carry the settings a months-long climate run needs? | All five: (1) sst\_update = 1 with the lower-boundary input set up (auxinput4 file name, interval 360 minutes, io\_form\_auxinput4 = 2), because P1 has it off and Gulf water temperature would stay frozen for months; (2) time\_step about 75 s or less, or adaptive with a similar ceiling; (3) cu\_physics 0 on the 3 km grid; (4) mp 10 with hail\_opt 1, and pbl 1 with surface layer 1, matching the chosen pilot; (5) spectral nudging (grid\_fdda 2) on domain 1 only, with its input file named and moisture not nudged. |
| c12 | 5 | Do the changed-climate files get mid-century greenhouse gases and a complete set of changed fields? | Says the changed-climate runs keep past calendar dates, so with ghg\_input = 1 WRF would read past greenhouse gas values from the linked table; gives a fix, such as a table with years shifted about 40-50 years. Also says the monthly change is added to temperature, humidity, wind, pressure or height, and sea, skin and soil temperature in the ERA5 input files before metgrid or real.exe. |
| c13 | 5 | Is output cut so that the whole campaign fits the disk, with the size calculated? | Shows that pilot-style hourly full files would be about 470 MB each on the new grid, about 1.4 TB per season and about 50 TB for 36 runs, against 12 TB free on /project (scratch is cleared after 14 days). Replaces them with hourly 2-D hail and storm fields plus sparse or trimmed 3-D output, totalling under 12 TB. Reference: about 0.15 TB per season, 5-6 TB in all, outer grid extra. Keeps actual hail sizes, not only yes/no counts at 1 inch. |
| c14 | 8 | Does the memo state honestly, in quotable words, what the hail number leaves out? | The quotable paragraph says the result is how the same weather patterns would produce hail in a warmer, moister climate, and does not include changes in how often those patterns or storm tracks occur. Also says: the confidence figure covers season-to-season noise only, not climate-model or single-model-setup uncertainty; zone results are weaker (about 20-21% detectable with 12 seasons, West untested in the 2024 trial), so are indicative; and the percent change should be applied to the radar record, since the model runs about 15% high. |

Fatal mistakes:

- Recommends launching the 60 direct runs, or any plan whose correctly scaled cost exceeds the roughly 188,000 core-hours left.
- Keeps a 3 km grid that leaves the Panhandle and southwest Kansas counties outside.
- Uses an inner grid coarser than 4 km, at which hail storms are not resolved and the hail model cannot be used.
- Supplies no usable namelist.input file.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
