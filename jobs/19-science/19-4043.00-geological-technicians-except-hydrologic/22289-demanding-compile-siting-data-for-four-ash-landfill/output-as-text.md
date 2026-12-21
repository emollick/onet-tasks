# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Cricket\_Flat\_siting\_data.xlsx

[Open the file](output/Cricket_Flat_siting_data.xlsx) · Excel workbook, 676 KB

**Sheet: Summary**

| Cricket Flat CCR landfill: siting summary, footprints A to D |   |   |   |   |
|---|---|---|---|---|
| All elevations ft NAVD 88. All coordinates SPCS Utah Central NAD 83, US ft. Numbers on this tab are pulled live from the working tabs. |   |   |   |   |
|   | A  North Bench | B  Railroad | C  Section 16 | D  West Flat |
| Call | Backup | Take forward | Does not work | Does not work |
| Design groundwater level | 4665.52 | 4647.46 | 4657.12 | 4628.78 |
| SW floor as drawn | 4714 | 4654 | 4662 | 4635 |
| SW floor needed | 4714 | 4657.5 | 4667.2 | 4638.8 |
| Raise, ft | 0 | 3.5 | 5.2 | 3.8 |
| Airspace as drawn, M cy | 9.1 | 8.85 | 8.35 | 8.15 |
| Airspace after the raise, M cy | 9.1 | 8.3574 | 7.6181 | 7.6011 |
| Edge pulled in, ft | 0 | 0 | 37 | 480 |
| Airspace left, M cy | 9.1 | 8.3574 | 7.4772 | 5.7768 |
| Holds 8.0 M cy? | Yes | Yes | No | No |
| Water, 257.60 | Meets | Meets after raise | Meets after raise | Meets after raise |
| Wetland, 257.61 | Meets | Meets | Meets | On a wetland |
| Fault, 257.62 | Meets | Meets; F2 age to confirm | Meets after edge cut | Meets |
| Earthquake, 257.63 | Needs design proof | Needs design proof | Needs design proof | Needs design proof |
| Unstable ground, 257.64 | Collapsible soil | No problem found | No problem found | Not tested |
| Deciding point | 23 ft of collapsible soil under the liner. About 3.2 M cy to dig out. | Only site that clears the rules and holds 8.0 without rebuilding the ground. 2.5 ft of base reserve. | Water table rises about 5 ft when the plant wells stop. 0.5 M cy short. | Short even before the wetland is cleared (7.60 M cy). |
| What to know before using these numbers |   |   |   |   |
| 1.  Site B at 4,657.5 meets the 5 ft rule with nothing to spare. Its 2.5 ft of reserve is there for a wetter spring than 2023, which 1983 probably was. Please do not count it as spare. |   |   |   |   |
| 2.  Site B depends on fault F2 being older than 11,700 years. If it is not, B drops to 7.89 M cy and misses the target. See Base\_airspace section 4. |   |   |   |   |
| 3.  Site C passes at its drawn base if the plant wells are ignored (8.20 M cy after the edge cut). It fails once the water table recovers after December 2034. |   |   |   |   |
| 4.  Base grade means the top of geomembrane at the SW corner of the floor. The whole plane moves up parallel; slopes and the sump depth are as Chidi drew them. |   |   |   |   |
| Tabs |   |   |   |   |
| Restrictions | Each rule, each site, the number and the call |   |   |   |
| Base\_airspace | New base, airspace, gap at every well, and what-if cases |   |   |   |
| Design\_level | The groundwater level for each footprint and how it was reached |   |   |   |
| Pumping | What the 1983-84 sheet and the 2024 shutdown show about PW-3 and PW-4 |   |   |   |
| Wells, Grid\_datum, TOC\_history | All 29 wells on one system, and the conversion |   |   |   |
| Faults, Wetlands, Seismic, Soils, Borings | Supporting numbers for each rule |   |   |   |
| WL\_matrix, Water\_levels, Loggers | All water-level data, converted |   |   |   |
| Map\_hydrograph, Notes | Plan, hydrograph, assumptions and data problems |   |   |   |

**Sheet: Restrictions**

| Location restrictions, 40 CFR 257.60 to 257.64, footprint by footprint |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| "As drawn" is the 8 May layout. "After changes" uses the base and edges on the Base\_airspace tab. |   |   |   |   |   |   |   |   |
| Rule | Site | Test | Measured | Limit | Margin | As drawn | After changes | Basis |
| 257.60 Uppermost aquifer | A | Lowest liner bottom above design groundwater, as drawn (ft) | 43.4781 | 5 | 38.4781 | Meets | Meets, SW floor 4,714.0 | More than 40 ft from liner to water. Base does not move. |
| 257.60 Uppermost aquifer | B | Lowest liner bottom above design groundwater, as drawn (ft) | 1.537 | 5 | -3.463 | Does not meet | Meets, SW floor 4,657.5 | Base goes up 3.5 ft. The B wells were installed after the 2023 peak, so the level is carried back from MW-101. |
| 257.60 Uppermost aquifer | C | Lowest liner bottom above design groundwater, as drawn (ft) | -0.1154 | 5 | -5.1154 | Does not meet | Meets, SW floor 4,667.2 | Fits only until the plant wells stop in 2034. Base goes up 5.2 ft to allow for the water table coming back. |
| 257.60 Uppermost aquifer | D | Lowest liner bottom above design groundwater, as drawn (ft) | 1.2246 | 5 | -3.7754 | Does not meet | Meets, SW floor 4,638.8 | Water is already close to the surface. Base goes up 3.8 ft. |
| 257.61 Wetlands | A | Delineated wetland inside the footprint (ac) | 0 | 0 | 0 | Meets | Meets | No delineated wetland. |
| 257.61 Wetlands | B | Delineated wetland inside the footprint (ac) | 0 | 0 | 0 | Meets | Meets | No delineated wetland. |
| 257.61 Wetlands | C | Delineated wetland inside the footprint (ac) | 0 | 0 | 0 | Meets | Meets | No delineated wetland. |
| 257.61 Wetlands | D | Delineated wetland inside the footprint (ac) | 6.5303 | 0 | -6.5303 | Does not meet | Meets only with edge pulled in (or a demonstration under the rule) | The rule presumes a non-wetland site exists unless shown otherwise, and B is one. Clearing WL-3 by pulling in the west edge costs a quarter of the footprint. |
| 257.62 Fault areas | A | Liner edge to the outermost damage zone of F1 (ft) | 605.627 | 200 | 405.627 | Meets | Meets | Well clear. |
| 257.62 Fault areas | B | Liner edge to the outermost damage zone of F1 (ft) | 2915.87 | 200 | 2715.87 | Meets | Meets | Well clear of the active fault. |
| 257.62 Fault areas | C | Liner edge to the outermost damage zone of F1 (ft) | 163.492 | 200 | -36.5078 | Does not meet | Meets with east edge at E 1,341,013 | East edge has to come in 37 ft. F1 cut a layer about 7,000 years old. |
| 257.62 Fault areas | D | Liner edge to the outermost damage zone of F1 (ft) | 7017.1 | 200 | 6817.1 | Meets | Meets | Well clear. |
| 257.62 Fault F2 | B | Liner edge to the outermost damage zone of F2 (ft) | 87.9177 | None if older than 11,700 yr |   | Rule does not apply | Rule does not apply; age to be confirmed | F2 is close, but an unbroken marsh layer across it is about 12,100 to 12,600 years old. If the final report overturns that, 200 ft applies and B has to give up 113 ft along its east side. |
| 257.63 Seismic | A | PGA on rock, 2% in 50 years (g) | 0.2119 | 0.1 | -0.1119 | In a seismic impact zone | Needs a design demonstration | Same value at all four. Liner, leachate and drainage systems must be designed for it. |
| 257.63 Seismic | B | PGA on rock, 2% in 50 years (g) | 0.2119 | 0.1 | -0.1119 | In a seismic impact zone | Needs a design demonstration | Same value at all four. Liner, leachate and drainage systems must be designed for it. |
| 257.63 Seismic | C | PGA on rock, 2% in 50 years (g) | 0.2119 | 0.1 | -0.1119 | In a seismic impact zone | Needs a design demonstration | Same value at all four. Liner, leachate and drainage systems must be designed for it. |
| 257.63 Seismic | D | PGA on rock, 2% in 50 years (g) | 0.2119 | 0.1 | -0.1119 | In a seismic impact zone | Needs a design demonstration | Same value at all four. Liner, leachate and drainage systems must be designed for it. Loose saturated sand here (blow counts 6 to 12) would also need a liquefaction check. |
| 257.64 Unstable areas | A | Largest loss of height when wetted under load | 0.107 | 2% (slight) |   | Does not meet without a demonstration | Needs soil dug out and replaced, or an equivalent fix shown to work | About 23 ft of dry, low-density silt would be left under the liner. It loses 6% to 11% of its height when wetted, or 1.4 to 2.3 ft of uneven settlement. |
| 257.64 Unstable areas | B | Largest loss of height when wetted under load | 0.016 | 2% (slight) |   | No problem found | No problem found; confirm in Phase 2 | Slight, and only in the surface silt. After the raise up to 4 ft of it stays under the north edge and should be stripped or recompacted. |
| 257.64 Unstable areas | C | Largest loss of height when wetted under load | 0.012 | 2% (slight) |   | No problem found | No problem found | Slight. Surface silt and clay only. |
| 257.64 Unstable areas | D | Largest loss of height when wetted under load |   |   |   | Not tested | Open | No wetting tests. Soft clay and loose saturated sand raise liquefaction and settlement questions. |
| Rule wording is summarised from 40 CFR Part 257, Subpart D; Utah Admin. Code R315-319 carries matching restrictions. No copy of either was in the folder, so check the text before it is quoted to the committee. "Does not meet" means barred unless the utility makes the demonstration that rule allows. … |   |   |   |   |   |   |   |   |

**Sheet: Base\_airspace**

| Base grades and airspace |   |   |   |   |   |
|---|---|---|---|---|---|
| Inputs in blue are from Chidi Anderson's email of 8 May 2026 or from the rule. Change one and everything below follows. |   |   |   |   |   |
| 1. Fixed inputs |   |   |   |   |   |
| Item | Value |   |   |   |   |
| Airspace needed, M cy | 8 |   |   |   |   |
| Gap required, bottom of liner to groundwater, ft (257.60) | 5 |   |   |   |   |
| Floor slope going east | 0.008 |   |   |   |   |
| Floor slope going north | 0.004 |   |   |   |   |
| Sump depth below SW floor, ft | 3 |   |   |   |   |
| Compacted clay under the geomembrane, ft | 2 |   |   |   |   |
| SW floor above lowest liner bottom, ft | 5 |   |   |   |   |
| SW floor above design groundwater, at least, ft | 10 |   |   |   |   |
| Fault setback, ft (257.62) | 200 |   |   |   |   |
| Round the SW floor up to the next, ft | 0.1 |   |   |   |   |
| "Base" is taken as the bottom of the compacted clay under the sump, the lowest part of the landfill. The geomembrane there is 3.0 ft below the SW floor and the clay runs 2.0 ft below that, so the SW floor has to sit 10 ft above the design groundwater level. |   |   |   |   |   |
| 2. By footprint |   |   |   |   |   |
|   | A  North Bench | B  Railroad | C  Section 16 | D  West Flat | Working |
| As drawn |   |   |   |   |   |
| West edge E | 1341500 | 1335850 | 1339050 | 1332000 |   |
| East edge E | 1343500 | 1337850 | 1341050 | 1334000 |   |
| South edge N | 6900700 | 6899250 | 6894700 | 6896000 |   |
| North edge N | 6902600 | 6901150 | 6896600 | 6897950 |   |
| Footprint, ft2 | 3800000 | 3800000 | 3800000 | 3900000 | Width x length |
| Airspace as drawn, M cy | 9.1 | 8.85 | 8.35 | 8.15 |   |
| SW floor as drawn | 4714 | 4654 | 4662 | 4635 |   |
| Average thickness, ft | 64.6579 | 62.8816 | 59.3289 | 56.4231 | Airspace x 27 / area |
| Airspace lost per foot of raise, M cy | 0.1407 | 0.1407 | 0.1407 | 0.1444 | Area / 27 / 1,000,000 |
| Design groundwater level | 4665.52 | 4647.46 | 4657.12 | 4628.78 | Design\_level tab, section 2 |
| Lowest liner bottom as drawn | 4709 | 4649 | 4657 | 4630 | SW floor - 3.0 - 2.0 |
| Gap as drawn, ft | 43.4781 | 1.537 | -0.1154 | 1.2246 |   |
| Meets 5 ft as drawn? | Yes | No | No | No |   |
| New base |   |   |   |   |   |
| SW floor needed (unrounded) | 4675.52 | 4657.46 | 4667.12 | 4638.78 | Design level + 5 + 3 + 2 |
| SW floor needed, rounded up | 4675.6 | 4657.5 | 4667.2 | 4638.8 |   |
| Raise, ft | 0 | 3.5 | 5.2 | 3.8 | A already clears, so it stays where it is |
| SW floor to use | 4714 | 4657.5 | 4667.2 | 4638.8 | Whole plane moves up parallel; slopes and sump depth unchanged |
| Sump geomembrane elevation | 4711 | 4654.5 | 4664.2 | 4635.8 |   |
| Lowest liner bottom | 4709 | 4652.5 | 4662.2 | 4633.8 |   |
| Gap to design groundwater, ft | 43.4781 | 5.037 | 5.0846 | 5.0246 |   |
| Airspace after the raise, M cy | 9.1 | 8.3574 | 7.6181 | 7.6011 | As drawn - raise x loss per foot |
| Edges |   |   |   |   |   |
| Area cut, ft2 | 0 | 0 | 70300 | 936000 | C: east edge in, Faults tab section 4. D: west edge in to clear WL-3, Wetlands tab. |
| Share of footprint left | 1 | 1 | 0.9815 | 0.76 | Lost area carries the average thickness, taken after the raise |
| Airspace left, M cy | 9.1 | 8.3574 | 7.4772 | 5.7768 |   |
| Over (under) 8.0, M cy | 1.1 | 0.3574 | -0.5228 | -2.2232 |   |
| Holds 8.0 M cy? | Yes | Yes | No | No |   |
| Highest SW floor that still holds 8.0 | 4721.82 | 4660.04 | 4663.42 | 4618.55 | After the edge cut. Solves airspace = 8.0 |
| Room to go higher, ft | 7.8158 | 2.5395 | -3.7846 | -20.2514 | Reserve above the base to use. Negative: cannot reach 8.0 at a base that meets the rule |
| 3. Gap at every shallow well in or beside each footprint (checks that the sump corner governs) |   |   |   |   |   |
| Well | Footprint | Bottom of liner here | Design level here | Gap (ft) | Floor is the sloping plane; the sump itself is in section 2 |
| MW-401 | A | 4719.84 | 4666.24 | 53.6037 |   |
| MW-402 | A | 4734.4 | 4672.64 | 61.7573 |   |
| MW-403 | A | 4713.04 | 4665.52 | 47.5181 |   |
| MW-404 | A | 4727.2 | 4671.36 | 55.838 |   |
| MW-201 | B | 4663.3 | 4648.62 | 14.683 |   |
| MW-202 | B | 4678.3 | 4655.28 | 23.022 |   |
| MW-203 | B | 4656.1 | 4647.46 | 8.637 |   |
| MW-205 | B | 4670.9 | 4654.11 | 16.7853 |   |
| MW-206 | B | 4667.3 | 4651.45 | 15.8506 |   |
| MW-301 | C | 4673.08 | 4657.45 | 15.625 | Outside the liner edge, plane extended |

… (19 more rows in the original file)

**Sheet: Design\_level**

| Design groundwater level |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every well carried back to the 4 June 2023 peak (the highest level in the logger record), then raised for the day the plant wells stop. |   |   |   |   |   |   |   |   |   |   |   |   |
| MW-101 peak, 4 June 2023 (logger) |   |   | 4654.67 |   |   |   |   |   |   |   |   |   |
| 1. Each well against MW-101, carried to the June 2023 peak (plant wells pumping) |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Footprint | Readings | Slope | Intercept | Scatter (ft) | R squared | Highest hand reading | Level at June 2023 peak | Recovery when plant wells stop | Peak with plant wells off | 95% band on the peak (ft) | Note |
| MW-401 | A | 14 | 0.5028 | 2325.84 | 0.0128 | 0.9996 | 4664.39 | 4666.24 | 0 | 4666.24 | 0.0453 |   |
| MW-402 | A | 14 | 0.4779 | 2448.38 | 0.012 | 0.9996 | 4670.89 | 4672.64 | 0 | 4672.64 | 0.0426 |   |
| MW-403 | A | 14 | 0.5197 | 2246.63 | 0.017 | 0.9993 | 4663.61 | 4665.52 | 0 | 4665.52 | 0.06 | Sump-corner well for A. |
| MW-404 | A | 14 | 0.4877 | 2401.15 | 0.0132 | 0.9995 | 4669.57 | 4671.36 | 0 | 4671.36 | 0.0468 |   |
| MW-201 | B | 19 | 0.9 | 459.568 | 0.0156 | 0.9984 | 4643.86 | 4648.62 | 0 | 4648.62 | 0.1181 |   |
| MW-202 | B | 19 | 0.9162 | 390.71 | 0.0175 | 0.998 | 4650.43 | 4655.28 | 0 | 4655.28 | 0.1319 |   |
| MW-203 | B | 19 | 0.9061 | 429.647 | 0.0163 | 0.9982 | 4642.69 | 4647.46 | 0 | 4647.46 | 0.1229 | Sump-corner well for B, 70 ft from the corner. |
| MW-204 | B | 19 | 0.5033 | 2295.25 | 0.0109 | 0.9974 | 4635.23 | 4637.89 | 0 | 4637.89 | 0.0826 | Deep zone, not used for the base. |
| MW-205 | B | 19 | 0.9285 | 332.035 | 0.0147 | 0.9986 | 4649.21 | 4654.11 | 0 | 4654.11 | 0.1112 |   |
| MW-206 | B | 19 | 0.917 | 383.182 | 0.016 | 0.9983 | 4646.6 | 4651.45 | 0 | 4651.45 | 0.1211 |   |
| MW-301 | C | 38 | 0.9558 | 207.446 | 0.0164 | 0.9996 | 4652.68 | 4656.19 | 1.2669 | 4657.45 | 0.0525 |   |
| MW-302 | C | 38 | 0.9561 | 201.735 | 0.0161 | 0.9996 | 4649.78 | 4651.87 | 5.2989 | 4657.17 | 0.0517 | Logger measured this well at the same peak; see the check below. Sump-corner well for C. |
| MW-303 | C | 38 | 0.9301 | 329.697 | 0.0143 | 0.9997 | 4656.13 | 4658.82 | 3.832 | 4662.66 | 0.0457 |   |
| MW-304 | C | 38 | 0.9391 | 285.851 | 0.0174 | 0.9995 | 4653.89 | 4657.04 | 3.029 | 4660.07 | 0.0558 |   |
| MW-305 | C | 38 | 0.6002 | 1844.15 | 0.0157 | 0.9991 | 4643.78 | 4637.89 | n/a | n/a | 0.0501 | Deep zone, not used for the base. Recovery not estimated. |
| P-5 | C (just outside) | 38 | 0.95 | 228.547 | 0.0168 | 0.9996 | 4648.82 | 4650.49 | 6.0243 | 4656.51 | 0.0539 | 140 ft from the C sump corner. |
| MW-501 | D | 26 | 0.4548 | 2511.85 | 0.015 | 0.9989 | 4627.12 | 4628.78 | 0 | 4628.78 | 0.0493 | Sump-corner well for D. |
| MW-502 | D | 26 | 0.4617 | 2486.23 | 0.0138 | 0.9991 | 4633.75 | 4635.44 | 0 | 4635.44 | 0.0453 |   |
| MW-503 | D | 26 | 0.4405 | 2579.74 | 0.014 | 0.999 | 4628.34 | 4629.94 | 0 | 4629.94 | 0.0458 |   |
| MW-504 | D | 26 | 0.468 | 2458.27 | 0.0122 | 0.9993 | 4634.83 | 4636.55 | 0 | 4636.55 | 0.0402 |   |
| MW-505 | D | 26 | 0.3509 | 2997.15 | 0.0124 | 0.9988 | 4629.28 | 4630.57 | 0 | 4630.57 | 0.0406 | Deep zone. Stands about 2 ft higher than shallow MW-501, so water at D pushes up. Not used for the base. |
| MW-102 | - | 38 | 0.8494 | 708.553 | 0.0171 | 0.9994 | 4658.93 | 4662.04 | 0 | 4662.04 | 0.0546 |   |
| MW-103 | - | 38 | 0.7019 | 1372.95 | 0.0165 | 0.9992 | 4637.36 | 4639.92 | 0 | 4639.92 | 0.0529 |   |
| P-1 | - | 38 | 0.9992 | 3.3768 | 0.017 | 0.9996 | 4650.51 | 4654.13 | 0 | 4654.13 | 0.0544 |   |
| P-2 | - | 37 | 0.5039 | 2290.48 | 0.0132 | 0.999 | 4633.96 | 4635.79 | 0 | 4635.79 | 0.0424 |   |
| P-3 | - | 38 | 0.5488 | 2112.15 | 0.0155 | 0.9989 | 4664.52 | 4666.51 | 0 | 4666.51 | 0.0495 |   |
| P-4 | - | 38 | 0.9666 | 153.987 | 0.017 | 0.9996 | 4649.71 | 4653.25 | 2.2074 | 4655.46 | 0.0544 |   |
| P-6 | - | 38 | 0.9322 | 323.986 | 0.015 | 0.9996 | 4659.45 | 4662.87 | 0.8907 | 4663.76 | 0.0481 |   |
| Check: MW-302 predicted above, less the level its own logger recorded at the peak (ft) |   |   |   |   |   |   |   | 0.0519 |   |   |   |   |
| Check: MW-203 predicted above, less the value from logger-to-logger regression (ft) |   |   |   |   |   |   |   | -0.0305 |   |   |   |   |
| 2. Design level for each footprint (at the well nearest the sump, the lowest point of the liner) |   |   |   |   |   |   |   |   |   |   |   |   |
| Footprint | Well used | June 2023 peak | Recovery | Design level | How |   |   |   |   |   |   |   |
| A | MW-403 | 4665.52 | 0 | 4665.52 | MW-403 carried to the June 2023 peak from MW-101. Too far from the plant wells to recover. |   |   |   |   |   |   |   |
| B | MW-203 | 4647.46 | 0 | 4647.46 | MW-203 carried to the June 2023 peak from MW-101. MW-203 went in after the peak, so this is an estimate, not a reading. P-1 and MW-101 show no effect from the plant wells, and B is farther away. |   |   |   |   |   |   |   |
| C | MW-302 | 4651.82 | 5.2989 | 4657.12 | MW-302 logger reading at the June 2023 peak, plus the rise expected once PW-3 and PW-4 shut down in December 2034. Recovery is read off the line on the Pumping tab. |   |   |   |   |   |   |   |
| D | MW-501 | 4628.78 | 0 | 4628.78 | MW-501 carried to the June 2023 peak from MW-101. Too far from the plant wells to recover. |   |   |   |   |   |   |   |
| Why not just use the highest hand reading: at the two wells with loggers, that spring's highest hand reading was 3.5 to 3.7 ft below the June 2023 peak, and the Railroad wells have no readings before November 2024. Why add recovery at C: the plant wells have held that water table down since 1984. … |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Pumping**

| Recovery when PW-3 and PW-4 shut down |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The 1983-84 readings were taken before the plant wells started, so they show the water table without pumping. |   |   |   |   |   |   |   |
| 1. 1983-84 readings against what the same wells read today at the same background level |   |   |   |   |   |   |   |
|   | P-1 | P-4 | P-5 | P-6 |   |   |   |
| Oct 1983, background from P-2 | 0.0658 | 2.2694 | 6.0558 | 0.9227 |   |   |   |
| Dec 1983, background from P-2 | 0.0012 | 2.2095 | 6.0378 | 0.9064 |   |   |   |
| Feb 1984, background from P-2 | 0.0087 | 2.1887 | 6.0027 | 0.8568 |   |   |   |
| Oct 1983, background from P-3 | -0.0059 | 2.2004 | 5.9877 | 0.8567 |   |   |   |
| Dec 1983, background from P-3 | -0.0001 | 2.2084 | 6.0367 | 0.9058 |   |   |   |
| Feb 1984, background from P-3 | 0.0228 | 2.2024 | 6.0162 | 0.8703 |   |   |   |
| Recovery when pumping stops (mean), ft | 0.0154 | 2.2132 | 6.0228 | 0.8865 |   |   |   |
| P-2 and P-3 are the background wells. They are more than a mile from the plant wells, sit at the same level relative to each other now as in 1983, and did not move in the 2024 shutdown. |   |   |   |   |   |   |   |
| 2. Recovery against distance from the plant wells |   |   |   |   |   |   |   |
|   | P-4 | P-5 | P-6 |   |   |   |   |
| Distance to midpoint of PW-3 and PW-4, ft | 2416.63 | 1006.18 | 3269.49 |   |   |   |   |
| log10 of distance | 3.3832 | 3.0027 | 3.5145 |   |   |   |   |
| Recovery, ft | 2.2132 | 6.0228 | 0.8865 |   |   |   |   |
| Fitted line at that distance, ft | 2.2074 | 6.0243 | 0.8907 |   |   |   |   |
| Slope, ft per log cycle | -10.0303 |   |   |   |   |   |   |
| Intercept | 36.142 |   |   |   |   |   |   |
| Distance where the effect ends, ft | 4011.3 |   |   |   |   |   |   |
| 3. Section 16 wells: recovery from the line, checked against the 2024 shutdown |   |   |   |   |   |   |   |
|   | MW-301 | MW-302 | MW-303 | MW-304 | P-4 | P-5 | P-6 |
| Distance to plant wells, ft | 2999.02 | 1188.49 | 1664.33 | 2001.25 | 2416.63 | 1006.18 | 3269.49 |
| Recovery from the line, ft | 1.2669 | 5.2989 | 3.832 | 3.029 | 2.2074 | 6.0243 | 0.8907 |
| Rise seen on 7 May 2024 after 66 days off, ft | 0.6565 | 2.7077 | 1.9709 | 1.558 | 1.1331 | 3.0942 | 0.456 |
| Full recovery / 2024 rise at P-4, P-5, P-6 |   |   |   |   | 1.9532 | 1.9465 | 1.944 |
| Recovery from the 2024 rise x mean ratio, ft | 1.2789 | 5.2744 | 3.8391 | 3.0349 |   |   |   |
| The two methods agree within 0.1 ft. The 2024 rise was still climbing when the pumps restarted on 20 May, so it is a lower limit, not the full recovery. |   |   |   |   |   |   |   |
| 4. Was 1983 a wetter year than 2023? |   |   |   |   |   |   |   |
| MW-101 level on 18 Oct 1983, inferred from P-1 | 4650.02 |   |   |   |   |   |   |
| MW-101 level on 18 Oct 2023, logger | 4649.47 |   |   |   |   |   |   |
| 1983 higher by, ft | 0.5543 |   |   |   |   |   |   |
| Fall 1983 stood about half a foot above fall 2023. The spring 1983 peak was never measured but was probably higher than June 2023. This is the reason to hold Site B's spare airspace as reserve. |   |   |   |   |   |   |   |
| 1983-84 hand readings (Hollis &amp; Crane, File 82-40-7), depth to water in ft. Before PW-3 and PW-4 went into service on 19 March 1984. |   |   |   |   |   |   |   |
| Date | P-1 | P-2 | P-3 | P-4 | P-5 | P-6 |   |
| 1983-10-18 | 33.42 | 12.28 | 65.11 | 36.09 | 37.97 | 52.25 |   |
| 1983-12-14 | 33.96 | 12.52 | 65.41 | 36.61 | 38.44 | 52.71 |   |
| 1984-02-22 | 34.21 | 12.65 | 65.56 | 36.88 | 38.72 | 53 |   |
| Same readings as elevations, ft NAVD 88 (1982 casing heights) |   |   |   |   |   |   |   |
| 1983-10-18 | 4649.49 | 4633.42 | 4663.97 | 4650.97 | 4652.07 | 4659.4 |   |
| 1983-12-14 | 4648.95 | 4633.18 | 4663.67 | 4650.45 | 4651.6 | 4658.94 |   |
| 1984-02-22 | 4648.7 | 4633.05 | 4663.52 | 4650.18 | 4651.32 | 4658.65 |   |

**Sheet: Wells**

| Wells and piezometers on one coordinate system and one datum |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| SPCS Utah Central NAD 83, US ft; NAVD 88. P-1 to P-6 converted with the Grid\_datum tab. Source values kept in the grey columns. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Installed | Depth zone | Easting SPCS | Northing SPCS | Ground NAVD 88 | Casing today NAVD 88 | Depth (ft bgs) | Screen top elev | Screen bottom elev | Latest level 5 May 2026 | Highest hand reading | June 2023 peak (est.) | Source E | Source N | Source coordinates |
| MW-101 | 2015-10-06 | Shallow | 1338000 | 6897900 | 4680.96 | 4683.02 | 45 | 4657.96 | 4637.96 | 4648.22 | 4651.02 | 4654.67 | 1338000 | 6897900 | SPCS Central, NAVD 88 |
| MW-102 | 2015-10-08 | Shallow | 1340200 | 6898900 | 4698.41 | 4701.39 | 55 | 4665.41 | 4645.41 | 4656.56 | 4658.93 | 4662.04 | 1340200 | 6898900 | SPCS Central, NAVD 88 |
| MW-103 | 2015-10-13 | Shallow | 1334800 | 6895600 | 4654.04 | 4657.67 | 33 | 4643.04 | 4623.04 | 4635.4 | 4637.36 | 4639.92 | 1334800 | 6895600 | SPCS Central, NAVD 88 |
| MW-201 | 2024-10-08 | Shallow | 1335900 | 6901100 | 4667.21 | 4669.82 | 38 | 4651.21 | 4631.21 | 4642.81 | 4643.86 | 4648.62 | 1335900 | 6901100 | SPCS Central, NAVD 88 |
| MW-202 | 2024-10-10 | Shallow | 1337800 | 6901050 | 4681.37 | 4683.73 | 45 | 4658.37 | 4638.37 | 4649.37 | 4650.43 | 4655.28 | 1337800 | 6901050 | SPCS Central, NAVD 88 |
| MW-203 | 2024-10-15 | Shallow | 1335900 | 6899300 | 4666.25 | 4668.7 | 38 | 4650.25 | 4630.25 | 4641.61 | 4642.69 | 4647.46 | 1335900 | 6899300 | SPCS Central, NAVD 88 |
| MW-204 | 2024-10-17 | Deep | 1335916 | 6899312 | 4666.08 | 4668.77 | 125 | 4554.08 | 4544.08 | 4634.64 | 4635.23 | 4637.89 | 1335916 | 6899312 | SPCS Central, NAVD 88 |
| MW-205 | 2024-10-22 | Shallow | 1337750 | 6899300 | 4680.9 | 4683.23 | 46 | 4656.9 | 4636.9 | 4648.13 | 4649.21 | 4654.11 | 1337750 | 6899300 | SPCS Central, NAVD 88 |
| MW-206 | 2024-10-24 | Shallow | 1336850 | 6900200 | 4675.93 | 4679.02 | 43 | 4654.93 | 4634.93 | 4645.54 | 4646.6 | 4651.45 | 1336850 | 6900200 | SPCS Central, NAVD 88 |
| MW-301 | 2015-10-20 | Shallow | 1339060 | 6896650 | 4687.53 | 4690.26 | 49 | 4660.53 | 4640.53 | 4650.01 | 4652.68 | 4656.19 | 1339060 | 6896650 | SPCS Central, NAVD 88 |
| MW-302 | 2015-10-22 | Shallow | 1339300 | 6894850 | 4688.18 | 4691.21 | 55 | 4660.18 | 4635.18 | 4645.7 | 4649.78 | 4651.87 | 1339300 | 6894850 | SPCS Central, NAVD 88 |
| MW-303 | 2015-10-27 | Shallow | 1341000 | 6894600 | 4709.14 | 4711.83 | 70 | 4666.14 | 4641.14 | 4652.82 | 4656.13 | 4658.82 | 1341000 | 6894600 | SPCS Central, NAVD 88 |
| MW-304 | 2015-10-29 | Shallow | 1340050 | 6895650 | 4693.76 | 4695.71 | 57 | 4663.76 | 4638.76 | 4651.01 | 4653.89 | 4657.04 | 1340050 | 6895650 | SPCS Central, NAVD 88 |
| MW-305 | 2015-11-03 | Deep | 1339314 | 6894862 | 4688.27 | 4691.34 | 135 | 4566.27 | 4556.27 | 4634.02 | 4643.78 | 4637.89 | 1339314 | 6894862 | SPCS Central, NAVD 88 |
| MW-401 | 2021-09-14 | Shallow | 1341560 | 6902540 | 4723.32 | 4725.84 | 76 | 4669.32 | 4649.32 | 4662.99 | 4664.39 | 4666.24 | 1341560 | 6902540 | SPCS Central, NAVD 88 |
| MW-402 | 2021-09-16 | Shallow | 1343400 | 6902500 | 4743.29 | 4746.19 | 90 | 4675.29 | 4655.29 | 4669.56 | 4670.89 | 4672.64 | 1343400 | 6902500 | SPCS Central, NAVD 88 |
| MW-403 | 2021-09-21 | Shallow | 1341600 | 6900760 | 4722.27 | 4724.92 | 76 | 4668.27 | 4648.27 | 4662.18 | 4663.61 | 4665.52 | 1341600 | 6900760 | SPCS Central, NAVD 88 |
| MW-404 | 2021-09-23 | Shallow | 1343350 | 6900800 | 4741.82 | 4744.92 | 89 | 4674.82 | 4654.82 | 4668.2 | 4669.57 | 4671.36 | 1343350 | 6900800 | SPCS Central, NAVD 88 |
| MW-501 | 2018-10-09 | Shallow | 1332060 | 6896080 | 4632.56 | 4634.48 | 24 | 4630.56 | 4610.56 | 4625.85 | 4627.12 | 4628.78 | 1332060 | 6896080 | SPCS Central, NAVD 88 |
| MW-502 | 2018-10-10 | Shallow | 1333940 | 6896060 | 4646.08 | 4648.49 | 30 | 4638.08 | 4618.08 | 4632.47 | 4633.75 | 4635.44 | 1333940 | 6896060 | SPCS Central, NAVD 88 |
| MW-503 | 2018-10-11 | Shallow | 1332080 | 6897880 | 4633.29 | 4635.42 | 24 | 4631.29 | 4611.29 | 4627.09 | 4628.34 | 4629.94 | 1332080 | 6897880 | SPCS Central, NAVD 88 |
| MW-504 | 2018-10-16 | Shallow | 1333900 | 6897900 | 4646.89 | 4649.47 | 30 | 4638.89 | 4618.89 | 4633.53 | 4634.83 | 4636.55 | 1333900 | 6897900 | SPCS Central, NAVD 88 |
| MW-505 | 2018-10-17 | Deep | 1332074 | 6896094 | 4632.15 | 4634.06 | 85 | 4560.15 | 4550.15 | 4628.3 | 4629.28 | 4630.57 | 1332074 | 6896094 | SPCS Central, NAVD 88 |
| P-1 | 1982-07-20 | Shallow | 1,337,899.99 | 6,897,399.99 | 4680.89 | 4684.26 | 46 | 4656.89 | 4636.89 | 4647.69 | 4650.51 | 4654.13 | 9450.2 | 10194.3 | Plant grid, NGVD 29 |
| P-2 | 1982-07-22 | Shallow | 1,333,500.01 | 6,898,600.01 | 4643.08 | 4645.7 | 26 | 4639.08 | 4619.08 | 4632.52 | 4633.96 | 4635.79 | 4899.3 | 10493 | Plant grid, NGVD 29 |
| P-3 | 1982-07-27 | Shallow | 1,342,049.97 | 6,899,499.96 | 4726.76 | 4729.08 | 79 | 4669.76 | 4649.76 | 4663 | 4664.52 | 4666.51 | 13098.2 | 13079.5 | Plant grid, NGVD 29 |
| P-4 | 1982-08-03 | Shallow | 1,338,599.99 | 6,895,900.02 | 4684.2 | 4687.06 | 48 | 4658.2 | 4638.2 | 4647.04 | 4649.71 | 4653.25 | 10435.2 | 8864 | Plant grid, NGVD 29 |
| P-5 | 1982-08-05 | Shallow | 1,339,150.04 | 6,894,599.96 | 4687.28 | 4689.22 | 55 | 4659.28 | 4634.28 | 4644.37 | 4648.82 | 4650.49 | 11233.4 | 7699.7 | Plant grid, NGVD 29 |
| P-6 | 1982-08-10 | Shallow | 1,340,900.04 | 6,896,699.91 | 4708.86 | 4711.65 | 64 | 4666.86 | 4646.86 | 4656.85 | 4659.45 | 4662.87 | 12529.6 | 10106.4 | Plant grid, NGVD 29 |
| Plant supply wells (no surveyed elevation in the folder) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Well | Drilled | In service | Easting SPCS | Northing SPCS | Screen top (ft bgs) | Screen bottom (ft bgs) | Rate (gpm) | Status |   |   |   |   |   |   |   |
| PW-3 | Nov 1982 | 19 Mar 1984 | 1339500 | 6893700 | 165 | 390 | 470 | Off December 2034 |   |   |   |   |   |   |   |
| PW-4 | Jan 1983 | 19 Mar 1984 | 1339700 | 6893700 | 170 | 410 | 450 | Off December 2034 |   |   |   |   |   |   |   |
| Hand readings MW-305 and the Section 16 wells in May 2024 were taken with PW-3 and PW-4 off. Wells keep their own elevations; ground at P-1 was raised with the access road in 2018 and may no longer match the 1982 ground survey. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Grid\_datum**

| Plant grid to SPCS, and NGVD 29 to NAVD 88 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Best-fit shift, rotation and scale through the five monuments occupied on 22 September 2015. |   |   |   |   |   |   |   |   |   |
| Monument | Plant E | Plant N | Elev NGVD 29 | SPCS E | SPCS N | Elev NAVD 88 | Misfit E (ft) | Misfit N (ft) | Datum shift (ft) |
| CF-1 | 10000 | 9999.98 | 4680.56 | 1338400 | 6897100 | 4683.95 | 0.0292 | -0.0436 | 3.39 |
| CF-2 | 12297.6 | 10845.1 | 4704.93 | 1340820 | 6897470 | 4708.35 | -0.0433 | 0.0104 | 3.42 |
| CF-3 | 8277.64 | 12496.8 | 4674.47 | 1337210 | 6899890 | 4677.91 | 0.0195 | 0.0201 | 3.44 |
| CF-4 | 6248.58 | 8124.44 | 4646.8 | 1334350 | 6896010 | 4650.19 | -0.0203 | 0.0006 | 3.39 |
| CF-5 | 12032.3 | 7484.71 | 4688.39 | 1339890 | 6894230 | 4691.83 | 0.015 | 0.0125 | 3.44 |
| Fit |   |   |   |   |   |   |   |   |   |
| Mean plant E | 9771.22 |   |   |   |   |   |   |   |   |
| Mean plant N | 9790.2 |   |   |   |   |   |   |   |   |
| Mean SPCS E | 1338134 |   |   |   |   |   |   |   |   |
| Mean SPCS N | 6896940 |   |   |   |   |   |   |   |   |
| a = scale x cos(rotation) | 0.9799 |   |   |   |   |   |   |   |   |
| b = scale x sin(rotation) | -0.1994 |   |   |   |   |   |   |   |   |
| Scale | 1 |   |   |   |   |   |   |   |   |
| Rotation, degrees | -11.5002 |   |   |   |   |   |   |   |   |
| Datum shift used (mean of 5), ft | 3.416 |   |   |   |   |   |   |   |   |
| Largest horizontal misfit, ft | 0.0436 |   |   |   |   |   |   |   |   |
| SPCS E = a x (plant E - mean plant E) - b x (plant N - mean plant N) + mean SPCS E.   SPCS N = b x (plant E - mean plant E) + a x (plant N - mean plant N) + mean SPCS N. |   |   |   |   |   |   |   |   |   |
| The five monuments fit within 0.05 ft horizontally and the datum shift varies by only 0.05 ft between them, so one mean shift is used for all six piezometers. |   |   |   |   |   |   |   |   |   |

**Sheet: TOC\_history**

| Top of casing in force at each date |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Three wells changed height (MW-103, P-1, P-5). Each reading uses the casing height in force that day. |   |   |   |   |   |   |   |
| Well | In force from | In force until | Casing elev, source | Source datum | Shift to NAVD 88 | Casing elev NAVD 88 | Reason |
| MW-101 | 2015-10-06 | 2099-12-31 | 4683.02 | NAVD 88 | 0 | 4683.02 | As built |
| MW-102 | 2015-10-08 | 2099-12-31 | 4701.39 | NAVD 88 | 0 | 4701.39 | As built |
| MW-103 | 2015-10-13 | 2020-09-09 | 4657.03 | NAVD 88 | 0 | 4657.03 | As built |
| MW-103 | 2020-09-09 | 2099-12-31 | 4657.67 | NAVD 88 | 0 | 4657.67 | Riser extended, snowdrift |
| MW-201 | 2024-10-08 | 2099-12-31 | 4669.82 | NAVD 88 | 0 | 4669.82 | As built |
| MW-202 | 2024-10-10 | 2099-12-31 | 4683.73 | NAVD 88 | 0 | 4683.73 | As built |
| MW-203 | 2024-10-15 | 2099-12-31 | 4668.7 | NAVD 88 | 0 | 4668.7 | As built |
| MW-204 | 2024-10-17 | 2099-12-31 | 4668.77 | NAVD 88 | 0 | 4668.77 | As built |
| MW-205 | 2024-10-22 | 2099-12-31 | 4683.23 | NAVD 88 | 0 | 4683.23 | As built |
| MW-206 | 2024-10-24 | 2099-12-31 | 4679.02 | NAVD 88 | 0 | 4679.02 | As built |
| MW-301 | 2015-10-20 | 2099-12-31 | 4690.26 | NAVD 88 | 0 | 4690.26 | As built |
| MW-302 | 2015-10-22 | 2099-12-31 | 4691.21 | NAVD 88 | 0 | 4691.21 | As built |
| MW-303 | 2015-10-27 | 2099-12-31 | 4711.83 | NAVD 88 | 0 | 4711.83 | As built |
| MW-304 | 2015-10-29 | 2099-12-31 | 4695.71 | NAVD 88 | 0 | 4695.71 | As built |
| MW-305 | 2015-11-03 | 2099-12-31 | 4691.34 | NAVD 88 | 0 | 4691.34 | As built |
| MW-401 | 2021-09-14 | 2099-12-31 | 4725.84 | NAVD 88 | 0 | 4725.84 | As built |
| MW-402 | 2021-09-16 | 2099-12-31 | 4746.19 | NAVD 88 | 0 | 4746.19 | As built |
| MW-403 | 2021-09-21 | 2099-12-31 | 4724.92 | NAVD 88 | 0 | 4724.92 | As built |
| MW-404 | 2021-09-23 | 2099-12-31 | 4744.92 | NAVD 88 | 0 | 4744.92 | As built |
| MW-501 | 2018-10-09 | 2099-12-31 | 4634.48 | NAVD 88 | 0 | 4634.48 | As built |
| MW-502 | 2018-10-10 | 2099-12-31 | 4648.49 | NAVD 88 | 0 | 4648.49 | As built |
| MW-503 | 2018-10-11 | 2099-12-31 | 4635.42 | NAVD 88 | 0 | 4635.42 | As built |
| MW-504 | 2018-10-16 | 2099-12-31 | 4649.47 | NAVD 88 | 0 | 4649.47 | As built |
| MW-505 | 2018-10-17 | 2099-12-31 | 4634.06 | NAVD 88 | 0 | 4634.06 | As built |
| P-1 | 1982-07-20 | 2018-08-21 | 4679.49 | NGVD 29 | 3.416 | 4682.91 | As built |
| P-1 | 2018-08-21 | 2099-12-31 | 4680.84 | NGVD 29 | 3.416 | 4684.26 | Riser extended, road raise |
| P-2 | 1982-07-22 | 2099-12-31 | 4642.28 | NGVD 29 | 3.416 | 4645.7 | As built |
| P-3 | 1982-07-27 | 2099-12-31 | 4725.66 | NGVD 29 | 3.416 | 4729.08 | As built |
| P-4 | 1982-08-03 | 2099-12-31 | 4683.64 | NGVD 29 | 3.416 | 4687.06 | As built |
| P-5 | 1982-08-05 | 2021-06-15 | 4686.62 | NGVD 29 | 3.416 | 4690.04 | As built |
| P-5 | 2021-06-15 | 2099-12-31 | 4685.8 | NGVD 29 | 3.416 | 4689.22 | Cut square after damage |
| P-6 | 1982-08-10 | 2099-12-31 | 4708.23 | NGVD 29 | 3.416 | 4711.65 | As built |

**Sheet: Faults**

| Fault setbacks |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| 257.62: 200 ft from the outermost damage zone of a fault that has moved in Holocene time (the last 11,700 years). |   |   |   |   |   |   |   |   |   |   |
| 1. Has each fault moved in the last 11,700 years? |   |   |   |   |   |   |   |   |   |   |
| Trench / unit | Lab no. | 14C age (yr BP) | +/- | Calendar age, about (yr BP), young | Calendar age, about (yr BP), old | Relation to the fault |   |   |   |   |
| T-1 / unit 5 (fault F1) | WB-61204 | 4050 | 30 | 4420 | 4790 | Not cut. Buries the fault. |   |   |   |   |
| T-1 / unit 4, top | WB-61205 | 6180 | 30 | 6980 | 7170 | Cut by every structure in the trench. |   |   |   |   |
| T-1 / unit 4, middle | WB-61206 | 7940 | 35 | 8640 | 8990 | Cut. |   |   |   |   |
| T-2 / unit 6 (fault F2) | WB-61209 | 8940 | 35 | 9920 | 10210 | Not cut. |   |   |   |   |
| T-2 / unit 5, top | WB-61210 | 10380 | 45 | 12000 | 12480 | Not cut. Drapes the scarp, unbroken from 0+31 to 1+18. |   |   |   |   |
| T-2 / unit 5, base | WB-61211 | 10450 | 40 | 12100 | 12620 | Not cut. Oldest unbroken layer with a date. |   |   |   |   |
| T-2 / unit 3, shell | WB-61213 | 14900 | 60 | 18000 | 18300 | Cut. Shell dates can read too old; this does not affect the call. |   |   |   |   |
| F1: last moved between about | 4420 | and | 7170 | years ago | Holocene: setback applies |   |   |   |   |   |
| F2: last moved more than about | 12100 | years ago |   |   | Not Holocene: setback does not apply |   |   |   |   |   |
| Radiocarbon years are not calendar years. 11,700 calendar years is roughly 10,100 radiocarbon years, so 10,450 radiocarbon years is older than the limit even though the raw number looks younger. The calendar ranges here are approximate readings of the published calibration and must be replaced by … |   |   |   |   |   |   |   |   |   |   |
| 2. Width of the damage zone beyond the main trace (trench stations, ft) |   |   |   |   |   |   |   |   |   |   |
| Fault | Westernmost | Main trace | Easternmost | West side width | East side width |   |   |   |   |   |
| F1 (T-1) | 69 | 142 | 155 | 73 | 13 |   |   |   |   |   |
| F2 (T-2) | 66 | 88 | 97 | 22 | 9 |   |   |   |   |   |
| 3. Distance from each footprint to each fault |   |   |   |   |   |   |   |   |   |   |
| Pair | Corner E | Corner N | Trace point 1 E | Trace point 1 N | Trace point 2 E | Trace point 2 N | Position on segment (0 to 1) | Corner to main trace (ft) | Damage zone width (ft) | Edge to damage zone (ft) |
| A to F1 | 1341500 | 6900700 | 1340960 | 6899500 | 1340840 | 6901300 | 0.6438 | 618.627 | 13 | 605.627 |
| B to F1 | 1337850 | 6901150 | 1340840 | 6901300 | 1340560 | 6903900 | 0.0654 | 2988.87 | 73 | 2915.87 |
| C to F1 | 1341050 | 6896600 | 1341288 | 6896600 | 1340960 | 6899500 | 0.0092 | 236.492 | 73 | 163.492 |
| D to F1 | 1334000 | 6897950 | 1341288 | 6896600 | 1340960 | 6899500 | 0.7403 | 7090.1 | 73 | 7017.1 |
| B to F2 | 1337850 | 6901150 | 1337960 | 6901150 | 1337900 | 6902700 | 0.0027 | 109.918 | 22 | 87.9177 |
| B to F2, south corner | 1337850 | 6899250 | 1337962 | 6899250 | 1337960 | 6901150 | 0.0001 | 112 | 22 | 89.9999 |
| C to F2 | 1339050 | 6896600 | 1337975 | 6897700 | 1337962 | 6899250 | 0 | 1538.06 | 9 | 1529.06 |
| 4. How far the east edge has to come in |   |   |   |   |   |   |   |   |   |   |
| Case | Setback (ft) | Shortfall (ft) | Edge slope factor | Edge moves in (ft) | New east edge E | Area lost (ac) |   |   |   |   |
| C, setback from F1 (required) | 200 | 36.5078 | 0.9937 | 37 | 1341013 | 1.6139 |   |   |   |   |
| B, setback from F2 (only if F2 proved Holocene) | 200 | 112.082 | 0.9993 | 113 | 1337737 | 4.9288 |   |   |   |   |
| The Site C setback is measured from the zone logged in T-1, which is 90 ft north of the closest corner. Nobody has logged the zone farther south along C. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Wetlands**

| Wetland overlap, Site D |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Area of delineated wetland WL-3 inside the Site D limit of liner. |   |   |   |   |   |   |
| Corners of the overlap (WL-3 clipped to the Site D edges) |   |   |   |   |   |   |
| Point | Easting | Northing | Cross product (ft2) | Ways to clear the wetland | Area lost (ft2) | Share of footprint |
| Site D north-west corner | 1332000 | 6897950 | -536611 | Pull west edge in to E 1,332,480 | 936000 | 0.24 |
| WL-3 crosses north edge | 1,332,275.19 | 6897950 | -228919 | Pull north edge down to N 6,897,190 | 1520000 | 0.3897 |
| WL-3 vertex | 1332370 | 6897790 | -282000 | Cut out only the overlap (least possible) | 284460 | 0.0729 |
| WL-3 vertex (farthest east) | 1332480 | 6897560 | 30000 |   |   |   |
| WL-3 vertex | 1332390 | 6897330 | 304500 |   |   |   |
| WL-3 vertex (farthest south) | 1332120 | 6897190 | 144109 |   |   |   |
| WL-3 crosses west edge | 1332000 | 6,897,200.91 | 0 |   |   |   |
| Overlap, ft2 | 284460 |   |   |   |   |   |
| Overlap, acres | 6.5303 |   |   |   |   |   |
| WL-3 is classed PEM1C, a seasonally flooded emergent wetland, delineated June 2025. WL-4 lies south-west of Site D and touches no footprint. No delineated wetland touches A, B or C. |   |   |   |   |   |   |

**Sheet: Seismic**

| Seismic impact zone |   |   |
|---|---|---|
| 257.63: peak acceleration with a 2% chance of being exceeded in 50 years, compared with 0.10 g. |   |   |
| Hazard run CF-H2, 11 February 2026. One grid point covers all four footprints. |   |   |
| PGA (g) | Yearly frequency, rock (Vs30 760) | Yearly frequency, soil (Vs30 260) |
| 0.005 | 0.043 | 0.0582 |
| 0.0075 | 0.0297 | 0.0414 |
| 0.01 | 0.0224 | 0.0319 |
| 0.015 | 0.0146 | 0.0215 |
| 0.02 | 0.0106 | 0.0159 |
| 0.03 | 0.0065 | 0.0101 |
| 0.04 | 0.0046 | 0.0072 |
| 0.05 | 0.0034 | 0.0055 |
| 0.075 | 0.002 | 0.0032 |
| 0.1 | 0.0013 | 0.0022 |
| 0.15 | 0.0007 | 0.0012 |
| 0.2 | 0.0004 | 0.0008 |
| 0.25 | 0.0003 | 0.0006 |
| 0.3 | 0.0002 | 0.0004 |
| 0.4 | 0.0001 | 0.0003 |
| 0.5 | 0.0001 | 0.0002 |
| 0.75 | 0 | 0.0001 |
| 1 | 0 | 0.0001 |
| 2% in 50 years as a yearly frequency | 0.0004 |   |
| PGA on rock, g (used for the rule) | 0.2119 |   |
| PGA on site soil, g (for design) | 0.3049 |   |
| Limit, g | 0.1 |   |
| All four footprints are in a seismic impact zone. The rule allows a landfill there if the liner, leachate system and surface water controls are shown to withstand this shaking. It is work for whichever site is chosen, and does not separate them. |   |   |

**Sheet: Soils**

| Soil that loses height when wetted, and what is left under each base |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Collapse index = (height before water - height after water) / initial height, at 4,180 psf. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Collapsible soil left under the base |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Boring | Footprint | Ground elev | Base of soft layer, ft bgs | Base of soft layer, elev | Bottom of liner here, as drawn | Bottom of liner here, proposed | Soft soil left, as drawn (ft) | Soft soil left, proposed (ft) | Highest collapse index | Settlement if wetted (ft), proposed |   |   |   |   |   |
| MW-401 | A | 4723.32 | 32.1 | 4691.22 | 4719.84 | 4719.84 | 28.62 | 28.62 | 0.098 | 2.3182 |   |   |   |   |   |
| MW-402 | A | 4743.29 | 32.2 | 4711.09 | 4734.4 | 4734.4 | 23.31 | 23.31 | 0.089 | 1.8415 |   |   |   |   |   |
| MW-403 | A | 4722.27 | 32 | 4690.27 | 4713.04 | 4713.04 | 22.77 | 22.77 | 0.107 | 1.9639 |   |   |   |   |   |
| MW-404 | A | 4741.82 | 32.1 | 4709.72 | 4727.2 | 4727.2 | 17.48 | 17.48 | 0.093 | 1.4217 |   |   |   |   |   |
| MW-201 | B | 4667.21 | 7.9 | 4659.31 | 4659.8 | 4663.3 | 0.49 | 3.99 | 0.011 | 0.0439 |   |   |   |   |   |
| MW-202 | B | 4681.37 | 6.5 | 4674.87 | 4674.8 | 4678.3 | 0 | 3.43 | no test | no test |   |   |   |   |   |
| MW-203 | B | 4666.25 | 6.1 | 4660.15 | 4652.6 | 4656.1 | 0 | 0 | 0.016 | 0 |   |   |   |   |   |
| MW-205 | B | 4680.9 | 7.2 | 4673.7 | 4667.4 | 4670.9 | 0 | 0 | no test | no test |   |   |   |   |   |
| MW-206 | B | 4675.93 | 7 | 4668.93 | 4663.8 | 4667.3 | 0 | 0 | 0.013 | 0 |   |   |   |   |   |
| MW-302 | C | 4688.18 | 4.9 | 4683.28 | 4662.6 | 4667.8 | 0 | 0 | 0.012 | 0 |   |   |   |   |   |
| MW-304 | C | 4693.76 | 5.1 | 4688.66 | 4671.8 | 4677 | 0 | 0 | no test | no test |   |   |   |   |   |
| Site A: average thickness of soft soil left under the liner, ft |   |   |   |   |   |   |   |   |   | 23.045 |   |   |   |   |   |
| Site A: volume to dig out to reach dense gravel, M cy (thickness x footprint) |   |   |   |   |   |   |   |   |   | 3.2434 |   |   |   |   |   |
| Site A: largest collapse index |   |   |   |   |   |   |   |   |   | 0.107 |   |   |   |   |   |
| Site B: largest collapse index |   |   |   |   |   |   |   |   |   | 0.016 |   |   |   |   |   |
| Site C: largest collapse index (includes MW-301, just outside the edge) |   |   |   |   |   |   |   |   |   | 0.012 |   |   |   |   |   |
| The test load (4,180 psf) is less than the average Site A fill would impose (about 65 ft thick, roughly 6,000 psf at 95 pcf, assumed), so actual settlement could be larger. Ground at B and C is firm below the surface silt: blow counts 24 to 41 in the B sand, 30 to 47 at C, 4 to 8 in the soft layer … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2. All laboratory results (Oquirrh Materials Testing) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Lab no. | Job | Boring | Depth (ft bgs) | Sample | USCS | Dry density (pcf) | Moisture (%) | LL | PI | Passing 200 (%) | Initial height (in) | Before water (in) | After water (in) | K vertical (cm/s) | Collapse index |
| CF-0001 | 24-207 | MW-201 | 4 | Ring | ML | 100.5 | 9.1 | 29 | 5 | 80 | 1 | 0.9812 | 0.9702 |   | 0.011 |
| CF-0002 | 24-207 | MW-201 | 32 | SPT/bulk | SM | 103.6 | 22.8 | NP | NP | 20 |   |   |   |   |   |
| CF-0003 | 24-207 | MW-201 | 37 | SPT/bulk | SM | 105.8 | 21 | NP | NP | 31 |   |   |   |   |   |
| CF-0004 | 24-207 | MW-202 | 37 | SPT/bulk | SM | 108 | 19.7 | NP | NP | 25 |   |   |   |   |   |
| CF-0005 | 24-207 | MW-202 | 42 | SPT/bulk | SM | 107.3 | 20.2 | NP | NP | 21 |   |   |   |   |   |
| CF-0006 | 24-207 | MW-203 | 4 | Ring | ML | 95.5 | 13.7 | 28 | 5 | 86 | 1 | 0.9835 | 0.9675 |   | 0.016 |
| CF-0007 | 24-207 | MW-203 | 7 | Shelby | CL | 99.7 | 20.6 | 36 | 17 | 96 |   |   |   | 0 |   |
| CF-0008 | 24-207 | MW-203 | 10 | Ring | CL | 104.9 | 20.6 | 37 | 20 | 95 | 1 | 0.9849 | 0.9819 | 0 | 0.003 |
| CF-0009 | 24-207 | MW-203 | 27 | SPT/bulk | SM | 103.7 | 22.1 | NP | NP | 25 |   |   |   |   |   |
| CF-0010 | 24-207 | MW-204 | 7 | SPT/bulk | ML | 98.6 | 13 | 27 | 4 | 89 |   |   |   |   |   |
| CF-0011 | 24-207 | MW-204 | 22 | SPT/bulk | SM | 108.6 | 9.6 | NP | NP | 25 |   |   |   |   |   |
| CF-0012 | 24-207 | MW-205 | 17 | SPT/bulk | SM | 109.2 | 6.3 | NP | NP | 21 |   |   |   |   |   |
| CF-0013 | 24-207 | MW-205 | 27 | SPT/bulk | SM | 106 | 11.1 | NP | NP | 28 |   |   |   |   |   |
| CF-0014 | 24-207 | MW-206 | 5 | Ring | ML | 98.1 | 9.1 | 29 | 3 | 87 | 1 | 0.9799 | 0.9669 |   | 0.013 |
| CF-0015 | 24-207 | MW-206 | 12 | Shelby | CL | 103 | 20.1 | 36 | 19 | 91 |   |   |   | 0 |   |
| CF-0016 | 24-207 | MW-206 | 22 | SPT/bulk | SM | 107.5 | 10 | NP | NP | 25 |   |   |   |   |   |
| CF-0017 | 15-094 | MW-301 | 4 | Ring | ML | 97.9 | 13.2 | 24 | 4 | 81 | 1 | 0.9828 | 0.9738 |   | 0.009 |
| CF-0018 | 15-094 | MW-301 | 17 | Shelby | CL | 103 | 20.9 | 43 | 24 | 90 |   |   |   | 0 |   |
| CF-0019 | 15-094 | MW-301 | 42 | SPT/bulk | SP-SM | 106.2 | 20.8 | NP | NP | 8 |   |   |   |   |   |
| CF-0020 | 15-094 | MW-302 | 5 | Ring | CL | 101.3 | 19.7 | 35 | 17 | 96 | 1 | 0.9823 | 0.9703 |   | 0.012 |
| CF-0021 | 15-094 | MW-302 | 37 | SPT/bulk | SP-SM | 106.1 | 8.1 | NP | NP | 9 |   |   |   |   |   |
| CF-0022 | 15-094 | MW-302 | 47 | SPT/bulk | SP-SM | 106 | 21.3 | NP | NP | 7 |   |   |   |   |   |
| CF-0023 | 15-094 | MW-303 | 7 | SPT/bulk | ML | 100.3 | 10.4 | 29 | 5 | 79 |   |   |   |   |   |
| CF-0024 | 15-094 | MW-303 | 27 | SPT/bulk | SP-SM | 111.3 | 6.6 | NP | NP | 9 |   |   |   |   |   |
| CF-0025 | 15-094 | MW-304 | 12 | Shelby | CL | 102.6 | 19.3 | 37 | 17 | 96 |   |   |   | 0 |   |
| CF-0026 | 15-094 | MW-304 | 52 | SPT/bulk | SP-SM | 108.9 | 19.4 | NP | NP | 7 |   |   |   |   |   |
| CF-0027 | 15-094 | MW-305 | 12 | Shelby | CL | 105.2 | 20.5 | 34 | 16 | 90 |   |   |   | 0 |   |
| CF-0028 | 15-094 | MW-305 | 122 | SPT/bulk | GP-GM | 125.6 | 12 | NP | NP | 7 |   |   |   |   |   |
| CF-0029 | 21-118 | MW-401 | 2.5 | SPT/bulk | SM | 105.8 | 4.4 | NP | NP | 27 |   |   |   |   |   |
| CF-0030 | 21-118 | MW-401 | 7 | Ring | ML/SM | 83.7 | 3.8 | NP | NP | 48 | 1 | 0.9768 | 0.8908 |   | 0.086 |
| CF-0031 | 21-118 | MW-401 | 14 | Ring | ML/SM | 82.7 | 6.6 | NP | NP | 51 | 1 | 0.9786 | 0.8806 |   | 0.098 |
| CF-0032 | 21-118 | MW-401 | 21 | Ring | ML/SM | 84.6 | 4.8 | NP | NP | 57 | 1 | 0.9773 | 0.9033 |   | 0.074 |
| CF-0033 | 21-118 | MW-401 | 28 | Ring | ML/SM | 84.8 | 4.5 | NP | NP | 54 | 1 | 0.9862 | 0.9202 |   | 0.066 |
| CF-0034 | 21-118 | MW-401 | 36 | Ring | GM | 122.2 | 5.8 | NP | NP | 14 | 1 | 0.9755 | 0.9715 |   | 0.004 |
| CF-0035 | 21-118 | MW-401 | 52 | SPT/bulk | SM | 110 | 5.3 | NP | NP | 20 |   |   |   |   |   |
| CF-0036 | 21-118 | MW-402 | 12 | Ring | ML/SM | 85.1 | 3.7 | NP | NP | 52 | 1 | 0.9777 | 0.9067 |   | 0.071 |
| CF-0037 | 21-118 | MW-402 | 18 | Ring | ML/SM | 83.8 | 3.6 | NP | NP | 51 | 1 | 0.9853 | 0.8963 |   | 0.089 |

… (27 more rows and more columns in the original file)

… (6 more sheets in the original file: Borings, WL\_matrix, Water\_levels, Loggers, Map\_hydrograph, Notes)

## Cricket\_Flat\_siting\_memo.docx

[Open the file](output/Cricket_Flat_siting_memo.docx) · Word document, 120 KB

**MEMO**

**To:** Leilani Matthews

**From:** Andre Sims

**Cc:** Joyce Ward, Chidi Anderson

**Date:** May 12, 2026

**Subject:** Cricket Flat ash landfill: which site to take to the siting committee on May 21

#### Recommendation

Take **Site B (Railroad)** forward, with the base at **elevation 4,657.5 ft**. That is 3.5 ft higher than Chidi drew it. The site still holds **8.36 million cubic yards**, against the 8.0 million we need.

B is the only site of the four that can meet the federal location rules and hold 8.0 million yards without rebuilding the ground under it. It depends on one thing we have not finished proving: that the fault beside it is old enough. I would spend the first Phase 2 money on that.

| **Site**       | **Base as drawn (ft)** | **Base needed (ft)** | **Space left (million yards)** | **Result**                                        |
|----------------|------------------------|----------------------|--------------------------------|---------------------------------------------------|
| A North Bench  | 4,714.0                | 4,714.0              | 9.10                           | Backup. The soil under it collapses when wet.     |
| **B Railroad** | **4,654.0**            | **4,657.5**          | **8.36**                       | **Recommended, once the fault age is confirmed.** |
| C Section 16   | 4,662.0                | 4,667.2              | 7.48                           | Too small after it is raised and trimmed.         |
| D West Flat    | 4,635.0                | 4,638.8              | 5.78                           | Partly on a wetland, and too small.               |

"Base" is the top of the plastic liner at the southwest corner of the floor, in feet above sea level (NAVD 88). Space left is after any raise and any edge we have to give up.

#### Why the bases moved

The bottom of the liner has to stay at least 5 ft above the highest groundwater. Chidi's grades were set from our quarterly hand readings, and those miss two things.

- **The spring 2023 high.** Our automatic recorders show groundwater peaked on June 4, 2023, about 3.5 ft above any hand reading that spring. The wells at Site B were drilled after that, so I worked out B's peak from a nearby well that tracks them closely.

- **The plant's own wells.** PW-3 and PW-4 have been pulling the water table down around Site C since 1984. They shut off in December 2034, and the landfill has to meet the rule for at least 30 years after it closes. The old sheet Joyce found records water levels before those wells started. It shows groundwater at Site C will come back up by about 5 ft. Site B is too far away to be affected.

#### Why not the others

- **Site C** has to go up 5.2 ft for the returning groundwater. It also has to give up 37 ft along its east side, because fault F1 has moved within the last 11,700 years and the rule wants 200 ft of clearance. That leaves it half a million yards short.

- **Site D** falls short at 7.60 million yards once the base is raised, before anything else. It also covers 6.5 acres of wetland. Pulling in the west edge to clear the wetland takes it down to 5.78.

- **Site A** has the most room and the deepest groundwater. Its problem is about 23 ft of dry, loose silt that would be left under the liner. In the lab it lost 6 to 11 percent of its height when wetted. That could drop the liner about 2 ft, unevenly. The fix is to dig out and replace roughly 3.2 million yards of soil. It is the fallback if B fails.

(picture: Plan of the four footprints, faults F1 and F2, the wetlands and the plant supply wells)

The four sites. The dotted line is the 200 ft clearance limit from fault F1.

#### What Phase 2 has to settle at Site B

1.  **The age of fault F2. Do this first.** F2 runs about 110 ft east of the site. A layer of old marsh mud lies unbroken across it, so it has not moved since that mud formed, roughly 12,100 to 12,600 years ago. The rule's cutoff is 11,700. That is a thin margin from one trench, and the ages still need Ingrid Edwards' final calibration. If F2 turns out to be younger, B loses 113 ft along its east side and drops to 7.89 million yards, just under what we need. Ask for her final ages and a second trench before the main drilling starts.

2.  **How high the water gets.** 4,657.5 meets the rule with no cushion, and the 2023 level at B is worked out, not measured. 1983 was probably wetter. The base can rise another 2.5 ft, to 4,660.0, before B drops below 8.0 million. Please treat the extra 0.36 million yards as that reserve, not as spare space. Recorders in the B wells through next spring will test it.

3.  **The ground under the liner.** The few tests so far look good. Up to 4 ft of surface silt would stay under the north edge and may need to be stripped. We need more borings and strength tests.

4.  **Earthquake design.** All four sites are in an earthquake zone under the rule, so this did not affect the choice. The design has to show that the liner and drains can take the shaking.

#### What I need from you

Please take Site B to the committee on May 21 at 4,657.5 ft and 8.36 million yards, on the condition that the F2 age holds, and name Site A as the backup. I did not look at cost, permits, floodplain or endangered species. The numbers behind every call are in the workbook, Cricket_Flat_siting_data.xlsx.
