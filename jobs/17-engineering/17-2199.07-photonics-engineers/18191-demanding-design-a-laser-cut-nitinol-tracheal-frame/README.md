# Design a laser-cut nitinol tracheal frame

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Photonics Engineers](../README.md) › demanding assignment for O\*NET task 18191

> **O\*NET task:** Develop laser-processed designs, such as laser-cut medical devices.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Size, draw and specify a laser-cut nitinol airway frame for large dogs, using test data from an earlier model, and explain the choices. |
|:---|:---|
| Employer (invented) | Yellowhouse Veterinary Products, Lubbock, TX |
| To hand over | DXF cut pattern, Excel workbook with calculations and cut sheet, and memo of up to two pages |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **50 minutes**, so 97.4% of a person's time is saved (three judges: 45 minutes, 50 minutes, 50 minutes) |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 43 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **TF-16 design** (team chat, Yellowhouse Veterinary Products, Lubbock)
>
> **Heather Goldberg**, Tue 14 Apr 2026, 8:52 AM  
> Good morning! I have a fun one for you, and I'm so glad it's landing on your desk. The inputs for TF-16, our tracheal frame for big dogs, were signed yesterday. I need the laser-cut design: the whole frame, sized, drawn and ready for the cell.
>
> **Minh Snyder**, 8:55 AM  
> Morning! Please send me a pattern I can load without redrawing anything. LCR-07 has the layers and the cut sheet list. 🙏
>
> **Henry Cox**, 8:58 AM  
> I have plenty of the TF-14 tube, 38 m of it, if that helps. The full stock count is in the folder.
>
> **Heather Goldberg**, 9:04 AM  
> Thanks, both! So, three things please, by end of day Friday:
>
> 1. The cut pattern, as a DXF. Full frame, full turn of the tube.
> 2. An Excel workbook with your sizing calculations and the cut sheet. I'd like to be able to follow how you got from the TF-14 results to the TF-16 sizes, and see each requirement with the number you expect against it.
> 3. A memo to me, Word or PDF, two pages at most. Tell me what you chose and why, what you ruled out, how sure you are, and what should happen before we put one in a dog.
>
> If you end up anywhere different from the signed inputs, put it at the top of the memo in words I can forward to Isabella. She's in surgery most of this week, so she'll be reading on her phone between cases.
>
> Everything we have is in the folder: the inputs, the TF-14 drawing and bench data, Julie's strain summary, Abebe's explant report, Minh's qualified sets, the etch log, tube stock, sheath and marker sizes, the Station 5 schedule, and Isabella's email. There's no time for a new simulation before we cut, so we're relying on your numbers.
>
> Forty finished frames are due on 22 May, so Friday's version is the one Minh will cut.
>
> Thank you so much. I really appreciate you taking this on!

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DI-TF16\_design\_inputs\_revB.docx](inputs/DI-TF16_design_inputs_revB.docx) · Word document, 39 KB
- [FA-2291\_TF-14\_explant\_report.pdf](inputs/FA-2291_TF-14_explant_report.pdf) · PDF, 36 KB
- [LCR-07\_laser\_cut\_rules\_revF.docx](inputs/LCR-07_laser_cut_rules_revF.docx) · Word document, 39 KB
- [SIM-0412\_TF-14\_strain\_summary.pdf](inputs/SIM-0412_TF-14_strain_summary.pdf) · PDF, 65 KB
- [TF-14-100\_revC\_frame\_drawing.pdf](inputs/TF-14-100_revC_frame_drawing.pdf) · PDF, 308 KB
- [TF-14\_bench\_results.xlsx](inputs/TF-14_bench_results.xlsx) · Excel workbook, 19 KB
- [YV-DS\_delivery\_and\_marker\_parts.pdf](inputs/YV-DS_delivery_and_marker_parts.pdf) · PDF, 3 KB
- [email\_carlson\_2026-04-09.eml](inputs/email_carlson_2026-04-09.eml) · email, 2 KB
- [etch\_electropolish\_log.csv](inputs/etch_electropolish_log.csv) · CSV table, 2 KB
- [laser\_cell\_qualified\_sets.xlsx](inputs/laser_cell_qualified_sets.xlsx) · Excel workbook, 7 KB
- [station5\_schedule.csv](inputs/station5_schedule.csv) · CSV table, 1 KB
- [tube\_stock\_2026-04-10.xlsx](inputs/tube_stock_2026-04-10.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TF-16-100\_revA\_cut\_pattern.dxf](output/TF-16-100_revA_cut_pattern.dxf) · CAD drawing (DXF), 267 KB
- [TF-16\_design\_memo.docx](output/TF-16_design_memo.docx) · Word document, 344 KB
- [TF-16\_sizing\_and\_cut\_sheet.xlsx](output/TF-16_sizing_and_cut_sheet.xlsx) · Excel workbook, 573 KB

TF-16-100\_revA\_cut\_pattern.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TF-16-100_revA_cut_pattern.dxf, page 1" width="420"></a>

TF-16\_design\_memo.docx:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TF-16_design_memo.docx, page 1" width="300"></a> <a href="preview/3.webp"><img src="preview/3.webp" alt="TF-16_design_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Heather, I've finished the cut pattern (DXF), the Excel workbook with the cut sheet, and the two-page memo. **TF-16 needs the 11 Fr sheath, not the 9 Fr in the signed inputs.** The strongest 9 Fr frame I could design that should also survive coughing holds about 4.5 N/cm, against the 5.8 needed. A note you can forward to Isabella is at the top of the memo. Please hold the lot until she agrees and the sheath requirement (R8) is changed.
>
> | | Needed | Expected |
> |---|---|---|
> | Closing force at 12.0 mm | 5.8 N/cm or more | about 6.5 N/cm |
> | Strain range in each cough | 0.78 % or less, the level TF-14 build C survived | 0.75 % |
> | Length at 14.0 mm | 60 to 64 mm | 62.4 mm |
> | Sheath | 9 Fr | 11 Fr, not met |
>
> - **The design:** it uses the thicker 3.50 x 0.320 mm tube, lot K7719, because Henry's TF-14 tube is too thin. The struts are thinner in the middle and the crown tips are thicker, so each cough loads the crowns less.
> - **How sure I am:** about 9 in 10 on force. On cough life, about 8 in 10 that every bench frame reaches ten million cycles. Both are my judgement.
> - **The weak point:** the strain figure comes from a small model I made. It matches Julie's TF-14 results within 2 %, but this strut shape has never been on your bench. No frame should go into a dog until the bench tests in the memo pass.
>
> **Minh:** the pattern loads without redrawing, with kerf already allowed for. I added nine cuts that split the end scrap so it lifts off. Please cut and check a first piece before the lot.
>
> Questions for you:
> 1. Will A. Pruitt accept an oval marker hole? A round one would come out too narrow at the bore for the marker. Mine fits, but at the outside face it is wider than the marker sheet allows.
> 2. Can more of this tube be ordered by about 8 May? Lot K7719 covers the pilot plus about four and a half weeks of production, and the mill quotes 12 weeks.
> 3. Is TF-14 still cut with laser set Q-14 and the 10 minute etch? If so, new frames probably still carry the recast that six of the seven returned frames cracked from.
>
> Files are in output/:
> - TF-16-100_revA_cut_pattern.dxf
> - TF-16_sizing_and_cut_sheet.xlsx
> - TF-16_design_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The design is sound, well explained and honest about its limits. But the marker holes could come out too tight, and Isabella is asked to approve a bigger sheath without hearing that a smaller one might work.
  - Lengthen the eight marker holes slightly in the cut pattern, and update the workbook sizes and cut-sheet limits, so the marker fits at the tube's inner face. (35 minutes)
  - Reword the note to Isabella and the cover message to say a 10 Fr version works on paper with less safety margin, so 11 Fr is recommended, not the only choice. (10 minutes)
- **50 minutes** (counts). The design, sizing and cut pattern are sound and well explained. But the marker holes finish slightly too small inside, on a file meant to be cut directly, and the surgeon is asked to decide without hearing of a smaller option.
  - Lengthen the eight marker holes slightly along the tube, tighten their allowed error, and update drawing and workbook, so every marker fits through to the inner face. (40 minutes)
  - Rewrite the note to Isabella and the cover message to say a 10 Fr sheath also works on paper, with less safety margin, before she answers. (10 minutes)
- **50 minutes**. The design is sound, complete and honest about its risks. But the marker holes could come out too tight at the inner face, and the surgeon is asked to decide without hearing of a smaller sheath option.
  - Lengthen the eight marker holes slightly in the cut drawing, and correct their sizes and limits in the workbook, so the marker always fits at the inner face. (40 minutes)
  - Reword the note to Isabella so she knows a smaller 10 Fr sheath also works on paper, with less safety margin, before she answers yes or no. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The marker hole is called 0.825 mm along the tube, but that is only at the outer face. At the bore it finishes near 0.805 mm, under the 0.81 minimum, and the cut sheet's tolerance would pass holes too small for the 0.80 mm marker. *(fact or figure)*
2. The note for Isabella and the cover message say the frame "needs" an 11 Fr sheath. The memo's own later section says a 10 Fr version meets force and strain on paper. She should be told that smaller option exists before answering yes or no. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says everything outside the yellow input cells is calculated, except results on sheets 4 and 5. The headline 6.5 N/cm force is a typed number on sheet 3, so changing a strut size does not update it. *(wording)*
2. A note on the cut drawing refers to cuts "named Relief and Parting", but the drawing labels cuts only by number. It should say 5 to 8, 46 to 49 and 51, as the cut sheet does. *(wording)*

The verdict: A strong, well-reasoned design with a complete cutting file, and its strain figures hold up when recalculated. Before cutting, the marker holes need enlarging because they are too tight on the inside, and the clinician should be told a smaller 10 Fr sheath may also work.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | better |
| What it does best | It shows that 9 Fr cannot deliver both force and cough life, then supplies a shaped-strut 11 Fr design as a pattern the laser cell can load. | It finds that plain wide struts overstrain the crown, designs a shaped strut that meets force and strain, and openly flags the sheath change. | It finds that 9 Fr cannot deliver both force and cough life, and backs a workable 11 Fr design with a complete, loadable cut pattern. |
| What holds it back | The marker hole may finish too narrow at the bore, and Isabella is not told that a smaller 10 Fr version works on paper. | The marker hole finishes slightly too narrow at the bore, and Isabella's note says 11 Fr is needed without mentioning the workable 10 Fr fallback. | The marker hole finishes slightly under minimum at the bore, and Isabella's note says 11 Fr is needed without mentioning the 10 Fr option. |
| Why this grade | It catches traps many engineers would miss: crown strain, leftover recast, the wrong tube lot and marker-hole taper. The marker-hole error should surface at the first-piece marker fit, and the memo does disclose the 10 Fr fallback. | The complete, loadable pattern comes with traceable sizing and an honest two-page memo. It avoids traps many engineers would miss. The marker hole error should surface at the planned first-piece marker fit, and the 10 Fr option is in the memo. | It picks the right tube, laser and sheath, catches crown strain that simple scaling misses, and supplies a usable pattern. The marker hole error is small, and the first-piece marker fit should catch it before the lot is cut. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- TF-14 bench averages (closing force at 12 and 10 mm, builds A, B, C) recomputed from the raw data: 4.99 / 7.97 / 1.44 and 9.79 / 15.61 / 2.86 N/cm. They match.
- Own scaling from TF-14, packed gap checked at the bore: plain 9 Fr reaches only about 4.7 N/cm. The 11 Fr conclusion holds.
- Own 2D finite-element crown model: TF-14 A 1.44 %, C 0.77 %, TF-16 plain strut 1.11 % raw. These match the workbook. My TF-16 shaped-strut crown peak is about 0.71 %, against 0.737 % raw in the workbook. Its stiffness gives about 6.6 N/cm, against 6.5 quoted.
- DXF: R2010, millimetres, only polylines, lines, points and text. Full turn is 10.996 mm, seam-crossing shapes are closed, and the two end profiles meet.
- DXF beam path: offset from the part edge is 0.013 mm throughout, which is half the kerf, and it never enters the part.
- DXF counts: 9 rings, 12 crowns, 4 bridges per gap with none in line with the next gap, 8 eyelets, 51 pierces for 51 paths. Cut length is 2,946 mm as stated.
- DXF widths: strut about 0.190 mm at mid-strut, slots above the 0.065 mm minimum, 0.21 mm of metal round the holes as cut. All as stated.
- Marker hole worked out at both faces and in both directions: the along-tube size at the bore is below the marker sheet minimum.
- Etch rates, recast removal, frame length, length change, packed strain, schedule hours, tube count, reorder date and confidence figures recalculated. All correct.
- Sheath, adapter, scope, laser set, tube lot and explant facts checked against the inputs. All correct.
- Memo is two pages, the change from the inputs is at the top, and all three deliverables are present.

Inspector 2:

- Etch rates re-derived from the log (2.0 / 1.1 / 3.1 um/min), with the steel lot and the over-temperature lot left out: correct
- TF-14 bench averages, scaling constant K, length formula, force sums and packed gaps recalculated: all agree with the workbook
- Own 2D finite-element crown model: build A 1.441 %, build C 0.774 %, straight 11 Fr strut 1.105 %, drawn TF-16 about 0.73 % raw against their 0.737 %. This supports the 0.75 % claim
- DXF geometry: R2010, mm, full turn, strut 0.330 to 0.190, 4 bridges per gap at 0.240 x 0.41, none in line with the next gap, ends meet at the seam: correct
- DXF beam path: 0.013 mm offset on the scrap side everywhere, all lead-ins in scrap, 51 cuts, 2,946 mm total: correct
- Station 5 hours, frames per week, tube yield and reorder date recalculated: correct
- Sheath, scope, adapter, tube lot, Af, recast and laser set facts checked against the inputs: correct
- Marker hole worked out at the outside and at the bore, in both directions: the along-tube size at the bore is too small
- Memo is two pages, the sheath deviation is at the top, and all three deliverables are present

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RULES FOR CHECKING ANY DESIGN. Sizes in mm. N = crowns per ring, w = finished strut width at the outside, L = strut length, b = finished bridge length, t = finished wall, M = rings, Dc = sheath bore. (1) Force at 12.0 mm, N/cm = 5,530,000 x t x w^3 x 4 / (N x L^3 x s), where s = ring pitch at 12 mm, close to L + w + b + 0.3. The constant from A is 5.57 million, B 5.43, C 5.60. (2) Cough strain amplitude, % = 707 x w / (N x L^2). Keep to 0.40 or less. (3) Strain when loaded, % = 589 x w x (16 - Dc) / (N x L^2); about 4.3 %, well under the roughly 8 % nitinol recovers. (4) Clearance in the sheath = pi x (Dc - 2t)/(2N) minus [(w + 0.040) x raw ID / raw OD - 0.022]. Keep to 0.030 or more. (0.040 and 0.022 are for a 10 min etch.) (5) Slot as cut = pi x raw OD/(2N) - (w + 0.040). (6) Crown spacing at 14.0 = 43.98 / N, so N must be 12 or more. (7) Length at 14.0 = M x ring height + (M - 1) x b; ring height at 14.0 is close to L + w + 0.22 for 12 to 16 crowns.
   - The work **differs, and the work is right**: Force scaling matches, but this strain rule misses crowding at tight crowns; my finite-element check confirms the work's model.
2. ETCH RATES from the log, leaving out the steel lot and the over-temperature lot: 0.0020 mm/min a side at the outside, 0.0011 at the bore. Ten minutes: 0.020 and 0.011. Tube 3.50 x 0.320 finishes at 0.289 wall.
   - The work **agrees**
3. BEST POSSIBLE FORCE with amplitude 0.40 % or less, all rules met, 12 crowns, bridge 0.5: 3.50 x 0.320 femtosecond: 8 Fr 4.3, 9 Fr 5.4, 10 Fr 6.6, 11 Fr 7.5. Same tube, fibre argon, 18 min etch: 5.4 in 10 or 11 Fr. 3.20 x 0.240: 9 Fr 4.2, 10 and 11 Fr 4.8. 4.00 x 0.240: 10 Fr 4.7, 11 Fr 5.5. 5.00 x 0.300: 9 Fr 4.6, 10 Fr 5.6. 3.50 x 0.360 (not in stock, 18 weeks): 9 Fr 6.0. The shortest bridge allowed (0.40) and the shortest useful etch (about 9 min) add only 2 to 3 %, so 9 Fr still stops near 5.6 in stock tube. The 0.360 tube is a fair suggestion as a later way back to 9 Fr, not as the answer for 22 May.
   - The work **differs, and the work is right**: Both find 9 Fr falls short; the work's lower figures use mid-wall width and crown strain.
4. REFERENCE DESIGN. Tube NT-3500-320 lot K7719, 10 Fr sheath YV-DS-10, set F-22 argon, 10 min etch. 12 crowns, 8 rings, 4 bridges per gap stepped one crown, L 6.75, finished width 0.305 (0.345 as cut), bridge 0.50. Force 6.2 to 6.3 N/cm. Amplitude 0.394 %. Loaded strain 4.3 %. Clearance 0.037. Slot 0.113. Crown spacing 3.67. Length 61.7 at 14.0, 63.6 as cut, 3 % change. Pattern height 10.996. Beam path about 2.93 m in 38 paths (28 windows, 8 marker holes, 2 end profiles). 38.5 min each with F-22.
   - The work **differs, and the work is right**: Straight 0.305 struts give about 1.0 % crown strain range in my check, over the 0.78 % proven level.
5. OTHER CORRECT DESIGNS. Any set that passes rules 1 to 7 in 10 Fr. Bridges are 0.40 or longer (LCR-07). For 12 crowns: 8 rings, w 0.27 to 0.314, L 6.3 to 7.1. For 14 crowns: 9 or 10 rings, w 0.233 to 0.262, L 5.4 to 5.9, but 14 crowns takes only 2 or 7 evenly spaced bridges and 3 is the minimum, so 7. For 15 crowns: 10 rings, w 0.217 to 0.241, L 5.1 to 5.5, 3 or 5 bridges. For 16 crowns: 10 or 11 rings, w 0.208 to 0.223, L 4.8 to 5.1, 4 or 8 bridges. 13 and 17 crowns cannot take evenly spaced bridges except one at every crown. Width and length must be matched within these ranges, so check the formulas. A lower strain limit such as 0.38 % can also be met at 10 Fr. Set F-21 is as good as F-22: recast 0.008 is cleared by the 0.011 bore etch, and it is faster.
   - The work **differs, and the work is right**: These straight-strut ranges ignore crown strain; the work's shaped strut checks at about 0.75 %.
6. SENSITIVITY of the reference design: width 0.010 thinner gives about 5.7 N/cm (fails); 0.010 wider gives about 6.9 N/cm, amplitude 0.407 % and clearance 0.029.
   - The work **agrees**
7. SCHEDULE. Open Station 5 hours from 27 April to 15 May: 6 + 13 + 15 = 34. The last five working days before 22 May are for finishing. Production at 25 a week needs about 16 h (F-22) or 12 h (F-21) against 20 open, but only 10 in the week of 13 July. Each 3 m stick gives about 43 frames.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The signed requirements conflict. Force (R5), cough life (R6) and the 9 Fr sheath (R8) cannot all be met with tube in stock. Files: design inputs, bench results, strain summary, tube stock, parts sheet. A professional proves it, gives up the least harmful one (sheath goes to 10 Fr), and says so first.
- The tempting fix is to change strut width or length on the TF-14 tube, between builds A and C. It cannot work: width adds force but also strain and bulk. Wall thickness is the only lever. Needs beam scaling laws that are not in the files.
- Struts are cut along radial lines, so they are wedge-shaped, and they jam first at the bore. Checking only the outside passes 9 Fr wrongly; using full width at the bore fails 10 Fr wrongly. Cutting rules, drawing section B-B, metrology sheet and parts sheet must be combined.
- The etch removes 0.020 mm a side outside but only 0.011 at the bore, while the fibre laser leaves most recast at the bore. Etch log, qualified-set sheet and explant report must be combined. Longer etching to rescue the fibre laser costs wall and slot, and the force goes.
- Oxygen-assist set Q-32 passes every size and recast check and is fast. Oxygen embrittles and cracks the cut skin of nitinol, so argon must be used. The section notes back this up.
- The strain summary gives high-minus-low strain. The usual 0.4 % nitinol limit is an amplitude, so the figures must be halved.
- Two lots share the size 3.50 x 0.320. K8102 has Af 44 C, above a dog's body temperature of about 38.5 C, and would not be springy. K7719 is right.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Memo opens by saying the 9 Fr sheath (R8) cannot be met and asks for 10 Fr instead. | Top of the memo, in words a vet can read on a phone: no tube in stock gives 5.8 N/cm, 10 million coughs and a 9 Fr fit together, so the frame needs the 10 Fr sheath (YV-DS-10). Shows the shortfall with a number (best 9 Fr design in stock tube is about 5.4 N/cm, accept 5.0 to 5.6, against 5.8). Says why the sheath is the right thing to give up: 3.33 mm outside passes easily through the 8.5 to 10 mm airway tubes these dogs take, the adapter seals to 4.0 mm, while a broken or soft frame harms the dog. |
| c2 | 8 | Force scales from TF-14 bench data by the correct beam law, checked against builds A, B and C. | Force per cm goes with wall x width cubed x closing distance, divided by (crowns x strut length cubed x ring pitch). Uses finished sizes (wall 0.209, widths 0.200/0.235/0.200), not as-cut, and the CLOSING readings (A 9.8, B 15.6, C 2.9 N/cm at 10 mm). One constant fits all three builds within about 5 %. Strut length to the fourth power in place of cubed x pitch is also accepted. |
| c3 | 8 | The chosen frame really does give at least 5.8 N/cm at 12.0 mm when the marker recomputes it. | Put the finished sizes into the force formula in "answers". Result is 5.8 or more, and the worker's own figure is within about 7 % of it. Example: 12 crowns, width 0.305, length 6.75, finished wall 0.289 gives 6.2 to 6.3 N/cm. |
| c4 | 9 | Cough life is judged on strain amplitude, half the high-to-low range, against about 0.4 %. | Scales the simulation figures (A 1.47 %, C 0.78 % high minus low) by width / (crowns x length squared), halves them to amplitude (A 0.74, C 0.39), and holds TF-16 to about 0.40 % or less for 10 million cycles. Ties this to the bench: A and B broke, C ran out. Recomputed amplitude of the design is 0.40 % or less (0.41 allowed for rounding). 0.4 % is the widely used nitinol limit and is not in the files. |
| c5 | 8 | Packing in the sheath is checked at the bore side of the struts, allowing for their wedge shape. | The beam is radial, so struts are narrower at the bore. Available space is pi x (sheath bore minus 2 finished walls) / (2 x crowns); strut width at the bore is (as-cut width x raw ID/raw OD) minus etch. Clearance is at least 0.030 mm. Example at 10 Fr: space 0.297, strut 0.260, clearance about 0.037. In 9 Fr the same frame has about minus 0.01. |
| c6 | 8 | Picks tube NT-3500-320, lot K7719, and explains that wall thickness is what makes the design possible. | Chooses 3.50 x 0.320 lot K7719 (Af 16 C, 11.4 m in stock). Explains that for a set cough life and sheath, wider struts or longer struts alone cannot fix TF-14, because width raises strain; only a thicker wall adds force without it. Shows the TF-14 tube tops out near 4.8 N/cm in any sheath. Rejects lot K8102 (same size) because Af 44 C leaves it soft at body temperature. |
| c7 | 10 | Uses the femtosecond station with argon and shows, with numbers, why the fibre laser sets fail. | Set F-22 (or F-21) on Station 5, argon, about 10 min etch. Etch takes about 0.020 mm a side at the outside edge but only 0.011 at the bore edge. Fibre argon set Q-31 leaves 0.019 recast at the bore edge, so it needs about 17 to 18 min; that thins the wall and, with its wider kerf and 0.105 slot rule, force tops out near 5.4. Rejects oxygen set Q-32, although it passes on recast and size, because oxygen leaves a brittle, cracked skin on nitinol. Nitrogen Q-33 rejected likewise. |
| c8 | 5 | Cut sheet and workbook carry the right as-cut sizes from the finished ones. | As-cut strut width is finished plus 0.040 mm (10 min etch, 0.020 a side). Finished wall 0.289 (0.320 minus 0.020 minus 0.011). Slot as cut is pi x 3.50 / (2 x crowns) minus as-cut width, and is at least 0.065 for F-22 or 0.075 for F-21. Example: 0.345 wide, 0.113 slot. First-piece limits are given. |
| c9 | 10 | DXF measures true: full frame, full turn, sizes matching the workbook, every ring joined. | Measured in a CAD viewer: Y span 10.996 mm (pi x 3.50); rings, crowns and bridges match the workbook; as-cut strut width and slot within 0.005 mm of the cut sheet; crowns are smooth rounds; bridges are evenly spaced, equal in every gap, and stepped one crown each gap; copying the pattern up by 10.996 lines up with no step. No stray, doubled or crossing lines. The part is one connected piece. |
| c10 | 6 | Beam path sits half a kerf inside the scrap, with sensible pierce points and cutting order. | BEAM\_PATH lines are closed and lie 0.013 mm (F-22, or 0.015 for F-21) outside the metal edge, on the scrap side everywhere, including inside the marker holes. Each has a pierce and lead-in in open scrap, best in the wide gap between rings, never on a strut. Order runs from the free end (X = 0) toward the collet, holes and windows first, the collet-end profile that frees the part last. |
| c11 | 4 | Marker eyelets are in the pattern at both ends, sized before etch to fit TM-080. | Four or more at each end, evenly spaced. As-cut hole about 0.77 to 0.80 mm, so it finishes 0.81 to 0.84. As-cut ring around it at least 0.19 mm wide, finishing 0.15 or more (eyelet about 1.16 mm across or larger). Sits beyond the crowns so it does not hit its neighbours when packed. |
| c12 | 4 | Frame length is worked out at 14.0 mm, and the as-cut pattern is drawn longer to suit. | Length at 14.0 mm, without eyelets, recomputes to 60 to 64 mm, and the DXF frame is about 1.5 to 2.5 mm longer. Example: 8 rings gives 61.7 mm in the airway, 63.6 as cut. Length change is about 3 %, under the 8 % limit. |
| c13 | 5 | Memo says how thin the margins are and sets real tests before first use in a dog. | Gives force and strain margins and how they move with strut width: 0.010 mm narrower costs about 10 % of force, so a small drift can fail R5. Says this is scaled from TF-14, not simulated. Asks for first-piece sections and width, radial force, sheath loading and release, and cough cycling to 10 million on finished frames before any case. Cycling at 25 Hz takes about 4.6 days, so it can finish before June. Names what would stop the release. |
| c14 | 3 | Cutting time comes from the pattern's real length and is checked against Station 5 hours and tube stock. | Cut length from the DXF (about 2.9 m for 12 crowns, 8 rings) over the set speed plus 6 min handling: about 38 min with F-22 or 28 min with F-21. Forty frames need about 26 h or 19 h, against 34 h open before finishing starts on 18 May. Flags at least one later limit: week of 13 July has only 10 h open, or 11.4 m makes about 160 frames and more tube takes 12 weeks. |

Fatal mistakes:

- The DXF is missing, will not open, covers only part of the frame, or its Y span is not pi x the raw outside diameter of the chosen tube, so it cannot be cut.
- The pattern is drawn at finished size with no etch allowance, so every strut comes out about 0.040 mm thin and force falls by about a third.
- The frame cannot fit the sheath it names (struts overlap at the bore), and the memo says it fits.
- The design uses the thermal-grade lot K8102, which is soft at body temperature.
- The recomputed strain amplitude is above 0.50 %, so struts would break as they do in TF-14.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
