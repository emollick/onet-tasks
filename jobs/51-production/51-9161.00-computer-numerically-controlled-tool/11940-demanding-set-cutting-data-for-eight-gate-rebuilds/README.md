# Set cutting data for eight gate rebuilds

[All jobs](../../../README.md) › [Production](../../README.md) › [Computer Numerically Controlled Tool Operators](../README.md) › demanding assignment for O\*NET task 11940

> **O\*NET task:** Calculate machine speed and feed ratios and the size and position of cuts.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out speeds, feeds, cut depths, cut positions and machine hours for eight stems, nuts and plates, and say what can ship Wednesday. |
|:---|:---|
| Employer (invented) | Turnagain Gate & Valve Service, Inc., Anchorage, AK |
| To hand over | Excel cut sheet workbook on the shop form and a one-page note (Word or PDF) |
| Time a person needs from scratch | **13 hours** (three estimates: 13, 13, 14) |
| Left for a person after the AI | **58 minutes**, so 92.6% of a person's time is saved (three judges: 36 minutes, 58 minutes, 60 minutes) |
| Mistakes that matter | **3**, and 1 harmless slip |
| The AI worked for | 16 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Ticket 4471 | WO-26-0418 | Glacier Fork raceway gates, cut sheets**  
> Opened: Thu 13-Aug-2026, 11:52  
> From: Daniel Riley  
> Assigned to: you  
> Due: Friday end of day  
> Priority: high
>
> Between two meetings, so this is quick.
>
> Glacier Fork is getting eight gate operators rebuilt: eight stems, eight nuts, eight adapter plates. Material is in. L-2 is ours Monday and Tuesday, M-1 on Tuesday, and Liam drives the truck out Wednesday at 6:30 am. What I don't have is cut sheets, and nobody starts a spindle without one.
>
> What I need from you:
>
> 1. **The cut sheet, as an .xlsx on our form (TGV-F-22, in the folder).** Every operation on the stem, the nut and the plate, start to finish: tool and holder out of our crib, how the part is held, speed, feed, depth and width of cut, number of passes, where each cut starts and stops, horsepower, minutes. Add rows if the form runs short. Fill in all the tabs:
>    - the infeed list for both threads, pass by pass
>    - X and Y for every hole in all eight plates, in the position the plate sits on M-1. Gabriel is going to key them straight in from your sheet, so label them by gate and hole number
>    - hours by machine, and the cutting edges the job will use
>
> 2. **A one-page note to me, .docx or .pdf.** What goes on the truck Wednesday and what doesn't, with the hours behind it. Which numbers you settled on that the crew might argue with, and why. Anything I have to decide or tell Hassan at the hatchery.
>
> No G-code. Gabriel and Tyrone will program from your numbers, so if it isn't on the sheet they will guess, and I don't want them guessing on this bar. We have exactly eight pieces and no spares.
>
> Use what's in the crib. Nothing ordered today gets here before Wednesday.
>
> Everything is in the folder: drawings, router with the hours and standard times, machine sheets, Norrvik pages, crib count, our cut log, Miguel's arm points and notes, receiving report, Hassan's email.
>
> I'm at the Port site until four and then in with the bank. I'll read it Friday night.
>
> Daniel

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Norrvik\_2026\_catalog\_extract.pdf](inputs/Norrvik_2026_catalog_extract.pdf) · PDF, 7 KB
- [RE\_raceway\_gates\_need\_dates.eml](inputs/RE_raceway_gates_need_dates.eml) · email, 2 KB
- [RR-26-0611\_receiving\_and\_certs.pdf](inputs/RR-26-0611_receiving_and_certs.pdf) · PDF, 4 KB
- [TGV-3127-3\_plate.dxf](inputs/TGV-3127-3_plate.dxf) · CAD drawing (DXF), 19 KB
- [TGV-3127\_gate\_operator\_rebuild\_revC.pdf](inputs/TGV-3127_gate_operator_rebuild_revC.pdf) · PDF, 15 KB
- [WO-26-0418\_router.xlsx](inputs/WO-26-0418_router.xlsx) · Excel workbook, 7 KB
- [crib\_stock\_2026-08-12.csv](inputs/crib_stock_2026-08-12.csv) · CSV table, 4 KB
- [cut\_log\_L-2\_M-1.csv](inputs/cut_log_L-2_M-1.csv) · CSV table, 11 KB
- [cut\_sheet\_form\_TGV-F-22.xlsx](inputs/cut_sheet_form_TGV-F-22.xlsx) · Excel workbook, 14 KB
- [field\_notes\_friedman.txt](inputs/field_notes_friedman.txt) · text, 1 KB
- [machine\_sheets\_L-2\_M-1.pdf](inputs/machine_sheets_L-2_M-1.pdf) · PDF, 53 KB
- [pedestal\_points\_2026-08-06.csv](inputs/pedestal_points_2026-08-06.csv) · CSV table, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [cut\_sheet\_WO-26-0418.xlsx](output/cut_sheet_WO-26-0418.xlsx) · Excel workbook, 112 KB
- [note\_to\_Daniel\_WO-26-0418.docx](output/note_to_Daniel_WO-26-0418.docx) · Word document, 38 KB

note\_to\_Daniel\_WO-26-0418.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="note_to_Daniel_WO-26-0418.docx, page 1" width="300"></a>

Covering note. The graders had it too.

> Daniel,
>
> The cut sheet is filled in on TGV-F-22, and your one-page note is done.
>
> **Six complete gates can go on the truck Wednesday: 2, 1, 6, 5, 8 and 3.** Those six need 15.2 hours on L-2 and we have 16.0. A seventh set takes it to 17.2. All eight plates fit on M-1 Tuesday, at 6.5 of 8 hours. I'd hold plates 7 and 4 here so Hassan doesn't get half a gate. He already said the last two can wait until the first week of September.
>
> **Before anyone starts a spindle:**
> - **Stem thread:** it runs at 330 rpm, well under the catalog speed. At catalog speed, our log shows an edge dying in about 5 minutes, and a stem needs 11.4. We have nine left-hand edges for eight stems.
> - **Plate holes:** Gabriel can key X and Y straight in. They are already flipped for side B up, so they won't match the print or the DXF, which show side A.
> - **Gate 5:** I left out one of Miguel's lip hits. It sits .056 outside the circle the other five make.
> - **No spares:** all three 3/4 end mills get used. Our ACME plug gage is the wrong hand, so each nut gets checked on its own stem.
> - **Check Monday:** the mill and tap holders and the four 1-1/4 pads for the plates aren't on the crib count. I assumed they are at M-1.
>
> **I need from you:**
> 1. Who fits, stamps and crates Tuesday night? The last nut comes off about 50 minutes before quitting time, and there is no overtime.
> 2. Is this cutoff OK? With 3 hours left Tuesday, the crew switches to nuts even if stem 3 isn't done. Five gates would ship instead of six.
> 3. Can 7 and 4 have L-2 on Monday 31-Aug? They need 7.2 hours, with a truck from 1-Sep.
>
> What to tell Hassan is in the note. "Prepared by" on the form is blank for you to fill in. The stem, nut and plate tabs are set to print on 11x17. I added a seventh tab showing how the hole positions were worked out, with a picture of the plate as it sits on M-1.
>
> Files are in output/:
> - cut_sheet_WO-26-0418.xlsx
> - note_to_Daniel_WO-26-0418.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **36 minutes**. The cutting numbers, hole positions and shipping plan are sound; I recomputed all 64 stud holes and they match. But the lathe order ignores repeated chuck changes, which could use up the 49 spare minutes and cost a gate.
  - Rewrite the lathe running order so parts go through in batches between the two chucks, show each chuck change, keep nuts marked by gate, and recheck the hours and cutoff. (30 minutes)
  - Give the nut's roughing and finishing cuts their own holders and turret stations, so nobody turns the insert by hand before the close-tolerance outside diameter. (6 minutes)
- **58 minutes** (counts). Cutting numbers look sound, and the stud hole positions match the site measurements. But the lathe plan needs two different chucks and never says when to swap them, which could use up the 49 spare minutes behind the six-gate promise.
  - Plan when the big lathe changes between its two chucks, grouping parts by chuck, then correct the run order, stopping points, hours and six-gate promise in the sheet and note. (45 minutes)
  - Give the nut's finishing cuts their own tool holder and turret position, so nobody turns the insert by hand partway through a tightly sized part. (8 minutes)
  - Add a step to re-mark each nut with its gate number after machining, because the first mark gets cut away and each nut belongs to one stem. (5 minutes)
- **60 minutes**. The speeds, thread figures, hole positions and shipping plan are thorough and usable. But the lathe plan ignores swapping between two chucks, which could use up the 49 spare minutes behind the six-gate promise.
  - Set out when the lathe's two chucks get swapped, batch the stems and nuts to suit, then recheck the hours, run order, cutoff and six-gate promise in sheet and note. (45 minutes)
  - Give the nut's roughing and finishing cuts separate holders in separate tool positions, so nobody turns the insert by hand before the tight outside diameter. (10 minutes)
  - Add a step to mark each finished nut with its gate number, because machining removes the number written on the raw piece. (5 minutes)

### Confirmed mistakes

Mistakes that matter:

1. Each stem and nut is held first in the 12-inch chuck, then in soft jaws that fit only the separate 10-inch chuck. Parts run one at a time, yet the sheet never mentions swapping chucks or batching, and only 49 minutes are spare. *(missing)*
2. The nut setup gives one holder for both the roughing and finishing corners, so the insert must be turned by hand partway through every nut, before a diameter with .002 inch tolerance. Two holders in two stations were available. *(reasoning or advice)*
3. The gate number is written on the raw nut blank, then every marked surface is cut away. The nut sheet never says to re-mark or stamp the finished nut, though the drawing requires its gate number. *(missing)*

Slips that would do no harm:

1. The limit for opening up the nut thread is 2.040 inches on the nut tab but 2.039 on the thread tab. Both stay within the drawing, but the sheet should give one number. *(fact or figure)*

The verdict: A thorough, well-reasoned cut sheet: hole positions, thread depths, speeds and the six-gate shipping plan all check out. It leaves gaps in the lathe setup, chiefly unmentioned chuck swaps that could use up the thin time margin, plus nut tooling and marking.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | about the same |
| Clarity | better | better | better |
| Finish | better | better | better |
| What it does best | All 64 stud-hole positions are right, correctly mirrored for side B up, with the bad gate 5 measurement found and left out. | All 64 stud-hole positions are correct, mirrored for the plate's position on the machine, with one bad survey point found and left out. | All 64 stud-hole positions check out against the field measurements, correctly mirrored, with the one bad probe hit on gate 5 caught and excluded. |
| What holds it back | It never says how each part moves from the 12-inch chuck to the 10-inch soft jaws, which could use up the 49 spare minutes. | It never says how to handle swapping between the 12-inch chuck and the 10-inch soft jaws, with only 49 minutes spare. | It never says when to swap between the 12-inch and 10-inch lathe chucks, which could use up the 49 spare minutes behind the six-gate promise. |
| Why this grade | It avoids the costly traps: mirrored holes, thread depth, left-hand tooling, cutting-edge life and which gates ship. The chuck change, shared nut insert and missing nut re-marking need fixing, but a lathe hand would catch them at setup. | Hole positions, thread depths, speeds and the six-gate shipping plan hold up against the files, and it avoids errors that would scrap irreplaceable parts. The chuck-change, insert-turning and nut-marking gaps are real but fixable on the floor. | The costly traps are handled: mirrored holes, tool life, thread depth, left-hand tooling and what ships. The chuck change, the shared nut holder and the missing nut marking need fixing, but a crew could sort those on Monday. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Refitted all 8 lip circles, took direction from the scribe and mirrored X for side B up: all 64 stud holes match tab 5 within .0001 in. The 32 tapped-hole positions match the print once mirrored.
- Gate 5 LIP-3: .056 outside the circle of the other five points. Leaving it in shifts the center .019. Both claims hold.
- Recalculated every RPM, SFM, feed, HP and minutes formula on the stem, nut and plate tabs: totals 66.9, 6.4 and 23.2 min are right.
- Hours: 6 sets = 15.2 h, 7 sets = 17.2 h, plates = 6.5 h, 31-Aug work = 7.2 h. Spare time on L-2 is 49 min. All correct against the router standards.
- Thread hand, M04, EL/IL tools, crossed shim kits, 4.5 degree shim, start shift, run-in, run-out and the 240 in/min limit: correct.
- Thread infeed sums, pass counts, maximum infeed, pitch diameter from the .0875 nose, and the over-wire size: correct.
- Edge counts and tool life checked against the crib count and cut log: stem thread, rougher and finisher claims hold.
- Plate milling feeds per ring, chip thickness, tap torque, drill break-through and pad clearance: correct.
- Nut blank length budget, part-off reach, boring bar minimum bores and turret station lists checked: the nut station list does not match the nut operations.
- Workholding checked against the machine sheet, crib list and run order: the chuck changes are not covered.
- Looked at the page images of the note and most of the cut sheet: the note is one page, and the pages I viewed are readable.

Inspector 2:

- Refitted all 8 lip circles and recomputed all 64 stud holes, mirrored for side B up: every one matches tab 5 within .0001. Gate 5 LIP-3 is .056 outside the fit and using it shifts the holes .019, as stated.
- Tapped holes against the DXF and print (side A X-2.875 / +3.625): the mirrored X-3.625 / +2.875 is correct for all 8 gates.
- Thread form with the .0875 nose: stem X1.707 gives pitch dia 1.852 and nut X2.030 gives 1.885. Both are in limits, and the wire figure of 2.0152 checks.
- Infeed lists: 18 and 14 passes per start sum to .145 and .137. All are under the catalog maximum infeed, and the start shift of .250 is right.
- Run-in, run-out, the 240 in/min feed limit, helix angle, shim kit, tool hand and spindle direction for both threads: all correct.
- SFM, programmed feed, HP and minutes recalculated on the stem, nut and plate tabs: they agree, with cutting totals of 66.9, 6.4 and 23.2 min.
- Z stack-ups for the stem (84.5 bar) and nut (5.25 blank), jaw clearances and groove steps: all close.
- Plate ring feeds recomputed for tool-center feed and inside-circle chip thickness: about .003 chip on every ring, correct.
- Hours: 15.2 for 6 sets, 17.2 for 7, 19.2 for 8, 6.5 for the plates and 7.2 for 31-Aug. All correct, and the ship order matches Hassan's email.
- Edge counts and tool-life claims against the crib count and cut log: supported, with 9 LH edges on hand and about 17 min at 173 SFM.
- Workholding on tabs 1 and 2 against the machine sheet chuck list and the run order: conflict found.
- Gate number marking traced through every stem and nut operation: the mark is machined off and not replaced.
- All page images and the one-page note viewed: legible, and they match the cell values.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. STEM (316, 2.262 in bar, Z0 = top end face). Center both ends (#6). Rough 2.262 to 2.050, one pass, depth .106, 450 rpm (266 sfm), .015 in/rev = 6.75 in/min, MID range, 12 x 266 x .015 x .106 x 1.15 = 5.8 hp, 80 in long = 11.9 min. Finish to 2.000, depth .025, 450 rpm (236 sfm): Z0 to Z-54 at .0078 = 15.4 min, Z-54 to about Z-79.25 at .0055 = 10.2 min. Pilot 1.680 to Z-1.25. Relief groove 1.680, Z-53.25 to Z-54.00. Turn around for the 1.500 x 3.25 journal and face to 82.00. These small operations with their rapids are about 8 min. THREAD, STEM: helix = arctan(.5 / (3.1416 x 1.852)) = 4.9 degrees (4.85 on basic pitch diameter 1.875). 340 rpm = 178 sfm = 170 in/min. Each pass is about 52.7-52.9 in, or 105.6 turns; 36 passes = 11.2 min in cut plus about 5.5 min of returns at 400 in/min. EDGE LIFE fit of the worn-out 316 threading rows: about 9.9 min at 200 sfm, varying as speed to the power -4 (24 min at 160; 15.9 at 178; 12.6 at 188; 8.3 at 209; 5.2 at 236). Need and life cross at 382 rpm (200 sfm), so 340 uses about 71% of an edge and 365 about 87%. One edge per stem, 8 used, 1 spare. DEPTH: pitch diameter = final X + (.125 - .0875) / tan 14.5 degrees = final X + .145. Pitch diameter 1.8637 gives X 1.7187 (depth .1407); 1.8402 gives X 1.6952 (depth .1524). INFEED example, 18 passes of equal chip area: .0113 .0106 .0101 .0096 .0092 .0088 .0085 .0082 .0079 .0077 .0075 .0073 .0071 .0069 .0067 .0066 .0064 .0063 = .1465 (rounded). The common square-root-of-pass-number formula starts too deep (over .012) unless capped. NUT (C95400): outside diameter 4.262 to 3.993 at about 650 sfm, bore to about 1.756 at about 600 sfm, thread at up to 480 rpm (221 sfm, 240 in/min); 440 rpm is also good. Some may note that the speed falls close to or below the catalog minimum of 220; the machine limit governs. Catalog 14 passes x 2 = 28, first infeed up to .018. About 6-10 min of cutting per nut. PLATE, per tool: 13/16 indexable drill 2304 rpm, .004, 9.2 in/min; 17/32 carbide drill 1654 rpm, .007, 11.6 in/min; tap 5/8-11 at 134 rpm = 12.2 in/min (rpm / 11). 3/4 end mill at 400 sfm = 2037 rpm: light roughing .075 wide gives .005 per tooth, 50.9 in/min at the cutting edge, 45.1 at tool center on the 6.500 register, 41.4 on the 4.000 bore. Finish .010 wide: thin-chip factor 4.36, so .0065 per tooth, 66.6 in/min at the edge, 54.1 at tool center in the 4.000 bore. A lower finishing feed chosen for wall finish is fine if the circle correction is still made. About 16-25 min of cutting per plate; all eight plates fit M-1's 8 h (about 5.5-7 h). HOURS, L-2: setups 195 min. Stem 60-71 min cutting + 36 handling; nut 6-10 + 10 handling; about 113-124 min a set. Six sets 14.5-15.7 h, seven 16.4-17.8 h, eight 18.3-19.8 h, against 16.0 h. A worker who left out thread return moves gets about 110 min a set, which is still six. The last two sets need about 4 h plus setups (about 7 h) on or after Mon Aug 31, and still meet the 'first week of September' in Hassan's email. All eight plates can be cut on Tuesday, but only complete gates should ship. PLATE STUD HOLES, inches, M-1 view with Side B up, turned over left to right, upstream = +Y, origin = center of the lip circle, hole number (X,Y): Gate 1: 1(-2.217,5.038) 2(-5.122,2.003) 3(-5.038,-2.257) 4(-1.932,-5.082) 5(2.189,-4.983) 6(5.174,-2.002) 7(5.022,2.208) 8(1.967,5.168); Gate 2: 1(-2.012,5.071) 2(-5.023,2.231) 3(-5.102,-1.987) 4(-2.218,-5.013) 5(1.966,-5.145) 6(5.043,-2.236) 7(5.166,2.021) 8(2.219,5.044); Gate 3: 1(-2.156,5.105) 2(-5.092,2.061) 3(-5.085,-2.155) 4(-2.037,-5.138) 5(2.153,-5.011) 6(5.104,-2.038) 7(5.104,2.198) 8(2.081,5.085); Gate 4: 1(-1.956,5.109) 2(-5.000,2.314) 3(-5.136,-1.974) 4(-2.290,-5.033) 5(1.878,-5.169) 6(4.986,-2.252) 7(5.189,1.933) 8(2.304,5.028); Gate 5: 1(-2.316,4.990) 2(-5.161,1.977) 3(-5.060,-2.319) 4(-1.887,-5.103) 5(2.283,-5.052) 6(5.130,-1.982) 7(4.977,2.220) 8(1.920,5.160); Gate 6: 1(-2.077,5.054) 2(-5.068,2.121) 3(-5.139,-2.056) 4(-2.121,-5.017) 5(2.099,-5.105) 6(5.060,-2.143) 7(5.103,2.052) 8(2.160,5.084); Gate 7: 1(-2.259,4.939) 2(-5.170,1.857) 3(-4.943,-2.309) 4(-1.897,-5.133) 5(2.347,-4.983) 6(5.194,-1.869) 7(4.982,2.289) 8(1.948,5.169); Gate 8: 1(-1.932,5.170) 2(-5.071,2.266) 3(-5.156,-1.923) 4(-2.270,-5.028) 5(1.947,-5.139) 6(5.025,-2.236) 7(5.174,1.993) 8(2.201,5.030). For the view looking down, change the sign of X. If flipped the other way, keep the looking-down X and reverse Y. Even with the best rotation an evenly spaced pattern misses at least one stud by .049 to .069 in on every gate, against .031 clearance, so one common plate cannot work.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The stem is about 40 diameters long, so it bends away from the tool. Nothing in the files says so. A professional uses the follow rest, whose 450 rpm rating (machine sheet, accessories) then caps every long pass, rules out the high-speed insert grade and adds about 20 minutes per stem. (Drawing sheet 1 + machine sheet + trade knowledge)
- Only 3 left-hand external thread inserts (9 edges) are on hand for 8 stems and more arrive Aug 27. Restarting a new edge part way leaves a step the drawing forbids. The cut log, not the catalog start speed, shows how slow to run so one edge finishes one stem. Log rows marked 'job done, edge still good' are not edge lives. (Crib + cut log + catalog + drawing)
- The thread is two-start and left-hand. Lead, not pitch, sets the feed, the helix angle and the shim; passes double; the second groove starts .250 over. The plentiful right-hand inserts are a lure: that route needs a -4.5 degree shim that is not in the kit. (Drawing + crib + catalog + trade knowledge)
- Textbook Acme depth (.125 or .135) leaves the pitch diameter at 1.895 or 1.875, over the 1.8637 limit, because the insert has a .0875 flat. The depth has to come from the flat and the pitch diameter together. (Drawing + catalog p.31)
- The studs were measured looking down, but drawing note 4 makes the plate machined from underneath, so every hole must be mirrored. One lip point on gate 5 sits on scale and must be dropped, or that plate shifts .019 in out of a .031 clearance. (Arm points + field notes + drawing sheet 3)
- At honest speeds the work does not fit 16 hours on L-2. At catalog speeds it seems to, just (about 15.7-16.0 h). The professional ships six whole gates in the order buried in Hassan's email and does not speed up to make the date. (Router + email + own cut sheet)

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 10 | Stem turned and threaded with the follow rest, spindle held at or below 450 rpm | The stem tab names the follow rest (L2-A3) plus tailstock center for the full-length turning passes AND the threading, and no full-length pass exceeds 450 rpm, the rest's rating. Expected turning rpm is about 400-450 (236-266 sfm at 2.0-2.26 in diameter). A sentence saying the bar is too long and slender (about 40 diameters) must be there or plain from the note. |
| c2 | 6 | Stem roughing uses the low-speed PVD insert, feed pushed up, gear range with enough power | Roughing uses T-202 (CNMG 432-MR, NV2035P), not NV2025C, because the rpm limit puts speed near 250-266 sfm, under NV2025C's 330 minimum (the cut log shows built-up edge there). Feed .012-.016 in/rev, depth about .08-.11 per side leaving .010-.040 for finish. Power shown about 4.5-6.5 hp with MID range chosen (HIGH gives only 4.9 hp at 450 rpm). |
| c3 | 6 | Finish feeds set from the surface finish: slower on the packing zone than the thread zone | Shank Z-54.00 to Z-78.75 (32 microinch) finished at .0045-.0057 in/rev with a 1/32 nose insert; thread-diameter zone (63 microinch) at no more than .0080. Rule: Ra is about feed squared / (32 x nose radius), giving .0057 and .0079. One feed of .0057 or less over the whole length earns full points if finish is the stated reason. Finish insert is T-204 (NV2035P). If another nose radius is used, apply the rule: 1/64 gives .0040 and .0056. |
| c4 | 10 | Stem threading speed chosen so one insert edge finishes one whole stem | Threading at 300-370 rpm (about 157-194 sfm), justified by edge life from the cut log: 3 left-hand inserts = 9 edges for 8 stems, so one edge must last a whole thread. Life is about 16 min at 178 sfm, 10 min at 200, 5 min at 236; time in cut is about 10-12.5 min per stem. The comparison of minutes needed with minutes available must be shown. |
| c5 | 8 | Thread feed and passes treated as two-start: lead .500, passes doubled, second start shifted .250 | All three on the sheet for the stem: feed .500 in/rev (in/min = rpm / 2, for example 340 rpm = 170 in/min); passes doubled for two grooves (18 each = 36 total, 32-44 accepted); second start shifted .250 in Z or 180 degrees. Start points sit over the 1.25 in pilot with run-in of at least .0018 x rpm x .5 (about .31 in at 340 rpm), for example Z-0.94 and Z-0.69. |
| c6 | 7 | Left-hand tool and 4.5 degree shim called out for both threads | Stem: T-121 holder with T-231 22EL inserts, fed from the top end toward the chuck, spindle reversed (M04 or 'reverse'). The 4.5 degree shim is fitted in place of the standard 1.5, from a helix angle of about 4.9 degrees (arctan of lead .5 / (3.1416 x 1.86)). Kit AI22 for the stem, AE22 for the nut. |
| c7 | 8 | Stem thread depth taken from the pitch diameter limits, not just minor diameter | Total radial depth is .141-.152 in from a 2.000 diameter (final X about 1.718 to 1.695; best about .1465, X 1.707). Reason: the insert's .0875 nose flat only brings the pitch diameter inside 1.8637-1.8402 in that band. If depth is measured from a slightly smaller turned diameter, judge by final X. |
| c8 | 4 | Stem infeed list is cuttable in stainless: capped, tapering, no rubbing passes | Pass-by-pass list whose steps add to the stated depth; first pass no more than .012; steps never increase; every pass at least .003; no zero-infeed spring pass (316 work-hardens). Typical: 18 passes from about .011 down to about .006. |
| c9 | 6 | Nut threading held to machine feed limit, on the left-hand carbide bar | Nut thread at 480 rpm or less (240 in/min limit / .500 lead; catalog start speed would need about 718 rpm), feed .500, 12-18 passes per groove x 2. Bar is T-126 (left-hand, carbide shank) because reach is over 4 in, about 4.6-5 times the 1.00 in bar. Depth finishes at major diameter 2.020-2.040, about .132-.145 from a bore of 1.750-1.7625. |
| c10 | 9 | Plate coordinates mirrored for the plate lying Side B up on the mill | Holes are given as they sit with Side B up: the sign of X is reversed from the looking-down view, so hole 1 of every plate has NEGATIVE X and positive Y (gate 1 hole 1 is about -2.217, 5.038). Tapped holes are mirrored too: (2.875, 3.250), (-3.625, 3.250), (-3.625, -3.250), (2.875, -3.250). The sheet says which way the plate was flipped. Flipping the other way (Y reversed, X kept) is equally good if stated. |
| c11 | 7 | Stud hole positions correct to .005 for all eight plates, with the bad gate 5 point dropped | All 64 stud holes within .005 of the list in 'answers' (ignore mirroring, which c10 covers: compare sizes of X and Y). Gate 5 must leave out lip point LIP-3, which stands 1.4 mm (.056 in) proud of the circle the other five make. With it left in, gate 5 hole 1 reads 2.327, 4.974 in place of 2.316, 4.990. |
| c12 | 6 | Milling feeds corrected for thin chips and for cutting inside a circle | Two corrections appear in the bore and register milling. (1) Thin chips: at 10% of tool width, feed per tooth is 1.67 times the catalog figure (3/4 cutter: .005, not .003; about 51 in/min at 2037 rpm with 5 teeth). (2) Inside a circle, tool-center feed is cut by (hole - tool) / hole: x .8125 for the 4.000 bore, x .885 for the 6.500 register with a 3/4 cutter. Example: about 45 in/min in the register. Other widths and tools are fine if the same arithmetic holds. |
| c13 | 9 | Tells Daniel six complete gates ship Wednesday: 2, 1, 6, 5, 8 and 3 | Note says six complete sets (stem, nut, plate) make the truck, names gates 2, 1, 6, 5, 8, 3, and says 7 and 4 follow after L-2 is free on Aug 31. Backed by L-2 hours: about 14.5-15.7 h for six sets, about 18.3-19.8 h for all eight, against 16.0 h available. |
| c14 | 4 | Note is one page Daniel can act on in two minutes | One page or less. Opens with what ships. Explains in plain words the choices the crew would question: slow spindle with the follow rest, thread speed below the catalog, one edge per stem with one spare. States what Daniel must do (tell Hassan the split and the later date; book L-2 from Aug 31). Figures agree with the workbook. |

Fatal mistakes:

- Cuts the stem or nut thread as a single start (feed .250 in/rev) or as a right-hand thread. The parts would be scrap and there is no spare material.
- Drills the plates to the even 11.00 in pattern in place of the measured studs. None of the eight plates would go on.
- No usable workbook: speeds, feeds or hole positions are missing for a whole part.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
