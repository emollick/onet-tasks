# Prepare a rooftop solar circuit current schedule

[All jobs](../../../README.md) › [Construction](../../README.md) › [Solar Photovoltaic Installers](../README.md) › everyday assignment for O\*NET task 17751

> **O\*NET task:** Examine designs to determine current requirements for all parts of the photovoltaic (PV) system electrical circuit.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the current in every circuit of a warehouse rooftop solar system from the drawings, and check that the wires and inverter inputs can handle it. |
|:---|:---|
| Employer (invented) | Brannock Roofing & Energy (national commercial roofing and solar contractor, over 5,000 employees), Dallas, TX |
| To hand over | Excel workbook (circuit current schedule, sheet E-603) |
| Time a person needs from scratch | **9 hours** (three estimates: 9, 9, 9) |
| Left for a person after the AI | **No human effort needed** (three judges: nothing, nothing, nothing) |
| Mistakes that matter | **0** |
| The AI worked for | 8 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Debra Begay, Cedar Prairie Cold Logistics  
> **To:** Arjun Petrov <arjun.petrov@brannockenergy.com>  
> **Date:** Tuesday, July 14, 2026  
> **Subject:** DC4 roof solar: the circuit current schedule for the City
>
> Hi Arjun,
>
> I hope you and the crew are finding some shade this week. Martha Park, who runs DC4, says thank you for keeping the roof so tidy.
>
> The City sent back its second round of comments on the DC4 permit, attached. Most are closed. Items E-4, E-5 and E-6 are the ones I need your help with. When we switched to the 585 W modules, nobody reworked the currents, and the drawings leave that sheet (E-603) to you as installer.
>
> Could you go through Hassan's Rev 2 drawings and put together the circuit current schedule for the whole system, from the strings on the roof to the tie-in at our main switchboard? Every tagged circuit needs its own line with:
>
> - operating current, maximum circuit current and minimum conductor ampacity, and how you got each one
> - whether the conductor on the schedule will carry it as it is run
> - for the array side, whether each inverter input is within its limits
>
> If a conductor comes up short, please mark it clearly and give the smallest size that would work with the same number of conductors in the raceway. Hassan will change the drawings from that. No wire has been pulled.
>
> One Excel workbook is all I need. Please leave the formulas live so Hassan can follow them, and set it up to print on 11x17, since it goes into the set as E-603. The breakers, fuses and disconnects were already reviewed, so you can leave those alone.
>
> I've attached the drawings, the conductor and raceway schedule, the three data sheets and the City's comments. If I could have it by Tuesday the 21st, Hassan can resubmit that Friday.
>
> Thank you so much. You have all been a pleasure to work with.
>
> Warmly,  
> Debra
>
> Debra Begay  
> Senior Project Manager, Facilities  
> Cedar Prairie Cold Logistics

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DC4\_Conductor\_Raceway\_Schedule\_Rev2.xlsx](inputs/DC4_Conductor_Raceway_Schedule_Rev2.xlsx) · Excel workbook, 13 KB
- [DC4\_PV\_E-Sheets\_Rev2.pdf](inputs/DC4_PV_E-Sheets_Rev2.pdf) · PDF, 33 KB
- [Helion\_HP\_Series\_Inverter\_Data\_Sheet.pdf](inputs/Helion_HP_Series_Inverter_Data_Sheet.pdf) · PDF, 6 KB
- [Lumaxis\_LX-30\_Inverter\_and\_Optimizer\_Data\_Sheet.pdf](inputs/Lumaxis_LX-30_Inverter_and_Optimizer_Data_Sheet.pdf) · PDF, 3 KB
- [Plan\_Review\_Comments\_EL-2604-11872\_Cycle2.pdf](inputs/Plan_Review_Comments_EL-2604-11872_Cycle2.pdf) · PDF, 3 KB · marked "simulated" for this repository
- [Solvane\_SVN-HD144B\_Module\_Data\_Sheet.pdf](inputs/Solvane_SVN-HD144B_Module_Data_Sheet.pdf) · PDF, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [DC4\_E-603\_Circuit\_Current\_Schedule.xlsx](output/DC4_E-603_Circuit_Current_Schedule.xlsx) · Excel workbook, 46 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Hi Debra,
>
> The circuit current schedule for E-603 is ready. Of the 78 tagged circuits, 66 are fine as drawn and 12 need a larger conductor. Every inverter input is within its limits.
>
> **Conductors to change, with the same number of conductors in each raceway**
>
> | Circuits | Now | Smallest that works | Why it is short |
> |---|---|---|---|
> | All 11 array 4 strings (S4A-1 to S4F-1, raceways C4-1 and C4-2) | #10 copper | **#8 copper** | With 10 and 12 conductors in the raceway, #10 is good for 18.2 A and the maximum current is 19.9 A. |
> | PVO-5 (combiner CB-5 to inverter 5) | 2/0 copper | **3/0 copper** | It needs 198.75 A at the terminals and 2/0 is rated 175 A. |
>
> All the ac circuits, from the inverters to the main switchboard, carry their current as drawn.
>
> **For Hassan**
> - **Array 4 conduit:** Twelve #8 PV wires may not fit in the 1-1/2 inch conduit. The wire dimensions weren't in the package, so he should check the fill. The limits are on the Summary page.
> - **Another option for array 4:** #10 also works if the strings run in three raceways (4, 4 and 3 strings), similar to arrays 1 to 3. That is his choice.
> - **CB-5 lugs:** Please confirm that the combiner's output lugs accept 3/0. That data sheet wasn't in the package. The inverter end does accept it.
> - **PVO-6:** This one passes with only 1.1 A to spare. The spare position in combiner CB-6 can't be used later without a larger conductor.
>
> The module currents are the higher bifacial ratings, as Hassan's design notes on E-001 call for. As you asked, I left the breakers, fuses and disconnects alone. I did not check voltage drop.
>
> The formulas are live. When Hassan enters a new size on the DC Circuits page, that line rechecks itself; with #8 and 3/0 entered, all 78 pass. The workbook prints on six 11x17 pages, and the Summary page answers E-4, E-5 and E-6 by number. The prepared by, checked by and date lines are blank and need filling in before it goes into the set.
>
> Please thank Martha for the kind words about the roof.
>
> The workbook is at `output/DC4_E-603_Circuit_Current_Schedule.xlsx`.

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

- **Nothing**. All 78 circuits are listed with correct currents and live formulas. The 12 undersized wires are clearly marked with the right replacement sizes, every inverter input is checked, the City's three comments are answered, and it prints on 11x17.
- **Nothing** (counts). All 78 circuits are covered, the currents and wire checks are right, and the 12 undersized wires are clearly marked with correct replacement sizes. Inverter limits are checked, formulas are live, and it prints cleanly for the City.
- **Nothing**. All 78 circuits are listed with correct currents and live formulas. The 12 undersized conductors are clearly marked with the right replacement sizes, inverter limits are checked, and the City's three comments are answered.

**Confirmed mistakes**

The graders confirmed no mistakes.

The verdict: The schedule covers all 78 circuits with correct currents, live formulas and an 11x17 layout. It correctly flags the 11 array 4 strings and circuit PVO-5 as undersized and gives the right replacement sizes. No mistakes were found.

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
| What it does best | It correctly finds all 12 undersized conductors, gives the smallest working size for each, and shows live, traceable math for all 78 circuits. | It correctly finds all 12 undersized conductors, gives the right replacement sizes, and shows live, traceable working for all 78 circuits. | It finds exactly the 12 undersized circuits, gives the correct replacement sizes, and shows the working for every one of the 78 circuits with live formulas. |
| What holds it back | The 26-column dc page prints in small type on 11x17, and whether #8 wire fits the existing array 4 conduit is left for the engineer to confirm. | The circuit pages are dense, with small type at 11x17, and repeat near-identical rows across many columns. | The circuit pages are dense, with small type on 11x17, and six sheets is a lot for one drawing number. |
| Why this grade | Every current and wire check agrees with the drawings and data sheets. The short wires are clearly marked with correct replacements, the City's comments are answered by number, and useful installation cautions go beyond what most installers would supply. | Every current, limit and wire size checks out against the drawings and data sheets. It answers the City item by item and warns about conduit fill and terminal sizes, which many installers would miss. | All values I checked match the drawings and data sheets. It avoids the usual traps, answers the City item by item, and warns about conduit fill and terminal sizes that most installers would miss. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. All 78 circuits are listed with the right currents, the 12 undersized wires are clearly marked with correct replacements, and inverter limits are checked. The engineer can change his drawings from it as it stands.
- **Nothing** (counts). All 78 circuits are there, the currents match the drawings and data sheets, and the 12 undersized wires are correctly found with workable replacement sizes. It prints cleanly and answers the City's three open comments.
- **Nothing**. All 78 circuits are covered with the right currents, using the engineer's stated rules. The 12 undersized wires are clearly marked with correct replacements, inverter limits are checked, formulas are live, and it prints cleanly for the City.

### Confirmed mistakes

The graders confirmed no mistakes.

The verdict: The schedule covers all 78 circuits with correct currents and working formulas. It rightly flags the 11 array 4 strings and the combiner 5 circuit as undersized, gives the right replacement sizes, and confirms every inverter input. Nothing wrong was found.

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
| What it does best | It finds all twelve undersized conductors, gives the correct replacement sizes, and shows the basis of every current with live formulas. | It correctly finds all 12 undersized circuits among 78, gives the smallest working sizes, and shows live, traceable calculations for every line. | All 78 circuits are calculated correctly with live formulas, and it finds exactly the 12 undersized conductors and the right replacement sizes. |
| What holds it back | The circuit pages are dense with small print, and the conduit fill question for array 4 is left to the engineer to settle. | The circuit tables are wide, so the print is small on 11x17, and conduit fill for the larger array 4 wire is left for the engineer to confirm. | The circuit pages are dense with small print at 11x17, and the array 4 conduit fill is left for the engineer to settle. |
| Why this grade | All 78 circuits are listed with correct currents from the right data sheet ratings. The short wires are clearly flagged with working sizes, the City's comments are answered by number, and it warns of knock-on problems most installers would miss. | Every circuit is listed with correct currents and wire checks. It avoids the usual traps, answers the City item by item, and warns about conduit space and terminals. Most installers would miss something or explain less. | It uses the right module ratings, catches both kinds of undersized wire, answers the City item by item and warns of knock-on problems. Most experienced installers would miss something here or explain it less clearly. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Compared all 67 dc circuit lines with the Rev 2 schedule by code and the 11 ac lines by reading. Tags, from/to, wire sizes, raceways, EMT and CCC all match. The only difference is that PVO-5 and PVO-6 show 17 modules in series, which is correct.
- Checked the module values against the BNPI table for the 585 W bin (Isc 15.90, Imp 15.05, Pmax 648). They are the ratings E-001 calls for.
- Worked the strings independently: 15.05 A operating, 19.875 A maximum, 24.84 A minimum ampacity. #10 as run is 25.48 A with 8 CCC, 29.12 A with 6, and 18.2 A with 10 or 12. Only the 11 array 4 strings are short, and #8 at 25.03 A is the smallest size that works. This matches the workbook.
- Worked the combined dc circuits. PVO-5 needs 198.75 A against 175 A, so it is short and 3/0 is the smallest size. PVO-6 needs 173.91 A against 175 A and passes. Both match.
- Worked the optimizer strings: 15.25 and 16.77 A operating, 18 A maximum from the optimizer output rating, 22.5 A minimum ampacity. They match.
- Worked all ac circuits from the maximum continuous output currents (127, 80 and 36.5 A). F-1 is 635 A against 670, F-2 is 245.6 against 255, F-3 and F-4 are 880.6 against 930. All pass, as stated.
- Checked inverter input limits: HP-100 at 30.1/32 and 39.75/45, HP-65S at 120.4/130 and 159/180, LX-30 at 16.77 and 18 against 20. Optimizer limits and dc power limits are also met.
- Compared the ampacity, ambient and CCC factor tables with E-001. All values match.
- Recalculated the workbook in LibreOffice. It gives 78 circuits, 66 OK, 12 SHORT and no inputs over a limit, with no formula errors.
- Entered #8 for array 4 and 3/0 for PVO-5. All 78 circuits then pass, as the message claims.
- Retagged array 4 into three raceways of 4, 4 and 3 strings, leaving #10 in place. All 11 strings pass, as the Summary note says.
- Set PVO-6 to 8 strings. It turns SHORT, which supports the note about the spare position in CB-6.
- Recomputed the conduit fill limits for 1-1/2 in. and 2 in. EMT at 40 percent with one #10 ground. The limits are about 0.29, 0.31 and 0.37 in., as stated.
- Checked the print setup: 11x17 landscape, six pages, nothing cut off or overlapping on the page images.
- Checked coverage: every tagged circuit has its own line with its basis, short conductors are marked with a replacement size, and E-4, E-5 and E-6 are answered by number.

Inspector 2:

- Reworked every circuit from E-001, the Rev 2 schedule and the data sheets. Strings: 15.05 / 19.875 / 24.84 A. Optimizer strings: 15.25 or 16.77 / 18 / 22.5 A. PVO-5: 120.4 / 159 / 198.75 A. PVO-6: 105.35 / 139.1 / 173.9 A. All match the workbook.
- Reworked the ac side: IO-1 to IO-4 127 A, IO-5 and IO-6 80 A, IO-7 36.5 A, F-1 508 A, F-2 196.5 A, F-3 and F-4 704.5 A, each with its 125 percent figure. All match, and all conductors pass.
- Checked ampacity as run. #10 is good for 25.48 A with 8 conductors, 29.12 A with 6, and 18.2 A with 10 or 12. Only the 11 array 4 strings and PVO-5 are short. #8 and 3/0 are the smallest sizes that work.
- Compared all 67 dc rows with the Rev 2 schedule by script (tag, from, to, modules, size, raceway, EMT, conductor count), and read the 11 ac rows against it. No wrong entries. The counts of 78 circuits, 65 strings and 1,114 modules are right.
- Checked all 29 inverter inputs against the Helion and Lumaxis limits, plus dc power and optimizer limits. All are within limits, and the two strings on each MPPT are added together.
- Checked the ampacity, ambient and conductor-count tables against E-001. They match.
- Traced the formulas. They are live and consistent down every column, and a full recalculation gave the same results with no errors.
- Entered #8 for array 4 and 3/0 for PVO-5 and recalculated. All 78 circuits pass, as the message says.
- Retagged array 4 into three raceways of 4, 4 and 3 strings. #10 passes, as the note says.
- Checked the conduit fill figures for #8 in 1-1/2 in. and 2 in. EMT at 40 percent. The stated wire diameters are right or slightly on the safe side.
- Printed to PDF. It comes out as six 11x17 landscape pages, readable, with headings repeated on the second dc page.
- Checked the answers to E-4, E-5 and E-6 and the statements in the message against the workbook. They agree.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. PV strings on arrays 1 to 6 (62 strings): operating 15.05 A (Imp at BNPI, 585 W bin); maximum circuit current 15.90 x 1.25 = 19.875 A; minimum ampacity before correction 19.875 x 1.25 = 24.84 A. The 16-module strings S3F-1 and S3F-2 have the same currents.
   - The work **agrees**
2. Optimizer strings S7-1 to S7-3: maximum circuit current 18 A (LX-P1400 continuous output current, no irradiance factor); minimum ampacity 22.5 A; operating 20 x 648 / 850 = 15.25 A for S7-1 and S7-2, 22 x 648 / 850 = 16.77 A for S7-3. #10 Cu with 6 CCC corrects to 40 x 0.91 x 0.80 = 29.1 A, adequate.
   - The work **agrees**
3. Combined dc circuits: PVO-5 (8 strings) operating 120.4 A, maximum 159.0 A, minimum ampacity 198.75 A. PVO-6 (7 strings) operating 105.35 A, maximum 139.125 A, minimum ampacity 173.9 A.
   - The work **agrees**
4. AC circuits, maximum current then minimum ampacity: IO-1 to IO-4 127 A / 158.75 A; IO-5 and IO-6 80 A / 100 A; IO-7 36.5 A / 45.6 A; F-1 508 A / 635 A; F-2 196.5 A / 245.6 A; F-3 and F-4 704.5 A / 880.6 A. All ac conductors shown are adequate.
   - The work **agrees**
5. Short: all 11 strings of INV-4 (S4A-1 to S4F-1, raceways C4-1 with 12 CCC and C4-2 with 10 CCC). #10 Cu corrects to 40 x 0.91 x 0.50 = 18.2 A, below 19.875 A. Smallest size that works at that count is #8 Cu: 55 x 0.91 x 0.50 = 25.0 A.
   - The work **agrees**
6. Short: PVO-5. 2/0 Cu is 175 A at 75 C, below the 198.75 A needed (its corrected 90 C ampacity, 177.5 A, does exceed 159 A). Smallest size that works is 3/0 Cu: 200 A at 75 C and 225 x 0.91 = 204.8 A corrected. PVO-6 passes with 2/0 (175 A against 173.9 A).
   - The work **agrees**
7. Other string home runs are adequate: 8 CCC gives 40 x 0.91 x 0.70 = 25.5 A, and C6-2 with 6 CCC gives 29.1 A, against 19.875 A.
   - The work **agrees**
8. Inverter inputs are all within limits: HP-100 two-string MPPT 30.1 A operating against 32 A and 39.75 A against 45 A short-circuit; INV-4 MPPT F carries one string, 15.05 A and 19.875 A; INV-5 120.4 A against 130 A and 159 A against 180 A; INV-6 105.35 A and 139.1 A against the same limits; INV-7 18 A per input against 20 A.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
