# Design the TC-2 tank-climbing crawler platform

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › everyday assignment for O\*NET task 16530

> **O\*NET task:** Design robotic systems, such as automatic vehicle control, autonomous vehicles, advanced displays, advanced sensing, robotic platforms, computer vision, or telematics systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Select the wheels, motors, power feed and layout for a magnetic tank-inspection crawler, and produce the calculation workbook and general arrangement drawing. |
|:---|:---|
| Employer (invented) | Beartooth Industrial Inspection, Inc., Billings, MT |
| To hand over | Excel design calculation workbook and one-sheet general arrangement drawing (DXF and PDF) |
| Time a person needs from scratch | **28 hours** (three estimates: 28, 28, 36) |
| Left for a person after the AI | **25 minutes**, so 98.5% of a person's time is saved (three judges: 20 minutes, 25 minutes, 30 minutes) |
| Mistakes that matter | **2**, and 4 harmless slips |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work Order RB-2026-014**
>
> | | |
> |---|---|
> | **Opened** | Monday, January 12, 2026 |
> | **Requested by** | Diana Novak, Robotics Manager (diana.novak@beartoothinspection.com) |
> | **Assigned to** | Robotics Engineer, Robotics Group, Billings |
> | **Project** | TC-2 Tank Shell Crawler |
> | **Priority** | Normal |
> | **Due** | Friday, January 23, 2026 |
>
> **Subject: TC-2 platform design, drive, adhesion, power feed and chassis arrangement**
>
> Please complete the platform design for the TC-2 crawler in accordance with DR-TC2-001 Rev B. The crawler must be suitable for every tank assigned to it in the 2026 shell UT program. Field work begins on April 20.
>
> The design is to establish the magnetic wheels, gearmotors, motor drives, tether, power supply, wheelbase, track and general chassis arrangement.
>
> Please submit the following:
>
> 1. **Design calculation workbook (.xlsx).** It is to cover the load cases, the tank-by-tank adhesion check, the power feed, the mass and center of gravity, and the selected components with quantities, prices and lead times. Formulas are to remain live so that the figures can be updated when the frame is detailed.
> 2. **General arrangement drawing, TC2-1000 Rev A (.dxf and .pdf).** One sheet, on our B-size sheet, with plan, side and end views, principal dimensions and a parts list.
>
> Zachary Valdez will detail the frame from the drawing. Hannah Bishop will place the orders on February 2 from the component list in the workbook. Both will work directly from what you submit.
>
> **Attachments**
>
> - DR-TC2-001_RevB_Design_Requirements.docx
> - 2026_Tank_Shell_UT_Program_R3.xlsx
> - TC-2_Component_Quotes_2026-01-09.xlsx
> - Fluxline_MW_Series_Data_Sheet.pdf
> - SH210-ICD-01_RevC.dxf and .pdf (scan head interface)
> - TC-1_Season_Review_Memo_2025-11-18.docx
> - BII_B-size_sheet_mm.dxf (blank drawing sheet)
>
> Leave the Checked, Safety and Approved blocks on the drawing blank. Those signatures will be obtained at the design review.
>
> Diana Novak  
> Robotics Manager  
> Beartooth Industrial Inspection, Inc.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [2026\_Tank\_Shell\_UT\_Program\_R3.xlsx](inputs/2026_Tank_Shell_UT_Program_R3.xlsx) · Excel workbook, 8 KB
- [BII\_B-size\_sheet\_mm.dxf](inputs/BII_B-size_sheet_mm.dxf) · CAD drawing (DXF), 65 KB
- [DR-TC2-001\_RevB\_Design\_Requirements.docx](inputs/DR-TC2-001_RevB_Design_Requirements.docx) · Word document, 40 KB
- [Fluxline\_MW\_Series\_Data\_Sheet.pdf](inputs/Fluxline_MW_Series_Data_Sheet.pdf) · PDF, 7 KB
- [SH210-ICD-01\_RevC.dxf](inputs/SH210-ICD-01_RevC.dxf) · CAD drawing (DXF), 102 KB
- [SH210-ICD-01\_RevC.pdf](inputs/SH210-ICD-01_RevC.pdf) · PDF, 203 KB
- [TC-1\_Season\_Review\_Memo\_2025-11-18.docx](inputs/TC-1_Season_Review_Memo_2025-11-18.docx) · Word document, 38 KB
- [TC-2\_Component\_Quotes\_2026-01-09.xlsx](inputs/TC-2_Component_Quotes_2026-01-09.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [TC-2\_Design\_Calculation.xlsx](output/TC-2_Design_Calculation.xlsx) · Excel workbook, 80 KB
- [TC2-1000\_RevA\_General\_Arrangement.dxf](output/TC2-1000_RevA_General_Arrangement.dxf) · CAD drawing (DXF), 173 KB
- [TC2-1000\_RevA\_General\_Arrangement.pdf](output/TC2-1000_RevA_General_Arrangement.pdf) · PDF, 401 KB

TC2-1000\_RevA\_General\_Arrangement.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="TC2-1000_RevA_General_Arrangement.dxf, page 1" width="420"></a>

TC2-1000\_RevA\_General\_Arrangement.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="TC2-1000_RevA_General_Arrangement.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Diana,
>
> The TC-2 calculation workbook and drawing TC2-1000 Rev A (DXF and PDF) are ready for design review. On paper, the design meets every requirement in DR-TC2-001 Rev B on all 13 TC-2 tanks. Two questions below need outside answers, and the first should be settled before Hannah places orders on February 2.
>
> **Selected design**
>
> | Item | Selection |
> |---|---|
> | Wheels | 4 × MW-100-40, bored 17 mm |
> | Gearmotors | 4 × PG60-99-B, with brakes |
> | Drives | 2 × CD2-48-3 |
> | Tether | HT-14-4E, 30 m, with TK-48E kit |
> | Power supply | GE-750-48 |
> | Wheelbase × track | 300 × 356 mm |
> | Overall size | 400 × 396 × 191 mm |
> | Mass without tether | 21.76 kg (limit 22.7) |
> | Purchased cost | \$9,160 (limit \$10,500) |
>
> Of the 24 wheel and gearmotor pairings in the quotes, this is the only one that meets every requirement.
>
> **Tightest results**
>
> | Check | Result | Limit |
> |---|---|---|
> | Traction to weight on TK-107 (governing tank) | 2.19 | 2.0 minimum |
> | Pivot turn torque, with the 1.25 factor | 25.5 N·m | 28 N·m maximum |
> | Voltage at the crawler | 41.7 V | 40 V minimum |
> | Wheel tilt on the 24 ft tank | 2.79° | 3.0° maximum |
> | Gearmotor delivery | March 16 | March 20 |
>
> - **TK-107 coating:** traction holds up to 44 mils; the program lists 37. The crew should check the north and west sides before launching.
> - **Frost:** at the lowest frost traction measured on TC-1, the crawler would slide on TK-107. The job safety analysis rule against visible frost has to stay.
>
> **Questions to settle**
>
> 1. Will Corvane confirm that the PG60-99-B shaft can carry the wheel loads? The quote gives no shaft rating. A pivot turn puts about 760 N radial, 30 mm from the mounting face, plus 384 N axial on each shaft. If they can't confirm, hold the wheels and gearmotors.
> 2. What is the maximum arrest force of the fall-arrest reel? Judith would need to supply it. The lug is located on the drawing, but its hole and thickness are on hold until then.
>
> **For Zachary**
> - The 3.0 kg frame allowance is tight. My rough build-up comes to 2.9 kg. The detailed mass and center of gravity go in row 10 of the Mass and CG sheet, and everything else updates.
> - The TK-48E quote gives no dimensions, so the space shown for it on the drawing is my assumption.
>
> **My assumptions**
> - The tether connector is counted inside the frame allowance. If carried separately, the crawler is 21.91 kg and still passes.
> - The E-210 sits on 15 mm standoffs so the scan head cables can run out beneath it.
>
> Besides Checked, Safety and Approved, I left the Drawn block and the revision date and initials blank for you to fill in.
>
> Files are in /work/output:
> - TC-2_Design_Calculation.xlsx
> - TC2-1000_RevA_General_Arrangement.dxf
> - TC2-1000_RevA_General_Arrangement.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 2 | 4 |
| Without it | 24 minutes | 1 | 3 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **19 minutes**. The parts, quantities, prices and calculations can be relied on for ordering. But the drawing allows a frame that leaves the scan head short of travel on the smallest tanks, and the frame will be detailed straight from it.
  - On the drawing, stop the 92 mm scan head mounting height going below 92, add a short warning for the frame detailer, and reissue both drawing files. (15 minutes)
  - Fill in the Drawn name and date, and the Revision A date and initials, on both drawing files. (4 minutes)
- **24 minutes** (counts). The design, parts choice and order list are sound and can be used. But the frame detailer works straight from the drawing, which permits a frame height that pushes the scan head past its travel on the smallest tanks.
  - Put a tighter, one-sided tolerance on the 92 mm scan head mounting height on both drawing files, and note in the workbook why it matters. (20 minutes)
  - Fill in who drew the drawing and when, plus the date and initials for Revision A, in both drawing files. (4 minutes)
- **25 minutes**. The parts, quantities, prices and layout are sound, and open questions are flagged. But the frame will be detailed straight from a drawing whose normal tolerance could leave the scan head out of travel on the smallest tank.
  - Put a tighter, one-sided tolerance on the 92 mm scan head height, on both drawing files, and warn the frame detailer that almost no travel is spare on the smallest tank. (20 minutes)
  - Fill in the Drawn name and date and the Revision A date and initials on both drawing files. (5 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The scan head has only 0.08 mm of travel to spare on the smallest tank, yet the drawing lets its 92 mm mounting height vary by 0.5 mm. A frame built within tolerance can fail, and neither file warns the frame detailer. *(reasoning or advice)*

Slips that would do no harm:

1. The drawing leaves the Drawn name and date, and the Revision A date and initials, empty. Only the Checked, Safety and Approved blocks were meant to stay blank. *(missing)*
2. The comparison table prices every motor option with the same \$410 power supply. Smaller motors could use a \$265 unit, and larger ones need a bigger unit or have none quoted. Those rejected options show wrong costs; the chosen one is right. *(fact or figure)*
3. The workbook says 356 mm is the widest even wheel spacing that keeps the scan head within its travel on every tank. By its own formula 358 mm also passes. The 356 mm chosen is still acceptable. *(fact or figure)*

The verdict: The parts selection, load checks, power feed, costs and delivery dates are correct, and the order list can be used. The main fault is the scan head mounting height: the drawing's normal tolerance can use up the tiny margin on the smallest tanks, with no warning.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds the only quoted wheel and motor combination that meets every requirement, and proves it tank by tank with live formulas. | It picks the right wheels, motors, drives, tether and supply, proven tank by tank with live formulas and an order list ready for purchasing. | It finds the one quoted wheel, motor and tether combination that meets every requirement, and proves it tank by tank with live formulas. |
| What holds it back | Scan head travel has 0.08 mm to spare on the smallest tank, but the drawing allows 0.5 mm variation and warns nobody. | The scan head has only 0.08 mm of travel left on the smallest tank, and the drawing's 0.5 mm tolerance can use that up without warning. | The scan head has only 0.08 mm of spare travel on the smallest tank, and the drawing does not warn the frame detailer. |
| Why this grade | The parts chosen are right, the order list can be used as it stands, and the drawing is detailed enough to build from. One tight height tolerance needs a warning, which the design review could add easily. | The parts, loads, cost and delivery dates are right, and the drawing is detailed enough to work from. One tight height tolerance needs fixing at review, but most engineers would leave more gaps than this. | The parts, quantities, cost and dates are right and ready to order, and the drawing is detailed enough to work from. One tight height tolerance needs a note at design review; the other slips are minor. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **20 minutes**. The parts choice, calculations and order list are sound and ready to use. But the frame will be detailed straight from the drawing, which permits a scan head height that breaks the design's own limit on the smallest tanks.
  - Tighten the allowed error on the 92 mm scan head height, or allow it upward only, on both drawing files, so a correctly built frame cannot fail on the smallest tanks. (20 minutes)
- **25 minutes** (counts). The parts choice, calculations and order list are sound and can be used. The drawing needs a short correction first, because a frame built within its stated tolerance could leave the scan head short of travel on the smallest tanks.
  - On both drawing files, give the 92 mm scan head height a tighter or plus-only tolerance, so a frame built to the drawing cannot use up the head's travel. (15 minutes)
  - Add the missing dimension showing how far back the tether clamp sits, since the drawing calls that position fixed and the frame will be detailed from it. (10 minutes)
- **30 minutes**. The parts choice, calculations and order list are sound and can be used. The drawing, though, allows a frame that fails the scan head fit on the smallest tank, and it leaves out one fixed position.
  - Give the scan head mounting height its own tighter or plus-only tolerance on both drawing files, with a note that only 0.08 mm of head travel is spare. (20 minutes)
  - Add the missing dimension showing how far behind center the tether strain relief block sits, on both drawing files, because the frame will be built from it. (10 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The drawing sets the scan head mounting height at 92 mm, give or take 0.5 mm, but the design has only 0.08 mm to spare on the smallest tank. A frame built within tolerance can fail the design's own check. It needs a tighter or plus-only tolerance. *(reasoning or advice)*
2. The design's thinnest margin, scan head float at 5.92 of 6 mm, is missing from the message's table of tightest results. The workbook summary shows only a comfortable 35 mm side gap for that requirement. Float should be listed in both. *(missing)*

Slips that would do no harm:

1. The drawing says the tether position is fixed but gives only its height. Nothing states how far aft the strain relief block sits, so the person detailing the frame must measure it from the drawing file. *(missing)*
2. The workbook says 356 mm is the widest even wheel spacing that keeps the scan head within its 6 mm float. In fact 358 mm also passes, at 5.97 mm. The chosen 356 mm is still sound. *(fact or figure)*
3. Overall width is given as 396 mm, but the drawing's own axle section shows a screw head standing 1 mm proud of each wheel. The width as drawn is 398 mm, still well inside the 430 mm limit. *(fact or figure)*
4. The comparison table prices every motor option with the same \$410 power supply, even where it is too small. The WG63-80 rows are \$180 low, and no quoted supply can power the PG75-100-B rows. Those options fail anyway, so the selection stands. *(fact or figure)*

The verdict: The component selection, load checks, power feed and costs are right, and the order list can be used. The main fault is a scan head height with almost no margin, drawn with too loose a tolerance and not flagged to the reader.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It checks every quoted wheel and motor pairing against every tank with live formulas, and finds the only combination that meets all the requirements. | It tests every wheel and motor pairing, proves only one works, and gives purchasing a correct, dated order list with live formulas. | It tests all 24 wheel and motor pairings against every tank with live formulas, then gives purchasing an exact, correct order list. |
| What holds it back | The scan head height tolerance on the drawing is looser than the 0.08 mm margin available, and the message does not flag that margin. | The scan head height tolerance on the drawing is looser than the 0.08 mm margin, and the message never flags that tightest result. | The scan head height tolerance of 0.5 mm exceeds the 0.08 mm float margin, and neither the message nor the summary flags it. |
| Why this grade | The right parts are chosen, proven tank by tank and ready to order, with a usable drawing. It also raises the unrated motor shaft load before money is spent. One loose tolerance needs fixing at review. | The right parts are chosen and proven on all 13 tanks, the drawing is usable, and real supplier and safety questions are raised. One tight tolerance needs fixing at review, but many engineers would miss that limit entirely. | The right parts are chosen and proven tank by tank, the drawing is usable, and key supplier questions are raised before ordering. One tight scan head tolerance needs correcting at review, but most engineers would leave more to fix. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recalculated LC1-LC3 for all 13 TC-2 tanks in separate code: TK-107 governs at 2.19 (LC1) and 1.74 (LC3), lowest wheel force 169.9 N. All match the workbook.
- Recalculated LC4, LC5 and LC6 (25.5, 6.4 and 6.6 N·m), speed 7.54 m/min, mass 21.76 kg and cost \$9,160. All match.
- Recalculated the power feed: 507.4 W, 41.73 V at constant power, 12.2 A, 30 m tether, 609 W supply minimum. All match.
- Ran all 24 wheel and gearmotor pairings: only MW-100-40 with PG60-99-B passes, as stated.
- Compared tank data, vendor data, quote numbers, prices, lead times and delivery dates with inputs/. No errors found.
- Recalculated the whole workbook in LibreOffice: no differences from the stored values and no error cells.
- Changed frame mass, coating, wheel, track, deck height and tank method: the formulas stay live and the checks turn to FAIL where they should.
- Measured the DXF: all 25 dimensions agree with the geometry, and the scan head and E-210 hole patterns match the ICD and the DR.
- Checked tilt, shell clearance and head float by tank: 2.79°, 14.1 mm and 5.92 mm of the 6 mm allowed, on T-31A.
- Set the deck face to 91.5 mm, the low end of the drawing tolerance: the workbook's P6 check turns to FAIL.

Inspector 2:

- Tank data: all 16 tanks in Tank Data compared with program R3. No differences; 13 TC-2 tanks confirmed.
- Vendor Data: wheel pulls, plate factors, gearmotors, drives, supplies and tether compared with the quotes and data sheet. They match.
- LC1 to LC6 worked by hand: TK-107 ratio 2.19 (LC1) and 1.74 (LC3), lowest net wheel force 170 N, pivot 25.5 N·m, climb 6.38 N·m, brake 6.59 N·m. All agree.
- Power feed: 507.4 W, 0.516 ohm, 41.7 V, 12.2 A, 30 m of tether and a 609 W minimum supply. All agree.
- Mass 21.76 kg, CG 1.2 mm aft and 66 mm high, cost \$9,160, deliveries and dates. All agree.
- Selection: only MW-100-40 with PG60-99-B passes; this holds. The cost column is wrong for the WG63-80 rows.
- Workbook recalculated in LibreOffice: no differences from the saved values. Changing wheel, motor, tether, drive, frame mass and coating flows through correctly.
- Deck height changed from 92 to 91.9 and 91.5 mm: the P6 check fails on head float. Track changed to 358 mm: everything still passes. At 360 mm it fails.
- DXF geometry measured: wheelbase, track, overall sizes, hole patterns, gearmotor position, head, port side (starboard) and lug all match the workbook and ICD.
- PDF checked at 300 dpi: views, notes, parts list and title block are readable and agree with the DXF. Checked, Safety and Approved are blank as asked.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Selected drive: 4x MW-100-40 wheels and 4x PG60-99-B gearmotors, the only wheel/motor pair that meets every requirement. MW-080-40 fails slip (about 1.4 on TK-107) and belly clearance; MW-100-50 gives about 23.6 kg and MW-125-50 about 27 kg, over 22.7 kg; PG52-71-B is short of intermittent torque, PG60-99 has no brake, PG60-139-B runs at 5.3 m/min, PG75-100-B is too long, too heavy and 9 weeks lead, WG63-80 is slow, IP54 and has no rated brake.
   - The work **agrees**
2. Crawler mass 21.76 kg without tether (wheels 6.00, gearmotors 6.60, head 3.20, E-210 2.60, two drives 0.36, frame allowance 3.00), weight about 213.5 N, under the 22.7 kg limit. CG about 64 mm above shell if the enclosure base is near 98 mm.
   - The work **agrees**
3. Governing tank is TK-107 (37 mil = 0.94 mm gap, 0.243 in = 6.17 mm course, factor 0.891, 40 ft): pull about 353 N per wheel, tether and hose about 36 N. LC1/LC2 slip ratio about 2.19 (limit 2.0) and LC3 weld crossing about 1.74 (limit 1.5). 13 tanks are in TC-2 scope.
   - The work **agrees**
4. LC4 pivot turn: wheel torque = [0.60 x 640 x L/B + (213.5+50.2)/4 + 0.03 x 640] x 0.05 m. At L=300, B=356 this is 20.4 N·m, 25.6 N·m with the 1.25 factor, within 28 N·m. L/B must stay at or below about 0.945. LC5 about 4.26 N·m, 6.4 with factor, within 12. LC6 about 3.3 N·m, 6.6 with factor, within 12. (A friction-vector scrub model gives a somewhat lower LC4 torque and the same selection.)
   - The work **agrees**
5. Layout window: wheelbase at least 250 mm (170 head + 2x10 clearance + 60 motor), more if room is left for the couplant port; track at least about 334 mm plus side plate and hub gaps for two 142 mm motors end to end, and at most about 383 mm from the 3.0 degree tilt limit on T-31A (24 ft diameter). Overall within 480 x 430 x 200 mm.
   - The work **agrees**
6. Belly clearance under the gearmotors at a track near 356 mm on T-31A: 50 - 30 = 20 mm, less about 4.3 mm curvature and 1.6 mm crown = about 14 mm, over 8 mm. Using the 1/8 in crown on the 24 ft tank gives about 12.5 mm.
   - The work **agrees**
7. Tether: 56 ft (17.07 m) + 12 m = 29.07 m, so 30 m of HT-14-4E. E3 load 4 x 2.2 A + 85 W = about 10.6 A, 507 W. Voltage at crawler 42.5 V (constant current) or 41.7 V (constant power), over 40 V. HT-16-4E gives 39.1 V or 36.2 V and fails; heavier gauges pass but are heavier.
   - The work **agrees**
8. Power supply GE-750-48 (1.2 x 507 = 609 W, or about 700 W with cable loss counted) and two CD2-48-3 drives. Purchased cost: wheels 1,940 + gearmotors 4,720 + drives 1,280 + supply 410 + tether 645 + termination kit 165 = \$9,160, under \$10,500. Longest lead is 6 weeks (gearmotors), arriving about March 16, before March 20.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
