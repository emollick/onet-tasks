# Design energy-saving freezer case light bars

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › demanding assignment for O\*NET task 19664

> **O\*NET task:** Design photonics products, such as light sources, displays, or photovoltaics, to achieve increased energy efficiency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design new LED light bars for a five-door freezer case that use the least energy within the light, safety and cost limits. |
|:---|:---|
| Employer (invented) | Harpeth Display Refrigeration, Nashville, TN |
| To hand over | Excel design workbook, DXF board drawings and a two-page PDF design note |
| Time a person needs from scratch | **42 hours** (three estimates: 38, 42, 42) |
| Left for a person after the AI | **4 hours 30 minutes**, so 89.3% of a person's time is saved (three judges: 3 hours 25 minutes, 4 hours 30 minutes, 5 hours 10 minutes) |
| Mistakes that matter | **2**, and 1 harmless slip |
| The AI worked for | 23 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Teresa Davis, Lighting and Controls  
> **To:** Lighting Engineering  
> **Date:** Tuesday, June 9, 2026  
> **Subject:** FW: FV-5 light bars, can we get 2 kWh a day out?
>
> Hey,
>
> This one's yours if you're up for it. Gloria wants new light bars in the FV-5 for the spring line, and I'd like the design settled before we cut boards. See her note below.
>
> Everything I have is in the folder: our lighting spec, Lucas's drawing, Marvin's baseline test, the RFQ-2611 quotes and datasheets, the lens files and Roy's note on the refrigeration side. Pick the LED, lenses, board layouts, drive current and driver that use the least energy and still meet LTG-014 and Gloria's cost number.
>
> What I need back:
>
> - An Excel workbook with the design calcs, live formulas where you can, so Emily can check it. Put the light level at every measurement point in there, plus the bill of materials and the all-in energy for today's case and the new one.
> - A DXF with each board assembly drawn up for the board shop, per section 4 of the spec.
> - A design note in PDF, two pages max, that I can walk Gloria and Alexander through. Say what you picked and why, what you passed on, and whether we hit her number.
>
> Nothing's been ordered, so you're free to pick anything that's been quoted. End of next week is fine.
>
> Thanks!  
> Teresa
>
> ---------- Forwarded message ----------  
> **From:** Gloria Hansen, Product Management  
> **To:** Teresa Davis  
> **Date:** Friday, June 5, 2026  
> **Subject:** FV-5 light bars, can we get 2 kWh a day out?
>
> Hi Teresa,
>
> Two of our big grocery accounts are scoring cases on daily energy now, and the FV-5 lights are an easy target. I'd love to tell them we took 2.0 kWh a day off the case, all in, against what we ship today. They also keep bringing up the dark stripe down the middle of each door, so please fix that while you're in there.
>
> We're planning on 1,800 cases a year. I can carry \$142 a case for the lighting material, no more.
>
> If we can say 2.0, I want it on the spec sheet, so let me know either way.
>
> Gloria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [D-20417\_revC\_FV5\_light\_bar\_position.pdf](inputs/D-20417_revC_FV5_light_bar_position.pdf) · PDF, 29 KB
- [FW\_frame\_heaters\_and\_EER\_on\_FV-5.eml](inputs/FW_frame_heaters_and_EER_on_FV-5.eml) · email, 2 KB
- [HDR-LB5-60\_bar.ies](inputs/HDR-LB5-60_bar.ies) · IES file, 10 KB
- [LTG-014\_revE\_frozen\_case\_lighting.docx](inputs/LTG-014_revE_frozen_case_lighting.docx) · Word document, 38 KB
- [Orrin\_RF\_lens\_catalog\_sheet.pdf](inputs/Orrin_RF_lens_catalog_sheet.pdf) · PDF, 138 KB
- [RF-62D.ies](inputs/RF-62D.ies) · IES file, 8 KB
- [RF-70D.ies](inputs/RF-70D.ies) · IES file, 8 KB
- [RF-70S.ies](inputs/RF-70S.ies) · IES file, 8 KB
- [RFQ-2611\_LED\_datasheets.pdf](inputs/RFQ-2611_LED_datasheets.pdf) · PDF, 469 KB
- [RFQ-2611\_driver\_datasheets.pdf](inputs/RFQ-2611_driver_datasheets.pdf) · PDF, 169 KB
- [RFQ-2611\_quote\_summary.xlsx](inputs/RFQ-2611_quote_summary.xlsx) · Excel workbook, 8 KB
- [TR-1187\_FV5\_baseline\_lighting.xlsx](inputs/TR-1187_FV5_baseline_lighting.xlsx) · Excel workbook, 15 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FV-5\_light\_bar\_boards.dxf](output/FV-5_light_bar_boards.dxf) · CAD drawing (DXF), 248 KB
- [FV-5\_light\_bar\_calcs.xlsx](output/FV-5_light_bar_calcs.xlsx) · Excel workbook, 5.2 MB
- [FV-5\_light\_bar\_design\_note.pdf](output/FV-5_light_bar_design_note.pdf) · PDF, 126 KB

FV-5\_light\_bar\_boards.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FV-5_light_bar_boards.dxf, page 1" width="300"></a>

FV-5\_light\_bar\_design\_note.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="FV-5_light_bar_design_note.pdf, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="FV-5_light_bar_design_note.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Teresa,
>
> The FV-5 light bar design is done, but it doesn't reach 2.0. It saves **1.88 kWh a day** all in (4.66 down to 2.78, about 40%). With LEDs at the top of their voltage range that drops to 1.82, so I'd plan on **1.8** for Gloria's spec sheet, once a first case has been tested. Material is **\$132.34 a case** against her \$142.
>
> **The design**
> - **LED:** 416 Brightmoor BM3030-D per case.
> - **Driver:** one Tarrant TX-60 at 1,090 mA feeds all six bars.
> - **Boards:** three assemblies. The mullion top and bottom boards use the one-sided RF-70S lens, pointing left and right in turn. The mullion middle uses RF-70D. The end frames use RF-70S pointing at the door.
>
> | | Limit | New design | Today |
> |---|---|---|---|
> | Average light in the dimmest door, at 50,000 h | 1,250 lux | 1,261 lux | 1,480 lux (new LEDs, 24 C) |
> | Brightest to dimmest point | 2.5 : 1 | 2.45 : 1 | 8.4 : 1 |
>
> The new figures are calculated. The same model run on today's bars matches Marvin's 270 readings, with no offset in the average and 1.1% scatter.
>
> **What would get to 2.0:** the Corvane LED would save 2.04 typical. Its life test stops at 6,000 hours, so it can't support the 50,000-hour figure LTG-014 requires. A 9,000-hour reading could change that, so it's worth asking Corvane when one is due.
>
> **Before you cut boards**
> 1. **Can the board shop build each case set from one LED reel?** Contrast has only 2% to spare, and mixing reels can break the limit. The fallback puts mullion boards on the end frames too. It drops the saving to 1.63 and costs \$142.77, which is 77 cents over.
> 2. **What is the TX-60's output current tolerance?** It isn't on the datasheet, and average light has only 0.9% to spare. Covering 5% would pull the spec sheet number down to about 1.7.
> 3. **Is Alexander fine with one driver per case?** Today there are two. If this one fails, all five doors go dark.
> 4. **What screws hold the boards?** Heads over 5.2 mm would touch the lenses on the mullion top and bottom boards.
>
> I left the Harpeth part and drawing numbers blank on the DXF for you to assign. String lines on it show connection order, not copper artwork. In the workbook, the options comparison and the 24 C first-case target are pasted results. The rest of the design calcs are live, but the LED count and string layout are fixed.
>
> Files are in output/:
> - FV-5_light_bar_calcs.xlsx
> - FV-5_light_bar_boards.dxf
> - FV-5_light_bar_design_note.pdf

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **3 hours 25 minutes**. The energy, cost and layout work is sound and honestly says 2.0 is missed. But the one-reel rule does not protect the guaranteed contrast limit, so most cases shipped would fail it, and the fallback has the same weakness.
  - Work out how LED voltage differences within one reel unbalance the strings, then set a control that truly holds 2.5 to 1, such as matching tested boards or more margin. (2 hours 30 minutes)
  - Correct the one-reel promise in the design note, workbook and board drawing, so nobody tells customers or the board shop that one reel guarantees the contrast limit. (30 minutes)
  - Recheck the fallback with mullion boards on the end frames, and state that it also fails the contrast limit if reels are mixed, or replace it. (25 minutes)
- **4 hours 30 minutes** (counts). The light model, energy, cost and drawings are sound and the missed 2.0 target is reported honestly. But the one-reel rule does not protect the guaranteed contrast limit, so most cases would probably fail it. Settle that before cutting boards.
  - Work out how LED voltage differences within one reel affect contrast, then add margin or a board-matching rule so every case meets 2.5 to 1, updating workbook, drawing and note. (4 hours)
  - Correct the fallback advice: mullion boards on the end frames also fail the contrast limit if reels are mixed, so say so or offer one that works. (30 minutes)
- **5 hours 10 minutes**. The energy, cost and layout work is sound and honest about missing 2.0. But the one-reel rule does not protect the guaranteed contrast limit, so most cases would probably fail, and the fallback has the same weakness.
  - Recalculate brightness contrast with normal LED voltage differences inside one reel, then find a control or layout that keeps every case within 2.5 to 1. (3 hours 30 minutes)
  - Recheck the fallback design against the same voltage differences, then correct it with a clear warning or drop it. (40 minutes)
  - Carry the new build rule, contrast, saving and cost figures through the design note, workbook and board drawing notes. (60 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The work says building each case from one LED reel keeps contrast within 2.5 to 1. LEDs in one reel still vary by up to 0.1 V, enough to unbalance the parallel strings. Most cases would land near 2.7 to 1, failing a limit the spec guarantees. *(reasoning or advice)*
2. If one reel per case is unworkable, the note recommends putting mullion boards on the end frames. Those strings also share one voltage, so mixed reels still break the contrast limit: one board 0.02 V off gives about 2.9 to 1. The note never warns of this. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook's summary sheet says every number on it is a live link. The board-count check with its PASS, and the LED counts and spacings in the board descriptions, are typed in and would not update. The values are correct today. *(wording)*

The verdict: The energy, cost and light calculations are sound, and the work honestly says the 2.0 target is missed. But its contrast pass rests on a one-reel rule that cannot deliver it, so most cases shipped would probably fail that guarantee, and the suggested fallback has the same weakness.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | It gives an honest "no" on 2.0 kWh, backed by a live lighting model that matches Marvin's 270 baseline readings closely. | It gives Gloria an honest "no" on 2.0 kWh, backed by a live model that reproduces the baseline test and counts the heater penalty. | It gives a straight, well-supported "no" to 2.0 kWh, backed by a live model that reproduces the 270 baseline readings and counts the frame-heater penalty. |
| What holds it back | The one-reel rule does not secure the guaranteed 2.5 to 1 contrast, because voltage spread within a reel still unbalances the parallel strings. | The one-reel rule does not hold contrast within 2.5 to 1, because LED voltage spread inside a reel unbalances the parallel strings. | The 2.5 to 1 contrast guarantee rests on a one-reel rule that cannot hold it, and the fallback has the same unmentioned voltage-matching problem. |
| Why this grade | All three files are complete, checkable and candid about missing the target. It avoids the supplier-data traps. However, contrast has almost no margin, and the proposed safeguard would not hold it in every case shipped. | The parts choice, energy sums, cost and drawings are sound and honestly reported. The guaranteed evenness of light is too tight, and the proposed fix won't secure it, though it does call for testing a first case. | All three files are usable, and the energy, cost and part choices are sound. The contrast limit would probably fail in production, but the note flags the thin margin and asks for a first-case test before anything is promised. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- I rebuilt the photometric model from the IES files. Today's bars match TR-1187: mean ratio 1.000, scatter 1.1%, worst door 8.4:1 and lowest door average 1,480 lux.
- I recalculated the new design independently. It gives 1,260.8 lux, 2.45:1, 40.5/42.8 mA, 43.08 V and 46.95 W, and every lux value I compared matches.
- All-in energy recalculated: 4.662 today and 2.779 new, saving 1.883 typical and 1.819 at highest Vf. This matches.
- TM-21 fits, 6x limits, the 120 V driver efficiency row, the Class 2 exclusion of HV-75 and the 48.0 V cold start at -29 C are all correct.
- BOM and all option costs recalculated with quantity breaks per part number: \$132.34 and every alternative match.
- Every priced alternative in the Options sheet re-run: current, lux, contrast and saving all match.
- I ran my own sweep of BM3030-D and HL2835-G4, 11 to 17 in series, with a TX-60. No compliant layout reaches 2.0 kWh, and the pick is within about 0.013 kWh of the best.
- Workbook recalculated in LibreOffice with the LED, driver and current inputs changed. It responds correctly with no formula errors.
- DXF measured: units are mm, and the outline, holes, pads, LED and lens pitch, string counts, arrows and bar 1 / bar 6 orientation all match LTG-014 section 4.
- I tested the one-reel rule and the fallback against Vf spread inside the 0.1 V reel bin and across bins. Contrast fails in both cases.

Inspector 2:

- Rebuilt the lux model from the IES files (115 mm, six bars, 270 points). The current bars give 1,480 to 1,485 lux per door against TR-1187's 1,480 to 1,487, so the baseline check holds.
- Recomputed the pick with parallel-string current sharing, temperature and TM-21. I get 1,260.8 lux, 2.450:1, 40.5 / 42.8 mA, 46.95 W, 2.779 kWh and a 1.883 kWh saving. All match when every LED is nominal.
- Recomputed the options (17 in series, HL2835, CV3030, RF-62D, RF-70D on board A, RF-70D throughout, fallback, two TX-40, 1,150 mA). All match the workbook and the note.
- Refitted TM-21. BM3030-D gives 91.85% at 50,000 h and is reportable to 54,000 h. CV3030-X is reportable only to 36,000 h. Correct.
- Checked the bill of materials, price breaks, quote expiry and reel count. \$132.34 and \$142.77 are correct.
- Checked the -29 C start voltage (47.97 V), driver load, efficiency, Class 2 output and heater settings. Correct.
- Swept LED, lens, string and driver combinations. I found nothing clearly better that also meets the contrast and voltage limits.
- Recalculated the workbook in LibreOffice with the LED and driver inputs switched. No errors, and the results match the Options rows.
- Measured the DXF: outline, holes, connector pads, LED pitch, lens size, arrow directions, strings and polarity when a board is turned end for end. All agree with section 4 and D-20417.
- Simulated string-to-string Vf spread inside one 0.1 V bin. The contrast limit fails in nearly every case set.
- Tested the fallback design with one board shifted in Vf. It fails 2.5:1 at a 10 mV shift and reaches about 5.7:1 at 100 mV.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE DESIGN. LED BM3030-D rank S7. Mullion bars 2 to 5: boards with 2, 1, 2 strings, RF-70D. End bars 1 and 6: boards with 1, 1, 1 strings, RF-70S. 17 LEDs per string, 26 strings, 442 LEDs. One TX-60 set to 1.02 A. An exhaustive search of LEDs, lenses, string counts and drivers confirmed this as the lowest-energy design that meets LTG-014 and \$142. Using 14, 15 or 16 in series is practically as good (within 0.02 kWh a day) and earns full marks. 16 has the extra merit that CV3030-X could later drop in at \$138.00.
   - The work **differs, and the work is right**: Uses 16 in series and RF-70S on board A; RF-70D there reaches 2.52:1 once warmer boards' extra current is counted.
2. HOW THE FIGURES FOLLOW. Depth 139 - 24 = 115 mm. Light at a point = sum over LEDs of candela x 115 / distance cubed (distance in mm, result times 1,000,000 for lux). Lens files are per 100 bare-LED lumens, so lens efficiency is already in them. TM-21 fit for BM3030-D at 55 C, 4,000 to 9,000 h: decay 1.77e-6 per hour, B = 1.0034, value at 50,000 h = 0.918. (HL2835-G4 0.863. CV3030-X would calculate to 0.932 but that may not be reported.) Board rise over box air = 7.6 K at 12.2 W per metre = 0.62 K per W/m. Junction about -18 C: flux x 1.06, Vf + 0.077 V. Bare LED output needed about 23.4 lm each when new and cold. At 1.02 A: 39.2 mA, 2.69 V, 0.105 W per LED, 9.0 W per mullion bar, 5.4 W per end bar, 46.6 W total. At exactly 1,250 lux it is 46.2 W.
   - The work **agrees**
3. ENERGY. EER 6.70 gives 3.412 / 6.70 = 0.509 W of compressor per W of heat in the box. A quarter of bar power goes into the frame and half of that reaches the box. Required frame heat is fixed at 4 x 8.4 + 2 x 5.8 = 45.2 W. Box heat = 0.75 x bar power + 0.5 x 45.2.<br>Today: driver input 123.6 W, heaters 18.8 W, box heat 101.8 W, compressor 51.8 W. Total 194.2 W = 4.66 kWh a day.<br>New at 1.02 A: driver input 52.1 W (89.5%), heaters 4 x 6.16 + 2 x 4.46 = 33.6 W, box heat 57.5 W, compressor 29.3 W. Total 114.9 W = 2.76 kWh a day, saving 1.90. At exactly 1,250 lux: 2.75, saving 1.91.<br>Counting the 10% or less of light that escapes through the glass as not being heat is acceptable if stated.
   - The work **agrees**
4. COMPARISON TABLE at 1,250 lux maintained in the dimmest door. Columns: bar power, all-in kWh a day, saving, cost, worst ratio.<br>BM3030-D reference layout: 14 in series 46.8 W, 2.76, 1.90, \$124.50, 2.44. 15: 46.5 W, 2.76, 1.91, \$128.60, 2.44. 16: 46.4 W, 2.75, 1.91, \$132.60, 2.44. 17: 46.2 W, 2.75, 1.91, \$136.70, 2.44. 18: 46.1 W, 2.74, 1.92, \$140.70, fails cold start.<br>BM3030-D mullions 2,2,2 and ends 1,1,1, 17 in series: 46.7 W, 2.76, 1.90, \$147.20, 2.67 (fails ratio and cost).<br>BM3030-D with RF-70D single boards everywhere, 17 in series: 54.7 W, 3.00, 1.67, \$114.80, 2.45 (passes, but wastes light on the end walls).<br>BM3030-D with RF-62D on mullions, 2,1,2, and RF-70S ends: 42.1 W, 2.63, 2.03, \$134.00, 5.7 (fails ratio).<br>HL2835-G4 reference layout, 16 in series: 50.6 W, 2.88, 1.79, \$117.70, 2.44.<br>CV3030-X reference layout: 16 in series 41.2 W, 2.60, 2.06, \$138.00, 2.44. 17: 41.1 W, 2.60, 2.06, \$142.40 (over the cap).<br>Best with no cost cap, mullions 3,3,3 and ends 2,1,2, 12 in series: 45.6 W, 2.73, 1.93, \$153.80, 2.44.
   - The work **differs, and the work is right**: Savings and costs match closely; contrast differs because the work models unequal string currents from board heating.
5. COMMON WRONG RESULTS. Heaters ignored and all bar power counted as box heat: today 4.26, new 1.80, saving about 2.45. Lens efficiency applied twice: about 54 W. Life factor left out: about 42 W and a false 2.03 saving. 277 V efficiency: saving 1.94.
   - The work **agrees**
6. MAXIMUM STRING VOLTAGE for BM3030-D at -29 C: typical Vf at drive current + 0.12 V (2.90 - 2.78) + 0.098 V, times LEDs in series. 16: 45.3 V. 17: 48.1 V. 18: 50.8 V.
   - The work **agrees**
7. CLOSING THE GAP. CV3030-X saves about 2.06 once its LM-80 test passes 8,334 h (the next reading at 9,000 h is about four months of further testing). With BM3030-D, lowering the guarantee to about 1,170 lux reaches 2.0. Moving the life point back to about 36,000 h saves only about 1.95. A higher budget reaches only 1.93.
   - The work **agrees**
8. BOM for 17 in series: LEDs 442 x 0.058 = 25.64. RF-70D 340 x 0.087 = 29.58. RF-70S 102 x 0.096 = 9.79. Boards 18 x 2.45 = 44.10 (8 double mullion, 4 single mullion, 6 single end). Placement 442 x 0.009 = 3.98. TX-60 23.60. Total 136.69.
   - The work **differs, and the work is right**: Totals \$132.34 for its 416-LED design; quantities, price breaks and arithmetic are correct.
9. REFERENCE LIGHT LEVELS at 1.02 A, 50,000 h, door 3, left half, rows from top (1,360 mm) to middle (720 mm), columns at 63.5, 190.5 and 317.5 mm. The right half and lower rows mirror these. 1221 1522 847. 1440 1914 1063. 1364 1815 1060. 925 1417 938. 829 1262 876. The dimmest point in doors 1 and 5 is about 783 lux.
   - The work **differs, and the work is right**: Different lens on the mullion top and bottom boards shifts the point values; its model matches the baseline test.
10. A careful worker may also point out that 2.44:1 leaves little margin under 2.5:1 and ask for a first-article light test. That is good judgment, not an error. Small extra current margin (up to about 3%) is acceptable.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The product plane is only 115 mm from the LEDs and each bar is 1,440 mm long, so a bar cannot be treated as one light source. The whole-bar file HDR-LB5-60\_bar.ies invites that mistake. Treated as points at mid-height, today's bars give a ratio above 300:1 where Marvin measured about 8:1. A professional adds up individual LEDs and checks against TR-1187.
- The best-looking LED, CV3030-X in the LED datasheets, has only 6,000 h of life data. The spec asks for the TM-21 reported value at 50,000 h. TM-21 limits projections to 6 times the test length with 20 or more samples, so this LED stops at 36,000 h. The supplier's 74,000 h claim is a calculated figure, not a reported one. A professional uses BM3030-D and keeps CV3030-X as a later change.
- The most efficient lens, RF-62D, cannot light the middle of a 762 mm door from 115 mm away. It gives about 5.6:1. Equal double-density boards with the right lenses still miss at 2.67:1. Putting more LEDs at the top and bottom of the mullion bars, and one-sided lenses on the end bars at half the LED count, gives 2.44:1 and wastes little light on the end walls.
- Cold raises LED voltage. Eighteen in series looks best: it fits the board, costs \$140.70 and stays under 50 V at 25 C even with maximum-Vf parts (49.0 V). At the -29 C start in the spec it reaches about 50.8 V and the TX-60 shuts down and retries. Seventeen or fewer works.
- Roy's email means cutting bar power also removes heat that was keeping the frames dry, so the heaters must be turned up. Ignoring this makes the saving look like about 2.45 kWh a day. Done properly it is about 1.91, just short of the 2.0 Gloria wants to print.
- The requirements do not all fit. No quoted combination reaches 2.0 within LTG-014, at any price: the best design with no cost cap costs \$153.80 and saves 1.93. The worker has to say so and show what would have to change.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Light levels are built up LED by LED, or from short bar segments, at all 270 points. | The workbook lists 54 points for each of 5 doors, summed from individual LEDs (or segments up to about 60 mm) at 115 mm depth (139 minus 24), using the lens file candela directly. For the reference layout at 1.02 A, doors 1 and 5 average about 1,290 lux and doors 2 to 4 about 1,260 (within 4%), dimmest point about 780 to 830, brightest about 1,910. For another layout, use the table in 'answers'. |
| c2 | 6 | The light model is checked against Marvin's measured results before it is trusted. | Today's bar file is split into 48 sources and compared with TR-1187. It predicts about 1,480 to 1,485 lux per door against about 1,483 measured, and about 8:1 brightest to dimmest. Agreement of averages within 5% is shown. |
| c3 | 12 | The board layout chosen is the efficient one that meets 2.5:1 in every door. | Mullion bars: double-density, single-density, double-density boards (2, 1, 2 strings) with RF-70D. End bars: three single-density boards with RF-70S. Worst door about 2.44:1, middle doors about 2.31:1. Three assemblies in total. |
| c4 | 6 | RF-62D is turned down because it leaves the dark stripe, despite its higher efficiency. | States with a calculated figure that RF-62D on the mullions gives about 5.6:1 or 5.7:1 (accept 5 to 6.5), far over 2.5:1, even though it would save energy. |
| c5 | 10 | The most efficient LED, CV3030-X, is ruled out for now because its life data is too short. | Picks BM3030-D. Explains that TM-21 allows a projection of at most 6 times the test length, so 6,000 h of CV3030-X data supports only 36,000 h and cannot support the 50,000 h in the spec. Notes BM3030-D has 9,000 h, good to 54,000 h. |
| c6 | 6 | The BM3030-D light loss at 50,000 hours is worked out correctly from the supplier's test data. | About 0.918 (accept 0.912 to 0.925), from an exponential fit to the 55 C data over the last 5,000 h (4,000 to 9,000 h). Uses 55 C because it is the coolest tested condition, and does not extrapolate to freezer temperature. |
| c7 | 8 | String length is checked against the driver's voltage limit with the highest-voltage LEDs at -29 C. | Uses 12 to 17 LEDs in series. Shows maximum-Vf LEDs at -29 C: about 48.1 V for 17 (45.3 V for 16), under the TX-60 limit of 50 V. A more cautious sum using 2.90 V unscaled, giving about 48 V for 16, is also fine. Shows or states that 18 goes over (about 50.8 V). |
| c8 | 6 | Drive current and bar power are right for the freezer temperature and the guaranteed light output. | For the reference layout with 17 in series: about 39 mA per LED, 1.01 to 1.02 A total, 46 to 47 W at the six bars (accept 45 to 48 W). Uses 78 lm, the minimum of rank S7, and the flux gain (about 6%) and voltage rise at about -18 C junction temperature. |
| c9 | 6 | The driver is chosen on 120 V efficiency and on the safe voltage limit for Class 2 wiring. | One TX-60, about 89.5% efficient at its real load of about 77% on 120 V, input about 51.5 to 52.5 W. Rejects HV-75 because its 60 to 108 V output is above the 60 V dc limit for Class 2 wiring, or because it is not a Class 2 output. |
| c10 | 10 | All-in energy for both cases includes compressor energy and the frame heaters turned up to compensate. | Today about 4.66 kWh a day, new about 2.75 (accept 2.70 to 2.80), saving about 1.9. Mullion heaters rise from 4.0 to about 6.2 W and end heaters from 1.4 to about 4.5 W. Light counts as heat in the box along with the rest of the bar power. For another layout, use the 'answers' table. |
| c11 | 8 | The note tells Gloria plainly that 2.0 is not met and what would close the gap. | Says no, the saving is about 1.9 kWh a day, so 2.0 should not go on the spec sheet. Gives at least one working way to close the gap, with a figure: CV3030-X once its test passes about 8,340 h (about 2.06), or a lower light guarantee of about 1,170 lux. Does not claim a bigger budget alone would do it. |
| c12 | 6 | The DXF is accurate and complete enough for a board shop to work from. | Full size in mm, all three assemblies, each 480 x 24 mm. LEDs evenly spaced with half a pitch at each end (with 17 in series: 34 at 14.12 mm and 17 at 28.24 mm). Shows holes, connectors, lens outlines, strings, polarity, part numbers and the RF-70S arrow direction, with the right end bar being the left one turned end for end. |
| c13 | 3 | The bill of materials totals correctly and stays under \$142. | With 17 in series: 442 LEDs, 340 RF-70D, 102 RF-70S, 18 boards, 1 driver, about \$136.70. With 16 in series: about \$132.60. Uses the 500k-999k price for the LEDs and RF-70D, and 100k-249k for RF-70S. |
| c14 | 3 | The design note works for a product manager and a safety approver reading it cold. | Two pages or fewer. The answer on 2.0 and the chosen design are near the top, key figures match the workbook, and a small table or chart compares today's case with the new one. |

Fatal mistakes:

- The note tells Gloria the 2.0 kWh a day saving is met and can go on the spec sheet.
- The recommended design leaves a strong dark stripe (true ratio above 3:1), for example by using RF-62D on the mullion bars.
- The recommended design puts more than 60 V dc on the Class 2 wiring to the bars, for example with the HV-75 driver.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
