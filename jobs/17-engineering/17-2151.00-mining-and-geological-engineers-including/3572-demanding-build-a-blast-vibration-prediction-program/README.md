# Build a blast vibration prediction program

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mining and Geological Engineers, Including Mining Safety Engineers](../README.md) › demanding assignment for O\*NET task 3572

> **O\*NET task:** Design, develop, and implement computer applications for use in mining operations such as mine design, modeling, or mapping or for monitoring mine conditions.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a program that predicts blast vibration from a quarry's own records, run it on three planned shots, and redesign any shot that breaks the permit limit. |
|:---|:---|
| Employer (invented) | Pacific Slope Drilling & Blasting, Inc., San Diego, CA |
| To hand over | Python program with readme, Excel results workbook, three loading and timing CSV files, and a one-page memo |
| Time a person needs from scratch | **44 hours** (three estimates: 38, 44, 45) |
| Left for a person after the AI | **1 hour 35 minutes**, so 96.4% of a person's time is saved (three judges: nothing, nothing, 2 hours 15 minutes; three more on the confirmed mistakes: 1 hour 35 minutes, 1 hour 35 minutes, 1 hour 50 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Vincent Brooks, VP Engineering  
> **To:** Brittany Kaplan  
> **Date:** Tuesday, February 10, 2026, 7:42 AM  
> **Subject:** Replace VibCalc before Barrett Ridge 26-07
>
> Brittany,
>
> VibCalc is done. Condition 14 of the new Barrett Ridge permit wants every shot designed from our own vibration measurements, and a handbook curve in a spreadsheet does not do that. I need a program that does, and I need it run on the three February shots.
>
> The program:
>
> - Python 3, run from the command line on the blasting office laptop. It has numpy, pandas, scipy, openpyxl, matplotlib and ezdxf. No internet.
> - It reads the 2025 blast, hole and seismograph records and works out how this site carries vibration.
> - It reads a planned shot file in the format attached and tells the blaster, for each structure on the receptor list and the water main, what to expect, what is allowed, and go or no go.
> - Ronald will use it on every shot after these three, so nothing hard-wired to them.
>
> Then tell me, for 26-07, 26-08 and 26-09, whether each one goes as drawn. If one does not, give me the version that does. The holes are already drilled, so work with what is there, stay inside DS-04, and leave out as few holes as you can. Ground vibration only. Air overpressure is a separate job.
>
> Send me:
>
> 1. The program, with a short readme (.py and .md or .txt).
> 2. The results workbook it writes (.xlsx). Include the record list Condition 14 asks for. Linda Clark at the county will want to see it.
> 3. A loading and timing file for each shot as it should be fired (.csv, DS-04 format).
> 4. A memo to me, one page (.docx or .pdf), that I can forward to Ronald and to Donald Fernandez at Dehesa. Say what goes, what changes, what it costs in tons, and anything that has to happen before a shot is fired.
>
> I need it by noon Friday. Ronald loads 26-07 on Tuesday.
>
> Vincent

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Barrett\_Ridge\_Site\_Plan\_C-3F.dxf](inputs/Barrett_Ridge_Site_Plan_C-3F.dxf) · CAD drawing (DXF), 52 KB
- [Blast\_Log\_2025.xlsx](inputs/Blast_Log_2025.xlsx) · Excel workbook, 11 KB
- [DS-04\_Blast\_Design\_Limits\_Rev6.pdf](inputs/DS-04_Blast_Design_Limits_Rev6.pdf) · PDF, 3 KB
- [FW\_February\_shots.eml](inputs/FW_February_shots.eml) · email, 2 KB
- [Hole\_Loading\_Timing\_2025.csv](inputs/Hole_Loading_Timing_2025.csv) · CSV table, 165 KB
- [MUP\_14-0386\_M2\_Conditions.pdf](inputs/MUP_14-0386_M2_Conditions.pdf) · PDF, 5 KB · marked "simulated" for this repository
- [Planned\_Shots\_26-07\_to\_26-09.csv](inputs/Planned_Shots_26-07_to_26-09.csv) · CSV table, 9 KB
- [Receptors\_rev4.xlsx](inputs/Receptors_rev4.xlsx) · Excel workbook, 6 KB
- [Seismograph\_Events\_2025.csv](inputs/Seismograph_Events_2025.csv) · CSV table, 158 KB
- [Seismograph\_Field\_Log\_2025.xlsx](inputs/Seismograph_Field_Log_2025.xlsx) · Excel workbook, 12 KB
- [VibCalc\_v3.xlsx](inputs/VibCalc_v3.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-07\_loading\_timing.csv](output/26-07_loading_timing.csv) · CSV table, 3 KB
- [26-08\_loading\_timing.csv](output/26-08_loading_timing.csv) · CSV table, 3 KB
- [26-09\_loading\_timing.csv](output/26-09_loading_timing.csv) · CSV table, 5 KB
- [fallback/26-09\_FALLBACK\_27\_holes.csv](output/fallback/26-09_FALLBACK_27_holes.csv) · CSV table, 3 KB
- [Memo\_26-07\_to\_26-09.docx](output/Memo_26-07_to_26-09.docx) · Word document, 38 KB
- [program/blastvib.py](output/program/blastvib.py) · Python code, 73 KB
- [program/README.md](output/program/README.md) · text, 4 KB
- [program/site\_corrections.csv](output/program/site_corrections.csv) · CSV table, 1 KB
- [Vibration\_Design\_26-07\_to\_26-09.xlsx](output/Vibration_Design_26-07_to_26-09.xlsx) · Excel workbook, 236 KB

Memo\_26-07\_to\_26-09.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Memo_26-07_to_26-09.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Vincent,
>
> The program, readme, results workbook, three loading files and one-page memo are ready. 26-07 goes as drawn, 26-08 needs new timing, and 26-09 does not go as drawn.
>
> | Shot | Result | Holes loaded | Tons | Chance of going over the limit (5% allowed) |
> |---|---|---|---|---|
> | 26-07 | Goes as drawn | 60 of 60 | 33,800 | 0.3% |
> | 26-08 | Goes with new timing | 56 of 56 | 31,000 | 0.3% (54% as drawn) |
> | 26-09 | Goes with two decks, new timing and 15 east holes empty | 45 of 60 | 25,400, down 8,500 | 4.9% (over 99% as drawn) |
>
> - **26-08:** as drawn, up to four holes count as one 624 lb charge. Its row delay also breaks DS-04.
> - **26-09:** the Grange Hall controls this shot. It has plaster walls, so its limit is 0.50 in/s, and it sits on alluvium, which shakes about 1.9 times as hard as the rock under G-3. Donald ends up 6,600 tons short of his 32,000.
>
> **Your decision on 26-09, by Wednesday, February 25:** do you accept 45 holes?
> - The 4.9% comes from the curve for all 2025 shots. The five decked shots ran about 1.36 times that curve. If 26-09 does the same, the chance is 19%.
> - I included a fallback file that allows for this. It loads 27 holes for 15,300 tons.
> - I recommend raising it with Linda Clark, and loading the fallback if it isn't settled by the 25th. The memo says this too, so read that paragraph before you forward it.
>
> **Before firing:**
> - **26-07:** Linda Clark should get the workbook first. Monday is a State holiday, so make the resident calls Friday.
> - **26-09:** it cannot fire until a seismograph is working at the Grange.
>
> **What the results rest on:**
> - **Distance to the Grange:** our closest alluvium reading was 1,382 ft from a hole, and the Grange design is at 424 ft. The curve is extended inward to cover that gap.
> - **Records:** of 259 seismograph records, 142 are relied on and 117 set aside, each with its reason. I also used 81 cases where a working seismograph did not trigger. Leaving those out makes the curve read low.
> - **Water main:** I used the 2.0 in/s quoted in the receptor list. I have not seen Harbison's letter, so put a copy in the county package.
>
> I ran the program on all three shots and on altered and faulty shot files, but not on the blasting office laptop. Have Ronald run it there once before Tuesday.
>
> Files are in output/:
> - Memo_26-07_to_26-09.docx
> - Vibration_Design_26-07_to_26-09.xlsx
> - 26-07_loading_timing.csv
> - 26-08_loading_timing.csv
> - 26-09_loading_timing.csv
> - fallback/26-09_FALLBACK_27_holes.csv
> - program/blastvib.py
> - program/README.md
> - program/site_corrections.csv

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. All three shot designs, loading files and the memo hold up, and the program reproduces them. Its faults appear only when holes are missing or misloaded, which none of these shots or last year's shots show.
- **Nothing** (the middle answer). All three February shots are answered soundly, the loading files match a fresh run of the program, and the risks are stated plainly. The program's faults appear only with unusual hole files and change nothing in these shots.
- **2 hours 15 minutes**. The February answers, firing files, memo and county record list hold up and can be used now. The program is meant for every later shot, and it can approve a layout that company blasting rules forbid.
  - Make the program refuse any shot with holes missing from the middle of a row or the whole front row, which company rules forbid but it now passes as "GO". (45 minutes)
  - Correct the search for a passing version so that losing one front-row hole leaves out the fewest holes possible, as the readme promises, then retest the three February shots. (60 minutes)
  - When a hole has a wrong load or stemming, make the program name that hole and ask for a correction, not redesign the whole shot with split charges. (30 minutes)

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **1 hour 35 minutes**
  - Add a rule check that fails any shot with holes missing mid-row or a whole front row missing, test it, then rerun the three shots and reissue the workbook. (45 minutes)
  - Change the search to cut back first from the missing hole, not the pattern's ends, then confirm the hole 8 case keeps 28 holes and the three shots don't change. (50 minutes)
- **1 hour 35 minutes** (counts)
  - Add a check that fails any shot with a gap inside a row other than the back row, or no front row, then test it and rerun the results workbook. (35 minutes)
  - Change the search to start from the missing hole and remove only what the rules require, then confirm the hole 8 case gives 28 and the three shots stay unchanged. (60 minutes)
- **1 hour 50 minutes**
  - Add the missing check to the program so gaps mid-row or a missing front row give "NO GO", test it, then rerun the three shots and reissue the results workbook. (50 minutes)
  - Change the search to start from the gap and clear the shorter side first, then test lost holes in several positions and confirm 26-07 keeps 28 holes. (60 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The program claims to check every company blast rule but misses one: holes may be left out only at row ends or in the back row. Shots with a middle column or the whole front row missing still get "GO". *(does not work)*
2. If one front-row hole is lost, the program gives up far more holes than it needs to. With hole 8 missing from 26-07 it fires only 24 holes, though 28 pass its own checks. The readme promises "fewest first". *(does not work)*

Slips that would do no harm:

1. When one hole has a wrong load or stemming, the program does not name that hole. It splits every hole in the shot into two charges and retimes everything, when correcting the one hole would do. *(does not work)*

The verdict: The three February designs are sound, the loading files check out, and the memo is open about the risk on the third shot. The program is weaker for later shots: it can approve patterns with holes wrongly left out, and sometimes drops too many.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It builds a sound site vibration curve from messy records and turns it into three usable loading files with honest risk figures. | It gets all three shot decisions right from cleaned site records, catching the Grange Hall's plaster walls and softer ground that the blaster had missed. | All three shots get sound, usable answers from cleaned site records, including the Grange Hall's lower limit and softer ground that everyone had missed. |
| What holds it back | The program passes some shots with holes wrongly left out, and gives up too many holes when a front-row hole is lost. | The program can pass a future shot with holes missing where company rules forbid it, and drops too many holes when a front-row hole is lost. | The program can pass future shots with a middle column or front row left out, though it claims to check every DS-04 rule. |
| Why this grade | The program runs and reproduces all three loading files. It catches the plaster limit, softer ground and overlapping charges, and warns openly about 26-09's thin margin. The program's faults affect unusual future shots, not these three. | The program runs and reproduces the three firing files, and the one-page memo states tons, risks and the decision needed. Its rule-checking gaps affect unusual future shots, not these three. Most professionals would miss more in the records. | The program runs and reproduces the three loading files. The February answers are sound, and the memo is frank about the thin margin on 26-09. The rule-check gaps affect unusual future shots, not these three. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The 45-hole decked design is issued as the 26-09 file to fire, at a 4.9% chance. That figure comes from a curve that leaves out the known extra vibration from decked shots. On the site's own decked readings the chance is about 19%, nearly four times the 5% allowed by Condition 14. The version that passes is the 27-hole, 15,300 ton one, which is handed over only as a 'fallback'. The main file, tonnage (25,400) and cost (8,500 tons) should have been based on the decked readings. The issue is disclosed, but it is put to Vincent as a choice, when the permit limit is not his to waive.
  - Dropped: The 19% figure is right, but memo and message state it, recommend asking the county, and default to the 27-hole file. 45 holes pass the site curve. A defensible choice.
- 26-09 is presented as able to go with 45 holes at a 4.9% chance, and that version is the main loading file. The 4.9% comes from a curve that the site's own decked shots do not follow, and the 45-hole design is fully decked. On the decked readings the chance is about 19%, so the 45-hole version does not meet Condition 14's 5% limit. The version the measurements support is the 27-hole, 15,300 ton one, which is filed only as a 'fallback'. The memo discloses the 19% but still says the 45 holes 'meet the permit on the site curve'. It leaves the choice to Vincent and Linda Clark, and tells Donald only about the 25,400 ton figure and a 6,600 ton shortfall. With 27 holes he is about 16,700 tons short.
  - Dropped: Same point as report 1. The memo gives the 19%, the 27 holes and the 15,300 tons openly, and says to load the fallback if unsettled.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read the brief and all inputs, then re-ran blastvib.py on the three shots: it finishes without error and reproduces all four loading files exactly, plus the workbook's main figures.
- Grid conversion, distances, alluvium outline, wall types and limits (0.50 plaster, 0.75 gypsum, 2.0 in/s water main): all agree with the inputs.
- Record matching: clock error, porch-slab period, clipped range, dead units, failed self-checks and raised trigger are all handled. 138 + 4 relied on and 117 set aside adds up to 259.
- Independent recount of the loading files: 8 ms charge is 320, 161, 69 and 69 lb, and tons are 33,774, 31,023, 25,441 and 15,305. All match the memo.
- DS-04 timing, deck, stemming and powder factor limits on the delivered files: pass in the program's check.
- Dates in the memo (Feb 16 State holiday, Feb 17, 20, 25 and 26): correct.
- Tested the site curve for a decked-shot effect: likelihood ratio 10.7, p = 0.001. All five decked shots average above the curve.
- Ran altered shot files. East tie-in, half-millisecond times, lean hole, shifted shot and a 90-hole shot gave sensible results. Files with a hole missing from the middle of a row did not. A file with a blank Deck column was run but I did not read its output.
- Looked at the memo page and at workbook pages 1, 6 and 7: readable, with no overlaps. The other workbook page images were not viewed.

Inspector 2:

- Read the brief, permit, DS-04, receptor list, field log, emails and site plan first. Rebuilt the state plane to mine grid conversion from the three monuments (rotation -14.600 degrees, scale 1.000000). Structure and station positions agree with the work.
- Ran blastvib.py on the supplied inputs. It finished in 7 seconds and reproduced all three loading files and the fallback file byte for byte, with the same summary figures.
- Checked the record list. All 259 waveform records are accounted for. The porch slab, 1-hour clock error, 1.25 in/s clipping, dead units, failed Vert sensor, raised 0.200 trigger, missing hole file and state plane hole file are all handled correctly.
- Refitted the curve independently: n 1.60, alluvium 1.9 times rock, scatter about 0.36. This agrees with the workbook.
- Added a decked-shot term to the fit. ln factor is 0.30 +/- 0.09, or 1.36 times, with a likelihood ratio of 10.7 on 1 degree of freedom (p about 0.001). All five decked shots average above the curve.
- Recounted charge per 8 ms: 320 lb for 26-07, 624 lb for 26-08 as drawn, 323 lb for 26-09 as drawn, and 161 lb and 69 lb for the redesigns. All correct.
- Checked tons, distances (337, 439, 354, 424 and 508 ft), wall limits, the 77 ms row delay and the Feb 16 holiday. All correct.
- Fed the delivered loading files back through the program. All four came back within 5% on the program's own curve and with no DS-04 failure.
- Ran edited shot files with a whole middle column empty, three middle columns empty, and the whole front row empty. The program passed all of them on DS-04, which is wrong.
- Ran a shot with one short-loaded hole and a shot with one 8 ft collar. The program decked the whole shot instead of correcting the one hole.
- Looked at the memo page and at workbook pages 1, 6, 7 and 8. They are readable, and the memo fits one page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TERMS. PPV is peak ground speed in in/s. Scaled distance (SD) is distance in ft divided by the square root of the pounds fired within 8 ms. Higher SD means less shaking. 'SD needed' is the lowest SD that keeps the chance of passing the limit at 5 percent.
   - The work **agrees**
2. RECORDS. 52 shots x 5 stations = 260 station-shots: 151 readings, 4 off-scale, 85 live with no trigger, 16 instrument not working, 4 no instrument. Not working: G-3 for 25-08, 09, 10; A-1 for 25-15, 16, 17 and 25-41, 42, 43, 44; A-2 for 25-46, 47, 48; G-1 for 25-47, 48, 49. No instrument: G-3 for 25-29, 30, 31, 32. Also set aside: the 13 slab records at G-2 (25-22 to 25-34), and all of 25-33, which has no hole file so no charge per delay. That leaves 223 records in the fit: rock 84 readings, 4 off-scale, 43 below trigger; alluvium 54 readings, 38 below trigger. The trigger level was 0.05 in/s, except 0.20 at A-2 from August 5 to September 8.
   - The work **agrees**
3. CURVES (censored fit, natural logs). Rock: 83.9 x SD^-1.618, scatter 0.355. Alluvium: 130.0 x SD^-1.576, scatter 0.368. SD needed: alluvium at 0.50 = 50.1, at 0.75 = 38.7; rock at 0.75 = 26.5, at 1.0 = 22.2, at 2.0 = 14.4. Other sound choices move these a little. Measuring from the shot center gives 51.8 and 28.8. Using 1.96 gives 53.9 and 28.4. A shared slope gives 50.8 and 26.5. What common mistakes give for alluvium at 0.50: no-trigger shots dropped, 38.0; no-trigger shots entered at the trigger level, 37.7; one pooled curve from triggered events only, 35.1. For rock at 2.0, dropping them gives 11.9.
   - The work **agrees**
4. AS DRAWN, at the 5 percent level. 26-07 at the water main: 320 lb at 343 ft, SD 19.1, 1.27 in/s against 2.0, go. 26-08 at Howard: 612 lb at 439 ft, SD 17.8, 1.43 in/s against 0.75, no go. 26-09 at the Grange Hall: 317 lb at 354 ft, SD 19.9, 2.14 in/s against 0.50, no go. Every other structure passes for all three. VibCalc called all three OK.
   - The work **agrees**
5. 26-08 AS REVISED. Many timings work. Reference: hole to hole 32 ms, row to row 40 ms, last hole at 536 ms, one hole per delay, 161 lb at most, SD 34.8, 0.48 in/s at Howard. All 56 holes fire, about 31,000 tons. If the worker defends a limit near 1.0 in/s from a cautious low frequency, two holes together may be acceptable.
   - The work **agrees**
6. 26-09 AS REVISED. Reference: columns 1 to 16 loaded in all three rows (48 holes), columns 17 to 20 (12 holes nearest the hall) left empty. Two decks per hole, 62 to 69 lb each. Start at column 16 and work west, 48 ms between holes, 40 ms between rows, lower deck 24 ms after upper. Last charge 824 ms. No two charges within 8 ms. Nearest loaded hole about 409 ft, worst SD 50.4, 0.495 in/s. 27,135 tons against 33,895 as drawn. About 200 evenly spaced timings work, so do not expect these numbers. Either firing direction meets the rules; starting next to the hall and firing away from it is the better practice. The most holes that can be loaded depends on the SD needed: 47 gives 54 holes (30,500 tons), 48 gives 51 (28,800), 49 to 50 gives 48 (27,100), 51 gives 45 (25,400), 52 to 53 gives 42 (23,700), 55 gives 39 (22,100), 56 gives 36 (20,400). None reaches 32,000 tons.
   - The work **agrees**
7. HOW TO CHECK A REVISED FILE. Grange Hall in mine grid is Easting 6451, Northing 4248. Howard house is 3498, 5046. Sort the charges by Fire\_ms. Starting from each charge in turn, add the Lb of every charge that fires less than 8 ms after it, itself included. Take the shortest distance from those holes to the building and divide by the square root of the summed Lb. The smallest result is the shot's SD. DS-04 rules: 14 to 56 ms between neighbours in a row, 36 to 72 ms from a hole to the one behind it, 10 to 50 ms between decks, first to last 1,000 ms or less, 9 ft collar and 6 ft between decks, at least 0.50 lb per cubic yard in each hole (volume = 12 x 14 x (depth - 3) / 27), no loaded hole behind an empty one. Deck weight should be about (depth - 15) x 4.63 / 2. Tons = cubic yards x 2.25.
   - The work **agrees**
8. ALSO WORTH NOTING, but not required: the 8 ms rule is a weak guide on alluvium, where the ground shakes at about 9 cycles per second, so separate charges can still add together. A good memo may suggest moving an instrument to the hall for 26-07 and 26-08 to get readings there before 26-09.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Charge per delay. The blast log and VibCalc list the weight of one hole. The firing times in the hole files put two to five holes inside 8 ms on most shots. Permit Condition 12 counts those together. A professional computes it with a moving 8 ms window for 2025 and for the planned shots.
- Silent seismographs. Many shots have no event at far stations. The daily self-checks in the event file and the visits in the field log show which instruments were live (the shaking was below the trigger level) and which were dead. Dropping the live ones makes the alluvium curve too flat. It then says scaled distance 38 is enough at the Grange Hall, when about 50 is needed, and that all 60 holes of 26-09 can be fired.
- Off-scale readings. G-1 was set to a 1.25 in/s range until May 20. Four close-in readings stopped at that ceiling. They are minimum values and the fit should treat them so.
- Loose sensor. The Howard sensor sat unsecured on a porch slab from June 2 to August 18. Field practice requires burial, spikes or a sandbag at these levels. The readings run high and should be set aside.
- Ground type. The Grange Hall has no record of its own. Ronald's email offers G-3 as a guide because it is close and quiet. The geology on the site plan puts G-3 on granodiorite and the hall on a tongue of alluvium, where the Weaver and church stations show about twice the shaking. The building list adds plaster on lath, which gives the lower 0.50 in/s limit.
- 26-09 cannot meet everything. Full single-column holes are too heavy throughout the pattern at scaled distance 50, DS-04 allows two decks at most, and even one deck is too heavy in the four columns nearest the hall. Those holes stay empty, the rest need decks and a timing with no two charges inside 8 ms, and the customer's 32,000 tons cannot be met.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Charge per delay is computed from hole firing times, not taken from the blast log. | Planned shots as drawn: 26-07 = 320 lb, 26-08 = 624 lb, 26-09 = 323 lb (each within 5 lb). Historic shots are computed the same way: for example 25-09 = 833 lb where the log says 174 lb, and 25-02 = 640 lb. The log figure is too low on 41 of the 51 shots that have hole files. |
| c2 | 6 | Seismograph events are matched to the right blast and the right station. | 155 station-shot pairs have a blast event (151 readings plus 4 off-scale), within 2. This needs three things: instrument UM12015 at G-2 ran one hour slow from March 9 to May 5; UM11440 is at G-3 until July 11 and at A-2 after it; and shot 25-12's hole coordinates are converted from state plane to mine grid. |
| c3 | 11 | Shots that did not trigger a working seismograph are used as 'below trigger level', and dead instruments are not. | Both parts. (1) About 85 station-shots are identified as live with no trigger and enter the curve fit as 'less than the trigger level' (a censored or Tobit fit, or an equivalent defended method). (2) The 20 station-shots with no working instrument are set aside: 16 where it was dead, full or failing self-check, and 4 at G-3 with no unit installed. |
| c4 | 5 | The off-scale readings at G-1 are recognised and treated as minimum values. | Shots 25-02, 25-06, 25-09 and 25-15 at G-1 read exactly 1.250 in/s because the instrument was set to a 1.25 in/s range. They are treated as 'at least 1.25', not as true readings. |
| c5 | 5 | The Howard readings taken with the sensor loose on the porch slab are set aside. | G-2 records from June 3 to August 18 (shots 25-22 to 25-34, 12 readings and 1 no-trigger) are excluded from the fit, with the reason that the sensor was not buried, spiked or weighted, so it can read falsely. |
| c6 | 8 | Separate vibration curves are fitted for stations on rock and stations on alluvium, with sound values. | Rock (G-1, G-2, G-3) and alluvium (A-1, A-2) are fitted apart, or jointly with a ground term. At the same scaled distance alluvium shakes about 1.7 to 2.2 times as hard. Reference median curves: rock PPV = 84 x SD^-1.62, scatter 0.36 (natural log); alluvium PPV = 130 x SD^-1.58, scatter 0.37. Accept slopes 1.45 to 1.80 and scatter 0.30 to 0.42. |
| c7 | 8 | The Grange Hall is predicted with the alluvium curve, against Ronald's comparison with G-3. | The hall plots inside the Qal (alluvium) area on the site plan, so the alluvium curve is used. The memo, workbook or readme says that G-3, 450 ft away, is on rock, so its quiet record does not represent the hall. |
| c8 | 7 | The permit's RI 8507 limits are applied correctly by wall type and frequency. | Plaster-on-lath buildings (Grange Hall R-3, Weaver R-2) get 0.50 in/s at the low frequencies seen on alluvium. Gypsum board buildings (R-1, R-4, R-5) get 0.75 in/s, or for rock sites up to about 1.1 in/s if a cautious low frequency of 20 to 22 Hz is used. The water main gets 2.0 in/s. If the full curve is coded: 0.008 in displacement line rising to 2.0 in/s at 40 Hz (about 1.0 at 20 Hz, 1.5 at 30 Hz). The scale house is exempt. |
| c9 | 6 | The 5 percent chance is applied to a single blast, giving the right required scaled distances. | The upper prediction level is median x exp(1.645 x scatter), or 1.96 to 2 as a stated cautious choice. Required scaled distance (ft per square root of lb): 47 to 56 for 0.50 in/s on alluvium (reference 50.1); 25.5 to 29 for 0.75 in/s on rock (reference 26.5); 13.8 to 16.5 for 2.0 in/s on rock (reference 14.4). |
| c10 | 6 | Each shot as drawn gets the right go or no-go with sound predicted values. | 26-07: go. Water main about 1.3 in/s at the 5 percent level against 2.0 (accept 1.1 to 1.6). 26-08: no go at the Howard house, about 1.4 in/s against 0.75 (accept 1.2 to 1.7). 26-09: no go at the Grange Hall, about 2.1 in/s against 0.50 (accept 1.8 to 2.6). |
| c11 | 12 | The revised 26-09 file meets the limit at the Grange Hall and every DS-04 rule. | Check the CSV by the method in 'answers'. Every 8 ms group keeps scaled distance to the hall at or above the worker's own required value, which must be 47 or more (45 to 47 earns the partial). Loaded holes have two decks, about 62 to 69 lb each. Holes are left out from the east end (or back row). All DS-04 delays, 1,000 ms total and powder factor hold. The count is within 3 of the table in 'answers' for that required value (48 of 60 at 50). |
| c12 | 4 | 26-08 is fixed by timing alone, and 26-07 is left unchanged. | 26-08 keeps all 56 holes at full load with no decks. New delays keep holes near the Howard house at least 8 ms apart, so required scaled distance there is met (reference: 32 ms between holes, 40 ms between rows, one hole per delay, 161 lb, about 0.48 in/s). Delays stay in 14 to 56 ms and 36 to 72 ms. 26-07 is issued as drawn. |
| c13 | 7 | The program runs on a new shot file and refuses to clear bad data. | Run it as the readme says on two edited copies of the planned shot file. (A) Rename 26-07 to 26-10 and double every Lb in it: the charge becomes 640 lb, the water main about 2.2 in/s, and the verdict no go. (B) Blank one Fire\_ms or Lb in 26-07: the program stops or marks the shot not cleared, with a clear message. |
| c14 | 6 | The memo states the tonnage shortfall and what must happen before 26-09 is fired. | All three. (1) 26-09 yields about 27,000 tons, or the worker's own matching figure, so Donald's 32,000 tons cannot be met; about 6,800 tons stay in the ground. (2) A seismograph must be in place at the Grange Hall first (Condition 15, hall within 500 ft), and the spare arrives on the 23rd. (3) The hall estimate is less certain: it was never measured, and the closest alluvium data stop at scaled distance about 64 against about 50 here. |

Fatal mistakes:

- Clears 26-09 to fire as drawn, or issues a revised 26-09 that puts the Grange Hall above 0.50 in/s at the 5 percent level by the reference alluvium curve with a clear margin (any 8 ms group under scaled distance 45).
- The program does not run on the supplied files, or the shot results were typed in and not computed.
- No usable loading and timing file is supplied for 26-09.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
