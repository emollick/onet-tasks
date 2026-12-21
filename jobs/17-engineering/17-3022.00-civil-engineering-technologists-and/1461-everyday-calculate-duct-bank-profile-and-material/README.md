# Calculate duct bank profile and material quantities

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Civil Engineering Technologists and Technicians](../README.md) › everyday assignment for O\*NET task 1461

> **O\*NET task:** Calculate dimensions, square footage, profile and component specifications, and material quantities, using calculator or computer.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work up the profile, manhole dimensions, bid quantities and material requisition for a 914-foot underground electric duct bank from survey data and company standards. |
|:---|:---|
| Employer (invented) | Penobscot Light & Power Company, Bangor, ME |
| To hand over | Excel calculation workbook and completed material requisition form |
| Time a person needs from scratch | **16 hours** (three estimates: 16, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK REQUEST 26-1187: Civil calculations and material requisition**
>
> **Project:** Odlin Road Substation, Circuit 12 getaway duct bank, Bangor  
> **Requested by:** Ann Lopez, P.E., Supervisor, Civil & Underground Engineering (alopez@penobscotlightpower.com)  
> **Assigned to:** Aaron Payne, Civil Design Technician  
> **Entered:** Mon 11/16/2026  **Due:** Fri 11/20/2026, noon  
> **Charge no.:** 107-3660-26118
>
> Aaron,
>
> Bruce Lucas has set the duct bank alignment and profile. I need the dimensions and quantities worked up from his job data sheet. Two files:
>
> 1. **Calculation workbook (.xlsx)**, containing:
>    - Profile at every centerline shot, profile point and manhole face: existing grade, top and bottom of encasement, bottom of trench, cover, trench depth. Give the grade of each segment.
>    - Clearance at each of the six utility crossings.
>    - Manhole schedule: face stations, elevations, chimney height, riser rings.
>    - Quantity calculations by run for every pay item in Section 33 71 19.
>    - Bid quantity summary, one page, in pay item order. David Clark pastes it into the bid form for C-27-014.
>
> 2. **Form MR-12 (.xlsx)**, completed for all Company-furnished material. It goes to Leticia Rojas in Supply Chain on 11/23. The manholes are 12 weeks out, so it has to be right the first time. Required on site 4/12/2027, deliver to the Odlin Road Substation yard. Leave "Checked by" blank.
>
> Requirements:
>
> - Keep formulas live. Bruce checks every sheet and will trace cells.
> - Show units on every column. Stations to 0.01 ft, elevations to 0.01 ft, volumes to 0.1 CY before bid rounding.
> - Check every point against the UG-210 limits for cover, clearance and slope, and show the result.
> - Do not change the profile. If something does not meet the standard, flag it and leave it.
>
> No cost figures. David is pricing it separately.
>
> A. Lopez
>
> **Attachments:** job data sheet, centerline survey, utility crossing log, UG-210, UG-225, Section 33 71 19 Part 4, blank Form MR-12 with UG stock list

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Form\_MR-12\_material\_requisition.xlsx](inputs/Form_MR-12_material_requisition.xlsx) · Excel workbook, 9 KB
- [Section\_33\_71\_19\_measurement\_payment.docx](inputs/Section_33_71_19_measurement_payment.docx) · Word document, 39 KB
- [UG-210\_encased\_duct\_bank.pdf](inputs/UG-210_encased_duct_bank.pdf) · PDF, 12 KB
- [UG-225\_precast\_manhole\_8x14.pdf](inputs/UG-225_precast_manhole_8x14.pdf) · PDF, 4 KB
- [WR26-1187\_job\_data\_sheet.pdf](inputs/WR26-1187_job_data_sheet.pdf) · PDF, 6 KB
- [WR26-1187\_survey\_2026-10-21.csv](inputs/WR26-1187_survey_2026-10-21.csv) · CSV table, 5 KB
- [WR26-1187\_utility\_crossings.xlsx](inputs/WR26-1187_utility_crossings.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WR26-1187\_civil\_calculations.xlsx](output/WR26-1187_civil_calculations.xlsx) · Excel workbook, 89 KB
- [WR26-1187\_Form\_MR-12.xlsx](output/WR26-1187_Form_MR-12.xlsx) · Excel workbook, 11 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ann,
>
> The calculation workbook and the completed Form MR-12 are ready for Bruce's check. **The profile meets UG-210 at every point**, so nothing is flagged against the standard and the profile is unchanged.
>
> | Check | Least found | Limit | Location |
> |---|---|---|---|
> | Cover, general | 32.9 in. | 30 in. | Ditch, Sta 5+92 |
> | Cover, road and driveway | 42.0 in. | 36 in. | Edge of Odlin Road, Sta 5+80 |
> | Crossing clearance | 14.3 in. | 12 in. | X-4, 12 in. water main |
> | Slope to a manhole | 0.67% | 0.25% | PVI 6+60 to MH-3 |
>
> | Manhole | Riser rings |
> |---|---|
> | MH-1 | 6 in. + 4 in. |
> | MH-2 | 12 in. + 3 in. |
> | MH-3 | 6 in. + 3 in. |
>
> **For you and Bruce to settle before bid**
> 1. **Is "no rock item" still good at the manholes?** Excavation there goes 10.6 to 11.1 ft deep, but the rock probes stopped at 10 ft. The job data sheet also puts groundwater "below 11 ft in all probes," which 10 ft probes can't show. I followed the sheet.
> 2. **Is it acceptable to encase the gas service (X-5, driveway) in flowable fill?** Its clearance is fine at 16.9 in., but the PE pipe sits inside the CDF layer. Pine Tree Natural Gas should confirm.
> 3. **Who covers Sta 9+14 to Pole 41?** Section 33 71 19 stops measuring where the encasement ends. The 4 ft with the riser elbows is in no pay item and not in these quantities.
>
> **Form MR-12**
> - It has 21 lines. "Checked by" is blank.
> - To meet 4/12/2027, the manholes must be ordered by 1/18/2027 and the 5 in. duct by 2/1/2027.
> - I dated the form and the workbook 11/20/2026, the due date. Change that if they go out on another day.
> - The net quantities are typed from the workbook's Material sheet, and the two files are not linked. If Bruce changes anything that affects material, update the form before it goes to Leticia.
>
> **For David:** on Bid Summary, copy A6:D23 and use Paste Special, Values, because the bid quantities are live formulas.
>
> The Index sheet lists the interpretations I used.
>
> Files are in output/:
> - WR26-1187_civil_calculations.xlsx
> - WR26-1187_Form_MR-12.xlsx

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

- **Nothing**. I recalculated the main bid quantities, cover, crossing clearances and material order from the source files, and all matched. Formulas are live, every requested part is there, and site concerns are flagged without changing the design.
- **Nothing** (counts). The trench volumes, cover, clearances and order quantities I recalculated from the source files agree with the workbook and form. Formulas are live, every requested sheet is there, and site concerns are flagged without changing the design.
- **Nothing**. I recalculated the bid quantities, order quantities, clearances and manhole ring sizes from the source files and they all matched. Formulas are live, the order form is complete, and real site concerns are flagged without changing the design.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The elevations, clearances, manhole schedule, bid quantities and material order all match the job's source documents, and the formulas are live and traceable. It also flags useful site questions, such as digging deeper than the rock probes. No mistakes were found.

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
| What it does best | Every bid quantity and requisition line holds up on recalculation, with live, traceable formulas and the standard's easily missed rules applied correctly. | Every bid quantity and material count holds up, with live formulas and built-in cross-checks the reviewing engineer can trace cell by cell. | Every quantity, clearance and manhole dimension is correct, traceable through live formulas, and backed by independent checks such as a full trench volume balance. |
| What holds it back | The requisition's net quantities are typed in rather than linked, and the 15-sheet workbook has some very small print on the wide profile sheet. | Net quantities on the requisition form are typed in by hand, so any later change must be carried across manually. | Net quantities on the requisition form are typed, not linked, and some wide sheets such as Profile and Crossings print very small. |
| Why this grade | I recalculated the trench volumes independently and they matched. The manhole and material order is right the first time, everything requested is there, and it flags real site concerns, such as digging deeper than the rock probes went. | An independent recalculation of the trench, concrete, backfill and surface quantities matched exactly. The common traps were handled correctly, and it flags real site concerns, such as manhole digs going deeper than the rock probes. | Both files are complete and correct, avoiding traps like the storm drain logged to its inside bottom. It also flags real site concerns, such as manholes dug deeper than the rock probes, without altering the design. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. I recalculated the volumes, steel, clearances and cover independently and they matched; the order form agrees with the standards. The only fault is missing column headings on one printed backup page, which changes no figure or decision.
- **Nothing** (counts). The quantities, depths, clearances and order list agree with the survey, standards and payment rules. The only fault is a mislabelled second printed page on a supporting sheet, which changes no figure or order.
- **Nothing**. Recalculated volumes, cover and clearances match, and the order form agrees with the standards and stock list. Open questions are raised plainly. The only known fault is a repeated heading on one printed backup page, which changes nothing.

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. When the riser ring selection sheet is printed, its second page repeats the units row and the first data row instead of the column headings. The columns are unlabelled there and one stray line appears. The ring choices themselves are right. *(layout or craft)*

The verdict: The elevations, clearances, manhole details, bid quantities and material order all hold up against the source files, formulas are live, and useful site questions are raised. The only fault found is a misprinted heading on one backup page. It is ready for the engineer's check.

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
| What it does best | Every quantity, elevation and clearance I recomputed matched, with live formulas, balancing checks and a complete, correct material order form. | Every bid quantity and order line is right, with live formulas an engineer can trace cell by cell back to the source documents. | Quantities, clearances, riser rings and order amounts recompute correctly from the source files, with live formulas a checker can trace. |
| What holds it back | The material form's net quantities are typed in by hand, so a later design change could leave it out of step with the workbook. | Net quantities on the order form are typed rather than linked, and one supporting sheet prints its second page without column headings. | The second printed page of the ring selection sheet lacks column headings, and several wide sheets print in very small type. |
| Why this grade | The bid quantities and material order are right the first time and easy to trace. It also raises three real site questions most technicians would miss. The only confirmed slip is a mislabelled printed page. | An independent recalculation of the main volumes, steel and surface areas matched exactly. The order form is complete, and it raises real site questions, such as digging deeper than the rock probes, that many would miss. | I recalculated the main quantities and checks and they matched. It avoids the usual traps, completes the order form correctly, and raises three real site questions before bid. The only confirmed flaw is a minor print heading. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Recomputed Items 1, 6, 7 and 16 from the raw survey by average end area: 715.19, 227.63, 12.56 and 487.56 CY. All match.
- Recomputed Items 2, 3, 5, 9A-9C and 10-15 by hand: all match before rounding, and the bid rounding follows 4.1 F.
- Recomputed the rebar: 3 laps and 61 ties at Odlin Road, 1 lap and 37 ties at the driveway, 1,408.07 lb in total. Matches; bid 1,410 lb.
- Recomputed cover at the controlling points: 32.86 in. at 5+92, 42.03 in. at 5+80 and 36.0 in. at 9+14. All match, and no point is below its limit.
- Recomputed clearance at all six crossings, including the invert and wall conversion for X-3. Least is X-4 at 14.28 in.; all match and pass.
- Recomputed segment grades and drainage direction: least slope is 0.665%, and every segment drains to a manhole.
- Recomputed manhole faces, rim, roof, floor, chimney and rings: MH-1 6+4, MH-2 12+3, MH-3 6+3. All correct to UG-225.
- Recomputed the MR-12 quantities: duct 327/330, spacers 521/525 and 774/775, conductor 916/925, 41 bells and plugs, tapes, cement, couplings and elbows. All match.
- Checked the MR-12 stock numbers, units, order multiples, header, blank 'Checked by' and order-by dates (1/18/2027 and 2/1/2027): correct.
- Compared the survey data, crossing log and stock list in the submission with the input files cell by cell: no differences.
- Traced formulas through the Profile, Trench Sections, Qty Calc, Qty by Run and Bid Summary sheets: live and pointing to the right cells.
- Rendered both files and looked at the main pages: no ### cells, the bid summary fits one page, and the profile chart matches the data.
- Checked the figures and claims in message.md against the files and inputs: the results tables, probe depth issue, X-5 in CDF, and the 9+14 to 9+18 gap are all supported.

Inspector 2:

- Recomputed the profile at all 52 duct bank points from the survey CSV and job data (grade, top and bottom of encasement, trench bottom, cover, depth): all match. Least cover is 32.9 in. at 5+92 and 42.0 in. at 5+80.
- Recomputed the six segment grades: all match. The flattest is 0.665%, and every segment drains to a manhole.
- Recomputed the six crossing clearances, including the X-3 invert-to-outside-top conversion: 19.9, 17.2, 17.1, 14.3, 16.9 and 21.5 in. All match and all pass.
- Recomputed the manhole schedule (faces, rim, roof, floor, chimney) and tried every riser ring combination: 6+4, 12+3 and 6+3 are correct and use the fewest rings.
- Recomputed Items 1, 2, 3, 5, 6, 7 and 16 by average end area: 715.2, 55.4, 131.9, 180.3, 227.6, 12.6 and 487.6 CY. All match.
- Checked reinforcing steel with 20 ft stock and 30 in. laps: 3 laps at the road, 1 at the driveway, 61 and 37 ties, 1,408.1 lb. Bid quantity of 1,410 lb is correct.
- Recomputed Items 8 to 15 and the bid rounding rules, including 0.5 ton for HMA and 10 lb for steel: all match.
- Recomputed all 21 MR-12 lines against UG-210 notes 12-19, UG-225 note 8 and the stock list order multiples: stock numbers, units, net and order quantities are all correct.
- Checked the MR-12 header, the blank 'Checked by', the order-by dates (1/18/2027 and 2/1/2027) and that the original form text and stock tab are unchanged: all correct.
- Compared the Survey sheet with the source CSV row by row: no differences.
- Traced the formulas: live from the inputs through to Bid Summary, with no hard-coded results found. Checks sheet tests are sound.
- Rendered the workbook and looked at the Index, Bid Summary, Manholes, Ring Select, Profile, Profile Chart, Crossings, Trench Sections and MR-12 pages: readable, units shown, Bid Summary fits one page.
- Checked the statements in message.md (probe depth, groundwater, gas service in the CDF, the 9+14 to 9+18 gap, the results tables) against the inputs and workbook: all true.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The ring-selection printout’s continuation page lacks headings and repeats one row, but the correct selections are clearly summarized in the manhole schedule and requisition.
- **Muse Ember (Meta): nothing**. Ring choices, quantities and ordering are correct on screen and on the manhole and material sheets; only the printed second page of a supporting test sheet repeats a wrong heading row, which changes no decision or order.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Manhole face stations are center +/- 7.67 ft: MH-1 1+34.33 / 1+49.67, MH-2 4+79.33 / 4+94.67, MH-3 8+28.33 / 8+43.67. Trench lengths by run are 134.33, 329.67, 333.67 and 70.33 ft, total 868.0 ft (Type A 464.0, Type B 333.67, Type C 70.33).
   - The work **agrees**
2. Segment grades are -2.02%, -0.67%, -1.89%, +1.78%, +0.67% and +5.09%, all draining to a manhole at more than 0.25%. Minimum cover is 2.74 ft at the ditch, Sta 5+92 (limit 2.5 ft), 3.51 ft in Odlin Road at 5+80 and 3.66 ft in the driveway at 7+00 (limit 3.0 ft). Every point meets UG-210.
   - The work **agrees**
3. Crossing clearances, encasement to outside of pipe: X-1 1.66 ft, X-2 1.43 ft, X-3 1.43 ft (RCP invert 148.42 plus 15 in. plus 2-1/4 in. wall gives top 149.86), X-4 1.19 ft, X-5 1.41 ft, X-6 1.79 ft. All exceed 1.0 ft.
   - The work **agrees**
4. Manhole schedule (rim / top of roof / floor / bottom of encasement / chimney / rings): MH-1 161.60 / 160.05 / 152.38 / 154.88 / 18.6 in. / 6+4 in.; MH-2 157.70 / 155.77 / 148.10 / 150.60 / 23.2 in. / 12+3 in.; MH-3 161.30 / 159.84 / 152.17 / 154.67 / 17.6 in. / 6+3 in. Mortar makes up 0.6, 0.2 and 0.6 in.
   - The work **agrees**
5. Trench volumes, calculated then bid: excavation 715.2 CY (716), bedding 55.4 (56), concrete net of ducts 131.9 (132), select backfill 180.3 (181), common backfill 227.6 (228), CDF 12.6 (13), aggregate base 13.1 (14), surplus 487.6 (488). The layers, with loam, yard stone and HMA in the trench, add up to the excavation.
   - The work **agrees**
6. Other pay items, calculated then bid: rebar 1,408 lb (1,410), from 842.7 ft of #5 with laps and 98 #4 ties at 97 in.; HMA 19.0 mm 8.47 tons (8.5); HMA 9.5 mm 4.67 tons (5.0); sawcut 152 LF; loam and seed 555.1 SY (556); yard stone 73.3 SY (74); manholes 3 EA; duct bank LF 464 / 334 / 71.
   - The work **agrees**
7. Requisition, duct items: 6,346 ft of 5 in. duct (1,215 + 2,979 + 2,010 + 142) plus 3% is 327 lengths, order 330; couplings 9; end bells 41; plugs 41; base spacers 521, order 525; intermediate spacers 774, order 775; 36 in. radius elbows 2; adapters 2; cement 22 qt.
   - The work **agrees**
8. Requisition, other items: 4/0 copper 916 ft, order 925; warning tape 1,666 ft, 2 rolls; pull tape 6,606 ft, 3 rolls; 8x14 manholes, frames and hardware kits 3 each; ground rods and connectors 6 each; riser rings 12 in. x 1, 6 in. x 2, 4 in. x 1, 3 in. x 2. No contractor-furnished material is listed.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
