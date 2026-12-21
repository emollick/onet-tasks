# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Note\_to\_Lawrence\_black\_line\_rate.docx

[Open the file](output/Note_to_Lawrence_black_line_rate.docx) · Word document, 38 KB

**Wabansia Motion Works LLC**

January 16, 2026

Lawrence James, Cragin Anodizing & Finishing, Inc.

**Re: How fast the black line goes, and your four ideas**

Lawrence,

**As it sits, the line does just over 3 racks an hour (3.15) and gets 21 racks back on the stand by 2:15. That is 2,016 brackets a shift. It does not make your 3-1/2 an hour or your 28 a day.** A seventh flight bar gets you the 3-1/2 an hour, at 3.58, and takes the day to 24. Nothing on your list gets 28 in the shift you run.

The reason 3-1/2 times eight does not make 28: the first rack needs about an hour and 40 minutes to go down the line and come back, and you can’t leave any in the tanks at night. So with seven bars the last rack has to leave the stand by about 12:25.

Here is what each idea does on its own:

| **Your idea**                                       | **Racks an hour** | **Racks a shift** | **What I’d say**                                                                                                                                                  |
|-----------------------------------------------------|-------------------|-------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **As it sits**                                      | 3.15              | 21                | All six bars are in use, and the robot waits on them.                                                                                                             |
| **1. Bigger rectifiers, \$42,600 plus electrician** | 3.39              | 23                | Helps some, still short. You have three anodize tanks sharing the work, so anodize isn’t the hold-up.                                                             |
| **2. Second loader, \$52,000 a year**               | 3.15              | 21                | No gain. The swap goes faster, but the line isn’t waiting on the swap.                                                                                            |
| **3. Five seconds off every drip, free**            | 3.31              | 23                | Can’t do it now. The etch is already at Pam’s five-second minimum. The rest means refiling with the water district, about 90 days, and more acid gets to the dye. |
| **4. Seventh flight bar, \$2,850**                  | **3.58**          | **24**            | **Best money on the list. Three more racks a day.**                                                                                                               |

**Two together?** Not now. Once you have the seventh bar, the robot is busy nearly the whole time, so bigger rectifiers or a second loader on top of it add nothing. The bar plus shorter drips would do 3.73 an hour and 25 a shift. That is one more rack a day for a new filing and a risk to the dye, and I wouldn’t.

**What I’d do**

1.  Order the seventh bar. Kyle needs about two weeks. His price is the bar and hooks, so you also need one more set of RK-22 splines if you don’t have a spare.

2.  Run all three rectifiers at 970 amps, not 1,000. It sounds backward, but it has each rack finishing when the robot is there to get it. The 3.15 and the 3.58 both count on it. Pam should okay the setting first.

3.  Tell Harlow 21 a day now and 24 once the bar is in, not 28. If it has to be 28, it takes the seventh bar and about an hour more running. A 5:00 start puts the 28th rack back at 2:14. That is one minute to spare, so plan on a little earlier.

**One thing that can’t wait:** the heater in the etch tank (T3) has no high-temperature cut-off. The heaters in the soak (T1), etch (T3) and dye (T12) don’t shut off if the tank runs low. Please don’t leave those three on with nobody there until we have the switches in.

These numbers have the line running clean all shift with a 7-minute swap every time. A stop comes off the count. With seven bars the loader has about 20 seconds to spare each time, so keep a helper within reach.

Malia Scott

Wabansia Motion Works LLC

## WMW-2614\_device\_list\_and\_timing.xlsx

[Open the file](output/WMW-2614_device_list_and_timing.xlsx) · Excel workbook, 92 KB

**Sheet: Read me**

| WMW-2614 Cragin black line: device list and timing charts |   |   |
|---|---|---|
| Work order WMW-2614-07. Layout WMW-2614-M01 Rev 2, PS-114 Rev F, RK-22, WMW-STD-07 Rev C. |   |   |
|   | Today, six bars | Recommended, seven bars |
| Beat, s | 1144 | 1005 |
| Racks an hour | 3.1469 | 3.5821 |
| Racks back by 2:15 | 21 | 24 |
| Brackets a shift | 2016 | 2304 |
| Load stand to load stand | 01:38 | 01:41 |
| What is in here |   |   |
| Device list | Every device, gantry and panel, with our station number and the painted tank number. |   |
| IO map, Point count | Every point in CP-1. Counts feed from the map. |   |
| To buy, Wire changes | What is short, and what moves from Floyd's draft. |   |
| Today events, Today tank times | The line as it sits. |   |
| 7-bar events, 7-bar tank times | The line with one more flight bar. |   |
| Shift count, Four ideas | Rack by rack through the shift, and each of Lawrence's ideas. |   |
| Basis | Every distance, time and formula behind the charts. |   |
| Still needs an answer |   |   |
| 1. Loader and robot in the same area | Floyd. The robot keeps working down the line while the loader is inside the curtain. CP-1 knows the robot position only from the laser, and that is not a safety device. Decide whether the guarded area edge needs its own safety-rated position switch. There are two safety input points open for it … |   |
| 2. 970 amps | Pam. Both charts run all three rectifiers at 970 A (12.1 amps per sq ft). The usable range for these charts is 960 to 977 A. Her counter should be set for 34,560 amp-minutes a rack; that comes from the rule of 720, not from PS-114, so have her check it. |   |
| 3. Soak tank T1, heater | Cragin. Plastic tank. The float lights a lamp but does not drop the heater. It should not run unattended until ST03-LS1 is wired in. |   |
| 4. Etch tank T3, heater | Cragin. No high-temperature cut-off and no low-liquid switch. It should not run unattended until ST05-TS1 and ST05-LS1 are in. |   |
| 5. Dye tank T12, heater | Cragin. Plastic tank, no low-liquid switch, and a heater sheath that has been uncovered at least once. Same advice. |   |
| 6. CPU and gantry modules | Floyd. The CPU, and the 8-in and 8-out modules for the gantry node, are on the draft but not on the received list. |   |
| 7. Rectifier fault contact | Floyd. Survey does not say whether it opens or closes on a fault. |   |
| 8. 24 VDC coil draws | Floyd. Steam valve, four air valves, tray valve, beacon, horn. The cards give 0.5 A a point. |   |
| 9. RK-22 splines for bar seven | Cragin. Kyle's price is the bar and hooks. The bar also needs one more RK-22 set unless they have a spare. |   |
| Calls made where the file was silent |   |   |
| Coated area | 80.0 sq ft a bar: brackets, bare splines and cross bars. Titanium clips and plastisol-covered spline are left out. |   |
| Bars overnight | Bare bars are parked on the saddles where the chart has them at second 0, copper above solution. The last swap of the day hangs the 6:00 rack. |   |
| Travel times | Rounded up to whole seconds. The program holds each trip to the charted second, so the spare fraction does not turn into tank time. It also holds the shorter anodize trips to the longest one. |   |
| SWAP DONE runs late | The 7-bar chart leaves the loader 19 s over his 7:00. Past that, hold the whole program at second 0, not single moves, and for no more than 15 s. After that a rack in anodize has gone over its 2:00 without current. |   |
| Robot and loader | While the loader is inside, the empty robot stays at ST04 or farther east. Both charts do this. |   |
| Switches go on | The 24 PNP proximity switches in hand are assigned to the gantry and ST01 to ST09, so that end can be wired now. |   |
| Reset button and HMI | Shown on the CP-1 door. The file does not give a place for either. |   |
| Cut-offs not on the PLC | TS and LS devices break the contactor coil directly and use no points. There are 14 open inputs if Cragin wants them shown on the panel. |   |

**Sheet: Device list**

| Device list, Cragin black line, gantry and CP-1 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| WMW-2614. One row per device. Tags per WMW-STD-07. Painted tank number is what is on the tank. Yellow = to buy. |   |   |   |   |   |   |   |   |   |   |
| Tag | Tank no. painted on | Description | Location | Part number | Signal | Voltage | State when healthy | I/O address | Status | Remarks |
| ST01-PX1 | none | Bar seated, left saddle | ST01 Load stand, left saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 2:I.00 | in hand |   |
| ST01-PX2 | none | Bar seated, right saddle | ST01 Load stand, right saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 2:I.01 | in hand |   |
| ST01-PB1 | none | Push button, green, SWAP DONE | Post by load stand | PBL-22-G | DI, 1 NO | 24 VDC | Off. On only while pressed | 1:I.05 | in hand | Ends the loader's 7:00. Robot waits 10 s after it. |
| ST01-PL1 | none | Pilot light, green, LOADER OK | Post by load stand | PL-22-G | DO | 24 VDC | On = loader may step in | 5:O.09 | in hand | Comes on 10 s after the robot's last move in the guarded area. |
| ST02-PX1 | D1 | Bar seated, left saddle | ST02 Dryer, left saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 2:I.02 | in hand |   |
| ST02-PX2 | D1 | Bar seated, right saddle | ST02 Dryer, right saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 2:I.03 | in hand |   |
| ST02-TE1 | D1 | Temperature, Pt100 with 4-20 mA head. Set point 150 F air | ST02 Dryer | RTD-PT100-12T | AI, 4-20 mA | 24 VDC loop | 4 to 20 mA. Under 4 is a broken wire | 6:AI.00 | in hand | Replaces the capillary thermostat. |
| ST02-HC1 | D1 | Duct heater contactor, 18 kW | ST02 Dryer | existing | DO, through relay CR4 | 120 VAC coil | Off, or on when calling for heat | 4:O.03 | existing | CR4 coil is fed through airflow switch ST02-FS1. ST02-TS1 stays in the 120 VAC coil wire. |
| ST02-TS1 | D1 | High-temperature cut-off | ST02 Dryer | existing | Hard-wired, not to PLC | 120 VAC | Closed. Opens on high temperature | none | existing | In series with the ST02-HC1 coil. Drops the heater with the PLC dead. Manual reset, good. |
| ST02-FS1 | D1 | Airflow switch, dryer duct | ST02 dryer duct | AFS-222 | Hard-wired and DI | 24 VDC contact | On whenever dryer heat is called | 1:I.04 | in hand | 24 VDC contact, so it cannot go in the 120 VAC coil wire. Wire 4:O.03 to ST02-FS1 to the CR4 coil, and tap 1:I.04 after the switch. No air, no heat. |
| ST02-MS1 | D1 | Dryer blower DB-1, 3 HP, starter and aux | On ST02 | existing | DO through relay CR3; DI aux | 120 VAC coil; 24 VDC aux | Aux on = running | 4:O.02<br>1:I.02 | existing | Aux and coil wires already landed. Coil wire moves to the relay. |
| ST03-PX1 | T1 | Bar seated, left saddle | ST03 Soak clean, left saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 2:I.04 | in hand |   |
| ST03-PX2 | T1 | Bar seated, right saddle | ST03 Soak clean, right saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 2:I.05 | in hand |   |
| ST03-TE1 | T1 | Temperature, Pt100 with 4-20 mA head. Set point 145 F | ST03 Soak clean | RTD-PT100-12T | AI, 4-20 mA | 24 VDC loop | 4 to 20 mA. Under 4 is a broken wire | 6:AI.01 | in hand | Replaces the capillary thermostat. |
| ST03-HC1 | T1 | Immersion heater contactor, 24 kW | ST03 Soak clean | existing | DO, through relay CR5 | 120 VAC coil | Off, or on when calling for heat | 4:O.04 | existing | ST03-TS1 and ST03-LS1 in series in the 120 VAC coil wire. Polypropylene tank. |
| ST03-TS1 | T1 | High-temperature cut-off | ST03 Soak clean | existing | Hard-wired, not to PLC | 120 VAC | Closed. Opens on high temperature | none | existing | In series with the ST03-HC1 coil. Drops the heater with the PLC dead. Good. |
| ST03-LS1 | T1 | Low-liquid cut-off | ST03 Soak clean | existing | Hard-wired, not to PLC | 120 VAC | Closed. Opens when the level is low | none | existing | In series with the ST03-HC1 coil. Float works but only lights a lamp. Take it off the lamp. A lamp that lights on low level means the contact closes on low; it has to open on low. Reverse the float or swap it. |
| ST04-PX1 | T2 | Bar seated, left saddle | ST04 City rinse, left saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 2:I.06 | in hand |   |
| ST04-PX2 | T2 | Bar seated, right saddle | ST04 City rinse, right saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 2:I.07 | in hand |   |
| ST04-SV1 | T2 | City water fill valve | ST04 City rinse | existing | DO, through relay CR11 | 120 VAC coil | On = filling | 4:O.10 | existing |   |
| ST05-PX1 | T3 | Bar seated, left saddle | ST05 Caustic etch, left saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 2:I.08 | in hand |   |
| ST05-PX2 | T3 | Bar seated, right saddle | ST05 Caustic etch, right saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 2:I.09 | in hand |   |
| ST05-TE1 | T3 | Temperature, Pt100 with 4-20 mA head. Set point 140 F | ST05 Caustic etch | RTD-PT100-12T | AI, 4-20 mA | 24 VDC loop | 4 to 20 mA. Under 4 is a broken wire | 6:AI.02 | in hand | Replaces the capillary thermostat. |
| ST05-HC1 | T3 | Immersion heater contactor, 24 kW | ST05 Caustic etch | existing | DO, through relay CR6 | 120 VAC coil | Off, or on when calling for heat | 4:O.05 | existing | ST05-TS1 and ST05-LS1 in series in the 120 VAC coil wire. DO NOT ENERGIZE until both are in. |
| ST05-TS1 | T3 | High-temperature cut-off | ST05 Caustic etch | To pick: manual reset, remote bulb rated for caustic, 120 VAC contact | Hard-wired, not to PLC | 120 VAC | Closed. Opens on high temperature | none | to buy | In series with the ST05-HC1 coil. Drops the heater with the PLC dead. The old one is snapped off and its wires are twisted together, so the heater has no cut-off today. Take the twist out. |
| ST05-LS1 | T3 | Low-liquid cut-off | ST05 Caustic etch | To pick: low-level float, hot caustic, 120 VAC contact, opens on low | Hard-wired, not to PLC | 120 VAC | Closed. Opens when the level is low | none | to buy | In series with the ST05-HC1 coil. None there now. |
| ST06-PX1 | T4 | Bar seated, left saddle | ST06 City rinse, left saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 2:I.10 | in hand |   |
| ST06-PX2 | T4 | Bar seated, right saddle | ST06 City rinse, right saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 2:I.11 | in hand |   |
| ST06-SV1 | T4 | City water fill valve | ST06 City rinse | existing | DO, through relay CR12 | 120 VAC coil | On = filling | 4:O.11 | existing | Valve sticks a little. Clean it or change it before start-up. |
| ST07-PX1 | T5 | Bar seated, left saddle | ST07 Desmut, left saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 2:I.12 | in hand |   |
| ST07-PX2 | T5 | Bar seated, right saddle | ST07 Desmut, right saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 2:I.13 | in hand |   |
| ST08-PX1 | T6 | Bar seated, left saddle | ST08 City rinse, left saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 2:I.14 | in hand |   |
| ST08-PX2 | T6 | Bar seated, right saddle | ST08 City rinse, right saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 2:I.15 | in hand |   |
| ST08-SV1 | T6 | City water fill valve | ST08 City rinse | existing | DO, through relay CR13 | 120 VAC coil | On = filling | 4:O.12 | existing |   |
| ST09-PX1 | T7 | Bar seated, left saddle | ST09 Anodize A, left saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 3:I.00 | in hand |   |
| ST09-PX2 | T7 | Bar seated, right saddle | ST09 Anodize A, right saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 3:I.01 | in hand |   |
| ST09-TE1 | T7 | Temperature, Pt100 with 4-20 mA head. Set point 70 F +/- 2 | ST09 Anodize A | RTD-PT100-12T | AI, 4-20 mA | 24 VDC loop | 4 to 20 mA. Under 4 is a broken wire | 6:AI.03 | in hand | Replaces the dial thermometer. |
| ST09-SV1 | T7 | Chilled water valve | ST09 Anodize A | existing | DO, through relay CR8 | 120 VAC coil | Off, or on when calling for cooling | 4:O.07 | existing |   |
| ST09-SV2 | T7 | Air agitation valve | ST09 Anodize A | existing | DO, direct | 24 VDC coil | On = air on | 5:O.02 | existing | Check coil draw. Card gives 0.5 A a point. |
| ST09-RC1 | T7 | Rectifier R1, 1000 A DC, 24 V | Behind ST09 | existing | 1 DO, 3 DI, 1 AO, 1 AI | 24 VDC; dry contacts; 4-20 mA | At-current on while plating. Fault contact: see remark | 5:O.06<br>1:I.07<br>1:I.08<br>1:I.09<br>8:AO.00<br>7:AI.02 | existing | Set point 970 A for both charts. Set point wire already landed. Check whether the fault contact opens or closes on a fault; wire it so healthy is on. |
| ST10-PX1 | T8 | Bar seated, left saddle | ST10 Anodize B, left saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 3:I.02 | to buy | Buy PNP. The 8N units on the shelf are NPN and will not work on these cards. |
| ST10-PX2 | T8 | Bar seated, right saddle | ST10 Anodize B, right saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 3:I.03 | to buy | Buy PNP. The 8N units on the shelf are NPN and will not work on these cards. |
| ST10-TE1 | T8 | Temperature, Pt100 with 4-20 mA head. Set point 70 F +/- 2 | ST10 Anodize B | RTD-PT100-12T | AI, 4-20 mA | 24 VDC loop | 4 to 20 mA. Under 4 is a broken wire | 6:AI.04 | in hand | Replaces the dial thermometer. |
| ST10-SV1 | T8 | Chilled water valve | ST10 Anodize B | existing | DO, through relay CR9 | 120 VAC coil | Off, or on when calling for cooling | 4:O.08 | existing |   |
| ST10-SV2 | T8 | Air agitation valve | ST10 Anodize B | existing | DO, direct | 24 VDC coil | On = air on | 5:O.03 | existing | Check coil draw. Card gives 0.5 A a point. |
| ST10-RC1 | T8 | Rectifier R2, 1000 A DC, 24 V | Behind ST10 | existing | 1 DO, 3 DI, 1 AO, 1 AI | 24 VDC; dry contacts; 4-20 mA | At-current on while plating. Fault contact: see remark | 5:O.07<br>1:I.10<br>1:I.11<br>1:I.12<br>8:AO.01<br>7:AI.03 | existing | Set point 970 A for both charts. Set point wire already landed. Check whether the fault contact opens or closes on a fault; wire it so healthy is on. |
| ST11-PX1 | T9 | Bar seated, left saddle | ST11 Anodize C, left saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 3:I.04 | to buy | Buy PNP. The 8N units on the shelf are NPN and will not work on these cards. |
| ST11-PX2 | T9 | Bar seated, right saddle | ST11 Anodize C, right saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 3:I.05 | to buy | Buy PNP. The 8N units on the shelf are NPN and will not work on these cards. |
| ST11-TE1 | T9 | Temperature, Pt100 with 4-20 mA head. Set point 70 F +/- 2 | ST11 Anodize C | RTD-PT100-12T | AI, 4-20 mA | 24 VDC loop | 4 to 20 mA. Under 4 is a broken wire | 6:AI.05 | in hand | Replaces the dial thermometer. |
| ST11-SV1 | T9 | Chilled water valve | ST11 Anodize C | existing | DO, through relay CR10 | 120 VAC coil | Off, or on when calling for cooling | 4:O.09 | existing |   |
| ST11-SV2 | T9 | Air agitation valve | ST11 Anodize C | existing | DO, direct | 24 VDC coil | On = air on | 5:O.04 | existing | Check coil draw. Card gives 0.5 A a point. |
| ST11-RC1 | T9 | Rectifier R3, 1000 A DC, 24 V | Behind ST11 | existing | 1 DO, 3 DI, 1 AO, 1 AI | 24 VDC; dry contacts; 4-20 mA | At-current on while plating. Fault contact: see remark | 5:O.08<br>1:I.13<br>1:I.14<br>1:I.15<br>8:AO.02<br>7:AI.04 | existing | Set point 970 A for both charts. Set point wire already landed. Check whether the fault contact opens or closes on a fault; wire it so healthy is on. Spare fan on shelf. |
| ST12-PX1 | T10 | Bar seated, left saddle | ST12 City rinse, left saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 3:I.06 | to buy | Buy PNP. The 8N units on the shelf are NPN and will not work on these cards. |
| ST12-PX2 | T10 | Bar seated, right saddle | ST12 City rinse, right saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 3:I.07 | to buy | Buy PNP. The 8N units on the shelf are NPN and will not work on these cards. |
| ST12-SV1 | T10 | City water fill valve | ST12 City rinse | existing | DO, through relay CR14 | 120 VAC coil | On = filling | 4:O.13 | existing |   |
| ST13-PX1 | T11 | Bar seated, left saddle | ST13 DI rinse, left saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 3:I.08 | to buy | Buy PNP. The 8N units on the shelf are NPN and will not work on these cards. |
| ST13-PX2 | T11 | Bar seated, right saddle | ST13 DI rinse, right saddle | PX18-8P-Q4 | DI, PNP NO, 3-wire | 24 VDC | On = bar seated. Off = station empty | 3:I.09 | to buy | Buy PNP. The 8N units on the shelf are NPN and will not work on these cards. |

… (51 more rows in the original file)

**Sheet: IO map**

| I/O map, every point in CP-1 and on the gantry node |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| One row per point. "Relay" is the slim relay RLY-24D-120A between the 24 VDC card and a 120 VAC coil. |   |   |   |   |   |   |   |   |
| Slot | Card | Address | Tag | Tank no. painted on | What it is | Field voltage | Relay | Wire note |
| 1 | IQ16 | 1:I.00 | SY-MS1 | n/a | EF-1 running | 24 VDC |   | Landed. Leave. |
| 1 | IQ16 | 1:I.01 | SY-MS2 | n/a | AB-1 running | 24 VDC |   | Landed. Leave. |
| 1 | IQ16 | 1:I.02 | ST02-MS1 | D1 | DB-1 running | 24 VDC |   | Landed. Leave. |
| 1 | IQ16 | 1:I.03 | SY-FS1 | n/a | exhaust airflow | 24 VDC |   |   |
| 1 | IQ16 | 1:I.04 | ST02-FS1 | D1 | dryer airflow, read while 4:O.03 is on | 24 VDC |   |   |
| 1 | IQ16 | 1:I.05 | ST01-PB1 | none | SWAP DONE | 24 VDC |   |   |
| 1 | IQ16 | 1:I.06 | SY-PB1 | n/a | safety reset | 24 VDC |   |   |
| 1 | IQ16 | 1:I.07 | ST09-RC1 | T7 | R1 at current | 24 VDC |   |   |
| 1 | IQ16 | 1:I.08 | ST09-RC1 | T7 | R1 amp-minutes done | 24 VDC |   |   |
| 1 | IQ16 | 1:I.09 | ST09-RC1 | T7 | R1 fault | 24 VDC |   |   |
| 1 | IQ16 | 1:I.10 | ST10-RC1 | T8 | R2 at current | 24 VDC |   |   |
| 1 | IQ16 | 1:I.11 | ST10-RC1 | T8 | R2 amp-minutes done | 24 VDC |   |   |
| 1 | IQ16 | 1:I.12 | ST10-RC1 | T8 | R2 fault | 24 VDC |   |   |
| 1 | IQ16 | 1:I.13 | ST11-RC1 | T9 | R3 at current | 24 VDC |   |   |
| 1 | IQ16 | 1:I.14 | ST11-RC1 | T9 | R3 amp-minutes done | 24 VDC |   | Take the E-stop wire off first. |
| 1 | IQ16 | 1:I.15 | ST11-RC1 | T9 | R3 fault | 24 VDC |   | Take the E-stop wire off first. |
| 2 | IQ16 | 2:I.00 | ST01-PX1 | none | bar seated, left | 24 VDC |   |   |
| 2 | IQ16 | 2:I.01 | ST01-PX2 | none | bar seated, right | 24 VDC |   |   |
| 2 | IQ16 | 2:I.02 | ST02-PX1 | D1 | bar seated, left | 24 VDC |   |   |
| 2 | IQ16 | 2:I.03 | ST02-PX2 | D1 | bar seated, right | 24 VDC |   |   |
| 2 | IQ16 | 2:I.04 | ST03-PX1 | T1 | bar seated, left | 24 VDC |   |   |
| 2 | IQ16 | 2:I.05 | ST03-PX2 | T1 | bar seated, right | 24 VDC |   |   |
| 2 | IQ16 | 2:I.06 | ST04-PX1 | T2 | bar seated, left | 24 VDC |   |   |
| 2 | IQ16 | 2:I.07 | ST04-PX2 | T2 | bar seated, right | 24 VDC |   |   |
| 2 | IQ16 | 2:I.08 | ST05-PX1 | T3 | bar seated, left | 24 VDC |   |   |
| 2 | IQ16 | 2:I.09 | ST05-PX2 | T3 | bar seated, right | 24 VDC |   |   |
| 2 | IQ16 | 2:I.10 | ST06-PX1 | T4 | bar seated, left | 24 VDC |   |   |
| 2 | IQ16 | 2:I.11 | ST06-PX2 | T4 | bar seated, right | 24 VDC |   |   |
| 2 | IQ16 | 2:I.12 | ST07-PX1 | T5 | bar seated, left | 24 VDC |   |   |
| 2 | IQ16 | 2:I.13 | ST07-PX2 | T5 | bar seated, right | 24 VDC |   |   |
| 2 | IQ16 | 2:I.14 | ST08-PX1 | T6 | bar seated, left | 24 VDC |   |   |
| 2 | IQ16 | 2:I.15 | ST08-PX2 | T6 | bar seated, right | 24 VDC |   |   |
| 3 | IQ16 | 3:I.00 | ST09-PX1 | T7 | bar seated, left | 24 VDC |   |   |
| 3 | IQ16 | 3:I.01 | ST09-PX2 | T7 | bar seated, right | 24 VDC |   |   |
| 3 | IQ16 | 3:I.02 | ST10-PX1 | T8 | bar seated, left | 24 VDC |   |   |
| 3 | IQ16 | 3:I.03 | ST10-PX2 | T8 | bar seated, right | 24 VDC |   |   |
| 3 | IQ16 | 3:I.04 | ST11-PX1 | T9 | bar seated, left | 24 VDC |   |   |
| 3 | IQ16 | 3:I.05 | ST11-PX2 | T9 | bar seated, right | 24 VDC |   |   |
| 3 | IQ16 | 3:I.06 | ST12-PX1 | T10 | bar seated, left | 24 VDC |   |   |
| 3 | IQ16 | 3:I.07 | ST12-PX2 | T10 | bar seated, right | 24 VDC |   |   |
| 3 | IQ16 | 3:I.08 | ST13-PX1 | T11 | bar seated, left | 24 VDC |   |   |
| 3 | IQ16 | 3:I.09 | ST13-PX2 | T11 | bar seated, right | 24 VDC |   |   |
| 3 | IQ16 | 3:I.10 | ST14-PX1 | T12 | bar seated, left | 24 VDC |   |   |
| 3 | IQ16 | 3:I.11 | ST14-PX2 | T12 | bar seated, right | 24 VDC |   |   |
| 3 | IQ16 | 3:I.12 | ST15-PX1 | T13 | bar seated, left | 24 VDC |   |   |
| 3 | IQ16 | 3:I.13 | ST15-PX2 | T13 | bar seated, right | 24 VDC |   |   |
| 3 | IQ16 | 3:I.14 | ST16-PX1 | T14 | bar seated, left | 24 VDC |   |   |
| 3 | IQ16 | 3:I.15 | ST16-PX2 | T14 | bar seated, right | 24 VDC |   |   |
| 4 | OB16 | 4:O.00 | SY-MS1 | n/a | start EF-1 | 120 VAC | CR1 | Landed. Wire stays on the card; put CR1 between card and coil. |
| 4 | OB16 | 4:O.01 | SY-MS2 | n/a | start AB-1 | 120 VAC | CR2 | Landed. Put CR2 between card and coil. |
| 4 | OB16 | 4:O.02 | ST02-MS1 | D1 | start DB-1 | 120 VAC | CR3 | Landed. Put CR3 between card and coil. |
| 4 | OB16 | 4:O.03 | ST02-HC1 | D1 | heater on | 120 VAC | CR4 |   |
| 4 | OB16 | 4:O.04 | ST03-HC1 | T1 | heater on | 120 VAC | CR5 |   |
| 4 | OB16 | 4:O.05 | ST05-HC1 | T3 | heater on | 120 VAC | CR6 |   |
| 4 | OB16 | 4:O.06 | ST14-HC1 | T12 | heater on | 120 VAC | CR7 |   |
| 4 | OB16 | 4:O.07 | ST09-SV1 | T7 | chilled water | 120 VAC | CR8 |   |
| 4 | OB16 | 4:O.08 | ST10-SV1 | T8 | chilled water | 120 VAC | CR9 |   |

… (115 more rows in the original file)

**Sheet: Point count**

| Point count by card type |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Spare rule from WMW-STD-07: 10 percent of the points used, rounded up, on every card type. |   |   |   |   |   |   |   |   |   |
| Card type | Points a card | Points used | Spare needed | Points needed | Cards needed | Cards in hand | Cards to buy | Points left over | Slots |
| IQ16, 24 VDC in | 16 | 50 | 5 | 55 | 4 | 3 | 1 | 14 | 1, 2, 3, 11 |
| OB16, 24 VDC out | 16 | 30 | 3 | 33 | 3 | 2 | 1 | 18 | 4, 5, 12 |
| IF8, 4-20 mA in | 8 | 13 | 2 | 15 | 2 | 2 | 0 | 3 | 6, 7 |
| OF4, 4-20 mA out | 4 | 3 | 1 | 4 | 1 | 1 | 0 | 1 | 8 |
| SI8, safety in | 8 | 12 | 2 | 14 | 2 | 1 | 1 | 4 | 9, 13 |
| SO8, safety out | 8 | 4 | 1 | 5 | 1 | 1 | 0 | 4 | 10 |
| IQ8, gantry 24 VDC in | 8 | 6 | 1 | 7 | 1 | 1 | 0 | 2 | G1 |
| OB8, gantry 24 VDC out | 8 | 4 | 1 | 5 | 1 | 1 | 0 | 4 | G2 |
| CP-1 slots used |   |   |   |   | 13 |   |   |   | 13 slots past the CPU, all full |
| The rack is full with these cards. There is no slot for a fourteenth card and the next rack size does not fit the enclosure. |   |   |   |   |   |   |   |   |   |
| The third OB16 is there for the spare rule only: 30 outputs plus 3 spare is 33, one more than two cards hold. Every output lands on slots 4 and 5, so it does not hold up wiring. |   |   |   |   |   |   |   |   |   |
| The fourth IQ16 carries the two ST17 bar switches. The second SI8 carries the light curtain and the gate switch. |   |   |   |   |   |   |   |   |   |
| Device count check |   |   |   |   |   |   |   |   |   |
| What | Needed | In hand or existing | To buy |   |   |   |   |   |   |
| Proximity switches | 40 | 24 | 16 |   |   |   |   |   |   |
| Temperature sensors | 8 | 8 | 0 |   |   |   |   |   |   |
| Everything else | 59 | 55 | 4 |   |   |   |   |   |   |
| All devices | 107 | 87 | 20 |   |   |   |   |   |   |

**Sheet: To buy**

| What we still have to buy |   |   |   |   |   |
|---|---|---|---|---|---|
| Counted against the parts received list and the device list. |   |   |   |   |   |
| Item | Part number | Needed | In hand | Buy | Where it goes and why |
| Proximity switch, M18, PNP | PX18-8P-Q4 | 40 | 24 | 16 | Two a station on 17 stations, plus 6 on the gantry. The 16 PX18-8N-Q4 on the shelf are NPN. The IQ16 and IQ8 cards need PNP. Send the NPN ones back. |
| Slim relay, 24 VDC coil, 120 VAC contact | RLY-24D-120A | 17 | 12 | 5 | One for every 120 VAC coil: 4 heaters, 3 chilled water valves, 7 fill valves, 3 motor starters. |
| DC input card, 16 pt | IQ16 | 4 | 3 | 1 | Slot 11. |
| DC output card, 16 pt | OB16 | 3 | 2 | 1 | Slot 12. All spare, to meet the 10 percent rule. |
| Safety input card, 8 pt | SI8 | 2 | 1 | 1 | Slot 13. Light curtain and gate switch. |
| High-temperature cut-off | To pick | 1 | 0 | 1 | ST05 (T3) etch. Manual reset, bulb rated for caustic, 120 VAC contact. |
| Low-liquid switch | To pick | 2 | 0 | 2 | ST05 (T3) etch and ST14 (T12) dye. 120 VAC contact that opens on low level. |
| Ethernet switch, 8 port, DIN | To pick | 1 | 0 | 1 | CP-1. Two CPU ports, five network devices. |
| May also be needed |   |   |   |   |   |
| A third low-liquid switch for ST03 (T1), if the float there cannot be turned over to open on low level. |   |   |   |   |   |
| 24 VDC relays for any 24 VDC valve coil that draws more than 0.5 A. Steam valve ST16-SV1 is the likely one. |   |   |   |   |   |
| A heater for ST14 (T12), if the sheath is burned when it comes out. |   |   |   |   |   |
| A position switch for the guarded area edge. See Read me, item 1. |   |   |   |   |   |
| Counted and enough |   |   |   |   |   |
| RTD-PT100-12T 8 of 8. Cordset M12-5M-4P 40 of 40, one for each proximity switch, no spares. Airflow switch 2 of 2. E-stop 2 of 2. Rope pull 2 of 2. |   |   |   |   |   |
| IF8 2 of 2, OF4 1 of 1, SO8 1 of 1, GNODE-E 1 of 1, light curtain, gate switch, both push buttons, pilot light, stack light and HMI all in hand. |   |   |   |   |   |
| The panel power supply, breakers and terminals are not in the job file, so they are not counted here. |   |   |   |   |   |

**Sheet: Wire changes**

| Changes to what is already landed in CP-1 |   |   |   |
|---|---|---|---|
| Everything else Floyd landed stays where it is. |   |   |   |
| Address now | Wire | Change | Why |
| 1:I.14 | ES-LOAD | Move to 9:SI.00 and 9:SI.01. Use both contacts. | An E-stop on one ordinary input is not a safety circuit. The button has two contacts and the SI8 card checks both. |
| 1:I.15 | ES-PANEL | Move to 9:SI.02 and 9:SI.03. Use both contacts. | Same. |
| 4:O.00 | EF-1 coil | Stays on 4:O.00, but goes to the coil of relay CR1. CR1 contact switches the starter. | The starter coil is 120 VAC. The card is 24 VDC. |
| 4:O.01 | AB-1 coil | Same, through CR2. | Same. |
| 4:O.02 | DB-1 coil | Same, through CR3. | Same. |
| 1:I.00 to .02 | EF-1, AB-1, DB-1 aux | No change. |   |
| 8:AO.00 to .02 | R1, R2, R3 set | No change. |   |
| Heater wiring, so a failed PLC cannot cook a tank |   |   |   |
| Heater | 120 VAC coil circuit | 24 VDC side | Before it is energized |
| ST02-HC1 (D1) | CR4 contact, then ST02-TS1, then contactor coil | 4:O.03, then ST02-FS1, then CR4 coil. Tap 1:I.04 after ST02-FS1. |   |
| ST03-HC1 (T1) | CR5 contact, then ST03-TS1, then ST03-LS1, then contactor coil | 4:O.04 to CR5 coil | Float off the lamp and proved to open on low level. |
| ST05-HC1 (T3) | CR6 contact, then ST05-TS1, then ST05-LS1, then contactor coil | 4:O.05 to CR6 coil | Both cut-offs bought and in. Twisted wires gone. |
| ST14-HC1 (T12) | CR7 contact, then ST14-TS1, then ST14-LS1, then contactor coil | 4:O.06 to CR7 coil | Low-liquid switch in. Heater sheath checked. |
| Network, 192.168.40.x |   |   |   |
| IP | Device | Tag | Remarks |
| .20 | CP-1 CPU | SY-NC1 |   |
| .21 | (taken) |   | Cragin label printer. Not ours. |
| .22 | Gantry I/O node | GA-NC1 |   |
| .23 | Travel drive | GA-DR1 |   |
| .24 | Hoist drive | GA-DR2 |   |
| .25 | Laser distance sensor | GA-PE1 |   |
| .26 | Operator panel | SY-NC2 |   |
| .27 to .39 | Open for us |   |   |

**Sheet: Today events**

| Today, six flight bars: one beat, every event |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Beat is 1144 seconds (19:04). Second 0 is the hooks engaging on a loaded rack at the load stand. The same events repeat at the same second of every beat. |   |   |   |   |   |   |   |   |   |   |   |
| Blue start times set the schedule. Every other start follows from the event before it. Empty-trip "no rack" rows are the robot alone. |   |   |   |   |   |   |   |   |   |   |   |
| Beat, s |   | 1144 |   |   |   |   |   |   |   |   |   |
| Start, s | Start, m:ss | Lasts, s | End, s | Move | Rack | Event | Station | Tank no. painted on | Started by | Proved by | Note |
| 0 | 0:00 | 2 | 2 | 1 | leaving now | Hooks engage | ST01 | none | GA-DR2 | GA-PX1, GA-PX2 |   |
| 2 | 0:02 | 9 | 11 | 1 | leaving now | Hoist up | ST01 | none | GA-DR2 | GA-PX5 |   |
| 7 | 0:07 | 10 | 17 |   | left 3 beats ago | Rectifier cuts out, current dies | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | ST09-RC1 (ST10, ST11 in turn) | ST09-RC1 (ST10, ST11 in turn) | Amp-minutes done. Current feedback at zero |
| 11 | 0:11 | 8 | 19 | 1 | leaving now | Travel to ST03 | gantry |   | GA-DR1 | GA-PE1 |   |
| 19 | 0:19 | 2 | 21 | 1 | leaving now | Settle and position check | ST03 | T1 | GA-PE1 | GA-PE1 |   |
| 21 | 0:21 | 9 | 30 | 1 | leaving now | Hoist down | ST03 | T1 | GA-DR2 | GA-PX6 | Time in tank starts when this ends |
| 30 | 0:30 | 2 | 32 | 1 | leaving now | Hooks release | ST03 | T1 | GA-DR2 | ST03-PX1, ST03-PX2 |   |
| 32 | 0:32 | 9 | 41 | 1 | no rack | Empty trip to ST08 | gantry |   | GA-DR1 | GA-PE1 | Hooks down |
| 41 | 0:41 | 2 | 43 | 1 | no rack | Settle and position check | ST08 | T6 | GA-PE1 | GA-PE1 |   |
| 43 | 0:43 | 2 | 45 | 7 | left 1 beat ago | Hooks engage | ST08 | T6 | GA-DR2 | GA-PX1, GA-PX2 |   |
| 45 | 0:45 | 9 | 54 | 7 | left 1 beat ago | Hoist up | ST08 | T6 | GA-DR2 | GA-PX5 | Time in tank stops here |
| 54 | 0:54 | 10 | 64 | 7 | left 1 beat ago | Drip over tank | ST08 | T6 | GA-PX5 | GA-PX5 | Timed in CP-1, hoist stays full up |
| 64 | 1:04 | 3 | 67 | 7 | left 1 beat ago | Drip tray out | gantry |   | GA-SV1 | GA-PX3 |   |
| 67 | 1:07 | 11 | 78 | 7 | left 1 beat ago | Travel to anodize | gantry |   | GA-DR1 | GA-PE1 | Longest trip of the three |
| 78 | 1:18 | 2 | 80 | 7 | left 1 beat ago | Settle and position check | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | GA-PE1 | GA-PE1 |   |
| 80 | 1:20 | 3 | 83 | 7 | left 1 beat ago | Drip tray in | gantry |   | GA-SV1 | GA-PX4 |   |
| 83 | 1:23 | 9 | 92 | 7 | left 1 beat ago | Hoist down | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | GA-DR2 | GA-PX6 | Time in tank starts when this ends |
| 92 | 1:32 | 2 | 94 | 7 | left 1 beat ago | Hooks release | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | GA-DR2 | ST09-PX1, PX2 (ST10, ST11 in turn) |   |
| 92 | 1:32 | 5 | 97 |   | left 1 beat ago | Rectifier checks bar contact | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | GA-PX6 | ST09-RC1 (ST10, ST11 in turn) | No current yet |
| 94 | 1:34 | 6 | 100 | 7 | no rack | Empty trip to anodize | gantry |   | GA-DR1 | GA-PE1 | Hooks down |
| 97 | 1:37 | 120 | 217 |   | left 1 beat ago | Rectifier ramps 0 to 970 A | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | ST09-RC1 (ST10, ST11 in turn) | ST09-RC1 (ST10, ST11 in turn) | Proved by at-current contact |
| 100 | 1:40 | 2 | 102 | 7 | no rack | Settle and position check | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | GA-PE1 | GA-PE1 |   |
| 102 | 1:42 | 2 | 104 | 8 | left 3 beats ago | Hooks engage | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | GA-DR2 | GA-PX1, GA-PX2 |   |
| 104 | 1:44 | 9 | 113 | 8 | left 3 beats ago | Hoist up | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | GA-DR2 | GA-PX5 | Time in tank stops here |
| 113 | 1:53 | 15 | 128 | 8 | left 3 beats ago | Drip over tank | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | GA-PX5 | GA-PX5 | Timed in CP-1, hoist stays full up |
| 128 | 2:08 | 3 | 131 | 8 | left 3 beats ago | Drip tray out | gantry |   | GA-SV1 | GA-PX3 |   |
| 131 | 2:11 | 11 | 142 | 8 | left 3 beats ago | Travel to ST12 | gantry |   | GA-DR1 | GA-PE1 | Longest trip of the three |
| 142 | 2:22 | 2 | 144 | 8 | left 3 beats ago | Settle and position check | ST12 | T10 | GA-PE1 | GA-PE1 |   |
| 144 | 2:24 | 3 | 147 | 8 | left 3 beats ago | Drip tray in | gantry |   | GA-SV1 | GA-PX4 |   |
| 147 | 2:27 | 9 | 156 | 8 | left 3 beats ago | Hoist down | ST12 | T10 | GA-DR2 | GA-PX6 | Time in tank starts when this ends |
| 156 | 2:36 | 2 | 158 | 8 | left 3 beats ago | Hooks release | ST12 | T10 | GA-DR2 | ST12-PX1, ST12-PX2 |   |
| 158 | 2:38 | 18 | 176 | 8 | no rack | Empty trip to ST02 | gantry |   | GA-DR1 | GA-PE1 | Hooks down |
| 176 | 2:56 | 2 | 178 | 8 | no rack | Settle and position check | ST02 | D1 | GA-PE1 | GA-PE1 |   |
| 178 | 2:58 | 5 | 183 |   | no rack | Robot waits, empty | ST02 | D1 | SY-NC1 | GA-PE1 | Racks are timing out in their tanks |
| 183 | 3:03 | 2 | 185 | 15 | left 5 beats ago | Hooks engage | ST02 | D1 | GA-DR2 | GA-PX1, GA-PX2 |   |
| 185 | 3:05 | 9 | 194 | 15 | left 5 beats ago | Hoist up | ST02 | D1 | GA-DR2 | GA-PX5 | Time in tank stops here |
| 194 | 3:14 | 5 | 199 | 15 | left 5 beats ago | Travel to ST01 | gantry |   | GA-DR1 | GA-PE1 |   |
| 199 | 3:19 | 2 | 201 | 15 | left 5 beats ago | Settle and position check | ST01 | none | GA-PE1 | GA-PE1 |   |
| 201 | 3:21 | 9 | 210 | 15 | left 5 beats ago | Hoist down | ST01 | none | GA-DR2 | GA-PX6 |   |
| 210 | 3:30 | 2 | 212 | 15 | left 5 beats ago | Hooks release | ST01 | none | GA-DR2 | ST01-PX1, ST01-PX2 |   |
| 212 | 3:32 | 20 | 232 | 15 | no rack | Empty trip to ST12 | gantry |   | GA-DR1 | GA-PE1 | Hooks down |
| 217 | 3:37 | 2078 | 2295 |   | left 1 beat ago | Rectifier holds 970 A | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | ST09-RC1 (ST10, ST11 in turn) | ST09-RC1 (ST10, ST11 in turn) | Runs on into the second beat after this one. Amp-minutes done contact ends it |
| 232 | 3:52 | 2 | 234 | 15 | no rack | Settle and position check | ST12 | T10 | GA-PE1 | GA-PE1 |   |
| 234 | 3:54 | 2 | 236 | 9 | left 3 beats ago | Hooks engage | ST12 | T10 | GA-DR2 | GA-PX1, GA-PX2 |   |
| 236 | 3:56 | 9 | 245 | 9 | left 3 beats ago | Hoist up | ST12 | T10 | GA-DR2 | GA-PX5 | Time in tank stops here |
| 245 | 4:05 | 10 | 255 | 9 | left 3 beats ago | Drip over tank | ST12 | T10 | GA-PX5 | GA-PX5 | Timed in CP-1, hoist stays full up |
| 255 | 4:15 | 3 | 258 | 9 | left 3 beats ago | Drip tray out | gantry |   | GA-SV1 | GA-PX3 |   |
| 258 | 4:18 | 5 | 263 | 9 | left 3 beats ago | Travel to ST13 | gantry |   | GA-DR1 | GA-PE1 |   |
| 263 | 4:23 | 2 | 265 | 9 | left 3 beats ago | Settle and position check | ST13 | T11 | GA-PE1 | GA-PE1 |   |
| 265 | 4:25 | 3 | 268 | 9 | left 3 beats ago | Drip tray in | gantry |   | GA-SV1 | GA-PX4 |   |
| 268 | 4:28 | 9 | 277 | 9 | left 3 beats ago | Hoist down | ST13 | T11 | GA-DR2 | GA-PX6 | Time in tank starts when this ends |
| 277 | 4:37 | 2 | 279 | 9 | left 3 beats ago | Hooks release | ST13 | T11 | GA-DR2 | ST13-PX1, ST13-PX2 |   |
| 279 | 4:39 | 18 | 297 | 9 | no rack | Empty trip to ST03 | gantry |   | GA-DR1 | GA-PE1 | Hooks down |
| 297 | 4:57 | 2 | 299 | 9 | no rack | Settle and position check | ST03 | T1 | GA-PE1 | GA-PE1 |   |
| 299 | 4:59 | 2 | 301 | 2 | leaving now | Hooks engage | ST03 | T1 | GA-DR2 | GA-PX1, GA-PX2 |   |

… (113 more rows in the original file)

**Sheet: Today tank times**

| Today, six flight bars: time each rack spends in each tank |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every rack gets exactly these times. Limits are PS-114 Rev F. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Beat, s | 1144 |   | Racks an hour |   | 3.1469 |   |   |   |   |   |   |   |   |   |
| Station | Tank no. painted on | What it is | Full down, second of beat | Hoist starts up, second of beat | Beats in between | Time in tank, s | Time in tank, m:ss | Min, s | Max, s | Over the min by, s | Under the max by, s | In limits? | Drip charted, s | PS-114 drip, s |
| ST03 | T1 | Soak clean | 30 | 301 | 0 | 271 | 4:31 | 240 | 480 | 31 | 209 | Yes | 15 | 15 |
| ST04 | T2 | City rinse | 347 | 434 | 0 | 87 | 1:27 | 60 | 120 | 27 | 33 | Yes | 10 | 10 |
| ST05 | T3 | Caustic etch | 474 | 548 | 0 | 74 | 1:14 | 60 | 90 | 14 | 16 | Yes | 5 | 5 |
| ST06 | T4 | City rinse | 583 | 757 | 0 | 174 | 2:54 | 60 | 180 | 114 | 6 | Yes | 10 | 10 |
| ST07 | T5 | Desmut | 797 | 915 | 0 | 118 | 1:58 | 60 | 180 | 58 | 62 | Yes | 10 | 10 |
| ST08 | T6 | City rinse | 955 | 45 | 1 | 234 | 3:54 | 60 | 240 | 174 | 6 | Yes | 10 | 10 |
| ST09, ST10, ST11 in turn | T7, T8, T9 in turn | Anodize | 92 | 104 | 2 | 2300 | 38:20 | 2213 | 2317 | 87 | 17 | Yes | 15 | 15 |
| ST12 | T10 | City rinse | 156 | 236 | 0 | 80 | 1:20 | 60 | 120 | 20 | 40 | Yes | 10 | 10 |
| ST13 | T11 | DI rinse | 277 | 370 | 0 | 93 | 1:33 | 60 | 120 | 33 | 27 | Yes | 10 | 10 |
| ST14 | T12 | Black dye | 410 | 974 | 0 | 564 | 9:24 | 480 | 600 | 84 | 36 | Yes | 10 | 10 |
| ST15 | T13 | City rinse | 1014 | 1074 | 0 | 60 | 1:00 | 60 | 120 | 0 | 60 | Yes | 10 | 10 |
| ST16 | T14 | Seal | 1114 | 690 | 1 | 720 | 12:00 | 720 | 840 | 0 | 120 | Yes | 10 | 10 |
| ST17 | T15 | DI rinse | 731 | 821 | 0 | 90 | 1:30 | 60 | 120 | 30 | 30 | Yes | 15 | 15 |
| ST02 | D1 | Dryer | 899 | 185 | 1 | 430 | 7:10 | 360 | 900 | 70 | 470 | Yes | none | none |
| Anodize current |   |   | Value |   | Where the bars sit at second 0 |   |   |   |   |   |   |   |   |   |
| Current on all three rectifiers, A |   |   | 970 |   | Loaded rack on ST01, about to leave |   |   |   |   |   |   |   |   |   |
| Amps per sq ft (12 to 18 allowed) |   |   | 12.125 |   | Rack that left 1 beat ago: ST08 (T6) city rinse |   |   |   |   |   |   |   |   |   |
| Amp-minutes on the counter |   |   | 34560 |   | Rack that left 2 beats ago: an anodize tank (ST09, ST10 or ST11) |   |   |   |   |   |   |   |   |   |
| Current on, s |   |   | 2197.73 |   | Rack that left 3 beats ago: an anodize tank (ST09, ST10 or ST11) |   |   |   |   |   |   |   |   |   |
| No current at the front, s |   |   | 5 |   | Rack that left 4 beats ago: ST16 (T14) seal |   |   |   |   |   |   |   |   |   |
| No current at the back, s |   |   | 97.268 |   | Rack that left 5 beats ago: ST02 (D1) dryer |   |   |   |   |   |   |   |   |   |
| No current in total, s (120 allowed) |   |   | 102.268 |   |   |   |   |   |   |   |   |   |   |   |
| Line |   |   | Value |   |   |   |   |   |   |   |   |   |   |   |
| Flight bars in use |   |   | 6 |   |   |   |   |   |   |   |   |   |   |   |
| Load stand to load stand, s |   |   | 5932 |   |   |   |   |   |   |   |   |   |   |   |
| Load stand to load stand, h:mm:ss |   |   | 01:38 |   |   |   |   |   |   |   |   |   |   |   |
| Robot waiting, s a beat |   |   | 210 |   |   |   |   |   |   |   |   |   |   |   |
| Robot busy |   |   | 0.8164 |   |   |   |   |   |   |   |   |   |   |   |
| Bar sits on the stand, s |   |   | 932 |   |   |   |   |   |   |   |   |   |   |   |
| Loader can run over 7:00 by, s |   |   | 30 |   |   |   |   |   |   |   |   |   |   |   |
| Racks back on the stand by 2:15 PM |   |   | 21 |   |   |   |   |   |   |   |   |   |   |   |
| Brackets a shift |   |   | 2016 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: 7-bar events**

| Recommended, seven flight bars: one beat, every event |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Beat is 1005 seconds (16:45). Second 0 is the hooks engaging on a loaded rack at the load stand. The same events repeat at the same second of every beat. |   |   |   |   |   |   |   |   |   |   |   |
| Blue start times set the schedule. Every other start follows from the event before it. Empty-trip "no rack" rows are the robot alone. |   |   |   |   |   |   |   |   |   |   |   |
| Beat, s |   | 1005 |   |   |   |   |   |   |   |   |   |
| Start, s | Start, m:ss | Lasts, s | End, s | Move | Rack | Event | Station | Tank no. painted on | Started by | Proved by | Note |
| 0 | 0:00 | 2 | 2 | 1 | leaving now | Hooks engage | ST01 | none | GA-DR2 | GA-PX1, GA-PX2 |   |
| 2 | 0:02 | 9 | 11 | 1 | leaving now | Hoist up | ST01 | none | GA-DR2 | GA-PX5 |   |
| 11 | 0:11 | 8 | 19 | 1 | leaving now | Travel to ST03 | gantry |   | GA-DR1 | GA-PE1 |   |
| 19 | 0:19 | 2 | 21 | 1 | leaving now | Settle and position check | ST03 | T1 | GA-PE1 | GA-PE1 |   |
| 21 | 0:21 | 9 | 30 | 1 | leaving now | Hoist down | ST03 | T1 | GA-DR2 | GA-PX6 | Time in tank starts when this ends |
| 30 | 0:30 | 2 | 32 | 1 | leaving now | Hooks release | ST03 | T1 | GA-DR2 | ST03-PX1, ST03-PX2 |   |
| 32 | 0:32 | 4 | 36 | 1 | no rack | Empty trip to ST02 | gantry |   | GA-DR1 | GA-PE1 | Hooks down |
| 36 | 0:36 | 2 | 38 | 1 | no rack | Settle and position check | ST02 | D1 | GA-PE1 | GA-PE1 |   |
| 38 | 0:38 | 2 | 40 | 15 | left 6 beats ago | Hooks engage | ST02 | D1 | GA-DR2 | GA-PX1, GA-PX2 |   |
| 40 | 0:40 | 9 | 49 | 15 | left 6 beats ago | Hoist up | ST02 | D1 | GA-DR2 | GA-PX5 | Time in tank stops here |
| 49 | 0:49 | 5 | 54 | 15 | left 6 beats ago | Travel to ST01 | gantry |   | GA-DR1 | GA-PE1 |   |
| 54 | 0:54 | 2 | 56 | 15 | left 6 beats ago | Settle and position check | ST01 | none | GA-PE1 | GA-PE1 |   |
| 56 | 0:56 | 9 | 65 | 15 | left 6 beats ago | Hoist down | ST01 | none | GA-DR2 | GA-PX6 |   |
| 65 | 1:05 | 2 | 67 | 15 | left 6 beats ago | Hooks release | ST01 | none | GA-DR2 | ST01-PX1, ST01-PX2 |   |
| 67 | 1:07 | 13 | 80 | 15 | no rack | Empty trip to ST08 | gantry |   | GA-DR1 | GA-PE1 | Hooks down |
| 80 | 1:20 | 2 | 82 | 15 | no rack | Settle and position check | ST08 | T6 | GA-PE1 | GA-PE1 |   |
| 82 | 1:22 | 2 | 84 | 7 | left 1 beat ago | Hooks engage | ST08 | T6 | GA-DR2 | GA-PX1, GA-PX2 |   |
| 84 | 1:24 | 9 | 93 | 7 | left 1 beat ago | Hoist up | ST08 | T6 | GA-DR2 | GA-PX5 | Time in tank stops here |
| 93 | 1:33 | 10 | 103 | 7 | left 1 beat ago | Drip over tank | ST08 | T6 | GA-PX5 | GA-PX5 | Timed in CP-1, hoist stays full up |
| 103 | 1:43 | 3 | 106 | 7 | left 1 beat ago | Drip tray out | gantry |   | GA-SV1 | GA-PX3 |   |
| 106 | 1:46 | 11 | 117 | 7 | left 1 beat ago | Travel to anodize | gantry |   | GA-DR1 | GA-PE1 | Longest trip of the three |
| 117 | 1:57 | 2 | 119 | 7 | left 1 beat ago | Settle and position check | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | GA-PE1 | GA-PE1 |   |
| 119 | 1:59 | 3 | 122 | 7 | left 1 beat ago | Drip tray in | gantry |   | GA-SV1 | GA-PX4 |   |
| 122 | 2:02 | 9 | 131 | 7 | left 1 beat ago | Hoist down | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | GA-DR2 | GA-PX6 | Time in tank starts when this ends |
| 131 | 2:11 | 2 | 133 | 7 | left 1 beat ago | Hooks release | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | GA-DR2 | ST09-PX1, PX2 (ST10, ST11 in turn) |   |
| 131 | 2:11 | 5 | 136 |   | left 1 beat ago | Rectifier checks bar contact | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | GA-PX6 | ST09-RC1 (ST10, ST11 in turn) | No current yet |
| 133 | 2:13 | 14 | 147 | 7 | no rack | Empty trip to ST16 | gantry |   | GA-DR1 | GA-PE1 | Hooks down |
| 136 | 2:16 | 120 | 256 |   | left 1 beat ago | Rectifier ramps 0 to 970 A | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | ST09-RC1 (ST10, ST11 in turn) | ST09-RC1 (ST10, ST11 in turn) | Proved by at-current contact |
| 147 | 2:27 | 2 | 149 | 7 | no rack | Settle and position check | ST16 | T14 | GA-PE1 | GA-PE1 |   |
| 149 | 2:29 | 2 | 151 | 13 | left 5 beats ago | Hooks engage | ST16 | T14 | GA-DR2 | GA-PX1, GA-PX2 |   |
| 151 | 2:31 | 9 | 160 | 13 | left 5 beats ago | Hoist up | ST16 | T14 | GA-DR2 | GA-PX5 | Time in tank stops here |
| 160 | 2:40 | 10 | 170 | 13 | left 5 beats ago | Drip over tank | ST16 | T14 | GA-PX5 | GA-PX5 | Timed in CP-1, hoist stays full up |
| 170 | 2:50 | 3 | 173 | 13 | left 5 beats ago | Drip tray out | gantry |   | GA-SV1 | GA-PX3 |   |
| 173 | 2:53 | 5 | 178 | 13 | left 5 beats ago | Travel to ST17 | gantry |   | GA-DR1 | GA-PE1 |   |
| 178 | 2:58 | 2 | 180 | 13 | left 5 beats ago | Settle and position check | ST17 | T15 | GA-PE1 | GA-PE1 |   |
| 180 | 3:00 | 3 | 183 | 13 | left 5 beats ago | Drip tray in | gantry |   | GA-SV1 | GA-PX4 |   |
| 183 | 3:03 | 9 | 192 | 13 | left 5 beats ago | Hoist down | ST17 | T15 | GA-DR2 | GA-PX6 | Time in tank starts when this ends |
| 192 | 3:12 | 2 | 194 | 13 | left 5 beats ago | Hooks release | ST17 | T15 | GA-DR2 | ST17-PX1, ST17-PX2 |   |
| 194 | 3:14 | 7 | 201 | 13 | no rack | Empty trip to ST14 | gantry |   | GA-DR1 | GA-PE1 | Hooks down |
| 201 | 3:21 | 2 | 203 | 13 | no rack | Settle and position check | ST14 | T12 | GA-PE1 | GA-PE1 |   |
| 203 | 3:23 | 2 | 205 | 11 | left 4 beats ago | Hooks engage | ST14 | T12 | GA-DR2 | GA-PX1, GA-PX2 |   |
| 205 | 3:25 | 9 | 214 | 11 | left 4 beats ago | Hoist up | ST14 | T12 | GA-DR2 | GA-PX5 | Time in tank stops here |
| 214 | 3:34 | 10 | 224 | 11 | left 4 beats ago | Drip over tank | ST14 | T12 | GA-PX5 | GA-PX5 | Timed in CP-1, hoist stays full up |
| 224 | 3:44 | 3 | 227 | 11 | left 4 beats ago | Drip tray out | gantry |   | GA-SV1 | GA-PX3 |   |
| 227 | 3:47 | 4 | 231 | 11 | left 4 beats ago | Travel to ST15 | gantry |   | GA-DR1 | GA-PE1 |   |
| 231 | 3:51 | 2 | 233 | 11 | left 4 beats ago | Settle and position check | ST15 | T13 | GA-PE1 | GA-PE1 |   |
| 233 | 3:53 | 3 | 236 | 11 | left 4 beats ago | Drip tray in | gantry |   | GA-SV1 | GA-PX4 |   |
| 236 | 3:56 | 9 | 245 | 11 | left 4 beats ago | Hoist down | ST15 | T13 | GA-DR2 | GA-PX6 | Time in tank starts when this ends |
| 245 | 4:05 | 2 | 247 | 11 | left 4 beats ago | Hooks release | ST15 | T13 | GA-DR2 | ST15-PX1, ST15-PX2 |   |
| 247 | 4:07 | 5 | 252 | 11 | no rack | Empty trip to ST17 | gantry |   | GA-DR1 | GA-PE1 | Hooks down |
| 252 | 4:12 | 2 | 254 | 11 | no rack | Settle and position check | ST17 | T15 | GA-PE1 | GA-PE1 |   |
| 254 | 4:14 | 2 | 256 | 14 | left 5 beats ago | Hooks engage | ST17 | T15 | GA-DR2 | GA-PX1, GA-PX2 |   |
| 256 | 4:16 | 9 | 265 | 14 | left 5 beats ago | Hoist up | ST17 | T15 | GA-DR2 | GA-PX5 | Time in tank stops here |
| 256 | 4:16 | 2078 | 2334 |   | left 1 beat ago | Rectifier holds 970 A | ST09, ST10, ST11 in turn | T7, T8, T9 in turn | ST09-RC1 (ST10, ST11 in turn) | ST09-RC1 (ST10, ST11 in turn) | Runs on into the second beat after this one. Amp-minutes done contact ends it |
| 265 | 4:25 | 15 | 280 | 14 | left 5 beats ago | Drip over tank | ST17 | T15 | GA-PX5 | GA-PX5 | Timed in CP-1, hoist stays full up |

… (111 more rows in the original file)

**Sheet: 7-bar tank times**

| Recommended, seven flight bars: time each rack spends in each tank |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every rack gets exactly these times. Limits are PS-114 Rev F. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Beat, s | 1005 |   | Racks an hour |   | 3.5821 |   |   |   |   |   |   |   |   |   |
| Station | Tank no. painted on | What it is | Full down, second of beat | Hoist starts up, second of beat | Beats in between | Time in tank, s | Time in tank, m:ss | Min, s | Max, s | Over the min by, s | Under the max by, s | In limits? | Drip charted, s | PS-114 drip, s |
| ST03 | T1 | Soak clean | 30 | 498 | 0 | 468 | 7:48 | 240 | 480 | 228 | 12 | Yes | 15 | 15 |
| ST04 | T2 | City rinse | 544 | 629 | 0 | 85 | 1:25 | 60 | 120 | 25 | 35 | Yes | 10 | 10 |
| ST05 | T3 | Caustic etch | 669 | 753 | 0 | 84 | 1:24 | 60 | 90 | 24 | 6 | Yes | 5 | 5 |
| ST06 | T4 | City rinse | 788 | 848 | 0 | 60 | 1:00 | 60 | 180 | 0 | 120 | Yes | 10 | 10 |
| ST07 | T5 | Desmut | 888 | 948 | 0 | 60 | 1:00 | 60 | 180 | 0 | 120 | Yes | 10 | 10 |
| ST08 | T6 | City rinse | 988 | 84 | 1 | 101 | 1:41 | 60 | 240 | 41 | 139 | Yes | 10 | 10 |
| ST09, ST10, ST11 in turn | T7, T8, T9 in turn | Anodize | 131 | 423 | 2 | 2302 | 38:22 | 2213 | 2317 | 89 | 15 | Yes | 15 | 15 |
| ST12 | T10 | City rinse | 475 | 565 | 0 | 90 | 1:30 | 60 | 120 | 30 | 30 | Yes | 10 | 10 |
| ST13 | T11 | DI rinse | 606 | 690 | 0 | 84 | 1:24 | 60 | 120 | 24 | 36 | Yes | 10 | 10 |
| ST14 | T12 | Black dye | 730 | 205 | 1 | 480 | 8:00 | 480 | 600 | 0 | 120 | Yes | 10 | 10 |
| ST15 | T13 | City rinse | 245 | 363 | 0 | 118 | 1:58 | 60 | 120 | 58 | 2 | Yes | 10 | 10 |
| ST16 | T14 | Seal | 403 | 151 | 1 | 753 | 12:33 | 720 | 840 | 33 | 87 | Yes | 10 | 10 |
| ST17 | T15 | DI rinse | 192 | 256 | 0 | 64 | 1:04 | 60 | 120 | 4 | 56 | Yes | 15 | 15 |
| ST02 | D1 | Dryer | 334 | 40 | 1 | 711 | 11:51 | 360 | 900 | 351 | 189 | Yes | none | none |
| Anodize current |   |   | Value |   | Where the bars sit at second 0 |   |   |   |   |   |   |   |   |   |
| Current on all three rectifiers, A |   |   | 970 |   | Loaded rack on ST01, about to leave |   |   |   |   |   |   |   |   |   |
| Amps per sq ft (12 to 18 allowed) |   |   | 12.125 |   | Rack that left 1 beat ago: ST08 (T6) city rinse |   |   |   |   |   |   |   |   |   |
| Amp-minutes on the counter |   |   | 34560 |   | Rack that left 2 beats ago: an anodize tank (ST09, ST10 or ST11) |   |   |   |   |   |   |   |   |   |
| Current on, s |   |   | 2197.73 |   | Rack that left 3 beats ago: an anodize tank (ST09, ST10 or ST11) |   |   |   |   |   |   |   |   |   |
| No current at the front, s |   |   | 5 |   | Rack that left 4 beats ago: ST14 (T12) black dye |   |   |   |   |   |   |   |   |   |
| No current at the back, s |   |   | 99.268 |   | Rack that left 5 beats ago: ST16 (T14) seal |   |   |   |   |   |   |   |   |   |
| No current in total, s (120 allowed) |   |   | 104.268 |   | Rack that left 6 beats ago: ST02 (D1) dryer |   |   |   |   |   |   |   |   |   |
| Line |   |   | Value |   |   |   |   |   |   |   |   |   |   |   |
| Flight bars in use |   |   | 7 |   |   |   |   |   |   |   |   |   |   |   |
| Load stand to load stand, s |   |   | 6097 |   |   |   |   |   |   |   |   |   |   |   |
| Load stand to load stand, h:mm:ss |   |   | 01:41 |   |   |   |   |   |   |   |   |   |   |   |
| Robot waiting, s a beat |   |   | 108 |   |   |   |   |   |   |   |   |   |   |   |
| Robot busy |   |   | 0.8925 |   |   |   |   |   |   |   |   |   |   |   |
| Bar sits on the stand, s |   |   | 938 |   |   |   |   |   |   |   |   |   |   |   |
| Loader can run over 7:00 by, s |   |   | 19 |   |   |   |   |   |   |   |   |   |   |   |
| Racks back on the stand by 2:15 PM |   |   | 24 |   |   |   |   |   |   |   |   |   |   |   |
| Brackets a shift |   |   | 2304 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Shift count**

| One shift, rack by rack |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| First rack leaves at 6:00 AM. Last one has to be back on the stand by 2:15 PM. Nothing stays in a tank overnight. |   |   |   |   |   |   |
|   | Today, six bars |   |   | Seven bars |   |   |
| Rack | Leaves stand | Back on stand | Back by 2:15? | Leaves stand | Back on stand | Back by 2:15? |
| 1 | 06:00 | 07:38 | Yes | 06:00 | 07:41 | Yes |
| 2 | 06:19 | 07:57 | Yes | 06:16 | 07:58 | Yes |
| 3 | 06:38 | 08:17 | Yes | 06:33 | 08:15 | Yes |
| 4 | 06:57 | 08:36 | Yes | 06:50 | 08:31 | Yes |
| 5 | 07:16 | 08:55 | Yes | 07:07 | 08:48 | Yes |
| 6 | 07:35 | 09:14 | Yes | 07:23 | 09:05 | Yes |
| 7 | 07:54 | 09:33 | Yes | 07:40 | 09:22 | Yes |
| 8 | 08:13 | 09:52 | Yes | 07:57 | 09:38 | Yes |
| 9 | 08:32 | 10:11 | Yes | 08:14 | 09:55 | Yes |
| 10 | 08:51 | 10:30 | Yes | 08:30 | 10:12 | Yes |
| 11 | 09:10 | 10:49 | Yes | 08:47 | 10:29 | Yes |
| 12 | 09:29 | 11:08 | Yes | 09:04 | 10:45 | Yes |
| 13 | 09:48 | 11:27 | Yes | 09:21 | 11:02 | Yes |
| 14 | 10:07 | 11:46 | Yes | 09:37 | 11:19 | Yes |
| 15 | 10:26 | 12:05 | Yes | 09:54 | 11:36 | Yes |
| 16 | 10:46 | 12:24 | Yes | 10:11 | 11:52 | Yes |
| 17 | 11:05 | 12:43 | Yes | 10:28 | 12:09 | Yes |
| 18 | 11:24 | 13:03 | Yes | 10:44 | 12:26 | Yes |
| 19 | 11:43 | 13:22 | Yes | 11:01 | 12:43 | Yes |
| 20 | 12:02 | 13:41 | Yes | 11:18 | 12:59 | Yes |
| 21 | 12:21 | 14:00 | Yes | 11:35 | 13:16 | Yes |
| 22 | 12:40 | 14:19 | no | 11:51 | 13:33 | Yes |
| 23 | 12:59 | 14:38 | no | 12:08 | 13:50 | Yes |
| 24 | 13:18 | 14:57 | no | 12:25 | 14:06 | Yes |
| 25 | 13:37 | 15:16 | no | 12:42 | 14:23 | no |
| 26 | 13:56 | 15:35 | no | 12:58 | 14:40 | no |
| 27 | 14:15 | 15:54 | no | 13:15 | 14:57 | no |
| 28 | 14:34 | 16:13 | no | 13:32 | 15:13 | no |
| Count |   |   | 21 |   |   | 24 |
| Assumes the other bars are parked bare on their saddles overnight where the chart has them at second 0, |   |   |   |   |   |   |
| copper above the solution. The robot runs the chart from 6:00 and the program skips the rectifier on a bare bar. |   |   |   |   |   |   |

**Sheet: Four ideas**

| Lawrence's four ideas, and pairs of them |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Each line is the shortest beat that meets PS-114, STD-07 and the guarded-area rule, from a search of every possible order of the robot's 15 moves. |   |   |   |   |   |   |   |   |
| Line set up as | Cost | Shortest beat, s | Racks an hour | 3-1/2 an hour? | Load stand to load stand, s | Racks back by 2:15 | 28 a shift? | What limits it, or why not |
| As it sits, 6 bars, 970 A | none | 1144 | 3.1469 | No | 5932 | 21 | No | Bars. All six are tied up, so the robot waits 210 s a beat. |
| As it sits, rectifiers left at 1,000 A | none | 1180 | 3.0508 | No | 5967 | 21 | No | At 1,000 A the rack is done too soon for the robot to be back. 970 A lines them up. |
| Idea 1: three 1,500 A rectifiers | \$42,600 plus electrician | 1061 | 3.393 | No | 5372 | 23 | No | Frees bars sooner, but 18 amps per sq ft caps it at 1,440 A. Still short. |
| Idea 2: second loader | about \$52,000 a year | 1144 | 3.1469 | No | 5787 | 21 | No | A 5:00 swap does not shorten the beat. The loader is not what it waits on. |
| Idea 3: 5 s off every drip | none | 1087 | 3.3119 | No | 5584 | 23 | No | Not available now. Etch is already at the 5 s floor, the rest means refiling with the water district (about 90 days), and more acid reaches the dye. |
| Idea 4: seventh flight bar | \$2,850 | 1005 | 3.5821 | Yes | 6097 | 24 | No | The robot. It is busy 89 percent of the beat and waits only while a rack sits out its minute in T4 and again in T5. |
| 1 and 2 |   | 1061 | 3.393 | No | 5372 | 23 | No | Slowed to a 1,067 s beat, this pair gets 24 back instead of 23. |
| 1 and 3 |   | 1021 | 3.526 | Yes | 5172 | 25 | No | Needs the refiling. |
| 1 and 4 |   | 1005 | 3.5821 | Yes | 6097 | 24 | No | Same as the bar alone. |
| 2 and 3 |   | 1087 | 3.3119 | No | 5502 | 23 | No | Same as the drips alone. |
| 2 and 4 |   | 1005 | 3.5821 | Yes | 6097 | 24 | No | Same as the bar alone. |
| 3 and 4 |   | 965 | 3.7306 | Yes | 5857 | 25 | No | Best pair. One more rack a shift than the bar alone, after the refiling. |
| All four |   | 965 | 3.7306 | Yes | 5857 | 25 | No | Same as 3 and 4. |
| What 28 a shift would take |   |   |   |   |   |   |   |   |
| Line | Beat, s | Stand to stand, s | Hours for 28 | 28th back, 6:00 start |   |   |   |   |
| As it sits | 1144 | 5932 | 10:13 | 16:13 |   |   |   |   |
| Seven bars | 1005 | 6097 | 09:13 | 15:13 |   |   |   |   |
| Beats in this table were each found two ways, by two separate searches, and they agree. Nothing one second shorter works. |   |   |   |   |   |   |   |   |

… (1 more sheets in the original file: Basis)

## WMW-2614\_timing\_charts.pdf

[Open the file](output/WMW-2614_timing_charts.pdf) · PDF, 21 KB

```
--- page 1 of 2 ---
CRAGIN BLACK LINE TIMING CHART
TODAY, 6 FLIGHT BARS
BEAT
19:04  (1,144 s)
RACKS AN HOUR
3.15
RACKS BACK BY 2:15
21
RECTIFIERS
970 A, ALL THREE
IN TANK
ALLOWED
ROBOT
black: rack on hooks
ST01
Load stand
15:32
on the stand
ST02
D1
Dryer
7:10
6:00 to 15:00
ST03
T1
Soak clean
4:31
4:00 to 8:00
ST04
T2
City rinse
1:27
1:00 to 2:00
ST05
T3
Caustic etch
1:14
1:00 to 1:30
ST06
T4
City rinse
2:54
1:00 to 3:00
ST07
T5
Desmut
1:58
1:00 to 3:00
ST08
T6
City rinse
3:54
1:00 to 4:00
ST09
T7
Anodize A
38:20
36:53 to 38:37
ST10
T8
Anodize B
38:20
36:53 to 38:37
ST11
T9
Anodize C
38:20
36:53 to 38:37
ST12
T10
City rinse
1:20
1:00 to 2:00
ST13
T11
DI rinse
1:33
1:00 to 2:00
ST14
T12
Black dye
9:24
8:00 to 10:00
ST15
T13
City rinse
1:00
1:00 to 2:00
ST16
T14
Seal
12:00
12:00 to 14:00
ST17
T15
DI rinse
1:30
1:00 to 2:00
R1
ST09-RC1, T7
36:37
amp-minutes
R2
ST10-RC1, T8
36:37
amp-minutes
R3
ST11-RC1, T9
36:37
amp-minutes
LOADER
7:00
one person
2
2
3
3
3
3
4
4
4
4
4
4
4
4
4
5
5
5
5
5
5
5
5
5
5
6
6
6
6
6
6
6
6
6
6
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
2
2
2
2
2
2
2
2
2
2
2
2
2
2
2
3
3
3
3
3
3
3
3
3
3
3
3
4
4
4
4
4
4
4
4
5
5
5
5
5
5
5
5
6
6
6
6
6
6
SWAP
SWAP
SWAP
SWAP
SWAP
SWAP
BEAT 1
0:00
BEAT 2
19:04
BEAT 3
38:08
BEAT 4
57:12
BEAT 5
76:16
BEAT 6
95:20
114:24
min:sec, ticks 4:00 apart
NUMBER AND COLOR = FLIGHT BAR
1
2
3
4
5
6
loader in guarded area, robot stays out of ST01 to ST03
2:00 current ramp
Anodize tanks take racks in turn: T7, T8, T9.
ONE BEAT, TO THE SECOND. The robot does this every 19:04.
Top number: second the hooks engage.  Red: number painted on the tank.  AN: T7, T8 or T9.
ROBOT
01-03
0
stand-T1
03-04
299
T1-T2
04-05
432
T2-T3
05-06
546
T3-T4
06-07
755
T4-T5
07-08
913
T5-T6
08-AN
43
T6-AN
AN-12
102
AN-T10
12-13
234
T10-T11
13-14
368
T11-T12
14-15
972
T12-T13
15-16
1072
T13-T14
16-17
688
T14-T15
17-02
819
T15-D1
02-01
183
D1-stand
LOADER
SPLINE SWAP 7:00   LOADER OK at 359, SWAP DONE by 779
0
1144
100
200
300
400
500
600
700
800
900
1000
1100
PS-114 Rev F, STD-07 Rev C, layout M01 Rev 2. Every event and its tags: workbook, Today events.
WMW-2614   Sheet 1 of 2   16 Jan 2026   Drawn ________  Checked ________

--- page 2 of 2 ---
CRAGIN BLACK LINE TIMING CHART
WITH 7 FLIGHT BARS
BEAT
16:45  (1,005 s)
RACKS AN HOUR
3.58
RACKS BACK BY 2:15
24
RECTIFIERS
970 A, ALL THREE
IN TANK
ALLOWED
ROBOT
black: rack on hooks
ST01
Load stand
15:38
on the stand
ST02
D1
Dryer
11:51
6:00 to 15:00
ST03
T1
Soak clean
7:48
4:00 to 8:00
ST04
T2
City rinse
1:25
1:00 to 2:00
ST05
T3
Caustic etch
1:24
1:00 to 1:30
ST06
T4
City rinse
1:00
1:00 to 3:00
ST07
T5
Desmut
1:00
1:00 to 3:00
ST08
T6
City rinse
1:41
1:00 to 4:00
ST09
T7
Anodize A
38:22
36:53 to 38:37
ST10
T8
Anodize B
38:22
36:53 to 38:37
ST11
T9
Anodize C
38:22
36:53 to 38:37
ST12
T10
City rinse
1:30
1:00 to 2:00
ST13
T11
DI rinse
1:24
1:00 to 2:00
ST14
T12
Black dye
8:00
8:00 to 10:00
ST15
T13
City rinse
1:58
1:00 to 2:00
ST16
T14
Seal
12:33
12:00 to 14:00
ST17
T15
DI rinse
1:04
1:00 to 2:00
R1
ST09-RC1, T7
36:37
amp-minutes
R2
ST10-RC1, T8
36:37
amp-minutes
R3
ST11-RC1, T9
36:37
amp-minutes
LOADER
7:00
one person
2
3
3
3
3
4
4
4
4
4
4
5
5
5
5
5
5
5
5
5
5
6
6
6
6
6
6
6
6
6
6
7
7
7
7
7
7
7
7
7
7
7
1
1
1
1
1
1
1
1
1
1
1
1
1
1
1
2
2
2
2
2
2
2
2
2
2
2
2
2
3
3
3
3
3
3
3
3
3
3
3
4
4
4
4
4
4
4
4
5
5
5
5
5
5
5
5
6
6
6
6
6
SWAP
SWAP
SWAP
SWAP
SWAP
SWAP
BEAT 1
0:00
BEAT 2
16:45
BEAT 3
33:30
BEAT 4
50:15
BEAT 5
67:00
BEAT 6
83:45
100:30
min:sec, ticks 4:00 apart
NUMBER AND COLOR = FLIGHT BAR
1
2
3
4
5
6
7
loader in guarded area, robot stays out of ST01 to ST03
2:00 current ramp
Anodize tanks take racks in turn: T7, T8, T9.
ONE BEAT, TO THE SECOND. The robot does this every 16:45.
Top number: second the hooks engage.  Red: number painted on the tank.  AN: T7, T8 or T9.
ROBOT
01-03
0
stand-T1
03-04
496
T1-T2
04-05
627
T2-T3
05-06
751
T3-T4
06-07
846
T4-T5
07-08
946
T5-T6
08-AN
82
T6-AN
AN-12
421
AN-T10
12-13
563
T10-T11
13-14
688
T11-T12
14-15
203
T12-T13
15-16
361
T13-T14
16-17
149
T14-T15
17-02
254
T15-D1
02-01
38
D1-stand
LOADER
SPLINE SWAP 7:00   LOADER OK at 556, SWAP DONE by 976
0
1005
100
200
300
400
500
600
700
800
900
Use only after bar 7 is in. PS-114 Rev F, STD-07 Rev C, layout M01 Rev 2. Every event: workbook, 7-bar events.
WMW-2614   Sheet 2 of 2   16 Jan 2026   Drawn ________  Checked ________
```
