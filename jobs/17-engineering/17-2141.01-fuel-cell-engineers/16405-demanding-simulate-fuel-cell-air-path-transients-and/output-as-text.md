# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CF120\_airpath\_model.zip

[Open the file](output/CF120_airpath_model.zip) · ZIP archive, 196 KB

```
CF120_airpath/requirements.txt  (89 bytes)
CF120_airpath/README.md  (3,357 bytes)
CF120_airpath/airpath/limits.py  (3,200 bytes)
CF120_airpath/airpath/report.py  (43,095 bytes)
CF120_airpath/airpath/__init__.py  (0 bytes)
CF120_airpath/airpath/plant.py  (13,264 bytes)
CF120_airpath/airpath/data.py  (4,836 bytes)
CF120_airpath/airpath/cases.py  (4,875 bytes)
CF120_airpath/airpath/correlate.py  (7,797 bytes)
CF120_airpath/parameters.yaml  (4,993 bytes)
CF120_airpath/run.py  (7,985 bytes)
CF120_airpath/inputs/CF-120_component_data.xlsx  (9,846 bytes)
CF120_airpath/inputs/PCC_duty_route9_10Hz.csv  (102,319 bytes)
CF120_airpath/inputs/R-0611_gas_stand.csv  (183,149 bytes)
CF120_airpath/inputs/EC125_compressor_map_rev4.csv  (3,017 bytes)
CF120_airpath/inputs/CC-120-07_calibration_candidates.xlsx  (9,199 bytes)
CF120_airpath/inputs/E-2207_engine_cell.csv  (305,838 bytes)
CF120_airpath/crosscheck/crosscheck.py  (10,070 bytes)
CF120_airpath/crosscheck/crosscheck_results.txt  (2,843 bytes)
```

## CF120\_SIM-4127\_results.xlsx

[Open the file](output/CF120_SIM-4127_results.xlsx) · Excel workbook, 363 KB

**Sheet: Summary**

| SIM-4127  CF-120 air path, release CC-120-07: results |   |   |   |   |   |
|---|---|---|---|---|---|
| Written by run.py. Times are seconds from the start of each profile. Step profile: up at 2.0 s, down at 92.0 s. Route 9: time in PCC\_duty\_route9\_10Hz.csv. |   |   |   |   |   |
| Recommendation: CAL\_B with these rates |   |   |   |   |   |
| Parameter | Recommended | Proposed 12 Jan | Unit | What sets it | Support |
| PNET\_UP | 45 | 30 | kW/s | Lambda at Aurora, 20,000 h: 1.64 at 45, 1.62 at 50, 1.60 at 55, 1.58 at 60 kW/s. 45 is the highest step whose margin exceeds the model error | Rates support, table A; Error vs margin |
| PNET\_DN | 75 | 50 | kW/s | 72 kW/s is needed for 1.0 s falling; 75 is the next step and gives 0.96 s | Rates support, table B |
| N\_DN | 10 | 30 | krpm/s | Surge margin on short tip-outs from part load at Charlotte (Route 9) | Rates support, table C |
| BPV\_CL | 1 | 6 | deg/s | Keeps the valve open while the stored air leaves; 6 deg/s closes it into the falling compressor | Rates support, table C |
| Calibrations at the recommended rates, worst of eight cases each |   |   |   |   |   |
| Limit | CAL\_A | CAL\_B | CAL\_C | Worst CAL\_B case | Why A and C are out |
| 4.1 Cathode lambda, min (&gt;= 1.6) | 1.591 | 1.6417 | 1.7435 | Aurora, 20,000 h, Route 9, 300.6 s |   |
| 4.2 Surge margin, min, % (&gt;= 10) | -11.6369 | 20.0658 | 38.4563 | Charlotte, BOL, Route 9, 29.5 s | CAL\_A at Aurora is below 10 % in steady state up to 30 kW (-2.0 % at 10 kW): the limit is missed at any rate setting |
| 4.3 Speed, steady, max, rpm (&lt;= 105000) | 105000 | 99800 | 103400 | Aurora, BOL, 10-100-10 step, 4.0 s |   |
| 4.3 Speed, transient, max, rpm (&lt;= 108000) | 105276 | 100407 | 104188 | Aurora, 20,000 h, 10-100-10 step, 4.1 s |   |
| 4.4 Discharge temp. held &gt; 30 s, max, degC (&lt;= 160) | 164.22 | 138.045 | 132.743 | Aurora, BOL, 10-100-10 step, 4.5 s | CAL\_A at Aurora holds above 160 degC at 100 kW, BOL and 20,000 h |
| 4.5 Inverter DC input, max, kW (&lt;= 22) | 21.2198 | 18.2972 | 19.0891 | Aurora, BOL, Route 9, 300.6 s |   |
| 4.6 Anode - cathode inlet, min, kPa (&gt;= 5) | 16.1923 | 16.777 | 17.3611 | Charlotte, BOL, Route 9, 148.7 s |   |
| 4.6 Anode - cathode inlet, max, kPa (&lt;= 35) | 21.7444 | 21.4852 | 21.1365 | Charlotte, BOL, Route 9, 275.3 s |   |
| 4.7 Cathode outlet RH, &gt;= 80 kW held &gt; 60 s, min, % (&gt;= 90) | 123.147 | 96.8629 | 84.2941 | Aurora, BOL, 10-100-10 step, 63.6 s | CAL\_C at Aurora is below 90 % at 80 to 100 kW, BOL and 20,000 h. CAL\_B has its lowest value at 80 kW: 95.0 % (Steady points) |
| 5.1 Response time rising, s (&lt;= 1) | 1.6 | 1.6 | 1.6 | Same in all cases. Rate set by Aurora, 20,000 h |   |
| 5.2 Response time falling, s (&lt;= 1) | 0.96 | 0.96 | 0.96 | Same in all cases |   |
| Proposed rates 30 / 50 / 30 / 6 with CAL\_B |   |   |   |   |   |
| Not releasable. Surge margin -20 % (Charlotte, BOL, Route 9, 66.3 s), i.e. past the surge line. On Route 9 at Charlotte it goes below the 10 % limit on 22 separate tip-outs and past the surge line on 16 (beginning of life). At Aurora, CAL\_B stays above the limit at these rates. Response 2.40 s … |   |   |   |   |   |

**Sheet: Parameters**

| Parameters used, with source |   |   |   |
|---|---|---|---|
| Tables are read directly from the issued files. Blue rows are identified from test data; orange rows are assumptions. |   |   |   |
| Parameter | Value | Unit | Source |
| Compressor |   |   |   |
| rotor inertia, production rotor | 0.0001 | kg m2 | Identified from R-0611, mean of five windows 6.42-6.46e-5 (workbook sheet Correlation, table C). Not the data sheet value |
| rotor inertia, data sheet | 0 | kg m2 | 40-1187-DS rev 6 sec. 1 - comparison only, not used (note 1: weighed before magnet sleeve 40-1187-05 was fitted) |
| filter and inlet duct loss | 1.6 | kPa | 40-1187-DS rev 6 sec. 4 |
| at flow | 120 | g/s | 40-1187-DS rev 6 sec. 4 |
| at pressure | 98.6 | kPa abs | 40-1187-DS rev 6 sec. 4 |
| at temperature | 25 | degC | 40-1187-DS rev 6 sec. 4 |
| braking torque limit | 0.3 | N m | 40-1187-DS rev 6 sec. 2; CS-0417 rev E sec. 3 |
| inverter DC input cap | 22 | kW | 40-1187-DS rev 6 sec. 2; CS-0417 rev E sec. 3 |
| torque curve, speeds | 0; 60000; 70000; 80000; 90000; 100000; 110000 | rpm | 40-1187-DS rev 6 sec. 2 |
| torque curve, limits | 2.4; 2.4; 2.4; 2.3; 2.1; 1.9; 1.7 | N m | 40-1187-DS rev 6 sec. 2 |
| motor + inverter efficiency, speeds | 0; 20000; 40000; 60000; 80000; 100000; 110000 | rpm | 40-1187-DS rev 6 sec. 3 |
| motor + inverter efficiency, values | 0.7; 0.8; 0.87; 0.9; 0.92; 0.925; 0.925 | - | 40-1187-DS rev 6 sec. 3 |
| Controller |   |   |   |
| N\_UP | 140 | krpm/s | CS-0417 rev E sec. 6; Rates sheet (fixed) |
| Kp | 0.12 | N m/krpm | CS-0417 rev E sec. 3 |
| Ki | 0.6 | N m/krpm/s | CS-0417 rev E sec. 3 |
| BPV\_OP | 200 | deg/s | CS-0417 rev E sec. 6; Rates sheet (fixed) |
| valve actuator lag | 0.05 | s | CS-0417 rev E sec. 4; BV-60 flow bench note |
| anode pressure bias | 20 | kPa | CS-0417 rev E sec. 5 |
| injector gain | 0.05 | mol/s/kPa | CS-0417 rev E sec. 5 |
| injector maximum flow | 2.2 | mol/s | CS-0417 rev E sec. 5 |
| BARO\_HI | 98.6 | kPa abs | CC-120-07 Index A9 |
| BARO\_LO | 83 | kPa abs | CC-120-07 Index A9 |
| cathode pressure sensor lag (anode loop) | 0.01 | s | TR-2231 sec. 2 (P\_CA\_IN 63 % response) |
| Engine |   |   |   |
| boost converter efficiency | 0.975 | - | PCC-ICD-0093 Rev C sec. 3 |
| end-of-life voltage factor | 0.945 | - | CF-120\_component\_data Stack B10 |
| humidifier wet-side outlet temperature | 68.2 | degC | Identified from E-2207 steady points (workbook sheet Correlation, table D). Humidifier wet-side outlet state is not in the HM-40 supplier data; gas taken as saturated at this temperature |
| Gas |   |   |   |
| cp | 1006 | J/kg/K | Dry air at 300 K, 1 atm: Lemmon et al., J. Phys. Chem. Ref. Data 29 (2000) 331, rounded |
| cp/cv | 1.4 | - | Dry air at 300 K, 1 atm: Lemmon et al., J. Phys. Chem. Ref. Data 29 (2000) 331, rounded |
| Installation |   |   |   |
| coach / hot lines | 60 x 350; 60 x 620 | mm | DWG CV40-2210 sh. 3 rev D, L2 + L3 |
| coach / silencer | 2.6 | L | DWG CV40-2210 sh. 3 rev D, RS-2 internal gas volume (coach builds only) |
| coach / cooler to humidifier | 60 x 410 | mm | DWG CV40-2210 sh. 3 rev D, L4 |
| coach / humidifier to stack | 60 x 980 | mm | DWG CV40-2210 sh. 3 rev D, L5 |
| coach / stack to humidifier | 60 x 520 | mm | DWG CV40-2210 sh. 3 rev D, L6 |
| coach / humidifier to bpv | 60 x 400 | mm | DWG CV40-2210 sh. 3 rev D, L7 |
| cell / hot lines | 60 x 220 | mm | TR-2231 sec. 1, C1 |
| cell / silencer | 0 | L | TR-2231 sec. 1 (no RS-2 in the cell); DWG CV40-2210: fitted to coach builds only |
| cell / cooler to humidifier | 60 x 240 | mm | TR-2231 sec. 1, C2 |
| cell / humidifier to stack | 60 x 340 | mm | TR-2231 sec. 1, C3 |
| cell / stack to humidifier | 60 x 210 | mm | TR-2231 sec. 1, C4 |
| cell / humidifier to bpv | 60 x 140 | mm | TR-2231 sec. 1, C5 |
| stand / hot lines | 60 x 1250 | mm | TR-2231 sec. 1, R-0611 discharge pipe |
| stand / flow section | 1.07 | L | TR-2231 sec. 1, flow-conditioning section |
| stand / orifice plate effective area | 430 | mm2 | TR-2231 sec. 1, plate effective area |
| Sites |   |   |   |
| charlotte / elevation | 230 | m | PCC-ICD-0093 Rev C sec. 2 |
| charlotte / ambient pressure | 98.6 | kPa abs | ISO 2533 standard atmosphere at 230 m = 98.59; equals BARO\_HI |
| charlotte / air temperature | 25 | degC | PCC-ICD-0093 Rev C sec. 2 |
| charlotte / relative humidity | 50 | % | PCC-ICD-0093 Rev C sec. 2 |
| charlotte / fixed auxiliaries | 3.4 | kW | PCC-ICD-0093 Rev C sec. 2 |
| aurora / elevation | 1650 | m | PCC-ICD-0093 Rev C sec. 2 |
| aurora / ambient pressure | 83 | kPa abs | ISO 2533 standard atmosphere at 1,650 m = 83.01; equals BARO\_LO |
| aurora / air temperature | 35 | degC | PCC-ICD-0093 Rev C sec. 2 |

… (33 more rows in the original file)

**Sheet: Correlation**

| Correlation against R-0611 and E-2207 |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Model minus measured. Sensor lag of TR-2231 sec. 2 is applied to the model before comparison; 'RMS, no lag' is the same comparison without it. Steady = average over settled windows, worst window shown. |   |   |   |   |   |   |   |   |   |   |
| A. R-0611, gas stand (0-30.4 s and 31.75-40 s) |   |   |   |   |   |   |   |   |   |   |
| Channel | Span | Bias | RMS | Largest | at, s | RMS, no lag | Steady, worst | Steady, worst % | Accuracy | Account |
| N\_COMP\_RPM | 74801 | 1.3112 | 30.5684 | -243.841 | 31.9 | 30.5684 | 2.7383 | 0.0042 | 50 | Matches with the identified inertia. With 3.6e-5 of the data sheet the coast-down is wrong by 10,000 rpm RMS (table C) |
| TQ\_MOT\_NM | 2.738 | 0.0004 | 0.012 | -0.0664 | 31.76 | 0.012 | 0.0018 | 0.3478 | 2 % | Matches |
| AFM\_01\_SLPM | 5653 | -1.1647 | 17.2535 | 84.8321 | 23.97 | 400.514 | -3.021 | -0.0894 | 1.5 % | Matches once its 0.35 s lag is applied. The raw channel is late by up to 2,000 slpm during speed steps and must not be used as instantaneous flow |
| P\_IN\_KPAG | 3.18 | 0.0092 | 0.0334 | -0.17 | 17.02 | 0.0321 | 0.0152 | -0.8414 | 0.3 | Matches |
| P\_DIS\_KPAG | 90.3 | 0.0517 | 0.2495 | 2.5887 | 17.1 | 0.1379 | 0.0782 | 0.337 | 0.3 | Steady points match. In the first 0.1 s of a step the logged trace follows the model without the 10 ms lag better than with it; effect is short and below 3 kPa |
| T\_DIS\_C | 73.2 | 0.0125 | 0.1635 | 0.6397 | 24.43 | 14.2932 | 0.0395 | 0.0759 | 1.5 | Matches once its 1.6 s lag is applied. The stand record never reaches the gas temperature within a 6 s step |
| Not used: 30.4-31.75 s. Below 20,000 rpm the map has no data, P\_DIS stops falling at 3 kPa while speed goes to zero, and the resolver reads -3,452 rpm at 31.47 s. No coach case goes below 23,000 rpm. |   |   |   |   |   |   |   |   |   |   |
| B. E-2207, engine cell, CAL\_B (2-84 s) |   |   |   |   |   |   |   |   |   |   |
| Channel | Span | Bias | RMS | Largest | at, s | RMS, no lag | Steady, worst | Steady, worst % | Accuracy | Account |
| PNET\_KW | 90.37 | -0.0003 | 0.0496 | -0.19 | 65.06 | 0.0496 | -0.0064 | -0.0638 | - | Imposed by the rate limiter; confirms request timing. Request change applied one 20 ms sample before its logged time, because PNET has already moved in that sample |
| I\_STACK\_A | 362 | -0.0394 | 0.2628 | 1.2034 | 56.3 | 0.2628 | -0.1112 | -0.0551 | 0.3 % | Matches |
| V\_STACK\_V | 92.6 | 0.1268 | 0.3029 | -1.4568 | 8.12 | 0.3029 | 0.2543 | 0.0737 | 0.3 % | Largest error is the first 0.15 s of a rise, where lambda falls from 3.1; current error there is about 1 A |
| N\_COMP\_RPM | 60748 | 0.1704 | 27.2871 | 108.875 | 8.76 | 27.2871 | 3.078 | 0.0127 | 50 | Matches |
| BPV\_POS\_DEG | 12.72 | -0.0003 | 0.0407 | -0.1449 | 8.36 | 0.0407 | -0.0055 | -0.0173 | 0.2 | Matches |
| AFM\_01\_SLPM | 5413 | 2.8029 | 16.2355 | -85.4354 | 62.38 | 275.062 | 13.4225 | 0.9296 | 1.5 % | Matches once its 0.35 s lag is applied. First 1 s of the file is the sensor settling and is left out |
| P\_DIS\_KPAG | 88.8 | 0.0583 | 0.2005 | -0.7428 | 26.6 | 0.2207 | 0.2168 | -0.2797 | 0.3 | Steady inside accuracy; transient residual below 1 kPa |
| P\_CA\_IN\_KPAG | 80.2 | -0.0744 | 0.166 | -0.6795 | 70.46 | 0.1877 | -0.1715 | -0.8712 | 0.3 | Steady inside accuracy; transient residual below 1 kPa |
| P\_AN\_IN\_KPAG | 79.9 | -0.0782 | 0.1603 | -0.6665 | 8.56 | 0.1525 | -0.1579 | -0.3329 | 0.3 | Steady inside accuracy; transient residual below 1 kPa. Largest anode minus cathode difference 23.8 kPa, TR-2231 reports under 24 kPa |
| P\_COMP\_DC\_KW | 14.97 | 0.0036 | 0.0505 | -0.1881 | 42.14 | 0.0505 | 0.0098 | 1.469 | 1 % | Matches. The worst steady percentage is at 10 kW, where the error is 0.004 kW, less than one count of the log (0.01 kW); at 60 and 100 kW it is 0.2 % or less |
| LAMBDA\_CALC | 5.023 | 0.0151 | 0.0308 | 0.2082 | 27.88 | 0.2926 | 0.0304 | 0.9683 | - | Channel reproduced from lagged AFM\_01 and I\_STACK. It is not lambda at the stack: at the end of the 70 kW/s rise it reads 1.55 while stack-inlet lambda is 1.91. It also ignores the 2.5 % humidifier leak, so it reads high by about 3 % when steady |
| C. Rotor inertia, kg m2, fitted window by window to R-0611 speed |   |   |   |   |   |   |   |   |   |   |
| Window | from, s | to, s | Inertia | RMS at fit, rpm | RMS at 6.44e-5 | RMS at 3.6e-5 | Comment |   |   |   |
| Coast-down, gate off, 85 krpm to 20 krpm | 29 | 30.4 | 0.0001 | 28.2605 | 76.6898 | 10242 | Torque is zero, so only inertia and map power set the rate |   |   |   |
| Step 40 to 75 krpm | 5 | 7 | 0.0001 | 25.4929 | 25.8944 | 1703.68 | Independent check, motor torque from the PI and torque limit |   |   |   |
| Step 75 to 95 krpm | 11 | 13 | 0.0001 | 22.7599 | 23.1662 | 877.628 | Independent check, motor torque from the PI and torque limit |   |   |   |
| Step 95 to 55 krpm (braking) | 17 | 19 | 0.0001 | 25.9018 | 26.0039 | 2226.12 | Independent check, motor torque from the PI and torque limit |   |   |   |
| Step 55 to 85 krpm | 23 | 25 | 0.0001 | 23.3238 | 23.8101 | 1404.36 | Independent check, motor torque from the PI and torque limit |   |   |   |
| 40-1187-DS gives 3.6e-5 'before fitting magnet sleeve 40-1187-05'. The production rotor is 1.79 times that. |   |   |   |   |   |   |   |   |   |   |
| D. Humidifier wet-side outlet temperature, fitted to E-2207 steady points |   |   |   |   |   |   |   |   |   |   |
| Temp., degC | 10 kW flow, % | 10 kW P\_DIS, kPa | 10 kW P\_CA, kPa | 60 kW flow, % | 60 kW P\_DIS, kPa | 60 kW P\_CA, kPa | 100 kW flow, % | 100 kW P\_DIS | 100 kW P\_CA, kPa | RMS of all nine errors, each divided by instrument accuracy |
| 66.2 | 2.5796 | -0.0292 | -0.1296 | 1.5599 | -0.4404 | -0.5796 | 0.3964 | -0.7829 | -1.1534 | 1.8793 |
| 67.2 | 1.766 | -0.0173 | -0.1067 | 0.9978 | -0.284 | -0.3793 | 0.1429 | -0.2966 | -0.6042 | 1.0272 |
| 67.7 | 1.3445 | -0.0111 | -0.0948 | 0.7087 | -0.2036 | -0.2763 | 0.0125 | -0.0464 | -0.3217 | 0.6334 |
| 68.2 | 0.9127 | -0.0049 | -0.0826 | 0.4142 | -0.1217 | -0.1715 | -0.1205 | 0.2087 | -0.0338 | 0.4106 |
| 68.7 | 0.4703 | 0.0016 | -0.0701 | 0.114 | -0.0382 | -0.0646 | -0.2561 | 0.4689 | 0.2596 | 0.6184 |
| 69.2 | 0.017 | 0.0082 | -0.0574 | -0.1919 | 0.0468 | 0.0442 | -0.3944 | 0.7341 | 0.5587 | 1.0341 |
| 70.2 | -0.9235 | 0.0219 | -0.0309 | -0.8214 | 0.2218 | 0.268 | -0.6791 | 1.2801 | 1.1742 | 1.9936 |
| 75 | -6.2304 | 0.0991 | 0.1184 | -4.2021 | 1.16 | 1.4663 | -2.2129 | 4.2192 | 4.4805 | 7.3578 |
| The HM-40 sheet gives no wet-side outlet state. With the exhaust left at 75 degC the model flows 6 % low at idle and 100 kW pressure is 4 kPa high. One value fits all three loads. |   |   |   |   |   |   |   |   |   |   |
| E. Surge margin on the E-2207 tip-outs (100-10 kW) |   |   |   |   |   |   |   |   |   |   |
| Tip-out | Min, % | at, s | Method |   |   |   |   |   |   |   |
| tip-out at 26 s | 39.9896 | 29.88 | AFM\_01 as logged |   |   |   |   |   |   |   |
| tip-out at 70 s | 40.283 | 73.62 | AFM\_01 as logged |   |   |   |   |   |   |   |
| tip-out at 26 s | 16.1345 | 27.78 | AFM\_01 with 0.35 s lag removed |   |   |   |   |   |   |   |
| tip-out at 70 s | 15.5982 | 71.82 | AFM\_01 with 0.35 s lag removed |   |   |   |   |   |   |   |
| tip-out at 26 s | 18.9373 | 27.82 | Model, cell volumes, true flow |   |   |   |   |   |   |   |
| tip-out at 70 s | 18.9373 | 71.82 | Model, cell volumes, true flow |   |   |   |   |   |   |   |
| Virginia's figure of about 14 % is close to the record once the sensor lag is taken out (16 %). The raw AFM channel would give 40 %. The model is about 3 points above the record; this is carried into 'Error vs margin'. |   |   |   |   |   |   |   |   |   |   |
| F. Listed cell volumes checked: all volumes scaled by one factor, RMS error in the five E-2207 transients |   |   |   |   |   |   |   |   |   |   |
| Factor | AFM\_01, slpm | P\_DIS, kPa | P\_CA\_IN, kPa | Tip-out surge margin min, % |   |   |   |   |   |   |
| 0.9 | 40.8843 | 0.5006 | 0.5081 | 21.4448 |   |   |   |   |   |   |
| 1 | 22.3768 | 0.2517 | 0.2586 | 18.9373 |   |   |   |   |   |   |
| 1.05 | 16.0193 | 0.1663 | 0.1953 | 17.6267 |   |   |   |   |   |   |
| 1.1 | 15.4932 | 0.173 | 0.2307 | 16.275 |   |   |   |   |   |   |
| 1.2 | 29.8301 | 0.3819 | 0.4603 | 13.4334 |   |   |   |   |   |   |
| 1.3 | 49.5185 | 0.6369 | 0.7325 | 10.393 |   |   |   |   |   |   |

… (1 more rows in the original file)

**Sheet: Cases, recommended rates**

| All calibrations at the recommended rates |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PNET\_UP 45 kW/s, PNET\_DN 75 kW/s, N\_DN 10 krpm/s, BPV\_CL 1 deg/s. Each limit: worst value, then the time it occurs (s). Orange = limit missed. Surge margin below zero means the operating point is past the surge line; the number itself is not meaningful there. Held values (4.3 steady 10 s, 4.4 30 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cal. | Site | Life | Profile | 4.1 Cathode lambda, min (&gt;= 1.6) | at, s | 4.2 Surge margin, min, % (&gt;= 10) | at, s | 4.3 Speed, steady, max, rpm (&lt;= 105000) | at, s | 4.3 Speed, transient, max, rpm (&lt;= 108000) | at, s | 4.4 Discharge temp. held &gt; 30 s, max, degC (&lt;= 160) | at, s | 4.5 Inverter DC input, max, kW (&lt;= 22) | at, s |
| CAL\_A | Charlotte | BOL | 10-100-10 step | 1.8964 | 4 | 26.943 | 94.78 | 87400 | 4.11 | 87512.5 | 4.2 | 125.966 | 5.99 | 15.6719 | 4 |
| CAL\_A | Charlotte | BOL | Route 9 | 1.8937 | 300.56 | 12.5374 | 90.03 | 87400 | 300.7 | 87512.5 | 108.9 | 125.966 | 302.83 | 15.6719 | 495.1 |
| CAL\_A | Charlotte | 20,000 h | 10-100-10 step | 1.6953 | 4 | 27.2126 | 94.63 | 87400 | 4.11 | 87514.9 | 4.2 | 125.391 | 6.38 | 15.6668 | 4 |
| CAL\_A | Charlotte | 20,000 h | Route 9 | 1.6931 | 300.56 | 12.9093 | 90.03 | 87400 | 300.69 | 87514.9 | 108.9 | 125.391 | 303.32 | 15.6668 | 495.1 |
| CAL\_A | Aurora | BOL | 10-100-10 step | 1.8184 | 4 | -2.0602 | 107.95 | 105000 | 11.43 | 105266 | 4.16 | 164.22 | 11.42 | 21.1731 | 4 |
| CAL\_A | Aurora | BOL | Route 9 | 1.8184 | 495.1 | -11.6369 | 443.53 | 105000 | 307.94 | 105266 | 108.86 | 164.22 | 307.94 | 21.2198 | 300.56 |
| CAL\_A | Aurora | 20,000 h | 10-100-10 step | 1.591 | 4 | -1.4523 | 107.95 | 105000 | 11.45 | 105276 | 4.16 | 163.355 | 11.45 | 21.1408 | 4 |
| CAL\_A | Aurora | 20,000 h | Route 9 | 1.591 | 495.1 | -11.0318 | 443.53 | 105000 | 307.95 | 105276 | 108.86 | 163.355 | 307.95 | 21.1906 | 300.56 |
| CAL\_B | Charlotte | BOL | 10-100-10 step | 1.9311 | 4 | 39.6221 | 94.04 | 83600 | 9.68 | 83758.3 | 4.18 | 112.912 | 9.7 | 13.8752 | 4 |
| CAL\_B | Charlotte | BOL | Route 9 | 1.9291 | 300.56 | 20.0658 | 29.53 | 83600 | 306.34 | 83758.3 | 253.38 | 112.912 | 306.36 | 13.8752 | 495.1 |
| CAL\_B | Charlotte | 20,000 h | 10-100-10 step | 1.7284 | 4 | 39.857 | 94.03 | 83600 | 9.73 | 83762.1 | 4.18 | 112.438 | 9.73 | 13.8642 | 4 |
| CAL\_B | Charlotte | 20,000 h | Route 9 | 1.7266 | 300.56 | 20.5774 | 29.53 | 83600 | 306.37 | 83762.1 | 108.88 | 112.438 | 306.37 | 13.8648 | 300.56 |
| CAL\_B | Aurora | BOL | 10-100-10 step | 1.872 | 4 | 47.7132 | 106.03 | 99800 | 4.05 | 100396 | 4.14 | 138.045 | 4.5 | 18.2711 | 4 |
| CAL\_B | Aurora | BOL | Route 9 | 1.8707 | 300.56 | 35.1642 | 66.2 | 99800 | 300.62 | 100396 | 495.24 | 138.045 | 301.08 | 18.2972 | 300.56 |
| CAL\_B | Aurora | 20,000 h | 10-100-10 step | 1.643 | 4 | 48.1717 | 106.03 | 99800 | 4.05 | 100407 | 4.14 | 137.376 | 4.48 | 18.2195 | 4 |
| CAL\_B | Aurora | 20,000 h | Route 9 | 1.6417 | 300.56 | 35.6178 | 66.2 | 99800 | 300.62 | 100407 | 495.24 | 137.376 | 301.05 | 18.246 | 300.56 |
| CAL\_C | Charlotte | BOL | 10-100-10 step | 2.0587 | 4 | 48.6216 | 108.41 | 83700 | 8.98 | 83968.6 | 4.15 | 105.057 | 8.98 | 13.6371 | 4 |
| CAL\_C | Charlotte | BOL | Route 9 | 2.0571 | 300.56 | 38.4563 | 443.47 | 83700 | 306.08 | 83968.6 | 495.25 | 105.057 | 306.07 | 13.6452 | 300.56 |
| CAL\_C | Charlotte | 20,000 h | 10-100-10 step | 1.8423 | 4 | 49.044 | 108.41 | 83700 | 4.07 | 83975.8 | 4.15 | 104.585 | 4.89 | 13.6066 | 4 |
| CAL\_C | Charlotte | 20,000 h | Route 9 | 1.8408 | 300.56 | 38.8704 | 443.47 | 83700 | 305.97 | 83975.8 | 495.25 | 104.585 | 305.96 | 13.6151 | 300.56 |
| CAL\_C | Aurora | BOL | 10-100-10 step | 1.9957 | 4 | 53.3378 | 0 | 103400 | 4.05 | 104176 | 4.13 | 132.743 | 4.19 | 19.076 | 4 |
| CAL\_C | Aurora | BOL | Route 9 | 1.9926 | 300.56 | 48.5738 | 67.07 | 103400 | 300.61 | 104176 | 495.23 | 132.743 | 300.76 | 19.0891 | 300.56 |
| CAL\_C | Aurora | 20,000 h | 10-100-10 step | 1.7467 | 4 | 53.7769 | 0 | 103400 | 4.04 | 104188 | 4.13 | 132.143 | 4.19 | 19.0111 | 4 |
| CAL\_C | Aurora | 20,000 h | Route 9 | 1.7435 | 300.56 | 49.0308 | 67.07 | 103400 | 300.61 | 104188 | 495.23 | 132.143 | 300.76 | 19.0244 | 300.56 |

… (more columns in the original file)

**Sheet: Cases, proposed rates**

| All calibrations at the rates proposed 12 January |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| PNET\_UP 30 kW/s, PNET\_DN 50 kW/s, N\_DN 30 krpm/s, BPV\_CL 6 deg/s. Each limit: worst value, then the time it occurs (s). Orange = limit missed. Surge margin below zero means the operating point is past the surge line; the number itself is not meaningful there. Held values (4.3 steady 10 s, 4.4 30 … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Cal. | Site | Life | Profile | 4.1 Cathode lambda, min (&gt;= 1.6) | at, s | 4.2 Surge margin, min, % (&gt;= 10) | at, s | 4.3 Speed, steady, max, rpm (&lt;= 105000) | at, s | 4.3 Speed, transient, max, rpm (&lt;= 108000) | at, s | 4.4 Discharge temp. held &gt; 30 s, max, degC (&lt;= 160) | at, s | 4.5 Inverter DC input, max, kW (&lt;= 22) | at, s |
| CAL\_A | Charlotte | BOL | 10-100-10 step | 1.9359 | 5 | -26.4185 | 93.61 | 87400 | 5.12 | 87465.3 | 5.22 | 125.966 | 6.92 | 15.2477 | 5 |
| CAL\_A | Charlotte | BOL | Route 9 | 1.9351 | 300.79 | -27.8691 | 415.21 | 87400 | 300.92 | 87465.3 | 109.92 | 125.966 | 302.83 | 15.2477 | 254.2 |
| CAL\_A | Charlotte | 20,000 h | 10-100-10 step | 1.733 | 5 | -25.1649 | 93.61 | 87400 | 5.12 | 87466.9 | 5.21 | 125.391 | 7.26 | 15.2444 | 5 |
| CAL\_A | Charlotte | 20,000 h | Route 9 | 1.7323 | 300.79 | -26.343 | 415.21 | 87400 | 300.92 | 87466.9 | 496.31 | 125.391 | 303.2 | 15.2444 | 496.1 |
| CAL\_A | Aurora | BOL | 10-100-10 step | 1.8653 | 5 | -49.6019 | 94.11 | 105000 | 12.29 | 105174 | 5.16 | 164.22 | 12.29 | 20.5917 | 5 |
| CAL\_A | Aurora | BOL | Route 9 | 1.8653 | 496.1 | -105.112 | 443.47 | 105000 | 308.06 | 105174 | 109.86 | 164.22 | 308.06 | 20.6013 | 300.79 |
| CAL\_A | Aurora | 20,000 h | 10-100-10 step | 1.6401 | 5 | -48.5 | 94.11 | 105000 | 12.3 | 105182 | 5.16 | 163.355 | 12.29 | 20.5578 | 5 |
| CAL\_A | Aurora | 20,000 h | Route 9 | 1.6401 | 109.7 | -102.919 | 443.47 | 105000 | 308.07 | 105182 | 109.86 | 163.355 | 308.07 | 20.5682 | 300.79 |
| CAL\_B | Charlotte | BOL | 10-100-10 step | 1.9732 | 5 | 2.7176 | 93.81 | 83600 | 10.64 | 83696.5 | 5.18 | 112.912 | 10.66 | 13.4652 | 5 |
| CAL\_B | Charlotte | BOL | Route 9 | 1.9726 | 300.79 | -20.283 | 66.27 | 83600 | 306.47 | 83696.5 | 109.88 | 112.912 | 306.49 | 13.4652 | 254.2 |
| CAL\_B | Charlotte | 20,000 h | 10-100-10 step | 1.768 | 5 | 3.463 | 93.81 | 83600 | 10.68 | 83699.4 | 5.18 | 112.438 | 10.68 | 13.4541 | 5 |
| CAL\_B | Charlotte | 20,000 h | Route 9 | 1.7675 | 300.79 | -18.9535 | 66.27 | 83600 | 306.5 | 83699.4 | 109.88 | 112.438 | 306.51 | 13.4541 | 496.1 |
| CAL\_B | Aurora | BOL | 10-100-10 step | 1.9326 | 5 | 24.1979 | 94.33 | 99800 | 5.05 | 100211 | 5.14 | 138.045 | 5.44 | 17.4615 | 5 |
| CAL\_B | Aurora | BOL | Route 9 | 1.9323 | 300.79 | 16.23 | 415.3 | 99800 | 300.84 | 100211 | 109.84 | 138.045 | 301.24 | 17.4632 | 300.79 |
| CAL\_B | Aurora | 20,000 h | 10-100-10 step | 1.7047 | 5 | 25.0069 | 94.33 | 99800 | 5.05 | 100218 | 5.14 | 137.376 | 5.42 | 17.4074 | 5 |
| CAL\_B | Aurora | 20,000 h | Route 9 | 1.7044 | 300.79 | 17.0998 | 415.3 | 99800 | 300.84 | 100218 | 109.84 | 137.376 | 301.22 | 17.4092 | 300.79 |
| CAL\_C | Charlotte | BOL | 10-100-10 step | 2.1069 | 5 | 34.1547 | 93.81 | 83700 | 5.07 | 83876.8 | 5.15 | 105.057 | 6.21 | 13.1915 | 5 |
| CAL\_C | Charlotte | BOL | Route 9 | 2.1065 | 300.79 | 19.6786 | 66.21 | 83700 | 306 | 83876.8 | 109.85 | 105.057 | 305.98 | 13.1915 | 109.7 |
| CAL\_C | Charlotte | 20,000 h | 10-100-10 step | 1.8875 | 5 | 34.7289 | 93.81 | 83700 | 5.07 | 83882.2 | 5.15 | 104.585 | 5.81 | 13.1594 | 5 |
| CAL\_C | Charlotte | 20,000 h | Route 9 | 1.8871 | 300.79 | 20.4984 | 66.21 | 83700 | 300.86 | 83882.2 | 109.85 | 104.585 | 301.83 | 13.1594 | 109.7 |
| CAL\_C | Aurora | BOL | 10-100-10 step | 2.0636 | 5 | 47.022 | 94.45 | 103400 | 5.04 | 103932 | 5.13 | 132.743 | 5.18 | 18.0948 | 5 |
| CAL\_C | Aurora | BOL | Route 9 | 2.0629 | 300.79 | 35.4233 | 443.43 | 103400 | 300.83 | 103932 | 109.83 | 132.743 | 300.98 | 18.0948 | 109.7 |
| CAL\_C | Aurora | 20,000 h | 10-100-10 step | 1.8169 | 5 | 47.6114 | 94.45 | 103400 | 5.04 | 103940 | 5.13 | 132.143 | 5.18 | 18.0271 | 5 |
| CAL\_C | Aurora | 20,000 h | Route 9 | 1.8162 | 300.79 | 36.1442 | 443.43 | 103400 | 300.83 | 103940 | 109.83 | 132.143 | 300.97 | 18.0271 | 254.2 |

… (more columns in the original file)

**Sheet: Steady points**

| Settled operating points, 10 to 100 kW |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shows which limits are missed by the tables themselves, at any rate setting. |   |   |   |   |   |   |   |   |   |   |   |   |
| Cal. | Site | Life | Net power, kW | Current, A | Stack, V | Speed, rpm | Cathode inlet, kPa abs | Lambda (&gt;= 1.60) | Surge margin, % (&gt;= 10) | Discharge temp., degC (&lt;= 160) | Inverter DC, kW (&lt;= 22) | Outlet RH, % (&gt;= 90 from 80 kW) |
| CAL\_A | Charlotte | BOL | 10 | 35.6578 | 393.177 | 24200 | 107.914 | 3.0389 | 41.2394 | 37.0529 | 0.2694 | 83.4215 |
| CAL\_A | Charlotte | BOL | 20 | 65.3133 | 378.554 | 33500 | 116.895 | 2.4284 | 30.4566 | 47.4616 | 0.7065 | 90.7259 |
| CAL\_A | Charlotte | BOL | 30 | 96.7064 | 368.179 | 40900 | 125.797 | 2.2074 | 28.3637 | 56.9489 | 1.3151 | 95.766 |
| CAL\_A | Charlotte | BOL | 40 | 130.029 | 360.158 | 48300 | 136.924 | 2.123 | 26.9604 | 67.9978 | 2.26 | 100.417 |
| CAL\_A | Charlotte | BOL | 50 | 165.264 | 352.652 | 54800 | 148.053 | 2.0648 | 27.0959 | 78.2787 | 3.4238 | 105.16 |
| CAL\_A | Charlotte | BOL | 60 | 202.732 | 345.34 | 61300 | 159.917 | 2.0221 | 27.3332 | 88.6106 | 4.8613 | 110.223 |
| CAL\_A | Charlotte | BOL | 70 | 242.828 | 338.202 | 67700 | 172.266 | 2.0183 | 29.3647 | 98.5428 | 6.6718 | 114.532 |
| CAL\_A | Charlotte | BOL | 80 | 286.167 | 330.629 | 74100 | 184.977 | 2.0163 | 31.395 | 108.441 | 8.8498 | 118.962 |
| CAL\_A | Charlotte | BOL | 90 | 333.61 | 322.208 | 80750 | 196.576 | 2.0284 | 34.8331 | 117.297 | 11.4045 | 122.155 |
| CAL\_A | Charlotte | BOL | 100 | 387.546 | 311.667 | 87400 | 207.644 | 2.0143 | 37.9114 | 125.966 | 14.3655 | 126.057 |
| CAL\_A | Charlotte | 20,000 h | 10 | 37.9652 | 369.319 | 24200 | 107.894 | 2.8151 | 41.6902 | 37.0315 | 0.2707 | 85.3021 |
| CAL\_A | Charlotte | 20,000 h | 20 | 69.6869 | 354.847 | 33500 | 116.856 | 2.2447 | 30.9911 | 47.4184 | 0.71 | 93.3478 |
| CAL\_A | Charlotte | 20,000 h | 30 | 103.365 | 344.526 | 40900 | 125.736 | 2.0372 | 28.9403 | 56.8785 | 1.3215 | 98.9512 |
| CAL\_A | Charlotte | 20,000 h | 40 | 139.215 | 336.467 | 48300 | 136.825 | 1.9561 | 27.5692 | 67.8865 | 2.2702 | 104.158 |
| CAL\_A | Charlotte | 20,000 h | 50 | 177.277 | 328.84 | 54800 | 147.911 | 1.899 | 27.7266 | 78.125 | 3.4385 | 109.462 |
| CAL\_A | Charlotte | 20,000 h | 60 | 217.951 | 321.305 | 61300 | 159.671 | 1.8549 | 27.9999 | 88.3975 | 4.8779 | 115.147 |
| CAL\_A | Charlotte | 20,000 h | 70 | 261.726 | 313.865 | 67700 | 171.93 | 1.8464 | 30.0273 | 98.2874 | 6.6931 | 120.07 |
| CAL\_A | Charlotte | 20,000 h | 80 | 309.443 | 305.837 | 74100 | 184.529 | 1.8385 | 32.0628 | 108.11 | 8.873 | 125.185 |
| CAL\_A | Charlotte | 20,000 h | 90 | 362.616 | 296.469 | 80750 | 195.85 | 1.8386 | 35.5279 | 116.86 | 11.4167 | 129.135 |
| CAL\_A | Charlotte | 20,000 h | 100 | 425.232 | 284.051 | 87400 | 206.652 | 1.8087 | 38.6458 | 125.391 | 14.368 | 134.188 |
| CAL\_A | Aurora | BOL | 10 | 42.378 | 389.987 | 41800 | 107.903 | 3.0627 | -1.984 | 71.6231 | 0.9137 | 82.0718 |
| CAL\_A | Aurora | BOL | 20 | 73.1809 | 375.977 | 48800 | 116.85 | 2.4478 | 4.4984 | 82.8042 | 1.6265 | 89.4658 |
| CAL\_A | Aurora | BOL | 30 | 105.946 | 365.854 | 55500 | 126.626 | 2.2233 | 10.2189 | 93.586 | 2.5916 | 94.9046 |
| CAL\_A | Aurora | BOL | 40 | 140.668 | 357.591 | 62200 | 136.834 | 2.1318 | 15.4932 | 103.943 | 3.8441 | 99.2824 |
| CAL\_A | Aurora | BOL | 50 | 177.71 | 349.795 | 68750 | 148.032 | 2.0643 | 19.2798 | 114.862 | 5.4081 | 104.24 |
| CAL\_A | Aurora | BOL | 60 | 217.24 | 342.195 | 75300 | 159.854 | 2.0227 | 22.4509 | 125.396 | 7.2799 | 109.232 |
| CAL\_A | Aurora | BOL | 70 | 260.378 | 334.579 | 82600 | 172.309 | 2.0225 | 26.4523 | 136.498 | 9.7393 | 113.347 |
| CAL\_A | Aurora | BOL | 80 | 307.588 | 326.184 | 89900 | 184.618 | 2.0161 | 30.2827 | 146.926 | 12.6219 | 117.59 |
| CAL\_A | Aurora | BOL | 90 | 360.649 | 316.026 | 97450 | 194.006 | 2.0088 | 35.3627 | 156.126 | 15.9254 | 120.225 |
| CAL\_A | Aurora | BOL | 100 | 422.364 | 302.519 | 105000 | 200.431 | 1.9579 | 40.1733 | 164.22 | 19.3788 | 123.147 |
| CAL\_A | Aurora | 20,000 h | 10 | 45.1415 | 366.217 | 41800 | 107.876 | 2.8317 | -1.3794 | 71.605 | 0.9183 | 83.9957 |
| CAL\_A | Aurora | 20,000 h | 20 | 78.1152 | 352.318 | 48800 | 116.801 | 2.2605 | 5.1715 | 82.7021 | 1.6334 | 92.0966 |
| CAL\_A | Aurora | 20,000 h | 30 | 113.292 | 342.229 | 55500 | 126.55 | 2.0506 | 10.9161 | 93.4282 | 2.6025 | 98.1199 |
| CAL\_A | Aurora | 20,000 h | 40 | 150.702 | 333.89 | 62200 | 136.696 | 1.9623 | 16.1809 | 103.763 | 3.8601 | 103.028 |
| CAL\_A | Aurora | 20,000 h | 50 | 190.774 | 325.942 | 68750 | 147.834 | 1.8965 | 19.9734 | 114.588 | 5.4269 | 108.562 |
| CAL\_A | Aurora | 20,000 h | 60 | 233.786 | 318.073 | 75300 | 159.538 | 1.8532 | 23.1569 | 125.073 | 7.302 | 114.179 |
| CAL\_A | Aurora | 20,000 h | 70 | 281.011 | 310.09 | 82600 | 171.848 | 1.8471 | 27.1575 | 136.079 | 9.7601 | 118.91 |
| CAL\_A | Aurora | 20,000 h | 80 | 333.338 | 301.015 | 89900 | 183.881 | 1.8319 | 30.9885 | 146.414 | 12.6315 | 123.888 |
| CAL\_A | Aurora | 20,000 h | 90 | 393.714 | 289.479 | 97450 | 193.035 | 1.8116 | 36.0712 | 155.488 | 15.9228 | 127.377 |
| CAL\_A | Aurora | 20,000 h | 100 | 469.495 | 272.055 | 105000 | 198.906 | 1.7329 | 40.9578 | 163.355 | 19.3356 | 131.925 |
| CAL\_B | Charlotte | BOL | 10 | 35.6578 | 393.177 | 24200 | 107.914 | 3.0389 | 41.2394 | 37.0529 | 0.2694 | 83.4215 |
| CAL\_B | Charlotte | BOL | 20 | 65.2516 | 378.382 | 32800 | 115.918 | 2.4252 | 33.0268 | 46.3754 | 0.6728 | 90.3396 |
| CAL\_B | Charlotte | BOL | 30 | 96.5263 | 368.086 | 39850 | 123.85 | 2.2259 | 32.6882 | 54.9051 | 1.2417 | 94.4153 |
| CAL\_B | Charlotte | BOL | 40 | 129.673 | 360.299 | 46900 | 133.939 | 2.1741 | 32.5584 | 65.0128 | 2.1529 | 97.6246 |
| CAL\_B | Charlotte | BOL | 50 | 164.599 | 352.493 | 52800 | 142.715 | 2.1062 | 33.9184 | 73.3853 | 3.1696 | 101.162 |
| CAL\_B | Charlotte | BOL | 60 | 201.616 | 345.089 | 58700 | 151.925 | 2.0723 | 35.7224 | 81.7483 | 4.436 | 104.325 |
| CAL\_B | Charlotte | BOL | 70 | 241.163 | 337.879 | 64600 | 161.299 | 2.0788 | 38.3975 | 89.9384 | 6.0469 | 106.541 |
| CAL\_B | Charlotte | BOL | 80 | 283.643 | 329.911 | 70500 | 169.836 | 2.0638 | 41.1899 | 97.5529 | 7.8376 | 109.035 |
| CAL\_B | Charlotte | BOL | 90 | 330.223 | 321.588 | 77050 | 178.737 | 2.085 | 44.4414 | 105.389 | 10.1411 | 110.367 |
| CAL\_B | Charlotte | BOL | 100 | 382.739 | 310.974 | 83600 | 185.998 | 2.06 | 47.5024 | 112.912 | 12.6464 | 112.45 |
| CAL\_B | Charlotte | 20,000 h | 10 | 37.9652 | 369.319 | 24200 | 107.894 | 2.8151 | 41.6902 | 37.0315 | 0.2707 | 85.3021 |
| CAL\_B | Charlotte | 20,000 h | 20 | 69.6207 | 354.685 | 32800 | 115.879 | 2.2419 | 33.5487 | 46.333 | 0.6761 | 92.931 |
| CAL\_B | Charlotte | 20,000 h | 30 | 103.166 | 344.456 | 39850 | 123.789 | 2.0545 | 33.2407 | 54.8371 | 1.2477 | 97.5079 |
| CAL\_B | Charlotte | 20,000 h | 40 | 138.812 | 336.64 | 46900 | 133.818 | 2.0025 | 33.1274 | 64.9085 | 2.1616 | 101.191 |
| CAL\_B | Charlotte | 20,000 h | 50 | 176.535 | 328.727 | 52800 | 142.545 | 1.9364 | 34.499 | 73.2371 | 3.1811 | 105.199 |
| CAL\_B | Charlotte | 20,000 h | 60 | 216.693 | 321.142 | 58700 | 151.691 | 1.901 | 36.3043 | 81.5481 | 4.4494 | 108.84 |
| CAL\_B | Charlotte | 20,000 h | 70 | 259.856 | 313.622 | 64600 | 160.917 | 1.9006 | 38.9729 | 89.6956 | 6.059 | 111.517 |

… (63 more rows in the original file)

**Sheet: Rates support**

| Runs that support the four rates (CAL\_B, coach) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| A. PNET\_UP: lowest lambda over the step and Route 9; other rates as recommended |   |   |   |   |   |   |   |   |   |
| PNET\_UP, kW/s | Rise time, s | Charlotte BOL | Charlotte 20,000 h | Aurora BOL | Aurora 20,000 h | Lowest anode dP, kPa |   |   |   |
| 30 | 2.4 | 1.9726 | 1.7675 | 1.9323 | 1.7044 | 17.7307 |   |   |   |
| 35 | 2.0571 | 1.9575 | 1.7534 | 1.911 | 1.6831 | 17.404 |   |   |   |
| 40 | 1.8 | 1.9437 | 1.741 | 1.8917 | 1.6637 | 17.0677 |   |   |   |
| 45 | 1.6 | 1.9291 | 1.7266 | 1.8707 | 1.6417 | 16.777 |   |   |   |
| 50 | 1.44 | 1.9142 | 1.713 | 1.8498 | 1.6213 | 16.4528 |   |   |   |
| 55 | 1.3091 | 1.9002 | 1.7002 | 1.8301 | 1.6019 | 16.0576 |   |   |   |
| 60 | 1.2 | 1.8859 | 1.6866 | 1.8096 | 1.5793 | 15.7692 |   |   |   |
| 65 | 1.1077 | 1.8727 | 1.6747 | 1.7911 | 1.5601 | 15.5509 |   |   |   |
| 70 | 1.0286 | 1.8586 | 1.661 | 1.7709 | 1.5384 | 15.3223 |   |   |   |
| 75 | 0.96 | 1.8454 | 1.6487 | 1.7523 | 1.5129 | 15.1148 |   |   |   |
| 80 | 0.9 | 1.8335 | 1.638 | 1.7328 | 1.4952 | 14.9158 |   |   |   |
| 85 | 0.8471 | 1.8194 | 1.6235 | 1.7122 | 1.4711 | 14.7025 |   |   |   |
| 90 | 0.8 | 1.8079 | 1.6117 | 1.6937 | 1.4393 | 14.4561 |   |   |   |
| 95 | 0.7579 | 1.7975 | 1.6043 | 1.6741 | 1.4314 | 14.2089 |   |   |   |
| 100 | 0.72 | 1.7842 | 1.5902 | 1.6566 | 1.374 | 13.963 |   |   |   |
| 105 | 0.6857 | 1.7697 | 1.5819 | 1.6379 | collapse | 13.7219 |   |   |   |
| 110 | 0.6545 | 1.7535 | 1.5676 | 1.6166 | collapse | 13.4854 |   |   |   |
| 115 | 0.6261 | 1.7415 | 1.5544 | 1.6021 | collapse | 13.2532 |   |   |   |
| 120 | 0.6 | 1.7274 | 1.5427 | 1.5845 | collapse | 13.0272 |   |   |   |
| Collapse: lambda falls so far that the stack cannot carry the demand and the current runs away. No value is meaningful. |   |   |   |   |   |   |   |   |   |
| B. PNET\_DN: worst of all eight CAL\_B cases; other rates as recommended |   |   |   |   |   |   |   |   |   |
| PNET\_DN, kW/s | Fall time, s | Surge margin, % | Anode dP max, kPa | Lambda min |   |   |   |   |   |
| 50 | 1.44 | 20.6598 | 21.4785 | 1.6417 |   |   |   |   |   |
| 60 | 1.2 | 20.4399 | 21.4824 | 1.6417 |   |   |   |   |   |
| 70 | 1.0286 | 20.3508 | 21.4845 | 1.6417 |   |   |   |   |   |
| 75 | 0.96 | 20.0658 | 21.4852 | 1.6417 |   |   |   |   |   |
| 80 | 0.9 | 19.8271 | 21.4858 | 1.6417 |   |   |   |   |   |
| 90 | 0.8 | 19.5323 | 21.4866 | 1.6417 |   |   |   |   |   |
| 100 | 0.72 | 19.3645 | 21.4872 | 1.6417 |   |   |   |   |   |
| 120 | 0.6 | 19.1812 | 21.4881 | 1.6417 |   |   |   |   |   |
| C. N\_DN and BPV\_CL: lowest surge margin, %; PNET\_UP 45, PNET\_DN 75 |   |   |   |   |   |   |   |   |   |
| Route 9, worst of both sites and lives |   |   |   |   |   |   |   |   |   |
| N\_DN, krpm/s  \\  BPV\_CL, deg/s | 0.5 | 1 | 1.5 | 2 | 3 | 4 | 6 |   |   |
| 5 | 25.9031 | 23.5415 | 19.5731 | 13.0134 | 6.4022 | 3.7367 | 0.0383 |   |   |
| 6 | 25.2398 | 23.0959 | 20.0567 | 16.8453 | 8.4407 | 4.2805 | -0.0467 |   |   |
| 8 | 23.7867 | 21.4836 | 20.5973 | 17.8072 | 10.7467 | 6.3194 | 0.9322 |   |   |
| 10 | 22.1652 | 20.0658 | 19.1192 | 17.7761 | 14.2568 | 7.3228 | 0.1974 |   |   |
| 12 | 20.308 | 18.3039 | 17.241 | 16.0279 | 12.8791 | 10.5504 | 1.6129 |   |   |
| 15 | 17.17 | 14.9075 | 14.0004 | 13.0433 | 11.0486 | 8.0655 | 0.276 |   |   |
| 20 | 10.3148 | 5.7981 | 5.7197 | 5.6641 | 5.5916 | 4.1435 | -1.2363 |   |   |
| 30 | -14.0276 | -18.7373 | -19.1131 | -19.3925 | -19.7726 | -20.3432 | -21.1131 |   |   |
| 10-100-10 step only, worst of both sites and lives |   |   |   |   |   |   |   |   |   |
| N\_DN, krpm/s  \\  BPV\_CL, deg/s | 0.5 | 1 | 1.5 | 2 | 3 | 4 | 6 |   |   |
| 5 | 41.2394 | 33.6604 | 20.1236 | 13.0134 | 6.4022 | 3.7367 | 0.0383 |   |   |
| 6 | 41.2394 | 36.8396 | 25.9337 | 16.8453 | 8.4407 | 4.2805 | -0.0467 |   |   |
| 8 | 41.2394 | 39.0213 | 33.1043 | 24.085 | 10.7467 | 6.3194 | 0.9322 |   |   |
| 10 | 41.2394 | 39.6221 | 36.0932 | 29.8821 | 14.6533 | 7.3228 | 0.1974 |   |   |
| 12 | 41.1165 | 39.5498 | 37.0231 | 32.8282 | 19.9369 | 10.5504 | 1.6129 |   |   |
| 15 | 40.5126 | 39.1848 | 37.3774 | 34.6388 | 24.6852 | 13.1009 | 0.276 |   |   |
| 20 | 39.5783 | 38.312 | 36.7316 | 34.7152 | 28.7958 | 18.3545 | -0.5873 |   |   |
| 30 | 36.5506 | 35.1652 | 33.2992 | 31.3598 | 26.9803 | 20.6644 | 2.1605 |   |   |
| The step alone would pass N\_DN 20 or 30 with a slow valve. Route 9 does not (N\_DN 20 with BPV\_CL 0.5 reaches 10.3 %, a margin far inside the model error): on tip-outs from about 25 kW the valve is already near its idle position, so only N\_DN protects the compressor. |   |   |   |   |   |   |   |   |   |
| Highest anode minus cathode pressure, kPa, worst of all eight cases (limit 35) |   |   |   |   |   |   |   |   |   |
| N\_DN, krpm/s  \\  BPV\_CL, deg/s | 0.5 | 1 | 1.5 | 2 | 3 | 4 | 6 |   |   |
| 5 | 20.7545 | 20.748 | 20.8095 | 21.0453 | 21.1139 | 21.1036 | 21.141 |   |   |
| 6 | 20.8973 | 20.8684 | 20.8701 | 20.9403 | 21.1119 | 21.1269 | 21.2759 |   |   |
| 8 | 21.2131 | 21.1793 | 21.144 | 21.1075 | 21.2738 | 21.4041 | 21.5219 |   |   |

… (32 more rows in the original file)

**Sheet: Error vs margin**

| Model error against each reported margin, recommended case (ICD 6.3) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Limit | Worst value | Margin | Model error | Margin / error | Case and time | Error made up of (root sum of squares) |
| 4.1 Cathode lambda, min (&gt;= 1.6) | 1.6417 | 0.0417 | 0.0368 | 1.135 | Aurora, 20,000 h, Route 9, 300.6 s | Largest LAMBDA\_CALC residual on the three E-2207 rises 0.032; map and parameter tolerance 0.019 |
| 4.2 Surge margin, min, % (&gt;= 10) | 20.0658 | 10.0658 | 3.9869 | 2.5247 | Charlotte, BOL, Route 9, 29.5 s | Tip-out minimum, model above E-2207 record by 3.3 points; map and parameter tolerance 2.2 points |
| 4.3 Speed, steady, max, rpm (&lt;= 105000) | 99800 | 5200 | 119.808 | 43.4029 | Aurora, BOL, 10-100-10 step, 4.0 s | Largest E-2207 speed residual 109 rpm; resolver 50 rpm |
| 4.3 Speed, transient, max, rpm (&lt;= 108000) | 100407 | 7592.98 | 119.808 | 63.3765 | Aurora, 20,000 h, 10-100-10 step, 4.1 s | As above |
| 4.4 Discharge temp. held &gt; 30 s, max, degC (&lt;= 160) | 138.045 | 21.9546 | 2.099 | 10.4597 | Aurora, BOL, 10-100-10 step, 4.5 s | Largest R-0611 residual 0.6 degC; thermocouple 1.5 degC; tolerance 1.3 degC |
| 4.5 Inverter DC input, max, kW (&lt;= 22) | 18.2972 | 3.7028 | 0.4617 | 8.0194 | Aurora, BOL, Route 9, 300.6 s | Largest E-2207 residual 0.19 kW; instrument 1 %; tolerance 0.38 kW |
| 4.6 Anode - cathode inlet, min, kPa (&gt;= 5) | 16.777 | 11.777 | 0.9096 | 12.9474 | Charlotte, BOL, Route 9, 148.7 s | Largest residual of P\_AN\_IN - P\_CA\_IN in E-2207 0.9 kPa (includes sensor noise) |
| 4.6 Anode - cathode inlet, max, kPa (&lt;= 35) | 21.4852 | 13.5148 | 0.9089 | 14.8686 | Charlotte, BOL, Route 9, 275.3 s | As above |
| 4.7 Cathode outlet RH, &gt;= 80 kW held &gt; 60 s, min, % (&gt;= 90) | 96.8629 | 6.8629 | 0.4932 | 13.9157 | Aurora, BOL, 10-100-10 step, 63.6 s | Not verified by test: no humidity channel in either run. Tolerance runs only; HM-40 dew-point table taken as issued |
| At PNET\_UP 50 the lambda margin would be 0.021 against the same error of 0.037. That is why 45 is recommended and not 50. |   |   |   |   |   |   |
| 4.7 applies from 80 kW. Neither profile holds between 80 and 100 kW for 60 s; the lowest steady value in that range is 95.0 % (80 kW, Aurora, BOL), a margin of 5.0 points. |   |   |   |   |   |   |
| Response times have no model error to speak of: the converter holds delivered power on the rate-limited request (ICD sec. 3). |   |   |   |   |   |   |

**Sheet: Tolerance runs**

| Tolerance runs: recommended case on Route 9, worst of both sites and lives |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Change | Lambda min | Surge margin, % | Anode dP max, kPa | Disch. temp., degC | Outlet RH, % | Inverter DC, kW | Why this size |
| Base | 1.6417 | 20.0658 | 21.4852 | 138.045 | 96.8629 | 18.2972 |   |
| Compressor flow -2 % | 1.624 | 20.2611 | 21.463 | 136.796 | 96.8865 | 17.9246 | map header, flow +/-2.0 % |
| Compressor flow +2 % | 1.6588 | 19.9205 | 21.5052 | 139.272 | 96.8521 | 18.6669 | map header, flow +/-2.0 % |
| Pressure ratio -0.5 % | 1.6395 | 20.2805 | 21.4833 | 137.741 | 96.851 | 18.2225 | map header, PR +/-0.5 % |
| Pressure ratio +0.5 % | 1.6439 | 19.9119 | 21.4869 | 138.349 | 96.875 | 18.3717 | map header, PR +/-0.5 % |
| Surge-line flow +2 % | 1.6417 | 18.4671 | 21.4852 | 138.045 | 96.8629 | 18.2972 | map header, flow +/-2.0 % |
| All gas volumes +10 % | 1.637 | 19.0016 | 21.4797 | 138.045 | 96.8629 | 18.2745 | covers the fit to E-2207, Correlation table F |
| Inertia +1 % | 1.6405 | 20.0538 | 21.4859 | 138.045 | 96.8629 | 18.3311 | spread of the five R-0611 windows |
| Wet-side outlet +1 K | 1.6382 | 19.0596 | 21.4935 | 138.433 | 97.3798 | 18.3281 | fit range, Correlation table D |
| Wet-side outlet -1 K | 1.6451 | 21.0671 | 21.4771 | 137.674 | 96.37 | 18.2674 | fit range, Correlation table D |
| INFO: data-sheet inertia 3.6e-5 | 1.6874 | 20.5515 | 21.4582 | 138.045 | 96.8629 | 16.8472 | not used; shows the effect of the superseded value |
| INFO: barometer 2 kPa below standard | 1.5928 | 21.8598 | 21.4345 | 138.462 | 96.878 | 17.9816 | outside ICD sec. 2 definition; weather |
| INFO: same, with PNET\_UP 40 | 1.6149 | 21.8597 | 21.4345 | 138.462 | 96.878 | 17.6835 | response 1.8 s |
| INFO rows are not part of the error. An Aurora barometer 2 kPa below standard takes lambda at 20,000 h below 1.60, because the calibration holds its end values below 83.0 kPa. PNET\_UP 40 (1.8 s) would hold it. |   |   |   |   |   |   |   |
| Integration step |   |   |   |   |   |   |   |
| Step, ms | Lambda min | Surge margin, % | Anode dP max, kPa |   |   |   |   |
| 1 | 1.6432 | 20.0467 | 21.4654 |   |   |   |   |
| 0.5 | 1.6417 | 20.0658 | 21.4852 |   |   |   |   |
| 0.25 | 1.641 | 20.0756 | 21.4951 |   |   |   |   |
| 0.5 ms is used for every reported case. |   |   |   |   |   |   |   |

**Sheet: Deviation 5.1**

| PCC-ICD-0093 Rev C, 5.1: numbers behind the deviation request |   |   |   |   |   |
|---|---|---|---|---|---|
| Requirement | 1.0 s or less, 10 to 90 % of a 10-100 kW step |   |   |   |   |
| Value that can be met | 1.60 s at both sites, beginning of life to 20,000 h (one rate for all coaches) |   |   |   |   |
| Set by | Aurora, 20,000 h, section 4.1 cathode lambda 1.60 |   |   |   |   |
| Site and life | Lambda at 1.6 s (45 kW/s) | Lambda at 1.44 s (50 kW/s) | Lambda at 0.96 s (75 kW/s) | Fastest rate with lambda &gt;= 1.60, kW/s | Rise time at that rate, s |
| Charlotte, BOL | 1.9291 | 1.9142 | 1.8454 | 120 (top of range) | 0.6 |
| Charlotte, 20,000 h | 1.7266 | 1.713 | 1.6487 | 95 | 0.7579 |
| Aurora, BOL | 1.8707 | 1.8498 | 1.7523 | 115 | 0.6261 |
| Aurora, 20,000 h | 1.6417 | 1.6213 | 1.5129 | 55 | 1.3091 |
| Last two columns carry no allowance for model error. Requirement 5.2 is met: 0.96 s. |   |   |   |   |   |

**Sheet: Not covered**

| What the model does not cover, and open points in the source files |   |
|---|---|
| 1 | Surge itself. The surge line was taken on Gas Stand 4 with its own discharge pipe (4.6 L). A coach with 5.3 L of hot volume and the RS-2 silencer can surge earlier. Margins are to the issued line; nothing left of it is valid. |
| 2 | Pressure waves and gas inertia in the hoses and RS-2. Volumes are lumped into two: compressor outlet to stack, and stack to valve. |
| 3 | Outlet humidity is calculated, not verified. Neither test run has a humidity channel. 4.7 rests on the HM-40 dew-point table. |
| 4 | Weather. Each depot is run at standard pressure for its elevation and at its design ambient. The calibration holds end values below 83.0 kPa; an Aurora barometer 2 kPa low is shown in 'Tolerance runs' for information. |
| 5 | Intake air hotter than ambient (roof bay, sun), filter loading, altitude other than the two depots, and the climb between sites. |
| 6 | Cold start, shutdown, freeze, purge events and liquid water build-up. Purge is inhibited on falling power per CS-0417 sec. 5 and not modelled otherwise. |
| 7 | Compressor wear at 20,000 h. No data; only stack voltage (0.945) and humidifier leakage (4.5 %) are aged. |
| 8 | Cell-to-cell spread. Lambda is the stack average. The CVM spread of 14 mV is in TR-2231 only. |
| 9 | Converter and battery dynamics, per ICD sec. 3. Coolant outlet held at 75 degC. |
| 10 | Tail-pipe L8 loss (open to ambient; BPV table is to ambient). |
| 11 | Temperature inside the gas volumes: each volume is at its component outlet temperature, the hot section at compressor outlet temperature. No wall heat storage. |
| 12 | One engine and one compressor (S/N 0014, S/N 2509-031). No unit-to-unit spread beyond the map tolerance. |
| 13 | Source point: 40-1187-DS rev 6 quotes an inertia without the magnet sleeve. The data sheet needs the fitted value. |
| 14 | Source point: the LAMBDA\_CALC alarm at 1.60 in the cell compares a lagging channel with the limit. Its trips in E-2207 were not low lambda. |

**Sheet: Plots**

- Correlation and tip-out plots

## Deviation\_request\_ICD-0093\_5.1\_for\_J\_Baker.docx

[Open the file](output/Deviation_request_ICD-0093_5.1_for_J_Baker.docx) · Word document, 38 KB

**Dunmoor Flow Technologies**

Fuel Cell Air Systems, Charlotte, NC

**Request for deviation: PCC-ICD-0093 Rev C, requirement 5.1**

| **To**      | Isabella Perkins, Powertrain Integration, Palisade Coach Corporation      |
|-------------|---------------------------------------------------------------------------|
| **From**    | Jeanette Baker, Dunmoor Flow Technologies                                 |
| **Date**    |                                                                           |
| **Subject** | CF-120 engine air system, first 14 coaches, calibration release CC-120-07 |

##### Request

| **Item**                                 | **Statement required by 6.2**                                                                  |
|------------------------------------------|------------------------------------------------------------------------------------------------|
| **Requirement**                          | 5.1 Response time, rising, 10 to 90 % of a 10-100 kW step: 1.0 s or less                       |
| **Value that can be met**                | 1.6 s (45 kW/s net power rise), at both depots, from beginning of life to 20,000 h             |
| **Site and life condition that sets it** | Aurora, 1,650 m and 35 °C, at 20,000 h                                                         |
| **Reason**                               | Cathode lambda, limit 4.1. A faster rise draws oxygen faster than the compressor can supply it |

We ask for no deviation from section 4. Every section 4 limit is met at both depots from beginning of life to 20,000 h, on the Route 9 segment and on the 10-100-10 kW step. Requirement 5.2, falling response, is met at 0.96 s.

##### Reason

At 20,000 h the stack needs more current for the same net power, and the humidifier leaks more air past it. At Aurora the air is also thinner, so the compressor has the least in reserve. A 1.0 s response needs 72 kW/s; our setting resolves to 75 kW/s. At that rate lambda falls to 1.51 in this condition, below your limit of 1.60.

| **Lowest cathode lambda (limit 1.60)** | **At 1.6 s (45 kW/s)** | **At 1.0 s or less (75 kW/s)** |
|----------------------------------------|------------------------|--------------------------------|
| Charlotte, beginning of life           | 1.93                   | 1.85                           |
| Charlotte, 20,000 h                    | 1.73                   | 1.65                           |
| Aurora, beginning of life              | 1.87                   | 1.75                           |
| Aurora, 20,000 h                       | 1.64                   | 1.51                           |

One calibration file serves both depots for life (2.2) and the rise rate is a single value, so the Aurora end-of-life condition sets the response of all 14 coaches.

##### Basis

The values come from a dynamic model of the air path in the coach installation (DWG CV40-2210 sheet 3 rev D). It was checked against a compressor gas-stand run and a complete engine run. As 6.3 requires, the model error on the two closest margins is:

| **Limit**                          | **Reported worst value** | **Margin**  | **Model error** |
|------------------------------------|--------------------------|-------------|-----------------|
| 4.1 Cathode lambda, not below 1.60 | 1.64                     | 0.042       | 0.037           |
| 4.2 Surge margin, not below 10 %   | 20.1 %                   | 10.1 points | 4.0 points      |

Sites are run at standard pressure for their elevation and at the ambient conditions of section 2. Outlet humidity (4.7) is calculated and has not been measured. The model runs are available for the 23 January review.

## SIM-4127\_memo.docx

[Open the file](output/SIM-4127_memo.docx) · Word document, 290 KB

**MEMO**

| **To**      | Astrid Greene, Systems Simulation                  |
|-------------|----------------------------------------------------|
| **Cc**      | Jeanette Baker, Virginia Lawrence, Emeka Kelley    |
| **From**    | \[preparer to complete\]                           |
| **Date**    | 21 January 2026                                    |
| **Subject** | SIM-4127: CF-120 calibration for release CC-120-07 |

##### 1. Recommendation

Release **CAL_B** with **PNET_UP 45, PNET_DN 75, N_DN 10, BPV_CL 1.0**.

| **Rate**      | **Recommended** | **Proposed 12 Jan** | **What sets it**                                        |
|---------------|-----------------|---------------------|---------------------------------------------------------|
| PNET_UP, kW/s | **45**          | 30                  | Cathode lambda at Aurora, 20,000 h                      |
| PNET_DN, kW/s | **75**          | 50                  | 1.0 s falling response needs 72; gives 0.96 s           |
| N_DN, krpm/s  | **10**          | 30                  | Surge margin on part-load tip-outs at Charlotte         |
| BPV_CL, deg/s | **1.0**         | 6.0                 | Valve must stay open while the coach air volume empties |

- **The proposed rates cannot go out.** At Charlotte they take the compressor past the surge line on 16 tip-outs in the Route 9 segment. They also miss 5.2, at 1.44 s falling against 1.0 s, and slow the rise to 2.4 s.

- **All section 4 limits and 5.2 are met** with the recommended set, at both depots, from beginning of life (BOL) to 20,000 h.

- **5.1 cannot be met.** Rising response is 1.6 s against 1.0 s. A one-page deviation request for Isabella Perkins is drafted for Jeanette as a separate file.

##### 2. Why CAL_B

| **Worst of eight cases, recommended rates** | **Limit**           | **CAL_A**         | **CAL_B**            | **CAL_C**         | **CAL_B worst case**                       |
|---------------------------------------------|---------------------|-------------------|----------------------|-------------------|--------------------------------------------|
| 4.1 Lambda                                  | ≥ 1.60              | 1.59              | **1.64**             | 1.74              | Aurora, 20,000 h, Route 9, 300.6 s         |
| 4.2 Surge margin, %                         | ≥ 10                | −11.6             | **20.1**             | 38.5              | Charlotte, BOL, Route 9, 29.5 s            |
| 4.3 Speed, steady / transient, rpm          | ≤ 105,000 / 108,000 | 105,000 / 105,276 | **99,800 / 100,407** | 103,400 / 104,188 | Aurora, step, 4.0 s / 4.1 s                |
| 4.4 Discharge temperature held 30 s, °C     | ≤ 160               | 164.2             | **138.0**            | 132.7             | Aurora, BOL, step, from 4.5 s              |
| 4.5 Inverter DC input, kW                   | ≤ 22                | 21.2              | **18.3**             | 19.1              | Aurora, BOL, Route 9, 300.6 s              |
| 4.6 Anode minus cathode, kPa                | 5 to 35             | 16.2 to 21.7      | **16.8 to 21.5**     | 17.4 to 21.1      | Charlotte, BOL, Route 9, 148.7 s / 275.3 s |
| 4.7 Outlet RH at 100 kW, %                  | ≥ 90                | 123.1             | **96.9**             | 84.3              | Aurora, BOL, step, 63.6 s                  |

CAL_A fails at Aurora whatever the rates. It holds above 160 °C at 100 kW, and at 10 kW steady it already sits at −2 % surge margin. CAL_C does have the most surge margin and lambda, as Emeka says, but it dries the stack at Aurora: outlet RH is 84.3 % at BOL and 89.5 % at 20,000 h. Limit 4.7 came in with Rev C. CAL_B stays above the limit over the whole range where 4.7 applies. Its lowest value is 95.0 %, at 80 kW.

##### 3. Why these rates

**Falling (N_DN, BPV_CL).** E-2207 could not show the problem, for two reasons.

- The coach holds 30.6 L of air against 22.0 L in the cell, and 5.3 L against 0.6 L between compressor and cooler. At the E-2207 rates in the same air, that alone takes the lowest surge margin on the 100-10 kW tip-out from 18.7 % to 2.5 %.

- Route 9 has tip-outs from part load. At 25 kW the valve is already near its idle position, so only a slower compressor helps. With the proposed rates the margin falls to −20 %.

Virginia’s fallback of N_DN 10 is right, but not alone. With BPV_CL left at 6, the valve closes on a compressor that is still fast, and the margin is 0.1 %. With BPV_CL 1.0 it is 20.1 %. Moving either rate to the next value run (N_DN 8 or 12, BPV_CL 0.5 or 1.5) keeps at least 18 %. Raising only PNET_DN to 75 on the proposed set does not help: it also breaks 4.6, at 35.9 kPa against 35. Against the proposed set, Route 9 costs 0.05 to 0.07 kWh more compressor energy and about 1.5 % more hydrogen.

(picture)

*Figure 1. Surge margin on Route 9, Charlotte, beginning of life. Below zero the compressor is past the surge line and the value itself is not meaningful.*

**Rising (PNET_UP).** The 1.55 logged in E-2207 is a sensor effect. LAMBDA_CALC uses AFM_01, which lags by 0.35 s. With that lag applied the model reproduces the channel; lambda at the stack was 1.91. Scaling from 1.55 to 30 kW/s is therefore not valid. The real constraint is Aurora at 20,000 h: 1.64 at 45 kW/s, 1.62 at 50, 1.60 at 55 and 1.58 at 60. I chose 45 because its margin (0.042) is larger than the model error (0.037). At 50 kW/s the response would be 1.44 s, but the margin of 0.021 is inside the error, and Palisade accepts no deviation on lambda.

(picture)

*Figure 2. Left: the logged lambda channel and lambda at the stack in E-2207. Right: lowest lambda in the coach against PNET_UP.*

##### 4. The requirement that cannot be met: 5.1

One calibration file can give **1.6 s** rising, 0.6 s over the requirement, at both depots and at any age. Aurora at 20,000 h sets it. 1.0 s needs 72 kW/s. The next setting, 75, would take lambda there to 1.51, 0.09 below the limit. At 75 the other three conditions stay between 1.65 and 1.85, Charlotte included, but the rate sheet holds one value for all coaches.

##### 5. Correlation

| **Channel**   | **R-0611 RMS** | **R-0611 steady** | **E-2207 RMS** | **E-2207 steady** | **Accuracy** | **Account**                                                                 |
|---------------|----------------|-------------------|----------------|-------------------|--------------|-----------------------------------------------------------------------------|
| N_COMP, rpm   | 31             | +3                | 27             | +3                | 50           | Needs inertia 6.44e-5 kg m²; data sheet 3.6e-5 leaves out the magnet sleeve |
| TQ_MOT, N m   | 0.012          | +0.002            | –              | –                 | 2 %          | Matches                                                                     |
| AFM_01, slpm  | 17             | −3                | 16             | +13               | 1.5 %        | Only with its 0.35 s lag; without it RMS is 401 / 275                       |
| P_IN, kPa     | 0.03           | +0.02             | –              | –                 | 0.3          | Matches                                                                     |
| P_DIS, kPa    | 0.25           | +0.08             | 0.20           | +0.22             | 0.3          | Matches; up to 2.6 kPa for 0.1 s at stand speed steps                       |
| P_CA_IN, kPa  | –              | –                 | 0.17           | −0.17             | 0.3          | Matches                                                                     |
| P_AN_IN, kPa  | –              | –                 | 0.16           | −0.16             | 0.3          | Matches                                                                     |
| T_DIS, °C     | 0.16           | +0.04             | –              | –                 | 1.5          | Only with its 1.6 s lag; without it RMS is 14                               |
| I_STACK, A    | –              | –                 | 0.26           | −0.11             | 0.3 %        | Matches                                                                     |
| V_STACK, V    | –              | –                 | 0.30           | +0.25             | 0.3 %        | Matches; 1.5 V for 0.15 s at the start of a rise                            |
| BPV_POS, deg  | –              | –                 | 0.041          | −0.005            | 0.2          | Matches                                                                     |
| P_COMP_DC, kW | –              | –                 | 0.050          | +0.010            | 1 %          | Matches; 1.5 % at idle is 0.004 kW                                          |
| LAMBDA_CALC   | –              | –                 | 0.031          | +0.030            | –            | Not stack lambda: lagging flow, humidifier leak ignored                     |

Steady is the worst settled window, model minus measured. Two values were identified from test: rotor inertia (R-0611) and humidifier wet-side outlet temperature, 68.2 °C (E-2207), which is missing from the HM-40 data. R-0611 from 30.4 to 31.75 s, below 20,000 rpm, is outside the map and not used. On the E-2207 tip-outs the model is about 3 points above the surge margin worked from the record (16 %; Virginia found 14 %). That is in the error below.

**Error against margin (ICD 6.3):** lambda 0.037 against 0.042; surge margin 4.0 points against 10.1. All other margins are at least 8 times the error, but the RH figure has no test behind it.

##### 6. What the model does not cover

- **Surge itself.** Margins are to the Gas Stand 4 line. A coach with a larger hot volume may surge earlier than that line.

- **Weather at Aurora.** Runs use standard pressure. At 2 kPa below it, lambda at 20,000 h drops to 1.59, because the tables hold their end values below 83.0 kPa. PNET_UP 40 (1.8 s) would keep it at 1.61. The ICD does not ask for weather, but Jeanette should know before the request goes out, because it states standard pressure only.

- **Humidity.** Neither run measured it; 4.7 rests on the HM-40 supplier table.

- Hot roof-bay intake air, filter loading, compressor wear, cold start, purge, liquid water, cell-to-cell spread and pressure waves. Full list in the workbook.

##### 7. Follow-up

- **Cell check before the coaches ship.** One 25-10 kW tip-out in Cell 2 at the recommended rates. This type of event sets N_DN, and E-2207 did not include one.

- **Emeka.** 40-1187-DS needs the inertia of the complete rotor. With 3.6e-5 the model would show lambda 0.046 too high on the rise.

- **Virginia.** The 1.60 alarm on LAMBDA_CALC compares a lagging signal with the limit. Its three trips in E-2207 were not low lambda.
