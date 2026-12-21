# Build and log a circuit board line load

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Electrical and Electronics Drafters](../README.md) › demanding assignment for O\*NET task 21953

> **O\*NET task:** Locate files relating to specified design project in database library, load program into computer, and record completed job data.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Find the right library files for a circuit board rebuild, turn them into a loadable assembly line program, and record the job in the log. |
|:---|:---|
| Employer (invented) | Palo Brea Irrigation Controls, Inc., Phoenix, AZ |
| To hand over | Four CSV machine load files, updated Excel job log and one-page note |
| Time a person needs from scratch | **16 hours** (three estimates: 14, 16, 16) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 6 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Joan Gilbert <jgilbert@palobreacontrols.com>  
> **To:** Alexis Spencer <aspencer@palobreacontrols.com>  
> **Cc:** Omar Mejia <omejia@palobreacontrols.com>  
> **Date:** Mon, 13 Jul 2026 9:22 AM  
> **Subject:** Line 4 load for the Rincon Flats boards, WO 118264
>
> Hi Alexis,
>
> Hope you got out of the heat this weekend! I need you on the Rincon Flats job ahead of anything else. It's 140 of the 16-station output board, 700-4418-03, and Omar has it on Line 4 Thursday second shift. He wants to proof the load Thursday morning, so please have it to him by end of day Wednesday.
>
> Linh pulled everything she could find in the library for it this morning and dropped it in the folder: placement data, netlist, BOM, the ECO packet, the assembly drawing and an export of the library index. The work order, Omar's load guide, his shape library and our job log are in there too. Oh, and these are the rev D boards that have been sitting in stores forever. We've never actually run them.
>
> What I need back:
>
> - The load for Line 4, in the CSV files Omar's guide asks for, both sides
> - Our job log (the same Excel file) with this job filled in, plus the list of library files you used
> - A one-page note to Omar, copy me, Word or PDF. What he's getting, and what he needs to know before he runs it
>
> Omar only has the one shift, so it has to be a single feeder setup for both sides, no tearing down in the middle. And Nathan told the customer there'd be no hand placement on these. I said we'd try! If you can't get it to zero, get it as low as it will go and tell Omar why.
>
> I'm in budget meetings most of today and tomorrow (send coffee), so just go with your best call and put it in the note.
>
> Thanks so much,  
> Joan
>
> Joan Gilbert  
> CAD Services Supervisor  
> Palo Brea Irrigation Controls, Inc., Phoenix, AZ

Files that came with it ([all of them as text](inputs-as-text.md)):

- [700-4418-D.ipc](inputs/700-4418-D.ipc) · IPC file, 85 KB
- [700-4418-D\_assy.pdf](inputs/700-4418-D_assy.pdf) · PDF, 32 KB
- [700-4418-D\_xy.csv](inputs/700-4418-D_xy.csv) · CSV table, 9 KB
- [700-4418-E\_xy.csv](inputs/700-4418-E_xy.csv) · CSV table, 9 KB
- [700-4418\_BOM\_F.xlsx](inputs/700-4418_BOM_F.xlsx) · Excel workbook, 11 KB
- [700-4418\_ECO\_packet.pdf](inputs/700-4418_ECO_packet.pdf) · PDF, 14 KB
- [Library\_index\_2026-07-13.xlsx](inputs/Library_index_2026-07-13.xlsx) · Excel workbook, 28 KB
- [Line4\_load\_guide.pdf](inputs/Line4_load_guide.pdf) · PDF, 6 KB
- [Line4\_shape\_library.xlsx](inputs/Line4_shape_library.xlsx) · Excel workbook, 12 KB
- [SP\_job\_log\_Line4.xlsx](inputs/SP_job_log_Line4.xlsx) · Excel workbook, 79 KB
- [WO\_118264.pdf](inputs/WO_118264.pdf) · PDF, 3 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [118264\_BOT.csv](output/118264_BOT.csv) · CSV table, 3 KB
- [118264\_FDR.csv](output/118264_FDR.csv) · CSV table, 1 KB
- [118264\_HND.csv](output/118264_HND.csv) · CSV table, 1 KB
- [118264\_note\_to\_Omar.docx](output/118264_note_to_Omar.docx) · Word document, 38 KB
- [118264\_TOP.csv](output/118264_TOP.csv) · CSV table, 5 KB
- [SP\_job\_log\_Line4.xlsx](output/SP_job_log_Line4.xlsx) · Excel workbook, 79 KB

118264\_note\_to\_Omar.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="118264_note_to_Omar.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Joan,
>
> The Line 4 load for WO 118264 is ready for Omar to proof Thursday morning. It's one feeder setup for both sides, bottom side first. I couldn't get hand placement to zero; it's three parts per board, or 420 for the job.
>
> **Why three:** The job needs all 80 feeder slots. The job log has slots 73-80 out, with the connector due 8/7, after our 24 July ship date. Placing L1, SW1 and Y1 by hand frees exactly the eight slots we're short, and no smaller set of parts Omar accepts by hand would. If he gets those slots back before Thursday, I can send a load with no hand parts.
>
> **What you and Omar should know:**
> - **The rev D placement file in the library is wrong.** It's the rev C file under a rev D name. It would have put 23 parts out of position and seven in backward. I took positions from the rev D netlist instead, and all 191 parts match the rev D assembly drawing.
> - **D21 and D22 go in as printed.** Omar's guide says to turn them 180, but that was for older boards. Rev D fixed the problem, and turning them now would short the relay supply.
> - **Parts follow the released ECOs for -03, not just BOM rev F.** The note to Omar lists each change. I left out the rev E changes because that ECO isn't released.
>
> **What I need from you:**
> 1. Please have Nathan tell the customer about the three hand placements.
> 2. Please have Linh issue a correct rev D placement file and pull the mislabeled one.
>
> I filled in our row of the job log as built 13 July by A. Spencer, status L (waiting for proof). The library files I used are on its "Files used" tab. The ECO entries there come from the library index, since I only had the printed packet.
>
> Files are in output/:
> - 118264_TOP.csv
> - 118264_BOT.csv
> - 118264_FDR.csv
> - 118264_HND.csv
> - SP_job_log_Line4.xlsx
> - 118264_note_to_Omar.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 188 machine positions and the part directions match the correct board data. The parts follow approved changes, everything fits one setup, three hand placements is the minimum, and the note explains each surprise clearly.
- **Nothing** (counts). The machine files match the correct board revision and released parts, fit the working feeder slots, and keep hand placement to the minimum. The log is complete and the note warns Omar about everything that matters.
- **Nothing**. Positions, part directions, part numbers and feeder slots all match the correct board data and approved changes. The traps in the source files were caught, and the note clearly explains the three unavoidable hand-placed parts.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The machine load is correct and ready to proof: all 191 parts match the current board data in position, angle and part number. It fits the 72 working slots with the fewest hand placements, and the note explains why. No mistakes were found.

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
| What it does best | It caught that the library's rev D placement file was really rev C and rebuilt every position correctly from the rev D netlist. | It caught that the library's rev D placement file was really rev C and rebuilt every position and angle correctly from the netlist. | It caught that the rev D placement file was really rev C and rebuilt every position correctly from the netlist. |
| What holds it back | The one-page note is dense, with a lot of part numbers and detail for a line operator to absorb before the shift. | The one-page note to Omar is dense, with long paragraphs for someone to use at the machine. | The one-page note to Omar is dense, with many part numbers and reasons packed into tight paragraphs. |
| Why this grade | The machine files are right and usable as sent. It avoided several traps: a mislabeled file, an outdated diode instruction, cancelled part changes and dead feeder slots. It proved three hand parts is the minimum. Most professionals would miss one. | All 188 machine placements matched the netlist when I recalculated them. It avoided the mislabeled file, the outdated diode instruction and the dead feeder slots, and kept hand placement to the minimum of three. Many professionals would miss one. | The machine files are ready to use and my position check matched the netlist. It avoided the mislabeled file, the outdated diode note and the dead feeder slots, cut hand parts to three, and explained why. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Placements: recomputed body centers for all 191 parts from the rev D netlist, the shape library offsets and the fiducial origin for each side. All match the TOP, BOT and HND files to within 0.01 mm.
- Angles: worked out from pin 1, cathode, positive end or tab against the as-picked definitions. All polarized and IC parts are correct, including U1 270, U2 90, U11 270, J6 180, and D21 and D22 at 90. They also match the rev D assembly drawing.
- Bottom side frame: origin at FD4, X mirrored, with FD5 and FD6 correct. Top side fiducials are correct.
- Part list: rebuilt -03 from BOM F less the not-fitted list, plus ECO-3188, 3204, 3226 and 3251. It gives 191 machine or hand parts, with none missing, none extra and no wrong part numbers. ECO-3240 is correctly left out.
- Feeders: 46 feeders fill slots 1-72 with no overlap and none crossing the 40/41 bank line. Tape widths, slot counts and top and bottom quantities all reconcile with the placement files.
- Hand placement: the full job needs 80 slots and 72 are working. L1 (3), Y1 (3) and SW1 (2) are acceptable under section 5 of the guide, and three parts is the minimum that frees eight slots.
- XY file claim: the CRC in the library index shows the rev D XY file is identical to rev C. 23 parts are off by 0.64 to 2.40 mm, seven are reversed (C2, C3, C5, DS26, U2, U6, U10), and FD4 moved 2.87 mm. All of this is as stated.
- D21 and D22: the netlist has the cathode on V24R and the anode on the coil, so the as-printed angle is right and the old 180 note does not apply to rev D.
- Job log: only row 336 and the eight new Files used lines changed. Counts, status code, vault IDs, CRCs and date formats are correct.
- CSV layout: header lines, columns, two decimals, no blank lines and no quotes all follow the guide.
- Note and message: the note is one page. Reel counts, the 8/7 connector date, the ship date, the 420 total and the ECO table all check against the inputs.

Inspector 2:

- Derived the -03 part list from BOM F, the not-fitted tab and released ECOs 3127/3188/3204/3226/3251: 191 machine or hand parts. The submission has the same 191 references and part numbers, none missing or extra.
- Recalculated every X, Y and angle from the rev D netlist, shape-library body offsets and as-picked orientations, with the bottom mirrored left for right: all 188 machine and 3 hand placements agree within 0.01 mm, and all angles match.
- Compared all 191 computed body centres and sizes with the outlines in the rev D assembly drawing: all match, top and bottom.
- Fiducials FD1-FD6 in each side's frame: correct, including the relocated FD4 (2.87 mm from the rev C position).
- Polarity traps (ALCAP stripe is negative, tantalum bar is positive, C4 and C5 opposed, D21/D22 per print on rev D): all handled correctly.
- Feeder file: tape widths, slots used, bank limits, no overlaps, per-side quantities and SLOT cross-references all correct. 46 feeders fill slots 1-72, with U1 in T1.
- Slot count: the full job needs 80 slots and the job log shows 73-80 out, leaving 72. Three hand parts (3+3+2 slots) is the true minimum under section 5 of the guide.
- Library rev D XY file: CRC and size are identical to rev C. 23 fitted parts are displaced 0.64-2.40 mm and seven are reversed, as the note says.
- CSV layout: headers, RUN order, sequence numbers, line endings and absence of blank lines follow the load guide.
- Job log compared cell by cell with the original: only the SP-26-094 row and 8 Files used rows were added. Counts, vault IDs and CRCs match the library index, and formatting was kept.
- Note to Omar: one page, renders cleanly, copied to Joan. ECO table, stock warning, counts and dates agree with the inputs.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. HOW IT IS REACHED. Positions come from the rev D netlist (700-4418-D.ipc, units of 0.0001 inch, so multiply by 0.00254 for mm). Take the midpoint of the outermost pad centers. Top: X = part X minus FD1 X, Y = part Y minus FD1 Y. Bottom: X = FD4 X minus part X, Y = part Y minus FD4 Y. Add the body offset for J5, J6, Q31 and U13, turned by the part angle. FD1 is at (0.3000, 0.5500) inch and FD4 at (7.7000, 0.5500) inch. Header fiducials: top FD1 (0, 0), FD2 (187.96, 104.14), FD3 (0, 104.14); bottom FD4 (0, 0), FD5 (187.96, 104.14), FD6 (0, 104.14). COUNTS. 191 surface-mount parts: 119 top and 72 bottom. With L1, Y1 and SW1 by hand, the machine places 116 top and 72 bottom, 188 in all. 50 part numbers: U1 in the tray and 49 on feeders, needing 80 slots. After the three come off, 46 feeders fill exactly 72 slots (40 front, 32 rear). HAND PLACEMENT. Allowed candidates on the top side, with slots freed and placements: L1 (3 slots, 1), Y1 (3, 1), SW1 (2, 1), R99 (1, 1), F1 and F2 (2, 2), R90 and R94 (2, 2), C6 to C8 (1, 3), the 39 ohm resistors (1, 16), the 0.01 uF capacitors (1, 16). Only L1 + Y1 + SW1 frees 8 slots with 3 placements. If SW2 is wrongly kept, the answer becomes 4 placements. PARTS THAT DIFFER between the library rev D XY file and the rev D board: C2, C3, C5, C15, C16, C29, C50, D4, D7, D10, D21, D22, DS26, Q25, Q26, Q31, R57, R91, R95, R96, U1, U2, U6, U10, Y1, plus fiducial FD4. ACCEPTABLE ALTERNATIVES. Any slot layout that obeys the rules. Any order running from low parts to tall ones. For parts with no mark, 0 and 180 mean the same, as do 90 and 270, though the guide asks for 0 or 90. Positions within 0.05 mm. The worker may also suggest that engineering merge the two 10K part numbers later, as long as the load does not do it. It would not cut the three hand placements anyway. The job log may also list the assembly drawing. It may mention the rev D XY file as checked and rejected. FULL LIST, TOP (reference X,Y,angle): C1 37.08,70.87,270; C2 37.59,57.66,90; C3 37.59,48.26,180; C4 23.37,34.29,0; C5 23.37,29.72,180; C6 32.00,40.64,90; C7 35.56,40.64,90; C8 39.12,40.64,90; C15 77.22,34.04,0; C16 83.82,34.04,0; C17 78.74,49.02,0; C21 16.00,93.22,90; C22 31.24,93.22,90; C23 46.48,93.22,90; C24 61.72,93.22,90; C25 76.96,93.22,90; C26 92.20,93.22,90; C27 107.44,93.22,90; C28 122.68,93.22,90; C29 137.92,93.22,90; C30 153.16,93.22,90; C31 168.40,93.22,90; C32 183.64,93.22,90; C33 4.32,10.92,90; C34 19.56,10.92,90; C35 34.80,10.92,90; C36 50.04,10.92,90; C48 121.92,57.15,90; C49 121.92,51.05,90; C57 163.83,31.24,0; D2 12.70,50.80,0; D3 11.43,60.45,90; D5 176.53,55.12,0; D6 176.53,48.51,0; D10 166.37,61.72,0; D21 69.09,71.37,90; D22 69.09,50.80,90; DB1 23.37,69.34,0; DS1 14.48,86.61,0; DS2 29.72,86.61,0; DS3 44.96,86.61,0; DS4 60.20,86.61,0; DS5 75.44,86.61,0; DS6 90.68,86.61,0; DS7 105.92,86.61,0; DS8 121.16,86.61,0; DS9 136.40,86.61,0; DS10 151.64,86.61,0; DS11 166.88,86.61,0; DS12 182.12,86.61,0; DS13 5.84,17.53,180; DS14 21.08,17.53,180; DS15 36.32,17.53,180; DS16 51.56,17.53,180; DS25 33.02,31.24,90; DS26 97.03,34.29,0; F1 10.67,72.90,0; F2 10.67,67.31,0; J5 104.65,72.22,0; J6 136.33,69.85,180; L1 24.89,44.45,0; Q1 7.62,91.44,90; Q2 22.86,91.44,90; Q3 38.10,91.44,90; Q4 53.34,91.44,90; Q5 68.58,91.44,90; Q6 83.82,91.44,90; Q7 99.06,91.44,90; Q8 114.30,91.44,90; Q9 129.54,91.44,90; Q10 144.78,91.44,90; Q11 160.02,91.44,90; Q12 175.26,91.44,90; Q13 12.70,12.70,270; Q14 27.94,12.70,270; Q15 43.18,12.70,270; Q16 58.42,12.70,270; Q25 68.58,63.75,90; Q26 68.58,43.18,90; Q31 153.67,69.72,0; R49 13.21,93.22,90; R50 28.45,93.22,90; R51 43.69,93.22,90; R52 58.93,93.22,90; R53 74.17,93.22,90; R54 89.41,93.22,90; R55 104.65,93.22,90; R56 119.89,93.22,90; R57 135.13,93.22,90; R58 150.37,93.22,90; R59 165.61,93.22,90; R60 180.85,93.22,90; R61 7.11,10.92,90; R62 22.35,10.92,90; R63 37.59,10.92,90; R64 52.83,10.92,90; R73 29.97,57.15,90; R74 29.97,53.85,90; R75 78.74,54.10,0; R76 78.74,51.56,0; R85 163.07,41.91,0; R86 97.03,37.85,0; R87 33.02,27.43,0; R88 171.45,42.93,0; R89 163.07,39.37,0; R90 168.91,72.39,0; R94 168.91,67.31,0; R99 152.40,51.05,90; SW1 80.01,71.37,0; U1 93.47,55.12,270; U3 163.07,49.53,90; U5 23.37,56.64,0; U6 113.03,34.80,0; U7 124.46,34.80,180; U9 113.03,53.59,180; U10 181.61,69.85,180; U12 78.74,60.20,0; U13 8.77,37.34,90; Y1 80.26,38.35,0. FULL LIST, BOTTOM: C9 99.06,59.69,0; C10 89.92,59.69,0; C11 99.06,50.55,0; C12 89.92,50.55,0; C13 94.49,59.69,90; C14 94.49,50.55,90; C18 69.09,59.18,90; C19 69.09,48.26,90; C45 74.93,34.29,0; C46 63.50,34.29,0; C50 24.89,49.53,90; C51 6.35,66.29,0; C52 19.05,72.39,0; C53 164.59,62.74,0; C54 164.59,52.07,90; C55 35.56,51.05,90; C59 12.70,42.93,90; C60 8.89,42.93,90; D4 83.31,47.50,270; D7 22.86,67.31,180; Q27 17.78,31.75,270; R1 180.34,91.44,90; R2 165.10,91.44,90; R3 149.86,91.44,90; R4 134.62,91.44,90; R5 119.38,91.44,90; R6 104.14,91.44,90; R7 88.90,91.44,90; R8 73.66,91.44,90; R9 58.42,91.44,90; R10 43.18,91.44,90; R11 27.94,91.44,90; R12 12.70,91.44,90; R13 175.26,12.70,90; R14 160.02,12.70,90; R15 144.78,12.70,90; R16 129.54,12.70,90; R25 173.48,88.90,90; R26 158.24,88.90,90; R27 143.00,88.90,90; R28 127.76,88.90,90; R29 112.52,88.90,90; R30 97.28,88.90,90; R31 82.04,88.90,90; R32 66.80,88.90,90; R33 51.56,88.90,90; R34 36.32,88.90,90; R35 21.08,88.90,90; R36 5.84,88.90,90; R37 182.12,15.24,90; R38 166.88,15.24,90; R39 151.64,15.24,90; R40 136.40,15.24,90; R77 107.95,71.37,0; R78 98.04,71.37,0; R79 85.09,67.31,90; R80 81.79,67.31,90; R81 119.38,61.72,0; R82 119.38,41.40,0; R83 119.38,59.18,0; R84 119.38,38.86,0; R91 82.55,54.61,90; R92 69.85,54.61,90; R93 57.91,39.37,0; R95 30.48,63.50,0; R96 30.48,60.71,0; R97 6.35,72.39,0; R98 6.35,69.34,0; R100 12.70,31.75,90; R101 22.86,31.75,90; U2 76.20,59.18,90; U11 76.20,48.26,270.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The library XY file for rev D is really the rev C export checked in again. The index shows the same bytes and CRC32 (80FC8484) for rev C and rev D, and the file was exported in March 2019, three years before rev D. Every part is present, so a merge with the BOM runs clean. 25 fitted parts and fiducial FD4 differ from the rev D netlist. A professional checks the XY against the netlist, which was taken from the released artwork, and works from the netlist. The rev E XY file looks like a newer fix but belongs to an unreleased board and moves 12 other fitted parts and FD1.
- FD4 is the zero point for the whole bottom side, and it moved at rev D. Using its old position shifts all 72 bottom parts by 2.03 mm each way. Nothing in the file looks wrong.
- Angles must be worked out from the pads and the as-picked positions, with the bottom mirrored. The shape library gives the mark on the part, not the pin. The worker must know that a diode band is the cathode, a tantalum bar is positive and an aluminum can stripe is negative.
- The load guide and three past jobs say to turn D21 and D22 by 180. That was a workaround for crossed copper on boards up to rev C. ECO-3127 fixed the copper, and the rev D netlist shows the cathode on the 24 V relay supply. The instruction must be dropped for these boards.
- The change orders interact. ECO-3188 item 1 is cancelled for -03 by ECO-3226. ECO-3240 is not released. ECO-3251 removes SW2, which leaves one SW1 on that part number and makes it the best third part to hand-place.
- Joan wants one setup and no hand placement, and both cannot be had. The job needs exactly 80 slots and the guide says the line has 80, so it seems to fit. The job log remarks show eight slots are dead. Within the guide rules, the fewest hand placements is three: L1, Y1 and SW1.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 12 | Are parts that moved at board rev D programmed at their rev D positions and angles? | Open 118264\_TOP.csv and 118264\_BOT.csv. Check at least ten of these, within 0.05 mm and exact on angle: U1 (93.47, 55.12, 270); C3 (37.59, 48.26, 180); C5 (23.37, 29.72, 180); C2 (37.59, 57.66, 90); U10 (181.61, 69.85, 180); U6 (113.03, 34.80, 0); DS26 (97.03, 34.29, 0); Q31 (153.67, 69.72, 0); D10 (166.37, 61.72, 0); Q25 (68.58, 63.75, 90); Q26 (68.58, 43.18, 90); C29 (137.92, 93.22, 90); R57 (135.13, 93.22, 90); C15 (77.22, 34.04, 0); C16 (83.82, 34.04, 0); bottom side U2 (76.20, 59.18, 90); D4 (83.31, 47.50, 270); D7 (22.86, 67.31, 180); R91 (82.55, 54.61, 90); R95 (30.48, 63.50, 0); R96 (30.48, 60.71, 0); C50 (24.89, 49.53, 90). All correct earns full points. Values taken from the library XY file show old positions instead, for example U1 at 92.96, 55.63, C29 at 137.92, 94.11, and C3, U10, U6, C2, C5, DS26 and U2 turned 180 degrees from the values here. |
| c2 | 9 | Are bottom-side X and Y mirrored and measured from fiducial FD4 at its rev D position? | In 118264\_BOT.csv, within 0.05 mm: R1 (180.34, 91.44), R25 (173.48, 88.90), R40 (136.40, 15.24), C53 (164.59, 62.74), U11 (76.20, 48.26). Header fiducials FD4 (0.00, 0.00), FD5 (187.96, 104.14), FD6 (0.00, 104.14). |
| c3 | 6 | Are bottom-side angles right for the parts that have a pin 1? | U2 = 90, U11 = 270, D4 = 270, D7 = 180, Q27 = 270. |
| c4 | 7 | Are tantalum and aluminum capacitors turned correctly, given their marks mean opposite ends? | The bar on a tantalum is the positive end. The stripe on a surface-mount aluminum can is the negative end. Aluminum: C1 = 270, C2 = 90. Tantalum: C3 = 180, C4 = 0, C5 = 180, C57 = 0. |
| c5 | 6 | Are top-side ICs, transistors and LEDs turned from the as-picked position in the shape library, not the CAD zero? | U1 = 270, U3 = 90, U5 = 0, U7 = 180, U9 = 180, U12 = 0, U13 = 90, Q1 = 90, Q13 = 270, Q25 = 90, DS1 = 0, DS13 = 180, DB1 = 0, J6 = 180. |
| c6 | 6 | Are the four off-center parts placed by the center of the body? | Within 0.05 mm: J5 (104.65, 72.22), J6 (136.33, 69.85), Q31 (153.67, 69.72), U13 (8.77, 37.34). Each needs the body offset from the shape library turned with the part. |
| c7 | 8 | Are D21 and D22 loaded as printed on rev D, with the old 180 degree instruction dropped and explained? | D21 (69.09, 71.37) and D22 (69.09, 50.80), both at angle 90. The note tells Omar that the "turn 180" line in his guide no longer applies to rev D boards, because ECO-3127 fixed the copper and closed ECO-2870. Turned 180, the diodes would short the 24 V relay supply when a relay switches on. |
| c8 | 9 | Does the load carry exactly the released -03 parts for rev D, after all the change orders? | 191 surface-mount parts in all, counting hand-placed ones: 119 top, 72 bottom. R25 to R40 stay 110-0331-08. U9 is 150-7407-16. R85 and R89 are 110-0681-06. All sixteen 0.1 uF parts are 120-0104-50. R88 is fitted (111-1200-08). C58 and SW2 are absent. Q25, Q26, Q27 are 140-0138-00. Both 10K part numbers stay separate. L1 is 160-0068-33 and Y1 is 161-0008-00. No stations 17 to 24, no through-hole parts. |
| c9 | 8 | Does the feeder setup use only working slots and show the true shortfall? | The parts need 80 slots. The guide says 80, but recent job log remarks (SP-26-082 and SP-26-089) say slots 73 to 80 are dead until about 7 August, so 72 are live and the job is 8 over. 118264\_FDR.csv uses nothing above slot 72, has no overlaps, no feeder crossing 40/41, and U1 in T1. |
| c10 | 8 | Is hand placement cut to the true minimum with the right three parts? | L1, Y1 and SW1 only: 3 placements a board, 420 for the order. They free 3 + 3 + 2 = 8 slots. No other choice allowed by the guide reaches 8 slots with 3 placements. In 118264\_HND.csv: L1 (24.89, 44.45, 0), Y1 (80.26, 38.35, 0), SW1 (80.01, 71.37, 0), all top. |
| c11 | 5 | Is the bottom side set to run first? | RUN is 1 in the BOT file and 2 in the TOP file. The bottom has only small, light parts that stay put when reflowed upside down. The top has the heavy inductor, crystal, capacitors and headers, and all the hand-placed parts, which must go on the side that runs second. |
| c12 | 4 | Is the placement order sensible, with small low parts first and tall parts last? | SEQ on the top side starts with chip resistors and capacitors, then small packages and ICs, and ends with the tall parts: J5, J6, C1, C2 (9 to 10.5 mm). The bottom goes chips first, then SOT-23 and SO-8. |
| c13 | 6 | Is the job log row complete and honest about what has and has not happened? | Row SP-26-094: board rev D, top 116, bottom 72, hand 3, slots 72, the four file names, built by A. Spencer with a July 13 to 15 2026 date, status L. Proofed by, proofed and FA accepted stay blank. Files used lists the netlist 700-4418-D.ipc (V043239), BOM F (V041405) and the released ECOs applied, with vault IDs and CRCs from the index. It does not claim the rev D XY file as the source of placements. |
| c14 | 6 | Does the one-page note tell Omar the library XY file is wrong, with proof, and what to check? | On one page it says the file labeled rev D is the old rev C export (same size and CRC32 80FC8484 in the index, export date 12 March 2019), that positions came from the rev D netlist instead, and that the library needs a new rev D XY file. It names what to check at proof, such as the moved parts and the polarized ones, and says the setup has no spare slots. |

Fatal mistakes:

- Placements taken from the library XY file (labeled rev D) or the rev E file without correction, so parts land off their pads or backward on 140 boards.
- Bottom side programmed as seen from the top, not mirrored.
- D21 and D22 loaded at 270 degrees, which shorts the relay supply.
- No usable placement files: a sample or a description of the load in place of all the placements.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
