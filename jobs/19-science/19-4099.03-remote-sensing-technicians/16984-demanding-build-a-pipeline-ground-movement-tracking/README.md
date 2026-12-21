# Build a pipeline ground-movement tracking routine

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Technicians](../README.md) › demanding assignment for O\*NET task 16984

> **O\*NET task:** Develop specialized computer software routines to customize and integrate image analysis.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a routine that measures landslide movement along a buried water main from four drone image maps, then report which pipe segments need crews. |
|:---|:---|
| Employer (invented) | Punta Serena Water Company, Los Angeles, CA |
| To hand over | Python routine, two CSV tables and a one-page Word note |
| Time a person needs from scratch | **26 hours** (three estimates: 22, 26, 26) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#cordero-main** · Punta Serena Water Company, Los Angeles · Tuesday 10 November 2026
>
> **Evelyn Tanaka** 8:12 AM  
> Good morning! Matthew says you're the right person for this, and I've been hoping he'd say that 🙂
>
> **Evelyn Tanaka** 8:14 AM  
> We have four drone flights now over the 12-inch main where it crosses the Cordero Canyon slide. I need to know how far the ground has carried each station, and which pieces of pipe are being stretched or squeezed enough to worry about. Nothing off the shelf does this for a pipeline, so I'd love our own routine for it.
>
> **Matthew Wilson** 8:21 AM  
> Pedro wrote a small script in September for the first pair (offset_v0.py). Borrow from it or start over, whichever you like. Please make it one Python routine that takes all the flights, the stationing and the reference areas, and writes both tables from a single command. The next flight is 3 December and Patrick will be the one running it, so adding a flight shouldn't mean opening the code. Numpy, scipy, OpenCV, Pillow and openpyxl are all on his machine.
>
> **Evelyn Tanaka** 8:26 AM  
> The table layouts, pipe limits and status rules are in PI-TN-031. Please follow it closely, since the dashboard is picky about column names.
>
> **Evelyn Tanaka** 8:31 AM  
> What I'd love to have by Thursday noon:  
> • the routine (.py, plus a settings file if it needs one)  
> • station_movement.csv and segment_status.csv, run on all four flights  
> • a note to me, one page at most, in Word. Where do I send crews and how soon, what is the ground doing along the line, and how far can I lean on these numbers?
>
> **Evelyn Tanaka** 8:33 AM  
> I have a call with Christine Allen in Operations at 2 on Thursday, and she'll decide on shutdowns from your note. She's lovely, but she has never seen a correlation peak in her life, so plain words please.
>
> **Matthew Wilson** 8:36 AM  
> Everything is in the folder: the four orthos, flight log, stationing, reference areas, the survey crew's GNSS on the monuments through yesterday, and the Cordero work orders. I'm on leave until Friday, so use your judgment and say what you decided.
>
> **Evelyn Tanaka** 8:37 AM  
> Thank you so much. This one has been keeping me up at night.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [PI-TN-031\_movement\_tables\_revC.docx](inputs/PI-TN-031_movement_tables_revC.docx) · Word document, 37 KB
- [flight\_log.csv](inputs/flight_log.csv) · CSV table, 1 KB
- [main\_stationing.xlsx](inputs/main_stationing.xlsx) · Excel workbook, 9 KB
- [monuments\_gnss.csv](inputs/monuments_gnss.csv) · CSV table, 3 KB
- [offset\_v0.py](inputs/offset_v0.py) · Python code, 3 KB
- [ortho\_2026-08-04.tif](inputs/ortho_2026-08-04.tif) · picture, 612 KB
- [ortho\_2026-09-02.tif](inputs/ortho_2026-09-02.tif) · picture, 590 KB
- [ortho\_2026-10-06.tif](inputs/ortho_2026-10-06.tif) · picture, 569 KB
- [ortho\_2026-11-05.tif](inputs/ortho_2026-11-05.tif) · picture, 598 KB
- [reference\_areas.geojson](inputs/reference_areas.geojson) · map data, 4 KB
- [work\_orders\_cordero.xlsx](inputs/work_orders_cordero.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cordero\_movement.py](output/cordero_movement.py) · Python code, 37 KB
- [Cordero\_note\_to\_Evelyn.docx](output/Cordero_note_to_Evelyn.docx) · Word document, 103 KB
- [run\_check.txt](output/run_check.txt) · text, 4 KB
- [segment\_status.csv](output/segment_status.csv) · CSV table, 4 KB
- [settings.json](output/settings.json) · JSON data, 2 KB
- [station\_movement.csv](output/station_movement.csv) · CSV table, 12 KB

Cordero\_note\_to\_Evelyn.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Cordero_note_to_Evelyn.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Evelyn, the note, both tables and the routine are ready. Two places need a crew before the 3 December flight:
>
> | Action | Where | Why | Reaches our limit |
> |---|---|---|---|
> | **Crew this week** | 19+60 to 20+20 | Squeezed | First half is already past it; second half about 2 Dec, possibly 14 Nov |
> | **Crew by 20 Nov** | 12+70 to 13+00 | Pulled; start at about 12+89, where the ground has torn | About 27 Nov (likely 21 Nov to 4 Dec) |
> | **Watch** | 19+30 to 19+60 | Squeezed | About 20 Dec, possibly 24 Nov |
> | **Watch** | 17+20 to 17+80, the new pipe | Pulled | About 24 Dec, possibly 9 Dec |
>
> The other 35 segments are OK under the PI-TN-031 rules. The movement figures match the survey crew's monuments to within 0.13 ft in all 22 comparisons. The dates assume the last month's pace holds.
>
> **What I decided**
> - **Reference areas:** I used only RA-1, RA-2 and RA-3. RA-4, RA-5 and RA-6 are now sliding too, by about 1.5 to 1.9 ft since August, and monument GM-6 beside RA-4 confirms it.
> - **September repair:** 17+20 to 17+80 is rated as HDPE, with stretch counted from 24 September. The regraded ground there (17+20 to 18+10) couldn't be matched from September to October. Those rows are estimated and marked INFERRED.
> - **Two borderline OKs:** 16+90 to 17+20 and 20+20 to 20+50 show no change I can tell from zero, but they are close enough to their limits to merit a survey shot at each end.
>
> **Before your 2:00 call:** does the PRV-9 vault move with the ground? The stationing sheet calls it "fixed", but the ground there has gone 1.5 ft south and its wall seal is weeping. I rated the last segment OK on the rule that pipe moves with the ground. If the vault is holding still, that rating is wrong, so please have it looked at this week.
>
> **For Patrick on 3 December:** I started over rather than build on Pedro's script. He should:
> 1. Put the new ortho in the data folder and add its row to `flight_log.csv`.
> 2. Run `python cordero_movement.py --data <data folder> --out <output folder>`, keeping `settings.json` beside the script.
> 3. Read `run_check.txt`, which flags anything that needs a person to look.
>
> I tested this with a made-up fifth flight and it ran without touching the code. If pipe is replaced or ground is regraded before then, it needs an entry in `settings.json` first.
>
> Files are in output/:
> - Cordero_note_to_Evelyn.docx
> - station_movement.csv
> - segment_status.csv
> - cordero_movement.py
> - settings.json
> - run_check.txt

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The routine reran cleanly and reproduced both tables. Movements match the ground survey, and the note names the right places and dates. The miscounted "OK" total and slightly generous accuracy figure would not change where crews go.
- **Nothing** (counts). The routine runs and reproduces both tables, and movement matches the independent ground survey. The note names the right places and dates. The miscount (35, should be 34) and slightly optimistic accuracy figure would not change any decision.
- **Nothing**. The program reproduces both tables exactly and accepts an extra flight. The note names the right places, dates and doubts. The miscount of OK segments and the slightly generous accuracy figure would not change where crews go.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The note and the message say the other 35 pipe segments are OK. Six of the 40 are flagged, so the right number is 34, as the work's own table shows. The flagged segments are named correctly. *(fact or figure)*
2. The note says stretch and squeeze figures are good to about 0.3% of length. That holds for the flagged segments, but the work's own table shows 0.5 to 0.7% in parts of the vineyard and beside the regraded ground. *(fact or figure)*

The verdict: The routine runs from one command and reproduces both tables. Its ground movements match the survey monuments, and the one-page note says plainly where to send crews and when. Only two small slips: 35 OK segments should be 34, and one accuracy figure is too generous.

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
| What it does best | It spots that three "still" reference areas are sliding, checks its movements against survey monuments, and turns everything into clear, dated crew decisions. | It finds that three supposedly still reference areas are sliding, drops them, and still matches the surveyed monuments within 0.13 ft. | It spots that three "still" reference areas are sliding, drops them, and proves the movement figures against the survey crew's monuments within 0.13 ft. |
| What holds it back | The note miscounts the OK segments as 35 instead of 34 and slightly understates the uncertainty in the vineyard and beside the regraded ground. | The note miscounts the OK segments (35, should be 34) and understates the stretch uncertainty in the vineyard and beside the regraded ground. | The note miscounts the safe segments as 35 instead of 34, and its closing paragraph on reliability is dense and slightly overstates strain precision. |
| Why this grade | The routine reruns cleanly and reproduces both tables. It handles the moving reference areas, replaced pipe, regraded ground and vineyard correctly. The one-page note tells Operations where to send crews and when. Its slips change no decision. | One command reproduced both tables exactly. It handles the moving reference areas, replaced pipe and regraded ground correctly, and the one-page note says plainly where crews go and when. The two slips change no decision. | The routine runs from one command and reproduced both tables. It handles the moving reference areas, replaced pipe, regraded ground and reset monument. The one-page note gives clear crew dates and an important vault warning. Its slips are harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-ran cordero\_movement.py on the supplied inputs: all three output files (both tables and run\_check.txt) match the submission byte for byte
- Wrote my own image tracker, fitted on RA-1 to RA-3 only: wherever the ground could be matched, station movements mostly agree to about 0.05 ft and in nearly all cases within about 0.1 ft; worst is 0.17 ft, in the vine rows
- Checked the reference areas: RA-4, RA-5 and RA-6 moved about 1.5 to 1.9 ft south and GM-6 confirms it, so leaving them out is right
- Checked image scale and units: the November ortho's 0.492125 ft pixel (0.15 m) is handled correctly
- Recalculated all 40 segments from the station table: lengths, strains, days to limit and statuses agree to within rounding for every ACT and WATCH segment
- S25 and S26 counted from 24 September as HDPE: I get 1.33% at 50 days and 1.35% at 49 days, same as submitted
- Old pipe near 17+62 at the September break: I get about 1.4 to 1.5%, so the note's 'about 1.5%' holds
- S40 with the PRV-9 vault held still: I get about 0.52% against the 0.5% limit, so the warning in the message is right
- Dates in the note and message (27 Nov, 2 Dec, 14 Nov, 20 Dec, 24 Nov, 24 Dec, 9 Dec): all follow from the days in the table
- Added a made-up 3 December flight by log row only: it ran without code changes and gave sensible tables
- Ran with two flights only, with a non-adjacent pair, and with the regrade entry removed: all ran without failing
- Column names, quality words, limits and status rules checked against PI-TN-031 rev C: they match
- Note is one page, the chart is readable and it agrees with the table
- Counted statuses in segment\_status.csv: 3 ACT, 3 WATCH, 34 OK

Inspector 2:

- Re-ran cordero\_movement.py on inputs/: all three output files came back identical to those submitted, in about 12 s.
- Re-matched all 41 stations in every flight pair with smaller patches and a plain plane fit (reusing the script's ortho alignment). Agreement was within 0.10 ft at every MEASURED station-interval except one, 14+20 Oct-Nov, about 0.15 ft apart.
- Recomputed segment strains from my own matching: S10 +2.0%, S32 -1.4%, S33 -2.2%, S34 -1.6%, in line with the submitted +1.93, -1.29, -2.29, -1.49.
- Reference areas: RA-4, RA-5 and RA-6 do move 1.5 to 1.9 ft south and GM-6 confirms it. Excluding them is right.
- Work orders: S25 and S26 are correctly changed to HDPE and counted from 24 Sept. The GM-4 reset and the regraded pad at 17+20 to 18+10 are handled correctly.
- Metric November ortho (0.492 ft pixel), vine-row repeats and the changed shadows are handled correctly.
- Limits, 30/90-day rules and column names match PI-TN-031 rev C. The dates in the note follow from days\_to\_limit.
- Claim that the old pipe near 17+62 was at about 1.5% when it broke: I get about 1.46% by 21 Sept. Holds.
- Made-up fifth flight dated 3 Dec: ran with only a new ortho and a flight\_log row, with no code change. When I deliberately shifted the reference areas, it raised CHECK lines.
- Also ran with two flights, with three flights, and with extra pipe and ground changes in settings.json: all completed with sensible output.
- Note is one page and the chart matches the table. Segment count by status: 3 ACT, 3 WATCH, 34 OK.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All values are exact, taken from the movement built into the images. A careful reference routine came within about 0.2 ft in total movement and 0.15 to 0.20 ft in segment length, so the tolerances in the criteria can be met. STATION MOVEMENT, (east, north) in ft, for Aug to Sep, Sep to Oct, Oct to Nov, then the total. Stations 10+00 to 12+70 are all zero. 12+70: (+0.00, +0.00) (+0.00, +0.00) (+0.00, +0.00) total (+0.00, +0.00); 13+00: (-0.03, -1.86) (-0.04, -2.03) (-0.04, -2.14) total (-0.11, -6.03); 13+30: (-0.04, -1.93) (-0.04, -2.11) (-0.04, -2.23) total (-0.12, -6.27); 13+60: (-0.05, -2.12) (-0.05, -2.31) (-0.05, -2.44) total (-0.15, -6.86); 13+90: (-0.06, -2.34) (-0.07, -2.55) (-0.07, -2.70) total (-0.20, -7.59); 14+20: (-0.08, -2.55) (-0.09, -2.78) (-0.10, -2.94) total (-0.27, -8.26); 14+50: (-0.11, -2.79) (-0.12, -3.04) (-0.12, -3.22) total (-0.35, -9.05); 14+80: (-0.13, -3.04) (-0.15, -3.31) (-0.15, -3.50) total (-0.43, -9.84); 15+10: (-0.16, -3.20) (-0.17, -3.49) (-0.18, -3.69) total (-0.51, -10.37); 15+40: (-0.17, -3.29) (-0.19, -3.59) (-0.20, -3.80) total (-0.56, -10.68); 15+70: (-0.19, -3.37) (-0.20, -3.67) (-0.21, -3.89) total (-0.60, -10.93); 16+00: (-0.20, -3.43) (-0.21, -3.73) (-0.23, -3.95) total (-0.64, -11.11); 16+30: (-0.21, -3.45) (-0.23, -3.76) (-0.24, -3.98) total (-0.67, -11.18); 16+60: (-0.21, -3.45) (-0.23, -3.76) (-0.25, -3.98) total (-0.70, -11.19); 16+90: (-0.22, -3.45) (-0.24, -3.76) (-0.26, -3.98) total (-0.72, -11.20); 17+20: (-0.22, -3.35) (-0.24, -3.65) (-0.26, -3.86) total (-0.72, -10.85); 17+50: (-0.20, -2.96) (-0.22, -3.23) (-0.23, -3.42) total (-0.65, -9.61); 17+80: (-0.18, -2.60) (-0.19, -2.83) (-0.21, -3.00) total (-0.58, -8.43); 18+10: (-0.17, -2.39) (-0.18, -2.60) (-0.19, -2.75) total (-0.54, -7.74); 18+40: (-0.16, -2.27) (-0.17, -2.48) (-0.18, -2.62) total (-0.52, -7.38); 18+70: (-0.15, -2.19) (-0.17, -2.39) (-0.18, -2.53) total (-0.50, -7.11); 19+00: (-0.15, -2.10) (-0.16, -2.29) (-0.17, -2.42) total (-0.48, -6.81); 19+30: (-0.14, -1.95) (-0.15, -2.13) (-0.16, -2.25) total (-0.44, -6.33); 19+60: (-0.11, -1.57) (-0.12, -1.71) (-0.13, -1.81) total (-0.36, -5.10); 19+90: (-0.06, -0.86) (-0.07, -0.94) (-0.07, -0.99) total (-0.20, -2.79); 20+20: (-0.04, -0.54) (-0.04, -0.58) (-0.04, -0.62) total (-0.12, -1.74); 20+50: (-0.03, -0.50) (-0.04, -0.54) (-0.04, -0.57) total (-0.11, -1.61); 20+80: (-0.03, -0.49) (-0.04, -0.53) (-0.04, -0.57) total (-0.11, -1.59); 21+10: (-0.03, -0.48) (-0.04, -0.53) (-0.04, -0.56) total (-0.11, -1.57); 21+40: (-0.03, -0.48) (-0.04, -0.52) (-0.04, -0.55) total (-0.11, -1.56); 21+70: (-0.03, -0.48) (-0.04, -0.52) (-0.04, -0.55) total (-0.11, -1.55); 22+00: (-0.03, -0.48) (-0.04, -0.52) (-0.04, -0.55) total (-0.11, -1.54). SEGMENTS with real length change, at 5 November: S10 (12+70 to 13+00, HDPE): +0.53 ft, +1.8%, change in last 30 days +0.33 ft, days to limit 24; S25 (17+20 to 17+50, HDPE): +0.41 ft, +1.3%, change in last 30 days +0.31 ft, days to limit 48; S26 (17+50 to 17+80, HDPE): +0.40 ft, +1.3%, change in last 30 days +0.30 ft, days to limit 51; S32 (19+30 to 19+60, HDPE): -0.35 ft, -1.2%, change in last 30 days -0.12 ft, days to limit 67; S33 (19+60 to 19+90, HDPE): -0.75 ft, -2.5%, change in last 30 days -0.25 ft, days to limit 0; S34 (19+90 to 20+20, HDPE): -0.42 ft, -1.4%, change in last 30 days -0.14 ft, days to limit 40. For S25 and S26 the figures count from 24 September. From August they would be +0.86 and +0.83 ft. All other segments change by 0.05 ft or less in total and are OK. HOW S10 IS REACHED: 12+70 does not move and 13+00 moves 6.03 ft south, across the pipe. The new length is 30.52 ft against 29.99 ft. The limit is 3.0%, or 0.90 ft. At the latest rate of 2.14 ft in 30 days it is reached in about 24 days, near 29 November. ALIGNMENT: each ortho is shifted by up to about 1 ft and very slightly rotated and scaled relative to the others. A shift, rotation and scale fitted to RA-1, RA-2 and RA-3 leaves about 0.02 to 0.05 ft. Fitting all six areas leaves about 0.16 to 0.19 ft per pair (0.5 ft from August to November) and makes 22+00 look fixed. MONUMENT CHECK, 27 July to 9 November, north movement: GM-1 and GM-2 zero; GM-3 -9.7 ft; GM-5 -8.4 ft; GM-6 -1.8 ft. GM-4 was replaced on 25 September, so its two halves cannot be joined. Monument dates differ from flight dates, so compare after interpolating between dates. ACCEPTABLE ALTERNATIVES: any tracking method; using monuments as well as RA-1 to RA-3 for alignment; using other stable ground west of the slide or above the head scarp; working out hidden rows from neighbours or other flight pairs, if marked INFERRED. Stations 16+90 and 18+10 sit at the edge of the graded pad and may be MEASURED, INFERRED or NODATA across September to October. Segments S24 and S27 may be OK or UNRESOLVED.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Three of the six "stable" reference areas (RA-4, RA-5, RA-6 in reference\_areas.geojson) are on ground that now moves about 0.5 ft a month. They agree with each other, so an ordinary fit hides the movement as a slight rotation and gives RA-3, which is stable, the largest misfit. monuments\_gnss.csv settles it: GM-6 in the east has moved 1.77 ft since July, while GM-1 in the west and GM-2 beside RA-3 have not moved. Work orders 26-0802 (gate binding) and 26-0809 (PRV-9 wall seal weeping) fit this. A professional aligns on RA-1, RA-2 and RA-3 only and tells the client that the slide has spread east.
- The vineyard (15+10 to 16+30) is a regular grid, 6 ft by 8 ft. Several positions match almost equally well, with high scores, so match quality does not reveal the error. A professional compares the best and second-best match and picks the one that agrees with neighbouring stations outside the vines.
- The tree row near 14+00 throws long shadows over the pipe in October (flown at 15:08) and November (11:04), in different directions. flight\_log.csv gives the times. Tracking locks on to the shadow edge unless shadow is masked or evened out. The August and September images have no shadow on the pipe here.
- The main broke and was replaced from 17+20 to 17+80 on 24 September, and the ground was regraded (work orders 26-0781 and 26-0781A). The imagery cannot measure those stations across that date. The new pipe has taken only the movement since then, and it is HDPE, although main\_stationing.xlsx still says RJDIP.
- At the west edge of the slide the ground moves at right angles to the pipe. Movement along the pipe is almost nil, yet the pipe is stretched because the 30 ft segment has become the long side of a triangle. The stretch also speeds up under steady movement, so the days to limit must be worked out from projected station positions.
- The steel limit is 0.15 ft per segment and measurement noise in segment length is about 0.05 to 0.12 ft. Projecting noise gives false alarms, so change must be tested against uncertainty first.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Total movement, 4 August to 5 November, is right at six plain stations inside the slide. | In station\_movement.csv, rows 2026-08-04 to 2026-11-05. North movement dN\_ft: 13+00 -6.03; 14+80 -9.84; 16+60 -11.19; 18+40 -7.38; 19+00 -6.81; 19+60 -5.10. East movement is between -0.1 and -0.7 at all six. All six within 0.30 ft in both directions. |
| c2 | 11 | Finds that the east end is moving, so reference areas RA-4, RA-5 and RA-6 are not stable. | Stations 20+50 to 22+00 show about 1.5 to 1.6 ft of southward movement in total (accept 1.3 to 1.9), roughly 0.5 ft a month. RA-4, RA-5 and RA-6 are left out of the alignment, with monument GM-6 (1.77 ft south since July) given as evidence. The note tells Evelyn that the east end of the line, including the PRV-9 vault, is moving. |
| c3 | 8 | Vineyard stations 15+40, 15+70 and 16+00 follow the true match, not a neighbouring vine. | dN\_ft at all three stations is, within 0.35 ft: about -3.4 (Aug to Sep), -3.7 (Sep to Oct), -3.9 (Oct to Nov), -10.7 to -11.1 in total. dE\_ft is about -0.2 per interval and -0.6 in total. An error of about 6 ft north-south or 8 ft east-west means the routine locked on to the wrong vine. INFERRED rows with these values also earn full points. |
| c4 | 7 | Stations 13+60 to 14+50, under moving tree shadow in October and November, are handled correctly. | For 2026-10-06 to 2026-11-05, dN\_ft is within 0.35 ft of: 13+60 -2.44; 13+90 -2.70; 14+20 -2.94; 14+50 -3.22, with dE\_ft between -0.45 and +0.25. The routine masks, normalises or works around shadow. INFERRED rows with these values and shadow as the reason also earn full points. |
| c5 | 7 | Regraded pad, 17+20 to 17+80, is not reported as measured across the September grading. | For 2026-09-02 to 2026-10-06 and for 2026-08-04 to 2026-11-05, stations 17+20, 17+50 and 17+80 are NODATA or INFERRED, and the note column says the surface was graded in between. If values are inferred, they are near -3.7, -3.2 and -2.8 ft north for September to October. |
| c6 | 8 | Segment S10, across the west edge of the slide, is shown as stretched and marked ACT. | S10 (12+70 to 13+00) has elong\_ft of about +0.53 (accept +0.38 to +0.68), strain about 1.8%, limit 3.0%, status ACT. The ground moves at right angles to the pipe here, so the length must be worked out from the new station positions. |
| c7 | 5 | Days to limit for S10 comes from moving the stations forward, not from a straight-line strain trend. | days\_to\_limit for S10 is between 16 and 29 (exact answer 24), and the code moves both end stations at their latest rate and recomputes the length. A straight-line trend of strain gives about 34 days and the wrong status. |
| c8 | 8 | Segments S25 and S26 are counted from the 24 September replacement, as HDPE. | Material is HDPE and limits are 3.0% and 2.0%. elong\_ft is counted from 24 September (or from the 6 October flight with that stated): about +0.41 and +0.40, accept +0.25 to +0.56. days\_to\_limit is roughly 35 to 80 and status is WATCH. UNRESOLVED also earns full points if the elongations are in range and the reason is given. |
| c9 | 9 | Shortening in S32, S33 and S34 is found, and S33 is marked ACT as past its limit. | elong\_ft is negative and within 0.17 ft of: S32 -0.35, S33 -0.75, S34 -0.42. S33 is past the 2.0% shortening limit: days\_to\_limit 0, status ACT. S32 and S34 are WATCH (exact answers 67 and 40 days); ACT is also accepted for either if the table shows 30 days or fewer. |
| c10 | 8 | Segments with no real length change are not raised as alarms. | All segments other than S10, S25, S26, S32, S33 and S34 are OK. Up to four may be UNRESOLVED if a sound reason is given. The routine tests whether the change is bigger than its uncertainty before projecting days. Without that test, the 1961 steel segments show false limits 40 to 90 days out from noise alone. |
| c11 | 5 | The stated uncertainties are realistic and come from evidence. | unc95\_ft for plain stations is about 0.05 to 0.25 ft, and for segment length about 0.07 to 0.30 ft. It is based on scatter over stable ground, the fit to reference areas, or comparison with monuments. It is larger for inferred, shadowed or vineyard rows. |
| c12 | 5 | Patrick can add the December flight without editing code. | One command processes every flight listed in a settings file, folder or command line. Each ortho is read with its own pixel size and corner position (November is 0.15 m, the others 0.5 ft). Nothing in the code fixes the number of flights at four. The replacement date and excluded reference areas are settings, not buried values. |
| c13 | 5 | The note leads with where to send crews and how soon, in words Christine Allen can use. | The opening lines name S33 (19+60 to 19+90) as already past its limit and S10 (12+70 to 13+00) as about three to four weeks from its limit, then the segments to watch. It fits one page, and no term such as correlation, registration or residual is left unexplained. |
| c14 | 4 | The note says what the figures cannot show about strain in the pipe. | States both: (1) the orthos show sideways movement only, so drop of the ground is not counted, though monuments in the slide have sunk 1 to 2 ft; (2) each figure is an average over about 30 ft, so pipe at the sharp west edge may be strained more than 1.8%. |

Fatal mistakes:

- No working routine is handed over, or the tables were plainly not produced by it.
- The note tells Operations that both S10 (12+70 to 13+00) and S33 (19+60 to 19+90) are safe, or names neither as needing a crew.
- Movement inside the slide is wrong by several feet at most stations, for example because the September script was run unchanged on the later flights.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
