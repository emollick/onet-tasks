# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RZ-26-014\_calculations.xlsx

[Open the file](output/RZ-26-014_calculations.xlsx) · Excel workbook, 1.5 MB

**Sheet: Summary**

| Kittrell Farm RZ-26-014: summary of calculations |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Links to the working sheets. Article 14 tests are live: change an input and the result column changes. |   |   |   |   |   |   |
| Question 1: flooding at Old Statesville Road | Existing | As filed | Filed + offered sewer | Under conditions |   | Where |
| 25-year peak at the bridge (cfs) | 1703.6 | 1770.17 | 1804.67 | 1649.65 |   | Flood |
| 100-year peak at the bridge (cfs) | 2465.4 | 2514.92 | 2567.11 | 2370.82 |   | Flood |
| 10-year water level (ft) | 565.207 | 565.392 | 565.476 | 565.107 |   | Flood |
| 25-year water level (ft) | 566.766 | 567.066 | 567.221 | 566.523 |   | Flood |
| 100-year water level (ft) | 570.029 | 570.202 | 570.385 | 569.683 |   | Flood |
| Homes flooded, 25-year | 1 | 2 | 2 | 1 |   | Houses |
| Homes flooded, 100-year | 6 | 8 | 9 | 5 |   | Houses |
| Section 14.4(a), no increase at any dwelling |   | FAILS | FAILS | Meets |   | Flood, block C |
| Question 2: Blue Hollow Spring | Recorded | + Carver Ridge | As filed + Carver | Field B first, rest on A | Conditions + Carver | Where |
| Worst-month nitrate (mg/L, limit 7.0) | 6.16 | 6.5946 | 8.8879 | 8.0967 | 6.5946 | Nitrate |
| Months above 7.0 in 39 of record | 0 | 0 | 12 | 6 | 0 | Nitrate |
| Section 14.6(a) | Meets | Meets | FAILS | FAILS | Meets | Nitrate |
| Runoff into the swallet, 1.1-inch storm, existing / filed (ac-ft) | 0.2884 |   | 3.8259 |   | 0.2112 | SinkVolumes |
| Runoff into S-4, 1.1-inch storm, existing / filed (ac-ft) | 0.2264 |   | 2.4727 |   | 0.2264 | SinkVolumes |
| Question 3: what the tract can carry | Value |   |   |   |   | Where |
| Field B recognized capacity (gpd) | 66919.1 |   |   |   |   | FieldCap |
| Cap in Condition 1 (gpd) | 66900 |   |   |   |   | Capacity |
| Most homes, with no commercial flow | 267 |   |   |   |   | Capacity |
| Commercial flow left at 255 homes (gpd) | 3169.05 |   |   |   |   | Capacity |
| Homes if all filed commercial flow is served | 179 |   |   |   |   | Capacity |
| Field A limit in the worst month, not recommended (gpd) | 25063.1 |   |   |   |   | Nitrate |
| Sheets |   |   |   |   |   |   |
| Inputs | Every number entered, with its source |   |   |   |   |   |
| Flood, Houses, Timing | Question 1. Built for the Road Department check |   |   |   |   |   |
| SinkVolumes, Nitrate, Recharge, TennbrookBudget | Question 2 |   |   |   |   |   |
| FieldCap, Capacity | Question 3 |   |   |   |   |   |
| Ponds, S\_WQ, S\_2, S\_10, S\_25, S\_100 | Pond tables and the routing for each storm, every 0.1 hour |   |   |   |   |   |
| Daily, NitrateLog, Lysimeters | Source records as received |   |   |   |   |   |
| Blue = entered. Black = formula. Yellow = result quoted in the report. The Timing sheet holds entered results; every other result is a live formula. |   |   |   |   |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Blue = entered value from the source named. Black = formula. Change a blue cell and everything downstream recalculates. |   |   |   |
| Item | Value | Unit | Source or reason |
| Flood routing |   |   |   |
| Time step | 0.1 | hr | File 04, Basis sheet |
| Travel time, Outfall 1 to Old Statesville Road | 12 | min | File 05 header |
| Travel time, Outfall 2 to Old Statesville Road | 18 | min | File 05 header |
| Outfall 1 lag | 2 | steps | Formula |
| Outfall 2 lag | 3 | steps | Formula |
| Creek timing shift (test switch) | 0 | steps | 0 = Road Department timing. +1 moves the creek hydrograph 6 minutes earlier, -1 six minutes later. See Timing sheet. |
| Swallet capacity | 3.5 | cfs | File 07, gauging table, section 4 |
| Kittrell Lane overtopping flow | 352 | cfs | File 03, section 6 |
| DA-2 area | 112 | ac | File 03, Table 2 |
| DA-2 land developed under the conditions | 30 | ac | Condition 4. The rest keeps its existing cover and drainage. |
| Share of DA-2 developed | 0.2679 |   | Developed share takes the filed DA-2 hydrograph and Pond 2, both scaled by this share |
| Release time for DA-1 first-inch cell | 48 | hr | Condition 6 asks for at least 24; 48 matches the filed Pond 1 low-level orifice |
| DA-1 first-inch cell volume | 4.2405 | ac-ft | Whole DA-1 runoff from the 1.1-inch storm, filed hydrograph |
| DA-1 cell release rate | 1.069 | cfs | Formula |
| Fallback Pond 1 outlet (only if the variance is refused) |   |   |   |
| Storage relative to filed Pond 1 | 1.25 | x | 25% larger pond. At 1.00 the only outlets that pass need about 7.9 ft of the 8.0 ft in the filed table. |
| Slot width, 0.5 ft high, invert at depth 1.5 ft | 14 | ft | Search result, rounded |
| Upper weir crest, depth | 5.7 | ft | Search result, rounded |
| Upper weir length | 64 | ft | Search result, rounded |
| Nitrate |   |   |   |
| Pounds per day per (gpm x mg/L) | 0.012 |   | 8.345 lb/Mgal per mg/L x 1440 min / 1,000,000 |
| County limit, monthly average, as N | 7 | mg/L | Article 14, 14.6(a) |
| Kittrell design flow, as filed | 175000 | gpd | File 01: 612 homes x 250 + 22,000 commercial |
| Carver Ridge design flow | 24000 | gpd | File 06, Approvals. Approved, vested to 9/2029, unbuilt, so not yet in the spring record |
| Wynn Tract design flow | 22000 | gpd | File 06. Not heard, so not counted under 14.6(a). Shown for information |
| Field B capacity | 66919.1 | gpd | FieldCap sheet, DW-7 |
| Effluent total nitrogen, conventional plant | 20 | mg/L | File 01 and DW-7 section 6 |
| Effluent total nitrogen, anoxic stage | 9.4 | mg/L | DW-7 section 6, Dry Fork average 2023-2025 |
| Row-crop leaching | 30 | lb/ac/yr | File 01, section 4 (county extension figure) |
| Row crop, DA-1 | 89 | ac | File 03, Table 1 |
| Row crop, DA-2 | 38 | ac | File 03, Table 1 |
| Row crop, DA-3 | 23 | ac | File 03, Table 1 |
| Capacity |   |   |   |
| Flow per dwelling | 250 | gpd | DW-7 section 2 |
| Commercial flow as filed | 22000 | gpd | File 01, section 2 |
| Tennbrook stated break-even | 255 | homes | File 01, section 5, with the commercial land sold |
| Recharge |   |   |   |
| Recharge | 14 | in/yr | File 07, section 1 |
| Average spring discharge (Tennbrook) | 625 | gpm | File 01; the log averages 625 (Daily sheet) |
| Average spring nitrate (Tennbrook) | 4.7 | mg/L | File 01; the log averages 4.7 (NitrateLog sheet) |

**Sheet: Flood**

| Flood results at Old Statesville Road, the outfalls and Kittrell Lane |   |   |   |   |   |
|---|---|---|---|---|---|
| Peaks are read from the storm sheets. Stage by straight-line interpolation in the County bridge rating. |   |   |   |   |   |
| A. Peak flow at the bridge (cfs) | 2-year | 10-year | 25-year | 100-year |   |
| Existing | 614.8 | 1269 | 1703.6 | 2465.4 |   |
| Existing, less what the swallet takes | 611.3 | 1265.5 | 1700.1 | 2461.9 |   |
| As filed (Ponds 1 and 2, DA-3 to S-4) | 654.471 | 1330.78 | 1770.17 | 2514.92 |   |
| Filed plus offered DA-3 storm sewer | 671.117 | 1358.78 | 1804.67 | 2567.11 |   |
| Under the conditions (DA-1 early release, 30 ac of DA-2, DA-3 unbuilt) | 606.249 | 1235.65 | 1649.65 | 2370.82 |   |
| No ponds at all, DA-1 and DA-2 | 660.7 | 1220.1 | 1590.2 | 2287 |   |
| DA-1 early release, DA-2 fully built with Pond 2 as filed | 622.595 | 1260.46 | 1678.84 | 2398.83 |   |
| Fallback: enlarged Pond 1, no variance | 624.26 | 1255.75 | 1686.41 | 2431.64 |   |
| Conditions plus DA-3 storm sewer | 622.673 | 1263.65 | 1684.15 | 2422.46 |   |
| B. Peak water level at the bridge and the loop (ft NAVD88) | 2-year | 10-year | 25-year | 100-year |   |
| Existing | 562.959 | 565.207 | 566.766 | 570.029 |   |
| Existing, less what the swallet takes | 562.945 | 565.197 | 566.75 | 570.017 |   |
| As filed (Ponds 1 and 2, DA-3 to S-4) | 563.118 | 565.392 | 567.066 | 570.202 |   |
| Filed plus offered DA-3 storm sewer | 563.184 | 565.476 | 567.221 | 570.385 |   |
| Under the conditions (DA-1 early release, 30 ac of DA-2, DA-3 unbuilt) | 562.925 | 565.107 | 566.523 | 569.683 |   |
| No ponds at all, DA-1 and DA-2 | 563.143 | 565.06 | 566.266 | 569.348 |   |
| DA-1 early release, DA-2 fully built with Pond 2 as filed | 562.99 | 565.181 | 566.655 | 569.795 |   |
| Fallback: enlarged Pond 1, no variance | 562.997 | 565.167 | 566.689 | 569.911 |   |
| Conditions plus DA-3 storm sewer | 562.991 | 565.191 | 566.679 | 569.879 |   |
| C. Change from existing (cfs) | 2-year | 10-year | 25-year | 100-year | 14.4(a) result, 10/25/100-yr |
| As filed (Ponds 1 and 2, DA-3 to S-4) | 39.6705 | 61.775 | 66.5688 | 49.5163 | FAILS |
| Filed plus offered DA-3 storm sewer | 56.3174 | 89.775 | 101.069 | 101.707 | FAILS |
| Under the conditions (DA-1 early release, 30 ac of DA-2, DA-3 unbuilt) (against existing less swallet) | -5.0508 | -29.8518 | -50.45 | -91.0838 | Meets |
| No ponds at all, DA-1 and DA-2 | 45.9 | -48.9 | -113.4 | -178.4 | Meets |
| DA-1 early release, DA-2 fully built with Pond 2 as filed (against existing less swallet) | 11.2952 | -5.0352 | -21.2552 | -63.0747 | Meets |
| Fallback: enlarged Pond 1, no variance (against existing less swallet) | 12.9595 | -9.7516 | -13.686 | -30.257 | Meets |
| Conditions plus DA-3 storm sewer (against existing less swallet) | 11.373 | -1.8518 | -15.95 | -39.4408 | Meets |
| D. Change in water level (ft) | 2-year | 10-year | 25-year | 100-year |   |
| As filed (Ponds 1 and 2, DA-3 to S-4) | 0.1587 | 0.1853 | 0.2996 | 0.1733 |   |
| Filed plus offered DA-3 storm sewer | 0.2253 | 0.2693 | 0.4548 | 0.356 |   |
| Under the conditions (DA-1 early release, 30 ac of DA-2, DA-3 unbuilt) | -0.0202 | -0.0896 | -0.227 | -0.3334 |   |
| No ponds at all, DA-1 and DA-2 | 0.1836 | -0.1467 | -0.5005 | -0.6809 |   |
| DA-1 early release, DA-2 fully built with Pond 2 as filed | 0.0452 | -0.0151 | -0.0956 | -0.2213 |   |
| Fallback: enlarged Pond 1, no variance | 0.0518 | -0.0293 | -0.0616 | -0.1059 |   |
| Conditions plus DA-3 storm sewer | 0.0455 | -0.0056 | -0.0718 | -0.138 |   |
| E. Outfalls and Kittrell Lane culvert (cfs) | 2-year | 10-year | 25-year | 100-year | Result |
| Outfall 1 existing | 87.2 | 183.3 | 246.3 | 355.9 |   |
| Outfall 1, Pond 1 as filed (this routing) | 78.6085 | 168.279 | 226.178 | 348.191 | Meets 14.3(a) |
| Outfall 1, filed report Table 5 | 79 | 168 | 226 | 348 |   |
| Outfall 1 under the conditions | 261.969 | 433.669 | 541.169 | 724.269 | Exceeds 14.3(a): needs Superintendent variance |
| Outfall 1, fallback Pond 1 | 46.6621 | 67.8882 | 137.743 | 338.109 | Meets 14.3(a) |
| Outfall 2 existing | 82.7 | 175.1 | 235.7 | 341.4 |   |
| Outfall 2, Pond 2 as filed (this routing) | 72.1414 | 150.041 | 200.465 | 309.71 | Meets 14.3(a) |
| Outfall 2, filed report Table 5 | 72 | 150 | 200 | 310 |   |
| Outfall 2 under the conditions | 79.8718 | 167.931 | 226.262 | 332.912 | Meets 14.3(a) |
| Outfall 2, no pond | 245.5 | 401.2 | 498.3 | 663.2 | Tops Kittrell Lane in the 25-year storm: fails 14.4(b) |
| Routing check: largest difference from filed Table 5, cfs | 0.4646 |   |   |   |   |
| Fallback Pond 1: greatest depth, 100-year (ft) | 6.8 |   |   |   |   |
| Storage at 8.0 ft in the fallback (ac-ft); filed is 23.1 | 28.8875 |   |   |   |   |
| Farm share of area draining to the bridge, (DA-1 + DA-2) / (1,500 + DA-1 + DA-2) | 0.1379 |   |   |   | Filed report uses 6% at the creek mouth and skips the downstream check |
| Why the ponds raise the creek: farm flow arriving at the bridge at the hour the creek itself crests |   |   |   |   |   |
| Farm flow (DA-1 + DA-2) when the offsite creek crests (cfs) | 2-year | 10-year | 25-year | 100-year |   |
| Existing | 73 | 140.3 | 183.2 | 256.7 |   |
| As filed | 116.27 | 210.695 | 265.558 | 339.772 |   |
| Under the conditions | 68.0492 | 119.425 | 151.162 | 202.384 |   |
| County bridge rating: flow (cfs) | Stage (ft) |   |   |   |   |
| 0 | 558.2 |   | Road sag (ft) | 571.6 |   |

… (15 more rows in the original file)

**Sheet: Houses**

| Which floors are under water |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Water level less lowest floor, feet. Positive (red) = water above the floor. Levels from the Flood sheet, floors from the County 10/2025 survey. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| House | Structure | Floor (ft) | Counted? | 10-yr Existing | 10-yr As filed | 10-yr Filed + sewer | 10-yr Conditions | 25-yr Existing | 25-yr As filed | 25-yr Filed + sewer | 25-yr Conditions | 100-yr Existing | 100-yr As filed | 100-yr Filed + sewer | 100-yr Conditions |
| 2108 | Dwelling | 571.35 | Yes | -6.143 | -5.9577 | -5.8737 | -6.2431 | -4.5838 | -4.2842 | -4.129 | -4.8266 | -1.3211 | -1.1478 | -0.9651 | -1.6667 |
| 2112 | Dwelling | 570.3 | Yes | -5.093 | -4.9077 | -4.8237 | -5.1931 | -3.5338 | -3.2342 | -3.079 | -3.7766 | -0.2711 | -0.0978 | 0.0849 | -0.6167 |
| 2116 | Dwelling | 569.2 | Yes | -3.993 | -3.8077 | -3.7237 | -4.0931 | -2.4338 | -2.1342 | -1.979 | -2.6766 | 0.8289 | 1.0022 | 1.1849 | 0.4833 |
| 2119 | Barn | 565.9 | No | -0.693 | -0.5077 | -0.4237 | -0.7931 | 0.8662 | 1.1658 | 1.321 | 0.6234 | 4.1289 | 4.3022 | 4.4849 | 3.7833 |
| 2120 | Dwelling | 568.4 | Yes | -3.193 | -3.0077 | -2.9237 | -3.2931 | -1.6338 | -1.3342 | -1.179 | -1.8766 | 1.6289 | 1.8022 | 1.9849 | 1.2833 |
| 2124 | Dwelling | 566.5 | Yes | -1.293 | -1.1077 | -1.0237 | -1.3931 | 0.2662 | 0.5658 | 0.721 | 0.0234 | 3.5289 | 3.7022 | 3.8849 | 3.1833 |
| 2127 | Dwelling | 566.9 | Yes | -1.693 | -1.5077 | -1.4237 | -1.7931 | -0.1338 | 0.1658 | 0.321 | -0.3766 | 3.1289 | 3.3022 | 3.4849 | 2.7833 |
| 2131 | Dwelling | 568 | No | -2.793 | -2.6077 | -2.5237 | -2.8931 | -1.2338 | -0.9342 | -0.779 | -1.4766 | 2.0289 | 2.2022 | 2.3849 | 1.6833 |
| 2132 | Dwelling | 569.6 | Yes | -4.393 | -4.2077 | -4.1237 | -4.4931 | -2.8338 | -2.5342 | -2.379 | -3.0766 | 0.4289 | 0.6022 | 0.7849 | 0.0833 |
| 2138 | Dwelling | 569.9 | Yes | -4.693 | -4.5077 | -4.4237 | -4.7931 | -3.1338 | -2.8342 | -2.679 | -3.3766 | 0.1289 | 0.3022 | 0.4849 | -0.2167 |
| 2141 | Dwelling | 570.08 | Yes | -4.873 | -4.6877 | -4.6037 | -4.9731 | -3.3138 | -3.0142 | -2.859 | -3.5566 | -0.0511 | 0.1222 | 0.3049 | -0.3967 |
| 2144 | Dwelling | 570.12 | Yes | -4.913 | -4.7277 | -4.6437 | -5.0131 | -3.3538 | -3.0542 | -2.899 | -3.5966 | -0.0911 | 0.0822 | 0.2649 | -0.4367 |
| 2150 | Dwelling | 570.6 | Yes | -5.393 | -5.2077 | -5.1237 | -5.4931 | -3.8338 | -3.5342 | -3.379 | -4.0766 | -0.5711 | -0.3978 | -0.2151 | -0.9167 |
| 2153 | Dwelling | 570.95 | Yes | -5.743 | -5.5577 | -5.4737 | -5.8431 | -4.1838 | -3.8842 | -3.729 | -4.4266 | -0.9211 | -0.7478 | -0.5651 | -1.2667 |
| 2160 | Church hall | 571.8 | No | -6.593 | -6.4077 | -6.3237 | -6.6931 | -5.0338 | -4.7342 | -4.579 | -5.2766 | -1.7711 | -1.5978 | -1.4151 | -2.1167 |
| 2164 | Dwelling | 572.4 | Yes | -7.193 | -7.0077 | -6.9237 | -7.2931 | -5.6338 | -5.3342 | -5.179 | -5.8766 | -2.3711 | -2.1978 | -2.0151 | -2.7167 |
| Homes with water above the floor |   |   |   | 0 | 0 | 0 | 0 | 1 | 2 | 2 | 1 | 6 | 8 | 9 | 5 |
| House 2131 was demolished in 1/2026. The barn (2119) and church hall (2160) are not dwellings. The road sag, 571.6 ft, stays dry in every case. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A difference of an inch or two at one floor is inside the error of any creek model. That the level rises, and by about how much, is not in doubt. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Timing**

| How far the result depends on when the creek crests |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Entered values, from re-running this workbook with Inputs!SHIFT set to each step. Change in bridge peak from existing, cfs. Set SHIFT yourself to reproduce any row. |   |   |   |   |   |   |   |   |   |
| Creek crest relative to Road Dept. model | Filed 10-yr | Filed 25-yr | Filed 100-yr | Conditions 10-yr | Conditions 25-yr | Conditions 100-yr | DA-2 fully built 10-yr | DA-2 fully built 25-yr | DA-2 fully built 100-yr |
| 36 min later | 63.6 | 77.2 | 87.3 | 8.4 | 6.9 | -1.5 | 32.4 | 34.8 | 32.5 |
| 30 min later | 68.8 | 81.8 | 91.7 | 6.2 | 1.9 | -7.3 | 31.7 | 31.7 | 28.7 |
| 24 min later | 73.2 | 85.8 | 95.6 | 2.9 | -4 | -13.3 | 29.9 | 29.3 | 24.5 |
| 18 min later | 74.6 | 87.7 | 96 | -2.4 | -8.2 | -20.2 | 26.5 | 26 | 18 |
| 12 min later | 73.9 | 86.7 | 92.2 | -8 | -15.9 | -31.9 | 20.7 | 18 | 5.1 |
| 6 min later | 70.4 | 82.4 | 77.4 | -17.4 | -28.5 | -56.5 | 9.8 | 3.7 | -22.9 |
| As modeled | 61.8 | 66.6 | 49.5 | -29.9 | -50.5 | -91.1 | -5 | -21.3 | -63.1 |
| 6 min earlier | 37.6 | 29.6 | -1.4 | -46.9 | -76 | -130.4 | -31.8 | -62.8 | -123.1 |
| 12 min earlier | 5.9 | -7.6 | -31.3 | -59.6 | -90.3 | -144.2 | -59.3 | -96.7 | -155 |
| 18 min earlier | -18 | -39.7 | -57.2 | -65.5 | -100.1 | -158.4 | -76.4 | -121.4 | -181.4 |
| 24 min earlier | -32.9 | -48.6 | -57.2 | -33.1 | -61.7 | -111.1 | -44 | -76 | -132.1 |
| 30 min earlier | -36.4 | -55.4 | -47.2 | 33.6 | 20 | -5.1 | 22.7 | 5.7 | -27.5 |
| 36 min earlier | -41.8 | -55.4 | -47.2 | 77.8 | 78.8 | 79.2 | 66.9 | 64.5 | 56.8 |
| Filed plan: still raises the peak unless the creek crests 18 minutes or more earlier than modeled. Conditions plan: no increase from 18 minutes later to 24 minutes earlier. |   |   |   |   |   |   |   |   |   |
| With DA-2 fully built as filed, a crest only 6 minutes later than modeled would break the 10- and 25-year limits. That is why Condition 4 limits DA-2 to 30 acres. |   |   |   |   |   |   |   |   |   |

**Sheet: SinkVolumes**

| Runoff reaching the spring through the swallet and sinkhole S-4 |   |   |   |   |   |
|---|---|---|---|---|---|
| Volumes over the 72-hour storm file, ac-ft. The swallet takes the first 3.5 cfs of whatever arrives. |   |   |   |   |   |
| Acre-feet per storm | 1.1 in | 2-year | 10-year | 25-year | 100-year |
| Into the swallet, existing | 0.2884 | 3.6091 | 4.1182 | 4.3388 | 4.6793 |
| Into the swallet, as filed (Pond 2 releases above it) | 3.8259 | 7.3806 | 7.9452 | 8.2355 | 8.6423 |
| Into the swallet, under the conditions | 0.2112 | 3.2241 | 4.0416 | 4.252 | 4.5818 |
| Into S-4, existing | 0.2264 | 7.9711 | 15.7785 | 20.9463 | 30.0702 |
| Into S-4, as filed | 2.4727 | 13.5421 | 22.5083 | 28.1975 | 37.9595 |
| Into S-4, under the conditions | 0.2264 | 7.9711 | 15.7785 | 20.9463 | 30.0702 |
| Swallet: filed as a multiple of existing | 13.2647 | 2.045 | 1.9293 | 1.8981 | 1.8469 |
| S-4: filed as a multiple of existing | 10.9197 | 1.6989 | 1.4265 | 1.3462 | 1.2624 |
| Pond 2 filed peak release, 1.1-inch storm (cfs), against swallet capacity of 3.5 | 1.5194 |   |   |   |   |
| High-turbidity shutdowns in the spring log | Value |   |   |   |   |
| Days raw water was above 15 NTU (plant off) | 22 |   |   |   |   |
| Months of record | 39 |   |   |   |   |
| Days with 1.1 in or more of rain at the plant | 44 |   |   |   |   |
| Back-to-back shutdown days (storage covers about 20 hours) | 5 |   |   |   |   |
| Recharge lost under new pavement and roofs | As filed | Conditions |   |   |   |
| DA-2 impervious (ac): 46% of 112, and the 14 ac cap in Condition 4 | 51.52 | 14 |   |   |   |
| DA-3 impervious (ac): 36% of 86 | 30.96 | 0 |   |   |   |
| Recharge lost (ac-ft/yr) | 96.2267 | 16.3333 |   |   |   |
| Share of the spring's yearly flow | 0.0954 | 0.0162 |   |   |   |
| Simple area x 14 in/yr. Treats all DA-2 and DA-3 as recharge area; drainage from pavement is counted as lost. |   |   |   |   |   |

**Sheet: Nitrate**

| Monthly nitrate at the Blue Hollow intake |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Mixing: (spring flow x spring nitrate + percolate flow x percolate nitrate) / total flow. Monthly averages, mg/L as N. Limit 7.0, Section 14.6(a). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Flow to the recharge area (gpd) |   |   |   |   |   | 0 | 0 | 175000 | 175000 | 175000 | 108081 | 175000 | 71080.9 | 71080.9 | 0 |
| Carver counted (1/0) |   |   |   |   |   | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| Crop credit (lb/day) |   |   |   |   |   | 0 | 0 | 0 | 0 | 5.0137 | 0 | 0 | 0 | 0 | 0 |
| Month | Spring flow (gpm) | Nitrate recorded | Percolate nitrate, 20 mg/L plant | Percolate nitrate, anoxic plant | Drainage | Recorded | + Carver Ridge (approved) | As filed, 175,000 gpd on Field A | As filed + Carver | As filed + Carver, full row-crop credit | Field B full, rest on A, + Carver | As filed with anoxic stage + Carver | 464 homes, anoxic, + Carver | 464 homes, anoxic stage fails, + Carver | Conditions: none on A, + Carver |
| 2023-01-01 | 870.936 | 3.875 | 17.4375 | 8.1145 | 1.055 | 3.875 | 4.1434 | 5.6154 | 5.8198 | 5.4094 | 5.2312 | 4.6442 | 4.3633 | 4.8794 | 4.1434 |
| 2023-02-01 | 956.786 | 3.775 | 16.9286 | 7.8679 | 1.0525 | 3.775 | 4.0118 | 5.3261 | 5.5107 | 5.1321 | 4.9805 | 4.4593 | 4.207 | 4.6657 | 4.0118 |
| 2023-03-01 | 984.355 | 3.64 | 15.7625 | 7.455 | 1.0325 | 3.64 | 3.8483 | 5.0106 | 5.1747 | 4.8045 | 4.7039 | 4.2498 | 4.0229 | 4.4252 | 3.8483 |
| 2023-04-01 | 798.533 | 4.1 | 12.0375 | 5.7584 | 0.9975 | 4.1 | 4.2619 | 5.1462 | 5.2685 | 4.8228 | 4.916 | 4.4556 | 4.3471 | 4.7048 | 4.2619 |
| 2023-05-01 | 712.064 | 4.24 | 9.15 | 4.5933 | 0.9825 | 4.24 | 4.3504 | 4.9451 | 5.0263 | 4.5341 | 4.7916 | 4.3846 | 4.3655 | 4.65 | 4.3504 |
| 2023-06-01 | 556.467 | 4.725 | 7.475 | 3.5804 | 0.9525 | 4.725 | 4.8013 | 5.1985 | 5.2511 | 4.6446 | 5.0982 | 4.5959 | 4.7086 | 5.0042 | 4.8013 |
| 2023-07-01 | 460.193 | 5.0333 | 7.4429 | 3.5157 | 0.935 | 5.0333 | 5.1123 | 5.5105 | 5.5616 | 4.8535 | 5.4118 | 4.8045 | 4.9711 | 5.3183 | 5.1123 |
| 2023-08-01 | 386.903 | 5.36 | 7.9875 | 3.685 | 0.9175 | 5.36 | 5.4599 | 5.9478 | 6.0085 | 5.1961 | 5.8294 | 5.0747 | 5.2803 | 5.7157 | 5.4599 |
| 2023-09-01 | 344.433 | 5.675 | 10.4875 | 5.1546 | 0.955 | 5.675 | 5.8876 | 6.8879 | 7.0082 | 6.1322 | 6.6508 | 5.709 | 5.8028 | 6.4197 | 5.8876 |
| 2023-10-01 | 323.129 | 5.8 | 14.0375 | 6.9909 | 0.98 | 5.8 | 6.1963 | 8.0185 | 8.2329 | 7.3228 | 7.5928 | 6.4027 | 6.2954 | 7.1744 | 6.1963 |
| 2023-11-01 | 376.867 | 5.44 | 15.8125 | 7.7415 | 1.02 | 5.44 | 5.8877 | 8.0073 | 8.2635 | 7.4576 | 7.5029 | 6.3315 | 6.0978 | 7.0126 | 5.8877 |
| 2023-12-01 | 593.193 | 4.525 | 17.325 | 8.4054 | 1.0525 | 4.525 | 4.8926 | 6.7954 | 7.0455 | 6.4805 | 6.3166 | 5.5009 | 5.168 | 5.8673 | 4.8926 |
| 2024-01-01 | 783.161 | 4.08 | 17.4375 | 8.1145 | 1.055 | 4.08 | 4.3733 | 5.9591 | 6.1764 | 5.7272 | 5.549 | 4.8897 | 4.6018 | 5.1711 | 4.3733 |
| 2024-02-01 | 938 | 3.775 | 16.9286 | 7.8679 | 1.0525 | 3.775 | 4.0165 | 5.3534 | 5.5408 | 5.1556 | 5.0024 | 4.4712 | 4.2151 | 4.6823 | 4.0165 |
| 2024-03-01 | 983.613 | 3.725 | 15.7625 | 7.455 | 1.0325 | 3.725 | 3.932 | 5.0869 | 5.25 | 4.8795 | 4.7822 | 4.3245 | 4.1027 | 4.5052 | 3.932 |
| 2024-04-01 | 893.467 | 3.925 | 12.0375 | 5.7584 | 0.9975 | 3.925 | 4.0732 | 4.8942 | 5.0093 | 4.6047 | 4.6786 | 4.2713 | 4.1597 | 4.482 | 4.0732 |
| 2024-05-01 | 745.387 | 4.22 | 9.15 | 4.5933 | 0.9825 | 4.22 | 4.326 | 4.9007 | 4.9797 | 4.506 | 4.7518 | 4.3622 | 4.342 | 4.6147 | 4.326 |
| 2024-06-01 | 560.2 | 4.625 | 7.475 | 3.5804 | 0.9525 | 4.625 | 4.7035 | 5.1131 | 5.1673 | 4.564 | 5.0095 | 4.5156 | 4.6188 | 4.9127 | 4.7035 |
| 2024-07-01 | 426.548 | 5.26 | 7.4429 | 3.5157 | 0.935 | 5.26 | 5.3369 | 5.7192 | 5.7675 | 5.0166 | 5.6254 | 4.9646 | 5.1648 | 5.536 | 5.3369 |
| 2024-08-01 | 334 | 5.775 | 7.9875 | 3.685 | 0.9175 | 5.775 | 5.8719 | 6.3288 | 6.3838 | 5.4781 | 6.2203 | 5.3427 | 5.6209 | 6.1147 | 5.8719 |
| 2024-09-01 | 298.233 | 5.8 | 10.4875 | 5.1546 | 0.955 | 5.8 | 6.0375 | 7.1131 | 7.238 | 6.2679 | 6.8642 | 5.7993 | 5.9223 | 6.6181 | 6.0375 |
| 2024-10-01 | 279.742 | 6.16 | 14.0375 | 6.9909 | 0.98 | 6.16 | 6.5946 | 8.5123 | 8.7297 | 7.7245 | 8.0757 | 6.7083 | 6.6502 | 7.6399 | 6.5946 |
| 2024-11-01 | 321.3 | 5.85 | 15.8125 | 7.7415 | 1.02 | 5.85 | 6.3506 | 8.6235 | 8.8879 | 7.9851 | 8.0967 | 6.7236 | 6.5308 | 7.5764 | 6.3506 |
| 2024-12-01 | 498 | 4.9333 | 17.325 | 8.4054 | 1.0525 | 4.9333 | 5.355 | 7.4656 | 7.7344 | 7.0859 | 6.9454 | 5.9614 | 5.6342 | 6.4508 | 5.355 |
| 2025-01-01 | 834.968 | 4.02 | 17.4375 | 8.1145 | 1.055 | 4.02 | 4.2967 | 5.806 | 6.0146 | 5.5891 | 5.4135 | 4.7958 | 4.5165 | 5.0532 | 4.2967 |
| 2025-02-01 | 986.893 | 3.575 | 16.9286 | 7.8679 | 1.0525 | 3.575 | 3.8082 | 5.1071 | 5.2903 | 4.9217 | 4.7649 | 4.2668 | 4.0079 | 4.4535 | 3.8082 |
| 2025-03-01 | 987.645 | 3.65 | 15.7625 | 7.455 | 1.0325 | 3.65 | 3.8574 | 5.0154 | 5.179 | 4.8098 | 4.7098 | 4.2568 | 4.0311 | 4.4321 | 3.8574 |
| 2025-04-01 | 877.433 | 3.86 | 12.0375 | 5.7584 | 0.9975 | 3.86 | 4.0121 | 4.8526 | 4.9703 | 4.5593 | 4.6322 | 4.2206 | 4.1032 | 4.431 | 4.0121 |
| 2025-05-01 | 673.645 | 4.375 | 9.15 | 4.5933 | 0.9825 | 4.375 | 4.4883 | 5.0939 | 5.176 | 4.6604 | 4.9384 | 4.5038 | 4.4952 | 4.7944 | 4.4883 |
| 2025-06-01 | 522.69 | 4.775 | 7.475 | 3.5804 | 0.9525 | 4.775 | 4.8546 | 5.2645 | 5.3182 | 4.6804 | 5.1617 | 4.6292 | 4.7523 | 5.065 | 4.8546 |
| 2025-07-01 | 433.71 | 5.16 | 7.4429 | 3.5157 | 0.935 | 5.16 | 5.2392 | 5.6339 | 5.684 | 4.9427 | 5.5369 | 4.8913 | 5.0786 | 5.4445 | 5.2392 |
| 2025-08-01 | 383.387 | 5.4 | 7.9875 | 3.685 | 0.9175 | 5.4 | 5.4992 | 5.983 | 6.0431 | 5.2251 | 5.8657 | 5.1027 | 5.3142 | 5.7531 | 5.4992 |
| 2025-09-01 | 338 | 5.65 | 10.4875 | 5.1546 | 0.955 | 5.65 | 5.8676 | 6.8865 | 7.0084 | 6.1205 | 6.6456 | 5.6915 | 5.7838 | 6.4106 | 5.8676 |
| 2025-10-01 | 315.516 | 5.8 | 14.0375 | 6.9909 | 0.98 | 5.8 | 6.2054 | 8.0573 | 8.2739 | 7.3485 | 7.6265 | 6.4129 | 6.3054 | 7.2019 | 6.2054 |
| 2025-11-01 | 364.267 | 5.4 | 15.8125 | 7.7415 | 1.02 | 5.4 | 5.8643 | 8.0437 | 8.3051 | 7.4791 | 7.5278 | 6.3249 | 6.0833 | 7.0248 | 5.8643 |
| 2025-12-01 | 573.871 | 4.625 | 17.325 | 8.4054 | 1.0525 | 4.625 | 5.0017 | 6.9397 | 7.193 | 6.6128 | 6.4538 | 5.6069 | 5.2765 | 5.9968 | 5.0017 |
| 2026-01-01 | 887.129 | 3.8 | 17.4375 | 8.1145 | 1.055 | 3.8 | 4.065 | 5.5221 | 5.7249 | 5.3209 | 5.1413 | 4.5677 | 4.2855 | 4.7929 | 4.065 |
| 2026-02-01 | 930.679 | 3.775 | 16.9286 | 7.8679 | 1.0525 | 3.775 | 4.0183 | 5.3643 | 5.5528 | 5.165 | 5.0112 | 4.4759 | 4.2183 | 4.6889 | 4.0183 |
| 2026-03-01 | 949.645 | 3.775 | 15.7625 | 7.455 | 1.0325 | 3.775 | 3.9884 | 5.1741 | 5.3409 | 4.9588 | 4.8621 | 4.3866 | 4.1619 | 4.5779 | 3.9884 |
| Highest |   |   |   |   |   | 6.16 | 6.5946 | 8.6235 | 8.8879 | 7.9851 | 8.0967 | 6.7236 | 6.6502 | 7.6399 | 6.5946 |
| Months &gt; 7.0 |   |   |   |   |   | 0 | 0 | 8 | 12 | 7 | 6 | 0 | 0 | 6 | 0 |
| Mean flow; flow x nitrate | 627.82 | 2731 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| How much room is left in a drier year than any on record |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Spring flow (gpm) | Nitrate from fit | + Carver | Note |   |   |   |   |   |   |   |   |   |   |   |   |
| 280 | 6.0139 | 6.4561 | Lowest month on record: 280 gpm, October 2024 |   |   |   |   |   |   |   |   |   |   |   |   |
| 260 | 6.1526 | 6.6187 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 240 | 6.3025 | 6.7954 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 220 | 6.4655 | 6.9888 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 200 | 6.644 | 7.2022 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Slope | -1.8726 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Intercept | 16.5658 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean ln(flow) | 6.3548 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Assumes effluent reaches the spring in the month it is applied (dye from Field A peaked at 13 days) and that percolate from Field A and Carver Ridge matches Hollow Fork. The anoxic column assumes the same share of nitrogen passes the root zone at lower strength. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Crop credit in column K is the full annual rate taken in every month, the most favorable case. Column R scales it to the spring's own monthly load. Neither counts new lawn fertilizer. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: TennbrookBudget**

| Tennbrook's nitrogen budget, corrected one step at a time |   |   |   |   |   |
|---|---|---|---|---|---|
| Step | Crop credit (lb/day) | Percolate added (lb/day) | Net (lb/day) | Spring nitrate (mg/L) | What changed |
| 1. As Tennbrook filed it | -12.3288 | 7.3019 | -5.0269 | 3.3744 | Year-round average; all 150 crop acres; 5 mg/L percolate |
| 2. Count only crop land that drains to the spring | -5.0137 | 7.3019 | 2.2882 | 4.19 | 61 acres (DA-2, DA-3). The 89 acres in DA-1 drain to the creek |
| 3. Use measured percolate instead of 75% uptake | -5.0137 | 18.4986 | 13.4849 | 5.4384 | Hollow Fork four-year average |
| 4. Use the worst month, as Section 14.6(a) requires; keep full crop credit |   |   |   | 7.6863 | November 2024: 321 gpm at 5.9 mg/L, percolate 15.8 mg/L |
| 5. Add Carver Ridge, as Section 14.6(a) requires |   |   |   | 7.9851 | Approved, unbuilt, 24,000 gpd |
| 6. Drop the crop credit |   |   |   | 8.8879 | The soil will keep releasing stored nitrogen; timing is unknown |
| Field B water and the creek (for the State permit, not a County limit) |   |   |   |   |   |
| Lowest sampled creek flow at the bridge, 10/16/2024 (cfs) | 0.9 |   |   |   |   |
| Creek nitrate that day (mg/L) | 1.8 |   |   |   |   |
| Field B percolate at 66,900 gpd (cfs) | 0.1035 |   |   |   |   |
| October percolate (mg/L) | 14.0375 |   |   |   |   |
| Creek nitrate after mixing (mg/L) | 3.0623 |   |   |   |   |

**Sheet: Recharge**

| Which approved projects lie in the 2026 recharge area |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Corners from file 07, Table 3. The test counts how many boundary edges lie east of each parcel centroid: an odd count is inside. |   |   |   |   |   |   |   |   |   |   |
| Corner | Easting | Northing |   |   |   |   |   |   |   |   |
| 1 | 1912330 | 612180 |   | Area (ac) | 895.468 | Fisher report: 895 |   |   |   |   |
| 2 | 1912330 | 613080 |   |   |   |   |   |   |   |   |
| 3 | 1913500 | 613180 |   |   |   |   |   |   |   |   |
| 4 | 1914430 | 613290 |   |   |   |   |   |   |   |   |
| 5 | 1914480 | 614600 |   |   |   |   |   |   |   |   |
| 6 | 1914560 | 615700 |   |   |   |   |   |   |   |   |
| 7 | 1915500 | 616850 |   |   |   |   |   |   |   |   |
| 8 | 1917600 | 617050 |   |   |   |   |   |   |   |   |
| 9 | 1919500 | 616000 |   |   |   |   |   |   |   |   |
| 10 | 1920700 | 614100 |   |   |   |   |   |   |   |   |
| 11 | 1920560 | 612650 |   |   |   |   |   |   |   |   |
| 12 | 1919500 | 611100 |   |   |   |   |   |   |   |   |
| 13 | 1918300 | 609900 |   |   |   |   |   |   |   |   |
| 14 | 1916700 | 609750 |   |   |   |   |   |   |   |   |
| 15 | 1915300 | 610500 |   |   |   |   |   |   |   |   |
| 16 | 1913700 | 611600 |   |   |   |   |   |   |   |   |
| 1 | 1912330 | 612180 |   |   |   |   |   |   |   |   |
| Case | Project | Type | Status | Easting | Northing | Wastewater | Flow (gpd) | In recharge area? | Counts as approved, not yet in record? | Reason |
| RZ-08-003 | Blue Hollow Farms | Residential | Built out 2014 | 1918400 | 614900 | Individual septic | 12300 | Yes | No | Built 2014, so already in the spring record |
| SP-17-021 | Statesville Crossing | Commercial | Built | 1907200 | 606800 | MCWWA sewer | 3800 | No | No | Outside the recharge area |
| RZ-19-006 | Hobbs Landing | Residential | Built out 2023 | 1905800 | 615900 | On-site drip | 18500 | No | No | Outside the recharge area |
| SD-20-011 | Pruitt Estates | Residential | Expired 6/9/2023, no extension | 1916600 | 615800 | On-site drip | 15000 | Yes | No | Approval expired 6/9/2023 |
| RZ-21-004 | Sadler Meadows Ph 1 | Residential | Built, 58 of 64 occupied | 1909100 | 618100 | On-site drip | 16000 | No | No | Outside the recharge area |
| RZ-21-019 | Ransom Equipment Yard | Industrial | Built | 1921900 | 607900 | Individual septic | 600 | No | No | Outside the recharge area |
| SD-22-007 | Tarpley Hill | Residential | Under construction | 1923200 | 615300 | Individual septic | 6600 | No | No | Outside the recharge area |
| RZ-22-015 | Statesville Road Storage | Commercial | Built | 1908300 | 607600 |   | 0 | No | No | Outside the recharge area |
| SD-23-002 | Cobb Hollow | Residential | Under construction | 1924400 | 610100 | MCWWA sewer | 8750 | No | No | Outside the recharge area |
| RZ-23-009 | Laycock Retail | Commercial | Approved, no permits pulled | 1919050 | 611300 | MCWWA sewer | 2750 | Yes | No | On Authority sewer: no effluent to ground |
| RZ-23-013 | Sadler Meadows Ph 2 | Residential | Approved, no permits pulled | 1909500 | 619200 | On-site drip | 30000 | No | No | Outside the recharge area |
| SD-24-008 | Carver Ridge | Residential | Approved, vested to 9/2029, no permits pulled | 1917650 | 610500 | On-site drip | 24000 | Yes | Yes | Approved, vested, not built: add it |
| RZ-24-016 | Old Mill Marina Storage | Commercial | Approved, no permits pulled | 1903200 | 611100 |   | 0 | No | No | Outside the recharge area |
| SD-25-003 | Vantrease Place | Residential | Approved, grading | 1906900 | 612900 | Individual septic | 5400 | No | No | Outside the recharge area |
| RZ-25-010 | Eastgate Church | Institutional | Approved, no permits pulled | 1925100 | 612600 | Individual septic | 1500 | No | No | Outside the recharge area |
| RZ-26-006 | Wynn Tract | Residential | Under staff review, not heard | 1915900 | 611100 | On-site drip | 22000 | Yes | No | Not heard. Would count if approved |
| RZ-26-014 | Kittrell Farm | Mixed use | Commission 5/12/2026 | 1914100 | 613700 | On-site drip | 175000 | No | No | This application. Centroid is in DA-1 near the line; DA-2, DA-3 and Field A are inside |
|   |   |   |   |   |   | Flow counted under 14.6(a) (gpd) | 24000 |   |   |   |

**Sheet: FieldCap**

| Drip field capacity under Authority Standard DW-7 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each soil unit is tested against DW-7 section 3 and loaded from section 4. Half the total is recognized because primary and reserve are not yet divided (section 5). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit | Area (ac) | Texture | Structure | Rock (in) | Slope (%) | To sinkhole (ft) | To stream (ft) | Counts? | Rate (gpd/sf) | Slope factor | Capacity (gpd) | Why not, or remark | DW-7 limits |   |
| B-1 | 5.2 | Silty clay loam | Moderate subangular blocky | 34 | 9 | 310 | 690 | Yes | 0.15 | 1 | 33976.8 |   | Minimum depth to rock (in) | 24 |
| B-2 | 3.9 | Silty clay loam | Moderate subangular blocky | 31 | 13 | 190 | 880 | Yes | 0.15 | 1 | 25482.6 |   | Maximum slope (%) | 25 |
| B-3 | 4.4 | Silty clay | Moderate subangular blocky | 29 | 12 | 260 | 540 | Yes | 0.1 | 1 | 19166.4 |   | Minimum distance to sinkhole rim or stream (ft) | 100 |
| B-4 | 2.1 | Silty clay loam | Moderate subangular blocky | 19 | 10 | 220 | 610 | No | 0.15 | 1 | 0 | Rock at 19 in. Ledges | Slope above which rate is cut (%) | 15 |
| B-5 | 3.3 | Silt loam | Moderate subangular blocky | 37 | 7 | 420 | 1050 | Yes | 0.2 | 1 | 28749.6 |   | Slope factor | 0.75 |
| B-6 | 1.6 | Silty clay loam | Moderate subangular blocky | 33 | 8 | 40 | 570 | No | 0.15 | 1 | 0 | 40 ft from the rim of S-9 | Silt loam (gpd/sf) | 0.2 |
| B-7 | 3.6 | Silty clay | Moderate subangular blocky | 27 | 18 | 380 | 430 | Yes | 0.1 | 0.75 | 11761.2 |   | Silty clay loam (gpd/sf) | 0.15 |
| B-8 | 2.7 | Silty clay | Massive | 30 | 6 | 510 | 720 | No | 0.1 | 1 | 0 | Massive structure. Perched water | Silty clay (gpd/sf) | 0.1 |
| B-9 | 1.9 | Silty clay loam | Moderate subangular blocky | 28 | 31 | 470 | 350 | No | 0.15 | 0.75 | 0 | Slope 31%. Bluff edge |   |   |
| B-10 | 3 | Silty clay loam | Moderate subangular blocky | 30 | 17 | 350 | 610 | Yes | 0.15 | 0.75 | 14701.5 |   |   |   |
| Field B, computed capacity of units that count |   |   |   |   |   |   |   |   |   |   | 133838 |   |   |   |
| Field B, capacity recognized (half held as reserve) |   |   |   |   |   |   |   |   |   |   | 66919.1 |   |   |   |
| Unit | Area (ac) | Texture | Structure | Rock (in) | Slope (%) | To sinkhole (ft) | To stream (ft) | Counts? | Rate (gpd/sf) | Slope factor | Capacity (gpd) | Why not, or remark |   |   |
| A-1 | 10.1 | Silt loam | Moderate subangular blocky | 44 | 6 | 420 | &gt;1000 | Yes | 0.2 | 1 | 87991.2 |   |   |   |
| A-2 | 8.1 | Silt loam | Moderate subangular blocky | 40 | 8 | 610 | &gt;1000 | Yes | 0.2 | 1 | 70567.2 |   |   |   |
| A-3 | 7.2 | Silt loam | Strong granular | 48 | 4 | 880 | &gt;1000 | Yes | 0.2 | 1 | 62726.4 |   |   |   |
| A-4 | 5.3 | Silt loam | Moderate subangular blocky | 38 | 11 | 740 | &gt;1000 | Yes | 0.2 | 1 | 46173.6 |   |   |   |
| A-5 | 6.6 | Silt loam | Moderate subangular blocky | 36 | 9 | 530 | &gt;1000 | Yes | 0.2 | 1 | 57499.2 | Chert 20% |   |   |
| A-6 | 4.1 | Silty clay loam | Moderate subangular blocky | 33 | 12 | 450 | &gt;1000 | Yes | 0.15 | 1 | 26789.4 |   |   |   |
| A-7 | 2.2 | Silt loam | Weak platy | 30 | 5 | 390 | &gt;1000 | No | 0.2 | 1 | 0 | Weak platy structure. Old haul road |   |   |
| Field A, computed capacity of units that count |   |   |   |   |   |   |   |   |   |   | 351747 |   |   |   |
| Field A, capacity recognized (half held as reserve) |   |   |   |   |   |   |   |   |   |   | 175874 |   |   |   |
| Tennbrook claim for Field B: 31.7 ac x 0.15 gpd/sf, no exclusions, no reserve |   |   |   |   |   |   |   |   |   |   | 207128 |   |   |   |
| Acres of Field B that count |   |   |   |   |   |   |   |   |   |   | 23.4 |   |   |   |
| Filed design flow |   |   |   |   |   |   |   |   |   |   | 175000 |   |   |   |
| Share of filed flow Field B can take |   |   |   |   |   |   |   |   |   |   | 0.3824 |   |   |   |
| Field A passes DW-7 for 175,000 gpd with almost nothing to spare. Soil is not what stops Field A. The nitrate limit at the spring is. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Capacity**

| Homes the tract can carry |   |   |   |   |
|---|---|---|---|---|
| Every 1,000 gpd given to the commercial land takes four homes. |   |   |   |   |
| Field B only (recommended) | Commercial flow (gpd) | Left for homes (gpd) | Homes | Note |
| No commercial flow | 0 | 66919.1 | 267 | Ceiling used in Condition 1 |
| Homes at Tennbrook's stated break-even | 3169.05 | 63750 | 255 | Commercial flow left over at 255 homes |
| 248 homes, all of DA-1 as drawn | 4919.05 | 62000 | 248 | Commercial flow left over |
| Commercial pro rata for C-2 only (21,000 of 88,800 sq ft) | 5202.7 | 61716.3 | 246 | Assumes flow follows floor area |
| All commercial flow as filed | 22000 | 44919.1 | 179 |   |
| Field B capacity (gpd) | 66919.1 |   |   |   |
| Rounded down for the resolution (gpd) | 66900 |   |   |   |
| Flow at 255 homes (gpd) | 63750 |   |   |   |
| Left for commercial at 255 homes (gpd) | 3169.05 |   |   |   |
| Homes as filed | 612 |   |   |   |
| Ceilings that are not recommended now | Flow (gpd) | Homes, no commercial |   |   |
| Field A limit in the worst month, conventional plant, after Carver Ridge | 25063.1 | 100 |   |   |
| Field B plus that Field A limit | 91982.1 | 367 |   |   |
| If Wynn Tract (22,000 gpd) were approved first, Field A limit left | 3063.09 | 12 |   |   |
| 464 homes (DA-1 and DA-2 pods) plus commercial | 138000 | 464 |   |   |
| of which Field A would have to take | 71080.9 |   |   | See Nitrate sheet: passes only with an anoxic stage that never fails |

**Sheet: Ponds**

| Pond stage, storage and discharge |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Filed tables from file 04 with the storage-indication term 2S/dt + O added. Fallback outlet at right. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pond 1 as filed |   |   |   |   |   | Pond 2 as filed |   |   |   |   |   | Pond 1 fallback outlet (slot + upper weir) |   |   |   |
| Elev (ft) | Depth (ft) | Storage (ac-ft) | Discharge (cfs) | 2S/dt+O (cfs) | Slope dO/d(ind) | Elev (ft) | Depth (ft) | Storage (ac-ft) | Discharge (cfs) | 2S/dt+O (cfs) | Slope dO/d(ind) | Depth (ft) | Storage (ac-ft) | Discharge (cfs) | 2S/dt+O (cfs) |
| 584 | 0 | 0 | 0 | 0 | 0.0028 | 588 | 0 | 0 | 0 | 0 | 0.0027 | 0 | 0 | 0 | 0 |
| 584.5 | 0.5 | 1.17 | 0.8 | 283.94 | 0.0024 | 588.5 | 0.5 | 1.06 | 0.7 | 257.22 | 0.0022 | 0.1 | 0.2925 | 0.16 | 70.945 |
| 585 | 1 | 2.37 | 1.5 | 575.04 | 0.0013 | 589 | 1 | 2.16 | 1.3 | 524.02 | 0.0015 | 0.2 | 0.585 | 0.32 | 141.89 |
| 585.5 | 1.5 | 3.61 | 1.9 | 875.52 | 0.0254 | 589.5 | 1.5 | 3.28 | 1.7 | 795.46 | 0.0243 | 0.3 | 0.8775 | 0.48 | 212.835 |
| 586 | 2 | 4.88 | 9.9 | 1190.86 | 0.0432 | 590 | 2 | 4.44 | 8.7 | 1083.18 | 0.0422 | 0.4 | 1.17 | 0.64 | 283.78 |
| 586.5 | 2.5 | 6.19 | 24.2 | 1522.18 | 0.054 | 590.5 | 2.5 | 5.63 | 21.4 | 1383.86 | 0.0523 | 0.5 | 1.4625 | 0.8 | 354.725 |
| 587 | 3 | 7.53 | 42.7 | 1864.96 | 0.061 | 591 | 3 | 6.85 | 37.7 | 1695.4 | 0.0592 | 0.6 | 1.7625 | 0.94 | 427.465 |
| 587.5 | 3.5 | 8.91 | 64.4 | 2220.62 | 0.0664 | 591.5 | 3.5 | 8.11 | 56.9 | 2019.52 | 0.065 | 0.7 | 2.0625 | 1.08 | 500.205 |
| 588 | 4 | 10.34 | 89 | 2591.28 | 0.0719 | 592 | 4 | 9.4 | 78.6 | 2353.4 | 0.0694 | 0.8 | 2.3625 | 1.22 | 572.945 |
| 588.5 | 4.5 | 11.79 | 116.2 | 2969.38 | 0.0754 | 592.5 | 4.5 | 10.73 | 102.6 | 2699.26 | 0.0735 | 0.9 | 2.6625 | 1.36 | 645.685 |
| 589 | 5 | 13.29 | 145.8 | 3361.98 | 0.0784 | 593 | 5 | 12.09 | 128.7 | 3054.48 | 0.0763 | 1 | 2.9625 | 1.5 | 718.425 |
| 589.5 | 5.5 | 14.83 | 177.5 | 3766.36 | 0.0815 | 593.5 | 5.5 | 13.49 | 156.7 | 3421.28 | 0.0788 | 1.1 | 3.2725 | 1.58 | 793.525 |
| 590 | 6 | 16.4 | 211.2 | 4180 | 0.1017 | 594 | 6 | 14.93 | 186.5 | 3799.56 | 0.0993 | 1.2 | 3.5825 | 1.66 | 868.625 |
| 590.5 | 6.5 | 18.02 | 255.6 | 4616.44 | 0.1175 | 594.5 | 6.5 | 16.4 | 225.7 | 4194.5 | 0.1151 | 1.3 | 3.8925 | 1.74 | 943.725 |
| 591 | 7 | 19.68 | 309.1 | 5071.66 | 0.1278 | 595 | 7 | 17.9 | 272.9 | 4604.7 | 0.1236 | 1.4 | 4.2025 | 1.82 | 1018.83 |
| 591.5 | 7.5 | 21.37 | 369 | 5540.54 | 0.1344 | 595.5 | 7.5 | 19.45 | 325.8 | 5032.7 | 0.1313 | 1.5 | 4.5125 | 1.9 | 1093.92 |
| 592 | 8 | 23.11 | 434.4 | 6027.02 |   | 596 | 8 | 21.03 | 383.6 | 5472.86 |   | 1.6 | 4.83 | 3.338 | 1172.2 |
|   |   |   |   |   |   |   |   |   |   |   |   | 1.7 | 5.1475 | 5.913 | 1251.61 |
|   |   |   |   |   |   |   |   |   |   |   |   | 1.8 | 5.465 | 9.2281 | 1331.76 |
| Filed outlets: low-level orifice, 7.0 ft weir at depth 1.5 ft, 8.0 ft riser weir at 6.0 ft. C = 0.60 orifice, 3.1 weir (file 04). |   |   |   |   |   |   |   |   |   |   |   | 1.9 | 5.7825 | 13.1417 | 1412.51 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2 | 6.1 | 19.0803 | 1495.28 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2.1 | 6.4275 | 22.2224 | 1577.68 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2.2 | 6.755 | 24.9466 | 1659.66 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2.3 | 7.0825 | 27.3873 | 1741.35 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2.4 | 7.41 | 29.6193 | 1822.84 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2.5 | 7.7375 | 31.6892 | 1904.16 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2.6 | 8.0725 | 33.6412 | 1987.19 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2.7 | 8.4075 | 35.4852 | 2070.1 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2.8 | 8.7425 | 37.2379 | 2152.92 |
|   |   |   |   |   |   |   |   |   |   |   |   | 2.9 | 9.0775 | 38.9121 | 2235.67 |
|   |   |   |   |   |   |   |   |   |   |   |   | 3 | 9.4125 | 40.5177 | 2318.34 |
|   |   |   |   |   |   |   |   |   |   |   |   | 3.1 | 9.7575 | 42.0338 | 2403.35 |
|   |   |   |   |   |   |   |   |   |   |   |   | 3.2 | 10.1025 | 43.496 | 2488.3 |
|   |   |   |   |   |   |   |   |   |   |   |   | 3.3 | 10.4475 | 44.9099 | 2573.2 |
|   |   |   |   |   |   |   |   |   |   |   |   | 3.4 | 10.7925 | 46.2801 | 2658.07 |
|   |   |   |   |   |   |   |   |   |   |   |   | 3.5 | 11.1375 | 47.6104 | 2742.89 |
|   |   |   |   |   |   |   |   |   |   |   |   | 3.6 | 11.495 | 48.9067 | 2830.7 |
|   |   |   |   |   |   |   |   |   |   |   |   | 3.7 | 11.8525 | 50.1694 | 2918.47 |
|   |   |   |   |   |   |   |   |   |   |   |   | 3.8 | 12.21 | 51.4012 | 3006.22 |
|   |   |   |   |   |   |   |   |   |   |   |   | 3.9 | 12.5675 | 52.6042 | 3093.94 |
|   |   |   |   |   |   |   |   |   |   |   |   | 4 | 12.925 | 53.7805 | 3181.63 |
|   |   |   |   |   |   |   |   |   |   |   |   | 4.1 | 13.2875 | 54.9358 | 3270.51 |
|   |   |   |   |   |   |   |   |   |   |   |   | 4.2 | 13.65 | 56.0677 | 3359.37 |
|   |   |   |   |   |   |   |   |   |   |   |   | 4.3 | 14.0125 | 57.1777 | 3448.2 |
|   |   |   |   |   |   |   |   |   |   |   |   | 4.4 | 14.375 | 58.2669 | 3537.02 |
|   |   |   |   |   |   |   |   |   |   |   |   | 4.5 | 14.7375 | 59.3366 | 3625.81 |
|   |   |   |   |   |   |   |   |   |   |   |   | 4.6 | 15.1125 | 60.3972 | 3717.62 |
|   |   |   |   |   |   |   |   |   |   |   |   | 4.7 | 15.4875 | 61.4403 | 3809.42 |
|   |   |   |   |   |   |   |   |   |   |   |   | 4.8 | 15.8625 | 62.4667 | 3901.19 |
|   |   |   |   |   |   |   |   |   |   |   |   | 4.9 | 16.2375 | 63.4773 | 3992.95 |
|   |   |   |   |   |   |   |   |   |   |   |   | 5 | 16.6125 | 64.4728 | 4084.7 |
|   |   |   |   |   |   |   |   |   |   |   |   | 5.1 | 16.9975 | 65.4384 | 4178.83 |
|   |   |   |   |   |   |   |   |   |   |   |   | 5.2 | 17.3825 | 66.3903 | 4272.96 |
|   |   |   |   |   |   |   |   |   |   |   |   | 5.3 | 17.7675 | 67.329 | 4367.06 |
|   |   |   |   |   |   |   |   |   |   |   |   | 5.4 | 18.1525 | 68.2551 | 4461.16 |
|   |   |   |   |   |   |   |   |   |   |   |   | 5.5 | 18.5375 | 69.1691 | 4555.24 |

… (25 more rows and more columns in the original file)

… (8 more sheets in the original file: S\_WQ, S\_2, S\_10, S\_25, S\_100, Daily, NitrateLog, Lysimeters)

## RZ-26-014\_water\_impact\_assessment.docx

[Open the file](output/RZ-26-014_water_impact_assessment.docx) · Word document, 488 KB

To: Gloria Griffin, Planning Director, Maddox County, for the Planning Commission hearing of May 12, 2026  
From: Environmental Engineering, Middle Cumberland Water and Wastewater Authority (contact: Kenneth Mills)  
Packet date: April 24, 2026

[TABLE]

**1. Flooding.** As filed, the project makes it worse. In the 25-year storm the water at the houses rises 0.30 foot and enters two homes instead of one. In the 100-year storm it rises 0.17 foot and enters eight homes instead of six. Section 14.4(a) forbids any increase, and no one can vary it. Under the conditions the water drops below today’s level in all three storms the section covers.

**2. Blue Hollow Spring.** As filed, nitrate would reach 8.9 mg/L in the worst month. The County limit is 7.0. Had the project been in place since January 2023, 12 of the 39 months would have been over. Parking-lot runoff and any fuel spill would also reach the spring in about a day. Under the conditions no project sewage goes to the spring.

**3. What the tract can carry.** Field B can take 66,900 gallons of sewage a day. That is 267 homes with no commercial flow, or 255 homes and 3,150 gallons a day of commercial. Of Tennbrook’s four offers, accept Field B up to that figure, the sinkhole fencing and the fertilizer limit. Do not accept the DA-3 storm sewer.

**One rule has to bend.** Section 14.3(a), peak flow at the property line, at Outfall 1 only. The County Road Superintendent has to sign, in writing and with reasons, under Section 14.3(b). Holding that water back is what raises the creek at the houses (Section 4).

Table 1. The main tests

| **Test**                                 | **Limit**      | **As filed** | **Filed, with Tennbrook’s offers** | **Under the conditions** |
|------------------------------------------|----------------|--------------|------------------------------------|--------------------------|
| 25-year water level at the houses (ft)   | 566.77 (today) | **567.07**   | **567.22**                         | 566.52                   |
| 100-year water level at the houses (ft)  | 570.03 (today) | **570.20**   | **570.38**                         | 569.68                   |
| Homes flooded, 25-year / 100-year        | 1 / 6 (today)  | **2 / 8**    | **2 / 9**                          | 1 / 5                    |
| Worst-month nitrate at the spring (mg/L) | 7.0            | **8.9**      | **8.1**                            | 6.6\*                    |
| Homes                                    |                | 612          | 612                                | 267 at most              |

\* All of the rise above the 6.2 on record comes from Carver Ridge, which is already approved. The farm adds no sewage to it.

#### 1. Flooding at the Old Statesville Road houses

Tennbrook’s report compares peaks at the property line and stops there. At that line its figures are right. We re-ran both ponds and matched its Table 5 within 0.5 cubic foot per second (cfs). But the houses sit 0.9 mile downstream, where the farm’s water joins runoff from 1,500 other acres. We added the farm’s flows, in 6-minute steps, to the Road Department’s creek model.

The creek crests about 13.2 hours into the storm. Today most of the farm’s water is already past the bridge by then. The ponds hold that water back and release it under the crest. In the 25-year storm the farm’s share at that moment goes from 183 cfs to 266 cfs. The peak leaving the farm is lower, and the peak at the houses is higher.

Figure 1. 25-year storm at the Old Statesville Road bridge

(picture: Two charts. Left: farm flow at the bridge is early under the conditions and late as filed. Right: combined peak is 1,704 cfs today, 1,770 as filed, 1,650 under the conditions.)

Table 2. Peak flow, water level and homes with water above the floor

[TABLE]

As filed, the homes newly flooded are 2127 in the 25-year storm, and 2141 and 2144 in the 100-year storm. The DA-3 storm sewer adds 2112. These counts leave out house 2131, which the County has removed, the barn and the church hall. An inch or two at one floor is inside the error of any creek model. The direction of the change is not.

**What works.** DA-1 drains straight to the creek at Outfall 1. If Pond 1 catches only the first inch of rain and lets the rest go at once, that water passes the houses before the creek crests. DA-2 cannot be treated the same way, because without a pond it would top Kittrell Lane in the 25-year storm (498 cfs against 352). So DA-2 keeps a pond, and Condition 4 keeps its developed area to 30 acres.

**How firm this is.** The result holds if the creek crests up to 18 minutes later or 24 minutes earlier than modeled. If all of DA-2 were built as filed, a crest just 6 minutes later would break the rule. The filed plan raises the peak unless the creek crests 18 minutes or more earlier than modeled.

#### 2. Blue Hollow Spring

The spring serves 1,940 connections and has no second source. Nothing at the plant removes nitrate. Keith Fisher’s 2026 dye tracing more than doubled the known recharge area, the land that feeds the spring, from 428 to 895 acres. Section 14.6(c) says the best current information governs, so this assessment uses the new area. It takes in Field A and DA-3, and nearly all of DA-2. Field B drains west to the creek.

Figure 2. Where the farm’s water goes. Red triangles are dye traces, with first arrival at the spring

(picture: Map of the Kittrell tract and the 895-acre recharge area. Traces from Field A, sinkhole S-4, the swallet and Carver Ridge reach Blue Hollow Spring. The trace beside Field B reaches Mill Seep on Burnt Mill Creek.)

##### Nitrate

Tennbrook’s nitrogen budget shows the spring improving, to 3.4 mg/L. Four corrections reverse that:

- **Crop land.** It takes credit for retiring 150 acres of row crop. Only 61 of those acres drain to the spring.

- **Grass uptake.** It assumes grass takes up 75 percent of the nitrogen, leaving 5 mg/L. At our Hollow Fork field, on the same soil at the same loading, the water leaving the root zone averaged 12.7 mg/L over four years and ran 14 to 16 in October and November.

- **Averages.** It uses the spring’s yearly average. The rule is written for any calendar month. In October 2024 the spring ran at 280 gallons a minute, under half its average, with nitrate already at 6.2.

- **Other projects.** The rule counts approved development. Carver Ridge, 96 homes in the recharge area, is approved and not yet built. It brings the worst month to 6.6.

With those corrections the filed plan reaches 8.9 mg/L. Give Tennbrook full credit for the retired crop land and it is still 8.0. Under the conditions, taking row crop off DA-2 and DA-3 could bring the worst month down from 6.6 to about 5.7. We have not counted on that.

Figure 3. Monthly nitrate at the spring intake, January 2023 to March 2026

(picture: Line chart. Recorded nitrate peaks near 6 each fall. With Carver Ridge it peaks at 6.6. With Tennbrook as filed it passes the 7.0 limit each fall and peaks at 8.9.)

##### Storm runoff and fuel

Kittrell Branch runs over a swallet, an opening in the stream bed that takes the first 3.5 cfs and sends it to the spring in 26 hours. Pond 2 would release its first-inch water just above it, at 1.5 cfs. All of it would go to the spring. In a 1.1-inch storm, the runoff entering the swallet would go from 0.3 to 3.8 acre-feet. The infiltration basin at sinkhole S-4 does the same thing in DA-3: 0.2 to 2.5 acre-feet, with a 19-hour trip. Both put pollutants into a public supply, which Section 14.6(b) prohibits.

The plant already shut down for high turbidity on 22 days in 39 months. Stored water lasts about 20 hours. The fuel parcel (C-3) would put 40,000 gallons of underground storage in the recharge area, with canopy drains to Pond 2 and so to the swallet. The plant is not built to remove dissolved gasoline. The Commission can refuse the use under Section 14.7, and should.

The filed pavement and roofs would also cut recharge by about 96 acre-feet a year, close to a tenth of the spring’s flow. The limits in Conditions 3 and 4 hold that to about 16.

#### 3. What the tract can carry

**Field B sets the number.** Tennbrook gives Field B 207,000 gallons a day. That counts all 31.7 acres and no reserve. Under our Standard DW-7, four of the ten soil units do not count: B-4 is too shallow, B-6 is 40 feet from a sinkhole rim, B-8 is massive clay, and B-9 is too steep. The remaining 23.4 acres, with half held in reserve, take 66,900 gallons a day. Homes and shops share that figure, and every 1,000 gallons of commercial flow takes four homes. DA-1 holds 248 homes as drawn, so the other 19 can go in DA-2.

Table 3. Choices the Commission may hear about

| **Plan**                                                 | **Homes**                                                                    | **Worst-month nitrate (limit 7.0)**                  | **Flooding**                                           | **Our view**                      |
|----------------------------------------------------------|------------------------------------------------------------------------------|------------------------------------------------------|--------------------------------------------------------|-----------------------------------|
| **Field B only, under the conditions**                   | **267 with no commercial flow; 255 with 3,150 gpd; 179 with all 22,000 gpd** | **6.6, all from Carver Ridge and what is there now** | **Lower than today**                                   | **Recommended**                   |
| Field B plus 25,000 gpd on Field A                       | 367                                                                          | 7.0                                                  | Passes, with less margin                               | No margin. One dry fall breaks it |
| 464 homes and commercial, with advanced nitrogen removal | 464                                                                          | 6.7; 7.6 if the process fails                        | Fails if the creek crests 6 minutes later than modeled | Not now. See Condition 13         |
| 612 homes on Field A, with advanced nitrogen removal     | 612                                                                          | 6.7; 8.9 if the process fails                        | Fails as filed and with the DA-3 storm sewer           | No                                |

Advanced nitrogen removal is the anoxic stage in DW-7. It averages 9.4 mg/L at our Dry Fork plant against 20 for a standard plant. It is the only route to a larger count, and Tennbrook has not offered it. With one spring and no backup, we would not rest the supply on it before there are records from this site.

Tennbrook puts its own break-even at 255 homes with the commercial land sold. We have not checked that figure, and losing the fuel parcel may change it.

Table 4. Tennbrook’s four offered changes

| **Offer**                                                | **Answer**               | **Why**                                                                                                                                                                                                                    |
|----------------------------------------------------------|--------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Field B in place of Field A, in whole or in part         | Accept, up to 66,900 gpd | It takes 38 percent of the filed flow. With the rest on Field A, nitrate still reaches 8.1.                                                                                                                                |
| Storm sewer from DA-3 to Outfall 1 in place of the basin | Do not accept            | It keeps runoff out of S-4, but puts 86 undetained acres into the creek. The bridge peak goes up 90 to 102 cfs from today. Even added to our conditions it leaves only a 2 cfs margin. With DA-3 unbuilt it is not needed. |
| Fence S-4 and S-9 with a 50-foot grassed buffer          | Accept                   | Drip lines must still stay 100 feet from the rim under DW-7.                                                                                                                                                               |
| Two lawn fertilizer applications a year                  | Accept                   | Useful. We took no credit for it.                                                                                                                                                                                          |

#### 4. The rule that has to bend, and who signs

**Section 14.3(a), at Outfall 1 only. Signed by the County Road Superintendent under 14.3(b), in writing and with reasons.** Two rules collide here. Section 14.3(a) says the peak at the property line may not rise. Section 14.4(a) says the peak at the houses may not rise. Only the first can be varied.

Table 5. Peak flow at Outfall 1 (cfs)

|                         | **2-year** | **10-year** | **25-year** | **100-year** |
|-------------------------|------------|-------------|-------------|--------------|
| Today                   | 87         | 183         | 246         | 356          |
| As filed, with Pond 1   | 79         | 168         | 226         | 348          |
| Allowed by the variance | 262        | 434         | 542         | 725          |

Reasons the Superintendent can use: Outfall 1 discharges directly to Burnt Mill Creek. Detaining DA-1 to its existing peak delays its water into the creek’s crest and raises flood levels at dwellings, which 14.4(a) prohibits. Releasing it early lowers the 10-, 25- and 100-year levels at Old Statesville Road by 0.1, 0.2 and 0.3 foot.

**If the Superintendent will not sign,** both rules can be met on paper with a Pond 1 about 25 percent larger (28.9 acre-feet at 8 feet of depth, against 23.1). In the pond as drawn, the outlets that work fill it to within an inch or two of its full 8 feet. Even the larger pond fails if the creek crests 6 minutes later than modeled, so it would not meet Condition 7 as written. That is why we prefer the variance.

**Your own signature.** Section 14.5(a) ranks infiltration first for runoff treatment. Here infiltration feeds the spring. You can accept extended detention instead under 14.5(b), and Conditions 5 and 6 rely on that. Please put it in writing before the hearing.

#### 5. Conditions for the resolution

RZ-26-014 is approved subject to the following conditions. “Recharge area” means the 895-acre area in Fisher Karst Hydrology Report 26-03, Table 3. “DA-1,” “DA-2,” “DA-3,” “Field A,” “Field B,” “C-3” and pond and outfall names are as shown on Sheet C-1, Rev 2. “Swallet” means the opening in the bed of Kittrell Branch about 600 feet above Outfall 2. “Authority” means the Middle Cumberland Water and Wastewater Authority, and “DW-7” its Engineering Standard DW-7, Issue 5.

1.  **Sewage flow and homes.** Total design sewage flow from the tract, homes and commercial together, shall not exceed 66,900 gallons per day, counted at 250 gallons per day per dwelling plus the commercial flow accepted by the Authority. There shall be no more than 267 dwellings. If soil borings at plat show a lower capacity for Field B under DW-7, the lower figure governs.

2.  **Field B.** All treated effluent shall be dispersed on those parts of Field B that qualify under DW-7, with equal reserve. No drip line shall lie within 100 feet of the rim of a sinkhole. Total nitrogen at the plant outlet shall not exceed 20 mg/L as a monthly average. No effluent shall be dispersed in the recharge area.

3.  **DA-3 and Field A.** DA-3, 86 acres, shall have no building, pavement, storm sewer, infiltration basin or effluent dispersal. It shall be kept in grass, hay or woods, with no row crop, by a restriction recorded before the first final plat that only the Commission may release. Sinkholes S-4 and S-9 shall be fenced with a 50-foot grassed buffer from the rim. Lawn fertilizer on the tract shall be limited by deed to two applications a year.

4.  **DA-2.** No more than 30 acres of DA-2 shall be developed, counting lots, streets, parking and ponds, and no more than 14 acres shall be roofed or paved. The other 82 acres shall be kept in grass, hay or woods, with no row crop, and shall drain to Kittrell Branch as they do now.

5.  **Pond 2.** All runoff from the developed part of DA-2 shall go to Pond 2. Pond 2 shall be lined, shall hold the first inch of rain and release it over at least 24 hours, and shall discharge by watertight pipe or lined channel to Outfall 2, so that none of its water reaches the swallet in any storm up to the 100-year. The total peak at Outfall 2 shall not exceed 82, 175, 235 and 341 cfs in the 2-, 10-, 25- and 100-year storms.

6.  **Pond 1.** Pond 1 shall hold the first inch of rain from DA-1 and release it over at least 24 hours. Larger flows shall bypass it without detention. No more than 53 acres of DA-1 shall be roofed or paved. The peak at Outfall 1 shall not exceed 262, 434, 542 and 725 cfs in the 2-, 10-, 25- and 100-year storms, and the outfall and creek bank shall be armored for those flows. This condition takes effect when the County Road Superintendent has signed a variance from Section 14.3(a) at Outfall 1. No plat shall be approved before then.

7.  **Test at Old Statesville Road.** Before preliminary plat approval, the applicant’s engineer shall show, in the Road Department’s creek model, that the peak at the Old Statesville Road bridge does not exceed 1,265, 1,700 and 2,461 cfs in the 10-, 25- and 100-year storms. The same test shall show no increase over existing with the creek hydrograph moved 12 minutes earlier and 12 minutes later. The engineer shall certify both ponds as built before the first certificate of occupancy.

8.  **No fuel.** No motor fuel shall be stored or sold on the tract within the recharge area, which includes all of Parcel C-3. Underground storage under Section 14.7 is refused.

9.  **Low-flow dye trace.** Before any final plat is recorded, a licensed geologist shall repeat the trace at sinkhole S-9 and run one from a soil boring at the east edge of Field B, with Blue Hollow Spring flowing below 350 gallons per minute and sampling for at least 60 days. If dye from either reaches Blue Hollow Spring, no plat shall be recorded until the Commission has amended Conditions 1 and 2.

10. **Monitoring.** Before Field B is used, it shall have at least two pan lysimeters and a sampling station at Mill Seep, sampled monthly, with results sent to the County each quarter. If raw-water nitrate at Blue Hollow Spring averages more than 6.5 mg/L in any calendar month, no further building permit shall issue on the tract until the Authority reports in writing that the tract is not the cause.

11. **Sewers in the recharge area.** Sewers, tanks and pump stations in the recharge area shall be watertight, and shall be tested before use and every five years after.

12. **Ground and grading.** Borings to rock shall be made at both ponds before preliminary plat approval. No other grading shall start in DA-2 until Pond 2 and its outlet to Outfall 2 are working. No more than 10 acres of DA-2 shall be bare at one time.

13. **Later increases.** Any added dwelling or sewage flow, or any use of Field A or DA-3, shall need new Commission action. The application shall include a low-flow trace of Field A, 24 months of Field B monitoring, and a month-by-month calculation, counting all approved development, that shows no more than 7.0 mg/L nitrate at the intake with the treatment process working and states the result with it out of service.

The limits in Condition 7 are today’s peaks less the 3.5 cfs the swallet takes. The acreage limits in Conditions 4 and 12, the 12-minute test, the 6.5 trigger, the 60 days, the five years and the 24 months are our judgment. The flood results were run with 30 acres of DA-2 developed. The other numbers come from Article 14, DW-7 or the workbook.

#### 6. What is not settled, and what would settle it

| **Open point**                                                               | **Why it matters**                                                                                                                                                                                                           | **What settles it**                                                                                                                                    |
|------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------|
| Whether Field B still drains west when the water table is low                | It rests on one winter trace, with the spring high. If it is wrong, Field B sewage reaches the spring.                                                                                                                       | The trace in Condition 9. The spring has dropped below 350 gallons a minute each year by September, so fall 2026 is the first chance.                  |
| When the creek really crests                                                 | The early-release design depends on it.                                                                                                                                                                                      | Sean Johnston running the farm inside his model, checked against the 2021 and 2023 floods (Condition 7).                                               |
| Kittrell Lane’s crossing of Burnt Mill Creek, about 650 feet below Outfall 1 | Sheet C-1 shows it. The file has no survey or capacity for it, and Section 14.4(b) covers it.                                                                                                                                | The Road Department’s opening and road elevations, before the variance is signed. Confirm then that no dwelling lies between Outfall 1 and the bridge. |
| Rock under the ponds                                                         | Rock is expected at 4 to 9 feet. No borings have been made.                                                                                                                                                                  | Condition 12.                                                                                                                                          |
| How much nitrogen passes the root zone here                                  | We used Hollow Fork as the stand-in.                                                                                                                                                                                         | Field B lysimeters (Condition 10).                                                                                                                     |
| Room left for other projects at the spring                                   | After Carver Ridge, 25,000 gallons a day would use it up. The Wynn Tract (22,000) would bring the worst month to 6.95. In a drier fall than 2024, with the spring near 220 gallons a minute, Carver Ridge alone reaches 7.0. | Run the same test on Wynn before it is heard. The Authority will need a longer low-flow record.                                                        |

**Basis.** We worked from the file and made no site visit. The storm hydrographs are Tennbrook’s and the Road Department’s. We assumed sewage reaches the spring in the month it is applied; dye from Field A peaked at 13 days. Field B water will raise nitrate in Burnt Mill Creek at low flow, from about 1.8 to 3 mg/L. The County sets no limit there, and the State permit will address it. The Authority owns the spring plant and would own the sewage system, so please have the figures checked. Every one traces to the workbook sent with this report.
