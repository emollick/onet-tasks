# Design daylight-responsive lighting for a meter shop

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical Engineers](../README.md) › everyday assignment for O\*NET task 19617

> **O\*NET task:** Design electrical systems or components that minimize electric energy requirements, such as lighting systems designed to account for natural lighting.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Lay out new LED lighting and daylight dimming zones for a five-room water district shop building, using as little electricity as possible. |
|:---|:---|
| Employer (invented) | Elysian Basin Municipal Water District, Los Angeles, CA |
| To hand over | Lighting plan (PDF) and lighting workbook (Excel) |
| Time a person needs from scratch | **22 hours** (three estimates: 22, 22, 24) |
| Left for a person after the AI | **40 minutes**, so 97% of a person's time is saved (three judges: nothing, 40 minutes, 50 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#b14-relight** (Fletcher Yard, FE-26-031)
>
> **Wanda Willis** 8:12 AM  
> Need you on the Building 14 relight, back to me by Friday, May 15. Roofers start RF-2289 in July and the four new skylights are locked, so we're putting the new lights in while the lifts are there. Design it around the daylight. Lowest watts that still hold the fc targets.
>
> **Wanda Willis** 8:13 AM  
> All five interior rooms. Start the layout fresh, not one-for-one. Exterior and egress stay as they are.
>
> **Hector Richards** 8:20 AM  
> From the shop side: nothing hung over the monorail, and please don't make my guys work in the dark by the north wall. That corner's bad now.
>
> **Wanda Willis** 8:24 AM  
> Two things back from you, per ES-410 section 7:
> 1. Lighting plan, PDF, 11x17, to scale. Fixtures, daylit zones, control zones, sensors, switches, circuits.
> 2. Lighting workbook, .xlsx. Fixture schedule, room calcs, control zone schedule with settings, and annual kWh now vs. new.
>
> **Wanda Willis** 8:25 AM  
> Stay on the approved list and reuse the LP-14 lighting circuits. Mark which breakers come free. Julie Weaver's crew installs straight off the plan and Dmitri programs the controls off the zone schedule, so zone names have to match between the two.
>
> **Dmitri Lopez** 8:31 AM  
> Daylight run is in the folder, hourly for the full year, new skylights modeled. I need a setpoint, trim and time delay for every zone.
>
> **Wanda Willis** 8:33 AM  
> Files:
> - B14_A-101_plan.pdf and B14_A-101_background.dxf
> - ES-410_interior_lighting_standard.pdf
> - EBMWD_approved_lighting_2026.xlsx
> - B14_existing_lighting_survey.xlsx
> - B14_daylight_hourly.csv

Files that came with it ([all of them as text](inputs-as-text.md)):

- [B14\_A-101\_background.dxf](inputs/B14_A-101_background.dxf) · CAD drawing (DXF), 67 KB
- [B14\_A-101\_plan.pdf](inputs/B14_A-101_plan.pdf) · PDF, 9 KB
- [B14\_daylight\_hourly.csv](inputs/B14_daylight_hourly.csv) · CSV table, 430 KB
- [B14\_existing\_lighting\_survey.xlsx](inputs/B14_existing_lighting_survey.xlsx) · Excel workbook, 10 KB
- [EBMWD\_approved\_lighting\_2026.xlsx](inputs/EBMWD_approved_lighting_2026.xlsx) · Excel workbook, 11 KB
- [ES-410\_interior\_lighting\_standard.pdf](inputs/ES-410_interior_lighting_standard.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [B14\_lighting\_plan\_E-101\_E-102.pdf](output/B14_lighting_plan_E-101_E-102.pdf) · PDF, 32 KB
- [B14\_lighting\_workbook.xlsx](output/B14_lighting_workbook.xlsx) · Excel workbook, 1.2 MB

B14\_lighting\_plan\_E-101\_E-102.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="B14_lighting_plan_E-101_E-102.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="B14_lighting_plan_E-101_E-102.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> Wanda, the Building 14 plan and workbook are ready for your review. The design cuts connected load from 12,727 W to 3,147 W. Annual use drops from 34,999 kWh to 4,792 kWh, or 86%. All five rooms meet their fc targets, power limits and spacing rules.
>
> | Room | New fixtures | Design fc (target) | W | W/sf (limit) |
> |---|---|---|---|---|
> | 101 Meter shop | 30 LHB-120 | 52.2 (50) | 2,310 | 0.46 (0.50) |
> | 102 Parts stores | 15 LS-048 | 20.5 (20) | 480 | 0.29 (0.35) |
> | 103 Training | 12 TR-26 | 31.7 (30) | 228 | 0.32 (0.50) |
> | 104 Supervisor | 5 TR-26 | 34.2 (30) | 95 | 0.44 (0.50) |
> | 105 Corridor | 2 TN-20 | 10.3 (10) | 34 | 0.21 (0.35) |
>
> In 101, LS-048 strips would save 6 W more on paper. It would take 72 of them, and they are listed for aisles and low bays, so I stayed with the high bays.
>
> **Decision for you: breakers**
> - **What comes free:** only ckt 7. Circuits 1, 3, 5, 9 and 11 are reused.
> - **Why not more:** on load alone the shop would fit on one breaker, which would also free 3 and 5. But the battery egress units are on ckt 6, so a tripped lighting breaker won't turn them on.
> - **The code point:** as I recall it, code (NEC/CEC 700.12) allows that setup only where the area has at least three lighting circuits, so I kept three. I had no code book to check against. Please have Plan Review confirm. If they accept fewer, 5 and then 3 can be freed with no change to the layout.
>
> **For Hector**
> - **Monorail:** every fixture is at least 5 ft from the monorail centerline.
> - **North wall:** it gets its own row and zone (101-N), which never dims for daylight. I estimate about 34 fc near the NW corner at night. The April survey's low reading was 14 fc, and it noted that corner as dark.
> - **Check at startup:** when the skylight rows dim, the north strip loses some of their light. Read it at midday on a bright day. If it's lower than at night, raise the 101-SKY setpoint.
>
> **For Dmitri**
> - **Settings:** all 16 zones have a setpoint, trim and time delay, with the same names on the plan and in the workbook. Where ES-410 calls for no delay, the schedule says "None".
> - **Restart level:** ES-410 doesn't say when lights come back on after a daylight shutoff. I used 10 minutes below the off level; change it if you prefer another.
>
> **For Julie**
> - **Before drilling:** check the fixtures near roll-up doors D1 and D2 against the door coils.
> - **Shop neutrals:** check whether the three shop circuits share a neutral at LP-14, and pull separate ones if they do.
> - **Corridor:** the two 1x4 fixtures each need a cross tee and a filler tile.
> - **My placements:** controller locations, sensor stems and wall station heights are my choices, because the job folder doesn't set them.
>
> Drawn, Checked and Approved are blank for your signatures.
>
> Files are in output/:
> - B14_lighting_plan_E-101_E-102.pdf
> - B14_lighting_workbook.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 40 minutes | 1 | 2 |
| Without it | 60 minutes | 2 | 4 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **50 minutes**. The layout, light counts, settings and energy figures are sound. But installers work straight from a drawing that shows one wiring run wrongly, and the shop's dark north wall shortfall is buried where nobody will act on it.
  - State in the summary, programming notes and drawing that the north wall gets about 34 to 43 foot-candles at night, and require the midday light reading there at start-up. (25 minutes)
  - Redraw the parts-store wiring on sheet E-101 so each of the five light groups has its own switched wire, or mark it clearly as five separate wires. (15 minutes)
  - Show the skylight light sensor in one place, inside the east side of the skylight well, on the plan, the section and the workbook's location list. (10 minutes)
- **60 minutes** (counts). The layout, light levels, power, energy and control settings are sound. But the crew installs straight from drawings that mis-show one room's wiring and a sensor, and the north wall shortfall the shop asked about is buried.
  - Redraw or clearly mark the parts-store wiring on sheet E-101 so each of the five lighting zones has its own switched wire back to its controller. (15 minutes)
  - Tell the requester and shop that the north wall falls below 50 foot-candles at night, and put the midday light check in the summary, programming notes and drawing notes. (25 minutes)
  - Settle one position for the skylight light sensor, inside the skylight well, and correct the plan, section drawing and coordinate list to match. (20 minutes)
- **60 minutes**. The layout, light levels, settings and energy figures are sound. But the crew installs straight from a drawing that miswires one room and misplaces a sensor, and the north wall warning is buried where nobody will act on it.
  - Correct the parts-store wiring on sheet E-101 so each of the five lighting zones has its own switched wire, instead of all being joined on one line. (20 minutes)
  - State on the summary, programming notes and drawing that the north wall gets about 34 to 43 foot-candles at night, and that a bright midday reading is required. (25 minutes)
  - Show the skylight light sensor in one place, inside the east side of the skylight well, on the plan, the section and the coordinate list. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The workbook implies the north wall lights hold 50 foot-candles, but its own table shows 34 to 43 there at night. That shortfall, and the midday check it calls for, sit on a back tab and never reach the summary, programming notes or drawings. *(reasoning or advice)*
2. On sheet E-101 all five parts-store lighting zones are drawn joined to one common wire. Each needs its own separately switched wire, as installer note 5 says and as sheet E-102 marks for the other rooms. *(layout or craft)*

Slips that would do no harm:

1. The skylight light sensor is shown in three places: the notes say inside the east side of the skylight well, the plan and coordinates put it just outside the opening, and the section puts it on the roof at the north edge. *(fact or figure)*
2. The installed light spacings are typed in, though the sheet presents them as formulas measured from the luminaire list. They are correct now, but the summary's spacing check would still say OK if a light were moved. *(does not work)*
3. The largest energy saving is labelled "Fewer, better luminaires", but the design goes from 50 lights to 64. The saving comes from lower wattage per light; the kWh figure itself is right. *(wording)*
4. The meter shop's zone controllers are listed in the workbook at 55 feet north but drawn on the plan at about 57 feet. The two should match. *(fact or figure)*

The verdict: The lighting design, zone settings and energy figures are sound and match between plan and workbook. However, it buries the fact that the north wall stays below the 50 foot-candle target, and the parts-store wiring is drawn misleadingly.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | about the same | about the same | better |
| Finish | better | better | better |
| What it does best | It designs to the lowest wattage that meets every room target, with matching zone names, full control settings and live energy calculations. | A complete, scaled lighting plan whose zones, circuits and control settings match a live-formula workbook, at the fewest watts the standard's spacing rules allow. | A complete, to-scale plan and live workbook whose zone names, circuits, settings and energy figures agree and follow the District standard closely. |
| What holds it back | The north wall falls short of 50 foot-candles at night, and that warning is buried on a back tab instead of told to the shop. | The north wall, the shop's one specific complaint, falls below 50 foot-candles, and that warning sits only on a back tab. | The north wall's night shortfall is buried on a back tab, and the parts-store wiring is drawn as one shared wire. |
| Why this grade | Crews and the controls programmer could work from this with few questions. The buried north wall shortfall and the parts-store wiring drawing need fixing, but the written notes cover the wiring and the design is sound. | Installer and programmer could both work from this. It meets every room's average light target, cuts energy 86% and explains the breaker choice. The parts-store wiring drawing and buried north wall warning need quick fixes, not a redesign. | It delivers both requested items in usable form, with lowest-watt choices justified and every zone's settings given. The wiring slip is corrected by its own installer note, and the north wall warning needs moving forward. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The layout, light levels, power and energy figures hold up, and zone names match. Written notes settle the separate wiring runs and the sensor's place in the skylight well. Calibrating that sensor is normal startup work for the programmer.
- **40 minutes** (counts). The layout, light levels, energy figures and zone names are sound. But electricians and the programmer work straight from these sheets, and the skylight sensor and parts stores wiring need short corrections to avoid wrong settings or rework.
  - Add a note to the zone schedule and plan telling the programmer to calibrate the skylight sensor against measured bench-height light before using the 50 and 75 settings. (15 minutes)
  - Redraw the parts stores wiring so each of the five light groups has its own marked run to its controller, matching the written note. (15 minutes)
  - Settle one position for the skylight sensor inside the east side of the well, and correct the plan symbol, section drawing and device list. (10 minutes)
- **50 minutes**. The layout, light levels, power and energy figures are sound and complete. But the crew installs straight from the drawing and the programmer from the table, and three spots there could cause wrong wiring or wrong dimming.
  - Tell the programmer, in both copies of the settings table, to calibrate the skylight sensor's reading against measured bench-height light before using the 50 and 75 settings. (20 minutes)
  - Redraw or mark the parts stores wiring so the plan shows five separate runs, one per light group, instead of one shared wire. (15 minutes)
  - Settle one position for the skylight sensor and make the plan, the section drawing, the installer note and the device list all show it. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The skylight zone, the largest dimmed group, has light levels set for bench height, but its sensor looks only at the skylight. Nothing tells the programmer to calibrate one to the other, so entering the numbers directly would dim or shut off lights wrongly. *(missing)*

Slips that would do no harm:

1. In the parts stores, the plan draws all five separately controlled light groups joined to one shared wire, with no marks for separate runs. Each needs its own. A written note on the same sheet says so, but the drawing contradicts it. *(layout or craft)*
2. The skylight sensor is shown in conflicting places. A note puts it inside the east side of the skylight well, the plan and device list put it 0.7 ft outside the opening, and the section draws it on the roof at the north edge. *(layout or craft)*

The verdict: A sound, well-checked design: light levels, power, spacing, daylight zones and the 86% energy saving all hold up. Before issue, it needs a calibration step for the skylight sensor, plus clearer drawing of the parts-store wiring and that sensor's location.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | A lowest-wattage layout that meets every room target, with sound hourly energy figures and zone names that match between plan and workbook. | It meets every light target at very low watts, with alternatives compared, formulas live and zone names matching between plan and workbook. | Every room meets its light target at low wattage, with live calculations, matching zone names and a to-scale plan the crew can install from. |
| What holds it back | The skylight zone's settings are bench light levels, but its sensor sees only the skylight, and nobody is told to calibrate it. | The skylight zone's sensor sees only the skylight, yet nothing tells the programmer to calibrate it to bench-level light settings. | The skylight sensor has no calibration instruction linking its reading to bench light levels, so the largest dimmed zone could be programmed wrongly. |
| Why this grade | It meets every light and power limit, its energy totals check out, and it explains the breaker choice carefully. The missing skylight sensor calibration note and a muddled wiring drawing are fixable with short notes. | Both deliverables are complete, follow the District standard and can nearly be built as drawn. The breaker advice shows real trade knowledge. The missing sensor calibration note and wiring drawing slip are fixable with short notes. | It delivers a complete, checked design and spots issues many would miss, such as emergency lighting and the dark north wall. The missing skylight sensor calibration note and small drawing conflicts can be fixed by quick markup. |

<details>
<summary>1 report that did not hold when checked</summary>

- The corridor uses 1x4 TN-20 fixtures set in half of a 2x4 tile, with an added cross tee and filler tile. ES-410 3.5 requires luminaires in lay-in ceilings to sit in full grid tiles. The extra tee work is disclosed, but nowhere is it identified as a departure from the standard. Two TR-26 would comply.
  - Dropped: TN-20 is approved for lay-in ceilings, draws fewest watts and replaces existing 1x4s. The cross tee and filler are disclosed on plan, workbook and message. Defensible choice.

</details>

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Lumen method recalculated for all five rooms (RCR, CU interpolation, LLF, rack factor): 52.2 / 20.5 / 31.7 / 34.2 / 10.3 fc, all match
- Type comparison, W/sf limits, spacing and wall distances checked: correct, and the lowest-watt workable options were used
- Hourly energy rebuilt from the daylight CSV (8,760 rows, 2,750 open hours): all seven daylit zones match; daylight data copied with no differences
- Existing load and energy from the survey: 12,727 W and 34,999 kWh match
- Daylit zone limits worked out from A-101 windows and skylights: match; every luminaire is in the right zone
- Luminaire coordinates checked against the DXF grid, diffusers, skylights and monorail: all clear, troffers sit in full tiles
- Plan scales measured: 3/32, 1/4 and 1/12 in per ft are true on 11x17
- Zone names, quantities, circuits and settings compared between E-101, E-102 and the workbook: they agree
- Sensor coverage and photosensor view circles checked against the approved controls list: within ratings
- Circuit loads and the three-circuit egress reasoning checked: sums are right and the code point is flagged for confirmation
- NW corner estimate recomputed with a cosine source plus even bounce: the sheet's 34.5 fc is consistent with its stated method
- Control settings searched for how to scale the open-loop skylight sensor: nothing found

Inspector 2:

- Lumen method redone for all five rooms (RCR, CU interpolation, LLF, rack factor): 52.2, 20.5, 31.7, 34.2 and 10.3 fc. All match.
- Connected watts, W/sf, power limits, trims and spacing/wall limits rechecked: all match ES-410. Alternative fixture counts also check out.
- Annual kWh recalculated independently from the 8,760-hour CSV: 4,791.9 kWh new and 34,999 kWh existing. Both match, zone by zone.
- The daylight, survey and approved-list data copied into the workbook match inputs/. No formula errors found.
- Daylit zone limits rebuilt from window, skylight and ceiling heights, and all 64 fixtures tested against them: all are in the right zone.
- Fixture positions checked against the DXF: monorail clearance is 5.25 ft, nothing sits under a skylight, and no troffer is on a diffuser. The TN-20s use half tiles.
- Wall stations checked against the DXF door hinges: all are on the latch side.
- Circuit loads and the freed breaker checked: totals agree, ckt 7 comes free, and the three-circuit code point is correctly recalled.
- Zone names, quantities, circuits and settings compared between E-102 and the workbook: they match.
- Both plan sheets measured: the stated scales are right. Wiring on E-101 was traced by eye, and Room 102 is drawn as one common run.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Daylit zones: Room 101 skylit x 0-84, y 21.4-50.6 (2,453 sf, 0.7 x 18 ft = 12.6 ft each way); primary x 1-66, y 0-10 (650 sf); secondary x 1-66, y 10-20 (650 sf). Room 103 primary y 0-8 and secondary y 8-16, full width (240 sf each). Room 104 primary y 0-8, secondary y 8-13.5. Rooms 102 and 105 have none.
   - The work **agrees**
2. Room 101 best layout: 30 LHB-120 (5 rows x 6). RCR 1.64, CU 0.90, 52.2 fc against 50, 2,310 W, 0.46 W/sf. 14.95 ft maximum spacing, 7.5 ft wall limit, monorail and skylights rule out fewer fixtures on a regular grid. With rows near y = 6, 18, 30, 42, 54: 12 skylit, 5 primary, 5 secondary, 8 not daylit (north row of 6 and 2 by door D1).
   - The work **agrees**
3. Room 102: 15 LS-048, three per aisle and three in receiving. RCR 3.48, CU about 0.73 x 0.81 x 0.80 gives 20.5 fc against 20, 480 W, 0.29 W/sf.
   - The work **agrees**
4. Rooms 103, 104, 105: 12 TR-26 (31.7 fc, 228 W, 0.32 W/sf); 4 TR-33 (34.7 fc, 100 W, 0.46 W/sf); 2 TN-20 (10.3 fc, 34 W, 0.21 W/sf). Equivalent picks within a few watts are fine.
   - The work **agrees**
5. Trims (target / design fc) for this layout: 101 about 96%, 102 97%, 103 95%, 104 86%, 105 97%. Daylight zones go off at 150% of target: 75 fc in 101, 45 fc in 103 and 104.
   - The work **agrees**
6. Existing: 12,727 W (101 10,233; 102 1,320; 103 792; 104 264; 105 118) x 2,750 h = 34,999 kWh a year.
   - The work **agrees**
7. New: about 3,152 W connected (0.40 W/sf, 75% lower) and about 4,800 kWh a year with trim, hourly daylight dimming and occupancy credits, an 86% saving. Room 101 is about 3,580 kWh of it. Other sound layouts should land near 4,500 to 5,300 kWh.
   - The work **agrees**
8. LP-14: the whole shop is 2,310 W, 8.3 A at 277 V, so at least two of circuits 1, 3, 5, 7 come free (three if the shop goes on one circuit). Circuits 9 and 11 serve 102 and 103-105. Circuits 2, 4, 6, 8 are not touched.
   - The work **differs, and the work is right**: Frees only circuit 7; keeps three shop circuits for the emergency-lighting code rule, and explains how to free 5 and 3.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
