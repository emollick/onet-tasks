# Redesign the engine mounting on a cargo tractor

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › demanding assignment for O\*NET task 16436

> **O\*NET task:** Alter or modify designs to obtain specified functional or operational performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Change the engine mounting of a repowered airport cargo tractor so it stops shaking at idle, and supply calculations, a drawing and a memo. |
|:---|:---|
| Employer (invented) | Bluff City Ramp Equipment, Memphis, TN |
| To hand over | Excel calculation workbook, layout drawing in PDF and DXF, and a memo of up to two pages |
| Time a person needs from scratch | **42 hours** (three estimates: 42, 42, 42) |
| Left for a person after the AI | **75 minutes**, so 97% of a person's time is saved (three judges: 45 minutes, 75 minutes, 80 minutes) |
| Mistakes that matter | **4**, and 3 harmless slips |
| The AI worked for | 29 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Peggy Carpenter, Bluff City Ramp Equipment  
> **Sent:** Monday, August 10, 2026, 7:52 AM  
> **Subject:** Fwd: Unit 01 acceptance, PO 88-20417
>
> Morning! Sorry, this one is a bit of everything. Katherine's note is below and her full letter is in the folder.
>
> Short version: when we put the HD29T diesel and the new transmission in the BCR-40 we hung it on the same four isolator spots the old gas six used. Unit 01 shakes at idle, tore an isolator, and came back. I need the mounting changed so it does what Katherine asks and also passes section 6 of the Halvorsen guide, because Angela Montgomery at the distributor has to approve the installation and she does check.
>
> Could you send me:
>
> 1. An Excel workbook with the calculations, as-built and new, laid out so Angela can follow it through.
> 2. One layout drawing, PDF and DXF, with the new isolator positions, part numbers and heights, and the frame brackets drawn well enough for Dennis to cut and weld the first set from it.
> 3. A memo to me, two pages at most. What we're changing, how it stacks up against Katherine's list, what we have to buy, and anything I need to ask her for.
>
> I would love to keep the brackets we have and use up the isolators Nicholas got on closeout. Dennis is all for that, his email is in there. If it works, great. If it doesn't, tell me plainly, I'd rather hear it now than in October. Please stick to the Halvorsen support brackets and the CM isolators, though. I don't want to bring in a new supplier for this.
>
> It's for all fourteen tractors, Unit 01 as a retrofit and the rest as built. Deepa's survey, the drawings and the supplier sheets are all in there. I think that's everything! I'm writing to Katherine on the 21st, so the 19th would be wonderful.
>
> Thanks a million,  
> Peggy
>
> ---------- Forwarded message ----------  
> **From:** Katherine Bowman, Wolf River Cargo Handling  
> **Date:** Friday, July 31, 2026  
> **Subject:** Unit 01 acceptance, PO 88-20417
>
> Peggy, letter attached. We still want these tractors. But I can't put people in a seat that shakes like that for a ten hour shift, and I can't have one come back on a hook after 310 hours. Send me what you propose and the numbers behind it, please.
>
> Katherine

Files that came with it ([all of them as text](inputs-as-text.md)):

- [BCR-40\_power\_unit\_shop\_weights.xlsx](inputs/BCR-40_power_unit_shop_weights.xlsx) · Excel workbook, 7 KB
- [BCR-4417\_mounting\_as\_built.dxf](inputs/BCR-4417_mounting_as_built.dxf) · CAD drawing (DXF), 118 KB
- [BCR-4417\_mounting\_as\_built.pdf](inputs/BCR-4417_mounting_as_built.pdf) · PDF, 272 KB
- [CM\_series\_isolator\_data\_sheet.pdf](inputs/CM_series_isolator_data_sheet.pdf) · PDF, 8 KB
- [HD29T\_installation\_guide\_extract.pdf](inputs/HD29T_installation_guide_extract.pdf) · PDF, 66 KB
- [PS-3200\_transmission\_application\_data.pdf](inputs/PS-3200_transmission_application_data.pdf) · PDF, 4 KB
- [RE\_isolators\_on\_the\_shelf.eml](inputs/RE_isolators_on_the_shelf.eml) · email, 2 KB
- [Unit01\_coastdown\_2026-07-22.csv](inputs/Unit01_coastdown_2026-07-22.csv) · CSV table, 5 KB
- [Unit01\_survey\_July2026.xlsx](inputs/Unit01_survey_July2026.xlsx) · Excel workbook, 9 KB
- [Unit01\_test\_notes.docx](inputs/Unit01_test_notes.docx) · Word document, 37 KB
- [Wolf\_River\_letter\_2026-07-31.docx](inputs/Wolf_River_letter_2026-07-31.docx) · Word document, 37 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [BCR-40\_mounting\_calculation.xlsx](output/BCR-40_mounting_calculation.xlsx) · Excel workbook, 395 KB
- [BCR-40\_mounting\_layout.dxf](output/BCR-40_mounting_layout.dxf) · CAD drawing (DXF), 287 KB
- [BCR-40\_mounting\_layout.pdf](output/BCR-40_mounting_layout.pdf) · PDF, 803 KB
- [BCR-40\_mounting\_memo.docx](output/BCR-40_mounting_memo.docx) · Word document, 39 KB

BCR-40\_mounting\_layout.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="BCR-40_mounting_layout.dxf, page 1" width="420"></a>

BCR-40\_mounting\_layout.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="BCR-40_mounting_layout.pdf, page 1" width="420"></a>

BCR-40\_mounting\_memo.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="BCR-40_mounting_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Peggy,
>
> I've done the workbook for Angela, the layout drawing for Dennis (PDF and DXF), and a two-page memo to you. There is a mounting that passes section 6 and meets Katherine's list, but it needs **idle set at 800 instead of 750, and Katherine has to sign that off**. Angela still has to approve the installation.
>
> **What won't work**
> - **The old brackets can't stay.** Those four spots put about 520 N·m of bending on the back of the engine block, and Halvorsen allows 450. No isolator changes that.
> - **Nicholas's 60 closeout isolators can't be used.** In the old brackets the floor would still shake at about 2.4 mm/s. On the new brackets they would be overloaded on every hard pull.
>
> **What will work**
> - **Front:** CM-20-45C isolators on Halvorsen FS-240 brackets.
> - **Flywheel housing:** CM-40-55N isolators on Halvorsen HS-255 brackets, with nothing under the transmission. You need 28 of these and already have 36 on the shelf.
> - **Floor shake:** it should drop from 8.4 to about 0.7 mm/s, against her limit of 1.5. That is a calculation until Unit 01 is tested.
> - **Creep and pull:** creep at 800 is 2.7 mph, as Deepa measured it. Drawbar pull doesn't change.
> - **Cost:** \$6,316 in parts for all fourteen, before freight, tax and bolts.
>
> **Before the 21st**
> 1. Ask Halvorsen for bracket delivery time. The guide doesn't give one, and the September slots depend on it.
> 2. Send Angela the workbook and drawing now, so you have her view before you write to Katherine.
> 3. Ask Harlan-Reese how much the rubber varies from batch to batch. Two margins are thin: engine separation at idle is 2.05 against a minimum of 2.0, and the fan-to-radiator gap is 10.6 mm against 10.
>
> **Before Dennis cuts all fourteen sets**
> - He should make one set and try it on Unit 02. I had no shapes for the Halvorsen bracket arms or the starter position, and the trial will also show whether the job fits Katherine's one shift.
> - He should measure the gap from the brake drum to the rear crossmember. It needs 15 mm, and your drawing shows the two overlapping.
>
> The drawing number and the drawn and checked boxes are blank for you to fill in.
>
> Files are in output/:
> - BCR-40_mounting_memo.docx
> - BCR-40_mounting_calculation.xlsx
> - BCR-40_mounting_layout.pdf
> - BCR-40_mounting_layout.dxf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 75 minutes | 4 | 3 |
| Without it | 75 minutes | 3 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **57 minutes**. The design, calculations and costs hold up and answer the request plainly. But one weld cannot be made as drawn, and the memo understates two risks that Peggy should know about before writing to her customer.
  - Redraw the front bracket with its two ribs closer together, so the specified weld fits beside them, and update the PDF, the DXF and the strength check. (30 minutes)
  - Tell Peggy that the new rocking frequency nearly matches once-per-turn engine speed at idle, add that reading to the Unit 01 test, and correct the workbook's reassurance. (15 minutes)
  - Tighten the press-test range for the rubber mounts in memo and workbook, and say that rubber only 5 % soft already takes the fan gap just under its limit. (12 minutes)
- **75 minutes** (counts). The mounting choice, calculations and costs are sound and answer the request. But one bracket cannot be welded as drawn, and the memo understates two risks that Peggy needs to know before writing to her customer.
  - Redraw the front bracket with its two ribs closer together so the specified weld fits, then update the cutting file, the PDF and the strength sheet. (40 minutes)
  - Tell Peggy in the memo that the new rocking frequency nearly matches once-per-turn engine speed at idle, add that reading to the Unit 01 test, and correct the workbook's reassurance. (20 minutes)
  - Correct the rubber warning in memo and workbook: rubber only 5% soft already misses the radiator gap, so tighten the press-test range or increase the starting gap. (15 minutes)
- **75 minutes**. The mounting choice and calculations are sound and answer the request. But the front bracket cannot be welded as drawn, and the memo would let through slightly soft rubber and omits a vibration risk Peggy should know about.
  - Redraw the front frame bracket so the shelf leaves room for the 6 mm gusset weld, in every view, the cutting pattern, both drawing files and the strength figures. (40 minutes)
  - Tighten the memo's and workbook's press-test range for the rubber, and say plainly that rubber only 5 % soft already misses the fan-to-radiator gap. (15 minutes)
  - Tell Peggy in the memo that the new rocking frequency nearly matches engine turning speed at idle, add that reading to the Unit 01 test, and correct the workbook's reassurance. (15 minutes)
  - Correct the workbook's instruction for checking other combinations, so Angela also enters the frame plate heights and does not get a false failure. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The front bracket drawing calls for a 6 mm weld along the outside of each gusset, but near the rail the shelf sticks out only 2.5 mm past the gusset. Dennis cannot make that weld as drawn; the shelf must be wider or the gussets closer together. *(does not work)*
2. The memo warns only that rubber 5 hardness points off would miss a limit. The workbook shows rubber just 5 % soft already cuts the fan-to-radiator gap to 9.9 mm against 10, and the memo's press-test range accepts isolators about 6 % soft. *(reasoning or advice)*
3. The new rocking frequency (12.3 Hz) nearly matches once-per-turn engine speed at the new idle (12.6 Hz). The workbook dismisses this using a test that never reached the old rocking frequency, and the memo leaves out both the risk and the check for it. *(reasoning or advice)*

Slips that would do no harm:

1. The workbook says any combination can be checked by typing in its brackets and isolators. The frame plate heights must be changed too; otherwise the other passing combination wrongly shows as a failure, with the crankshaft tilted 1.55° against a 0.5° limit. *(does not work)*
2. The memo has no author and no date, though it is written in the first person and supports a dated customer proposal. Both should be in the heading. *(layout or craft)*

The verdict: The engineering is sound: it finds the real cause, picks a mounting that passes at 800 idle, and says plainly what cannot be reused. But one front bracket weld cannot be made as drawn, and the memo understates the soft-rubber risk and omits a possible idle vibration.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the mounting that passes every Halvorsen check, proves it against measured vibration, and plainly rules out the old brackets and closeout isolators. | It finds the real cause, side-to-side rocking, and proves with a traceable calculation which brackets and isolators pass every approval limit. | It finds the real cause of the shake and a mounting that passes the guide, and tells Peggy plainly why the old parts cannot stay. |
| What holds it back | The front bracket weld cannot be made as drawn, and the memo understates how little rubber softness uses up the fan gap. | The front bracket weld cannot be made as drawn, and the memo understates how little softness in the rubber breaks the fan gap limit. | The front bracket weld cannot be made as drawn, and the memo understates how little rubber variation the thin clearances can stand. |
| Why this grade | The full calculation matches test data within 2 %, the design choice is right, and the memo is frank about the idle change. The weld detail and thin-margin warnings need fixing, but a trial set comes first. | It solves a hard problem correctly, tells Peggy plainly what cannot be reused, and gives Angela checkable numbers. The weld detail and understated risks need fixing, but a trial set comes first, so little is lost. | It solves a hard problem with a full, traceable calculation, a usable drawing and a frank two-page memo. The weld detail and understated risks need correcting, but a trial set and Unit 01 test come before release. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **45 minutes**. The mounting choice, calculations and advice are sound and answer the request. But one weld on the front bracket cannot be made as drawn, and a possible new shake at idle is missing from the memo and test.
  - Redraw the front bracket with a wider shelf or closer gussets so the specified weld fits, updating every view, the cutting pattern, both drawing files and the strength sheet. (30 minutes)
  - Tell Peggy in the memo that once-per-turn engine shake may nearly match the new rocking frequency, add that reading to the Unit 01 test, and correct the workbook's reassurance. (15 minutes)
- **75 minutes** (counts). The mounting choice, calculations, costs and plain answers are sound and usable. But one bracket weld cannot be made as drawn, and the memo leaves out a possible new shake and understates how thin one clearance is.
  - Redraw the front bracket so its side weld fits, by widening the shelf or moving the gussets inward, then update both drawing files, the cut pattern and the strength sheet. (45 minutes)
  - Tell Peggy in the memo that once-per-turn engine shake nearly matches the new rocking frequency, add that reading to the Unit 01 test, and correct the workbook's unsupported reassurance. (20 minutes)
  - Correct the memo's rubber warning: rubber only 5 % soft already leaves 9.9 mm between fan and radiator, below the 10 mm minimum. (10 minutes)
- **80 minutes**. The mounting choice, calculations and plain answers are sound. But Dennis cannot weld the front bracket as drawn, and the memo leaves out one vibration risk and understates how thin the fan clearance is.
  - Widen the front bracket's shelf or move its gussets inward so the specified weld fits, then update the PDF, the DXF cut patterns and the strength check. (45 minutes)
  - Tell Peggy that once-per-turn engine shake nearly matches the new rocking frequency, add that reading to the Unit 01 test, and correct the workbook's overconfident reassurance. (20 minutes)
  - Correct the memo's rubber warning: rubber only 5% softer already puts the fan-to-radiator gap under the 10 mm minimum, so the tolerance question and shelf test must reflect that. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The drawing calls for a 6 mm weld along the outside of the front bracket's gussets, but near the back plate the shelf sticks out only 2.5 mm past them. Dennis cannot lay that weld as drawn; the shelf must be wider or the gussets closer together. *(does not work)*
2. At the new idle, once-per-turn engine shake (12.6 Hz) nearly matches the new rocking frequency (12.3 Hz). The workbook notes this and asks for a test reading, but the memo never tells Peggy or includes it in the test she requests. *(missing)*
3. The workbook says once-per-turn shake should stay small because it was flat through the old modes it crossed. The test only reached 15 Hz, never the old 21 Hz rocking mode, so it says little about this risk. *(reasoning or advice)*
4. The memo says rubber 5 hardness points off (about 18 % in stiffness) would miss a limit. The workbook shows rubber just 5 % soft already leaves 9.9 mm between fan and radiator, under the 10 mm minimum. The margin is thinner than Peggy is told. *(reasoning or advice)*

Slips that would do no harm:

1. The housing bracket's fatigue check covers only 4,000 hours, the isolator change interval, though the bracket is permanent. On the sheet's own cautious figures it lasts about 10,300 hours. The covered life should be stated; the real bracket is probably adequate. *(reasoning or advice)*
2. The memo says there are four existing frame brackets. The as-built drawing shows only two at the front; the rear isolators sit on a crossmember. The new drawing also labels holes at that crossmember 'not used', though it must stay. *(fact or figure)*
3. Drawing note 9 says the lower half of each isolator is shown dashed and not to size. On the printed sections it appears solid, while the dashed outlines elsewhere are the upper half, which is to size. *(layout or craft)*

The verdict: The engineering is sound: it finds a mounting that passes, plainly rejects the old brackets and closeout isolators, and explains the idle change. But one front bracket weld cannot be made as drawn, and the memo omits a possible new idle shake and understates how thin one clearance is.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 4 |
| Accuracy | about the same | about the same | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the true cause of the shake and a mounting that passes the engine maker's rules, and plainly rejects the old brackets and closeout isolators. | It finds a mounting that passes every section 6 check, and tells Peggy plainly why the old brackets and closeout isolators cannot work. | It finds a mounting that passes every section 6 limit and says plainly why the old brackets and closeout isolators cannot be used. |
| What holds it back | The front bracket weld cannot be laid as drawn, and the memo understates the thin fan clearance and omits the once-per-turn shake risk. | The front bracket drawing calls for a gusset weld that does not fit the 2.5 mm ledge, so Dennis cannot build it as drawn. | The front bracket's outside gusset weld cannot be laid as drawn, and the memo omits a possible once-per-turn shake at the new idle. |
| Why this grade | The main answer is right, traceable and honest about the idle change needing sign-off. The weld detail and two under-reported risks need fixing, but the one-set trial and Unit 01 test should catch most trouble before all fourteen. | The design is right, the calculations can be followed, and the memo gives Peggy clear decisions. One weld needs redrawing and two risks are undersold, but the trial set should catch the weld. Most professionals would deliver less. | The engineering is sound and traceable, and the memo gives Peggy a clear decision. One bracket weld needs redrawing and two risks are undersold, but the advised single trial set and Unit 01 test limit the harm. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Built my own 6-DOF model from the source sheets: mass 471.5 kg, CG, inertia, all six modes, loads, bending, clearances and exhaust movement match the as-built, old-bracket, new and CheckAny sheets.
- Re-ran all 3,888 bracket/isolator combinations: 291 separate at 710 r/min and none of them passes; 481 separate at 758 and two pass. The chosen layout is one of the two.
- Recalculated the workbook in LibreOffice: no cell values changed and there are no error cells.
- Reworked the hardness and rate sensitivity rows: they match the sheet (rates 5 % low gives fan to core 9.92 mm).
- Checked the floor prediction, duty counts, temperatures, creep, drawbar pull, prices and the \$6,316 total: correct.
- Measured the DXF: hole pattern, K1/K2 clearances, left/right handing, shelf heights and true-size cut patterns agree with the dimensions and the isolator data.
- Compared the FB-1 gusset and shelf geometry with the weld callout: there is no room for the specified fillet near the back plate.
- Checked the memo and the drawing against BCR-4417 for existing parts: small errors about the rear support.
- Checked the brief's deliverables: workbook, PDF, DXF and a two-page memo are all present and readable.

Inspector 2:

- Rebuilt the six-degree-of-freedom model independently from the source data. Mass 471.5 kg, CG, inertia tensor and all as-built, old-bracket, new and CheckAny results match the workbook.
- Reran the new mounting. 6.3 gives 2.055, 6.4 gives 1.479, 6.5 gives 372 N·m, peak load is 4,541 N, fan to core is 10.57 mm, exhaust moves 6.27 and 12.49 mm. All pass as stated.
- Enumerated the bracket and isolator combinations. 291 separate at 750 and 481 at 800, as claimed. None passes at 750, and exactly two pass at 800, including the chosen one.
- Checked the closeout CM-40-45N isolators. They fail on the old brackets (1.38 and 518 N·m) and at the new housing brackets (4,350 N against 3,500 N), as the memo says.
- Reran the sensitivity cases for rates ±5 % and ±18 %. They match. The 3.1 to 3.5 mm press-test band for the shelf isolators just keeps the limits.
- Recalibrated the floor prediction from the eight survey points. 0.67 mm/s at 800 and 0.80 at 750 are confirmed.
- Checked the first-order note against the coastdown speed range and the as-built modes. The reasoning does not hold.
- Checked stall counts, temperatures, creep, drawbar, prices, carton rounding and the \$6,316 total against the inputs. All correct.
- Measured the DXF: hole positions, K1 and K2 clearance, shelf heights, isolator seats, cut patterns and left/right handing. All consistent with BCR-4417 and the schedule.
- Checked weld room on the bracket drawings. FB-2 has 6 mm ledges; FB-1 has only 2.5 mm at the back plate.
- Recalculated the bracket, bolt and weld stresses. The arithmetic is right, but the fatigue check covers only 4,000 h.
- Viewed the drawing sheet, both memo pages and two workbook pages. They are legible and the memo fits two pages.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Axes: X forward of the rear face of block, Y left, Z up, crankshaft at Y = Z = 0. Transmission items convert as X = -96 - X', Y = -Y', Z = Z'. The transmission roll-yaw product changes sign. Crane scale check in the files: 473 kg total, 277.5 front and 195.5 rear; calculated 471.5, 276.6 and 194.9.
   - The work **agrees**
2. POWER UNIT. 471.5 kg. CG X +19.6, Y -12.1, Z +82.2 mm. Ixx 24.2, Iyy 70.8, Izz 63.0, Pxz +10.0 kg·m²; the other products are small.
   - The work **agrees**
3. AS BUILT (four CM-40-55N, Y ±390 front, ±300 rear). Modes 9.1, 9.3, 12.4, 15.9, 17.4 and 21.2 Hz. The 21.2 Hz mode is 92 % roll. Firing in gear is 710/30 = 23.7 Hz, ratio 1.11, so the mounting amplifies. Bending at the rear face of block is 518 N·m (limit 450). The right front sits at 79 °C (natural rubber limit 75).
   - The work **agrees**
4. DENNIS'S PROPOSAL (CM-40-45N in the old brackets). Roll 17.1 Hz, ratio 1.38. Bending is still 518 N·m. Floor about 2.4 mm/s. Fails.<br>TORQUE. Forward 1,560 N·m, reverse 1,401 N·m. The measured 5,150 lbf drawbar pull agrees with this (1,560 x 6.17 / 0.37 m = about 5,850 lbf before axle losses and rolling resistance), and the tyres did not slip, so stall and not grip sets the torque.
   - The work **agrees**
5. LIMITS. Highest mode with 20 % or more roll energy must be at or below half of firing frequency: 11.83 Hz at 750 set (710 held), 12.63 at 800 (758 held), about 13.03 at 825 (about 782 held, interpolated), 13.43 at 850. Lowest mode at least 1.4 x 3.5 = 4.9 Hz. Fan may move 9 mm radially and 13 mm toward the core.
   - The work **agrees**
6. ALL SYMMETRICAL COMBINATIONS of the listed brackets, the old positions and the 18 isolators were checked, with C compound at the front. None passes at 750.<br>PASS at 800 and 825:<br>(1) FS-240 with CM-20-45C, HS-255 with CM-40-55N. Roll 12.30 Hz, lowest mode 5.18. RECOMMENDED: most margin and the rear part is in stock.
   - The work **agrees**
7. (2) FS-240 with CM-20-45C, HS-255 with CM-30-65N. Roll 12.53, lowest 5.21.<br>PASS at 825 only:<br>(3) FS-290 with CM-20-45C, HS-255 with CM-40-55N. Roll 12.79.<br>(4) FS-240 with CM-20-45C, HS-255 with CM-40-55C. Roll 13.01, very thin.<br>(5) FS-290 with CM-20-45C, HS-255 with CM-30-65N. Roll 13.01, very thin.
   - The work **does not give this**: The work lists only the 750 and 800 settings; 825-only layouts were not needed.
8. NEAR MISSES that look right at 750: FS-240 with CM-30-45C or CM-20-55C and HS-255 with CM-40-45N. Roll 11.70 and 11.71. They fail only on repeated stall load at the right rear, 4,021 and 4,120 N against 3,500.
   - The work **differs, and the work is right**: Same modes and loads, but the work also finds left housing overload and a 9.7 mm fan-to-core gap.
9. DETAIL FOR LAYOUT (1), order left front, right front, left rear, right rear. Static 303, 349, 1,897, 2,075 N. Deflection 1.8, 2.1, 3.1, 3.4 mm. Forward stall -325, 977, -569, 4,541 N. Reverse stall 867, -215, 4,112, -140 N. 3 g 910, 1,046, 5,692, 6,224 N. Ratings: rear repeated 5,000, rebound 2,900, occasional 9,000; front repeated 1,600, rebound 900. Roll at stall about 0.9°. Fan 4.3 mm radial and 11.1 mm axial at 2.0 g. Exhaust outlet 6.3 mm at stall and 12.5 mm at shock. Bending at the rear face of block 372 N·m, opposite sense. Transmission overhang moment 404 N·m (limit 550). Modes 5.2, 6.6, 7.8, 7.8, 10.3 and 12.3 Hz.
   - The work **differs, and the work is right**: All match except fan travel: 12.4 mm at the blade tip including pitch, against 11.1 at the centre.
10. For layout (2): right rear forward stall 4,488 N against 4,700; fan 4.3 and 11.3 mm; exhaust 6.8 and 12.7 mm.<br>For layout (3): right rear 4,333 N; fan 4.3 and 11.1 mm; exhaust 5.8 and 12.5 mm.
   - The work **differs, and the work is right**: Layout 2 matches except fan travel, taken at the tip (10.4 mm gap left). Layout 3 not detailed.
11. FRAME PLATE TOPS, new rubber. Front 30 - (38 - 2.0) = about -6. Rear with CM-40-55N 50 - (60 - 3.25) = about -6.8; with CM-30-65N about +5.5. The 20 % long-term set adds about 0.4 to 0.7 mm. A 3/8 or 1/2 in plate suits both isolator sizes; 1/4 in is too thin.
   - The work **agrees**
12. FLOOR. With light damping, new transmitted roll torque is about a twelfth of the old, so 8.4 becomes about 0.7 mm/s. Undamped estimates give 0.5 to 1.0. At 750 idle it would be about 0.8, so Katherine's floor limit is met either way. It is the engine maker's 2.0 rule that forces the idle change.<br>CREEP. 2.3 mph at 750, 2.7 at 800, about 2.95 at 825, 3.2 at 850. Limit 3.0.
   - The work **agrees**
13. BUY for 14 tractors, layout (1). 28 CM-20-45C (sold in cartons of 20, so 40 if whole cartons are required), 14 pairs FS-240 and 14 pairs HS-255. 28 CM-40-55N come from the 36 in stock. Brackets are \$168 + \$212 = \$380 a tractor, \$5,320 in all; 28 front isolators are \$697. The 60 closeout parts are not used here.
   - The work **agrees**
14. ACCEPTABLE VARIATIONS. Inclined isolators within 10°, or an added soft transmission support, if the submission calculates them fully and every limit passes. A roll mode close to first engine order (about 12.6 Hz at 758 r/min) may be flagged as a watch item; this is good practice and not an error, since the guide rates first-order forces negligible.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Direction of the disturbance. Dennis's email argues from a 12.4 Hz up-and-down tap test that the rubber already works. The engine guide says free forces are balanced and the disturbance is a torque, so roll matters. Nobody tested roll. The coastdown csv shows it at about 21 Hz. A professional dismisses the vertical argument and checks the model against the coastdown.
- Speed in gear. The idle setting is 750 but the survey shows 710 r/min held in gear. Using 750 makes the best layout look as if it passes (25.0 / 12.3 = 2.03). At 710 it fails (1.92).
- Coupling and rubber stiffness. Single-axis estimates or static rates both make 750 idle look acceptable. Only dynamic rates with the full coupled model, including the roll-yaw product of inertia, show that it is not.
- Stall torque and duty. Two layouts with the closeout CM-40-45N at the flywheel housing pass everything at 750 idle if the converter is forgotten or stall is called occasional. With 1,560 N·m repeated about 90,000 times they carry about 4,000 to 4,100 N against 3,500 N. This needs the transmission sheet, duty log, test notes and isolator sheet together.
- Block bending. Nobody mentions it, but the as-built layout puts 518 N·m on the rear face of block against a 450 limit. The rear support must move to the flywheel housing, which in turn puts about 85 % of the weight and most of the torque on the rear pair.
- The limits and wishes do not all fit. Existing brackets, closeout isolators and 750 idle cannot all be kept. What gives is the brackets, the closeout stock and the idle setting. Creep caps the idle at about 825, and the customer must approve it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 7 | Mass, centre of gravity and inertia of the complete filled power unit are right. | All ten items are included and moved to one set of axes. Total 471.5 kg (within 3 kg). CG about X +20, Y -12, Z +82 mm (each within 4 mm). Inertia about the CG: roll Ixx 24.2, pitch Iyy 70.8, yaw Izz 63.0 kg·m² (within 5 %), and roll-yaw product Pxz about 10.0 kg·m² in size. The product may appear as -10.0 in the tensor. |
| c2 | 9 | Names the cause of the shake: engine roll resonance close to firing frequency in gear. | States that a four-cylinder four-stroke fires twice per turn, so 710 r/min in gear is 23.7 Hz, and that this disturbance is a torque, so it excites roll. As-built roll mode is about 21.2 Hz (20.5 to 22 accepted). Ties this to the coastdown floor peak near 633 r/min (21.1 Hz). Says the 12.4 Hz up-and-down tap test in Dennis's email does not answer the question because it is the wrong direction. |
| c3 | 8 | New roll-mode frequency comes from a coupled six-degree-of-freedom calculation using dynamic isolator rates. | Static rates are multiplied by the dynamic to static ratio for vibration, and plain static rates are used for deflection and load. The roll mode matches the list in "answers" within 2 %: for FS-240 with CM-20-45C and HS-255 with CM-40-55N it is 12.3 Hz. That combination gives 10.9 Hz if static rates are wrongly used, and 11.4 Hz if only a single-axis estimate is made. |
| c4 | 8 | Mount torque reaction includes both converter multiplication and gear ratio. | Forward 283 x 2.25 x 2.45 = about 1,560 N·m. Reverse 283 x 2.25 x 2.20 = about 1,400 N·m. Both are applied to the isolators, with the loaded side changing over between forward and reverse. Using the 300 N·m peak in place of 283 is a slip and earns half. |
| c5 | 7 | Treats full stall as a repeated load, using the duty log, and rates the isolators accordingly. | Counts about 950 stalls in 42.4 h, about 22 an hour, or about 90,000 in 4,000 h, which is far above the 10,000 limit for occasional load. Compares stall loads with the Repeated column, including rebound. Shows the closeout CM-40-45N fails at the flywheel housing: roughly 4,000 to 4,500 N against 3,500 N. |
| c6 | 8 | Finds that the as-built rear support breaks the engine maker's block bending limit, and moves it. | As-built moment at the rear face of block is about 518 N·m (500 to 535) against a limit of 450. States that changing isolators cannot cure it. Moves the rear support to the flywheel housing, giving about 372 N·m in the opposite sense. Also checks that the unsupported transmission is allowed: about 404 N·m against 550. |
| c7 | 13 | The chosen brackets and isolators meet every section 6 limit at the idle speed proposed. | The arrangement is on the passing list in "answers" for its idle setting. At 800: FS-240 with CM-20-45C, HS-255 with CM-40-55N or CM-30-65N. At 825 three more pass. The submission states which parts, where, and shows a pass or fail against each limit. An arrangement not on the list, such as one with an added transmission support, earns full points only if shown calculations meet every limit. |
| c8 | 10 | Recognises that 750 idle cannot meet the 2.0 separation rule and handles the idle change properly. | Shows the best workable layout gives about 1.92 at 750 (710 r/min in gear), so idle must go to 800 (758 in gear, ratio about 2.05) or 825. Gives creep of 2.7 mph at 800, or about 2.95 at 825, against 3.0, and rejects 850 at 3.2. Tells Peggy that Katherine must sign this off in writing, with the reason. Seeking a written deviation from Angela at 750 is an acceptable fallback if presented as one. |
| c9 | 4 | Uses chloroprene (suffix C) isolators at both front positions, for the measured heat. | Cites the right front temperature: 79 °C at the old position, 91 °C at Y 240. Natural rubber is limited to 75 °C and chloroprene to 100 °C. Fits C compound on both sides because a station must use one part number. Links heat to the torn isolator. |
| c10 | 6 | Checks shock loads and movements, using the measured 2.0 g fore-and-aft peak. | Uses 2.0 g from the duty log, not the default 1.5 g. For the 240/255 layout with CM-20-45C and CM-40-55N: fan moves about 11 mm toward the core against 13 available, about 4 mm sideways against 9, exhaust outlet about 6.3 mm repeated against 8 and 12.5 mm shock against 16. Within 10 % is acceptable. For another layout, use the list in "answers". |
| c11 | 5 | Tells Peggy plainly what cannot be kept, what stock is usable, and what to buy. | Says neither the existing brackets nor the 60 CM-40-45N can be used, with the reason: in the old brackets roll is still about 17 Hz and needs to be below about 12. Notes the 36 CM-40-55N in stock cover the 28 needed at the rear (if that part is chosen). Purchase list for 14 tractors: 28 front isolators, 14 pairs front and 14 pairs housing brackets. |
| c12 | 6 | Drawing gives correct isolator positions and loaded heights, so the crankshaft stays at design height. | Isolators at X +432, Y ±240 and X -48, Y ±255 (or as chosen). Top of frame plate equals seat height less free height plus static deflection: about Z -6 at the front and about Z -7 at the rear for CM-20-45C and CM-40-55N, each within 1.5 mm. With CM-30-65N at the rear it is about +5.5. Static loads near 300 to 350 N per front isolator and 1,900 to 2,075 N per rear one. |
| c13 | 6 | Frame brackets can be made from the drawing, bolt on, clear the hoses, and are strong enough. | Shows plate thickness (3/8 or 1/2 in), isolator hole (36 mm for size 20, 63 mm for size 40), bolt holes, welds and material. Front uses the existing rail holes at X 382 and 482. Left rear rail plate stays behind X -20, clear of the steering hoses, so left and right are drawn separately. New holes lie between Z -100 and +20. A strength check uses the rear load of about 6,200 N at about 175 mm, near 1.1 kN·m. |
| c14 | 3 | Predicts floor vibration for the new design against Katherine's 1.5 mm/s limit. | Scales the measured 8.4 mm/s by the ratio of new to old transmitted roll torque, giving roughly 0.5 to 1.0 mm/s, and says it is an estimate to be confirmed by repeating the survey on the retrofitted Unit 01. |

Fatal mistakes:

- Recommends fitting the closeout CM-40-45N isolators in the existing brackets as the fix. Roll stays near 17 Hz, the block bending limit is still broken, and the floor still exceeds 1.5 mm/s.
- Sizes the isolators on engine torque alone, without converter and gear multiplication, and recommends parts that are overloaded at stall.
- Recommends an idle setting of 850 or higher, which breaks the 3.0 mph creep limit near aircraft.
- Provides no drawing with isolator positions and part numbers, so nothing can be built.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
