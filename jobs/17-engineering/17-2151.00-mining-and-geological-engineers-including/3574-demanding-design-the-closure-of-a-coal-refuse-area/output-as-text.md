# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## RA2\_closure\_calculations.xlsx

[Open the file](output/RA2_closure_calculations.xlsx) · Excel workbook, 2.1 MB

**Sheet: Summary**

| Kessler Fork Mine, Refuse Area 2: closure design calculations |   |   |   |
|---|---|---|---|
| Permit No. 188, Rev. 7. May 22, 2026. Blue on cream = input or measured value. Black = live formula. Volumes in cubic yards (cy) unless noted. |   |   |   |
| Where the gob goes |   |   |   |
| West Apron and East Pad gob removed | 108120 | cy | All to the Main Pile |
| Stained soil removed beneath it | 27963 | cy | 1 ft, handled as gob |
| Cell embankment cut to the Main Pile | 36539.8 | cy |   |
| Main Pile cut and re-placed | 92314.4 | cy |   |
| Main Pile volume at closure | 1,299,161.11 | cy |   |
| Volume closure error | 0 |   | Limit 1 percent |
| Soil |   |   |   |
| Subsoil needed | 216398 | cy placed |   |
| Topsoil needed | 80814.9 | cy placed |   |
| Subsoil margin | 0.0125 |   | Share of Borrow A left above shale, against demand |
| Topsoil margin | 0.0293 |   |   |
| Subsoil margin with treatment-cell clay in reserve | 0.111 |   | Only if the clay passes the lab |
| Water |   |   |   |
| Design flow | 200 | gpm |   |
| Vertical flow ponds | 1.76 | ac | S-1 only |
| Settling ponds | 0.908 | ac | S-1 and D-2 |
| Wetland | 0.43 | ac |   |
| Manganese bed | 0.954 | ac |   |
| Water surface used | 4.052 | ac | Allowed: 65 percent of 6.24 ac = 4.05 ac |
| Permit checks |   |   |   |
| 2.1 Outslopes 3H:1V or flatter | Yes |   | Drainage (2.3) was checked outside the workbook: no closed low spots outside the creek channel |
| 2.2 Finished surface at or below 454.0 | Yes |   |   |
| 2.4 No fine refuse dug | Yes |   |   |
| 3.1 Cover 4 ft at right angles | Yes |   |   |
| 4.1, 4.2 West Apron and East Pad at pre-refuse ground outside the swale | Yes |   |   |
| Gob balance within 1 percent | Yes |   |   |
| Soil movements close | Yes |   |   |
| Cell cover bearing factor 1.5 or more | Yes |   |   |
| Treatment fits the area | Yes |   |   |
| Vertical flow ponds large enough | Yes |   |   |
| Iron area large enough | Yes |   |   |
| Manganese bed large enough | Yes |   |   |
| Runs by gravity | Yes |   |   |

**Sheet: Inputs**

| Inputs and design rules |   |   |   |   |
|---|---|---|---|---|
| Every constant used on the other sheets, with where it came from. Names in column E of each row can be found with Formulas &gt; Name Manager. |   |   |   |   |
| Item | Value | Unit | Source or basis | Name |
| GRID AND GEOMETRY |   |   |   |   |
| Area represented by one survey point | 625 | sq ft | Hansen ground rule 5 (25 ft x 25 ft) | PT\_SF |
| Required cover thickness over coal waste | 4 | ft | Condition 3.1 and 62 Ill. Adm. Code 1816.83(c), at right angles to the surface. Code text is not in the folder; 4 ft is the value I hold it to | COVER\_FT |
| Topsoil part of the cover section | 8 | in | Condition 3.2 | TS\_IN |
| Maximum finished elevation | 454 | ft | Condition 2.2 | MAX\_EL |
| Steepest outslope allowed, run per 1 rise | 3 | H:1V | Condition 2.1 | MAX\_HV |
| Over-excavation where waste is removed | 1 | ft | Condition 4.1 | OX\_FT |
| Topsoil where waste is removed | 12 | in | Condition 4.2 | CLEAN\_TS\_IN |
| Topsoil on borrow area | 8 | in | Condition 4.3 | BA\_TS\_IN |
| Gob, placed volume per in-place volume | 1 | cy/cy | Hansen ground rule 2, also used for stained soil | GOB\_F |
| SOIL DENSITY (dry) |   |   |   |   |
| SS-1 in stockpile | 86 | pcf | Lab, Geotech tab | D\_SS1 |
| SP-1 in stockpile | 90 | pcf | Lab, Geotech tab | D\_SP1 |
| Borrow A below topsoil, in bank | 101 | pcf | Lab, Geotech tab | D\_BA |
| Subsoil as placed | 97 | pcf | Lab, Geotech tab; Soil Handling Plan March 2023 | P\_SUB |
| TS-1 in stockpile | 74 | pcf | Lab, Geotech tab | D\_TS1 |
| TS-2 in stockpile | 76 | pcf | Lab, Geotech tab | D\_TS2 |
| Borrow A topsoil, in bank | 80 | pcf | Lab, Geotech tab | D\_BAT |
| Topsoil as placed | 82 | pcf | Lab, Geotech tab; Soil Handling Plan March 2023 | P\_TS |
| Finished cover, moist unit weight | 114 | pcf | Lab, Geotech tab note | W\_COV |
| Coarse refuse, moist unit weight | 108 | pcf | Geotechnical report, section 3 | W\_GOB |
| Fine refuse, moist unit weight | 88.75 | pcf | Geotechnical report Table 2, average of 88, 89, 86, 92 | W\_FINE |
| SOIL VOLUMES AS THEY STAND |   |   |   |   |
| TS-1 | 52000 | cy | Soil inventory, 4/14/2026 survey | V\_TS1 |
| TS-2 | 24000 | cy | Soil inventory, 4/14/2026 survey | V\_TS2 |
| SS-1 | 68000 | cy | Soil inventory, 4/14/2026 survey | V\_SS1 |
| SP-1 | 82000 | cy | Soil inventory, 4/14/2026 survey | V\_SP1 |
| Borrow A dig area | 8.9 | ac | Soil inventory; average of top and bottom of the dig | A\_BA |
| HOT REFUSE |   |   |   |   |
| Center of provisional hot zone, E | 1800 | ft | Midpoint of B-4 and B-5 | HZ\_E |
| Center of provisional hot zone, N | 1525 | ft | Midpoint of B-4 and B-5 | HZ\_N |
| Radius of provisional hot zone | 180 | ft | Assumed: about 125 ft beyond each hot boring. To be replaced by the probe survey | HZ\_R |
| WATER |   |   |   |   |
| Load factor, gpm x mg/L to kg/day | 0.0055 |   | 3.7854 L/gal x 1440 min/day / 1,000,000 | KLOAD |
| Share of treatment area usable as water surface | 0.65 |   | Robinson ground rules | NET\_F |
| Treatment area, gross | 6.236 | ac | Measured from the drawing file (C-TREATMENT-AREA) | A\_GROSS |
| Iron removal rate | 20 | g/sq m/day | Usual rate for net alkaline water. 10 is the more cautious published rate; see the Treatment sheet for why 20 is used | R\_FE |
| Alkalinity made by a vertical flow pond | 25 | g/sq m/day | Low end of the usual 25 to 35 range, measured at the top of the compost | R\_VFP |
| Highest gross acidity loading on the vertical flow ponds | 35 | g/sq m/day | Upper end of the same range, used as a second check | R\_VFPMAX |
| Manganese removal rate, upper working limit | 1 | g/sq m/day | Usual range 0.5 to 1.0 once iron is gone and water is net alkaline | R\_MN |
| Alkalinity to leave in the blended water | 50 | mg/L CaCO3 | Design margin, so alkalinity stays above acidity (Condition 5.1) | ALK\_RES |
| Monthly average limits: iron | 3.5 | mg/L | Condition 5.1 | L\_FE |
| Monthly average limits: manganese | 2 | mg/L | Condition 5.1 | L\_MN |
| Limestone purity | 0.9 | CaCO3 | Robinson ground rules | LS\_P |
| Limestone voids | 0.45 |   | Assumed for 1.5-inch stone | LS\_N |
| Limestone loose unit weight | 95 | pcf | Assumed for 1.5-inch stone | LS\_W |

**Sheet: Refuse**

| Refuse volumes: what is there, what moves and where it ends up |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| All volumes by the grid method: sum of thickness x 625 sq ft / 27. Gob and stained soil are one for one. |   |   |   |   |   |   |   |
| 1. Refuse in place, April 2026 |   |   |   |   |   |   |   |
| Area | Points | Acres | Volume in place | Over-excavated stained soil | Refuse cut | Refuse fill | Refuse left at closure |
| Main Pile | 1514 | 21.7229 | 1,126,531.02 | 0 | 92314.4 | 264944 | 1,299,161.11 |
| West Apron | 814 | 11.6793 | 69756.7 | 18842.6 | 69756.7 | 0 | 0 |
| East Pad | 394 | 5.6531 | 38363.7 | 9120.37 | 38363.7 | 0 | 0 |
| Slurry Cell, fine refuse | 829 | 11.8945 | 304269 | 0 | 0 | 0 | 304269 |
| Slurry Cell, embankment | 332 | 4.7635 | 107177 | 0 | 36539.8 | 0 | 70637.3 |
| Total | 3883 | 55.7134 | 1,646,097.92 | 27963 | 236975 | 264944 | 1,674,067.82 |
| Four areas are treated as coal waste because Condition 1.1 says all four contain it. That includes the cell embankment. |   |   |   |   |   |   |   |
| 2. Main Pile: does it all fit? |   |   |   |   |   |   |   |
| Main Pile in place |   |   | 1,126,531.02 |   |   |   |   |
| West Apron gob brought in |   |   | 69756.7 |   |   |   |   |
| West Apron stained soil brought in |   |   | 18842.6 |   |   |   |   |
| East Pad gob brought in |   |   | 38363.7 |   |   |   |   |
| East Pad stained soil brought in |   |   | 9120.37 |   |   |   |   |
| Cell embankment, cut to 3H:1V or flatter and lowered on the south and west |   |   | 36539.8 |   |   |   |   |
| Volume to be held |   |   | 1,299,154.17 |   |   |   |   |
| Volume under the design TOP\_REFUSE surface |   |   | 1,299,161.11 |   |   |   |   |
| Difference (surface minus needed) |   |   | 6.9444 |   |   |   |   |
| Difference as percent of gob placed |   |   | 0 | Limit is 1 percent (Hansen rule 5) |   |   |   |
| Gob brought in from outside the Main Pile |   |   | 172623 |   |   |   |   |
| Main Pile cut and re-placed within itself |   |   | 92314.4 |   |   |   |   |
| Total refuse to be moved |   |   | 264938 |   |   |   |   |
| 3. Shape of the design surface and permit checks |   |   |   |   |   |   |   |
| Check |   |   | Result | Limit | Meets? |   |   |
| Highest point of TOP\_REFUSE (ft) |   |   | 449.5 |   |   |   |   |
| Highest point of FINISHED on the refuse (ft) |   |   | 453.51 | 454 | Yes |   |   |
| Steepest facet on the cover, 25-ft grid (rise/run) |   |   | 0.3332 | 0.3333 | Yes |   |   |
| Steepest slope, as run per 1 rise |   |   | 3.0013 | 3 | Yes |   |   |
| Thinnest cover at right angles to the surface (ft) |   |   | 4.002 | 4 | Yes |   |   |
| Fine refuse excavated (cy) |   |   | 0 | 0 | Yes |   |   |
| Design outslope (H:1V) |   |   | 3.15 |   |   |   |   |
| Crown slope on top of the Main Pile |   |   | 0.0267 |   |   |   |   |
| How TOP\_REFUSE was set on the Main Pile. The toe stays on the April 2026 refuse limit. From the toe the surface rises at 3.15H:1V. Corners are rounded so no corner is steeper than 3H:1V. |   |   |   |   |   |   |   |
| Above the outslopes is a crown. Its ridge runs from E 1150, N 1000 to E 1650, N 1250 at elevation 449.5 and falls away in every direction at the crown slope above. The crown slope was solved so that the volume held equals the volume needed. |   |   |   |   |   |   |   |
| On the cell, TOP\_REFUSE over the fine refuse is the existing surface (nothing dug, no gob added). The embankment outslope is cut back from its toe at 3.15H:1V. On the south and west sides its top is lowered so it falls away from the edge of the fine refuse at 4 percent. |   |   |   |   |   |   |   |
| FINISHED is TOP\_REFUSE plus cover. Past the toe the cover runs down at the same 3.15H:1V until it meets natural ground, about 13 ft out. The shortest distance from every refuse point to the finished surface was also checked in three dimensions outside the workbook: none is under 4.0 ft. |   |   |   |   |   |   |   |
| 4. Survey thickness against the 2025 borings |   |   |   |   |   |   |   |
| Boring | E | N | Boring thickness (ft) | Survey thickness (ft) | Difference (ft) |   |   |
| B-1 | 1150 | 1000 | 40.7 | 40.67 | -0.03 |   |   |
| B-2 | 1450 | 900 | 32.9 | 32.94 | 0.04 |   |   |
| B-3 | 1600 | 1250 | 59.6 | 59.65 | 0.05 |   |   |
| B-4 | 1750 | 1550 | 32.5 | 32.46 | -0.04 |   |   |
| B-5 | 1850 | 1500 | 30.6 | 30.64 | 0.04 |   |   |
| B-6 | 1300 | 1400 | 25 | 24.98 | -0.02 |   |   |
| B-7 | 500 | 1000 | 3.2 | 3.19 | -0.01 |   |   |
| B-8 | 550 | 1350 | 5.4 | 5.44 | 0.04 |   |   |
| B-9 | 700 | 1550 | 3.6 | 3.61 | 0.01 |   |   |
| B-10 | 2200 | 1250 | 4.2 | 4.16 | -0.04 |   |   |
| B-11 | 2325 | 1500 | 4.7 | 4.74 | 0.04 |   |   |
| V-1 | 1200 | 1900 | 13.5 | 13.46 | -0.04 |   |   |
| V-2 | 1700 | 1850 | 17.9 | 17.86 | -0.04 |   |   |
| V-3 | 1350 | 2175 | 14.7 | 14.68 | -0.02 |   |   |
| V-4 | 1800 | 2150 | 17.9 | 17.9 | 0 |   |   |
| 5. Heated refuse at B-4 and B-5 (provisional extent) |   |   |   |   |   |   |   |
| Item |   |   | Value | Unit |   |   |   |
| Hottest reading, B-4 at 20 ft |   |   | 171 | deg F |   |   |   |
| Hottest reading, B-5 at 20 ft |   |   | 166 | deg F |   |   |   |

… (6 more rows in the original file)

**Sheet: Soil\_Suitability**

| Which soils can go over coal waste |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| The lab screen uses total sulfur. Only pyritic sulfur makes acid, and only carbonate (not siderite) neutralizes it. This sheet redoes the screen on that basis. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample | Source | Paste pH | Total S (%) | Pyritic S (%) | Sulfate S (%) | NP, lab (t/1000 t) | Calcite (%) | Dolomite (%) | Siderite (%) | NP from carbonate | NNP, lab (total S) | NNP, corrected | Lab screen | Use as cover? |
| SP1-1 | SP-1 spoil stockpile | 6.9 | 0.86 | 0.06 | 0.77 | 19.6 | 1.9 | 0.1 | 0 | 19.6 | -7.275 | 17.725 | POTENTIALLY TOXIC | Yes |
| SP1-2 | SP-1 spoil stockpile | 7.1 | 0.92 | 0.07 | 0.81 | 21.4 |   |   |   | 21.4 | -7.35 | 19.2125 | POTENTIALLY TOXIC | Yes |
| SP1-3 | SP-1 spoil stockpile | 7 | 0.81 | 0.05 | 0.73 | 18.2 |   |   |   | 18.2 | -7.1125 | 16.6375 | POTENTIALLY TOXIC | Yes |
| SP1-4 | SP-1 spoil stockpile | 6.8 | 0.98 | 0.09 | 0.85 | 20.9 | 2 | 0.1 | 0 | 20.9 | -9.725 | 18.0875 | POTENTIALLY TOXIC | Yes |
| SP1-5 | SP-1 spoil stockpile | 7.2 | 0.89 | 0.04 | 0.82 | 22.3 | 2.2 | 0 | 0 | 22 | -5.5125 | 20.75 | POTENTIALLY TOXIC | Yes |
| SP1-6 | SP-1 spoil stockpile | 7 | 0.84 | 0.06 | 0.75 | 18.8 |   |   |   | 18.8 | -7.45 | 16.925 | POTENTIALLY TOXIC | Yes |
| BB-1 | Borrow B shale bench | 7.5 | 0.98 | 0.89 | 0.04 | 44.1 | 0.5 | 0.2 | 7.6 | 7.172 | 13.475 | -20.6405 | PASS | NO |
| BB-2 | Borrow B shale bench | 7.4 | 1.05 | 0.96 | 0.04 | 47.3 |   |   |   | 7.6935 | 14.4875 | -22.3065 | PASS | NO |
| BB-3 | Borrow B shale bench | 7.6 | 1.12 | 1.02 | 0.05 | 49 | 0.6 | 0.2 | 8.3 | 8.172 | 14 | -23.703 | PASS | NO |
| BB-4 | Borrow B shale bench | 7.3 | 1.21 | 1.1 | 0.05 | 52.2 | 0.4 | 0.3 | 8.8 | 7.258 | 14.3875 | -27.117 | PASS | NO |
| BB-5 | Borrow B shale bench | 7.5 | 0.96 | 0.87 | 0.04 | 43.2 |   |   |   | 7.6935 | 13.2 | -19.494 | PASS | NO |
| BB-6 | Borrow B shale bench | 7.4 | 1.08 | 0.98 | 0.05 | 48.4 | 0.6 | 0.2 | 8.1 | 8.172 | 14.65 | -22.453 | PASS | NO |
| BB-W1 | Borrow B, weathered outcrop face | 3.6 | 0.62 | 0.17 | 0.41 | 0.6 |   |   |   | 0.6 | -18.775 | -4.7125 | POTENTIALLY TOXIC | NO |
| BA-1 | Borrow A brown till/loess | 6.2 | 0.02 | 0.01 | 0 | 6.1 |   |   |   | 6.1 | 5.475 | 5.7875 | PASS | Yes |
| BA-2 | Borrow A brown till/loess | 6.6 | 0.02 | 0.01 | 0 | 9.8 |   |   |   | 9.8 | 9.175 | 9.4875 | PASS | Yes |
| BA-3 | Borrow A brown till/loess | 6 | 0.03 | 0.01 | 0 | 5.2 |   |   |   | 5.2 | 4.2625 | 4.8875 | PASS | Yes |
| BA-4 | Borrow A brown till/loess | 6.8 | 0.02 | 0.01 | 0 | 14.5 |   |   |   | 14.5 | 13.875 | 14.1875 | PASS | Yes |
| BA-5 | Borrow A brown till/loess | 6.4 | 0.01 | 0.01 | 0 | 7.7 |   |   |   | 7.7 | 7.3875 | 7.3875 | PASS | Yes |
| BA-6 | Borrow A brown till/loess | 6.7 | 0.02 | 0.01 | 0 | 12.3 |   |   |   | 12.3 | 11.675 | 11.9875 | PASS | Yes |
| SS1-1 | SS-1 subsoil stockpile | 6.1 | 0.03 | 0.01 | 0.01 | 5.5 |   |   |   | 5.5 | 4.5625 | 5.1875 | PASS | Yes |
| SS1-2 | SS-1 subsoil stockpile | 6.3 | 0.03 | 0.01 | 0.01 | 6.8 |   |   |   | 6.8 | 5.8625 | 6.4875 | PASS | Yes |
| SS1-3 | SS-1 subsoil stockpile | 6 | 0.03 | 0.01 | 0.01 | 5.1 |   |   |   | 5.1 | 4.1625 | 4.7875 | PASS | Yes |
| SS1-4 | SS-1 subsoil stockpile | 6.4 | 0.03 | 0.01 | 0.01 | 7.4 |   |   |   | 7.4 | 6.4625 | 7.0875 | PASS | Yes |
| TS1-1 | TS-1 topsoil stockpile | 5.9 | 0.04 | 0.01 | 0.01 | 4 |   |   |   | 4 | 2.75 | 3.6875 | PASS | Yes |
| TS1-2 | TS-1 topsoil stockpile | 6 | 0.04 | 0.01 | 0.01 | 4 |   |   |   | 4 | 2.75 | 3.6875 | PASS | Yes |
| TS2-1 | TS-2 topsoil stockpile | 5.7 | 0.04 | 0.01 | 0.01 | 3.6 |   |   |   | 3.6 | 2.35 | 3.2875 | PASS | Yes |
| TS2-2 | TS-2 topsoil stockpile | 5.8 | 0.04 | 0.01 | 0.01 | 3.6 |   |   |   | 3.6 | 2.35 | 3.2875 | PASS | Yes |
| GOB-B2 | Coal refuse, for reference | 2.9 | 3.42 | 2.31 | 0.78 | 0 |   |   |   | 0 | -106.875 | -72.1875 | POTENTIALLY TOXIC | NO |
| GOB-B8 | Coal refuse, for reference | 3 | 2.88 | 1.94 | 0.7 | 0 |   |   |   | 0 | -90 | -60.625 | POTENTIALLY TOXIC | NO |
| GOB-B10 | Coal refuse, for reference | 3.1 | 2.61 | 1.72 | 0.66 | 0.4 |   |   |   | 0.4 | -81.1625 | -53.35 | POTENTIALLY TOXIC | NO |
| FINE-V2 | Coal refuse, for reference | 3.8 | 2.14 | 1.61 | 0.24 | 1.2 |   |   |   | 1.2 | -65.675 | -49.1125 | POTENTIALLY TOXIC | NO |
| NP from carbonate = 10 x calcite % + 10.86 x dolomite %, capped at the lab NP. "Less than" results are taken as zero. Borrow B samples with no XRD use the average of the four that have it. All other samples with no XRD use the lab NP. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| SP-1: the lab flag comes from gypsum. 87 to 92 percent of its sulfur is sulfate, which has already oxidized. Calcite of about 2 percent matches the lab NP. It is net neutralizing by about 17 to 21 t/1000 t and has grown its own fescue and clover for 40 years. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Borrow B: the lab pass is wrong. About 91 percent of its sulfur is pyrite. The lab NP of 43 to 52 comes from siderite (about 8 percent), which releases acidity again when its iron oxidizes. On calcite and dolomite alone it is short by 19 to 27 t/1000 t. Its own weathered face is at pH 3.6. It is … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Before June 3: ask the lab to repeat NP on the retained SP-1 and Borrow B splits with a peroxide step, which removes the siderite error. That gives the Department a direct number for both. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Borrow\_A**

| Borrow A: how much is there and how much we dig |   |   |   |   |   |
|---|---|---|---|---|---|
| Equal weight to each pit and 8.9 acres average area, both per the inventory. |   |   |   |   |   |
| Pit | Grid E | Grid N | Topsoil to (ft) | Till/loess to (ft) | Subsoil (ft) |
| BA-1 | 210 | 1950 | 1.1 | 6.4 | 5.3 |
| BA-2 | 460 | 1930 | 0.9 | 7.1 | 6.2 |
| BA-3 | 720 | 1950 | 1 | 5.8 | 4.8 |
| BA-4 | 220 | 2300 | 1.2 | 6.9 | 5.7 |
| BA-5 | 480 | 2290 | 0.8 | 6 | 5.2 |
| BA-6 | 730 | 2280 | 1 | 7 | 6 |
| Average |   |   | 1 | 6.5333 | 5.5333 |
| Topsoil in bank (cy) | 14358.7 |   |   |   |   |
| Subsoil in bank down to shale (cy) | 79451.3 |   |   |   |   |
| Subsoil in bank that the design digs (cy) | 76857.1 |   |   |   |   |
| Share of the available subsoil used | 0.9673 |   |   |   |   |
| Average subsoil dig depth (ft) | 5.3527 |   |   |   |   |
| Topsoil put back at 8 in (cy placed) | 9572.44 |   |   |   |   |
| Surplus clay from treatment cells and swale put back as backfill (cy) | 25167.3 |   |   |   |   |
| Net lowering, average (ft) | 3.9332 |   |   |   |   |
| Net cut in the Grid, less the swale (cy), as a check | 56533.8 | Includes a few swale points at the pit outlet, so it reads slightly high |   |   |   |
| Same, from the yardage above (cy) | 56476 |   |   |   |   |
| Finish grade: drains at about 0.3 to 0.4 percent to the southeast corner, then out through a grass swale (E 850, then N 625) to the outlet channel at Outfall 003. |   |   |   |   |   |
| The pit would hold water without that outlet. The swale crosses the cleaned West Apron about 1 to 4 ft below the pre-refuse ground. |   |   |   |   |   |

**Sheet: Soil\_Balance**

| Soil balance: where every yard comes from and goes |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Stockpile and bank yards are converted to placed yards by dry density. Condition 3.3 densities. No soil is brought in. |   |   |   |   |   |   |   |   |
| 1. Supply |   |   |   |   |   |   |   |   |
| Source | Volume as it stands (cy) | Dry density now (pcf) | Placed density (pcf) | Placed yd per yd | Placed volume (cy) |   |   |   |
| SS-1 subsoil | 68000 | 86 | 97 | 0.8866 | 60288.7 |   |   |   |
| SP-1 spoil | 82000 | 90 | 97 | 0.9278 | 76082.5 |   |   |   |
| Borrow A subsoil, as dug | 76857.1 | 101 | 97 | 1.0412 | 80026.4 |   |   |   |
| Subsoil supply used |   |   |   |   | 216398 |   |   |   |
| TS-1 topsoil | 52000 | 74 | 82 | 0.9024 | 46926.8 |   |   |   |
| TS-2 topsoil | 24000 | 76 | 82 | 0.9268 | 22243.9 |   |   |   |
| Borrow A topsoil | 14358.7 | 80 | 82 | 0.9756 | 14008.5 |   |   |   |
| Topsoil supply |   |   |   |   | 83179.2 |   |   |   |
| Subsoil there if Borrow A were dug to shale everywhere |   |   |   |   | 219099 |   |   |   |
| Borrow B (94,900 cy bank) is not a source. It is potentially acid forming. See Soil\_Suitability. |   |   |   |   |   |   |   |   |
| 2. Demand (placed yards) |   |   |   |   |   |   |   |   |
| Destination | Cover volume from Grid | Subsoil | Topsoil | Basis |   |   |   |   |
| Main Pile cover | 144147 | 120123 | 24024.6 | 4 ft at right angles on all refuse |   |   |   |   |
| Main Pile cover past the toe | 3794.91 | 3162.42 | 632.485 | Wedge from toe to natural ground |   |   |   |   |
| Slurry Cell cover | 109017 | 90847.2 | 18169.4 | 4 ft at right angles on all refuse |   |   |   |   |
| Slurry Cell cover past the toe | 2718.06 | 2265.05 | 453.009 | Wedge from toe to natural ground |   |   |   |   |
| West Apron restoration |   | 0 | 18842.6 | 12 in, Condition 4.2 |   |   |   |   |
| East Pad restoration |   | 0 | 9120.37 | 12 in, Condition 4.2 |   |   |   |   |
| Borrow A |   | 0 | 9572.44 | 8 in, Condition 4.3 |   |   |   |   |
| TS-1, TS-2, SS-1, SP-1 footprints |   | 0 | 0 | Rip, lime and seed, Condition 4.3 |   |   |   |   |
| Total demand | 216398 | 216398 | 80814.9 | Column B repeats the subsoil total used in row 8 |   |   |   |   |
| 3. Margin |   |   |   |   |   |   |   |   |
| Subsoil left in Borrow A above shale (placed cy) | 2701.2 |   |   |   |   |   |   |   |
| as percent of subsoil demand | 0.0125 |   |   |   |   |   |   |   |
| Topsoil left over (placed cy) | 2364.27 |   |   |   |   |   |   |   |
| as percent of topsoil demand | 0.0293 |   |   |   |   |   |   |   |
| Subsoil used up for each 0.1 ft of extra average cover thickness (cy) | 6192.13 |   |   |   |   |   |   |   |
| Average over-thickness the subsoil margin will stand (ft) | 0.0436 |   |   |   |   |   |   |   |
| Reserve: treatment-cell clay, if it passes the suitability test (placed cy) | 21308.2 |   |   |   |   |   |   |   |
| Margin with the reserve, percent of demand | 0.111 |   |   |   |   |   |   |   |
| 4. Subsoil movements (placed cy) |   |   |   |   |   |   |   |   |
| From | Main Pile and toe | Slurry Cell and toe | Total | Available | Check |   |   |   |
| SP-1 (lower 25 in on the Main Pile) | 76082.5 | 0 | 76082.5 | 76082.5 | OK |   |   |   |
| SS-1 | 47202.8 | 13085.8 | 60288.7 | 60288.7 | OK |   |   |   |
| Borrow A, first cut, south part (2026) | 0 | 32671.4 | 32671.4 | 32671.4 | OK |   |   |   |
| Borrow A, second cut (2027) | 0 | 47355 | 47355 | 47355 | OK |   |   |   |
| Received | 123285 | 93112.3 | 216398 |   |   |   |   |   |
| Needed | 123285 | 93112.3 | 216398 |   |   |   |   |   |
| Check | OK | OK | OK |   |   |   |   |   |
| Share of Borrow A dug in 2026 | 0.4083 | Set by the topsoil the West Apron needs after TS-2, so no topsoil waits for a home |   |   |   |   |   |   |
| 5. Topsoil movements (placed cy). Every yard moves once. |   |   |   |   |   |   |   |   |
| From | West Apron | East Pad | Main Pile and toe | Slurry Cell and toe | Borrow A | Left over | Total | Available |
| TS-2 (must be gone before the ponds are dug) | 13123.5 | 9120.37 | 0 | 0 | 0 | 0 | 22243.9 | 22243.9 |
| Borrow A, first cut (2026) | 5719.06 | 0 | 0 | 0 | 0 | 0 | 5719.06 | 5719.06 |
| Borrow A, second cut (2027) | 0 | 0 | 0 | 4381.37 | 3908.02 | 0 | 8289.39 | 8289.39 |
| TS-1 | 0 | 0 | 24657.1 | 14241.1 | 5664.42 | 2364.27 | 46926.8 | 46926.8 |
| Received | 18842.6 | 9120.37 | 24657.1 | 18622.5 | 9572.44 | 2364.27 | 83179.2 | 83179.2 |
| Needed | 18842.6 | 9120.37 | 24657.1 | 18622.5 | 9572.44 |   | 83179.2 |   |
| Check | OK | OK | OK | OK | OK |   | OK |   |
| 6. Earthwork outside the inventory: treatment cells and swale (bank cy) |   |   |   |   |   |   |   |   |
| Treatment cells, total cut | 27257 | From the grading on sheet 7 |   |   |   |   |   |   |
| Treatment cells, berm fill | 3092 | From the grading on sheet 7. Placed at about 0.95 yd per bank yd |   |   |   |   |   |   |
| Native topsoil stripped there (0.8 ft assumed, TS-2 footprint excluded) | 5393 | Stays local: berms first, the rest to haul roads and yard |   |   |   |   |   |   |
| of which back on berms at 8 in | 1855 |   |   |   |   |   |   |   |
| Surplus clay from the treatment cells | 20464.3 | Heaped in the first cut of Borrow A, then spread. Held as the cover reserve until depths are proven |   |   |   |   |   |   |
| Swale cut | 4703 | From the Grid. To Borrow A backfill |   |   |   |   |   |   |

… (1 more rows in the original file)

**Sheet: Slurry\_Cell**

| Slurry Cell: what the fine refuse will carry |   |   |   |   |   |
|---|---|---|---|---|---|
| Field vane strengths of August 2025. Undrained bearing check, factor 5.14 on a level surface. Vane correction taken as 1.0 for plasticity index 4 to 9. |   |   |   |   |   |
| 1. Vane results (psf) |   |   |   |   |   |
| Location | 2 ft (crust) | 5 ft | 8 ft | 11 ft | 15 ft |
| V-1 | 360 | 215 | 185 | 200 |   |
| V-2 | 390 | 220 | 190 | 195 | 240 |
| V-3 | 345 | 205 | 180 | 205 |   |
| V-4 | 410 | 230 | 205 | 200 | 235 |
| Average below the crust | 207.5 |   |   |   |   |
| Lowest below the crust | 180 |   |   |   |   |
| Average at 8 ft, the weakest layer (used for design) | 190 |   |   |   |   |
| 2. What each load does |   |   |   |   |   |
| Case | Gob added (ft) | Pressure (psf) | Bearing capacity (psf) | Safety factor | Acceptable (1.5 or more)? |
| This design: 4 ft cover only | 0 | 456 | 976.6 | 2.1417 | Yes |
| This design, at the lowest single reading | 0 | 456 | 925.2 | 2.0289 | Yes |
| 2019 concept: West Apron, East Pad and stained soil in the cell, then cover | 7.0914 | 1221.88 | 976.6 | 0.7993 | NO |
| Gob depth at which the safety factor falls to 1.0 | 4.8204 |   |   |   |   |
| 3. Dozer on the first lift |   |   |   |   |   |
| D6 LGP ground pressure (assumed, confirm for our machines) | 5 | psi |   |   |   |
| Track width | 36 | in |   |   |   |
| Track length on ground | 10.75 | ft |   |   |   |
| First lift thickness, over the fine refuse only | 1.7025 | ft |   |   |   |
| Crust thickness carrying load (assumed) | 2 | ft |   |   |   |
| Pressure at top of crust, 2:1 spread, plus lift weight (psf) | 590.616 | psf |   |   |   |
| Safety factor on the crust | 3.2744 |   |   |   |   |
| Pressure at base of crust, plus lift weight (psf) | 433.795 | psf |   |   |   |
| Safety factor on the soft layer | 2.2513 |   |   |   |   |
| No scrapers on the fine refuse. Haul on the embankment, dump at the edge and push with the LGP dozers over woven geotextile. Wait for the settlement plates to level off before the second lift. |   |   |   |   |   |
| 4. Settlement under the cover (estimate; no consolidation tests were run) |   |   |   |   |   |
| Location | Thickness (ft) | Starting stress, mid-depth (psf) | Added stress (psf) | Settlement (ft) | With index doubled (ft) |
| Thinnest fine refuse (Grid) | 11.66 | 153.62 | 456 | 0.6009 | 1.2017 |
| V-1 and the southwest side | 13.5 | 177.863 | 456 | 0.6414 | 1.2828 |
| V-4 and the northeast side | 17.9 | 235.833 | 456 | 0.7202 | 1.4405 |
| Thickest fine refuse (Grid) | 20.12 | 265.081 | 456 | 0.7528 | 1.5055 |
| Compression index, 0.009 x (LL - 10) with LL of 32 | 0.198 |   |   |   |   |
| Starting void ratio (assumed) | 1.3 |   |   |   |   |
| Extra settlement of the northeast side over the southwest, index doubled (ft) | 0.3038 |   |   |   |   |
| Fall of the finished surface, V-4 to V-1 (ft) | 4.49 |   |   |   |   |
| Does the surface still drain after settling? | Yes |   |   |   |   |
| The fine refuse already falls about 0.8 percent to the south-southwest. Cover follows it. The embankment is lowered on that side so water leaves even after settlement. |   |   |   |   |   |
| 5. Will the trimmed embankment still hold the fine refuse? (block sliding on its base) |   |   |   |   |   |
| Side | Height held (ft) | Base width (ft) | Push from fine refuse and cover (lb/ft) | Resistance (lb/ft) | Safety factor |
| South and west, lowered | 16 | 63 | 12576 | 36137.3 | 2.8735 |
| North and east, highest fine refuse | 20 | 63 | 19270 | 33403.9 | 1.7335 |
| Friction angle of coarse refuse (assumed, degrees) | 28 |   |   |   |   |
| Water 2 ft below the fine refuse surface inside, zero at the toe. This is a hand check. Run a proper slope analysis on the embankment before it is cut; the 2024 runs cover the Main Pile only. |   |   |   |   |   |

**Sheet: Water\_Data**

| Measured water and loads, 14 paired events |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Acidity is calculated from pH, ferrous and ferric iron, aluminum and manganese. Alkalinity is the field titration. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | Station | Flow (gpm) | pH, field | Alkalinity, field | Alkalinity, lab | Ferrous Fe | Total Fe | Al | Mn | Acidity (mg/L CaCO3) | Net alkalinity (mg/L) | Net alkalinity load (kg/day) | Iron load (kg/day) | Mn load (kg/day) | DO (mg/L) |
| 2024-01-17 | S-1 | 21 | 3.12 | 0 | 0 | 78 | 166 | 37.5 | 9.6 | 639.897 | -639.897 | -73.2497 | 19.0022 | 1.0989 | 6.3 |
| 2024-03-12 | S-1 | 34 | 3.04 | 0 | 0 | 71 | 175 | 41.8 | 10.1 | 702.824 | -702.824 | -130.257 | 32.4335 | 1.8719 | 4.2 |
| 2024-04-24 | S-1 | 44 | 2.97 | 0 | 0 | 66 | 187 | 47.2 | 10.9 | 778.984 | -778.984 | -186.835 | 44.8508 | 2.6143 | 4.2 |
| 2024-06-11 | S-1 | 27 | 3.1 | 0 | 0 | 82 | 174 | 38.6 | 9.8 | 666.07 | -666.07 | -98.0301 | 25.6088 | 1.4423 | 5.3 |
| 2024-08-14 | S-1 | 13 | 3.18 | 0 | 0 | 104 | 180 | 34.9 | 10.4 | 636.328 | -636.328 | -45.0921 | 12.7553 | 0.737 | 5.2 |
| 2024-10-09 | S-1 | 9 | 3.22 | 0 | 0 | 112 | 182 | 33.1 | 10.8 | 622.352 | -622.352 | -30.532 | 8.9287 | 0.5298 | 5.6 |
| 2024-12-04 | S-1 | 15 | 3.15 | 0 | 0 | 96 | 178 | 36 | 10 | 645.869 | -645.869 | -52.8095 | 14.5542 | 0.8176 | 5.9 |
| 2025-02-05 | S-1 | 23 | 3.11 | 0 | 0 | 80 | 173 | 38.9 | 9.7 | 665.756 | -665.756 | -83.4679 | 21.6895 | 1.2161 | 6.5 |
| 2025-04-09 | S-1 | 51 | 2.91 | 0 | 0 | 62 | 196 | 50.6 | 11.4 | 834.487 | -834.487 | -231.988 | 54.4882 | 3.1692 | 5.5 |
| 2025-05-21 | S-1 | 30 | 3.06 | 0 | 0 | 74 | 175 | 40.7 | 10.2 | 692.153 | -692.153 | -113.188 | 28.6178 | 1.668 | 6.3 |
| 2025-07-16 | S-1 | 12 | 3.2 | 0 | 0 | 108 | 182 | 34.2 | 10.5 | 632.922 | -632.922 | -41.4007 | 11.905 | 0.6868 | 5.3 |
| 2025-10-15 | S-1 | 8 | 3.24 | 0 | 0 | 118 | 186 | 32.6 | 11 | 623.952 | -623.952 | -27.2093 | 8.1111 | 0.4797 | 6.3 |
| 2026-01-14 | S-1 | 19 | 3.14 | 0 | 0 | 84 | 170 | 37.1 | 9.5 | 641.156 | -641.156 | -66.4039 | 17.6067 | 0.9839 | 4.1 |
| 2026-03-25 | S-1 | 47 | 2.95 | 0 | 0 | 64 | 191 | 48.8 | 11.1 | 803.302 | -803.302 | -205.804 | 48.9336 | 2.8438 | 5.1 |
| 2024-01-17 | D-2 | 131 | 6.28 | 284 | 173 | 61.2 | 61.8 | 0 | 2.5 | 115.767 | 168.233 | 120.132 | 44.1302 | 1.7852 | 0.2 |
| 2024-03-12 | D-2 | 138 | 6.25 | 281 | 163 | 62.8 | 63.2 | 0 | 2.6 | 118.279 | 162.721 | 122.405 | 47.5414 | 1.9558 | 0.1 |
| 2024-04-24 | D-2 | 146 | 6.22 | 276 | 159 | 64 | 64.9 | 0 | 2.6 | 121.772 | 154.228 | 122.741 | 51.6504 | 2.0692 | 0.1 |
| 2024-06-11 | D-2 | 134 | 6.27 | 283 | 174 | 61.5 | 62 | 0 | 2.5 | 116.037 | 166.964 | 121.956 | 45.2869 | 1.8261 | 0.3 |
| 2024-08-14 | D-2 | 122 | 6.31 | 290 | 179 | 59.4 | 59.7 | 0 | 2.4 | 111.555 | 178.445 | 118.67 | 39.7018 | 1.5961 | 0.1 |
| 2024-10-09 | D-2 | 116 | 6.33 | 293 | 188 | 58.6 | 59.3 | 0 | 2.4 | 111.196 | 181.804 | 114.958 | 37.4963 | 1.5176 | 0.1 |
| 2024-12-04 | D-2 | 121 | 6.3 | 288 | 177 | 59.9 | 60.4 | 0 | 2.4 | 112.988 | 175.012 | 115.433 | 39.8381 | 1.583 | 0.3 |
| 2025-02-05 | D-2 | 130 | 6.27 | 285 | 175 | 61 | 61.4 | 0 | 2.5 | 114.873 | 170.127 | 120.557 | 43.5099 | 1.7716 | 0.1 |
| 2025-04-09 | D-2 | 149 | 6.21 | 274 | 150 | 64.9 | 65.7 | 0 | 2.7 | 123.298 | 150.702 | 122.4 | 53.3615 | 2.1929 | 0.2 |
| 2025-05-21 | D-2 | 137 | 6.26 | 282 | 169 | 62.2 | 62.8 | 0 | 2.5 | 117.559 | 164.441 | 122.802 | 46.8982 | 1.867 | 0.2 |
| 2025-07-16 | D-2 | 119 | 6.3 | 291 | 186 | 59 | 59.4 | 0 | 2.4 | 111.108 | 179.892 | 116.69 | 38.5309 | 1.5568 | 0.2 |
| 2025-10-15 | D-2 | 114 | 6.34 | 294 | 185 | 58.1 | 58.6 | 0 | 2.3 | 109.581 | 184.419 | 114.601 | 36.4149 | 1.4293 | 0.1 |
| 2026-01-14 | D-2 | 127 | 6.29 | 286 | 175 | 60.4 | 61.1 | 0 | 2.4 | 114.421 | 171.579 | 118.78 | 42.2981 | 1.6615 | 0.3 |
| 2026-03-25 | D-2 | 147 | 6.22 | 277 | 161 | 64.3 | 64.9 | 0 | 2.6 | 121.504 | 155.496 | 124.599 | 52.0042 | 2.0834 | 0.3 |
| Both discharges together |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date |   | Flow (gpm) | Net alkalinity if just mixed (mg/L) | Net load (kg/day) | Iron (mg/L) | Iron load (kg/day) | Mn (mg/L) | Mn load (kg/day) | S-1 acid load (kg/day) | D-2 spare alkalinity (kg/day) |   |   |   |   |   |
| 2024-01-17 |   | 152 | 56.5831 | 46.882 | 76.1961 | 63.1324 | 3.4809 | 2.8841 | 73.2497 | 120.132 |   |   |   |   |   |
| 2024-03-12 |   | 172 | -8.3751 | -7.8523 | 85.3 | 79.9749 | 4.0826 | 3.8277 | 130.257 | 122.405 |   |   |   |   |   |
| 2024-04-24 |   | 190 | -61.8845 | -64.0932 | 93.1758 | 96.5012 | 4.5221 | 4.6835 | 186.835 | 122.741 |   |   |   |   |   |
| 2024-06-11 |   | 161 | 27.2622 | 23.9256 | 80.7826 | 70.8957 | 3.7242 | 3.2684 | 98.0301 | 121.956 |   |   |   |   |   |
| 2024-08-14 |   | 135 | 99.9854 | 73.5778 | 71.2844 | 52.4572 | 3.1704 | 2.333 | 45.0921 | 118.67 |   |   |   |   |   |
| 2024-10-09 |   | 125 | 123.905 | 84.4258 | 68.1344 | 46.4251 | 3.0048 | 2.0474 | 30.532 | 114.958 |   |   |   |   |   |
| 2024-12-04 |   | 136 | 84.4737 | 62.6234 | 73.3706 | 54.3923 | 3.2382 | 2.4006 | 52.8095 | 115.433 |   |   |   |   |   |
| 2025-02-05 |   | 153 | 44.4716 | 37.0894 | 78.1765 | 65.1994 | 3.5824 | 2.9877 | 83.4679 | 120.557 |   |   |   |   |   |
| 2025-04-09 |   | 200 | -100.521 | -109.588 | 98.9265 | 107.85 | 4.9185 | 5.3621 | 231.988 | 122.4 |   |   |   |   |   |
| 2025-05-21 |   | 167 | 10.5618 | 9.6146 | 82.9557 | 75.516 | 3.8832 | 3.535 | 113.188 | 122.802 |   |   |   |   |   |
| 2025-07-16 |   | 131 | 105.436 | 75.2897 | 70.6305 | 50.4359 | 3.142 | 2.2436 | 41.4007 | 116.69 |   |   |   |   |   |
| 2025-10-15 |   | 122 | 131.411 | 87.3914 | 66.9541 | 44.5259 | 2.8705 | 1.9089 | 27.2093 | 114.601 |   |   |   |   |   |
| 2026-01-14 |   | 146 | 65.8122 | 52.3764 | 75.2719 | 59.9049 | 3.324 | 2.6454 | 66.4039 | 118.78 |   |   |   |   |   |
| 2026-03-25 |   | 194 | -76.7899 | -81.2049 | 95.45 | 100.938 | 4.6593 | 4.9272 | 205.804 | 124.599 |   |   |   |   |   |
| Average |   | 156 | 35.8808 | 20.747 | 79.7578 | 69.1534 | 3.6859 | 3.2182 | 99.019 | 119.766 |   |   |   |   |   |
| Largest |   | 200 | 131.411 | 87.3914 | 98.9265 | 107.85 | 4.9185 | 5.3621 | 231.988 | 124.599 |   |   |   |   |   |
| D-2 bottles for alkalinity were not preserved. Iron dropped out on the way to the lab (orange floc noted each time) and used up alkalinity. The lab figure reads about 110 mg/L low. The field titration is the right one. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Al at D-2 is below 0.1 mg/L in every sample and taken as zero. S-1 laboratory alkalinity is below 5 mg/L in every sample and taken as zero. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Treatment**

| Treatment sizing: one combined passive system |   |   |   |
|---|---|---|---|
| Sized for the worst measured day: the event with the largest S-1 acid load. No credit is taken for S-1 drying up after the pile is covered. |   |   |   |
| 1. Design event |   |   |   |
| Row of the design event (largest S-1 acid load) | 9 |   | Number in the list of 14 |
| Date | 2025-04-09 |   |   |
| S-1 flow | 51 | gpm |   |
| D-2 flow | 149 | gpm |   |
| Combined flow | 200 | gpm |   |
| S-1 acid load | 231.988 | kg/day |   |
| D-2 spare alkalinity | 122.4 | kg/day |   |
| Shortfall if the two are only mixed | 109.588 | kg/day | Mixing alone works in a dry month but fails in spring, so S-1 needs its own step first |
| Combined iron load | 107.85 | kg/day |   |
| Combined manganese load | 5.3621 | kg/day |   |
| 2. Area available |   |   |   |
| Water surface allowed | 4.0534 | ac | Gross area x 65 percent |
| VFP-1 pool | 0.879 | ac | Cell areas measured from sheet 7 |
| VFP-2 pool | 0.881 | ac |   |
| Pond A | 0.434 | ac |   |
| Pond B | 0.474 | ac |   |
| Wetland | 0.43 | ac |   |
| Manganese bed | 0.954 | ac |   |
| Total water surface used | 4.052 | ac |   |
| Fits the area? | Yes |   |   |
| 3. Vertical flow ponds, S-1 only |   |   |   |
| Alkalinity they must make | 164.098 | kg/day | Shortfall plus 50 mg/L left over in the blend |
| Compost area needed | 1.622 | ac | At 25 g/sq m/day |
| Compost area provided | 1.653 | ac | Top of compost, 1.5 ft below the pool, 2H:1V sides |
| Enough? | Yes |   |   |
| Gross acid loading | 34.6797 | g/sq m/day | Second check: not over 35 |
| Within limit? | Yes |   |   |
| Share of the S-1 acid they must remove to break even after mixing | 0.4724 |   | D-2 carries the rest. This is the safety in combining the two |
| Limestone, 2.5 ft thick | 7756.87 | tons | Mid-depth area from sheet 7 |
| Time in the limestone at design flow | 179.645 | hours | Want 15 hours or more. 1 gpm = 192.5 cu ft/day |
| Limestone life at average acid load | 175.232 | years | By mass only. Plugging, not limestone use, sets the real life |
| Compost, 1 ft thick | 2666.84 | cy |   |
| 4. Iron: ponds A and B and the wetland, combined flow |   |   |   |
| Area needed at 20 g/sq m/day | 1.3325 | ac | All iron from both discharges; none credited to the vertical flow ponds |
| Area provided | 1.338 | ac |   |
| Enough? | Yes |   |   |
| Iron loading at the average of the 14 events | 12.7714 | g/sq m/day | The limit that matters most is the 30-day average |
| Iron loading over ponds, wetland and manganese bed at the design event | 11.6275 | g/sq m/day | Close to the cautious rate of 10. The bed also filters iron floc |
| Pond volume at average depth of 3.5 ft | 138434 | cu ft |   |
| Time in the ponds at design flow | 3.5957 | days |   |
| Oxygen needed if all iron arrives as ferrous | 14.1324 | mg/L | 1 mg/L oxygen per 7 mg/L iron |
| Oxygen supplied: inlet cascade 7, pond outlet 4, plus the open water at 2 g/sq m/day | 20.9334 | mg/L | Assumed transfer figures. Must beat the line above |
| Dry iron sludge per year at average load | 53.1428 | tons | As Fe(OH)3 |
| Wet sludge per year at 10 percent solids | 600.809 | cy |   |
| Years to fill 2 ft of the ponds | 4.145 | years | Then pump one pond at a time while the other runs |
| 5. Manganese: limestone bed |   |   |   |
| Manganese at the design event if none is removed first | 4.9185 | mg/L | Daily limit 4.0, monthly 2.0 |
| Manganese to remove to reach the monthly limit | 3.1817 | kg/day |   |
| Removal rate the bed must achieve | 0.8241 | g/sq m/day | Usual range 0.5 to 1.0. This is in the upper half of that range |
| Within limit? | Yes |   |   |
| Same at the average of the 14 events | 0.3931 | g/sq m/day |   |
| Time in the bed at design flow, 3 ft of water | 1.3818 | days | Want 1 day or more |
| Limestone, 3.3 ft thick | 6177.05 | tons |   |
| 6. Why not the 2019 concept (a separate system for each discharge) |   |   |   |
| S-1 vertical flow pond at 25 g/sq m/day, no help from D-2 | 2.293 | ac |   |
| Iron area for both at 20 g/sq m/day | 1.3325 | ac |   |
| Manganese area at the same rate as this design | 0.954 | ac |   |

… (10 more rows in the original file)

**Sheet: Water\_Profile**

| Water level profile: everything runs by gravity |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Elevations NAVD 88. Sheet 8 shows the same numbers. |   |   |   |   |   |   |
| Point | Water level (ft) | Drop to next (ft) | Floor (ft) | Berm top (ft) | Freeboard (ft) | Control |
| S-1 sump overflow | 390.6 | 0.6 |   |   |   | Fixed. Station notes |
| VFP-1 and VFP-2 pools | 390 | 2 | 385 | 391.8 | 1.8 | Fills to 390.0. Emergency spillway at 390.4, below the sump overflow |
| VFP outlet riser, lowest setting | 388 | 0.2 |   |   |   | Adjustable 389.5 down to 388.0 as the compost tightens |
| Ponds A and B | 387.8 | 0.8 | 383.8 | 389.6 | 1.8 | Rock spillway to wetland |
| Wetland | 387 | 0.8 | 385.5 | 388.8 | 1.8 | 0.5 ft of water over 1 ft of compost and soil |
| Manganese bed, inlet end | 386.2 | 0.4 | 383.2 | 388 | 1.8 | Water stays below the top of rock at 386.5 |
| Manganese bed, outlet box | 385.8 | 1.8 | 383.2 | 388 | 2.2 | Adjustable boards |
| Outfall 003 pipe invert | 384 | 0.6 |   |   |   | Fixed. Station notes |
| Kessler Fork, 10-year flood | 383.4 |   |   |   |   | Condition 5.4 |
| Does water fall at every step? | Yes |   |   |   |   |   |
| D-2 line |   |   |   |   |   |   |
| Item | Value | Unit |   |   |   |   |
| D-2 pipe invert | 392.6 | ft |   |   |   |   |
| D-2 shut-in level | 396.1 | ft |   |   |   |   |
| Headbox weir at the cascade | 392.3 | ft |   |   |   |   |
| Fall available for the pipe | 0.3 | ft |   |   |   |   |
| Pipe length | 630 | ft |   |   |   |   |
| Pipe inside diameter | 10 | in |   |   |   |   |
| Friction loss at the highest measured flow (Hazen-Williams, C = 100) | 0.1857 | ft |   |   |   |   |
| Runs without backing up the shaft? | Yes |   |   |   |   |   |
| Cascade drop into the ponds | 4.5 | ft |   |   |   |   |
| S-1 line |   |   |   |   |   |   |
| Pipe length, sump to the farther pond | 360 | ft |   |   |   |   |
| Pipe inside diameter | 8 | in |   |   |   |   |
| Friction loss at the highest measured flow | 0.0432 | ft |   |   |   |   |
| Fall available | 0.6 | ft |   |   |   |   |
| Enough? | Yes |   |   |   |   |   |
| Do not raise the D-2 pipe or let it plug. Water in the shaft stands at 396.1 when shut in, above the ground around it, and could break out somewhere else. |   |   |   |   |   |   |
| Both lines run full so no air gets in and iron does not coat the pipe. The S-1 line dips under the swale and needs a cleanout on each side. |   |   |   |   |   |   |

**Sheet: Work\_Order**

| Order of work and daily production |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Workable days are an assumption: 80 percent of weekdays in 2026 and 75 percent in 2027. Fleet rates are for Duane Hansen to confirm. |   |   |   |   |   |   |   |
| Step | Work | Start | Finish | Weekdays | Yards moved | cy per workable day | Hold point |
| 0 | Report heated refuse. Probe the hot zone. Fire plan to IDNR and MSHA. SP-1 suitability to IDNR. Line 1388 clearances | 2026-05-26 | 2026-07-02 | 28 |   |   | No earthwork at B-4/B-5 until the fire plan is approved |
| 1 | Storm basin T-1, wetland and manganese cells dug as temporary treatment, soda ash on S-1, start swale | 2026-07-06 | 2026-07-24 | 15 |   |   | S-1 and D-2 in treatment before gob is disturbed |
| 2 | West Apron and East Pad, gob and stained soil, to the west and south of the Main Pile | 2026-07-27 | 2026-09-11 | 35 | 136083 | 4860.12 | Clean floor checked by pH before topsoil |
| 3 | TS-2 to West Apron and East Pad. Borrow A first-cut topsoil to West Apron. Finish swale. Seed | 2026-08-24 | 2026-10-02 | 30 | 29862 | 1244.25 | TS-2 gone before ponds are dug |
| 4 | Main Pile outslopes and peak, and cell embankment, to grade (outside the hot zone) | 2026-09-08 | 2026-10-30 | 39 | 115567 | 3704.07 |   |
| 5 | Hot zone: dig, cool, spread, put back under the approved plan | 2026-09-14 | 2026-11-20 | 50 | 77068.8 | 1926.72 | No refuse over 100 F at any probe for 14 days before cover |
| 6 | Vertical flow ponds and ponds A, B. Clay surplus to Borrow A | 2026-10-05 | 2026-12-11 | 50 | 27257 | 681.425 | S-1 and D-2 switched over when complete |
| 7 | Slurry Cell first lift, 20 in over the fine refuse, from Borrow A first cut | 2026-10-12 | 2026-11-20 | 30 | 31377.5 | 1307.4 | Settlement plates level before second lift |
| 8 | Wetland planted. Manganese bed cleaned out and rock placed | 2027-03-01 | 2027-04-30 | 45 |   |   | Rock in by April to give it a warm season |
| 9 | Main Pile subsoil (SP-1, then SS-1). Slurry Cell second lift and embankment (Borrow A second cut, SS-1) | 2027-04-12 | 2027-07-30 | 80 | 195480 | 3257.99 | Depth checks every 100 ft before topsoil |
| 10 | Topsoil from TS-1 and Borrow A second cut. Lime and seed. Close Borrow A | 2027-07-12 | 2027-09-10 | 45 | 60496.6 | 1792.49 | Cover on and seeded before fall 2027 |
| 11 | Remove T-1. Rip, lime and seed stockpile footprints. Soda ash tank stays through spring 2028 | 2027-09-13 | 2027-10-15 | 25 |   |   |   |
|   | 2026 gob, all steps, Jul 27 to Nov 20 | 2026-07-27 | 2026-11-20 | 85 | 328719 | 4834.11 |   |
|   | 2027 cover, all steps, Apr 12 to Sep 10 | 2027-04-12 | 2027-09-10 | 110 | 255976 | 3102.74 |   |

**Sheet: Assumptions**

| Assumptions and open points |   |   |
|---|---|---|
| What was not in the folder and what I used instead. |   |   |
| No. | Assumption | If it is wrong |
| 1 | The rule cited in Condition 3.1 requires 4 ft of cover. The rule text is not in the folder. | Raul Santos will know at once. The design has no soil for more. |
| 2 | The Slurry Cell embankment is coal waste (Condition 1.1 lists the whole cell). | If it is clean soil, cover and gob quantities both fall. |
| 3 | Gob and stained soil go back one for one. | The pile can take about 18,000 cy more (7 percent of the gob moved) before the crown slope drops from 2.7 to 2.0 percent at the same top elevation. |
| 4 | Design surface is held 0.5 ft under the 454.0 limit for grade control. | None. |
| 5 | The hot zone reaches 125 ft past B-4 and B-5 and to the base of the gob. | Yardage and time for step 5 change. The volume balance does not. |
| 6 | Fine refuse fails undrained, vane strength needs no correction, 4 ft of cover is the only load. | Staged lifts and settlement plates guard against this. |
| 7 | Treatment rates are the usual published ones for passive systems. None have been tested on this water. | Iron and manganese have little spare capacity in a wet spring. See Treatment. |
| 8 | The folder does not say how S-1 and D-2 are handled today. As they leave the ground both are far over the iron and manganese limits. | Thuy Robinson to confirm what is reported now. |
| 9 | Highest measured flows are the design flows. 14 visits will have missed the true peak. | Spillways pass more flow. Quality would slip for a short time. |
| 10 | Native topsoil in the treatment area is 0.8 ft thick. | Only changes local stripping. |
| 11 | Clay dug from the treatment cells is usable as subsoil if a lab test says so. It has not been tested. | Without it the subsoil margin is about 1 percent. |
| 12 | FINISHED in the treatment area is stripped ground with TS-2 gone. The cells are too narrow for a 25-ft grid and are built from sheet 7. | None, as long as the cells are staked from the drawing. |
| 13 | The swale on the West Apron sits below the pre-refuse ground that Condition 4.2 calls for, to drain Borrow A. | Needs the agreement of the Department. Otherwise Borrow A holds water. |
| 14 | Conductor heights on Line 1388 are not in the folder. Finished ground stays under 454.0, but the finished surface on the west side of the Main Pile is up to about 27 ft higher than today directly under the line. | Get the sag profile from Transmission before any machine works there. Keep at least 15 ft from the conductors. |
| 15 | Slope stability: the 2024 runs gave 1.7 for 3H:1V at crest 455. This design is flatter and lower, so they were not rerun. The cell embankment was not in those runs; a hand check is on Slurry\_Cell. | The 2024 report is not in the folder. Send it with the submittal, and add a run for the trimmed embankment before it is cut. |
| 16 | D6 LGP ground pressure is 5 psi. | Check the actual machines. |

… (1 more sheets in the original file: Grid)

## RA2\_closure\_drawings.pdf

[Open the file](output/RA2_closure_drawings.pdf) · PDF, 954 KB

```
--- page 1 of 8 ---
0
200
400
600
800
1000
1200
1400
1600
1800
2000
2200
2400
2600
2800
3000
3200
3400
3600
3800
0
200
400
600
800
1000
1200
1400
1600
1800
2000
2200
2400
N
0
600 ft
PRAIRIE SHORE ENERGY CORPORATION
Legacy Mine Properties, Chicago, Illinois
KESSLER FORK MINE, REFUSE AREA 2: PROPOSED GRADING, WHOLE SITE
Existing and finished contours
Permit No. 188, Rev. 7. Saline County, Illinois
Mine grid, feet. Elevations NAVD 88
Base: UAV survey of 04-14-2026
Dwg KF-RA2-CL-01   Rev A
Sheet 1 of 8   05-22-2026
For review. Not sealed
NOTES
1.
Finished surface is RA2_final_surface.csv.
Machine control uses the file, not this
print.
2.
Gray = existing, April 2026. Brown =
finished. Interval 2 ft, heavy lines 10 ft.
On slopes steeper than 16 percent only 10-ft
lines are shown.
3.
Highest finished point is 453.5. Limit is
454.0.
4.
Outslopes are 3.15H:1V with no benches. The
crown on the Main Pile falls 2.7 percent each
way from the ridge.
5.
West Apron and East Pad return to pre-refuse
ground. The swale across the West Apron is
the only part lower than that.
6.
Refuse limits on the Main Pile and cell do
not move. Cover runs about 13 ft past them.
7.
The swale carries clean runoff from Borrow A
and the pile around the treatment cells.
Bottom 10 ft, sides 4H:1V.
8.
In the treatment area the file carries
stripped ground. Build the cells from sheet
7.
9.
No equipment within 15 ft of the Line 1388
conductors. Get the sag profile first. Do not
cut inside 10 ft of a structure footing
without Transmission on site.
SWALE CONTROL POINTS
Swale invert
E
N
Elev.
Borrow A outlet
775
1850
397.25
850
1850
396.95
Bend
850
625
390.90
Bend
2125
625
386.50
2125
275
384.70
Joins outfall channel
2075
275
384.40
Creek bank
2075
125
383.60
Existing contour
Finished contour
Refuse limit, waste stays
Refuse limit, waste removed
Grass swale
Treatment area
Line 1388 and structures
Heated refuse, provisional

--- page 2 of 8 ---
800
1000
1200
1400
1600
1800
2000
2200
800
1000
1200
1400
1600
1800
2000
2200
2400
A
A
B
B
C
C
D
D
N
0
200 ft
PRAIRIE SHORE ENERGY CORPORATION
Legacy Mine Properties, Chicago, Illinois
KESSLER FORK MINE, REFUSE AREA 2: PROPOSED GRADING, MAIN PILE AND SLURRY CELL
Finished contours over existing, with section lines
Permit No. 188, Rev. 7. Saline County, Illinois
Mine grid, feet. Elevations NAVD 88
Base: UAV survey of 04-14-2026
Dwg KF-RA2-CL-02   Rev A
Sheet 2 of 8   05-22-2026
For review. Not sealed
NOTES
1.
Green dashed line is the edge of cover. Red line is the refuse limit, which does not move.
2.
Main Pile. The outslopes are cut back from the toe. They now stand as steep as 1.4H:1V. The top
loses up to about 4 ft at the high point and the west and south sides gain up to 24 ft of gob. Place
gob in lifts of 2 ft or less and compact.
3.
Slurry Cell. Nothing is dug from the fine refuse and no gob is placed on it. Cover follows its
existing fall of about 0.8 percent to the south-southwest.
4.
Cell embankment. Outslopes are cut back at 3.15H:1V. On the south and west the top is lowered to
fall away from the fine refuse at 4 percent, so water still leaves after the cover settles.
5.
A toe drain of washed, non-carbonate stone in geotextile runs along the south toe of the Main Pile
at pre-refuse ground, E 1150 to 1800. It carries perched water to the S-1 sump. The cover reaches
the sump, so extend its rim through the cover before placing soil.
6.
Heated refuse: see sheet 6. No cut, fill or cover inside the limit until the fire plan is approved.
WHERE THE GOB GOES
Refuse, cy
Now
Cut
Fill
At closure
Main Pile
1,126,531
92,314
264,944
1,299,161
West Apron
69,757
69,757
0
0
East Pad
38,364
38,364
0
0
Stained soil under both
27,963
27,963
0
0
Cell, fine refuse
304,269
0
0
304,269
Cell, embankment
107,177
36,540
0
70,637
Total
1,674,061
264,938
264,944
1,674,068
PERMIT CHECKS
Permit check
Design
Limit
Highest finished point
453.5
454.0 (2.2)
Steepest finished slope on the 25-ft grid
3.00H:1V
3.0 (2.1)
Thinnest cover, at right angles
4.00 ft
4.00 (3.1)
Fine refuse dug
0 cy
0 (2.4)
Low spots outside the creek channel
0
0 (2.3)

--- page 3 of 8 ---
800
900
1000
1100
1200
1300
1400
1500
1600
1700
1800
1900
2000
2100
2200
Grid E (ft)
380
390
400
410
420
430
440
450
460
470
Elevation (ft)
Limit 454.0
SECTION A, west to east at N 1250
600
700
800
900
1000
1100
1200
1300
1400
1500
1600
1700
Grid N (ft)
380
390
400
410
420
430
440
450
460
470
Elevation (ft)
Limit 454.0
SECTION B, south to north at E 1800, through the heated refuse
PRAIRIE SHORE ENERGY CORPORATION
Legacy Mine Properties, Chicago, Illinois
KESSLER FORK MINE, REFUSE AREA 2: CROSS SECTIONS, MAIN PILE
Sections A and B. Vertical scale is 3 times horizontal
Permit No. 188, Rev. 7. Saline County, Illinois
Mine grid, feet. Elevations NAVD 88
Base: UAV survey of 04-14-2026
Dwg KF-RA2-CL-03   Rev A
Sheet 3 of 8   05-22-2026
For review. Not sealed
NOTES
1.
Horizontal 1 in = 100 ft. Vertical 1 in =
33.3 ft.
2.
Surfaces are cut from the survey grid and
the delivered surface file at 25-ft
points.
3.
Cover is 4.0 ft at right angles to the
surface: 40 in of subsoil under 8 in of
topsoil. On the outslopes that is 4.2 ft
measured straight up.
4.
Main Pile subsoil goes on as about 25 in
of SP-1 with SS-1 above it.
5.
The 2024 stability runs gave a safety
factor of 1.7 for 3H:1V with the crest at
455. This pile is slightly flatter and
lower.
Existing ground, April 2026
Finished surface
Top of refuse at closure
Pre-refuse ground
Refuse
Cover soil

--- page 4 of 8 ---
1700
1800
1900
2000
2100
2200
2300
2400
Grid N (ft)
385
395
405
415
425
435
Elevation (ft)
SECTION C, south to north at E 1500
900
1000
1100
1200
1300
1400
1500
1600
1700
1800
1900
2000
2100
Grid E (ft)
385
395
405
415
425
435
Elevation (ft)
SECTION D, west to east at N 2000
Refuse, graded and rolled
25 in SP-1 spoil
15 in SS-1 subsoil
8 in topsoil, limed and seeded
COVER ON MAIN PILE
Fine refuse, crust left intact
First lift 20 in, Borrow A (fall 2026)
Second lift 20 in, Borrow A and SS-1 (2027)
8 in topsoil, limed and seeded
COVER ON SLURRY CELL
4.2 ft
4.0 ft
13 ft
refuse limit at 0
TOE OF COVER
PRAIRIE SHORE ENERGY CORPORATION
Legacy Mine Properties, Chicago, Illinois
KESSLER FORK MINE, REFUSE AREA 2: CROSS SECTIONS, SLURRY CELL, AND COVER DETAILS
Sections C and D. Vertical scale is 5 times horizontal
Permit No. 188, Rev. 7. Saline County, Illinois
Mine grid, feet. Elevations NAVD 88
Base: UAV survey of 04-14-2026
Dwg KF-RA2-CL-04   Rev A
Sheet 4 of 8   05-22-2026
For review. Not sealed
White band = woven geotextile
NOTES
1.
Horizontal 1 in = 100 ft. Vertical 1 in =
20 ft.
2.
Vane strength under the crust averages
about 190 psf at 8 ft. Four feet of cover
gives a safety factor of 2.1. Adding the
gob from the two flats would take it to
0.8.
3.
No scrapers on the fine refuse. Push cover
from the edge with LGP dozers.
4.
Expect about 0.6 to 1.5 ft of settlement.
Read plates weekly. No second lift until
they level off.
5.
Lower the embankment only with water at
least 2 ft below the cut. Pump to the
temporary treatment cells.
Existing ground, April 2026
Finished surface
Top of refuse at closure
Pre-refuse ground
Refuse
Cover soil

--- page 5 of 8 ---
0
200
400
600
800
1000
1200
1400
1600
1800
2000
2200
2400
2600
2800
3000
3200
3400
3600
3800
300
500
700
900
1100
1300
1500
1700
1900
2100
2300
2500
Gob and stained soil
Subsoil
Topsoil
N
PRAIRIE SHORE ENERGY CORPORATION
Legacy Mine Properties, Chicago, Illinois
KESSLER FORK MINE, REFUSE AREA 2: SOIL AND GOB MOVEMENT
Source and destination of every yard. Yards as placed, at the Soil Handling Plan densities
Permit No. 188, Rev. 7. Saline County, Illinois
Mine grid, feet. Elevations NAVD 88
Base: UAV survey of 04-14-2026
Dwg KF-RA2-CL-05   Rev A
Sheet 5 of 8   05-22-2026
For review. Not sealed
COVER SOIL, CUBIC YARDS. First column as it stands; the rest as placed
From
As it stands
Main Pile
Slurry Cell
West Apron
East Pad
Borrow A
Left over
Placed
SP-1 spoil
82,000
76,082
76,082
SS-1 subsoil
68,000
47,203
13,086
60,289
Borrow A subsoil, first cut 2026
31,377
32,671
32,671
Borrow A subsoil, second cut 2027
45,480
47,355
47,355
Subsoil, total
123,285
93,112
216,398
TS-2
24,000
13,124
9,120
22,244
Borrow A topsoil, first cut 2026
5,862
5,719
5,719
Borrow A topsoil, second cut 2027
8,497
4,381
3,908
8,289
TS-1
52,000
24,657
14,241
5,664
2,364
46,927
Topsoil, total
24,657
18,622
18,843
9,120
9,572
2,364
83,179
NOTES
1.
Nothing is trucked in. Borrow B is not used. Its shale carries
about 1 percent pyritic sulfur and will turn acid.
2.
SP-1 is used. Its sulfur is gypsum, which makes no acid. See
Soil_Suitability in the workbook.
3.
Every topsoil yard is handled once. TS-2 moves first because
the ponds go where it sits.
4.
Subsoil: 216,398 cy needed. Borrow A is dug to 97 percent of
its depth to shale. What is left is 2,701 cy, or 1.2 percent.
5.
A tenth of a foot of extra cover across both areas takes 6,192
cy. Hold cover to grade and check depth every 100 ft.
6.
Reserve: about 20,464 cy of clay from the treatment cells,
heaped in the first cut of Borrow A. Use it as subsoil only if
the lab passes it. Otherwise it stays there as backfill.
7.
Topsoil: 80,815 cy needed, 83,179 cy on hand.
8.
TS-1, TS-2, SS-1 and SP-1 footprints are ripped, limed and
seeded with no topsoil.
9.
Lime: 3 t/ac on TS-1 soil, 3.5 t/ac on TS-2 soil. On the
cleaned floors before topsoil, 4 t/ac at the West Apron and
4.5 t/ac at the East Pad.
EARTHWORK OUTSIDE THE SOIL INVENTORY
Treatment cells and swale, bank cy
Yards
Treatment cells, cut
27,257
  to berms
3,092
  native topsoil, stays local (assumed 0.8 ft)
5,393
  surplus clay to Borrow A
20,464
Swale cut, to Borrow A
4,703
Backfill in Borrow A, total
25,167
GOB, CUBIC YARDS
One for one
Yards
Goes to
West Apron, 69,757 gob + 18,843 soil
88,599
Main Pile, west and southwest
East Pad, 38,364 gob + 9,120 soil
47,484
Main Pile, south and southeast
Cell embankment
36,540
Main Pile, northwest
Pile outslopes and peak
92,314
Main Pile, west side

--- page 6 of 8 ---
1. JULY TO SEPTEMBER 2026
2. SEPTEMBER TO DECEMBER 2026
3. WINTER TO JULY 2027
4. JULY TO OCTOBER 2027
Jun
26
Jul
26
Aug
26
Sep
26
Oct
26
Nov
26
Dec
26
Jan
27
Feb
27
Mar
27
Apr
27
May
27
Jun
27
Jul
27
Aug
27
Sep
27
Oct
27
Nov
27
0  Report heat, probe, fire plan, SP-1 approval, line clearances
1  Storm basin T-1, temporary treatment, start swale
2  West Apron and East Pad to Main Pile
3  TS-2 and Borrow A topsoil to the cleaned areas, finish swale, seed
4  Main Pile outslopes and peak, cell embankment
5  Hot zone: dig, cool, put back
6  Vertical flow ponds, ponds A and B
7  Slurry Cell first lift
8  Wetland planted, manganese bed rock
9  Main Pile subsoil, Slurry Cell second lift
10  Topsoil, lime, seed, close Borrow A
11  Remove T-1, seed stockpile footprints
136,083 cy
29,862 cy
115,567 cy
77,069 cy
27,257 cy
31,377 cy
195,480 cy
60,497 cy
Start July 6
Fall 2027
PRAIRIE SHORE ENERGY CORPORATION
Legacy Mine Properties, Chicago, Illinois
KESSLER FORK MINE, REFUSE AREA 2: ORDER OF WORK
July 6, 2026 to October 2027
Permit No. 188, Rev. 7. Saline County, Illinois
Mine grid, feet. Elevations NAVD 88
Base: UAV survey of 04-14-2026
Dwg KF-RA2-CL-06   Rev A
Sheet 6 of 8   05-22-2026
For review. Not sealed
NOTES
1.
No step starts until the one it depends on is done: S-1 and D-2 go into temporary treatment before gob is
disturbed; TS-2 is gone before ponds are dug; gob goes on the west and south of the pile first, away from
the hot zone.
2.
S-1 and D-2 are piped to the wetland and manganese cells, dug first and used as settling basins, with
soda ash fed to S-1. They switch to the permanent ponds in December 2026. T-1 then handles storm water
alone.
3.
T-1 is about 2 acres by 4 ft deep, E 2160 to 2460, N 640 to 940. It is sized for roughly a 10-year storm.
Confirm in the sediment control plan. It is filled back to existing ground at the end.
4.
2026 gob averages about 4,834 cy per workable day if the whole provisional hot zone has to be dug. 2027
cover averages about 3,103.
HEATED REFUSE, HOLD POINT
1.
Report to IDNR now. No work inside the limit before IDNR and MSHA
approve the plan (62 Ill. Adm. Code 1816.87).
2.
Only named, trained people work the zone. Watch for voids, carbon
monoxide and steam.
3.
Dig from the top with excavators. Spread in thin layers, cool with
water and compact before it goes back. Keep the runoff in
treatment.
4.
Hot or burned gob does not leave the Main Pile.
5.
No cover until every probe reads under 100 F for 14 days.

--- page 7 of 8 ---
800
900
1000
1100
1200
1300
1400
1500
1600
1700
1800
1900
2000
2100
300
400
500
600
700
Flush and outlet line,
riser adjustable 389.5 to 388.0
N
0
200 ft
PRAIRIE SHORE ENERGY CORPORATION
Legacy Mine Properties, Chicago, Illinois
KESSLER FORK MINE, REFUSE AREA 2: TREATMENT LAYOUT
One passive system for S-1 and D-2
Permit No. 188, Rev. 7. Saline County, Illinois
Mine grid, feet. Elevations NAVD 88
Base: UAV survey of 04-14-2026
Dwg KF-RA2-CL-07   Rev A
Sheet 7 of 8   05-22-2026
For review. Not sealed
SIZE AND BASIS. Design event April 9, 2025: S-1 51 gpm, D-2 149 gpm
Unit
Water
Job at the design event
Basis
Needed
Provided
VFP-1 and VFP-2
S-1 only
Acid: make 164 kg/day of alkalinity
25 g/sq m/day; gross load 35, limit 35
1.62 ac of compost
1.65 ac (1.76 at pool)
Ponds A and B, wetland
S-1 + D-2
Iron: 108 kg/day
20 g/sq m/day
1.33 ac
1.34 ac
Manganese bed
S-1 + D-2
Manganese: remove 3.2 kg/day
Needs 0.82 g/sq m/day; usual 0.5 to 1.0
1.4 days in bed
0.95 ac
All water surface
65 percent of 6.24 ac
4.05 ac allowed
4.05 ac
CELL LAYOUT. Pool edges are 26 ft inside the treatment area line
Unit
From
To
Inside slopes
Layers, bottom up
VFP-1
E 916
E 1128
2H:1V
12 in clay liner, 2.5 ft limestone with pipe, 1 ft compost, 1.5 ft water
VFP-2
E 1154
E 1361
2H:1V
Same
Ponds A and B
E 1387
E 1625
2H:1V
12 in clay liner, 4 ft water. 24-ft berm between them
Wetland
E 1651
E 1749
2H:1V
12 in clay liner, 1 ft compost and soil, 0.5 ft water, cattail
Manganese bed
E 1774
E 2054
2H:1V
12 in clay liner, 3.3 ft limestone, water 0.3 ft below the rock
NOTES
1.
S-1 is too acid and too full of oxygen,
ferric iron and aluminum for an anoxic
limestone drain. It goes down through
compost and limestone instead.
2.
D-2 already has more alkalinity than acid.
It needs air and settling. Its spare
alkalinity covers about half of the S-1 acid
at the design event.
3.
D-2 falls over a cascade to pick up air. S-1
joins it at the foot of the cascade and the
two split between ponds A and B, where iron
settles.
4.
Ponds A and B run side by side so one can be
pumped out while the other works. Expect
about every 4 years.
5.
Flush the limestone in the vertical flow
ponds quarterly. Flush water goes to ponds A
and B.
6.
Never raise or plug the D-2 pipe. Shut in,
the shaft stands at 396.1, above the ground
here.
7.
Keep heavy equipment and digging 50 ft from
the D-2 shaft.
8.
1 ft of bottom clay is worked and
recompacted as the liner.
9.
Limestone is 1.5-inch, 90 percent CaCO3,
Hardin County: 7,757 tons in the vertical
flow ponds, 6,177 tons in the manganese bed.
Compost 2,667 cy plus the wetland.
10. Gray contours are existing ground without
TS-2, brown are graded, 1-ft interval.
11. Berm tops are 1.8 ft above each pool, 12 ft
wide or more.

--- page 8 of 8 ---
Schematic along the flow path (not to horizontal scale)
381
382
383
384
385
386
387
388
389
390
391
392
393
394
395
Elevation (ft, NAVD 88)
S-1 sump
▽ 390.6
Under
swale
Riser 389.5
down to 388.0
From D-2: pipe invert 392.6 (shut-in level 396.1). Line is buried and runs full
Headbox weir 392.3
Cascade, 4.5 ft fall.
S-1 water joins at the foot
Outfall 003
invert 384.0
10-year flood 383.4
floor 385.0
floor 383.8
floor 385.5
floor 383.2
PRAIRIE SHORE ENERGY CORPORATION
Legacy Mine Properties, Chicago, Illinois
KESSLER FORK MINE, REFUSE AREA 2: WATER LEVEL PROFILE
S-1 and D-2 to Outfall 003. All flow by gravity
Permit No. 188, Rev. 7. Saline County, Illinois
Mine grid, feet. Elevations NAVD 88
Base: UAV survey of 04-14-2026
Dwg KF-RA2-CL-08   Rev A
Sheet 8 of 8   05-22-2026
For review. Not sealed
WATER SURFACE ELEVATIONS
Point
Water level
Drop to next
Floor
Berm top
Control
S-1 sump overflow
390.6
0.6
Fixed
VFP-1, VFP-2 pools
390.0
2.0
385.0
391.8
Emergency spillway 390.4
VFP riser, lowest setting
388.0
0.2
Start at 389.5, lower as flow tightens
Ponds A and B
387.8
0.8
383.8
389.6
10-ft rock spillway
Wetland
387.0
0.8
385.5
388.8
10-ft rock spillway
Manganese bed, inlet
386.2
0.4
383.2
388.0
Loss through the rock
Manganese bed, outlet box
385.8
1.8
383.2
388.0
Boards
Outfall 003
384.0
0.6
0.6 ft above the 10-year flood
PIPES
Line
Level at start
Level at end
Fall available
Friction at peak flow
D-2, 630 ft of 10-in pipe, 149 gpm
392.6
392.3
0.30 ft
0.19 ft
S-1, 360 ft of 8-in pipe, 51 gpm
390.6
390.0
0.60 ft
0.04 ft
NOTES
1.
No pump, power or chemical feed after construction.
2.
The D-2 headbox weir is 0.3 ft below the D-2 pipe, so the shaft is
not backed up.
3.
Both inlet lines run full. No air gets in, so iron does not coat
the pipe. Put a cleanout at each end and each bend.
4.
As the compost tightens, lower the riser in steps. When the pool
holds at 390.2 with the riser at 388.0, replace the compost.
5.
Pond floors are above the 10-year flood level. The manganese bed
floor is 0.2 ft below it.
6.
Treated water must be sampled at the Outfall 003 pipe, before it
meets the swale.
7.
Soda ash stays on site through the spring of 2028 in case iron or
manganese runs high while the system matures.
```

## RA2\_final\_surface.csv

[Open the file](output/RA2_final_surface.csv) · CSV table, 356 KB

| PT | E | N | TOP\_REFUSE | FINISHED |
|---|---|---|---|---|
| 1 | 0 | 0 |   | 390.66 |
| 2 | 25 | 0 |   | 390.69 |
| 3 | 50 | 0 |   | 390.69 |
| 4 | 75 | 0 |   | 390.67 |
| 5 | 100 | 0 |   | 390.69 |
| 6 | 125 | 0 |   | 390.65 |
| 7 | 150 | 0 |   | 390.66 |
| 8 | 175 | 0 |   | 390.66 |
| 9 | 200 | 0 |   | 390.52 |
| 10 | 225 | 0 |   | 390.43 |
| 11 | 250 | 0 |   | 390.37 |
| 12 | 275 | 0 |   | 390.25 |
| 13 | 300 | 0 |   | 390.12 |
| 14 | 325 | 0 |   | 389.96 |
| 15 | 350 | 0 |   | 389.87 |
| 16 | 375 | 0 |   | 389.78 |
| 17 | 400 | 0 |   | 389.59 |
| 18 | 425 | 0 |   | 389.53 |
| 19 | 450 | 0 |   | 389.39 |
| 20 | 475 | 0 |   | 389.34 |
| 21 | 500 | 0 |   | 389.25 |
| 22 | 525 | 0 |   | 389.27 |
| 23 | 550 | 0 |   | 389.19 |
| 24 | 575 | 0 |   | 389.22 |
| 25 | 600 | 0 |   | 389.18 |
| 26 | 625 | 0 |   | 389.14 |
| 27 | 650 | 0 |   | 389.01 |
| 28 | 675 | 0 |   | 389.04 |
| 29 | 700 | 0 |   | 389.00 |
| 30 | 725 | 0 |   | 388.93 |
| 31 | 750 | 0 |   | 388.77 |
| 32 | 775 | 0 |   | 388.70 |
| 33 | 800 | 0 |   | 388.55 |
| 34 | 825 | 0 |   | 388.41 |
| 35 | 850 | 0 |   | 388.33 |
| 36 | 875 | 0 |   | 388.08 |
| 37 | 900 | 0 |   | 387.93 |
| 38 | 925 | 0 |   | 387.78 |
| 39 | 950 | 0 |   | 387.54 |
| 40 | 975 | 0 |   | 387.38 |
| 41 | 1000 | 0 |   | 387.22 |
| 42 | 1025 | 0 |   | 387.07 |
| 43 | 1050 | 0 |   | 386.88 |
| 44 | 1075 | 0 |   | 386.81 |
| 45 | 1100 | 0 |   | 386.76 |
| 46 | 1125 | 0 |   | 386.55 |
| 47 | 1150 | 0 |   | 386.58 |
| 48 | 1175 | 0 |   | 386.49 |
| 49 | 1200 | 0 |   | 386.41 |
| 50 | 1225 | 0 |   | 386.47 |
| 51 | 1250 | 0 |   | 386.38 |
| 52 | 1275 | 0 |   | 386.25 |
| 53 | 1300 | 0 |   | 386.25 |
| 54 | 1325 | 0 |   | 386.21 |
| 55 | 1350 | 0 |   | 386.10 |
| 56 | 1375 | 0 |   | 386.05 |
| 57 | 1400 | 0 |   | 385.92 |
| 58 | 1425 | 0 |   | 385.84 |
| 59 | 1450 | 0 |   | 385.74 |

… (15,394 more rows in the original file)

## RA2\_memo\_to\_David\_Coleman.docx

[Open the file](output/RA2_memo_to_David_Coleman.docx) · Word document, 193 KB

**MEMORANDUM**

**To:** David Coleman  
**From:** Dmitri Taylor  
**Cc:** Karen Estrada  
**Date:** May 22, 2026  
**Subject:** Kessler Fork Mine, Refuse Area 2: closure design for your sign-off

I recommend one design for closing Refuse Area 2 and need your sign-off before we show it to the state (IDNR) on June 3. We gather the thin coal waste onto the Main Pile, cover the pile and the Slurry Cell with 4 feet of our own soil, and treat both acid discharges in one set of ponds that needs no power. It meets the permit’s grading, height and cover rules with no trucked-in soil.

**One item cannot wait for June 3.** Two borings last August hit waste at 166 and 171°F, with steam, on the northeast side of the Main Pile. It is burning or close to it. The state’s February letter says no such condition has been reported. We have had the boring report since September 30. We need to report it now.

#### What I need from you

| **Decision**                    | **My recommendation**                                                                                                                                                  | **By**        |
|---------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------|
| Report the heated waste to IDNR | Yes. Also approve a drilling survey to find its limits. No one works there until the state and MSHA approve a fire plan.                                               | May 26        |
| Sign off on this design         | Yes, as shown in the drawings.                                                                                                                                         | June 1        |
| What happens if soil runs short | Keep the no-trucking rule, but know that it depends on the state accepting the SP-1 pile. If they refuse it, we are 76,000 cubic yards short and the rule cannot hold. | June 1        |
| Who looks after the ponds       | Name an owner and a yearly budget line. This duty has no end date.                                                                                                     | Before July 6 |

#### What we are going to do

(picture)

- **Waste.** We dig up the West Apron and East Pad (108,100 cubic yards) and the foot of stained soil under them (28,000), and put it all on the Main Pile. Those 17 acres go back to pasture. The pile’s steep sides are cut back to the 3-to-1 slope the permit requires. Its finished top is 453.5 feet, half a foot under the limit set for Line 1388.

- **Slurry Cell.** The soft waste stays where it is. We trim the bank around it so rain runs off, then cover it in two layers a season apart.

- **Cover.** The pile and the cell get 40 inches of subsoil and 8 inches of topsoil. That takes 216,400 cubic yards of subsoil and 80,800 of topsoil, the topsoil figure including the pasture and borrow areas. It comes from our stockpiles and Borrow A.

- **Water.** The seep at the pile (S-1) runs down through compost and limestone first. It then joins the old air shaft water (D-2) in settling ponds, a wetland and a limestone bed before it reaches the creek.

- **Timing.** We start July 6. The waste is moved and the main ponds are built by December. Cover and seed are finished by September 10, 2027.

#### Why this way

The only earlier plan is Gerald Olson’s 2019 concept memo. I kept his idea of clearing the two thin areas. The borings and lab work since then rule out most of the rest.

- **He would have put the waste in the Slurry Cell.** The material there is too soft. It can carry 4 feet of soil with a safety factor of about 2. With the waste added, the load would be more than it can hold.

- **He would have used Borrow B and left SP-1 alone.** The lab’s pass/fail screen points the same way, and I believe it is wrong on both. Borrow B holds about 1 percent pyrite sulfur, the kind that makes acid, and its weathered face has already turned acid. The sulfur in SP-1 is nearly all gypsum, which does not. SP-1 has grown its own grass for 40 years.

- **He would have built a separate system for each discharge.** Those do not fit on the ground we have. D-2 carries spare alkalinity that cancels about half of S-1’s acid at the worst reading, so one shared system does fit. His limestone drain for S-1 would plug.

#### What could go wrong

- **Soil runs short.** After every yard is placed, we have 1.2 percent of the subsoil left. Cover that averages just half an inch too thick uses it up. Our backup is about 20,500 cubic yards of clay dug from the pond site, if it passes a lab test. Crews will check depth every 100 feet.

- **The hot area is bigger than we think.** I assumed 77,000 cubic yards. If it is larger, or the fire plan is slow, that corner of the pile will be covered late. The rest of the work can go ahead.

- **The water misses a limit in a wet spring.** The ponds are sized for the worst day we have measured, with no room to spare. Manganese is the weakest point. The limestone bed needs a season or more to start working. We will keep the soda ash tank on site through spring 2028.

- **The ponds are neglected.** They need quarterly flushing and sludge pumped about every four years. The compost will need replacing from time to time. If the D-2 pipe ever plugs, the shaft water could break out somewhere else.

- **Work under Line 1388.** The finished ground will be up to 27 feet higher than today under part of the line. It stays under the agreed limit, but crews need the wire heights from Transmission before they start.

#### What we have to tell the state

Besides the heated waste, Raul Santos should hear these from us before or at the June 3 meeting:

- We want to use SP-1 although the lab flagged it, and not use Borrow B although it passed. I will send him the test data, and I recommend a repeat lab test on both first.

- Soda ash alone may not get manganese down to the permit limit during construction and start-up. We should ask how he wants to handle that period. Both discharges are over the limits as they leave the ground today.

- A shallow grass drainage channel will cross the cleaned West Apron one to four feet below the original ground. The permit asks for original ground there. Without the channel, Borrow A would hold water.

- The bank around the Slurry Cell needs its own stability analysis before we cut it. My hand check is favorable. The 2024 study covered only the Main Pile.
