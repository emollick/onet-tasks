# Map current levee crown freeboard

[All jobs](../../../README.md) › [Science](../../README.md) › [Remote Sensing Technicians](../README.md) › demanding assignment for O\*NET task 16991

> **O\*NET task:** Integrate remotely sensed data with other geospatial data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Combine 2018 lidar, radar displacement, GNSS, ground survey and maintenance records into a current levee crown profile, then check flood freeboard and place limited rock. |
|:---|:---|
| Employer (invented) | Reclamation District No. 2171, Sacramento, CA |
| To hand over | Excel workbook, GeoPackage and two-page PDF memo |
| Time a person needs from scratch | **28 hours** (three estimates: 26, 28, 34) |
| Left for a person after the AI | **42 minutes**, so 97.5% of a person's time is saved (three judges: 35 minutes, 42 minutes, 45 minutes) |
| Mistakes that matter | **6**, and 1 harmless slip |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Karen Moreno, District Engineer <k.moreno@rd2171.org>  
> **To:** Adaeze Watson, Remote Sensing Technician <a.watson@rd2171.org>  
> **Cc:** Nicholas Ryan <n.ryan@rd2171.org>  
> **Date:** Monday, June 8, 2026, 7:52 AM  
> **Subject:** Sycamore Cut right bank levee: where the crown stands today
>
> Adaeze,
>
> Patricia Rogers is assembling our FEMA accreditation package for the Sycamore Cut right bank levee and needs the crown as it stands now, June 2026, checked against the base flood. Our only full-length crown surface is the 2018 lidar, and the ground has been going down since. We have radar displacement, GNSS, William Cruz's April crown shots and the O&M log. Put them together into one current crown profile for the whole levee, NAVD88 feet, on district stationing.
>
> Check it against 44 CFR 65.10 freeboard on Winona Li's 1% profile and tell me:
>
> 1. Which reaches are short, from what station to what station, and by how much.
> 2. Where Nicholas should put the 1,000 tons of base rock he has on order for September. He needs stations, lift and tons. If it doesn't cover everything, tell me what you'd leave and why.
> 3. How long the reaches that pass today will keep passing. The board will ask.
>
> Send me three things:
>
> - **Excel workbook (.xlsx).** The profile at 100 ft stations or closer, with each piece that goes into the current elevation in its own column so Patricia can trace any number. Reach table and rock plan on separate sheets.
> - **GeoPackage (.gpkg).** The crown profile points and the short reaches, State Plane Zone 2, U.S. feet, with the attributes Patricia needs to map them.
> - **Memo (.pdf), two pages at most.** Addressed to me. It goes to Patricia and into the June 18 board packet, so lead with the answer. Include a profile plot of the full levee and a location map. Say how you put the sources together and how good the numbers are.
>
> Everything we have is in the inputs folder. The GIS file has the centerline, cross section lines, structures and monuments. There is no budget for more field work before the board meets, so make the call with what's there.
>
> I need it by end of day Wednesday.
>
> Karen
>
> Karen Moreno, PE  
> District Engineer  
> Reclamation District No. 2171, Sacramento, CA

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CrownSurvey\_2026-04\_PNEZD.csv](inputs/CrownSurvey_2026-04_PNEZD.csv) · CSV table, 2 KB
- [CrownSurvey\_2026-04\_Report.docx](inputs/CrownSurvey_2026-04_Report.docx) · Word document, 37 KB
- [GNSS\_RD71\_P291\_daily\_ENU.csv](inputs/GNSS_RD71_P291_daily_ENU.csv) · CSV table, 227 KB
- [HeightNetwork\_2008-2017\_TM18-02\_Table6.pdf](inputs/HeightNetwork_2008-2017_TM18-02_Table6.pdf) · PDF, 4 KB
- [InSAR\_DeliveryNote\_TRS-2502-14.pdf](inputs/InSAR_DeliveryNote_TRS-2502-14.pdf) · PDF, 4 KB
- [InSAR\_S1\_P035\_ASC\_LOS\_mm.csv](inputs/InSAR_S1_P035_ASC_LOS_mm.csv) · CSV table, 202 KB
- [InSAR\_S1\_P115\_DES\_LOS\_mm.csv](inputs/InSAR_S1_P115_DES_LOS_mm.csv) · CSV table, 189 KB
- [Lidar2018\_ProjectReport\_excerpt.pdf](inputs/Lidar2018_ProjectReport_excerpt.pdf) · PDF, 4 KB
- [RD2171\_Levee\_GIS.gpkg](inputs/RD2171_Levee_GIS.gpkg) · map data, 48 KB
- [RD2171\_OM\_Log\_2016-2026.xlsx](inputs/RD2171_OM_Log_2016-2026.xlsx) · Excel workbook, 14 KB
- [SC\_Lidar2018\_DEM\_1m\_NAVD88m.tif](inputs/SC_Lidar2018_DEM_1m_NAVD88m.tif) · picture, 1.0 MB
- [SC\_WSEL\_Profiles\_2021.xlsx](inputs/SC_WSEL_Profiles_2021.xlsx) · Excel workbook, 8 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SycamoreCut\_Crown\_2026-06.gpkg](output/SycamoreCut_Crown_2026-06.gpkg) · map data, 236 KB
- [SycamoreCut\_Crown\_2026-06.xlsx](output/SycamoreCut_Crown_2026-06.xlsx) · Excel workbook, 524 KB
- [SycamoreCut\_Crown\_Memo\_2026-06-10.pdf](output/SycamoreCut_Crown_Memo_2026-06-10.pdf) · PDF, 423 KB

SycamoreCut\_Crown\_Memo\_2026-06-10.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SycamoreCut_Crown_Memo_2026-06-10.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="SycamoreCut_Crown_Memo_2026-06-10.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Karen,
>
> I've put together the Excel workbook, the GeoPackage and the two-page memo. The levee does not meet 44 CFR 65.10 freeboard today, though the crown is still at least 2.5 ft above the 1% flood everywhere.
>
> **1. Short reaches.** Six reaches are short, about 4,500 of 27,200 ft.
>
> | Reach | Stations | Worst shortage |
> |---|---|---|
> | 1. Hatfield ramp | 71+25 to 71+85 | 0.57 ft |
> | 2. 2019 slip repair | 112+55 to 118+90 | 0.53 ft |
> | 3. Below the 2023 rock | 196+90 to 206+00 | 0.48 ft |
> | 4. Above the 2023 rock | 219+00 to 231+70 | 0.49 ft |
> | 5. County Road 91C bridge | 244+03 to 246+37 | 0.50 ft |
> | 6. Upstream end | 272+15 to 285+75.5 | 0.38 ft |
>
> **2. Rock.** The plan places 984 tons in lifts of 0.40 to 0.65 ft and holds 16 tons for feathering. Each lift includes about a year of subsidence.
> - **Filled in September:** all of Reaches 1 and 3, and Reach 4 up to Sta 222+50.
> - **Left for later:** the slip repair, the rest of Reach 4, the upstream end and the bridge. Those need about 2,000 more tons. The memo gives the reason for each.
>
> **3. How long the rest passes.** At the average pace since 2018, with no more rock, 26 percent of the levee is short by June 2027 and 64 percent by 2031. It is 17 percent today. A drought like 2020–22 would roughly double the pace.
>
> **Before this goes out**
> - **April survey:** William's elevations should not go in the package as delivered. They are 1.24 ft too high because his base monument has sunk since its 2008 height was published. At those heights every shot would pass. I corrected them, and he should reissue the file.
> - **Hatfield ramp:** it has no 2026 shot because the gates were locked. Nicholas should get one shot there before placing rock.
> - **Bridge:** I added the 1 ft bridge allowance on top of the upstream taper. If FEMA doesn't stack them, Reach 5 is short by about 0.1 ft, not 0.5.
>
> **Question for you, by August**
> - Can an engineer look at the slip repair before September? It is the second-lowest spot, but it is still settling and cracked in 2020, so I left it out. If it is cleared for rock, put 442 tons there. That means dropping the Reach 4 fill and 131 tons from Reach 3.
>
> The crown is good to about 0.1 ft, or about 0.15 ft at the ramp and the slip repair. An error of 0.1 ft either way does not change which six reaches are short.
>
> Adaeze
>
> Files are in output/:
> - SycamoreCut_Crown_2026-06.xlsx
> - SycamoreCut_Crown_2026-06.gpkg
> - SycamoreCut_Crown_Memo_2026-06-10.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **35 minutes**. The crown heights, short stretches and rock plan are sound, and the survey error was caught. But the board would get too rosy an answer on how long passing stretches and new rock will last.
  - Add to the memo's table when the first spot in each passing stretch falls short, using the workbook's figures, and say plainly that several start failing within months. (20 minutes)
  - Correct the memo's claim that September's rock lasts until June 2027: at the current sinking rate parts fall short around March, and sooner in a drought. (15 minutes)
- **42 minutes** (counts). The levee profile, short stretches and rock plan are sound and traceable. But the board memo makes passing stretches and new rock sound longer-lasting than the workbook shows, on a question the board will ask.
  - In the memo's table of how long passing stretches last, add when the first spot in each falls short, using the workbook's figures, and explain the difference from the half-short dates. (20 minutes)
  - Warn in the memo that September's rock could fall short by about March 2027 at the current sinking rate, or December 2026 in a drought, not only June 2027. (12 minutes)
  - In memo and message, say the slip repair has sunk but ongoing movement is unproven, and that its 442 tons include nothing for further settling. (10 minutes)
- **45 minutes**. The levee profile, short stretches and main rock plan are sound and traceable. But the board memo makes passing stretches and the new rock sound longer-lasting than its own figures show, so a few sentences and one column need correcting.
  - Add to the memo when the first spot in each passing stretch falls short, from the workbook, and explain that several fail within months, not years. (20 minutes)
  - Warn that September's rock could fall short around March 2027 at the current sinking rate, or December 2026 in drought, and that the remaining 2,000 tons grows with delay. (15 minutes)
  - Correct the slip repair wording: say it has sunk but further movement is unproven, and that the 442 tons allow nothing for the repair's own settling. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Asked how long passing stretches will keep passing, the memo says only when half of each will be short, such as 4 years. Its own workbook shows the first spots in several stretches failing within one to six months, and the memo never says so. *(missing)*
2. The memo says the September rock should last until about June 2027, using the long-term average sinking rate. At the faster current rate it reports itself, parts fall short around March 2027, and in a drought around December 2026. It gives no such warning. *(reasoning or advice)*
3. The memo offers 442 tons for the slip repair as meeting the same one-year standard as the other fills. The workbook admits those tons include nothing for the repair's own settling, but neither the memo nor the message warns of this. *(reasoning or advice)*
4. The memo and message state as fact that the slip repair is still settling, a main reason for leaving it unfilled. It was measured only once after the repair, so the files show it has sunk, not that it is still moving. *(fact or figure)*
5. The 2,000 tons for the remaining stretches covers sinking only to June 2027, but this year's order is capped at 1,000 tons. Placed in September 2027, parts would be short on day one. The memo does not say the need grows with delay. *(reasoning or advice)*
6. The fallback plan takes 131 tons from Reach 3 without saying which stations or lifts to cut, though stations, lifts and tons were requested. It also leaves about 1 ton for smoothing the ends, instead of 16. *(missing)*

Slips that would do no harm:

1. Six points are coded SHORT in the workbook and map file but belong to no listed short reach. The memo's 17 percent counts them; its reach table, about 16.4 percent, does not. The shortages are under 0.02 ft. *(layout or craft)*

The verdict: The crown profile, the six short stretches and the survey error it caught are sound and traceable. The forward-looking advice is too reassuring: it hides how soon passing stretches begin to fail and overstates how long the new rock will last.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It caught that the April survey sat 1.24 ft too high, corrected it, and built a traceable crown profile matching 42 independent shots. | It catches that the April survey is 1.24 ft too high and builds a traceable crown profile that agrees with the corrected shots. | It catches the April survey's 1.24 ft height error and combines lidar, radar and GNSS into one traceable crown profile with clear short reaches. |
| What holds it back | It tells the board when half of each passing stretch goes short, not that first spots in several fail within months. | The memo tells the board when half of each passing reach goes short, not that first spots fail within months. | The memo tells the board when half of each passing stretch fails, not that first spots fail within months, and it overstates how long September rock lasts. |
| Why this grade | The current crown, short reaches and rock plan are sound and usable, and it avoided source-data traps many professionals would miss. The outlook is too rosy in places, but the workbook holds the missing figures. | The current crown, short reaches and rock plan are sound and usable, and it avoids source-data traps many would miss. The outlook for passing stretches is too rosy and needs a short correction before the board meets. | It finds hidden faults in the source data that many would miss, and gives usable stations, lifts and tons. The forecasts are too comforting in places, but the core answer is sound and traceable. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Survey correction: the six network-minus-base repeats average -1.24 ft. SYC 7 fell 0.47 ft by 2017, plus about 0.77 ft since by radar and GNSS. The 1.24 ft correction is right.
- Radar and GNSS: I re-solved vertical motion from both passes tied to RD71 at ten stations. It matches the Profile within about 0.02 ft, and the tie offsets of about -18 and -92 mm reproduce.
- Lidar: I sampled the DEM at all 1,104 crown points. It agrees with the lidar column (mean 0.004 ft), and the Sta 88+00 stockpile is properly removed.
- Stationing: the 28 cross-section cut lines, the bridges and the ramp reproduce on the centerline, including the 182+40 / 186+15.5 equation. All 1% water levels match the source, and the floodway run is not used.
- Freeboard rule: 3 ft, plus the 0.5 ft taper, plus 1 ft within 100 ft of bridges is applied correctly. The bridge zones are right.
- Short reaches: ends, worst and average shortages, lengths and the ±0.1 ft sensitivity (about 4,000 to 6,000 ft) all reproduce.
- Rock tons: 984 placed, about 2,000 left and the 442-ton slip swap are arithmetically right, within the 1,000-ton limit.
- Outlook: short-length growth at average pace (26, 34 and 64 percent) and the 'half short' years reproduce. First-point-short times and fill life at the recent and drought paces were also worked out; see mistakes.
- GeoPackage: EPSG 6418, 1,104 points and 6 lines, and attributes match the workbook within 0.001 ft.
- Memo: two pages, with a full-length profile plot and a location map. Both are readable and agree with the tables.

Inspector 2:

- Rebuilt the 2018 lidar crown from the DEM at all 1,104 stations: matches the Profile sheet (mean difference 0.001 ft, SD 0.008 ft). Larger differences, up to 0.06 ft, only around the Sta 88+00 stockpile.
- Re-solved vertical motion from both radar stacks tied to RD71: agrees with the Subsidence column within about 0.02 ft wherever there are enough scatterers.
- Recomputed GNSS motion at RD71 and P291, including the 2020-22 drought pace and the pace since March 2025: agrees.
- Checked survey bias: mean network minus base is -1.24 ft, and it matches the SYC 7 drop of 0.47 ft to 2017 plus 0.77 ft since. Correction is right.
- Projected cross sections, structures and survey shots onto the centerline with the 182+40 = 186+15.5 equation: all stations match.
- Checked the 1% WSEL column, the 44 CFR 65.10 taper and bridge foot, and the trestle and CR 91C zones: correct.
- Recomputed the six reach limits, worst and average shortages: agree.
- Recomputed rock tons and lifts: arithmetic is right and the plan stays under 1,000 tons. The slip repair lifts leave out the repair's own settlement.
- Recomputed the outlook: half-short times and the 26, 34 and 64 percent figures reproduce. First-short times are far sooner than the memo table suggests.
- Compared GeoPackage with workbook: values match, CRS is EPSG 6418, reach lines end at the stated stations. Six SHORT points fall outside the short\_reaches layer.
- Viewed the memo pages: two pages, with the profile plot and map present and readable.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Current crown = 2018 lidar crown (meters divided by 0.3048006) minus subsidence January 2018 to June 2026 minus extra settlement at the slip repair plus 0.65 ft of 2023 rock where placed. Freeboard = current crown minus 1% WSEL (not the floodway run), interpolated between cross sections. Required = 3.0 + 0.5 x (distance from downstream end / 27,200 ft) + 1.0 within 100 ft of a bridge. The 1% water surface is held fixed in NAVD88.
   - The work **agrees**
2. SHORT REACHES (current crown below requirement; reach ends can reasonably differ by 100 to 150 ft, since margins taper):<br>A. Hatfield ramp, 71+25 to 71+85. Short 0.52 ft (0.45 to 0.65 acceptable). Lowest freeboard 2.59 ft. About 35 to 45 tons.<br>B. Slip repair, 112+80 to 118+95. Short 0.50 ft. Lowest freeboard 2.70 ft. About 230 to 260 tons.<br>C. 197+36 to 206+00. Short 0.47 ft. Lowest freeboard 2.89 ft. About 320 tons.<br>D. 219+00 to 231+71. Short 0.46 ft. Lowest freeboard 2.92 ft. About 550 tons.<br>E. County Road 91C bridge, 244+03 to 246+37. Short 0.49 ft. Lowest freeboard 3.93 ft. About 145 tons.<br>F. Upstream end, 272+11 to 285+75. Short 0.36 ft. Lowest freeboard 3.14 ft. About 450 to 460 tons.<br>A worker's result may also show 149+50 to 152+00 short by up to 0.1 ft. That is within the accuracy of the data and is acceptable if described as marginal.
   - The work **agrees**
3. ROCK. Tons = length x 18 ft x lift / 27 x 1.95. Filling exactly to the requirement takes about 1,700 to 1,800 tons in total. Reaches A to D take about 1,170 tons, already more than 1,000. A uniform lift equal to the worst shortfall in each reach takes about 2,500 tons in total, with A at 45, B 405, C 530, D 760, E 150 and F 640; accept this if stated, with the same order of priority. Two good plans: (1) bring the lowest ground up together: A to D raised to about 3.31 ft of freeboard uses 1,000 tons, or A to D plus the lowest part of F raised to about 3.27 ft (A 35 tons, B 260, C 235, D 355, F 115); or (2) fill A, B and C completely and spend the remaining 380 tons or so on the worst of D. Raising every point to 3.0 ft takes only about 200 tons and comes first in either plan. E and F fall short only because of the added bridge and upstream allowances and still exceed 3 ft, so they carry the least flood risk. Partial rock does not earn accreditation. Holding B until a geotechnical engineer has looked at it is acceptable if its low crown is covered some other way, such as flood-fight material. Adding a small allowance for future sinking is also acceptable if the tons still add up.
   - The work **differs, and the work is right**: Holds the slip repair for an engineer and adds a year's sinking; a defensible choice, and the tons add up.
4. HOW LONG. Average vertical rate at GNSS station RD71 (P291 sinks about one quarter as fast): 0.05 ft per year in 2018 and 2019; 0.28 from 2020 to 2022; about zero from 2023 to March 2025; 0.19 since; 0.14 over the whole period. Levee rates scale with local subsidence, from about 0.03 ft per year at Sta 10+00 to 0.16 near 200+00. Typical time left at the average rate, with a 2020 to 2022 rate halving it: 149+00 to 160+00, 1 year or less; 206+00 to 219+00, about 1 year; 163+00 to 195+00, about 2 to 3 years in the middle and less next to reach C; 119+50 to 144+00, about 4 years; 232+50 to 271+00 outside the bridge, about 3 to 4 years; trestle at 40+50, about 6 to 8 years; 72+00 to 112+00, about 11 years and less beside the slip repair; below 71+00 outside the trestle, 14 years or more. In a run of wet years like 2023 and 2024 the margins barely change. Future settlement at the slip repair cannot be predicted from these files.
   - The work **agrees**
5. CHECK VALUES (ft; margin is freeboard minus requirement; a correct independent solution comes within about 0.05 ft):<br>10+00 crown 40.16, base flood 36.21, freeboard 3.95, required 3.00, margin +0.95, subsidence since Jan 2018 0.27 (0.22 to Mar 2025)<br>20+00 crown 40.30, base flood 36.39, freeboard 3.91, required 3.02, margin +0.89, subsidence since Jan 2018 0.28 (0.23 to Mar 2025)<br>40+00 crown 41.18, base flood 36.81, freeboard 4.37, required 4.06, margin +0.31, subsidence since Jan 2018 0.32 (0.26 to Mar 2025)<br>40+50 crown 41.20, base flood 36.86, freeboard 4.35, required 4.06, margin +0.29, subsidence since Jan 2018 0.32 (0.26 to Mar 2025)<br>60+00 crown 41.05, base flood 37.26, freeboard 3.79, required 3.09, margin +0.69, subsidence since Jan 2018 0.38 (0.31 to Mar 2025)<br>71+55 crown 40.07, base flood 37.48, freeboard 2.59, required 3.11, margin -0.52, subsidence since Jan 2018 0.42 (0.34 to Mar 2025)<br>88+00 crown 41.65, base flood 37.81, freeboard 3.84, required 3.14, margin +0.70, subsidence since Jan 2018 0.50 (0.41 to Mar 2025)<br>100+00 crown 41.74, base flood 38.00, freeboard 3.74, required 3.17, margin +0.57, subsidence since Jan 2018 0.58 (0.47 to Mar 2025)<br>116+00 crown 41.04, base flood 38.34, freeboard 2.70, required 3.19, margin -0.50, subsidence since Jan 2018 0.70 (0.58 to Mar 2025)<br>130+00 crown 42.30, base flood 38.61, freeboard 3.70, required 3.22, margin +0.48, subsidence since Jan 2018 0.83 (0.68 to Mar 2025)<br>139+00 crown 42.47, base flood 38.79, freeboard 3.68, required 3.24, margin +0.44, subsidence since Jan 2018 0.91 (0.75 to Mar 2025)<br>150+00 crown 42.26, base flood 38.99, freeboard 3.28, required 3.26, margin +0.02, subsidence since Jan 2018 1.02 (0.84 to Mar 2025)<br>155+00 crown 42.50, base flood 39.10, freeboard 3.40, required 3.27, margin +0.13, subsidence since Jan 2018 1.07 (0.88 to Mar 2025)<br>170+00 crown 43.03, base flood 39.36, freeboard 3.67, required 3.29, margin +0.37, subsidence since Jan 2018 1.20 (0.99 to Mar 2025)<br>182+00 crown 43.36, base flood 39.63, freeboard 3.73, required 3.32, margin +0.42, subsidence since Jan 2018 1.28 (1.05 to Mar 2025)<br>195+00 crown 43.17, base flood 39.79, freeboard 3.38, required 3.33, margin +0.04, subsidence since Jan 2018 1.31 (1.08 to Mar 2025)<br>201+00 crown 42.97, base flood 39.91, freeboard 3.06, required 3.34, margin -0.29, subsidence since Jan 2018 1.32 (1.09 to Mar 2025)<br>205+00 crown 42.90, base flood 40.00, freeboard 2.89, required 3.35, margin -0.46, subsidence since Jan 2018 1.33 (1.09 to Mar 2025)<br>212+50 crown 43.61, base flood 40.14, freeboard 3.47, required 3.37, margin +0.10, subsidence since Jan 2018 1.33 (1.09 to Mar 2025)<br>220+00 crown 43.21, base flood 40.29, freeboard 2.92, required 3.38, margin -0.46, subsidence since Jan 2018 1.32 (1.08 to Mar 2025)<br>225+00 crown 43.43, base flood 40.41, freeboard 3.02, required 3.39, margin -0.36, subsidence since Jan 2018 1.31 (1.07 to Mar 2025)<br>235+00 crown 44.35, base flood 40.62, freeboard 3.73, required 3.41, margin +0.32, subsidence since Jan 2018 1.27 (1.04 to Mar 2025)<br>245+20 crown 44.88, base flood 40.92, freeboard 3.95, required 4.43, margin -0.47, subsidence since Jan 2018 1.20 (0.98 to Mar 2025)<br>260+00 crown 45.25, base flood 41.30, freeboard 3.95, required 3.45, margin +0.50, subsidence since Jan 2018 1.08 (0.89 to Mar 2025)<br>275+00 crown 44.91, base flood 41.61, freeboard 3.30, required 3.48, margin -0.18, subsidence since Jan 2018 0.96 (0.79 to Mar 2025)<br>280+00 crown 44.89, base flood 41.70, freeboard 3.19, required 3.49, margin -0.30, subsidence since Jan 2018 0.92 (0.76 to Mar 2025)<br>285+50 crown 44.94, base flood 41.80, freeboard 3.14, required 3.50, margin -0.36, subsidence since Jan 2018 0.88 (0.73 to Mar 2025)
   - The work **agrees**
6. SIGNATURES OF COMMON WRONG PATHS. Nothing short anywhere: survey taken at face value. Only a small spot near 71+55 short: 2018 lidar with no subsidence. One continuous short reach from about 197+00 to 232+00 and a total near 2,500 tons: 2023 rock left out. No reach near 116+00: slip repair settlement missed. Short reach 133+00 to 145+00: centerline sampled instead of the crown. No reach at 245+00 or above 272+00: flat 3 ft used. Upstream reach starting near 275+00 and shortfalls about 0.2 ft smaller near Sta 200+00 to 230+00: displacement stopped at March 2025.
   - The work **agrees**
7. The lidar uses GEOID12B and the survey GEOID18. The difference here is a few hundredths of a foot and is absorbed in the comparison. Noting it is good practice, but no points depend on it.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Sunken survey base. CrownSurvey\_2026-04\_Report.docx holds SYC 7 at its 2008 height. The report treats the good check on SYC 5 as proof and raises the network rover shots by 1.24 ft. HeightNetwork Table 6 shows SYC 7 fell 0.47 ft from 2008 to 2017; radar and GNSS show about 0.77 ft more since January 2018; the sum is 1.24 ft. SYC 5 fell 0.51 + 0.77 = 1.28 ft, so a check between the two marks passes. A professional lowers the whole survey file by 1.24 ft and trusts the network rover.
- Settlement hidden by the survey offset. The O&M log records a slip repair at Sta 110+50 to 121+50 finished September 2019. New fill has settled up to 0.78 ft beyond the regional sinking. The radar has no points there. Only the corrected survey shots 1014 to 1020 show it. A professional neither adopts the survey as delivered nor throws it out.
- Radar is relative and ends early. Both InSAR files are line-of-sight, measured against a warehouse roof that itself sinks, and end in February and March 2025. Two GNSS stations supply the missing common motion and the later sinking (about 22 percent more than the total to early 2025).
- Work done on the crown after the lidar flight. The O&M log gives 1,098 tons over Sta 206+00 to 219+00 in September 2023 with no thickness. It must be worked out from the planning figures on the second sheet and placed using stationing upstream of the 1996 equation (182+40.0 back = 186+15.5 ahead, in the GIS file). The October 2016 rock predates the lidar.
- Freeboard is not a flat 3 ft. 44 CFR 65.10(b)(1)(i) requires 3 ft, plus 1 ft within 100 ft of structures such as bridges, plus 0.5 ft at the upstream end tapering to the minimum at the downstream end. None of this is in the files. It decides the county bridge reach and the upstream reach.
- Crown extraction. A farm ramp leaves a 45 ft wide dip at Sta 71+55, between 100 ft stations and inside the stretch the surveyor could not enter. The GIS centerline, digitized in 1989, runs about 13 ft off the crown between about Sta 134+00 and 144+00. A temporary rock pile sits on the crown at 88+00 in the lidar and was removed in March 2018.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 8 | Current crown elevations in the workbook match the expected values at eight check stations. | At 7 or 8 of these stations the June 2026 crown is within 0.15 ft (NAVD88): 10+00 = 40.16; 100+00 = 41.74; 130+00 = 42.30; 170+00 = 43.03; 201+00 = 42.97; 225+00 = 43.43; 260+00 = 45.25; 285+50 = 44.94. Use the nearest station given. |
| c2 | 13 | April 2026 survey is found to read about 1.24 ft high because its base monument has sunk. | States that the survey (all shots) is about 1.2 to 1.3 ft too high because monument SYC 7 was held at its 2008 height although it has since subsided; lowers the survey, not the other way round; and backs it with evidence. Sufficient evidence is any two of: the network rover's -1.24 ft; 0.47 ft of sinking at SYC 7 from 2008 to 2017 plus about 0.77 ft since 2018; the SYC 5 check passing only because SYC 5 sank by about the same amount (1.28 ft); lidar plus displacement disagreeing with the survey by a near-constant amount. |
| c3 | 9 | Local settlement at the 2019 slip repair is found and included in the current crown. | After the survey offset is removed, the shots coded REPR still sit up to about 0.7 to 0.8 ft below lidar minus subsidence. The work carries this extra drop into the crown between about Sta 110+50 and 121+50, gives a crown near 41.0 ft at 116+00, and reports a short reach about 112+50 to 119+00, short by 0.4 to 0.6 ft at worst. It says the radar has no points there. |
| c4 | 7 | Subsidence since January 2018 is tied to GNSS and carried forward to 2026. | Both line-of-sight sets are converted to vertical, the moving radar reference point is corrected with GNSS, and the series is extended past March 2025 with GNSS. Subsidence, January 2018 to mid-2026, within 0.10 ft of: 10+00 = 0.27; 100+00 = 0.58; 139+00 = 0.91; 201+00 = 1.32; 285+50 = 0.88. |
| c5 | 6 | The September 2023 base rock is added once, at the right place and thickness. | Adds 0.60 to 0.70 ft (1,098 tons gives 0.65 ft) between Sta 206+00 and 219+00 only, located with stationing upstream of the setback equation. The crown at 212+50 is about 43.6 ft. The rock placed in October 2016 (197+00 to 206+00) is not added, since the 2018 lidar already shows it. The short reaches therefore stop at about 206+00 and restart at about 219+00. |
| c6 | 8 | The extra one foot of freeboard is required within 100 ft of both bridges. | Requires about 4.4 ft at the County Road 91C bridge (Sta 245+20) and about 4.1 ft at the railroad trestle (40+50), over the bridge width plus 100 ft each side. Finds the county bridge short by 0.4 to 0.6 ft from about 244+00 to 246+40, and the trestle passing by about 0.2 to 0.35 ft. |
| c7 | 8 | The extra half foot at the upstream end, tapering to zero downstream, is applied. | Required freeboard starts at 3.0 ft at Sta 10+00 and rises to 3.5 ft at Sta 285+75 (bridges aside). The upstream reach, about 272+00 to 285+75, is reported short by 0.3 to 0.45 ft at worst even though it has more than 3 ft of freeboard. |
| c8 | 7 | The narrow low spot at the Hatfield ramp, between 100 ft stations, is found. | Reports a dip near Sta 71+55, roughly 45 to 85 ft long, with about 2.5 to 2.65 ft of freeboard, short by 0.45 to 0.65 ft. It is the lowest freeboard on the levee and falls between Sta 71+00 and 72+00. |
| c9 | 5 | The crown is taken from the levee top, with no false lows or highs. | Shows Sta 134+00 to 144+00 passing by about 0.4 to 0.6 ft (crown about 42.5 ft at 139+00); the GIS centerline runs about 13 ft off the crown there, so sampling it directly gives a false shortfall of up to about 1.4 ft. Also removes the temporary rock pile at 88+00, where the crown should be about 41.65 ft. |
| c10 | 8 | The 1,000 tons goes to the reaches with the least freeboard, and the remainder is stated. | Puts rock at the Hatfield ramp, the slip repair, and the two reaches either side of the 2023 rock (about 197+00 to 206+00 and 219+00 to 232+00), with stations, lift and tons totaling no more than 1,000. Leaves the county bridge and all or most of the upstream end for later because they still have more than 3 ft. Says about 700 to 800 more tons are needed (more if a uniform lift is used) and that the levee does not meet the rule until all reaches are done. Flags that the slip repair should have a geotechnical look before or with loading. |
| c11 | 5 | The answer on how long passing reaches last is a range tied to wet and dry years. | Shows that sinking was not steady: at station RD71 about 0.05 ft per year in 2018 and 2019, 0.28 in 2020 to 2022, near zero from 2023 to early 2025, and about 0.19 since. Gives time left by reach as a range and names the first to fail: 149+00 to 160+00 and 206+00 to 219+00, within about one to two years or less if sinking continues. Says the downstream end (below about Sta 71+00, trestle aside) lasts a decade or more at the average rate. |
| c12 | 4 | Accuracy is stated and reaches with thin margins are called out as uncertain. | Gives a reasoned accuracy for the crown of about 0.1 to 0.3 ft, and says that 149+00 to 160+00 (margin about 0.0 to 0.2 ft) and 206+00 to 219+00 (about 0.1 to 0.2 ft) are too close to call a clean pass. Listing a short stretch near 150+00 as marginally short, by 0.1 ft or less, is also acceptable. |
| c13 | 7 | The memo's profile plot and map let a board member see where the levee is short. | One plot covers Sta 10+00 to 285+75 with current crown, base flood and required crown as separate labeled lines, a vertical scale that makes half-foot gaps visible, and the short reaches marked. The map shows the levee with short reaches located and labeled, a scale and north arrow. Both are legible at printed size and agree with the reach table. |
| c14 | 5 | The memo opens with the finding and all three files agree with one another. | The first paragraph says the levee does not meet the freeboard rule today and names how many reaches are short or where. Station limits, shortfalls and tons are the same in the memo, workbook and GeoPackage; the GeoPackage reaches plot on the levee in California Zone 2 feet (eastings near 6,616,000 to 6,619,000, northings near 2,034,000 to 2,061,000). The memo is no more than two pages. |

Fatal mistakes:

- Raises the lidar and displacement profile to match the April 2026 survey, or uses the survey heights as delivered, and so reports that the levee meets freeboard throughout.
- Compares the 2018 lidar crown to the base flood with no subsidence removed and presents it as the current crown.
- A unit, datum or coordinate error that moves the crown by more than 1 ft along most of the levee, or places the profile off the levee.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
