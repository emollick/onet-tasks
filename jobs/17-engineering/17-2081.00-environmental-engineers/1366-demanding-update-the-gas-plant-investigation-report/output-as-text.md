# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Harrow\_Street\_Data\_and\_Calculations.xlsx

[Open the file](output/Harrow_Street_Data_and_Calculations.xlsx) · Excel workbook, 474 KB

**Sheet: README**

| Harrow Street former MGP: calculations and data tables |   |   |
|---|---|---|
| Supports the Supplemental Investigation and Recommendations Report, May 2026. Data from 2017 through April 2026. |   |   |
| Sheet | Contents | Report section |
| Inputs | Constants, datum shift, conductivity, building dimensions | All |
| Action\_levels | Project action levels | All |
| Wells | Survey, screens, position relative to till | 3, 4.1 |
| Borings | Stratigraphy, till and tar elevations; tar path | 2, 4.1; Figures 2, 3 |
| Water\_levels | Elevations for all rounds; raw fluid levels | 3; Figures 5, 6 |
| Gradients | Plane fits, well pairs, velocity, the 2023 calculation repeated | 3 |
| River\_stage | Daily record with statistics | 3, 5; Figure 7 |
| GW\_results | All groundwater results by well and round | 4.3 |
| River\_GSI | River wells against GSI levels, with ratios | 5; Figure 9 |
| River\_dilution | Mixing calculation on specific conductance | 5; Figure 8 |
| River\_trend | Mann-Kendall tests by river condition | 5 |
| Field\_params | pH, conductance, oxygen and other readings | 5 |
| Source\_ID | Gas plant and gasoline markers | 4.3; Figure 11 |
| Cobb\_418 | Basement, sump, water table, volatilization levels, distances | 6; Figure 12 |
| Cyanide | Total and available cyanide | 5.3 |
| Soil | Soil results against direct contact levels | 4.2 |
| Volumes | Holder and tar volumes, for scale | 8 |
| Duplicates | Field duplicate precision | Appendix B |
| Check\_2023 | 2023 tables checked against source files | 7 |
| C1\_to\_C8 | Status of the eight 2023 conclusions | 7 |
| Record\_notes | Disagreements and gaps in the record | Appendix B |
| Lab\_EDD | Complete laboratory file, 3,432 results, plus EVENT and KEY columns | All |
| Blue text = value from the project record or an assumption. Black = formula or label. Red shading = above the level named on that sheet. Yellow = key result. |   |   |
| "&lt;" = not detected at the reporting limit shown. Nondetects are never counted as exceedances. |   |   |
| Low river: sampled with the river below 704.2 ft (Oct 2017, 2018, 2019, Apr 2024, Oct 2025). High river: above 707.6 ft (May 2020, Apr 2021, 2022, 2023, 2025, 2026). |   |   |
| Elevations are ft NAVD 88. Coordinates are the site grid in feet from the southwest property corner. |   |   |

**Sheet: Inputs**

| Constants and assumptions used in the calculations |   |   |   |
|---|---|---|---|
| Blue = value taken from the project record or assumed. Black = formula. All elevations in this workbook are ft NAVD 88 unless a column says otherwise. |   |   |   |
| Item | Value | Unit | Source or basis |
| Datum shift: NAVD 88 = NGVD 29 minus | 0.47 | ft | Surveyor letter, Nov 12, 2025 |
| River gauge zero | 697.5 | ft NGVD 29 | Gauge plate; confirmed in surveyor letter |
| River gauge zero | 697.03 | ft NAVD 88 | Calculated |
| Hydraulic conductivity, MW-4 | 31 | ft/day | 2023 report Table 1 (slug test) |
| Hydraulic conductivity, MW-7 | 22 | ft/day | 2023 report Table 1 |
| Hydraulic conductivity, MW-9 | 44 | ft/day | 2023 report Table 1 |
| Hydraulic conductivity, MW-10 | 38 | ft/day | 2023 report Table 1 |
| Hydraulic conductivity, MW-12 | 27 | ft/day | 2023 report Table 1 |
| Geometric mean hydraulic conductivity | 31.4541 | ft/day | Calculated; matches the 2023 value of 31 |
| Effective porosity | 0.3 | - | 2023 report value, kept. Not measured |
| Front walk at door, 418 Cobb (BL-5) | 713.21 | ft NAVD 88 | Survey, Other points |
| First floor above front walk | 3 | ft | Center director, Mar 23, 2026 e-mail (architect drawings) |
| Basement slab below first floor | 8 | ft | Same e-mail |
| Sump pit depth below slab | 30 | in | Same e-mail |
| Holder No. 2 diameter | 80 | ft | 2023 report Section 1 |
| Holder No. 2 depth in ground | 16 | ft | 2023 report Section 1 ("about 16 feet") |
| Tar thickness in Holder No. 2 at B-10 | 2.6 | ft | Boring log B-10 (one location only) |
| Slab-to-water distance assumed by the volatilization levels | 10 | ft | Project Action Levels note ("at least 10 feet") |

**Sheet: Action\_levels**

| Project action levels (HS-WP-04 Table 4, revised January 2025) |   |   |   |
|---|---|---|---|
| Copied from Project\_Action\_Levels.pdf. Blank = no level set. GSI applies at MW-8, MW-9 and MW-10. The table lists "Cyanide" for groundwater without saying total or available: see Cyanide sheet. |   |   |   |
| Groundwater (µg/L) | Residential drinking water | GSI | Volatilization to indoor air, residential |
| Benzene | 5 | 200 | 28 |
| Toluene | 790 | 270 | 3600 |
| Ethylbenzene | 74 | 18 | 70 |
| Xylenes, total | 280 | 41 | 480 |
| Styrene | 100 | 80 | 1900 |
| Methyl tert-butyl ether (MTBE) | 40 | 7100 | 2600 |
| Naphthalene | 520 | 11 | 110 |
| Acenaphthene | 1300 | 38 |   |
| Fluorene | 880 | 12 |   |
| Phenanthrene | 52 | 2 |   |
| Fluoranthene | 210 | 1.6 |   |
| Pyrene | 140 |   |   |
| Benzo(a)anthracene | 2.1 |   |   |
| Benzo(a)pyrene | 5 |   |   |
| Cyanide | 200 | 5.2 |   |
| Soil (mg/kg) | Nonresidential direct contact | Residential direct contact |   |
| Benzene | 840 | 180 |   |
| Naphthalene | 52000 | 16000 |   |
| Benzo(a)pyrene | 8 | 2 |   |
| Cyanide, total | 250 | 12 |   |

**Sheet: Wells**

| Monitoring wells: survey, screens and position of each screen relative to the till |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Survey by Johnson Land Surveying, Nov 2025. Well base = screen bottom + end cap or sump. A well with a gap of more than about 0.5 ft above the till could not show a thin tar layer lying on the till. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Boring | Easting (ft) | Northing (ft) | Ground el. | TOC 2017 (ft NGVD 29) | TOC Nov 2025 (ft NAVD 88) | TOC difference (ft) | Screen top (ft bgs) | Screen bottom (ft bgs) | Cap or sump (ft) | Screen top el. | Screen bottom el. | Well base el. | Top of till el. at boring | Gap, well base to till (ft) |
| MW-1 | B-1 | 43 | 62 | 717.73 | 720.88 | 720.41 | 0.47 | 4.5 | 14.5 | 0.3 | 713.23 | 703.23 | 702.93 | 702.79 | 0.14 |
| MW-2 | B-16 | 294 | 62 | 715.9 | 719.03 | 718.56 | 0.47 | 5 | 15 | 0.3 | 710.9 | 700.9 | 700.6 | 700.18 | 0.42 |
| MW-3 | B-3 | 48 | 292 | 717.66 | 720.71 | 720.24 | 0.47 | 7 | 17 | 0.3 | 710.66 | 700.66 | 700.36 | 700.07 | 0.29 |
| MW-4 | B-7 | 209 | 347 | 717.87 | 720.84 | 720.37 | 0.47 | 5.5 | 15.5 | 0.3 | 712.37 | 702.37 | 702.07 | 701.94 | 0.13 |
| MW-5 | B-5 | 205 | 260 | 717.56 | 720.53 | 720.06 | 0.47 | 8.2 | 18.2 | 1.5 | 709.36 | 699.36 | 697.86 | 699.39 | -1.53 |
| MW-6 | B-10 | 143 | 192 | 717.7 | 717.91 | 717.44 | 0.47 | 5 | 15 | 0.3 | 712.7 | 702.7 | 702.4 |   |   |
| MW-7 | B-4 | 74 | 402 | 716.59 | 719.56 | 719.09 | 0.47 | 4 | 14 | 0.3 | 712.59 | 702.59 | 702.29 | 702.16 | 0.13 |
| MW-8 | B-11 | 124 | 478 | 712.61 | 715.65 | 715.18 | 0.47 | 2 | 12 | 0.3 | 710.61 | 700.61 | 700.31 | 700.26 | 0.05 |
| MW-9 | B-12 | 224 | 480 | 712.61 | 715.68 | 715.21 | 0.47 | 3 | 13 | 0.3 | 709.61 | 699.61 | 699.31 | 699.39 | -0.08 |
| MW-10 | B-15 | 333 | 479 | 711.74 | 714.71 | 714.24 | 0.47 | 3.5 | 13.5 | 0.3 | 708.24 | 698.24 | 697.94 | 697.56 | 0.38 |
| MW-11 | B-17 | 389 | 106 | 713.44 | 713.62 | 713.15 | 0.47 | 4 | 14 | 0.3 | 709.44 | 699.44 | 699.14 | 698.82 | 0.32 |
| MW-12 | B-18 | 383 | 426 | 712.44 | 712.66 | 712.19 | 0.47 | 4.5 | 14.5 | 0.3 | 707.94 | 697.94 | 697.64 | 697.25 | 0.39 |
| MW-13 | SB-27 | 339 | 142 | 714.88 |   | 714.45 |   | 5.5 | 15.5 | 0.3 | 709.38 | 699.38 | 699.08 | 699.07 | 0.01 |
| MW-14 | SB-28 | 392 | 200 | 713.27 |   | 712.98 |   | 4.5 | 14.5 | 0.3 | 708.77 | 698.77 | 698.47 | 696.22 | 2.25 |
| MW-15 | SB-32 | 416 | 327 | 712.75 |   | 712.38 |   | 4 | 14 | 0.3 | 708.75 | 698.75 | 698.45 | 698.14 | 0.31 |
| MW-16 | SB-30 | 444 | 120 | 712.66 |   | 712.2 |   | 5 | 15 | 0.3 | 707.66 | 697.66 | 697.36 | 696.96 | 0.4 |
| MW-14 is the only well that ends well above the till: its base is 2.2 ft above the till and its screen ends 1.2 ft above the top of the tar logged 8.5 ft away in SB-28. MW-5 has a 1.5 ft sump set into the till. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Borings**

| Soil borings: stratigraphy and tar, converted to NAVD 88 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 2017 logs (B series) are in NGVD 29; 2025-26 logs (SB series) are in NAVD 88. Depths transcribed from the boring logs. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SB-31 coordinates and elevation are those of the November 2025 stake. The surveyor had not confirmed the drilled position. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Boring | Easting (ft) | Northing (ft) | Ground el. as reported | Datum | Ground el. (NAVD 88) | Total depth (ft) | Boring base el. | Depth to till (ft) | Top of till el. | Tar top (ft bgs) | Tar bottom (ft bgs) | Tar top el. | Tar bottom el. | Highest class of tar sign | Log observation |
| B-1 | 40 | 60 | 718.16 | NGVD 29 | 717.69 | 16.4 | 701.29 | 14.9 | 702.79 |   |   |   |   | None | No odor, staining or sheen |
| B-2 | 60 | 170 | 718.3 | NGVD 29 | 717.83 | 16.5 | 701.33 | 15 | 702.83 |   |   |   |   | None | No odor, staining or sheen |
| B-3 | 45 | 290 | 718.04 | NGVD 29 | 717.57 | 19 | 698.57 | 17.5 | 700.07 |   |   |   |   | None | No odor, staining or sheen |
| B-4 | 70 | 400 | 717.03 | NGVD 29 | 716.56 | 15.9 | 700.66 | 14.4 | 702.16 |   |   |   |   | None | No odor, staining or sheen |
| B-5 | 200 | 258 | 718.06 | NGVD 29 | 717.59 | 19.7 | 697.89 | 18.2 | 699.39 | 17.4 | 18.2 | 700.19 | 699.39 | Tar-saturated | Tar-saturated, black, viscous; tar runs from liner. PID max 410 |
| B-6 | 232 | 246 | 718.1 | NGVD 29 | 717.63 | 20.6 | 697.03 | 19.1 | 698.53 | 18.3 | 19.1 | 699.33 | 698.53 | Tar-coated | Tar-coated grains, black. PID max 320 |
| B-7 | 205 | 345 | 718.31 | NGVD 29 | 717.84 | 17.4 | 700.44 | 15.9 | 701.94 |   |   |   |   | Odor | Tar-like odor 9.9-15.9 ft, no sheen |
| B-8 | 140 | 300 | 718.05 | NGVD 29 | 717.58 | 18.7 | 698.88 | 17.2 | 700.38 |   |   |   |   | None | No odor, staining or sheen |
| B-9 | 183 | 284 | 718.19 | NGVD 29 | 717.72 | 29.4 | 688.32 | 17.4 | 700.32 |   |   |   |   | Sheen | Sheen, tar-like odor 16.5-17.4 ft. Till 17.4-29.4 ft clean, PID 0.0 at every foot |
| B-10 | 140 | 190 | 718.14 | NGVD 29 | 717.67 | 16.2 | 701.47 | not reached |   | 13.6 | 16.2 | 704.07 | 701.47 | Tar-saturated | Inside Holder No. 2. Tar and sludge on tank floor; refusal at 16.2 ft on brick and concrete. Till not reached |
| B-11 | 120 | 476 | 713.03 | NGVD 29 | 712.56 | 13.8 | 698.76 | 12.3 | 700.26 |   |   |   |   | None | Blue staining on gravel (log gives 4.6 ft in text, 6.3-9.3 ft in interval column) |
| B-12 | 220 | 478 | 713.16 | NGVD 29 | 712.69 | 14.8 | 697.89 | 13.3 | 699.39 |   |   |   |   | Odor | Faint tar-like odor 7.3-13.3 ft |
| B-13 | 300 | 275 | 715.98 | NGVD 29 | 715.51 | 17.2 | 698.31 | 15.7 | 699.81 |   |   |   |   | None | No odor, staining or sheen |
| B-14 | 380 | 204 | 714.12 | NGVD 29 | 713.65 | 12 | 701.65 | not reached |   |   |   |   |   | Odor | Faint naphthalene-like odor 10.6-12.0 ft. Ended at 12.0 ft (target depth). Till not reached |
| B-15 | 330 | 477 | 712.23 | NGVD 29 | 711.76 | 15.7 | 696.06 | 14.2 | 697.56 |   |   |   |   | Odor | Faint odor 9.2-14.2 ft |
| B-16 | 290 | 60 | 716.35 | NGVD 29 | 715.88 | 17.2 | 698.68 | 15.7 | 700.18 |   |   |   |   | None | No odor, staining or sheen |
| B-17 | 385 | 104 | 713.89 | NGVD 29 | 713.42 | 16.1 | 697.32 | 14.6 | 698.82 |   |   |   |   | Gasoline odor | Gasoline-like odor 6.0-14.6 ft, gray staining. PID max 540 |
| B-18 | 380 | 424 | 712.82 | NGVD 29 | 712.35 | 16.6 | 695.75 | 15.1 | 697.25 |   |   |   |   | Odor | Faint odor 10.1-15.1 ft |
| SB-19 | 166 | 238 | 717.96 | NAVD 88 | 717.96 | 19.8 | 698.16 | 17.8 | 700.16 | 17.5 | 17.8 | 700.46 | 700.16 | Tar blebs | Trace tar blebs on gravel. PID max 130 |
| SB-20 | 92 | 130 | 717.82 | NAVD 88 | 717.82 | 17.1 | 700.72 | 15.1 | 702.72 |   |   |   |   | None | No odor, staining or sheen |
| SB-21 | 272 | 232 | 716.37 | NAVD 88 | 716.37 | 20.3 | 696.07 | 18.3 | 698.07 | 17.5 | 18.3 | 698.87 | 698.07 | Tar-saturated | Tar-saturated, black. PID max 385 |
| SB-22 | 275 | 312 | 716.28 | NAVD 88 | 716.28 | 17 | 699.28 | 15 | 701.28 |   |   |   |   | Odor | Faint odor 11.0-15.0 ft |
| SB-23 | 60 | 352 | 717.63 | NAVD 88 | 717.63 | 17.8 | 699.83 | 15.8 | 701.83 |   |   |   |   | None | No odor, staining or sheen |
| SB-24 | 50 | 232 | 717.72 | NAVD 88 | 717.72 | 17.6 | 700.12 | 15.6 | 702.12 |   |   |   |   | None | Black cinders, clinker, ash and coal 0-6.1 ft: dry, brittle, no odor, no sheen, PID 0.0. Not tar |
| SB-25 | 331 | 213 | 714.6 | NAVD 88 | 714.6 | 19.7 | 694.9 | 17.7 | 696.9 | 17.1 | 17.7 | 697.5 | 696.9 | Tar-coated | Tar-coated grains, black. PID max 290 |
| SB-26 | 335 | 285 | 714.89 | NAVD 88 | 714.89 | 16.7 | 698.19 | 14.7 | 700.19 |   |   |   |   | Odor | Tar-like odor 9.7-14.7 ft, no sheen |
| SB-27 | 335 | 140 | 714.87 | NAVD 88 | 714.87 | 17.8 | 697.07 | 15.8 | 699.07 |   |   |   |   | None | No odor, staining or sheen |
| SB-28 | 386 | 194 | 713.32 | NAVD 88 | 713.32 | 19.1 | 694.22 | 17.1 | 696.22 | 15.8 | 17.1 | 697.52 | 696.22 | Tar-saturated | Tar-saturated, black; tar runs from liner. PID max 440 |
| SB-29 | 393 | 285 | 713.11 | NAVD 88 | 713.11 | 16 | 697.11 | 14 | 699.11 |   |   |   |   | Odor | Naphthalene-like odor 8.0-14.0 ft, no sheen |
| SB-30 | 440 | 118 | 712.66 | NAVD 88 | 712.66 | 17.7 | 694.96 | 15.7 | 696.96 |   |   |   |   | Gasoline odor | Gasoline-like odor 6.7-15.7 ft, gray staining. PID max 610 |
| SB-31 | 462 | 174 | 712.29 | NAVD 88 | 712.29 | 19.6 | 692.69 | 17.6 | 694.69 | 16 | 17.6 | 696.29 | 694.69 | Tar-saturated | Tar-saturated, black; tar runs from liner. PID max 465 |
| SB-32 | 412 | 325 | 712.84 | NAVD 88 | 712.84 | 16.7 | 696.14 | 14.7 | 698.14 |   |   |   |   | Odor | Naphthalene-like odor 7.7-14.7 ft, no sheen |
| Tar path on the till, tar well to SB-31 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Boring | Easting | Northing | Ground el. | Tar bottom depth (ft) | Top of till el. | Tar thickness (ft) | Segment length (ft) | Distance from B-5 (ft) | Till drop from B-5 (ft) |   |   |   |   |   |   |
| B-5 | 200 | 258 | 717.59 | 18.2 | 699.39 | 0.8 | 0 | 0 | 0 |   |   |   |   |   |   |
| B-6 | 232 | 246 | 717.63 | 19.1 | 698.53 | 0.8 | 34.176 | 34.176 | 0.86 |   |   |   |   |   |   |
| SB-21 | 272 | 232 | 716.37 | 18.3 | 698.07 | 0.8 | 42.3792 | 76.5553 | 1.32 |   |   |   |   |   |   |
| SB-25 | 331 | 213 | 714.6 | 17.7 | 696.9 | 0.6 | 61.9839 | 138.539 | 2.49 |   |   |   |   |   |   |
| SB-28 | 386 | 194 | 713.32 | 17.1 | 696.22 | 1.3 | 58.1893 | 196.728 | 3.17 |   |   |   |   |   |   |
| SB-31 | 462 | 174 | 712.29 | 17.6 | 694.69 | 1.6 | 78.5875 | 275.316 | 4.7 |   |   |   |   |   |   |
| Average slope of the till along the tar path |   |   |   |   |   |   |   | 0.0171 |   |   |   |   |   |   |   |
| B-14 (2017) ended above the tar found later in SB-28: ft short of tar top |   |   |   |   |   |   |   | 4.13 |   |   |   |   |   |   |   |

**Sheet: Water\_levels**

| Groundwater and river elevations, 2017 to 2026 (ft NAVD 88) |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Elevation = top of casing (Nov 2025 survey, NAVD 88) minus depth to water. The surveyor found no casing had moved since 2017, so one set of casing elevations serves all rounds. |   |   |   |   |   |   |   |   |   |   |   |
| Summary matrix |   |   |   |   |   |   |   |   |   |   |   |
| Event | Autumn 2017 | Autumn 2018 | Autumn 2019 | Spring 2020 | Spring 2021 | Spring 2022 | Spring 2023 | Spring 2024 | Spring 2025 | Autumn 2025 | Spring 2026 |
| Gauging date | 2017-10-17 | 2018-10-16 | 2019-10-15 | 2020-05-19 | 2021-04-13 | 2022-04-12 | 2023-04-11 | 2024-04-16 | 2025-04-15 | 2025-10-14 | 2026-04-14 |
| MW-1 | 706.64 | 706.74 | 706.71 | 707.84 | 707.89 | 707.97 | 708.02 | 706.81 | 708.04 | 706.62 | 708.06 |
| MW-2 | 707.41 | 707.5 | 707.48 | 708.62 | 708.69 | 708.73 | 708.78 | 707.55 | 708.79 | 707.4 | 708.84 |
| MW-3 | 705.34 | 705.45 | 705.39 | 706.99 | 707.03 | 707.16 | 707.17 | 705.47 | 707.22 | 705.32 | 707.29 |
| MW-4 | 705.19 | 705.28 | 705.24 | 707.03 | 707.2 | 707.26 | 707.29 | 705.36 | 707.34 | 705.2 | 707.42 |
| MW-5 | 705.82 | 705.88 | 705.85 | 707.3 | 707.43 | 707.47 | 707.53 | 705.95 | 707.57 | 705.75 | 707.59 |
| MW-7 | 704.75 | 704.78 | 704.77 | 706.88 | 707.01 | 707.11 | 707.2 | 704.88 | 707.22 | 704.69 | 707.32 |
| MW-8 | 704.3 | 704.35 | 704.34 | 707.13 | 707.28 | 707.42 | 707.49 | 704.43 | 707.57 | 704.25 | 707.7 |
| MW-9 | 704.29 | 704.4 | 704.35 | 707.15 | 707.33 | 707.49 | 707.55 | 704.44 | 707.61 | 704.29 | 707.73 |
| MW-10 | 704.33 | 704.42 | 704.36 | 707.18 | 707.35 | 707.47 | 707.55 | 704.45 | 707.66 | 704.32 | 707.75 |
| MW-11 | 707.39 | 707.44 | 707.41 | 708.59 | 708.67 | 708.74 | 708.75 | 707.5 | 708.77 | 707.35 | 708.86 |
| MW-12 | 704.74 | 704.85 | 704.81 | 707.11 | 707.25 | 707.37 | 707.41 | 704.93 | 707.47 | 704.74 | 707.6 |
| MW-13 |   |   |   |   |   |   |   |   |   | 706.9 | 708.46 |
| MW-14 |   |   |   |   |   |   |   |   |   | 706.6 | 708.24 |
| MW-15 |   |   |   |   |   |   |   |   |   | 705.57 | 707.69 |
| MW-16 |   |   |   |   |   |   |   |   |   | 707.34 | 708.89 |
| MW-6 | 713.48 | 713.51 | 713.47 | 713.7 | 713.69 | 713.61 | 713.56 | 713.46 | 713.54 | 713.34 | 713.65 |
| River | 704.01 | 704.09 | 704.05 | 707.65 | 707.87 | 708.05 | 708.13 | 704.15 | 708.24 | 703.98 | 708.38 |
| River condition | low | low | low | HIGH | HIGH | HIGH | HIGH | low | HIGH | low | HIGH |
| MW-9 minus river | 0.28 | 0.31 | 0.3 | -0.5 | -0.54 | -0.56 | -0.58 | 0.29 | -0.63 | 0.31 | -0.65 |
| Positive = groundwater discharges to the river. Negative = river water moves into the bank. MW-6 stands in water held inside Holder No. 2 and is not part of the water table. |   |   |   |   |   |   |   |   |   |   |   |
| Fluid level records |   |   |   |   |   |   |   |   |   |   |   |
| Event | Date | Well | Depth to water (ft TOC) | TOC el. | Water el. | Depth to DNAPL (ft TOC) | DNAPL thickness (ft) | DNAPL top el. | Measured total depth (ft TOC) | Remarks |   |
| Autumn 2017 | 2017-10-17 | MW-1 | 13.77 | 720.41 | 706.64 | ND |   |   | 17.35 |   |   |
| Autumn 2017 | 2017-10-17 | MW-2 | 11.15 | 718.56 | 707.41 | ND |   |   | 17.87 |   |   |
| Autumn 2017 | 2017-10-17 | MW-3 | 14.9 | 720.24 | 705.34 | ND |   |   | 19.77 |   |   |
| Autumn 2017 | 2017-10-17 | MW-4 | 15.18 | 720.37 | 705.19 | ND |   |   | 18.17 |   |   |
| Autumn 2017 | 2017-10-17 | MW-5 | 14.24 | 720.06 | 705.82 | 21.15 | 1.05 | 698.91 | 22.2 | Tar in sump; probe cleaned |   |
| Autumn 2017 | 2017-10-17 | MW-6 | 3.96 | 717.44 | 713.48 | 13.43 | 1.6 | 704.01 | 15.03 |   |   |
| Autumn 2017 | 2017-10-17 | MW-7 | 14.34 | 719.09 | 704.75 | ND |   |   | 16.65 |   |   |
| Autumn 2017 | 2017-10-17 | MW-8 | 10.88 | 715.18 | 704.3 | ND |   |   | 14.82 |   |   |
| Autumn 2017 | 2017-10-17 | MW-9 | 10.92 | 715.21 | 704.29 | ND |   |   | 15.86 |   |   |
| Autumn 2017 | 2017-10-17 | MW-10 | 9.91 | 714.24 | 704.33 | ND |   |   | 16.26 |   |   |
| Autumn 2017 | 2017-10-17 | MW-11 | 5.76 | 713.15 | 707.39 | ND |   |   | 13.86 |   |   |
| Autumn 2017 | 2017-10-17 | MW-12 | 7.45 | 712.19 | 704.74 | ND |   |   | 14.42 |   |   |
| Autumn 2018 | 2018-10-16 | MW-1 | 13.67 | 720.41 | 706.74 | ND |   |   | 17.37 |   |   |
| Autumn 2018 | 2018-10-16 | MW-2 | 11.06 | 718.56 | 707.5 | ND |   |   | 17.82 |   |   |
| Autumn 2018 | 2018-10-16 | MW-3 | 14.79 | 720.24 | 705.45 | ND |   |   | 19.82 |   |   |
| Autumn 2018 | 2018-10-16 | MW-4 | 15.09 | 720.37 | 705.28 | ND |   |   | 18.23 |   |   |
| Autumn 2018 | 2018-10-16 | MW-5 | 14.18 | 720.06 | 705.88 | 20.95 | 1.22 | 699.11 | 22.17 | Tar in sump; probe cleaned |   |
| Autumn 2018 | 2018-10-16 | MW-6 | 3.93 | 717.44 | 713.51 | 13.29 | 1.61 | 704.15 | 14.9 | Slow recovery after purge |   |
| Autumn 2018 | 2018-10-16 | MW-7 | 14.31 | 719.09 | 704.78 | ND |   |   | 16.74 |   |   |
| Autumn 2018 | 2018-10-16 | MW-8 | 10.83 | 715.18 | 704.35 | ND |   |   | 14.75 |   |   |
| Autumn 2018 | 2018-10-16 | MW-9 | 10.81 | 715.21 | 704.4 | ND |   |   | 15.76 |   |   |
| Autumn 2018 | 2018-10-16 | MW-10 | 9.82 | 714.24 | 704.42 | ND |   |   | 16.25 |   |   |
| Autumn 2018 | 2018-10-16 | MW-11 | 5.71 | 713.15 | 707.44 | ND |   |   | 13.92 |   |   |
| Autumn 2018 | 2018-10-16 | MW-12 | 7.34 | 712.19 | 704.85 | ND |   |   | 14.51 |   |   |
| Autumn 2019 | 2019-10-15 | MW-1 | 13.7 | 720.41 | 706.71 | ND |   |   | 17.37 |   |   |
| Autumn 2019 | 2019-10-15 | MW-2 | 11.08 | 718.56 | 707.48 | ND |   |   | 17.84 |   |   |
| Autumn 2019 | 2019-10-15 | MW-3 | 14.85 | 720.24 | 705.39 | ND |   |   | 19.77 |   |   |
| Autumn 2019 | 2019-10-15 | MW-4 | 15.13 | 720.37 | 705.24 | ND |   |   | 18.3 |   |   |
| Autumn 2019 | 2019-10-15 | MW-5 | 14.21 | 720.06 | 705.85 | 20.88 | 1.2 | 699.18 | 22.08 | Tar in sump; probe cleaned |   |
| Autumn 2019 | 2019-10-15 | MW-6 | 3.97 | 717.44 | 713.47 | 13.33 | 1.62 | 704.11 | 14.95 | Slow recovery after purge |   |
| Autumn 2019 | 2019-10-15 | MW-7 | 14.32 | 719.09 | 704.77 | ND |   |   | 16.69 |   |   |
| Autumn 2019 | 2019-10-15 | MW-8 | 10.84 | 715.18 | 704.34 | ND |   |   | 14.81 |   |   |
| Autumn 2019 | 2019-10-15 | MW-9 | 10.86 | 715.21 | 704.35 | ND |   |   | 15.88 |   |   |

… (107 more rows in the original file)

**Sheet: Gradients**

| Hydraulic gradient and groundwater velocity |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Part A: plane fitted by least squares to all water-table wells (MW-6 left out). Part B: well pairs. Part C: the 2023 calculation, repeated to show where the 3 ft/day came from. Velocity = K x gradient / porosity. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part A. Plane fit by event |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Easting | Northing | Autumn 2017 | Autumn 2018 | Autumn 2019 | Spring 2020 | Spring 2021 | Spring 2022 | Spring 2023 | Spring 2024 | Spring 2025 | Autumn 2025 | Spring 2026 |
| MW-1 | 43 | 62 | 706.64 | 706.74 | 706.71 | 707.84 | 707.89 | 707.97 | 708.02 | 706.81 | 708.04 | 706.62 | 708.06 |
| MW-2 | 294 | 62 | 707.41 | 707.5 | 707.48 | 708.62 | 708.69 | 708.73 | 708.78 | 707.55 | 708.79 | 707.4 | 708.84 |
| MW-3 | 48 | 292 | 705.34 | 705.45 | 705.39 | 706.99 | 707.03 | 707.16 | 707.17 | 705.47 | 707.22 | 705.32 | 707.29 |
| MW-4 | 209 | 347 | 705.19 | 705.28 | 705.24 | 707.03 | 707.2 | 707.26 | 707.29 | 705.36 | 707.34 | 705.2 | 707.42 |
| MW-5 | 205 | 260 | 705.82 | 705.88 | 705.85 | 707.3 | 707.43 | 707.47 | 707.53 | 705.95 | 707.57 | 705.75 | 707.59 |
| MW-7 | 74 | 402 | 704.75 | 704.78 | 704.77 | 706.88 | 707.01 | 707.11 | 707.2 | 704.88 | 707.22 | 704.69 | 707.32 |
| MW-8 | 124 | 478 | 704.3 | 704.35 | 704.34 | 707.13 | 707.28 | 707.42 | 707.49 | 704.43 | 707.57 | 704.25 | 707.7 |
| MW-9 | 224 | 480 | 704.29 | 704.4 | 704.35 | 707.15 | 707.33 | 707.49 | 707.55 | 704.44 | 707.61 | 704.29 | 707.73 |
| MW-10 | 333 | 479 | 704.33 | 704.42 | 704.36 | 707.18 | 707.35 | 707.47 | 707.55 | 704.45 | 707.66 | 704.32 | 707.75 |
| MW-11 | 389 | 106 | 707.39 | 707.44 | 707.41 | 708.59 | 708.67 | 708.74 | 708.75 | 707.5 | 708.77 | 707.35 | 708.86 |
| MW-12 | 383 | 426 | 704.74 | 704.85 | 704.81 | 707.11 | 707.25 | 707.37 | 707.41 | 704.93 | 707.47 | 704.74 | 707.6 |
| MW-13 | 339 | 142 |   |   |   |   |   |   |   |   |   | 706.9 | 708.46 |
| MW-14 | 392 | 200 |   |   |   |   |   |   |   |   |   | 706.6 | 708.24 |
| MW-15 | 416 | 327 |   |   |   |   |   |   |   |   |   | 705.57 | 707.69 |
| MW-16 | 444 | 120 |   |   |   |   |   |   |   |   |   | 707.34 | 708.89 |
| Slope, north (ft/ft) |   |   | -0.007 | -0.007 | -0.007 | -0.0031 | -0.0029 | -0.0027 | -0.0026 | -0.007 | -0.0025 | -0.0071 | -0.0025 |
| Slope, east (ft/ft) |   |   | 0.0016 | 0.0017 | 0.0016 | 0.002 | 0.0021 | 0.0021 | 0.002 | 0.0016 | 0.0021 | 0.0018 | 0.0018 |
| Gradient |   |   | 0.0072 | 0.0072 | 0.0072 | 0.0037 | 0.0036 | 0.0034 | 0.0033 | 0.0072 | 0.0033 | 0.0073 | 0.003 |
| Flow direction (deg from grid north) |   |   | 346.759 | 346.59 | 346.836 | 327.206 | 323.575 | 322.514 | 322.243 | 346.758 | 320.162 | 345.748 | 323.895 |
| Velocity, mean K (ft/day) |   |   | 0.754 | 0.7545 | 0.7564 | 0.392 | 0.3779 | 0.3594 | 0.3509 | 0.7532 | 0.342 | 0.7698 | 0.3184 |
| Velocity, lowest K |   |   | 0.5274 | 0.5277 | 0.529 | 0.2742 | 0.2643 | 0.2514 | 0.2454 | 0.5268 | 0.2392 | 0.5384 | 0.2227 |
| Velocity, highest K |   |   | 1.0548 | 1.0555 | 1.0581 | 0.5484 | 0.5286 | 0.5028 | 0.4909 | 1.0537 | 0.4784 | 1.0769 | 0.4454 |
| For high-river rounds the plane averages two opposing flow directions near the bank and should not be used as a site velocity. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part B. Well pairs (gradient; positive = flow from first well to second) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Pair | Distance (ft) |   | Autumn 2017 | Autumn 2018 | Autumn 2019 | Spring 2020 | Spring 2021 | Spring 2022 | Spring 2023 | Spring 2024 | Spring 2025 | Autumn 2025 | Spring 2026 |
| MW-5 to MW-9 | 220.819 |   | 0.0069 | 0.0067 | 0.0068 | 0.0007 | 0.0005 | -0.0001 | -0.0001 | 0.0068 | -0.0002 | 0.0066 | -0.0006 |
| MW-5 to MW-4 | 87.0919 |   | 0.0072 | 0.0069 | 0.007 | 0.0031 | 0.0026 | 0.0024 | 0.0028 | 0.0068 | 0.0026 | 0.0063 | 0.002 |
| MW-4 to MW-9 | 133.843 |   | 0.0067 | 0.0066 | 0.0066 | -0.0009 | -0.001 | -0.0017 | -0.0019 | 0.0069 | -0.002 | 0.0068 | -0.0023 |
| MW-2 to MW-10 | 418.82 |   | 0.0074 | 0.0074 | 0.0074 | 0.0034 | 0.0032 | 0.003 | 0.0029 | 0.0074 | 0.0027 | 0.0074 | 0.0026 |
| MW-14 to MW-15 | 129.248 |   |   |   |   |   |   |   |   |   |   | 0.008 | 0.0043 |
| Part C. The 2023 calculation, October 2019 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Head, MW-6 (inside Holder No. 2) | 713.47 |   |   |   |   |   |   |   |   |   |   |   |   |
| Head, MW-9 | 704.35 |   |   |   |   |   |   |   |   |   |   |   |   |
| Distance (ft) | 299.174 |   |   |   |   |   |   |   |   |   |   |   |   |
| Gradient as calculated in 2023 | 0.0305 |   |   |   |   |   |   |   |   |   |   |   |   |
| Velocity as calculated in 2023 (ft/day) | 3.1961 |   |   |   |   |   |   |   |   |   |   |   |   |
| Velocity from MW-5 to MW-9, same day (ft/day) | 0.7122 |   |   |   |   |   |   |   |   |   |   |   |   |
| Overstatement factor | 4.4876 |   |   |   |   |   |   |   |   |   |   |   |   |
| Part D. Holder No. 2 compared with the water table around it |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   | Autumn 2017 | Autumn 2018 | Autumn 2019 | Spring 2020 | Spring 2021 | Spring 2022 | Spring 2023 | Spring 2024 | Spring 2025 | Autumn 2025 | Spring 2026 |
| Water table at MW-6 from the plane |   |   | 706.176 | 706.255 | 706.225 | 707.666 | 707.749 | 707.828 | 707.872 | 706.318 | 707.9 | 706.161 | 707.964 |
| Water held in Holder No. 2 (MW-6) |   |   | 713.48 | 713.51 | 713.47 | 713.7 | 713.69 | 713.61 | 713.56 | 713.46 | 713.54 | 713.34 | 713.65 |
| Difference (ft) |   |   | 7.3042 | 7.2548 | 7.2447 | 6.0341 | 5.9412 | 5.7822 | 5.6883 | 7.1422 | 5.6402 | 7.1793 | 5.6856 |

**Sheet: River\_stage**

| River stage, daily mean at the staff gauge |   |   |   |   |
|---|---|---|---|---|
| Gauge height from River\_Stage\_Daily.csv. Provisional after January 1, 2026. Elevation = gauge height + gauge zero in NAVD 88. |   |   |   |   |
| Date | Gauge height (ft) | River elevation (ft NAVD 88) | Statistic, full record | Value |
| 2017-09-01 | 6.89 | 703.92 | Days in record | 3172 |
| 2017-09-02 | 6.87 | 703.9 | Median elevation (ft NAVD 88) | 704.27 |
| 2017-09-03 | 6.84 | 703.87 | Maximum | 708.44 |
| 2017-09-04 | 6.84 | 703.87 | Minimum | 703.74 |
| 2017-09-05 | 6.85 | 703.88 | Share of days above 705 ft | 0.0794 |
| 2017-09-06 | 6.88 | 703.91 | Share of days above 707 ft | 0.0299 |
| 2017-09-07 | 6.88 | 703.91 | Share of days at or below 704.5 ft | 0.8017 |
| 2017-09-08 | 6.86 | 703.89 |   |   |
| 2017-09-09 | 6.85 | 703.88 |   |   |
| 2017-09-10 | 6.86 | 703.89 |   |   |
| 2017-09-11 | 6.9 | 703.93 |   |   |
| 2017-09-12 | 6.9 | 703.93 |   |   |
| 2017-09-13 | 6.87 | 703.9 |   |   |
| 2017-09-14 | 6.85 | 703.88 |   |   |
| 2017-09-15 | 6.89 | 703.92 |   |   |
| 2017-09-16 | 6.89 | 703.92 |   |   |
| 2017-09-17 | 6.85 | 703.88 |   |   |
| 2017-09-18 | 6.85 | 703.88 |   |   |
| 2017-09-19 | 6.83 | 703.86 |   |   |
| 2017-09-20 | 6.81 | 703.84 |   |   |
| 2017-09-21 | 6.81 | 703.84 |   |   |
| 2017-09-22 | 6.8 | 703.83 |   |   |
| 2017-09-23 | 6.81 | 703.84 |   |   |
| 2017-09-24 | 6.82 | 703.85 |   |   |
| 2017-09-25 | 6.81 | 703.84 |   |   |
| 2017-09-26 | 6.82 | 703.85 |   |   |
| 2017-09-27 | 6.84 | 703.87 |   |   |
| 2017-09-28 | 6.81 | 703.84 |   |   |
| 2017-09-29 | 6.81 | 703.84 |   |   |
| 2017-09-30 | 6.79 | 703.82 |   |   |
| 2017-10-01 | 6.79 | 703.82 |   |   |
| 2017-10-02 | 6.78 | 703.81 |   |   |
| 2017-10-03 | 6.8 | 703.83 |   |   |
| 2017-10-04 | 6.82 | 703.85 |   |   |
| 2017-10-05 | 6.84 | 703.87 |   |   |
| 2017-10-06 | 6.83 | 703.86 |   |   |
| 2017-10-07 | 6.85 | 703.88 |   |   |
| 2017-10-08 | 6.84 | 703.87 |   |   |
| 2017-10-09 | 6.84 | 703.87 |   |   |
| 2017-10-10 | 6.87 | 703.9 |   |   |
| 2017-10-11 | 6.86 | 703.89 |   |   |
| 2017-10-12 | 6.91 | 703.94 |   |   |
| 2017-10-13 | 6.95 | 703.98 |   |   |
| 2017-10-14 | 6.93 | 703.96 |   |   |
| 2017-10-15 | 6.96 | 703.99 |   |   |
| 2017-10-16 | 6.96 | 703.99 |   |   |
| 2017-10-17 | 6.98 | 704.01 |   |   |
| 2017-10-18 | 6.98 | 704.01 |   |   |
| 2017-10-19 | 6.93 | 703.96 |   |   |
| 2017-10-20 | 6.93 | 703.96 |   |   |
| 2017-10-21 | 6.92 | 703.95 |   |   |
| 2017-10-22 | 6.94 | 703.97 |   |   |
| 2017-10-23 | 6.91 | 703.94 |   |   |
| 2017-10-24 | 6.92 | 703.95 |   |   |
| 2017-10-25 | 6.9 | 703.93 |   |   |
| 2017-10-26 | 6.89 | 703.92 |   |   |
| 2017-10-27 | 6.86 | 703.89 |   |   |

… (3,115 more rows in the original file)

**Sheet: GW\_results**

| Groundwater results, all wells and rounds (µg/L) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Primary samples. "&lt;" = not detected at the reporting limit shown. Values are looked up from Lab\_EDD. Shaded = above the residential drinking water level. GSI comparison for the river wells is on River\_GSI. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Event | River | Benzene | Toluene | Ethylbenzene | Xylenes, total | Styrene | MTBE | Naphthalene | Acenaphthene | Fluorene | Phenanthrene | Fluoranthene | Pyrene | Benzo(a)anthracene |
| Lab name |   |   | Benzene | Toluene | Ethylbenzene | Xylenes, total | Styrene | Methyl tert-butyl ether (MTBE) | Naphthalene | Acenaphthene | Fluorene | Phenanthrene | Fluoranthene | Pyrene | Benzo(a)anthracene |
| Drinking water level |   |   | 5 | 790 | 74 | 280 | 100 | 40 | 520 | 1300 | 880 | 52 | 210 | 140 | 2.1 |
| MW-1 | Autumn 2017 | low | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-1 | Autumn 2018 | low | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-1 | Autumn 2019 | low | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-1 | Spring 2020 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-1 | Spring 2021 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-1 | Spring 2022 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-1 | Spring 2023 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-1 | Spring 2024 | low | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-1 | Spring 2025 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-1 | Autumn 2025 | low | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-1 | Spring 2026 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-2 | Autumn 2017 | low | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-2 | Autumn 2018 | low | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-2 | Autumn 2019 | low | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-2 | Spring 2020 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-2 | Spring 2021 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-2 | Spring 2022 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-2 | Spring 2023 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-2 | Spring 2024 | low | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-2 | Spring 2025 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-2 | Autumn 2025 | low | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-2 | Spring 2026 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-3 | Autumn 2017 | low | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | 1.01 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-3 | Autumn 2018 | low | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | 1.05 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-3 | Autumn 2019 | low | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | 1.15 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-3 | Spring 2020 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | 1.22 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-3 | Spring 2021 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | 1.06 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-3 | Spring 2022 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | 1 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-3 | Spring 2023 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | 1.11 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-3 | Spring 2024 | low | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | 0.989 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-3 | Spring 2025 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | 1.18 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-3 | Autumn 2025 | low | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | 1.13 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-3 | Spring 2026 | high | &lt;1 | &lt;1 | &lt;1 | &lt;3 | &lt;1 | &lt;1 | 1.14 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.1 |
| MW-4 | Autumn 2017 | low | 2390 | 405 | 602 | 870 | 143 | &lt;1 | 3770 | 113 | 32.7 | 26.6 | 3.98 | 3.63 | 0.204 |
| MW-4 | Autumn 2018 | low | 2330 | 457 | 659 | 947 | 150 | &lt;1 | 4130 | 129 | 35.5 | 27.3 | 4.39 | 3.81 | 0.211 |
| MW-4 | Autumn 2019 | low | 2310 | 436 | 642 | 919 | 153 | &lt;1 | 4080 | 124 | 34.2 | 28.2 | 4.25 | 3.56 | 0.218 |
| MW-4 | Spring 2020 | high | 2420 | 411 | 599 | 925 | 154 | &lt;1 | 3850 | 128 | 35.9 | 29.9 | 4.1 | 3.55 | 0.198 |
| MW-4 | Spring 2021 | high | 2430 | 436 | 685 | 939 | 151 | &lt;1 | 4180 | 123 | 36.1 | 28 | 3.93 | 3.76 | 0.197 |
| MW-4 | Spring 2022 | high | 2690 | 484 | 688 | 1030 | 160 | &lt;1 | 4530 | 138 | 39.5 | 30 | 4.42 | 4.11 | 0.219 |
| MW-4 | Spring 2023 | high | 2360 | 402 | 610 | 933 | 147 | &lt;1 | 4030 | 117 | 36 | 28.3 | 4.33 | 3.81 | 0.205 |
| MW-4 | Spring 2024 | low | 2780 | 464 | 682 | 1040 | 175 | &lt;1 | 4350 | 132 | 39.1 | 31 | 4.62 | 4.02 | 0.216 |
| MW-4 | Spring 2025 | high | 2440 | 428 | 630 | 940 | 150 | &lt;1 | 4010 | 128 | 35.2 | 26.6 | 4.29 | 3.77 | 0.201 |
| MW-4 | Autumn 2025 | low | 2510 | 413 | 666 | 957 | 157 | &lt;1 | 4130 | 128 | 37.5 | 29.5 | 4.5 | 3.92 | 0.222 |
| MW-4 | Spring 2026 | high | 2210 | 391 | 578 | 956 | 142 | &lt;1 | 3780 | 111 | 30.4 | 24.7 | 3.95 | 3.51 | 0.196 |
| MW-5 | Autumn 2017 | low | 3020 | 1230 | 1070 | 2030 | 450 | &lt;1 | 9540 | 242 | 90.5 | 88 | 14.2 | 10.8 | 1.54 |
| MW-5 | Autumn 2018 | low | 2960 | 1110 | 999 | 1820 | 405 | &lt;1 | 8700 | 228 | 79.7 | 82.4 | 12.4 | 9.27 | 1.45 |
| MW-5 | Autumn 2019 | low | 3230 | 1250 | 1130 | 1950 | 461 | &lt;1 | 8760 | 251 | 91 | 89 | 13.2 | 10.9 | 1.56 |
| MW-5 | Spring 2020 | high | 3230 | 1240 | 1050 | 1980 | 431 | &lt;1 | 9530 | 255 | 89.5 | 81.9 | 13.3 | 10 | 1.55 |
| MW-5 | Spring 2021 | high | 3040 | 1220 | 1160 | 2060 | 446 | &lt;1 | 8850 | 267 | 87.9 | 87.4 | 14.1 | 10.9 | 1.59 |
| MW-5 | Spring 2022 | high | 3100 | 1290 | 1290 | 2100 | 490 | &lt;1 | 9780 | 263 | 92.8 | 97 | 14.6 | 12.4 | 1.61 |
| MW-5 | Spring 2023 | high | 3600 | 1420 | 1250 | 2100 | 488 | &lt;1 | 10300 | 267 | 96 | 90.3 | 15.8 | 12.2 | 1.72 |
| MW-5 | Spring 2024 | low | 3210 | 1300 | 1200 | 2110 | 476 | &lt;1 | 9800 | 268 | 101 | 92.3 | 14.8 | 11.2 | 1.69 |
| MW-5 | Spring 2025 | high | 3480 | 1370 | 1320 | 2210 | 531 | &lt;1 | 10300 | 277 | 102 | 94.5 | 16 | 12.3 | 1.71 |
| MW-5 | Autumn 2025 | low | 3350 | 1370 | 1230 | 2210 | 469 | &lt;1 | 11000 | 260 | 96 | 92 | 14.7 | 11.9 | 1.66 |
| MW-5 | Spring 2026 | high | 3250 | 1140 | 1010 | 1810 | 407 | &lt;1 | 8800 | 222 | 80.4 | 82.6 | 13.2 | 9.83 | 1.41 |

… (86 more rows and more columns in the original file)

**Sheet: River\_GSI**

| River wells compared with GSI levels (µg/L) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Shaded = above the GSI level. Ratios are result divided by GSI level. Low-river rounds: Oct 2017, 2018, 2019, Apr 2024, Oct 2025. High-river rounds: the rest. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Analyte | GSI level | Autumn 2017 | Autumn 2018 | Autumn 2019 | Spring 2020 | Spring 2021 | Spring 2022 | Spring 2023 | Spring 2024 | Spring 2025 | Autumn 2025 | Spring 2026 | Ratio, Oct 2025 (river low) | Ratio, Apr 2026 (river high) |
|   | River elevation (ft) |   | 704.01 | 704.09 | 704.05 | 707.65 | 707.87 | 708.05 | 708.13 | 704.15 | 708.24 | 703.98 | 708.38 |   |   |
| MW-8 | Benzene | 200 | 85.9 | 90.3 | 90.7 | 11.9 | 7.43 | 6.48 | 5.04 | 86 | 4.88 | 86.8 | 3.6 | 0.434 | 0.018 |
| MW-8 | Toluene | 270 | 6.25 | 6.56 | 5.99 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | 5.63 | &lt;1 | 6.41 | &lt;1 | 0.0237 | ND |
| MW-8 | Ethylbenzene | 18 | 11.3 | 11.7 | 10.7 | 1.52 | &lt;1 | &lt;1 | &lt;1 | 11.1 | &lt;1 | 11.6 | &lt;1 | 0.6444 | ND |
| MW-8 | Xylenes, total | 41 | 18.1 | 18.2 | 16.8 | &lt;3 | &lt;3 | &lt;3 | &lt;3 | 15.7 | &lt;3 | 16.4 | &lt;3 | 0.4 | ND |
| MW-8 | Styrene | 80 | 2.19 | 1.97 | 2.07 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | 2.06 | &lt;1 | 1.98 | &lt;1 | 0.0248 | ND |
| MW-8 | Methyl tert-butyl ether (MTBE) | 7100 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | ND | ND |
| MW-8 | Naphthalene | 11 | 62.6 | 61.9 | 59.8 | 3.53 | 2.21 | 2.07 | 1.56 | 55 | 1.55 | 60.9 | 0.808 | 5.5364 | 0.0735 |
| MW-8 | Acenaphthene | 38 | 14.2 | 14.7 | 13.7 | 0.888 | 0.525 | &lt;0.5 | &lt;0.5 | 13.8 | &lt;0.5 | 13.5 | &lt;0.5 | 0.3553 | ND |
| MW-8 | Fluorene | 12 | 3.23 | 3.26 | 3.32 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | 3 | &lt;0.5 | 3.16 | &lt;0.5 | 0.2633 | ND |
| MW-8 | Phenanthrene | 2 | 1.62 | 1.64 | 1.46 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | 1.48 | &lt;0.5 | 1.48 | &lt;0.5 | 0.74 | ND |
| MW-8 | Fluoranthene | 1.6 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | ND | ND |
| MW-8 | Cyanide, total | 5.2 | 946 | 907 | 875 | 127 | 75 | 59.1 | 54.6 | 846 | 49.8 | 905 | 35.8 | 174.038 | 6.8846 |
| MW-8 | Cyanide, available | 5.2 |   |   |   |   |   |   |   |   |   | 8.9 | &lt;2 | 1.7115 | ND |
| MW-9 | Benzene | 200 | 610 | 655 | 640 | 52 | 40 | 33 | 27 | 705 | 24 | 685 | 22 | 3.425 | 0.11 |
| MW-9 | Toluene | 270 | 40.2 | 40 | 50.9 | 4.16 | 2.82 | 2.4 | 2.08 | 46 | 1.62 | 49.1 | 1.26 | 0.1819 | 0.0047 |
| MW-9 | Ethylbenzene | 18 | 183 | 187 | 229 | 16.3 | 12.8 | 10.3 | 8.32 | 222 | 7.07 | 222 | 5.34 | 12.3333 | 0.2967 |
| MW-9 | Xylenes, total | 41 | 227 | 239 | 278 | 23.8 | 16 | 13.7 | 11.8 | 254 | 9.09 | 258 | 7.37 | 6.2927 | 0.1798 |
| MW-9 | Styrene | 80 | 18.8 | 19.3 | 25.8 | 1.95 | 1.28 | 1.11 | &lt;1 | 22.1 | &lt;1 | 24.4 | &lt;1 | 0.305 | ND |
| MW-9 | Methyl tert-butyl ether (MTBE) | 7100 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | ND | ND |
| MW-9 | Naphthalene | 11 | 1180 | 1260 | 1210 | 62 | 31 | 21 | 14 | 1290 | 12 | 1250 | 9.7 | 113.636 | 0.8818 |
| MW-9 | Acenaphthene | 38 | 54.7 | 53.2 | 66.9 | 2.49 | 1.68 | 1.45 | 1.2 | 63.6 | 0.906 | 66.5 | &lt;0.5 | 1.75 | ND |
| MW-9 | Fluorene | 12 | 14.7 | 15.4 | 20.2 | 0.672 | 0.501 | &lt;0.5 | &lt;0.5 | 17.7 | &lt;0.5 | 20.1 | &lt;0.5 | 1.675 | ND |
| MW-9 | Phenanthrene | 2 | 12 | 12.8 | 14.5 | 0.553 | &lt;0.5 | &lt;0.5 | &lt;0.5 | 14.5 | &lt;0.5 | 15.1 | &lt;0.5 | 7.55 | ND |
| MW-9 | Fluoranthene | 1.6 | 1.71 | 1.64 | 1.99 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | 1.88 | &lt;0.5 | 1.97 | &lt;0.5 | 1.2312 | ND |
| MW-9 | Cyanide, total | 5.2 | 549 | 543 | 660 | 49.7 | 36.4 | 30.1 | 26.6 | 586 | 20 | 645 | 14.8 | 124.038 | 2.8462 |
| MW-9 | Cyanide, available | 5.2 |   |   |   |   |   |   |   |   |   | 4.1 | &lt;2 | 0.7885 | ND |
| MW-10 | Benzene | 200 | 241 | 257 | 235 | 25.3 | 18.5 | 14.1 | 13.6 | 240 | 10 | 229 | 8.96 | 1.145 | 0.0448 |
| MW-10 | Toluene | 270 | 12.4 | 11.7 | 12 | 1.21 | &lt;1 | &lt;1 | &lt;1 | 12.2 | &lt;1 | 11.3 | &lt;1 | 0.0419 | ND |
| MW-10 | Ethylbenzene | 18 | 67.2 | 67.2 | 62.1 | 6.88 | 5.12 | 3.95 | 3.37 | 64.3 | 3.04 | 60.5 | 2.29 | 3.3611 | 0.1272 |
| MW-10 | Xylenes, total | 41 | 86 | 83 | 84.3 | 8.72 | 6.97 | 4.57 | 4.23 | 81.6 | 3.95 | 79 | 3.16 | 1.9268 | 0.0771 |
| MW-10 | Styrene | 80 | 6.51 | 6.51 | 6.09 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | 6.22 | &lt;1 | 5.86 | &lt;1 | 0.0732 | ND |
| MW-10 | Methyl tert-butyl ether (MTBE) | 7100 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | &lt;1 | ND | ND |
| MW-10 | Naphthalene | 11 | 312 | 341 | 300 | 14.3 | 10.4 | 8.01 | 8.01 | 307 | 6.4 | 309 | 3.45 | 28.0909 | 0.3136 |
| MW-10 | Acenaphthene | 38 | 29.6 | 31.2 | 28.4 | 1.36 | 0.974 | 0.734 | 0.667 | 27.7 | 0.615 | 29.3 | &lt;0.5 | 0.7711 | ND |
| MW-10 | Fluorene | 12 | 7.82 | 8.28 | 7.63 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | 8.13 | &lt;0.5 | 7.75 | &lt;0.5 | 0.6458 | ND |
| MW-10 | Phenanthrene | 2 | 4.4 | 4.58 | 4.31 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | 4.24 | &lt;0.5 | 4.34 | &lt;0.5 | 2.17 | ND |
| MW-10 | Fluoranthene | 1.6 | 0.847 | 0.788 | 0.782 | &lt;0.5 | &lt;0.5 | &lt;0.5 | &lt;0.5 | 0.785 | &lt;0.5 | 0.718 | &lt;0.5 | 0.4487 | ND |
| MW-10 | Cyanide, total | 5.2 | 204 | 204 | 186 | 20.3 | 15.7 | 11.2 | 10.3 | 198 | 8.99 | 200 | 7.67 | 38.4615 | 1.475 |
| MW-10 | Cyanide, available | 5.2 |   |   |   |   |   |   |   |   |   | &lt;2 | &lt;2 | ND | ND |

… (more columns in the original file)

**Sheet: River\_dilution**

| River wells: how much of each high-river sample was site groundwater |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Two-part mixing on specific conductance (SC). Site share = (SC well - SC river) / (SC well, average of low-river rounds - SC river). |   |   |   |   |   |   |   |   |   |   |   |   |
| Expected benzene = site share x average low-river benzene. If the plume were attenuating, measured benzene would be well below the expected value. It is not. |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Event | SC, well | SC, well, low-river average | SC, river | Site share | Benzene, low-river average | Benzene expected | Benzene measured | Measured / expected | Naphthalene, low-river average | Naphthalene measured | Naphthalene measured / low-river average |
| MW-8 | Spring 2020 | 737 | 1844 | 588 | 0.1186 | 87.94 | 10.4324 | 11.9 | 1.1407 | 60.04 | 3.53 | 0.0588 |
| MW-8 | Spring 2021 | 724 | 1844 | 612 | 0.0909 | 87.94 | 7.9945 | 7.43 | 0.9294 | 60.04 | 2.21 | 0.0368 |
| MW-8 | Spring 2022 | 697 | 1844 | 605 | 0.0743 | 87.94 | 6.5298 | 6.48 | 0.9924 | 60.04 | 2.07 | 0.0345 |
| MW-8 | Spring 2023 | 695 | 1844 | 619 | 0.062 | 87.94 | 5.4559 | 5.04 | 0.9238 | 60.04 | 1.56 | 0.026 |
| MW-8 | Spring 2025 | 666 | 1844 | 601 | 0.0523 | 87.94 | 4.5986 | 4.88 | 1.0612 | 60.04 | 1.55 | 0.0258 |
| MW-8 | Spring 2026 | 680 | 1844 | 628 | 0.0428 | 87.94 | 3.7606 | 3.6 | 0.9573 | 60.04 | 0.808 | 0.0135 |
| MW-9 | Spring 2020 | 688 | 1831 | 588 | 0.0805 | 659 | 53.0169 | 52 | 0.9808 | 1238 | 62 | 0.0501 |
| MW-9 | Spring 2021 | 688 | 1831 | 612 | 0.0623 | 659 | 41.0861 | 40 | 0.9736 | 1238 | 31 | 0.025 |
| MW-9 | Spring 2022 | 662 | 1831 | 605 | 0.0465 | 659 | 30.6387 | 33 | 1.0771 | 1238 | 21 | 0.017 |
| MW-9 | Spring 2023 | 669 | 1831 | 619 | 0.0413 | 659 | 27.1865 | 27 | 0.9931 | 1238 | 14 | 0.0113 |
| MW-9 | Spring 2025 | 643 | 1831 | 601 | 0.0341 | 659 | 22.5024 | 24 | 1.0666 | 1238 | 12 | 0.0097 |
| MW-9 | Spring 2026 | 664 | 1831 | 628 | 0.0299 | 659 | 19.7207 | 22 | 1.1156 | 1238 | 9.7 | 0.0078 |
| MW-10 | Spring 2020 | 714 | 1832.2 | 588 | 0.1013 | 240.4 | 24.3453 | 25.3 | 1.0392 | 313.8 | 14.3 | 0.0456 |
| MW-10 | Spring 2021 | 706 | 1832.2 | 612 | 0.077 | 240.4 | 18.5196 | 18.5 | 0.9989 | 313.8 | 10.4 | 0.0331 |
| MW-10 | Spring 2022 | 682 | 1832.2 | 605 | 0.0627 | 240.4 | 15.0838 | 14.1 | 0.9348 | 313.8 | 8.01 | 0.0255 |
| MW-10 | Spring 2023 | 682 | 1832.2 | 619 | 0.0519 | 240.4 | 12.4837 | 13.6 | 1.0894 | 313.8 | 8.01 | 0.0255 |
| MW-10 | Spring 2025 | 653 | 1832.2 | 601 | 0.0422 | 240.4 | 10.1533 | 10 | 0.9849 | 313.8 | 6.4 | 0.0204 |
| MW-10 | Spring 2026 | 676 | 1832.2 | 628 | 0.0399 | 240.4 | 9.5825 | 8.96 | 0.935 | 313.8 | 3.45 | 0.011 |
| Average |   |   |   |   | 0.0617 |   |   |   | 1.0108 |   |   | 0.0265 |
| Naphthalene falls further than dilution alone predicts. Sorption to, or aerobic breakdown in, river-flushed bank sediment could explain the extra loss. It does not persist: every low-river round returns to about the same value. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: River\_trend**

| Mann-Kendall trend test, with rounds separated by river condition |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each "c" column counts later-minus-earlier signs; S is their sum. Exact two-sided p from the table at the foot (no-tie distribution). The 2023 test mixed three low-river rounds with four high-river rounds. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2023 test: 7 rounds: Autumn 2017, Autumn 2018, Autumn 2019, Spring 2020, Spring 2021, Spring 2022, Spring 2023 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Analyte |   | x1 | x2 | x3 | x4 | x5 | x6 | x7 | c2 | c3 | c4 | c5 | c6 | c7 |
| MW-8 | Benzene |   | 85.9 | 90.3 | 90.7 | 11.9 | 7.43 | 6.48 | 5.04 | 1 | 2 | -3 | -4 | -5 | -6 |
| MW-8 | Naphthalene |   | 62.6 | 61.9 | 59.8 | 3.53 | 2.21 | 2.07 | 1.56 | -1 | -2 | -3 | -4 | -5 | -6 |
| MW-9 | Benzene |   | 610 | 655 | 640 | 52 | 40 | 33 | 27 | 1 | 0 | -3 | -4 | -5 | -6 |
| MW-9 | Naphthalene |   | 1180 | 1260 | 1210 | 62 | 31 | 21 | 14 | 1 | 0 | -3 | -4 | -5 | -6 |
| MW-10 | Benzene |   | 241 | 257 | 235 | 25.3 | 18.5 | 14.1 | 13.6 | 1 | -2 | -3 | -4 | -5 | -6 |
| MW-10 | Naphthalene |   | 312 | 341 | 300 | 14.3 | 10.4 | 8.01 | 8.01 | 1 | -2 | -3 | -4 | -5 | -5 |
| Low-river rounds: Autumn 2017, Autumn 2018, Autumn 2019, Spring 2024, Autumn 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Analyte |   | x1 | x2 | x3 | x4 | x5 |   |   | c2 | c3 | c4 | c5 |   |   |
| MW-8 | Benzene |   | 85.9 | 90.3 | 90.7 | 86 | 86.8 |   |   | 1 | 2 | -1 | 0 |   |   |
| MW-8 | Naphthalene |   | 62.6 | 61.9 | 59.8 | 55 | 60.9 |   |   | -1 | -2 | -3 | 0 |   |   |
| MW-9 | Benzene |   | 610 | 655 | 640 | 705 | 685 |   |   | 1 | 0 | 3 | 2 |   |   |
| MW-9 | Naphthalene |   | 1180 | 1260 | 1210 | 1290 | 1250 |   |   | 1 | 0 | 3 | 0 |   |   |
| MW-10 | Benzene |   | 241 | 257 | 235 | 240 | 229 |   |   | 1 | -2 | -1 | -4 |   |   |
| MW-10 | Naphthalene |   | 312 | 341 | 300 | 307 | 309 |   |   | 1 | -2 | -1 | 0 |   |   |
| High-river rounds: Spring 2020, Spring 2021, Spring 2022, Spring 2023, Spring 2025, Spring 2026 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Analyte |   | x1 | x2 | x3 | x4 | x5 | x6 |   | c2 | c3 | c4 | c5 | c6 |   |
| MW-8 | Benzene |   | 11.9 | 7.43 | 6.48 | 5.04 | 4.88 | 3.6 |   | -1 | -2 | -3 | -4 | -5 |   |
| MW-8 | Naphthalene |   | 3.53 | 2.21 | 2.07 | 1.56 | 1.55 | 0.808 |   | -1 | -2 | -3 | -4 | -5 |   |
| MW-9 | Benzene |   | 52 | 40 | 33 | 27 | 24 | 22 |   | -1 | -2 | -3 | -4 | -5 |   |
| MW-9 | Naphthalene |   | 62 | 31 | 21 | 14 | 12 | 9.7 |   | -1 | -2 | -3 | -4 | -5 |   |
| MW-10 | Benzene |   | 25.3 | 18.5 | 14.1 | 13.6 | 10 | 8.96 |   | -1 | -2 | -3 | -4 | -5 |   |
| MW-10 | Naphthalene |   | 14.3 | 10.4 | 8.01 | 8.01 | 6.4 | 3.45 |   | -1 | -2 | -2 | -4 | -5 |   |
| The high-river decline tracks rising river stage at sampling (707.65 ft in 2020 to 708.38 ft in 2026) and a falling site share in the samples (River\_dilution). It is not a plume trend. MW-10 naphthalene has one tie (8.01 twice), which moves S by 1. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Exact two-sided p for \|S\|, no ties (value at or just below \|S\|) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| \|S\| | n = 5 | n = 6 | n = 7 |   |   |   |   |   |   |   |   |   |   |   |   |
| 0 | 1 | 1 | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 1 | 1 | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 | 0.8167 | 1 | 1 |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 | 0.8167 | 0.7194 | 0.7726 |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 | 0.4833 | 0.7194 | 0.7726 |   |   |   |   |   |   |   |   |   |   |   |   |
| 5 | 0.4833 | 0.4694 | 0.5619 |   |   |   |   |   |   |   |   |   |   |   |   |
| 6 | 0.2333 | 0.4694 | 0.5619 |   |   |   |   |   |   |   |   |   |   |   |   |
| 7 | 0.2333 | 0.2722 | 0.3814 |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 | 0.0833 | 0.2722 | 0.3814 |   |   |   |   |   |   |   |   |   |   |   |   |
| 9 | 0.0833 | 0.1361 | 0.2389 |   |   |   |   |   |   |   |   |   |   |   |   |
| 10 | 0.0167 | 0.1361 | 0.2389 |   |   |   |   |   |   |   |   |   |   |   |   |
| 11 | 0.0167 | 0.0556 | 0.1361 |   |   |   |   |   |   |   |   |   |   |   |   |
| 12 | 0.0167 | 0.0556 | 0.1361 |   |   |   |   |   |   |   |   |   |   |   |   |
| 13 | 0.0167 | 0.0167 | 0.0691 |   |   |   |   |   |   |   |   |   |   |   |   |
| 14 | 0.0167 | 0.0167 | 0.0691 |   |   |   |   |   |   |   |   |   |   |   |   |
| 15 | 0.0167 | 0.0028 | 0.0302 |   |   |   |   |   |   |   |   |   |   |   |   |
| 16 | 0.0167 | 0.0028 | 0.0302 |   |   |   |   |   |   |   |   |   |   |   |   |
| 17 | 0.0167 | 0.0028 | 0.0107 |   |   |   |   |   |   |   |   |   |   |   |   |
| 18 | 0.0167 | 0.0028 | 0.0107 |   |   |   |   |   |   |   |   |   |   |   |   |
| 19 | 0.0167 | 0.0028 | 0.0028 |   |   |   |   |   |   |   |   |   |   |   |   |
| 20 | 0.0167 | 0.0028 | 0.0028 |   |   |   |   |   |   |   |   |   |   |   |   |
| 21 | 0.0167 | 0.0028 | 0.0004 |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

… (11 more sheets in the original file: Field\_params, Source\_ID, Cobb\_418, Cyanide, Soil, Volumes, Duplicates, Check\_2023, C1\_to\_C8, Record\_notes, Lab\_EDD)

## Harrow\_Street\_Supplemental\_Investigation\_Report.docx

[Open the file](output/Harrow_Street_Supplemental_Investigation_Report.docx) · Word document, 2.1 MB

**Supplemental Investigation and Recommendations Report**

Harrow Street Former Manufactured Gas Plant

1120 Harrow Street, Flint, Michigan

Genesee & Thumb Gas Company

Environmental Remediation

May 22, 2026

Replaces Sections 3 to 6 of the Remedial Investigation Report by Branson & Thayer Environmental, Inc., August 18, 2023 (Project 17-0432). Draws on the project record from September 2017 through April 2026.

Companion file: Harrow_Street_Data_and_Calculations.xlsx

Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Reviewed by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_

#### Executive summary

**Decision due June 1: do not put Alternative 3 in the 2027 capital program.** The \$2.9 million would dig out Holder No. 2, a buried tank that still largely holds its contents. It would leave in place the tar that is reaching the neighbors and the river. The 2023 case for it no longer stands.

**Act now at 418 Cobb Street, before the capital decision.** The building next door is a child-care center with 46 children enrolled. Gas plant tar lies 52 feet south of it. In spring the water table rises to its basement floor. A basement sump has run almost constantly since mid-March and empties to the alley drain. Groundwater on that lot holds benzene at 59 times, and naphthalene at 66 times, the levels set to protect indoor air. The director reports a mothball smell in the basement that is worse every spring; naphthalene smells like mothballs. No one has tested the air or the sump water, so we do not know whether children are exposed. We should find out this month.

**What changed since 2023**

- **The tar has left the property.** It runs along the top of the clay for 275 feet, from the old tar well to the 418 Cobb Street lot. We have not found where it ends.

- **The river is not recovering.** The 2023 decline appeared when sampling moved to spring, when high river water floods the ground at the wells. At low river in October 2025, naphthalene was 114 times the river protection level, about the same as in 2017.

- **Waiting for natural cleanup, which is half of Alternative 3, will not work.** No alternative costed in 2023 covers off-property tar. The final remedy will probably cost more than \$2.9 million; we cannot yet say how much.

**What we ask you to approve instead**

| **When**                | **Action**                                                                                                         |
|-------------------------|--------------------------------------------------------------------------------------------------------------------|
| **By May 22**           | Tell the center's director what we know. Ask that basement rooms stay empty until air results are in, at our cost. |
| **By May 29**           | Test indoor air and sump water. Send contamination notices to EGLE, the City and the affected owners.              |
| **June 1**              | Decline Alternative 3 for 2027. Authorize the 2026 work below; staff will bring quotes, as none are in hand.       |
| **By June 12**          | Seal and vent the sump, and treat its water before it reaches the alley drain.                                     |
| **July to October**     | Find the limits of the tar. Check the holder tank. Sample the river wells at low river.                            |
| **By January 29, 2027** | Deliver a new remedy comparison with costs, in time for a 2028 capital request.                                    |

#### Contents

[**Executive summary 2**](#executive-summary)

[**1 Purpose and record used 4**](#purpose-and-record-used)

[**2 Geology 5**](#geology)

[**3 Groundwater flow 6**](#groundwater-flow)

> [3.1 There is no mound at Holder No. 2 6](#there-is-no-mound-at-holder-no.-2)
>
> [3.2 Flow at low and high river 7](#flow-at-low-and-high-river)

[**4 Nature and extent of contamination 9**](#nature-and-extent-of-contamination)

> [4.1 Coal tar 9](#coal-tar)
>
> [4.2 Soil 11](#soil)
>
> [4.3 Dissolved contamination and its sources 11](#dissolved-contamination-and-its-sources)

[**5 Conditions at the river 13**](#conditions-at-the-river)

> [5.1 Comparison with GSI levels 13](#comparison-with-gsi-levels)
>
> [5.2 The plume is not attenuating 13](#the-plume-is-not-attenuating)
>
> [5.3 Cyanide 16](#cyanide)
>
> [5.4 Gaps at the river 16](#gaps-at-the-river)

[**6 Conditions at neighboring properties and occupied buildings 16**](#conditions-at-neighboring-properties-and-occupied-buildings)

> [6.1 418 Cobb Street child-care center 16](#cobb-street-child-care-center)
>
> [6.2 Tannery Alley, the former Halvorsen parcel and the parcel to the north 17](#tannery-alley-the-former-halvorsen-parcel-and-the-parcel-to-the-north)
>
> [6.3 The company's service garage 18](#the-companys-service-garage)

[**7 Status of the 2023 conclusions 18**](#status-of-the-2023-conclusions)

[**8 Remedy evaluation and recommendation 19**](#remedy-evaluation-and-recommendation)

> [8.1 Recommendation on Alternative 3 19](#recommendation-on-alternative-3)
>
> [8.2 The other alternatives 19](#the-other-alternatives)

[**9 Actions, in order 20**](#actions-in-order)

[**10 Questions the record does not settle 21**](#questions-the-record-does-not-settle)

[**Appendix A Data tables 22**](#appendix-a-data-tables)

[**Appendix B Data quality and points of disagreement in the record 23**](#appendix-b-data-quality-and-points-of-disagreement-in-the-record)

#### 1 Purpose and record used

This report presents the results of the 2025-26 supplemental investigation and reinterprets the full record for the site. It replaces Sections 3 to 6 of the 2023 report: geology and hydrogeology (now Sections 2 and 3), nature and extent (Sections 4 to 6), conclusions (Section 7) and alternatives (Sections 8 and 9). The site history and 2017 field program in Sections 1 and 2 of the 2023 report still apply.

The record comprises 32 borings, 16 monitoring wells, one temporary well, 11 groundwater rounds between October 2017 and April 2026, a daily river stage record, and two surveys. The new work was 14 borings (SB‑19 to SB‑32), four wells (MW‑13 to MW‑16), groundwater rounds in October 2025 and April 2026, and a new survey.

**Elevations.** All elevations in this report are in feet, NAVD 88. The 2017 logs and the 2023 report used NGVD 29, as does the river gauge plate. We converted them by subtracting 0.47 foot, the shift measured by the surveyor in November 2025. The surveyor also found that none of the 12 original well casings had moved. Locations are on the site grid, in feet from the southwest property corner (E = east, N = north).

**Action levels** are those agreed with EGLE in work plan HS-WP-04, Table 4, revised January 2025. GSI means the level for groundwater entering surface water. It applies at the river wells MW‑8, MW‑9 and MW‑10.

(picture: Site plan on the site grid showing borings, wells, former gas plant structures, 418 Cobb Street, the Flint River and the section lines.)

Figure 1. Site plan, borings, wells and section lines. Holder No. 2 is drawn where plan HS‑101 shows it; see Section 8 on its position.

#### 2 Geology

Four layers were found across the site, from the surface down:

- **Fill**, 2 to 6 feet thick: sand with brick, ash and cinders.

- **Alluvial sand**, fine to medium.

- **Sand and gravel**, 1.6 to 3.2 feet thick, at the base of the alluvium. It is the most permeable path and the layer in which tar is found.

- **Glacial till**, hard gray silty clay. Its top lies 12 to 19 feet below ground.

The shape of the till surface controls where tar goes, because tar is denser than water and drains along it. The surface is highest in the southwest (702.8 feet) and has a ridge running through MW‑4 and SB‑22 (701.3 to 701.9 feet) between the tar well and the river. East of the tar well it falls into a trough that leads east-southeast under Tannery Alley, reaching 694.7 feet at SB‑31, the lowest point found (Figure 2). Along the trough the till drops 4.7 feet in 275 feet, a slope of 1.7 percent.

Depth alone hides this slope. The base of the tar is 17 to 19 feet down at every boring in the trough, but the ground surface also falls to the east.

**The till as a lower barrier.** B‑9 was cased and drilled 12 feet into the till beside the tar well, with no odor, staining or PID response at any foot. The four 2025-26 borings that found tar on the till in the trough (SB‑21, SB‑25, SB‑28, SB‑31) each went 2 feet into it, and their PID readings in the till were 0.0. The till appears to be stopping tar from moving down. This rests on field observation: no till sample was sent to the laboratory, and no boring has reached till beneath Holder No. 2.

(picture: Map of the till surface with a trough running from the tar well east-southeast to SB-31 on the 418 Cobb Street lot, with tar observations in the trough.)

Figure 2. Top of till and observations of tar. Numbers are till elevations in feet NAVD 88. Contours are interpolated. The shaded band joins the borings where tar was seen on the till; its width is inferred, not measured. Holder No. 2 tar (B‑10) is inside the tank.

#### 3 Groundwater flow

##### 3.1 There is no mound at Holder No. 2

The 2023 report drew radial flow from a mound at MW‑6. MW‑6 does not measure the water table. It stands inside Holder No. 2, a brick and concrete tank, in rubble and water above a floor where the auger met refusal. The evidence that the tank still holds its own water is:

- The level in MW‑6 is 6 to 7 feet above the water table around it, and moved by only 0.4 foot from 2017 to 2026 (713.3 to 713.7 feet). MW‑9 moved by 3.4 feet in the same rounds.

- The water is chemically different: chloride is 84 to 104 mg/L, against 221 to 288 mg/L at MW‑4 and MW‑5.

- MW‑6 recovers slowly after purging, while the aquifer wells have conductivities of 22 to 44 feet per day.

The 2023 velocity of 3.2 feet per day came from a gradient drawn from MW‑6, through the tank wall, to MW‑9 (Figure 3). On the same day the gradient from MW‑5 to MW‑9, both in the aquifer, gives 0.7 foot per day. The 2023 figure was too high by a factor of 4.5.

(picture: Cross-section from Holder No. 2 through MW-5, MW-4 and MW-9 to the river, with low-river and high-river water tables and perched water inside the holder.)

Figure 3. Section B-B', Holder No. 2 to the river. The dotted line shows how the 2023 gradient was drawn.

##### 3.2 Flow at low and high river

**At low river**, groundwater flows north-northwest to the river (Figure 4). The gradient is 0.007 in all five low-river rounds. With the 2023 slug test mean of 31 feet per day and the assumed porosity of 0.30, the velocity is about 0.75 foot per day (0.5 to 1.1 across the range of slug tests). This is the usual condition: the river was below 705 feet on 92 percent of days since September 2017.

(picture: Water table contour map for October 2025 showing flow north-northwest to the river.)

Figure 4. Water table, October 14, 2025 (river low), feet NAVD 88. Red arrows show flow direction.

**At high river**, the flow near the bank reverses (Figure 5). In April 2026 the river stood at 708.38 feet, 0.65 foot above MW‑9, and the water table sloped from the river toward the site. River water moved into the bank. Six of the eleven sampling rounds were taken in this condition, all in spring, although the river was above 707 feet on only 3 percent of days.

Table 1. Groundwater and river elevations at low and high river (feet NAVD 88)

| **Round**        | **MW-2 (upgradient)** | **MW-14** | **MW-5** | **MW-4** | **MW-9 (river)** | **River** | **Flow at the bank** |
|------------------|-----------------------|-----------|----------|----------|------------------|-----------|----------------------|
| **Oct 14, 2025** | 707.40                | 706.60    | 705.75   | 705.20   | 704.29           | 703.98    | To the river         |
| **Apr 14, 2026** | 708.84                | 708.24    | 707.59   | 707.42   | 707.73           | 708.38    | From the river       |

*All wells and rounds: workbook sheet Water_levels, and Appendix A.*

(picture: Water table contour map for April 2026 showing flow from the river into the bank.)

Figure 5. Water table, April 14, 2026 (river high), feet NAVD 88. River water enters the bank while groundwater still arrives from the south.

#### 4 Nature and extent of contamination

##### 4.1 Coal tar

Tar was found in two settings, and they behave differently.

**Inside Holder No. 2.** B‑10 found 2.6 feet of tar and sludge on the tank floor. This is one boring in an 80-foot tank. SB‑19, about 15 feet outside the drawn wall, found only a trace of tar droplets on the till, so some tar may have escaped in the past. The till at SB‑19 is higher than at the tar well, which points to the holder as the more likely source, but the record does not settle this.

**On the till, from the tar well to SB‑31.** Every boring in the trough that reached the till found tar in the bottom 0.6 to 1.6 feet of the sand and gravel (Table 2, Figure 6). It crosses the property line near MW‑14 and is thickest at SB‑31, the farthest boring, 62 feet past the line on the 418 Cobb Street lot. **The eastern limit has not been found.** Nor do we know whether tar lies beneath the building: no boring has been drilled between SB‑31 and its south wall, 52 feet to the north.

Table 2. Tar on the till outside Holder No. 2, west to east

| **Boring** | **Location** | **Ground (ft)** | **Tar depth (ft)** | **Thickness (ft)** | **Top of till (ft)** | **Description in log** |
|------------|--------------|-----------------|--------------------|--------------------|----------------------|------------------------|
| **SB‑19**  | E 166, N 238 | 718.0           | 17.5 - 17.8        | 0.3                | 700.2                | Tar blebs              |
| **B‑5**    | E 200, N 258 | 717.6           | 17.4 - 18.2        | 0.8                | 699.4                | Tar-saturated          |
| **B‑6**    | E 232, N 246 | 717.6           | 18.3 - 19.1        | 0.8                | 698.5                | Tar-coated             |
| **SB‑21**  | E 272, N 232 | 716.4           | 17.5 - 18.3        | 0.8                | 698.1                | Tar-saturated          |
| **SB‑25**  | E 331, N 213 | 714.6           | 17.1 - 17.7        | 0.6                | 696.9                | Tar-coated             |
| **SB‑28**  | E 386, N 194 | 713.3           | 15.8 - 17.1        | 1.3                | 696.2                | Tar-saturated          |
| **SB‑31**  | E 462, N 174 | 712.3           | 16.0 - 17.6        | 1.6                | 694.7                | Tar-saturated          |

(picture: Cross-section along the till trough showing continuous tar on the till from B-5 to SB-31, falling eastward and crossing the property line. B-14 stops above the tar and MW-14 is screened above it.)

Figure 6. Section A-A', Holder No. 2 to the 418 Cobb Street lot. Numbers at the base are till elevations in feet NAVD 88.

**Why it was missed in 2017.** The 2023 report cited B‑13 and B‑14 as clean borings east of the tar well. B‑13 was drilled on the north side of the trough. B‑14 was in it, but stopped at its 12-foot target depth, about 4 feet above the tar found later in SB‑28, with a naphthalene-like odor in its last 1.4 feet.

**What the wells can and cannot show.** No tar has been measured in any well but MW‑5 and MW‑6. For most wells that is useful evidence, because their screens reach within half a foot of the till. MW‑14 is the exception. Its screen ends 1.2 feet above the tar logged 8.5 feet away in SB‑28, so the clean probe readings there say nothing about tar. At MW‑5, the foot or so of tar in each round has collected in a sump below the screen. It is not the thickness in the ground, which the log gives as 0.8 foot.

**North and south limits.** SB‑22, SB‑26, SB‑29 and SB‑32 to the north, and SB‑27 and SB‑30 to the south, reached the till and found no tar. No tar was found at the river wells. West of E 100, none was found at any of seven borings (B‑1 to B‑4, SB‑20, SB‑23, SB‑24).

##### 4.2 Soil

All 32 samples taken at 2 to 3 feet, above the water table, meet the nonresidential direct contact levels. One exceeds a residential level: SB‑24, in the former coal shed, with benzo(a)pyrene at 3.2 mg/kg (residential 2.0, nonresidential 8.0). The black material there is dry cinders and coal with no odor, sheen or PID response. It is not tar.

Samples from the tar itself reach 101 mg/kg benzo(a)pyrene inside the holder and 92 mg/kg at SB‑31. These are more than 16 feet down and below the water table, so they matter to deep excavation rather than to surface contact. The 2- to 3-foot sample at SB‑31 meets residential levels. No surface soil has been sampled in the center's play yard.

##### 4.3 Dissolved contamination and its sources

Dissolved benzene and naphthalene extend from the tar north to the river and east under Tannery Alley and the 418 Cobb Street lot (Figure 7). Concentrations near the tar have not declined since 2017: MW‑5 held 3,020 µg/L benzene in October 2017 and 3,350 µg/L in October 2025. Eleven of the 16 wells, and temporary well TW‑31, exceeded the residential drinking water level for benzene (5 µg/L) in the October 2025 or April 2026 round. The 2023 report states that drinking water in the area comes from the city supply; the record contains no survey of private wells.

**Two sources meet at the eastern boundary**, and the markers separate them clearly (Table 3, Figure 8). MTBE is a gasoline additive introduced decades after the plant closed in 1952. Indene and styrene come from gas plant tar.

Table 3. Source markers along the eastern boundary (µg/L; October 2025, TW-31 April 2026)

| **Location** | **Benzene** | **Naphthalene** | **MTBE** | **Indene** | **Styrene** | **Source of benzene**            |
|--------------|-------------|-----------------|----------|------------|-------------|----------------------------------|
| **MW‑11**    | 2,100       | 217             | 508      | \<2        | \<1         | Gasoline                         |
| **MW‑16**    | 3,200       | 248             | 866      | \<2        | \<1         | Gasoline                         |
| **MW‑14**    | 1,270       | 4,970           | 16.4     | 560        | 274         | Gas plant (about 95% of benzene) |
| **MW‑15**    | 161         | 854             | 4.05     | 88.7       | 27.8        | Gas plant (about 90%)            |
| **TW‑31**    | 1,660       | 7,310           | 26.7     | 827        | 383         | Gas plant (about 94%)            |
| **MW‑12**    | 12.9        | 51.4            | \<1      | 5.26       | \<1         | Gas plant                        |
| **MW‑13**    | 2.01        | 8.31            | 1.27     | \<2        | \<1         | Traces of both                   |

*Percentages use the MTBE-to-benzene ratio at MW-11 and MW-16 (0.27). See workbook sheet Source_ID.*

- **MW‑11 and MW‑16** are affected by gasoline from the former Halvorsen Service station, not by the gas plant. MW‑16 is on the Halvorsen parcel, upgradient of MW‑11 and of 418 Cobb Street. This is a separate release.

- **MW‑14, MW‑15 and TW‑31** are gas plant contamination with a small gasoline share.

- **MW‑12** is gas plant contamination. It has no MTBE (below 1 µg/L, which limits any gasoline share to about 4 of its 13 µg/L of benzene) and has held 43 to 55 µg/L of naphthalene since 2017.

(picture: Map of naphthalene and benzene concentrations in October 2025, with inferred naphthalene contours from the tar well to the river and east to 418 Cobb Street.)

Figure 7. Naphthalene (N) and benzene (B) in groundwater, October 2025, µg/L. TW‑31 was sampled in April 2026. Contours are for naphthalene, inferred between wells, and assume high concentrations over the tar at SB‑21 and SB‑25. MW‑6 is inside the tank and is not contoured.

(picture: Bar charts showing indene and styrene at gas plant wells and MTBE at the gasoline wells MW-11 and MW-16.)

Figure 8. Source markers as a percentage of benzene (left) and estimated source of benzene (right). October 2025; TW‑31 April 2026.

#### 5 Conditions at the river

##### 5.1 Comparison with GSI levels

At low river in October 2025, eight constituents exceeded their GSI levels at MW‑9, five at MW‑10 and two at MW‑8 (Table 4, Figure 9). The same wells six months later, at high river, met every level on the available cyanide basis. The October results represent what reaches the river on most days of the year.

Table 4. River wells compared with GSI levels (µg/L; shaded = above the level)

| **Constituent**        | **GSI** | **MW-8 Oct 2025** | **MW-9 Oct 2025** | **MW-10 Oct 2025** | **MW-8 Apr 2026** | **MW-9 Apr 2026** | **MW-10 Apr 2026** |
|------------------------|---------|-------------------|-------------------|--------------------|-------------------|-------------------|--------------------|
| **Naphthalene**        | 11      | 60.9              | 1,250             | 309                | 0.808             | 9.7               | 3.45               |
| **Ethylbenzene**       | 18      | 11.6              | 222               | 60.5               | \<1               | 5.34              | 2.29               |
| **Phenanthrene**       | 2       | 1.48              | 15.1              | 4.34               | \<0.5             | \<0.5             | \<0.5              |
| **Xylenes**            | 41      | 16.4              | 258               | 79                 | \<3               | 7.37              | 3.16               |
| **Benzene**            | 200     | 86.8              | 685               | 229                | 3.6               | 22                | 8.96               |
| **Acenaphthene**       | 38      | 13.5              | 66.5              | 29.3               | \<0.5             | \<0.5             | \<0.5              |
| **Fluorene**           | 12      | 3.16              | 20.1              | 7.75               | \<0.5             | \<0.5             | \<0.5              |
| **Fluoranthene**       | 1.6     | \<0.5             | 1.97              | 0.718              | \<0.5             | \<0.5             | \<0.5              |
| **Cyanide, available** | 5.2     | 8.9               | 4.1               | \<2                | \<2               | \<2               | \<2                |
| **Cyanide, total**     | 5.2     | 905               | 645               | 200                | 35.8              | 14.8              | 7.67               |

*Toluene, styrene and MTBE met their GSI levels in every round. Total cyanide, shown for reference, is above 5.2 in all six results; see Section 5.3.*

(picture: Bar chart of October 2025 results divided by GSI level for MW-8, MW-9 and MW-10; naphthalene at MW-9 is 114 times the level.)

Figure 9. River wells, October 2025 (low river): results as multiples of the GSI level. Pale bars are below the level.

##### 5.2 The plume is not attenuating

The 2023 report concluded that contamination at the river was fading, with half-lives of about one year, and predicted that naphthalene at MW‑9 would meet the GSI level by spring 2026. The April 2026 result, 9.7 µg/L, does fall below the level of 11. It does not confirm the prediction. Four lines of evidence show why (Table 5, Figures 10 and 11):

- **The drop coincided with a change of season.** Sampling moved from October to spring in 2020. Benzene at MW‑9 fell from 640 to 52 µg/L in seven months. It fell just as sharply from October 2025 (685) to April 2026 (22), after having returned to its original level.

- **Spring 2024 is the test.** The river stayed low that April. Benzene and naphthalene at MW‑9 were 705 and 1,290 µg/L, the highest in the record.

- **High-river samples are mostly river water.** Specific conductance, dissolved oxygen, nitrate and chloride in the river wells all shifted toward river-like water in those rounds. Conductance shows that only 3 to 12 percent of each sample was site groundwater. That dilution alone predicts the benzene results: measured values average 101 percent of those predicted.

- **At low river there is no downward trend.** Across the five low-river rounds, Mann-Kendall tests for benzene and naphthalene find no trend at any river well (two-sided p of 0.23 or more). The significant 2023 result came from comparing three low-river rounds with four high-river ones.

Table 5. MW-9 by round, with river level (shaded = low river)

| **Round**    | **River** | **River elevation (ft)** | **Specific conductance (µS/cm)** | **Site groundwater in sample** | **Benzene (µg/L)** | **Naphthalene (µg/L)** |
|--------------|-----------|--------------------------|----------------------------------|--------------------------------|--------------------|------------------------|
| **Oct 2017** | Low       | 704.01                   | 1,792                            | \-                             | 610                | 1,180                  |
| **Oct 2018** | Low       | 704.09                   | 1,844                            | \-                             | 655                | 1,260                  |
| **Oct 2019** | Low       | 704.05                   | 1,848                            | \-                             | 640                | 1,210                  |
| **May 2020** | High      | 707.65                   | 688                              | 8%                             | 52                 | 62                     |
| **Apr 2021** | High      | 707.87                   | 688                              | 6%                             | 40                 | 31                     |
| **Apr 2022** | High      | 708.05                   | 662                              | 5%                             | 33                 | 21                     |
| **Apr 2023** | High      | 708.13                   | 669                              | 4%                             | 27                 | 14                     |
| **Apr 2024** | Low       | 704.15                   | 1,829                            | \-                             | 705                | 1,290                  |
| **Apr 2025** | High      | 708.24                   | 643                              | 3%                             | 24                 | 12                     |
| **Oct 2025** | Low       | 703.98                   | 1,842                            | \-                             | 685                | 1,250                  |
| **Apr 2026** | High      | 708.38                   | 664                              | 3%                             | 22                 | 9.7                    |

*GSI levels: benzene 200, naphthalene 11. River conductance was 588 to 690 µS/cm. Low-river rounds define the site groundwater baseline.*

(picture: Three stacked charts: river elevation with sampling dates, benzene at MW-9 and naphthalene at MW-9. Low-river results stay level; high-river results are much lower.)

Figure 10. River elevation and MW‑9 results, 2017 to 2026. The grey line is the trend fitted in 2023 to the first seven rounds.

(picture: Scatter plot showing high-river benzene results falling on the one-to-one dilution line and naphthalene somewhat below it.)

Figure 11. High-river results against the share of site groundwater in the sample. Benzene follows the line expected from dilution alone.

Naphthalene falls further than dilution alone would predict. Sorption to the bank sediment or breakdown in oxygen-rich river water could explain that. The effect does not last, because each low-river round returns to the same range. The small year-to-year fall among the high-river rounds follows the rising river stage at sampling, from 707.65 feet in 2020 to 708.38 feet in 2026.

River water did not enter the wells from above. The field memorandum reports dry caps in April 2026, and the river (708.4 feet) was below ground level at the wells (711.7 to 712.6 feet).

##### 5.3 Cyanide

The 2023 report ranked cyanide first by comparing total cyanide with the GSI level of 5.2 µg/L. Most cyanide at gas plants is bound to iron and is far less harmful to aquatic life. At EGLE's request, the company added a test for available cyanide. In October 2025 it was about 1 percent of the total or less: 8.9 µg/L at MW‑8 against a total of 905. MW‑8, downgradient of the former purifier house, is the only river well above the level, by a factor of 1.7.

The action level table lists "cyanide" without naming the form. We compared available cyanide with the GSI level and ask EGLE to confirm that basis. On a total cyanide basis, all three river wells exceed 5.2 µg/L in every round. Available cyanide has been tested only twice, and only once at low river.

##### 5.4 Gaps at the river

River water, pore water and sediment have not been sampled, so this report makes no statement about contamination in the river itself. The river wells cover E 124 to E 333. Groundwater from the off-property tar flows toward the bank east of MW‑10, where there is no river well. MW‑12, 80 feet from the bank, held 51 µg/L naphthalene in October 2025, above the GSI number, although GSI is not applied at that well.

#### 6 Conditions at neighboring properties and occupied buildings

##### 6.1 418 Cobb Street child-care center

The 2023 report found no occupied building within 100 feet and described 418 Cobb Street as vacant. It was renovated in 2024 and is now a child-care center with 46 children enrolled. The center's director gave the company the following on March 23, 2026:

- The basement slab is 8 feet below the first floor, which is 3 feet above the front walk. With the surveyed walk at 713.21 feet, the **slab is at 708.21 feet** and the bottom of the 30-inch sump pit at 705.71 feet.

- The sump is in the southwest corner of the basement. It had run almost continuously since mid-March; in fall it runs a few times a day. It discharges to the drain in the alley, which the survey shows as catch basin CB‑4.

- The basement storage room smells of mothballs, worse every spring. The director attributes this to old costume trunks.

- Her concern that cutting the sump line would put water "in the toddler room" suggests that a children's room is at basement level. This needs to be confirmed at once.

**The water table reaches the basement.** Interpolating between the four nearest wells puts it at about 708.3 feet at the sump corner in April 2026, level with the slab, and at 706.4 feet in October 2025, 1.8 feet below it (Figure 12). Both are above the bottom of the sump pit. This matches the pump's behavior in both seasons. The sump is almost certainly drawing in groundwater, and the groundwater nearby is contaminated with gas plant residuals.

(picture: Section through 418 Cobb Street showing the basement slab at 708.21 feet, the April 2026 water table at the slab, the sump pit, tar at SB-31 to the south and MW-15 to the north.)

Figure 12. Basement of 418 Cobb Street and the water table, looking west. Interpolated levels are good to about 0.3 foot and ignore local drawdown at the sump.

Table 6. Groundwater around 418 Cobb Street compared with residential volatilization levels (µg/L, April 2026; shaded = above the level)

| **Constituent**  | **Level** | **TW-31 (52 ft south)** | **MW-14 (44 ft southwest)** | **MW-15 (31 ft northwest)** | **TW-31 as multiple of level** |
|------------------|-----------|-------------------------|-----------------------------|-----------------------------|--------------------------------|
| **Benzene**      | 28        | 1,660                   | 1,490                       | 165                         | 59x                            |
| **Naphthalene**  | 110       | 7,310                   | 5,790                       | 862                         | 66x                            |
| **Ethylbenzene** | 70        | 650                     | 516                         | 69.4                        | 9x                             |
| **Xylenes**      | 480       | 970                     | 780                         | 93.8                        | 2x                             |

*TW-31 is a single grab sample from a temporary well. Toluene, styrene and MTBE met their levels.*

**The levels in Table 6 understate the concern.** They assume at least 10 feet of sand between the slab and the water table. Here there is none in spring and less than 2 feet in fall. Contaminated water in an open sump can also release vapor directly into the room. Meeting a level would not clear this building; only air testing can.

**What is not known.** No indoor air, sub-slab vapor or sump water sample has been taken. The smell is consistent with naphthalene from groundwater but is not proof of it, and removing the trunks would not settle the question. We treat the pathway as potentially complete until testing shows otherwise.

**The sump discharge is a second pathway.** If sump water is contaminated, it has been running to a public drain. The record does not show where CB‑4 discharges. If it leads to the river, it bypasses the river wells. The pump must not be stopped or the line cut, because the basement would flood.

##### 6.2 Tannery Alley, the former Halvorsen parcel and the parcel to the north

- **Tannery Alley (City of Flint).** MW‑15 held 161 to 165 µg/L benzene and 854 to 862 µg/L naphthalene, above the residential drinking water and volatilization levels for both. Tar lies beneath the alley between SB‑28 and SB‑31.

- **Former Halvorsen parcel.** MW‑16 held 3,200 µg/L benzene and 866 µg/L MTBE in October 2025. This is gasoline, and no gas plant marker was found. EGLE and the owner should have the data.

- **Parcel north of 418 Cobb Street.** It lies downgradient of MW‑15. No data exist and its use is not recorded.

##### 6.3 The company's service garage

The service garage stands over the path from MW‑4 to the river wells. MW‑4, with 2,510 µg/L benzene, is 63 feet away; MW‑9 and MW‑10 are closer. This was also true in 2023, so conclusion C8 did not hold even then. No nonresidential volatilization level has been set for the project. The garage should be tested.

#### 7 Status of the 2023 conclusions

Two conclusions are carried forward, two are revised and four are withdrawn. The 2023 data tables agree with the laboratory and survey files; it is the interpretation that has changed.

Table 7. Conclusions C1 to C8

| **No.** | **2023 conclusion**                                                                                                 | **Status**                       | **Reason**                                                                                                                                                                                                                                                                                                                                                                                                                       |
|---------|---------------------------------------------------------------------------------------------------------------------|----------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **C1**  | The till is a competent lower confining unit, has not been entered, and vertical delineation is complete.           | **Carried forward, with limits** | B‑9 went 12 ft into the till and found no odor, staining or PID response. The 2025-26 borings went 2 ft into the till directly beneath tar at SB‑21, SB‑25, SB‑28 and SB‑31, and PID readings in the till were 0.0. Limits: only one boring is deep, it lies beside the tar well and not under the thickest off-property tar, no till sample was sent to the laboratory, and the till under Holder No. 2 has never been reached. |
| **C2**  | West of grid line E 100: no tar and no benzene or naphthalene above action levels. No further work needed.          | **Carried forward**              | SB‑20, SB‑23 and SB‑24 found no tar. MW‑1, MW‑3 and MW‑7 met the benzene and naphthalene levels in all 11 rounds. The black fill at SB‑24 is dry coal and cinders, not tar. Its benzo(a)pyrene (3.2 mg/kg) is above the residential level of 2.0 and below the nonresidential level of 8.0, so the land use restriction must cover this area.                                                                                    |
| **C3**  | Groundwater flows radially from a mound at Holder No. 2 at about 3 ft per day.                                      | **Withdrawn**                    | There is no mound. MW‑6 measures water held inside a buried tank, 6 to 7 ft above the water table. Without it, groundwater flows north-northwest to the river at about 0.7 to 0.8 ft per day. When the river is high, flow near the bank reverses.                                                                                                                                                                               |
| **C4**  | Tar is confined to Holder No. 2 and the tar well, and its extent is delineated.                                     | **Withdrawn**                    | Tar lies on the till in a continuous line of borings from the tar well to SB‑31 on the 418 Cobb Street lot, 275 ft along the path and 62 ft past the property line. B‑14 missed it because it stopped 4 ft above it. The eastern limit has not been found.                                                                                                                                                                       |
| **C5**  | The plume at the river is attenuating. Benzene meets GSI and naphthalene will by spring 2026.                       | **Withdrawn**                    | The apparent decline began when sampling moved from fall to spring, when the river is high and river water fills the river wells. In all five rounds taken at low river, from 2017 to October 2025, MW‑9 held 610 to 705 µg/L benzene and 1,180 to 1,290 µg/L naphthalene, with no downward trend. The April 2026 result of 9.7 µg/L naphthalene came from a sample that was about 3% site groundwater.                          |
| **C6**  | Cyanide is the principal constituent for the river, followed by naphthalene.                                        | **Revised**                      | Naphthalene is the principal constituent, at up to 114 times its GSI level in October 2025. Ethylbenzene, phenanthrene, xylenes and benzene follow. The 2023 ranking compared total cyanide with the GSI level. Available cyanide is about 1% of the total and exceeded the level only at MW‑8 (8.9 against 5.2 µg/L).                                                                                                           |
| **C7**  | Benzene at MW‑11 and MW‑12 comes from the Halvorsen station. Gas plant residuals do not reach the eastern boundary. | **Revised**                      | True for MW‑11: high MTBE, no indene or styrene. Not true for MW‑12: no MTBE, with indene and naphthalene present, so its source is the gas plant. Gas plant tar and dissolved contamination cross the eastern boundary.                                                                                                                                                                                                         |

… (the rest is in the original file)
