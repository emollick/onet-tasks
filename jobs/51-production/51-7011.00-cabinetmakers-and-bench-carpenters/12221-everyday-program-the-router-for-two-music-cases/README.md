# Program the router for two music cases

[All jobs](../../../README.md) › [Production](../../README.md) › [Cabinetmakers and Bench Carpenters](../README.md) › everyday assignment for O\*NET task 12221

> **O\*NET task:** Program computers to operate machinery.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write ready-to-run CNC router programs and operator setup sheets that cut every plywood part for two church music cases from four sheets. |
|:---|:---|
| Employer (invented) | Congaree Chancel & Pew Co., Columbia, SC |
| To hand over | Four CNC router programs (.nc) and a PDF of setup sheets |
| Time a person needs from scratch | **7 hours** (three estimates: 7, 7, 8) |
| Left for a person after the AI | **3 minutes**, so 99.3% of a person's time is saved (three judges: 2 minutes, 3 minutes, 3 minutes) |
| Mistakes that matter | **0**, and 1 harmless slip |
| The AI worked for | 7 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Production meeting notes, Tuesday, November 17, 2026**
>
> Typed by Donna Hughes. Present: Duane Jimenez, Angela Porter, Marcus Sanchez, Kevin Hayes, and you.
>
> **Job 26-118, Arbor Hill Presbyterian, choir room. Two MC-36 music cases.**
>
> - Rev B drawings are released. The fixed shelf is at 30". Rev A is dead.
> - Marcus miked the 3/4 prefinished maple this morning: .728 on all five sheets, 48 x 96, edges square. Angela drew to .728, so nothing on the drawings changes.
> - This job gets four sheets. The fifth is held for recuts. Do not nest onto it.
> - The 1/4" backs go on the panel saw and the edge banding is done after cutting. Neither belongs in your programs.
> - Router 2 is open Thursday at 7:00. Kevin loads and runs. He does not edit at the machine.
>
> **Action item: CNC programs for 26-118. Yours. Due end of day Wednesday, November 18.**
>
> Hand over:
>
> 1. The Router 2 programs, one .nc file per sheet, covering every 3/4" part for both cases, ready to load and run.
> 2. One PDF of setup sheets, one page per program, for Kevin.
>
> Follow the Router 2 standard exactly, including file names, program numbers and headers. Use the tool table dated 11/16. T1 came back from sharpening and it is not the size it was.
>
> Left and right sides are separate parts. We are not gluing up two lefts again.
>
> Keep the last sheet packed toward the X0 end so the leftover goes back on the rack in one piece.
>
> Prove out every program on your screen before you send it. If a number is wrong we find out in prefinished maple.
>
> Attached: drawings, parts DXF, cut list, Router 2 standard, tool table, and Tuan's program from 26-097, which ran clean and shows the format.

Files that came with it ([all of them as text](inputs-as-text.md)):

- [26-118\_MC-36\_shop\_drawings\_RevB.pdf](inputs/26-118_MC-36_shop_drawings_RevB.pdf) · PDF, 28 KB
- [26-118\_cut\_list\_RevB.xlsx](inputs/26-118_cut_list_RevB.xlsx) · Excel workbook, 7 KB
- [26-118\_parts\_RevB.dxf](inputs/26-118_parts_RevB.dxf) · CAD drawing (DXF), 51 KB
- [26097-S1.nc](inputs/26097-S1.nc) · machine code (G-code), 3 KB
- [Router2\_programming\_standard\_Rev6.docx](inputs/Router2_programming_standard_Rev6.docx) · Word document, 39 KB
- [Router2\_tool\_table\_2026-11-16.xlsx](inputs/Router2_tool_table_2026-11-16.xlsx) · Excel workbook, 6 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [26-118\_Router2\_setup\_sheets.pdf](output/26-118_Router2_setup_sheets.pdf) · PDF, 36 KB
- [26118-S1.nc](output/26118-S1.nc) · machine code (G-code), 5 KB
- [26118-S2.nc](output/26118-S2.nc) · machine code (G-code), 5 KB
- [26118-S3.nc](output/26118-S3.nc) · machine code (G-code), 3 KB
- [26118-S4.nc](output/26118-S4.nc) · machine code (G-code), 3 KB

26-118\_Router2\_setup\_sheets.pdf (the first 2 of 4 pages):

<a href="preview/1.webp"><img src="preview/1.webp" alt="26-118_Router2_setup_sheets.pdf, page 1" width="420"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="26-118_Router2_setup_sheets.pdf, page 2" width="420"></a>

Covering note. The graders had it too.

> The four Router 2 programs for 26-118 and Kevin's setup sheets are done. They cover all 32 of the 3/4" parts on four sheets, and nothing is nested on the fifth.
>
> **One thing to fill in:** header line 6 reads `(PROGRAMMER TBD 11/18/26)` in all four files. The notes don't give a name for it, so put the initials in before the files go to Kevin. It is only a comment and doesn't affect the cut.
>
> | Program | File | Parts | Tools |
> |---|---|---|---|
> | O1181 | 26118-S1.nc | 01, 02, 03, 06, three 08 | T4 T5 T2 T1 |
> | O1182 | 26118-S2.nc | same nest, second case | T4 T5 T2 T1 |
> | O1183 | 26118-S3.nc | two 04, two 05, two 07, three 08 | T2 T1 |
> | O1184 | 26118-S4.nc | two 07, three 08, two 09, two 10 | T1 |
>
> - **Left and right sides:** S1 and S2 each cut one left and one right, two of each in all. Mark them before they come off the table.
> - **T1:** it is offset for the .370 measured diameter in the 11/16 table, not the old .374. If T1 gets changed or sharpened again before Thursday, these programs need to be reposted.
> - **Leftover on S4:** one piece, 43.3 x 48, with the grain along the 43.3. The thin waste frame stays attached to it, so trim it square on the panel saw before it goes back on the rack.
> - **S4 is tight in Y:** the parts fill the sheet to exactly .500 from the near and far edges. That meets the standard with nothing to spare, so the sheet has to sit hard on the pins.
>
> **How I proved them:** I read the finished .nc files back and simulated the cuts on screen. I checked them against dimensions typed from the Rev B drawings, separately from the DXF the programs were built on.
> - Every outline, hole, dado and rabbet matched, with the fixed shelf at 30".
> - Part spacing, depths, feeds, ramps, climb direction, machine travel and the program format all passed.
> - No loose scrap is left on the table on any sheet.
> - None of this has been run on the machine itself.
>
> The drawings, DXF and cut list agree with each other.
>
> Files are in output/:
> - 26118-S1.nc
> - 26118-S2.nc
> - 26118-S3.nc
> - 26118-S4.nc
> - 26-118_Router2_setup_sheets.pdf

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 3 minutes | 0 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 32 parts are there, with sizes, grooves, holes, left and right sides and cutter size matching the drawings and shop rules. The missing programmer name is only a comment and does not affect the cutting.
- **Nothing** (counts). All 32 parts are there at the right sizes, with true left and right sides and correct depths and tool sizes. The missing programmer's name is only a comment and changes nothing that gets cut.
- **Nothing**. All 32 parts are there, and sizes, holes, grooves, left and right sides and tool sizes match the drawings. The only gap is a missing programmer's name in a comment, which changes nothing that gets cut.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The header of all four programs says "PROGRAMMER TBD" where the shop standard requires the programmer's name or initials with the date. The setup sheets do not mention the gap. It is only a comment, so the cutting is unaffected. *(missing)*

The verdict: The four programs cut all 32 parts to the right sizes, depths and hole positions, with true left and right sides, clear setup sheets and a large one-piece leftover. The only fault is an unfilled programmer name in each file's header.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | All 32 parts are cut to the right size, depth and hand, using the sharpened cutter's true .370 diameter and the Rev B shelf height. | All four programs cut every part to the right size and place, using the resharpened cutter's true diameter and properly mirrored left and right sides. | All 32 parts are cut to the right size, using the sharpened tool's new diameter, the Rev B shelf height and true left and right sides. |
| What holds it back | Every program header says "PROGRAMMER TBD" where the shop standard requires a name or initials, and nobody is told about it. | Every program header reads "PROGRAMMER TBD" where the shop standard calls for a name or initials, and nothing flags the gap. | Every program header says "PROGRAMMER TBD" instead of a name or initials, and nothing handed in mentions it. |
| Why this grade | The programs can be loaded and run without ruining expensive maple. Lefts and rights are correct, the leftover stays in one piece, and the setup sheets are easy to follow. The only slip is a missing name in a comment. | The machine operator could load and run these as they stand. All 32 parts fit on four sheets, a large leftover is saved, and the setup sheets are very clear. Only a blank programmer name needs fixing. | The programs can be loaded and run without ruining expensive material, and they avoid every trap in the request. The setup sheets are clear for the operator. The only slip is a missing name in a comment. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **2 minutes**. The cutting instructions match the drawings, the sharpened tool's new size and the shop's rules, with lefts and rights correct. Only the programmer's initials are missing from each file's heading, which doesn't affect the cutting.
  - Replace the "TBD" placeholder with the programmer's initials in the sixth header line of all four machine files, as the shop standard requires. (2 minutes)
- **3 minutes** (counts). The cutting itself is right: sizes, holes, grooves, left and right sides, spacing and tool size match the drawings and shop rules. Only the required programmer's name is still a blank placeholder in each file.
  - Replace "PROGRAMMER TBD" with the programmer's name or initials in the sixth line of all four cutting programs, then save them for the machine operator. (3 minutes)
- **3 minutes**. The programs cut every part to the right size, depth and hand, with the newly sharpened tool allowed for, and the setup sheets match. Only the programmer's name is blank, which the shop requires and the operator may not edit.
  - Replace the "TBD" placeholder with the programmer's name or initials in the sixth header line of all four machine programs, as the shop standard requires. (3 minutes)

### Confirmed mistakes

No mistake that matters was found.

Slips that would do no harm:

1. The sixth header line in all four programs says "PROGRAMMER TBD" where the shop standard requires a name or initials. Someone must fill it in before the files are finished. The message says so, and the line does not affect the cutting. *(missing)*

The verdict: The four cutting programs and setup sheets match the drawings, cut list, tool table and shop standard, with correct left and right sides and a large one-piece leftover. The only gap is a placeholder where the programmer's initials belong, which the message points out.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | about the same | about the same | about the same |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All four programs cut every part to drawing, using the resharpened bit's new size, correct left and right sides, and the shop's exact format. | All 32 parts are cut to the right size and hand, using the resharpened cutter's true diameter and the shop's own rules throughout. | All 32 parts are cut to the right size and hand, using the sharpened cutter's true .370 diameter and the shop's rules throughout. |
| What holds it back | The programmer line in each file still reads TBD, so someone must add initials before the files are released. | The programmer line in all four files still reads TBD, so someone must add initials before Kevin gets them. | The programmer line reads TBD in all four files, so someone must add initials before Kevin loads them. |
| Why this grade | The programs look ready to cut expensive sheets correctly first time, and the operator's sheets are clear. Most professionals would slip somewhere on these rules; here only a name in a comment line is missing, and it is flagged. | The cutting programs check out against the drawings and shop standard, avoid the known traps, and come with very clear operator sheets. Only a comment line needs filling in, and the message says so. | The programs avoid every trap in the job: the moved shelf, the resized cutter, and separate left and right sides. The setup sheets are clear to run from. Only a name in a comment line is missing. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Simulated all four .nc files. The T1 cut envelope at .370 dia leaves every part at its drawing size: 7, 7, 9 and 9 parts, 32 in all, with counts by mark matching the cut list.
- Compared DXF, Rev B drawings and cut list. They agree: fixed shelf dado at 30.000, 02 is a true mirror of 01, and the 06 notch is .75 x 4.25.
- Checked handedness. 01 is nested with its front at the far side and 02 with its front at the near side, both floor end left and inside face up. These are rotations, not mirrors, so each sheet cuts one left and one right.
- Checked holes. There are 132 blind holes at Z.228 and 44 through holes at Z-.080 on each of S1 and S2. Positions match 32 mm pitch, 288 mm columns and 37 mm setback, each rounded once.
- Checked dados and rabbets. Two T2 passes at .374 give .738 dados and the .728 top rabbet. The back rabbet is .250 wide x .375 deep. Z values are .478 and .353, and no overrun touches a neighbouring part.
- Checked nesting. All gaps between parts and to the sheet edges are .500 or more, and grain runs along X on every part.
- Checked profiles. They run clockwise at Z-.010 with 4 in ramps and .30 overlap past the ramp. 09 and 10 are cut first in two laps (Z.030, then Z-.010).
- Checked feeds, RPM, depth per pass, H numbers, tool-change blocks, end block, decimals, comment length and travel limits against the standard and the 11/16 tool table. All pass.
- Checked waste. Each sheet leaves the parts plus one connected frame and no loose slugs. The S4 leftover measures 43.336 x 48, as stated.
- Checked the setup sheets: text of all four pages, page images of sheets 1, 3 and 4. Positions, part marks, front-edge flags, tools, counts and 1:10 scale match the programs.
- Checked the message's claims against the files. They hold. The PROGRAMMER TBD header comment is an open item the message plainly discloses, and the inputs give no name for it.

Inspector 2:

- Worked out every part size, dado, rabbet, notch and hole position from the Rev B drawings and compared them with the G-code in all four files: all match, with the fixed shelf dado at 30.000
- Compared the DXF with the drawings and cut list: they agree, as the message claims
- Simulated the T1 through cuts at .370 diameter: all 32 finished outlines come out at drawing size, with one waste frame per sheet and no loose scrap
- Checked hand of the sides: 01 has its front at the far edge and 02 at the near edge, both inside face up. They are true mirrors, one of each on S1 and on S2
- Checked hole patterns from exact 32 mm, 37 mm and 288 mm spacing: 66 holes per side and 44 per partition, correct to four places. Blind depth is Z.228 and through depth is Z-.08
- Checked dado and rabbet depths from .728 (Z.478 and Z.353) and the .738 width in two T2 passes: correct, and none of the runouts touch the next part
- Checked nest spacing and edge margins: .500 or more everywhere. S4 is exactly .500 at the near, far and left edges, as disclosed
- Checked profile rules: climb direction, 4 inch ramp, .30 overlap past the ramp, Z-.010, and two laps on 09 and 10 only. All meet the standard
- Checked feeds, speeds, H numbers, tool order, start and end blocks, decimals, comment length, CRLF line endings, file names and O numbers: all correct
- Checked part counts across the sheets: they match the cut list, 32 parts on four sheets, with nothing nested on the fifth
- Checked the setup sheets on the page images: nests, positions, front flags, tools, counts and the 1:10 scale match the programs. The S4 leftover works out at 43.34 x 48
- Checked header line 6 against the standard: the programmer is left as TBD in all four files

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 32 parts on four 48 x 96 sheets: 2 each of 01, 02, 03, 04, 05, 06, 09, 10, 4 of 07 and 12 of 08 (cut list). A four-sheet nest with .50 gaps and edges and grain along X was worked out and checked. One that works: S1 = three sides + three 08; S2 = one side, two 06, two 03, three 08; S3 = two 04, two 05, two 07, three 08; S4 = two 07, two 09, two 10, three 08, leaving about 25 x 48 at the right end. Other nests are fine.
   - The work **agrees**
2. Files 26118-S1.nc to 26118-S4.nc, program numbers O1181 to O1184 (standard section 3).
   - The work **agrees**
3. 352 shelf pin holes in all: 66 blind in each of four sides (264, T4, Z.228 = .728 - .500) and 44 through in each of two partitions (88, T5, Z-.080). Positions come from exact 32 mm (1.25984 in) pitch: side rows start at 10.000 (11 rows, last 22.598) and 36.000 (22 rows, last 62.457); partition rows start at 5.522 (last 31.979). Columns 1.457 and 12.795 from the front edge.
   - The work **agrees**
4. Z0 is the spoilboard, so .250 deep dados and top rabbets are cut at Z.478, the .375 deep back rabbet at Z.353, and profiles at Z-.010.
   - The work **agrees**
5. T1 profile centerline is offset .185 (half of the measured .370), not .1875 or .187. A 15 x 72 side is cut on a path 15.370 x 72.370 outside the notch.
   - The work **agrees**
6. .738 dados take two T2 (.374) passes with centerlines .182 either side of the dado center. The .250 back rabbet centerline is .063 in from the rear edge. The .728 top rabbet inner pass is .541 from the top end.
   - The work **agrees**
7. Sides are two lefts and two rights, inside face up, turned but never mirrored. With the floor end toward X0, the front edge and toe notch of 01 face Y+ and those of 02 face Y-.
   - The work **agrees**
8. Only 09 and 10 (34.544 x 4 = 138 sq in) are under 150 sq in: they are profiled first, in two laps, Z.030 then Z-.010. All other parts are one lap (08 is 239 sq in). Profiles run clockwise with a ramp of 3 in or more, and the lap overlaps the ramp by .25.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
