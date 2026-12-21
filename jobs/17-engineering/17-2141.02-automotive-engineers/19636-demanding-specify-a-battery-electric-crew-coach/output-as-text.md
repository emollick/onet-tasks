# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 33E\_Release\_Memorandum.docx

[Open the file](output/33E_Release_Memorandum.docx) · Word document, 40 KB

**Memorandum: release of TS-33E Rev A**

**To:** Barbara Johnston, Director of Product Engineering **From:** Vehicle Integration **Date:** 20 February 2026

TS-33E Rev A is ready for your approval. It specifies a coach that carries full loads on every block to the end of year 8, but only if the customer accepts **four exceptions** and installs DC charging at its yard. Please settle these with JRS before 13 March.

**Configuration**

| **Item**    | **Specified**                              | **Why**                                                                                                                                      |
|-------------|--------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------|
| Battery     | Six SB-65 packs, 390 kWh; bays 1, 4 to 8   | Two round trips at 20 F and full load take 234 kWh. The coach returns with 16.8 percent in year 8 (limit 15). Five packs end near 1 percent. |
| Drive, axle | HD-350, ratio 5.57                         | Holds 43 mph on 6 percent, as the 33D does. The HD-250 cannot hold the grade after its 60-second peak.                                       |
| Climate     | HP-60R heat pump                           | With the CU-60R, year 8 ends at 8 percent on the same day.                                                                                   |
| Retarder    | BR-120                                     | Matches the exhaust brake when the battery is full or cold.                                                                                  |
| Charging    | DC inlet, 150 kW, left rear; no AC charger | See R-18 below.                                                                                                                              |
| Tires       | Load range H, 120 psi                      | Front axle carries 12,741 lb. Range G allows 12,350 lb.                                                                                      |

Worst load is 32,750 lb, **250 lb under GVWR**. This differs from Mr. Valdez's pencilled build in packs, drive, climate and charger. His 1.38 kWh per mile was a 24,200 lb bus at 55 mph with no heat; ours takes 2.1. He should price from TS-33E. Every major component is from the supplier package. The one departure from the 33D running gear is the axle ratio, 5.57 for 5.29, which adds margin on the 20 percent start and in a head wind.

**Raise with the customer before we submit**

- **R-10, overnight charging only.** Not possible. B3 would need 15 packs. We need the midday layovers, at the yard. No trip times change.

- **R-18, the Level 2 stations.** They give a four-trip coach 306 of the 468 kWh it needs each day. JRS must buy DC stations, with an outlet at each coach position and load control at 251 kVA. The existing service is then enough. The stations must be running when the first coach arrives. Mr. Salazar's director approved the \$41,000 spent on the stations, so this is best raised in person.

- **R-12, 50 mph over the pass.** We offer 40, and calculate 43. It costs about a minute, and no late arrival in 2025 was put down to climb speed. In a 40 mph head wind the coach falls to about 27 mph. If JRS insists, the EX-580 with six packs holds 50, but must carry two riders fewer when both wheelchairs are aboard, with about 100 lb of weight margin.

- **R-27, one bus per block.** A coach kept on B3 uses up the 150 MWh battery warranty in 6.3 years. All six must rotate. Drivers can keep their blocks.

- **R-23, Post receivers.** We need their frequency bands. The standards do not protect a receiver beside the stop.

**What could still change the answer**

- **Margins are thin.** Year-8 charge has about 2 points in hand. Cold-tire drag or weak regeneration could use it up, as could a 20 F day with wind over 20 mph (none in 2025). The first unit must pass a route energy test before unit 2 ships.

- **Weight.** The front GAWR must be recertified at 13,220 lb. Any body reinforcement for the rollover standard (571.227) comes out of the 250 lb. The quoted radiator has no stated capacity; the BR-120 needs 120 kW.

- **Two new loads on the structure.** The pack in the front compartment needs frontal protection, and 12 years of service comes to about 524,000 miles, over the 500,000 the 33D was designed for. Both need analysis. All twelve open items have owners and dates in Appendix C.

- **Standards list.** It adds 571.124, .136, .227, .305a, .403 and .404 to those in TS-33D. I could not check it against the current CFR. Ms. Warren must confirm it before we submit.

## 33E\_Sizing\_Workbook.xlsx

[Open the file](output/33E_Sizing_Workbook.xlsx) · Excel workbook, 1.6 MB

**Sheet: Summary**

| Model 33E sizing workbook |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Supports TS-33E Rev A. Work order EWO-26-0187. |   |   |   |   |   |   |
| Configuration specified |   |   |   |   |   |   |
| Battery | Six SB-65 packs, 390 kWh nominal, bays 1, 4, 5, 6, 7 and 8 |   |   |   |   |   |
| Drive | HD-350, continuous 215 kW at 65 C coolant, axle ratio 5.57 |   |   |   |   |   |
| Climate | HP-60R heat pump |   |   |   |   |   |
| Retarder | BR-120 brake resistor, with regeneration |   |   |   |   |   |
| Charging | DC inlet kit (CCS1), 150 kW, left rear. No on-board AC charger |   |   |   |   |   |
| Tires | 11R22.5 load range H, 120 psi |   |   |   |   |   |
| Comparison of builds |   |   |   |   |   |   |
| Item | Selected: HD-350, 6 packs | Pencilled: HD-250, 5 packs, CU-60R | EX-580, 5 packs | EX-580, 6 packs | Limit | Note |
| Loaded weight, worst load, lb | 32750 | 31032 | 32213 | 33278 | 33000 | EX-580 with six packs is over GVWR with two wheelchairs |
| Front axle, worst load, lb | 12740.6 | 12579.8 | 11852.3 | 12274.9 | 13220 | 12,350 with load range G tires |
| Rear axle, worst load, lb | 20009.4 | 18452.2 | 20360.7 | 21003.1 | 21000 |   |
| SOC at yard, year 8, 20 F, two round trips | 0.1684 | -0.089 | 0.0095 | 0.1642 | 0.15 | R-11. Pencilled build assumes its peak power could be held |
| SOC at yard, year 1, same day | 0.3347 | 0.1288 | 0.2076 | 0.3313 | 0.15 |   |
| Speed held on 6 %, no wind, mph | 42.8193 | 0 | 59.2352 | 57.9775 | 50 | R-12. 0 = cannot hold the grade at continuous torque |
| Descent at 35 mph with battery unable to charge | Yes | No | Yes | Yes | Yes | R-15. Pencilled build has no resistor |
| Other results, selected build |   |   |   |   |   |   |
| Result | Value | Unit |   |   | Limit | Where |
| Round trip, 20 F day | 116.231 | kWh |   |   |   | Energy A |
| Round trip, 105 F day | 111.19 | kWh |   |   |   | Energy A |
| Round trip, 40 mph wind | 113.718 | kWh |   |   |   | Energy A |
| SOC at yard, year 8, 105 F day | 0.2039 |   |   |   | 0.15 | Energy A |
| SOC at yard, year 8, 40 mph wind all day | 0.1883 |   |   |   | 0.15 | Energy A |
| SOC at yard, year 8, 20 F, with CU-60R instead | 0.0811 |   |   |   | 0.15 | Energy A |
| Lowest SOC in the full schedule, 20 F, year 8 | 0.1684 |   |   |   | 0.15 | Charge\_Cold |
| Highest yard load while charging | 399.065 | kVA |   |   | 399.065 | Charge sheets |
| Lowest replayed SOC, every 2025 service day, year 8 | 0.1703 |   |   |   | 0.15 | Data2025 |
| Start on 20 % grade, force margin | 0.1444 |   |   |   | 0 | Grade C |
| Speed at 3,500 rpm | 75.2534 | mph |   |   | 70 | Grade C |
| 0 to 50 mph, level, GVWR | 15.0734 | s |   |   |   | Grade E |
| B3 coach left on B3: years to 150 MWh per pack | 6.3239 | years |   |   | 8 | Warranty |
| Six coaches rotated: MWh per pack in 8 years | 120.178 | MWh |   |   | 150 | Warranty |
| Sheets |   |   |   |   |   |   |
| Inputs | Source values, auxiliary loads, assumptions A1 to A14 |   |   |   |   |   |
| Weights, Bays | Curb and loaded weight, axle loads, bay choice |   |   |   |   |   |
| Route, Cases, T1 to T8 | Road-load model in 0.1 mile steps, one sheet per case |   |   |   |   |   |
| Energy | Trip energy, SOC, overnight-only test, sensitivity, Level 2 test |   |   |   |   |   |
| Grade | Climb, start, top speed, acceleration, descent |   |   |   |   |   |
| Yard, Schedule, Charge\_Cold, Charge\_Hot | Supply limit and charging through the day |   |   |   |   |   |
| Warranty | Battery throughput |   |   |   |   |   |
| Checks, Data2025 | Model checks, 2025 weather and trip records |   |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Blue on yellow = entered value. Black = formula. Green = formula that reads another sheet. Change a value here and the workbook follows. |   |   |   |
| Road load (CD-0417, 33D unit 2214) |   |   |   |
| Item | Value | Unit | Source or basis |
| Rolling term A at test weight | 195.9 | lbf | CD-0417. Scales with weight |
| Coastdown test weight | 27210 | lb | CD-0417 |
| Aerodynamic term C at 68 F, 29.00 inHg | 0.1311 | lbf/mph² | CD-0417. Scaled to local air density on each route segment |
| Station SAP-2 mean pressure | 24.37 | inHg | Pass weather file, 2025 mean |
| Station SAP-2 elevation | 5740 | ft | Pass weather file header |
| Tire revolutions per mile | 501 | rev/mi | MVFT-5512 and TS-33D section 3 |
| Rolling radius | 1.6773 | ft | From revolutions per mile |
| kWh in one lbf acting over one mile | 0.002 | kWh/lbf-mi | Unit conversion |
| Battery pack SB-65 (SES-Q-4471, data sheet issue 7) |   |   |   |
| Item | Value | Unit | Source or basis |
| Nominal energy, new | 65 | kWh | Data sheet |
| Operating window | 0.9 |   | Data sheet. Indicated 0 to 100 percent spans this window |
| Energy held at end of year 8 | 0.8 |   | Warranty floor. Sandoval says to plan with it |
| Discharge efficiency | 0.98 |   | Data sheet. Also applied to recovered energy going in (assumption A5) |
| Pack weight with tray and mounts | 1065 | lb | Data sheet |
| Charge limit per pack, cells 15 to 45 C | 52 | kW | Data sheet. Times 0.6 from 80 to 90 % SOC, 0.3 from 90 to 95 %, 0.1 above 95 % |
| Warranted discharge per pack | 150 | MWh | Data sheet. Recovered energy used again counts |
| Lowest indicated SOC at the yard | 0.15 |   | R-11 |
| Drives (HDNA-26-0118) |   |   |   |
| Item | Value | Unit | Source or basis |
| HD-350 continuous power, 65 C coolant | 215 | kW | Quotation. 235 kW at 45 C coolant, 350 kW for 60 s |
| HD-350 continuous torque, 65 C coolant | 1120 | N·m | Quotation |
| HD-350 peak torque, 60 s | 3300 | N·m | Quotation |
| HD-250 continuous power, 65 C coolant | 150 | kW | Quotation. 165 kW at 45 C coolant, 250 kW for 60 s |
| HD-250 continuous torque, 65 C coolant | 850 | N·m | Quotation |
| HD-250 peak torque, 60 s | 2500 | N·m | Quotation |
| EX-580 continuous power, 65 C coolant | 300 | kW | Quotation. Taken at the wheels, which favors the EX-580. 580 kW for 60 s |
| EX-580 continuous wheel torque, 65 C coolant | 11500 | N·m | Quotation |
| EX-580 peak wheel torque, 60 s | 32000 | N·m | Quotation |
| HD motor and inverter efficiency | 0.93 |   | Quotation, highway cycle |
| Single-reduction axle efficiency | 0.95 |   | Quotation note 2 |
| EX-580 efficiency, gears included | 0.9 |   | Quotation |
| Share of braking energy reaching the motor | 0.7 |   | Quotation note 3 |
| Maximum motor speed, HD-250 and HD-350 | 3500 | rpm | Quotation |
| Axle ratio, Model 33E | 5.57 |   | Selected. See sheet Grade, part C |
| Vehicle and loading |   |   |   |
| Item | Value | Unit | Source or basis |
| GVWR limit | 33000 | lb | R-03 and chassis maker limit, TS-33D section 3 |
| Rider and driver weight | 205 | lb | R-07 |
| Occupied wheelchair | 600 | lb | R-07 |
| Wheelbase | 252 | in | SK-3310 |
| Packs on the selected vehicle | 6 |   | Selected. See sheets Weights, Bays and Energy |
| Charging and yard |   |   |   |
| Item | Value | Unit | Source or basis |
| DC station output per vehicle | 150 | kW | BPC-2026-031: 150 kW continuous, 250 A |
| DC efficiency, station output to battery | 0.97 |   | BPC-2026-031 |
| AC charger input | 19.2 | kW | BPC-2026-031 and R-18. On a 208 V supply it would be 16.6 kW |
| AC efficiency, station output to battery | 0.92 |   | BPC-2026-031 |
| Plug-in, unplug and walk-round | 15 | min | Yard workbook, Block summary. Split 10 min on arrival and 5 min before departure |
| Yard main breaker | 600 | A | Yard workbook |
| Continuous load allowed on main | 0.8 |   | Yard workbook: breaker not rated for 100 percent continuous load |
| Highest existing 15-minute demand in 2025 | 148 | kVA | Yard workbook, July 2025 |
| DC station input efficiency | 0.95 |   | Assumption A9 |
| DC station power factor | 0.98 |   | Assumption A9 |
| House load per plugged-in coach (cabin and battery conditioning) | 8 | kW | Assumption A10. Taken inside the 150 kW |
| Motion |   |   |   |

… (35 more rows in the original file)

**Sheet: Weights**

| Weight and axle load |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| 1 = item fitted. Front axle load = total − moment ÷ 252. Station in inches aft of the front axle. Change a flag to test another build. |   |   |   |   |   |   |   |   |   |
| Item | Description | Weight, lb | Station, in | 33D | 33E selected: HD-350, 6 packs, HP-60R | As pencilled: HD-250, 5 packs, CU-60R, AC | EX-580, 5 packs, HP-60R | EX-580, 6 packs, HP-60R | Note |
| 01-100 | Frame rails, crossmembers, outriggers | 2160 | 162 | 1 | 1 | 1 | 1 | 1 |   |
| 01-140 | Front axle, hubs, drums, 14,000 lb | 735 | 0 | 1 | 1 | 1 | 1 | 1 |   |
| 01-150 | Front suspension, parabolic 14,000 lb | 415 | 4 | 1 | 1 | 1 | 1 | 1 |   |
| 01-160 | Rear axle, hubs, drums, 21,000 lb, dry | 1385 | 252 | 1 | 1 | 1 | 0 | 0 | Replaced by EX-580 |
| 01-165 | Final drive gear set and lube | 185 | 248 | 1 | 1 | 1 | 0 | 0 | Replaced by EX-580 |
| 01-170 | Rear air suspension, 21,000 lb | 560 | 254 | 1 | 1 | 1 | 1 | 1 |   |
| 01-210 | Steering gear, column, drag link | 178 | -6 | 1 | 1 | 1 | 1 | 1 |   |
| 01-215 | Steering pump, reservoir, hoses, engine driven | 46 | -18 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 01-230 | Wheels and tires, front (2) | 378 | 0 | 1 | 1 | 1 | 1 | 1 |   |
| 01-231 | Wheels and tires, rear (4) | 762 | 252 | 1 | 1 | 1 | 1 | 1 |   |
| 01-300 | Air tanks, valves, dryer, lines, ABS | 262 | 140 | 1 | 1 | 1 | 1 | 1 |   |
| 01-305 | Air compressor, gear driven, 18.7 cfm | 58 | -12 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 02-100 | Engine, 6.7 L, dressed, with oil | 1245 | -8 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 02-110 | Engine mounts and front cradle | 96 | -6 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 02-120 | Exhaust brake and controls | 28 | 10 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 02-130 | Alternator, 12 V 320 A, and bracket | 48 | -20 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 02-140 | Starter | 33 | 12 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 02-200 | Automatic transmission, 6-speed, with fluid and cooler | 588 | 38 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 02-210 | Driveshaft, two-piece, with center bearing | 142 | 140 | 1 | 1 | 1 | 0 | 0 | Replaced by EX-580 |
| 02-300 | Radiator, charge air cooler, fan, coolant | 318 | -30 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 02-310 | Air intake and filter | 41 | -22 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 02-400 | Aftertreatment, DOC/DPF/SCR, exhaust pipe | 372 | 118 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 02-410 | DEF tank, full, and dosing lines | 164 | 96 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 02-500 | Fuel tank, 100 gal, straps, lines | 196 | 160 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 02-510 | Diesel fuel, 95 gal at 7.0 lb/gal | 665 | 160 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 02-600 | Engine block heater and cord | 6 | -5 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 03-100 | Body floor structure, 33 ft, aluminum | 1145 | 168 | 1 | 1 | 1 | 1 | 1 |   |
| 03-110 | Sidewalls and roof bows, aluminum | 1070 | 166 | 1 | 1 | 1 | 1 | 1 |   |
| 03-120 | Exterior skin and roof sheet | 668 | 168 | 1 | 1 | 1 | 1 | 1 |   |
| 03-130 | Front cap, dash panel, hood | 402 | -14 | 1 | 1 | 1 | 1 | 1 |   |
| 03-140 | Rear cap and rear emergency door | 262 | 346 | 1 | 1 | 1 | 1 | 1 |   |
| 03-150 | Entry door, electric, with step well | 214 | 36 | 1 | 1 | 1 | 1 | 1 |   |
| 03-160 | Side windows, egress type (14) | 546 | 170 | 1 | 1 | 1 | 1 | 1 |   |
| 03-170 | Windshield and wipers | 158 | -22 | 1 | 1 | 1 | 1 | 1 |   |
| 03-200 | Subfloor, plywood, vinyl | 566 | 170 | 1 | 1 | 1 | 1 | 1 |   |
| 03-210 | Insulation and interior trim | 344 | 168 | 1 | 1 | 1 | 1 | 1 |   |
| 03-300 | Passenger seats, double, 3-point belts (18) | 1350 | 180 | 1 | 1 | 1 | 1 | 1 |   |
| 03-310 | Driver seat, air, and barrier | 152 | 22 | 1 | 1 | 1 | 1 | 1 |   |
| 03-400 | Wheelchair lift, 800 lb rated, curb side rear | 412 | 284 | 1 | 1 | 1 | 1 | 1 |   |
| 03-410 | Lift door, frame and interlock | 118 | 284 | 1 | 1 | 1 | 1 | 1 |   |
| 03-420 | Securement tracks and belts, two positions | 64 | 264 | 1 | 1 | 1 | 1 | 1 |   |
| 03-500 | Luggage racks, interior | 112 | 170 | 1 | 1 | 1 | 1 | 1 |   |
| 04-100 | A/C compressors (2), engine driven, and lines | 118 | -10 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 04-110 | A/C condenser, roof, and evaporators (2) | 296 | 190 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 04-120 | Coolant heaters, rear floor (2), and hoses | 92 | 200 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 04-130 | Dash heater and defroster, coolant type | 54 | -8 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 04-140 | Auxiliary coolant heater, diesel fired | 49 | 64 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 05-100 | Batteries, 12 V group 31 (3), and tray | 222 | 62 | 1 | 1 | 1 | 1 | 1 |   |
| 05-110 | Body harness, multiplex modules, lighting | 248 | 120 | 1 | 1 | 1 | 1 | 1 |   |
| 05-120 | Radio, PA, camera system | 46 | 10 | 1 | 1 | 1 | 1 | 1 |   |
| 05-200 | Fire suppression, engine compartment, dry chemical | 62 | 0 | 1 | 0 | 0 | 0 | 0 | Removed with the diesel powertrain |
| 06-100 | Undercoating, paint, fasteners, sealants | 196 | 166 | 1 | 1 | 1 | 1 | 1 |   |
| E-01 | High-voltage junction and distribution unit | 138 | 52 | 0 | 1 | 1 | 1 | 1 |   |
| E-02 | DC-DC converter, 6 kW, and cold plate | 42 | 48 | 0 | 1 | 1 | 1 | 1 |   |
| E-03 | DC charge inlet, contactors, and HV cable set | 188 | 110 | 0 | 1 | 0 | 1 | 1 | Quoted station kept; left rear inlet moves a little weight aft |
| E-04 | Air compressor, electric scroll | 128 | 60 | 0 | 1 | 1 | 1 | 1 |   |
| E-05 | Steering pump, electric | 74 | -16 | 0 | 1 | 1 | 1 | 1 |   |

… (68 more rows in the original file)

**Sheet: Bays**

| Bay selection for HD-350 with six packs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Bays 2 and 3 are in the driveshaft envelope and bay 9 is in the lift envelope (SK-3310). Seven bays are left, so there are seven ways to fit six packs. Load B governs. |   |   |   |   |   |   |   |   |
| Bays used | Bay left empty | Pack moment, lb-in | Guards, sides | Front axle, lb | Rear axle, lb | Margin, rear 21,000 | Front tires needed | Result |
| 1, 4, 5, 6, 7, 8 | 10 | 856260 | 2 | 12740.6 | 20009.4 | 990.635 | H | Selected. Best rear margin, both tow points kept, nothing behind bay 8 |
| 1, 4, 5, 6, 7, 10 | 8 | 869040 | 2 | 12689.9 | 20060.1 | 939.921 | H | Legal. Less rear margin, no tow hitch |
| 1, 4, 6, 7, 8, 10 | 5 | 1022400 | 2 | 12081.3 | 20668.7 | 331.349 | G or H | Legal. No tow hitch |
| 1, 4, 5, 6, 8, 10 | 7 | 1022400 | 2 | 12081.3 | 20668.7 | 331.349 | G or H | Legal. No tow hitch |
| 1, 5, 6, 7, 8, 10 | 4 | 1084170 | 2 | 11836.2 | 20913.8 | 86.2302 | G or H | Legal. No tow hitch |
| 1, 4, 5, 7, 8, 10 | 6 | 1084170 | 2 | 11836.2 | 20913.8 | 86.2302 | G or H | Legal. No tow hitch |
| 4, 5, 6, 7, 8, 10 | 1 | 1192800 | 2 | 11405.2 | 21344.8 | -344.841 | G or H | Rear axle over its rating |
| Front axle load with the selected bays is over the load range G tire limit of 12,350 lb, so load range H tires at 120 psi are specified and the front GAWR is recertified at 13,220 lb. Axle and suspension are rated 14,000 lb, wheels 7,300 lb each at 120 psi. |   |   |   |   |   |   |   |   |
| Lateral balance is not shown. SK-3310 gives no lateral stations. Wheel-by-wheel weights on the first unit will close it (TS-33E open items). |   |   |   |   |   |   |   |   |

**Sheet: Energy**

| Energy per trip and state of charge |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Battery terminals. Eastbound includes the 10-minute wait at the Post. Two round trips include the 5-minute turn at the yard between them. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Energy by case |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | EB drive | EB recovered | EB time, min | WB drive | WB recovered | WB time, min | Aux, kW | EB net, kWh | WB net, kWh | Round trip, kWh | kWh per mile | Two round trips, kWh | Usable year 1, kWh | Usable year 8, kWh | SOC left, year 1 |
| T1 design cold day | 68.0608 | 8.6108 | 38.4963 | 46.9763 | 8.8114 | 39.0745 | 12.5 | 69.7595 | 46.4715 | 116.231 | 2.1056 | 233.525 | 351 | 280.8 | 0.3347 |
| T2 wind at closure limit | 49.1168 | 12.1882 | 38.0789 | 73.631 | 5.6744 | 41.4694 | 5.8 | 41.6711 | 72.0472 | 113.718 | 2.0601 | 227.93 | 351 | 280.8 | 0.3506 |
| T3 hot day | 54.704 | 10.9032 | 38.1759 | 54.7291 | 7.6042 | 39.4378 | 13.6 | 54.9435 | 56.2465 | 111.19 | 2.0143 | 223.537 | 351 | 280.8 | 0.3631 |
| T4 average year | 52.2709 | 8.7707 | 38.0101 | 50.9082 | 6.4855 | 38.8721 | 6.831 | 49.0777 | 48.9386 | 98.0163 | 1.7757 | 196.613 | 351 | 280.8 | 0.4398 |
| T5 check: Helmstad run | 45.0111 | 7.193 | 40.6587 | 39.2208 | 5.5577 | 40.7761 | 3.8 | 41.092 | 36.2984 | 77.3904 | 1.402 | 155.104 | 292.5 | 234 | 0.4697 |
| T6 pencilled build, cold | 66.6797 | 8.0588 | 38.0487 | 46.1887 | 8.3683 | 38.3038 | 20.5 | 75.3725 | 51.1745 | 126.547 | 2.2925 | 254.837 | 292.5 | 234 | 0.1288 |
| T7 EX-580, 5 packs, cold | 67.4636 | 8.6912 | 37.7794 | 47.3828 | 8.9802 | 37.7364 | 12.5 | 68.9296 | 46.4248 | 115.354 | 2.0898 | 231.772 | 292.5 | 234 | 0.2076 |
| T8 EX-580, 6 packs, cold | 68.7759 | 9.1104 | 37.8102 | 48.3113 | 9.3568 | 37.8022 | 12.5 | 69.8292 | 46.9907 | 116.82 | 2.1163 | 234.703 | 351 | 280.8 | 0.3313 |
| T1 with CU-60R instead of HP-60R | 68.0608 | 8.6108 | 38.4963 | 46.9763 | 8.8114 | 39.0745 | 20.5 | 76.3577 | 51.7877 | 128.145 | 2.3215 | 258.034 | 351 | 280.8 | 0.2649 |
| T3 with CU-60R instead of HP-60R | 54.704 | 10.9032 | 38.1759 | 54.7291 | 7.6042 | 39.4378 | 13.8 | 55.1074 | 56.3807 | 111.488 | 2.0197 | 224.15 | 351 | 280.8 | 0.3614 |
| The T5 run has no layover heating or cooling and a 10-minute turn. For the comparison with the measured 1.38 kWh per mile see part E. T4 is a mean-load year for battery throughput, not a sizing case. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Can the coach run a block on the overnight charge only (R-10)? Design cold day, selected coach |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block | Round trips | Energy needed, kWh | Available to 15 %, year 1 | Available to 15 %, year 8 | Round trips possible, year 1 | Round trips possible, year 8 | Packs needed, year 1 | Packs needed, year 8 | Weight of packs, year 8, lb |   |   |   |   |   |   |
| B1 | 4 | 468.113 | 298.35 | 238.68 | 2 | 2 | 9.414 | 11.7675 | 12780 |   |   |   |   |   |   |
| B2 | 4 | 468.113 | 298.35 | 238.68 | 2 | 2 | 9.414 | 11.7675 | 12780 |   |   |   |   |   |   |
| B3 | 5 | 585.407 | 298.35 | 238.68 | 2 | 2 | 11.7729 | 14.7161 | 15975 |   |   |   |   |   |   |
| B4 | 2 | 233.525 | 298.35 | 238.68 | 2 | 2 | 4.6963 | 5.8704 | 6390 |   |   |   |   |   |   |
| B5 | 4 | 468.113 | 298.35 | 238.68 | 2 | 2 | 9.414 | 11.7675 | 12780 |   |   |   |   |   |   |
| GVWR allows six packs. Overnight charging alone covers B4 only. B1, B2, B3 and B5 must charge in the midday layover at the yard. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C. Pencilled build (T6) against its own energy estimate |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Proposal basis: 1.38 x 110 | 151.8 | kWh. The same two round trips on the design cold day take |   |   |   |   | 254.837 | kWh, of a year-8 usable |   |   | 234 | kWh |   |   |   |
| D. What moves the answer. SOC left after two round trips in year 8, design cold day |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| What-if | SOC left | Change, points | Round trip, kWh | How to repeat it |   |   |   |   |   |   |   |   |   |   |   |
| Base case T1 | 0.1684 | 0 | 116.231 | As shown |   |   |   |   |   |   |   |   |   |   |   |
| Six stops instead of ten | 0.1914 | 2.3011 | 113 | Route: clear stop flags at 0.3, 1.2, 2.3 and 22.7 |   |   |   |   |   |   |   |   |   |   |   |
| Empty direction carries 5 riders | 0.1951 | 2.6721 | 112.479 | Cases: run T1 at the lighter weight for one direction |   |   |   |   |   |   |   |   |   |   |   |
| Speed capped at 60 mph | 0.2015 | 3.3145 | 111.578 | Cases: speed cap 60 |   |   |   |   |   |   |   |   |   |   |   |
| Rolling resistance up 16 % (cold tires) | 0.1392 | -2.9161 | 120.325 | Inputs: A = 227.2 |   |   |   |   |   |   |   |   |   |   |   |
| Only half of braking energy reaches the motor | 0.1336 | -3.4799 | 121.117 | Inputs: 0.50 |   |   |   |   |   |   |   |   |   |   |   |
| Wind 15 mph instead of 10 | 0.1603 | -0.8073 | 117.365 | Cases: wind 15 |   |   |   |   |   |   |   |   |   |   |   |
| Values in part D are recorded runs of this model with the one change named. They do not update. Two uncertain inputs, cold tires and recovery share, would each take the result below 15 percent. Two habits of real service, fewer stops and light return trips, each give back 2 to 3 points. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| E. Model check against the Helmstad run, 22 October 2025 (T5) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Model, kWh per mile | 1.3903 | Measured, kWh per mile |   | 1.38 | Error | 0.0075 |   |   |   |   |   |   |   |   |   |
| F. Could the six Level 2 stations do it (R-18)? Design cold day, year 8, plugged in for every layover |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Block | Plugged-in hours per day | AC energy to battery per day, kWh | Energy needed per day, kWh | Share met | First midday layover, plugged hours | SOC at start of layover | SOC at next departure | Round trips then due | SOC at end of them | Verdict |   |   |   |   |   |
| B1 | 17.3333 | 306.176 | 468.113 | 0.6541 | 6.0833 | 0.1684 | 0.551 | 2 | -0.2768 | Fails |   |   |   |   |   |
| B2 | 17.3333 | 306.176 | 468.113 | 0.6541 | 6.1667 | 0.1684 | 0.5563 | 2 | -0.2716 | Fails |   |   |   |   |   |
| B3 | 15.5833 | 275.264 | 585.407 | 0.4702 | 2.0833 | 0.1684 | 0.2994 | 1 | -0.1145 | Fails |   |   |   |   |   |
| B4 | 20.5 | 362.112 | 233.525 | 1.5506 | 7.75 | 0.5861 | 1 | 1 | 0.5861 | Works |   |   |   |   |   |
| B5 | 17.3333 | 306.176 | 468.113 | 0.6541 | 6.0833 | 0.1684 | 0.551 | 2 | -0.2768 | Fails |   |   |   |   |   |
| SOC at the start of the layover assumes the day began at 100 percent, which the AC stations could not deliver overnight for B1, B2, B3 or B5. Only B4 and the standby coach could live on Level 2. The on-board charger would cost 118 lb of a small weight margin on all six coaches. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| G. SOC left after two round trips in year 8, by air temperature and wind (worse of east and west wind). Recorded runs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Air, F | 10 mph | 15 mph | 20 mph | 25 mph | 30 mph | 35 mph | 40 mph | Highest wind seen at or below this temperature, 2025 |   |   |   |   |   |   |   |
| 20 | 0.1684 | 0.1603 | 0.1501 | 0.1386 | 0.1236 | 0.1064 | 0.0866 | 8.3 |   |   |   |   |   |   |   |
| 25 | 0.1845 | 0.1764 | 0.1662 | 0.155 | 0.1402 | 0.1232 | 0.1038 | 14 |   |   |   |   |   |   |   |
| 32 | 0.207 | 0.1988 | 0.1885 | 0.1773 | 0.1633 | 0.1467 | 0.1277 | 17.9 |   |   |   |   |   |   |   |
| 40 | 0.2325 | 0.2243 | 0.2139 | 0.2023 | 0.1895 | 0.1732 | 0.1547 | 20.8 |   |   |   |   |   |   |   |
| 55 | 0.2622 | 0.254 | 0.2435 | 0.2314 | 0.2193 | 0.2044 | 0.1866 | 28.7 |   |   |   |   |   |   |   |
| 80 | 0.2781 | 0.2699 | 0.2594 | 0.247 | 0.2339 | 0.2198 | 0.2035 | 37.7 |   |   |   |   |   |   |   |
| 95 | 0.235 | 0.2269 | 0.2164 | 0.2038 | 0.1901 | 0.176 | 0.1599 | 37.7 |   |   |   |   |   |   |   |
| 105 | 0.2061 | 0.198 | 0.1875 | 0.1749 | 0.1609 | 0.1467 | 0.1307 | 37.7 |   |   |   |   |   |   |   |
| Year 8 falls under 15 percent only in deep cold with high wind, or at 105 F with wind over about 33 mph. Neither occurred in 2025: the highest wind above 90 F was 13 mph. TS-33E 5.17 states the range in which 15 percent is held. The 60 mph range setting gives back about 3 points. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Grade**

| Climb, start, speed and descent |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grade 6.0 percent, which the pass holds for over 2 miles on the westbound climb (sheet Route). Elevation 5,700 ft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Grade | 0.06 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Air temperature, F | 70 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Elevation, ft | 5700 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Density ratio | 0.8384 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Speed the coach can hold on the grade, continuous rating at 65 C coolant |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Power limit: solve (grade + roll + C·ρ·(V+w)²)·V = P·375 by Newton steps (columns K to R). Torque limit: V = √((F − grade − roll)/(C·ρ)) − w. The lower one governs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Drive and build | Weight, lb | Head wind at SAP-2, mph | Power at wheels, kW | Tractive force, lbf | Grade + roll, lbf | Power-limited, mph | Torque-limited, mph | Speed held, mph | 50 mph (R-12)? | V0 | V1 | V2 | V3 | V4 | V5 |
| HD-250, 5.29, as pencilled | 31032 | 0 | 142.5 | 1878.36 | 2081.99 | 32.5918 | 0 | 0 | Cannot hold grade | 50 | 34.1113 | 32.6021 | 32.5918 | 32.5918 | 32.5918 |
| HD-250, 5.57, six packs | 32495 | 0 | 142.5 | 1977.78 | 2180.15 | 31.3207 | 0 | 0 | Cannot hold grade | 50 | 32.9969 | 31.3326 | 31.3207 | 31.3207 | 31.3207 |
| HD-350, 5.57, selected | 32750 | 0 | 204.25 | 2606.02 | 2197.26 | 42.8193 | 60.9845 | 42.8193 | No | 50 | 43.0872 | 42.8197 | 42.8193 | 42.8193 | 42.8193 |
| HD-350, 5.57, selected | 32750 | 10 | 204.25 | 2606.02 | 2197.26 | 41.5426 | 52.4845 | 41.5426 | No | 50 | 41.9301 | 41.5434 | 41.5426 | 41.5426 | 41.5426 |
| HD-350, 5.57, selected | 32750 | 20 | 204.25 | 2606.02 | 2197.26 | 40.1765 | 43.9845 | 40.1765 | No | 50 | 40.7156 | 40.1781 | 40.1765 | 40.1765 | 40.1765 |
| HD-350, 5.57, selected | 32750 | 30 | 204.25 | 2606.02 | 2197.26 | 38.7465 | 35.4845 | 35.4845 | No | 50 | 39.4694 | 38.7495 | 38.7465 | 38.7465 | 38.7465 |
| HD-350, 5.57, selected | 32750 | 40 | 204.25 | 2606.02 | 2197.26 | 37.2746 | 26.9845 | 26.9845 | No | 50 | 38.2123 | 37.2798 | 37.2746 | 37.2746 | 37.2746 |
| HD-350, 5.29 (33D ratio) | 32750 | 0 | 204.25 | 2475.02 | 2197.26 | 42.8193 | 50.2711 | 42.8193 | No | 50 | 43.0872 | 42.8197 | 42.8193 | 42.8193 | 42.8193 |
| HD-350, 5.29 (33D ratio) | 32750 | 20 | 204.25 | 2475.02 | 2197.26 | 40.1765 | 33.2711 | 33.2711 | No | 50 | 40.7156 | 40.1781 | 40.1765 | 40.1765 | 40.1765 |
| HD-350, 5.57, at GVWR | 33000 | 0 | 204.25 | 2606.02 | 2214.03 | 42.5642 | 59.7202 | 42.5642 | No | 50 | 42.8493 | 42.5646 | 42.5642 | 42.5642 | 42.5642 |
| HD-350, 5.57, 45 C coolant (235 kW) | 32750 | 0 | 223.25 | 2848.44 | 2197.26 | 46.1714 | 76.9725 | 46.1714 | No | 50 | 46.2494 | 46.1715 | 46.1714 | 46.1714 | 46.1714 |
| EX-580, five packs | 32213 | 0 | 300 | 5056.84 | 2161.23 | 59.2352 | 162.313 | 59.2352 | Yes | 50 | 59.7352 | 59.2367 | 59.2352 | 59.2352 | 59.2352 |
| EX-580, five packs | 32213 | 30 | 300 | 5056.84 | 2161.23 | 53.1128 | 136.813 | 53.1128 | Yes | 50 | 53.1729 | 53.1128 | 53.1128 | 53.1128 | 53.1128 |
| EX-580, six packs | 33278 | 0 | 300 | 5056.84 | 2232.68 | 57.9775 | 160.298 | 57.9775 | Yes | 50 | 58.339 | 57.9783 | 57.9775 | 57.9775 | 57.9775 |
| 33D diesel, 36 riders (179 kW at wheels, fitted to log) | 27617 | 0 | 179 | 9999 | 1852.88 | 43.6489 | 272.245 | 43.6489 | No | 50 | 43.8868 | 43.6492 | 43.6489 | 43.6489 | 43.6489 |
| The HD-250 at its continuous torque pushes less than the grade pulls back. After its 60-second peak it would slow until the driver stopped. The supplier's figure of close to 50 mph is right for 60 seconds only. The 45 C row scales torque with power, which the supplier must confirm. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Climb with one 60-second peak, then continuous rating. Entry at 65 mph, no wind, 5-second steps |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| HD-350 peak at the wheels, kW | 332.5 |   | HD-250 peak at the wheels, kW |   |   | 237.5 |   |   |   |   |   |   |   |   |   |
| Seconds | HD-350 speed, mph | HD-350 miles | HD-250 speed, mph | HD-250 miles |   |   |   |   |   |   |   |   |   |   |   |
| 0 | 65 | 0 | 65 | 0 |   | HD-350 speed after 1.6 miles (EB climb), mph |   |   |   |   | 48.2145 |   |   |   |   |
| 5 | 64.7128 | 0.0901 | 62.5907 | 0.0886 |   | HD-350 speed after 4.0 miles (WB climb), mph |   |   |   |   | 42.8199 |   |   |   |   |
| 10 | 64.4756 | 0.1798 | 60.5367 | 0.1741 |   | HD-250 speed at 4 minutes, mph |   |   |   |   | 10.2289 |   |   |   |   |
| 15 | 64.2798 | 0.2692 | 58.7971 | 0.257 |   | Extra time over 4.4 + 1.6 miles of climb at 43 rather than 50 mph, min |   |   |   |   | 1.2074 |   |   |   |   |
| 20 | 64.1184 | 0.3584 | 57.3335 | 0.3376 |   |   |   |   |   |   |   |   |   |   |   |
| 25 | 63.9854 | 0.4473 | 56.1096 | 0.4164 |   |   |   |   |   |   |   |   |   |   |   |
| 30 | 63.8759 | 0.5361 | 55.092 | 0.4936 |   |   |   |   |   |   |   |   |   |   |   |
| 35 | 63.7857 | 0.6248 | 54.2503 | 0.5696 |   |   |   |   |   |   |   |   |   |   |   |
| 40 | 63.7116 | 0.7133 | 53.5572 | 0.6444 |   |   |   |   |   |   |   |   |   |   |   |
| 45 | 63.6506 | 0.8018 | 52.9889 | 0.7184 |   |   |   |   |   |   |   |   |   |   |   |
| 50 | 63.6005 | 0.8901 | 52.5246 | 0.7917 |   |   |   |   |   |   |   |   |   |   |   |
| 55 | 63.5593 | 0.9784 | 52.1462 | 0.8644 |   |   |   |   |   |   |   |   |   |   |   |
| 60 | 63.5254 | 1.0667 | 51.8387 | 0.9366 |   |   |   |   |   |   |   |   |   |   |   |
| 65 | 60.2282 | 1.1526 | 48.4572 | 1.0062 |   |   |   |   |   |   |   |   |   |   |   |
| 70 | 57.3604 | 1.2343 | 45.5303 | 1.0715 |   |   |   |   |   |   |   |   |   |   |   |
| 75 | 54.8865 | 1.3122 | 43.0292 | 1.133 |   |   |   |   |   |   |   |   |   |   |   |
| 80 | 52.7709 | 1.387 | 40.9217 | 1.1913 |   |   |   |   |   |   |   |   |   |   |   |
| 85 | 50.9774 | 1.459 | 39.1719 | 1.2469 |   |   |   |   |   |   |   |   |   |   |   |
| 90 | 49.4703 | 1.5288 | 37.7402 | 1.3003 |   |   |   |   |   |   |   |   |   |   |   |
| 95 | 48.2145 | 1.5966 | 36.5161 | 1.3519 |   |   |   |   |   |   |   |   |   |   |   |
| 100 | 47.1763 | 1.6629 | 35.326 | 1.4018 |   |   |   |   |   |   |   |   |   |   |   |
| 105 | 46.3241 | 1.7278 | 34.1678 | 1.4501 |   |   |   |   |   |   |   |   |   |   |   |
| 110 | 45.6291 | 1.7917 | 33.0396 | 1.4967 |   |   |   |   |   |   |   |   |   |   |   |
| 115 | 45.0654 | 1.8547 | 31.9398 | 1.5419 |   |   |   |   |   |   |   |   |   |   |   |
| 120 | 44.6105 | 1.9169 | 30.8667 | 1.5855 |   |   |   |   |   |   |   |   |   |   |   |
| 125 | 44.2449 | 1.9786 | 29.8187 | 1.6276 |   |   |   |   |   |   |   |   |   |   |   |
| 130 | 43.9521 | 2.0399 | 28.7945 | 1.6683 |   |   |   |   |   |   |   |   |   |   |   |
| 135 | 43.7182 | 2.1008 | 27.7928 | 1.7076 |   |   |   |   |   |   |   |   |   |   |   |
| 140 | 43.5319 | 2.1614 | 26.8122 | 1.7455 |   |   |   |   |   |   |   |   |   |   |   |
| 145 | 43.3836 | 2.2217 | 25.8516 | 1.7821 |   |   |   |   |   |   |   |   |   |   |   |
| 150 | 43.2659 | 2.2819 | 24.9099 | 1.8174 |   |   |   |   |   |   |   |   |   |   |   |
| 155 | 43.1726 | 2.3419 | 23.986 | 1.8513 |   |   |   |   |   |   |   |   |   |   |   |

… (102 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Yard**

| Yard supply and time available to charge |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| From the JRS block schedule and yard power workbook. |   |   |   |   |   |   |   |   |
| Highest 15-minute demand by month, 2025, before any vehicle charging |   |   |   |   |   |   |   |   |
| Supply rating, kVA | 498.831 |   | Without load control, five coaches at 150 kW would draw, kVA |   |   |   |   | 805.585 |
| Continuous load allowed, kVA | 399.065 |   | Six Level 2 stations at 19.2 kW would draw, kVA |   |   |   |   | 115.2 |
| Less highest existing demand, kVA | 148 |   |   |   |   |   |   |   |
| Left for charging, kVA | 251.065 |   |   |   |   |   |   |   |
| DC output this supports, kW | 233.741 |   |   |   |   |   |   |   |
| Month | kVA | Time of peak |   |   |   |   |   |   |
| 2025-01 | 94 | 06:15 |   |   |   |   |   |   |
| 2025-02 | 91 | 06:30 |   |   |   |   |   |   |
| 2025-03 | 88 | 14:15 |   |   |   |   |   |   |
| 2025-04 | 96 | 14:45 |   |   |   |   |   |   |
| 2025-05 | 118 | 15:00 |   |   |   |   |   |   |
| 2025-06 | 141 | 15:15 |   |   |   |   |   |   |
| 2025-07 | 148 | 15:30 |   |   |   |   |   |   |
| 2025-08 | 146 | 15:15 |   |   |   |   |   |   |
| 2025-09 | 129 | 15:00 |   |   |   |   |   |   |
| 2025-10 | 101 | 14:45 |   |   |   |   |   |   |
| 2025-11 | 90 | 06:30 |   |   |   |   |   |   |
| 2025-12 | 93 | 06:15 |   |   |   |   |   |   |
| Plugged-in time by block (layover less plug time) |   |   |   |   |   |   |   |   |
| Block | Layover 1 start | Layover 1 end | Layover 2 start | Layover 2 end | Overnight hours | Plugged hours per day | First midday layover, hours |   |
| B1 | 08:00 | 14:20 | none | none | 11.25 | 17.3333 | 6.0833 |   |
| B2 | 08:15 | 14:40 | none | none | 11.1667 | 17.3333 | 6.1667 |   |
| B3 | 07:55 | 10:15 | 11:45 | 14:05 | 11.4167 | 15.5833 | 2.0833 |   |
| B4 | 07:10 | 15:10 | none | none | 12.75 | 20.5 | 7.75 |   |
| B5 | 08:30 | 14:50 | none | none | 11.25 | 17.3333 | 6.0833 |   |
| Electrical method |   |   |   |   |   |   |   |   |
| The 80 percent rule is applied to existing demand plus charging. Adding 25 percent to both, as the National Electrical Code does for demand and continuous load, gives the same result. Sheets Charge\_Cold and Charge\_Hot show that all five blocks recover inside this limit. The JRS electrical engineer … |   |   |   |   |   |   |   |   |

**Sheet: Schedule**

| Trips and energy by trip |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| JRS weekday block schedule. Energy from sheet Energy, part A. |   |   |   |   |   |   |   |   |   |
| Block | Trip | Direction | Depart | Arrive | Miles | Depart, min | Arrive, min | Energy, cold day, kWh | Energy, hot day, kWh |
| B1 | 1 | EB | 04:55 | 05:35 | 27.6 | 295 | 335 | 69.7595 | 54.9435 |
| B1 | 1 | WB | 05:45 | 06:25 | 27.6 | 345 | 385 | 47.5344 | 57.403 |
| B1 | 2 | EB | 06:30 | 07:10 | 27.6 | 390 | 430 | 69.7595 | 54.9435 |
| B1 | 2 | WB | 07:20 | 08:00 | 27.6 | 440 | 480 | 46.4715 | 56.2465 |
| B1 | 3 | EB | 14:20 | 15:00 | 27.6 | 860 | 900 | 69.7595 | 54.9435 |
| B1 | 3 | WB | 15:10 | 15:50 | 27.6 | 910 | 950 | 47.5344 | 57.403 |
| B1 | 4 | EB | 15:55 | 16:35 | 27.6 | 955 | 995 | 69.7595 | 54.9435 |
| B1 | 4 | WB | 16:45 | 17:25 | 27.6 | 1005 | 1045 | 46.4715 | 56.2465 |
| B2 | 1 | EB | 05:10 | 05:50 | 27.6 | 310 | 350 | 69.7595 | 54.9435 |
| B2 | 1 | WB | 06:00 | 06:40 | 27.6 | 360 | 400 | 47.5344 | 57.403 |
| B2 | 2 | EB | 06:45 | 07:25 | 27.6 | 405 | 445 | 69.7595 | 54.9435 |
| B2 | 2 | WB | 07:35 | 08:15 | 27.6 | 455 | 495 | 46.4715 | 56.2465 |
| B2 | 3 | EB | 14:40 | 15:20 | 27.6 | 880 | 920 | 69.7595 | 54.9435 |
| B2 | 3 | WB | 15:30 | 16:10 | 27.6 | 930 | 970 | 47.5344 | 57.403 |
| B2 | 4 | EB | 16:15 | 16:55 | 27.6 | 975 | 1015 | 69.7595 | 54.9435 |
| B2 | 4 | WB | 17:05 | 17:45 | 27.6 | 1025 | 1065 | 46.4715 | 56.2465 |
| B3 | 1 | EB | 04:50 | 05:30 | 27.6 | 290 | 330 | 69.7595 | 54.9435 |
| B3 | 1 | WB | 05:40 | 06:20 | 27.6 | 340 | 380 | 47.5344 | 57.403 |
| B3 | 2 | EB | 06:25 | 07:05 | 27.6 | 385 | 425 | 69.7595 | 54.9435 |
| B3 | 2 | WB | 07:15 | 07:55 | 27.6 | 435 | 475 | 46.4715 | 56.2465 |
| B3 | 3 | EB | 10:15 | 10:55 | 27.6 | 615 | 655 | 69.7595 | 54.9435 |
| B3 | 3 | WB | 11:05 | 11:45 | 27.6 | 665 | 705 | 46.4715 | 56.2465 |
| B3 | 4 | EB | 14:05 | 14:45 | 27.6 | 845 | 885 | 69.7595 | 54.9435 |
| B3 | 4 | WB | 14:55 | 15:35 | 27.6 | 895 | 935 | 47.5344 | 57.403 |
| B3 | 5 | EB | 15:40 | 16:20 | 27.6 | 940 | 980 | 69.7595 | 54.9435 |
| B3 | 5 | WB | 16:30 | 17:10 | 27.6 | 990 | 1030 | 46.4715 | 56.2465 |
| B4 | 1 | EB | 05:40 | 06:20 | 27.6 | 340 | 380 | 69.7595 | 54.9435 |
| B4 | 1 | WB | 06:30 | 07:10 | 27.6 | 390 | 430 | 46.4715 | 56.2465 |
| B4 | 2 | EB | 15:10 | 15:50 | 27.6 | 910 | 950 | 69.7595 | 54.9435 |
| B4 | 2 | WB | 16:00 | 16:40 | 27.6 | 960 | 1000 | 46.4715 | 56.2465 |
| B5 | 1 | EB | 05:25 | 06:05 | 27.6 | 325 | 365 | 69.7595 | 54.9435 |
| B5 | 1 | WB | 06:15 | 06:55 | 27.6 | 375 | 415 | 47.5344 | 57.403 |
| B5 | 2 | EB | 07:00 | 07:40 | 27.6 | 420 | 460 | 69.7595 | 54.9435 |
| B5 | 2 | WB | 07:50 | 08:30 | 27.6 | 470 | 510 | 46.4715 | 56.2465 |
| B5 | 3 | EB | 14:50 | 15:30 | 27.6 | 890 | 930 | 69.7595 | 54.9435 |
| B5 | 3 | WB | 15:40 | 16:20 | 27.6 | 940 | 980 | 47.5344 | 57.403 |
| B5 | 4 | EB | 16:25 | 17:05 | 27.6 | 985 | 1025 | 69.7595 | 54.9435 |
| B5 | 4 | WB | 17:15 | 17:55 | 27.6 | 1035 | 1075 | 46.4715 | 56.2465 |
| Charging windows |   |   |   |   |   |   |   |   |   |
| Block |   | Start, min | End, min | Hours |   |   |   |   |   |
| B1 |   | 490 | 855 | 6.0833 |   |   |   |   |   |
| B1 |   | 1055 | 1730 | 11.25 |   |   |   |   |   |
| B2 |   | 505 | 875 | 6.1667 |   |   |   |   |   |
| B2 |   | 1075 | 1745 | 11.1667 |   |   |   |   |   |
| B3 |   | 485 | 610 | 2.0833 |   |   |   |   |   |
| B3 |   | 715 | 840 | 2.0833 |   |   |   |   |   |
| B3 |   | 1040 | 1725 | 11.4167 |   |   |   |   |   |
| B4 |   | 440 | 905 | 7.75 |   |   |   |   |   |
| B4 |   | 1010 | 1775 | 12.75 |   |   |   |   |   |
| B5 |   | 520 | 885 | 6.0833 |   |   |   |   |   |
| B5 |   | 1085 | 1760 | 11.25 |   |   |   |   |   |

**Sheet: Charge\_Cold**

| Charging through the design cold day, year 8 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5-minute steps from 04:45 on one service day to 04:45 the next. Each coach starts at 100 percent. Station power is shared in the order B3, B1, B2, B5, B4 inside the yard limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Battery at | 0.8 | of new |   | Full, kWh | 280.8 |   | DC limit, kW | 233.741 |   | Station max to battery, kW |   |   | 142 |   |   |
|   |   |   |   |   | B3 | B1 | B2 | B5 | B4 |   |   |   |   |   |   |
| Lowest SOC at yard |   |   |   |   | 0.1684 | 0.1684 | 0.1684 | 0.1684 | 0.5861 |   |   | Highest yard load, kVA |   |   |   |
| SOC at 04:45 next day |   |   |   |   | 1 | 1 | 1 | 1 | 1 |   |   | Yard limit, kVA |   |   |   |
| Lowest SOC at a departure from the yard |   |   |   |   | 1 | 1 | 1 | 1 | 1 |   |   | Meets 15 % and the limit? |   |   |   |
| Full again after the morning trips, clock |   |   |   |   | 10:10 | 11:05 | 12:35 | 14:05 | 13:15 |   |   | B3 must unplug at 10:10, B5 at 14:45 |   |   |   |
| Min | Clock | B3 plugged | B1 plugged | B2 plugged | B5 plugged | B4 plugged | B3 trip kWh | B1 trip kWh | B2 trip kWh | B5 trip kWh | B4 trip kWh | B3 takes kW | B1 takes kW | B2 takes kW | B5 takes kW |
| 285 | 04:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 290 | 04:50 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 295 | 04:55 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 300 | 05:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 305 | 05:05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 310 | 05:10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 315 | 05:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 320 | 05:20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 325 | 05:25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 330 | 05:30 | 0 | 0 | 0 | 0 | 0 | 69.7595 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 335 | 05:35 | 0 | 0 | 0 | 0 | 0 | 0 | 69.7595 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 340 | 05:40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 345 | 05:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 350 | 05:50 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 69.7595 | 0 | 0 | 0 | 0 | 0 | 0 |
| 355 | 05:55 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 360 | 06:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 365 | 06:05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 69.7595 | 0 | 0 | 0 | 0 | 0 |
| 370 | 06:10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 375 | 06:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 380 | 06:20 | 0 | 0 | 0 | 0 | 0 | 47.5344 | 0 | 0 | 0 | 69.7595 | 0 | 0 | 0 | 0 |
| 385 | 06:25 | 0 | 0 | 0 | 0 | 0 | 0 | 47.5344 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 390 | 06:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 395 | 06:35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 400 | 06:40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 47.5344 | 0 | 0 | 0 | 0 | 0 | 0 |
| 405 | 06:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 410 | 06:50 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 415 | 06:55 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 47.5344 | 0 | 0 | 0 | 0 | 0 |
| 420 | 07:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 425 | 07:05 | 0 | 0 | 0 | 0 | 0 | 69.7595 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 430 | 07:10 | 0 | 0 | 0 | 0 | 0 | 0 | 69.7595 | 0 | 0 | 46.4715 | 0 | 0 | 0 | 0 |
| 435 | 07:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 440 | 07:20 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 445 | 07:25 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 69.7595 | 0 | 0 | 0 | 0 | 0 | 0 |
| 450 | 07:30 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 455 | 07:35 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 460 | 07:40 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 69.7595 | 0 | 0 | 0 | 0 | 0 |
| 465 | 07:45 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 470 | 07:50 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 475 | 07:55 | 0 | 0 | 0 | 0 | 1 | 46.4715 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 480 | 08:00 | 0 | 0 | 0 | 0 | 1 | 0 | 46.4715 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 485 | 08:05 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 490 | 08:10 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 142 | 0 | 0 | 0 |
| 495 | 08:15 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 46.4715 | 0 | 0 | 142 | 142 | 0 | 0 |
| 500 | 08:20 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 142 | 142 | 0 | 0 |
| 505 | 08:25 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 142 | 142 | 0 | 0 |
| 510 | 08:30 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 46.4715 | 0 | 142 | 142 | 142 | 0 |
| 515 | 08:35 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 142 | 142 | 142 | 0 |
| 520 | 08:40 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 142 | 142 | 142 | 0 |
| 525 | 08:45 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 142 | 142 | 142 | 142 |
| 530 | 08:50 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 142 | 142 | 142 | 142 |
| 535 | 08:55 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 142 | 142 | 142 | 142 |

… (238 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Charge\_Hot**

| Charging through the 105 F day, year 8 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5-minute steps from 04:45 on one service day to 04:45 the next. Each coach starts at 100 percent. Station power is shared in the order B3, B1, B2, B5, B4 inside the yard limit. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Battery at | 0.8 | of new |   | Full, kWh | 280.8 |   | DC limit, kW | 233.741 |   | Station max to battery, kW |   |   | 142 |   |   |
|   |   |   |   |   | B3 | B1 | B2 | B5 | B4 |   |   |   |   |   |   |
| Lowest SOC at yard |   |   |   |   | 0.2039 | 0.2039 | 0.2039 | 0.2039 | 0.604 |   |   | Highest yard load, kVA |   |   |   |
| SOC at 04:45 next day |   |   |   |   | 1 | 1 | 1 | 1 | 1 |   |   | Yard limit, kVA |   |   |   |
| Lowest SOC at a departure from the yard |   |   |   |   | 1 | 1 | 1 | 1 | 1 |   |   | Meets 15 % and the limit? |   |   |   |
| Full again after the morning trips, clock |   |   |   |   | 10:00 | 11:00 | 12:10 | 13:50 | 13:05 |   |   | B3 must unplug at 10:10, B5 at 14:45 |   |   |   |
| Min | Clock | B3 plugged | B1 plugged | B2 plugged | B5 plugged | B4 plugged | B3 trip kWh | B1 trip kWh | B2 trip kWh | B5 trip kWh | B4 trip kWh | B3 takes kW | B1 takes kW | B2 takes kW | B5 takes kW |
| 285 | 04:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 290 | 04:50 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 295 | 04:55 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 300 | 05:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 305 | 05:05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 310 | 05:10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 315 | 05:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 320 | 05:20 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 325 | 05:25 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 330 | 05:30 | 0 | 0 | 0 | 0 | 0 | 54.9435 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 335 | 05:35 | 0 | 0 | 0 | 0 | 0 | 0 | 54.9435 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 340 | 05:40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 345 | 05:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 350 | 05:50 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 54.9435 | 0 | 0 | 0 | 0 | 0 | 0 |
| 355 | 05:55 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 360 | 06:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 365 | 06:05 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 54.9435 | 0 | 0 | 0 | 0 | 0 |
| 370 | 06:10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 375 | 06:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 380 | 06:20 | 0 | 0 | 0 | 0 | 0 | 57.403 | 0 | 0 | 0 | 54.9435 | 0 | 0 | 0 | 0 |
| 385 | 06:25 | 0 | 0 | 0 | 0 | 0 | 0 | 57.403 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 390 | 06:30 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 395 | 06:35 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 400 | 06:40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 57.403 | 0 | 0 | 0 | 0 | 0 | 0 |
| 405 | 06:45 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 410 | 06:50 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 415 | 06:55 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 57.403 | 0 | 0 | 0 | 0 | 0 |
| 420 | 07:00 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 425 | 07:05 | 0 | 0 | 0 | 0 | 0 | 54.9435 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 430 | 07:10 | 0 | 0 | 0 | 0 | 0 | 0 | 54.9435 | 0 | 0 | 56.2465 | 0 | 0 | 0 | 0 |
| 435 | 07:15 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 440 | 07:20 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 445 | 07:25 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 54.9435 | 0 | 0 | 0 | 0 | 0 | 0 |
| 450 | 07:30 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 455 | 07:35 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 460 | 07:40 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 54.9435 | 0 | 0 | 0 | 0 | 0 |
| 465 | 07:45 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 470 | 07:50 | 0 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 475 | 07:55 | 0 | 0 | 0 | 0 | 1 | 56.2465 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 480 | 08:00 | 0 | 0 | 0 | 0 | 1 | 0 | 56.2465 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 485 | 08:05 | 1 | 0 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 490 | 08:10 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 142 | 0 | 0 | 0 |
| 495 | 08:15 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 56.2465 | 0 | 0 | 142 | 142 | 0 | 0 |
| 500 | 08:20 | 1 | 1 | 0 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 142 | 142 | 0 | 0 |
| 505 | 08:25 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 142 | 142 | 0 | 0 |
| 510 | 08:30 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 56.2465 | 0 | 142 | 142 | 142 | 0 |
| 515 | 08:35 | 1 | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 142 | 142 | 142 | 0 |
| 520 | 08:40 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 142 | 142 | 142 | 0 |
| 525 | 08:45 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 142 | 142 | 142 | 142 |
| 530 | 08:50 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 142 | 142 | 142 | 142 |
| 535 | 08:55 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 142 | 142 | 142 | 142 |

… (238 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Warranty**

| Battery throughput against the 150 MWh warranty limit |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| All energy leaving the pack counts, including recovered energy used again. Mean-year energy from T4. |   |   |   |   |   |   |   |
| Discharge per round trip, mean year, kWh | 113.853 |   |   |   |   |   |   |
| Service days a year | 250 |   |   |   |   |   |   |
| Warranty, years | 8 |   |   |   |   |   |   |
| Assignment | Round trips per day | MWh a year, coach | MWh a year, pack | MWh in 8 years, pack | Years to 150 MWh | Inside warranty? | Note |
| B1, one coach all its life | 4 | 113.853 | 18.9756 | 151.804 | 7.9049 | No |   |
| B2, one coach all its life | 4 | 113.853 | 18.9756 | 151.804 | 7.9049 | No |   |
| B3, one coach all its life | 5 | 142.317 | 23.7194 | 189.756 | 6.3239 | No | Runs out of warranty early |
| B4, one coach all its life | 2 | 56.9267 | 9.4878 | 75.9022 | 15.8098 | Yes |   |
| B5, one coach all its life | 4 | 113.853 | 18.9756 | 151.804 | 7.9049 | No |   |
| Rotate five coaches, spare idle | 3.8 | 108.161 | 18.0268 | 144.214 | 8.321 | Yes | Thin margin |
| Rotate all six coaches | 3.1667 | 90.1339 | 15.0223 | 120.178 | 9.9851 | Yes | Specified |
| Six coaches, five packs each, rotated (MWh in 8 years, pack) |   |   |   | 144.214 |   |   |   |
| The warranty ends at 8 years or 150 MWh per pack, whichever comes first. A coach that stays on B3 gets there in the year shown. Six coaches sharing the blocks evenly stay inside it with about 20 percent in hand. Drivers can keep their block and change coach. |   |   |   |   |   |   |   |
| Design life is 12 years (R-28). The battery should be planned for replacement after year 8. Below 80 percent of nominal energy the two-trip design day can no longer be met. |   |   |   |   |   |   |   |

**Sheet: Checks**

| Checks on the model and the source data |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| A. CD-0417 coastdown recomputed from A and C at test conditions (mean of each pair, wind cancels to first order) |   |   |   |   |   |   |   |
| Pair | Air, F | Pressure, inHg | Measured mean, s | Density ratio | Computed, s | Error |   |
| 1 | 51 | 25.52 | 165.85 | 0.9093 | 166.095 | 0.0015 |   |
| 2 | 52 | 25.52 | 164.55 | 0.9075 | 166.221 | 0.0102 |   |
| 3 | 54 | 25.51 | 165.3 | 0.9036 | 166.498 | 0.0072 |   |
| 4 | 54 | 25.51 | 165.5 | 0.9036 | 166.498 | 0.006 |   |
| 5 | 56 | 25.5 | 166.15 | 0.8998 | 166.774 | 0.0038 |   |
| 6 | 58 | 25.5 | 164.9 | 0.8963 | 167.024 | 0.0129 |   |
| 7 | 59 | 25.5 | 166.75 | 0.8946 | 167.149 | 0.0024 |   |
| 8 | 61 | 25.49 | 166.75 | 0.8908 | 167.422 | 0.004 |   |
| 9 | 61 | 25.49 | 166.9 | 0.8908 | 167.422 | 0.0031 |   |
| 10 | 63 | 25.48 | 167.1 | 0.887 | 167.694 | 0.0036 |   |
| Mean error |   |   |   |   |   | 0.0055 |   |
| B. Other checks |   |   |   |   |   |   |   |
| Check | Model | Record | Difference |   |   |   | Record source |
| 33D curb weight, lb | 20032 | 20032 | 0 |   |   |   | TS-33D Appendix A |
| 33D curb rear axle, lb | 10860.9 | 10860 | 0.0001 |   |   |   | TS-33D Appendix A |
| 33D Load A rear axle, lb | 16324.3 | 16324 | 0 |   |   |   | TS-33D Appendix A |
| 33D Load B total, lb | 27997 | 27997 | 0 |   |   |   | TS-33D Appendix A |
| Helmstad demonstrator, kWh per mile | 1.3903 | 1.38 | 0.0075 |   |   |   | D. Ramos, 4 February 2026 |
| 33D speed held on 6 percent, 36 riders, mph | 43.6489 | 42.585 | 0.025 |   |   |   | Trip log, EB mean for 34 to 36 riders. Wheel power of 179 kW is fitted, 86 % of 280 hp |
| Fuel, windy days, mean error, gal per trip (EB) | 0.003 | 0 | 0.003 |   |   |   | Script fit of fuel to wheel energy and time, wind over 20 mph, factor 0.85 |
| The model is within 1 percent of the coastdown times and of the Helmstad run, and no constant was adjusted to either. The 33D climb speed is not independent: the wheel power was fitted to the log. It shows only that the weight and grade terms behave. |   |   |   |   |   |   |   |

… (11 more sheets in the original file: Cases, Route, T1, T2, T3, T4, T5, T6, T7, T8, Data2025)

## TS-33E\_Rev\_A\_Vehicle\_Specification.docx

[Open the file](output/TS-33E_Rev_A_Vehicle_Specification.docx) · Word document, 58 KB

**PICACHO COACH & BODY WORKS, INC.**

**Vehicle Technical Specification  
Model 33E Battery-Electric Crew Coach**

| Document     | TS-33E                                                                                     |
|--------------|--------------------------------------------------------------------------------------------|
| Revision     | A                                                                                          |
| Release date | 20 February 2026, on approval                                                              |
| Vehicle      | 33 ft crew coach, 36 riders, battery-electric, GVWR 33,000 lb                              |
| Prepared by  | \[name to be entered\], Vehicle Integration                                                |
| Checked by   | \[name to be entered\], Compliance and Documentation                                       |
| Approved by  | Barbara Johnston, Director of Product Engineering (signature pending)                      |
| Offered to   | Jornada Range Services, LLC, solicitation JRS-RFP-26-014, requirements JRS-VR-2601 issue 2 |

##### Contents

1 Scope and document rules

2 Applicable documents

3 Vehicle description and ratings

4 Powertrain

5 Energy storage and charging

6 Chassis

7 Body

8 Accessibility

9 Climate control

10 Electrical

11 Safety equipment

12 Controls and driver information

13 Service, recovery and durability

14 Vehicle performance

15 Verification and acceptance

Appendix A Weights

Appendix B Change record

Appendix C Open items

Appendix D Response to JRS-VR-2601

#### 1 Scope and document rules

This specification defines the Model 33E for Jornada Range Services. It is the contract technical attachment for the customer and the source document for purchase specifications issued to the battery, drive, climate and charging suppliers.

Rules used in this document:

- Each requirement has its own number and one "shall". It states a value, the condition the value applies to, and a tolerance or limit.

- Each requirement carries a verification code: I inspection, A analysis, T test, C supplier certificate. Section 15 says how and when each test is run.

- This specification stands alone. It does not refer the reader to another model's specification for a requirement.

- Component requirements are written so that a supplier can quote to them. A named part is the design basis. Another part is acceptable only if it meets every value given, including weight.

- Anything not settled at release is in the open items table, Appendix C, with an owner and a date.

- Appendix D answers each requirement of JRS-VR-2601 by number: Comply, Comply with clarification, or Exception.

Terms used throughout:

| **Term**                | **Meaning**                                                                                                           |
|-------------------------|-----------------------------------------------------------------------------------------------------------------------|
| Full rider load         | Appendix A, Load A or Load B, whichever is worse for the requirement                                                  |
| The route               | Las Cruces yard to the Post transit stop on US-70 over San Augustin Pass, 27.6 miles each way. Summit 5,712 ft        |
| Round trip              | Yard to Post and back, 55.2 miles, with a 10-minute wait at the Post                                                  |
| State of charge (SOC)   | Percent of the energy the pack controller makes available, corrected for pack age. This is the figure the driver sees |
| End-of-warranty battery | Packs holding 80 percent of nominal energy                                                                            |
| Wind                    | Hourly mean wind at station SAP-2 on the pass                                                                         |

#### 2 Applicable documents

The issue in force on the date of manufacture applies. The Federal Motor Vehicle Safety Standards in this table are the list requested by R-21.

| **Document**                             | **Subject**                                                                    | **Used in** |
|------------------------------------------|--------------------------------------------------------------------------------|-------------|
| 49 CFR 571.101, .102, .103, .104         | Controls, transmission interlock, defrosting, wiping                           | 9, 12       |
| 49 CFR 571.106, .121, .136               | Brake hoses, air brake systems, electronic stability control                   | 6           |
| 49 CFR 571.108, .111                     | Lighting, rear visibility                                                      | 10, 12      |
| 49 CFR 571.113, .119, .120               | Hood latch, tires, tire and rim selection                                      | 6, 7        |
| 49 CFR 571.124                           | Accelerator control systems                                                    | 12          |
| 49 CFR 571.205, .207, .208, .209, .210   | Glazing, seats, occupant restraints                                            | 7           |
| 49 CFR 571.217, and .217a when in force  | Bus emergency exits, window retention, anti-ejection glazing                   | 7           |
| 49 CFR 571.227                           | Bus rollover structural integrity                                              | 7           |
| 49 CFR 571.302                           | Flammability of interior materials                                             | 7           |
| 49 CFR 571.305a                          | Electric powertrain integrity, heavy vehicles                                  | 5, 10, 11   |
| 49 CFR 571.403, .404                     | Platform lifts and their installation                                          | 8           |
| 49 CFR Part 38                           | Accessibility, lifts and securement                                            | 8           |
| 49 CFR Parts 567 and 568                 | Certification and vehicles built in stages                                     | 3           |
| 49 CFR Part 393                          | Parts needed for safe operation                                                | 6, 11       |
| UL 2580; UN ECE R100 revision 3; UN 38.3 | Traction battery safety; battery and electric vehicle safety; transport tests  | 5           |
| ISO 6469-1, -2, -3; SAE J2910            | Electric vehicle safety; electrical safety tests for electric trucks and buses | 10          |
| SAE J1772; DIN SPEC 70121; ISO 15118-2   | Charge inlet; charge communication                                             | 5           |
| SAE J1939                                | Vehicle data network and diagnostics                                           | 5, 10       |
| SAE J551-1 and CISPR 12                  | Radiated emissions, 30 MHz to 1 GHz                                            | 10          |
| SAE J551-5 and CISPR 36                  | Emissions of electric vehicles, 150 kHz to 30 MHz                              | 10          |
| UN ECE R10 revision 6                    | Emissions while coupled to a charging station                                  | 10          |
| ISO 20653                                | Degrees of protection, IP codes                                                | 5, 10       |
| ISO 17840-1 and -3; SAE J2990            | Rescue sheet, emergency response guide, responder practice                     | 11, 13      |
| NFPA 10                                  | Portable fire extinguishers                                                    | 11          |

#### 3 Vehicle description and ratings

Rail chassis with an aluminum-framed body and battery-electric drive. One motor ahead of the driveshaft turns a single-reduction rear axle. Six battery packs are carried: one in the front compartment, four outboard between the axles and one outboard behind the rear axle on the left. The entry door is at the right front, behind the front axle. The wheelchair lift is at the right rear, behind the rear axle. The charge inlet is at the left rear, away from both rider doors. The vehicle burns no fuel.

| **Item**                           | **Value**                                                                                        |
|------------------------------------|--------------------------------------------------------------------------------------------------|
| Overall length / width / height    | 33 ft 2 in / 96 in / 118 in                                                                      |
| Wheelbase                          | 252 in                                                                                           |
| Gross vehicle weight rating (GVWR) | 33,000 lb. Highest rating the chassis manufacturer will certify for this frame and brake package |
| Front axle / suspension rating     | 14,000 lb / 14,000 lb                                                                            |
| Rear axle / suspension rating      | 21,000 lb / 21,000 lb                                                                            |
| Tires                              | 11R22.5 load range H, all positions, 120 psi cold                                                |
| Front GAWR                         | 13,220 lb (tires govern: 2 x 6,610 lb)                                                           |
| Rear GAWR                          | 21,000 lb (axle governs)                                                                         |
| Curb weight, calculated            | 24,785 lb                                                                                        |
| Battery                            | Six packs in parallel, 390 kWh nominal, 351 kWh usable when new, 656 V nominal                   |
| Drive                              | Permanent magnet motor, 215 kW continuous, 350 kW for 60 s                                       |
| Axle ratio                         | 5.57                                                                                             |
| Tire revolutions per mile          | 501                                                                                              |

| **No.** | **Requirement**                                                                                                                                               | **Verify** |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| 3.1     | The vehicle weight at full rider load and with full fluids shall not exceed the GVWR of 33,000 lb, the front GAWR of 13,220 lb or the rear GAWR of 21,000 lb. | A, T       |
| 3.2     | The curb weight of each unit, with full fluids, shall not exceed 24,935 lb on a certified scale.                                                              | T          |
| 3.3     | The certification label shall state GVWR, front and rear GAWR, and the tire and rim sizes and cold pressures that support them.                               | I          |
| 3.4     | The overall length shall not exceed 33 ft 6 in over bumpers and lamps.                                                                                        | I          |
| 3.5     | The approach angle shall be at least 10 degrees and the departure angle at least 9 degrees at GVWR.                                                           | A, I       |
| 3.6     | Ground clearance shall be at least 10 in at any point between the axles at GVWR, excluding axles and tires.                                                   | I          |
| 3.7     | Ground clearance under each outboard battery pack shall be at least 14 in at GVWR.                                                                            | I          |
| 3.8     | All units of one order shall be built to the same configuration, part numbers and software release, with no exceptions at delivery.                           | I          |

Requirement 3.2 leaves 100 lb below GVWR at the heavier load. The calculated curb weight leaves 250 lb.

#### 4 Powertrain

Design basis: Helmstad HD-350 drive and BR-120 brake resistor.

| **No.** | **Requirement**                                                                                                                                                                                      | **Verify** |
|---------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| 4.1     | The drive motor and inverter shall deliver at least 215 kW and 1,120 N·m continuously with 65 C coolant at the inverter inlet.                                                                       | C          |
| 4.2     | The drive motor and inverter shall deliver at least 350 kW and 3,300 N·m for 60 s, starting with 45 C coolant, with a further peak available after no more than 6 minutes at the continuous rating.  | C          |
| 4.3     | The combined efficiency of motor and inverter shall be at least 93 percent over the supplier's highway cycle at 560 to 730 V.                                                                        | C          |
| 4.4     | The drive, with inverter and mounts, shall weigh no more than 1,060 lb.                                                                                                                              | I, C       |
| 4.5     | The rear axle shall be a single-reduction axle rated 21,000 lb with a ratio of 5.57, +/- 0.5 percent.                                                                                                | I, C       |
| 4.6     | The motor shall be rated for at least 3,500 rpm and turn no faster than 3,300 rpm at 70 mph.                                                                                                         | A, C       |
| 4.7     | Regenerative braking shall return at least 15 kWh to the battery over one round trip of the route at full rider load, with the packs between 15 and 45 C and below 80 percent SOC at the summit.     | T          |
| 4.8     | The electric retarder shall hold the vehicle at GVWR to 35 mph or less on a 6 percent descent of 4 miles, with no service brake application and with the battery accepting no charge.                | T          |
| 4.9     | The brake resistor shall dissipate at least 120 kW continuously with 65 C coolant at its inlet.                                                                                                      | C          |
| 4.10    | The brake resistor shall take up any shortfall in battery charge acceptance within 100 ms, with no more than a 10 percent change in retarding force.                                                 | T, C       |
| 4.11    | The brake resistor, with plumbing and coolant, shall weigh no more than 154 lb.                                                                                                                      | I, C       |
| 4.12    | Regeneration and retarding torque shall fall to zero within 0.2 s of the start of an antilock event.                                                                                                 | T          |
| 4.13    | The drive cooling system shall hold coolant at the inverter inlet at or below 65 C at GVWR on a 6 percent climb at 105 F ambient, 4,000 to 5,800 ft elevation.                                       | T          |
| 4.14    | The drive cooling system shall reject at least 120 kW with 65 C coolant at the radiator inlet, 105 F ambient and 35 mph road speed.                                                                  | A, C       |
| 4.15    | The propeller shaft shall be guarded within 6 in of each forward universal joint so that a failed joint cannot enter the passenger space or strike brake lines, battery packs or high-voltage cable. | I          |
| 4.16    | The drive shall deliver no torque unless the service brake is applied when a drive range is selected and the charge connector is out of the inlet.                                                   | T          |

#### 5 Energy storage and charging

This section takes the place of the fuel and exhaust section of a diesel specification. Design basis: Sandoval SB-65 battery packs and the Borderland DC inlet kit.

| **No.** | **Requirement**                                                                                                                                                                                                                                                                                        | **Verify** |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| 5.1     | The battery shall be six packs in parallel with a total nominal energy of at least 390 kWh when new, at 25 C cell temperature and the 3-hour rate.                                                                                                                                                     | C          |
| 5.2     | The battery shall make at least 90 percent of its energy available to the vehicle: 351 kWh when new and 280 kWh at end of warranty.                                                                                                                                                                    | C, T       |
| 5.3     | The battery shall operate on one bus at 656 V nominal, within 560 to 730 V at all loads and states of charge.                                                                                                                                                                                          | C          |
| 5.4     | The packs shall be mounted with centers of gravity within 2 in of stations -4, 98 left, 156 left, 98 right, 156 right and 300 left, in inches aft of the front axle.                                                                                                                                   | I          |
| 5.5     | The space inside the wheelchair lift envelope, right side behind the rear axle, shall contain no battery pack or high-voltage cable.                                                                                                                                                                   | I          |
| 5.6     | Each pack shall weigh no more than 1,065 lb with tray and mounts.                                                                                                                                                                                                                                      | I, C       |
| 5.7     | Each pack with its tray shall fit an envelope of 54 x 29 x 15 in.                                                                                                                                                                                                                                      | I, C       |
| 5.8     | Each pack shall deliver at least 98 kW continuously with cells at 15 to 45 C, and at least 65 kW at 0 to 10 C.                                                                                                                                                                                         | C          |
| 5.9     | Each pack shall accept at least 52 kW continuously with cells at 15 to 45 C up to 80 percent SOC, 31 kW to 90 percent, 15 kW to 95 percent and 5 kW above that.                                                                                                                                        | C          |
| 5.10    | The battery conditioning loop shall keep all cells between 15 and 45 C in service and whenever the vehicle is plugged in, at 20 F to 105 F ambient.                                                                                                                                                    | T          |
| 5.11    | The battery conditioning loop shall start without an operator, and run on station power, within 5 minutes of any cell leaving the range 15 to 45 C while plugged in.                                                                                                                                   | T          |
| 5.12    | Each pack shall be sealed to IP67 and IP6K9K.                                                                                                                                                                                                                                                          | C          |
| 5.13    | Each pack shall hold current approval to UL 2580, UN ECE R100 revision 3 and UN 38.3 at the date of manufacture.                                                                                                                                                                                       | C          |
| 5.14    | After a thermal event in any one cell, the battery shall give the driver at least 5 minutes of warning before any flame or hazardous gas enters the passenger space.                                                                                                                                   | T, C       |
| 5.15    | The SOC sent on J1939 shall run from 0 to 100 percent over the operating window, corrected for pack age, with an error of no more than 3 percentage points.                                                                                                                                            | C, T       |
| 5.16    | The energy drawn from the battery over one round trip of the route shall not exceed 118 kWh at full rider load, 20 F ambient, wind up to 10 mph and 65 mph top speed, including heat and all auxiliary loads.                                                                                          | A, T       |
| 5.17    | The vehicle shall complete two round trips of the route in succession at full rider load, starting at 100 percent SOC, and return to the yard with at least 15 percent SOC, with an end-of-warranty battery, in wind up to 15 mph at 20 F to 40 F, 40 mph at 40 F to 95 F and 25 mph at 95 F to 105 F. | A, T       |
| 5.18    | The charge inlet shall be an SAE J1772 combination inlet (CCS1) at the left rear, rated 150 kW and 250 A continuous.                                                                                                                                                                                   | I, C       |
| 5.19    | The charging system shall be at least 97 percent efficient from station output to battery at 150 kW.                                                                                                                                                                                                   | C          |
| 5.20    | The vehicle shall communicate with the station to DIN SPEC 70121 and ISO 15118-2, and hold its draw at or below the limit the station sends, within 5 s of a change.                                                                                                                                   | T, C       |
| 5.21    | The vehicle shall return at least 215 kWh to the battery in 105 minutes on a 150 kW station, starting at or below 33 percent SOC with cells at 15 to 45 C and with cabin conditioning running.                                                                                                         | T          |
| 5.22    | Charging shall restart without an operator within 2 minutes of station power returning after an interruption.                                                                                                                                                                                          | T          |
| 5.23    | The DC inlet, contactors and high-voltage cable set shall weigh no more than 188 lb.                                                                                                                                                                                                                   | I, C       |
| 5.24    | The battery controller shall record the energy discharged from each pack over its life, to within 2 percent, for reading by the customer on J1939.                                                                                                                                                     | T, C       |

**Calculated energy and state of charge (heavier rider load both ways, every stop made)**

| **Condition**                  | **Round trip, kWh** | **SOC after two round trips, new** | **SOC after two round trips, end of warranty** |
|--------------------------------|---------------------|------------------------------------|------------------------------------------------|
| 20 F, 10 mph wind              | 116                 | 33 percent                         | 16.8 percent                                   |
| 105 F, 14 mph wind             | 111                 | 36 percent                         | 20.4 percent                                   |
| 55 F, 40 mph west wind all day | 114                 | 35 percent                         | 18.8 percent                                   |

**Charging equipment at the yard that this specification relies on (furnished by the customer)**

| **Item**       | **Basis**                                                                                                                                                                                                                                |
|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Stations       | DC, CCS1, 150 kW and 250 A at the outlet, 560 to 730 V, DIN SPEC 70121 and ISO 15118-2                                                                                                                                                   |
| Outlets        | One within cable reach of each coach position, so that every coach can stay plugged in. Four positions have 480 V conduit stubs today. A station may feed two outlets                                                                    |
| Load control   | Total charging held to 251 kVA, which is 80 percent of the 600 A, 480 V main less the highest 2025 demand of 148 kVA. No increase in utility service is then needed. Five coaches at full power without control would draw about 806 kVA |
| Charging times | Overnight and in every midday layover of 30 minutes or more, under the schedule in force since 6 January 2025. B3 charges twice a day                                                                                                    |
| Priority       | B3, then B1, B2, B5 and B4. With this order each coach leaves the yard full after each midday layover, on the 20 F day and the 105 F day                                                                                                 |

#### 6 Chassis

| **No.** | **Requirement**                                                                                                                                                                      | **Verify** |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| 6.1     | The steering gear shall be power assisted by an electric pump and need no more than 16 lbf at the rim for a lock-to-lock turn at rest on dry asphalt at the front GAWR of 13,220 lb. | T          |
| 6.2     | With the steering pump stopped and the vehicle rolling, the driver shall be able to steer to a controlled stop with no more than 50 lbf at the rim.                                  | T          |
| 6.3     | The service brakes shall be full air, drum, dual circuit, with antilock control, and meet 49 CFR 571.121 at GVWR.                                                                    | T          |
| 6.4     | An electronic stability control system shall be fitted that meets 49 CFR 571.136 at GVWR.                                                                                            | T, C       |
| 6.5     | The air compressor shall be electric and raise both reservoirs from 85 to 100 psi in 25 s or less.                                                                                   | T          |
| 6.6     | The air dryer shall be heated and purge on each compressor unload.                                                                                                                   | I          |
| 6.7     | The spring parking brake shall hold the vehicle at GVWR on a 20 percent grade, facing up and down.                                                                                   | T          |
| 6.8     | The rear suspension shall be air, with one height control valve per side and a dash dump switch interlocked to the parking brake.                                                    | I, T       |
| 6.9     | Tires shall be 11R22.5 load range H, rated at least 6,610 lb single and 6,005 lb dual at 120 psi cold and at least 75 mph.                                                           | I, C       |
| 6.10    | Tires shall be rated at or above the GAWR of the axle they support at the placarded cold pressure.                                                                                   | I, A       |
| 6.11    | Wheels shall be 22.5 x 8.25 steel, hub piloted, rated at least 7,300 lb at 120 psi.                                                                                                  | I, C       |

#### 7 Body

| **No.** | **Requirement**                                                                                                                                         | **Verify** |
|---------|---------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| 7.1     | The body shall seat 36 riders facing forward and one driver, with no standing riders.                                                                   | I          |
| 7.2     | Each rider seat shall have a lap and shoulder belt meeting 49 CFR 571.208, .209 and .210.                                                               | C, I       |
| 7.3     | Seat pitch shall be at least 30 in, and the aisle at least 16 in wide.                                                                                  | I          |
| 7.4     | Roof, sidewall and floor structure shall be welded 6061-T6 aluminum tube isolated from the steel frame at each mount.                                   | I          |
| 7.5     | The body shall meet 49 CFR 571.227 with the roof climate unit and all six battery packs installed.                                                      | A, C       |
| 7.6     | Emergency exits shall provide the opening area and release forces required by 49 CFR 571.217 for 37 persons.                                            | A, T       |
| 7.7     | Interior materials shall meet 49 CFR 571.302.                                                                                                           | C          |
| 7.8     | Floor covering shall be slip resistant, with yellow nosings on every step.                                                                              | I          |
| 7.9     | The body shall admit no water in a 30-minute spray test at 5 gal/min per nozzle.                                                                        | T          |
| 7.10    | With all openings closed, no visible dust shall collect inside after a 10-mile run on a graded gravel road behind another vehicle.                      | T          |
| 7.11    | Interior noise at the driver's ear shall not exceed 80 dB(A) at 65 mph, with climate control on.                                                        | T          |
| 7.12    | A side impact guard shall cover the full length of each outboard pack between the axles, with at least 1 in of clear space between guard and pack case. | I          |
| 7.13    | A sealed steel or aluminum barrier shall separate each battery bay from the passenger space, with no opening over 0.04 in.                              | I          |

#### 8 Accessibility

| **No.** | **Requirement**                                                                                                                                              | **Verify** |
|---------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| 8.1     | A power lift rated at least 800 lb shall be fitted at the right rear, centered within 2 in of station 284, with a clear door opening of at least 68 in high. | I, C       |
| 8.2     | The lift and its installation shall meet 49 CFR 571.403 and 571.404.                                                                                         | C, T       |
| 8.3     | The lift shall work only with the parking brake set, the drive in neutral and the vehicle at 0 mph.                                                          | T          |
| 8.4     | The lift shall complete at least 10 loaded cycles from the 12 V batteries with the high-voltage system off.                                                  | T          |
| 8.5     | The lift shall have a manual back-up that one person can operate to raise and lower an occupied platform.                                                    | T          |
| 8.6     | Two wheelchair positions, each 30 x 48 in, shall be provided by folding rows 8 and 9 on the right side, with the loss of no more than 4 seats.               | I          |
| 8.7     | Each wheelchair position shall have a four-point securement system and a separate rider lap and shoulder belt.                                               | I, C       |

#### 9 Climate control

Design basis: Red Canyon HP-60R roof heat pump. Cabin temperature is the mean of readings at seated head height in rows 1, 5 and 9.

| **No.** | **Requirement**                                                                                                                                             | **Verify** |
|---------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| 9.1     | The climate unit shall be a reversible heat pump with a heating capacity of at least 55,000 BTU/h at 20 F.                                                  | C          |
| 9.2     | The climate unit shall have a cooling capacity of at least 60,000 BTU/h at 105 F.                                                                           | C          |
| 9.3     | The climate unit shall draw an average of no more than 6.5 kW while holding 68 F at 20 F ambient, with 36 riders and door openings at each end of the run.  | C, T       |
| 9.4     | The climate unit shall draw an average of no more than 7.7 kW while holding 78 F at 105 F ambient, with 36 riders and door openings at each end of the run. | C, T       |
| 9.5     | The climate unit shall heat at outside temperatures down to -5 F.                                                                                           | C          |
| 9.6     | The climate unit shall run at 560 to 730 V DC and weigh no more than 548 lb.                                                                                | C, I       |
| 9.7     | The cabin shall be at 68 F or more at 20 F ambient when the first rider boards, after no more than 40 minutes of heating on station power from a 20 F soak. | T          |
| 9.8     | The cabin shall stay between 68 F and 76 F at 20 F ambient with 36 riders, throughout a round trip.                                                         | T          |
| 9.9     | The cabin shall be at 78 F or less at 105 F ambient when the first rider boards, after no more than 40 minutes of cooling on station power.                 | T          |
| 9.10    | The cabin shall stay at 78 F or less at 105 F ambient in full sun with 36 riders, throughout a round trip.                                                  | T          |
| 9.11    | The driver or a timer shall be able to start cabin conditioning on station power up to 60 minutes before departure.                                         | T          |
| 9.12    | The windshield defroster shall be electric, rated at least 5 kW, and meet 49 CFR 571.103.                                                                   | T, C       |
| 9.13    | No heater or other device that burns fuel shall be fitted.                                                                                                  | I          |

#### 10 Electrical

"High voltage" means the traction system, 560 to 730 V DC, and anything connected to it.

| **No.** | **Requirement**                                                                                                                                                 | **Verify** |
|---------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------|------------|
| 10.1    | The 12 V system shall be fed by a DC-DC converter of at least 6 kW with three group 31 AGM batteries.                                                           | I, C       |
| 10.2    | A manual battery disconnect shall isolate all 12 V loads except the clock, the battery controller and the battery gas and heat detectors.                       | I, T       |
| 10.3    | Body functions shall run on a multiplex system on SAE J1939, with the rear climate blowers and the lift enabled by the drive-ready or station-connected signal. | T          |
| 10.4    | Exterior lighting shall be LED and meet 49 CFR 571.108.                                                                                                         | C, I       |
| 10.5    | The high-voltage system shall meet 49 CFR 571.305a for vehicles over 10,000 lb GVWR.                                                                            | A, T, C    |
| 10.6    | High-voltage isolation from the chassis shall be at least 500 ohms per volt at all times, measured to ISO 6469-3.                                               | T          |
| 10.7    | An isolation monitor shall warn the driver within 10 s when isolation falls below 500 ohms per volt.                                                            | T          |
| 10.8    | The resistance between any exposed conductive high-voltage enclosure and the chassis shall be no more than 0.1 ohm.                                             | T          |
| 10.9    | High-voltage parts shall be protected against contact to IPXXD inside the passenger space and IPXXB elsewhere.                                                  | I, C       |

… (the rest is in the original file)
