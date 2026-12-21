# Design the Field 7 waterway and basins

[All jobs](../../../README.md) › [Science](../../README.md) › [Conservation Scientists](../README.md) › demanding assignment for O\*NET task 22140

> **O\*NET task:** Compute design specifications for implementation of conservation practices, using survey or field information, technical guides or engineering manuals.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design two sediment basins, a buried outlet pipe and a grassed waterway for an eroding farm field, with calculations, construction drawings and a memo. |
|:---|:---|
| Employer (invented) | Detroit Straits Water Authority, Detroit, MI |
| To hand over | Excel design workbook, 11 x 17 PDF drawing set and two-page Word memo |
| Time a person needs from scratch | **76 hours** (three estimates: 72, 76, 80) |
| Left for a person after the AI | **10 hours 50 minutes**, so 85.7% of a person's time is saved (three judges: 8 hours 15 minutes, 10 hours 50 minutes, 13 hours 20 minutes) |
| Mistakes that matter | **9**, and 4 harmless slips |
| The AI worked for | 41 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Detroit Straits Water Authority – Work Management**
>
> **WO 118264** | Land Resources | Priority 2 | Status: ASSIGNED  
> **Site:** Ash Creek Farm, Field 7 (Washtenaw Co.)  
> **Requested by:** Alan Miller, Manager, Land Resources  
> **Reviewer:** Isabella Howell, PE  
> **Entered:** Tue 12 May 2026, 11:52 | **Due:** Fri 22 May 2026
>
> **Description**
>
> Need the Field 7 gully job designed and drawn so it can go to bid. Two basins (A up top, B below it), risers into a common underground outlet, and a grassed waterway from below B down to Larkin Drain with a rock chute at the end. Survey, soils, subareas, drain sheet, gas company terms and Lawrence's email are attached. Design to LRM-07 Ch. 7.
>
> Ridges and waterway centerline are staked where Lawrence and I agreed. Leave them there. Everything else is yours to size.
>
> Two things from Lawrence (tenant) that I need settled, not parked:
>
> - He wants 40 ft of grass max. Can he have it? If not, what does he get and why?
> - He wants the basin pipe to let out at the top of the waterway, which saves us roughly 1,200 ft of trench and the gas crossing. If that works, do it.
>
> Contractor has a hole June 22 to July 10 and I'd like everything in the ground, seed included, before he leaves. Put dates on the drawings.
>
> **Hand over**
>
> 1. Design computations, .xlsx, live formulas where it's practical. Isabella will change numbers and see what moves. If you route in code, paste the results in and attach the script.
> 2. Drawing set, one PDF, 11 x 17, to scale. This is what the contractor bids and stakes from, so elevations, layout table, quantities, materials and notes all have to be on there.
> 3. Memo to Isabella and me, .docx, two pages max. What you designed, what wouldn't fit and what you did about it, the two Lawrence answers, and anything she has to sign off or we have to line up before June 22.
>
> No cost estimate, Christine is doing that off your quantities. I'm in budget hearings most of this week and next so go with your best call and write it down.
>
> Alan

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026-05-07\_Fowler\_gas\_crossing.eml](inputs/2026-05-07_Fowler_gas_crossing.eml) · email, 2 KB
- [2026-05-08\_Espinoza\_field7.eml](inputs/2026-05-08_Espinoza_field7.eml) · email, 1 KB
- [AC07\_base.dxf](inputs/AC07_base.dxf) · CAD drawing (DXF), 175 KB
- [AC07\_field\_notes\_2026-04-21.pdf](inputs/AC07_field_notes_2026-04-21.pdf) · PDF, 5 KB
- [AC07\_site\_map.pdf](inputs/AC07_site_map.pdf) · PDF, 57 KB
- [AC07\_soils\_memo\_2026-05-04.docx](inputs/AC07_soils_memo_2026-05-04.docx) · Word document, 38 KB
- [AC07\_subareas\_2026-05-06.xlsx](inputs/AC07_subareas_2026-05-06.xlsx) · Excel workbook, 7 KB
- [AC07\_topo\_2026-04-21\_PNEZD.csv](inputs/AC07_topo_2026-04-21_PNEZD.csv) · CSV table, 34 KB
- [LRM-07\_Ch7\_Rev6.pdf](inputs/LRM-07_Ch7_Rev6.pdf) · PDF, 14 KB
- [Larkin\_Drain\_profile\_sheet\_4.pdf](inputs/Larkin_Drain_profile_sheet_4.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Field7\_Design\_Computations.xlsx](output/Field7_Design_Computations.xlsx) · Excel workbook, 635 KB
- [Field7\_Drawings\_11x17.pdf](output/Field7_Drawings_11x17.pdf) · PDF, 496 KB
- [Field7\_Memo.docx](output/Field7_Memo.docx) · Word document, 40 KB
- [field7\_surface.py](output/field7_surface.py) · Python code, 8 KB

Field7\_Drawings\_11x17.pdf (the first 1 of 13 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="Field7_Drawings_11x17.pdf, page 1" width="420"></a>

Field7\_Memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Field7_Memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Alan, the Field 7 design is done: a computations workbook, a 13-sheet drawing set and a two-page memo. The ridges and centerline stay where they were staked. The drawings are marked FOR PE REVIEW and shouldn't go to bid until Isabella seals them.
>
> **Lawrence's two questions**
> - **40 ft of grass:** yes on about half the length, no on the rest. It has to be 48 ft through the flat middle (3+55 to 8+00) and 51 ft for a short flare at the gas line. The waterway can't go deeper there without losing cover on Line 88. The extra comes to about 0.1 acre.
> - **Letting the basin pipe out at the top of the waterway:** no. The outlet would be under water in the 10-year storm, and the added flow would overload the sandy upper reach. The pipe goes to Larkin Drain, crossing under Line 88 with 25 in. clear.
>
> **Your schedule:** permanent seed can't go in by July 10. Brome and fescue seeded in midsummer mostly fail, so July gets oats, straw and blanket, and the permanent mix goes in on a second trip August 10–28. The manual gives no seeding dates. These come from general knowledge, so please have someone check them against the NRCS table. The June 22 – July 10 schedule has no rain days in it.
>
> **Isabella's main decision:** I used the sheet-flow lengths GIS supplied, 180 to 240 ft. Current NRCS practice stops at 100 ft, and the manual is silent. If she wants 100 ft, the pools, risers and pipe still work. The upper waterway, gas crossing, overflows and chute stone would have to be resized, so she needs to decide before anything goes to Erie Huron. Her other sign-off items are in the memo.
>
> **Dates to hold before June 22**
> - **May 29:** Isabella's review finished and drawings sealed.
> - **June 1:** sheets 5 and 7 to Alexander Fowler at Erie Huron. Also start the drain, soil erosion and wetland permit questions; I found no permits in the file.
> - **June 8:** 14-day written notice to Erie Huron.
>
> Before bidding, agree with Lawrence on the grass widths, access and the borrow area, which is probably in corn.
>
> I left "Designed by" on the drawings and "From" on the memo blank for you to fill in. There is no cost estimate; Christine can work from sheet 12. The workbook recalculates when Isabella changes a number, except the grey survey-based cells, which need the attached script.
>
> Files are in /work/output:
> - Field7_Memo.docx
> - Field7_Drawings_11x17.pdf
> - Field7_Design_Computations.xlsx
> - field7_surface.py

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **8 hours 15 minutes**. The design is thorough and mostly sound, but it rests on storm flows that are probably too low, so the sandy stretch could erode. Some drawing instructions would also block working drains or confuse the contractor and gas inspector.
  - Recalculate storm flows using the accepted 100 ft sheet-flow limit, then resize the waterway, gas crossing, overflows and chute stone, and update drawings, quantities and memo. (5 hours)
  - Give the nine old field drains on the west side a working outlet instead of plugging them, and correct the plan, details, quantities and schedule. (60 minutes)
  - Rework Basin B's overflow so its low east corner sits in undisturbed ground, as the manual requires, and correct the layout points and details. (45 minutes)
  - Recheck how narrow the flat middle stretch can be if dug deeper away from the gas line, and correct the width and reasons given to the tenant. (40 minutes)
  - Fix the gas company papers: limit the minimum finished level to over the pipe, add the plan sheet, and book the inspector for every day of easement work. (30 minutes)
  - Make the soil figures agree: how much topsoil returns to the borrow area, and where soil dug from the ridge B trench goes. (20 minutes)
- **10 hours 50 minutes** (counts). The layout, basins, pipe route and drawings are sound and thorough. But the waterway is sized on flows most reviewers would call too low, and a few drawing instructions would mislead the contractor or the gas company.
  - Redo the storm flows with 100 ft sheet flow, then resize the waterway, gas crossing, overflows and chute stone, and update the workbook, drawings, quantities and memo. (7 hours)
  - Give the nine old field drains west of the waterway a collecting pipe and outlet instead of plugs, and correct the plan, details, layout, quantities and schedule. (75 minutes)
  - Try a deeper, narrower flat middle away from the gas line, then correct the width, the reason and the 40 ft flooding claim given to the tenant. (60 minutes)
  - Move or reshape basin B's overflow so its whole crest is cut into undisturbed ground, and correct the plan, detail and stakeout points. (45 minutes)
  - Make the soil figures agree: topsoil returned to the borrow area, and where the soil dug from the ridge B trench goes. (25 minutes)
  - Reword the gas crossing sheet so the 863.29 minimum level applies only over the pipe, not across the whole easement. (10 minutes)
  - Add the plan on sheet 3 to the gas company package, and book its inspector for every day of work in the easement, including August. (15 minutes)
- **13 hours 20 minutes**. The design is thorough and mostly sound, but it recommends flows that are probably too low for the sandy stretch. The drawings also tell the contractor to plug drains the design relies on, so they cannot go to bid yet.
  - Settle the runoff timing with the reviewing engineer at the accepted 100 ft limit, then resize the waterway, gas crossing, overflows and chute stone, updating drawings, quantities and memo. (8 hours)
  - Design an outlet for the nine old field drains on the west side, replacing the order to plug them, and correct the drawings, layout and quantities. (2 hours)
  - Rework the flat middle stretch to be deeper and narrower where possible, then correct the width, reason and flooding claim in the answer to the tenant. (75 minutes)
  - Adjust basin B's overflow so its low downstream corner sits in undisturbed ground, or get the engineer's agreement to another detail, and correct the stakeout points. (60 minutes)
  - Correct the gas crossing papers: limit the minimum level to over the pipe, add the plan sheet to the package, and book the inspector for every easement workday. (35 minutes)
  - Make the soil figures agree: how much topsoil returns to the borrow area, and where soil dug from the ridge B trench goes. (30 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Runoff timing uses 180 to 240 ft of sheet flow, though accepted practice stops at 100 ft. At 100 ft, flows rise from 25 and 37 cfs to about 32 and 47, and the sandy upper waterway would erode. The memo discloses this but recommends the lower flows. *(reasoning or advice)*
2. The drawings tell the contractor to plug nine old field drains beside the waterway. The same sheet relies on those drains to keep the west bank dry, and the runoff figures assume they work. They need an outlet, not a plug. *(reasoning or advice)*
3. The memo tells the tenant the flat middle must be 48 ft wide because digging deeper would uncover the gas line. Away from the crossing it can go deeper and narrower, to roughly 42 to 46 ft, with the gas cover unchanged. *(reasoning or advice)*
4. The memo says that at 40 ft wide the 10-year storm would stand 0.1 to 0.3 ft over the field edge. The water would stay just below the edge; what is lost is part of the manual's required 0.3 ft safety margin. *(fact or figure)*
5. The gas crossing sheet says nothing in the easement may be finished below 863.29. The design's own finished bottom is 862.84 at 3+00, inside the easement. The limit applies only over the pipe, so contractor and gas inspector get conflicting orders. *(fact or figure)*
6. The memo books the gas company's inspector for 25 and 26 June only. The gas company requires one for all easement work, and the schedule also has digging, shaping, topsoil and August seeding there on other days. *(missing)*
7. The gas company asked for a plan and profile of the crossing. The memo sends sheets 5 and 7, which have no plan view; the plan is on sheet 3. An incomplete package could delay consent before 22 June. *(missing)*
8. Basin B's overflow is drawn as cut entirely into undisturbed ground, as the manual requires. At the staked spot, the downstream corner of its east end is up to about 0.4 ft too low and needs fill, which the notes say must stop work. *(does not work)*
9. The memo lists what must be redesigned if the reviewer chooses 100 ft sheet flow but omits the flat middle reach. The workbook shows that reach also becomes too shallow, so it would need to be wider or deeper too. *(missing)*

Slips that would do no harm:

1. Soil returning to the borrow area does not add up. One sheet says replace 0.8 ft of topsoil, about 320 cu yd; another sends 590 cu yd there. The soil dug from the ridge B trench has no stated destination. *(fact or figure)*
2. The memo's 100 ft sheet-flow figures (33 and 48 cfs, 28 ft bottom) come from a shortcut. The workbook's own method gives about 32 and 47 cfs, and a 26 ft bottom would pass. The conclusion to widen still holds. *(fact or figure)*
3. Cover left over the old clay tile main is given as 1.1 ft, which is true only at the centerline. It falls to about 0.8 ft near the west edge of the bottom. Rigid pipe is the right fix either way. *(fact or figure)*
4. The memo says carrying the basin pipe's flow in the waterway needs more than 40 ft of grass where the tenant now gets 40. A 22 ft bottom there would fit in about 39.4 ft. The 'no' still stands because the outlet would be under water. *(fact or figure)*

The verdict: A thorough, buildable-looking design that handles the basins, drain levels, gas clearance and seeding dates well. It is not ready for bid: runoff is probably understated, old field drains are wrongly plugged, the tenant's width answer is poorly justified, and the gas-company instructions conflict or fall short.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It delivers a complete, buildable 13-sheet design with a live workbook, and catches the drain datum shift, gas cover limits, wet sand and seeding-season problem. | A complete, linked design package that catches the datum shift, gas cover, tile and seeding problems and gives the tenant two firm answers. | It catches the hard site traps (drain datum, gas line cover, wet sand, short storage) and turns them into a complete, scaled, biddable drawing set. |
| What holds it back | It recommends runoff flows based on overlong sheet flow, so the sandy upper waterway is undersized by current practice, and it tells the contractor to plug working field drains. | It sizes the waterway on sheet-flow lengths beyond accepted practice, so the reviewer may well require the waterway and gas crossing to be redone. | It recommends runoff flows based on overlong sheet-flow lengths, so the sandy upper waterway is undersized by accepted practice and may need redrawing. |
| Why this grade | Everything requested is here, both tenant questions get firm answers, and most site traps are handled. The runoff choice and drain notes need correcting, but the main one is flagged for the reviewing engineer before bidding. | Everything requested is there, usable and mostly right, and the biggest doubtful choice is openly put to the engineer. Conflicting notes on field drains and the gas easement need fixing before bidding, which normal review would handle. | Everything requested is here and both tenant questions get firm, mostly sound answers. The runoff assumption is openly put to the engineer, but it, the old-drain instructions and the gas-crossing notes need correcting before bidding. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated runoff, Tc, graphical peaks, n-VR depths and effective stress in my own code: 25.0 and 36.9 cfs, depths and stresses match the workbook.
- Ran field7\_surface.py on the supplied CSV and DXF: storage, routing, pipe cover and earthwork match the pasted values.
- Recalculated the workbook in LibreOffice as issued, with 100 ft sheet flow, and with a 6 in. orifice: it responds and flags CHECK correctly.
- Checked the Larkin datum shift (-0.56 ft), 10-year level 854.70, design bottom 851.00 and outlet invert 854.75: correct.
- Checked Line 88 cover (4.01 ft), clearance under it (25 in.), pipe capacities, orifice flows, overflow lengths and stone size: correct.
- Converted 36 layout-table points from station/offset to coordinates: all within 0.5 ft, nearly all within 0.1 ft.
- Checked the 2026 dates, weekdays, the 3 July holiday, the 14 working days and the 14-day notice: correct.
- Tested the memo's reason for refusing 40 ft against workbook sheet 17: fails, because the 10-year water stays below the field edge.
- Compared notes between drawing sheets: conflicts found on the easement grade limit, the W1 laterals and the borrow-area topsoil.
- Compared the sheets to be sent to Erie Huron with what Fowler asked for: the plan view is missing.

Inspector 2:

- Recalculated the workbook in LibreOffice: no errors, and every summary value matched the issued file.
- Checked hydrology by formula against LRM-07 (CN, Tc, peak flows of 25.0 and 36.9 cfs, basin volumes, sediment): agrees.
- Ran field7\_surface.py on the survey CSV and DXF: stage-storage, pools 898.71 and 891.77, drawdown and earthwork all reproduce.
- Checked the NGVD to NAVD shift (-0.56 ft), the Larkin levels at 41+20 and the drain flow direction: correct.
- Solved grass channel depth, n and stress independently for all reaches: matches sheets 9 to 12.
- Checked Line 88 cover (4.01 ft), clearance (25 in.), crossing angle, pipe capacity and chute stone: correct.
- Repeated the 100 ft sheet-flow test in the workbook: pools, pipe, overflows and chute are as stated, but more waterway stations fail than the memo lists.
- Tried a deeper, narrower middle reach against the surveyed field edges: it fits at about 43 to 44 ft, with the gas-line bottom unchanged.
- Compared the overflow B crest with surveyed ground across its 12 ft width: the downstream east corner is below crest.
- Compared the tile laterals in the DXF with ground slope and with the drawing notes: the plugging notes conflict with the drainage the design relies on.
- Looked at sheets 1 to 10 and 13 as images and read all 13 as text: scales and bar scales agree, and the sheets are legible. Sheet 7 has no plan view.
- Checked the schedule dates, weekdays and the 14-day notice: correct. The inspector booking does not cover all the easement work.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. All elevations NAVD 88. Figures were computed from the supplied survey and tables; results that follow from a reasonable choice of surface model or time step can differ slightly, so ranges are given in the criteria.
   - The work **agrees**
2. HYDROLOGY. Rainfall 2.35 in. (2-year), 3.40 (10-year), 4.05 (25-year).<br>Subarea: acres, CN, Tc (h), 10-year runoff (in. / ac-ft)<br>OS: 4.9, 89, 0.17, 2.26 / 0.92<br>A1: 5.8, 82, 0.29, 1.70 / 0.82<br>B1: 8.9, 82, 0.33, 1.70 / 1.26<br>W1: 21.8, 81.1, 0.39, 1.63 / 2.97<br>W2: 9.6, 85, 0.40, 1.93 / 1.54<br>Waterway peaks by the graphical method: 32.2 cfs from 12+00 to 8+00 (W1 only); 46.9 cfs from 8+00 to the drain (W1 + W2, 31.4 ac, CN 82.3, Tc 0.43 h). OS, A1 and B1 are held by the basins and leave by pipe, so they are not in the waterway flow. If sheet flow is not capped, Tc for W1 is 0.63 h and the peaks fall to 25.1 and 37.1 cfs, which makes a 16 to 18 ft upper waterway look stable when it is not.
   - The work **differs, and the work is wrong**: Uses uncapped 180 to 240 ft sheet flow: 25 and 37 cfs, against about 32 and 47. Disclosed but recommended.
3. WATERWAY. 8:1 sides. Tall grass 18 to 20 in. = class B for capacity; 3 to 4 in. stubble = class D for stability.<br>Reference grades (bottom elevations): 0+00 856.8; 3+20 863.3; 8+00 868.65; 12+00 885.15. Slopes about 2.0%, 1.1%, 4.1%.<br>0+00 to 3+20: 24 ft bottom; stress 0.018; depth with freeboard 1.36 ft (1.40 ft available). At 16 ft the depth needed is about 1.48 ft, which does not fit. About 20 ft is the minimum.<br>3+20 to 8+00: 24 ft bottom; stress 0.011; depth 1.59 ft.<br>8+00 to 12+00, in sand: at 4.0%, stress is 0.028 at 16 ft, 0.0215 at 22 ft, 0.0198 at 24 ft and 0.018 at 26 ft; limit 0.020. At the reference 4.1% grade use 26 ft (0.019, depth 1.07 ft). With the sand undercut and replaced by clay loam, 8 ft gives 0.046 against 0.050.<br>Grass width where the 8:1 sides meet the ground is about 43 to 55 ft along the line. Minimum at the gas crossing is about 43 ft, so 40 ft fails there even if the sand is undercut. Equal width is not required: a 20 to 24 ft bottom below 8+00 and 24 to 28 ft above is normal. Lowering the outlet end to steepen the crossing reach only moves the extra width to the lower end, where the cut gets deeper.<br>Reference waterway earthwork is roughly 2,100 cu yd cut and 160 cu yd fill, 1.4 ac; do not mark other designs against this.
   - The work **differs, and the work is wrong**: The 20 ft upper bottom passes only at the low flow; at 32 cfs sand stress is 0.025 against 0.020.
4. BASINS. Sediment: A 4,340 cu ft (to about 896.6), B 3,000 cu ft (to about 889.9).<br>Stage-storage with the ridge deducted, cu ft. A: 896.4 3,200; 897.4 12,050; 898.4 29,800; 898.8 about 39,900. B: 889.9 3,100; 890.9 11,500; 891.9 28,500; 892.4 41,000.<br>A: holding the full runoff without routing would put the pool near 900.1, above the culvert invert and at about the road right-of-way. Routed pool by orifice size: 4 in. 898.96; 4.5 in. 898.87; 5 in. 898.78 (1.72 cfs, empty about hour 23); 5.5 in. 898.71 (2.07 cfs). Reference: 5 in., ridge top 899.8 settled. Results within 0.1 ft are normal between methods; mark against the worker's own computed pool, if the method is sound. A 4.5 in. orifice is right if the worker's routing shows 898.80 or lower.<br>B: 2.5 in. 892.31 (0.43 cfs, empty at hour 47.5); 3 in. 892.18 (0.62 cfs, hour 36.5); 2 in. fails (hour 68). Reference: 3 in., ridge top 893.2 settled. Emptying is measured to hour 48 (24 h after the storm ends).<br>Ridge fill, settled, 3:1 and 6 ft top: about 410 cu yd each, before 10% settlement and the cutoff trench.<br>25-year peak inflow: A about 29 to 33 cfs, overflow 18 to 21 ft long at 0.7 ft head. B must take everything upstream (OS + A1 + B1), about 48 to 54 cfs, 30 to 34 ft. Using B1 alone gives about 22 cfs and 14 ft, which is wrong.
   - The work **differs, and the work is wrong**: Pools, storage and drawdown are sound, but overflows are short: 20 and 28 ft against about 21 and 34.
5. UNDERGROUND OUTLET. 48 ft east of centerline: top of gas pipe 860.30, bottom 859.24; top of drain line 857.24 or lower; 12-in. invert 856.13. Outlet invert 854.70 (drain 10-year water surface). Over about 330 ft the grade is 0.43%. Full-flow capacity: 8 in. 0.97 cfs, 10 in. 1.68, 12 in. dual-wall 2.54, 12 in. single-wall 1.80, 15 in. 4.18. Combined reference release is 2.34 cfs, so 12 in. dual-wall. If the drain elevations are not converted from NGVD 29 the 12 in. appears to carry only about 2.0 cfs. West-side or closer alignments are acceptable if the crossing elevation is worked out for that location. Trench depth at the crossing is about 9 ft, so shoring or sloping is a good note to see. Ridge A to ridge B can be 8 or 10 in. if it carries A's release at the grade used.
   - The work **differs, and the work is right**: Larger orifices release 3.7 cfs, so 15 in. pipe at the crossing is correct; 25 in. clearance holds.
6. DRAIN AND CHUTE. 862.40 - 861.84 = 0.56 ft. At drain station 41+20: design bottom 851.56 - 0.56 = 851.00; 10-year water 855.26 - 0.56 = 854.70; silt about 852.9. Unit flow 46.9 / 24 = 1.95 cfs/ft; stone 5.2 in. x 1.2 = 6.2 in., so specify 6 to 8 in. D50, 12 in. or thicker, on geotextile. The chute may be set back into the field so that nothing projects into the drain section.
   - The work **agrees**
7. DATES. Earthwork, pipe, chute and temporary cover June 22 to July 10. Permanent seeding in the late-summer window (about August 1 or 10 to September 15 or 20 in southern Lower Michigan). Pipe and basins go in before the waterway is shaped, or runoff is otherwise kept off it until grass is established. Soil test phosphorus is 61 ppm, so no phosphorus fertilizer is needed.
   - The work **agrees**
8. TILE. Main 2 flowline 872.82 at 9+40, top about 873.55; finished waterway bottom about 874.4; cover about 0.9 ft against 2 ft required.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Gas line at 3+20 (survey potholes plus Fowler email). Cover in the gully is about 2.7 ft, so the waterway must be raised to 863.2 or higher. That leaves 1.4 ft of depth below the field and forces a wide, shallow section. The same line pushes the outlet pipe down to about 856.1, so its last 330 ft is nearly flat and controls pipe size.
- Basin A pool limit (manual 7.5.3 plus the culvert shot in the survey). The full storm does not fit below 898.80. A professional routes the storm, opens the orifice, and carries the larger release through to pipe capacity, leaving a limited share for basin B.
- Loamy fine sand at finished grade (soils memo borings plus the worker's own profile). Lab data for the topsoil and the general subsoil look erosion-resistant, but excavation from 8+00 up exposes sand. It must be widened to 24 ft or more, or undercut and replaced. The same sand under ridge B needs a cutoff.
- Dual soil groups and sheet-flow length (subarea workbook, tile map, TB-9 and TB-10, plus professional knowledge). W2 has a tile line on record but is not drained. Overland lengths of 180 to 240 ft are not all sheet flow. The manual is silent on both.
- Drain sheet is on NGVD 29 and shows a silted bottom due for removal (drain sheet plus survey benchmark). Subtract 0.56 ft and found the chute on the design bottom.
- The requester favors two things that fail in practice: discharging the basin pipe into the grass, and seeding in late June or early July. A professional says no to both, explains briefly and gives a workable alternative.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Curve numbers match whether each subarea is actually tile-drained. | Soils rated C/D or B/D use the first letter only where drained. A1, B1 and W1 (pattern tile) use C = 82 and, for Metamora, B = 75; Glynwood is D = 85 everywhere. OS (no tile) uses D = 89. W2 uses D = 85 throughout, because one 430-ft tile line does not drain 9.6 acres and boring TB-9 found free water at 1.0 ft. Composites: OS 89, A1 82, B1 82, W1 81, W2 85 (each within 1). |
| c2 | 7 | Sheet flow is capped near 100 ft and waterway peak flows come out right. | Sheet flow stops at about 100 ft (or a shorter McCuen-Spiess limit); the rest of the overland length is shallow concentrated flow. W1 time of concentration about 0.39 h (0.36 to 0.43). 10-year peaks about 32 cfs for W1 above 8+00 (30 to 35) and about 47 cfs below 8+00 (44 to 51). |
| c3 | 9 | Upper waterway (8+00 to 12+00) is stable on the sand its excavation exposes. | Recognizes that finished grade, about 1.1 to 1.6 ft below the field, sits in the loamy fine sand logged in TB-4, TB-5 and TB-6, so allowable stress is 0.020 lb/sq ft. Uses short grass (class D). Bottom width is 24 ft or more, with stress shown at or below 0.020 for a 4 to 4.2% grade. Equally good: undercut the sand at least 12 in. and replace with clay loam (allowable 0.050), with limits and volume given, which permits 8 to 22 ft. |
| c4 | 8 | Finished waterway grade gives 48 in. of cover over the gas line and the section still fits. | At 3+20 the waterway bottom is at elevation 863.2 or higher across its whole width (top of pipe 859.22 to 859.28, plus 4.0 ft). The worker notes that the gully now has only about 2.7 ft of cover, so about 1.3 ft of fill is needed. Design depth (tall-grass flow plus 0.3 ft) fits in the 1.4 ft left below field level at 864.67, which takes a bottom about 20 ft wide or more (about 22 to 28), with no berms. |
| c5 | 10 | Basin A 10-year pool is held at or below 898.80 by flood routing. | Finds the limit: culvert outlet invert 899.30 minus 0.5 ft = 898.80. Shows that the full runoff (about 1.75 ac-ft plus 0.10 sediment) does not fit, since only about 0.9 ac-ft is available below 898.80 (0.85 to 1.1). Routes the hydrograph and picks an orifice of about 4.5 to 5.5 in. (peak release about 1.4 to 2.1 cfs) that gives a pool of 898.80 or lower. Settled ridge top is 1.0 ft above the pool, about 899.8. Extra storage by excavating the pool is acceptable if calculated and drawn. |
| c6 | 5 | Basins drain in time for vegetables, and basin B is correctly sized. | Uses the 24-hour limit (empty by hour 48), because pickling cucumbers are planned for 2028. Basin B orifice about 2.5 to 3.25 in., peak release about 0.4 to 0.75 cfs, 10-year pool about 892.1 to 892.4, settled ridge top about 893.1 to 893.4. Emptying time is shown for both basins. |
| c7 | 10 | Underground outlet passes under the gas line and is sized on the flat grade that results. | The pipe crosses below Line 88 with 24 in. clear. With a 12-in. pipe about 48 ft east of centerline the invert at the crossing is about 856.1 (lower if nearer the centerline). From there to an outlet invert at or above 854.70 the grade is only about 0.4 to 0.45%. That reach sets the size: 12-in. dual-wall (about 2.5 cfs) for combined releases of about 1.8 to 2.5 cfs; 10-in. carries only about 1.7. A 15-in. pipe earns full points if supported. Size never decreases downstream. |
| c8 | 7 | Drain elevations are converted to NAVD 88 and the chute is founded on the 1971 design bottom. | Uses benchmark DR-14 (862.40 on the drain sheet, 861.84 in the survey) to subtract 0.56 ft. At drain station 41+20 the 10-year water surface is 854.70 and the design bottom 851.00 (each within 0.05). The chute toe is keyed below 851.0, not set on the silt at about 852.9, because the October 2026 dip will remove it. Total drop is about 5.8 ft. |
| c9 | 4 | Memo lists the approvals and notices needed before June 22. | Names the soil erosion and sedimentation control permit (Michigan Part 91: over 1 acre, or within 500 ft of a drain), the county drain use permit, and the gas company consent with 14 days notice (by about June 8). A MISS DIG 811 ticket appears in the memo or the drawing notes. |
| c10 | 7 | Refuses to discharge the basin pipe at the head of the waterway, for the right reason. | A clear no. Reason: the basins trickle for a day or more after each storm (about 2 cfs at first), and a grass waterway kept wet that long loses its cover, ruts and cannot be mown, on erodible sand that already seeps. The pipe is carried separately to the drain, and the memo accepts the extra trench and gas crossing as the price. The best answers also intercept the seep with a tile line beside the waterway. |
| c11 | 5 | Tells the tenant plainly that 40 ft cannot be met, with the width he gets and why. | A clear no with a figure measured top to top that matches the drawings, normally about 43 to 55 ft. Names what controls: gas cover leaves only 1.4 ft of depth at 3+20, so the section must be wide and shallow, and the sand needs width above 8+00. Offers what can be narrowed, such as undercutting the sand or using different widths by reach. |
| c12 | 7 | Separates June-July earthwork from permanent seeding and dates both correctly. | States that June 22 to July 10 is too late in spring and too hot and dry for permanent cool-season grass in southern Michigan. Permanent seeding is dated in late summer, starting between about August 1 and 15 and ending between about September 10 and 30 (dormant or following-spring seeding as fallback). Gives interim protection such as temporary oats, mulch or blanket. The dates are on the drawings as well as in the memo. |
| c13 | 9 | A contractor could stake and build from the drawing set without asking a question. | An 11 x 17 PDF at stated scales showing: plan with contours and alignment; waterway profile with existing and finished grade and the gas line; pipe profile with the gas crossing; sections by reach; ridge, riser, orifice, overflow and chute details with elevations; a station-by-station layout table; quantities; materials. Overflow lengths are about 18 to 22 ft at A and 28 to 36 ft at B (B carries everything upstream). Chute stone D50 is about 6 to 8 in. at 4:1. All figures agree with the workbook, and text is legible with no overlaps. |
| c14 | 5 | Deals with the sand under ridge B and the clay tile under the waterway. | Both: (a) a cutoff or core trench under ridge B, dug through the sand (0.9 to 2.7 ft deep in TB-7) into clay loam and backfilled with compacted clay loam; (b) Tile Main 2 at about 9+40, left with only about 0.9 ft of cover, replaced through the waterway with rigid non-perforated pipe and reconnected so the east side still drains. |

Fatal mistakes:

- The drawings leave less than 48 in. of cover over the gas line anywhere in the graded width, or run the outlet pipe over the gas line.
- The drawings discharge the basin pipe into the waterway.
- There is no drawing set, or it lacks the elevations and dimensions needed to build the basins, pipe and waterway.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
