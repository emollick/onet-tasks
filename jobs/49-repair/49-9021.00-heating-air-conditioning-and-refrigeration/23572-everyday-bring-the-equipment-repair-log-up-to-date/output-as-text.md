# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## PRK\_Equipment\_Repair\_Log\_2026.xlsx

[Open the file](output/PRK_Equipment_Repair_Log_2026.xlsx) · Excel workbook, 32 KB

**Sheet: How to fill in**

| Pogue's Run Kitchens: Equipment Repair Log |   |
|---|---|
| Repair Log |   |
| One line per visit | One line for each ticket, in date order. Keep the line numbers going. |
| PM visits | One line for the whole visit, with the units listed. Anything repaired or replaced during the PM gets its own line under the same ticket. Filters, cleaning and adjustments that are part of every PM stay on the PM line. |
| Type | BD = service or emergency call.  FU = return visit to finish or check a job.  PM = scheduled PM visit.  PF = repair made during a PM. |
| Problem | What people saw: temperature, noise, water, no heat. |
| Cause | Why it broke. If nobody could tell, say so. |
| Cause code | EL electrical part failed   \|   CT control, thermostat, sensor or switch failed   \|   ME worn or seized motor, bearing, belt or blade   \|   RL refrigerant leak   \|   BL blocked or dirty (coil, burner, vent, tubing)   \|   WD water, scale or drain   \|   DR door, gasket, sweep or closer   \|   DM … |
| Parts | Quantity, part and part number. Main parts and refrigerant only, no cleaners, nitrogen or tape. |
| Hours out | From the time it was reported to the time it was back in service. 0 if it kept running. If it took more than one visit, put the total on the line that got it running again, and on the earlier line leave it blank and say which ticket has it. |
| Status | P = finished.  T = temporary repair, running.  R = return visit needed. |
| Other tabs |   |
| Equipment | If a unit, a compressor or a control was changed, or a setting or filter interval is different, change the row. Put the date and the old model and serial in Changes. |
| Refrigerant | One line each time refrigerant goes into a unit, any size. Net added = charged minus recovered. Days = days since refrigerant was last added to that unit, 365 at most. Yearly leak rate = (net added / full charge) x (365 / days). Our limit is 20% for refrigeration and 10% for air conditioning. Over … |
| Open and Temporary | Every line with status T or R goes here. When it is finished, fill in the closing ticket and date. Closed ones stay on the list. |
| Repeat Breakdowns | Any unit with 3 or more BD lines since January 1. One row per unit. Hours out is the total of its BD hours for the year, including hours shown on a return visit line. |

**Sheet: Repair Log**

| Repair Log 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Entered through December 10, 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Line | Date reported | Time | Ticket | Unit | Type | Problem | Cause of malfunction | Cause code | Work done | Parts replaced (qty, part, part no.) | Tech | Back in service | Hours out | Reading when tech left | Status |
| 1 | 2026-01-06 | 07:30 | 61213 | EF-1, MAU-1, RTU-1, RTU-2, RTU-3, UH-1, UH-2 | PM | Quarterly HVAC PM |   | PM | Changed filters, checked belts, burners and safeties. One repair, next line. | RTU and MAU filters | Vikram S. |   | 0 | All running | P |
| 2 | 2026-01-06 | 07:30 | 61213 | EF-1 | PF | Belt glazed and cracked | Worn belt, about 2 yrs on it | ME | Changed belt, set tension | (1) belt B52, BLT-B52 | Vikram S. |   | 0 | 18.2 A, plate 21 | P |
| 3 | 2026-01-15 | 06:50 | 61458 | RTU-3 | BD | No heat in Packaging, 55F | Ignition control board not putting out spark. Gas valve and electrode OK. | CT | Changed ignition control, ran 3 heat cycles | (1) ignition control IGN-4021 | Vikram S. | 2026-01-15 10:20 | 3.5 | Supply 112F | P |
| 4 | 2026-01-22 | 05:30 | 61644 | MAU-1 | BD | No heat, burner locking out | Flame rod coated with lint and grease, weak flame signal | BL | Cleaned rod and burner, signal back to 4.1 uA | None | Linh M. | 2026-01-22 07:45 | 2.25 | Discharge 68F | P |
| 5 | 2026-01-27 | 08:10 | 61781 | UH-1 | BD | Dock heater not coming on | Thermostat wire cut by a pallet | DM | Ran new wire in conduit | (25 ft) 18/2 stat wire | Vikram S. | 2026-01-27 10:25 | 2.25 | Cycling on stat | P |
| 6 | 2026-02-10 | 05:10 | 62170 | WF-1 | BD | Box at 8F, coil iced | Door held open by a pallet most of the night, wet air iced the coil | DR | Cleared ice, ran extra defrost. Crew told. | None | Hassan G. | 2026-02-10 08:10 | 3 | Box -2F falling | P |
| 7 | 2026-02-24 | 07:20 | 62552 | RTU-1 | BD | No air in Production | Blower belt broke, worn out | ME | Changed belts, checked sheaves | (2) belt BX68, BLT-BX68 | Vikram S. | 2026-02-24 09:05 | 1.75 | Blower 13.6 A | P |
| 8 | 2026-03-03 | 07:15 | 62738 | BC-1, DK-1, IM-1, IM-2, PR-1, RI-1, RI-2, WC-1, WC-2, WC-3, WF-1, WF-2 | PM | Quarterly refrigeration PM |   | PM | Cleaned condensers, checked charge, defrost, drains and doors. One repair, next line. | None | Linh M. |   | 0 | All at setpoint | P |
| 9 | 2026-03-03 | 07:15 | 62738 | WF-2 | PF | Door frame iced at the latch side | Frame heater wire burned open | EL | Changed heater wire | (1) door heater wire DHW-240 | Linh M. |   | 0 | 1.1 A | P |
| 10 | 2026-03-11 | 09:30 | 62960 | IM-1 | BD | Low ice, cubes hollow | Scale on evaporator and water tubes, water filter plugged | WD | Delimed, sanitized, changed filter | (1) water filter WF-20S | Linh M. |   | 0 | Freeze 25 min | P |
| 11 | 2026-03-18 | 07:10 | 63154 | WF-2 | BD | Box at +1F, set -10F | Low on refrigerant, king valve stem packing leaking | RL | Repacked and tightened stem, leak checked, added 9 lb R-404A | (1) packing kit, 9 lb R-404A | Hassan G. | 2026-03-18 11:55 | 4.75 | Box -4F falling, 15# suct | R |
| 12 | 2026-03-27 | 10:00 | 63400 | WF-2 | FU | Leak recheck | See line 11 | RL | Checked king valve with electronic detector, no leak | None | Hassan G. |   | 0 | Box -10F | P |
| 13 | 2026-04-07 | 07:30 | 63696 | EF-1, MAU-1, RTU-1, RTU-2, RTU-3, UH-1, UH-2 | PM | Quarterly HVAC PM |   | PM | Changed filters, washed condenser coils, checked cooling. One repair, next line. | RTU and MAU filters | Vikram S. |   | 0 | All running | P |
| 14 | 2026-04-07 | 07:30 | 63696 | RTU-2 | PF | Condenser fan slow to start | Run capacitor weak, 3.1 of 5 mfd | EL | Changed capacitor | (1) cap 5 mfd 440V, CAP-5-440 | Vikram S. |   | 0 | 1.9 A | P |
| 15 | 2026-04-21 | 13:40 | 64080 | BC-1 | BD | Won't finish a chill cycle, probe error | Food probe cable crushed in the door | DM | Changed probe, checked against ice water | (1) food probe BCP-10 | Hassan G. | 2026-04-21 15:55 | 2.25 | Probe 32.4F in ice | P |
| 16 | 2026-05-05 | 08:20 | 64458 | WC-2 | BD | Box at 43F, set 36F | Door closer broken, door sitting open 3 in. | DR | Changed closer, lined up door | (1) door closer DC-1095 | Vikram S. | 2026-05-05 10:50 | 2.5 | Box 38F | P |
| 17 | 2026-05-19 | 11:15 | 64841 | RI-1 | BD | Cooler at 47F | Condenser coil plugged with flour | BL | Cleaned coil and fan | None | Vikram S. | 2026-05-19 12:45 | 1.5 | Box 39F | P |
| 18 | 2026-06-02 | 07:15 | 65220 | BC-1, DK-1, IM-1, IM-2, PR-1, RI-1, RI-2, WC-1, WC-2, WC-3, WF-1, WF-2 | PM | Quarterly refrigeration PM |   | PM | Cleaned condensers (cottonwood heavy), checked charge, defrost, drains and doors. One repair, next line. | None | Linh M. |   | 0 | All at setpoint | P |
| 19 | 2026-06-02 | 07:15 | 65220 | WC-1 | PF | Evap fan #2 noisy | Fan blade cracked at the hub | ME | Changed blade | (1) fan blade 12 in. CW | Linh M. |   | 0 | Quiet, 0.9 A | P |
| 20 | 2026-06-16 | 10:05 | 65612 | RTU-2 | BD | Offices at 79F, no cooling | Thermostat not sending a Y call, dead output | CT | Changed thermostat, set schedule | (1) thermostat TST-8320 | Vikram S. | 2026-06-16 12:20 | 2.25 | Supply 56F | P |
| 21 | 2026-06-30 | 06:40 | 65991 | WC-3 | BD | Box at 43F, set 36F | Low pressure switch stuck open, compressor not starting | CT | Changed LP switch, set 20 in / 5 out | (1) LP switch LPS-6100 | Linh M. | 2026-06-30 09:25 | 2.75 | Box 38F, 49# suct | P |
| 22 | 2026-07-07 | 07:30 | 66178 | EF-1, MAU-1, RTU-1, RTU-2, RTU-3, UH-1, UH-2 | PM | Quarterly HVAC PM |   | PM | Changed filters, checked belts, amps and drains. No repairs. | RTU and MAU filters | Vikram S. |   | 0 | All running | P |
| 23 | 2026-07-14 | 12:30 | 66376 | RTU-1 | BD | Production at 77F, circuit 2 not keeping up | Low on refrigerant, Schrader core leaking on circuit 2 | RL | Changed core and cap, leak checked, added 2.0 lb R-410A | (1) Schrader core, 2.0 lb R-410A | Vikram S. | 2026-07-14 15:15 | 2.75 | SC 10F both circuits | P |
| 24 | 2026-07-20 | 13:05 | 66537 | RTU-3 | BD | Packaging hot, unit off on high head | Condenser fan capacitor failed, fan not running | EL | Changed capacitor, reset, checked fan amps | (1) cap 7.5 mfd 440V, CAP-7.5-440 | Vikram S. | 2026-07-20 15:35 | 2.5 | Supply 57F | P |
| 25 | 2026-07-23 | 09:00 | 66620 | IM-1 | BD | Slow ice, long harvest | Scale on evaporator again | WD | Delimed and sanitized. Filter left in, inside its 6 months. | None | Linh M. |   | 0 | Freeze 26 min | P |
| 26 | 2026-08-06 | 10:20 | 67002 | RI-2 | BD | Freezer at 15F, set 0F | Condenser coil plugged with lint and flour | BL | Cleaned coil, checked fans | None | Vikram S. | 2026-08-06 12:05 | 1.75 | Box 4F falling | P |
| 27 | 2026-08-19 | 03:20 | 67353 | WF-1 | BD | Box at 10F, both coils iced | Not found for sure. Defrost clock was 3 hrs slow, put it down to a power blip. | CT | Cleared ice, set clock to time, ran one good defrost | None | Hassan G. | 2026-08-19 08:35 | 5.25 | Box 0F falling | P |
| 28 | 2026-08-25 | 14:15 | 67521 | EF-1 | BD | Squealing on the roof | Shaft bearing dry and worn | ME | Greased to keep it running, bearings ordered | None | Vikram S. |   | 0 | Running, noisy | T |
| 29 | 2026-09-01 | 07:15 | 67712 | BC-1, DK-1, IM-1, IM-2, PR-1, RI-1, RI-2, WC-1, WC-2, WC-3, WF-1, WF-2 | PM | Quarterly refrigeration PM |   | PM | Cleaned condensers, checked charge, defrost, drains and doors. One repair, next line. | None | Linh M. |   | 0 | All at setpoint | P |
| 30 | 2026-09-01 | 07:15 | 67712 | WC-3 | PF | Gap under door | Door sweep torn | DR | Changed sweep | (1) door sweep 42 in. | Linh M. |   | 0 | Sealed | P |
| 31 | 2026-09-02 | 13:00 | 67740 | EF-1 | FU | Bearings in | See line 28 | ME | Changed both shaft bearings, lined up and greased | (2) pillow block 1-3/16 in. | Vikram S. |   | 0 | 18.0 A, quiet | P |
| 32 | 2026-09-09 | 06:15 | 67922 | WC-1 | BD | Box at 42F, set 36F | Liquid line solenoid coil burned open | EL | Changed coil | (1) solenoid coil 208/240V | Linh M. | 2026-09-09 08:30 | 2.25 | Box 38F | P |
| 33 | 2026-09-22 | 10:40 | 68281 | IM-2 | BD | Bin overfilling, won't shut off | Bin thermostat stuck closed | CT | Stat ordered. Kitchen to turn the machine off by hand when the bin is full. | None | Linh M. |   | 0 | Makes good ice | T |
| 34 | 2026-10-02 | 08:15 | 68559 | IM-1 | BD | Not keeping up with ice, cubes small and cloudy | Hard water scale on the ice plates and water tubes, and the water filter was plugged. The water tested very hard (19 grains), and the filter does not last 6 months here. | WD | Removed the scale, sanitized, changed the filter. Filter will now be changed every 3 months, approved by Alan Young. | (1) water filter WF-20S | Linh M. |   | 0 | Freeze 24 min, harvest 2 min 40 sec | P |
| 35 | 2026-10-05 | 07:10 | 68635 | EF-1, MAU-1, RTU-1, RTU-2, RTU-3, UH-1, UH-2 | PM | Quarterly HVAC PM and heating startup |   | PM | Changed rooftop unit filters, washed MAU-1 filters, checked belts, greased EF-1 bearings. Fired all burners and tested safeties. No cracks in the heat exchangers. Three repairs, next lines. | (20) filter 20x25x2, FLT-20252 | Vikram S. |   | 0 | All running | P |
| 36 | 2026-10-05 | 07:10 | 68635 | RTU-2 | PF | Blower belt cracked all the way around | Belt worn out from age | ME | Changed belt | (1) belt AX40, BLT-AX40 | Vikram S. |   | 0 | Blower 5.1 A | P |
| 37 | 2026-10-05 | 07:10 | 68635 | RTU-3 | PF | Compressor contactor (the switch that starts the compressor) losing voltage, 9 V | Contact points badly pitted | EL | Changed contactor. Voltage loss now 0.2 V. | (1) contactor 3-pole 40 A, 24 V coil, CON-3P40-24 | Vikram S. |   | 0 | 0.2 V loss | P |
| 38 | 2026-10-05 | 07:10 | 68635 | UH-2 | PF | Dock heater lit, then dropped out on 2 of 4 tries | Dirty flame sensor, so the heater could not tell it was lit | BL | Cleaned flame sensor, 6 good starts in a row | None | Vikram S. |   | 0 | Flame signal 2.8 uA (was 0.4) | P |
| 39 | 2026-10-08 | 21:40 | 68728 | WF-1 | BD | Freezer alarm, 14F and climbing | One of the 3 defrost heaters on coil #2 burned open, so that coil was not fully defrosting. It iced solid and no air could get through. | EL | Cleared the ice, changed the heater, checked that all heaters on both coils draw the right amps | (1) defrost heater 1450 W 208 V, HTR-1450-208 | Hassan G. | 2026-10-09 03:10 | 5.5 | Box 2F and falling, set -5F | P |
| 40 | 2026-10-14 | 06:20 | 68880 | WF-2 | BD | Box at +6F, set -10F | Low on refrigerant. A flare nut cracked on the small tubing at the expansion valve on coil #1 and leaked. | RL | Remade the joint with a new nut, pressure tested, added 14 lb R-404A. Leak checked after it was cold, no leak. Second check needed within 10 days. | (1) flare nut 1/4 in., FLR-N14; 14 lb R-404A | Linh M. | 2026-10-14 12:50 | 6.5 | Box -3F and falling, suction 15 psi | R |
| 41 | 2026-10-16 | 09:30 | 68941 | WC-2 | BD | Box at 44F, set 36F | One of 3 coil fans stopped. Motor bearings worn out and seized. Coil was also matted with cardboard dust on that side. | ME | Changed the fan motor, cleaned the coil and drain pan | (1) evaporator fan motor 115 V, MTR-EC-115 | Vikram S. | 2026-10-16 13:00 | 3.5 | Box 38F, all 3 fans 0.5 A | P |
| 42 | 2026-10-20 | 11:05 | 69052 | PR-1 | BD | Prep room at 58F and rising, set 50F | Condenser fan #1 on the roof stopped, motor bearings seized. Pressure went too high and the safety switch shut the unit off. | ME | Changed the fan motor, blade and capacitor. Reset the safety switch and ran it 45 min, no more trips. | (1) fan motor 1/2 HP, MTR-12-1075; (1) blade 24 in., BLD-24-CW; (1) cap 7.5 mfd 440V, CAP-7.5-440 | Vikram S. | 2026-10-20 15:20 | 4.25 | Room 51F, head pressure 225 psi | P |
| 43 | 2026-10-22 | 13:00 | 69104 | WF-2 | FU | Second leak check | See line 40 | RL | Checked the repaired joint with electronic detector and bubbles, no leak. Checked the rest of the piping, no leak found. | None | Linh M. |   | 0 | Box -10F, suction 15 psi | P |
| 44 | 2026-10-26 | 14:20 | 69215 | DK-1 | BD | Loud noise from the dock cooler. Staff shut it off. | Forklift mast hit the cooler and pushed the fan #2 guard into the blade. Blade bent. | DM | Changed the blade. Bent the guard back and strapped it on for now. New guard ordered. | (1) fan blade 16 in., BLD-16-CCW | Vikram S. | 2026-10-26 16:50 | 2.5 | Dock 40F, set 38F. Fan 0.9 A | T |
| 45 | 2026-10-29 | 04:35 | 69294 | WF-1 | BD | Box at 11F, both coils iced again | The sensor that ends each defrost was bad. It stopped defrost at about 30F instead of 55F and left ice behind. The defrost clock was also wrong, showing 11:15 at 5:45. | CT | Changed the sensor, set the clock, ran a full defrost, both coils clear. Left door sweep was torn and letting in wet air. Taped it for now, new sweep needed. | (1) defrost termination thermostat 55F, DTS-L55 | Hassan G. | 2026-10-29 10:05 | 5.5 | Box 1F and falling, set -5F | T |
| 46 | 2026-11-04 | 05:50 | 69456 | BC-1 | BD | Blast chiller dead, breaker tripped | One of the 3 poles in the compressor contactor (the switch that starts it) burned away. The compressor ran on 2 of its 3 power legs until the motor burned out. | EL | Found the burned-out compressor, removed 23.5 lb R-404A for reclaim, locked the unit out. Parts ordered for next morning. Hours out are on ticket 69482. | None | Hassan G. |   |   | Locked out | R |
| 47 | 2026-11-05 | 08:10 | 69482 | BC-1 | FU | New compressor to go in | See line 46 | EL | Changed the compressor, contactor and drier, and added a temporary cleanup drier. Pressure tested, no leaks. Put in a full 26 lb charge. Ran one full chill cycle with product. Return needed in a week to take out the cleanup drier and retest the oil. | (1) compressor Copeland ZB45KCE-TF5, serial 26H41877C; (1) contactor 3-pole 50 A, CON-3P50-208; (1) liquid drier DRL-305S; (1) cleanup drier DRS-BO-118; 26 lb R-404A | Hassan G. | 2026-11-05 16:20 | 34.5 | Compressor 18.1 / 18.3 / 18.0 A | R |
| 48 | 2026-11-09 | 05:25 | 69591 | MAU-1 | BD | Makeup air blowing cold, kitchen at 52F | The small sensing tube to the airflow switch was packed with greasy lint. The switch could not sense the air moving, so it would not let the burner light. | BL | Blew out both sensing tubes, 5 good starts | None | Linh M. | 2026-11-09 08:40 | 3.25 | Discharge 67F, set 68F | P |
| 49 | 2026-11-10 | 13:15 | 69621 | WC-1 | BD | QA temperature logger showing 44F on and off all day | Nothing wrong with the cooler. The logger probe was hung on the door frame by the strip curtain and read warm each time the door opened. | NF | Checked the box: air 36.2F, product 36.8F. Moved the probe into the return air with Isabella Wong. It now matches our thermometer within 0.5F. | None | Vikram S. |   | 0 | Return air 36.2F, set 36F | P |
| 50 | 2026-11-12 | 13:30 | 69680 | BC-1 | FU | One-week check after the compressor change | See line 46 | EL | Oil test good. Took out the cleanup drier and put in a new liquid drier. No refrigerant added. | (1) liquid drier DRL-305S | Hassan G. |   | 0 | 17.8 / 18.0 / 17.9 A, oil clean | P |
| 51 | 2026-11-13 | 09:10 | 69704 | RI-2 | BD | Freezer at 29F, food going soft | Tubing in the evaporator coil corroded through and the refrigerant leaked out | RL | Unplugged and tagged it. A new coil plus labor was over half the price of a new freezer, so Alan Young approved replacing it. Hours out are on ticket 69838. | None | Vikram S. |   |   | Unplugged | R |
| 52 | 2026-11-16 | 07:00 | 69788 | RTU-3 | BD | No heat in Packaging, 54F | The inducer fan (pulls burner exhaust out) would not turn, motor bearings seized. The safety switch locked the heat out. | ME | Changed the inducer fan assembly and gasket, 4 good heat cycles | (1) inducer assembly with gasket, IND-RTU-120 | Vikram S. | 2026-11-16 11:45 | 4.75 | Supply 110F | P |
| 53 | 2026-11-17 | 10:20 | 69815 | PR-1 | BD | Water dripping off the prep room coil by line 2. QA stopped the line. | Drain line plugged with slime at the trap, so the drain pan filled up and ran over | WD | Cleared the line and flushed it with sanitizer. Added a cleanout so it can be flushed at every PM. | (1) cleanout tee 1 in., FIT-TEE-CO | Linh M. | 2026-11-17 12:50 | 2.5 | Room 50F, pan dry | P |
| 54 | 2026-11-18 | 08:30 | 69838 | RI-2 | FU | New freezer to go in | See line 51 | RL | Installed the new freezer on its own circuit. It pulled down to 0F in 1 hr 50 min. Old freezer hauled off. | (1) reach-in freezer True T-49F-HC, serial 11508264 | Vikram S. | 2026-11-18 11:30 | 122.333 | Box 0F, set 0F | P |
| 55 | 2026-11-20 | 02:50 | 69886 | WF-1 | BD | Box at 16F, both coils iced full | The defrost clock motor was failing. It kept stalling and restarting, so the freezer was skipping defrosts. It was 6 hours behind, 3 weeks after being set. | CT | Took out the clock and put in an electronic defrost control. Heaters and sensor tested good. Ran a defrost, both coils clear. Return needed in about 10 days to read the control history. | (1) electronic defrost control 208 V, EDC-208-4, serial EDC2618834 | Hassan G. | 2026-11-20 09:20 | 6.5 | Box 0F and falling, set -5F | R |
| 56 | 2026-11-24 | 10:00 | 70000 | DK-1 | FU | New fan guard in | See line 44 | DM | Took off the bent guard and straps, put on the new guard. Told Henry Gardner a bollard by door 3 would keep forklifts off it. | (1) fan guard 16 in., GRD-16-DK | Vikram S. |   | 0 | Dock 38F, set 38F | P |
| 57 | 2026-12-01 | 07:40 | 70194 | UH-2 | BD | Dock heater by door 3 not heating | Bird nest packed in the vent cap. The cap screen had rusted out. With the vent blocked, the safety switch would not let it light. | BL | Cleared the vent, 5 good starts. Wired mesh over the cap for now. New screened cap ordered. | (1 ft) wire mesh 1/2 in., HWC-12 | Linh M. | 2026-12-01 10:25 | 2.75 | Cycling on thermostat | T |

… (9 more rows in the original file)

**Sheet: Equipment**

| Equipment List |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 2140 Nowland Ave, Indianapolis, IN 46201 |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Description | Make / model | Serial no. | Compressor | Compressor serial | Refrigerant | Full charge (lb) | Setpoint | Settings, filters, belts | In service | Changes |
| WC-1 | Raw protein cooler, remote air-cooled | Bohn, 1 evap | D19C04417 | Copeland ZB21KCE-TF5 | 19C70216K | R-448A | 18 | 36F | Off-cycle defrost 4x/day | 2019-06-10 |   |
| WC-2 | Produce cooler, remote air-cooled | Bohn, 1 evap (3 fans) | D19C04418 | Copeland ZB21KCE-TF5 | 19C70233K | R-448A | 20 | 36F | Off-cycle defrost 4x/day | 2019-06-10 |   |
| WC-3 | Finished goods cooler, remote air-cooled | Bohn, 3 evaps | D21D01102 | Copeland ZB58KCE-TFD | 21C11940L | R-448A | 62 | 36F | Off-cycle defrost 4x/day | 2021-06-14 |   |
| WF-1 | Ingredient freezer, remote air-cooled | Bohn, 2 evaps | D19C04425 | Copeland ZF18K4E-TF5 | 19C68804R | R-404A | 46 | -5F | Electric defrost, electronic control, 4x/day (2 AM, 8 AM, 2 PM, 8 PM), 35 min max, ends at 55F | 2019-06-10 | 11/20/26: failing mechanical defrost clock replaced with electronic control, serial EDC2618834. Old clock model and serial not recorded. 10/29/26: new defrost termination thermostat, 55F. |
| WF-2 | Finished goods freezer, remote air-cooled | Bohn, 3 evaps | D19C04431 | Copeland ZF33K4E-TWC | 19B55127R | R-404A | 88 | -10F | Electric defrost, electronic control, 4x/day, 40 min max | 2019-06-10 |   |
| BC-1 | Blast chiller, remote condensing unit on roof | Roll-in, 1 rack | BC190388 | Copeland ZB45KCE-TF5 | 26H41877C | R-404A | 26 | 38F product | HACCP soft/hard chill | 2019-06-10 | 11/5/26: new compressor, same model. Old one was Copeland ZB45KCE-TF5, serial 19D20951C. |
| PR-1 | Prep room cooling, remote air-cooled | Bohn, 2 evaps | D19C04440 | Copeland ZB45KCE-TF5 | 19C71350C | R-448A | 38 | 50F | Off-cycle defrost 3x/day | 2019-06-10 |   |
| DK-1 | Shipping dock cooler, remote air-cooled | Bohn, 1 evap (2 fans) | D19C04446 | Copeland ZB30KCE-TF5 | 19C70988K | R-448A | 24 | 38F | Off-cycle defrost 4x/day | 2019-06-10 |   |
| IM-1 | Ice machine, main kitchen | Hoshizaki KM-901MAJ | E31207B | Self-contained |   | R-404A | 2.9 | Full bin | Water filter every 3 months | 2020-02-18 | 10/2/26: filter interval cut from 6 months to 3, hard water plugs it sooner |
| IM-2 | Ice machine, packaging | Hoshizaki KM-660MAJ | C40661D | Self-contained |   | R-404A | 2.1 | Full bin | Water filter every 6 months | 2022-04-05 | Bin thermostat 12/2/26 |
| RI-1 | Reach-in cooler, bakery | True T-49-HC | 9144207 | Self-contained |   | R-290 | 0.2 | 38F |   | 2018-03-20 | Moved from old kitchen 2019 |
| RI-2 | Reach-in freezer, test kitchen | True T-49F-HC | 11508264 | Self-contained |   | R-290 | 0.24 | 0F |   | 2026-11-18 | 11/18/26: new freezer. Old one was True T-49F-HC, serial 8876310, in service 8/15/17, moved from old kitchen 2019. |
| RTU-1 | Production, 15 ton gas/electric | Trane YCD180 | 191411207D | 2 circuits |   | R-410A | 26 | 68F / 72F | (8) 20x25x2, (2) BX68 | 2019-05-22 |   |
| RTU-2 | Offices, 7.5 ton gas/electric | Trane YSC092 | 191410886L | 1 circuit |   | R-410A | 12.5 | 70F / 74F | (4) 20x25x2, (1) AX40, economizer | 2019-05-22 | Thermostat 6/16/26 |
| RTU-3 | Packaging, 10 ton gas/electric | Trane YSC120 | 191410913L | 1 circuit |   | R-410A | 14.5 | 65F / 74F | (8) 20x25x2, (1) BX46 | 2019-05-22 |   |
| MAU-1 | Kitchen makeup air, direct fired | Greenheck, 6,000 CFM | 16220418 |   |   |   |   | 68F discharge | Washable filters, (2) BX60 | 2019-05-22 |   |
| EF-1 | Kitchen exhaust, roof | Greenheck, upblast | 16220421 |   |   |   |   |   | (1) B52 | 2019-05-22 | Bearings 9/2/26 |
| UH-1 | Dock heater, door 1 | Reznor UDAP-100 | BSH19A2204 |   |   |   |   | 55F | Power vented | 2019-10-03 |   |
| UH-2 | Dock heater, door 3 | Reznor UDAP-100 | BSH19A2209 |   |   |   |   | 55F | Power vented | 2019-10-03 |   |

**Sheet: Refrigerant**

| Refrigerant Added |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| First entry for a unit uses the in-service date, or the last add in the old paper log, for Last time added |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Ticket | Unit | Refrigerant | Full charge (lb) | Recovered (lb) | Charged (lb) | Net added (lb) | Last time added | Days (365 max) | Yearly leak rate | Our limit | Over limit? | Where it leaked | Date fixed | Checked same day |
| 2024-09-12 | 57318 | BC-1 | R-404A | 26 | 0 | 3 | 3 | 2019-06-10 | 365 | 0.1154 | 0.2 | No | Flare at TXV inlet | 2024-09-12 | 9/12/24 electronic, OK |
| 2025-05-06 | 59204 | WF-2 | R-404A | 88 | 0 | 6 | 6 | 2023-11-08 | 365 | 0.0682 | 0.2 | No | Braze joint, suction line at evap #3 | 2025-05-06 | 5/6/25 electronic, OK |
| 2025-08-20 | 60127 | WC-3 | R-448A | 62 | 0 | 4.5 | 4.5 | 2021-06-14 | 365 | 0.0726 | 0.2 | No | Receiver sight glass seal | 2025-08-20 | 8/20/25 electronic, OK |
| 2026-03-18 | 63154 | WF-2 | R-404A | 88 | 0 | 9 | 9 | 2025-05-06 | 316 | 0.1181 | 0.2 | No | King valve stem packing | 2026-03-18 | 3/18/26 electronic, OK |
| 2026-07-14 | 66376 | RTU-1 | R-410A | 26 | 0 | 2 | 2 | 2019-05-22 | 365 | 0.0769 | 0.1 | No | Schrader core, circuit 2 | 2026-07-14 | 7/14/26 electronic, OK |
| 2026-10-14 | 68880 | WF-2 | R-404A | 88 | 0 | 14 | 14 | 2026-03-18 | 210 | 0.2765 | 0.2 | Yes | Cracked flare nut at the expansion valve, coil #1 | 2026-10-14 | 10/14/26 electronic, OK |
| 2026-11-05 | 69482 | BC-1 | R-404A | 26 | 23.5 | 26 | 2.5 | 2024-09-12 | 365 | 0.0962 | 0.2 | No | No leak found. Compressor change: old 23.5 lb taken out 11/4/26 (ticket 69456), new 26 lb put in. | n/a | 11/5/26 nitrogen pressure test, OK |
| 2026-12-03 | 70244 | WF-2 | R-404A | 88 | 52 | 63 | 11 | 2026-10-14 | 50 | 0.9125 | 0.2 | Yes | Condenser tube bend, rubbed through on sheet metal | 2026-12-03 | 12/3/26 electronic, OK |
| 2026-12-07 | 70355 | WC-3 | R-448A | 62 | 0 | 5 | 5 | 2025-08-20 | 365 | 0.0806 | 0.2 | No | Valve core in the suction service port | 2026-12-07 | 12/7/26 electronic, OK |

… (more columns in the original file)

**Sheet: Open and Temporary**

| Open and Temporary Repairs |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Unit | Ticket | Date | Status | What is temporary or not finished | What will finish it | PO / due date | Closed by ticket | Date closed |
| WF-2 | 63154 | 2026-03-18 | R | King valve leak needs a second check | Leak check at the king valve |   | 63400 | 2026-03-27 |
| EF-1 | 67521 | 2026-08-25 | T | Shaft bearing greased to keep it running | Change both shaft bearings |   | 67740 | 2026-09-02 |
| IM-2 | 68281 | 2026-09-22 | T | Bin thermostat bad, kitchen turns machine off by hand | Change bin thermostat | On order, no date given | 70219 | 2026-12-02 |
| WF-2 | 68880 | 2026-10-14 | R | Repaired joint at coil #1 needs a second leak check | Leak check within 10 days | Due 10/24/26 | 69104 | 2026-10-22 |
| DK-1 | 69215 | 2026-10-26 | T | Bent fan guard strapped on after the forklift hit | New fan guard | On order, no date given | 70000 | 2026-11-24 |
| WF-1 | 69294 | 2026-10-29 | T | Torn sweep on the left door, taped | New 48 in. door sweep |   | 70195 | 2026-12-01 |
| BC-1 | 69456 | 2026-11-04 | R | Compressor burned out, unit locked out | New compressor, contactor and driers | Parts due 11/5/26 | 69482 | 2026-11-05 |
| BC-1 | 69482 | 2026-11-05 | R | Temporary cleanup drier in the line, oil needs a retest | Take out the cleanup drier, retest the oil | Due 11/12/26 | 69680 | 2026-11-12 |
| RI-2 | 69704 | 2026-11-13 | R | Freezer leaking inside the coil, unplugged and tagged | New freezer |   | 69838 | 2026-11-18 |
| WF-1 | 69886 | 2026-11-20 | R | New defrost control needs to be checked after it has run a while | Read the control history in about 10 days | Due about 11/30/26 | 70195 | 2026-12-01 |
| UH-2 | 70194 | 2026-12-01 | T | Wire mesh over the vent cap to keep birds out | New screened vent cap | PO 20877, due 12/14/26 |   |   |
| WF-2 | 70244 | 2026-12-03 | R | Repaired tube bend on the condenser needs a second leak check | Leak check within 10 days | Due 12/13/26 |   |   |
| RTU-2 | 70380 | 2026-12-08 | T | Outside air damper locked at minimum by hand, no free cooling | New damper motor | PO 20931, due 12/18/26 |   |   |
| DK-1 | 70413 | 2026-12-09 | T | General purpose contactor in place of the correct one. Compressor oil heater wired to stay on all the time. | Correct contactor, and oil heater wired back to normal | PO 20944, due 12/15/26 |   |   |

**Sheet: Repeat Breakdowns**

| Repeat Breakdowns (3 or more BD calls in the year) |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| 2026 counted through December 10, 2026 |   |   |   |   |   |   |   |
| Year | Unit | BD calls | Tickets | Hours out | What was actually wrong | What was done to stop it | Still open |
| 2025 | WC-2 | 3 | 58412, 59377, 60188 | 9.75 | Same cause twice. TXV screen plugged with debris from a filter drier that had broken down. The other call was a blown control fuse and had nothing to do with it. | Changed the drier and the TXV on 9/4/25. No TXV trouble since. | None |
| 2026 | WF-1 | 5 | 62170, 67353, 68728, 69294, 69886 | 25.75 | Skipped and short defrosts, so ice built up and blocked the air. The main fault was a failing defrost clock that kept stalling (found 11/20). It most likely caused the August breakdown too. The clock was wrong on 8/19 and 10/29, and both times it was reset, not replaced. Two other defrost parts had … | Changed the heater (10/8) and the sensor (10/29). Replaced the clock with an electronic defrost control (11/20). New door sweep (12/1). It is fixed: at the 12/1 check all 44 defrosts since 11/20 had run and finished properly. Coils were clear and the box was at -5F on 12/1 and 12/2. No breakdown … | None |
| 2026 | WF-2 | 3 | 63154, 68880, 70244 | 18.75 | Three refrigerant leaks in three different places: the king valve stem (March), a cracked flare nut at coil #1 (October), and a condenser tube bend that rubbed through because a clamp was missing (December). The earlier repairs passed their second checks, and the October joint was not leaking in … | March: repacked the valve. October: remade the joint with a new nut. December: brazed the hole and put on a cushioned clamp so it cannot rub. The December repair passed its same-day leak check but is not confirmed until the second check. | Yes. Second leak check on the December repair is due 12/13/26. |
| 2026 | IM-1 | 3 | 62960, 66620, 68559 | 0 | Same cause all three times. Hard water left scale on the ice plates and tubes. The water tested 19 grains, and the filter plugs up well before its old 6-month change date. | Removed the scale and changed the filter 10/2. Filter is now changed every 3 months with the quarterly PM, first one done 12/2. Plates were clean that day and ice making was normal. The machine kept running each time, so no hours out. | None |
| 2026 | RTU-3 | 3 | 61458, 66537, 69788 | 10.75 | Three different parts, with no common cause found: ignition control (January, no heat), condenser fan capacitor (July, no cooling), and inducer fan motor with seized bearings (November, no heat). | Changed each failed part. Also changed a worn compressor contactor at the October PM before it failed. No breakdown since 11/16. | None |
