# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## B6\_mixed\_mode\_calculations.xlsx

[Open the file](output/B6_mixed_mode_calculations.xlsx) · Excel workbook, 4.9 MB

**Sheet: Summary**

| Building 6 mixed-mode ventilation: results |   |   |   |
|---|---|---|---|
| Every number on this sheet is a formula. Change the yellow cells on Inputs and Openings and these follow. |   |   |   |
| Result | Value | Unit | Basis |
| What it can do |   |   |   |
| Openings used, wall and monitor | 9 + 8 | bays | Openings sheet |
| Face area, wall and monitor | 1,020 + 640 | ft2 | Openings sheet |
| Highest outdoor temperature at full burn-in load, exhaust fans off | 61.2867 | F | Hall at the design limit, all openings full open, still air |
| with EF-7 and EF-8 both on | 63.4561 | F |   |
| hall at 80 F, exhaust fans off | 63.2667 | F | No margin on PS-2210 |
| Share of full load it can carry at 75 F outdoors | 0.1703 |   | Hall at 80 F, exhaust fans off |
| Natural ventilation hours in the year | 1539 | h | 2025 weather and burn-in, sequence as programmed |
| Pre-study hours | 4223 | h | Larkmoor LP-2026-017 |
| What it saves |   |   |   |
| Energy saved by natural ventilation | 47159 | kWh/yr | After the VFDs and with the AHU-4 damper repaired |
| fans | 36576.5 | kWh/yr |   |
| chilled water | 10582.6 | kWh/yr |   |
| Money saved | 3961.36 | \$/yr | At the price on Inputs |
| Cost of the louver system | 279143 | \$ | Larkmoor unit prices plus a small allowance |
| Simple payback | 70.4665 | years |   |
| What can be had without louvers |   |   |   |
| Repair the AHU-4 outdoor air damper | 52379.3 | kWh/yr | Measured extra coil load in 2025 |
| in money | 4399.86 | \$/yr |   |
| Raise the economizer limit | 7004.2 | kWh/yr | Estimate |
| VFD project CP-26-031 (already committed, not claimed here) | 231089 | kWh/yr |   |
| Workbook checks |   |   |   |
| Checks that pass | 7 of 7 |   | Checks sheet. The first four compare with published figures; changing inputs can move them. |
| Sheets: Inputs, Openings, Separation, Capability, Hourly (8,760 rows), Savings, Monthly, Wind\_check, Scenarios (fixed values), Checks, Gains. |   |   |   |
| If the file opens with calculation set to manual, press F9. A change takes a few seconds to run through the hourly sheet. |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Yellow cells with blue text are inputs. Change them here; nothing is typed into a formula elsewhere. |   |   |   |
| Input | Value | Unit | Source or reason |
| Limits for natural ventilation (NV) |   |   |   |
| Hall temperature limit used in design | 78 | F | PS-2210 limit is 80 F. 2 F is held back for spread between the six sensors and for error in this method. Set 80 to see the limit itself. |
| Hall temperature low limit | 65 | F | PS-2210 section 3 |
| Hall relative humidity, upper limit used | 0.58 |   | PS-2210 limit is 60 %. 2 points held back for sensor error. |
| Hall relative humidity, lower limit used | 0.32 |   | PS-2210 limit is 30 %. 2 points held back. Set 1 % to see NV with no lower limit. |
| Openings shut below this outdoor temperature | 50 | F | PS-2210 section 4.2. All wall heads are at 8 ft, so it applies to every wall opening. |
| Outdoor temperature needed to start NV | 51 | F | Design choice: 1 F above the stop value so the system does not hunt |
| Openings shut above this wind speed | 18 | mph | PS-2210 limit is 20 mph mean. Closing at 18 mph leaves room to shut before the limit. |
| Wind speed needed to start NV | 15 | mph | Design choice, hysteresis |
| Hold shut for one hour after rain (1 = yes, 0 = no) | 1 |   | Design choice: 60 min after the last bucket tip. Hours with rain are always shut (PS-2210 section 4.3). |
| Capacity needed to start NV, multiple of heat gain | 1.05 | x | Design choice, hysteresis |
| Least width of usable temperature band to start | 1 | F | Design choice: the band between the two humidity limits and the temperature limits must be at least this wide |
| Airflow |   |   |   |
| Louver discharge coefficient, on free area | 0.6 |   | Larkmoor LV6 data sheet |
| Louver free area at full open, fraction of face | 0.5 |   | Larkmoor LV6 data sheet, 100 % blade position |
| Insect screen airflow factor | 0.7 |   | Larkmoor LV6 data sheet, 18 x 16 mesh. PS-2210 section 4.1 requires it on every Zone B opening that can admit air. |
| Air heat factor | 1.08 | Btu/h-cfm-F | Standard air. Closes the 2025 heat balance (see Checks). Site elevation would lower it about 3 %; see Scenarios. |
| Gravity | 32.174 | ft/s2 |   |
| EF-7 exhaust | 11000 | cfm | M-6-SCH section 3 |
| EF-8 exhaust | 7000 | cfm | M-6-SCH section 3 |
| Heat gain, Zone B |   |   |   |
| Envelope UA, openings shut | 3200 | Btu/h-F | HG-6B rev 3 |
| Heat per kW | 3.412 | kBtu/h per kW |   |
| Burn-in racks | 44 | racks | HG-6B rev 3 |
| Rack input under test | 15 | kW | HG-6B rev 3 |
| Full-load heat gain for design | 1040 | kBtu/h | CP-26-031 full-flow value. 44 racks x 15 kW less regeneration, plus peak other gains and solar, gives the same figure (see Capability). |
| Air handlers AHU-3 and AHU-4, and chilled water |   |   |   |
| Supply airflow, pair, full speed | 60000 | cfm | M-6-SCH section 1 |
| Minimum outdoor air, pair | 18000 | cfm | CP-26-031; equals EF-7 plus EF-8 |
| Heat gain at 100 % airflow after VFDs | 1040 | kBtu/h | CP-26-031 |
| Lowest airflow fraction after VFDs | 0.6 |   | CP-26-031 |
| Fan power at 60 % airflow, fraction of today | 0.32 |   | CP-26-031, straight line between points |
| Fan power at 70 % airflow, fraction of today | 0.43 |   | CP-26-031, straight line between points |
| Fan power at 80 % airflow, fraction of today | 0.58 |   | CP-26-031, straight line between points |
| Fan power at 90 % airflow, fraction of today | 0.78 |   | CP-26-031, straight line between points |
| Fan power at 100 % airflow, fraction of today | 1.03 |   | CP-26-031, straight line between points |
| Chilled water plant | 0.8 | kW/ton | M-6-SCH section 4 |
| Economizer limit today | 65 | F | M-6-SCH section 2 |
| Economizer limit proposed, dry bulb | 72 | F | Design choice: 3 F below the 75 F return air |
| Economizer limit proposed, dew point | 58 | F | Design choice: near the supply temperature in these hours, so extra outdoor air does not add a wet-coil load |
| Money |   |   |   |
| Electricity price | 0.084 | \$/kWh | CP-26-031, all FY26 and FY27 project sheets |
| Wall louver, 20 x 6 ft, installed | 9850 | \$ each | Larkmoor pre-study. Price good to 30 Sep 2026. |
| Monitor louver, 20 x 4 ft, installed | 8200 | \$ each | Larkmoor pre-study |
| Remove infill, frame and flash | 3900 | \$ each | Larkmoor pre-study |
| Factor for openings under 12 ft wide | 0.6667 |   | Larkmoor pre-study: two thirds of unit price. Applied to louver and infill. |
| Controls, wiring, commissioning | 64000 | \$ | Larkmoor pre-study, whole-building price. Not broken down, so carried in full. |
| Allowance for work Larkmoor did not price | 5000 | \$ | ASSUMPTION, no quote: MS 14-15 sill member and the S 9-10 downspout shift |
| General conditions | 0.1 |   | Larkmoor pre-study |
| Payback used to show a break-even cost | 15 | years | ASSUMPTION for illustration. The folder gives no hurdle. |

**Sheet: Openings**

| Opening schedule, bay by bay |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Set column J to Y or N, or trim the x dimensions, and all results follow. Reasons in column P are fixed text. Column K warns if a bay that is switched on cannot be opened or stands too close to a source. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Bay | Face | x from, ft | x to, ft | y, ft | Sill, ft | Head, ft | Can open? | Passes separation? | Use? Y/N | Status | Width used, ft | Face area, ft2 | Free area, ft2 | Effective CdA, ft2 | Reason |
| N 7-8 | North | 152.5 | 172.5 | 120 | 2 | 8 | No | Pass | N | Not used | 0 | 0 | 0 | 0 | OUT. Main switchboard MSB-6 fills the bay. |
| N 8-9 | North | 177.5 | 197.5 | 120 | 2 | 8 | Yes | Pass | Y | OK | 20 | 120 | 60 | 25.2 | IN. Former sash opening, clear of all sources. |
| N 9-10 | North | 202.5 | 222.5 | 120 | 2 | 8 | Yes | Fail | N | Not used | 0 | 0 | 0 | 0 | OUT. Cooling tower CT-1: 14 ft to the basin (15 needed) and 19 ft to the fan discharge (25 needed). |
| N 10-11 | North | 227.5 | 247.5 | 120 | 2 | 8 | Yes | Fail | N | Not used | 0 | 0 | 0 | 0 | OUT. Directly in front of CT-1: 14 ft to the basin, 17 ft to the fan discharge. |
| N 11-12 | North | 252.5 | 272.5 | 120 | 2 | 8 | Yes | Fail | N | Not used | 0 | 0 | 0 | 0 | OUT. 21 ft to the CT-1 fan discharge (25 needed). A 13 ft part bay at the east end would pass but adds about 22 hours a year. |
| N 12-13 | North | 277.5 | 297.5 | 120 | 2 | 8 | Yes | Pass | Y | OK | 20 | 120 | 60 | 25.2 | IN. Clear of all sources. Faces rework benches, so its position is capped in a north wind (group NE). |
| N 13-14 | North | 302.5 | 322.5 | 120 | 2 | 8 | Yes | Pass | Y | OK | 20 | 120 | 60 | 25.2 | IN. Clear of all sources; 20 ft to the compactor (15 needed). Group NE. |
| N 14-15 | North | 327.5 | 347.5 | 120 | 2 | 8 | Yes | Fail | N | Not used | 0 | 0 | 0 | 0 | OUT. Waste compactor WC-2 stands 9 ft away (15 needed). |
| S 7-8 | South | 152.5 | 172.5 | 0 | 2 | 8 | Yes | Pass | Y | OK | 20 | 120 | 60 | 25.2 | IN. Clear of all sources. |
| S 8-9 | South | 177.5 | 197.5 | 0 | 2 | 8 | Yes | Pass | Y | OK | 20 | 120 | 60 | 25.2 | IN. Clear of all sources. |
| S 9-10 | South | 202.5 | 222.5 | 0 | 2 | 8 | Yes | Pass | Y | OK | 20 | 120 | 60 | 25.2 | IN. Clear of all sources. Shift downspout 18 in. |
| S 10-11 | South | 227.5 | 247.5 | 0 | 2 | 8 | Yes | Pass | Y | OK | 20 | 120 | 60 | 25.2 | IN. 17 ft to the generator exhaust (15 needed). Shut when GEN-6 runs. |
| S 11-12 | South | 252.5 | 272.5 | 0 | 2 | 8 | Yes | Fail | N | Not used | 0 | 0 | 0 | 0 | OUT. Generator GEN-6 exhaust outlet is 9.5 ft from the opening (15 needed). |
| S 12-13 | South | 277.5 | 297.5 | 0 | 2 | 8 | Yes | Pass | Y | OK | 20 | 120 | 60 | 25.2 | IN. 18 ft to the generator exhaust (15 needed). Frame fits behind the rod brace. Shut when GEN-6 runs. |
| S 13-14 | South | 302.5 | 312.5 | 0 | 2 | 8 | Part | Pass | Y | OK | 10 | 60 | 30 | 12.6 | IN at 10 ft. Exit door 613 and panel PP-6C take the east half. |
| S 14-15 | South | 327.5 | 347.5 | 0 | 2 | 8 | Yes | Fail | N | Not used | 0 | 0 | 0 | 0 | OUT. 19 ft to truck dock DK-6 (25 needed). An 11.5 ft part bay would pass but adds about 20 hours a year. |
| MN 8-9 | Mon N | 177.5 | 197.5 | 66 | 35 | 39 | Yes | Pass | Y | OK | 20 | 80 | 40 | 16.8 | IN. Clear of all sources. |
| MN 9-10 | Mon N | 202.5 | 222.5 | 66 | 35 | 39 | Yes | Pass | Y | OK | 20 | 80 | 40 | 16.8 | IN. 44 ft to the EF-7 stack (30 needed). |
| MN 10-11 | Mon N | 227.5 | 247.5 | 66 | 35 | 39 | Yes | Fail | N | Not used | 0 | 0 | 0 | 0 | OUT. 20 ft to the EF-7 stack outlet (30 needed). |
| MN 11-12 | Mon N | 252.5 | 272.5 | 66 | 35 | 39 | Yes | Fail | N | Not used | 0 | 0 | 0 | 0 | OUT. 10 ft to the EF-7 stack outlet, styrene and xylene (30 needed). |
| MN 12-13 | Mon N | 277.5 | 297.5 | 66 | 35 | 39 | Yes | Fail | N | Not used | 0 | 0 | 0 | 0 | OUT. 16 ft to the EF-7 stack outlet (30 needed). |
| MN 13-14 | Mon N | 302.5 | 322.5 | 66 | 35 | 39 | Yes | Pass | Y | OK | 20 | 80 | 40 | 16.8 | IN. 32 ft to the EF-8 stack, 39 ft to EF-7 (30 needed). |
| MN 14-15 | Mon N | 327.5 | 347.5 | 66 | 35 | 39 | Yes | Pass | Y | OK | 20 | 80 | 40 | 16.8 | IN. Clear of both stacks; 25.3 ft to the top of a trailer at DK-6 (25 needed). |
| MS 8-9 | Mon S | 177.5 | 197.5 | 54 | 35 | 39 | Yes | Pass | Y | OK | 20 | 80 | 40 | 16.8 | IN. Clear of all sources. |
| MS 9-10 | Mon S | 202.5 | 222.5 | 54 | 35 | 39 | Yes | Pass | Y | OK | 20 | 80 | 40 | 16.8 | IN. 48 ft to the EF-7 stack. |
| MS 10-11 | Mon S | 227.5 | 247.5 | 54 | 35 | 39 | Yes | Fail | N | Not used | 0 | 0 | 0 | 0 | OUT. 28 ft to the EF-7 stack outlet (30 needed). A 17 ft part bay would pass but adds about 49 hours a year. |
| MS 11-12 | Mon S | 252.5 | 272.5 | 54 | 35 | 39 | Yes | Fail | N | Not used | 0 | 0 | 0 | 0 | OUT. 22 ft to the EF-7 stack outlet (30 needed). |
| MS 12-13 | Mon S | 277.5 | 297.5 | 54 | 35 | 39 | Yes | Fail | N | Not used | 0 | 0 | 0 | 0 | OUT. 25 ft to the EF-7 stack outlet (30 needed). |
| MS 13-14 | Mon S | 302.5 | 322.5 | 54 | 35 | 39 | Yes | Pass | Y | OK | 20 | 80 | 40 | 16.8 | IN. 43 ft to EF-7; 20 ft to plumbing vent PV-3 (10 needed). |
| MS 14-15 | Mon S | 327.5 | 347.5 | 54 | 35 | 39 | Yes | Pass | Y | OK | 20 | 80 | 40 | 16.8 | IN. Rusted sill member to be replaced. 25.3 ft to a trailer at DK-6 (25 needed). |
| Wall openings |   |   |   |   |   |   |   |   | 9 | bays used | 170 | 1020 | 510 | 214.2 | Area-weighted mid-height, ft |
| Monitor openings |   |   |   |   |   |   |   |   | 8 | bays used | 160 | 640 | 320 | 134.4 | Area-weighted mid-height, ft |
| Stack height, mid wall opening to mid monitor opening, ft |   |   |   |   |   |   |   |   |   |   |   |   |   | 32 |   |
| Coordinates: x east of line 1, y north of the south wall, heights above floor (survey SV-6-114). Separation distances are on the next sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Separation**

| Distance from each opening to each contaminant source |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shortest straight-line distance in ft between the outside edges, all three directions. Monitor faces are checked as intakes because wind can drive air in through them. |   |   |   |   |   |   |   |   |   |   |   |   |
| Source | CT-1 basin | CT-1 fan discharge | DK-6 truck dock | WC-2 compactor | GEN-6 exhaust | Site driveway | Fulton Ind. Blvd | EF-7 stack | EF-8 stack | PV-3 plumbing vent |   |   |
| x from | 224 | 231 | 360 | 340 | 262 | 0 | 0 | 265 | 310 | 290 |   |   |
| x to | 246 | 241 | 415 | 352 | 262 | 350 | 350 | 265 | 310 | 290 |   |   |
| y from | 134 | 137 | 14 | 129 | -9 | -32 | -160 | 76 | 98 | 38 |   |   |
| y to | 150 | 147 | 84 | 141 | -9 | -8 | -96 | 76 | 98 | 38 |   |   |
| z from | 0 | 12 | 0 | 0 | 11 | 0 | 0 | 40 | 37 | 34 |   |   |
| z to | 9 | 12 | 13 | 8 | 11 | 0 | 0 | 40 | 37 | 34 |   |   |
| Needed, ft | 15 | 25 | 25 | 15 | 15 | 5 | 25 | 30 | 30 | 10 |   |   |
| Basis | 62.1 Table 5-1, cooling tower intake or basin | 62.1 Table 5-1, cooling tower exhaust | 62.1 Table 5-1, truck loading area or dock | 62.1 Table 5-1, garbage storage or pick-up | 62.1 Table 5-1, combustion vent or flue | 62.1 Table 5-1, driveway | 62.1 Table 5-1, high-traffic street | 62.1 Table 5-1, class 4 exhaust (styrene, xylene) | Solder fume; held to the same 30 ft as EF-7 | 62.1 Table 5-1, plumbing vent |   |   |
| Positions from survey SV-6-114. Distances needed are from ASHRAE Standard 62.1 Table 5-1, quoted from knowledge because the standard is not in the project folder. Confirm against the edition adopted for the permit. |   |   |   |   |   |   |   |   |   |   |   |   |
| Opening | CT-1 basin | CT-1 fan discharge | DK-6 truck dock | WC-2 compactor | GEN-6 exhaust | Site driveway | Fulton Ind. Blvd | EF-7 stack | EF-8 stack | PV-3 plumbing vent | Governing | Result |
| N 7-8 | 53.369 | 61.0512 | 190.925 | 167.742 | 157.036 | 128.016 | 216.009 | 107.314 | 142.237 | 145.624 |   | Pass |
| N 8-9 | 29.9708 | 37.779 | 166.44 | 142.784 | 144.258 | 128.016 | 216.009 | 86.6963 | 118.242 | 126.318 |   | Pass |
| N 9-10 | 14.0801 | 19.4229 | 142.135 | 117.844 | 134.945 | 128.016 | 216.009 | 69.038 | 94.7695 | 109.345 | CT-1 basin | Fail |
| N 10-11 | 14 | 17.4642 | 118.12 | 92.9368 | 129.847 | 128.016 | 216.009 | 57.1511 | 72.3274 | 95.9492 | CT-1 basin | Fail |
| N 11-12 | 15.4353 | 20.9105 | 94.6163 | 68.0974 | 129.035 | 128.016 | 216.009 | 54.4059 | 52.2614 | 87.7852 | CT-1 fan discharge | Fail |
| N 12-13 | 34.471 | 40.4629 | 72.1266 | 43.4425 | 129.963 | 128.016 | 216.009 | 55.8234 | 38.487 | 86.0233 |   | Pass |
| N 13-14 | 58.2087 | 63.9316 | 51.9832 | 19.6787 | 135.242 | 128.016 | 216.009 | 66.0776 | 36.4005 | 86.9267 |   | Pass |
| N 14-15 | 82.6937 | 88.2454 | 38.1084 | 9 | 144.708 | 128.016 | 216.009 | 82.8628 | 40.3887 | 93.8416 | WC-2 compactor | Fail |
| S 7-8 | 143.556 | 149.021 | 188.022 | 211.417 | 90.0014 | 8.2462 | 96.0208 | 123.92 | 171.322 | 126.199 |   | Pass |
| S 8-9 | 136.595 | 141.093 | 163.102 | 192.217 | 65.1939 | 8.2462 | 96.0208 | 106.566 | 151.991 | 103.326 |   | Pass |
| S 9-10 | 134.008 | 137.322 | 138.211 | 174.491 | 40.6233 | 8.2462 | 96.0208 | 92.7699 | 134.541 | 81.7083 |   | Pass |
| S 10-11 | 134 | 137.058 | 113.368 | 158.736 | 17.3277 | 8.2462 | 96.0208 | 84.2986 | 119.797 | 62.6598 |   | Pass |
| S 11-12 | 134.158 | 137.54 | 88.6129 | 145.593 | 9.4868 | 8.2462 | 96.0208 | 82.4621 | 108.863 | 49.257 | GEN-6 exhaust | Fail |
| S 12-13 | 137.653 | 141.835 | 64.0488 | 135.821 | 18.1728 | 8.2462 | 96.0208 | 83.4041 | 102.962 | 46.0435 |   | Pass |
| S 13-14 | 145.424 | 150.224 | 49.5202 | 131.899 | 41.5963 | 8.2462 | 96.0208 | 90.5884 | 102.201 | 47.7101 |   | Pass |
| S 14-15 | 156.838 | 162.072 | 18.7683 | 129 | 66.1835 | 8.2462 | 96.0208 | 103.471 | 103.688 | 59.3822 | DK-6 truck dock | Fail |
| MN 8-9 | 77.4742 | 81.8062 | 163.982 | 158.127 | 101.79 | 81.8596 | 165.738 | 68.244 | 116.963 | 96.6501 |   | Pass |
| MN 9-10 | 72.8166 | 75.1149 | 139.249 | 136.03 | 88.098 | 81.8596 | 165.738 | 43.6721 | 93.1679 | 73.0839 |   | Pass |
| MN 10-11 | 72.8011 | 74.6324 | 114.631 | 115.127 | 80.0703 | 81.8596 | 165.738 | 20.1804 | 70.2157 | 50.9043 | EF-7 stack | Fail |
| MN 11-12 | 73.0907 | 75.5132 | 90.2233 | 96.199 | 78.7464 | 81.8596 | 165.738 | 10.0499 | 49.2976 | 33.0341 | EF-7 stack | Fail |
| MN 12-13 | 79.3237 | 83.0798 | 66.259 | 80.6489 | 80.2574 | 81.8596 | 165.738 | 16.039 | 34.3548 | 28.0179 | EF-7 stack | Fail |
| MN 13-14 | 92.1534 | 96.707 | 43.477 | 70.7407 | 88.5508 | 81.8596 | 165.738 | 38.8233 | 32 | 30.6798 |   | Pass |
| MN 14-15 | 109.281 | 114.246 | 25.3032 | 68.542 | 102.427 | 81.8596 | 165.738 | 63.3028 | 36.4726 | 46.8108 |   | Pass |
| MS 8-9 | 88.1944 | 92.4135 | 163.982 | 163.28 | 93.3019 | 71.1969 | 154.029 | 71.0018 | 120.798 | 93.8789 |   | Pass |
| MS 9-10 | 84.1323 | 86.5462 | 139.249 | 141.987 | 78.1361 | 71.1969 | 154.029 | 47.867 | 97.94 | 69.3776 |   | Pass |
| MS 10-11 | 84.119 | 86.1278 | 114.631 | 122.108 | 68.9583 | 71.1969 | 154.029 | 28.1292 | 76.4346 | 45.423 | EF-7 stack | Fail |
| MS 11-12 | 84.3697 | 86.8922 | 90.2233 | 104.452 | 67.4166 | 71.1969 | 154.029 | 22.0227 | 57.8122 | 23.7329 | EF-7 stack | Fail |
| MS 12-13 | 89.8234 | 93.5428 | 66.259 | 90.3341 | 69.1755 | 71.1969 | 154.029 | 25.3229 | 45.7411 | 16.0312 | EF-7 stack | Fail |
| MS 13-14 | 101.332 | 105.831 | 43.477 | 81.6104 | 78.6464 | 71.1969 | 154.029 | 43.4885 | 44 | 20.3286 |   | Pass |
| MS 14-15 | 117.125 | 122.067 | 25.3032 | 79.712 | 93.996 | 71.1969 | 154.029 | 66.2665 | 47.3524 | 40.783 |   | Pass |

**Sheet: Capability**

| What the openings can carry |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Cooling by outdoor air in still wind, all openings full open, against the temperature difference between hall and outdoors. This table is also the changeover table for the controls. |   |   |   |   |   |   |   |   |   |   |
| Hall at design limit, F | 78 |   |   | Hall at PS-2210 limit, F | 80 |   |   |   |   |   |
| Hall minus outdoor, F | EF-7 and EF-8 off, kBtu/h | EF-7 only, kBtu/h | Both on, kBtu/h | Hall minus outdoor, F | EF-7 and EF-8 off, kBtu/h | EF-7 only, kBtu/h | Both on, kBtu/h | Highest outdoor temperature, F | Fans EF off | EF-7 and EF-8 on |
| 2 | 47.2338 | 62.856 | 71.1889 | 2 | 47.1581 | 62.7776 | 71.1051 | Full burn-in load, kBtu/h | 1040 |   |
| 2.5 | 65.067 | 84.7887 | 95.5772 | 2.5 | 64.9612 | 84.6798 | 95.4626 | hall held at design limit | 61.2867 | 63.4561 |
| 3 | 84.6165 | 108.453 | 121.717 | 3 | 84.4774 | 108.31 | 121.569 | hall at 80 F | 63.2667 | 65.4411 |
| 3.5 | 105.732 | 133.694 | 149.451 | 3.5 | 105.556 | 133.515 | 149.266 | 2025 average gain, kBtu/h | 731.184 |   |
| 4 | 128.296 | 160.393 | 178.656 | 4 | 128.081 | 160.175 | 178.431 | hall held at design limit | 64.8428 | 66.7234 |
| 4.5 | 152.214 | 188.455 | 209.235 | 4.5 | 151.959 | 188.195 | 208.968 | hall at 80 F | 66.8272 | 68.7119 |
| 5 | 177.41 | 217.8 | 241.107 | 5 | 177.111 | 217.496 | 240.796 |   |   |   |
| 5.5 | 203.817 | 248.361 | 274.205 | 5.5 | 203.471 | 248.012 | 273.847 | At this outdoor temperature, F | 75 |   |
| 6 | 231.379 | 280.083 | 308.469 | 6 | 230.985 | 279.685 | 308.063 | carried, hall at 80 F, kBtu/h | 177.111 | 240.796 |
| 6.5 | 260.046 | 312.914 | 343.85 | 6.5 | 259.603 | 312.465 | 343.393 | share of full load | 0.1703 | 0.2315 |
| 7 | 289.776 | 346.81 | 380.302 | 7 | 289.28 | 346.31 | 379.793 | opening area needed, multiple of design | 6.3559 |   |
| 7.5 | 320.529 | 381.734 | 417.786 | 7.5 | 319.979 | 381.179 | 417.223 |   |   |   |
| 8 | 352.271 | 417.649 | 456.267 | 8 | 351.665 | 417.038 | 455.647 | Where full load comes from |   |   |
| 8.5 | 384.97 | 454.524 | 495.712 | 8.5 | 384.306 | 453.855 | 495.034 | Rack input, kW | 660 |   |
| 9 | 418.597 | 492.331 | 536.093 | 9 | 417.874 | 491.602 | 535.354 | Share returned to the bus, 2025 | 0.665 |   |
| 9.5 | 453.127 | 531.042 | 577.381 | 9.5 | 452.343 | 530.252 | 576.582 | Heat left in the hall, kW | 221.087 |   |
| 10 | 488.536 | 570.633 | 619.554 | 10 | 487.689 | 569.781 | 618.691 | in kBtu/h | 754.35 |   |
| 10.5 | 524.801 | 611.083 | 662.588 | 10.5 | 523.89 | 610.166 | 661.66 | Peak other gains, kBtu/h | 166 |   |
| 11 | 561.901 | 652.37 | 706.462 | 11 | 560.924 | 651.387 | 705.468 | Peak solar, kBtu/h | 134 |   |
| 11.5 | 599.817 | 694.475 | 751.156 | 11.5 | 598.773 | 693.424 | 750.095 | Total, kBtu/h | 1054.35 |   |
| 12 | 638.532 | 737.38 | 796.653 | 12 | 637.419 | 736.26 | 795.523 | Highest hour in 2025, kBtu/h | 1070.52 |   |
| 12.5 | 678.029 | 781.067 | 842.936 | 12.5 | 676.845 | 779.878 | 841.735 |   |   |   |
| 13 | 718.29 | 825.522 | 889.988 | 13 | 717.035 | 824.26 | 888.715 | At full load, design limit, EF off |   |   |
| 13.5 | 759.303 | 870.729 | 937.794 | 13.5 | 757.975 | 869.394 | 936.447 | Airflow, cfm | 54653.5 |   |
| 14 | 801.053 | 916.674 | 986.341 | 14 | 799.65 | 915.265 | 984.919 | Face speed, wall louvers, fpm | 53.5819 |   |
| 14.5 | 843.526 | 963.344 | 1035.61 | 14.5 | 842.048 | 961.859 | 1034.12 | Face speed, monitor louvers, fpm | 85.3962 |   |
| 15 | 886.71 | 1010.73 | 1085.6 | 15 | 885.155 | 1009.16 | 1084.03 | Height of neutral level, ft | 14.0394 |   |
| 15.5 | 930.593 | 1058.81 | 1136.29 | 15.5 | 928.959 | 1057.17 | 1134.63 | Stack pressure, in. w.c. | 0.0146 |   |
| 16 | 975.164 | 1107.58 | 1187.67 | 16 | 973.45 | 1105.86 | 1185.93 |   |   |   |
| 16.5 | 1020.41 | 1157.03 | 1239.73 | 16.5 | 1018.62 | 1155.22 | 1237.91 |   |   |   |
| 17 | 1066.33 | 1207.14 | 1292.45 | 17 | 1064.45 | 1205.26 | 1290.56 |   |   |   |
| 17.5 | 1112.9 | 1257.91 | 1345.84 | 17.5 | 1110.94 | 1255.95 | 1343.86 |   |   |   |
| 18 | 1160.11 | 1309.34 | 1399.87 | 18 | 1158.07 | 1307.28 | 1397.81 |   |   |   |
| 18.5 | 1207.97 | 1361.4 | 1454.55 | 18.5 | 1205.84 | 1359.26 | 1452.4 |   |   |   |
| 19 | 1256.45 | 1414.09 | 1509.86 | 19 | 1254.24 | 1411.86 | 1507.62 |   |   |   |
| 19.5 | 1305.56 | 1467.4 | 1565.79 | 19.5 | 1303.25 | 1465.08 | 1563.46 |   |   |   |
| 20 | 1355.28 | 1521.32 | 1622.33 | 20 | 1352.88 | 1518.92 | 1619.91 |   |   |   |
| 20.5 | 1405.6 | 1575.85 | 1679.48 | 20.5 | 1403.12 | 1573.36 | 1676.97 |   |   |   |
| 21 | 1456.53 | 1630.98 | 1737.23 | 21 | 1453.95 | 1628.4 | 1734.63 |   |   |   |
| 21.5 | 1508.04 | 1686.71 | 1795.58 | 21.5 | 1505.37 | 1684.03 | 1792.89 |   |   |   |
| 22 | 1560.14 | 1743.01 | 1854.51 | 22 | 1557.37 | 1740.24 | 1851.72 |   |   |   |
| 22.5 | 1612.81 | 1799.89 | 1914.02 | 22.5 | 1609.95 | 1797.03 | 1911.13 |   |   |   |
| 23 | 1666.05 | 1857.35 | 1974.1 | 23 | 1663.1 | 1854.39 | 1971.12 |   |   |   |
| 23.5 | 1719.86 | 1915.37 | 2034.74 | 23.5 | 1716.81 | 1912.31 | 2031.67 |   |   |   |
| 24 | 1774.23 | 1973.95 | 2095.95 | 24 | 1771.08 | 1970.79 | 2092.78 |   |   |   |
| 24.5 | 1829.15 | 2033.08 | 2157.71 | 24.5 | 1825.9 | 2029.82 | 2154.44 |   |   |   |
| 25 | 1884.62 | 2092.76 | 2220.02 | 25 | 1881.27 | 2089.4 | 2216.65 |   |   |   |
| 25.5 | 1940.63 | 2152.98 | 2282.87 | 25.5 | 1937.18 | 2149.52 | 2279.4 |   |   |   |
| 26 | 1997.17 | 2213.74 | 2346.26 | 26 | 1993.62 | 2210.18 | 2342.68 |   |   |   |
| 26.5 | 2054.25 | 2275.03 | 2410.18 | 26.5 | 2050.59 | 2271.36 | 2406.5 |   |   |   |
| 27 | 2111.85 | 2336.84 | 2474.62 | 27 | 2108.09 | 2333.08 | 2470.84 |   |   |   |
| 27.5 | 2169.97 | 2399.18 | 2539.59 | 27.5 | 2166.11 | 2395.31 | 2535.71 |   |   |   |
| 28 | 2228.61 | 2462.03 | 2605.08 | 28 | 2224.64 | 2458.06 | 2601.09 |   |   |   |
| 28.5 | 2287.76 | 2525.4 | 2671.08 | 28.5 | 2283.68 | 2521.31 | 2666.98 |   |   |   |
| 29 | 2347.41 | 2589.27 | 2737.59 | 29 | 2343.23 | 2585.08 | 2733.38 |   |   |   |
| 29.5 | 2407.57 | 2653.65 | 2804.6 | 29.5 | 2403.28 | 2649.35 | 2800.28 |   |   |   |

… (1 more rows in the original file)

**Sheet: Hourly**

| Hour-by-hour check on 2025 data |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to T are the BAS export, unchanged. Columns V on are formulas. Ten hours on 06/17 are missing in the historian; they are left out and not filled. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Measured |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Time, EST | Outdoor, F | Dew point, F | Wind, mph | Wind from, deg | Rain, in | EM-61 burn-in in, kW | EM-62 returned, kW | EF-7 | EF-8 | AHU-3 fan, kW | AHU-4 fan, kW | AHU-3 OA damper, % | AHU-4 OA damper, % | AHU-3 mixed, F | AHU-4 mixed, F |
| 2025-01-01 | 46 | 45.3 | 5.3 | 140 | 0 | 509 | 339 | 1 | 0 | 26.1 | 25.5 | 42 | 42 | 62.9 | 66.5 |
| 2025-01-01 01:00 | 45.9 | 45.1 | 5.7 | 140 | 0 | 505 | 337 | 1 | 0 | 26.1 | 25.6 | 42 | 42 | 62.9 | 66.1 |
| 2025-01-01 02:00 | 45.6 | 45.1 | 6 | 140 | 0 | 499 | 336 | 1 | 0 | 26.1 | 25.5 | 40 | 40 | 63.3 | 66.4 |
| 2025-01-01 03:00 | 45.5 | 44.5 | 6 | 110 | 0 | 511 | 335 | 1 | 0 | 26.1 | 25.8 | 42 | 42 | 62.4 | 65.5 |
| 2025-01-01 04:00 | 45.2 | 44.5 | 6.4 | 130 | 0 | 514 | 342 | 1 | 0 | 26.2 | 25.8 | 41 | 41 | 62.7 | 65.9 |
| 2025-01-01 05:00 | 44.2 | 43.4 | 6.5 | 140 | 0 | 491 | 328 | 1 | 0 | 25.9 | 25.6 | 38 | 38 | 63.3 | 65.7 |
| 2025-01-01 06:00 | 45.1 | 44 | 6.6 | 90 | 0 | 533 | 353 | 1 | 1 | 26.1 | 25.8 | 47 | 47 | 60.9 | 65.6 |
| 2025-01-01 07:00 | 46 | 45.2 | 6.5 | 140 | 0.05 | 528 | 356 | 1 | 1 | 26.1 | 25.7 | 48 | 48 | 61.1 | 66.1 |
| 2025-01-01 08:00 | 47 | 45.9 | 7.2 | 130 | 0.09 | 537 | 363 | 1 | 1 | 26 | 26 | 51 | 51 | 61.2 | 66.3 |
| 2025-01-01 09:00 | 47.4 | 45.9 | 7.6 | 120 | 0.1 | 531 | 353 | 1 | 1 | 26.1 | 25.5 | 53 | 53 | 60 | 66.6 |
| 2025-01-01 10:00 | 49 | 47.8 | 7.8 | 160 | 0 | 526 | 347 | 1 | 1 | 26.4 | 25.9 | 58 | 58 | 60.4 | 67.4 |
| 2025-01-01 11:00 | 50.7 | 50.1 | 8.8 | 160 | 0 | 529 | 353 | 1 | 1 | 26.3 | 25.7 | 61 | 61 | 60.4 | 67.6 |
| 2025-01-01 12:00 | 51.4 | 50.8 | 10 | 130 | 0 | 494 | 329 | 1 | 1 | 26 | 25.5 | 62 | 62 | 60.3 | 67.4 |
| 2025-01-01 13:00 | 53.1 | 51.7 | 11.3 | 120 | 0 | 515 | 346 | 1 | 1 | 26 | 25.6 | 69 | 69 | 59.5 | 68.2 |
| 2025-01-01 14:00 | 52.5 | 52 | 11.3 | 140 | 0 | 518 | 340 | 1 | 1 | 26.1 | 25.6 | 69 | 69 | 59.9 | 68.5 |
| 2025-01-01 15:00 | 51.4 | 49.7 | 12.3 | 130 | 0 | 498 | 329 | 1 | 1 | 26 | 25.7 | 62 | 62 | 60.5 | 68.1 |
| 2025-01-01 16:00 | 48.7 | 48.2 | 12.9 | 140 | 0 | 510 | 339 | 1 | 1 | 26 | 25.5 | 55 | 55 | 60.5 | 67.1 |
| 2025-01-01 17:00 | 48.5 | 47.6 | 13.4 | 110 | 0 | 521 | 348 | 1 | 1 | 26.2 | 25.8 | 54 | 54 | 61 | 67 |
| 2025-01-01 18:00 | 46 | 45.4 | 13.3 | 110 | 0 | 587 | 390 | 1 | 1 | 25.9 | 25.8 | 52 | 52 | 59.7 | 66.2 |
| 2025-01-01 19:00 | 44.6 | 44 | 12.7 | 140 | 0 | 587 | 389 | 1 | 1 | 26.2 | 25.5 | 49 | 49 | 59.8 | 65.8 |
| 2025-01-01 20:00 | 42.9 | 41.5 | 12.4 | 110 | 0 | 585 | 388 | 1 | 1 | 26.1 | 25.8 | 46 | 46 | 60.1 | 65.2 |
| 2025-01-01 21:00 | 42 | 40.9 | 11 | 140 | 0 | 568 | 380 | 1 | 1 | 26 | 25.8 | 43 | 43 | 60.4 | 64.8 |
| 2025-01-01 22:00 | 42.7 | 42 | 10.4 | 110 | 0 | 562 | 379 | 1 | 0 | 26.1 | 25.5 | 40 | 40 | 62.1 | 65.2 |
| 2025-01-01 23:00 | 41.3 | 40.9 | 9.3 | 90 | 0 | 594 | 393 | 1 | 0 | 26.2 | 26 | 40 | 40 | 61 | 65.2 |
| 2025-01-02 | 41.3 | 40.8 | 8.7 | 110 | 0 | 608 | 407 | 1 | 0 | 26 | 25.4 | 40 | 40 | 61.2 | 65.3 |
| 2025-01-02 01:00 | 41.6 | 40.8 | 8.5 | 110 | 0 | 641 | 424 | 1 | 0 | 26.3 | 25.5 | 43 | 43 | 60.1 | 64.9 |
| 2025-01-02 02:00 | 42.3 | 41.8 | 8.6 | 90 | 0 | 645 | 427 | 1 | 0 | 26 | 25.8 | 44 | 44 | 60.1 | 64.9 |
| 2025-01-02 03:00 | 41.8 | 41.3 | 8.7 | 60 | 0 | 625 | 412 | 1 | 0 | 26.4 | 25.6 | 43 | 43 | 61.3 | 65.4 |
| 2025-01-02 04:00 | 42.4 | 41.6 | 9.4 | 70 | 0 | 601 | 405 | 1 | 0 | 25.9 | 25.9 | 41 | 41 | 62.6 | 65.2 |
| 2025-01-02 05:00 | 42.3 | 41.1 | 9.5 | 70 | 0 | 628 | 422 | 1 | 0 | 25.9 | 25.8 | 43 | 43 | 60.8 | 65.5 |
| 2025-01-02 06:00 | 43.5 | 42.2 | 8.9 | 70 | 0 | 622 | 413 | 1 | 1 | 26.4 | 25.7 | 49 | 49 | 59.9 | 65.1 |
| 2025-01-02 07:00 | 44.2 | 42.2 | 8.4 | 90 | 0 | 605 | 401 | 1 | 1 | 25.8 | 25.6 | 50 | 50 | 59.4 | 65 |
| 2025-01-02 08:00 | 44.9 | 41.6 | 7.8 | 100 | 0 | 611 | 408 | 1 | 1 | 26.1 | 25.7 | 52 | 52 | 59.3 | 65.9 |
| 2025-01-02 09:00 | 47 | 40.8 | 7.5 | 220 | 0 | 601 | 396 | 1 | 1 | 25.9 | 25.7 | 58 | 58 | 59 | 67 |
| 2025-01-02 10:00 | 48.3 | 39.6 | 7.4 | 240 | 0 | 602 | 405 | 1 | 1 | 26.2 | 25.9 | 60 | 60 | 59.2 | 66.9 |
| 2025-01-02 11:00 | 50.4 | 38.8 | 7.7 | 220 | 0 | 604 | 407 | 1 | 1 | 26.2 | 25.6 | 65 | 65 | 59.2 | 67.4 |
| 2025-01-02 12:00 | 51 | 37.4 | 8.4 | 240 | 0 | 553 | 368 | 1 | 1 | 26.3 | 25.6 | 65 | 65 | 59.3 | 67.6 |
| 2025-01-02 13:00 | 53.4 | 37.3 | 8.4 | 210 | 0 | 557 | 368 | 1 | 1 | 26.1 | 26.1 | 75 | 75 | 58.4 | 68.5 |
| 2025-01-02 14:00 | 54.3 | 36.2 | 8.1 | 230 | 0 | 568 | 378 | 1 | 1 | 26 | 25.6 | 78 | 78 | 58.9 | 69 |
| 2025-01-02 15:00 | 54.1 | 35.7 | 7.8 | 250 | 0 | 573 | 378 | 1 | 1 | 26.1 | 26 | 77 | 77 | 58.6 | 69 |
| 2025-01-02 16:00 | 53.6 | 34.6 | 7.8 | 220 | 0 | 536 | 360 | 1 | 1 | 25.8 | 25.7 | 70 | 70 | 59.9 | 68.5 |
| 2025-01-02 17:00 | 52.6 | 33.7 | 8.1 | 250 | 0 | 553 | 369 | 1 | 1 | 26 | 25.6 | 67 | 67 | 60.1 | 68.4 |
| 2025-01-02 18:00 | 49.7 | 32.4 | 7.8 | 220 | 0 | 567 | 378 | 1 | 1 | 26.1 | 25.9 | 58 | 58 | 59.8 | 67.8 |
| 2025-01-02 19:00 | 47.4 | 31.7 | 7.2 | 230 | 0 | 563 | 376 | 1 | 1 | 26.1 | 25.9 | 53 | 53 | 60.5 | 66.7 |
| 2025-01-02 20:00 | 44.9 | 30.8 | 6.8 | 270 | 0 | 576 | 385 | 1 | 1 | 26.1 | 25.8 | 49 | 49 | 60.5 | 66.1 |
| 2025-01-02 21:00 | 43.5 | 30.1 | 5.7 | 240 | 0 | 570 | 381 | 1 | 1 | 25.8 | 25.6 | 46 | 46 | 60.4 | 65.7 |
| 2025-01-02 22:00 | 41.1 | 29.4 | 4.7 | 300 | 0 | 564 | 378 | 1 | 0 | 26 | 25.4 | 38 | 38 | 62.4 | 64.9 |
| 2025-01-02 23:00 | 39.6 | 28.7 | 3.9 | 250 | 0 | 570 | 384 | 1 | 0 | 26.3 | 25.6 | 36 | 36 | 62.7 | 64.1 |
| 2025-01-03 | 37.8 | 28 | 3.6 | 280 | 0 | 535 | 354 | 1 | 0 | 26.4 | 25.5 | 33 | 33 | 62.3 | 64 |
| 2025-01-03 01:00 | 36.2 | 27.2 | 3.8 | 300 | 0 | 558 | 370 | 1 | 0 | 26.3 | 25.8 | 33 | 33 | 61.4 | 63.5 |
| 2025-01-03 02:00 | 34.1 | 26.3 | 4.1 | 290 | 0 | 548 | 358 | 1 | 0 | 26.1 | 25.8 | 31 | 31 | 62.1 | 62.9 |
| 2025-01-03 03:00 | 33.8 | 25.1 | 4.6 | 290 | 0 | 552 | 364 | 1 | 0 | 26.3 | 25.7 | 30 | 30 | 62.4 | 62.6 |
| 2025-01-03 04:00 | 31.4 | 23 | 4.6 | 280 | 0 | 559 | 371 | 1 | 0 | 26.1 | 25.5 | 30 | 30 | 62 | 62.2 |
| 2025-01-03 05:00 | 30.5 | 21.8 | 4 | 290 | 0 | 553 | 369 | 1 | 0 | 26 | 25.8 | 30 | 30 | 61.6 | 61.4 |
| 2025-01-03 06:00 | 29.7 | 19.6 | 3.3 | 300 | 0 | 496 | 326 | 1 | 1 | 26.1 | 25.7 | 30 | 30 | 61.3 | 61.9 |
| 2025-01-03 07:00 | 29.3 | 18.4 | 2.6 | 290 | 0 | 505 | 335 | 1 | 1 | 26.1 | 25.6 | 30 | 30 | 61.4 | 61.2 |

… (8,704 more rows and more columns in the original file)

**Sheet: Savings**

| Hours, energy, cost and payback |   |   |   |
|---|---|---|---|
| All AHU-3 and AHU-4 only. Nothing is saved at AHU-1 and AHU-2. |   |   |   |
| 1. Where the hours go | Hours |   | Note |
| Hours with data | 8750 |   |   |
| Hours from 50 F to 75 F outdoors (Larkmoor count) | 4223 |   |   |
| less: rain, or within an hour of rain | -476 |   | PS-2210 section 4.3 |
| less: wind too strong | -61 |   | PS-2210 section 4.3 |
| less: too dry | -251 |   | Hall would be under the humidity floor at any permitted temperature |
| less: too humid | -749 |   | Hall would be over the humidity ceiling even at the design temperature limit |
| less: more heat than the openings can carry | -1028 |   | Opening size and temperature difference |
| less: waiting to restart | -119 |   | Hysteresis |
| Natural ventilation hours, 50 F to 75 F | 1539 |   |   |
| Natural ventilation hours, all year | 1539 |   |   |
| Number of changeovers to NV in the year | 230 |   |   |
| Highest outdoor temperature in an NV hour, F | 68 |   |   |
| 2. Energy, one step at a time | kWh/yr | \$/yr | Note |
| AHU-3 and AHU-4 as measured in 2025: fans | 453210 |   | CP-26-031 carries 453,000 |
| chilled water | 419412 |   |   |
| total | 872623 |   |   |
| VFDs on both fans | 231089 | 19411.5 | Already committed by CP-26-031 (231,000). NOT claimed here. |
| Repair the AHU-4 outdoor air damper | 52379.3 | 4399.86 | Extra AHU-4 coil load against AHU-3 below the economizer limit, at measured airflow. Needs no louvers. |
| Raise the economizer limit | 7004.2 | 588.353 | Estimate from measured return temperature at VFD airflow. Needs no louvers. |
| Natural ventilation: fan energy | 36576.5 | 3072.42 | Fans at VFD power, not at today's power |
| Natural ventilation: chilled water | 10582.6 | 888.935 | AHU-4 counted as repaired |
| Natural ventilation: total | 47159 | 3961.36 | After VFDs and after the damper repair |
| less overlap if the economizer limit is also raised | -1212.68 | -101.865 | Both measures would claim the same hours |
| Natural ventilation as share of AHU-3 and AHU-4 energy today | 0.054 |   |   |
| 3. From the pre-study figure to this one | kWh/yr | \$/yr | Note |
| Larkmoor claim, recomputed | 775821 |   | Pre-study says 776,000 |
| less Zone A, which cannot be ventilated | -387910 |   |   |
| less hours when NV cannot hold the hall within PS-2210 | -274048 |   |   |
| less fan energy the VFD project saves anyway | -43132.6 |   |   |
| less chilled water wasted by the AHU-4 damper | -23570.8 |   |   |
| Left for natural ventilation | 47159 |   |   |
| 4. Cost of the louver system | Quantity | Amount | Note |
| Wall louvers | 8.6667 | 85366.7 | In full-size equivalents: under 12 ft counts as two thirds |
| Monitor louvers | 8 | 65600 |   |
| Remove infill, frame and flash | 8.6667 | 33800 |   |
| Controls, wiring, commissioning | 1 | 64000 |   |
| Allowance, work not priced by Larkmoor | 1 | 5000 | Assumption |
| General conditions |   | 25376.7 |   |
| Total |   | 279143 | No contingency, no upkeep of screens and actuators |
| 5. Payback | Value |   | Note |
| Saving a year, \$ | 3961.36 |   |   |
| Simple payback, years | 70.4665 |   |   |
| Most the system could cost for the test payback, \$ | 59420.4 |   | At the payback set on Inputs |
| Damper repair: saving a year, \$ | 4399.86 |   | No repair price in the folder. The saving in one year is the most the repair can cost for a one-year payback. |

**Sheet: Monthly**

| Month by month |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Formulas on the Hourly sheet. |   |   |   |   |   |   |   |   |   |
| Month | Hours with data | NV hours | NV saving, fan kWh | NV saving, chilled water kWh | NV saving, \$ | Average heat gain, kBtu/h | AHU-4 damper excess, kWh | Average outdoor, F | NV share of hours |
| Jan | 744 | 32 | 896.905 | 0.96 | 75.4207 | 737.017 | 5399.04 | 38.9073 | 0.043 |
| Feb | 672 | 134 | 3767.63 | 391.44 | 349.362 | 752.436 | 7440.16 | 47.7594 | 0.1994 |
| Mar | 744 | 234 | 5654.1 | 1164.4 | 572.754 | 718.207 | 8350.88 | 54.755 | 0.3145 |
| Apr | 720 | 234 | 5410.77 | 2303.44 | 647.994 | 757.664 | 6050.96 | 64.6824 | 0.325 |
| May | 744 | 106 | 2317.56 | 2093.84 | 370.558 | 748.48 | 1490 | 74.055 | 0.1425 |
| Jun | 710 | 24 | 467.514 | 291.6 | 63.7656 | 742.593 | 331.28 | 78.1359 | 0.0338 |
| Jul | 744 | 0 | 0 | 0 | 0 | 742.026 | 0 | 79.7188 | 0 |
| Aug | 744 | 21 | 409.199 | 223.92 | 53.182 | 747.677 | 686.16 | 77.7473 | 0.0282 |
| Sep | 720 | 57 | 1126.14 | 1191.92 | 194.717 | 735.565 | 886.48 | 74.7572 | 0.0792 |
| Oct | 744 | 278 | 6603.56 | 2054.72 | 727.295 | 745.826 | 6372.8 | 62.8376 | 0.3737 |
| Nov | 720 | 182 | 5163.22 | 535.44 | 478.688 | 731.925 | 9015.12 | 51.6193 | 0.2528 |
| Dec | 744 | 237 | 4759.89 | 330.88 | 427.624 | 618.384 | 6356.4 | 47.9008 | 0.3185 |
| Year | 8750 | 1539 | 36576.5 | 10582.6 | 3961.36 | 731.184 | 52379.3 | 62.7953 | 0.1759 |

(1 chart on this sheet)

**Sheet: Wind\_check**

| Does wind help or hurt? |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The hourly check takes no credit for wind. This sheet solves the flow through the four opening groups for a steady wind and compares it with still air. Columns R on are the solver. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Hall minus outdoor, F |   |   |   | 14 | near the changeover point |   |   | CdA south wall, ft2 |   |   | 138.6 |   |   |   |   |
| Exhaust fans on, cfm |   |   |   | 18000 | 0, 11,000 or 18,000 |   |   | CdA north wall, NE group |   |   | 50.4 |   |   |   |   |
| Hall, F |   |   |   | 78 |   |   |   | CdA north wall, rest |   |   | 25.2 |   |   |   |   |
| Wind at which the windward monitor face shuts, mph |   |   |   | 10 | sequence value |   |   | CdA monitor south |   |   | 67.2 |   |   |   |   |
| Windward position cap, % x mph (S and NE groups) |   |   |   | 550 | sequence value, holds the louver face to about 100 fpm |   |   | CdA monitor north |   |   | 67.2 |   |   |   |   |
| Pressure coefficient, windward wall |   |   |   | 0.6 | typical for a low building |   |   | Stack pressure, psf |   |   | 0.0632 |   |   |   |   |
| leeward wall |   |   |   | -0.3 |   |   |   | Flow constant, cfm per ft2 at 1 psf |   |   | 1748.04 |   |   |   |   |
| windward monitor face |   |   |   | 0.1 | uncertain, depends on roof shape |   |   |   |   |   |   |   |   |   |   |
| leeward monitor face |   |   |   | -0.4 |   |   |   |   |   |   |   |   |   |   |   |
| Positive flow is into the hall. Group NE is bays N 12-13 and N 13-14. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Wind, mph | From | Outdoor air in, cfm | Against still air | South wall, cfm | North wall, cfm | Monitor south, cfm | Monitor north, cfm | South face speed, fpm | NE group face speed, fpm | Windward position cap | Hall pressure at floor, in. w.c. | q, psf | Cp S | Cp N | Cp MS |
| 0 | - | 62271.2 | 1 | 40293.2 | 21978.1 | -22135.6 | -22135.6 | 61.0502 | 61.0502 | 1 | -0.0053 | 0 | -0.3 | -0.3 | -0.4 |
| 4 | S | 67690.2 | 1.087 | 53393.3 | 14296.9 | -22001.5 | -27688.6 | 80.899 | 39.7136 | 1 | -0.0046 | 0.041 | 0.6 | -0.3 | 0.1 |
| 4 | N | 63816.7 | 1.0248 | 32777.5 | 31039.2 | -25992.3 | -19824.4 | 49.663 | 86.22 | 1 | -0.0059 | 0.041 | -0.3 | 0.6 | -0.4 |
| 6 | S | 68156.2 | 1.0945 | 64290 | 3866.15 | -18739.3 | -31416.5 | 97.4091 | 10.7393 | 0.9167 | -0.0055 | 0.0922 | 0.6 | -0.3 | 0.1 |
| 6 | N | 62319.1 | 1.0008 | 24263 | 38056.1 | -29332.9 | -14986.1 | 36.7622 | 102.602 | 0.9167 | -0.0072 | 0.0922 | -0.3 | 0.6 | -0.4 |
| 8 | S | 63225.3 | 1.0153 | 63225.3 | -7673.98 | -3724.52 | -33826.7 | 95.7959 | -21.3166 | 0.6875 | -0.0088 | 0.1638 | 0.6 | -0.3 | 0.1 |
| 8 | N | 51054 | 0.8199 | 4680.55 | 40224.6 | -33054 | 6148.84 | 7.0917 | 97.033 | 0.6875 | -0.0095 | 0.1638 | -0.3 | 0.6 | -0.4 |
| 10 | S | 63268.8 | 1.016 | 63268.8 | -9306.21 | 0 | -35962.7 | 95.8618 | -25.8506 | 0.55 | -0.0138 | 0.256 | 0.6 | -0.3 | 0.1 |
| 10 | N | 52768.5 | 0.8474 | 8254.19 | 44514.3 | -34768.8 | 0 | 12.5064 | 97.1542 | 0.55 | -0.015 | 0.256 | -0.3 | 0.6 | -0.4 |
| 12 | S | 63622.1 | 1.0217 | 63622.1 | -7824.12 | 0 | -37797.9 | 96.3971 | -21.7337 | 0.4583 | -0.0206 | 0.3686 | 0.6 | -0.3 | 0.1 |
| 12 | N | 55025.4 | 0.8836 | 6343.74 | 48681.6 | -37025 | 0 | 9.6117 | 97.0105 | 0.4583 | -0.0214 | 0.3686 | -0.3 | 0.6 | -0.4 |
| 15 | S | 63878.4 | 1.0258 | 63878.4 | -4831.15 | 0 | -41047.3 | 96.7854 | -13.4198 | 0.3667 | -0.033 | 0.576 | 0.6 | -0.3 | 0.1 |
| 15 | N | 58781.1 | 0.944 | 3793.52 | 54987.6 | -40780.6 | 0 | 5.7478 | 96.9333 | 0.3667 | -0.0333 | 0.576 | -0.3 | 0.6 | -0.4 |
| 18 | S | 63958.2 | 1.0271 | 63958.2 | -1047.73 | 0 | -44911.2 | 96.9063 | -2.9104 | 0.3056 | -0.0478 | 0.8294 | 0.6 | -0.3 | 0.1 |
| 18 | N | 62895.1 | 1.01 | 1575.49 | 61319.6 | -44895 | 0 | 2.3871 | 96.9131 | 0.3056 | -0.0478 | 0.8294 | -0.3 | 0.6 | -0.4 |
| Reading: a south wind helps. A north wind of 8 to 12 mph can cut the flow by up to about a fifth, because only three north bays can take air and two are capped to protect the EF-8 hoods. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The hall temperature trip returns the hall to the air handlers in those hours. Hours in NV with a north wind over 6 mph and less than 20 % spare capacity: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 42 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Scenarios**

| Scenarios |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| FIXED VALUES. Each row was run through the same method in a separate script and pasted here; this sheet does not follow the inputs. To reproduce a row, set the listed inputs or bays. |   |   |   |   |   |   |
| Scenario | NV hours | Fan, kWh/yr | Chilled water, kWh/yr | Saving, \$/yr | Cost, \$ | Payback, years |
| Design: 9 wall and 8 monitor openings, hall to 78 F, 32 to 58 % RH | 1539 | 36576 | 10593 | 3962.2 | 279143 | 70.4517 |
| Limits |   |   |   |   |   |   |
| Hall allowed to the full PS-2210 limits, 80 F and 30 to 60 %, same openings | 1888 | 45568 | 23666 | 5815.66 | 279143 | 47.9986 |
| Hall held to 76 F | 1284 | 30630 | 2958 | 2821.39 | 279143 | 98.9382 |
| No lower humidity limit (RH\_lo = 1 %) | 2024 | 49555 | 13914 | 5331.4 | 279143 | 52.3584 |
| Method |   |   |   |   |   |   |
| Air heat factor 1.05, for site elevation | 1512 | 35886 | 9886 | 3844.85 | 279143 | 72.6019 |
| Heat gain 5 % higher | 1485 | 35148 | 8785 | 3690.37 | 279143 | 75.641 |
| Openings pass 20 % less air than the data sheet says | 1316 | 30670 | 4515 | 2955.54 | 279143 | 94.4475 |
| Openings |   |   |   |   |   |   |
| Add 13 ft part bay N 11-12 | 1561 | 37194 | 11240 | 4068.46 | 294268 | 72.3292 |
| Add 11.5 ft part bay S 14-15 | 1559 | 37146 | 11226 | 4063.25 | 289227 | 71.1812 |
| Add three part bays in the monitor: MS 10-11 (17 ft), MS 12-13 (12 ft), MN 10-11 (9 ft) | 1650 | 39464 | 14517 | 4534.4 | 303197 | 66.8658 |
| Half size: 5 wall, 5 monitor | 991 | 22349 | 707 | 1936.7 | 196625 | 101.526 |
| Quarter size: 2 wall, 2 monitor | 138 | 2401 | 0 | 201.684 | 124190 | 615.765 |
| All 15 wall bays that can open and all 14 monitor bays, separation ignored | 1969 | 48011 | 28531 | 6429.53 | 424013 | 65.9478 |
| The same, and the full PS-2210 limits as well | 2338 | 57488 | 44667 | 8581.02 | 424013 | 49.4129 |
| Price |   |   |   |   |   |   |
| Design openings, controls at no cost | 1539 | 36576 | 10593 | 3962.2 | 208743 | 52.6837 |
| Reading: no size of opening, no reading of the limits and no controls discount brings the payback under 45 years. |   |   |   |   |   |   |
| Assisted mode (openings open with both air handlers at 60 % speed on full outdoor air): adds about 90 hours and 4,100 kWh a year. Not adopted. |   |   |   |   |   |   |
| Chilled water after the VFD project is taken as unchanged, as CP-26-031 does. A heat-balance model at VFD airflow gives about 2,000 kWh a year more chilled water saving in NV hours. It does not change the answer. |   |   |   |   |   |   |

**Sheet: Checks**

| Checks on the data and on this workbook |   |   |   |   |
|---|---|---|---|---|
| Formulas, except where marked. |   |   |   |   |
| Check | This workbook | Reference | Difference | Result |
| Fan energy today, AHU-3 and AHU-4, kWh, against CP-26-031 | 453210 | 453000 | 0.0005 | OK |
| VFD saving recomputed hour by hour from HG-6B with net burn-in heat, kWh, against CP-26-031 | 231089 | 231000 | 0.0004 | OK |
| Larkmoor 2025 basis: hours 50 to 75 F | 4223 | 4223 | 0 | OK |
| Larkmoor 2025 basis: kWh for AHU-3 and AHU-4 in those hours | 387910 | 387900 | 0 | OK |
| Larkmoor bridge closes on the natural ventilation saving | 47159 | 47159 | 0 | OK |
| Monthly hours add to the year | 1539 | 1539 | 0 | OK |
| Openings used: none too close to a source, none that cannot open | 17 | 17 | 0 | OK |
| Is EM-62 (regenerated power) really to be taken off? |   |   |   |   |
| Heat balance on the hall, hours 50 F and warmer, dew point below 50 F | kBtu/h |   |   |   |
| Heat removed by the two units, measured: air side to mixed air plus coil, less fan heat, hall at 74 F | 688.136 |   |   |   |
| Heat gain less envelope loss, using net burn-in power (EM-61 less EM-62) | 687.883 |   |   |   |
| The same, using the full rack input (EM-61 alone) | 1845 |   |   |   |
| Two thirds of the rack power goes back on the bus. Only the net heats the hall; the measured balance agrees. |   |   |   |   |
| Is the AHU-4 outdoor air damper working? |   |   |   |   |
| Outdoor air fraction from measured temperatures, return air at least 12 F above outdoor | Command, average | AHU-3 actual | AHU-4 actual |   |
| Damper command 30 % | 0.3 | 0.2997 | 0.3001 |   |
| Damper command 31 to 50 % | 0.4026 | 0.397 | 0.2997 |   |
| Damper command 51 to 70 % | 0.5965 | 0.592 | 0.3004 |   |
| Damper command 71 to 90 % | 0.7954 | 0.7912 | 0.3011 |   |
| Damper command 91 to 100 % | 0.9848 | 0.9825 | 0.2965 |   |
| AHU-3 follows its command. AHU-4 stays at 30 % whatever it is told, in every month with economizer hours (all but July). |   |   |   |   |
| Separate solver run (fixed values) |   |   |   |   |
| A second script solved the hall temperature for every NV hour with the openings trimmed to hold the setpoint. |   |   |   |   |
| Result: 65.1 to 77.9 F, 32 to 58 % RH in all 1,539 hours. PS-2210 limits: 65 to 80 F, 30 to 60 %. |   |   |   |   |
| The same script gives 1,539 NV hours and 47,169 kWh. This workbook gives the same hours and 47,159 kWh at the design inputs. |   |   |   |   |

**Sheet: Gains**

| Heat gain tables from HG-6B rev 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| kBtu/h by hour, EST. Hour 0 = 00:00 to 01:00. Edit to change. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Other gains |   |   |   | Roof and wall solar |   |   |   |   |   |   |   |   |   |   |   |
| Hour | Weekday | Saturday | Sunday | Hour | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov |
| 0 | 58 | 58 | 46 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 58 | 58 | 46 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 2 | 58 | 58 | 46 | 2 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 3 | 58 | 58 | 46 | 3 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 4 | 58 | 58 | 46 | 4 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 5 | 58 | 58 | 46 | 5 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 6 | 148 | 104 | 46 | 6 | 0 | 0 | 0 | 2 | 13 | 20 | 17 | 6 | 0 | 0 | 0 |
| 7 | 162 | 112 | 46 | 7 | 0 | 0 | 10 | 25 | 37 | 44 | 40 | 29 | 14 | 2 | 0 |
| 8 | 166 | 112 | 46 | 8 | 6 | 18 | 32 | 49 | 61 | 67 | 64 | 52 | 36 | 21 | 7 |
| 9 | 166 | 112 | 46 | 9 | 22 | 37 | 54 | 72 | 83 | 89 | 85 | 74 | 58 | 41 | 24 |
| 10 | 164 | 110 | 46 | 10 | 37 | 54 | 74 | 92 | 102 | 107 | 103 | 93 | 77 | 59 | 40 |
| 11 | 150 | 104 | 46 | 11 | 50 | 68 | 89 | 107 | 116 | 121 | 117 | 108 | 92 | 74 | 53 |
| 12 | 160 | 60 | 46 | 12 | 58 | 78 | 100 | 118 | 126 | 130 | 126 | 118 | 102 | 84 | 62 |
| 13 | 166 | 60 | 46 | 13 | 62 | 82 | 104 | 122 | 130 | 134 | 130 | 122 | 106 | 88 | 66 |
| 14 | 158 | 52 | 46 | 14 | 60 | 80 | 102 | 120 | 128 | 132 | 128 | 120 | 104 | 86 | 64 |
| 15 | 150 | 52 | 46 | 15 | 54 | 73 | 94 | 112 | 121 | 125 | 121 | 113 | 96 | 78 | 57 |
| 16 | 150 | 52 | 46 | 16 | 42 | 61 | 80 | 99 | 108 | 113 | 109 | 100 | 83 | 66 | 46 |
| 17 | 148 | 52 | 46 | 17 | 28 | 44 | 62 | 80 | 91 | 96 | 93 | 82 | 66 | 49 | 31 |
| 18 | 136 | 52 | 46 | 18 | 12 | 26 | 41 | 58 | 70 | 76 | 72 | 61 | 45 | 29 | 14 |
| 19 | 146 | 52 | 46 | 19 | 0 | 7 | 19 | 34 | 46 | 53 | 50 | 38 | 23 | 9 | 0 |
| 20 | 146 | 52 | 46 | 20 | 0 | 0 | 0 | 10 | 22 | 29 | 26 | 15 | 2 | 0 | 0 |
| 21 | 140 | 52 | 46 | 21 | 0 | 0 | 0 | 0 | 0 | 6 | 4 | 0 | 0 | 0 | 0 |
| 22 | 66 | 52 | 46 | 22 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 23 | 58 | 52 | 46 | 23 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |

… (more columns in the original file)

## B6\_mixed\_mode\_design\_report.docx

[Open the file](output/B6_mixed_mode_design_report.docx) · Word document, 784 KB

For the Capital Committee, April 9, 2026. Also for G. Clark, D. Ward, F. King and D. Stephens.  
Facilities Engineering, March 26, 2026. Action item 4 of the March 10 meeting.

#### 1. The answer

**Do not put the louver system in the FY27 request.** It would cost about \$279,000 and save about 47,200 kWh, or \$4,000, a year. That is a payback of about 70 years. No version we tested pays back in under 45 years.

**Repair the outdoor air damper on AHU-4 instead.** It was stuck at about 30 % open all through 2025. The chilled water this wastes is 52,400 kWh, or \$4,400, a year, which is more than the whole louver system would save. It is a maintenance repair and needs no FY27 money. It should be done before the VFD work starts on July 13.

Table 1. The pre-study and this design

|                                    | **Larkmoor pre-study** | **This design**         |
|------------------------------------|------------------------|-------------------------|
| Area ventilated                    | Zones A and B          | Zone B only             |
| Hours a year with air handlers off | 4,223 (all four units) | 1,540 (AHU-3 and AHU-4) |
| Energy saved, kWh a year           | 776,000                | 47,200                  |
| Money saved a year at \$0.084/kWh  | \$65,200               | \$4,000                 |
| Cost                               | \$635,360              | \$279,000               |
| **Simple payback, years**          | **9.7**                | **70**                  |

##### What natural ventilation can do in Building 6

**It cannot carry the hall at 75 F outside with burn-in at full load.** At 75 F the openings would remove about 17 % of the heat. Doing the whole job would take more than six times the opening area, and the walls do not have it.

- With burn-in at full load, it holds the hall up to **61 F** outside, or 63 F when both exhaust fans are running.

- At the average 2025 load, it holds the hall up to **65 F** outside.

- Over the 2025 weather and production, it runs 1,540 hours, 18 % of the year. Most of them fall in February to May and October to December. The air handlers do the rest.

##### What we ask for

| **Who**           | **Decision or action**                                                                                                                                                                                                                                                    | **When**                 |
|-------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| Capital Committee | Leave the louver system out of the FY27 request. If it is wanted for a reason other than energy, approve only the 17-opening, Zone B version in this report, at about \$279,000, and ask for a new quote. Larkmoor's price ends September 30, the day before FY27 starts. | April 9                  |
| B. Garcia         | Open a work order and repair the AHU-4 damper. It is not on the open list.                                                                                                                                                                                                | Before July 13           |
| D. Stephens       | Raise the economizer limit (section 6.3). Worth about 7,000 kWh, \$590, a year once the damper is repaired, for programming time only.                                                                                                                                    | With the VFD programming |

#### 2. What is ventilated, and how

##### Zone B: natural ventilation when it can hold the hall, air handlers when it cannot

Outdoor air enters through low louvers in the north and south walls, picks up heat, rises, and leaves through louvers in the old roof monitor. The 32 ft between the low and high openings drives the flow, so no fan is needed. AHU-3 and AHU-4 are off while this runs. EF-7 and EF-8 keep their own schedule at all times and draw their make-up air through the wall louvers.

The system switches between the two: either the openings or the air handlers, never both, except for about two minutes at each changeover. We also tested running both together, with the fans at 60 % on full outdoor air. It adds only about 90 hours and 4,100 kWh a year, so it is left out.

##### Zone A: no openings

Zone A stays on AHU-1 and AHU-2. Three limits in PS-2210 rule out openings there:

- **Pressure.** Zone A must stay at least 0.02 in. w.c. above outdoors. Air cannot flow in through a louver to a room at higher pressure.

- **Filters.** All outdoor air must pass MERV 11. Larkmoor's cassette drops 0.03 in. w.c. clean at only 50 fpm. The full stack pressure in Zone B, with a 32 ft height, is 0.015. Zone A has no monitor, so it would have less.

- **Humidity and temperature.** The band is 35 to 55 % and 70 to 76 F, with open product on the benches.

#### 3. How much heat, and how much air

##### Heat in the hall

The racks draw up to 660 kW (44 at 15 kW), but the regenerative loads return about two thirds of it to the 480 V bus. Only the difference between meters EM-61 and EM-62 heats the hall. At full load that is 221 kW. With lights, people, benches and sun, the full-load gain is **1,040 kBtu/h**, the same figure the VFD project uses. The 2025 average was 731.

We checked this against the air handlers. In dry hours at 50 F and above, AHU-3 and AHU-4 removed an average of 688 kBtu/h. The net-meter method gives 688. Using EM-61 alone would give 1,845.

##### Design limits

PS-2210 allows 65 to 80 F and 30 to 60 % humidity. The design works to **78 F and 32 to 58 %**. The margin covers spread between the six sensors and error in the method. Air is taken as fully mixed and no credit is taken for wind. Louver airflow uses Larkmoor's own data: 50 % free area, a coefficient of 0.60, and 0.70 for the insect screen PS-2210 requires. One square foot of louver face therefore works like 0.21 square feet of clear opening.

(picture: Line chart of heat removed against outdoor temperature. The design line meets full load at 61 F and average load at 65 F.)

Figure 1. Heat the design openings carry away, in still air

At full load and 61 F outside, 54,700 cfm enters the wall louvers at about 54 fpm across the face. That is gentle enough for technicians sitting 8 ft away. Wind helps from the south. A north wind of 8 to 12 mph can cut the flow by up to about a fifth when both exhaust fans are on, because only three north bays can be used. About 40 of the 1,540 hours are close enough to the limit for that to matter. In those hours the hall temperature limit returns it to the air handlers.

#### 4. Opening schedule

Seventeen openings are used: nine in the walls (1,020 ft² of louver face) and eight in the monitor (640 ft²). Fifteen wall bays can physically be opened, and six of them are left out because they stand too close to a source of fumes, exhaust or tower drift. All louvers are LV6 with an 18 x 16 insect screen and spring-closed actuators, 33 actuators in all. Blades and screens are fixed in the frame, as EHS asked.

Table 2. Opening schedule. Wall openings: sill 2 ft, head 8 ft. Monitor openings: sill 35 ft, head 39 ft.

| **Bay**  | **Decision** | **Size, W x H** | **Face, ft²** | **Group** | **Reason**                                                                                                               |
|----------|--------------|-----------------|---------------|-----------|--------------------------------------------------------------------------------------------------------------------------|
| N 7-8    | Leave out    | None            |               |           | Main switchboard MSB-6 fills the bay.                                                                                    |
| N 8-9    | Use          | 20 x 6 ft       | 120           | NW        | Former sash opening, clear of all sources.                                                                               |
| N 9-10   | Leave out    | None            |               |           | Cooling tower CT-1: 14 ft to the basin (15 needed) and 19 ft to the fan discharge (25 needed).                           |
| N 10-11  | Leave out    | None            |               |           | Directly in front of CT-1: 14 ft to the basin, 17 ft to the fan discharge.                                               |
| N 11-12  | Leave out    | None            |               |           | 21 ft to the CT-1 fan discharge (25 needed). A 13 ft part bay at the east end would pass but adds about 22 hours a year. |
| N 12-13  | Use          | 20 x 6 ft       | 120           | NE        | Clear of all sources. Faces rework benches, so its position is capped in a north wind (group NE).                        |
| N 13-14  | Use          | 20 x 6 ft       | 120           | NE        | Clear of all sources; 20 ft to the compactor (15 needed). Group NE.                                                      |
| N 14-15  | Leave out    | None            |               |           | Waste compactor WC-2 stands 9 ft away (15 needed).                                                                       |
| S 7-8    | Use          | 20 x 6 ft       | 120           | S         | Clear of all sources.                                                                                                    |
| S 8-9    | Use          | 20 x 6 ft       | 120           | S         | Clear of all sources.                                                                                                    |
| S 9-10   | Use          | 20 x 6 ft       | 120           | S         | Clear of all sources. Shift downspout 18 in.                                                                             |
| S 10-11  | Use          | 20 x 6 ft       | 120           | S         | 17 ft to the generator exhaust (15 needed). Shut when GEN-6 runs.                                                        |
| S 11-12  | Leave out    | None            |               |           | Generator GEN-6 exhaust outlet is 9.5 ft from the opening (15 needed).                                                   |
| S 12-13  | Use          | 20 x 6 ft       | 120           | S         | 18 ft to the generator exhaust (15 needed). Frame fits behind the rod brace. Shut when GEN-6 runs.                       |
| S 13-14  | Use          | 10 x 6 ft       | 60            | S         | Exit door 613 and panel PP-6C take the east half.                                                                        |
| S 14-15  | Leave out    | None            |               |           | 19 ft to truck dock DK-6 (25 needed). An 11.5 ft part bay would pass but adds about 20 hours a year.                     |
| MN 8-9   | Use          | 20 x 4 ft       | 80            | MN        | Clear of all sources.                                                                                                    |
| MN 9-10  | Use          | 20 x 4 ft       | 80            | MN        | 44 ft to the EF-7 stack (30 needed).                                                                                     |
| MN 10-11 | Leave out    | None            |               |           | 20 ft to the EF-7 stack outlet (30 needed).                                                                              |
| MN 11-12 | Leave out    | None            |               |           | 10 ft to the EF-7 stack outlet, styrene and xylene (30 needed).                                                          |
| MN 12-13 | Leave out    | None            |               |           | 16 ft to the EF-7 stack outlet (30 needed).                                                                              |
| MN 13-14 | Use          | 20 x 4 ft       | 80            | MN        | 32 ft to the EF-8 stack, 39 ft to EF-7 (30 needed).                                                                      |
| MN 14-15 | Use          | 20 x 4 ft       | 80            | MN        | Clear of both stacks; 25.3 ft to the top of a trailer at DK-6 (25 needed).                                               |
| MS 8-9   | Use          | 20 x 4 ft       | 80            | MS        | Clear of all sources.                                                                                                    |
| MS 9-10  | Use          | 20 x 4 ft       | 80            | MS        | 48 ft to the EF-7 stack.                                                                                                 |
| MS 10-11 | Leave out    | None            |               |           | 28 ft to the EF-7 stack outlet (30 needed). A 17 ft part bay would pass but adds about 49 hours a year.                  |
| MS 11-12 | Leave out    | None            |               |           | 22 ft to the EF-7 stack outlet (30 needed).                                                                              |
| MS 12-13 | Leave out    | None            |               |           | 25 ft to the EF-7 stack outlet (30 needed).                                                                              |
| MS 13-14 | Use          | 20 x 4 ft       | 80            | MS        | 43 ft to EF-7; 20 ft to plumbing vent PV-3 (10 needed).                                                                  |
| MS 14-15 | Use          | 20 x 4 ft       | 80            | MS        | Rusted sill member to be replaced. 25.3 ft to a trailer at DK-6 (25 needed).                                             |

Distances are the shortest line between edges in three dimensions. The distances needed follow ASHRAE 62.1 Table 5-1: 15 ft from a tower basin, refuse or engine exhaust; 25 ft from a tower discharge or truck dock; 30 ft from noxious exhaust; 10 ft from a plumbing vent. The monitor is checked as if it were an intake, because wind can push air into it. The workbook holds every distance. Three part-bays in the monitor would also pass. They add about 110 hours a year for \$24,000, and the payback stays at 67 years, so they are left out.

#### 5. Plan and section

(picture: Plan of Zone B showing used and unused wall and monitor bays, sources with keep-out distances, and air paths)

Drawing SK-1. Opening plan, 1 in = 30 ft when printed at full size on letter paper. Not for construction.

(picture: Section through lines 13 to 14 showing air entering low wall louvers and leaving the roof monitor)

Drawing SK-2. Section and air paths, 1 in = 20 ft when printed at full size on letter paper. Not for construction.

#### 6. Sequence of operations

This covers AHU-3, AHU-4 and the openings. Section 6.3 applies now, without louvers. The rest applies only if the louvers are built. AHU-1 and AHU-2 are not changed. Times are EST all year, as in the BAS.

##### 6.1 Groups

Five command groups: **S** (six south louvers), **NW** (N 8-9), **NE** (N 12-13, N 13-14), **MS** (four) and **MN** (four). In a south wind (91 to 269 degrees) S and MS are windward. In any other wind NW, NE and MN are.

##### 6.2 Values worked out every minute, from 10-minute averages

Table 3. Calculated values

| **Value**                                      | **Rule**                                                                                                                                                     |
|------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------|
| G, heat gain, kBtu/h                           | 3.412 x (EM-61 less EM-62, kW), plus other gains for the hour and day type, plus solar for the month and hour (HG-6B tables). Same value as the VFD project. |
| T(RH), hall temperature at a given humidity, F | a = 17.625 Td / (243.04 + Td) less ln(RH), with Td the outdoor dew point in °C and RH as a fraction. T = 1.8 x 243.04 a / (17.625 less a) + 32.              |
| Thi, highest usable hall temperature           | The lower of 78 F and T(0.32)                                                                                                                                |
| Tlo, lowest usable hall temperature            | The higher of 65 F and T(0.58)                                                                                                                               |
| Cap, heat the openings can carry               | Table 4, read at Thi less outdoor temperature, straight line between rows                                                                                    |

Table 4. Cap, in kBtu/h. Below 4 F, Cap is zero.

| **Thi less outdoor, F** | **4** | **6** | **8** | **10** | **12** | **14** | **16** | **18** | **20** | **24** | **28** |
|-------------------------|-------|-------|-------|--------|--------|--------|--------|--------|--------|--------|--------|
| EF-7 and EF-8 off       | 128   | 231   | 352   | 489    | 639    | 801    | 975    | 1,160  | 1,355  | 1,774  | 2,229  |
| EF-7 only               | 160   | 280   | 418   | 571    | 737    | 917    | 1,108  | 1,309  | 1,521  | 1,974  | 2,462  |
| Both on                 | 179   | 308   | 456   | 620    | 797    | 986    | 1,188  | 1,400  | 1,622  | 2,096  | 2,605  |

##### 6.3 Modes

Table 5. Modes. Priority: 4, 5, then 1, 2, 3.

| **Mode**             | **When**                                                                | **Openings**     | **AHU-3 and AHU-4 fans** | **Outdoor air dampers**                   | **Chilled water valves**           |
|----------------------|-------------------------------------------------------------------------|------------------|--------------------------|-------------------------------------------|------------------------------------|
| 1 Natural            | All start rules in Table 6 met                                          | Modulate, 6.5    | Off                      | Shut                                      | Shut                               |
| 2 Economizer         | Not in 1, outdoor below 65 F; or 65 to 72 F with dew point 58 F or less | Shut             | VFD speed, 60 to 100 %   | From minimum to 100 %, ahead of the valve | Open only with the damper at 100 % |
| 3 Mechanical cooling | Not in 1 or 2                                                           | Shut             | VFD speed, 60 to 100 %   | Minimum                                   | Modulate                           |
| 4 Fire               | Fire alarm                                                              | Shut, hard-wired | Off                      | Shut                                      | Shut                               |
| 5 Power loss         | No normal power                                                         | Shut, by spring  | Off                      | As today                                  | As today                           |

In modes 2 and 3 the hall setpoint is 74 F and both fans run at the one speed set by CP-26-031. The minimum damper position must rise as the fans slow, or the hoods lose make-up air: minimum % = 30 ÷ speed fraction, so 30 % at full speed and 50 % at 60 % speed. The economizer change is 65 F to 72 F with the 58 F dew point limit; use 1 F of hysteresis on both.

##### 6.4 Changeover

Table 6. Start and stop rules

| **Signal**                   | **Start natural ventilation: all true for 15 min**               | **Stop: any one true**                                                       |
|------------------------------|------------------------------------------------------------------|------------------------------------------------------------------------------|
| Outdoor temperature          | 51 F or above                                                    | Below 50 F                                                                   |
| Rain                         | None for 60 min                                                  | First bucket tip, or rain detector wet                                       |
| Wind, 10-minute mean         | 15 mph or less                                                   | Above 18 mph                                                                 |
| Heat                         | Cap at least 1.05 x G                                            | Cap below G for 10 min                                                       |
| Outdoor moisture             | Thi at least 1 F above Tlo                                       | Tlo above Thi for 10 min                                                     |
| Hall average, TRH-611 to 616 | 66 to 78 F                                                       | Above 78 F or below 65.5 F for 10 min; any one sensor above 79.5 F for 5 min |
| Hall humidity, average       | 31 to 59 %                                                       | Outside 31 to 59 % for 10 min                                                |
| DP-601, Zone A over Zone B   | +0.025 in. w.c. or more                                          | Below +0.025 for 5 min                                                       |
| Other                        | In mode 2 or 3 at least 30 min; no louver, fire or lockout fault | Any fault in Table 7; lockout switch on                                      |

**Going to natural:** (1) open wall groups to 20 % and prove at least 15 % within 90 s; (2) close the chilled water valves and run both fans at 60 % for 2 min; (3) stop the fans, then shut their dampers; (4) release the openings to 6.5.

**Going to air handlers:** (1) start both fans at 60 % with dampers at minimum, and command all openings shut in the same step; (2) prove airflow within 60 s and openings shut within 90 s; (3) release to mode 2 or 3. Fans and louvers overlap so that EF-7 and EF-8 are never without make-up air. Rain, wind and temperature stops all use this one routine. The 2025 data gives about 230 starts in the year.

##### 6.5 Opening control in mode 1

- Hall setpoint: 74 F, but not below Tlo + 0.5 F and not above Thi less 0.5 F.

- One PI loop gives demand D, 0 to 100 %. Wall groups = 20 + 0.8 D. Monitor groups = D, shut when D is below 10. Walls never go below 20 % in this mode, so the exhaust fans always have an air path.

- At a mean wind of 10 mph or more, shut the windward monitor group (MS or MN). Reopen it below 8 mph.

- Cap the windward S or NE group at 550 ÷ wind speed in mph, in %. This starts at 5.5 mph and holds the louver face near 100 fpm. It protects the technicians, the racks and EF-8 hood capture.

##### 6.6 Interlocks and failures

Table 7. Interlocks and failures

| **Event**                                                                             | **Action**                                                                                                                                                                    |
|---------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Fire alarm                                                                            | A relay from the fire panel cuts actuator power, so springs shut every opening without the BAS. Fans stop and dampers shut, as today. Manual reset. EF-7 and EF-8 as today.   |
| Power loss                                                                            | Springs shut every opening within the 75 s stroke. EF-7 and DDC-6 stay on standby power. On return, stay in mode 2 or 3 for at least 30 min.                                  |
| Rain detector, rain gauge or wind signal lost; any weather station value out of range | No natural ventilation. In modes 2 and 3 use mode 3 if outdoor temperature or dew point is lost.                                                                              |
| GEN-6 running                                                                         | No natural ventilation until 15 min after it stops. It is exercised for 45 min a month.                                                                                       |
| EM-61 or EM-62 lost                                                                   | Use G = 1,040 kBtu/h.                                                                                                                                                         |
| TRH sensor lost                                                                       | Drop it from the average. Fewer than four good sensors: no natural ventilation.                                                                                               |
| Opening does not shut (over 5 % after 90 s)                                           | Start the air handlers anyway. High alarm to the on-call engineer, with bay tag. Lock out natural ventilation until reset.                                                    |
| Opening does not open, or is more than 10 % off command for 2 min                     | Alarm. Shut that one opening and stop natural ventilation until reset, since Table 4 assumes all 17.                                                                          |
| AHU fan does not prove on the way back                                                | Run the other unit at 100 %. If neither proves, reopen the walls and monitor, provided it is dry, wind is 18 mph or less and outdoor temperature is 50 F or more. High alarm. |
| EF-7 or EF-8 fails                                                                    | Existing alarm. No change of mode. Read the matching line of Table 4.                                                                                                         |
| DDC-6 fails or restarts                                                               | Watchdog relay cuts actuator power, so openings shut. Drives go to a preset 100 % speed on loss of signal.                                                                    |

**Points.** 29 of the 34 spare points on DDC-6: 5 analog outputs (one per group), 17 louver positions, 2 outdoor air damper positions (AHU-3 and AHU-4), and 5 contacts (rain detector, fire relay, actuator power, GEN-6 running, lockout switch). Alarm if an AHU damper is more than 10 % off command for 15 min, or if its measured outdoor air share is more than 15 points off command while return air is at least 12 F above outdoor. That second test would have caught the AHU-4 fault.

#### 7. Hours and energy

We ran the start and stop rules above on each of the 8,750 hours of good 2025 data. Ryan Willis confirms 2025 is typical through FY28. Ten hours on June 17 are missing and are not filled in.

Table 8. Where the hours go

| **2025 hours**                            | **Hours** |
|-------------------------------------------|-----------|
| 50 to 75 F outdoors, the pre-study count  | 4,223     |
| Rain, or within an hour after rain        | −476      |
| Wind too strong                           | −61       |
| Air too dry to keep the hall above 32 %   | −251      |
| Air too humid to keep the hall below 58 % | −749      |
| More heat than the openings can carry     | −1,028    |
| Waiting to restart                        | −119      |
| **Natural ventilation**                   | **1,539** |

A separate script solved the hall temperature in each of those hours. It stayed between 65 and 78 F and between 32 and 58 % humidity in all of them.

(picture: Bar chart stepping from 776 down through 388, 274, 43 and 24 to 47 thousand kWh)

Figure 2. From the pre-study figure to this one, thousand kWh a year

The savings count fan power **after** the VFDs, because CP-26-031 has already committed 231,000 kWh of fan savings on AHU-3 and AHU-4. Counting today's fan power would claim 43,000 kWh twice. Chilled water is counted as if AHU-4 were working properly, at 0.80 kW per ton. Of the 47,200 kWh, 36,600 is fans and 10,600 is chilled water.

##### The AHU-4 damper

When the two units are told to bring in more outdoor air, AHU-3 does and AHU-4 does not. The measured mixed air temperature shows it all through 2025, in every month except July, which was too warm to test it. The fault may be the damper, its linkage or its actuator. The AHU-4 coil makes up the difference with chilled water.

Table 9. Outdoor air share against command, 2025

| **Damper command, average** | **30 %** | **40 %** | **60 %** | **80 %** | **98 %** |
|-----------------------------|----------|----------|----------|----------|----------|
| AHU-3 outdoor air, measured | 30 %     | 40 %     | 59 %     | 79 %     | 98 %     |
| AHU-4 outdoor air, measured | 30 %     | 30 %     | 30 %     | 30 %     | 30 %     |

After the VFDs this stops being only an energy fault. At 60 % speed AHU-4 would bring in about 5,400 cfm instead of 9,000, and the pair could fall short of the 18,000 cfm that EF-7 and EF-8 need. That is why the repair should come first.

#### 8. Cost and payback

Table 10. Cost of the Zone B system at Larkmoor's unit prices

| **Item**                                     | **Basis**                                        | **Amount**    |
|----------------------------------------------|--------------------------------------------------|---------------|
| Wall louvers                                 | 8 at \$9,850, 1 under 12 ft at two thirds        | \$85,367      |
| Monitor louvers                              | 8 at \$8,200                                     | \$65,600      |
| Remove infill, frame and flash               | 8 at \$3,900, 1 at two thirds                    | \$33,800      |
| Controls, wiring, commissioning              | Larkmoor's whole-building price, not broken down | \$64,000      |
| Sill member at MS 14-15, downspout at S 9-10 | Our allowance, not quoted                        | \$5,000       |
| General conditions                           | 10 %                                             | \$25,377      |
| **Total**                                    | **No contingency and no upkeep included**        | **\$279,143** |

Table 11. Does any version pay?

| **Case**                                            | **Hours** | **kWh a year** | **Saving a year** | **Cost**      | **Payback, years** |
|-----------------------------------------------------|-----------|----------------|-------------------|---------------|--------------------|
| **This design**                                     | **1,539** | **47,200**     | **\$4,000**       | **\$279,000** | **70**             |
| Same openings, full PS-2210 limits with no margin   | 1,888     | 69,200         | \$5,800           | \$279,000     | 48                 |
| Same openings, no lower humidity limit              | 2,024     | 63,500         | \$5,300           | \$279,000     | 52                 |
| Louvers pass 20 % less air than the data sheet      | 1,316     | 35,200         | \$3,000           | \$279,000     | 94                 |
| Half the openings                                   | 991       | 23,100         | \$1,900           | \$197,000     | 102                |
| Every bay that can open, keep-out distances ignored | 1,969     | 76,500         | \$6,400           | \$424,000     | 66                 |
| The same, full PS-2210 limits as well               | 2,338     | 102,200        | \$8,600           | \$424,000     | 49                 |
| This design with free controls                      | 1,539     | 47,200         | \$4,000           | \$209,000     | 53                 |

At \$4,000 a year, the system would have to cost about \$59,000 to pay back in 15 years. The AHU-4 repair saves \$4,400 a year, so even a \$13,000 repair pays back in three years. No repair price was available.

#### 9. Assumptions and points to confirm

| **Assumption or open point**                                                                                                           | **Effect**                                                                                                                        | **Who confirms**                 |
|----------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------|----------------------------------|
| Keep-out distances are quoted from ASHRAE 62.1 without the standard to hand. EF-8 is held to the same 30 ft as EF-7.                   | Could change which bays are used. Not the recommendation.                                                                         | D. Ward, before any permit       |
| Outdoor moisture sets hall humidity. HG-6B says there is no moisture source.                                                           | On that basis the hall is below 30 % at 74 F in about 2,500 hours a year today, with or without openings. There is no humidifier. | M. Tesfaye, from the TRH records |
| Chilled water use after the VFDs is unchanged, as in CP-26-031. The damper and natural ventilation savings both rest on this.          | Our own model gives about 2,000 kWh a year more for natural ventilation, and no less for the damper.                              | None needed                      |
| Standard air density. The site elevation lowers airflow heat by about 3 %.                                                             | 27 fewer hours a year.                                                                                                            | None needed                      |
| The EF-7 stack stays where it is and as tall as it is (EHS).                                                                           | Six monitor bays stay shut.                                                                                                       | None needed                      |
| If power fails, the openings shut and EF-7 runs on standby with no air handler. The hall is then short of make-up air, as it is today. | Not caused or cured by this design.                                                                                               | S. Schmidt                       |

##### If the louvers are ever built

- Build after the AHU-3 and AHU-4 drives are in. VFD work runs to September 25, 2026.

- Measure hood capture at EF-7 and EF-8 with all openings full open, against the August 14, 2025 balance. If capture falls, lower the 550 in section 6.5.

- Prove every row of Table 7 by test, including fire relay and power loss, before unattended running. Run the first month in occupied shifts only.

- Measure airflow at full open on a still day near 60 F and correct Table 4.
