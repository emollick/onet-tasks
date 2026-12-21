# Design cathodic protection for a steel water main

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Materials Engineers](../README.md) › everyday assignment for O\*NET task 9008

> **O\*NET task:** Solve problems in a number of engineering fields, such as mechanical, chemical, electrical, civil, nuclear, and aerospace.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the sacrificial-anode corrosion protection for 4,640 feet of new steel water main, and hand over the calculation, workbook and drawing schedule. |
|:---|:---|
| Employer (invented) | Southland Water & Power Authority, Los Angeles, CA |
| To hand over | Design calculation (PDF), Excel workbook, and completed anode and test station schedule (Excel) |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 20) |
| Left for a person after the AI | **5 minutes**, so 99.5% of a person's time is saved (three judges: 4 minutes, 5 minutes, 5 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Laura Diaz, Manager, Materials & Corrosion Engineering <ldiaz@southlandwaterpower.org>  
> **To:** Tariq Campbell <tcampbell@southlandwaterpower.org>  
> **Cc:** Douglas Wong; Bradley Le; Natalie Thompson  
> **Date:** Tuesday, August 11, 2026, 10:52 AM  
> **Subject:** Florence Unit 4 CP design, need by Friday
>
> Tariq,
>
> Between meetings so quick. Bradley's Unit 4 plans are at 90% and CP-1 is the only sheet still blank. I need you to do the galvanic CP design for the whole unit, Sta. 112+00 to 158+40, per ES 16-42.
>
> Attached: plan sheets, Gabriel and Carlos's four-pin readings, Sophia's soil report, the standard, the approved materials list, and the CP-1 schedule form.
>
> What I need back:
>
> 1. Design calc, PDF, laid out per Section 8 of the standard. Number is CC-26-031, W.O. W-604418. Douglas is checking it, so show the equations and enough of the numbers that he can follow it by hand.
> 2. The Excel workbook behind it, formulas live.
> 3. The CP-1 form filled in (.xlsx): anode groups, test stations, bonds, quantities. Natalie pastes it straight onto the sheet, so it has to be final and match the calc.
>
> Keep it lean. Every hole is a traffic control day on Redfield, so no more anodes or groups than the standard and the windows really call for. And one anode stock number per isolated section please, the yard mixes them up otherwise. Stock items only, Bradley can't wait on a 5-week order. If you picked one layout over another, a line or two in the calc on why is plenty.
>
> Calc and workbook to Douglas, form to Natalie, copy me. All by end of day Friday.
>
> Thanks, running to the next one.
>
> Laura

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Approved\_CP\_Materials\_List\_2026-1.xlsx](inputs/Approved_CP_Materials_List_2026-1.xlsx) · Excel workbook, 8 KB
- [CP-1\_Schedule\_Form.xlsx](inputs/CP-1_Schedule_Form.xlsx) · Excel workbook, 7 KB
- [ES\_16-42\_Rev4\_Galvanic\_CP.pdf](inputs/ES_16-42_Rev4_Galvanic_CP.pdf) · PDF, 10 KB
- [FTL-U4\_Plan\_90pct.pdf](inputs/FTL-U4_Plan_90pct.pdf) · PDF, 13 KB
- [FTL-U4\_Soil\_Resistivity\_Field\_Sheet.xlsx](inputs/FTL-U4_Soil_Resistivity_Field_Sheet.xlsx) · Excel workbook, 7 KB
- [MTL-26-0718\_Soil\_Corrosivity.pdf](inputs/MTL-26-0718_Soil_Corrosivity.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [CC-26-031\_Unit4\_CP\_Calc\_Workbook.xlsx](output/CC-26-031_Unit4_CP_Calc_Workbook.xlsx) · Excel workbook, 99 KB
- [CC-26-031\_Unit4\_Galvanic\_CP\_Design\_Calc.pdf](output/CC-26-031_Unit4_Galvanic_CP_Design_Calc.pdf) · PDF, 315 KB
- [CP-1\_Schedule\_Unit4.xlsx](output/CP-1_Schedule_Unit4.xlsx) · Excel workbook, 8 KB

CC-26-031\_Unit4\_Galvanic\_CP\_Design\_Calc.pdf (the first 2 of 6 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="CC-26-031_Unit4_Galvanic_CP_Design_Calc.pdf, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="CC-26-031_Unit4_Galvanic_CP_Design_Calc.pdf, page 2" width="300"></a>

Covering note. The graders had it too.

> Laura,
>
> The Unit 4 CP design is done: the calc, the workbook behind it and the filled CP-1 form. It needs 26 anodes in six groups, three per isolated section, which is the fewest groups the windows and spacing limits allow.
>
> | Section | Demand | Rated | Coverage | Anodes |
> |---|---|---|---|---|
> | 1: 112+00 to 134+60 | 897.3 mA | 929.0 mA | 103.5% | 11 of 47-310-048 (48D5, H-1 magnesium) |
> | 2: 134+60 to 158+40 | 596.5 mA | 623.3 mA | 104.5% | 15 of 47-320-040 (40D3, high potential magnesium) |
>
> It also takes 14 test stations, two joint bonds, two reference electrodes and one resistor, at AG-2. Everything is a stock item.
>
> **Your decision**
> - Do you want to save two holes in Section 2 by adding a group? Splitting the W-6 group in two would meet demand with 13 anodes instead of 15, but adds a fourth group and a test station. I kept three groups. Changing it means revising the calc and the form.
>
> **For Douglas**
> - **AG-6 station:** its center can't move west of 156+50. There it would take the R-11 soil reading, and Section 2 would fall below demand. The calc lists limits for every group.
> - **AG-2 resistor:** rounding to 0.15 ohm, as the standard requires, gives 24.6 years. It should be trimmed at commissioning to reach 25.
> - **R-4 soil:** it is designed as anaerobic (3.0 mA/sq ft) because of the lab sulfide and redox results.
>
> **Before construction**
> - Pacific Crest Gas and Harbor Basin Pipeline have to install their own test leads at TS-3 and TS-10, so someone needs to contact them.
>
> **Please check**
> - I dated the calc, workbook and form 08/14/2026 under T. Campbell, and left the checker block open. Change the date if it goes out another day.
> - I didn't have Details CP-D1 to CP-D7 or Sheet C-6, so they are cited by number only.
>
> **Two small cleanups I couldn't make**
>
> My last editing step was blocked, so these remain. Neither affects a number.
> - **Workbook:** ordinary "No" answers, and one "Check" heading, are shaded red as if they were failures. All the actual checks read OK.
> - **CP-1 Table 3:** the insulating joints cite CP-D3, which is the test station detail, and the remarks point to Sheet C-6. The workbook lists C-6. Natalie may want C-6 in the Detail column.
>
> Files are in output/:
> - CC-26-031_Unit4_Galvanic_CP_Design_Calc.pdf
> - CC-26-031_Unit4_CP_Calc_Workbook.xlsx
> - CP-1_Schedule_Unit4.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 5 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The design follows the standard, the numbers hold up when recalculated, and the schedule matches the calculation. One drawing reference for the insulating joints is loose, but the note beside each points to the right sheet.
- **Nothing** (counts). The design follows the standard, the numbers check by hand, and the calculation, workbook and form agree on anodes, stations and quantities. One drawing reference for the insulating joints is loose, but the remark beside it gives the right sheet.
- **Nothing**. The design follows the standard, its numbers hold up on recalculation, and the form matches it on locations, parts and quantities. One drawing reference on the form is loose, but the remark beside it names the right sheet.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The CP-1 form lists CP-D3, the test station drawing, as the detail for the four insulating joints. The joints are drawn on sheet C-6, as the workbook says. The remarks beside each entry do point to C-6. *(fact or figure)*

The verdict: The design is sound: demand, anode sizing, spacing, test stations and quantities all check against the standard, and the layout choice is explained. The only fault is a wrong drawing reference for the four insulating joints on the schedule form, which the remarks beside it correct.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | It proves the smallest workable anode layout against every spacing, window and stock limit, with worked numbers a checker can follow by hand. | It proves the leanest compliant anode layout by testing every stocked anode and split, with hand-checkable numbers that match across all three files. | It tests every stocked anode and layout to prove the fewest groups and holes, with numbers a checker can follow by hand. |
| What holds it back | The CP-1 form cites the test station drawing as the detail for the insulating joints, a small fix before it goes on the sheet. | The form cites the test station drawing as the detail for the four insulating joints, a small fix before it goes on the sheet. | The form cites the test station drawing for insulating joints, and a four-group option saving two holes is left in the calculation, not raised with the manager. |
| Why this grade | The design meets the standard, avoids the traps in the soil and layout data, and explains its choices briefly. The form, calculation and live workbook agree. The only confirmed slip is a harmless drawing reference. | The design meets the standard, uses stock parts and keeps holes to a justified minimum. The checker can follow it by hand, and the drawing form matches. The only slip found is one harmless drawing reference. | The design meets the standard, avoids its traps on soil, track setback and spacing, and keeps holes low. Calculation, live workbook and form agree. The only confirmed slip is a harmless drawing reference. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **4 minutes**. The design follows the standard, its numbers agree across all three files, and the layout choice is explained. Only the form, which gets pasted straight onto a construction drawing, carries a wrong reference in four cells.
  - On the drawing schedule form, change the detail reference for the four insulating joints from CP-D3 to sheet C-6, so the drawing points to the right sheet. (4 minutes)
- **5 minutes** (counts). The design follows the standard, its numbers recompute correctly, and the three files agree on quantities and locations. Only the form needs a touch: it goes straight onto a construction drawing and names the wrong detail for four joints.
  - On the drawing schedule form, change the detail reference for the four insulating joints from CP-D3 to sheet C-6 before it is pasted onto the drawing. (5 minutes)
- **5 minutes**. The design follows the standard, its numbers hold up, and the calculation and workbook can go to the checker. The form gets pasted straight onto a construction drawing, so its four wrong drawing references need correcting first.
  - On the drawing schedule form, change the detail reference for the four insulating joints in Table 3 from CP-D3 to sheet C-6, before it is pasted. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The drawing schedule form sends readers to detail CP-D3, a test station drawing, for all four insulating joints. It should cite sheet C-6, as the workbook does. The form was meant to be final for pasting, but went out with this known error. *(fact or figure)*

Slips that would do no harm:

1. The workbook shades ordinary "No" answers and two "Check" headings red, as if they were failed checks. Only real failures should turn red. The covering message mentions this but counts one heading, not two. No numbers are affected. *(layout or craft)*

The verdict: The corrosion protection design is sound: demand, anode choice, layout and quantities all check out, with clear reasons for the layout. The drawing form still needs one correction, because it cites the wrong detail for the four insulating joints.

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
| What it does best | It finds the fewest compliant anodes and groups, avoids the soil and spacing traps, and shows working the checker can follow by hand. | It gets the design right with the fewest groups and the fewest stock anodes for them, and shows the working clearly enough to check by hand. | The design is correct and lean, tests every stocked anode, and explains why 26 anodes in six groups is the fewest that works. |
| What holds it back | The schedule form, meant to be final for pasting, cites the test station detail instead of sheet C-6 for all four insulating joints. | The schedule form, meant to be final, cites the wrong detail for all four insulating joints, and the error was flagged rather than fixed. | The form meant for direct pasting cites the wrong detail for four insulating joints, a known error left for Natalie to fix. |
| Why this grade | The design is correct, lean and well explained, and its figures match across all three files. One wrong drawing reference needs a four-cell fix, and the message says so. Most engineers would leave more to correct. | My recalculation matched the currents and anode counts, and the soil and spacing traps were handled. The wrong drawing reference is disclosed, sits beside a correct remark and takes a minute to fix. Most engineers would slip somewhere costlier. | The engineering checks out when recalculated, avoids the traps in the soil data and is easy to check by hand. Four wrong drawing references need correcting, but the message says so and the remarks column gives the right sheet. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Reworked the Wenner 10-ft and Barnes 5-10 ft resistivity for all 12 survey stations from the field sheet: all match Table 1.
- Checked the anaerobic row (R-3 and R-4 only) and recalculated demand by reach: 897.3 mA and 596.5 mA, both match.
- Recalculated Dwight/Sunde resistance, uncontrolled output, life-limited and rated current for all six groups: 929.0 mA and 623.3 mA, both match.
- Checked the AG-2 resistor: 0.166 ohm calculated, 0.15 ohm to the nearest 0.05, giving 567.1 mA and 24.6 years. Correct and disclosed.
- Ran the anode sizes and counts independently: 11 of 48D5 and 15 of 40D3 high potential are the fewest with three groups. One fewer falls short in each section.
- Checked windows, 1,000 ft and 500 ft spacing, the 200 ft track setback and nearest survey station for every group: all pass, including AG-6 taking R-12 at 156+75.
- Checked the reasons for rejecting W-2, W-4 and W-7, the four-group alternative, the station shift limits and the sensitivity figures: all hold.
- Checked test stations, reference electrodes, bonds and quantities against ES 16-42 Table 4 and the feature table: 14 stations, 2 electrodes, 2 bond sets, 6 shunts and 1 resistor are right.
- Recalculated the workbook in LibreOffice: no value changed and there were no errors. Formulas are live.
- Compared the CP-1 form with the calc and workbook: Tables 1, 2 and 4 agree. Table 3 disagrees with the workbook on the insulating joint detail.
- Viewed all PDF pages and rendered the workbook pages: the figure and equations are legible. Red failure shading appears on ordinary 'No' cells and on headings.

Inspector 2:

- Reworked soil reduction from the field sheet (Wenner 10 ft, Barnes 5-10 ft) for R-1 to R-12: all match, including the anaerobic call at R-3 and R-4
- Recomputed demand by reach: 897.3 mA and 596.5 mA, match
- Recomputed Dwight/Sunde resistance, uncontrolled output, life-limited and rated current for every stocked anode at 2 to 6 per group: the 929.0 and 623.3 mA totals match
- Checked minimum counts: 11 (3+6+2) and 15 (6+3+6) are the fewest with three groups, and three groups is the fewest the windows and spacing allow
- AG-2 resistor: 0.166 ohm calculated, 0.15 set, 24.6 years at that setting; correct
- Checked windows, 1,000 ft and 500 ft spacing, 200 ft track setback and the station-limit table: all correct
- Checked test stations, types, gaps, reference electrodes, bonds and quantities against the C-1 feature table and ES 16-42 Table 4: complete and correct
- Recalculated the workbook in LibreOffice: no value changed and there were no errors; formulas are live
- Compared CP-1 with the calc, workbook and blank form: anodes, stations and quantities agree and cells are values only; the Table 3 detail references do not agree with the workbook
- Viewed all PDF pages, two of the three CP-1 pages and most rendered workbook sheets: legible, but the workbook has false red shading

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Soil reduction (rho = 191.5 x a x R). Wenner at 10 ft, R-1 to R-12: 1992, 1720, 971, 1049, 1448, 2106, 4041, 5285, 6147, 7239, 6281, 5036 ohm-cm. Barnes 5-10 ft layer: 1730, 1482, 841, 907, 1258, 1831, 3543, 4663, 5311, 6250, 5455, 4394 ohm-cm.
   - The work **agrees**
2. Two isolated main-line sections: 112+00 to 134+60 (2,260 ft, 21,892 sq ft) and 134+60 to 158+40 (2,380 ft, 23,054 sq ft). IJ-3 at 151+80 is on an outlet and does not divide the line. Bare fraction 1.5%.
   - The work **agrees**
3. Current density 3.0 mA/sq ft at R-3 and R-4: both anaerobic (sulfides positive, redox -35 and +42 mV); R-4 would be 2.0 on resistivity alone. R-5 stays 2.0 (sulfide trace, redox +165). R-1, R-2, R-6 are 2.0. R-7 to R-12 are 1.5.
   - The work **agrees**
4. Demand with the 1.15 factor: west section 897 mA, east section 597 mA, total 1,494 mA.
   - The work **agrees**
5. Life-limited current at 25 yr = W x 1000 x 0.50 x 0.85 / 219,000 h: 93.2 mA per 48-lb and 77.6 mA per 40-lb magnesium anode. Driving voltage 0.60 V (H-1), 0.80 V (high potential), 0.15 V (zinc). High potential alloy is not permitted in the west section (design resistivity under 3,000 ohm-cm).
   - The work **agrees**
6. West section needs at least three groups (500 ft end and 1,000 ft spacing limits): W-1, W-3 or W-4 (W-2 is more than 1,000 ft from W-5), and W-5 with all anodes east of 132+05 because of the 200 ft traction setback. Leanest: eleven 48D5 H-1 (47-310-048), e.g. 3/6/2 near R-2, R-3, R-6 = 232+559+139 = 929 mA (104%), 6-anode group needs a resistor of about 0.15 ohm. Twelve 40D3 H-1 as 4/4/4 = 311+311+295 = 916 mA (102%) also complies, with resistors about 0.25 and 0.95 ohm.
   - The work **agrees**
7. East section: 40D3 high potential (47-320-040) is the efficient stock choice. Four groups (W-6, W-7, W-8, W-9) need 14 anodes, e.g. 6/4/2/2 = 281+159+85+83 = 609 mA (102%). Three groups (W-6, W-8, W-9) need 16, e.g. 6/5/5 = 608 mA, or 15 if the last group is centered east of 156+50 so that R-12 governs, e.g. 6/4/5 = 621 mA. No resistors needed. Any compliant layout is acceptable with a reason.
   - The work **agrees**
8. Test stations besides one Type A per anode group: Type I at 112+00, 134+60, 151+80, 158+40; Type C at 129+40 and 130+70, each with a stationary reference electrode (DC traction); Type F at 118+60 and 144+80. Total is 8 plus number of groups (14 with six groups, 15 with seven). No Type P needed. Joint bond sets at 134+30 and 158+10 only.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
