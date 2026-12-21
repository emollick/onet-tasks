# Program the robot to fill planter trays

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Robotics Engineers](../README.md) › everyday assignment for O\*NET task 16515

> **O\*NET task:** Write algorithms or programming code for ad hoc robotic applications.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Write a one-time cobot program that moves 288 seed tubes from storage racks into planter trays in planting order, with check sheets for each tray. |
|:---|:---|
| Employer (invented) | Skeleton Creek Wheat Genetics, LLC, Enid, OK |
| To hand over | URScript robot program and Excel tray check sheets |
| Time a person needs from scratch | **10 hours** (three estimates: 9, 10, 10) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 11 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Janet Palmer, Director of Operations  
> **To:** Tuan Washington, Automation Engineer  
> **Date:** Wednesday, July 15, 2026, 8:12 AM  
> **Subject:** FW: PON27 tubes into planter trays
>
> Mr. Washington,
>
> Please see Ms. Hollis's request below, which I have approved. Kindly write the Cell 2 program for this job and send it to me with the tray check sheets by end of day Friday, July 17. Cell 2 is reserved for her on Monday, July 20. The job will run once, so please follow the one-off rules in the station sheet. Your April relabel program is attached in case any of it can be reused.
>
> Please send:
>
> 1. PON27_TRAY_LOAD.script, one URScript program covering both sites.
> 2. PON27_tray_check.xlsx, with one printable page per tray, listing for each hole the plot, entry, line, and the rack and hole the tube came from, with a space to tick.
>
> Respectfully,  
> Janet Palmer  
> Skeleton Creek Wheat Genetics, LLC, Enid, Oklahoma
>
> ---------- Forwarded message ----------  
> **From:** Peggy Hollis <phollis@skeletoncreekwheat.com>  
> **To:** Janet Palmer <jpalmer@skeletoncreekwheat.com>  
> **Date:** Tuesday, July 14, 2026, 3:47 PM  
> **Subject:** PON27 tubes into planter trays
>
> Ms. Palmer,
>
> The seed for the 2027 Preliminary Observation Nursery is weighed and capped: 288 tubes in four racks, as listed in the rack file. I respectfully request the use of the Cell 2 robot to move them into the eight planter trays in planting order.
>
> Racks S1 to S4 go in the nests of the same names. Trays CAR-1 to CAR-4 go in nests T1 to T4 first. When those are full, my crew will exchange them for KRE-1 to KRE-4 in the same order. The field book shows the plots and the planter's path at each site. Tubes of the same entry and site are interchangeable, as are the FILL tubes within a site. Tubes must not cross between sites, because the seed weights differ.
>
> Mr. Vargas and Mr. Banks will check every tray by hand against your sheets before it goes to the cold room.
>
> Thank you for your consideration.
>
> Peggy Hollis  
> Nursery Coordinator
>
> Attachments: PON27_field_book.xlsx, PON27_source_racks.csv, cell2_nests.csv, Cell2_station_sheet.pdf, TUBE_RELABEL_0412.script

Files that came with it ([all of them as text](inputs-as-text.md)):

- [Cell2\_station\_sheet.pdf](inputs/Cell2_station_sheet.pdf) · PDF, 300 KB
- [PON27\_field\_book.xlsx](inputs/PON27_field_book.xlsx) · Excel workbook, 22 KB
- [PON27\_source\_racks.csv](inputs/PON27_source_racks.csv) · CSV table, 14 KB
- [TUBE\_RELABEL\_0412.script](inputs/TUBE_RELABEL_0412.script) · SCRIPT file, 4 KB
- [cell2\_nests.csv](inputs/cell2_nests.csv) · CSV table, 2 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [PON27\_tray\_check.xlsx](output/PON27_tray_check.xlsx) · Excel workbook, 29 KB
- [PON27\_TRAY\_LOAD.script](output/PON27_TRAY_LOAD.script) · SCRIPT file, 18 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Ms. Palmer,
>
> The Cell 2 program and the tray check sheets for Ms. Hollis's job are ready. **The program has not run on the robot yet, and it is set to dry run.** On Monday, do the dry run first. Then change `DRY_RUN = True` to `False` near the top of the file to move tubes.
>
> I ran the program in a simulation of the arm and gripper. All 288 tubes reached the right holes, and the arm stayed above the 260 mm travel height between nests. Restarts, missed picks, a dropped tube, low air and jaws that did not open were also handled correctly. The rack file and field book agree for every entry and site, including the four FILL tubes.
>
> **For Ms. Hollis's crew**
> - **Tray direction:** in T1 and T2, hole A1 goes at the wall end. In T3 and T4, it goes at the operator end. A tray put in backwards would be filled in the wrong order. The program asks the operator to confirm this before each site.
> - **Planting order:** Carrier starts at pass 1 and Kremlin at pass 12, as in the field book. CAR-1 therefore holds passes 1 to 3, and KRE-1 holds passes 12 to 10.
> - **Time:** I calculate about 50 minutes of robot time for the live run, with the tray exchange about halfway. The dry run should take about 40 minutes. Stops and tray handling are extra.
> - **Tube choice:** where an entry has several tubes at a site, the program takes them in rack order. The sheets show the exact hole each tube came from, so please leave the racks as packed.
>
> **If the run is interrupted**
> - The program asks for a start number. Use the last logged move plus one, and check it against the first empty tray hole. I added a "Move" column to the check sheets for this.
> - If a tube is still in the jaws, the program tells the operator to hold it and return it to its rack hole.
>
> **April relabel program:** I reused its basic gripper and motion routines. Its nest positions are void since the bench was moved, so this program uses the points taught on July 6.
>
> The check sheets are one letter-size page per tray, with FILL rows shaded and the "Checked by" and "Date" lines left blank. I dated the program July 17, the day it is due.
>
> Respectfully,  
> Tuan Washington
>
> Files are in output/:
> - PON27_TRAY_LOAD.script
> - PON27_tray_check.xlsx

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

- **Nothing**. All 288 moves match the field book, rack list and tray sheets, with no tube used twice or crossing sites. The robot positions match the latest measurements, and the station's one-off rules are followed.
- **Nothing** (counts). All 288 tube moves match the field book and rack list, robot positions match the latest taught points, the station's one-off rules are followed, and the eight tick sheets agree with the program.
- **Nothing**. All 288 tubes go to the right tray hole in planting order, from the right site. Positions match the latest bench measurements, the station rules are followed, and the printed check sheets agree with the program.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The program sends all 288 tubes to the right tray holes in planting order, never mixes the two sites, and follows the station's rules for one-off jobs. The eight check sheets match it line for line. No mistakes were found.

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
| What it does best | All 288 tube moves match the field book, rack file and check sheets, with each site's planter path followed correctly. | All 288 tubes go from the right rack hole to the right tray hole, and the program and check sheets agree exactly. | All 288 tube moves match the field book and rack file, and every hole position comes from that nest's own three newly taught points. |
| What holds it back | No short cover note tells Ms. Palmer that the program arrives in dry-run mode or how Monday's run should proceed. | No cover note tells Ms. Palmer that the program arrives in dry-run mode and must be switched before the live run. | It ships with no cover note, so the dry-run default and restart steps are explained only in the script header and popups. |
| Why this grade | I checked every tube against the source files and found no errors. The program uses the newly taught positions, follows all the station rules and handles restarts and lost tubes. The tray sheets are clean, one-page and ready to tick. | I checked every tube move and taught position against the source files and found no errors. The program follows the station's one-off rules, handles missed or dropped tubes safely, and the one-page tray sheets are ready to print. | I checked every move against the source files and found no errors. The program follows all the station rules, handles lost tubes and restarts sensibly, and the one-page tray sheets are ready to print and tick. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 288 moves match the field book, rack file and check sheets. Positions match the latest taught points, the arm stays at safe height, and the station rules are followed. The planned dry run is normal first use.
- **Nothing** (counts). All 288 moves match the field book, rack file and taught positions, with no site mixing. The program follows the station's one-off rules, and the eight check sheets print cleanly. The planned dry run is normal practice.
- **Nothing**. All 288 moves match the field book, rack file and taught positions. The program follows the station's one-off rules, and the check sheets print one page per tray. The planned dry run and hand check are normal use.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The program sends all 288 tubes to the right tray holes in planting order, keeps the two sites apart and follows the station's one-off rules. The eight check sheets match it line for line. No mistakes were found.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | about the same | better | better |
| What it does best | All 288 moves match the field book, racks and check sheets, and the program follows every one-off station rule, including restart and lost-tube recovery. | All 288 moves send the right tube to the right hole at both sites, and the check sheets match the program exactly. | All 288 tube moves match the field book, rack file and check sheets, including Kremlin's reversed planting order and the filler tubes. |
| What holds it back | The move lists are packed numeric codes typed into the script, which are hard for a person to check by eye. | It has been tested only in simulation, and the operator must work through several popups and edit the file to go live. | It has only been run in simulation, and the long coded move lists are hard for a person to check by eye. |
| Why this grade | Every tube goes to the right hole using the newly taught positions. The program handles missed picks, dropped tubes and restarts safely, the check sheets print cleanly, and the message warns about tray direction and the untested state. | I checked every tube move against the field book and rack file and found no errors. The program follows the station's one-off rules, handles restarts and dropped tubes, and comes with clear one-page check sheets. | Every tube goes to the right hole, the station's safety and restart rules are followed, and dropped tubes are handled. The one-page check sheets are ready to print, and the message says plainly that the robot hasn't run it yet. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Rebuilt the planting order from the field book for both sites (serpentine, Carrier from pass 1, Kremlin from pass 12): all 288 plots and entries in the script lists match, hole by hole.
- Checked every source hole against the rack file: right entry and site, each of the 288 holes used once, no tube crosses sites, taken in rack order, and the four FILL tubes are placed correctly.
- Compared all 8 check sheets row by row with the script, field book and rack file: plot, entry, line, rack, hole and move number all agree. Each sheet prints on one letter page, and the pages viewed are readable.
- Cross-checked the field book maps, plot lists and rack counts: they agree for every entry and site, as the message says.
- Compared all 24 taught points with cell2\_nests.csv: identical. Grid interpolation uses the correct row counts (5 for racks, 2 for trays).
- Ran UR5e forward and inverse kinematics on every move, solved near Home: all holes are reachable, the base joint stays on the operator side, and TCP height in travel never drops below about 270 mm, including returns to Home.
- Estimated cycle time from the programmed speeds: about 50.7 min live and 40.5 min dry, matching the message's 50 and 40.
- Read the script against station rules 1 to 11 (header, travel height and speeds, two-try pick, amber light and popup, air check, nest confirmation, start number, DRY\_RUN, log line, list length): all are met.
- Traced the valve coil order, 3 mm release height, lost-tube branch, restart with a tube in the jaws, and the tray change at move 145: the logic is correct.
- Checked block and bracket balance and the string functions used: no syntax faults found. Not run on a real controller.
- Checked tray and rack orientation wording against the bench drawing: wall end for T1 and T2, operator end for T3 and T4, correct.

Inspector 2:

- Rebuilt the planting order for both sites from the field book (serpentine, Carrier from pass 1, Kremlin from pass 12) and compared all 288 moves with the script lists: plot, entry, site and source hole all match. Each of the 288 rack holes is used once and no tube crosses sites.
- Rack file against field book: counts agree for every entry and site, including 1 Carrier FILL and 3 Kremlin FILL. The plot lists and maps agree with each other.
- Check sheets: hole, plot, entry, line, rack, hole and move number match the script on all 8 sheets. Headings, seed weights, nest and tray direction are right. Each tray prints on one letter page and is readable.
- All 24 taught points in the script match cell2\_nests.csv. Home in radians, TCP and payload match the station sheet.
- Translated the script to Python and ran it with mocked I/O, live from move 1: all 288 tubes reached the right tray holes, released 3 mm above taught height. DO0 and DO1 were never on together.
- Ran the dry run, a restart at move 140, three missed picks and a tube dropped in travel: prompts, retries, tray change and log lines behaved as the station rules require.
- UR5e kinematics with Home as the near position: every travel pose solves. The tool stays at about 270 mm in joint travel and the base swings through the operator side, never behind the base.
- Cycle time from the programmed speeds: about 51 min live and 40 min dry, which agrees with the message.
- Station sheet section 5 rules 1 to 11 checked one by one against the script: all met. Tray direction, pass ranges and rack-order claims in the message are true.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. 288 moves in total: 144 per site, 36 per tray, 8 trays. Every source hole in S1-S4 is used exactly once; CAR plots draw only from rack rows A-C and KRE plots only from rows D-F, per the site column of the rack file.
   - The work **agrees**
2. Carrier order runs pass 1 range 1-12, pass 2 range 12-1, on to pass 12. CAR-1 A1 = plot 101 (entry 24), B1 = plot 1202 (entry 40), C12 = plot 1203 (entry 20); CAR-2 A1 = plot 1204 (entry 18); CAR-4 C12 = plot 112 (entry 7).
   - The work **agrees**
3. Kremlin order starts at pass 12 range 1-12, then pass 11 range 12-1, on to pass 1. KRE-1 A1 = plot 112 (entry 4), B1 = plot 1211 (entry 2), C12 = plot 1210 (entry 27); KRE-2 A1 = plot 1209 (entry 20); KRE-4 C12 = plot 101 (entry 16).
   - The work **agrees**
4. Four FILL tubes: CAR-1 C9 (plot 903), from S3 C7; KRE-2 B11 (plot 1108), KRE-3 B5 (plot 805) and KRE-4 C1 (plot 1201), from S2 F4, S3 E7 and S3 F7 in any order.
   - The work **agrees**
5. Each nest frame comes from its own three points in cell2\_nests.csv, X along holes 1-12 and Y along rows, so Z points down; 32 mm hole pitch, row pitch 32 mm (S) or 40 mm (T). Grip points in base mm, within about 0.5: S3 D7 = (197.0, 560.9, 91.9); S4 C12 = (-387.0, 528.3, 92.5); T2 B6 = (451.9, -74.0, 98.3); T3 B6 = (-322.0, -45.0, 97.8). The April coordinates in the old script are void.
   - The work **agrees**
6. Because nest Z points down, approach and the 3 mm release offset are upward in base Z (negative in nest Z). Travel is at TCP Z 260 mm or more by joint move with qnear = Home; a kinematic check shows all 288 moves reachable on a UR5e this way, with the path staying at Z 260 between nests.
   - The work **agrees**
7. Program control: air check on DI0; DO0 and DO1 never on together; tube check on DI2 and not DI3; one automatic retry, then DO4 and a popup naming rack and hole; park at Home and confirm the tray exchange between moves 144 and 145; start by move number 1-288, with KRE trays confirmed for a start at 145 or later; DRY\_RUN switch at 100 mm up; one log line per move; no list over 150 elements; main function called on the last line.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
