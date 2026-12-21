# Build a rebuild packet for a conveyor motor

[All jobs](../../../README.md) › [Repair](../../README.md) › [Electric Motor, Power Tool, and Related Repairers](../README.md) › demanding assignment for O\*NET task 11695

> **O\*NET task:** Read service guides to find information needed to perform repairs.

> [!IMPORTANT]
> **Everything in this folder is simulated.** An AI invented the employer, the people and the records. Other AI agents did the work and graded it, and no person has checked it.

| What was asked | From service guides, bulletins and inspection readings, write the bench specification for converting a salvaged 150 HP motor to a new conveyor drive. |
|:---|:---|
| Employer (invented) | Perry Basin Shipbuilding & Drydock Co., Erie, PA |
| To hand over | Word bench packet with a one-page action sheet, and an Excel winding calculation |
| Time a person needs from scratch | **14 hours** (three estimates: 12, 14, 14) |
| Left for a person after the AI | **3 minutes**, so 99.6% of a person's time is saved (three judges: nothing, nothing, nothing; three more on the confirmed mistake: 3 minutes, 3 minutes, 4 minutes) |
| Mistakes that matter | **1**, and 1 harmless slip |
| The AI worked for | 13 minutes |

These are estimates by AI judges, who lean toward AI work. [How to read them](../../../../README.md#how-to-read-the-grades)

## The request

> **PERRY BASIN SHIPBUILDING & DRYDOCK CO. / Maintenance Work Order System**
>
> **WO:** 26-0317, task 040  
> **Entered:** Thu 12 Feb 2026, 11:38, D. Morris  
> **Assigned to:** Motor shop, lead repairer  
> **Job:** 2611, M/V Walter H. Strand, B conveyor drive motor  
> **Need by:** Mon 16 Feb, 07:00. Motor aboard Fri 27 Feb  
> **Subject:** Bench packet for the Cape Wolverton spare
>
> Between two meetings so this is quick.
>
> The 150 HP spare off the Cape Wolverton has to be rebuilt to go in as the Strand's B conveyor drive, per ECN-26-031 Rev B. Tom has it apart and measured. The shop starts on it Monday and I do not want three people each thumbing through the service guide and getting three answers.
>
> Go through the maker's guide, the bulletins and the brake manual and pull everything the benches need to fix THIS motor for THIS job:
>
> - **Tim Simpson, machining:** shaft, brackets, caps, balance
> - **Carl Ellis, winding:** strip and burn-off through varnish and leads. He needs the full rewind spec, ready to wind
> - **Nathan Nunez, assembly, brake and test:** bearings, grease, torques, brake setup, test values
>
> Put Tom's reading next to the limit wherever there is one and say what we do about it: leave it, or take it to what size. Give one number to work to, not a page reference. Still note where each one came from so it can be checked. If you worked a number out, show how.
>
> Page one is for me: what I have to decide, order or tell other people, with dates. One page. Kevin and Don both have questions sitting in the attached email, so answer those there too. Beatriz already pulled a set of bearings to match what came out, so those are on the hold shelf. Her stock list is attached. Anything not on it has to be ordered, and there is not much slack before the 27th.
>
> Send back:
>
> 1. The bench packet as a Word file (.docx), page one for me, then one section per bench that can be handed out separately
> 2. The winding calculation as an Excel file (.xlsx), live formulas, so Carl can check it before he cuts wire
>
> No need for labor hours or a parts-used sheet, that gets done on the closeout.
>
> Deepa

Files that came with it ([all of them as text](inputs-as-text.md)):

- [CH-445\_Service\_Guide\_Issue7.pdf](inputs/CH-445_Service_Guide_Issue7.pdf) · PDF, 189 KB
- [Dunmore\_870-M\_Brake\_Manual.pdf](inputs/Dunmore_870-M_Brake_Manual.pdf) · PDF, 81 KB
- [ECN-26-031\_RevB\_B\_Conveyor\_Drive.docx](inputs/ECN-26-031_RevB_B_Conveyor_Drive.docx) · Word document, 38 KB
- [IMG\_2217\_spare\_motor\_plates.png](inputs/IMG_2217_spare_motor_plates.png) · picture, 1.7 MB
- [RE\_Strand\_B\_conveyor\_cable\_and\_grease.eml](inputs/RE_Strand_B_conveyor_cable_and_grease.eml) · email, 2 KB
- [SB-09-3\_Hardware\_and\_Wave\_Spring.pdf](inputs/SB-09-3_Hardware_and_Wave_Spring.pdf) · PDF, 42 KB
- [SB-12-1\_Drive\_Duty.pdf](inputs/SB-12-1_Drive_Duty.pdf) · PDF, 43 KB
- [Stores\_Motor\_Shop\_Stock\_2026-02-11.xlsx](inputs/Stores_Motor_Shop_Stock_2026-02-11.xlsx) · Excel workbook, 9 KB
- [Strand\_Lube\_Chart\_2025.xlsx](inputs/Strand_Lube_Chart_2025.xlsx) · Excel workbook, 6 KB
- [WO\_26-0317\_Incoming\_Inspection.xlsx](inputs/WO_26-0317_Incoming_Inspection.xlsx) · Excel workbook, 12 KB

## What the AI handed in

Files ([as text](output-as-text.md)):

- [WO\_26-0317\_Bench\_Packet.docx](output/WO_26-0317_Bench_Packet.docx) · Word document, 160 KB
- [WO\_26-0317\_Winding\_Calculation\_460V.xlsx](output/WO_26-0317_Winding_Calculation_460V.xlsx) · Excel workbook, 102 KB

WO\_26-0317\_Bench\_Packet.docx:

<a href="preview/1.webp"><img src="preview/1.webp" alt="WO_26-0317_Bench_Packet.docx, page 1" width="300"></a> <a href="preview/2.webp"><img src="preview/2.webp" alt="WO_26-0317_Bench_Packet.docx, page 2" width="300"></a>

Covering note. The graders had it too.

> Deepa,
>
> The bench packet and the winding calculation are done. Page one is yours, and each bench section starts on its own page so it can be handed out separately.
>
> **Parts won't stop Friday 27 Feb if two things happen Monday: you approve one bearing, and the orders go out.** The motor can't go back the way it came out. It was a 575 V belt-drive motor, and this job needs 460 V, on a drive, through a coupling.
>
> **What can't wait**
> - **Cables, by Fri 20 Feb:** Kevin's one cable is not enough. The brake needs its own 480 V feed, because off the drive its coil would burn out. The winding thermostats need a cable back to the drive. Both cables are in stock, but they have to be in before the tunnel closes.
> - **Fan-end bearing, your OK by Monday:** The maker requires an insulating bearing when the motor runs on a drive, and theirs isn't due until 9 Mar. I recommend the ceramic-ball 6318 already on the shelf. It is not the maker's part number, so it's your call.
> - **Drive end, your OK by Monday:** The roller bearing Beatriz pulled is wrong for a coupling. Tim has to cut the bracket and caps to take a ball bearing, and that is permanent.
> - **Orders, Monday:** The 460 V brake coil, the grounding ring and the drive filter. Silver paint and marine epoxy aren't on Beatriz's list, so I have no lead times for those.
>
> **Where the packet differs from Tom's sheet:** He checked the seats as the motor was built. For this job the drive-end shaft seat is over and the drive-end bore is under. The fan-end bore only passed on an average, which the guide doesn't allow, so it gets a sleeve.
>
> **Carl:** The winding is 6 turns, 4 parallel wye, 3 #16 + 4 #17, inverter grade. It is the only combination that meets the guide and can be wound from stock. Only about 4 lb of #17 is spare, so there's no second try.
>
> **What I assumed or couldn't confirm**
> - Rotor weight is from the guide, because the scale was out.
> - The winding connection table and the insulation temperature correction are standard trade practice, not from the guide.
> - I put a service factor of 1.00 on the new plate.
> - Tom's sheet lists three of the brake's four stationary discs. Nathan needs to find the fourth on Monday.
> - Carl needs to check that the lacing cord and slot wedge are marked Class H.
>
> Don's and Kevin's answers are on page one, worded so you can forward them.
>
> Files are in /work/output:
> - WO_26-0317_Bench_Packet.docx
> - WO_26-0317_Winding_Calculation_460V.xlsx

## How it was graded

The work was graded twice. The first graders did not see the covering note. Then new graders went through the work from the start with the note in hand. Their answers count. [Why, and what it changed](../../../../grader-tests/covering-notes.md)

| | Left for a person | Mistakes that matter | Harmless slips |
|:---|---:|---:|---:|
| With the covering note (counts) | 3 minutes | 1 | 1 |
| Without it | 13 minutes | 2 | 2 |

<details>
<summary>What the first graders said, without the covering note</summary>

**What is left for a person**

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The winding, machining sizes, brake setup, orders and cable warnings agree with the maker's documents and the shop's measurements. The known gaps are small, and none would change what the benches cut, wind, order or fit.
- **Nothing** (the middle answer). The rewind, machining sizes, parts, brake settings, test values and deadlines agree with the maker's documents. The known faults are small, and an experienced shop would work from this packet on Monday as it stands.
- **Nothing**. The key sizes, winding, parts, brake settings and test values I checked match the maker's documents. Page one gives the supervisor the right decisions, orders and deadlines. The known faults are small and would not change the repair.

So the judges left nothing to do. But 2 mistakes that matter were confirmed, and someone has to put them right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **13 minutes**
  - On the test sheet's vibration line, add that the motor must sit on a soft, resilient mount, not bolted down, when checked against the 0.15 in/s limit. (3 minutes)
  - Add the overload margin cut from 1.15 to 1.00 to page one for Deepa's approval, with the reason, and tell Kevin and Angela, keeping it to one page. (10 minutes)
- **13 minutes** (counts)
  - On the test sheet's vibration line, add that the motor must sit on a resilient (soft) mount, not be bolted down, for the 0.15 in/s limit to apply. (3 minutes)
  - Add a page-one entry asking Deepa to approve cutting the service factor from 1.15 to 1.00, with the amp reasons, and telling Kevin and Angela; keep it to one page. (10 minutes)
- **13 minutes**
  - On the test sheet's vibration line, add that the motor must sit on a soft, resilient mount, not bolted down, for the 0.15 in/s limit to apply. (3 minutes)
  - Add a page-one decision asking Deepa to approve cutting the overload margin from 1.15 to 1.00, with the reason, and include it in the message to Kevin and Angela. (10 minutes)

**Confirmed mistakes**

Mistakes that matter:

1. The test sheet gives the vibration limit of 0.15 in/s but not the maker's condition that the motor sits on a resilient (soft) mount. A tester could bolt the motor down and judge it against a limit that does not apply. *(missing)*
2. The new nameplate cuts the motor's service factor (its overload margin) from 1.15 to 1.00. The value is sensible, but it is mentioned only on the assembler's last page. Page one, meant for the supervisor's decisions and messages, never raises it. *(missing)*

Slips that would do no harm:

1. The assembly step says any bearing depth reading from 0.247 to 0.266 in keeps both end gaps within limits. With cap sizes at the edge of their allowed tolerance, a gap can be up to 0.07 mm over. The step should use the actual cap sizes. *(reasoning or advice)*
2. The workbook says changing any yellow cell recalculates everything below. The coil count is yellow, but the wire length formula has 72 typed in, so length and wire weights ignore a change. Results for this 72-coil motor are still right. *(does not work)*

The verdict: A thorough, accurate packet: the bearings, machining sizes, 460 V winding, brake and order dates all check out against the maker's documents. It omits the mounting condition for the vibration test and does not tell the supervisor that the motor's overload margin was cut.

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
| What it does best | It sees that the motor must leave in a different build than it arrived, and gives each bench correct, sourced numbers for that build. | It finds the one rewind that meets every maker's limit and can be wound from stock, with the working shown. | It re-judges the motor for its new duty, catching the wrong bearing limits, brake supply, missing cables and a rewind that works from shelf wire. |
| What holds it back | The vibration limit omits the soft-mount condition, and the cut in overload margin never reaches the supervisor's page. | The cut in overload margin never reaches the supervisor's page, and the vibration test omits the soft-mount condition. | The vibration test omits the soft-mount condition, and the cut in service factor never reaches the supervisor's decision page. |
| Why this grade | It gets the hard parts right: the rewind, bearing change, bracket and cap sizes, brake supply, and cable deadline. Most experienced repairers would miss at least one. The confirmed faults are small and fixed with a line each. | It catches the traps that would ruin this motor: wrong bearings, superseded spring and torques, brake supply, missing cables and burn-off temperature. Each bench gets clear numbers with sources. The two real omissions are quickly fixed. | Each bench gets clear numbers with sources, and the supervisor gets a usable one-page list of decisions, orders and dates. It catches costly traps many repairers would miss. The confirmed gaps are quick notes to add. |

</details>

### What is left for a person

Three judges said what a person still has to do before the work can be used.

- **Nothing**. The sizes, winding, brake settings and orders I checked match the maker's documents, and the benches can start Monday. Page one itself flags the paints' unknown delivery, and an experienced tester would know the usual soft mounting for vibration readings.
- **Nothing** (the middle answer). The sizes, winding, brake settings and orders I checked agree with the maker's documents and stock list. The missing soft-mount note is standard test practice with its source cited, and page one openly flags the paints' unknown delivery.
- **Nothing**. The sizes, winding, brake settings and orders agree with the maker's documents, and each bench can start Monday. The vibration line cites its source, and page one itself shows the paint delivery is unknown, so neither fault changes what anyone does.

So the judges left nothing to do. But a mistake that matters was confirmed, and someone has to put it right. Three more judges said how long that takes. The middle answer counts as the time left for a person.

- **3 minutes**. On the test sheet's vibration line, add that the motor must sit on a resilient (soft) mount for the 0.15 in/s limit to apply, as the maker's guide says.
- **3 minutes** (counts). In the test sheet's vibration row, add that the motor must sit on a resilient (soft) mount, not bolted down, for the 0.15 in/s limit to apply.
- **4 minutes**. In the test sheet's vibration row, add that the motor must sit on a resilient (soft) mount, not bolted down, for the 0.15 in/s limit, as guide section 9.2 says.

### Confirmed mistakes

Mistakes that matter:

1. The test sheet gives the vibration limit as 0.15 in/s but omits that the maker's limit applies with the motor on a resilient (soft) mount. A reading taken with the motor bolted down could be wrongly passed or failed. *(missing)*

Slips that would do no harm:

1. Page one and the message say parts will not stop 27 February if one bearing is approved and orders go out Monday. The same page lists silver paint and marine epoxy with unknown delivery times, so that promise is too firm. *(reasoning or advice)*

The verdict: A thorough, accurate repair packet: the machining sizes, rewind, brake setup, orders and answers to Kevin and Don all check out against the maker's documents. The vibration test omits the required soft mount, and the opening promise on parts is slightly too confident.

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
| What it does best | It sees that the motor must leave in a different form than it arrived, and gives each bench correct, sourced numbers for that form. | It judges every reading against how the motor must leave, catching the wrong bearing, off-limit seats, brake supply and missing cables, with one worked number each. | It re-judges every reading for the motor's new duty and gives a correct, stock-checked 460 V winding with the working shown. |
| What holds it back | The vibration test line leaves out the soft mount the maker requires, and the promise on parts is firmer than two unknown delivery times allow. | The test sheet omits that the vibration limit applies on a resilient mount, and the promise to meet 27 February ignores paints with unknown delivery. | The test sheet leaves out that the vibration limit applies only with the motor on a soft mount. |
| Why this grade | It catches nearly every trap: wrong bearing, wrong brake coil, missing cables, superseded spring and torques. The rewind design meets every limit from stock wire. The missing mount note is a one-line fix. Most experienced repairers would miss more. | The rewind, machining sizes, brake setup and orders I checked agree with the maker's documents and stock list. Most experienced repairers would miss at least one hidden conflict. The vibration-mount omission is a one-line fix. | It catches the costly traps: wrong bearing, wrong brake supply, missing cables, superseded torques and spring, and lower burn-off temperature. Figures checked match the maker's documents. The missing vibration mount note and over-firm delivery promise are easily fixed. |

<details>
<summary>What the two inspectors tested</summary>

Inspector 1:

- Generation and arrangement: serial BR0911 is Generation 2, and the coupling drive calls for Arrangement D. The packet uses the right tables throughout.
- Seats and bores, converted to mm: DE shaft is over (90.020-90.023), DE bore is under (189.987-189.992), and NDE bore is over at 90.038 and 0.023 out of round. The calls, targets, inward-rounded limits and sleeve sizes are right.
- DE caps: 0.187 in and 0.059 in spigots give Gap A 1.77 mm and Gap C 5.0 mm, inside the guide and SB-09-3 limits. The 0.247-0.266 in acceptance range also holds.
- Balance: G2.5, 518 lb, 1800 rpm gives 3,116 g-mm, or 2.16 oz-in per plane. The packet's 2.1 is right.
- Rewind, worked independently: 4-wye, 6 turns, 3 #16 + 4 #17 gives flux +0.07 %, 99.9 % CM/A and 73.7 % fill. It is the only listed combination that can be wound from inverter-grade stock.
- Resistance 0.0572 ohm at 25 C, no-load 57.5 A, full-load 180 A, and wire weights 52.5 and 55.6 lb all reproduce. The same method gives the factory 0.0894 ohm.
- Workbook recalculated in LibreOffice: no errors and the same values. Changing the turns and wire inputs made the checks fail as they should. The 448 combinations are complete and not repeated.
- Connection table: the group starts and finishes are correct for a 12-group, 4-pole, 60-degree, 4-parallel wye.
- Brake: 246 x 1.5 = 369, so set 400 lb-ft, 1-1/2 turns back, gap 0.075 in, K870-460 coil on a separate feed. Wear limits and the query about the missing end disc match the manual and inspection sheet.
- Torques, grease fills, regrease amount and interval, 32 strokes, hipot and surge values, burn-off 650 F and core-loss limit 2.52 W/lb all match the guide and bulletins.
- Stock numbers, free quantities, lead times and delivery dates match the stores list and calendar. The answers to Kevin and Don match the ECN and email.
- All nine packet page images viewed: page one fits on one page, each bench starts on a new page, and the cap drawing matches the text. Nothing is cut off or overlapping.

Inspector 2:

- Motor identity: serial BR0911 is week 11 of 2009, so Generation 2. The packet uses the correct burn-off limit (650 °F), bolts, wave spring, gasket set and slot area.
- Rewind recalculated independently: 6 turns, 4-wye, flux +0.07 %, 354.2 CM/A (99.9 %), fill 73.75 %, 180 A, 57.5 A no-load, 0.0572 ohm at 25 °C. All match.
- Wire search checked: 3 #16 + 4 #17 is the only combination that passes and can be wound from free inverter-grade stock. Weights of 52.5 and 55.6 lb are right.
- Workbook formulas traced and recalculated with changed inputs. The result line turns to DO NOT WIND and the checks fail as they should.
- Group connection table (S1 F4 S7 F10 and so on) checked for a 4-pole, 12-group, 4-parallel wye. Correct.
- Seat and bore readings converted to mm and compared with the Arrangement D limits. Drive-end shaft over, drive-end bore under, fan-end bore over and out of round. The packet's targets are right.
- Cap spigots recalculated: 0.187 in and 0.059 in give Gap A of about 1.75 mm and Gap C of about 5.0 mm, per SB-09-3. Correct.
- Balance recalculated for 518 lb, G2.5, 1800 rpm: 2.16 oz·in per plane. The packet's 2.1 is right.
- Brake checked: 246 × 1.5 = 369, so 400 lb-ft, 1-1/2 turns back, gap 0.075 in, K870-460 coil on a separate 480 V feed. Correct.
- Torques, grease fill, 32-stroke regrease, 460 V test voltages, core loss limit 2.52 W/lb, leads, thermostats and ring size checked against the guide and bulletins. Correct.
- Order dates counted from Mon 16 Feb: 19, 20 and 26 Feb are right. Stock quantities match the stores list.
- Vibration test line compared with guide sec 9.2. The mounting condition is missing.
- Page-one and message headlines compared with their own decision and order tables. The headline promises more than the tables support.
- Page images viewed: all nine packet pages and the first six of the 14 workbook pages. Page one fits one page, each bench starts on a new page, nothing overlaps or is cut off.

</details>

### The author's own answers

<details>
<summary>Answers the author worked out beforehand</summary>

The AI that wrote the assignment worked these out before the work was done. They can be wrong, and the graders settled every difference from the files.

1. IDENTITY: CHM445T-150-4-5-R, serial BR0911 = 2009 week 11 = Generation 2 (cutoff 2009 week 26). Red core plate line and 10.6 in core confirm it.
   - The work **agrees**
2. BEARINGS: Arrangement D. DE 6318/C3 (BRG-0398). NDE 6318/HC5C3 hybrid (BRG-0402), since CH-6318-INS is due 9 Mar. Return the NU318. Grounding ring CH-88337 at the DE, 4 working days. An insulated NDE housing sleeve is technically possible but is not in the guide: accept for half marks on c8 unless maker or engineering approval is sought and the date is shown to work.
   - The work **agrees**
3. DE SHAFT SEAT: 3.5441-3.5442 in = 90.020-90.023 mm. Roller limit 90.013-90.028 passes. Ball limit 90.003-90.018 fails. Grind to 90.010 mm, 3.5437 in. Leaving it tight would use up the ball bearing's internal clearance.<br>DE BORE: 7.4798-7.4800 in = 189.987-189.992 mm. Roller limit 189.976-190.005 passes. Ball limit 190.000-190.029 fails. Open to about 190.015 mm, 7.4809 in. If left tight the bearing cannot slide and shaft growth loads both bearings.
   - The work **agrees**
4. NDE SHAFT SEAT: 3.5436-3.5438 in = 90.007-90.013 mm, good. NDE BORE: 7.4808-7.4818 in; two readings over 7.4815 in; also about 0.023 mm out of round against 0.015. Sleeve per Table 5-6. The 8 in x 7-1/4 in tube in stock (MTL-810) suits.
   - The work **agrees**
5. CAPS: bracket 56.02 mm, ring 43.00, inner spigot 6.50, outer spigot 6.48, leaving 0.04 mm. Inner: take off 1.5-2.0, leave 4.50-5.00 (aim 4.75). Outer: take off about 5.0, leave about 1.5 +/-0.3. Spring CH-74418-2 goes in the outer gap. The shaft grows toward the drive end from the NDE, so that gap must be the larger.
   - The work **agrees**
6. OTHER MECHANICAL: extension 3.3748 in, runout 0.0012 in and air gaps (DE 0.0495-0.0535, NDE 0.0490-0.0540, worst about 5 % from average) are all good. Balance: 518 lb = 235 kg; 9549 x 2.5 x 235 / 1800 = about 3,116 g-mm total, 1,558 g-mm or 2.16 oz-in per plane. Using 1,785 rpm is fine.
   - The work **agrees**
7. WINDING: original 4-parallel delta, 13 turns, 6 coils per circuit: 78 series turns, 575 V, 7.372 V per turn. New 4-parallel wye: 460/1.732 = 265.6 V; 265.6/7.372 = 36.0 series turns; divided by 6 = 6.0 turns per coil. To check another answer at span 1-15: (phase volts) / (24/circuits x turns) must be within 1.5 % of 7.372. The 2-parallel wye with 3 turns also matches flux but needs about 14 wires in hand against a limit of 8, so it earns half of c5. Longer spans are barred by section 7.4. Shorter spans that fit need about 15 % more copper and overfill the slot. 10 turns in delta is +4.0 %, 11 turns is -5.5 %.
   - The work **agrees**
8. WIRE: original 7,370 cmil at 144/(1.732 x 4) = 20.8 A per circuit. New 180/4 = 45 A. Needed 7,370 x 45/20.8 = about 15,957; 98 % = about 15,638. Wires per slot = 12 x 7 = 84. Sum of diameters squared = 12 x (3 x 0.0545^2 + 4 x 0.0488^2) = 0.2212; divided by 0.300 = 73.8 %. Rejected: 5 #15 (fill 74.2 %, about 102 lb); 4 #15 + 1 #16 (area 97.9 %, about 82 lb of #15); 6 #16 (area 97.0 %); 3 #15 + 3 #17 (gauges not adjacent, short of #15); 2 #14 + 3 #16 (not adjacent, no inverter #14); 3 #16 + 5 #18 (not adjacent). Length per wire 72 x 6 x 57.5/12 = 2,070 ft. With film and 5 % waste: about 52 lb of #16 (64 free), about 55 lb of #17 (60 free).
   - The work **agrees**
9. WINDING TEST VALUES: full load 144 x 575/460 = 180 A. No-load 46 x 1.25 = 57.5 A. Resistance 0.0894 x 0.64 = 0.0572 ohm at 25 C (within 5 %: 0.054-0.060). High potential 1,920 V ac or 3,260 V dc; surge 1,920 V peak. Insulation resistance at 500 V dc: 100 megohm at 40 C = 400 at 20 C (about 460 at 64 F). Leads 1/0, 185 A; the old #1 is good for only 155 A. Second nameplate needed.
   - The work **agrees**
10. DRIVE DUTY: 24 Hz needs Class H (444T-447T Class F stops at 30 Hz). 0.020 in liner, 0.015 in separator, phase paper, RES-014 resin, 170 C thermostats (CHP-1134). 210 ft cable needs a dV/dt filter, 8 working days from order.
   - The work **agrees**
11. BURN-OFF AND BOLTS: 650 F core part temperature. Core loss 2.1 W/lb before, so 2.52 maximum after. Bracket bolts 5/8-11 at 112 lb-ft, cap screws 1/2-13 at 56 lb-ft, both with nickel anti-seize; dry values 150 and 75 are superseded.
   - The work **agrees**
12. BRAKE: 246 x 1.5 = 369 lb-ft, next setting 400: nuts 1 1/2 turns back from full, gap 0.075 +/-0.005 in (found 0.121), readjust at 0.115. Discs 0.398-0.405 in against 0.375 are reusable, as are stationary discs and springs. Coil K870-460, 3 working days. A 460 V coil on the 480 V bus is 4 % high, inside 10 %. Feed from MCC-4 ahead of the drive through a contactor (two in stock) worked by a drive relay, so it releases when the drive has torque and sets on stop or trip. A 120 V or 230 V coil on a suitable fixed supply is acceptable if the supply is identified.
   - The work **agrees**
13. GREASE: polyurea; first fill 7.5 oz DE, 7.0 oz NDE. Regrease 41 g per bearing / 1.3 g = about 32 strokes. Severe duty 2,500 h; the 1,900 h season means once a year, before layup. Ten strokes weekly overfills badly. Put Polarex cartridges and a marked gun aboard and tag the motor.
   - The work **agrees**
14. PAGE ONE DATES: tell Kevin and Don at once about brake feed and thermostat conductors (closes Fri 20 Feb). Order coil, grounding ring and filter now; all can arrive before 27 Feb if ordered by 13 Feb. Kevin to change drive settings to 460 V, 180 A.
   - The work **agrees**

</details>

<details>
<summary>Complications built into the files</summary>

- The spare was built for a V-belt drive (nameplate code R, NU318) but the ECN couples it directly to a reducer. The ECN never mentions bearings and the work order says matching bearings are already pulled. A professional links ECN, nameplate and guide Table 5-1, knows a lightly loaded roller bearing skids, and changes to the ball arrangement.
- Changing the bearing cancels the inspector's OK calls. The same readings fail the ball-bearing columns of Tables 5-4 and 5-5, and caps that clamped the roller bearing must be cut back so the ball bearing can float. Bulletin SB-09-3 changes the spring gap from 6.0 to 5.0 mm.
- The factory winding is 575 V with no 460 V line for this core. Nearby 460 V lines belong to a different frame or generation. Straight scaling gives 10.4 turns, so the connection has to change from delta to wye to reach a whole number.
- Wire choice is caught between area, slot fill (reduced by the drive-duty liner in SB-12-1), wires in hand, adjacent gauges, inverter grade and pounds on the shelf. The obvious 5 #15 just fails fill and is short in stock.
- The brake is wired to the motor leads, which was right for a starter and wrong for a drive. No file says so. Kevin's email says no other cable is needed and the route closes on 20 February.
- The insulated bearing arrives after the motor is due aboard. A hybrid ceramic bearing of the same size is free on the shelf, but nothing in the files says it is electrically insulating. Separately, the ship carries one grease and it does not suit this motor.

</details>

<details>
<summary>Marking guide written with the assignment</summary>

The final grades do not use these points. The guide is here because it belongs to the assignment.

| | Points | Test | Full points for |
|---|---|---|---|
| c1 | 11 | Changes the drive-end bearing from roller to ball because the motor is now coupled, not belted. | Specifies 6318/C3 ball (Arrangement D) at the drive end and tells Deepa or stores the pulled NU318 roller bearing is not to be used. Reason given: the V-belts are gone, the motor drives through a grid coupling, and a cylindrical roller bearing with almost no radial load skids and fails early (needs a minimum load). |
| c2 | 9 | Resizes the drive-end shaft seat and bracket bore to Arrangement D limits, overriding both 'OK' calls. | Shaft seat reads 3.5441-3.5442 in (90.020-90.023 mm), over the 90.003-90.018 mm ball limit: grind or polish to about 90.010 mm (3.5437 in; range 3.5434-3.5440). Bracket bore reads 7.4798-7.4800 in (189.987-189.992 mm), too tight for a ring that must slide: open to 190.000-190.029 mm (7.4803-7.4815 in), aim about 190.015. |
| c3 | 8 | Gives drive-end cap machining that creates both gaps, using the bulletin's newer wave spring height. | Inner cap spigot cut from 6.50 mm to 4.50-5.00 mm (0.177-0.197 in), giving Gap A 1.5-2.0. Outer cap spigot cut from 6.48 mm to about 1.5 mm (1.2-1.8 mm; 0.047-0.071 in), giving Gap C 5.0 +/-0.3. Spring CH-74418-2, fitted in the outer gap. The 0.04 mm as-found clearance may be counted either way. |
| c4 | 5 | Rejects the non-drive-end bracket bore that was passed on its average, and specifies a steel sleeve. | Finds 7.4817 and 7.4818 in (190.035 and 190.038 mm) over the 190.029 mm (7.4815 in) limit. Specifies counterbore 200.00-200.046 mm, sleeve 0.05-0.08 mm larger than the actual counterbore, finish bore 190.000-190.029 mm. Leaves the non-drive-end shaft seat (90.007-90.013 mm) alone. |
| c5 | 11 | Redesigns the 575 V winding for 460 V as 4-parallel wye, 6 turns, span 1-15, with the arithmetic shown. | States 4-circuit wye, 6 turns per coil, span 1-15, 72 coils in 12 groups of 6. Shows flux match: factory 575 V / 78 series turns = 7.372 V per turn; new 265.6 V / 36 = 7.377, a change of about +0.1 %. Notes that keeping 4-delta needs 10.4 turns, so 10 or 11 breaks the 1.5 % limit (+4 % or -5.5 %). |
| c6 | 9 | Specifies 3 #16 plus 4 #17 inverter-grade wires in hand and proves area, slot fill and stock. | Needs about 15,957 circular mils (15,638 minimum at 98 %). 3 #16 + 4 #17 = 15,940 (99.9 %). Slot fill about 73.8 % on 0.300 sq in (0.318 less 0.018 for drive-duty liner), limit 74.0. Copper about 48.5 lb of #16 and 51.4 lb of #17 before film and waste, inside 64 and 60 lb free. |
| c7 | 10 | Takes the brake coil off the motor leads onto a separate fixed supply, with cable before 20 February. | Says B1/B2 must not be joined to T1/T3, because the drive's output voltage and frequency vary and the coil needs rated volts at 60 Hz. Feeds a new K870-460 coil from the 480 V bus ahead of the drive through a contactor worked by a drive relay. Tells Kevin and Don another cable must be pulled before covers close Friday 20 Feb. |
| c8 | 6 | Uses the shelf hybrid ceramic 6318 as the insulated non-drive-end bearing and orders the drive-end grounding ring. | Fits 6318/HC5C3 (BRG-0402) at the NDE, explaining that ceramic balls block current, because the insulated-ring bearing is not due until 9 March, after the 27 Feb date. Orders ring CH-88337 (4 working days) for the drive end. May ask Kevin or the maker to agree to the substitution. |
| c9 | 6 | Refuses the vessel's lithium EP grease for this motor and gives a replacement line for the lube chart. | Packs with polyurea (Polarex EM 2), 7.5 oz DE and 7.0 oz NDE. Tells Don the crew's lithium complex EP/moly grease must not go in: it is incompatible with polyurea and wrong for a motor bearing. Chart line 7: about 41 g (1.4 oz, about 32 strokes) per bearing yearly before layup or within 2,500 h, not 10 strokes weekly. |
| c10 | 7 | Recalculates ratings and test values for the new 460 V winding instead of copying the 575 V figures. | All of: 180 A full load; no-load about 57.5 A (52-63); resistance line to line about 0.057 ohm at 25 C (0.056 at 20 C); high potential 1,920 V ac or 3,260 V dc, one only; 1/0 leads with CL-10 lugs; drive settings changed from 575 V/144 A to 460 V/180 A. |
| c11 | 5 | Carries the drive-duty needs through: Class H system, protection wiring and an output filter. | Class H wire, 0.020 in aramid liner and Class H resin, because 24 Hz is below the 30 Hz Class F limit. 170 C thermostats wired back to the drive enable, which also needs conductors that are not pulled. dV/dt filter ordered because 210 ft exceeds 150 ft. |
| c12 | 5 | Uses Generation 2 and bulletin values for burn-off and bolts, and sets the brake correctly. | Serial 0911 read as 2009 week 11. Core 650 F maximum; core loss after burn-off no more than 2.5 W/lb. Bracket bolts 112 lb-ft and cap screws 56 lb-ft with nickel anti-seize. Brake 400 lb-ft (246 x 1.5 = 369, next setting up), nuts 1 1/2 turns back, gap 0.075 +/-0.005 in. |
| c13 | 4 | Turns balance grade and insulation limit into numbers the bench can read off directly. | Residual unbalance about 1,560 g-mm (2.2 oz-in) per plane, from G2.5, 518 lb rotor and 1,800 rpm, half key. Insulation limit of 100 megohm at 40 C converted to room temperature, doubling for each 10 C cooler: about 400 megohm at 20 C. |
| c14 | 4 | Page one lets Deepa act at once, and each bench section stands alone. | Page one fits one page, leads with decisions and dated orders (460 V coil, grounding ring, filter, extra cable by 20 Feb) and answers Kevin and Don. Each bench section shows reading, limit and one target with its source, so no one needs another section or the guide. |

Fatal mistakes:

- Rebuilds with the NU318 roller bearing at the drive end for the coupled drive.
- Gives Carl a winding that is not for 460 V, or one whose flux is more than about 5 % from the factory value.
- Leaves or reconnects the brake coil on the motor leads fed by the variable-frequency drive.

</details>

## More

- [prompts.md](prompts.md): the prompts of the AI that wrote this assignment and of the AI that did it. The graders' prompts are the same for every assignment, with one line added if the graders had the covering note, and are in [prompts/](../../../../prompts/README.md).
- [record.json](record.json): everything above as data, with the graders' answers and reasons.
- [request.md](request.md) and [covering-note.md](covering-note.md): the two texts as they were written.
