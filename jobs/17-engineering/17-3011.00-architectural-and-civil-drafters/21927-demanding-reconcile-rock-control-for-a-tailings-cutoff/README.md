# Reconcile rock control for a tailings cutoff wall

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Architectural and Civil Drafters](../README.md) › demanding assignment for O\*NET task 21927

> **O\*NET task:** Correlate, interpret, and modify data obtained from topographical surveys, well logs, and geophysical prospecting reports.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine old and new drilling, geophysics, survey and well records into one reliable bedrock data set for an underground wall at a copper mine. |
|:---|:---|
| Employer (invented) | Mesa Quemada Copper Company, Tucson, AZ |
| To hand over | Excel workbook, CSV point file and two-page Word memo |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 34) |
| Left for a person after the AI | **18 minutes**, so 99.1% of a person's time is saved (three judges: nothing, 18 minutes, 25 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 15 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Beverly Oliver, Supervisor, Civil Design and Survey  
> **To:** Tariq Hudson  
> **Date:** Monday, March 9, 2026  
> **Subject:** TSF-4 cutoff wall: rock control for Vernon
>
> Tariq,
>
> Vernon's group starts sizing the TSF-4 east toe cutoff wall next week. They need one set of rock control. The folder has the survey, the drilling from 1974 to last month, SSG's geophysics, the state well records and the piezometers. Reconcile all of it into one data set. Vernon's February 24 email is the design basis and his definitions govern.
>
> Everything goes out in NAD83 Arizona Central, international feet, and NAVD88, stationed on layout C.
>
> I want three files.
>
> **1. TSF4-CW_rock_control.xlsx**, three sheets:
> - *Control*: one row for every hole, probe, well and refraction pick. Northing, easting, station, offset, ground elevation, top of weathered rock, top of competent rock, groundwater where there is any, whether you used it, and why or why not.
> - *Profile*: every 50 ft from 0+00 to 21+00. Existing ground, groundwater, top of weathered rock where the data support it, and top of competent rock as one best elevation with a low and a high. Say what each number rests on.
> - *Changes*: every value that differs from its source document. What it was, what it is now, why.
>
> **2. TSF4-CW_TCR.csv**, for Civil 3D: point, northing, easting, elevation, description. Comma delimited, no header. Only the top of competent rock points you would build the surface from.
>
> **3. TSF4-CW_memo.docx**, two pages at most, to Vernon with a copy to Katherine Williams. Tell them what the rock does along the wall, what they need to know before they size it, how you settled the sources, how far each reach can be trusted, and where the additional holes should go and how deep.
>
> Where two sources disagree I want a decision and the reason for it. I will pick stations and trace them back to the source documents, and I expect every one to trace.
>
> No drawings. Juan will draft the sheets from your files once Vernon accepts them.
>
> On my desk by noon Friday.
>
> Beverly

Files that came with it ([all of them as text](inputs-as-text.md)):

- [1988\_auger\_probes.csv](inputs/1988_auger_probes.csv) · CSV table, 1 KB
- [2026-02-24\_Lockhart\_design\_basis.eml](inputs/2026-02-24_Lockhart_design_basis.eml) · email, 2 KB
- [ADWR\_well\_records.pdf](inputs/ADWR_well_records.pdf) · PDF, 3 KB · marked "simulated" for this repository
- [CW\_alignment\_report.txt](inputs/CW_alignment_report.txt) · text, 1 KB
- [CW\_borings\_2025-26\_logs.pdf](inputs/CW_borings_2025-26_logs.pdf) · PDF, 57 KB
- [DH-74\_series\_logs\_scan.pdf](inputs/DH-74_series_logs_scan.pdf) · PDF, 793 KB
- [QMG\_control\_ties.xlsx](inputs/QMG_control_ties.xlsx) · Excel workbook, 6 KB
- [SSG-25-118\_AppA\_picks.csv](inputs/SSG-25-118_AppA_picks.csv) · CSV table, 2 KB
- [SSG-25-118\_geophysics\_report.pdf](inputs/SSG-25-118_geophysics_report.pdf) · PDF, 250 KB
- [TSF4-CW\_base.dxf](inputs/TSF4-CW_base.dxf) · CAD drawing (DXF), 181 KB
- [TSF4-CW\_topo\_2026-01.csv](inputs/TSF4-CW_topo_2026-01.csv) · CSV table, 41 KB
- [TSF4\_piezometers.xlsx](inputs/TSF4_piezometers.xlsx) · Excel workbook, 10 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TSF4-CW\_memo.docx](output/TSF4-CW_memo.docx) · Word document, 40 KB
- [TSF4-CW\_rock\_control.xlsx](output/TSF4-CW_rock_control.xlsx) · Excel workbook, 72 KB
- [TSF4-CW\_TCR.csv](output/TSF4-CW_TCR.csv) · CSV table, 5 KB

TSF4-CW\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TSF4-CW_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="TSF4-CW_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Beverly,
>
> The three files are done. Vernon should see one result first: the 130 ft clamshell does not reach the toe everywhere.
>
> On the best estimate, the toe is more than 130 ft below platform from about 13+90 to 15+76. The deepest point is 139 ft, at 14+66. DH-74-4, drilled in 1974, puts the toe at 134 ft in that reach. At the high end of my range the problem goes away. At the low end it grows to about 13+63 to 16+15. The memo asks Vernon not to fix depth or method there until a new hole at 14+65 is in.
>
> **Calls you may be asked about**
> - **SSG's rock from 1+50 to 6+00 is rejected.** It is caliche, 43 to 57 ft above competent rock in the two holes drilled there.
> - **SSG's depths from 8+90 to 17+11 are multiplied by 1.12.** Their refraction reads 10 to 14 ft shallow there against three holes. The deepest elevations rest on this factor, and the first new hole tests it.
> - **CW-25-05 does not prove competent rock.** It stopped after 2 ft of hard core, and Vernon's definition needs 5 ft. I used it only as a high limit.
> - **Two source errors are corrected.** The CW-25-07 log elevation is 10 ft high. PZ-5 water levels since December are 8.5 ft low. Caleb should reissue both.
> - **The low and high values are my judgment.** The rule for each is at the top of the *Profile* sheet.
>
> **Check before it goes out**
> - **The CSV has two sets of points.** The 5001–5039 points are the accepted rock points at their real locations. The 38 points in the 6000s repeat those elevations square across to the wall line. Without them, the surface reads 8 ft too high at 14+65 and up to 18 ft off near the fault. If you want measured points only, delete the 6000s and have Juan take the wall line from *Profile*.
> - **Some *Profile* cells are limited.** Top of weathered rock is marked "not supported" at six stations: 2+00 to 3+00 and 11+50 to 12+50. Groundwater east of 18+00 is extrapolated, because there is no piezometer there.
> - **I used the March 4 water levels, which Caleb read.** They agree with Marisol's February 18 round within 0.05 ft.
> - **The memo is from Tariq, dated March 13.** Change that if you want it under your name.
>
> The three proposed holes are at 14+65, 8+20 and 2+30. They total 310 ft planned and 350 ft at most, against the 360 ft on the purchase order.
>
> Files are in output/:
> - TSF4-CW_rock_control.xlsx
> - TSF4-CW_TCR.csv
> - TSF4-CW_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The rock data, profile and point file trace to their sources. The memo's slips on range and well casing change no action: it already says to wait for a new hole, deep enough to settle the question, and to find the well.
- **18 minutes** (counts). The rock data, profile and point file are sound and traceable. But the memo's opening makes the costly deep stretch look better than the workbook supports, and the engineer and budget holder will rely on it. Short wording fixes cure that.
  - In the memo, say the deepest stretch could go deeper than 139 ft: the electrical survey suggests beyond about 144 ft, and the workbook's low case is about 151 ft. (10 minutes)
  - Correct the memo's opening and the cover message: even in the best case, a short stretch near 15+29 to 15+46 still slightly exceeds the 130 ft digging limit. (8 minutes)
- **25 minutes**. The rock data, profile and point file are sound and traceable. But the memo's opening makes the costly deep stretch look more hopeful than the workbook does, and the engineer sizes and budgets from that. Two short wording fixes cure it.
  - Tell Vernon in the memo that the electrical survey near the deepest point suggests rock at least 5 ft lower, so the wall could pass 144 ft. (15 minutes)
  - Correct the memo and cover message where they say the over-130-ft problem disappears at the high end; a short stretch near 15+29 to 15+46 stays slightly over. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo and cover message say that at the high end of the rock range no wall is deeper than 130 ft. By the workbook's own range rule, about 18 ft of wall near 15+29 to 15+46 still is, by up to 1.6 ft. *(fact or figure)*
2. The memo gives 139 ft as the deepest point and warns only that rock could be higher. It omits that the electrical survey there suggests rock at least 5 ft deeper, putting the wall bottom beyond about 144 ft. *(missing)*

Slips that would do no harm:

1. The memo tells the reader to find an old well's casing "210 ft deep". The state record shows steel casing only to 95 ft, with open hole from there to 210 ft. *(fact or figure)*

The verdict: The survey, drilling and geophysics are reconciled correctly and traceably, and the memo rightly leads with the stretch too deep for the budgeted clamshell. However, it overstates the chance that this problem disappears and omits evidence that the deepest rock may be deeper still.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It reconciles every conflicting source into one traceable rock surface and opens with the costly finding that the clamshell cannot reach the toe everywhere. | It reconciles every conflicting source with a stated decision and reason, and leads with the stretch where the budgeted digger cannot reach. | It reconciles fifty years of conflicting survey, drilling and geophysics into one traceable rock surface and leads with the clamshell not reaching the toe. |
| What holds it back | The memo understates depth risk in the deepest reach, wrongly saying the problem vanishes at the high end and omitting electrical survey evidence of deeper rock. | The memo understates the deep stretch: it omits survey evidence of deeper rock and wrongly says the problem vanishes at the high end. | It understates the deep reach, saying the problem vanishes at the high end and omitting electrical survey evidence that rock there may be deeper. |
| Why this grade | It catches source traps many would miss: a mistyped elevation, wrong water levels, false rock and slanted holes. Its overstatements about the deepest reach are small, and the memo already holds that decision until a new hole is drilled. | It catches the false rock layer, wrong elevations, tilted holes and shallow survey depths that many would miss, and every figure traces to its source. The memo's slips barely matter because it holds the decision for a new hole. | It catches the traps most people would miss: false rock, inclined holes, a ten-foot log error and shallow seismic readings. The overstatements about the deepest stretch matter, but the memo already says to hold that design until drilled. |

<details>
<summary>1 report that did not hold when checked</summary>

- Groundwater is taken from the March 4, 2026 readings by C. Stallworth. Vernon's design basis says to use the regional table "from Marisol's latest round", which is February 18, 2026 (M. Begay). Beverly said his definitions govern. The switch is disclosed, but no reason is given for departing from the instruction.
  - Dropped: It used the newest regional round, disclosed this in memo and message, and showed agreement with February 18 within 0.05 ft. A reasonable choice with no effect.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted mine grid to state plane on six monuments, with QM-12 left out: same constants, worst residual 0.02 ft, +2.34 ft datum shift. QM-12 misfit of 1.7 ft in plan and 0.95 ft in elevation confirmed.
- Recomputed station and offset for every hole, probe and refraction pick: all match. UTM conversions of the two state wells match.
- Worked DH-74-3 and DH-74-4 down the acid-bottle dips: TCR at el 2,994.8 at 8+38.8 and el 2,946.1 at 15+63.6, as submitted.
- Read all nine modern log pages and five 1974 sheets against Vernon's items 1 and 2: every TWR and TCR depth is right. That includes 48 ft in CW-25-03, 58 ft in CW-25-06, CW-25-05 not proven and DH-74-2 not reached.
- Checked refraction unit and datum conversion, the caliche rejection and the 1.12 factor (1.13, 1.10, 1.13): all reproduce.
- Rebuilt the ground surface from the topo points: 42 of 43 Profile ground elevations agree within 0.1 ft. Station 13+00 sits on the pad crest and 3,074.4 is reasonable there.
- Recomputed Profile TCR and toe depth: over 130 ft from 13+90 to 15+76, deepest 139 ft at 14+66, as stated.
- Applied the sheet's own HIGH rule between the 50 ft stations: the toe is still over 130 ft from about 15+29 to 15+46, which contradicts the memo.
- Triangulated the CSV with and without the 6000-series points: the 8 ft error at 14+65 and 18 ft error near the fault are confirmed. With both sets it matches Profile.
- Checked CSV format and values against Control: 77 rows, 5 fields, no header, all values match.
- Recomputed ERT check levels at 160 ohm-m: the Profile notes agree.
- Checked piezometer levels: PZ-5 riser correction and perched PZ-2S are right. The round used is March 4 (Stallworth), not Marisol's.
- Checked drill hole coordinates, depths and the 310 and 350 ft totals against the 360 ft order: correct.
- Looked at both memo page images and three of the fourteen workbook page images (pp. 1, 6 and 11): the memo is two pages, nothing was unreadable, and there are no error values in the workbook.

Inspector 2:

- Refit the mine grid to state plane on six monuments: rotation 21.633 deg, scale 0.999818, worst residual 0.02 ft, +2.34 ft datum shift; QM-12 misses by 1.71 ft in plan and 0.95 ft in elevation. All match.
- Recomputed station, offset, coordinates and elevations for all borings, 1974 holes, probes and 44 refraction picks (metres to international feet, +93.22 ft ellipsoid shift). All match within rounding.
- Worked DH-74-3 and DH-74-4 down their acid-bottle dips: TCR 2,994.8 at 8+38.8 and 2,946.15 at 15+63.6. Both match.
- Applied Vernon's item 1 to every log: CW-25-03 at 48 ft, CW-25-06 at 58 ft, CW-25-05 not proven, DH-74-2 not reached. All correct.
- Checked CW-25-07 elevation (topo pt 2127 = 3,077.38) and the PZ-5 +8.50 ft riser correction (topo pt 2132 = 3,077.07). Both corrections are right.
- Rebuilt the 1.12 factor from CW-25-04, CW-26-08 and DH-74-4: mean 1.12. Correct.
- Built a ground TIN from the January topo: Profile ground agrees within 0.05 ft, except 0.6 ft at 13+00 beside the pad edge, which is a triangulation choice.
- Re-interpolated best TCR and dig depth at 1 ft steps: over 130 ft from 13+90 to 15+76, maximum 139.05 ft at 14+66. Matches.
- Applied the workbook's HIGH rule at 1 ft steps through the deep reach: the toe is still over 130 ft from about 15+29 to 15+47. This contradicts the memo.
- Built Civil 3D-type surfaces from the CSV: without the 6000s the wall line is 7.9 ft high at 14+65 and 17.9 ft off at 7+92; with them it matches Profile. Claims are true.
- Computed the 160 ohm-m depth at the ERT soundings: agrees with TCR near CW-26-08, 16+13 and 17+11, but at 14+82 it is never reached by 131 ft.
- Checked proposed hole coordinates, expected depths and footage (310 ft planned, 350 ft maximum, 360 ft on the PO). Correct.
- Converted the state well UTM positions to Arizona Central. Match.
- Checked memo facts against the well record: the casing depth is misquoted.
- Looked at the memo pages and a sample of the workbook pages: the memo is two pages and the pages viewed are readable; all three files are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. TCR means top of competent rock. All elevations are NAVD88 feet. METHOD. (1) Fit the mine grid to state plane on six monuments without QM-12: rotation 21.63 degrees, scale 0.999818; add 2.34 ft to 1929 elevations. (2) Ellipsoid height minus NAVD88 is -93.2 ft, so SSG ground in NAVD88 is h in feet plus 93.2. It matches the January topo everywhere except on the pad, where it is about 8 ft lower. (3) Inclined holes: DH-74-3 vertical depth to competent rock 72.5 ft, horizontal throw 44.5 ft; DH-74-4 vertical depth 120.9 ft, throw 78.8 ft. HOLES, station and TCR: CW-25-01 0+40 3010.9; CW-25-02 3+60 2993.9; DH-74-1 5+60 3007.9; CW-25-03 7+60 3021.8; DH-74-3 8+39 2994.8 (on the fault plane, so it may be in or out of the CSV); CW-25-04 9+10 2983.2; CW-26-08 13+30 2957.9; DH-74-4 15+64 2946.2; CW-25-06 18+00 3013.6; DH-74-5 19+15 3029.6; CW-25-07 20+30 3042.4. Limits only: CW-25-05 14+60; DH-74-2 10+60 below 2983.2. WEATHERED ROCK in holes: CW-25-01 3029.9; CW-25-02 3012.9; DH-74-1 3024.9; CW-25-03 3042.3; CW-25-04 3007.2; DH-74-2 3000.7; CW-26-08 2989.4; CW-25-05 2977.0; DH-74-4 2986.1; CW-25-06 3034.6; DH-74-5 3047.6; CW-25-07 3060.4. SEISMIC CHECK, true depth against SSG depth from original ground: CW-25-01 68.1/67.9; CW-25-03 48.1/49.1; CW-25-06 57.9/58.6; DH-74-5 45.0/45.0; CW-25-07 35.5/35.3; CW-25-04 84.4/74.3; CW-26-08 108.3/98.1; DH-74-4 120.9/107.3. Ratios are 0.98 to 1.00 at the ends and 1.10 to 1.14 in the middle. The table below uses 1.125 in the middle. An added 11 ft, or a correction worked out from layer thickness, is equally acceptable. PROFILE. Trench depth is January ground to TCR plus 5 ft. 0+00: ground 3079.3, water 3023.5, TCR 3012.3, trench depth 72; 0+50: ground 3078.9, water 3023.5, TCR 3010.2, trench depth 74; 1+00: ground 3078.5, water 3023.4, TCR 3006.9, trench depth 77; 1+50: ground 3077.8, water 3023.3, TCR 3004.3, trench depth 78; 2+00: ground 3076.9, water 3023.2, TCR 3001.8, trench depth 80; 2+50: ground 3076.2, water 3023.1, TCR 2999.4, trench depth 82; 3+00: ground 3075.7, water 3023.0, TCR 2996.9, trench depth 84; 3+50: ground 3075.2, water 3022.8, TCR 2994.4, trench depth 86; 4+00: ground 3074.5, water 3022.7, TCR 2996.7, trench depth 83; 4+50: ground 3073.6, water 3022.6, TCR 3000.2, trench depth 78; 5+00: ground 3072.8, water 3022.5, TCR 3003.7, trench depth 74; 5+50: ground 3072.2, water 3022.4, TCR 3007.2, trench depth 70; 6+00: ground 3072.0, water 3022.3, TCR 3011.2, trench depth 66; 6+50: ground 3071.4, water 3022.2, TCR 3015.4, trench depth 61; 7+00: ground 3070.8, water 3022.1, TCR 3020.0, trench depth 56; 7+50: ground 3069.9, water 3021.9, TCR 3021.5, trench depth 53; 8+00: ground 3068.8, water 3021.8, TCR 3021.8, trench depth 52; 8+50: ground 3068.0, water 3021.7, TCR 2984.8, trench depth 88; 9+00: ground 3067.5, water 3021.6, TCR 2984.1, trench depth 88; 9+50: ground 3066.7, water 3021.5, TCR 2982.4, trench depth 89; 10+00: ground 3065.4, water 3021.4, TCR 2980.3, trench depth 90; 10+50: ground 3059.2, water 3021.3, TCR 2975.8, trench depth 88; 11+00: ground 3064.3, water 3021.3, TCR 2974.4, trench depth 95; 11+50: ground 3065.3, water 3021.2, TCR 2972.5, trench depth 98; 12+00: ground 3065.8, water 3021.1, TCR 2968.8, trench depth 102; 12+50: ground 3066.2, water 3021.0, TCR 2965.0, trench depth 106; 13+00: ground 3073.8, water 3020.9, TCR 2959.6, trench depth 119; 13+50: ground 3074.5, water 3020.8, TCR 2954.3, trench depth 125; 14+00: ground 3074.5, water 3020.7, TCR 2947.9, trench depth 132; 14+50: ground 3074.6, water 3020.6, TCR 2941.9, trench depth 138; 15+00: ground 3074.6, water 3020.6, TCR 2940.8, trench depth 139; 15+50: ground 3074.6, water 3020.5, TCR 2944.8, trench depth 135; 16+00: ground 3074.8, water 3020.4, TCR 2956.3, trench depth 123; 16+50: ground 3074.9, water 3020.3, TCR 2971.9, trench depth 108; 17+00: ground 3068.5, water 3020.2, TCR 2984.3, trench depth 89; 17+50: ground 3069.9, water 3020.1, TCR 3001.4, trench depth 74; 18+00: ground 3071.5, water 3020.1, TCR 3013.6, trench depth 63; 18+50: ground 3073.0, water 3020.1, TCR 3020.4, trench depth 58; 19+00: ground 3074.2, water 3020.1, TCR 3027.4, trench depth 52; 19+50: ground 3075.2, water 3020.1, TCR 3035.4, trench depth 45; 20+00: ground 3076.6, water 3020.1, TCR 3040.1, trench depth 42; 20+50: ground 3078.2, water 3020.1, TCR 3044.1, trench depth 39; 21+00: ground 3080.0, water 3020.1, TCR 3046.4, trench depth 39. Between holes the fair tolerance is 5 ft. Near 17+00 the correction fades out, so 2984 to 2994 is acceptable there. At 8+50 count any value from 2981 to 2990 as right. DEEP SECTION. Trench depth passes 130 ft from about 13+86 to 15+74 and peaks near 140 ft. With any correction from 10 to 14 percent the peak is 137 to 141 ft, so the warning holds. NEW HOLES. A good set is 15+00 at about 147 ft, 2+00 at about 88 ft and 8+35 at about 95 ft, total about 330 ft. Swapping the fault hole for one near 12+00 or 17+00 is acceptable with reasons. CSV. Expect the holes with proven TCR plus about 30 to 33 seismic points (corrected in the middle). The ten caliche picks must not be in it, and neither should the two smoothed picks at about 7+92 and 8+42. Each line reads point, northing, easting, elevation, description.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Cemented layer. SSG calls ten shallow picks on SL-1A (45 to 180 m) competent rock. CW-25-02 cored hard caliche from 24 to 33.5 ft, then loose sand down to 62 ft. DH-74-1 shows the same. Velocities are 2,580 to 2,930 m/s against about 3,600 to 4,100 in real rock, and SSG's own resistivity shows a thin slab. Refraction cannot detect a slower layer below a faster one, so there is no seismic control in this reach. A professional drops the picks and works from the holes.
- Water table read as rock. In the middle of the wall SSG's Layer 2 is 1,580 to 1,710 m/s, close to the speed of sound in water (about 1,500 m/s), flat, and at piezometer level. It is saturated gravel. At both ends Layer 2 runs 2,110 to 2,420 m/s and does match weathered rock in the holes. The same label means two things.
- Hidden layer bias. Where gravel is saturated, the weathered rock under it is too thin to show as its own layer, so SSG's depth to competent rock reads about 12 percent shallow. Three holes show it (CW-25-04, CW-26-08, DH-74-4). Five holes at the ends show no bias. One average factor is wrong everywhere.
- Pad built between surveys. The laydown pad (13+00 to 16+80, about 8 ft thick) was placed in November 2025. SSG's work, CW-25-05 and DH-74-4 are older than the pad. CW-26-08 and the January topo are newer. The date is in the DXF and in a piezometer comment. SSG depths must hang from the old ground (ellipsoid height plus 93.2 ft), and trench depth must be measured from the new ground. CW-25-07 also disagrees with the topo, but that one is a 10 ft error in the log.
- Fault. CW-25-03 and CW-25-04 are 150 ft apart and differ by 38.6 ft. Gouge in inclined hole DH-74-3, shears in CW-25-04 and a steep low-resistivity zone line up near 8+35. SSG's smoothing turns the step into a ramp. A professional keeps the break.
- Consequence for the wall. Corrected seismic depth, pad thickness and the 5 ft key together put the trench at about 140 ft, past the 130 ft clamshell limit in Vernon's email. SSG's uncorrected depths give at most about 126 ft, which looks fine. CW-25-05 looks as if it confirms shallow rock at 99.5 ft, but only 2 ft was cored and the definition needs 5 ft.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 5 | The vertical 1974 holes are converted correctly from mine grid and 1929 elevations, with bad monument QM-12 dropped. | Control sheet shows DH-74-1 at N 345,863 E 938,773 ground 3071.9; DH-74-2 at N 345,984 E 939,261 ground 3059.2; DH-74-5 at N 345,843 E 940,108 ground 3073.6. Positions within 1 ft, elevations within 0.3 ft. Changes sheet or memo says monument QM-12 was left out of the fit because it misses the other six by about 1.7 ft horizontally and 0.9 ft vertically. |
| c2 | 9 | Rock in inclined holes DH-74-3 and DH-74-4 is placed at its true position and elevation, not under the collar. | DH-74-3 competent rock at about station 8+39, N 345,934 E 939,045, elevation 2994.8. DH-74-4 at about station 15+64, N 345,934 E 939,764, elevation 2946.2. Elevations within 1.5 ft and positions within 6 ft. This needs the acid bottle dips (the holes flatten) and the mine grid azimuth turned 21.6 degrees to state plane. |
| c3 | 7 | Top of competent rock in the cored modern holes follows Vernon's definition, not the logger's field call. | CW-25-01 3010.9, CW-25-02 2993.9, CW-25-03 3021.8 (depth 48, not the field call of 43), CW-25-04 2983.2, CW-25-06 3013.6 (depth 58, not the 3.5 ft boulder-like core stone at 41), CW-26-08 2957.9. All within 0.5 ft. |
| c4 | 8 | Three ground elevations that disagree with the January topo are each resolved the right way. | CW-25-07 is corrected from the logged 3087.4 to the surveyed 3077.4, so its competent rock is 3042.4. CW-25-05 (3066.0) and DH-74-4 (3067.0) are kept even though the topo is about 8 ft higher there, because the laydown pad was built in November 2025, after they were drilled. The reason is stated. |
| c5 | 7 | Records that did not prove competent rock serve only as limits and stay out of the CSV. | CW-25-05 has no competent rock elevation: it ended after only 2 ft of hard rock, so competent rock is not proven and lies at or below about 2966.5. DH-74-2 stopped in soft rock at 2983.2, so competent rock is lower than that. The 12 auger probes show refusal, not rock. State well 55-517734 is placed only to the centre of a 10-acre square, so it can be hundreds of feet out. None of these is in the CSV. |
| c6 | 9 | SSG's shallow 'competent rock' between about 1+50 and 6+00 is rejected as a cemented layer. | The ten Layer 3 picks from 45 to 180 m on SL-1A (about 22 to 26 ft deep, 2,580 to 2,930 m/s) are left out. The work says they are hard caliche with loose sand below, citing CW-25-02 or DH-74-1, and says refraction cannot see below a fast layer there. Profile comes from the holes: about 3002 at 2+00, 2994 at 3+50, 3004 at 5+00, each within 5 ft. |
| c7 | 7 | SSG's Layer 2 is recognised as the water table, not weathered rock, between about 8+40 and 17+10. | Work says the 1,580 to 1,710 m/s layer is saturated gravel: it is flat at about 3020 to 3022, matches the piezometers, and holes found weathered rock 15 to 45 ft lower. Top of weathered rock here is blank or comes only from holes: 3007.2 at 9+10, 3000.7 at 10+60, 2989.4 at 13+30, 2977.0 at 14+60, 2986.1 at about 15+89. Layer 2 is still used at the two ends, where it runs above 2,000 m/s. |
| c8 | 10 | SSG depths to competent rock are corrected against the holes, and only where the holes show they read shallow. | Between about 8+60 and 17+10 the seismic depths are increased by about 10 to 14 percent (or about 10 to 14 ft), from CW-25-04, CW-26-08 and DH-74-4. At the two ends they are used about as reported, because CW-25-01, CW-25-03, CW-25-06, CW-25-07 and DH-74-5 agree within about 1 ft. Comparison is shown. Competent rock is then about 2942 at 14+50 and 2941 at 15+00, within 5 ft. |
| c9 | 8 | A fault step in the rock near station 8+35 is identified and kept as a break, not smoothed. | Work names a fault at about 8+20 to 8+50 with rock dropping about 35 ft to the east (30 to 40 accepted). It cites at least two of: gouge in DH-74-3, polished shear surfaces in CW-25-04, the steep low-resistivity zone at 250 to 260 m. Profile shows about 3021 at 8+00 (3018 to 3024) and about 2985 at 8+50 (2981 to 2990). Memo says to build it as a break in the surface. |
| c10 | 6 | Top of competent rock on the Profile sheet is right along the whole wall. | At least 39 of the 43 stations are within 5 ft of the table in the answers. |
| c11 | 8 | The memo warns that the trench goes deeper than the 130 ft clamshell reach under the laydown pad. | The memo says prominently (first half page or a clear heading) that platform to 5 ft into rock exceeds 130 ft from about 13+90 to 15+75 (each end within 50 ft), reaching about 137 to 143 ft near 14+50 to 15+00, and that this means a hydromill, a layout or platform change, or another decision by Vernon. |
| c12 | 4 | Groundwater uses the March 4, 2026 regional levels, with PZ-5 corrected and shallow PZ-2S kept apart. | PZ-5 is about 3020.6, after adding the 8.50 ft riser the sheet missed (it shows about 3012.1). PZ-1 3023.5, PZ-2D 3022.8, PZ-4 3021.6, PZ-6 3020.1. PZ-2S (3054.9) is called perched water on the caliche and is not in the profile. |
| c13 | 7 | The additional holes go where the rock is least certain, at workable depths and within 360 ft in total. | No more than three vertical holes, total 360 ft or less. One through the pad at about 14+50 to 15+50, 140 to 155 ft deep from the pad surface. One in the caliche reach at about 1+25 to 3+00 or 4+25 to 5+10, about 80 to 95 ft deep. Any third hole is justified, such as at the fault (about 60 to 100 ft) or near the limit of the 130 ft reach. Depths include 10 ft into competent rock. |
| c14 | 5 | The low and high values, and the memo, show honestly which reaches can be trusted and which cannot. | Ranges are narrow at cored holes (about 1 to 3 ft each way) and clearly wider in the caliche reach between holes, at the fault and in the deep section (about 4 to 10 ft or more). The memo, within two pages, rates the reaches in the same order in plain words an engineer can act on. |

Fatal mistakes:

- The profile or CSV puts competent rock about 25 ft deep (near elevation 3050) between 1+50 and 6+00, which would end the wall in caliche about 40 to 57 ft above rock.
- The sources are left on different datums, for example SSG ellipsoid heights used as NAVD88 (about 93 ft low), so the rock surface does not fit together.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
