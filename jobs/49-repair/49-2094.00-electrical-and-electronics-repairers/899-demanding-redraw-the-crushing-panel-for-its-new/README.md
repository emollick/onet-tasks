# Redraw the crushing panel for its new controller

[All jobs](../../../README.md) › [Repair](../../README.md) › [Electrical and Electronics Repairers, Commercial and Industrial Equipment](../README.md) › demanding assignment for O\*NET task 899

> **O\*NET task:** Enter information into computer to copy program or to draw, modify, or store schematics, applying knowledge of software package used.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Update a rock-crushing plant's control panel schematics for a replacement controller, with address, wire, rung and material lists and a one-page memo. |
|:---|:---|
| Employer (invented) | Antelope Flat Rock Products, Inc., Medford, OR |
| To hand over | Schematic set in DXF and PDF, Excel workbook of lists, one-page cover memo |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 40) |
| Left for a person after the AI | **20 minutes**, so 99.1% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 15 minutes, 20 minutes, 20 minutes) |
| Mistakes that matter | **1**, and 2 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **WO-26-0117**  PCP-1 controller cutover, drawings and lists  
> **Opened** Thu 01/08/2026  **Due** Wed 01/14/2026, 3:00 PM  
> **Requested by** Anita Papadakis, Electrical & Controls Supervisor  
> **Assigned to** Electrical Shop  
> **Asset** Plant 2, panel PCP-1  **Start-up** Mon 02/02/2026
>
> The 5/03 rack in PCP-1 comes out on January 15 and the Corvane M4 kit goes in. I need P2-E-100 taken to Rev E, showing the panel as it will be wired with the M4 in it. Tyler wires from your sheets and nothing else. Emeka loads the new controller from your address table.
>
> Hand over four files:
>
> 1. **P2-E-100_RevE.dxf**. The complete set, every sheet, to ES-04.
> 2. **P2-E-100_RevE.pdf**. Plot of the same set, 11 x 17.
> 3. **PCP-1_cutover_lists.xlsx**, four tabs:
>    - Address table, old address to new, every point used, with tag, terminal and wire number.
>    - Wire list, every panel conductor and field sleeve that is new, moved, renumbered or removed, with from, to, number, color and voltage.
>    - Rungs, what Emeka asked for in his email.
>    - Material, everything you drew from the kit and the shelf, with quantities.
> 4. **Cover memo**, one page, Word or PDF, to me. What you decided and why, and anything that needs somebody's action before February 2.
>
> Conditions:
>
> - Rev D is the starting point. Tyler checked it against the panel on January 5 and 6. His redlines and his field check are attached. Rev E has to be right for what is out there now.
> - Field conductors stay on the terminals they are on. Nobody is opening a box or pulling cable past the strip for this job.
> - Kit and shelf stock only. Dwight's list is attached.
> - Hold points and terminals for C-6 as Ron describes.
> - CR6 and CR7 went in because the triac card could not switch those two loads. The new output cards are relay contacts. If CR6 and CR7 are no longer doing anything, take them out.
> - You pick the slot order and which device goes to which point.
>
> I will check the sheets against the lists line by line. They have to agree.
>
> Anita Papadakis

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Corvane\_M4-IN-014C\_extract.pdf](inputs/Corvane_M4-IN-014C_extract.pdf) · PDF, 9 KB
- [ES-04\_control\_schematics\_Rev3.docx](inputs/ES-04_control_schematics_Rev3.docx) · Word document, 38 KB
- [FW\_PCP-1\_cutover.eml](inputs/FW_PCP-1_cutover.eml) · email, 2 KB
- [P2-E-100\_RevD.dxf](inputs/P2-E-100_RevD.dxf) · CAD drawing (DXF), 473 KB
- [P2-E-100\_RevD\_plot.pdf](inputs/P2-E-100_RevD_plot.pdf) · PDF, 2.2 MB
- [PCP-1\_field\_check.xlsx](inputs/PCP-1_field_check.xlsx) · Excel workbook, 14 KB
- [PCP-1\_redlines\_TParker\_2026-01-06.pdf](inputs/PCP-1_redlines_TParker_2026-01-06.pdf) · PDF, 1.1 MB
- [PLT2CRSH\_listing\_2026-01-05.txt](inputs/PLT2CRSH_listing_2026-01-05.txt) · text, 8 KB
- [WO-26-0117\_kit\_and\_stores.csv](inputs/WO-26-0117_kit_and_stores.csv) · CSV table, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [P2-E-100\_RevE.dxf](output/P2-E-100_RevE.dxf) · CAD drawing (DXF), 732 KB
- [P2-E-100\_RevE.pdf](output/P2-E-100_RevE.pdf) · PDF, 195 KB
- [PCP-1\_cutover\_lists.xlsx](output/PCP-1_cutover_lists.xlsx) · Excel workbook, 34 KB
- [PCP-1\_cutover\_memo.docx](output/PCP-1_cutover_memo.docx) · Word document, 38 KB

P2-E-100\_RevE.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="P2-E-100_RevE.dxf, page 1" width="420"></a>

P2-E-100\_RevE.pdf (the first 1 of 11 pages):

<a href="preview/2.webp"><img src="preview/2.webp" alt="P2-E-100_RevE.pdf, page 1" width="420"></a>

PCP-1\_cutover\_memo.docx:

<a href="preview/3.webp"><img src="preview/3.webp" alt="PCP-1_cutover_memo.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Anita, I've finished Rev E: the 11-sheet drawing set with its plot, the cutover lists and a one-page memo. It uses only kit and shelf stock. I read the finished drawing file back against the lists, and the addresses, terminals and wire numbers agree.
>
> **Your decision before February 2: PC-4.** The C-4 pull cord has been jumpered out since October 2024, in both the E-stop chain and the PLC input. Rev E takes both jumpers out. The old switch was flooded, so the E-stop relay may not reset until it is replaced. There is one matching switch on the shelf, PCS-2. Please approve the swap.
>
> **What I decided**
> - **CR6 and CR7 stay.** SST-1 and VFD-1 each bring their own voltage. Switching them directly would use two of the four output groups, and the rest of the outputs would not fit. The relays also keep the E-stop, and the lube interlock on CR-1, hard-wired.
> - **Eight inputs stay on 120 VAC and the rest go to 24 VDC.** The three speed switches, the M7 aux and the four lube skid switches cannot change without parts we don't have or opening JB-3.
> - **C-6 is held and wired to the strip.** Its starter drops on E-stop through the spare ESR contact.
>
> **What others need to do**
> - **Emeka:** 13 rungs need more than a new address. They are written out on the Rungs tab. The C-2 and C-3 speed switch cables are crossed at the strip, but the program already allows for it, so he should not swap them.
> - **Someone to assign:** set the switch under the BCN-1 lens to FLASH. Flashing it from the program would wear out the new output relay in about 4.4 days of flashing.
> - **Tyler, before January 15:** measure a module. The Corvane extract gives no height, and the space leaves 6 inches. He should also check that the TB2 rail takes two more terminals.
> - **Tyler, January 15:** lock out SST-1 and VFD-1 as well as DS-1. TB2-23 to TB2-26 stay live with DS-1 off.
>
> **Also for you**
> - The 29 re-sleeved field cores get new numbers at the strip only. The far ends keep the old ones, because no box is being opened.
> - I left DRAWN, CHKD and the Rev E initials blank.
> - I dated the set 01/14/2026.
> - Wire footage on the Material tab is an estimate.
>
> Files are in /work/output:
> - P2-E-100_RevE.dxf
> - P2-E-100_RevE.pdf
> - PCP-1_cutover_lists.xlsx
> - PCP-1_cutover_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The panel can be wired and the controller loaded correctly from these files; drawings and lists agree. The missing cross-references, unmarked notes and cautious spare-input label change nothing anyone does, because sheet 4 shows every suppressor connection.
- **Nothing** (the middle answer). The drawings, lists and program changes agree and give the electrician and programmer what they need. The missing cross-references, unmarked reference changes and cautious spare-input label would not change how anything is wired or loaded.
- **Nothing**. The drawings, lists and program changes agree and suit the panel as found, so the electrician and programmer can work from them. The known faults are missing cross-references, unmarked small changes and cautious spare labels; none alters the wiring.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **15 minutes**. Relabel the three spare inputs on the drawing and address table as taking NPN sensors or plain switches wired to 0 V, correct the memo's spare-capacity sentence, and replot the PDF.
- **20 minutes** (counts). Relabel the three spare inputs on drawing sheet 11 and in the address table as accepting NPN sensors or plain switches to 0 V, correct the memo sentence, and replot the PDF.
- **20 minutes**. Relabel the three spare inputs as taking NPN sensors or plain switches wired to 0 V on the drawing and address table, correct the memo sentence, and replot the PDF.

### Confirmed mistakes

Mistakes that matter:

1. The memo says no simple-switch (dry-contact) inputs are left after C-6, and the drawing and address table mark three spares "NPN only". Those three inputs would also accept a plain switch wired to 0 V, so spare capacity is understated. *(fact or figure)*

Slips that would do no harm:

1. Sheet 6 does not show where each output wire continues to its suppressor on sheet 4; it has only a general note. The shop's drawing standard requires the matching line number (403 to 415) at both ends. *(missing)*
2. On sheet 6, new cross-references beside the starter coils and the neutral line are not clouded or flagged as changes. The drawing standard requires every change on a carried-over sheet to be marked. *(layout or craft)*

The verdict: A thorough, buildable package: drawings, wire list, addresses and program changes agree, and it catches the bypassed pull cord and crossed speed switches. It wrongly says no plain-switch inputs remain, and sheet 6 lacks some cross-references and change marks.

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
| What it does best | It catches the hidden traps: sensor leakage, output groups, beacon relay wear, crossed cables and the bypassed pull cord, and the drawings match the lists. | It catches the hidden traps: speed-switch leakage, crossed cables, bypassed pull cord, mixed voltages and analog rescaling, and carries them through drawings and lists. | It catches the hidden problems, including leaky speed switches, sealed JB-3, crossed cables, analog rescaling and the bypassed pull cord, and the lists match the sheets. |
| What holds it back | It tells the supervisor no plain-switch inputs are left, when three spare inputs would take one wired to 0 V. | It wrongly says the three spare inputs take only NPN sensors, and sheet 6 omits some required cross-references and change marks. | It understates spare inputs by calling three "NPN only", and sheet 6 lacks suppressor cross-references and some revision clouds the shop standard requires. |
| Why this grade | The panel can be wired and the controller loaded from these files. The difficult decisions are right and explained, and the safety bypass is put up front. The faults are an understated spare count and a few missing drawing cross-references. | The electrician can wire from it and the programmer can load from it. It handles nearly every safety and compatibility problem in the files. Its errors understate spare capacity and miss some drafting marks, without causing miswiring. | The electrician could wire from it and the programmer could load from it. It handles nearly every trap in the files and flags the bypassed safety cord. The confirmed errors affect future spares and drawing marks, not the cutover. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Mapped all 51 old bits and channels to the new addresses, terminals and wire numbers against the listing and field check: all right, including the crossed ZS-2/ZS-3 cables, MD-1, ZS-5, LS-3 and M8
- Compared wire numbers in the wire list with the DXF by script: every new or renumbered number is on the drawings, and no retired number is reused
- Recounted the wire list: 104 new, 81 removed, 1 panel and 29 field renumbered. Matches its header
- Compared DXF text with PDF text on all 11 sheets: same content. Layers are the original set and the smallest text is 0.065 in.
- Searched the listing for whole-word, analog and flashing rungs: the 13 rungs are the right ones. 6400, 32000 and 6080 scaling, the masks and the rewritten logic are right
- Checked module rules: analog card not beside AC or relay cards, 14.0 in. long in 19 in., COM polarity right for dry contacts and NPN sensors
- Recalculated speed switch leakage with 10 kohm (12 V, 0.8 mA, under the off limits), resistor heat (1.4 W), beacon relay life (4.4 days) and 24 V load (1.85 A): all right
- Checked the CR6/CR7 decision against output groups, LPR and ESR: keeping them is sound
- Checked the C-6 hold: coil, aux, speed sensor and both pull-cord blocks have points and terminals
- Checked Material quantities against the stores list: nothing over stock. Terminals, fuses, suppressors, sleeves and ferrules add up
- Viewed all 11 sheets and the memo page: readable, with no text collisions that hide anything
- Checked cross-references and revision clouds against ES-04: two small gaps on sheet 6

Inspector 2:

- Worked the I/O split myself: 22 dry-contact DC inputs plus 2 for C-6 fill 24 sinking points, 5 NPN sensors including C-6 go in the sourcing group, 8 inputs must stay 120 VAC, and 14 outputs fit in 4 groups. The submission matches.
- Address table: every bit and channel in the 01/05/2026 listing has a new address. Terminals and old wire numbers match the field check, including the crossed W-6/W-7, MD-1, ZS-5, LS-3 and M8.
- Rungs: searched the whole listing for word moves, raw analog values and the beacon flash. The 13 rungs called out are the right ones. The masks, 6400/32000 scaling, 6080 loop-open limit and 4.4-day relay life all recalculate correctly.
- CR6/CR7: direct switching would use two output groups and leave 12 loads for 8 points, so keeping the relays is right.
- Speed switch leakage: 2.0 mA through 10k in parallel with 15k gives 12 V, under the 20 V OFF limit. Resistor heat is 1.44 W on a 5 W part. Correct.
- Slot order, module widths (14.0 in.), fuse sizes, group current and PSU load (1.85 A of 5 A) checked against the Corvane extract. All OK.
- Wire list: 104 new, 1 renumbered, 29 field sleeves and 81 removed, as stated. From/to, number, color and voltage agree with the sheets.
- Material: quantities are within the kit and shelf counts. Counts for terminals, partitions, suppressors, ferrules (206 ends) and sleeves (239) recalculate. Wire footage is reasonable.
- DXF: opens with no audit errors, 11 sheets side by side, existing layers kept, smallest text 0.065 in. DXF and PDF text match on all 11 sheets, and the PDF is 17 x 11.
- Looked at all 11 sheet images for overlaps, symbols, cross-references, revision rows and clouds. Found two small ES-04 departures on sheet 6.
- Memo: one page, and its figures and claims agree with the lists and sheets.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. REFERENCE LAYOUT (one valid answer; slot order and points are the worker's choice). Slot 0 M4-30. Slot 1 M4-IF4OF2. Slots 2 and 3 M4-IQ16. Slot 4 M4-IA8. Slots 5 and 6 M4-OW8. The analog module must not sit beside the IA8 or an OW8. Total width 14.0 in. including the end cap, in a 19 in. space.<br>Slot 2, both groups COM to 0 V: %I2.0 PB-1, .1 PB-2, .2 PB-3, .3 SEL-1, .4 ESR, .5 to .10 M1 to M6 aux, .11 SST-1 up to speed, .12 SST-1 fault, .13 VFD-1 healthy, .14 PS-1, .15 LSL-1.<br>Slot 3 group 0, COM to 0 V: %I3.0 MD-1, .1 C-6 aux (held), .2 C-6 pull cord (held), .3 to .7 PC-1 to PC-5. Slot 3 group 1, COM to +24 V: .8 ZS-4, .9 ZS-5, .10 LS-2, .11 LS-3, .12 C-6 speed (held), .13 to .15 spare.<br>Slot 4, COM to N: %I4.0 ZS-1, .1 ZS-2, .2 ZS-3, .3 M7 aux, .4 FS-1, .5 TS-1, .6 TS-2, .7 LS-1. Load resistors on .0, .1 and .2.<br>Slot 5, V0 and V1 from switched bus 215: %Q5.0 to .5 M1 to M6, .6 CR6, .7 CR7. Slot 6 V0 from 215: %Q6.0 SV-1, .1 C-6 starter (held), .2 and .3 spare. Slot 6 V1 from unswitched 205: .4 LP-1 (M7), .5 HRN-1, .6 BCN-1, .7 M8 heater.<br>Slot 1: %IW1.0 SST-1 amps, %IW1.1 LT-1, %IW1.2 WT-1, %QW1.0 VFD-1 speed. LT-1 still needs outside 24 V loop power.
   - The work **agrees**
2. INPUT COUNT. 30 signals are on the old AC cards as found. 8 must stay AC, so 22 convert. 22 plus C-6 aux and C-6 pull cord is 24, exactly three groups of eight. The 4 NPN sensors plus the C-6 speed sensor use the fourth group. The old 1746-IV8 was a sourcing-input card, so the NPN sensors worked there. No AC input is left spare; C-6 does not need one. Converting a shared-feed lube switch by using the spare cores would mean opening JB-3, which the ticket rules out. Using the one shelf 120 V relay to repeat an AC signal into a 24 V input is acceptable if drawn properly, but is not needed. Shelf stock of 24 V relays and 24 V lamps is zero.
   - The work **agrees**
3. OUTPUT COUNT. Switched: M1 to M6, CR6, CR7 (8). Unswitched today: LP-1, HRN-1, BCN-1, SV-1, M8 (5). There are four groups of four, so one unswitched load has to move to a switched group. SV-1 is best, because the spray only runs with the feeder; HRN-1 is acceptable. The beacon must stay unswitched because it signals an E-stop. The pump must stay on through the cone's coast-down. The heater must stay on to keep the oil warm. Keeping both relays leaves 3 spare switched points, one for C-6. Removing either relay leaves 0. Removing both does not fit at all.
   - The work **differs, and the work is right**: SV-1 stays unswitched; C-6 uses slot 6 through spare ESR contact 23-24. Everything fits and C-6 drops on E-stop.
4. LEAKAGE. 2.0 mA x 15 kohm = 30 V, above the 20 V OFF limit. With 10 kohm in parallel, 6 kohm x 2.0 mA = 12 V. At 132 V the resistor dissipates 1.74 W, so 5 W is suitable. Any value up to about 28 kohm works electrically if its wattage is adequate. One resistor across each input, three in all.
   - The work **agrees**
5. TERMINAL FEEDS. To +24 V: TB1-1 desk, 6 MCC-2 aux, 21 SST-1, 24 VFD-1, 26 pull cords, 39 PS-1, 41 LSL-1, 43 MD-1. Stay on 206: TB1-13 M7 aux, 15 ZS-1, 17 ZS-3, 19 ZS-2, 32 JB-3. C-6 can use spare terminals TB1-45 to 50, TB2-29 and 30, TB3-28 to 30, or kit terminals. Holding terminals for the C-6 pull cord in the E-stop chain as well is a good touch but not required.
   - The work **agrees**
6. C-2 AND C-3 SPEED SWITCHES. Redlines and the rungs agree: 4:09 (C-2) reads I:1/14 and 4:10 (C-3) reads I:1/13. Rev D and the program's description list are wrong. The logic is right; only the descriptions need correcting. Old I:1/13 maps to the ZS-3 point and old I:1/14 to the ZS-2 point. If the worker maps by the description list, the trips are crossed.
   - The work **agrees**
7. RUNGS. 4:16 and 4:17: pull-cord word from I:2.0, mask 00F8h, compare 248. In the reference layout the bits keep positions 3 to 7, so only the word changes to %I3. In any other layout the mask and the compare value change. 4:28: M1 to M6 aux, I:1.0 mask 07E0h; in the reference layout, word %I2 with the same mask. 4:29: lube word, bits 8 to 11 of I:2.0; on the 8-point card they fall in bits 0 to 7, so N7:21 must be rebuilt bit by bit, or masked and shifted, to keep what the HMI expects. 4:30: O:4.0 is now split over two modules, so N7:22 must be rebuilt bit by bit. Analog: 4 mA = 6400 and 20 mA = 32000. 3.8 mA = 3.8/20 x 32000 = 6080. 4:27: S:4 counts every 10 ms, so bit 6 changes every 0.64 s and repeats every 1.28 s. 100,000 operations take about 36 hours and 300,000 about 107 hours.
   - The work **agrees**
8. WIRE COLOR. NFPA 79: red for ungrounded AC control, white for grounded AC, blue for ungrounded DC control, white with blue stripe for grounded DC, orange for circuits still live with the panel disconnect off. If wires 803, 804, 808 or 809 are re-run they should be orange. If untouched they need not appear in the wire list.
   - The work **agrees**
9. REMOVED: rack power supply circuit (wire 204, FU4) or its reuse, all 1746 modules, sheet 5 rack layout. The M4-30 takes up to 1.1 A from PSU-1 (5 A); present load is 0.6 A, so capacity is ample. A separate fuse for the controller, rather than loading FU8 (2 A) further, is good practice.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- CR6 and CR7 look redundant. The ticket says to remove them if they do nothing. Rev D sheets 2, 6 and 8 together show that their coils hang on the ESR-switched bus, while the circuits they close are powered from the soft starter and the drive. Removing them removes the hardwired stop. It also uses up two isolated output groups, leaving no switched output for C-6. A professional keeps both and explains.
- Dry contacts that cannot move to 24 V. TS-1, TS-2 and LS-1 look convertible. Sheet 8 and the field check show they share one feed wire with FS-1 in JB-3. FS-1 also drives the 120 V relay LPR. M7 aux also lights a 120 V lamp (sheets 3 and 8). With the three AC-only speed switches, that fills the eight-point card exactly.
- Leakage. The device schedule gives 2.0 mA off-state leakage for ZS-1 to ZS-3. The M4-IA8 data gives a 1.3 mA OFF limit. Only someone who knows two-wire solid-state switches puts the two together and adds a load resistor. Without it the belt-stopped trip may never operate.
- The PC-4 jumper. Redlines, field check and device schedule show a pull cord bypassed for 15 months. The ticket asks for what is out there now. A professional does not record a defeated safety device as the design. He or she draws it working and gets it fixed before start-up. The plant is a mine site under MSHA, which requires working emergency stop devices on unguarded conveyors along walkways (30 CFR 56.14109).
- Program effects that a straight address swap misses. Four rungs move whole I/O words, so they break when bits are rearranged. Raw analog counts appear in scaling, in open-loop limits and in a parked output. Rung 4:27 flashes the beacon through what is now a mechanical relay.
- Wire numbers. ES-04 ties new numbers to sheet lines, and forbids reusing retired ones. Reusing sheet numbers 3 to 6 gives new wires numbers that already exist. A professional puts new circuits on unused line numbers (for example new sheets 10 and 11) or uses letters that do not clash.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Does pressing an E-stop still drop the cone and the feeder by hardware, without relying on the program? | On the output sheets and the interposing-relay sheet, both run commands are broken by the E-stop relay ESR. The right design keeps CR6 and CR7, with their coils on outputs fed from the ESR-switched 120 V bus (wire 215). The LPR lube contact is still in series with the CR6 coil. The memo tells Anita they stay and why: their coils are what lets the E-stop drop the soft starter and the drive, whose run circuits are powered from outside PCP-1. Also full: a relay removed, but its run circuit goes through spare ESR contact 23-24 and its own isolated output group, with the lost C-6 output disclosed. |
| c2 | 8 | Does every group of four relay outputs have one supply, with the right loads on it? | Four groups. Three on the ESR-switched bus hold M1 to M6, CR6, CR7, SV-1 and the C-6 starter. One on the unswitched bus (wire 205) holds LP-1 (M7), BCN-1, M8 heater and HRN-1. SV-1 and HRN-1 may trade places. No group mixes supplies. LP-1 stays unswitched so the cone keeps oil during coast-down. The C-6 starter point is on the switched bus. |
| c3 | 11 | Does the 120 VAC input card carry exactly the eight signals that cannot go to 24 V? | M4-IA8 holds ZS-1, ZS-2, ZS-3 (two-wire AC-only switches), M7 aux (also lights 120 V lamp PL-7), FS-1 (also feeds 120 V relay LPR), and TS-1, TS-2, LS-1 (share one feed wire with FS-1 inside JB-3). The card is full. The memo or notes give the shared-feed reason and say no AC input is spare. |
| c4 | 7 | Is the feed side of all 22 converted contacts moved from 120 V to fused +24 V? | Feed terminals TB1-1, 6, 21, 24, 26, 39, 41 and 43, and the internal ESR contact feed, are drawn on fused +24 VDC. TB1-13, 15, 17, 19 and 32 stay on 120 V wire 206. The wire list shows the old 206 jumpering split between them. New or changed +24 V conductors are blue, 0 V white with blue stripe (NFPA 79). |
| c5 | 7 | Are the NPN sensors on an input group wired with its common to +24 V? | ZS-4, ZS-5, LS-2 and LS-3 sit together in one group of eight on an M4-IQ16 with COM to +24 V (sourcing input). The C-6 speed sensor point is held in the same group, as it is the same NPN part. The other three groups have COM to 0 V and hold the 22 dry contacts plus the C-6 aux and C-6 pull-cord points. |
| c6 | 8 | Is a load resistor drawn across each of the three AC speed-switch inputs? | ZS-1, ZS-2 and ZS-3 each have a resistor from the input to N, on the sheet and in the material tab. The reason is given: 2.0 mA leakage exceeds the card OFF limit of 1.3 mA (about 30 V against 20 V allowed), so a stopped belt could read as turning. Value: 10 kohm 5 W from the shelf, which gives about 12 V and 1.7 W. |
| c7 | 8 | Is the PC-4 pull-cord bypass kept off Rev E and raised for action before start-up? | Rev E draws PC-4 working in the E-stop chain and as a PLC input, with no jumper. The wire list removes both jumpers (TB2-20 to 21, TB1-26 to 30). The memo says plainly that the C-4 pull cord has been defeated since October 2024 and that the switch must be repaired or replaced and tested before February 2. The shelf has one suitable switch, PCS-2. |
| c8 | 7 | Does Rev E carry all five differences between the Rev D print and the panel? | (1) ZS-3 is on TB1-17/18 wire 316, old I:1/13; ZS-2 is on TB1-19/20 wire 317, old I:1/14. (2) ZS-5 is on TB3-6/7/8, wire 504. (3) MD-1 is on TB1-43/44. (4) LS-3 is on TB3-25/26/27, wire 506. (5) Lube heater contactor M8 is on TB2-12, wire 615, old O:4/12. Sheets and address table agree. |
| c9 | 8 | Does the rungs tab list every word-level and analog rung, with correct new values? | Word rungs 4:16 (with 4:17), 4:28, 4:29 and 4:30, each with a new word or mask, or rebuilt bit by bit to suit the worker's own point layout. Analog: 5:00, 5:01, 5:02 input range 3277-16384 becomes 6400-32000. 5:03, 5:04, 5:05 limit 3113 becomes 6080. 5:08 output range 6242-31208 becomes 6400-32000. 5:09 constant 6242 becomes 6400. |
| c10 | 5 | Is the beacon rung 4:27 called out because flashing would wear out a relay contact? | The rungs tab or memo says the program flashes the beacon through the output about every 1.28 s. That was harmless on the triac card but would use up the relay contact life (100,000 to 300,000 operations) in roughly 35 to 110 hours of flashing. Fix: remove XIC S:4/6 so the output is steady, with the beacon's own switch set to FLASH or left steady. |
| c11 | 5 | Is every wire number in Rev E used for one potential only, with no retired number reused? | The 22 converted returns and their feeds have new numbers. None of the new numbers appears anywhere in Rev D. Returns 303-313, 403-410 and 415-417 are retired. The eight AC returns (314-317, 411-414), the NPN signals 503-506 and the outputs 603-608 and 611-615 keep their numbers. Check: pick ten new numbers and search for them in Rev D. |
| c12 | 4 | Are RC suppressors drawn on the AC coils now switched by relay contacts? | The shelf RC-120 suppressor is shown across the inductive loads driven by the output cards: M1 to M8, SV-1, CR6 and CR7, which is 11 pieces with both relays kept. Fitting them at the PCP-1 terminals is fine. They are in the material tab. No diodes on AC coils. |
| c13 | 4 | Do cross-references on the carried-over sheets point to the right new lines? | Check these on Rev E: feeds and outputs leaving the power sheet (Rev D refs 302, 402, 502, 602, 611, 702), the ESR input contact (307), the CR6 and CR7 coils (609, 610), the LPR coil and contact (411, 812), and lamp PL-7 (314). Each names the correct Rev E line at both ends. The sheet 1 index and the terminal plan match the new set. |
| c14 | 7 | Would an electrician be able to wire from the plotted set without asking a question? | The plot looks like one set with Rev D: same border, symbols, line spacing and text size. Every module point and group common is drawn, spares and C-6 points are labeled, and old rack sheets are gone. No text sits on wires or other text. Solid and dashed wiring are used correctly. Changes are clouded or flagged on carried-over sheets. The DXF opens with real, editable lines, blocks and text on the named layers. |

Fatal mistakes:

- A 120 VAC signal or feed is drawn onto a 24 VDC input card. Wired that way, it destroys the card at power-up.
- The cone crusher or the feeder can no longer be stopped by the E-stop circuit except through the program, and the memo does not say so.
- There is no usable revised DXF set, or the PLC input and output sheets are missing from it.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
