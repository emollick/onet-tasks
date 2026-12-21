# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 2026-07-08\_Corvane\_results\_letter.eml

[Open the file](inputs/2026-07-08_Corvane_results_letter.eml) · email, 2 KB

```
From: Jeremy Wood <jwood@corvanethermal.com>
To: Kathleen Brown <kbrown@moosicridgelines.com>
Cc: Debra Arnold <darnold@moosicridgelines.com>, <>
Date: Wed, 08 Jul 2026 10:26:14 -0400
Subject: Coach 2217 e-Rooftop 48V results and conversion program, agreement MRL-2026-014

Kathleen,

Roaring Brook released the cell data to both of us last week and our
applications group has been through it. We are very pleased with it.
The e-Rooftop 48V cut air-conditioning fuel by 57 percent and will save
732 gallons per coach per year. All three Exhibit C guarantees are met.

How we got there:

A/C fuel, gallons per hour (fuel with A/C on less fuel with A/C off, same
phase, average of the three repeats, day tank scale, each phase converted
at the density on its own fuel certificate):

Mode       Cond   Belt      e-Rooftop
Idle       A      0.701      0.743
Idle       B      0.656      0.373
Idle       C      0.504      0.214
Urban      A      0.844      0.740
Urban      B      0.786      0.369
Urban      C      0.620      0.203
Suburban   A      1.025      0.766
Suburban   B      0.906      0.358
Suburban   C      0.755      0.214
Highway    A      1.275      0.817
Highway    B      1.069      0.372
Highway    C      0.866      0.205

Weighted by Exhibit C Tables 1 and 2:  belt 0.862, e-Rooftop 0.374,
difference 0.488 gal/h.

Annual saving: 0.488 gal/h x 1,500 cooling hours = 732 gallons. 1,500 hours
is the figure we use for coach service in the Northeast.

Net cooling at Condition A, Btu/h, from the air-side channels:

Mode            Belt   e-Rooftop  Ratio
Idle          52,000      88,583    170%
Urban         66,688      92,813    139%
Suburban      84,244      95,014    113%
Highway       98,678      96,137     97%

Every mode is above the 95 percent line, and at idle your passengers get
about 70 percent more cooling than they do today.

At 732 gallons a coach, the 35 remaining coaches would save about 25,620
gallons a year. I would like to reserve 35 kits for you. We need your
notice by July 31 under Section 8 to hold the production slots. I am glad
to meet with you and your general manager before then.

Regards,
Jeremy Wood
Field Applications Manager
Corvane Thermal Systems
```

## Conversion\_description\_2217\_revB.docx

[Open the file](inputs/Conversion_description_2217_revB.docx) · Word document, 38 KB

#### Conversion description: coach 2217

Job RB-26-071. Customer: Moosic Ridge Lines. Prepared by N. Moreno, Vehicle Systems, June 29, 2026. Rev. B.

##### 1. The coach

Unit 2217 is a 2018 45-foot intercity coach, 55 passengers, with a Cummins X12 and an Allison B500. It is representative of the 45-foot coaches on the customer's roster. The coach builder's design cooling load is 82,000 Btu/h at 95 F outside with a full passenger load.

##### 2. What was removed and fitted

| Item               | Belt-drive system (Phase 1)                                                       | Corvane e-Rooftop 48V (Phase 2)                                                                                                       |
|--------------------|-----------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| Compressor         | Four-cylinder open-drive reciprocating, 40 cu in, one stage of cylinder unloading | Two hermetic scroll compressors, variable speed, 1,800 to 6,000 rpm                                                                   |
| Compressor drive   | Engine crankshaft belt, electromagnetic clutch                                    | 48 V inverters on rooftop unit                                                                                                        |
| Refrigerant        | R-134a, 18.5 lb                                                                   | R-134a, 9.2 lb, sealed circuit                                                                                                        |
| Expansion device   | Thermostatic valve                                                                | Electronic valve                                                                                                                      |
| Evaporator blowers | Six brushed 24 V motors, two speeds                                               | Six brushless 48 V motors, variable speed                                                                                             |
| Condenser fans     | Four brushed 24 V motors                                                          | Four brushless 48 V motors, variable speed                                                                                            |
| Light-load control | Unloading, clutch cycling, heated coolant reheat to hold supply temperature       | Compressor speed follows load, no reheat                                                                                              |
| Electrical supply  | Coach 24 V alternator                                                             | 48 V belt-driven generator, 12.5 kW, air cooled, with 9.6 kWh lithium iron phosphate pack. Coach 24 V alternator kept for other loads |
| Weight change      |                                                                                   | +35 lb net                                                                                                                            |

##### 3. 48 V generator and pack

The generator mounts in the old compressor position and is driven by an eight-rib belt from the crankshaft pulley at 2.6 times engine speed. It turns whenever the engine turns. The field controller, contactors, pack cooling fan and inverter pre-charge circuits are live with the ignition on.

The generator is the only source of energy for the 48 V system when the coach is on the road. The pack carries the air conditioning during engine start and at shift events, and it evens out the load on the generator. The controller uses energy from the pack when state of charge is high and then lets it settle to a holding level, between the low 70s and low 80s depending on load. A shore charging socket is fitted for shop use. The customer's garages have no shore supply for it. In the test cell, the pack was put on the shore charger during conditioning before each set of A/C-on runs.

##### 4. Temperature control

Both systems are automatic. Cooling is enabled at outside temperatures of 60 F and above and locked out below 60 F. Drivers cannot switch it off. Interior set point is 73 F. When the cooling load is above what the system can deliver, the interior temperature rises.

##### 5. Commissioning checks, June 12, 2026

- Leak check: no leaks at 5 g/yr sensitivity.

- Generator output on load bank: 12.4 kW at 1,900 engine rpm.

- Condensate drains: both sides clear, flow checked with 1 gal of water each side. Catch funnel fitted to the common drain for the cell.

- Supply duct measuring nozzle and sensors refitted. See form QF-118.

- Generator belt tension set to 180 lb. Recheck after first day of running.

## DAQ\_2217\_Phase1\_belt\_10s.csv

[Open the file](inputs/DAQ_2217_Phase1_belt_10s.csv) · CSV table, 355 KB

| RUN | T\_S | SPEED\_MPH | ENG\_RPM | FUEL\_SCALE\_LB | ECU\_FUEL\_LPH | CELL\_F | RET\_DB\_F | RET\_RH | SUP\_DB\_F | SUP\_RH | EVAP\_ACFM | BARO\_INHG |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P1-01 | 0 | 62.1 | 1307 | 112.93 | 34.95 | 80.1 |   |   |   |   |   | 28.55 |
| P1-01 | 10 | 62.1 | 1310 | 112.745 | 34.6 | 80.0 |   |   |   |   |   | 28.56 |
| P1-01 | 20 | 61.8 | 1313 | 112.555 | 34.75 | 80.0 |   |   |   |   |   | 28.56 |
| P1-01 | 30 | 62.9 | 1307 | 112.365 | 35.05 | 79.8 |   |   |   |   |   | 28.56 |
| P1-01 | 40 | 62.0 | 1319 | 112.185 | 34.7 | 79.8 |   |   |   |   |   | 28.56 |
| P1-01 | 50 | 62.6 | 1310 | 111.995 | 34.2 | 79.7 |   |   |   |   |   | 28.55 |
| P1-01 | 60 | 62.4 | 1318 | 111.8 | 34.05 | 79.8 |   |   |   |   |   | 28.55 |
| P1-01 | 70 | 62.4 | 1320 | 111.615 | 35.0 | 79.7 |   |   |   |   |   | 28.55 |
| P1-01 | 80 | 62.4 | 1312 | 111.43 | 35.05 | 79.9 |   |   |   |   |   | 28.56 |
| P1-01 | 90 | 62.5 | 1322 | 111.235 | 34.7 | 79.9 |   |   |   |   |   | 28.55 |
| P1-01 | 100 | 62.1 | 1318 | 111.045 | 34.75 | 80.1 |   |   |   |   |   | 28.55 |
| P1-01 | 110 | 62.1 | 1316 | 110.86 | 34.65 | 80.1 |   |   |   |   |   | 28.55 |
| P1-01 | 120 | 62.8 | 1321 | 110.675 | 34.9 | 80.2 |   |   |   |   |   | 28.56 |
| P1-01 | 130 | 62.4 | 1324 | 110.485 | 35.3 | 80.2 |   |   |   |   |   | 28.56 |
| P1-01 | 140 | 62.9 | 1322 | 110.295 | 34.7 | 80.3 |   |   |   |   |   | 28.55 |
| P1-01 | 150 | 62.5 | 1318 | 110.11 | 35.15 | 80.1 |   |   |   |   |   | 28.56 |
| P1-01 | 160 | 62.4 | 1314 | 109.92 | 34.55 | 80.1 |   |   |   |   |   | 28.56 |
| P1-01 | 170 | 62.3 | 1313 | 109.735 | 34.7 | 80.1 |   |   |   |   |   | 28.56 |
| P1-01 | 180 | 62.2 | 1317 | 109.55 | 34.1 | 80.0 |   |   |   |   |   | 28.55 |
| P1-01 | 190 | 61.9 | 1314 | 109.36 | 34.4 | 80.1 |   |   |   |   |   | 28.55 |
| P1-01 | 200 | 62.1 | 1310 | 109.175 | 34.65 | 80.1 |   |   |   |   |   | 28.56 |
| P1-01 | 210 | 62.3 | 1309 | 108.985 | 34.3 | 80.0 |   |   |   |   |   | 28.55 |
| P1-01 | 220 | 62.2 | 1306 | 108.8 | 34.3 | 80.1 |   |   |   |   |   | 28.55 |
| P1-01 | 230 | 61.8 | 1306 | 108.62 | 34.45 | 80.0 |   |   |   |   |   | 28.56 |
| P1-01 | 240 | 62.1 | 1310 | 108.43 | 33.75 | 79.9 |   |   |   |   |   | 28.55 |
| P1-01 | 250 | 61.8 | 1304 | 108.245 | 33.6 | 80.0 |   |   |   |   |   | 28.56 |
| P1-01 | 260 | 61.8 | 1302 | 108.065 | 34.6 | 80.0 |   |   |   |   |   | 28.56 |
| P1-01 | 270 | 60.9 | 1303 | 107.875 | 33.75 | 80.1 |   |   |   |   |   | 28.55 |
| P1-01 | 280 | 61.5 | 1301 | 107.695 | 34.5 | 80.2 |   |   |   |   |   | 28.56 |
| P1-01 | 290 | 61.5 | 1300 | 107.51 | 33.7 | 80.3 |   |   |   |   |   | 28.56 |
| P1-01 | 300 | 61.3 | 1308 | 107.325 | 34.25 | 80.4 |   |   |   |   |   | 28.56 |
| P1-01 | 310 | 61.7 | 1311 | 107.14 | 33.8 | 80.5 |   |   |   |   |   | 28.55 |
| P1-01 | 320 | 61.0 | 1303 | 106.955 | 34.45 | 80.3 |   |   |   |   |   | 28.55 |
| P1-01 | 330 | 61.5 | 1305 | 106.765 | 34.35 | 80.2 |   |   |   |   |   | 28.55 |
| P1-01 | 340 | 61.5 | 1302 | 106.585 | 34.15 | 80.1 |   |   |   |   |   | 28.56 |
| P1-01 | 350 | 61.8 | 1306 | 106.4 | 34.15 | 80.1 |   |   |   |   |   | 28.55 |
| P1-01 | 360 | 61.3 | 1299 | 106.215 | 33.95 | 80.0 |   |   |   |   |   | 28.55 |
| P1-01 | 370 | 61.6 | 1305 | 106.025 | 34.1 | 79.8 |   |   |   |   |   | 28.56 |
| P1-01 | 380 | 61.4 | 1311 | 105.84 | 33.95 | 79.9 |   |   |   |   |   | 28.55 |
| P1-01 | 390 | 61.6 | 1302 | 105.655 | 34.3 | 79.9 |   |   |   |   |   | 28.56 |
| P1-01 | 400 | 61.8 | 1305 | 105.475 | 34.45 | 80.0 |   |   |   |   |   | 28.55 |
| P1-01 | 410 | 61.7 | 1306 | 105.285 | 34.15 | 79.9 |   |   |   |   |   | 28.55 |
| P1-01 | 420 | 61.8 | 1305 | 105.1 | 34.45 | 79.9 |   |   |   |   |   | 28.55 |
| P1-01 | 430 | 62.0 | 1312 | 104.915 | 34.5 | 79.8 |   |   |   |   |   | 28.55 |
| P1-01 | 440 | 62.3 | 1309 | 104.73 | 34.65 | 80.0 |   |   |   |   |   | 28.56 |
| P1-01 | 450 | 61.7 | 1317 | 104.53 | 34.45 | 79.9 |   |   |   |   |   | 28.56 |
| P1-01 | 460 | 62.3 | 1312 | 104.35 | 34.75 | 79.9 |   |   |   |   |   | 28.55 |
| P1-01 | 470 | 61.9 | 1311 | 104.155 | 34.35 | 80.0 |   |   |   |   |   | 28.55 |
| P1-01 | 480 | 62.1 | 1311 | 103.98 | 34.5 | 80.0 |   |   |   |   |   | 28.56 |
| P1-01 | 490 | 62.1 | 1310 | 103.785 | 34.7 | 80.0 |   |   |   |   |   | 28.56 |
| P1-01 | 500 | 62.6 | 1319 | 103.595 | 35.05 | 80.2 |   |   |   |   |   | 28.55 |
| P1-01 | 510 | 62.2 | 1315 | 103.405 | 35.15 | 80.2 |   |   |   |   |   | 28.56 |
| P1-01 | 520 | 63.0 | 1323 | 103.215 | 34.85 | 80.2 |   |   |   |   |   | 28.55 |
| P1-01 | 530 | 62.5 | 1317 | 103.03 | 34.6 | 80.2 |   |   |   |   |   | 28.55 |
| P1-01 | 540 | 62.7 | 1319 | 102.845 | 34.85 | 80.2 |   |   |   |   |   | 28.56 |
| P1-01 | 550 | 62.4 | 1319 | 102.65 | 34.85 | 80.1 |   |   |   |   |   | 28.55 |
| P1-01 | 560 | 62.7 | 1312 | 102.47 | 35.55 | 80.0 |   |   |   |   |   | 28.55 |
| P1-01 | 570 | 62.2 | 1320 | 102.275 | 34.95 | 79.9 |   |   |   |   |   | 28.55 |
| P1-01 | 580 | 62.6 | 1318 | 102.09 | 35.2 | 79.8 |   |   |   |   |   | 28.55 |

… (5,793 more rows in the original file)

## DAQ\_2217\_Phase2\_electric\_10s.csv

[Open the file](inputs/DAQ_2217_Phase2_electric_10s.csv) · CSV table, 481 KB

| RUN | T\_S | SPEED\_MPH | ENG\_RPM | FUEL\_SCALE\_LB | ECU\_FUEL\_LPH | CELL\_F | RET\_DB\_F | RET\_RH | SUP\_DB\_F | SUP\_RH | EVAP\_ACFM | BARO\_INHG | GEN\_A | PACK\_V | PACK\_A |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| P2-01 | 0 | 61.8 | 1310 | 120.065 | 34.45 | 79.9 |   |   |   |   |   | 28.84 | 3 | 51.42 | -0.1 |
| P2-01 | 10 | 62.0 | 1313 | 119.885 | 34.3 | 80.0 |   |   |   |   |   | 28.84 | 3 | 51.42 | 0.0 |
| P2-01 | 20 | 62.0 | 1314 | 119.69 | 35.6 | 79.9 |   |   |   |   |   | 28.85 | 3 | 51.43 | -0.4 |
| P2-01 | 30 | 62.6 | 1316 | 119.505 | 34.85 | 79.9 |   |   |   |   |   | 28.85 | 3 | 51.42 | -0.2 |
| P2-01 | 40 | 62.1 | 1320 | 119.315 | 35.35 | 79.9 |   |   |   |   |   | 28.85 | 3 | 51.42 | -0.2 |
| P2-01 | 50 | 62.4 | 1315 | 119.135 | 34.75 | 79.8 |   |   |   |   |   | 28.85 | 3 | 51.42 | -0.3 |
| P2-01 | 60 | 62.5 | 1323 | 118.94 | 35.15 | 79.7 |   |   |   |   |   | 28.84 | 4 | 51.43 | -0.7 |
| P2-01 | 70 | 62.4 | 1316 | 118.76 | 34.4 | 79.7 |   |   |   |   |   | 28.85 | 4 | 51.43 | -0.4 |
| P2-01 | 80 | 62.5 | 1310 | 118.57 | 35.05 | 79.7 |   |   |   |   |   | 28.85 | 4 | 51.43 | -0.5 |
| P2-01 | 90 | 61.9 | 1313 | 118.385 | 34.5 | 79.7 |   |   |   |   |   | 28.85 | 4 | 51.43 | -0.8 |
| P2-01 | 100 | 63.0 | 1315 | 118.195 | 34.5 | 79.7 |   |   |   |   |   | 28.85 | 3 | 51.42 | 0.1 |
| P2-01 | 110 | 62.6 | 1317 | 118.01 | 35.2 | 79.8 |   |   |   |   |   | 28.85 | 3 | 51.42 | 0.2 |
| P2-01 | 120 | 62.7 | 1316 | 117.82 | 34.9 | 79.8 |   |   |   |   |   | 28.84 | 3 | 51.42 | -0.1 |
| P2-01 | 130 | 62.3 | 1309 | 117.635 | 34.75 | 79.9 |   |   |   |   |   | 28.85 | 3 | 51.42 | 0.1 |
| P2-01 | 140 | 62.5 | 1323 | 117.45 | 34.9 | 79.9 |   |   |   |   |   | 28.84 | 3 | 51.42 | -0.3 |
| P2-01 | 150 | 62.2 | 1312 | 117.26 | 34.35 | 79.9 |   |   |   |   |   | 28.84 | 3 | 51.41 | 0.3 |
| P2-01 | 160 | 61.7 | 1314 | 117.075 | 34.85 | 79.9 |   |   |   |   |   | 28.85 | 3 | 51.42 | -0.3 |
| P2-01 | 170 | 62.0 | 1314 | 116.89 | 34.55 | 79.9 |   |   |   |   |   | 28.84 | 3 | 51.41 | 0.3 |
| P2-01 | 180 | 62.6 | 1310 | 116.7 | 34.5 | 79.9 |   |   |   |   |   | 28.85 | 3 | 51.42 | -0.3 |
| P2-01 | 190 | 62.2 | 1318 | 116.52 | 35.15 | 79.9 |   |   |   |   |   | 28.85 | 4 | 51.43 | -0.5 |
| P2-01 | 200 | 61.5 | 1315 | 116.33 | 34.7 | 80.0 |   |   |   |   |   | 28.85 | 3 | 51.42 | -0.1 |
| P2-01 | 210 | 62.3 | 1309 | 116.145 | 34.2 | 79.9 |   |   |   |   |   | 28.85 | 3 | 51.42 | -0.2 |
| P2-01 | 220 | 61.6 | 1312 | 115.96 | 33.85 | 79.9 |   |   |   |   |   | 28.84 | 4 | 51.43 | -0.6 |
| P2-01 | 230 | 62.0 | 1310 | 115.78 | 34.35 | 80.0 |   |   |   |   |   | 28.84 | 4 | 51.43 | -0.5 |
| P2-01 | 240 | 61.9 | 1314 | 115.59 | 34.75 | 80.1 |   |   |   |   |   | 28.85 | 3 | 51.42 | 0.2 |
| P2-01 | 250 | 61.7 | 1305 | 115.4 | 34.4 | 80.0 |   |   |   |   |   | 28.85 | 3 | 51.42 | 0.2 |
| P2-01 | 260 | 61.6 | 1310 | 115.225 | 34.5 | 79.9 |   |   |   |   |   | 28.84 | 3 | 51.42 | 0.2 |
| P2-01 | 270 | 61.7 | 1304 | 115.045 | 33.8 | 79.8 |   |   |   |   |   | 28.85 | 3 | 51.42 | 0.2 |
| P2-01 | 280 | 61.8 | 1302 | 114.855 | 34.65 | 80.0 |   |   |   |   |   | 28.84 | 3 | 51.43 | -0.4 |
| P2-01 | 290 | 61.8 | 1300 | 114.67 | 34.55 | 80.1 |   |   |   |   |   | 28.84 | 4 | 51.43 | -0.6 |
| P2-01 | 300 | 61.9 | 1299 | 114.49 | 34.0 | 80.1 |   |   |   |   |   | 28.85 | 3 | 51.42 | -0.2 |
| P2-01 | 310 | 61.6 | 1306 | 114.305 | 33.65 | 80.0 |   |   |   |   |   | 28.85 | 4 | 51.43 | -0.8 |
| P2-01 | 320 | 61.8 | 1301 | 114.115 | 34.6 | 80.1 |   |   |   |   |   | 28.85 | 3 | 51.42 | 0.1 |
| P2-01 | 330 | 61.5 | 1310 | 113.935 | 34.0 | 80.2 |   |   |   |   |   | 28.84 | 3 | 51.41 | 0.3 |
| P2-01 | 340 | 61.6 | 1310 | 113.745 | 34.35 | 80.2 |   |   |   |   |   | 28.85 | 3 | 51.42 | -0.1 |
| P2-01 | 350 | 61.4 | 1304 | 113.565 | 33.95 | 80.2 |   |   |   |   |   | 28.84 | 3 | 51.42 | 0.2 |
| P2-01 | 360 | 61.6 | 1302 | 113.39 | 34.35 | 80.1 |   |   |   |   |   | 28.85 | 4 | 51.43 | -0.5 |
| P2-01 | 370 | 61.3 | 1303 | 113.205 | 33.5 | 80.1 |   |   |   |   |   | 28.85 | 4 | 51.43 | -0.6 |
| P2-01 | 380 | 61.9 | 1305 | 113.02 | 34.45 | 80.1 |   |   |   |   |   | 28.85 | 3 | 51.41 | 0.3 |
| P2-01 | 390 | 61.7 | 1312 | 112.83 | 34.5 | 80.1 |   |   |   |   |   | 28.84 | 4 | 51.43 | -0.7 |
| P2-01 | 400 | 61.4 | 1302 | 112.64 | 34.65 | 80.1 |   |   |   |   |   | 28.84 | 3 | 51.42 | 0.0 |
| P2-01 | 410 | 61.4 | 1310 | 112.46 | 34.85 | 80.2 |   |   |   |   |   | 28.85 | 3 | 51.41 | 0.5 |
| P2-01 | 420 | 61.7 | 1306 | 112.275 | 33.85 | 80.2 |   |   |   |   |   | 28.85 | 3 | 51.41 | 0.3 |
| P2-01 | 430 | 61.9 | 1310 | 112.09 | 34.85 | 80.1 |   |   |   |   |   | 28.84 | 3 | 51.43 | -0.3 |
| P2-01 | 440 | 62.1 | 1314 | 111.91 | 34.9 | 80.0 |   |   |   |   |   | 28.85 | 3 | 51.41 | 0.4 |
| P2-01 | 450 | 62.2 | 1317 | 111.72 | 34.7 | 79.8 |   |   |   |   |   | 28.84 | 4 | 51.44 | -0.9 |
| P2-01 | 460 | 62.4 | 1313 | 111.53 | 34.95 | 79.8 |   |   |   |   |   | 28.85 | 3 | 51.42 | -0.1 |
| P2-01 | 470 | 62.6 | 1312 | 111.345 | 34.8 | 79.8 |   |   |   |   |   | 28.84 | 3 | 51.42 | -0.2 |
| P2-01 | 480 | 62.4 | 1312 | 111.16 | 35.15 | 79.7 |   |   |   |   |   | 28.85 | 4 | 51.43 | -0.5 |
| P2-01 | 490 | 62.0 | 1314 | 110.975 | 34.55 | 79.7 |   |   |   |   |   | 28.84 | 4 | 51.43 | -0.5 |
| P2-01 | 500 | 62.5 | 1313 | 110.785 | 35.1 | 79.7 |   |   |   |   |   | 28.84 | 3 | 51.42 | -0.0 |
| P2-01 | 510 | 63.0 | 1316 | 110.595 | 35.3 | 79.8 |   |   |   |   |   | 28.85 | 2 | 51.41 | 0.6 |
| P2-01 | 520 | 62.4 | 1317 | 110.41 | 34.7 | 79.9 |   |   |   |   |   | 28.85 | 4 | 51.43 | -0.9 |
| P2-01 | 530 | 62.9 | 1314 | 110.22 | 34.25 | 79.8 |   |   |   |   |   | 28.84 | 3 | 51.42 | 0.0 |
| P2-01 | 540 | 62.3 | 1319 | 110.03 | 35.45 | 79.7 |   |   |   |   |   | 28.85 | 3 | 51.42 | -0.1 |
| P2-01 | 550 | 62.5 | 1312 | 109.845 | 34.95 | 79.7 |   |   |   |   |   | 28.84 | 3 | 51.42 | -0.2 |
| P2-01 | 560 | 62.1 | 1310 | 109.655 | 35.2 | 79.7 |   |   |   |   |   | 28.85 | 3 | 51.43 | -0.3 |
| P2-01 | 570 | 62.3 | 1319 | 109.475 | 34.95 | 79.7 |   |   |   |   |   | 28.84 | 3 | 51.42 | -0.1 |
| P2-01 | 580 | 62.6 | 1312 | 109.285 | 34.75 | 79.7 |   |   |   |   |   | 28.84 | 4 | 51.43 | -0.8 |

… (6,112 more rows and more columns in the original file)

## Fuel\_certificates\_TC-26-3318\_TC-26-4102.pdf

[Open the file](inputs/Fuel_certificates_TC-26-3318_TC-26-4102.pdf) · PDF, 5 KB

```
--- page 1 of 2 ---
Tri-County Petroleum Laboratory. This certificate may not be reproduced except in full.
Page 1
Tri-County Petroleum Laboratory
Pittston, PA    Certificate of Analysis
Certificate
TC-26-3318
Customer
Roaring Brook Coach Works, Inc., Scranton, PA
Customer reference
RB-26-071 Phase 1. Tote 4416, ULSD No. 2
Sample
Day tank, Cell 2, 1 qt, drawn May 11, 2026
Received / reported
May 12, 2026 / May 15, 2026
Test
Method
Result
Unit
Density at 15 C
ASTM D4052
853.9
kg/m3
Density at 60 F
calculated
7.124
lb/US gal
API gravity at 60 F
ASTM D4052
34.1
deg API
Heat of combustion, gross
ASTM D240
19,371
Btu/lb
Heat of combustion, net
ASTM D240
18,176
Btu/lb
FAME (biodiesel) content
ASTM D7371
10.2
% vol
Cetane number
ASTM D613
50.3
Kinematic viscosity at 40 C
ASTM D445
2.84
mm2/s
Sulfur
ASTM D5453
6.4
mg/kg
Flash point
ASTM D93
71
C
Results relate only to the sample as received. Net heat of combustion is calculated from the gross value and measured
hydrogen content.
Released by: Laboratory Manager

--- page 2 of 2 ---
Tri-County Petroleum Laboratory. This certificate may not be reproduced except in full.
Page 2
Tri-County Petroleum Laboratory
Pittston, PA    Certificate of Analysis
Certificate
TC-26-4102
Customer
Roaring Brook Coach Works, Inc., Scranton, PA
Customer reference
RB-26-071 Phase 2. Tote 4502, ULSD No. 2
Sample
Day tank, Cell 2, 1 qt, drawn June 15, 2026
Received / reported
June 16, 2026 / June 19, 2026
Test
Method
Result
Unit
Density at 15 C
ASTM D4052
847.5
kg/m3
Density at 60 F
calculated
7.071
lb/US gal
API gravity at 60 F
ASTM D4052
35.3
deg API
Heat of combustion, gross
ASTM D240
19,654
Btu/lb
Heat of combustion, net
ASTM D240
18,452
Btu/lb
FAME (biodiesel) content
ASTM D7371
0.3
% vol
Cetane number
ASTM D613
47.9
Kinematic viscosity at 40 C
ASTM D445
2.61
mm2/s
Sulfur
ASTM D5453
7.1
mg/kg
Flash point
ASTM D93
64
C
Results relate only to the sample as received. Net heat of combustion is calculated from the gross value and measured
hydrogen content.
Released by: Laboratory Manager
```

## MRL-2026-014\_Exhibit\_C.pdf

[Open the file](inputs/MRL-2026-014_Exhibit_C.pdf) · PDF, 6 KB

```
--- page 1 of 2 ---
Agreement MRL-2026-014, Exhibit C
Page 1
EXHIBIT C
PERFORMANCE GUARANTEES AND ACCEPTANCE TEST
to Agreement MRL-2026-014 dated March 19, 2026, between Moosic Ridge Lines, Scranton, PA ("Customer")
and Corvane Thermal Systems, Erie, PA ("Supplier"), with Roaring Brook Coach Works, Inc., Scranton, PA
as installer and test house ("Test House").
1. Purpose
Supplier's e-Rooftop 48V system replaces the engine belt-driven air conditioning on Customer's 45-foot
coaches. This Exhibit sets out what the Supplier guarantees and how the Test House decides whether the
guarantees have been met.
2. Test coach and phases
One coach, unit 2217, is tested twice on the Test House chassis dynamometer. Phase 1 is the coach as received
with its belt-drive air conditioning, serviced and charged to specification. Phase 2 is the same coach after
conversion. Road-load setting, inertia, tires, lubricants and driver aid traces are the same in both phases.
3. Operating modes
Table 1. Mode
Description
Weight
Idle
Standing, transmission in neutral, 700 rpm
20%
Urban
Stop-and-go trace, average about 10 mph
15%
Suburban
Arterial trace with stops, average about 28 mph
25%
Highway
Steady 62 mph
40%
4. Ambient conditions
Table 2. Condition
Cell temperature
Interior load
Weight
A
95 F
Load bank holds return air at 80 F and 51.5% RH. Cooling system
runs at full output
15%
B
80 F
Fixed load, about 52,000 Btu/h
50%
C
65 F
Fixed load, about 26,000 Btu/h
35%
The weight of a mode and condition together is the product of the two weights. Air to the engine intake and
radiator is held at 77 F in every run, so a single set of A/C-off runs per mode serves as the reference for all three
conditions.
Each mode is run three times with the air conditioning off and three times at each condition with it on. Each run
is logged for 20 minutes after conditioning.
5. Guarantees
5.1 Air-conditioning fuel. The weighted fuel used for air conditioning in Phase 2 shall be at least 40 percent
less than in Phase 1. Fuel used for air conditioning is the fuel rate with the system on less the fuel rate with the
system off, in the same mode and the same phase. The Phase 2 rate for each mode and condition is first adjusted
in direct proportion so that it corresponds to the net cooling delivered in Phase 1 in that mode and condition. The
reduction is one minus the ratio of the two weighted sums.

--- page 2 of 2 ---
Agreement MRL-2026-014, Exhibit C
Page 2
5.2 Net cooling capacity. At Condition A, Phase 2 net cooling capacity shall be at least 95 percent of Phase 1
net cooling capacity in each of the four modes.
5.3 Annual fuel. Conversion shall reduce the fuel burned by Customer's coaches by an average of at least 400
US gallons per coach per year. The average is taken over the coaches on Customer's roster that have not yet
been converted at the date of the test, using the fuel rates measured in the test and Customer's engine hours for
the twelve months ended June 30, 2026.
6. Measurement
6.1 Fuel is measured by the weight of fuel drawn from the day tank. The engine controller fuel rate is recorded
for monitoring only. A sample of the fuel used in each phase is sent to an independent laboratory.
6.2 Net cooling is the total (sensible and latent) heat removed from the air between return and supply, with
evaporator blower heat deducted. It is measured on the air side. Evaporator condensate is collected and weighed
for each run.
6.3 Fuel volumes are stated in US gallons at 60 F.
7. Determination
7.1 The Test House shall reduce the test data so that the two phases are compared on a like basis. It shall state
each adjustment it makes and the reason for it.
7.2 The Test House shall report the result against each guarantee as met or not met, and shall state the
uncertainty of its results. A guarantee is judged on the best estimate.
7.3 The Test House's determination is binding on Customer and Supplier.
8. Conversion option
8.1 Customer may order conversion of any of its remaining 35 coaches, in any number, by written notice to
Supplier on or before July 31, 2026. The notice shall list the coaches by unit number.
8.2 If any guarantee is reported as not met, Customer keeps the option and the parties shall agree a price
adjustment under Section 11 of the Agreement.
For Customer
For Supplier
For Test House
Kathleen Brown
Director of Maintenance
March 19, 2026
Jeremy Wood
Field Applications Manager
March 19, 2026
Adaeze Lucas
Vice President, Engineering
March 23, 2026
```

## MRL\_roster\_and\_engine\_hours\_FY26.xlsx

[Open the file](inputs/MRL_roster_and_engine_hours_FY26.xlsx) · Excel workbook, 17 KB

**Sheet: Roster**

| Moosic Ridge Lines - 45-ft coach roster, 1 July 2026 |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Unit | Garage | Model year | Engine / transmission | Assignment | Odometer, mi | Planned retirement | A/C |
| 2201 | Scranton | 2018 | Cummins X12 / Allison B500 | New York line | 1089480 | 2032 | Belt drive |
| 2202 | Scranton | 2018 | Cummins X12 / Allison B500 | New York line | 1147170 | 2031 | Belt drive |
| 2203 | Scranton | 2018 | Cummins X12 / Allison B500 | New York line | 1141290 | 2032 | Belt drive |
| 2204 | Scranton | 2013 | Cummins ISX12 / Allison B500 | New York line | 1692720 | 10/2026 | Belt drive |
| 2205 | Scranton | 2018 | Cummins X12 / Allison B500 | New York line | 1075030 | 2032 | Belt drive |
| 2207 | Scranton | 2018 | Cummins X12 / Allison B500 | New York line | 1065040 | 2031 | Belt drive |
| 2208 | Scranton | 2018 | Cummins X12 / Allison B500 | New York line | 1112790 | 2032 | Belt drive |
| 2209 | Scranton | 2018 | Cummins X12 / Allison B500 | New York line | 1085560 | 2031 | Belt drive |
| 2210 | Scranton | 2018 | Cummins X12 / Allison B500 | Philadelphia line | 1024210 | 2032 | Belt drive |
| 2211 | Scranton | 2018 | Cummins X12 / Allison B500 | Philadelphia line | 921010 | 2031 | Belt drive |
| 2212 | Scranton | 2013 | Cummins ISX12 / Allison B500 | Philadelphia line | 1678470 | 12/2026 | Belt drive |
| 2214 | Scranton | 2018 | Cummins X12 / Allison B500 | Philadelphia line | 990660 | 2031 | Belt drive |
| 2215 | Scranton | 2016 | Cummins X12 / Allison B500 | Protection / spare | 420640 | 2029 | Belt drive |
| 2216 | Scranton | 2016 | Cummins X12 / Allison B500 | Protection / spare | 407260 | 2029 | Belt drive |
| 2217 | Scranton | 2018 | Cummins X12 / Allison B500 | New York line | 1071500 | 2032 | Electric A/C fitted June 2026, Roaring Brook |
| 2218 | Hazleton | 2018 | Cummins X12 / Allison B500 | I-81 / I-78 express | 1030230 | 2032 | Belt drive |
| 2219 | Hazleton | 2018 | Cummins X12 / Allison B500 | I-81 / I-78 express | 1044850 | 2032 | Belt drive |
| 2220 | Hazleton | 2018 | Cummins X12 / Allison B500 | I-81 / I-78 express | 1003300 | 2032 | Belt drive |
| 2221 | Hazleton | 2018 | Cummins X12 / Allison B500 | I-81 / I-78 express | 1005310 | 2032 | Belt drive |
| 2222 | Hazleton | 2018 | Cummins X12 / Allison B500 | I-81 / I-78 express | 1039240 | 2032 | Belt drive |
| 2223 | Hazleton | 2017 | Cummins X12 / Allison B500 | Local and college | 476800 | 2030 | Belt drive |
| 2224 | Hazleton | 2017 | Cummins X12 / Allison B500 | Local and college | 464070 | 2030 | Belt drive |
| 2226 | Hazleton | 2017 | Cummins X12 / Allison B500 | Local and college | 501800 | 2030 | Belt drive |
| 2227 | Hazleton | 2017 | Cummins X12 / Allison B500 | Local and college | 480740 | 2030 | Belt drive |
| 2228 | Hazleton | 2017 | Cummins X12 / Allison B500 | Local and college | 456050 | 2030 | Belt drive |
| 2229 | Hazleton | 2017 | Cummins X12 / Allison B500 | Local and college | 477910 | 2030 | Belt drive |
| 2230 | Hazleton | 2017 | Cummins X12 / Allison B500 | Local and college | 484760 | 2030 | Belt drive |
| 2232 | Mount Pocono | 2017 | Cummins X12 / Allison B500 | Resort shuttle | 370900 | 2030 | Belt drive |
| 2233 | Mount Pocono | 2017 | Cummins X12 / Allison B500 | Resort shuttle | 366240 | 2030 | Belt drive |
| 2234 | Mount Pocono | 2017 | Cummins X12 / Allison B500 | Resort shuttle | 390070 | 2030 | Belt drive |
| 2235 | Mount Pocono | 2017 | Cummins X12 / Allison B500 | Resort shuttle | 403470 | 2030 | Belt drive |
| 2236 | Mount Pocono | 2017 | Cummins X12 / Allison B500 | Resort shuttle | 385860 | 2030 | Belt drive |
| 2237 | Mount Pocono | 2017 | Cummins X12 / Allison B500 | Resort shuttle | 377910 | 2030 | Belt drive |
| 2239 | Mount Pocono | 2017 | Cummins X12 / Allison B500 | Resort shuttle | 395490 | 2030 | Belt drive |
| 2241 | Mount Pocono | 2017 | Cummins X12 / Allison B500 | Resort shuttle | 400670 | 2030 | Belt drive |
| 2243 | Mount Pocono | 2017 | Cummins X12 / Allison B500 | Resort shuttle | 384820 | 2030 | Belt drive |

**Sheet: Engine hours**

| Engine hours by operating mode and outside temperature, 1 July 2025 to 30 June 2026 |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Unit | Garage | Mode | Below 60 F | 60-65 F | 65-70 F | 70-75 F | 75-80 F | 80-85 F | 85-90 F | 90-95 F | 95-100 F |
| 2201 | Scranton | IDLE | 345.2 | 63.4 | 66.1 | 54 | 45.4 | 27.2 | 13.8 | 5.1 | 0.6 |
| 2201 | Scranton | URBAN | 238.4 | 37.6 | 42.6 | 41.9 | 29.1 | 18.8 | 9.8 | 3.5 | 0.4 |
| 2201 | Scranton | SUBURBAN | 239.7 | 41.3 | 48.4 | 46.4 | 33.7 | 20.4 | 10.3 | 3.9 | 0.4 |
| 2201 | Scranton | HIGHWAY | 1097.9 | 196.9 | 224.9 | 194.6 | 146.9 | 91.1 | 50.2 | 17 | 1.9 |
| 2202 | Scranton | IDLE | 311.8 | 58 | 59.8 | 55.4 | 41.6 | 26.1 | 14.6 | 5.2 | 0.6 |
| 2202 | Scranton | URBAN | 221.7 | 38.9 | 42.5 | 38.4 | 31.1 | 16.8 | 9.5 | 3.4 | 0.4 |
| 2202 | Scranton | SUBURBAN | 249.6 | 47.9 | 52.1 | 43.4 | 35.3 | 21.5 | 10.9 | 4 | 0.5 |
| 2202 | Scranton | HIGHWAY | 1105.5 | 210.5 | 213.8 | 200.2 | 143.8 | 87.8 | 46.2 | 18.8 | 2.1 |
| 2203 | Scranton | IDLE | 317.9 | 57.4 | 60.1 | 56.9 | 41.2 | 25.7 | 13.7 | 5.2 | 0.6 |
| 2203 | Scranton | URBAN | 193.8 | 35.6 | 37.1 | 36.7 | 27.8 | 17.2 | 8.8 | 3.3 | 0.4 |
| 2203 | Scranton | SUBURBAN | 205.5 | 39.2 | 45 | 39.6 | 30.4 | 19.1 | 9.2 | 3.4 | 0.5 |
| 2203 | Scranton | HIGHWAY | 1018.5 | 197 | 216.9 | 203.3 | 144.6 | 97.3 | 50.2 | 17.7 | 2.3 |
| 2204 | Scranton | IDLE | 320.1 | 50.5 | 63.2 | 58.5 | 42 | 25.1 | 13.4 | 4.9 | 0.6 |
| 2204 | Scranton | URBAN | 263.1 | 40.4 | 41.9 | 42.2 | 30.3 | 17.9 | 9.6 | 3.7 | 0.4 |
| 2204 | Scranton | SUBURBAN | 258.3 | 38.2 | 41.4 | 38.7 | 30.4 | 19.2 | 9.7 | 3.5 | 0.4 |
| 2204 | Scranton | HIGHWAY | 1069.4 | 186.1 | 190.2 | 167 | 130.8 | 79.6 | 42.9 | 16.5 | 1.8 |
| 2205 | Scranton | IDLE | 316.8 | 59.3 | 70.5 | 53.2 | 45.1 | 28.2 | 14.8 | 5.2 | 0.7 |
| 2205 | Scranton | URBAN | 213.9 | 40.3 | 43.6 | 42.1 | 32.2 | 19.6 | 9.8 | 3.8 | 0.4 |
| 2205 | Scranton | SUBURBAN | 203.9 | 39.5 | 40.5 | 39.4 | 28.4 | 17.8 | 9.3 | 3.6 | 0.4 |
| 2205 | Scranton | HIGHWAY | 1188.7 | 207.5 | 213.3 | 199.6 | 160.1 | 99.2 | 53 | 18.8 | 2.2 |
| 2207 | Scranton | IDLE | 347 | 53.2 | 59.6 | 51.8 | 41.5 | 27.8 | 14 | 4.7 | 0.5 |
| 2207 | Scranton | URBAN | 211.2 | 35 | 38.7 | 36.3 | 27.5 | 16.4 | 8.3 | 3.2 | 0.4 |
| 2207 | Scranton | SUBURBAN | 240.1 | 36 | 44.2 | 39.5 | 27.6 | 18.8 | 9 | 3.5 | 0.4 |
| 2207 | Scranton | HIGHWAY | 1179.6 | 176.6 | 209.4 | 182.3 | 137 | 90 | 45.5 | 15.4 | 1.9 |
| 2208 | Scranton | IDLE | 311 | 54.9 | 56.9 | 52.8 | 39.1 | 23.6 | 13.2 | 5 | 0.5 |
| 2208 | Scranton | URBAN | 235.4 | 41.5 | 46.6 | 41.8 | 29.2 | 19.4 | 10.9 | 3.9 | 0.4 |
| 2208 | Scranton | SUBURBAN | 234.2 | 43.9 | 45.2 | 40.8 | 32.7 | 19.2 | 9.4 | 4 | 0.5 |
| 2208 | Scranton | HIGHWAY | 1042.3 | 194.3 | 200.4 | 193.7 | 139.2 | 90.5 | 46.4 | 16.5 | 2 |
| 2209 | Scranton | IDLE | 280.5 | 49.8 | 57 | 52.3 | 39.1 | 25.3 | 12.8 | 4.6 | 0.5 |
| 2209 | Scranton | URBAN | 230.5 | 42.7 | 45.7 | 41.1 | 32.8 | 19.6 | 10.1 | 3.8 | 0.4 |
| 2209 | Scranton | SUBURBAN | 240.2 | 40.3 | 44.5 | 42.7 | 32.4 | 19.5 | 9.9 | 3.7 | 0.4 |
| 2209 | Scranton | HIGHWAY | 1176.4 | 202.5 | 224.6 | 195.5 | 150.9 | 94.3 | 49.6 | 18.6 | 2.1 |
| 2210 | Scranton | IDLE | 292.5 | 51.8 | 54.5 | 54.1 | 40.9 | 23.8 | 12.9 | 4.3 | 0.6 |
| 2210 | Scranton | URBAN | 238.2 | 39.1 | 42.4 | 39.2 | 30.7 | 18.3 | 9.5 | 3.5 | 0.4 |
| 2210 | Scranton | SUBURBAN | 303.5 | 50 | 60.1 | 54.4 | 40.2 | 24.6 | 13.1 | 4.7 | 0.5 |
| 2210 | Scranton | HIGHWAY | 1073.3 | 169.2 | 197.5 | 179 | 133.7 | 87.3 | 43.6 | 16.6 | 1.9 |
| 2211 | Scranton | IDLE | 275.4 | 45 | 47.2 | 45.5 | 33 | 20.8 | 10.5 | 3.8 | 0.5 |
| 2211 | Scranton | URBAN | 201.9 | 31 | 35.9 | 33 | 23.2 | 16 | 8.1 | 2.7 | 0.3 |
| 2211 | Scranton | SUBURBAN | 308 | 49.4 | 54.8 | 50.1 | 35.8 | 23.1 | 11.5 | 4.4 | 0.5 |
| 2211 | Scranton | HIGHWAY | 915.6 | 151.8 | 181.6 | 147.3 | 119.5 | 71.1 | 37.7 | 14.1 | 1.6 |
| 2212 | Scranton | IDLE | 294.6 | 57.6 | 59.7 | 57.4 | 40.6 | 25.1 | 13.7 | 5 | 0.6 |
| 2212 | Scranton | URBAN | 213.7 | 37.8 | 43.3 | 37.5 | 28.1 | 18.8 | 9.4 | 3.2 | 0.4 |
| 2212 | Scranton | SUBURBAN | 279.1 | 56.9 | 60.1 | 50.7 | 41.7 | 24.7 | 13.2 | 4.6 | 0.6 |
| 2212 | Scranton | HIGHWAY | 925.2 | 157.2 | 174.6 | 172.2 | 128.6 | 78.1 | 39.9 | 15.2 | 1.7 |
| 2214 | Scranton | IDLE | 310.7 | 50.9 | 59.3 | 55 | 39.2 | 23.8 | 13.5 | 5.1 | 0.5 |
| 2214 | Scranton | URBAN | 196.7 | 39 | 38 | 36.7 | 27.9 | 17 | 9.5 | 3.5 | 0.4 |
| 2214 | Scranton | SUBURBAN | 267.7 | 47.7 | 54.1 | 48 | 37.3 | 22.8 | 12.6 | 4.5 | 0.5 |
| 2214 | Scranton | HIGHWAY | 909.6 | 164.2 | 195.9 | 169.8 | 131.6 | 82 | 40.7 | 15 | 1.8 |
| 2215 | Scranton | IDLE | 262.9 | 45.2 | 49.2 | 47.9 | 36.3 | 21.4 | 12.1 | 4.2 | 0.5 |
| 2215 | Scranton | URBAN | 136.3 | 24.2 | 27.9 | 22.7 | 19.3 | 11.6 | 5.9 | 2.2 | 0.3 |
| 2215 | Scranton | SUBURBAN | 186.5 | 31.2 | 33.6 | 29.9 | 22.3 | 14.9 | 8.2 | 2.9 | 0.3 |
| 2215 | Scranton | HIGHWAY | 208.8 | 35.7 | 42.1 | 35.1 | 27.2 | 16.5 | 9.2 | 3.5 | 0.4 |
| 2216 | Scranton | IDLE | 325.3 | 49 | 51.2 | 52 | 39.6 | 23.3 | 12.8 | 4.6 | 0.5 |
| 2216 | Scranton | URBAN | 178.5 | 27.5 | 32.1 | 28.8 | 21.8 | 14.2 | 6.9 | 2.5 | 0.3 |
| 2216 | Scranton | SUBURBAN | 190.1 | 30.5 | 37.2 | 32.2 | 24.5 | 16.3 | 8.3 | 3 | 0.3 |
| 2216 | Scranton | HIGHWAY | 220.4 | 35 | 40.4 | 34.8 | 25.7 | 18.2 | 8.8 | 3.4 | 0.4 |
| 2217 | Scranton | IDLE | 281.3 | 44.4 | 45.8 | 42.5 | 32.3 | 19.7 | 10.5 | 3.5 | 0.3 |
| 2217 | Scranton | URBAN | 200 | 29.8 | 32.6 | 29.4 | 24.1 | 12.7 | 6.8 | 2.3 | 0.2 |

… (86 more rows in the original file)

**Sheet: Notes**

- Source: engine controller hour data from the coach telematics units, all hours with engine running.
- Hours are sorted to the four operating modes in Exhibit C by average speed over each trip segment.
- Outside temperature is the hourly reading at Wilkes-Barre/Scranton International (AVP), matched by clock hour.
- Unit 2217 went to Roaring Brook on 8 May 2026. Its hours stop there.
- Assignments are fixed at the September pick. No changes are planned for the coming year.
- Prepared by D. Arnold, Moosic Ridge Lines, 7 July 2026.

## QF-118\_instrument\_calibration\_RB-26-071.pdf

[Open the file](inputs/QF-118_instrument_calibration_RB-26-071.pdf) · PDF, 4 KB

```
Form QF-118 rev. 6
Page 1
Instrument list and calibration status
Roaring Brook Coach Works, Inc.   Chassis Dyno Cell 2   Job RB-26-071, coach 2217   Form QF-118 rev. 6
Tag
Instrument
Position
In use
Calibrated
Check points: reading less
reference
Limit
Result
WS-11
Platform scale, 300
lb x 0.005
Day tank
Ph 1, Ph
2
Feb 24,
2026
25 lb: 0.000; 100 lb: +0.005;
200 lb: +0.010
+/-0.02 lb
Pass
WS-15
Bench scale, 30 lb
x 0.01
Condensate
bucket
Ph 1, Ph
2
Feb 24,
2026
2 lb: 0.00; 10 lb: 0.00; 20 lb:
+0.01
+/-0.02 lb
Pass
FN-03
Nozzle station, 5 in.
bank
Supply duct
Ph 1, Ph
2
Jan 20,
2026
1,200 cfm: +0.4%; 2,000:
+0.2%; 2,900: -0.3%
+/-1.5%
Pass
RT-21
RTD, Pt100
Return air dry
bulb
Ph 1, Ph
2
Apr 7, 2026
40 F: +0.1; 70 F: 0.0; 100 F:
0.0
+/-0.3 F
Pass
RT-22
RTD, Pt100
Supply air dry
bulb
Ph 1, Ph
2
Apr 7, 2026
40 F: 0.0; 70 F: +0.1; 100 F:
+0.1
+/-0.3 F
Pass
RH-02
Capacitive RH
probe
Return air
Ph 1, Ph
2
Apr 8, 2026
11.3%: +0.1; 32.8%: +0.2;
57.6%: -0.2
+/-3.5
%RH
Pass
RH-04
Capacitive RH
probe
Supply air
Ph 1
Apr 8, 2026
11.3%: 0.0; 32.8%: +0.2;
57.6%: +0.3
+/-3.5
%RH
Pass
RH-09
Capacitive RH
probe
Supply air
Ph 2
Apr 8, 2026
11.3%: -0.2; 32.8%: -1.3;
57.6%: -3.1
+/-3.5
%RH
Pass
BP-01
Barometer
Cell wall
Ph 1, Ph
2
Jan 20,
2026
28.00 inHg: 0.00; 29.50
inHg: +0.01
+/-0.03
inHg
Pass
SH-07
Shunt, 500 A / 50
mV
48 V pack
Ph 2
May 28,
2026
-100 A: 0.1; 0 A: 0.0; +100
A: 0.1; +250 A: 0.3
+/-1.0 A
Pass
SH-08
Shunt, 500 A / 50
mV
48 V
generator
Ph 2
May 28,
2026
0 A: 0; +100 A: 0; +250 A:
+1
+/-1.0 A
Pass
TC-31 to
36
Type T
thermocouples
Cell air
Ph 1, Ph
2
Apr 7, 2026
70 F: +0.3 max; 100 F: +0.4
max
+/-1.0 F
Pass
RH probes are checked in house over saturated salts (lithium chloride 11.3%, magnesium chloride 32.8%, sodium bromide
57.6% at 77 F).
Change record: June 12, 2026, RH-04 removed from supply duct, connector damaged during strip-out of belt-drive system.
RH-09 fitted from stock. Same position and mount.
Next calibration of all items due 12 months from date shown. Checked by P. Hicks, June 30, 2026.
```

## RB-26-071\_run\_sheets.xlsx

[Open the file](inputs/RB-26-071_run_sheets.xlsx) · Excel workbook, 16 KB

**Sheet: Phase 1 runs**

| Roaring Brook Coach Works - Chassis Dyno Cell 2 - Job RB-26-071 - Coach 2217 - Phase 1 (belt-drive A/C as received) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 20 min logged per run. 30 min conditioning before the first run of each set of three and before the first run of the day. Condensate bucket swapped at start and end of logged period. |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Start | Mode | Condition | A/C | Repeat | Operator | Cell temp set, F | Condensate bucket gross, lb | Bucket tare, lb | Remarks |
| P1-01 | 2026-05-11 | 07:46 | HIGHWAY | - | OFF | 1 | M. Powell | 80 |   |   |   |
| P1-02 | 2026-05-11 | 08:10 | HIGHWAY | - | OFF | 2 | M. Powell | 80 |   |   |   |
| P1-03 | 2026-05-11 | 08:34 | HIGHWAY | - | OFF | 3 | M. Powell | 80 |   |   |   |
| P1-04 | 2026-05-11 | 09:29 | HIGHWAY | A | ON | 1 | M. Powell | 95 | 11.6 | 2.36 |   |
| P1-05 | 2026-05-11 | 09:55 | HIGHWAY | A | ON | 2 | M. Powell | 95 | 11.52 | 2.36 |   |
| P1-06 | 2026-05-12 | 07:14 | HIGHWAY | A | ON | 3 | M. Powell | 95 | 11.71 | 2.36 |   |
| P1-07 | 2026-05-12 | 08:13 | IDLE | - | OFF | 1 | M. Powell | 80 |   |   |   |
| P1-08 | 2026-05-12 | 08:40 | IDLE | - | OFF | 2 | M. Powell | 80 |   |   |   |
| P1-09 | 2026-05-12 | 09:08 | IDLE | - | OFF | 3 | M. Powell | 80 |   |   |   |
| P1-10 | 2026-05-12 | 10:14 | IDLE | A | ON | 1 | M. Powell | 95 | 7.19 | 2.36 |   |
| P1-11 | 2026-05-13 | 07:32 | IDLE | A | ON | 2 | P. Hicks | 95 | 7.23 | 2.36 |   |
| P1-12 | 2026-05-13 | 07:57 | IDLE | A | ON | 3 | P. Hicks | 95 | 7.22 | 2.36 |   |
| P1-13 | 2026-05-13 | 08:52 | URBAN | - | OFF | 1 | P. Hicks | 80 |   |   |   |
| P1-14 | 2026-05-13 | 09:17 | URBAN | - | OFF | 2 | P. Hicks | 80 |   |   |   |
| P1-15 | 2026-05-13 | 09:42 | URBAN | - | OFF | 3 | P. Hicks | 80 |   |   |   |
| P1-16 | 2026-05-14 | 08:09 | URBAN | A | ON | 1 | M. Powell | 95 | 8.64 | 2.36 |   |
| P1-17 | 2026-05-14 | 09:03 | URBAN | A | ON | 2 | M. Powell | 95 |   |   | VOID - cell door interlock tripped at 7 min. Run stopped, repeated as next line. |
| P1-17R | 2026-05-14 | 09:28 | URBAN | A | ON | 2 | M. Powell | 95 | 8.65 | 2.36 |   |
| P1-18 | 2026-05-14 | 09:52 | URBAN | A | ON | 3 | M. Powell | 95 | 8.56 | 2.36 |   |
| P1-19 | 2026-05-14 | 10:56 | SUBURBAN | - | OFF | 1 | M. Powell | 80 |   |   |   |
| P1-20 | 2026-05-15 | 07:39 | SUBURBAN | - | OFF | 2 | P. Hicks | 80 |   |   |   |
| P1-21 | 2026-05-15 | 08:06 | SUBURBAN | - | OFF | 3 | P. Hicks | 80 |   |   |   |
| P1-22 | 2026-05-15 | 09:05 | SUBURBAN | A | ON | 1 | P. Hicks | 95 | 10.09 | 2.36 |   |
| P1-23 | 2026-05-15 | 09:32 | SUBURBAN | A | ON | 2 | P. Hicks | 95 | 10.27 | 2.36 |   |
| P1-24 | 2026-05-15 | 09:57 | SUBURBAN | A | ON | 3 | P. Hicks | 95 | 10.14 | 2.36 |   |
| P1-25 | 2026-05-18 | 08:23 | SUBURBAN | B | ON | 1 | M. Powell | 80 | 6.51 | 2.36 |   |
| P1-26 | 2026-05-18 | 08:49 | SUBURBAN | B | ON | 2 | M. Powell | 80 | 6.59 | 2.36 |   |
| P1-27 | 2026-05-18 | 09:13 | SUBURBAN | B | ON | 3 | M. Powell | 80 | 6.59 | 2.36 |   |
| P1-28 | 2026-05-18 | 10:14 | URBAN | B | ON | 1 | M. Powell | 80 | 6.59 | 2.36 |   |
| P1-29 | 2026-05-18 | 10:40 | URBAN | B | ON | 2 | M. Powell | 80 | 6.54 | 2.36 |   |
| P1-30 | 2026-05-19 | 07:40 | URBAN | B | ON | 3 | M. Powell | 80 | 6.67 | 2.36 |   |
| P1-31 | 2026-05-19 | 08:39 | IDLE | B | ON | 1 | M. Powell | 80 | 6.51 | 2.36 |   |
| P1-32 | 2026-05-19 | 09:05 | IDLE | B | ON | 2 | M. Powell | 80 | 6.48 | 2.36 |   |
| P1-33 | 2026-05-19 | 09:29 | IDLE | B | ON | 3 | M. Powell | 80 | 6.45 | 2.36 |   |
| P1-34 | 2026-05-19 | 10:26 | HIGHWAY | B | ON | 1 | M. Powell | 80 | 6.55 | 2.36 | Day tank topped off from drum during run, approx. 10 min in. Scale re-settled, run continued. |
| P1-35 | 2026-05-20 | 07:29 | HIGHWAY | B | ON | 2 | P. Hicks | 80 | 6.61 | 2.36 |   |
| P1-36 | 2026-05-20 | 07:53 | HIGHWAY | B | ON | 3 | P. Hicks | 80 | 6.52 | 2.36 |   |
| P1-37 | 2026-05-20 | 08:52 | HIGHWAY | C | ON | 1 | P. Hicks | 65 | 3.67 | 2.36 |   |
| P1-38 | 2026-05-20 | 09:19 | HIGHWAY | C | ON | 2 | P. Hicks | 65 | 3.66 | 2.36 |   |
| P1-39 | 2026-05-20 | 09:47 | HIGHWAY | C | ON | 3 | P. Hicks | 65 | 3.66 | 2.36 |   |
| P1-40 | 2026-05-21 | 08:22 | SUBURBAN | C | ON | 1 | M. Powell | 65 | 3.68 | 2.36 |   |
| P1-41 | 2026-05-21 | 08:46 | SUBURBAN | C | ON | 2 | M. Powell | 65 | 3.69 | 2.36 |   |
| P1-42 | 2026-05-21 | 09:13 | SUBURBAN | C | ON | 3 | M. Powell | 65 | 3.68 | 2.36 |   |
| P1-43 | 2026-05-21 | 10:16 | URBAN | C | ON | 1 | M. Powell | 65 | 3.64 | 2.36 |   |
| P1-44 | 2026-05-21 | 10:40 | URBAN | C | ON | 2 | M. Powell | 65 | 3.68 | 2.36 |   |
| P1-45 | 2026-05-22 | 07:24 | URBAN | C | ON | 3 | P. Hicks | 65 | 3.64 | 2.36 |   |
| P1-46 | 2026-05-22 | 08:29 | IDLE | C | ON | 1 | P. Hicks | 65 | 3.67 | 2.36 |   |
| P1-47 | 2026-05-22 | 08:56 | IDLE | C | ON | 2 | P. Hicks | 65 | 3.68 | 2.36 |   |
| P1-48 | 2026-05-22 | 09:21 | IDLE | C | ON | 3 | P. Hicks | 65 | 3.65 | 2.36 |   |

**Sheet: Phase 2 runs**

| Roaring Brook Coach Works - Chassis Dyno Cell 2 - Job RB-26-071 - Coach 2217 - Phase 2 (Corvane e-Rooftop 48V fitted) |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 20 min logged per run. 30 min conditioning before the first run of each set of three and before the first run of the day. Condensate bucket swapped at start and end of logged period. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Date | Start | Mode | Condition | A/C | Repeat | Operator | Cell temp set, F | Condensate bucket gross, lb | Bucket tare, lb | Pack SOC start, % | Pack SOC end, % | Remarks |
| P2-01 | 2026-06-15 | 07:59 | HIGHWAY | - | OFF | 1 | M. Powell | 80 |   |   | 87.2 | 87.3 |   |
| P2-02 | 2026-06-15 | 08:24 | HIGHWAY | - | OFF | 2 | M. Powell | 80 |   |   | 87.3 | 87.2 |   |
| P2-03 | 2026-06-15 | 08:51 | HIGHWAY | - | OFF | 3 | M. Powell | 80 |   |   | 87.2 | 87.1 |   |
| P2-04 | 2026-06-15 | 09:47 | HIGHWAY | A | ON | 1 | M. Powell | 95 | 10.57 | 2.36 | 89 | 79.5 |   |
| P2-05 | 2026-06-15 | 10:12 | HIGHWAY | A | ON | 2 | M. Powell | 95 | 10.47 | 2.36 | 79.4 | 73.8 |   |
| P2-06 | 2026-06-15 | 10:39 | HIGHWAY | A | ON | 3 | M. Powell | 95 | 10.55 | 2.36 | 73.7 | 73.2 |   |
| P2-07 | 2026-06-16 | 07:57 | IDLE | - | OFF | 1 | M. Powell | 80 |   |   | 85.7 | 85.6 |   |
| P2-08 | 2026-06-16 | 08:24 | IDLE | - | OFF | 2 | M. Powell | 80 |   |   | 85.6 | 85.6 |   |
| P2-09 | 2026-06-16 | 08:52 | IDLE | - | OFF | 3 | M. Powell | 80 |   |   | 85.6 | 85.5 |   |
| P2-10 | 2026-06-16 | 09:49 | IDLE | A | ON | 1 | M. Powell | 95 | 10.07 | 2.36 | 92.7 | 82.2 |   |
| P2-11 | 2026-06-16 | 10:14 | IDLE | A | ON | 2 | M. Powell | 95 | 9.82 | 2.36 | 82.1 | 76.9 |   |
| P2-12 | 2026-06-16 | 10:39 | IDLE | A | ON | 3 | M. Powell | 95 | 9.91 | 2.36 | 76.8 | 76.4 |   |
| P2-13 | 2026-06-17 | 07:59 | URBAN | - | OFF | 1 | P. Hicks | 80 |   |   | 89.3 | 89.3 |   |
| P2-14 | 2026-06-17 | 08:25 | URBAN | - | OFF | 2 | P. Hicks | 80 |   |   | 89.3 | 89.3 |   |
| P2-15 | 2026-06-17 | 08:52 | URBAN | - | OFF | 3 | P. Hicks | 80 |   |   | 89.3 | 89.3 |   |
| P2-16 | 2026-06-17 | 09:57 | URBAN | A | ON | 1 | P. Hicks | 95 | 10.21 | 2.36 | 93.1 | 83.4 |   |
| P2-17 | 2026-06-17 | 10:22 | URBAN | A | ON | 2 | P. Hicks | 95 | 10.2 | 2.36 | 83.3 | 77.6 |   |
| P2-18 | 2026-06-17 | 10:50 | URBAN | A | ON | 3 | P. Hicks | 95 | 10.24 | 2.36 | 77.5 | 76.9 |   |
| P2-19 | 2026-06-18 | 07:51 | HIGHWAY | - | OFF | - | M. Powell | 80 |   |   | 88.6 | 88.6 | 48V gen belt squealing, pulled it. Ran coach without belt while waiting on tensioner from Corvane. Not a matrix run. |
| P2-20 | 2026-06-18 | 08:57 | HIGHWAY | - | OFF | - | M. Powell | 80 |   |   | 86.8 | 86.8 | Gen belt still off. |
| P2-21 | 2026-06-18 | 09:51 | HIGHWAY | - | OFF | - | M. Powell | 80 |   |   | 87.7 | 87.7 | Gen belt still off. |
| P2-22 | 2026-06-18 | 10:47 | SUBURBAN | - | OFF | 1 | M. Powell | 80 |   |   | 89.7 | 89.7 |   |
| P2-23 | 2026-06-18 | 11:11 | SUBURBAN | - | OFF | 2 | M. Powell | 80 |   |   | 89.7 | 89.7 |   |
| P2-24 | 2026-06-18 | 11:36 | SUBURBAN | - | OFF | 3 | M. Powell | 80 |   |   | 89.7 | 89.6 |   |
| P2-25 | 2026-06-19 | 07:46 | SUBURBAN | A | ON | 1 | P. Hicks | 95 | 10.38 | 2.36 | 91.6 | 81.4 |   |
| P2-26 | 2026-06-19 | 08:12 | SUBURBAN | A | ON | 2 | P. Hicks | 95 | 10.43 | 2.36 | 81.3 | 76 |   |
| P2-27 | 2026-06-19 | 08:36 | SUBURBAN | A | ON | 3 | P. Hicks | 95 | 10.41 | 2.36 | 75.9 | 75.5 |   |
| P2-28 | 2026-06-19 | 09:37 | SUBURBAN | B | ON | 1 | P. Hicks | 80 | 6.45 | 2.36 | 89.1 | 82.1 |   |
| P2-29 | 2026-06-19 | 10:03 | SUBURBAN | B | ON | 2 | P. Hicks | 80 | 6.47 | 2.36 | 82 | 77.3 |   |
| P2-30 | 2026-06-19 | 10:31 | SUBURBAN | B | ON | 3 | P. Hicks | 80 | 6.51 | 2.36 | 77.2 | 77.1 |   |
| P2-31 | 2026-06-22 | 08:05 | URBAN | B | ON | 1 | M. Powell | 80 | 6.6 | 2.36 | 92.4 | 84.6 |   |
| P2-32 | 2026-06-22 | 08:29 | URBAN | B | ON | 2 | M. Powell | 80 | 6.54 | 2.36 | 84.5 | 80.4 |   |
| P2-33 | 2026-06-22 | 08:57 | URBAN | B | ON | 3 | M. Powell | 80 | 6.62 | 2.36 | 80.3 | 79.8 |   |
| P2-34 | 2026-06-22 | 09:54 | IDLE | B | ON | 1 | M. Powell | 80 | 6.53 | 2.36 | 89.8 | 82 |   |
| P2-35 | 2026-06-22 | 10:18 | IDLE | B | ON | 2 | M. Powell | 80 | 6.57 | 2.36 | 81.9 | 77.3 |   |
| P2-36 | 2026-06-22 | 10:44 | IDLE | B | ON | 3 | M. Powell | 80 | 6.58 | 2.36 | 77.2 | 77.1 |   |
| P2-37 | 2026-06-23 | 08:20 | HIGHWAY | B | ON | 1 | M. Powell | 80 | 6.53 | 2.36 | 90.4 | 83.1 |   |
| P2-38 | 2026-06-23 | 08:46 | HIGHWAY | B | ON | 2 | M. Powell | 80 | 6.61 | 2.36 | 83 | 78.7 |   |
| P2-39 | 2026-06-23 | 09:13 | HIGHWAY | B | ON | 3 | M. Powell | 80 | 6.64 | 2.36 | 78.6 | 78.2 |   |
| P2-40 | 2026-06-23 | 10:18 | HIGHWAY | C | ON | 1 | M. Powell | 65 | 3.82 | 2.36 | 92 | 87 |   |
| P2-41 | 2026-06-23 | 10:45 | HIGHWAY | C | ON | 2 | M. Powell | 65 | 3.81 | 2.36 | 86.9 | 84 |   |
| P2-42 | 2026-06-23 | 11:10 | HIGHWAY | C | ON | 3 | M. Powell | 65 | 3.83 | 2.36 | 83.9 | 84.1 |   |
| P2-43 | 2026-06-24 | 08:07 | SUBURBAN | C | ON | 1 | P. Hicks | 65 | 3.81 | 2.36 | 92.1 | 86.7 |   |
| P2-44 | 2026-06-24 | 08:31 | SUBURBAN | C | ON | 2 | P. Hicks | 65 | 3.81 | 2.36 | 86.6 | 83.7 |   |
| P2-45 | 2026-06-24 | 08:58 | SUBURBAN | C | ON | 3 | P. Hicks | 65 | 3.85 | 2.36 | 83.6 | 84 |   |
| P2-46 | 2026-06-24 | 09:52 | URBAN | C | ON | 1 | P. Hicks | 65 | 3.81 | 2.36 | 90.3 | 85 |   |
| P2-47 | 2026-06-24 | 10:20 | URBAN | C | ON | 2 | P. Hicks | 65 | 3.79 | 2.36 | 84.9 | 82 |   |
| P2-48 | 2026-06-24 | 10:44 | URBAN | C | ON | 3 | P. Hicks | 65 | 3.85 | 2.36 | 81.9 | 82.2 |   |
| P2-49 | 2026-06-25 | 08:20 | IDLE | C | ON | 1 | M. Powell | 65 | 3.83 | 2.36 | 91.3 | 86 |   |
| P2-50 | 2026-06-25 | 08:45 | IDLE | C | ON | 2 | M. Powell | 65 | 3.83 | 2.36 | 85.9 | 83.4 |   |
| P2-51 | 2026-06-25 | 09:09 | IDLE | C | ON | 3 | M. Powell | 65 | 3.8 | 2.36 | 83.3 | 83.4 |   |

**Sheet: Channels**

| Channel | Unit | Description | Phase |
|---|---|---|---|
| RUN |   | Run number, matches run sheet | both |
| T\_S | s | Time from start of logged period | both |
| SPEED\_MPH | mph | Dyno roll speed | both |
| ENG\_RPM | rpm | Engine speed, J1939 | both |
| FUEL\_SCALE\_LB | lb | Weight of fuel in day tank. Engine return line goes back to the tank | both |
| ECU\_FUEL\_LPH | L/h | Engine fuel rate broadcast by engine controller, J1939 SPN 183 | both |
| CELL\_F | F | Cell air temperature around coach body | both |
| RET\_DB\_F | F | Evaporator return air dry bulb (A/C ON runs) | both |
| RET\_RH | % | Evaporator return air relative humidity | both |
| SUP\_DB\_F | F | Supply air dry bulb, at measuring nozzle downstream of evaporator blowers | both |
| SUP\_RH | % | Supply air relative humidity, at measuring nozzle | both |
| EVAP\_ACFM | ft3/min | Actual air volume flow at measuring nozzle, at supply air condition | both |
| BARO\_INHG | inHg | Cell barometer, station pressure, not corrected to sea level | both |
| GEN\_A | A | 48 V generator output current | Phase 2 |
| PACK\_V | V | 48 V pack terminal voltage | Phase 2 |
| PACK\_A | A | 48 V pack current. Positive = pack discharging, negative = charging | Phase 2 |
| PACK\_SOC | % | Pack state of charge from pack controller. 9.6 kWh usable | Phase 2 |

**Sheet: Daily checks**

| Daily checks before first run. Same road-load setting and 44,500 lb inertia used in both phases. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Date | Phase | Dyno coast-down 55-45 mph, s (limit 54.0-56.0) | Coast-down | Fuel scale with 50.00 lb check weight, lb (limit 49.95-50.05) | Scale | Engine intake and radiator air, F (set 77) | Drive tire pressure, psi (set 100) | Initials |
| 2026-05-11 | 1 | 54.77 | OK | 50.01 | OK | 76.9 | 100 | mp |
| 2026-05-12 | 1 | 54.92 | OK | 50.01 | OK | 76.7 | 99 | mp |
| 2026-05-13 | 1 | 55.16 | OK | 50.02 | OK | 76.5 | 99 | ph |
| 2026-05-14 | 1 | 54.93 | OK | 50 | OK | 77 | 100 | mp |
| 2026-05-15 | 1 | 54.8 | OK | 50.02 | OK | 76.7 | 101 | ph |
| 2026-05-18 | 1 | 54.81 | OK | 50.02 | OK | 77.3 | 99 | mp |
| 2026-05-19 | 1 | 54.86 | OK | 50.01 | OK | 76.9 | 101 | mp |
| 2026-05-20 | 1 | 54.89 | OK | 50.02 | OK | 76.6 | 101 | mp |
| 2026-05-21 | 1 | 54.73 | OK | 50.01 | OK | 77.1 | 99 | mp |
| 2026-05-22 | 1 | 55.01 | OK | 50 | OK | 77.1 | 101 | ph |
| 2026-06-15 | 2 | 54.91 | OK | 50.02 | OK | 76.2 | 101 | ph |
| 2026-06-16 | 2 | 55.05 | OK | 50.01 | OK | 77.3 | 99 | ph |
| 2026-06-17 | 2 | 54.85 | OK | 50.01 | OK | 77.6 | 101 | ph |
| 2026-06-18 | 2 | 55 | OK | 50.03 | OK | 77.3 | 99 | mp |
| 2026-06-19 | 2 | 54.89 | OK | 50.03 | OK | 76.8 | 101 | mp |
| 2026-06-22 | 2 | 55 | OK | 50.02 | OK | 76.9 | 100 | ph |
| 2026-06-23 | 2 | 54.92 | OK | 50.01 | OK | 77.4 | 99 | ph |
| 2026-06-24 | 2 | 54.69 | OK | 50.03 | OK | 76.9 | 101 | ph |
| 2026-06-25 | 2 | 54.72 | OK | 50.02 | OK | 76.6 | 100 | ph |
