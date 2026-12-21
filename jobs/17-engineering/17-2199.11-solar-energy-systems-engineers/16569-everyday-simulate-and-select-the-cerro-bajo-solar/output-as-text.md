# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CB\_PV\_Run\_Sheet.xlsx

[Open the file](output/CB_PV_Run_Sheet.xlsx) · Excel workbook, 1.4 MB

**Sheet: Site**

| Cerro Bajo PV: simulation run sheet |   |   |
|---|---|---|
| Project FHWA-E-2541   Run sheet Rev 2, 4 Feb 2026, S. Brown |   |   |
| SITE |   |   |
| Location | Cerro Bajo Pump Station and Blend Plant, El Paso, TX | 31.842 N, 106.214 W, 1,228 m |
| Weather | CB\_TMY\_60min.csv | Solterra TMY, issued 8 Jan 2026 |
| Load | CB\_Meter\_2025\_Hourly.csv | Main meter FH-20817-M1 |
| Ground albedo | 0.22 | Caliche and gravel |
| ARRAY |   |   |
| Module | Helion Ridge HR-N72-580 | Bought Nov 2025, PO 25-11873, in storage at the Montana Ave. yard |
| Modules | 2600 | Fixed |
| DC rating, kWdc at STC | 1508 | 2,600 x 580 W |
| Modules per string | 26 | 100 strings |
| Table | 2 high portrait x 26 wide | 4.576 m along the slope, see CB-PV-SK-03 |
| Layouts | A or B | CB-PV-SK-03 Rev B |
| Tilts, degrees | 10, 15, 20, 25, 30 | Racking vendor standard legs, ballasted, no trackers on this pad |
| INVERTERS AND AC |   |   |
| Inverter | Kestrel KP-125TL-480 | Not ordered yet |
| Inverter count | 8, 9, 10 or 11 | Switchboard has space for 11 |
| DC voltage column for efficiency | 1000 V | Normal operating voltage of a 26 string here |
| Step-up transformer | 1,500 kVA, 480 V to 13.8 kV |   |
| Transformer no-load loss, kW | 1.5 | All hours |
| Transformer load loss, % | 0.9 | At 1,500 kVA |
| NON-EXPORT |   |   |
| Minimum import at main meter, kW | 50 | Utility interconnection letter, 18 Dec 2025 |

**Sheet: Soiling**

| Soiling loss by month |   |   |
|---|---|---|
| From the Rojas Street array reference cells, 2023 to 2025 average, one wash a year in late June. |   |   |
| Month | Loss, % | Note |
| Jan | 2 |   |
| Feb | 2.5 |   |
| Mar | 4 | Spring dust |
| Apr | 4.5 | Spring dust |
| May | 4 |   |
| Jun | 3 | Wash last week of month |
| Jul | 1.5 | Monsoon rain |
| Aug | 1.5 |   |
| Sep | 1.5 |   |
| Oct | 2 |   |
| Nov | 2 |   |
| Dec | 2 |   |

**Sheet: Cases**

| Run matrix |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| All cases: 2,600 modules, 1,508 kWdc |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Layout | Azimuth, deg | Pitch, m | Tilt, deg | Inverters | AC rating, kW | DC/AC | POA, kWh/m² | Row shading, % | Clipping, % | Net AC, MWh | Held back, MWh | Used on site, MWh | Specific yield, kWh/kWdc | PR, % |
| 1 | A | 210 | 8.3 | 10 | 8 | 1000 | 1.508 | 2233.23 | 0.1579 | 7.5207 | 2622.17 | 79.5942 | 2549.25 | 1738.84 | 77.862 |
| 2 | A | 210 | 8.3 | 10 | 9 | 1125 | 1.34 | 2233.23 | 0.1579 | 3.1236 | 2747.74 | 128.195 | 2626.23 | 1822.11 | 81.5909 |
| 3 | A | 210 | 8.3 | 10 | 10 | 1250 | 1.206 | 2233.23 | 0.1579 | 0.6518 | 2819.23 | 159.328 | 2666.59 | 1869.52 | 83.7135 |
| 4 | A | 210 | 8.3 | 10 | 11 | 1375 | 1.097 | 2233.23 | 0.1579 | 0 | 2839.6 | 171.021 | 2675.28 | 1883.03 | 84.3185 |
| 5 | A | 210 | 8.3 | 15 | 8 | 1000 | 1.508 | 2275.47 | 0.4009 | 8.3584 | 2643.69 | 90.4875 | 2559.88 | 1753.11 | 77.0441 |
| 6 | A | 210 | 8.3 | 15 | 9 | 1125 | 1.34 | 2275.47 | 0.4009 | 3.5434 | 2783.23 | 153.598 | 2636.31 | 1845.64 | 81.1105 |
| 7 | A | 210 | 8.3 | 15 | 10 | 1250 | 1.206 | 2275.47 | 0.4009 | 0.812 | 2863.32 | 193.199 | 2676.81 | 1898.75 | 83.4447 |
| 8 | A | 210 | 8.3 | 15 | 11 | 1375 | 1.097 | 2275.47 | 0.4009 | 0.0012 | 2888.57 | 209.944 | 2685.32 | 1915.5 | 84.1805 |
| 9 | A | 210 | 8.3 | 20 | 8 | 1000 | 1.508 | 2303.9 | 0.819 | 9.1033 | 2645.55 | 99.9309 | 2552.3 | 1754.34 | 76.1466 |
| 10 | A | 210 | 8.3 | 20 | 9 | 1125 | 1.34 | 2303.9 | 0.819 | 3.9946 | 2794.48 | 172.817 | 2628.35 | 1853.1 | 80.4332 |
| 11 | A | 210 | 8.3 | 20 | 10 | 1250 | 1.206 | 2303.9 | 0.819 | 0.9418 | 2884.21 | 224.096 | 2666.81 | 1912.61 | 83.0159 |
| 12 | A | 210 | 8.3 | 20 | 11 | 1375 | 1.097 | 2303.9 | 0.819 | 0.0063 | 2913.08 | 245.887 | 2673.89 | 1931.75 | 83.8468 |
| 13 | A | 210 | 8.3 | 25 | 8 | 1000 | 1.508 | 2320.19 | 1.3432 | 9.6953 | 2632.34 | 106.752 | 2532.27 | 1745.58 | 75.2345 |
| 14 | A | 210 | 8.3 | 25 | 9 | 1125 | 1.34 | 2320.19 | 1.3432 | 4.4493 | 2785.42 | 185.549 | 2606.56 | 1847.09 | 79.6096 |
| 15 | A | 210 | 8.3 | 25 | 10 | 1250 | 1.206 | 2320.19 | 1.3432 | 1.0589 | 2884.88 | 248.844 | 2642.73 | 1913.05 | 82.4524 |
| 16 | A | 210 | 8.3 | 25 | 11 | 1375 | 1.097 | 2320.19 | 1.3432 | 0.0151 | 2916.98 | 275.727 | 2647.95 | 1934.33 | 83.3696 |
| 17 | A | 210 | 8.3 | 30 | 8 | 1000 | 1.508 | 2322.74 | 1.9881 | 10.0811 | 2604.45 | 109.17 | 2501.96 | 1727.09 | 74.3558 |
| 18 | A | 210 | 8.3 | 30 | 9 | 1125 | 1.34 | 2322.74 | 1.9881 | 4.7917 | 2757.75 | 192.28 | 2572.16 | 1828.74 | 78.7323 |
| 19 | A | 210 | 8.3 | 30 | 10 | 1250 | 1.206 | 2322.74 | 1.9881 | 1.232 | 2861.35 | 262.894 | 2605.16 | 1897.45 | 81.6903 |
| 20 | A | 210 | 8.3 | 30 | 11 | 1375 | 1.097 | 2322.74 | 1.9881 | 0.0352 | 2897.59 | 295.513 | 2608.78 | 1921.48 | 82.7247 |
| 21 | B | 180 | 6.8 | 10 | 8 | 1000 | 1.508 | 2258.93 | 0.1743 | 7.9291 | 2645.22 | 81.5484 | 2570.35 | 1754.13 | 77.6529 |
| 22 | B | 180 | 6.8 | 10 | 9 | 1125 | 1.34 | 2258.93 | 0.1743 | 3.3634 | 2777.23 | 132.326 | 2651.6 | 1841.67 | 81.5282 |
| 23 | B | 180 | 6.8 | 10 | 10 | 1250 | 1.206 | 2258.93 | 0.1743 | 0.7115 | 2854.76 | 164.98 | 2696.48 | 1893.08 | 83.8042 |
| 24 | B | 180 | 6.8 | 10 | 11 | 1375 | 1.097 | 2258.93 | 0.1743 | 0 | 2877.22 | 177.232 | 2706.7 | 1907.97 | 84.4636 |
| 25 | B | 180 | 6.8 | 15 | 8 | 1000 | 1.508 | 2313.54 | 0.4599 | 8.9169 | 2676.77 | 91.8739 | 2591.58 | 1775.05 | 76.7244 |
| 26 | B | 180 | 6.8 | 15 | 9 | 1125 | 1.34 | 2313.54 | 0.4599 | 3.9216 | 2824.25 | 156.665 | 2674.28 | 1872.85 | 80.9517 |
| 27 | B | 180 | 6.8 | 15 | 10 | 1250 | 1.206 | 2313.54 | 0.4599 | 0.9047 | 2914.15 | 200.192 | 2720.66 | 1932.46 | 83.5285 |
| 28 | B | 180 | 6.8 | 15 | 11 | 1375 | 1.097 | 2313.54 | 0.4599 | 0.0031 | 2942.74 | 218.146 | 2731.3 | 1951.42 | 84.3479 |
| 29 | B | 180 | 6.8 | 20 | 8 | 1000 | 1.508 | 2353.47 | 0.9658 | 9.7718 | 2686.36 | 98.5276 | 2594.51 | 1781.4 | 75.6927 |
| 30 | B | 180 | 6.8 | 20 | 9 | 1125 | 1.34 | 2353.47 | 0.9658 | 4.5066 | 2843.66 | 173.512 | 2676.84 | 1885.72 | 80.1251 |
| 31 | B | 180 | 6.8 | 20 | 10 | 1250 | 1.206 | 2353.47 | 0.9658 | 1.1048 | 2946.02 | 229.775 | 2722.94 | 1953.59 | 83.009 |
| 32 | B | 180 | 6.8 | 20 | 11 | 1375 | 1.097 | 2353.47 | 0.9658 | 0.0176 | 2980.46 | 254.261 | 2732.9 | 1976.43 | 83.9795 |
| 33 | B | 180 | 6.8 | 25 | 8 | 1000 | 1.508 | 2378.43 | 1.7842 | 10.2877 | 2678.14 | 101.611 | 2583.21 | 1775.96 | 74.6693 |
| 34 | B | 180 | 6.8 | 25 | 9 | 1125 | 1.34 | 2378.43 | 1.7842 | 4.9582 | 2837.73 | 181.097 | 2663.33 | 1881.78 | 79.1189 |
| 35 | B | 180 | 6.8 | 25 | 10 | 1250 | 1.206 | 2378.43 | 1.7842 | 1.3407 | 2946.65 | 245.926 | 2707.42 | 1954.01 | 82.1556 |
| 36 | B | 180 | 6.8 | 25 | 11 | 1375 | 1.097 | 2378.43 | 1.7842 | 0.0459 | 2987.23 | 278.188 | 2715.75 | 1980.92 | 83.2869 |
| 37 | B | 180 | 6.8 | 30 | 8 | 1000 | 1.508 | 2387.95 | 2.8439 | 10.3631 | 2658.35 | 102.491 | 2562.54 | 1762.83 | 73.822 |
| 38 | B | 180 | 6.8 | 30 | 9 | 1125 | 1.34 | 2387.95 | 2.8439 | 5.087 | 2815.31 | 182.837 | 2639.17 | 1866.92 | 78.1808 |
| 39 | B | 180 | 6.8 | 30 | 10 | 1250 | 1.206 | 2387.95 | 2.8439 | 1.4853 | 2923.01 | 250.06 | 2679.65 | 1938.33 | 81.1715 |
| 40 | B | 180 | 6.8 | 30 | 11 | 1375 | 1.097 | 2387.95 | 2.8439 | 0.0949 | 2965.94 | 287.184 | 2685.47 | 1966.8 | 82.3637 |
| Shaded row: chosen case 27 (layout B, 15°, 10 inverters), by EM-14 Rev 3 section 5. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Row shading is % of plane-of-array. Clipping is % of uncapped inverter output. Specific yield and PR are on net AC. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Used + held back is 6.7 MWh above net AC, about the same in every case: transformer draw in non-producing hours stays in net AC (EM-14 section 4). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Monthly 27**

| Monthly table, case 27 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Case 27: layout B, azimuth 180°, pitch 6.80 m, tilt 15°, 10 inverters. Sums of the Hourly 27 tab. |   |   |   |   |   |   |
| Month | Irradiation, POA, kWh/m² | Net AC, MWh | Held back, MWh | Used on site, MWh | Plant load, MWh | Share of load from PV, % |
| Jan | 147.188 | 194.778 | 32.1502 | 163.278 | 648.52 | 25.1771 |
| Feb | 158.433 | 207.297 | 34.3815 | 173.469 | 621.349 | 27.9181 |
| Mar | 213.978 | 269.116 | 24.3474 | 245.347 | 817.868 | 29.9984 |
| Apr | 228.891 | 279.565 | 13.9943 | 266.106 | 877.039 | 30.3414 |
| May | 244.768 | 298.595 | 0.6051 | 298.477 | 1084.06 | 27.5332 |
| Jun | 233.999 | 285.64 | 9.0017 | 277.089 | 1115.14 | 24.8478 |
| Jul | 219.064 | 271.96 | 6.4261 | 266.02 | 1139.35 | 23.3484 |
| Aug | 210.736 | 262.055 | 8.7821 | 253.806 | 1081.46 | 23.4689 |
| Sep | 190.887 | 239.303 | 14.9471 | 224.899 | 978.093 | 22.9936 |
| Oct | 177.697 | 228.292 | 10.1865 | 218.707 | 862.244 | 25.3649 |
| Nov | 149.7 | 195.834 | 27.5283 | 168.934 | 665.653 | 25.3786 |
| Dec | 138.196 | 181.718 | 17.8416 | 164.527 | 672.584 | 24.462 |
| Year | 2313.54 | 2914.15 | 200.192 | 2720.66 | 10563.4 | 25.7556 |
| Used + held back is above net AC by the transformer draw in non-producing hours (EM-14 section 4), MWh: |   |   |   |   |   | 6.6978 |
| Plant load in November includes the 12 to 13 November valve shutdown as metered. |   |   |   |   |   |   |

**Sheet: Loss steps 27**

| Loss steps, case 27 |   |   |   |   |
|---|---|---|---|---|
| Case 27: layout B, azimuth 180°, pitch 6.80 m, tilt 15°, 10 inverters. Order of EM-14 section 3. Steps 1 to 4 are shown as energy at STC efficiency (irradiation x 1,508 kWdc). |   |   |   |   |
| Step | Irradiation, kWh/m² | Energy after step, MWh | Loss in step, MWh | Loss, % of energy before step |
| 1 Plane-of-array irradiance | 2313.54 | 3488.81 |   |   |
| 2 Row-to-row shading | 2302.9 | 3472.77 | 16.044 | 0.4599 |
| 3 Incidence angle | 2258.12 | 3405.25 | 67.5205 | 1.9443 |
| 4 Soiling | 2198.33 | 3315.08 | 90.1667 | 2.6479 |
| 5 Irradiance level |   | 3299.84 | 15.2414 | 0.4598 |
| 6 Cell temperature |   | 3165.6 | 134.236 | 4.068 |
| 7 First-year light-induced loss |   | 3133.95 | 31.656 | 1 |
| 8 Module mismatch |   | 3102.61 | 31.3395 | 1 |
| 9 DC wiring |   | 3078 | 24.6039 | 0.793 |
| 10 Inverter: conversion |   | 3019.37 | 58.631 | 1.9048 |
| 10 Inverter: clipping at 1,250 kW |   | 2992.05 | 27.3177 | 0.9047 |
| 11 AC wiring, 480 V |   | 2973.74 | 18.3165 | 0.6122 |
| 12 Step-up transformer |   | 2943.66 | 30.0819 | 1.0116 |
| 13 Availability = net AC at 13.8 kV bus |   | 2914.15 | 29.5035 | 1.0023 |
| Non-export limit (EM-14 section 4) |   |   |   |   |
| Night and non-producing hours: transformer draw added back |   |   | -6.6978 |   |
| Net AC in producing hours |   | 2920.85 |   |   |
| Used on site, after energy held back |   | 2720.66 | 200.192 | 6.8539 |
| Check: net AC less case 27 on Cases tab, MWh |   | 0.0001 |   |   |
| Check: used on site less case 27 on Cases tab, MWh |   | 0 |   |   |

**Sheet: Hourly 27**

| Hourly results, case 27 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Case 27: layout B, azimuth 180°, pitch 6.80 m, tilt 15°, 10 inverters. 8,760 hours in MST; kW is the hourly mean, so it equals kWh. Columns 1 to 13 are the EM-14 section 3 steps. Sun position at mid-hour. Load is the 2025 meter hour with the same standard time, month and day. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | Day | Hour start, MST | Meter clock, local | Meter flag | GHI, W/m² | DNI, W/m² | DHI, W/m² | Air temp, °C | Sun elevation, deg | Sun azimuth, deg | Incidence angle, deg | Beam shaded share | 1 POA, W/m² | 2 After row shading, W/m² | 3 After incidence angle, W/m² |
| 1 | 1 | 0 | 2025-01-01 00:00 MST | A | 0 | 0 | 0 | 2.6 | -79.9442 | 30.2106 | 90 | 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 2025-01-01 01:00 MST | A | 0 | 0 | 0 | 1.6 | -69.854 | 69.1654 | 90 | 0 | 0 | 0 | 0 |
| 1 | 1 | 2 | 2025-01-01 02:00 MST | A | 0 | 0 | 0 | 0.4 | -57.4704 | 83.2585 | 90 | 0 | 0 | 0 | 0 |
| 1 | 1 | 3 | 2025-01-01 03:00 MST | A | 0 | 0 | 0 | -0.4 | -44.7521 | 91.8708 | 90 | 0 | 0 | 0 | 0 |
| 1 | 1 | 4 | 2025-01-01 04:00 MST | A | 0 | 0 | 0 | -1.7 | -32.0774 | 98.8627 | 90 | 0 | 0 | 0 | 0 |
| 1 | 1 | 5 | 2025-01-01 05:00 MST | A | 0 | 0 | 0 | -1.3 | -19.6311 | 105.496 | 90 | 0 | 0 | 0 | 0 |
| 1 | 1 | 6 | 2025-01-01 06:00 MST | A | 0 | 0 | 0 | -1.5 | -7.5864 | 112.432 | 90 | 0 | 0 | 0 | 0 |
| 1 | 1 | 7 | 2025-01-01 07:00 MST | A | 18 | 147 | 8 | -0.9 | 4.0107 | 120.187 | 78.6161 | 0.4734 | 38.4827 | 23.4828 | 18.2863 |
| 1 | 1 | 8 | 2025-01-01 08:00 MST | A | 163 | 448 | 53 | 0.4 | 14.3685 | 129.291 | 66.5171 | 0.0746 | 241.73 | 225.659 | 210.446 |
| 1 | 1 | 9 | 2025-01-01 09:00 MST | A | 291 | 477 | 102 | 2.1 | 23.4015 | 140.306 | 55.4998 | 0 | 386.847 | 385.463 | 375.391 |
| 1 | 1 | 10 | 2025-01-01 10:00 MST | A | 354 | 403 | 151 | 4.2 | 30.3573 | 153.675 | 46.501 | 0 | 443.543 | 441.33 | 434.094 |
| 1 | 1 | 11 | 2025-01-01 11:00 MST | A | 392 | 385 | 176 | 6.6 | 34.4217 | 169.305 | 40.9039 | 0 | 482.503 | 479.878 | 472.748 |
| 1 | 1 | 12 | 2025-01-01 12:00 MST | A | 448 | 507 | 160 | 9.1 | 34.94 | 186.087 | 40.1664 | 0 | 566.637 | 564.536 | 558.551 |
| 1 | 1 | 13 | 2025-01-01 13:00 MST | A | 522 | 836 | 84 | 10.1 | 31.8161 | 202.196 | 44.5316 | 0 | 698.899 | 698.199 | 693.329 |
| 1 | 1 | 14 | 2025-01-01 14:00 MST | A | 428 | 873 | 55 | 12.1 | 25.5839 | 216.245 | 52.7432 | 0 | 598.462 | 598.034 | 588.543 |
| 1 | 1 | 15 | 2025-01-01 15:00 MST | A | 261 | 788 | 34 | 12.2 | 17.0514 | 227.887 | 63.3096 | 0.0299 | 398.792 | 387.032 | 368.22 |
| 1 | 1 | 16 | 2025-01-01 16:00 MST | A | 61 | 411 | 13 | 11.9 | 6.9767 | 237.472 | 75.1988 | 0.2935 | 122.256 | 88.9128 | 73.2147 |
| 1 | 1 | 17 | 2025-01-01 17:00 MST | A | 0 | 0 | 0 | 11.3 | -4.327 | 245.554 | 90 | 0 | 0 | 0 | 0 |
| 1 | 1 | 18 | 2025-01-01 18:00 MST | A | 0 | 0 | 0 | 10.9 | -16.2236 | 252.674 | 90 | 0 | 0 | 0 | 0 |
| 1 | 1 | 19 | 2025-01-01 19:00 MST | A | 0 | 0 | 0 | 10.1 | -28.5765 | 259.348 | 90 | 0 | 0 | 0 | 0 |
| 1 | 1 | 20 | 2025-01-01 20:00 MST | A | 0 | 0 | 0 | 8.5 | -41.2033 | 266.173 | 90 | 0 | 0 | 0 | 0 |
| 1 | 1 | 21 | 2025-01-01 21:00 MST | A | 0 | 0 | 0 | 7.3 | -53.9302 | 274.163 | 90 | 0 | 0 | 0 | 0 |
| 1 | 1 | 22 | 2025-01-01 22:00 MST | A | 0 | 0 | 0 | 5.6 | -66.4688 | 286.025 | 90 | 0 | 0 | 0 | 0 |
| 1 | 1 | 23 | 2025-01-01 23:00 MST | A | 0 | 0 | 0 | 4.2 | -77.6782 | 313.769 | 90 | 0 | 0 | 0 | 0 |
| 1 | 2 | 0 | 2025-01-02 00:00 MST | A | 0 | 0 | 0 | 0.7 | -79.9205 | 29.4431 | 90 | 0 | 0 | 0 | 0 |
| 1 | 2 | 1 | 2025-01-02 01:00 MST | A | 0 | 0 | 0 | -1 | -69.9051 | 68.7979 | 90 | 0 | 0 | 0 | 0 |
| 1 | 2 | 2 | 2025-01-02 02:00 MST | A | 0 | 0 | 0 | -0.9 | -57.5362 | 83.0358 | 90 | 0 | 0 | 0 | 0 |
| 1 | 2 | 3 | 2025-01-02 03:00 MST | A | 0 | 0 | 0 | -2.6 | -44.8196 | 91.7033 | 90 | 0 | 0 | 0 | 0 |
| 1 | 2 | 4 | 2025-01-02 04:00 MST | A | 0 | 0 | 0 | -3.2 | -32.1416 | 98.72 | 90 | 0 | 0 | 0 | 0 |
| 1 | 2 | 5 | 2025-01-02 05:00 MST | A | 0 | 0 | 0 | -3.8 | -19.6888 | 105.364 | 90 | 0 | 0 | 0 | 0 |
| 1 | 2 | 6 | 2025-01-02 06:00 MST | A | 0 | 0 | 0 | -4.5 | -7.6345 | 112.302 | 90 | 0 | 0 | 0 | 0 |
| 1 | 2 | 7 | 2025-01-02 07:00 MST | A | 23 | 255 | 6 | -3.3 | 3.9777 | 120.054 | 78.6786 | 0.4749 | 58.0514 | 32.7156 | 24.2341 |
| 1 | 2 | 8 | 2025-01-02 08:00 MST | A | 209 | 734 | 28 | -1.8 | 14.3512 | 129.151 | 66.5637 | 0.0739 | 329.316 | 305.731 | 284.29 |
| 1 | 2 | 9 | 2025-01-02 09:00 MST | A | 395 | 882 | 46 | 0.4 | 23.4068 | 140.156 | 55.5222 | 0 | 558.726 | 558.373 | 545.988 |
| 1 | 2 | 10 | 2025-01-02 10:00 MST | A | 530 | 934 | 60 | 2.9 | 30.3912 | 153.52 | 46.4887 | 0 | 719.069 | 718.654 | 713.475 |
| 1 | 2 | 11 | 2025-01-02 11:00 MST | A | 607 | 958 | 67 | 4.8 | 34.4879 | 169.158 | 40.8468 | 0 | 808.919 | 808.48 | 805.366 |
| 1 | 2 | 12 | 2025-01-02 12:00 MST | A | 618 | 965 | 67 | 8.3 | 35.0363 | 185.966 | 40.066 | 0 | 822.774 | 822.341 | 819.581 |
| 1 | 2 | 13 | 2025-01-02 13:00 MST | A | 560 | 951 | 61 | 9.6 | 31.9347 | 202.113 | 44.4044 | 0 | 756.625 | 756.219 | 751.749 |
| 1 | 2 | 14 | 2025-01-02 14:00 MST | A | 433 | 885 | 53 | 10.9 | 25.7153 | 216.198 | 52.606 | 0 | 605.058 | 604.654 | 595.3 |
| 1 | 2 | 15 | 2025-01-02 15:00 MST | A | 253 | 730 | 41 | 11 | 17.1882 | 227.868 | 63.1718 | 0.027 | 382.283 | 372.11 | 354.258 |
| 1 | 2 | 16 | 2025-01-02 16:00 MST | A | 65 | 443 | 12 | 10.9 | 7.1134 | 237.472 | 75.0657 | 0.286 | 130.353 | 95.2904 | 78.5913 |
| 1 | 2 | 17 | 2025-01-02 17:00 MST | A | 0 | 0 | 0 | 10.8 | -4.1889 | 245.569 | 90 | 0 | 0 | 0 | 0 |
| 1 | 2 | 18 | 2025-01-02 18:00 MST | A | 0 | 0 | 0 | 10 | -16.0871 | 252.702 | 90 | 0 | 0 | 0 | 0 |
| 1 | 2 | 19 | 2025-01-02 19:00 MST | A | 0 | 0 | 0 | 8.3 | -28.4418 | 259.388 | 90 | 0 | 0 | 0 | 0 |
| 1 | 2 | 20 | 2025-01-02 20:00 MST | A | 0 | 0 | 0 | 7.3 | -41.0697 | 266.226 | 90 | 0 | 0 | 0 | 0 |
| 1 | 2 | 21 | 2025-01-02 21:00 MST | A | 0 | 0 | 0 | 5.4 | -53.7965 | 274.231 | 90 | 0 | 0 | 0 | 0 |
| 1 | 2 | 22 | 2025-01-02 22:00 MST | A | 0 | 0 | 0 | 3.8 | -66.3322 | 286.099 | 90 | 0 | 0 | 0 | 0 |
| 1 | 2 | 23 | 2025-01-02 23:00 MST | A | 0 | 0 | 0 | 2.3 | -77.5397 | 313.675 | 90 | 0 | 0 | 0 | 0 |
| 1 | 3 | 0 | 2025-01-03 00:00 MST | A | 0 | 0 | 0 | 3.3 | -79.8878 | 28.6661 | 90 | 0 | 0 | 0 | 0 |
| 1 | 3 | 1 | 2025-01-03 01:00 MST | A | 0 | 0 | 0 | 2 | -69.9507 | 68.4115 | 90 | 0 | 0 | 0 | 0 |
| 1 | 3 | 2 | 2025-01-03 02:00 MST | A | 0 | 0 | 0 | 0 | -57.5975 | 82.8003 | 90 | 0 | 0 | 0 | 0 |
| 1 | 3 | 3 | 2025-01-03 03:00 MST | A | 0 | 0 | 0 | -0.9 | -44.8828 | 91.5262 | 90 | 0 | 0 | 0 | 0 |
| 1 | 3 | 4 | 2025-01-03 04:00 MST | A | 0 | 0 | 0 | -1.6 | -32.2015 | 98.5695 | 90 | 0 | 0 | 0 | 0 |
| 1 | 3 | 5 | 2025-01-03 05:00 MST | A | 0 | 0 | 0 | -2.4 | -19.7419 | 105.226 | 90 | 0 | 0 | 0 | 0 |
| 1 | 3 | 6 | 2025-01-03 06:00 MST | A | 0 | 0 | 0 | -1.6 | -7.6777 | 112.167 | 90 | 0 | 0 | 0 | 0 |
| 1 | 3 | 7 | 2025-01-03 07:00 MST | A | 23 | 248 | 6 | -0.8 | 3.9465 | 119.916 | 78.7405 | 0.4762 | 56.3667 | 31.7785 | 23.5308 |
| 1 | 3 | 8 | 2025-01-03 08:00 MST | A | 208 | 725 | 29 | 1 | 14.3389 | 129.005 | 66.6066 | 0.0731 | 326.405 | 303.326 | 281.958 |

… (8,703 more rows and more columns in the original file)

## CB\_PV\_Simulation\_Report.pdf

[Open the file](output/CB_PV_Simulation_Report.pdf) · PDF, 225 KB

```
--- page 1 of 4 ---
Franklin-Hueco Water Authority, Engineering Division   |   Cerro Bajo PV production simulation, FHWA-E-2541
Page 1 of 4
Cerro Bajo PV: production simulation report
To
Kathryn Rios
Project
FHWA-E-2541
From
Amy Ruiz, Energy Management
Date
12 February 2026
Copy
Bonnie Perez, Abigail Tucker, Guadalupe Myers, Sean Brown
Status
For approval, Friday 13 February
Decision needed
Please approve layout B, 15° tilt and 10 inverters (case 27 of 40). In year one the plant would use 2,721 MWh from this
array, 25.8 % of its 10,563 MWh load. EM-14 section 5 gives this choice as follows:
• Inverters: 10. The 10th unit adds 46 MWh a year of used energy. An 11th would add 11 MWh, under the 25 MWh that
EM-14 requires.
• Layout: B. Its best case is 46 MWh a year ahead of the best layout A case.
• Tilt: 15°. 20° is the best case, but only by 2.3 MWh (0.08 %). Within 0.5 % EM-14 takes the lower tilt, which needs less
ballast and draws less wind load. 10° falls 0.97 % short and is outside the band.
Main figures, year one, case 27
Energy used on site
2,721 MWh
Plane-of-array irradiation
2,314 kWh/m²
Energy held back (no export)
200 MWh
Row shading loss
0.46 %
Net AC energy, P50
2,914 MWh
Inverter clipping loss
0.90 %
Net AC energy, P90 (single year)
2,677 MWh
Specific yield
1,932 kWh/kWdc
Share of plant load
25.8 %
Performance ratio
83.5 %
For the orders, once approved
Item
Racking (Bonnie Perez)
Inverters (Abigail Tucker)
Quantity
50 tables, each 2 modules high (portrait) x 26 wide
10 units, Kestrel KP-125TL-480 (125 kW, 480 V)
Arrangement
Layout B on sketch CB-PV-SK-03 Rev B: 18 rows, true
east-west, facing 180° true (not magnetic), row pitch
6.80 m
100 strings of 26 modules: 10 strings, or 5 tables, per
inverter
Rating
15° tilt legs, precast ballast, no ground penetration. Low
edge 0.6 m above grade
1,250 kW AC for 1,508 kWdc: DC/AC 1.21. 150.8
kWdc per unit; the datasheet limit is 218 kW
Not covered here
Ballast weights and wind load: from the racking vendor
Spare units, AC switchgear and cable design
What the choice gives up
Against the best case under the EM-14 rule (case 31) it gives up 2.3 MWh a year of used energy. Against the highest of all
40 (case 32) it gives up 12 MWh, or 0.45 %.
Case
Layout
Tilt
Inverters
Used, MWh
Against case 27
Why not chosen
27
B
15°
10
2,720.7
Chosen
31
B
20°
10
2,722.9
+2.3
Best case. Case 27 is within 0.5 % at a lower tilt
32
B
20°
11
2,732.9
+12.2
11th inverter adds only 10 MWh
23
B
10°
10
2,696.5
−24.2
0.97 % below the best case, outside 0.5 %
7
A
15°
10
2,676.8
−43.8
Best layout A case, 1.69 % below the best
Approved, K. Rios:
Date:

--- page 2 of 4 ---
Franklin-Hueco Water Authority, Engineering Division   |   Cerro Bajo PV production simulation, FHWA-E-2541
Page 2 of 4
1 Comparison of the cases
All 40 cases were run on 8,760 hours. The plant cannot export, so cases are compared on energy used on site. Full results
for each are on the Cases tab of CB_PV_Run_Sheet.xlsx.
Energy used on site in year one, MWh, and the inverter count EM-14 picks for each layout and tilt
Layout
Tilt
8 inv.
9 inv.
10 inv.
11 inv.
Gain from
10th
Gain from
11th
Count
picked
Below best
case, %
Net AC at
picked, MWh
A
10°
2,549.2
2,626.2
2,666.6
2,675.3
+40.4
+8.7
10
2.07
2,819
A
15°
2,559.9
2,636.3
2,676.8
2,685.3
+40.5
+8.5
10
1.69
2,863
A
20°
2,552.3
2,628.3
2,666.8
2,673.9
+38.5
+7.1
10
2.06
2,884
A
25°
2,532.3
2,606.6
2,642.7
2,648.0
+36.2
+5.2
10
2.95
2,885
A
30°
2,502.0
2,572.2
2,605.2
2,608.8
+33.0
+3.6
10
4.33
2,861
B
10°
2,570.4
2,651.6
2,696.5
2,706.7
+44.9
+10.2
10
0.97
2,855
B
15°
2,591.6
2,674.3
2,720.7
2,731.3
+46.4
+10.6
10
0.08
2,914
B
20°
2,594.5
2,676.8
2,722.9
2,732.9
+46.1
+10.0
10
0.00
2,946
B
25°
2,583.2
2,663.3
2,707.4
2,715.7
+44.1
+8.3
10
0.57
2,947
B
30°
2,562.5
2,639.2
2,679.7
2,685.5
+40.5
+5.8
10
1.59
2,923
• Inverter count. Ten units is the answer for every layout and tilt. The 9th and 10th units each clear 25 MWh everywhere;
the 11th never adds more than 11 MWh.
• Layout. At equal tilt and 10 inverters, B is ahead of A by 30 to 74 MWh. It faces due south and collects more sun over the
year. Its closer rows cost little: 0.46 % shading at 15°, against 0.40 % for A.
• Tilt. Steeper tilt makes more energy in winter, when plant load is lowest, so more of it is held back. From 15° to 20° net
AC rises 32 MWh but used energy only 2.3 MWh.
• If net AC were the measure, the same rule would pick 20° and 11 inverters. That is the choice for a site that can export,
not for this one.
How firm the choice is. With plant load 10 % lower or 10 % higher in every hour, the rule still picks case 27. At 10 % lower
load the 10th inverter adds 30 MWh, close to the 25 MWh limit.

--- page 3 of 4 ---
Franklin-Hueco Water Authority, Engineering Division   |   Cerro Bajo PV production simulation, FHWA-E-2541
Page 3 of 4
2 Monthly production against plant load, case 27
Percentages are the share of plant load met by PV. Load is the 2025 metered year.
Month
Irradiation,
kWh/m²
Net AC,
MWh
Held back,
MWh
Used on site,
MWh
Plant load,
MWh
Share of
load, %
Jan
147
194.8
32.2
163.3
648.5
25.2
Feb
158
207.3
34.4
173.5
621.3
27.9
Mar
214
269.1
24.3
245.3
817.9
30.0
Apr
229
279.6
14.0
266.1
877.0
30.3
May
245
298.6
0.6
298.5
1,084.1
27.5
Jun
234
285.6
9.0
277.1
1,115.1
24.8
Jul
219
272.0
6.4
266.0
1,139.3
23.3
Aug
211
262.1
8.8
253.8
1,081.5
23.5
Sep
191
239.3
14.9
224.9
978.1
23.0
Oct
178
228.3
10.2
218.7
862.2
25.4
Nov
150
195.8
27.5
168.9
665.7
25.4
Dec
138
181.7
17.8
164.5
672.6
24.5
Year
2,314
2,914.2
200.2
2,720.7
10,563.4
25.8
The controller would hold back 200 MWh, 6.9 % of production, over 992 hours. January to March and November account
for 118 MWh of it, because load is low. The summer weekday pump hold-back (June to September, 13:00 to 18:00 local)
accounts for 39 MWh, and the 12 to 13 November valve shutdown for 8 MWh. Used plus held back is 6.7 MWh above net
AC, because transformer draw in non-producing hours stays in net AC.
3 Loss steps, case 27
Step
After, MWh
Loss, %
1 Plane-of-array irradiance, at STC efficiency
3,489
2 Row-to-row shading
3,473
0.46
3 Incidence angle
3,405
1.94
4 Soiling
3,315
2.65
5 Irradiance level
3,300
0.46
6 Cell temperature
3,166
4.07
7 First-year light-induced loss
3,134
1.00
Step
After, MWh
Loss, %
8 Module mismatch
3,103
1.00
9 DC wiring
3,078
0.79
10 Inverter conversion
3,019
1.90
10 Inverter clipping
2,992
0.90
11 AC wiring, 480 V
2,974
0.61
12 Step-up transformer
2,944
1.01
13 Availability
2,914
1.00
Each loss is a share of the energy left after the step before. The last figure is net AC at the 13.8 kV bus.

--- page 4 of 4 ---
Franklin-Hueco Water Authority, Engineering Division   |   Cerro Bajo PV production simulation, FHWA-E-2541
Page 4 of 4
4 P50 and P90
The six uncertainties in EM-14 section 6 (4.5, 2.6, 3.0, 1.5, 1.0 and 1.0 %) combine to 6.35 %. Net AC before the non-export
limit is therefore P50 2,914 MWh and P90 2,677 MWh for a single year (91.9 % of P50). As a guide beyond EM-14: with
every producing hour scaled down to the P90 level, the plant would use 2,561 MWh. The fall is smaller than in net AC
because less is held back.
5 Method
The runs were done with a Python script written for this job, following EM-14 Rev 3 section 3 step by step, in order, for all
40 cases. Each step is a column on the Hourly 27 tab of the run sheet, so any hour can be checked by hand.
• Time. Weather is in MST all year. Meter hours marked MDT were moved back one hour, then matched to the weather
by month, day and hour. This gives 8,760 pairs with no gaps or repeats. Day of week was not adjusted. The 8 hours
flagged E and the November shutdown are used as metered.
• Sun position. NOAA (Meeus) equations at the middle of each hour. Check: global irradiance in the weather file agrees
with beam plus diffuse at this sun position to about 3 W/m² RMS, and the fit is worse with the clock moved either way.
• Shading. Shaded share of the 4.576 m table from the sun angle in the plane across the rows. Front-row sky angle at
mid-table: 7.4° for case 27, which leaves 97.9 % of the isotropic sky. The shaded share was checked by tracing rays and
agreed to 0.001.
• Choice. EM-14 section 5 on energy used on site, with a minimum import of 50 kW.
Departures from EM-14: none.
Readings of EM-14, for the method check (Guadalupe Myers)
Where the text leaves room, these readings were used. The alternatives tested for the first two do not change the choice.
• Inverter below 5 % output. Efficiency falls in a straight line to zero, read on DC input. Read on AC output, that line gives
no output at all below about 5 % load, and used energy would be 6 MWh lower. Holding the loss at the 5 % point
constant would make it 4 MWh higher.
• First row. Every row is treated as having a row in front, as EM-14 models endless rows. Leaving one row in ten unshaded
would add about 1 MWh.
• Low sun. In the Hay-Davies beam ratio, the cosine of the zenith angle is not taken below 0.0175 (sun 1° up). Beam is
zero with the sun below the horizon at mid-hour.
• Clipping. Uncapped output uses the 100 % load efficiency (98.1 %) above rated power.
• Transformer and availability. PV runs at unity power factor, so kW equals kVA. Producing hours are those with positive
output after the transformer.
Inputs
Input
Document
Date or revision
Method
EM-14 PV Production Simulation Basis
Rev 3, 6 Oct 2025
Site values, soiling, cases
CB_PV_Run_Sheet.xlsx
Rev 2, 4 Feb 2026
Row layouts
CB-PV-SK-03
Rev B, checked 26 Jan 2026
Weather
Solterra TMY 2008-2021, location 71844-TX
Issued 8 Jan 2026
Plant load
Meter FH-20817-M1, calendar 2025, hourly
Exported 14 Jan 2026
Module
Helion Ridge HR-N72-580 datasheet
DS-EN-US, 2025-03
Inverter
Kestrel KP-125TL-480 datasheet
Rev 06, Sep 2025
Minimum import, 50 kW
Utility interconnection letter, as quoted on the run sheet
18 Dec 2025
Limits of the result. Year one only: no later ageing. The non-export limit is worked on hourly averages. Load swings inside
the hour will make the controller hold back somewhat more than shown.
```
