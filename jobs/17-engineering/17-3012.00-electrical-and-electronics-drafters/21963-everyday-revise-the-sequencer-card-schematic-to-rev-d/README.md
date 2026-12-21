# Revise the sequencer card schematic to Rev D

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronics Drafters](../README.md) › everyday assignment for O\*NET task 21963

> **O\*NET task:** Compare logic element configuration on display screen with engineering schematics and calculate figures to convert, redesign, or modify element.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Check an old CAD schematic of a control card against the correct print, fix it, then redraw it for new 5-volt logic chips and eight valves. |
|:---|:---|
| Employer (invented) | Deadwood Avenue Electronics, Rapid City, SD |
| To hand over | Schematic drawing (DXF and 11x17 PDF) and Excel parts list |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | DeepSeek V4.1 Flash: nothing; GPT-6.1 Terra: nothing |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Alan Kaplan, Plant Electrical Engineer, Dark Canyon Lime Co.  
> **To:** Dana Burke, Drafting, Deadwood Avenue Electronics <dburke@deadwoodaveelectronics.com>  
> **Date:** Tuesday, January 13, 2026, 7:42 AM  
> **Subject:** E-4417 sequencer card, Rev D schematic, need by Tues 1/20
>
> Dana,
>
> We need E-4417 taken to Rev D. It's the pulse-jet sequencer card for our kiln baghouses. EC 26-003 is attached and covers the change: 12 V CMOS to 5 V 74HC, six rows to eight, new timing, and a manual clean input.
>
> Start by putting our CAD file up against the scan of the Rev C print. The print is right. The cards in service were built from it and they work. The CAD file was redrawn from the print in 2014 and nobody ever checked it, and one of my techs has already found something wrong in it. Fix whatever doesn't match, then make the EC changes in the same file. Work out the new resistor values from the figures in the EC.
>
> Send me:
>
> 1. E-4417 Rev D schematic, DXF, full D size, same border, layers and symbols as the current file
> 2. PDF plot of the same sheet at 11x17
> 3. Rev D parts list, Excel, same layout as the Rev C list
>
> List what you corrected in the Rev D revision entry so my techs know what was wrong in the old file. The EC says what else goes on the sheet. Put yourself down as drawn by and leave Checked blank. I'll check it and sign.
>
> The board layout gets done straight from this schematic, so pin numbers have to be right for the new parts.
>
> Attached:
> - E-4417_revC_print_scan.pdf
> - E-4417_revC.dxf
> - EC_26-003.docx
> - E-4417_parts_list_revC.xlsx
> - device_data_sheet.pdf (pinouts, old parts and new)
>
> Alan Kaplan  
> Dark Canyon Lime Co.  
> Rapid City, SD

Files that came with it ([all of them as text](inputs-as-text.md)):

- [E-4417\_parts\_list\_revC.xlsx](inputs/E-4417_parts_list_revC.xlsx) · Excel workbook, 7 KB
- [E-4417\_revC.dxf](inputs/E-4417_revC.dxf) · CAD drawing (DXF), 143 KB
- [E-4417\_revC\_print\_scan.pdf](inputs/E-4417_revC_print_scan.pdf) · PDF, 587 KB
- [EC\_26-003.docx](inputs/EC_26-003.docx) · Word document, 38 KB
- [device\_data\_sheet.pdf](inputs/device_data_sheet.pdf) · PDF, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [E-4417\_parts\_list\_revD.xlsx](output/E-4417_parts_list_revD.xlsx) · Excel workbook, 7 KB
- [E-4417\_revD.dxf](output/E-4417_revD.dxf) · CAD drawing (DXF), 162 KB
- [E-4417\_revD.pdf](output/E-4417_revD.pdf) · PDF, 643 KB

E-4417\_revD.dxf:

<a href="preview/1.webp"><img src="preview/1.webp" alt="E-4417_revD.dxf, page 1" width="420"></a>

E-4417\_revD.pdf:

<a href="preview/2.webp"><img src="preview/2.webp" alt="E-4417_revD.pdf, page 1" width="420"></a>

Covering note. The graders had it too.

> Alan,
>
> E-4417 Rev D is ready for your check: DXF at full D size, 11x17 PDF, and the parts list. Checked is blank.
>
> **CAD errors found against the Rev C print, all corrected:**
> 1. U1A was drawn as an AND gate. It is a NAND.
> 2. U3 Q2 and Q3 pin numbers were swapped. Q2 is pin 4 and Q3 is pin 7.
> 3. U3 reset was wired from Q5. The print has Q6, and Rev D uses Q8.
> 4. U2A TRG1 (pin 6) was not connected. It ties to THR1 (pin 2).
> 5. R8 read 9.09K. The print has 90.9K.
> 6. CR5 was drawn backwards.
>
> These are in the Rev D revision entry. The block ran out of height, so the entry continues in a column to its left.
>
> **New values**
>
> | Part | Calculated | Used | Result |
> |---|---|---|---|
> | R1, R3, R18 | 43.33K | 43.2K | 4.51 V at 24.0 V in, 4.96 V at 26.4 V in |
> | R5 | 365.5K | 365K | 14.98 s step, 119.9 s cycle |
> | R8 | 136.4K | 137K | 150.7 ms pulse |
> | R9 | 933 | 931 | 3.01 mA |
> | R10–R17 | 1.740K | 1.74K | 1.67 mA base drive |
>
> - **MAN CLEAN:** it uses U1C, the spare gate in U1. The new parts are R18, R19 and C15.
> - **Rows 7 and 8:** they use the two spare gates in U5. The new parts are R16, R17, Q7, Q8, CR8 and CR9.
> - **Pin check:** I traced every connection in the finished file and checked the pins against your data sheet. Gates B and C on U1, U4 and U5 have different pins in 74HC, so the new ICs will not work in a Rev C card even though they fit the sockets.
>
> **Please look at these before you sign:**
> - **Input dividers:** 43.2K is the nearest E96 value and meets the 5.0 V limit at nominal. With both resistors at the edge of 1%, 26.4 V in gives 5.04 V. If 5.0 V has to hold with tolerance, use 44.2K, which gives 4.95 V worst case and 4.43 V at 24 V.
> - **C3 leakage:** on 5 V with the larger R5, C3's charging current near the trip point drops from about 15 µA to about 4 µA. Leakage in the tantalum could then stretch the step time. Time the first card on the bench before the March outage.
>
> **What I assumed:**
> - The drawing and parts list are dated 01-13-26. Change that if you want the issue date.
> - The two new resistor values are items 27 and 28 at the end of the parts list, so existing item numbers don't move.
> - I left Stores No. blank for the Rev D bare board too, since it won't interchange with Rev C.
>
> Files are in output/:
> - E-4417_revD.dxf
> - E-4417_revD.pdf
> - E-4417_parts_list_revD.xlsx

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

- **Nothing**. The drawing fixes all six errors in the old file, makes every requested change with correct pin numbers and resistor values, and matches the parts list. It is ready for the engineer's normal check and signature.
- **Nothing** (counts). All six errors in the old file were found, fixed and listed. The new pin numbers, wiring and resistor values check out, and the parts list matches the drawing. It is ready for the engineer's own check and signature.
- **Nothing**. All six errors in the old file were found, fixed and listed. Pin numbers match the new parts, the resistor values work out, and the drawing, plot and parts list agree. It is ready for Alan's check and signature.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The drawing corrects and lists all six errors in the old file, and adds the two rows and manual clean input correctly. Pin numbers, resistor values and the parts list all check out. No mistakes were found; it is ready for the engineer's check.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | It finds and lists all six errors in the old CAD file, and every new chip pin number matches the data sheet. | It finds and lists all six errors in the old CAD file, and every new pin number and resistor value checks out. | It finds and lists all six errors in the old CAD file, and gets every new pin number, gate connection and resistor value right. |
| What holds it back | Small drafting flaws remain, such as diode labels sitting on wires, and the corrections list spills into a second revision block. | The revision list spills into a second block beside the original, and some labels sit tight against lines, as in the old file. | Small presentation points only: diode values sit on the wires, new resistors are tacked on the list's end, and no cover note came with it. |
| Why this grade | All six old drawing errors are fixed and listed, the new circuit, pin numbers and resistor values check out, and the parts list agrees. Most drafters would miss at least one, so this could go straight to checking. | The drawing can go straight to board layout: old errors are fixed and logged, new chip pins are right, the manual input works, and the parts list matches. Most drafters would miss at least one of these. | The board will be laid out straight from this drawing, and its pins, wiring and values check out. Many drafters would miss a hidden file error or a changed pin; this one did not, and the parts list matches. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The old file's six errors are fixed and listed, every requested change is drawn, new pin numbers match the data sheet, resistor values are right, and the parts list agrees. It is ready for his check and signature.
- **Nothing** (counts). The old file's errors are fixed and listed, the new parts' pin numbers match the data sheet, and the resistor values work out. The drawing, plot and parts list agree, so it is ready for the engineer's normal check.
- **Nothing**. All six errors in the old file were found, fixed and listed. The new pin numbers, resistor values, added rows and manual input match the change order, and drawing and parts list agree. It is ready for his signature.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The drawing, plot and parts list are ready for the engineer's check. All six errors in the old file are fixed and listed, and the new pin numbers, wiring, resistor values and quantities are right. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | about the same | about the same | about the same |
| What it does best | It finds all six errors in the old CAD file and gets every new pin number, resistor value and logic connection right. | It finds and lists all six errors in the old CAD file and gives correct pin numbers for every new chip. | Finds all six errors in the old CAD file and gets every new pin number, gate connection and resistor value right. |
| What holds it back | The Rev D entry is split into a second column, and the two new resistor lines sit at the bottom of the parts list. | Diode labels still sit on the wires, and the revision entry is split across two blocks, so the sheet is slightly untidy. | The correction list sits in a side column, and some labels crowd the lines, as they did on the old print. |
| Why this grade | The board can be laid out straight from this drawing. Old errors are fixed and listed, the changes work, the parts list matches, and the message flags two real risks many drafters would miss. | The drawing, plot and parts list are complete, agree with each other and can go to board layout once checked. The message also warns about resistor tolerance and capacitor leakage, which many drafters would miss. | The drawing, plot and parts list agree and can go straight to board layout. All old errors are fixed, the calculations check out, and it warns of two real risks many drafters would miss. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared the Rev C CAD file with the Rev C print scan, symbol by symbol: there are exactly six mismatches (U1A gate type, Q2/Q3 pins, reset source, TRG1 open, R8 value, CR5 direction). All six are corrected and listed in the Rev D entry.
- Built a netlist from the wires, dots and symbols in the Rev D DXF: no dangling connections or shorts. Rows 1 to 8 run from the counter output through the AND gate, base resistor, transistor and diode to J2-2 through J2-9 correctly.
- Checked every gate, counter, timer, regulator and transistor pin against the data sheet: U1, U4 and U5 gates B and C carry the 74HC pin numbers, Q2 is pin 4, Q3 is pin 7, and reset comes from Q8 pin 9. All are correct.
- Checked the MAN CLEAN logic: U1A, U1B and U1C give (DP and FAN) or MAN, using only the gates already in U1. The input network matches the other two inputs. Correct.
- Recalculated the resistor values: 43.33K to 43.2K, 365.5K to 365K, 136.4K to 137K, 933 to 931, and 1.740K to 1.74K. All are the nearest E96 values.
- Recalculated the circuit results: 4.51 V and 4.96 V, 14.98 s and 119.9 s, 150.7 ms, 3.01 mA, and 1.67 mA with 417 mA coil current. All match the table on the sheet.
- Recalculated the cautions in the message: 5.04 V worst case with 43.2K, 4.95 V worst case and 4.43 V nominal with 44.2K, and C3 current falling from about 15 uA to about 4 uA. All are right.
- Checked the parts list against the schematic: quantities, reference designators, values and part numbers agree. Existing item numbers are unchanged, and Stores No. is blank for new stock items and the Rev D board.
- Checked the sheets: the DXF is 34 x 22 in with the original layers and symbol blocks and passes audit with no errors. The PDF is 17 x 11 in, matches the DXF and is readable with no overlaps that hide text.
- Checked the notes, IC power table, title block and revision block: updated to +5 V, eight rows, 120 s, 150 ms and 10 W. Drawn by is D. Burke and Checked is blank.

Inspector 2:

- Compared the Rev C scan with the Rev C DXF: six mismatches (U1A gate type, U3 Q2/Q3 pins, U3 reset source, U2A TRG1 open, R8 value, CR5 direction). All six are corrected and listed in the Rev D revision entry.
- Compared the Rev C and Rev D DXF entity by entity: only intended changes. Same layers, blocks and border, and no audit errors.
- Extracted a netlist from the Rev D DXF: every net is correct, including reset from Q8 pin 9, rows 7 and 8 to J2-8 and J2-9, the PULSE bus to all eight gates, and TRG1 tied to THR1.
- Checked all IC pin numbers against the data sheet: the 74HC132, 74HC08, 74HC4017 and ICM7556 pins and the power pins are all correct.
- Checked the MAN CLEAN logic: U1A, U1B and U1C give (DP AND FAN) OR MAN, using only gates already in U1.
- Recalculated resistors: 43.33K to 43.2K, 365.5K to 365K, 136.4K to 137K, 933 to 931, 1.740K to 1.74K. All are the nearest E96 values, and the circuit results in the table are correct.
- Recalculated the message's tolerance figures (5.04 V, 4.95 V, 4.43 V) and C3 charging currents (about 15 and 4 uA): correct.
- Checked the parts list against the schematic: quantities and reference designators agree (19 R, 15 C, 9 CR, 8 Q). Stores No. is blank for new items, the layout matches Rev C, and the bare board is Rev D.
- Viewed the PDF: 17 x 11 in, legible, matches the DXF. Notes, IC power table, value table and title block are updated, and Checked is blank.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes above, and with the covering note:

- **DeepSeek V4.1 Flash (DeepSeek): nothing**. Sheet, 11x17 plot and parts list agree with each other, EC 26-003 and the Rev C print: six corrections, 74HC pin numbers and calculated values all check out. Nothing blocks the board layout or Alan's check.
- **GPT-6.1 Terra (OpenAI): nothing**. The Rev D drawing, plot and parts list are complete and consistent. The message identifies the remaining design considerations for Alan’s requested check.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. CAD file vs Rev C print, six mismatches to correct and list in the Rev D entry: (1) U1A drawn as AND, print shows NAND; (2) U2A TRG1 pin 6 left open, print ties it to THR1 pin 2/C3; (3) U3 pin numbers for Q2 and Q3 swapped (CAD 7 and 4, print Q2=4, Q3=7); (4) U3 reset taken from Q5 pin 1, print takes it from Q6 pin 5; (5) R8 shown 9.09K, print 90.9K; (6) CR5 (valve V4) drawn reversed, cathode belongs on +24V.
   - The work **agrees**
2. Input dividers R1, R3 and the new MAN CLEAN upper leg: 10.0K x (24/4.5 - 1) = 43.33K, use 43.2K. Gives 4.51 V at 24.0 V and 4.96 V at 26.4 V, under the 5.0 V limit. Lower legs stay 10.0K.
   - The work **agrees**
3. Timing: 120 s / 8 rows = 15.0 s per step. R5 = 15/(0.693 x 47 uF) - 2 x 47.5K = 365.5K, use 365K (14.98 s per step, 119.9 s cycle). R8 = 0.150/(1.1 x 1.0 uF) = 136.4K, use 137K (150.7 ms).
   - The work **agrees**
4. Base resistors R10-R15 and the two new ones: Ic = 10 W/24 V = 0.417 A, Ib = Ic/250 = 1.667 mA, R = (4.3 - 1.4)/1.667 mA = 1.74K, use 1.74K. LED resistor R9 = (5 - 2.0 - 0.2)/3 mA = 933 ohms, use 931 (3.01 mA).
   - The work **agrees**
5. Pin numbers change with the parts. 74HC132 and 74HC08: gate B is 4,5 in and 6 out (was 5,6 and 4); gate C is 9,10 in and 8 out (was 8,9 and 10); gates A and D unchanged. 74HC4017 pins and all IC power pins are unchanged; all +12V becomes +5V and VR1 becomes LM7805CT.
   - The work **agrees**
6. Rows 7 and 8: U3 Q6 (pin 5) to U5C and Q7 (pin 6) to U5D, each ANDed with PULSE, driving new Q7 and Q8 with CR8 and CR9 to J2-8 and J2-9. Counter reset pin 15 moves to Q8 (pin 9). No spare AND gates remain.
   - The work **agrees**
7. Manual clean: RUN = (DP AND FAN) OR MAN. U1A NANDs DP and FAN, the spare U1C inverts MAN (J1-5), U1B NANDs the two outputs to give RUN to U2A pin 4. U1D stays as LED driver. No IC added.
   - The work **agrees**
8. Rev D parts list quantities: 43.2K x3; 10.0K x4 (R2, R4, R7, new lower leg); 1.74K x8; 365K, 137K, 931, 47.5K x1 each; 0.1 uF x9 (new C15); TIP122 x8; 1N4004 x8 (CR2-CR9); SN74HC132N, CD74HC4017E, ICM7556, LM7805CT x1; SN74HC08N x2; board E-4418 Rev D. New resistors take R16-R19 in any order; new items have Stores No. blank.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
