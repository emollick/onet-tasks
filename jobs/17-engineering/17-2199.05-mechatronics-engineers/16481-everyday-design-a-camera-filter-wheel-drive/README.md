# Design a camera filter wheel drive

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › everyday assignment for O\*NET task 16481

> **O\*NET task:** Design mechatronics components for computer-controlled products, such as cameras, video recorders, automobiles, or airplanes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Design the motor, gear, sensing and motion settings that turn a five-position filter wheel in a wildfire-watch camera, with firmware settings and an order list. |
|:---|:---|
| Employer (invented) | Vista Arroyo Imaging, Los Angeles, CA |
| To hand over | Excel design workbook with firmware settings and parts list |
| Time a person needs from scratch | **24 hours** (three estimates: 22, 24, 24) |
| Left for a person after the AI | **25 minutes**, so 98.3% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 25 minutes, 25 minutes, 25 minutes) |
| Mistakes that matter | **1**, and 3 harmless slips |
| The AI worked for | 26 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **#va640-filter-wheel** · Tuesday, April 14, 2026
>
> **Judy Papadakis** 9:12 AM  
> Morning Silvia! The VA-640 filter wheel is released, and it's ready for you to design the drive that turns it. Could you take that on? Motor, pinion, sensors, magnets and the motion settings, all from the approved parts list.
>
> **Judy Papadakis** 9:14 AM  
> One Excel workbook (.xlsx) is perfect, with live formulas so Carl and I can follow the numbers. Please put the chosen design up front, checked line by line against R1 to R13, and the calculations behind it. I'd also like to see why you picked that motor and tooth count over the others.
>
> **Tyler Evans** 9:21 AM  
> Hi Silvia! Could I get a tab I can code from? Coil current, speed and acceleration in microstep units, the signed steps for every from/to pair (plus = wheel clockwise from the lens side), and the homing sequence. I also need the J7 wiring, so the plus direction comes out right.
>
> **Donna Hawkins** 9:26 AM  
> And a parts list for me please 🙂 We're building 25 pilot cameras plus 2 spare drives. Part numbers, quantities to order (magnets come in packs), prices and lead times. I'd love to place the order Friday afternoon.
>
> **Judy Papadakis** 9:31 AM  
> So Friday noon would be great. Tunde's fixture needs the gear center distance from you as well, so please make that easy to spot. Jason's friction runs finished last week and are in the folder with everything else. Thank you so much, I'm really looking forward to seeing this wheel move!
>
> Files:
> - 640-2210_filter_drive_requirements_revB.docx
> - 640-2200_wheel_and_drive_space_revC.pdf
> - 640-2201_mass_properties.txt
> - 640-2230_filter_set.xlsx
> - FT-0412_wheel_friction_log.csv
> - KSM-26_stepper_catalog_p14-16.pdf
> - approved_parts_filter_drive.xlsx

Files that came with it ([all of them as text](inputs-as-text.md)):

- [640-2200\_wheel\_and\_drive\_space\_revC.pdf](inputs/640-2200_wheel_and_drive_space_revC.pdf) · PDF, 48 KB
- [640-2201\_mass\_properties.txt](inputs/640-2201_mass_properties.txt) · text, 1 KB
- [640-2210\_filter\_drive\_requirements\_revB.docx](inputs/640-2210_filter_drive_requirements_revB.docx) · Word document, 40 KB
- [640-2230\_filter\_set.xlsx](inputs/640-2230_filter_set.xlsx) · Excel workbook, 6 KB
- [FT-0412\_wheel\_friction\_log.csv](inputs/FT-0412_wheel_friction_log.csv) · CSV table, 3 KB
- [KSM-26\_stepper\_catalog\_p14-16.pdf](inputs/KSM-26_stepper_catalog_p14-16.pdf) · PDF, 154 KB
- [approved\_parts\_filter\_drive.xlsx](inputs/approved_parts_filter_drive.xlsx) · Excel workbook, 14 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [VA-640\_filter\_wheel\_drive\_design.xlsx](output/VA-640_filter_wheel_drive_design.xlsx) · Excel workbook, 195 KB

<a href="preview/1.webp"><img src="preview/1.webp" alt="The first page" width="420"></a>

Covering note. The graders had it too.

> I've built the filter wheel drive workbook, and the chosen design passes all 13 requirements on paper. Before the build, someone needs to check the opening in the mount plate (question 1 below).
>
> **Tunde's fixture: set the gear center distance to 50.05 mm ±0.03.**
>
> | Item | Choice |
> |---|---|
> | Motor | H20-33-060, 0.60 A rms |
> | Pinion | DS-050-20-A, 20-tooth acetal, 9:1 |
> | Sensors and magnets | 2× HS-21U, 6× NM-3020-42 |
> | Motion | 54,000 microsteps/s and 540,000 microsteps/s² |
>
> **Judy, Carl**
> - **Motor:** This is the only approved motor that fits the space, has the torque at speed and holds the wheel unpowered.
> - **Tooth count:** 16, 20 and 24 teeth all pass the limits. I chose 20 because homing is less certain with 16, and 24 leaves almost no reserve on hold and centering.
> - **Tightest results:**
>
> | Check | Result | Limit |
> |---|---|---|
> | Change time | 0.393 s | 0.40 s |
> | Centering | 0.229 mm | 0.25 mm |
> | Torque margin | 2.87 | at least 2.0 |
> | Unpowered hold margin | 1.86 | at least 1.5 |
>
> - **Friction:** I left out run 46, which Jason's log marks void for frost.
> - **Pinion wear:** The files have no wear data for dry acetal. The tooth load is light, but I'd run one spare drive as a life test.
>
> **Tyler**
> - **Direction:** Wire J7 straight through: black 1, green 2, red 3, blue 4. POS 1 to POS 2 is **minus** 5,760.
> - **First-power test:** From POS 1, +5,760 must bring POS 5 to the axis.
>
> **Donna**
> - **Order:** For 27 drives, the three outside orders come to \$1,081.61. With the in-house boards and shop screws the total is \$1,209.05, or \$44.47 per drive.
> - **Magnets:** Order four packs, because three packs fall 12 short.
> - **Timing:** Everything is in stock with a lead time of one week or less.
>
> **Questions**
> 1. Judy, is the motor opening in plate 640-2203 larger than Ø16 mm? The motor has a Ø16 × 1.5 mm raised boss, but 640-2200 shows an undimensioned opening of only about 5 × 9 mm. If it's cut that way, the motor can't sit flush. All the approved 20 mm motors have this boss, so Donna can still order.
> 2. Tyler, can firmware store a second homing number per camera, the rotor phase (0 to 3)? The requirements allow only one. Without it, some cameras could home one full step off (0.098 mm), which breaks the centering limit.
>
> The first tab also lists smaller build checks, such as motor screw length and lead routing.
>
> Files are in output/:
> - VA-640_filter_wheel_drive_design.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 25 minutes | 1 | 3 |
| Without it | 40 minutes | 2 | 0 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The chosen parts, settings, wiring, moves and order quantities agree with the source files and meet every requirement. The two known faults affect only future what-if changes and a guidance range, not the issued design or the order.
- **Nothing** (the middle answer). The issued design meets all thirteen requirements, and the order, fixture distance, wiring and move table are right. The two faults touch only later what-if changes and a rough guide figure; each camera's offset is set by eye anyway.
- **Nothing**. The chosen parts, gear spacing, motor settings, wiring and order quantities agree with the source files and meet all 13 requirements. The two known faults don't change the design, the order or the code, and real build questions are flagged.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **30 minutes**
  - Add pass/fail tests to the front sheet for gears staying free when hot and for the sensor working on 3.3 V, then try bad values to confirm they fail. (20 minutes)
  - Add the magnet and sensor board position tolerances to the lowest and highest offset calculations, then change the firmware tab's expected range to about 20 to 30 steps. (10 minutes)
- **40 minutes** (counts)
  - Add front-sheet checks that the gears keep free play, including when hot, and that the sensor accepts 3.3 V within the current limit, then test with bad choices. (25 minutes)
  - Add the magnet and sensor board position tolerances to the lowest and highest offset calculations, then change the firmware tab's expected range to about 20 to 30 steps. (15 minutes)
- **40 minutes**
  - Add two pass/fail checks on the front sheet, gear play above zero when hot and sensor minimum voltage within 3.3 V, include them in the overall verdict, and test with bad choices. (25 minutes)
  - Add the magnet and sensor board position tolerances to the calculated lowest and highest home offset, then change the firmware tab's expected range to about 20 to 30 steps. (15 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The front sheet says every check follows when a choice is changed, but none tests for jammed gears or sensor supply voltage. A wrong gear spacing or a 4.5 V sensor on the 3.3 V supply still shows "All 13 requirements pass". The issued design is unaffected. *(does not work)*
2. The firmware tab tells the builder to expect a home offset of 22 to 28 steps. That leaves out magnet and sensor board position tolerances; with them the range is about 20 to 30, so a good camera could look faulty. *(fact or figure)*

The verdict: The motor, gear, sensors, signed moves, wiring and order list are right and meet all 13 requirements. Two weak spots: the pass/fail summary misses jammed gears or an unsuitable sensor if choices change, and the expected home offset range is too narrow.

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
| What it does best | It picks a sound, orderable design, proves every requirement with live calculations, and gives firmware, purchasing and the fixture exactly what each needs. | It picks a motor, pinion, sensor and magnet set that meets all 13 requirements, with traceable live calculations and correct turning direction and wiring. | A correct, fully checked drive design, with fixture distance, firmware settings, wiring direction and order list each ready for the person who needs them. |
| What holds it back | The front sheet promises every check follows a changed choice, yet a jammed gear spacing or wrong-voltage sensor would still show all passing. | The front sheet overstates its live checking: a jamming gear spacing or wrong-voltage sensor would still show as passing. | It claims every check follows a changed choice, yet gear jamming and sensor voltage go untested, and the expected home offset range is too narrow. |
| Why this grade | The motor, gear, wiring directions, order quantities and margins hold up, and it flags real build risks most would miss. The two faults affect later changes and a setup hint, not the design being ordered. | The design is sound, the order is right, and firmware gets usable moves, wiring and homing. It also flags real build problems others would miss. The two confirmed faults affect later edits and one setup hint, not the issued design. | The issued design meets all thirteen requirements and can be ordered, coded and built from. It also flags real build risks most engineers would miss. The two faults affect later changes and a setup hint, not the design. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The chosen parts, gear distance, motor settings, wiring and order quantities are sound and meet every requirement. The known slips sit in side notes and change no decision. The plate opening question is clearly flagged.
- **Nothing** (the middle answer). The chosen motor, gear spacing, step directions, wiring and order quantities are right and meet every requirement. The known slips are in side notes and unused what-if checks, and change nothing anyone will buy, build or code.
- **Nothing**. The chosen parts, order quantities, gear spacing, wiring and motion settings are right and meet every requirement. The faults are in side notes and what-if checks, and do not change what gets ordered, coded or built.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **25 minutes**. Add two pass/fail lines to the first tab, for gear clearance (including when hot) and sensor supply voltage, include them in the overall verdict, and test with bad choices.
- **25 minutes** (counts). Add pass/fail lines on the first tab for gear clearance, cold and hot, and for sensor voltage, include them in the overall verdict, then test with bad choices.
- **25 minutes**. Add pass/fail checks for free gear play, including when hot, and for the sensor's minimum voltage against 3.3 V; include both in the overall verdict, then test with bad choices.

### Confirmed mistakes

Mistakes that matter:

1. The first tab says to change any choice and every check follows. Yet gears set too close to turn, or a sensor that cannot run on the 3.3 V supply, still show "All 13 requirements pass". Checks for gear clearance and sensor voltage are missing. *(does not work)*

Slips that would do no harm:

1. The firmware tab tells the builder to expect a home offset of 22 to 28 steps. That ignores magnet and sensor board position tolerances counted elsewhere in the workbook. The range should be about 20 to 30, so a good camera could look wrong. *(fact or figure)*
2. The message to the buyer gives the \$1,209.05 order total as \$44.47 per drive. Divided by 27 drives it is \$44.78; \$44.47 counts only the magnets used, not the whole packs bought. Both are under the \$55 limit. *(fact or figure)*
3. A note under the torque table says the catalog gives no curve below 278 steps per second. At the 10.8 V supply the curve starts at 225. The voltage correction was turned upside down in the note only; the calculations are right. *(fact or figure)*

The verdict: The design is sound: the motor, gear, wiring directions, move table and order quantities are right, and it flags a real plate-opening risk. Its live pass/fail table cannot be trusted if someone changes the parts, and a few minor figures are off.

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
| What it does best | It picks a drive that works, gets the turning direction and order right, and spots a possible clash between motor and mounting plate. | Delivers a correct, fully traced design and spots real build risks, such as the undimensioned plate opening and homing landing one step off. | It picks a sound drive, proves it against every requirement, and gives firmware, purchasing and the fixture builder exactly what each needs. |
| What holds it back | The "every check follows" claim is untrue: changing to a too-tight gear spacing or a wrong-voltage sensor still shows all requirements passing. | The pass/fail page claims to recheck any changed choice, but gear clearance and sensor voltage are never tested, so a bad swap still shows a pass. | The first tab promises every check follows a changed choice, but gear clearance and sensor voltage are never tested, so bad changes still show a pass. |
| Why this grade | The design as issued is sound, and each reader gets what they asked for. It also raises build problems most engineers would miss. The missing automatic checks matter only if someone later changes the choices. | The chosen parts, motion settings, wiring direction and order quantities hold up, and each colleague gets a usable tab. The missing checks only matter if someone later changes the design. Most professionals would miss the homing and plate-opening risks. | The chosen design, wiring direction and order are right and ready to use. It also caught a plate opening problem and a homing risk many would miss. The missing live checks matter only if someone changes the design. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Inertia, unbalance, friction (run 46 void), R3 margin, R4 hold, R5/R6 sums, rail power, energy and life recomputed independently: match the workbook
- Motor, pinion, sensor, magnet, hardware, filter and mass data compared with inputs/: match. All 73 friction runs compared by script: no differences
- H20-28-050 ramp time optimised with 16, 20 and 24 teeth: best R3 margin 1.78 to 1.84, so ruling it out is right
- Direction traced (A leading B, shaft end view, motor on lens side, one mesh): straight-through J7 gives plus = wheel clockwise. All 20 signed moves are right
- Homing sequence traced, including the c\_edge, K and P formula and the time sum of 1.71 s: holds up
- Parts list: quantities, magnet packs, order total \$1,209.05, outside orders \$1,081.61 and R12 cost \$44.47 all check
- Design tab blue cells changed one at a time and recalculated in LibreOffice: several invalid choices still show 'All 13 requirements pass'
- Message figures compared with the workbook: the per-drive figure does not follow from the order total
- Page images viewed for the Design, Firmware and Parts list tabs and parts of Why this choice and Calculations: readable, no overlaps

Inspector 2:

- Reworked inertia, unbalance, friction, torque margin, hold, centering, repeatability, rail power and life from the input files: all match (2.87, 1.86, 0.229 mm, 0.080 mm, 0.423 A, 458 h)
- Recalculated the whole workbook in LibreOffice: no differences from the stored values and no errors
- Traced direction from the catalog lead note, motor side and gear mesh: straight-through J7 wiring gives plus = wheel clockwise, and POS 1 to POS 2 = -5,760 is right. All 20 from/to pairs are right
- Walked through the homing sequence, the target formula, the 12,345 example and the 1.71 s time: correct
- Checked motors, pinions, sensors, magnets and hardware against the approved list and catalog: typed values match
- Checked order quantities, pack rounding, vendor totals and dates: \$1,081.61 and \$1,209.05 are right. The per-drive figure in the message does not follow from the total
- Re-ran the H20-28-050 ramp sweep independently: best R3 margin is about 1.84, so the rejection is right
- Changed the blue choice cells on the Design tab and recalculated: impossible gear settings and a 4.5 V sensor still show 'All 13 requirements pass'
- Looked at the page images of the Design, Firmware, Parts list and main calculation pages, the torque chart and the wheel sketch: readable and consistent with the text

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. Motor is H20-33-060. From the catalog, H20-28-050 reaches a torque margin of only about 1.8 (2.0 needed), H20-33-020 only about 1.0, H20-42-080 is 42 mm long and H28-32-067 is 28.2 mm square (space is 23 mm square by 35 mm), the KS motors fail unpowered hold or centering, and the PG5 version is 54.5 mm long and has a 5 week lead.
   - The work **agrees**
2. Pinion is the acetal 20 tooth DS-050-20-A (ratio 180/20 = 9:1, 360 whole full steps per 72 degree index). Acetal 16, 24 and 25 tooth also meet every limit and are acceptable if justified (450, 300 and 288 steps). 22 and 28 teeth give fractional steps and fail centering (about 0.29 and 0.32 mm). Acetal 18 tooth has a 7 week lead. Brass and 303 need oil or grease, which R10 forbids.
   - The work **agrees**
3. Loaded wheel inertia is about 85,000 g.mm2 (bare wheel 63,094, plus filters at R28 about 21,010, plus magnets about 860). Unbalance is about 143 g.mm with magnets, or 147 without, which is about 1.40 to 1.44 mN.m at 1 g.
   - The work **agrees**
4. Worst-case move is 144 degrees in 0.320 s (0.40 less 0.010, 0.040 and 0.030). With the 20 tooth pinion and equal thirds for acceleration, cruise and deceleration: 720 full steps, peak 3,375 full steps/s (54,000 microsteps/s), acceleration about 31,640 full steps/s2 (506,250 microsteps/s2). Other profiles that meet 0.320 s, 4,500 steps/s and the margin are fine.
   - The work **agrees**
5. Torque margin for that move is about 3.0: required motor torque about 2.6 mN.m at -20 C (friction 7.92 mN.m, run 55; void run 46 excluded), available about 7.7 mN.m read from the 12 V table at 3,375 x 12/10.8 = 3,750 steps/s.
   - The work **agrees**
6. Unpowered hold margin with 20 teeth is about 1.9: 1.8 mN.m minimum detent x 9 = 16.2 mN.m against 6 g x about 1.40 = 8.4 mN.m. Required 1.5.
   - The work **agrees**
7. Nominal gear center distance is 50.00 mm for 20 teeth, plus a small stated clearance. With 50.05 set, maximum backlash is about 0.176 mm at the pitch line, centering is about 0.23 mm (limit 0.25) and repeatability about 0.08 mm (limit 0.10). Rail current is about 0.42 A and energy about 1.8 J per change.
   - The work **agrees**
8. Sensing uses two HS-21U unipolar Hall switches and six NM-3020-42 magnets. Signed moves with plus = wheel clockwise from the lens side: POS 1 to 2 = -360 full steps (-5,760 microsteps), 1 to 3 = -720, 1 to 4 = +720, 1 to 5 = +360, and the same pattern from every position. Straight wiring (black, green, red, blue to J7 pins 1 to 4) gives this sign. Order for 27 drives includes 27 motors, 27 pinions, 54 sensors, 4 magnet packs (162 needed) and 216 contacts. Parts cost is about 44.47 USD per drive (limit 55) and the order totals about 1,209 USD.
   - The work **agrees**

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
