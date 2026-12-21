# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CWL75H\_architecture\_diagram.pdf

[Open the file](output/CWL75H_architecture_diagram.pdf) · PDF, 45 KB

```
CWL75H fuel cell hybrid wheel loader: HV architecture
Sized to CWL75H-SYS-003 rev C. For the architecture freeze, Thursday 19 November 2026
Powertrain 571 kg dry, limit 600 kg
One fuel cell, one DC/DC, one pack, two cylinders
350 V class HV DC bus
288 to 403 V, set by the pack
Hydrogen cylinders
2 x HT-155
Type IV, 155 L each, 350 bar
7.44 kg full, 7.06 kg usable
430 mm dia. x 1,480 mm
2 x 61 kg empty
Regulator, lines, frame: 46 kg
Fuel cell module
FC-32A
Northlake NL32-G3
32 kW net new
27.1 kW aged, at 1,500 m
108 to 188 V
Minimum 6.4 kW, 118 kg
Boost DC/DC converter
DC-40B
Corrigan CB40-200
40 kW in, one way
80 to 200 V, 340 A in
250 to 450 V out
97% efficient, 21 kg
H2
1
Peak 267 A
RMS 267 A
at 120 V
2
Pk 108 A
RMS 108 A
Battery pack (ESS)
ES-25P
Teviot, NMC power, 96s, 236 kg
24.6 kWh new, 19.7 kWh at end of life
11.8 kWh usable, SOC 25 to 85%
10 s: 108 kW out, 74 kW in
Continuous: 56 kW out, 40 kW in
No converter: sits directly on the bus
Contactors
Pack fuse
3
Discharge peak 266 A
Charge peak 198 A
RMS 80 A
Discharge peak: fuel cell trip (R6)
Charge peak: regen with fuel cell at full (R7)
4
Peak 157 A
RMS 76 A
Regen peak 102 A
Traction inverter and motor, locked
TD-62, PMSM
35 kW continuous, 62 kW for 30 s
Drives the axles, sends regen back
5
Peak 126 A
RMS 62 A
Pump inverter and motor, locked
HD-48, PMSM
28 kW continuous, 48 kW for 30 s
Feeds loader hydraulics and steering
6
Peak 10 A
RMS 10 A
Averages. Fuse on
loads-on current
HV auxiliaries
Cab compressor, cab heater,
radiator fans, ESS chiller, ESS heater
Average 2.9 kW hot day, 2.1 kW cold day
Loads on: 15 A hot day, 22 A cold day
All on: 33 A
7
Peak 4 A
RMS 4 A
Average
24 V converter, 2.5 kW, 90% efficient
Pumps, fans, lights, controllers
Average 1.2 kW at the bus
Full output: 10 A
HV branch currents for fuses and cable
No.
Branch
At, V
Peak, A
RMS, A
Equipment limit, A
Peak is set by
1
Fuel cell to DC/DC
120
267
267
340
Module at rated power, held continuously
2
DC/DC to bus
288
108
108
135
New stack, sea level, held continuously
3a
ESS, discharge
288
266
80
375
Fuel cell trip at the highest bus load (R6)
3b
ESS, charge
288
198
80
257
Full regen with new stack at full (R7)
4
Traction inverter
288
157
76
215
Roading cycle
5
Pump inverter
288
126
62
167
Truck loading cycle
6
HV auxiliaries
288
10.2
10.2
32.6
Hot-day average, see box for loads-on amps
7
24 V converter
288
4.0
4.0
9.6
Hot-day average
Load currents only. No fuse or cable factor is applied. Fuse ratings and cable sizes are still to be chosen.
Basis
Amps are at 288 V, the pack minimum, except branch 1 at module voltage.
RMS is over the worst single cycle. Branches 1 and 2 can run at full all day.
Equipment limit: branch 1 is the DC/DC input rating, branch 2 the DC/DC
power rating, branch 3 the 10 s rating, branches 4 and 5 the 30 s rating,
branch 6 every HV auxiliary on, branch 7 full converter output.
ESS RMS: aged stack at 1,500 m, hot-day auxiliaries.
Key
Selected now
Locked or carried over
HV DC
Hydrogen
Figures come from CWL75H_energy_side_sizing.xlsx, sheet Branch amps.
```

## CWL75H\_energy\_side\_sizing.xlsx

[Open the file](output/CWL75H_energy_side_sizing.xlsx) · Excel workbook, 4.6 MB

**Sheet: Summary**

| CWL75H hybrid powertrain: energy side sizing |   |   |   |   |
|---|---|---|---|---|
| For the architecture freeze, Thursday 19 November 2026. Requirements: CWL75H-SYS-003 rev C. |   |   |   |   |
| All of R1 to R12 are met, at 571 kg against the 600 kg limit. |   |   |   |   |
| The picks |   |   |   |   |
| Item | Part number | Qty | Ratings | Mass, kg |
| Fuel cell module | FC-32A | 1 | 32 kW net new, 27.1 kW at end of life and 1,500 m, 108 to 188 V | 118 |
| DC/DC converter | DC-40B | 1 | 40 kW, 80 to 200 V in, 340 A in, 97% efficient | 21 |
| ESS pack | ES-25P | 1 | 24.6 kWh, 288 to 403 V, 108 kW out and 74 kW in for 10 s | 236 |
| Hydrogen cylinders | HT-155 | 2 | 155 L each, 350 bar, 7.06 kg usable in all | 122 |
| Fixed items | SYS-003 |   | Hydrogen fittings and frame, ESS mounts, junction box | 74 |
| Total |   |   |   | 571 |
| The two blocks |   |   |   |   |
|   | Morning |   | Afternoon |   |
| Mean bus load, kW | 23.3698 |   | 23.3487 |   |
| Fuel cell mean needed, kW at bus | 23.84 |   | 23.8023 |   |
| Fuel cell available, kW at bus | 26.2598 |   | 26.2598 |   |
| SOC start to end | 76.0% to 78.1% |   | 76.0% to 80.2% |   |
| Lowest SOC (limit 25%) | 0.398 |   | 0.3266 |   |
| Hydrogen used, kg | 5.9603 |   | 5.9908 |   |
| Usable hydrogen left | 0.1558 |   | 0.1514 |   |
| Where it is tight |   |   |   |   |
| Hydrogen: 0.36 kg above the R11 reserve. This holds only if the dispenser corrects for temperature. Stopping at 350 bar with 40 °C gas leaves 9.2% against the 10% needed. |   |   |   |   |
| Energy: the fuel cell has 2.4 kW over the block mean. About 3% more drive load than EM-2 logged takes the afternoon SOC down to the floor (what-if runs in Checks and notes). |   |   |   |   |
| Mass: 29 kg left. The next fuel cell up, FC-45A with its converter, would make 619.5 kg. |   |   |   |   |
| Where to look |   |   |   |   |
| Requirements | Margin against each of R1 to R12, and bay fit |   |   |   |
| Loads | By cycle and by block |   |   |   |
| Picks | Every rating used, and the derived figures |   |   |   |
| Screening | Why each other candidate is out |   |   |   |
| SOC | Charts and step table for both blocks |   |   |   |
| Hydrogen, Mass | Per block, and the rollup |   |   |   |
| Branch amps | Peak and RMS for fuses and cable |   |   |   |
| Checks and notes | What-if runs, assumptions, open points |   |   |   |
| Grey tabs | Inputs, source data and the 1 Hz runs |   |   |   |

**Sheet: Requirements**

| Margin against R1 to R12 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| SYS-003 rev C. "Need" already includes the 10% factor where the requirement has one. Margin % is margin over need. |   |   |   |   |   |   |   |   |
| No. | What is checked | Need | Have | Unit | Margin | Margin, % | Result | Basis |
| R1 | Pack minimum voltage | 280 | 288 | V | 8 | 0.0286 | MET | Pack sits straight on the bus, so pack voltage is bus voltage. |
| R1 | Pack maximum voltage | 420 | 403 | V | 17 | 0.0405 | MET |   |
| R2 | Fuel cell output at the bus at 1,500 m and +40 °C, against the block mean | 23.84 | 26.2598 | kW | 2.4198 | 0.1015 | MET | Hot-day auxiliaries (4.1 kW) govern over cold (3.0 kW). No ambient derate to +40 °C. Aged stack. Need includes pack losses. |
| R3 | Fuel cell loss at 10,000 h, against the loss at which the energy stops balancing | 0.1829 | 0.1 | % | 0.0829 | 0.4534 | MET | Every check in this table uses the aged module unless it says new. |
| R3 | ESS energy left, against the least that still meets R5 | 0.6408 | 0.8 | % | 0.1592 | 0.2485 | MET | 80% of nameplate at end of life. |
| R4 | Morning: SOC at end against start | 0.76 | 0.781 | SOC | 0.021 | 0.0277 | MET | No plug-in energy. Start SOC and fuel cell control rule are assumed, see Inputs. |
| R4 | Afternoon: SOC at end against start | 0.76 | 0.8024 | SOC | 0.0424 | 0.0558 | MET |   |
| R4 | Lowest SOC in either block | 0.25 | 0.3266 | SOC | 0.0766 | 0.3063 | MET | Lowest point is at the end of the long truck loading step in the afternoon. |
| R4 | Highest SOC in either block | 0.85 | 0.8024 | SOC | 0.0476 | 0.056 | MET |   |
| R5 | Usable pack energy at end of life | 9.458 | 11.808 | kWh | 2.35 | 0.2485 | MET | Deepest draw is 8.60 kWh at the cells, afternoon, roading then 90 min of truck loading. |
| R6 | Pack 10 s discharge with the fuel cell tripped | 84.1323 | 108 | kW | 23.8677 | 0.2837 | MET | Highest bus load is 76.5 kW, in truck loading, auxiliaries included. |
| R7 | Pack 10 s charge under full regen | 62.6884 | 74 | kW | 11.3116 | 0.1804 | MET | Regen 28.9 kW, less cold-day aux, plus 31.0 kW from a new stack at sea level. With the aged stack at 1,500 m the need is 57.4 kW. |
| R8 | Pack RMS over the worst duty cycle | 56 | 23.1368 | kW | 32.8632 | 0.5868 | MET | Worst single truck loading cycle in the two block runs. |
| R9 | DC/DC input voltage, low end | 108 | 80 | V | 28 | 0.2593 | MET | Module voltage at rated load, end of life. |
| R9 | DC/DC input voltage, high end | 188 | 200 | V | 12 | 0.0638 | MET | Module voltage at no load. |
| R9 | DC/DC continuous power | 35.2 | 40 | kW | 4.8 | 0.1364 | MET | New module is the higher. |
| R9 | DC/DC continuous input current | 293.333 | 340 | A | 46.6667 | 0.1591 | MET | New 266.7 A, aged 266.7 A, before the 10%. |
| R10 | SOC after an 8 min retrieval from the bottom of the window | 0.1 | 0.1586 | SOC | 0.0586 | 0.5861 | MET | 9 kW traction plus 4.1 kW auxiliaries, fuel cell off, aged pack. |
| R11 | Hydrogen left after the thirstier block | 0.1 | 0.1514 | of usable | 0.0514 | 0.5144 | MET | Afternoon uses 5.99 kg of 7.06 kg usable. Needs a dispenser that corrects for temperature, see Hydrogen. |
| R12 | Powertrain mass, dry | 600 | 571 | kg | 29 | 0.0483 | MET | Breakdown on the Mass sheet. |
| Space, SYS-003 section 4 |   |   |   |   |   |   |   |   |
|   | Bay | Available | Used | Unit | Spare |   | Result | Basis |
|   | Fuel cell, length | 1060 | 900 | mm | 160 |   | FITS |   |
|   | Fuel cell, width | 600 | 560 | mm | 40 |   | FITS |   |
|   | Fuel cell, height | 480 | 450 | mm | 30 |   | FITS |   |
|   | ESS, length | 1100 | 1040 | mm | 60 |   | FITS |   |
|   | ESS, width | 620 | 600 | mm | 20 |   | FITS |   |
|   | ESS, height | 420 | 350 | mm | 70 |   | FITS |   |
|   | Cylinders, length | 1560 | 1530 | mm | 30 |   | FITS | Valve included, 25 mm clear each end |
|   | Cylinders, width | 950 | 935 | mm | 15 |   | FITS | Side by side, 25 mm clear between and to the walls |
|   | Cylinders, height | 490 | 480 | mm | 10 |   | FITS | Single layer, 25 mm clear top and bottom |

**Sheet: Loads**

| Loads by cycle and by block |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Power at the bus. Auxiliaries are added at the constant average for the worse day. Positive = drawn, negative = regen. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| By cycle |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cycle | Name | Length, s | Traction mean, kW | Pump mean, kW | Drives mean, kW | Aux, kW | Bus mean, kW | Bus peak, kW | Highest regen to bus, kW | Traction peak, kW | Traction regen peak, kW | Pump peak, kW | Pack RMS, fuel cell at full, kW |
| TL | Truck loading | 900 | 13.2532 | 13.9441 | 27.1973 | 4.0839 | 31.2812 | 76.4839 | -8.3494 | 39.8 | -16.6 | 36.2 | 22.7309 |
| LC | Load and carry | 600 | 13.0207 | 6.2322 | 19.2528 | 4.0839 | 23.3367 | 72.4839 | -23.2494 | 39.8 | -29.3 | 32.6 | 17.3749 |
| RD | Roading and ramp | 300 | 12.4723 | 1.8697 | 14.342 | 4.0839 | 18.4259 | 51.6839 | -25.9494 | 45.1 | -29.3 | 4.1 | 19.7418 |
| GR | Grading, backdrag | 600 | 11.8275 | 4.7167 | 16.5442 | 4.0839 | 20.6281 | 36.6839 | -3.2494 | 26.4 | -8.5 | 10 | 12.2369 |
| ID | Key-on idle | any | 0 | 0 | 0 | 4.0839 | 4.0839 | 4.0839 | 0 | 0 | 0 | 0 | 22.176 |
| Drive RMS over the worst single cycle, kW |   |   | 21.8494 | 17.8274 | Traction worst in RD, pump worst in TL. Regen is shown with the lighter cold-day auxiliaries, which leaves more for the pack. |   |   |   |   |   |   |   |   |
| Worst |   |   |   |   |   |   | 31.2812 | 76.4839 | -25.9494 | 45.1 | -29.3 | 36.2 | 22.7309 |
| Morning block |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Cycle | Minutes | Cycles run | Drives, kW mean | Aux, kW | Bus mean, kW | Bus peak, kW | Energy drives, kWh | Energy aux, kWh | Energy bus, kWh |   |   |   |
| 1 | ID  Key-on idle | 10 | - | 0 | 4.0839 | 4.0839 | 4.0839 | 0 | 0.6806 | 0.6806 |   |   |   |
| 2 | RD  Roading and ramp | 10 | 2 | 14.342 | 4.0839 | 18.4259 | 51.6839 | 2.3903 | 0.6806 | 3.071 |   |   |   |
| 3 | TL  Truck loading | 75 | 5 | 27.1973 | 4.0839 | 31.2812 | 76.4839 | 33.9967 | 5.1049 | 39.1015 |   |   |   |
| 4 | GR  Grading, backdrag | 20 | 2 | 16.5442 | 4.0839 | 20.6281 | 36.6839 | 5.5147 | 1.3613 | 6.876 |   |   |   |
| 5 | ID  Key-on idle | 15 | - | 0 | 4.0839 | 4.0839 | 4.0839 | 0 | 1.021 | 1.021 |   |   |   |
| 6 | LC  Load and carry | 60 | 6 | 19.2528 | 4.0839 | 23.3367 | 72.4839 | 19.2528 | 4.0839 | 23.3367 |   |   |   |
| 7 | TL  Truck loading | 30 | 2 | 27.1973 | 4.0839 | 31.2812 | 76.4839 | 13.5987 | 2.0419 | 15.6406 |   |   |   |
| 8 | RD  Roading and ramp | 10 | 2 | 14.342 | 4.0839 | 18.4259 | 51.6839 | 2.3903 | 0.6806 | 3.071 |   |   |   |
| 9 | ID  Key-on idle | 10 | - | 0 | 4.0839 | 4.0839 | 4.0839 | 0 | 0.6806 | 0.6806 |   |   |   |
| Total |   | 240 |   | 19.2859 | 4.0839 | 23.3698 | 76.4839 | 77.1436 | 16.3356 | 93.4791 |   |   |   |
| Pack losses add 0.47 kW on average, so the fuel cell has to average 23.8 kW at the bus. It has 26.3 kW. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Afternoon block |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Cycle | Minutes | Cycles run | Drives, kW mean | Aux, kW | Bus mean, kW | Bus peak, kW | Energy drives, kWh | Energy aux, kWh | Energy bus, kWh |   |   |   |
| 1 | RD  Roading and ramp | 5 | 1 | 14.342 | 4.0839 | 18.4259 | 51.6839 | 1.1952 | 0.3403 | 1.5355 |   |   |   |
| 2 | TL  Truck loading | 90 | 6 | 27.1973 | 4.0839 | 31.2812 | 76.4839 | 40.796 | 6.1258 | 46.9218 |   |   |   |
| 3 | ID  Key-on idle | 15 | - | 0 | 4.0839 | 4.0839 | 4.0839 | 0 | 1.021 | 1.021 |   |   |   |
| 4 | LC  Load and carry | 50 | 5 | 19.2528 | 4.0839 | 23.3367 | 72.4839 | 16.044 | 3.4032 | 19.4473 |   |   |   |
| 5 | GR  Grading, backdrag | 40 | 4 | 16.5442 | 4.0839 | 20.6281 | 36.6839 | 11.0294 | 2.7226 | 13.752 |   |   |   |
| 6 | TL  Truck loading | 15 | 1 | 27.1973 | 4.0839 | 31.2812 | 76.4839 | 6.7993 | 1.021 | 7.8203 |   |   |   |
| 7 | RD  Roading and ramp | 5 | 1 | 14.342 | 4.0839 | 18.4259 | 51.6839 | 1.1952 | 0.3403 | 1.5355 |   |   |   |
| 8 | ID  Key-on idle | 20 | - | 0 | 4.0839 | 4.0839 | 4.0839 | 0 | 1.3613 | 1.3613 |   |   |   |
| Total |   | 240 |   | 19.2648 | 4.0839 | 23.3487 | 76.4839 | 77.0591 | 16.3356 | 93.3947 |   |   |   |
| Pack losses add 0.45 kW on average, so the fuel cell has to average 23.8 kW at the bus. It has 26.3 kW. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Picks**

| Selected parts and what they give |   |   |   |
|---|---|---|---|
| Ratings from the candidate list, issue 6. Derived values use the conditions on the Inputs sheet. |   |   |   |
| Fuel cell module |   |   |   |
| Item | Value | Unit | Basis |
| Part number | FC-32A |   |   |
| Supplier and model | Northlake Fuel Cell, NL32-G3 |   |   |
| Rated net power, new | 32 | kW | Candidate list |
| Loss of power at end of life | 0.1 |   | 10% at 10,000 h |
| Altitude derate | 0.06 |   | 0.6% per 100 m above 500 m |
| Available net power | 27.072 | kW | Derates multiply |
| Available at the bus | 26.2598 | kW | After the DC/DC |
| Highest possible at the bus, new stack, sea level | 31.04 | kW | Used for R7 and for branch amps |
| Minimum running power | 6.4 | kW |   |
| Voltage, no load | 188 | V |   |
| Voltage at rated, new | 120 | V |   |
| Voltage at rated, end of life | 108 | V |   |
| Current at rated, new | 266.667 | A | Rated power / voltage at rated |
| Current at rated, end of life | 266.667 | A | Aged power / aged voltage, no altitude derate |
| Dry mass | 118 | kg |   |
| Efficiency at load, net, LHV, end of life |   |   |   |
| 20% / 40% | 0.515 | 0.545 |   |
| 60% / 80% | 0.527 | 0.5 |   |
| 100% | 0.465 |   |   |
| DC/DC converter |   |   |   |
| Item | Value | Unit | Basis |
| Part number | DC-40B |   |   |
| Supplier and model | Corrigan Power Conversion, CB40-200 |   |   |
| Continuous power in | 40 | kW |   |
| Input voltage, minimum | 80 | V |   |
| Input voltage, maximum | 200 | V |   |
| Input current, continuous | 340 | A |   |
| Output voltage, minimum | 250 | V | Must cover the pack range |
| Output voltage, maximum | 450 | V |   |
| Efficiency | 0.97 |   |   |
| Mass | 21 | kg |   |
| ESS pack |   |   |   |
| Item | Value | Unit | Basis |
| Part number | ES-25P |   |   |
| Supplier and chemistry | Teviot Battery, NMC power |   |   |
| Nameplate energy, new | 24.6 | kWh |   |
| Energy at end of life | 19.68 | kWh | 80% of nameplate. SOC is counted on this |
| SOC window, low | 0.25 |   |   |
| SOC window, high | 0.85 |   |   |
| Absolute minimum SOC | 0.1 |   |   |
| Usable energy at end of life | 11.808 | kWh |   |
| Voltage, minimum | 288 | V | Basis for branch amps |
| Voltage, nominal | 350 | V |   |
| Voltage, maximum | 403 | V |   |
| Discharge 10 s | 108 | kW | End of life, 10 °C. Not derated again |
| Charge 10 s | 74 | kW | End of life, 10 °C. Not derated again |
| Discharge continuous | 56 | kW |   |
| Charge continuous | 40 | kW |   |
| One-way efficiency | 0.97 |   | Once on discharge, once on charge |
| Mass | 236 | kg |   |
| Hydrogen cylinders |   |   |   |
| Item | Value | Unit | Basis |
| Part number | 2 x HT-155 |   |   |
| Supplier and type | Ridgemoor Composites, type IV |   |   |
| Water volume, each | 155 | L |   |
| Outside diameter | 430 | mm |   |

… (4 more rows in the original file)

**Sheet: Screening**

| Candidate screening |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Red figures miss the limit in the "Need" row. Verdict and reason are calculated. Limits use the selected parts, so change a pick on Inputs to test another set. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fuel cell module: the smallest that closes both blocks |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P/N | Status | Rated, kW | At bus, aged, 1,500 m, kW | Bay L spare, mm | Bay W spare, mm | Bay H spare, mm | Lightest DC/DC that suits, kg | Powertrain mass with it, kg | Passes: rated kW | Smallest that passes | Verdict | Reason |   |
| Need | Approved |   | 23.84 | 0 | 0 | 0 |   | 600 |   |   |   | At bus: the higher block mean plus pack losses |   |
| FC-20L | Approved | 20 | 16.4124 | 300 | 80 | 50 | 16.5 | 534.5 | no | 32 | OUT | Energy does not close: 16.4 kW at the bus against 23.8 kW needed. |   |
| FC-25A | Approved | 25 | 20.5155 | 240 | 40 | 30 | 21 | 554 | no | 32 | OUT | Energy does not close: 20.5 kW at the bus against 23.8 kW needed. |   |
| FC-32A | Approved | 32 | 26.2598 | 160 | 40 | 30 | 21 | 571 | 32 | 32 | SELECTED | Smallest that closes both blocks. 2.4 kW above the need at the bus. |   |
| FC-45A | Approved | 45 | 36.9279 | 20 | 20 | 10 | 31.5 | 619.5 | 45 | 32 | OUT | Closes, but larger than the smallest that does (32 kW). Powertrain would be 619.5 kg. |   |
| FC-60V | Approved | 60 | 50.8668 | -120 | -40 | -40 | none | - | no | 32 | OUT | Closes, but larger than the smallest that does (32 kW). Does not fit the bay (120 mm over). No listed converter suits it. |   |
| DC/DC converter: the lightest that meets R9 with the selected module |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P/N | Status | Mass, kg | Vin min, V | Vin max, V | Power in, kW | Current in, A | Vout min, V | Vout max, V | Passes: mass, kg | Lightest that passes | Verdict | Reason |   |
| Need | Approved |   | 108 | 188 | 35.2 | 293.333 | 288 | 403 |   |   |   | Vin min and Vout min must be at or below the need, the rest at or above |   |
| DC-30B | Approved | 16.5 | 80 | 200 | 30 | 240 | 250 | 450 | no | 21 | OUT | Power 30 kW, need 35.2. Current 240 A, need 293. |   |
| DC-40B | Approved | 21 | 80 | 200 | 40 | 340 | 250 | 450 | 21 | 21 | SELECTED | Lightest that meets R9. |   |
| DC-40H | Approved | 17.8 | 210 | 420 | 40 | 200 | 260 | 460 | no | 21 | OUT | Input starts at 210 V, module falls to 108 V at rated. Current 200 A, need 293. |   |
| DC-60B | Approved | 31.5 | 90 | 260 | 60 | 500 | 250 | 450 | 31.5 | 21 | OUT | Meets R9, but 10.5 kg heavier than the lightest. |   |
| ESS pack: the lightest that meets everything with the selected module |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P/N | Status | V min to max | Mass, kg | R5 usable aged, kWh | R6 discharge 10 s, kW | R7 charge 10 s, kW | R8 discharge cont, kW | R10 SOC after retrieval less absolute min | Bay, least spare, mm | R12 powertrain mass, kg | Verdict | Reason | Passes: mass |
| Need | Approved | ≥280, ≤420 |   | 9.458 | 84.1323 | 62.6884 | 23.1368 | 0 | 0 | 600 |   | R7 need is with a new stack at sea level and cold-day aux, the hardest case |   |
| ES-12T | Samples only | 285 to 405 | 208 | 7.936 | 110 | 96 | 62 | -0.1294 | 20 | 543 | OUT | Status is Samples only, not Approved. R5: 7.9 kWh usable, need 9.5. R10 missed. | no |
| ES-17P | Approved | 288 to 403 | 172 | 8.064 | 76 | 51 | 38 | 0.0162 | 20 | 507 | OUT | R5: 8.1 kWh usable, need 9.5. R6: 76 kW, need 84.1. R7: 51 kW, need 62.7. | no |
| ES-25P | Approved | 288 to 403 | 236 | 11.808 | 108 | 74 | 56 | 0.0586 | 20 | 571 | SELECTED | Lightest pack that meets every test. | 236 |
| ES-31P | Approved | 288 to 403 | 289 | 14.784 | 134 | 92 | 70 | 0.077 | 10 | 624 | OUT | R12: powertrain would be 624.0 kg. 53 kg heavier than the pick. | no |
| ES-31E | Approved | 288 to 403 | 204 | 17.36 | 86 | 31 | 40 | 0.0267 | 20 | 539 | OUT | R7: 31 kW, need 62.7. | no |
| ES-30F | Approved | 281 to 389 | 281 | 16.856 | 58 | 45 | 40 | 0.0253 | 10 | 616 | OUT | R6: 58 kW, need 84.1. R7: 45 kW, need 62.7. R12: powertrain would be 616.0 kg. 45 kg heavier than the pick. | no |
| ES-25H | Approved | 540 to 756 | 238 | 11.808 | 108 | 74 | 56 | 0.0586 | 20 | 573 | OUT | R1: 540 to 756 V is outside 280 to 420 V. 2 kg heavier than the pick. | no |
|   |   |   |   |   |   |   |   |   |   |   |   |   | 236 |
| Hydrogen cylinders: the lightest set that fits the bay and meets R11 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P/N | Status | Each, kg | Length + clearance, mm | Height + clearance, mm | Most that fit side by side | Width used, mm | Usable, that many, kg | Less 10% reserve, kg | Set mass, kg | Lightest that passes | Verdict | Reason |   |
| Need | Approved |   | 1560 | 490 | 1 | 950 |   | 5.9908 |   |   |   | Length, height and width must be at or below the need. No cylinder is small enough to stack two high |   |
| HT-098 | Approved | 43 | 1630 | 380 | 2 | 735 | 4.46 | 4.014 | 86 | 122 | OUT | Too long: 1630 mm with clearance, bay is 1560. R11: the 2 that go in the width give 4.01 kg after reserve, need 5.99. | no |
| HT-122 | Approved | 51 | 1480 | 435 | 2 | 845 | 5.56 | 5.004 | 102 | 122 | OUT | R11: the 2 that go in the width give 5.00 kg after reserve, need 5.99. | no |
| HT-155 | Approved | 61 | 1530 | 480 | 2 | 935 | 7.06 | 6.354 | 122 | 122 | SELECTED | Lightest set that fits and meets R11. 0.36 kg to spare after the reserve. | 122 |
| HT-205 | Approved | 118 | 1610 | 530 | 1 | 530 | 4.67 | 4.203 | 118 | 122 | OUT | Too long: 1610 mm with clearance, bay is 1560. Too tall: 530 mm with clearance, bay is 490. R11: the one that goes in gives 4.20 kg after reserve, need 5.99. | no |
| HT-244 | Approved | 92 | 1590 | 585 | 1 | 585 | 5.56 | 5.004 | 92 | 122 | OUT | Too long: 1590 mm with clearance, bay is 1560. Too tall: 585 mm with clearance, bay is 490. R11: the one that goes in gives 5.00 kg after reserve, need 5.99. | no |
|   |   |   |   |   |   |   |   |   |   |   |   |   | 122 |
| A third HT-098 or HT-122 does not go in staggered either: with 25 mm clear all round the set would be 1,055 mm or 1,247 mm wide against 950 mm. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DC/DC converters against every module: mass in kg where R9 is met and the output covers the pack, "-" where not |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Module | DC-30B | DC-40B | DC-40H | DC-60B | Lightest |   |   |   |   |   |   |   |   |
| FC-20L | 16.5 | 21 | - | - | 16.5 |   |   |   |   |   |   |   |   |
| FC-25A | - | 21 | - | 31.5 | 21 |   |   |   |   |   |   |   |   |
| FC-32A | - | 21 | - | 31.5 | 21 |   |   |   |   |   |   |   |   |
| FC-45A | - | - | - | 31.5 | 31.5 |   |   |   |   |   |   |   |   |
| FC-60V | - | - | - | - | none |   |   |   |   |   |   |   |   |

**Sheet: SOC**

| State of charge through both blocks |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| End of life fuel cell and pack, 1,500 m, worse-day auxiliaries. Window limits are the dashed red lines. |   |   |   |   |   |   |   |   |   |
| Morning block |   |   |   |   |   |   |   |   |   |
| Step | Cycle | Minutes | SOC start | SOC end | SOC lowest | SOC highest | Fuel cell mean, kW net | Pack energy change, kWh | Hydrogen, kg |
| 1 | ID  Key-on idle | 10 | 0.76 | 0.79 | 0.76 | 0.79 | 7.972 | 0.5899 | 0.0761 |
| 2 | RD  Roading and ramp | 10 | 0.79 | 0.7644 | 0.7434 | 0.7896 | 16.3704 | -0.5031 | 0.1551 |
| 3 | TL  Truck loading | 75 | 0.7644 | 0.4007 | 0.398 | 0.7643 | 26.9362 | -7.1583 | 2.0517 |
| 4 | GR  Grading, backdrag | 20 | 0.4007 | 0.4906 | 0.3986 | 0.4906 | 27.072 | 1.7691 | 0.5504 |
| 5 | ID  Key-on idle | 15 | 0.4906 | 0.7585 | 0.4909 | 0.7585 | 26.6239 | 5.2723 | 0.4047 |
| 6 | LC  Load and carry | 60 | 0.7585 | 0.7552 | 0.7403 | 0.7583 | 24.3689 | -0.0642 | 1.4498 |
| 7 | TL  Truck loading | 30 | 0.7552 | 0.6095 | 0.6068 | 0.7551 | 26.9273 | -2.8677 | 0.8202 |
| 8 | RD  Roading and ramp | 10 | 0.6095 | 0.6719 | 0.6004 | 0.6719 | 27.072 | 1.2284 | 0.2752 |
| 9 | ID  Key-on idle | 10 | 0.6719 | 0.781 | 0.6722 | 0.781 | 17.9038 | 2.1474 | 0.1771 |
| Block |   | 240 | 0.76 | 0.781 | 0.398 | 0.79 | 24.684 | 0.4137 | 5.9603 |
| Deepest draw on the pack, kWh |   |   |   |   |   |   |   | 7.7139 |   |
| Mean pack loss, kW |   |   |   |   |   |   |   | 0.4703 |   |
| Fuel cell mean needed at the bus for level SOC, kW |   |   |   |   |   |   |   | 23.84 |   |
| Afternoon block |   |   |   |   |   |   |   |   |   |
| Step | Cycle | Minutes | SOC start | SOC end | SOC lowest | SOC highest | Fuel cell mean, kW net | Pack energy change, kWh | Hydrogen, kg |
| 1 | RD  Roading and ramp | 5 | 0.76 | 0.7635 | 0.7402 | 0.7635 | 20.2644 | 0.0683 | 0.0978 |
| 2 | TL  Truck loading | 90 | 0.7635 | 0.3292 | 0.3266 | 0.7633 | 26.9663 | -8.5457 | 2.4652 |
| 3 | ID  Key-on idle | 15 | 0.3292 | 0.6025 | 0.3295 | 0.6025 | 27.072 | 5.3777 | 0.4128 |
| 4 | LC  Load and carry | 50 | 0.6025 | 0.7103 | 0.5976 | 0.7103 | 27.072 | 2.121 | 1.3759 |
| 5 | GR  Grading, backdrag | 40 | 0.7103 | 0.7576 | 0.7082 | 0.7576 | 23.0186 | 0.9314 | 0.9045 |
| 6 | TL  Truck loading | 15 | 0.7576 | 0.6818 | 0.6792 | 0.7575 | 26.6942 | -1.4911 | 0.4059 |
| 7 | RD  Roading and ramp | 5 | 0.6818 | 0.713 | 0.6727 | 0.713 | 27.072 | 0.6142 | 0.1376 |
| 8 | ID  Key-on idle | 20 | 0.713 | 0.8024 | 0.7133 | 0.8024 | 9.8183 | 1.7589 | 0.1912 |
| Block |   | 240 | 0.76 | 0.8024 | 0.3266 | 0.8024 | 24.7535 | 0.8346 | 5.9908 |
| Deepest draw on the pack, kWh |   |   |   |   |   |   |   | 8.5982 |   |
| Mean pack loss, kW |   |   |   |   |   |   |   | 0.4536 |   |
| Fuel cell mean needed at the bus for level SOC, kW |   |   |   |   |   |   |   | 23.8023 |   |
| Deepest draw in either block, kWh (R5) |   |   |   |   |   |   |   | 8.5982 |   |
| Pack loss is heat in the cells: energy out of the cells less energy to the bus. |   |   |   |   |   |   |   |   |   |

(4 charts on this sheet)

**Sheet: Hydrogen**

| Hydrogen per block |   |   |   |   |
|---|---|---|---|---|
| One fill per block. Fuel cell efficiency at end of life, interpolated on load every second. |   |   |   |   |
| Item | Morning | Afternoon | Unit | Basis |
| Fuel cell energy, net | 98.7359 | 99.0142 | kWh | 1 Hz run |
| Hydrogen used | 5.9603 | 5.9908 | kg | 1 Hz run |
| Mean efficiency, LHV | 0.497 | 0.4959 |   |   |
| Usable hydrogen in one fill | 7.06 | 7.06 | kg | 350 bar at 15 °C, down to 15 bar |
| Left at end of block | 1.0997 | 1.0692 | kg |   |
| Left, share of usable | 0.1558 | 0.1514 |   | R11 needs 10% |
| Thirstier block |   |   |   |   |
| Hydrogen used in the thirstier block | 5.9908 | kg |   |   |
| Most that R11 allows out of one fill | 6.354 | kg |   |   |
| Room left | 0.3632 | kg |   |   |
| If the dispenser does not correct for temperature |   |   |   |   |
| The list gives the fill at 350 bar and 15 °C. If filling stops at 350 bar with the gas warmer than that, less goes in. Set the gas temperature below. |   |   |   |   |
| Gas temperature when filling stops | 40 | °C |   |   |
| Density at 350 bar (Abel-Noble gas equation) | 22.4253 | kg/m³ |   | Same equation at 15 °C gives 3.72 kg in 155 L, as the list does |
| Usable hydrogen, all cylinders | 6.595 | kg |   | Down to 15 bar |
| Left after the thirstier block, share of usable | 0.0916 | Misses R11 |   |   |

**Sheet: Mass**

| Powertrain mass, dry |   |   |   |   |   |
|---|---|---|---|---|---|
| Items counted are those named in R12 and section 4 of SYS-003. |   |   |   |   |   |
| Item | Part | Qty | Each, kg | Total, kg | Source |
| Fuel cell module | FC-32A | 1 | 118 | 118 | Candidate list |
| DC/DC converter | DC-40B | 1 | 21 | 21 | Candidate list |
| ESS pack | ES-25P | 1 | 236 | 236 | Candidate list |
| Hydrogen cylinders, empty, with valve | HT-155 | 2 | 61 | 122 | Candidate list |
| Regulator, lines, receptacle, vent, cylinder frame | Fixed | 1 | 46 | 46 | SYS-003 section 4 |
| ESS mounts and HV junction box | Fixed | 1 | 28 | 28 | SYS-003 section 4 |
| Total |   |   |   | 571 |   |
| Limit, R12 |   |   |   | 600 |   |
| Margin |   |   |   | 29 |   |
| For information: full hydrogen fill, kg |   |   |   | 7.44 | Not in the dry mass |

**Sheet: Branch amps**

| HV branch currents |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Basis is SYS-003 section 5: pack minimum voltage, module voltage for the DC/DC input. These are load currents, with no fuse or cable factor. |   |   |   |   |   |   |   |   |
| No. | Branch | Voltage, V | Peak, kW | Peak, A | RMS, kW | RMS, A | Equipment limit, A | Where the figures come from |
| 1 | Fuel cell to DC/DC | 120 | 32 | 266.667 | 32 | 266.667 | 340 | Continuous at rated. New and aged both give 267 A. Module runs 108 to 188 V. Limit is the DC/DC input rating. |
| 2 | DC/DC to bus | 288 | 31.04 | 107.778 | 31.04 | 107.778 | 134.722 | New stack at sea level, held continuously. Aged at 1,500 m it is 91 A. Limit is the DC/DC power rating. |
| 3a | ESS, discharge | 288 | 76.4839 | 265.569 | 23.1368 | 80.336 | 375 | Peak is the R6 trip case. RMS is the worst truck loading cycle in the block runs. Limit is the 10 s rating. |
| 3b | ESS, charge | 288 | 56.9894 | 197.88 | 23.1368 | 80.336 | 256.944 | Peak is the R7 regen case, new stack. Same conductor as 3a, so the RMS is the same figure. Limit is the 10 s rating. |
| 4 | Traction inverter | 288 | 45.1 | 156.597 | 21.8494 | 75.8658 | 215.278 | Peak and RMS both in roading. Regen peak is 102 A. Limit is the 62 kW 30 s rating; continuous rating is 122 A. |
| 5 | Pump inverter | 288 | 36.2 | 125.694 | 17.8274 | 61.9007 | 166.667 | Peak and RMS both in truck loading. Limit is the 48 kW 30 s rating; continuous rating is 97 A. |
| 6 | HV auxiliaries | 288 | 2.925 | 10.1562 | 2.925 | 10.1562 | 32.6389 | Hot-day average, taken as constant per ELE-014. Limit is every HV auxiliary on at once. See below before choosing fuses. |
| 7 | 24 V converter input | 288 | 1.1589 | 4.0239 | 1.1589 | 4.0239 | 9.6451 | Hot-day average, taken as constant. Limit is the converter at its full 2.5 kW. |
| HV auxiliaries one by one, for individual fuses |   |   |   |   |   |   |   |   |
| Item | Load | Connected, kW | Duty hot | Duty cold | Amps when on |   |   |   |
| A01 | Cab HVAC compressor | 2.2 | 0.7 | 0 | 7.6389 |   |   |   |
| A02 | Cab PTC heater | 4 | 0 | 0.4 | 13.8889 |   |   |   |
| A03 | FC radiator fans, HT loop (2 x 0.55) | 1.1 | 0.85 | 0.15 | 3.8194 |   |   |   |
| A05 | ESS chiller | 0.9 | 0.5 | 0 | 3.125 |   |   |   |
| A06 | ESS coolant heater | 1.2 | 0 | 0.25 | 4.1667 |   |   |   |
|   | Hot-day loads all on (A01, A03, A05) | 4.2 |   |   | 14.5833 |   |   |   |
|   | Cold-day loads all on (A02, A03, A06) | 6.3 |   |   | 21.875 |   |   |   |
| The branch 6 averages are much lower than the current when the loads are on. A fuse picked on the average would open in normal use. No inrush data is in the aux list. |   |   |   |   |   |   |   |   |

**Sheet: Checks and notes**

| What-if runs, assumptions and open points |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| What-if runs |   |   |   |   |   |   |   |
| Recorded from this workbook with the Inputs changed as described. These rows are stored results and do not update. |   |   |   |   |   |   |   |
|   | Run | Deepest draw, kWh | Lowest SOC | Highest SOC | Least SOC gain in a block | Hydrogen, thirstier block, kg | Reading |
| 1 | As specified: aged stack and pack, 1,500 m, hot-day auxiliaries | 8.5982 | 0.3266 | 0.8024 | 0.021 | 5.9908 | The design case. |
| 2 | Second and later days: start SOC carried over (80.2% morning, 78.1% afternoon) | 8.9237 | 0.3276 | 0.8198 | -0.0214 | 5.9642 | Repeats each day with no drift. R5 need becomes 9.82 kWh, pack has 11.81. The morning ends 2.1 points below its start and the afternoon puts it back. |
| 3 | Cold-day auxiliaries | 6.9493 | 0.4123 | 0.8197 | 0.0299 | 5.6849 | Lighter load. SOC stays under 85%. |
| 4 | Cold day, carried-over start SOC (82.0% morning, 79.0% afternoon) | 7.411 | 0.4133 | 0.8465 | -0.0298 | 5.648 | Highest SOC case. Inside the 85% limit by under half a point. |
| 5 | New stack and pack, sea level, cold day | 1.7242 | 0.7343 | 0.8159 | 0.0353 | 5.8317 | The pack works over a narrow band. No problem at start of life. |
| 6 | Drive loads 3% above EM-2 | 9.8301 | 0.2634 | 0.8012 | 0.0183 | 6.1628 | Still closes, close to the 25% floor. |
| 7 | Drive loads 4% above EM-2 | 10.2416 | 0.2423 | 0.8003 | 0.0171 | 6.2198 | SOC goes below 25% in the afternoon. R4 is missed. |
| Open points |   |   |   |   |   |   |   |
| 1 | Dispenser. R11 is met with the list fill of 350 bar at 15 °C. If the mobile dispenser stops at 350 bar with the gas at 40 °C, the reserve drops to about 9% and R11 is missed. HT-155 is the largest cylinder that fits, so the dispenser specification has to carry this. |   |   |   |   |   |   |
| 2 | Load growth. The energy balance carries about 3% more drive load than EM-2 logged. Past that the afternoon truck loading step takes the SOC below 25%. The next module up, FC-45A, needs the DC-60B and puts the powertrain at 619.5 kg. |   |   |   |   |   |   |
| 3 | Freeze start. The candidate list gives no start or warm-up data at -20 °C for the fuel cell modules. R2 at -20 °C is shown here for energy and auxiliaries only. |   |   |   |   |   |   |
| 4 | Cold-day drive loads. EM-2 was logged at 9 to 21 °C. Extra drag from cold oil is not in the cycles. |   |   |   |   |   |   |
| 5 | Cylinder bay. HT-155 leaves 10 mm in height and 15 mm in width after the 25 mm clearances. Frame and strap thickness has to fit inside the clearances or that spare. |   |   |   |   |   |   |
| Assumptions |   |   |   |   |   |   |   |
| 1 | Fuel cell control. No control rule is given, so one is assumed: full available output at 74% SOC and below, minimum at 78% and above, straight line between, 1 kW/s limit. SOC thresholds are on the Inputs sheet. |   |   |   |   |   |   |
| 2 | Start SOC is 76% for both blocks, so each is tested on its own. Run day after day, the SOC at key-off settles at 78% after the morning and 80% after the afternoon and does not drift. In that repeating pattern the morning ends 2 points below where it started and the afternoon puts it back, so R4 … |   |   |   |   |   |   |
| 3 | Auxiliaries run at the listed average whenever the key is on, as ELE-014 says. Load A07 is deleted and A04 is inside the module rating; both are zero. Steering is in the pump channel. |   |   |   |   |   |   |
| 4 | R7 is taken at its hardest: new stack at sea level and cold-day auxiliaries. The pick is the same with the aged stack. |   |   |   |   |   |   |
| 5 | Pack ratings are used as listed (end of life, 10 °C) with no further derate. ES-12T is excluded because it is marked Samples only. |   |   |   |   |   |   |
| 6 | Deepest draw is measured at the cells, so it includes the discharge loss. The drop is taken from the last high point, not from the start of the block. |   |   |   |   |   |   |
| 7 | Candidate efficiency figures are end of life. A new stack would use slightly less hydrogen, so R11 is checked at the worse end. |   |   |   |   |   |   |
| 8 | Mass counts only the items in R12 and section 4. Coolant, cables and cooling hardware are not in the 600 kg as SYS-003 defines it. |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Shaded blue cells are inputs. Everything else in the workbook is calculated from these, the parts data, the aux list and the EM-2 cycles. |   |   |   |   |   |   |
| Selected parts |   |   |   |   |   |   |
| Fuel cell module | FC-32A | P/N | Pick. Screening shows the part the rules lead to |   |   |   |
| DC/DC converter | DC-40B | P/N | Pick |   |   |   |
| ESS pack | ES-25P | P/N | Pick |   |   |   |
| Hydrogen cylinder | HT-155 | P/N | Pick |   |   |   |
| Number of cylinders | 2 | off | Pick |   |   |   |
| Conditions |   |   |   |   |   |   |
| Altitude | 1500 | m | SYS-003 R2 |   |   |   |
| Fuel cell life used (100% = 10,000 h) | 1 |   | SYS-003 R3. Set 0% for a new stack |   |   |   |
| ESS energy left | 0.8 |   | SYS-003 R3. Set 100% for a new pack |   |   |   |
| Auxiliary case for the block runs | Worse |   | Worse, Hot or Cold. R2 asks for the worse. For energy that is the hot day |   |   |   |
| Multiplier on logged drive loads | 1 | x | 1.00 = EM-2 as logged. Use for what-if runs |   |   |   |
| Hydrogen LHV | 33.33 | kWh/kg | Candidate list |   |   |   |
| Fuel cell control rule (assumed, see Checks and notes) |   |   |   |   |   |   |
| SOC at start of morning block | 0.76 |   | Assumed. The block ends higher than it starts for any start up to 78% |   |   |   |
| SOC at start of afternoon block | 0.76 |   | Assumed |   |   |   |
| Fuel cell at full available output at or below SOC | 0.74 |   | Assumed. Output falls in a straight line between the two SOC points |   |   |   |
| Fuel cell at minimum output at or above SOC | 0.78 |   | Assumed. Low enough that a cold-day idle cannot push SOC over 85% |   |   |   |
| Fuel cell load change limit | 1 | kW/s | Candidate list |   |   |   |
| Limits from SYS-003 rev C |   |   |   |   |   |   |
| Margin factor, R5 R6 R7 R9 | 1.1 | x | R5, R6, R7, R9 |   |   |   |
| Bus voltage, minimum | 280 | V | R1 |   |   |   |
| Bus voltage, maximum | 420 | V | R1 |   |   |   |
| Retrieval traction load | 9 | kW | R10 |   |   |   |
| Retrieval time | 8 | min | R10 |   |   |   |
| Hydrogen left after thirstier block | 0.1 |   | R11 |   |   |   |
| Powertrain mass limit | 600 | kg | R12 |   |   |   |
| Clearance between cylinders and to walls | 25 | mm | Section 4 |   |   |   |
| Bays available, mm |   |   |   |   |   |   |
| Bay | Length | Width | Height |   |   |   |
| Fuel cell | 1060 | 600 | 480 |   |   |   |
| ESS | 1100 | 620 | 420 |   |   |   |
| Hydrogen | 1560 | 950 | 490 |   |   |   |
| Fixed items, kg |   |   |   |   |   |   |
| Hydrogen regulator, lines, receptacle, vent and cylinder frame | 46 | kg |   |   |   |   |
| ESS mounts and HV junction box | 28 | kg |   |   |   |   |
| Locked drives, kW at the DC terminals |   |   |   |   |   |   |
| Drive | Continuous | Peak 30 s |   |   |   |   |
| Traction, TD-62 | 35 | 62 |   |   |   |   |
| Hydraulic pump, HD-48 | 28 | 48 |   |   |   |   |
| 24 V converter, rated output | 2.5 |   |   |   |   |   |
| 24 V converter efficiency | 0.9 |   |   |   |   |   |
| Duty cycle lengths |   |   |   |   |   |   |
| Code and name | Length, s | Column |   |   |   |   |
| TL | 900 | 1 |   |   |   |   |
| LC | 600 | 2 |   |   |   |   |
| RD | 300 | 3 |   |   |   |   |
| GR | 600 | 4 |   |   |   |   |
| ID | 60 | 5 |   |   |   |   |
| Shift schedule, morning block |   |   |   |   |   |   |
| Step | Cycle | Minutes | Start, s | Length, s | Column | Cycles |
| 1 | ID | 10 | 0 | 60 | 5 | 10 |
| 2 | RD | 10 | 600 | 300 | 3 | 2 |
| 3 | TL | 75 | 1200 | 900 | 1 | 5 |
| 4 | GR | 20 | 5700 | 600 | 4 | 2 |
| 5 | ID | 15 | 6900 | 60 | 5 | 15 |
| 6 | LC | 60 | 7800 | 600 | 2 | 6 |
| 7 | TL | 30 | 11400 | 900 | 1 | 2 |

… (14 more rows in the original file)

**Sheet: Parts data**

| Parts data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Copied from the candidate list, issue 6, 12 Nov 2026. L x W x H split into three columns. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Fuel cell modules |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P/N | Supplier | Model | Rated net, kW new | Loss at 10,000 h | Derate per 100 m over 500 m | Min power, kW | V no load | V rated, new | V rated, aged | Mass, kg | L, mm | W, mm | H, mm | Status | Eff 20% |
| FC-20L | Ostrava Hydrogen Power | PM-20 | 20 | 0.1 | 0.006 | 4 | 158 | 96 | 86 | 86 | 760 | 520 | 430 | Approved | 0.505 |
| FC-25A | Northlake Fuel Cell | NL25-G3 | 25 | 0.1 | 0.006 | 5 | 170 | 108 | 97 | 101 | 820 | 560 | 450 | Approved | 0.515 |
| FC-32A | Northlake Fuel Cell | NL32-G3 | 32 | 0.1 | 0.006 | 6.4 | 188 | 120 | 108 | 118 | 900 | 560 | 450 | Approved | 0.515 |
| FC-45A | Northlake Fuel Cell | NL45-G3 | 45 | 0.1 | 0.006 | 9 | 258 | 165 | 149 | 156 | 1040 | 580 | 470 | Approved | 0.515 |
| FC-60V | Vantreight Energy | VX60 | 60 | 0.08 | 0.005 | 12 | 360 | 228 | 210 | 214 | 1180 | 640 | 520 | Approved | 0.51 |
| DC/DC converters |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P/N | Supplier | Model | Type | Cont. power, kW in | Vin min | Vin max | Iin max, A | Vout min | Vout max | Efficiency | Mass, kg | L, mm | W, mm | H, mm | Status |
| DC-30B | Corrigan Power Conversion | CB30-200 | Unidirectional boost | 30 | 80 | 200 | 240 | 250 | 450 | 0.97 | 16.5 | 410 | 280 | 120 | Approved |
| DC-40B | Corrigan Power Conversion | CB40-200 | Unidirectional boost | 40 | 80 | 200 | 340 | 250 | 450 | 0.97 | 21 | 460 | 300 | 130 | Approved |
| DC-40H | Saltmarsh Drives | SD-4040 | Unidirectional boost | 40 | 210 | 420 | 200 | 260 | 460 | 0.975 | 17.8 | 430 | 290 | 120 | Approved |
| DC-60B | Corrigan Power Conversion | CB60-260 | Unidirectional boost | 60 | 90 | 260 | 500 | 250 | 450 | 0.97 | 31.5 | 560 | 340 | 140 | Approved |
| ESS packs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P/N | Supplier | Chemistry | Series | Nameplate, kWh | V min | V nom | V max | SOC low | SOC high | Abs min SOC | Disch 10 s, kW | Chg 10 s, kW | Disch cont, kW | Chg cont, kW | One-way eff |
| ES-12T | Halden Cell Systems | LTO | 150s | 12.4 | 285 | 345 | 405 | 0.1 | 0.9 | 0.05 | 110 | 96 | 62 | 62 | 0.98 |
| ES-17P | Teviot Battery | NMC power | 96s | 16.8 | 288 | 350 | 403 | 0.25 | 0.85 | 0.1 | 76 | 51 | 38 | 27 | 0.97 |
| ES-25P | Teviot Battery | NMC power | 96s | 24.6 | 288 | 350 | 403 | 0.25 | 0.85 | 0.1 | 108 | 74 | 56 | 40 | 0.97 |
| ES-31P | Teviot Battery | NMC power | 96s | 30.8 | 288 | 350 | 403 | 0.25 | 0.85 | 0.1 | 134 | 92 | 70 | 50 | 0.97 |
| ES-31E | Teviot Battery | NMC energy | 96s | 31 | 288 | 350 | 403 | 0.2 | 0.9 | 0.1 | 86 | 31 | 40 | 15 | 0.96 |
| ES-30F | Halden Cell Systems | LFP | 108s | 30.1 | 281 | 346 | 389 | 0.2 | 0.9 | 0.1 | 58 | 45 | 40 | 30 | 0.97 |
| ES-25H | Teviot Battery | NMC power | 180s | 24.6 | 540 | 657 | 756 | 0.25 | 0.85 | 0.1 | 108 | 74 | 56 | 40 | 0.97 |
| Hydrogen cylinders, 350 bar |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| P/N | Supplier | Type | Volume, L | OD, mm | Length, mm | Mass, kg | H2 full, kg | H2 usable, kg | Status |   |   |   |   |   |   |
| HT-098 | Ridgemoor Composites | IV | 98 | 330 | 1580 | 43 | 2.35 | 2.23 | Approved |   |   |   |   |   |   |
| HT-122 | Ridgemoor Composites | IV | 122 | 385 | 1430 | 51 | 2.93 | 2.78 | Approved |   |   |   |   |   |   |
| HT-155 | Ridgemoor Composites | IV | 155 | 430 | 1480 | 61 | 3.72 | 3.53 | Approved |   |   |   |   |   |   |
| HT-205 | Bellweather Cylinder | III | 205 | 480 | 1560 | 118 | 4.92 | 4.67 | Approved |   |   |   |   |   |   |
| HT-244 | Ridgemoor Composites | IV | 244 | 535 | 1540 | 92 | 5.86 | 5.56 | Approved |   |   |   |   |   |   |

… (more columns in the original file)

… (5 more sheets in the original file: Aux loads, Cycles, RMS and chart data, Sim morning, Sim afternoon)
