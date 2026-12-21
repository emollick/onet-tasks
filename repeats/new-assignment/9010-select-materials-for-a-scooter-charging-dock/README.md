# Select materials for a scooter charging dock

[Front page](../../../README.md) › [Tasks done a second time](../../README.md) › O\*NET task 9010 of [Materials Engineers](../../../jobs/17-engineering/17-2131.00-materials-engineers/README.md)

> **O\*NET task:** Review new product plans, and make recommendations for material selection, based on design objectives such as strength, weight, heat resistance, electrical conductivity, and cost.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

**This is a second assignment for the same O\*NET task.** Its author did not know of [the first one](../../../jobs/17-engineering/17-2131.00-materials-engineers/9010-everyday-recommend-materials-for-a-freezer-rated-fork/README.md).

| What was asked | Review a new outdoor scooter charging dock and recommend a material for its cover, contact carrier, contact fingers and post, with supporting numbers. |
|:---|:---|
| Employer (invented) | Pine Castle Materials Engineering (materials consultancy, about 20 people), Orlando, FL |
| To hand over | Word material recommendation report and Excel candidate comparison workbook |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 18) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../README.md#how-to-read-the-grades)

## The request

> **From:** Pedro Rojas, Sandhill Mobility  
> **To:** Agnieszka Marshall <agnieszka.marshall@pinecastlematerials.com>  
> **Date:** Monday, March 9, 2026, 8:47 AM  
> **Subject:** Roost dock, need your picks on four parts  
> **Attachments:** RD-1_Product_Plan_RevB.docx, RD-1_Drawings_RevB.pdf, RD-1_BOM_RevB.xlsx, APM_Resin_List_2026-03.xlsx, RD-1_Metals_Quotes.xlsx
>
> Hey Agnieszka,
>
> Thanks for squeezing us in. Here's the plan for the new scooter charging dock. Most of it is nailed down, but four parts still don't have a real material on them: the cover, the contact carrier, the contact fingers and the post. Aaron penciled something in for each one so the drawings wouldn't be blank. Those are guesses, so if one's wrong, just say so.
>
> Can you go through the plan and tell us what each part should be made of? Requirements are in section 4. Nathan at Apopka Precision is molding the plastic parts, so stick to what's on his resin list. Yolanda got quotes on the metals, so pick from those too. If the post needs a different wall, pick that as well.
>
> What I need back:
>
> - A recommendation report in Word that we can walk through at design review. For each part, I want your pick, why it beat the others, the next best choice, and anything to watch out for. Please include the exact material callout for Aaron to put on each drawing, and where the four parts land on weight and cost against our targets. Arjun and Aaron will both be in the room and they'll want to see the numbers.
> - The Excel file behind it, with every candidate from the lists checked against our limits.
>
> Review is Thursday the 19th, so end of day Tuesday the 17th would be great. The shape of the parts is pretty well frozen, and so is everything marked settled on the BOM.
>
> Thanks a ton,
>
> Pedro
>
> Pedro Rojas  
> Sandhill Mobility, Inc.  
> Orlando, FL

Files that came with it ([all of them as text](inputs-as-text.md)):

- [APM\_Resin\_List\_2026-03.xlsx](inputs/APM_Resin_List_2026-03.xlsx) · Excel workbook, 10 KB
- [RD-1\_BOM\_RevB.xlsx](inputs/RD-1_BOM_RevB.xlsx) · Excel workbook, 8 KB
- [RD-1\_Drawings\_RevB.pdf](inputs/RD-1_Drawings_RevB.pdf) · PDF, 22 KB
- [RD-1\_Metals\_Quotes.xlsx](inputs/RD-1_Metals_Quotes.xlsx) · Excel workbook, 9 KB
- [RD-1\_Product\_Plan\_RevB.docx](inputs/RD-1_Product_Plan_RevB.docx) · Word document, 40 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [RD-1\_Material\_Recommendations.docx](output/RD-1_Material_Recommendations.docx) · Word document, 220 KB
- [RD-1\_Material\_Selection\_Data.xlsx](output/RD-1_Material_Selection_Data.xlsx) · Excel workbook, 55 KB

RD-1\_Material\_Recommendations.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="RD-1_Material_Recommendations.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="RD-1_Material_Recommendations.docx, page 2" width="300"></a>

Covering note. The graders did not see it.

> Pedro,
>
> I've put together the Word report for design review and the Excel file behind it. Each of the four parts has a material on your lists that meets every limit in section 4. None of the penciled ones does.
>
> | Part | Pick | Why the penciled one is out | Weight | Cost (target) |
> |---|---|---|---|---|
> | Cover | AP-320 PC/PBT | PC has no 5V rating, is brittle at −20 °C, and cracks with sunscreen/DEET/quat | 0.90 kg | \$6.19 (\$7.00) |
> | Contact carrier | AP-425H glass-filled PBT | Nylon grows too much with moisture | 0.10 kg | \$0.77 (\$1.00) |
> | Contact fingers (2) | C70250 TM02 copper alloy | C17200 makes twice the allowed heat and is over on cost | 0.01 kg | \$0.37 (\$0.70) |
> | Post tube | 6061-T6, 1/4 in wall | Right alloy, but the 1/8 wall is too weak at the weld | 2.45 kg | \$21.15 (\$25.00) |
> | **Total** | | | **3.45 kg** | **\$28.48 (\$33.70)** |
>
> **Three things need settling, and the first two affect parts of the drawing you consider fixed:**
> 1. **Base weld:** The 3/16 fillet doesn't keep up with the thicker post. By my hand calculation it has a factor of about 1.7 against breaking, and usual aluminum practice is at least 1.95. I recommend a 1/4 in fillet, which gives about 2.3.
> 2. **Base plate:** At 3/8 in, aluminum looks overstressed next to the weld. Aaron should run it in FEA before you freeze the callout. I estimate it needs 5/8 in, which adds about 0.5 kg.
> 3. **RoHS and REACH:** None of the supplier lists shows compliance. Get the declarations, plus a UL card for AP-320 in your green, before tool kickoff.
>
> **Also worth knowing:**
> - **No real backup for the cover:** The next best resin crazes in the wipe test and is over on cost. Ask Nathan about a second PC/PBT.
> - **Carrier resin:** AP-425H is only a one-line note on Nathan's list. I assumed its strength matches AP-425, so he needs to confirm.
> - **Dock weight:** I can't confirm the 14 kg total because most of the other parts have no weights in your files.
> - **Tube quote:** Yolanda's quote from Taft expires April 2.
>
> The weld filler strengths I used are standard reference values, not from your files, so Aaron should check them. His callouts are on one page of the report, and the weld size and plate thickness are marked as waiting on items 1 and 2.
>
> Files are in output/:
> - RD-1_Material_Recommendations.docx
> - RD-1_Material_Selection_Data.xlsx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every candidate was checked against the plan's limits, the picks and figures agree with the supplied lists, and the drawing wording is ready. Open questions on the weld, base plate and supplier papers are clearly flagged for the review.
- **Nothing** (counts). All four picks meet every limit in the plan, and the weights and costs match the quotes. Runners-up, cautions and drawing wording are all there. Open questions, such as the weld size, are flagged for the review.
- **Nothing**. All four picks meet the plan's limits, and the key strength, heating, weight and cost figures checked out. The report has everything requested, including drawing wording, and flags the open weld and base plate questions for the review.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The work picks a material for all four parts that meets every stated limit, and its weights, costs and strength figures check out against the source files. It also flags an undersized weld and a thin base plate. No mistakes were found.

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
| What it does best | All four picks are right and fully calculated, and it also catches that the drawn base weld and base plate are too weak for the load. | Picks the right material for all four parts with checkable numbers, then catches that the drawing's base weld and plate are too weak. | Picks the right material for all four parts with live calculations, and catches that the drawn weld and base plate are too weak. |
| What holds it back | The watch-out lists are long, so a few key risks sit among minor ones, and some page breaks leave large blank areas. | The many watch-out items are dense, and the weld and base plate remain hand estimates that Aaron still has to settle. | The watch-out lists are long and give small points the same weight as serious ones, which could slow the review meeting. |
| Why this grade | Every part gets a correct, proven choice with a backup, risks, drawing text and totals against target. The spreadsheet checks every candidate with live formulas. It also flags weld and plate problems most engineers would miss. | Every pick meets the customer's limits, and the costs and strengths I recalculated agree. Drawing callouts are ready to paste, and it warns of weld, plate and paperwork problems most engineers would miss. | All four picks meet every limit, the numbers trace to a working spreadsheet, and the drawing wording is ready to paste. It also flags weld, base plate and paperwork risks that many professionals would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Worked out all four picks independently from the plan limits, resin list, quotes and drawings before reading the report: AP-320, AP-425/AP-425H, C70250 TM02 and 6061-T6 x 0.250 in. All match the submission.
- Cover: recalculated weight and cost with the \$0.18/lb color adder. AP-320 is 0.897 kg and \$6.19; AP-216 is \$7.30. It is the only resin meeting all eight limits. Matches.
- Carrier: recalculated. AP-425H \$0.77, AP-425 \$0.71, PPA \$1.36, PPS \$1.20. Moisture, CTI, RTI, HDT and tensile checks all agree with the list.
- Finger: recalculated stress, force, relaxed force, heating, bend, cost and fatigue for all 9 strips. TM02 gives 47.7% of yield, 11.33 N, 0.505 W and \$0.183. It is the only strip that passes. Matches.
- Post: recalculated section, as-welded safety factor, deflection, weight and cost for all 12 tubes, including galvanizing on A500. The pick gives SF 2.13, 1.54 mm, 2.445 kg and \$21.15. It is the only tube that passes. Matches.
- Totals: 3.453 kg, \$28.48 against \$33.70, penciled set \$17.46, yearly spend, minimum buys and the 14 kg roll-up all reproduce.
- Extra checks: weld factors of 1.70, 1.15 and 2.26, plate stress of 18.3 ksi, the 5/8 in plate estimate, minimum deflections, clamp tonnage and shot share all reproduce. Anchor spacing is consistent with the drawing scale.
- Workbook data sheets compared cell by cell with the supplier files: no transcription errors. Limits match plan section 4.
- Workbook formulas traced on the Cover, Carrier, Finger, Post, Summary and Extra checks sheets: references and pass/fail logic are correct.
- Drawing callouts checked: ASTM B422, B221 and B209, MIL-DTL-5541 Type II Class 1A, ER5356 filler, and finish and note numbers are consistent with the drawings and trade practice.
- All report pages, both charts and the workbook page images viewed, except the last workbook page: plotted points match the calculated values and nothing is unreadable or missing.
- Brief checked: pick, reasons, next best, watch-outs, callouts, weight and cost against targets, and an Excel file with every candidate are all present.

Inspector 2:

- Cover: checked all 20 resins (21 rows with AP-425H) against the eight section 4.1 limits. Only AP-320 passes. 690 cm³ gives 0.897 kg and \$6.19 with the \$0.18/lb color adder, which matches. AP-216 at \$7.30 and chemical rating C also matches.
- Carrier: checked all resins against section 4.2. Only AP-425 and AP-425H pass. \$0.714 and \$0.768, the AP-522 cost of \$1.36 and the AP-415 moisture miss all match.
- Finger: recalculated stress, new and relaxed force, I²R heating, bend radius and gross strip cost for all nine strips. Only C70250 TM02 passes (47.7% of yield, 11.33 N, 0.505 W, \$0.183). All table values match.
- Finger fatigue: reworked the Goodman factor for zero-to-peak loading. C70250 TM02 comes to 1.13, so 'clears 10⁸' holds.
- Post: recalculated section properties, as-welded safety factor, deflection, weight and cost (with galvanizing) for all 12 tubes. Only 6061-T6 x 0.250 passes every limit (SF 2.13, 1.54 mm, 2.45 kg, \$21.15). All values match.
- Totals: 3.453 kg, \$28.48 against \$33.70, \$17.46 for the penciled set, yearly spend, minimum buys and quote expiry dates all check.
- Weld check: 3/16 fillet gives 10.0 ksi at the throat, so 1.70 with ER5356, 1.15 with ER4043 and 2.26 at 1/4 in. Matches the report.
- Base plate check: 18.3 ksi at 3/8 in and 0.586 in needed for a factor of 2.0 both reproduce. The 0.75 in anchor edge distance agrees with the drawing scale.
- Press fit: 41% of the press 5 shot and 387 to 516 tons on the 320 x 260 mm plan area both reproduce.
- Workbook: compared the resin, strip and tube data sheets with the source files and found no transcription errors. A full recalculation in LibreOffice gave the same values with no formula errors.
- Callouts: grades, tempers, ASTM B221, B209 and B422, MIL-DTL-5541 Type II Class 1A, plating and color agree with the picks, the drawings and normal trade usage.
- Completeness: pick, reasons, next best, cautions, drawing callouts, weight and cost against target, and the all-candidate Excel file are all present.
- Page images and both charts: readable, points plotted in the right places, and consistent with the text.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Cover: AP-320 PC/PBT, impact modified, FR, UV. It is the only resin on the molder's list meeting every section 4.1 limit (5VA at 2.5 mm, f1, HDT 98 C, Izod 560 J/m at -20 C, modulus 2,150 MPa, chemical rating B). Mass 690 cm3 x 1.30 = 0.897 kg (limit 1.0). Cost 1.978 lb x (\$2.95 + \$0.18 color) = \$6.19 (limit \$7.00).
   - The work **agrees**
2. The penciled PC cover is rejected: the FR UV PC (AP-210) has Izod 160 J/m at -20 C and cracks in sunscreen/DEET (rating D); the non-FR PC (AP-205) also has no 5VA. Next best is AP-216 PC-siloxane, which misses on crazing (rating C) and costs \$7.30 in color.
   - The work **agrees**
3. Carrier: AP-425 PBT 30% glass, non-halogen FR, high CTI; preferably the hydrolysis-stabilized AP-425H because the part is hot and wet. It is the only grade meeting all of 4.2 (V-0 at 0.8 mm, RTI 130, HDT 203 C, CTI 600, growth 0.05%, tensile 112 MPa). 96.7 g, \$0.71 (AP-425H \$0.77). Penciled PA66 GF30 fails moisture growth (0.45%, about 0.23 mm on the 50 mm pitch); AP-422 PBT fails CTI (225 V, brominated). Next best is AP-522 PPA, which passes technically but costs \$1.36 against \$1.00.
   - The work **agrees**
4. Finger: C70250 TM02. Peak stress 3Edt/(2L^2) = about 279 MPa, 48% of 586 MPa minimum yield; force Ebt^3d/(4L^3) = 11.9 N new, 11.3 N after relaxation (limit 9); I2R at 50 A = 0.202 W / 0.40 = 0.505 W (limit 0.55); R/t needed 2.0 vs 2.5 on the drawing; gross strip \$0.18 each (limit \$0.35). The heating limit means conductivity must be at least about 36.7% IACS.
   - The work **agrees**
5. Penciled C17200 fails the finger heating limit (17% IACS gives about 1.19 W) and costs about \$0.45 each. C70250 TM03 at 35% IACS fails narrowly (0.577 W). C19400 fails stress (about 70% of yield). Next best is C17410 HT: meets all technical limits (0.449 W, 11.7 N) but costs about \$0.42 each and contains beryllium.
   - The work **agrees**
6. Post: 6061-T6, 3 x 2 x 1/4 in wall. Moment 1.35 kN-m, section modulus 1.698 in3, stress 48.5 MPa, as-welded yield 15 ksi (103 MPa), safety factor 2.13; deflection about 1.5 mm (limit 4.0); 2.45 kg (limit 3.0); \$21.15 (limit \$25.00). Base plate also 6061-T6.
   - The work **agrees**
7. The penciled 6061-T6 alloy is right but the 1/8 in wall is not: as-welded safety factor is 1.23 (3/16 in gives 1.72). 6063-T52 fails at every wall (1.14 at 1/4 in). 304/316 at 0.083 in gives 1.71; at 0.120 in strength passes but weight is about 3.5 kg and cost \$28.68 / \$42.21. A500 at 0.120 in is 3.46 kg before zinc and has the rust history.
   - The work **agrees**
8. Rollup per dock: about \$28.42 against the \$33.70 target (about \$28.48 with AP-425H), and about 3.45 kg for the four parts (cover 0.90, carrier 0.10, fingers about 0.01, post tube 2.45).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment and are in [prompts/](../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
