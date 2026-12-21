# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Vandel\_Calculations\_and\_Budget.xlsx

[Open the file](output/Vandel_Calculations_and_Budget.xlsx) · Excel workbook, 122 KB

**Sheet: Summary**

| Vandel Ranch Off-Creek Water: design calculations and budget |   |   |   |   |   |
|---|---|---|---|---|---|
| Agreement R4-017. Final design, March 2026. Everything below is linked to the working sheets. NAVD88 elevations. |   |   |   |   |   |
| Check | This design | Unit | Limit | Result | Where the limit comes from |
| Demand and supply |   |   |   |   |   |
| Design daily demand, 112 pairs + 4 bulls | 3584 | gal/day |   |   | Hottest 7 days on the 2025 meter, scaled. Concept had 1,680 |
| Well rating, 180 days, dry-season level | 2585.62 | gal/day |   |   | Criteria rev 4 method. 1.80 gpm. Concept had 12 gpm |
| Pump limit, 2.0 gpm x 21.5 hr | 2580 | gal/day | 2585.62 | OK | Not over the rating |
| Heaviest month on the well, recommended plan | 2375.33 | gal/day | 2580 | OK | Source carries the average day. DEPENDS on July on the P5 pond and calves gone by 8/1 |
| Same, 112 pairs kept on troughs through August | 3167.9 | gal/day | 2580 | SHORT | Shown so nobody misses it. This is why the grazing plan changes |
| Deepest pumping level, recommended plan | 129.183 | ft btoc | 151.6 | OK | Top of perforations |
| Storage |   |   |   |   |   |
| Nominal storage | 15000 | gal | 15000 | OK | Easement 15,000 most; award 10,000 least |
| In hand when the pump starts | 11106.3 | gal | 10752 | OK | 3 days of design demand |
| Tank height | 7.5833 | ft | 10 | OK | Easement C-6(b) |
| Tank pad elevation | 612 | ft | 640 | OK | Easement C-7. The concept site was at 662 |
| Hydraulics |   |   |   |   |   |
| Delivery rate at one trough | 9.9556 | gpm |   |   | Design day in 6 hours |
| Lowest pressure, Line C2 (saddle at 12+50) | 6.0629 | psi | 5 | OK | Criteria rev 4 |
| Lowest pressure, Lines A and A1 | 9.2174 | psi | 5 | OK | Criteria rev 4 |
| Highest static at a float valve | 71.039 | psi | 80 | OK | FV-1 limit |
| Lowest flowing at a float valve | 24.3986 | psi | 15 | OK | FV-1, 12 gpm at 15 psi |
| Pump head at 2.0 gpm, KS3-18 | 600 | ft | 558.996 | OK | Head needed at the lowest pumping level |
| Rising main pressure at W-1 | 159.995 | psi | 180 | OK | 72% of SDR 9 class |
| Scope and money |   |   |   |   |   |
| Creek protected | 4958.6 | ft | 4900 | OK | Award sec. 3(a) |
| Permanent troughs, each in its own pasture | 4 | each | 4 | OK | Award sec. 3(b). T-1 is in P1 |
| Total project cost | 476060 | \$ | 485000 | OK | Grant ceiling plus match |
| Grant share | 379060 | \$ | 380848 | OK | Award sec. 1 |
| Sheets: Inputs, Demand, OldHouseWell, Well, WellMonths, TankBalance, Storage, Hydraulics, Pump, UnitPrices, Quantities, Budget, Alternatives. |   |   |   |   |   |
| One line above reads SHORT on purpose: it is the herd plan the well cannot carry. |   |   |   |   |   |
| btoc = below top of casing. The casing stands 1.6 ft above ground. |   |   |   |   |   |

**Sheet: Inputs**

| Inputs and design decisions |   |   |   |
|---|---|---|---|
| Blue on cream = typed in, with its source. Black = formula. Change a blue cell and the whole book follows. |   |   |   |
| Herd and house criteria |   |   |   |
| Item | Value | Unit | Source |
| Pairs, design herd | 112 | pairs | Grazing plan rev 2/21/26 |
| Bulls, design herd | 4 | bulls | Grazing plan rev 2/21/26 |
| Pairs on the meter, 2025 | 84 | pairs | Meter 2025 sheet |
| Bulls on the meter, 2025 | 3 | bulls | Meter 2025 sheet |
| Scale, meter herd to design herd | 1.3333 | x | 112/84 = 4/3. Bulls scale the same (4/3), so the bulls are already inside the number |
| Outage storage | 3 | days | Criteria rev 4: 3 days of design daily demand in hand |
| Time for a trough to take in a design day | 6 | hr | Criteria rev 4 |
| Minimum pressure, gravity lines | 5 | psi | Criteria rev 4, past the first 200 ft from the tank |
| Hazen-Williams C, PE | 150 |   | Criteria rev 4 |
| Minor losses, added to pipe friction | 0.1 |   | Design allowance |
| Dry season length | 180 | days | Criteria rev 4 |
| Elevations |   |   |   |
| Ground at W-1 | 262.1 | ft | Survey pts 1003 and 1072 (262.13, 262.09) |
| Casing stick-up, W-1 | 1.6 | ft | Pump test sheet |
| Top of perforations, W-1 | 150 | ft bgs | Well completion report |
| Tank pad, finished grade (top of base rock) | 612 | ft | Design. Site B ground is 611.3 to 612.4 under the pad (survey grid) |
| Low level above pad | 0.5 | ft | Criteria rev 4: 6 in. |
| Pump start level above pad | 5 | ft | Design |
| Pump stop level above pad | 5.8 | ft | Design |
| Overflow invert above pad | 6 | ft | Design. 5,000 gal in a 142 in. tank stands 6.1 ft deep |
| Fill pipe outlet above pad | 6.6 | ft | Design. Air gap over the overflow |
| Low level | 612.5 | ft |   |
| Full level (overflow) | 618 | ft | Used for all static pressures |
| Fill outlet | 618.6 | ft | Top of the pump lift |
| Pipe centreline below ground | 2.1 | ft | 24 in. cover + about half a pipe |
| Float valve above ground at trough | 1.5 | ft | TR-10 is 24 in. tall |
| T-2 trough ground | 341.4 | ft | County LiDAR contours, 40 ft N of Line A |
| T-3 trough ground | 452.4 | ft | County LiDAR contours, 40 ft N of Line A |
| Equipment picked |   |   |   |
| Pump flow control (FC-2) | 2 | gpm | Supplier list. Holds the rate at 15 to 200 psi across it |
| Pump time switch, hours allowed per day | 21.5 | hr | Design. Off 4:00 to 6:30 pm. Keeps the day under the well rating |
| PRV setting | 30 | psi | Design. PRV-1 is at Line A sta. 9+60 |
| PRV drop when flowing (falloff) | 5 | psi | Allowance, typical for a 1 in. direct-acting valve |
| Float valve FV-1: most static pressure allowed | 80 | psi | Supplier list |
| Float valve FV-1: pressure needed | 15 | psi | Supplier list: 12 gpm at 15 psi |
| Budget rules |   |   |   |
| Grant ceiling | 388000 | \$ | Award terms sec. 1 |
| Grant ceiling, share of total | 0.8 |   | Award terms sec. 1 |
| Trust match | 97000 | \$ | Board approval, P. Goldberg 3/6/26. Award terms sec. 1 |

**Sheet: Demand**

| Cattle demand from the 2025 meter |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Read about 7 am, so a reading is the use of the day before. Use = metered, adjusted only where noted. |   |   |   |   |   |   |   |   |   |   |
| Results |   |   |   |   |   |   |   |   |   |   |
| Highest 7-day average, 84 pairs + 3 bulls |   |   |   |   | 2688 | gal/day |   |   |   |   |
| DESIGN DAILY DEMAND, 112 pairs + 4 bulls |   |   |   |   | 3584 | gal/day |   |   |   |   |
| Per pair, bulls included |   |   |   |   | 32 | gal/pair/day |   |   |   |   |
| Delivery rate, one trough |   |   |   |   | 9.9556 | gpm |   |   |   |   |
| August average, 112 pairs (heaviest month) |   |   |   |   | 3167.9 | gal/day |   |   |   |   |
| July average, 112 pairs |   |   |   |   | 2782.88 | gal/day |   |   |   |   |
| June 15 to 30 average, 112 pairs |   |   |   |   | 2375.33 | gal/day |   |   |   |   |
| September 1 to 19 average, 112 pairs |   |   |   |   | 3117.68 | gal/day |   |   |   |   |
| Sept 20 to Oct 14 average, 112 dry cows |   |   |   |   | 1904 | gal/day |   |   |   |   |
| Read date | Day of use | Metered, gal | Used? 1/0 | Yest. high, F | Use for design, gal | 7-day average | Scaled to 112 pairs | Note | Dry cows against heat |   |
| 2025-06-16 | 2025-06-15 | 1707 | 1 | 79 | 1707 |   | 2276 | start | Slope, gal/day per deg F (84 cows) | 12.5409 |
| 2025-06-17 | 2025-06-16 | 1744 | 1 | 79 | 1744 |   | 2325.33 |   | Intercept | 455.329 |
| 2025-06-18 | 2025-06-17 | 1664 | 1 | 80 | 1664 |   | 2218.67 |   | August highs, average F | 88.6774 |
| 2025-06-19 | 2025-06-18 | 1696 | 1 | 79 | 1696 |   | 2261.33 |   | Dry cows in August, 112 head, gal/day | 2089.9 |
| 2025-06-20 | 2025-06-19 | 1730 | 1 | 77 | 1730 |   | 2306.67 |   | Same, hottest week (Aug 25-31) | 2257.72 |
| 2025-06-21 | 2025-06-20 | 1584 | 1 | 76 | 1584 |   | 2112 |   |   |   |
| 2025-06-22 | 2025-06-21 | 1722 | 1 | 75 | 1722 | 1692.43 | 2296 |   | Dry cows were metered only after 9/20, at highs of 71 to 84 F. |   |
| 2025-06-23 | 2025-06-22 | 1626 | 1 | 77 | 1626 | 1680.86 | 2168 |   | The fit carries them to August heat. Bulls (3) were in both periods. |   |
| 2025-06-24 | 2025-06-23 | 1905 | 1 | 83 | 1905 | 1703.86 | 2540 |   | P5 pond in July |   |
| 2025-06-25 | 2025-06-24 | 1767 | 1 | 80 | 1767 | 1718.57 | 2356 |   | July use, 112 pairs, gallons | 86269.3 |
| 2025-06-26 | 2025-06-25 | 1827 | 1 | 79 | 1827 | 1737.29 | 2436 |   | Pond surface on base map, sq ft | 11180 |
| 2025-06-27 | 2025-06-26 | 1850 | 1 | 81 | 1850 | 1754.43 | 2466.67 |   | Drop in the pond for cattle alone, ft | 1.0315 |
| 2025-06-28 | 2025-06-27 | 1785 | 1 | 82 | 1785 | 1783.14 | 2380 |   |   |   |
| 2025-06-29 | 2025-06-28 | 1954 | 1 | 82 | 1954 | 1816.29 | 2605.33 |   |   |   |
| 2025-06-30 | 2025-06-29 | 1897 | 1 | 79 | 1897 | 1855 | 2529.33 |   |   |   |
| 2025-07-01 | 2025-06-30 | 2046 | 1 | 80 | 2046 | 1875.14 | 2728 |   |   |   |
| 2025-07-02 | 2025-07-01 | 2104 | 1 | 83 | 2104 | 1923.29 | 2805.33 |   |   |   |
| 2025-07-03 | 2025-07-02 | 2012 | 1 | 78 | 2012 | 1949.71 | 2682.67 |   |   |   |
| 2025-07-04 | 2025-07-03 | 1966 | 1 | 78 | 1966 | 1966.29 | 2621.33 |   |   |   |
| 2025-07-05 | 2025-07-04 | 1988 | 1 | 74 | 1988 | 1995.29 | 2650.67 |   |   |   |
| 2025-07-06 | 2025-07-05 | 1874 | 1 | 73 | 1874 | 1983.86 | 2498.67 |   |   |   |
| 2025-07-07 | 2025-07-06 | 1853 | 1 | 70 | 1853 | 1977.57 | 2470.67 |   |   |   |
| 2025-07-08 | 2025-07-07 | 1897 | 1 | 74 | 1897 | 1956.29 | 2529.33 |   |   |   |
| 2025-07-09 | 2025-07-08 | 1891 | 1 | 73 | 1891 | 1925.86 | 2521.33 |   |   |   |
| 2025-07-10 | 2025-07-09 | 1957 | 1 | 77 | 1957 | 1918 | 2609.33 |   |   |   |
| 2025-07-11 | 2025-07-10 | 2168 | 1 | 80 | 2168 | 1946.86 | 2890.67 |   |   |   |
| 2025-07-12 | 2025-07-11 | 2103 | 1 | 81 | 2103 | 1963.29 | 2804 |   |   |   |
| 2025-07-13 | 2025-07-12 | 2014 | 1 | 74 | 2014 | 1983.29 | 2685.33 |   |   |   |
| 2025-07-14 | 2025-07-13 | 2003 | 1 | 75 | 2003 | 2004.71 | 2670.67 |   |   |   |
| 2025-07-15 | 2025-07-14 | 2029 | 1 | 78 | 2029 | 2023.57 | 2705.33 |   |   |   |
| 2025-07-16 | 2025-07-15 | 2109 | 1 | 80 | 2109 | 2054.71 | 2812 |   |   |   |
| 2025-07-17 | 2025-07-16 | 2016 | 1 | 77 | 2016 | 2063.14 | 2688 |   |   |   |
| 2025-07-18 | 2025-07-17 |   | 1 |   | 2053.67 | 2046.81 | 2738.22 | No reading 7/18 and 7/19. The 6,161 gal read on 7/20 is spread over 3 days |   |   |
| 2025-07-19 | 2025-07-18 |   | 1 |   | 2053.67 | 2039.76 | 2738.22 | No reading 7/18 and 7/19. The 6,161 gal read on 7/20 is spread over 3 days |   |   |
| 2025-07-20 | 2025-07-19 | 6161 | 1 | 77 | 2053.67 | 2045.43 | 2738.22 | No reading 7/18 and 7/19. The 6,161 gal read on 7/20 is spread over 3 days |   |   |
| 2025-07-21 | 2025-07-20 | 2124 | 1 | 83 | 2124 | 2062.71 | 2832 |   |   |   |
| 2025-07-22 | 2025-07-21 | 2115 | 1 | 81 | 2115 | 2075 | 2820 |   |   |   |
| 2025-07-23 | 2025-07-22 | 2291 | 1 | 82 | 2291 | 2101 | 3054.67 |   |   |   |
| 2025-07-24 | 2025-07-23 | 2243 | 1 | 86 | 2243 | 2133.43 | 2990.67 |   |   |   |
| 2025-07-25 | 2025-07-24 | 2174 | 1 | 83 | 2174 | 2150.62 | 2898.67 |   |   |   |
| 2025-07-26 | 2025-07-25 | 2262 | 1 | 83 | 2262 | 2180.38 | 3016 |   |   |   |
| 2025-07-27 | 2025-07-26 | 2347 | 1 | 84 | 2347 | 2222.29 | 3129.33 |   |   |   |
| 2025-07-28 | 2025-07-27 | 2192 | 1 | 85 | 2192 | 2232 | 2922.67 |   |   |   |
| 2025-07-29 | 2025-07-28 | 2182 | 1 | 81 | 2182 | 2241.57 | 2909.33 |   |   |   |
| 2025-07-30 | 2025-07-29 | 2200 | 1 | 82 | 2200 | 2228.57 | 2933.33 |   |   |   |
| 2025-07-31 | 2025-07-30 | 2256 | 1 | 88 | 2256 | 2230.43 | 3008 |   |   |   |
| 2025-08-01 | 2025-07-31 | 2171 | 1 | 82 | 2171 | 2230 | 2894.67 |   |   |   |

… (75 more rows in the original file)

(1 chart on this sheet)

**Sheet: OldHouseWell**

| Old House Well: unpumped, read 2023 to 2026 |   |   |   |   |
|---|---|---|---|---|
| Used only for the seasonal swing of the water table. Depth to water, ft below top of casing. |   |   |   |   |
| Date | Depth, ft | By | Note | Casing elevation differs between the log (305.6) and the survey (315.2, pt 1322). Only changes in depth are used here, so it does not matter to the design. |
| 2023-01-10 | 42.1 | AT | capped, not pumped since 2018. TOC el 305.6 |   |
| 2023-01-24 | 37.5 | AT |   |   |
| 2023-02-07 | 35.2 | KS |   |   |
| 2023-02-21 | 34 | KS |   |   |
| 2023-03-07 | 34.4 | AT |   |   |
| 2023-03-21 | 34.6 | KS |   |   |
| 2023-04-04 | 36.8 | AT |   |   |
| 2023-04-18 | 38.4 | KS |   |   |
| 2023-05-02 | 40.6 | AT |   |   |
| 2023-05-16 | 42.7 | AT |   |   |
| 2023-05-30 | 45.7 | AT |   |   |
| 2023-06-13 | 47.8 | KS |   |   |
| 2023-06-27 | 50.4 | KS |   |   |
| 2023-07-25 | 56.6 | AT |   |   |
| 2023-08-08 | 58.3 | AT |   |   |
| 2023-08-22 | 60 | AT |   |   |
| 2023-09-05 | 61.6 | KS |   |   |
| 2023-09-19 | 62.1 | AT |   |   |
| 2023-10-03 | 62.7 | AT |   |   |
| 2023-10-17 | 62.4 | KS |   |   |
| 2023-10-31 | 60.2 | AT |   |   |
| 2023-11-14 | 57.6 | AT |   |   |
| 2023-11-28 | 54.8 | AT |   |   |
| 2023-12-12 | 50.8 | KS |   |   |
| 2023-12-26 | 47.9 | KS |   |   |
| 2024-01-09 | 43.6 | AT |   |   |
| 2024-01-23 | 39.2 | AT |   |   |
| 2024-02-06 | 36.2 | AT |   |   |
| 2024-02-20 | 35.1 | KS |   |   |
| 2024-03-05 | 35.7 | AT |   |   |
| 2024-03-19 | 35.8 | KS |   |   |
| 2024-04-02 | 37.1 | KS |   |   |
| 2024-04-16 | 39.8 | AT |   |   |
| 2024-04-30 | 41.4 | AT |   |   |
| 2024-05-14 | 44.3 | KS |   |   |
| 2024-05-28 | 46.7 | KS |   |   |
| 2024-06-11 | 49.7 | KS |   |   |
| 2024-06-25 | 52.4 | AT |   |   |
| 2024-07-09 | 54.7 | AT |   |   |
| 2024-07-23 | 57.9 | KS |   |   |
| 2024-08-06 | 60 | AT |   |   |
| 2024-08-20 | 62.2 | AT | cap was off, put back |   |
| 2024-09-03 | 63.5 | KS |   |   |
| 2024-09-17 | 64.3 | AT |   |   |
| 2024-10-01 | 65.1 | AT |   |   |
| 2024-10-15 | 64.9 | AT |   |   |
| 2024-10-29 | 62.1 | KS |   |   |
| 2024-11-12 | 59.9 | AT |   |   |
| 2024-11-26 | 57 | KS |   |   |
| 2024-12-10 | 53.2 | AT |   |   |
| 2025-01-07 | 45.9 | AT |   |   |
| 2025-01-21 | 41 | AT |   |   |
| 2025-02-04 | 38.4 | AT |   |   |
| 2025-02-18 | 36.2 | AT |   |   |
| 2025-03-04 | 36.9 | AT |   |   |
| 2025-03-18 | 37.3 | AT |   |   |
| 2025-04-01 | 38.7 | KS |   |   |

… (24 more rows in the original file)

(1 chart on this sheet)

**Sheet: Well**

| Well W-1: long-term rating |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Semi-log method on the 24-hour test, carried to 180 days, from the dry-season water level. |   |   |   |   |   |   |   |   |
| 1. The test |   |   |   | Minutes | Depth, ft btoc | Q, gpm | Drawdown, ft | Remarks |
| Static before the test | 38.6 | ft btoc | Pump test sheet, 2/3/26 | 1 | 51.43 | 4 | 12.83 | pump on |
| Test rate | 3.9944 | gpm | Average of the bucket readings | 2 | 60.08 |   | 21.48 |   |
| Early slope, 30 to 240 min | 17.6936 | ft/log cycle |   | 3 | 66.48 |   | 27.88 |   |
| Late slope, 360 to 1,440 min | 37.8736 | ft/log cycle | The slope doubles after about 5 hours. The cone has reached the edge of the fracture zone. Use this one | 4 | 71.25 |   | 32.65 |   |
| Ratio, late to early | 2.1405 | x | About 2 = one no-flow boundary | 5 | 74.52 | 4 | 35.92 |   |
| Late intercept | 15.984 | ft btoc |   | 6 | 77.04 |   | 38.44 |   |
| Check from recovery: residual drawdown at 720 min | 18.02 | ft | Recovery sheet, 56.62 ft btoc | 8 | 80.34 |   | 41.74 |   |
| Recovery slope, residual / log10(t/t') | 37.7682 | ft/log cycle | Matches the late pumping slope, so the late slope is real | 10 | 82.52 | 4 | 43.92 |   |
|   |   |   |   | 12 | 84.46 |   | 45.86 |   |
| 2. Dry-season water level |   |   |   | 15 | 85.92 |   | 47.32 |   |
| Old House Well on the test morning | 35.9 | ft btoc | 2/3/26, same morning | 20 | 88.08 |   | 49.48 |   |
| Old House Well, lowest on record | 66.9 | ft btoc | 9/30/25. The yearly low has dropped about 2 ft a year since 2023 | 25 | 89.61 |   | 51.01 |   |
| Seasonal drop after a February test | 31 | ft | Assumed the same at W-1 (830 ft away) | 30 | 91.15 | 4 | 52.55 |   |
| W-1 static, end of dry season | 69.6 | ft btoc |   | 40 | 93.46 |   | 54.86 |   |
|   |   |   |   | 50 | 94.85 |   | 56.25 |   |
| 3. Rating |   |   |   | 60 | 96.11 | 3.9 | 57.51 |   |
| Lowest pumping level allowed | 151.6 | ft btoc | Top of perforations, 150 ft below ground | 75 | 97.83 |   | 59.23 |   |
| Drawdown available | 82 | ft |   | 90 | 99.25 |   | 60.65 |   |
| Drawdown after 180 days at the test rate | 182.418 | ft |   | 105 | 100.26 |   | 61.66 |   |
| WELL RATING | 1.7956 | gpm | Drawdown taken as proportional to rate | 120 | 101.21 | 3.9 | 62.61 |   |
| WELL RATING, per day | 2585.62 | gal/day | Pumping around the clock | 150 | 103.01 |   | 64.41 |   |
| System limit: FC-2 on the time switch | 2580 | gal/day | Must not exceed the rating | 180 | 104.65 |   | 66.05 |   |
| Driller estimate, 2019 | 12 | gpm | 2-hour air lift. Not used | 210 | 106.04 |   | 67.44 |   |
|   |   |   |   | 240 | 107.53 | 4 | 68.93 | sediment clear |
| 4. What if |   |   |   | 270 | 108.81 |   | 70.21 |   |
| Rating if February static were used by mistake | 2.4744 | gpm | Shows what the seasonal drop costs | 300 | 110.57 |   | 71.97 |   |
| Rating if the early slope held | 2.6595 | gpm | Shows what the boundary costs | 330 | 111.56 |   | 72.96 |   |
| Rating if the dry-season level falls 4 ft more | 1.708 | gpm | Two more years of the 2023-25 trend | 360 | 112.88 | 4.1 | 74.28 |   |
|   |   |   |   | 420 | 115.27 | 4 | 76.67 | Q drifted, opened valve a hair |
| 5. Does it carry the average day in the heaviest month? |   |   |   | 480 | 117.52 | 4 | 78.92 |   |
| Case | gal/day | Passes? | Comment | 540 | 119.48 |   | 80.88 |   |
| Application: 112 pairs at 15 gal | 1680 | yes | Passed on paper only. The meter shows twice this | 600 | 120.98 | 3.9 | 82.38 |   |
| 112 pairs on troughs through August, as the 2027 plan is drawn | 3167.9 | NO | Short by about 590 gal/day. Tanks cannot make up a whole month | 660 | 122.84 |   | 84.24 |   |
| Plan A (recommended), June (pairs, P3) | 2375.33 | yes | Heaviest month left on the well | 720 | 124.31 | 4 | 85.71 | temp 61F |
| Plan A (recommended), August (dry cows, P4) | 2089.9 | yes | Calves shipped by August 1 | 780 | 125.69 |   | 87.09 |   |
| Plan B: 90 pairs, weaned 9/20 | 2545.64 | yes | Fewer pairs instead of early calves | 840 | 126.57 | 4 | 87.97 |   |
| Most pairs the well carries in August, weaned 9/20 | 91.2149 | pairs | Use 90 | 900 | 128.01 |   | 89.41 |   |
|   |   |   |   | 960 | 128.95 | 4 | 90.35 |   |
| 6. Pumping level month by month (superposition, late slope) |   |   |   | 1020 | 129.86 |   | 91.26 |   |
| See sheet WellMonths. |   |   |   | 1080 | 130.74 | 4 | 92.14 |   |
|   |   |   |   | 1140 | 131.87 |   | 93.27 |   |
|   |   |   |   | 1200 | 132.55 | 4 | 93.95 |   |
|   |   |   |   | 1260 | 133.44 |   | 94.84 |   |
|   |   |   |   | 1320 | 134.05 | 4.1 | 95.45 |   |
|   |   |   |   | 1380 | 135 |   | 96.4 |   |
|   |   |   |   | 1440 | 135.61 | 4 | 97.01 | pump off 08:00 |
|   |   |   |   | Min. off | Depth, ft btoc | t/t' | Residual, ft |   |
|   |   |   |   | 1 | 122.73 | 1441 | 84.13 |   |
|   |   |   |   | 2 | 114.17 | 721 | 75.57 |   |
|   |   |   |   | 4 | 103.17 | 361 | 64.57 |   |
|   |   |   |   | 6 | 97.14 | 241 | 58.54 |   |
|   |   |   |   | 10 | 91.66 | 145 | 53.06 |   |
|   |   |   |   | 15 | 88.55 | 97 | 49.95 |   |
|   |   |   |   | 20 | 86.36 | 73 | 47.76 |   |
|   |   |   |   | 30 | 83.53 | 49 | 44.93 |   |
|   |   |   |   | 45 | 80.49 | 33 | 41.89 |   |
|   |   |   |   | 60 | 78.82 | 25 | 40.22 |   |

… (7 more rows in the original file)

(1 chart on this sheet)

**Sheet: WellMonths**

| W-1 pumping level through the dry season |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Superposition of monthly average pumping on the late slope. Limit is the top of perforations. |   |   |   |   |   |   |   |   |
| Month | Days | End day | Static, ft btoc | As drawn: 112 pairs to 9/20, gal/day | As drawn: level at month end | Plan A: gal/day | Plan A: level at month end | Plan A above limit by, ft |
| May | 31 | 31 | 50.7 | 2375.33 | 114.083 | 2375.33 | 114.083 | 37.5168 |
| June | 30 | 61 | 58.8 | 2375.33 | 126.781 | 2375.33 | 126.781 | 24.8191 |
| July | 31 | 92 | 63.8 | 2782.88 | 145.447 | 0 | 71.1888 | 80.4112 |
| August | 31 | 123 | 67.5 | 3167.9 | 162.201 | 2089.9 | 127.92 | 23.6802 |
| September | 30 | 153 | 69.6 | 2672.67 | 153.82 | 1904 | 127.924 | 23.6762 |
| October | 31 | 184 | 69.5 | 1904 | 134.248 | 1904 | 129.183 | 22.4171 |
| Deepest |   |   |   |   | 162.201 |   | 129.183 | 22.4171 |
| Limit |   |   |   |   | 151.6 |   | 151.6 |   |
| May has no meter data; June is used for it, which is on the high side. |   |   |   |   |   |   |   |   |
| In practice the pump cycles at 2.0 gpm, which puts the level a few feet lower than this during a run (allow 5 ft). |   |   |   |   |   |   |   |   |
| As drawn is what the herd would ask for. The well would be at or past its limit by late August and the time switch would hold it to 2,580 gal/day. |   |   |   |   |   |   |   |   |

**Sheet: TankBalance**

| Tank balance, day by day, on 2025 weather |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Starts full. Supply is what the pump may deliver in a day. Level = water above the low mark, gal. |   |   |   |   |   |   |   |   |   |   |
| Results |   |   |   |   |   |   |   |   |   |   |
| Days with less than 3 design days in the tanks |   |   |   | 76 |   | 0 |   | 2 |   | 0 |
| Lowest water in the tanks, gal |   |   |   | 0 |   | 12932.7 |   | 10234.1 |   | 10980.7 |
| Days the tanks run dry |   |   |   | 36 |   | 0 |   | 0 |   | 0 |
| Day | Supply, gal | 112-pair use, gal | As drawn: demand | As drawn: in tanks | Plan A: demand | Plan A: in tanks | Plan A, ships 8/7: demand | Plan A, ships 8/7: in tanks | Plan B: demand | Plan B: in tanks |
| As drawn = 2027 plan, all on troughs.  Plan A = recommended: pond in July, calves gone by 8/1.  Plan B = 90 pairs, pond in July, calves gone 9/20. |   |   |   |   |   |   |   |   |   |   |
| start |   |   |   | 13080.7 |   | 13080.7 |   | 13080.7 |   | 13080.7 |
| 2025-06-16 | 2580 | 2325.33 | 2325.33 | 13080.7 | 2325.33 | 13080.7 | 2325.33 | 13080.7 | 1868.57 | 13080.7 |
| 2025-06-17 | 2580 | 2218.67 | 2218.67 | 13080.7 | 2218.67 | 13080.7 | 2218.67 | 13080.7 | 1782.86 | 13080.7 |
| 2025-06-18 | 2580 | 2261.33 | 2261.33 | 13080.7 | 2261.33 | 13080.7 | 2261.33 | 13080.7 | 1817.14 | 13080.7 |
| 2025-06-19 | 2580 | 2306.67 | 2306.67 | 13080.7 | 2306.67 | 13080.7 | 2306.67 | 13080.7 | 1853.57 | 13080.7 |
| 2025-06-20 | 2580 | 2112 | 2112 | 13080.7 | 2112 | 13080.7 | 2112 | 13080.7 | 1697.14 | 13080.7 |
| 2025-06-21 | 2580 | 2296 | 2296 | 13080.7 | 2296 | 13080.7 | 2296 | 13080.7 | 1845 | 13080.7 |
| 2025-06-22 | 2580 | 2168 | 2168 | 13080.7 | 2168 | 13080.7 | 2168 | 13080.7 | 1742.14 | 13080.7 |
| 2025-06-23 | 2580 | 2540 | 2540 | 13080.7 | 2540 | 13080.7 | 2540 | 13080.7 | 2041.07 | 13080.7 |
| 2025-06-24 | 2580 | 2356 | 2356 | 13080.7 | 2356 | 13080.7 | 2356 | 13080.7 | 1893.21 | 13080.7 |
| 2025-06-25 | 2580 | 2436 | 2436 | 13080.7 | 2436 | 13080.7 | 2436 | 13080.7 | 1957.5 | 13080.7 |
| 2025-06-26 | 2580 | 2466.67 | 2466.67 | 13080.7 | 2466.67 | 13080.7 | 2466.67 | 13080.7 | 1982.14 | 13080.7 |
| 2025-06-27 | 2580 | 2380 | 2380 | 13080.7 | 2380 | 13080.7 | 2380 | 13080.7 | 1912.5 | 13080.7 |
| 2025-06-28 | 2580 | 2605.33 | 2605.33 | 13055.4 | 2605.33 | 13055.4 | 2605.33 | 13055.4 | 2093.57 | 13080.7 |
| 2025-06-29 | 2580 | 2529.33 | 2529.33 | 13080.7 | 2529.33 | 13080.7 | 2529.33 | 13080.7 | 2032.5 | 13080.7 |
| 2025-06-30 | 2580 | 2728 | 2728 | 12932.7 | 2728 | 12932.7 | 2728 | 12932.7 | 2192.14 | 13080.7 |
| 2025-07-01 | 2580 | 2805.33 | 2805.33 | 12707.4 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-02 | 2580 | 2682.67 | 2682.67 | 12604.7 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-03 | 2580 | 2621.33 | 2621.33 | 12563.4 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-04 | 2580 | 2650.67 | 2650.67 | 12492.7 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-05 | 2580 | 2498.67 | 2498.67 | 12574.1 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-06 | 2580 | 2470.67 | 2470.67 | 12683.4 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-07 | 2580 | 2529.33 | 2529.33 | 12734.1 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-08 | 2580 | 2521.33 | 2521.33 | 12792.7 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-09 | 2580 | 2609.33 | 2609.33 | 12763.4 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-10 | 2580 | 2890.67 | 2890.67 | 12452.7 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-11 | 2580 | 2804 | 2804 | 12228.7 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-12 | 2580 | 2685.33 | 2685.33 | 12123.4 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-13 | 2580 | 2670.67 | 2670.67 | 12032.7 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-14 | 2580 | 2705.33 | 2705.33 | 11907.4 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-15 | 2580 | 2812 | 2812 | 11675.4 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-16 | 2580 | 2688 | 2688 | 11567.4 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-17 | 2580 | 2738.22 | 2738.22 | 11409.2 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-18 | 2580 | 2738.22 | 2738.22 | 11250.9 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-19 | 2580 | 2738.22 | 2738.22 | 11092.7 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-20 | 2580 | 2832 | 2832 | 10840.7 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-21 | 2580 | 2820 | 2820 | 10600.7 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-22 | 2580 | 3054.67 | 3054.67 | 10126.1 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-23 | 2580 | 2990.67 | 2990.67 | 9715.39 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-24 | 2580 | 2898.67 | 2898.67 | 9396.73 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-25 | 2580 | 3016 | 3016 | 8960.73 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-26 | 2580 | 3129.33 | 3129.33 | 8411.39 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-27 | 2580 | 2922.67 | 2922.67 | 8068.73 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-28 | 2580 | 2909.33 | 2909.33 | 7739.39 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-29 | 2580 | 2933.33 | 2933.33 | 7386.06 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-30 | 2580 | 3008 | 3008 | 6958.06 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-07-31 | 2580 | 2894.67 | 2894.67 | 6643.39 | 0 | 13080.7 | 0 | 13080.7 | 0 | 13080.7 |
| 2025-08-01 | 2580 | 2957.33 | 2957.33 | 6266.06 | 2045.13 | 13080.7 | 2957.33 | 12703.4 | 2376.43 | 13080.7 |
| 2025-08-02 | 2580 | 2976 | 2976 | 5870.06 | 2045.13 | 13080.7 | 2976 | 12307.4 | 2391.43 | 13080.7 |
| 2025-08-03 | 2580 | 2848 | 2848 | 5602.06 | 1994.96 | 13080.7 | 2848 | 12039.4 | 2288.57 | 13080.7 |
| 2025-08-04 | 2580 | 3158.67 | 3158.67 | 5023.39 | 2112.01 | 13080.7 | 3158.67 | 11460.7 | 2538.21 | 13080.7 |
| 2025-08-05 | 2580 | 3104 | 3104 | 4499.39 | 2128.73 | 13080.7 | 3104 | 10936.7 | 2494.29 | 13080.7 |

… (70 more rows in the original file)

(1 chart on this sheet)

**Sheet: Storage**

| Storage at Site B |   |   |   |   |
|---|---|---|---|---|
| Easement C-6: at most 3 tanks, 15,000 gal in total, 10 ft tall. Award: at least 10,000 gal. Criteria: 3 days in hand. |   |   |   |   |
| Tanks: three LP-5000, 142 in. x 91 in. |   |   |   | Ground, ft |
| Tanks | 3 | each | Design | 611.43 |
| Nominal volume, each | 5000 | gal | Supplier quote 26-0388 | 611.57 |
| Diameter | 142 | in. | Supplier quote | 611.65 |
| Overall height | 91 | in. | Supplier quote | 611.67 |
| Gallons per foot of depth, each | 822.687 | gal/ft | Outside diameter; wall is thin | 611.7 |
| Nominal storage | 15000 | gal |   | 611.72 |
| Usable: low level to pump stop | 13080.7 | gal |   | 611.75 |
| In hand when the pump starts | 11106.3 | gal |   | 611.8 |
| Needed: 3 days of design demand | 10752 | gal |   | 611.85 |
| 3 days in hand at pump start? | OK |   |   | 611.9 |
| Days in hand at pump start | 3.0988 | days | Full herd, hottest week | 611.62 |
| Two tanks instead: in hand at pump start | 7404.18 | gal | Short of 3 days. This is why there is a third tank | 611.76 |
| Height above finished grade | 7.5833 | ft | Limit 10 ft | 611.84 |
| Easement and award limits met? | OK |   |   | 611.86 |
|   |   |   |   | 611.89 |
| Pad (50 x 20 ft, E 13895 to 13945, N 22882 to 22902) |   |   |   | 611.91 |
| Finished grade, top of base | 612 | ft |   | 611.93 |
| Subgrade | 611.5 | ft | 6 in. class 2 base | 611.97 |
| Cut | 15.4352 | cu yd | 5 ft grid on Luz OBrien's survey, column F | 612.02 |
| Fill | 0.0648 | cu yd |   | 612.07 |
| Deepest cut | 0.82 | ft | Limit 4 ft (easement C-8). At most 0.9 ft at the NE corner | 611.71 |
| Deepest fill | 0.07 | ft |   | 611.85 |
|   |   |   |   | 611.93 |
| Earthquake restraint, one tank, working stress |   |   |   | 611.95 |
| S\_DS, assumed | 1.2 | g | ASSUMED for West Marin. Engineer of record to confirm for the site | 611.97 |
| R for plastic tank on grade | 1.5 |   | ASCE 7, "all other" ground-supported tanks | 612 |
| Water weight, full | 41167.3 | lb |   | 612.03 |
| Share of water that moves with the tank | 0.5483 |   | ASCE 7 / ACI 350.3 impulsive ratio | 612.09 |
| Empty tank weight | 900 | lb | Assumed, confirm on cut sheet | 612.15 |
| Sideways force, 0.7E | 13143.4 | lb |   | 612.2 |
| Friction with uplift, coefficient 0.35 | 6360.57 | lb |   | 611.78 |
| Force left for the anchors | 6782.8 | lb |   | 611.92 |
| Each of 4 anchors, 2 working in any direction | 3391.4 | lb | Specify 3,500 lb working load each | 612.01 |
| Overturning safety | 3.4087 | x | Over 1.5: the tank does not tip | 612.03 |
|   |   |   |   | 612.05 |
|   |   |   |   | 612.09 |
|   |   |   |   | 612.14 |
|   |   |   |   | 612.2 |
|   |   |   |   | 612.27 |
|   |   |   |   | 612.32 |

**Sheet: Hydraulics**

| Gravity lines: pressure at every survey station |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| One trough running at the design rate. Tank at low level for flowing, at full level for static. Pressures at pipe centreline. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pipe table (PE 4710, ASTM D3035, supplier quote) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pipe | OD, in. | Wall, in. | ID, in. | Rated psi | Loss at QD, ft/100 | Speed at QD, ft/s |   |   |   |   |   |   |   |
| 1" SDR 9 | 1.315 | 0.146 | 1.023 | 250 | 6.2078 | 3.886 |   | Loss = 0.2083 (100/C)^1.852 Q^1.852 / d^4.8655, ft per 100 ft. Minor losses added on top (Inputs). |   |   |   |   |   |
| 1-1/4" SDR 11 | 1.66 | 0.151 | 1.358 | 200 | 1.5645 | 2.2052 |   |   |   |   |   |   |   |
| 1-1/2" SDR 11 | 1.9 | 0.173 | 1.554 | 200 | 0.8119 | 1.684 |   |   |   |   |   |   |   |
| 2" SDR 11 | 2.375 | 0.216 | 1.943 | 200 | 0.2738 | 1.0772 |   |   |   |   |   |   |   |
| Line C2: tanks to T-4 over the saddle at 12+50 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Station | Ground, ft | Pipe, ft | From tank, ft | ID, in. | Step loss, ft | Total loss, ft | Static grade, ft | Flowing grade, ft | Static, psi | Flowing, psi | Static, % of class | 5 psi past 200 ft? | Note |
| 0+00.00 | 611.97 | 609.87 | 0 | 1.943 | 0 | 0 | 618 | 612.5 | 3.5195 | 1.1385 | 0.0176 | n/a |   |
| 0+50.00 | 609.84 | 607.74 | 50 | 1.943 | 0.1506 | 0.1506 | 618 | 612.349 | 4.4416 | 1.9954 | 0.0222 | n/a |   |
| 1+00.00 | 605.02 | 602.92 | 100 | 1.943 | 0.1506 | 0.3012 | 618 | 612.199 | 6.5281 | 4.0168 | 0.0326 | n/a |   |
| 1+50.00 | 598.78 | 596.68 | 150 | 1.943 | 0.1506 | 0.4518 | 618 | 612.048 | 9.2294 | 6.6529 | 0.0461 | n/a |   |
| 2+00.00 | 591.73 | 589.63 | 200 | 1.943 | 0.1506 | 0.6023 | 618 | 611.898 | 12.2814 | 9.6397 | 0.0614 | OK |   |
| 2+50.00 | 584.72 | 582.62 | 250 | 1.943 | 0.1506 | 0.7529 | 618 | 611.747 | 15.316 | 12.6091 | 0.0766 | OK |   |
| 2+63.06 | 582.96 | 580.86 | 263.06 | 1.943 | 0.0393 | 0.7923 | 618 | 611.708 | 16.0779 | 13.354 | 0.0804 | OK |   |
| 3+00.00 | 578.68 | 576.58 | 300 | 1.943 | 0.1113 | 0.9035 | 618 | 611.596 | 17.9307 | 15.1587 | 0.0897 | OK |   |
| 3+50.00 | 574.11 | 572.01 | 350 | 1.943 | 0.1506 | 1.0541 | 618 | 611.446 | 19.9091 | 17.0718 | 0.0995 | OK |   |
| 4+00.00 | 571.38 | 569.28 | 400 | 1.943 | 0.1506 | 1.2047 | 618 | 611.295 | 21.0909 | 18.1884 | 0.1055 | OK |   |
| 4+50.00 | 570.14 | 568.04 | 450 | 1.943 | 0.1506 | 1.3553 | 618 | 611.145 | 21.6277 | 18.6601 | 0.1081 | OK |   |
| 5+00.00 | 569.4 | 567.3 | 500 | 1.943 | 0.1506 | 1.5059 | 618 | 610.994 | 21.9481 | 18.9152 | 0.1097 | OK | Low point, drain DV-1 |
| 5+03.11 | 569.5 | 567.4 | 503.11 | 1.943 | 0.0094 | 1.5152 | 618 | 610.985 | 21.9048 | 18.8679 | 0.1095 | OK |   |
| 5+50.00 | 570.67 | 568.57 | 550 | 1.943 | 0.1412 | 1.6564 | 618 | 610.844 | 21.3983 | 18.3002 | 0.107 | OK |   |
| 6+00.00 | 571.89 | 569.79 | 600 | 1.943 | 0.1506 | 1.807 | 618 | 610.693 | 20.8701 | 17.7069 | 0.1044 | OK |   |
| 6+50.00 | 573.32 | 571.22 | 650 | 1.943 | 0.1506 | 1.9576 | 618 | 610.542 | 20.2511 | 17.0227 | 0.1013 | OK |   |
| 7+00.00 | 574.66 | 572.56 | 700 | 1.943 | 0.1506 | 2.1082 | 618 | 610.392 | 19.671 | 16.3774 | 0.0984 | OK |   |
| 7+09.27 | 574.81 | 572.71 | 709.27 | 1.943 | 0.0279 | 2.1361 | 618 | 610.364 | 19.6061 | 16.3004 | 0.098 | OK |   |
| 7+50.00 | 575.69 | 573.59 | 750 | 1.943 | 0.1227 | 2.2588 | 618 | 610.241 | 19.2251 | 15.8663 | 0.0961 | OK |   |
| 8+00.00 | 577.08 | 574.98 | 800 | 1.943 | 0.1506 | 2.4094 | 618 | 610.091 | 18.6234 | 15.1994 | 0.0931 | OK |   |
| 8+50.00 | 578.88 | 576.78 | 850 | 1.943 | 0.1506 | 2.56 | 618 | 609.94 | 17.8442 | 14.355 | 0.0892 | OK |   |
| 9+00.00 | 581.26 | 579.16 | 900 | 1.943 | 0.1506 | 2.7105 | 618 | 609.789 | 16.8139 | 13.2595 | 0.0841 | OK |   |
| 9+50.00 | 584.25 | 582.15 | 950 | 1.943 | 0.1506 | 2.8611 | 618 | 609.639 | 15.5195 | 11.8999 | 0.0776 | OK |   |
| 9+51.80 | 584.34 | 582.24 | 951.8 | 1.943 | 0.0054 | 2.8666 | 618 | 609.633 | 15.4805 | 11.8586 | 0.0774 | OK |   |
| 10+00.00 | 587.88 | 585.78 | 1000 | 1.943 | 0.1452 | 3.0117 | 618 | 609.488 | 13.9481 | 10.2633 | 0.0697 | OK |   |
| 10+50.00 | 591.47 | 589.37 | 1050 | 1.943 | 0.1506 | 3.1623 | 618 | 609.338 | 12.3939 | 8.644 | 0.062 | OK |   |
| 11+00.00 | 594.5 | 592.4 | 1100 | 1.943 | 0.1506 | 3.3129 | 618 | 609.187 | 11.0823 | 7.2671 | 0.0554 | OK |   |
| 11+50.00 | 596.41 | 594.31 | 1150 | 1.943 | 0.1506 | 3.4635 | 618 | 609.037 | 10.2554 | 6.3751 | 0.0513 | OK |   |
| 11+98.03 | 596.49 | 594.39 | 1198.03 | 1.943 | 0.1447 | 3.6081 | 618 | 608.892 | 10.2208 | 6.2779 | 0.0511 | OK |   |
| 12+00.00 | 596.55 | 594.45 | 1200 | 1.943 | 0.0059 | 3.6141 | 618 | 608.886 | 10.1948 | 6.2493 | 0.051 | OK |   |
| 12+50.00 | 596.83 | 594.73 | 1250 | 1.943 | 0.1506 | 3.7646 | 618 | 608.735 | 10.0736 | 6.0629 | 0.0504 | OK | Crest, air valve AV-3 |
| 13+00.00 | 595.61 | 593.51 | 1300 | 1.943 | 0.1506 | 3.9152 | 618 | 608.585 | 10.6017 | 6.5259 | 0.053 | OK |   |
| 13+50.00 | 593.21 | 591.11 | 1350 | 1.943 | 0.1506 | 4.0658 | 618 | 608.434 | 11.6407 | 7.4996 | 0.0582 | OK |   |
| 14+00.00 | 589.73 | 587.63 | 1400 | 1.943 | 0.1506 | 4.2164 | 618 | 608.284 | 13.1472 | 8.941 | 0.0657 | OK |   |
| 14+50.00 | 585.31 | 583.21 | 1450 | 1.943 | 0.1506 | 4.367 | 618 | 608.133 | 15.0606 | 10.7892 | 0.0753 | OK |   |
| 14+69.18 | 583.39 | 581.29 | 1469.18 | 1.943 | 0.0578 | 4.4248 | 618 | 608.075 | 15.8918 | 11.5953 | 0.0795 | OK | 2 in. ends, 1-1/4 in. starts |
| 15+00.00 | 582.13 | 580.03 | 1500 | 1.358 | 0.5304 | 4.9551 | 618 | 607.545 | 16.4372 | 11.9112 | 0.0822 | OK |   |
| 15+50.00 | 579.39 | 577.29 | 1550 | 1.358 | 0.8604 | 5.8156 | 618 | 606.684 | 17.6234 | 12.7249 | 0.0881 | OK |   |
| 16+00.00 | 574.83 | 572.73 | 1600 | 1.358 | 0.8604 | 6.676 | 618 | 605.824 | 19.5974 | 14.3264 | 0.098 | OK |   |
| 16+50.00 | 569.36 | 567.26 | 1650 | 1.358 | 0.8604 | 7.5365 | 618 | 604.963 | 21.9654 | 16.3219 | 0.1098 | OK |   |
| 17+00.00 | 563.41 | 561.31 | 1700 | 1.358 | 0.8604 | 8.3969 | 618 | 604.103 | 24.5411 | 18.5251 | 0.1227 | OK |   |
| 17+50.00 | 557.19 | 555.09 | 1750 | 1.358 | 0.8604 | 9.2574 | 618 | 603.243 | 27.2338 | 20.8453 | 0.1362 | OK |   |
| 18+00.00 | 551.02 | 548.92 | 1800 | 1.358 | 0.8604 | 10.1178 | 618 | 602.382 | 29.9048 | 23.1438 | 0.1495 | OK |   |
| 18+30.43 | 547.4 | 545.3 | 1830.43 | 1.358 | 0.5237 | 10.6415 | 618 | 601.859 | 31.4719 | 24.4842 | 0.1574 | OK |   |
| 18+50.00 | 545.56 | 543.46 | 1850 | 1.358 | 0.3368 | 10.9783 | 618 | 601.522 | 32.2684 | 25.135 | 0.1613 | OK |   |
| 19+00.00 | 541.1 | 539 | 1900 | 1.358 | 0.8604 | 11.8387 | 618 | 600.661 | 34.1991 | 26.6932 | 0.171 | OK |   |
| 19+50.00 | 536.59 | 534.49 | 1950 | 1.358 | 0.8604 | 12.6992 | 618 | 599.801 | 36.1515 | 28.2731 | 0.1808 | OK |   |
| 20+00.00 | 532.55 | 530.45 | 2000 | 1.358 | 0.8604 | 13.5596 | 618 | 598.94 | 37.9004 | 29.6495 | 0.1895 | OK |   |
| 20+50.00 | 528.4 | 526.3 | 2050 | 1.358 | 0.8604 | 14.4201 | 618 | 598.08 | 39.697 | 31.0736 | 0.1985 | OK |   |
| 21+00.00 | 524.54 | 522.44 | 2100 | 1.358 | 0.8604 | 15.2805 | 618 | 597.22 | 41.368 | 32.3721 | 0.2068 | OK |   |

… (114 more rows in the original file)

**Sheet: Pump**

| Pump and rising main |   |   |   |
|---|---|---|---|
| KS3-18, 3/4 hp, 230 V single phase, held to 2.0 gpm by FC-2. |   |   |   |
| Head needed at 2.0 gpm, worst case |   |   |   |
| Pumping level at the limit | 112.1 | ft | 150 ft below ground |
| Lift to the tank fill | 506.5 | ft |   |
| Rising main length | 3144.5 | ft | Line A, survey |
| Rising main friction, 1 in. SDR 9 | 10.9893 | ft |   |
| Drop pipe friction, 195 ft of 1 in. Sch 80 | 0.857 | ft |   |
| Check valves, meter, fittings | 6 | ft | Allowance |
| FC-2, least working pressure | 15 | psi | Supplier list |
| TOTAL HEAD NEEDED | 558.996 | ft |   |
| Pumps on the list at 2 gpm |   |   |   |
| Model | Head at 2 gpm, ft | Margin, ft | Finding |
| KS3-14, 1/2 hp | 460 | -98.9963 | Cannot lift to the tank |
| KS3-18, 3/4 hp | 600 | 41.0037 | PICKED. Smallest that works |
| KS5-12, 3/4 hp | 515 | -43.9963 | Short |
| KS5-17, 1 hp | 735 | 176.004 | Works, but runs far left on its curve and costs more |
| KS10-19, 2 hp | 735 | 176.004 | Far too big for the well |
| Pressures at the wellhead |   |   |   |
| Rising main at W-1, pump off | 155.238 | psi | Held by the check valves |
| Rising main at W-1, pumping | 159.995 | psi |   |
| Share of SDR 9 class (250 psi) | 0.64 |   | Stays under 72%, so no separate surge study is needed (CPS 430 practice) |
| Share if SDR 11 were used (200 psi) | 0.8 |   | Over 72%. This is why the rising main is SDR 9 |
| Pump shutoff head | 690 | ft | Supplier list |
| Dead-head pressure at W-1, winter water level | 282.684 | psi | If a valve is shut on a running pump. Over the pipe rating, so a relief valve is needed |
| RV-1 setting | 200 | psi | Above working, below pipe class |
| RV-1 setting between working pressure and class? | OK |   |   |
| FC-2: pressure across it, worst case low | 32.7505 | psi | Needs 15 |
| FC-2: pressure across it, winter start | 81.6683 | psi | Limit 200 |
| Fittings between pump and FC-2 see up to | 298.701 | psi | At the pump. Use Sch 80 PVC drop pipe and 300 psi fittings |
| Running time |   |   |   |
| Hours a day, June average | 19.7944 | hr |   |
| Hours a day, August average, recommended | 17.4158 | hr |   |
| Hours to fill empty tanks, no cattle drinking | 119.29 | hr | At 21.5 hr a day this is about 6 days |
| Wire |   |   |   |
| One-way length: 190 ft feeder + 205 ft in the well | 395 | ft | Keith's 190 ft. Straight line from panel to well is 83 ft |
| Motor current, service factor | 8 | amp | Typical 3/4 hp, 230 V. Confirm on nameplate |
| Voltage drop, No. 10 copper | 0.0341 |   | Keep under 5% |
| Voltage drop, No. 12 copper | 0.0544 |   | Over 5%. Use No. 10 |

**Sheet: UnitPrices**

| Unit prices |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Hours, equipment and material: K. Cruz, 3/4/26. Supplier items: North Bay Ag Pipe quote 26-0388, 3/3/26. |   |   |   |   |   |   |   |   |
|   | Crew rate used, \$/hr | 119 | State bond money makes this a public works job. DIR wages apply (Labor Code 1720 and after). Award terms sec. 6. |   |   |   |   |   |
|   | Shop rate | 64 |   |   |   |   |   |   |
|   | State prevailing wage (DIR) rate | 119 |   |   |   |   |   |   |
|   | Overhead and profit | 0.15 |   |   |   |   |   |   |
|   | Sales tax on material | 0.0825 |   |   |   |   |   |   |
|   | Pipe waste | 0.03 |   |   |   |   |   |   |
| Code | Work item | Unit | Hours | Equip. \$ | Material \$ | Unit price, \$ | At shop rate, \$ | Formula: (hr x rate + equip + mat x (1+tax)) x (1+O&amp;P) |
| M1 | Mobilize / demobilize (one mobilization) | LS | 26 | 4200 | 0 | 8388.1 | 6743.6 |   |
| E1 | Trench restoration: regrade, rangeland seed, weed-free straw, water bars | LF trench | 0.007 | 0.22 | 0.46 | 1.7836 | 1.3408 |   |
| T1 | Trench 30 in. deep, 6 in. bedding from screened spoil, backfill, tracer wire + tape (common earth) | LF trench | 0.046 | 2.55 | 0.62 | 9.9994 | 7.0899 |   |
| T2 | ADD to T1 where rock is in the trench | LF rock | 0.115 | 8.9 | 1.35 | 27.6533 | 20.3796 |   |
| T3 | Second (or third) PE line laid in a trench already open | LF line | 0.005 | 0.12 | 0.05 | 0.8845 | 0.5682 |   |
| P1 | Fuse, string, lay and pressure-test PE pipe, any size to 2 in. (pipe by supplier, see Supplier tab) | LF pipe | 0.01 | 0.32 | 0.08 | 1.8361 | 1.2036 |   |
| S1 | Tank pad: cut/fill bench, compact, 6 in. class 2 AB, per tank | EA | 15 | 680 | 560 | 3531.88 | 2583.13 |   |
| S2 | Set 5,000-gal poly tank: restraint anchors, flex connections, manifold, overflow, screened vent (tank by supplier) | EA | 12 | 390 | 1240 | 3634.34 | 2875.34 |   |
| S3 | 15,000-gal bolted steel tank on ring footing, erected, complete | LS | 190 | 5200 | 38400 | 79784.7 | 67767.2 |   |
| W1 | Equip well: set pump, drop pipe, pitless, sanitary seal, controls (pump by supplier) | LS | 32 | 1150 | 2350 | 8627.16 | 6603.16 |   |
| W2 | Electrical: 240 V feeder in conduit barn panel to wellhead, disconnect, 190 ft | LS | 24 | 310 | 1980 | 6105.75 | 4587.75 |   |
| W3 | Tank-to-well level control, 3,150 ft (float switch + radio pair, battery/solar at tank) | LS | 12 | 60 | 2680 | 5047.47 | 4288.47 |   |
| W4 | Totalizing meter, sample tap, check valve assembly at wellhead | LS | 5 | 0 | 690 | 1543.21 | 1226.96 |   |
| G1 | Trough set on compacted pad with 12 ft geotextile and rock apron, float box, riser, overflow drain (trough by supplier) | EA | 24 | 760 | 1720 | 6299.59 | 4781.59 |   |
| V1 | Pressure-reducing station in box: PRV, strainer, gauge taps, isolation and bypass | EA | 10 | 140 | 1240 | 3073.14 | 2440.64 |   |
| V2 | Combination air/vacuum valve in box | EA | 4.5 | 40 | 285 | 1016.61 | 731.989 |   |
| V3 | Isolation or drain/flush valve in box | EA | 3 | 25 | 160 | 638.48 | 448.73 |   |
| X1 | Gulch crossing: open cut in dry season, HDPE sleeve, rock armor, bank restoration | EA | 52 | 2900 | 2750 | 13874.6 | 10585.6 |   |
| F1 | Creek exclusion fence, 4-strand wildlife-friendly (smooth top and bottom), steel posts | LF | 0.074 | 0.52 | 3.3 | 14.833 | 10.1525 |   |
| F2 | 16 ft ranch gate, set | EA | 5 | 40 | 430 | 1265.55 | 949.296 |   |
|   | Supplier item | Unit | Quote \$ |   |   | Installed-price share, \$ |   | Quote x (1+tax) x (1+O&amp;P), pipe + 3% waste |
| P1S9 | Pipe 1 in. SDR 9 | LF | 0.88 |   |   | 1.1284 |   |   |
| P125 | Pipe 1-1/4 in. SDR 11 | LF | 1.12 |   |   | 1.4361 |   |   |
| P2 | Pipe 2 in. SDR 11 | LF | 2.24 |   |   | 2.8722 |   |   |
| LP5 | Tank LP-5000 | EA | 7350 |   |   | 9149.83 |   |   |
| KS3 | Pump KS3-18 | EA | 2280 |   |   | 2838.32 |   |   |
| DR1 | Dry-run protector DR-1 | EA | 285 |   |   | 354.789 |   |   |
| RV1 | Relief valve RV-1 | EA | 122 |   |   | 151.875 |   |   |
| FC2 | Flow control FC-2 | EA | 68 |   |   | 84.6515 |   |   |
| TR | Trough TR-10 | EA | 1890 |   |   | 2352.81 |   |   |
| FV | Float valve FV-1 | EA | 185 |   |   | 230.302 |   |   |
| WE | Wildlife ramp WE-1 | EA | 95 |   |   | 118.263 |   |   |

**Sheet: Quantities**

| Quantities |   |   |   |
|---|---|---|---|
| From the survey stationing. Flat (map) distance; slope adds about 1% and the 3% pipe waste covers it. |   |   |   |
| Trench and pipe |   |   |   |
| Line A, W-1 to tanks | 3144.54 | ft | Survey |
| Line A1, W-1 to T-1 | 391.36 | ft | Survey |
| Line C2, tanks to T-4 | 2405.38 | ft | Survey |
| Laterals to T-2 and T-3 | 80 | ft | 40 ft each |
| TRENCH | 6021.28 | ft | One open trench on Line A holds two pipes |
| Second line in a trench already open | 3144.54 | ft | Rising main beside the gravity line, all of Line A |
| Rock, Line A (20+84 to 26+75) | 591.1 | ft | Half way between the last soil probe and the first refusal, both ends |
| Rock, Line C2 (3+25 to 5+75) | 250 | ft | Same rule |
| ROCK TRENCH | 841.1 | ft | Pay on what is measured in the field |
| 1 in. SDR 9, rising main | 3144.54 | ft |   |
| 2 in. SDR 11, Line C2 0+00 to 14+69 | 1469.18 | ft | Survey PI |
| 1-1/4 in. SDR 11 | 4552.1 | ft | Line A gravity, A1, laterals, C2 from 14+69 |
| Check: all pipe laid | 9165.82 | ft | Equals trench plus second line |
| Valves |   |   |   |
| Isolation valves IV-1 to IV-6 | 6 | each | Tank outlets to Lines A and C2; risers at T-3, T-2, T-1, T-4 |
| Drain / flush valves DV-1, DV-2 | 2 | each | C2 low point 5+00; end of A1 at T-1 |
| Air/vacuum valves AV-1 to AV-3 | 3 | each | Below IV-1; below IV-2; C2 crest 12+50 |
| PRV station | 1 | each | Line A 9+60 |
| Troughs | 4 | each | T-1, T-2, T-3, T-4 |
| Fence |   |   |   |
| Flagged creek fence | 4923.2 | ft | Base map, flagged 2/18/26 |
| North end tie to boundary fence | 20 | ft | Flagging stops 20 ft short of the boundary |
| South end tie to boundary fence | 350 | ft | Flagging stops at N 20200, 350 ft short. Cattle could walk round the end |
| CREEK FENCE | 5293.2 | ft |   |
| Creek protected, on the base map | 4958.6 | ft | Length of the mapped creek line. Award asks 4,900 ft |
| Tank enclosure fence | 250 | ft | 74 x 51 ft, same build |
| 16 ft gates | 3 | each | Two in the creek fence, one at the tanks |
| Crew time check |   |   |   |
| Crew-hours, all of line C | 1271.93 | hr | From the unit hours |
| People needed for a 9-week job at 40 hr | 3.5331 | people | Keith: start June 1, 9 weeks |

… (3 more sheets in the original file: Budget, Alternatives, Work)

## Vandel\_Design\_Report\_and\_Specifications.docx

[Open the file](output/Vandel_Design_Report_and_Specifications.docx) · Word document, 669 KB

**Design report and technical specifications.** Agreement R4-017, Coast Range Conservancy. Grantee: Coastal Hills Grazing Trust. March 2026.

#### Summary

This design takes the herd off 4,959 ft of Vandel Creek and waters it from four troughs, one each in pastures P1 to P4. It costs **\$476,060**: \$379,060 from the grant and \$97,000 from the Trust. That is \$8,940 under the money available. It can be built between June 1 and October 15, 2026.

It depends on one thing that is not yet agreed. The February pump test shows the well can be relied on for **1.8 gallons a minute, or 2,586 gallons a day**, not the 12 gallons a minute in the application. With 112 pairs on the troughs through August, the herd needs 3,168 gallons a day. The well cannot give that. We recommend that the herd spend July in P5 on the stock pond and that calves ship by August 1. **Abigail Thibodeaux has not agreed to this. Her written agreement should go in with the package.**

| **What**             | **Final design**                                  | **Application**                 |
|----------------------|---------------------------------------------------|---------------------------------|
| Demand, hottest week | 3,584 gal/day                                     | 1,680 gal/day                   |
| Well                 | 1.8 gpm for a 180-day dry season                  | 12 gpm                          |
| Storage              | Three 5,000 gal tanks on the bench, pad at 612 ft | 15,000 gal on the ridge, 660 ft |
| Pipe in the ground   | 6,021 ft of trench, three sizes                   | 9,100 ft, one size              |
| Troughs              | Four: P1, P2, P3, P4                              | Five                            |
| P5 water             | Existing pond, July only                          | Trough T-5                      |
| Creek fence          | 5,293 ft, tied off at both ends                   | 4,900 ft                        |
| **Total cost**       | **\$476,060**                                     | **\$484,913**                   |

##### Needed before work starts

- **Abigail's choice in writing** (section 3), and the Trust's letter back to her.

- **Easement notice** to North Marin Open Lands District, with the drawings, by April 30. Work under clause C-6 cannot start for 30 days.

- **A signed contract before June 2, 2026.** Keith Cruz's prices hold for 90 days from March 4.

- **Engineer's review and stamp.** Section 8 lists what he should check first.

[TABLE]

#### For Abigail: your new water, and what we need from you

**What you get.** Four 10 ft troughs, 1,100 gallons each, in P1, P2, P3 and P4. Any one of them refills at 10 gallons a minute, enough to give 112 pairs a full hot day's water in six hours. Three tanks on the bench hold about three days of water for the whole herd in the hottest week. The creek fence goes up, and the creek lot stays shut.

**What the well can do.** Your 2025 meter shows a pair drinks 32 gallons a day in a hot week. 112 pairs need about 3,170 gallons a day through August. The well gives 2,580. If you run the season as it is drawn now, the tanks run dry around the middle of August and stay dry until the calves leave.

##### What we are asking

Pick A or B. These are your cows, so it is your call. We recommend A.

|                   | **A. Ship by August 1**                                           | **B. Run fewer pairs**     |
|-------------------|-------------------------------------------------------------------|----------------------------|
| Herd              | 112 pairs, 4 bulls                                                | 90 pairs, 4 bulls          |
| Calves leave      | By August 1, off the P5 corral                                    | September 20, off the barn |
| July              | P5, on the pond                                                   | P5, on the pond            |
| What it costs you | Calves about 80 lb lighter. On 112 calves that is near 9,000 lb   | 22 fewer calves            |
| If you slip       | A week is all right. The tanks would still hold nearly three days | No slack in August         |

**Your season under A, starting 2027:**

| **In** | **Out** | **Pasture**      | **Water** | **Herd**                                  |
|--------|---------|------------------|-----------|-------------------------------------------|
| 4/1    | 4/25    | P1 Creek Flat    | T-1       | pairs                                     |
| 4/26   | 5/25    | P2 Barn Hill     | T-2       | pairs, bulls in                           |
| 5/26   | 6/30    | P3 North Bench   | T-3       | pairs and bulls                           |
| 7/1    | 8/1     | **P5 Far Swale** | **Pond**  | pairs and bulls. **Wean and ship by 8/1** |
| 8/2    | 9/4     | P4 Back Knoll    | T-4       | dry cows and bulls. Best shade            |
| 9/5    | 10/5    | P3, second pass  | T-3       | dry cows and bulls                        |
| 10/6   | 10/31   | P4, second pass  | T-4       | dry cows and bulls                        |
| 11/1   | 3/31    | P2, then P1 / P2 | T-2, T-1  | as you have it now                        |

Every pasture gets at least 30 days of rest between passes. P5 is in use 32 days, not 27, so watch the grass. If it runs short you can move to P4 up to four days early and ship from the barn. Do not count on the pond after August 1.

##### What you need to do

- **Now:** tell the Trust A or B, in writing. The Trust owes you a letter back, so you can plan well ahead.

- **This summer:** the herd keeps its creek water until T-1 has run for a week. Then the fence closes. Keith will ask you before he opens any gate or fence.

- **Each day the herd is on a trough:** look at it. If it is down and not filling, or running over, call the Trust. You have about three days of water in the tanks. Use them to fix it, not to wait.

- **Once a month:** read the meter at the well and the small gauge in the box uphill of T-2. It should say 30. Over 35, call.

- **Leave alone:** the timer at the barn (off 4:00 to 6:30 pm), the bypass valve, and the handle on the valve at T-4. In June the pump will run close to 20 hours a day. That is normal.

#### 1. What changed from the application, and why

The October concept was drawn before there was a survey or a pump test. The award allows changes that keep at least 4,900 ft of creek, four troughs in four pastures with one in P1, and 10,000 gallons of storage. This design keeps all three.

| **Change**                                                | **Why**                                                                                                                                                                                                                                         |
|-----------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Tanks moved from the ridge (662 ft) to the bench (612 ft) | The easement bars any tank above 640 ft (C-7) and allows tanks only inside WIA-2 (C-6). The ridge site breaks both.                                                                                                                             |
| Line to T-4 goes round the west side of the knoll         | The sketched line crosses ground at 636 ft. Water in the tanks stands at 618. It would never get over. The old stock trail tops out at 597.                                                                                                     |
| T-5, Line D and the gulch crossing dropped                | The crossing needs a streambed agreement that takes 5 to 7 months and has not been started. Filed April 1, it would land between September 1 and November 1. Digging stops October 15. It would also add \$109,600, for a total near \$586,000. |
| P5 watered from its pond in July                          | It has carried the herd into August three years running. It is not near the creek. With P5 off the pipe, the well also gets a month to recover.                                                                                                 |
| Pipe in three sizes and two pressure classes              | One size fails at both ends. 1-1/4 in. cannot keep 5 psi over the saddle, and the rising main at the well needs a heavier wall.                                                                                                                 |
| Prevailing wage                                           | State bond money makes this public work. The October prices were at shop rate, \$64 an hour. The State (DIR) rate is \$119.                                                                                                                     |
| Fence 393 ft longer                                       | The flagged line stops 20 ft short of the boundary at the north and 350 ft short at the south. Cattle could walk round it.                                                                                                                      |

(picture)

*Figure 1. Layout. Blue: gravity pipe. Red dashes: rising main in the same trench. Green: creek fence. Purple: Water Infrastructure Areas.*

#### 2. How much water the herd needs, and how much the well gives

##### Demand

The house rule is to use metered cattle use from the same ranch. The 2025 trough served 84 pairs and 3 bulls, the same ratio as 112 pairs and 4 bulls, so the numbers scale by 4/3 with the bulls already in. The hottest seven days, August 25 to 31, averaged 2,688 gallons a day. Scaled, that is **3,584 gallons a day**, or 32 gallons a pair. Three days in August were left out because a stuck float was running the trough over. Counting them would have given a false peak. Two missed readings in July were averaged across the gap.

##### The well

W-1 was pumped at 4 gpm for 24 hours in February. After about five hours the water level began to fall twice as fast (18 ft, then 38 ft, for each tenfold increase in time). That means the well has reached the edge of the fractured rock that feeds it. Recovery gave the same slope, 38 ft. Carried out to 180 days with no rain, 4 gpm would draw the well down 182 ft.

The test was also done at the wettest time, just after rain. The Old House Well, which nobody pumps, stood at 35.9 ft that morning and has dropped as low as 66.9 ft in September. Taking the same 31 ft off W-1 leaves 82 ft of drawdown above the top of the slots. The rating is 4 gpm x 82 / 182 = **1.8 gpm**. A 2 gpm flow control and a timer hold the pump to 2,580 gallons a day.

| (picture) | (picture) |
|-----------------------|-----------------------|

*Figure 2, left: the pump test. Figure 3, right: average use each month against the well limit. \*September 1 to 19 for the plan as drawn. Oct is October 1 to 14.*

#### 3. The grazing plan has to fit the well

The house rule is that the source must carry the average day in the heaviest month. Tanks cover peaks and breakdowns, not a whole month. No tank allowed on the bench could make up the August shortfall, which is about 18,000 gallons.

| **Case**                                            | **Heaviest month on the well** | **Need, gal/day** | **Limit 2,580**                            |
|-----------------------------------------------------|--------------------------------|-------------------|--------------------------------------------|
| 112 pairs, plan as drawn                            | August                         | 3,168             | **Fails.** Tanks dry for about five weeks  |
| **A. Pond in July, ship by August 1 (recommended)** | June                           | 2,375             | Passes                                     |
| A, but shipping slips to August 7                   | June                           | 2,375             | Passes. Tanks fall to 10,200 gal, 2.9 days |
| B. 90 pairs, pond in July, wean September 20        | August                         | 2,546             | Passes, with 1% to spare                   |

Dry cows in August have not been metered. The 2,090 gallons a day used here comes from the September and October readings, adjusted for August heat. Under plan A the well should go no deeper than about 129 ft below the casing top, 22 ft above its limit. July takes about 1 ft off the pond for cattle alone; evaporation and seepage come on top.

The pipes, tanks and troughs are still sized for the full 112 pairs in the hottest week. They last 20 years and the herd plan may change. The well is the only limit.

#### 4. The system

**Storage.** Three low 5,000 gallon poly tanks, 7 ft 7 in. tall. Standard 5,000 gallon tanks are 12 ft 8 in. and break the 10 ft limit. A 15,000 gallon steel tank would cost \$79,785, against \$48,948 for these. With the pump about to start, the tanks hold 11,106 gallons above low level. Three design days is 10,752. Two tanks would hold only two days.

**Tank site.** The pad is cut about a foot into the bench, so the tanks stand on natural ground. The County maps a landslide just uphill. The pad is 67 ft from its edge and sits toward the south side of the allowed area. No cut or drain water goes toward it. The surveyor saw no movement on the bench, but no geologist has looked.

**Pump.** Smallest pump on the list that can reach the tanks: KS3-18, 3/4 hp. It needs 559 ft of head at 2 gpm and has 600. The rising main works at 160 psi at the well, 64% of the class of 1 in. SDR 9. SDR 11 would run at 80% with nothing left for surge. A relief valve at 200 psi protects the pipe if someone shuts a valve on a running pump.

**Gravity lines.** One trough at a time takes 10 gpm. The tight spot is the saddle on Line C2, 1,250 ft from the tanks, where 2 in. pipe keeps 6.1 psi at the pipe with the tanks at low level. The rule is 5. With 1-1/2 in. it would be 2.9. A pad 2 ft lower would use up nearly all the margin, so hold it at 612.0.

**Float valves** are good for 80 psi. T-1 would see 159 without help, and T-2 would see 119. One pressure-reducing valve uphill of T-2, set at 30 psi, protects both.

| **Trough** | **Pasture** | **Ground, ft** | **Static, psi** | **Flowing, psi** | **Allowed** |
|------------|-------------|----------------|-----------------|------------------|-------------|
| T-1        | P1          | 249.0          | 70              | 55               | 15 to 80    |
| T-2        | P2          | 341.4          | 30              | 24               | 15 to 80    |
| T-3        | P3          | 452.4          | 71              | 60               | 15 to 80    |
| T-4        | P4          | 505.0          | 48              | 37               | 15 to 80    |

#### 5. Rules this design has to meet

| **Rule**                                           | **How it is met**                                                                                  |
|----------------------------------------------------|----------------------------------------------------------------------------------------------------|
| Award 3(a): 4,900 ft of creek                      | 4,959 ft, measured on the base map                                                                 |
| Award 3(b): four troughs, four pastures, one in P1 | T-1 in P1, then P2, P3, P4                                                                         |
| Award 3(c): 10,000 gal                             | 15,000 gal                                                                                         |
| Award 4: dates                                     | Digging June 1 to early August. Two months spare before October 15                                 |
| Award 6: all laws                                  | Prevailing wage, DIR registration, certified payroll. CEQA notice and County permits are in line B |
| Easement C-4: fence                                | Top wire 40 in., bottom 16 in., both smooth. Built that way the whole length                       |
| Easement C-6: tanks                                | Inside WIA-2. Three tanks, 15,000 gal, 7.6 ft, dark green                                          |
| Easement C-7: ridge                                | Tanks at 612 ft. Nothing above 640                                                                 |
| Easement C-8: grading                              | Deepest cut 0.9 ft at the tanks, 2 ft at troughs. Limit 4 ft                                       |
| Easement C-9: notice                               | 30 days, with plans. Send by April 30                                                              |
| Quarry Gulch                                       | No digging between the banks. The creek fence spans its mouth with a hanging panel                 |

#### 6. Budget

| **Line** | **Category**            | **Total**     | **Grant**     | **Match**    |
|----------|-------------------------|---------------|---------------|--------------|
| A        | Project management      | \$9,600       | \$7,644       | \$1,956      |
| B        | Design and permits      | \$33,200      | \$26,435      | \$6,765      |
| C        | Construction, 20 items  | \$343,394     | \$273,426     | \$69,968     |
| D        | Monitoring              | \$8,200       | \$6,529       | \$1,671      |
| E        | Contingency, 10% of C   | \$34,339      | \$27,342      | \$6,997      |
| F        | Indirect, 12% of A to D | \$47,327      | \$37,684      | \$9,643      |
|          | **Total**               | **\$476,060** | **\$379,060** | **\$97,000** |

The grant share is 79.6%, under the 80% cap. Project management is 2.0%, under 5%. Match is spread over the lines in proportion. The workbook, sheet Budget, has the same table with the split on every item. No additive alternate is offered.

| **Item** | **Construction, line C**                                | **Quantity** | **Unit** | **Unit price** | **Amount**    |
|----------|---------------------------------------------------------|--------------|----------|----------------|---------------|
| C1       | Mobilize and demobilize                                 | 1            | LS       | \$8,388.10     | \$8,388       |
| C2       | Trench 30 in., bedding, backfill, tracer wire and tape  | 6,021        | LF       | \$10.00        | \$60,213      |
| C3       | Rock in trench, added                                   | 841          | LF       | \$27.65        | \$23,256      |
| C4       | Second line laid in open trench                         | 3,145        | LF       | \$0.88         | \$2,767       |
| C5       | PE pipe 1 in. SDR 9, furnished, laid, tested            | 3,145        | LF       | \$2.96         | \$9,308       |
| C6       | PE pipe 1-1/4 in. SDR 11, furnished, laid, tested       | 4,552        | LF       | \$3.27         | \$14,885      |
| C7       | PE pipe 2 in. SDR 11, furnished, laid, tested           | 1,469        | LF       | \$4.71         | \$6,920       |
| C8       | Trench restoration, seed, straw, water bars             | 6,021        | LF       | \$1.78         | \$10,718      |
| C9       | 5,000 gal tank with pad, anchors, piping                | 3            | EA       | \$16,316.06    | \$48,948      |
| C10      | Equip well W-1: pump, controls, relief, flow control    | 1            | LS       | \$12,056.79    | \$12,057      |
| C11      | Electrical, barn panel to wellhead                      | 1            | LS       | \$6,105.75     | \$6,106       |
| C12      | Tank-to-well level control, radio                       | 1            | LS       | \$5,047.47     | \$5,047       |
| C13      | Meter, sample tap, check valves                         | 1            | LS       | \$1,543.21     | \$1,543       |
| C14      | Trough complete: pad, apron, float valve, wildlife ramp | 4            | EA       | \$9,000.96     | \$36,004      |
| C15      | Pressure-reducing station                               | 1            | EA       | \$3,073.15     | \$3,073       |
| C16      | Air/vacuum valve in box                                 | 3            | EA       | \$1,016.61     | \$3,050       |
| C17      | Isolation or drain valve in box                         | 8            | EA       | \$638.48       | \$5,108       |
| C18      | Creek exclusion fence, 4-strand wildlife-friendly       | 5,293        | LF       | \$14.83        | \$78,498      |
| C19      | Fence around the tanks                                  | 250          | LF       | \$14.83        | \$3,708       |
| C20      | 16 ft gate                                              | 3            | EA       | \$1,265.55     | \$3,797       |
|          | **Line C**                                              |              |          |                | **\$343,394** |

Construction comes to \$343,394. At the shop rate used last fall it would be about \$263,000. Dropping T-5 and Line D is what keeps the job inside the money. The main risk to the budget is rock: 841 ft is allowed, at \$27.65 a foot added. The contingency would cover about 1,200 ft more.

**T-5 later.** A trough in P5 could be reached from the barn side, west of the gulch, with no streambed filing. It would cost roughly \$58,000 today and needs a survey. It would not add water; the well is still the limit.

#### 7. Schedule

| **When**                 | **What**                                                                         |
|--------------------------|----------------------------------------------------------------------------------|
| By March 27              | Package to the Conservancy, with Abigail's letter                                |
| By April 30              | Easement notice sent. Permits and CEQA notice filed. DIR project registration    |
| Before June 2            | Contract signed. Tanks and pump ordered                                          |
| June 1 to about August 1 | Construction, 9 weeks, 3.5 people on average. Water runs before the fence closes |
| August to October 15     | Spare time for rock, repairs and late deliveries. Seed before rain               |
| October 31               | All work and paperwork complete                                                  |

#### 8. Calls made, and what the engineer should check

These are judgment calls. Each can be changed in the workbook, sheet Inputs.

- **The seasonal drop.** The Old House Well is 830 ft from W-1. We assume both fall the same amount. Its yearly low has also dropped about 2 ft a year since 2023. Another 4 ft would cut the rating to 1.7 gpm, and plan A would still pass. Reading W-1 each month in the first dry season will settle it.

- **Earthquake.** Tank anchors assume S_DS = 1.2 g. There is no site value in the file. Confirm it, and look at the anchor detail on S-2.

- **Landslide.** The County outline is all we have. If the engineer wants a geologist to walk it, do that before June. It is not in the budget.

- **T-2 and T-3 ground.** These stakes are 40 ft off the surveyed line. Their elevations come from County contours. T-3 runs at 71 psi with no pressure-reducing valve, so it must not be lower than 435 ft. The contour says 452.

- **WIA-2 corners** were traced from the easement exhibit. Ask the District to confirm them when the notice goes in.

- **South fence tie.** 350 ft past the flagging is unsurveyed and spans the gulch mouth. If it cannot be done without work in the banks, it needs another answer.

- **Cruz prices.** His well and control items do not name the timer, the sounding tube or the pump flow sleeve. We take them as included. He also prices 190 ft of feeder; the straight line is 83 ft. Confirm both before signing.

- **Bidding.** The award terms mention bids, but the prices come from one contractor. The Trust should confirm it may contract directly. The quantities on sheet N-1 will serve as a bid list.

- **Not known:** stock-water quality at W-1 (one test is specified), spare room in the barn panel, and who pays for power.

#### 9. Technical specifications

These go with the drawings. If they disagree, the drawings govern for size and location and these govern for quality.

##### 9.1 General

- Follow NRCS standards 516, 533, 614 and 642, the California Electrical Code, and the maker's instructions.

- The contractor and every subcontractor hold current DIR registration, pay prevailing wage and file certified payroll.

- Ground work only between April 15 and October 15, 2026. Call 811 two working days ahead.

- Submit before buying: tank sheet with restraint kit, pump curve, pipe print line, pressure-reducing, air and relief valve sheets. Allow five working days.

- No substitution that changes pipe size, pipe class, tank height or tank level.

- Measurement: trench, pipe, rock and fence by the foot along the ground stations. Everything else by the piece or lump sum, complete and working.

##### 9.2 Earthwork and trench

- Trench 30 in. deep, 24 in. of cover at least, 36 in. under the ranch road.

- Bed 4 in. under and 6 in. over the pipe with screened soil or sand, nothing over 3/8 in. Tamp backfill in 8 in. lifts.

- Rock: dig to full depth. Where it will not go, use the short-cover detail on D-2, never under 12 in. of cover. Measure with Trust staff before backfill.

- Tracer wire, No. 12 copper, on all pipe. Warning tape 12 in. down. Test the wire end to end.

- Water bars and clay plugs as listed on D-2, the same day as backfill.

##### 9.3 Polyethylene pipe

- PE 4710, ASTM D3035, IPS, NSF 61. 1 in. SDR 9 (250 psi) for the rising main. 1-1/4 in. and 2 in. SDR 11 (200 psi) for gravity lines.

- Butt or socket fusion to ASTM F2620 by a worker who makes one test joint each morning. No barbed or compression fittings underground, except listed transitions inside boxes.

- Test with water to ASTM F2164: rising main 200 psi at W-1, Lines A and A1 180 psi at T-1, Line C2 100 psi at T-4. Four hours topping up, drop 10 psi, then hold one hour within 5%.

- Flush every line before its valves and floats go on.

##### 9.4 Tanks and pad

- Three low-profile poly tanks, 5,000 gal, 142 in. by 91 in., NSF 61, dark green, non-reflective. Nothing taller than 10 ft above the pad.

- Pad at 612.0: 6 in. of class 2 base on firm native ground, both compacted to 95% (ASTM D1557), level under the tanks within 1/2 in.

- Each tank has its own outlet valve and flexible joint, 2 in. overflow, screened vent and locked lid.

- Four anchors per tank, 3,500 lb working load each. Pull-test one per tank to 4,700 lb.

- The engineer sees the open subgrade before base is placed.

##### 9.5 Well, pump and controls

- KS3-18 pump, 3/4 hp, 230 V, set at 195 ft with a flow sleeve, on 1 in. Sch 80 PVC drop pipe rated 300 psi or better. Sounding tube, 3/4 in., to 190 ft.

- Wellhead in this order: gauge, FC-2 flow control, check valve, totalizing meter, sample tap, RV-1 relief valve set at 200 psi, gauge, gate valve.

- Timer off 4:00 to 6:30 pm. DR-1 dry-run protector with 60-minute restart. Float and radio start at 617.0 and stop at 617.8. If the radio link is lost, the pump stops.

- No. 10 copper. Disconnect in sight of the well. Surge arrester. All grounded and bonded.

- Disinfect the well. One water sample: TDS, nitrate, sulfate, coliform.

##### 9.6 Valves

- PRV-1: 1 in. bronze, 25 to 75 psi range, 300 psi inlet, with strainer, two gauges, two gates and a tagged globe-valve bypass. Set at 30 psi with no flow. Creep over 33 psi in 15 minutes is a failure.

- Air/vacuum valves: 1 in. combination type, 200 psi, at the three places shown. AV-3 at the very top of the saddle.

- Isolation valves: full-port bronze or PE ball valve, 200 psi. IV-6 is a globe valve, set so T-4 fills at 10 gpm or less, handle removed.

- Boxes rated for cattle, tagged inside the lid, marked with a white T-post.

##### 9.7 Troughs

- TR-10 trough, 10 ft by 24 in., level within 1/4 in. on a tamped pad. FV-1 float valve in a bolted box. WE-1 wildlife ramp in every trough.

- Apron 12 ft wide all round: 8 in. of 3 in. minus rock choked with fines, on 8 oz non-woven geotextile.

- 2 in. overflow to a rock pad 50 ft downhill, never toward the creek.

##### 9.8 Fence and gates

- Four smooth 12-1/2 gauge wires at 16, 22, 28 and 40 in. 6 ft steel posts at 12 ft. H-braces at ends, bends, gates and every 660 ft.

- Tie to the boundary fence at both ends. Hanging panel across the gulch mouth. No post or digging between the banks.

- Do not close the creek fence until T-1 has passed its start-up test and run for seven days.

##### 9.9 Restoration

- Topsoil back on top. Native seed mix on D-5 at 25 lb an acre, raked in, under 2 tons an acre of weed-free straw. Jute net on slopes over 15%.

- Done by October 15 and before the first rain. No bare cut face goes into winter.

##### 9.10 Start-up and hand-over

- Run the whole system seven days with cattle on one trough. Record the readings on D-1 and N-1.

- Hand over: red-marked drawings, trench photographs, test sheets, pump curve, warranties, keys. One-hour walk-through with Abigail and the Trust.

- One year of warranty on labor and material from the Trust's written acceptance.

## Vandel\_Drawing\_Set\_11x17.pdf

[Open the file](output/Vandel_Drawing_Set_11x17.pdf) · PDF, 1.5 MB

```
--- page 1 of 16 ---
VANDEL RANCH
OFF-CREEK WATER
Hicks Valley, Marin County,
California
Coastal Hills Grazing Trust
Coast Range Conservancy,
Agreement R4-017
SHEET TITLE
Cover, notes, key map
SCALE (11 x 17 print)
Key map 1 in. = 1,000 ft
DATE
March 2026
DATUM
Elevations NAVD88. Local grid, US
survey feet. Survey: L. OBrien, Feb
17-19, 2026.
REVISIONS
0
Final design
3/2026
DESIGNED
CHECKED
ENGINEER'S STAMP
Not for construction until
stamped and signed.
SHEET
G-1
1 of 16
VANDEL RANCH OFF-CREEK WATER
Construction drawings: well, rising main, storage, gravity lines, four troughs, creek fence
THE JOB IN SHORT
• Pump W-1 at 2 gpm, 3,145 ft up to three 5,000 gal tanks on the bench (pad elev.
612.0).
• Gravity line back down the same trench to T-3, through PRV-1, to T-2, past the well to
T-1.
• Second gravity line, C2, from the tanks round the WEST side of the knoll to T-4.
• Creek fence, 5,293 ft, tied to the boundary fence at both ends.
• NOT in this job: T-5, Line D, the Quarry Gulch crossing, and any pipe over the knoll (old
Line C).
SHEETS
Sheet
Title
G-1
Cover, notes, key map
C-1
Site plan, south
C-2
Site plan, north, and creek fence layout
P-1
Plan and profile: T-1 to W-1 to PRV-1
P-2
Plan and profile: Line A, 9+60 to 21+00
P-3
Plan and profile: Line A, 21+00 to tanks
P-4
Plan and profile: Line C2, 0+00 to 12+50
P-5
Plan and profile: Line C2, 12+50 to T-4
S-1
Tank site: layout, grading, section
S-2
Tank piping, levels, restraint
D-1
Well W-1, wellhead, power and controls
D-2
Trench and pipe details
D-3
Trough details
D-4
Valve details
D-5
Fence and restoration details
N-1
Valve schedule, quantities, build sequence, tests
IF THE GROUND DISAGREES, DO THIS
If you find...
...then
Rock that will not go to 30 in.
Short-cover detail 4 on D-2. Never less than 12 in. over the
pipe.
Rock outside the marked
reaches
Dig on. Measure and photograph it before backfill. Same unit
price.
Water in the trench
Stop that reach, let it drain, re-bed with gravel. Do not lay pipe
in mud.
Soft or cracked ground at the
tank pad
Stop. Call the engineer. Do not move the pad north.
An old pipe or wire
Cut nothing. Expose it by hand, go under with 12 in. clear.
Pump level or pressure not as
on N-1
Shut off, leave the tanks as they are, call the Trust.
T-1
T-2
T-3
T-4
P1
P2
P3
P4
P5
W-1, barn
Tanks
Ridgeline Zone
Vandel Creek
Pond
Quarry Gulch: stay out
KEY MAP
N
0
500
1000
1500
ft    SCALE: 1 in. = 1000 ft
DESIGN BASIS
Item
Value
Herd
112 pairs, 4 bulls
Design day
3,584 gal
Trough fill rate
10 gpm
Well rating
1.8 gpm, 2,586 gal/day
Pump limit
2.0 gpm, 21.5 hr/day
Storage
3 x 5,000 gal
Full / low level
618.0 / 612.5
Least pressure on a line
6.1 psi, C2 12+50
Cover over pipe
24 in. least
PEOPLE
Who
For
K. Santos, P.E.
Engineer. Any change to pipe size, tank level,
PRV or wall height
K. Cruz
Contractor
A. Thibodeaux
Cattle moves, gates, water for the herd during
the work
USA North 811
Call 2 working days before any digging
ELEVATION CHECK
CP-1, rebar and cap by barn: N 21585.00, E 11210.00, elev. 269.95.
CP-2, mag nail in outcrop on bench: N 22790.00, E 13990.00, elev. 607.02.
GENERAL NOTES
1. Ground may be opened only April 15 to October 15, 2026. All work, seed and cleanup done
by October 31, 2026.
2. Do not start at the well or the tank site until the Trust confirms that the 30-day easement
notice has run.
3. No digging, driving or staging in Vandel Creek, Quarry Gulch or between their banks. No
streambed agreement is in hand.
4. No structure, tank, pole or antenna above elev. 640. Keep tanks, pump and tank piping
inside the WIA lines. No new roads. Drive the ranch road and the trench line only.
5. Stay off the mapped landslide north of the tank pad. No cut, spoil, parking or drain water
there.
6. This is a public works job. State (DIR) prevailing wage, DIR registration and certified payroll
apply.
7. Stations are map distance along the survey stakes. Pipe lengths in the field run about 1%
longer on the slope.
8. If bone, shell, worked stone or old glass turns up: stop within 50 ft, cover it, call the Trust.
9. If anything here does not fit the ground, hold pipe cover, pad elevation 612.0 and the PRV
location. Adjust the rest and mark it on the as-built set.

--- page 2 of 16 ---
VANDEL RANCH
OFF-CREEK WATER
Hicks Valley, Marin County,
California
Coastal Hills Grazing Trust
Coast Range Conservancy,
Agreement R4-017
SHEET TITLE
Site plan, south
SCALE (11 x 17 print)
1 in. = 400 ft
DATE
March 2026
DATUM
Elevations NAVD88. Local grid, US
survey feet. Survey: L. OBrien, Feb
17-19, 2026.
REVISIONS
0
Final design
3/2026
DESIGNED
CHECKED
ENGINEER'S STAMP
Not for construction until
stamped and signed.
SHEET
C-1
2 of 16
200
200
250
300
350
350
400
450
500
550
600
650
5+00
10+00
15+00
20+00
25+00
30+00
5+00
10+00
15+00
20+00
2+00
T-1
T-2
T-3
T-4
WELL W-1
elev. 262.1
BARN
THREE 5,000 GAL TANKS
Site B, pad elev. 612.0
Sheets S-1, S-2
PRV-1
AV-3
DV-1
WIA-2
WIA-1
LINE A: two pipes, one trench
LINE A1
LINE C2
LINE C2: old stock trail
Knoll tops out at 636.
No pipe over it.
P1 CREEK FLAT  133 ac
P2 BARN HILL  106 ac
P3 NORTH BENCH  149 ac
P4 BACK KNOLL  241 ac
P5 FAR SWALE  64 ac
VANDEL CREEK
QUARRY GULCH
Stay out. No crossing in this job.
POND
P5 water in July.
No work here.
Old House Well, do not disturb
CREEK FENCE
Sheets C-2, D-5
South tie, 350 ft,
to boundary fence
CP-1
CP-2
LANDSLIDE
stay off
RIDGELINE PROTECTION ZONE: nothing above 640
LEGEND
Gravity pipe, new
Rising main, new
Creek fence, new
Trough, new
Tank, new
Valve or PRV, new
Well
Fence, existing
Property line
Ranch road
Vandel Creek
Quarry Gulch
Water Infrastructure Area
Ridgeline Zone, over el. 640
Landslide deposit (County)
Contour, 10 ft (50 ft dark)
0
100
200
300
ft    SCALE: 1 in. = 400 ft
N
COORDINATES
Point
North
East
W-1
21500
11100
T-1
21250
10800
P1
T-2
21940
11900
P2
T-3
22540
12900
P3
T-4
21000
14900
P4
PRV-1
21935
11950
P2
Tank 1
22892
13904
Tank 2
22892
13920
Tank 3
22892
13936

--- page 3 of 16 ---
VANDEL RANCH
OFF-CREEK WATER
Hicks Valley, Marin County,
California
Coastal Hills Grazing Trust
Coast Range Conservancy,
Agreement R4-017
SHEET TITLE
Site plan, north, and
creek fence layout
SCALE (11 x 17 print)
1 in. = 400 ft
DATE
March 2026
DATUM
Elevations NAVD88. Local grid, US
survey feet. Survey: L. OBrien, Feb
17-19, 2026.
REVISIONS
0
Final design
3/2026
DESIGNED
CHECKED
ENGINEER'S STAMP
Not for construction until
stamped and signed.
SHEET
C-2
3 of 16
650
700
T-3
P1 CREEK FLAT
P2 BARN HILL
P3 NORTH BENCH
P4 BACK KNOLL
VANDEL CREEK
RIDGELINE PROTECTION ZONE
Nothing built above elev. 640
Old concept tank site, elev. 662. NOT USED
North tie: 20 ft to boundary fence
CREEK FENCE, 4-strand,
wildlife-friendly, D-5
F3
F2
F4
TANKS, S-1
N
0
100
200
300
400
ft    SCALE: 1 in. = 400 ft
Work south of N 22515 is on sheet C-1.
CREEK FENCE CONTROL POINTS
Pt
North
East
Run from last, ft
F0
25100
10560
Boundary fence, north end
F1
25080
10560
20.0
Start of flagging
F2
24300
10640
784.1
Brace at bend
F3
23700
10600
601.3
Brace at bend
F4
23000
10740
713.9
Brace at bend
F5
22400
10670
604.1
Brace at bend
F6
21800
10720
602.1
Brace at bend
F7
21250
10660
553.3
Brace at bend
F8
20700
10780
562.9
Brace at bend
F9
20200
10740
501.6
End of flagging
F10
19850
10740
350.0
Boundary fence, south end
Total
5,293
Creek protected: 4,959 ft
CREEK FENCE NOTES
1. Follow the flagging set 2/18/26. Keep the fence at least 150 ft from the creek, as flagged.
2. The flagging stops short at both ends. Carry the fence to the boundary fence at F0 and F10
so cattle cannot walk round.
3. Between F9 and F10 the line crosses the mouth of Quarry Gulch near N 19930. Set the last
posts at least 5 ft back from the top of each bank. Span the channel with the hanging panel
on sheet D-5. No post, anchor or digging between the banks.
4. Two 16 ft gates: one near F7 (N 21250), across from T-1, one near F3 (N 23700). Both stay
shut once the troughs are running.
5. Leave both gates open and wire back the F6 to F7 bay until T-1 has passed its startup test.
The herd has no other water in P1 until then.
6. Wire heights are the same the whole way, because the line runs in and out of the 200 ft
wildlife strip (easement C-4).
SETTING OUT
• Set out from CP-1 and CP-2 (sheet G-1), not from the base map contours.
• Flags and lath by Luz OBrien Feb 2026. If a stake is gone, use the coordinates here and on C-1.
• The tank site stake is inside the pad. Offset it 25 ft south before grading.

--- page 4 of 16 ---
VANDEL RANCH
OFF-CREEK WATER
Hicks Valley, Marin County,
California
Coastal Hills Grazing Trust
Coast Range Conservancy,
Agreement R4-017
SHEET TITLE
Plan and profile: T-1 to
W-1 to PRV-1
SCALE (11 x 17 print)
Horizontal 1 in. = 100 ft
Vertical 1 in. = 60 ft
DATE
March 2026
DATUM
Elevations NAVD88. Local grid, US
survey feet. Survey: L. OBrien, Feb
17-19, 2026.
REVISIONS
0
Final design
3/2026
DESIGNED
CHECKED
ENGINEER'S STAMP
Not for construction until
stamped and signed.
SHEET
P-1
4 of 16
260
270
310
320
3+00
2+00
1+00
0+00
1+00
2+00
3+00
4+00
5+00
6+00
7+00
8+00
9+00
T-1
IV-5, DV-2
W-1
T-2
IV-4
PRV-1
PLAN   1 in. = 100 ft
N
240
260
280
300
320
340
360
380
400
420
440
460
480
500
520
540
560
580
600
620
640
ELEVATION, FT NAVD88
PROFILE   H 1 in. = 100 ft   V 1 in. = 60 ft
Gravity, static below PRV-1 at 30 psi: 413
Gravity, flowing at 10 gpm
Rising main, pumping 2 gpm: 630 at W-1, 160 psi. Pump off: 619, 155 psi
Above PRV-1: gravity static 618 (see P-2)
T-1  A1 3+91
IV-5 3+71, DV-2 3+66
W-1  0+00
Ranch road
1+94
Fence
2+66
T-2 tee
8+99, IV-4
PRV-1
9+60
Station
Ground
Pipe centre
Gravity, psi flowing
Rising, psi pumping
3+91
249.0
246.9
57
-
3+00
254.8
252.7
55
-
2+00
257.2
255.1
55
-
1+00
259.1
257.0
54
-
0+00
262.1
260.0
54
160
1+00
268.9
266.8
52
157
2+00
277.2
275.1
49
153
3+00
286.0
283.9
46
149
4+00
295.1
293.0
43
145
5+00
303.9
301.8
40
141
6+00
313.0
310.9
36
137
7+00
321.9
319.8
33
133
8+00
331.0
328.9
30
129
9+00
340.1
338.0
27
125
9+60
345.3
343.2
100 / 25
123
ON THIS SHEET
•
Two pipes in one trench from W-1 to the tanks: 1 in. SDR 9 rising main on the NORTH side,
1-1/4 in. SDR 11 gravity line on the SOUTH side, 6 in. apart.
•
One pipe only from W-1 to T-1: 1-1/4 in. SDR 11. The gravity line passes the well. It does not
connect to it.
•
PRV-1 protects T-2 and T-1. Without it T-1 would see 159 psi and the float valve is good for
80.
Float valve pressure
Static, psi
Flowing, psi
Limit
T-2
30
24
15 to 80
T-1
70
55
15 to 80
PRV-1 inlet
119
-
300

--- page 5 of 16 ---
VANDEL RANCH
OFF-CREEK WATER
Hicks Valley, Marin County,
California
Coastal Hills Grazing Trust
Coast Range Conservancy,
Agreement R4-017
SHEET TITLE
Plan and profile: Line
A, 9+60 to 21+00
SCALE (11 x 17 print)
Horizontal 1 in. = 100 ft
Vertical 1 in. = 50 ft
DATE
March 2026
DATUM
Elevations NAVD88. Local grid, US
survey feet. Survey: L. OBrien, Feb
17-19, 2026.
REVISIONS
0
Final design
3/2026
DESIGNED
CHECKED
ENGINEER'S STAMP
Not for construction until
stamped and signed.
SHEET
P-2
5 of 16
350
400
450
340
360
380
410
470
10+00
11+00
12+00
13+00
14+00
15+00
16+00
17+00
18+00
19+00
20+00
21+00
PRV-1
T-2
T-3
IV-3
Ranch road
Fence P2 / P3
PLAN   1 in. = 100 ft
N
340
360
380
400
420
440
460
480
500
520
540
560
580
600
620
640
ELEVATION, FT NAVD88
PROFILE   H 1 in. = 100 ft   V 1 in. = 50 ft
ROCK 20+84 to 26+75
Gravity static 618.0    Rising main, pump off 618.6
Gravity, flowing at 10 gpm
Rising main, pumping 2 gpm
PRV-1
9+60
Fence P2 / P3
15+60
T-3 tee
20+67, IV-3
Station
Ground
Pipe centre
Gravity, psi flowing
Rising, psi pumping
9+60
345.3
343.2
100 / 25
123
10+00
348.8
346.7
99
121
11+00
357.4
355.3
96
117
12+00
366.3
364.2
93
113
13+00
375.1
373.0
90
109
14+00
384.1
382.0
87
105
15+00
393.3
391.2
84
101
16+00
402.3
400.2
80
97
17+00
411.5
409.4
77
93
18+00
421.4
419.3
74
88
19+00
431.5
429.4
70
84
20+00
442.2
440.1
66
79
21+00
454.0
451.9
62
74
ON THIS SHEET
•
Two pipes, one trench, all the way.
•
No valves between PRV-1 and T-3.
Closing PRV-1's gate valve shuts T-2 and
T-1 and leaves T-3 running.
•
T-3 has no PRV. It sees 71 psi static.
The limit is 80. Do not raise the tanks or
the overflow.
•
T-3 is about 23 ft from the ranch road.
Build its drain away from the road.
•
Grade is 9 to 12%. Water bars every 100
ft (D-2).
T-3 float
Static
71 psi
Flowing
60 psi
Limit
15 to 80 psi

--- page 6 of 16 ---
VANDEL RANCH
OFF-CREEK WATER
Hicks Valley, Marin County,
California
Coastal Hills Grazing Trust
Coast Range Conservancy,
Agreement R4-017
SHEET TITLE
Plan and profile: Line
A, 21+00 to tanks
SCALE (11 x 17 print)
Horizontal 1 in. = 100 ft
Vertical 1 in. = 40 ft
DATE
March 2026
DATUM
Elevations NAVD88. Local grid, US
survey feet. Survey: L. OBrien, Feb
17-19, 2026.
REVISIONS
0
Final design
3/2026
DESIGNED
CHECKED
ENGINEER'S STAMP
Not for construction until
stamped and signed.
SHEET
P-3
6 of 16
490
520
560
580
590
610
21+00
22+00
23+00
24+00
25+00
26+00
27+00
28+00
29+00
30+00
31+00
T-3
Ranch road
TANKS
S-1
Landslide: stay off
WIA-2
PLAN   1 in. = 100 ft
N
430
450
470
490
510
530
550
570
590
610
630
650
ELEVATION, FT NAVD88
PROFILE   H 1 in. = 100 ft   V 1 in. = 40 ft
ROCK 20+84 to 26+75: probe refused above 18 in.
Gravity static 618.0    Rising main 618.6 (pump off) to 622 (pumping)
Gravity, flowing at 10 gpm
Ranch road
29+93
Tank yard
S-1
Station
Ground
Pipe centre
Gravity, psi flowing
Rising, psi pumping
21+00
454.0
451.9
62
74
22+00
466.7
464.6
57
68
23+00
480.2
478.1
52
62
24+00
494.4
492.3
46
56
25+00
509.2
507.1
41
49
26+00
525.3
523.2
35
42
27+00
543.3
541.2
28
34
28+00
562.2
560.1
20
26
29+00
581.0
578.9
13
18
30+00
598.2
596.1
6
10
31+00
610.0
607.9
2
5
31+45
612.0
609.9
1
4
ON THIS SHEET
•
ROCK in the trench for about 591 ft, 20+84 to 26+75. Dig to
full depth. See D-2 for the rock trench.
•
If rock will not go to 30 in., stop and use the short-cover detail
on D-2. Do not lay the pipe shallow and bare.
•
Steepest reach is 26+50 to 30+00, up to 19%. Water bars
every 50 ft and clay plugs at each one.
•
From 31+00 both pipes turn to the valve boxes at the tank
yard (S-1). The old stake at 31+45 is inside the pad.
•
Measure rock with Trust staff before backfill. It is paid by the
foot.

--- page 7 of 16 ---
VANDEL RANCH
OFF-CREEK WATER
Hicks Valley, Marin County,
California
Coastal Hills Grazing Trust
Coast Range Conservancy,
Agreement R4-017
SHEET TITLE
Plan and profile: Line
C2, 0+00 to 12+50
SCALE (11 x 17 print)
Horizontal 1 in. = 100 ft
Vertical 1 in. = 20 ft
DATE
March 2026
DATUM
Elevations NAVD88. Local grid, US
survey feet. Survey: L. OBrien, Feb
17-19, 2026.
REVISIONS
0
Final design
3/2026
DESIGNED
CHECKED
ENGINEER'S STAMP
Not for construction until
stamped and signed.
SHEET
P-4
7 of 16
600
570
580
590
1+00
2+00
3+00
4+00
5+00
6+00
7+00
8+00
9+00
10+00
11+00
12+00
TANKS
DV-1
AV-3
Fence P3 / P4
PLAN   1 in. = 100 ft
N
520
530
540
550
560
570
580
590
600
610
620
630
ELEVATION, FT NAVD88
PROFILE   H 1 in. = 100 ft   V 1 in. = 20 ft
ROCK 3+25 to 5+75: probe refused above 18 in.
Static, tanks full: 618.0
Flowing at 10 gpm, tanks at low level (612.5 at the tank)
LOWEST PRESSURE ON THE LINE: 6.1 psi at 12+50.
Needs 5. Keep the pipe 2 in. and the tank pad at 612.0.
Tank yard
S-1
DV-1  5+00
low point
Fence P3 / P4
11+76
AV-3
12+50
Station
Ground
Pipe centre
Gravity, psi flowing
Gravity, psi static
0+00
612.0
609.9
1.1
4
1+00
605.0
602.9
4.0
7
2+00
591.7
589.6
9.6
12
3+00
578.7
576.6
15.2
18
4+00
571.4
569.3
18.2
21
5+00
569.4
567.3
18.9
22
6+00
571.9
569.8
17.7
21
7+00
574.7
572.6
16.4
20
8+00
577.1
575.0
15.2
19
9+00
581.3
579.2
13.3
17
10+00
587.9
585.8
10.3
14
11+00
594.5
592.4
7.3
11
12+00
596.5
594.4
6.2
10
12+50
596.8
594.7
6.1
10
ON THIS SHEET
•
One pipe: 2 in.
SDR 11, tanks to
14+69.
•
The 2 in. is what
gets water over
the saddle. 1-1/4
or 1-1/2 in. will
not do.
•
Follow the old
stock trail. Do
not cut over the
knoll: ground
there is 636,
higher than the
water in the
tanks.
•
Rock about 250
ft, 3+25 to 5+75.
•
Lay to an even
grade into DV-1
and up to AV-3.
No humps in
between, they
trap air.

--- page 8 of 16 ---
VANDEL RANCH
OFF-CREEK WATER
Hicks Valley, Marin County,
California
Coastal Hills Grazing Trust
Coast Range Conservancy,
Agreement R4-017
SHEET TITLE
Plan and profile: Line
C2, 12+50 to T-4
SCALE (11 x 17 print)
Horizontal 1 in. = 100 ft
Vertical 1 in. = 25 ft
DATE
March 2026
DATUM
Elevations NAVD88. Local grid, US
survey feet. Survey: L. OBrien, Feb
17-19, 2026.
REVISIONS
0
Final design
3/2026
DESIGNED
CHECKED
ENGINEER'S STAMP
Not for construction until
stamped and signed.
SHEET
P-5
8 of 16
500
550
480
490
510
520
530
540
560
570
580
13+00
14+00
15+00
16+00
17+00
18+00
19+00
20+00
21+00
22+00
23+00
24+00
AV-3
Reducer 14+69
T-4
IV-6
PLAN   1 in. = 100 ft
N
490
500
510
520
530
540
550
560
570
580
590
600
610
620
630
ELEVATION, FT NAVD88
PROFILE   H 1 in. = 100 ft   V 1 in. = 25 ft
Static, tanks full: 618.0
Flowing at 10 gpm, tanks at low level
AV-3
12+50
2 in. to 1-1/4 in.
14+69
T-4  24+05
IV-6  23+85
Station
Ground
Pipe centre
Gravity, psi flowing
Gravity, psi static
12+50
596.8
594.7
6.1
10
13+00
595.6
593.5
6.5
11
14+00
589.7
587.6
8.9
13
15+00
582.1
580.0
12
16
16+00
574.8
572.7
14
20
17+00
563.4
561.3
19
25
18+00
551.0
548.9
23
30
19+00
541.1
539.0
27
34
20+00
532.5
530.4
30
38
21+00
524.5
522.4
32
41
22+00
518.0
515.9
34
44
23+00
512.8
510.7
36
46
24+00
505.4
503.3
38
50
ON THIS SHEET
•
2 in. SDR 11 ends at 14+69 (bend).
Fuse a 2 x 1-1/4 in. reducer there.
1-1/4 in. SDR 11 from there to T-4.
•
IV-6 at T-4 is the throttle. Set it so
the trough fills at 10 gpm, then take
the handle off. Wide open, T-4 pulls
about 15 gpm and the pressure at
the saddle drops below 5 psi.
•
Grade runs up to 13%. Water bars
every 75 ft (D-2).
T-4 float
Static
48 psi
Flowing
37 psi
Limit
15 to 80 psi

--- page 9 of 16 ---
VANDEL RANCH
OFF-CREEK WATER
Hicks Valley, Marin County,
California
Coastal Hills Grazing Trust
Coast Range Conservancy,
Agreement R4-017
SHEET TITLE
Tank site: layout,
grading, section
SCALE (11 x 17 print)
Plan and section A: 1 in. = 10 ft
Section B: 1 in. = 5 ft
DATE
March 2026
DATUM
Elevations NAVD88. Local grid, US
survey feet. Survey: L. OBrien, Feb
17-19, 2026.
REVISIONS
0
Final design
3/2026
DESIGNED
CHECKED
ENGINEER'S STAMP
Not for construction until
stamped and signed.
SHEET
S-1
9 of 16
609
610
611
612
16 ft gate
TANK 1
N 22892  E 13904
TANK 2
N 22892  E 13920
TANK 3
N 22892  E 13936
IV-1
AV-1
IV-2
AV-2
2 in. overflow to rock pad, 4 x 6 ft,
at N 22856, E 13852. Away from the slide.
2 in. header, 24 in. cover. One outlet,
one valve, one flexible joint per tank
Rising main up to the fill
on Tank 1 (S-2)
Line A, two pipes
Line C2 to T-4
Tank fence, 74 x 51 ft, 4-strand (D-5)
50 ft pad
20 ft
16 ft
16 ft
Shallow swale, 6 in. deep, turns hill water round the pad
A
A
B
B
TANK SITE PLAN   1 in. = 10 ft     survey contours at 1 ft
N
WIA-2, 160 x 110 ft
LANDSLIDE DEPOSIT (County)
no work, no parking, no water
67 ft
WHERE IT SITS   1 in. = 50 ft
GRADING NOTES
1. Finished grade 612.0 on top of 6 in. class 2 base. Subgrade 611.5. Check with a level from CP-2
(607.02).
2. Cut about 15 cu yd, deepest 0.9 ft at the NE corner. No fill under the tanks: natural ground is at or
above 611.3. Make up low spots with compacted base, not soil.
3. Strip topsoil and pile it inside the WIA, south side. Use it to dress the edges. Slopes 2:1 or flatter.
Seed at once (D-5).
4. Compact the top 6 in. of subgrade and the base to 95% (ASTM D1557), or until a loaded truck leaves
no mark.
5. Dead level under the tanks (1/2 in.). The edges outside them fall 2% to the south. Rake 1 in. of fines
on top under each tank. No rock over 3/8 in. against the tank floor.
6. HOLD POINT: the engineer looks at the open subgrade before base goes down.
SECTION A   looking north, 1 in. = 10 ft
1
2
3
612.0 pad
618.0 full
619.6 top, 7.6 ft
6 in. class 2 base
Ground now
SECTION B   Tank 2, looking east, 1 in. = 5 ft
TANK 2
2 in. header
Swale
LP-5000, 142 in. x 91 in.
dark green, non-reflective

--- page 10 of 16 ---
VANDEL RANCH
OFF-CREEK WATER
Hicks Valley, Marin County,
California
Coastal Hills Grazing Trust
Coast Range Conservancy,
Agreement R4-017
SHEET TITLE
Tank piping, levels,
restraint
SCALE (11 x 17 print)
Detail 1: 3/8 in. = 1 ft
Others not to scale
DATE
March 2026
DATUM
Elevations NAVD88. Local grid, US
survey feet. Survey: L. OBrien, Feb
17-19, 2026.
REVISIONS
0
Final design
3/2026
DESIGNED
CHECKED
ENGINEER'S STAMP
Not for construction until
stamped and signed.
SHEET
S-2
10 of 16
1
TANK 1: PIPING AND LEVELS
3/8 in. = 1 ft. Tanks 2 and 3 the same, without the fill
Lid, 22 in. or larger, locked. Screened vent
OVERFLOW 618.0  (6.0 ft)
PUMP STOPS 617.8  (5.8 ft)
PUMP STARTS 617.0  (5.0 ft)
LOW LEVEL 612.5  (0.5 ft)
7 ft 7 in. Limit is 10 ft
142 in. (11 ft 10 in.)
1 in. rising main.
Sch 80 above ground,
strapped to tank,
painted
Fill ends 618.6. Air gap
Ball valve
2 in. overflow from each tank,
joined below ground, down to
the rock pad. Screen the end.
FALL ALL THE WAY
2 in. outlet: flexible joint
(2 in. each way), then ball valve
to header
Float switch, weight at 5.4 ft
Pad 612.0
2
MANIFOLD
Plan sketch, not to scale
T1
T2
T3
to Line A
to Line C2
IV-1 then AV-1
IV-2 then AV-2
from W-1
Header is 2 in. All three tank valves stay open, so the tanks
rise and fall together. To clean a tank, shut its valve. The
other two keep running. Never shut Tank 1 with the pump
on unless the fill is moved to Tank 2.
3
TANK RESTRAINT
Four anchors per tank
ring
9 ft 11 in.
Cable ring over the tank shoulder, four 5/16 in. galvanized cables to
four anchors at 45 degrees. Use the tank maker's own restraint kit if
it has one.
Each anchor: 3,500 lb working load, any direction. Helical or
grouted, at least 4 ft deep. Pull-test one per tank to 4,700 lb.
Snug by hand with the tank full, not tighter. Pad the cable where it
touches the tank.
Ground shaking assumed S_DS = 1.2 g. Engineer to confirm before
stamping.
LEVEL SETTINGS
Setting
Elevation
Above pad
Water in three tanks
Overflow
618.0
6.0 ft
13,574 gal above low level
Pump stops
617.8
5.8 ft
13,081 gal
Pump starts
617.0
5.0 ft
11,106 gal
3 days for the herd
616.9
4.9 ft
10,752 gal
Low level
612.5
0.5 ft
0
Set the levels from the pad, not from marks on the tank. The float must stop the pump before water
reaches the overflow.
MATERIALS
•
Tanks: three LP-5000 poly, 5,000 gal, NSF 61, dark green. No other tank on the quote holds
5,000 gal and stays under 10 ft.
•
Above ground: Sch 80 PVC, painted to match the tank. Below ground: PE 4710 with fusion or
brass/stainless transition fittings.
•
Flexible joints: EPDM or braided stainless, 150 psi, one per tank outlet.
•
Valves: lead-free bronze or stainless ball, 200 psi.
•
Vents and overflow: 24-mesh stainless screen.
LEVEL RADIO
•
Float switch in Tank 1 sends start/stop to the pump controls at the barn (D-1).
•
Radio, battery and 20 W panel on one fence post, top no higher than 10 ft. Ground here is 612, so it
stays well below 640.
•
Aim the antenna at the barn roof. The line of sight clears the hill by only about 2 ft, so try it on a pole
before setting posts.
•
If the radio link drops, the pump must stop, not run.

--- page 11 of 16 ---
VANDEL RANCH
OFF-CREEK WATER
Hicks Valley, Marin County,
California
Coastal Hills Grazing Trust
Coast Range Conservancy,
Agreement R4-017
SHEET TITLE
Well W-1, wellhead,
power and controls
SCALE (11 x 17 print)
Well section: vertical 1 in. = 30 ft
Others not to scale
DATE
March 2026
DATUM
Elevations NAVD88. Local grid, US
survey feet. Survey: L. OBrien, Feb
17-19, 2026.
REVISIONS
0
Final design
3/2026
DESIGNED
CHECKED
ENGINEER'S STAMP
Not for construction until
stamped and signed.
SHEET
D-1
11 of 16
1
WELL W-1
Vertical 1 in. = 30 ft. Depths below ground. Ground 262.1
0 to 4
4 to 22
Clay, stiff
22 to 61
Weathered sandstone
61 to 148
Sandstone and shale,
tight
148 to 171
Fractured sandstone.
WATER
171 to 204
Shale, sheared, few
fractures
204 to 231
Fractured sandstone.
WATER
231 to 246
Shale, tight
Winter water level, 37 ft
Dry-season water level, 68 ft
Deepest pumping level on the grazing
plan, 128 ft
LOWEST LEVEL ALLOWED, 150 ft (top
of slots)
Pump intake, 195 ft. KS3-18 with flow
sleeve
Slots end, 235 ft
Seal ends, 52 ft
3/4 in. PVC sounding tube to 190 ft,
open foot, capped top
1 in. Sch 80 PVC drop pipe, stainless
couplings, safety rope
cap and sanitary seal, 1.6 ft up
The 3-wire No. 10 cable is taped to the drop pipe every 10 ft. Pump sits in the shale between the two
water zones. Keep it out of the fractured zones. The flow sleeve keeps water moving past the motor.
2
WELLHEAD PIPING
Flow left to right. In a 30 x 48 in. box, lid flush with ground, 3 ft from the casing
box
W-1
pitless
P1
FC-2
M
P2
Gauge
0-400 psi
Flow control
2.0 gpm
Check
valve
Meter,
totalizing
Sample tap
and drain
Gauge
0-300 psi
Gate
valve
RV-1 relief, 200 psi
discharge to gravel, 10 ft from well,
pointing down, not at the panel
to tanks
Everything between the pump and FC-2 sees full pump pressure, up to 300 psi. Use fittings rated 300 psi or more there. Past FC-2 the working
pressure is 160 psi. RV-1 must sit BEFORE the gate valve, so a shut gate can never trap the pump.
3
POWER AND CONTROLS
One-line, 230 V single phase
Barn panel
2-pole breaker,
size to nameplate
Disconnect
at wellhead,
in sight of well
TIME SWITCH
off 4:00 to
6:30 pm daily
Radio relay
float, Tank 1
(S-2)
DR-1
dry-run
protector
Pump control
box, 3/4 hp
M
pump motor
Feeder: three No. 10 copper THWN plus No. 10 ground in 1 in. Sch 40 PVC, 24 in. deep, warning tape above. 190 ft
allowed.
Ground rod at the wellhead. Bond the casing cap, disconnect and control box. Surge arrester at the disconnect. Follow
the California Electrical Code.
SETTINGS
Device
Set to
Why
Time switch
OFF 4:00 to 6:30 pm, ON the rest
Holds the day to 2,580 gal. The well is good for 2,586 in a dry September. Do not
bypass it
FC-2
Fixed, 2.0 gpm
Do not swap for the 3 gpm size
RV-1
Opens at 200 psi
Working pressure is 160. Pipe is good for 250
DR-1
Trip on underload, restart after
60 min
Saves the pump if the water drops
Float switch
Start 617.0, stop 617.8
S-2
P2, pump running
155 to 165 psi
Lower: leak or worn pump. Higher: shut valve
The time switch, radio relay and DR-1 are in series. Any one of them can stop the pump. None may be jumped out.
START-UP READINGS, FILL IN AND LEAVE A COPY IN THE CONTROL BOX
Date, time
Water level, ft
P1, psi
P2, psi
Meter, gal
Flow, gpm
Amps
Disinfect the well and drop pipe (50 ppm chlorine, 12 hours) after the pump is set, then pump clear to the swale 150 ft south, not to the creek. Take
one stock-water sample (TDS, nitrate, sulfate, coliform) before the herd drinks. Leave the Old House Well as it is.

--- page 12 of 16 ---
VANDEL RANCH
OFF-CREEK WATER
Hicks Valley, Marin County,
California
Coastal Hills Grazing Trust
Coast Range Conservancy,
Agreement R4-017
SHEET TITLE
Trench and pipe
details
SCALE (11 x 17 print)
Trench sections: 1 in. = 1 ft
DATE
March 2026
DATUM
Elevations NAVD88. Local grid, US
survey feet. Survey: L. OBrien, Feb
17-19, 2026.
REVISIONS
0
Final design
3/2026
DESIGNED
CHECKED
ENGINEER'S STAMP
Not for construction until
stamped and signed.
SHEET
D-2
12 of 16
1
LINE A: TWO PIPES, ONE TRENCH
1 in. = 1 ft. Looking toward the tanks
1 in. SDR 9
rising main
NORTH side
1-1/4 in. SDR 11
gravity
SOUTH side
6 in. clear
24 in. least
30 in.
12 to 16 in.
Warning tape,
12 in. down
2
ONE PIPE: A1, C2, LATERALS
1 in. = 1 ft
No. 12 tracer wire,
taped to pipe
30 in.
4 in. bed under,
6 in. over pipe,
screened soil
Trench soil, tamped
in 8 in. lifts
3
IN ROCK
1 in. = 1 ft. A 20+84 to 26+75, C2 3+25 to 5+75
30 in.
4 in. bed under pipe,
6 in. over: screened
soil or sand, none
over 3/8 in.
4
ROCK SHORT-COVER
Only if a 30 in. trench will not go
12 in. least
4 in. concrete cap over a Sch 40 sleeve. 50 ft at a time, at most. Photograph
and mark on the as-builts.
5
WATER BAR AND CLAY PLUG
Profile along the trench
Bar 12 in. high, 30 degrees off
square, ends on undisturbed ground
Clay plug, 3 ft long, full trench
Slope of the trench
Bar every
Clay plug
Under 10%
100 ft
none
10 to 15%
75 ft
every second bar
Over 15%
50 ft
every bar
6
ROAD AND FENCE CROSSINGS
• Ranch road, A 1+94 and A 29+93: 36 in. cover, both pipes in one 4 in. Sch 40 sleeve,
20 ft long. Backfill in 6 in. lifts, tamped hard, crowned 2 in.
• Fences, A 2+66, A 15+60, C2 11+76: let the wires down, do not cut posts. Put back
tight the same day. Cattle may be on either side: ask Abigail first.
• Open trench overnight: no more than 300 ft, with an earth ramp every 100 ft and
plywood at the ends so stock and wildlife can get out.
7
JOINTS AND LAYING
• Butt or socket fusion (ASTM F2620). No barbed fittings underground.
• Snake the pipe in the trench. Backfill in the cool of the morning. Pipe laid hot pulls
back when it cools.
• Bend no tighter than 4 ft radius, 5 ft for the 2 in.
• Cap every open end at the end of the day.
PIPE SCHEDULE
Where
Pipe
Length, ft
Class, psi Highest working,
psi
Share of class
Rising main, all of Line A
1 in. SDR 9
3,145
250
160
64%
Gravity A, A1, laterals
1-1/4 in. SDR 11
3,616
200
119
59%
C2, tanks to 14+69
2 in. SDR 11
1,469
200
22
11%
C2, 14+69 to T-4
1-1/4 in. SDR 11
936
200
49
25%
All PE 4710, ASTM D3035, IPS size. Read the print line before each coil goes in: the 1 in. SDR 9 and SDR 11
look alike. If PRV-1 ever fails, the pipe at T-1 sees 161 psi, 80% of class. The pipe holds. The float valves
may not.
PRESSURE TESTS, ALL PIPE
Line
Test at
How
Rising main
200 psi at W-1
RV-1 off, gate valve at tanks shut
Gravity A and A1
180 psi at T-1
PRV-1 bypass open, float valves off
C2
100 psi at T-4
Float valve off
Water only, never air. Top up for 4 hours, drop 10 psi, then watch 1 hour. Pass: within 5% (ASTM F2164).
Leave joints open to view until it passes.

--- page 13 of 16 ---
VANDEL RANCH
OFF-CREEK WATER
Hicks Valley, Marin County,
California
Coastal Hills Grazing Trust
Coast Range Conservancy,
Agreement R4-017
SHEET TITLE
Trough details
SCALE (11 x 17 print)
Plan: 1/8 in. = 1 ft
Section: 1/2 in. = 1 ft
DATE
March 2026
DATUM
Elevations NAVD88. Local grid, US
survey feet. Survey: L. OBrien, Feb
17-19, 2026.
REVISIONS
0
Final design
3/2026
DESIGNED
CHECKED
ENGINEER'S STAMP
Not for construction until
stamped and signed.
SHEET
D-3
13 of 16
1
TROUGH PLAN
1/8 in. = 1 ft. Same at T-1, T-2, T-3, T-4
Float box, steel lid, bolted.
FV-1 and riser inside. On the
UPHILL side, where the pipe comes in
supply
Wildlife ramp WE-1,
touching the wall,
reaches the floor
2 in. overflow drain, 2% fall, 50 ft
downhill to a 3 x 5 ft rock pad.
Screen the end
17 ft
12 ft apron
TR-10 trough, 10 ft x 24 in.,
1,100 gal
2
SECTION
1/2 in. = 1 ft. Half shown past the pipe side
FV-1 float valve,
1.5 ft above the ground
1-1/4 in. riser in
3 in. Sch 40 sleeve
up through the base
Isolation valve in box, outside the
apron. IV-5 and IV-6: 20 ft from the
trough. IV-3 and IV-4: at the tee, 40 ft
Standpipe overflow,
1 in. over water
12 ft apron, falls 4% away (cut short here)
8 in. of 3 in. minus rock,
choked with fines, on
geotextile, tamped soil
24 in.
TROUGH SETTINGS
Trough
Ground, ft
North
East
Static, psi
Flowing, psi
PRV
Note
T-1
249.0
21250
10800
70
55
Yes
Below PRV-1
T-2
341.4
21940
11900
30
24
Yes
Below PRV-1
T-3
452.4
22540
12900
71
60
No
None. 71 of 80 allowed
T-4
505.0
21000
14900
48
37
No
IV-6 throttled to 10 gpm
Ground at T-2 and T-3 is from the County contours, 40 ft off the surveyed line. Shoot it before setting the pad. If T-3
comes out below 435, call the engineer: the float valve would be over 80 psi without a PRV.
TO TEST THE FILL
With tanks at any level, drop the trough 5 in. and time the float. 5 in. is about 245 gal. At 10 gpm that takes 24 to 25
minutes. T-1, T-2 and T-3 may run faster, which is fine. T-4 may not: close IV-6 until it takes at least 24 minutes.
BUILDING IT
1. Level pad 14 ft across, cut or fill no more than 2 ft (easement limit is 4
ft). Put cut on the uphill side. Tamp hard.
2. Geotextile over the whole 34 ft circle, 8 oz non-woven, laps 18 in. Rock on
top, 8 in., rolled.
3. Trough dead level both ways, within 1/4 in.
4. Water line 5 in. below the rim. Standpipe top 1 in. above the water line.
5. Bolt the float box lid. Cattle will find a loose one.
6. Ramp WE-1 goes in before the trough is filled.
7. T-3 is close to the ranch road. Keep the apron out of the wheel tracks and
run the drain south.
8. T-1 is 140 ft from the creek fence. Run its drain south, along the fence,
not toward the creek.
WHY 10 GPM
The herd moves as one. On the hottest week it drinks 3,584 gal a day. Each
trough must take that in over 6 hours: 10 gpm. The 1,100 gal in the trough
covers the rush at mid-day while the float catches up.

--- page 14 of 16 ---
VANDEL RANCH
OFF-CREEK WATER
Hicks Valley, Marin County,
California
Coastal Hills Grazing Trust
Coast Range Conservancy,
Agreement R4-017
SHEET TITLE
Valve details
SCALE (11 x 17 print)
Not to scale
DATE
March 2026
DATUM
Elevations NAVD88. Local grid, US
survey feet. Survey: L. OBrien, Feb
17-19, 2026.
REVISIONS
0
Final design
3/2026
DESIGNED
CHECKED
ENGINEER'S STAMP
Not for construction until
stamped and signed.
SHEET
D-4
14 of 16
1
PRV-1: PRESSURE-REDUCING STATION
Line A 9+60. Seen from the south side, flow right to left, downhill
from tanks, 119 psi
to T-2, T-1
30 psi
BYPASS, globe valve, SHUT and tagged
Gate in
Gate out
P3
0-200
P4
0-100
Strainer, 40 mesh
PRV
1 in. bronze, 25-75 psi.
SET 30 psi
box 5 ft long, 30 in. wide, open bottom on 6 in. gravel
SETTING PRV-1
1. Flush the line through DV-2 first, with the strainer screen out. Put the screen back.
2. Shut the bypass. Open both gates slowly.
3. With T-1 and T-2 full and shut, turn the PRV until P4 reads 30. Wait 15 minutes. If it creeps past 33, clean or
change the seat.
4. Run T-1. P4 should hold 20 or better.
5. Check T-1 at its riser: 70 psi with the float shut. Over 80 is a fail.
6. Hang a tag in the box: "30 psi. Bypass stays shut."
A PRV that fails lets 119 to 159 psi through to floats rated for 80. Read P4 once a month.
2
AIR / VACUUM VALVE
AV-1, AV-2, AV-3
1 in. combination valve,
200 psi, screened
Ball valve, open
Tee on top of the pipe
AV-3 is the one that matters. It sits at the crest of the saddle,
C2 12+50. Put the tee at the very top, not 5 ft past it. Vent the
box lid.
3
ISOLATION VALVE
IV-1 to IV-6
Stem extension to
within 12 in. of the lid
Full-port bronze or PE ball
valve, 200 psi, line size
Set the pipe on undisturbed soil each side so the valve carries
no load. IV-6 is a globe valve, because it throttles. Once set,
take off the handle and wire it to the lid.
4
DRAIN AND FLUSH VALVE
DV-1, DV-2
1 in. to daylight, screened,
2 x 3 ft rock pad
DV-1: C2 low point, 5+00. Drain west, down the slope. DV-2:
end of A1 by T-1. Drain south. Open slowly, full flow for 5
minutes, once a year and after any repair.
ALL BOXES
• Polymer concrete or HDPE, lid bolted, rated for cattle and
a pickup.
• Lid 1 in. above ground on the trench line.
• 6 in. of gravel under, filter cloth round the sides.
• Stamp or paint the tag (IV-3, AV-1...) inside the lid.
• A steel T-post beside each box, 4 ft high, painted white,
so it can be found in tall grass.
• Tracer wire comes up inside every box, 2 ft spare.

--- page 15 of 16 ---
VANDEL RANCH
OFF-CREEK WATER
Hicks Valley, Marin County,
California
Coastal Hills Grazing Trust
Coast Range Conservancy,
Agreement R4-017
SHEET TITLE
Fence and restoration
details
SCALE (11 x 17 print)
Detail 1: 3/8 in. = 1 ft
Others not to scale
DATE
March 2026
DATUM
Elevations NAVD88. Local grid, US
survey feet. Survey: L. OBrien, Feb
17-19, 2026.
REVISIONS
0
Final design
3/2026
DESIGNED
CHECKED
ENGINEER'S STAMP
Not for construction until
stamped and signed.
SHEET
D-5
15 of 16
1
CREEK FENCE AND TANK FENCE
3/8 in. = 1 ft. Four smooth wires on steel posts. Wildlife can pass over and under
16 in. SMOOTH
22 in.
28 in.
40 in. SMOOTH
H-brace: 5 in. posts, 8 ft apart, 3 ft deep,
4 in. rail, twist wire. At ends, bends, gates
and every 660 ft
6 ft steel T-posts, 1.33 lb/ft,
12 ft apart, 24 in. deep
12 ft
All four wires 12-1/2 ga. galvanized, barbless. Top wire never over 42 in., bottom never under 16 in., at least 12 in. between the top two. White clips on the
top wire mid-span where it crosses game trails.
2
WATER GAP AT THE GULCH MOUTH
Creek fence, near N 19930. No digging between the banks
5 ft
5 ft
3/8 in. galvanized cable, bank to bank
Hanging panel, one clip per drop. Swings and lifts in a flood
Set posts by hand or from the bank top. Keep machines 10 ft back from the edge. If the banks are more than 40 ft
apart, or the ground at the edge is soft, stop and call the Trust.
3
16 FT GATE
Three: two in the creek fence, one at the tanks
16 ft tube gate, galvanized
Bottom rail 16 in. up. H-brace both sides. Chain and a latch a rider can
work. Two-way hinges.
4
PUTTING THE GROUND BACK
1. Strip topsoil and pile it apart. It goes back last.
2. Crown the trench 2 in. Build water bars the same day (D-2).
3. Seed by October 15, before the first rain. Broadcast, rake in 1/4 in.
4. Cover with weed-free straw, 2 tons per acre, crimped. On slopes over 15% add jute
net.
5. Disturbed strip no wider than 15 ft. About 2.1 acres in all.
6. Keep cattle off the seeded strip at the tanks and the apron edges until the first spring.
A single hot wire will do.
7. Wash machines before they come on the ranch. No weeds from the last job.
SEED
Kind
lb per acre, pure live
lb for 2.1 acres
California brome (Bromus carinatus)
10
21
Blue wildrye (Elymus glaucus)
8
17
Purple needlegrass (Stipa pulchra)
4
8
Small fescue (Festuca microstachys)
3
6
Total
25
52
Coast Range seed source. If one is out of stock, put its weight on the brome. No annual ryegrass.
No fertilizer within 200 ft of the creek.
RAIN AND SPILLS
• Straw wattles on contour below the tank pad and at T-1 before any rain in the forecast.
• Fuel and park at the barn, not within 100 ft of the creek, gulch or pond.
• Trench spoil on the uphill side.

--- page 16 of 16 ---
VANDEL RANCH
OFF-CREEK WATER
Hicks Valley, Marin County,
California
Coastal Hills Grazing Trust
Coast Range Conservancy,
Agreement R4-017
SHEET TITLE
Valve schedule,
quantities, build
sequence, tests
SCALE (11 x 17 print)
None
DATE
March 2026
DATUM
Elevations NAVD88. Local grid, US
survey feet. Survey: L. OBrien, Feb
17-19, 2026.
REVISIONS
0
Final design
3/2026
DESIGNED
CHECKED
ENGINEER'S STAMP
Not for construction until
stamped and signed.
SHEET
N-1
16 of 16
VALVE SCHEDULE
Tag
Kind
Where
North
East
Ground
Size
Normal position
IV-1
Isolation
Tank yard, start of Line A gravity
22874
13885
610.7
1-1/4 in.
Open
IV-2
Isolation
Tank yard, start of Line C2
22869
13890
610.6
2 in.
Open
AV-1
Air/vacuum
3 ft downhill of IV-1
22875
13882
610.6
1 in.
Automatic
AV-2
Air/vacuum
3 ft downhill of IV-2
22866
13890
610.5
1 in.
Automatic
AV-3
Air/vacuum
C2 12+50, crest of the saddle
21672
14025
596.8
1 in.
Automatic
DV-1
Drain
C2 5+00, low point
22403
13865
569.4
1 in.
Shut
DV-2
Drain
A1 3+66, 5 ft before IV-5
21267
10819
251.1
1 in.
Shut
PRV-1
Pressure
reducing
A 9+60, uphill of T-2 tee
21935
11950
345.3
1 in.
Set 30 psi
IV-3
Isolation
Lateral to T-3 at A 20+67
22500
12900
450.0
1-1/4 in.
Open
IV-4
Isolation
Lateral to T-2 at A 8+99
21900
11900
340.1
1-1/4 in.
Open
IV-5
Isolation
A1 3+71, 20 ft before T-1
21264
10815
250.7
1-1/4 in.
Open
IV-6
Isolation
C2 23+85, 20 ft before T-4
21005
14880
506.7
1-1/4 in.
Throttled to 10 gpm, handle off
QUANTITIES (pay items, same numbers as the budget)
Item
Work
Quantity
Unit
C1
Mobilize and demobilize
1 LS
C2
Trench 30 in., bedding, backfill, tracer wire and tape
6,021 LF
C3
Rock in trench, added
841 LF
C4
Second line laid in open trench
3,145 LF
C5
PE pipe 1 in. SDR 9, furnished, laid, tested
3,145 LF
C6
PE pipe 1-1/4 in. SDR 11, furnished, laid, tested
4,552 LF
C7
PE pipe 2 in. SDR 11, furnished, laid, tested
1,469 LF
C8
Trench restoration, seed, straw, water bars
6,021 LF
C9
5,000 gal tank with pad, anchors, piping
3 EA
C10
Equip well W-1: pump, controls, relief, flow control
1 LS
C11
Electrical, barn panel to wellhead
1 LS
C12
Tank-to-well level control, radio
1 LS

… (the rest is in the original file)
```
