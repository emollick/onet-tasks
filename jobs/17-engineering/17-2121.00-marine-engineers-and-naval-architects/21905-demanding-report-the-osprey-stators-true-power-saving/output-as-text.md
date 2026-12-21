# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## For\_Kent\_Narrows\_Tankers/Osprey\_calculations\_Kent\_Narrows.xlsx

[Open the file](output/For_Kent_Narrows_Tankers/Osprey_calculations_Kent_Narrows.xlsx) · Excel workbook, 514 KB

**Sheet: Summary**

| Osprey stator: results and how the workbook runs |   |   |   |
|---|---|---|---|
| Result | Value | Unit | Where it comes from |
| Stator saving at 13 kn, 15,000 t, deep water, 15 °C, still air | 0.046 | of shaft power | Trial\_Result, step 3 |
| 95% range, low | 0.0218 |   | Uncertainty |
| 95% range, high | 0.0701 |   | Uncertainty |
| Power saved on Choptank Star at those conditions | 136.62 | kW | Trial\_Result, step 3 |
| Second estimate: daily logs, shaft power | 0.0459 |   | Log\_Power\_Fit |
| Third estimate: daily logs, fuel heat | 0.0406 |   | Log\_Power\_Fit. Uses no torsion meter |
| New meter on Choptank reads low by | 0.0385 |   | Torsion\_Meter |
| Extra power on Choptank since the Kingston anchorage | 0.1052 |   | Log\_Power\_Fit |
| Drop in rpm at the same power with the stator | 0.0137 |   | Trial\_Result, step 3 |
| Pocomoke Star: fuel saved | 119.434 | t per year | Pocomoke\_Star |
| Pocomoke Star: fuel saved | 78229 | \$ per year | Pocomoke\_Star |
| Pocomoke Star: payback | 3.9883 | years | Pocomoke\_Star |
| Sheet |   |   | What is on it |
| Inputs |   |   | Ship data, constants, assumptions and the switches that turn each correction on or off |
| Model\_Curve |   |   | Model-test power used as the yardstick |
| Torsion\_Meter |   |   | The meter constant error and the engine check on it |
| Trial\_Setup |   |   | Drafts, displacement, temperature for T1 to T4 |
| Trial\_Runs |   |   | All 40 runs: readings, then wind, wave and temperature corrections |
| Trial\_Pairs |   |   | 20 pairs: current, shallow water, displacement |
| Trial\_Result |   |   | The answer, and what the 20% before-and-after figure is made of |
| Switch\_Tests |   |   | Saved results with each correction off |
| Bunkers |   |   | Heat content of the fuel |
| Log\_Data |   |   | 1,154 daily log lines with calculated columns |
| Log\_Power\_Fit |   |   | Stator and anchorage effects from the logs |
| Log\_Meter\_Fit |   |   | Engine check on the meter |
| Log\_Check |   |   | Monthly index, June and July 2026, tonnes before and after docking |
| Uncertainty |   |   | Error budget |
| Pocomoke\_Star |   |   | Fuel, payback, engine margin |
| Assumptions |   |   | What we assumed and data oddities |
| Trial path: Trial\_Runs → Trial\_Pairs → Trial\_Result. Blue = input. Black = formula. Yellow = key result. Choptank = hull 2211, Nanticoke = hull 2212. |   |   |   |

**Sheet: Inputs**

| Inputs: ship, constants and correction switches |   |   |   |
|---|---|---|---|
| Blue = typed in from a source document or an assumption. Black = formula. Yellow = key result. |   |   |   |
| Item | Value | Unit | Source or reason |
| Length between perpendiculars | 122 | m | Hull 2211 class extracts, section 1 |
| Beam | 20.4 | m | same |
| Midship section coefficient | 0.986 |   | same |
| Waterline, stem to 95% of full beam | 24 | m | same. Used in the wave correction |
| Frontal area above water | 348 | m² | same |
| Propulsive efficiency, shaft to effective | 0.69 |   | same, at 13 kn. Held constant |
| Wetted surface, design | 3620 | m² | same |
| Wetted surface, ballast | 2890 | m² | same |
| Displacement, design | 16850 | t | same |
| Displacement, ballast | 11700 | t | same |
| Reference speed | 13 | kn | Set by W. Carpenter, 10 August 2026 |
| Reference displacement | 15000 | t | same |
| Reference water temperature | 15 | °C | same |
| Sea water density at 15 °C | 1026 | kg/m³ | Standard sea water, 3.5% salinity |
| Salinity | 0.0352 | kg/kg | Standard sea water. Used for viscosity |
| Anemometer height | 24 | m | Trial book, Notes sheet |
| Reference height of the wind coefficients | 10 | m | ASSUMED. The tank report does not say. 10 m is the usual convention |
| Wind profile exponent | 0.1429 |   | Usual value over open sea |
| Knots to m/s | 0.5144 | m/s |   |
| Gravity | 9.81 | m/s² |   |
| Shear modulus used by the original meters | 82.4 | GPa | Sheets TM-2211-01 and TM-2212-01. Usual value for a forged carbon steel shaft |
| Young's modulus on the new sheet | 206 | GPa | Sheet TM-2211-02 |
| Poisson's ratio on the new sheet | 0.3 |   | Sheet TM-2211-02 |
| Shaft diameter | 330 | mm | All three sheets |
| Correction switches: 1 = on, 0 = off | Value |   | What it does |
| Torsion meter, Choptank after docking | 1 |   | Puts the new meter on the same shear modulus as the other two |
| Wind | 1 |   | Relative wind to still air, averaged over each pair |
| Wind height, 24 m to 10 m | 1 |   | Reduces the measured true wind to 10 m |
| Waves | 1 |   | Adds the resistance of head waves (STAWAVE-1 formula) |
| Water temperature and density | 1 |   | Friction at the trial temperature to 15 °C |
| Shallow water | 1 |   | Lackenby speed loss. Only T4 is shallow enough to matter |
| Displacement | 1 |   | Model test curves, trial displacement to 15,000 t |
| Wind force coefficient: angle off the bow, ° | Cx |   | Positive retards the ship. Hull 2211 class extracts, section 3 |
| 0 | 0.82 |   |   |
| 15 | 0.86 |   |   |
| 30 | 0.84 |   |   |
| 45 | 0.7 |   |   |
| 60 | 0.46 |   |   |
| 75 | 0.2 |   |   |
| 90 | 0.02 |   |   |
| 105 | -0.16 |   |   |
| 120 | -0.38 |   |   |
| 135 | -0.56 |   |   |
| 150 | -0.68 |   |   |
| 165 | -0.74 |   |   |
| 180 | -0.72 |   |   |

**Sheet: Model\_Curve**

| Calm-water shaft power from model tests, HT-1408 |   |   |   |   |   |
|---|---|---|---|---|---|
| Deep water, 15 °C, clean hull, still air. Column D interpolates on displacement. Between speeds the workbook interpolates in a straight line. |   |   |   |   |   |
| Speed, kn | Design, 16,850 t, kW | Ballast, 11,700 t, kW | At reference displacement, kW |   |   |
| 10 | 1338 | 1075 | 1243.52 | Model power at reference speed and displacement, kW | 2886.63 |
| 10.25 | 1443 | 1158 | 1340.62 |   |   |
| 10.5 | 1554 | 1245 | 1443 |   |   |
| 10.75 | 1672 | 1338 | 1552.02 |   |   |
| 11 | 1798 | 1437 | 1668.32 |   |   |
| 11.25 | 1931 | 1542 | 1791.26 |   |   |
| 11.5 | 2073 | 1653 | 1922.13 |   |   |
| 11.75 | 2224 | 1770 | 2060.91 |   |   |
| 12 | 2384 | 1894 | 2207.98 |   |   |
| 12.25 | 2553 | 2026 | 2363.69 |   |   |
| 12.5 | 2732 | 2164 | 2527.96 |   |   |
| 12.75 | 2922 | 2311 | 2702.51 |   |   |
| 13 | 3123 | 2465 | 2886.63 |   |   |
| 13.25 | 3335 | 2628 | 3081.03 |   |   |
| 13.5 | 3560 | 2800 | 3286.99 |   |   |
| 13.75 | 3797 | 2981 | 3503.87 |   |   |
| 14 | 4048 | 3171 | 3732.96 |   |   |
| 14.25 | 4312 | 3372 | 3974.33 |   |   |
| 14.5 | 4590 | 3583 | 4228.26 |   |   |
| 14.75 | 4884 | 3805 | 4496.4 |   |   |
| 15 | 5193 | 4037 | 4777.74 |   |   |

**Sheet: Torsion\_Meter**

| Why the new meter on Choptank Star reads low |   |   |   |   |
|---|---|---|---|---|
| The shaft, the gauges and the gauge factor are the same on all three sheets. Only the elastic constants differ. |   |   |   |   |
| Item | TM-2211-01 Choptank 2021 | TM-2212-01 Nanticoke 2021 | TM-2211-02 Choptank Oct 2025 | Note |
| Shear modulus G, GPa | 82.4 | 82.4 | 79.2308 | New sheet: G = E / (2(1+ν)) |
| Section modulus in torsion, πd³/16, m³ | 0.0071 | 0.0071 | 0.0071 |   |
| Computed sensitivity, kNm per microstrain | 1.1629 | 1.1629 | 1.1181 | T = 2ε · G · πd³/16 |
| Sensitivity printed on the sheet | 1.1629 | 1.1629 | 1.1181 |   |
| Difference | -0 | -0 | 0 |   |
| Factor that puts the new meter on the old basis |   |   | 1.04 | Same steel shaft, so G cannot have changed in dock |
| New meter reads low by |   |   | 0.0385 |   |
| Independent check from the engine (Log\_Meter\_Fit) |   |   |   |   |
| Rise in fuel energy per kWh shown, after the new meter |   |   | 0.0384 | Engine fuel rate was left as found in dock, so this rise is a meter error |
| Standard error |   |   | 0.0014 |   |
| Rise expected if only the modulus changed |   |   | 0.04 |   |
| Left over after the correction |   |   | -0.0016 |   |
| The shunt check passed (200 microstrain reads 223.6 kNm) because it tests the arithmetic with the same wrong constant. It does not test the constant. |   |   |   |   |
| Meter zero before and after each trial was within 0.2 kNm, about 0.1% of torque. No correction made. |   |   |   |   |

**Sheet: Trial\_Setup**

| Trial conditions and per-trial factors |   |   |   |   |   |
|---|---|---|---|---|---|
| From R. Hoffman's trial book, rev C, 22 October 2025. |   |   |   |   |   |
| Item | T1 | T2 | T3 | T4 | Note |
| Ship | Choptank Star | Choptank Star | Nanticoke Star | Nanticoke Star |   |
| State | before docking | after docking, with stator | before docking | after docking, no stator |   |
| Date | 2025-09-09 | 2025-10-15 | 2025-07-08 | 2025-08-07 |   |
| Draft forward, m | 7.42 | 7.6 | 7.35 | 7.28 |   |
| Draft aft, m | 7.68 | 7.8 | 7.69 | 7.62 |   |
| Displacement, t | 14950 | 15310 | 14880 | 14720 |   |
| Sea temperature, °C | 25.6 | 22.8 | 24.9 | 24.6 |   |
| Sea water density, kg/m³ | 1025 | 1025 | 1025 | 1025 |   |
| Mean draft, m | 7.55 | 7.7 | 7.52 | 7.45 |   |
| Meter factor | 1 | 1.04 | 1 | 1 | From Torsion\_Meter |
| Air density, kg/m³ | 1.1815 | 1.1927 | 1.1843 | 1.1855 | Air taken at sea temperature |
| Sea water viscosity, 10⁻⁶ m²/s | 0.9234 | 0.9837 | 0.9379 | 0.9442 | Standard sea water formula |
| Wetted surface, m² | 3350.68 | 3401.71 | 3340.76 | 3318.08 | Interpolated on displacement |
| Midship section area, m² | 151.864 | 154.881 | 151.26 | 149.852 | Beam × draft × midship coefficient |
| Viscosity at reference temperature, 10⁻⁶ m²/s | 1.1894 |   |   |   |   |

**Sheet: Trial\_Runs**

| Every run, from reading to corrected power |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to O are Ryan Hoffman's readings. Columns P onward are formulas. Resistance terms: + means the trial ship had more drag than at reference conditions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trial | Run | Power setting | Pair | Heading, ° | Speed over ground, kn | Log speed, kn | Shaft rpm | Torque, kNm | Power shown, kW | Rel. wind, m/s | Rel. wind angle, ° | Depth, m | Wave height, m | Waves from | 2πnQ/60, kW |
| T1 | 1 | 50% | T1-1 | 20 | 11.74 | 11.8 | 141 | 150.4 | 2221 | 1.4 | -16 | 89.2 | 0.5 | astern | 2220.73 |
| T1 | 2 | 50% | T1-1 | 200 | 11 | 11.3 | 141.6 | 150.4 | 2230 | 10.8 | 12 | 87.6 | 0.5 | ahead | 2230.18 |
| T1 | 3 | 65% | T1-2 | 20 | 12.81 | 12.6 | 153.7 | 177.9 | 2863 | 2.3 | -44 | 86.6 | 0.5 | astern | 2863.38 |
| T1 | 4 | 65% | T1-2 | 201 | 11.89 | 12.2 | 153.7 | 176.2 | 2836 | 10.8 | 9 | 88.6 | 0.5 | ahead | 2836.01 |
| T1 | 5 | 75% | T1-3 | 20 | 13.33 | 13.2 | 160.8 | 194.8 | 3280 | 1 | 12 | 87.2 | 0.5 | astern | 3280.22 |
| T1 | 6 | 75% | T1-3 | 200 | 12.47 | 12.8 | 160.8 | 196.7 | 3312 | 11.1 | 1 | 90.5 | 0.5 | ahead | 3312.22 |
| T1 | 7 | 75% | T1-4 | 20 | 13.31 | 13.2 | 161.4 | 198.7 | 3358 | 1.9 | -30 | 93.1 | 0.5 | astern | 3358.38 |
| T1 | 8 | 75% | T1-4 | 199 | 12.55 | 12.9 | 161.1 | 196.2 | 3310 | 11.3 | 6 | 93.4 | 0.5 | ahead | 3309.96 |
| T1 | 9 | 87% | T1-5 | 21 | 13.73 | 13.7 | 169.2 | 218.5 | 3872 | 2 | -16 | 87.9 | 0.5 | astern | 3871.51 |
| T1 | 10 | 87% | T1-5 | 200 | 13.37 | 13.5 | 169.1 | 217.8 | 3857 | 11.4 | 7 | 96 | 0.5 | ahead | 3856.83 |
| T2 | 1 | 50% | T2-1 | 14 | 11.97 | 12 | 142.1 | 144.5 | 2150 | 11.3 | -16 | 140.3 | 0.5 | ahead | 2150.26 |
| T2 | 2 | 50% | T2-1 | 196 | 11.94 | 12.1 | 141.9 | 142.8 | 2122 | 3.9 | 72 | 147.6 | 0.5 | astern | 2121.97 |
| T2 | 3 | 65% | T2-2 | 15 | 13.03 | 12.9 | 154.4 | 172.9 | 2796 | 12.7 | -12 | 154.4 | 0.5 | ahead | 2795.57 |
| T2 | 4 | 65% | T2-2 | 195 | 12.85 | 13.3 | 154.7 | 170 | 2754 | 4.3 | 65 | 146.6 | 0.5 | astern | 2754.02 |
| T2 | 5 | 75% | T2-3 | 16 | 13.68 | 13.5 | 162.2 | 189 | 3210 | 11.8 | -17 | 142.3 | 0.5 | ahead | 3210.27 |
| T2 | 6 | 75% | T2-3 | 195 | 13.43 | 13.8 | 162.2 | 187.2 | 3180 | 3.3 | 66 | 146.6 | 0.5 | astern | 3179.69 |
| T2 | 7 | 75% | T2-4 | 16 | 13.6 | 13.5 | 161.9 | 187.7 | 3182 | 12.1 | -20 | 140.2 | 0.5 | ahead | 3182.29 |
| T2 | 8 | 75% | T2-4 | 195 | 13.56 | 13.9 | 162.8 | 190.1 | 3241 | 4 | 52 | 141.4 | 0.5 | astern | 3240.9 |
| T2 | 9 | 87% | T2-5 | 15 | 14.08 | 14.2 | 170.9 | 206.8 | 3701 | 12 | -17 | 141.4 | 0.5 | ahead | 3701.02 |
| T2 | 10 | 87% | T2-5 | 196 | 14.25 | 14.3 | 170.2 | 208.2 | 3711 | 5.4 | 49 | 153 | 0.5 | astern | 3710.81 |
| T3 | 1 | 50% | T3-1 | 20 | 11.87 | 11.8 | 142.6 | 149 | 2225 | 2.4 | -47 | 72.8 | 0.4 | astern | 2225.02 |
| T3 | 2 | 50% | T3-1 | 200 | 11.2 | 11.5 | 141.5 | 150 | 2223 | 10.2 | 5 | 77.9 | 0.4 | ahead | 2222.68 |
| T3 | 3 | 65% | T3-2 | 19 | 12.92 | 12.9 | 155.2 | 179.2 | 2912 | 3 | -28 | 75.2 | 0.4 | astern | 2912.45 |
| T3 | 4 | 65% | T3-2 | 200 | 12.16 | 12.5 | 155.7 | 177.2 | 2889 | 10.6 | 3 | 71.8 | 0.4 | ahead | 2889.22 |
| T3 | 5 | 75% | T3-3 | 21 | 13.48 | 13.1 | 162.9 | 196 | 3344 | 2.3 | -26 | 72.7 | 0.4 | astern | 3343.53 |
| T3 | 6 | 75% | T3-3 | 200 | 12.71 | 13.1 | 162.8 | 194.9 | 3323 | 10.9 | 7 | 76.2 | 0.4 | ahead | 3322.73 |
| T3 | 7 | 75% | T3-4 | 20 | 13.39 | 13.3 | 162.1 | 193.7 | 3288 | 2.4 | -19 | 76.5 | 0.4 | astern | 3288.07 |
| T3 | 8 | 75% | T3-4 | 201 | 12.78 | 12.9 | 162.9 | 195.2 | 3330 | 11.6 | 7 | 71.9 | 0.4 | ahead | 3329.89 |
| T3 | 9 | 87% | T3-5 | 20 | 13.87 | 13.8 | 171.1 | 214.7 | 3847 | 3.4 | -29 | 74.7 | 0.4 | astern | 3846.9 |
| T3 | 10 | 87% | T3-5 | 201 | 13.49 | 13.5 | 170.4 | 214.8 | 3833 | 11.7 | 10 | 74.2 | 0.4 | ahead | 3832.94 |
| T4 | 1 | 50% | T4-1 | 10 | 12.07 | 12.1 | 143.7 | 148.8 | 2239 | 1.3 | -24 | 32.1 | 0.4 | astern | 2239.18 |
| T4 | 2 | 50% | T4-1 | 190 | 11.28 | 11.6 | 143.6 | 147.4 | 2217 | 11.3 | 4 | 31.5 | 0.4 | ahead | 2216.57 |
| T4 | 3 | 65% | T4-2 | 11 | 13.19 | 13.1 | 157.2 | 176.5 | 2906 | 1.7 | 19 | 32.6 | 0.4 | astern | 2905.53 |
| T4 | 4 | 65% | T4-2 | 190 | 12.22 | 12.7 | 156.2 | 175.1 | 2864 | 11.2 | -3 | 32.7 | 0.4 | ahead | 2864.15 |
| T4 | 5 | 75% | T4-3 | 10 | 13.71 | 13.4 | 163.7 | 192.2 | 3295 | 2 | 14 | 32 | 0.4 | astern | 3294.81 |
| T4 | 6 | 75% | T4-3 | 192 | 12.83 | 13.2 | 164.6 | 193.9 | 3342 | 11.3 | 2 | 32.4 | 0.4 | ahead | 3342.23 |
| T4 | 7 | 75% | T4-4 | 10 | 13.61 | 13.6 | 164.1 | 192.4 | 3306 | 2.3 | -16 | 31.4 | 0.4 | astern | 3306.3 |
| T4 | 8 | 75% | T4-4 | 190 | 12.93 | 13.4 | 164.4 | 192.4 | 3312 | 11.2 | 2 | 32 | 0.4 | ahead | 3312.34 |
| T4 | 9 | 87% | T4-5 | 10 | 14.09 | 14.1 | 172.9 | 214.3 | 3880 | 3.3 | 4 | 32.8 | 0.4 | astern | 3880.13 |
| T4 | 10 | 87% | T4-5 | 191 | 13.68 | 13.8 | 172.5 | 213.4 | 3855 | 12.1 | 0 | 31.2 | 0.4 | ahead | 3854.89 |

… (more columns in the original file)

**Sheet: Trial\_Pairs**

| Pairs: current removed, then shallow water and displacement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Averaging two opposite runs removes the current. The index is power divided by the model-test power at the same speed and 15,000 t. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pair | Trial | Mean speed, kn | Mean corrected power, kW | Mean rpm | Mean depth, m | Section area / depth² | Speed loss, shallow water | Deep-water speed, kn | Model power at trial displacement, kW | Model power at 15,000 t, kW | Power at 15,000 t, kW | Index | Index with meter as read | Log less GPS speed, kn | rpm at 3,000 kW |
| T1-1 | T1 | 11.37 | 2214.1 | 141.3 | 88.4 | 0.0194 | 0 | 11.37 | 1850.16 | 1854.08 | 2218.79 | 1.1967 | 1.1967 | 0.18 | 156.09 |
| T1-2 | T1 | 12.35 | 2841.59 | 153.7 | 87.6 | 0.0198 | 0 | 12.35 | 2424.12 | 2429.4 | 2847.78 | 1.1722 | 1.1722 | 0.05 | 156.356 |
| T1-3 | T1 | 12.9 | 3290.09 | 160.8 | 88.85 | 0.0192 | 0 | 12.9 | 2806.78 | 2812.98 | 3297.36 | 1.1722 | 1.1722 | 0.1 | 155.831 |
| T1-4 | T1 | 12.93 | 3328.32 | 161.25 | 93.25 | 0.0175 | 0 | 12.93 | 2828.82 | 2835.08 | 3335.69 | 1.1766 | 1.1766 | 0.12 | 155.672 |
| T1-5 | T1 | 13.55 | 3863.07 | 169.15 | 91.95 | 0.018 | 0 | 13.55 | 3322.88 | 3330.37 | 3871.78 | 1.1626 | 1.1626 | 0.05 | 155.463 |
| T2-1 | T2 | 11.955 | 2190.69 | 142 | 143.95 | 0.0075 | 0 | 11.955 | 2210.61 | 2181.51 | 2161.85 | 0.991 | 0.9523 | 0.095 | 156.955 |
| T2-2 | T2 | 12.94 | 2851.38 | 154.55 | 150.5 | 0.0068 | 0 | 12.94 | 2881.37 | 2842.44 | 2812.86 | 0.9896 | 0.9511 | 0.16 | 156.562 |
| T2-3 | T2 | 13.555 | 3293.79 | 162.2 | 144.45 | 0.0074 | 0 | 13.555 | 3381.19 | 3334.7 | 3248.51 | 0.9742 | 0.9364 | 0.095 | 156.768 |
| T2-4 | T2 | 13.58 | 3314.8 | 162.35 | 140.8 | 0.0078 | 0 | 13.58 | 3403.22 | 3356.39 | 3269.19 | 0.974 | 0.9363 | 0.12 | 156.642 |
| T2-5 | T2 | 14.165 | 3833.3 | 170.55 | 147.2 | 0.0071 | 0 | 14.165 | 3947.56 | 3892.26 | 3779.6 | 0.9711 | 0.9335 | 0.085 | 156.885 |
| T3-1 | T3 | 11.535 | 2219.09 | 142.05 | 75.35 | 0.0266 | 0 | 11.535 | 1931.66 | 1941.56 | 2230.46 | 1.1488 | 1.1488 | 0.115 | 156.957 |
| T3-2 | T3 | 12.54 | 2904.61 | 155.45 | 73.5 | 0.028 | 0 | 12.54 | 2542.49 | 2555.89 | 2919.91 | 1.1424 | 1.1424 | 0.16 | 157.202 |
| T3-3 | T3 | 13.095 | 3335.18 | 162.85 | 74.45 | 0.0273 | 0 | 13.095 | 2944.74 | 2960.5 | 3353.04 | 1.1326 | 1.1326 | 0.005 | 157.233 |
| T3-4 | T3 | 13.085 | 3308.16 | 162.5 | 74.2 | 0.0275 | 0 | 13.085 | 2937.01 | 2952.73 | 3325.86 | 1.1264 | 1.1264 | 0.015 | 157.276 |
| T3-5 | T3 | 13.68 | 3842.25 | 170.75 | 74.45 | 0.0273 | 0 | 13.68 | 3424.5 | 3443.15 | 3863.18 | 1.122 | 1.122 | -0.03 | 157.263 |
| T4-1 | T4 | 11.675 | 2216.74 | 143.65 | 31.8 | 0.1482 | 0.0122 | 11.8174 | 2075.34 | 2100.55 | 2243.67 | 1.0681 | 1.0681 | 0.175 | 158.629 |
| T4-2 | T4 | 12.705 | 2881.01 | 156.7 | 32.65 | 0.1406 | 0.0112 | 12.8479 | 2740.41 | 2774.63 | 2916.99 | 1.0513 | 1.0513 | 0.195 | 158.758 |
| T4-3 | T4 | 13.27 | 3320.26 | 164.15 | 32.2 | 0.1445 | 0.0117 | 13.4258 | 3185.41 | 3225.87 | 3362.44 | 1.0423 | 1.0423 | 0.03 | 158.72 |
| T4-4 | T4 | 13.27 | 3311.93 | 164.25 | 31.7 | 0.1491 | 0.0123 | 13.4334 | 3191.56 | 3232.11 | 3354.01 | 1.0377 | 1.0377 | 0.23 | 158.964 |
| T4-5 | T4 | 13.885 | 3875.87 | 172.7 | 32 | 0.1463 | 0.012 | 14.0512 | 3734.01 | 3782.4 | 3926.09 | 1.038 | 1.038 | 0.065 | 158.68 |

… (more columns in the original file)

**Sheet: Trial\_Result**

| From four trials to the stator saving |   |   |   |   |   |
|---|---|---|---|---|---|
| Step 1. Each trial at 13 kn and 15,000 t | T1 | T2 | T3 | T4 | Note |
| Ship | Choptank Star | Choptank Star | Nanticoke Star | Nanticoke Star |   |
| Index at 13 kn (straight-line fit to 5 pairs) | 1.1706 | 0.9824 | 1.1317 | 1.0492 |   |
| Slope of index, per kn | -0.0143 | -0.0104 | -0.013 | -0.0146 |   |
| Scatter about the line | 0.0055 | 0.0045 | 0.0041 | 0.004 |   |
| Standard error at 13 kn | 0.0028 | 0.0021 | 0.0019 | 0.0018 |   |
| Shaft power at reference conditions, kW | 3379.15 | 2835.94 | 3266.68 | 3028.6 |   |
| Same with the meter as read, kW | 3379.15 | 2725.71 | 3266.68 | 3028.6 |   |
| rpm at 3,000 kW | 155.883 | 156.763 | 157.186 | 158.75 |   |
| Mean index of 5 pairs, meter as read | 1.1761 | 0.9419 | 1.1344 | 1.0475 |   |
| Step 2. How the two hulls compared when new | Speed, kn | Power, kW | rpm | Index at 11,700 t | Delivery trials, yard meter, corrected by the yard |
| Choptank Star, 12 March 2015 | 12.64 | 2200 | 144.1 | 0.9794 |   |
| Choptank Star, 12 March 2015 | 13.66 | 2861 | 157.5 | 0.9812 |   |
| Choptank Star, 12 March 2015 | 14.54 | 3546 | 169.1 | 0.98 |   |
| Choptank Star, 12 March 2015 | 15.29 | 4243 | 179.3 | 0.9825 | The table stops at 15 kn. Points above it run on as a power law |
| Nanticoke Star, 27 August 2015 | 12.6 | 2220 | 144.4 | 0.9987 |   |
| Nanticoke Star, 27 August 2015 | 13.64 | 2899 | 158.1 | 0.9992 |   |
| Nanticoke Star, 27 August 2015 | 14.47 | 3556 | 168.8 | 0.9995 |   |
| Nanticoke Star, 27 August 2015 | 15.15 | 4179 | 178.3 | 0.9995 |   |
| Pocomoke Star, 4 April 2016 | 12.51 | 2160 | 143.4 | 0.9954 |   |
| Pocomoke Star, 4 April 2016 | 13.61 | 2866 | 157.1 | 0.9953 |   |
| Pocomoke Star, 4 April 2016 | 14.55 | 3598 | 169.6 | 0.9919 |   |
| Pocomoke Star, 4 April 2016 | 15.27 | 4279 | 179.7 | 0.9954 |   |
| Choptank / Nanticoke, power at the same speed |   |   |   | 0.9815 | Choptank was built the slightly easier ship. Not the stator, so it is taken out |
| Pocomoke / Nanticoke, power at the same speed |   |   |   | 0.9953 | For the sister-ship test of Pocomoke Star |
| Choptank / Nanticoke, rpm at the same power |   |   |   | 1.0012 |   |
| Step 3. The stator saving | Result |   |   |   | Formula |
| Saving from the stator, sister ships after docking (T2 against T4) | 0.046 |   |   |   | 1 − (T2 / T4) / (Choptank / Nanticoke when new) |
| Power without the stator at reference conditions, Choptank Star, kW | 2972.56 |   |   |   |   |
| Power saved by the stator, kW | 136.62 |   |   |   |   |
| Drop in rpm at the same power due to the stator | 0.0137 |   |   |   | Used for the engine margin check |
| Step 4. Where the 20% before-and-after figure goes: Choptank at 13 kn | kW | Share of T1 |   |   | What it is |
| Before docking, T1 | 3379.15 |   |   |   |   |
| Apparent saving, meter as read | 653.438 | 0.1934 |   |   | 19 to 20%, depending on how the line is drawn |
| of which meter error | 110.23 | 0.0326 |   |   | New meter reads low |
| of which blasting, new paint and propeller polish | 406.589 | 0.1203 |   |   | 58 months of fouling and roughness removed |
| of which stator | 136.62 | 0.0404 |   |   | As a share of the fouled T1 power. Against a clean ship it is the saving in step 3 |
| True total gain from the docking, all causes | 543.209 | 0.1608 |   |   |   |
| Apparent saving from averages rather than the fitted line |   | 0.1991 |   |   | Reproduces 20% |
| Step 5. Why we do not just compare the two before-and-after gains | Result |   |   |   | Note |
| Choptank gain, T1 to T2, stator and docking | 0.1608 |   |   |   |   |
| Nanticoke gain, T3 to T4, docking only | 0.0729 |   |   |   | Last docked 27 months before; Choptank 58 months |
| Difference of the two, as a ratio | 0.0948 |   |   |   | Too high. It counts the extra fouling on Choptank as stator saving |
| Docking gain on Choptank without the stator | 0.1203 |   |   |   |   |
| Mean hull roughness before docking, Choptank / Nanticoke, microns | 262 | 181 |   |   | After washing, so fouling is not in these figures |
| Mean hull roughness after docking, Choptank / Nanticoke, microns | 114 | 115 |   |   | Same. This is why T2 against T4 is the fair comparison |

**Sheet: Switch\_Tests**

| What each correction is worth |   |   |   |   |
|---|---|---|---|---|
| Saved results from running this workbook with one switch on the Inputs sheet set to 0 at a time. To repeat a line, change the switch and read Trial\_Result. |   |   |   |   |
| Case | Stator saving (T2 against T4) | Choptank total gain (T1 to T2) | Nanticoke total gain (T3 to T4) | Reading |
| All corrections on | 0.046 | 0.1608 | 0.0729 |   |
| Torsion meter off | 0.0831 | 0.1934 | 0.0729 | Meter error would nearly double the stator figure |
| Wind off | 0.0397 | 0.1548 | 0.0718 | Small, because each trial has paired runs |
| Wind height off | 0.0468 | 0.1617 | 0.0733 | Assumption on reference height does not matter |
| Waves off | 0.0441 | 0.1601 | 0.0727 | Small |
| Temperature off | 0.045 | 0.1598 | 0.073 | Small. All four trials were in warm water |
| Shallow water off | 0.0818 | 0.1608 | 0.0367 | T4 was run in 32 m. Leaving this out would nearly double the stator figure |
| Displacement off | 0.0207 | 0.1473 | 0.0795 | T2 was about 590 t heavier than T4 |
| Check on the shallow-water step, T4, 75% setting |   |   |   |   |
| Lackenby: speed loss used here | 0.0117 |   |   |   |
| Same, as power | 0.0398 |   |   |   |
| Raven (2016) viscous term: 0.57 (draft/depth)^1.79 | 0.0415 |   |   | Share of viscous drag, form factor 0.2 assumed |
| Same, as power, with sinkage | 0.0213 |   |   | Sinkage adds about 0.3% |
| Stator saving if the Raven figure were used | 0.0633 |   |   | Higher. We keep the lower answer and carry the gap as uncertainty |

**Sheet: Bunkers**

| Bunker delivery notes |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Heat content decides how many tonnes a kWh costs. Port names on some notes do not match the daily log. Only dates, grade and heat content are used. |   |   |   |   |   |   |   |   |   |   |   |
| bdn\_no | vessel | date | port | fuel | iso\_grade | quantity\_t | density\_15c\_kg\_m3 | sulphur\_pct | net\_calorific\_value\_mj\_kg | Average heat content, weighted by tonnes | MJ/kg |
| CS-BDN-01 | Choptank Star | 2025-01-09 | Savannah | VLSFO | RMG 380 | 194.8 | 942.3 | 0.47 | 41.39 | Choptank Star, VLSFO, to 9 October 2025 | 41.5123 |
| CS-BDN-02 | Choptank Star | 2025-02-03 | Houston | VLSFO | RMG 380 | 194.9 | 939 | 0.44 | 41.56 | Choptank Star, LSMGO, since 9 October 2025 | 42.7796 |
| CS-BDN-03 | Choptank Star | 2025-02-28 | Houston | VLSFO | RMG 380 | 232.4 | 946.5 | 0.47 | 41.52 | Nanticoke Star, VLSFO, throughout | 41.4969 |
| CS-BDN-04 | Choptank Star | 2025-03-30 | Savannah | VLSFO | RMG 380 | 185.7 | 941.8 | 0.47 | 41.47 | Extra heat per tonne, LSMGO over VLSFO | 0.0305 |
| CS-BDN-05 | Choptank Star | 2025-04-22 | Norfolk | VLSFO | RMG 380 | 197.3 | 945.4 | 0.46 | 41.53 |   |   |
| CS-BDN-06 | Choptank Star | 2025-05-14 | Houston | VLSFO | RMG 380 | 186.1 | 948.7 | 0.46 | 41.5 |   |   |
| CS-BDN-07 | Choptank Star | 2025-06-09 | Savannah | VLSFO | RMG 380 | 221.5 | 941.8 | 0.45 | 41.62 |   |   |
| CS-BDN-08 | Choptank Star | 2025-06-30 | Houston | VLSFO | RMG 380 | 170.4 | 946.2 | 0.48 | 41.55 |   |   |
| CS-BDN-09 | Choptank Star | 2025-07-22 | New Orleans | VLSFO | RMG 380 | 237.4 | 938.3 | 0.48 | 41.52 |   |   |
| CS-BDN-10 | Choptank Star | 2025-08-13 | Houston | VLSFO | RMG 380 | 196.5 | 945.5 | 0.48 | 41.48 |   |   |
| CS-BDN-11 | Choptank Star | 2025-09-08 | Houston | VLSFO | RMG 380 | 195.9 | 944.4 | 0.47 | 41.48 |   |   |
| CS-BDN-12 | Choptank Star | 2025-10-11 | Houston | LSMGO | DMA | 192.2 | 846.5 | 0.041 | 42.73 |   |   |
| CS-BDN-13 | Choptank Star | 2025-10-31 | Savannah | LSMGO | DMA | 207.4 | 850.5 | 0.063 | 42.81 |   |   |
| CS-BDN-14 | Choptank Star | 2025-11-19 | Houston | LSMGO | DMA | 174.2 | 847.6 | 0.051 | 42.77 |   |   |
| CS-BDN-15 | Choptank Star | 2025-12-12 | Houston | LSMGO | DMA | 245.6 | 849.5 | 0.065 | 42.83 |   |   |
| CS-BDN-16 | Choptank Star | 2026-01-11 | Baltimore | LSMGO | DMA | 177.4 | 848.2 | 0.056 | 42.75 |   |   |
| CS-BDN-17 | Choptank Star | 2026-02-07 | Norfolk | LSMGO | DMA | 203.4 | 847.9 | 0.053 | 42.8 |   |   |
| CS-BDN-18 | Choptank Star | 2026-03-01 | Baltimore | LSMGO | DMA | 232 | 850.5 | 0.049 | 42.83 |   |   |
| CS-BDN-19 | Choptank Star | 2026-04-03 | New Orleans | LSMGO | DMA | 207.5 | 847.6 | 0.072 | 42.83 |   |   |
| CS-BDN-20 | Choptank Star | 2026-04-25 | Savannah | LSMGO | DMA | 206.8 | 847.5 | 0.052 | 42.81 |   |   |
| CS-BDN-21 | Choptank Star | 2026-05-20 | Norfolk | LSMGO | DMA | 234.9 | 847.1 | 0.064 | 42.67 |   |   |
| CS-BDN-22 | Choptank Star | 2026-06-11 | Baltimore | LSMGO | DMA | 212.2 | 847.8 | 0.069 | 42.73 |   |   |
| CS-BDN-23 | Choptank Star | 2026-07-04 | New Orleans | LSMGO | DMA | 150.2 | 845.8 | 0.056 | 42.79 |   |   |
| NS-BDN-01 | Nanticoke Star | 2025-01-16 | Baltimore | VLSFO | RMG 380 | 226 | 934.8 | 0.43 | 41.53 |   |   |
| NS-BDN-02 | Nanticoke Star | 2025-02-12 | Houston | VLSFO | RMG 380 | 234.4 | 945.4 | 0.47 | 41.4 |   |   |
| NS-BDN-03 | Nanticoke Star | 2025-03-09 | New Orleans | VLSFO | RMG 380 | 210.9 | 938.8 | 0.47 | 41.52 |   |   |
| NS-BDN-04 | Nanticoke Star | 2025-03-29 | Norfolk | VLSFO | RMG 380 | 180.5 | 946.8 | 0.46 | 41.5 |   |   |
| NS-BDN-05 | Nanticoke Star | 2025-04-23 | Baltimore | VLSFO | RMG 380 | 243.1 | 928 | 0.49 | 41.56 |   |   |
| NS-BDN-06 | Nanticoke Star | 2025-05-17 | Savannah | VLSFO | RMG 380 | 231 | 941.6 | 0.49 | 41.57 |   |   |
| NS-BDN-07 | Nanticoke Star | 2025-06-15 | Norfolk | VLSFO | RMG 380 | 191.3 | 942.4 | 0.44 | 41.46 |   |   |
| NS-BDN-08 | Nanticoke Star | 2025-08-04 | Baltimore | VLSFO | RMG 380 | 202.2 | 938.7 | 0.49 | 41.47 |   |   |
| NS-BDN-09 | Nanticoke Star | 2025-09-02 | Norfolk | VLSFO | RMG 380 | 204.9 | 931 | 0.51 | 41.47 |   |   |
| NS-BDN-10 | Nanticoke Star | 2025-09-25 | Baltimore | VLSFO | RMG 380 | 157.7 | 941.2 | 0.43 | 41.47 |   |   |
| NS-BDN-11 | Nanticoke Star | 2025-10-20 | Savannah | VLSFO | RMG 380 | 222.2 | 945.1 | 0.47 | 41.39 |   |   |
| NS-BDN-12 | Nanticoke Star | 2025-11-16 | Houston | VLSFO | RMG 380 | 217 | 948.8 | 0.47 | 41.53 |   |   |
| NS-BDN-13 | Nanticoke Star | 2025-12-09 | New Orleans | VLSFO | RMG 380 | 220.4 | 944.4 | 0.44 | 41.56 |   |   |
| NS-BDN-14 | Nanticoke Star | 2026-01-05 | Norfolk | VLSFO | RMG 380 | 172.7 | 942.6 | 0.43 | 41.44 |   |   |
| NS-BDN-15 | Nanticoke Star | 2026-01-26 | Houston | VLSFO | RMG 380 | 186.9 | 937.6 | 0.47 | 41.57 |   |   |
| NS-BDN-16 | Nanticoke Star | 2026-02-23 | New Orleans | VLSFO | RMG 380 | 224.8 | 934.6 | 0.47 | 41.5 |   |   |
| NS-BDN-17 | Nanticoke Star | 2026-03-22 | Norfolk | VLSFO | RMG 380 | 198.4 | 940.1 | 0.44 | 41.38 |   |   |
| NS-BDN-18 | Nanticoke Star | 2026-04-16 | Baltimore | VLSFO | RMG 380 | 210.6 | 948.6 | 0.48 | 41.51 |   |   |
| NS-BDN-19 | Nanticoke Star | 2026-05-06 | New Orleans | VLSFO | RMG 380 | 238.9 | 938.5 | 0.45 | 41.52 |   |   |
| NS-BDN-20 | Nanticoke Star | 2026-06-01 | Savannah | VLSFO | RMG 380 | 181.1 | 945.3 | 0.45 | 41.53 |   |   |
| NS-BDN-21 | Nanticoke Star | 2026-06-22 | New Orleans | VLSFO | RMG 380 | 232.2 | 943.4 | 0.46 | 41.48 |   |   |
| NS-BDN-22 | Nanticoke Star | 2026-07-12 | Savannah | VLSFO | RMG 380 | 170.9 | 955.3 | 0.47 | 41.56 |   |   |

**Sheet: Log\_Data**

| Daily logs, both ships, January 2025 to July 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to T are the log as received. Columns U onward are formulas. Period: C0, N0 before docking; C1 Choptank after docking; C2 Choptank after the Kingston anchorage; N1 Nanticoke after docking. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| date | vessel | status | voyage | area | hours\_uw | disp\_t | draft\_f | draft\_a | bf | wind\_rel | sst\_c | sog\_kn | stw\_kn | shaft\_rpm | shaft\_kw |
| 2025-01-01 | Choptank Star | SEA | CS-042L | US Gulf | 18.4 | 16370 | 8.06 | 8.34 | 3 | astern | 22.8 | 12.25 | 12.44 | 159.6 | 3206 |
| 2025-01-02 | Choptank Star | SEA | CS-042L | US Gulf | 10.9 | 16360 | 7.98 | 8.42 | 3 | head | 23.4 | 12.91 | 12.74 | 160.8 | 3362 |
| 2025-01-03 | Choptank Star | SEA | CS-042L | US Gulf | 24 | 16340 | 7.98 | 8.42 | 5 | beam | 21.8 | 12.08 | 12.18 | 155 | 2950 |
| 2025-01-04 | Choptank Star | SEA | CS-042L | US Gulf | 24 | 16370 | 8.12 | 8.28 | 2 | bow | 21.6 | 12.3 | 12.91 | 160.5 | 3288 |
| 2025-01-05 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 16.9 |   |   |   |   |
| 2025-01-06 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 17.4 |   |   |   |   |
| 2025-01-07 | Choptank Star | SEA | CS-043B | US East Coast | 13 | 12230 | 5.85 | 6.86 | 7 | bow | 16.4 | 10.56 | 10.95 | 137.7 | 2191 |
| 2025-01-08 | Choptank Star | SEA | CS-043B | US East Coast | 10.2 | 12210 | 5.64 | 7.06 | 2 | quarter | 16.7 | 12.04 | 12.18 | 142.7 | 2269 |
| 2025-01-09 | Choptank Star | SEA | CS-043B | US East Coast | 24 | 12210 | 5.71 | 6.99 | 3 | bow | 16.6 | 11.93 | 11.86 | 137.9 | 2059 |
| 2025-01-10 | Choptank Star | SEA | CS-043B | US East Coast | 24 | 12240 | 5.85 | 6.85 | 3 | bow | 16.7 | 12.1 | 12.24 | 140 | 2199 |
| 2025-01-11 | Choptank Star | SEA | CS-043B | US East Coast | 24 | 12210 | 5.86 | 6.84 | 4 | quarter | 16 | 12.01 | 11.91 | 140.8 | 2215 |
| 2025-01-12 | Choptank Star | SEA | CS-043B | US East Coast | 24 | 12250 | 5.87 | 6.83 | 3 | astern | 16.3 | 11.99 | 11.93 | 138 | 2084 |
| 2025-01-13 | Choptank Star | SEA | CS-043B | US East Coast | 24 | 12260 | 5.8 | 6.9 | 2 | astern | 16.8 | 11.91 | 11.79 | 139.6 | 2139 |
| 2025-01-14 | Choptank Star | SEA | CS-043B | US East Coast | 21.9 | 12250 | 5.65 | 7.05 | 3 | astern | 17.1 | 12.26 | 12.25 | 142.3 | 2311 |
| 2025-01-15 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 17.1 |   |   |   |   |
| 2025-01-16 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 17 |   |   |   |   |
| 2025-01-17 | Choptank Star | SEA | CS-044L | W. North Atlantic | 24 | 16340 | 7.96 | 8.4 | 5 | beam | 20.3 | 12.57 | 12.65 | 160.4 | 3365 |
| 2025-01-18 | Choptank Star | SEA | CS-044L | W. North Atlantic | 17.8 | 16300 | 8.02 | 8.34 | 4 | bow | 19.8 | 13.53 | 13.25 | 171.8 | 4058 |
| 2025-01-19 | Choptank Star | SEA | CS-044L | W. North Atlantic | 24 | 16350 | 7.96 | 8.4 | 5 | quarter | 19.1 | 12.87 | 12.74 | 162 | 3367 |
| 2025-01-20 | Choptank Star | SEA | CS-044L | W. North Atlantic | 24 | 16340 | 7.98 | 8.38 | 4 | beam | 19.6 | 13.28 | 13.29 | 168.2 | 3753 |
| 2025-01-21 | Choptank Star | SEA | CS-044L | W. North Atlantic | 24 | 16320 | 8.02 | 8.34 | 3 | head | 20.1 | 13.01 | 13.1 | 168.1 | 3824 |
| 2025-01-22 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 16.8 |   |   |   |   |
| 2025-01-23 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 15.6 |   |   |   |   |
| 2025-01-24 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 16.2 |   |   |   |   |
| 2025-01-25 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 16.3 |   |   |   |   |
| 2025-01-26 | Choptank Star | SEA | CS-045B | W. North Atlantic | 19.1 | 12170 | 5.64 | 7 | 3 | astern | 19.8 | 13.47 | 13.5 | 157.9 | 3110 |
| 2025-01-27 | Choptank Star | SEA | CS-045B | W. North Atlantic | 24 | 12180 | 5.58 | 7.06 | 2 | head | 20.8 | 13.49 | 13.42 | 160 | 3249 |
| 2025-01-28 | Choptank Star | SEA | CS-045B | W. North Atlantic | 17.7 | 12140 | 5.74 | 6.9 | 2 | bow | 19.2 | 13.37 | 13.72 | 158.5 | 3203 |
| 2025-01-29 | Choptank Star | SEA | CS-045B | W. North Atlantic | 24 | 12180 | 5.61 | 7.03 | 1 | beam | 19.7 | 13.39 | 13.35 | 155.5 | 2981 |
| 2025-01-30 | Choptank Star | SEA | CS-045B | W. North Atlantic | 24 | 12170 | 5.86 | 6.77 | 3 | quarter | 19.8 | 13.21 | 13.41 | 158.5 | 3196 |
| 2025-01-31 | Choptank Star | SEA | CS-045B | W. North Atlantic | 24 | 12170 | 5.78 | 6.86 | 6 | beam | 20.6 | 12.58 | 12.49 | 147.6 | 2648 |
| 2025-02-01 | Choptank Star | SEA | CS-045B | W. North Atlantic | 24 | 12170 | 5.76 | 6.87 | 3 | astern | 20.2 | 13.05 | 13.29 | 159.4 | 3196 |
| 2025-02-02 | Choptank Star | SEA | CS-045B | W. North Atlantic | 24 | 12130 | 5.58 | 7.05 | 6 | astern | 20.3 | 12.01 | 12.16 | 142.4 | 2291 |
| 2025-02-03 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 15.6 |   |   |   |   |
| 2025-02-04 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 15.2 |   |   |   |   |
| 2025-02-05 | Choptank Star | SEA | CS-046L | US East Coast | 24 | 15010 | 7.36 | 7.83 | 3 | bow | 14.8 | 11.95 | 12.13 | 147.5 | 2584 |
| 2025-02-06 | Choptank Star | SEA | CS-046L | US East Coast | 24 | 14990 | 7.48 | 7.71 | 4 | quarter | 15.6 | 12.35 | 12.25 | 149.5 | 2646 |
| 2025-02-07 | Choptank Star | SEA | CS-046L | US East Coast | 24 | 15000 | 7.53 | 7.66 | 4 | head | 14.4 | 12.1 | 12.29 | 155.8 | 3033 |
| 2025-02-08 | Choptank Star | SEA | CS-046L | US East Coast | 24 | 15030 | 7.49 | 7.7 | 4 | beam | 15.5 | 12.06 | 11.9 | 147.8 | 2607 |
| 2025-02-09 | Choptank Star | SEA | CS-046L | US East Coast | 24 | 15020 | 7.48 | 7.71 | 4 | bow | 15.7 | 11.65 | 12.09 | 151.9 | 2793 |
| 2025-02-10 | Choptank Star | SEA | CS-046L | US East Coast | 24 | 15000 | 7.47 | 7.72 | 2 | astern | 15.7 | 11.57 | 12.07 | 147.9 | 2595 |
| 2025-02-11 | Choptank Star | SEA | CS-046L | US East Coast | 18.3 | 15040 | 7.38 | 7.81 | 2 | beam | 14.1 | 12.11 | 12.04 | 145.5 | 2447 |
| 2025-02-12 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 16.2 |   |   |   |   |
| 2025-02-13 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 16.1 |   |   |   |   |
| 2025-02-14 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 15.3 |   |   |   |   |
| 2025-02-15 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 16.2 |   |   |   |   |
| 2025-02-16 | Choptank Star | SEA | CS-047B | US Gulf | 24 | 12400 | 5.73 | 7.13 | 7 | bow | 21.1 | 11.04 | 10.74 | 137 | 2180 |
| 2025-02-17 | Choptank Star | SEA | CS-047B | US Gulf | 20.4 | 12440 | 5.94 | 6.93 | 2 | quarter | 20.8 | 11.76 | 12.17 | 141.9 | 2281 |
| 2025-02-18 | Choptank Star | SEA | CS-047B | US Gulf | 24 | 12390 | 5.97 | 6.89 | 4 | bow | 21.7 | 12.32 | 12.25 | 143.6 | 2384 |
| 2025-02-19 | Choptank Star | SEA | CS-047B | US Gulf | 10.2 | 12410 | 5.87 | 6.99 | 4 | head | 20.9 | 11.98 | 12.31 | 148.1 | 2613 |
| 2025-02-20 | Choptank Star | SEA | CS-047B | US Gulf | 9.7 | 12420 | 5.83 | 7.03 | 2 | beam | 20.9 | 11.98 | 12.2 | 143 | 2314 |
| 2025-02-21 | Choptank Star | SEA | CS-047B | US Gulf | 24 | 12420 | 5.69 | 7.18 | 4 | bow | 22.5 | 11.88 | 12.39 | 145.4 | 2486 |
| 2025-02-22 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 15.1 |   |   |   |   |
| 2025-02-23 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 15.6 |   |   |   |   |
| 2025-02-24 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 15.9 |   |   |   |   |
| 2025-02-25 | Choptank Star | SEA | CS-048L | US East Coast | 24 | 15480 | 7.64 | 7.95 | 3 | beam | 14.2 | 12.47 | 12.44 | 155.8 | 3037 |
| 2025-02-26 | Choptank Star | SEA | CS-048L | US East Coast | 24 | 15460 | 7.57 | 8.02 | 2 | quarter | 15.2 | 12.61 | 12.86 | 159.1 | 3153 |

… (1,097 more rows and more columns in the original file)

**Sheet: Log\_Power\_Fit**

| Second estimate of the stator, from the daily logs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Days after docking, 18 h or more at sea, Beaufort 4 or less. Least-squares fit (LINEST) of the log of the index on five factors. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Log\_Data row | Ship | Date | Choptank = 1 | After anchorage = 1 | Months since docking | Beaufort² | Wind ahead or on bow = 1 | ln power index | ln fuel heat index | ln power index, GPS speed | Fit on power index (log speed) | Wind ahead | Beaufort² | Months | Anchorage |
| 297 | Choptank Star | 2025-10-20 | 1 | 0 | 0.3618 | 4 | 0 | -0.0561 | 1.9587 | -0.0949 | Coefficient | 0.0184 | 0.0026 | 0.0021 | 0.1 |
| 298 | Choptank Star | 2025-10-21 | 1 | 0 | 0.3947 | 9 | 0 | -0.0565 | 1.9593 | 0.0008 | Standard error | 0.0047 | 0.0004 | 0.0008 | 0.0086 |
| 299 | Choptank Star | 2025-10-22 | 1 | 0 | 0.4276 | 9 | 1 | -0.0357 | 1.9997 | -0.0044 | R² | 0.5471 |   |   |   |
| 310 | Choptank Star | 2025-11-02 | 1 | 0 | 0.7895 | 1 | 0 | -0.029 | 2.0008 | -0.0314 | Scatter of one day | 0.0359 |   |   |   |
| 315 | Choptank Star | 2025-11-07 | 1 | 0 | 0.9539 | 1 | 0 | -0.0521 | 1.9871 | 0.0341 | Degrees of freedom | 229 |   |   |   |
| 317 | Choptank Star | 2025-11-09 | 1 | 0 | 1.0197 | 4 | 1 | 0.0059 | 2.0253 | -0.0103 | Stator saving | 0.0459 |   |   |   |
| 318 | Choptank Star | 2025-11-10 | 1 | 0 | 1.0526 | 1 | 1 | 0.0023 | 2.0129 | 0.0104 | Standard error | 0.0071 |   |   |   |
| 319 | Choptank Star | 2025-11-11 | 1 | 0 | 1.0855 | 1 | 1 | -0.056 | 1.9714 | -0.0074 | Extra power after the anchorage | 0.1052 |   |   |   |
| 324 | Choptank Star | 2025-11-16 | 1 | 0 | 1.25 | 4 | 1 | -0.0754 | 1.9872 | -0.1206 |   |   |   |   |   |
| 325 | Choptank Star | 2025-11-17 | 1 | 0 | 1.2829 | 16 | 1 | 0.0487 | 2.0995 | -0.0056 |   |   |   |   |   |
| 326 | Choptank Star | 2025-11-18 | 1 | 0 | 1.3158 | 9 | 1 | -0.0143 | 2.0192 | 0.0617 | Fit on fuel heat, no torsion meter used | Wind ahead | Beaufort² | Months | Anchorage |
| 331 | Choptank Star | 2025-11-23 | 1 | 0 | 1.4803 | 1 | 0 | -0.0261 | 2.0219 | -0.01 | Coefficient | 0.0192 | 0.0025 | 0.0024 | 0.0902 |
| 333 | Choptank Star | 2025-11-25 | 1 | 0 | 1.5461 | 4 | 0 | -0.0724 | 1.9468 | 0.1374 | Standard error | 0.0049 | 0.0004 | 0.0009 | 0.009 |
| 339 | Choptank Star | 2025-12-01 | 1 | 0 | 1.7434 | 9 | 1 | -0.0251 | 2.0099 | 0.0657 | R² | 0.4973 |   |   |   |
| 340 | Choptank Star | 2025-12-02 | 1 | 0 | 1.7763 | 9 | 1 | -0.0375 | 1.9948 | -0.1163 | Scatter of one day | 0.0374 |   |   |   |
| 343 | Choptank Star | 2025-12-05 | 1 | 0 | 1.875 | 1 | 0 | -0.0486 | 1.9753 | -0.0941 | Degrees of freedom | 229 |   |   |   |
| 355 | Choptank Star | 2025-12-17 | 1 | 0 | 2.2697 | 16 | 1 | 0.0311 | 2.0534 | -0.0677 | Stator saving | 0.0406 |   |   |   |
| 361 | Choptank Star | 2025-12-23 | 1 | 0 | 2.4671 | 9 | 1 | -0.0358 | 2.0017 | 0.0492 | Standard error | 0.0074 |   |   |   |
| 363 | Choptank Star | 2025-12-25 | 1 | 0 | 2.5329 | 4 | 1 | -0.0638 | 1.9758 | -0.0258 | Extra power after the anchorage | 0.0944 |   |   |   |
| 364 | Choptank Star | 2025-12-26 | 1 | 0 | 2.5658 | 16 | 0 | -0.0164 | 2.006 | 0.0352 |   |   |   |   |   |
| 368 | Choptank Star | 2025-12-30 | 1 | 0 | 2.6974 | 9 | 0 | -0.0718 | 1.9485 | -0.0376 |   |   |   |   |   |
| 370 | Choptank Star | 2026-01-01 | 1 | 0 | 2.7632 | 9 | 1 | 0.0345 | 2.0681 | 0.1601 | Fit on power index on GPS speed | Wind ahead | Beaufort² | Months | Anchorage |
| 389 | Choptank Star | 2026-01-20 | 1 | 0 | 3.3882 | 16 | 1 | 0.034 | 2.0913 | 0.0313 | Coefficient | 0.0059 | 0.0009 | 0.0038 | 0.0917 |
| 396 | Choptank Star | 2026-01-27 | 1 | 0 | 3.6184 | 9 | 0 | 0.0035 | 2.0525 | 0.1319 | Standard error | 0.0094 | 0.0008 | 0.0017 | 0.0172 |
| 398 | Choptank Star | 2026-01-29 | 1 | 0 | 3.6842 | 4 | 0 | -0.0515 | 1.9974 | -0.0167 | R² | 0.2113 |   |   |   |
| 399 | Choptank Star | 2026-01-30 | 1 | 0 | 3.7171 | 9 | 0 | -0.0095 | 2.0398 | 0.0468 | Scatter of one day | 0.0716 |   |   |   |
| 400 | Choptank Star | 2026-01-31 | 1 | 0 | 3.75 | 16 | 1 | 0.0044 | 2.0624 | 0.0444 | Degrees of freedom | 229 |   |   |   |
| 401 | Choptank Star | 2026-02-01 | 1 | 0 | 3.7829 | 9 | 0 | -0.0181 | 2.0292 | -0.0788 | Stator saving | 0.0325 |   |   |   |
| 408 | Choptank Star | 2026-02-08 | 1 | 0 | 4.0132 | 16 | 0 | 0.0379 | 2.0722 | 0.0324 | Standard error | 0.0141 |   |   |   |
| 409 | Choptank Star | 2026-02-09 | 1 | 0 | 4.0461 | 9 | 1 | 0.0029 | 2.0408 | -0.0162 | Extra power after the anchorage | 0.0961 |   |   |   |
| 410 | Choptank Star | 2026-02-10 | 1 | 0 | 4.0789 | 9 | 0 | 0.0172 | 2.05 | 0.02 |   |   |   |   |   |
| 415 | Choptank Star | 2026-02-15 | 1 | 0 | 4.2434 | 9 | 0 | -0.0448 | 1.9854 | -0.0475 |   |   |   |   |   |
| 416 | Choptank Star | 2026-02-16 | 1 | 0 | 4.2763 | 1 | 0 | -0.0017 | 2.023 | -0.0329 | Days used | 235 |   |   |   |
| 419 | Choptank Star | 2026-02-19 | 1 | 0 | 4.375 | 4 | 0 | -0.0791 | 1.9652 | 0.0194 | Days in Log\_Data that qualify | 235 |   |   |   |
| 427 | Choptank Star | 2026-02-27 | 1 | 0 | 4.6382 | 16 | 0 | 0.0359 | 2.0553 | 0.1157 | The GPS-speed fit is noisier: one-way passages carry the current. |   |   |   |   |
| 428 | Choptank Star | 2026-02-28 | 1 | 0 | 4.6711 | 9 | 1 | -0.0273 | 1.9941 | 0.0588 |   |   |   |   |   |
| 429 | Choptank Star | 2026-03-01 | 1 | 0 | 4.7039 | 16 | 1 | 0.0341 | 2.0567 | 0.0847 |   |   |   |   |   |
| 430 | Choptank Star | 2026-03-02 | 1 | 0 | 4.7368 | 9 | 1 | -0.043 | 1.9931 | 0.0169 |   |   |   |   |   |
| 431 | Choptank Star | 2026-03-03 | 1 | 0 | 4.7697 | 9 | 1 | -0.048 | 1.9877 | -0.0314 |   |   |   |   |   |
| 459 | Choptank Star | 2026-03-31 | 1 | 1 | 5.6908 | 9 | 0 | 0.0815 | 2.1135 | 0.0336 |   |   |   |   |   |
| 464 | Choptank Star | 2026-04-05 | 1 | 1 | 5.8553 | 9 | 0 | 0.0964 | 2.1328 | 0.1586 |   |   |   |   |   |
| 466 | Choptank Star | 2026-04-07 | 1 | 1 | 5.9211 | 16 | 0 | 0.1117 | 2.1479 | 0.0396 |   |   |   |   |   |
| 467 | Choptank Star | 2026-04-08 | 1 | 1 | 5.9539 | 1 | 0 | 0.0323 | 2.0841 | 0.0562 |   |   |   |   |   |
| 471 | Choptank Star | 2026-04-12 | 1 | 1 | 6.0855 | 1 | 1 | 0.0511 | 2.0772 | 0.0826 |   |   |   |   |   |
| 472 | Choptank Star | 2026-04-13 | 1 | 1 | 6.1184 | 9 | 0 | 0.0832 | 2.1162 | 0.1414 |   |   |   |   |   |
| 473 | Choptank Star | 2026-04-14 | 1 | 1 | 6.1513 | 4 | 1 | 0.0949 | 2.1274 | 0.1031 |   |   |   |   |   |
| 474 | Choptank Star | 2026-04-15 | 1 | 1 | 6.1842 | 4 | 0 | 0.1149 | 2.1553 | 0.1686 |   |   |   |   |   |
| 475 | Choptank Star | 2026-04-16 | 1 | 1 | 6.2171 | 1 | 0 | 0.0954 | 2.1007 | 0.1464 |   |   |   |   |   |
| 481 | Choptank Star | 2026-04-22 | 1 | 1 | 6.4145 | 4 | 0 | 0.0321 | 2.0682 | 0.1462 |   |   |   |   |   |
| 482 | Choptank Star | 2026-04-23 | 1 | 1 | 6.4474 | 16 | 1 | 0.1264 | 2.1524 | 0.1708 |   |   |   |   |   |
| 483 | Choptank Star | 2026-04-24 | 1 | 1 | 6.4803 | 9 | 0 | 0.0732 | 2.0965 | 0.0388 |   |   |   |   |   |
| 485 | Choptank Star | 2026-04-26 | 1 | 1 | 6.5461 | 1 | 0 | 0.0604 | 2.0811 | 0.2472 |   |   |   |   |   |
| 486 | Choptank Star | 2026-04-27 | 1 | 1 | 6.5789 | 9 | 0 | 0.0768 | 2.1006 | 0.1189 |   |   |   |   |   |
| 489 | Choptank Star | 2026-04-30 | 1 | 1 | 6.6776 | 1 | 0 | 0.1088 | 2.1395 | 0.1036 |   |   |   |   |   |
| 490 | Choptank Star | 2026-05-01 | 1 | 1 | 6.7105 | 16 | 1 | 0.1541 | 2.1724 | 0.0581 |   |   |   |   |   |
| 491 | Choptank Star | 2026-05-02 | 1 | 1 | 6.7434 | 9 | 0 | 0.097 | 2.1053 | 0.0377 |   |   |   |   |   |
| 492 | Choptank Star | 2026-05-03 | 1 | 1 | 6.7763 | 16 | 0 | 0.096 | 2.1119 | 0.1976 |   |   |   |   |   |

… (178 more rows and more columns in the original file)

… (5 more sheets in the original file: Log\_Meter\_Fit, Log\_Check, Uncertainty, Pocomoke\_Star, Assumptions)

## For\_Kent\_Narrows\_Tankers/Osprey\_report\_Kent\_Narrows.docx

[Open the file](output/For_Kent_Narrows_Tankers/Osprey_report_Kent_Narrows.docx) · Word document, 337 KB

Prepared for Kent Narrows Tankers by Buzzard Point Propulsion, Inc., Engineering. 14 August 2026

**Osprey saves about 4.6% of shaft power.** Shaft power is what the engine puts into the propeller, and fuel follows it closely. We measured the saving on Choptank Star, a 13,000 dwt tanker, at 13 knots and 15,000 tonnes in calm deep water at 15 °C. The true figure is very likely (95%) between 2.2% and 7.0%.

**The 20% figure is not the stator.** Choptank Star used about 16% less power after her docking in 2025, and her new power meter made that look like 19 to 20%. Most of the gain came from a blasted, freshly painted hull and a polished propeller. Her sister Nanticoke Star had the same dock work without a stator. Comparing the two after docking gives the 4.6%.

**Choptank Star’s stator is still working, as far as the records can show.** Since she lay 27 days at anchor off Kingston in March 2026 she has needed about 10% more power at the same speed. That is twice what losing the stator could cost. The likely cause is fouling, meaning growth on the hull and propeller. A diver can confirm it. The full answer to your question of 4 August is in Part 2.

**For Pocomoke Star, expect about 120 tonnes and \$78,000 a year, and a payback of about 4 years.** At the low end of the range the payback is 8 years, and at the high end 2.6. The ship suits the stator. Part 3 gives the figures.

##### What to do now

- Send a diver down on Choptank Star at her next port. Photograph all four fins, the propeller and the hull.

- If the diver finds growth, clean the hull and polish the propeller. The fouling is costing about 1.2 tonnes of fuel a day at sea.

- Correct the power meter on Choptank Star. It reads 3.8% low. Until then, multiply its power and torque by 1.04.

- Judge Pocomoke Star on 4.6%, not on the before-and-after figure from Choptank Star’s docking.

#### Part 1. The saving and how we got it

##### Result

At 13 knots, 15,000 tonnes, calm deep water and 15 °C, Choptank Star needs 2,836 kW with the stator. Without it she would need 2,973 kW. The saving is 137 kW, or **4.6%, with a 95% range of 2.2 to 7.0%**. At the same power the shaft turns 1.4% slower.

##### Why the before-and-after figure is too high

The docking changed three things at once. Figure 1 separates them.

Figure 1. Choptank Star at 13 knots: what changed between the trials before and after docking

(picture: Bar chart. Power falls from 3,379 kW before docking to 2,836 kW after. Hull and propeller work accounts for 407 kW and the stator for 137 kW. Meter error makes it read 2,726 kW.)

- **The hull.** She had gone 58 months without docking, with weed and barnacles. Dock work took average roughness from 262 to 114 microns and polished the propeller.

- **The meter.** A new torsion meter was fitted on 11 October 2025, four days before trial T2. It was set with a shear modulus (the stiffness of the shaft steel in twist) of 79.2 GPa, worked out from handbook constants. Both original meters use 82.4 GPa. The shaft is the same piece of steel, so the new meter reads 3.8% low. We multiply its torque by 1.040.

- **The engine confirms the meter error.** The dock report says nothing was done that affects fuel rate. Yet fuel heat per kWh shown rose 3.8% (standard error 0.1) with the new meter. A wrong constant alone would give 4.0%.

##### Why we compare sister ships after docking

Nanticoke Star docked two months earlier with the same blasting, paint and polish, and no stator. She gained 7.3%. Subtracting that from Choptank’s 16.1% looks tempting and gives 9.5%. It is wrong, because Nanticoke had been out of dock only 27 months and started far cleaner (181 microns).

After docking the two hulls were alike: 114 and 115 microns, same paint, trials within six days of undocking. So we compare T2 with T4. One difference is left. When new, Choptank needed 1.9% less power than Nanticoke at the same speed, on the same yard meter. We take that out, because it is not the stator.

Table 1. The four trials on one footing

| **Trial, corrected to 15,000 t, calm, deep, 15 °C**       | **Power at 13 kn** | **Scatter of 5 pairs** |
|-----------------------------------------------------------|--------------------|------------------------|
| T1 Choptank Star, 9 Sep 2025, before docking              | 3,379 kW           | 0.6%                   |
| T2 Choptank Star, 15 Oct 2025, after docking, with stator | 2,836 kW           | 0.4%                   |
| T3 Nanticoke Star, 8 Jul 2025, before docking             | 3,267 kW           | 0.4%                   |
| T4 Nanticoke Star, 7 Aug 2025, after docking, no stator   | 3,029 kW           | 0.4%                   |
| **Stator saving = 1 − (2,836 / 3,029) / 0.9815**          | **4.6%**           |                        |

##### From readings to corrected power

The workbook follows every run through these steps. The last column shows what the answer would be if a step were left out. Two of them matter most: the meter and the shallow water.

Table 2. Corrections, and the effect of each on the 4.6%

| **Step**          | **Method**                                                                                 | **Saving if left out** |
|-------------------|--------------------------------------------------------------------------------------------|------------------------|
| Torque to power   | 2πnQ/60, with the meter factor of 1.040 on T2                                              | 8.3%                   |
| Current           | Average of two opposite runs. A fitted tidal curve gives the same answer within 0.1 point  | n/a                    |
| Wind              | Tank report coefficients. True wind averaged over each pair and reduced from 24 m to 10 m  | 4.0%                   |
| Waves             | STAWAVE-1 formula, head seas only, 0.4 to 0.5 m                                            | 4.4%                   |
| Water temperature | Friction line (ITTC 1957), from 22.8–25.6 °C to 15 °C                                      | 4.5%                   |
| Shallow water     | Lackenby’s formula. T4 was run in 32 m and lost 1.2% of speed. The others were deep enough | 8.2%                   |
| Displacement      | Model test curves, trial displacement to 15,000 t                                          | 2.1%                   |
| Speed             | Straight-line fit of power against the model curve, read at 13 knots                       | n/a                    |
| Hulls when new    | Delivery trials of 2015: Choptank 1.9% easier to drive                                     | 6.4%                   |

##### The daily logs agree

As a second witness we fitted 235 days of log data from after the two dockings (18 hours or more at sea, Beaufort 4 or less). The fit allows for wind, months since docking and the Kingston anchorage. It gives a saving of **4.6%** from shaft power and **4.1%** from fuel heat. The fuel figure uses neither torsion meter. Using GPS speed in place of log speed gives 3.3%, with twice the scatter, because GPS speed includes the current.

Figure 2. The four trials (left) and four estimates of the saving (right)

(picture: Left: power against speed for the four corrected trials; Choptank after docking is lowest. Right: estimates of 4.6, 4.6, 4.1 and 3.3 percent with 95 percent ranges, and the combined result of 4.6 percent, range 2.2 to 7.0.)

##### How sure we are

Table 3. Error budget

| **Source of doubt (1 standard deviation, percentage points)** | **Trials**    | **Logs** |
|---------------------------------------------------------------|---------------|----------|
| Scatter of runs or days                                       | 0.27          | 0.71     |
| Current left after averaging                                  | 0.30          |          |
| Shallow water step on T4                                      | 1.00          |          |
| Displacement, 75 t on each trial                              | 0.45          |          |
| Wind, waves and temperature                                   | 0.35          |          |
| Two different torsion meters, after correction                | 0.50          | 0.50     |
| Hull and propeller finish not quite equal                     | 0.30          | 0.30     |
| Speed logs not reading alike                                  |               | 0.80     |
| Difference between the hulls when new                         | 0.80          | 0.80     |
| Each method alone                                             | 1.57          | 1.46     |
| Both together                                                 | 1.21          |          |
| **95% range, both together**                                  | **4.6 ± 2.4** |          |

Most entries rest on our judgment, and the workbook gives a reason for each. From the trials alone the range is ± 3.1 points. The largest doubt is the shallow-water step. A newer formula (Raven, 2016) gives about half the correction, which would put the saving near 6%. We keep the lower figure. One ship has been tested, so this report cannot say how much the saving varies from ship to ship.

##### Assumptions and limits

- The shaft’s shear modulus is 82.4 GPa for every meter. This is the usual figure for forged carbon steel, and the fuel data support it. Our result needs the meters to be alike, not the exact value.

- The 1.9% difference between the two hulls when new still holds ten years later, with fresh paint and polished propellers.

- Wind coefficients refer to wind 10 m above the water. The tank report does not say. The effect on the saving is 0.1 point.

- The percentage saving is the same in service as at 13 knots and 15,000 tonnes.

- The cause of Choptank Star’s extra power is inferred from the logs. Nobody has yet inspected her under water.

- Some bunker notes disagree with the daily log on port and date. We used only fuel grade and heat value from them.

- Ship data for Pocomoke Star are from your questionnaire and not checked on board.

#### Part 2. Is the stator on Choptank Star still working?

This part answers Mr. Wells’s question of 4 August 2026. It can be read on its own.

**Short answer.** The records point to a stator that is still there and still working. Choptank Star has needed about 10% more power since she lay at anchor off Kingston for 27 days in March 2026. Growth on the hull and propeller is the likely cause. It has hidden the stator’s saving. Only a diver can confirm both points, and we recommend sending one.

##### What happened

Figure 3. Power needed at the same speed and load, both ships, by month

(picture: Line chart of monthly power index. Choptank falls below Nanticoke after her October 2025 docking and jumps above her after the March 2026 anchorage at Kingston.)

- **Until 3 March 2026** Choptank Star needed about 7% less power than Nanticoke Star. The stator gave 4.6 points of that. The rest is mostly that Choptank has always been the slightly easier ship to drive.

- **From 4 to 30 March** she lay at Kingston outer anchorage in water of about 28 °C. Self-polishing paint needs the ship to move. Left still in warm water, it fouls.

- **From her first full day back at sea** she needed more power, and it has stayed that way. Nanticoke had no such stay and shows no such step.

##### Why the two ships look level

The June and July figures are right as read from the logs, and we get the same ones. But the two ships’ numbers are not on the same footing.

Table 4. June and July on the same footing

| **June and July 2026**                         | **Choptank Star** | **Nanticoke Star** | **What it means**                                                 |
|------------------------------------------------|-------------------|--------------------|-------------------------------------------------------------------|
| Shaft power as shown                           | 2,822 kW          | 2,804 kW           | Level                                                             |
| True shaft power                               | 2,935 kW          | 2,804 kW           | Choptank’s new meter reads 3.8% low                               |
| Fuel, tonnes a day                             | 12.4              | 12.4               | Level                                                             |
| Heat in each tonne, MJ/kg                      | 42.8              | 41.5               | Choptank burns gas oil, with 3% more heat per tonne               |
| Power at equal speed and load (model test = 1) | 1.099             | 1.058              | Choptank needs 3.9% more. Without the stator it would be about 9% |

So Choptank is doing slightly worse than the logs suggest, not better. The meter and the fuel both flatter her. The fouling has cost her more than the stator saves.

##### Has it stopped working, come loose, or never worked?

- **Lost or loose? The size does not fit.** If all four fins had gone, power would rise by at most 5%. It rose about 10%.

- **The shaft speed does not fit.** Losing the stator would let the shaft turn 1.4% faster at the same power. Since Kingston it turns 1.3% slower. That is what a fouled hull and propeller do.

- **The timing does not fit.** The change came while the ship was at anchor, not under way. The crew report no vibration and no noise. The welds passed inspection in October 2025.

- **Never what the trial said?** The stator never gave the whole drop seen at the docking. About 16% was the docking as a whole, and 4.6% was the stator. Anyone who quoted the larger figure for the stator was wrong.

##### What to do

1.  **Inspect.** Send a diver at the next port. Photograph the four fins, the propeller and the hull.

2.  **Clean.** If there is growth, clean the hull gently, as the paint maker allows, and polish the propeller. The extra power costs about 1.2 tonnes a day at sea, and about 80 tonnes from 31 March to 31 July.

3.  **Reset the meter** on Choptank Star to 1.1629 kNm per microstrain, the constant on the 2021 sheet. Until then, multiply its torque and power by 1.04.

4.  **Compare on heat, not tonnes,** while the two ships burn different fuels: tonnes times the heat value on the bunker note.

**How to prove us wrong.** After cleaning and the meter reset, Choptank should again need about 5 to 7% less power than Nanticoke at equal speed and load. Two or three voyages will show it. If she stays level after cleaning, with the fins in place, the stator is not doing what we say and we would want to know.

#### Part 3. Pocomoke Star

**She suits the stator.** Pocomoke Star is hull 2213, sister of the ship we tested, with the same stern casting, one fixed-pitch propeller and a direct-drive engine. Nothing else that saves energy is fitted. We expect **about 120 tonnes and \$78,000 a year, and a payback of about 4 years**.

Table 5. Saving and payback

|                             | **Low end, 2.2%** | **Best estimate, 4.6%** | **High end, 7.0%** |
|-----------------------------|-------------------|-------------------------|--------------------|
| Fuel saved, tonnes a year   | 57                | 119                     | 182                |
| Fuel saved, \$ a year       | \$37,000          | \$78,000                | \$119,000          |
| Payback on \$312,000, years | 8.4               | 4.0                     | 2.6                |

**Basis.** Figures we hold for your ship: 2,780 kW average service power, 214 sea days a year, 182 g/kWh on VLSFO, \$655 a tonne. Main engine at sea only, 2,599 tonnes a year. Simple payback with no interest. No off-hire, because the stator goes on during a planned docking (November 2026).

**Engine margin.** The stator makes the shaft turn 1.4% slower at the same power. At the check of 14 January 2024 Pocomoke Star ran 6.1% above the engine’s rated curve. With the stator that becomes 4.6%, which leaves room for weather and fouling. As a guide we look for at least 4% on a clean ship.

##### Conditions

- Take a fresh power and rpm check before docking, to confirm the 2024 figures. Send us the torsion meter set-up sheet with it, so we can check the shaft constant.

- Weld inspection and class approval for this hull, as was done for Choptank Star.

- Do not disturb the torsion meter in dock. If it must come off, refit it with the constant it had before.

- Treat the stator as part of the propeller. Clean and inspect it at the same times.

- Expect more from the docking itself than from the stator. On Choptank Star the hull and propeller work gave about three times the power the stator did. That gain is not ours to claim.

- Avoid long stays at anchor in warm water after docking, or inspect and clean after one.

## Osprey\_calculations.xlsx

[Open the file](output/Osprey_calculations.xlsx) · Excel workbook, 519 KB

**Sheet: Summary**

| Osprey stator: results and how the workbook runs |   |   |   |
|---|---|---|---|
| Result | Value | Unit | Where it comes from |
| Stator saving at 13 kn, 15,000 t, deep water, 15 °C, still air | 0.046 | of shaft power | Trial\_Result, step 3 |
| 95% range, low | 0.0218 |   | Uncertainty |
| 95% range, high | 0.0701 |   | Uncertainty |
| Power saved on Choptank Star at those conditions | 136.62 | kW | Trial\_Result, step 3 |
| Second estimate: daily logs, shaft power | 0.0459 |   | Log\_Power\_Fit |
| Third estimate: daily logs, fuel heat | 0.0406 |   | Log\_Power\_Fit. Uses no torsion meter |
| New meter on Choptank reads low by | 0.0385 |   | Torsion\_Meter |
| Extra power on Choptank since the Kingston anchorage | 0.1052 |   | Log\_Power\_Fit |
| Drop in rpm at the same power with the stator | 0.0137 |   | Trial\_Result, step 3 |
| Pocomoke Star: fuel saved | 119.434 | t per year | Prospects |
| Pocomoke Star: fuel saved | 78229 | \$ per year | Prospects |
| Pocomoke Star: payback | 3.9883 | years | Prospects |
| Sheet |   |   | What is on it |
| Inputs |   |   | Ship data, constants, assumptions and the switches that turn each correction on or off |
| Model\_Curve |   |   | Model-test power used as the yardstick |
| Torsion\_Meter |   |   | The meter constant error and the engine check on it |
| Trial\_Setup |   |   | Drafts, displacement, temperature for T1 to T4 |
| Trial\_Runs |   |   | All 40 runs: readings, then wind, wave and temperature corrections |
| Trial\_Pairs |   |   | 20 pairs: current, shallow water, displacement |
| Trial\_Result |   |   | The answer, and what the 20% before-and-after figure is made of |
| Switch\_Tests |   |   | Saved results with each correction off |
| Bunkers |   |   | Heat content of the fuel |
| Log\_Data |   |   | 1,154 daily log lines with calculated columns |
| Log\_Power\_Fit |   |   | Stator and anchorage effects from the logs |
| Log\_Meter\_Fit |   |   | Engine check on the meter |
| Log\_Check |   |   | Monthly index, June and July 2026, tonnes before and after docking |
| Uncertainty |   |   | Error budget |
| Prospects |   |   | Six ships |
| Exhibit\_C |   |   | Refund risk against the guaranteed figure |
| Assumptions |   |   | What we assumed and data oddities |
| Trial path: Trial\_Runs → Trial\_Pairs → Trial\_Result. Blue = input. Black = formula. Yellow = key result. Choptank = hull 2211, Nanticoke = hull 2212. |   |   |   |

**Sheet: Inputs**

| Inputs: ship, constants and correction switches |   |   |   |
|---|---|---|---|
| Blue = typed in from a source document or an assumption. Black = formula. Yellow = key result. |   |   |   |
| Item | Value | Unit | Source or reason |
| Length between perpendiculars | 122 | m | Hull 2211 class extracts, section 1 |
| Beam | 20.4 | m | same |
| Midship section coefficient | 0.986 |   | same |
| Waterline, stem to 95% of full beam | 24 | m | same. Used in the wave correction |
| Frontal area above water | 348 | m² | same |
| Propulsive efficiency, shaft to effective | 0.69 |   | same, at 13 kn. Held constant |
| Wetted surface, design | 3620 | m² | same |
| Wetted surface, ballast | 2890 | m² | same |
| Displacement, design | 16850 | t | same |
| Displacement, ballast | 11700 | t | same |
| Reference speed | 13 | kn | Set by W. Carpenter, 10 August 2026 |
| Reference displacement | 15000 | t | same |
| Reference water temperature | 15 | °C | same |
| Sea water density at 15 °C | 1026 | kg/m³ | Standard sea water, 3.5% salinity |
| Salinity | 0.0352 | kg/kg | Standard sea water. Used for viscosity |
| Anemometer height | 24 | m | Trial book, Notes sheet |
| Reference height of the wind coefficients | 10 | m | ASSUMED. The tank report does not say. 10 m is the usual convention |
| Wind profile exponent | 0.1429 |   | Usual value over open sea |
| Knots to m/s | 0.5144 | m/s |   |
| Gravity | 9.81 | m/s² |   |
| Shear modulus used by the original meters | 82.4 | GPa | Sheets TM-2211-01 and TM-2212-01. Usual value for a forged carbon steel shaft |
| Young's modulus on the new sheet | 206 | GPa | Sheet TM-2211-02 |
| Poisson's ratio on the new sheet | 0.3 |   | Sheet TM-2211-02 |
| Shaft diameter | 330 | mm | All three sheets |
| Correction switches: 1 = on, 0 = off | Value |   | What it does |
| Torsion meter, Choptank after docking | 1 |   | Puts the new meter on the same shear modulus as the other two |
| Wind | 1 |   | Relative wind to still air, averaged over each pair |
| Wind height, 24 m to 10 m | 1 |   | Reduces the measured true wind to 10 m |
| Waves | 1 |   | Adds the resistance of head waves (STAWAVE-1 formula) |
| Water temperature and density | 1 |   | Friction at the trial temperature to 15 °C |
| Shallow water | 1 |   | Lackenby speed loss. Only T4 is shallow enough to matter |
| Displacement | 1 |   | Model test curves, trial displacement to 15,000 t |
| Wind force coefficient: angle off the bow, ° | Cx |   | Positive retards the ship. Hull 2211 class extracts, section 3 |
| 0 | 0.82 |   |   |
| 15 | 0.86 |   |   |
| 30 | 0.84 |   |   |
| 45 | 0.7 |   |   |
| 60 | 0.46 |   |   |
| 75 | 0.2 |   |   |
| 90 | 0.02 |   |   |
| 105 | -0.16 |   |   |
| 120 | -0.38 |   |   |
| 135 | -0.56 |   |   |
| 150 | -0.68 |   |   |
| 165 | -0.74 |   |   |
| 180 | -0.72 |   |   |

**Sheet: Model\_Curve**

| Calm-water shaft power from model tests, HT-1408 |   |   |   |   |   |
|---|---|---|---|---|---|
| Deep water, 15 °C, clean hull, still air. Column D interpolates on displacement. Between speeds the workbook interpolates in a straight line. |   |   |   |   |   |
| Speed, kn | Design, 16,850 t, kW | Ballast, 11,700 t, kW | At reference displacement, kW |   |   |
| 10 | 1338 | 1075 | 1243.52 | Model power at reference speed and displacement, kW | 2886.63 |
| 10.25 | 1443 | 1158 | 1340.62 |   |   |
| 10.5 | 1554 | 1245 | 1443 |   |   |
| 10.75 | 1672 | 1338 | 1552.02 |   |   |
| 11 | 1798 | 1437 | 1668.32 |   |   |
| 11.25 | 1931 | 1542 | 1791.26 |   |   |
| 11.5 | 2073 | 1653 | 1922.13 |   |   |
| 11.75 | 2224 | 1770 | 2060.91 |   |   |
| 12 | 2384 | 1894 | 2207.98 |   |   |
| 12.25 | 2553 | 2026 | 2363.69 |   |   |
| 12.5 | 2732 | 2164 | 2527.96 |   |   |
| 12.75 | 2922 | 2311 | 2702.51 |   |   |
| 13 | 3123 | 2465 | 2886.63 |   |   |
| 13.25 | 3335 | 2628 | 3081.03 |   |   |
| 13.5 | 3560 | 2800 | 3286.99 |   |   |
| 13.75 | 3797 | 2981 | 3503.87 |   |   |
| 14 | 4048 | 3171 | 3732.96 |   |   |
| 14.25 | 4312 | 3372 | 3974.33 |   |   |
| 14.5 | 4590 | 3583 | 4228.26 |   |   |
| 14.75 | 4884 | 3805 | 4496.4 |   |   |
| 15 | 5193 | 4037 | 4777.74 |   |   |

**Sheet: Torsion\_Meter**

| Why the new meter on Choptank Star reads low |   |   |   |   |
|---|---|---|---|---|
| The shaft, the gauges and the gauge factor are the same on all three sheets. Only the elastic constants differ. |   |   |   |   |
| Item | TM-2211-01 Choptank 2021 | TM-2212-01 Nanticoke 2021 | TM-2211-02 Choptank Oct 2025 | Note |
| Shear modulus G, GPa | 82.4 | 82.4 | 79.2308 | New sheet: G = E / (2(1+ν)) |
| Section modulus in torsion, πd³/16, m³ | 0.0071 | 0.0071 | 0.0071 |   |
| Computed sensitivity, kNm per microstrain | 1.1629 | 1.1629 | 1.1181 | T = 2ε · G · πd³/16 |
| Sensitivity printed on the sheet | 1.1629 | 1.1629 | 1.1181 |   |
| Difference | -0 | -0 | 0 |   |
| Factor that puts the new meter on the old basis |   |   | 1.04 | Same steel shaft, so G cannot have changed in dock |
| New meter reads low by |   |   | 0.0385 |   |
| Independent check from the engine (Log\_Meter\_Fit) |   |   |   |   |
| Rise in fuel energy per kWh shown, after the new meter |   |   | 0.0384 | Engine fuel rate was left as found in dock, so this rise is a meter error |
| Standard error |   |   | 0.0014 |   |
| Rise expected if only the modulus changed |   |   | 0.04 |   |
| Left over after the correction |   |   | -0.0016 |   |
| The shunt check passed (200 microstrain reads 223.6 kNm) because it tests the arithmetic with the same wrong constant. It does not test the constant. |   |   |   |   |
| Meter zero before and after each trial was within 0.2 kNm, about 0.1% of torque. No correction made. |   |   |   |   |

**Sheet: Trial\_Setup**

| Trial conditions and per-trial factors |   |   |   |   |   |
|---|---|---|---|---|---|
| From R. Hoffman's trial book, rev C, 22 October 2025. |   |   |   |   |   |
| Item | T1 | T2 | T3 | T4 | Note |
| Ship | Choptank Star | Choptank Star | Nanticoke Star | Nanticoke Star |   |
| State | before docking | after docking, with stator | before docking | after docking, no stator |   |
| Date | 2025-09-09 | 2025-10-15 | 2025-07-08 | 2025-08-07 |   |
| Draft forward, m | 7.42 | 7.6 | 7.35 | 7.28 |   |
| Draft aft, m | 7.68 | 7.8 | 7.69 | 7.62 |   |
| Displacement, t | 14950 | 15310 | 14880 | 14720 |   |
| Sea temperature, °C | 25.6 | 22.8 | 24.9 | 24.6 |   |
| Sea water density, kg/m³ | 1025 | 1025 | 1025 | 1025 |   |
| Mean draft, m | 7.55 | 7.7 | 7.52 | 7.45 |   |
| Meter factor | 1 | 1.04 | 1 | 1 | From Torsion\_Meter |
| Air density, kg/m³ | 1.1815 | 1.1927 | 1.1843 | 1.1855 | Air taken at sea temperature |
| Sea water viscosity, 10⁻⁶ m²/s | 0.9234 | 0.9837 | 0.9379 | 0.9442 | Standard sea water formula |
| Wetted surface, m² | 3350.68 | 3401.71 | 3340.76 | 3318.08 | Interpolated on displacement |
| Midship section area, m² | 151.864 | 154.881 | 151.26 | 149.852 | Beam × draft × midship coefficient |
| Viscosity at reference temperature, 10⁻⁶ m²/s | 1.1894 |   |   |   |   |

**Sheet: Trial\_Runs**

| Every run, from reading to corrected power |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to O are Ryan Hoffman's readings. Columns P onward are formulas. Resistance terms: + means the trial ship had more drag than at reference conditions. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trial | Run | Power setting | Pair | Heading, ° | Speed over ground, kn | Log speed, kn | Shaft rpm | Torque, kNm | Power shown, kW | Rel. wind, m/s | Rel. wind angle, ° | Depth, m | Wave height, m | Waves from | 2πnQ/60, kW |
| T1 | 1 | 50% | T1-1 | 20 | 11.74 | 11.8 | 141 | 150.4 | 2221 | 1.4 | -16 | 89.2 | 0.5 | astern | 2220.73 |
| T1 | 2 | 50% | T1-1 | 200 | 11 | 11.3 | 141.6 | 150.4 | 2230 | 10.8 | 12 | 87.6 | 0.5 | ahead | 2230.18 |
| T1 | 3 | 65% | T1-2 | 20 | 12.81 | 12.6 | 153.7 | 177.9 | 2863 | 2.3 | -44 | 86.6 | 0.5 | astern | 2863.38 |
| T1 | 4 | 65% | T1-2 | 201 | 11.89 | 12.2 | 153.7 | 176.2 | 2836 | 10.8 | 9 | 88.6 | 0.5 | ahead | 2836.01 |
| T1 | 5 | 75% | T1-3 | 20 | 13.33 | 13.2 | 160.8 | 194.8 | 3280 | 1 | 12 | 87.2 | 0.5 | astern | 3280.22 |
| T1 | 6 | 75% | T1-3 | 200 | 12.47 | 12.8 | 160.8 | 196.7 | 3312 | 11.1 | 1 | 90.5 | 0.5 | ahead | 3312.22 |
| T1 | 7 | 75% | T1-4 | 20 | 13.31 | 13.2 | 161.4 | 198.7 | 3358 | 1.9 | -30 | 93.1 | 0.5 | astern | 3358.38 |
| T1 | 8 | 75% | T1-4 | 199 | 12.55 | 12.9 | 161.1 | 196.2 | 3310 | 11.3 | 6 | 93.4 | 0.5 | ahead | 3309.96 |
| T1 | 9 | 87% | T1-5 | 21 | 13.73 | 13.7 | 169.2 | 218.5 | 3872 | 2 | -16 | 87.9 | 0.5 | astern | 3871.51 |
| T1 | 10 | 87% | T1-5 | 200 | 13.37 | 13.5 | 169.1 | 217.8 | 3857 | 11.4 | 7 | 96 | 0.5 | ahead | 3856.83 |
| T2 | 1 | 50% | T2-1 | 14 | 11.97 | 12 | 142.1 | 144.5 | 2150 | 11.3 | -16 | 140.3 | 0.5 | ahead | 2150.26 |
| T2 | 2 | 50% | T2-1 | 196 | 11.94 | 12.1 | 141.9 | 142.8 | 2122 | 3.9 | 72 | 147.6 | 0.5 | astern | 2121.97 |
| T2 | 3 | 65% | T2-2 | 15 | 13.03 | 12.9 | 154.4 | 172.9 | 2796 | 12.7 | -12 | 154.4 | 0.5 | ahead | 2795.57 |
| T2 | 4 | 65% | T2-2 | 195 | 12.85 | 13.3 | 154.7 | 170 | 2754 | 4.3 | 65 | 146.6 | 0.5 | astern | 2754.02 |
| T2 | 5 | 75% | T2-3 | 16 | 13.68 | 13.5 | 162.2 | 189 | 3210 | 11.8 | -17 | 142.3 | 0.5 | ahead | 3210.27 |
| T2 | 6 | 75% | T2-3 | 195 | 13.43 | 13.8 | 162.2 | 187.2 | 3180 | 3.3 | 66 | 146.6 | 0.5 | astern | 3179.69 |
| T2 | 7 | 75% | T2-4 | 16 | 13.6 | 13.5 | 161.9 | 187.7 | 3182 | 12.1 | -20 | 140.2 | 0.5 | ahead | 3182.29 |
| T2 | 8 | 75% | T2-4 | 195 | 13.56 | 13.9 | 162.8 | 190.1 | 3241 | 4 | 52 | 141.4 | 0.5 | astern | 3240.9 |
| T2 | 9 | 87% | T2-5 | 15 | 14.08 | 14.2 | 170.9 | 206.8 | 3701 | 12 | -17 | 141.4 | 0.5 | ahead | 3701.02 |
| T2 | 10 | 87% | T2-5 | 196 | 14.25 | 14.3 | 170.2 | 208.2 | 3711 | 5.4 | 49 | 153 | 0.5 | astern | 3710.81 |
| T3 | 1 | 50% | T3-1 | 20 | 11.87 | 11.8 | 142.6 | 149 | 2225 | 2.4 | -47 | 72.8 | 0.4 | astern | 2225.02 |
| T3 | 2 | 50% | T3-1 | 200 | 11.2 | 11.5 | 141.5 | 150 | 2223 | 10.2 | 5 | 77.9 | 0.4 | ahead | 2222.68 |
| T3 | 3 | 65% | T3-2 | 19 | 12.92 | 12.9 | 155.2 | 179.2 | 2912 | 3 | -28 | 75.2 | 0.4 | astern | 2912.45 |
| T3 | 4 | 65% | T3-2 | 200 | 12.16 | 12.5 | 155.7 | 177.2 | 2889 | 10.6 | 3 | 71.8 | 0.4 | ahead | 2889.22 |
| T3 | 5 | 75% | T3-3 | 21 | 13.48 | 13.1 | 162.9 | 196 | 3344 | 2.3 | -26 | 72.7 | 0.4 | astern | 3343.53 |
| T3 | 6 | 75% | T3-3 | 200 | 12.71 | 13.1 | 162.8 | 194.9 | 3323 | 10.9 | 7 | 76.2 | 0.4 | ahead | 3322.73 |
| T3 | 7 | 75% | T3-4 | 20 | 13.39 | 13.3 | 162.1 | 193.7 | 3288 | 2.4 | -19 | 76.5 | 0.4 | astern | 3288.07 |
| T3 | 8 | 75% | T3-4 | 201 | 12.78 | 12.9 | 162.9 | 195.2 | 3330 | 11.6 | 7 | 71.9 | 0.4 | ahead | 3329.89 |
| T3 | 9 | 87% | T3-5 | 20 | 13.87 | 13.8 | 171.1 | 214.7 | 3847 | 3.4 | -29 | 74.7 | 0.4 | astern | 3846.9 |
| T3 | 10 | 87% | T3-5 | 201 | 13.49 | 13.5 | 170.4 | 214.8 | 3833 | 11.7 | 10 | 74.2 | 0.4 | ahead | 3832.94 |
| T4 | 1 | 50% | T4-1 | 10 | 12.07 | 12.1 | 143.7 | 148.8 | 2239 | 1.3 | -24 | 32.1 | 0.4 | astern | 2239.18 |
| T4 | 2 | 50% | T4-1 | 190 | 11.28 | 11.6 | 143.6 | 147.4 | 2217 | 11.3 | 4 | 31.5 | 0.4 | ahead | 2216.57 |
| T4 | 3 | 65% | T4-2 | 11 | 13.19 | 13.1 | 157.2 | 176.5 | 2906 | 1.7 | 19 | 32.6 | 0.4 | astern | 2905.53 |
| T4 | 4 | 65% | T4-2 | 190 | 12.22 | 12.7 | 156.2 | 175.1 | 2864 | 11.2 | -3 | 32.7 | 0.4 | ahead | 2864.15 |
| T4 | 5 | 75% | T4-3 | 10 | 13.71 | 13.4 | 163.7 | 192.2 | 3295 | 2 | 14 | 32 | 0.4 | astern | 3294.81 |
| T4 | 6 | 75% | T4-3 | 192 | 12.83 | 13.2 | 164.6 | 193.9 | 3342 | 11.3 | 2 | 32.4 | 0.4 | ahead | 3342.23 |
| T4 | 7 | 75% | T4-4 | 10 | 13.61 | 13.6 | 164.1 | 192.4 | 3306 | 2.3 | -16 | 31.4 | 0.4 | astern | 3306.3 |
| T4 | 8 | 75% | T4-4 | 190 | 12.93 | 13.4 | 164.4 | 192.4 | 3312 | 11.2 | 2 | 32 | 0.4 | ahead | 3312.34 |
| T4 | 9 | 87% | T4-5 | 10 | 14.09 | 14.1 | 172.9 | 214.3 | 3880 | 3.3 | 4 | 32.8 | 0.4 | astern | 3880.13 |
| T4 | 10 | 87% | T4-5 | 191 | 13.68 | 13.8 | 172.5 | 213.4 | 3855 | 12.1 | 0 | 31.2 | 0.4 | ahead | 3854.89 |

… (more columns in the original file)

**Sheet: Trial\_Pairs**

| Pairs: current removed, then shallow water and displacement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Averaging two opposite runs removes the current. The index is power divided by the model-test power at the same speed and 15,000 t. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pair | Trial | Mean speed, kn | Mean corrected power, kW | Mean rpm | Mean depth, m | Section area / depth² | Speed loss, shallow water | Deep-water speed, kn | Model power at trial displacement, kW | Model power at 15,000 t, kW | Power at 15,000 t, kW | Index | Index with meter as read | Log less GPS speed, kn | rpm at 3,000 kW |
| T1-1 | T1 | 11.37 | 2214.1 | 141.3 | 88.4 | 0.0194 | 0 | 11.37 | 1850.16 | 1854.08 | 2218.79 | 1.1967 | 1.1967 | 0.18 | 156.09 |
| T1-2 | T1 | 12.35 | 2841.59 | 153.7 | 87.6 | 0.0198 | 0 | 12.35 | 2424.12 | 2429.4 | 2847.78 | 1.1722 | 1.1722 | 0.05 | 156.356 |
| T1-3 | T1 | 12.9 | 3290.09 | 160.8 | 88.85 | 0.0192 | 0 | 12.9 | 2806.78 | 2812.98 | 3297.36 | 1.1722 | 1.1722 | 0.1 | 155.831 |
| T1-4 | T1 | 12.93 | 3328.32 | 161.25 | 93.25 | 0.0175 | 0 | 12.93 | 2828.82 | 2835.08 | 3335.69 | 1.1766 | 1.1766 | 0.12 | 155.672 |
| T1-5 | T1 | 13.55 | 3863.07 | 169.15 | 91.95 | 0.018 | 0 | 13.55 | 3322.88 | 3330.37 | 3871.78 | 1.1626 | 1.1626 | 0.05 | 155.463 |
| T2-1 | T2 | 11.955 | 2190.69 | 142 | 143.95 | 0.0075 | 0 | 11.955 | 2210.61 | 2181.51 | 2161.85 | 0.991 | 0.9523 | 0.095 | 156.955 |
| T2-2 | T2 | 12.94 | 2851.38 | 154.55 | 150.5 | 0.0068 | 0 | 12.94 | 2881.37 | 2842.44 | 2812.86 | 0.9896 | 0.9511 | 0.16 | 156.562 |
| T2-3 | T2 | 13.555 | 3293.79 | 162.2 | 144.45 | 0.0074 | 0 | 13.555 | 3381.19 | 3334.7 | 3248.51 | 0.9742 | 0.9364 | 0.095 | 156.768 |
| T2-4 | T2 | 13.58 | 3314.8 | 162.35 | 140.8 | 0.0078 | 0 | 13.58 | 3403.22 | 3356.39 | 3269.19 | 0.974 | 0.9363 | 0.12 | 156.642 |
| T2-5 | T2 | 14.165 | 3833.3 | 170.55 | 147.2 | 0.0071 | 0 | 14.165 | 3947.56 | 3892.26 | 3779.6 | 0.9711 | 0.9335 | 0.085 | 156.885 |
| T3-1 | T3 | 11.535 | 2219.09 | 142.05 | 75.35 | 0.0266 | 0 | 11.535 | 1931.66 | 1941.56 | 2230.46 | 1.1488 | 1.1488 | 0.115 | 156.957 |
| T3-2 | T3 | 12.54 | 2904.61 | 155.45 | 73.5 | 0.028 | 0 | 12.54 | 2542.49 | 2555.89 | 2919.91 | 1.1424 | 1.1424 | 0.16 | 157.202 |
| T3-3 | T3 | 13.095 | 3335.18 | 162.85 | 74.45 | 0.0273 | 0 | 13.095 | 2944.74 | 2960.5 | 3353.04 | 1.1326 | 1.1326 | 0.005 | 157.233 |
| T3-4 | T3 | 13.085 | 3308.16 | 162.5 | 74.2 | 0.0275 | 0 | 13.085 | 2937.01 | 2952.73 | 3325.86 | 1.1264 | 1.1264 | 0.015 | 157.276 |
| T3-5 | T3 | 13.68 | 3842.25 | 170.75 | 74.45 | 0.0273 | 0 | 13.68 | 3424.5 | 3443.15 | 3863.18 | 1.122 | 1.122 | -0.03 | 157.263 |
| T4-1 | T4 | 11.675 | 2216.74 | 143.65 | 31.8 | 0.1482 | 0.0122 | 11.8174 | 2075.34 | 2100.55 | 2243.67 | 1.0681 | 1.0681 | 0.175 | 158.629 |
| T4-2 | T4 | 12.705 | 2881.01 | 156.7 | 32.65 | 0.1406 | 0.0112 | 12.8479 | 2740.41 | 2774.63 | 2916.99 | 1.0513 | 1.0513 | 0.195 | 158.758 |
| T4-3 | T4 | 13.27 | 3320.26 | 164.15 | 32.2 | 0.1445 | 0.0117 | 13.4258 | 3185.41 | 3225.87 | 3362.44 | 1.0423 | 1.0423 | 0.03 | 158.72 |
| T4-4 | T4 | 13.27 | 3311.93 | 164.25 | 31.7 | 0.1491 | 0.0123 | 13.4334 | 3191.56 | 3232.11 | 3354.01 | 1.0377 | 1.0377 | 0.23 | 158.964 |
| T4-5 | T4 | 13.885 | 3875.87 | 172.7 | 32 | 0.1463 | 0.012 | 14.0512 | 3734.01 | 3782.4 | 3926.09 | 1.038 | 1.038 | 0.065 | 158.68 |

… (more columns in the original file)

**Sheet: Trial\_Result**

| From four trials to the stator saving |   |   |   |   |   |
|---|---|---|---|---|---|
| Step 1. Each trial at 13 kn and 15,000 t | T1 | T2 | T3 | T4 | Note |
| Ship | Choptank Star | Choptank Star | Nanticoke Star | Nanticoke Star |   |
| Index at 13 kn (straight-line fit to 5 pairs) | 1.1706 | 0.9824 | 1.1317 | 1.0492 |   |
| Slope of index, per kn | -0.0143 | -0.0104 | -0.013 | -0.0146 |   |
| Scatter about the line | 0.0055 | 0.0045 | 0.0041 | 0.004 |   |
| Standard error at 13 kn | 0.0028 | 0.0021 | 0.0019 | 0.0018 |   |
| Shaft power at reference conditions, kW | 3379.15 | 2835.94 | 3266.68 | 3028.6 |   |
| Same with the meter as read, kW | 3379.15 | 2725.71 | 3266.68 | 3028.6 |   |
| rpm at 3,000 kW | 155.883 | 156.763 | 157.186 | 158.75 |   |
| Mean index of 5 pairs, meter as read | 1.1761 | 0.9419 | 1.1344 | 1.0475 |   |
| Step 2. How the two hulls compared when new | Speed, kn | Power, kW | rpm | Index at 11,700 t | Delivery trials, yard meter, corrected by the yard |
| Choptank Star, 12 March 2015 | 12.64 | 2200 | 144.1 | 0.9794 |   |
| Choptank Star, 12 March 2015 | 13.66 | 2861 | 157.5 | 0.9812 |   |
| Choptank Star, 12 March 2015 | 14.54 | 3546 | 169.1 | 0.98 |   |
| Choptank Star, 12 March 2015 | 15.29 | 4243 | 179.3 | 0.9825 | The table stops at 15 kn. Points above it run on as a power law |
| Nanticoke Star, 27 August 2015 | 12.6 | 2220 | 144.4 | 0.9987 |   |
| Nanticoke Star, 27 August 2015 | 13.64 | 2899 | 158.1 | 0.9992 |   |
| Nanticoke Star, 27 August 2015 | 14.47 | 3556 | 168.8 | 0.9995 |   |
| Nanticoke Star, 27 August 2015 | 15.15 | 4179 | 178.3 | 0.9995 |   |
| Pocomoke Star, 4 April 2016 | 12.51 | 2160 | 143.4 | 0.9954 |   |
| Pocomoke Star, 4 April 2016 | 13.61 | 2866 | 157.1 | 0.9953 |   |
| Pocomoke Star, 4 April 2016 | 14.55 | 3598 | 169.6 | 0.9919 |   |
| Pocomoke Star, 4 April 2016 | 15.27 | 4279 | 179.7 | 0.9954 |   |
| Choptank / Nanticoke, power at the same speed |   |   |   | 0.9815 | Choptank was built the slightly easier ship. Not the stator, so it is taken out |
| Pocomoke / Nanticoke, power at the same speed |   |   |   | 0.9953 | For the sister-ship test of Pocomoke Star |
| Choptank / Nanticoke, rpm at the same power |   |   |   | 1.0012 |   |
| Step 3. The stator saving | Result |   |   |   | Formula |
| Saving from the stator, sister ships after docking (T2 against T4) | 0.046 |   |   |   | 1 − (T2 / T4) / (Choptank / Nanticoke when new) |
| Power without the stator at reference conditions, Choptank Star, kW | 2972.56 |   |   |   |   |
| Power saved by the stator, kW | 136.62 |   |   |   |   |
| Drop in rpm at the same power due to the stator | 0.0137 |   |   |   | Used for the engine margin check |
| Step 4. Where the 20% before-and-after figure goes: Choptank at 13 kn | kW | Share of T1 |   |   | What it is |
| Before docking, T1 | 3379.15 |   |   |   |   |
| Apparent saving, meter as read | 653.438 | 0.1934 |   |   | 19 to 20%, depending on how the line is drawn |
| of which meter error | 110.23 | 0.0326 |   |   | New meter reads low |
| of which blasting, new paint and propeller polish | 406.589 | 0.1203 |   |   | 58 months of fouling and roughness removed |
| of which stator | 136.62 | 0.0404 |   |   | As a share of the fouled T1 power. Against a clean ship it is the saving in step 3 |
| True total gain from the docking, all causes | 543.209 | 0.1608 |   |   |   |
| Apparent saving from averages rather than the fitted line |   | 0.1991 |   |   | Reproduces 20% |
| Step 5. Why we do not just compare the two before-and-after gains | Result |   |   |   | Note |
| Choptank gain, T1 to T2, stator and docking | 0.1608 |   |   |   |   |
| Nanticoke gain, T3 to T4, docking only | 0.0729 |   |   |   | Last docked 27 months before; Choptank 58 months |
| Difference of the two, as a ratio | 0.0948 |   |   |   | Too high. It counts the extra fouling on Choptank as stator saving |
| Docking gain on Choptank without the stator | 0.1203 |   |   |   |   |
| Mean hull roughness before docking, Choptank / Nanticoke, microns | 262 | 181 |   |   | After washing, so fouling is not in these figures |
| Mean hull roughness after docking, Choptank / Nanticoke, microns | 114 | 115 |   |   | Same. This is why T2 against T4 is the fair comparison |

**Sheet: Switch\_Tests**

| What each correction is worth |   |   |   |   |
|---|---|---|---|---|
| Saved results from running this workbook with one switch on the Inputs sheet set to 0 at a time. To repeat a line, change the switch and read Trial\_Result. |   |   |   |   |
| Case | Stator saving (T2 against T4) | Choptank total gain (T1 to T2) | Nanticoke total gain (T3 to T4) | Reading |
| All corrections on | 0.046 | 0.1608 | 0.0729 |   |
| Torsion meter off | 0.0831 | 0.1934 | 0.0729 | Meter error would nearly double the stator figure |
| Wind off | 0.0397 | 0.1548 | 0.0718 | Small, because each trial has paired runs |
| Wind height off | 0.0468 | 0.1617 | 0.0733 | Assumption on reference height does not matter |
| Waves off | 0.0441 | 0.1601 | 0.0727 | Small |
| Temperature off | 0.045 | 0.1598 | 0.073 | Small. All four trials were in warm water |
| Shallow water off | 0.0818 | 0.1608 | 0.0367 | T4 was run in 32 m. Leaving this out would nearly double the stator figure |
| Displacement off | 0.0207 | 0.1473 | 0.0795 | T2 was about 590 t heavier than T4 |
| Check on the shallow-water step, T4, 75% setting |   |   |   |   |
| Lackenby: speed loss used here | 0.0117 |   |   |   |
| Same, as power | 0.0398 |   |   |   |
| Raven (2016) viscous term: 0.57 (draft/depth)^1.79 | 0.0415 |   |   | Share of viscous drag, form factor 0.2 assumed |
| Same, as power, with sinkage | 0.0213 |   |   | Sinkage adds about 0.3% |
| Stator saving if the Raven figure were used | 0.0633 |   |   | Higher. We keep the lower answer and carry the gap as uncertainty |

**Sheet: Bunkers**

| Bunker delivery notes |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Heat content decides how many tonnes a kWh costs. Port names on some notes do not match the daily log. Only dates, grade and heat content are used. |   |   |   |   |   |   |   |   |   |   |   |
| bdn\_no | vessel | date | port | fuel | iso\_grade | quantity\_t | density\_15c\_kg\_m3 | sulphur\_pct | net\_calorific\_value\_mj\_kg | Average heat content, weighted by tonnes | MJ/kg |
| CS-BDN-01 | Choptank Star | 2025-01-09 | Savannah | VLSFO | RMG 380 | 194.8 | 942.3 | 0.47 | 41.39 | Choptank Star, VLSFO, to 9 October 2025 | 41.5123 |
| CS-BDN-02 | Choptank Star | 2025-02-03 | Houston | VLSFO | RMG 380 | 194.9 | 939 | 0.44 | 41.56 | Choptank Star, LSMGO, since 9 October 2025 | 42.7796 |
| CS-BDN-03 | Choptank Star | 2025-02-28 | Houston | VLSFO | RMG 380 | 232.4 | 946.5 | 0.47 | 41.52 | Nanticoke Star, VLSFO, throughout | 41.4969 |
| CS-BDN-04 | Choptank Star | 2025-03-30 | Savannah | VLSFO | RMG 380 | 185.7 | 941.8 | 0.47 | 41.47 | Extra heat per tonne, LSMGO over VLSFO | 0.0305 |
| CS-BDN-05 | Choptank Star | 2025-04-22 | Norfolk | VLSFO | RMG 380 | 197.3 | 945.4 | 0.46 | 41.53 |   |   |
| CS-BDN-06 | Choptank Star | 2025-05-14 | Houston | VLSFO | RMG 380 | 186.1 | 948.7 | 0.46 | 41.5 |   |   |
| CS-BDN-07 | Choptank Star | 2025-06-09 | Savannah | VLSFO | RMG 380 | 221.5 | 941.8 | 0.45 | 41.62 |   |   |
| CS-BDN-08 | Choptank Star | 2025-06-30 | Houston | VLSFO | RMG 380 | 170.4 | 946.2 | 0.48 | 41.55 |   |   |
| CS-BDN-09 | Choptank Star | 2025-07-22 | New Orleans | VLSFO | RMG 380 | 237.4 | 938.3 | 0.48 | 41.52 |   |   |
| CS-BDN-10 | Choptank Star | 2025-08-13 | Houston | VLSFO | RMG 380 | 196.5 | 945.5 | 0.48 | 41.48 |   |   |
| CS-BDN-11 | Choptank Star | 2025-09-08 | Houston | VLSFO | RMG 380 | 195.9 | 944.4 | 0.47 | 41.48 |   |   |
| CS-BDN-12 | Choptank Star | 2025-10-11 | Houston | LSMGO | DMA | 192.2 | 846.5 | 0.041 | 42.73 |   |   |
| CS-BDN-13 | Choptank Star | 2025-10-31 | Savannah | LSMGO | DMA | 207.4 | 850.5 | 0.063 | 42.81 |   |   |
| CS-BDN-14 | Choptank Star | 2025-11-19 | Houston | LSMGO | DMA | 174.2 | 847.6 | 0.051 | 42.77 |   |   |
| CS-BDN-15 | Choptank Star | 2025-12-12 | Houston | LSMGO | DMA | 245.6 | 849.5 | 0.065 | 42.83 |   |   |
| CS-BDN-16 | Choptank Star | 2026-01-11 | Baltimore | LSMGO | DMA | 177.4 | 848.2 | 0.056 | 42.75 |   |   |
| CS-BDN-17 | Choptank Star | 2026-02-07 | Norfolk | LSMGO | DMA | 203.4 | 847.9 | 0.053 | 42.8 |   |   |
| CS-BDN-18 | Choptank Star | 2026-03-01 | Baltimore | LSMGO | DMA | 232 | 850.5 | 0.049 | 42.83 |   |   |
| CS-BDN-19 | Choptank Star | 2026-04-03 | New Orleans | LSMGO | DMA | 207.5 | 847.6 | 0.072 | 42.83 |   |   |
| CS-BDN-20 | Choptank Star | 2026-04-25 | Savannah | LSMGO | DMA | 206.8 | 847.5 | 0.052 | 42.81 |   |   |
| CS-BDN-21 | Choptank Star | 2026-05-20 | Norfolk | LSMGO | DMA | 234.9 | 847.1 | 0.064 | 42.67 |   |   |
| CS-BDN-22 | Choptank Star | 2026-06-11 | Baltimore | LSMGO | DMA | 212.2 | 847.8 | 0.069 | 42.73 |   |   |
| CS-BDN-23 | Choptank Star | 2026-07-04 | New Orleans | LSMGO | DMA | 150.2 | 845.8 | 0.056 | 42.79 |   |   |
| NS-BDN-01 | Nanticoke Star | 2025-01-16 | Baltimore | VLSFO | RMG 380 | 226 | 934.8 | 0.43 | 41.53 |   |   |
| NS-BDN-02 | Nanticoke Star | 2025-02-12 | Houston | VLSFO | RMG 380 | 234.4 | 945.4 | 0.47 | 41.4 |   |   |
| NS-BDN-03 | Nanticoke Star | 2025-03-09 | New Orleans | VLSFO | RMG 380 | 210.9 | 938.8 | 0.47 | 41.52 |   |   |
| NS-BDN-04 | Nanticoke Star | 2025-03-29 | Norfolk | VLSFO | RMG 380 | 180.5 | 946.8 | 0.46 | 41.5 |   |   |
| NS-BDN-05 | Nanticoke Star | 2025-04-23 | Baltimore | VLSFO | RMG 380 | 243.1 | 928 | 0.49 | 41.56 |   |   |
| NS-BDN-06 | Nanticoke Star | 2025-05-17 | Savannah | VLSFO | RMG 380 | 231 | 941.6 | 0.49 | 41.57 |   |   |
| NS-BDN-07 | Nanticoke Star | 2025-06-15 | Norfolk | VLSFO | RMG 380 | 191.3 | 942.4 | 0.44 | 41.46 |   |   |
| NS-BDN-08 | Nanticoke Star | 2025-08-04 | Baltimore | VLSFO | RMG 380 | 202.2 | 938.7 | 0.49 | 41.47 |   |   |
| NS-BDN-09 | Nanticoke Star | 2025-09-02 | Norfolk | VLSFO | RMG 380 | 204.9 | 931 | 0.51 | 41.47 |   |   |
| NS-BDN-10 | Nanticoke Star | 2025-09-25 | Baltimore | VLSFO | RMG 380 | 157.7 | 941.2 | 0.43 | 41.47 |   |   |
| NS-BDN-11 | Nanticoke Star | 2025-10-20 | Savannah | VLSFO | RMG 380 | 222.2 | 945.1 | 0.47 | 41.39 |   |   |
| NS-BDN-12 | Nanticoke Star | 2025-11-16 | Houston | VLSFO | RMG 380 | 217 | 948.8 | 0.47 | 41.53 |   |   |
| NS-BDN-13 | Nanticoke Star | 2025-12-09 | New Orleans | VLSFO | RMG 380 | 220.4 | 944.4 | 0.44 | 41.56 |   |   |
| NS-BDN-14 | Nanticoke Star | 2026-01-05 | Norfolk | VLSFO | RMG 380 | 172.7 | 942.6 | 0.43 | 41.44 |   |   |
| NS-BDN-15 | Nanticoke Star | 2026-01-26 | Houston | VLSFO | RMG 380 | 186.9 | 937.6 | 0.47 | 41.57 |   |   |
| NS-BDN-16 | Nanticoke Star | 2026-02-23 | New Orleans | VLSFO | RMG 380 | 224.8 | 934.6 | 0.47 | 41.5 |   |   |
| NS-BDN-17 | Nanticoke Star | 2026-03-22 | Norfolk | VLSFO | RMG 380 | 198.4 | 940.1 | 0.44 | 41.38 |   |   |
| NS-BDN-18 | Nanticoke Star | 2026-04-16 | Baltimore | VLSFO | RMG 380 | 210.6 | 948.6 | 0.48 | 41.51 |   |   |
| NS-BDN-19 | Nanticoke Star | 2026-05-06 | New Orleans | VLSFO | RMG 380 | 238.9 | 938.5 | 0.45 | 41.52 |   |   |
| NS-BDN-20 | Nanticoke Star | 2026-06-01 | Savannah | VLSFO | RMG 380 | 181.1 | 945.3 | 0.45 | 41.53 |   |   |
| NS-BDN-21 | Nanticoke Star | 2026-06-22 | New Orleans | VLSFO | RMG 380 | 232.2 | 943.4 | 0.46 | 41.48 |   |   |
| NS-BDN-22 | Nanticoke Star | 2026-07-12 | Savannah | VLSFO | RMG 380 | 170.9 | 955.3 | 0.47 | 41.56 |   |   |

**Sheet: Log\_Data**

| Daily logs, both ships, January 2025 to July 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to T are the log as received. Columns U onward are formulas. Period: C0, N0 before docking; C1 Choptank after docking; C2 Choptank after the Kingston anchorage; N1 Nanticoke after docking. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| date | vessel | status | voyage | area | hours\_uw | disp\_t | draft\_f | draft\_a | bf | wind\_rel | sst\_c | sog\_kn | stw\_kn | shaft\_rpm | shaft\_kw |
| 2025-01-01 | Choptank Star | SEA | CS-042L | US Gulf | 18.4 | 16370 | 8.06 | 8.34 | 3 | astern | 22.8 | 12.25 | 12.44 | 159.6 | 3206 |
| 2025-01-02 | Choptank Star | SEA | CS-042L | US Gulf | 10.9 | 16360 | 7.98 | 8.42 | 3 | head | 23.4 | 12.91 | 12.74 | 160.8 | 3362 |
| 2025-01-03 | Choptank Star | SEA | CS-042L | US Gulf | 24 | 16340 | 7.98 | 8.42 | 5 | beam | 21.8 | 12.08 | 12.18 | 155 | 2950 |
| 2025-01-04 | Choptank Star | SEA | CS-042L | US Gulf | 24 | 16370 | 8.12 | 8.28 | 2 | bow | 21.6 | 12.3 | 12.91 | 160.5 | 3288 |
| 2025-01-05 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 16.9 |   |   |   |   |
| 2025-01-06 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 17.4 |   |   |   |   |
| 2025-01-07 | Choptank Star | SEA | CS-043B | US East Coast | 13 | 12230 | 5.85 | 6.86 | 7 | bow | 16.4 | 10.56 | 10.95 | 137.7 | 2191 |
| 2025-01-08 | Choptank Star | SEA | CS-043B | US East Coast | 10.2 | 12210 | 5.64 | 7.06 | 2 | quarter | 16.7 | 12.04 | 12.18 | 142.7 | 2269 |
| 2025-01-09 | Choptank Star | SEA | CS-043B | US East Coast | 24 | 12210 | 5.71 | 6.99 | 3 | bow | 16.6 | 11.93 | 11.86 | 137.9 | 2059 |
| 2025-01-10 | Choptank Star | SEA | CS-043B | US East Coast | 24 | 12240 | 5.85 | 6.85 | 3 | bow | 16.7 | 12.1 | 12.24 | 140 | 2199 |
| 2025-01-11 | Choptank Star | SEA | CS-043B | US East Coast | 24 | 12210 | 5.86 | 6.84 | 4 | quarter | 16 | 12.01 | 11.91 | 140.8 | 2215 |
| 2025-01-12 | Choptank Star | SEA | CS-043B | US East Coast | 24 | 12250 | 5.87 | 6.83 | 3 | astern | 16.3 | 11.99 | 11.93 | 138 | 2084 |
| 2025-01-13 | Choptank Star | SEA | CS-043B | US East Coast | 24 | 12260 | 5.8 | 6.9 | 2 | astern | 16.8 | 11.91 | 11.79 | 139.6 | 2139 |
| 2025-01-14 | Choptank Star | SEA | CS-043B | US East Coast | 21.9 | 12250 | 5.65 | 7.05 | 3 | astern | 17.1 | 12.26 | 12.25 | 142.3 | 2311 |
| 2025-01-15 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 17.1 |   |   |   |   |
| 2025-01-16 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 17 |   |   |   |   |
| 2025-01-17 | Choptank Star | SEA | CS-044L | W. North Atlantic | 24 | 16340 | 7.96 | 8.4 | 5 | beam | 20.3 | 12.57 | 12.65 | 160.4 | 3365 |
| 2025-01-18 | Choptank Star | SEA | CS-044L | W. North Atlantic | 17.8 | 16300 | 8.02 | 8.34 | 4 | bow | 19.8 | 13.53 | 13.25 | 171.8 | 4058 |
| 2025-01-19 | Choptank Star | SEA | CS-044L | W. North Atlantic | 24 | 16350 | 7.96 | 8.4 | 5 | quarter | 19.1 | 12.87 | 12.74 | 162 | 3367 |
| 2025-01-20 | Choptank Star | SEA | CS-044L | W. North Atlantic | 24 | 16340 | 7.98 | 8.38 | 4 | beam | 19.6 | 13.28 | 13.29 | 168.2 | 3753 |
| 2025-01-21 | Choptank Star | SEA | CS-044L | W. North Atlantic | 24 | 16320 | 8.02 | 8.34 | 3 | head | 20.1 | 13.01 | 13.1 | 168.1 | 3824 |
| 2025-01-22 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 16.8 |   |   |   |   |
| 2025-01-23 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 15.6 |   |   |   |   |
| 2025-01-24 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 16.2 |   |   |   |   |
| 2025-01-25 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 16.3 |   |   |   |   |
| 2025-01-26 | Choptank Star | SEA | CS-045B | W. North Atlantic | 19.1 | 12170 | 5.64 | 7 | 3 | astern | 19.8 | 13.47 | 13.5 | 157.9 | 3110 |
| 2025-01-27 | Choptank Star | SEA | CS-045B | W. North Atlantic | 24 | 12180 | 5.58 | 7.06 | 2 | head | 20.8 | 13.49 | 13.42 | 160 | 3249 |
| 2025-01-28 | Choptank Star | SEA | CS-045B | W. North Atlantic | 17.7 | 12140 | 5.74 | 6.9 | 2 | bow | 19.2 | 13.37 | 13.72 | 158.5 | 3203 |
| 2025-01-29 | Choptank Star | SEA | CS-045B | W. North Atlantic | 24 | 12180 | 5.61 | 7.03 | 1 | beam | 19.7 | 13.39 | 13.35 | 155.5 | 2981 |
| 2025-01-30 | Choptank Star | SEA | CS-045B | W. North Atlantic | 24 | 12170 | 5.86 | 6.77 | 3 | quarter | 19.8 | 13.21 | 13.41 | 158.5 | 3196 |
| 2025-01-31 | Choptank Star | SEA | CS-045B | W. North Atlantic | 24 | 12170 | 5.78 | 6.86 | 6 | beam | 20.6 | 12.58 | 12.49 | 147.6 | 2648 |
| 2025-02-01 | Choptank Star | SEA | CS-045B | W. North Atlantic | 24 | 12170 | 5.76 | 6.87 | 3 | astern | 20.2 | 13.05 | 13.29 | 159.4 | 3196 |
| 2025-02-02 | Choptank Star | SEA | CS-045B | W. North Atlantic | 24 | 12130 | 5.58 | 7.05 | 6 | astern | 20.3 | 12.01 | 12.16 | 142.4 | 2291 |
| 2025-02-03 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 15.6 |   |   |   |   |
| 2025-02-04 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 15.2 |   |   |   |   |
| 2025-02-05 | Choptank Star | SEA | CS-046L | US East Coast | 24 | 15010 | 7.36 | 7.83 | 3 | bow | 14.8 | 11.95 | 12.13 | 147.5 | 2584 |
| 2025-02-06 | Choptank Star | SEA | CS-046L | US East Coast | 24 | 14990 | 7.48 | 7.71 | 4 | quarter | 15.6 | 12.35 | 12.25 | 149.5 | 2646 |
| 2025-02-07 | Choptank Star | SEA | CS-046L | US East Coast | 24 | 15000 | 7.53 | 7.66 | 4 | head | 14.4 | 12.1 | 12.29 | 155.8 | 3033 |
| 2025-02-08 | Choptank Star | SEA | CS-046L | US East Coast | 24 | 15030 | 7.49 | 7.7 | 4 | beam | 15.5 | 12.06 | 11.9 | 147.8 | 2607 |
| 2025-02-09 | Choptank Star | SEA | CS-046L | US East Coast | 24 | 15020 | 7.48 | 7.71 | 4 | bow | 15.7 | 11.65 | 12.09 | 151.9 | 2793 |
| 2025-02-10 | Choptank Star | SEA | CS-046L | US East Coast | 24 | 15000 | 7.47 | 7.72 | 2 | astern | 15.7 | 11.57 | 12.07 | 147.9 | 2595 |
| 2025-02-11 | Choptank Star | SEA | CS-046L | US East Coast | 18.3 | 15040 | 7.38 | 7.81 | 2 | beam | 14.1 | 12.11 | 12.04 | 145.5 | 2447 |
| 2025-02-12 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 16.2 |   |   |   |   |
| 2025-02-13 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 16.1 |   |   |   |   |
| 2025-02-14 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 15.3 |   |   |   |   |
| 2025-02-15 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 16.2 |   |   |   |   |
| 2025-02-16 | Choptank Star | SEA | CS-047B | US Gulf | 24 | 12400 | 5.73 | 7.13 | 7 | bow | 21.1 | 11.04 | 10.74 | 137 | 2180 |
| 2025-02-17 | Choptank Star | SEA | CS-047B | US Gulf | 20.4 | 12440 | 5.94 | 6.93 | 2 | quarter | 20.8 | 11.76 | 12.17 | 141.9 | 2281 |
| 2025-02-18 | Choptank Star | SEA | CS-047B | US Gulf | 24 | 12390 | 5.97 | 6.89 | 4 | bow | 21.7 | 12.32 | 12.25 | 143.6 | 2384 |
| 2025-02-19 | Choptank Star | SEA | CS-047B | US Gulf | 10.2 | 12410 | 5.87 | 6.99 | 4 | head | 20.9 | 11.98 | 12.31 | 148.1 | 2613 |
| 2025-02-20 | Choptank Star | SEA | CS-047B | US Gulf | 9.7 | 12420 | 5.83 | 7.03 | 2 | beam | 20.9 | 11.98 | 12.2 | 143 | 2314 |
| 2025-02-21 | Choptank Star | SEA | CS-047B | US Gulf | 24 | 12420 | 5.69 | 7.18 | 4 | bow | 22.5 | 11.88 | 12.39 | 145.4 | 2486 |
| 2025-02-22 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 15.1 |   |   |   |   |
| 2025-02-23 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 15.6 |   |   |   |   |
| 2025-02-24 | Choptank Star | PORT |   | Port | 0 |   |   |   |   |   | 15.9 |   |   |   |   |
| 2025-02-25 | Choptank Star | SEA | CS-048L | US East Coast | 24 | 15480 | 7.64 | 7.95 | 3 | beam | 14.2 | 12.47 | 12.44 | 155.8 | 3037 |
| 2025-02-26 | Choptank Star | SEA | CS-048L | US East Coast | 24 | 15460 | 7.57 | 8.02 | 2 | quarter | 15.2 | 12.61 | 12.86 | 159.1 | 3153 |

… (1,097 more rows and more columns in the original file)

**Sheet: Log\_Power\_Fit**

| Second estimate of the stator, from the daily logs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Days after docking, 18 h or more at sea, Beaufort 4 or less. Least-squares fit (LINEST) of the log of the index on five factors. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Log\_Data row | Ship | Date | Choptank = 1 | After anchorage = 1 | Months since docking | Beaufort² | Wind ahead or on bow = 1 | ln power index | ln fuel heat index | ln power index, GPS speed | Fit on power index (log speed) | Wind ahead | Beaufort² | Months | Anchorage |
| 297 | Choptank Star | 2025-10-20 | 1 | 0 | 0.3618 | 4 | 0 | -0.0561 | 1.9587 | -0.0949 | Coefficient | 0.0184 | 0.0026 | 0.0021 | 0.1 |
| 298 | Choptank Star | 2025-10-21 | 1 | 0 | 0.3947 | 9 | 0 | -0.0565 | 1.9593 | 0.0008 | Standard error | 0.0047 | 0.0004 | 0.0008 | 0.0086 |
| 299 | Choptank Star | 2025-10-22 | 1 | 0 | 0.4276 | 9 | 1 | -0.0357 | 1.9997 | -0.0044 | R² | 0.5471 |   |   |   |
| 310 | Choptank Star | 2025-11-02 | 1 | 0 | 0.7895 | 1 | 0 | -0.029 | 2.0008 | -0.0314 | Scatter of one day | 0.0359 |   |   |   |
| 315 | Choptank Star | 2025-11-07 | 1 | 0 | 0.9539 | 1 | 0 | -0.0521 | 1.9871 | 0.0341 | Degrees of freedom | 229 |   |   |   |
| 317 | Choptank Star | 2025-11-09 | 1 | 0 | 1.0197 | 4 | 1 | 0.0059 | 2.0253 | -0.0103 | Stator saving | 0.0459 |   |   |   |
| 318 | Choptank Star | 2025-11-10 | 1 | 0 | 1.0526 | 1 | 1 | 0.0023 | 2.0129 | 0.0104 | Standard error | 0.0071 |   |   |   |
| 319 | Choptank Star | 2025-11-11 | 1 | 0 | 1.0855 | 1 | 1 | -0.056 | 1.9714 | -0.0074 | Extra power after the anchorage | 0.1052 |   |   |   |
| 324 | Choptank Star | 2025-11-16 | 1 | 0 | 1.25 | 4 | 1 | -0.0754 | 1.9872 | -0.1206 |   |   |   |   |   |
| 325 | Choptank Star | 2025-11-17 | 1 | 0 | 1.2829 | 16 | 1 | 0.0487 | 2.0995 | -0.0056 |   |   |   |   |   |
| 326 | Choptank Star | 2025-11-18 | 1 | 0 | 1.3158 | 9 | 1 | -0.0143 | 2.0192 | 0.0617 | Fit on fuel heat, no torsion meter used | Wind ahead | Beaufort² | Months | Anchorage |
| 331 | Choptank Star | 2025-11-23 | 1 | 0 | 1.4803 | 1 | 0 | -0.0261 | 2.0219 | -0.01 | Coefficient | 0.0192 | 0.0025 | 0.0024 | 0.0902 |
| 333 | Choptank Star | 2025-11-25 | 1 | 0 | 1.5461 | 4 | 0 | -0.0724 | 1.9468 | 0.1374 | Standard error | 0.0049 | 0.0004 | 0.0009 | 0.009 |
| 339 | Choptank Star | 2025-12-01 | 1 | 0 | 1.7434 | 9 | 1 | -0.0251 | 2.0099 | 0.0657 | R² | 0.4973 |   |   |   |
| 340 | Choptank Star | 2025-12-02 | 1 | 0 | 1.7763 | 9 | 1 | -0.0375 | 1.9948 | -0.1163 | Scatter of one day | 0.0374 |   |   |   |
| 343 | Choptank Star | 2025-12-05 | 1 | 0 | 1.875 | 1 | 0 | -0.0486 | 1.9753 | -0.0941 | Degrees of freedom | 229 |   |   |   |
| 355 | Choptank Star | 2025-12-17 | 1 | 0 | 2.2697 | 16 | 1 | 0.0311 | 2.0534 | -0.0677 | Stator saving | 0.0406 |   |   |   |
| 361 | Choptank Star | 2025-12-23 | 1 | 0 | 2.4671 | 9 | 1 | -0.0358 | 2.0017 | 0.0492 | Standard error | 0.0074 |   |   |   |
| 363 | Choptank Star | 2025-12-25 | 1 | 0 | 2.5329 | 4 | 1 | -0.0638 | 1.9758 | -0.0258 | Extra power after the anchorage | 0.0944 |   |   |   |
| 364 | Choptank Star | 2025-12-26 | 1 | 0 | 2.5658 | 16 | 0 | -0.0164 | 2.006 | 0.0352 |   |   |   |   |   |
| 368 | Choptank Star | 2025-12-30 | 1 | 0 | 2.6974 | 9 | 0 | -0.0718 | 1.9485 | -0.0376 |   |   |   |   |   |
| 370 | Choptank Star | 2026-01-01 | 1 | 0 | 2.7632 | 9 | 1 | 0.0345 | 2.0681 | 0.1601 | Fit on power index on GPS speed | Wind ahead | Beaufort² | Months | Anchorage |
| 389 | Choptank Star | 2026-01-20 | 1 | 0 | 3.3882 | 16 | 1 | 0.034 | 2.0913 | 0.0313 | Coefficient | 0.0059 | 0.0009 | 0.0038 | 0.0917 |
| 396 | Choptank Star | 2026-01-27 | 1 | 0 | 3.6184 | 9 | 0 | 0.0035 | 2.0525 | 0.1319 | Standard error | 0.0094 | 0.0008 | 0.0017 | 0.0172 |
| 398 | Choptank Star | 2026-01-29 | 1 | 0 | 3.6842 | 4 | 0 | -0.0515 | 1.9974 | -0.0167 | R² | 0.2113 |   |   |   |
| 399 | Choptank Star | 2026-01-30 | 1 | 0 | 3.7171 | 9 | 0 | -0.0095 | 2.0398 | 0.0468 | Scatter of one day | 0.0716 |   |   |   |
| 400 | Choptank Star | 2026-01-31 | 1 | 0 | 3.75 | 16 | 1 | 0.0044 | 2.0624 | 0.0444 | Degrees of freedom | 229 |   |   |   |
| 401 | Choptank Star | 2026-02-01 | 1 | 0 | 3.7829 | 9 | 0 | -0.0181 | 2.0292 | -0.0788 | Stator saving | 0.0325 |   |   |   |
| 408 | Choptank Star | 2026-02-08 | 1 | 0 | 4.0132 | 16 | 0 | 0.0379 | 2.0722 | 0.0324 | Standard error | 0.0141 |   |   |   |
| 409 | Choptank Star | 2026-02-09 | 1 | 0 | 4.0461 | 9 | 1 | 0.0029 | 2.0408 | -0.0162 | Extra power after the anchorage | 0.0961 |   |   |   |
| 410 | Choptank Star | 2026-02-10 | 1 | 0 | 4.0789 | 9 | 0 | 0.0172 | 2.05 | 0.02 |   |   |   |   |   |
| 415 | Choptank Star | 2026-02-15 | 1 | 0 | 4.2434 | 9 | 0 | -0.0448 | 1.9854 | -0.0475 |   |   |   |   |   |
| 416 | Choptank Star | 2026-02-16 | 1 | 0 | 4.2763 | 1 | 0 | -0.0017 | 2.023 | -0.0329 | Days used | 235 |   |   |   |
| 419 | Choptank Star | 2026-02-19 | 1 | 0 | 4.375 | 4 | 0 | -0.0791 | 1.9652 | 0.0194 | Days in Log\_Data that qualify | 235 |   |   |   |
| 427 | Choptank Star | 2026-02-27 | 1 | 0 | 4.6382 | 16 | 0 | 0.0359 | 2.0553 | 0.1157 | The GPS-speed fit is noisier: one-way passages carry the current. |   |   |   |   |
| 428 | Choptank Star | 2026-02-28 | 1 | 0 | 4.6711 | 9 | 1 | -0.0273 | 1.9941 | 0.0588 |   |   |   |   |   |
| 429 | Choptank Star | 2026-03-01 | 1 | 0 | 4.7039 | 16 | 1 | 0.0341 | 2.0567 | 0.0847 |   |   |   |   |   |
| 430 | Choptank Star | 2026-03-02 | 1 | 0 | 4.7368 | 9 | 1 | -0.043 | 1.9931 | 0.0169 |   |   |   |   |   |
| 431 | Choptank Star | 2026-03-03 | 1 | 0 | 4.7697 | 9 | 1 | -0.048 | 1.9877 | -0.0314 |   |   |   |   |   |
| 459 | Choptank Star | 2026-03-31 | 1 | 1 | 5.6908 | 9 | 0 | 0.0815 | 2.1135 | 0.0336 |   |   |   |   |   |
| 464 | Choptank Star | 2026-04-05 | 1 | 1 | 5.8553 | 9 | 0 | 0.0964 | 2.1328 | 0.1586 |   |   |   |   |   |
| 466 | Choptank Star | 2026-04-07 | 1 | 1 | 5.9211 | 16 | 0 | 0.1117 | 2.1479 | 0.0396 |   |   |   |   |   |
| 467 | Choptank Star | 2026-04-08 | 1 | 1 | 5.9539 | 1 | 0 | 0.0323 | 2.0841 | 0.0562 |   |   |   |   |   |
| 471 | Choptank Star | 2026-04-12 | 1 | 1 | 6.0855 | 1 | 1 | 0.0511 | 2.0772 | 0.0826 |   |   |   |   |   |
| 472 | Choptank Star | 2026-04-13 | 1 | 1 | 6.1184 | 9 | 0 | 0.0832 | 2.1162 | 0.1414 |   |   |   |   |   |
| 473 | Choptank Star | 2026-04-14 | 1 | 1 | 6.1513 | 4 | 1 | 0.0949 | 2.1274 | 0.1031 |   |   |   |   |   |
| 474 | Choptank Star | 2026-04-15 | 1 | 1 | 6.1842 | 4 | 0 | 0.1149 | 2.1553 | 0.1686 |   |   |   |   |   |
| 475 | Choptank Star | 2026-04-16 | 1 | 1 | 6.2171 | 1 | 0 | 0.0954 | 2.1007 | 0.1464 |   |   |   |   |   |
| 481 | Choptank Star | 2026-04-22 | 1 | 1 | 6.4145 | 4 | 0 | 0.0321 | 2.0682 | 0.1462 |   |   |   |   |   |
| 482 | Choptank Star | 2026-04-23 | 1 | 1 | 6.4474 | 16 | 1 | 0.1264 | 2.1524 | 0.1708 |   |   |   |   |   |
| 483 | Choptank Star | 2026-04-24 | 1 | 1 | 6.4803 | 9 | 0 | 0.0732 | 2.0965 | 0.0388 |   |   |   |   |   |
| 485 | Choptank Star | 2026-04-26 | 1 | 1 | 6.5461 | 1 | 0 | 0.0604 | 2.0811 | 0.2472 |   |   |   |   |   |
| 486 | Choptank Star | 2026-04-27 | 1 | 1 | 6.5789 | 9 | 0 | 0.0768 | 2.1006 | 0.1189 |   |   |   |   |   |
| 489 | Choptank Star | 2026-04-30 | 1 | 1 | 6.6776 | 1 | 0 | 0.1088 | 2.1395 | 0.1036 |   |   |   |   |   |
| 490 | Choptank Star | 2026-05-01 | 1 | 1 | 6.7105 | 16 | 1 | 0.1541 | 2.1724 | 0.0581 |   |   |   |   |   |
| 491 | Choptank Star | 2026-05-02 | 1 | 1 | 6.7434 | 9 | 0 | 0.097 | 2.1053 | 0.0377 |   |   |   |   |   |
| 492 | Choptank Star | 2026-05-03 | 1 | 1 | 6.7763 | 16 | 0 | 0.096 | 2.1119 | 0.1976 |   |   |   |   |   |

… (178 more rows and more columns in the original file)

… (6 more sheets in the original file: Log\_Meter\_Fit, Log\_Check, Uncertainty, Prospects, Exhibit\_C, Assumptions)

## Osprey\_performance\_report.docx

[Open the file](output/Osprey_performance_report.docx) · Word document, 343 KB

Buzzard Point Propulsion, Inc., Engineering. 14 August 2026

**Osprey saves about 4.6% of shaft power.** Shaft power is what the engine puts into the propeller, and fuel follows it closely. We measured the saving on Choptank Star, a 13,000 dwt tanker, at 13 knots and 15,000 tonnes in calm deep water at 15 °C. The true figure is very likely (95%) between 2.2% and 7.0%.

**The 20% figure is not the stator.** Choptank Star used about 16% less power after her docking in 2025, and her new power meter made that look like 19 to 20%. Most of the gain came from a blasted, freshly painted hull and a polished propeller. Her sister Nanticoke Star had the same dock work without a stator. Comparing the two after docking gives the 4.6%.

##### What you can tell an owner

- “About 4.6% less shaft power, with a range of 2.2 to 7.0%, measured against a sister ship.” Use it only for the ships marked **Offer** below.

- Do not quote 20%, 16%, or “payback inside a year”. Do not mail draft 3 of the sales sheet. Part 5 has wording that is safe to use.

- Guarantee no more than **3.0%**, only on Pocomoke Star, and only after Exhibit C is changed as in Part 4.

[TABLE]

**For Kent Narrows Tankers.** Choptank Star’s stator is still working, as far as the records can show. She lay 27 days at anchor in Kingston in March 2026 and has needed about 10% more power since. That is twice what losing the stator could cost. The likely cause is growth on the hull and propeller, which a diver can confirm. Part 2 is the full answer.

#### Part 1. The saving and how we got it

##### Result

At 13 knots, 15,000 tonnes, calm deep water and 15 °C, Choptank Star needs 2,836 kW with the stator. Without it she would need 2,973 kW. The saving is 137 kW, or **4.6%, with a 95% range of 2.2 to 7.0%**. At the same power the shaft turns 1.4% slower.

##### Why the before-and-after figure is too high

The docking changed three things at once. Figure 1 separates them.

Figure 1. Choptank Star at 13 knots: what changed between the trials before and after docking

(picture: Bar chart. Power falls from 3,379 kW before docking to 2,836 kW after. Hull and propeller work accounts for 407 kW and the stator for 137 kW. Meter error makes it read 2,726 kW.)

- **The hull.** She had gone 58 months without docking, with weed and barnacles. Dock work took average roughness from 262 to 114 microns and polished the propeller.

- **The meter.** A new torsion meter was fitted on 11 October 2025, four days before trial T2. It was set with a shear modulus (the stiffness of the shaft steel in twist) of 79.2 GPa, worked out from handbook constants. Both original meters use 82.4 GPa. The shaft is the same piece of steel, so the new meter reads 3.8% low. We multiply its torque by 1.040.

- **The engine confirms the meter error.** The dock report says nothing was done that affects fuel rate. Yet fuel heat per kWh shown rose 3.8% (standard error 0.1) with the new meter. A wrong constant alone would give 4.0%.

##### Why we compare sister ships after docking

Nanticoke Star docked two months earlier with the same blasting, paint and polish, and no stator. She gained 7.3%. Subtracting that from Choptank’s 16.1% looks tempting and gives 9.5%. It is wrong, because Nanticoke had been out of dock only 27 months and started far cleaner (181 microns).

After docking the two hulls were alike: 114 and 115 microns, same paint, trials within six days of undocking. So we compare T2 with T4. One difference is left. When new, Choptank needed 1.9% less power than Nanticoke at the same speed, on the same yard meter. We take that out, because it is not the stator.

Table 1. The four trials on one footing

| **Trial, corrected to 15,000 t, calm, deep, 15 °C**       | **Power at 13 kn** | **Scatter of 5 pairs** |
|-----------------------------------------------------------|--------------------|------------------------|
| T1 Choptank Star, 9 Sep 2025, before docking              | 3,379 kW           | 0.6%                   |
| T2 Choptank Star, 15 Oct 2025, after docking, with stator | 2,836 kW           | 0.4%                   |
| T3 Nanticoke Star, 8 Jul 2025, before docking             | 3,267 kW           | 0.4%                   |
| T4 Nanticoke Star, 7 Aug 2025, after docking, no stator   | 3,029 kW           | 0.4%                   |
| **Stator saving = 1 − (2,836 / 3,029) / 0.9815**          | **4.6%**           |                        |

##### From readings to corrected power

The workbook follows every run through these steps. The last column shows what the answer would be if a step were left out. Two of them matter most: the meter and the shallow water.

Table 2. Corrections, and the effect of each on the 4.6%

| **Step**          | **Method**                                                                                 | **Saving if left out** |
|-------------------|--------------------------------------------------------------------------------------------|------------------------|
| Torque to power   | 2πnQ/60, with the meter factor of 1.040 on T2                                              | 8.3%                   |
| Current           | Average of two opposite runs. A fitted tidal curve gives the same answer within 0.1 point  | n/a                    |
| Wind              | Tank report coefficients. True wind averaged over each pair and reduced from 24 m to 10 m  | 4.0%                   |
| Waves             | STAWAVE-1 formula, head seas only, 0.4 to 0.5 m                                            | 4.4%                   |
| Water temperature | Friction line (ITTC 1957), from 22.8–25.6 °C to 15 °C                                      | 4.5%                   |
| Shallow water     | Lackenby’s formula. T4 was run in 32 m and lost 1.2% of speed. The others were deep enough | 8.2%                   |
| Displacement      | Model test curves, trial displacement to 15,000 t                                          | 2.1%                   |
| Speed             | Straight-line fit of power against the model curve, read at 13 knots                       | n/a                    |
| Hulls when new    | Delivery trials of 2015: Choptank 1.9% easier to drive                                     | 6.4%                   |

##### The daily logs agree

As a second witness we fitted 235 days of log data from after the two dockings (18 hours or more at sea, Beaufort 4 or less). The fit allows for wind, months since docking and the Kingston anchorage. It gives a saving of **4.6%** from shaft power and **4.1%** from fuel heat. The fuel figure uses neither torsion meter. Using GPS speed in place of log speed gives 3.3%, with twice the scatter, because GPS speed includes the current.

Figure 2. The four trials (left) and four estimates of the saving (right)

(picture: Left: power against speed for the four corrected trials; Choptank after docking is lowest. Right: estimates of 4.6, 4.6, 4.1 and 3.3 percent with 95 percent ranges, and the combined result of 4.6 percent, range 2.2 to 7.0.)

##### How sure we are

Table 3. Error budget

| **Source of doubt (1 standard deviation, percentage points)** | **Trials**    | **Logs** |
|---------------------------------------------------------------|---------------|----------|
| Scatter of runs or days                                       | 0.27          | 0.71     |
| Current left after averaging                                  | 0.30          |          |
| Shallow water step on T4                                      | 1.00          |          |
| Displacement, 75 t on each trial                              | 0.45          |          |
| Wind, waves and temperature                                   | 0.35          |          |
| Two different torsion meters, after correction                | 0.50          | 0.50     |
| Hull and propeller finish not quite equal                     | 0.30          | 0.30     |
| Speed logs not reading alike                                  |               | 0.80     |
| Difference between the hulls when new                         | 0.80          | 0.80     |
| Each method alone                                             | 1.57          | 1.46     |
| Both together                                                 | 1.21          |          |
| **95% range, both together**                                  | **4.6 ± 2.4** |          |

Most entries rest on our judgment, and the workbook gives a reason for each. From the trials alone the range is ± 3.1 points. The largest doubt is the shallow-water step. A newer formula (Raven, 2016) gives about half the correction, which would put the saving near 6%. We keep the lower figure. One ship has been tested, so this report cannot say how much the saving varies from ship to ship.

##### Assumptions and limits

- The shaft’s shear modulus is 82.4 GPa for every meter. This is the usual figure for forged carbon steel, and the fuel data support it. Our result needs the meters to be alike, not the exact value.

- The 1.9% difference between the two hulls when new still holds ten years later, with fresh paint and polished propellers.

- Wind coefficients refer to wind 10 m above the water. The tank report does not say. The effect on the saving is 0.1 point.

- The percentage saving is the same in service as at 13 knots and 15,000 tonnes.

- The cause of Choptank Star’s extra power is inferred from the logs. Nobody has yet inspected her under water.

- Some bunker notes disagree with the daily log on port and date. We used only fuel grade and heat value from them.

- Prospect data are from the owners’ questionnaires and not checked on board.

#### Part 2. Is the stator on Choptank Star still working?

This part answers Mr. Wells’s question of 4 August 2026. It can be read on its own.

**Short answer.** The records point to a stator that is still there and still working. Choptank Star has needed about 10% more power since she lay at anchor off Kingston for 27 days in March 2026. Growth on the hull and propeller is the likely cause. It has hidden the stator’s saving. Only a diver can confirm both points, and we recommend sending one.

##### What happened

Figure 3. Power needed at the same speed and load, both ships, by month

(picture: Line chart of monthly power index. Choptank falls below Nanticoke after her October 2025 docking and jumps above her after the March 2026 anchorage at Kingston.)

- **Until 3 March 2026** Choptank Star needed about 7% less power than Nanticoke Star. The stator gave 4.6 points of that. The rest is mostly that Choptank has always been the slightly easier ship to drive.

- **From 4 to 30 March** she lay at Kingston outer anchorage in water of about 28 °C. Self-polishing paint needs the ship to move. Left still in warm water, it fouls.

- **From her first full day back at sea** she needed more power, and it has stayed that way. Nanticoke had no such stay and shows no such step.

##### Why the two ships look level

The June and July figures are right as read from the logs, and we get the same ones. But the two ships’ numbers are not on the same footing.

Table 4. June and July on the same footing

| **June and July 2026**                         | **Choptank Star** | **Nanticoke Star** | **What it means**                                                 |
|------------------------------------------------|-------------------|--------------------|-------------------------------------------------------------------|
| Shaft power as shown                           | 2,822 kW          | 2,804 kW           | Level                                                             |
| True shaft power                               | 2,935 kW          | 2,804 kW           | Choptank’s new meter reads 3.8% low                               |
| Fuel, tonnes a day                             | 12.4              | 12.4               | Level                                                             |
| Heat in each tonne, MJ/kg                      | 42.8              | 41.5               | Choptank burns gas oil, with 3% more heat per tonne               |
| Power at equal speed and load (model test = 1) | 1.099             | 1.058              | Choptank needs 3.9% more. Without the stator it would be about 9% |

So Choptank is doing slightly worse than the logs suggest, not better. The meter and the fuel both flatter her. The fouling has cost her more than the stator saves.

##### Has it stopped working, come loose, or never worked?

- **Lost or loose? The size does not fit.** If all four fins had gone, power would rise by at most 5%. It rose about 10%.

- **The shaft speed does not fit.** Losing the stator would let the shaft turn 1.4% faster at the same power. Since Kingston it turns 1.3% slower. That is what a fouled hull and propeller do.

- **The timing does not fit.** The change came while the ship was at anchor, not under way. The crew report no vibration and no noise. The welds passed inspection in October 2025.

- **Never what the trial said?** The stator never gave the whole drop seen at the docking. About 16% was the docking as a whole, and 4.6% was the stator. Anyone who quoted the larger figure for the stator was wrong.

##### What to do

1.  **Inspect.** Send a diver at the next port. Photograph the four fins, the propeller and the hull.

2.  **Clean.** If there is growth, clean the hull gently, as the paint maker allows, and polish the propeller. The extra power costs about 1.2 tonnes a day at sea, and about 80 tonnes from 31 March to 31 July.

3.  **Reset the meter** on Choptank Star to 1.1629 kNm per microstrain, the constant on the 2021 sheet. Until then, multiply its torque and power by 1.04.

4.  **Compare on heat, not tonnes,** while the two ships burn different fuels: tonnes times the heat value on the bunker note.

**How to prove us wrong.** After cleaning and the meter reset, Choptank should again need about 5 to 7% less power than Nanticoke at equal speed and load. Two or three voyages will show it. If she stays level after cleaning, with the fins in place, the stator is not doing what we say and we would want to know.

#### Part 3. The six prospects

We quote a saving only where the Choptank Star result carries over: one propeller behind a skeg, fixed pitch, a full hull form, no other device in the flow, and enough engine margin. The stator makes the shaft turn 1.4% slower at the same power. That uses up light running margin, which is how far the propeller turns above the engine’s rated curve at a given power. As a guide we look for at least 4% on a clean ship with the stator fitted.

Table 5. The six ships. Figures in brackets are for our own planning and must not be quoted

|                    | **Pocomoke Star** | **Gulf Meridian**     | **Tangier Merchant** | **Piney Run**    | **Lady Talbot**  | **Lime Kiln Point** |
|--------------------|-------------------|-----------------------|----------------------|------------------|------------------|---------------------|
| Decision           | **Offer**         | **Not as she stands** | **Study first**      | **Do not offer** | **Do not offer** | **Do not offer**    |
| Margin today       | 6.1%              | 1.6%                  | n/a                  | 4.5%             | n/a              | 5.5%                |
| Margin with Osprey | 4.6%              | 0.2%                  | n/a                  | 3.1%             | n/a              | 4.1%                |
| Fuel, t a year     | 2,599             | 3,320                 | 2,496                | 5,269            | 7,977            | 819                 |
| Saving, t a year   | 119               | \(153\)               | –                    | –                | –                | \(38\)              |
| Saving, \$ a year  | \$78,000          | (\$100,000)           | –                    | –                | –                | (\$25,000)          |
| Installed price    | \$312,000         | \$325,000             | \$295,000            | \$468,000        | \$585,000        | \$246,000           |
| Payback, years     | 4.0               | (3.3)                 | –                    | –                | –                | (9.7)               |
| Next docking       | Nov 2026          | Oct 2026              | Mar 2027             | Feb 2027         | Jan 2027         | Dec 2026            |

Fuel is main engine at sea, from the owners’ questionnaires. Payback is price over yearly saving, with no interest. No off-hire, because the stator goes on in a planned docking.

**Pocomoke Star. Offer.** Quote 4.6% (2.2 to 7.0%), 120 tonnes and \$78,000 a year, payback about 4 years. Always give the range with it: 57 to 182 tonnes, \$37,000 to \$119,000, and 2.6 to 8.4 years. Conditions: a fresh power and rpm check before docking, with the torsion meter set-up sheet so we can check its shaft constant, class approval for this hull, and the torsion meter left alone in dock. Any guarantee is limited to 3.0% on the revised Exhibit C.

**Gulf Meridian. Not as she stands.** She looks like a near copy of Choptank, but her shaft turns only 1.6% above the rated curve on a clean hull, against 6.1% for Pocomoke. Osprey would take that to 0.2%. In a head sea the engine would be overloaded. Her chief already says she is slow to make rpm when loaded. Offer Osprey together with a propeller pitch reduction, designed as one job and checked to give at least 4% margin. Do not sign in September without that, even if it means missing the October docking. The bracketed payback leaves out the propeller work.

**Tangier Merchant. Study first.** She holds 145 rpm for the shaft generator and changes pitch instead. Much of Osprey’s effect shows up as a change in rpm, which she cannot make. Our trials say nothing about this case and she has no model tests. Offer a flow calculation of the stern, at 145 rpm and her real pitch. Put no figure with our name on it until that is done. For planning, each 1% saved is worth 25 tonnes and \$16,000 a year, so a five-year payback would need 3.6%. The March 2027 docking leaves time.

**Piney Run. Do not offer.** Her 2019 duct has fins that already turn the water ahead of the propeller, and she has a rudder bulb. There is no separate “rest” for Osprey to get, and the two would share the same space. Tell the owner the two savings do not add. We have no test of the combination.

**Lady Talbot. Do not offer.** Osprey is welded to a stern boss and works on the slow, uneven flow behind a full hull. She is a slim, fast ferry with two open shafts on brackets. The flow there is already fairly even, and at 20.5 knots fixed fins would add drag, noise and a risk of cavitation. The state grant and the large fuel bill do not change that.

**Lime Kiln Point. Do not offer.** The ship suits the stator, but she is at sea only 121 days a year. The saving is about \$25,000 a year against a price of \$246,000. She would be scrapped in 2029, after about three years, with roughly \$170,000 not recovered.

#### Part 4. Exhibit C

##### The figure for the blank: 3.0 percent, for Pocomoke Star only

Our best estimate is 4.6%, but a test on one ship can easily come out a point or two either side. The form refunds 25% of the price (\$78,000 on Pocomoke Star) for each full point of shortfall. With 3.0% guaranteed, the first refund falls due at a measured 2.0%, just below the bottom of our range. For any other ship, leave the blank empty until Engineering has set a figure for her.

Table 6. What each figure would risk, with the revised exhibit

| **Guaranteed saving**         | **2.0%** | **2.5%** | **3.0%** | **3.5%** | **4.0%** | **4.5%** |
|-------------------------------|----------|----------|----------|----------|----------|----------|
| Chance of any refund          | 3%       | 6%       | 9%       | 14%      | 21%      | 29%      |
| Average refund, Pocomoke Star | \$4,000  | \$7,000  | \$11,000 | \$18,000 | \$27,000 | \$40,000 |

These chances assume a spread of 0.7 point between sister ships and 1.4 points in the test. Both are our judgment. They improve once a second ship is measured.

##### Do not sign the form as printed

- **It measures the docking, not the stator.** On Choptank Star it would have credited us with 16%, or 19% with the meter as set. An owner’s engineer will see that. The guarantee would mean nothing.

- **It trusts the ship’s meter.** A meter reset of the size we found, but the other way, would take 4 points off the result. At 25% a point, with 3.0% guaranteed and a true saving of 4.6%, we would hand back half the contract price.

- **It leaves out** current, shallow water and water temperature, and does not say at what speed or load the saving holds.

##### Changes we want

Table 7. Proposed wording

[TABLE]

The speed, displacement and shear modulus in C.1, C.2 and C.4 are for the hull 2211 class. Set them again for any other ship. For Pocomoke Star, C.2 repeats the comparison that gave us 4.6%, so it is the fairest and cheapest test. It needs the consent of Kent Narrows Tankers, who own both ships. Counsel should review the wording before we sign, C.8 above all.

#### Part 5. Justin King’s draft sales sheet

Draft 3 should not be mailed. The description of the product is sound. The performance claims are not.

Table 8. Claim by claim

| **Claim in draft 3**                                                                                                                | **Stands?** | **Why**                                                                                                                                                                                               |
|-------------------------------------------------------------------------------------------------------------------------------------|-------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| “20% less fuel. Proven at sea.”                                                                                                     | No          | The stator saves about 4.6%. The rest of the 20% is dock work and meter error.                                                                                                                        |
| “Four fixed fins ahead of the propeller turn the water against the direction of rotation… Fitted in one dry dock. No moving parts.” | Yes         | Agrees with the dock report. Four fins, welded, fitted in the docking of 15 September to 9 October 2025.                                                                                              |
| “Choptank Star… needed 20% less power at 13 knots after Osprey was fitted. Corrected trial results.”                                | No          | We can reproduce 20%, but only with the new meter uncorrected. The true fall was 16%, and about 12 points of that was hull and propeller work.                                                        |
| “The ship’s log agrees… about 16% fewer tonnes.”                                                                                    | No          | The arithmetic is right (16%), but it compares a fouled ship with a clean one. About 3 points come from the change to gas oil, which has more heat per tonne. It does not confirm the stator’s share. |
| “Pays for itself inside a year.”                                                                                                    | No          | About 4 years on a ship of this size at today’s price. Even at the top of our range it is 2.6 years.                                                                                                  |
| “Same rpm, same load margin. The crew will not notice it is there.”                                                                 | No          | The shaft turns 1.4% slower at the same power, and the engine has less margin. On Gulf Meridian that would matter a great deal.                                                                       |
| “Fits any propeller-driven ship… One propeller or two.”                                                                             | No          | Tested on one ship: single screw, skeg stern, fixed pitch. Four of the six ships on our own list are not suitable or not proven.                                                                      |
| “The saving is the same in year ten as on day one.”                                                                                 | No          | We have ten months on one ship. Fins foul like any part of the hull. “No moving parts” is true.                                                                                                       |

##### Replacement text to paste in

[TABLE]

This text does not name the ships. Ask Kent Narrows Tankers before using their names or logs in a mailing.
