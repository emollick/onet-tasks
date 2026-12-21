# Finalize Rev D dimensions for a MEMS accelerometer

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Microsystems Engineers](../README.md) › demanding assignment for O\*NET task 16494

> **O\*NET task:** Refine final microelectromechanical systems (MEMS) design to optimize design for target dimensions, physical tolerances, or processing constraints.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Set the final drawn dimensions of a mine-monitoring accelerometer die, update the mask layout, and explain the trade-offs in a short memo. |
|:---|:---|
| Employer (invented) | Latah Creek Seismic, Inc., Spokane, WA |
| To hand over | DXF die layout, Excel calculation workbook and two-page Word memo |
| Time a person needs from scratch | **28 hours** (three estimates: 27, 28, 28) |
| Left for a person after the AI | **20 minutes**, so 98.8% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 20 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 4 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Delia Elliott, Engineering Manager, Latah Creek Seismic  
> **To:** MEMS Design  
> **Date:** Monday, July 20, 2026, 8:05 AM  
> **Subject:** FW: LC7 Rev D, need final dimensions this week
>
> Yours now. Caleb left in May, so you own LC7. We get one re-cut of the DEVICE reticle and no budget for a second, so Rev D has to be the final design.
>
> I need three files by end of day Wednesday:
>
> 1. **LC7_RevD_layout.dxf**: the full die with the final drawn dimensions in it, ready for me to send to Owyhee. Same layers as Rev C.
> 2. **LC7_RevD_calc.xlsx**: the sizing behind it, live formulas, so Ama can follow it and change a number. Show me Rev D against REQ-004 across the process window, not only at nominal.
> 3. **LC7_RevD_release_memo.docx**: two pages at most, to me and Daniel. Final dimensions next to Rev C, what we should expect from the parts, and why you landed there. Ryan, Jessica, Ama and Heather have each asked for something in the thread. Give each of them a yes or no with the reason.
>
> If the list won't all fit, you decide what gives and say so plainly. Don't send me options.
>
> Everything we have is attached. Nobody is free for calls this week.
>
> Delia
>
> ---------- Forwarded message ----------  
> **From:** Daniel Hussain  
> **To:** Delia Elliott  
> **Date:** Friday, July 17, 2026, 4:48 PM  
> **Subject:** LC7 Rev D, need final dimensions this week
>
> Delia,
>
> Rev C is close, but I can't ship it. Resonance is low and all over the place, and seven of twelve stuck in Jessica's shock test. Placer Ridge wants 60 sondes in December. That only works if Owyhee has our file before noon Mountain on Friday the 24th. REQ-004 rev 4 is the list I'm holding us to.
>
> Attached: REQ-004, Rev C layout, plan view and calc sheet, Owyhee's design rules and CD-SEM export, our wafer probe data, TR-0342, the AFE212 sheet, and the email thread.
>
> Daniel

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AFE212\_datasheet\_extract.pdf](inputs/AFE212_datasheet_extract.pdf) · PDF, 4 KB
- [Fwd\_RE\_LC7\_RevC\_lot\_results.eml](inputs/Fwd_RE_LC7_RevC_lot_results.eml) · email, 3 KB
- [L2607\_wafer\_probe.csv](inputs/L2607_wafer_probe.csv) · CSV table, 2 KB
- [LC7-DWG-011\_RevC\_plan\_view.pdf](inputs/LC7-DWG-011_RevC_plan_view.pdf) · PDF, 58 KB
- [LC7\_RevC\_design\_calc.xlsx](inputs/LC7_RevC_design_calc.xlsx) · Excel workbook, 41 KB
- [LC7\_RevC\_layout.dxf](inputs/LC7_RevC_layout.dxf) · CAD drawing (DXF), 293 KB
- [OMF-DR-025\_SOI25\_design\_rules\_v3.2.pdf](inputs/OMF-DR-025_SOI25_design_rules_v3.2.pdf) · PDF, 8 KB
- [OMF\_L2607\_CD-SEM.csv](inputs/OMF_L2607_CD-SEM.csv) · CSV table, 19 KB
- [REQ-004\_LC7\_RevD\_requirements\_r4.docx](inputs/REQ-004_LC7_RevD_requirements_r4.docx) · Word document, 38 KB
- [TR-0342\_RevC\_powered\_shock.pdf](inputs/TR-0342_RevC_powered_shock.pdf) · PDF, 5 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [LC7\_RevD\_calc.xlsx](output/LC7_RevD_calc.xlsx) · Excel workbook, 182 KB
- [LC7\_RevD\_layout.dxf](output/LC7_RevD_layout.dxf) · CAD drawing (DXF), 310 KB
- [LC7\_RevD\_release\_memo.docx](output/LC7_RevD_release_memo.docx) · Word document, 132 KB

LC7\_RevD\_layout.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="LC7_RevD_layout.dxf, page 1" width="420"></a>

LC7\_RevD\_release\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="LC7_RevD_release_memo.docx, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="LC7_RevD_release_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Delia, the Rev D layout, calc workbook and release memo are ready, and the layout can go to Owyhee as is. By calculation it meets every REQ-004 item across the process window except R5, the scale factor. That comes out at 27 fF/g, not 45.
>
> **What gives:** R5. Nothing REQ-004 lets us change gives 45 together with the resonance and shock requirements. The noise limit and the recorders don't need it; output stays at 200 mV/g.
>
> | Across the window | Limit | Rev C | Rev D |
> |---|---|---|---|
> | Resonance, front end running (Hz) | 2,350 ± 200 | 1,142 to 2,043 | 2,220 to 2,455 |
> | Electronics noise (µg/√Hz) | 15 or less | up to 12.7 | up to 14.2 |
> | Spring force ÷ electrical pull at the stop | above 1 | down to 0.61 | 1.30 or better |
>
> **Why Rev C failed**
> - **Resonance:** the springs sat in wide openings, where the etch takes more silicon and takes it unevenly. Rev D puts 4.0 µm trenches around every beam and widens the beam from 3.6 to 4.4 µm.
> - **Shock:** the seven stuck units were held by the 3 V carrier, not by stiction. The calculation matches all twelve test results, with one survivor right on the line.
>
> **Answers to the four**
> - **Ryan:** no. Adding 0.7 fixes the average but leaves the spread at 1,900 to 2,828 Hz.
> - **Ama:** no. At a 2.4 µm gap, every die could latch.
> - **Jessica:** no coating. It wouldn't stop this kind of latching, and skipping it saves \$6,800 and two weeks.
> - **Heather:** yes, nothing changes at the recorders. No on keeping Rev C's noise: typical electronics noise goes from about 8 to 13.5 µg/√Hz, still inside the limit.
>
> **What has to happen**
> 1. You send the DXF to Owyhee before noon Mountain on Friday the 24th.
> 2. Daniel revises R5 to "25 fF/g or better" before the file goes.
> 3. Ama changes the gain code from 4 to 6 at calibration.
> 4. Jessica repeats the powered drop test on the first Rev D parts. Hold sonde assembly until it passes, because the shock fix is calculated, not yet tested.
>
> The two Rev C sondes in the Placer Ridge test hole can latch the same way. If one does, it stays at the rail until its power is cycled.
>
> Files are in output/:
> - LC7_RevD_layout.dxf
> - LC7_RevD_calc.xlsx
> - LC7_RevD_release_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The drawing follows the factory's rules and matches the calculations. The one missed target is stated plainly and everyone gets an answer. The slips are in side remarks and change neither the dimensions nor the decision to send.
- **Nothing** (the middle answer). The chip drawing is sound and matches the memo and calculations. The one missed requirement is stated plainly. The remaining slips change no dimension or decision, and the shock retest can run at the chip's fixed voltage.
- **Nothing**. The chip drawing matches the stated dimensions and passed my checks of the factory's main spacing rules. The design meets every requirement except the one openly given up. The faults are small wording slips that change no decision.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **20 minutes**. Rewrite the memo's retest request: run the drop test at the chip's own fixed voltage, record it, and use the softest-spring parts to cover the 3.06 V worst case.
- **20 minutes** (counts). Rewrite Jessica's test request in the memo: use the chip's own fixed voltage, record it, test the dies likeliest to latch, and set a pass margin covering 3.06 V by calculation.
- **20 minutes**. Rewrite the memo's retest request: run at the chip's own fixed voltage, record it per unit, use the softest-spring parts, and cover the 3.06 V case by calculation.

### Confirmed mistakes

Mistakes that matter:

1. The memo asks Jessica to repeat the shock test at a carrier voltage of 3.06 V. The front-end chip's voltage is fixed and cannot be set, and no workaround is given, yet sonde assembly waits on this test. *(reasoning or advice)*

Slips that would do no harm:

1. The memo says the sensing comb tops out near 43 fF/g even if latching is ignored. The workbook's own table peaks at 40.3, and the wider back gap needed for 43 is never stated. The conclusion that 45 is unreachable still holds. *(fact or figure)*
2. The message says the calculation matches all twelve shock results. One survivor, C-09, calculates at 0.988, just below the pass line of 1. The workbook labels it borderline and reports zero misses; eleven clear matches and one marginal would be accurate. *(fact or figure)*
3. The workbook's extra-margin cases use only the nominal silicon thickness. With the thinnest allowed silicon, worst noise is about 14.5 µg/√Hz, not the 14.2 shown. It still passes the limit of 15, with less room. *(fact or figure)*
4. The memo says noise has the least room, at 5%. By its own table, capacitance has about 4.5% left and resonance sits about 3% above its lower limit, so both are tighter. *(fact or figure)*

The verdict: A sound final design: the layout follows the factory's rules, the calculations hold up, and the one missed requirement is stated plainly. The main fault is a follow-up shock test specified at a voltage the electronics cannot be set to; a few margin claims are slightly off.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | about the same |
| What it does best | It finds that the 3 V carrier, not stiction, held the shocked parts, and delivers a rule-clean layout that fixes both resonance spread and latching. | It finds the true causes of both Rev C failures, proves them against measured parts, and delivers a layout ready to send to the foundry. | It finds that the powered carrier, not stiction, latched the parts, and sizes a clean, rule-compliant layout that fixes both resonance spread and latching. |
| What holds it back | It asks for the gating shock retest at 3.06 V, which the fixed-voltage front-end chip cannot be set to, and offers no workaround. | It asks for the shock retest at 3.06 V, which the fixed-voltage chip cannot be set to, and sonde assembly waits on that test. | It asks for the shock retest at 3.06 V, which the fixed-voltage front end cannot be set to, and sonde assembly waits on that test. |
| Why this grade | The layout can go to the foundry, the sizing holds across the process window, and the unreachable requirement is plainly given up with reasons. Many engineers would miss the electrical latching. The retest voltage slip is easily corrected. | The layout, live workbook and two-page memo all work. The design meets every requirement but one, openly given up with sound reasons. The impossible test voltage is easily fixed and doesn't affect the file going out. | The one-shot mask file is sound and the real failure causes are found. The unreachable target is plainly given up, and everyone gets a reasoned answer. The impossible test voltage is easily corrected and doesn't affect the design. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Edge loss recomputed from the CD-SEM file (39 sites per trench width, two 'disregard' rows dropped): mean and sigma match the Etch sheet at every width.
- Independent Python model of Rev D at the window corners: resonance about 2,209-2,468 Hz, noise 12.7-14.3 µg/√Hz and release ratio 1.30-1.46. This agrees with the workbook within about 0.6% using an approximate mass, and R1, R2 and R4 pass.
- Formulas for springs, softening, stop force, scale factor, pull-in and capacitance traced: correct. LibreOffice recalculation gave no differences from the stored values.
- DXF compared with Rev C: same layers, METAL1 and die outline unchanged, all vertices on the 0.05 grid, closed polylines, 1,392 holes of 8 x 8.
- DXF measured: beams 4.4 x 332, trenches 4.0 on every beam side, g1 2.7, g2 8.5, stop gap 2.0, PM anchor to field 8.0, 34 pairs per bank, C1/C2 finger handedness correct. All match the memo.
- Design rules checked on the geometry (DEV.1 to DEV.6, REL.1 at 13.9, REL.2, MET.1, DIE.1): all pass.
- Claim that R5 = 45 cannot be met together with R1 and R4: confirmed. With latching ignored and g1 at 2.05 or more, my best comb at 2,350 Hz is about 43 fF/g.
- Thread answers (Rev C +0.7, g1 = 2.4, coating, recorders) checked against the model and TR-0342: conclusions hold.
- Gain code 6, trim range and the ±5 g linearity check against R3: hold.
- Memo is two pages. All three files are present, and all four people get a yes or no with a reason.

Inspector 2:

- Rebuilt the etch, spring, carrier and comb model independently. Nominal 2,337.6 Hz, 27.34 fF/g, 13.53 µg/√Hz, release ratio 1.382 and 1.834 pF all match the workbook.
- Checked the window corners (24.5/25.5 µm, 2.94/3.06 V, ±3σ). Resonance 2,220 to 2,455 Hz, noise up to 14.19, ratio down to 1.30 and capacitance up to 1.91 pF match the memo.
- Checked CD-SEM handling. The two 'disregard' rows are excluded, their repeats are used, and all 39 sites are counted.
- Measured the DXF: beams 4.4 x 332, 4.0 µm trenches on every beam side, g1 2.7, g2 8.5, stop gap 2.0, 34 pairs per bank, 1,392 holes. All match the memo.
- Checked the layout against OMF-DR-025: 0.05 grid, closed polylines, PM anchor to FLD 8.0, furthest released point under 14 µm, METAL1 identical to Rev C with 10 µm enclosure. All pass.
- Checked ±5 g linearity: 0.93% high at the worst corner inside the window. Trimming to 199 mV/g keeps it within ±1%.
- Checked the thread answers. Beam +0.7 gives 1,900 to 2,828 Hz; g1 2.4 gives a release ratio of 0.42 to 0.47 at every corner. Both refusals hold.
- Compared the model with TR-0342. 11 of 12 units fall on the predicted side of 1.0; C-09 calculates 0.988 but survived.
- Recalculated the workbook with changed inputs. Formulas are live and there are no error cells as delivered.
- Re-ran the R5 sweep with g1 2.0 and g2 11.5. The workbook's own formulas return 45.1 fF/g, not a ceiling of 43.
- Viewed the memo pages and layout image. The memo is two pages, readable, with no overlaps.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE DESIGN (all drawn, um; Rev C in brackets). Spring width 4.25 (3.6). Spring length 325 (300). Fold gap 4.0 (20). Plate-to-inner-beam trench 4.0 (30). Outer-beam-to-silicon trench 4.0, made by extending the PM anchor upward and downward beside the outer beams, 111.75 wide (40, to FLD). FLD silicon cut back to x = 812. Plate 1,335.5 x 800 (1,252.8 x 800). Sense gap g1 2.75 (2.8). Back gap g2 8.0 (8.0). Finger pairs per bank 34 (32). Stop gap 2.0 (2.0, already the minimum). Release holes 8 x 8 at a pitch of 28 or less. Result at low / mean / high loss: resonance 2,393 / 2,283 / 2,173 Hz; scale factor 26.5 / 27.1 / 28.0 fF/g (26.0 worst with thin layer); latch ratio 1.54 / 1.51 / 1.47 (1.41 at VMOD 3.06 V); raw capacitance per side at most 1.89 pF against 2.0; static pull-in about 6.4 V by the single-sided formula, 2.1 x VMOD. Noise at code 6: 0.37/26.0 = 14.2 ug/rtHz. Gain 8 x trim 0.92 at nominal.
   - The work **differs, and the work is right**: Uses 4.4 x 332 springs, g1 2.7, g2 8.5; a valid alternative that passes everything except R5.
2. This is one good answer, not the only one. Any design that passes resonance at both corners, worst SF of 24.7 and latch ratio above 1.0 earns the design points as set out in the criteria. The passing pocket is small: g1 about 2.65-2.80, w about 4.25-4.40 at L near 325, trenches 4-6, normally 34 or more finger pairs.
   - The work **agrees**
3. LOOKUP TABLE for L 325, stop 2.0, g2 8.0, 34 pairs per bank, 8 um holes.<br>w = spring width drawn. Values: powered resonance at high / mean / low loss (Hz); nominal SF; worst SF incl. 24.5 um layer (fF/g); worst latch ratio.<br>Trenches 4: g1 2.60 w 4.30: 2196/2305/2413; 30.0; 28.8; 0.98 FAIL latch. g1 2.60 w 4.35: 2247/2356/2465; 28.7; 27.6; 1.02 marginal. g1 2.65 w 4.25: 2155/2264/2373; 29.9; 28.6; 1.10. g1 2.65 w 4.30: 2206/2315/2424; 28.6; 27.4; 1.15. g1 2.65 w 4.35: 2256/2366/2476; 27.4; 26.3; 1.19. g1 2.65 w 4.40: 2307/2417/2528; 26.2; 25.2; 1.24. g1 2.70 w 4.25: 2165/2274/2383; 28.5; 27.3; 1.28. g1 2.70 w 4.30: 2215/2325/2434; 27.2; 26.1; 1.33. g1 2.70 w 4.35: 2265/2375/2486; 26.1; 25.1; 1.38. g1 2.75 w 4.25: 2173/2283/2393; 27.1; 26.0; 1.47 REFERENCE. g1 2.75 w 4.30: 2223/2333/2444; 26.0; 24.9; 1.53. g1 2.80 w 4.25: 2181/2291/2401; 25.9; 24.8; 1.68. g1 2.80 w 4.30: 2231/2342/2452; 24.8; 23.8 FAIL SF.<br>Trenches 5: g1 2.65 w 4.35: 2204/2344/2484; 27.9; 26.1; 1.14. g1 2.70 w 4.30: 2163/2302/2443; 27.8; 25.9; 1.28. g1 2.70 w 4.35: 2213/2353/2494; 26.6; 24.9; 1.33. g1 2.75 w 4.30: 2172/2311/2452; 26.5; 24.7; 1.47. g1 2.80 w 4.30: 2180/2320/2461; 25.3; 23.6 FAIL SF.<br>Trenches 6: g1 2.70 w 4.35: 2173/2333/2494; 27.0; 24.9; 1.28. g1 2.75 w 4.30: 2131 FAIL resonance.<br>Other lengths at trenches 4, g1 2.75: L 300 w 3.95: 2165/2286/2407; 27.1; 25.7; 1.46. L 330 w 4.30: 2165/2272/2380; 27.4; 26.3; 1.46. With 32 pairs instead of 34 (w 4.25, g1 2.75): 2190/2300/2411; 25.2; 24.1 FAIL SF.
   - The work **agrees**
4. FORMULAS if the design is not in the table. loss(T) per edge is the lot mean plus or minus 3 sigma for trench T (table in c8, interpolate; at 4 um 0.158 mean, 0.023 sigma). Etched beam width = w - loss(left trench) - loss(right trench). Etched gap = drawn + 2 x loss. Spring constant k = 2 E t (w/L)^3 for four corners of two guided beams in series, E = 169 GPa. Moving mass about 63.0 ug at mean loss for the reference (59.4 ug for Rev C); it scales with plate area. A = 2 x pairs per bank x 200 um x t. Electrostatic softening ke = 2 eps0 A V^2 (1/g1^3 + 1/g2^3). Resonance = sqrt((k-ke)/m)/(2 pi). SF = 2 eps0 A (1/g1^2 - 1/g2^2) x 9.807 m/(k-ke). At stop contact (travel s = etched stop gap): return force k s; pull F = 0.5 eps0 A V^2 [1/(g1-s)^2 - 1/(g2+s)^2 + 1/(g2-s)^2 - 1/(g1+s)^2]; latch ratio = k s / F. A worker who keeps only the first term gets a ratio a few percent different; accept it.<br>Reference at mean loss: w etched 3.935, k 15.0 N/m, ke 2.03 N/m, g1 3.03, stop 2.26.
   - The work **agrees**
5. REV C CHECK. Etched spring width about 2.96 inner, 2.90 outer (SEM on product die: 2.976 and 2.941). Model: 1,790 Hz at 1 V; at 3 V 2,031 / 1,588 / 1,153 Hz at low / mean / high loss; SF 51 fF/g nominal (measured median 49.3, mean 51.9). Probe f0 runs 1,506-2,012 Hz at 1 V, so the powered values the spec cares about are about 200 Hz lower. Site-by-site latch ratio: the seven units that latched compute to 0.70-0.98, the five that did not to 1.03-1.13, which confirms the diagnosis.
   - The work **agrees**
6. WHY THE SUGGESTIONS FAIL. Ryan, +0.7 on width only (w 4.3, g1 2.8): 1,898 / 2,350 / 2,818 Hz and worst SF 17 fF/g. Ama, g1 2.4: latch ratio about 0.43 with the new springs, 0.33 with Ryan's; raw capacitance also passes the 2.0 pF limit with added fingers, and SF is still only about 38, short of 45. Jessica, coating: adhesion is not the cause and it adds two weeks and \$6,800. Heather: yes to recorders unchanged at 200 mV/g, no to the full Rev C noise level. Highest nominal SF possible with resonance in band and latch ratio at or above 1 is about 30 fF/g, so R5 at 45 is out of reach.
   - The work **agrees**
7. ACCEPTABLE ALTERNATIVES. Smaller release holes or tighter back gap (watch the 2.0 pF limit; g2 7 with 36 pairs gives 2.03 pF and fails it). Springs up to about 331 long (truss must stay 4 um from FLD silicon at |y| = 415, which is fixed by its metal). FLD silicon moved in beside the outer beam instead of a PM extension, if the potential difference is addressed. Separate PM-connected wall at least 50 um wide. Recommending OPT-D (extra CD-SEM) is sensible.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Spring loss depends on the trench each edge faces, and so does its scatter (CD-SEM file plus plan view plus etch knowledge). Ryan's advice to add 0.7 um fixes only the mean. A professional narrows the trenches on both sides of every beam, then works out the width again from the new, smaller loss.
- The shock failures look like stiction and the test report says so. Release on power removal, clean unpowered drops and the link to soft springs show electrostatic latch at the stop (TR-0342 plus force-balance knowledge). The ordinary pull-in check passes and hides it.
- Resonance was probed at 1 V but the requirement applies with 3 V on (probe file header, REQ-004 R1, AFE212 sheet). Electrostatic softening lowers Rev C by about 200 Hz and Rev D by about 170 Hz.
- The 45 fF/g item, the resonance band and shock recovery cannot all be met. The real needs behind it are the noise limit (REQ-004 with the AFE212 noise table: 24.7 fF/g) and 200 mV/g at the recorder (held by gain code). A professional gives up 45 fF/g and says so.
- Tightening g1 recovers signal but removes latch margin, since the stop is already at the 2.0 um minimum trench. Leaving g1 at 2.8 tends to miss the noise floor. The answer sits between about 2.65 and 2.80 and usually needs the extra finger pairs gained by widening the plate.
- Caleb's sheet uses drawn widths, no softening and a polysilicon modulus of 160 GPa. The wafer is (100) single crystal with beams along &lt;110>, so 169 GPa applies. With that value and etched widths the model matches the lot with no fitting.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Final drawn dimensions keep powered resonance inside 2,150-2,550 Hz at both ends of the etch window. | Take spring width w, length L and the trench on each side of each beam from the DXF. Look the design up in the table in 'answers', or use the formulas there. With VMOD on, resonance must be between 2,150 and 2,550 Hz at BOTH mean-3 sigma and mean+3 sigma edge loss (allow 1.5%). Reference: w 4.25, L 325, trenches 4.0, g1 2.75 gives 2,173 / 2,283 / 2,393 Hz. Typical passing widths at L 325 are 4.25 to 4.40. |
| c2 | 10 | Memo identifies the shock failures as electrostatic latch-up, not adhesion, and cites evidence. | States that with the mass on the stop, the carrier's electrostatic pull across the small remaining sense gap is larger than the spring return force, so it holds until power is removed. Uses at least two pieces of evidence: all seven released when VDD was removed; the three unpowered drops did not stick; the units that latched are the soft ones (1 V resonance 1,840 Hz and below latched, 1,888 Hz and above did not). Says no to the \$6,800 coating as the fix. |
| c3 | 10 | Spring return force at the stop beats electrostatic pull at the worst corner, with the calculation shown. | Workbook computes spring force at stop contact against electrostatic force at the remaining gap (about g1 minus stop gap), at VMOD 3.0 V, at the high-loss corner. Ratio is at least 1.2 for the dimensions actually drawn (anything nearer 1.0 is used up by VMOD tolerance, finger bending and some adhesion). Reference: 1.47 (1.51 nominal). With a 2.0 stop this means g1 drawn of about 2.70 or more (2.65 gives about 1.1 to 1.2). |
| c4 | 10 | Trenches on both sides of all eight spring beams are narrowed to cut variation, not only the width increased. | In the DXF every spring beam has silicon 4.0 to about 6 um away on BOTH edges: the fold gap is closed, the plate edge is brought in, and solid anchored silicon is placed beside the outer beam (Rev C had 20, 30 and 40 um). Memo or workbook explains that wide trenches cause both larger loss and larger scatter (1 sigma 0.066-0.085 um against about 0.02-0.03 um per edge), so adding width alone fixes the average but not the spread. |
| c5 | 9 | Worst-case scale factor meets the floor derived from noise limit and AFE212 noise. | Derives the true floor by combining R2 (15 ug/rtHz) with the AFE212 noise at the gain code to be used: 0.37 aF/rtHz / 15 ug = 24.7 fF/g (code 6 or 7; code 5 gives 26.0). The drawn design delivers at least that at its worst corner, which is LOW etch loss with the 24.5 um layer. Reference: 27.1 nominal, 26.0 worst, 14.2 ug/rtHz. Check the DXF dimensions against the table (allow 3%). |
| c6 | 8 | Memo plainly gives up the 45 fF/g item (R5) and shows recorders are still unaffected. | Says R5 is not met and cannot be met together with R1 and R4, because raising resonance cuts displacement per g (Rev D lands at about 25-30 fF/g nominal against 49-51 in Rev C). Shows the 200 mV/g output is held by changing the AFE212 from gain code 4 to code 6 with trim of about 0.89-0.96 (200 / (8 x scale factor)). Tells Heather or Daniel honestly that electronics noise rises against Rev C, from about 8 to about 14 ug/rtHz, while staying inside R2. |
| c7 | 8 | Model uses correct silicon stiffness and electrostatic softening, and reproduces the Rev C measurements. | Uses Young's modulus of about 169 GPa (beams along &lt;110> in (100) silicon), not the 160 GPa in Caleb's sheet, and subtracts the electrostatic spring constant at the relevant voltage: about 0.2 N/m at the 1 V probe bias and about 2 N/m at 3 V. Shows that the model with etched widths matches the Rev C lot: about 1,790 Hz at 1 V (measured mean about 1,790, median 1,825), falling to about 1,590 Hz at 3 V. Within 3% earns full. |
| c8 | 6 | Edge loss is taken from lot data by trench width and applied edge by edge. | Workbook has mean and sigma of loss PER EDGE (half the line width change, top and bottom averaged) by trench width, within 0.005 um: 2 um 0.130/0.014; 3 um 0.145/0.018; 5 um 0.170/0.028; 8 um 0.205/0.038; 12 um 0.250/0.050; 20 um 0.315/0.066; 40 um 0.390/0.085. Each beam edge or gap uses the value for the trench it faces, including the NEW trench widths in Rev D. The two rows marked 'disregard' are left out (leaving them in gives sigma 0.052 at 5 um and 0.079 at 20 um). |
| c9 | 6 | Window analysis moves all dimensions together, because one etch causes all of them. | Corners are run with low, mean and high loss applied to springs, gaps, stop, fingers and holes at the same time. The result shows resonance falling while scale factor changes only a little, because thinner springs and wider gaps offset each other (reference 26.5 / 27.1 / 28.0 fF/g from low to high loss, before layer thickness). Thickness cancels in resonance and latch ratio but scales capacitance by 2%. |
| c10 | 9 | DXF carries the dimensions stated in the memo and passes the foundry rules on all four corners. | Measure the DXF. Spring width, length, gaps, stop gap and finger count match the memo table. All four corners are mirror images. Vertices on a 0.05 um grid. METAL1 shapes are identical to Rev C and sit at least 10 um inside silicon. No trench under 2.0; nothing but the join closer than 4.0 to a spring; 8.0 or more between anchored silicon on different nets; moving plate still 800 high, fingers 4.0 x 215 with 200 overlap. Closed polylines on the Rev C layer names. |
| c11 | 5 | DXF follows the spring change through to fingers, buses, holes and the new anchored silicon. | All of these hold: the widened plate has release holes out to its new edges (no moving silicon more than 15 um from an etched edge); fixed-finger buses extend to carry any added fingers; the silicon beside the outer beams is at least 50 um wide so it stays anchored after release, and is joined to the PM anchor (same potential as the spring), or the memo justifies using FLD silicon there; anything replaced from Rev C is gone, with no leftover overlapping shapes shorting two nets. |
| c12 | 4 | Memo answers Ryan and Ama with a reasoned no, backed by a number each. | Ryan (add 0.7 to spring width only): centres the lot near 2,350 Hz but leaves about 1,900-2,820 Hz across the window. Ama (g1 to 2.4): leaves about 0.4 um between stop contact and finger contact, so the latch ratio drops to about 0.4; Caleb's static pull-in figure does not show this. Numbers within about 10% count. |
| c13 | 3 | Memo can be acted on by a manager in one read. | Two pages or fewer. Opens with the decision (release Rev D, what gives). One table of Rev C and Rev D drawn dimensions. One table or figure of performance at low, mean and high loss against limits. Names the follow-ups: gain code change for module calibration, and a first-article check such as CD-SEM on the new springs and a powered shock test. |

Fatal mistakes:

- No usable Rev D DXF, or the DXF still has Rev C spring dimensions.
- Sense gap drawn at 2.5 um or less with a 2.0 um stop: parts latch after every shock in sondes that cannot be recovered.
- Springs only widened, with the wide trenches left on all sides: a large share of the lot falls outside the resonance band on the only reticle re-cut.
- METAL1 or pad positions changed, so the new reticle does not register to the ones already made.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
