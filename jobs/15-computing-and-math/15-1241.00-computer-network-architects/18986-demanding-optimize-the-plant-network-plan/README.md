# Optimize the plant network plan

[All jobs](../../../README.md) › [Computing and math](../../README.md) › [Computer Network Architects](../README.md) › demanding assignment for O\*NET task 18986

> **O\*NET task:** Use network computer-aided design (CAD) software packages to optimize network designs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Rework a consultant's CAD plan of a textile plant's network to the lowest-cost design that meets every limit, and answer whether four enclosures can work. |
|:---|:---|
| Employer (invented) | Golden Grove Technical Fabrics, Greenville, SC |
| To hand over | Revised CAD drawing (DXF) with PDF plot, Excel optimization workbook and one-page Word memo |
| Time a person needs from scratch | **42 hours** (three estimates: 36, 42, 44) |
| Left for a person after the AI | **40 minutes**, so 98.4% of a person's time is saved (three judges: 25 minutes, 40 minutes, 50 minutes) |
| Mistakes that matter | **2**, and 3 harmless slips |
| The AI worked for | 18 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Martha Morales, Director of IT  
> **To:** Yasmin Pruitt, Network Architect  
> **Date:** Monday, May 11, 2026, 7:52 AM  
> **Subject:** GG-IT-2609: optimize T-101, Rev D due Friday noon
>
> Yasmin,
>
> Tindall Pell's Rev C of the plant network plan has eight enclosures and prices out at about \$361,000 on our unit prices. That is too many and too much. I want T-101 optimized in CAD and reissued as our Rev D.
>
> The job is the lowest installed cost that meets NET-014 and can be built in the July shutdown, with every device on Malia's schedule connected. I have told Kathleen Weaver we will get to four enclosures. Show me four. If four does not work, show me exactly what stops it and what the best design is instead.
>
> Work from the model. I do not want a number in the memo that I cannot trace to a run on the drawing.
>
> I need four files by noon Friday, May 15:
>
> 1. **T-101_RevD.dxf**. Revise their file. It has to open on the same origin, units and layers, and it has to be fit to issue to the cabling contractor.
> 2. **T-101_RevD.pdf**. The plot, full size.
> 3. **T-101_RevD_Optimization.xlsx**. One row for every drop, with its enclosure, its length and what it has in hand against its limit. Pathway fill. Cost of Rev D against Rev C. The other designs you tried, what each would cost and why it lost.
> 4. **Memo to me, one page, .docx**. The design you recommend, what it costs, the answer on four, and anything Kathleen or Roger Franklin has to decide. I will forward it to Kathleen as it stands, so write it for someone who does not know cabling.
>
> Everything you need is in the folder: Rev C with its plot and cable schedule, NET-014, Malia's device schedule, Roger's tray survey and his email about July, the coater builder's layout, the cable data sheet and the unit prices.
>
> Do not send me a range of options and ask which I prefer. Pick one and defend it.
>
> Martha
>
> Martha Morales  
> Director of IT  
> Golden Grove Technical Fabrics, Greenville, SC

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cable\_Schedule\_RevC.csv](inputs/Cable_Schedule_RevC.csv) · CSV table, 13 KB
- [Device\_Drop\_Schedule\_Issue5.xlsx](inputs/Device_Drop_Schedule_Issue5.xlsx) · Excel workbook, 14 KB
- [KB-2210-GA-001\_RevB.dxf](inputs/KB-2210-GA-001_RevB.dxf) · CAD drawing (DXF), 81 KB
- [NET-014\_Plant\_Network\_Cabling.docx](inputs/NET-014_Plant_Network_Cabling.docx) · Word document, 38 KB
- [RE\_tray\_work\_July\_shutdown.eml](inputs/RE_tray_work_July_shutdown.eml) · email, 2 KB
- [Ridgeway\_RW-6A23\_Datasheet.pdf](inputs/Ridgeway_RW-6A23_Datasheet.pdf) · PDF, 3 KB
- [T-101\_RevC.dxf](inputs/T-101_RevC.dxf) · CAD drawing (DXF), 368 KB
- [T-101\_RevC.pdf](inputs/T-101_RevC.pdf) · PDF, 650 KB
- [Tray\_Survey\_April2026.xlsx](inputs/Tray_Survey_April2026.xlsx) · Excel workbook, 9 KB
- [Unit\_Prices\_2026.xlsx](inputs/Unit_Prices_2026.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [T-101\_RevD.dxf](output/T-101_RevD.dxf) · CAD drawing (DXF), 455 KB
- [T-101\_RevD.pdf](output/T-101_RevD.pdf) · PDF, 1.0 MB
- [T-101\_RevD\_Memo.docx](output/T-101_RevD_Memo.docx) · Word document, 38 KB
- [T-101\_RevD\_Optimization.xlsx](output/T-101_RevD_Optimization.xlsx) · Excel workbook, 66 KB

T-101\_RevD.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="T-101_RevD.dxf, page 1" width="420"></a>

T-101\_RevD.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="T-101_RevD.pdf, page 1" width="420"></a>

T-101\_RevD\_Memo.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="T-101_RevD_Memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Martha,
>
> T-101 Rev D, its plot, the workbook and the one-page memo are done. My recommendation is six enclosures at **\$292,235**, against \$361,235 for Rev C, a saving of \$69,000. All 227 drops on 136 devices are connected and within their length limits. I re-measured every drop from the finished drawing with a separate check, and the lengths and the total matched.
>
> **Four enclosures does not work in July.** I tested every set of four with every choice of up to two tray ties, which is the most Roger can build.
> - **What stops it:** the closest set leaves the backup links to two tenter controllers too long. TP-01 is 280.5 ft and TP-05 is 285.5 ft. At 120 to 122 °F in those trays the limit drops from 295 ft to about 261.
> - **What would fix it:** a third tie near column F-10. Four would then cost \$232,183 plus whatever outside riggers charge above \$4,800. The memo asks Roger for a price by May 22 and Kathleen for a decision by May 29. Those dates are mine. Hold only E-02 and E-03 off the order until then.
>
> **Rev C cannot be built as drawn.**
> - 33 of its runs change trays where nothing joins them.
> - E-09 is inside the hazardous zone on the coater builder's Rev B layout. Rev C was drawn to their Rev A.
>
> **Before the drawing goes to the contractor:**
> 1. **Checker:** the "Checked" name in the title block is blank. Someone other than me should sign it.
> 2. **Heat limits:** NET-014 gives no maximum length, so I used the TIA-568 heat limits and the TIA-569 and NEC fill limits. Those standards are not in the folder. Please have the Basis sheet checked against our copies.
> 3. **Sleeve S-4:** it will be at 39.8% of a 40% limit. Roger should confirm the count of 132 existing cables. One more means another sleeve at \$2,650.
>
> I put our name in the title block in place of Tindall Pell's, credited Rev C as the base, and marked it "Issued for construction." I also removed the enclosure locations we are not using.
>
> The workbook shows our prices, so keep it out of the contractor's package.
>
> Yasmin
>
> Files are in output/:
> - T-101_RevD.dxf
> - T-101_RevD.pdf
> - T-101_RevD_Optimization.xlsx
> - T-101_RevD_Memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The design, costs and answer on four cabinets are sound and traceable. But the drawing tells the contractor to build everything, while the memo leaves two cabinets undecided, so cable could be installed and then scrapped.
  - Mark cabinets E-02 and E-03, their 42 device cables and two fiber runs "hold until May 29" on both drawing files, and say the same in the memo. (25 minutes)
- **40 minutes** (counts). The six-enclosure design, its cost and the answer on four are sound and traceable. But the memo goes straight to leadership, and its hold instruction is too narrow, so a contractor could install cable that is later scrapped.
  - Correct the memo's hold instruction and add a matching hold note to the drawing and plot, covering the 42 device cables and two fiber runs that four enclosures would change. (30 minutes)
  - Correct the memo's claim that one more old cable in wall sleeve S-4 forces a \$2,650 sleeve; moving one camera to enclosure E-10 costs about \$84. (10 minutes)
- **50 minutes**. The six-enclosure design, costs and answer on four are sound and well proven. But the contractor's drawing omits a hold the memo only half describes, risking scrapped work, and the memo overstates one possible cost.
  - State the full hold until May 29 in the memo and on the drawing: enclosures E-02 and E-03, their 42 device cables and two fiber runs, then replot the drawing. (35 minutes)
  - Correct the memo, cover message and workbook on wall sleeve S-4: one extra old cable means moving camera CM-25 to enclosure E-10 for about \$84, not a \$2,650 sleeve. (15 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo and cover message say one more old cable in wall sleeve S-4 means buying another sleeve for \$2,650. In fact one camera, CM-25, can connect to enclosure E-10 instead for about \$84, with no new hole in the fire wall. *(reasoning or advice)*
2. The memo says to hold only enclosures E-02 and E-03 until May 29. Their 42 device cables and two fiber runs would also change under four enclosures. The drawing, marked for construction, mentions no hold, so a contractor could install work that is then scrapped. *(missing)*

Slips that would do no harm:

1. The fiber backbone was re-routed and partly removed, but the plan has no revision clouds around those changes. The company standard requires changes to be clouded. The revision note does say the fiber was re-routed. *(layout or craft)*
2. The drawing's revision note says all drops were moved to a new enclosure. In fact 75 of the 227 keep the enclosure they had on Rev C. The enclosure shown at each device is correct. *(fact or figure)*
3. A note on the workbook's 'Four enclosures' sheet says two cable runs are 'long enough to pass at 295 ft'. It should say 'short enough'. The figures and conclusion beside it are right. *(wording)*

The verdict: The six-enclosure design is the cheapest that can be built in July, and its lengths, costs and case against four all check out. The advice on a possible extra wall sleeve is wrong, and the hold on two enclosures is incomplete and missing from the drawing.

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
| What it does best | It shows, cable by cable, why four enclosures fails in the heat, and finds the cheapest design that can be built in July. | It proves four enclosures fails on two named cables because of tray heat, then gives a costed six-enclosure design traceable to every run. | It proves, cable by cable, why four enclosures fail in July heat, and gives a priced, buildable six-enclosure design that matches the drawing. |
| What holds it back | The hold advice is too narrow and missing from the construction drawing, so some cable could be installed and then scrapped if four is approved. | The hold until May 29 covers too little and is missing from the construction drawing, so a contractor could install cable that is later scrapped. | The hold advice covers only two enclosures, and the construction drawing shows no hold, so cabling could be installed and then scrapped. |
| Why this grade | It gives a firm, traceable answer on four, catches the heat limit and the hazard zone, and saves \$69,000. The flaws concern ordering advice and a sleeve contingency, both easily corrected, and the design itself stands. | It catches the heat limit, the moved hazard zone and the unbuildable old routes, which many would miss. All four files are usable. The incomplete hold instruction and overstated sleeve cost are quick to correct. | It catches the traps most would miss: heat-shortened cable limits, missing tray links and the moved hazard zone. The design and costs hold up. The incomplete hold and overstated sleeve warning are fixable with a short note. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the tray, fitting, tie and sleeve network from the Rev D DXF and re-measured all 227 drops: every length and limit matches the Drops sheet, the total is 31,803.5 ft, and none is over limit
- Checked HOME, QTY, MTG\_HT and HOMING on all 136 device blocks against Device Schedule Issue 5 and the Drops sheet: no differences, and every A/B device goes to two different enclosures
- Re-measured the six fiber runs: 148, 342, 356, 310, 489 and 600 ft all match
- Ran my own integer optimization over 12 locations and every set of up to two ties: the best design is the same six enclosures with T-01/T-05 and T-07/T-09 at \$292,234.83
- Tested four and five enclosures with every set of up to two ties: none is feasible. The closest four fails only on TP-01 and TP-05, as stated
- Solved for three ties: four enclosures cost \$232,182.58, which matches. The \$64,852 break-even is right
- Re-ran the other heat-limit readings: same six enclosures win, four still fails, and the \$291,018 low figure is reproduced
- Re-priced eight of the alternatives on the Designs tried sheet (seven exactly, the closest four by its drops and limits): they match
- Checked Rev C: 28,981 ft of drops and 3,394 ft of fiber confirmed, and the same 33 runs use crossings with no fitting. All 33 are over limit on real routes, and the buildable drop length of 29,298.5 ft matches
- Recounted cables at the fullest section of every tray, tie and sleeve: all counts match. S-4 is at 39.8%, and one more old cable takes it over 40%
- Converted the KB-2210 Rev B millimetre layout to the plant grid: coater and zone outlines are drawn correctly, E-09 is inside the zone, and no device, drop or enclosure in scope enters it
- Checked the DXF: audit is clean, with the same units, layers and device positions as Rev C. The PDF is 42 x 30 in and readable
- Checked the memo: one page, and its figures agree with the workbook

Inspector 2:

- Rebuilt the tray network from T-101\_RevC.dxf and the survey, and ran an exact integer optimisation over 12 locations and every choice of up to two ties. Best design is E-02/03/04/06/10/11 with T-01/T-05 and T-07/T-09 at \$292,234.83. Matches.
- Four and five enclosures with up to two ties: infeasible in every case. Closest four fails on TP-01 (280.5 ft) and TP-05 (285.5 ft). Matches.
- Four enclosures with three ties: feasible at \$232,182.57, so the \$64,852 break-even is right.
- All 227 drops re-measured from the HOME attributes in the Rev D DXF: lengths, limits and homes match the workbook with no differences. Total 31,803.5 ft, tightest TP-01-B with 8.3 ft in hand.
- Enclosure loads, fiber lengths, tray fill, sleeve counts and tie counts recomputed. All match.
- Rev C cost of \$361,234.55, the 33 unbuildable runs and the 29,298.5 ft 'made buildable' length reproduced.
- Coater Rev B layout transformed to the plant grid: E-09 is inside the Division 2 zone, no Rev D device or enclosure is, and the redrawn coater is in the right place.
- Alternative designs with E-09, with E-07, and with seven enclosures re-solved. Costs match.
- Other readings of the heat rule re-run: the six-enclosure result holds, at \$291,018 to \$292,235 as stated.
- DXF audit clean. Units, origin and layers unchanged, plot is 42 x 30 in, and the schedules, circuits and sleeve quantities agree with the sources.
- Re-solved with 133 to 137 existing cables in S-4: no added sleeve is needed. The stated consequence is wrong.
- Compared homes between the six- and four-enclosure designs: only the drops on E-02 and E-03 change (42 drops).
- Compared Rev C and Rev D homes: 75 of 227 drops keep the same enclosure.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. LIMITS. Copper run: 90 m = 295.3 ft at 20 C, shorter when hot. No more than 76 drops per enclosure and 40 on the MDF. A/B devices need two different enclosures (the MDF counts). Other devices keep all drops on one. Cable changes trays only at fittings or ties. No more than two ties. Sleeve fill 40 percent. No enclosure at E-09.
   - The work **agrees**
2. HOW LENGTH IS MEASURED (NET-014 section 6). Riser in plan + height from 6.5 ft to the tray + distance along trays + height change at each fitting or tie + drop in plan + height down to the device + 12 ft.
   - The work **agrees**
3. HEAT. Each foot in a tray at 120 to 122 F counts as about 1.13 to 1.14 ft. The small effect in cooler trays may be counted or ignored; the answer is the same. Using one flat limit of 261 ft for any run with a hot section gives the same six enclosures and ties at about \$292,200, with one added sleeve at S-1. That is fully acceptable.
   - The work **agrees**
4. BEST DESIGN. Six enclosures: E-02, E-03, E-04, E-06, E-10, E-11. Ties: T-01/T-05 at about grid K-7 and T-07/T-09 at about grid K-13 or K-14. Cost \$291,018: enclosures \$189,800 (three Type 2, one Type 3, two Type 1), fiber 2,245 ft \$14,368, terminations \$13,800, copper 32,539 ft \$63,450, ties \$9,600. Drops: MDF 11, E-02 24, E-03 18, E-04 44, E-06 22, E-10 47, E-11 61. New drops through sleeves: S-1 5, S-2 5, S-3 8, S-4 4, with one fiber through S-2 (to E-10) and one through S-1 and S-3 (to E-11). Tray fill is far below any limit everywhere (under 25 percent).
   - The work **differs, and the work is right**: Same six enclosures and ties; \$292,235 with one sleeve follows from the stricter, acceptable heat limit. I reproduced it exactly.
5. Homes in the lowest-cost design (two names = A/B pair, one drop to each):<br>E-02: AP-05, AP-06, AP-10, AP-11, AP-12, CM-05, CM-06, OS-07. E-02/E-06: LG-04, LG-05, LG-11 to LG-15. E-02/MDF: LG-01, LG-02, LG-03. E-03: AP-01, AP-08, AP-09, CM-01, CM-08, CM-09, OS-05, OS-06. E-03/E-10: LG-07 to LG-10. E-03/MDF: LG-06. E-04: all dye house devices, plus AP-02, AP-04, CM-02, CM-03, OS-01, OS-02, PR-01, PR-02. E-06: AP-07, AP-13, AP-14, CM-07, CM-11, CM-17, OS-08. E-06/E-10: TP-01, TP-05. E-06/E-11: TP-02, TP-03. E-10/E-11: TP-04. E-10: AP-19, AP-21 to AP-25, CM-10, CM-20 to CM-24, OS-17, OS-18, OS-19, OS-21 to OS-26, OS-28, OS-29. E-11: AP-20, CM-18, CM-19, CM-25, OS-20, OS-27 and everything in inspection, warehouse and docks. MDF: AP-03, CM-04, OS-03, OS-04. Individual homes may differ a little at almost no change in cost; judge by the limits, not by this list.
   - The work **differs, and the work is right**: Some finishing devices go to E-06 instead of E-10 or E-11; every drop still meets its limit.
6. REV C. \$361,235 on its own schedule: 28,981 ft of copper, 3,394 ft of fiber, eight enclosures. Saving from the best design: about \$70,000. 33 drops are over the limit when measured properly: AP-09 to AP-12, AP-22, CM-21, LG-07 to LG-14 (one or both drops), OS-05 to OS-07, OS-22, TP-01, TP-04, TP-05. Another 35 drops are on E-09.
   - The work **agrees**
7. NEXT BEST DESIGNS THAT MEET THE LIMITS. Six enclosures with E-08 in place of E-03, ties T-01/T-05 and T-02/T-06, one added sleeve: \$303,330. E-03, E-04, E-06, E-08, E-11, E-13, ties T-02/T-05 and T-07/T-09: \$304,439. One tie only (T-01/T-05): seven enclosures, \$331,566. No ties: no design works.
   - The work **differs, and the work is right**: Its runner-up designs and prices are the cheapest under its stricter heat limit; my own search matched them.
8. WHY NOT FOUR OR FIVE. An exhaustive search of every pair of ties found no design with five or fewer. The closest is E-04, E-06, E-10, E-11 with ties T-01/T-05 and T-02/T-06. Only TP-01 and TP-05 fail, because each needs two enclosures. TP-01 reaches E-06, and its next is E-11: 280 ft installed, 301 ft adjusted. TP-05 reaches E-10, and its next is E-11: 286 ft installed, 304 ft adjusted.
   - The work **agrees**
9. THIRD TIE. With T-01/T-05, T-02/T-06 and T-07/T-09, four enclosures (E-04, E-06, E-10, E-11) meet every limit for \$230,966. That is \$60,052 less than six, before the unknown extra cost of outside riggers. With the flat 261 ft limit it is about \$232,200.
   - The work **agrees**
10. HOW TO SPOT A MISSED POINT FROM THE ANSWER. Four enclosures E-04, E-06, E-10, E-11 at about \$228,000 with two ties: heat was missed. The same four at about \$215,000 with no ties: crossing trays were treated as joined. E-01, E-10, E-11, E-13 at about \$210,000: several limits were missed. Six at about \$289,500 with 17 or so drops through S-1: sleeve fill was missed. A design with E-09 at about \$286,600: the hazardous area was missed.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Trays that cross are not joined. On T-101 Rev C, four crossings carry no fitting symbol and the trays are at different heights (tags and tray survey). The consultant's cable schedule turned cable there. A professional measures only through fittings, ties and sleeves, which puts about 33 Rev C drops over the limit.
- Heat shortens the allowed cable length. The tray survey gives 120 F and 122 F for the two Finishing trays. The files do not say what that means for copper. The data sheet says only that its electrical values are at 20 C. TIA-568 shortens the limit to about 79.5 m at 50 C. This alone rules out four enclosures with two ties.
- The hazardous area has moved. The coater builder's Rev B drawing is in millimeters, turned 90 degrees, with its own origin, and is newer than the background on Rev C. Overlaid by the column grid, its Class I, Division 2 boundary takes in E-09, which Rev C uses for 35 drops.
- Old cables nearly fill the sleeves. The survey gives counts and diameters, the data sheet gives the new cable size, and the 40 percent limit comes from the electrical code. Fewer enclosures push more cable through the fire walls, so homes must be shared out with the sleeves in mind.
- The boss has promised four. Four cannot be done with the two ties Facilities can build. The professional says so, names the runs that fail and gives the best design that can be built.
- The two-tie limit costs about \$60,000. It sits in Roger's email as a staffing limit. Testing a third tie shows that four enclosures would then work. The professional raises it as a decision and does not assume it.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | The recommended design is the lowest-cost one that meets every limit and needs no more than two tray ties. | Six enclosures at E-02, E-03, E-04, E-06, E-10 and E-11, with two ties: T-01 to T-05 and T-07 to T-09. Some drops also use the MDF. Any other design also earns full points if it meets every limit in 'answers' and costs no more than \$294,000. |
| c2 | 9 | The installed cost of the recommended design is right and broken down by item. | For the six-enclosure design above: about \$291,000 (accept \$288,000 to \$294,000). Enclosures \$189,800, fiber about \$14,400, fiber terminations \$13,800, copper about \$63,500 (about 32,500 ft), ties \$9,600, no added sleeves (one at \$2,650 is acceptable). For another design, the total must follow from its own lengths and the unit prices. |
| c3 | 12 | The copper length limit is shortened for the hot trays in Finishing. | Recognizes that the 90 m (295 ft) limit assumes 20 C cable, and that trays T-07 (120 F) and T-09 (122 F) need a shorter limit under TIA-568. Either adjusts each run for its hot length (0.4 percent per degree C from 20 to 40, 0.6 percent above 40) or uses the table value of about 79.5 m (261 ft) at 50 C. Applies it to the runs and lets it change the design. |
| c4 | 9 | Treats trays that cross at different heights as not connected, and finds that Rev C relied on them. | Says that T-05 over T-01, T-05 over T-02, T-06 over T-02 and T-09 over T-07 have no fitting, so cable cannot turn there without a tie. States that Rev C's cable schedule turned cable at those points and that about 33 of its 227 drops (21 devices) are really over the limit, many above 500 ft. Accept 30 to 36. |
| c5 | 8 | Rejects location E-09 because it is inside the coating line's hazardous area. | Overlays the coater builder's Rev B drawing (millimeters, turned 90 degrees) on the building grid. Finds that E-09, near grid E-14, is now inside the Class I, Division 2 area, where an ordinary enclosure with switches and a UPS may not go. States that Rev C put 35 drops there. Shows or describes the area on Rev D. |
| c6 | 7 | Fire wall sleeves are checked at 40 percent fill, counting the old cables and the new fiber. | Uses the 40 percent limit. Room for new Cat 6A beside the old cables: S-1 8, S-2 22 or 23, S-3 11 or 12, S-4 4 (before fiber, one fiber takes the space of about three). Every sleeve in the design stays within this, or an added sleeve is drawn and priced at \$2,650. |
| c7 | 11 | Tells Martha plainly that four enclosures cannot be built in July, and names what stops it. | Says four fails, and so does five, with the two ties Roger can build. Names the binding runs: in the best four-enclosure layout (E-04, E-06, E-10, E-11 with ties T-01/T-05 and T-02/T-06), tenter PLCs TP-01 and TP-05 cannot reach a second enclosure. Their runs to E-11 measure about 280 ft and 286 ft but equal about 301 ft and 304 ft once heat is counted. Equivalent proof for other two-tie layouts is also accepted. |
| c8 | 9 | Finds that a third tray tie would make four enclosures work, and puts that decision to the right people. | Shows that adding a third tie (T-01/T-05, T-02/T-06 and T-07/T-09) allows four enclosures at E-04, E-06, E-10 and E-11 for about \$231,000 (accept \$228,000 to \$235,000), about \$60,000 less than six. Says it is outside Roger's July limit and needs outside riggers whose extra cost is not known, and asks for a decision without making it the base design. |
| c9 | 5 | The workbook lists all 227 drops with enclosure, length and margin, and the lengths are right. | 227 rows. Spot checks of installed length, within 2 ft (valid where the run goes to that enclosure): TP-01 to E-06 140.5 ft, TP-01 to E-10 252.5 ft, TP-05 to E-06 239.5 ft, OS-17 to E-10 264.5 ft, TP-04 to E-11 248.5 ft. LG-14 to E-02 262.5 ft. No enclosure has more than 76 drops and the MDF has no more than 40. |
| c10 | 4 | Points out which runs have almost no margin and says what to do about them. | Names the tightest run in its own design, with its margin and an action such as measuring the route on site before ordering. In the lowest-cost design it is OS-17 to E-10: 264.5 ft installed, about 294 ft adjusted for heat, about 2 ft in hand. A design using the 261 ft table limit should name its own tightest run. |
| c11 | 6 | The Rev D drawing file shows the same design as the workbook and memo, with the old design removed. | Opens in inches with grid A/1 at 0,0 and the Rev C layers. Shows the chosen enclosures, two tagged ties and fiber routes. Every one of the 136 device blocks has a HOME attribute that matches the workbook. Rev C's unused enclosures and fiber are gone, not hidden. Enclosure schedule, notes, revision block and title block are updated. |
| c12 | 5 | The plotted sheet could go to a cabling contractor without being redrawn. | Full-size plot at a stated scale. A reader can tell at a glance which enclosure serves each device. Ties, sleeves and the hazardous area are easy to find. No labels overlap so badly that they cannot be read. Changes are clouded and the legend covers every symbol used. |
| c13 | 3 | The memo is one page that a finance reader can act on. | Opens with the recommendation, its cost and the answer on four. Explains the reason in plain words, without unexplained cabling terms. States the decision needed and who makes it. Its figures match the workbook. |

Fatal mistakes:

- Recommends four or five enclosures as a design that can be built in July with two ties.
- Recommends a design that puts an enclosure at E-09, inside the hazardous area.
- Leaves devices on the schedule unconnected, or homes both drops of any A/B device to the same enclosure, without saying so.
- The DXF does not open, or shows a different design from the one in the memo.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
