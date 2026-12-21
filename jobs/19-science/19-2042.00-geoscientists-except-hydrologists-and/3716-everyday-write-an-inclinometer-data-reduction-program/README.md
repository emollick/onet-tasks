# Write an inclinometer data reduction program

[All jobs](../../../README.md) › [Science](../../README.md) › [Geoscientists, Except Hydrologists and Geographers](../README.md) › everyday assignment for O\*NET task 3716

> **O\*NET task:** Develop applied software for the analysis and interpretation of geological data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a Python program that turns a railway's slope inclinometer readings into displacement tables, movement rates and charts, and run it on the February 2026 readings. |
|:---|:---|
| Employer (invented) | Pacific Continental Railway, Geotechnical Services, Spokane, WA |
| To hand over | Python program, with the Excel workbook and PDF charts it produces |
| Time a person needs from scratch | **20 hours** (three estimates: 18, 20, 22) |
| Left for a person after the AI | **60 minutes**, so 95% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 45 minutes, 60 minutes, 60 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order GS-26-0217**  
> **Opened:** Monday, February 9, 2026  
> **Requested by:** Nancy Watkins, Manager, Geotechnical Services, Spokane (nwatkins@pacificcontinentalrwy.com)  
> **Subject:** Inclinometer reduction program, Kootenai Subdivision  
> **Needed by:** Thursday, February 19
>
> Hello, and thank you for taking this one on. Harold has been reducing our inclinometer readings by hand, one survey at a time, and with four active casings he can't keep up. I'd love to give him and Danielle a program that does the job.
>
> Please write it in Python. It should read the readout exports and the casing register, reduce every survey the way GS-114 sets out, and write the workbook and the PDF charts described in section 7. Danielle and Harold will run it from the command line each time Betty brings in new readings. Each new export carries all the surveys to date, so they should be able to point the program at a folder of fresh exports and run it without touching the code. Their PCs have Python 3.11 with numpy, pandas, openpyxl and matplotlib, and nothing else can be installed. Neither of them is a programmer, so if a file can't be read or a casing isn't in the register, please have it say so in plain words.
>
> Harold's hand reduction of SCB-1 for October 14 is attached. He checked it carefully, so your numbers should match his to 0.001 in.
>
> Please send back:
>
> 1. The program (.py), with short instructions for running it at the top of the file.
> 2. The workbook (.xlsx) and charts (.pdf) it produces from the attached exports, which run through last week's readings. Stephanie Gordon in Division Engineering will use these on her slope call on Friday the 20th, so they should be ready to hand to her as they are.
>
> Attached: four exports (SCB-1, SCB-2, SCB-3, RC-1), the casing register, GS-114 Rev. 3 and Harold's hand reduction.
>
> With thanks, as always,  
> Nancy

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Casing\_Register.xlsx](inputs/Casing_Register.xlsx) · Excel workbook, 7 KB
- [GS-114\_Inclinometer\_Data\_Reduction.docx](inputs/GS-114_Inclinometer_Data_Reduction.docx) · Word document, 39 KB
- [RC-1\_export\_20260206.csv](inputs/RC-1_export_20260206.csv) · CSV table, 8 KB
- [SCB-1\_2025-10-14\_hand\_reduction.xlsx](inputs/SCB-1_2025-10-14_hand_reduction.xlsx) · Excel workbook, 15 KB
- [SCB-1\_export\_20260206.csv](inputs/SCB-1_export_20260206.csv) · CSV table, 11 KB
- [SCB-2\_export\_20260206.csv](inputs/SCB-2_export_20260206.csv) · CSV table, 13 KB
- [SCB-3\_export\_20260206.csv](inputs/SCB-3_export_20260206.csv) · CSV table, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Inclinometer\_Charts\_2026-02-05.pdf](output/Inclinometer_Charts_2026-02-05.pdf) · PDF, 123 KB
- [inclinometer\_reduction.py](output/inclinometer_reduction.py) · Python code, 54 KB
- [Inclinometer\_Results\_2026-02-05.xlsx](output/Inclinometer_Results_2026-02-05.xlsx) · Excel workbook, 86 KB

Inclinometer\_Charts\_2026-02-05.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Inclinometer_Charts_2026-02-05.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Inclinometer_Charts_2026-02-05.pdf, page 2" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="Inclinometer_Charts_2026-02-05.pdf, page 3" width="300"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="Inclinometer_Charts_2026-02-05.pdf, page 4" width="300"></a>

Covering note. The graders had it too.

> Nancy,
>
> The program, workbook and charts are ready. SCB-2 has moved up to Action, and you'll want to know that before Stephanie's call on the 20th.
>
> | Casing | Level | Fastest zone (ft below ground) | Zone displacement | Rate |
> |---|---|---|---|---|
> | SCB-2 | **Action** | 61.2–69.2 | 1.658 in toward 195° | 1.57 in/yr |
> | SCB-1 | Watch | 49.8–55.8 | 1.223 in toward 217° | 0.71 in/yr |
> | RC-1 | Routine | 13.9–17.9 | 0.216 in toward 163° | 0.19 in/yr |
> | SCB-3 | Routine | none | – | – |
>
> **SCB-2**
> - **Change:** the rate in this zone was 0.70 in/yr over the interval before, which is Watch.
> - **The reading behind it:** the new rate rests on the February 3 survey, taken at 18°F with a short warmup. The anchor zone showed a 14.6-unit shift on A, and the program removed it as GS-114 requires. Without the correction the rate would be about 2.0 in/yr, so it is Action either way.
> - **Next reading:** two weeks from February 3 is the 17th. A properly warmed-up reading then would confirm the rate before the call. Action also calls for a site visit and notice to Division Engineering.
> - **Which figure to quote:** use the zone displacement, not the top-of-casing figure. The zone moved 0.24 in since December, but the top of casing shows only 0.12 in. The bias correction looks slightly too strong higher in the hole.
>
> **Also useful for the call**
> - **Last spring:** SCB-1 and SCB-2 both ran at 2.2 to 2.8 in/yr from mid-March to early June 2025.
> - **RC-1:** its figures start from the June 2025 re-initialization. The earlier set reached 0.311 in at top of casing and is noted but not added.
> - **SCB-3:** most of its 0.203 in at top of casing is at or near the ground surface, which GS-114 excludes from zones.
>
> **Checks:** SCB-1 for October 14 matches Harold's sheet at all 47 depths with no difference. I tested the program with damaged, missing, duplicate and unregistered files, and it names the problem in plain words. I ran it on Python 3.13 under Linux and only checked the code for compatibility with 3.11, so have Danielle or Harold do one trial run on their own PC.
>
> **My choices where GS-114 is silent**
> - If a casing has two surveys on one day, the later one is used and the program says so.
> - If an active casing can't be reduced, the Summary says "Not reduced" rather than leaving it out.
> - I added the rate from one interval earlier to the zone table.
>
> Files are in output/:
> - inclinometer_reduction.py
> - Inclinometer_Results_2026-02-05.xlsx
> - Inclinometer_Charts_2026-02-05.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 60 minutes | 1 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The program runs, matches Harold's hand figures exactly, and an independent recalculation gave the same movements, rates and alert levels. Bad files get plain-word messages, and the workbook and charts are clear enough to hand over.
- **Nothing** (counts). The program runs cleanly, matches Harold's hand figures exactly, follows the written procedure, and explains bad files in plain words. An independent recalculation of all displacements agreed, and the charts and workbook are ready to hand over.
- **Nothing**. The program runs, matches Harold's hand figures exactly, and agrees with an independent recalculation of every survey. Workbook and charts follow the procedure, show the cold-weather correction, and can go to Stephanie as they are.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The program runs cleanly, matches the hand calculation exactly, and follows the written procedure for every survey. The workbook and charts are correct, clearly flag the fast-moving hole, and can be handed over as they are; no mistakes were found.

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
| What it does best | Every procedure rule is applied correctly, it matches Harold's hand reduction exactly, and bad files are reported in plain words. | It follows the written procedure exactly, matches Harold's hand reduction at every depth, and correctly handles the probe bias shift, re-shot readings and extended casing. | Every procedure trap is handled correctly, and results match the hand reduction exactly, including the bias shift, re-shot depths and the extended casing's new baseline. |
| What holds it back | The SCB-2 Action rating rests on a bias-corrected, short-warmup survey, and the summary notes this without advising a confirming re-read. | Nothing tells Nancy the hand-reduction check was done, and the wide Summary sheet prints in very small type. | The Action result's doubled rate rests on a cold-weather, bias-corrected survey, yet the summary only notes this rather than advising a confirming re-read. |
| Why this grade | The program runs first time, matches the checked hand calculation at all 47 depths, and handles re-shots, sediment, the instrument shift and the extended casing. Charts and workbook can go straight to the engineer. | The program ran first time, matched the hand-checked figures exactly and explained bad files in plain words. The charts and workbook clearly show which slope needs action and can go straight to Division Engineering. | I reran the program and independently recomputed the key figures; all matched. Bad files and unregistered casings get plain-English messages, and the charts and workbook are clean enough to hand straight to the division engineer. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The numbers match Harold's sheet and my own recalculation, the program runs cleanly, and the workbook and charts are ready for Stephanie. The crowded date list only appears months from now and changes no result.
- **Nothing** (the middle answer). The program runs, matches Harold's hand figures exactly and follows the procedure. The workbook and charts are ready for Friday's call. The crowded date list appears only months from now and changes no results.
- **Nothing**. The program runs, reproduces the submitted workbook, agrees with Harold's sheet at the depths I compared, and follows the procedure. The charts are clean for Friday's call. The crowded date list is cosmetic, months away and changes no figures.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **45 minutes**. Make the chart page size its date list and footnotes to the number of surveys, moving overflow to another page, then test with many more surveys and rerun the charts.
- **60 minutes** (counts). Make the chart page size its date list and footnotes to fit the number of surveys, moving overflow to another page, then test with many more surveys and regenerate the charts.
- **60 minutes**. Make the chart page size its date list and footnotes to the number of surveys, then test with made-up files of 16 to 40 surveys and reprint the charts.

### Confirmed mistakes

Mistakes that matter:

1. The program gives the chart's list of survey dates a fixed space. From 16 surveys, dates print over the heading below, and long footnotes can run off the page. SCB-2, now read every two weeks, gets there around late April 2026. *(layout or craft)*

The verdict: The program follows the written procedure, matches the hand calculation exactly, and correctly raises SCB-2 to Action. This week's workbook and charts are ready to use, but chart pages will start to overprint once a casing reaches 16 surveys.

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
| What it does best | It follows the written procedure closely, matches Harold's hand check, and clearly flags that SCB-2 has moved to Action and why. | It matches the hand reduction exactly at all 47 depths and correctly flags SCB-2 as Action, explaining how far the cold-weather reading can be trusted. | Every zone, rate and response level is correct under the standard, and the message explains how far to trust SCB-2's new Action rating. |
| What holds it back | Chart layout does not adapt to many surveys, so SCB-2's date list will overprint a heading from about late April. | The chart's date list has fixed space, so from 16 surveys dates overprint the heading below and long footnotes run off the page. | The chart's date list has fixed space, so once a casing reaches 16 surveys, dates overprint the heading; SCB-2 gets there this spring. |
| Why this grade | The program runs, its numbers match the hand check, and the workbook and charts are ready to hand over. The message warns about the faster-moving slope. The one confirmed fault is a cosmetic chart overlap months away. | The program runs, follows the procedure, matches the checked hand calculation and explains file problems plainly. The workbook and charts are ready for Friday's call. The crowded date list is cosmetic and only appears months later. | My own recalculation matched its zones, rates and top-of-casing figures. The program runs simply and explains bad files plainly. This week's workbook and charts are ready to hand over; the chart crowding comes later and is easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Wrote my own GS-114 reduction from the raw exports, before comparing. Zone limits, elevations, displacements, azimuths, rates, levels, TOC totals, checksum means and SDs, and anchor means all agree with the workbook.
- SCB-1 for 2025-10-14 against Harold's sheet: 47 of 47 depths match, maximum difference 0.
- R lines at 38 ft (SCB-1) and 70 ft (SCB-2) are used correctly. SCB-3 sediment survey is reduced from 70 ft and noted. RC-1 is split into two sets with the right stickup and anchor depth.
- SCB-2 bias shift of +14.56 units on A is applied correctly. Without it the rate is about 2.0 in/yr, as the message says.
- Message figures (0.24 in vs 0.12 in since December, 2.2 to 2.8 in/yr last spring, 0.311 in for RC-1 set 1, correction slightly strong higher in the hole) all hold up.
- Re-ran the program on the supplied inputs: the workbook matches the submitted one cell for cell. It also runs cleanly on Python 3.11.
- Tried truncated, incomplete-row, empty, binary, UTF-16, missing, duplicate and unregistered exports, missing and unreadable registers, and Excel-style dates. Each gave a plain-words message or a correct result.
- Viewed all four submitted chart pages: required panels, rock line, zone shading, titles and levels are present, legible and match the workbook.
- Ran the charts with more surveys in SCB-2: 15 surveys is clean; at 16 or more the legend overprints the lower chart.

Inspector 2:

- Wrote my own reduction from GS-114, the register and the four exports: all 1,664 rows of incremental and cumulative A and B in the Displacements sheet agree (largest difference 3e-9 in).
- SCB-1 for 2025-10-14 against Harold's hand reduction: all 47 depths agree, with zero difference on incremental and cumulative A and B.
- Zones, limits in BGS and elevation, vector displacement, azimuth, rates and response levels: all match my values (SCB-1 0.71 Watch, SCB-2 1.57 Action, SCB-3 no zone Routine, RC-1 0.19 Routine).
- Survey QA: checksum means, standard deviations, listed depths (SCB-3 2025-08-13 on B), anchor means and the single +14.56 correction (SCB-2 2026-02-03 on A) all match.
- Re-shot readings (SCB-1 38 ft, SCB-2 70 ft), the SCB-3 survey stopped by sediment at 70 ft, and the RC-1 set split with its changed stickup are all handled as GS-114 says.
- Reran the submitted program on the inputs: every workbook cell is identical to the one handed in.
- Ran it on Python 3.11 in a clean environment with numpy, pandas, openpyxl and matplotlib: it finishes normally.
- Failure cases (unregistered casing, truncated file, empty file, binary junk, missing register, non-numeric reading, duplicate depth without R, wrong folder, no folder given): each gives a plain-words message and no crash.
- New-data cases (later export with an added short survey, two exports for one casing, a new casing with only a baseline, a folder name with a space and stray quote mark): all run correctly.
- Charts: four letter-size pages, one per active casing, with the required curves, top of rock, zones and title items. All are legible, and the plotted values match the workbook.
- Message claims checked: about 2.0 in/yr without the correction, 0.24 in zone against 0.12 in TOC since December, spring 2025 rates of 2.2 to 2.8, RC-1 earlier set 0.311 in, SCB-3 near-surface share, and over-correction higher in SCB-2. All hold.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Check case: SCB-1 on 2025-10-14 against the 2024-09-17 baseline gives top-of-casing cumulative A = 0.981 in and B = 0.152 in, matching the hand reduction at every depth. Anchor-zone means are -0.6 (A) and -2.7 (B), so no correction.
   - The work **agrees**
2. SCB-1, 2026-02-03: level Watch. One zone (readings 54, 56, 58 ft TOC) from 49.8 to 55.8 ft BGS, elevation 1792.8 to 1786.8 ft; displacement 1.223 in toward azimuth 217; rate 0.71 in/yr over 56 days. TOC cumulative A 1.231, B 0.226, resultant 1.251 in.
   - The work **agrees**
3. SCB-2, 2026-02-03: level Action. Main zone (readings 66 to 72 ft) from 61.2 to 69.2 ft BGS, elevation 1770.7 to 1762.7 ft; 1.658 in toward azimuth 195; rate 1.57 in/yr. Second zone (readings 28 and 30 ft) from 23.2 to 27.2 ft BGS; 0.257 in; rate 0.08 in/yr. TOC cumulative A 1.831, B -0.183, resultant 1.840 in.
   - The work **agrees**
4. Bias shift: the SCB-2 survey of 2026-02-03 is the only one corrected. Its A-axis anchor-zone mean (readings 96 to 112 ft) is 14.56 units, over the 5-unit limit. Without the correction, TOC cumulative A would read 2.809 in instead of 1.831 in. The R line at 70 ft replaces the first reading.
   - The work **agrees**
5. SCB-3, 2026-02-04: level Routine, no movement zone. The increments over 0.05 in at 2 and 4 ft are less than 10 ft below ground and are ignored. TOC cumulative A 0.203, B -0.011 in. The 2025-12-10 survey stopped at 70 ft and is summed from there.
   - The work **agrees**
6. RC-1 set 2 (baseline 2025-06-12, stickup 4.1 ft), 2026-02-05: level Routine. One zone (readings 20 and 22 ft) from 13.9 to 17.9 ft BGS, elevation 1782.5 to 1778.5 ft; 0.216 in toward azimuth 163 to 164; rate 0.19 in/yr. TOC cumulative A 0.204, B 0.052 in.
   - The work **agrees**
7. RC-1 set 1 is reduced separately against its 2024-10-09 baseline and not added to set 2: TOC cumulative on 2025-05-14 is A 0.302, B 0.074 in.
   - The work **agrees**
8. Checksums: the only survey flagged is SCB-3 on 2025-08-13, B axis, standard deviation 26.9 units against a limit of 20, with nine depths listed (16, 20, 22, 34, 38, 40, 46, 50, 58 ft). Its data are kept.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
