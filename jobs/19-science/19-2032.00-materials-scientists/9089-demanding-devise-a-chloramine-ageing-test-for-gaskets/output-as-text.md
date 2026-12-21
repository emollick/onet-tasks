# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CTM-041.xlsx

[Open the file](output/CTM-041.xlsx) · Excel workbook, 151 KB

**Sheet: Read me**

| CTM-041.xlsx, rev A (draft) |   |   |
|---|---|---|
| Workbook for CTM-041, force retention of EPDM gasket compound in chloraminated water. Draft for review. No test readings yet. |   |   |
| What is where |   |   |
| Sheet | What it holds | Type in it? |
| Requirement | Joint fit to force ratio needed: 0.48 of F0 at the end of life | No |
| Pilot | Pilot 25-198 worked again, lot check 25-171, physical relaxation | No |
| Service temp | Zone 3 water temperatures and the rate averaged over the year | No |
| Conditions | Why 50, 60 and 75 C, why 4.0 mg/L, feed settings, kit and calendar check | Planning only |
| Loading | Lot, jig and tank for each of the 34 specimens, witness cylinders | Only if a jig is swapped |
| Dates | Every reading day and who is needed | No |
| Results | Force readings go in here. The answer is at the top | Yes, yellow cells |
| Water log | Bath temperature, monochloramine and pH each working morning | Yes, yellow cells |
| Calc | The working behind the answer, step by step as in CTM-041 section 9 | No |
| EXAMPLE Results, EXAMPLE Water log, EXAMPLE Calc | The same three sheets filled with MADE-UP numbers to show the working. Red tabs. Delete before the workbook goes out with real results | No |
| Colours |   |   |
|   | Type here |   |
|   | Copied from a source file or set for the plan |   |
|   | Key result |   |
|   | Out of limits: see CTM-041 section 7 or 8 |   |
|   | Made-up numbers |   |
| Assumptions to confirm |   |   |
| 1. MP-1 makes its own fresh feed every 12 h with nobody present, and shows on a display that it is running. (M. Taylor) |   |   |
| 2. A calibrated thermometer is available to check the six baths. None is on register LR-12. (M. Taylor) |   |   |
| 3. The pilot buffer recipe is not recorded. CTM-041 sets sodium bicarbonate at 118 mg/L, which gives alkalinity 70 mg/L as CaCO3. (H. Carter) |   |   |
| 4. The "within 3 %" lot spread on DS-RS8 is taken as up to 3 % below the curve. (A. Peters) |   |   |
| 5. The claim is judged for a future production lot and not only for the average lot. The panel is asked to confirm. (D. Bradley) |   |   |

**Sheet: Requirement**

| What the joint needs |   |   |   |   |   |
|---|---|---|---|---|---|
| Force the gasket must still have at the end of life, in the least favourable fit. Source: DS-RS8 rev D and the utility letter of 11 December 2025. |   |   |   |   |   |
| Joint fit | Nominal, mm | Tolerance, mm | Used for least squeeze, mm | Compression, % | Line force, N/mm |
| Socket recess inside diameter | 253.25 | 0.54 | 253.79 | 10 | 5.2 |
| Spigot outside diameter | 229.87 | 1.52 | 228.35 | 15 | 8.6 |
| Sealing bulb free height | 15.8 |   | 15.8 | 20 | 12.7 |
|   |   |   |   | 25 | 17.5 |
| Squeeze | Radial gap, mm | Compression, % | Line force at 30 min, N/mm | 30 | 23.1 |
| Least (largest socket, smallest spigot) | 12.72 | 19.4937 | 12.2848 | 35 | 29.8 |
| Nominal | 11.69 | 26.0127 | 18.6342 | DS-RS8 section 2, read by straight line |   |
| Most (smallest socket, largest spigot) | 10.66 | 32.5316 | 26.4924 |   |   |
| Force ratio needed |   |   |   |   |   |
| Lot spread on line force, taken as a full 3 % low | 0.03 |   |   |   |   |
| Lowest starting line force, N/mm | 11.9163 |   |   |   |   |
| Leak threshold for design, N/mm (highest of five joints) | 4.6 |   |   |   |   |
| Margin asked for | 1.25 |   |   |   |   |
| Line force needed at end of life, N/mm | 5.75 |   |   |   |   |
| F/F0 needed at end of life | 0.4825 |   |   |   |   |
| F0 is the force 30 min after closing at 23 C, on the cylinders and on the gasket segments alike, so the two can be multiplied together. |   |   |   |   |   |
| What that leaves for chemical attack |   |   |   |   |   |
|   | 30 years | 50 years |   |   |   |
| Hours (8,766 h in a year) | 262980 | 438300 |   |   |   |
| Physical relaxation, share of F0 left = 1 - b x log10(t/0.5 h) | 0.792 | 0.784 |   |   |   |
| Share that must survive chemical attack | 0.6092 | 0.6155 |   |   |   |
| Fastest total chemical rate allowed, per h | 0 | 0 |   |   |   |
| How much the answer moves if the basis changes (for information, not used) |   |   |   |   |   |
| F/F0 needed at nominal fit, no lot allowance | 0.3086 |   |   |   |   |
| F/F0 needed if the starting force is also cut for water at 9.1 C | 0.5063 |   |   |   |   |
| The second line assumes rubber force in proportion to absolute temperature. Both the line force curve and the leak threshold were measured at 23 C, so CTM-041 compares them at 23 C. |   |   |   |   |   |

**Sheet: Pilot**

| What pilot 25-198 tells us when it is worked again |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Grey cells are copied from the pilot workbook, the residual log and lot check 25-171. Everything else is worked here. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Residual actually seen by the 4 mg/L jars, and the chloramine part of the rate |   |   |   |   |   |   |   |   |   |   |   |   |
| Jar | Bath, C | Residual lost per h (log) | Mean residual over the run, mg/L | Dose factor, mean of (C/4)^n | Rate, chloramine jar, per h | Rate, control jar, per h | Chloramine part as run, per h | Chloramine part at a steady 4 mg/L, per h | 1/T, 1/K | ln chloramine part | ln control | ln total |
| J60-4 | 60 | 0.0165 | 2.8403 | 0.8046 | 0 | 0 | 0 | 0 | 0.003 | -10.8821 | -11.9942 | -10.7568 |
| J70-4 | 70 | 0.0349 | 2.1228 | 0.6569 | 0 | 0 | 0 | 0 | 0.0029 | -10.3366 | -10.8606 | -10.1142 |
| J80-4 | 80 | 0.0694 | 1.414 | 0.4843 | 0.0001 | 0.0001 | 0 | 0.0001 | 0.0028 | -9.5999 | -9.8377 | -9.3588 |
| J90-4 | 90 | 0.1343 | 0.8339 | 0.317 | 0.0002 | 0.0001 | 0 | 0.0001 | 0.0028 | -9.0558 | -9.028 | -8.7593 |
| The jars were refilled each working morning, so the residual fell between refills: 54 gaps of 24 h, 13 of 72 h and one of 120 h (Thanksgiving). The hotter the jar the less chloramine it saw, which flattens the pilot Arrhenius line. Rates are the pilot memo figures. |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. Effect of strength at 70 C (all jars lost residual at the same rate, so the exponent is not affected) |   |   |   |   |   |   |   |   |   |   |   |   |
| Nominal, mg/L | Rate, per h | Rate less control | ln(strength) | ln(rate) |   |   |   |   |   |   |   |   |
| 2 | 0 | 0 | 0.6931 | -11.1075 |   |   |   |   |   |   |   |   |
| 4 | 0 | 0 | 1.3863 | -10.7568 |   |   |   |   |   |   |   |   |
| 8 | 0.0001 | 0 | 2.0794 | -10.2804 |   |   |   |   |   |   |   |   |
| 16 | 0.0001 | 0.0001 | 2.7726 | -9.8778 |   |   |   |   |   |   |   |   |
| 40 | 0.0002 | 0.0001 | 3.6889 | -8.8402 |   |   |   |   |   |   |   |   |
| Exponent n, 2 to 16 mg/L | 0.6009 |   |   |   |   |   |   |   |   |   |   |   |
| 40 mg/L is left out. Those specimens blistered and shed black, the skin dropped to 41 IRHD, and the rate sits well above the line through the others: a different kind of damage. |   |   |   |   |   |   |   |   |   |   |   |   |
| 3. Two losses with different temperature dependence |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Chloramine part | Control (oxidation) |   |   |   |   |   |   |   |   |   |   |
| Activation energy, 60 to 80 C, kJ/mol | 62.6008 | 105.492 |   |   |   |   |   |   |   |   |   |   |
| Slope, K | -7529.57 | -12688.5 |   |   |   |   |   |   |   |   |   |   |
| Intercept, ln per h | 11.682 | 26.1 |   |   |   |   |   |   |   |   |   |   |
| Rate at 90 C expected from the 60 to 80 C line | 0.0001 | 0.0001 |   |   |   |   |   |   |   |   |   |   |
| Rate at 90 C measured, against that line | -0.0038 | -0.1713 |   |   |   |   |   |   |   |   |   |   |
| The control falls short of its own line at 90 C because oxygen is used up in the skin before it reaches the middle. See the hardness below. 90 C is therefore not used. |   |   |   |   |   |   |   |   |   |   |   |   |
| 4. Micro hardness, skin (0.25 mm) less centre (6.5 mm), IRHD-M |   |   |   |   |   |   |   |   |   |   |   |   |
| Control jar | Skin | Centre | Skin less centre | Chloramine jar | Skin | Centre | Skin less centre |   |   |   |   |   |
| J60-0 | 66.9 | 66.6 | 0.3 | J60-4 | 65.4 | 66.9 | -1.5 |   |   |   |   |   |
| J70-0 | 67.7 | 67.2 | 0.5 | J70-4 | 63.6 | 67.1 | -3.5 |   |   |   |   |   |
| J80-0 | 69.9 | 67.5 | 2.4 | J80-4 | 62.5 | 68 | -5.5 |   |   |   |   |   |
| J90-0 | 78.6 | 68.7 | 9.9 | J90-4 | 67.9 | 69 | -1.1 |   |   |   |   |   |
| Oxygen alone hardens the skin. Chloramine softens it. They are different reactions. The 90 C control has a hard shell; the 80 C control is starting one. |   |   |   |   |   |   |   |   |   |   |   |   |
| 5. From 72 % to our figure, step by step (F/F0 at 50 years) |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | Chemical rate at service, per h | F/F0 at 50 years |   |   |   |   |   |   |   |   |   |   |
| Pilot memo: 60 to 90 C, total rate, mean of table 20.05 C, physical relaxation left out | 0 | 0.7231 |   |   |   |   |   |   |   |   |   |   |
| Put the physical relaxation back in | 0 | 0.5669 |   |   |   |   |   |   |   |   |   |   |
| Split the two losses, correct for falling residual, drop 90 C, still at 20.05 C | 0 | 0.536 |   |   |   |   |   |   |   |   |   |   |
| Average the rate over the twelve months instead of averaging the temperature | 0 | 0.5053 |   |   |   |   |   |   |   |   |   |   |
| Same basis at 30 years | 0 | 0.6085 |   |   |   |   |   |   |   |   |   |   |
| Needed (sheet Requirement), both classes |   | 0.4825 |   |   |   |   |   |   |   |   |   |   |
| One lot and three usable temperatures, so the service rate from the pilot is uncertain by a factor of about 1.6 either way (90 % range, simulated). That puts F/F0 between about 0.38 and 0.61 at 50 years, and between about 0.51 and 0.68 at 30 years. Good enough to plan with. Not good enough to claim … |   |   |   |   |   |   |   |   |   |   |   |   |
| 6. Physical relaxation, pilot nitrogen jigs (mean F/F0, 3 jigs per store) |   |   |   |   |   |   |   |   |   |   |   |   |
| Elapsed, h | 23 C | 60 C | log10(t/0.5) | 1 - mean |   |   |   |   |   |   |   |   |
| 1 | 0.9884 |   | 0.301 | 0.0116 |   |   |   |   |   |   |   |   |
| 3 | 0.9709 |   | 0.7782 | 0.0291 |   |   |   |   |   |   |   |   |
| 8 | 0.9553 |   | 1.2041 | 0.0447 |   |   |   |   |   |   |   |   |
| 24 | 0.9384 | 0.9389 | 1.6812 | 0.0614 |   |   |   |   |   |   |   |   |
| 72 | 0.9202 | 0.9214 | 2.1584 | 0.0792 |   |   |   |   |   |   |   |   |
| 168 | 0.9075 | 0.9085 | 2.5263 | 0.092 |   |   |   |   |   |   |   |   |
| 336 | 0.8983 | 0.8975 | 2.8274 | 0.1021 |   |   |   |   |   |   |   |   |
| 672 | 0.8866 | 0.8857 | 3.1284 | 0.1139 |   |   |   |   |   |   |   |   |
| 1008 | 0.8797 | 0.8802 | 3.3045 | 0.1201 |   |   |   |   |   |   |   |   |
| 1512 | 0.8734 | 0.8731 | 3.4806 | 0.1268 |   |   |   |   |   |   |   |   |
| 2352 | 0.8679 | 0.8669 | 3.6725 | 0.1326 |   |   |   |   |   |   |   |   |
| 23 C and 60 C follow one line, so physical relaxation does not depend on temperature in this range |   |   |   |   |   |   |   |   |   |   |   |   |
| and one set of nitrogen jigs at 23 C serves every tank. |   |   |   |   |   |   |   |   |   |   |   |   |
| Slope b, share of F0 per tenfold time | 0.0364 |   |   |   |   |   |   |   |   |   |   |   |
| 7. Lot to lot, project 25-171 (80 C, 1,008 h, 3 jigs per lot) |   |   |   |   |   |   |   |   |   |   |   |   |
| Lot | Mean F/F0 | Chemical loss, -ln(ratio) | Against six-lot mean | ln(loss) |   |   |   |   |   |   |   |   |

… (8 more rows in the original file)

**Sheet: Service temp**

| Service temperature |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Table 1 of the utility letter, Zone 3 (the warmest). The rate is worked for each month and averaged by days. It is not the rate at the average temperature. |   |   |   |   |   |   |
| Month | Days | Mean, C | Highest day, C | Chloramine rate at the mean, per h | Total rate at the mean, per h | Total rate at the highest day, per h |
| Jan | 31 | 11.5 | 13.6 | 0 | 0 | 0 |
| Feb | 28.25 | 11.8 | 14.2 | 0 | 0 | 0 |
| Mar | 31 | 14.6 | 17.5 | 0 | 0 | 0 |
| Apr | 30 | 18.3 | 21 | 0 | 0 | 0 |
| May | 31 | 22.1 | 24.6 | 0 | 0 | 0 |
| Jun | 30 | 25.7 | 27.9 | 0 | 0 | 0 |
| Jul | 31 | 28.2 | 30.1 | 0 | 0 | 0 |
| Aug | 31 | 28.9 | 30.6 | 0 | 0 | 0 |
| Sep | 30 | 26.8 | 29.2 | 0 | 0 | 0 |
| Oct | 31 | 22.4 | 25.5 | 0 | 0 | 0 |
| Nov | 30 | 17.2 | 20.3 | 0 | 0 | 0 |
| Dec | 31 | 13.1 | 15.9 | 0 | 0 | 0 |
| Year, by days | 365.25 | 20.0908 |   | 0 | 0 | 0 |
| Single temperature that gives the same chloramine rate, C |   |   |   |   | 21.5883 |   |
| F/F0 at 30 and 50 years if every day were the hottest day of its month |   |   |   |   | 0.5725 | 0.4564 |
| Why not 20 C: the rate climbs faster than the temperature, so the summer months count for more than the winter months take back. The Calc sheet repeats this sum with the activation energy that the new run gives. |   |   |   |   |   |   |

**Sheet: Conditions**

| How the conditions were picked |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Planning figures use the pilot as reworked on sheet Pilot. Change a grey cell and the table follows. |   |   |   |   |   |   |   |   |   |   |   |
| 1. What each temperature would give in 24 weeks (4,032 h) at a steady 4.0 mg/L |   |   |   |   |   |   |   |   |   |   |   |
| Bath, C | Chloramine part, per h | Oxidation part, per h | Chemical loss by week 24 | F/F0 expected at week 24 | Years of service chloramine attack covered | Oxygen pressure over the water, share of that at 23 C | Pilot control skin less centre, IRHD | Verdict |   |   |   |
| 50 | 0 | 0 | 0.0431 | 0.821 | 4.3469 | 0.9033 | not run | Use. Nearest to service that still gives a loss the reader can measure well (4 to 5 % against 0.3 % repeatability). |   |   |   |
| 60 | 0 | 0 | 0.0935 | 0.7778 | 8.7484 | 0.8262 | 0.3 | Use. Pilot ran clean here. Middle point, shows whether the line is straight. |   |   |   |
| 70 | 0 | 0 | 0.1953 | 0.6904 | 16.9033 | 0.7117 | 0.5 | Clean in the pilot. Not used: 75 covers more years and gives a shorter reach to service. |   |   |   |
| 75 | 0 | 0 | 0.276 | 0.6212 | 23.1649 | 0.6362 | not run | Use as the top. Covers the chemical loss we expect in 30 years of service. Skin watched on witness cylinders. |   |   |   |
| 80 | 0.0001 | 0.0001 | 0.381 | 0.5311 | 31.464 | 0.5461 | 2.4 | Not used. Hard skin starting in the pilot control after 14 weeks. This run is 24. |   |   |   |
| 90 | 0.0001 | 0.0001 | 0.6522 | 0.2984 | 56.5973 | 0.3127 | 9.9 | Not used. Hard shell, oxidation rate below its line, and little oxygen over the water. |   |   |   |
| Chemical loss expected in service at 30 years |   |   | 0.2317 |   |   |   |   |   |   |   |   |
| 2. Which set of three (three because only three chloramine pump heads work) |   |   |   |   |   |   |   |   |   |   |   |
| Read noise on F/F0 about a jig line (pilot) |   |   |   | 0.0021 |   |   |   |   |   |   |   |
| Jig to jig, share of rate |   |   |   | 0.03 |   |   |   |   |   |   |   |
| Tank temperature, standard uncertainty, C (0.3/root 3) |   |   |   | 0.1732 |   |   |   |   |   |   |   |
| Tank residual, standard uncertainty, share |   |   |   | 0.03 |   |   |   |   |   |   |   |
| Slope noise per jig, per h, for the nine readings week 1 to 24 |   |   |   | 0 |   |   |   |   |   |   |   |
| Inverse of service temperature, 1/K |   |   |   | 0.0034 |   |   |   |   |   |   |   |
| Low, C | Mid, C | High, C | Weight, low | Weight, mid | Weight, high | Lot and jig scatter, ln | Tank and control, ln | Combined, ln | Expected lower bound F/F0, 30 y | Expected lower bound F/F0, 50 y | Comment |
| 50 | 60 | 70 | 2.5132 | 0.2901 | -1.8033 | 0.1963 | 0.1429 | 0.2557 | 0.521 | 0.39 | Safe on skin, but longer reach to service. |
| 50 | 60 | 75 | 2.034 | 0.53 | -1.564 | 0.1628 | 0.1315 | 0.2196 | 0.5363 | 0.4094 | Chosen. |
| 50 | 65 | 80 | 1.9987 | 0.2848 | -1.2835 | 0.1512 | 0.1286 | 0.2078 | 0.5412 | 0.4156 | As good on paper, but 80 C brings in the hard skin. |
| 60 | 70 | 80 | 3.1659 | 0.2788 | -2.4447 | 0.1534 | 0.2208 | 0.2761 | 0.5205 | 0.3895 | The pilot set. Furthest from service, so small errors grow the most. |
| 40 | 60 | 80 | 1.4148 | 0.2909 | -0.7057 | 0.2013 | 0.115 | 0.2459 | 0.5223 | 0.3917 | Loss at 40 C in 24 weeks is about 2 %, hard to tell from read noise and drift. |
| F/F0 needed |   |   |   |   |   |   |   |   | 0.4825 | 0.4825 |   |
| Weight is how much an error at that temperature moves the service answer. Small is good. Errors, weights and lot spread are combined as in CTM-041 section 9. The lower bounds are what we would expect if the pilot rate is right. It may not be, so the chance of passing was simulated: |   |   |   |   |   |   |   |   |   |   |   |
| Set |   |   | Class 30, next-lot basis | Class 50, next-lot basis | Class 30, lot-mean basis | Class 50, lot-mean basis |   |   |   |   |   |
| 50 / 60 / 70 C |   |   | 0.6738 | 0.0696 | 0.8796 | 0.2113 |   |   |   |   |   |
| 50 / 60 / 75 C |   |   | 0.7552 | 0.1015 | 0.9033 | 0.243 |   |   |   |   |   |
| 50 / 65 / 80 C |   |   | 0.7642 | 0.1066 | 0.9015 | 0.2462 |   |   |   |   |   |
| Pasted values from a Python simulation, 10,000 runs a set. It draws the true service rate around the pilot figure (SD 0.30 on ln), the lots from the 25-171 spread, and read, jig, tank and residual errors as in the list above, then applies the CTM-041 calculation. Treat the percentages as a guide, … |   |   |   |   |   |   |   |   |   |   |   |
| 3. Strength |   |   |   |   |   |   |   |   |   |   |   |
| 4.0 mg/L, the service value, in all three tanks. Raising it buys little (about 2.3 times at 16 mg/L, exponent 0.6) and then the answer leans on the exponent as well. At 40 mg/L the damage changes. With the test at service strength, no strength extrapolation is needed. The exponent only corrects … |   |   |   |   |   |   |   |   |   |   |   |
| 4. Feed settings and water |   |   |   |   |   |   |   |   |   |   |   |
| Tank | Bath, C | Residual lost per h | Flow, L/h | Feed strength to start with, mg/L | Head range, mg/L | Residual after 24 h if the feed stops, mg/L | Water, L per day |   | Decay at 70 C, T-2 trial, per h | 0.0347 |   |
| T-1 | 50 | 0.0082 | 2.5 | 4.5014 | 2 to 25 | 3.2818 | 60 |   | Working volume, L | 38 |   |
| T-2 | 60 | 0.0169 | 2.5 | 5.0282 | 2 to 25 | 2.6656 | 60 |   | Factor per 10 C, pilot log | 2.0509 |   |
| T-3 | 75 | 0.0497 | 2.5 | 7.0199 | 2 to 25 | 1.2144 | 60 |   |   |   |   |
| T-5 | 50 | - | 1 | - | - | - | 24 |   |   |   |   |
| T-6 | 60 | - | 1 | - | - | - | 24 |   |   |   |   |
| T-7 | 75 | - | 1 | - | - | - | 24 |   |   |   |   |
| Total, L per day (this job may have 300) |   |   |   |   |   |   | 252 |   |   |   |   |
| T-2 trial check: 8 h reading expected from the 24 h reading, mg/L (3.03 measured) |   |   |   |   |   |   | 3.0308 |   |   |   |   |
| 5. Does it fit the kit and the calendar |   |   |   |   |   |   |   |   |   |   |   |
| Item |   |   |   | Have | Use | Spare | Source |   |   |   |   |
| Stainless jigs: 36, less 4 reserved, 2 scrapped, 2 out of service |   |   |   | 28 | 27 | 1 | LR-12 and Taylor 16 Jan. J-05 to J-08 come back 31 July, too late. |   |   |   |   |
| Plated jigs (dry only): 8, less J-41 |   |   |   | 7 | 7 | 0 | LR-12 |   |   |   |   |
| Tanks: 7, less T-4 |   |   |   | 6 | 6 | 0 | LR-12. Six jigs each. |   |   |   |   |
| MP-1 heads: 4, less head 4 |   |   |   | 3 | 3 | 0 | LR-12. One head, one tank. |   |   |   |   |
| Dry box places |   |   |   | 8 | 7 | 1 | LR-12 |   |   |   |   |
| Jigs read in one day, most |   |   |   | 30 | 18 | 12 | Taylor 16 Jan |   |   |   |   |
| RO water, L per day |   |   |   | 300 | 252 | 48 | LR-12 |   |   |   |   |
| Last reading, days before the 14 August limit |   |   |   | 172 | 171 | 1 | Webb 16 Jan. Counted from Monday 23 February. |   |   |   |   |

**Sheet: Loading**

| Which lot and jig goes in which tank |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Jigs were drawn by lot (random, seed 41). If a jig fails its check, put the spare in and type its number over the old one here. Every other sheet follows. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Times are for compressing. Read F0 30 min later (+/- 2 min), then put the jig straight into its tank. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Load day | Compress at | Tank | Bath, C | Water | Lot | Jig | Specimen mark | Lot | On shelf 12 Jan | In jigs | Witness and unaged | Left |
| 1 | 2026-02-24 | 08:00 | T-1 | 50 | Chloramine | 25-0502 | J-02 | 0502-1 | 25-0288 | 11 | 7 | 0 | 4 |
| 2 | 2026-02-24 | 08:24 | T-1 | 50 | Chloramine | 25-0288 | J-11 | 0288-1 | 25-0341 | 26 | 4 | 0 | 22 |
| 3 | 2026-02-24 | 08:48 | T-1 | 50 | Chloramine | 25-0417 | J-04 | 0417-1 | 25-0417 | 34 | 8 | 19 | 7 |
| 4 | 2026-02-24 | 09:12 | T-1 | 50 | Chloramine | 25-0341 | J-27 | 0341-1 | 25-0463 | 24 | 7 | 0 | 17 |
| 5 | 2026-02-24 | 09:36 | T-1 | 50 | Chloramine | 25-0463 | J-09 | 0463-1 | 25-0502 | 19 | 4 | 0 | 15 |
| 6 | 2026-02-24 | 10:00 | T-1 | 50 | Chloramine | 25-0559 | J-30 | 0559-1 | 25-0559 | 30 | 4 | 0 | 26 |
| 7 | 2026-02-24 | 10:24 | T-2 | 60 | Chloramine | 25-0463 | J-18 | 0463-2 |   |   |   |   |   |
| 8 | 2026-02-24 | 10:48 | T-2 | 60 | Chloramine | 25-0502 | J-28 | 0502-2 |   |   |   |   |   |
| 9 | 2026-02-24 | 11:12 | T-2 | 60 | Chloramine | 25-0417 | J-32 | 0417-2 | Why this layout |   |   |   |   |
| 10 | 2026-02-24 | 11:36 | T-2 | 60 | Chloramine | 25-0341 | J-21 | 0341-2 | Each chloramine tank holds one jig of every lot, so the lots |   |   |   |   |
| 11 | 2026-02-24 | 12:00 | T-2 | 60 | Chloramine | 25-0559 | J-03 | 0559-2 | can be compared tank by tank and a bad tank cannot be |   |   |   |   |
| 12 | 2026-02-24 | 12:24 | T-2 | 60 | Chloramine | 25-0288 | J-23 | 0288-2 | mistaken for a bad lot. |   |   |   |   |
| 13 | 2026-02-24 | 12:48 | T-3 | 75 | Chloramine | 25-0341 | J-24 | 0341-3 |   |   |   |   |   |
| 14 | 2026-02-24 | 13:12 | T-3 | 75 | Chloramine | 25-0463 | J-20 | 0463-3 | Each control tank holds the slowest, the pilot and the fastest |   |   |   |   |
| 15 | 2026-02-24 | 13:36 | T-3 | 75 | Chloramine | 25-0559 | J-35 | 0559-3 | lot from check 25-171. Their mean is close to the six-lot mean. |   |   |   |   |
| 16 | 2026-02-24 | 14:00 | T-3 | 75 | Chloramine | 25-0502 | J-34 | 0502-3 |   |   |   |   |   |
| 17 | 2026-02-24 | 14:24 | T-3 | 75 | Chloramine | 25-0417 | J-01 | 0417-3 | The dry box holds one jig of each lot and a second 25-0417. |   |   |   |   |
| 18 | 2026-02-24 | 14:48 | T-3 | 75 | Chloramine | 25-0288 | J-31 | 0288-3 |   |   |   |   |   |
| 19 | 2026-02-26 | 08:00 | T-5 | 50 | Control | 25-0417 | J-13 | 0417-4 |   |   |   |   |   |
| 20 | 2026-02-26 | 08:24 | T-5 | 50 | Control | 25-0288 | J-25 | 0288-4 |   |   |   |   |   |
| 21 | 2026-02-26 | 08:48 | T-5 | 50 | Control | 25-0463 | J-14 | 0463-4 |   |   |   |   |   |
| 22 | 2026-02-26 | 09:12 | T-6 | 60 | Control | 25-0463 | J-26 | 0463-5 |   |   |   |   |   |
| 23 | 2026-02-26 | 09:36 | T-6 | 60 | Control | 25-0288 | J-36 | 0288-5 |   |   |   |   |   |
| 24 | 2026-02-26 | 10:00 | T-6 | 60 | Control | 25-0417 | J-10 | 0417-5 |   |   |   |   |   |
| 25 | 2026-02-26 | 10:24 | T-7 | 75 | Control | 25-0288 | J-12 | 0288-6 |   |   |   |   |   |
| 26 | 2026-02-26 | 10:48 | T-7 | 75 | Control | 25-0463 | J-15 | 0463-6 |   |   |   |   |   |
| 27 | 2026-02-26 | 11:12 | T-7 | 75 | Control | 25-0417 | J-19 | 0417-6 |   |   |   |   |   |
| 28 | 2026-02-26 | 11:36 | DB-1 | 23 | Dry nitrogen | 25-0417 | J-40 | 0417-7 |   |   |   |   |   |
| 29 | 2026-02-26 | 12:00 | DB-1 | 23 | Dry nitrogen | 25-0417 | J-39 | 0417-8 |   |   |   |   |   |
| 30 | 2026-02-26 | 12:24 | DB-1 | 23 | Dry nitrogen | 25-0502 | J-38 | 0502-4 |   |   |   |   |   |
| 31 | 2026-02-26 | 12:48 | DB-1 | 23 | Dry nitrogen | 25-0463 | J-37 | 0463-7 |   |   |   |   |   |
| 32 | 2026-02-26 | 13:12 | DB-1 | 23 | Dry nitrogen | 25-0559 | J-43 | 0559-4 |   |   |   |   |   |
| 33 | 2026-02-26 | 13:36 | DB-1 | 23 | Dry nitrogen | 25-0288 | J-42 | 0288-7 |   |   |   |   |   |
| 34 | 2026-02-26 | 14:00 | DB-1 | 23 | Dry nitrogen | 25-0341 | J-44 | 0341-4 |   |   |   |   |   |
| Spare stainless jig: J-16 (holds back one of 28 for loading day). No spare plated jig. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Witness cylinders: loose, uncompressed, lot 25-0417, hung on PTFE thread in each tank |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Three per tank, 18 in all, marked W with the tank and number (W1-1, W1-2 and so on). One out at week 12, one at week 24, one held in case the run goes on. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Dates**

| Reading dates and everything round them |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Group A is the three chloramine tanks (Tuesdays). Group B is the three controls and the dry box (Thursdays). Helen has the reader Tuesdays and Thursdays after loading week. |   |   |   |   |   |   |   |
| Date | Day | Elapsed, h | What | Jigs read | Reader day, h | Who | Remark |
| 2026-02-10 | Tue |   | Panel meets on the method |   |   | D. Bradley |   |
| 2026-02-13 | Fri |   | Panel comments due. Nothing is loaded before they are in. |   |   | A. Black | Rev B if needed, 16 to 20 February |
| 2026-02-20 | Fri |   | Jigs back from calibration, tanks free. Clean jigs. Fill control tanks. |   |   | H. Carter | 114 L of RO water |
| 2026-02-23 | Mon |   | Fill chloramine tanks, start feed, bring to temperature. Flex the group A specimens. |   |   | H. Carter | 114 L of RO water plus feed |
| 2026-02-24 | Tue | 0.5 | Load group A. Read F0. | 18 | 7.5 | H. Carter | 24 h after the flex |
| 2026-02-25 | Wed | 24 | Group A 24 h reading. Flex the group B specimens. | 18 | 5.6 | H. Carter |   |
| 2026-02-26 | Thu | 0.5 | Load group B. Read F0. | 16 | 6.7 | H. Carter | 24 h after the flex |
| 2026-02-27 | Fri | 24 | Group B 24 h reading. | 16 | 5.2 | H. Carter |   |
| 2026-03-03 | Tue | 168 | Group A week 1 reading. | 18 | 5.6 | H. Carter |   |
| 2026-03-05 | Thu | 168 | Group B week 1 reading. | 16 | 5.2 | H. Carter |   |
| 2026-03-10 | Tue | 336 | Group A week 2 reading. | 18 | 5.6 | H. Carter |   |
| 2026-03-12 | Thu | 336 | Group B week 2 reading. | 16 | 5.2 | H. Carter |   |
| 2026-03-24 | Tue | 672 | Group A week 4 reading. | 18 | 5.6 | H. Carter |   |
| 2026-03-26 | Thu | 672 | Group B week 4 reading. | 16 | 5.2 | H. Carter |   |
| 2026-04-21 | Tue | 1344 | Group A week 8 reading. | 18 | 5.6 | H. Carter |   |
| 2026-04-23 | Thu | 1344 | Group B week 8 reading. | 16 | 5.2 | H. Carter |   |
| 2026-05-19 | Tue | 2016 | Group A week 12 reading. Pull one witness cylinder per tank. | 18 | 5.6 | H. Carter |   |
| 2026-05-21 | Thu | 2016 | Group B week 12 reading. Pull one witness cylinder per tank. | 16 | 5.2 | H. Carter |   |
| 2026-05-25 | Mon |   | Closed. No water check. |   |   |   | Feed and tanks stay on |
| 2026-06-16 | Tue | 2688 | Group A week 16 reading. | 18 | 5.6 | H. Carter |   |
| 2026-06-18 | Thu | 2688 | Group B week 16 reading. | 16 | 5.2 | H. Carter |   |
| 2026-06-29 | Mon |   | Plant shutdown to 3 July. No force readings. Daily water check only. |   |   | M. Taylor | No reading is due this week |
| 2026-07-14 | Tue | 3360 | Group A week 20 reading. | 18 | 5.6 | H. Carter |   |
| 2026-07-16 | Thu | 3360 | Group B week 20 reading. | 16 | 5.2 | H. Carter |   |
| 2026-07-28 | Tue | 3696 | Group A week 22 reading. | 18 | 5.6 | H. Carter |   |
| 2026-07-30 | Thu | 3696 | Group B week 22 reading. | 16 | 5.2 | H. Carter |   |
| 2026-08-11 | Tue | 4032 | Group A week 24 reading. Pull one witness cylinder per tank. | 18 | 5.6 | H. Carter |   |
| 2026-08-13 | Thu | 4032 | Group B week 24 reading. Pull one witness cylinder per tank. | 16 | 5.2 | H. Carter | Last reading |
| 2026-08-14 | Fri |   | Latest date for a last reading. One day in hand. |   |   | C. Webb |   |
| 2026-08-31 | Mon |   | Signed report due with the utility. |   |   | C. Webb |   |
| Reader day: 2 h standing at 23 C plus 12 min a jig. Loading day: one jig compressed every 24 min, each read 30 min later. |   |   |   |   |   |   |   |
| Tanks come out one at a time so that no jig is out of its water for more than about 3.5 h. Over the run that is under 1 % of the exposure. |   |   |   |   |   |   |   |
| If a Tuesday is lost, read group A that Thursday with the control tanks (27 jigs, limit 30) and leave the dry box until its next date. |   |   |   |   |   |   |   |
| If any other reading is missed, carry on. The calculation takes blanks. Without week 24 the answer stays marked provisional. |   |   |   |   |   |   |   |

**Sheet: Results**

| Results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Type force readings, in newtons at 23 C, in the yellow cells from row 25. The answer builds itself below. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The answer |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Class |   |   | F/F0, best estimate |   | F/F0, lower 95 % bound |   | F/F0 needed |   | Line force at lower bound, N/mm |   | Line force needed, N/mm |   | Supported? |   |   |
| Class 30: 30 years |   |   |   |   |   |   | 0.4825 |   |   |   | 5.75 |   | waiting for readings |   |   |
| Class 50: 50 years |   |   |   |   |   |   | 0.4825 |   |   |   | 5.75 |   | waiting for readings |   |   |
| Highest class supported |   |   |   |   |   | waiting for readings |   |   |   |   |   |   |   |   |   |
| Life supported at one-sided 95 %, years |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Validity checks |   |   |   |   |   | 0 ok, 0 failed, 20 waiting (Calc, step 8) |   |   |   |   |   |   |   |   |   |
| Chloramine activation energy, kJ/mol |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rate in service, best and upper 95 %, per h |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| For information: lower bound, average lot, 30 y and 50 y |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The decision is taken on the lower bound for a future production lot, at the least squeeze the drawing allows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Supported means the lower bound is at or above the ratio needed and every validity check is ok. Compare unrounded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Readings from week 1 on are used. A jig needs four of them, so the first provisional answer appears at week 8. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Force readings, N, at 23 C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Group A due |   | 2026-02-24 | 2026-02-25 | 2026-03-03 | 2026-03-10 | 2026-03-24 | 2026-04-21 | 2026-05-19 | 2026-06-16 | 2026-07-14 | 2026-07-28 |
|   |   |   |   | Group B due |   | 2026-02-26 | 2026-02-27 | 2026-03-05 | 2026-03-12 | 2026-03-26 | 2026-04-23 | 2026-05-21 | 2026-06-18 | 2026-07-16 | 2026-07-30 |
| No. | Tank | Bath, C | Water | Lot | Jig | F0, 30 min | 24 h | Week 1 | Week 2 | Week 4 | Week 8 | Week 12 | Week 16 | Week 20 | Week 22 |
| 1 | T-1 | 50 | Chloramine | 25-0502 | J-02 |   |   |   |   |   |   |   |   |   |   |
| 2 | T-1 | 50 | Chloramine | 25-0288 | J-11 |   |   |   |   |   |   |   |   |   |   |
| 3 | T-1 | 50 | Chloramine | 25-0417 | J-04 |   |   |   |   |   |   |   |   |   |   |
| 4 | T-1 | 50 | Chloramine | 25-0341 | J-27 |   |   |   |   |   |   |   |   |   |   |
| 5 | T-1 | 50 | Chloramine | 25-0463 | J-09 |   |   |   |   |   |   |   |   |   |   |
| 6 | T-1 | 50 | Chloramine | 25-0559 | J-30 |   |   |   |   |   |   |   |   |   |   |
| 7 | T-2 | 60 | Chloramine | 25-0463 | J-18 |   |   |   |   |   |   |   |   |   |   |
| 8 | T-2 | 60 | Chloramine | 25-0502 | J-28 |   |   |   |   |   |   |   |   |   |   |
| 9 | T-2 | 60 | Chloramine | 25-0417 | J-32 |   |   |   |   |   |   |   |   |   |   |
| 10 | T-2 | 60 | Chloramine | 25-0341 | J-21 |   |   |   |   |   |   |   |   |   |   |
| 11 | T-2 | 60 | Chloramine | 25-0559 | J-03 |   |   |   |   |   |   |   |   |   |   |
| 12 | T-2 | 60 | Chloramine | 25-0288 | J-23 |   |   |   |   |   |   |   |   |   |   |
| 13 | T-3 | 75 | Chloramine | 25-0341 | J-24 |   |   |   |   |   |   |   |   |   |   |
| 14 | T-3 | 75 | Chloramine | 25-0463 | J-20 |   |   |   |   |   |   |   |   |   |   |
| 15 | T-3 | 75 | Chloramine | 25-0559 | J-35 |   |   |   |   |   |   |   |   |   |   |
| 16 | T-3 | 75 | Chloramine | 25-0502 | J-34 |   |   |   |   |   |   |   |   |   |   |
| 17 | T-3 | 75 | Chloramine | 25-0417 | J-01 |   |   |   |   |   |   |   |   |   |   |
| 18 | T-3 | 75 | Chloramine | 25-0288 | J-31 |   |   |   |   |   |   |   |   |   |   |
| 19 | T-5 | 50 | Control | 25-0417 | J-13 |   |   |   |   |   |   |   |   |   |   |
| 20 | T-5 | 50 | Control | 25-0288 | J-25 |   |   |   |   |   |   |   |   |   |   |
| 21 | T-5 | 50 | Control | 25-0463 | J-14 |   |   |   |   |   |   |   |   |   |   |
| 22 | T-6 | 60 | Control | 25-0463 | J-26 |   |   |   |   |   |   |   |   |   |   |
| 23 | T-6 | 60 | Control | 25-0288 | J-36 |   |   |   |   |   |   |   |   |   |   |
| 24 | T-6 | 60 | Control | 25-0417 | J-10 |   |   |   |   |   |   |   |   |   |   |
| 25 | T-7 | 75 | Control | 25-0288 | J-12 |   |   |   |   |   |   |   |   |   |   |
| 26 | T-7 | 75 | Control | 25-0463 | J-15 |   |   |   |   |   |   |   |   |   |   |
| 27 | T-7 | 75 | Control | 25-0417 | J-19 |   |   |   |   |   |   |   |   |   |   |
| 28 | DB-1 | 23 | Dry nitrogen | 25-0417 | J-40 |   |   |   |   |   |   |   |   |   |   |
| 29 | DB-1 | 23 | Dry nitrogen | 25-0417 | J-39 |   |   |   |   |   |   |   |   |   |   |
| 30 | DB-1 | 23 | Dry nitrogen | 25-0502 | J-38 |   |   |   |   |   |   |   |   |   |   |
| 31 | DB-1 | 23 | Dry nitrogen | 25-0463 | J-37 |   |   |   |   |   |   |   |   |   |   |
| 32 | DB-1 | 23 | Dry nitrogen | 25-0559 | J-43 |   |   |   |   |   |   |   |   |   |   |
| 33 | DB-1 | 23 | Dry nitrogen | 25-0288 | J-42 |   |   |   |   |   |   |   |   |   |   |
| 34 | DB-1 | 23 | Dry nitrogen | 25-0341 | J-44 |   |   |   |   |   |   |   |   |   |   |
| Orange: more than 1 % above, or more than 15 % below, the reading before. Read that jig again before it goes back. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Actual date and time, if different from the plan (time the first jig in the tank was read; for F0, time it was compressed). Leave blank if the plan was kept. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Tank | Bath, C | Water |   |   | F0, 30 min | 24 h | Week 1 | Week 2 | Week 4 | Week 8 | Week 12 | Week 16 | Week 20 | Week 22 |
|   | T-1 | 50 | Chloramine |   |   |   |   |   |   |   |   |   |   |   |   |
|   | T-2 | 60 | Chloramine |   |   |   |   |   |   |   |   |   |   |   |   |
|   | T-3 | 75 | Chloramine |   |   |   |   |   |   |   |   |   |   |   |   |
|   | T-5 | 50 | Control |   |   |   |   |   |   |   |   |   |   |   |   |

… (12 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: Water log**

| Water log |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One row each working morning. Type in the yellow cells. The weekly columns are yellow on the days they are due. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | T-1, 50 C, chloramine |   |   | T-2, 60 C, chloramine |   |   | T-3, 75 C, chloramine |   |   | T-5, 50 C, control |   | T-6, 60 C, control |   |
| Date | Day | Days since last | Bath, C | NH2Cl, mg/L | pH | Bath, C | NH2Cl, mg/L | pH | Bath, C | NH2Cl, mg/L | pH | Bath, C | pH | Bath, C | pH |
| 2026-02-24 | Tue | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-02-25 | Wed | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-02-26 | Thu | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-02-27 | Fri | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-02 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-03 | Tue | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-04 | Wed | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-05 | Thu | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-06 | Fri | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-09 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-10 | Tue | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-11 | Wed | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-12 | Thu | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-13 | Fri | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-16 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-17 | Tue | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-18 | Wed | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-19 | Thu | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-20 | Fri | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-23 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-24 | Tue | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-25 | Wed | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-26 | Thu | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-27 | Fri | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-30 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-03-31 | Tue | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-01 | Wed | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-02 | Thu | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-03 | Fri | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-06 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-07 | Tue | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-08 | Wed | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-09 | Thu | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-10 | Fri | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-13 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-14 | Tue | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-15 | Wed | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-16 | Thu | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-17 | Fri | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-20 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-21 | Tue | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-22 | Wed | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-23 | Thu | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-24 | Fri | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-27 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-28 | Tue | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-29 | Wed | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-04-30 | Thu | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-05-01 | Fri | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-05-04 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-05-05 | Tue | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-05-06 | Wed | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-05-07 | Thu | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-05-08 | Fri | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-05-11 | Mon | 3 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2026-05-12 | Tue | 1 |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (72 more rows and more columns in the original file)

**Sheet: Calc**

| Calculation |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Nothing to type here. The steps follow CTM-041 section 9. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 1. Hours since compression |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Tank | Bath, C | Water |   |   | F0, 30 min | 24 h | Week 1 | Week 2 | Week 4 | Week 8 | Week 12 | Week 16 | Week 20 | Week 22 |
|   | Plan |   |   |   |   | 0.5 | 24 | 168 | 336 | 672 | 1344 | 2016 | 2688 | 3360 | 3696 |
|   | T-1 | 50 | Chloramine |   |   | 0.5 | 24 | 168 | 336 | 672 | 1344 | 2016 | 2688 | 3360 | 3696 |
|   | T-2 | 60 | Chloramine |   |   | 0.5 | 24 | 168 | 336 | 672 | 1344 | 2016 | 2688 | 3360 | 3696 |
|   | T-3 | 75 | Chloramine |   |   | 0.5 | 24 | 168 | 336 | 672 | 1344 | 2016 | 2688 | 3360 | 3696 |
|   | T-5 | 50 | Control |   |   | 0.5 | 24 | 168 | 336 | 672 | 1344 | 2016 | 2688 | 3360 | 3696 |
|   | T-6 | 60 | Control |   |   | 0.5 | 24 | 168 | 336 | 672 | 1344 | 2016 | 2688 | 3360 | 3696 |
|   | T-7 | 75 | Control |   |   | 0.5 | 24 | 168 | 336 | 672 | 1344 | 2016 | 2688 | 3360 | 3696 |
|   | DB-1 | 23 | Dry nitrogen |   |   | 0.5 | 24 | 168 | 336 | 672 | 1344 | 2016 | 2688 | 3360 | 3696 |
| Step 2. F/F0 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Tank | Bath, C | Water | Lot | Jig | F0, 30 min | 24 h | Week 1 | Week 2 | Week 4 | Week 8 | Week 12 | Week 16 | Week 20 | Week 22 |
| 1 | T-1 | 50 | Chloramine | 25-0502 | J-02 |   |   |   |   |   |   |   |   |   |   |
| 2 | T-1 | 50 | Chloramine | 25-0288 | J-11 |   |   |   |   |   |   |   |   |   |   |
| 3 | T-1 | 50 | Chloramine | 25-0417 | J-04 |   |   |   |   |   |   |   |   |   |   |
| 4 | T-1 | 50 | Chloramine | 25-0341 | J-27 |   |   |   |   |   |   |   |   |   |   |
| 5 | T-1 | 50 | Chloramine | 25-0463 | J-09 |   |   |   |   |   |   |   |   |   |   |
| 6 | T-1 | 50 | Chloramine | 25-0559 | J-30 |   |   |   |   |   |   |   |   |   |   |
| 7 | T-2 | 60 | Chloramine | 25-0463 | J-18 |   |   |   |   |   |   |   |   |   |   |
| 8 | T-2 | 60 | Chloramine | 25-0502 | J-28 |   |   |   |   |   |   |   |   |   |   |
| 9 | T-2 | 60 | Chloramine | 25-0417 | J-32 |   |   |   |   |   |   |   |   |   |   |
| 10 | T-2 | 60 | Chloramine | 25-0341 | J-21 |   |   |   |   |   |   |   |   |   |   |
| 11 | T-2 | 60 | Chloramine | 25-0559 | J-03 |   |   |   |   |   |   |   |   |   |   |
| 12 | T-2 | 60 | Chloramine | 25-0288 | J-23 |   |   |   |   |   |   |   |   |   |   |
| 13 | T-3 | 75 | Chloramine | 25-0341 | J-24 |   |   |   |   |   |   |   |   |   |   |
| 14 | T-3 | 75 | Chloramine | 25-0463 | J-20 |   |   |   |   |   |   |   |   |   |   |
| 15 | T-3 | 75 | Chloramine | 25-0559 | J-35 |   |   |   |   |   |   |   |   |   |   |
| 16 | T-3 | 75 | Chloramine | 25-0502 | J-34 |   |   |   |   |   |   |   |   |   |   |
| 17 | T-3 | 75 | Chloramine | 25-0417 | J-01 |   |   |   |   |   |   |   |   |   |   |
| 18 | T-3 | 75 | Chloramine | 25-0288 | J-31 |   |   |   |   |   |   |   |   |   |   |
| 19 | T-5 | 50 | Control | 25-0417 | J-13 |   |   |   |   |   |   |   |   |   |   |
| 20 | T-5 | 50 | Control | 25-0288 | J-25 |   |   |   |   |   |   |   |   |   |   |
| 21 | T-5 | 50 | Control | 25-0463 | J-14 |   |   |   |   |   |   |   |   |   |   |
| 22 | T-6 | 60 | Control | 25-0463 | J-26 |   |   |   |   |   |   |   |   |   |   |
| 23 | T-6 | 60 | Control | 25-0288 | J-36 |   |   |   |   |   |   |   |   |   |   |
| 24 | T-6 | 60 | Control | 25-0417 | J-10 |   |   |   |   |   |   |   |   |   |   |
| 25 | T-7 | 75 | Control | 25-0288 | J-12 |   |   |   |   |   |   |   |   |   |   |
| 26 | T-7 | 75 | Control | 25-0463 | J-15 |   |   |   |   |   |   |   |   |   |   |
| 27 | T-7 | 75 | Control | 25-0417 | J-19 |   |   |   |   |   |   |   |   |   |   |
| 28 | DB-1 | 23 | Dry nitrogen | 25-0417 | J-40 |   |   |   |   |   |   |   |   |   |   |
| 29 | DB-1 | 23 | Dry nitrogen | 25-0417 | J-39 |   |   |   |   |   |   |   |   |   |   |
| 30 | DB-1 | 23 | Dry nitrogen | 25-0502 | J-38 |   |   |   |   |   |   |   |   |   |   |
| 31 | DB-1 | 23 | Dry nitrogen | 25-0463 | J-37 |   |   |   |   |   |   |   |   |   |   |
| 32 | DB-1 | 23 | Dry nitrogen | 25-0559 | J-43 |   |   |   |   |   |   |   |   |   |   |
| 33 | DB-1 | 23 | Dry nitrogen | 25-0288 | J-42 |   |   |   |   |   |   |   |   |   |   |
| 34 | DB-1 | 23 | Dry nitrogen | 25-0341 | J-44 |   |   |   |   |   |   |   |   |   |   |
| Step 3. Physical relaxation from the nitrogen jigs: F/F0 = 1 - b log10(t/0.5), straight line through 1 at 0.5 h |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Tank |   |   | Lot | Jig | (1-R) x log | (1-R) x log | (1-R) x log | (1-R) x log | (1-R) x log | (1-R) x log | (1-R) x log | (1-R) x log | (1-R) x log | (1-R) x log |
| 28 | DB-1 |   |   | 25-0417 | J-40 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 29 | DB-1 |   |   | 25-0417 | J-39 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 30 | DB-1 |   |   | 25-0502 | J-38 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 31 | DB-1 |   |   | 25-0463 | J-37 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 32 | DB-1 |   |   | 25-0559 | J-43 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 33 | DB-1 |   |   | 25-0288 | J-42 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 34 | DB-1 |   |   | 25-0341 | J-44 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| b used (mean of the jigs; the pilot figure until there are readings) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 4. Chemical loss y = -ln(R / physical), week 1 on, and its slope against time for each jig |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Tank | Bath, C | Water | Lot | Jig |   |   | Week 1 | Week 2 | Week 4 | Week 8 | Week 12 | Week 16 | Week 20 | Week 22 |

… (167 more rows and more columns in the original file)

**Sheet: EXAMPLE Results**

| Results (example) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MADE-UP NUMBERS. This sheet shows the workbook working. None of these readings was taken. Do not quote. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| The answer |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Class |   |   | F/F0, best estimate |   | F/F0, lower 95 % bound |   | F/F0 needed |   | Line force at lower bound, N/mm |   | Line force needed, N/mm |   | Supported? |   |   |
| Class 30: 30 years |   |   | 0.5848 |   | 0.5204 |   | 0.4825 |   | 6.2017 |   | 5.75 |   | YES |   |   |
| Class 50: 50 years |   |   | 0.4721 |   | 0.3888 |   | 0.4825 |   | 4.6329 |   | 5.75 |   | NO |   |   |
| Highest class supported |   |   |   |   |   | Class 30 |   |   |   |   |   |   |   |   |   |
| Life supported at one-sided 95 %, years |   |   |   |   |   | 35 |   |   |   |   |   |   |   |   |   |
| Validity checks |   |   |   |   |   | 20 ok, 0 failed, 0 waiting (Calc, step 8) |   |   |   |   |   |   |   |   |   |
| Chloramine activation energy, kJ/mol |   |   |   |   |   | 60.2024 |   |   |   |   |   |   |   |   |   |
| Rate in service, best and upper 95 %, per h |   |   |   |   |   | 1.16E-06  and  1.61E-06 |   |   |   |   |   |   |   |   |   |
| For information: lower bound, average lot, 30 y and 50 y |   |   |   |   |   | 0.537  and  0.409 |   |   |   |   |   |   |   |   |   |
| The decision is taken on the lower bound for a future production lot, at the least squeeze the drawing allows. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Supported means the lower bound is at or above the ratio needed and every validity check is ok. Compare unrounded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Readings from week 1 on are used. A jig needs four of them, so the first provisional answer appears at week 8. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Force readings, N, at 23 C |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   | Group A due |   | 2026-02-24 | 2026-02-25 | 2026-03-03 | 2026-03-10 | 2026-03-24 | 2026-04-21 | 2026-05-19 | 2026-06-16 | 2026-07-14 | 2026-07-28 |
|   |   |   |   | Group B due |   | 2026-02-26 | 2026-02-27 | 2026-03-05 | 2026-03-12 | 2026-03-26 | 2026-04-23 | 2026-05-21 | 2026-06-18 | 2026-07-16 | 2026-07-30 |
| No. | Tank | Bath, C | Water | Lot | Jig | F0, 30 min | 24 h | Week 1 | Week 2 | Week 4 | Week 8 | Week 12 | Week 16 | Week 20 | Week 22 |
| 1 | T-1 | 50 | Chloramine | 25-0502 | J-02 | 126 | 118.3 | 114.4 | 112.2 | 110.6 | 108.3 | 106.9 | 105.8 | 104.5 | 104 |
| 2 | T-1 | 50 | Chloramine | 25-0288 | J-11 | 126.3 | 118.8 | 114.9 | 113.1 | 111.5 | 109.4 | 107.7 | 106.4 | 105.3 | 104.7 |
| 3 | T-1 | 50 | Chloramine | 25-0417 | J-04 | 125.4 | 117.5 | 114 | 112.1 | 110.4 | 108 | 106.6 | 105.2 | 104 | 103.3 |
| 4 | T-1 | 50 | Chloramine | 25-0341 | J-27 | 129.6 | 121.9 | 117.4 | 115.9 | 114 | 111.4 | 109.3 | 108.1 | 107 | 106.1 |
| 5 | T-1 | 50 | Chloramine | 25-0463 | J-09 | 128 | 120.5 | 116.3 | 114.6 | 112.7 | 110.6 | 108.3 | 106.8 | 105.5 | 104.5 |
| 6 | T-1 | 50 | Chloramine | 25-0559 | J-30 | 124.2 | 116.3 | 112.2 | 111 | 109.3 | 107.2 | 105.8 | 104.6 | 103.3 | 102.8 |
| 7 | T-2 | 60 | Chloramine | 25-0463 | J-18 | 123.6 | 116.1 | 111.8 | 110 | 107.5 | 103.6 | 101 | 98.7 | 96.4 | 94.9 |
| 8 | T-2 | 60 | Chloramine | 25-0502 | J-28 | 125.1 | 117.6 | 113 | 111.7 | 109.3 | 106.1 | 103.8 | 101.3 | 99.7 | 98.9 |
| 9 | T-2 | 60 | Chloramine | 25-0417 | J-32 | 125.3 | 117.9 | 113.4 | 111.5 | 109.4 | 106.5 | 103.5 | 101.3 | 98.8 | 98.3 |
| 10 | T-2 | 60 | Chloramine | 25-0341 | J-21 | 128.7 | 120.9 | 116.5 | 114.2 | 111.7 | 108.6 | 105.7 | 103.7 | 100.8 | 99.7 |
| 11 | T-2 | 60 | Chloramine | 25-0559 | J-03 | 122.7 | 115.2 | 111 | 109.1 | 107.3 | 104.4 | 102 | 99.8 | 98 | 97.1 |
| 12 | T-2 | 60 | Chloramine | 25-0288 | J-23 | 127.2 | 119.6 | 115.5 | 113.5 | 111.7 | 109 | 106.6 | 104.5 | 102.8 | 101.8 |
| 13 | T-3 | 75 | Chloramine | 25-0341 | J-24 | 125.6 | 117.6 | 112.1 | 109 | 104.4 | 97.2 | 90.9 | 85.1 | 79.6 | 77.2 |
| 14 | T-3 | 75 | Chloramine | 25-0463 | J-20 | 127.9 | 120 | 114.4 | 110.8 | 106.1 | 98.1 | 91 | 84.9 | 79.8 | 76.6 |
| 15 | T-3 | 75 | Chloramine | 25-0559 | J-35 | 124.8 | 116.9 | 111.7 | 109 | 105.4 | 99 | 93.4 | 88.7 | 84.1 | 81.8 |
| 16 | T-3 | 75 | Chloramine | 25-0502 | J-34 | 126.5 | 118.6 | 113.4 | 110.5 | 106.5 | 100.4 | 94.3 | 89.4 | 84.5 | 82.4 |
| 17 | T-3 | 75 | Chloramine | 25-0417 | J-01 | 124.4 | 116.7 | 111.5 | 108.6 | 104.6 | 97.8 | 91.8 | 86.2 | 81.4 | 79 |
| 18 | T-3 | 75 | Chloramine | 25-0288 | J-31 | 129.7 | 121.4 | 116.4 | 113.6 | 110.1 | 103.6 | 98 | 93.5 | 88.3 | 86.5 |
| 19 | T-5 | 50 | Control | 25-0417 | J-13 | 127.1 | 119.3 | 115.7 | 113.6 | 112.5 | 111.1 | 110 | 109.1 | 108.8 | 108.5 |
| 20 | T-5 | 50 | Control | 25-0288 | J-25 | 128.8 | 120.9 | 116.7 | 115.6 | 114.4 | 112.6 | 112 | 111.2 | 110.5 | 109.9 |
| 21 | T-5 | 50 | Control | 25-0463 | J-14 | 123.3 | 116 | 111.9 | 110 | 109.1 | 107.6 | 106.8 | 105.6 | 105 | 104.9 |
| 22 | T-6 | 60 | Control | 25-0463 | J-26 | 123.5 | 116 | 112 | 110.7 | 109.2 | 107.5 | 106.2 | 105.1 | 104 | 103.6 |
| 23 | T-6 | 60 | Control | 25-0288 | J-36 | 123.2 | 115.7 | 111.4 | 110 | 108.4 | 106.4 | 105.5 | 104.7 | 103.9 | 103.5 |
| 24 | T-6 | 60 | Control | 25-0417 | J-10 | 126.8 | 118.9 | 115.4 | 113.6 | 112.1 | 110.1 | 108.7 | 108.3 | 107.1 | 106.9 |
| 25 | T-7 | 75 | Control | 25-0288 | J-12 | 125.6 | 117.8 | 113.5 | 112.3 | 109.9 | 106.6 | 103.9 | 101.5 | 99.4 | 98.3 |
| 26 | T-7 | 75 | Control | 25-0463 | J-15 | 127.6 | 119.9 | 115.8 | 113.8 | 110.7 | 106.9 | 103.6 | 100.2 | 97.4 | 96.1 |
| 27 | T-7 | 75 | Control | 25-0417 | J-19 | 125.1 | 117.1 | 113 | 111.4 | 108.8 | 105 | 101.9 | 99.4 | 96.9 | 95.6 |
| 28 | DB-1 | 23 | Dry nitrogen | 25-0417 | J-40 | 127.3 | 118.9 | 115.6 | 114.1 | 112.9 | 111.2 | 110.5 | 110.1 | 108.8 | 109.5 |
| 29 | DB-1 | 23 | Dry nitrogen | 25-0417 | J-39 | 122.4 | 115.2 | 111.3 | 110.5 | 109 | 107.7 | 107.1 | 106.4 | 106.1 | 106 |
| 30 | DB-1 | 23 | Dry nitrogen | 25-0502 | J-38 | 127.6 | 119.4 | 115.7 | 114.3 | 112.9 | 111.2 | 110.6 | 110.2 | 109.7 | 109.8 |
| 31 | DB-1 | 23 | Dry nitrogen | 25-0463 | J-37 | 125.1 | 117.5 | 113.6 | 112 | 111.1 | 109.9 | 109.1 | 108.1 | 107.9 | 108.1 |
| 32 | DB-1 | 23 | Dry nitrogen | 25-0559 | J-43 | 126.7 | 119.2 | 115.3 | 114.2 | 112.4 | 111 | 109.9 | 109.5 | 109 | 108.9 |
| 33 | DB-1 | 23 | Dry nitrogen | 25-0288 | J-42 | 128.4 | 120.8 | 116.6 | 115.5 | 114.4 | 112.5 | 111.9 | 111.3 | 110.9 | 110.7 |
| 34 | DB-1 | 23 | Dry nitrogen | 25-0341 | J-44 | 125.6 | 117.9 | 114 | 113 | 111.3 | 110.3 | 109.4 | 108.6 | 108.5 | 108 |
| Orange: more than 1 % above, or more than 15 % below, the reading before. Read that jig again before it goes back. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Actual date and time, if different from the plan (time the first jig in the tank was read; for F0, time it was compressed). Leave blank if the plan was kept. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Tank | Bath, C | Water |   |   | F0, 30 min | 24 h | Week 1 | Week 2 | Week 4 | Week 8 | Week 12 | Week 16 | Week 20 | Week 22 |
|   | T-1 | 50 | Chloramine |   |   |   |   |   |   |   |   |   |   |   |   |
|   | T-2 | 60 | Chloramine |   |   |   |   |   |   |   |   |   |   |   |   |
|   | T-3 | 75 | Chloramine |   |   |   |   |   |   |   |   |   |   |   |   |
|   | T-5 | 50 | Control |   |   |   |   |   |   |   |   |   |   |   |   |

… (12 more rows and more columns in the original file)

(1 chart on this sheet)

**Sheet: EXAMPLE Water log**

| Water log (example) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| MADE-UP NUMBERS. This sheet shows the workbook working. None of these readings was taken. Do not quote. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | T-1, 50 C, chloramine |   |   | T-2, 60 C, chloramine |   |   | T-3, 75 C, chloramine |   |   | T-5, 50 C, control |   | T-6, 60 C, control |   |
| Date | Day | Days since last | Bath, C | NH2Cl, mg/L | pH | Bath, C | NH2Cl, mg/L | pH | Bath, C | NH2Cl, mg/L | pH | Bath, C | pH | Bath, C | pH |
| 2026-02-24 | Tue | 1 | 50.1 | 4.05 | 8.26 | 59.8 | 3.93 | 8.23 | 75.1 | 4.07 | 8.25 | 49.9 | 8.31 | 60.1 | 8.3 |
| 2026-02-25 | Wed | 1 | 49.9 | 3.9 | 8.2 | 59.9 | 3.86 | 8.28 | 75.1 | 3.93 | 8.17 | 49.9 | 8.3 | 60.1 | 8.25 |
| 2026-02-26 | Thu | 1 | 50 | 4.12 | 8.24 | 59.9 | 4.05 | 8.25 | 75 | 3.96 | 8.27 | 49.9 | 8.3 | 60.2 | 8.25 |
| 2026-02-27 | Fri | 1 | 50 | 4.2 | 8.3 | 59.8 | 3.98 | 8.29 | 75 | 4.01 | 8.27 | 50.1 | 8.34 | 60 | 8.31 |
| 2026-03-02 | Mon | 3 | 49.9 | 3.97 | 8.26 | 60 | 4.07 | 8.22 | 75 | 4.01 | 8.19 | 50 | 8.3 | 60.2 | 8.32 |
| 2026-03-03 | Tue | 1 | 50 | 4.05 | 8.27 | 59.9 | 3.87 | 8.27 | 75 | 4.05 | 8.3 | 50 | 8.32 | 60 | 8.33 |
| 2026-03-04 | Wed | 1 | 49.9 | 4.05 | 8.2 | 59.7 | 3.94 | 8.23 | 75.1 | 4.15 | 8.24 | 49.9 | 8.31 | 60.1 | 8.29 |
| 2026-03-05 | Thu | 1 | 50.1 | 3.93 | 8.27 | 59.9 | 3.88 | 8.28 | 75 | 4.04 | 8.28 | 50 | 8.28 | 60 | 8.24 |
| 2026-03-06 | Fri | 1 | 49.8 | 4.1 | 8.2 | 60 | 3.89 | 8.3 | 75.1 | 3.81 | 8.32 | 50.1 | 8.3 | 60 | 8.3 |
| 2026-03-09 | Mon | 3 | 50 | 4.02 | 8.24 | 59.9 | 3.86 | 8.32 | 75 | 4.04 | 8.27 | 49.9 | 8.29 | 60 | 8.3 |
| 2026-03-10 | Tue | 1 | 50 | 3.93 | 8.28 | 60.1 | 3.84 | 8.26 | 75 | 3.79 | 8.3 | 50 | 8.3 | 60 | 8.31 |
| 2026-03-11 | Wed | 1 | 49.9 | 3.91 | 8.32 | 59.9 | 4 | 8.27 | 75 | 3.9 | 8.3 | 50 | 8.3 | 60 | 8.34 |
| 2026-03-12 | Thu | 1 | 50 | 3.9 | 8.31 | 60 | 3.96 | 8.29 | 75.1 | 4.02 | 8.31 | 50 | 8.35 | 59.9 | 8.33 |
| 2026-03-13 | Fri | 1 | 50.2 | 4.15 | 8.22 | 59.8 | 4.04 | 8.23 | 75.1 | 4.03 | 8.2 | 49.8 | 8.31 | 60 | 8.29 |
| 2026-03-16 | Mon | 3 | 49.9 | 4.01 | 8.23 | 59.8 | 4.02 | 8.27 | 75.1 | 3.86 | 8.24 | 49.9 | 8.27 | 60.1 | 8.28 |
| 2026-03-17 | Tue | 1 | 50 | 4.02 | 8.21 | 59.9 | 4.04 | 8.27 | 75.1 | 3.92 | 8.32 | 50 | 8.23 | 60 | 8.24 |
| 2026-03-18 | Wed | 1 | 50.2 | 4.02 | 8.22 | 59.8 | 4.07 | 8.28 | 75.1 | 3.95 | 8.27 | 50.1 | 8.32 | 60.1 | 8.27 |
| 2026-03-19 | Thu | 1 | 50.2 | 3.91 | 8.26 | 59.9 | 3.85 | 8.34 | 75.2 | 3.91 | 8.3 | 50 | 8.22 | 60.1 | 8.3 |
| 2026-03-20 | Fri | 1 | 50 | 4 | 8.32 | 60 | 3.97 | 8.33 | 75 | 3.91 | 8.2 | 50.2 | 8.33 | 60.1 | 8.32 |
| 2026-03-23 | Mon | 3 | 50 | 4 | 8.27 | 60.1 | 4.02 | 8.27 | 75 | 3.89 | 8.33 | 50.1 | 8.3 | 60 | 8.27 |
| 2026-03-24 | Tue | 1 | 50.1 | 3.88 | 8.26 | 59.8 | 4.05 | 8.24 | 75.1 | 4.09 | 8.26 | 49.9 | 8.31 | 60 | 8.27 |
| 2026-03-25 | Wed | 1 | 50 | 4 | 8.23 | 60 | 3.86 | 8.23 | 75.2 | 3.87 | 8.31 | 50.2 | 8.31 | 60.1 | 8.36 |
| 2026-03-26 | Thu | 1 | 49.9 | 4.02 | 8.33 | 60 | 3.89 | 8.24 | 75 | 3.98 | 8.26 | 50 | 8.31 | 60 | 8.3 |
| 2026-03-27 | Fri | 1 | 50.1 | 4.19 | 8.29 | 59.9 | 3.82 | 8.29 | 74.9 | 3.82 | 8.3 | 50.1 | 8.3 | 59.9 | 8.29 |
| 2026-03-30 | Mon | 3 | 50.3 | 4.04 | 8.24 | 59.8 | 3.96 | 8.26 | 74.9 | 3.96 | 8.22 | 50.1 | 8.33 | 60.1 | 8.29 |
| 2026-03-31 | Tue | 1 | 49.9 | 4.09 | 8.26 | 59.9 | 4.06 | 8.2 | 75 | 3.97 | 8.29 | 50 | 8.33 | 60.1 | 8.26 |
| 2026-04-01 | Wed | 1 | 50.1 | 3.85 | 8.32 | 60 | 4.09 | 8.25 | 75 | 3.85 | 8.37 | 50 | 8.35 | 60 | 8.3 |
| 2026-04-02 | Thu | 1 | 50.1 | 3.91 | 8.31 | 60 | 3.88 | 8.25 | 75 | 3.95 | 8.25 | 49.9 | 8.29 | 59.9 | 8.26 |
| 2026-04-03 | Fri | 1 | 49.9 | 4.02 | 8.24 | 59.8 | 4.05 | 8.25 | 75.2 | 3.88 | 8.29 | 50 | 8.28 | 60.1 | 8.3 |
| 2026-04-06 | Mon | 3 | 49.9 | 4.01 | 8.27 | 60 | 3.89 | 8.27 | 74.9 | 4.01 | 8.23 | 49.8 | 8.3 | 60.2 | 8.25 |
| 2026-04-07 | Tue | 1 | 50 | 4.07 | 8.24 | 60 | 3.88 | 8.22 | 74.9 | 4.12 | 8.26 | 50 | 8.3 | 60.1 | 8.3 |
| 2026-04-08 | Wed | 1 | 49.9 | 3.93 | 8.22 | 60 | 4.04 | 8.23 | 74.9 | 3.92 | 8.33 | 49.7 | 8.32 | 59.9 | 8.33 |
| 2026-04-09 | Thu | 1 | 49.9 | 3.93 | 8.33 | 60 | 3.93 | 8.24 | 74.9 | 3.91 | 8.27 | 50 | 8.3 | 59.9 | 8.3 |
| 2026-04-10 | Fri | 1 | 50.2 | 4.01 | 8.24 | 59.9 | 3.92 | 8.24 | 75.1 | 3.86 | 8.29 | 50 | 8.31 | 60 | 8.28 |
| 2026-04-13 | Mon | 3 | 50 | 4.04 | 8.27 | 59.8 | 3.98 | 8.22 | 75 | 3.31 | 8.19 | 50 | 8.3 | 60 | 8.29 |
| 2026-04-14 | Tue | 1 | 49.9 | 4.04 | 8.28 | 59.9 | 3.93 | 8.29 | 74.9 | 3.99 | 8.28 | 50 | 8.31 | 60 | 8.29 |
| 2026-04-15 | Wed | 1 | 50.1 | 3.88 | 8.29 | 60 | 4.06 | 8.28 | 74.9 | 4.03 | 8.26 | 49.7 | 8.31 | 59.9 | 8.26 |
| 2026-04-16 | Thu | 1 | 50 | 4.04 | 8.34 | 60.1 | 3.96 | 8.26 | 74.9 | 3.89 | 8.29 | 50 | 8.3 | 60.1 | 8.28 |
| 2026-04-17 | Fri | 1 | 50.1 | 4.12 | 8.29 | 59.9 | 4 | 8.23 | 74.9 | 4 | 8.27 | 50 | 8.25 | 60 | 8.28 |
| 2026-04-20 | Mon | 3 | 50 | 4.1 | 8.29 | 59.9 | 3.97 | 8.3 | 74.8 | 3.94 | 8.29 | 50.1 | 8.35 | 60.2 | 8.31 |
| 2026-04-21 | Tue | 1 | 50.2 | 4.01 | 8.27 | 59.9 | 4.09 | 8.27 | 75.2 | 3.86 | 8.26 | 50 | 8.32 | 60.1 | 8.25 |
| 2026-04-22 | Wed | 1 | 50 | 3.88 | 8.31 | 60 | 4.01 | 8.25 | 75.2 | 3.93 | 8.31 | 49.9 | 8.27 | 60.1 | 8.28 |
| 2026-04-23 | Thu | 1 | 50 | 4.03 | 8.26 | 60 | 3.91 | 8.25 | 75.2 | 4.15 | 8.35 | 50 | 8.31 | 60.2 | 8.3 |
| 2026-04-24 | Fri | 1 | 50.1 | 3.95 | 8.2 | 59.8 | 4.03 | 8.24 | 75 | 3.97 | 8.29 | 50 | 8.31 | 60 | 8.29 |
| 2026-04-27 | Mon | 3 | 50 | 3.95 | 8.26 | 59.9 | 4.03 | 8.21 | 75 | 3.92 | 8.37 | 50.1 | 8.3 | 60.1 | 8.36 |
| 2026-04-28 | Tue | 1 | 50 | 4.19 | 8.34 | 60 | 4.03 | 8.19 | 75.1 | 3.93 | 8.29 | 50.1 | 8.29 | 59.9 | 8.31 |
| 2026-04-29 | Wed | 1 | 50 | 3.99 | 8.18 | 60 | 3.99 | 8.31 | 75.3 | 3.95 | 8.2 | 49.9 | 8.26 | 60 | 8.3 |
| 2026-04-30 | Thu | 1 | 49.9 | 4.05 | 8.27 | 59.9 | 3.96 | 8.25 | 75 | 3.8 | 8.27 | 50.2 | 8.36 | 60.2 | 8.32 |
| 2026-05-01 | Fri | 1 | 50 | 4.01 | 8.26 | 59.9 | 3.93 | 8.27 | 75 | 3.92 | 8.36 | 50 | 8.29 | 60.1 | 8.32 |
| 2026-05-04 | Mon | 3 | 50.1 | 4.04 | 8.27 | 60.1 | 3.91 | 8.27 | 75 | 4.08 | 8.19 | 49.9 | 8.28 | 60.1 | 8.32 |
| 2026-05-05 | Tue | 1 | 50.1 | 3.94 | 8.19 | 59.9 | 3.84 | 8.24 | 75.1 | 3.98 | 8.33 | 50 | 8.25 | 60 | 8.27 |
| 2026-05-06 | Wed | 1 | 50 | 3.84 | 8.3 | 59.9 | 4 | 8.27 | 75.1 | 3.95 | 8.32 | 50 | 8.31 | 60.1 | 8.26 |
| 2026-05-07 | Thu | 1 | 50.1 | 3.9 | 8.34 | 59.9 | 3.86 | 8.2 | 75 | 3.94 | 8.24 | 50 | 8.28 | 60.1 | 8.28 |
| 2026-05-08 | Fri | 1 | 50.3 | 3.93 | 8.25 | 59.8 | 4.04 | 8.22 | 75 | 3.95 | 8.23 | 49.9 | 8.29 | 59.8 | 8.26 |
| 2026-05-11 | Mon | 3 | 50 | 3.86 | 8.25 | 60 | 4.02 | 8.27 | 75 | 4.01 | 8.25 | 49.9 | 8.28 | 60.2 | 8.31 |
| 2026-05-12 | Tue | 1 | 50.3 | 4.09 | 8.25 | 59.9 | 4 | 8.32 | 75 | 3.79 | 8.26 | 50 | 8.3 | 60.2 | 8.31 |

… (72 more rows and more columns in the original file)

… (1 more sheets in the original file: EXAMPLE Calc)

## CTM-041\_rev\_A\_draft.docx

[Open the file](output/CTM-041_rev_A_draft.docx) · Word document, 244 KB

**CTM-041**

Force retention of EPDM gasket compound in chloraminated water, compression jig method

Ruffner Seal & Gasket Company. Revision A (draft), issued for review. No test under this method has started.

**In short.** Moulded cylinders from six production lots are held compressed in jigs for 24 weeks. Eighteen sit in flowing chloraminated water at 4.0 mg/L, at 50, 60 and 75 °C. Nine sit in the same water without chloramine and seven in dry nitrogen, so that the part of the loss that chloramine causes can be separated from the rest. The rate of loss is carried down to the water temperatures in the utility’s warmest zone. The result is the share of the starting force left at 30 and at 50 years, at one-sided 95 % confidence, set against the share the joint needs.

#### 1. Scope and what the method does not cover

This method estimates how much sealing force an RS-8 gasket in compound E-6127 keeps after a stated life in chloraminated drinking water, and says whether that is enough for the 8 inch joint in its least favourable fit. It applies to water at pH 8.3 with a steady monochloramine residual of 4.0 mg/L as Cl₂.

It does not cover:

- other compounds, other joint sizes, or lots made outside the normal production route;

- free chlorine, or water warmer than Zone 3 in Table 1 of the utility’s letter;

- damage at assembly, ground movement, pressure surges or joint deflection;

- a change in the leak threshold itself as the rubber ages. The threshold comes from CTM-040 on new rubber.

Section 10 says what the result cannot tell a reader even when the run is valid.

#### 2. Referenced documents

| **Document**                                | **Used for**                                                                                                                                                                                                    |
|---------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| QP-07 rev 4                                 | Layout and control of company test methods                                                                                                                                                                      |
| CTM-038                                     | Handling of jigs and force reader FR-2                                                                                                                                                                          |
| CTM-040 and DS-RS8 rev D                    | Leak threshold, joint fit, line force against compression                                                                                                                                                       |
| LR-12, 9 January 2026                       | Jigs, tanks, pumps and instruments                                                                                                                                                                              |
| Pilot 25-198 and lot check 25-171           | Planning figures only. No pilot reading enters the result.                                                                                                                                                      |
| TR-23-018                                   | Heat ageing in air. Not used, see 3.7.                                                                                                                                                                          |
| Utility letter PL-118, 11 December 2025     | Water quality, water temperatures, classes, confidence level                                                                                                                                                    |
| ISO 3384-1, ISO 11346, ISO 48-2, ASTM D6284 | Background: stress relaxation in compression, life estimates by the Arrhenius method, micro hardness, rubber in chloraminated water. None answers the question alone. Quality checks the editions before issue. |
| CTM-041.xlsx                                | Working, loading plan, dates, record sheets and calculation                                                                                                                                                     |

#### 3. Principle and basis

##### 3.1 Three losses

A compressed gasket loses force in three ways. They follow different laws, so they are measured apart.

| **Loss**            | **How it behaves**                                                                                                 | **Measured by**                       |
|---------------------|--------------------------------------------------------------------------------------------------------------------|---------------------------------------|
| Physical relaxation | About 3.6 % of F₀ for each tenfold of time. The same at 23 and 60 °C in the pilot.                                 | Seven jigs in dry nitrogen at 23 °C   |
| Oxidation           | Hardens the rubber. Rises steeply with temperature (about 105 kJ/mol in the pilot).                                | Nine jigs in water without chloramine |
| Chloramine attack   | Softens the skin. Rises less steeply (about 63 kJ/mol), so it is most of the chemical loss at service temperature. | Eighteen jigs in water at 4.0 mg/L    |

Force left after time t (h) is taken as

> *F/F₀ = \[1 − b × log₁₀(t/0.5)\] × exp\[−(k_(c) + k_(o)) × t\]*

where F₀ is the force 30 min after compression, b the physical relaxation per tenfold of time, k_(c) the chloramine rate and k_(o) the oxidation rate, both per hour. One straight line through the total rate would hide the two slopes and make the service rate look too low.

##### 3.2 Force the joint needs

The joint must keep 1.25 times its leak threshold of 4.6 N/mm, which is 5.75 N/mm. In the loosest fit the drawing allows (socket 253.79 mm, spigot 228.35 mm) the radial gap is 12.72 mm and the 15.80 mm bulb is squeezed 19.5 %. DS-RS8 gives 12.28 N/mm there, or 11.92 N/mm for a lot 3 % low. **The gasket must therefore keep F/F₀ of at least 5.75/11.92 = 0.483.** The line force curve, the leak threshold and F₀ are all at 23 °C, and the curve and F₀ are both read at 30 min.

##### 3.3 Why 50, 60 and 75 °C

- **Not above 75 °C.** In the pilot the 90 °C control grew a hard shell (79 IRHD at the skin, 69 at the centre) and lost force 17 % slower than its own trend. Oxygen was being used up before it reached the middle. At 80 °C the same thing was starting. A rate taken there does not carry down to service.

- **Not below 50 °C.** At 50 °C about 4 % of the force is expected to go by chemistry in 24 weeks. The reader repeats within 0.3 %. Lower temperatures give too little to measure by August.

- **75 °C reaches the loss that matters.** The chemical loss expected there by week 24 (28 %) is more than the pilot rate predicts for 30 years of service (23 %).

- **60 °C** tests whether the line between the other two is straight. Three is also the number of chloramine feed heads that work.

##### 3.4 Why 4.0 mg/L, fed all the time

4.0 mg/L is the service value, so nothing has to be extrapolated in strength. In the pilot the rate rose only as about the 0.6 power of strength up to 16 mg/L, and at 40 mg/L the rubber blistered, which is a different kind of damage. The pilot jars were refilled once each working morning and ran well below 4 mg/L between refills: the mean was 2.8 mg/L at 60 °C and 1.4 at 80 °C. This method feeds each tank continuously instead.

##### 3.5 Service temperature

The rate is worked out at the mean temperature of each month in Zone 3 and averaged over the year. Warm months count for more than cold months give back, so the answer matches a steady 21.6 °C and not the 20.1 °C average of the table. Zone 3 is used because it is the warmest.

(picture)

**Figure 1.** Planning rates from pilot 25-198. Green bands are the test temperatures. Red bars are the fastest total rate each class can stand. Open symbols (90 °C) are not used in the lines.

##### 3.6 Why six lots

Lot check 25-171 shows chemical rates that differ between production lots by about 15 % (one standard deviation). One jig of every lot goes in every chloramine tank, so each lot gives its own service rate and the spread between lots goes into the confidence bound.

##### 3.7 Why not 1,000 h at 125 °C in air

In air at 125 °C the rubber hardens from the skin inwards (TR-23-018: 86 IRHD at 0.5 mm, 69 at the centre). Chloramine softens it. The air result measures a different reaction, limited by oxygen supply, at a temperature where water boils in an open tank.

#### 4. Apparatus and reagents

| **Item**                                      | **Setting or requirement**                                               | **Tolerance**                                 |
|-----------------------------------------------|--------------------------------------------------------------------------|-----------------------------------------------|
| Jigs, 316 stainless, 27 in use and J-16 spare | One 13 mm specimen each. Load cell reads 100 N                           | ± 1.0 N                                       |
| Jigs, plated steel, 7                         | Dry box only. Never in water.                                            | ± 1.0 N at 100 N                              |
| Tanks T-1, T-2, T-3 (chloramine)              | 50, 60, 75 °C. 38 L, stirred                                             | ± 0.5 °C on the daily reading (control ± 0.3) |
| Tanks T-5, T-6, T-7 (control)                 | 50, 60, 75 °C. 38 L, stirred                                             | ± 0.5 °C on the daily reading (control ± 0.3) |
| Feed pump MP-1, heads 1 to 3                  | 2.5 L/h each. Strength set per head to hold the tank at 4.0 mg/L         | ± 0.1 L/h                                     |
| Feed pump MP-2, heads 1 to 3                  | 1.0 L/h each, buffer only                                                | ± 0.1 L/h                                     |
| Dry box DB-1                                  | 23 °C, nitrogen purge                                                    | ± 1 °C                                        |
| Force reader FR-2                             | 0 to 400 N. Calibration due December 2026                                | 100 N check within ± 0.5 N                    |
| Photometer PH-3                               | Monochloramine (indophenol), total chlorine (DPD), free ammonia programs | As kit instructions                           |
| pH meter PM-5                                 | Two-point check each day                                                 | ± 0.05 pH                                     |
| Reference thermometer, calibrated             | Covers 20 to 80 °C. To be added to the register                          | ± 0.1 °C                                      |
| Micro hardness HT-1, microtome MC-1           | Witness cylinders                                                        | As ISO 48-2, method M                         |

**Buffer.** RO water with sodium bicarbonate, 118 ± 2 mg/L. This gives total alkalinity of 70 mg/L as CaCO₃. Adjust to pH 8.30 ± 0.05 at 23 °C with dilute hydrochloric acid or sodium hydroxide. The six tanks use about 252 L of RO water a day. The job may have 300 L.

**Monochloramine.** Sodium hypochlorite blended into ammonium chloride in buffer at 4.5 ± 0.2 to 1 chlorine to ammonia nitrogen by weight. For 38 L at 4.0 mg/L this is 129 mg of ammonium chloride and 152 mg of chlorine as Cl₂.

| **Feed strength to start with, mg/L as Cl₂** | **T-1 (50 °C)** | **T-2 (60 °C)** | **T-3 (75 °C)** |
|----------------------------------------------|-----------------|-----------------|-----------------|
| Set on MP-1                                  | 4.5             | 5.0             | 7.0             |
| Residual lost per hour in the tank           | 0.8 %           | 1.7 %           | 5.0 %           |
| Residual after 24 h if the feed stops, mg/L  | 3.3             | 2.7             | 1.2             |

**Safety.** Wear goggles and gloves. Never let hypochlorite meet acid. If a chloramine solution turns yellow or smells sharp, stop that head, ventilate, and make it again at the right ratio. Lift jigs from the 60 and 75 °C tanks with tongs and heat-proof gloves.

(picture)

**Figure 2.** Layout. Every tank overflows to drain.

#### 5. Specimens and sampling

5.1 Take moulded cylinders, 13.0 ± 0.5 mm diameter by 6.3 ± 0.3 mm high, from the shelf stock of lots 25-0288, 25-0341, 25-0417, 25-0463, 25-0502 and 25-0559. All six were made on the normal line with normal materials.

5.2 Number every cylinder of a lot.

5.3 Draw the cylinders needed from each lot with a random number list: seven each from 25-0288 and 25-0463, eight from 25-0417, four each from the other three.

5.4 Draw 19 more from lot 25-0417. Eighteen are witness cylinders and one is the unaged reference.

5.5 Inspect each at 10 times magnification. Replace any with a flaw, flash or a bubble by the next one drawn.

5.6 Measure the height of each jig specimen at 23 ± 2 °C to 0.01 mm and record it.

5.7 Keep specimens in the dark at 23 ± 2 °C until use.

The sheet Loading gives the lot, jig and tank for each of the 34 specimens. Jigs were drawn by lot. Each control tank holds the slowest, the pilot and the fastest lot from 25-171, because their mean is close to the mean of all six.

#### 6. Conditions of test

| **Group** | **Where** | **Jigs** | **Lots**            | **Water**      | **Bath, °C** | **Read on** |
|-----------|-----------|----------|---------------------|----------------|--------------|-------------|
| A         | T-1       | 6        | all six             | NH₂Cl 4.0 mg/L | 50           | Tuesday     |
| A         | T-2       | 6        | all six             | NH₂Cl 4.0 mg/L | 60           | Tuesday     |
| A         | T-3       | 6        | all six             | NH₂Cl 4.0 mg/L | 75           | Tuesday     |
| B         | T-5       | 3        | 0288, 0417, 0463    | no chloramine  | 50           | Thursday    |
| B         | T-6       | 3        | 0288, 0417, 0463    | no chloramine  | 60           | Thursday    |
| B         | T-7       | 3        | 0288, 0417, 0463    | no chloramine  | 75           | Thursday    |
| B         | DB-1      | 7        | all six, 0417 twice | dry nitrogen   | 23           | Thursday    |

| **Quantity**                    | **Set value**    | **Tolerance, each reading** | **Tolerance, mean of the run** |
|---------------------------------|------------------|-----------------------------|--------------------------------|
| Compression, % of own height    | 25               | ± 1                         | fixed                          |
| Bath temperature, °C            | 50, 60, 75       | ± 0.5                       | ± 0.5                          |
| Monochloramine, mg/L as Cl₂     | 4.0              | 3.6 to 4.4                  | 3.8 to 4.2                     |
| pH at 23 °C                     | 8.3              | ± 0.2                       | ± 0.2                          |
| Total alkalinity, mg/L as CaCO₃ | 70               | ± 5, set by weighing        | by weighing                    |
| Force reading temperature, °C   | 23               | ± 1                         | each reading                   |
| Time in test, h                 | 4,032 (24 weeks) | ± 48 at any reading         | actual time is used            |

**Dissolved oxygen.** Feed is saturated with air at 15 °C and the tanks are stirred under loose lids, so the water stays near saturation for its own temperature. It is not measured, because there is no meter on the register. Section 10 covers the effect.

**Reading times.**

| **Reading** | **F₀** | **24 h** | **wk 1** | **wk 2** | **wk 4** | **wk 8** | **wk 12** | **wk 16** | **wk 20** | **wk 22** | **wk 24** |
|-------------|--------|----------|----------|----------|----------|----------|-----------|-----------|-----------|-----------|-----------|
| Group A     | 24 Feb | 25 Feb   | 3 Mar    | 10 Mar   | 24 Mar   | 21 Apr   | 19 May    | 16 Jun    | 14 Jul    | 28 Jul    | 11 Aug    |
| Group B     | 26 Feb | 27 Feb   | 5 Mar    | 12 Mar   | 26 Mar   | 23 Apr   | 21 May    | 18 Jun    | 16 Jul    | 30 Jul    | 13 Aug    |

No reading falls on 25 May or in the shutdown of 29 June to 3 July. The most jigs read in a day is 18.

#### 7. Procedure

##### 7.1 Prepare (Friday 20 and Monday 23 February)

7.1.1 Clean each jig with RO water and a lint-free cloth. Dry it.

7.1.2 Turn the stud of each jig through its full travel. Reject a jig that binds.

7.1.3 Wrap the stud threads of the stainless jigs with one layer of PTFE tape, clear of the platens.

7.1.4 Check each load cell at 100 N. Reject a jig outside ± 1.0 N and use J-16 in its place.

7.1.5 On Friday, fill T-5, T-6 and T-7 with 38 ± 1 L of buffer.

7.1.6 On Monday, fill T-1, T-2 and T-3 with 38 ± 1 L of buffer.

7.1.7 Set each bath to its temperature and start the stirrers.

7.1.8 Check each bath with the reference thermometer. Adjust the set point if it is off by more than 0.2 °C.

7.1.9 Dissolve 129 ± 2 mg of ammonium chloride in each of T-1, T-2 and T-3.

7.1.10 Add hypochlorite holding 152 ± 5 mg of chlorine as Cl₂ slowly at the stirrer of each of T-1, T-2 and T-3.

7.1.11 Set MP-1 heads 1, 2 and 3 to 2.5 L/h at 4.5, 5.0 and 7.0 mg/L and start them.

7.1.12 Start MP-2 heads 1, 2 and 3 at 1.0 L/h with buffer only.

7.1.13 Next morning, check the water as in 7.3. Load a tank only when it reads 3.8 to 4.2 mg/L and is within 0.5 °C.

7.1.14 Hang three witness cylinders on PTFE thread in each tank, clear of each other and of the jigs. Mark them W1-1, W1-2, W1-3 for T-1, and so on.

##### 7.2 Load (group A Tuesday 24 February, group B Thursday 26 February)

7.2.1 The day before, put each specimen of the group in its jig at 23 ± 2 °C. Wipe the platens with a thin film of the lubricant used in pilot 25-198.

7.2.2 Compress it once to 75 ± 1 % of its own height and release it fully. Leave it 24 ± 2 h.

7.2.3 On the day, start at 08:00 and follow the times on sheet Loading. One jig is started every 24 min.

7.2.4 Compress the specimen to 75 ± 1 % of its own height within 1 min. This is time zero. Write it down.

7.2.5 Lock the jig.

7.2.6 Read the force on FR-2 at 30 ± 2 min after time zero. This is F₀.

7.2.7 Type F₀ in sheet Results.

7.2.8 If F₀ is outside 115 to 137 N, release the jig, replace the specimen with the next one drawn, and load it the next day after a fresh flex and 24 h rest. Note its start time in the Remark column.

7.2.9 Put the jig in its tank, or in DB-1, within 10 min of the reading.

##### 7.3 Water check (every working morning)

Somebody does this every day the plant is open, and Marvin Taylor does it during the July shutdown. Use the sheet Water log.

7.3.1 Read the temperature display of each bath. Type it in.

7.3.2 Draw 50 mL from the middle of each tank into a stoppered bottle.

7.3.3 Cool it to 23 ± 2 °C within 10 min in a water bath.

7.3.4 Read monochloramine in the T-1, T-2 and T-3 samples with the indophenol program. Type it in.

7.3.5 Read pH in all six samples. Type it in.

7.3.6 If monochloramine is outside 3.8 to 4.2 mg/L, multiply the feed strength setting by 4.0 and divide by the reading. Change it by no more than 10 % a day.

7.3.7 If monochloramine is outside 3.6 to 4.4 mg/L, do 7.3.6 and check again the same afternoon.

7.3.8 If pH is outside 8.1 to 8.5, check the buffer weighings and make fresh feed.

7.3.9 See that all six overflows are running.

On the first working day of each week, also:

7.3W.1 Read total chlorine (DPD) in T-1, T-2 and T-3. It should be no more than 0.3 mg/L above monochloramine.

7.3W.2 Read monochloramine in T-5, T-6 and T-7. It should be 0.1 mg/L or less.

7.3W.3 Weigh the delivery of each pump head for 10 min. Reset a head that is more than 0.1 L/h out.

7.3W.4 Check each bath with the reference thermometer.

**Weekends and 25 May.** The guard reads the six bath displays and the MP-1 running display once a shift. The guard phones Marvin Taylor if a bath is more than 1.0 °C off or the pump has stopped, and does nothing else.

##### 7.4 Read the force

Follow the dates in section 6. Take one tank at a time so that no jig is out of its water for more than 4 h.

| **Group A** | **Out of tank** | **Read from** | **Back by** | **Group B** | **Out of tank** | **Read from** | **Back by** |
|-------------|-----------------|---------------|-------------|-------------|-----------------|---------------|-------------|
| T-1         | 08:00           | 10:00         | 11:15       | T-5         | 08:00           | 10:00         | 10:40       |
| T-2         | 09:15           | 11:15         | 12:30       | T-6         | 08:40           | 10:40         | 11:20       |
| T-3         | 10:30           | 12:30         | 13:45       | T-7         | 09:20           | 11:20         | 12:00       |
|             |                 |               |             | DB-1        | stays in        | 12:00         | 13:30       |

7.4.1 Check FR-2 at 100 N. If it is outside ± 0.5 N, stop and call Marvin Taylor. Do not read.

7.4.2 Lift the jigs out of one tank. Leave the bath and feed running.

7.4.3 Rinse each jig with RO water and blot it dry. Do not loosen it.

7.4.4 Look at the wall of each specimen. Note any blister, crack or black smear in the Remark column.

7.4.5 Stand the jigs at 23 ± 1 °C for 2 h ± 10 min.

7.4.6 Read each jig on FR-2 in the order of sheet Results. Allow 12 min a jig.

7.4.7 Type the force in sheet Results to 0.1 N.

7.4.8 If the cell turns orange, take the jig off, seat it again, read it again and keep the second reading. Note both.

7.4.9 Put all the jigs back in the same tank.

7.4.10 If the day or time differs from the plan, type the actual date and time in the lower table of sheet Results.

For comparison while reading, the pilot rates predict this F/F₀ at week 24: 0.82, 0.78 and 0.62 in T-1, T-2 and T-3; 0.85, 0.84 and 0.75 in T-5, T-6 and T-7; 0.86 in DB-1. A difference is not an error. It is a reason to look at the jig.

##### 7.5 Witness cylinders (weeks 12 and 24)

7.5.1 Take one witness cylinder from each tank.

7.5.2 Rinse it, blot it and leave it 24 ± 2 h at 23 ± 2 °C.

7.5.3 Cut a 2.0 ± 0.1 mm slice at mid height on MC-1.

7.5.4 Read IRHD-M at 0.25 ± 0.05 mm from the round surface and at the centre, three places each.

7.5.5 Type the median of each three in sheet Results.

7.5.6 Do the same once with the unaged reference at week 12 and note it in the Remark column.

##### 7.6 Finish

7.6.1 After the week 24 reading, put the jigs back in their tanks and keep everything running.

7.6.2 Record for each tank whether any specimen has blistered or shed black (Y or N).

7.6.3 Give the workbook to the author for the calculation.

7.6.4 Unload only when the Technical Director says so in writing.

##### 7.7 When something goes wrong

| **What happened**                                 | **What to do**                                                                                                                                                                           |
|---------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Bath off by more than 0.5 °C                      | Reset it. Log the reading and the time. If off by more than 1.0 °C, also tell Marvin Taylor the same day.                                                                                |
| Feed stopped                                      | Restart it. Do not dose the tank by hand. Log the first reading found. The log counts it back to the last good reading, which is the safe side.                                          |
| An MP-1 head fails for good                       | Move the feed line of that tank to another head only if a head is free. If none is free, tell Denise Bradley the same day. The run cannot give a class with two chloramine temperatures. |
| A jig seizes or a load cell fails                 | Do not force it. Leave the jig in the tank. Leave later cells blank and note why. Do not replace a jig after loading day.                                                                |
| A second stainless jig is rejected before loading | J-16 is the only spare. Leave out the 25-0417 specimen of T-5 and use its jig. Type the change in sheet Loading.                                                                         |
| Jigs out of the water for more than 4 h           | Put them back unread if not yet read. Note the time out. Read them on the next date.                                                                                                     |
| A Tuesday is lost                                 | Read group A on that Thursday with T-5, T-6 and T-7 (27 jigs, under the limit of 30). Leave DB-1 for its next date.                                                                      |
| A Thursday is lost                                | Leave that reading blank. At week 24, ask Marvin Taylor for the reader on Friday 14 August.                                                                                              |
| One tank of specimens sheds black or blisters     | Photograph it. Carry on reading. The run will fail check V11 and the cause has to be found.                                                                                              |

#### 8. Validity of a run

The sheet Calc tests each line below. If any line fails, the run supports no class until the cause is found and the Technical and Quality signatories have agreed in writing what to do. Both the failure and the decision go in the report.

| **Check**                                         | **Limit**                          | **Why this limit**                                                                  | **If it fails**                                             |
|---------------------------------------------------|------------------------------------|-------------------------------------------------------------------------------------|-------------------------------------------------------------|
| V1 Bath means                                     | within 0.5 °C of set               | 0.5 °C moves the rate about 4 %                                                     | Run not valid                                               |
| V2 Residual, mean of each tank                    | 3.8 to 4.2 mg/L                    | 5 % moves the rate 3 %, which is corrected                                          | Run not valid                                               |
| V3 Time with residual outside 3.6 to 4.4          | 5 % at most, each tank             | Keeps the correction small                                                          | Run not valid                                               |
| V4 pH, mean of each tank                          | 8.1 to 8.5                         | pH sets which chloramine is present                                                 | Run not valid                                               |
| V5 Total chlorine less monochloramine             | 0.3 mg/L at most                   | Other chlorine species would attack differently                                     | Check the feed ratio. Not valid if it happens twice running |
| V6 Monochloramine in controls                     | 0.1 mg/L at most                   | Controls must be chloramine free                                                    | Run not valid                                               |
| V7 F₀                                             | 115 to 137 N                       | Pilot and lot check gave 121 to 130 N                                               | Replace on loading day                                      |
| V8 Physical relaxation b                          | 0.030 to 0.042                     | Pilot gave 0.036                                                                    | Check nitrogen purge and FR-2                               |
| V9 Scatter about a jig line                       | 0.006 at most                      | Three times the pilot scatter                                                       | Drop the jig, with the reason stated                        |
| V10 Control skin less centre, week 24             | 4 IRHD at most                     | Pilot: 2.4 at 80 °C with the rate on its trend, 9.9 at 90 °C with the rate 17 % low | 75 °C results are limited by oxygen. Run not valid          |
| V11 Blisters or black shed                        | none                               | Seen only at 40 mg/L in the pilot. A different damage                               | Run not valid                                               |
| V12 Slope weeks 12 to 24 over slope weeks 1 to 12 | 0.75 to 1.33, each chloramine tank | A steady rate is assumed for the life. A rising one breaks it                       | No class can be claimed from this model                     |
| V13 60 °C off the line through 50 and 75 °C       | 0.20 in ln(rate) at most           | About three times the expected error                                                | No class can be claimed from this model                     |
| V14 Lots with all three temperatures              | 4 at least                         | Fewer gives no useful spread between lots                                           | Run not valid                                               |
| V15 Wet jigs read at week 24                      | 25 of 27 at least                  | The last reading carries most weight                                                | Answer stays provisional                                    |

#### 9. Calculation and decision

CTM-041.xlsx does this on sheet Calc, in the same nine steps. The sheets marked EXAMPLE show it on made-up numbers.

**Step 1.** **Time.** Hours from compression to each reading, from actual times where they were typed in.

**Step 2.** **Ratio.** R = F/F₀ for each jig. Each jig is compared only with itself, so a load cell that reads a little high or low cancels.

**Step 3.** **Physical relaxation.** For each nitrogen jig, fit R = 1 − b × log₁₀(t/0.5) through 1 at 0.5 h. Use the mean b.

**Step 4.** **Chemical loss.** For each wet jig and each reading from week 1 on:

> *y = −ln{ R / \[1 − b × log₁₀(t/0.5)\] }*

Fit a straight line of y against t with a free intercept. Its slope is the jig’s rate k. The free intercept keeps a small error in F₀ out of the rate.

**Step 5.** **Tanks.** Take the mean bath temperature T (K) and mean residual C of each tank from the water log, weighted by days. Take the mean rate of the three control jigs at each temperature, k₀(T).

**Step 6.** **Each lot.** For each lot and temperature the chloramine rate at 4.0 mg/L is

> *k_(c) = \[k − k₀(T)\] × (4.0/C)^(0.60)*

The physical term is in both k and k₀ and cancels. Fit ln k_(c) against 1/T for each lot. Work out k_(c) at each month’s mean temperature and average by days. Do the same for k₀ to get the oxidation rate in service, k_(o). The lot’s service rate is k_(c) + k_(o).

**Step 7.** **Confidence bound.** With L lots, let m and s be the mean and standard deviation of ln(k_(c) + k_(o)). Then

> *u_(c)² = s² × (1 + 1/L) + u² k₉₅ = exp(m + t₉₅ × u_(c))*

The 1 + 1/L makes this a bound for a future production lot and not only for the average of these six. Each temperature has only one chloramine tank, so a tank error would hit all six lots together and would not show in s. The term u allows for it: bath temperature (0.17 °C standard uncertainty), residual (3 %) and the standard error of the controls, each multiplied by the weight of that temperature in the extrapolation. t₉₅ is the one-sided 95 % value of t with Welch-Satterthwaite degrees of freedom, rounded down.

**Step 8.** **Validity.** Apply section 8.

**Step 9.** **Decision.** For each class with life Y hours:

> *F/F₀ at 95 % = \[1 − b × log₁₀(Y/0.5)\] × exp(−k₉₅ × Y)*

**The class is supported if this is at least 0.483 and every check in section 8 is met.** Compare unrounded values. Report the highest class supported. Also report the longest life at which the bound still reaches 0.483.

| **Class** | **Life, h** | **Physical part left** | **Fastest total rate allowed, per h** |
|-----------|-------------|------------------------|---------------------------------------|
| 30        | 262,980     | 0.792                  | 1.88 × 10⁻⁶                           |
| 50        | 438,300     | 0.784                  | 1.11 × 10⁻⁶                           |

#### 10. Precision and limits of the result

**Precision.** Pilot jigs scattered about their own lines by 0.2 % of F₀. From that, the lot spread and the tank tolerances, the combined uncertainty u_(c) is expected to be about 0.22 in ln(rate). If the pilot rate is right, the 30 year estimate of 0.61 would carry a 95 % bound of about 0.54. The figures will be replaced by those of the run. Repeatability between runs and between laboratories is not known.

**What the result cannot tell the reader**

- **That the rate stays steady for decades.** The test lasts 24 weeks. Check V12 looks for a change in that time, and the 75 °C tank reaches the chemical loss expected at 30 years. If the stabilisers in the rubber run out later than that, loss could speed up and the test would not show it.

- **That the line stays straight below 50 °C.** The last 28 °C to service is extrapolated. So is physical relaxation, from 24 weeks to the full life.

- **How a gasket differs from a cylinder.** The cylinder is 13 mm across, squeezed 25 % and wetted all round. The bulb is 15.8 mm high, squeezed 19.5 % in the loosest fit and wetted on one side. Attack starts at the wetted skin, so the cylinder should lose force faster. That margin is not measured and no credit is taken. F/F₀ is assumed not to depend on squeeze between 19.5 and 25 %.

- **Whether aged rubber leaks at a different force.** The threshold of 4.6 N/mm is the highest of five joints with new rubber at 250 psi. A softened skin could seal better or worse.

- **Lots not yet made.** The six lots were mixed between March and June 2025. The bound covers future lots only if they vary in the same way.

- **The exact effect of oxygen.** Hot water holds less. Over the 75 °C tank the oxygen pressure is about 64 % of that at 23 °C. If oxidation follows oxygen pressure, this makes the oxidation line too flat and the service figure slightly too high, which is the safe side. Oxidation is about 5 % of the chemical rate in service.

- **Cold water at the end of life.** Rubber force falls with temperature. If the starting line force alone were cut for water at 9.1 °C, the ratio needed would be 0.506 and not 0.483. The report gives both.

Jigs spend under 1 % of the test out of the water for reading. No correction is made.

#### 11. Report

The report gives:

- CTM-041 and its revision, project number, dates, and every departure from the method;

- compound, lots, mixing dates and cure, and the number of specimens per lot;

- for each tank: mean, lowest and highest temperature, residual and pH, and the time outside limits;

- F/F₀ for every jig at every reading, including jigs dropped and why;

- b, the rate for each jig, the activation energies, and an Arrhenius plot of the six lots;

- micro hardness of the witness cylinders, and photographs;

- every validity check with its value;

- for 30 and 50 years: best estimate of F/F₀, the 95 % bound, the ratio needed (0.483, and 0.506 for information), and the class supported;

- the service temperatures used and why, and the limits in section 10.

A run that fails or supports no class is reported in the same form.

#### 12. Record sheets

CTM-041.xlsx, sheets Loading, Dates, Water log and Results. Yellow cells are for typing in. Sheets marked EXAMPLE hold made-up numbers and are deleted before results are issued. The signed workbook is kept with the project file.

##### Approval

| **Role**   | **Name**       | **Signature** | **Date** |
|------------|----------------|---------------|----------|
| Author     | Abebe Black    |               |          |
| Technical  | Denise Bradley |               |          |
| Laboratory | Marvin Taylor  |               |          |
| Quality    | Christine Webb |               |          |

##### Open points in revision A

- Step 7 judges the claim for a future production lot. Reviewers are asked to confirm that this is how they read “as you supply it”.

- The reference thermometer is not yet on register LR-12.

- The pilot record does not give its buffer recipe or platen lubricant. The buffer is set here from the required alkalinity. The lubricant is to be named before loading.

## Note\_to\_Denise\_CTM-041.docx

[Open the file](output/Note_to_Denise_CTM-041.docx) · Word document, 38 KB

**To:** Denise Bradley **From:** Abebe Black **Date:** 30 January 2026

**Subject:** Locust Fork: go for Class 30 in August, not Class 50

The loosest joint on the drawing needs the gasket to keep **48 %** of its starting force. On what we know today I expect about **61 % at 30 years** and **51 % at 50**. Joseph wants 95 % confidence, and that margin at 50 years is too thin to survive it. I put our chance of supporting Class 30 in August at about 3 in 4, and Class 50 at about 1 in 10.

##### What I am proposing

CTM-041 holds 34 specimens from all six lots in jigs for 24 weeks. The chloramine tanks run at 50, 60 and 75 °C, fed continuously at 4.0 mg/L. Matching tanks without chloramine and jigs in nitrogen show how much of the loss is chloramine. We load on 24 and 26 February. The last reading is 13 August, one day inside Christine’s limit. It uses every working chloramine pump head and all but one stainless jig, so a pump failure would stop us giving an answer.

##### Why not the 72 % in Helen’s memo

Her readings are sound. The 72 % counts chemical loss only. Adding the ordinary relaxation she measured in nitrogen gives 57 %. Her jars also ran low on chloramine between refills, her 90 °C rubber was hardening in a way it will not in a main, and summer water does more damage than an average temperature shows. With those put right it is 51 %, and the pilot alone could be out by 10 points or more either way.

##### What to tell Joseph

We are going for **Class 30** in this round and may move up later on further evidence. Gary has told him to expect Class 50, so please correct that before the panel meets on 10 February. CTM-041 has to reach him before then too. A miss at 50 costs us twelve months. If the August results do not support 30 either, we should hold the submission for the 2027 round.

##### What I need you to decide

1.  **Class 30 as our target.** I recommend yes. By Gary’s figures it is about \$450k a year against \$1.1M, but 50 is most likely a refusal and nothing.

2.  **How we are judged.** I have set the test to cover any future lot, not just the average lot. It is the stricter reading of “as you supply it”. The average-lot reading would lift our Class 30 chance to about 9 in 10. I suggest we ask the panel to confirm ours.

3.  **A route to Class 50.** More test time is unlikely to get us there. More squeeze might: a sealing bulb roughly half a millimetre taller. May I ask Anthony to look at it? Until you say stop, the tanks keep running after 13 August.

##### For Gary, to forward

> “No. Dry heat at 125 °C hardens this rubber, but chloraminated water softens it, so it tests the wrong thing, and our open tanks cannot hold water above boiling. The 2023 result (38 % kept) is also below the 48 % this joint needs.”

##### What I assumed

Marvin needs to confirm two things before 20 February: that MP-1 makes its own feed overnight and at weekends and shows when it has stopped, and that he can lend us a calibrated thermometer, as none is on the register. Helen needs to name the buffer and platen lubricant she used, which the pilot record leaves out. I took the 3 % lot spread on Anthony’s sheet as 3 % low. The readings on the red EXAMPLE sheets of the workbook are made up.
