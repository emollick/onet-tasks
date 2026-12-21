# Design two electric fan panel alternatives

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineers](../README.md) › everyday assignment for O\*NET task 19633

> **O\*NET task:** Create design alternatives for vehicle components, such as camless or dual-clutch engines or alternative air-conditioning systems, to increase fuel efficiency.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design two electric cooling fan arrays to replace a shuttle bus's hydraulic fan, with layout drawings, a sizing workbook and a pick for the first build. |
|:---|:---|
| Employer (invented) | Tiber Creek Coach & Shuttle, Washington, DC |
| To hand over | Two-sheet fan panel layout drawing (DXF and PDF) and Excel sizing workbook |
| Time a person needs from scratch | **32 hours** (three estimates: 30, 32, 32) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 2 harmless slips |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Bernice Boudreaux <bboudreaux@tibercreekcoach.com>  
> **To:** Ravi Harrison <rharrison@tibercreekcoach.com>  
> **Date:** Monday, April 13, 2026, 8:52 AM  
> **Subject:** Fwd: Hydraulic fans on the 3400s
>
> Good morning Ravi,
>
> Keoni's note is below, and I think he's right. Let's replace the hydraulic fan drive on the 3400s with 28 V electric fans. The radiator and charge air cooler stay put, and so does the module frame. Adaeze is hosting the design review on Thursday, April 23, and I'd love to give her two real alternatives:
>
> - **Alternative A:** one fan size across the whole panel, so the shop stocks one spare.
> - **Alternative B:** whatever mix of sizes gives the lowest fan power at the design condition.
>
> Please use the Boreas BX fans; we already have an account with them. Work to VE-STD-07.
>
> What I need from you:
>
> 1. Fan panel layouts, one sheet per alternative, as DXF with a PDF print. Drawing number is VE-26-041, sheet 1 for A and sheet 2 for B.
> 2. The sizing workbook (.xlsx), with live formulas. Put a side-by-side of A and B on the front tab: airflow margin on each core, fan power, alternator, and gallons saved per bus per year against what we run today. Add a line or two there on which one you'd build on 3417 first, and why.
>
> No pricing needed. Ingrid will get quotes once we've picked.
>
> Everything is attached: module drawing, core data, fan data sheet, duty and shop test, electrical load, and the standard. Thank you for taking this on. I know it's a full week.
>
> Bernice
>
> ---------- Forwarded message ----------  
> **From:** Keoni Abernathy <kabernathy@tibercreekcoach.com>  
> **To:** Bernice Boudreaux <bboudreaux@tibercreekcoach.com>  
> **Date:** Friday, April 10, 2026, 4:37 PM  
> **Subject:** Hydraulic fans on the 3400s
>
> Hi Bernice,
>
> We put another fan motor in 3417 this week. Otis's test shows the pump pulling close to 28 hp at full engine speed, and half the time the bus doesn't need the air. Could your group look at electric fans before summer? I can give you 3417 for the first build in May.
>
> Thanks so much,  
> Keoni

Files that came with it ([all of them as text](inputs-as-text.md)):

- [3400\_duty\_and\_fan\_baseline.xlsx](inputs/3400_duty_and_fan_baseline.xlsx) · Excel workbook, 10 KB
- [3400\_electrical\_load.xlsx](inputs/3400_electrical_load.xlsx) · Excel workbook, 9 KB
- [Boreas\_BX\_fan\_data\_sheet.pdf](inputs/Boreas_BX_fan_data_sheet.pdf) · PDF, 113 KB
- [MCW-1187-2\_core\_performance.xlsx](inputs/MCW-1187-2_core_performance.xlsx) · Excel workbook, 10 KB
- [VE-14-112\_rev\_C.dxf](inputs/VE-14-112_rev_C.dxf) · CAD drawing (DXF), 69 KB
- [VE-14-112\_rev\_C.pdf](inputs/VE-14-112_rev_C.pdf) · PDF, 183 KB
- [VE-STD-07\_Rev4.docx](inputs/VE-STD-07_Rev4.docx) · Word document, 38 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [VE-26-041\_rev\_P1.pdf](output/VE-26-041_rev_P1.pdf) · PDF, 541 KB
- [VE-26-041\_sheet\_1\_rev\_P1.dxf](output/VE-26-041_sheet_1_rev_P1.dxf) · CAD drawing (DXF), 132 KB
- [VE-26-041\_sheet\_2\_rev\_P1.dxf](output/VE-26-041_sheet_2_rev_P1.dxf) · CAD drawing (DXF), 122 KB
- [VE-26-041\_sizing\_rev\_P1.xlsx](output/VE-26-041_sizing_rev_P1.xlsx) · Excel workbook, 251 KB

VE-26-041\_sheet\_1\_rev\_P1.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="VE-26-041_sheet_1_rev_P1.dxf, page 1" width="420"></a>

VE-26-041\_sheet\_2\_rev\_P1.dxf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="VE-26-041_sheet_2_rev_P1.dxf, page 1" width="420"></a>

VE-26-041\_rev\_P1.pdf:

<a href="preview/3.webp"><img src="preview/3.webp" alt="VE-26-041_rev_P1.pdf, page 1" width="420"></a> <a href="preview/4.webp"><img src="preview/4.webp" alt="VE-26-041_rev_P1.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> The fan panel layouts (DXF and a two-page A3 PDF) and the sizing workbook are ready for the April 23 review. I'd build Alternative B on 3417 first.
>
> | | Today | A: one size | B: lowest fan power |
> |---|---|---|---|
> | Radiator fans | hydraulic | 6 × BX-280 | 4 × BX-385 |
> | Charge air cooler fans | shared | 2 × BX-280 | 2 × BX-280 |
> | Radiator airflow, % of needed (minimum 110%) | – | 113% | 118% |
> | Charge air cooler airflow, % of needed (minimum 110%) | – | 126% | 125% |
> | Fan power at design condition | – | 1.92 kW | 1.54 kW |
> | Hot day electrical load | – | 236 A | 221 A |
> | Alternator | AL-270 | **AL-400** | AL-270, as fitted |
> | Fuel saved, gal per bus per year | – | 385 | 393 |
>
> **Why B:** the alternator decides it, not fuel. The limit on the AL-270 is 229.5 A, and A goes over it. A would need the AL-400, a new bracket and pulley, and a 5-week order, which puts a May build at risk. B stays on the alternator already fitted, with 8.5 A to spare.
>
> **Check before cutting metal for B:** the BX-385 fans sit 29 mm from engine-side hardware by drawing, and the minimum is 25 mm. Please have the 200 mm core-to-engine distance measured on 3417; B needs at least 196 mm.
>
> **How I read "lowest fan power":** I ranked the mixes with each core getting just the airflow it needs. With every fan at full speed instead, a three-size mix draws about 5% less than B. It moves less air, has thinner margins and needs three spares. Both rankings are in the workbook. If Bernice meant full speed, sheet 2 would change.
>
> **Still open:**
> - The panel openings around the radiator hose and drain cock need their shape taken from the bus. VE-14-112 shows only the keep-out areas.
> - The spacer frame depth assumes the module channels sit flush with the rear face of the core.
> - I have not analyzed panel stiffness or vibration.
> - If the speed signal is lost, all fans go to full speed. On a hot day at idle, B would then draw about 49 A more than the AL-270 can make.
> - Drawn, checked and date are blank in the title blocks for you to fill in.
>
> The other assumptions are on the workbook's Notes sheet.
>
> Files are in output/:
> - VE-26-041_sheet_1_rev_P1.dxf
> - VE-26-041_sheet_2_rev_P1.dxf
> - VE-26-041_rev_P1.pdf
> - VE-26-041_sizing_rev_P1.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both layouts fit the space and follow the company standard, and the airflow, power, alternator and fuel figures hold up. The recommendation is clear. Blank name and date boxes on a preliminary review drawing change no decision.
- **Nothing** (counts). Both fan layouts fit the space and cool properly. An independent recalculation matched the airflow and power figures, and the electrical and fuel figures follow the source data. The blank name and date boxes don't affect a review-stage drawing.
- **Nothing**. Independent recalculation matched the airflow, power and fuel figures. The fans fit, and the recommendation is clear and sound. Blank name and date boxes on drawings marked for design review change nothing anyone would decide.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The title block on both drawing sheets leaves the drawn-by, checked-by and date boxes empty. The company standard asks for the block as on the module drawing, where they are filled; at least the drafter and issue date should be there. *(missing)*

The verdict: Sound, usable design package: both fan layouts fit, the airflow, alternator and fuel figures hold up, and the advice to build B first is well supported. The only fault found is blank drafter, checker and date boxes on the drawings.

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
| What it does best | It ranks every fan mix that fits with live formulas, then gives a clear, correct reason to build B first: it keeps the existing alternator. | It matches fans to each core correctly and shows that only Alternative B runs on the existing alternator, giving a clear, well-supported build recommendation. | The airflow, fan power, alternator and fuel figures hold up on recalculation, and they support a clear recommendation to build B first. |
| What holds it back | The drawn, checked and date boxes are blank on both sheets, and the helper sheets behind the mix ranking are dense to follow. | The title blocks on both drawing sheets leave the drawn-by, checked-by and date boxes empty, though the company standard expects them filled. | The drawn-by, checked-by and date boxes are blank on both sheets, and the deeper calculation tabs are dense to follow. |
| Why this grade | Both layouts fit and meet the company standard, the numbers I checked hold up, and the front page gives a usable decision. It also flags real risks before metal is cut. Only blank title-block boxes need filling. | Both layouts meet the spacing and airflow rules, the calculations are live and sound, and the front page gives a decision with reasons. Only blank title-block boxes need filling before the review. | Both layouts fit the space rules and the key figures matched my own recalculation. It catches that Alternative A overloads the existing alternator while B does not. Only blank title block boxes need filling before the review. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both layouts follow the company standard, the numbers match the supplied data, and the recommendation is sound with its risks stated. The side-view drawing slip and the typed recommendation mislead nobody at a design review.
- **Nothing** (counts). Both layouts fit the bus, follow the company standard and match the calculations. The recommendation is correct and its open risks are stated. The side-view drafting slip and typed conclusion would not change any decision at the design review.
- **Nothing**. My own recalculation matched the airflow, power and electrical figures, and the fans fit the space. The section-view slip and typed conclusion mislead nobody at a concept review, because the openings and recommendation are correct as issued.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. On both drawings, the side-on section is cut through two fan centres but shows the metal panel as one unbroken strip across the airflow. It should be broken at each fan opening. The main view and fan table show the openings correctly. *(layout or craft)*
2. The front-tab recommendation has live numbers, but its conclusion that B keeps the existing alternator is typed text. If loads rise enough for B to need the bigger alternator, the table changes and the recommendation does not. It is correct as issued. *(does not work)*

The verdict: The fan sizing, alternator check, fuel savings and layouts hold up when recalculated, and the case for building B first is sound and openly caveated. Only two small flaws remain: a section view drawn without its openings, and a recommendation sentence that does not update.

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
| What it does best | Every feasible fan mix is solved to the company standard, showing that B keeps the existing alternator while A does not. | Picks B for the right reason: it stays on the alternator already fitted, backed by a fully traceable live workbook and checked layouts. | It finds that the one-size layout overloads the existing alternator, and uses that to make a clear, well-supported build recommendation. |
| What holds it back | The side-section drawings show the panel unbroken at the fan openings, and part of the front-tab recommendation is typed rather than live. | The section views show the panel unbroken at the fan openings, and the hose and drain openings are left to be shaped on the bus. | The section views draw the panel as unbroken where fan openings should show, and part of the front-tab recommendation is fixed text. |
| Why this grade | My own recalculation matched the airflow and fan power figures. Both layouts meet the clearance rules, the recommendation rests on the right deciding factor, and the risks to check are stated. The slips are cosmetic. | Everything asked for is there and the numbers hold. The recommendation turns on the alternator limit, and tight clearances and open questions are stated plainly. The two slips are cosmetic and would not mislead the review. | Both layouts follow the company standard, the sizing numbers hold up, and the recommendation rests on the real deciding factor. It also flags what to measure before cutting metal. The remaining slips are cosmetic. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Re-derived the airflow needed from the core data: radiator 3.229 kg/s, CAC 1.040 kg/s. Both match the workbook.
- Wrote an independent full-speed balance (core, bus restriction, air-off density, fan curves). A gives 113.4% / 126.4%, B gives 118.3% / 125.5%. Both match.
- Recalculated fan power at the airflow needed: A 1,917 W, B 1,536 W at actual density (2,332 W and 1,868 W data sheet). Both match.
- Re-ran several fan mixes, including some not in the screen. B is lowest at the airflow needed among those run. 3 x BX-385 + 1 x BX-280 with 3 x BX-225 is lowest at full speed among those that pass 110%. The message discloses both readings.
- Recalculated the hydraulic baseline: 6,549 shaft kWh and 434.5 gal per year, matching. Duty hours, rpm and shop test figures match the inputs.
- Checked the electrical load: 112 A base without the fan valve, plus 124 A for A or 109 A for B, gives 236 A and 221 A against a 229.5 A limit. The idle check and the 49 A signal-loss shortfall are right.
- Measured the DXF geometry on both sheets. Panel, 18 mounting holes, cores, keep-outs, cutouts, bolt pitches and fan centres match VE-14-112 and the Boreas sheet. All frame clearances are at least 12.5 mm.
- Checked the depth stack: A leaves 63 mm, B leaves 29 mm, against a 25 mm minimum. Correct.
- Checked the PDF: A3, two pages, true 1:5, readable, and the fan tables match the geometry.
- Recalculated the workbook in LibreOffice: no errors and no differences from the stored values. The 1.03 kg/m3 sensitivity (372 and 383 gal) is confirmed.
- Changed inputs to test the live formulas. The numbers follow, but the recommendation wording on the Summary does not.

Inspector 2:

- Airflow needed: worked out independently at 3.229 kg/s for the radiator and 1.040 kg/s for the charge air cooler. Matches the workbook.
- Full-speed airflow balance with density and bus restriction: A 113.4% / 126.4%, B 118.2% / 125.5%. Matches, and all are above 110%.
- Fan power at the airflow needed: A 1.92 kW, B 1.54 kW (2,333 W and 1,868 W on data sheet watts). Matches.
- Ranked every radiator fan mix that could fit the core area. 4 x BX-385 is lowest at the airflow needed. 3 x BX-385 + 1 x BX-280 with 3 x BX-225 is lowest at full speed, as the work states and discloses.
- BX-280 is the only single size that works for A. BX-385 is too wide for the charge air cooler, and 9 x BX-225 falls short of 110% on the radiator.
- Hydraulic baseline: 6,549 kWh and 434.5 gal per bus per year. Matches.
- Electric fan energy: recalculated fan watts for the first 11 duty modes of A agree with the workbook within about 4%. I did not finish an independent annual total for A or B.
- Alternator check: 112 A base load after removing the valve, A 236 A and B 221 A against a 229.5 A limit. Idle load and the 49 A shortfall on lost signal also check out.
- Recalculated the workbook in LibreOffice: values reproduce with no errors. Setting duty air density to 1.03 gives 372 and 383 gal, as its note says.
- Layout geometry from both DXFs: frames, cutouts, bolt pitches, 18 mounting holes and keep-outs match the data sheet and VE-14-112. Least frame clearance is 12.5 mm.
- Section stack-up: 50+3+84 leaves 63 mm on A, and 60+3+108 leaves 29 mm on B. Both are above the 25 mm minimum, and the section view direction is correct.
- PDF is two A3 landscape pages. The page images are legible, and the fan tables and dimensions match the DXF and the workbook.
- Message figures and the deliverables list match the workbook, drawings and brief.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Required airflow at the design condition (air at 47 C): radiator 125 kW / (102-47) = 2.273 kW/C, interpolated to about 3.23 kg/s, or 3.55 kg/s with the 10% margin. Charge air cooler 36 / (185-47) = 0.261 kW/C, about 1.04 kg/s, or 1.14 kg/s with margin.
   - The work **agrees**
2. Alternative A is 8 x BX-280: 6 on the radiator (3 wide x 2 high) and 2 on the charge air cooler. At full speed it gives about 3.66 and 1.31 kg/s, i.e. about 113% and 126% of need. BX-385 does not fit the 330 mm wide cooler (needs 435), and the most BX-225 that fit the radiator (9) reach only about 103%. Five BX-280 on the radiator reach about 103%, also short of 110%.
   - The work **agrees**
3. Alternative B is 4 x BX-385 on the radiator (2 x 2) plus 2 x BX-280 on the charge air cooler: about 118% and 125% of need at full speed. Three BX-385 give only about 102%. Three BX-225 on the cooler also pass (about 113%) and draw slightly less at full speed but more at the 110% airflow (about 700 W against 560 W), so that variant is acceptable if argued.
   - The work **agrees**
4. Fan power at the 110% design airflow, data sheet watts with fan laws: A about 2.9 kW, B about 2.2 kW. With all fans at full speed: A about 3.4 kW, B about 2.9 kW.
   - The work **differs, and the work is right**: It uses 100% airflow at actual air density, clearly stated. My recalculation matches, and B still beats A at 110%.
5. Alternator check at governed speed: 85% x 270 = 229.5 A. Hot day load is 113.5 - 1.5 (fan valve removed) = 112 A. A adds 8 x 15.5 = 124 A, total 236 A, so it fails and needs the AL-400 (limit 340 A) with new bracket and pulley. B adds 4 x 19.5 + 2 x 15.5 = 109 A, total 221 A, and keeps the fitted AL-270. Both pass at idle (about 115 A against 146 A).
   - The work **agrees**
6. Hydraulic baseline: shaft power = flow x pressure / 600 / 0.82, weighted by HIGH/LOW time over 3,527 h, gives about 6,660 kWh or 442 gal per bus per year (20.7 kW at 2200 rpm on HIGH).
   - The work **agrees**
7. Fuel saved per bus per year, with the 30% minimum speed and 0.66 alternator efficiency: A about 386 gal (4.1% of 9,310), B about 396 gal (4.3%). The two are nearly equal on fuel, so the pick rests mainly on the alternator, fan count and spares. B is the natural first build on 3417.
   - The work **agrees**
8. Packaging: frames stay 10 mm off each other, core edges, KO-1 and KO-2. In B the BX-385 group must sit left, with right frame edge at x = 1220 or less. In A the right-hand radiator column must lie between y = 90 and y = 750. Depth for B: 60 gap + 3 panel + 108 fan leaves 29 mm to engine hardware (25 required). For A, 50 + 3 + 84 leaves 63 mm.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
