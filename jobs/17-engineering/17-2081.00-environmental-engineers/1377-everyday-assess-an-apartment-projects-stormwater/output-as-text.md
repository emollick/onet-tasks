# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## 26-017\_Hydrology\_WQ\_Calcs.xlsx

[Open the file](output/26-017_Hydrology_WQ_Calcs.xlsx) · Excel workbook, 68 KB

**Sheet: Summary**

| Thibodeaux Hudson Civil Engineers, Inc. |   |   |   |   |   |
|---|---|---|---|---|---|
| Job 26-017  Carrow Street Apartments  \|  Summary of results |   |   |   |   |   |
| June 10, 2026. Goes with the technical memo of the same date. Entitlement level. |   |   |   |   |   |
| 1. Answer |   |   |   |   |   |
| IG-1 must be 40 x 65 ft, not the 40 x 50 ft drawn on R2. At that size the 50-year flow to CB-E is 3.06 cfs, no more than today, and flow to Carrow drops 90%. The planters work as drawn. |   |   |   |   |   |
| 2. Peak flow, cfs |   |   |   |   |   |
| Discharge point | Storm | Existing | Proposed, no detention | Proposed, with IG-1 | Change |
| Carrow Street gutter | 10-year | 2.7649 | 0.3206 | 0.3206 | -0.884 |
| Carrow Street gutter | 50-year | 4.4918 | 0.4707 | 0.4707 | -0.8952 |
| Estelle Avenue, CB-E | 10-year | 1.636 | 4.4714 | 3.0623 | 0.8719 |
| Estelle Avenue, CB-E | 50-year | 3.0623 | 7.1843 | 3.0623 | 0 |
| Site total | 10-year | 4.4008 | 4.7921 | 3.383 | -0.2313 |
| Site total | 50-year | 7.5542 | 7.655 | 3.533 | -0.5323 |
| 3. Gallery IG-1 |   |   |   |   |   |
| Item | R2 | This study | Required | Unit |   |
| Length | 50 | 65 | 61.973 | ft |   |
| Footprint | 2000 | 2600 | 2030.53 | sf |   |
| Storage | 8000 | 10400 | 9915.68 | cf |   |
| Drawdown of VLID | 48.7327 | 37.4867 | 48 | hr |   |
| 4. Annual load to Ballona Creek, lb/yr |   |   |   |   |   |
| Pollutant | Existing | Proposed, no BMPs | Proposed, with BMPs | Change |   |
| TSS | 827.771 | 264.513 | 55.4011 | -0.9331 |   |
| Total P | 1.3523 | 1.528 | 0.3503 | -0.7409 |   |
| Nitrate-N | 3.4292 | 9.5476 | 1.9916 | -0.4192 |   |
| TKN | 9.9865 | 12.0302 | 2.7909 | -0.7205 |   |
| Total Cu | 0.108 | 0.0828 | 0.0189 | -0.8249 |   |
| Total Pb | 0.0509 | 0.031 | 0.0069 | -0.8648 |   |
| Total Zn | 1.7984 | 0.835 | 0.1803 | -0.8998 |   |
| Runoff, cf/yr | 60613.2 | 103657 | 23718.1 | -0.6087 |   |
| 5. Checks |   |   |   |   |   |
| Check | Result | Where |   |   |   |
| Existing and proposed areas match | OK | Surfaces |   |   |   |
| Tc trials settled | OK | Tc trials |   |   |   |
| Carrow flow does not go up, 10-year and 50-year | OK | Peak flow |   |   |   |
| 50-year flow to CB-E within both City limits | OK | Detention |   |   |   |
| IG-1 storage and footprint | OK | BMP sizing |   |   |   |
| IG-1 drawdown within 48 hours | OK | BMP sizing |   |   |   |
| IG-1 depth, groundwater clearance and fit | OK | BMP sizing |   |   |   |
| Planter footprint | OK | BMP sizing |   |   |   |
| All seven loads at or below existing, with BMPs | OK | Loads |   |   |   |
| 6. How to read this workbook |   |   |   |   |   |
| Order of calculation: Criteria, Surfaces, Peak flow (with Tc trials), Detention, BMP sizing, Loads. |   |   |   |   |   |
| Blue on cream = typed input with its source. Black = formula. Light blue = result used in the memo. |   |   |   |   |   |
| Short names in formulas (P\_50yr, K\_design, QSPARE) are the cells on Criteria. Formulas &gt; Name Manager lists them. |   |   |   |   |   |
| Method is HC-03 Rev. 7. It simplifies the LA County Hydrology Manual and the City LID handbook for sites under 5 acres. |   |   |   |   |   |
| Checked by: |   | Date: |   |   |   |

**Sheet: Criteria**

| Thibodeaux Hudson Civil Engineers, Inc. |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-017  Carrow Street Apartments  \|  Criteria and inputs |   |   |   |   |   |   |   |   |   |   |   |   |
| Every number typed in by hand is on this sheet, on Surfaces, or in the flow path columns of Peak flow. Those cells are blue on cream. Everything else is a formula. HC-03 is the Thibodeaux Hudson criteria sheet, Rev. 7, January 2026. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Rainfall |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Source |   |   |   |   |   |   |   |   |   |
| 50-year, 24-hour depth | 5.7 | in | HC-03 sec. 1, County 50-year isohyet |   |   |   |   |   |   |   |   |   |
| 10-year multiplier on the 50-year depth | 0.714 |   | HC-03 sec. 1, Hydrology Manual |   |   |   |   |   |   |   |   |   |
| 10-year, 24-hour depth | 4.0698 | in | Calculated |   |   |   |   |   |   |   |   |   |
| 85th percentile, 24-hour depth | 1.02 | in | HC-03 sec. 1, County 85th percentile isohyet |   |   |   |   |   |   |   |   |   |
| Minimum LID design depth | 0.75 | in | HC-03 sec. 5 |   |   |   |   |   |   |   |   |   |
| LID design depth D (the greater of the two) | 1.02 | in | HC-03 sec. 5 |   |   |   |   |   |   |   |   |   |
| Average annual rainfall | 14.9 | in | HC-03 sec. 1, County gauge record |   |   |   |   |   |   |   |   |   |
| 2. Estelle Avenue storm drain (J. Guerrero, City of Los Angeles, email 06/03/2026) |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Source |   |   |   |   |   |   |   |   |   |
| Full capacity, 24 in RCP at 0.0060 | 17.5 | cfs | City as-builts, 1958 |   |   |   |   |   |   |   |   |   |
| 50-year flow in this reach without the parcel | 13.9 | cfs | City tributary study |   |   |   |   |   |   |   |   |   |
| Spare capacity | 3.6 | cfs | Calculated, matches the City email (3.6) |   |   |   |   |   |   |   |   |   |
| Check: Manning full flow, n = 0.013 | 17.5232 | cfs | Our check of the City figure |   |   |   |   |   |   |   |   |   |
| 3. Infiltration (Tarrant Mesa TM-2611-04, 05/21/2026) |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Source |   |   |   |   |   |   |   |   |   |
| Measured rate, IT-2 (lower of the two gallery tests) | 2.7 | in/hr | Letter, rec. 2. IT-3 is 3.3. IT-1 is outside the gallery soils |   |   |   |   |   |   |   |   |   |
| Total reduction factor (2.0 x 1.5) | 3 |   | Letter, rec. 3 |   |   |   |   |   |   |   |   |   |
| Design rate, K design | 0.9 | in/hr | HC-03 sec. 5 |   |   |   |   |   |   |   |   |   |
| Historic high groundwater, depth below grade | 25 | ft | Letter |   |   |   |   |   |   |   |   |   |
| Minimum bottom depth below existing grade | 8 | ft | Letter, rec. 1 |   |   |   |   |   |   |   |   |   |
| Lowest existing grade near the gallery | 109.9 | ft | Takeoff R2, Estelle gate, downstream end of E-2 path |   |   |   |   |   |   |   |   |   |
| 4. BMPs as drawn on DX-2 (takeoff R2) |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Source |   |   |   |   |   |   |   |   |   |
| IG-1 width | 40 | ft | Takeoff R2, fixed |   |   |   |   |   |   |   |   |   |
| IG-1 length, R2 placeholder | 50 | ft | Takeoff R2 |   |   |   |   |   |   |   |   |   |
| IG-1 length step | 5 | ft | R. Burns |   |   |   |   |   |   |   |   |   |
| IG-1 longest length that fits | 200 | ft | Takeoff R2, approximate |   |   |   |   |   |   |   |   |   |
| IG-1 effective storage depth | 4 | ft | Takeoff R2. Volume = footprint x 4.0 |   |   |   |   |   |   |   |   |   |
| IG-1 bottom elevation | 101 | ft | Takeoff R2, NAVD88 |   |   |   |   |   |   |   |   |   |
| Finished grade over IG-1 | 110.5 | ft | Takeoff R2, average |   |   |   |   |   |   |   |   |   |
| Planter size, length, BP-1 and BP-2 each | 28 | ft | Takeoff R2, inside walls |   |   |   |   |   |   |   |   |   |
| Planter size, width, BP-1 and BP-2 each | 5 | ft | Takeoff R2, inside walls |   |   |   |   |   |   |   |   |   |
| Number of planters | 2 |   | DX-2 |   |   |   |   |   |   |   |   |   |
| Planter ponding depth dp | 12 | in | Takeoff R2 |   |   |   |   |   |   |   |   |   |
| 5. HC-03 sizing constants |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Source |   |   |   |   |   |   |   |   |   |
| Drawdown limit | 48 | hr | HC-03 sec. 5 |   |   |   |   |   |   |   |   |   |
| Minimum clearance, bottom to historic high groundwater | 10 | ft | HC-03 sec. 5 |   |   |   |   |   |   |   |   |   |
| Biofiltration volume multiplier | 1.5 |   | HC-03 sec. 5 |   |   |   |   |   |   |   |   |   |
| Media rate Km | 2.5 | in/hr | HC-03 sec. 5 (5 in/hr with a factor of 2) |   |   |   |   |   |   |   |   |   |
| Filling time Tf | 3 | hr | HC-03 sec. 5 |   |   |   |   |   |   |   |   |   |
| 6. HC-03 Table 1. Undeveloped runoff coefficient Cu, Soil 013 |   |   |   |   |   |   |   |   |   |   |   |   |
| Intensity I, in/hr | 0 | 0.25 | 0.5 | 0.75 | 1 | 1.5 | 2 | 2.5 | 3 | 3.5 | 4 | 5 |
| Cu | 0.1 | 0.1 | 0.24 | 0.38 | 0.48 | 0.6 | 0.67 | 0.72 | 0.76 | 0.79 | 0.81 | 0.84 |
| 7. HC-03 Table 2. Impervious fraction |   |   |   |   |   |   |   |   |   |   |   |   |
| Surface type | Fraction |   |   |   |   |   |   |   |   |   |   |   |
| Roof | 1 |   |   |   |   |   |   |   |   |   |   |   |
| AC or PCC pavement | 1 |   |   |   |   |   |   |   |   |   |   |   |
| Compacted gravel / base | 0.5 |   |   |   |   |   |   |   |   |   |   |   |
| Permeable pavers | 0.1 |   |   |   |   |   |   |   |   |   |   |   |
| Landscape / bare soil | 0 |   |   |   |   |   |   |   |   |   |   |   |
| 8. HC-03 Table 3. Event mean concentrations |   |   |   |   |   |   |   |   |   |   |   |   |
| Land use | TSS | Total P | Nitrate-N | TKN | Total Cu | Total Pb | Total Zn |   |   |   |   |   |
| Units | mg/L | mg/L | mg/L | mg/L | µg/L | µg/L | µg/L |   |   |   |   |   |
| Multiplier to mg/L | 1 | 1 | 1 | 1 | 0.001 | 0.001 | 0.001 |   |   |   |   |   |

… (13 more rows in the original file)

**Sheet: Surfaces**

| Thibodeaux Hudson Civil Engineers, Inc. |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Job 26-017  Carrow Street Apartments  \|  Surface areas and impervious fraction |   |   |   |   |   |   |   |
| Areas are from R. Burns, takeoff R2, 06/05/2026. Effective impervious area (EIA) = area x HC-03 Table 2 fraction. IMP = EIA / area. The same IMP is used for peak flow, LID volume and annual loads (HC-03 sec. 3). |   |   |   |   |   |   |   |
| Existing |   |   |   |   |   |   |   |
| DA | Use | Surface | Surface type | Area, sf | Fraction | EIA, sf | Remarks |
| E-1 | Contractor yard (active) | Shop building | Roof | 4900 | 1 | 4900 |   |
| E-1 | Contractor yard (active) | Office | Roof | 2500 | 1 | 2500 |   |
| E-1 | Contractor yard (active) | Storage canopy | Roof | 3500 | 1 | 3500 | Metal roof, no gutters |
| E-1 | Contractor yard (active) | AC yard / truck court | AC or PCC pavement | 20400 | 1 | 20400 |   |
| E-1 | Contractor yard (active) | Frontage planting | Landscape / bare soil | 2000 | 0 | 0 |   |
| E-1 | Contractor yard (active) | Gravel laydown | Compacted gravel / base | 35700 | 0.5 | 17850 | Crushed misc. base, 4 to 6 in, packed by truck traffic |
| E-1 | Subtotal |   | Light industrial | 69000 | 0.7123 | 49150 | IMP is in the Fraction column. Land use is for the EMCs. |
| E-2 | Vacant, unpaved | Old slab (bldg demo 2009) | AC or PCC pavement | 3000 | 1 | 3000 | Broken up at edges, shot as a block |
| E-2 | Vacant, unpaved | AC apron at Estelle gate | AC or PCC pavement | 1200 | 1 | 1200 |   |
| E-2 | Vacant, unpaved | Bare soil / weeds | Landscape / bare soil | 51300 | 0 | 0 |   |
| E-2 | Subtotal |   | Vacant / open space | 55500 | 0.0757 | 4200 | IMP is in the Fraction column. Land use is for the EMCs. |
| Site | Total |   |   | 124500 | 0.4285 | 53350 |   |
| Proposed |   |   |   |   |   |   |   |
| DA | Use | Surface | Surface type | Area, sf | Fraction | EIA, sf | Remarks |
| P-1 | Residential, Bldg A + north parking | Building A | Roof | 31050 | 1 | 31050 |   |
| P-1 | Residential, Bldg A + north parking | North parking lot | AC or PCC pavement | 14768 | 1 | 14768 | Gallery IG-1 is under this |
| P-1 | Residential, Bldg A + north parking | Bldg A rear patio | AC or PCC pavement | 2760 | 1 | 2760 |   |
| P-1 | Residential, Bldg A + north parking | Fire access lane | Permeable pavers | 3900 | 0.1 | 390 | Pavers on open graded base, LAFD Type I-A load section |
| P-1 | Residential, Bldg A + north parking | Landscape | Landscape / bare soil | 12022 | 0 | 0 |   |
| P-1 | Subtotal |   | Multi-family residential | 64500 | 0.7592 | 48968 | IMP is in the Fraction column. Land use is for the EMCs. |
| P-2 | Residential + retail, Bldg B + east aisle | Building B | Roof | 27600 | 1 | 27600 | Retail is on the Carrow side of the ground floor |
| P-2 | Residential + retail, Bldg B + east aisle | East aisle + stalls | AC or PCC pavement | 8448 | 1 | 8448 |   |
| P-2 | Residential + retail, Bldg B + east aisle | Courtyard | AC or PCC pavement | 7820 | 1 | 7820 | At grade, not over structure |
| P-2 | Residential + retail, Bldg B + east aisle | Landscape | Landscape / bare soil | 8932 | 0 | 0 |   |
| P-2 | Subtotal |   | Multi-family residential | 52800 | 0.8308 | 43868 | IMP is in the Fraction column. Land use is for the EMCs. |
| P-3 | Carrow St frontage | Driveway | AC or PCC pavement | 672 | 1 | 672 |   |
| P-3 | Carrow St frontage | Entry plaza | AC or PCC pavement | 1920 | 1 | 1920 |   |
| P-3 | Carrow St frontage | Retail walk | AC or PCC pavement | 720 | 1 | 720 |   |
| P-3 | Carrow St frontage | Landscape incl. planters BP-1, BP-2 | Landscape / bare soil | 3888 | 0 | 0 | Planter footprints are inside this number |
| P-3 | Subtotal |   | Commercial | 7200 | 0.46 | 3312 | IMP is in the Fraction column. Land use is for the EMCs. |
| Site | Total |   |   | 124500 | 0.7723 | 96148 |   |
| Gallery IG-1 tributary area (P-1 + P-2) |   |   |   |   |   |   |   |
| P-1+P-2 |   |   |   | 117300 | 0.7914 | 92836 |   |
| Check: existing total = proposed total |   |   |   | OK |   |   |   |

**Sheet: Peak flow**

| Thibodeaux Hudson Civil Engineers, Inc. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-017  Carrow Street Apartments  \|  Peak flow, Modified Rational Method (HC-03 sec. 2) |   |   |   |   |   |   |   |   |   |   |   |   |   |
| I = (P24/24) x (1440/t)^0.47.   Cd = 0.9 x IMP + (1 - IMP) x Cu, Cu from Table 1 at I, straight line.<br>Tc = 10^-0.507 x (Cd x I)^-0.519 x L^0.483 x S^-0.135, held between 5 and 30 min and carried to 0.1 min.   Q = Cd x I x A.   The trials for Tc are on the next sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DA | Condition | Storm | A, ac | IMP | L, ft | Upstream elev., ft | Down- stream elev., ft | S, ft/ft | Tc, min | I, in/hr | Cu | Cd | Q, cfs |
| E-1 | Existing | 50-year | 1.584 | 0.7123 | 316 | 112.6 | 109.2 | 0.0108 | 5.4 | 3.28 | 0.7768 | 0.8646 | 4.4918 |
| E-2 | Existing | 50-year | 1.2741 | 0.0757 | 331 | 113.1 | 109.9 | 0.0097 | 6.1 | 3.0973 | 0.7658 | 0.776 | 3.0623 |
| P-1 | Proposed | 50-year | 1.4807 | 0.7592 | 395 | 114 | 110 | 0.0101 | 6.3 | 3.0507 | 0.763 | 0.867 | 3.9166 |
| P-2 | Proposed | 50-year | 1.2121 | 0.8308 | 340 | 111.9 | 109.9 | 0.0059 | 6.2 | 3.0738 | 0.7644 | 0.8771 | 3.2677 |
| P-3 | Proposed | 50-year | 0.1653 | 0.46 | 95 | 110.3 | 109.2 | 0.0116 | 5 | 3.4008 | 0.784 | 0.8374 | 0.4707 |
| E-1 | Existing | 10-year | 1.584 | 0.7123 | 316 | 112.6 | 109.2 | 0.0108 | 6.9 | 2.0871 | 0.6787 | 0.8363 | 2.7649 |
| E-2 | Existing | 10-year | 1.2741 | 0.0757 | 331 | 113.1 | 109.9 | 0.0097 | 8.4 | 1.9027 | 0.6564 | 0.6748 | 1.636 |
| P-1 | Proposed | 10-year | 1.4807 | 0.7592 | 395 | 114 | 110 | 0.0101 | 8 | 1.9469 | 0.6626 | 0.8428 | 2.4297 |
| P-2 | Proposed | 10-year | 1.2121 | 0.8308 | 340 | 111.9 | 109.9 | 0.0059 | 7.9 | 1.9584 | 0.6642 | 0.8601 | 2.0418 |
| P-3 | Proposed | 10-year | 0.1653 | 0.46 | 95 | 110.3 | 109.2 | 0.0116 | 5 | 2.4282 | 0.7128 | 0.7989 | 0.3206 |
| Peak flow by discharge point, cfs |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Discharge point |   |   | Storm |   | Existing |   | Proposed, no detention |   | Proposed, with IG-1 |   |   | Change, with IG-1 |   |
| Carrow Street gutter |   |   | 10-year |   | 2.7649 |   | 0.3206 |   | 0.3206 |   |   | -0.884 |   |
| Carrow Street gutter |   |   | 50-year |   | 4.4918 |   | 0.4707 |   | 0.4707 |   |   | -0.8952 |   |
| Estelle Avenue, CB-E |   |   | 10-year |   | 1.636 |   | 4.4714 |   | 3.0623 |   |   | 0.8719 |   |
| Estelle Avenue, CB-E |   |   | 50-year |   | 3.0623 |   | 7.1843 |   | 3.0623 |   |   | 0 |   |
| Site total |   |   | 10-year |   | 4.4008 |   | 4.7921 |   | 3.383 |   |   | -0.2313 |   |
| Site total |   |   | 50-year |   | 7.5542 |   | 7.655 |   | 3.533 |   |   | -0.5323 |   |
| Peaks at a shared discharge point are added straight across, no lagging (HC-03 sec. 2). The planters get no peak credit. With IG-1, flow to CB-E is limited to the allowable release. The outlet is sized for the 50-year storm, so the 10-year release is shown as an upper limit: the 10-year water level … |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Tc trials**

| Thibodeaux Hudson Civil Engineers, Inc. |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Job 26-017  Carrow Street Apartments  \|  Time of concentration trials |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Each drainage area and storm starts at t = 10 min. The Tc from one trial is the t for the next, for 12 trials. The last value, rounded to 0.1 min, goes back to Peak flow. "Table row" is the Table 1 point just below I. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| DA | Storm | Trial | P24, in | IMP | L, ft | S, ft/ft | t tried, min | I, in/hr | Table row | Cu | Cd | Tc, min | Tc - t, min |
| E-1 | 50-year | 1 | 5.7 | 0.7123 | 316 | 0.0108 | 10 | 2.4552 | 7 | 0.7155 | 0.8469 | 6.3248 | -3.6752 |
| E-1 | 50-year | 2 | 5.7 | 0.7123 | 316 | 0.0108 | 6.3248 | 3.0451 | 9 | 0.7627 | 0.8605 | 5.6096 | -0.7152 |
| E-1 | 50-year | 3 | 5.7 | 0.7123 | 316 | 0.0108 | 5.6096 | 3.2218 | 9 | 0.7733 | 0.8636 | 5.4378 | -0.1718 |
| E-1 | 50-year | 4 | 5.7 | 0.7123 | 316 | 0.0108 | 5.4378 | 3.2692 | 9 | 0.7762 | 0.8644 | 5.394 | -0.0438 |
| E-1 | 50-year | 5 | 5.7 | 0.7123 | 316 | 0.0108 | 5.394 | 3.2817 | 9 | 0.7769 | 0.8646 | 5.3827 | -0.0113 |
| E-1 | 50-year | 6 | 5.7 | 0.7123 | 316 | 0.0108 | 5.3827 | 3.2849 | 9 | 0.7771 | 0.8646 | 5.3798 | -0.0029 |
| E-1 | 50-year | 7 | 5.7 | 0.7123 | 316 | 0.0108 | 5.3798 | 3.2858 | 9 | 0.7771 | 0.8647 | 5.379 | -0.0008 |
| E-1 | 50-year | 8 | 5.7 | 0.7123 | 316 | 0.0108 | 5.379 | 3.286 | 9 | 0.7772 | 0.8647 | 5.3788 | -0.0002 |
| E-1 | 50-year | 9 | 5.7 | 0.7123 | 316 | 0.0108 | 5.3788 | 3.286 | 9 | 0.7772 | 0.8647 | 5.3787 | -0.0001 |
| E-1 | 50-year | 10 | 5.7 | 0.7123 | 316 | 0.0108 | 5.3787 | 3.286 | 9 | 0.7772 | 0.8647 | 5.3787 | -0 |
| E-1 | 50-year | 11 | 5.7 | 0.7123 | 316 | 0.0108 | 5.3787 | 3.2861 | 9 | 0.7772 | 0.8647 | 5.3787 | -0 |
| E-1 | 50-year | 12 | 5.7 | 0.7123 | 316 | 0.0108 | 5.3787 | 3.2861 | 9 | 0.7772 | 0.8647 | 5.3787 | -0 |
| E-2 | 50-year | 1 | 5.7 | 0.0757 | 331 | 0.0097 | 10 | 2.4552 | 7 | 0.7155 | 0.7295 | 7.0908 | -2.9092 |
| E-2 | 50-year | 2 | 5.7 | 0.0757 | 331 | 0.0097 | 7.0908 | 2.8858 | 8 | 0.7509 | 0.7622 | 6.3738 | -0.717 |
| E-2 | 50-year | 3 | 5.7 | 0.0757 | 331 | 0.0097 | 6.3738 | 3.0341 | 9 | 0.762 | 0.7725 | 6.167 | -0.2069 |
| E-2 | 50-year | 4 | 5.7 | 0.0757 | 331 | 0.0097 | 6.167 | 3.0815 | 9 | 0.7649 | 0.7751 | 6.1068 | -0.0602 |
| E-2 | 50-year | 5 | 5.7 | 0.0757 | 331 | 0.0097 | 6.1068 | 3.0957 | 9 | 0.7657 | 0.7759 | 6.089 | -0.0178 |
| E-2 | 50-year | 6 | 5.7 | 0.0757 | 331 | 0.0097 | 6.089 | 3.1 | 9 | 0.766 | 0.7761 | 6.0837 | -0.0053 |
| E-2 | 50-year | 7 | 5.7 | 0.0757 | 331 | 0.0097 | 6.0837 | 3.1012 | 9 | 0.7661 | 0.7762 | 6.0821 | -0.0016 |
| E-2 | 50-year | 8 | 5.7 | 0.0757 | 331 | 0.0097 | 6.0821 | 3.1016 | 9 | 0.7661 | 0.7762 | 6.0816 | -0.0005 |
| E-2 | 50-year | 9 | 5.7 | 0.0757 | 331 | 0.0097 | 6.0816 | 3.1017 | 9 | 0.7661 | 0.7762 | 6.0815 | -0.0001 |
| E-2 | 50-year | 10 | 5.7 | 0.0757 | 331 | 0.0097 | 6.0815 | 3.1018 | 9 | 0.7661 | 0.7762 | 6.0814 | -0 |
| E-2 | 50-year | 11 | 5.7 | 0.0757 | 331 | 0.0097 | 6.0814 | 3.1018 | 9 | 0.7661 | 0.7762 | 6.0814 | -0 |
| E-2 | 50-year | 12 | 5.7 | 0.0757 | 331 | 0.0097 | 6.0814 | 3.1018 | 9 | 0.7661 | 0.7762 | 6.0814 | -0 |
| P-1 | 50-year | 1 | 5.7 | 0.7592 | 395 | 0.0101 | 10 | 2.4552 | 7 | 0.7155 | 0.8556 | 7.0651 | -2.9349 |
| P-1 | 50-year | 2 | 5.7 | 0.7592 | 395 | 0.0101 | 7.0651 | 2.8907 | 8 | 0.7513 | 0.8642 | 6.4574 | -0.6077 |
| P-1 | 50-year | 3 | 5.7 | 0.7592 | 395 | 0.0101 | 6.4574 | 3.0156 | 9 | 0.7609 | 0.8665 | 6.3084 | -0.1489 |
| P-1 | 50-year | 4 | 5.7 | 0.7592 | 395 | 0.0101 | 6.3084 | 3.0488 | 9 | 0.7629 | 0.867 | 6.2708 | -0.0376 |
| P-1 | 50-year | 5 | 5.7 | 0.7592 | 395 | 0.0101 | 6.2708 | 3.0574 | 9 | 0.7634 | 0.8671 | 6.2612 | -0.0096 |
| P-1 | 50-year | 6 | 5.7 | 0.7592 | 395 | 0.0101 | 6.2612 | 3.0596 | 9 | 0.7636 | 0.8671 | 6.2588 | -0.0025 |
| P-1 | 50-year | 7 | 5.7 | 0.7592 | 395 | 0.0101 | 6.2588 | 3.0602 | 9 | 0.7636 | 0.8672 | 6.2581 | -0.0006 |
| P-1 | 50-year | 8 | 5.7 | 0.7592 | 395 | 0.0101 | 6.2581 | 3.0603 | 9 | 0.7636 | 0.8672 | 6.258 | -0.0002 |
| P-1 | 50-year | 9 | 5.7 | 0.7592 | 395 | 0.0101 | 6.258 | 3.0603 | 9 | 0.7636 | 0.8672 | 6.2579 | -0 |
| P-1 | 50-year | 10 | 5.7 | 0.7592 | 395 | 0.0101 | 6.2579 | 3.0604 | 9 | 0.7636 | 0.8672 | 6.2579 | -0 |
| P-1 | 50-year | 11 | 5.7 | 0.7592 | 395 | 0.0101 | 6.2579 | 3.0604 | 9 | 0.7636 | 0.8672 | 6.2579 | -0 |
| P-1 | 50-year | 12 | 5.7 | 0.7592 | 395 | 0.0101 | 6.2579 | 3.0604 | 9 | 0.7636 | 0.8672 | 6.2579 | -0 |
| P-2 | 50-year | 1 | 5.7 | 0.8308 | 340 | 0.0059 | 10 | 2.4552 | 7 | 0.7155 | 0.8688 | 7.0155 | -2.9845 |
| P-2 | 50-year | 2 | 5.7 | 0.8308 | 340 | 0.0059 | 7.0155 | 2.9003 | 8 | 0.752 | 0.875 | 6.4108 | -0.6047 |
| P-2 | 50-year | 3 | 5.7 | 0.8308 | 340 | 0.0059 | 6.4108 | 3.0258 | 9 | 0.7616 | 0.8766 | 6.2654 | -0.1454 |
| P-2 | 50-year | 4 | 5.7 | 0.8308 | 340 | 0.0059 | 6.2654 | 3.0586 | 9 | 0.7635 | 0.8769 | 6.2292 | -0.0362 |
| P-2 | 50-year | 5 | 5.7 | 0.8308 | 340 | 0.0059 | 6.2292 | 3.067 | 9 | 0.764 | 0.877 | 6.2201 | -0.0091 |
| P-2 | 50-year | 6 | 5.7 | 0.8308 | 340 | 0.0059 | 6.2201 | 3.0691 | 9 | 0.7641 | 0.877 | 6.2178 | -0.0023 |
| P-2 | 50-year | 7 | 5.7 | 0.8308 | 340 | 0.0059 | 6.2178 | 3.0696 | 9 | 0.7642 | 0.877 | 6.2172 | -0.0006 |
| P-2 | 50-year | 8 | 5.7 | 0.8308 | 340 | 0.0059 | 6.2172 | 3.0698 | 9 | 0.7642 | 0.877 | 6.2171 | -0.0001 |
| P-2 | 50-year | 9 | 5.7 | 0.8308 | 340 | 0.0059 | 6.2171 | 3.0698 | 9 | 0.7642 | 0.877 | 6.217 | -0 |
| P-2 | 50-year | 10 | 5.7 | 0.8308 | 340 | 0.0059 | 6.217 | 3.0698 | 9 | 0.7642 | 0.877 | 6.217 | -0 |
| P-2 | 50-year | 11 | 5.7 | 0.8308 | 340 | 0.0059 | 6.217 | 3.0698 | 9 | 0.7642 | 0.877 | 6.217 | -0 |
| P-2 | 50-year | 12 | 5.7 | 0.8308 | 340 | 0.0059 | 6.217 | 3.0698 | 9 | 0.7642 | 0.877 | 6.217 | -0 |
| P-3 | 50-year | 1 | 5.7 | 0.46 | 95 | 0.0116 | 10 | 2.4552 | 7 | 0.7155 | 0.8004 | 5 | -5 |
| P-3 | 50-year | 2 | 5.7 | 0.46 | 95 | 0.0116 | 5 | 3.4008 | 9 | 0.784 | 0.8374 | 5 | 0 |
| P-3 | 50-year | 3 | 5.7 | 0.46 | 95 | 0.0116 | 5 | 3.4008 | 9 | 0.784 | 0.8374 | 5 | 0 |
| P-3 | 50-year | 4 | 5.7 | 0.46 | 95 | 0.0116 | 5 | 3.4008 | 9 | 0.784 | 0.8374 | 5 | 0 |
| P-3 | 50-year | 5 | 5.7 | 0.46 | 95 | 0.0116 | 5 | 3.4008 | 9 | 0.784 | 0.8374 | 5 | 0 |
| P-3 | 50-year | 6 | 5.7 | 0.46 | 95 | 0.0116 | 5 | 3.4008 | 9 | 0.784 | 0.8374 | 5 | 0 |
| P-3 | 50-year | 7 | 5.7 | 0.46 | 95 | 0.0116 | 5 | 3.4008 | 9 | 0.784 | 0.8374 | 5 | 0 |
| P-3 | 50-year | 8 | 5.7 | 0.46 | 95 | 0.0116 | 5 | 3.4008 | 9 | 0.784 | 0.8374 | 5 | 0 |

… (66 more rows in the original file)

**Sheet: Detention**

| Thibodeaux Hudson Civil Engineers, Inc. |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Job 26-017  Carrow Street Apartments  \|  Detention in IG-1, 50-year storm (HC-03 sec. 4) |   |   |   |   |   |   |   |   |   |
| P-1 and P-2 are treated as one area.   V(t) = 60 x \[ Cd x I x A x t - Qallow x (t + Tc) / 2 \] cf, with t and Tc in minutes.   The largest V(t) is the required detention. The LID pool is taken as full when the peak arrives, and no infiltration is credited during the storm. |   |   |   |   |   |   |   |   |   |
| Item | Value | Unit | Note |   |   |   |   |   |   |
| Limit a. Spare capacity in Estelle drain | 3.6 | cfs | City email 06/03/2026 |   |   |   |   |   |   |
| Limit b. Existing 50-year peak to CB-E | 3.0623 | cfs | Drainage area E-2 |   |   |   |   |   |   |
| Qallow, the lower of a and b | 3.0623 | cfs | Controls the 50-year release |   |   |   |   |   |   |
| Tributary area A | 2.6928 | ac | P-1 + P-2 |   |   |   |   |   |   |
| Weighted IMP | 0.7914 |   | P-1 + P-2 |   |   |   |   |   |   |
| Longest Tc of the contributing areas | 6.3 | min | 50-year Tc, P-1 and P-2 |   |   |   |   |   |   |
| Required detention volume | 2605.79 | cf | Largest V(t) below |   |   |   |   |   |   |
| Storm duration at the largest V(t) | 35 | min |   |   |   |   |   |   |   |
| Check: required detention if Tc were 5 min | 2725.22 | cf | Covers a shorter path if the gallery inlet moves east with the longer gallery |   |   |   |   |   |   |
| Storm duration t, min | I, in/hr | Table row | Cu | Cd | Inflow Q, cfs | Inflow volume, cf | Outflow volume, cf | V(t), cf | V(t) with Tc = 5 min, cf |
| 10 | 2.4552 | 7 | 0.7155 | 0.8615 | 5.696 | 3417.62 | 1497.48 | 1920.14 | 2039.57 |
| 15 | 2.0292 | 7 | 0.6729 | 0.8526 | 4.6592 | 4193.24 | 1956.83 | 2236.41 | 2355.84 |
| 20 | 1.7726 | 6 | 0.6382 | 0.8454 | 4.0353 | 4842.38 | 2416.18 | 2426.21 | 2545.64 |
| 25 | 1.5961 | 6 | 0.6135 | 0.8402 | 3.6114 | 5417.09 | 2875.53 | 2541.56 | 2660.99 |
| 30 | 1.465 | 5 | 0.5916 | 0.8357 | 3.2968 | 5934.32 | 3334.88 | 2599.44 | 2718.87 |
| 35 | 1.3626 | 5 | 0.567 | 0.8306 | 3.0476 | 6400.01 | 3794.23 | 2605.79 | 2725.22 |
| 40 | 1.2798 | 5 | 0.5471 | 0.8264 | 2.8479 | 6835.05 | 4253.58 | 2581.47 | 2700.9 |
| 45 | 1.2108 | 5 | 0.5306 | 0.823 | 2.6833 | 7244.96 | 4712.93 | 2532.03 | 2651.46 |
| 50 | 1.1523 | 5 | 0.5166 | 0.82 | 2.5446 | 7633.77 | 5172.27 | 2461.5 | 2580.93 |
| 55 | 1.1019 | 5 | 0.5044 | 0.8175 | 2.4256 | 8004.55 | 5631.62 | 2372.93 | 2492.36 |
| 60 | 1.0577 | 5 | 0.4938 | 0.8153 | 2.3221 | 8359.68 | 6090.97 | 2268.7 | 2388.13 |
| 65 | 1.0186 | 5 | 0.4845 | 0.8133 | 2.231 | 8701.03 | 6550.32 | 2150.71 | 2270.14 |
| 70 | 0.9838 | 4 | 0.4735 | 0.8111 | 2.1486 | 9024.14 | 7009.67 | 2014.47 | 2133.9 |
| 75 | 0.9524 | 4 | 0.461 | 0.8084 | 2.0733 | 9330.01 | 7469.02 | 1860.99 | 1980.42 |
| 80 | 0.9239 | 4 | 0.4496 | 0.8061 | 2.0055 | 9626.32 | 7928.37 | 1697.95 | 1817.38 |
| 85 | 0.898 | 4 | 0.4392 | 0.8039 | 1.9439 | 9913.94 | 8387.72 | 1526.22 | 1645.65 |
| 90 | 0.8742 | 4 | 0.4297 | 0.8019 | 1.8877 | 10193.6 | 8847.07 | 1346.56 | 1465.99 |
| 95 | 0.8522 | 4 | 0.4209 | 0.8001 | 1.8361 | 10466 | 9306.42 | 1159.6 | 1279.03 |
| 100 | 0.8319 | 4 | 0.4128 | 0.7984 | 1.7886 | 10731.7 | 9765.77 | 965.915 | 1085.35 |
| 105 | 0.8131 | 4 | 0.4052 | 0.7968 | 1.7446 | 10991.1 | 10225.1 | 765.99 | 885.421 |
| 110 | 0.7955 | 4 | 0.3982 | 0.7953 | 1.7037 | 11244.7 | 10684.5 | 560.261 | 679.692 |
| 115 | 0.7791 | 4 | 0.3916 | 0.794 | 1.6656 | 11492.9 | 11143.8 | 349.115 | 468.546 |
| 120 | 0.7636 | 4 | 0.3854 | 0.7927 | 1.63 | 11736.1 | 11603.2 | 132.897 | 252.328 |
| 125 | 0.7491 | 3 | 0.3795 | 0.7914 | 1.5965 | 11974 | 12062.5 | -88.5327 | 30.8981 |
| 130 | 0.7354 | 3 | 0.3718 | 0.7898 | 1.5642 | 12200.8 | 12521.9 | -321.059 | -201.628 |
| 135 | 0.7225 | 3 | 0.3646 | 0.7883 | 1.5338 | 12423.5 | 12981.2 | -557.704 | -438.274 |
| 140 | 0.7103 | 3 | 0.3577 | 0.7869 | 1.505 | 12642.3 | 13440.6 | -798.245 | -678.814 |
| 145 | 0.6986 | 3 | 0.3512 | 0.7856 | 1.4779 | 12857.4 | 13899.9 | -1042.48 | -923.046 |
| 150 | 0.6876 | 3 | 0.3451 | 0.7843 | 1.4521 | 13069.1 | 14359.3 | -1290.21 | -1170.78 |
| 155 | 0.6771 | 3 | 0.3392 | 0.783 | 1.4277 | 13277.3 | 14818.6 | -1541.28 | -1421.85 |
| 160 | 0.667 | 3 | 0.3335 | 0.7819 | 1.4044 | 13482.4 | 15278 | -1795.52 | -1676.09 |
| 165 | 0.6575 | 3 | 0.3282 | 0.7807 | 1.3823 | 13684.5 | 15737.3 | -2052.79 | -1933.36 |
| 170 | 0.6483 | 3 | 0.3231 | 0.7797 | 1.3611 | 13883.7 | 16196.7 | -2312.95 | -2193.52 |
| 175 | 0.6395 | 3 | 0.3181 | 0.7786 | 1.341 | 14080.1 | 16656 | -2575.88 | -2456.45 |
| 180 | 0.6311 | 3 | 0.3134 | 0.7777 | 1.3217 | 14273.9 | 17115.4 | -2841.46 | -2722.03 |

**Sheet: BMP sizing**

| Thibodeaux Hudson Civil Engineers, Inc. |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Job 26-017  Carrow Street Apartments  \|  LID volume, gallery length and planter check (HC-03 sec. 5) |   |   |   |   |   |   |
| VLID = (D/12) x \[ 0.9 x EIA + 0.1 x (A - EIA) \].   IG-1 must hold VLID plus the detention volume, and its footprint must drain VLID in 48 hours. |   |   |   |   |   |   |
| 1. Infiltration gallery IG-1 (serves P-1 and P-2) |   |   |   |   |   |   |
| Item | Value | Unit | Note |   |   |   |
| Tributary area A | 117300 | sf |   |   |   |   |
| Effective impervious area EIA | 92836 | sf |   |   |   |   |
| LID volume VLID | 7309.9 | cf |   |   |   |   |
| Minimum footprint | 2030.53 | sf | 12 x VLID / (48 x K design) |   |   |   |
| Required detention | 2605.79 | cf | 50-year, sits on top of VLID |   |   |   |
| Total storage required | 9915.68 | cf |   |   |   |   |
| Length for 48-hour drawdown | 50.7632 | ft |   |   |   |   |
| Length for storage | 61.973 | ft | Controls if larger |   |   |   |
| IG-1 length, rounded up to a 5 ft step | 65 | ft | Used in the memo |   |   |   |
| Footprint provided | 2600 | sf |   |   |   |   |
| Storage provided | 10400 | cf |   |   |   |   |
| Storage margin | 484.315 | cf |   |   |   |   |
| Storage margin | 0.0488 |   |   |   |   |   |
| LID pool depth | 2.8115 | ft |   |   |   |   |
| Drawdown time for VLID | 37.4867 | hr | Limit 48 hours |   |   |   |
| Top of LID pool, lowest outlet invert | 103.811 | ft | NAVD88. The outlet goes at or above this |   |   |   |
| Depth left above the LID pool | 1.1885 | ft | Detention zone |   |   |   |
| 2. Trial lengths |   |   |   |   |   |   |
| Length, ft | Footprint, sf | Storage, cf | Drawdown, hr | Footprint OK? | Storage OK? | Result |
| 50 | 2000 | 8000 | 48.7327 | NO | NO | NO |
| 55 | 2200 | 8800 | 44.3024 | OK | NO | NO |
| 60 | 2400 | 9600 | 40.6105 | OK | NO | NO |
| 65 | 2600 | 10400 | 37.4867 | OK | OK | OK |
| 70 | 2800 | 11200 | 34.809 | OK | OK | OK |
| 75 | 3000 | 12000 | 32.4884 | OK | OK | OK |
| 3. Siting and sensitivity checks for IG-1 |   |   |   |   |   |   |
| Check | Value | Limit | Unit | Result | Note |   |
| Bottom depth below lowest existing grade, at least | 8.9 | 8 | ft | OK | Gets through the clay (letter, rec. 1) |   |
| Clearance to historic high groundwater, at least | 15.5 | 10 | ft | OK | Uses grade 110.5 less 25 ft, the higher groundwater elevation |   |
| Length, at most | 65 | 200 | ft | OK | Clear run in the north lot |   |
| Storage needed if Tc were 5 min, at most storage provided | 10035.1 | 10400 | cf | OK | Inlet moved east, shorter flow path |   |
| Lowest measured rate that still drains VLID in 48 hours | 2.1086 | 2.7 | in/hr | OK | For the confirmation test at the gallery bottom |   |
| 12 in SD, slope needed to carry Qallow flowing full, n = 0.013 | 0.0074 |   | ft/ft | For design | Not an HC-03 check. Outlet and pipe are sized in final design |   |
| 4. Frontage planters BP-1 and BP-2 (serve P-3) |   |   |   |   |   |   |
| Item | Value | Unit | Note |   |   |   |
| Tributary area A | 7200 | sf |   |   |   |   |
| Effective impervious area EIA | 3312 | sf |   |   |   |   |
| LID volume VLID | 286.416 | cf |   |   |   |   |
| Biofiltration volume, 1.5 x VLID | 429.624 | cf |   |   |   |   |
| Footprint required | 264.384 | sf | 1.5 VLID / (dp + Km x Tf / 12) |   |   |   |
| Footprint provided | 280 | sf | Two at 28 x 5 ft, inside walls |   |   |   |
| Margin | 0.0591 |   |   |   |   |   |
| Result | OK |   | No size change. P-3 runoff must reach both planters evenly, or their ponding must be connected |   |   |   |
| Biofiltration is allowed here because the geotechnical letter (rec. 5) advises against infiltration within 30 ft of Carrow Street. P-3 is the 24 ft strip along Carrow. |   |   |   |   |   |   |

**Sheet: Loads**

| Thibodeaux Hudson Civil Engineers, Inc. |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Job 26-017  Carrow Street Apartments  \|  Average annual runoff and pollutant loads (HC-03 sec. 6) |   |   |   |   |   |   |   |   |
| Vyr = (Pyr/12) x 0.9 x (0.05 + 0.9 x IMP) x A cf/yr.   Load, lb/yr = Vyr x EMC x 28.3168 / 453,592, with EMC in mg/L.   With BMPs, the 20% that bypasses leaves at the land use EMC. Infiltrated runoff leaves no load. Biofiltered runoff leaves with the Table 4 cuts. |   |   |   |   |   |   |   |   |
| 1. Annual runoff |   |   |   |   |   |   |   |   |
| DA | A, sf | IMP | Land use | Runoff, cf/yr | BMP | Share handled | Infiltrated, cf/yr | Discharged with BMPs, cf/yr |
| E-1 | 69000 | 0.7123 | Light industrial | 53288 | None | 0 | 0 | 53288 |
| E-2 | 55500 | 0.0757 | Vacant / open space | 7325.21 | None | 0 | 0 | 7325.21 |
| P-1 | 64500 | 0.7592 | Multi-family residential | 52853.5 | IG-1 | 0.8 | 42282.8 | 10570.7 |
| P-2 | 52800 | 0.8308 | Multi-family residential | 47070.4 | IG-1 | 0.8 | 37656.4 | 9414.09 |
| P-3 | 7200 | 0.46 | Commercial | 3733.34 | BP-1, BP-2 | 0.8 | 0 | 3733.34 |
| Existing site | 124500 |   |   | 60613.2 |   |   | 0 | 60613.2 |
| Proposed site | 124500 |   |   | 103657 |   |   | 79939.2 | 23718.1 |
| Infiltrated, acre-feet per year |   |   |   |   |   |   | 1.8352 |   |
| 2. Loads by drainage area with no BMPs, lb/yr |   |   |   |   |   |   |   |   |
| DA | TSS | Total P | Nitrate-N | TKN | Total Cu | Total Pb | Total Zn |   |
| E-1 | 728.537 | 1.2974 | 2.8942 | 9.5475 | 0.1031 | 0.0496 | 1.7864 |   |
| E-2 | 99.2335 | 0.0549 | 0.535 | 0.439 | 0.0048 | 0.0014 | 0.012 |   |
| P-1 | 131.651 | 0.7589 | 4.9823 | 5.9392 | 0.0399 | 0.0148 | 0.4124 |   |
| P-2 | 117.246 | 0.6759 | 4.4371 | 5.2893 | 0.0356 | 0.0132 | 0.3673 |   |
| P-3 | 15.6153 | 0.0932 | 0.1282 | 0.8017 | 0.0073 | 0.0029 | 0.0552 |   |
| 3. Proposed loads by drainage area with BMPs, lb/yr |   |   |   |   |   |   |   |   |
| DA | TSS | Total P | Nitrate-N | TKN | Total Cu | Total Pb | Total Zn |   |
| P-1 | 26.3303 | 0.1518 | 0.9965 | 1.1878 | 0.008 | 0.003 | 0.0825 |   |
| P-2 | 23.4493 | 0.1352 | 0.8874 | 1.0579 | 0.0071 | 0.0026 | 0.0735 |   |
| P-3 | 5.6215 | 0.0634 | 0.1077 | 0.5452 | 0.0038 | 0.0013 | 0.0243 |   |
| 4. Site totals, lb/yr (memo table) |   |   |   |   |   |   |   |   |
| Condition | TSS | Total P | Nitrate-N | TKN | Total Cu | Total Pb | Total Zn | Runoff, cf/yr |
| Existing | 827.771 | 1.3523 | 3.4292 | 9.9865 | 0.108 | 0.0509 | 1.7984 | 60613.2 |
| Proposed, no BMPs | 264.513 | 1.528 | 9.5476 | 12.0302 | 0.0828 | 0.031 | 0.835 | 103657 |
| Proposed, with BMPs | 55.4011 | 0.3503 | 1.9916 | 2.7909 | 0.0189 | 0.0069 | 0.1803 | 23718.1 |
| Change, no BMPs, against existing | -0.6805 | 0.1299 | 1.7842 | 0.2046 | -0.2332 | -0.3922 | -0.5357 | 0.7101 |
| Change, with BMPs, against existing | -0.9331 | -0.7409 | -0.4192 | -0.7205 | -0.8249 | -0.8648 | -0.8998 | -0.6087 |
| 5. Loads by discharge point, lb/yr. Both reach Ballona Creek. |   |   |   |   |   |   |   |   |
| Discharge point | TSS | Total P | Nitrate-N | TKN | Total Cu | Total Pb | Total Zn |   |
| Carrow, existing (E-1) | 728.537 | 1.2974 | 2.8942 | 9.5475 | 0.1031 | 0.0496 | 1.7864 |   |
| Carrow, proposed with BMPs (P-3) | 5.6215 | 0.0634 | 0.1077 | 0.5452 | 0.0038 | 0.0013 | 0.0243 |   |
| CB-E, existing (E-2) | 99.2335 | 0.0549 | 0.535 | 0.439 | 0.0048 | 0.0014 | 0.012 |   |
| CB-E, proposed with BMPs (P-1, P-2) | 49.7795 | 0.2869 | 1.8839 | 2.2457 | 0.0151 | 0.0056 | 0.156 |   |
| Loads at CB-E alone go up for every pollutant except TSS, because most of the site is moved from Carrow to Estelle. The site total to Ballona Creek goes down for all seven. Bacteria and trash are handled in the memo in words (HC-03 sec. 6). |   |   |   |   |   |   |   |   |

## 26-017\_Hydrology\_WQ\_Memo.docx

[Open the file](output/26-017_Hydrology_WQ_Memo.docx) · Word document, 589 KB

**To** Ingrid Hoffman, Hoffman Entitlements

**From** Thibodeaux Hudson Civil Engineers, Inc.

**Date** June 10, 2026

**Job** 26-017, Carrow Street Apartments, 4120 Carrow Street, Los Angeles, CA 90016

**Subject** Hydrology and water quality study for the IS/MND, CEQA Guidelines Appendix G, Section X

#### 1. Summary

**Every Section X question comes out as less than significant or no impact. No mitigation measures are needed.** This depends on one plan change. The infiltration gallery under the north parking lot (IG-1) must be **40 ft by 65 ft**, not the 40 ft by 50 ft drawn on the June 5 exhibits (R2). The applicant has agreed in advance to any change in the gallery size, so this memo treats the 65 ft gallery as a project feature.

- **Carrow Street gets less water.** The 50-year peak drops from 4.49 to 0.47 cubic feet per second (cfs), and the 10-year peak from 2.76 to 0.32 cfs.

- **The Estelle Avenue drain gets no more than today in the 50-year storm.** The gallery holds the peak to 3.06 cfs, which meets the City’s limit.

- **Less pollution leaves the site.** With treatment, average annual loads of all seven pollutants studied fall by 42 to 93 percent from existing conditions.

Table 1. Section X conclusions

| **Question**                            | **Conclusion**            | **Main reason**                                                                                     |
|-----------------------------------------|---------------------------|-----------------------------------------------------------------------------------------------------|
| a\) Water quality                       | **Less than significant** | Runoff is untreated today. The project adds treatment for the whole site, and all seven loads fall. |
| b\) Groundwater                         | **Less than significant** | No wells or dewatering. The gallery infiltrates about 1.8 acre-feet a year.                         |
| c)(i) Erosion and siltation             | **Less than significant** | Bare soil and gravel are replaced. Erosion control is required during construction.                 |
| c)(ii) Flooding                         | **Less than significant** | 50-year peaks do not rise at either street.                                                         |
| c)(iii) Drain capacity, polluted runoff | **Less than significant** | 3.06 cfs to a drain with 3.6 cfs to spare. Loads fall.                                              |
| c)(iv) Flood flows                      | **No impact**             | Not in a floodplain.                                                                                |
| d\) Inundation                          | **No impact**             | Not in a flood hazard, tsunami or seiche zone.                                                      |
| e\) Water plans                         | **Less than significant** | Consistent with the Basin Plan and the Ballona Creek pollutant limits (TMDLs).                      |

Table 2. What changed from exhibit set R2: gallery IG-1

| **Item**                           | **R2**     | **This study** | **Needed**                                     |
|------------------------------------|------------|----------------|------------------------------------------------|
| Size, width x length               | 40 x 50 ft | **40 x 65 ft** | 62.0 ft long, rounded up to the next 5 ft step |
| Footprint                          | 2,000 sf   | **2,600 sf**   | at least 2,031 sf                              |
| Storage                            | 8,000 cf   | **10,400 cf**  | at least 9,916 cf                              |
| Time to drain the treatment volume | 48.7 hours | **37.5 hours** | 48 hours at most                               |

The R2 gallery falls short on all three measures. Width, depth and bottom elevation stay the same, and the added 15 ft is to the east. The two Carrow Street planters, BP-1 and BP-2, are large enough as drawn. The longer gallery adds about 210 cubic yards of excavation. The project data sheet (v3) earthwork figures should be checked for this, along with any study that uses them.

#### 2. Site and drainage

The site is 2.86 acres at Carrow Street and Estelle Avenue. The south lot is an active contractor yard. The north lot has been vacant and unpaved since 2009. There is no run-on from neighbors, and no storm drain or stormwater treatment on site. The south lot (E-1) sheet flows out its driveway to the Carrow Street gutter, where the City had complaints of water over the curb in the 2023 and 2024 storms. The north lot (E-2) drains to catch basin CB-E on Estelle Avenue. From there a 24-inch City storm drain leads to Ballona Creek.

The project moves most of the site’s drainage to Estelle Avenue. P-1 and P-2 go to the gallery, and from there any outflow goes to CB-E. P-3, the strip along Carrow Street, sits too low to reach the gallery. It drains to two lined biofiltration planters and then to the Carrow Street gutter. Exhibits DX-1 and DX-2 show both conditions.

Table 3. Drainage areas

| **Area** | **Use**                      | **Acres** | **Impervious** | **Drains to**                |
|----------|------------------------------|-----------|----------------|------------------------------|
| E-1      | Existing contractor yard     | 1.584     | 71%            | Carrow Street gutter         |
| E-2      | Existing vacant lot          | 1.274     | 8%             | Estelle Avenue, CB-E         |
|          | **Existing site**            | **2.858** | **43%**        |                              |
| P-1      | Building A and north parking | 1.481     | 76%            | Gallery IG-1, then CB-E      |
| P-2      | Building B and east aisle    | 1.212     | 83%            | Gallery IG-1, then CB-E      |
| P-3      | Carrow Street frontage       | 0.165     | 46%            | Planters, then Carrow gutter |
|          | **Proposed site**            | **2.858** | **77%**        |                              |

#### 3. Method

We used our office criteria sheet HC-03, Rev. 7. It follows the Los Angeles County Hydrology Manual and the City Low Impact Development (LID) handbook, and simplifies them for sites under 5 acres at the entitlement stage. The main simplifications are:

- Peaks come from the Modified Rational Method with one rainfall intensity formula. Where areas share an outlet, their peaks are added with no allowance for timing.

- Detention is sized by comparing inflow and outflow volumes over a range of storm durations, not by routing a full hydrograph. The treatment volume is taken as already full, with no credit for infiltration during the storm.

- Each surface has a set impervious fraction (for example, 0.50 for packed gravel and 0.10 for permeable pavers).

- Annual loads use average runoff and typical pollutant concentrations by land use: light industrial (E-1), vacant (E-2), multi-family (P-1 and P-2) and commercial (P-3). They are good for comparing conditions, not for predicting a given storm.

Design rainfall is 5.7 inches in 24 hours for the 50-year storm and 4.07 inches for the 10-year. The treatment storm is the 85th percentile storm, 1.02 inches. Average annual rainfall is 14.9 inches. The calculation workbook that goes with this memo shows every step.

#### 4. Results

##### 4.1 Peak flows

**The City’s limit.** The City limits the 50-year flow to CB-E to the lower of the spare capacity in the drain (17.5 − 13.9 = 3.6 cfs) and what the parcel sends there now (3.06 cfs). Existing flow is lower, so it controls. Without detention the project would send 7.18 cfs. With the gallery, the drain would carry about 17.0 of its 17.5 cfs.

Table 4. Peak flow, cfs

| **Discharge point**  | **Storm** | **Existing** | **Proposed, no detention** | **Proposed, with IG-1** | **Change**    |
|----------------------|-----------|--------------|----------------------------|-------------------------|---------------|
| Carrow Street gutter | 10-year   | 2.76         | 0.32                       | **0.32**                | −88%          |
| Carrow Street gutter | 50-year   | 4.49         | 0.47                       | **0.47**                | −90%          |
| Estelle Avenue, CB-E | 10-year   | 1.64         | 4.47                       | **at most 3.06**        | at most +87%  |
| Estelle Avenue, CB-E | 50-year   | 3.06         | 7.18                       | **3.06**                | 0%            |
| Site total           | 10-year   | 4.40         | 4.79                       | **at most 3.38**        | at least −23% |
| Site total           | 50-year   | 7.55         | 7.66                       | **3.53**                | −53%          |

**The 10-year storm at CB-E.** This flow would go up from today’s 1.64 cfs, because the gallery outlet is sized for the 50-year storm. It cannot exceed 3.06 cfs, which the drain can carry. The City controls only the 50-year storm at this connection and has said it does not need a matching outlet for smaller storms (email, June 3, 2026).

##### 4.2 Stormwater treatment and detention

**Gallery IG-1 (P-1 and P-2).** The gallery must hold the treatment volume of 7,310 cubic feet (cf) plus 2,606 cf of 50-year detention on top, 9,916 cf in all. At 40 x 65 ft it holds 10,400 cf. The next size down, 60 ft, holds 9,600 cf and is too small. The design infiltration rate is 0.9 inch per hour: the 2.7 inches per hour measured at test IT-2, divided by the geotechnical engineer’s reduction factor of 3.0. The treatment volume drains in 37.5 hours. The gallery bottom is 8.9 ft or more below existing grade (8 ft needed) and 15.5 ft above the historic high groundwater level (10 ft needed).

**Planters BP-1 and BP-2 (P-3).** The geotechnical engineer advises against infiltration within 30 ft of Carrow Street, so lined planters are used there. They are sized for 1.5 times the treatment volume, or 430 cf. That takes 264 square feet (sf), and 280 sf is provided. The runoff has to be split evenly between the two, or their ponding connected, for both to be fully used.

##### 4.3 Annual runoff and pollutant loads

Table 5. Average annual loads leaving the site, pounds per year

| **Pollutant**                | **Existing** | **Proposed, no treatment** | **Proposed, with treatment** | **Change, with treatment** |
|------------------------------|--------------|----------------------------|------------------------------|----------------------------|
| Total suspended solids (TSS) | 827.8        | 264.5                      | **55.4**                     | −93%                       |
| Total phosphorus             | 1.35         | 1.53                       | **0.35**                     | −74%                       |
| Nitrate as nitrogen          | 3.43         | 9.55                       | **1.99**                     | −42%                       |
| Total Kjeldahl nitrogen      | 9.99         | 12.03                      | **2.79**                     | −72%                       |
| Total copper                 | 0.108        | 0.083                      | **0.019**                    | −82%                       |
| Total lead                   | 0.051        | 0.031                      | **0.007**                    | −86%                       |
| Total zinc                   | 1.798        | 0.835                      | **0.180**                    | −90%                       |
| **Runoff, cf per year**      | 60,613       | 103,657                    | **23,718**                   | −61%                       |

Without treatment, nitrogen and phosphorus would rise and annual runoff would go up by 71 percent. The gallery keeps about 80 percent of the annual runoff from P-1 and P-2 on site, and that reverses the increase. Because most of the drainage moves from Carrow to Estelle, loads at CB-E alone would rise for every pollutant but TSS. Both streets drain to Ballona Creek, where the total falls for all seven.

**Bacteria and trash.** We did not calculate loads for these. The treated share of the runoff from P-1 and P-2 infiltrates and carries neither to the creek, and the planters filter the frontage. Pretreatment units at the gallery inlets catch trash. Trash rooms are inside the buildings and drain to the sewer.

#### 5. Project features and required compliance

The findings rely on these **project features**, with IG-1 at its new size:

- **Infiltration gallery IG-1.** 40 ft x 65 ft x 4 ft effective depth under the north parking lot, with a pretreatment unit on each inlet. The outlet sits above the treatment volume and releases no more than 3.06 cfs to CB-E in the 50-year storm.

- **Biofiltration planters BP-1 and BP-2.** Two lined planters, 28 ft x 5 ft each inside the walls, with 12 inches of ponding, 18 inches of media and an underdrain.

- **Indoor trash rooms** that drain to the sewer, and **drought tolerant planting** on drip irrigation.

They also rely on these **regulatory compliance measures**, which apply to every project of this kind and are not mitigation:

- **Construction General Permit** (State Water Board Order 2022-0057-DWQ). It applies because the project disturbs more than 1 acre. It requires a Stormwater Pollution Prevention Plan (SWPPP) with erosion, sediment and site housekeeping controls.

- **City grading rules**, including wet weather erosion control. Grading is planned for February and March 2027, in the rainy season.

- **City LID ordinance and the regional municipal stormwater permit** (Order R4-2021-0105). They require the treatment in Section 4.2, with a recorded maintenance commitment by the owner.

#### 6. Findings by checklist question

Would the project:

*a) Violate any water quality standards or waste discharge requirements or otherwise substantially degrade surface or ground water quality?*

**Conclusion: Less than significant.**

**Construction.** Grading would expose the whole site to rain, and fuels, paint and concrete wash could reach the street. The SWPPP and City grading rules control these. Excavation would be about 10 ft deep. Groundwater was not found in borings up to 41.5 ft, and no dewatering is expected. Soil samples tested for metals, petroleum and volatile organics were below residential screening levels. The geotechnical letter does not list tests for chlordane, DDT or PCBs, which are limited in the Ballona Creek Estuary. These bind to soil, so the same sediment controls would limit their movement off site.

**Operation.** Today the runoff leaves untreated. The project adds treatment for the whole site, and loads of all seven pollutants fall, including copper (−82%), lead (−86%) and zinc (−90%), which have TMDLs in Ballona Creek. Groundwater is protected by pretreatment and 15.5 ft of separation. The geotechnical engineer has no objection to infiltration based on the soil tests.

*b) Substantially decrease groundwater supplies or interfere substantially with groundwater recharge such that the project may impede sustainable groundwater management of the basin?*

**Conclusion: Less than significant.**

**Construction.** No groundwater would be pumped, and no dewatering is expected.

**Operation.** The project uses City water and has no wells. Impervious cover rises from 43 to 77 percent, but the gallery infiltrates about 79,900 cf (1.8 acre-feet) a year, and annual runoff leaving the site falls by 61 percent. The site is not in a mapped spreading or recharge area.

*c) Substantially alter the existing drainage pattern of the site or area, including through the alteration of the course of a stream or river or through the addition of impervious surfaces, in a manner which would:*

There are no streams or channels on the site. The project does change where the site drains, as described in Section 2.

*i) result in substantial erosion or siltation on- or off-site;*

**Conclusion: Less than significant.**

**Construction.** Exposed soil could erode, most of all during rainy season grading. The SWPPP and the City’s wet weather controls apply.

**Operation.** About 51,300 sf of bare soil and 35,700 sf of gravel would be replaced by buildings, paving and planting. Suspended solids fall by 93 percent. The City confirms the drain is concrete pipe and lined channel down to the estuary, so there is no natural channel to erode and hydromodification rules do not apply.

*ii) substantially increase the rate or amount of surface runoff in a manner which would result in flooding on- or off-site;*

**Conclusion: Less than significant.**

**Construction.** Bare graded soil sheds less water than the finished roofs and paving. The gallery and its outlet need to be working before those surfaces drain to CB-E.

**Operation.** Peak flow to Carrow Street, where the City has had flooding complaints, falls by 88 percent in the 10-year storm and 90 percent in the 50-year. The 50-year peak to Estelle Avenue does not rise. The 10-year peak there would rise to at most 3.06 cfs, within the drain’s spare capacity. Total annual runoff falls.

*iii) create or contribute runoff water which would exceed the capacity of existing or planned stormwater drainage systems or provide substantial additional sources of polluted runoff; or*

**Conclusion: Less than significant.**

**Construction.** The SWPPP controls pollutants at the source. Drain capacity is covered in (ii).

**Operation.** The 50-year flow to CB-E is 3.06 cfs, against 3.6 cfs of spare capacity. Carrow Street has no storm drain, and its gutter gets less flow. Pollutant loads to Ballona Creek fall for all seven pollutants.

*iv) impede or redirect flood flows?*

**Conclusion: No impact.**

The site is in FEMA Zone X, outside the 0.2 percent annual chance floodplain. Nothing built during construction or operation would stand in a flood path.

*d) In flood hazard, tsunami, or seiche zones, risk release of pollutants due to project inundation?*

**Conclusion: No impact.**

The site is not in a flood hazard, tsunami, or dam or reservoir inundation area. It is about 8 miles inland at elevation 110 ft, with no open water nearby that could produce a seiche. This holds for construction and operation.

*e) Conflict with or obstruct implementation of a water quality control plan or sustainable groundwater management plan?*

**Conclusion: Less than significant.**

**Construction.** The Construction General Permit carries out the Basin Plan on construction sites, and the project would comply with it.

**Operation.** The Basin Plan for the Coastal Watersheds of Los Angeles and Ventura Counties applies. The project supports its Ballona Creek TMDLs by cutting metals and solids and by treating runoff that carries bacteria and trash. The Central Subbasin is adjudicated, so it is managed under a court judgment and not a sustainable groundwater management plan. The project pumps no groundwater.

#### 7. What final design must confirm

- **Infiltration rate.** The geotechnical engineer should observe the excavation and repeat at least one test at the gallery bottom before chambers are placed. At 65 ft the gallery needs a measured rate of at least 2.1 inches per hour. The clay thickens toward the northeast corner, so the new east end matters most.

- **Outlet.** The weir box and orifice are not sized yet. The outlet goes at or above elevation 103.8 ft, which leaves about 1.2 ft of depth for detention. Its 50-year release must stay at or below 3.06 cfs.

- **Planters.** The grading must bring all frontage runoff, including the driveway, to the planters and share it between them.

This is an entitlement-level study. Final drainage and LID plans need City approval before permits are issued.

Reviewed and signed by:

Signature: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ License no.: \_\_\_\_\_\_\_\_\_\_\_\_\_\_ Date: \_\_\_\_\_\_\_\_\_\_\_\_\_\_

Kathryn Thibodeaux, PE, Thibodeaux Hudson Civil Engineers, Inc.

**Attachments:** Exhibit DX-1, Existing Drainage (R2). Exhibit DX-2, Proposed Drainage (R2, marked up for the 40 x 65 ft gallery). **Sent separately:** 26-017_Hydrology_WQ_Calcs.xlsx.

**Sources:** R. Burns, drainage takeoff and exhibits R2, June 5, 2026. Tarrant Mesa Geotechnical, letter TM-2611-04, May 21, 2026. J. Guerrero, City of Los Angeles, email, June 3, 2026. Hoffman Entitlements, project data v3, June 1, 2026. Thibodeaux Hudson, HC-03 Rev. 7, January 2026.

(picture: Exhibit DX-1, existing drainage, R2)

(picture: Exhibit DX-2, proposed drainage, R2, marked up with gallery IG-1 at 40 by 65 ft)
