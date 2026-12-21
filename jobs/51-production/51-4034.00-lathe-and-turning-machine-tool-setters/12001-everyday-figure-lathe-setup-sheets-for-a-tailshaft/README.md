# Figure lathe setup sheets for a tailshaft

[All jobs](../../../README.md) › [Production](../../README.md) › [Lathe and Turning Machine Tool Setters, Operators, and Tenders, Metal and Plastic](../README.md) › everyday assignment for O\*NET task 12001

> **O\*NET task:** Compute unspecified dimensions and machine settings, using knowledge of metal properties and shop mathematics.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Work out the missing dimensions, speeds, feeds, tapers, threads and shrink fits for a boat's propeller shaft and liners, and fill in two lathe setup sheets. |
|:---|:---|
| Employer (invented) | Frankford Creek Shaft & Propeller, Inc., Philadelphia, PA |
| To hand over | Excel workbook with two lathe setup sheets |
| Time a person needs from scratch | **11 hours** (three estimates: 10, 11, 12) |
| Left for a person after the AI | **17 minutes**, so 97.4% of a person's time is saved (three judges: 15 minutes, 17 minutes, 17 minutes) |
| Judges from other companies say | GPT-6.1 Terra: nothing; Muse Ember: nothing |
| Mistakes that matter | **2**, and 2 harmless slips |
| The AI worked for | 10 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **Work order ticket WO-26-0418, task 3: lathe setup sheets**  
> **From:** Charlotte Owens, shop planner (cowens@frankfordcreekshaft.com)  
> **Assigned to:** Jamal Powell, lathe department  
> **Opened:** Wednesday, June 17, 2026  
> **Needed by:** end of day Friday, June 19
>
> Hi Jamal,
>
> The bar and both bronze liners for the Shackamaxon tailshaft are in and checked, and Amber has the bar faced and centered. Thank you for making room for this one. It's the only shaft that boat has.
>
> Could you please work up the LS-7 setup sheets? I need two in one Excel workbook, one tab for the shaft on L-4 and one for the liners on L-2. Copy the blank form for each, and add or drop lines as you need.
>
> Christine drew it the way we usually do, so some diameters, stations and the coupling taper have to be figured. Nathan measured the old coupling bore for you. The operations and tools are already settled on the router. What's missing is the numbers:
>
> - every roughing and finish diameter, with stations from the aft end of the shaft
> - speed, feed, depth, passes and cutting time for each lathe cut
> - the taper, thread and shrink fit sections
>
> Please leave the keyways out, since the mill has its own sheet.
>
> Billy Baker starts the shaft on second shift Monday and will run straight from your sheets, so round to what he can set or measure. Martha will check them before he starts, so please show your working beside each figure. Make sure both tabs print cleanly on letter paper, because they get clipped to the machines.
>
> Send back the one .xlsx, named WO-26-0418_LS-7.
>
> Thanks so much, Jamal. I know it's a lot of arithmetic, and it will make Billy's week much easier.
>
> Charlotte

Files that came with it ([all of them as text](inputs-as-text.md)):

- [DWG\_26-0418\_tailshaft\_revA.pdf](inputs/DWG_26-0418_tailshaft_revA.pdf) · PDF, 11 KB
- [Form\_LS-7\_blank.xlsx](inputs/Form_LS-7_blank.xlsx) · Excel workbook, 12 KB
- [IR-26-0733\_coupling\_and\_stock.xlsx](inputs/IR-26-0733_coupling_and_stock.xlsx) · Excel workbook, 7 KB
- [LP-3\_lathe\_shop\_practice.pdf](inputs/LP-3_lathe_shop_practice.pdf) · PDF, 8 KB
- [Machine\_cards\_L-4\_L-2.pdf](inputs/Machine_cards_L-4_L-2.pdf) · PDF, 6 KB
- [WO-26-0418\_router.pdf](inputs/WO-26-0418_router.pdf) · PDF, 4 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WO-26-0418\_LS-7.xlsx](output/WO-26-0418_LS-7.xlsx) · Excel workbook, 32 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Charlotte,
>
> The LS-7 workbook for the Shackamaxon tailshaft is done. The shaft tab for L-4 prints on four letter pages and the liner tab for L-2 prints on two. The working is beside each figure, and the numbers are live formulas, so Martha can trace them.
>
> **Please schedule around this:** L-2 can face and rough bore the liners any time. The finish bore and O.D. have to wait until Billy has finished and miked both liner seats (op 60). Our practice sets each bore to the actual seat less .0035. Section E on both tabs has blanks for his readings.
>
> **Main results**
>
> | Item | Figure |
> |---|---|
> | Coupling taper | 1.000 in per ft; 4.2760 at sta 94.250 to 3.7344 at sta 100.750 |
> | Liner bore on a nominal seat | 4.6215 ±.0005 |
> | Liner heating | 300 °F for 45 minutes |
> | Cutting time, no handling | Shaft 198 min, liners 48 min |
>
> - **Coupling fit:** Nathan's readings fall on a straight 1.000 in per ft taper. I made the shaft .0052 larger than the bore so the coupling stands 1/16 short by hand.
> - **Both tapers:** they need the taper attachment, because the tailstock set-over would be past the L-4 limit.
> - **Forward end roughing:** the thread blank takes five passes and the taper takes three. One pass fewer on either goes over the 10 hp motor.
>
> **For Martha to check**
>
> 1. The print gives no tolerance for the coupling taper. I used ±.001, because the general ±.005 would let the coupling move about .060 along the shaft, against the ±.015 hold. Christine should confirm it.
> 2. Op 20 is one pass at .173 deep and 8.1 hp. The bar runs out 1/16, so the high side may reach about .204, just over the .200 chart limit, at about 9.6 hp. The sheet gives two passes of .087 if it labors.
> 3. I asked Billy to keep the large end of the propeller taper between 4.499 and 4.500. The print allows 4.498, but each .001 under lets the propeller move .016 forward.
>
> The date and "Checked by" boxes are blank for signing. The keyways are left to the mill sheet.
>
> Jamal
>
> Files are in /work/output:
> - WO-26-0418_LS-7.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 17 minutes | 2 | 2 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The diameters, positions, speeds, tapers, threads and shrink fits agree with the drawing and shop rules, with working shown. The half-thousandth dial slip is harmless because the bore is measured and adjusted to the actual shaft anyway.
- **Nothing** (counts). The diameters, positions, speeds, tapers, threads and shrink fit agree with the drawing, inspection report and shop rules. The one dial figure is off by half a thousandth, and the bore is measured and adjusted at the machine anyway.
- **Nothing**. The diameters, positions, speeds, tapers, threads and shrink fits agree with the drawing and shop rules, and both tabs print cleanly. The half-thousandth dial slip is harmless because the bore is measured and adjusted during cutting.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. The liner sheet says to move the dial .030 for the finish bore. From the 4.591 rough bore that gives 4.6210, the bottom of the tolerance. Reaching the 4.6215 target takes .0305. The bore is gauged and adjusted anyway, so no harm follows. *(fact or figure)*

The verdict: Both setup sheets are complete, show their working and can be run from as they stand: diameters, stations, speeds, tapers, threads and shrink fit all check out. The only slip is a liner finish-bore dial move that is half a thousandth short, which is harmless.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | about the same | about the same |
| Finish | about the same | better | about the same |
| What it does best | Every diameter, station, speed, taper, thread and shrink figure is worked correctly from the shop's own rules, with the arithmetic shown beside it. | Every diameter, station, speed, taper, thread and shrink figure is right, matches shop rules, and has its arithmetic shown beside it. | Every diameter, station, speed, taper, thread and shrink figure traces correctly to the drawing, shop rules and machine cards, with working beside it. |
| What holds it back | The sheets are dense with small-print working and notes, so the operator must hunt a little for key numbers. | The working and notes print small and dense on letter paper, making them hard to read when clipped to a machine. | Printed text is small and dense across six letter pages, so working notes are hard to read at the machine. |
| Why this grade | Both sheets are complete and usable as they stand. They catch the traps: motor overload, steady rest speed limit, coupling draw-up and boring to the measured seat. The only slip is half a thousandth, caught by gauging. | The operator could run both jobs straight from these sheets. The hard parts, such as sizing the coupling taper and staying within motor and speed limits, are right, and the shift notes prevent costly mistakes. | A long chain of linked calculations is right throughout, including the tricky coupling taper and motor power limits. It adds hold points and a coupling fit check that protect the boat's only shaft. Its one slip is harmless. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **15 minutes**. The sizes, speeds, tapers and threads are sound and print clearly. But the operator runs straight from these sheets, and one wrong stop position could ruin a hot liner on the boat's only shaft.
  - On the shaft tab, note 5, move the aft liner's stop from station 22.000 to 38.000, because the present position blocks the liner from sliding on. (5 minutes)
  - Rewrite liner notes 1 and 5 into one workable order, saying when each liner leaves the chuck and how to realign it before the finish bore. (10 minutes)
- **17 minutes** (counts). The sizes, speeds, tapers, threads and fits are sound and print clearly. But the operator runs straight from these sheets, and two handling notes are wrong or contradictory; one could leave a hot liner stuck out of place.
  - Correct the shaft sheet's shrink-fit note so the stop for the aft liner is at 38.000, the far edge, not 22.000, where it would block the liner. (5 minutes)
  - Rewrite the liner notes into one workable order: what is faced and rough bored early, and how each liner is re-clamped and realigned before its finish bore. (12 minutes)
- **17 minutes**. The diameters, tapers, threads, speeds and times are sound and well shown. But one instruction would block a hot liner from seating on the boat's only shaft, and the liner steps contradict each other. Both are quick note fixes.
  - Correct the shrink-fit note so the aft liner's stop sits at the far edge, station 38.000, not at 22.000, where the liner slides on. (5 minutes)
  - Rewrite the liner notes into one workable order covering facing, rough boring, the wait for shaft readings, re-chucking and realigning, then finish boring square to one face. (12 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The shrink-fit note sets the stop for the aft liner at station 22.000, the edge where the liner slides on from the aft end. That would block it. The stop belongs at the far edge, 38.000; a hot liner could seize out of place. *(reasoning or advice)*
2. The liner notes say to face both ends and rough bore early, then wait, but also to finish the second end and bore in one clamping. With two liners and one chuck, both cannot be followed, and nothing says to realign the liner. *(reasoning or advice)*

Slips that would do no harm:

1. The small thread-start chamfers and liner bore edge breaks are listed as features but have no line in the machine settings. The request asked for speed, feed, depth, passes and time for every lathe cut. *(missing)*
2. The liner note says to dial .030 for the finish bore. From the 4.591 rough bore that gives 4.6210, the smallest size allowed, not the 4.6215 target, which needs .0305. *(fact or figure)*

The verdict: The diameters, speeds, tapers, threads and shrink-fit figures are right, with clear working, and the sheets print cleanly. But the stop for the hot aft liner is at the wrong end of its seat, and two liner instructions contradict each other; fix both before Monday.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 4 | **4** | 4 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | about the same | about the same | about the same |
| Clarity | about the same | about the same | about the same |
| Finish | about the same | about the same | about the same |
| What it does best | The diameters, stations, coupling taper, threads, speeds and motor loads are worked correctly, with the arithmetic shown beside each figure for checking. | The diameters, stations, coupling taper, threads, speeds and motor loads are right, follow shop practice, and show working beside each figure. | Diameters, stations, coupling taper, speeds, passes and motor loads are figured correctly from the shop's own rules, with working beside each. |
| What holds it back | The shrink-fit note puts the aft liner stop at the wrong edge, station 22.000, where it would block the hot liner. | The shrink-fit note puts the aft liner's stop at the edge where it slides on, and the liner chucking sequence contradicts itself. | The shrink-fit note puts the aft liner stop at 22.000 instead of 38.000, which would block a hot liner going on. |
| Why this grade | The hard arithmetic is right, traceable and follows shop rules, so the machinist can run from it. One wrong stop location and a muddled liner sequence need correcting at the planned check, which keeps it from the top grade. | The hard arithmetic is correct, traceable and respects machine limits, which is most of what was asked. One wrong liner stop and a muddled liner sequence need fixing, but the checker or operator would likely catch them. | The hard arithmetic is right, traceable and ready for the machines. One wrong stop position and muddled liner clamping notes need correcting at Martha's check, but they are quick note fixes, not failed calculations. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Stations: rebuilt all of them from the print (21.000, 22.000, 38.000, 70.000, 80.000, 94.250, 94.500, 100.750, 101.250). All match.
- Coupling taper: refigured from IR-26-0733 as 1.000 in/ft with 4.2500 at the face. With the 1/16 draw-up, 4.2760 and 3.7344 are right, and so is the 5/16 hand gap.
- Propeller taper, check diameters, angles, set-over and indicator travel: all correct.
- Speeds, feeds and levers: checked every line against the L-4 and L-2 cards, the LP-3 chart, the 325 rpm steady limit and the boring bar overhang rule. All correct.
- Depths, passes, motor hp and times: recalculated. The five-pass and three-pass reasons hold. Totals of 198 and 48 min are correct.
- Finish feeds: refigured from nose radius at half the print Ra. .0037, .0052, .0074, .005 and .007 are correct.
- Threads: major, pitch, root, relief, compound in-feed, all 24 dial readings and over-wire limits are correct.
- Shrink fit: .0035 interference, 4.6215 bore, 226 °F rise, 300 °F oven, 45 min soak and .0040/.0020 fit limits are correct.
- Printing: the workbook converts to 6 landscape letter pages (4 shaft, 2 liner) with no cut-off or overlapping text.
- Shop notes: read against the router sequence and each other. One conflict found on the liner tab, and the chamfer and edge-break cuts have no settings.

Inspector 2:

- Stations rebuilt from the print (21.000, 22.000, 38.000, 70.000, 80.000, 94.250, 94.500, 100.750, 101.250, 104.500): all agree
- Coupling taper from Nathan's five averages: 1.000 in/ft, 4.2500 at the face, +.0052 for 1/16 draw-up, 4.2760 and 3.7344: correct, and in the right direction
- All L-4 and L-2 speeds, lever positions, feeds, depths, passes, motor hp and times against LP-3 and the machine cards: correct; totals 198 and 48 min check
- Finish feeds and planned Ra from nose radius: correct
- Thread limits, root, relief, compound in-feed, pass table and over-wire sizes: correct
- Set-over, taper attachment limits, indicator travel and check diameters: correct
- Shrink fit: interference, bore, 296 to 300 °F oven, 45 minute soak, hot bore 4.633, O.D. growth about .003: correct
- Op 70 loading sequence walked through against the shaft geometry: the aft liner stop is at the wrong end
- L-2 dial movements added up: rough bore and O.D. correct, finish bore .0005 short
- Page images and print setup: letter landscape, 4 + 2 pages, nothing cut off or overlapping, print size comparable to the blank form
- Request checklist: two tabs, correct file name, keyways left out, working shown: all met

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The sheets provide the setup, calculations and shift instructions needed for both machines. The finish-bore dial rounding is adequately covered by gauging and adjustment.
- **Muse Ember (Meta): nothing**. The .030 dial move lands at 4.6210, the bottom of tolerance rather than 4.6215, but the bore is gauged and adjusted to the actual seat anyway, so it changes nothing. All other dimensions, speeds, feeds, tapers, threads and shrink fits check out and print cleanly.

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Stations from aft end: aft thread 0-4.750, relief 4.750-5.250, aft taper 5.250-21.000, straight 21.000-22.000, aft liner seat 22.000-38.000, middle body 38.000-70.000 (32.000 long), fwd seat 70.000-80.000, fwd body 80.000-94.250 (14.250), coupling taper 94.250-100.750 (6.500, coupling face at 94.500), relief 100.750-101.250, fwd thread 101.250-104.500 (3.250). Each comes from chaining the drawing dimensions.
   - The work **agrees**
2. Aft taper: .750 in/ft given, small end 4.500 - 15.750/16 = 3.5156; 1.790 deg from centerline; indicator travel .375 in 12 in; check diameters 3.578 at sta 6.250 and 4.4375 at sta 20.000. Set-over would be 104.5 x .75/24 = 3.27 in, over the 1-1/4 limit, so taper attachment.
   - The work **agrees**
3. Coupling taper: bore readings 4.2083 at .500 and 3.7500 at 6.000 give 1.000 in/ft and 4.2500 at the face. Adding 1/16 standoff (.0052 on diameter), shaft is 4.2552 at the coupling face, 4.276 at the large end (sta 94.250) and 3.734 at the small end (sta 100.750). 2.386 deg, indicator .500 in 12 in, check diameters 4.193 at 95.250 and 3.818 at 99.750. Set-over would be 4.35 in, so taper attachment.
   - The work **agrees**
4. Threads: 3-1/4-4 major about 3.235, PD aim 3.0789, root 2.9165, relief 2.880, over .1443 wires 3.3007 max / 3.2898 min. 3-4 major about 2.985, PD aim 2.8291, root 2.6667, relief 2.630, over wires 3.0508 / 3.0401. Full compound in-feed about .183 each; 24 passes by square-root rule, e.g. pass 1 0.037, pass 6 0.091, pass 12 0.129, pass 24 .183; then two spring passes. 41 and 45 figured rpm, set 39 rpm, gearbox C7.
   - The work **agrees**
5. Shrink fit: interference 4.625 x .00075 = .0035, liner bore 4.6215 +/-.0005 (tightest .0040, loosest .0020 on print limits). Growth .0115, rise about 226 F from 70 F, oven 300 F; wall about .47 in so soak 45 min minimum.
   - The work **agrees**
6. Shaft roughing (1045 at about 202 HB, 300 ft/min, .0168 feed): full length 5.031 to 4.685 at 176 rpm, 1 pass of .173, about 8.1 hp, 35 min. Bodies to 4.560 at 238 rpm, 1 pass. Aft thread blank 3.310 in 4 passes of .156 (8.9 hp); aft taper to 3.576 small end in 3 passes of .164 (9.4 hp). Fwd thread blank 3.060 needs 5 passes of .150 (4 passes would be 10.7 hp, over the 10 hp motor); fwd taper needs 3 passes of .128 (2 passes would be 11.0 hp).
   - The work **agrees**
7. Shaft finishing: 321 rpm throughout (321 is the last step under the 325 rpm steady limit). Feed .0037 for 32 Ra seats, tapers and liner O.D.s; .0052 for 63 Ra bodies; .0074 for 125 Ra thread majors. Seats about 22 min, liner O.D.s about 22 min, bodies (47.25 in) about 28 min, aft taper about 13 min, fwd taper about 5.5 min. Relief grooves 176 rpm aft and 238 rpm fwd.
   - The work **agrees**
8. Liners on L-2: rough bore about 4.5915 in 2 passes of about .058. Aft bar overhang is 5.5 diameters, so 70 percent speed: rough 200 rpm, finish 280 rpm. Fwd is 3.5 diameters, full speed: rough 280 rpm, finish 400 rpm. Rough feed .015, finish bore feed .005. Rough O.D. 6.020 to 5.560 in 2 passes of .115 at 280 rpm, about 4.6 hp; facing at 280 rpm.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
