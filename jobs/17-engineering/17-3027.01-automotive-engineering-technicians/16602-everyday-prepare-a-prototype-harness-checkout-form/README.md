# Prepare a prototype harness checkout form

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Automotive Engineering Technicians](../README.md) › everyday assignment for O\*NET task 16602

> **O\*NET task:** Read and interpret blueprints, schematics, work specifications, drawings, or charts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a wiring schematic, harness layout and change notice, and fill in the bench checkout form for a prototype bus cooling-fan harness. |
|:---|:---|
| Employer (invented) | Rosecrans Thermal Systems, Los Angeles, CA |
| To hand over | Excel workbook (completed harness checkout form) |
| Time a person needs from scratch | **8 hours** (three estimates: 7, 8, 8.5) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Wayne Montgomery <wmontgomery@rosecransthermal.com>  
> **To:** Isabella Boudreaux <iboudreaux@rosecransthermal.com>  
> **Cc:** Justin Ortega <jortega@rosecransthermal.com>  
> **Date:** Monday, October 12, 2026, 7:52 AM  
> **Subject:** Checkout form for fan harness 4471-212, SN P-003
>
> Isabella,
>
> The 6-fan prototype harness comes in from Harbor Loom on Wednesday. Justin is checking it on the bench Thursday morning, before it goes on the cooling stand. I need you to make up the EF-112 checkout form for it.
>
> Work from the schematic (4471-210 Rev C) and the harness layout (4471-211 Rev C). ECN 2614 is approved but not on the drawings yet. The harness is being built with it, so the form has to match Rev C plus the ECN.
>
> Fill in all four tabs the way ES-0417 lays out:
>
> - Visual: connectors, cavities wired and plugged, fuses and relays
> - Continuity: every wire and bus bar connection, with length and milliohm limit
> - Isolation: circuits, pairs and the CAN termination reading
> - Power-up: expected voltage at each point in states A to F
>
> Fill in what you can on the cover too. The blank form only has a few lines per table, so add as many as you need. Leave the measured, pass/fail and initials columns empty, along with the equipment block. Justin fills those in.
>
> He will have the form and a meter in front of him, not the drawings, so he needs to be able to go line by line without looking anything up. He'll print it, so please check that it prints cleanly.
>
> Send me the finished workbook (.xlsx) by end of day Wednesday. Name it EF-112_4471-212_P-003.xlsx.
>
> Thanks,  
> Wayne
>
> Wayne Montgomery  
> Test Lab Supervisor  
> Rosecrans Thermal Systems, Los Angeles
>
> Attached:  
> 4471-210_RevC_schematic.pdf  
> 4471-211_RevC_harness_layout.pdf  
> ECN_2614.pdf  
> ES-0417_RevE_harness_checkout_spec.pdf  
> EF-112_RevD_blank.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [4471-210\_RevC\_schematic.pdf](inputs/4471-210_RevC_schematic.pdf) · PDF, 26 KB
- [4471-211\_RevC\_harness\_layout.pdf](inputs/4471-211_RevC_harness_layout.pdf) · PDF, 6 KB
- [ECN\_2614.pdf](inputs/ECN_2614.pdf) · PDF, 44 KB
- [EF-112\_RevD\_blank.xlsx](inputs/EF-112_RevD_blank.xlsx) · Excel workbook, 11 KB
- [ES-0417\_RevE\_harness\_checkout\_spec.pdf](inputs/ES-0417_RevE_harness_checkout_spec.pdf) · PDF, 56 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [EF-112\_4471-212\_P-003.xlsx](output/EF-112_4471-212_P-003.xlsx) · Excel workbook, 23 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Wayne,
>
> The EF-112 for harness 4471-212, SN P-003 is ready: EF-112_4471-212_P-003.xlsx. It matches Rev C of both drawings plus ECN 2614.
>
> | Tab | Contents |
> |---|---|
> | 1 Visual | 14 connectors, 4 ring terminals, 9 fuses, 2 relays |
> | 2 Continuity | 65 lines: 33 single wires, 22 spliced paths, 10 bus bar connections |
> | 3 Isolation | 38 circuits, 9 pairs, and the CAN termination reading: 120 Ω, accept 114 to 126 |
> | 4 Power-up | 13 cavities in states A to F |
>
> **Where ECN 2614 makes the form differ from the Rev C drawings**
> - **Fan 6 diag:** wire 146 is at J3-30, and J3-18 is plugged.
> - **XS3 pinout:** A is return, B is +5 V and C is signal.
> - **F7:** 10 A.
> - **Trunk P4 to P5:** 950 mm. This raises the length and limit on the CAC fan power, command and diag wires, the charge air temp wires and the CAN legs to XT1.
>
> Pin and fuse changes are marked in Remarks, so Justin won't take them for build errors.
>
> **Before Thursday**
> 1. **Terminator plug TP1:** the CAN termination reading needs it. The schematic mentions it but gives no part number, and it isn't in the connector schedule. Please check that it is coming with the harness or that we have one in the lab.
> 2. **Cover:** I put in my name as preparer, and yours and Justin's in the release block. The prepared-by date, release initials and dates, and the equipment block are blank.
>
> **Added to the blank form**
> - Each test tab has short setup notes, and tab 4 has a table of the six states by cavity number, so Justin doesn't need ES-0417 beside him.
> - Wire colors are spelled out, and spliced lines show both leg lengths in Remarks.
> - One measured cell is grayed out: battery circuit to battery +, which ES-0417 excludes.
>
> It prints on 10 landscape Letter pages, with column headings on every page and the harness and serial number at the top. I checked the pages in LibreOffice, not Excel, so take a quick look at print preview before printing.
>
> Isabella

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | nothing | 0 | 0 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every wire, length, limit, fuse rating and expected voltage matches the drawings plus the approved change, and it prints cleanly. The blank preparation date is jotted in when she signs it off and affects no test.
- **Nothing** (counts). Every wire, length, limit and expected voltage matches the drawings plus the approved change, and the form prints cleanly. The blank preparation date can be penned in at signing and affects no test.
- **Nothing**. Every wire, length, limit and expected voltage I checked matches the drawings plus the approved change, and it prints cleanly. The blank preparation date is a pen stroke on signing and affects no test.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The cover names Isabella Boudreaux as preparer but leaves the preparation date as a blank line. The request asked for the cover to be filled in where possible, so she has to add the date by hand before sending it. *(missing)*

The verdict: The form is complete and accurate: every wire, length, limit, isolation check and expected voltage matches the drawings plus the approved change, and it prints cleanly for line-by-line bench use. The only gap is the blank preparation date on the cover.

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
| What it does best | Every wire, limit and expected voltage matches the drawings plus the approved change, so Justin can test line by line without looking anything up. | Every wire, limit and expected voltage matches Rev C plus the engineering change, with setup notes so the technician needs no drawings. | All 65 continuity lines carry correct lengths and limits, with every change from the engineering change notice worked in and flagged. |
| What holds it back | The preparation date on the cover is left as a blank line, so it must be written in by hand. | The preparation date on the cover is left blank and must be written in by hand. | The preparation date on the cover is left as a blank line to be filled in by hand. |
| Why this grade | I recalculated all 55 wire limits without finding an error, and all four design changes are carried through. Setup notes and test states are on the sheets, and it prints cleanly. Most professionals would slip somewhere in this much detail. | All 65 continuity lines, the isolation list and the six power states check out, including the less obvious effects of the design change. It prints cleanly and can go to the bench as is. | I recalculated every resistance limit and checked the wire lengths, circuits and voltages against the drawings and found no errors. Setup notes let the technician work without drawings, and it prints cleanly. Most professionals would slip somewhere. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Every wire, length, limit and expected voltage matches the drawings plus the approved change. All four tabs are complete, the technician's columns are blank, and it prints cleanly on ten pages. It can go to the bench.
- **Nothing** (counts). Every wire, length, resistance limit and expected voltage matches the drawings plus the approved change. The form prints cleanly, and the technician can follow it line by line. Only the preparer's date is left to write in.
- **Nothing**. I checked the wires, lengths, resistance limits, circuits and expected voltages against the drawings, change notice and test standard, and all agree. The form prints cleanly, and the technician can follow it without the drawings.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The checkout form is complete and correct: every wire length, resistance limit, isolation line and expected voltage matches the drawings with the approved change included. It prints cleanly, can be used without the drawings, and no mistakes were found.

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
| What it does best | All 65 continuity lines, including spliced paths and the change notice's longer trunk, carry correct lengths and resistance limits. | Every wire, splice path, limit and expected voltage matches the drawings plus the change notice, with changed pins flagged right where the technician reads them. | Every wire length, resistance limit, pin change and expected voltage I checked matches the drawings plus the engineering change, so the technician can test line by line. |
| What holds it back | Print layout was checked only in LibreOffice, so the supervisor must still preview it in Excel; the prepared-by date is blank. | Printing was checked only in LibreOffice, and the prepared-by date is left blank for someone to fill in. | The power-up tab squeezes twelve voltage columns onto one page, leaving narrow boxes for handwritten readings, and printing was not checked in Excel. |
| Why this grade | Every limit recalculated correctly, all four design changes were carried through, and the technician can work from the printed pages alone. Most professionals would slip somewhere in this many lines; this also flags a possibly missing test plug. | All 65 continuity limits recalculate correctly, the change notice is carried through every tab, and the bench technician can work without drawings. Most professionals would slip somewhere in this much detail. It also warns about the unlisted terminator plug. | Forms like this usually contain a wrong length, missed splice or overlooked change. This one has none that matter, adds bench setup notes, prints cleanly, and warns that a needed terminator plug has no part number. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Tab 2, wire lines: rebuilt all 55 lengths from the layout branches, trunk and splice positions with ECN 2614 P4-P5 = 950 mm. Every length matches.
- Tab 2, limits: recalculated all 55 milliohm limits from ES-0417 Table 1, plus 5 mΩ per terminal and 3 mΩ per splice, rounded up. All match, including the mixed 8+12 AWG ground lines.
- Tab 2, bus bars: traced 4 from the battery stud and 6 from the relay 87 terminals on schematic sheet 1. All 10 are listed at 5 mΩ.
- Tab 2, wire data: checked numbers, gauges, colors, cavities and functions against schematic sheets 1 to 3 plus the ECN. All match.
- Tab 1, connectors: checked 14 connectors and 4 rings for part number, wired cavities and plugs. All correct, with J3-18 plugged, J3-30 wired and the XS3 pinout per the ECN.
- Tab 1, fuses and relays: checked F1 to F9, K1 and K2. Ratings are correct, with F7 at 10 A per the ECN.
- Tab 3, circuits: counted the non-ground circuits independently and got 38. The form lists the same 38, each with a valid probe point. Battery to battery + is correctly N/A.
- Tab 3, pairs and termination: 9 pairs are correct. Termination of 120 Ω with limits 114 to 126 is correct for the harness alone on the bench.
- Tab 4: worked out the fed cavities and their voltages in states A to F from the circuit. All 13 cavities and 78 expected values match, including 0 V at both relay drivers in state F.
- Cover: project, revisions, ECN date, supplier and PO, and names match the inputs. The equipment block and the measured, P/F and initials cells are blank as asked.
- Printing: viewed all 10 page images and checked scale, column widths and row heights against Letter landscape. Nothing is clipped or overlapping, and headings repeat.
- Message: the counts (65 lines as 33 + 22 + 10, 38 circuits, 9 pairs, 13 cavities, 10 pages), the ECN summary and the TP1 warning are all true.

Inspector 2:

- Tab 1: checked all 18 connector and ring rows (P/N, wired and plugged cavities) against schematic sheets 1 to 4 plus ECN 2614. J3 has 29 wired and 6 plugged (18, 31 to 35), J2-6 is plugged, and XD1 F, G, H, J are plugged. All match.
- Tab 1: checked 9 fuses and 2 relays against the schedule. F7 is changed to 10 A per the ECN. All match.
- Tab 2: rebuilt all 55 wire and splice path lengths from the layout with P4 to P5 at 950 mm. This included the doubled-back CAN legs at S105, S106 and S107. All match.
- Tab 2: recalculated all 55 milliohm limits from Table 1, plus 5 mΩ per end and 3 mΩ per splice, rounded up, with 8 and 12 AWG legs added separately. All match.
- Tab 2: checked endpoints, gauges and colors against the schematic, including the ECN moves (146 to J3-30, XS3 A/B/C). The 10 bus bar lines at 5 mΩ are complete and correct.
- Tab 3: counted the non-ground circuits independently and got 38, the same as the form. Probe points are valid, grounds are excluded, and battery to battery + is N/A.
- Tab 3: the 9 pairs match ES-0417 6.4. Termination of 120 Ω, 114 to 126, is right for the harness by itself.
- Tab 4: worked out states A to F from the circuit for all 13 cavities, including coil feed-through at J3-11 and J3-12 and state F with the interlock open. All 78 values match. RT1 and J2-1 are correctly left out.
- Cover: project, revisions, ECN date, supplier and PO match the ECN and drawings. The equipment, measured, pass/fail and initials cells are blank as asked.
- Print: the 10 page images have no clipped or overlapping text, and headings repeat. Converting the workbook again in LibreOffice also gave 10 pages, and the column widths at the set scale fit landscape Letter.
- Message: the counts (14 connectors, 4 rings, 65 lines = 33 + 22 + 10, 38 circuits, 9 pairs, 13 cavities) and the TP1 statement are true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Continuity tab has 65 lines: 55 wire lines (33 unspliced wires plus 22 A-leg-to-other-leg paths through splices S101-S108) and 10 bus bar lines at 5 mΩ (BAT stud to K1-30, K2-30, F7-1, F9-1; K1-87 to F1-1, F2-1, F3-1; K2-87 to F4-1, F5-1, F6-1).
   - The work **agrees**
2. Wire lines with length and limit (length from layout with P4-P5 = 950 per ECN; mΩ = Table 1 x length + 5 per end terminal + 3 per splice, rounded up): 101 RT1 to FRB1-BAT 1650 mm 11 mΩ; 111 F1-2 to XF1-A 3250 mm 29 mΩ; 112 F2-2 to XF2-A 3660 mm 32 mΩ; 113 F3-2 to XF3-A 4070 mm 34 mΩ; 114 F4-2 to XF4-A 4200 mm 35 mΩ; 115 F5-2 to XF5-A 4610 mm 37 mΩ; 116 F6-2 to XF6-A 5020 mm 40 mΩ; 131 J3-5 to XF1-C 2700 mm 73 mΩ; 132 J3-6 to XF2-C 3110 mm 82 mΩ; 133 J3-7 to XF3-C 3520 mm 92 mΩ; 134 J3-8 to XF4-C 3650 mm 95 mΩ; 135 J3-9 to XF5-C 4060 mm 104 mΩ; 136 J3-10 to XF6-C 4470 mm 114 mΩ; 141 J3-13 to XF1-D 2700 mm 110 mΩ; 142 J3-14 to XF2-D 3110 mm 125 mΩ; 143 J3-15 to XF3-D 3520 mm 140 mΩ; 144 J3-16 to XF4-D 3650 mm 145 mΩ; 145 J3-17 to XF5-D 4060 mm 160 mΩ; 146 J3-30 to XF6-D 4470 mm 175 mΩ; 151 F7-2 to J3-1 1250 mm 29 mΩ; 152 F9-2 to XD1-B 1280 mm 40 mΩ; 153 J2-1 to F8-1 1050 mm 35 mΩ; 156 J3-11 to K1-85 1250 mm 39 mΩ; 157 J3-12 to K2-85 1250 mm 39 mΩ; 161 J3-3 to RT4 850 mm 23 mΩ; 162 J3-4 to RT4 850 mm 23 mΩ; 163 XD1-A to RT4 880 mm 31 mΩ; 181 J2-5 to J3-19 1800 mm 77 mΩ; 191 J3-20 to XS3-B 1770 mm 76 mΩ; 192 J3-21 to XS1-1 1700 mm 73 mΩ; 193 J3-22 to XS2-1 4280 mm 168 mΩ; 194 J3-23 to XS3-C 1770 mm 76 mΩ; 199 J3-25 to J3-26 150 mm 16 mΩ; 121A+121B RT2 to XF1-B 400+500 mm 17 mΩ; 121A+121C RT2 to XF2-B 400+910 mm 20 mΩ; 121A+121D RT2 to XF3-B 400+1320 mm 22 mΩ; 122A+122B RT3 to XF4-B 450+500 mm 17 mΩ; 122A+122C RT3 to XF5-B 450+910 mm 20 mΩ; 122A+122D RT3 to XF6-B 450+1320 mm 22 mΩ; 154A+154B F8-2 to J3-2 750+500 mm 42 mΩ; 154A+154C F8-2 to SW1-1 750+2300 mm 84 mΩ; 155A+155B SW1-2 to K1-86 2900+150 mm 84 mΩ; 155A+155C SW1-2 to K2-86 2900+150 mm 84 mΩ; 171A+171B J2-2 to J3-27 1650+550 mm 64 mΩ; 171A+171C J2-2 to XT1-A 1650+2950 mm 120 mΩ; 171A+171D J2-2 to XD1-C 1650+580 mm 65 mΩ; 172A+172B J2-3 to J3-28 1690+590 mm 66 mΩ; 172A+172C J2-3 to XT1-B 1690+2910 mm 120 mΩ; 172A+172D J2-3 to XD1-D 1690+620 mm 67 mΩ; 173A+173B J2-4 to J3-29 1730+630 mm 101 mΩ; 173A+173C J2-4 to XT1-C 1730+2870 mm 183 mΩ; 173A+173D J2-4 to XD1-E 1730+660 mm 102 mΩ; 195A+195B J3-24 to XS1-2 1130+570 mm 76 mΩ; 195A+195C J3-24 to XS2-2 1130+3150 mm 171 mΩ; 195A+195D J3-24 to XS3-A 1130+640 mm 79 mΩ.
   - The work **agrees**
3. ECN 2614 is carried through: wire 146 runs J3-30 to XF6-D; XS3-A is return (195D), XS3-B is +5V (191), XS3-C is signal (194); F7 is 10 A; the 950 mm trunk lengthens only runs crossing P4-P5 (114-116, 134-136, 144-146, 193, 195A+195C, 171/172/173 to XT1), not the RT3 fan grounds.
   - The work **agrees**
4. Visual tab: 14 connectors and 4 rings. J3 has 29 wired cavities (1-17, 19-30) and plugs in 18 and 31-35; J2 wired 1-5, plug 6; XD1 wired A-E, plugs F, G, H, J; all other connectors fully wired. F1-F6 25 A, F7 10 A, F8 5 A, F9 5 A, K1 and K2 70 A 24 V.
   - The work **agrees**
5. Isolation tab: 38 non-ground circuits with fuses and relays out, all to ground at 10 MΩ minimum, and 37 of them (all but the battery circuit) to battery +. The K1-87 and K2-87 buses are circuits of their own. Ground circuits are 121, 122 and 161/162/163. 9 pairs: CAN\_H-CAN\_L, CAN\_H-shield, CAN\_L-shield, and C-D in each of XF1-XF6.
   - The work **agrees**
6. CAN termination at J2-2 to J2-3 with the harness plug fitted is 120 Ω (114 to 126), not 60 Ω, because the second terminator is on the bus and not in this harness.
   - The work **agrees**
7. Power-up tab has 13 points, states A/B/C/D/E/F in volts: J3-1 and XD1-B 24 in all; J3-2 and SW1-1 0/24/24/24/24/24; SW1-2 0/0/24/24/24/0; J3-11 0/0/24/0/24/0; J3-12 0/0/24/24/0/0; XF1-A to XF3-A 0/0/0/24/0/0; XF4-A to XF6-A 0/0/0/0/24/0. J3-11 and J3-12 read 24 V through the relay coils when not jumpered to ground.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
