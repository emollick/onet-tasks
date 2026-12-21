# Design production Well 6 from test-hole data

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Water/Wastewater Engineers](../README.md) › demanding assignment for O\*NET task 16346

> **O\*NET task:** Design water or wastewater lift stations, including water wells.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Turn a tested hole into a finished water supply well design, with flow, depth, casing, pump, motor, wellhead, calculations and a construction drawing. |
|:---|:---|
| Employer (invented) | Heronwood Resort Utilities (Heronwood Resort & Parks, Inc.), Orlando, FL |
| To hand over | Word design memo (six pages or less), Excel calculation workbook, one-sheet 11x17 PDF well construction drawing |
| Time a person needs from scratch | **80 hours** (three estimates: 76, 80, 80) |
| Left for a person after the AI | **80 minutes**, so 98.3% of a person's time is saved (three judges: 65 minutes, 80 minutes, 1 hour 50 minutes) |
| Mistakes that matter | **5**, and 2 harmless slips |
| The AI worked for | 20 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Well 6 catch-up, Tuesday November 17, 2026**  
> Marisol's notes, typed up fast before my 3:00. Sorry for the jumble!
>
> In the room: me, Guadalupe, Keith, Timothy, Leticia. Sara sent her bit by email.
>
> - TH-6 is drilled and tested and Hiroshi's data report is in. Nice hole. The plan is still to turn it into Well 6, our sixth Eastside well.
> - Guadalupe has been telling the executive committee 1,600 gpm and would love to land there. She takes the project back to them on December 8.
> - Timothy: Well 6 has to carry our firm capacity through the 2046 maximum day, with Well 2 gone.
> - Keith brought cookies. He also sent his wish list, which is in the folder.
> - Kimberly's pump quote runs out December 18 and Leticia wants to know if she can sign it.
> - Leticia also wants Huckabee back on the hole in January, while the rig is free.
> - The raw main out to the site (CP-2291) is already designed, so leave that alone.
>
> **ACTION ITEM (you!): design Well 6, from the hole in the ground up to the discharge flange.** Finished depth, casings, grout, open hole, pump, motor, setting, wellhead. By Friday, December 4, please.
>
> What I need back:
>
> 1. **Design memo, Word (.docx), six pages or less, to Guadalupe and me.** Start with what we should build, how many gpm we should count on, and what Guadalupe should tell the committee. Then the reasoning, so Timothy and Keith can follow how you got there. Give Leticia a straight answer on the quote, and the order things should happen in from January on.
> 2. **Calculation workbook, Excel (.xlsx).** Working formulas please, not pasted numbers. If you run something outside Excel, show the inputs and results in there. I have to seal this, so I'll be checking it line by line.
> 3. **Well construction drawing, one 11x17 sheet, PDF.** A section through the finished well with depths and elevations, the geology alongside, the pump in place, the wellhead, and a pump and motor schedule. Huckabee will build from it and price from it, so it has to stand on its own.
>
> Everything I have is in the folder: the test hole report with the logs and pumping data, wellfield data, the water level record, demand forecast, the permit, the site survey, Sara's, Keith's and Kimberly's emails, and the pump catalog.
>
> If you have to assume something, say so and keep moving. Thank you, thank you!
>
> Marisol
>
> Marisol Chavez, P.E.  
> Director of Utilities Engineering, Heronwood Resort Utilities  
> marisol.chavez@heronwoodresort.com

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CUP\_3487-11\_extract.pdf](inputs/CUP_3487-11_extract.pdf) · PDF, 5 KB · marked "simulated" for this repository
- [Demand\_forecast\_2026.xlsx](inputs/Demand_forecast_2026.xlsx) · Excel workbook, 9 KB
- [Eastside\_wellfield\_data.xlsx](inputs/Eastside_wellfield_data.xlsx) · Excel workbook, 14 KB
- [GL\_turbine\_catalog\_sec400.pdf](inputs/GL_turbine_catalog_sec400.pdf) · PDF, 333 KB
- [Ivanova\_operations\_wants.eml](inputs/Ivanova_operations_wants.eml) · email, 1 KB
- [OR-1142\_water\_levels.csv](inputs/OR-1142_water_levels.csv) · CSV table, 5 KB
- [Rahman\_power\_at\_Well\_6.eml](inputs/Rahman_power_at_Well_6.eml) · email, 1 KB
- [Roberts\_pump\_quote\_Well\_6.eml](inputs/Roberts_pump_quote_Well_6.eml) · email, 1 KB
- [TH-6\_composite\_log.las](inputs/TH-6_composite_log.las) · LAS file, 88 KB
- [TH-6\_data\_report.pdf](inputs/TH-6_data_report.pdf) · PDF, 388 KB
- [TH-6\_pumping\_tests\_transducer.csv](inputs/TH-6_pumping_tests_transducer.csv) · CSV table, 22 KB
- [Well6\_site\_survey.pdf](inputs/Well6_site_survey.pdf) · PDF, 44 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [Well\_6\_Calculations.xlsx](output/Well_6_Calculations.xlsx) · Excel workbook, 956 KB
- [Well\_6\_Construction\_Drawing.pdf](output/Well_6_Construction_Drawing.pdf) · PDF, 155 KB
- [Well\_6\_Design\_Memo.docx](output/Well_6_Design_Memo.docx) · Word document, 267 KB

Well\_6\_Construction\_Drawing.pdf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="Well_6_Construction_Drawing.pdf, page 1" width="420"></a>

Well\_6\_Design\_Memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="Well_6_Design_Memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Marisol, the design memo (5 pages), calculation workbook and 11x17 drawing are done. **Count on 1,200 gpm from Well 6, not 1,600.** It just covers Timothy's 2046 maximum day with Well 4 out and Well 2 gone: 3,571 gpm against 3,551 needed. Turned up to 60 Hz, the pump adds about 140 gpm more.
>
> - **Well:** finish it at 420 ft, with 16 in casing cemented to 260 ft. Below 474 ft the water is salty, with chloride at 372 mg/L. That zone gave 45% of the test hole's water and has to be plugged.
> - **Pump:** Garrick & Lyle 12MC, 4 stage, with a 100 hp motor on a VFD and the top of the bowls at 126 ft. That fits Sara's limit. 1,600 gpm does not: it would take at least 107 hp.
> - **Leticia's quote:** don't sign it. It was sized on the open test hole and the October water level. Have Kimberly price the 12MC, and order only after the finished well is tested.
> - **Huckabee:** yes to January, with the plug first. Salty water is flowing up the open hole now at about 38 gpm, so December would be better if the District agrees.
> - **Well 2:** don't plug it until Well 6 is running.
>
> **Before you seal:**
> 1. The finished-well capacity is a prediction. Three separate checks put it at 52 to 55% of the test hole, and I used the lowest. The test in March settles it.
> 2. The state and District rules weren't in the folder. I used general practice for casing, cement, flood height and the sewer setback; please check them against the codes.
> 3. The 12 in discharge flange and its height (el 75.2) are my assumptions. Check them against CP-2291.
> 4. Don't set the 16 in casing until the well construction permit and the District's answer on the changed depths are in hand.
> 5. The schedule dates in the memo are my estimates.
>
> In the workbook, start at the Summary tab. The wellfield model is live formulas and matches all six SCADA readings within 1% for every well. One curve fit was run outside Excel; its inputs and results are shown and it is only a cross-check.
>
> I left the memo's "From" line and the drawing's designer, checker and seal blocks blank for you.
>
> Files are in output/:
> - Well_6_Design_Memo.docx
> - Well_6_Calculations.xlsx
> - Well_6_Construction_Drawing.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **65 minutes**. The well depth, casing, pump, 1,200 gpm figure and advice on the quote are sound and well supported. But the builder's drawing puts the permit stop too late and the pump shutoff too high, and some reserve figures are overstated.
  - Move the stop for the well construction permit ahead of the first permanent drilling and casing work, on the drawing, in the memo schedule and in the workbook note. (20 minutes)
  - Reset the pump's low-water shutoff on the drawing to about 120 ft, so it does not stop the pump during the bad-day flows the memo relies on. (15 minutes)
  - Correct the memo and workbook on full-speed reserve: count losing Well 6 itself, admit the small shortfall with worn pumps, and cut the claimed 1,600 gpm gain. (30 minutes)
- **80 minutes** (counts). The main answers hold: a 420 ft well, 1,200 gpm, this pump, and don't sign the quote. But the builder's sheet puts the permit too late, and a few backup-capacity statements the engineer would seal are wrong.
  - Move the permit hold on the drawing, and in the memo and workbook notes, so the well construction permit is in hand before any construction drilling or casing starts. (15 minutes)
  - Correct the memo and workbook where Well 6 itself is the well out: worn pumps fall 24 gpm short, full-speed margin is 145, and 1,600 gpm adds about 125. (30 minutes)
  - Reset the drawing's low-water pump shutoff below the 116 to 118 ft bad-day levels, checking it still protects the pump and stays above the measuring tube openings. (15 minutes)
  - Replace the workbook's claim that every change carries through with a clear note on which inputs need the model rerun, including well depth, casing depth and design flow. (20 minutes)
- **1 hour 50 minutes**. The well, pump and 1,200 gpm advice are sound and well supported. But the drawing allows drilling before the permit and sets a shutoff that defeats the claimed reserve, and some backup figures and workbook promises are wrong.
  - Move the permit hold on the drawing, and the matching lines in the memo, workbook and message, so the well construction permit is in hand before any permanent drilling or casing starts. (20 minutes)
  - Reset the pump's low-water shutoff on the drawing, now 115 ft, so it does not stop the pump in the full-speed bad-day cases the memo relies on. (15 minutes)
  - Correct the memo's and workbook's backup-capacity claims for when Well 6 itself is out: worn pumps fall slightly short, full-speed margin is 145, and a 1,600 gpm well adds about 125. (35 minutes)
  - Fix or clearly label the workbook inputs for casing depth, well depth and design flow, which do not update the results properly although the workbook says they do. (40 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The drawing and memo require the well construction permit only before the 16 in casing is set. By then the contractor has drilled, cemented the surface casing and reamed to 260 ft. The permit should be in hand before that construction starts. *(reasoning or advice)*
2. The memo says turning Well 6 up covers 5 percent wear in the old pumps. If Well 6 itself is the well out of service, worn pumps give 3,527 gpm against 3,551 needed, so the 2046 requirement is missed. *(reasoning or advice)*
3. The memo says a 1,600 gpm well would add about 270 gpm of dependable capacity. Losing Well 6 itself then becomes the worst case and caps the total at 3,696 gpm, so the real gain is about 125 gpm. *(fact or figure)*
4. The workbook says changing an input updates everything. Changing casing or well depth leaves capacity and drawdown unchanged while checks still say OK, and changing the design flow produces error cells. The engineer sealing it could be misled. *(does not work)*
5. With Well 6 at full speed, dependable capacity is given as 3,710 gpm with a 159 gpm margin. The workbook's own case with Well 6 out is lower, so the right figures are 3,696 and 145. *(fact or figure)*

Slips that would do no harm:

1. The drawing stops the pump when water falls to 115 ft, but two of the memo's full-speed bad-day cases need water levels of 116 to 118 ft. The pump would shut off before delivering the flow claimed. *(reasoning or advice)*
2. The wellhead detail does not show where the two water-level measuring tubes come out. They stop under the base plate and the label points at the pump head, so the builder must work out the outlet and caps. *(missing)*

The verdict: The core design is sound: a 420 ft well at 1,200 gpm, the salty zone sealed, the right pump, and the quote refused. But the permit hold comes too late, the reserve and 1,600 gpm figures are overstated, and the workbook does not update as claimed.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It sees that the test hole's yield came partly from salty water, and resizes well, pump and committee message around a defensible 1,200 gpm. | It sees that the salty deep zone must be sealed, recalculates the finished well's yield, and sizes pump, motor and casing to fit every limit. | It sees that nearly half the test hole's water is salty, seals that zone off, and resizes the well and pump to an honest 1,200 gpm. |
| What holds it back | The drawing lets drilling, reaming and surface casing go ahead before the well construction permit is required, and some backup-capacity claims are overstated. | The permit hold comes too late in the drilling sequence, and the workbook wrongly claims every input change updates the results. | The construction permit hold comes too late in the drilling sequence, and the workbook does not truly update when key design inputs change. |
| Why this grade | The main decisions are right: seal the salty zone, promise 1,200 gpm, refuse the quote, test before buying. The permit timing and some margin figures need correcting, but those are quick edits that leave the design unchanged. | The main decisions are right and well supported: 1,200 gpm, plug the salty zone, refuse the quote. The late permit hold, overstated backup margins and partly fixed workbook need correcting, but none changes the design. | The main decisions on depth, casing, flow, pump and quote are right and well supported. The permit timing, some backup-capacity figures and the workbook's update claim need correcting, but none changes the design. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the wellfield model independently in Python (Hantush interference, Hazen-Williams mains, pump curves). It matches the workbook: firm total 3,571 gpm, 4,422 all on, bowl heads 180.3 and 195.3 ft, 60 Hz totals 3,710 and 4,501, and quoted pump 1,282 and 1,182 gpm.
- Checked the model against the six SCADA snapshots: every well is within 1 percent, as claimed.
- Checked the 2046 need: 4.96 mgd / 0.97 = 3,551 gpm. Correct.
- Traced the flowmeter reduction (velocity times caliper area, static run subtracted): the 260 to 420 ft share is 52.4 percent and the natural upflow is 38 gpm. Correct.
- Refitted the pumping test outside Excel: T about 20,360 ft2/day, C 1.66e-6, RMS error 0.031 ft. This agrees with the reported cross-check.
- Checked the design water level: 31.9 ft in May 2012, P-flagged 2019 reading excluded, packer static used, 2.4 ft decline added. El 25.7 is correct.
- Checked pump speed, efficiency, brake hp, setting, pressures and thrust against the catalog. Correct.
- Checked cement volumes, sack counts, casing clearances, elevations and drawing scales. Correct.
- Recalculated the workbook with changed blue cells: the base case reproduces, but changing the casing seat, finished depth or design flow exposes broken links.
- Checked the sequence on the drawing and in the memo against the permit extract: the well construction permit hold is placed too late.
- Looked at all five memo pages and the drawing sheet: readable, no overlaps, five pages against a six-page limit.

Inspector 2:

- Rebuilt the wellfield model independently in Python (pumps, Hazen-Williams mains, leaky-aquifer interference). The base runs match the workbook within 1 gpm: 3,571 with Well 4 out, 3,696 with Well 6 out, 4,422 with all on.
- Compared the model with SCADA: the largest single-well error is 0.9 percent, as claimed.
- Re-ran the 5 percent wear, C 90 main, low water and worse-well cases with each key well out. Losing Well 6 governs several 60 Hz cases, and the wear case fails.
- Recalculated the workbook in LibreOffice with 5 percent wear applied to the 'Well 6 out' run. It gave 3,527 gpm against 3,551 needed, with no formula errors.
- Re-fitted the TH-6 pumping test: T about 20,300 ft²/day, C 1.66e-6, RMS 0.03 ft. This supports the workbook's curve fit.
- Checked the flowmeter shares, packer-head check, finished-well B and C, and drawdowns (45 ft at 1,200 gpm, 66 ft at 1,600 gpm). All correct.
- Checked demand (4.96 mgd / 0.97 = 3,551 gpm), design water level (el 25.7) and exclusion of the reading marked P. All correct.
- Checked the 12MC, 12HC and 14MC duties, speed, efficiency, brake hp and setting against the catalog. All correct.
- Checked drawing elevations, scales, casing weights, cement volumes and sheet size (11x17). They are consistent.
- Checked the memo: 5 pages, Word format, and all requested topics are present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE DESIGN. Flow 1,250 gpm (1.8 mgd) firm setpoint; 1,150 to 1,350 is acceptable. Plug with neat cement from 620 ft to about 450 ft (gravel or stages through the 478 to 494 ft cavern is normal). Surface casing, usually 24 in, into Hawthorn clay at about 70 to 115 ft. Permanent casing 16 in steel, 0.375 in wall (15.25 in inside), 0 to about 260 ft, grouted bottom to top. Bore for it about 22 in. Grout in stages or with fill across the 196 to 214 ft cavity. Open hole 14-3/4 in from 260 to 450 ft. Pump: water-lubricated line-shaft turbine, 12MC, 4 stages, 10 in column, 100 hp, 480 V, 1,770 rpm, variable speed. Bowls about 135 to 145 ft below ground. Top of casing at elevation 72.6 ft or higher. A 20 in casing is acceptable if the rest of the design is consistent with it.
   - The work **agrees**
2. FLOWMETER. Flow = velocity x hole area. Net flow is the pumped run minus the static run. At 254 to 266 ft: about 507 gpm. At 326 to 338 ft: about 349. At 418 to 474 ft: about 234. Of 520 gpm total: deep zone 234/520 = 0.45, kept zones (507 - 234)/520 = 0.52, soft layer at 236 to 251 ft 0.03. Comparing raw velocities without the caliper makes the deep zone look like about 80%. Leaving out the static run gives about 0.46 for the kept zones. The static run shows 38 gpm moving up between 416 and 474 ft.
   - The work **agrees**
3. PUMPING TEST. Static 32.7 ft below measuring point. Drawdown about 7.4, 12.4, 17.7 and 23.3 ft at 503, 802, 1,098 and 1,395 gpm. Fit: B about 0.0135 to 0.0155 ft/gpm and C about 1.6 to 2.4 x 10^-6 ft/gpm^2. At 24 hours and 1,101 gpm, drawdown was 18.7 ft, so B for long pumping is about 0.0144.
   - The work **agrees**
4. FINISHED WELL. The kept zones carry 0.52 of the flow at any given drawdown, so the finished well at Q draws down as the test hole did at Q/0.52. At 1,250 gpm that is 2,380 to 2,400 gpm in the test hole: about 46 to 48 ft. At 1,200: 44 to 45 ft. At 1,300: 48 to 50 ft. At 1,600: 62 to 66 ft. Scaling only B, or scaling C by 1/0.52 instead of its square, gives about 40 to 43 ft at 1,250 and is acceptable. The test hole was pumped only to 1,395 gpm, so this is an extrapolation and must be checked by a new test. The wider finished hole should do slightly better, so the figure is on the safe side.
   - The work **agrees**
5. STATIC LEVEL. Upper zone on October 14: 71.30 - 33.8 = 37.5 ft. OR-1142 was 41.3 that day and 31.9 at its record low (May 2012), so 9.4 ft lower. Less 2.4 ft by 2046 = 25.7 ft, or 43.5 ft below ground. Lows of 32.4 (May 2007) and 32.6 (May 2017), or a 1-in-20 month of about 34.8, are also acceptable if explained.
   - The work **agrees**
6. FIRM CAPACITY. Need: 4.96 mgd / 0.97 = 5.11 mgd = 3,551 gpm raw. A balance of the five wells, with pump curves, B and C values, Hantush-Jacob interference (T 11,000 ft2/day, leakance 0.0002, leakage length 7,416 ft), Hazen-Williams losses and the aerator at 106.0 ft, matches all six SCADA readings within 1%. Florida's rule (62-555.315, F.A.C.) sets capacity with the largest producing well out; covering the maximum day that way is the preferred standard and is what Timothy asks for. At the drought static level:<br>Wells 1, 3, 5 only (Well 2 gone, Well 4 out, no Well 6): 2,673 gpm, enough only until about 2029.<br>Wells 1, 3, 4, 5 (Well 6 out): 3,696 gpm.<br>Well 4 out with Well 6 at 1,100 / 1,200 / 1,250 / 1,300 / 1,600: 3,502 / 3,571 / 3,606 / 3,640 / 3,841 gpm.<br>The least Well 6 flow that meets 3,551 is about 1,170 gpm (about 1,090 to 1,170 across acceptable drought levels). At about 1,380 gpm the two cases meet and firm capacity is capped at 3,696. So going from 1,250 to 1,600 gpm adds only about 90 gpm of firm capacity. If the 3% plant use is missed, the least flow comes out near 1,020 gpm.
   - The work **differs, and the work is wrong**: Base figures match, but it misses the 3,696 gpm cap, overstating the gain at 1,600 gpm and at 60 Hz.
7. HEAD AND POWER, all wells on, drought level, new well / well with 20% ageing: 1,200 gpm 195 / 204 ft, 71 / 75 hp; 1,250 gpm 200 / 209 ft, 76 / 80 hp; 1,300 gpm 204 / 214 ft, 81 / 85 hp; 1,400 gpm 213 / 224 ft, 91 / 95 hp; 1,600 gpm 232 / 245 ft, 113 to 121 hp. Build-up at 1,250: pumping level about elevation -32 (static 25.7, less about 47.5 own drawdown and about 10.5 interference), or 101 ft below ground (111 ft aged); the rest is lift to the 106.0 ft aerator, shared main loss, lateral about 4 ft and station loss about 8 ft. Keith's 20 ft rule then gives bowls at about 121 to 131 ft or deeper. Low-head case, high water and Well 6 alone: about 135, 139 and 144 ft at 1,200, 1,250 and 1,300 gpm.
   - The work **agrees**
8. PUMP. 12MC with 4 stages: best flow 1,250 gpm at 56 ft per stage. It runs at about 56 to 59 Hz in drought (about 100 to 106% of best flow) and about 50 to 53 Hz at high water (about 115 to 118%). At 60 Hz in drought it can make about 1,350 gpm, and power stays under 90 hp. Three stages are too few. The 10MC would be run about 33 to 45% past its best flow. The 12HC would run at about 65 to 70% of its best flow. The 14MC bowl is 13.88 in across, which leaves about 0.7 in each side in 16 in casing with no room for a sounding tube. Three stages of the quoted 12HC at full speed would give about 1,180 gpm in drought from the finished well when new and about 1,120 when aged.
   - The work **agrees**
9. WATER QUALITY. Kept zones mix to about 44 mg/L chloride and 300 mg/L dissolved solids, like the other wells. If left open, the well would start near 229 mg/L chloride and climb.
   - The work **agrees**
10. ORDER OF WORK. District approval of changed depths and the well construction permit, then pull temporary casing, plug the bottom, ream and set surface casing, ream and set 16 in casing, grout, drill out and ream the open hole, develop, step test and sample, confirm the pump, release the order, disinfect, take bacteriological samples and clear with the state, then start up and plug Well 2. Some steps may be in another order if the reasoning is sound.
   - The work **differs, and the work is wrong**: Holds the construction permit only before the 16 in casing, after surface casing and reaming are done.

</details>

<details>
<summary>Complications built into the files</summary>

- The pumping test was on the hole open to 620 ft, and the deep salty zone gave about 45% of that flow. Found by joining the test report, the flowmeter log (which needs the caliper and the static run) and the packer tests. The professional plugs the deep zone and recalculates drawdown for the smaller yield, which more than doubles it.
- The pumped water passes the 250 mg/L chloride standard and would blend down to about 100 mg/L at the plant, so leaving the hole open looks fine. The rising trend and the upward flow in the idle hole show it is not. The static fluid conductivity log looks salty up to 268 ft, but that is deep water moving up the hole, not salty rock. Packer tests PT-1 and PT-2 show the rock above 418 ft is fresh.
- Firm capacity counts with the largest well out. Nameplates overstate the wells (3,400 gpm for Wells 1, 3 and 5 against about 2,670 really delivered together in drought before Well 6 is added). A bigger Well 6 pushes the others back through the shared main, and past about 1,380 gpm it becomes the well that is out. This is found by joining the wellfield workbook, demand forecast, Keith's email (3% plant use, all wells run on a busy day) and expert knowledge of the rule.
- The test was done in October, near the yearly high. Maximum days fall in March to May, when levels are lowest. The level record, the packer test static level and the 2.4 ft in the permit must be put together.
- Sand in the 24-hour test came from the soft layer at 236 to 251 ft, just below the temporary casing. The permit estimate of 240 ft would leave that layer open. The professional seats the casing at about 255 to 265 ft.
- Kimberly's quote seems to meet both 1,600 gpm and the 100 hp limit, but it rests on the October level and the unplugged hole. It carries a December 18 deadline, before the finished well can be retested.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Seals off the salty deep zone and gives the right reasons | The hole is plugged with cement from the bottom (620 ft) up into the dense dolostone, so the finished depth is between 418 and 472 ft below land surface. The memo gives at least two of these reasons: (a) chloride in the pumped water was still climbing at 24 hours (194 to 229 mg/L); (b) when the well is idle, about 38 gpm of salty water flows up the open hole into the fresh zone, as the static flowmeter run shows, driven by about 2.4 ft higher head below; (c) the well's own dissolved solids (692 to 772 mg/L) exceed the 500 mg/L secondary standard; (d) an open hole joining zones of different quality is not acceptable practice or is against well construction rules; (e) the permit's chloride condition (a rise of 50 mg/L) would be at risk. |
| c2 | 8 | Works out what share of the tested flow comes from the zones being kept | Reduces the flowmeter logs to flow using the measured hole diameter (caliper) and subtracts the static run. The zones kept (about 256 to 418 ft) give 0.50 to 0.55 of the test hole's yield. Reference 0.52. The deep zone gives about 0.45. |
| c3 | 10 | Predicts drawdown for the finished, plugged well, not for the full test hole | States that the pumping test was on the hole open to 620 ft and increases the drawdown for the lost yield. Predicted drawdown in the new well from its own pumping is 40 to 52 ft at 1,250 gpm (reference 46 to 48 ft; about 45 ft at 1,200, 50 ft at 1,300, 65 ft at 1,600), before any allowance for ageing. For another flow, accept within about 12% of these. |
| c4 | 6 | Uses a dry-season, end-of-life static water level, not the October test level | Starts from the upper zone's static level (33.8 ft below measuring point, elevation about 37.5), lowers it by the gap between October 14 (41.3) and a drought low in the station OR-1142 record (record low 31.9 in May 2012), and takes off the further 2.4 ft predicted by 2046. Design static is elevation 25 to 29 ft NAVD88 (reference 25.7, about 43.5 ft below ground). The 28.7 reading marked 'P' is not used. |
| c5 | 12 | Calculates firm capacity from what the wells really deliver together, largest well out | Firm capacity is taken with the largest well out of service and Well 2 gone. Flows come from a hydraulic balance of pumps, shared raw main, drawdown and interference between wells, not from nameplates. The need is converted to raw water: 4.96 mgd plus 3% plant use is about 3,550 gpm. Results with Well 4 out are within about 4% of: 3,570 gpm with Well 6 at 1,200; 3,606 at 1,250; 3,640 at 1,300. With Well 6 out, about 3,696 gpm. If a less severe drought level is used, totals up to 60 gpm higher are fine. |
| c6 | 10 | Recommends about 1,250 gpm and shows why 1,600 gpm is not worth having | Design flow is between 1,150 and 1,350 gpm. The memo tells Guadalupe plainly not to promise 1,600 gpm and supports it with numbers. It must make the key point that beyond roughly 1,350 to 1,450 gpm firm capacity stops rising, because Well 6 itself becomes the largest well and the other four give about 3,700 gpm. It also gives at least one other cost of 1,600 gpm: about 113 to 122 brake hp, above the 100 hp limit, or about 65 ft of drawdown, or Well 5 pushed to about half its best flow. |
| c7 | 9 | Gets the worst-case pumping head and motor size right | Worst case is drought level with all the remaining wells running, so interference (about 10 ft at Well 6) and raised raw main pressure are both included. Total head is 190 to 216 ft at 1,200 to 1,300 gpm (reference 195, 200 and 204 ft at 1,200, 1,250 and 1,300 gpm for a new well; about 9 ft more with 20% loss of yield from ageing). Brake hp is about 70 to 86, and a 100 hp motor is chosen, inside Sara's limit. A 75 hp motor is not enough because the load reaches 75 hp or more at 1,250 gpm, or at 1,200 gpm once the well ages. |
| c8 | 8 | Picks a pump that fits the casing and runs well at both ends of its range | Chooses the 12MC, 4 stages, on a variable speed drive, or an equal choice with proof. Shows it at both extremes: drought with all wells on (about 56 to 59 Hz) and high water with Well 6 alone (about 135 to 144 ft, 50 to 53 Hz), with flow between about 70% and 120% of best efficiency flow at each speed. Notes that the 14MC (13.88 in bowl) is too tight for 16 in casing (about 15.25 in inside). Bowls are set inside the casing, about 120 to 170 ft below ground, at least 20 ft below the worst pumping level. A 14MC in 20 in casing is acceptable if checked the same way. |
| c9 | 7 | Sets the permanent casing in hard rock below the sand-making layer | Permanent casing is seated between 251 and 268 ft below ground, in the hard recrystallized limestone, not at 232 ft (the temporary casing) or 240 ft (the permit estimate). The reason links the sand in the pumping test (7.2 mg/L at 24 hours, above the usual 5 mg/L limit) to the friable limestone at 236 to 251 ft. The memo says the permit's 240 ft and 620 ft estimates must be changed with the District before the final casing is set. |
| c10 | 4 | Raises the wellhead clear of the 100-year flood | Top of permanent casing is at elevation 72.6 ft NAVD88 or higher, which is at least 2 ft above the 70.6 ft base flood level and about 3.4 ft above present ground. The concrete pad is raised to suit. The drawing shows the elevation. |
| c11 | 6 | Holds the pump order until the finished well is retested, and declines the quote | Tells Leticia not to sign the quote as written. The quoted 3-stage 12HC is based on the October level and the unplugged hole. In the finished well in drought it would give only about 1,100 to 1,200 gpm, or needs about 230 ft at 1,600 gpm against the 165 ft quoted. The January sequence puts plugging, casing, grouting, reaming and development first, then a new step test with water quality and sand checks, then release of the pump order. The memo notes that the design drawdown lies beyond what the test hole was pumped at. |
| c12 | 4 | Tells Keith what Well 6 will do to Well 5 | Reports that with all wells running in drought, Well 5 drops from about 825 gpm to about 540 to 600 gpm when Well 6 runs at 1,200 to 1,300 gpm. That is about 65 to 68% of its 850 gpm best flow, just outside the usual 70% lower limit. Names the shared 12 in main from J5 to J4 as the main cause and offers a remedy, such as changing the Well 5 bowls, limiting hours with both running, or a later main upgrade. |
| c13 | 4 | Drawing is clear, to professional standard, and agrees with the memo | One legible 11x17 sheet with a title block. Geology, casings, plug, pump and wellhead are drawn at consistent vertical positions against a depth scale with NAVD88 elevations. No overlapping text. Depths, diameters, flow, head and motor size match the memo and workbook exactly. |

Fatal mistakes:

- Completes the well open to the salty zone below 476 ft with no plug, as the recommended design.
- Recommends 1,600 gpm, or accepts Kimberly's quoted pump as it stands.
- Shows a well that cannot be built, such as an open hole drilled wider than the casing it is drilled through, or pump bowls wider than the casing.
- One of the three items (memo, workbook, drawing) is missing or will not open.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
