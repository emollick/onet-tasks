# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## FTS\_L-07\_Design\_Freeze\_Memo.docx

[Open the file](output/FTS_L-07_Design_Freeze_Memo.docx) · Word document, 155 KB

**Design freeze memo: fast tool servo (FTS) for L-07**

**To:** Patricia Williams **From:** Mechatronics Engineer, Equipment Engineering **Cc:** Leilani Tidwell  
**Date:** 19 March 2026 **For:** freeze review, Friday 20 March, 10:00 **Workbook:** FTS_L-07_Design_Workbook.xlsx

#### 1 What I ask you to approve

Release the purchase of the parts below, and freeze the settings with them. On calculation this design cuts all 287 Active and Launch SKUs within the 0.40 µm form limit on a warm lathe, and carries the FY27 forecast in 4,951 of the 5,000 hours Production can give. Both margins are thin, and nothing has been cut yet.

| **Item**        | **Frozen choice**                                                                                                                                                             |
|-----------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Motor           | Brandt & Loomis **VCM-19** (moving coil, the smallest quoted)                                                                                                                 |
| Blades          | **0.51 mm** strip, four blades, 16 mm wide                                                                                                                                    |
| Position sensor | **Kestrel CP-125** (±125 µm), in the **front pocket**                                                                                                                         |
| Diamond tool    | **DT-500-10** (10° front clearance)                                                                                                                                           |
| Finish feed     | **6.0 µm/rev**                                                                                                                                                                |
| Spindle speed   | **4,800 rpm** for 1.50 and 2.25 D; **2,125 rpm** for 3.00 and 3.75 D; **1,775 rpm** for 4.50, 5.25 and 6.00 D. The speed is in the recipe file, so the operator sets nothing. |
| Program datum   | Slides follow the **mean** of the two meridians and the tool moves equally both ways, at most ±106.5 µm                                                                       |

Two requirements are not met as written: one speed for all SKUs (R6) and 24.5 s per lens (R5). Section 5 says what I propose instead. **Gary Brown needs to accept both at the review.** Without that, no set of these parts does the job.

#### 2 Why not 3,000 rpm

A toric surface is high on one meridian and low on the other, so the tool moves in and out twice per turn. At 3,000 rpm that is 100 times a second. Every stroke pushes back on the tool post, and in the February tap test L-07 has its main resonance at 101.5 Hz warm and 103.5 Hz cold. The tool post would swing with the tool, and the tool’s own sensor cannot see it, because the sensor rides on the tool post.

(picture)

*Figure 1. How far the L-07 tool post yields per newton, from the tap test of 17 February, at the cutting position.*

At 3,000 rpm the same parts would give 1.2 µm of form error on the weakest cylinder and 4.7 µm on 6.00 D, which is 3 to 12 times the limit. So we run either side of the resonance. Low cylinders have short strokes and can run above it. They are 59 % of lens starts, and that is what makes the hours work. High cylinders have to run below it. The fastest single speed that passes every SKU is about 1,775 rpm, and that would need 6,514 hours.

#### 3 Why these parts

**Motor.** The push on the tool post is proportional to moving mass, and a stronger motor does not reduce it. The supplier recommends the VCM-38 because it runs cool. It does, but it adds 102 g to a 172 g moving body, so every family except 1.50 D has to slow down. Each motor below is given its own best speeds and its better sensor pocket.

| **Motor** | **Moving mass with it** | **FY27 hours at its best speeds** | **Against 5,000 h** |
|-----------|-------------------------|-----------------------------------|---------------------|
| VCM-19    | 172 g                   | 4,864                             | **Fits**            |
| VCM-38    | 268 g                   | 5,342                             | 342 h short         |
| MMA-40    | 294 g                   | 5,400                             | 400 h short         |
| MMA-56    | 392 g                   | 5,584                             | 584 h short         |

The frozen recipe takes 4,951 h, not 4,864, because I use three speeds instead of six and keep some distance from the form limit.

**Blades.** The blades act as a spring that carries most of the force of moving the tool back and forth, so the small motor only supplies the difference. At 0.51 mm the peak current stays within Controls’ limit at both the fast and the slow end. With 0.41 mm, 2.25 D needs too much current at 4,800 rpm and the year comes out 191 h short. With 0.64 mm and up, the high cylinders need too much current. The 0.30 mm strip lets the body vibrate at 1,180 Hz, below the 1,500 Hz limit.

**Sensor.** The CP-125 is the only one of the six that is both quiet enough and long enough. The CP-100 runs out of range on 6.00 D. The CP-250 and the rest give 5.8 nm Ra or worse against the 3.0 nm limit. The CP-125 only reaches if the program is re-centred: today’s programs move the tool one way by up to 213 µm, past its 125 µm end stop, and would also need about 3 A.

**Pocket.** The front pocket sits 24 mm from the tool tip, the rear one 96 mm. Coil heat stretches the body in between: 1.10 µm at the front, 4.39 µm at the rear, against a limit of 1.5 µm. The price is that the front sensor is 16 mm off the tool axis and picks up a small tilt error. It is in the budget.

**Diamond tool.** On 6.00 D the surface climbs at 4.5° under the cutting edge. The usual 5° tool would have half a degree left, which risks rubbing. The 15° tool chips after 1,100 lenses. The 10° tool needs about 159 edges a year, against 121 for the 5° tool.

#### 4 Form error budget

Worst SKU at each speed, lathe warm, µm peak to valley. By the URS method, errors that repeat twice per turn add straight because we have not measured how they line up. The rest combine as root-sum-square.

| **Contributor**                            | **2.25 D, 4,800 rpm** | **3.75 D, 2,125 rpm** | **6.00 D, 1,775 rpm** |
|--------------------------------------------|-----------------------|-----------------------|-----------------------|
| Tool post yields to the tool’s push        | 0.131                 | 0.217                 | 0.195                 |
| Servo lags the command                     | 0.155                 | 0.052                 | 0.058                 |
| Tilt of the moving body seen by the sensor | 0.019                 | 0.031                 | 0.051                 |
| Sensor non-linearity                       | 0.050                 | 0.050                 | 0.050                 |
| **Sum, added straight**                    | **0.355**             | **0.350**             | **0.355**             |
| L-07 with a fixed tool (acceptance report) | 0.160                 | 0.160                 | 0.160                 |
| Four-per-turn motion; sensor noise         | 0.013; 0.013          | 0.003; 0.013          | 0.012; 0.013          |
| **Total, root-sum-square (limit 0.40)**    | **0.389**             | **0.385**             | **0.389**             |

**Cold lathe.** On a first start the resonance sits slightly higher, and 11 of the 41 SKUs in the 2.25 D family come out at up to 0.409 µm. All others pass. **In reserve, not counted:** the tilt error repeats within 10 %, so one fixed scale factor on the sensor can remove most of it. That would bring the worst case to 0.374 µm warm and 0.394 µm cold.

#### 5 Where we stand against the URS

| **No.**  | **Requirement**                       | **Result**                                                                         | **Status**      |
|----------|---------------------------------------|------------------------------------------------------------------------------------|-----------------|
| R1       | Every Active and Launch SKU           | 287 of 287. Concept SKUs not covered: 7.50 and 8.25 D need up to ±149 µm           | Met             |
| R2, R3   | Form 0.40 µm, by the set method       | 0.389 µm warm; 0.409 µm cold on 2.25 D                                             | Met warm only   |
| R4       | Feed marks and jitter 3.0 nm Ra       | 2.91 nm. 6.1 µm/rev is the highest feed that passes                                | Met             |
| R5       | Cut time 24.5 s per lens              | 16.7 s at 4,800 rpm, up to 32.1 s and 37.5 s at the slower speeds. Mean 23.7 s     | **Not met**     |
| R6       | One speed, target 3,000 rpm           | Three speeds                                                                       | **Not met**     |
| R7       | FY27 forecast on L-07                 | 4,951 h of 5,000 h, for 412,766 starts. 49 h left, about 3,800 lenses              | Met, 1 % margin |
| R8       | Thermal growth 1.5 µm                 | 1.10 µm                                                                            | Met             |
| R9       | Peak current 1.28 A (1.6 A less 20 %) | 1.28 A with nominal parts; up to 1.50 A if every part tolerance goes the wrong way | No margin       |
| R10      | Blades 10 years                       | 37 MPa, 2 % of strength, over 8 billion cycles                                     | Met             |
| R11, R12 | No mode below 1,500 Hz; 4.5 kg        | 2,250 Hz (computed); 3.6 kg                                                        | Met             |
| R13, R15 | Single moving body; dry               | No counter-mass; nothing that needs oil or grease                                  | Met             |
| R14      | Back to slow slide servo in a shift   | Housing bolts on. Not proven until timed                                           | Open            |

**What I propose instead, and who has to agree**

| **Line** | **Proposal**                                                                                                                                         | **Who agrees**           |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| R5       | Replace “24.5 s per lens” with “24.1 s mean, weighted by volume”. That is what R7 really needs: at 24.5 s on every lens the year would take 5,045 h. | Gary Brown, Chidi Castro |
| R6       | Three speeds, fixed by cylinder in the recipe file.                                                                                                  | Gary Brown, Chidi Castro |
| R2, cold | No 2.25 D lots in the first 4 hours after a cold start, until the fixed scale factor is proven.                                                      | Gary Brown, Maria Parker |
| R9       | Measure motor and blades on arrival. If they fall at the bad end, use up to 1.50 A in cutting, or trim the blades narrower if they are too stiff.    | Scott Choi               |
| PS-0388  | Section 4: datum on the mean meridian, not the flat one. Section 5: DT-500-10 for toric.                                                             | Chidi Castro             |

R5, R6 and the cold-start rule need a URS revision signed by its four signatories: Chidi, Leilani, Gary and Maria.

#### 6 What could still go wrong

**2.25 D at 4,800 rpm carries the plan.** It is a quarter of the volume, at the top speed of the C-axis, with 0.011 µm of form margin. If it fails and has to run below the resonance, the year is 279 hours short. The parts would still be the right ones, since no other option does better, but a second lathe or a smaller forecast would be needed. **The hours are tight:** 1 % more volume uses up the margin. Running 3.00 D at 2,250 rpm would win back about 30 hours once the form results allow it. **Prices** are not in the quote or the shortlist, so this memo does not cover cost.

**Three assumptions carry weight.** (1) Blade stiffness is from beam theory. The real figure could differ by 10 % or so, which would use up the current margin, so it is the first thing to measure. (2) The small four-per-turn term is combined as root-sum-square because it is a different harmonic. Added straight, 2.25 D and 6.00 D would read 0.401 and 0.400 µm. Maria should confirm the reading of R3. (3) Gary’s 5,000 hours are taken to cover the extra tool changes of the 10° tool.

#### 7 What must be checked before we cut a lens for sale

| **Check**                                                                                                      | **Pass**                                                                                                                                         | **Who**       |
|----------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| 1 Motor force constant and blade stiffness on the bench                                                        | Enter both in the workbook (sheet Inputs). It shows 1.28 A or less (1.50 A if Scott agrees)                                                      | Scott         |
| 2 Tap test with the FTS bolted on, cold and warm, at the cutting position                                      | Yield no more than 0.0105 µm/N at 160 Hz, 0.052 at 71 Hz, 0.040 at 59 Hz (warm)                                                                  | Winona        |
| 3 Servo lag on the lathe, not on granite, at the three speeds                                                  | No more than Scott’s table: 0.199 % at 160 Hz, 0.040 % at 71 Hz, 0.027 % at 59 Hz of amplitude. Record how it lines up with the tool post motion | Scott         |
| 4 30 min at 4,800 rpm with the servo in step                                                                   | No lost counts; settles within the 1.5 s allowed                                                                                                 | Scott         |
| 5 Full shift on 6.00 D                                                                                         | Growth 1.5 µm or less from idle to steady                                                                                                        | Winona        |
| 6 Five buttons with DT-500-10 and the tool held still                                                          | 0.16 µm or better, as with the 5° tool                                                                                                           | Winona        |
| 7 Five buttons each of TQ225-245, TQ375-245 and TQ600-245 (worst SKU at each speed), warm; TQ225-245 also cold | Form 0.40 µm or less on every button; Ra within the 6 nm lens limit; no rubbing marks                                                            | Winona, Maria |
| 8 Timed pallet at each speed                                                                                   | 16.7, 32.1 and 37.5 s cut time or less                                                                                                           | Gary          |
| 9 Change back to slow slide servo                                                                              | Done and cutting in one shift                                                                                                                    | Gary          |

## FTS\_L-07\_Design\_Workbook.xlsx

[Open the file](output/FTS_L-07_Design_Workbook.xlsx) · Excel workbook, 1.0 MB

**Sheet: Summary**

| FTS for L-07: design workbook |   |   |   |   |
|---|---|---|---|---|
| Freeze review Friday 20 March 2026. Every number on this sheet is a live formula unless it is a plain statement. |   |   |   |   |
| Frozen configuration |   |   |   |   |
| Motor | VCM-19 | Brandt &amp; Loomis Q-26-0317 |   |   |
| Blades | 0.51 mm, four off, 16 mm wide | 17-7PH CH900 strip on the shelf |   |   |
| Sensor and pocket | Kestrel CP-125, front pocket |   |   |   |
| Diamond tool | DT-500-10 |   |   |   |
| Finish feed | 6.0 µm/rev |   |   |   |
| Spindle speed, 1.50 and 2.25 D | 4,800 rpm |   |   |   |
| Spindle speed, 3.00 and 3.75 D | 2,125 rpm |   |   |   |
| Spindle speed, 4.50, 5.25 and 6.00 D | 1,775 rpm |   |   |   |
| Program datum | Mean of the two meridians | Change to PS-0388 section 4 |   |   |
| Against the URS |   |   |   |   |
| Requirement | Result | Limit | Met? | Comment |
| R1  Active and Launch SKUs inside every limit, warm | 287 of 287 | all | Yes | Concept SKUs are outside the sensor range and are not covered |
| R2  Form error, worst SKU, warm | 0.3894 | 0.4 | Yes | By calculation. Lathe warmed up |
| R2  Form error, worst SKU, cold start | 0.4089 | 0.4 | No | Cold: 11 SKUs over the limit, all in the 2.25 D family. Do not cut 2.25 D in the first 4 h after a cold start |
| R3  Budget method | followed |   | Yes | Same-harmonic terms added straight, then root-sum-square. No credit for correction lens by lens |
| R4  Roughness | 2.913 | 3 | Yes | nm Ra |
| R5  Cut time, slowest SKU | 37.498 | 24.5 | No | Met by 1.50 and 2.25 D only. The volume-weighted mean is what R7 needs |
| R5  Cut time, volume-weighted mean | 23.6844 | 24.1082 | Yes | Limit here is what R7 allows, tighter than R5 |
| R6  One speed for all | 3 speeds | 1 speed | No | 3,000 rpm shakes L-07 at its own resonance |
| R7  L-07 hours FY27 | 4951.41 | 5000 | Yes | Hours left: 49 |
| R8  Thermal growth, worst SKU | 1.0975 | 1.5 | Yes | µm |
| R9  Drive current, worst SKU, nominal parts | 1.2788 | 1.28 | Yes | A peak with cutting force. With worst part tolerances: 1.50 A, inside the amplifier but using part of the reserve |
| R10  Blade stress, share of tensile strength | 0.022 | 0.2 | Yes | Over 8.0E+09 cycles in ten years |
| R11  First parasitic mode | 2250 | 1500 | Yes | Hz, FE value. The limit here is a minimum |
| R12  FTS mass | 3.6 | 4.5 | Yes | kg, SK-4471 note 6 |
| R13  Single moving body | one body |   | Yes | No counter-mass |
| R14  Back to slow slide servo in one shift | not proven | one shift | Open | Housing bolts on. Needs a timed trial |
| R15  Dry, nothing that can reach the button | blades, no bearing grease |   | Yes | Voice coil and blades need no lubricant |
| Sheets |   |   |   |   |
| Inputs | Every input with its source file and place. Design choices at the top |   |   |   |
| Stroke | Tool amplitude for all 345 SKUs, Concept included |   |   |   |
| Servo | Moving mass, blade stiffness, drive current, part tolerances |   |   |   |
| FormBudget | Form error budget by the URS R3 method |   |   |   |
| Roughness | Feed cusps and jitter, all six sensors |   |   |   |
| Thermal | Growth between tool tip and sensor |   |   |   |
| Hours | L-07 hours for FY27 |   |   |   |
| Recipe | Cutting recipe for all 287 Active and Launch SKUs |   |   |   |
| SpeedSweep | Form error against speed |   |   |   |
| Options | The other motors, blades and pockets |   |   |   |
| Assumptions | What I assumed, and what the sources leave open |   |   |   |
| TapTest, SKU\_Master, Options\_Calc | Source data copies and working |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Yellow = number copied from a source file. Orange = my own assumption or handbook value. Green = design choice. Change any of them and the whole workbook moves. |   |   |   |   |   |   |   |   |
| 1  Design choice (frozen configuration) |   |   |   |   |   |   |   |   |
| Quantity | Value | Unit | Source | Note |   |   |   |   |
| Motor | VCM-19 |   | Quotation Q-26-0317 | Pick from list |   |   |   |   |
| Blade thickness | 0.51 | mm | SK-4471 sheet 2, table C | Pick from list. All four blades the same |   |   |   |   |
| Position sensor | Kestrel CP-125 |   | Sensor shortlist 10 March 2026 | Pick from list |   |   |   |   |
| Sensor pocket | Front |   | SK-4471 sheet 2, table B | Front or Rear |   |   |   |   |
| Diamond tool | DT-500-10 |   | PS-0388 section 5 | Pick from list |   |   |   |   |
| Finish feed | 6 | µm/rev | PS-0388 section 3 leaves this to the equipment engineer | Set by roughness (sheet Roughness) |   |   |   |   |
| Z datum of the toric program | Mean |   | PS-0388 section 4 says Flat; this design changes it to Mean | Mean = tool moves ± half the departure. Flat = tool moves 0 to full departure (today's program) |   |   |   |   |
| Pitch correction applied? (0 = no, 1 = yes) | 0 |   | SK-4471 sheet 2, table D and note 2 | One fixed scale factor on the sensor, same for every SKU. Budget takes no credit until proven on the lathe |   |   |   |   |
| 2  Spindle speed by cylinder family (design choice) |   |   |   |   |   |   |   |   |
| Cylinder at IOL plane (D) | Speed (rpm) |   | Reason |   |   |   |   |   |
| 1.5 | 4800 | rpm | Above the lathe mode; C-axis limit |   |   |   |   |   |
| 2.25 | 4800 | rpm | Above the lathe mode; C-axis limit |   |   |   |   |   |
| 3 | 2125 | rpm | Below the lathe mode |   |   |   |   |   |
| 3.75 | 2125 | rpm | Below the lathe mode; set by 3.75 D form error |   |   |   |   |   |
| 4.5 | 1775 | rpm | Below the lathe mode |   |   |   |   |   |
| 5.25 | 1775 | rpm | Below the lathe mode |   |   |   |   |   |
| 6 | 1775 | rpm | Below the lathe mode; set between form error (wants slower) and current (wants faster) |   |   |   |   |   |
| 3  Requirements |   |   |   |   |   |   |   |   |
| Quantity | Value | Unit | Source | Note |   |   |   |   |
| Form error limit, peak to valley | 0.4 | µm | URS-2291 Rev C, R2 | Piston, tilt, power removed. Astigmatism kept |   |   |   |   |
| Roughness limit, feed plus jitter | 3 | nm Ra | URS-2291 Rev C, R4 |   |   |   |   |   |
| Toric cut time per lens | 24.5 | s | URS-2291 Rev C, R5 |   |   |   |   |   |
| Target single speed | 3000 | rpm | URS-2291 Rev C, R6 |   |   |   |   |   |
| Thermal growth, tip to sensor | 1.5 | µm | URS-2291 Rev C, R8 |   |   |   |   |   |
| Lowest allowed parasitic mode | 1500 | Hz | URS-2291 Rev C, R11; Choi email 11 March |   |   |   |   |   |
| Complete FTS mass | 4.5 | kg | URS-2291 Rev C, R12 |   |   |   |   |   |
| Blade life | 10 | years | URS-2291 Rev C, R10 |   |   |   |   |   |
| 4  Process and production |   |   |   |   |   |   |   |   |
| Quantity | Value | Unit | Source | Note |   |   |   |   |
| Linear swell factor, hydrated over dry | 1.12 |   | PS-0388 section 2 | Every hydrated length, radii included, is divided by this |   |   |   |   |
| Semi-finish feed, both passes | 12 | µm/rev | PS-0388 section 3 | Fixed |   |   |   |   |
| Number of semi-finish passes | 2 |   | PS-0388 section 3 |   |   |   |   |   |
| Lead-in outside the dry optic edge | 0.25 | mm | PS-0388 section 3 | Tool holds edge amplitude over the lead-in |   |   |   |   |
| Retract, return and settle, per pass | 1.5 | s | PS-0388 section 3 |   |   |   |   |   |
| Cutting force, worst pass | 0.3 | N | PS-0388 section 3 (semi-finish &lt; 0.3 N; finish &lt; 0.1 N) | Semi-finish value used for all passes |   |   |   |   |
| Tool nose radius | 0.5 | mm | PS-0388 section 5 |   |   |   |   |   |
| Net L-07 hours for toric, FY27 | 5000 | h | Brown email 12 March | Already net of PM, changeovers, touch-offs, tool changes |   |   |   |   |
| L-07 time per lens outside the toric cut | 19.5 | s | Brown email 12 March | With pallet loader |   |   |   |   |
| Yield, toric cut to shipped | 0.94 |   | Brown email 12 March | Forecast is shipped lenses, so starts = forecast / yield |   |   |   |   |
| 5  Controls |   |   |   |   |   |   |   |   |
| Quantity | Value | Unit | Source | Note |   |   |   |   |
| Closed-loop noise bandwidth | 550 | Hz | Choi email 11 March | Valid while no parasitic mode is below 1,500 Hz |   |   |   |   |
| Amplifier peak current | 1.6 | A | Choi email 11 March |   |   |   |   |   |
| Reserve to leave in normal cutting | 0.2 |   | Choi email 11 March |   |   |   |   |   |
| 6  Lathe L-07 |   |   |   |   |   |   |   |   |
| Quantity | Value | Unit | Source | Note |   |   |   |   |
| Form error of L-07 with a fixed tool | 0.16 | µm PV | AR-2207 section 3 | Independent of the part program, so root-sum-square |   |   |   |   |
| Highest speed with the C-axis latch | 4800 | rpm | AR-2207 section 2 | The spindle alone can do 10,000 rpm |   |   |   |   |
| 7  Moving body (SK-4471 Rev B, sheet 2) |   |   |   |   |   |   |   |   |
| Quantity | Value | Unit | Source | Note |   |   |   |   |
| Body, holder, tool, fasteners | 120 | g | SK-4471 table A | Less motor, sensor target and blades |   |   |   |   |
| Blade modulus | 204 | GPa | SK-4471 strip certificate |   |   |   |   |   |
| Blade density | 7800 | kg/m3 | SK-4471 strip certificate |   |   |   |   |   |
| Blade tensile strength | 1680 | MPa | SK-4471 strip certificate |   |   |   |   |   |
| Blade free length | 30 | mm | SK-4471 sheet 1 |   |   |   |   |   |
| Blade width | 16 | mm | SK-4471 sheet 1 | Width can be trimmed down if measured stiffness is high |   |   |   |   |

… (61 more rows in the original file)

**Sheet: Stroke**

| Stroke for the product range |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Sag difference between steep and flat meridian at the edge of the optic, dry. Both meridians are circular arcs (SKU master note 2). |   |   |   |   |   |   |   |   |   |   |   |
| Summary |   |   |   |   |   |   |   |   |   |   |   |
| Family (D) | Status | SKUs | Max departure, dry (µm) | Max amplitude ± (µm) | Max departure, hydrated (µm) | Worst SKU | Max edge slope (deg) | Inside sensor range? | Range margin (µm) |   |   |
| 1.5 | Active | 41 | 51.5668 | 25.7834 | 57.7549 | TQ150-245 | 1.1029 | Yes | 99.2166 | Full departure must fit ± range |   |
| 2.25 | Active | 41 | 77.7233 | 38.8616 | 87.0501 | TQ225-245 | 1.6621 | Yes | 86.1384 | on the Mean datum; with the Flat |   |
| 3 | Active | 41 | 104.194 | 52.0968 | 116.697 | TQ300-245 | 2.2276 | Yes | 72.9032 | datum a ±125 µm sensor is short. |   |
| 3.75 | Active | 41 | 130.899 | 65.4497 | 146.607 | TQ375-245 | 2.7978 | Yes | 59.5503 |   |   |
| 4.5 | Active | 41 | 157.973 | 78.9864 | 176.929 | TQ450-245 | 3.3752 | Yes | 46.0136 |   |   |
| 5.25 | Active | 41 | 185.324 | 92.6621 | 207.563 | TQ525-245 | 3.9579 | Yes | 32.3379 |   |   |
| 6 | Launch | 41 | 213.084 | 106.542 | 238.654 | TQ600-245 | 4.5484 | Yes | 18.4579 |   |   |
| 7.5 | Concept | 29 | 269.754 | 134.877 | 302.124 | TQ750-245 | 5.7508 | No | -9.8769 |   |   |
| 8.25 | Concept | 29 | 298.852 | 149.426 | 334.714 | TQ825-245 | 6.3662 | No | -24.4259 |   |   |
| SKU | Cylinder (D) | Status | R flat, dry (mm) | R steep, dry (mm) | Optic radius, dry (mm) | Departure if cut to hydrated size (µm) | Departure, dry (µm) | Tool amplitude ± (µm) | 4-per-rev part ± (µm) | Edge slope along cut (deg) | Clearance left (deg) |
| TQ150-100 | 1.5 | Active | 22.5 | 17.308 | 2.6786 | 54.3364 | 48.5147 | 24.2573 | 0.0219 | 1.0376 | 8.9624 |
| TQ150-105 | 1.5 | Active | 21.4286 | 16.667 | 2.6786 | 54.4059 | 48.5767 | 24.2884 | 0.0229 | 1.039 | 8.961 |
| TQ150-110 | 1.5 | Active | 20.4545 | 16.0714 | 2.6786 | 54.4819 | 48.6445 | 24.3223 | 0.0238 | 1.0404 | 8.9596 |
| TQ150-115 | 1.5 | Active | 19.5652 | 15.517 | 2.6786 | 54.5625 | 48.7165 | 24.3583 | 0.0248 | 1.042 | 8.958 |
| TQ150-120 | 1.5 | Active | 18.75 | 15 | 2.6786 | 54.6369 | 48.783 | 24.3915 | 0.0257 | 1.0434 | 8.9566 |
| TQ150-125 | 1.5 | Active | 18 | 14.5161 | 2.6786 | 54.72 | 48.8572 | 24.4286 | 0.0267 | 1.045 | 8.955 |
| TQ150-130 | 1.5 | Active | 17.308 | 14.0625 | 2.6786 | 54.8088 | 48.9364 | 24.4682 | 0.0276 | 1.0467 | 8.9533 |
| TQ150-135 | 1.5 | Active | 16.667 | 13.6366 | 2.6786 | 54.8916 | 49.0104 | 24.5052 | 0.0286 | 1.0482 | 8.9518 |
| TQ150-140 | 1.5 | Active | 16.0714 | 13.2357 | 2.6786 | 54.9746 | 49.0845 | 24.5422 | 0.0295 | 1.0498 | 8.9502 |
| TQ150-145 | 1.5 | Active | 15.517 | 12.8571 | 2.6786 | 55.0751 | 49.1742 | 24.5871 | 0.0305 | 1.0517 | 8.9483 |
| TQ150-150 | 1.5 | Active | 15 | 12.5 | 2.6786 | 55.1784 | 49.2665 | 24.6332 | 0.0315 | 1.0537 | 8.9463 |
| TQ150-155 | 1.5 | Active | 14.5161 | 12.1625 | 2.6786 | 55.2699 | 49.3481 | 24.6741 | 0.0324 | 1.0555 | 8.9445 |
| TQ150-160 | 1.5 | Active | 14.0625 | 11.842 | 2.6786 | 55.3904 | 49.4557 | 24.7278 | 0.0334 | 1.0578 | 8.9422 |
| TQ150-165 | 1.5 | Active | 13.6366 | 11.5384 | 2.6786 | 55.5029 | 49.5561 | 24.7781 | 0.0343 | 1.0599 | 8.9401 |
| TQ150-170 | 1.5 | Active | 13.2357 | 11.25 | 2.6786 | 55.6179 | 49.6589 | 24.8294 | 0.0353 | 1.0621 | 8.9379 |
| TQ150-175 | 1.5 | Active | 12.8571 | 10.9759 | 2.6786 | 55.7144 | 49.745 | 24.8725 | 0.0362 | 1.0639 | 8.9361 |
| TQ150-180 | 1.5 | Active | 12.5 | 10.7143 | 2.6786 | 55.8443 | 49.861 | 24.9305 | 0.0372 | 1.0664 | 8.9336 |
| TQ150-185 | 1.5 | Active | 12.1625 | 10.4652 | 2.6786 | 55.9751 | 49.9778 | 24.9889 | 0.0381 | 1.0689 | 8.9311 |
| TQ150-190 | 1.5 | Active | 11.842 | 10.2277 | 2.6786 | 56.0748 | 50.0668 | 25.0334 | 0.0391 | 1.0708 | 8.9292 |
| TQ150-195 | 1.5 | Active | 11.5384 | 10 | 2.6786 | 56.2246 | 50.2005 | 25.1003 | 0.04 | 1.0737 | 8.9263 |
| TQ150-200 | 1.5 | Active | 11.25 | 9.783 | 2.6786 | 56.3429 | 50.3062 | 25.1531 | 0.041 | 1.0759 | 8.9241 |
| TQ150-205 | 1.5 | Active | 10.9759 | 9.5741 | 2.6786 | 56.5277 | 50.4712 | 25.2356 | 0.042 | 1.0795 | 8.9205 |
| TQ150-210 | 1.5 | Active | 10.7143 | 9.375 | 2.6786 | 56.6441 | 50.5751 | 25.2876 | 0.0429 | 1.0817 | 8.9183 |
| TQ150-215 | 1.5 | Active | 10.4652 | 9.1839 | 2.6786 | 56.7807 | 50.6971 | 25.3485 | 0.0438 | 1.0843 | 8.9157 |
| TQ150-220 | 1.5 | Active | 10.2277 | 9 | 2.6786 | 56.959 | 50.8562 | 25.4281 | 0.0448 | 1.0877 | 8.9123 |
| TQ150-225 | 1.5 | Active | 10 | 8.8232 | 2.6786 | 57.1155 | 50.996 | 25.498 | 0.0458 | 1.0907 | 8.9093 |
| TQ150-230 | 1.5 | Active | 9.783 | 8.6536 | 2.6786 | 57.2926 | 51.1541 | 25.5771 | 0.0468 | 1.0941 | 8.9059 |
| TQ150-235 | 1.5 | Active | 9.5741 | 8.4902 | 2.6786 | 57.4283 | 51.2753 | 25.6376 | 0.0477 | 1.0967 | 8.9033 |
| TQ150-240 | 1.5 | Active | 9.375 | 8.333 | 2.6786 | 57.6089 | 51.4365 | 25.7182 | 0.0486 | 1.1001 | 8.8999 |
| TQ150-245 | 1.5 | Active | 9.1839 | 8.1821 | 2.6786 | 57.7549 | 51.5668 | 25.7834 | 0.0496 | 1.1029 | 8.8971 |
| TQ150-250 | 1.5 | Active | 9 | 8.0357 | 2.567 | 52.8579 | 47.1946 | 23.5973 | 0.0426 | 1.0533 | 8.9467 |
| TQ150-255 | 1.5 | Active | 8.8232 | 7.8946 | 2.567 | 52.9993 | 47.3208 | 23.6604 | 0.0434 | 1.0561 | 8.9439 |
| TQ150-260 | 1.5 | Active | 8.6536 | 7.7589 | 2.567 | 53.1292 | 47.4368 | 23.7184 | 0.0442 | 1.0587 | 8.9413 |
| TQ150-265 | 1.5 | Active | 8.4902 | 7.6268 | 2.567 | 53.325 | 47.6116 | 23.8058 | 0.045 | 1.0626 | 8.9374 |
| TQ150-270 | 1.5 | Active | 8.333 | 7.5 | 2.567 | 53.4691 | 47.7403 | 23.8702 | 0.0458 | 1.0655 | 8.9345 |
| TQ150-275 | 1.5 | Active | 8.1821 | 7.3768 | 2.4554 | 48.7459 | 43.5231 | 21.7615 | 0.0391 | 1.0155 | 8.9845 |
| TQ150-280 | 1.5 | Active | 8.0357 | 7.258 | 2.4554 | 48.8532 | 43.6189 | 21.8094 | 0.0397 | 1.0177 | 8.9823 |
| TQ150-285 | 1.5 | Active | 7.8946 | 7.1429 | 2.4554 | 48.9897 | 43.7408 | 21.8704 | 0.0404 | 1.0206 | 8.9794 |
| TQ150-290 | 1.5 | Active | 7.7589 | 7.0312 | 2.4554 | 49.1613 | 43.894 | 21.947 | 0.0411 | 1.0242 | 8.9758 |
| TQ150-295 | 1.5 | Active | 7.6268 | 6.9232 | 2.4554 | 49.2618 | 43.9838 | 21.9919 | 0.0417 | 1.0263 | 8.9737 |
| TQ150-300 | 1.5 | Active | 7.5 | 6.8179 | 2.4554 | 49.4741 | 44.1733 | 22.0866 | 0.0424 | 1.0307 | 8.9693 |
| TQ225-100 | 2.25 | Active | 22.5 | 15.517 | 2.6786 | 81.6828 | 72.9311 | 36.4655 | 0.0526 | 1.5596 | 8.4404 |
| TQ225-105 | 2.25 | Active | 21.4286 | 15 | 2.6786 | 81.789 | 73.0259 | 36.513 | 0.0547 | 1.5617 | 8.4383 |
| TQ225-110 | 2.25 | Active | 20.4545 | 14.5161 | 2.6786 | 81.9051 | 73.1296 | 36.5648 | 0.0568 | 1.5639 | 8.4361 |
| TQ225-115 | 2.25 | Active | 19.5652 | 14.0625 | 2.6786 | 82.025 | 73.2366 | 36.6183 | 0.059 | 1.5662 | 8.4338 |
| TQ225-120 | 2.25 | Active | 18.75 | 13.6366 | 2.6786 | 82.1455 | 73.3442 | 36.6721 | 0.0611 | 1.5685 | 8.4315 |

… (299 more rows in the original file)

**Sheet: Servo**

| Moving mass, blade stiffness, drive current |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| The blades are chosen so their stiffness carries most of the inertia force. Force from the motor = \|stiffness − mass × ω²\| × amplitude, plus cutting force. |   |   |   |   |   |   |   |   |
| Selected parts |   |   |   |   |   |   |   |   |
| Force constant | 3.6 | N/A |   |   |   |   |   |   |
| Coil resistance | 2.4 | Ω |   |   |   |   |   |   |
| Share of coil heat entering the body | 1 |   |   |   |   |   |   |   |
| Sensor range ± | 125 | µm |   |   |   |   |   |   |
| Tip to sensor target along Z | 24 | mm |   |   |   |   |   |   |
| Sensor height off the tool axis | 16 | mm |   |   |   |   |   |   |
| Sensor fits the pocket? | Yes |   |   |   |   |   |   |   |
| Front clearance of the tool | 10 | deg |   |   |   |   |   |   |
| Moving mass |   |   |   |   |   |   |   |   |
| Body, holder, tool, fasteners | 120 | g | SK-4471 table A |   |   |   |   |   |
| Motor moving part | 36 | g |   |   |   |   |   |   |
| Sensor target | 12 | g |   |   |   |   |   |   |
| Blades, effective | 3.8553 | g | 13/35 of the free length (clamped-guided beam) plus the clamped end on the body |   |   |   |   |   |
| Total moving mass | 0.1719 | kg | Controls table holds for 0.15 to 0.45 kg |   |   |   |   |   |
| Blades |   |   |   |   |   |   |   |   |
| Stiffness of four blades | 64.1441 | N/mm | Clamped-guided beam: 12EI/L³ each |   |   |   |   |   |
| Stiffness at thick limit | 69.1754 | N/mm |   |   |   |   |   |   |
| Stiffness at thin limit | 59.363 | N/mm |   |   |   |   |   |   |
| Natural frequency on the blades | 97.2338 | Hz | Drive current is lowest when twice the spindle speed is near this frequency |   |   |   |   |   |
| First parasitic mode (FE) | 2250 | Hz | 15 % taken off for heavier motors |   |   |   |   |   |
| Parasitic mode clear of limit? | Yes |   |   |   |   |   |   |   |
| Peak blade stress at largest amplitude | 36.9488 | MPa | 3Etδ/L² |   |   |   |   |   |
| Stress / tensile strength | 0.022 |   | Allowed: see Inputs section 8 |   |   |   |   |   |
| Cycles in the blade life | 8,014,584,124.87 |   | Two per spindle revolution, R7 volume, all three passes |   |   |   |   |   |
| Current limit |   |   |   |   |   |   |   |   |
| Allowed peak in normal cutting | 1.28 | A | 1.6 A less 20 % |   |   |   |   |   |
| Drive current, worst SKU of each family | Speed (rpm) | 2 × spindle (Hz) | Amplitude ± (µm) | Motion force (N) | Motion current (A pk) | With cutting force (A pk) | Worst part tolerance (A pk) | Nominal within limit? |
| Flat datum adds the static blade force of the one-sided offset. Worst tolerance = force constant −5 % and blade thickness at the worse limit. |   |   |   |   |   |   |   |   |
| 1.50 D | 4800 | 160 | 25.7834 | 2.8243 | 0.7845 | 0.8679 | 0.9496 | Yes |
| 2.25 D | 4800 | 160 | 38.8616 | 4.2569 | 1.1825 | 1.2658 | 1.3868 | Yes |
| 3.00 D | 2125 | 70.8333 | 52.0968 | 1.5683 | 0.4356 | 0.519 | 0.6229 | Yes |
| 3.75 D | 2125 | 70.8333 | 65.4497 | 1.9703 | 0.5473 | 0.6306 | 0.7601 | Yes |
| 4.50 D | 1775 | 59.1667 | 78.9864 | 3.1905 | 0.8863 | 0.9696 | 1.1368 | Yes |
| 5.25 D | 1775 | 59.1667 | 92.6621 | 3.7429 | 1.0397 | 1.123 | 1.3185 | Yes |
| 6.00 D | 1775 | 59.1667 | 106.542 | 4.3036 | 1.1954 | 1.2788 | 1.5028 | Yes |
| Acceptance window for the measured blade stiffness (both tight families inside the limit) |   |   |   |   |   |   |   |   |
| Measured force constant (N/A) | Lowest k, 2.25 D, no cutting force (N/mm) | Highest k, 6.00 D, no cutting force (N/mm) | Lowest k, with cutting force | Highest k, with cutting force |   |   |   |   |
| 3.42 | 61.0393 | 64.8387 | 68.759 | 62.0229 |   |   |   |   |
| 3.5 | 58.4043 | 65.7998 | 66.124 | 62.984 |   |   |   |   |
| 3.6 | 55.1106 | 67.0012 | 62.8302 | 64.1854 |   |   |   |   |
| 3.7 | 51.8168 | 68.2026 | 59.5365 | 65.3868 |   |   |   |   |
| 3.78 | 49.1818 | 69.1637 | 56.9015 | 66.348 |   |   |   |   |
| Where the lowest k is above the highest k, no blade satisfies both families with the full 0.3 N cutting force and the reserve has to give. That is why the force constant and stiffness are measured before the blades are fitted for good. Trimming blade width lowers k in proportion. |   |   |   |   |   |   |   |   |

**Sheet: FormBudget**

| Form error budget |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Worst SKU (largest amplitude) of each family. µm peak to valley, over the full dry optic. Lathe warm unless marked cold. |   |   |   |   |   |   |   |   |
| Pitch error, fraction of amplitude | 0.0002 | µrad/µm × mm. Full value is carried unless the correction is switched on in Inputs |   |   |   |   |   |   |
| Sensor non-linearity, µm PV | 0.05 | ± fraction of full range, taken at full value for every stroke |   |   |   |   |   |   |
|   | 1.50 D | 2.25 D | 3.00 D | 3.75 D | 4.50 D | 5.25 D | 6.00 D | How it is worked out |
| Speed (rpm) | 4800 | 4800 | 2125 | 2125 | 1775 | 1775 | 1775 |   |
| 2 × spindle (Hz) | 160 | 160 | 70.8333 | 70.8333 | 59.1667 | 59.1667 | 59.1667 | The toric has two highs and two lows per turn |
| Amplitude ± (µm) | 25.7834 | 38.8616 | 52.0968 | 65.4497 | 78.9864 | 92.6621 | 106.542 | Sheet Stroke |
| Compliance of L-07, warm (µm/N) | 0.0097 | 0.0097 | 0.0486 | 0.0486 | 0.0386 | 0.0386 | 0.0386 | Tap test run 2 |
| Reaction force on the tool post (N) | 4.4782 | 6.7497 | 1.7734 | 2.228 | 1.876 | 2.2008 | 2.5305 | Moving mass × ω² × amplitude. Blades do not change it |
| A1  Lathe yields to the reaction force | 0.0871 | 0.1312 | 0.1725 | 0.2167 | 0.1447 | 0.1698 | 0.1952 | 2 × force × compliance. The tool sensor cannot see this |
| A2  Servo following error | 0.1026 | 0.1547 | 0.0416 | 0.0523 | 0.0432 | 0.0507 | 0.0582 | 2 × amplitude × table value, linear interpolation |
| A3  Sensor pitch (Abbe) error | 0.0124 | 0.0187 | 0.025 | 0.0314 | 0.0379 | 0.0445 | 0.0511 | Sensor sits 16 mm below the tool axis |
| A4  Sensor non-linearity | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 | Repeats with position, so locked to 2 per turn |
| Sum A: locked to 2 per turn, added straight | 0.2521 | 0.3545 | 0.2891 | 0.3504 | 0.2758 | 0.3149 | 0.3546 | R3: phases between them not measured |
| B   4-per-turn part: lathe plus following | 0.0055 | 0.0128 | 0.0017 | 0.0028 | 0.0065 | 0.0091 | 0.0122 | Different harmonic, so root-sum-square. Added straight within itself |
| C   L-07 with a fixed tool | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | 0.16 | AR-2207 |
| D   Jitter, ±3 sigma | 0.0133 | 0.0133 | 0.0133 | 0.0133 | 0.0133 | 0.0133 | 0.0133 | Sheet Roughness |
| FORM ERROR, lathe warm | 0.2989 | 0.3894 | 0.3307 | 0.3854 | 0.3192 | 0.3536 | 0.3894 | √(A² + B² + C² + D²) |
| Margin to limit | 0.1011 | 0.0106 | 0.0693 | 0.0146 | 0.0808 | 0.0464 | 0.0106 | URS R2 |
| Meets R2? | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| Form error, lathe cold (first start) | 0.3109 | 0.4089 | 0.3248 | 0.3778 | 0.3176 | 0.3517 | 0.3873 | Same, with tap test run 1 |
| Meets R2 cold? | Yes | No | Yes | Yes | Yes | Yes | Yes |   |
| Form error warm, pitch corrected | 0.2896 | 0.3742 | 0.3112 | 0.3599 | 0.2902 | 0.3185 | 0.348 | In reserve, not claimed: one fixed scale factor |
| Form error cold, pitch corrected | 0.3014 | 0.3935 | 0.3055 | 0.3524 | 0.2887 | 0.3167 | 0.346 | In reserve, not claimed |
| Form error warm, B added straight | 0.3035 | 0.4009 | 0.3322 | 0.3879 | 0.3248 | 0.3616 | 0.4004 | Stricter reading of R3, for information |
| Reaction phase to force at 2× (deg) | -171.5 | -171.5 | -4.8 | -4.8 | -3.7 | -3.7 | -3.7 | Tap test run 2. In phase below the mode, opposed above it |
| SKUs over the limit, lathe warm | 0 |   |   |   |   |   |   |   |
| SKUs over the limit, lathe cold | 11 |   |   |   |   |   |   |   |
| What the same parts would do at the 3,000 rpm target |   |   |   |   |   |   |   |   |
|   | 1.50 D | 2.25 D | 3.00 D | 3.75 D | 4.50 D | 5.25 D | 6.00 D |   |
| Form error at the URS target speed, warm (µm PV) | 1.1801 | 1.7442 | 2.3169 | 2.8954 | 3.4822 | 4.0753 | 4.6774 |   |
| Times the limit | 2.9502 | 4.3605 | 5.7922 | 7.2385 | 8.7056 | 10.1883 | 11.6935 |   |

**Sheet: Roughness**

| Roughness of the toric side |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Feed cusps and servo jitter, root-sum-square (URS R4). Sensor noise is white, so it grows with the square root of bandwidth. |   |   |   |   |   |   |   |   |   |
| Feed cusp Ra | 2.3094 | nm |   |   |   |   |   |   |   |
| Jitter, rms | 2.2249 | nm |   |   |   |   |   |   |   |
| Jitter as Ra | 1.7754 | nm |   |   |   |   |   |   |   |
| Total | 2.913 | nm Ra. Meets R4 |   |   |   |   |   |   |   |
| Largest feed that meets R4 | 6.1397 | µm/rev |   |   |   |   |   |   |   |
| All six sensors at the chosen finish feed |   |   |   |   |   |   |   |   |   |
| Sensor | Range ± (µm) | Needed ± on Mean datum (µm) | Needed on Flat datum (µm) | Jitter (nm rms) | Jitter (nm Ra) | Total with feed (nm Ra) | Non-linearity (µm PV) | Fits front pocket | Verdict |
| Kestrel CP-100 | 100 | 106.542 | 213.084 | 1.4832 | 1.1836 | 2.5951 | 0.04 | Yes | Range too short for 6.00 D |
| Kestrel CP-125 | 125 | 106.542 | 213.084 | 2.2249 | 1.7754 | 2.913 | 0.05 | Yes | Meets R4 and range |
| Kestrel CP-250 | 250 | 106.542 | 213.084 | 6.6746 | 5.3263 | 5.8054 | 0.1 | Yes | Too noisy |
| Ostrander EC-5 | 250 | 106.542 | 213.084 | 18.5405 | 14.7953 | 14.9745 | 0.5 | Yes | Too noisy |
| Ostrander LT-05 | 500 | 106.542 | 213.084 | 29.6648 | 23.6725 | 23.7849 | 1 | No | Too noisy |
| Veritas LE-20 | 5000 | 106.542 | 213.084 | 0.3708 | 6.7777 | 7.1604 | 0.04 | No | Too noisy |
| Finish feed against roughness, selected sensor |   |   |   |   |   |   |   |   |   |
| Feed (µm/rev) | Cusp (nm Ra) | Total (nm Ra) | Meets R4? |   |   |   |   |   |   |
| 4 | 1.0264 | 2.0508 | Yes |   |   |   |   |   |   |
| 5 | 1.6038 | 2.3925 | Yes |   |   |   |   |   |   |
| 5.5 | 1.9405 | 2.6302 | Yes |   |   |   |   |   |   |
| 5.8 | 2.158 | 2.7945 | Yes |   |   |   |   |   |   |
| 6 | 2.3094 | 2.913 | Yes |   |   |   |   |   |   |
| 6.1 | 2.387 | 2.9749 | Yes |   |   |   |   |   |   |
| 6.2 | 2.4659 | 3.0386 | No |   |   |   |   |   |   |
| 6.5 | 2.7103 | 3.2401 | No |   |   |   |   |   |   |
| 7 | 3.1433 | 3.6101 | No |   |   |   |   |   |   |
| 8 | 4.1056 | 4.473 | No |   |   |   |   |   |   |
| The optical encoder also has ±12 nm error inside every 4 µm of travel. It is treated here as ripple the servo follows (rms = 12/√2), which is true near the turn-round points and near lens centre. |   |   |   |   |   |   |   |   |   |

**Sheet: Thermal**

| Thermal growth between tool tip and sensor |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Steady running on one SKU (R8). Heat made in a moving coil goes into the body. Averaged over the 14 min warm-up time, so the mean over one lens cycle is used. |   |   |   |   |   |   |   |   |
|   | 1.50 D | 2.25 D | 3.00 D | 3.75 D | 4.50 D | 5.25 D | 6.00 D | Note |
| Motion current at lens edge (A pk) | 0.7845 | 1.1825 | 0.4356 | 0.5473 | 0.8863 | 1.0397 | 1.1954 | Sheet Servo |
| Steady current from cutting force (A) | 0.0833 | 0.0833 | 0.0833 | 0.0833 | 0.0833 | 0.0833 | 0.0833 | 0.3 N taken in all passes |
| Share of edge heating over one pass | 0.2683 | 0.2683 | 0.2683 | 0.2683 | 0.2683 | 0.2683 | 0.2683 | Amplitude falls with r², heat with r⁴; constant over the lead-in |
| Seconds in the cut | 12.2024 | 12.2024 | 27.563 | 27.563 | 32.998 | 32.998 | 32.998 |   |
| Seconds per lens on L-07 | 36.2024 | 36.2024 | 51.563 | 51.563 | 56.998 | 56.998 | 56.998 | Cut, retracts and 19.5 s other work |
| Mean coil heat (W) | 0.0724 | 0.1574 | 0.0416 | 0.0605 | 0.156 | 0.2111 | 0.276 |   |
| Mean heat into the body (W) | 0.0724 | 0.1574 | 0.0416 | 0.0605 | 0.156 | 0.2111 | 0.276 |   |
| Body temperature rise (K) | 0.4707 | 1.0228 | 0.2702 | 0.393 | 1.0143 | 1.3724 | 1.7941 | × 6.5 K/W |
| Growth, tip to sensor (µm) | 0.2879 | 0.6257 | 0.1653 | 0.2404 | 0.6205 | 0.8395 | 1.0975 | × 23.6 µm/m/K × distance, plus 8 % |
| Meets R8? | Yes | Yes | Yes | Yes | Yes | Yes | Yes |   |
| Growth with worst part tolerances (µm) | 0.3453 | 0.7529 | 0.2353 | 0.3486 | 0.8582 | 1.1651 | 1.5266 | Force constant −5 %, blade at worse limit |
| Growth if the other pocket were used (µm) | 1.1516 | 2.5026 | 0.6612 | 0.9616 | 2.4819 | 3.3579 | 4.3899 |   |
| Motion force, rms over the lens cycle (N) | 0.6253 | 0.9218 | 0.4738 | 0.5714 | 0.918 | 1.0678 | 1.2208 | For comparison with the motor rating. The rating assumes a heat-sink plate this design does not have |
| Coil rise if all coil heat crosses the body (K) | 0.4707 | 1.0228 | 0.2702 | 0.393 | 1.0143 | 1.3724 | 1.7941 | Coil is cool; growth, not coil temperature, is the limit |
| Idle means no current: on the Mean datum the blades are at rest at centre stroke. On the Flat datum the motor would have to hold a steady offset. |   |   |   |   |   |   |   |   |

**Sheet: Hours**

| L-07 hours for FY27 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| July 2026 to June 2027. Forecast is shipped lenses, so starts are higher by the yield. |   |   |   |   |   |   |   |   |
| Family (D) | Forecast, shipped | Lens starts | Share of starts | Speed (rpm) | Cut time, mean (s) | Time on L-07 (s) | Hours | Cut time within R5? |
| 1.5 | 130585 | 138920 | 0.3366 | 4800 | 16.6338 | 36.1338 | 1394.37 | Yes |
| 2.25 | 97105 | 103303 | 0.2503 | 4800 | 16.6359 | 36.1359 | 1036.93 | Yes |
| 3 | 65760 | 69957.4 | 0.1695 | 2125 | 31.9153 | 51.4153 | 999.135 | No |
| 3.75 | 41675 | 44335.1 | 0.1074 | 2125 | 31.9146 | 51.4146 | 633.186 | No |
| 4.5 | 27750 | 29521.3 | 0.0715 | 1775 | 37.3206 | 56.8206 | 465.949 | No |
| 5.25 | 15440 | 16425.5 | 0.0398 | 1775 | 37.3135 | 56.8135 | 259.22 | No |
| 6 | 9685 | 10303.2 | 0.025 | 1775 | 37.3201 | 56.8201 | 162.619 | No |
| Total / weighted mean | 388000 | 412766 | 1 |   | 23.6844 | 43.1844 | 4951.41 |   |
| Hours available | 5000 |   |   |   |   |   |   |   |
| Hours left | 48.5924 |   |   |   |   |   |   |   |
| Hours left, share | 0.0097 |   |   |   |   |   |   |   |
| Mean cut time that R7 allows (s) | 24.1082 |   |   |   |   |   |   |   |
| Hours if every lens took the R5 time | 5044.92 |   |   |   |   |   |   |   |
| Extra shipped lenses the hours left could carry | 3807.78 |   |   |   |   |   |   |   |
| Mean seconds per lens worth of hours left | 0.4238 |   |   |   |   |   |   |   |
| If 2.25 D had to run below the mode: speed (rpm) | 2475 |   |   |   |   |   |   |   |
| hours then | 5278.55 |   |   |   |   |   |   |   |
| hours short | 278.546 |   |   |   |   |   |   |   |
| One speed for all that meets form: speed (rpm) | 1775 |   |   |   |   |   |   |   |
| hours then | 6514.49 |   |   |   |   |   |   |   |
| Tool edges per year, selected tool | 158.756 |   |   |   |   |   |   |   |
| Tool edges per year, DT-500-05 | 121.402 |   |   |   |   |   |   |   |

**Sheet: Recipe**

| Cutting recipe, every Active and Launch SKU |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row per SKU. Speed comes from the family table in Inputs; type over column G to try one SKU. Main recipe columns are A to N; working columns are to the right. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set the slide path to the mean of the two meridians and the tool to ± the amplitude shown. Form error: warm = after 4 h running, cold = first start. Both from the February tap test. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SKU | Cyl. (D) | Status | Dry departure (µm) | Tool amplitude ± (µm) | Start radius, dry (mm) | Spindle (rpm) | Finish feed (µm/rev) | Form error, warm (µm PV) | Form error, cold (µm PV) | Cut time, 3 passes (s) | Current (A pk) | Thermal growth (µm) | All limits met warm? | Optic radius (mm) | 2 × spindle (Hz) |
| TQ150-100 | 1.5 | Active | 48.5147 | 24.2573 | 2.9286 | 4800 | 6 | 0.2888 | 0.3 | 16.7024 | 0.8214 | 0.2574 | Yes | 2.6786 | 160 |
| TQ150-105 | 1.5 | Active | 48.5767 | 24.2884 | 2.9286 | 4800 | 6 | 0.289 | 0.3002 | 16.7024 | 0.8224 | 0.258 | Yes | 2.6786 | 160 |
| TQ150-110 | 1.5 | Active | 48.6445 | 24.3223 | 2.9286 | 4800 | 6 | 0.2893 | 0.3005 | 16.7024 | 0.8234 | 0.2587 | Yes | 2.6786 | 160 |
| TQ150-115 | 1.5 | Active | 48.7165 | 24.3583 | 2.9286 | 4800 | 6 | 0.2895 | 0.3007 | 16.7024 | 0.8245 | 0.2594 | Yes | 2.6786 | 160 |
| TQ150-120 | 1.5 | Active | 48.783 | 24.3915 | 2.9286 | 4800 | 6 | 0.2897 | 0.301 | 16.7024 | 0.8255 | 0.26 | Yes | 2.6786 | 160 |
| TQ150-125 | 1.5 | Active | 48.8572 | 24.4286 | 2.9286 | 4800 | 6 | 0.29 | 0.3012 | 16.7024 | 0.8266 | 0.2607 | Yes | 2.6786 | 160 |
| TQ150-130 | 1.5 | Active | 48.9364 | 24.4682 | 2.9286 | 4800 | 6 | 0.2902 | 0.3015 | 16.7024 | 0.8279 | 0.2615 | Yes | 2.6786 | 160 |
| TQ150-135 | 1.5 | Active | 49.0104 | 24.5052 | 2.9286 | 4800 | 6 | 0.2905 | 0.3018 | 16.7024 | 0.829 | 0.2622 | Yes | 2.6786 | 160 |
| TQ150-140 | 1.5 | Active | 49.0845 | 24.5422 | 2.9286 | 4800 | 6 | 0.2907 | 0.302 | 16.7024 | 0.8301 | 0.263 | Yes | 2.6786 | 160 |
| TQ150-145 | 1.5 | Active | 49.1742 | 24.5871 | 2.9286 | 4800 | 6 | 0.291 | 0.3023 | 16.7024 | 0.8315 | 0.2638 | Yes | 2.6786 | 160 |
| TQ150-150 | 1.5 | Active | 49.2665 | 24.6332 | 2.9286 | 4800 | 6 | 0.2913 | 0.3027 | 16.7024 | 0.8329 | 0.2647 | Yes | 2.6786 | 160 |
| TQ150-155 | 1.5 | Active | 49.3481 | 24.6741 | 2.9286 | 4800 | 6 | 0.2916 | 0.303 | 16.7024 | 0.8341 | 0.2655 | Yes | 2.6786 | 160 |
| TQ150-160 | 1.5 | Active | 49.4557 | 24.7278 | 2.9286 | 4800 | 6 | 0.2919 | 0.3033 | 16.7024 | 0.8358 | 0.2666 | Yes | 2.6786 | 160 |
| TQ150-165 | 1.5 | Active | 49.5561 | 24.7781 | 2.9286 | 4800 | 6 | 0.2923 | 0.3037 | 16.7024 | 0.8373 | 0.2676 | Yes | 2.6786 | 160 |
| TQ150-170 | 1.5 | Active | 49.6589 | 24.8294 | 2.9286 | 4800 | 6 | 0.2926 | 0.3041 | 16.7024 | 0.8388 | 0.2686 | Yes | 2.6786 | 160 |
| TQ150-175 | 1.5 | Active | 49.745 | 24.8725 | 2.9286 | 4800 | 6 | 0.2929 | 0.3044 | 16.7024 | 0.8402 | 0.2695 | Yes | 2.6786 | 160 |
| TQ150-180 | 1.5 | Active | 49.861 | 24.9305 | 2.9286 | 4800 | 6 | 0.2933 | 0.3048 | 16.7024 | 0.8419 | 0.2706 | Yes | 2.6786 | 160 |
| TQ150-185 | 1.5 | Active | 49.9778 | 24.9889 | 2.9286 | 4800 | 6 | 0.2936 | 0.3052 | 16.7024 | 0.8437 | 0.2718 | Yes | 2.6786 | 160 |
| TQ150-190 | 1.5 | Active | 50.0668 | 25.0334 | 2.9286 | 4800 | 6 | 0.2939 | 0.3055 | 16.7024 | 0.8451 | 0.2727 | Yes | 2.6786 | 160 |
| TQ150-195 | 1.5 | Active | 50.2005 | 25.1003 | 2.9286 | 4800 | 6 | 0.2944 | 0.306 | 16.7024 | 0.8471 | 0.274 | Yes | 2.6786 | 160 |
| TQ150-200 | 1.5 | Active | 50.3062 | 25.1531 | 2.9286 | 4800 | 6 | 0.2947 | 0.3064 | 16.7024 | 0.8487 | 0.2751 | Yes | 2.6786 | 160 |
| TQ150-205 | 1.5 | Active | 50.4712 | 25.2356 | 2.9286 | 4800 | 6 | 0.2953 | 0.307 | 16.7024 | 0.8512 | 0.2767 | Yes | 2.6786 | 160 |
| TQ150-210 | 1.5 | Active | 50.5751 | 25.2876 | 2.9286 | 4800 | 6 | 0.2956 | 0.3074 | 16.7024 | 0.8528 | 0.2778 | Yes | 2.6786 | 160 |
| TQ150-215 | 1.5 | Active | 50.6971 | 25.3485 | 2.9286 | 4800 | 6 | 0.296 | 0.3078 | 16.7024 | 0.8546 | 0.279 | Yes | 2.6786 | 160 |
| TQ150-220 | 1.5 | Active | 50.8562 | 25.4281 | 2.9286 | 4800 | 6 | 0.2965 | 0.3084 | 16.7024 | 0.8571 | 0.2806 | Yes | 2.6786 | 160 |
| TQ150-225 | 1.5 | Active | 50.996 | 25.498 | 2.9286 | 4800 | 6 | 0.297 | 0.3089 | 16.7024 | 0.8592 | 0.2821 | Yes | 2.6786 | 160 |
| TQ150-230 | 1.5 | Active | 51.1541 | 25.5771 | 2.9286 | 4800 | 6 | 0.2975 | 0.3094 | 16.7024 | 0.8616 | 0.2837 | Yes | 2.6786 | 160 |
| TQ150-235 | 1.5 | Active | 51.2753 | 25.6376 | 2.9286 | 4800 | 6 | 0.2979 | 0.3099 | 16.7024 | 0.8634 | 0.2849 | Yes | 2.6786 | 160 |
| TQ150-240 | 1.5 | Active | 51.4365 | 25.7182 | 2.9286 | 4800 | 6 | 0.2985 | 0.3105 | 16.7024 | 0.8659 | 0.2866 | Yes | 2.6786 | 160 |
| TQ150-245 | 1.5 | Active | 51.5668 | 25.7834 | 2.9286 | 4800 | 6 | 0.2989 | 0.3109 | 16.7024 | 0.8679 | 0.2879 | Yes | 2.6786 | 160 |
| TQ150-250 | 1.5 | Active | 47.1946 | 23.5973 | 2.817 | 4800 | 6 | 0.2846 | 0.2954 | 16.2374 | 0.8014 | 0.2407 | Yes | 2.567 | 160 |
| TQ150-255 | 1.5 | Active | 47.3208 | 23.6604 | 2.817 | 4800 | 6 | 0.285 | 0.2958 | 16.2374 | 0.8033 | 0.2419 | Yes | 2.567 | 160 |
| TQ150-260 | 1.5 | Active | 47.4368 | 23.7184 | 2.817 | 4800 | 6 | 0.2854 | 0.2962 | 16.2374 | 0.805 | 0.243 | Yes | 2.567 | 160 |
| TQ150-265 | 1.5 | Active | 47.6116 | 23.8058 | 2.817 | 4800 | 6 | 0.2859 | 0.2968 | 16.2374 | 0.8077 | 0.2446 | Yes | 2.567 | 160 |
| TQ150-270 | 1.5 | Active | 47.7403 | 23.8702 | 2.817 | 4800 | 6 | 0.2864 | 0.2973 | 16.2374 | 0.8097 | 0.2458 | Yes | 2.567 | 160 |
| TQ150-275 | 1.5 | Active | 43.5231 | 21.7615 | 2.7054 | 4800 | 6 | 0.2728 | 0.2826 | 15.7723 | 0.7455 | 0.2043 | Yes | 2.4554 | 160 |
| TQ150-280 | 1.5 | Active | 43.6189 | 21.8094 | 2.7054 | 4800 | 6 | 0.2731 | 0.2829 | 15.7723 | 0.747 | 0.2051 | Yes | 2.4554 | 160 |
| TQ150-285 | 1.5 | Active | 43.7408 | 21.8704 | 2.7054 | 4800 | 6 | 0.2735 | 0.2833 | 15.7723 | 0.7488 | 0.2062 | Yes | 2.4554 | 160 |
| TQ150-290 | 1.5 | Active | 43.894 | 21.947 | 2.7054 | 4800 | 6 | 0.274 | 0.2838 | 15.7723 | 0.7511 | 0.2075 | Yes | 2.4554 | 160 |
| TQ150-295 | 1.5 | Active | 43.9838 | 21.9919 | 2.7054 | 4800 | 6 | 0.2743 | 0.2842 | 15.7723 | 0.7525 | 0.2082 | Yes | 2.4554 | 160 |
| TQ150-300 | 1.5 | Active | 44.1733 | 22.0866 | 2.7054 | 4800 | 6 | 0.2749 | 0.2848 | 15.7723 | 0.7554 | 0.2098 | Yes | 2.4554 | 160 |
| TQ225-100 | 2.25 | Active | 72.9311 | 36.4655 | 2.9286 | 4800 | 6 | 0.3722 | 0.3904 | 16.7024 | 1.1929 | 0.5536 | Yes | 2.6786 | 160 |
| TQ225-105 | 2.25 | Active | 73.0259 | 36.513 | 2.9286 | 4800 | 6 | 0.3726 | 0.3907 | 16.7024 | 1.1944 | 0.5549 | Yes | 2.6786 | 160 |
| TQ225-110 | 2.25 | Active | 73.1296 | 36.5648 | 2.9286 | 4800 | 6 | 0.3729 | 0.3911 | 16.7024 | 1.1959 | 0.5564 | Yes | 2.6786 | 160 |
| TQ225-115 | 2.25 | Active | 73.2366 | 36.6183 | 2.9286 | 4800 | 6 | 0.3733 | 0.3915 | 16.7024 | 1.1976 | 0.558 | Yes | 2.6786 | 160 |
| TQ225-120 | 2.25 | Active | 73.3442 | 36.6721 | 2.9286 | 4800 | 6 | 0.3737 | 0.392 | 16.7024 | 1.1992 | 0.5596 | Yes | 2.6786 | 160 |
| TQ225-125 | 2.25 | Active | 73.4566 | 36.7283 | 2.9286 | 4800 | 6 | 0.3741 | 0.3924 | 16.7024 | 1.2009 | 0.5612 | Yes | 2.6786 | 160 |
| TQ225-130 | 2.25 | Active | 73.5905 | 36.7953 | 2.9286 | 4800 | 6 | 0.3746 | 0.3929 | 16.7024 | 1.2029 | 0.5632 | Yes | 2.6786 | 160 |
| TQ225-135 | 2.25 | Active | 73.7157 | 36.8578 | 2.9286 | 4800 | 6 | 0.375 | 0.3934 | 16.7024 | 1.2048 | 0.565 | Yes | 2.6786 | 160 |
| TQ225-140 | 2.25 | Active | 73.8332 | 36.9166 | 2.9286 | 4800 | 6 | 0.3754 | 0.3939 | 16.7024 | 1.2066 | 0.5668 | Yes | 2.6786 | 160 |
| TQ225-145 | 2.25 | Active | 73.9757 | 36.9879 | 2.9286 | 4800 | 6 | 0.376 | 0.3944 | 16.7024 | 1.2088 | 0.5689 | Yes | 2.6786 | 160 |
| TQ225-150 | 2.25 | Active | 74.1173 | 37.0587 | 2.9286 | 4800 | 6 | 0.3765 | 0.3949 | 16.7024 | 1.211 | 0.571 | Yes | 2.6786 | 160 |
| TQ225-155 | 2.25 | Active | 74.2583 | 37.1291 | 2.9286 | 4800 | 6 | 0.377 | 0.3955 | 16.7024 | 1.2131 | 0.5731 | Yes | 2.6786 | 160 |
| TQ225-160 | 2.25 | Active | 74.3991 | 37.1996 | 2.9286 | 4800 | 6 | 0.3775 | 0.396 | 16.7024 | 1.2152 | 0.5752 | Yes | 2.6786 | 160 |
| TQ225-165 | 2.25 | Active | 74.5662 | 37.2831 | 2.9286 | 4800 | 6 | 0.3781 | 0.3967 | 16.7024 | 1.2178 | 0.5776 | Yes | 2.6786 | 160 |
| TQ225-170 | 2.25 | Active | 74.7265 | 37.3632 | 2.9286 | 4800 | 6 | 0.3786 | 0.3973 | 16.7024 | 1.2202 | 0.58 | Yes | 2.6786 | 160 |

… (231 more rows and more columns in the original file)

**Sheet: SpeedSweep**

| Form error against spindle speed |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Selected configuration, worst SKU of each family, lathe warm. Shows why no single speed works. |   |   |   |   |   |   |   |   |   |   |   |   |
| Speed (rpm) | 1.50 D | 2.25 D | 3.00 D | 3.75 D | 4.50 D | 5.25 D | 6.00 D | 2× (Hz) | Compl. 2× | Compl. 4× | Follow 2× | Follow 4× |
| 1200 | 0.1822 | 0.1916 | 0.2024 | 0.2143 | 0.2273 | 0.2413 | 0.2562 | 40 | 0.0315 | 0.0641 | 0.0001 | 0.0005 |
| 1250 | 0.1832 | 0.1934 | 0.205 | 0.2179 | 0.232 | 0.2471 | 0.2631 | 41.6667 | 0.0314 | 0.0736 | 0.0001 | 0.0005 |
| 1300 | 0.1846 | 0.1957 | 0.2085 | 0.2227 | 0.2382 | 0.2548 | 0.2724 | 43.3333 | 0.0322 | 0.0865 | 0.0001 | 0.0006 |
| 1350 | 0.1859 | 0.198 | 0.2119 | 0.2273 | 0.2441 | 0.2621 | 0.2812 | 45 | 0.0325 | 0.107 | 0.0002 | 0.0006 |
| 1400 | 0.1873 | 0.2004 | 0.2155 | 0.2323 | 0.2506 | 0.27 | 0.2907 | 46.6667 | 0.0329 | 0.1404 | 0.0002 | 0.0007 |
| 1450 | 0.189 | 0.2034 | 0.2201 | 0.2385 | 0.2586 | 0.28 | 0.3027 | 48.3333 | 0.0339 | 0.2032 | 0.0002 | 0.0007 |
| 1500 | 0.1905 | 0.2061 | 0.2242 | 0.2442 | 0.266 | 0.2893 | 0.3142 | 50 | 0.0341 | 0.3049 | 0.0002 | 0.0008 |
| 1550 | 0.1925 | 0.2096 | 0.2294 | 0.2512 | 0.2749 | 0.3003 | 0.3271 | 51.6667 | 0.0352 | 0.2815 | 0.0002 | 0.0008 |
| 1600 | 0.1943 | 0.2128 | 0.2341 | 0.2574 | 0.2827 | 0.3095 | 0.3376 | 53.3333 | 0.0356 | 0.174 | 0.0002 | 0.0009 |
| 1650 | 0.1965 | 0.2167 | 0.2398 | 0.2651 | 0.2924 | 0.3211 | 0.3513 | 55 | 0.0365 | 0.1147 | 0.0002 | 0.0009 |
| 1700 | 0.1988 | 0.2206 | 0.2456 | 0.2729 | 0.3021 | 0.333 | 0.3652 | 56.6667 | 0.0372 | 0.0834 | 0.0003 | 0.001 |
| 1750 | 0.2015 | 0.2253 | 0.2525 | 0.2821 | 0.3138 | 0.3471 | 0.3818 | 58.3333 | 0.0383 | 0.0646 | 0.0003 | 0.0011 |
| 1800 | 0.2048 | 0.2311 | 0.2611 | 0.2936 | 0.3283 | 0.3646 | 0.4024 | 60 | 0.04 | 0.0509 | 0.0003 | 0.0011 |
| 1850 | 0.2079 | 0.2366 | 0.2691 | 0.3043 | 0.3417 | 0.3808 | 0.4213 | 61.6667 | 0.0409 | 0.0426 | 0.0003 | 0.0012 |
| 1900 | 0.2108 | 0.2417 | 0.2765 | 0.3141 | 0.354 | 0.3955 | 0.4386 | 63.3333 | 0.0413 | 0.0358 | 0.0003 | 0.0013 |
| 1950 | 0.2148 | 0.2485 | 0.2864 | 0.3272 | 0.3704 | 0.4152 | 0.4616 | 65 | 0.0426 | 0.0303 | 0.0003 | 0.0013 |
| 2000 | 0.2189 | 0.2557 | 0.2969 | 0.341 | 0.3876 | 0.4359 | 0.4857 | 66.6667 | 0.0439 | 0.026 | 0.0004 | 0.0014 |
| 2050 | 0.2236 | 0.2637 | 0.3085 | 0.3564 | 0.4067 | 0.4587 | 0.5124 | 68.3333 | 0.0454 | 0.0229 | 0.0004 | 0.0015 |
| 2100 | 0.2289 | 0.2729 | 0.3217 | 0.3736 | 0.428 | 0.4842 | 0.5421 | 70 | 0.0471 | 0.0199 | 0.0004 | 0.0015 |
| 2150 | 0.2353 | 0.2837 | 0.3372 | 0.394 | 0.4532 | 0.5143 | 0.577 | 71.6667 | 0.0493 | 0.0176 | 0.0004 | 0.0016 |
| 2200 | 0.2419 | 0.295 | 0.3533 | 0.4148 | 0.479 | 0.545 | 0.6127 | 73.3333 | 0.0513 | 0.0157 | 0.0004 | 0.0017 |
| 2250 | 0.2496 | 0.3079 | 0.3716 | 0.4387 | 0.5084 | 0.5799 | 0.6532 | 75 | 0.0538 | 0.014 | 0.0004 | 0.0018 |
| 2300 | 0.2597 | 0.3248 | 0.3955 | 0.4695 | 0.5463 | 0.6249 | 0.7054 | 76.6667 | 0.0573 | 0.0124 | 0.0005 | 0.0018 |
| 2350 | 0.2689 | 0.3401 | 0.4171 | 0.4974 | 0.5805 | 0.6654 | 0.7523 | 78.3333 | 0.0599 | 0.0109 | 0.0005 | 0.0019 |
| 2400 | 0.2819 | 0.3615 | 0.447 | 0.5359 | 0.6276 | 0.7212 | 0.8169 | 80 | 0.0641 | 0.0097 | 0.0005 | 0.002 |
| 2450 | 0.2964 | 0.3853 | 0.4801 | 0.5784 | 0.6795 | 0.7825 | 0.8878 | 81.6667 | 0.0685 | 0.0087 | 0.0005 | 0.0021 |
| 2500 | 0.3136 | 0.4132 | 0.5188 | 0.6278 | 0.7398 | 0.8537 | 0.97 | 83.3333 | 0.0736 | 0.0077 | 0.0005 | 0.0022 |
| 2550 | 0.3336 | 0.4454 | 0.5633 | 0.6846 | 0.8089 | 0.9353 | 1.0641 | 85 | 0.0794 | 0.0068 | 0.0006 | 0.0023 |
| 2600 | 0.3583 | 0.4848 | 0.6175 | 0.7536 | 0.8928 | 1.0342 | 1.1781 | 86.6667 | 0.0865 | 0.0059 | 0.0006 | 0.0023 |
| 2650 | 0.3893 | 0.534 | 0.6847 | 0.839 | 0.9965 | 1.1562 | 1.3189 | 88.3333 | 0.0954 | 0.0052 | 0.0006 | 0.0024 |
| 2700 | 0.4296 | 0.5973 | 0.7711 | 0.9484 | 1.1291 | 1.3124 | 1.4988 | 90 | 0.107 | 0.0046 | 0.0006 | 0.0025 |
| 2750 | 0.4798 | 0.6755 | 0.8774 | 1.0828 | 1.292 | 1.5038 | 1.7192 | 91.6667 | 0.1209 | 0.0039 | 0.0007 | 0.0026 |
| 2800 | 0.5497 | 0.7837 | 1.0239 | 1.2678 | 1.5159 | 1.7671 | 2.0222 | 93.3333 | 0.1404 | 0.0033 | 0.0007 | 0.0027 |
| 2850 | 0.6531 | 0.9425 | 1.2385 | 1.5383 | 1.843 | 2.1513 | 2.4644 | 95 | 0.1691 | 0.0027 | 0.0007 | 0.0028 |
| 2900 | 0.7811 | 1.1382 | 1.5022 | 1.8705 | 2.2444 | 2.6225 | 3.0065 | 96.6667 | 0.2032 | 0.0022 | 0.0007 | 0.0029 |
| 2950 | 0.9651 | 1.4181 | 1.8786 | 2.3442 | 2.8166 | 3.2942 | 3.779 | 98.3333 | 0.2513 | 0.0017 | 0.0008 | 0.003 |
| 3000 | 1.1802 | 1.7443 | 2.3169 | 2.8954 | 3.4823 | 4.0753 | 4.6774 | 100 | 0.3049 | 0.0013 | 0.0008 | 0.0031 |
| 3050 | 1.2855 | 1.9038 | 2.5311 | 3.1647 | 3.8074 | 4.4569 | 5.1162 | 101.667 | 0.3239 | 0.001 | 0.0008 | 0.0032 |
| 3100 | 1.1683 | 1.7263 | 2.2928 | 2.865 | 3.4456 | 4.0323 | 4.6279 | 103.333 | 0.2815 | 0.0008 | 0.0008 | 0.0033 |
| 3150 | 0.9882 | 1.4532 | 1.9258 | 2.4035 | 2.8883 | 3.3783 | 3.8758 | 105 | 0.2251 | 0.0009 | 0.0009 | 0.0034 |
| 3200 | 0.817 | 1.1929 | 1.5758 | 1.9631 | 2.3564 | 2.7539 | 3.1577 | 106.667 | 0.174 | 0.0012 | 0.0009 | 0.0035 |
| 3250 | 0.7017 | 1.0169 | 1.3388 | 1.6647 | 1.9958 | 2.3306 | 2.6707 | 108.333 | 0.1396 | 0.0016 | 0.0009 | 0.0036 |
| 3300 | 0.6181 | 0.889 | 1.1662 | 1.4473 | 1.7329 | 2.022 | 2.3156 | 110 | 0.1147 | 0.002 | 0.0009 | 0.0038 |
| 3350 | 0.5562 | 0.7937 | 1.0375 | 1.2849 | 1.5366 | 1.7913 | 2.0502 | 111.667 | 0.0962 | 0.0024 | 0.001 | 0.0039 |
| 3400 | 0.5149 | 0.7298 | 0.951 | 1.1759 | 1.4046 | 1.6363 | 1.8717 | 113.333 | 0.0834 | 0.0029 | 0.001 | 0.004 |
| 3450 | 0.4803 | 0.6762 | 0.8783 | 1.084 | 1.2935 | 1.5056 | 1.7213 | 115 | 0.0728 | 0.0033 | 0.001 | 0.0041 |
| 3500 | 0.4544 | 0.6359 | 0.8236 | 1.0148 | 1.2096 | 1.407 | 1.6078 | 116.667 | 0.0646 | 0.0038 | 0.0011 | 0.0042 |
| 3550 | 0.4322 | 0.6012 | 0.7765 | 0.9552 | 1.1374 | 1.3221 | 1.51 | 118.333 | 0.0577 | 0.0043 | 0.0011 | 0.0044 |
| 3600 | 0.4093 | 0.5653 | 0.7276 | 0.8933 | 1.0623 | 1.2338 | 1.4082 | 120 | 0.0509 | 0.0048 | 0.0011 | 0.0045 |
| 3650 | 0.3923 | 0.5386 | 0.6911 | 0.847 | 1.0062 | 1.1678 | 1.3322 | 121.667 | 0.0456 | 0.0053 | 0.0012 | 0.0046 |
| 3700 | 0.3852 | 0.5274 | 0.6758 | 0.8277 | 0.9827 | 1.1401 | 1.3003 | 123.333 | 0.0426 | 0.0058 | 0.0012 | 0.0047 |
| 3750 | 0.3734 | 0.5088 | 0.6503 | 0.7952 | 0.9434 | 1.0938 | 1.2469 | 125 | 0.0387 | 0.0065 | 0.0012 | 0.0049 |
| 3800 | 0.3653 | 0.4959 | 0.6327 | 0.7729 | 0.9163 | 1.0619 | 1.2102 | 126.667 | 0.0358 | 0.0071 | 0.0013 | 0.005 |
| 3850 | 0.355 | 0.4795 | 0.6102 | 0.7444 | 0.8816 | 1.021 | 1.163 | 128.333 | 0.0326 | 0.0077 | 0.0013 | 0.0051 |
| 3900 | 0.3488 | 0.4697 | 0.5967 | 0.7271 | 0.8606 | 0.9963 | 1.1345 | 130 | 0.0303 | 0.0085 | 0.0013 | 0.0053 |
| 3950 | 0.3419 | 0.4587 | 0.5816 | 0.7079 | 0.8373 | 0.9688 | 1.1028 | 131.667 | 0.028 | 0.0091 | 0.0014 | 0.0054 |
| 4000 | 0.3365 | 0.4499 | 0.5695 | 0.6925 | 0.8186 | 0.9468 | 1.0774 | 133.333 | 0.026 | 0.0102 | 0.0014 | 0.0055 |

… (16 more rows in the original file)

(1 chart on this sheet)

**Sheet: Options**

| Motor, blade and pocket options |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each option gets its own fastest speed per family that keeps form, current and thermal growth inside the limits (25 rpm steps, sheet Options\_Calc). Selected sensor and feed. Type over the yellow cells to try another. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Motor | Blade (mm) | Pocket | Moving mass (kg) | k (N/mm) | 1.50 D (rpm) | 2.25 D (rpm) | 3.00 D (rpm) | 3.75 D (rpm) | 4.50 D (rpm) | 5.25 D (rpm) | 6.00 D (rpm) | Hours FY27 | Fits hours? | What stops it | Kf |
| VCM-19 | 0.51 | Front | 0.1719 | 64.1441 | 4800 | 4800 | 2300 | 2150 | 2025 | 1900 | 1775 | 4863.87 | Yes |   | 3.6 |
| VCM-19 | 0.41 | Front | 0.1711 | 33.3271 | 4800 | 2475 | 2300 | 2150 | 2025 | 1900 | 1775 | 5191.01 | No | Short by 191 h | 3.6 |
| VCM-19 | 0.64 | Front | 0.1728 | 126.761 | 4800 | 4800 | 0 | 0 | 0 | 0 | 0 | not possible | No | No speed passes form, current and growth for 5 families | 3.6 |
| VCM-19 | 0.81 | Front | 0.1741 | 256.981 | 4800 | 4800 | 0 | 0 | 0 | 0 | 0 | not possible | No | No speed passes form, current and growth for 5 families | 3.6 |
| VCM-19 | 0.51 | Rear | 0.1659 | 64.1441 | 4800 | 4475 | 2375 | 2225 | 2125 | 0 | 0 | not possible | No | No speed passes form, current and growth for 2 families | 3.6 |
| VCM-19 | 0.41 | Rear | 0.1651 | 33.3271 | 4675 | 2525 | 2375 | 2250 | 2125 | 2025 | 1925 | 5132.72 | No | Short by 133 h | 3.6 |
| VCM-38 | 0.51 | Front | 0.2739 | 64.1441 | 4800 | 2250 | 2075 | 1900 | 1775 | 1650 | 1525 | 5425.64 | No | Short by 426 h | 11.2 |
| VCM-38 | 0.51 | Rear | 0.2679 | 64.1441 | 4800 | 2300 | 2125 | 2000 | 1875 | 1775 | 1675 | 5342.29 | No | Short by 342 h | 11.2 |
| MMA-40 | 0.51 | Front | 0.2999 | 64.1441 | 4800 | 2200 | 2025 | 1850 | 1725 | 1600 | 1500 | 5480.86 | No | Short by 481 h | 8.8 |
| MMA-40 | 0.51 | Rear | 0.2939 | 64.1441 | 4800 | 2250 | 2075 | 1925 | 1825 | 1725 | 1625 | 5399.64 | No | Short by 400 h | 8.8 |
| MMA-56 | 0.51 | Front | 0.3979 | 64.1441 | 2300 | 2050 | 1850 | 1700 | 1575 | 1450 | 1350 | 6188.41 | No | Short by 1,188 h | 15.5 |
| MMA-56 | 0.51 | Rear | 0.3919 | 64.1441 | 4800 | 2100 | 1925 | 1775 | 1650 | 1550 | 1450 | 5584.25 | No | Short by 584 h | 15.5 |
| The 0.30 mm strip is left out: its first body mode is 1,180 Hz against the 1,500 Hz limit (R11). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row 1 reaches fewer hours than the freeze recipe because it uses a separate best speed for each family and runs right up to the form limit. The freeze uses three speeds and keeps some margin. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Current includes 0.3 N cutting force. Parts at nominal. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The heavier motors push the lathe harder: the reaction force is proportional to moving mass, and a stronger motor does not reduce it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Assumptions**

| Assumptions and open points |   |   |   |
|---|---|---|---|
|   | What I assumed | Why, and what it would change | Who can confirm |
| 1 | Tap test run 2 (warm, cutting position) is the state the budget is judged in. Run 1 (cold) is shown beside it. Run 3 is not used. | Run 3 is at the touch-off station, 60 mm from where lenses are cut. Every family except 2.25 D also passes cold. | Winona Santiago |
| 2 | The lathe deflection adds to the servo error; the servo cannot see it. | The sensor reads the body against the FTS housing. If the tool post moves, the housing moves with it. Controls measured following error on a granite table, without the lathe. | Scott Choi |
| 3 | The FTS will move the 102 Hz mode by less than 1 Hz. | Tap test used a 4.2 kg block; the FTS is 3.6 kg. The slide is 106 kg. Must be re-measured with the FTS on. | Winona Santiago |
| 4 | 4-per-turn part of the motion is combined root-sum-square. | R3 adds contributors on the same harmonic. This is a different harmonic. Added straight, 2.25 D and 6.00 D come out about 1 nm over the limit (FormBudget row 28). Its amplitude is a bound about 10 to 25 % above the full biconic Fourier value. | Maria Parker |
| 5 | Sensor non-linearity is carried at full value (50 nm peak to valley) for every SKU and added straight. | The supplier does not give its shape. Small strokes probably see less. | Alice Myers, via Kestrel |
| 6 | Sensor noise of x nm at 10 Hz bandwidth scales as the square root of bandwidth to 550 Hz. | Supplier says the noise is white from 1 Hz to 5 kHz. | Scott Choi |
| 7 | Jitter converts to Ra with 0.798 (Gaussian). | R4 is written in Ra. If jitter were counted as rms, the feed would have to drop to about 5.6 µm/rev. | Chidi Castro |
| 8 | Beam theory for blade stiffness, no plate stiffening. | A 16 mm wide, 30 mm long blade may be up to 9 % stiffer; stretching at full stroke adds up to 3 %. Clamps are never perfectly stiff, which works the other way. So the stiffness is measured before the current claim is relied on. Width can be trimmed to bring it down. | Bench test |
| 9 | Cutting force of 0.3 N is carried in the current for all passes. | PS-0388 gives &lt; 0.3 N semi-finish, &lt; 0.1 N finish. | Chidi Castro |
| 10 | The tool needs at least 2° of clearance left behind the edge. | Steepest slope along the cut is 4.5° on 6.00 D. A 5° tool would have 0.5° left. | Chidi Castro |
| 11 | A shift on one SKU reaches steady temperature. | Warm-up time constant is 14 min; R8 is written for steady running. |   |
| 12 | Cut-time formula assumes the spindle is at speed when the pass starts and that 1.5 s per pass covers retract, return and settle at every speed. | PS-0388 gives 1.5 s without a speed range. | Gary Brown |
| 13 | 5,000 h already covers tool changes at the DT-500-10 edge life. | The 10° tool needs more edges per year than the 5° tool (sheet Hours). Gary's figure does not say which tool it assumes. | Gary Brown |
| 14 | Expansion coefficient of 6061-T6 and the blade stress ratio are handbook-type values. | Neither is in the project files. |   |
| 15 | R14 (return to slow slide servo in one shift) is not proven by calculation. | SK-4471 shows a bolt-on housing. Needs a timed trial. | Gary Brown |
| 16 | Prices are not in the files. | The quote sheet and shortlist carry no prices. | Alice Myers |

… (3 more sheets in the original file: TapTest, SKU\_Master, Options\_Calc)
