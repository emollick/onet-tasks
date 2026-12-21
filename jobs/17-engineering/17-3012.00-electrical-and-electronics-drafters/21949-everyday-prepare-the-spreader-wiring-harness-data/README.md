# Prepare the spreader wiring harness data sheet

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronics Drafters](../README.md) › everyday assignment for O\*NET task 21949

> **O\*NET task:** Examine electronic schematics and supporting documents to develop, compute, and verify specifications for drafting data, such as configuration of parts, dimensions, or tolerances.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out wire sizes, lengths, tolerances, connectors and parts for a salt spreader's rear wiring harness from the customer's schematic and routing drawing. |
|:---|:---|
| Employer (invented) | Fulton Interconnect Co., wire harness manufacturer, Chicago, IL |
| To hand over | Excel workbook: harness data sheet with six schedules |
| Time a person needs from scratch | **13 hours** (three estimates: 11, 13, 13) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Lorraine Sullivan, Electrical Engineering Manager, Kankakee Valley Truck Equipment, Inc.  
> **To:** Miguel Harrison, Drafting, Fulton Interconnect Co. <mharrison@fultoninterconnect.com>  
> **Cc:** Patricia Barnes, Customer Accounts, Fulton Interconnect Co. <pbarnes@fultoninterconnect.com>  
> **Date:** Thursday, December 10, 2026  
> **Subject:** Harness W2 (90-4420), KV-9 spreader: request for harness data sheet
>
> Dear Mr. Harrison,
>
> We have released the schematic and routing for the KV-9 V-box spreader and ask that you now prepare the harness data sheet for rear harness W2, our part number 90-4420. Once we have approved it, your form board drawing may proceed.
>
> Please work from the following, all attached:
>
> - Schematic 90-4410 Rev C
> - Device list 90-4410-DL Rev C
> - W2 routing 90-4415 Rev B
> - Your standard FI-STD-014 Rev G and your component library extract, release 26.11, as referenced in our supply agreement
>
> We have left conductor sizes off the schematic. Please establish them, together with segment and wire cut lengths, tolerances, bundle diameters, loom, connectors, contacts, splices and parts list quantities, in accordance with your standard. The wire numbers, colors and cavity assignments on the schematic are final, as are the splice locations on the routing drawing.
>
> We would ask for the complete data sheet, sections A through F, as one Excel workbook (.xlsx). Mr. Moreno will check it against our drawings here, so kindly leave the calculations visible in the workbook. Please state clearly in section F how the design stands against each of the voltage drop, slack and grommet limits we have given.
>
> The data sheet should cover one harness. Cab harness W1 is being built by us and is shown for reference only.
>
> We would be grateful to receive the workbook by Wednesday, December 16, so that approval can be completed before the holiday shutdown.
>
> Yours sincerely,
>
> Lorraine Sullivan  
> Electrical Engineering Manager  
> Kankakee Valley Truck Equipment, Inc.  
> Bradley, Illinois

Files that came with it ([all of them as text](inputs-as-text.md)):

- [90-4410-DL\_RevC\_device\_list.xlsx](inputs/90-4410-DL_RevC_device_list.xlsx) · Excel workbook, 8 KB
- [90-4410\_RevC\_schematic.pdf](inputs/90-4410_RevC_schematic.pdf) · PDF, 11 KB
- [90-4415\_RevB\_W2\_routing.pdf](inputs/90-4415_RevB_W2_routing.pdf) · PDF, 14 KB
- [FI-STD-014\_RevG\_harness\_drafting\_data.pdf](inputs/FI-STD-014_RevG_harness_drafting_data.pdf) · PDF, 65 KB
- [FI\_component\_library\_extract\_26-11.xlsx](inputs/FI_component_library_extract_26-11.xlsx) · Excel workbook, 13 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [90-4420\_W2\_harness\_data\_sheet.xlsx](output/90-4420_W2_harness_data_sheet.xlsx) · Excel workbook, 83 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Dear Ms. Sullivan,
>
> The harness data sheet for W2 (90-4420) is ready for your approval, sections A through F in one Excel workbook. **The design meets all 14 limits you gave:** 12 voltage drop, one slack and one grommet.
>
> **Conductor sizes**
>
> | Circuit | AWG | Highest drop (V) | Limit (V) | What sets the size |
> |---|---|---|---|---|
> | Y1 valve | 16 | 0.326 | 0.36 | Voltage drop |
> | Y2 valve | 16 | 0.321 | 0.36 | Voltage drop |
> | M2 vibrator | 10 | 0.490 | 0.60 | Voltage drop |
> | M1 pre-wet pump | 12 | 0.307 | 0.60 | Cavity seal range |
> | E1, E2 work lights | 14 | 0.686 | 0.72 | Voltage drop |
> | E3, E4 strobes | 16 | 0.626 | 0.72 | Voltage drop |
> | Sensor supply and ground | 18 | 0.016 | 0.16 | Minimum size |
> | Signal and sync | 18 | none worked | none given | Fixed by our standard |
>
> **Routing limits**
> - **Trunk slack, N1 to N4:** 10.0 in worst case, against 12.0 in.
> - **Grommet, N5 to N6:** the loom is 0.67 in outside diameter, in a 0.875 in bore.
>
> **Points to note**
> 1. **Work lights:** this circuit has the least margin, 0.034 V at E1. 14 AWG is also the largest wire its connector contacts accept. If the trunk grows by more than about 12 in, or the lamp load by more than about 5 percent, the circuit must be reviewed.
> 2. **Pre-wet pump:** 14 AWG would meet the electrical limits, but its insulation is too small for the size 12 cavity seal. We have therefore used 12 AWG.
> 3. **Strobes E3 and E4:** these devices carry plugs, so W2 has receptacles with pins there. All other W2 connectors are plugs with sockets.
>
> **For Mr. Moreno:** the calculations are live formulas, with inputs in blue. The lists of wires in each segment and the "Used on" notes are typed, so they will not update if an input changes. I took branch points from the "Routed from" column on 90-4415 sheet 3. The S1 drop includes wire 110, which is the stricter reading.
>
> **One question, which need not hold up approval:** where along N5 to N6 does the grommet sit? 90-4415 gives only the bore. Splices SP1 to SP4 are at N5 and must be kept clear of the grommet on the form board drawing.
>
> The customer approval line on the cover is blank for your signature. We will start the form board drawing once we have your approval.
>
> Yours sincerely,
>
> Miguel Harrison  
> Drafting, Fulton Interconnect Co.
>
> Attachment: output/90-4420_W2_harness_data_sheet.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All required sections are there, the wire sizes, lengths and parts follow the drawings and the standard, and the calculations are visible. Every customer limit is shown as met, so it can go for approval as it stands.
- **Nothing** (counts). All requested sections are there, calculations are visible, and the lengths, wire sizes, parts and counts agree with the drawings and standard. It states clearly that all 14 customer limits are met, so it can go for approval.
- **Nothing**. All six required sections are there. The wire sizes, lengths, parts and quantities I checked agree with the customer's drawings and the company standard. Calculations are visible, and every customer limit is clearly shown as met.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: A complete, accurate harness data sheet. Wire sizes, lengths, connectors, splices and parts counts all follow from the customer's drawings and the drafting standard, the calculations stay visible, and all 14 customer limits are shown as met. No mistakes were found.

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
| What it does best | Every wire size, length, connector and part count is correct and can be traced through live formulas to the customer's drawings and the standard. | Every size, length and part follows the standard, with live formulas and a trial of each wire size showing exactly why each was chosen. | Every size, length and quantity comes from live, traceable formulas, and section F shows all 14 customer limits with calculated value, margin and pass result. |
| What holds it back | Wire lists and "used on" text are typed by hand, so they will not update if the routing changes. | Some wire lists are typed rather than calculated, and the many wide columns take patience to check. | The lists of wires in each segment are typed, so they will not update if the routing changes; the sheet admits this. |
| Why this grade | All six sections are complete and no error was found. It catches the easily missed pump wire seal problem, shows every calculation, states pass or fail on all 14 limits, and raises useful questions for the customer. | All six sections are complete and correct, including the easily missed pump wire seal problem. Each of the 14 limits has a clear pass with its margin, and the customer's checker can trace every figure. | All six sections are complete, and no error that matters was found. It catches the easy-to-miss points, such as the pump wire seal and the pin-type strobe connectors. The customer's checker can follow every calculation. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All requested sections are there. Lengths, wire sizes, parts and quantities agree with the customer's drawings and the drafting standard, the calculations are visible, and all 14 limits are shown as met. It can go for approval.
- **Nothing** (counts). All six sections are there. Wire sizes, lengths, connectors and parts counts agree with the customer's drawings and the company standard. Every limit is shown as met with visible calculations, so it can go for approval as it is.
- **Nothing**. Wire sizes, lengths, connectors, splices and parts counts agree with the customer's drawings and the supplier's standard. All 14 limits are shown as met with visible calculations, so it can go straight to customer checking and approval.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The data sheet is complete and correct: wire sizes, lengths, protective tubing, connectors, splices and parts quantities all follow the drawings and the standard. It shows its calculations and states clearly that all 14 customer limits are met. No mistakes were found.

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
| What it does best | Every size, length and part traces through live formulas to the customer's drawings, with all 14 limits checked and the traps in the data caught. | Every wire size, length and part follows the standard correctly, with live calculations the customer's checker can trace from coordinates to result. | Every wire size, length and part traces through live formulas to the drawings and standard, with each of the 14 limits shown pass or fail. |
| What holds it back | The wire lists for each segment and the "Used on" notes are typed, so they will not update if an input changes. | Wire lists per segment and "Used on" notes are typed, so they would not update if the routing changed. | Wire lists per segment and "Used on" notes are typed, so they will not follow later design changes. |
| Why this grade | All six sections are complete and no error that matters was found. The customer can check every calculation, see each limit passed, and is warned about the tight work light circuit and the unknown grommet position. | All six sections are complete and correct, including easily missed points such as the pump wire's seal fit. Each customer limit is checked openly, and the tightest margin is flagged. Most drafters would slip somewhere. | All six sections are complete and no significant error was found. It avoids easy traps, such as the pump wire too thin for its seal, and the customer's checker can follow every calculation. Few drafters would deliver this cleanly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt all 20 segments from the 90-4415 sheet 3 coordinates (route, x1.03, service loop, rounding, tolerance): all match section A
- Traced the path of all 34 wires and recalculated cut lengths, twist factor, end allowances and tolerances: all match section B
- Recalculated bundle diameters, loom choice, loom OD and loom cut lengths for every segment: all match
- Worked conductor sizes against 4.1(a) to (f) for every circuit, 18 to 8 AWG: 16/16/10/12/14/16/18 AWG confirmed, with the governing reasons as stated
- Recalculated the 12 voltage drops at 80 C with shared currents: all match and all are within limits (E1 is closest, 0.686 V against 0.72 V)
- Trunk slack 172.0 - 162.0 = 10.0 in against 12.0 in, and grommet 0.67 in loom OD against 0.875 in bore: both confirmed
- Checked wire numbers, colors, cavities and twisted pairs against both schematic sheets: no differences
- Checked connectors, locks, key A, pin or socket type, contacts, strip lengths, sealing plugs and labels against the device list and library 26.11: correct, including receptacles with pins at E3 and E4
- Recalculated splice areas and checked splice and shrink tube part numbers: SP1 and SP2 are C, SP3, SP4 and SP6 are B, SP5 is A, all correct
- Re-totaled the parts list (wire and loom feet, contacts, locks, splices, labels): all quantities match
- Recalculated the workbook in LibreOffice: no differences from the stored values and no formula errors
- Changed a node coordinate and a lamp load: results updated, and the headline changed to NOT ALL MET when the work light circuit no longer had a valid size
- Checked the message's margin statements: about 13 in of added trunk or about 4.9 percent more lamp load uses up the E1 margin, consistent with 'about 12 in' and 'about 5 percent'
- Viewed the rendered cover and the section A to F pages except the cavity list, which was checked as text: legible, with no cut-off or overlapping text
- Checked that sections A to F, the drawing and standard revisions, preparer and date are all present: complete

Inspector 2:

- Rebuilt all 20 segments in separate code from the 90-4415 coordinates: route lengths, segment lengths, tolerances, wire lists, bundle diameters, loom sizes and loom cut lengths all match section A.
- Rebuilt all 34 wire cut lengths, including the twisted pair factor, contact and splice allowances and single rounding: all match section B.
- Checked wire numbers, colors, cavities and splice connections, including sync wire 305 from E3-C to E4-C, against both schematic sheets: all match.
- Recalculated voltage drop at all 12 devices at 80 C with shared splice currents: all match, and all are within limits.
- Tried each next smaller size against 4.1(a) to (f): the selected sizes 16/16/10/12/14/16/18 and the stated governing reasons are correct, including the seal range on the pump circuit.
- Trunk slack works out at 172.0 - 162.0 = 10.0 in against 12.0 in. Grommet run loom is 0.67 in OD against a 0.875 in bore. Both are correct.
- Checked connector mates, key A, secondary locks, pins and sockets, sealing plugs and branch label sizes against the device list and library: correct.
- Splice areas of 11493, 7278, 6432 and 8040 circular mils give FSP-C, FSP-B, FSP-A and FSP-B, with matching shrink tubes: correct.
- Re-totaled parts list quantities for contacts (27/6/6/4/4), wire feet, loom feet and labels: all match.
- Recalculated the workbook in LibreOffice: no differences from the saved values and no errors.
- Changed loads and trunk length: sizes and results update, a 5 percent lamp load rise fails, and a 12 in longer trunk still passes, as the notes say.
- Viewed page images for the cover, sections A to E, and F parts 1 and 2: readable, with nothing cut off or overlapping.
- Compared the message with the workbook: its figures, limits and notes agree, and sections A through F are all present.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Conductor sizes: vibrator M2 (201, 202) 10 AWG, 0.49 V vs 0.60 limit (12 AWG gives 0.78 V); pump M1 (203, 204) 12 AWG, 0.31 V, governed by the size 12 seal range because 14 AWG passes on drop (0.49 V) but its 0.120 in OD is under the 0.134 in minimum; work lights (301, 302) 14 AWG, 0.69 V at E1 and 0.64 V at E2 vs 0.72 (16 AWG gives 1.08 V); strobes (303, 304) 16 AWG, 0.63 V at E4 and 0.55 V at E3 vs 0.72 (18 AWG gives 0.94 V); valves Y1, Y2 (101 to 104) 16 AWG, 0.33 V and 0.32 V vs 0.36 (18 AWG gives 0.49 V and 0.48 V); sensors, signals and sync 18 AWG, sensor drop under 0.02 V vs 0.16.
   - The work **agrees**
2. Segment lengths (in), route x 1.03 plus service loop, rounded up to 0.5: P1-N1 26.0, P2-N1 23.0, P3-N1 26.0, N1-N2 43.5, N2-M1 25.0, N2-S1 34.0, N2-N3 56.0, N3-M2 29.0, N3-B3 42.5, N3-N4 68.0, N4-B1 34.0, N4-Y1 32.0, N4-Y2 28.0, N4-N5 37.5, N5-E2 32.0, N5-E3 36.0, N5-N6 35.5, N6-B2 57.0, N6-E1 36.0, N6-E4 71.0. Tolerance +1.0/-0 up to 36.0 and +1.5/-0 above.
   - The work **agrees**
3. 34 wires, about 410.4 ft in total. Cut lengths (in): 101/102 240.0; 103/104 236.0; 105A/106A 128.0; 105B/106B 104.5; 105C/106C 200.5; 105D/106D 45.0; 106E 92.5; 107 230.5; 108 326.5; 109 171.0; 110 106.5; 201/202 154.5; 203/204 94.5; 301A/302A/303A/304A 233.5; 301B/302B 74.0; 301C/302C 34.5; 303B/304B 38.5; 303C/304C 109.0; 305 145.5. Tolerance +0.5/-0 for 24 to 72 in, +1.0/-0 above 72 in.
   - The work **agrees**
4. Bundle diameter and loom: N1-N2 0.620 in and N2-N3 0.569 in in 5/8 loom; P1-N1 0.398, P2-N1 0.381, N3-N4 0.488, N5-N6 0.373 in 1/2; P3-N1 0.283, N2-M1 0.246, N3-M2 0.292, N4-N5 0.352 in 3/8; all other branches 0.171 to 0.223 in 1/4. Loom totals: 1/4 32.7 ft, 3/8 9.5 ft, 1/2 12.5 ft, 5/8 8.3 ft.
   - The work **agrees**
5. 15 connectors. E3 and E4 devices have plugs, so the harness takes 3 way receptacles with pins (FC16-03-RP); all others are plugs with sockets, with P1 the key A 12 way plug (FC16-12-PS-A), P2 FC12-04-PS and P3 FC16-04-PS. P1-11 and P1-12 take FS16-PLUG.
   - The work **agrees**
6. 47 contacts: 27 FT16-S-2016, 6 FT16-S-14, 6 FT16-P-2016, 4 FT12-S-10, 4 FT12-S-1412. Labels: 1 FLB-H, 13 FLB-S, 2 FLB-L (P1 and P2).
   - The work **agrees**
7. Splices by total circular mils: SP1 and SP2 11,493 take FSP-C; SP3 and SP4 7,278 take FSP-B; SP5 6,432 takes FSP-A; SP6 8,040 takes FSP-B. SP1 to SP4 at N5, SP5 and SP6 at N3.
   - The work **agrees**
8. Customer limits met: worst case slack N1 to N4 = (43.5 + 56.0 + 68.0) + 3 x 1.5 - 162.0 = 10.0 in vs 12.0 in; N5-N6 loom OD 0.67 in passes the 0.875 in grommet bore.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
