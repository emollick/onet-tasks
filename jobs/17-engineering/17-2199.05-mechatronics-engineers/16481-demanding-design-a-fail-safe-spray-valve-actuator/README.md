# Design a fail-safe spray valve actuator

[All jobs](../../../README.md) › [Engineering](../../README.md) › [Mechatronics Engineers](../README.md) › demanding assignment for O\*NET task 16481

> **O\*NET task:** Design mechatronics components for computer-controlled products, such as cameras, video recorders, automobiles, or airplanes.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | Choose and size the motor, gearing, spring, sensor, drive and power-loss circuit for a computer-controlled spray valve on a crop-spraying airplane. |
|:---|:---|
| Employer (invented) | Mermentau Aero Controls, LLC, Lafayette, LA |
| To hand over | Excel sizing workbook and design memo of up to five pages with wiring diagram |
| Time a person needs from scratch | **38 hours** (three estimates: 36, 38, 42) |
| Left for a person after the AI | **2 hours 5 minutes**, so 94.5% of a person's time is saved (three judges: 1 hour 40 minutes, 2 hours 5 minutes, 2 hours 28 minutes) |
| Mistakes that matter | **4**, and 4 harmless slips |
| The AI worked for | 22 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **MEMO**
>
> **From:** Gloria Howard  
> **To:** Mechatronics engineering  
> **Date:** Tuesday, November 17, 2026  
> **Re:** FV-3 actuator, need the drive train pinned down this week
>
> I have ten minutes between Crowley and the bank, so this is short.
>
> The FV-3 valve body is done. What it doesn't have is an actuator. I need you to design the drive train for it: motor, gearhead, return spring and how far it's wound, position feedback, drive, and the circuit that shuts the valve when the power goes away. Pick from the parts Isabella has quoted. Nothing custom, no time for it.
>
> Requirements are in rev C. Abigail's bench runs on the valve are done, Lucas went and looked at the airplane, and Donald Perry sent us a full day off his recorder so you can see how the valve really gets used. All of it is in the folder.
>
> What I need back:
>
> 1. **An Excel workbook (.xlsx)** with the sizing. Live formulas where you can. Where you ran a simulation, put the results in and say how you did it. I want to be able to change a number in January and see what moves. Show the combinations you turned down and why.
>
> 2. **A design memo, Word or PDF, five pages or less.** What we're buying and why, where we land against each requirement with the number, the wiring for the drive and the power-loss circuit as a diagram Lucas can build from, and the drive settings he should load. Include whatever you want Abigail to prove on the bench before this goes on an airplane.
>
> Isabella places the order Friday the 20th off your part numbers, for two actuators. Everything has to be on our dock by January 8. Put the order list in the workbook with prices.
>
> If we can't give Donald something he asked for, don't bury it. Tell me what we can do instead and write me a short paragraph I can send him as is. He's a pilot, not an engineer.
>
> I'm in Baton Rouge Wednesday and Thursday and won't be picking up. If something's missing, make the call, write down what you assumed and keep going.
>
> Gloria

Files that came with it ([all of them as text](inputs-as-text.md)):

- [FV-3\_bench\_runs\_Oct2026.xlsx](inputs/FV-3_bench_runs_Oct2026.xlsx) · Excel workbook, 32 KB
- [FV3-REQ\_revC\_requirements.docx](inputs/FV3-REQ_revC_requirements.docx) · Word document, 38 KB
- [Install\_notes\_N417TP\_LHuang.txt](inputs/Install_notes_N417TP_LHuang.txt) · text, 1 KB
- [KDC\_motors\_gearheads\_cat26-1.pdf](inputs/KDC_motors_gearheads_cat26-1.pdf) · PDF, 56 KB
- [N417TP\_pump\_and\_boom\_data.pdf](inputs/N417TP_pump_and_boom_data.pdf) · PDF, 3 KB
- [Parts\_quotes\_2026-11-16.xlsx](inputs/Parts_quotes_2026-11-16.xlsx) · Excel workbook, 7 KB
- [Perry\_email\_2026-11-06.eml](inputs/Perry_email_2026-11-06.eml) · email, 2 KB
- [TPF\_N417TP\_log\_2026-08-19.csv](inputs/TPF_N417TP_log_2026-08-19.csv) · CSV table, 694 KB
- [TPF\_day\_sheet\_2026-08-19.docx](inputs/TPF_day_sheet_2026-08-19.docx) · Word document, 37 KB
- [Vendor\_extracts\_springs\_drives\_electrical.pdf](inputs/Vendor_extracts_springs_drives_electrical.pdf) · PDF, 7 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [FV-3\_actuator\_design\_memo.docx](output/FV-3_actuator_design_memo.docx) · Word document, 249 KB
- [FV-3\_actuator\_sizing.xlsx](output/FV-3_actuator_sizing.xlsx) · Excel workbook, 1.8 MB

FV-3\_actuator\_design\_memo.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="FV-3_actuator_design_memo.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="FV-3_actuator_design_memo.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Gloria,
>
> The sizing workbook and a four-page design memo are done. Isabella can place Friday's order from the Order sheet: **\$2,111.00** for two actuators. The last parts arrive about December 28. Parts for one actuator come to \$917.50.
>
> **The design meets every requirement except R4, the 0.15 s opening.** Full open takes 0.21 s on a 22 V battery and 0.17 s on a normal bus. The motors and gearing that could open faster either overheat holding the disc or can't break a dry seat.
>
> Donald rarely sprays wide open, though. At the angles he used on August 19, the valve is in position in 12 to 23 feet at 145 mph, even at 22 V. He asked for 30 to 35. The paragraph for him is on page 2 of the memo.
>
> **What we're buying**
> - **Motor and gearhead:** B35-24 motor with the P42-3-81 gearhead.
> - **Spring:** TS-23, wound to 165° with the valve shut.
> - **Electronics:** VMC-2420Z drive and MAH-14 encoder on the stem. The 2420B drives and 12-bit encoders on our shelf are not substitutes.
> - **Power-loss circuit:** two relays and a 3.3 Ω resistor. The spring shuts the valve in 0.87 s at worst, or about a quarter second from a normal spraying angle with the pump on.
>
> **Before Friday**
> - Isabella should confirm the vendors will hold their quantity-4 prices on two.
> - The stem coupling isn't on the quote sheet. It has to carry 22.5 N·m.
>
> **Before wiring**
> - Lucas needs to confirm two things I assumed about the flow controller:
>   - It goes straight to the last working angle when the booms come on. If it ramps up instead, Donald won't see the times above.
>   - It can drop the spray enable signal at the end of each pass.
> - Varden needs to confirm how the drive's enable input works and whether it has a fault output. If the drive faults with power still on, the valve shuts but can damage the gearhead.
>
> **Bench risk:** shutting time and spring margin both depend on gearhead drag, which the maker doesn't publish, so I estimated it. Abigail's first three tests check this. If the estimate is off, the fixes are trim resistors (on this order) or a stronger spring, three weeks out and not on this order.
>
> In January, change the yellow cells on the Inputs sheet and the results update, including the opening, closing and motor temperature simulations. The blue-grey columns are pasted results and won't move.
>
> Files are in output/:
> - FV-3_actuator_sizing.xlsx
> - FV-3_actuator_design_memo.docx

## How it was graded

### What is left for a person

Three judges said what a person still has to do before the work can be used. The middle answer counts.

- **1 hour 40 minutes**. The parts choice, order list and pilot's paragraph hold up, so Friday's order can go. But the wiring diagram would let one broken wire slam the valve and break its gearbox, so it cannot be built yet.
  - Redraw the safety wiring so a broken return or enable wire also releases the relay and brakes the valve, then correct the memo's text and fault table. (60 minutes)
  - Recalculate the hardest closing impact for a normal end of pass, correct the 15 N·m claim, and add a bench test limit that catches too hard a landing. (35 minutes)
  - Lower the drive's continuous current setting from 4.5 A to 4.15 A or less, so it does not exceed the motor's rating. (5 minutes)
- **2 hours 5 minutes** (counts). The parts choice, prices and order hold up, and the missed opening time is stated openly. But the wiring diagram wrongly promises a safe shutdown if certain wires break, and building from it could wreck the gearhead.
  - Redraw the power-loss circuit so a broken return or enable wire also releases the braking relay, then correct the diagram, failure table and wiring notes. (60 minutes)
  - Recalculate the hardest landing for a normal end of pass, correct the memo and workbook figures, and add a bench check that the valve doesn't shut too fast. (40 minutes)
  - Make the workbook's shutdown result depend on the drive chosen, so picking the rejected drive on the shelf shows a fail instead of a pass. (20 minutes)
  - Lower the drive's continuous current setting from 4.5 A to the motor's 4.15 A rating or less, and check it still covers the worst holding load. (5 minutes)
- **2 hours 28 minutes**. The parts choice, prices and order hold up, so Friday's order can go. But the wiring Lucas would build can let the valve slam and break its gearhead if one wire fails, and one motor-protection setting is too high.
  - Redesign and redraw the power-loss wiring so a broken return or enable wire also brakes the valve, then correct the text and fault table beside it. (75 minutes)
  - Rerun the normal end-of-pass closing under the harshest assumptions, correct the hardest-landing figure, reduce the braking delay if needed, and add a bench check of landing force. (45 minutes)
  - Lower the drive's continuous current setting from 4.5 A to between 4.0 and 4.15 A, so it protects the motor from overheating. (5 minutes)
  - Make the workbook's shutdown result respond to the drive selected, so picking the rejected drive shows a failure instead of a pass. (15 minutes)
  - Fix bench test 4, which asks for 75° when the drive stops at 74.5°, and correct the workbook's wrong references to test 5. (8 minutes)

### Confirmed mistakes

Mistakes that matter:

1. The memo says a break in the power return wire (W2) safely brakes the valve shut. As drawn, the relay stays energised, the braking resistor never connects, and the valve slams hard enough to break the gearhead. A break in the enable wire (W3) does the same. *(reasoning or advice)*
2. The memo tells the installer to set the drive's continuous current limit at 4.5 A. The motor is rated for 4.15 A, and that is in cool air. At 4.5 A the limit would not stop the winding overheating; it should be 4.15 A or less. *(fact or figure)*
3. The "hardest landing" of 15 N·m is not the hardest. The normal end of every pass brakes later and reaches about 17 under the same assumptions, and over the 22.5 limit if the gearhead turns freely. No bench test checks for this. *(fact or figure)*
4. Choosing the rejected VMC-2420B drive in the workbook still shows the power-loss shutdown passing at 0.87 s, while another sheet says that drive takes 5.3 s. The summary ignores the drive choice, so a later change could look safe. *(does not work)*

Slips that would do no harm:

1. The workbook says bench tests 2 and 5 check gearhead drag and closing and come first. In the memo, test 5 is the 72-hour dry-out; the right tests are 2 and 3. *(fact or figure)*
2. Bench test 4 requires the valve to reach 75°, but the drive settings on the same page stop it at 74.5°. The test needs a 74.5° target or a temporarily raised limit. *(fact or figure)*
3. The brake resistor's part number and description on the order sheet are typed in. Changing the resistor value on the inputs sheet leaves the order still listing 3.3 Ω, unlike the other main parts. *(does not work)*
4. The workbook says the smaller B30 motor gives half the torque per root-watt of the chosen one. It gives about 69%. Rejecting it is still right. *(fact or figure)*

The verdict: The parts choice, sizing and order are sound, and the missed opening time is admitted plainly. But the wiring does not protect the valve if the return wire breaks, as the memo claims, and one motor current setting is too high. Fix both before building.

### How three judges graded the work

Three judges graded the work and said what it does well and badly. They stand here by their grade, and the middle one, in bold, is the grade that counts.

| | Judge 1 | Judge 2 | Judge 3 |
|---|---|---|---|
| Grade, 1 to 5 | 5 | **4** | 4 |
| Accuracy | about the same | about the same | about the same |
| Coverage | better | better | better |
| Judgment | better | better | better |
| Clarity | better | better | better |
| Finish | better | better | about the same |
| What it does best | It picks a buildable, in-budget set of parts, backs it with live simulations, and says plainly that the 0.15 s opening cannot be met. | It picks a workable, orderable set of parts, avoids the tempting shelf stock, and admits the missed opening time with live simulations behind it. | It picks a workable, orderable set of parts, proves each requirement with a number, and tells Gloria plainly that 0.15 seconds cannot be met. |
| What holds it back | The memo wrongly says a broken return or enable wire brakes the valve shut; it would slam and could break the gearhead. | It claims a broken return wire shuts the valve safely, but as drawn the brake never connects and the slam could break the gearhead. | The memo wrongly says a broken return wire brakes the valve shut; as drawn, the valve would slam and could break the gearhead. |
| Why this grade | The parts order is sound and can go out Friday, and the workbook goes deeper than most engineers would manage in a week. The wiring claim and current limit need correcting, but both can be fixed before anything is built. | Friday's order is right and the customer paragraph is ready to send. The broken-wire claim and the current limit need correcting before wiring, but both are cheap fixes that change no purchased part. | The parts order is sound and the missed opening time is handled honestly with a usable customer paragraph. The wiring claim and one current setting need correcting before the build, but neither changes what gets ordered Friday. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Read brief, requirements, email, install notes, catalogue and vendor extracts, quotes, bench runs, day sheet and log before comparing
- Catalogue, quote and bench values typed into the workbook: match the inputs
- Log: 116 boom cycles, 3.065 h above 60 mph, median flows 95.2 / 38.1 / 190.3 gpm, 27.5 V booms-on: all agree
- Hydraulic solve for job angles and water torque, done separately: agrees (22.5°, 13.3°, 35.7°)
- Own opening simulation: 0.207 s at 22 V, 0.168 s at 27.5 V, 0.161 s at 29.5 V: agrees
- Own closing simulation from 75°: 0.873 s worst, 15.1 N·m, and 94 N·m with no brake: agrees
- Own closing simulation for the spray-enable path from part-open angles: lands harder than the stated 15 N·m
- Own thermal run through the log: 100.7 °C peak, 124 °C at 66:1: agrees
- R5 margin, R7 ratio, R8 currents, R10 resolution, spring fatigue, mass and length: all recalculated and agree
- Order total \$2,111.00, \$917.50 per actuator and lead times against Jan 8: correct
- Traced the wiring diagram for each failure in the memo's table: breaker, W1, W5 and enable behave as stated; W2 does not
- Cross-checked drive settings and bench tests between memo and workbook: two mismatches

Inspector 2:

- Traced the wiring diagram one broken wire at a time. W1 or W5 open: K1 drops out, as claimed. W2 open: K1 stays energised, contrary to the memo. W3 open in the keel run: the drive loses enable but K1 stays in.
- Wrote my own opening simulation: 0.206 / 0.168 / 0.161 s at 22 / 27.5 / 29.5 V. This agrees with the memo.
- Wrote my own closing simulation: 0.873 s worst case, 15.1 N·m hardest landing, 94 N·m with no resistor, 5.3 s with the motor shorted. This agrees with the memo.
- Ran a two-node thermal model on the 1 Hz log: peaks of 92.9 / 100.7 / 97.5 °C for jobs 1 / 2 / 3. Also 124 °C for 66:1, 115 °C for 66:1 at 150° wind, and 174 °C for 53:1. All agree.
- Checked the log: 116 cycles, 3.065 h above 60 mph, median flows of 95.2 / 38.1 / 190.3 gpm, 27.5 V median with booms on. All agree.
- Checked the catalog, spring, quote and bench figures copied into the workbook against inputs/. No copying errors found.
- Checked the R5, R7, R8, R10, R11 and R12 arithmetic and the working angles. Correct.
- Checked the order list: \$2,111.00 total, \$917.50 per actuator, minimum order of 10 springs, lead times and the Dec 25/28 arrival. Correct.
- Recalculated the workbook with changed inputs (gearhead, spring, wind, resistor, drive, encoder, efficiency, voltage). The simulations update. The drive choice does not reach R6, and the resistor line on the order does not update.
- Checked the drive settings against the motor and gearhead ratings. Peak current and speed are fine. The continuous current is above the motor rating.
- Looked at the memo page images. Four pages, readable, nothing overlapping.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. RECOMMENDED DESIGN. Motor B35-24; gearhead P42-3-81 (81:1); spring TS-23 wound 165°; stem sensor MAH-14; drive VMC-2420Z; relay RL-15C; resistor WR25 of 3.3 or 4.7 Ω. Length 71 + 70 = 141 mm (limit 150). Mass 340 + 460 + 125 + 45 = 970 g (limit 1,150). Parts about \$887 each (189 + 214 + 38 + 96 + 310 + 31 + 8.50); goal \$1,100. For two: about \$1,773 at unit prices, or about \$2,077 with the 10-piece spring minimum. Longest lead is the gearhead at 5 weeks.
   - The work **agrees**
2. WATER TORQUE. At each angle find the flow where pump pressure equals (Q/Cv valve)² + (Q/150)² + (Q/K boom)², with K = 62, 118 or 210 divided by √40. Water torque = bench torque at 10 psi, averaged between opening and closing pulls, × valve pressure drop / 10 × liquid weight ratio (10.68/8.34 = 1.28). A centrifugal pump makes constant head, so its pressure rises with liquid weight and flow does not change. High-volume job: 1.8 N·m at 10°, 3.5 at 20°, 3.8 at 25°, 3.6 at 30°, 2.5 at 40°, 1.65 at 50°, 0.65 at 75°. On water the peak is 2.95. Flow with boom set C is 190 gpm near 36°, 217 at 50° and 224 at 75°.
   - The work **agrees**
3. WORKING POINTS (flow = rate × 145 mph × 65 ft / 495, the same as in the log). Job 1: 95 gpm, 22.5°, spring 4.9 + water 2.05 = 6.9 N·m. Job 2: 38 gpm, 13.3°, 4.6 + 1.5 = 6.1. Job 3: 190 gpm, 35.7°, 5.2 + 3.0 = 8.2. Cold motor current at 81:1 is 2.9, 2.6 and 3.5 A.
   - The work **agrees**
4. MOTOR HEAT. Motor torque = stem torque / ratio with no friction credit; current = torque / torque constant; heat = current² × resistance, with resistance up about 0.39 % per °C and magnet strength down about 0.1 % per °C. A two-stage thermal model (22 s and 760 s) over the log with 65 °C air gives peak winding of about 172 °C at 53:1, 123 at 66:1, 100 at 81:1 and 87 at 100:1, all in Job 2. The three B35 windings are nearly alike. Steady calculation on the worst 760 s average gives about 145 at 66:1 and 109 at 81:1. Whole-day average (stem torque 3.45 N·m RMS) gives 88 at 66:1 and is wrong. A fully steady hold at Job 2 torque gives roughly 115 to 125 at 81:1; that is over-cautious because the hopper empties in 13 minutes. Such a worker should still reach 81:1, as 100:1 takes 12 weeks.
   - The work **agrees**
5. SPRING. Wet seating 25.7 lbf·in (2.90 N·m); mid-travel friction 8 lbf·in. Gearmotor drag at the stem = 81 × 0.0292 × 0.13 / 0.61 = 0.50 N·m. TS-23 at 165° gives 37.95 lbf·in (4.29 N·m) closed and 55.2 (6.24) at 75°. Margin is (4.29 - 0.50)/2.90 = 1.31, or 4.29/3.40 = 1.26 if drag is counted as load; both pass. At 150° it is 1.17 or 1.15 and fails, though it looks like 1.34 if drag is forgotten. Use: 114 openings on the day over 3.1 airborne hours (or 5.0 recorder hours) gives about 137,000 to 223,000 over 6,000 h, so the 1,000,000-cycle column applies: TS-23 58 (pass), TS-14 39 against 48.3 needed (fail). TS-34 at 120° passes but raises the motor to about 107 °C. TS-23 at 180° reaches 58.65 at 75° and fails unless travel is limited.
   - The work **agrees**
6. CURRENT LIMIT. Break-loose 4.29 + 1.15 × 13.6 = 19.9 N·m, needing 19.9/(81 × 0.72 × 0.0292) + 0.13 = 11.8 A. Gearhead limit 22.5 N·m corresponds to 13.3 A. Set about 12.5 A. Supply current at stall is only about 5 A (heat in the winding divided by 22 V). During the move it can touch about 12 A for well under 0.2 s, which a 7.5 A thermal breaker ignores. Holding draws well under 1 A from the supply. VMC-1510Z peaks at 10 A, too little for B35-24 but enough for B35-36.
   - The work **agrees**
7. OPENING at 22 V, hot motor, 12.5 A, harness 36 ft round trip of 16 AWG plus connectors (0.16 Ω), water torque included, near-ideal motion: 0.20 s to 75°, 0.14 s to 50°, 0.11 s to 36°. At 27.5 V: 0.16 s to 75°, 0.09 s to 36°. Smoother motion profiles add 10 to 30 %. At 145 mph (213 ft/s), 0.11 s is about 23 ft and 0.15 s is 32 ft. The earlier 0.25 s full-opening figure (revision B) is met. With B35-36 at 81:1: 0.32 s to 75° and 0.16 s to 36°; B35-48: 0.43 and 0.22 s. At 66:1, B35-24 gives 0.18 s and still misses 0.15 s; 43:1 could just reach it but the motor would burn out and 20 A would not break the disc loose.
   - The work **agrees**
8. POWER LOSS, B35-24 at 81:1, from 75°. First figure: pump off (slowest). Second: pump on with fertilizer (hardest hit). Shorted: 5.5 s / 2.4 s. 2.2 Ω: 1.17 s / 0.61 s, 5 N·m. 3.3 Ω: 0.84 s / 0.46 s, 11 N·m. 4.7 Ω: 0.62 s / 0.36 s, 20 N·m. 6.8 Ω: 0.46 s / 0.30 s, 31 N·m. 10 Ω: 0.36 s / 0.26 s, 44 N·m. Open: 0.21 s / 0.19 s, 70 and 87 N·m. Cold grease adds about 15 % to the pump-off time (3.3 Ω: 0.96 s). Shock = √(2 × rotor energy × gearhead stiffness), stiffness 14 N·m/° = 802 N·m/rad, rotor plus gear inertia 70 g·cm². 3.3 Ω is gentler; 4.7 Ω is quicker but has thin shock margin. Either is right if reasoned.
   - The work **agrees**
9. CIRCUIT. Relay common to one motor lead, normally-open contact to the drive, normally-closed contact to the resistor, other end of the resistor to the second motor lead. Coil held in by the 28 V spray enable (70 mA of the 250 mA available), so breaker trip, supply loss and controller watchdog all drop it. VMC-2420Z is preferred because it goes open-circuit and blocks reverse current. VMC-2420B is acceptable only if the relay fully disconnects it from the motor; give full credit then.
   - The work **differs, and the work is right**: Same contacts; second relay makes K1 need both bus power and enable. Its broken-return claim is a separate error.
10. OTHER ACCEPTABLE CHOICES. Any clear, reasoned variation that keeps closing, spring margin and winding temperature inside limits. Extra credit is not available, but good memos may also mention that holding a brushed motor still concentrates heat under the brushes and is worth a bench soak test. If a worker uses another spring or winding, check the numbers against that choice, using the alternates given in the criteria.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- Water torque depends on the whole system. The bench torque was taken at a constant 10 psi, but pressure across the valve falls as it opens (bench 'flow' sheet, pump and boom PDF). Solve pump, plumbing, valve and boom together and scale by liquid weight from the day sheet. Peak is about 3.8 N·m near 25°, not 58 N·m at 75°. Opening and closing bench torques must be averaged to strip out friction (8 lbf·in).
- The job with most torque is not the one that heats the motor most. The 10 gal/ac job empties the hopper in under 3 minutes; the 2 gal/ac job holds the valve open about 13 minutes per load. Combine log, day sheet, catalog time constants and resistance rise. The day average hides this and passes 66:1 wrongly.
- Power-loss closing has two failure modes. The spring must drive the gearhead backwards, where efficiency is lower (about 2 - 1/0.72 = 0.61). Shorted, the motor is a strong brake; open, the rotor hits the stop with 3 to 5 J. The vendor sheet says one drive shorts its outputs when unpowered; Lucas's notes say the stops are steel with no bumper. A professional fits a relay that drops a sized resistor across the motor.
- The customer's 0.15 s cannot be had with a cool motor. His email shows he really needs spray rate within 30 to 35 ft. No job runs the valve past about 36°, so the need is met though the written requirement is not. The answer is to say so and propose rewording, not to choose hotter gearing.
- The dry break-out (120.4 lbf·in) happens on the ground, on battery, with the pump off and no time limit (Perry's email, bench index). It sets the current limit, not the opening-time case. The limit also has a ceiling from the gearhead, leaving a narrow window. The 7.5 A breaker carries supply current, not motor current, and tolerates a fraction of a second above rating.
- Gear slack looks like 10 % flow error at the light job (1° at about 10 % per degree), inviting the low-backlash gearhead that arrives in 14 weeks. Spring and water torque never reverse, so the slack stays taken up. The sensor still belongs on the stem, since gear wind-up and slack are invisible from the motor, and a motor encoder would also make the motor too long (153 mm against 150).

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 9 | Water torque on the disc is worked out with pump, plumbing, valve and boom acting together. | Pressure across the valve is shown to collapse as it opens, so water torque peaks at roughly 3.3 to 4.2 N·m (about 29 to 37 lbf·in) near 20 to 30° on the high-volume job, then falls. Must include the 28 % heavier liquid fertilizer (10.68 lb/gal against 8.34). |
| c2 | 6 | Working angle and holding torque are found for each of the three jobs. | Angles near 13°, 22 to 23° and 36° (±2°) for the 2, 5 and 10 gal/ac jobs. Total spring plus water torque near 6.1, 6.9 and 8.2 N·m (±10 %) with spring TS-23 at 165°. If another spring is used, totals shift by its extra torque and should be consistent with it. |
| c3 | 10 | Motor temperature is followed through the day, and the long light-rate runs are found to be the hottest. | Uses the log with the thermal time constants, or a worst window of about 10 to 20 minutes, including resistance rise with heat. Identifies Job 2 (2 gal/ac, long runs) as hottest although Job 3 has the highest torque. Peak winding near 100 °C at 81:1 (accept 92 to 112) and above 115 °C at 66:1 (about 123, up to 150 by window method). |
| c4 | 8 | The motor and gearhead chosen are the best pair that truly fits the fixed requirements. | B35-24 motor with P42-3-81 gearhead. Reasons include: 66:1 and lower run too hot; 45, 50 and 52 mm parts break size or mass limits; 100:1 arrives after January 8; the 24 V winding is used because it is far quicker at 22 V, and 28 V on it is not a problem. |
| c5 | 8 | Return-spring wind includes the drag of turning the dead gearmotor backwards. | Motor friction through the gearhead is added as about 0.35 to 0.65 N·m at the stem, on top of 2.9 N·m (25.7 lbf·in) seating torque. Result: TS-23 wound 165° (38 lbf·in closed, 55 open), margin about 1.26 to 1.31. Life over 100,000 cycles is recognised, so the 1,000,000-cycle column is used. TS-34 at 120° earns full marks if the extra motor heat is checked; so does TS-23 at 180° if travel is limited to about 70° or less. |
| c6 | 12 | Both power-loss dangers are recognised: a shorted motor closes too slowly, a free one hits too hard. | Shows with numbers that (a) with motor leads shorted, as the VMC-2420B drive does by itself, closing takes several seconds (about 5 s, accept 3 to 8; about 2.4 s with water helping) against 1.0 s allowed; and (b) with leads open, the rotor's stored energy loads the gearhead far past 22.5 N·m at the steel stop (about 70 to 90 N·m; accept 45 to 110). |
| c7 | 8 | A resistor and fail-safe relay give controlled closing that meets both time and shock limits. | Resistor of 3.3 or 4.7 Ω across the motor (any value 3.0 to 5.0 Ω made from stock parts) for B35-24 at 81:1, switched in when relay RL-15C loses power. Closing time about 0.6 to 1.0 s with the pump off, and shock at the stop below 22.5 N·m with water helping, both stated. For B35-36 the right value is 6.8 to 10 Ω; for B35-48, 10 to 15 Ω. |
| c8 | 8 | The peak motor current setting sits between break-loose need and gearhead limit. | For B35-24 at 81:1, about 12 to 13 A: above roughly 11.8 A (19.9 N·m: spring 4.3 plus 1.15 × 13.6 dry break-out) and below roughly 13.3 A (22.5 N·m gearhead limit). Both ends shown. For B35-36: 8.0 to 9.0 A. For B35-48: 6.4 to 7.2 A. Small shifts for another spring are fine. |
| c9 | 10 | The memo openly says 0.15 s full opening cannot be met and offers what the pilot really needs. | States full 0 to 75° opening of about 0.20 s at 22 V (accept 0.18 to 0.27; about 0.16 at 27.5 V) and why: quicker gearing overheats the motor. Then shows the spray rate is reached near 36°, not 75°, in about 0.11 s (accept 0.10 to 0.15), so the pilot's 30 to 35 ft at 145 mph is met. May also limit travel near 50°, which still gives about 97 % of full flow. |
| c10 | 7 | Gear slack is handled by the spring, with position read at the stem. | Explains that spring and water always push the same way, so the gear teeth stay loaded on one side and the standard 1° gearhead is fine without the late \$598 low-backlash one. Chooses stem sensor MAH-14, with about 0.2 to 0.25 % of flow per count on the light job; notes MAH-12 gives about 0.9 % and fails 0.5 %. |
| c11 | 5 | The wiring diagram could be built from without asking questions. | Shows supply, 7.5 A breaker, drive, motor, changeover relay, resistor, stem sensor, position command and spray enable, with relay contacts marked and drawn so loss of supply connects the motor to the resistor alone, off the drive. Coil feed is shown, and loss of spray enable also shuts the valve. Legible, with part numbers. |
| c12 | 3 | The paragraph for Donald Perry can be sent unchanged. | Short, plain words, no engineering terms. Says what he will not get, what he will get in feet or seconds over the field, including on battery, and that it shuts within a second if the breaker pops. |
| c13 | 3 | The workbook recalculates and shows rejected combinations with reasons. | Changing an input such as gear ratio or spring wind changes holding torque, current window and margin by formula. A table lists at least six rejected motor, gearhead or spring choices, each with the number it fails on. |
| c14 | 3 | The order list is right for two actuators and the bench tests aim at the weak points. | Right part numbers, quantities and prices; every item arrives in 7 weeks or less; notes the springs have a minimum order of 10 (\$380 for TS-23). Bench tests include timed power-loss closing with the pump both off and on, and break-loose after a 72 h dry-out. |

Fatal mistakes:

- The valve would not close by itself on loss of power: worm gearhead, latching relay, or closing that needs a live drive.
- The power-loss state leaves the motor shorted, or freewheeling into the steel stop, with no recognition of the result.
- The gearing chosen runs the motor above 115 °C on the reference day (66:1 or lower with the B35 motors) and the memo says it passes.
- The memo tells the owner that every requirement is met, including 0.15 s for full opening.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
