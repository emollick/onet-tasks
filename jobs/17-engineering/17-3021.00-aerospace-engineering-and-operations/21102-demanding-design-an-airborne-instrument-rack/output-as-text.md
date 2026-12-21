# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Rack3\_cover\_note.docx

[Open the file](output/Rack3_cover_note.docx) · Word document, 39 KB

**To:** Douglas Hart, for Glenda Duncan and then Beatriz Rose **From:** Adaeze Tanaka **Date:** 17 June 2026  
**With this:** drawings 2603-01, 2603-02 and 2603-03 rev A (five sheets) and the design workbook

All four instruments fly together in Rack 3 on both generators. If a generator is lost, methane keeps recording with time and position all the way home. Ozone, NOx and particles go off. **Ozone cannot stay on with one generator.** On paper the design meets every limit in RIH-006 that we could check. One thing needs measuring on the check flight: vibration at the methane analyzer.

##### What I picked and why

| **Item**         | **Choice**                                                   | **Why**                                                                                                                              |
|------------------|--------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------|
| Bus A, stays on  | Methane and its pump, data system, GPS, switch, display, fan | Everything the methane record needs. 26.8 A on one generator, 28 A allowed.                                                          |
| Bus B, drops out | NOx, ozone, particles                                        | 26.7 A at worst.                                                                                                                     |
| Inverter         | SI-1000, to order                                            | Methane and pump together are 627 VA for 40 minutes, and the pump alone starts at 1,250. The 600 on the shelf is too small for both. |
| Vacuum pump      | Floor plate FP-4, 1/2 in hose, 13.1 ft                       | With it in the rack we need 31U of 28 and 338 lb of 320. The hose limit is 14 ft.                                                    |
| Isolators        | Four IM-25, to order                                         | The methane tray is heavier at one corner, 22.4 lb. IM-15 is good for 18. IM-35 passes too much propeller vibration.                 |
| Fan tray         | FT-330 at the bottom, to order                               | Air is thin at 14,500 ft. It gives a 9.0 °C rise, 10 allowed. The FT-245 in stock gives 11.9.                                        |
| Feeders          | 4 AWG, to order                                              | Worst voltage drop is 0.78 V, 1.0 allowed. 6 AWG goes just over.                                                                     |
| Floor fittings   | Four TF-220 double stud                                      | 1,730 lb each at 9 g forward, 1,850 allowed. Single-stud fittings fail.                                                              |

##### Calls I had to make

- **No ozone on one generator.** The count of 675 W is 24 A at 28 V, but the bus can sag to 24 V, and the boxes then draw more amps. With ozone on, Bus A is 31.5 A. Even without the display and with no wire loss it is 28.8 A.

- **Not FP-2.** Handbook Table 3-2 lists it, but the cabin plan puts it inside the right-hand exit keep-out. I followed the keep-out.

- **Power-up is in steps.** Everything on at once puts Bus A at 31.3 A on the ground. The order below keeps it at 25.3 A.

- **Methane tray vibration.** The usual up-and-down check gives 0.067 g on the survey legs, against Larkspur's 0.10 g. The load is off centre, so the tray may also rock. My rough estimate for that is 0.11 to 0.20 g at a corner. It affects methane precision, not safety, and no other isolator on the list does better. So we measure it.

- **Allowances.** Contactor coils are carried at 10 W each, because the stock list gives no figure. Side angles and isolators have no listed weight. 20 lb is left for them. Sample and exhaust lines are not in this package, as handbook section 9 was not in the folder.

##### What each person needs to do or know

- **Glenda:** please confirm three things. FP-4 in place of FP-2. The inverter neutral tied to ground once, at the inverter. MS3320 breakers on the two 115 V circuits, once Anita has checked their AC rating.

- **Doug:** the parts order is \$4,988, plus any plugs we do not have. Please release it on Thursday.

- **Beatriz:** you get all four on two generators. On one, you keep methane/CO2, time and position. Afterwards ozone needs 20 minutes to warm up again and NOx 75.

- **Anita:** order the four IM-25 on **Thursday 18 June**. They take 8 working days and land on 1 July if the 19th is a holiday. Order the SI-1000, FT-330 and 120 ft of 4 AWG with them. Power plugs, RJ45 and BNC plugs are not in your count, so please check. Measure the methane analyzer's body width before drilling. Read the coil current off a K-2850. Weigh the finished rack.

- **Jamal:** keep the ground cart on until **both** generators are on line. If Bus B drops during engine start, NOx begins its 75 minutes again. If the tray reads high, we may ask for more than 75% Np on the legs.

- **Doris:** on the check flight, put the accelerometer on each of the four methane tray corners at 75% and 90% Np. The limit is 0.10 g at any one frequency.

- **Shirley:** NOx serial "A" is the data system's "B", so the pair is crossed on purpose. The ozone power plug has + and return the other way round from the rest. Please check that the ceiling port sits right over the particle inlet.

##### Operator: power-up (T is takeoff)

1.  **T-90.** Ground cart on. All rack breakers out. RACK OFF guard down. Push CB17 and CB25.

2.  Push CB12 fan, CB11 inverter, CB31 vacuum pump. Then CB21 NOx, CB22 ozone, CB23 and CB24 particles.

3.  **T-88.** Two minutes after the pump, push CB32 methane. Leave CB13, CB14, CB15 and CB16 **out**.

4.  **About T-48.** When methane shows it is warm, and not before, push CB13 switch, CB14 GPS, CB15 data, CB16 display. Logging starts about 4 minutes later.

5.  **T-15.** NOx is warm. Check that all four instruments, time and position are logging. Cart off only when both generators are on.

##### Operator: in flight and power-down

- **Generator lost:** do nothing. NOx, ozone and particles go off by themselves. If Bus B comes back, they restart by themselves.

- **Pump stops:** pull CB32 methane at once. Do not restart methane on one generator, as it could trip the whole bus. On two generators, shut the data system down first and leave CB15 and CB16 out until methane is warm again.

- **Power-down:** CB24, CB23, CB22, CB21. CB32 methane, then CB31 pump, then CB11. Press OFF on the data system, wait 30 seconds, pull CB15. Then CB16, CB14, CB13. Fan CB12 last, then RACK OFF. In an emergency, RACK OFF alone cuts everything.

## Rack3\_design\_workbook\_revA.xlsx

[Open the file](output/Rack3_design_workbook_revA.xlsx) · Excel workbook, 55 KB

**Sheet: Checks**

| Rack 3: every handbook limit and where the design sits |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Results are links to the working sheets. Blue text anywhere in this book is an input you can change. |   |   |   |   |   |   |
| Limit | Handbook or vendor | Allowed | Design | Room left | Result | Where |
| Power |   |   |   |   |   |   |
| Bus A, ground, methane warming, A | 2.3 | 28 | 25.3086 | 0.0961 | OK | Loads |
| Bus A, ground, all on, methane warm, A | 2.3 | 28 | 23.7442 | 0.152 | OK | Loads |
| Bus A, both generators, A | 2.3 | 28 | 24.2098 | 0.1354 | OK | Loads |
| Bus A, one generator, A | 2.3 | 28 | 26.8413 | 0.0414 | OK | Loads |
| Bus B, ground, all warming, A | 2.3 | 28 | 26.1538 | 0.0659 | OK | Loads |
| Bus B, both generators, A | 2.3 | 28 | 22.2745 | 0.2045 | OK | Loads |
| Bus B, returning after a generator loss, A | 2.3 | 28 | 26.6667 | 0.0476 | OK | Loads |
| Worst voltage drop to any DC box, V | 2.4 | 1 | 0.7792 | 0.2208 | OK | Wires |
| Highest branch breaker loading | 2.3 | 0.8 | 0.7603 | 0.0496 | OK | Wires |
| Inverter, continuous VA | Brannock | 1000 | 626.783 | 0.3732 | OK | Sizing 1 |
| Inverter, starting VA | Brannock | 2000 | 1565.79 | 0.2171 | OK | Sizing 1 |
| Mechanical |   |   |   |   |   |   |
| Rack contents, lb | 3.1 | 320 | 300 | 0.0625 | OK | Weight |
| Rack units | 3.1 | 28 | 27 | 0.0357 | OK | Sizing 6 |
| Floor fitting tension, 9 g forward, lb | 3.5 | 1850 | 1729.68 | 0.065 | OK | Weight |
| Floor fitting tension, 3 g side, lb | 3.5 | 1850 | 849.667 | 0.5407 | OK | Weight |
| FP-4 weight, lb | 3.6 | 50 | 42 | 0.16 | OK | Weight |
| Air temperature rise, ground, C | 3.3 | 10 | 6.8189 | 0.3181 | OK | Sizing 2 |
| Air temperature rise, 14,500 ft, C | 3.3 | 10 | 8.9885 | 0.1012 | OK | Sizing 2 |
| Isolator load, heaviest corner, lb | Westermark | 26 | 22.356 | 0.1402 | OK | Sizing 3 |
| Vibration at analyzer, single direction, g | Larkspur | 0.1 | 0.0671 | 0.3292 | OK | Sizing 3. Rocking still to be measured, see there. |
| Vacuum hose length, ft | Merrow | 14 | 13.0833 | 0.0655 | OK | Sizing 4 |
| Particle inlet line, in | Fennimore | 18 | 3.75 | 0.7917 | OK | Sizing 6 |
| Panel A13 height, bottom and top, in | 2.8, 20 to 50 | 40.75 | 44.25 |   | OK | Drawing 2603-01 |
| Keyboard drawer bottom edge, in | Table 3-1, 26 to 32 |   | 28.5 |   | OK | Drawing 2603-01 |

**Sheet: Inputs**

| Inputs: equipment as built, and constants |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| From Shirley's list (9 June), the vendor sheets and RIH-006 Rev F. Blue = input. Change a bus letter or a bottom U here and the Loads and Weight sheets follow. |   |   |   |   |   |   |   |   |   |   |   |
| Ref | Item | Model | Height, U | Bottom U | Weight, lb | CG above own base, in | Warm-up, W | Running, W | Bus | Lead in rack, ft | Remarks |
| A1 | Methane/CO2 analyzer | Larkspur G-24 | 4 | 6 | 62 |   | 300 | 130 | AC | 5 | On tray 24-9031 and four isolators. Isolator space is U5, analyzer is U6 to U9. CG is carried on the tray line below. |
| A1-T | Aircraft tray for A1 | Larkspur 24-9031 | 1 | 5 | 7 | 6 | 0 | 0 | - |   | CG 6.0 is tray and analyzer together above the bottom of U5: 1.00 isolator + 5.0 above tray underside. |
| A2 | Vacuum pump | Merrow DP-210 | 0 |   | 38 | 4.2 | 210 | 210 | AC |   | On floor plate FP-4, not in the rack. Adapter plate 4 lb extra. |
| A3 | NO/NO2/NOy analyzer | Calder CL-42 | 5 | 10 | 54 | 4 | 370 | 280 | B | 6 |   |
| A4 | Ozone photometer | Ashgrove OZ-9 | 3 | 19 | 21 | 2.6 | 130 | 108 | B | 6 |   |
| A5 | Particle spectrometer | Fennimore APS-6 | 3 | 25 | 26 | 2.6 | 70 | 70 | B | 7 | Shares a 3U tray with A6. Combined CG 2.6. |
| A6 | Sample pump for A5 | Fennimore | 0 | 25 | 8 | 2.6 | 100 | 100 | B | 7 | On the A5 tray |
| A7 | Data system | Tolliver DL-16 | 2 | 16 | 19 | 1.75 | 85 | 85 | A | 5 |   |
| A8 | GPS and time server | Pinnock TS-3 | 1 | 18 | 9 | 0.9 | 30 | 30 | A | 6 |   |
| A9 | Ethernet switch | Corran ES-8 | 1 | 24 | 6 | 0.9 | 18 | 18 | A | 6 |   |
| A10 | Keyboard/display drawer | Corran KD-17 | 1 | 15 | 17 | 0.9 | 24 | 24 | A | 5 | On Bus A so the operator can still see methane on one generator |
| A11 | Inverter | Brannock SI-1000 | 2 | 3 | 31 | 1.6 | 593.023 | 395.349 | A | 4 | Watts are worked out from A1 and A2 |
| A12 | Fan tray | Halyard FT-330 | 2 | 1 | 12 | 1.75 | 55 | 55 | A | 6 | Bottom of rack, blowing up |
| A13 | Power distribution panel | PDU-2 chassis | 2 | 22 | 14 | 1.75 | 0 | 0 | - | 0 |   |
| K1 | Bus A contactor coil | K-2850 | 0 |   | 0 |   | 10 | 10 | A |   | ALLOWANCE. Coil watts are not on the stock list. Inside A13, weight included in the 14 lb. |
| K2 | Bus B contactor coil | K-2850 | 0 |   | 0 |   | 10 | 10 | B |   | ALLOWANCE, same as K1 |
| Constants |   |   |   |   |   |   |   |   |   |   |   |
|   | What | Name used in formulas | Value | Unit |   |   |   |   |   |   | Source |
|   | Bus A and B lowest steady voltage, S1 ground | V\_S1 | 27 | V |   |   |   |   |   |   | RIH-006 Table 2-1 |
|   | Lowest steady voltage, S2 both generators | V\_S2 | 26.5 | V |   |   |   |   |   |   | RIH-006 Table 2-1 |
|   | Lowest steady voltage, S3 one generator | V\_S3 | 24 | V |   |   |   |   |   |   | RIH-006 Table 2-1 |
|   | Largest voltage drop allowed, MPP to equipment | Drop\_max | 1 | V |   |   |   |   |   |   | RIH-006 2.4 |
|   | Continuous load limit, share of breaker rating | Cont | 0.8 |   |   |   |   |   |   |   | RIH-006 2.3 |
|   | Rack feeder breaker at the MPP | CB\_feed | 35 | A |   |   |   |   |   |   | RIH-006 2.2 |
|   | Inverter efficiency | Inv\_eff | 0.86 |   |   |   |   |   |   |   | Brannock p. 14 |
|   | A1 power factor | PF\_A1 | 0.95 |   |   |   |   |   |   |   | Larkspur p. 6-1 |
|   | A2 power factor | PF\_A2 | 0.62 |   |   |   |   |   |   |   | Merrow 2110-E |
|   | A2 starting load, 0.8 s | VA\_start | 1250 | VA |   |   |   |   |   |   | Merrow 2110-E |
|   | AC voltage | V\_AC | 115 | V |   |   |   |   |   |   | Brannock p. 14 |
|   | Plan distance, MPP to Rack 3 rear | Rt\_pwr | 240 | in |   |   |   |   |   |   | Cabin plan 2600-10 C: 2 + 74 + 60 + 92 + 12 |
|   | Plan distance, Rack 3 rear to FP-4 | Rt\_aux | 85 | in |   |   |   |   |   |   | Cabin plan 2600-10 C: 11 + 71 + 3 |
|   | Allowance at each end | End\_ft | 3 | ft |   |   |   |   |   |   | RIH-006 2.7 |
|   | Bottom of U1 above floor | U1\_base | 4 | in |   |   |   |   |   |   | RIH-006 3.1 |
|   | One rack unit | U\_in | 1.75 | in |   |   |   |   |   |   | RIH-006 3.1 |
|   | Field elevation air density, 20 C | Rho\_0 | 1.204 | kg/m3 |   |   |   |   |   |   | Fan sheet basis, sea level 20 C. San Jose is about 60 ft. |
|   | Campaign ceiling | Ceil\_ft | 14500 | ft |   |   |   |   |   |   | Jamal, 10 June |
|   | Cabin temperature | T\_cab | 20 | C |   |   |   |   |   |   | RIH-006 3.3 |

**Sheet: Loads**

| Electrical load analysis by condition and bus |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| States: W = warm-up watts, R = running watts, 0 = off. Amps use the lowest bus voltage for the condition less the full 1.0 V wiring drop, so they are the highest steady amps. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Condition |   |   | S1 ground, everything switched on together. NOT ALLOWED |   | S1 ground, step 1, methane warming (T-90 to T-48) |   | S1 ground, step 2, methane warm (T-48 to start) |   | S2 both generators, running |   | S2 after Bus B returns, B instruments warming again |   | S3 one generator, as designed |   | S3 if ozone were on Bus A. NOT ALLOWED |
| Ref | DC load | Bus | State | W | State | W | State | W | State | W | State | W | State | W | State |
| A11 | Inverter | A | W | 593.023 | W | 593.023 | R | 395.349 | R | 395.349 | R | 395.349 | R | 395.349 | R |
| A7 | Data system | A | W | 85 | 0 | 0 | R | 85 | R | 85 | R | 85 | R | 85 | R |
| A8 | GPS and time server | A | W | 30 | 0 | 0 | R | 30 | R | 30 | R | 30 | R | 30 | R |
| A9 | Ethernet switch | A | W | 18 | 0 | 0 | R | 18 | R | 18 | R | 18 | R | 18 | R |
| A10 | Keyboard/display drawer | A | W | 24 | 0 | 0 | R | 24 | R | 24 | R | 24 | R | 24 | R |
| A12 | Fan tray | A | W | 55 | R | 55 | R | 55 | R | 55 | R | 55 | R | 55 | R |
| K1 | Bus A contactor coil | A | W | 10 | R | 10 | R | 10 | R | 10 | R | 10 | R | 10 | R |
| A3 | NO/NO2/NOy analyzer | B | W | 370 | W | 370 | W | 370 | R | 280 | W | 370 | R | 0 | R |
| A4 | Ozone photometer | B | W | 130 | W | 130 | R | 108 | R | 108 | W | 130 | R | 0 | R |
| A5 | Particle spectrometer | B | W | 70 | R | 70 | R | 70 | R | 70 | R | 70 | R | 0 | R |
| A6 | Sample pump for A5 | B | W | 100 | R | 100 | R | 100 | R | 100 | R | 100 | R | 0 | R |
| K2 | Bus B contactor coil | B | W | 10 | R | 10 | R | 10 | R | 10 | R | 10 | R | 0 | R |
| Bus A watts |   |   | W | 815.023 | W | 658.023 | W | 617.349 | W | 617.349 | W | 617.349 | W | 617.349 | W |
| Bus B watts |   |   | W | 680 | W | 680 | W | 658 | W | 568 | W | 680 | W | 0 | W |
| Lowest MPP voltage |   |   | V | 27 | V | 27 | V | 27 | V | 26.5 | V | 26.5 | V | 24 | V |
| At the equipment, less full drop |   |   | V | 26 | V | 26 | V | 26 | V | 25.5 | V | 25.5 | V | 23 | V |
| Bus A amps |   |   | A | 31.347 | A | 25.3086 | A | 23.7442 | A | 24.2098 | A | 24.2098 | A | 26.8413 | A |
| Bus B amps |   |   | A | 26.1538 | A | 26.1538 | A | 25.3077 | A | 22.2745 | A | 26.6667 | A | 0 | A |
| Limit, 80% of 35 A |   |   | A | 28 | A | 28 | A | 28 | A | 28 | A | 28 | A | 28 | A |
| Bus A, % of breaker rating |   |   | % | 0.8956 | % | 0.7231 | % | 0.6784 | % | 0.6917 | % | 0.6917 | % | 0.7669 | % |
| Bus B, % of breaker rating |   |   | % | 0.7473 | % | 0.7473 | % | 0.7231 | % | 0.6364 | % | 0.7619 | % | 0 | % |
| Bus A result |   |   |   | OVER |   | OK |   | OK |   | OK |   | OK |   | OK |   |
| Bus B result |   |   |   | OK |   | OK |   | OK |   | OK |   | OK |   | OK |   |
| Can ozone stay on with one generator? (Beatriz, 12 June) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bus A load |   |   |   |   |   | Watts |   | Volts |   | Amps |   | Limit, A |   | Result |   |
| Design, no ozone |   |   |   |   |   | 617.349 |   | 23 |   | 26.8413 |   | 28 |   | OK |   |
| Design plus ozone running |   |   |   |   |   | 725.349 |   | 23 |   | 31.5369 |   | 28 |   | OVER |   |
| Ozone on, display drawer and coil allowance left out |   |   |   |   |   | 691.349 |   | 23 |   | 30.0586 |   | 28 |   | OVER |   |
| Same, pretending the wire has no drop at all |   |   |   |   |   | 691.349 |   | 24 |   | 28.8062 |   | 28 |   | OVER |   |
| Shirley's 675 W at 28 V, as counted |   |   |   |   |   | 675 |   | 28 |   | 24.1071 |   | 28 |   | OK |   |
| Shirley's 675 W at the 24.0 V the bus can sag to |   |   |   |   |   | 675 |   | 24 |   | 28.125 |   | 28 |   | OVER |   |
| Restarting methane from cold in flight (warm-up watts for 40 minutes) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| One generator, everything else on Bus A running. Do not do this |   |   |   |   |   | 815.023 |   | 23 |   | 35.4358 |   | 28 |   | OVER |   |
| Both generators, everything else on Bus A running |   |   |   |   |   | 815.023 |   | 25.5 |   | 31.9617 |   | 28 |   | OVER |   |
| Both generators, CB15 data and CB16 display pulled first |   |   |   |   |   | 706.023 |   | 25.5 |   | 27.6872 |   | 28 |   | OK |   |
| Why 28 V is the wrong number for one generator: the boxes are regulated, so they draw the same watts at any voltage. When the bus sags to 24.0 V the amps go up by a sixth. No arrangement with ozone on Bus A gets under 28 A. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 1 keeps A7, A8, A9 and A10 off until A1 has finished its 40 minute warm-up. With them on, Bus A is over 28 A on the ground. That is why the operator's card has an order to it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A cold restart on one generator is also above the 35 A breaker rating. It could trip and take methane, GPS and the data system together. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Wires**

| Power wire list and breaker schedule |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| W01 to W19 are power. Lengths in feet. Round trip resistance is used for drop. Amps are the highest steady value from the Loads sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wire | From | To | Carries | AWG | One-way length, ft | Amps, highest steady | Table 2-3 amps | Wire amps | Breaker | Rating, A | % of rating | Breaker 80% rule | Largest breaker for wire | Breaker protects wire | Feeder drop, V |
| W01 | MPP CB1 and RTN A | TB1 (A13) | Feeder, Bus A, +28 V and return | 4 | 26 | 26.8413 | 103 | OK | CB1 (MPP) | 35 | 0.7669 | OK | 100 | OK | 0.3908 |
| W02 | MPP CB2 and RTN B | TB2 (A13) | Feeder, Bus B, +28 V and return | 4 | 26 | 26.6667 | 103 | OK | CB2 (MPP) | 35 | 0.7619 | OK | 100 | OK | 0.3883 |
| W03 | CB11, TB3 | A11 POS, NEG, chassis | Inverter DC in | 8 | 4 | 22.8086 | 57 | OK | CB11 | 30 | 0.7603 | OK | 50 | OK | 0.3908 |
| W04 | CB12, TB3 | A12 + and - | Fan tray | 20 | 6 | 2.3913 | 7 | OK | CB12 | 5 | 0.4783 | OK | 7.5 | OK | 0.3908 |
| W05 | CB13, TB3 | A9 V+, V-, FG | Ethernet switch | 22 | 6 | 0.7826 | 5 | OK | CB13 | 2 | 0.3913 | OK | 5 | OK | 0.3908 |
| W06 | CB14, TB3 | A8-J1 1, 2, 3 | GPS and time server | 22 | 6 | 1.3043 | 5 | OK | CB14 | 2 | 0.6522 | OK | 5 | OK | 0.3908 |
| W07 | CB15, TB3 | A7-J1 1, 2, 3 | Data system | 20 | 5 | 3.6957 | 7 | OK | CB15 | 5 | 0.7391 | OK | 7.5 | OK | 0.3908 |
| W08 | CB16, TB3 | A10-J1 1, 2, 3 | Keyboard/display drawer | 22 | 5 | 1.0435 | 5 | OK | CB16 | 2 | 0.5217 | OK | 5 | OK | 0.3908 |
| W09 | CB21, TB4 | A3-J1 A, B, C | NOx analyzer | 12 | 6 | 14.5098 | 19 | OK | CB21 | 20 | 0.7255 | OK | 25 | OK | 0.3883 |
| W10 | CB22, TB4 | A4-J1 B (+), A (return), C | Ozone photometer | 18 | 6 | 5.098 | 9 | OK | CB22 | 7.5 | 0.6797 | OK | 10 | OK | 0.3883 |
| W11 | CB23, TB4 | A5-J1 A, B, C | Particle spectrometer | 20 | 7 | 2.7451 | 7 | OK | CB23 | 5 | 0.549 | OK | 7.5 | OK | 0.3883 |
| W12 | CB24, TB4 | A6 red (+), black (return) | Particle sample pump | 18 | 7 | 3.9216 | 9 | OK | CB24 | 7.5 | 0.5229 | OK | 10 | OK | 0.3883 |
| AC wiring, 115 V 60 Hz, shielded three conductor (H, N, G) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wire | From | To | Carries | AWG | One-way length, ft | Amps, highest steady | Table 2-3 amps | Wire amps | Breaker | Rating, A | % of rating | Breaker 80% rule | Largest breaker for wire | Breaker protects wire |   |
| W13 | A11 H, N, G | CB31/CB32 line, TB5 | Inverter output | 16 | 4 | 5.4503 | 11 | OK | none |   | - | - | 15 | - |   |
| W14 | CB31, TB5 | A2-J1 (at FP-4) | Vacuum pump | 18 | 18.0833 | 2.9453 | 9 | OK | CB31 | 5 | 0.5891 | OK | 10 | OK |   |
| W15 | CB32, TB5 | A1-J1 | Methane analyzer | 18 | 5 | 2.746 | 9 | OK | CB32 | 5 | 0.5492 | OK | 10 | OK |   |
| Wiring inside the power panel |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wire | From | To | Carries | AWG | One-way length, ft |   |   |   | Breaker | Rating, A |   |   | Largest breaker for wire |   |   |
| W16 | CB17 to S1 pole 1 to K1-X1 | K1-X2 to TB3 | Bus A contactor coil | 22 | 2 |   |   |   | CB17 | 1 |   |   | 5 |   |   |
| W17 | CB25 to S1 pole 2 to K2-X1 | K2-X2 to TB4 | Bus B contactor coil | 22 | 2 |   |   |   | CB25 | 1 |   |   | 5 |   |   |
| W18 | TB1 to K1 to Bus A bar; TB1 to TB3 | (inside A13) | Bus A main, 4 AWG. Tap TB1 to CB17 is 10 AWG | 4 | 1.5 |   |   |   | CB1 (MPP) | 35 |   |   | 100 |   |   |
| W19 | TB2 to K2 to Bus B bar; TB2 to TB4 | (inside A13) | Bus B main, 4 AWG. Tap TB2 to CB25 is 10 AWG | 4 | 1.5 |   |   |   | CB2 (MPP) | 35 |   |   | 100 |   |   |
| RIH-006 Table 2-3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| AWG | Amps in bundle | Ohm per 1000 ft | Largest breaker, A |   |   |   |   |   |   |   |   |   |   |   |   |
| 22 | 5 | 16.2 | 5 |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 | 7 | 9.88 | 7.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 | 9 | 6.23 | 10 |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 | 11 | 4.81 | 15 |   |   |   |   |   |   |   |   |   |   |   |   |
| 14 | 14 | 3.06 | 20 |   |   |   |   |   |   |   |   |   |   |   |   |
| 12 | 19 | 2.02 | 25 |   |   |   |   |   |   |   |   |   |   |   |   |
| 10 | 26 | 1.26 | 35 |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 | 57 | 0.7 | 50 |   |   |   |   |   |   |   |   |   |   |   |   |
| 6 | 76 | 0.44 | 80 |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 | 103 | 0.28 | 100 |   |   |   |   |   |   |   |   |   |   |   |   |
| Suffix on each wire: P = +28 V, R = return, G = chassis, H/N/G on AC. Chassis wires are the same gauge as the circuit. Bus A returns go to TB3 and Bus B returns to TB4. The two are not joined in the rack. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| W12 drop includes the 1 ft of 18 AWG lead on the pump. CB24 is 7.5 A, not 5 A: 5 A meets the 80% rule but the motor starts at 22 A for 0.3 s. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Breakers already at the MPP: CB1 and CB2, 35 A. Drop through breakers, contactors and lugs is not in the handbook method. There is at least 0.2 V left in every circuit to cover it. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The 10 AWG taps ahead of CB17 and CB25 are sized so the 35 A breaker at the MPP is allowed to protect them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Signals**

| Signal wire list, pin to pin |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| W20 to W32 are signal. Same numbers as drawing 2603-03. |   |   |   |   |   |   |   |
| Cable | From | Pins | To | Pins | Cable type | Length, ft | Notes |
| W20 | A1-J2 COM1 (plug DE-9 socket) | 3 TXD<br>2 RXD<br>5 GND | A7-J2 COM1 (plug DE-9 socket) | 2 receive<br>3 transmit<br>5 SG | M27500-22TG3T14 | 5.5 | RS-232, 19200 8N1. Both ends are DTE, so 2 and 3 cross. |
| W21 | A4-J4 (plug DE-9 pin) | 2 data out<br>3 data in<br>5 SG | A7-J3 COM2 (plug DE-9 socket) | 2 receive<br>3 transmit<br>5 SG | M27500-22TG3T14 | 4.5 | RS-232, 9600 8N1. A4 is DCE, so straight through. |
| W22 | A3-J2 (plug DE-9 socket) | 2 TxA<br>3 TxB | A7-J4 COM3 (plug DE-9 pin) | 4 RXD-B<br>3 RXD-A | M27500-22TG2T14 | 5 | RS-422, 38400 8N1. Calder A is Tolliver B. Calder TxA idles at +3.8 V; Tolliver A is the negative one at idle. 120 ohm is inside A7. |
| W23 | A3-J2 (same plug) | 7 RxA<br>8 RxB<br>5 SG | A7-J4 COM3 (same plug) | 2 TXD-B<br>1 TXD-A<br>5 SG | M27500-22TG3T14 | 5 | Same crossing. Fit R1, 120 ohm (RN-120), across pins 7 and 8 in the A3 backshell. The Calder has no termination. |
| W24 | A3-J3 (plug DA-15 pin) | 1 NO<br>9 common | A7-J5 (plug DC-37 pin) | 1 AI0+<br>20 AI0- | M27500-22TG2T14 | 5 | 0 to 10 V, differential. Do not join AI- to analog ground, pins 19 and 37. |
| W25 | A3-J3 | 2 NO2<br>10 common | A7-J5 | 2 AI1+<br>21 AI1- | M27500-22TG2T14 | 5 | As W24 |
| W26 | A3-J3 | 3 NOy<br>11 common | A7-J5 | 3 AI2+<br>22 AI2- | M27500-22TG2T14 | 5 | As W24 |
| W27 | A8-J3 1PPS | BNC | A7-J6 PPS IN | BNC | RG-142 | 4.5 | 5 V TTL. A7 is 50 ohm inside. No external terminator. |
| W28 | A5-J2 | RJ45 | A9 port 1 | RJ45 | CAT5E-AERO | 4.5 | 100BASE-TX, straight |
| W29 | A7-J7 LAN | RJ45 | A9 port 2 | RJ45 | CAT5E-AERO | 5.5 | Straight |
| W30 | A8-J2 LAN | RJ45 | A9 port 3 | RJ45 | CAT5E-AERO | 5 | NTP time and position |
| W31 | A10 LAN | RJ45 | A9 port 4 | RJ45 | CAT5E-AERO | 8 | Extra 2.5 ft so the drawer can open |
| W32 | A8-J4 antenna | TNC | Roof antenna cable, FS 262 | existing | Existing coax |   | Already in the roof. Tag this end R3-W32. |
| Shields: W20 to W26 are bonded at the A7 backshell clamp only. Cut back, insulate and leave open at the instrument end. Ethernet shields bond at both ends through the RJ45 shells. W27 bonds through the BNC shells. |   |   |   |   |   |   |   |
| Lengths: the equipment list gives only power leads. Signal lengths are the height difference between the boxes plus 4 ft for rear drops and service loop. Check with a string before cutting. |   |   |   |   |   |   |   |
| Signal cables run on the left of the rack seen from the front. Power and AC run on the right, 6 in or more apart, crossing at right angles only. |   |   |   |   |   |   |   |

**Sheet: Weight**

| Weight, centre of gravity and hold-down |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Handbook 3.1 and 3.5. Heights are inches above the cabin floor. |   |   |   |   |   |   |   |   |
| Ref | Item | Weight, lb | Bottom U | Base above floor, in | CG above own base, in | CG above floor, in | Moment, lb-in | Remarks |
| A12 | Fan tray | 12 | 1 | 4 | 1.75 | 5.75 | 69 |   |
| A11 | Inverter | 31 | 3 | 7.5 | 1.6 | 9.1 | 282.1 |   |
| A1 | Methane analyzer on tray | 69 | 5 | 11 | 6 | 17 | 1173 | 62 + 7 lb tray |
| A3 | NO/NO2/NOy analyzer | 54 | 10 | 19.75 | 4 | 23.75 | 1282.5 |   |
| A10 | Keyboard/display drawer | 17 | 15 | 28.5 | 0.9 | 29.4 | 499.8 |   |
| A7 | Data system | 19 | 16 | 30.25 | 1.75 | 32 | 608 |   |
| A8 | GPS and time server | 9 | 18 | 33.75 | 0.9 | 34.65 | 311.85 |   |
| A4 | Ozone photometer | 21 | 19 | 35.5 | 2.6 | 38.1 | 800.1 |   |
| A13 | Power distribution panel | 14 | 22 | 40.75 | 1.75 | 42.5 | 595 |   |
| A9 | Ethernet switch | 6 | 24 | 44.25 | 0.9 | 45.15 | 270.9 |   |
| A5, A6 | Particle spectrometer and pump | 34 | 25 | 46 | 2.6 | 48.6 | 1652.4 | 26 + 8 lb, one tray |
|   | Harness and connectors | 14 |   |   |   | 26 | 364 | RIH-006 Table 3-1 allowance |
|   | Contents | 300 |   |   |   | 26.3622 | 7908.65 | Limit 320 lb |
|   | R-28 rack, empty | 58 |   |   |   | 25 | 1450 | RIH-006 3.1 |
|   | Loaded rack | 358 |   |   |   | 26.1415 | 9358.65 |   |
| Hold-down, handbook 3.5 |   |   |   |   |   |   |   |   |
|   |   | Value |   |   |   |   |   | Source |
|   | Fittings fore and aft, in | 28 |   |   |   |   |   | Table 3-1 |
|   | Fittings across, in | 19 |   |   |   |   |   | Table 3-1 |
|   | Fitting factor | 1.15 |   |   |   |   |   | 3.5 |
|   | TF-220 own rating, lb | 2200 |   |   |   |   |   | Stock list |
|   | Seat track, double stud, FS 200 to 300, lb | 1850 |   |   |   |   |   | 3.5. Fittings are at FS 259 and FS 287. |
|   | Allowed per fitting, lb | 1850 |   |   |   |   |   | Lower of the two |
|   | Direction | Factor, g | Force at CG, lb | Fittings in tension | Tension each, lb | With 1.15, lb | Result | How |
|   | Forward | 9 | 3222 | Aft pair (FS 287) | 1504.07 | 1729.68 | OK | Tips about the forward pair |
|   | Aft | 1.5 | 537 | Forward pair (FS 259) | 250.678 | 288.28 | OK | Tips about the aft pair |
|   | Side | 3 | 1074 | Pair on one side | 738.841 | 849.667 | OK | Tips about the other side |
|   | Up | 3 | 1074 | All four | 268.5 | 308.775 | OK | Shared equally |
|   | Down | 6 | 2148 | None | 0 | 0 | OK | Compression only |
|   | Forward case, with TF-100 single stud |   |   |   |   | 1729.68 | OVER | Single stud is allowed 1,000 lb. Not usable here. |
| Small parts that have no listed weight (side angles, isolators, blank panel) |   |   |   |   |   |   |   |   |
|   | Weight left to the 320 lb limit | 20 |   |   |   |   |   | Weigh these parts and the finished rack before install |
|   | Height of that weight, in | 26 |   |   |   |   |   | Try any value. Most of it sits under the heavy boxes. |
|   | Forward tension if all of it is used, lb | 1825.79 |   |   |   |   | OK | Still inside the limit |
| Installed weights for flight operations (7.1) |   |   |   |   |   |   |   |   |
|   | Where | Weight, lb | FS | BL | CG above floor, in |   |   | Remarks |
|   | Rack 3 | 358 | 273 | 17 | 26.1415 |   |   | CG taken midway between the fittings |
|   | Floor plate FP-4: pump and adapter plate | 42 | 329 | 18 | 4.2 |   |   | CG is above the pump feet. Add the adapter plate thickness when measured. |
|   | FP-4 limit | 50 |   |   | 8 |   |   | OK |
| Feeders (about 104 ft of 4 AWG), hose and the pump cable run outside the rack and are not in these totals. Weigh them at install. |   |   |   |   |   |   |   |   |

**Sheet: Sizing**

| Sizing for everything picked |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Inverter, fan tray, isolators, hose, feeder and breakers, with the choices that were turned down. |   |   |   |   |   |   |
| 1. Inverter: SI-1000 |   |   |   |   |   |   |
|   | Watts | Power factor | VA | VAR |   |   |
| A1 warming up | 300 | 0.95 | 315.789 | 98.6052 |   |   |
| A2 pump running | 210 | 0.62 | 338.71 | 265.752 |   |   |
| A1 running | 130 | 0.95 | 136.842 | 42.7289 |   |   |
|   | Load | SI-600 limit | SI-600 | SI-1000 limit | SI-1000 | Notes |
| Watts, warm-up | 510 | 600 | OK | 1000 | OK | 510 W looks like it fits a 600. It does not, see next line. |
| VA, warm-up, 40 minutes | 626.783 | 600 | OVER | 1000 | OK | Pump power factor is 0.62. Vector sum. |
| VA, pump start with A1 on (arithmetic sum) | 1565.79 | 1200 | OVER | 2000 | OK | Normal order starts the pump alone, 1,250 VA. SI-600 fails even that. |
| Running load, % of 1,000 VA | 0.4591 |   |   |   |   | 0.86 efficiency is given for 30 to 100% load |
| DC input, warm-up, W | 593.023 |   |   |   |   |   |
| DC input, running, W | 395.349 |   |   |   |   |   |
| Inverter heat, warm-up / running, W | 83.0233 | 55.3488 |   |   |   |   |
| 2. Fan tray: FT-330, bottom of rack, blowing up |   |   |   |   |   |   |
|   | S1 field elevation, everything warming | S2 at ceiling, running |   |   |   | Notes |
| Heat in rack without the fan, W | 1230.02 | 920.349 |   |   |   | All instruments on, inverter loss in, pump A2 out (it is at FP-4). All-warming is worse than the stepped start we use. |
| Pressure ratio at altitude | 1 | 0.5758 |   |   |   | Standard atmosphere |
| Air density, kg/m3 | 1.204 | 0.6933 |   |   |   | Cabin is unpressurized and heated to 20 C |
| Fan tray | Airflow, cfm | Fan watts | Rise on ground, C | Rise at ceiling, C | Result | Notes |
| FT-185 | 185 | 28 | 11.9078 | 15.5897 | OVER |   |
| FT-245 | 245 | 38 | 9.0631 | 11.8959 | OVER | In stock. Passes on the ground, fails at 14,500 ft. |
| FT-330 | 330 | 55 | 6.8189 | 8.9885 | OK | Chosen |
| FT-330 on a 35 C ramp | 330 | 55 | 7.1678 |   |   | Thinner hot air. Still under 10 C. |
| The fans hold constant speed, so they move the same cubic feet at altitude but the air is 42% lighter. Rise = watts / (density x 1005 J/kg-C x airflow). |   |   |   |   |   |   |
| 3. Isolators under the methane analyzer: IM-25 |   |   |   |   |   |   |
| Tray and analyzer | Value |   |   |   |   | Source |
| Weight, lb | 69 |   |   |   |   | 62 + 7 |
| Holes fore and aft / across, in | 18 | 16 |   |   |   | Larkspur p. 6-1 |
| CG from front holes / from left holes, in | 10.8 | 8.64 |   |   |   | Larkspur p. 6-1 |
| Corner, seen from the front | Share | Load, lb |   |   |   |   |
| Front left | 0.184 | 12.696 |   |   |   |   |
| Front right | 0.216 | 14.904 |   |   |   |   |
| Rear left | 0.276 | 19.044 |   |   |   |   |
| Rear right | 0.324 | 22.356 |   |   |   | Heaviest corner. 72 lb for four IM-15 assumes the load is even. It is not. |
| Floor vibration, peak g at each tone (card 26-031, flat-top spectrum of each 20 s record) |   |   |   |   |   |   |
| Record and tone | Hz | Fore-aft x | Side y | Vertical z | Largest |   |
| 1 Climb 96%, blade 1/rev | 35.2 | 0.109 | 0.132 | 0.239 | 0.239 |   |
| 1 Climb, 3/rev | 105.6 | 0.14 | 0.171 | 0.548 | 0.548 |   |
| 2 Transit 90%, 1/rev | 33 | 0.103 | 0.12 | 0.272 | 0.272 |   |
| 2 Transit, 3/rev | 99 | 0.128 | 0.161 | 0.498 | 0.498 |   |
| 3 Survey 75%, 1/rev | 27.5 | 0.118 | 0.14 | 0.302 | 0.302 |   |
| 3 Survey, 3/rev | 82.5 | 0.112 | 0.133 | 0.418 | 0.418 |   |
| Dynamic / static stiffness; damping ratio | 1.35 | 0.1 |   |   |   | Westermark p. 8 |
|   | IM-15 | IM-25 | IM-35 | IM-50 |   |   |
| Largest static load allowed, lb | 18 | 26 | 36 | 52 |   |   |
| Static stiffness, lb/in | 110 | 165 | 280 | 430 |   |   |
| Heaviest corner | OVER | OK | OK | OK |   |   |
| Natural frequency on four, Hz | 9.1756 | 11.2377 | 14.6391 | 18.1414 |   |   |
| Analyzer, peak g at 35.2 Hz | 0.0219 | 0.0319 | 0.0552 | 0.0918 |   |   |
| Analyzer, peak g at 105.6 Hz | 0.0105 | 0.0134 | 0.0188 | 0.0256 |   |   |
| Analyzer, peak g at 33.0 Hz | 0.028 | 0.0413 | 0.0727 | 0.1238 |   |   |
| Analyzer, peak g at 99.0 Hz | 0.0103 | 0.0132 | 0.0187 | 0.0256 |   |   |
| Analyzer, peak g at 27.5 Hz | 0.044 | 0.0671 | 0.1262 | 0.2368 |   | Survey legs decide it |
| Analyzer, peak g at 82.5 Hz | 0.0108 | 0.014 | 0.0205 | 0.0287 |   |   |
| Worst against 0.10 g limit | OK | OK | OVER | OVER |   |   |
| Both tests | OVER | OK | OVER | OVER |   | Only IM-25 passes both |
| Sag at heaviest corner, in |   | 0.1355 |   |   |   |   |
| Clear above analyzer in 5U, in |   | 0.5625 |   |   |   | Needs 0.40. Sag adds to it. |

… (18 more rows in the original file)

**Sheet: Parts**

| Parts list: in stock and to order |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Stock is Anita's count of 5 June. Need-by date is 1 July. Lead times are working days; Friday 19 June is treated as a holiday. |   |   |   |   |   |   |   |   |   |   |
| Part | Description | Need | On hand | Short | Order | Unit | Lead, days | Unit \$ | Order no later than | Use |
| SI-1000 | Inverter, 1,000 VA | 1 | 0 | 1 | 1 | ea | 7 | 3090 | 2026-06-22 | A11 |
| IM-25 | Isolator | 4 | 0 | 4 | 4 | ea | 8 | 46 | 2026-06-18 | Under A1 tray. Longest lead on the list. |
| FT-330 | Fan tray 2U | 1 | 0 | 1 | 1 | ea | 6 | 610 | 2026-06-23 | A12 |
| M22759/16-4 | Wire, 4 AWG | 116 | 0 | 116 | 120 | ft | 5 | 9.2 | 2026-06-24 | W01, W02, W18, W19 |
| TF-220 | Seat-track fitting, double stud | 4 | 8 | 0 | 0 | ea | 5 | 74 | - | Rack floor fittings |
| PDU-2 | Power distribution chassis, 2U | 1 | 1 | 0 | 0 | ea | 10 | 320 | - | A13. Only one, no spare. |
| 2110-AP | Adapter plate, DP-210 to floor plate | 1 | 1 | 0 | 0 | ea | 10 | 145 | - | A2 on FP-4. Only one, no spare. |
| S-7141-2 | Switch, 2 pole, guarded, 2 A | 1 | 3 | 0 | 0 | ea | 5 | 88 | - | S1 RACK OFF |
| K-2850 | Contactor, 50 A, 28 V coil | 2 | 4 | 0 | 0 | ea | 6 | 165 | - | K1, K2 |
| TB-400 | Terminal block, 2 stud | 5 | 6 | 0 | 0 | ea | 4 | 27 | - | TB1 to TB5 |
| MS3320-1 | Breaker, 1 A | 2 | 11 | 0 | 0 | ea | 3 | 34 | - | CB17, CB25 |
| MS3320-2 | Breaker, 2 A | 3 | 14 | 0 | 0 | ea | 3 | 34 | - | CB13, CB14, CB16 |
| MS3320-5 | Breaker, 5 A | 5 | 16 | 0 | 0 | ea | 3 | 34 | - | CB12, CB15, CB23, CB31, CB32 |
| MS3320-7.5 | Breaker, 7.5 A | 2 | 6 | 0 | 0 | ea | 3 | 34 | - | CB22, CB24 |
| MS3320-20 | Breaker, 20 A | 1 | 4 | 0 | 0 | ea | 3 | 34 | - | CB21 |
| MS25244-30 | Breaker, 30 A | 1 | 2 | 0 | 0 | ea | 4 | 41 | - | CB11 |
| M22759/16-8 | Wire, 8 AWG | 14 | 130 | 0 | 0 | ft | 3 | 4.1 | - | W03 |
| M22759/16-10 | Wire, 10 AWG | 3 | 90 | 0 | 0 | ft | 3 | 2.4 | - | Taps to CB17 and CB25 |
| M22759/16-12 | Wire, 12 AWG | 20 | 220 | 0 | 0 | ft | 3 | 1.62 | - | W09 |
| M22759/16-18 | Wire, 18 AWG | 36 | 600 | 0 | 0 | ft | 3 | 0.61 | - | W10, W12 |
| M22759/16-20 | Wire, 20 AWG | 53 | 950 | 0 | 0 | ft | 3 | 0.44 | - | W04, W07, W11 |
| M22759/16-22 | Wire, 22 AWG | 65 | 1400 | 0 | 0 | ft | 3 | 0.38 | - | W05, W06, W08, W16, W17 |
| M27500-16TG3T14 | Cable, shielded 3 conductor, 16 AWG | 5 | 40 | 0 | 0 | ft | 4 | 4.6 | - | W13 |
| M27500-18TG3T14 | Cable, shielded 3 conductor, 18 AWG | 26 | 85 | 0 | 0 | ft | 4 | 3.8 | - | W14, W15 |
| M27500-22TG2T14 | Cable, shielded twisted pair, 22 AWG | 22 | 380 | 0 | 0 | ft | 4 | 2.1 | - | W22, W24, W25, W26 |
| M27500-22TG3T14 | Cable, shielded 3 conductor, 22 AWG | 17 | 120 | 0 | 0 | ft | 4 | 2.9 | - | W20, W21, W23 |
| RG-142 | Coax, 50 ohm | 5 | 75 | 0 | 0 | ft | 3 | 5.2 | - | W27 |
| CAT5E-AERO | Ethernet cable, shielded | 26 | 210 | 0 | 0 | ft | 4 | 3.3 | - | W28 to W31 |
| HS-050 | Vacuum hose, 1/2 in bore | 13.0833 | 25 | 0 | 0 | ft | 4 | 8 | - | A1 to A2. Do not cut longer than 14 ft. |
| DE9S-K | DE-9 socket kit | 4 | 9 | 0 | 0 | ea | 3 | 14 | - | A1-P2, A7-P2, A7-P3, A3-P2 |
| DE9P-K | DE-9 pin kit | 2 | 7 | 0 | 0 | ea | 3 | 14 | - | A4-P4, A7-P4 |
| DA15P-K | DA-15 pin kit | 1 | 3 | 0 | 0 | ea | 3 | 17 | - | A3-P3 |
| DC37P-K | DC-37 pin kit | 1 | 2 | 0 | 0 | ea | 3 | 24 | - | A7-P5 |
| RN-120 | Resistor, 120 ohm | 1 | 40 | 0 | 0 | ea | 3 | 0.2 | - | R1, in the A3-P2 backshell |
| AN-28R | Side angle pair | 5 | 6 | 0 | 0 | pr | 5 | 36 | - | A11, A1 tray, A3, A4, A5 tray (all over 20 lb) |
| BP-1U | Blank panel 1U | 1 | 10 | 0 | 0 | ea | 3 | 9 | - | U28 |
| BS-12 | Bonding strap, 12 in | 1 | 5 | 0 | 0 | ea | 3 | 11 | - | GND1 |
|   | To order, total |   |   |   |   |   |   | 4988 |   |   |
|   | Anything short that is not being ordered? | None |   |   |   |   |   |   |   |   |
| On hand with the instruments (Shirley, 9 June) |   |   |   |   |   |   |   |   |   |   |
| Ref | Item | Need | Serial |   |   |   |   |   |   |   |
| A1 | Larkspur G-24, and tray 24-9031 | 1 | G24-0388 |   |   |   |   |   |   |   |
| A2 | Merrow DP-210 | 1 | 2110-5512 |   |   |   |   |   |   |   |
| A3 | Calder CL-42 | 1 | CL42-117 |   |   |   |   |   |   |   |
| A4 | Ashgrove OZ-9 | 1 | OZ9-2046 |   |   |   |   |   |   |   |
| A5, A6 | Fennimore APS-6 and pump | 1 | APS-0093 |   |   |   |   |   |   |   |
| A7 | Tolliver DL-16 | 1 | DL16-0451 |   |   |   |   |   |   |   |
| A8 | Pinnock TS-3 | 1 | TS3-771 |   |   |   |   |   |   |   |
| A9 | Corran ES-8 | 1 | ES8-3310 |   |   |   |   |   |   |   |
| A10 | Corran KD-17 | 1 | KD17-092 |   |   |   |   |   |   |   |
| Needed but not in the stock count. Anita to find, or order the same day. |   |   |   |   |   |   |   |   |   |   |
| For | What | Need |   |   |   |   |   |   |   | Notes |
| A3-P1 | Circular plug, 3 socket contacts for 12 AWG, mates with the MS3102 type on A3 | 1 |   |   |   |   |   |   |   | Read shell size and insert off the instrument |
| A4-P1, A5-P1 | Mating power plugs, 3 contact, 20 to 16 AWG | 2 |   |   |   |   |   |   |   | Check the instrument accessory kits |
| A7-P1, A8-P1, A10-P1 | Mating power plugs, 3 contact, 22 to 20 AWG | 3 |   |   |   |   |   |   |   | Check the instrument accessory kits |
| A1-P1, A2-P1 | IEC C13 cord sockets, locking, to take 18 AWG | 2 |   |   |   |   |   |   |   | Locking type, because of the vibration |
| W28 to W31 | RJ45 plugs, shielded | 8 |   |   |   |   |   |   |   |   |

… (5 more rows in the original file)

**Sheet: Notes**

| Assumptions, conflicts and open items |   |   |
|---|---|---|
| Read with the cover note. |   |   |
|   | Subject | Detail |
|   | Assumptions |   |
| 1 | Amps | Every current uses the lowest bus voltage for the condition less the full 1.0 V wiring drop. Real currents are a little lower. |
| 2 | Contactor coils | 10 W each is an allowance. The stock list gives no coil figure. Read it off the part. Bus A on one generator can take about 26 W more than shown before it reaches 28 A. |
| 3 | 4U analyzer width | Larkspur does not give the body width. It needs 0.40 in clear all round on the isolators, so take the rack ears off, do not screw it to the rails, and check that the body is 0.40 in clear of each rail before cutting the angles. |
| 4 | Side angles | Assumed to carry 16.0 in mount spacing, 8.00 in each side of rack centre. Check the flange is wide enough. |
| 5 | Breakers on 115 V AC | MS3320 breakers are used for CB31 and CB32. Check the part is rated for 115 V 60 Hz. |
| 6 | Inverter run contacts | R1 and R2 are jumpered, so the inverter runs whenever CB11 is in. |
| 7 | Neutral | The inverter neutral floats as shipped. It is tied to ground once, at the inverter terminal block, so a short to chassis trips the breaker. |
| 8 | Pump cable | W14 is 18.1 ft: 5 ft inside the rack from the panel down to the rear exit, then 13.1 ft on the aux route. |
|   | Where two sources disagree |   |
| 9 | FP-2 | Table 3-2 lists FP-2 as approved for 60 lb. The cabin plan puts it inside the right-hand exit keep-out (FS 226 to 256). Section 3.7 says nothing is mounted there, so FP-4 is used. |
| 10 | Fan tray position | The handbook allows the top or the bottom. Fennimore allows nothing over the particle inlet, so it goes at the bottom. |
| 11 | Wire gauge | The handbook would allow 22 AWG on some boxes. Vendor contacts are tighter for A3 (14 or 12 AWG), A4 and A5 (20 to 16) and A7 and A8 (24 to 20). The tighter range is used. |
| 12 | Isolators | Anita's four IM-15 add up to 72 lb, but Larkspur's CG figures put 22.4 lb on one corner and the IM-15 is limited to 18 lb. IM-25 used. |
| 13 | Inverter | Shirley's 510 W fits 600 W but the load is 627 VA because of the pump power factor. SI-1000 used. |
|   | Open items |   |
| 14 | Methane tray vibration | Passes the single-direction check. Rocking cannot be ruled out on paper, see Sizing section 3. Measure on the check flight at the four tray corners. |
| 15 | Sample lines | Inlet, exhaust and calibration lines for A1, A3, A4 and the pump exhaust are not in this package. Section 9 of the handbook is not in the extract. |
| 16 | Ceiling port | The plan gives the height (55 in) but not the station. Check that it is over the A5 inlet, 6 in behind the front panel, so the line runs straight up. |
| 17 | Weights | The angles, isolators and blank panel have no listed weight. Weigh the finished rack. 20 lb is left to the contents limit. |
| 18 | Keep-out behind the rack | The rack rear is at FS 258 and the exit keep-out ends at FS 256. Nothing, including hose loops and connectors, may stick out more than 2 in behind the rack. |

## Rack3\_drawings\_2603-01\_to\_03\_revA.pdf

[Open the file](output/Rack3_drawings_2603-01_to_03_revA.pdf) · PDF, 61 KB

```
--- page 1 of 5 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
DIABLO RANGE INSTITUTE FOR ATMOSPHERIC RESEARCH
TITLE
N917DR  RACK 3
RACK ELEVATION
DRAWING NO.
2603-01
REV
A
SHEET
1 OF 2
AIRCRAFT
N917DR
SCALE
1:6 (1 IN = 6 IN)
DATE
17 JUN 2026
DRAWN BY
A. TANAKA
CHECKED BY
APPROVED BY
CABIN FLOOR
1
2
3
4
5
6
7
8
9
10
11
12
13
14
15
16
17
18
19
20
21
22
23
24
25
26
27
28
A12
FAN TRAY, BLOWS UP
HALYARD FT-330
4.00
5.75
12 lb
A11
INVERTER
BRANNOCK SI-1000
7.50
9.10
31 lb
A1
METHANE/CO2 ANALYZER
LARKSPUR G-24
12.19
17.00
69 lb
A3
NO/NO2/NOy ANALYZER
CALDER CL-42
19.75
23.75
54 lb
A10
KEYBOARD/DISPLAY DRAWER, KD-17
28.50
29.40
17 lb
A7
DATA SYSTEM
TOLLIVER DL-16
30.25
32.00
19 lb
A8
GPS AND TIME SERVER, TS-3
33.75
34.65
9 lb
A4
OZONE PHOTOMETER
ASHGROVE OZ-9
35.50
38.10
21 lb
A13
POWER DISTRIBUTION PANEL
PDU-2
40.75
42.50
14 lb
A9
ETHERNET SWITCH, ES-8
44.25
45.15
6 lb
A5/A6
PARTICLE SPECTROMETER + PUMP
FENNIMORE APS-6
46.00
48.60
34 lb
11.00
ISOLATORS AND TRAY, U5. SEE SHEET 2, A AND B
BLANK PANEL, BP-1U. OPEN BEHIND, AIR EXITS UP
53.00
51.25
BASE, IN ABOVE FLOOR
CG, IN
WEIGHT
PANEL A13 MUST SIT 20 TO 50 IN
DRAWER EDGE 26-32
26.1 LOADED RACK
19.0 FITTINGS
SIGNAL CABLES THIS SIDE
POWER AND AC THIS SIDE
inboard, BL 6
outboard, BL 28
FRONT ELEVATION
LOOKING FORWARD FROM THE OPERATOR SEAT. SCALE 1:6
EXIT KEEP-OUT ENDS FS 256. NOTHING FORWARD OF THIS LINE
A12
FULL DEPTH
A11
17 DEEP
A1
22 DEEP
A3
24 DEEP
A10
DEPTH NOT ON VENDOR SHEET
A7
18 DEEP
A8
DEPTH NOT ON VENDOR SHEET
A4
17 DEEP
A13
DEPTH NOT ON VENDOR SHEET
A9
DEPTH NOT ON VENDOR SHEET
A5/A6
20 DEEP
CABIN CEILING PORT, 55.0 ABOVE FLOOR
3.75
A5 INLET LINE, STRAIGHT UP, 18 MAX. NOTHING OVER IT
6.0
2.0
28.0 FITTINGS, FS 259 AND FS 287
REAR, FS 258
FRONT, FS 288
GND1 STRAP BS-12, REAR LOWER RIGHT CORNER, 2.5 MILLIOHM MAX
AIR UP
LOADED RACK CG: FS 273, 26.1 IN, 358 LB
SIDE VIEW
LOOKING OUTBOARD FROM THE AISLE, FORWARD TO THE LEFT. SCALE 1:6
REF
ITEM
U
LB
BASE
CG
A5/A6
Fennimore APS-6 with pump
25-27
34
46.00
48.60
A9
Corran ES-8, switch
24
6
44.25
45.15
A13
PDU-2, power panel
22-23
14
40.75
42.50
A4
Ashgrove OZ-9, ozone
19-21
21
35.50
38.10
A8
Pinnock TS-3, GPS and time
18
9
33.75
34.65
A7
Tolliver DL-16, data system
16-17
19
30.25
32.00
A10
Corran KD-17, keyboard/display
15
17
28.50
29.40
A3
Calder CL-42, NOx
10-14
54
19.75
23.75
A1
Larkspur G-24 on tray, IM-25 isolators
5-9
69
11.00
17.00
A11
Brannock SI-1000, inverter
3-4
31
7.50
9.10
A12
Halyard FT-330, fan tray
1-2
12
4.00
5.75
Harness and connectors, allowance
14
26.00
CONTENTS (limit 320)
300
26.36
R-28 rack, empty
58
25.00
LOADED RACK
358
26.14
A2
Merrow DP-210 pump + plate, on FP-4
42
see sh 2
NOTES
1.
Rack R-28 at FS 258 to 288, BL 6 to 28. Front faces aft. U1 is at the bottom, 4.00 in above the
floor.
2.
Side angles AN-28R, front to rear, under A11, A1 tray, A3, A4 and the A5/A6 tray (heavy lines in
side view). Also use the front rail screws, except on A1.
3.
A1 is not screwed to the rails. Take its rack ears off. It must be free to move 0.40 in every way.
Build per sheet 2, details A and B.
4.
A2 is not in this rack. It goes on floor plate FP-4 per sheet 2, detail C.
5.
Do not use FP-2. It is inside the right-hand exit keep-out, FS 226 to 256.
6.
Nothing sticks out more than 2.0 in behind the rack (exit keep-out) or more than 1.5 in ahead of
the rails. Nothing goes past BL 5 into the aisle.
7.
Four TF-220 double-stud fittings only. TF-100 single-stud fittings are not strong enough here.
8.
Keep signal cables left and power right, seen from the front. Keep AC 6 in from signal cables
except at square crossings.
9.
Check the ceiling port is right over the A5 inlet before fixing the line.
10. Weights are from vendor sheets. Side angles, isolators and the blank panel have none listed.
Weigh the finished rack. Contents must stay under 320 lb.
11. Power: 2603-02. Signals: 2603-03. Hold-down sums: workbook, Weight sheet.
COLOR BARS ON THE FRONT VIEW
28 V from Bus A. Stays on with one generator.
28 V from Bus B. Goes off with one generator.
115 V AC from the inverter, so also Bus A.
Power panel, both buses.
HOLD-DOWN, TENSION PER FITTING WITH 1.15 FACTOR
CASE
G
LB PER FITTING
ALLOWED, LB
Forward
9.0
1,730
1,850
Side
3.0
850
1,850
Up
3.0
309
1,850
Aft
1.5
288
1,850

--- page 2 of 5 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
DIABLO RANGE INSTITUTE FOR ATMOSPHERIC RESEARCH
TITLE
N917DR  RACK 3
MECHANICAL DETAILS
DRAWING NO.
2603-01
REV
A
SHEET
2 OF 2
AIRCRAFT
N917DR
SCALE
AS NOTED
DATE
17 JUN 2026
DRAWN BY
A. TANAKA
CHECKED BY
APPROVED BY
FRONT LEFT
12.7 lb
FRONT RIGHT
14.9 lb
REAR LEFT
19.0 lb
REAR RIGHT
22.4 lb
CG, TRAY + ANALYZER
69 lb, 5.0 ABOVE TRAY UNDERSIDE
8.64
10.80
16.00
18.00
FRONT (TOWARD OPERATOR)
DETAIL A: METHANE TRAY, PLAN
SEEN FROM ABOVE, FRONT AT BOTTOM. SCALE 1:5
AN-28R SIDE ANGLE, BOTTOM OF U5, 11.00 ABOVE FLOOR
A1  LARKSPUR G-24
62 lb, 4U (7.00), 22 DEEP
CG, TRAY + ANALYZER, 6.0 ABOVE ANGLE
TOP OF U9, UNDERSIDE OF A3, 19.75 ABOVE FLOOR
1.00
8.75 (5U)
0.56 CLEAR (0.40 MIN)
TRAY 24-9031, 3/16 THICK
FRONT
REAR
DETAIL B: ISOLATOR STACK, SIDE VIEW
SCALE 1:5. FOUR WESTERMARK IM-25
Four IM-25, bolted through the side angle at 8.00 in each side of rack centre. Do not mix part numbers. Take the rack ears off A1 and leave 0.40 in
clear to both rails, rear parts and the panels above and below. Measure the body width first. Vendor does not give it.
Give the hose, AC cord, COM 1 cable and sample lines a loose loop at A1 so they do not hold the tray. Single-direction check gives 0.067 g on the
survey legs (limit 0.10 g). Measure at the tray corners on the check flight.
EXIT KEEP-OUT
AISLE KEEP-OUT, BL 5
SIDEWALL RACEWAY, BL 29.4 TO 30.9
RACK 3
FRONT
OPERATOR 3
A2 PUMP
ON FP-4
1
2-3
4
5
71 ALONG RACEWAY
HOSE HS-050 AND PUMP CABLE R3-W14
FS 258
FS 288
FS 320
FS 338
DETAIL C: PUMP ON FP-4 AND HOSE ROUTE, PLAN
SEEN FROM ABOVE, FORWARD TO THE LEFT, RIGHT SIDE UP. SCALE 1:16
Hose: 1/2 in bore, silicone, wire-reinforced. Route 11 + 71 + 3 = 85 in, plus 3.0 ft each end = 13.1 ft. Never cut longer than 14.0 ft. Five
bends: 1 down from the A1 port, 2 outboard, 3 aft into the raceway, 4 inboard at FP-4, 5 down to the pump. Six is the limit. Clamp at 18
in or less, about 10 clamps. Any loop behind the rack stays aft of FS 256. W14 is shielded and runs beside the hose, away from signal
cables.
CABIN FLOOR
FP-4
A2  MERROW DP-210
38 lb + 4 lb PLATE = 42 lb (LIMIT 50)
CG 4.2 ABOVE FEET
FP-4 LIMIT: CG 8.0 ABOVE FLOOR
12.0 x 7.0 FEET, M6
PLATE 2110-AP
DETAIL D: PUMP, SIDE VIEW
SCALE 1:6. THICKNESS OF PLATES NOT TO SCALE
CG FS 273, BL 17
28.0
19.0
FS 259, BL 26.5
FS 259, BL 7.5
FS 287
FS 287
GND1, rear lower right corner
DETAIL E: FLOOR FITTINGS, PLAN
FOUR TF-220 DOUBLE STUD. SCALE 1:12
CASE
G
LB/FITTING
Forward
9.0
1,730 aft pair
Aft
1.5
288 fwd pair
Side
3.0
850 one side
Up
3.0
309 all
Down
6.0
none
ALLOWED
1,850
Tension per fitting with the 1.15 fitting factor. 358 lb at
26.1 in.
NOTES
1.
Detail A is drawn in the same sense as the vendor sheet: rear is away from you, left
is your left when you stand at the front.
2.
Corner loads are static. The CG is not in the middle, so the rear right mount carries
22.4 lb. IM-15 (18 lb) is overloaded there. IM-35 and IM-50 carry it but pass too
much of the 27.5 Hz propeller vibration.
3.
The eight IM-15 in stock are not to be used here.
4.
FP-4 is FS 320 to 338, right side. Bolt A2 to plate 2110-AP and the plate to FP-4.
Pump rubber feet stay on.
5.
Connect the hose at A1 (1/2 in compression fitting on the rear panel). Pump port
size is not on the vendor sheet. Check it and make up the end to suit.
6.
Use silicone or PTFE-lined hose only. No PVC.
7.
Clean bonding surfaces to bare metal and reseal. GND1 strap to read 2.5 milliohm
or less.
8.
Torque fittings and mounts to the fitting and mount makers' values. They are not in
the files for this package.
9.
Sample inlet, exhaust and calibration lines for A1, A3 and A4, and the pump
exhaust, are not on this drawing.

--- page 3 of 5 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
DIABLO RANGE INSTITUTE FOR ATMOSPHERIC RESEARCH
TITLE
N917DR  RACK 3
POWER SCHEMATIC
DRAWING NO.
2603-02
REV
A
SHEET
1 OF 2
AIRCRAFT
N917DR
SCALE
NONE
DATE
17 JUN 2026
DRAWN BY
A. TANAKA
CHECKED BY
APPROVED BY
MISSION POWER PANEL
MPP, FS 92, existing
BUS A
28 V DC
CB1  35 A
RTN A
R3-W01-P
4 AWG, 26 ft
R3-W01-R
TB1
1
2
K1
A1
A2
R3-W18-P, 4 AWG
COIL
X1
X2
CB17
1 A
10 AWG
R3-W16, 22 AWG
R3-W18-R, 4 AWG
BUS A BAR
TB3  RETURN A
CB11  30 A
R3-W03   8 AWG   4 ft   22.8 A   drop 0.52 V
P
R
G
POS stud
NEG stud
CHASSIS stud
A11
INVERTER
SI-1000, DC IN
CB12  5 A
R3-W04   20 AWG   6 ft   2.4 A   drop 0.67 V
P
R
+ terminal
- terminal
A12
FAN TRAY FT-330
CB13  2 A
R3-W05   22 AWG   6 ft   0.8 A   drop 0.54 V
P
R
G
V+
V-
FG
A9
ETHERNET
SWITCH ES-8
CB14  2 A
R3-W06   22 AWG   6 ft   1.3 A   drop 0.64 V
P
R
G
J1-1
J1-2
J1-3
A8
GPS / TIME
SERVER TS-3
CB15  5 A
R3-W07   20 AWG   5 ft   3.7 A   drop 0.76 V
P
R
G
J1-1
J1-2
J1-3
A7
DATA SYSTEM
DL-16
CB16  2 A
R3-W08   22 AWG   5 ft   1.0 A   drop 0.56 V
P
R
G
J1-1
J1-2
J1-3
A10
KEYBOARD /
DISPLAY KD-17
BUS B
28 V DC
CB2  35 A
RTN B
R3-W02-P
4 AWG, 26 ft
R3-W02-R
TB2
1
2
K2
A1
A2
R3-W19-P, 4 AWG
COIL
X1
X2
CB25
1 A
10 AWG
R3-W17, 22 AWG
R3-W19-R, 4 AWG
BUS B BAR
TB4  RETURN B
CB21  20 A
R3-W09   12 AWG   6 ft   14.5 A   drop 0.74 V
P
R
G
J1-A
J1-B
J1-C
A3
NOx ANALYZER
CL-42
CB22  7.5 A
R3-W10   18 AWG   6 ft   5.1 A   drop 0.77 V
P
R
G
J1-B  (+)
J1-A  (return)
J1-C
A4
OZONE
OZ-9
CB23  5 A
R3-W11   20 AWG   7 ft   2.7 A   drop 0.77 V
P
R
G
J1-A
J1-B
J1-C
A5
PARTICLES
APS-6
CB24  7.5 A
R3-W12   18 AWG   7 ft   3.9 A   drop 0.78 V
P
R
RED lead
BLACK lead
A6
SAMPLE PUMP
S1 POLE 1
S1 POLE 2
S1  RACK OFF
S-7141-2, guarded, 2 pole
Opens both contactors.
Poles share no circuit.
W12 is spliced to the pump leads, 18 AWG
A4 PINS ARE SWAPPED FROM A3 AND A5:
CONTACT A IS RETURN, B IS +28 V
AC, 115 V 60 Hz. ALL CABLE SHIELDED THREE CONDUCTOR
H
N
G
N-G BOND
HERE ONLY
R3-W13  16 AWG  4 ft
TB5-1 (N), TB5-2 (G)
CB31  5 A
R3-W14  18 AWG
18.1 ft   2.9 A
J1-L
J1-N
J1-E
A2
VACUUM PUMP
DP-210, ON FP-4
CB32  5 A
R3-W15  18 AWG
5.0 ft   2.7 A
J1-L
J1-N
J1-E
A1
METHANE/CO2
ANALYZER G-24
RACK CHASSIS, THEN GND1 STRAP TO STRUCTURE
R1-R2 jumpered:
runs when CB11 is in
NOTES
1.
Bus A carries methane, pump, data, GPS, switch, display and fan. Bus B carries NOx,
ozone and particles. Bus B drops by itself if a generator is lost. Never wire ozone to Bus A.
2.
No point in the rack joins Bus A to Bus B. TB3 and TB4 are separate and are not joined to
each other or to chassis.
3.
Returns run by wire to the MPP. Structure carries no return current.
4.
P is +28 V, R is return, G is chassis, all the same gauge. Chassis wires land on the panel
ground stud. Vendor contact letters are as printed on each box.
5.
Feeder length: 240 in on plan 2600-10 C plus 3.0 ft each end = 26 ft.
6.
Amps are the highest steady value in any condition, at lowest bus voltage. Drop is MPP to
equipment, 1.0 V allowed. Breaker and contactor drops are not included.
7.
W14 and W15 plug into IEC C14 inlets with locking C13 sockets. Shields of W13, W14 and
W15 bond to the chassis at both ends.
8.
Breakers are trip-free push-pull. CB31 and CB32 switch the hot side only.
9.
K1 and K2 are fed ahead of their own contacts, so RACK OFF opens them and guard-down
closes them. The taps are 10 AWG so the 35 A breaker at the MPP may protect them.
10.
MPP CB1 and CB2 are existing. Tag the MPP end R3.
11.
Run the pump before A1 and keep it on while A1 is on.
CONDITION (LIMIT 28 A EACH FEEDER)
BUS A
BUS B
S1 ground, step 1: methane warming, A7 to A10 off
25.3 A
26.2 A
S1 ground, step 2: methane warm, all on
23.7 A
25.3 A
S2 airborne, both generators
24.2 A
22.3 A
S2, Bus B back on, B instruments warming
24.2 A
26.7 A
S3 airborne, one generator
26.8 A
off
Switching everything on together on the ground puts Bus A at 31.3 A. Follow the power-up order.
LOAD SUMMARY
LINE KEY
Bus A +28 V
Bus B +28 V
Return
AC hot (solid) and neutral (dashed)
Chassis ground

--- page 4 of 5 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
DIABLO RANGE INSTITUTE FOR ATMOSPHERIC RESEARCH
TITLE
N917DR  RACK 3
POWER PANEL AND WIRE SCHEDULE
DRAWING NO.
2603-02
REV
A
SHEET
2 OF 2
AIRCRAFT
N917DR
SCALE
PANEL 1:2, REST NONE
DATE
17 JUN 2026
DRAWN BY
A. TANAKA
CHECKED BY
APPROVED BY
30
CB11
INVERTER
5
CB12
FAN
2
CB13
SWITCH
2
CB14
GPS
5
CB15
DATA
2
CB16
DISPLAY
1
CB17
K1 COIL
20
CB21
NOx
7.5
CB22
OZONE
5
CB23
PARTICLES
7.5
CB24
PART. PUMP
1
CB25
K2 COIL
5
CB31
VAC PUMP AC
5
CB32
METHANE AC
S1
RACK OFF
GUARDED
BUS A
BUS B
AC
19.00
3.47 (2U)
0.95
1.50
1.95 TYP
Panel at U22-U23, 40.75 to 44.25 in above the floor. Drill to suit each breaker bushing. Labels as shown, white on black or black on white, 1/8 in high or more.
A13 POWER DISTRIBUTION PANEL, FRONT
PDU-2 CHASSIS. SCALE 1:2. LINE MARKS DIVIDE BUS A FROM BUS B AND AC
WIRE LIST AND BREAKER SCHEDULE
WIRE
FROM
TO
CARRIES
AWG
FT
AMPS
BREAKER
RATING
% USED
DROP, V
R3-W01
CB1, RTN A at MPP
TB1-1, TB1-2
Feeder, Bus A, +28 V and return
4
26.0
26.8
CB1 (MPP)
35 A
77%
0.39
R3-W02
CB2, RTN B at MPP
TB2-1, TB2-2
Feeder, Bus B, +28 V and return
4
26.0
26.7
CB2 (MPP)
35 A
76%
0.39
R3-W03
CB11, TB3
A11 POS, NEG, chassis
Inverter DC in
8
4.0
22.8
CB11
30 A
76%
0.52
R3-W04
CB12, TB3
A12 + and -
Fan tray
20
6.0
2.4
CB12
5 A
48%
0.67
R3-W05
CB13, TB3
A9 V+, V-, FG
Ethernet switch
22
6.0
0.8
CB13
2 A
39%
0.54
R3-W06
CB14, TB3
A8-J1 1, 2, 3
GPS and time server
22
6.0
1.3
CB14
2 A
65%
0.64
R3-W07
CB15, TB3
A7-J1 1, 2, 3
Data system
20
5.0
3.7
CB15
5 A
74%
0.76
R3-W08
CB16, TB3
A10-J1 1, 2, 3
Keyboard/display drawer
22
5.0
1.0
CB16
2 A
52%
0.56
R3-W09
CB21, TB4
A3-J1 A, B, C
NOx analyzer
12
6.0
14.5
CB21
20 A
73%
0.74
R3-W10
CB22, TB4
A4-J1 B (+), A (return), C
Ozone photometer
18
6.0
5.1
CB22
7.5 A
68%
0.77
R3-W11
CB23, TB4
A5-J1 A, B, C
Particle spectrometer
20
7.0
2.7
CB23
5 A
55%
0.77
R3-W12
CB24, TB4
A6 red (+), black (return)
Particle sample pump
18
7.0
3.9
CB24
7.5 A
52%
0.78
R3-W13
A11 H, N, G
CB31, CB32, TB5
Inverter output
16
4.0
5.5
none
-
-
0.21 AC
R3-W14
CB31, TB5
A2-J1 at FP-4
Vacuum pump
18
18.1
2.9
CB31
5 A
59%
0.66 AC
R3-W15
CB32, TB5
A1-J1
Methane analyzer
18
5.0
2.7
CB32
5 A
55%
0.17 AC
R3-W16
CB17 to S1 pole 1 to K1-X1
K1-X2 to TB3
Bus A contactor coil
22
2.0
-
CB17
1 A
-
-
R3-W17
CB25 to S1 pole 2 to K2-X1
K2-X2 to TB4
Bus B contactor coil
22
2.0
-
CB25
1 A
-
-
R3-W18
TB1 to K1 to Bus A bar; TB1 to TB3
(inside A13)
Bus A main, tap 10 AWG
4
1.5
-
CB1 (MPP)
35 A
-
-
R3-W19
TB2 to K2 to Bus B bar; TB2 to TB4
(inside A13)
Bus B main, tap 10 AWG
4
1.5
-
CB2 (MPP)
35 A
-
-
% USED is highest steady amps over breaker rating, 80% allowed. Full checks and formulas are in the workbook, Wires sheet.
TERMINAL BLOCKS (TB-400, two studs, inside A13)
BLOCK
STUD 1
STUD 2
TB1
W01-P, W18-P to K1-A1, tap to CB17
W01-R, W18-R to TB3
TB2
W02-P, W19-P to K2-A1, tap to CB25
W02-R, W19-R to TB4
TB3
W18-R, W03-R, W04-R, W05-R (linked to stud 2)
W06-R, W07-R, W08-R, W16-R
TB4
W19-R, W09-R, W10-R (linked to stud 2)
W11-R, W12-R, W17-R
TB5
AC neutral: W13-N, W14-N, W15-N
AC ground: W13-G, W14-G, W15-G, jumper to chassis stud
PANEL NOTES
1.
CB11, K1 and K2 wires take no. 10 lugs. No more than four lugs on one stud.
2.
Cover all terminals on the rear. Separate the AC breakers and TB5 from the DC side with an insulating barrier.
3.
Panel ground stud: chassis wires from W03 and W05 to W11, TB5-2 and the GND1 strap path.
4.
S1 guard down is ON. Guard up and switch thrown is OFF.
5.
Breakers for the fan and the pump are never pulled while the boxes they serve are on.
POWER CONNECTOR PINS
BOX
CONN
+28 V / H
RTN / N
CHAS / G
TAKES AWG
A1
J1 (C14)
L
N
E
18, cord
A2
J1 (C14)
L
N
E
18, cord
A3
J1
A
B
C
14, 12
A4
J1
B
A
C
20 to 16
A5
J1
A
B
C
20 to 16
A6
leads
red
black
-
18
A7
J1
1
2
3
24 to 20
A8
J1
1
2
3
24 to 20
A9
term.
V+
V-
FG
22 to 14
A10
J1
1
2
3
22 to 18
A11
DC studs
POS
NEG
stud
to 8
A11
AC term.
H
N
G
-
A12
term.
+
-
-
22 to 16
A4 is the odd one out. Contact A is return and contact B is +28 V. A3 and A5 are the other
way round. Meter it before plugging in.
WHY THESE SIZES
W01, W02: 4 AWG. 6 AWG puts the worst circuit just over 1.0 V.
W09: 12 AWG. NOx warm-up is 14.5 A and 14 AWG is good for 14 A in a bundle.
W10: 18 AWG. 20 AWG would carry it but leaves too little voltage in hand.
CB11: 30 A. Warm-up draws 22.8 A, so 25 A would be over 80%.
CB24: 7.5 A. 5 A meets the 80% rule but the motor starts at 22 A.
CB31: 5 A. The pump starts at 10.9 A for 0.8 s, which a thermal breaker rides through.
BEFORE FIRST POWER
1.
All breakers out, S1 OFF. Ohm check TB1-1 to TB2-1 and TB3 to TB4: open.
2.
TB3 and TB4 to chassis with boxes unplugged: open.
3.
Rack chassis to airframe through GND1: 2.5 milliohm or less.
4.
MPP CB1 and CB2 in, rack breakers still out. Read 28 V at TB1 and TB2, right way round.
5.
S1 ON. Push CB17 and CB25. K1 and K2 pull in. Throw S1 to OFF. Both drop out.
6.
Meter every J1 plug for polarity before it goes on a box.
7.
CB11 in with A1 and A2 unplugged. Read 115 V at CB31 and CB32, and 0 V neutral to ground.

--- page 5 of 5 ---
8
8
7
7
6
6
5
5
4
4
3
3
2
2
1
1
A
A
B
B
C
C
D
D
DIABLO RANGE INSTITUTE FOR ATMOSPHERIC RESEARCH
TITLE
N917DR  RACK 3
SIGNAL INTERCONNECT
DRAWING NO.
2603-03
REV
A
SHEET
1 OF 1
AIRCRAFT
N917DR
SCALE
NONE
DATE
17 JUN 2026
DRAWN BY
A. TANAKA
CHECKED BY
APPROVED BY
A7  DATA SYSTEM
TOLLIVER DL-16
A1
METHANE
G-24
J2 COM 1
DE-9 male on box
J2 COM1
DE-9 male on box
3
TXD
2
Receive, in
2
RXD
3
Transmit, out
5
GND
5
SG
W20
22TG3, 5.5 ft
shield open here
RS-232  19200 8N1.  BOTH ENDS ARE DTE: PINS 2 AND 3 CROSS
A4
OZONE
OZ-9
J4
DE-9 female on box
J3 COM2
DE-9 male on box
2
Data out
2
Receive, in
3
Data in
3
Transmit, out
5
SG
5
SG
W21
22TG3, 4.5 ft
shield open here
RS-232  9600 8N1.  A4 IS DCE: PINS GO STRAIGHT THROUGH
A3
NOx
CL-42
J2
DE-9 male on box
J4 COM3
DE-9 female on box
2
TxA
4
RXD-B
3
TxB
3
RXD-A
7
RxA
2
TXD-B
8
RxB
1
TXD-A
5
SG
5
SG
W22
22TG2, 5 ft
shield open here
W23
22TG3, 5 ft
shield open here
R1 120 OHM (RN-120), PINS 7 TO 8, INSIDE A3-P2 BACKSHELL
RS-422  38400 8N1.  CALDER "A" = TOLLIVER "B". DO NOT WIRE A TO A.
J3 ANALOG
DA-15 female on box
J5 ANALOG IN
DC-37 female on box
1
NO
1
AI0 +
9
common
20
AI0 -
2
NO2
2
AI1 +
10
common
21
AI1 -
3
NOy
3
AI2 +
11
common
22
AI2 -
W24
22TG2, 5 ft
shield open here
W25
22TG2, 5 ft
shield open here
W26
22TG2, 5 ft
shield open here
0 TO 10 V, DIFFERENTIAL.  LEAVE J5 PINS 19 AND 37 (ANALOG GROUND) OPEN
A3 commons are already on its chassis. Tying AI- to analog ground would make a ground loop.
A9  SWITCH
CORRAN ES-8
A5
PARTICLES APS-6
100BASE-TX
J2
PORT 1
W28
Cat 5e, RJ45, 4.5 ft
PORT 2
J7 LAN
W29
Cat 5e, RJ45, 5.5 ft
A10
KEYBOARD/DISPLAY
KD-17
LAN
PORT 4
W31
Cat 5e, 8 ft, slack for drawer
A8
GPS AND TIME SERVER
PINNOCK TS-3
J2 LAN
PORT 3
W30
Cat 5e, RJ45, 5 ft. NTP + position
J3 1PPS
J6 PPS
W27   RG-142, BNC both ends, 4.5 ft
1 PPS, 5 V TTL. 50 OHM IS INSIDE A7. NO EXTERNAL TERMINATOR
J4 ANT
W32  ROOF ANTENNA CABLE, EXISTING, FS 262, TNC
PORTS 5 TO 8 SPARE
SHIELDED RJ45 AT BOTH ENDS OF W28 TO W31, PINS STRAIGHT THROUGH
PLUGS TO MAKE (ONE KIT EACH)
PLUG
KIT
ON CABLE
A1-P2
DE9S-K socket
W20
A4-P4
DE9P-K pin
W21
A3-P2
DE9S-K socket + R1
W22, W23
A3-P3
DA15P-K pin
W24, W25, W26
A7-P2
DE9S-K socket
W20
A7-P3
DE9S-K socket
W21
A7-P4
DE9P-K pin
W22, W23
A7-P5
DC37P-K pin
W24, W25, W26
RS-422 IDLE CHECK, TO SG
A3 UNPLUGGED
A7 NAME
A3-J2 pin 2 (TxA)
about +3.8 V
RXD-B, positive
A3-J2 pin 3 (TxB)
about +0.3 V
RXD-A, negative
NOTES
1.
Shields of W20 to W26: bond at the A7 backshell clamp only. At the instrument end cut back
and insulate.
2.
22TG2 is M27500-22TG2T14. 22TG3 is M27500-22TG3T14. Twisted, shielded.
3.
Signal cables run on the left of the rack seen from the front, 6 in from AC, crossing at right
angles only.
4.
Label each end within 3 in of the connector: R3-W20 and so on.
5.
Lengths are estimates from box heights plus 4 ft. Check with a string before cutting.
6.
Leave a loose loop at A1 (it moves 0.40 in on its isolators).
7.
A7 logs A1, A3 and A4 by serial, A5 by LAN, time and position by LAN, and A3 analog as the
backup.
8.
A2, A6, A11 and A12 have no data connection.
```
