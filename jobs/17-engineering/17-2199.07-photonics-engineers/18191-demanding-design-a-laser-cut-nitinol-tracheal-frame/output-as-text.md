# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TF-16-100\_revA\_cut\_pattern.dxf

[Open the file](output/TF-16-100_revA_cut_pattern.dxf) · CAD drawing (DXF), 267 KB

```
Drawing with 265 objects on the layers 0, Defpoints, EDGE_ASCUT, BEAM_PATH, PIERCE, REF
Text in the drawing:
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
29
30
31
32
33
34
35
36
37
38
39
40
41
42
43
44
45
46
47
48
49
50
51
+X, toward collet. Tube axis is parallel to X
+Y, round the tube (seen from outside)
SEAM Y = 0
SEAM Y = pi x 3.500 = 10.996
X = 0, free end
TF-16-100 REV A (for first-piece check)   Frame, tracheal, 16 mm, as-cut flat pattern, full turn, seen from outside. Scale 1:1, mm
Tube NT-3500-320, mill lot K7719 only, 3.500 OD x 0.320 wall. Do not use lot K8102 (Af 44 C).  Station 5, set F-22, argon 5 bar, kerf 0.026 at OD, already in BEAM_PATH
9 rings, 12 crowns, 4 bridges per gap stepped one crown. Strut 0.330 at the ends to 0.190 at mid-strut, at the OD. Etch and electropolish 10 min at 21 C after shape setting
Cut in PIERCE number order, 1 to 51. Cuts named Relief and Parting split the scrap so it lifts off; they touch no strut
```

## TF-16\_design\_memo.docx

[Open the file](output/TF-16_design_memo.docx) · Word document, 344 KB

#### TF-16: the design, and one change from the signed inputs

To: Heather Goldberg Cc: Minh Snyder, Henry Cox 17 April 2026

[TABLE]

##### What I chose, and why

TF-14 showed the trade-off. Build A was strong and broke. Build C ran 12 frames out of 12 to ten million coughs, but at TF-16 size it would give only about 3 N/cm. TF-16 has to be as gentle on its crowns as C and twice as strong.

- **Thicker tube:** 3.50 x 0.320 mm, lot K7719. A thicker wall adds force without adding cough strain. Henry’s 38 m of TF-14 tube is too thin for this.

- **Shaped struts:** 9 rings of 12 crowns. Finished struts are 0.290 mm wide at the ends and 0.150 mm in the middle, with extra metal at the crown tips. This spreads each cough along the strut instead of loading the crown, where all seven returned TF-14 frames broke.

- **Station 5, set F-22, standard 10 minute etch:** the laser leaves 0.002 mm of recast at the bore and the etch takes off 0.011 mm. TF-14 kept about 0.003 mm of recast, and six of the seven returned frames cracked from it.

|                                | **Needed**                             | **Expected**                             |
|--------------------------------|----------------------------------------|------------------------------------------|
| **Closing force at 12.0 mm**   | 5.8 N/cm or more                       | 6.5 (6.1 to 6.9 within the width limits) |
| **Strain range in each cough** | 0.78 % or less (what build C survived) | 0.75 % (0.72 to 0.78)                    |
| **Length at 14.0 mm**          | 60 to 64 mm                            | 62.4 mm                                  |
| **Sheath**                     | 9 Fr                                   | 11 Fr: not met                           |

All 12 requirements are on sheet 1 of the workbook. The other eleven are met or expected to be.

##### What I ruled out

- **9 Fr.** The best frame that packs and stays under the strain limit gives 4.5 N/cm. Wider struts would give the force, but packed that small their neighbouring crowns would overlap by about 0.09 mm. That crown check is mine and goes further than LCR-07, which only looks at the gap between struts.

- **10 Fr.** It works on paper: 6.3 N/cm at 0.77 %. That leaves almost no room on cough life, and for the dog the sheaths differ by only 0.34 mm. It is the fallback if Isabella refuses 11 Fr, and would need a new pattern.

- **Plain straight struts.** On the simple scaling rule they pass through 11 Fr. But a strut that wide leaves a tight inside corner at the crown, and strain there rises to about 1.1 %.

- **The other 3.50 x 0.320 lot, K8102.** It is soft at body temperature. Please keep it away from this job.

- **Station 2.** The argon set needs nearly the longest etch allowed to clear its recast. The oxygen and nitrogen sets leave cracked or hard skins.

##### How sure I am

**Force: about 9 in 10.** The sums fit all three TF-14 builds within 2 %, and two separate methods agree within 4 % on TF-16. **Cough life: about 8 in 10 that every bench frame reaches ten million.** These are my judgement, not statistics. The strain figure comes from a small crown model I made. It matches Julie’s TF-14 results within 2 %, but it is simpler than hers, and no frame with shaped struts has ever been on our bench. The margin under build C is only 4 %, so strut width must hold to ± 0.005 mm, tighter than TF-14.

##### Before one goes in a dog

1.  **First piece, week of 27 April:** sizes, five sections with no recast, one marker fitted, and one frame through the 11 Fr sheath and out again. The rest of the lot waits for this.

2.  **Force on at least six frames:** every one at 5.8 N/cm or more at 12.0 mm, closing.

3.  **Cough test, 14.0 to 11.6 mm, on 22 of the 24 bench frames** (the other two are for sections): ten million cycles, no fracture. One run takes 4.6 days, so please ask M. Ward how many frames CR-1 holds and whether it takes this size. If the runs are not finished by the second week of June, the first cases move.

4.  **Julie checks the crown strain** on her own model when she is free in mid-May.

A single fracture stops the June cases. Passing all 22 would show that at least 87 % of frames last (95 % confidence). That is needed, but it is not proof, so I would follow the first ten dogs closely.

##### What I need from you

- **Isabella’s yes, then a signed change to R8,** before the lot is cut. Please also confirm that an 11 Fr dilator exists; I found no dilator sizes in the folder.

- **A. Pruitt’s agreement to an oval marker hole.** The beam points at the tube axis, so a round hole comes out only 0.66 mm wide at the bore, and the 0.80 mm marker would not go in. My hole is 0.815 mm there, but 1.01 mm at the outside face, over the 0.84 mm on the marker sheet.

- **A tube order by about 8 May.** After the pilot, lot K7719 lasts about four and a half weeks at 25 frames a week, and the mill quotes 12 weeks.

- **A decision on TF-14.** If it is still cut with set Q-14 and the 10 minute etch, every frame is likely to keep recast at the bore. Set F-08 on Station 5 is already qualified for that tube and should clear it.

(picture)

Cough strain along the inside edge. TF-16 stays under the level build C survived; a plain straight strut does not.

(picture)

The full pattern as cut: one turn of the tube, 68 mm long with the marker eyelets.

## TF-16\_sizing\_and\_cut\_sheet.xlsx

[Open the file](output/TF-16_sizing_and_cut_sheet.xlsx) · Excel workbook, 573 KB

**Sheet: 1 Requirements**

| TF-16: each requirement and what I expect |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| DI-TF16 rev B. Expected figures are calculated, not measured. The pilot frames have to confirm them. |   |   |   |   |   |   |
| No. | Requirement | Needed | Expected | Result | Why I expect it | Where |
| R1 | Outside diameter, free, 37 C | 16.0 mm ± 0.3 | 16.0 mm | Meets | Set to 16.04 mm, etch takes 0.04. TF-14 frames came out 13.87 to 14.15 on a 14.0 target | Sheet 7 |
| R2 | Airway | 14.0 mm | 14.0 mm | Meets | Frame is 2 mm over the airway, as TF-14 is |   |
| R3 | Length at 14.0 mm, eyelets not counted | 62 mm ± 2 | 62.4 mm | Meets | Same length formula gives TF-14 within 0.1 mm of its drawing | Sheet 3, step 4 |
| R4 | Length change, loaded to 14.0 mm | 8 % or less | 3.9% | Meets | From the 11 Fr bore | Sheet 3, step 4 |
| R5 | Closing force at 12.0 mm, 37 C | 5.8 N/cm or more | 6.5 N/cm | Expect to meet | Two separate sums give 6.5 and 6.8. Within the width limits it runs 6.1 to 6.9 | Sheets 3, 4, 9 |
| R6 | Cough life, 14.0 to 11.6 mm | 10 million cycles, no fracture | 0.75 % strain range | Expect to meet; not proven | Build C ran 12 of 12 to 10 million at 0.78 %, with recast still on it. No life figure can be promised from a calculation | Sheets 3, 4, 9 |
| R7 | Neighbouring crowns at 14.0 mm | 3.8 mm or less | 3.67 mm | Meets | 12 crowns | Sheet 3, step 4 |
| R8 | Delivery | 9 Fr sheath | 11 Fr sheath (YV-DS-11) | NOT MET | No 9 Fr design reached both R5 and R6. Best found is 4.5 N/cm. Needs Isabella's agreement and a change to the inputs | Sheets 3, 5 |
| R9 | Markers | 4 or more TM-080 each end, evenly spaced | 4 each end, 90° apart | Meets, with a note | Hole is oval. It is in the PDS-31 size range along the tube; round the tube it is 1.010 outside, 0.815 at the bore | Sheet 2 |
| R10 | Material | ASTM F2063, superelastic in the airway | Lot K7719, Af 16 C | Meets | 21 C below body temperature. Lot K8102, same size, is Af 44 C and must not be used | Sheet 8 |
| R11 | Ring to ring connection | 3 or more bridges, even, none in line | 4 per gap, stepped one crown | Meets | Same pattern as TF-14. Checked in the DXF | DXF |
| R12 | Finished edges | Electropolished, no recast left | 0.002 mm made, 0.011 mm removed | Meets | Station 5, set F-22, 10 minute cycle. Confirm by section on the first piece | Sheet 6 |
| House rules (LCR-07) |   |   |   |   |   |   |
|   | Rule | Needed | Expected | Result |   |   |
|   | Narrowest slot as cut | 0.065 mm or more | 0.128 mm | Meets |   |   |
|   | Packed gap between struts | 0.030 mm or more | 0.092 mm | Meets |   |   |
|   | Finished bridge length | 0.40 mm or more | 0.45 mm | Meets |   |   |
|   | Etch removal on every surface | 0.010 mm or more | 0.011 mm at the bore | Meets |   |   |
|   | Metal round the marker hole (PDS-31) | 0.15 mm or more | 0.158 mm | Meets |   |   |
|   | Marker against strut wall (PDS-31) | Proud by 0.02 mm or less | 0.28 marker in 0.289 wall | Check on first piece |   |   |

**Sheet: 2 Inputs and sizes**

| Inputs and chosen sizes |   |   |   |
|---|---|---|---|
| Yellow cells are typed in. Everything else in the workbook is calculated from them, apart from the crown-model results on sheets 4 and 5, which are marked. |   |   |   |
| Duty |   |   |   |
| Item | Value | Unit | Source |
| Set outside diameter, 37 C | 16 | mm | DI-TF16 R1 |
| Airway | 14 | mm | R2 |
| Diameter where force is judged | 12 | mm | R5 |
| Force needed, closing direction | 5.8 | N/cm | R5. The closing curve is the one that resists the airway; the opening curve is about half as high |
| Cough, open end | 14 | mm | R6 |
| Cough, closed end | 11.6 | mm | R6 |
| 11 Fr sheath bore, minimum (YV-DS-11) | 3.17 | mm | PDS-31. Outside diameter 3.67 |
| 9 Fr sheath bore, minimum (YV-DS-09) | 2.5 | mm | PDS-31 |
| 10 Fr sheath bore, minimum (YV-DS-10) | 2.85 | mm | PDS-31 |
| Tube and laser |   |   |   |
| Item | Value | Unit | Source |
| Tube outside diameter | 3.5 | mm | NT-3500-320, mill lot K7719, Af 16 C. Not K8102: Af 44 C, so not superelastic at body temperature |
| Tube wall | 0.32 | mm | Tube stock sheet |
| Kerf at the outside | 0.026 | mm | Set F-22, Station 5 |
| Recast at the bore edge | 0.002 | mm | Set F-22 |
| Etch and electropolish time | 10 | min | LCR-07 standard cycle |
| Removed per side at the outside edge | 0.02 | mm | 2.0 µm/min per side, etch log (sheet 6) |
| Removed per side at the bore edge | 0.011 | mm | 1.1 µm/min per side, etch log (sheet 6) |
| TF-16 sizes as cut (at the outside diameter) |   |   |   |
| Item | Value | Unit | Why |
| Crowns per ring | 12 |   | Fewest that meets R7, and divides by 4 for bridges and markers |
| Rings | 9 |   | Gives 62 mm |
| Strut length L, crown centre to crown centre | 5.75 | mm | Sheet 3 |
| Strut width at the ends | 0.33 | mm | Sheet 3 |
| Strut width at mid-strut | 0.19 | mm | Thinner in the middle, where there is least bending. Spreads the cough over the strut |
| Extra metal at the crown tip, along the tube | 0.16 | mm | Outer arc centre moved 0.160 outward. Stiffens the tip, where TF-14 broke |
| Bridges per gap | 4 |   | R11 needs 3; TF-14 has 4 |
| Bridge width | 0.24 | mm | TF-14 has 0.220 on a thinner tube |
| Bridge length, crown edge to crown edge | 0.41 | mm | Finishes at 0.450 |
| Sizes that follow |   |   |   |
| Item | Value | Unit | How |
| Crown centreline radius | 0.2291 | mm | Quarter of the crown spacing on the tube |
| Bore to outside ratio | 0.8171 |   | Side walls point at the tube axis, so everything measured round the tube shrinks by this at the bore |
| Finished wall | 0.289 | mm |   |
| Finished strut width at the ends, outside | 0.29 | mm |   |
| Finished mid-strut width, outside | 0.15 | mm |   |
| Finished strut width at the ends, bore | 0.2477 | mm |   |
| Finished mid-strut width, bore | 0.1333 | mm |   |
| Finished bridge length | 0.45 | mm | LCR-07: 0.40 or more |
| Narrowest slot as cut | 0.1281 | mm | LCR-07: 0.065 or more (2.5 x kerf) for this set |
| Slot at mid-strut as cut | 0.2681 | mm |   |
| Ring length as cut | 6.8581 | mm |   |
| Frame length as cut, eyelets not counted | 65.0033 | mm | Matches the DXF |
| Marker eyelet |   |   |   |
| Item | Value | Unit | Why |
| Hole along the tube, as cut | 0.785 | mm | Finishes 0.825, inside 0.81 to 0.84 (PDS-31) |
| Hole round the tube, as cut, outside | 0.97 | mm | Drawn long so the bore side still lets the 0.80 marker in |
| Eyelet along the tube, as cut | 1.205 | mm |   |
| Eyelet round the tube, as cut, outside | 1.41 | mm |   |
| Finished hole along the tube | 0.825 | mm | Must be 0.81 to 0.84 |
| Finished hole round the tube, outside | 1.01 | mm | Wider than PDS-31 at the outside face only. See memo |
| Finished hole round the tube, bore | 0.8146 | mm | Must be 0.81 or more for the marker to enter |
| For comparison: bore width if a round 0.785 hole were cut | 0.6635 | mm | The 0.80 marker would not go in |
| Least finished metal round the hole | 0.1578 | mm | PDS-31: 0.15 or more |

**Sheet: 3 Sizing steps**

| From TF-14 to TF-16, step by step |   |   |   |   |
|---|---|---|---|---|
| Step 1. What TF-14 tells us (averages from sheet 11) |   |   |   |   |
|   | Build A | Build B | Build C | Comment |
| Closing force at 12.0 mm (2 mm below set), N/cm | 4.9883 | 7.9667 | 1.44 |   |
| Closing force at 10.0 mm (4 mm below set), N/cm | 9.7917 | 15.6083 | 2.86 | R5 for TF-16 is 4 mm below its set size, so the 10.0 mm row is the fair comparison |
| Opening force at 12.0 mm, N/cm (not used) | 2.65 | 4.245 | 0.7667 | R5 asks about resisting closure, so this is the wrong curve |
| Middle (median) life, cycles | 800000 | 350000 | 10000000 | C: 12 of 12 stopped at 10,000,000 unbroken |
| Cough strain range, % (SIM-0412) | 1.47 |   | 0.78 | Limit I work to: 0.78 %. Nothing between 0.78 and 1.47 has been tested, so I do not read between them |
| Step 2. The scaling rule, and does it fit all three builds? |   |   |   |   |
| Force per cm goes with wall x width³ x (set - diameter) / (crowns x L³), times rings per cm. Strain range goes with width x diameter change / (crowns x L²). Width is taken at mid-wall for force. |   |   |   |   |
|   | Build A | Build B | Build C | Comment |
| Width at mid-wall, mm | 0.1912 | 0.2233 | 0.1913 | Metrology averages |
| Strut length L, mm | 4 | 4 | 5.5 |   |
| Rings | 11 | 11 | 8 |   |
| Frame length at 12.0 mm, calculated | 52.5345 | 52.9195 | 50.7513 | Drawing says 52.5, 52.9 and 50.8, so the length formula is right |
| Frame length at 10.0 mm, calculated | 53.6395 | 54.0245 | 51.3179 |   |
| Constant K = force ÷ rule | 627538 | 632475 | 625839 | The three agree within 2 %, so the rule holds for width and length. Wall, crown count and size were not varied on TF-14 |
| Strain of A predicted from C, % | 1.4747 |   |   | SIM-0412 says 1.47 |
| Step 3. Straight struts first: can they meet force and cough life in each sheath? |   |   |   |   |
| Wide straight struts on the 0.320 wall tube, as strong as 0.78 % allows on the simple rule, with rings to make about 62 mm. |   |   |   |   |
|   | 9 Fr | 10 Fr | 11 Fr | Comment |
| Strut length L, mm | 6.2 | 6.85 | 7 |   |
| Finished width, outside, mm | 0.254 | 0.31 | 0.324 |   |
| Rings | 9 | 8 | 8 |   |
| Width at mid-wall, mm | 0.2361 | 0.287 | 0.2997 |   |
| Strain range by the simple rule, % | 0.7795 | 0.7794 | 0.7801 | Set to the 0.78 % limit |
| Force at 12.0 mm by the simple rule, N/cm | 4.6931 | 5.6773 | 5.9325 | Need 5.8. Through 9 Fr it is about a fifth short |
| Gap between struts at the bore, packed, mm | 0.0333 | 0.0334 | 0.0639 | LCR-07: 0.030 or more. Tightest at the bore |
| Strain range with crown effect, % | 0.869 | 1.055 | 1.12 | From the crown model. All three fail the 0.78 % limit: the simple rule misses the tight inside corner |
| Step 4. The shape I chose: strut thinner in the middle, crown tip thicker |   |   |   |   |
| Bending is greatest at the ends of a strut and nil in the middle. Taking metal from the middle makes the whole strut share the cough; adding metal at the crown tip stiffens the one place TF-14 broke. Sheet 4 does the sum. |   |   |   |   |
|   | Value | Limit | Margin | How |
| K for the station-by-station sum, average of A, B, C | 478245 | 0.008 |   | Column C is the spread across A, B and C |
| Force at 12.0 mm, beam sum, N/cm | 6.7711 | 5.8 | 0.1674 | Live, from sheet 4 |
| Force at 12.0 mm, crown model, N/cm | 6.52 | 5.8 | 0.1241 | Typed in from the crown model, calibrated on the same bench forces. Lower of the two, so this is the figure I quote |
| Cough strain range, % | 0.7469 | 0.78 | 0.0425 | Sheet 4, finest mesh |
| Highest strain packed in the sheath, % | 3.9926 | 7.1 | 0.4377 | Strain follows diameter change (SIM-0412). Compared with build A in its 9 Fr sheath, which is released |
| Length at 14.0 mm, mm | 62.4377 | 60 to 64 |   | Same formula that matched TF-14 |
| Length packed in the sheath, mm | 64.9928 |   |   |   |
| Length change, sheath to 14.0 mm | 0.0393 | 0.08 |   |   |
| Crown to crown round the ring at 14.0 mm, mm | 3.6652 | 3.8 |   |   |
| Packed gap between struts at the bore, mm | 0.0916 | 0.03 |   | LCR-07 |
| Packed gap between neighbouring crowns at the bore, mm | 0.0566 | 0.03 |   | My stricter check, taking crowns as rigid. TF-14 has 0.007 and loads |
| The same gap if this frame went in 9 Fr, mm | -0.1189 | 0.03 |   | Negative: the crowns would overlap |
| Recast left at the bore edge, mm | 0 | 0 |   | 0.002 made, 0.011 removed |

**Sheet: 4 Strut and crown**

| Strut and crown bending, station by station |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Half a crown and half a strut, treated as a bent beam. Mid-wall widths. "Bend" is the sideways force times its arm; strain = 6 x force x arm / width². Fully live. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | TF-14 A |   |   | TF-14 B |   |   | TF-14 C |   |   | TF-16 straight |   |   | TF-16 as drawn |   |   |
| Strut length L | 4 |   |   | 4 |   |   | 5.5 |   |   | 7 |   |   | 5.75 |   |   |
| Tube OD | 3.2 |   |   | 3.2 |   |   | 3.2 |   |   | 3.5 |   |   | 3.5 |   |   |
| Tube wall | 0.24 |   |   | 0.24 |   |   | 0.24 |   |   | 0.32 |   |   | 0.32 |   |   |
| End width, outside | 0.2 |   |   | 0.235 |   |   | 0.2 |   |   | 0.324 |   |   | 0.29 |   |   |
| End width, bore | 0.1824 |   |   | 0.2116 |   |   | 0.1826 |   |   | 0.2754 |   |   | 0.2477 |   |   |
| Mid width, outside | 0.2 |   |   | 0.235 |   |   | 0.2 |   |   | 0.324 |   |   | 0.15 |   |   |
| Mid width, bore | 0.1824 |   |   | 0.2116 |   |   | 0.1826 |   |   | 0.2754 |   |   | 0.1333 |   |   |
| Extra at tip | 0 |   |   | 0 |   |   | 0 |   |   | 0 |   |   | 0.16 |   |   |
| Set diameter | 14 |   |   | 14 |   |   | 14 |   |   | 16 |   |   | 16 |   |   |
| Crowns | 12 |   |   | 12 |   |   | 12 |   |   | 12 |   |   | 12 |   |   |
| Mid-wall crown radius | 0.1937 |   |   | 0.1937 |   |   | 0.1937 |   |   | 0.2081 |   |   | 0.2081 |   |   |
| End width, mid-wall | 0.1912 |   |   | 0.2233 |   |   | 0.1913 |   |   | 0.2997 |   |   | 0.2688 |   |   |
| Mid-strut width, mid-wall | 0.1912 |   |   | 0.2233 |   |   | 0.1913 |   |   | 0.2997 |   |   | 0.1416 |   |   |
| Strut angle, rad | 0.3769 |   |   | 0.3769 |   |   | 0.2685 |   |   | 0.2439 |   |   | 0.2995 |   |   |
| Station | width | arm | arm²/width³ x step | width | arm | arm²/width³ x step | width | arm | arm²/width³ x step | width | arm | arm²/width³ x step | width | arm | arm²/width³ x step |
| crown 0.0 | 0.1912 | 1.982 | 4.3329 | 0.2233 | 1.982 | 2.72 | 0.1913 | 2.7938 | 9.3765 | 0.2997 | 3.5543 | 4.3192 | 0.4288 | 2.8937 | 0.9365 |
| crown 0.1 | 0.1912 | 1.9806 | 17.3074 | 0.2233 | 1.9806 | 10.865 | 0.1913 | 2.7922 | 37.4621 | 0.2997 | 3.5524 | 17.2591 | 0.4269 | 2.892 | 3.7937 |
| crown 0.2 | 0.1912 | 1.9765 | 8.6177 | 0.2233 | 1.9765 | 5.4099 | 0.1913 | 2.7873 | 18.6655 | 0.2997 | 3.547 | 8.6031 | 0.421 | 2.887 | 1.9703 |
| crown 0.3 | 0.1912 | 1.9697 | 17.1171 | 0.2233 | 1.9697 | 10.7456 | 0.1913 | 2.7792 | 37.1152 | 0.2997 | 3.538 | 17.119 | 0.4114 | 2.8788 | 4.1991 |
| crown 0.4 | 0.1912 | 1.9603 | 8.4773 | 0.2233 | 1.9603 | 5.3217 | 0.1913 | 2.7681 | 18.4097 | 0.2997 | 3.5256 | 8.4998 | 0.3983 | 2.8674 | 2.2957 |
| crown 0.5 | 0.1912 | 1.9485 | 16.7505 | 0.2233 | 1.9485 | 10.5154 | 0.1913 | 2.7542 | 36.4494 | 0.2997 | 3.5101 | 16.8503 | 0.382 | 2.8531 | 5.153 |
| crown 0.6 | 0.1912 | 1.9344 | 8.2544 | 0.2233 | 1.9344 | 5.1818 | 0.1913 | 2.7376 | 18.0063 | 0.2997 | 3.4917 | 8.3371 | 0.3629 | 2.836 | 2.9692 |
| crown 0.7 | 0.1912 | 1.9182 | 16.2336 | 0.2233 | 1.9182 | 10.1909 | 0.1913 | 2.7187 | 35.5175 | 0.2997 | 3.4708 | 16.4746 | 0.3415 | 2.8166 | 7.0293 |
| crown 0.8 | 0.1912 | 1.9002 | 7.9648 | 0.2233 | 1.9002 | 5.0001 | 0.1913 | 2.6978 | 17.4868 | 0.2997 | 3.4476 | 8.1278 | 0.3183 | 2.795 | 4.2743 |
| crown 0.9 | 0.1912 | 1.8805 | 15.6022 | 0.2233 | 1.8805 | 9.7945 | 0.1913 | 2.6753 | 34.3915 | 0.2997 | 3.4227 | 16.0213 | 0.2939 | 2.7717 | 10.6805 |
| crown 1.0 | 0.1912 | 1.8596 | 3.8141 | 0.2233 | 1.8596 | 2.3944 | 0.1913 | 2.6515 | 8.4454 | 0.2997 | 3.3964 | 3.9441 | 0.2688 | 2.747 | 3.4256 |
| strut 0.00 | 0.1912 | 1.8596 | 16.491 | 0.2233 | 1.8596 | 10.3525 | 0.1913 | 2.6515 | 46.0269 | 0.2997 | 3.3964 | 24.9925 | 0.2688 | 2.747 | 18.6112 |
| strut 0.05 | 0.1912 | 1.7666 | 59.5325 | 0.2233 | 1.7666 | 37.3725 | 0.1913 | 2.5189 | 166.157 | 0.2997 | 3.2266 | 90.2229 | 0.2625 | 2.6096 | 72.1898 |
| strut 0.10 | 0.1912 | 1.6736 | 26.7154 | 0.2233 | 1.6736 | 16.771 | 0.1913 | 2.3863 | 74.5636 | 0.2997 | 3.0568 | 40.4878 | 0.2561 | 2.4723 | 34.8693 |
| strut 0.15 | 0.1912 | 1.5806 | 47.659 | 0.2233 | 1.5806 | 29.9187 | 0.1913 | 2.2538 | 133.018 | 0.2997 | 2.8869 | 72.2283 | 0.2497 | 2.3349 | 67.0795 |
| strut 0.20 | 0.1912 | 1.4877 | 21.1085 | 0.2233 | 1.4877 | 13.2512 | 0.1913 | 2.1212 | 58.9144 | 0.2997 | 2.7171 | 31.9904 | 0.2434 | 2.1976 | 32.1004 |
| strut 0.25 | 0.1912 | 1.3947 | 37.1048 | 0.2233 | 1.3947 | 23.2931 | 0.1913 | 1.9886 | 103.561 | 0.2997 | 2.5473 | 56.2331 | 0.237 | 2.0602 | 61.0916 |
| strut 0.30 | 0.1912 | 1.3017 | 16.1612 | 0.2233 | 1.3017 | 10.1454 | 0.1913 | 1.856 | 45.1063 | 0.2997 | 2.3775 | 24.4926 | 0.2307 | 1.9229 | 28.871 |
| strut 0.35 | 0.1912 | 1.2087 | 27.8698 | 0.2233 | 1.2087 | 17.4957 | 0.1913 | 1.7235 | 77.7854 | 0.2997 | 2.2077 | 42.2373 | 0.2243 | 1.7855 | 54.1439 |
| strut 0.40 | 0.1912 | 1.1158 | 11.8735 | 0.2233 | 1.1158 | 7.4538 | 0.1913 | 1.5909 | 33.1394 | 0.2997 | 2.0378 | 17.9946 | 0.2179 | 1.6482 | 25.1461 |
| strut 0.45 | 0.1912 | 1.0228 | 19.9541 | 0.2233 | 1.0228 | 12.5265 | 0.1913 | 1.4583 | 55.6925 | 0.2997 | 1.868 | 30.2409 | 0.2116 | 1.5108 | 46.1859 |
| strut 0.50 | 0.1912 | 0.9298 | 8.2455 | 0.2233 | 0.9298 | 5.1762 | 0.1913 | 1.3257 | 23.0134 | 0.2997 | 1.6982 | 12.4962 | 0.2052 | 1.3735 | 20.915 |
| strut 0.55 | 0.1912 | 0.8368 | 13.3577 | 0.2233 | 0.8368 | 8.3855 | 0.1913 | 1.1932 | 37.2818 | 0.2997 | 1.5284 | 20.2439 | 0.1989 | 1.2361 | 37.2381 |
| strut 0.60 | 0.1912 | 0.7438 | 5.2771 | 0.2233 | 0.7438 | 3.3128 | 0.1913 | 1.0606 | 14.7286 | 0.2997 | 1.3586 | 7.9976 | 0.1925 | 1.0988 | 16.2181 |
| strut 0.65 | 0.1912 | 0.6509 | 8.0806 | 0.2233 | 0.6509 | 5.0727 | 0.1913 | 0.928 | 22.5532 | 0.2997 | 1.1887 | 12.2463 | 0.1861 | 0.9614 | 27.4674 |
| strut 0.70 | 0.1912 | 0.5579 | 2.9684 | 0.2233 | 0.5579 | 1.8634 | 0.1913 | 0.7954 | 8.2848 | 0.2997 | 1.0189 | 4.4986 | 0.1798 | 0.8241 | 11.1992 |
| strut 0.75 | 0.1912 | 0.4649 | 4.1228 | 0.2233 | 0.4649 | 2.5881 | 0.1913 | 0.6629 | 11.5067 | 0.2997 | 0.8491 | 6.2481 | 0.1734 | 0.6867 | 17.3292 |
| strut 0.80 | 0.1912 | 0.3719 | 1.3193 | 0.2233 | 0.3719 | 0.8282 | 0.1913 | 0.5303 | 3.6822 | 0.2997 | 0.6793 | 1.9994 | 0.1671 | 0.5494 | 6.2031 |
| strut 0.85 | 0.1912 | 0.2789 | 1.4842 | 0.2233 | 0.2789 | 0.9317 | 0.1913 | 0.3977 | 4.1424 | 0.2997 | 0.5095 | 2.2493 | 0.1607 | 0.412 | 7.8402 |
| strut 0.90 | 0.1912 | 0.186 | 0.3298 | 0.2233 | 0.186 | 0.207 | 0.1913 | 0.2651 | 0.9205 | 0.2997 | 0.3396 | 0.4998 | 0.1543 | 0.2747 | 1.9666 |
| strut 0.95 | 0.1912 | 0.093 | 0.1649 | 0.2233 | 0.093 | 0.1035 | 0.1913 | 0.1326 | 0.4603 | 0.2997 | 0.1698 | 0.2499 | 0.148 | 0.1373 | 1.1156 |
| strut 1.00 | 0.1912 | 0 | 0 | 0.2233 | 0 | 0 | 0.1913 | 0 | 0 | 0.2997 | 0 | 0 | 0.1416 | 0 | 0 |
| Give (sum of last column) | 454.292 |   |   | 285.189 |   |   | 1191.86 |   |   | 625.405 |   |   | 634.509 |   |   |
| Side force index per mm of diameter | 0 |   |   | 0 |   |   | 0 |   |   | 0 |   |   | 0 |   |   |
| Highest straight-beam strain per mm of diameter, % | 0.3905 |   |   | 0.4561 |   |   | 0.2096 |   |   | 0.207 |   |   | 0.196 |   |   |
| Crown model: how much worse the inside of the crown is than the straight-beam figure |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The beam sum above cannot see strain crowding on the tight inside of a crown. For that I ran a small two-dimensional elastic finite-element model of the same half crown and half strut. It is not a replacement for SIM-0412: linear elastic, so no superelastic plateau, no contact, one layer at a time. … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case |   | Crown model, raw %, 2.4 mm cough |   | SIM-0412 % |   | SIM / model |   | Corrected % |   | Straight-beam % |   | Crown peak factor |   |   |   |
| TF-14 A |   | 1.441 |   | 1.47 |   | 1.0201 |   | 1.4611 |   | 0.9373 |   | 1.5588 |   |   |   |
| TF-14 C |   | 0.774 |   | 0.78 |   | 1.0078 |   | 0.7848 |   | 0.5031 |   | 1.56 |   |   |   |
| TF-16 straight |   | 1.1045 |   |   |   |   |   | 1.1199 |   | 0.4969 |   | 2.2539 |   |   |   |
| TF-16 as drawn |   | 0.7366 |   |   |   |   |   | 0.7469 |   | 0.4705 |   | 1.5874 |   |   |   |

… (5 more rows in the original file)

**Sheet: 5 Options**

| What I looked at and ruled out |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Same model for every row. Yellow figures are typed in from the crown model. Force needed 5.8 N/cm; strain range 0.78 % or less; crown gap 0.030 mm or more. |   |   |   |   |   |   |   |   |   |   |   |
| Option | Tube | Sheath | Strut L | Ends | Middle | Rings | Force N/cm | Strain range % | Strut gap mm | Crown gap mm | Verdict |
| TF-14 build A, set to 16 mm | 3.20 x 0.240 | 9 Fr | 4 | 0.2 | 0.2 | 13 | 10.9125 | 1.5343 | 0.0905 | 0.007 | Strong, but at the strain range that broke in the field and on the bench |
| TF-14 build B, set to 16 mm | 3.20 x 0.240 | 9 Fr | 4 | 0.235 | 0.235 | 13 | 17.2727 | 2.0026 | 0.0608 | -0.0227 | Stronger still, breaks sooner |
| TF-14 build C, set to 16 mm | 3.20 x 0.240 | 9 Fr | 5.5 | 0.2 | 0.2 | 10 | 2.995 | 0.8037 | 0.0905 | 0.007 | Survives, but half the force needed |
| Best straight strut on TF-14 tube | 3.20 x 0.240 | 9 Fr | 6.25 | 0.258 | 0.258 | 9 | 3.7917 | 0.9667 | 0.0412 | -0.0423 | Too weak and over the strain limit. The 38 m in stock does not help here |
| Best straight strut, thicker tube | 3.50 x 0.320 | 9 Fr | 6.2 | 0.254 | 0.254 | 9 | 4.7507 | 0.8687 | 0.0333 | -0.0894 | Too weak, and crowns would overlap |
| Best shaped strut on TF-14 tube | 3.20 x 0.240 | 9 Fr | 4.743 | 0.194 | 0.14 | 11 | 4.3668 | 0.7756 | 0.0956 | 0.0121 | Survives, about a quarter short on force |
| Best shaped strut, thicker tube | 3.50 x 0.320 | 9 Fr | 4.223 | 0.145 | 0.14 | 13 | 4.4636 | 0.7666 | 0.1224 | -0.0004 | Same. The most I found through 9 Fr, with crowns just touching |
| Shaped strut in 9 Fr, crown overlap ignored | 3.50 x 0.320 | 9 Fr | 5.36 | 0.257 | 0.167 | 9 | 6.8014 | 0.8032 | 0.0309 | -0.0919 | Strong enough, close on strain, and passes the LCR-07 strut gap as written. But neighbouring crowns would overlap by 0.09 mm, so it would not pack |
| Straight strut, 10 Fr | 3.50 x 0.320 | 10 Fr | 6.85 | 0.31 | 0.31 | 8 | 5.742 | 1.0545 | 0.0334 | -0.0436 | Over the strain limit at the crown, just short on force |
| Straight strut, 11 Fr | 3.50 x 0.320 | 11 Fr | 7 | 0.324 | 0.324 | 8 | 5.9994 | 1.1199 | 0.0639 | 0.0288 | Looks right on the simple rule (0.78 %), but 1.1 % at the crown. This was my first design |
| Shaped strut, 10 Fr | 3.50 x 0.320 | 10 Fr | 4.75 | 0.206 | 0.14 | 11 | 6.3087 | 0.7708 | 0.1184 | 0.0414 | Works on paper with 1 % to spare on strain. The fallback if 11 Fr is refused |
| CHOSEN: shaped strut, 11 Fr | 3.50 x 0.320 | 11 Fr | 5.75 | 0.29 | 0.15 | 9 | 6.5212 | 0.747 | 0.0916 | 0.0566 | Meets both, with the most room on strain and packing |
| Other tube and laser choices |   |   |   |   |   |   |   |   |   |   |   |
| Choice | Verdict |   |   |   |   |   |   |   |   |   |   |
| 3.50 x 0.320, lot K8102 | Af 44 C. Soft at body temperature, so it would not push back. Same size as the good lot: keep the two apart at the saw |   |   |   |   |   |   |   |   |   |   |
| 3.50 x 0.360 | 18 weeks to get. Too late for 22 May |   |   |   |   |   |   |   |   |   |   |
| 4.00 x 0.240 | Force per cm goes with wall. Best found through 11 Fr is about 5.2 N/cm |   |   |   |   |   |   |   |   |   |   |
| 5.00 x 0.300 | 3.1 m with one end kinked makes fewer than 40 frames, and there is no qualified laser set for this wall |   |   |   |   |   |   |   |   |   |   |
| 12 Fr sheath | Discontinued, 22 left |   |   |   |   |   |   |   |   |   |   |
| Station 2, set Q-31 (argon) | Leaves 0.019 mm of recast at the bore. Needs an 18 to 20 minute etch to clear, which thins the wall by about a tenth and leaves about 0.003 mm of margin |   |   |   |   |   |   |   |   |   |   |
| Station 2, sets Q-32 and Q-33 | Oxygen set cracked in 4 of 10 sections; nitrogen set leaves a hard skin |   |   |   |   |   |   |   |   |   |   |
| Station 5, set F-21 | Faster, but 0.008 mm recast at the bore and heat tint at tight crowns in 1 of 10. F-22 makes the date, so speed is not worth it |   |   |   |   |   |   |   |   |   |   |

**Sheet: 6 Etch and laser set**

| What the etch takes off, and which laser set leaves clean edges |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Etch log, nitinol lots at normal bath temperature (EP-4435 steel and EP-4472 over temperature left out) |   |   |   |   |   |   |   |   |   |   |
| Lot | Minutes | Width out, before | after | Width bore, before | after | Wall before | Wall after | Outside edge µm/min/side | Bore edge µm/min/side | Wall µm/min |
| EP-4415 | 10 | 0.275 | 0.236 | 0.234 | 0.212 | 0.24 | 0.209 | 1.95 | 1.1 | 3.1 |
| EP-4421 | 10 | 0.24 | 0.2 | 0.204 | 0.182 | 0.24 | 0.209 | 2 | 1.1 | 3.1 |
| EP-4424 | 10 | 0.275 | 0.235 | 0.234 | 0.212 | 0.24 | 0.209 | 2 | 1.1 | 3.1 |
| EP-4429 | 12 | 0.24 | 0.193 | 0.196 | 0.17 | 0.32 | 0.283 | 1.9583 | 1.0833 | 3.0833 |
| EP-4434 | 10 | 0.26 | 0.22 | 0.221 | 0.199 | 0.24 | 0.209 | 2 | 1.1 | 3.1 |
| EP-4437 | 14 | 0.24 | 0.184 | 0.196 | 0.166 | 0.32 | 0.277 | 2 | 1.0714 | 3.0714 |
| EP-4442 | 10 | 0.3 | 0.26 | 0.245 | 0.223 | 0.32 | 0.289 | 2 | 1.1 | 3.1 |
| EP-4447 | 20 | 0.275 | 0.197 | 0.225 | 0.18 | 0.32 | 0.259 | 1.95 | 1.125 | 3.05 |
| EP-4453 | 16 | 0.24 | 0.176 | 0.196 | 0.161 | 0.32 | 0.27 | 2 | 1.0938 | 3.125 |
| EP-4458 | 10 | 0.275 | 0.235 | 0.234 | 0.212 | 0.24 | 0.209 | 2 | 1.1 | 3.1 |
| EP-4460 | 10 | 0.275 | 0.234 | 0.234 | 0.212 | 0.24 | 0.209 | 2.05 | 1.1 | 3.1 |
| EP-4465 | 10 | 0.24 | 0.199 | 0.204 | 0.181 | 0.24 | 0.208 | 2.05 | 1.15 | 3.2 |
| EP-4471 | 10 | 0.26 | 0.22 | 0.221 | 0.2 | 0.24 | 0.209 | 2 | 1.05 | 3.1 |
| EP-4476 | 10 | 0.24 | 0.2 | 0.204 | 0.182 | 0.24 | 0.209 | 2 | 1.1 | 3.1 |
| EP-4480 | 12 | 0.24 | 0.193 | 0.204 | 0.178 | 0.24 | 0.203 | 1.9583 | 1.0833 | 3.0833 |
| EP-4482 | 18 | 0.275 | 0.205 | 0.225 | 0.185 | 0.32 | 0.265 | 1.9444 | 1.1111 | 3.0556 |
| EP-4485 | 8 | 0.275 | 0.242 | 0.234 | 0.216 | 0.24 | 0.215 | 2.0625 | 1.125 | 3.125 |
| EP-4488 | 10 | 0.26 | 0.22 | 0.212 | 0.191 | 0.32 | 0.29 | 2 | 1.05 | 3 |
| EP-4494 | 18 | 0.3 | 0.23 | 0.255 | 0.216 | 0.24 | 0.186 | 1.9444 | 1.0833 | 3 |
| EP-4500 | 10 | 0.275 | 0.235 | 0.234 | 0.211 | 0.24 | 0.209 | 2 | 1.15 | 3.1 |
| EP-4506 | 15 | 0.24 | 0.181 | 0.204 | 0.171 | 0.24 | 0.194 | 1.9667 | 1.1 | 3.0667 |
| EP-4511 | 10 | 0.26 | 0.221 | 0.221 | 0.199 | 0.24 | 0.21 | 1.95 | 1.1 | 3 |
| Average |   |   |   |   |   |   |   | 1.9902 | 1.0989 | 3.0846 |
| Rates used: 2.0 outside, 1.1 bore. The wall loses both (3.1). The bore loses just over half of what the outside does, which is why TF-14 looked clean outside and still had recast inside: set Q-14 made 0.014 mm at the bore and 10 minutes took 0.011. |   |   |   |   |   |   |   |   |   |   |
| Qualified sets for these walls |   |   |   |   |   |   |   |   |   |   |
| Set | Station | Wall mm | Kerf out | Recast bore | Etch min | Removed at bore | Left at bore | Finished wall | Speed mm/s | Comment |
| Q-14 (TF-14) | 2 | 0.24 | 0.04 | 0.014 | 10 | 0.011 | 0.003 | 0.209 | 7.5 | Leaves about 0.003 mm, which is what FA-2291 found |
| F-08 | 5 | 0.24 | 0.025 | 0.002 | 10 | 0.011 | 0 | 0.209 | 2.3 | Clean, for the TF-14 wall |
| Q-31 | 2 | 0.32 | 0.042 | 0.019 | 20 | 0.022 | 0 | 0.258 | 5.2 | Clears only near the longest etch allowed |
| Q-32 | 2 | 0.32 | 0.0415 | 0.01 | 10 | 0.011 | 0 | 0.289 | 8.4 | Oxide skin cracked in 4 of 10 sections |
| Q-33 | 2 | 0.32 | 0.042 | 0.017 | 20 | 0.022 | 0 | 0.258 | 5.6 | Hard nitrided skin |
| F-21 | 5 | 0.32 | 0.03 | 0.008 | 10 | 0.011 | 0 | 0.289 | 2.2 | Clears by 0.003; heat tint on 1 of 10 |
| F-22 (chosen) | 5 | 0.32 | 0.026 | 0.002 | 10 | 0.011 | 0 | 0.289 | 1.5 | Clears by 0.009 |

**Sheet: 7 Cut sheet**

| Cut sheet: TF-16-100 rev A |   |   |   |   |
|---|---|---|---|---|
| Frame, tracheal, 16 mm. Goes with TF-16-100\_revA\_cut\_pattern.dxf. Pilot lot. First piece before lot. |   |   |   |   |
| HOLD | Do not cut the lot until the change from 9 Fr to 11 Fr is signed (DI-TF16 R8). |   |   |   |
| Tube | NT-3500-320, mill lot K7719, Cage B4. 3.500 OD x 0.320 wall. Not K8102 in Cage B5 (Af 44 C) |   |   |   |
| Station, set, gas | Station 5 (femtosecond), set F-22, argon 5 bar. 40 µJ, 250 kHz, 350 fs. Water through the bore |   |   |   |
| Kerf used | 0.026 at the outside, 0.022 at the bore. Already allowed for in BEAM\_PATH: controller offset zero |   |   |   |
| Cut length and time | 2,946 mm, 39 min per frame with handling. 68.3 mm of tube per frame |   |   |   |
| Cutting order | By number on PIERCE, 1 to 51. Free end first, parting cut last |   |   |   |
| Relief cuts (5 to 8, 46 to 49) and parting cut (51) | These are extra to the part. The struts are wider at the ends than in the middle, and the eyelets are wider than their necks, so the end scrap cannot slide off in one piece. The relief cuts split it into four pieces that lift out. Cut 51 leaves a square end for the next frame |   |   |   |
| Drop-out | Window scrap is a comb with three fingers on each side, wider in the middle than at the mouth. Lift it outward, never along the tube. New shape: check the first piece under the scope for trapped slivers |   |   |   |
| First-piece check, mm | As cut | Finished | Limit, as cut and finished | Note |
| Strut width at the ends, outside | 0.330 | 0.290 | ± 0.005 | Measure where the crown arc meets the strut |
| Strut width at mid-strut, outside | 0.190 | 0.150 | ± 0.005 | Tighter than TF-14. Force and strain both depend on it |
| Strut width at the ends, bore | 0.270 | 0.248 | ± 0.007 | On a potted section |
| Strut width at mid-strut, bore | 0.155 | 0.133 | ± 0.007 | On a potted section |
| Crown tip thickness, along the tube | 0.490 | 0.450 | ± 0.010 |   |
| Inside crown radius, outside face | 0.064 | 0.084 | ± 0.005 | No nick, step or tint |
| Slot at the ends / at mid-strut | 0.128 / 0.268 | - | ± 0.005 |   |
| Bridge width / length | 0.240 / 0.410 | 0.200 / 0.450 | ± 0.010 |   |
| Marker hole, along the tube | 0.785 | 0.825 | ± 0.010 | PDS-31: 0.81 to 0.84 |
| Marker hole, round the tube, outside / bore | 0.970 / 0.793 | 1.010 / 0.815 | ± 0.005 | Oval on purpose. A 0.80 marker must pass the bore side |
| Wall | 0.320 | 0.289 | ± 0.010 |   |
| Frame length, eyelets not counted | 65.00 | 62.4 at 14.0 OD | ± 0.10 / ± 1.0 |   |
| Tip of eyelet to tip of eyelet | 67.71 | - | ± 0.10 |   |
| Outside diameter, 37 C | 3.500 | 16.0 | tube ± 0.015 / ± 0.3 |   |
| Recast at the bore edge | 0.002 typical | none | none allowed | Five sections, crown insides, before the lot goes on |
| After the laser |   |   |   |   |
| Shape set | In steps, as TF-14, to 16.04 outside diameter before etch (last mandrel 15.40). Same cycle as gave Af 16 C |   |   |   |
| Etch and electropolish | 10 min at 21 C (bath under 22). Takes 0.020 per side outside, 0.011 per side at the bore, 0.031 off the wall |   |   |   |
| Markers | 8 x TM-080, pressed from the outside and coined after electropolish. Check seating and that each stands proud 0.02 or less on both faces |   |   |   |
| First-piece release | 1) sizes above  2) five sections with no recast  3) one marker fitted  4) one frame loaded through YV-DS-11 at 21 C and released, no damage under the scope |   |   |   |
| Prepared by / date |   |   |   |   |
| Checked by / date |   |   |   |   |

**Sheet: 8 Schedule and tube**

| Station 5 time and tube |   |   |   |   |
|---|---|---|---|---|
| Per frame |   |   |   |   |
| Cut length, mm (from the DXF, lead-ins in) | 2946 |   |   | 51 cuts |
| Speed, mm/s | 1.5 |   |   | Set F-22, repeat passes already in |
| Load, focus and drop-out, min | 6 |   |   | Station 5 allowance |
| Minutes per frame | 38.7333 |   |   |   |
| Tube per frame, mm | 68.3393 |   |   | Includes eyelets, trim and parting cut |
| Pilot: 40 good frames, all cut by Friday 15 May (finishing takes 18 to 22 May) |   |   |   |   |
| Frames to cut | 46 |   |   | 40 plus 6 for sections, setup and scrap. My allowance |
| Hours needed | 29.6956 |   |   |   |
| Week of | Open hours | Frames that fit | Running total | Use |
| 20 Apr | 0 | 0 | 0 | Fully booked |
| 27 Apr | 6 | 9 | 9 | First pieces. Section, etch, marker fit, loading trial |
| 4 May | 13 | 20 | 29 | Start the early frames through finishing and on to the rigs |
| 11 May | 15 | 23 | 52 | Last cutting week. Keep some hours back for recuts |
| Total | 34 | 52 |   | 4.3 hours to spare. Enough, not generous |
| Regular production, 25 a week from 6 July |   |   |   |   |
| Week of | Open hours | Frames that fit | Planned | Comment |
| 6 Jul | 20 | 30 | 25 | Fits |
| 13 Jul | 10 | 15 | 25 | Short by 10 frames |
| 20 Jul | 20 | 30 | 25 | Fits |
| 27 Jul | 20 | 30 | 25 | Fits |
| 3 Aug | 20 | 30 | 25 | Fits |
| Tube NT-3500-320, lot K7719 |   |   |   |   |
| On hand, m | 11.4 |   |   | Count of 10 April |
| Frames from a 3.0 m stick, less 90 mm in the collet | 42 |   |   |   |
| Frames from the lot | 159 |   |   | Taking it as three 3.0 m sticks and one 2.4 m. Please check the real stick lengths |
| Left after the pilot | 113 |   |   |   |
| Weeks of production at 25 a week | 4.52 |   |   | Runs out in the week of 3 August. The mill quotes 12 weeks, so an order must be in by about 8 May |

**Sheet: 9 What could move it**

| What could move the numbers |   |   |   |   |   |
|---|---|---|---|---|---|
| One change at a time. Yellow figures are from the crown model. |   |   |   |   |   |
| Change | Force N/cm | Change % | Strain range % | Change % | Comment |
| As drawn | 6.52 | 0 | 0.747 | 0 |   |
| All strut widths +0.005 mm (top of limit) | 6.91 | 0.0598 | 0.777 | 0.0402 | Still inside 0.78 %. This is why the width limit is ±0.005, not the ±0.010 used on TF-14 |
| All strut widths -0.005 mm (bottom of limit) | 6.15 | -0.0567 | 0.718 | -0.0388 | Still above 5.8 N/cm |
| All strut widths +0.010 mm | 7.3 | 0.1196 | 0.808 | 0.0817 | Over the strain limit: do not accept |
| All strut widths -0.010 mm | 5.79 | -0.112 | 0.69 | -0.0763 | Just under on force: do not accept |
| Tube wall 0.330 | 6.68 | 0.0245 | 0.747 | 0 | Wall changes force, not strain |
| Tube wall 0.310 | 6.36 | -0.0245 | 0.747 | 0 |   |
| Set diameter 15.85 (TF-14 spread) | 6.2755 | -0.0375 | 0.747 | 0 | Force follows set size less 12.0 |
| Set diameter 15.70 (R1 low limit) | 6.031 | -0.075 | 0.747 | 0 | Force just holds at the R1 limit |
| How sure I am of the force |   |   |   |   |   |
| Source (one standard deviation) | % |   |   |   | Where it comes from |
| Calculation, new strut shape | 4 |   |   |   | The beam sum and the crown model differ by 4 % |
| Tube lot stiffness, K7719 against K7650 | 3 |   |   |   | My estimate. No K7719 bench data |
| Strut width | 2.3 |   |   |   | ± 0.002 mm, from the etch log spread |
| Set diameter | 2.2 |   |   |   | TF-14 frames: ± 0.09 mm |
| Frame to frame on the tester | 1.8 |   |   |   | TF-14 build A |
| Wall | 0.8 |   |   |   | Tube tolerance |
| Combined, % | 6.2458 |   |   |   |   |
| Chance a frame reaches 5.8 N/cm | 0.9615 |   |   |   | I say "about 9 in 10" in the memo, because the list above is never complete |
| How sure I am of the cough life |   |   |   |   |   |
| 1. The strain range is 4 % under the level build C survived. The crown model matched SIM-0412 within 2 %, but on TF-14 shapes; the shaped strut and the thicker crown tip have never been on a bench. |   |   |   |   |   |
| 2. Nothing has been tested between 0.78 % and 1.47 %. If the true figure came out at 0.85 %, I could not tell you whether it would last. |   |   |   |   |   |
| 3. Clean edges should help: build C survived with recast still on it. I have not counted this, as Abebe asked. |   |   |   |   |   |
| 4. Twelve survivors out of twelve only shows that at least 78 % of such frames would last (95 % confidence). Twenty-two out of 22 would show 87 %. TF-14 broke in 14 of 112 dogs, so a clean bench run is needed but is not proof. |   |   |   |   |   |
| 5. My judgement: about 8 in 10 that every cough frame runs to 10 million. |   |   |   |   |   |

**Sheet: 10 Pattern picture**

- Pattern picture, for reading only. Cut from the DXF

**Sheet: 11 TF-14 data**

| TF-14 data used here, copied from TF-14\_bench\_results.xlsx (TL-25-0388) without change |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Build | Frame S/N | Direction | Diameter mm | Force N/cm | Bath C | Build | Frame S/N | Cycles at stop | Outcome | Where | Build | Frame S/N | Finished OD (set) mm | Finished wall mm | Strut width at OD mm |
| A | 14A-112 | CLOSING | 14 | 0.01 | 37 | A | 14A-140 | 600000 | fracture | crown, ring 5 | A | 14A-112 | 13.95 | 0.209 | 0.2 |
| A | 14A-112 | CLOSING | 13.5 | 1.28 | 37 | A | 14A-141 | 500000 | fracture | crown, ring 2 | A | 14A-115 | 13.92 | 0.209 | 0.2 |
| A | 14A-112 | CLOSING | 13 | 2.52 | 36.8 | A | 14A-142 | 1250000 | fracture | crown, ring 11 | A | 14A-118 | 14.01 | 0.209 | 0.199 |
| A | 14A-112 | CLOSING | 12.5 | 3.79 | 37 | A | 14A-143 | 900000 | fracture | crown, ring 2 | A | 14A-121 | 13.94 | 0.21 | 0.2 |
| A | 14A-112 | CLOSING | 12 | 5.04 | 37.3 | A | 14A-144 | 1750000 | fracture | crown, ring 11 | A | 14A-124 | 13.93 | 0.209 | 0.199 |
| A | 14A-112 | CLOSING | 11.5 | 6.25 | 37 | A | 14A-145 | 700000 | fracture | crown, ring 2 | B | 14B-203 | 14.15 | 0.209 | 0.233 |
| A | 14A-112 | CLOSING | 11 | 7.48 | 36.8 | A | 14A-146 | 400000 | fracture | crown, ring 11 | B | 14B-206 | 13.87 | 0.21 | 0.238 |
| A | 14A-112 | CLOSING | 10.5 | 8.68 | 37 | A | 14A-147 | 1000000 | fracture | crown, ring 2 | B | 14B-209 | 13.99 | 0.207 | 0.236 |
| A | 14A-112 | CLOSING | 10 | 9.88 | 37.1 | B | 14B-230 | 300000 | fracture | crown, ring 11 | B | 14B-212 | 14.07 | 0.208 | 0.236 |
| A | 14A-112 | CLOSING | 9.5 | 11.07 | 37 | B | 14B-231 | 200000 | fracture | crown, ring 1 | B | 14B-215 | 14.04 | 0.21 | 0.235 |
| A | 14A-112 | CLOSING | 9 | 12.23 | 37.3 | B | 14B-232 | 500000 | fracture | crown, ring 6 | C | 14C-307 | 13.99 | 0.21 | 0.198 |
| A | 14A-112 | OPENING | 9.5 | 5.77 | 36.9 | B | 14B-233 | 400000 | fracture | crown, ring 5 | C | 14C-310 | 13.97 | 0.208 | 0.2 |
| A | 14A-112 | OPENING | 10 | 5.18 | 36.8 | B | 14B-234 | 300000 | fracture | crown, ring 1 | C | 14C-313 | 14.15 | 0.207 | 0.2 |
| A | 14A-112 | OPENING | 10.5 | 4.55 | 37.2 | B | 14B-235 | 600000 | fracture | crown, ring 5 | C | 14C-316 | 13.9 | 0.209 | 0.199 |
| A | 14A-112 | OPENING | 11 | 3.93 | 36.9 | B | 14B-236 | 200000 | fracture | crown, ring 11 | C | 14C-319 | 14.11 | 0.209 | 0.2 |
| A | 14A-112 | OPENING | 11.5 | 3.3 | 36.9 | B | 14B-237 | 400000 | fracture | crown, ring 11 |   |   |   |   |   |
| A | 14A-112 | OPENING | 12 | 2.67 | 36.9 | C | 14C-330 | 10000000 | run-out |   |   |   |   |   |   |
| A | 14A-112 | OPENING | 12.5 | 2.02 | 37.1 | C | 14C-331 | 10000000 | run-out |   |   |   |   |   |   |
| A | 14A-112 | OPENING | 13 | 1.35 | 37.1 | C | 14C-332 | 10000000 | run-out |   |   |   |   |   |   |
| A | 14A-112 | OPENING | 13.5 | 0.67 | 37 | C | 14C-333 | 10000000 | run-out |   |   |   |   |   |   |
| A | 14A-112 | OPENING | 14 | 0.01 | 36.9 | C | 14C-334 | 10000000 | run-out |   |   |   |   |   |   |
| A | 14A-116 | CLOSING | 14 | 0 | 36.8 | C | 14C-335 | 10000000 | run-out |   |   |   |   |   |   |
| A | 14A-116 | CLOSING | 13.5 | 1.29 | 37 | C | 14C-336 | 10000000 | run-out |   |   |   |   |   |   |
| A | 14A-116 | CLOSING | 13 | 2.55 | 37.1 | C | 14C-337 | 10000000 | run-out |   |   |   |   |   |   |
| A | 14A-116 | CLOSING | 12.5 | 3.81 | 36.9 | C | 14C-338 | 10000000 | run-out |   |   |   |   |   |   |
| A | 14A-116 | CLOSING | 12 | 5.04 | 37 | C | 14C-339 | 10000000 | run-out |   |   |   |   |   |   |
| A | 14A-116 | CLOSING | 11.5 | 6.29 | 37.1 | C | 14C-340 | 10000000 | run-out |   |   |   |   |   |   |
| A | 14A-116 | CLOSING | 11 | 7.48 | 37 | C | 14C-341 | 10000000 | run-out |   |   |   |   |   |   |
| A | 14A-116 | CLOSING | 10.5 | 8.68 | 37 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-116 | CLOSING | 10 | 9.87 | 36.9 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-116 | CLOSING | 9.5 | 11.09 | 36.8 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-116 | CLOSING | 9 | 12.26 | 36.9 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-116 | OPENING | 9.5 | 5.77 | 36.8 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-116 | OPENING | 10 | 5.18 | 37.2 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-116 | OPENING | 10.5 | 4.55 | 37.2 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-116 | OPENING | 11 | 3.98 | 37.1 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-116 | OPENING | 11.5 | 3.34 | 37 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-116 | OPENING | 12 | 2.68 | 37.3 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-116 | OPENING | 12.5 | 2.02 | 36.9 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-116 | OPENING | 13 | 1.36 | 36.9 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-116 | OPENING | 13.5 | 0.71 | 37 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-116 | OPENING | 14 | 0.03 | 36.9 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-119 | CLOSING | 14 | 0 | 36.9 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-119 | CLOSING | 13.5 | 1.28 | 36.8 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-119 | CLOSING | 13 | 2.51 | 37.1 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-119 | CLOSING | 12.5 | 3.72 | 36.9 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-119 | CLOSING | 12 | 4.94 | 37.2 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-119 | CLOSING | 11.5 | 6.14 | 36.9 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-119 | CLOSING | 11 | 7.34 | 37.2 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-119 | CLOSING | 10.5 | 8.51 | 36.9 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-119 | CLOSING | 10 | 9.7 | 36.8 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-119 | CLOSING | 9.5 | 10.86 | 37 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-119 | CLOSING | 9 | 12.02 | 36.9 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-119 | OPENING | 9.5 | 5.67 | 37.1 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-119 | OPENING | 10 | 5.08 | 36.8 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-119 | OPENING | 10.5 | 4.49 | 36.9 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-119 | OPENING | 11 | 3.87 | 37 |   |   |   |   |   |   |   |   |   |   |
| A | 14A-119 | OPENING | 11.5 | 3.27 | 36.8 |   |   |   |   |   |   |   |   |   |   |

… (320 more rows and more columns in the original file)
