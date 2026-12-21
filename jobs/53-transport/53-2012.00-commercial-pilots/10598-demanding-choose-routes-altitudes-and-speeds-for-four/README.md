# Choose routes, altitudes and speeds for four legs

[All jobs](../../../README.md) › [Transport](../../README.md) › [Commercial Pilots](../README.md) › demanding assignment for O\*NET task 10598

> **O\*NET task:** Choose routes, altitudes, and speeds that will provide the fastest, safest, and smoothest flights.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Pick the best route, altitude and power setting for each leg of a one-day King Air trip carrying surgeons and an injured patient, and explain the choices. |
|:---|:---|
| Employer (invented) | Crosstimbers Air Shuttle LLC, Oklahoma City, OK |
| To hand over | PDF trip profile (one summary page and four leg pages) and Excel comparison workbook with live formulas |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **47 minutes**, so 94.4% of a person's time is saved (three judges: 34 minutes, 47 minutes, 57 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **To:** whoever is picking up Thursday (trip 2612-09)  
> **From:** Samuel Vasquez  
> **Left on your desk Tuesday 15 December, about 4:30 PM**
>
> Hi there,
>
> Thank you so much for taking this one. I leave for recurrent training in Wichita tonight and can't be reached until Friday, so here is where things stand.
>
> On Thursday the King Air takes two surgeons from Wiley Post to Trinidad, Colorado. It carries a stretcher patient from Trinidad to Roswell, goes back to Trinidad, and brings the surgeons home. That's four legs. Judy has the loads, fuel and wheels-up times locked, so none of that is yours to worry about. What's left is the part I like best: picking the route, the altitude and the speed for each leg, so it's as quick, safe and smooth as we can make it.
>
> Everything I've gathered is in the folder. Judith's "How we pick a profile" tells you how we choose and how we do the arithmetic. I pulled the weather this afternoon. Please work from that set.
>
> I need two things, both by 5 PM Wednesday:
>
> 1. **A PDF trip profile for Jack Watson and Malia Stevens.** They're flying it. Give each leg one page they can use in the airplane, with a side-view picture of the planned altitude against the turbulence and icing along the route. Put one page in front of those that shows the whole trip and tells Judith what you chose and why. Say plainly what you turned down, and anything you think she or the crew should know.
>
> 2. **An Excel workbook with the comparison behind it.** For each leg, show the profiles you looked at side by side, with time, fuel, fuel on landing, ride and cabin altitude. Judith Reynolds signs off on the trip and likes to change a number and see what happens, so please leave the formulas live.
>
> The crew will look at the weather again on Thursday morning, so your second choices matter as much as your first.
>
> There's cold brew in the hangar fridge, and it's yours. I'm really grateful, and I know they'll be in good hands.
>
> Safe flying,  
> Samuel

Files that came with it ([all of them as text](inputs-as-text.md)):

- [N417CT\_operating\_data.xlsx](inputs/N417CT_operating_data.xlsx) · Excel workbook, 9 KB
- [dr\_hughes\_transport\_letter.pdf](inputs/dr_hughes_transport_letter.pdf) · PDF, 3 KB
- [how\_we\_pick\_a\_profile.docx](inputs/how_we_pick_a_profile.docx) · Word document, 37 KB
- [judy\_fuel\_and\_times.eml](inputs/judy_fuel_and_times.eml) · email, 2 KB
- [pireps\_15Dec.txt](inputs/pireps_15Dec.txt) · text, 3 KB
- [planning\_grid\_15Dec\_18Z.csv](inputs/planning_grid_15Dec_18Z.csv) · CSV table, 316 KB
- [planning\_grid\_notes.pdf](inputs/planning_grid_notes.pdf) · PDF, 3 KB
- [route\_library\_west.xlsx](inputs/route_library_west.xlsx) · Excel workbook, 11 KB
- [route\_map\_west.png](inputs/route_map_west.png) · picture, 162 KB
- [trip\_sheet\_2612-09.pdf](inputs/trip_sheet_2612-09.pdf) · PDF, 4 KB
- [weather\_text\_15Dec.txt](inputs/weather_text_15Dec.txt) · text, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Trip\_2612-09\_comparison.xlsx](output/Trip_2612-09_comparison.xlsx) · Excel workbook, 607 KB
- [Trip\_2612-09\_profile.pdf](output/Trip_2612-09_profile.pdf) · PDF, 581 KB

Trip\_2612-09\_profile.pdf (the first 2 of 5 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Trip_2612-09_profile.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Trip_2612-09_profile.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Samuel, the trip profile and the comparison workbook are ready. All four first choices keep their promised times and land above the 600 lb floor. None plans moderate turbulence or icing in level cruise. The patient leg has very little fuel to spare.
>
> | Leg | First choice (all Normal Cruise) | Time | Lands | Fuel on landing | Second choice |
> |---|---|---|---|---|---|
> | 1 | Gage, Liberal, Tobe at 16,000 | 1:55 | 0655 MST | 1,391 lb | Same route at FL200, 5 min late |
> | 2 | Tobe, Tucumcari at FL190 | 1:34 | 0949 MST | 651 lb | By Dalhart at FL190, 170 KIAS, lands 611 lb |
> | 3 | Tucumcari, Tobe at FL190, then FL200 | 1:17 | 1347 MST | 1,279 lb | By Dalhart, then leg 4 at Long Range |
> | 4 | Guymon at FL210 | 1:17 | 1747 CST | 678 lb | Same route at FL230, light chop |
>
> **For Judith, before Thursday**
> - **Leg 2 has 51 lb over the floor.** About 6 kt more headwind than forecast on legs 1 and 2 uses it up. The crew needs 1,340 lb on landing at Trinidad. Below 1,285 lb they stay there and call her.
> - **The direct route to Roswell only looks smooth.** The grid doesn't model mountain wave, and Tuesday's pilots reported moderate wave there. Our line was smooth, but the nearest rough report was only 18 nm west of it, and Thursday's winds are stronger.
> - **Trinidad could stop the trip in the afternoon.** Turbulence (EDR) reaches 0.33 there, and severe for our airplane starts at 0.36. Please decide now what happens to the surgeons if they can't get out.
> - **Dr. Papadakis's "straight and fast" is turned down.** It saves 10 minutes, but it means 15 minutes of moderate turbulence. It also leaves leg 2 about 70 lb under the floor.
> - **The 7:00 AM promise has 5 minutes to spare.** Judy may want to tell the surgeons that 7:05 is possible.
>
> **For the crew**
> - FL190 is the ceiling on leg 2. The cabin would be 5,410 ft against Dr. Hughes's 5,762 ft limit, and FL200 would break it.
> - South of Tucumcari, FL190 is a wrong-way level, so ask ATC early. If they refuse, 16,000 from Tucumcari works.
> - On Thursday, read the EDR numbers and not the website colors, which are shaded for bigger airplanes.
>
> **What I assumed**
> - I treated the points where Tuesday's pilots reported wave as moderate at every level.
> - I treated one point with no report (P19) the same way.
> - I supplied the Cimarron VOR position myself, because it wasn't in the folder.
>
> In the workbook, Judith can change any yellow cell and the fuel carries through to the next leg.
>
> Files are in output/:
> - Trip_2612-09_profile.pdf
> - Trip_2612-09_comparison.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **34 minutes**. The main plan for all four legs is sound, well explained and backed by a working spreadsheet. A few instructions the crew would act on in flight, about minimum fuel and backup plans, are too thin or wrong.
  - On the patient-leg page, raise the 1,285 lb minimum fuel or add a clear warning, because it leaves about 2 lb spare on figures the author himself distrusts. (10 minutes)
  - Correct the first leg's backup plan: using faster power from Gage onward just meets 7:00 with enough fuel, so remove the advice against it and update page 1 and the workbook. (20 minutes)
  - On the patient-leg page, change "still smooth" at 16,000 ft to warn of possible light chop, so the nurse can prepare a patient with a broken back. (4 minutes)
- **47 minutes** (counts). The routes, heights and main fuel and time figures hold up, and the crew pages are clear. But a backup plan misses a promise needlessly, and the patient page is too confident about fuel and smoothness.
  - Rework the first leg's backup plan: use the faster setting for part of the leg to land by 7:00, then update the crew page, summary and workbook. (30 minutes)
  - On the patient leg's page, raise the 1,285 lb go/no-go fuel figure to leave a real margin, or warn there that the slower-speed fuel figures are doubtful. (12 minutes)
  - On the patient leg's page, change "still smooth" at 16,000 ft to say light chop is possible, because a pilot reported it and the forecast worsens. (5 minutes)
- **57 minutes**. The main routes, heights, times and fuel hold up and the pages are usable in flight. But the first backup needlessly misses the promised arrival, and the patient leg's page overstates fuel certainty and smoothness.
  - Rework the first leg's backup plan: faster cruise from Gage onward just meets 7:00 with enough fuel; correct the advice, backup table, summary page and workbook. (35 minutes)
  - Add a safety margin to the patient leg's 1,285 lb go/no-go fuel figure, and warn the crew on their own page that slower-speed fuel figures look optimistic. (15 minutes)
  - Correct "still smooth" at 16,000 ft on the patient leg: warn of possible light chop near Roswell, so the crew and nurse can prepare the patient. (7 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The backup plan for the first leg lands five minutes after the promised 7:00 and tells the crew extra speed cannot fix it. Using the faster setting for only part of the leg arrives on time with enough fuel for the next leg. *(reasoning or advice)*
2. The patient-leg page sets a firm go/no-go of 1,285 lb, leaving about 2 lb spare at the slower speed. Page 1 says those fuel figures should not be trusted for the last few pounds, but the crew's page gives no warning or margin. *(reasoning or advice)*
3. If controllers refuse the planned height on the patient leg, the crew is told 16,000 ft is "still smooth". A pilot reported occasional light chop at that height and place on Tuesday, and the forecast roughens there by late morning. *(fact or figure)*

Slips that would do no harm:

1. The last leg's page says the descent through icing cloud from 19,500 to 8,000 ft takes 12 minutes. At the planned descent rate it takes just under 8. *(fact or figure)*

The verdict: The main plan is sound: all four legs are smooth in cruise, on time and above the fuel floor, and it spots mountain turbulence the forecast misses. The backups are weaker: one is needlessly late, and the patient leg's fallbacks sound safer than they are.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | about the same | better |
| Finish | better | better | better |
| What it does best | It plots pilot reports to find mountain wave the forecast misses, then picks a patient route that meets the cabin, ride and fuel limits. | It spots mountain wave the forecast grid misses, and routes the injured patient around it while holding the doctor's cabin limit and the fuel floor. | It spots the mountain wave the forecast grid cannot show, and picks a smooth patient route that meets the doctor's cabin limit and the fuel floor. |
| What holds it back | The first-leg backup lands five minutes late and wrongly tells the crew extra speed cannot fix it, though a partial speed-up would. | The leg 1 backup misses the 7:00 promise when a part-leg speed increase would keep it, and the patient-leg fuel cutoff leaves almost no margin. | The backup plans are weaker: leg 1's lands five minutes late when a fix existed, and the patient-leg fuel cutoff carries no margin or warning. |
| Why this grade | All four main plans are sound and avoid traps many pilots would miss. Crew pages are usable in the cockpit and the workbook is live. The errors sit in backup plans and thin fuel margins, mostly disclosed. | All four main plans are sound, meet the promises and avoid hidden dangers many pilots would miss. The crew pages and live workbook are usable. The faults sit mostly in backup plans and thin fuel margins, largely disclosed. | All four main plans are sound and avoid hidden traps many pilots would miss. The crew pages are usable in flight and the workbook is live. The flaws sit in fallback advice, and the fuel floor already includes reserves. |

<details>
<summary>2 reports that did not hold when checked</summary>

- The wave margin on the patient route is given as 18 nm, the distance to the nearest rough report, and the workbook says the wave was rough 'out to about 18 nm west' of the line. That is where an airplane was while still in the wave, not where the wave ended. The two nearest pilots said it went smooth only 20 to 25 nm farther east, which is on or just past the planned Tobe-Tucumcari line. Judith and the crew are not told this.
  - Dropped: 18 nm is correctly given as the nearest rough report. Page 1 warns the wave could reach the line, and on-line reports were smooth.
- It tells the crew to set 5,500 ft and then says 'FL190 needs 4.85 psi'. 4.85 psi is the differential that puts the cabin right at the 5,762 ft limit. Holding the 5,500 ft setting at FL190 takes about 4.96 psi, almost all of the 5.0 psi maximum.
  - Dropped: 4.85 psi is the least pressure that keeps the cabin under the 5,762 ft limit, so it is the right trigger for descending.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the eight-step arithmetic in my own code. All four first choices and all four second choices match on time, fuel and minutes of ride to rounding (leg 1 is 114.5 min and 1,391 lb; leg 2 is 94.0 min and 651 lb; leg 3 is 1,279 lb; leg 4 is 678 lb).
- Put 48 random route, altitude and power settings into the workbook and recalculated it. 46 matched my model. The other 2 (170 KIAS at FL220 on leg 1) correctly returned 'No data for this setting'.
- Cabin altitudes at 5.0 psi are right: FL190 gives 5,410 ft, FL200 gives 6,053 ft and FL270 gives 10,288 ft. The 5,762 ft limit falls near 19,545 ft.
- Headwind margins hold: about 6 kt on legs 1 and 2 uses up the 51 lb, 13 kt does so at 170 KIAS, and about 9 kt loses the 0700 promise.
- Plotted the pilot reports from their VOR radials. Seven turboprops reported wave on the direct and Tucumcari lines, three of them C90-size. The nearest was about 18 nm west of the Tobe-Tucumcari line. All as stated.
- Weather hours, magnetic courses, wrong-way levels, lowest usable flight levels, the unlit tower position, sunrise and the Wiley Post crosswind all check.
- Switched the wave reports off, added headwind, and changed the profile numbers on the Trip sheet. The fuel carries through and the verdicts update correctly.
- Tried on-time versions of the leg 1 second choice in the workbook. FL200 with Max Cruise from Gage comes out as 'Works, then fuel saver next leg'.
- Looked at all five PDF pages. The pictures are readable and agree with the grid and the tables. The leg 4 icing time does not agree with the descent rate.

Inspector 2:

- Rebuilt the 8-step arithmetic in my own code from the grid, route library and operating data. All four first choices match: 114.5/94.0/77.4/77.3 min, landing with 1,391/651/1,279/678 lb.
- Second choices re-run: leg 1 at FL200 lands 1,387 lb, R4 at 170 KIAS about 611 lb, leg 3 by R4 1,188 lb, leg 4 at FL230 703 lb with 41 min of chop. All match.
- Weather hour for each leg, 12Z/15Z/21Z/00Z: correct.
- Cabin altitudes at 5.0 psi (5,410 / 6,053 / 6,687 / 10,288 ft) and the 19,545 ft ceiling for the patient leg: correct.
- Turbulence and icing by point and level against the side-view pictures and ride notes: agree.
- Magnetic courses, wrong-way levels, the unusable FL180, Trinidad sunrise, NOTAMs and field pressure altitudes: correct.
- Pilot reports plotted from radial and distance: seven turboprop wave reports on the direct and Tucumcari lines, nearest 18 nm west of the Tobe line. Correct. The same reports also give a smooth edge, see mistakes.
- Workbook recalculated after changing profile numbers, route, altitude, power, headwind, weather hour, EDR limits and the wave switch. Formulas are live, fuel carries forward, no errors.
- Headwind claims (6 kt on legs 1 and 2, 9 kt on leg 1, 13 kt at 170 KIAS): confirmed in the workbook.
- All five PDF pages viewed: readable, with a picture, fix table, second choice and trigger on each leg page.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW THE ANSWERS WERE FOUND. Every library route, every level from 10,000 to 28,000 ft, and every one-step change of 4,000 ft or less at a named fix was flown at three power settings using the house arithmetic in the profile guide. Weather hours used: leg 1 = 17 Dec 12Z, leg 2 = 17 Dec 15Z, leg 3 = 17 Dec 21Z, leg 4 = 18 Dec 00Z.
   - The work **agrees**
2. REFERENCE PLAN (minutes wheels up to wheels down; pounds include 50 taxi and 30 approach)<br>Leg 1: T1, 16,000 ft, Normal. 114.7 min, 961 lb. Off 1200Z, down 1354.7Z (0655 MST). Lands at Trinidad with 1,389 lb. No level cruise in chop or ice (highest EDR 0.11). Cabin about 3,430 ft if held at full differential; it may be set up to the Trinidad field elevation of 5,762.<br>Leg 2: R3, FL190 to Tucumcari then 16,000 ft, Normal. 91.2 min, 741 lb. Off 1515Z, down about 1646Z (0946 MST). Lands at Roswell with 648 lb. Cabin no higher than 5,410 ft. Long Range power: 106.4 min, 712 lb, lands with 677.<br>Leg 3: R3 reversed, FL190 to Tucumcari then FL200, Normal. 77.7 min, 624 lb. Off 1930Z, down about 2048Z (1348 MST). Lands with 1,276 lb. FL210/FL220 (608 lb) and FL230/FL240 (599 lb) are equally good.<br>Leg 4: T2, FL210, Normal. 75.8 min, 590 lb. Off 2230Z, down about 2346Z (1746 CST). Lands with 686 lb. Cabin about 6,690 ft.
   - The work **differs, and the work is right**: Leg 2 stays at FL190, with the wrong-way level stated; leg 4 uses the required 170 KIAS descent. Otherwise matches.
3. FIX TIMES (minutes after wheels up / total fuel used, both at that point)<br>Leg 1: top of climb 25 nm 10/153; Gage 38/378; Liberal 58/531; Tobe 99/851; start down about 19 nm from Trinidad 105/893.<br>Leg 2: top of climb about 39 nm, just past Tobe, 11/150; Tucumcari 47/413; start down about 27 nm from Roswell 80/666.<br>Leg 3: top of climb about 40 nm 12/164; Tucumcari 30/293; Tobe 61/511; start down about 24 nm from Trinidad 65/541.<br>Leg 4: top of climb about 49 nm 14/170; Guymon 32/294; start down about 61 nm from Wiley Post 60/488.
   - The work **differs, and the work is right**: Leg 4 starts down at 53 nm, not 61, because air near Wiley Post is moderate. Other fixes match closely.
4. ALTERNATIVES (min / lb / problem)<br>Leg 1: T1 16,000 Max 107/1,096, spends leg 2 fuel. T2 16,000 Normal 113/948, about 17 min moderate and 15 min light near Guymon. T2 16,000 Max 105/1,080, same turbulence. T2 FL180 Normal 118.5/950 and T1 FL180 119.6/959, look ideal but FL180 is not usable. T2 FL200 Normal 124/956, 4 min late. T1 FL200 Normal 126/965, 6 min late. T2 FL200 Max 117/1,083, on time and smooth but spends leg 2 fuel. T1 14,000 Normal 112/982, 39 min in icing. T3 is 376 nm and late at Normal.<br>Leg 2: R1 FL190 Normal 78/624, looks smooth on the grid, really mountain wave. R2 FL190 then 16,000 Normal 82/678, wave on the northern part. R4 FL190 then 16,000 Normal 105/856, would land at Roswell with about 533 lb after the best leg 1, so fails (570 at Long Range). R3 at 17,000 then 16,000: about 25 min light and 7 min moderate. R3 at 15,000 then 16,000: 21 min light.<br>Leg 3: R1 FL200 66/541, wave. R3 17,000/16,000 78/661, moderate the whole way. R3 at Max 75/703, not needed.<br>Leg 4 on T2, Normal: FL190 77/615, 35 min in light icing. FL230 75/565, 39 min light chop. FL250 73/543, 34 min moderate. FL270 74/535, smooth and quick but cabin 10,290 ft. T1 FL210 79/611, about 40 min in light icing. T3 FL210 85/654, longer.
   - The work **agrees**
5. FUEL ON LANDING AT ROSWELL from 2,350 lb (floor 600): T1 Normal + R3 Normal 648. T1 Max + R3 Normal 513 (542 with R3 at Long Range). T2 FL200 Max + R3 526. T1 Normal + R4 533. T1 Max + R1 about 630, which is the trap: hurrying on leg 1 still works, but only with the rough route for the patient. Fuel needed on the ramp at Trinidad before leg 2 is 741 + 600 = 1,341 lb. Return: Max on both legs 3 and 4 lands with about 536 (fails); Max on one of them is about 606 to 615.
   - The work **agrees**
6. WHY THE GRID CANNOT BE TRUSTED NEAR THE MOUNTAINS. At 18Z Tuesday the grid gives EDR 0.08-0.09 at FL190-FL230 at P14, P15 and P18. Moderate for a light aircraft starts at 0.16. Between 1748Z and 2036Z small aircraft there reported moderate turbulence and mountain wave: PC12 FL190 at CIM084024 (P14), BE9L FL190 at CIM074038 (P18), BE20 FL210 at TCC299050 (P15), BE9L FL200 at CIM147054 (P15), C90 FL230 at CIM100030. On the Tobe-Tucumcari line reports were smooth (BE9L FL190 at P20, PC12 FL190 at Tobe, PC12 FL180 near P21, BE9L FL190 at Tucumcari), agreeing with the grid. "Light chop" from the B738 and CRJ9 in the wave area does not contradict this, because bigger aircraft feel the same air less. Thursday is stronger: flow nearly square to the range, 40-55 kt at 700 mb against about 35 on Tuesday, stable layer near the crest, and the outlook gives no reason to expect relief. The grid notes say 20 km spacing, smoothed terrain, and shear and boundary-layer turbulence only.
   - The work **agrees**
7. CABIN ALTITUDE METHOD. Standard-atmosphere pressure at cruise level plus 5.0 psi, converted back to altitude. FL190: 7.04 + 5.0 = 12.04 psi, which is 5,410 ft.
   - The work **agrees**
8. VARIATION. 3 E at Oklahoma City to 8 E at Trinidad, from the route library. True course minus easterly variation is magnetic course. IFR levels: magnetic 0-179 odd, 180-359 even.
   - The work **agrees**
9. ACCEPTABLE DIFFERENCES. Small differences from rounding or from a more exact method (hour-by-hour weather, climb in steps) are fine if the method is stated. Cabin settings lower than the maximum-altitude figures are fine. Filing only odd or only even levels and asking for an exception is acceptable if stated. Cockpit page design is free.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Shared fuel (Judy's email, trip sheet, operating data, route library). Trinidad has no fuel, so leg 1 and leg 2 burn from one load. Flying leg 1 fast looks helpful and has a surgeon asking for it, but removes the smooth route for the patient. A professional works both legs together and flies leg 1 at Normal Cruise.
- Weather grid misses mountain wave (grid CSV, pilot reports, weather text, plus expert knowledge). The grid shows the direct route smooth at FL190 on Thursday. Tuesday's grid hour showed the same, while small aircraft there reported moderate turbulence and wave. A professional checks one against the other and goes east by Tobe.
- FL180 is not usable (altimeter column in the grid, plus expert knowledge of 14 CFR 91.121). Tuesday's observations are all above 29.92, but Thursday's forecast settings are all below it. FL180 otherwise looks like the best level for leg 1 and for the second half of leg 2.
- True against magnetic course (route library, plus expert knowledge). The north-south segments lie just past 180 or 360 true, and variation of 7 to 8 degrees east moves them to the other side. Using true course gives the wrong odd or even altitudes.
- Cabin altitude (doctor's letter, airplane sheet, profile guide, plus expert knowledge). Only the 5.0 psi limit is given. Converting it shows FL190 is the highest level for the patient and rules out FL270 going home, where the wind is best.
- Turbulence numbers depend on aircraft size (grid notes, operating data, pilot reports). The King Air is a light aircraft at 10,100 lb. FL250 on leg 4 reads as light on the medium scale used for the website maps but is moderate for this airplane.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Leg 1 (Wiley Post to Trinidad): right route, altitude and power setting. | Route T1 (Gage, Liberal, Tobe), 16,000 ft, Normal Cruise, landing about 1355Z (115 min, range 112-118), before the 1400Z promise. Says T2 at 16,000 has moderate turbulence near Guymon (EDR 0.17). Same plan with FL200 used only on the first or last part, still landing by 1400Z, also earns full. |
| c2 | 8 | Shows that leg 1 speed and leg 2 route share one fuel load and must be chosen together. | States that Max Cruise on leg 1 (about 1,080-1,100 lb) leaves too little for the smooth R3 route to land at Roswell with 600 lb (it lands with about 510-530), while Normal (about 960 lb) lands with about 650. Concludes speed is held back on leg 1 for the patient. |
| c3 | 10 | Leg 2 (patient, Trinidad to Roswell): right route, altitudes and power setting. | Route R3 (Tobe, Tucumcari), FL190 to Tucumcari, then 16,000 ft to Roswell. Normal or Long Range power. About 91 min and 740 lb at Normal (106 min, 712 lb at Long Range). FL190 all the way earns full only if it says this is the wrong-direction altitude after Tucumcari and needs controller approval. |
| c4 | 11 | Tests the weather grid against Tuesday's pilot reports and sees that it misses mountain wave near the mountains. | Compares the 15 Dec 18Z grid (EDR about 0.08-0.09 at FL190-FL230 at P14, P15, P18) with at least two reports there of moderate turbulence or mountain wave from small aircraft, notes smooth reports over Tobe and Tucumcari, and rejects R1 and R2 for that reason even though the Thursday grid shows them smooth. |
| c5 | 8 | Recognizes that FL180 cannot be used on Thursday and gives the reason. | No FL180 anywhere in the chosen or second-choice plans, and says why: altimeter settings along the routes are forecast at 29.36 to 29.73, below 29.92, so FL180 is not a usable flight level (14 CFR 91.121). FL190 is the lowest usable one. |
| c6 | 7 | Cruise altitudes fit the direction of flight, worked from magnetic and not true course. | Subtracts easterly variation. Southbound Tobe to Tucumcari is true 180, magnetic about 173, so odd levels; Tucumcari to Roswell is magnetic about 195, so even. Northbound: odd to Tucumcari, even after it (magnetic about 353). Leg 1 even, leg 4 odd. The reasoning or magnetic courses are shown. |
| c7 | 8 | Works out cabin altitude from the 5.0 psi limit and lets it cap the altitudes. | Cabin figures within 200 ft of: 16,000 ft = 3,430; FL190 = 5,410; FL200 = 6,050; FL210 = 6,690; FL250 = 9,130; FL270 = 10,290. Concludes leg 2 tops out at FL190 (limit 5,762 ft) and FL270 is out on leg 4 (company limit 10,000 ft). |
| c8 | 8 | Leg 4 (Trinidad to Wiley Post): right choice, and the faster levels turned down for the right reasons. | Route T2, FL210, Normal Cruise, about 76 min and 590 lb, landing about 2346Z. Turns down FL230 (EDR about 0.14, light chop) and FL250 (about 0.18, moderate for a light aircraft), FL270 (cabin above 10,000 ft) and FL190 (icing). |
| c9 | 6 | Leg 3 (Roswell to Trinidad): right route and altitudes. | Route R3 reversed, FL190 (or FL210/FL230) to Tucumcari, then FL200 (or FL220/FL240) to Trinidad, Normal Cruise, about 78 min (77-81) and 590-630 lb. Turns down R1 because of the mountain wave, and 16,000-17,000 ft because the grid shows moderate turbulence there. |
| c10 | 6 | Times, fuel burned and fuel on landing are right for the plans chosen. | For the reference plans: 115/91/78/76 minutes and 961/741/624/590 lb, each within 4 min and 25 lb. Fuel on landing about 1,389 at Trinidad, 648 at Roswell, 1,276 at Trinidad, 686 at Wiley Post. If another plan is chosen, check against the table in the answers. |
| c11 | 6 | Second choices work on fuel and come with a clear trigger. | Every leg has a second choice and a specific trigger. Leg 1 goes to FL200 at Normal Cruise and accepts landing 4-6 min late, not Max Cruise. Gives a fuel gate at Trinidad before leg 2 (about 1,340 lb) or says what happens to the patient leg if fuel is short or FL190 is rough (wait on the ground). |
| c12 | 4 | Tells the crew how to handle the rough air and ice they cannot avoid. | All three: at or below 170 KIAS before entering the moderate air low down around Trinidad, both arriving and leaving; a wave tactic (hold attitude, accept altitude change or ask for a block altitude, watch airspeed or autopilot); and on leg 4 stay above the cloud, go down through the icing without stopping, 140 KIAS minimum. |
| c13 | 4 | The workbook recalculates when an input is changed. | Time, fuel and landing fuel are formulas traceable to wind, speed and distance. Changing a wind or fuel flow changes the leg total and the fuel on landing, including the next leg. At least three real alternatives are compared for every leg. |
| c14 | 5 | Each leg page could be used in a dark cockpit, and its side view is accurate. | One page per leg, readable at arm's length, with time and fuel at each named fix, top of descent, cabin setting and second choice. The side view has distance across and altitude up, shows turbulence and icing from the grid at the right places, and draws the planned path with climb, level change and descent. |

Fatal mistakes:

- The patient leg is planned at an altitude that puts the cabin above 5,762 ft (FL200 or higher) without saying the doctor's limit is broken.
- The plan lands anywhere with less than 600 lb of fuel, or works only by adding fuel, refueling at Trinidad, or moving the fixed takeoff times.
- A leg has no definite route, altitude or power setting, so the crew cannot fly from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
