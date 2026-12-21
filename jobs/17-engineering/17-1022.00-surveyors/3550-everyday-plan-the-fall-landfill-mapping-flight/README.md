# Plan the fall landfill mapping flight

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Surveyors](../README.md) › everyday assignment for O\*NET task 3550

> **O\*NET task:** Determine specifications for equipment to be used for aerial photography, as well as altitudes from which to photograph terrain.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose the camera and lens, set flying altitudes, and lay out flight lines and maps for aerial photography of four landfills. |
|:---|:---|
| Employer (invented) | Penn Tidewater Environmental, Inc., Philadelphia, PA |
| To hand over | Excel flight plan workbook and PDF flight maps |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 3 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Fall landfill mapping flight: meeting notes**
>
> **Tuesday, September 15, 2026, Philadelphia office**  
> Present: Kimberly Hollis, Dwight Wallace, Peggy Boyd, Terrence Davis. Notes by Opal Willis.
>
> - Four sites get flown this fall: Repaupo Creek, Tohickon Ridge, Blackbird Neck and Furnace Run. The other sites in the register are drone jobs or wait until spring.
> - Flying period is November 9 to 20. Peggy needs the new surfaces for the year-end airspace numbers.
> - Marsh Harrier is flying it. They bring one airplane and one camera and lens for all four sites, and it is up to us to say which.
> - Dwight has the altitude limits from air traffic control. They are in his September 14 email.
> - Peggy updated the register with the ground elevations she expects in November. Furnace Run and the other active sites have changed since last year's mapping.
> - Ground control panels stay where they were last year. Terrence's crew will repaint them.
>
> **Action item (you): flight plan for all four sites**
>
> Pick the camera and lens, set the flying altitude for each site, and lay out the flight lines and exposures. Follow SM-07. Section 7 lists what goes in the plan. Kimberly signs it and it goes to Mark Vandenberg, the chief pilot at Marsh Harrier, who loads the lines from it.
>
> Hand over:
>
> 1. The flight plan as an Excel workbook (.xlsx), with the camera, site and line tables and the flight conditions.
> 2. The flight maps as one PDF, a sheet for each site.
>
> Kimberly wants both by Tuesday, September 22. Mark needs the camera choice by the 25th.
>
> **Files:** SM-07, the Marsh Harrier equipment list, the 2026 register, Dwight's email, and the 2025 base drawing (DXF) for each of the four sites. The mapping limits are on the drawings.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026\_Landfill\_Mapping\_Register.xlsx](inputs/2026_Landfill_Mapping_Register.xlsx) · Excel workbook, 7 KB
- [Altitude\_limits\_by\_site.eml](inputs/Altitude_limits_by_site.eml) · email, 1 KB
- [BLN\_Blackbird\_Neck\_2025\_base.dxf](inputs/BLN_Blackbird_Neck_2025_base.dxf) · CAD drawing (DXF), 77 KB
- [FRN\_Furnace\_Run\_2025\_base.dxf](inputs/FRN_Furnace_Run_2025_base.dxf) · CAD drawing (DXF), 114 KB
- [Marsh\_Harrier\_Equipment\_List\_2026.pdf](inputs/Marsh_Harrier_Equipment_List_2026.pdf) · PDF, 4 KB
- [REP\_Repaupo\_Creek\_2025\_base.dxf](inputs/REP_Repaupo_Creek_2025_base.dxf) · CAD drawing (DXF), 87 KB
- [SM-07\_Aerial\_Photography\_Rev5.docx](inputs/SM-07_Aerial_Photography_Rev5.docx) · Word document, 39 KB
- [TOH\_Tohickon\_Ridge\_2025\_base.dxf](inputs/TOH_Tohickon_Ridge_2025_base.dxf) · CAD drawing (DXF), 92 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Fall\_2026\_Flight\_Maps.pdf](output/Fall_2026_Flight_Maps.pdf) · PDF, 409 KB
- [Fall\_2026\_Flight\_Plan.xlsx](output/Fall_2026_Flight_Plan.xlsx) · Excel workbook, 26 KB

Fall\_2026\_Flight\_Maps.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Fall_2026_Flight_Maps.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="Fall_2026_Flight_Maps.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> I've built the flight plan workbook and the flight maps PDF (four 11 x 17 sheets, 1 in = 1,000 ft). Both are ready for Kimberly's review and signature. The "Prepared by" line on the plan is blank for you to fill in.
>
> **Camera to give Mark by the 25th: UE-100**, the UltraCam Eagle Mark 3 with the 100 mm lens, in the Navajo. It is the only setup that meets SM-07 at all four sites.
> - **UE-80 and P1-50:** at Repaupo Creek they would have to fly well below the 2,800 ft floor to meet the ground pixel size (GSD) limit.
> - **P1-90:** it meets the GSD and altitude limits everywhere, but its base-height ratio is about 0.16 against the required 0.20. It also has too much image motion at the three active sites.
>
> | Site | Planned altitude (ft MSL) | Lines | Exposures |
> |---|---|---|---|
> | Repaupo Creek | 3,000 | 2 | 20 |
> | Tohickon Ridge | 3,450 | 3 | 36 |
> | Blackbird Neck | 3,900 | 2 | 16 |
> | Furnace Run | 3,500 | 3 | 42 |
> | **Job** | | **10** | **114** |
>
> **Photo window (EST):** 9:35 a.m. to 1:55 p.m. on November 9, and 10:05 a.m. to 1:30 p.m. on November 20. For the days between, the plan uses the November 20 window.
>
> **Points for Kimberly before signing**
> - **Furnace Run has the least sidelap room.** It holds 30 percent with one line 75 ft off and the airplane 100 ft low. If two neighboring lines drift 75 ft apart while 100 ft low, it drops to about 27 percent over the highest ground. I kept three lines because SM-07 calls for the fewest that work.
> - **Tohickon Ridge has almost no GSD room.** It is 1.499 in against the 1.5 in limit at the top of the altitude band.
> - **The plan depends on Peggy's November elevations.** Please have her tell us if the fill plans change. Furnace Run needs a new plan if fill goes above 925 ft, and Tohickon Ridge if ground goes below 410 ft. The limits for every site are at the bottom of the Sites sheet.
>
> **My choices where SM-07 leaves room**
> - The long axis is the long side of the smallest rectangle around the mapping limits.
> - Line spacing is midway between the smallest and largest SM-07 allows.
> - Lines can be flown in either direction.
>
> Files are in output/:
> - Fall_2026_Flight_Plan.xlsx
> - Fall_2026_Flight_Maps.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 3 |
| Without it | nothing | 0 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The camera choice, altitudes, line coordinates and daylight hours all check out against the manual and site drawings. The loosely worded drift note and typed-in coordinates change nothing the manager signs or the pilot loads.
- **Nothing** (counts). Camera, altitudes, flight lines and photo times follow the manual and the air traffic limits, and the coordinates are right. The loosely worded drift note and typed-in coordinates change nothing the pilot or the signer does.
- **Nothing**. Camera choice, altitudes, flight lines and photo times follow the company standard and match the site drawings. The loose overlap sentence errs on the cautious side, and the typed coordinates are correct, so neither changes the flight.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The start and end coordinates of the flight lines are typed in, while spacing, length and altitude recalculate. If a ground elevation is updated, the line table contradicts itself without warning. The coordinates are correct as issued. *(layout or craft)*
2. The Furnace Run note says photo overlap between lines falls to about 27 percent if two lines drift 75 ft apart. That takes 150 ft, with each line 75 ft off in opposite directions. At 75 ft apart, overlap still holds 30 percent. *(wording)*

The verdict: The flight plan is sound and ready to sign: camera, altitudes, line coordinates, photo counts and sun times all check out, and the maps match. Its only flaws are one loosely worded overlap note and line coordinates that will not update if ground elevations change.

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
| What it does best | Every altitude, spacing and line end point meets the company standard across the full altitude band, and all four cameras are tested at every site. | It picks the only camera that works at all four sites, proves it, and gives correct altitudes and line coordinates ready to load. | It picks the only camera that works at all four sites and proves it with every setup tested, using November 2026 ground elevations throughout. |
| What holds it back | Line coordinates are typed in, so a changed ground elevation would leave the line table out of step without any warning. | Line coordinates are typed in, so a late change in ground elevation would leave the line table out of step without any warning. | Line coordinates are typed in, so a changed ground elevation would update spacing and altitude but leave the end points stale without warning. |
| Why this grade | The camera choice, altitudes and flight lines are right and match the base drawings. The maps are clear and to scale, and the manager is told where margins are thin. The two slips would not affect the flight. | Camera, altitudes, lines and photo times all follow the company standard and check out. The maps are clean and to scale, and the signer is told where margins are thin. The two slips change nothing that gets flown. | Camera, altitudes, flight lines and photo windows all meet the company's manual, and the maps are clear and to scale. Kimberly could sign it and the pilot could load it. The two slips change nothing flown. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Camera choice, altitudes, line coordinates, overlaps and photo times check out against the company standard, drawings and air traffic limits. The faults sit in side notes about what-if cases and change nothing the pilot loads or flies.
- **Nothing** (counts). The camera choice, altitudes, line coordinates, photo times and maps are right and meet the company standard. The faults are a loosely worded drift warning and a what-if note, and neither changes what gets flown.
- **Nothing**. The camera choice, altitudes, flight lines, coordinates and photo times follow the company's rules and match the site drawings. The faults are in side notes about what-if cases and do not change what gets flown.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The plan says that if Tohickon Ridge ground drops below 410 ft, just lower the altitude. At the next step down, photo overlap falls to 59.6 percent, under the required 60. Exposure spacing and line end points must be reworked too. *(reasoning or advice)*
2. The plan and message say sidelap at Furnace Run falls to about 27 percent if two lines drift 75 ft apart. That takes 75 ft by each line, 150 ft in total. At 75 ft apart it still holds 30 percent. *(wording)*
3. In the line table, end-point coordinates are typed in while spacing, length and altitude recalculate. Changing a ground elevation leaves old coordinates beside new spacing, with no warning. The table is correct as delivered. *(layout or craft)*

The verdict: The flight plan and maps are correct and ready to sign: camera, altitudes, line layout, coordinates and photo windows all check out against the office standard. The only faults are two loosely worded cautions and coordinates that do not update if ground elevations change.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Picks the one camera that works at all four sites and gives correct, loadable flight lines with every manual limit checked at worst case. | It picks the only camera that works at all four sites and proves it, using November ground elevations and the full altitude band. | It picks the one camera that works at all four sites and proves it by testing every setup at every site against the manual. |
| What holds it back | Its advice on changed conditions is loose: lowering the Tohickon altitude also needs new spacing, and the Furnace Run drift warning is misworded. | Advice on what to do if conditions change is slightly off, and typed-in line coordinates would not update with new elevations. | Its advice for changed ground at Tohickon Ridge is incomplete: lowering the altitude also means reworking exposure spacing and line end points. |
| Why this grade | Camera, altitudes, lines and photo times are right and follow the manual. The maps are clear and to scale, and tight spots are flagged before signing. The slips touch only what-if advice, not the plan to be flown. | Camera, altitudes, lines and maps all follow the company manual and are correct as delivered. The manager can sign it and the pilot can load it. The few slips concern only what-if situations, not the plan itself. | The camera, altitudes, flight lines and maps are right and ready to sign and load. Tight margins are flagged for the approver. The few slips concern what-if notes, not the plan to be flown. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reworked planned altitudes from the GSD limits, the 100 ft band, November 2026 ground and air traffic limits: 3,000 / 3,450 / 3,900 / 3,500 ft all agree
- Recalculated GSD, footprints, overlap, base-height, exposure spacing, cycle time, fewest lines and exposures per line at all four sites: all agree with SM-07
- Checked all four camera setups at all four sites: UE-100 is the only one that passes everywhere, and the stated reasons for rejecting the others hold
- Fitted the smallest rectangle to each MAP-LIMITS polyline in the DXFs: dimensions, bearings (40, 78, 352, 118) and centers match the plan
- Checked all 10 lines' end coordinates: length, bearing, spacing and centering are right, and at least two stations fall outside the mapping limits at each end
- Computed the sun at 25 degrees for November 9 and 20 at all four sites: 9:35 to 1:55 and 10:05 to 1:30 EST are right and hold at every site
- Checked the true north notes against state plane convergence at each site: amounts and directions are right
- Looked at all four map sheets: 11 x 17, 1 in = 1,000 ft, with limits, contours, stations, tower and flares, grid, north arrow and scale bar present and matching the line table
- Checked register, email and equipment list figures carried into the workbook: no transcription errors found
- Tested the Furnace Run line drift claim: 75 ft of extra separation gives 30.1 percent sidelap, 150 ft gives 27.2 percent
- Changed Tohickon Ridge lowest ground to 405 ft and recalculated: altitude and spacing on the Lines sheet changed but the coordinates did not

Inspector 2:

- Recomputed altitude, GSD, footprint, overlap, base-height ratio, exposure spacing and time, line count and line spacing for all four sites from SM-07, the register, the ATC email and the equipment list: all match
- Tested all four camera setups at all four sites: UE-100 is the only one that meets SM-07 everywhere; the stated reasons for rejecting the others are right
- Found the smallest rectangle around each DXF mapping limit: 4900x3400 at 040, 6200x4100 at 078, 4500x3600 at 352, 7300x5400 at 118 degrees, all as stated
- Checked every line end point against the DXF limits: bearings, lengths, side coverage of at least 300 ft and two exposures beyond the limits at each end all hold
- Computed sun altitude for both dates at all four sites: the windows of 9:35-1:55 and 10:05-1:30 EST are right and hold at every site
- Checked totals: 10 lines, 114 exposures, 75,590 ft, consistent across workbook, maps and message
- Checked the Furnace Run drift claims (30 percent and about 27 percent) and the ground-range limits (925, 764, 410 ft): correct
- Looked at all four map sheets: 11 x 17, scale, grid, coordinates, tower, flares, control panels, contours and north-arrow convergence match the DXFs
- Changed Tohickon Ridge lowest ground to 409 ft and recalculated the workbook: altitude, spacing and length update but the typed end coordinates do not
- Checked SM-07 section 7 contents: every required item is present

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Camera: UltraCam Eagle Mark 3 with the 100 mm lens (setup UE-100, calibrated 100.500 mm) in the Navajo. It is the only setup that works at all four sites. UE-80 tops out near 2,400 ft MSL at Repaupo Creek for 1.5 in GSD, below the 2,800 ft ATC floor. P1-90 has a base-height ratio of about 0.16 to 0.17, under the 0.20 minimum. P1-50 tops out near 1,550 ft MSL at Repaupo. Both Phase One setups also exceed half a pixel of motion at 100 kt and 1/2500 s at the Class 1 sites (0.81 in of motion against about 0.6 in allowed).
   - The work **agrees**
2. Planned altitudes, ft MSL: Repaupo Creek 3,000; Tohickon Ridge 3,450; Blackbird Neck 3,900; Furnace Run 3,500. The first, second and fourth are expected 2026 low ground + 3,140.6 ft (1.5 in GSD x 100.5 mm / 4 micron) - 100 ft band, rounded down to 50 ft. Blackbird Neck (2.0 in, 4,187.5 ft) would allow 4,100 but the 4,000 ft Dover ceiling less the 100 ft band gives 3,900.
   - The work **agrees**
3. GSD at lowest ground at planned altitude (top of band in parentheses): Repaupo 1.43 in (1.48); Tohickon 1.45 in (1.50, just under the limit); Blackbird 1.85 in (1.90); Furnace Run 1.43 in (1.48). Furnace Run must use the 2026 elevations 505 and 905, not 518 and 868 from the 2025 drawing.
   - The work **agrees**
4. Longest exposure spacing for 60 percent forward overlap at highest ground with the aircraft 100 ft low, rounded down to 10 ft: Repaupo 710 ft, Tohickon 700 ft, Blackbird 970 ft, Furnace Run 670 ft. Base-height ratios are about 0.25, 0.24, 0.26 and 0.24. Shortest time between exposures at 140 kt is about 2.8 s at Furnace Run, above 1.25 x 1.5 s = 1.875 s.
   - The work **agrees**
5. Widest line spacing for 30 percent sidelap (0.7 x footprint at highest ground, bottom of band): Repaupo 1,945 ft, Tohickon 1,923 ft, Blackbird 2,664 ft, Furnace Run 1,839 ft. Footprint widths there are about 2,778, 2,747, 3,806 and 2,628 ft.
   - The work **agrees**
6. Fewest lines, parallel to the long axis of the limits (grid bearings about 40, 78, 352 and 118 degrees) with the photo edge 300 ft outside: Repaupo 2, Tohickon 3, Blackbird 2, Furnace Run 3, total 10. Limits measure about 4,900 x 3,400, 6,200 x 4,100, 4,500 x 3,600 and 7,300 x 5,400 ft. Even spacing with the outside edges at exactly 300 ft is about 1,222, 977, 394 and 1,686 ft; somewhat wider even spacing is also acceptable up to the sidelap limit.
   - The work **agrees**
7. Exposures with two beyond the limits at each end: about 10 per line at Repaupo, 12 at Tohickon, 8 at Blackbird, 14 at Furnace Run, total about 114 (20 + 36 + 16 + 42), and about 14.3 statute miles of line. Counts may differ by one or so per line with how the stations are placed.
   - The work **agrees**
8. Daily photo window for 25 degree sun at Tohickon Ridge (about 40.46 N, 75.17 W, the northernmost site), EST: November 9 about 9:35 a.m. to 1:55 p.m.; November 20 about 10:00 a.m. to 1:30 p.m. From solar declination of about -17.0 and -19.7 degrees, rounded inward to 5 minutes.
   - The work **differs, and the work is right**: Sun reaches 25 degrees about 10:01:20 on November 20, so rounding inward gives 10:05, not 10:00.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
