# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## Home\_Farm\_Calculations.xlsx

[Open the file](output/Home_Farm_Calculations.xlsx) · Excel workbook, 435 KB

**Sheet: Read me**

| Home Farm facility: supporting calculations |   |   |   |
|---|---|---|---|
|   | What this is |   |   |
|   | The calculations behind the Home Farm feasibility report. Blue cells on cream are inputs and can be changed; everything else is a formula. Start with the Inputs sheet. |   |   |
|   | Main results (live) |   |   |
|   | Result | Value | Check |
|   | Capital cost, \$ | 14,860,588.60 | OK: within the \$15.0 million ceiling |
|   | Pond room, MG | 23.7198 | OK: holds the wet year and a five-day sewer hold, spare 0.4 MG |
|   | Bank height over lowest ground, ft | 8.95 | OK: under 10 ft |
|   | Liner above seasonal high groundwater, ft | 2 | OK: meets DEQ 2 ft |
|   | Nitrogen on hay, share of limit | 0.6728 | OK |
|   | Highest sewer flow, share of the 0.30 MGD limit | 0.8947 | OK |
|   | Highest sewer BOD5, share of the 3,000 lb/day limit | 0.95 | OK |
|   | 30-year run: highest storage, MG | 22.7181 | OK: within the pond in all 30 years (hold reserve not added) |
|   | Aerators installed less required, HP | 9.0727 | OK |
|   | Water balance closes, MG | 0 | OK |
|   | Sheets |   |   |
|   | Inputs | Every assumption, with its source |   |
|   | Plant water | Monthly flow, BOD5 and nitrogen, today and 2028 |   |
|   | Climate | Average and 1-in-10 wet year |   |
|   | Fields | Usable acres and nitrogen limit, field by field |   |
|   | Pond | Dimensions, capacity, earthwork, aeration, bank-height table |   |
|   | Balance | Where the water goes, month by month |   |
|   | History | The same rules run through 30 actual years |   |
|   | Options | Alternatives and what-ifs, each with a live balance |   |
|   | Salt | Sodium: steam or caustic peeler |   |
|   | Wells and loads | Well nitrate trend; nitrogen with well water, BOD5 and phosphorus on the hay |   |
|   | Pipeline | Size check on the 14 inch main |   |
|   | Cost | Capital cost |   |
|   | Spending | Stages, price rises, running cost |   |
|   | Schedule | Dates and slack |   |
|   | 2019 check | The 2019 concept against the record |   |
|   | Data\_... | Source records, copied without change |   |
|   | Conversions: 1 acre-inch = 27,154 gallons; lb = MG x mg/L x 8.34. February is taken as 28.25 days. |   |   |

**Sheet: Inputs**

| Inputs and assumptions |   |   |   |
|---|---|---|---|
| Change only the blue cells on a cream background. Every other sheet recalculates from here. |   |   |   |
| Item | Value | Unit | Source or reason |
| Plant 1 |   |   |   |
| Cooling water to be taken out of the process sump | 0.135 | MGD | Process Water Survey Oct 2025, table 1. Runs all year. |
| Root line, water added | 0.11 | MGD | Survey section 2. Calendar-day average, Sept 15 to Dec 14. |
| Root line, BOD5 | 1500 | mg/L | Survey section 2 |
| Root line, total nitrogen | 70 | mg/L | Survey section 2 |
| Root line, caustic use if a caustic peeler is bought | 1150 | lb/day | Survey section 2, sodium hydroxide, dry basis |
| Sodium in city water | 7 | mg/L | Survey section 1, cooling stream grab sample |
| Sewer terms from July 1, 2028 (Authority letter, Dec 17, 2025) |   |   |   |
| Flow limit, monthly average | 0.3 | MGD | Letter section 1 |
| BOD5 limit, monthly average | 3000 | lb/day | Letter section 1 |
| Share of the limits we plan to use | 0.95 | fraction | Assumption. Holds back 5 percent so that normal swings do not cause a violation. |
| Longest wet-weather hold | 5 | days | Letter section 2 |
| Holds the pond must absorb at its fullest | 1 | number | Assumption. One full five-day hold on top of the wet year. |
| Return of stored water to the sewer, winter |   |   |   |
| BOD5 of returned pond water | 1550 | mg/L | Assumption. No credit is taken for the aerators; about the strength at which fall water goes in. |
| Crop and irrigation |   |   |   |
| Crop coefficient on grass reference ET | 0.9 | - | Shaw letter, Nov 21, 2025 |
| Application efficiency | 0.8 | fraction | Shaw letter |
| Crude protein in hay | 0.14 | fraction | Shaw letter |
| Nitrogen share of protein | 0.16 | fraction | Standard conversion (protein / 6.25) |
| Gaseous nitrogen loss allowed | 0.15 | fraction | DEQ notes, Dec 4, 2025 |
| Grass seed nitrogen removal | 105 | lb/ac | Shaw letter |
| First full year yield, share of established yield | 0.55 | fraction | Shaw letter |
| Field 5 shop and weather station yard | 2 | ac | Assumption. The register says the yard is not cropped but gives no area. |
| Nitrate-N in irrigation wells W-1 and W-2 | 6.6 | mg/L | Average of the April 2025 samples, 6.9 and 6.2, rounded |
| Combined yield of W-1 and W-2 | 800 | gpm | Well register: 420 + 380 |
| Storage |   |   |   |
| Pond evaporation as a share of grass reference ET | 1 | - | Assumption. Open shallow water is usually 1.0 to 1.1; the low value is the safe one for storage. |
| 25-year, 24-hour storm | 4.6 | in | Farm climate file header |
| Freeboard | 2 | ft | DEQ notes |
| Water always left on the floor | 1 | ft | Marys River letter, Jan 6, 2026 |
| Side slopes, horizontal to 1 vertical | 3 | - | Marys River letter |
| Crest width | 12 | ft | Marys River letter |
| Outside length of pond, toe to toe | 900 | ft | Explored limits |
| Outside width of pond, toe to toe | 600 | ft | Explored limits |
| Bank height above ground | 8.75 | ft | Design choice. Must stay under 10 ft from the lowest ground at the toe (343.9 ft) to avoid State dam review. |
| Average ground elevation at Site B | 344.1 | ft | HF-101 spot elevations and test pits, 343.9 to 344.3 |
| Lowest ground elevation at the toe | 343.9 | ft | HF-101 spot elevation |
| Depth to seasonal high groundwater | 5 | ft below ground | Shallowest redox (rust and gray mottling) in pits TP-4 to TP-6: 5.0 ft in TP-5. The piezometer read 6.4 ft on Jan 5, 2026 and was still rising. |
| Separation, groundwater to underside of liner | 2 | ft | DEQ notes |
| Topsoil stripped | 0.75 | ft | Price list P-1, 9 inches |
| Shrinkage, bank to compacted | 0.12 | fraction | Marys River letter |
| Liner allowance for anchor trench and seams | 0.05 | fraction | Assumption |
| Aeration |   |   |   |
| Oxygen supplied per pound of BOD5 | 1.2 | lb/lb | Assumption, usual range 1.0 to 1.5 |
| Oxygen transferred in service | 1.5 | lb/HP-hour | Assumption, typical of floating surface aerators in warm strong wastewater |
| Aerator power installed | 175 | HP | Design choice. Must be at least the requirement on the Pond sheet. |
| Monthly switches |   |   |   |
| Month | Irrigation season | Return to sewer | Days in month (February averaged) |
| Jan | 0 | 1 | 31 |
| Feb | 0 | 1 | 28.25 |
| Mar | 0 | 1 | 31 |
| Apr | 0 | 1 | 30 |
| May | 1 | 0 | 31 |
| Jun | 1 | 0 | 30 |
| Jul | 1 | 0 | 31 |
| Aug | 1 | 0 | 31 |

… (4 more rows in the original file)

**Sheet: Plant water**

| Plant 1 process water: today and at 2028 production |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Monthly averages are calculated from the Data\_Flow and Data\_Lab sheets. Blank flow readings are left out, not counted as zero. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Month | 2023 MGD | 2024 MGD | 2025 MGD | Average MGD | BOD5 mg/L, flow-weighted | Total N mg/L, flow-weighted | Root line MGD | 2028 flow MGD | 2028 BOD5 mg/L | 2028 total N mg/L | 2028 BOD5 lb/day | 2028 volume MG | 2028 N lb | Flow over new limit? | BOD over new limit? |
| Jan | 0.2069 | 0.2125 | 0.2106 | 0.21 | 419.604 | 25.0039 | 0 | 0.075 | 1174.94 | 70.0136 | 734.88 | 2.3249 | 1357.52 | ok | ok |
| Feb | 0.2118 | 0.2176 | 0.2156 | 0.215 | 420.124 | 25.0531 | 0 | 0.08 | 1129.11 | 67.3318 | 753.313 | 2.2599 | 1269.05 | ok | ok |
| Mar | 0.2167 | 0.2226 | 0.2207 | 0.22 | 447.44 | 26.889 | 0 | 0.085 | 1158.01 | 69.5907 | 820.995 | 2.6353 | 1529.48 | ok | ok |
| Apr | 0.2266 | 0.2328 | 0.2307 | 0.23 | 479.378 | 29.0906 | 0 | 0.095 | 1160.58 | 70.4283 | 919.557 | 2.8501 | 1674.07 | ok | ok |
| May | 0.2856 | 0.2935 | 0.2909 | 0.29 | 618.833 | 37.897 | 0 | 0.155 | 1157.84 | 70.9055 | 1496.67 | 4.8048 | 2841.32 | ok | ok |
| Jun | 0.4629 | 0.4756 | 0.4714 | 0.47 | 907.444 | 55.1008 | 0 | 0.335 | 1273.13 | 77.3057 | 3556.99 | 10.05 | 6479.51 | over | over |
| Jul | 0.8274 | 0.8501 | 0.8425 | 0.84 | 1253.1 | 71.773 | 0 | 0.705 | 1493.06 | 85.5168 | 8778.67 | 21.8549 | 15587.1 | over | over |
| Aug | 1.0047 | 1.0322 | 1.0231 | 1.02 | 1448.83 | 83.9556 | 0 | 0.885 | 1669.84 | 96.7623 | 12324.9 | 27.435 | 22140 | over | over |
| Sep | 0.8865 | 0.9108 | 0.9027 | 0.9 | 1404.09 | 80.1373 | 0.0587 | 0.8237 | 1641.05 | 92.5499 | 11273 | 24.71 | 19072.8 | over | over |
| Oct | 0.6107 | 0.6274 | 0.6219 | 0.62 | 1247.72 | 68.3191 | 0.11 | 0.595 | 1577.46 | 84.1309 | 7827.82 | 18.445 | 12941.9 | over | over |
| Nov | 0.3448 | 0.3542 | 0.351 | 0.35 | 948.415 | 51.7956 | 0.11 | 0.325 | 1529.07 | 79.4723 | 4144.51 | 9.75 | 6462.26 | over | over |
| Dec | 0.2315 | 0.2378 | 0.2357 | 0.235 | 562.812 | 32.3046 | 0.0497 | 0.1497 | 1381.51 | 73.9536 | 1724.5 | 4.6399 | 2861.74 | ok | ok |
| Year |   |   |   | 0.4683 |   |   |   | 0.3607 | 1513.43 | 85.7393 |   | 131.76 | 94216.8 |   |   |
| Simple average of all lab reports, total N mg/L (the 2019 method) |   |   |   |   |   |   |   | 48.8795 |   |   |   |   |   |   |   |
| Flow-weighted average total N today, mg/L |   |   |   |   |   |   |   | 61.9454 |   |   |   |   |   |   |   |
| Nitrogen leaving the plant today, lb a year |   |   |   |   |   |   |   | 88373 |   |   |   |   |   |   |   |
| Cooling water share of 2023-2025 volume |   |   |   |   |   |   |   | 0.2883 |   |   |   |   |   |   |   |
| Highest single day on record, MGD |   |   |   |   |   |   |   | 1.2026 |   |   |   |   |   |   |   |
| Highest 2028 month, flow MGD (current permit limit 1.25) |   |   |   |   |   |   |   | 0.885 |   |   |   |   |   |   |   |
| Highest 2028 month, BOD5 lb/day (current permit limit 13,500) |   |   |   |   |   |   |   | 12324.9 |   |   |   |   |   |   |   |
| The cooling stream carries almost no BOD5 or nitrogen (below 2 and 0.2 mg/L), so taking it out removes water but leaves the pounds of BOD5 and nitrogen unchanged. The water that remains is stronger. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Climate**

| Rain and evapotranspiration, 1995-2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Calculated from Data\_Climate. Design wet year = the October-September rain total expected once in ten years. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov | Dec | Total |
| Avg rain, in | 6.4042 | 5.0132 | 4.781 | 3.6884 | 2.4994 | 1.5152 | 0.4174 | 0.5674 | 1.359 | 3.2548 | 6.4923 | 8.2435 | 44.2358 |
| Avg ETo, in | 0.7013 | 1.0984 | 2.1019 | 3.0968 | 4.4774 | 5.3639 | 6.701 | 5.9 | 4.0671 | 2.1077 | 0.9 | 0.6074 | 37.1229 |
| Wet-year rain | 7.9546 | 6.2269 | 5.9384 | 4.5813 | 3.1044 | 1.882 | 0.5185 | 0.7048 | 1.688 | 4.0428 | 8.064 | 10.2393 | 54.945 |
| Design wet year |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1-in-10 total, in |   | 54.945 | 30 water years; rank (n+1)/10 = 3.1, read between the 3rd and 4th wettest |   |   |   |   |   |   |   |   |   |   |
| Average, in |   | 44.2358 |   |   |   |   |   |   |   |   |   |   |   |
| Multiplier |   | 1.2421 |   |   |   |   |   |   |   |   |   |   |   |
| May-Sep wet, in |   | 7.8977 | The average monthly pattern is scaled to the wet total, so the irrigation season is wet as well |   |   |   |   |   |   |   |   |   |   |
| Water year | Rain, in |   |   |   |   |   |   |   |   |   |   |   |   |
| 1996 | 39.08 |   |   |   |   |   |   |   |   |   |   |   |   |
| 1997 | 60.79 |   |   |   |   |   |   |   |   |   |   |   |   |
| 1998 | 46.02 |   |   |   |   |   |   |   |   |   |   |   |   |
| 1999 | 51.39 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2000 | 48.11 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2001 | 44.74 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2002 | 39.53 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2003 | 49.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2004 | 48.57 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2005 | 41.85 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2006 | 37.27 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2007 | 28.01 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2008 | 38.8 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2009 | 48.52 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2010 | 44.35 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2011 | 50.61 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2012 | 58.1 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2013 | 36.85 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2014 | 40.3 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2015 | 44.87 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2016 | 50.6 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2017 | 55.34 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2018 | 41.29 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2019 | 42.58 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2020 | 37.61 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2021 | 32.56 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2022 | 39.58 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2023 | 44.07 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2024 | 44.38 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2025 | 43.31 |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Fields**

| Usable acres, nitrogen limit and crop |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Areas measured from drawing HF-101 Rev C (DXF) with the DEQ setbacks drawn on it. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Field | Gross ac | Property line 50 ft | Slough and ditch 100 ft | Wells 200 ft | Dwellings 300 ft | Mapped wetland | Pond site + 25 ft | Shop yard | Left after setbacks | Hay yield t/ac | Use it? (1/0) | Net irrigated ac | Why, or why not |
| 1 | 32 | 0.16 | 0 | 0 | 0 | 10.96 | 0 | 0 | 20.88 | 0 | 0 | 0 | Dayton claypan, ponds into April; agronomist would not put process water here. A third is mapped wetland. |
| 2 | 32.5 | 0 | 1.02 | 0 | 0 | 28.28 | 0 | 0 | 3.2 | 0 | 0 | 0 | Nearly all mapped wetland and floodplain. |
| 3 | 36.7 | 0 | 1.1 | 1.3 | 0 | 0 | 0 | 0 | 34.3 | 6 | 1 | 34.3 | Coburg soil. Well W-3 and ditch setbacks apply. |
| 4 | 46.7 | 0.24 | 0 | 1.17 | 0 | 0 | 0 | 0 | 45.29 | 4 | 0 | 0 | Drain tile runs to the slough. DEQ will not authorize it while the tile runs; without tile the yield is under 4 tons and the ground is wet. |
| 5 | 48.3 | 0 | 1.73 | 2.61 | 0 | 0 | 0 | 2 | 41.96 | 6.5 | 1 | 41.96 | Woodburn soil. Shop yard taken out. |
| 6 | 47 | 0 | 1.7 | 1.21 | 0.86 | 0 | 0 | 0 | 43.23 | 5.5 | 1 | 43.23 | Woodburn / Amity, no tile. Keep equipment off wet spots by the ditch until they dry. |
| 7 | 46.3 | 0.24 | 0 | 0 | 0.75 | 0 | 13.85 | 0 | 31.46 | 6.5 | 1 | 31.46 | Malabon soil. Best field; gives up 13.9 acres to the pond and a 25 ft strip around it. |
| 8 | 47.8 | 0 | 1.71 | 1.26 | 1.06 | 0 | 0 | 0 | 43.77 | 6.5 | 1 | 43.77 | Malabon soil. |
| 9 | 46.5 | 0 | 1.69 | 0 | 0.5 | 0 | 0 | 0 | 44.31 | 6.5 | 0 | 0 | Leased to a hazelnut grower to Dec 31, 2033, no early out. Yield shown is for comparison only. |
| All | 383.8 | 0.64 | 8.95 | 7.55 | 3.17 | 39.24 | 13.85 | 2 | 308.4 |   |   | 194.72 |   |
| Setbacks are measured from the slough and ditch centerlines plus an assumed half-width of 20 ft (slough) and 8 ft (ditch), because HF-101 shows centerlines only. Acres lost to overlapping setbacks are counted once, in the first column that applies. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nitrogen the hay can use, established stand, and how the farm water is shared |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Field | Net ac | Hay t/ac | N removed lb/ac | N allowed lb/ac | N allowed lb/yr |   | Process N applied, wet year lb/ac | Share of limit | Irrigation need, avg yr in | Irrigation need, wet yr in |   |   |   |
| 1 | 0 | 0 | 0 | 0 | 0 |   | 0 | 0 | 0 | 0 |   |   |   |
| 2 | 0 | 0 | 0 | 0 | 0 |   | 0 | 0 | 0 | 0 |   |   |   |
| 3 | 34.3 | 6 | 268.8 | 316.235 | 10846.9 |   | 212.761 | 0.6728 | 21.875 | 19.9509 |   |   |   |
| 4 | 0 | 0 | 0 | 0 | 0 |   | 0 | 0 | 0 | 0 |   |   |   |
| 5 | 41.96 | 6.5 | 291.2 | 342.588 | 14375 |   | 230.491 | 0.6728 | 21.875 | 19.9509 |   |   |   |
| 6 | 43.23 | 5.5 | 246.4 | 289.882 | 12531.6 |   | 195.031 | 0.6728 | 21.875 | 19.9509 |   |   |   |
| 7 | 31.46 | 6.5 | 291.2 | 342.588 | 10777.8 |   | 230.491 | 0.6728 | 21.875 | 19.9509 |   |   |   |
| 8 | 43.77 | 6.5 | 291.2 | 342.588 | 14995.1 |   | 230.491 | 0.6728 | 21.875 | 19.9509 |   |   |   |
| 9 | 0 | 0 | 0 | 0 | 0 |   | 0 | 0 | 0 | 0 |   |   |   |
| All | 194.72 |   |   | 326.245 | 63526.4 |   | 219.496 | 0.6728 |   |   |   |   |   |
| How far short is full closure of the sewer? |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Nitrogen leaving the plant in 2028, lb/yr |   |   |   |   |   |   |   |   | 94216.8 |   |   |   |   |
| Nitrogen limit on the usable acres, hay, lb/yr |   |   |   |   |   |   |   |   | 63526.4 |   |   |   |   |
| Share of the plant nitrogen the farm can take |   |   |   |   |   |   |   |   | 0.6743 |   |   |   |   |
| Acres of hay needed for all of it, at the average rate |   |   |   |   |   |   |   |   | 288.792 |   |   |   |   |
| Usable acres |   |   |   |   |   |   |   |   | 194.72 |   |   |   |   |
| Limit if Field 4 were added with the tile plugged (4 t/ac), lb/yr |   |   |   |   |   |   |   |   | 73074.6 |   |   |   |   |
| ... and Field 9 as well, at 6.5 t/ac, lb/yr |   |   |   |   |   |   |   |   | 88254.7 |   |   |   |   |
| Limit on the usable acres if they stay in grass seed, lb/yr |   |   |   |   |   |   |   |   | 24053.6 |   |   |   |   |
| Limit in the first full year of a new hay stand, lb/yr |   |   |   |   |   |   |   |   | 34939.5 |   |   |   |   |

**Sheet: Pond**

| Pond at Site B: size, capacity and earthwork |   |   |   |   |
|---|---|---|---|---|
| Outside toe of bank held inside the 900 x 600 ft area explored by Marys River Geotechnical. |   |   |   |   |
| Item | Value | Unit | How |   |
| Liner underside, deepest allowed | 341.1 | ft elev | Seasonal high water is at elevation 339.1; add 2 ft |   |
| Depth of floor below ground | 3 | ft | The pond can only be dug this deep; the rest must be bank |   |
| Bank height above average ground | 8.75 | ft | Inputs |   |
| Crest elevation | 352.85 | ft elev |   |   |
| Height from lowest ground at the toe to crest | 8.95 | ft | State dam review starts at 10 ft (with more than 9.2 acre-ft stored). To be confirmed with the Water Resources Department. |   |
| Total depth, floor to crest | 11.75 | ft |   |   |
| Length inside, at crest | 823.5 | ft |   |   |
| Width inside, at crest | 523.5 | ft |   |   |
| Length of floor | 753 | ft |   |   |
| Width of floor | 453 | ft |   |   |
| Area that catches rain (inside crest) | 9.8967 | ac |   |   |
| Highest water with storm | 9.75 | ft deep | 2 ft freeboard above this |   |
| Water surface area at mid depth, for evaporation | 8.6602 | ac |   |   |
| Volume from 1 ft above floor to highest water | 24.956 | MG | Prismoidal formula |   |
| Storm reserve, 25-year 24-hour | 1.2362 | MG | On top of the wet year, as DEQ asks |   |
| Room for process water and wet-year rain | 23.7198 | MG |   |   |
| Highest storage in the design wet year | 22.2453 | MG | Balance sheet |   |
| Reserve for a sewer hold | 1.1174 | MG | Five days of the highest November-April flow that would have gone straight to the sewer |   |
| Storage required | 23.3627 | MG |   |   |
| Spare | 0.3571 | MG | Must not be negative |   |
| 30-year check: highest storage any year, plus hold reserve | 23.8355 | MG | History sheet |   |
| 1 ft of water kept on the floor | 2.5789 | MG | Holds the liner down |   |
| Earthwork and liner |   |   |   |   |
| Area stripped | 12.3967 | ac |   |   |
| Excavation below topsoil, bank measure | 29109.2 | CY | Floor up to the stripped surface |   |
| Bank cross-section, with topsoil replaced under it | 383.062 | SF |   |   |
| Length of bank, centerline | 2742 | ft |   |   |
| Embankment, compacted | 38902.1 | CY |   |   |
| Supplied from excavation after shrinkage | 25616.1 | CY |   |   |
| Imported fill, compacted | 13286 | CY |   |   |
| Liner area | 457769 | SF | Floor and inside slopes to the crest, plus allowance |   |
| Aeration |   |   |   |   |
| BOD5 sent to the pond in October, the main storage month | 4977.82 | lb/day | Balance sheet |   |
| Aerator power required | 165.927 | HP |   |   |
| Aerator power installed | 175 | HP | Inputs |   |
| Bank height against capacity and total project cost |   |   |   |   |
| Bank height above ground, ft | Room for water, MG | Height over lowest toe, ft | Capital cost of the whole project at this bank height, \$ million (other items unchanged) |   |
| 7 | 19.7442 | 7.2 | 14.2945 |   |
| 7.5 | 20.9311 | 7.7 | 14.448 |   |
| 8 | 22.077 | 8.2 | 14.6081 |   |
| 8.5 | 23.1822 | 8.7 | 14.7748 |   |
| 8.75 | 23.7198 | 8.95 | 14.8606 |   |
| 9 | 24.2474 | 9.2 | 14.948 |   |
| 9.5 | 25.2729 | 9.7 | 15.1275 |   |
| 10 | 26.2593 | 10.2 | 15.3132 |   |
| 11 | 28.1164 | 11.2 | 15.703 |   |
| 12 | 29.8225 | 12.2 | 16.1165 |   |
| 13 | 31.3813 | 13.2 | 16.5528 |   |
| If the spring readings show higher groundwater |   |   |   |   |
| Depth to seasonal high groundwater, ft (cream cell), with the bank height in column E | Room for water, MG | Height over lowest toe, ft | Capital cost of the whole project, \$ million | Bank height, ft |
| 5 | 23.7198 | 8.95 | 14.8606 | 8.75 |
| 4.5 | 23.4825 | 9.45 | 15.2003 | 9.25 |
| 4 | 23.1421 | 9.9 | 15.5232 | 9.7 |

**Sheet: Balance**

| Month-by-month water and nitrogen balance, 2028 production |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Million gallons unless noted. Two back-to-back years are run so the second starts with a realistic pond level. Results are read from the second year. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Results |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Item |   |   |   |   | Wet year | Average year |   |   |   |   |   |   |   |   |   |
| Plant process water, MG |   |   |   |   | 131.76 | 131.76 |   |   |   |   |   |   |   |   |   |
| Straight to the sewer, MG |   |   |   |   | 60.6737 | 60.6737 |   |   |   |   |   |   |   |   |   |
| Returned from pond to sewer in winter, MG |   |   |   |   | 21.699 | 21.699 |   |   |   |   |   |   |   |   |   |
| Put on hay from the pond system, MG |   |   |   |   | 55.4228 | 52.5448 |   |   |   |   |   |   |   |   |   |
| Rain less evaporation on the pond, MG |   |   |   |   | 6.0359 | 3.158 |   |   |   |   |   |   |   |   |   |
| Change in pond over the year, MG |   |   |   |   | 0 | 0 |   |   |   |   |   |   |   |   |   |
| Balance check (should be 0) |   |   |   |   | 0 | 0 |   | If inputs are changed so that evaporation would take the pond below its 1 ft minimum, the model tops it up and a small surplus appears here. In practice the wells would make it up. |   |   |   |   |   |   |   |
| Nitrogen put on hay, lb |   |   |   |   | 42740.2 | 42504.9 |   |   |   |   |   |   |   |   |   |
| Pond storage needed, highest month end, MG |   |   |   |   | 22.2453 | 19.3481 |   |   |   |   |   |   |   |   |   |
| Well water to finish the hay, MG |   |   |   |   | 50.0672 | 63.1191 |   |   |   |   |   |   |   |   |   |
| A. Design wet year (1 in 10), 2028 production |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Month | Days | Rain in | ETo in | Plant flow MGD | Plant BOD5 mg/L | Plant total N mg/L | Plant volume | Straight to sewer | To farm | Rain on pond | Pond evaporation | Available in pond | N in pond lb | N in pond mg/L |
| Lead-in year | Oct | 31 | 4.0428 | 2.1077 | 0.595 | 1577.46 | 84.1309 | 18.445 | 6.7156 | 11.7294 | 1.0865 | 0.4957 | 12.3202 | 8229.96 | 80.0965 |
| Lead-in year | Nov | 30 | 8.064 | 0.9 | 0.325 | 1529.07 | 79.4723 | 9.75 | 6.7046 | 3.0453 | 2.1671 | 0.2116 | 17.321 | 10248.4 | 70.9442 |
| Lead-in year | Dec | 31 | 10.2393 | 0.6074 | 0.1497 | 1381.51 | 73.9536 | 4.6399 | 4.6399 | 0 | 2.7517 | 0.1428 | 19.9299 | 10248.4 | 61.6575 |
| Lead-in year | Jan | 31 | 7.9546 | 0.7013 | 0.075 | 1174.94 | 70.0136 | 2.3249 | 2.3249 | 0 | 2.1377 | 0.1649 | 19.2036 | 8860.49 | 55.3234 |
| Lead-in year | Feb | 28.25 | 6.2269 | 1.0984 | 0.08 | 1129.11 | 67.3318 | 2.2599 | 2.2599 | 0 | 1.6734 | 0.2583 | 15.5465 | 6520.18 | 50.2876 |
| Lead-in year | Mar | 31 | 5.9384 | 2.1019 | 0.085 | 1158.01 | 69.5907 | 2.6353 | 2.6353 | 0 | 1.5959 | 0.4943 | 12.0661 | 4598.5 | 45.6966 |
| Lead-in year | Apr | 30 | 4.5813 | 3.0968 | 0.095 | 1160.58 | 70.4283 | 2.8501 | 2.8501 | 0 | 1.2312 | 0.7282 | 7.7033 | 2744.13 | 42.7131 |
| Lead-in year | May | 31 | 3.1044 | 4.4774 | 0.155 | 1157.84 | 70.9055 | 4.8048 | 4.8048 | 0 | 0.8343 | 1.0529 | 3.0046 | 1148.22 | 45.8213 |
| Lead-in year | Jun | 30 | 1.882 | 5.3639 | 0.335 | 1273.13 | 77.3057 | 10.05 | 8.0524 | 1.9975 | 0.5058 | 1.2614 | 1.2419 | 1287.87 | 124.341 |
| Lead-in year | Jul | 31 | 0.5185 | 6.701 | 0.705 | 1493.06 | 85.5168 | 21.8549 | 7.0952 | 14.7597 | 0.1393 | 1.5758 | 13.3232 | 10526.7 | 94.7371 |
| Lead-in year | Aug | 31 | 0.7048 | 5.9 | 0.885 | 1669.84 | 96.7623 | 27.435 | 6.344 | 21.091 | 0.1894 | 1.3875 | 19.8929 | 17020.4 | 102.59 |
| Lead-in year | Sep | 30 | 1.688 | 4.0671 | 0.8237 | 1641.05 | 92.5499 | 24.71 | 6.2471 | 18.4629 | 0.4536 | 0.9564 | 17.9602 | 14250.9 | 95.1408 |
| Year shown | Oct | 31 | 4.0428 | 2.1077 | 0.595 | 1577.46 | 84.1309 | 18.445 | 6.7156 | 11.7294 | 1.0865 | 0.4957 | 17.2445 | 12137.2 | 84.3925 |
| Year shown | Nov | 30 | 8.064 | 0.9 | 0.325 | 1529.07 | 79.4723 | 9.75 | 6.7046 | 3.0453 | 2.1671 | 0.2116 | 22.2453 | 14155.7 | 76.3004 |
| Year shown | Dec | 31 | 10.2393 | 0.6074 | 0.1497 | 1381.51 | 73.9536 | 4.6399 | 4.6399 | 0 | 2.7517 | 0.1428 | 24.8541 | 14155.7 | 68.2914 |
| Year shown | Jan | 31 | 7.9546 | 0.7013 | 0.075 | 1174.94 | 70.0136 | 2.3249 | 2.3249 | 0 | 2.1377 | 0.1649 | 24.1279 | 12618.4 | 62.7076 |
| Year shown | Feb | 28.25 | 6.2269 | 1.0984 | 0.08 | 1129.11 | 67.3318 | 2.2599 | 2.2599 | 0 | 1.6734 | 0.2583 | 20.4707 | 9965.74 | 58.3727 |
| Year shown | Mar | 31 | 5.9384 | 2.1019 | 0.085 | 1158.01 | 69.5907 | 2.6353 | 2.6353 | 0 | 1.5959 | 0.4943 | 16.9903 | 7735.1 | 54.5881 |
| Year shown | Apr | 30 | 4.5813 | 3.0968 | 0.095 | 1160.58 | 70.4283 | 2.8501 | 2.8501 | 0 | 1.2312 | 0.7282 | 12.6275 | 5519.91 | 52.4139 |
| Year shown | May | 31 | 3.1044 | 4.4774 | 0.155 | 1157.84 | 70.9055 | 4.8048 | 4.8048 | 0 | 0.8343 | 1.0529 | 7.9289 | 3561.54 | 53.8593 |
| Year shown | Jun | 30 | 1.882 | 5.3639 | 0.335 | 1273.13 | 77.3057 | 10.05 | 8.0524 | 1.9975 | 0.5058 | 1.2614 | 3.0555 | 2102.52 | 82.5066 |
| Year shown | Jul | 31 | 0.5185 | 6.701 | 0.705 | 1493.06 | 85.5168 | 21.8549 | 7.0952 | 14.7597 | 0.1393 | 1.5758 | 13.3232 | 10526.7 | 94.7371 |
| Year shown | Aug | 31 | 0.7048 | 5.9 | 0.885 | 1669.84 | 96.7623 | 27.435 | 6.344 | 21.091 | 0.1894 | 1.3875 | 19.8929 | 17020.4 | 102.59 |
| Year shown | Sep | 30 | 1.688 | 4.0671 | 0.8237 | 1641.05 | 92.5499 | 24.71 | 6.2471 | 18.4629 | 0.4536 | 0.9564 | 17.9602 | 14250.9 | 95.1408 |
| Year shown, total |   |   | 54.945 | 37.1229 |   |   |   | 131.76 | 60.6737 | 71.0859 | 14.7659 | 8.7299 |   |   |   |
| B. Average rain year, 2028 production |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Month | Days | Rain in | ETo in | Plant flow MGD | Plant BOD5 mg/L | Plant total N mg/L | Plant volume | Straight to sewer | To farm | Rain on pond | Pond evaporation | Available in pond | N in pond lb | N in pond mg/L |
| Lead-in year | Oct | 31 | 3.2548 | 2.1077 | 0.595 | 1577.46 | 84.1309 | 18.445 | 6.7156 | 11.7294 | 0.8747 | 0.4957 | 12.1085 | 8229.96 | 81.4973 |
| Lead-in year | Nov | 30 | 6.4923 | 0.9 | 0.325 | 1529.07 | 79.4723 | 9.75 | 6.7046 | 3.0453 | 1.7447 | 0.2116 | 16.6869 | 10248.4 | 73.6403 |
| Lead-in year | Dec | 31 | 8.2435 | 0.6074 | 0.1497 | 1381.51 | 73.9536 | 4.6399 | 4.6399 | 0 | 2.2154 | 0.1428 | 18.7594 | 10248.4 | 65.5046 |
| Lead-in year | Jan | 31 | 6.4042 | 0.7013 | 0.075 | 1174.94 | 70.0136 | 2.3249 | 2.3249 | 0 | 1.7211 | 0.1649 | 17.6165 | 8773.89 | 59.7183 |
| Lead-in year | Feb | 28.25 | 5.0132 | 1.0984 | 0.08 | 1129.11 | 67.3318 | 2.2599 | 2.2599 | 0 | 1.3472 | 0.2583 | 13.6332 | 6247.67 | 54.9483 |
| Lead-in year | Mar | 31 | 4.781 | 2.1019 | 0.085 | 1158.01 | 69.5907 | 2.6353 | 2.6353 | 0 | 1.2848 | 0.4943 | 9.8417 | 4147.89 | 50.5346 |
| Lead-in year | Apr | 30 | 3.6884 | 3.0968 | 0.095 | 1160.58 | 70.4283 | 2.8501 | 2.8501 | 0 | 0.9912 | 0.7282 | 5.239 | 2097.19 | 47.998 |
| Lead-in year | May | 31 | 2.4994 | 4.4774 | 0.155 | 1157.84 | 70.9055 | 4.8048 | 4.8048 | 0 | 0.6717 | 1.0529 | 0.3777 | 303.817 | 96.4443 |
| Lead-in year | Jun | 30 | 1.5152 | 5.3639 | 0.335 | 1273.13 | 77.3057 | 10.05 | 8.0524 | 1.9975 | 0.4072 | 1.2614 | 1.1433 | 1287.87 | 135.061 |
| Lead-in year | Jul | 31 | 0.4174 | 6.701 | 0.705 | 1493.06 | 85.5168 | 21.8549 | 7.0952 | 14.7597 | 0.1122 | 1.5758 | 13.296 | 10526.7 | 94.9306 |
| Lead-in year | Aug | 31 | 0.5674 | 5.9 | 0.885 | 1669.84 | 96.7623 | 27.435 | 6.344 | 21.091 | 0.1525 | 1.3875 | 19.856 | 17020.4 | 102.781 |
| Lead-in year | Sep | 30 | 1.359 | 4.0671 | 0.8237 | 1641.05 | 92.5499 | 24.71 | 6.2471 | 18.4629 | 0.3652 | 0.9564 | 17.8717 | 14250.9 | 95.6115 |
| Year shown | Oct | 31 | 3.2548 | 2.1077 | 0.595 | 1577.46 | 84.1309 | 18.445 | 6.7156 | 11.7294 | 0.8747 | 0.4957 | 14.7697 | 10352.1 | 84.0404 |
| Year shown | Nov | 30 | 6.4923 | 0.9 | 0.325 | 1529.07 | 79.4723 | 9.75 | 6.7046 | 3.0453 | 1.7447 | 0.2116 | 19.3481 | 12370.5 | 76.6624 |
| Year shown | Dec | 31 | 8.2435 | 0.6074 | 0.1497 | 1381.51 | 73.9536 | 4.6399 | 4.6399 | 0 | 2.2154 | 0.1428 | 21.4207 | 12370.5 | 69.245 |
| Year shown | Jan | 31 | 6.4042 | 0.7013 | 0.075 | 1174.94 | 70.0136 | 2.3249 | 2.3249 | 0 | 1.7211 | 0.1649 | 20.2777 | 10811.8 | 63.9311 |
| Year shown | Feb | 28.25 | 5.0132 | 1.0984 | 0.08 | 1129.11 | 67.3318 | 2.2599 | 2.2599 | 0 | 1.3472 | 0.2583 | 16.2945 | 8107.35 | 59.6586 |

… (8 more rows and more columns in the original file)

**Sheet: History**

| Check: the pond run through 30 actual water years, October 1995 to September 2025 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Same rules as the Balance sheet, with the rain and ET that were recorded. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Result | Value |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Highest storage, any year, MG | 22.7181 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Exceeded 1 year in 10, MG | 22.3507 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Median year, MG | 19.6234 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Most N applied, lb/yr | 45518 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Plant flow is held at 2028 design values in every year. Only the weather changes. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Water year | Highest storage MG | N applied lb | Irrigated MG | Returned MG |   |   |   |   |   |   |   |   |   |   |   |
| 1996 | 17.793 | 43085.9 | 51.7963 | 21.2055 |   |   |   |   |   |   |   |   |   |   |   |
| 1997 | 17.8633 | 41212.5 | 52.374 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 1998 | 21.6221 | 41516.4 | 52.5583 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 1999 | 22.7181 | 42885.7 | 54.9958 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2000 | 22.062 | 41927.2 | 53.0435 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2001 | 21.5769 | 44447.2 | 56.0147 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2002 | 18.0739 | 40508.3 | 49.0911 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2003 | 19.8895 | 41760.2 | 53.0942 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2004 | 22.3828 | 45234.6 | 57.2608 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2005 | 18.0132 | 42914.4 | 52.2318 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2006 | 18.0012 | 39657.9 | 47.8428 | 21.5592 |   |   |   |   |   |   |   |   |   |   |   |
| 2007 | 20.2036 | 43681.9 | 52.4361 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2008 | 16.3005 | 39366 | 47.4473 | 20.9714 |   |   |   |   |   |   |   |   |   |   |   |
| 2009 | 21.3853 | 44439.1 | 56.1742 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2010 | 18.2406 | 40867.2 | 50.4931 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2011 | 21.4001 | 45518 | 57.7037 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2012 | 18.3999 | 41548.7 | 52.9647 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2013 | 20.9145 | 43855.6 | 53.7693 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2014 | 17.4764 | 43456.1 | 52.4884 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2015 | 16.8393 | 43486.9 | 52.8265 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2016 | 17.9671 | 40454.5 | 49.8171 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2017 | 22.4359 | 43724.7 | 56.3554 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2018 | 19.6242 | 41434.9 | 51.1524 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2019 | 21.2516 | 42281.7 | 52.6282 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2020 | 19.6225 | 43318.1 | 53.0881 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2021 | 16.8868 | 41858.4 | 50.3652 | 20.9177 |   |   |   |   |   |   |   |   |   |   |   |
| 2022 | 17.916 | 42410.5 | 51.2509 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2023 | 18.283 | 40510.2 | 49.74 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2024 | 22.0215 | 42356.2 | 52.6617 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| 2025 | 20.305 | 43133.9 | 53.5803 | 21.699 |   |   |   |   |   |   |   |   |   |   |   |
| Run | Month | Days | Rain in | ETo in | Plant flow MGD | Plant BOD5 mg/L | Plant total N mg/L | Plant volume | Straight to sewer | To farm | Rain on pond | Pond evaporation | Available in pond | N in pond lb | N in pond mg/L |
| 1995 | Oct | 31 | 4.19 | 1.99 | 0.595 | 1577.46 | 84.1309 | 18.445 | 6.7156 | 11.7294 | 1.126 | 0.468 | 12.3875 | 8229.96 | 79.6617 |
| 1995 | Nov | 30 | 9.57 | 0.9 | 0.325 | 1529.07 | 79.4723 | 9.75 | 6.7046 | 3.0453 | 2.5718 | 0.2116 | 17.793 | 10248.4 | 69.0624 |
| 1995 | Dec | 31 | 6.04 | 0.62 | 0.1497 | 1381.51 | 73.9536 | 4.6399 | 4.6399 | 0 | 1.6232 | 0.1458 | 19.2704 | 10248.4 | 63.7676 |
| 1996 | Jan | 31 | 4.33 | 0.73 | 0.075 | 1174.94 | 70.0136 | 2.3249 | 2.3249 | 0 | 1.1636 | 0.1717 | 17.5633 | 8812.99 | 60.1661 |
| 1996 | Feb | 28.25 | 3.76 | 1.13 | 0.08 | 1129.11 | 67.3318 | 2.2599 | 2.2599 | 0 | 1.0105 | 0.2657 | 13.2358 | 6267.82 | 56.7808 |
| 1996 | Mar | 31 | 3.05 | 2.15 | 0.085 | 1158.01 | 69.5907 | 2.6353 | 2.6353 | 0 | 0.8197 | 0.5056 | 8.9678 | 4098.02 | 54.7923 |
| 1996 | Apr | 30 | 2.3 | 3.12 | 0.095 | 1160.58 | 70.4283 | 2.8501 | 2.8501 | 0 | 0.6181 | 0.7337 | 3.9865 | 1874.54 | 56.3812 |
| 1996 | May | 31 | 2.82 | 4.32 | 0.155 | 1157.84 | 70.9055 | 4.8048 | 4.8048 | 0 | 0.7578 | 1.0159 | 0 | 0 | 0 |
| 1996 | Jun | 30 | 1.11 | 5.54 | 0.335 | 1273.13 | 77.3057 | 10.05 | 8.0524 | 1.9975 | 0.2983 | 1.3028 | 0.993 | 1287.87 | 155.504 |
| 1996 | Jul | 31 | 0.51 | 6.94 | 0.705 | 1493.06 | 85.5168 | 21.8549 | 7.0952 | 14.7597 | 0.1371 | 1.632 | 13.2647 | 10526.7 | 95.1548 |
| 1996 | Aug | 31 | 0.43 | 5.97 | 0.885 | 1669.84 | 96.7623 | 27.435 | 6.344 | 21.091 | 0.1156 | 1.4039 | 19.8026 | 17020.4 | 103.058 |
| 1996 | Sep | 30 | 0.97 | 4.2 | 0.8237 | 1641.05 | 92.5499 | 24.71 | 6.2471 | 18.4629 | 0.2607 | 0.9877 | 17.7359 | 14250.9 | 96.3436 |
| 1996 | Oct | 31 | 3.26 | 2.16 | 0.595 | 1577.46 | 84.1309 | 18.445 | 6.7156 | 11.7294 | 0.8761 | 0.508 | 12.0975 | 8229.96 | 81.5707 |
| 1996 | Nov | 30 | 9.4 | 0.88 | 0.325 | 1529.07 | 79.4723 | 9.75 | 6.7046 | 3.0453 | 2.5261 | 0.2069 | 17.4621 | 10248.4 | 70.371 |
| 1996 | Dec | 31 | 12.07 | 0.61 | 0.1497 | 1381.51 | 73.9536 | 4.6399 | 4.6399 | 0 | 3.2437 | 0.1434 | 20.5623 | 10248.4 | 59.761 |
| 1997 | Jan | 31 | 9.93 | 0.7 | 0.075 | 1174.94 | 70.0136 | 2.3249 | 2.3249 | 0 | 2.6686 | 0.1646 | 20.3672 | 8903.18 | 52.414 |
| 1997 | Feb | 28.25 | 8.82 | 1.07 | 0.08 | 1129.11 | 67.3318 | 2.2599 | 2.2599 | 0 | 2.3703 | 0.2516 | 17.4137 | 6685.95 | 46.037 |
| 1997 | Mar | 31 | 5.81 | 2.03 | 0.085 | 1158.01 | 69.5907 | 2.6353 | 2.6353 | 0 | 1.5614 | 0.4774 | 13.9157 | 4926.7 | 42.4508 |
| 1997 | Apr | 30 | 5.07 | 3.07 | 0.095 | 1160.58 | 70.4283 | 2.8501 | 2.8501 | 0 | 1.3625 | 0.7219 | 9.6905 | 3204.04 | 39.6447 |
| 1997 | May | 31 | 2.32 | 4.77 | 0.155 | 1157.84 | 70.9055 | 4.8048 | 4.8048 | 0 | 0.6235 | 1.1217 | 4.7122 | 1722.78 | 43.8366 |

… (340 more rows and more columns in the original file)

**Sheet: Options**

| Options and sensitivities |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Each row of the table drives its own two-year balance further down the sheet. Design wet year throughout. Blue cells may be changed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case | Cooling water out (1/0) | Sewer open (1/0) | Winter return (1/0) | Share of sewer limit used | Flow multiplier | Acre multiplier | Wet year (1/0) | Yield share | Highest storage MG | With hold reserve MG | Fits the pond? | N applied lb | N limit lb | Irrigated MG | To sewer MG |
| 1. Recommended arrangement | 1 | 1 | 1 | 0.95 | 1 | 1 | 1 | 1 | 22.2453 | 23.3627 | yes | 42740.2 | 63526.4 | 55.4228 | 82.3728 |
| 2. Close the sewer, cooling water taken out | 1 | 0 | 0 | 0.95 | 1 | 1 | 1 | 1 | 93.1933 | 93.1933 | NO | 63526.4 | 63526.4 | 94.4108 | 0 |
| 3. Recommended, but no winter return to the sewer | 1 | 1 | 0 | 0.95 | 1 | 1 | 1 | 1 | 29.8465 | 30.964 | NO | 53334.3 | 63526.4 | 77.1218 | 60.6737 |
| 4. Recommended, but cooling water stays in | 0 | 1 | 1 | 0.95 | 1 | 1 | 1 | 1 | 32.736 | 34.2068 | NO | 51564.4 | 63526.4 | 86.7872 | 100.317 |
| 5. Use the full sewer limits, no 5 percent margin | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 1 | 21.2101 | 22.3864 | yes | 40617.2 | 63526.4 | 51.5015 | 86.2941 |
| 6. Use only 90 percent of the sewer limits | 1 | 1 | 1 | 0.9 | 1 | 1 | 1 | 1 | 23.5499 | 24.6085 | NO | 44934.8 | 63526.4 | 59.3441 | 78.4514 |
| 7. Plant flow 5 percent higher, same strength | 1 | 1 | 1 | 0.95 | 1.05 | 1 | 1 | 1 | 25.0071 | 26.1245 | NO | 46675.5 | 63526.4 | 61.6174 | 82.7661 |
| 8. Ten percent fewer acres | 1 | 1 | 1 | 0.95 | 1 | 0.9 | 1 | 1 | 23.5488 | 24.6663 | NO | 42432.2 | 57173.8 | 55.4228 | 82.3728 |
| 9. Average rain year | 1 | 1 | 1 | 0.95 | 1 | 1 | 0 | 1 | 19.3481 | 20.4656 | yes | 42504.9 | 63526.4 | 52.5448 | 82.3728 |
| 10. First full year of a new hay stand (55 percent yield) | 1 | 1 | 1 | 0.95 | 1 | 1 | 1 | 0.55 | 29.0348 | 30.1523 | NO | 34939.5 | 34939.5 | 47.421 | 82.3728 |
| Case 2: the highest storage is in the second year and keeps growing, because the farm cannot use a full year of nitrogen. Case 2 first winter alone (end of April, from an empty pond), MG: |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Case 10 shows why the hay must be sown in September 2028: in its first full year the stand cannot take the nitrogen and water backs up in the pond. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Recommended arrangement |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Month | Days | Rain in | ETo in | Plant flow MGD | Plant BOD5 mg/L | Plant total N mg/L | Plant volume | Straight to sewer | To farm | Rain on pond | Pond evaporation | Available in pond | N in pond lb | N in pond mg/L |
| Lead-in year | Oct | 31 | 4.0428 | 2.1077 | 0.595 | 1577.46 | 84.1309 | 18.445 | 6.7156 | 11.7294 | 1.0865 | 0.4957 | 12.3202 | 8229.96 | 80.0965 |
| Lead-in year | Nov | 30 | 8.064 | 0.9 | 0.325 | 1529.07 | 79.4723 | 9.75 | 6.7046 | 3.0453 | 2.1671 | 0.2116 | 17.321 | 10248.4 | 70.9442 |
| Lead-in year | Dec | 31 | 10.2393 | 0.6074 | 0.1497 | 1381.51 | 73.9536 | 4.6399 | 4.6399 | 0 | 2.7517 | 0.1428 | 19.9299 | 10248.4 | 61.6575 |
| Lead-in year | Jan | 31 | 7.9546 | 0.7013 | 0.075 | 1174.94 | 70.0136 | 2.3249 | 2.3249 | 0 | 2.1377 | 0.1649 | 19.2036 | 8860.49 | 55.3234 |
| Lead-in year | Feb | 28.25 | 6.2269 | 1.0984 | 0.08 | 1129.11 | 67.3318 | 2.2599 | 2.2599 | 0 | 1.6734 | 0.2583 | 15.5465 | 6520.18 | 50.2876 |
| Lead-in year | Mar | 31 | 5.9384 | 2.1019 | 0.085 | 1158.01 | 69.5907 | 2.6353 | 2.6353 | 0 | 1.5959 | 0.4943 | 12.0661 | 4598.5 | 45.6966 |
| Lead-in year | Apr | 30 | 4.5813 | 3.0968 | 0.095 | 1160.58 | 70.4283 | 2.8501 | 2.8501 | 0 | 1.2312 | 0.7282 | 7.7033 | 2744.13 | 42.7131 |
| Lead-in year | May | 31 | 3.1044 | 4.4774 | 0.155 | 1157.84 | 70.9055 | 4.8048 | 4.8048 | 0 | 0.8343 | 1.0529 | 3.0046 | 1148.22 | 45.8213 |
| Lead-in year | Jun | 30 | 1.882 | 5.3639 | 0.335 | 1273.13 | 77.3057 | 10.05 | 8.0524 | 1.9975 | 0.5058 | 1.2614 | 1.2419 | 1287.87 | 124.341 |
| Lead-in year | Jul | 31 | 0.5185 | 6.701 | 0.705 | 1493.06 | 85.5168 | 21.8549 | 7.0952 | 14.7597 | 0.1393 | 1.5758 | 13.3232 | 10526.7 | 94.7371 |
| Lead-in year | Aug | 31 | 0.7048 | 5.9 | 0.885 | 1669.84 | 96.7623 | 27.435 | 6.344 | 21.091 | 0.1894 | 1.3875 | 19.8929 | 17020.4 | 102.59 |
| Lead-in year | Sep | 30 | 1.688 | 4.0671 | 0.8237 | 1641.05 | 92.5499 | 24.71 | 6.2471 | 18.4629 | 0.4536 | 0.9564 | 17.9602 | 14250.9 | 95.1408 |
| Year shown | Oct | 31 | 4.0428 | 2.1077 | 0.595 | 1577.46 | 84.1309 | 18.445 | 6.7156 | 11.7294 | 1.0865 | 0.4957 | 17.2445 | 12137.2 | 84.3925 |
| Year shown | Nov | 30 | 8.064 | 0.9 | 0.325 | 1529.07 | 79.4723 | 9.75 | 6.7046 | 3.0453 | 2.1671 | 0.2116 | 22.2453 | 14155.7 | 76.3004 |
| Year shown | Dec | 31 | 10.2393 | 0.6074 | 0.1497 | 1381.51 | 73.9536 | 4.6399 | 4.6399 | 0 | 2.7517 | 0.1428 | 24.8541 | 14155.7 | 68.2914 |
| Year shown | Jan | 31 | 7.9546 | 0.7013 | 0.075 | 1174.94 | 70.0136 | 2.3249 | 2.3249 | 0 | 2.1377 | 0.1649 | 24.1279 | 12618.4 | 62.7076 |
| Year shown | Feb | 28.25 | 6.2269 | 1.0984 | 0.08 | 1129.11 | 67.3318 | 2.2599 | 2.2599 | 0 | 1.6734 | 0.2583 | 20.4707 | 9965.74 | 58.3727 |
| Year shown | Mar | 31 | 5.9384 | 2.1019 | 0.085 | 1158.01 | 69.5907 | 2.6353 | 2.6353 | 0 | 1.5959 | 0.4943 | 16.9903 | 7735.1 | 54.5881 |
| Year shown | Apr | 30 | 4.5813 | 3.0968 | 0.095 | 1160.58 | 70.4283 | 2.8501 | 2.8501 | 0 | 1.2312 | 0.7282 | 12.6275 | 5519.91 | 52.4139 |
| Year shown | May | 31 | 3.1044 | 4.4774 | 0.155 | 1157.84 | 70.9055 | 4.8048 | 4.8048 | 0 | 0.8343 | 1.0529 | 7.9289 | 3561.54 | 53.8593 |
| Year shown | Jun | 30 | 1.882 | 5.3639 | 0.335 | 1273.13 | 77.3057 | 10.05 | 8.0524 | 1.9975 | 0.5058 | 1.2614 | 3.0555 | 2102.52 | 82.5066 |
| Year shown | Jul | 31 | 0.5185 | 6.701 | 0.705 | 1493.06 | 85.5168 | 21.8549 | 7.0952 | 14.7597 | 0.1393 | 1.5758 | 13.3232 | 10526.7 | 94.7371 |
| Year shown | Aug | 31 | 0.7048 | 5.9 | 0.885 | 1669.84 | 96.7623 | 27.435 | 6.344 | 21.091 | 0.1894 | 1.3875 | 19.8929 | 17020.4 | 102.59 |
| Year shown | Sep | 30 | 1.688 | 4.0671 | 0.8237 | 1641.05 | 92.5499 | 24.71 | 6.2471 | 18.4629 | 0.4536 | 0.9564 | 17.9602 | 14250.9 | 95.1408 |
| Year shown, total |   |   | 54.945 | 37.1229 |   |   |   | 131.76 | 60.6737 | 71.0859 | 14.7659 | 8.7299 |   |   |   |
| 2. Close the sewer, cooling water taken out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run | Month | Days | Rain in | ETo in | Plant flow MGD | Plant BOD5 mg/L | Plant total N mg/L | Plant volume | Straight to sewer | To farm | Rain on pond | Pond evaporation | Available in pond | N in pond lb | N in pond mg/L |
| Lead-in year | Oct | 31 | 4.0428 | 2.1077 | 0.595 | 1577.46 | 84.1309 | 18.445 | 0 | 18.445 | 1.0865 | 0.4957 | 19.0358 | 12941.9 | 81.5198 |
| Lead-in year | Nov | 30 | 8.064 | 0.9 | 0.325 | 1529.07 | 79.4723 | 9.75 | 0 | 9.75 | 2.1671 | 0.2116 | 30.7412 | 19404.2 | 75.6849 |
| Lead-in year | Dec | 31 | 10.2393 | 0.6074 | 0.1497 | 1381.51 | 73.9536 | 4.6399 | 0 | 4.6399 | 2.7517 | 0.1428 | 37.9899 | 22265.9 | 70.276 |
| Lead-in year | Jan | 31 | 7.9546 | 0.7013 | 0.075 | 1174.94 | 70.0136 | 2.3249 | 0 | 2.3249 | 2.1377 | 0.1649 | 42.2876 | 23623.5 | 66.9831 |
| Lead-in year | Feb | 28.25 | 6.2269 | 1.0984 | 0.08 | 1129.11 | 67.3318 | 2.2599 | 0 | 2.2599 | 1.6734 | 0.2583 | 45.9626 | 24892.5 | 64.9379 |
| Lead-in year | Mar | 31 | 5.9384 | 2.1019 | 0.085 | 1158.01 | 69.5907 | 2.6353 | 0 | 2.6353 | 1.5959 | 0.4943 | 49.6994 | 26422 | 63.7453 |
| Lead-in year | Apr | 30 | 4.5813 | 3.0968 | 0.095 | 1160.58 | 70.4283 | 2.8501 | 0 | 2.8501 | 1.2312 | 0.7282 | 53.0525 | 28096.1 | 63.5 |
| Lead-in year | May | 31 | 3.1044 | 4.4774 | 0.155 | 1157.84 | 70.9055 | 4.8048 | 0 | 4.8048 | 0.8343 | 1.0529 | 57.6386 | 30937.4 | 64.3582 |
| Lead-in year | Jun | 30 | 1.882 | 5.3639 | 0.335 | 1273.13 | 77.3057 | 10.05 | 0 | 10.05 | 0.5058 | 1.2614 | 60.8177 | 34134.5 | 67.2974 |
| Lead-in year | Jul | 31 | 0.5185 | 6.701 | 0.705 | 1493.06 | 85.5168 | 21.8549 | 0 | 21.8549 | 0.1393 | 1.5758 | 61.7681 | 38795.1 | 75.3088 |
| Lead-in year | Aug | 31 | 0.7048 | 5.9 | 0.885 | 1669.84 | 96.7623 | 27.435 | 0 | 27.435 | 0.1894 | 1.3875 | 51.5717 | 38052.2 | 88.4711 |
| Lead-in year | Sep | 30 | 1.688 | 4.0671 | 0.8237 | 1641.05 | 92.5499 | 24.71 | 0 | 24.71 | 0.4536 | 0.9564 | 45.3415 | 34666.7 | 91.675 |
| Year shown | Oct | 31 | 4.0428 | 2.1077 | 0.595 | 1577.46 | 84.1309 | 18.445 | 0 | 18.445 | 1.0865 | 0.4957 | 59.1766 | 43632.4 | 88.4083 |
| Year shown | Nov | 30 | 8.064 | 0.9 | 0.325 | 1529.07 | 79.4723 | 9.75 | 0 | 9.75 | 2.1671 | 0.2116 | 70.882 | 50094.6 | 84.7402 |
| Year shown | Dec | 31 | 10.2393 | 0.6074 | 0.1497 | 1381.51 | 73.9536 | 4.6399 | 0 | 4.6399 | 2.7517 | 0.1428 | 78.1307 | 52956.4 | 81.27 |
| Year shown | Jan | 31 | 7.9546 | 0.7013 | 0.075 | 1174.94 | 70.0136 | 2.3249 | 0 | 2.3249 | 2.1377 | 0.1649 | 82.4284 | 54313.9 | 79.0075 |

… (231 more rows and more columns in the original file)

**Sheet: Salt**

| Sodium in the water sent to the farm: caustic peeler against steam peeler |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Month | Flow today MGD | Na mg/L | Ca mg/L | Mg mg/L | EC dS/m | 2028 flow MGD | Na, steam mg/L | Na, caustic mg/L | SAR, steam | SAR, caustic | To farm, wet yr MG | Irrigated MG | Na today, SAR |
| Jan | 0.21 | 93.3333 | 20.4 | 6.7667 | 0.6 | 0.075 | 248.742 | 248.742 | 12.1927 | 12.1927 | 0 | 0 | 4.575 |
| Feb | 0.215 | 92.6667 | 19.4333 | 6.9 | 0.6267 | 0.08 | 237.235 | 237.235 | 11.7687 | 11.7687 | 0 | 0 | 4.597 |
| Mar | 0.22 | 96.3333 | 20.4333 | 7.1 | 0.6367 | 0.085 | 238.201 | 238.201 | 11.5696 | 11.5696 | 0 | 0 | 4.679 |
| Apr | 0.23 | 101.667 | 19.9333 | 6.9333 | 0.6967 | 0.095 | 236.188 | 236.188 | 11.6127 | 11.6127 | 0 | 0 | 4.9987 |
| May | 0.29 | 113.667 | 19.9333 | 6.9 | 0.7833 | 0.155 | 206.574 | 206.574 | 10.1655 | 10.1655 | 0 | 6.1153 | 5.5936 |
| Jun | 0.47 | 135.667 | 21.9 | 6.6 | 0.9733 | 0.335 | 187.518 | 187.518 | 9.0183 | 9.0183 | 1.9975 | 3.0555 | 6.5246 |
| Jul | 0.84 | 159.333 | 23.1333 | 6.8667 | 1.15 | 0.705 | 188.504 | 188.504 | 8.8429 | 8.8429 | 14.7597 | 13.3232 | 7.4745 |
| Aug | 1.02 | 180.667 | 22.9333 | 7.2 | 1.28 | 0.885 | 207.158 | 207.158 | 9.669 | 9.669 | 21.091 | 19.8929 | 8.4325 |
| Sep | 0.9 | 200 | 19.9667 | 6.9 | 1.3633 | 0.8237 | 217.886 | 269.203 | 10.7165 | 13.2405 | 18.4629 | 13.0359 | 9.8368 |
| Oct | 0.62 | 216 | 19.6 | 6.8333 | 1.42 | 0.595 | 224.781 | 357.979 | 11.1407 | 17.7422 | 11.7294 | 0 | 10.7054 |
| Nov | 0.35 | 195.333 | 19.7333 | 6.9667 | 1.22 | 0.325 | 209.821 | 453.674 | 10.3402 | 22.3576 | 3.0453 | 0 | 9.6262 |
| Dec | 0.235 | 114.667 | 19.9333 | 6.8 | 0.82 | 0.1497 | 176.043 | 415.173 | 8.686 | 20.4847 | 0 | 0 | 5.6577 |
| Sent to farm, weighted |   |   | 21.4882 | 6.9655 |   |   | 208.541 | 254.294 | 10.0003 | 12.1943 |   |   |   |
|   |   |   | 660.962 | Sodium added by a caustic peeler, lb a day |   |   |   |   |   |   |   |   |   |
|   |   |   | 30.0738 | ... over the 91-day season, tons |   |   |   |   |   |   |   |   |   |
|   |   |   | 6 | Target SAR after gypsum |   |   |   |   |   |   |   |   |   |
|   |   |   | 251.901 | Gypsum needed, steam case, mg/L of irrigation water (86 mg per meq) |   |   |   |   |   |   |   |   |   |
|   |   |   | 58.2177 | Gypsum, steam case, tons a year |   |   |   |   |   |   |   |   |   |
|   |   |   | 0.299 | Gypsum, steam case, tons an acre a year |   |   |   |   |   |   |   |   |   |
| SAR (sodium adsorption ratio) compares sodium with calcium and magnesium. High sodium makes silty clay loam seal at the surface and take water slowly. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Common irrigation guidance (Ayers and Westcot, FAO 29): at SAR 6-12 there is slight to moderate risk with EC between 0.5 and 1.9; above SAR 12 the risk is slight to moderate up to EC 2.9. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Assumes calcium and magnesium stay at the MH-4 values when the cooling water leaves, and that root line water with a steam peeler carries city-water sodium. Neither has been measured. |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Wells and loads**

| Well nitrate trend, and other loads on the hay |   |   |   |   |   |
|---|---|---|---|---|---|
| Sampled (nitrate as N, mg/L) | W-1 | W-2 | W-3 |   |   |
| 2012-04-18 | 5.1 | 4.6 | 6.4 |   |   |
| 2015-04-22 | 5.6 | 4.9 | 6.9 |   |   |
| 2018-04-17 | 6 | 5.3 | 7.5 |   |   |
| 2021-04-20 | 6.3 | 5.8 | 8 |   |   |
| 2023-04-19 | 6.6 | 6.1 | 8.3 |   |   |
| 2025-04-16 | 6.9 | 6.2 | 8.6 |   |   |
| Rise, mg/L a year | 0.1337 | 0.132 | 0.1714 |   |   |
| Year it reaches the drinking water limit of 10, if the trend holds | 2048.19 | 2053.78 | 2033.17 |   |   |
| Nitrogen on the hay with well water counted |   |   |   |   |   |
| Item | Wet year | Average year |   |   |   |
| Process nitrogen, lb | 42740.2 | 42504.9 |   |   |   |
| Well water nitrogen, lb | 2755.9 | 3474.33 |   |   |   |
| Total, lb an acre | 233.649 | 236.13 |   |   |   |
| Share of the limit | 0.7162 | 0.7238 |   |   |   |
| Highest month of well pumping, gpm (wells yield 800) | 517.702 | 533.272 |   |   |   |
| BOD5 and phosphorus on the hay, design wet year |   |   |   |   |   |
| Month | Irrigated MG | BOD5 mg/L | BOD5 lb/ac/day | Total P mg/L | P applied lb |
| May | 6.1153 | 1157.84 | 9.7827 | 13.1104 | 668.649 |
| Jun | 3.0555 | 1273.13 | 5.5538 | 12.6386 | 322.069 |
| Jul | 13.3232 | 1493.06 | 27.4839 | 14.3234 | 1591.55 |
| Aug | 19.8929 | 1669.84 | 45.8951 | 16.1001 | 2671.12 |
| Sep | 13.0359 | 1641.05 | 30.542 | 14.1957 | 1543.35 |
| Highest BOD5 load, lb/ac/day; phosphorus, lb/ac/yr |   |   | 45.8951 |   | 34.9052 |
| BOD5: no credit for the pond. Up to about 100 lb/ac/day is usual for food processing water on grass. Phosphorus: 6 tons of grass hay removes roughly 35 to 40 lb/ac (0.3 percent of dry matter), so soil tests should be watched. Root line phosphorus is not known. |   |   |   |   |   |

**Sheet: Pipeline**

| Transmission main check |   |   |   |
|---|---|---|---|
| Item | Value | Unit | Note |
| Length | 17950 | ft | Price list |
| Inside diameter, 14 in. DR 11 HDPE (IPS) | 11.3 | in | Outside 14.00 in., wall 1.27 in. plus tolerance |
| Highest day: record day less cooling water less sewer share | 0.863 | MGD | August |
| Design flow | 1.2 | MGD | Highest day with about a third more for pump cycling |
| Design flow | 833.333 | gpm |   |
| Velocity | 2.666 | ft/s | 2 to 5 ft/s is usual for screened wastewater |
| Roughness, Hazen-Williams C | 140 | - | Assumption, aged pipe with some film |
| Friction loss | 37.8396 | ft |   |
| Friction loss | 16.3846 | psi | Static lift is not known (no plant elevation in the file). DR 11 pipe is rated 160 to 200 psi, so there is room for it. |
| Winter return, highest rate | 0.1636 | MGD | Same main, reversed. December to April only. |
| Velocity on return | 0.3635 | ft/s | Low. Flush with a higher rate at intervals, or return in batches. |
| Irrigation pumps: highest month crop need, average year | 1.1968 | MGD | Process water plus well water |
| ... running 18 hours a day | 1108.16 | gpm |   |

… (8 more sheets in the original file: Cost, Spending, Schedule, 2019 check, Data\_Flow, Data\_Lab, Data\_Minerals, Data\_Climate)

## Home\_Farm\_Feasibility\_Report.docx

[Open the file](output/Home_Farm_Feasibility_Report.docx) · Word document, 561 KB

Feasibility report to the Board of Directors, Long Tom Growers Cooperative, February 19, 2026 meeting

#### Summary

**Recommendation: proceed with changes.** Build a storage pond and irrigation system at Home Farm, and keep the sewer connection. The 2019 plan, which sent all of Plant 1’s process water to the farm and closed the sewer, cannot be built or operated.

**Why the farm cannot take it all.** In 2028 the plant will send out about 94,200 pounds of nitrogen a year. After setbacks, wetland, tiled ground and the orchard lease, 195 of the farm’s 384 acres can be irrigated. In hay, the heaviest user available, they can take about 63,500 pounds, or two thirds. One wet winter would also need 54 million gallons of storage, and the only workable pond site holds 23.7. The 2019 pond site is mapped wetland and stands under water in winter.

**What would work at 2028 production.**

- The plant keeps sending the sewer what the new permit allows, all year.

- A lined pond on the north end of Field 7 stores what is left over. A 3.4-mile main connects it to the plant.

- Hay on 195 acres of Fields 3, 5, 6, 7 and 8 takes the water from May through September.

- The fall surplus waits in the pond and goes back to the sewer in winter, when the plant makes little.

- Clean cooling water, 29 percent of today’s flow, comes out of the process sewer.

**Cost: \$14.9 million** in current dollars, with contingency and engineering. That is inside the \$15.0 million ceiling by only \$0.1 million. If spring groundwater at the pond proves six inches higher than assumed, the cost is about \$15.2 million. No land is bought and production is not reduced.

**In service: not by July 1, 2028.** The state permit cannot arrive before that month, and the pond takes one full dry season to build. The pond can store water from November 1, 2029, and irrigation can start May 1, 2030. New sewer limits begin July 1, 2028, so the cooperative needs an extension from the sewer Authority. **The request is due by June 30, 2026.**

**What the board is asked to authorize now**

1\. Adopt this arrangement, and keep sewer permit IU-0218.

2\. Spend up to \$1.22 million on the first stage, which is part of the \$14.9 million: monitoring wells, the state permit application, preliminary design and removal of the cooling water.

3\. Send the extension request to the Authority by May 29, 2026.

4\. Buy the steam peeler, not the caustic one, for the new root vegetable line. The order date is August 2026.

5\. Sign no seed contract on Fields 3, 5, 6, 7 or 8 that runs past the 2028 harvest.

Pond construction is not being approved now. It returns to the board once the state permit is issued.

#### 1. The water and the new sewer limits

Plant 1 sent out an average of 171 million gallons of process water a year in 2023 through 2025. One million gallons covers 37 acres an inch deep. Two changes are coming.

- **Cooling water should come out.** Engine Room 2 runs 135,000 gallons a day of clean city water once through its coolers and into the process sump. It is 29 percent of the flow and carries almost no waste. The Authority’s rules already bar clean water from the sewer without a written agreement, and the cooperative has none.

- **The root vegetable line goes in.** From September 15, 2028 it adds 110,000 gallons a day until December 14 each year.

With both changes, 2028 volume is about 132 million gallons. The waste in it does not shrink, so the water is stronger. About 70 percent of it leaves the plant from July through October.

The Authority will cut the sewer permit on July 1, 2028. Flow drops from 1.25 to 0.30 million gallons a day. Waste strength is measured as BOD5, the oxygen the waste uses up as it breaks down, and that limit drops from 13,500 to 3,000 pounds a day. Both apply in every month as monthly averages. The sewer alone handles the plant from December through May and fails from June through November.

(picture: Bar charts of 2028 monthly flow and BOD5 against the new limits)

Figure 1. Plant 1 in 2028 with the cooling water removed, against the new sewer limits. Red months are over.

The limit on BOD5 bites harder than the limit on flow. In August the sewer can take about 215,000 gallons a day of the plant’s 885,000 before it reaches its BOD5 limit. Treating the water at the plant would not solve this alone, because the flow would still be about three times the limit.

#### 2. Why all of it cannot go to the farm

##### Nitrogen sets the limit on land

The state Department of Environmental Quality (DEQ) will allow only the water and nitrogen the crop can use, field by field. Table 1 shows what is left of the farm once its rules, the soils and the lease are applied.

Table 1. The nine fields

| **Field**   | **Gross acres** | **Usable acres** | **Finding**                                         | **Hay, dry tons/ac** | **Nitrogen limit, lb/ac** |
|-------------|-----------------|------------------|-----------------------------------------------------|----------------------|---------------------------|
| **Field 1** | 32.0            | \-               | Claypan, ponds into April, one third mapped wetland | \-                   | \-                        |
| **Field 2** | 32.5            | \-               | Mapped wetland and flood zone                       | \-                   | \-                        |
| **Field 3** | 36.7            | 34               | Use                                                 | 6.0                  | 316                       |
| **Field 4** | 46.7            | \-               | Tile drains to the slough; DEQ will not allow it    | \-                   | \-                        |
| **Field 5** | 48.3            | 42               | Use                                                 | 6.5                  | 343                       |
| **Field 6** | 47.0            | 43               | Use, off the wet spots by the ditch                 | 5.5                  | 290                       |
| **Field 7** | 46.3            | 31               | Use, less the pond site                             | 6.5                  | 343                       |
| **Field 8** | 47.8            | 44               | Use                                                 | 6.5                  | 343                       |
| **Field 9** | 46.5            | \-               | Orchard lease to December 31, 2033                  | \-                   | \-                        |
| **Farm**    | **383.8**       | **195**          |                                                     |                      | **326 avg**               |

The limit of 63,500 pounds compares with 94,200 leaving the plant. The whole load would need about 289 acres of good hay ground. Bringing in Field 4 with its tile plugged and getting Field 9 back would raise the limit to about 88,300 pounds, still short. If the fields stayed in grass seed, the limit would be only 24,100 pounds, and seed crops stop needing water in mid June, before the heavy flow begins.

##### Winter sets the limit on storage

No process water can go on the fields from October 1 to April 30. With the sewer closed, a wet winter and the design storm would need about 54 million gallons of storage. The pond would not empty the next summer either, because of the nitrogen limit, so the shortfall would grow every year.

##### What changed since 2019

Table 2. The 2019 concept against the record

| **Item**              | **2019 concept**                            | **Finding**                                                                                                                         |
|-----------------------|---------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------|
| **Nitrogen**          | 50 mg/L, a plain average of the lab reports | 62 mg/L today when each sample is weighted by that day’s flow; 86 mg/L in 2028. Summer water is both larger in volume and stronger. |
| **Land**              | All 384 acres, in grass seed                | 195 acres, in hay                                                                                                                   |
| **Pond site**         | Field 2, dug 9 feet deep                    | Mapped wetland, 90 percent in the flood zone. Water stood over the site from November through January.                              |
| **Pond size**         | 45 million gallons, average rain            | About 54 for one wet winter, and then growing                                                                                       |
| **Season**            | April through October                       | May through September                                                                                                               |
| **Liner**             | Native clay                                 | Double membrane with leak detection                                                                                                 |
| **Closing the sewer** | Saves the monthly charge                    | Gives up the allocation. Reconnection would depend on capacity the Authority does not hold in reserve.                              |

#### 3. The arrangement that works

(picture: Map of Home Farm showing pond on Field 7 and hay on Fields 3, 5, 6, 7 and 8)

Figure 2. Home Farm with the recommended pond and hay ground. Field, wetland and flood lines are from drawing HF-101 and have not been checked on the ground.

Table 3. What would be built

| **Part**               | **Description**                                                                                                                  |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------|
| **Cooling water line** | Takes 135,000 gallons a day of clean water out of the process sump to a storm main, after its chlorine is removed                |
| **Plant pump station** | Screen, pumps with a standby, and controls                                                                                       |
| **Main**               | 17,950 feet of 14-inch plastic pipe with two bored crossings, on easements in hand. It is fitted to run both ways.               |
| **Pond**               | 900 by 600 feet outside, 23.7 million gallons of working room, double liner, 175 horsepower of floating aerators to control odor |
| **Irrigation**         | Pump station at the pond, buried lines and reels or linears on 195 acres. Wells W-1 and W-2 tie in with backflow protection.     |
| **Hay**                | Orchardgrass and tall fescue, cut four times, all hay removed                                                                    |
| **Monitoring**         | Six new groundwater wells                                                                                                        |

##### How a year runs

- **May to September.** The sewer takes its full share. The rest goes to the hay, mostly the same day, and the pond stays low.

- **October and November.** Irrigation has stopped but the plant is still busy. The surplus fills the pond.

- **December to April.** The plant makes little, so the sewer has room. Pond water returns down the same main to the plant, passes the meter at MH-4 and uses the rest of the permit.

- **Sewer holds.** Between November and April the Authority can stop all discharge for up to five days on four hours’ notice. It would have done so in seven of the last ten winters. The pond keeps 1.1 million gallons of room for that.

#### 4. Where the water goes every month

Table 4 is the answer for both agencies. It assumes full 2028 production and a wet year of the kind expected once in ten, 55 inches of rain against an average of 44. It uses 95 percent of the sewer limits, to leave a margin for ordinary swings.

Table 4. Monthly water balance, wet year, million gallons

| **Month**     | **Plant makes** | **Rain less evaporation on pond** | **Plant to sewer** | **Pond to sewer** | **To the hay** | **In pond, month end** | **Sewer flow, MGD** | **Sewer BOD5, lb/day** |
|---------------|-----------------|-----------------------------------|--------------------|-------------------|----------------|------------------------|---------------------|------------------------|
| **October**   | 18.4            | 0.6                               | 6.7                | 0.0               | 0.0            | 17.2                   | 0.22                | 2,850                  |
| **November**  | 9.7             | 2.0                               | 6.7                | 0.0               | 0.0            | 22.2                   | 0.22                | 2,850                  |
| **December**  | 4.6             | 2.6                               | 4.6                | 2.7               | 0.0            | 22.2                   | 0.24                | 2,850                  |
| **January**   | 2.3             | 2.0                               | 2.3                | 5.1               | 0.0            | 19.1                   | 0.24                | 2,850                  |
| **February**  | 2.3             | 1.4                               | 2.3                | 4.6               | 0.0            | 15.9                   | 0.24                | 2,850                  |
| **March**     | 2.6             | 1.1                               | 2.6                | 4.9               | 0.0            | 12.1                   | 0.24                | 2,850                  |
| **April**     | 2.9             | 0.5                               | 2.9                | 4.5               | 0.0            | 8.1                    | 0.24                | 2,850                  |
| **May**       | 4.8             | −0.2                              | 4.8                | 0.0               | 6.1            | 1.8                    | 0.15                | 1,497                  |
| **June**      | 10.0            | −0.8                              | 8.1                | 0.0               | 3.1            | 0.0                    | 0.27                | 2,850                  |
| **July**      | 21.9            | −1.4                              | 7.1                | 0.0               | 13.3           | 0.0                    | 0.23                | 2,850                  |
| **August**    | 27.4            | −1.2                              | 6.3                | 0.0               | 19.9           | 0.0                    | 0.20                | 2,850                  |
| **September** | 24.7            | −0.5                              | 6.2                | 0.0               | 13.0           | 4.9                    | 0.21                | 2,850                  |
| **Year**      | **131.8**       | **6.0**                           | **60.7**           | **21.7**          | **55.4**       |                        | **0.30 limit**      | **3,000 limit**        |

MGD means million gallons a day. Month-end pond figures do not count the 1 foot of water always left on the floor. Some rows differ by 0.1 from rounding.

(picture: Stacked bars of monthly water destinations and a line chart of pond storage)

Figure 3. The wet year in pictures. The small gap in July and August is evaporation.

Over the year about 82 million gallons reach the sewer and 55 reach the hay. The farm’s part is the summer peak and the fall surplus, which the sewer will no longer take. In a year of average rain 53 million gallons go on the hay and the pond peaks at 19.3.

#### 5. The hay ground

Hay is what makes the plan work. It uses water all summer and takes more than two and a half times the nitrogen of grass seed. At full yield the process water and the added well water together bring about 234 pounds of nitrogen an acre, or 72 percent of the limit.

- **It still needs well water.** In an average year the hay wants 22 inches of irrigation, and process water supplies about 10. Wells W-1 and W-2 can supply the rest. Their water rights must be checked for the new acres, Field 6 above all, since it is not irrigated now.

- **It must be sown in September 2028.** A new stand yields only 55 percent in its first full year, when its nitrogen limit is about 34,900 pounds against 42,700 arriving. Sown after the 2028 seed harvest, it reaches full yield in 2030, the first irrigation season.

- **Income changes.** About 195 irrigated acres and the pond site leave seed production. The file has no income figures for seed or hay, so this is not in the report.

##### Sodium and the new peeler

Caustic peeling puts sodium in the water, and sodium makes silty clay loam seal over and take water slowly. The usual measure is the sodium adsorption ratio (SAR), and irrigation guidance calls for care from 6 to 12 and more above 12. A caustic peeler on the root line would add 660 pounds of sodium a day. Averaged over the water sent to the farm, SAR would be 12.2 with it and 10.0 with the steam model. October water going to the pond would be 18 against 11. The peeler is not yet ordered, so this costs least to settle now. Its price difference belongs to the root line budget and is not in the file.

Even with steam the level calls for care. The plan includes yearly soil tests and about 60 tons of gypsum a year over the whole hay ground.

#### 6. The pond

The only site explored that can be used is the 900 by 600 feet on the north end of Field 7. Groundwater decides its shape. Rust and gray mottling in the test pits shows that water rises to about 5 feet below ground in wet seasons. DEQ wants 2 feet between that level and the liner, so the floor can be only 3 feet deep. The rest of the depth has to be bank.

(picture: Cross-section of pond bank with groundwater, liner, storm and freeboard levels)

Figure 4. Section through the pond bank. Heights are stretched about four times.

The wet year needs 22.2 million gallons and a sewer hold 1.1 more, 23.4 in all, against 23.7 available. The 25-year storm of 4.6 inches and 2 feet of freeboard are on top of that. As a check, the plan was run through the weather of the last 30 years. The pond never passed 22.7 million gallons. Had a full hold come at that very peak, the water would have used about half an inch of the storm space.

- **The fit is tight.** If the plant sent out 5 percent more water than planned, the wet year would need 26.1 million gallons and would not fit. This pond serves the 2028 plan and no growth beyond it.

- **Groundwater is the largest unknown.** The gauge at the site read 6.4 feet on January 5 and was still rising. Table 5 shows what higher water would do. Readings run through May 2026, so the answer comes before major money is spent.

- **Bank height.** At 9 feet above the lowest ground it stays under the 10 feet at which State dam review is understood to begin.

- **Neighboring tile.** The Field 4 tile lines end about 70 feet north of the pond. Their outlet at the slough should be sampled, and the near ends plugged if design shows a need.

- **Odor.** The nearest occupied house is 740 feet away. Screening, aeration through fall and winter, and a low pond in summer are the controls.

Table 5. If spring groundwater is higher than 5 feet below ground

| **Highest groundwater** | **Bank height needed** | **Working room**       | **Project cost** |
|-------------------------|------------------------|------------------------|------------------|
| **5.0 ft below ground** | 8.75 ft                | 23.7 million gallons   | \$14.9 million   |
| **4.5 ft below ground** | 9.25 ft                | 23.5 million gallons   | \$15.2 million   |
| **4.0 ft below ground** | 9.7 ft                 | 23.1 million gallons\* | \$15.5 million   |

\* Slightly under the 23.4 needed. At 4 feet the bank is at the State review height and cannot simply go higher.

#### 7. Cost

Table 6. Capital cost, fourth-quarter 2025 prices, \$ million

| **Part**                                 | **Amount** | **Main items**                                                                              |
|------------------------------------------|------------|---------------------------------------------------------------------------------------------|
| **Main and plant pumps**                 | 4.20       | 17,950 ft of main at \$148 a foot; pump station; two bores                                  |
| **Pond**                                 | 3.21       | 10.5 acres of double liner; 38,900 cubic yards of bank, of which 13,300 hauled in; aerators |
| **Irrigation, hay, monitoring**          | 1.43       | Pump station; 195 acres of equipment and seeding; six wells and four quarters of samples    |
| **Cooling water removal**                | 0.30       | Contractor figure of \$285,000 plus an allowance for chlorine removal                       |
| **Mobilization, bonds, insurance**       | 0.55       | 6 percent                                                                                   |
| **Contingency**                          | 2.91       | 30 percent, finance policy                                                                  |
| **Engineering, permits, administration** | 2.27       | 18 percent                                                                                  |
| **Total**                                | **14.86**  | **Ceiling 15.00**                                                                           |

Parts may not add exactly because of rounding. Two small items were not in the price list and are allowances made for this study: \$100,000 for the two-way main fittings and well tie-in, and \$20,000 for chlorine removal.

The ceiling was set in current dollars and is met in current dollars. The cash needed will be more, because most of the work falls in 2029. If prices rise 3.5 percent a year, the bills would total about \$16.6 million.

If the estimate grows, two savings should be tested before the ceiling is raised. Bank fill dug elsewhere on cooperative ground could save up to about \$0.4 million if suitable soil is found. Existing hose reels on Fields 5, 7 and 8 may serve part of the hay.

Running cost would be roughly \$300,000 a year for labor, power, sampling, upkeep and sludge removal. The rates behind it are assumed. Sewer charges continue, on about half of today’s volume.

#### 8. Other arrangements considered

Table 7. Options at 2028 production

| **Option**                                       | **Result**                                                                                         | **Verdict**                              |
|--------------------------------------------------|----------------------------------------------------------------------------------------------------|------------------------------------------|
| Send everything to the farm, close the sewer     | Nitrogen is about 50 percent over the limit; 54 million gallons of storage needed the first winter | Cannot be operated                       |
| Use the sewer only                               | Over the new limits June through November, up to about four times the BOD5 limit                   | Only with a production cut               |
| Keep the sewer, build the pond, no winter return | Needs 31.0 million gallons. Bank of nearly 13 feet, State dam review, about \$16.6 million         | Over the ceiling                         |
| Recommended plan with cooling water left in      | Needs 34.2 million gallons                                                                         | Does not fit; also barred by sewer rules |
| **Recommended plan**                             | Needs 23.4 of 23.7 million gallons; \$14.9 million                                                 | Works                                    |

#### 9. Schedule

July 1, 2028 cannot be met, even if everything goes well. DEQ needs four quarters of groundwater samples from new wells before it accepts an application. It then takes 14 to 18 months, and construction of the pond or irrigation system may not start before the permit is issued. The first possible permit date is early July 2028. Earthwork is practical only from mid May to mid October.

(picture: Bar chart of the schedule from 2026 to 2030)

Figure 5. Planned schedule

Table 8. Dates for the Authority’s extension request

| **Step**                               | **Planned date**                       |
|----------------------------------------|----------------------------------------|
| Monitoring wells in                    | April 2026                             |
| Extension request sent                 | May 29, 2026 (last date June 30, 2026) |
| DEQ application complete               | May 2027                               |
| Cooling water out of the process sewer | September 30, 2027                     |
| DEQ permit                             | July to November 2028                  |
| Hay sown                               | September 1 to 21, 2028                |
| Main and pump stations start           | January 2029                           |
| Pond construction                      | May 15 to October 15, 2029             |
| **Pond in service**                    | **November 1, 2029**                   |
| **Irrigation in service**              | **May 1, 2030**                        |
| Longest extension ends                 | June 30, 2030                          |

The plan has about four months of slack. If the permit comes later than about March 1, 2029, the pond misses its only dry season and slips to October 2030, past the last date the Authority can allow. The wells therefore need to go in this spring.

**From July 2028 until the system runs, the plant depends on the extension.** The request should ask for two things:

- Today’s limits as interim limits, through June 30, 2030. The planned 2028 loads stay within them, with a highest month of 0.89 million gallons a day and 12,300 pounds of BOD5.

- Relief from the five-day wet-weather holds until the pond is ready. Without it, a hold in the winter of 2028-29 would stop the plant, because there would be nowhere to put the water.

#### 10. Approvals needed

Table 9. Agencies and approvals

| **Agency**                                | **What is needed**                                                                                                 |
|-------------------------------------------|--------------------------------------------------------------------------------------------------------------------|
| **Upper Willamette Wastewater Authority** | Extension with interim limits; permit renewal; written acceptance that stored water returns through MH-4 in winter |
| **DEQ, land application**                 | Individual state permit. Covers rates, storage, groundwater and odor.                                              |
| **DEQ and the City, cooling water\***     | Permit and storm main approval for the cooling water. It is warm and carries 0.3 mg/L of chlorine.                 |
| **Lane County\***                         | Land use sign-off for DEQ; flood zone permit if any work falls inside it                                           |
| **Water Resources Department\***          | Well rights that cover the hay fields; confirmation that the bank is below dam review height                       |
| **State Lands and Army Corps\***          | Nothing if all work stays off Fields 1 and 2, as planned; a wetland check along the main                           |
| **Others\***                              | Road or rail permits for the two bores; state construction stormwater permit                                       |

\* From general knowledge of Oregon practice, not from the file. DEQ told the cooperative to find these out for itself, and confirming these is part of the first stage.

#### 11. Main risks

Table 10. Risks and responses

| **Risk**                                  | **Response**                                                                                                                                                                                                                                                                                |
|-------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Spring groundwater higher than 5 feet** | Read the gauge through May. Report the result and a new cost to the board in June, before the Authority’s deadline.                                                                                                                                                                         |
| **Cost passes \$15.0 million**            | No construction contract without a new board decision. Test the savings in section 7 during preliminary design.                                                                                                                                                                             |
| **Permit late or refused**                | Wells this spring; application by May 2027. The extension cannot go past June 30, 2030, so a missed season could force a production cut.                                                                                                                                                    |
| **Nitrate already in the wells**          | All three wells have risen since 2012. House well W-3 is at 8.6 mg/L against the drinking water limit of 10, and on its trend reaches it about 2033. Disconnect it before anyone moves in. DEQ will look closely at nitrogen, and may treat the area as one with known groundwater nitrate. |
| **Plant sends more than planned**         | The pond has no room for it. Meter the split daily, and review storage before adding production.                                                                                                                                                                                            |
| **Sludge and pond level**                 | Test and remove sludge every few years. Aerators and liner must be designed for low water.                                                                                                                                                                                                  |

#### 12. What the board is asked to authorize

Table 11. Three decisions, with the board in control at each, \$ million

| **Decision**        | **When**                                          | **Amount** | **What it pays for**                                                                                                            |
|---------------------|---------------------------------------------------|------------|---------------------------------------------------------------------------------------------------------------------------------|
| **1. First stage**  | February 19, 2026                                 | 1.22       | Wells and four quarters of samples, cooling water removal, soil borings, preliminary design, extension request, DEQ application |
| **2. Final design** | Spring 2027                                       | 0.94       | Final design, bid documents, hay seeding                                                                                        |
| **3. Construction** | When DEQ issues the permit, July to November 2028 | 12.71      | Main, pumps, pond, irrigation                                                                                                   |
| **Total**           |                                                   | **14.86**  |                                                                                                                                 |

Amounts are rounded. If the board stopped after the first stage, it would have spent up to \$1.22 million. Part of that, the cooling water work, is needed whatever is decided, because sewer rules already require it.

Motions for February 19:

1\. Adopt the arrangement in this report as the basis for the project, with capital not to exceed \$15.0 million in current dollars, and keep permit IU-0218 and the sewer connection.

2\. Authorize up to \$1.22 million for the first stage.

3\. Direct management to send the Authority a compliance schedule request by May 29, 2026, with the facilities in Table 3 and the dates in Table 8.

4\. Direct management to order the steam peeler for the root vegetable line, and to report its added cost before the August 2026 order.

5\. Direct management to sign no seed contract on Fields 3, 5, 6, 7 or 8 beyond the 2028 harvest.

#### 13. Main assumptions

These are judgments made for this study. Each is an input in the workbook and can be changed.

- Existing lines stay at their 2023-2025 average, as the production plan states. Days with no flow reading were left out, not counted as zero.

- The plant uses 95 percent of each sewer limit. No credit is taken for waste the aerators remove.

- One full five-day sewer hold falls when the pond is at its highest.

- No nitrogen is lost beyond the 15 percent DEQ accepts.

- The Field 5 shop yard is 2 acres. The slough is 40 feet wide and the ditch 16, because the drawing shows centerlines only.

- Evaporation from the pond equals the farm station’s reference figure.

- Pond soils behave as in the three Site B test pits. A full soil investigation is part of the first stage.

- The steam peeler adds no sodium beyond that in city water.

Preparer’s name, Oregon registration and seal to be added before issue: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
