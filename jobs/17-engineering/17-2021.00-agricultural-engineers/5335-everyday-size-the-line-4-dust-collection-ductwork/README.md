# Size the Line 4 dust collection ductwork

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Agricultural Engineers](../README.md) › everyday assignment for O\*NET task 5335

> **O\*NET task:** Design food processing plants and related mechanical systems.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Size and balance the dust collection ductwork for a bean cleaning and packaging line, then select its collector, isolation valve, fan and motor. |
|:---|:---|
| Employer (invented) | Gentilly Bean & Rice Company, New Orleans, LA |
| To hand over | Excel workbook with hood airflows, duct schedule, static pressure calculation and equipment selection |
| Time a person needs from scratch | **14 hours** (three estimates: 14, 14, 14) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#line4-dust-collection** | Friday, 11 December 2026
>
> **Heather Harvey** (Engineering Manager), 8:42 AM  
> Good morning, Mr. Rose. I would like you to complete the duct design for the Line 4 dust collection system. Mr. Hill has finished the routing and the hood schedule, and both are agreed with production, so please take the layout as fixed.
>
> **Heather Harvey**, 8:47 AM  
> Please send me one Excel workbook, with live formulas, containing:
>
> - the design airflow for each of the ten hoods
> - the duct schedule for every segment, from the hoods to the top of the stack: airflow, diameter, gauge, length, fittings and velocity
> - the static pressure calculation, showing the balance at each junction
> - the selection of collector, isolation valve, fan and motor from the Tri-Parish quotation, with the fan duty point and speed
>
> Our standard ES-14 governs throughout.
>
> **Joe Aguilar** (Maintenance Superintendent), 9:05 AM  
> Good morning. The sheet metal shop will fabricate directly from the duct schedule. I would be grateful if it could be a sheet of its own that prints cleanly, using the segment names on the drawing.
>
> **Heather Harvey**, 9:11 AM  
> Agreed. I will place the Tri-Parish order from the selection sheet, and their prices expire on 31 December. Please let me have the workbook by the end of Wednesday, 16 December. Thank you.
>
> *Files attached by Heather Harvey:*
> - L4-M-401_revB_dust_duct_routing.pdf
> - L4-M-401_revB_dust_duct_routing.dxf
> - L4-HS-01_hood_schedule.xlsx
> - ES-14_dust_control_duct_rev3.pdf
> - TP-26-1187_collector_fan_quotation.pdf

Files that came with it ([all of them as text](inputs-as-text.md)):

- [ES-14\_dust\_control\_duct\_rev3.pdf](inputs/ES-14_dust_control_duct_rev3.pdf) · PDF, 65 KB
- [L4-HS-01\_hood\_schedule.xlsx](inputs/L4-HS-01_hood_schedule.xlsx) · Excel workbook, 8 KB
- [L4-M-401\_revB\_dust\_duct\_routing.dxf](inputs/L4-M-401_revB_dust_duct_routing.dxf) · CAD drawing (DXF), 151 KB
- [L4-M-401\_revB\_dust\_duct\_routing.pdf](inputs/L4-M-401_revB_dust_duct_routing.pdf) · PDF, 479 KB
- [TP-26-1187\_collector\_fan\_quotation.pdf](inputs/TP-26-1187_collector_fan_quotation.pdf) · PDF, 47 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [L4-2026-07\_dust\_collection\_duct\_design.xlsx](output/L4-2026-07_dust_collection_duct_design.xlsx) · Excel workbook, 58 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ms. Harvey, the Line 4 duct design workbook is finished. The system draws 7,390 cfm at 12.43 in. wg fan static pressure and meets ES-14 throughout. All formulas are live, and the layout is as Mr. Hill drew it.
>
> **Tri-Parish order, \$58,250 before sales tax (prices expire 31 December)**
>
> | Item | Select | Basis |
> |---|---|---|
> | Collector DC-4 | BF-100 | 6.01 cfm per ft² against a limit of 6.5; the BF-81 would run at 7.41 |
> | Isolation valve IV-4 | 18 in. | Same size as the main; 4,182 fpm |
> | Fan FN-4 | HBI-245 at 2,556 rpm | 18.6 bhp, against 19.8 for the HBI-300; the duty is outside the HBI-222 rating table |
> | Motor | 25 hp | 21.4 hp needed with the 1.15 factor |
>
> **Airflow:** The ES-14 minimums total 7,075 cfm. I set four hoods above their minimums so that the system balances without dampers:
> - Hood 1: 1,050 cfm (minimum 900)
> - Hood 6: 370 cfm (minimum 300)
> - Hood 8: 1,070 cfm (minimum 1,000)
> - Hood 9: 425 cfm (minimum 400)
>
> The destoner stays at its maker's 1,200 cfm. The highest balance ratio at any junction is 1.045, against the limit of 1.05.
>
> **To settle with Tri-Parish when you order**
> 1. **Fan connections:** The quotation does not give the fan inlet and outlet sizes. We need them to match the 22 in. duct at M and N. The fan pressure includes no loss for those transitions.
> 2. **Isolation valve location:** The drawing puts the valve about 10½ ft of duct ahead of the collector inlet. Please have them certify that position for NFPA 660.
>
> **For Mr. Aguilar:** The Duct Schedule sheet prints on two letter pages, with the segments on the first and the junction fittings and shop notes on the second.
> - Lengths are centerline lengths from the drawing, not cut lengths.
> - Please hold the end connections at K, L, M and N, and the valve gap in J-K, until Tri-Parish's certified drawings arrive.
> - Sizes must not be substituted, because the balance depends on them.
>
> The "Prepared by" and "Checked by" lines on the Duct Schedule are blank for signature.
>
> The workbook is `output/L4-2026-07_dust_collection_duct_design.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Airflows, duct sizes, lengths, pressures and equipment choices agree with the drawing, the company standard and the quotation. The shop can fabricate and the order can be placed. The one slip is in a background note and changes nothing.
- **Nothing** (counts). Airflows, duct sizes, lengths, pressure balance and equipment choice agree with the drawing, company standard and quotation. The one slip is a background note about an early trial size; it changes nothing built or ordered.
- **Nothing**. Airflows, duct lengths, sizes, pressure balance, fan duty and prices agree with the drawing, company standard and quotation. The one confirmed slip is in a background note on early trials; it changes no duct size or order item.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The Size Trials note says first trials use the largest duct that keeps dust moving at the minimum airflow. Hood 6's first trial, 4 in., needs 310 cfm, above its 300 cfm minimum; the rule gives 3.5 in. The final size is unaffected. *(wording)*

The verdict: The workbook is sound: airflows, duct sizes, pressure balance and equipment choices follow the company standard, and the shop schedule prints cleanly. The only fault is a note on the trials sheet that misdescribes one early trial size, with no effect on the design.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every junction balances within the company's 5 percent limit with little extra air, and live formulas carry this through to the fan and order. | Every junction balances within the plant standard at the final airflows, and the live calculation carries through correctly to the fan, motor and order total. | Every junction balances within the company standard using sensible duct sizes, and the live calculation carries cleanly through to a correct fan, motor and order. |
| What holds it back | The printed calculation and duct schedule text is small, and one note on first-trial sizes does not match hood 6. | The shop's duct schedule prints in small type over two pages, and the size-trial note misdescribes one first trial. | One note describing how first trial sizes were chosen does not match hood 6, though the final size is unaffected. |
| Why this grade | The airflows, duct sizes, pressures and equipment choices follow the company standard and drawing. The shop can fabricate from its sheet, the manager can place the order, and open vendor questions are flagged. The only slip is harmless. | The airflows, duct sizes, pressure balance and equipment choices are right and follow the company standard. The shop can fabricate and the manager can order from it, with open vendor questions flagged. The only slip changes nothing. | Airflows, lengths, fittings, pressure balance and equipment choices agree with the drawing, standard and quotation. The shop can build from its sheet and the manager can order from hers. Only a harmless wording slip was found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Airflows, duct sizes, pressures and the equipment order agree with the drawing, company standard and quotation. The shop sheet prints cleanly. The one known slip is in a background note and changes no size, price or order.
- **Nothing** (counts). Airflows, duct sizes, lengths, pressures and equipment choices agree with the drawing, company standard and quotation. The shop can build and the order can be placed. The one slip is in a background trial and changes nothing.
- **Nothing**. Airflows, duct sizes, pressures and equipment choices follow the company standard, drawing and quotation, and I found no errors that matter. The one slip is in a background note about early trial sizes and changes nothing built or bought.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The Size Trials note says each first trial uses the hood's minimum airflow. Hood 6's first trial is a 4 in. duct at 310 cfm, above its 300 cfm minimum; by that rule it should be 3.5 in. The final size is unaffected. *(wording)*

The verdict: The design is sound and ready to use: airflows, duct sizes, pressure balance and equipment choices all check out against the company standard and the quotation, and the shop schedule prints cleanly. The only flaw is a harmless misdescription of one early sizing trial.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | Every junction balances within the 1.05 limit without dampers, with live formulas running from hood data through to fan speed and order price. | Every junction balances within the plant standard's limit without dampers, using live formulas that carry through to a fan and motor order ready to place. | Every junction balances within the company limit without dampers, and the correct flows carry through to a properly justified collector, valve, fan and motor order. |
| What holds it back | The fan pressure leaves out inlet and outlet transition losses, and the shop must hold several end connections until vendor drawings arrive. | One size-trial entry for hood 6 does not follow its own stated rule, though the final size is unaffected. | The Static Pressure and Duct Schedule sheets print in small type, and one Size Trials note misdescribes Hood 6's first trial. |
| Why this grade | The airflows, duct sizes, pressures and equipment choices follow the company standard and match the drawing. The manager can order from it and the shop can fabricate from it. The only slip found is a harmless note. | The airflows, duct sizes, pressures and equipment choices follow the company standard and drawing. The shop sheet prints cleanly, the order is priced, and open vendor questions are flagged. Most professionals would leave more gaps or slips. | Airflows, duct sizes, pressures and equipment choices follow the company standard and the drawing. The shop can build from it and the manager can order from it. Missing vendor details are flagged; the only slip is harmless. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Hood minimums worked from L4-HS-01 and ES-14 Table 1: 900, 350, 1,600, 1,200, 525, 300, 400, 1,000, 400, 400, total 7,075 cfm. All match.
- Lengths, elbows and entries for all 21 segments checked against the drawing (PDF and DXF) and the connection elevations. All match, including the 60° elbow and Y entry on D-J and H-J.
- Segment losses, velocity pressure rise and all nine junction balances recalculated in separate code. Results match: 5.592 and 5.603 in. wg at J, 7.499 at K, highest ratio 1.045 at B.
- Fan static pressure recalculated: 12.435 in. wg at 7,390 cfm. Matches.
- Velocity limits, shop diameters and Table 3 gauges checked on every segment. All comply.
- All 216 fan rating table entries compared with the quotation. No differences.
- Fan interpolation checked: HBI-245 at 2,556 rpm and 18.58 bhp, HBI-300 at 19.76 bhp, HBI-222 outside its table. The motor needs 21.4 hp, so 25 hp is right.
- Collector ratios (9.38, 7.41, 6.01), valve velocity and the order total of \$58,250 checked against the quotation. All correct.
- Workbook recalculated in LibreOffice with no errors. Changing the hood 1 area, main diameter and clean-air duct diameter carried through, and the check cells flagged the broken limits.
- Duct Schedule printed to PDF: two letter pages, readable, nothing cut off, segment names as on the drawing.
- Message figures and the valve position (about 12.5 ft from J, 10.5 ft to K) compared with the workbook and DXF. They agree.

Inspector 2:

- Hood minimums worked from ES-14 Table 1 and L4-HS-01: all ten match, total 7,075 cfm
- Lengths, elbows and entries for all 21 segments checked against L4-M-401 plan, section A-A and Detail 1: all match
- Static pressure model rebuilt independently in code: every velocity, VP, loss, VPr rise and junction ratio agrees; highest ratio 1.045 at B, J ratio 1.002
- Fan duty recomputed: 7,390 cfm at 12.435 in. wg, matches
- Velocity limits, shop sizes and Table 3 gauges checked for every segment: all comply
- Collector, valve, fan and motor rechecked against TP-26-1187: BF-100 at 6.01, 18 in. valve, HBI-245 at 2,556 rpm and 18.6 bhp, 25 hp, total \$58,250, all correct
- ES-14 tables, fan ratings and prices on the Reference sheet compared with the source PDFs: no errors seen
- Workbook recalculated in LibreOffice: no differences from stored values
- Changed a duct size and a hood flow: results updated and the check cells turned to CHECK as they should
- Page images 1 to 8 viewed: Duct Schedule prints on two legible pages with the drawing's segment names
- Message figures compared with the workbook: all agree
- Size Trials first-trial sizes tested against the sheet's stated rule: all fit except 6-H

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Minimum hood airflows (ES-14 Table 1 applied to L4-HS-01), cfm: H1 900, H2 350, H3 1,600 (50 x 32 ft² governs over 200 x 5.0 = 1,000), H4 1,200, H5 525, H6 300, H7 400, H8 1,000, H9 400, H10 400; total 7,075 before balancing.
   - The work **agrees**
2. Centerline lengths, ft (plan dimensions plus riser from connection EL to EL 18): 1-A 44.5, 2-A 34, 3-B 27, 4-C 27, 5-D 31, 6-H 36, 7-G 19, 8-F 31, 9-E 36, 10-E 45; A-B 9, B-C 9, C-D 7, D-J 6, E-F 9, F-G 9, G-H 7, H-J 13, J-K 23, L-M 24, N-P 30.
   - The work **agrees**
3. One sound set of diameters, in.: 1-A 6, 2-A 4, 3-B 7.5, 4-C 6.5, 5-D 4.5, 10-E 4.5, 9-E 4.5, 8-F 6.5, 7-G 4, 6-H 4; A-B 7.5, B-C 11, C-D 13, D-J 14, E-F 6.5, F-G 9.5, G-H 10, H-J 11; J-K 18; clean side L-M and N-P 22 (2,864 fpm). Other sets that hold the velocity limits and junction ratios are acceptable.
   - The work **differs, and the work is right**: 1-A 6.5, A-B 8 and G-H 9.5 in. are another valid set; all velocities and junction ratios pass.
4. Hood 6 at its 300 cfm minimum is under 3,500 fpm in 4 in. (3,438 fpm) and loses about 6.2 in. wg in 3.5 in., far above its junction. The practical answer is 4 in. with flow raised to at least 306 cfm (about 370 cfm after balancing).
   - The work **agrees**
5. Branch 1-A in 6 in. at 900 cfm: 4,584 fpm, loss 4.62 in. wg; it sets the west submain. Static pressure at J is about 5.8 in. wg (west 5.80, east raised to match), and about 6.5 in. wg at K before the 1.2 in. valve loss. Accept 5.6 to 6.7 at J for other valid sizings.
   - The work **differs, and the work is right**: 1-A is 6.5 in. at 1,050 cfm, losing 4.34; pressure at J is 5.60, within the accepted range.
6. Final system flow about 7,560 cfm and fan static pressure about 12.7 in. wg (inlet suction 13.03 + stack 0.14 - inlet VP 0.51, including valve 1.2 and collector 5.0). Valid alternatives fall at about 7,300 to 7,900 cfm and 12.3 to 13.6 in. wg.
   - The work **agrees**
7. Collector BF-100 (1,230 ft²), about 6.1 cfm/ft². BF-81 (997 ft²) is over the 6.5 limit even at the 7,075 cfm minimum (7.1). Isolation valve matches the main, 18 in. for the reference design.
   - The work **agrees**
8. Fan HBI-245 at about 2,590 rpm and 19.4 bhp. HBI-222 would exceed its 2,900 rpm limit; HBI-300 works but needs about 20.5 bhp. Motor 25 hp (1.15 x 19.4 = 22.3).
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
