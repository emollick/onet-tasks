# Redesign a rear stabilizer bar

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › everyday assignment for O\*NET task 16436

> **O\*NET task:** Alter or modify designs to obtain specified functional or operational performance.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Resize a clinic vehicle's rear stabilizer bar so it meets the customer's body roll limits, then issue the revised shop drawing and supporting calculations. |
|:---|:---|
| Employer (invented) | Aramingo Spring & Stabilizer Co., Philadelphia, PA |
| To hand over | Revised part drawing (DXF and PDF) and Excel calculation workbook |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 11) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: 20 minutes; Muse Ember: 30 minutes |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#stabilizer-eng** · Tuesday, August 11, 2026
>
> **George Roberts** 8:42 AM  
> Lauren, need a reworked rear bar for Lenape Valley. Their high roof clinic leans too much on our SB-4417-1. Vikram Webb's change request is in the folder with his roll limits, vehicle weights and an install view.
>
> **George Roberts** 8:44 AM  
> You can change bar diameter and arm length. Bushing centers, eye centers, bend vertices and links stay put, and it's still a one-plane bar. Design to DS-07. Use bar and dies we already have; Carmen's list is from yesterday's count.
>
> **Lauren Lockhart** 8:51 AM  
> New dash number?
>
> **George Roberts** 8:52 AM  
> Yes, SB-4417-2 Rev A. The -1 stays live for the standard roof. Customer P/N on the new one is 88-2075.
>
> **Sandra Schultz** 8:57 AM  
> Vikram is holding his axle bracket for our arm length. I told him he'd have the print Thursday.
>
> **George Roberts** 9:01 AM  
> So by end of day Wednesday I need:
>
> 1. The SB-4417-2 drawing, DXF plus a PDF plot. Work from the -1 DXF. Everything on the sheet has to be right for the new bar: views, dims, notes, parts list, title block. The shop cuts and forms from it, and Sandra sends the same PDF to Vikram.
> 2. The calc sheet in Excel with live formulas. Show the -1 bar against his test numbers first, then the new bar against his limits and DS-07. I check from it, so I want to change diameter or arm length and see everything move. Include the other sizes you looked at and why they're out.
>
> **Lauren Lockhart** 9:03 AM  
> On it.
>
> Files:
> - LVCW_CR-0262_rear_bar.pdf
> - DS-07_Stabilizer_Bar_Design_Rev_F.pdf
> - SB-4417-1_RevC.dxf
> - SB-4417-1_RevC.pdf
> - Bar_stock_and_tooling.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Bar\_stock\_and\_tooling.xlsx](inputs/Bar_stock_and_tooling.xlsx) · Excel workbook, 9 KB
- [DS-07\_Stabilizer\_Bar\_Design\_Rev\_F.pdf](inputs/DS-07_Stabilizer_Bar_Design_Rev_F.pdf) · PDF, 24 KB
- [LVCW\_CR-0262\_rear\_bar.pdf](inputs/LVCW_CR-0262_rear_bar.pdf) · PDF, 70 KB
- [SB-4417-1\_RevC.dxf](inputs/SB-4417-1_RevC.dxf) · CAD drawing (DXF), 78 KB
- [SB-4417-1\_RevC.pdf](inputs/SB-4417-1_RevC.pdf) · PDF, 266 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [SB-4417-2\_calc.xlsx](output/SB-4417-2_calc.xlsx) · Excel workbook, 81 KB
- [SB-4417-2\_RevA.dxf](output/SB-4417-2_RevA.dxf) · CAD drawing (DXF), 76 KB
- [SB-4417-2\_RevA.pdf](output/SB-4417-2_RevA.pdf) · PDF, 248 KB

SB-4417-2\_RevA.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="SB-4417-2_RevA.dxf, page 1" width="420"></a>

SB-4417-2\_RevA.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="SB-4417-2_RevA.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> George, the SB-4417-2 Rev A drawing (DXF and PDF) and the calc sheet are ready for your check. The new bar is **1.750 dia with a 12.50 arm**. It's the only stocked size that meets both of Vikram's limits and DS-07.
>
> **-1 against his tests:** the calc gives 6.30 deg/g against his 6.3. Bar roll stiffness comes out 1.5% above his measured figure. It also reproduces the -1 print's rate, proof load, cut length and weight.
>
> | -2 check | Result | Limit |
> |---|---|---|
> | Roll gradient, bar 5% soft | 4.95 deg/g | 5.0 |
> | Rear share, bar 5% stiff | 65.4% | 66% |
> | Highest stress, nominal rate | 117,900 psi | 120,000 |
> | Link load | 4,930 lb | 6,000 |
>
> - **Arm length:** arms from 12.25 to 12.625 pass, and 12.50 has the best margins.
> - **Smaller sizes:** 1.625 and under miss the gradient at every arm length. 1.625 x 11.00 passes with a nominal bar but gives 5.003 when 5% soft, and it's over on stress.
> - **Larger sizes:** 1.875 and 2.000 go over 66% rear share, and their brackets don't fit the 4.00 holes.
> - **Heat treat:** hardness on the print is now 42-47 HRC, because the bar is over 1.625.
> - **Stock:** there's enough 1.750 bar and bushing sets for all 28.
>
> **Settle before the print goes to Vikram:**
> 1. **Higher loads on his parts.** At full roll each axle bracket takes 4,930 lb, up from 1,930. Each bushing bracket puts about 7,500 lb into the crossmember, up from 2,940. The print shows only the 4,930, as the proof load. Sandra should give him both, so he can size the axle bracket and check the crossmember and bolts.
> 2. **Tailpipe.** The bar clears it by .875 against .75 required. The collar OD isn't in the stock list. If the pipe passes over a collar, the CR-175 has to be 2.00 OD or less. Can someone measure one?
> 3. **Link stud.** The eye is .88 thick, up from .62. Please confirm the LK-58 stud is long enough.
>
> **Your call on stress:** DS-07 judges it at nominal rate, and that passes. A bar at +5% would reach about 122,500 psi.
>
> On the drawing, DRAWN is Lauren, dated 2026-08-11, and CHECKED is blank for you. The revision line reads "NEW DASH NO., FROM SB-4417-1 REV C" rather than "RELEASED", since you haven't checked it yet.
>
> In the workbook, change the two yellow cells on "-2 design" and everything recalculates. The "Drawing check" tab then shows which values on the print would need redrawing.
>
> Files are in output/:
> - SB-4417-2_RevA.dxf
> - SB-4417-2_RevA.pdf
> - SB-4417-2_calc.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The new bar meets every customer limit and the company's design rules using stocked steel and existing tools. The drawing matches the calculations throughout, and the spreadsheet updates live and explains why other sizes fail.
- **Nothing** (counts). The new bar meets every customer and company limit, using bar and tooling in stock. The drawing matches the calculations throughout, and the spreadsheet updates live. The blank "checked" box is correct until George checks it.
- **Nothing**. The new bar meets every customer limit and company design rule. The drawing matches the calculations and is drawn to size, and the spreadsheet updates when diameter or arm length changes. It is ready for George's normal check.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The new bar meets every customer and company limit, and the drawing's views, dimensions, notes and parts list match the calculations. The spreadsheet reproduces the old bar's test results and updates correctly when the size changes. No mistakes were found.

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
| What it does best | It picks the one stocked bar size that meets every limit at both ends of the rate tolerance, and redraws the whole sheet correctly. | Picks the one bar size that meets every limit, centres the arm length in its narrow passing window, and carries every dependent value onto the drawing. | The chosen 1.750 x 12.50 bar passes every limit at both rate extremes, and every drawing value matches the live calculation. |
| What holds it back | Cautions about thin margins and much higher bushing loads sit inside the workbook, with no short cover note to bring them to George's attention. | Thin margins, much higher crossmember load and unknown collar clearance are noted only inside the workbook, not raised directly with George or the customer. | Margins of about 1% and the much higher crossmember load are noted only inside the workbook, not raised in a covering message. |
| Why this grade | The new bar meets every customer and company limit, the drawing is redrawn to true size with every note updated, and the live spreadsheet recalculates properly and shows why each other size fails. | The bar meets all customer and company limits, the drawing is redrawn correctly throughout, and the spreadsheet updates when sizes change. It also cross-checks the drawing against the calculations, which most engineers would not do. | The right bar was chosen and redrawn to true geometry, with easily missed items such as hardness, collar spacing and eye size updated. The live workbook matches the customer's test and shows why every other size fails. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The chosen bar meets every limit, the drawing matches the calculations, and the spreadsheet recalculates as asked. The collar outline carries no dimension, and the message already says its size is unknown and should be measured.
- **Nothing** (counts). The bar meets every limit, the calculations reproduce the old bar's tests, and the drawing matches them. The collar outline has no dimension and follows the old drawing's style; the message already asks for a collar to be measured.
- **Nothing**. The chosen bar meets every limit, the drawing matches the live calculations, and the spreadsheet recalculates properly. The collar outline carries no dimension, follows the old drawing's style, and the message already asks for a collar to be measured.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The drawing shows the crimp collars at 2.19 in outside diameter, but the calc sheet allows only 2.00 to keep the tailpipe clearance. The size is really unknown; the outline should be marked as not to scale, or the conflict stated. *(layout or craft)*

The verdict: The new bar size and arm length are right, the drawing matches the calculations, and the live workbook correctly shows why other sizes fail. The one slip is collars drawn larger than its own tailpipe limit allows, though the message asks for one to be measured.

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
| What it does best | It picks the only stocked bar size that meets every limit, proves it in a live workbook, and carries every change onto the drawing. | It finds the one bar size that meets every limit and carries it correctly through the drawing, notes, parts list and live calculations. | It finds the only stocked size that meets every limit at both tolerance ends, and carries every resulting change correctly onto the drawing. |
| What holds it back | The drawing shows collars at 2.19 diameter, though the calc sheet says anything over 2.00 could break the tailpipe clearance. | The crimp collars are drawn larger than the calc sheet allows for tailpipe clearance, and the print does not say their size is unknown. | The drawing shows crimp collars larger than the tailpipe clearance allows, without marking that outline as not to scale. |
| Why this grade | The bar choice is right, and the drawing's dimensions, notes and parts list all match it. The calculations update live, and the message warns about higher bracket loads and link stud length. The only slip is an undimensioned collar outline. | The design is right, the drawing is fully updated, and the workbook recalculates and shows why other sizes fail. It also warns of higher loads on the customer's parts, which many engineers would miss. The only slip is harmless. | The bar choice is right and proven against the customer's own tests. The drawing is ready to check, the spreadsheet recalculates, and the message warns about higher loads on customer parts. Only a harmless outline slip was found. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked the vehicle roll model out independently: sprung weight 12,020 lb, h 29.28 in, 352,000 lb-in/g. The -1 bar gives 6.301 deg/g against 6.3 measured, and its stiffness is 1.5% above measured. Both match the calc sheet.
- Reworked the -1 print values: rate 1,070, proof 1,930, cut length 53.88, weight 18.7, bend 82.2 deg. All reproduced.
- Reworked the 1.750 x 12.50 bar: 4.950 deg/g at -5%, 65.36% rear share at +5%, 117,874 and 115,882 psi, 4,926 lb, k 3,173 lb/in. All match and are within limits.
- Ran my own sweep of 1.500 to 2.000 at every 1/8 arm from 11 to 13. Only 1.750 with arms 12.25 to 12.625 passes, as claimed. The quoted 1.625 x 11.00 figures (5.003 deg/g, about 127,800 psi) are right.
- Reworked cut length 56.56, weight 38.5 lb, bend angle 83.2 deg, over-collars 20.63 and straight 1.838 against 1.375 needed. All correct.
- Checked clearances: leaf spring .75, shock mount 1.00, tailpipe .875. All meet CR-0262, and the collar OD question is flagged correctly.
- Checked dies, eye size, bushing, bracket, collar, hardness band and stock against the tooling list and DS-07. All correct, and stock covers 28 bars.
- Measured the DXF geometry: bar width, R3.00 bends, tangent points, eye radius 1.25, eye flat .88, 2.25 flat length, bushing and collar positions, and detail A at 3x. All agree with the dimensions. The DXF audit shows no errors.
- Compared the new sheet with the -1 sheet line by line: notes, parts list, title block, customer P/N, revision block, DRAWN and CHECKED. All updated correctly, with no leftover -1 values.
- Viewed the PDF plot: 22 x 17 C size, all text legible, no overlaps, matches the DXF.
- Changed the design cells to six other diameter and arm pairs and recalculated. Every check, the REDRAW flags and the live verdicts responded correctly, with no formula errors.
- Compared the workbook's typed inputs and stock tables with the source files. No differences found.
- Checked the message figures: bushing reaction 7,497 lb against 2,936 lb for the -1, and about 122,500 psi at +5%. Both correct.

Inspector 2:

- Recomputed DS-07 and the roll model independently for the -1 bar: 1,070.6 lb/in, 1,929 lb, 53.88 in, 18.7 lb, 6.30 deg/g. This matches the sheet, the -1 print and the customer's test.
- Recomputed 1.750 x 12.50: 4.950 deg/g at -5%, 65.36% rear share at +5%, 117,874 and 115,882 psi, 4,926 lb, 3,173 lb/in, cut length 56.56, 38.5 lb. All match.
- Ran all 7 die sizes at 17 arm lengths: only 1.750 with arms from 12.25 to 12.625 passes, and 12.50 has the best least margin. The 1.625 x 11.00 figures (5.003 deg/g, 127,800 psi) are confirmed.
- Checked the forming, spring, shock, bolt-center, stock and bushing-set figures against the inputs. All are correct.
- Compared the stock, die, bushing and customer inputs typed in the workbook with the source files. No differences found.
- Changed the two design cells to six other combinations and recalculated: checks and REDRAW flags move correctly. Sizes without dies fail with #N/A, as the sheet warns.
- Measured the DXF geometry: eye centers, vertices, R3.00 bends, 83.16 deg, eye width, flat length, thickness, collars and bushing width are all drawn to the stated sizes. Dimension values match the measured geometry.
- Compared the PDF with the DXF and the parent drawing: notes, parts list, title block, P/N 88-2075, revision block and hardness are all updated. Nothing overlaps or is unreadable.
- Checked the message's figures (bushing reaction 7,497 lb against 2,936, 122,500 psi at +5%, tailpipe .875). All are correct.
- Measured the drawn collar OD and compared it with the 2.00 maximum given in the message. It is drawn at 2.19.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): 20 minutes**. The design and calculations are sound, but the drawing's 2.19 in collar outline leaves .655 in to the tailpipe against .75 required, while the calc allows 2.00; the outline needs a not-to-scale note or the limit stated.
  - Mark the collar outline not to scale on the drawing (DXF and PDF), state CR-175 must be 2.00 in OD or less, and update the calc's Drawing check note. (20 minutes)
- **Muse Ember (Meta): 30 minutes**. Work is otherwise sound and checkable: calc validates against test and limits, size grid supports choice, drawing values match. Only the scaled collar outline misleads, because true OD is unknown.
  - Mark collar outline not to scale on drawing, state CR-175 OD unknown/max 2.00, update DXF, PDF and calc note. (30 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Baseline: sprung weight 12,020 lb, 64.6% rear; roll axis height at the CG 20.72 in; roll arm 29.28 in; roll moment 352,000 lb-in per g. SB-4417-1 calculates to 1,071 lb/in free, 983 lb/in installed, 10,507 lb-in/deg, against 10,350 measured (34,350 - 24,000). Gradient with it is about 6.3 deg/g, matching the test when the CG shift term is included.
   - The work **agrees**
2. Rear bar roll stiffness window: at least 25,040 lb-in/deg for 5.0 deg/g (total 76,540 less 27,500 front and 24,000 rear springs) and at most 29,380 lb-in/deg for 66% rear share. DS-07 requires both limits to hold with free bar rate at -5% and +5%.
   - The work **does not give this**: Stiffness window is not stated; the sheet checks gradient and rear share directly at -5% and +5%, which is equivalent.
3. Bar diameter is 1.750 in, 5160H. 1.625 and smaller miss the gradient at low rate, and 1.625 is over 120,000 psi at the short arms where it comes closest. 1.875 and larger exceed 66% rear share at every allowed arm and need a bracket with 4.75 bolt centers, not the existing 4.00. 1.6875 and 1.8125 are mill order.
   - The work **agrees**
4. Arm length l2 is 12.25 to 12.625 in (1/8 in steps). 12.125 and shorter exceed 120,000 psi at the bend vertex; 12.75 and longer miss 5.0 deg/g at -5% rate. 12.50 is a central choice.
   - The work **agrees**
5. With 1.750 x 12.50: free rate 3,173 lb/in (3,170 on the drawing), installed 2,510 lb/in, 26,830 lb-in/deg, gradient 4.88 deg/g nominal and 4.95 at low rate, rear share 64.9% nominal and 65.4% at high rate.
   - The work **agrees**
6. With 1.750 x 12.50 at 6.4 degrees: eye deflection 1.963 in, end load and proof load 4,926 lb (4,930 on the drawing, under the 6,000 lb link rating), stress 117,900 psi at the bend vertex and 115,900 psi von Mises at the bushing.
   - The work **agrees**
7. With 1.750 x 12.50: 3.00 in bend radius, 83.2 degree bend, cut length 56.56 in, finished weight 38.5 lb. For 12.25, 12.375 and 12.625 arms the cut lengths are 56.08, 56.32 and 56.80 in.
   - The work **agrees**
8. Other drawing changes: eye .88 thick x 2.50 wide with .656 hole, hardness 42-47 HRC, 20.63 over collars (bushing is 2.25 wide), dies BD-175 and ED-175, parts BU-175, BK-175 and CR-175, part number SB-4417-2 Rev A in the title block, parts list and stamp note, customer P/N 88-2075, CHECKED left blank.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
