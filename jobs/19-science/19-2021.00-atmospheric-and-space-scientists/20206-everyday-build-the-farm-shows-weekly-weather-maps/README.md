# Build the farm show's weekly weather maps

[All jobs](../../../README.md) › [Science](../../README.md) › [Atmospheric and Space Scientists](../README.md) › everyday assignment for O\*NET task 20206

> **O\*NET task:** Prepare weather reports or maps for analysis, distribution, or use in weather broadcasts, using computer graphics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Build four broadcast-ready weather maps of North Carolina from station data, and write the 75-second script a TV host reads over them. |
|:---|:---|
| Employer (invented) | Longleaf Public Media, Raleigh, NC |
| To hand over | Four 1920x1080 PNG weather maps and a Word script |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 7.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Martha Carroll <mcarroll@longleafpublicmedia.org>  
> **To:** Chidi Jensen <cjensen@longleafpublicmedia.org>  
> **Cc:** Igor Day <iday@longleafpublicmedia.org>  
> **Date:** Thursday, April 16, 2026, 8:12 AM  
> **Subject:** Week in Weather graphics for Saturday's show (0418)
>
> Chidi,
>
> Wanda is out until the 27th, so I need you to build the Week in Weather graphics and script for Carolina Growing Week. We tape tomorrow at 1:00 and it airs Saturday, April 18.
>
> It's the same four full-screen maps we run every week, covering Thursday, April 9 through Wednesday, April 15:
>
> 1. Rain for the week
> 2. Rain for the last 30 days (March 17 to April 15) as a percent of normal
> 3. Lowest temperature of the week
> 4. Four-inch soil temperature, Monday through Wednesday average
>
> I also need Juan's script to read over them, 1:15 total, in the usual two-column form. The freeze is the story this week. Strawberries are in bloom and a lot of growers were up running sprinklers Sunday and Monday nights, so give that map the most time. Juan isn't a meteorologist, so write it to be read exactly as it stands. Gabriel does the outlook right after, so leave the forecast to him.
>
> Attached:
> - Patrick's daily station export, with his data notes
> - Station list and rain normals
> - Our base map and the show logo
> - Igor's graphics standard (sizes, colors, which stations go on, file names)
> - Last week's script from Wanda, for the form
>
> Please send Igor and me the four PNGs and the script as a Word document by 5:00 today. He loads everything first thing in the morning, so they need to be ready for air as they are.
>
> Thanks,  
> Martha
>
> Martha Carroll  
> Senior Producer, Agriculture and Weather  
> Longleaf Public Media, Raleigh

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CGW\_0411\_WX\_SCRIPT.docx](inputs/CGW_0411_WX_SCRIPT.docx) · Word document, 37 KB
- [CGW\_weather\_graphics\_standard\_v3-2.pdf](inputs/CGW_weather_graphics_standard_v3-2.pdf) · PDF, 36 KB
- [cawn\_daily\_20260317\_20260415.csv](inputs/cawn_daily_20260317_20260415.csv) · CSV table, 54 KB
- [cawn\_data\_notes.txt](inputs/cawn_data_notes.txt) · text, 2 KB
- [cawn\_stations\_normals.xlsx](inputs/cawn_stations_normals.xlsx) · Excel workbook, 10 KB
- [cgw\_basemap\_nc.geojson](inputs/cgw_basemap_nc.geojson) · map data, 7 KB
- [cgw\_logo.png](inputs/cgw_logo.png) · picture, 41 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CGW\_0418\_1\_RAIN7.png](output/CGW_0418_1_RAIN7.png) · picture, 271 KB
- [CGW\_0418\_2\_PCT30.png](output/CGW_0418_2_PCT30.png) · picture, 246 KB
- [CGW\_0418\_3\_LOWS.png](output/CGW_0418_3_LOWS.png) · picture, 257 KB
- [CGW\_0418\_4\_SOIL4.png](output/CGW_0418_4_SOIL4.png) · picture, 248 KB
- [CGW\_0418\_WX\_SCRIPT.docx](output/CGW_0418_WX_SCRIPT.docx) · Word document, 37 KB

CGW\_0418\_1\_RAIN7.png:

<a href="preview/1.webp"><img src="preview/1.webp" alt="CGW_0418_1_RAIN7.png, page 1" width="420"></a>

CGW\_0418\_2\_PCT30.png:

<a href="preview/2.webp"><img src="preview/2.webp" alt="CGW_0418_2_PCT30.png, page 1" width="420"></a>

CGW\_0418\_3\_LOWS.png:

<a href="preview/3.webp"><img src="preview/3.webp" alt="CGW_0418_3_LOWS.png, page 1" width="420"></a>

CGW\_0418\_4\_SOIL4.png:

<a href="preview/4.webp"><img src="preview/4.webp" alt="CGW_0418_4_SOIL4.png, page 1" width="420"></a>

CGW\_0418\_WX\_SCRIPT.docx:

<a href="preview/5.webp"><img src="preview/5.webp" alt="CGW_0418_WX_SCRIPT.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Martha, Igor,
>
> The four Week in Weather maps and Juan's script for Saturday's show (0418) are done and ready to load.
>
> **The week**
> - **Freeze:** 47 of the 55 stations with good data got to 32 or colder. The mountains were hit hardest Sunday night, with 9 at Mount Mitchell and 21 at Boone. Monday night the cold reached across the Piedmont and into the coastal plain.
> - **Script:** It runs 190 words for 1:15, and the freeze gets 31 seconds. It covers observed weather only and ends on the toss to Gabriel.
>
> **Stations left off**
>
> Igor's standard drops a station from any map where a day is missing or failed review. All ten towns you always show have data for the rain and low-temperature maps.
>
> | Station | Left off | Why |
> |---|---|---|
> | Lumberton | Both rain maps, lows | No data April 13–14, the two freeze nights |
> | Goldsboro | Both rain maps | Plugged gauge April 11–12 |
> | Oxford | 30-day rain | Calibration test on March 27 |
> | Statesville | 30-day rain | No data March 19–20 |
> | Rocky Mount | Soil | Probe failed April 12 |
>
> If a Lumberton viewer asks, the color there on the rain and low-temperature maps is estimated from the stations around it.
>
> **Worth knowing before you tape**
> - **Sprinklers:** The line about strawberries in bloom and growers running sprinklers both nights comes from your note, not the station data. I said nothing about crop damage because we have no reports.
> - **Corn and cotton:** The soil is three or four degrees cooler than last week. The Piedmont and coastal plain are still above the 50-degree corn minimum. No station averaged the 65 degrees cotton needs.
>
> **Igor, two layout choices**
> - **Labels outside the state:** Where there wasn't room, I set a few labels just outside the state line: Murphy, Highlands, Wilmington, Beaufort, Hatteras and Castle Hayne. Each number sits on a patch of its own legend color.
> - **Units:** They appear only in the title, following section 6, so the rain numbers read "1.49" rather than "1.49 in."
>
> Files are in output/:
> - CGW_0418_1_RAIN7.png
> - CGW_0418_2_PCT30.png
> - CGW_0418_3_LOWS.png
> - CGW_0418_4_SOIL4.png
> - CGW_0418_WX_SCRIPT.docx
>
> Chidi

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

- **Nothing**. The numbers on all four maps match the station data, with faulty readings left out. The script agrees with the maps, gives the freeze the most time, fits 1:15 and leaves out the forecast. It can go to air.
- **Nothing** (counts). The map numbers match the station records, faulty readings were left out, and the station's graphics rules are followed. The script fits 1:15, gives the freeze the most time, and can be read aloud as written.
- **Nothing**. The printed town figures match the station data, faulty readings were left out, and the maps follow the house standard. The script is accurate, fits 1:15, gives the freeze the most time and leaves out the forecast.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The four maps and the script are ready for air. Every printed number matches the station data, bad readings are left out, and the colors follow the house standard. The script runs 1:15, gives the freeze the most time and leaves out the forecast.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | better | better | better |
| What it does best | Every printed station value matches the data, and stations with failed or missing readings are correctly left off each map. | Every plotted value matches the station data, with bad gauges and failed sensors correctly left off, on clean maps ready for air. | Every plotted number matches the station data, and stations with failed or missing readings were correctly left off the maps they would have spoiled. |
| What holds it back | The script is clipped and list-like in places, and a few town labels straddle color boundaries on the maps. | The script is a little clipped in places, and no note tells the producer which stations were dropped or why. | The script is clipped in places, and a few town names straddle color edges or sit dark on blue, making them harder to read. |
| Why this grade | All four maps follow the house standard, the numbers check out against the station data, bad readings were excluded, and the 190-word script fits 1:15 with the freeze given most time. It could air as is. | All four maps follow the house standard and avoid the traps in the data. The 190-word script fits the time, leads with the freeze and gets the nights right. It could air untouched, which many professionals' versions could not. | All four maps are correct, follow the station's house rules and could air as delivered. The script fits its time, gives the freeze the most room and avoids forecasting. Most professionals would slip on a data trap or layout rule. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every number on the four maps matches the station records, and stations with bad data were left off correctly. The script fits its time, reads naturally, gives the freeze the most time and leaves out the forecast.
- **Nothing** (counts). The map numbers match the station records, bad readings were left out, and the maps follow the house standard. The script fits the time, leads on the freeze and can be read aloud as written.
- **Nothing**. The map numbers match the station records, bad readings were left off as the rules require, and the graphics are the right size and clear. The script fits 1:15, leads on the freeze and reads naturally.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The four maps and the script are ready for air. Every printed number matches the station data, unreliable stations are correctly left off, and the script runs 1:15 with the most time on the freeze. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | better |
| Finish | about the same | better | about the same |
| What it does best | Every plotted number checks against the station data, with bad gauges and missing days correctly kept off each map, and the script matches the maps. | Every printed number matches the station data, with bad readings correctly excluded and the house graphics standard followed closely across all four maps. | Every bad or missing station was correctly screened out, so the printed numbers, map colors and script all agree with the data. |
| What holds it back | Some map finish is slightly awkward, with color patches behind numbers, labels crossing color edges, and small isolated blobs around single stations. | The script reads a little choppy, and a few labels sit outside the state or across color boundaries. | Several labels sit outside the state on colored patches, and a few script lines are clipped and list-like when read aloud. |
| Why this grade | The four maps and script can go to air as they are. The figures are right, faulty readings were caught, the house rules were followed, the freeze leads, and the cover note explains what was left off. | The maps and script can air as delivered. Figures check out against the data, faulty stations were caught, the freeze gets the most time, and the cover note explains what was left off and why. | The four maps follow the house standard and my recheck of the station data matched the numbers shown. The script fits the time, gives the freeze the most room and avoids forecasting. It can air as it stands. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated 7-day rain for all 56 stations from the daily export, honouring the S, A, R, M and T flags. Every number printed on map 1 matches.
- Recalculated 30-day rain as a percent of normal. Every printed number matches. Lumberton, Goldsboro, Oxford and Statesville are correctly left out.
- Recalculated each station's lowest temperature and the night it fell. Every printed number matches. The count of 47 of 55 stations at 32 or colder is right, and so are the Sunday and Monday night attributions.
- Recalculated the Monday to Wednesday soil averages. Every printed number matches, and Rocky Mount is correctly left out. The average change from last week is about -3.4 degrees, so 'three or four degrees cooler' holds.
- Sampled the shading at every good station on all four maps. The right colour step is there each time. At Wilmington (1.49) the dot sits on the 1.50 boundary, and its number is on the correct colour.
- Checked the legends. All colour steps are shown with the right colours, and the freeze, hard freeze, corn and cotton markers are in the right places.
- Checked the layout. Images are 1920 x 1080 RGB, text is inside title safe, the bug box is empty, and titles, dates and source line are correct. Each map has 14 to 20 numbers with no overlaps.
- Checked that the required ten towns appear on maps 1 to 3 and that ag stations appear under their own names on map 4.
- Counted the script at 190 words. Row times of 14, 11, 31 and 19 seconds add to 1:15 and match 150 words a minute. The freeze gets the most time and there is no forecast.
- Checked every figure and regional statement in the script and the message against the data. All are supported.
- Checked file names and the two-column form against the standard and last week's script. They match.

Inspector 2:

- Recomputed the 7-day rain, 30-day percent of normal, weekly low and 3-day soil average for every station from the CSV, applying the S/A/R/M flags. All 80 printed station values match.
- Station exclusions: Lumberton, Goldsboro, Oxford, Statesville and Rocky Mount are each left off the right maps for the stated reasons. Multi-day co-op totals at Murphy, Roxboro and Burnsville fall inside the window and were used correctly.
- Projected all stations in EPSG:32119 and sampled the map pixels around each one. Shading matches the correct color step at every station with good data; stations on a boundary show the correct step alongside its neighbor.
- Edge cases for color steps (Cullowhee 100, Plymouth 50, Mount Airy 74, Wilmington 1.49, Elizabeth City 49, Lake Wheeler 0.24) all fall in the right step.
- Layout: 1920x1080 RGB, everything inside title safe, bug box empty, and logo 280 px wide. Measured title, date, legend and source type sizes meet the standard, as do the title bar and shading colors.
- Each map carries 20 labeled stations. All ten always-show towns are on the rain and lows maps, only ag stations are on the soil map, and no labels overlap.
- Legends show every step, with freeze and hard freeze marked at 32 and 28, and corn and cotton minimums at 50 and 65. Titles are under 40 characters and dates are written out correctly.
- Script: 190 words, and row times 14+11+31+19 add to 75 seconds and match the word counts at about 150 words a minute. The freeze gets the most time, there is no forecast, and the form matches last week's.
- Script facts checked against the data: rain only on the weekend, mountains 1 to 3 inches, Sunday and Monday night lows by town, soil 3 to 4 degrees cooler than last week, no station at 65. All hold.
- Message claims checked: 47 of 55 stations at or below 32, the exclusion table, the labels set outside the state, and the file names. All are true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RAIN7 (Apr 9-15): highest 2.94 in. at Highlands, then Brevard 2.63, Mount Mitchell 2.21, Franklin 2.07; lowest 0.18 at Louisburg and 0.19 at Rocky Mount. Asheville 1.69, Boone 1.32, Charlotte 0.74, Greensboro 0.47, Raleigh (RDU) 0.22, Fayetteville 0.52, Wilmington 1.49, Greenville 0.35, Elizabeth City 0.39, Hatteras 0.81. Sum of daily precip\_in.
   - The work **agrees**
2. RAIN7 uses 54 of 56 stations. Goldsboro (R flags Apr 11-12) and Lumberton (missing Apr 13-14) are left out. Burnsville stays in at 1.27 in. because its S/S/A accumulation falls inside the week.
   - The work **agrees**
3. PCT30 (Mar 17-Apr 15 total over 30-day normal): highest Brevard 112%, Highlands 109%; lowest Rocky Mount 39%, Louisburg 41%, Lewiston 42%. Asheville 105, Boone 98, Charlotte 70, Greensboro 60, Raleigh 43, Fayetteville 58, Wilmington 92, Greenville 48, Elizabeth City 49, Hatteras 65. Nine stations are under 50%, all from the Triangle north and east; no station reaches 125%.
   - The work **agrees**
4. PCT30 uses 52 stations. Goldsboro, Lumberton, Oxford (6.31 in. on Mar 27 flagged R) and Statesville (missing Mar 19-20) are left out.
   - The work **agrees**
5. LOWS: 47 of 55 stations fell to 32 F or lower and 18 to 28 F or lower. Lowest Mount Mitchell 9, Banner Elk 19, Highlands 20, Boone 21. Asheville 27, Charlotte 32, Greensboro 30, Raleigh 32, Fayetteville 32, Wilmington 38, Greenville 33, Elizabeth City 35, Hatteras 45. Lumberton is left out (missing Apr 13-14).
   - The work **agrees**
6. Freeze timing: most mountain stations were coldest Monday morning, Apr 13; the Piedmont and Coastal Plain were coldest Tuesday morning, Apr 14. 20 stations were at or below 32 F on Monday and 47 on Tuesday.
   - The work **agrees**
7. SOIL4 (mean of Apr 13-15): 27 ag stations, with Rocky Mount left out (probe failed Apr 12). Coolest Mount Mitchell 37.0 and Banner Elk 44.6; Laurel Springs 46.9 and Waynesville 49.4 are also under the 50 F corn minimum. Lake Wheeler 57.3, Salisbury 55.2. Warmest Castle Hayne 61.8, so no station reaches the 65 F cotton minimum.
   - The work **agrees**
8. Script: one row per map in order, 1:15 total and about 180 to 195 words, longest time on the LOWS map, observed weather only with no forecast.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
