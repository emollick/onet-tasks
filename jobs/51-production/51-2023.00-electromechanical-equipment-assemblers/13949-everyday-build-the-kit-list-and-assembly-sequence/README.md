# Build the kit list and assembly sequence

[All jobs](../../../README.md) › [Production](../../README.md) › [Electromechanical Equipment Assemblers](../README.md) › everyday assignment for O\*NET task 13949

> **O\*NET task:** Read blueprints and specifications to determine component parts and assembly sequences of electromechanical units.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Read a drive module drawing, spec and engineering change, then make the 12-unit kit list with shortages and the step-by-step build sequence sheet. |
|:---|:---|
| Employer (invented) | Meramec Railway Signal Company, St. Louis, MO |
| To hand over | Excel workbook with kit list and build sequence sheet |
| Time a person needs from scratch | **11 hours** (three estimates: 11, 11, 12) |
| Left for a person after the AI | **10 minutes**, so 98.5% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 8 minutes, 10 minutes, 10 minutes) |
| Judges from other companies say | GPT-6.1 Terra: nothing; DeepSeek V4.1 Flash: 5 minutes |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 12 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **From:** Winona Johnson <wjohnson@meramecsignal.com>  
> **To:** Cheyenne Hart <chart@meramecsignal.com>  
> **Cc:** Joseph Estrada; Tiffany Welch; Opal Reyes  
> **Date:** Friday, October 9, 2026, 9:14 AM  
> **Subject:** FW: WO-60418, 12 drive modules, GM-4210-04
>
> Good morning Cheyenne,
>
> Lars's note is below. This is the first run of the 24-volt heater version on our benches, and nobody has ever written a build sequence for it. You read a print better than anyone I have, so I'd love for this one to be yours.
>
> Could you work through the drawing and make up two things, in one Excel workbook:
>
> 1. The kit list for all 12 units, with what's short marked. Opal will pull from it Tuesday morning.
> 2. The build sequence sheet for the -04, start to finish, through final test. Joseph and Tiffany will have it open at benches 5 and 6. Joseph has built the 12-volt ones but not this one, and Tiffany is new to the product, so please write it so she can follow it with the print beside her.
>
> AS-117 says what each sheet has to show. Both get printed, so please set them up to print cleanly on letter paper, landscape.
>
> If I can have it by end of day Monday, we're in good shape. Thank you so much, I really do appreciate it.
>
> Winona  
> Assembly Supervisor, Hall Street
>
> ---
>
> **From:** Lars Davis <ldavis@meramecsignal.com>  
> **To:** Winona Johnson  
> **Date:** Thursday, October 8, 2026, 4:02 PM  
> **Subject:** WO-60418, 12 drive modules, GM-4210-04
>
> Hi Winona,
>
> WO-60418 is released: 12 of the GM-4210-04 for Kaskaskia Eastern, start Wednesday the 14th, complete by the 30th. Attached are the work order, the drawing (Rev F), AS-117, and this afternoon's stock status. Julia's ECO 26-0318 isn't on the drawing yet but it applies to these serial numbers, so I've put that in too.
>
> Thanks, and have a good weekend when you get there!
>
> Lars  
> Production Planning

Files that came with it ([all of them as text](inputs-as-text.md)):

- [AS-117\_RevK\_assembly\_practice.pdf](inputs/AS-117_RevK_assembly_practice.pdf) · PDF, 8 KB
- [ECO\_26-0318.pdf](inputs/ECO_26-0318.pdf) · PDF, 4 KB
- [GM-4210\_RevF\_drive\_module.pdf](inputs/GM-4210_RevF_drive_module.pdf) · PDF, 82 KB
- [WO-60418.pdf](inputs/WO-60418.pdf) · PDF, 3 KB
- [stock\_status\_GM-4210\_2026-10-08.xlsx](inputs/stock_status_GM-4210_2026-10-08.xlsx) · Excel workbook, 9 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WO-60418\_GM-4210-04\_kit\_and\_build\_sequence.xlsx](output/WO-60418_GM-4210-04_kit_and_build_sequence.xlsx) · Excel workbook, 30 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> Winona,
>
> The workbook for WO-60418 is ready. The kit list is 3 pages and the build sequence is 13, with 90 steps from bench prep through final test. Both are set for letter landscape. ECO 26-0318 is built into both sheets.
>
> **Five lines are short, and four of them don't cover 12 units:**
>
> | Item | Part | Issue | Available | Order, due | What it holds up |
> |---|---|---|---|---|---|
> | 14 | Brake cover gasket | 12 | 4 | WO-60377, 10/15 | 8 units wait for the brake cover |
> | 19 | 24 V brake magnet | 12 | 9 | PO 88213, 10/16 | 3 units wait at the brake |
> | 30 | Retaining ring, .562 | 14 | 11 | PO 88164, 10/13 | 1 unit waits for the output pinion |
> | 41 | Wedge washer pair (ECO) | 14 | 10 | PO 88307, 10/20 | 2 units wait at the hub screw |
> | 34 | Screw, 1/4-20 x 1-1/2 | 106 | 104 | PO 88341, 11/02 | Nothing; only the overage is short |
>
> You can still start Wednesday. If the orders arrive on time, the 30th should hold. The wedge washers are the tightest, due the day before test starts. The old split washer can't stand in for them.
>
> The motors are exactly 12 for 12, last counted in April, and the next ones aren't due until 11/06. Please have Opal count them Tuesday.
>
> **For Joseph:** the hub screw has changed since the April 2025 lot. It is longer, takes a wedge washer pair and no threadlocker, and torques to 130 in-lb. Note 9 on the drawing still says 96.
>
> **Please settle these with Julia before the first unit gets there:**
> 1. **Which part do the two dowels press into?** The drawing doesn't say. I put them in the housing (step 5).
> 2. **How should the heater thermostat be chilled at final test?** It has to be below 45 deg F to read, and the brake cover is already on by then. I wrote "spray the cover, and stop if it won't close" (step 80). I also added a heater check before the cover goes on (step 51), which is not on the drawing.
> 3. **Does the TP-4210 fixture set-up match steps 74 to 85?** It wasn't in the packet, so I wrote those steps from drawing sheet 4 and AS-117.
>
> Each QA hold point has a table for readings and stamps by serial number. The traveler still gets stamped too. Nobody has built from this sheet yet, so I'd have Joseph and Tiffany do the first unit together and mark up anything that doesn't fit.
>
> The file is `output/WO-60418_GM-4210-04_kit_and_build_sequence.xlsx`.

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 10 minutes | 1 | 1 |
| Without it | nothing | 0 | 1 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **Nothing**. The parts list, shortages, engineering change, tightening values, build order and test limits match the source documents. The one gap, a single gear-play reading while setting, is caught two steps later, before quality control signs off.
- **Nothing** (counts). Parts, shortages, settings and the late engineering change match the source papers, and the steps run in a workable order. The one gap, at step 31, is covered by the three-position checks in steps 33 and 34.
- **Nothing**. The parts list matches stock and the late design change, shortages are marked, and the steps follow the drawing. The one gap, checking gear play at a single spot first, is caught two steps later.

**Confirmed mistakes**

No mistake that matters was found.

Slips that would do no harm:

1. Step 31 sets the gear play without saying to read it at three positions of the gear, as drawing Note 7 requires. Steps 33 and 34 do check all three after tightening, so a bad unit is caught, at the cost of possible rework. *(missing)*

The verdict: The kit list and build sequence are accurate and ready to use: parts, shortages, the engineering change, torques, assembly order and test limits all match the source documents. The one slip is a gear-play setting step that omits the three reading positions, which later steps catch.

**How three judges graded the work**

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It turns the drawing and change order into a correct, buildable step order, with hold-point tables and the exact step where each shortage stops work. | It carries the unincorporated engineering change through both sheets and orders the steps so nothing gets trapped, hidden or contaminated. | It applies the unincorporated engineering change throughout and orders 90 plain steps so nothing gets trapped, hidden or powered too early. |
| What holds it back | Step 31 does not say to read gear play at three positions while setting it, so some units may need rework after tightening. | Step 31 sets gear play without saying to read it at three gear positions, though the next steps catch any bad unit. | The step that first sets gear play does not say to read it at three gear positions, so some units may need rework. |
| Why this grade | All five shortages are right, the unreleased-on-drawing change is built in, and a newcomer could follow the 90 steps. The only confirmed slip is caught two steps later. Few professionals would be this thorough. | Parts counts, shortages, torques and test limits match the source documents. A newcomer could build from it, and it shows what each shortage holds up. The single slip is caught two steps later. Most professionals would miss more. | The kit quantities and all five shortages are right, and the notes say which units each shortage stops. A newcomer could follow the build steps, and the inspection stops have recording tables. Only one harmless slip was found. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. Parts, quantities, shortages, torques and test limits match the drawing, change order and stock list, and it prints cleanly. The shim-step gap is rare and inspection would catch it; the bundled steps are still easy to follow.
- **Nothing** (the middle answer). Parts, shortages, torque values, the engineering change and test limits match the source papers, and it prints cleanly. The shim-step gap is rare: the sums give "no change", so an assembler would ask. Bundled steps remain easy to follow.
- **Nothing**. Parts, shortages, torques, limits and the engineering change match the source papers, and the sheets print cleanly. The shim wording gap is rare and would prompt a question anyway; bundled steps are still easy to follow.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **8 minutes**. Reword the last line of step 47: stop and call Winona if the calculated shim change rounds to zero, or the three readings differ by more than .005; check it prints.
- **10 minutes** (counts). Reword step 47 to say stop and call Winona whenever the calculated shim change rounds to zero or no available stack brings all three readings within limits, then check the page prints cleanly.
- **10 minutes**. Reword step 47 to say: if the sum calls for no shim change but any reading is still outside .015 to .020, stop and call Winona; don't rebuild.

### Confirmed mistakes

Mistakes that matter:

1. Step 47 says to stop only if the three brake gap readings differ by more than .005 in. Readings of .014, .016 and .018 fail but call for no shim change, so the assembler rebuilds the same stack endlessly. It should say stop and call. *(reasoning or advice)*

Slips that would do no harm:

1. Some steps bundle several jobs, though the shop standard asks for one action or inspection per step. Step 90 covers returning shims, checking stamps and moving the unit; step 28 covers degreasing, threadlocking, torquing, re-checking and logging the time. *(layout or craft)*

The verdict: The parts list, shortages, engineering change, assembly order, torques and test limits are all correct, and both sheets print cleanly. One fix is needed: the brake shim step can send an assembler round in circles when no shim change will bring the gap into limits.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **5** | 5 |
| Accuracy | better | better | better |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | about the same | better |
| What it does best | It builds the released engineering change into both sheets and puts the steps in a workable order, with limits, tools and sources a newcomer can follow. | It builds the engineering change into both sheets and orders 90 sourced steps so parts, torques, hold points and tests work at the bench. | The build order avoids the real traps: hidden rings, terminals that won't pass grommets, covered screws, and the changed hub screw torque. |
| What holds it back | The shim step gives no way out when brake gap readings fail by a small spread, so an assembler could rebuild the same stack repeatedly. | Step 47's shim rule gives no way out when brake gap readings straddle the limit but vary by .005 inch or less. | The brake shim step gives no way out when uneven gap readings fail but differ by less than .005 inch. |
| Why this grade | Quantities, shortages, torques and test limits match the source files, and the sheets print cleanly. Open questions are raised honestly. The one real flaw affects an uncommon brake adjustment case, and the quality check would still catch a bad gap. | Shortages, quantities and torques match the source files, and a newcomer could follow the steps. Open questions are raised honestly. The one real fault is a narrow case in brake shimming, easily fixed with one line. | The kit quantities and shortages are right, the engineering change is built in, and a newcomer could follow the 90 steps. One uncommon brake-gap case is mishandled, but quality inspection would still catch a bad unit. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Kit list: all 59 lines checked by script against the stock report for bin and available quantity; no differences.
- Overage: 10 percent by prefix, rounded up, recalculated for every 210/300/310/320/330/510 line; all correct. Bearings, 520 and 4210 parts correctly have none.
- Bulk and length goods: grease 24 oz = 2 cartridges, sleeving 120 in. = 10 ft; correct.
- Shorts: exactly five lines (items 14, 19, 30, 34, 41). Short quantities, orders, due dates and run coverage match the stock report.
- Dash number and ECO: items 16 and 18 left out; items 40 and 41 changed to 300-2814 and 310-0625; 130 in-lb and no threadlocker carried through.
- Build sequence: quantities fitted add up to the per-unit quantity, including item 46 (4+4+1+1+4=14), 31, 48, 53 and 54; step references on the kit list are right.
- Torques and half-value first passes checked against AS-117 Table 2, aluminum column, plus set screw and binding post; correct.
- Assembly order checked against section A-A and details C, D and E (ring 29 before gear, shim before key, stripe before heater, HP stamps before covers); workable.
- Wire lengths, strip lengths, terminals, crimp tools, pull-test values, post stack and diode polarity match Sheet 5 and AS-117 Table 3.
- Final test limits and order match Sheet 4 and AS-117 section 8; 91.2-100.8 ohm and 17.3-21.1 ohm are correct.
- Printing: renders as 16 letter landscape pages (3 + 13, as the message says), titles repeat, no clipped or overlapping text seen.
- Shim rule in step 47 run with sample gap readings: the direction, the example and the stack table are right, but the rule gives no way out for some readings with a spread under .005.

Inspector 2:

- Kit list: rebuilt the -04 parts list with ECO 26-0318 from drawing sheet 3. All 59 lines, quantities per unit, run quantities and Table 1 overages agree; items 16 and 18 are correctly left out.
- Bins and available stock: compared by code with the 10/08 stock status. No differences on any line; the four shared-bin warnings are correct.
- Shortages: the same five lines come out short (items 14, 19, 30, 34, 41), with the right amounts, orders, due dates and run coverage.
- Item use: quantities fitted in the sequence add up to the quantity per unit, including the split items 31, 46, 48, 49, 53, 54 and 56.
- Torques: checked against AS-117 Table 2 (aluminum), note 11 and the ECO (130 in-lb, dry, wedge pair). All correct, including the half-value first passes.
- Build order: traced against sections A-A, C, D and E (rings 28 and 29, gear, spacer, bearing 24, wave washer, shim before key, grease after HP-1, heater after HP-2). It can be built as written.
- Wiring: cut lengths, strip lengths, terminals, crimp tools, pull values, post stack and D1 polarity match sheet 5 and AS-117 Table 3.
- Final test: order, limits, jumper removal, diode lift and re-torque, 5-minute runs and HP-3 placement match sheet 4 and AS-117 section 8.
- Shim rule in step 47: the direction, the worked example and the stack combinations are right. Running the rule over sets of three readings found cases where it gives no change although the gap is out.
- Print: rendered to 16 letter landscape pages (3 kit, 13 sequence) with repeating headers. No cut-off or overlapping text. The message's page and step counts are right.

</details>

### Judges from other companies

Models from other companies also said what is left to do, without being told who had done the work. [The answers on all assignments](../../../../data/outside_judges.csv)

With the list of confirmed mistakes from the first grading, and without the covering note:

- **GPT-6.1 Terra (OpenAI): nothing**. The kit and sequence are usable as they stand. Backlash is checked at all three positions after tightening and at the QA hold, although setting it at all three initially could reduce rework.
- **DeepSeek V4.1 Flash (DeepSeek): 5 minutes**. Kit quantities, the five short lines and the 90-step sequence agree with the drawing, ECO, AS-117 and stock, so a supervisor would put it on the benches. Only step 31 under-specifies the backlash setting and so invites rework.
  - Add to step 31: read the backlash at three positions of the gear, 120° apart, before torquing the motor screws (drawing Note 7). (5 minutes)

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Configuration: -04 uses items 17 (24 V motor), 19 (24 V magnet), 21 (heater) and 52 (red terminals, qty 2), with 6 marker sleeves; items 16 and 18 are not used. 59 kit lines in all (61 items less 16 and 18).
   - The work **agrees**
2. ECO 26-0318 applies (S/N 26-2231 to 26-2242 are above 26-2100): item 40 becomes 300-2814 (1/4-28 x 7/8), item 41 becomes 310-0625 wedge-locking pair, torque 130 in-lb, no threadlocker on item 40. Old 300-2812 and 310-0125 must not be on the kit.
   - The work **agrees**
3. Issue quantities for 12 units under AS-117 section 3 (10 percent overage, rounded up, on prefixes 210/300/310/320/330/510): e.g. item 46 = 168 run, 185 issue; item 34 = 96/106; items 53 and 54 = 144/159; items 35-38 and 58 = 48/53; item 31 = 36/40; items 33, 47, 50, 51, 52 = 24/27; items 26-30, 32, 39, 40, 41 = 12/14. No overage elsewhere: shims 48/24/12, grommets 36, clamps 24, markers 72. Sleeving 10 in x 12 = 10 ft. Grease 24 oz = 2 cartridges of 14 oz; threadlocker and lacquer 1 bottle each.
   - The work **agrees**
4. Exactly five shortages: 4210-126 magnet short 3 (12 vs 9 available, PO 88213 due 10/16); 4210-114 gasket short 8 (12 vs 4, WO-60377 due 10/15); 210-0562 ring short 3 (14 vs 11, PO 88164 due 10/13; run of 12 not covered); 310-0625 wedge washer short 4 (14 vs 10, PO 88307 due 10/20; run not covered); 300-2524 screw short 2 (106 vs 104, PO 88341 due 11/02; bare run of 96 is covered). Motor 4210-121 is exactly covered, 12 of 12.
   - The work **agrees**
5. Shaft order forced by Section A-A and Details C and D: bearing 25 and ring 28 on shaft, end plate 2 over bearing, ring 29 inside the plate before gear 4 goes on (the gear blocks access), then key 31, gear 4 with long hub toward spacer, spacer 7, bearing 24, ring 27. Wave washer 26 is in the housing bore before the shaft goes in. Output pinion 6 with key 32 and ring 30 goes on only after the shaft is through the housing, because it will not pass the bore.
   - The work **agrees**
6. Brake and lead order: magnet 19 screws (item 38) threadlocked, torqued and striped before heater 21 covers them; shims, key, armature hub 20, then washer 42, wedge pair 41, screw 40; air gap .015-.020 at 3 places (HP-2) before the brake cover; leads through grommets 48 before ring terminals are crimped, marker sleeves on before terminals. Motor backlash .004-.008 at 3 positions (HP-1) before greasing (2 oz) and inspection cover; grease before first motor run; terminal cover after final test (HP-3).
   - The work **agrees**
7. Torques: item 34 66 in-lb, item 35 135, item 38 24, items 46 and 47 14 (all tapped in aluminum, crosswise in two passes for patterns of 4 or more); item 39 set screw 78; item 40 130 per ECO; heater clamp 12; binding post nuts 35. Split uses balance: item 46 = 4 inspection cover + 4 brake cover + 4 terminal cover + 2 clamps = 14; item 31 = gear, motor pinion, brake hub = 3; item 48 = 1 brake cover + 2 housing = 3.
   - The work **agrees**
8. Final test limits for -04, in order: 10 megohm min at 500 VDC with posts 1-6 jumpered; coil 96 ohm +/-5% (91.2-100.8) with one D1 lead lifted; heater 19.2 ohm +/-10% (17.3-21.1) with thermostat chilled below 45 F; then 24.0 VDC, motor no-load 1.8 A max, item 6 CW at 330-380 rpm, brake holds 60 in-lb min, releases free. Crimp pull tests: 12 AWG 70 lb, 16 AWG 30 lb, 18 AWG 20 lb. D1 band to post 3.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
