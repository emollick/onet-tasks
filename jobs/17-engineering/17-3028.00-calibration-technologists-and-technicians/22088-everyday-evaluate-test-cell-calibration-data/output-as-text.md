# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cell4\_Calibration\_Evaluation\_26-0038.xlsx

[Open the file](output/Cell4_Calibration_Evaluation_26-0038.xlsx) · Excel workbook, 164 KB

**Sheet: Summary**

| Cell 4 as-found calibration, evaluation to TP-117 Rev F |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Lonyo Engine Laboratory. Job 26-0038, on site 12 and 13 Feb 2026, closed 13 Feb 2026. 21 channels. Nothing was adjusted on site. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Accept 10.  Rescale 6.  Hold 5 (CH 3, 9, 13, 20, 21).  Found out of tolerance 7 (CH 1, 6, 9, 13, 17, 20, 21). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The DAQ will block the five held channels from test use on Thursday: gallery oil pressure, intake manifold pressure, exhaust back pressure, intake air temperature, turbine-in temperature. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Channel |   |   |   | As found |   |   |   |   | Condition (limit 50 % of tolerance) |   |   |   |   |   |   |
| CH | Tag | Units | Class | Tolerance ± at worst point | Worst error | Worst, % tol | Where | In / out | Hysteresis | % tol | Repeatability | % tol | Fit residual | % tol | Disp. |
| 1 | TQ\_DYNO | lb-ft | A | 2.5 | 3.6977 | 147.91 | -1000 lb-ft, CCW, cycle 1, up | OOT | -0.6564 | -26.2558 | 0.1954 | 7.8166 | 0.3334 | 13.3362 | R |
| 3 | P\_OIL\_GAL | psig | B | 0.75 | 0.3594 | 47.9234 | 60 psig, cycle 2, down | IN | 0.571 | 76.1368 | -0.0313 | -4.1694 | -0.2954 | -39.392 | H |
| 4 | P\_OIL\_PMP | psig | C | 2 | 0.5293 | 26.4669 | 160 psig, cycle 1, down | IN | 0.1546 | 7.7316 | -0.0698 | -3.4895 | 0.1086 | 5.4288 | A |
| 5 | P\_FUEL\_SUP | psig | B | 0.5 | -0.1409 | -28.1887 | 100 psig, cycle 2, up | IN | 0.0645 | 12.9066 | -0.0213 | -4.253 | -0.0431 | -8.6273 | A |
| 6 | P\_FUEL\_RAIL | psig | B | 25 | 35.2775 | 141.11 | 5000 psig, cycle 2, up | OOT | 3.09 | 12.3601 | -2.1849 | -8.7395 | -2.3885 | -9.5538 | R |
| 7 | P\_COOL\_IN | psig | C | 0.5 | -0.1462 | -29.2477 | 40 psig, cycle 2, up | IN | 0.0494 | 9.8848 | -0.0216 | -4.3161 | 0.031 | 6.2068 | A |
| 8 | P\_COOL\_OUT | psig | C | 0.5 | 0.3865 | 77.2928 | 20 psig, cycle 1, down | IN | 0.0476 | 9.5189 | -0.0124 | -2.4739 | -0.0255 | -5.1086 | R |
| 9 | P\_INT\_MAN | psia | B | 0.25 | 0.426 | 170.406 | 40 psia, cycle 1, down | OOT | 0.022 | 8.8115 | 0.0141 | 5.6205 | -0.2299 | -91.9416 | H |
| 10 | P\_CAC\_OUT | psig | B | 0.25 | 0.0799 | 31.9423 | 30 psig, cycle 1, down | IN | 0.0335 | 13.3812 | 0.0175 | 6.9902 | 0.0222 | 8.8631 | A |
| 11 | P\_INL\_REST | inH2O | C | 0.4 | 0.088 | 22.0097 | 32 inH2O, cycle 2, down | IN | 0.0516 | 12.9089 | 0.0318 | 7.9565 | 0.0343 | 8.5861 | A |
| 12 | P\_CRANK | inH2O | C | 0.4 | 0.1258 | 31.447 | -12 inH2O, cycle 2, down | IN | 0.0563 | 14.0826 | 0.0178 | 4.4434 | -0.0395 | -9.8727 | A |
| 13 | P\_EXH\_BK | psig | C | 0.15 | 0.298 | 198.671 | 9 psig, cycle 1, down | OOT | 0.0171 | 11.3742 | 0.0054 | 3.6112 | -0.1556 | -103.71 | H |
| 14 | P\_EXH\_AT | psig | C | 0.05 | -0.0339 | -67.8078 | 5 psig, cycle 1, up | IN | 0.0056 | 11.2761 | -0.0037 | -7.4933 | -0.004 | -7.9323 | R |
| 15 | T\_COOL\_IN | degF | D | 2 | 0.53 | 26.5 | 180 °F, down | IN | 0.21 | 10.5 | n/a | n/a | 0.1244 | 6.2222 | A |
| 16 | T\_COOL\_OUT | degF | D | 2 | -0.75 | -37.5 | 280 °F, up | IN | 0.27 | 13.5 | n/a | n/a | 0.1911 | 9.5556 | A |
| 17 | T\_OIL\_SUMP | degF | D | 2 | -2.82 | -141 | 230 °F, up | OOT | 0.14 | 7 | n/a | n/a | -0.1889 | -9.4444 | R |
| 18 | T\_OIL\_GAL | degF | D | 2 | 0.46 | 23 | 180 °F, down | IN | 0.18 | 9 | n/a | n/a | -0.2156 | -10.7778 | A |
| 19 | T\_FUEL | degF | D | 2 | 1.54 | 77 | 180 °F, up | IN | 0.17 | 8.5 | n/a | n/a | -0.1178 | -5.8889 | R |
| 20 | T\_INT\_AIR | degF | D | 2 | 4.41 | 220.5 | 280 °F, up | OOT | 0.27 | 13.5 | n/a | n/a | 1.9089 | 95.4444 | H |
| 21 | T\_EXH\_PRE | degF | E | 9.0036 | -15.49 | -172.042 | 1200 °F, up | OOT | 0.66 | 14.6569 | n/a | n/a | 4.7078 | 117.695 | H |
| 22 | T\_EXH\_POST | degF | E | 7.4941 | 2.35 | 31.3581 | 1000 °F, up | IN | -0.36 | -4.8013 | n/a | n/a | -0.5256 | -13.1389 | A |
| Torque shunt check (TP-117 6.2) |   |   |   |   |   |   |   |   |   | Reading this sheet |   |   |   |   |   |
| Raw signal, mV/V |   |   |   |   | 1.4312 |   |   |   |   | Disp.: A accept, coefficients unchanged. R rescale, new coefficients shaded. H hold, coefficients unchanged, channel not released. |   |   |   |   |   |
| Present scaling, lb-ft (DAQ showed 716.28) |   |   |   |   | 716.284 |   |   |   |   | Error = reading - reference. Worst error, hysteresis, repeatability and fit residual are each the largest as a % of tolerance, sign kept. |   |   |   |   |   |
| New shunt check value, lb-ft |   |   |   |   | 718.248 |   |   |   |   | CH 21 and 22: tolerance changes with temperature, so the largest % and the largest °F can be at different points. Largest fit residual in °F: CH 21 -9.56 at 1200 (106 %); CH 22 +0.94 at 1200 (10 %). |   |   |   |   |   |
| Taken CW side, zero load, after the last run. |   |   |   |   |   |   |   |   |   | 12 months needs this visit, Aug 2025 and Feb 2025 all within 50 %. CH 5, 10, 12 and 22 miss on an earlier visit, so they stay at 6. |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   | Every figure is a live formula to the Points and Fit sheets. |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Held channels**

| Held channels: fault, evidence, corrective action |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Held under TP-117 4.3 and 6. Coefficients are not changed. The numbers behind each finding are charted on Held evidence. |   |   |   |   |   |   |   |
| CH | Tag | As found | Fails on | Value, % tol | Is the sensor the problem? | Parts to buy | To get it back |
| 3 | P\_OIL\_GAL | IN | Hysteresis | 76.1368 | YES | One 0-150 psig transducer, same type | Replace transducer, recalibrate |
| 9 | P\_INT\_MAN | OOT | Fit residual | 91.9416 | NO | None | Widen DAQ input range, recalibrate |
| 13 | P\_EXH\_BK | OOT | Fit residual | 103.71 | YES, but not only | One 0-15 psig transmitter and one pigtail | Fit pigtail, replace transmitter, recalibrate |
| 20 | T\_INT\_AIR | OOT | Fit residual | 95.4444 | NO, it is the wrong type for the card setting | None if the card can be set to the probe's curve. If not, one 385-curve probe | Match card curve and probe, recalibrate |
| 21 | T\_EXH\_PRE | OOT | Fit residual | 117.695 | YES | One Type K thermocouple, same type | Replace thermocouple, recalibrate |
| CH 3  P\_OIL\_GAL  oil pressure, main gallery |   |   |   |   |   |   |   |
| What is wrong |   | The transducer (S/N 2203117) has mechanical hysteresis. It gives a different answer at the same pressure depending on whether pressure is rising or falling. |   |   |   |   |   |
| What in the data shows it |   | • At 60 psig it reads 0.57 psi higher coming down than going up. That is 76 % of tolerance; the limit is 50 %.<br>• Both cycles draw the same loop (0.51 and 0.57 psi at 60 psig; repeatability 4 %), so it is not noise or a leak. The loop narrows toward each end (0.1 psi at zero), and the top point … |   |   |   |   |   |
| Is it the sensor? |   | Yes. The port was drained and the transducer was exercised three times to 150 psig before run 1, so trapped oil and first-cycle set are already ruled out as far as they can be in place. |   |   |   |   |   |
| To get it back |   | 1. Before buying: take the transducer off the block adapter, connect it directly to the pressure controller and run one up-and-down cycle. If the loop is gone, the adapter or port is at fault and no sensor is needed. The loop is expected to stay.<br>2. Replace the transducer. Clean the adapter and … |   |   |   |   |   |
| Runs since August |   | Not out of tolerance, so no review is required. Allow for up to 0.57 psi between rising and falling pressure if it matters to a result. |   |   |   |   |   |
| CH 9  P\_INT\_MAN  intake manifold absolute pressure |   |   |   |   |   |   |   |
| What is wrong |   | The DAQ input runs out of range before the sensor does. The input is set to ±5 V and the sensor now needs about 5.04 V at 50 psia. Above about 49.6 psia the channel stays at 50.14 whatever the pressure does. |   |   |   |   |   |
| What in the data shows it |   | • Both 50 psia points read exactly 5.0000 V, in both cycles, at slightly different pressures (49.994 and 50.003 psia). Every other step differs between cycles.<br>• The 20 points below 50 psia fit a straight line to 0.02 psi (8 % of tolerance). Put the two clipped points in and the fit residual is … |   |   |   |   |   |
| Is it the sensor? |   | No, not for this hold. Do not buy one. Separately, its output has crept up at every visit, and by 1.0 % since August, against 0.3 to 0.4 % in each of the two periods before. That is why it was already OOT from 30 psia up and why it has now reached the input limit. Rescaling corrects it. If it moves … |   |   |   |   |   |
| To get it back |   | 1. Set the CH 9 input to the ±10.5 V range that CH 10 and 11 already use.<br>2. With 50 psia applied, put a meter across the sensor output. It should show about 5.04 V. If it stops at 5.000 V on the meter too, the sensor amplifier is the limit, not the DAQ. Tell us before going further.<br>3. … |   |   |   |   |   |
| Runs since August |   | OOT. The errors are on the OOT errors sheet. Treat any reading at or near 50.14 psia as "49.6 psia or more", not as a measurement. |   |   |   |   |   |
| CH 13  P\_EXH\_BK  exhaust back pressure, turbine out |   |   |   |   |   |   |   |
| What is wrong |   | The transmitter (S/N K60215) has been heat damaged and is no longer linear. The pigtail that keeps exhaust heat away from it is missing and the sensor is screwed straight into the pipe bung. |   |   |   |   |   |
| What in the data shows it |   | • The error is a bow: +0.07 psi at zero, +0.28 to +0.30 at 9 psig, +0.10 at 15 psig. A straight line still leaves 0.16 psi, 104 % of tolerance.<br>• The bow is the same in both cycles and both directions (repeatability 4 %, hysteresis 11 %), so it is a permanent change in the sensor, not a … |   |   |   |   |   |
| Is it the sensor? |   | Yes, but the sensor alone is not the fix. A new one without the pigtail will fail the same way. |   |   |   |   |   |
| To get it back |   | 1. Fit a pigtail on the sensor line, as on CH 14.<br>2. Replace the transmitter, 0-15 psig, 4-20 mA.<br>3. Calibrate, two cycles, before release. |   |   |   |   |   |
| Runs since August |   | OOT. The errors are on the OOT errors sheet. If the cell log shows when the pigtail came off, the error most likely started after that. |   |   |   |   |   |
| CH 20  T\_INT\_AIR  intake air temperature |   |   |   |   |   |   |   |
| What is wrong |   | The probe fitted on 18 Nov 2025 (S/N 25-1187) does not follow the 385 curve the RTD card is set for. The data match a 3916-curve Pt100. The probe is not defective; probe and card setting do not match. |   |   |   |   |   |
| What in the data shows it |   | • The error grows in step with temperature: +1.0 °F at 80, +2.5 to +2.8 at 180, +4.4 at 280. That is 1.7 % of the temperature above 32 °F, and close to nothing at 32 °F, where every Pt100 is 100 ohm.<br>• A 3916-curve probe read through a 385 card should show just that. Calculated error: +0.8, +2.5 … |   |   |   |   |   |
| Is it the sensor? |   | No fault in the sensor. It is the wrong type for the present setting. |   |   |   |   |   |
| To get it back |   | 1. Confirm the curve with the supplier of S/N 25-1187, or measure its resistance at 280 °F: about 153.6 ohm for 3916, 152.8 ohm for 385. A 3911 curve fits nearly as well as 3916, so get the figure before changing the setting.<br>2. If the card offers that curve on CH 20, select it. Nothing to buy. … |   |   |   |   |   |
| Runs since August |   | OOT, but this error belongs to the new probe. It applies to runs from 18 Nov 2025. Runs before that used the old probe, last checked good on 15 Aug 2025 and not checked again at removal. |   |   |   |   |   |
| CH 21  T\_EXH\_PRE  exhaust temperature, turbine in |   |   |   |   |   |   |   |
| What is wrong |   | The thermocouple (S/N KX-2502) has lost output from high-temperature service. It reads low, and more so the hotter it gets. |   |   |   |   |   |
| What in the data shows it |   | • Error is -1.4 °F at 400, -5.1 at 800, -9.7 at 1000 and -15.5 at 1200 (172 % of tolerance). The loss grows from 0.4 % to 1.3 % of temperature, so an offset cannot correct it: it leaves +4.7 °F at 400 (118 %) and -9.6 °F at 1200 (106 %).<br>• CH 22 is the same type, was fitted at the same visit in … |   |   |   |   |   |
| Is it the sensor? |   | Yes. |   |   |   |   |   |
| To get it back |   | 1. Put a Type K simulator on the CH 21 leads with the thermocouple disconnected. If the DAQ reads right, the wiring and card are good and only the thermocouple is needed. That is the expected result.<br>2. Replace the thermocouple: Type K, 1/8 in. grounded, Inconel. Check that the new tip is … |   |   |   |   |   |
| Runs since August |   | OOT from about 1000 °F up. The errors are on the OOT errors sheet. In August it was -3.8 °F at 1200, so the error grew during the period. |   |   |   |   |   |

**Sheet: Held evidence**

| Held channels: the data behind each finding |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Tables are live links to Points. |   |   |   |   |   |   |   |   |
| CH 3. Error going up and coming down, psi |   |   |   |   |   |   |   |   |
| Nominal, psig | Cycle 1 up | Cycle 1 down | Cycle 1 loop | Cycle 2 up | Cycle 2 down | Cycle 2 loop | CH 4 cycle 1 loop | CH 4 cycle 2 loop |
| 0 | 0.0461 | 0.1212 | 0.0751 | 0.0198 | 0.14 | 0.1202 | 0.005 | 0.0249 |
| 30 | -0.1191 | 0.2603 | 0.3794 | -0.1216 | 0.2704 | 0.392 | 0.1397 | 0.0499 |
| 60 | -0.1803 | 0.3306 | 0.511 | -0.2116 | 0.3594 | 0.571 | 0.1197 | 0.1546 |
| 90 | -0.1664 | 0.3445 | 0.5109 | -0.1676 | 0.3282 | 0.4958 | 0.1197 | 0.0948 |
| 120 | -0.046 | 0.2533 | 0.2993 | -0.0622 | 0.2709 | 0.3331 | 0.1099 | 0.0848 |
| 150 | 0.1132 | 0.1132 | top point | 0.1045 | 0.1045 | top point | top point | top point |
| CH 4 loops are at 0, 40, 80, 120 and 160 psig. Tolerance: CH 3 ±0.75 psi, CH 4 ±2.0 psi. |   |   |   |   |   |   |   |   |
| CH 9. Clipping at 5.000 V |   |   |   |   |   |   |   |   |
| Reference, psia | Raw, V | Error, psi | Error if not clipped, psi | Left after fit to unclipped, psi |   |   |   |   |
| 4.997 | 0.5066 | 0.0652 | 0.0638 | 0.0014 | Slope, 20 unclipped |   | 9.9345 |   |
| 5 | 0.5078 | 0.0742 | 0.0638 | 0.0103 | Offset, psia |   | -0.0344 |   |
| 5.002 | 0.507 | 0.0642 | 0.0638 | 0.0004 | V needed at 50 psia |   | 5.0364 |   |
| 5.007 | 0.5072 | 0.0612 | 0.0639 | -0.0026 | Clips above, psia |   | 49.6379 |   |
| 9.994 | 1.0103 | 0.1213 | 0.1129 | 0.0084 | Largest left, % tol |   | 7.7553 |   |
| 9.996 | 1.0093 | 0.1093 | 0.1129 | -0.0035 |   |   |   |   |
| 10.001 | 1.0092 | 0.1033 | 0.1129 | -0.0095 | For diagnosis only. Not for loading. |   |   |   |
| 10.004 | 1.0121 | 0.1294 | 0.1129 | 0.0163 |   |   |   |   |
| 19.992 | 2.0157 | 0.2095 | 0.211 | -0.0015 |   |   |   |   |
| 19.994 | 2.0141 | 0.1915 | 0.211 | -0.0194 |   |   |   |   |
| 19.996 | 2.0157 | 0.2055 | 0.211 | -0.0055 |   |   |   |   |
| 20.003 | 2.0174 | 0.2156 | 0.2111 | 0.0044 |   |   |   |   |
| 29.99 | 3.0205 | 0.2917 | 0.3092 | -0.0173 |   |   |   |   |
| 29.992 | 3.0227 | 0.3117 | 0.3092 | 0.0025 |   |   |   |   |
| 29.996 | 3.0225 | 0.3057 | 0.3092 | -0.0035 |   |   |   |   |
| 30.01 | 3.0237 | 0.3038 | 0.3094 | -0.0056 |   |   |   |   |
| 40 | 4.0317 | 0.426 | 0.4074 | 0.0184 |   |   |   |   |
| 40.001 | 4.0308 | 0.416 | 0.4075 | 0.0084 |   |   |   |   |
| 40.004 | 4.0304 | 0.409 | 0.4075 | 0.0015 |   |   |   |   |
| 40.013 | 4.0308 | 0.404 | 0.4076 | -0.0036 |   |   |   |   |
| 49.994 | 5 | 0.146 | 0.5056 | clipped |   |   |   |   |
| 50.003 | 5 | 0.137 | 0.5057 | clipped |   |   |   |   |
| CH 13 against CH 14. Error left after the best straight line, % of tolerance |   |   |   |   |   |   |   |   |
| % of range | CH 13 error, psi | CH 13 cycle 1 up | CH 13 cycle 2 up | CH 14 cycle 1 up | CH 14 cycle 2 up | Limit + | Limit - |   |
| 0 | 0.0673 | -58.3751 | -57.8152 | 5.7773 | 0.1844 | 50 | -50 |   |
| 20 | 0.191 | 9.6625 | 9.8138 | -4.9963 | 0.8364 | 50 | -50 |   |
| 40 | 0.2667 | 45.9298 | 43.6147 | -4.1619 | -7.9323 | 50 | -50 |   |
| 60 | 0.2809 | 41.5032 | 42.1653 | -5.3667 | -1.9787 | 50 | -50 |   |
| 80 | 0.2313 | -5.2392 | -5.8615 | -2.8071 | -6.5377 | 50 | -50 |   |
| 100 | 0.1034 | -103.71 | -103.013 | 1.3979 | 2.4263 | 50 | -50 |   |
| CH 20. Measured error against a 3916-curve Pt100 read through a 385-curve card |   |   |   |   |   |   |   |   |
| Reference, °F | Measured error, °F | Reference, °C | 3916 probe, ohm | Card reads, °F | Calculated error, °F | Measured - calculated |   |   |
| 80.03 | 0.96 | 26.6833 | 110.562 | 80.8395 | 0.8095 | 0.1505 |   |   |
| 79.95 | 1.03 | 26.6389 | 110.544 | 80.7581 | 0.8081 | 0.2219 |   |   |
| 130.11 | 1.96 | 54.5056 | 121.486 | 131.771 | 1.6607 | 0.2993 |   |   |
| 129.97 | 1.77 | 54.4278 | 121.455 | 131.628 | 1.6583 | 0.1117 |   |   |
| 179.9 | 2.53 | 82.1667 | 132.256 | 182.415 | 2.5145 | 0.0155 |   |   |
| 179.86 | 2.8 | 82.1444 | 132.247 | 182.374 | 2.5138 | 0.2862 |   |   |
| 229.98 | 3.46 | 109.989 | 142.998 | 233.361 | 3.381 | 0.079 |   |   |
| 230.01 | 3.59 | 110.006 | 143.005 | 233.392 | 3.3815 | 0.2085 |   |   |
| 280.09 | 4.41 | 137.828 | 153.656 | 284.346 | 4.2559 | 0.1541 |   |   |
| Pt100 coefficients |   |   | A | B |   |   |   |   |
| 3916 curve |   |   | 0.004 | -0 |   |   |   |   |
| 385 curve (IEC 60751) |   |   | 0.0039 | -0 |   |   |   |   |
| Published curve constants, from general reference, not from your files. Present offset (+0.1 °F) is part of the steady difference. |   |   |   |   |   |   |   |   |
| CH 21 against CH 22. Same block, same time, °F |   |   |   |   |   |   |   |   |
| Reference, °F | CH 21 error | CH 22 error | Tolerance + | Tolerance - | CH 21, % of reading | CH 21 left after offset shift |   |   |

… (9 more rows in the original file)

(5 charts on this sheet)

**Sheet: OOT errors**

| Channels found out of tolerance: error at each calibration point |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| For the review of runs since 15 Aug 2025 (TP-117 6.1). Error = reading - reference. Plus means the DAQ read high. True value = recorded value - error. Red = outside tolerance. |   |   |   |   |   |   |   |   |
| These are the errors on 12 and 13 Feb 2026. They built up, or began, some time after August, so for an older run take them as the most it is likely to be off, not as an exact correction. |   |   |   |   |   |   |   |   |
| CH 1  TQ\_DYNO  dyno torque, lb-ft |   |   |   |   |   |   |   |   |
| Rescaled in August. Reads low in size in both directions, by 0.28 % (CW) to 0.37 % (CCW) at 1000 lb-ft. Actual torque, and power worked from it, was higher than recorded. OOT from about 600 lb-ft CCW, and at 1000 lb-ft CW. |   |   |   |   |   |   |   |   |
| Nominal, lb-ft | Rotation | Cycle 1 up | Cycle 1 down | Cycle 2 up | Cycle 2 down | Mean error | Tolerance ± | Largest, % tol |
| -1000 | CCW | 3.6977 | top point | 3.6977 | top point | 3.6977 | 2.5 | 147.91 |
| -800 | CCW | 2.8714 | 3.1169 | 2.9064 | 3.2522 | 3.0367 | 2.5 | 130.087 |
| -600 | CCW | 2.2584 | 2.529 | 2.1081 | 2.5591 | 2.3637 | 2.5 | 102.363 |
| -400 | CCW | 1.5644 | 1.8299 | 1.419 | 1.9802 | 1.6984 | 2.5 | 79.2094 |
| -200 | CCW | 0.8773 | 1.1128 | 0.8973 | 1.233 | 1.0301 | 2.5 | 49.3207 |
| 0 | CCW | 0.3876 | 0.4077 | 0.4227 | 0.4227 | 0.4102 | 2.5 | 16.9074 |
| 0 | CW | 0.4377 | 0.4578 | 0.4578 | 0.4127 | 0.4415 | 2.5 | 18.3103 |
| 200 | CW | -0.1772 | -0.4227 | -0.1321 | -0.4428 | -0.2937 | 2.5 | 17.7107 |
| 400 | CW | -0.719 | -1.0597 | -0.6789 | -1.185 | -0.9106 | 2.5 | 47.399 |
| 600 | CW | -1.3179 | -1.7738 | -1.2427 | -1.8991 | -1.5584 | 2.5 | 75.9637 |
| 800 | CW | -2.2364 | -2.4669 | -2.041 | -2.3367 | -2.2703 | 2.5 | 98.6776 |
| 1000 | CW | -2.8373 | top point | -2.8524 | top point | -2.8449 | 2.5 | 114.095 |
| CH 6  P\_FUEL\_RAIL  fuel rail pressure (GDI), psig |   |   |   |   |   |   |   |   |
| Rescaled in August. Reads high in proportion to pressure, about 0.7 %. OOT from about 4000 psig. |   |   |   |   |   |   |   |   |
| Nominal, psig |   | Cycle 1 up | Cycle 1 down | Cycle 2 up | Cycle 2 down | Mean error | Tolerance ± | Largest, % tol |
| 0 |   | 3.0861 | 3.7728 | 1.6815 | 1.5879 | 2.5321 | 25 | 15.091 |
| 1000 |   | 7.3483 | 9.7516 | 9.0025 | 9.1898 | 8.8231 | 25 | 39.0065 |
| 2000 |   | 14.5693 | 14.6941 | 14.1011 | 16.1611 | 14.8814 | 25 | 64.6444 |
| 3000 |   | 20.2672 | 22.0776 | 18.9875 | 21.9839 | 20.8291 | 25 | 88.3103 |
| 4000 |   | 27.9564 | 28.5183 | 25.8964 | 28.9864 | 27.8394 | 25 | 115.946 |
| 5000 |   | 34.0914 | top point | 35.2775 | top point | 34.6844 | 25 | 141.11 |
| CH 9  P\_INT\_MAN  intake manifold absolute pressure, psia |   |   |   |   |   |   |   |   |
| HELD. Rescaled in August. OOT from 30 psia to the clipping point. The +0.14 at 50 psia is not a real error: the input is clipped. Any reading at or near 50.14 means 49.6 psia or more. Without clipping the error at 50 would be about +0.51. |   |   |   |   |   |   |   |   |
| Nominal, psia |   | Cycle 1 up | Cycle 1 down | Cycle 2 up | Cycle 2 down | Mean error | Tolerance ± | Largest, % tol |
| 5 |   | 0.0642 | 0.0742 | 0.0612 | 0.0652 | 0.0662 | 0.25 | 29.6998 |
| 10 |   | 0.1033 | 0.1213 | 0.1093 | 0.1294 | 0.1158 | 0.25 | 51.7549 |
| 20 |   | 0.1915 | 0.2095 | 0.2055 | 0.2156 | 0.2055 | 0.25 | 86.2227 |
| 30 |   | 0.2917 | 0.3117 | 0.3038 | 0.3057 | 0.3032 | 0.25 | 124.691 |
| 40 |   | 0.404 | 0.426 | 0.409 | 0.416 | 0.4137 | 0.25 | 170.406 |
| 50 |   | 0.146 | top point | 0.137 | top point | 0.1415 | 0.25 | 58.4 |
| CH 13  P\_EXH\_BK  exhaust back pressure, turbine out, psig |   |   |   |   |   |   |   |   |
| HELD. August: worst 47 %, left as found. OOT through the whole range except the two ends. Start date unknown; look for the date the pigtail was removed. |   |   |   |   |   |   |   |   |
| Nominal, psig |   | Cycle 1 up | Cycle 1 down | Cycle 2 up | Cycle 2 down | Mean error | Tolerance ± | Largest, % tol |
| 0 |   | 0.0673 | 0.0699 | 0.0682 | 0.0668 | 0.068 | 0.15 | 46.5861 |
| 3 |   | 0.191 | 0.1992 | 0.1912 | 0.2046 | 0.1965 | 0.15 | 136.412 |
| 6 |   | 0.2667 | 0.2805 | 0.2632 | 0.28 | 0.2726 | 0.15 | 187.018 |
| 9 |   | 0.2809 | 0.298 | 0.282 | 0.2974 | 0.2896 | 0.15 | 198.671 |
| 12 |   | 0.2313 | 0.2447 | 0.2303 | 0.2458 | 0.238 | 0.15 | 163.874 |
| 15 |   | 0.1034 | top point | 0.1045 | top point | 0.104 | 0.15 | 69.6584 |
| CH 17  T\_OIL\_SUMP  oil temperature, sump, °F |   |   |   |   |   |   |   |   |
| Rescaled in August. Reads low by 2.5 to 2.8 °F at every temperature. |   |   |   |   |   |   |   |   |
| Nominal, °F |   | Up | Down |   |   | Mean error | Tolerance ± | Largest, % tol |
| 80 |   | -2.61 | -2.53 |   |   | -2.57 | 2 | 130.5 |
| 130 |   | -2.55 | -2.47 |   |   | -2.51 | 2 | 127.5 |
| 180 |   | -2.58 | -2.63 |   |   | -2.605 | 2 | 131.5 |
| 230 |   | -2.82 | -2.68 |   |   | -2.75 | 2 | 141 |
| 280 |   | -2.81 | top point |   |   | -2.81 | 2 | 140.5 |
| CH 20  T\_INT\_AIR  intake air temperature, °F |   |   |   |   |   |   |   |   |
| HELD. Applies only to runs from 18 Nov 2025, when this probe was fitted. Earlier runs used the old probe (27 % of tolerance in August). At 80 to 130 °F the error is +1 to +2 °F, inside tolerance; OOT from 180 °F up. |   |   |   |   |   |   |   |   |
| Nominal, °F |   | Up | Down |   |   | Mean error | Tolerance ± | Largest, % tol |
| 80 |   | 0.96 | 1.03 |   |   | 0.995 | 2 | 51.5 |
| 130 |   | 1.96 | 1.77 |   |   | 1.865 | 2 | 98 |
| 180 |   | 2.53 | 2.8 |   |   | 2.665 | 2 | 140 |
| 230 |   | 3.46 | 3.59 |   |   | 3.525 | 2 | 179.5 |

… (10 more rows in the original file)

**Sheet: Points**

| Point-by-point errors, all 21 channels |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to O are the data file values, unchanged, sorted by channel. The one VOID reading is the last line of CH 5, greyed. Error = raw x slope + offset - reference (TP-117 2.1), present coefficients. Torque reference = lb on hanger x arm x local g / standard g. Filter on column B for one channel. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| RUN | CH | TAG | CYCLE | ROT. | STEP | UP/DN | NOMINAL | REF | REF UNIT | RAW | RAW UNIT | INDICATED | READ AT | FLAG | Reference, eng. units |
| R01 | 1 | TQ\_DYNO | 1 | CW | 1 | U | 0 | 0 | lb | 0.0026 | mV/V | 0.44 | 2026-02-12 08:41 |   | 0 |
| R01 | 1 | TQ\_DYNO | 1 | CW | 2 | U | 50 | 50.001 | lb | 0.4004 | mV/V | 199.79 | 2026-02-12 08:44 |   | 199.964 |
| R01 | 1 | TQ\_DYNO | 1 | CW | 3 | U | 100 | 100 | lb | 0.7984 | mV/V | 399.2 | 2026-02-12 08:47 |   | 399.919 |
| R01 | 1 | TQ\_DYNO | 1 | CW | 4 | U | 150 | 150.002 | lb | 1.1963 | mV/V | 598.57 | 2026-02-12 08:50 |   | 599.887 |
| R01 | 1 | TQ\_DYNO | 1 | CW | 5 | U | 200 | 200 | lb | 1.5935 | mV/V | 797.6 | 2026-02-12 08:53 |   | 799.838 |
| R01 | 1 | TQ\_DYNO | 1 | CW | 6 | U | 250 | 250 | lb | 1.9914 | mV/V | 996.96 | 2026-02-12 08:56 |   | 999.798 |
| R01 | 1 | TQ\_DYNO | 1 | CW | 7 | D | 200 | 200 | lb | 1.593 | mV/V | 797.37 | 2026-02-12 08:59 |   | 799.838 |
| R01 | 1 | TQ\_DYNO | 1 | CW | 8 | D | 150 | 150.002 | lb | 1.1954 | mV/V | 598.11 | 2026-02-12 09:02 |   | 599.887 |
| R01 | 1 | TQ\_DYNO | 1 | CW | 9 | D | 100 | 100 | lb | 0.7977 | mV/V | 398.86 | 2026-02-12 09:05 |   | 399.919 |
| R01 | 1 | TQ\_DYNO | 1 | CW | 10 | D | 50 | 50.001 | lb | 0.3999 | mV/V | 199.54 | 2026-02-12 09:08 |   | 199.964 |
| R01 | 1 | TQ\_DYNO | 1 | CW | 11 | D | 0 | 0 | lb | 0.0026 | mV/V | 0.46 | 2026-02-12 09:11 |   | 0 |
| R02 | 1 | TQ\_DYNO | 1 | CCW | 1 | U | 0 | 0 | lb | 0.0024 | mV/V | 0.39 | 2026-02-12 09:22 |   | 0 |
| R02 | 1 | TQ\_DYNO | 1 | CCW | 2 | U | -50 | -50.001 | lb | -0.3957 | mV/V | -199.09 | 2026-02-12 09:25 |   | -199.964 |
| R02 | 1 | TQ\_DYNO | 1 | CCW | 3 | U | -100 | -100 | lb | -0.7933 | mV/V | -398.35 | 2026-02-12 09:28 |   | -399.919 |
| R02 | 1 | TQ\_DYNO | 1 | CCW | 4 | U | -150 | -150.002 | lb | -1.191 | mV/V | -597.63 | 2026-02-12 09:31 |   | -599.887 |
| R02 | 1 | TQ\_DYNO | 1 | CCW | 5 | U | -200 | -200 | lb | -1.5889 | mV/V | -796.97 | 2026-02-12 09:34 |   | -799.838 |
| R02 | 1 | TQ\_DYNO | 1 | CCW | 6 | U | -250 | -250 | lb | -1.9863 | mV/V | -996.1 | 2026-02-12 09:37 |   | -999.798 |
| R02 | 1 | TQ\_DYNO | 1 | CCW | 7 | D | -200 | -200 | lb | -1.5884 | mV/V | -796.72 | 2026-02-12 09:40 |   | -799.838 |
| R02 | 1 | TQ\_DYNO | 1 | CCW | 8 | D | -150 | -150.002 | lb | -1.1905 | mV/V | -597.36 | 2026-02-12 09:43 |   | -599.887 |
| R02 | 1 | TQ\_DYNO | 1 | CCW | 9 | D | -100 | -100 | lb | -0.7928 | mV/V | -398.09 | 2026-02-12 09:46 |   | -399.919 |
| R02 | 1 | TQ\_DYNO | 1 | CCW | 10 | D | -50 | -50.001 | lb | -0.3952 | mV/V | -198.85 | 2026-02-12 09:49 |   | -199.964 |
| R02 | 1 | TQ\_DYNO | 1 | CCW | 11 | D | 0 | 0 | lb | 0.0025 | mV/V | 0.41 | 2026-02-12 09:52 |   | 0 |
| R03 | 1 | TQ\_DYNO | 2 | CW | 1 | U | 0 | 0 | lb | 0.0026 | mV/V | 0.46 | 2026-02-12 10:03 |   | 0 |
| R03 | 1 | TQ\_DYNO | 2 | CW | 2 | U | 50 | 50.001 | lb | 0.4005 | mV/V | 199.83 | 2026-02-12 10:06 |   | 199.964 |
| R03 | 1 | TQ\_DYNO | 2 | CW | 3 | U | 100 | 100 | lb | 0.7985 | mV/V | 399.24 | 2026-02-12 10:09 |   | 399.919 |
| R03 | 1 | TQ\_DYNO | 2 | CW | 4 | U | 150 | 150.002 | lb | 1.1964 | mV/V | 598.64 | 2026-02-12 10:12 |   | 599.887 |
| R03 | 1 | TQ\_DYNO | 2 | CW | 5 | U | 200 | 200 | lb | 1.5939 | mV/V | 797.8 | 2026-02-12 10:15 |   | 799.838 |
| R03 | 1 | TQ\_DYNO | 2 | CW | 6 | U | 250 | 250 | lb | 1.9913 | mV/V | 996.95 | 2026-02-12 10:18 |   | 999.798 |
| R03 | 1 | TQ\_DYNO | 2 | CW | 7 | D | 200 | 200 | lb | 1.5933 | mV/V | 797.5 | 2026-02-12 10:21 |   | 799.838 |
| R03 | 1 | TQ\_DYNO | 2 | CW | 8 | D | 150 | 150.002 | lb | 1.1951 | mV/V | 597.99 | 2026-02-12 10:24 |   | 599.887 |
| R03 | 1 | TQ\_DYNO | 2 | CW | 9 | D | 100 | 100 | lb | 0.7974 | mV/V | 398.73 | 2026-02-12 10:27 |   | 399.919 |
| R03 | 1 | TQ\_DYNO | 2 | CW | 10 | D | 50 | 50.001 | lb | 0.3999 | mV/V | 199.52 | 2026-02-12 10:30 |   | 199.964 |
| R03 | 1 | TQ\_DYNO | 2 | CW | 11 | D | 0 | 0 | lb | 0.0025 | mV/V | 0.41 | 2026-02-12 10:33 |   | 0 |
| R04 | 1 | TQ\_DYNO | 2 | CCW | 1 | U | 0 | 0 | lb | 0.0025 | mV/V | 0.42 | 2026-02-12 10:44 |   | 0 |
| R04 | 1 | TQ\_DYNO | 2 | CCW | 2 | U | -50 | -50.001 | lb | -0.3956 | mV/V | -199.07 | 2026-02-12 10:47 |   | -199.964 |
| R04 | 1 | TQ\_DYNO | 2 | CCW | 3 | U | -100 | -100 | lb | -0.7936 | mV/V | -398.5 | 2026-02-12 10:50 |   | -399.919 |
| R04 | 1 | TQ\_DYNO | 2 | CCW | 4 | U | -150 | -150.002 | lb | -1.1913 | mV/V | -597.78 | 2026-02-12 10:53 |   | -599.887 |
| R04 | 1 | TQ\_DYNO | 2 | CCW | 5 | U | -200 | -200 | lb | -1.5888 | mV/V | -796.93 | 2026-02-12 10:56 |   | -799.838 |
| R04 | 1 | TQ\_DYNO | 2 | CCW | 6 | U | -250 | -250 | lb | -1.9863 | mV/V | -996.1 | 2026-02-12 10:59 |   | -999.798 |
| R04 | 1 | TQ\_DYNO | 2 | CCW | 7 | D | -200 | -200 | lb | -1.5881 | mV/V | -796.59 | 2026-02-12 11:02 |   | -799.838 |
| R04 | 1 | TQ\_DYNO | 2 | CCW | 8 | D | -150 | -150.002 | lb | -1.1904 | mV/V | -597.33 | 2026-02-12 11:05 |   | -599.887 |
| R04 | 1 | TQ\_DYNO | 2 | CCW | 9 | D | -100 | -100 | lb | -0.7925 | mV/V | -397.94 | 2026-02-12 11:08 |   | -399.919 |
| R04 | 1 | TQ\_DYNO | 2 | CCW | 10 | D | -50 | -50.001 | lb | -0.3949 | mV/V | -198.73 | 2026-02-12 11:11 |   | -199.964 |
| R04 | 1 | TQ\_DYNO | 2 | CCW | 11 | D | 0 | 0 | lb | 0.0025 | mV/V | 0.42 | 2026-02-12 11:14 |   | 0 |
| R05 | 3 | P\_OIL\_GAL | 1 |   | 1 | U | 0 | 0 | psig | 0.4974 | V | 0.046 | 2026-02-12 13:05 |   | 0 |
| R05 | 3 | P\_OIL\_GAL | 1 |   | 2 | U | 30 | 29.99 | psig | 1.2913 | V | 29.871 | 2026-02-12 13:06 |   | 29.99 |
| R05 | 3 | P\_OIL\_GAL | 1 |   | 3 | U | 60 | 59.97 | psig | 2.0877 | V | 59.79 | 2026-02-12 13:07 |   | 59.97 |
| R05 | 3 | P\_OIL\_GAL | 1 |   | 4 | U | 90 | 89.98 | psig | 2.8869 | V | 89.814 | 2026-02-12 13:08 |   | 89.98 |
| R05 | 3 | P\_OIL\_GAL | 1 |   | 5 | U | 120 | 120 | psig | 3.6892 | V | 119.954 | 2026-02-12 13:09 |   | 120 |
| R05 | 3 | P\_OIL\_GAL | 1 |   | 6 | U | 150 | 150 | psig | 4.492 | V | 150.113 | 2026-02-12 13:10 |   | 150 |
| R05 | 3 | P\_OIL\_GAL | 1 |   | 7 | D | 120 | 119.99 | psig | 3.6969 | V | 120.243 | 2026-02-12 13:11 |   | 119.99 |
| R05 | 3 | P\_OIL\_GAL | 1 |   | 8 | D | 90 | 89.95 | psig | 2.8997 | V | 90.294 | 2026-02-12 13:12 |   | 89.95 |
| R05 | 3 | P\_OIL\_GAL | 1 |   | 9 | D | 60 | 60 | psig | 2.1021 | V | 60.331 | 2026-02-12 13:13 |   | 60 |
| R05 | 3 | P\_OIL\_GAL | 1 |   | 10 | D | 30 | 29.99 | psig | 1.3014 | V | 30.25 | 2026-02-12 13:14 |   | 29.99 |
| R05 | 3 | P\_OIL\_GAL | 1 |   | 11 | D | 0 | 0 | psig | 0.4994 | V | 0.121 | 2026-02-12 13:15 |   | 0 |
| R06 | 3 | P\_OIL\_GAL | 2 |   | 1 | U | 0 | 0 | psig | 0.4967 | V | 0.02 | 2026-02-12 13:18 |   | 0 |
| R06 | 3 | P\_OIL\_GAL | 2 |   | 2 | U | 30 | 30 | psig | 1.2915 | V | 29.878 | 2026-02-12 13:19 |   | 30 |

… (324 more rows and more columns in the original file)

**Sheet: Fit**

| Section 5 fit and disposition logic |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pressure and torque: least-squares line, reference on raw, all valid points. Temperature: slope 1, offset = present offset - mean error. Worked for every channel, including those not rescaled (TP-117 4.1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CH | Tag | Valid points | Mean error | Units | Fitted slope (6 dp) | Fitted offset (6 dp) | Worst % tol | Hyst. % tol | Repeat. % tol | Fit resid. % tol | Condition (4.3) | As-found (4.2) | Disposition (6) | Feb 2025 % tol | Aug 2025 % tol |
| 1 | TQ\_DYNO | 44 | 0.3976 | lb-ft | 502.718 | -1.2417 | 147.91 | -26.2558 | 7.8166 | 13.3362 | OK | OOT | R | -57 | -72 |
| 3 | P\_OIL\_GAL | 22 | 0.0858 | psig | 37.5588 | -18.7057 | 47.9234 | 76.1368 | -4.1694 | -39.392 | FAIL | IN | H | 31 | 54 |
| 4 | P\_OIL\_PMP | 22 | 0.3468 | psig | 49.8135 | -25.3167 | 26.4669 | 7.7316 | -3.4895 | 5.4288 | OK | IN | A | 12 | 19 |
| 5 | P\_FUEL\_SUP | 22 | -0.0789 | psig | 6.2611 | -24.9372 | -28.1887 | 12.9066 | -4.253 | -8.6273 | OK | IN | A | 41 | -62 |
| 6 | P\_FUEL\_RAIL | 22 | 16.7722 | psig | 310.155 | -1241.06 | 141.11 | 12.3601 | -8.7395 | -9.5538 | OK | OOT | R | 88 | 79 |
| 7 | P\_COOL\_IN | 22 | -0.1124 | psig | 3.1317 | -12.4637 | -29.2477 | 9.8848 | -4.3161 | 6.2068 | OK | IN | A | -21 | -24 |
| 8 | P\_COOL\_OUT | 22 | 0.3653 | psig | 3.1221 | -12.8239 | 77.2928 | 9.5189 | -2.4739 | -5.1086 | OK | IN | R | 61 | 43 |
| 9 | P\_INT\_MAN | 22 | 0.2137 | psia | 9.9736 | -0.0946 | 170.406 | 8.8115 | 5.6205 | -91.9416 | FAIL | OOT | H | 68 | 83 |
| 10 | P\_CAC\_OUT | 22 | 0.0518 | psig | 4.989 | -0.0134 | 31.9423 | 13.3812 | 6.9902 | 8.8631 | OK | IN | A | 71 | 17 |
| 11 | P\_INL\_REST | 22 | 0.0131 | inH2O | 3.9919 | 0.05 | 22.0097 | 12.9089 | 7.9565 | 8.5861 | OK | IN | A | 11 | 16 |
| 12 | P\_CRANK | 22 | 0.0842 | inH2O | 2.505 | -30.146 | 31.447 | 14.0826 | 4.4434 | -9.8727 | OK | IN | A | 37 | 56 |
| 13 | P\_EXH\_BK | 22 | 0.203 | psig | 0.9332 | -3.8586 | 198.671 | 11.3742 | 3.6112 | -103.71 | FAIL | OOT | H | 66 | 47 |
| 14 | P\_EXH\_AT | 22 | -0.0174 | psig | 0.3142 | -1.2509 | -67.8078 | 11.2761 | -7.4933 | -7.9323 | OK | IN | R | -39 | -58 |
| 15 | T\_COOL\_IN | 9 | 0.4056 | degF | 1 | -0.7056 | 26.5 | 10.5 | n/a | 6.2222 | OK | IN | A | 13 | 18 |
| 16 | T\_COOL\_OUT | 9 | -0.5811 | degF | 1 | 0.7811 | -37.5 | 13.5 | n/a | 9.5556 | OK | IN | A | -19 | -26 |
| 17 | T\_OIL\_SUMP | 9 | -2.6311 | degF | 1 | 3.2311 | -141 | 7 | n/a | -9.4444 | OK | OOT | R | -47 | -76 |
| 18 | T\_OIL\_GAL | 9 | 0.2856 | degF | 1 | -0.2856 | 23 | 9 | n/a | -10.7778 | OK | IN | A | 12 | 14 |
| 19 | T\_FUEL | 9 | 1.4278 | degF | 1 | -1.8278 | 77 | 8.5 | n/a | -5.8889 | OK | IN | R | 59 | 38 |
| 20 | T\_INT\_AIR | 9 | 2.5011 | degF | 1 | -2.4011 | 220.5 | 13.5 | n/a | 95.4444 | FAIL | OOT | H | 24 | 27 |
| 21 | T\_EXH\_PRE | 9 | -5.9278 | degF | 1 | 6.7278 | -172.042 | 14.6569 | n/a | 117.695 | FAIL | OOT | H | -134 | -42 |
| 22 | T\_EXH\_POST | 9 | 1.4756 | degF | 1 | -1.4756 | 31.3581 | -4.8013 | n/a | -13.1389 | OK | IN | A | -112 | 22 |
| Last column is a check: the recalculated reading should agree with what the DAQ showed to within its display rounding (half of the last digit). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Scaling file**

| Scaling file, as written to the CSV |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All 25 channels, TP-117 section 8. Columns A to H are the file contents. CH 2, 23, 24 and 25 go back exactly as exported. |   |   |   |   |   |   |   |   |   |   |
| CH | TAG | UNITS | RAW\_UNITS | SLOPE | OFFSET | CAL\_DATE | CAL\_STATUS | Slope change | Offset change | Comment |
| 1 | TQ\_DYNO | lb-ft | mV/V | 502.718 | -1.2417 | 2026-02-13 | R | 1.6531 | -0.4017 | Rescaled |
| 2 | N\_DYNO | rpm | Hz | 1 | 0 | 2025-10-03 | A | 0 | 0 | Not in this visit, as exported |
| 3 | P\_OIL\_GAL | psig | V | 37.5675 | -18.64 | 2025-08-15 | H | 0 | 0 | Held: present coefficients and date kept |
| 4 | P\_OIL\_PMP | psig | V | 49.895 | -25.16 | 2026-02-13 | A | 0 | 0 | Accepted, coefficients unchanged |
| 5 | P\_FUEL\_SUP | psig | mA | 6.2544 | -24.94 | 2026-02-13 | A | 0 | 0 | Accepted, coefficients unchanged |
| 6 | P\_FUEL\_RAIL | psig | mA | 310.155 | -1241.06 | 2026-02-13 | R | -1.9698 | 5.5443 | Rescaled |
| 7 | P\_COOL\_IN | psig | mA | 3.1284 | -12.54 | 2026-02-13 | A | 0 | 0 | Accepted, coefficients unchanged |
| 8 | P\_COOL\_OUT | psig | mA | 3.1221 | -12.8239 | 2026-02-13 | R | -0.001 | -0.3539 | Rescaled |
| 9 | P\_INT\_MAN | psia | V | 10.032 | -0.02 | 2025-08-15 | H | 0 | 0 | Held: present coefficients and date kept |
| 10 | P\_CAC\_OUT | psig | V | 4.993 | 0.02 | 2026-02-13 | A | 0 | 0 | Accepted, coefficients unchanged |
| 11 | P\_INL\_REST | inH2O | V | 4.0036 | 0.01 | 2026-02-13 | A | 0 | 0 | Accepted, coefficients unchanged |
| 12 | P\_CRANK | inH2O | mA | 2.504 | -30.05 | 2026-02-13 | A | 0 | 0 | Accepted, coefficients unchanged |
| 13 | P\_EXH\_BK | psig | mA | 0.9397 | -3.73 | 2025-08-15 | H | 0 | 0 | Held: present coefficients and date kept |
| 14 | P\_EXH\_AT | psig | mA | 0.3142 | -1.2509 | 2026-02-13 | R | 0.002 | -0.0049 | Rescaled |
| 15 | T\_COOL\_IN | degF | degF | 1 | -0.3 | 2026-02-13 | A | 0 | 0 | Accepted, coefficients unchanged |
| 16 | T\_COOL\_OUT | degF | degF | 1 | 0.2 | 2026-02-13 | A | 0 | 0 | Accepted, coefficients unchanged |
| 17 | T\_OIL\_SUMP | degF | degF | 1 | 3.2311 | 2026-02-13 | R | 0 | 2.6311 | Rescaled |
| 18 | T\_OIL\_GAL | degF | degF | 1 | 0 | 2026-02-13 | A | 0 | 0 | Accepted, coefficients unchanged |
| 19 | T\_FUEL | degF | degF | 1 | -1.8278 | 2026-02-13 | R | 0 | -1.4278 | Rescaled |
| 20 | T\_INT\_AIR | degF | degF | 1 | 0.1 | 2025-08-15 | H | 0 | 0 | Held: present coefficients and date kept |
| 21 | T\_EXH\_PRE | degF | degF | 1 | 0.8 | 2025-08-15 | H | 0 | 0 | Held: present coefficients and date kept |
| 22 | T\_EXH\_POST | degF | degF | 1 | 0 | 2026-02-13 | A | 0 | 0 | Accepted, coefficients unchanged |
| 23 | P\_BARO | inHg | V | 1.6 | 24 | 2025-10-03 | A | 0 | 0 | Not in this visit, as exported |
| 24 | RH\_INL | %RH | V | 10 | 0 | 2025-10-03 | R | 0 | 0 | Not in this visit, as exported |
| 25 | FF\_MASS | lb/h | mA | 18.75 | -75 | 2025-11-19 | A | 0 | 0 | Not in this visit, as exported |

**Sheet: Standards**

| Standards check (TP-117 3.1) |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Expanded uncertainty (k=2) must be no more than one quarter of the tolerance at the point of use. Checked at the point where the ratio is worst. All certificates were in date on 12 and 13 Feb 2026. |   |   |   |   |   |   |   |   |   |
| CH | Tag | Standard | Cert due | Point | Uncertainty | Quarter of tolerance | % of limit used | 3.1 met? | Range covers the points? |
| 1 | TQ\_DYNO | DS-014, DS-015 | 2026-09-30 | 1000 | 0.2236 | 0.625 | 35.7728 | Yes | Yes |
| 3 | P\_OIL\_GAL | DS-022 | 2026-07-17 | 150 | 0.034 | 0.1875 | 18.1333 | Yes | Yes |
| 4 | P\_OIL\_PMP | DS-022 | 2026-07-17 | 200 | 0.044 | 0.5 | 8.8 | Yes | Yes |
| 5 | P\_FUEL\_SUP | DS-022 | 2026-07-17 | 100 | 0.024 | 0.125 | 19.2 | Yes | Yes |
| 6 | P\_FUEL\_RAIL | DS-009 | 2027-01-22 | 5000 | 1 | 6.25 | 16 | Yes | Yes |
| 7 | P\_COOL\_IN | DS-022 | 2026-07-17 | 50 | 0.014 | 0.125 | 11.2 | Yes | Yes |
| 8 | P\_COOL\_OUT | DS-022 | 2026-07-17 | 50 | 0.014 | 0.125 | 11.2 | Yes | Yes |
| 9 | P\_INT\_MAN | DS-022 | 2026-07-17 | 50 | 0.014 | 0.0625 | 22.4 | Yes | Yes |
| 10 | P\_CAC\_OUT | DS-022 | 2026-07-17 | 50 | 0.014 | 0.0625 | 22.4 | Yes | Yes |
| 11 | P\_INL\_REST | DS-023 | 2026-07-17 | 40 | 0.055 | 0.1 | 55 | Yes | Yes |
| 12 | P\_CRANK | DS-023 | 2026-07-17 | 20 | 0.055 | 0.1 | 55 | Yes | Yes |
| 13 | P\_EXH\_BK | DS-022 | 2026-07-17 | 15 | 0.007 | 0.0375 | 18.6667 | Yes | Yes |
| 14 | P\_EXH\_AT | DS-023 | 2026-07-17 | 5 | 0.002 | 0.0125 | 16 | Not shown | NO: DS-023 is ±3 psi, points go to 5 psig |
| 15 | T\_COOL\_IN | DS-031 | 2026-05-08 | 280 | 0.25 | 0.5 | 50 | Yes | Yes |
| 16 | T\_COOL\_OUT | DS-031 | 2026-05-08 | 280 | 0.25 | 0.5 | 50 | Yes | Yes |
| 17 | T\_OIL\_SUMP | DS-031 | 2026-05-08 | 280 | 0.25 | 0.5 | 50 | Yes | Yes |
| 18 | T\_OIL\_GAL | DS-031 | 2026-05-08 | 280 | 0.25 | 0.5 | 50 | Yes | Yes |
| 19 | T\_FUEL | DS-031 | 2026-05-08 | 280 | 0.25 | 0.5 | 50 | Yes | Yes |
| 20 | T\_INT\_AIR | DS-031 | 2026-05-08 | 280 | 0.25 | 0.5 | 50 | Yes | Yes |
| 21 | T\_EXH\_PRE | DS-033 | 2026-05-08 | 400 | 0.9 | 1 | 90 | Yes | Yes |
| 21 | T\_EXH\_PRE | DS-033 | 2026-05-08 | 600 | 0.9 | 1.125 | 80 | Yes | Yes |
| 21 | T\_EXH\_PRE | DS-033 | 2026-05-08 | 800 | 1.4 | 1.5 | 93.3333 | Yes | Yes |
| 21 | T\_EXH\_PRE | DS-033 | 2026-05-08 | 1200 | 1.4 | 2.25 | 62.2222 | Yes | Yes |
| 22 | T\_EXH\_POST | DS-033 | 2026-05-08 | 400 | 0.9 | 1 | 90 | Yes | Yes |
| 22 | T\_EXH\_POST | DS-033 | 2026-05-08 | 600 | 0.9 | 1.125 | 80 | Yes | Yes |
| 22 | T\_EXH\_POST | DS-033 | 2026-05-08 | 800 | 1.4 | 1.5 | 93.3333 | Yes | Yes |
| 22 | T\_EXH\_POST | DS-033 | 2026-05-08 | 1200 | 1.4 | 2.25 | 62.2222 | Yes | Yes |
| CH 14: which standard was used at 4 and 5 psig? |   |   |   |   |   |   |   |   |   |
| The visit notes list DS-023 for CH 14. It covers ±3 psi, so it cannot have covered the 4 and 5 psig points. DS-022 (0-200 psi) would cover them and meets 3.1 there; the notes do not list it for CH 14. |   |   |   |   |   |   |   |   |   |
| It matters: on the points up to 3 psig alone the worst error is 49 % (accept). With 4 and 5 psig it is 68 % (rescale). |   |   |   |   |   |   |   |   |   |
| The points above 3 psig do agree with a line fitted only to the points at or below 3 psig (table below), so they are kept and the channel is dispositioned R. |   |   |   |   |   |   |   |   |   |
| Needed before CH 14 is relied on: confirmation from the run record of the standard used for R33 and R34. If it was DS-023, repeat 4 and 5 psig with DS-022. |   |   |   |   |   |   |   |   |   |
| Point | Reference, psig | Raw, mA | Error, % tol | Left after fit to 3 psig and below, % tol |   |   |   |   |   |
| 1-1 | 0 | 3.9904 | -0.2426 | 5.3072 |   | Slope, 3 psig and below |   |   | 0.3143 |
| 1-2 | 0.9995 | 7.1543 | -23.5832 | -5.0899 |   | Offset |   |   | -1.2514 |
| 1-3 | 1.9997 | 10.3389 | -35.398 | -3.8766 |   | Worst, 3 psig and below |   |   | 49.2353 |
| 1-4 | 2.9996 | 13.5193 | -49.2353 | -4.703 |   | Largest left at 4 and 5 psig |   |   | 5.4953 |
| 1-8 | 2.9995 | 13.5304 | -42.1041 | 2.4736 |   |   |   |   |   |
| 1-9 | 1.9994 | 10.3478 | -29.2405 | 2.3173 |   |   |   |   |   |
| 1-10 | 0.9995 | 7.1676 | -15.2782 | 3.2695 |   |   |   |   |   |
| 1-11 | 0 | 3.9842 | -4.1141 | 1.4104 |   |   |   |   |   |
| 2-1 | 0 | 3.9815 | -5.8001 | -0.2867 |   |   |   |   |   |
| 2-2 | 0.9996 | 7.1639 | -17.7886 | 0.7439 |   |   |   |   |   |
| 2-3 | 1.9997 | 10.3329 | -39.1446 | -7.6477 |   |   |   |   |   |
| 2-4 | 2.9991 | 13.5231 | -45.8625 | -1.3146 |   |   |   |   |   |
| 2-8 | 2.9995 | 13.5366 | -38.2326 | 6.3705 |   |   |   |   |   |
| 2-9 | 2.0004 | 10.3532 | -27.8685 | 3.7114 |   |   |   |   |   |
| 2-10 | 0.9996 | 7.1682 | -15.1035 | 3.4466 |   |   |   |   |   |
| 2-11 | 0 | 3.9722 | -11.6074 | -6.132 |   |   |   |   |   |
| 1-5 | 4.0001 | 16.7076 | -59.3397 | -1.7641 |   |   |   |   |   |
| 1-6 | 5.0005 | 19.8982 | -67.8078 | 2.8204 |   |   |   |   |   |
| 1-7 | 3.9991 | 16.7141 | -53.2808 | 4.3213 |   |   |   |   |   |
| 2-5 | 4.0003 | 16.7023 | -63.0492 | -5.4953 |   |   |   |   |   |
| 2-6 | 5.0003 | 19.8992 | -66.7834 | 3.849 |   |   |   |   |   |
| 2-7 | 3.9998 | 16.7169 | -52.9324 | 4.6812 |   |   |   |   |   |
| CH 21 and 22: the nominal 600 °F points were at 600.3 and 600.4 °F. The block's 0.9 °F figure ("to 600 °F") is used for them. DS-033 is calibrated to 1200 °F; neither channel is supported above that. |   |   |   |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Values copied from the channel table Rev 11, the scaling export, the visit notes and TP-117 Rev F. Blue figures are typed in; everything else in the workbook is calculated from these and from the raw data. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Constants |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Torque arm effective length, ft (DS-015) |   |   | 4.0006 |   |   |   |   |   |   |   |   |   |   |   |   |
| Local gravity, m/s² |   |   | 9.8032 |   |   |   |   |   |   |   |   |   |   |   |   |
| Standard gravity, m/s² |   |   | 9.8066 |   |   |   |   |   |   |   |   |   |   |   |   |
| Visit closing date |   |   | 2026-02-13 |   |   |   |   |   |   |   |   |   |   |   |   |
| Condition limit, % of tolerance (4.3) |   |   | 50 |   |   |   |   |   |   |   |   |   |   |   |   |
| Accept limit, % of tolerance (6) |   |   | 50 |   |   |   |   |   |   |   |   |   |   |   |   |
| Class A, % FS |   |   | 0.25 |   |   |   |   |   |   |   |   |   |   |   |   |
| Class B, % FS |   |   | 0.5 |   |   |   |   |   |   |   |   |   |   |   |   |
| Class C, % FS |   |   | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| Class D, °F |   |   | 2 |   |   |   |   |   |   |   |   |   |   |   |   |
| Class E floor, °F |   |   | 4 |   |   |   |   |   |   |   |   |   |   |   |   |
| Class E, % of reference |   |   | 0.75 |   |   |   |   |   |   |   |   |   |   |   |   |
| Shunt check raw signal, mV/V (visit notes, CH 1) |   |   | 1.4312 |   |   |   |   |   |   |   |   |   |   |   |   |
| Channels |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| CH | Tag | Description | Sensor | Sensor S/N | Units | Raw units | DAQ input range | Class | FS | Tolerance ± | Present slope | Present offset | CAL\_DATE in export | CAL\_STATUS in export | Feb 2025 as-found, % tol |
| 1 | TQ\_DYNO | Dyno torque, load cell on torque arm | Strain gauge load cell, 350 ohm | LC-40718 | lb-ft | mV/V | ±3 mV/V | A | 1000 | 2.5 | 501.065 | -0.84 | 2025-08-15 | R | -57 |
| 2 | N\_DYNO | Dyno speed | 60-tooth wheel, magnetic pickup | - | rpm | Hz | 10 kHz | - | - | - | 1 | 0 | 2025-10-03 | A | - |
| 3 | P\_OIL\_GAL | Oil pressure, main gallery | Ratiometric, 0.5-4.5 V | 2203117 | psig | V | ±5 V | B | 150 | 0.75 | 37.5675 | -18.64 | 2025-08-15 | R | 31 |
| 4 | P\_OIL\_PMP | Oil pressure, pump outlet | Ratiometric, 0.5-4.5 V | 2203121 | psig | V | ±5 V | C | 200 | 2 | 49.895 | -25.16 | 2025-08-15 | A | 12 |
| 5 | P\_FUEL\_SUP | Fuel supply pressure | Two-wire, 4-20 mA | K61902 | psig | mA | ±25 mA | B | 100 | 0.5 | 6.2544 | -24.94 | 2025-08-15 | R | 41 |
| 6 | P\_FUEL\_RAIL | Fuel rail pressure (GDI) | Two-wire, 4-20 mA | K58844 | psig | mA | ±25 mA | B | 5000 | 25 | 312.125 | -1246.6 | 2025-08-15 | R | 88 |
| 7 | P\_COOL\_IN | Coolant pressure, engine in | Two-wire, 4-20 mA | K61377 | psig | mA | ±25 mA | C | 50 | 0.5 | 3.1284 | -12.54 | 2025-08-15 | A | -21 |
| 8 | P\_COOL\_OUT | Coolant pressure, engine out | Two-wire, 4-20 mA | K61378 | psig | mA | ±25 mA | C | 50 | 0.5 | 3.1231 | -12.47 | 2025-08-15 | A | 61 |
| 9 | P\_INT\_MAN | Intake manifold absolute pressure | Amplified, 0-5 V | A-90265 | psia | V | ±5 V | B | 50 | 0.25 | 10.032 | -0.02 | 2025-08-15 | R | 68 |
| 10 | P\_CAC\_OUT | Charge air cooler outlet pressure | Amplified, 0-10 V | A-91440 | psig | V | ±10.5 V | B | 50 | 0.25 | 4.993 | 0.02 | 2025-08-15 | A | 71 |
| 11 | P\_INL\_REST | Inlet restriction (DP, depression reads +) | Amplified, 0-10 V | D-3312 | inH2O | V | ±10.5 V | C | 40 | 0.4 | 4.0036 | 0.01 | 2025-08-15 | A | 11 |
| 12 | P\_CRANK | Crankcase pressure | Two-wire, 4-20 mA, compound | D-3350 | inH2O | mA | ±25 mA | C | 40 | 0.4 | 2.504 | -30.05 | 2025-08-15 | R | 37 |
| 13 | P\_EXH\_BK | Exhaust back pressure, turbine out | Two-wire, 4-20 mA | K60215 | psig | mA | ±25 mA | C | 15 | 0.15 | 0.9397 | -3.73 | 2025-08-15 | A | 66 |
| 14 | P\_EXH\_AT | Exhaust pressure, after catalyst | Two-wire, 4-20 mA | K60219 | psig | mA | ±25 mA | C | 5 | 0.05 | 0.3122 | -1.246 | 2025-08-15 | R | -39 |
| 15 | T\_COOL\_IN | Coolant temperature, engine in | RTD Pt100, 4-wire, 385 curve | 22-0426 | degF | degF | RTD card | D | - | 2 | 1 | -0.3 | 2025-08-15 | A | 13 |
| 16 | T\_COOL\_OUT | Coolant temperature, engine out | RTD Pt100, 4-wire, 385 curve | 22-0427 | degF | degF | RTD card | D | - | 2 | 1 | 0.2 | 2025-08-15 | A | -19 |
| 17 | T\_OIL\_SUMP | Oil temperature, sump | RTD Pt100, 4-wire, 385 curve | 22-0428 | degF | degF | RTD card | D | - | 2 | 1 | 0.6 | 2025-08-15 | R | -47 |
| 18 | T\_OIL\_GAL | Oil temperature, main gallery | RTD Pt100, 4-wire, 385 curve | 22-0429 | degF | degF | RTD card | D | - | 2 | 1 | 0 | 2025-08-15 | A | 12 |
| 19 | T\_FUEL | Fuel temperature at rail inlet | RTD Pt100, 4-wire, 385 curve | 22-0430 | degF | degF | RTD card | D | - | 2 | 1 | -0.4 | 2025-08-15 | A | 59 |
| 20 | T\_INT\_AIR | Intake air temperature | RTD Pt100, 4-wire, 385 curve | 22-0431 | degF | degF | RTD card | D | - | 2 | 1 | 0.1 | 2025-08-15 | A | 24 |
| 21 | T\_EXH\_PRE | Exhaust temperature, turbine in | Type K, 1/8 in. grounded, Inconel | KX-2502 | degF | degF | TC card | E | - | by point | 1 | 0.8 | 2025-08-15 | A | -134 |
| 22 | T\_EXH\_POST | Exhaust temperature, turbine out | Type K, 1/8 in. grounded, Inconel | KX-2503 | degF | degF | TC card | E | - | by point | 1 | 0 | 2025-08-15 | A | -112 |
| 23 | P\_BARO | Cell barometer | Digital barometer | BR-118 | inHg | V | ±10.5 V | - | - | - | 1.6 | 24 | 2025-10-03 | A | - |
| 24 | RH\_INL | Inlet air relative humidity | Capacitive | H-0772 | %RH | V | ±10.5 V | - | - | - | 10 | 0 | 2025-10-03 | R | - |
| 25 | FF\_MASS | Fuel mass flow | Coriolis meter | CM-5561 | lb/h | mA | ±25 mA | - | - | - | 18.75 | -75 | 2025-11-19 | A | - |

… (more columns in the original file)

## Cell4\_Scaling\_2026-02-13.csv

[Open the file](output/Cell4_Scaling_2026-02-13.csv) · CSV table, 1 KB

| CH | TAG | UNITS | RAW\_UNITS | SLOPE | OFFSET | CAL\_DATE | CAL\_STATUS |
|---|---|---|---|---|---|---|---|
| 1 | TQ\_DYNO | lb-ft | mV/V | 502.718113 | -1.241714 | 2026-02-13 | R |
| 2 | N\_DYNO | rpm | Hz | 1.000000 | 0.000000 | 2025-10-03 | A |
| 3 | P\_OIL\_GAL | psig | V | 37.567500 | -18.640000 | 2025-08-15 | H |
| 4 | P\_OIL\_PMP | psig | V | 49.895000 | -25.160000 | 2026-02-13 | A |
| 5 | P\_FUEL\_SUP | psig | mA | 6.254375 | -24.940000 | 2026-02-13 | A |
| 6 | P\_FUEL\_RAIL | psig | mA | 310.155217 | -1241.055740 | 2026-02-13 | R |
| 7 | P\_COOL\_IN | psig | mA | 3.128438 | -12.540000 | 2026-02-13 | A |
| 8 | P\_COOL\_OUT | psig | mA | 3.122120 | -12.823857 | 2026-02-13 | R |
| 9 | P\_INT\_MAN | psia | V | 10.032000 | -0.020000 | 2025-08-15 | H |
| 10 | P\_CAC\_OUT | psig | V | 4.993000 | 0.020000 | 2026-02-13 | A |
| 11 | P\_INL\_REST | inH2O | V | 4.003600 | 0.010000 | 2026-02-13 | A |
| 12 | P\_CRANK | inH2O | mA | 2.504000 | -30.050000 | 2026-02-13 | A |
| 13 | P\_EXH\_BK | psig | mA | 0.939750 | -3.730000 | 2025-08-15 | H |
| 14 | P\_EXH\_AT | psig | mA | 0.314205 | -1.250915 | 2026-02-13 | R |
| 15 | T\_COOL\_IN | degF | degF | 1.000000 | -0.300000 | 2026-02-13 | A |
| 16 | T\_COOL\_OUT | degF | degF | 1.000000 | 0.200000 | 2026-02-13 | A |
| 17 | T\_OIL\_SUMP | degF | degF | 1.000000 | 3.231111 | 2026-02-13 | R |
| 18 | T\_OIL\_GAL | degF | degF | 1.000000 | 0.000000 | 2026-02-13 | A |
| 19 | T\_FUEL | degF | degF | 1.000000 | -1.827778 | 2026-02-13 | R |
| 20 | T\_INT\_AIR | degF | degF | 1.000000 | 0.100000 | 2025-08-15 | H |
| 21 | T\_EXH\_PRE | degF | degF | 1.000000 | 0.800000 | 2025-08-15 | H |
| 22 | T\_EXH\_POST | degF | degF | 1.000000 | 0.000000 | 2026-02-13 | A |
| 23 | P\_BARO | inHg | V | 1.600000 | 24.000000 | 2025-10-03 | A |
| 24 | RH\_INL | %RH | V | 10.000000 | 0.000000 | 2025-10-03 | R |
| 25 | FF\_MASS | lb/h | mA | 18.750000 | -75.000000 | 2025-11-19 | A |
