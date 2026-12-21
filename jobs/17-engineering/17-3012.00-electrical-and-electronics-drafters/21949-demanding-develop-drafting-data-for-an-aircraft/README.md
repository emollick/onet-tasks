# Develop drafting data for an aircraft harness

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronics Drafters](../README.md) › demanding assignment for O\*NET task 21949

> **O\*NET task:** Examine electronic schematics and supporting documents to develop, compute, and verify specifications for drafting data, such as configuration of parts, dimensions, or tolerances.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out wire sizes, lengths, connectors, bundle sizes and tolerances for a cargo door harness from its schematic, and report what must change. |
|:---|:---|
| Employer (invented) | Tamiami AeroMod, Inc., Miami, FL |
| To hand over | Excel drafting data sheet and Word memo of up to two pages |
| Time a person needs from scratch | **36 hours** (three estimates: 32, 36, 36) |
| Left for a person after the AI | **25 minutes**, so 98.8% of a person's time is saved (three judges: 25 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1** |
| The AI worked for | 9 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WORK ORDER DWO-26-0117**  
> **Queue:** Electrical Drafting  
> **From:** Douglas Lawrence, Electrical Engineering  
> **Entered:** Tue 13 Jan 2026, 10:52  
> **Need by:** Fri 23 Jan 2026  
> **Program:** NB8-SF, line 06, main deck cargo door and lighting harness W7401
>
> I need the drafting data for W7401 before anyone starts the assembly drawing. Schematic is out at Rev B, Kavita's route survey is in, and Thomas has a form board open from the 26th. Between meetings all day so here is everything in one go.
>
> Please work through the schematic and the rest of the package and fill in the Drafting Data Sheet, DDS-7401, for the whole harness:
>
> - every wire and cable with released gauge, contacts and cut length
> - every harness connector, complete, with contact and sealing plug quantities
> - splices
> - bundle diameters and clamps for every segment
> - form board dimensions with tolerances, including the hinge loop
> - voltage drop for each 28 V power circuit, including the solenoids
>
> The gauges on the schematic are my rough numbers from last spring. Confirm or correct each one. EDM-24 Section 10 governs how the data is worked out. It points at AC 43.13-1B and the connector specs, which you know.
>
> Thomas builds straight from this sheet, so it has to be finished numbers. Where something has to change outside drafting, run the sheet on the value you recommend and put it on the Holds tab.
>
> Send me two files:
>
> 1. **DDS-7401.xlsx**, on the EDF-110 form in the package. Add rows as you need them.
> 2. **DDS-7401_memo.docx**, two pages at most, to me with a copy to Dmitri Andrews and Thomas. Tell us what we have to decide or change and by when, what you recommend, what you changed from the schematic, and the numbers behind it. Dmitri will only read the first half page.
>
> The package:
>
> - SCH-7401_RevB.pdf
> - EDM-24_Sect10_RevF.pdf
> - ICD-7401_RevC.xlsx
> - Production_side_circuits.csv
> - Survey_7401-R.xlsx
> - 10-0002_Station_Chart.pdf
> - 7401-H1_hinge_loop.dxf
> - DDS-7401_form_EDF-110.xlsx
> - two emails, from Dmitri and Thomas
>
> Doug

Files that came with it ([all of them as text](inputs-as-text.md)):

- [10-0002\_Station\_Chart.pdf](inputs/10-0002_Station_Chart.pdf) · PDF, 4 KB
- [7401-H1\_hinge\_loop.dxf](inputs/7401-H1_hinge_loop.dxf) · CAD drawing (DXF), 42 KB
- [DDS-7401\_form\_EDF-110.xlsx](inputs/DDS-7401_form_EDF-110.xlsx) · Excel workbook, 10 KB
- [EDM-24\_Sect10\_RevF.pdf](inputs/EDM-24_Sect10_RevF.pdf) · PDF, 8 KB
- [ICD-7401\_RevC.xlsx](inputs/ICD-7401_RevC.xlsx) · Excel workbook, 8 KB
- [Production\_side\_circuits.csv](inputs/Production_side_circuits.csv) · CSV table, 1 KB
- [RE\_W7401\_spares\_and\_CND-12.eml](inputs/RE_W7401_spares_and_CND-12.eml) · email, 1 KB
- [SCH-7401\_RevB.pdf](inputs/SCH-7401_RevB.pdf) · PDF, 27 KB
- [Survey\_7401-R.xlsx](inputs/Survey_7401-R.xlsx) · Excel workbook, 10 KB
- [W7401\_form\_board.eml](inputs/W7401_form_board.eml) · email, 1 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DDS-7401.xlsx](output/DDS-7401.xlsx) · Excel workbook, 33 KB
- [DDS-7401\_memo.docx](output/DDS-7401_memo.docx) · Word document, 39 KB

DDS-7401\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="DDS-7401_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="DDS-7401_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Doug,
>
> DDS-7401 is filled in for the whole harness, and the two-page memo goes with it. Two items are on HOLD because they need changes outside drafting. The sheet is run on the values I recommend.
>
> **To decide**
> 1. **HOLD 1, light breakers C7402 and C7403 (you, by Fri 23 Jan).** Change both from 10 A to 7.5 A. The cargo light connector takes 20 AWG at most, and 20 AWG is not protected at 10 A. Thomas should not cut wires 115 to 126 or 135 to 146 until this clears.
> 2. **HOLD 2, valves on PO 48817.** Change L2 to SV-216-A and L3 to SV-216-B, at the same price and lead time. As drafted, the three plugs on the manifold can be swapped. I need your approval by Fri 23 Jan, and Dmitri has to amend the PO before it goes out on the 30th.
> 3. **Spares (Dmitri, by Fri 23 Jan).** The customer gets eight, not 14. Eight fills CND-12 to 79.9 percent against the 80 percent limit, so the conduit stays as it is. Nothing can be added through it later.
>
> **Gauges**
> - All your power feeder and lighting gauges went up, and the horn wire needs a short 20 AWG adapter at P7401. The rest are confirmed at 22 AWG.
> - Wire 151 to the DCU goes to 18 AWG because of the solenoids. At 20 AWG the worst valve drops 2.26 V against a 2.0 V limit. At 18 AWG it drops 1.84 V.
>
> **Hinge loop:** 23.1 ± 0.25 in., the tolerance Thomas said he can hold.
>
> **Please check**
> - **Wire 202:** it is drawn with RX A on DCU pin 11 and RX B on pin 10, the reverse of the TX pair order. I kept it as drawn. Confirm it with the Corvane pinout before crimping.
> - **Splice locations:** the schematic does not locate SP1 or SP30. I put SP1 at the flood branch tee and SP30 12 in. from the DCU connector.
> - **Part numbers and limits:** the connector specs and AC 43.13-1B were not in the package. I worked the contact, plug and seal data and the breaker and voltage drop limits from my own knowledge of them. Check the part numbers against stock before the kit is pulled.
> - **Horn wire at P7401-E:** it is too thin for the connector seal and needs a sleeve, which is not in the kit totals.
>
> Kit quantities have no shop attrition added. I left "Prepared by" and the dates blank for you. SCH-7401 and ICD-7401 both need revisions to match; the memo lists what changes.
>
> Files are in /work/output:
> - DDS-7401.xlsx
> - DDS-7401_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **25 minutes**. The sheet is complete and its main decisions are sound. But the shop cuts wire straight from it, and one splice sits where the company manual does not allow, making three floodlight wires the wrong length.
  - Move the floodlight splice to the main trunk branch point the manual requires, then correct three wire lengths, totals, bundle entries, voltage figures and the memo. (25 minutes)
- **25 minutes** (counts). The sheet is complete and its main decisions are sound. But the shop cuts wire straight from it, and three floodlight wires have lengths based on a splice in the wrong place under the company's own manual.
  - Move the floodlight splice to the main trunk breakout, as the drafting manual requires, and correct three wire lengths, the affected bundle, voltage figures, wire totals and memo. (25 minutes)
- **25 minutes**. The shop cuts wire straight from this sheet, and three floodlight wires have wrong lengths because one splice is in the wrong place. The rest is complete, well reasoned and usable, with the needed approvals clearly flagged.
  - Move the floodlight splice to the ceiling breakout the manual requires, then correct three wire lengths and the related totals, bundle, voltage and memo entries. (25 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The floodlight splice SP1 is placed at the door branch tee and called unlocated. The drafting manual puts lighting splices at the trunk breakout, T6. Wires 101B, 102 and 103 should be 300, 62 and 105 in., not 329, 33 and 76. *(reasoning or advice)*

The verdict: A complete, accurate data sheet and clear memo: gauges, voltage drops, conduit fill, hinge loop and both holds check out. The one fault is the floodlight splice, placed off the manual's required point, which changes three wire lengths.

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
| What it does best | It finds the hard conflicts (breaker size, swappable valve plugs, conduit fill, solenoid voltage drop, hinge loop) and gives finished numbers for each. | It catches the linked traps (breaker size, swappable valve plugs, conduit fill, hinge loop, solenoid voltage drop) and turns each into finished numbers and dated decisions. | It catches the hard conflicts: undersized breaker protection, swappable valve plugs, conduit fill and mid-travel hinge stretch, each with a finished number and a named decision. |
| What holds it back | The floodlight splice SP1 is at the door branch tee, not the trunk breakout the manual requires, so three cut lengths are off standard. | It puts floodlight splice SP1 at the branch tee instead of the trunk breakout the manual requires, so three wire lengths are wrong. | It puts floodlight splice SP1 at the door branch tee instead of trunk breakout T6, so three wire lengths break the drafting manual. |
| Why this grade | It covers the whole harness and catches traps many drafters would miss. The one misplaced splice breaks a manual rule, but it was flagged, its wire lengths fit together, and the lights would still work. | Nearly every wire, connector, clamp and dimension is finished and usable, and the hard conflicts are caught and explained. One splice is misplaced, affecting three wires, but it is openly flagged and quick to correct. | Nearly every wire, connector, clamp and voltage figure is usable, and the hidden conflicts are found and explained. One splice is misplaced, but it is flagged, internally consistent and quick to correct. Most professionals would miss more. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 93 wire and cable lines from the survey, the station chart and EDM-24 10.5: every route length, cut length and wire total matches.
- Compared wire numbers, pins and signals with all six schematic sheets: they match. No pin is used twice, and A1-J1 has 64 pins wired, P7402 has 26.
- Recalculated voltage drop at 90 °C for the floods, both light zones, DCU, three solenoids and horn, including the next smaller gauge: all agree.
- Checked gauges against breaker rating, voltage drop and contact wire range: all hold. The 10 A breaker conflict with the light connector is real, and 7.5 A resolves it.
- Rebuilt the wires, diameter, clamp size and clamp quantity for all 51 survey segments: all match, and the clamp kit totals 83.
- Checked CND-12 fill: eight spares give 79.9 percent, nine give 80.7 and fourteen give 84.6. Eight is the most that fits.
- Swung H2 about the hinge axis from the DXF, including the 6 in. station offset: greatest distance is 20.70 in. at 46.8 degrees and the minimum loop is 22.77 in. The 23.1 ± 0.25 in. callout fits under the 23.50 maximum.
- Checked plug part numbers, inserts, keying, contact types, sealing plugs and kit totals: all consistent with the ICD and the connector specs as I know them.
- Checked the circular mil area at both ends of all 12 splices against Table 10-3: all are in range.
- Checked board dimensions and tolerances against 10.8: correct. Running every trunk breakout from one zero meets 10.8.2.
- Checked SP1 at F1: the schematic does not locate it, the survey calls F1 the flood branch tee, and the work states the assumption. I treated it as an acceptable choice.
- Read the memo, the message and the page images: the memo is two pages, the decisions are in the top half of page 1, and its figures match the sheet.

Inspector 2:

- Route and cut lengths: recalculated all 93 wires from the survey points, with stations converted to true inches per 10-0002 and the 10.5 slack and end allowances. Every route and cut length matches.
- Wire list against schematic sheets 1 to 6: checked wire numbers, pins, signals and destinations by eye. All agree, including 202 on pins 11/10 as drawn. No wires are missing except spares 9 to 14, which are declared not built.
- Bundles: rebuilt the contents of all 51 segments from the routes. Wire counts, diameters, clamp dash numbers and clamp quantities match, and the kit total of 83 is right.
- Conduit CND-12: eight spares give 0.4202 in. (79.9 percent), nine give 80.7 and fourteen give 84.6. The minimum is 4 spares. All as stated.
- Voltage drop: recalculated every circuit at 90 °C, and one gauge smaller. Floods 0.918/1.223, zone 1 0.769/1.090, zone 2 0.960/1.212, DCU 0.851/1.270, L3 1.840/2.259, horn 0.595. All match.
- Breaker protection: checked against AC 43.13-1B Table 11-3. Size 20 contacts behind 10 A cannot be met, so HOLD 1 at 7.5 A is right and meets the light maker's minimum.
- Hinge loop: swept H2 from 0 to 155 degrees from the DXF, including the 6 in. station offset. Maximum distance is 20.70 in. at about 47 degrees, minimum length 22.77, maximum 23.50. 23.1 ± 0.25 fits, and the bend radius at full open is about 6.9 in.
- Connectors: checked plug part numbers, gender, keying, insert arrangements, contact part numbers, unwired cavities and sealing plug counts. The kit totals add up: 24 plugs, and 28 unwired cavities with contacts and plugs.
- Splices: checked circular mil areas and M81824/1 ranges for all 12. All are in range, and none falls in the conduit or the loop.
- SP1 location: reran with the splice at T6 instead of F1. The gauges do not change, as the sheet says, and the assumption is disclosed.
- Board dimensions: recalculated all nominals and table tolerances. All match, and the single-zero layout meets 10.8.2.
- Memo and message: figures agree with the workbook and the inputs. Dates and weekdays are right, the memo is two pages, and Dmitri's items are in the top half page.
- Form and page images: EDF-110 tabs and headings are intact, and no unreadable or overlapping content was found on the pages viewed.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. METHOD. Station to true inches: up to 500 as named; 500A-500E = 520, 540, 560, 580, 600; 520 to 727 add 100; 727A-727D = 847, 867, 887, 907; 747 and above add 180. Cut length = route x 1.02 + end allowances (connector 3, stud 2, splice 1), rounded up. Resistance at 90 C = value at 20 C x 1.275. Well-known values left out of the files: breaker chart 5 A = 22 AWG, 7.5 A = 20, 10 A = 18, 15 A = 16; voltage drop limits on 28 V of 1.0 V continuous and 2.0 V intermittent; contact wire range size 22D 22-28 AWG, size 20 20-24, size 16 16-20, size 12 12-14; inserts E8 = 8 size 16, F32 = 32 size 20, F35 = 66 size 22D, D19 = 19 size 20, A98 = 3 size 20, D5 = 5 size 16; clamp dash number = sixteenths of an inch.
   - The work **agrees**
2. GAUGES AND CUT LENGTHS (in.). 101A 16 AWG 17; 101B 12 AWG 300; 102 16 AWG 62; 103 16 AWG 105; 104-107 16 AWG 12. Zone 1 18 AWG: 111 158, 112 98, 113 102, 114 55. Drops 20 AWG: 115 17, 116 17, 117 20, 118 18. Zone 2 16 AWG: 131 478, 132 92, 133 66, 134 64. Drops 20 AWG: 135 17, 136 17, 137 17, 138 18. Returns and case grounds 119-126 and 139-146 20 AWG 14. 151 18 AWG 450; 152, 153 22 AWG 17; 154-156 22 AWG 14. 161 20 AWG 455 (22 AWG does not fit the size 16 contact; 18 AWG is also acceptable because it seals better). 162 22 AWG 56. Cables 201, 202 464. 203-214 22 AWG 464. Spares 473 each, seven released. Cables 301-306: 315, 269, 317, 303, 305, 253 (using a 23.12 loop). 311, 312 22 AWG 200; 313, 314 201; 315, 316 203. 321-330 22 AWG 40.
   - The work **differs, and the work is wrong**: SP1 at F1, not T6, changes 101B, 102 and 103. The 22 AWG horn run and eighth spare are valid.
3. VOLTAGE DROP (total with production side). Floods, worst DS10: 0.93 V with 12 AWG, 1.21 V with 14. Zone 1, worst DS4: 0.77 V with 18, 1.09 V with 20. Zone 2, worst DS8: 0.96 V with 16, 1.21 V with 18. DCU alone, 1.2 A: 0.43 V with 18. Solenoid, worst L3: 1.69 V with 18 AWG feeder, 2.11 V with 20; add 0.15 V if the output stage is counted, and the choice does not change. Horn 0.38 V with 20 AWG. Differences of 0.03 V from rounding are fine.
   - The work **differs, and the work is right**: Horn is 0.60 V on its 22 AWG run; solenoids include the 0.15 V output stage. Others match within rounding.
4. CONDUIT. T2 to T3 with 7 spares: D = 0.417 in., 79.3% of 0.526 (0.420 in., 79.8%, if the horn wire is 18 AWG). 8 spares: 80.2%. 14 spares: 84.9%. 4 spares: 76.8%. If a worker's other gauges differ, accept the largest count that truly fits with those gauges for half the points.
   - The work **differs, and the work is right**: With the horn run at 22 AWG, eight spares give 0.4202 in., 79.9%, under the limit.
5. BUNDLE DIAMETERS. T1 to T6 0.417 (WDG7); T6-T7 0.396 (WDG7); T7-T8 0.599 (WDG10); T8-U1 0.604 and U1-A1 0.603 (WDG10); T8-T9 0.174 (WDG3); T9 to T12 0.092 (WDG2); T9-M1 0.147 (WDG3); A1-A2 0.190 (WDG4); T7-H1, H1-H2, H2-D1 0.450 (WDG8, since WDG7 is 0.4375); D1-D2 0.411 (WDG7); T6-F1 0.131 (WDG3); sensor branches 0.184 (WDG3). Other branches are WDG2, or WDG3 at the flood ground leads.
   - The work **differs, and the work is right**: Diameters shift about 0.003 in. from the horn gauge and eighth spare; every clamp size is the same.
6. HINGE. Clamp radii from the hinge are 7.16 in. (H1) and 12.65 in. (H2). They line up at about 46.6 degrees: 19.81 in. in the plane, 20.70 in. with the 6.0 in. station offset. Closed is 19.27 and full open is 13.81. Minimum 22.77, maximum 23.50. Recommended 23.12 plus or minus 0.25. Bend radius at full open is roughly 6.7 in. against 4.5 in. required.
   - The work **agrees**
7. SPLICES. Two gauge adapters: one new at P7401-A, 12 in. from the connector (2,426 to 5,874 circular mils, M81824/1-3), and SP30, 12 in. from A1-J1 (1,900 to 1,508, -2). SP1 5,874 to 4,852, -3. SP11-SP13 1,900 to 3,116, -3. SP14 1,900 to 1,216, -2. SP21-SP23 2,426 to 3,642, -3. SP24 2,426 to 1,216, -2. Total 8 of -3 and 3 of -2.
   - The work **differs, and the work is right**: Adds a valid third adapter, SP161, 1,216 to 754 circular mils, M81824/1-1. All other splice part numbers match.
8. CONTACTS FOR THE KIT, SPARE CAVITIES INCLUDED. M39029/58-364, 8; /58-363, 32; /56-348, 66; /56-351, 73; /56-352, 10. Sealing plugs are MS27488 in sizes 16, 20 and 22; accept any current dash suffix. Recommended valve plugs: L1 D38999/26WA98SN, L2 26WA98SA, L3 26WA98SB. Any three different keys are acceptable.
   - The work **agrees**
9. ACCEPTABLE ALTERNATIVES. A 16 AWG DCU feeder passes but is not the smallest gauge. A 5 A lighting breaker protects the wire but breaks the light vendor's 7.5 A minimum. Running dimensions may be given on the true route lengths to 0.1 in.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- LED light drops. Breakers C7402 and C7403 are 10 A, kept from old fluorescent lights (production CSV). AC 43.13-1B calls for 18 AWG at 10 A. The light connector (ICD, insert 9-98) has size 20 contacts, which take 20 to 24 AWG, and the vendor offers no other. An adapter splice does not help because its 20 AWG end is still behind 10 A. A professional recommends 7.5 A, which protects 20 AWG, carries the 2.8 A load and meets the vendor minimum of 7.5 A, and places a HOLD because drafting cannot change a breaker.
- DCU feeder. The ICD loads tab lists the DCU at 1.2 A without its outputs. A vendor note says valve current passes through the DCU and back. The valve drop therefore includes 2.4 A in wire 151. DCU load alone makes 20 AWG look fine; the valve needs 18 AWG.
- Flood feeder. The drop needs 12 AWG, but P7401 is an installed connector with size 16 contacts that take 16 to 20 AWG. Here a 16 AWG adapter is acceptable, because 16 AWG is protected at 15 A and its drop still fits. This is the opposite of the LED case.
- Conduit against spares. The schematic and the customer want 14 spares. With the released gauges the bundle fills about 85% of CND-12. Conduit, route and power gauges cannot give. Spares can, down to 4. The best answer is 7.
- Hinge loop. The survey gives the closed position and the DXF shows closed and open. The greatest distance is at about 47 degrees, when the clamps are on opposite sides of the hinge. The resulting 0.73 in. window is narrower than the standard 1.00 in. tolerance band, and the shop can hold plus or minus 0.25.
- Solenoid connectors. All three valves are ordered with -N keying and sit 3.5 in. apart (ICD and survey). Swapping them would reverse a door command. The keying is free to change until the purchase order is released on 30 January.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Route lengths and cut lengths use true inches, with both fuselage plugs added. | Trunk length from P7401 is about 392.8 in. at T8 and 673.8 in. at T12 (within 0.5). Sample cut lengths within 1 in.: wire 151 = 450, wire 131 = 478, wire 103 = 105, wire 315 = 203, wires 203 to 214 = 464. |
| c2 | 13 | LED light drops (115-118, 135-138): the 10 A breaker, wire and contact conflict is found and resolved. | States all three facts: a 10 A breaker needs 18 AWG; the light connector has size 20 contacts that take 20 AWG at largest; a short 20 AWG adapter would still be unprotected at 10 A. Recommends C7402 and C7403 go to 7.5 A, releases the drops at 20 AWG on that basis, and puts them on HOLD for Engineering. |
| c3 | 12 | DCU feeder (wire 151) is sized for solenoid current passing through the DCU, not DCU load alone. | Wire 151 is 18 AWG. Shows bus-to-valve drop with 2.4 A in the feeder plus 1.2 A out and back on 22 AWG: about 1.69 V at L3 (1.84 V with the 0.15 V output stage) against 2 V. Shows that 20 AWG gives about 2.11 V and fails. |
| c4 | 9 | Flood circuit: 12 AWG run, 16 AWG adapter at P7401-A, and 16 AWG branches. | 101A is 16 AWG, about 17 in., in the size 16 contact. 101B is 12 AWG, about 300 in. Wires 102 and 103 are 16 AWG because the breaker is 15 A. Total drop about 0.93 V against 1.0 V; 14 AWG gives about 1.21 V and fails. |
| c5 | 6 | Lighting feeders are sized with current stepping down at each light. | Zone 1 feeder (111-114) is 18 AWG, about 0.77 V; 20 AWG fails at about 1.09 V. Zone 2 feeder (131-134) is 16 AWG, about 0.96 V; 18 AWG fails at about 1.21 V. One gauge runs through each chain. Allow 0.03 V. |
| c6 | 11 | Spares are cut so the bundle fits conduit CND-12, keeping the most that fit. | Shows that 14 spares fill about 85% of the 0.526 in. conduit against 80% allowed. Releases 7 spares (about 79 to 80%), above the minimum of 4, and says 8 does not fit. Leaves conduit and power gauges alone. Memo tells Dmitri the customer gets 7, not 14. |
| c7 | 10 | Hinge loop minimum length comes from the greatest clamp distance, which occurs part way through door travel. | Finds the greatest H1 to H2 distance of about 20.7 in. near 47 degrees open, where the hinge lies between the clamps. Minimum free length is 1.10 times that, about 22.77 in. Allow 0.05. |
| c8 | 4 | Hinge loop nominal and tolerance stay between the minimum and the 23.50 in. maximum. | States a nominal and tolerance wholly inside 22.77 to 23.50 and no tighter than plus or minus 0.25, for example 23.12 plus or minus 0.25 (nominal 23.02 to 23.25). It overrides the standard plus or minus 0.50. |
| c9 | 7 | Identical neighboring solenoid connectors L1, L2 and L3 are caught as a cross-connection risk. | Says the three valves have the same connector and keying a few inches apart, so RAISE, LOWER and LATCH could be swapped. Recommends different keying (for example N, A, B), matches the harness plugs, places a HOLD, and ties it to PO 48817 release on 30 January. |
| c10 | 5 | Plug part numbers and contacts mate with each receptacle. | P7401 D38999/26WE8PN; P7402 26WF32PN; A1 26WF35SN; A2 26WD19SN; S1-S3, LS1 and DS1-DS8 26WA98SN; S4, S5 26WA98SA; S6 26WA98SB; DS9, DS10 26WD5SN. Pins M39029/58-364 (P7401) and /58-363 (P7402). Sockets /56-348 (A1), /56-351 (size 20), /56-352 (floods). Judge L1-L3 under c9. |
| c11 | 4 | Unused cavities carry contacts and sealing plugs, with correct counts. | All cavities get contacts. Sealing plugs: size 16, 7 (P7401 3, floods 2 each); size 20, 20 (P7402 7, A2 9, L1-L3 and LS1 1 each); size 22, 2 (A1). Accept a P7402 count that matches the worker's own number of spares. |
| c12 | 3 | Trunk breakouts are dimensioned from one datum, not chained end to end. | Each of T2 to T12 is dimensioned from the P7401 mated face (about 40.3, 82.3, 150.7, 244.7, 303.2, 341.8, 392.8, 463.8, 551.8, 613.8, 673.8 in.), each with a tolerance of 1.50 in. or less. Chained values may be shown as reference only. |
| c13 | 4 | Wire list, splices and bundle table cover the whole harness and agree with each other. | Spot check ten wires against the schematic pins, including 202 (D to 11, E to 10, F to 12), 205 (J to 18), 207 (L to 9) and 214 (U to 22). No wire is missing. SP1, SP11-SP13 and SP21-SP23 are M81824/1-3; SP14, SP24 and SP30 are -2. T2-T3 clamp is WDG7, T7-T8 WDG10, H1-H2 WDG8. |
| c14 | 3 | The memo lets Engineering and Production act from the first half page. | Within two pages. First half page asks for the breaker change and the valve keying change with who acts and by when, and gives the spares result. Reasons and figures follow. Memo numbers match the workbook. |

Fatal mistakes:

- Station names are treated as true inches, so wires past the first fuselage plug are cut about 100 to 180 in. short.
- The hinge loop is released with a low limit under 20.7 in., so the door pulls the sensor cables tight as it opens.
- The sheet is released with no finished cut lengths, or with whole circuits missing, so the shop cannot build from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
