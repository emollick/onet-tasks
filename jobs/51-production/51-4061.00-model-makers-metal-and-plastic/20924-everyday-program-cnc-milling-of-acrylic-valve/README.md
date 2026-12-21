# Program CNC milling of acrylic valve manifold

[All jobs](../../../README.md) › [Production](../../README.md) › [Model Makers, Metal and Plastic](../README.md) › everyday assignment for O\*NET task 20924

> **O\*NET task:** Program computer numerical control (CNC) machines to fabricate model parts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write the two CNC milling programs and the setup sheet for cutting a clear acrylic sauce valve model from the customer's drawing. |
|:---|:---|
| Employer (invented) | Fourche Valley Foodservice Equipment, Little Rock, AR |
| To hand over | Two CNC program files (.nc) and an Excel setup sheet |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing; GPT-6.2 Sol: 35 minutes |
| Mistakes that matter | **0** |
| The AI worked for | 17 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Teresa Ross, Equipment Development, Cache River Chicken Co.  
> **To:** Malia Herrera, Model Shop, mherrera@fourchevalleyequip.com  
> **Cc:** Stephanie Wallace, swallace@fourchevalleyequip.com  
> **Date:** Tuesday, May 12, 2026, 7:42 AM  
> **Subject:** CR-2207-01 manifold body, CNC programs by Thursday noon
>
> Malia,
>
> PO 61844 is released. I need the manifold body for our sauce valve working model programmed for your VF-2. It's clear acrylic so our franchise owners can watch the sauce move through the valve. Drawing is CR-2207-01 rev B. Work from B only, the stem bore changed.
>
> By noon Thursday, May 14, send me:
>
> 1. The CNC programs, ready to load. One .nc file for each setup, two files.
> 2. The setup sheet for both setups, filled in on your shop's Excel form.
>
> Stephanie tells me Timothy Valdez cuts both parts Friday and you're out that day, so he'll be running from what you send. We own the programs under the PO, so I'm filing the same copies with the drawing.
>
> A few things:
>
> - The DXF is 1:1 off the drawing datums. We don't have a solid model.
> - The chamber bore, the stem bore and the O-ring groove matter most. The piston, bushing and cord are already sitting here and they have to fit.
> - People will be looking straight through this thing. I don't want to see chatter or melted plastic in the chamber or the channels.
> - The engraving on the back is new at rev B. Any plain block font is fine.
>
> Stephanie put your traveler, tool list, programming sheet and blank setup form in the folder with my drawing. The blanks are cut and in your rack.
>
> The model goes in front of the franchise council on May 27. There's no slack for a second round.
>
> Teresa Ross  
> Equipment Development Manager  
> Cache River Chicken Co., North Little Rock

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CR-2207-01\_revB.dxf](inputs/CR-2207-01_revB.dxf) · CAD drawing (DXF), 22 KB
- [CR-2207-01\_revB.pdf](inputs/CR-2207-01_revB.pdf) · PDF, 50 KB
- [MS-07\_VF2\_programming.docx](inputs/MS-07_VF2_programming.docx) · Word document, 39 KB
- [MS-14\_setup\_sheet\_form.xlsx](inputs/MS-14_setup_sheet_form.xlsx) · Excel workbook, 8 KB
- [MS26-0187\_traveler.pdf](inputs/MS26-0187_traveler.pdf) · PDF, 4 KB
- [VF2\_tool\_list\_2026-05-11.xlsx](inputs/VF2_tool_list_2026-05-11.xlsx) · Excel workbook, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [MS26-0187\_setup\_sheet.xlsx](output/MS26-0187_setup_sheet.xlsx) · Excel workbook, 14 KB
- [O26187.nc](output/O26187.nc) · machine code (G-code), 12 KB
- [O26188.nc](output/O26188.nc) · machine code (G-code), 8 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Teresa,
>
> The two programs and the setup sheet for CR-2207-01 rev B are ready to load and to file with your drawing. I ran both through a computer simulation and checked the cuts against your drawing and DXF. **They have not been cut yet.** Timothy's sheet tells him to prove out part no. 1 slowly before he runs the spare.
>
> **The three fits you called out**
>
> | Feature | Your drawing | How it's cut |
> |---|---|---|
> | Chamber bore | 1.500 +.003/-.000 | Programmed to 1.5016. It stops .010 small so Timothy can measure and correct before the finish cut. |
> | Stem bore | .3750 +.0015/-.0000 (rev B size) | Reamed. Our reamer cuts .3755 to .3760 in acrylic. |
> | O-ring groove | .140 wide x .077 deep | Programmed to those sizes. It also stops short for a measurement before the finish cut. |
>
> - **Bushing counterbore:** In the second setup, zero is picked up from the reamed stem bore on each part. That is how the counterbore stays within your .005 TIR.
> - **Clarity:** Only the tools we keep for plastic are used, with air and no coolant. The chamber, well, pocket and channels each get a light finish pass to size. Timothy looks for chatter and melting before the part leaves the vise.
> - **Engraving:** It's a plain single-stroke block font, .007 deep with a stroke about .018 wide. It reads correctly from the back.
>
> **Assumptions to check**
> - I read the 1/4-28 port thread depth from the back face, as the port detail shows, not from the spotface.
> - The programs and sheet carry Malia's name, from the traveler, and the date 05/12/26. Change the date if you want the release date instead.
>
> **One suggestion:** if the piston, bushing and a piece of cord can be here Friday morning, Timothy can try them before each part comes out of the vise. A tight fit can still be corrected then. If that works for you, please set it up with Stephanie.
>
> Files are in output/:
> - O26187.nc (first setup: top side and outside profile)
> - O26188.nc (second setup: back side)
> - MS26-0187_setup_sheet.xlsx (both setups, one tab each, two printed pages per tab)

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

- **Nothing**. Both machine programs match the revised drawing, use only the plastic-safe tools and clear the vise. The setup sheet tells the operator how to hold, zero, check and correct each part, so he can run it Friday.
- **Nothing** (counts). Both programs match the drawing, the loaded tools and the shop's rules, and my checks of positions, depths and clearances held up. The setup sheet tells the operator how to hold, zero, measure and adjust each part.
- **Nothing**. Both programs match the revision B drawing on positions, depths and critical fits. They use only the approved plastic tools and clear the vise. The setup sheets tell the operator how to hold, zero, measure and adjust.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: Both cutting programs match the drawing in position, size and depth, use only the approved plastics tools, and stay clear of the vise. The setup sheet gives the operator clear holding, zeroing and measuring steps. Checking turned up nothing wrong.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | about the same |
| Finish | better | about the same | about the same |
| What it does best | Critical bores and groove are cut slightly undersize, measured at a stop, then finished with clear offset corrections, so the customer's parts should fit. | Semi-finishes the chamber and groove, stops to measure, then finishes, so a stand-in operator can hit the critical fits first time. | Critical bores and the groove are cut undersize, stopped for measuring, then finished from restart points with clear offset instructions, so the customer's parts should fit. |
| What holds it back | The setup sheet packs holding, zero and check instructions into dense small-print blocks that the operator must read slowly at the machine. | The setup sheet's holding and check notes are packed into dense blocks of text that take slow reading at the machine. | The setup sheet is packed with dense small text and has no sketch of the part in the vise for the stand-in operator. |
| Why this grade | Both programs match the drawing, the shop's rules and the loaded tools. The setup sheet tells a stand-in operator how to hold, measure and correct each key size. Few shops document a two-piece job this thoroughly. | Both programs match the revised drawing, use only the plastics tools, clear the vise and mirror the back correctly. The setup sheet tells a substitute operator exactly how to hold, measure and correct. Most shops would leave more to chance. | Both programs match the drawing, use only the plastics tools, clear the vise and follow shop rules. The setup sheet tells a stand-in operator how to hold, zero, measure and correct. Most programmers would leave more unsaid. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. Both programs match the revised drawing, use only the plastic-safe tools, and stop for measuring before the critical final cuts. The setup sheet tells the operator how to hold, zero, check and safely prove the first part.
- **Nothing** (counts). Both programs match the revised drawing, the shop's rules and its tool list. The setup sheet tells the operator how to hold, measure and correct the critical fits, so he can run it alone, starting with a slow first part.
- **Nothing**. Both programs match the revision B drawing, the shop's rules and the loaded tools. The setup sheet tells the operator how to hold, zero, measure and correct each part, including a careful first run.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: Both programs cut every feature where and how the drawing asks, using only the plastic-safe tools, and they stay clear of the vise. The setup sheet gives the operator clear zeros, measuring stops and corrections. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | about the same | better | better |
| Finish | better | about the same | about the same |
| What it does best | The critical bores and groove stop short for measurement, with exact correction instructions and restart points, so a stand-in operator can hit the fits. | The critical bores and groove stop short for measuring, with exact correction and restart instructions, so a stand-in operator can hit the fits. | Critical bores and groove stop short for measurement, with exact correction instructions, so a stand-in operator can hit the fits first time. |
| What holds it back | The setup sheet packs dense small text into its workholding, zero and checks boxes, so the operator must read slowly to find things. | The setup sheet packs long notes into small, dense cells, so the operator must read carefully to find key warnings at the machine. | The setup sheet is dense, with small text packed into long blocks that the operator must read carefully at the machine. |
| Why this grade | Both programs match the drawing, the shop rules and the loaded plastic-only tools. The sheet tells an operator working alone how to hold, zero, measure and correct. Most shops would send something less complete. | Both programs match the drawing and shop rules, use only the plastic-safe tools, and avoid the vise. The setup sheet lets someone else run the job, and close testing found no mistake that matters. | Both programs match the drawing, the shop's rules and the available tools, with safe clearances. The sheet tells the stand-in operator how to hold, zero, measure and correct each part. Few working programmers document a job this thoroughly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Parsed both programs and checked the endpoint and center of every arc: no arc mismatches. Every feed and speed in the code matches the setup sheet.
- Ran a material-removal simulation of O26187 at .0025 grid and compared it with the drawing and DXF. Chamber, well, channels E, F and J, pocket D, groove K, holes and screw pattern are in position, with floors at -.400, -.500, -.300, -.200, -.350 and -.077. No uncut islands and no rapid moves through stock.
- Ran the same simulation of O26188. The X positions are mirrored correctly (P1 X4.000, P2 X2.600, M X1.600). Counterbore depth is .125, spotfaces are .030 and the back face is at .900.
- Worked out the cutter-comp sizes by hand: chamber 1.4916 then 1.5016, groove .133 then .140, well .750, counterbore .625, profile 5.500 x 3.500. All correct, climb cut, with lead-in radii larger than the tool radius.
- Drill and tap depths: 10-32 drill is .619 to shoulder with .522 full thread. 1/4-28 drill is .355 to shoulder with .269 full thread from the back face. Tap feeds match the pitch. Port drills meet the 1/8 holes.
- Vise and Z stack: 1-1/2 parallels put the jaw top at Z-.977, .047 below the cut at Z-.930. 1-1/8 parallels put it at Z-.290 in setup 2. The parallels clear the groove and screw holes. Correct.
- Tools: only P-marked tools are used, with air only. Reach and flute length are enough for every cut, and facing passes are under .100.
- Chamfers come out at .020 x 45 and the countersink at .21 dia with the .010 flat tip. Engraving stroke is .018 at .007 deep.
- Plotted the engraving: OUT, IN and CR-2207-01 B read correctly from the back and start at the drawing locations.
- Checked MS-07 layout rules: header, safe line, offsets, restart blocks, M01 stops, rapid heights, ending and file names. All followed.
- Checked the setup sheet wear-offset directions, gage limits, G55 pickup math, names, PO and job number against inputs. All correct. All four page images are readable with no cut-off text.
- Estimated run times at about 16 and 7 minutes, in line with the stated 20 and 9.
- Checked the message against the files. Its claims hold, and it states the thread-depth reading as an assumption.

Inspector 2:

- Simulated both programs as a height map with cutter comp applied, against drawing sizes: no gouges and no stock left on chamber, well, pocket, channels E/F/J, groove K, profile, counterbore M or spotfaces
- Checked every arc's start and end radius in both files: all agree within .0003
- Compared feature positions with the drawing and DXF, including the X mirror for setup 2 (stem 1.600, P1 4.000, P2 2.600): all match
- Worked out drill, tap, countersink, spot and chamfer depths from the tool tip geometry: .619 and .355 to shoulder, .522 and .269 full thread, csk .21, chamfer .020, all correct
- Recalculated vise, parallel, jaw and Z-zero figures for both setups (Z-.977, grip .235, Z-.290, grip .610, the 1-3/8 parallel warning): all correct
- Checked rapids, stock top on both blanks, face mill pass depth, tool reach and flute length against MS-07 and the tool list: all within limits, plastics-only tools, air only
- Checked G41 side, climb direction, lead-ins and the sign of the D and H wear instructions: correct
- Plotted the engraving: reads correctly as OUT, IN and CR-2207-01 B, starts at the right points, .007 deep gives a .018 stroke
- Checked the setup sheet against the programs (rpm, feeds, deepest Z, N numbers) and the form labels against the blank MS-14: they agree
- Looked at all four printed setup sheet pages: text is readable and not cut off
- Cutting time from the paths is about 13 min and 5.5 min before tool changes, consistent with the 20 and 9 min estimates
- Checked names, PO, job number, program numbers, blank thicknesses and the shop contact against inputs, and the message's claims against the files: they agree

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

One of them had the list of confirmed mistakes from the first grading and did not see the covering note:

- **GPT-6.2 Sol (OpenAI): 35 minutes**. The programs and setup sheet can be retained, but the programmed depths leave about .497 inch of full cover-screw thread and .239 inch of full port thread, both below Rev B’s minimums.
  - Correct O26187’s cover-screw tapping depth to leave .500 inch of full thread below the countersinks, and update the setup sheet. (15 minutes)
  - Correct O26188’s port tapping depth to leave .250 inch of full thread below the spotfaces, verify tap clearance within the drill-depth limit, and update the setup sheet. (20 minutes)

With the list of confirmed mistakes above, and with the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The two setup programs and completed setup sheet are ready to use, with first-part prove-out and fit checks addressed in the operator instructions.
- **Muse Ember (Meta): nothing**. Programs and sheets check against rev B drawing, DXF, traveler and tool list: sizes, depths, workholding, flipped setup-2 coordinates and engraving are correct, with measurement stops for the chamber, groove and stem bore, so they can be loaded and run as sent.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Files and zeros: O26187.nc is the top side in G54, O26188.nc is the back in G55 (traveler, MS-07). X0 Y0 is the finished lower left corner as the part sits; Z0 is the finished top face of each setup. Blanks of 1.232 and 1.236 leave about .33 over the .900 part in total.
   - The work **agrees**
2. Back side positions: turned over about the Y axis as drawn, X becomes 5.500 minus X. Port P1 is X4.000 Y1.750, port P2 is X2.600 Y2.500, counterbore M is X1.600 Y1.750. Text starts: OUT X3.800 Y1.250, IN X2.500 Y2.000, CR-2207-01 B X.500 Y.400. A turn about X is also valid if Y becomes 3.500 minus Y and the text is rotated to match.
   - The work **agrees**
3. Only tools marked P may be used: T1, T2, T4 to T15. Air M83 and no flood M08. No spindle speed over 8,100 rpm.
   - The work **agrees**
4. Chamber A at X1.500 Y1.750 finishes at 1.500 to 1.503 diameter, Z-.400 (.397 to .403). Finish is contoured with G41 and D; with a 1/4 cutter the center radius is about .6258 for a mid-tolerance bore. Valve well B is .750 diameter to Z-.500.
   - The work **agrees**
5. Stem bore C at X3.900 Y1.750: drill 23/64 (T11), then ream .3755 (T12), both from the top in the first setup. Full reamer diameter must pass Z-.900 (about Z-.95) without the drill point reaching the vise parallels; the raw bottom is near Z-1.207, and facing the back opens the hole.
   - The work **agrees**
6. O-ring groove K: .140 wide by .077 deep on a centerline rectangle X.550 to 4.950, Y.550 to 2.950, corner R.375. Walls are X.480/5.020 and Y.480/3.020 (R.445) outside, X.620/4.880 and Y.620/2.880 (R.305) inside. The 1/8 end mill T6 must run offset .0075 each side of the centerline; one pass on center is undersize.
   - The work **agrees**
7. Threads, rigid G84: 10-32 feed is rpm/32 (500 rpm = 15.625 ipm); 1/4-28 feed is rpm/28 (500 rpm = 17.857 ipm). Eight 10-32 holes at X.250/2.750/5.250 with Y.250 and 3.250, plus X.250 and 5.250 at Y1.750: drill #21 to Z-.625 max at the shoulder (tip about -.673), tap about Z-.565 to -.62. Ports: drill #3 to Z-.360 max at the shoulder (tip .424, leaving .076 under the chamber), tap about Z-.325 to -.355.
   - The work **agrees**
8. Outside profile 5.500 x 3.500 with R.250 corners is cut in the first setup with T2 to just below Z-.900 (about -.91 to -.93), clear of the jaws. With 1-1/2 parallels and .025 faced off, the jaw tops sit at Z-.972. The second setup faces off about .305 to .311 in passes of .100 or less if T1 is used, giving .900 thickness.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
