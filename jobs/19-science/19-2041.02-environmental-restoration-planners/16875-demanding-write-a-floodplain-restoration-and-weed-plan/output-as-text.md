# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Haskell\_Bend\_Plan\_Workbook.xlsx

[Open the file](output/Haskell_Bend_Plan_Workbook.xlsx) · Excel workbook, 110 KB

**Sheet: Read me**

| Haskell Bend Setback Area: supporting workbook to the Habitat Restoration and Weed Control Plan |   |
|---|---|
| April 2026, for the Board meeting of 14 May 2026. Reclamation District No. 2187 (Haskell Bend). |   |
| Sheet | What it holds |
| Acreage | Every unit and part of a unit, its cover, acres and what it is credited to; totals against Exhibit C; the riparian deficit. |
| Roughness | Area-weighted n for each reach at mature cover, against the limits in the 29 January 2026 memorandum; the same check on the 2023 concept; sensitivity. |
| Roughness by season | The same check for each flood season during the work, with everything standing counted. |
| Planting | Plants by unit, species and stock: density, count, order quantity, expected live plants against Exhibit C at Year 3 and Year 5. |
| Survival | How pilot survival was turned into the planting densities. |
| Water | Weekly drip demand in the hottest weeks, by summer, against what W-2 can deliver. |
| Seed and plugs | Seed and plug quantities for the open ground and the oak and elderberry understory. |
| Weed prescriptions | All 40 patches: identity, zones, method, product, rate, dates to March 2029 and after, and what not to do. |
| Weed cover by unit | Present cover of Cal-IPC High-rated weeds in each unit against the Year 3 and Year 5 limits. |
| Herbicide | Estimated product use by year against what is in the locker. |
| Groundwater | Well readings converted from top of casing to ground, and the estimated depth under each unit. |
| 3L stems | Volunteer stems per acre in 3L, 1L and 2L from the seedling plots. |
| Stake-out | State Plane coordinates of the lines that divide units 1M, 2L, 3M and 3H. |
| Pilot data | The 730 pilot records, copied unchanged, which the Survival sheet counts. |
| Convention | Meaning |
| Blue figures | Inputs: taken from the source files or set by the Plan. Change these and the rest recalculates. |
| Black figures | Formulas. |
| Unit parts | 1M-O oak, 1M-G grassland; 2L-R1 first riparian planting, 2L-R2 second (on the bramble footprint), 2L-M meadow; 3M-E elderberry, 3M-O oak, 3M-B native bramble kept; 3H-O oak, 3H-G grassland. |
| Stations | Feet upstream of the downstream property line, as on the 3 April 2026 base map. |
| Year 3 and Year 5 | Counted from the planting winter: winter 2026-27 gives fall 2029 and fall 2031. Weed control and unit 3L are counted from 2026: fall 2029 and fall 2031. |
| Acres | Unit acres are the two-decimal figures on the linework. Unit parts were cut from the same linework to the acres shown. |

**Sheet: Acreage**

| Acreage by unit and cover type |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Acres from Haskell\_Bend\_features.geojson. Values of n from the 29 January 2026 roughness memorandum. Credit under Exhibit C, Table C-1. |   |   |   |   |   |   |   |   |   |
| Part | Unit | Reach | Cover class | What it becomes | Acres | n | Credited to | How established | Planting winter |
| 1B | 1B | 1 | Existing canopy | Existing canopy strip, kept; invasives removed | 1.56 | 0.11 | None (C-1) | Keep | - |
| 1L | 1L | 1 | Riparian | Cottonwood and willow woodland, planted | 4.93 | 0.1 | Riparian | Poles and containers | 2027-28 |
| 1M-O | 1M | 1 | Valley oak | Valley oak woodland (Sta. 8+91 to 10+81) | 0.72 | 0.07 | Valley oak | Acorns and containers | 2027-28 |
| 1M-G | 1M | 1 | Open herbaceous | Native grassland (Sta. 0+00 to 8+91) | 3.9 | 0.035 | Open herbaceous | Seed | 2028-29 |
| 1H | 1H | 1 | Valley oak | Valley oak woodland | 4.53 | 0.07 | Valley oak | Acorns and containers | 2026-27 |
| 1S | 1S | 1 | Levee strip | Levee strip, kept open | 0.75 | 0.028 | None (C-1) | Keep open | - |
| 2B | 2B | 2 | Existing canopy | Existing canopy strip, kept; invasives removed | 1.46 | 0.11 | None (C-1) | Keep | - |
| 2L-R1 | 2L | 2 | Riparian | Native thicket and willow, planted first (Sta. 16+77 to 19+90) | 1.34 | 0.1 | Riparian | Poles and containers | 2026-27 |
| 2L-R2 | 2L | 2 | Riparian | Native thicket and willow on the footprint of bramble W-17 | 1.62 | 0.1 | Riparian | Poles and containers | 2028-29 |
| 2L-M | 2L | 2 | Open herbaceous | Sedge and rush meadow (rest of 2L) | 1.71 | 0.035 | Open herbaceous | Plugs and seed | 2027-28 |
| 2M | 2M | 2 | Open herbaceous | Alkali meadow | 4.29 | 0.035 | Open herbaceous | Release and plugs | 2028-29 |
| 2H | 2H | 2 | Open herbaceous | Native grassland | 3.79 | 0.035 | Open herbaceous | Seed | 2027-28 |
| 2S | 2S | 2 | Levee strip | Levee strip, kept open | 0.67 | 0.028 | None (C-1) | Keep open | - |
| 3B | 3B | 3 | Existing canopy | Existing canopy strip, kept; invasives removed | 1.64 | 0.11 | None (C-1) | Keep | - |
| 3L | 3L | 3 | Riparian | Volunteer willow and cottonwood, kept; no planting, no discing | 5.22 | 0.1 | Riparian | Natural regeneration | None |
| 3M-E | 3M | 3 | Elderberry | Elderberry block around E-1 to E-4 (Sta. 24+24 to 28+62) | 1.8 | 0.055 | Elderberry | Containers | 2027-28 |
| 3M-O | 3M | 3 | Valley oak | Valley oak woodland, with the black walnut saplings (W-27) kept | 3 | 0.07 | Valley oak | Acorns and containers | 2027-28 |
| 3M-B | 3M | 3 | Native bramble kept | California blackberry mat (W-15), kept | 0.17 | 0.1 | None (middle terrace) | Keep | - |
| 3H-O | 3H | 3 | Valley oak | Valley oak woodland, two blocks beside 3M-O | 1 | 0.07 | Valley oak | Acorns and containers | 2028-29 |
| 3H-G | 3H | 3 | Open herbaceous | Native grassland | 3.61 | 0.035 | Open herbaceous | Seed | 2028-29 |
| 3S | 3S | 3 | Levee strip | Levee strip, kept open | 0.79 | 0.028 | None (C-1) | Keep open | - |
| Total |   |   |   |   | 48.5 |   |   |   |   |
| Check |   |   |   | Setback Area, acres | 48.5 |   |   |   |   |
| Acres by unit |   |   |   |   |   |   |   |   |   |
| Unit | Riparian | Valley oak | Elderberry | Open herbaceous | Canopy strip | Levee | Native bramble kept | Unit total | On linework |
| 1B | 0 | 0 | 0 | 0 | 1.56 | 0 | 0 | 1.56 | 1.56 |
| 1L | 4.93 | 0 | 0 | 0 | 0 | 0 | 0 | 4.93 | 4.93 |
| 1M | 0 | 0.72 | 0 | 3.9 | 0 | 0 | 0 | 4.62 | 4.62 |
| 1H | 0 | 4.53 | 0 | 0 | 0 | 0 | 0 | 4.53 | 4.53 |
| 1S | 0 | 0 | 0 | 0 | 0 | 0.75 | 0 | 0.75 | 0.75 |
| 2B | 0 | 0 | 0 | 0 | 1.46 | 0 | 0 | 1.46 | 1.46 |
| 2L | 2.96 | 0 | 0 | 1.71 | 0 | 0 | 0 | 4.67 | 4.67 |
| 2M | 0 | 0 | 0 | 4.29 | 0 | 0 | 0 | 4.29 | 4.29 |
| 2H | 0 | 0 | 0 | 3.79 | 0 | 0 | 0 | 3.79 | 3.79 |
| 2S | 0 | 0 | 0 | 0 | 0 | 0.67 | 0 | 0.67 | 0.67 |
| 3B | 0 | 0 | 0 | 0 | 1.64 | 0 | 0 | 1.64 | 1.64 |
| 3L | 5.22 | 0 | 0 | 0 | 0 | 0 | 0 | 5.22 | 5.22 |
| 3M | 0 | 3 | 1.8 | 0 | 0 | 0 | 0.17 | 4.97 | 4.97 |
| 3H | 0 | 1 | 0 | 3.61 | 0 | 0 | 0 | 4.61 | 4.61 |
| 3S | 0 | 0 | 0 | 0 | 0 | 0.79 | 0 | 0.79 | 0.79 |
| Total | 13.11 | 9.25 | 1.8 | 17.3 | 4.66 | 2.21 | 0.17 | 48.5 | 48.5 |
| Against Exhibit C, Table C-1 |   |   |   |   |   |   |   |   |   |
|   |   |   | Cover type | Working | Required | Provided | Over (+) or short (-) |   |   |
|   |   |   | Riparian | 1L 4.93 + 2L-R1 1.34 + 2L-R2 1.62 + 3L 5.22 | 15.5 | 13.11 | -2.39 |   |   |
|   |   |   | Valley oak | 1H 4.53 + 1M-O 0.72 + 3M-O 3.00 + 3H-O 1.00 | 7 | 9.25 | 2.25 |   |   |
|   |   |   | Elderberry | 3M-E | 1.8 | 1.8 | 0 |   |   |
|   |   |   | Open herbaceous | 1M-G 3.90 + 2L-M 1.71 + 2M 4.29 + 2H 3.79 + 3H-G 3.61 | 15 | 17.3 | 2.3 |   |   |
| Riparian deficit under C-3 |   |   |   |   |   |   |   |   |   |
|   |   |   | Riparian short of 15.5 acres |   |   |   | 2.39 |   |   |
|   |   |   | of which: low benches are smaller than 15.5 acres (terraces too dry) |   |   |   | 0.68 |   |   |
|   |   |   | of which: 2L held to 2.96 acres by the Reach 2 roughness limit |   |   |   | 1.71 |   |   |
|   |   |   | Oak woodland above the 7.0 acres in Table C-1 |   |   |   | 2.25 |   |   |
|   |   |   | Riparian acres met by that oak at 1.5 to 1 (limit 1.5 acres) |   |   |   | 1.5 |   |   |
|   |   |   | Deficit to be stated in the Plan (C-3.2) |   |   |   | 0.89 |   |   |

**Sheet: Roughness**

| Roughness check at mature cover, by reach |   |   |   |   |
|---|---|---|---|---|
| Method: section 3 of the 29 January 2026 memorandum. Acres times n, summed for the five units, divided by the acres of the reach. Five decimals are shown so that the margin can be seen. |   |   |   |   |
| Cover | n | Reach 1, ac | Reach 2, ac | Reach 3, ac |
| Levee strip | 0.028 | 0.75 | 0.67 | 0.79 |
| Open herbaceous | 0.035 | 3.9 | 9.79 | 3.61 |
| Elderberry | 0.055 | 0 | 0 | 1.8 |
| Valley oak | 0.07 | 5.25 | 0 | 4 |
| Riparian | 0.1 | 4.93 | 2.96 | 5.22 |
| Native bramble kept | 0.1 | 0 | 0 | 0.17 |
| Existing canopy | 0.11 | 1.56 | 1.46 | 1.64 |
| Acres of reach |   | 16.39 | 14.88 | 17.23 |
| Sum of acres x n |   | 1.1896 | 0.818 | 1.2469 |
| Area-weighted n |   | 0.0726 | 0.055 | 0.0724 |
| Limit |   | 0.073 | 0.055 | 0.073 |
| Within the limit? |   | Yes | Yes | Yes |
| Room left, acres of riparian in place of grass |   | 0.1057 | 0.006 | 0.168 |
| Most riparian or bramble cover Reach 2 can carry, if 2M, 2H and the rest of 2L stay open |   |   |   |   |
| (0.0550 x acres - canopy - levee - all else at 0.035) / (0.100 - 0.035) |   |   | 2.966 |   |
| 2023 concept layout, checked the same way |   |   |   |   |
| Cover | n | Reach 1, ac | Reach 2, ac | Reach 3, ac |
| Levee strip | 0.028 | 0.75 | 0.67 | 0.79 |
| Open herbaceous | 0.035 | 0 | 3.79 | 0 |
| Elderberry | 0.055 | 0 | 0 | 1.8 |
| Valley oak | 0.07 | 4.53 | 4.29 | 7.78 |
| Riparian | 0.1 | 9.55 | 4.67 | 5.22 |
| Existing canopy | 0.11 | 1.56 | 1.46 | 1.64 |
| Area-weighted n |   | 0.0894 | 0.0725 | 0.0794 |
| Within the limit? |   | NO | NO | NO |
| Sensitivity |   |   |   |   |
| Case | n | Reach 1 | Reach 2 | Reach 3 |
| Walnut saplings W-27 (0.21 ac) charged at 0.100 instead of 0.070 |   |   |   | 0.0727 |
| Reach 2 if riparian in 2L were 3.00 acres, not 2.96 |   |   | 0.0551 |   |

**Sheet: Roughness by season**

| Roughness in each flood season (1 November to 15 April) during the work |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Young plantings are charged at their mature n, and everything standing is counted, as section 4 of the memorandum requires. Bramble patches are charged at 0.100 until removed. |   |   |   |   |   |   |   |   |   |   |
| Weed patches inside the canopy strips (fig, giant reed, red sesbania) are already inside the 0.110 charged to those strips. |   |   |   |   |   |   |   |   |   |   |
| Flood season | Reach | Canopy, 0.110 | Levee, 0.028 | Riparian or bramble, 0.100 | Oak, 0.070 | Elderberry, 0.055 | Open ground, 0.035 | n | Limit | What stands in the reach |
| 2025-26 (now) | 1 | 1.56 | 0.75 | 0.31 | 0 | 0 | 13.77 | 0.043 | 0.073 | Bramble W-14, W-16 and W-18 in 1L |
| 2025-26 (now) | 2 | 1.46 | 0.67 | 1.62 | 0 | 0 | 11.13 | 0.0491 | 0.055 | Bramble W-17 |
| 2025-26 (now) | 3 | 1.64 | 0.79 | 5.6 | 0 | 0 | 9.2 | 0.0629 | 0.073 | 3L volunteers; native bramble W-15; walnut saplings W-27 (charged at 0.100 until the oaks go in) |
| 2026-27 | 1 | 1.56 | 0.75 | 0.31 | 4.53 | 0 | 9.24 | 0.0527 | 0.073 | 1H planted; brambles in 1L counted as still standing |
| 2026-27 | 2 | 1.46 | 0.67 | 2.96 | 0 | 0 | 9.79 | 0.055 | 0.055 | 2L-R1 planted 1.34 ac; all of W-17 still standing 1.62 ac |
| 2026-27 | 3 | 1.64 | 0.79 | 5.6 | 0 | 0 | 9.2 | 0.0629 | 0.073 | No change |
| 2027-28 | 1 | 1.56 | 0.75 | 4.93 | 5.25 | 0 | 3.9 | 0.0726 | 0.073 | 1L and 1M-O planted |
| 2027-28 | 2 | 1.46 | 0.67 | 2.36 | 0 | 0 | 10.39 | 0.0524 | 0.055 | 2L-R1 1.34 ac; W-17 cut back to 1.02 ac |
| 2027-28 | 3 | 1.64 | 0.79 | 5.39 | 3 | 1.8 | 4.61 | 0.0703 | 0.073 | 3M-E and 3M-O planted |
| 2028-29 | 1 | 1.56 | 0.75 | 4.93 | 5.25 | 0 | 3.9 | 0.0726 | 0.073 | No change |
| 2028-29 | 2 | 1.46 | 0.67 | 2.96 | 0 | 0 | 9.79 | 0.055 | 0.055 | 2L-R1 1.34 ac; W-17 gone; 2L-R2 planted 1.62 ac |
| 2028-29 | 3 | 1.64 | 0.79 | 5.39 | 4 | 1.8 | 3.61 | 0.0724 | 0.073 | 3H-O planted |
| 2029-30 on | 1 | 1.56 | 0.75 | 4.93 | 5.25 | 0 | 3.9 | 0.0726 | 0.073 | Final cover |
| 2029-30 on | 2 | 1.46 | 0.67 | 2.96 | 0 | 0 | 9.79 | 0.055 | 0.055 | Final cover |
| 2029-30 on | 3 | 1.64 | 0.79 | 5.39 | 4 | 1.8 | 3.61 | 0.0724 | 0.073 | Final cover |
| Fallback 2028-29 | 1 | 1.56 | 0.75 | 4.93 | 5.25 | 0 | 3.9 | 0.0726 | 0.073 |   |
| Fallback 2028-29 | 2 | 1.46 | 0.67 | 2.96 | 0 | 0 | 9.79 | 0.055 | 0.055 | If the thicket test fails: 0.40 ac of W-17 held, 1.22 ac of 2L-R2 planted |
| Fallback 2028-29 | 3 | 1.64 | 0.79 | 5.39 | 4 | 1.8 | 3.61 | 0.0724 | 0.073 |   |
| All within limits? |   | Yes |   |   |   |   |   |   |   |   |

**Sheet: Planting**

| Planting quantities by unit, species and stock type |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Count = acres x plants per acre, rounded up. Order = count plus 10% for poles, 5% for containers, 3 sound acorns to a spot. Expected live = plants per acre x design survival from the Survival sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Unit 3L is not planted: it already carries about 1,744 native woody stems an acre. 2L-R2 and 3H-O are planted 10% denser because no replanting is possible after 31 March 2029 (C-6.1). |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part | Acres | Planting winter | Code | Species | Scientific name | Stock | Plants per acre | Count | Order | Design survival, Yr 3 | Live per acre, Yr 3 | Design survival, Yr 5 | Live per acre, Yr 5 | Share of live stems, Yr 5 |
| 2L-R1 | 1.34 | 2026-27 | SALA | arroyo willow | Salix lasiolepis | pole | 60 | 81 | 90 | 0.7691 | 46.1439 | 0.7514 | 45.083 | 0.1627 |
| 2L-R1 | 1.34 | 2026-27 | SAGO | Goodding's black willow | Salix gooddingii | pole | 45 | 61 | 68 | 0.7964 | 35.8388 | 0.774 | 34.8291 | 0.1257 |
| 2L-R1 | 1.34 | 2026-27 | POFR | Fremont cottonwood | Populus fremontii | pole | 25 | 34 | 38 | 0.7689 | 19.2227 | 0.7466 | 18.6654 | 0.0674 |
| 2L-R1 | 1.34 | 2026-27 | SAEX | sandbar willow | Salix exigua | pole | 20 | 27 | 30 | 0.7691 | 15.3813 | 0.7514 | 15.0277 | 0.0542 |
| 2L-R1 | 1.34 | 2026-27 | ROCA | California rose | Rosa californica | container | 90 | 121 | 128 | 0.7248 | 65.2345 | 0.7074 | 63.6624 | 0.2298 |
| 2L-R1 | 1.34 | 2026-27 | RUUR | California blackberry | Rubus ursinus | container | 80 | 108 | 114 | 0.7709 | 61.6732 | 0.7492 | 59.9356 | 0.2163 |
| 2L-R1 | 1.34 | 2026-27 | BASA | mulefat | Baccharis salicifolia | container | 60 | 81 | 86 | 0.6816 | 40.8952 | 0.6643 | 39.8597 | 0.1439 |
| 2L-R1 |   |   |   | Total |   |   | 380 | 513 |   |   | 284.39 |   | 277.063 | 0.2298 |
| 1H | 4.53 | 2026-27 | QULO | valley oak | Quercus lobata | acorn spot, caged | 60 | 272 | 816 | 0.5967 | 35.802 | 0.575 | 34.4997 | 0.3691 |
| 1H | 4.53 | 2026-27 | QULO | valley oak | Quercus lobata | container, tubed | 30 | 136 | 143 | 0.7699 | 23.0972 | 0.7432 | 22.2959 | 0.2386 |
| 1H | 4.53 | 2026-27 | BAPI | coyote brush | Baccharis pilularis | container | 27 | 123 | 130 | 0.7151 | 19.3065 | 0.6937 | 18.73 | 0.2004 |
| 1H | 4.53 | 2026-27 | ROCA | California rose | Rosa californica | container | 27 | 123 | 130 | 0.6816 | 18.4028 | 0.6643 | 17.9369 | 0.1919 |
| 1H |   |   |   | Total |   |   | 144 | 654 |   |   | 96.6085 |   | 93.4624 | 0.3691 |
| 1L | 4.93 | 2027-28 | POFR | Fremont cottonwood | Populus fremontii | pole | 90 | 444 | 489 | 0.7689 | 69.2017 | 0.7466 | 67.1954 | 0.2823 |
| 1L | 4.93 | 2027-28 | SAGO | Goodding's black willow | Salix gooddingii | pole | 90 | 444 | 489 | 0.7964 | 71.6777 | 0.774 | 69.6582 | 0.2926 |
| 1L | 4.93 | 2027-28 | SALA | arroyo willow | Salix lasiolepis | pole | 50 | 247 | 272 | 0.7691 | 38.4532 | 0.7514 | 37.5691 | 0.1578 |
| 1L | 4.93 | 2027-28 | BASA | mulefat | Baccharis salicifolia | container | 30 | 148 | 156 | 0.6816 | 20.4476 | 0.6643 | 19.9298 | 0.0837 |
| 1L | 4.93 | 2027-28 | ROCA | California rose | Rosa californica | container | 30 | 148 | 156 | 0.7248 | 21.7448 | 0.7074 | 21.2208 | 0.0891 |
| 1L | 4.93 | 2027-28 | RUUR | California blackberry | Rubus ursinus | container | 30 | 148 | 156 | 0.7709 | 23.1275 | 0.7492 | 22.4759 | 0.0944 |
| 1L |   |   |   | Total |   |   | 320 | 1579 |   |   | 244.653 |   | 238.049 | 0.2926 |
| 1M-O | 0.72 | 2027-28 | QULO | valley oak | Quercus lobata | acorn spot, caged | 60 | 44 | 132 | 0.5967 | 35.802 | 0.575 | 34.4997 | 0.3691 |
| 1M-O | 0.72 | 2027-28 | QULO | valley oak | Quercus lobata | container, tubed | 30 | 22 | 24 | 0.7699 | 23.0972 | 0.7432 | 22.2959 | 0.2386 |
| 1M-O | 0.72 | 2027-28 | BAPI | coyote brush | Baccharis pilularis | container | 27 | 20 | 21 | 0.7151 | 19.3065 | 0.6937 | 18.73 | 0.2004 |
| 1M-O | 0.72 | 2027-28 | ROCA | California rose | Rosa californica | container | 27 | 20 | 21 | 0.6816 | 18.4028 | 0.6643 | 17.9369 | 0.1919 |
| 1M-O |   |   |   | Total |   |   | 144 | 106 |   |   | 96.6085 |   | 93.4624 | 0.3691 |
| 3M-O | 3 | 2027-28 | QULO | valley oak | Quercus lobata | acorn spot, caged | 60 | 180 | 540 | 0.5967 | 35.802 | 0.575 | 34.4997 | 0.3691 |
| 3M-O | 3 | 2027-28 | QULO | valley oak | Quercus lobata | container, tubed | 30 | 90 | 95 | 0.7699 | 23.0972 | 0.7432 | 22.2959 | 0.2386 |
| 3M-O | 3 | 2027-28 | BAPI | coyote brush | Baccharis pilularis | container | 27 | 81 | 86 | 0.7151 | 19.3065 | 0.6937 | 18.73 | 0.2004 |
| 3M-O | 3 | 2027-28 | ROCA | California rose | Rosa californica | container | 27 | 81 | 86 | 0.6816 | 18.4028 | 0.6643 | 17.9369 | 0.1919 |
| 3M-O |   |   |   | Total |   |   | 144 | 432 |   |   | 96.6085 |   | 93.4624 | 0.3691 |
| 3M-E | 1.8 | 2027-28 | SANI | blue elderberry | Sambucus nigra ssp. caerulea | container, tubed | 92 | 166 | 175 | 0.7319 | 67.3384 | 0.7172 | 65.9779 | 0.503 |
| 3M-E | 1.8 | 2027-28 | ROCA | California rose | Rosa californica | container | 48 | 87 | 92 | 0.6816 | 32.7161 | 0.6643 | 31.8878 | 0.2431 |
| 3M-E | 1.8 | 2027-28 | BAPI | coyote brush | Baccharis pilularis | container | 48 | 87 | 92 | 0.7151 | 34.3226 | 0.6937 | 33.2978 | 0.2539 |
| 3M-E |   |   |   | Total |   |   | 188 | 340 |   |   | 134.377 |   | 131.163 | 0.503 |
| 2L-R2 | 1.62 | 2028-29 | SALA | arroyo willow | Salix lasiolepis | pole | 50 | 81 | 90 | 0.7691 | 38.4532 | 0.7514 | 37.5691 | 0.1522 |
| 2L-R2 | 1.62 | 2028-29 | SAGO | Goodding's black willow | Salix gooddingii | pole | 50 | 81 | 90 | 0.7964 | 39.8209 | 0.774 | 38.699 | 0.1568 |
| 2L-R2 | 1.62 | 2028-29 | POFR | Fremont cottonwood | Populus fremontii | pole | 45 | 73 | 81 | 0.7689 | 34.6008 | 0.7466 | 33.5977 | 0.1361 |
| 2L-R2 | 1.62 | 2028-29 | SAEX | sandbar willow | Salix exigua | pole | 20 | 33 | 37 | 0.7691 | 15.3813 | 0.7514 | 15.0277 | 0.0609 |
| 2L-R2 | 1.62 | 2028-29 | ROCA | California rose | Rosa californica | container | 116 | 188 | 198 | 0.7248 | 84.0801 | 0.7074 | 82.0537 | 0.3325 |
| 2L-R2 | 1.62 | 2028-29 | BASA | mulefat | Baccharis salicifolia | container | 60 | 98 | 103 | 0.6816 | 40.8952 | 0.6643 | 39.8597 | 0.1615 |
| 2L-R2 |   |   |   | Total |   |   | 341 | 554 |   |   | 253.232 |   | 246.807 | 0.3325 |
| 3H-O | 1 | 2028-29 | QULO | valley oak | Quercus lobata | acorn spot, caged | 66 | 66 | 198 | 0.5967 | 39.3822 | 0.575 | 37.9497 | 0.3677 |
| 3H-O | 1 | 2028-29 | QULO | valley oak | Quercus lobata | container, tubed | 33 | 33 | 35 | 0.7699 | 25.4069 | 0.7432 | 24.5254 | 0.2376 |
| 3H-O | 1 | 2028-29 | BAPI | coyote brush | Baccharis pilularis | container | 30 | 30 | 32 | 0.7151 | 21.4516 | 0.6937 | 20.8111 | 0.2016 |
| 3H-O | 1 | 2028-29 | ROCA | California rose | Rosa californica | container | 30 | 30 | 32 | 0.6816 | 20.4476 | 0.6643 | 19.9298 | 0.1931 |
| 3H-O |   |   |   | Total |   |   | 159 | 159 |   |   | 106.688 |   | 103.216 | 0.3677 |
| Against the performance standards in Exhibit C, Table C-2 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Part | Acres |   |   | What is counted |   |   | Need Yr 3 | Expect Yr 3 | Margin |   | Need Yr 5 | Expect Yr 5 | Margin | Met? |
| 2L-R1 | 1.34 |   |   | Live native woody stems per acre |   |   | 220 | 284.39 | 0.2927 |   | 180 | 277.063 | 0.5392 | Yes |
| 1H | 4.53 |   |   | Live valley oak per acre |   |   | 55 | 58.8992 | 0.0709 |   | 50 | 56.7956 | 0.1359 | Yes |
| 1H | 4.53 |   |   | Other native woody plants per acre |   |   | 35 | 37.7093 | 0.0774 |   | 30 | 36.6669 | 0.2222 | Yes |
| 1L | 4.93 |   |   | Live native woody stems per acre |   |   | 220 | 244.653 | 0.1121 |   | 180 | 238.049 | 0.3225 | Yes |
| 1M-O | 0.72 |   |   | Live valley oak per acre |   |   | 55 | 58.8992 | 0.0709 |   | 50 | 56.7956 | 0.1359 | Yes |
| 1M-O | 0.72 |   |   | Other native woody plants per acre |   |   | 35 | 37.7093 | 0.0774 |   | 30 | 36.6669 | 0.2222 | Yes |
| 3M-O | 3 |   |   | Live valley oak per acre |   |   | 55 | 58.8992 | 0.0709 |   | 50 | 56.7956 | 0.1359 | Yes |
| 3M-O | 3 |   |   | Other native woody plants per acre |   |   | 35 | 37.7093 | 0.0774 |   | 30 | 36.6669 | 0.2222 | Yes |

… (25 more rows in the original file)

**Sheet: Survival**

| Pilot survival and the figures used for design |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Design survival at Year 3 is the one-sided 80% lower confidence bound (Wilson) on the October 2025 count. That count is nearly four years after planting and follows a summer without water, so it is on the safe side for Year 3. |   |   |   |   |   |   |   |   |   |   |   |   |
| Year 5 carries the yearly loss seen between October 2023 and October 2025 forward one more year. The pilot has no count at Year 3 or Year 5, so these are estimates. Counts are live COUNTIFS on the Pilot data sheet. |   |   |   |   |   |   |   |   |   |   |   |   |
| z for 80% one-sided |   |   | 0.8416 |   |   |   |   |   |   |   |   |   |
| Plot | Species | Stock | Protection | Planted | Alive Oct 2022 | Alive Oct 2023 | Alive Oct 2025 | Survival Oct 2025 | Design survival, Year 3 | Yearly factor after 2023 | Design survival, Year 5 | Use in the Plan |
| Low | POFR | pole | none | 40 | 37 | 35 | 33 | 0.825 | 0.7689 | 0.971 | 0.7466 | Yes |
| Low | POFR | container | none | 60 | 56 | 50 | 45 | 0.75 | 0.7002 | 0.9487 | 0.6643 | No: poles survive as well and need no water |
| Low | SAGO | pole | none | 40 | 38 | 36 | 34 | 0.85 | 0.7964 | 0.9718 | 0.774 | Yes |
| Low | SAGO | container | none | 50 | 47 | 42 | 38 | 0.76 | 0.7058 | 0.9512 | 0.6713 | No: poles do better |
| Low | SALA | pole | none | 25 | 24 | 22 | 21 | 0.84 | 0.7691 | 0.977 | 0.7514 | Yes; also stands in for sandbar willow, not in the pilot |
| Low | BASA | container | none | 25 | 22 | 20 | 19 | 0.76 | 0.6816 | 0.9747 | 0.6643 | Yes |
| Low | ROCA | container | none | 25 | 23 | 21 | 20 | 0.8 | 0.7248 | 0.9759 | 0.7074 | Yes |
| Low | RUUR | container | none | 20 | 19 | 18 | 17 | 0.85 | 0.7709 | 0.9718 | 0.7492 | Yes, in 1L and 2L-R1 |
| High | POFR | container | none | 30 | 29 | 25 | 5 | 0.1667 | 0.1172 | 0.4472 | 0.0524 | No: 25 of 30 alive in 2023, 5 after water was removed |
| High | POFR | pole | none | 80 | 31 | 14 | 5 | 0.0625 | 0.0433 | 0.5976 | 0.0259 | No |
| High | SAGO | container | none | 20 | 19 | 16 | 2 | 0.1 | 0.0565 | 0.3536 | 0.02 | No |
| High | SAGO | pole | none | 60 | 18 | 6 | 2 | 0.0333 | 0.0186 | 0.5774 | 0.0108 | No |
| High | QULO | acorn | cage | 60 | 47 | 42 | 39 | 0.65 | 0.5967 | 0.9636 | 0.575 | Yes: two thirds of the oaks |
| High | QULO | acorn | none | 40 | 16 | 10 | 8 | 0.2 | 0.1522 | 0.8944 | 0.1361 | No: browsed |
| High | QULO | container | tube | 50 | 48 | 44 | 41 | 0.82 | 0.7699 | 0.9653 | 0.7432 | Yes: one third of the oaks |
| High | QULO | container | none | 30 | 22 | 17 | 14 | 0.4667 | 0.3917 | 0.9075 | 0.3554 | No: browsed |
| High | BAPI | container | none | 20 | 19 | 17 | 16 | 0.8 | 0.7151 | 0.9701 | 0.6937 | Yes |
| High | ROCA | container | none | 25 | 23 | 20 | 19 | 0.76 | 0.6816 | 0.9747 | 0.6643 | Yes |
| High | SANI | container | tube | 30 | 28 | 25 | 24 | 0.8 | 0.7319 | 0.9798 | 0.7172 | Yes |

**Sheet: Water**

| Drip demand in the hottest weeks against the supply from W-2 |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Supply and gallons per plant are from the 8 April 2026 field operations message. Each planting is watered for three summers, the most C-6.2 allows and the same as the pilot. Poles are not watered. |   |   |   |   |   |   |   |   |   |
| Flow at manifold, gal/min | 11 |   |   |   |   |   |   |   |   |
| Hours a day in July | 8 |   |   |   |   |   |   |   |   |
| Days a week | 6 |   |   |   |   |   |   |   |   |
| Supply, gallons a week | 31680 |   |   |   |   |   |   |   |   |
| Container, low bench, gal/week | 15 |   |   |   |   |   |   |   |   |
| Container, terrace, gal/week | 10 |   |   |   |   |   |   |   |   |
| Caged acorn spot, gal/week | 4 |   |   |   |   |   |   |   |   |
| Part | Planting winter | Containers | Acorn spots | Gallons a week | 2027 | 2028 | 2029 | 2030 | 2031 |
| 2L-R1 | 2026-27 | 310 | 0 | 4650 | 4650 | 4650 | 4650 | 0 | 0 |
| 1H | 2026-27 | 382 | 272 | 4908 | 4908 | 4908 | 4908 | 0 | 0 |
| 1L | 2027-28 | 444 | 0 | 6660 | 0 | 6660 | 6660 | 6660 | 0 |
| 1M-O | 2027-28 | 62 | 44 | 796 | 0 | 796 | 796 | 796 | 0 |
| 3M-O | 2027-28 | 252 | 180 | 3240 | 0 | 3240 | 3240 | 3240 | 0 |
| 3M-E | 2027-28 | 340 | 0 | 3400 | 0 | 3400 | 3400 | 3400 | 0 |
| 2L-R2 | 2028-29 | 286 | 0 | 4290 | 0 | 0 | 4290 | 4290 | 4290 |
| 3H-O | 2028-29 | 93 | 66 | 1194 | 0 | 0 | 1194 | 1194 | 1194 |
| Total |   | 2169 | 562 | 29138 | 9558 | 23654 | 29138 | 19580 | 5484 |
| Share of supply |   |   |   |   | 0.3017 | 0.7467 | 0.9198 | 0.6181 | 0.1731 |
| Pump hours a week (48 available) |   |   |   |   | 14.4818 | 35.8394 | 44.1485 | 29.6667 | 8.3091 |
| What the 2023 concept would have needed |   |   |   |   |   |   |   |   |   |
| Riparian on low benches: 14.82 ac x 240 x 15 | 53352 |   |   |   |   |   |   |   |   |
| Riparian on 1M: 4.62 ac x 240 x 10 | 11088 |   |   |   |   |   |   |   |   |
| Oak: 16.60 ac x 110 x 10 | 18260 |   |   |   |   |   |   |   |   |
| Total, gallons a week | 82700 |   |   |   |   |   |   |   |   |
| Times the supply | 2.6105 |   |   |   |   |   |   |   |   |

**Sheet: Seed and plugs**

| Seed and plugs |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Seed is pure live seed, broadcast and harrowed, because the District has no seed drill. Rates and plug spacing (about 4 ft) are the Plan's professional judgment; the pilot did not test them. |   |   |   |   |   |   |   |
| C-6.3: all seed and plugs must come from collections on the Sacramento Valley floor or the lower Cosumnes and Mokelumne drainages. Oak and elderberry plantings are seeded at half rate, leaving 3 ft bare around each plant. |   |   |   |   |   |   |   |
| Where | Acres | Mix | Species | Scientific name | Lb PLS per acre | Pounds | Sowing |
| 2H | 3.79 | Upland grass | purple needlegrass | Stipa pulchra | 10 | 37.9 | Nov 2027 |
| 2H | 3.79 | Upland grass | blue wildrye | Elymus glaucus | 6 | 22.74 | Nov 2027 |
| 2H | 3.79 | Upland grass | creeping wildrye | Elymus triticoides | 3 | 11.37 | Nov 2027 |
| 2H | 3.79 | Upland grass | meadow barley | Hordeum brachyantherum | 5 | 18.95 | Nov 2027 |
| 1M-G | 3.9 | Upland grass | purple needlegrass | Stipa pulchra | 10 | 39 | Nov 2028 |
| 1M-G | 3.9 | Upland grass | blue wildrye | Elymus glaucus | 6 | 23.4 | Nov 2028 |
| 1M-G | 3.9 | Upland grass | creeping wildrye | Elymus triticoides | 3 | 11.7 | Nov 2028 |
| 1M-G | 3.9 | Upland grass | meadow barley | Hordeum brachyantherum | 5 | 19.5 | Nov 2028 |
| 3H-G | 3.61 | Upland grass | purple needlegrass | Stipa pulchra | 10 | 36.1 | Nov 2028 |
| 3H-G | 3.61 | Upland grass | blue wildrye | Elymus glaucus | 6 | 21.66 | Nov 2028 |
| 3H-G | 3.61 | Upland grass | creeping wildrye | Elymus triticoides | 3 | 10.83 | Nov 2028 |
| 3H-G | 3.61 | Upland grass | meadow barley | Hordeum brachyantherum | 5 | 18.05 | Nov 2028 |
| 1H | 4.53 | Upland grass, half rate | purple needlegrass | Stipa pulchra | 5 | 22.65 | Nov 2026 |
| 1H | 4.53 | Upland grass, half rate | blue wildrye | Elymus glaucus | 3 | 13.59 | Nov 2026 |
| 1H | 4.53 | Upland grass, half rate | creeping wildrye | Elymus triticoides | 1.5 | 6.795 | Nov 2026 |
| 1H | 4.53 | Upland grass, half rate | meadow barley | Hordeum brachyantherum | 2.5 | 11.325 | Nov 2026 |
| 1M-O | 0.72 | Upland grass, half rate | purple needlegrass | Stipa pulchra | 5 | 3.6 | Nov 2027 |
| 1M-O | 0.72 | Upland grass, half rate | blue wildrye | Elymus glaucus | 3 | 2.16 | Nov 2027 |
| 1M-O | 0.72 | Upland grass, half rate | creeping wildrye | Elymus triticoides | 1.5 | 1.08 | Nov 2027 |
| 1M-O | 0.72 | Upland grass, half rate | meadow barley | Hordeum brachyantherum | 2.5 | 1.8 | Nov 2027 |
| 3M-O | 3 | Upland grass, half rate | purple needlegrass | Stipa pulchra | 5 | 15 | Nov 2027 |
| 3M-O | 3 | Upland grass, half rate | blue wildrye | Elymus glaucus | 3 | 9 | Nov 2027 |
| 3M-O | 3 | Upland grass, half rate | creeping wildrye | Elymus triticoides | 1.5 | 4.5 | Nov 2027 |
| 3M-O | 3 | Upland grass, half rate | meadow barley | Hordeum brachyantherum | 2.5 | 7.5 | Nov 2027 |
| 3H-O | 1 | Upland grass, half rate | purple needlegrass | Stipa pulchra | 5 | 5 | Nov 2028 |
| 3H-O | 1 | Upland grass, half rate | blue wildrye | Elymus glaucus | 3 | 3 | Nov 2028 |
| 3H-O | 1 | Upland grass, half rate | creeping wildrye | Elymus triticoides | 1.5 | 1.5 | Nov 2028 |
| 3H-O | 1 | Upland grass, half rate | meadow barley | Hordeum brachyantherum | 2.5 | 2.5 | Nov 2028 |
| 3M-E | 1.8 | Upland grass, half rate | purple needlegrass | Stipa pulchra | 5 | 9 | Nov 2027 |
| 3M-E | 1.8 | Upland grass, half rate | blue wildrye | Elymus glaucus | 3 | 5.4 | Nov 2027 |
| 3M-E | 1.8 | Upland grass, half rate | creeping wildrye | Elymus triticoides | 1.5 | 2.7 | Nov 2027 |
| 3M-E | 1.8 | Upland grass, half rate | meadow barley | Hordeum brachyantherum | 2.5 | 4.5 | Nov 2027 |
| 2L-M | 1.71 | Meadow | meadow barley | Hordeum brachyantherum | 8 | 13.68 | Nov 2027 |
| 2L-M | 1.71 | Meadow | creeping wildrye | Elymus triticoides | 4 | 6.84 | Nov 2027 |
| Total |   |   |   |   |   | 424.32 |   |
| purple needlegrass |   |   |   | Stipa pulchra |   | 168.25 |   |
| blue wildrye |   |   |   | Elymus glaucus |   | 100.95 |   |
| creeping wildrye |   |   |   | Elymus triticoides |   | 57.315 |   |
| meadow barley |   |   |   | Hordeum brachyantherum |   | 97.805 |   |
| Where | Acres |   | Species | Scientific name | Plugs per acre | Plugs | Planting |
| 2L-M | 1.71 |   | Santa Barbara sedge | Carex barbarae | 1360 | 2326 | Dec 2027-Jan 2028 |
| 2L-M | 1.71 |   | creeping wildrye | Elymus triticoides | 820 | 1403 | Dec 2027-Jan 2028 |
| 2L-M | 1.71 |   | Baltic rush | Juncus balticus | 542 | 927 | Dec 2027-Jan 2028 |
| 2M (W-19 and W-20 footprints) | 2.07 |   | saltgrass | Distichlis spicata | 1905 | 3944 | Dec 2028-Feb 2029 |
| 2M (W-19 and W-20 footprints) | 2.07 |   | alkali sacaton | Sporobolus airoides | 545 | 1129 | Dec 2028-Feb 2029 |
| 2M (W-19 and W-20 footprints) | 2.07 |   | alkali heath | Frankenia salina | 272 | 564 | Dec 2028-Feb 2029 |
| Total |   |   |   |   |   | 10293 |   |

**Sheet: Weed prescriptions**

| Treatment prescription for every patch in the weed register |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Register data from Weed\_patch\_register.xlsx; zones computed from the linework. Product labels and the applicator's written recommendation govern if they differ from a rate here. Rates assume 4 lb acid equivalent a gallon (aquatic glyphosate) and 3 lb (upland); check the jug. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Zones: 200 ft = ground disturbance only 1 May-1 Oct (BIO-1). N-1 circle = no heavy equipment 1 Mar-15 Sept within 1,320 ft (BIO-2). 165 ft = work Aug-Feb where feasible (BIO-3). Colony = within 300 ft of W-17, no entry 15 Mar until the biologist clears it (this Plan). Blue rows are native plants to … |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Patch | Mapped as | What it is | Action | Unit part | Stations | Gross acres | Cover | Net acres | Cal-IPC High? | Share in 200 ft | Share in N-1 circle | Share in 165 ft | Share in colony buffer | Method | Product |
| W-01 | giant reed | giant reed | Control | 3B | 30+22 to 31+86 | 0.16 | 0.85 | 0.136 | High | 1 | 0 | 0 | 0 | Spray leaves from a backpack; leave canes standing until dead | Glyphosate, aquatic label |
| W-02 | giant reed | giant reed | Control | 3B | 27+42 to 28+37 | 0.09 | 0.7 | 0.063 | High | 1 | 0 | 0 | 0 | Cut canes low and treat each stump | Glyphosate, aquatic label |
| W-03 | giant reed | giant reed | Control | 3B | 22+44 to 24+56 | 0.21 | 0.9 | 0.189 | High | 1 | 0 | 0 | 0 | Spray leaves from a backpack; leave canes standing until dead | Glyphosate, aquatic label |
| W-04 | giant reed | giant reed | Control | 2B | 18+12 to 19+49 | 0.13 | 0.8 | 0.104 | High | 1 | 0 | 0 | 0.99 | Spray leaves from a backpack; leave canes standing until dead | Glyphosate, aquatic label |
| W-05 | giant reed | giant reed | Control | 1B | 8+61 to 9+47 | 0.07 | 0.6 | 0.042 | High | 1 | 1 | 0 | 0 | Cut canes low and treat each stump | Glyphosate, aquatic label |
| W-06 | giant reed | giant reed | Control (off site) | Off site (Black) | 39+44 to 41+79 | 0.34 | 0.95 | 0.323 | High | 1 | 0 | 0 | 0 | Spray leaves from a backpack; leave canes standing until dead | Glyphosate, aquatic label |
| W-07 | giant reed | giant reed | Control (off site) | Off site (Black) | 35+67 to 37+14 | 0.18 | 0.9 | 0.162 | High | 1 | 0 | 0 | 0 | Spray leaves from a backpack; leave canes standing until dead | Glyphosate, aquatic label |
| W-08 | red sesbania | red sesbania | Control | 3L | 28+32 to 30+73 | 0.48 | 0.2 | 0.096 | High | 1 | 0 | 0 | 0 | Pull stems under 1 in. while soil is moist; cut larger stems and treat the stump; bag all pods | Triclopyr amine, aquatic label |
| W-09 | red sesbania | red sesbania | Control | 3L | 24+59 to 26+62 | 0.35 | 0.15 | 0.0525 | High | 1 | 0 | 0.22 | 0 | Pull stems under 1 in. while soil is moist; cut larger stems and treat the stump; bag all pods | Triclopyr amine, aquatic label |
| W-10 | red sesbania | red sesbania | Control | 3B | 20+90 to 22+50 | 0.12 | 0.45 | 0.054 | High | 1 | 0 | 0 | 0 | Cut pods into bags first, then cut stems and treat the stump | Triclopyr amine, aquatic label |
| W-11 | red sesbania | red sesbania | Control | 2B | 11+24 to 12+55 | 0.08 | 0.35 | 0.028 | High | 1 | 1 | 0 | 1 | Cut pods into bags first, then cut stems and treat the stump | Triclopyr amine, aquatic label |
| W-12 | red sesbania | red sesbania | Control | 1B, 1L | 5+88 to 6+91 | 0.06 | 0.3 | 0.018 | High | 1 | 1 | 0 | 0 | Cut pods into bags first, then cut stems and treat the stump; pull seedlings on the wet margin | Triclopyr amine, aquatic label |
| W-13 | Himalayan blackberry | Himalayan blackberry | Control | 3L | 23+92 to 24+86 | 0.11 | 0.8 | 0.088 | High | 0 | 0 | 0 | 0 | Cut canes and treat each stump, so spray does not reach volunteers | Glyphosate, aquatic label |
| W-14 | Himalayan blackberry | Himalayan blackberry | Control | 1L | 6+57 to 8+12 | 0.19 | 0.7 | 0.133 | High | 0.14 | 1 | 0 | 0 | Spray leaves in September; cut and haul when brown | Glyphosate, aquatic label |
| W-15 | Himalayan blackberry | California blackberry (native) | KEEP | 3M-B | 29+37 to 30+81 | 0.17 | 0.75 | 0.1275 | No | 0 | 0 | 0 | 0 | None. Flag it so nobody sprays it | None |
| W-16 | Himalayan blackberry | Himalayan blackberry | Control | 1L | 3+01 to 3+87 | 0.07 | 0.85 | 0.0595 | High | 0.25 | 1 | 0 | 0 | Spray leaves in September; cut and haul when brown | Glyphosate, aquatic label |
| W-17 | Himalayan blackberry | Himalayan blackberry | Stage removal | 2L-R2, 2M | 12+42 to 16+62 | 1.62 | 0.95 | 1.539 | High | 0.64 | 1 | 0 | 1 | Masticate with the head above ground; treat regrowth | Glyphosate, aquatic label |
| W-18 | Himalayan blackberry | Himalayan blackberry | Control | 1L | 0+33 to 0+86 | 0.05 | 0.6 | 0.03 | High | 1 | 1 | 0 | 0 | Spray leaves in September; cut and haul when brown | Glyphosate, aquatic label |
| W-19 | perennial pepperweed | perennial pepperweed | Control | 2M | 13+65 to 18+10 | 1.38 | 0.65 | 0.897 | High | 0 | 0.7 | 0 | 1 | Cut to 4 in. with brush cutters, then spray the regrowth from a backpack; wick where saltgrass is mixed in | Glyphosate, upland label |
| W-20 | perennial pepperweed | perennial pepperweed | Control | 2M, 2H | 17+84 to 20+60 | 0.74 | 0.5 | 0.37 | High | 0 | 0 | 0 | 0.28 | Upstream half: spray at flower bud. Downstream half: as W-19 | Glyphosate, upland label |
| W-21 | perennial pepperweed | perennial pepperweed | Control | 1M-G | 6+23 to 8+12 | 0.42 | 0.4 | 0.168 | High | 0 | 1 | 0 | 0 | Spray at flower bud from a backpack | Chlorsulfuron |
| W-22 | perennial pepperweed | perennial pepperweed | Control | 3M-E | 27+10 to 28+24 | 0.16 | 0.55 | 0.088 | High | 0 | 0 | 1 | 0 | Cut to 4 in., then wick or shielded spot spray of regrowth | Glyphosate, upland label |
| W-23 | perennial pepperweed | perennial pepperweed | Control | 1M-G | 0+58 to 1+50 | 0.11 | 0.3 | 0.033 | High | 0 | 1 | 0 | 0 | Spray at flower bud from a backpack | Chlorsulfuron |
| W-24 | yellow starthistle | yellow starthistle | Control | 3H-G | 23+64 to 28+63 | 1.55 | 0.4 | 0.62 | High | 0 | 0 | 0.04 | 0 | Mow when the first few heads flower, then treat winter rosettes | Aminopyralid |
| W-25 | yellow starthistle | yellow starthistle | Control | 3H-G, 3H-O, 3S | 28+23 to 31+72 | 0.92 | 0.3 | 0.276 | High | 0 | 0 | 0 | 0 | As W-24; on the 0.25 ac inside oak block 3H-O use upland glyphosate and hand pulling | Aminopyralid |
| W-26 | yellow starthistle | yellow starthistle | Control | 2H, 2S | 13+02 to 17+29 | 1.24 | 0.35 | 0.434 | High | 0 | 0.71 | 0 | 0.62 | Cut with brush cutters at first flower, then treat winter rosettes | Aminopyralid |
| W-27 | tree-of-heaven | Northern California black walnut (native) | KEEP | 3M-O | 28+71 to 29+95 | 0.21 | 0.55 | 0.1155 | No | 0 | 0 | 0 | 0 | None. Flag the 23 saplings | None |
| W-28 | tree-of-heaven | tree-of-heaven | Control | 3H-G | 22+30 to 23+44 | 0.14 | 0.7 | 0.098 | No | 0 | 0 | 0 | 0 | Hack and squirt stems over 1 in.; do not cut until dead | Imazapyr, aquatic label |
| W-29 | edible fig | edible fig | Control | 2B | 19+62 to 20+18 | 0.05 | 0.8 | 0.04 | No | 1 | 0 | 0 | 0 | Cut and treat the stump | Triclopyr amine, aquatic label |
| W-30 | poison hemlock | poison hemlock | Control | 1L | 1+15 to 3+12 | 0.38 | 0.35 | 0.133 | No | 1 | 1 | 0 | 0 | Cut and bag seed heads; later spray rosettes | Glyphosate, aquatic label |
| W-31 | poison hemlock | poison hemlock | Control | 2H | 11+38 to 12+94 | 0.26 | 0.3 | 0.078 | No | 0 | 1 | 0 | 0.7 | Treat winter rosettes | Aminopyralid |
| W-32 | milk thistle | milk thistle | Control | 1H | 7+49 to 9+68 | 0.44 | 0.4 | 0.176 | No | 0 | 1 | 0 | 0 | Cut at bud; spray seedlings before planting | Glyphosate, upland label |
| W-33 | milk thistle | milk thistle | Control | 2H | 17+50 to 19+19 | 0.31 | 0.35 | 0.1085 | No | 0 | 0 | 0 | 0 | Cut at bud; treat winter rosettes | Aminopyralid |
| W-34 | Johnsongrass | Johnsongrass | Control | 1L | 3+38 to 6+20 | 0.66 | 0.45 | 0.297 | No | 0.88 | 1 | 0 | 0 | Spray at boot to early heading; repeat on regrowth | Glyphosate, aquatic label |
| W-35 | Johnsongrass | Johnsongrass | Control | 1L | 7+62 to 9+57 | 0.4 | 0.35 | 0.14 | No | 1 | 1 | 0 | 0.03 | Spray at boot to early heading; repeat on regrowth | Glyphosate, aquatic label |
| W-36 | Johnsongrass | Johnsongrass | Control | 2L-R1, 2L-M | 18+82 to 20+37 | 0.28 | 0.3 | 0.084 | No | 1 | 0 | 0 | 0.49 | Spray at boot to early heading; repeat on regrowth | Glyphosate, aquatic label |
| W-37 | bermudagrass | bermudagrass | Control | 1M-G | 1+84 to 4+76 | 0.72 | 0.6 | 0.432 | No | 0 | 1 | 0 | 0 | Spray when green and growing; repeat | Glyphosate, upland label |
| W-38 | stinkwort | stinkwort | Control | 2H, 2S, 1H | 10+63 to 11+82 | 0.18 | 0.25 | 0.045 | No | 0 | 1 | 0 | 0 | Hoe or pull before flowering | None |
| W-39 | stinkwort | stinkwort | Control | 1H | 3+52 to 4+85 | 0.15 | 0.3 | 0.045 | No | 0 | 1 | 0 | 0 | Hoe or pull before flowering | None |
| W-40 | wild radish | wild radish | Control | 1M-O, 2M | 9+09 to 10+91 | 0.35 | 0.45 | 0.1575 | No | 0 | 1 | 0 | 0.3 | Cut or hoe before pods fill | None |
| Total | 40 patches |   |   |   |   | 15.53 |   | 8.08 |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Weed cover by unit**

| Present cover of Cal-IPC High-rated weeds by unit |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Net acres = the part of each patch inside the unit x its cover in the register. W-15 is left out because it is native. High-rated here: giant reed, red sesbania, Himalayan blackberry, perennial pepperweed, yellow starthistle (from general knowledge of the Cal-IPC inventory; confirm against the … |   |   |   |   |   |   |   |
| Exhibit C limit: 10% or less at Year 3 and 5% or less at Year 5, in every unit including the canopy strip. Small unmapped plants are not included, so true cover is a little higher. |   |   |   |   |   |   |   |
| Unit | Acres | Net High-rated acres | Cover now | Over 10%? | Net acres allowed, Year 3 | Net acres allowed, Year 5 | Patches |
| 1B | 1.56 | 0.0525 | 0.0337 | No | 0.156 | 0.078 | W-05, W-12 |
| 1L | 4.93 | 0.2297 | 0.0466 | No | 0.493 | 0.2465 | W-12, W-14, W-16, W-18 |
| 1M | 4.62 | 0.201 | 0.0435 | No | 0.462 | 0.231 | W-21, W-23 |
| 1H | 4.53 | 0 | 0 | No | 0.453 | 0.2265 |   |
| 1S | 0.75 | 0 | 0 | No | 0.075 | 0.0375 |   |
| 2B | 1.46 | 0.1243 | 0.0851 | No | 0.146 | 0.073 | W-04, W-11, W-17 |
| 2L | 4.67 | 1.5257 | 0.3267 | Yes | 0.467 | 0.2335 | W-17 |
| 2M | 4.29 | 1.2574 | 0.2931 | Yes | 0.429 | 0.2145 | W-17, W-19, W-20, W-26 |
| 2H | 3.79 | 0.4465 | 0.1178 | Yes | 0.379 | 0.1895 | W-20, W-26 |
| 2S | 0.67 | 0.0095 | 0.0141 | No | 0.067 | 0.0335 | W-26 |
| 3B | 1.64 | 0.4289 | 0.2615 | Yes | 0.164 | 0.082 | W-01, W-02, W-03, W-10 |
| 3L | 5.22 | 0.2419 | 0.0463 | No | 0.522 | 0.261 | W-03, W-08, W-09, W-13 |
| 3M | 4.97 | 0.088 | 0.0177 | No | 0.497 | 0.2485 | W-22 |
| 3H | 4.61 | 0.893 | 0.1937 | Yes | 0.461 | 0.2305 | W-24, W-25 |
| 3S | 0.79 | 0.003 | 0.0038 | No | 0.079 | 0.0395 | W-25 |
| Patch | Unit | Acres in unit | Cover | Net acres | Rating |   |   |
| W-01 | 3B | 0.16 | 0.85 | 0.136 | High |   |   |
| W-02 | 3B | 0.079 | 0.7 | 0.0553 | High |   |   |
| W-03 | 3B | 0.204 | 0.9 | 0.1836 | High |   |   |
| W-03 | 3L | 0.006 | 0.9 | 0.0054 | High |   |   |
| W-04 | 2B | 0.118 | 0.8 | 0.0944 | High |   |   |
| W-05 | 1B | 0.07 | 0.6 | 0.042 | High |   |   |
| W-08 | 3L | 0.48 | 0.2 | 0.096 | High |   |   |
| W-09 | 3L | 0.35 | 0.15 | 0.0525 | High |   |   |
| W-10 | 3B | 0.12 | 0.45 | 0.054 | High |   |   |
| W-11 | 2B | 0.08 | 0.35 | 0.028 | High |   |   |
| W-12 | 1B | 0.035 | 0.3 | 0.0105 | High |   |   |
| W-12 | 1L | 0.024 | 0.3 | 0.0072 | High |   |   |
| W-13 | 3L | 0.11 | 0.8 | 0.088 | High |   |   |
| W-14 | 1L | 0.19 | 0.7 | 0.133 | High |   |   |
| W-15 | 3M | 0.17 | 0.75 | 0.1275 | No |   |   |
| W-16 | 1L | 0.07 | 0.85 | 0.0595 | High |   |   |
| W-17 | 2B | 0.002 | 0.95 | 0.0019 | High |   |   |
| W-17 | 2L | 1.606 | 0.95 | 1.5257 | High |   |   |
| W-17 | 2M | 0.013 | 0.95 | 0.0123 | High |   |   |
| W-18 | 1L | 0.05 | 0.6 | 0.03 | High |   |   |
| W-19 | 2M | 1.38 | 0.65 | 0.897 | High |   |   |
| W-20 | 2M | 0.694 | 0.5 | 0.347 | High |   |   |
| W-20 | 2H | 0.046 | 0.5 | 0.023 | High |   |   |
| W-21 | 1M | 0.42 | 0.4 | 0.168 | High |   |   |
| W-22 | 3M | 0.16 | 0.55 | 0.088 | High |   |   |
| W-23 | 1M | 0.11 | 0.3 | 0.033 | High |   |   |
| W-24 | 3H | 1.55 | 0.4 | 0.62 | High |   |   |
| W-25 | 3H | 0.91 | 0.3 | 0.273 | High |   |   |
| W-25 | 3S | 0.01 | 0.3 | 0.003 | High |   |   |
| W-26 | 2M | 0.003 | 0.35 | 0.001 | High |   |   |
| W-26 | 2H | 1.21 | 0.35 | 0.4235 | High |   |   |
| W-26 | 2S | 0.027 | 0.35 | 0.0095 | High |   |   |
| W-27 | 3M | 0.21 | 0.55 | 0.1155 | No |   |   |
| W-28 | 3H | 0.14 | 0.7 | 0.098 | No |   |   |
| W-29 | 2B | 0.046 | 0.8 | 0.0368 | No |   |   |
| W-30 | 1L | 0.38 | 0.35 | 0.133 | No |   |   |
| W-31 | 2H | 0.26 | 0.3 | 0.078 | No |   |   |
| W-32 | 1H | 0.44 | 0.4 | 0.176 | No |   |   |
| W-33 | 2H | 0.31 | 0.35 | 0.1085 | No |   |   |
| W-34 | 1L | 0.66 | 0.45 | 0.297 | No |   |   |

… (10 more rows in the original file)

**Sheet: Herbicide**

| Estimated product use against the locker |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Estimates for planning only: gross acres x product per acre x passes. Fractional passes allow for patches shrinking. Cut-stump and stem uses are rough. 2028 includes January to March 2029. |   |   |   |   |   |   |   |   |   |   |
| Patch or job | Product | Acres | Product per acre per pass | Unit | Passes 2026 | Passes 2027 | Passes 2028 | 2026 | 2027 | 2028 |
| W-01 | Glyphosate, aquatic label | 0.16 | 2 | gal | 1 | 0.5 | 0.25 | 0.32 | 0.16 | 0.08 |
| W-03 | Glyphosate, aquatic label | 0.21 | 2 | gal | 1 | 0.5 | 0.25 | 0.42 | 0.21 | 0.105 |
| W-04 | Glyphosate, aquatic label | 0.13 | 2 | gal | 1 | 0.5 | 0.25 | 0.26 | 0.13 | 0.065 |
| W-06 | Glyphosate, aquatic label | 0.34 | 2 | gal | 1 | 0.5 | 0.25 | 0.68 | 0.34 | 0.17 |
| W-07 | Glyphosate, aquatic label | 0.18 | 2 | gal | 1 | 0.5 | 0.25 | 0.36 | 0.18 | 0.09 |
| W-02 | Glyphosate, aquatic label | 0.09 | 2 | gal | 1 | 0.5 | 0.25 | 0.18 | 0.09 | 0.045 |
| W-05 | Glyphosate, aquatic label | 0.07 | 2 | gal | 1 | 0.5 | 0.25 | 0.14 | 0.07 | 0.035 |
| W-13 | Glyphosate, aquatic label | 0.11 | 1 | gal | 1 | 0.5 | 0.25 | 0.11 | 0.055 | 0.0275 |
| W-14 | Glyphosate, aquatic label | 0.19 | 1 | gal | 1 | 0.5 | 0.25 | 0.19 | 0.095 | 0.0475 |
| W-16 | Glyphosate, aquatic label | 0.07 | 1 | gal | 1 | 0.5 | 0.25 | 0.07 | 0.035 | 0.0175 |
| W-18 | Glyphosate, aquatic label | 0.05 | 1 | gal | 1 | 0.5 | 0.25 | 0.05 | 0.025 | 0.0125 |
| W-17 | Glyphosate, aquatic label | 1.62 | 1 | gal | 0 | 0.1 | 0.8 | 0 | 0.162 | 1.296 |
| W-30 | Glyphosate, aquatic label | 0.38 | 0.5 | gal | 0 | 1 | 0 | 0 | 0.19 | 0 |
| W-34 | Glyphosate, aquatic label | 0.66 | 0.5 | gal | 2 | 1.5 | 0.5 | 0.66 | 0.495 | 0.165 |
| W-35 | Glyphosate, aquatic label | 0.4 | 0.5 | gal | 2 | 1.5 | 0.5 | 0.4 | 0.3 | 0.1 |
| W-36 | Glyphosate, aquatic label | 0.28 | 0.5 | gal | 2 | 1.5 | 0.5 | 0.28 | 0.21 | 0.07 |
| W-08 | Triclopyr amine, aquatic label | 0.48 | 0.5 | gal | 1 | 0.5 | 0.5 | 0.24 | 0.12 | 0.12 |
| W-09 | Triclopyr amine, aquatic label | 0.35 | 0.5 | gal | 1 | 0.5 | 0.5 | 0.175 | 0.0875 | 0.0875 |
| W-10 | Triclopyr amine, aquatic label | 0.12 | 0.5 | gal | 1 | 0.5 | 0.5 | 0.06 | 0.03 | 0.03 |
| W-11 | Triclopyr amine, aquatic label | 0.08 | 0.5 | gal | 1 | 0.5 | 0.5 | 0.04 | 0.02 | 0.02 |
| W-12 | Triclopyr amine, aquatic label | 0.06 | 0.5 | gal | 1 | 0.5 | 0.5 | 0.03 | 0.015 | 0.015 |
| W-29 | Triclopyr amine, aquatic label | 0.05 | 0.5 | gal | 1 | 0.5 | 0.5 | 0.025 | 0.0125 | 0.0125 |
| W-19 | Glyphosate, upland label | 1.38 | 1 | gal | 1 | 1.5 | 1.5 | 1.38 | 2.07 | 2.07 |
| W-20 | Glyphosate, upland label | 0.74 | 1 | gal | 1.5 | 1.5 | 1.25 | 1.11 | 1.11 | 0.925 |
| W-22 | Glyphosate, upland label | 0.16 | 1 | gal | 1 | 1 | 0.5 | 0.16 | 0.16 | 0.08 |
| W-32 | Glyphosate, upland label | 0.44 | 0.5 | gal | 1 | 0.5 | 0.5 | 0.22 | 0.11 | 0.11 |
| W-37 | Glyphosate, upland label | 0.72 | 1 | gal | 2 | 2 | 1 | 1.44 | 1.44 | 0.72 |
| W-28 | Glyphosate, upland label | 0.14 | 0.5 | gal | 0 | 1 | 1 | 0 | 0.07 | 0.07 |
| W-21 | Chlorsulfuron | 0.42 | 1 | oz | 1 | 1 | 0 | 0.42 | 0.42 | 0 |
| W-23 | Chlorsulfuron | 0.11 | 1 | oz | 1 | 1 | 0 | 0.11 | 0.11 | 0 |
| W-24 | Aminopyralid | 1.55 | 0.0391 | gal | 0 | 1 | 0.5 | 0 | 0.0605 | 0.0303 |
| W-25 | Aminopyralid | 0.92 | 0.0391 | gal | 0 | 1 | 0.5 | 0 | 0.0359 | 0.018 |
| W-26 | Aminopyralid | 1.24 | 0.0391 | gal | 0 | 1 | 0.5 | 0 | 0.0484 | 0.0242 |
| W-31 | Aminopyralid | 0.26 | 0.0391 | gal | 0 | 1 | 0.5 | 0 | 0.0102 | 0.0051 |
| W-33 | Aminopyralid | 0.31 | 0.0391 | gal | 0 | 1 | 0.5 | 0 | 0.0121 | 0.0061 |
| W-28 | Imazapyr, aquatic label | 0.14 | 0.5 | gal | 1 | 0.5 | 0 | 0.07 | 0.035 | 0 |
| 2L-R1 site preparation | Glyphosate, aquatic label | 1.34 | 0.5 | gal | 1 | 0 | 0 | 0.67 | 0 | 0 |
| 1L site preparation | Glyphosate, aquatic label | 4.93 | 0.5 | gal | 0 | 1 | 0 | 0 | 2.465 | 0 |
| 2L-M site preparation | Glyphosate, aquatic label | 1.71 | 0.5 | gal | 0 | 1 | 0 | 0 | 0.855 | 0 |
| 1H before planting | Glyphosate, upland label | 4.53 | 0.5 | gal | 1 | 0 | 0 | 2.265 | 0 | 0 |
| 2H before seeding | Glyphosate, upland label | 3.79 | 0.5 | gal | 0 | 1 | 0 | 0 | 1.895 | 0 |
| 3M and 1M-O before planting | Glyphosate, upland label | 5.52 | 0.5 | gal | 0 | 1 | 0 | 0 | 2.76 | 0 |
| 1M-G, 3H before seeding | Glyphosate, upland label | 8.51 | 0.5 | gal | 0 | 0 | 1 | 0 | 0 | 4.255 |
| Product | In locker | Unit | 2026 | 2027 | 2028 | Total | Left over (+) or to buy (-) | Remark |   |   |
| Glyphosate, aquatic label | 12 | gal | 4.79 | 6.067 | 2.326 | 13.183 | -1.183 | For all B and L units. Buy a little in 2028. |   |   |
| Glyphosate, upland label | 9 | gal | 6.575 | 9.615 | 8.23 | 24.42 | -15.42 | Dry terraces only. Covers 2026; buy before the 2027 season. |   |   |
| Imazapyr, aquatic label | 7.5 | gal | 0.07 | 0.035 | 0 | 0.105 | 7.395 | Stem injection of W-28 only. |   |   |
| Triclopyr amine, aquatic label | 5 | gal | 0.57 | 0.285 | 0.285 | 1.14 | 3.86 | Cut stumps of sesbania and fig. |   |   |
| Triclopyr ester | 4 | gal | 0 | 0 | 0 | 0 | 4 | Not used: vapor drift in heat and harmful to fish. |   |   |
| Aminopyralid | 2 | gal | 0 | 0.1672 | 0.0836 | 0.2508 | 1.7492 | Grassland units only. Cannot be used up here. |   |   |
| Chlorsulfuron | 24 | oz | 0.53 | 0.53 | 0 | 1.06 | 22.94 | W-21 and W-23 only. |   |   |
| Non-ionic surfactant, aquatic | 3 | gal |   |   |   |   |   | About a quarter of the volume of aquatic glyphosate sprayed at 2%: enough for 2026 and most of 2027. |   |   |

**Sheet: Groundwater**

| Depth to groundwater below ground |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| The field sheet records depth below top of casing. Casing stands 1.9 to 2.8 ft above ground, so that height is taken off each reading here. Source: Groundwater\_and\_stage.xlsx. |   |   |   |   |   |   |   |
|   | MW-1 | MW-2 | MW-3 | MW-4 | MW-5 | MW-6 |   |
| Ground elevation, ft | 11.6 | 17.9 | 12.1 | 16.5 | 11 | 21 |   |
| Top of casing elevation, ft | 14 | 20 | 14.7 | 18.4 | 13.8 | 23.2 |   |
| Casing above ground, ft | 2.4 | 2.1 | 2.6 | 1.9 | 2.8 | 2.2 |   |
| Depth below ground, ft |   |   |   |   |   |   |   |
| Date | MW-1 | MW-2 | MW-3 | MW-4 | MW-5 | MW-6 | Field remark |
| 2023-10-28 | 6.4 | 14.81 | 6.54 | 13.05 | 4.67 | 18.96 |   |
| 2023-11-26 | 5.49 | 13.11 | 5.55 | 11.59 | 3.82 | 17.14 |   |
| 2023-12-26 | 4.02 | 11.04 | 4.21 | 9.49 | 2.69 | 14.77 |   |
| 2024-01-28 | 2.89 | 8.54 | 3.06 | 7.54 | 1.51 | 12.45 |   |
| 2024-02-24 | 2.23 | 7.59 | 2.26 | 6.37 | 0.88 | 11.19 | low bench wells read from boat |
| 2024-03-27 | 1.99 | 7.32 | 2.3 | 6.35 | 0.93 | 11.17 | low bench wells read from boat |
| 2024-04-25 | 2.74 | 8.53 | 3.07 | 7.33 | 1.51 | 12.31 |   |
| 2024-05-24 | 3.93 | 10.51 | 4.13 | 9.12 | 2.58 | 14.18 |   |
| 2024-06-25 | 5 | 12.42 | 5.39 | 11.03 | 3.67 | 16.51 |   |
| 2024-07-24 | 6.06 | 14.15 | 6.37 | 12.41 | 4.48 | 18.18 |   |
| 2024-08-26 | 6.74 | 15.32 | 7.07 | 13.58 | 5.16 | 19.46 |   |
| 2024-09-27 | 7 | 15.7 | 7.2 | 14 | 5.4 | 19.9 |   |
| 2024-10-25 | 6.57 | 15.22 | 6.76 | 13.47 | 5 | 19.36 |   |
| 2024-11-27 | 5.64 | 13.41 | 5.96 | 11.82 | 4.17 | 17.32 |   |
| 2024-12-28 | 4.35 | 11.03 | 4.77 | 9.73 | 3.07 | 15.03 |   |
| 2025-01-24 | 3.4 | 9.48 | 3.58 | 8.19 | 2.33 | 13.17 |   |
| 2025-02-28 | 2.74 | 7.91 | 2.89 | 6.91 | 1.47 | 11.7 |   |
| 2025-03-25 | 2.7 | 7.81 | 2.89 | 6.83 | 1.52 | 11.59 |   |
| 2025-04-24 | 3.41 | 8.99 | 3.6 | 7.99 | 2.03 | 12.83 |   |
| 2025-05-25 | 4.49 | 11.04 | 4.58 | 9.7 | 3.06 | 14.89 |   |
| 2025-06-27 | 5.73 | 13.19 | 5.75 | 11.56 | 4.1 | 17.18 |   |
| 2025-07-26 | 6.58 | 14.76 | 6.75 | 13.07 | 4.97 | 19.07 | T. Black irrigating across the levee, pump on |
| 2025-08-25 | 7.14 | 15.82 | 7.38 | 14.18 | 5.51 | 20.24 |   |
| 2025-09-27 | 7.4 | 16.3 | 7.6 | 14.6 | 5.8 | 20.6 |   |
| 2025-10-25 | 7 | 15.63 | 7.15 | 14.07 | 5.44 | 19.91 |   |
| 2025-11-24 | 6.08 | 13.89 | 6.36 | 12.52 | 4.49 | 18.17 |   |
| 2025-12-25 | 4.69 | 11.45 | 4.84 | 10.22 | 3.18 | 15.47 |   |
| 2026-01-28 | 3.12 | 9.15 | 3.31 | 7.77 | 1.96 | 12.81 |   |
| 2026-02-28 | 2.41 | 7.58 | 2.7 | 6.49 | 1.12 | 11.51 |   |
| 2026-03-27 | 2.44 | 7.76 | 2.54 | 6.59 | 1.1 | 11.38 |   |
| Deepest on record | 7.4 | 16.3 | 7.6 | 14.6 | 5.8 | 20.6 |   |
| Water elevation at deepest, ft | 4.2 | 1.6 | 4.5 | 1.9 | 5.2 | 0.4 |   |
| Estimated late-summer depth under each unit (unit ground elevation less water elevation at the nearest well) |   |   |   |   |   |   |   |
| Unit | Mean ground, ft | Low, ft | High, ft | Well used | Depth, mean | Depth, low spot | Depth, high spot |
| 1L | 11.4 | 9.8 | 13.1 | MW-1 | 7.2 | 5.6 | 8.9 |
| 2L | 11.9 | 10.2 | 13.6 | MW-3 | 7.4 | 5.7 | 9.1 |
| 3L | 10.7 | 9.1 | 12.8 | MW-5 | 5.5 | 3.9 | 7.6 |
| 1M | 17.6 | 15.9 | 18.9 | MW-2 | 16 | 14.3 | 17.3 |
| 2M | 16.2 | 15.1 | 17.6 | MW-4 | 14.3 | 13.2 | 15.7 |
| 3M | 17.5 | 16 | 18.8 | MW-5 and MW-6, average | 14.7 | 13.2 | 16 |
| 1H | 20.4 | 19 | 21.6 | MW-2 | 18.8 | 17.4 | 20 |
| 2H | 19.8 | 18.2 | 21 | MW-4 | 17.9 | 16.3 | 19.1 |
| 3H | 21.1 | 19.5 | 22.3 | MW-6 | 20.7 | 19.1 | 21.9 |

… (3 more sheets in the original file: 3L stems, Stake-out, Pilot data)

## Haskell\_Bend\_Restoration\_and\_Weed\_Control\_Plan.docx

[Open the file](output/Haskell_Bend_Restoration_and_Weed_Control_Plan.docx) · Word document, 2.4 MB

Haskell Bend Setback Area, 48.5 acres. Reclamation District No. 2187. For the Board meeting of 14 May 2026. Submitted under Exhibit C of Agreement No. SMA-2023-07.

#### Summary for the Board

**The Board is asked to:**

1.  **Adopt this Plan**, so that it reaches the Lower Cosumnes Floodplain Authority by 1 June 2026.

2.  **Approve the statement of a 0.89-acre riparian deficit** to the Authority, to be taken up under Section 9 of the agreement. Exhibit C says a stated deficit is not a default.

3.  **Confirm two changes from what has been expected:** unit 3L will not be disced, and the large bramble in 2L will not be cleared this year.

Table 1. What the Plan provides against Exhibit C

| **Cover**                       | **Required, acres** | **Provided, acres** | **Result**                                                      |
|---------------------------------|---------------------|---------------------|-----------------------------------------------------------------|
| **Riparian woodland and scrub** | 15.5                | 13.11               | 2.39 short. Oak makes up 1.50; **0.89 remains**                 |
| **Valley oak woodland**         | 7.0                 | 9.25                | Met. The extra 2.25 acres stand in for 1.50 of riparian (C-3.1) |
| **Elderberry habitat**          | 1.8                 | 1.80                | Met, in one block around the four existing shrubs               |
| **Open herbaceous cover**       | 15.0                | 17.30               | Met, with 2.30 acres over                                       |

**Why the riparian acreage falls short.** Cottonwood and willow live only where their roots can reach water. That is the three low benches, 14.82 acres in all. In the middle reach the hydraulic limit allows no more than 2.96 acres of dense growth, so 1.71 acres of bench 2L must stay open. No layout can meet both the 15.5 acres and the roughness limit.

**The main decisions.**

- **Leave 3L alone.** It already carries about 1,740 young willows and cottonwoods an acre, against the 300 required. Discing would destroy 5.22 acres that count today.

- **Replace the 2L bramble before removing it.** About 400 tricolored blackbirds, a state threatened species, nest in it. A native thicket goes in beside it this winter; the bramble comes out in September 2027 and September 2028.

- **Use poles near the slough and acorns on the terraces.** Pole cuttings need no drip. This keeps the whole planting within what Well W-2 can pump.

- **Treat weeds from upstream down,** beginning with the giant reed on Ms. Black's land in October. Two mapped “weed” patches are native plants and will be kept.

**What could go wrong.** The middle reach has room for only 0.006 acre more dense growth, so lines there must be staked and checked. In summer 2029 the drip needs 92 percent of the well. Areas planted in the last winter, 2028-29, cannot be replanted before the 31 March 2029 deadline, so they are planted more thickly.

**How we will know.** Counts every fall, reported each December. Year 3 is fall 2029 to 2031 and Year 5 is fall 2031 to 2033, depending on the winter planted. Section 7 sets the figure that triggers each response.

#### 1. What the site allows

**Unit codes.** The number is the hydraulic reach: 1 downstream, 2 middle, 3 upstream. The letter is the position: B canopy strip along the slough, L low bench, M middle terrace, H high terrace, S levee strip. Where a unit is divided, a suffix names the part: O oak, G grassland, E elderberry, B native bramble, M meadow, R1 and R2 first and second riparian planting. “W-” numbers are weed patches, except W-2, which is the irrigation well.

Four facts about the ground settle most of the layout. The working for each is in the supporting workbook.

##### Groundwater is within reach only on the low benches

The well readings are recorded from the top of the casing, which stands 1.9 to 2.8 ft above ground. Table 2 takes that off. The 2023 concept assumed 10 ft on every bench. The low benches are wetter than that and the terraces much drier.

Table 2. Late-summer depth to water below ground, and what it means

| **Units**      | **Depth, ft**    | **Soil**                                                               | **What can live there**                                                         |
|----------------|------------------|------------------------------------------------------------------------|---------------------------------------------------------------------------------|
| **1L, 2L, 3L** | 7.2, 7.4, 5.5    | Silt loam over sandy loam                                              | Cottonwood and willow. Under water for weeks in most winters                    |
| **1M**         | 16.0             | Sandy loam over loamy sand and dry sand                                | Oak at the loamier upstream end; native grass elsewhere. Too dry for cottonwood |
| **2M**         | 14.3             | Clay with a white crust: pH 8.8 to 9.3, ECe 9 to 15 dS/m, SAR 16 to 26 | Alkali meadow only. Salt and sodium rule out oak                                |
| **3M**         | about 15         | Loam and silt loam                                                     | Oak and elderberry                                                              |
| **1H, 2H, 3H** | 18.8, 17.9, 20.7 | Loam over clay loam or silty clay loam                                 | Oak or native grass                                                             |

Depths are for the unit's mean ground elevation at the September 2025 low, using the nearest well (for 3M, the average of two).

##### The pilot planting shows which stock to use where

Cottonwoods in containers on the high plot looked well when the drip was pulled in September 2024: 25 of 30 had been alive the fall before. One summer later, 5 were alive. Their roots had never reached water 16 ft down. On the low plot, poles with no drip at all did slightly better than watered containers (83 and 75 percent alive).

(picture: Two line charts of pilot survival from 2022 to 2025. On the low plot cottonwood poles and containers stay above 75 percent. On the high plot valley oak stays at 65 to 82 percent while container cottonwood falls to 17 percent after the drip is removed.)

**Figure 1.** Pilot survival. Counts were made in October 2022, 2023 and 2025; none in 2024, so the timing of the fall between the last two points is not known.

On the high plot, tubed valley oaks survived at 82 percent and caged acorns at 65 percent. Unprotected acorns survived at 20 percent, most of them browsed or dug up. Blue elderberry survived at 80 percent.

##### Unit 3L has already restored itself

The eight plots in 3L averaged 1,744 live native stems an acre in October 2025, and the poorest plot had 1,000. Five native species are present. Most stems date from spring 2023 and have come through three dry seasons. Exhibit C (C-4) asks for 300 stems and two dry seasons, and says no planting is required. Units 1L and 2L have almost no volunteers (10 and 30 an acre) and must be planted.

##### Roughness sets the ceiling, above all in Reach 2

The hydraulic engineer's memorandum of 29 January 2026 sets a limit for each reach. Young plants are charged as if mature, and bramble counts whether native or not. In Reach 2, with 2M, 2H and the rest of 2L open, the most dense cover that fits is 2.966 acres. The 2023 concept exceeds the limit in all three reaches.

Table 3. Area-weighted roughness by reach

|                          | **Reach 1** | **Reach 2**      | **Reach 3** |
|--------------------------|-------------|------------------|-------------|
| **Limit**                | 0.0730      | 0.0550           | 0.0730      |
| **This Plan, mature**    | 0.0726      | 0.0550 (0.05497) | 0.0724      |
| **2023 concept, mature** | 0.0894      | 0.0725           | 0.0794      |
| **Present condition**    | 0.0431      | 0.0491           | 0.0629      |

The limit also applies in every flood season (1 November to 15 April) while the work is under way, with everything standing counted. The workbook checks all three reaches. Reach 2 is the close one:

Table 4. Reach 2 in each flood season

| **Flood season** | **Bramble W-17, acres** | **Native thicket, acres** | **Dense cover, acres** | **n (limit 0.0550)** |
|------------------|-------------------------|---------------------------|------------------------|----------------------|
| **2025-26, now** | 1.62                    | 0                         | 1.62                   | 0.04912              |
| **2026-27**      | 1.62                    | 1.34                      | 2.96                   | 0.05497              |
| **2027-28**      | 1.02                    | 1.34                      | 2.36                   | 0.05235              |
| **2028-29 on**   | 0                       | 2.96                      | 2.96                   | 0.05497              |

This is why the replacement thicket is 1.34 acres and no more while the bramble stands, and why the last of the bramble must be out before the second thicket goes in.

#### 2. What each unit is to become

(picture: Map 1. Cover assigned to each management unit.)

Table 5. Acres by unit and cover

| **Reach**          | **Riparian**           | **Valley oak**       | **Elderberry** | **Open herbaceous**         | **Canopy strip** | **Levee strip** | **Native bramble** | **Total** |
|--------------------|------------------------|----------------------|----------------|-----------------------------|------------------|-----------------|--------------------|-----------|
| **1 (downstream)** | 1L 4.93                | 1H 4.53, 1M-O 0.72   |                | 1M-G 3.90                   | 1B 1.56          | 1S 0.75         |                    | 16.39     |
| **2 (middle)**     | 2L-R1 1.34, 2L-R2 1.62 |                      |                | 2H 3.79, 2M 4.29, 2L-M 1.71 | 2B 1.46          | 2S 0.67         |                    | 14.88     |
| **3 (upstream)**   | 3L 5.22                | 3M-O 3.00, 3H-O 1.00 | 3M-E 1.80      | 3H-G 3.61                   | 3B 1.64          | 3S 0.79         | 3M-B 0.17          | 17.23     |
| **Total**          | **13.11**              | **9.25**             | **1.80**       | **17.30**                   | **4.66**         | **2.21**        | **0.17**           | **48.50** |

The canopy and levee strips earn no credit under C-1. The native bramble 3M-B earns none because bramble counts only on the low benches; it is charged at 0.100 for roughness. The lines that divide units 1M, 2L, 3M and 3H are in the workbook (sheet “Stake-out”) as State Plane coordinates.

##### Why each unit was assigned as it was

| **Unit**    | **Becomes**                                                      | **Why**                                                                                                                                                                                                                 |
|-------------|------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1L**      | Cottonwood and willow, planted                                   | Water is 7 ft down and there are no volunteers. Reach 1 has room for the whole bench.                                                                                                                                   |
| **2L**      | Native thicket and willow 2.96 acres; sedge and rush meadow 1.71 | The roughness limit sets the split. The thicket is rose, blackberry, mulefat and willow so that it can take the place of the bramble for nesting blackbirds. The meadow suits a bench that floods 18 to 69 days a year. |
| **3L**      | Volunteer stand, kept                                            | Meets the natural regeneration standard now. Only the weeds come out.                                                                                                                                                   |
| **1M**      | Native grassland 3.90 acres; oak 0.72                            | Dry sand will not carry cottonwood, whatever its drainage. Oaks go at the upstream end, where boring B-4 shows loam over sandy loam.                                                                                    |
| **2M**      | Alkali meadow                                                    | Saltgrass and alkali heath are already here under the pepperweed. Oaks would fail at pH 9.                                                                                                                              |
| **3M**      | Elderberry 1.80 acres; oak 3.00; native bramble 0.17             | Best loam on the site and the four existing elderberries. The 23 black walnut saplings stay inside the oak stand.                                                                                                       |
| **1H**      | Valley oak                                                       | Deep loam with light weeds, so it can be planted first. Near the pilot that shows oaks succeed.                                                                                                                         |
| **2H**      | Native grassland                                                 | Reach 2 has no roughness to spare for oak once 2L is planted.                                                                                                                                                           |
| **3H**      | Native grassland 3.61 acres; oak 1.00                            | One acre of oak, set beside the 3M oaks, completes the 2.25 acres used for substitution. Reach 1 has too little roughness left to take it.                                                                              |
| **B units** | Existing canopy, kept                                            | Required by C-1. Giant reed, red sesbania and fig are removed.                                                                                                                                                          |
| **S units** | Open levee strip                                                 | Required by C-1. Weeds are pulled; nothing is planted.                                                                                                                                                                  |

##### The riparian deficit, stated under C-3.2

Table 6. Working for the deficit

| **Step**                                                                         | **Acres** |
|----------------------------------------------------------------------------------|-----------|
| Riparian commitment                                                              | 15.50     |
| Riparian provided: 1L 4.93, 2L 2.96, 3L 5.22                                     | 13.11     |
| Short                                                                            | 2.39      |
| because the low benches total only 14.82 acres and the terraces are too dry      | 0.68      |
| because roughness holds 2L to 2.96 of its 4.67 acres                             | 1.71      |
| Met by oak: 9.25 less 7.00 is 2.25 acres, divided by 1.5 (the most C-3.1 allows) | 1.50      |
| **Deficit remaining**                                                            | **0.89**  |

The deficit cannot be closed by moving acres. More riparian cover in 2L would break the roughness limit, and C-7 says the limit is not varied by the acreages. Riparian cover on the terraces would die once the water is withdrawn. The surplus of 2.30 acres of open cover may be useful to the parties in their discussion under Section 9.

#### 3. When and where work may be done

(picture: Map 2. Zones and dates for machines and powered augers.)

Table 7. The zones in Map 2

| **Zone** | **Where**                                         | **Disc, ripper, skid steer, masticator, any powered auger**                      | **Rule**                 |
|----------|---------------------------------------------------|----------------------------------------------------------------------------------|--------------------------|
| **A**    | 1B, most of 1L, 2B and 2L below about Sta. 17+00  | **16 September to 1 October only:** 12 working days in 2026 and 2027, 10 in 2028 | BIO-1 and BIO-2 together |
| **B**    | Rest of 1L; 1M, 1H; 2M and 2H below about Sta. 16 | 16 September to the end of February                                              | BIO-2                    |
| **C**    | 3B, most of 3L, 2B and 2L above about Sta. 17+00  | 1 May to 1 October. Nothing is planned in 3L                                     | BIO-1                    |
| **D**    | 3M, 3H, and the rest of 2M and 2H                 | Any time, subject to the elderberry and colony lines                             | \-                       |

##### Rules for every job

- **Hand work is not limited by BIO-1 or BIO-2.** Pulling, cutting, hand digging, setting poles, sowing and backpack spraying may go on outside the zone dates. A powered auger of any size is ground disturbance, even a hand-held one.

- **A utility vehicle is heavy equipment once it leaves the patrol road.** The 50-gallon sprayer stays on the road from 1 March to 15 September inside the N-1 circle; hose or backpacks go from there.

- **Within 200 ft of the slough,** the biologist walks the ground in the 24 hours before any disturbance. Backfill every hole the same day so that no snake is trapped.

- **Bramble, shrub or tree removal between 1 February and 31 August** needs a nest survey in the three days before. This applies to the June and August sesbania work.

- **Elderberries:** no ground disturbance within 20 ft of a dripline at any time, and no herbicide inside a dripline.

- **Slough:** no mixing or fueling within 100 ft. Haul cut material above high water before 1 November.

##### Two further limits set by this Plan

- **Blackbird colony.** Nobody enters within 300 ft of bramble W-17 from 15 March until the District biologist says the birds have finished, usually by early August. This closes most of 2M in spring.

- **Hawk nest N-1.** Nobody works within 300 ft from 1 March until the young have left, unless the biologist clears that day's job.

- In both places one person may make a short weekly check of drip lines, by a route the biologist approves.

##### What the nest rule depends on

N-1 was used in 2025 and the pair was back on 26 March 2026, so it is active under Attachment B now, and through 2027 if they nest this year. Nest N-2 has been empty since 2022 and carries no limit. The biologist will check all nests each April. A new Swainson's hawk nest would move the circle, and Map 2 would be reissued.

##### Explanation required by BIO-3

BIO-3 asks that work within 165 ft of the elderberries in March through July be explained in the Plan. The only such work is weekly drip checks, and hand weeding around new plants in 3M-E from 2028 to 2030. Plants need water and weeding in those months. No herbicide, mowing or digging will be done there then. Pepperweed W-22, the near corner of sesbania W-09 and the corner of starthistle W-24 are scheduled from August on for this reason.

#### 4. Preparing and planting

(picture: Map 3. Planting by winter, with densities.)

Table 8. Plants to be set, by part (counts; order quantities are in the workbook)

| **Part**  | **Winter** | **Acres** | **Per acre** | **Cotton-wood pole** | **Black willow pole** | **Arroyo willow pole** | **Sandbar willow pole** | **Mulefat** | **Calif. black-berry** | **Calif. rose** | **Coyote brush** | **Blue elder-berry** | **Oak acorn spot** | **Oak, tubed** | **All**   |
|-----------|------------|-----------|--------------|----------------------|-----------------------|------------------------|-------------------------|-------------|------------------------|-----------------|------------------|----------------------|--------------------|----------------|-----------|
| **2L-R1** | 2026-27    | 1.34      | 380          | 34                   | 61                    | 81                     | 27                      | 81          | 108                    | 121             |                  |                      |                    |                | 513       |
| **1H**    | 2026-27    | 4.53      | 144          |                      |                       |                        |                         |             |                        | 123             | 123              |                      | 272                | 136            | 654       |
| **1L**    | 2027-28    | 4.93      | 320          | 444                  | 444                   | 247                    |                         | 148         | 148                    | 148             |                  |                      |                    |                | 1,579     |
| **1M-O**  | 2027-28    | 0.72      | 144          |                      |                       |                        |                         |             |                        | 20              | 20               |                      | 44                 | 22             | 106       |
| **3M-O**  | 2027-28    | 3.00      | 144          |                      |                       |                        |                         |             |                        | 81              | 81               |                      | 180                | 90             | 432       |
| **3M-E**  | 2027-28    | 1.80      | 188          |                      |                       |                        |                         |             |                        | 87              | 87               | 166                  |                    |                | 340       |
| **2L-R2** | 2028-29    | 1.62      | 341          | 73                   | 81                    | 81                     | 33                      | 98          |                        | 188             |                  |                      |                    |                | 554       |
| **3H-O**  | 2028-29    | 1.00      | 159          |                      |                       |                        |                         |             |                        | 30              | 30               |                      | 66                 | 33             | 159       |
| **Total** |            | **18.94** |              | **551**              | **586**               | **409**                | **60**                  | **327**     | **256**                | **798**         | **341**          | **166**              | **562**            | **281**        | **4,337** |

##### How the densities were set

Each density is the Exhibit C standard divided by a cautious survival rate. The rate is the low end of what the pilot supports (four chances in five of doing better), not the pilot average. Planting in 2L-R1 is thicker than the standard needs, to make nesting cover sooner. 2L-R2 and 3H-O are about 10 percent thicker because they cannot be replanted in time.

Table 9. Live plants expected per acre, against the standard

| **Planting**                     | **Year 3 standard** | **Year 3 expected** | **Year 5 standard** | **Year 5 expected** |
|----------------------------------|---------------------|---------------------|---------------------|---------------------|
| **1L, all native stems**         | 220                 | 245                 | 180                 | 238                 |
| **2L-R1, all native stems**      | 220                 | 284                 | 180                 | 277                 |
| **2L-R2, all native stems**      | 220                 | 253                 | 180                 | 247                 |
| **1H, 1M-O, 3M-O: valley oak**   | 55                  | 59                  | 50                  | 57                  |
| **1H, 1M-O, 3M-O: other native** | 35                  | 38                  | 30                  | 37                  |
| **3H-O: valley oak**             | 55                  | 65                  | 50                  | 62                  |
| **3H-O: other native**           | 35                  | 42                  | 30                  | 41                  |
| **3M-E: blue elderberry**        | 65                  | 67                  | 60                  | 66                  |
| **3M-E: native shrubs**          | 65                  | 67                  | 60                  | 65                  |

##### Stock and sources

- **Order in May 2026** for this winter: 114 California blackberry, 258 California rose, 86 mulefat, 130 coyote brush, 143 tubed valley oak. Every order must state the collection site: the Sacramento Valley floor, or the lower Cosumnes or Mokelumne (C-6.3).

- If the nursery cannot fill the order, fill 2L-R1 first. The 1H shrubs and tubed oaks can follow in winter 2027-28; the acorns should not wait.

- **Order in summer 2026** for later winters: about 420 pounds of native grass seed, 10,300 plugs, and elderberries grown from local seed.

- **The crew collects** acorns in September and October, and cuts poles from the canopy strip in December. Take no more than a third of any tree. Keep off the elderberries.

- Container cottonwoods and willows are not ordered at all.

##### How to plant

- **Layout.** Rows run parallel to the slough. Spacing is about 12 by 11 ft in 1L, 10 by 11 ft in 2L-R1, 12 by 10 ft in 2L-R2, 20 by 15 ft in the oaks and 15 by 15 ft in the elderberry.

- **Holes on the low benches.** Drill and backfill in the September window, then reopen by hand in winter. The loosened soil makes this quick. A powered auger may not be used within 200 ft of the slough after 1 October.

- **Poles.** Cut while dormant, 8 to 10 ft long. Set at least 7 ft deep by hand from 1 December to 31 January, before high water. Where the ground is above elevation 12 ft, use 10-ft poles and go to 8 ft. Above 13 ft, set a container plant instead. The bottom of a September hole should be moist; if it is dry, go deeper. No drip.

- **Acorns.** Float-test, keep cool, and sow three to a spot, 1 to 2 in. deep, from November to January. Put a wire cage on every spot, with the foot sunk in the soil against voles. Thin to one seedling in the second spring.

- **Containers.** Set from November to January. Every oak and elderberry gets a tube. Keep 3 ft clear of weeds around each plant.

- **Seed and plugs.** Broadcast and harrow seed in November on a clean seedbed; the District has no drill. Set plugs by hand at about 4 ft from December.

- **Before each flood season** lift drip lines on the low benches. Take up tubes, cages and pipe when they are no longer needed. Both are conditions of the roughness memorandum or follow from it.

##### Preparation by unit

| **Part**             | **Preparation**                                                                                                                                                                                                               | **Planted or sown**                                  |
|----------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------|
| **2L-R1**            | Spray Johnsongrass W-36 in early August and early September 2026. Disc once 21 Sept-1 Oct, then drill and backfill about 510 holes (two days).                                                                                | Dec 2026-Jan 2027                                    |
| **1H**               | Cut milk thistle in May 2026. Rip planting rows after 15 September. Spray seedlings in November.                                                                                                                              | Nov 2026-Jan 2027; half-rate grass seed between rows |
| **1L**               | Two summers on Johnsongrass, bramble and hemlock. Disc once 16-20 Sept 2027, then drill and backfill about 1,580 holes (seven days). The 500 or so beyond 200 ft of the slough can be drilled later if the window runs short. | Dec 2027-Jan 2028                                    |
| **2L-M**             | Spray in August and September 2027. Disc in the September window.                                                                                                                                                             | Seed Nov 2027; plugs Dec-Jan                         |
| **2H**               | Aminopyralid Jan-Feb 2027. Spray in October 2027, then harrow.                                                                                                                                                                | Seed Nov 2027                                        |
| **3M-E, 3M-O, 1M-O** | Disc or rip in Sept-Oct 2027, staying 20 ft off elderberry driplines and clear of W-15 and W-27. In 1M-O wait for 16 September.                                                                                               | Nov 2027-Jan 2028; half-rate seed                    |
| **2L-R2**            | After each bramble phase, rake off the debris and treat sprouts. Drill and backfill about 560 holes 21-29 Sept 2028.                                                                                                          | Dec 2028-Jan 2029                                    |
| **1M-G, 3H-G, 3H-O** | Two or three seasons of weed control. Spray and harrow after 15 September 2028.                                                                                                                                               | Nov 2028; 3H-O oaks by Jan 2029                      |
| **2M**               | **Never disc.** Three seasons on pepperweed; let the saltgrass spread into the gaps.                                                                                                                                          | Plugs on the pepperweed ground, Dec 2028-Feb 2029    |
| **3L**               | **None.** If the gap left by W-13 (0.11 acre) has not filled by October 2027, set about 25 willow poles there by hand.                                                                                                        | Not planted                                          |

##### Water

W-2 gives 11 gallons a minute for 8 hours, six days a week: **31,680 gallons a week** in July. Each area is watered for three summers, the most C-6.2 allows. The 2023 concept would have needed about 82,700 gallons a week.

Table 10. Drip demand in the hottest weeks

|                    | **2027** | **2028** | **2029** | **2030** | **2031** |
|--------------------|----------|----------|----------|----------|----------|
| **Gallons a week** | 9,558    | 23,654   | 29,138   | 19,580   | 5,484    |
| **Share of W-2**   | 30%      | 75%      | 92%      | 62%      | 17%      |

If the well falls behind in 2029, cut water first from the oaks and thicket in their third summer (1H, 2L-R1), then from 1L containers. Keep it longest on 3M-E and on plants in their first summer.

#### 5. Controlling the weeds

##### Order of work

- **Upstream first.** Giant reed and sesbania travel by water. Treat W-06 and W-07 on Ms. Black's parcel on 1-9 October 2026, then W-01 down to W-05. Her terms allow entry from 1 October to 30 November only.

- **Seed and fragments before they move.** Pick up the broken reed canes at W-03 now. Bag sesbania pods in June, before they fill.

- **Ground about to be planted.** Johnsongrass and bramble in 2L and 1L, then starthistle and pepperweed.

- **Small new patches:** W-05, W-18 and W-23. Each can be finished in a season or two.

##### Two patches are native and will be kept

**W-15** was mapped as Himalayan blackberry. The field notes describe thin round canes with a whitish bloom, weak straight prickles, and three leaflets green on both sides. That is California blackberry. **W-27** was mapped as tree-of-heaven. Finely toothed leaflets, a spicy smell and a chambered pith are black walnut. The biologist should confirm both in leaf in May, and they should be flagged by 15 June.

##### The large bramble in 2L (W-17)

W-17 is a Himalayan blackberry thicket of 1.62 acres. It must go: at a third of unit 2L it breaks the 10 percent limit at Year 3. But tricolored blackbirds nested in it in 2024 and 2025, and about 60 were singing there in March 2026. An October clearing would obey the nesting dates and still leave the colony nowhere to return to. The Plan replaces it in four steps.

| **When**                 | **Step**                                                                                                                                                                |
|--------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **September 2026**       | Walk the edge with GPS; it was mapped partly from an air photo. If it has grown past 1.62 acres, trim it back. Reach 2 has no room for both a larger bramble and 2L-R1. |
| **Winter 2026-27**       | Plant 1.34 acres of native thicket (2L-R1) beside it, upstream.                                                                                                         |
| **16-30 September 2027** | Phase 1. Masticate the 0.60 acre downstream of Sta. 14+12. Treat sprouts through 2028.                                                                                  |
| **16-30 September 2028** | Phase 2. Masticate the last 1.02 acres **if the thicket test is met**. Plant all 1.62 acres (2L-R2) that winter.                                                        |

**Thicket test, first week of August 2028, once the colony is cleared:** at least 60 percent of 2L-R1 is under live willow, rose, bramble or mulefat 5 ft tall or more. If not, leave 0.40 acre of W-17 at the upstream end until September 2029. That is 8 percent of unit 2L, within the Year 3 limit. Its planting would then miss 31 March 2029, so the Authority must be asked first, under Section 9. Whoever is handling permits should confirm with the state wildlife agency, before September 2027, that the removal may go ahead.

##### Method by species

| **Weed and patches**                                                    | **Method**                                                                                                                                           | **Reason for the choice**                                                                                                       |
|-------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|
| **Giant reed W-01 to W-07**                                             | Aquatic glyphosate on leaves in October. Cut-stump for W-02 (under willows) and W-05 (small). Cut dead canes a year later.                           | Fall treatment carries to the roots. Imazapyr would be taken up by the willows and cottonwoods.                                 |
| **Red sesbania W-08 to W-12**                                           | Pull small stems in moist soil; cut and treat large ones. Bag pods. Two passes a year, August only for W-11 and W-12.                                | In 3L it grows among stems that count. No spraying of leaves, no machines.                                                      |
| **Himalayan blackberry W-13, 14, 16, 18**                               | Aquatic glyphosate on leaves in September, then cut and haul. Cut-stump for W-13.                                                                    | September is clear of nesting and when canes send sugar to the roots.                                                           |
| **Pepperweed W-19 to W-23**                                             | 2M: cut in August, spray regrowth in fall; bud stage in May-June where the colony line allows. W-21, W-23: chlorsulfuron at bud. W-22: wick in fall. | Discing spreads root pieces, as it did in 2022. In soil of pH 9 chlorsulfuron would last for years and injure the native plugs. |
| **Yellow starthistle W-24 to W-26**                                     | Mow at first flower in 2026. Aminopyralid on rosettes in January-February 2027, and 2028 if needed. Then native grass.                               | Grass tolerates aminopyralid. In oak block 3H-O use glyphosate and hand pulling.                                                |
| **Tree-of-heaven W-28**                                                 | Hack and squirt with imazapyr in late August. Do not cut until dead.                                                                                 | Cutting in 2023 caused the suckers.                                                                                             |
| **Johnsongrass W-34 to 36; bermudagrass W-37**                          | Glyphosate twice each summer. Disc only when dead.                                                                                                   | Discing live rhizomes multiplies them.                                                                                          |
| **Fig W-29; hemlock, thistles, stinkwort, radish W-30 to 33, 38 to 40** | Cut-stump for fig. Cut, hoe or pull the rest before seed; treat rosettes in winter.                                                                  | Annuals and biennials. The aim is to stop seed before planting.                                                                 |

##### What is in the chemical locker

On the B and L units use only aquatic glyphosate with aquatic surfactant, or triclopyr amine on cut stumps. Upland glyphosate contains a surfactant that harms aquatic life; keep it to the M and H units in dry weather.

| **Product**             | **In locker** | **Expected use to March 2029**     | **Where**                                        |
|-------------------------|---------------|------------------------------------|--------------------------------------------------|
| **Glyphosate, aquatic** | 12 gal        | 13 gal                             | All B and L units, off-site reed                 |
| **Glyphosate, upland**  | 9 gal         | 24 gal; buy before the 2027 season | M and H units                                    |
| **Triclopyr amine**     | 5 gal         | 1 gal                              | Cut stumps of sesbania and fig                   |
| **Triclopyr ester**     | 4 gal         | None                               | Not used: drifts as vapor in heat, toxic to fish |
| **Imazapyr, aquatic**   | 7.5 gal       | About a pint                       | Injected into W-28 only                          |
| **Aminopyralid**        | 2 gal         | A quart                            | W-24, 25, 26, 31, 33                             |
| **Chlorsulfuron**       | 24 oz         | 1 oz                               | W-21 and W-23 only                               |

Use figures are planning estimates. The product label and the certified applicator's written recommendation govern wherever they differ from a rate in this Plan or the workbook.

##### How far each unit has to go

Table 11. Cover of High-rated weeds now, against the limits


… (the rest is in the original file)
