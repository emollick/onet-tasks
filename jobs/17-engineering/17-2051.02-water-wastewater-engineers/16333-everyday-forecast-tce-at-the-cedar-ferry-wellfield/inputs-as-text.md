# The files that came with the request, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## CF-GWM\_v2.1\_Model\_Report.pdf

[Open the file](inputs/CF-GWM_v2.1_Model_Report.pdf) · PDF, 359 KB

```
--- page 1 of 7 ---
Brazos Terrace Geosciences, Inc.  |  CF-GWM v2.1  |  BTG-2309-014
Page 1
Cedar Ferry Wellfield Groundwater Flow Model
CF-GWM Version 2.1: Construction and Calibration Report
Prepared for: City of Cedar Ferry, Water Utilities Department
Prepared by: Brazos Terrace Geosciences, Inc., Dallas, Texas
Christian Garrett, P.G., project hydrogeologist
Bobby Garza, P.E., modeling lead
Project BTG-2309-014   |   October 18, 2024
This report documents the steady-state three-dimensional flow model of the Trinity River terrace aquifer at the
Cedar Ferry wellfield. It is meant to be used with the cell-by-cell export (CF-GWM_v2.1_cells.csv) and the
boundary condition export (CF-GWM_v2.1_boundaries.csv), which together hold the full model in
software-neutral form.

--- page 2 of 7 ---
Brazos Terrace Geosciences, Inc.  |  CF-GWM v2.1  |  BTG-2309-014
Page 2
1. Background
The City operates three supply wells (Wells 3, 5 and 7) completed in terrace sand and gravel north of the
Trinity River in southeast Dallas County. The wells blend in the Ferry Road ground storage tank ahead of entry
point EP-001. The wellfield supplements surface water purchased wholesale.
The former Halvorsen Plating & Tool property lies upgradient of the wellfield. A vapor degreaser operated there
from about 1983 to 2009 and released trichloroethene (TCE) to the shallow sand. The owner is in the TCEQ
Voluntary Cleanup Program. Accessible impacted soil was removed in 2014. The plume has been monitored
since 2011.
Version 1.0 (2016) was a two-layer flow model. Version 2.1 splits the aquifer into four layers so that vertical
movement through the clayey silt, and supply well capture in the basal gravel, can be represented. Flow only
has been calibrated; Section 6 recommends transport parameters for later predictive work.
2. Hydrogeologic setting
From the surface down, the terrace deposits consist of silty fine sand, a clayey silt that turns sandy in two
mapped windows, medium sand, and basal sand and gravel. An older, coarser channel trends north-northwest
to south-southeast through the basal unit. The terrace rests on Eagle Ford Shale, which is treated as the base
of the flow system. Chalk subcrop closes off the northwest and northeast corners of the model. Groundwater
moves south from the uplands and discharges to the river and the supply wells.
Figure 1. North-south section along column 23, through the former degreaser pad.
3. Model construction
Code. MODFLOW 6 (GWF), run through GMS. Steady state. Units are feet and days. One gallon per minute is
192.5 ft3/d.
Grid. 56 rows by 70 columns by 4 layers, uniform 100 ft by 100 ft cells. Row 1 is the north row, column 1 the
west column, layer 1 the top. Model x runs east and y runs north from the lower left corner of the grid. That
corner is at E 2,538,400, N 6,913,200 (NAD83 State Plane, Texas North Central, US survey feet). There is no
rotation. Elevations are NAVD88. Cells with idomain = 0 are inactive.

--- page 3 of 7 ---
Brazos Terrace Geosciences, Inc.  |  CF-GWM v2.1  |  BTG-2309-014
Page 3
Layer type. All layers are run with constant saturated thickness (ICELLTYPE = 0). The top of layer 1 in the
export is the smoothed 2024 water table, not land surface, so top minus bottom is the saturated thickness in
every layer. Horizontal conductance uses harmonic averaging and vertical conductance is computed from K33.
Kh is isotropic in plan.
Figure 2. Grid, boundary conditions, recharge zones and wells. Gray cells are inactive.
Boundaries. The river is represented with 77 RIV cells in layer 1. General head cells along row 1 in all four
layers stand in for the aquifer north of the grid. The west, east and south edges and the base are no-flow. All
stages, heads and conductances are in the boundary export.
Table 1. Calibrated hydraulic conductivity
K zone
Layer
Material
Kh (ft/d)
Kv (ft/d)
1
1
Silty fine sand
8
0.8
2
2
Clayey silt
0.25
0.012
3
2
Silty sand window
12
1.5
4
3
Medium sand
42
4.2
5
4
Sand and gravel
95
9.5
6
4
Channel gravel
160
16

--- page 4 of 7 ---
Brazos Terrace Geosciences, Inc.  |  CF-GWM v2.1  |  BTG-2309-014
Page 4
Figure 3. Hydraulic conductivity zones in layers 2 and 4.
Table 2. Calibrated recharge (applied to layer 1)
Recharge zone
Area
Rate (in/yr)
1
Upland, pasture and low-density residential
4.5
2
Bottomland and irrigated fields, south of y = 1,900 ft
7.0
3
Paved industrial block
2.0
Converted with 12 in/ft and 365.25 d/yr.
Table 3. Supply wells in the calibrated model
Well
Row
Col
2024 average rate
(gpm)
Share from layer
3
Share from layer
4
Simulated head, layer 4
cell (ft)
3
40
7
62
27.2%
72.8%
371.64
5
38
39
77
18.2%
81.8%
373.04
7
34
62
48
30.5%
69.5%
373.15
Each well is screened across layers 3 and 4. Withdrawal is divided between the two layers in proportion to cell transmissivity (Kh
times thickness). Heads are cell values, not drawdown in the well casing.
4. Calibration
The model was calibrated to water levels measured June 11 to 13, 2024 in 32 monitoring wells, with the supply
wells at their 2024 average rates. Simulated values are the head in the cell that holds the well screen.
Table 4. Calibration targets, June 2024
Well
Layer
Row
Col
Observed (ft)
Simulated (ft)
Residual (ft)
MW-1S
1
12
23
378.80
378.94
-0.14
MW-1D
4
12
23
378.24
378.70
-0.46
MW-2S
1
15
23
378.35
378.35
+0.00
MW-2M
2
15
23
378.71
378.34
+0.37
MW-2I
3
15
23
378.07
378.34
-0.27
MW-2D
4
15
23
378.92
378.34
+0.58
MW-3S
1
20
24
378.06
377.74
+0.32
MW-3M
2
20
24
377.38
377.73
-0.35
MW-3I
3
20
24
377.57
377.72
-0.15

--- page 5 of 7 ---
Brazos Terrace Geosciences, Inc.  |  CF-GWM v2.1  |  BTG-2309-014
Page 5
Well
Layer
Row
Col
Observed (ft)
Simulated (ft)
Residual (ft)
MW-3D
4
20
24
377.98
377.72
+0.26
MW-4S
1
23
21
377.22
377.55
-0.33
MW-4I
3
23
21
376.89
377.33
-0.44
MW-4D
4
23
21
377.36
377.33
+0.03
MW-5I
3
23
27
377.25
377.29
-0.04
MW-5D
4
23
27
377.75
377.29
+0.46
MW-6S
1
27
24
377.18
377.26
-0.08
MW-6I
3
27
24
377.10
376.78
+0.32
MW-6D
4
27
24
376.90
376.78
+0.12
MW-7I
3
33
25
376.20
375.96
+0.24
MW-7D
4
33
25
375.44
375.95
-0.51
MW-8I
3
31
18
376.19
376.17
+0.02
MW-8D
4
31
18
375.72
376.17
-0.45
MW-9D
4
34
30
375.70
375.67
+0.03
MW-10I
3
40
23
374.78
375.11
-0.33
MW-10D
4
40
23
375.37
375.11
+0.26
MW-11D
4
39
34
374.85
374.72
+0.13
MW-12I
3
39
15
375.10
374.84
+0.26
MW-12D
4
39
15
374.86
374.84
+0.02
MW-13D
4
30
50
375.72
375.97
-0.25
MW-14S
1
16
40
378.78
378.65
+0.13
MW-14D
4
16
40
378.11
378.08
+0.03
MW-15D
4
46
19
375.57
374.40
+1.17
Residual = observed minus simulated. Suffixes: S layer 1, M layer 2, I layer 3, D layer 4.
The mean residual is +0.03 ft, the mean absolute residual is 0.27 ft and the root mean square residual is 0.35
ft, or 8.5 percent of the 4.14 ft range in observed head. The largest residual is at MW-15D, close to the river,
where the gravel appears to be locally confined by an abandoned channel fill that the model does not include.

--- page 6 of 7 ---
Brazos Terrace Geosciences, Inc.  |  CF-GWM v2.1  |  BTG-2309-014
Page 6
Figure 4. Simulated head in layer 4, 2024 pumping, with layer 4 residuals (ft).
Table 5. Calibrated water budget
Component
In (ft3/d)
Out (ft3/d)
Recharge
46,234
General head boundary
13,255
13
River
0
23,479
Supply wells
35,998
Total
59,489
59,490
Discrepancy is below 0.01 percent.
5. Sensitivity and use
Simulated heads are most sensitive to recharge. A 25 percent change in zone 1 recharge raises the root mean
square residual from 0.35 ft to about 0.55 ft. The same change in layer 4 Kh raises it to no more than 0.44 ft.
Response to a change in pumping rate is fast compared with plume movement: heads settle within about six
months. Predictive runs may therefore treat each pumping period as steady and switch instantly between them.
Any re-built version of the model should be checked against Tables 3, 4 and 5 before it is used for prediction.
Simulated heads should agree within about 0.05 ft.
6. Recommended transport parameters
These values come from site cores (effective porosity, bulk density, organic carbon fraction) and from
published ranges. They have not been calibrated. The City does not have evidence of sustained TCE
biodegradation, so no decay should be applied in base runs.

--- page 7 of 7 ---
Brazos Terrace Geosciences, Inc.  |  CF-GWM v2.1  |  BTG-2309-014
Page 7
Table 6. Transport properties by K zone
K zone
Effective porosity
Bulk density (kg/L)
foc (fraction)
1
0.22
1.60
0.0018
2
0.18
1.48
0.0035
3
0.24
1.63
0.0012
4
0.25
1.68
0.0006
5
0.26
1.74
0.0004
6
0.27
1.76
0.0003
Retardation is computed with effective porosity.
Table 7. Transport parameters common to all layers
Parameter
Value
TCE organic carbon partition coefficient, Koc
94 L/kg, linear isotherm, Kd = Koc x foc
Longitudinal dispersivity
40 ft
Transverse horizontal dispersivity
4 ft
Transverse vertical dispersivity
0.4 ft
Effective molecular diffusion
0.0004 ft2/d
First-order decay
None
Boundary inflow and background recharge
0 ug/L TCE
Advection scheme
TVD, with time steps held to a Courant number of 1 or less
The concentration delivered by a supply well is the flow-weighted average of the two layers it draws from.
7. Limitations
The model represents average conditions. It does not reproduce seasonal water levels, individual pumping
cycles, or concentration changes within a 100 ft cell. Arrival times and concentrations from predictive runs
should be reported with that in mind.
```

## CF-GWM\_v2.1\_boundaries.csv

[Open the file](inputs/CF-GWM_v2.1_boundaries.csv) · CSV table, 8 KB

| type | layer | row | col | stage\_or\_head\_ft | conductance\_ft2d | river\_bottom\_ft |
|---|---|---|---|---|---|---|
| RIV | 1 | 50 | 19 | 371.19 | 1000 | 364.69 |
| RIV | 1 | 50 | 20 | 371.17 | 1500 | 364.67 |
| RIV | 1 | 50 | 21 | 371.15 | 1500 | 364.65 |
| RIV | 1 | 50 | 22 | 371.13 | 1500 | 364.63 |
| RIV | 1 | 50 | 23 | 371.10 | 1500 | 364.60 |
| RIV | 1 | 50 | 24 | 371.08 | 1500 | 364.58 |
| RIV | 1 | 50 | 25 | 371.06 | 1500 | 364.56 |
| RIV | 1 | 50 | 26 | 371.04 | 1500 | 364.54 |
| RIV | 1 | 50 | 27 | 371.02 | 1500 | 364.52 |
| RIV | 1 | 50 | 28 | 371.00 | 1500 | 364.50 |
| RIV | 1 | 50 | 29 | 370.97 | 1500 | 364.47 |
| RIV | 1 | 50 | 30 | 370.95 | 1500 | 364.45 |
| RIV | 1 | 50 | 31 | 370.93 | 1500 | 364.43 |
| RIV | 1 | 50 | 32 | 370.91 | 1500 | 364.41 |
| RIV | 1 | 50 | 33 | 370.89 | 1500 | 364.39 |
| RIV | 1 | 50 | 34 | 370.86 | 1500 | 364.36 |
| RIV | 1 | 50 | 35 | 370.84 | 1500 | 364.34 |
| RIV | 1 | 50 | 36 | 370.82 | 1500 | 364.32 |
| RIV | 1 | 50 | 37 | 370.80 | 1500 | 364.30 |
| RIV | 1 | 50 | 38 | 370.78 | 1500 | 364.28 |
| RIV | 1 | 50 | 39 | 370.75 | 1500 | 364.25 |
| RIV | 1 | 50 | 40 | 370.73 | 1500 | 364.23 |
| RIV | 1 | 51 | 11 | 371.37 | 1000 | 364.87 |
| RIV | 1 | 51 | 12 | 371.35 | 1500 | 364.85 |
| RIV | 1 | 51 | 13 | 371.33 | 1500 | 364.83 |
| RIV | 1 | 51 | 14 | 371.30 | 1500 | 364.80 |
| RIV | 1 | 51 | 15 | 371.28 | 1500 | 364.78 |
| RIV | 1 | 51 | 16 | 371.26 | 1500 | 364.76 |
| RIV | 1 | 51 | 17 | 371.24 | 1500 | 364.74 |
| RIV | 1 | 51 | 18 | 371.22 | 1500 | 364.72 |
| RIV | 1 | 51 | 19 | 371.19 | 1500 | 364.69 |
| RIV | 1 | 51 | 40 | 370.73 | 1000 | 364.23 |
| RIV | 1 | 51 | 41 | 370.71 | 1500 | 364.21 |
| RIV | 1 | 51 | 42 | 370.69 | 1500 | 364.19 |
| RIV | 1 | 51 | 43 | 370.66 | 1500 | 364.16 |
| RIV | 1 | 51 | 44 | 370.64 | 1500 | 364.14 |
| RIV | 1 | 51 | 45 | 370.62 | 1500 | 364.12 |
| RIV | 1 | 51 | 46 | 370.60 | 1500 | 364.10 |
| RIV | 1 | 51 | 47 | 370.58 | 1500 | 364.08 |
| RIV | 1 | 51 | 48 | 370.56 | 1500 | 364.06 |
| RIV | 1 | 52 | 5 | 371.50 | 1000 | 365.00 |
| RIV | 1 | 52 | 6 | 371.48 | 1500 | 364.98 |
| RIV | 1 | 52 | 7 | 371.46 | 1500 | 364.96 |
| RIV | 1 | 52 | 8 | 371.44 | 1500 | 364.94 |
| RIV | 1 | 52 | 9 | 371.41 | 1500 | 364.91 |
| RIV | 1 | 52 | 10 | 371.39 | 1500 | 364.89 |
| RIV | 1 | 52 | 11 | 371.37 | 1500 | 364.87 |
| RIV | 1 | 52 | 48 | 370.56 | 1000 | 364.06 |
| RIV | 1 | 52 | 49 | 370.53 | 1500 | 364.03 |
| RIV | 1 | 52 | 50 | 370.51 | 1500 | 364.01 |
| RIV | 1 | 52 | 51 | 370.49 | 1500 | 363.99 |
| RIV | 1 | 52 | 52 | 370.47 | 1500 | 363.97 |
| RIV | 1 | 52 | 53 | 370.45 | 1500 | 363.95 |
| RIV | 1 | 52 | 54 | 370.42 | 1500 | 363.92 |
| RIV | 1 | 53 | 1 | 371.59 | 1500 | 365.09 |
| RIV | 1 | 53 | 2 | 371.57 | 1500 | 365.07 |
| RIV | 1 | 53 | 3 | 371.54 | 1500 | 365.04 |
| RIV | 1 | 53 | 4 | 371.52 | 1500 | 365.02 |
| RIV | 1 | 53 | 5 | 371.50 | 1500 | 365.00 |

… (238 more rows in the original file)

## CF-GWM\_v2.1\_cells.csv

[Open the file](inputs/CF-GWM_v2.1_cells.csv) · CSV table, 737 KB

| layer | row | col | x\_ft | y\_ft | idomain | top\_ft | bot\_ft | k\_zone | kh\_ftd | kv\_ftd | eff\_porosity | rch\_zone |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 1 | 1 | 50 | 5550 | 0 | 376.7 | 363.5 |   |   |   |   |   |
| 1 | 1 | 2 | 150 | 5550 | 0 | 376.7 | 363.4 |   |   |   |   |   |
| 1 | 1 | 3 | 250 | 5550 | 0 | 376.7 | 363.2 |   |   |   |   |   |
| 1 | 1 | 4 | 350 | 5550 | 0 | 376.7 | 362.8 |   |   |   |   |   |
| 1 | 1 | 5 | 450 | 5550 | 0 | 376.7 | 362.5 |   |   |   |   |   |
| 1 | 1 | 6 | 550 | 5550 | 0 | 376.9 | 362.1 |   |   |   |   |   |
| 1 | 1 | 7 | 650 | 5550 | 0 | 377.3 | 361.8 |   |   |   |   |   |
| 1 | 1 | 8 | 750 | 5550 | 0 | 378.3 | 361.7 |   |   |   |   |   |
| 1 | 1 | 9 | 850 | 5550 | 1 | 379.5 | 361.4 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 10 | 950 | 5550 | 1 | 380.1 | 361.4 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 11 | 1050 | 5550 | 1 | 380.2 | 361.4 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 12 | 1150 | 5550 | 1 | 380.3 | 361.4 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 13 | 1250 | 5550 | 1 | 380.3 | 361.5 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 14 | 1350 | 5550 | 1 | 380.3 | 361.4 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 15 | 1450 | 5550 | 1 | 380.3 | 361.3 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 16 | 1550 | 5550 | 1 | 380.3 | 361.3 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 17 | 1650 | 5550 | 1 | 380.3 | 361.2 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 18 | 1750 | 5550 | 1 | 380.3 | 361.0 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 19 | 1850 | 5550 | 1 | 380.3 | 360.8 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 20 | 1950 | 5550 | 1 | 380.3 | 360.8 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 21 | 2050 | 5550 | 1 | 380.3 | 360.6 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 22 | 2150 | 5550 | 1 | 380.3 | 360.4 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 23 | 2250 | 5550 | 1 | 380.3 | 360.2 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 24 | 2350 | 5550 | 1 | 380.3 | 360.0 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 25 | 2450 | 5550 | 1 | 380.3 | 359.7 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 26 | 2550 | 5550 | 1 | 380.2 | 359.3 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 27 | 2650 | 5550 | 1 | 380.2 | 358.8 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 28 | 2750 | 5550 | 1 | 380.2 | 358.6 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 29 | 2850 | 5550 | 1 | 380.2 | 358.3 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 30 | 2950 | 5550 | 1 | 380.2 | 357.9 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 31 | 3050 | 5550 | 1 | 380.2 | 357.7 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 32 | 3150 | 5550 | 1 | 380.2 | 357.5 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 33 | 3250 | 5550 | 1 | 380.2 | 357.5 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 34 | 3350 | 5550 | 1 | 380.2 | 357.4 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 35 | 3450 | 5550 | 1 | 380.2 | 357.6 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 36 | 3550 | 5550 | 1 | 380.2 | 357.6 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 37 | 3650 | 5550 | 1 | 380.2 | 357.9 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 38 | 3750 | 5550 | 1 | 380.1 | 358.2 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 39 | 3850 | 5550 | 1 | 380.1 | 358.6 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 40 | 3950 | 5550 | 1 | 380.1 | 359.1 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 41 | 4050 | 5550 | 1 | 380.1 | 359.6 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 42 | 4150 | 5550 | 1 | 380.1 | 359.8 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 43 | 4250 | 5550 | 1 | 380.1 | 360.1 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 44 | 4350 | 5550 | 1 | 380.1 | 360.3 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 45 | 4450 | 5550 | 1 | 380.1 | 360.3 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 46 | 4550 | 5550 | 1 | 380.0 | 360.2 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 47 | 4650 | 5550 | 1 | 380.0 | 360.1 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 48 | 4750 | 5550 | 1 | 380.0 | 360.1 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 49 | 4850 | 5550 | 1 | 380.0 | 360.1 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 50 | 4950 | 5550 | 1 | 380.0 | 360.1 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 51 | 5050 | 5550 | 1 | 380.0 | 360.3 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 52 | 5150 | 5550 | 1 | 380.0 | 360.4 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 53 | 5250 | 5550 | 1 | 380.0 | 360.7 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 54 | 5350 | 5550 | 1 | 380.0 | 361.0 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 55 | 5450 | 5550 | 1 | 380.0 | 361.3 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 56 | 5550 | 5550 | 1 | 380.0 | 361.6 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 57 | 5650 | 5550 | 1 | 380.0 | 361.7 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 58 | 5750 | 5550 | 1 | 379.9 | 361.8 | 1 | 8 | 0.8 | 0.22 | 1 |
| 1 | 1 | 59 | 5850 | 5550 | 1 | 379.9 | 361.9 | 1 | 8 | 0.8 | 0.22 | 1 |

… (15,621 more rows in the original file)

## Pumping\_Plans\_and\_Well\_Data.xlsx

[Open the file](inputs/Pumping_Plans_and_Well_Data.xlsx) · Excel workbook, 11 KB

**Sheet: Pumping plans**

| Well pumping plans for wellfield expansion |   |   |   |   |   |
|---|---|---|---|---|---|
| Water Utilities Department, revised January 22, 2026 |   |   |   |   |   |
| Plan | Description | Well 3 (gpm) | Well 5 (gpm) | Well 7 (gpm) | Total (gpm) |
| A | No change. Hold 2025 average rates. | 65 | 80 | 50 | 195 |
| B | Full increase at Well 5. | 65 | 180 | 50 | 295 |
| C | Full increase at Well 7. Well 5 stays at its current rate. | 65 | 80 | 150 | 295 |
| D | Well 5 off. Well 7 carries its rate and the increase. | 65 | 0 | 230 | 295 |
| Rates are annual averages and are held constant for the whole forecast. |   |   |   |   |   |
| All plans run at Plan A rates from January 1 through June 30, 2026. Plan rates start July 1, 2026 and hold through December 31, 2055. |   |   |   |   |   |
| All three wells discharge to the Ferry Road ground storage tank. EP-001 is the tank outlet and the only entry point. |   |   |   |   |   |
| No treatment for volatile organics is installed. |   |   |   |   |   |

**Sheet: 2025 production**

| Monthly well production, calendar year 2025 (million gallons) |   |   |   |   |
|---|---|---|---|---|
| Month | Well 3 | Well 5 | Well 7 | Wellfield |
| 2025-01-01 | 2.331 | 2.883 | 1.867 | 7.081 |
| 2025-02-01 | 2.128 | 2.842 | 1.745 | 6.715 |
| 2025-03-01 | 2.537 | 3.186 | 1.902 | 7.625 |
| 2025-04-01 | 2.638 | 3.101 | 2.015 | 7.754 |
| 2025-05-01 | 2.983 | 3.594 | 2.198 | 8.775 |
| 2025-06-01 | 3.152 | 3.79 | 2.432 | 9.374 |
| 2025-07-01 | 3.576 | 4.431 | 2.726 | 10.733 |
| 2025-08-01 | 3.697 | 4.625 | 2.931 | 11.253 |
| 2025-09-01 | 3.231 | 3.868 | 2.462 | 9.561 |
| 2025-10-01 | 2.959 | 3.579 | 2.192 | 8.73 |
| 2025-11-01 | 2.544 | 3.132 | 1.911 | 7.587 |
| 2025-12-01 | 2.388 | 3.017 | 1.899 | 7.304 |
| 2025 total | 34.164 | 42.048 | 26.28 | 102.492 |
| Average (gpm) | 65 | 80 | 50 | 195 |
| Source: SCADA totalizers, reconciled to monthly operating reports. |   |   |   |   |

**Sheet: Well data**

| Supply well construction |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Well | Easting (ft) | Northing (ft) | Model x (ft) | Model y (ft) | Model row | Model col | Ground elev. (ft NAVD88) | Year drilled | Casing (in) | Screen top (ft bgs) | Screen bottom (ft bgs) | Model layers screened | Pump | Tested capacity (gpm) |
| Well 3 | 2539050 | 6914850 | 650 | 1650 | 40 | 7 | 391.4 | 1968 | 12 | 45 | 77 | 3 and 4 | Submersible, 25 hp | 120 |
| Well 5 | 2542240 | 6915060 | 3840 | 1860 | 38 | 39 | 390.2 | 1987 | 16 | 41 | 81 | 3 and 4 | Submersible, 40 hp | 220 |
| Well 7 | 2544550 | 6915450 | 6150 | 2250 | 34 | 62 | 393.9 | 2006 | 16 | 46 | 77 | 3 and 4 | Submersible, 50 hp | 260 |
| bgs = below ground surface. Coordinates NAD83 State Plane, Texas North Central, US survey feet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

## TCE\_Sampling\_Nov2025.xlsx

[Open the file](inputs/TCE_Sampling_Nov2025.xlsx) · Excel workbook, 13 KB

**Sheet: Nov 2025 results**

| Groundwater results, November 10 to 13, 2025 (ug/L, EPA 8260D) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Former Halvorsen Plating &amp; Tool, semiannual event |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sample ID | Location | Type | Model layer | Model row | Model col | Easting (ft) | Northing (ft) | Sampled | TCE | Q | cis-1,2-DCE | Q | Vinyl chloride | Q |
| CF2511-001 | MW-1S | N | 1 | 12 | 23 | 2540630 | 6917660 | 2025-11-10 | 62 |   | 5.4 |   | 0.5 | U |
| CF2511-002 | MW-1D | N | 4 | 12 | 23 | 2540630 | 6917660 | 2025-11-10 | 3.5 |   | 0.26 | J | 0.5 | U |
| CF2511-003 | MW-2S | N | 1 | 15 | 23 | 2540670 | 6917320 | 2025-11-10 | 4290 |   | 287 |   | 3.4 |   |
| CF2511-004 | MW-2M | N | 2 | 15 | 23 | 2540670 | 6917320 | 2025-11-10 | 2480 |   | 333 |   | 2 |   |
| CF2511-005 | MW-2I | N | 3 | 15 | 23 | 2540670 | 6917320 | 2025-11-10 | 536 |   | 83 |   | 0.43 | J |
| CF2511-006 | MW-2D | N | 4 | 15 | 23 | 2540670 | 6917320 | 2025-11-10 | 84 |   | 8.1 |   | 0.5 | U |
| CF2511-007 | MW-3S | N | 1 | 20 | 24 | 2540740 | 6916840 | 2025-11-10 | 59 |   | 7.3 |   | 0.5 | U |
| CF2511-008 | MW-3M | N | 2 | 20 | 24 | 2540740 | 6916840 | 2025-11-10 | 157 |   | 19 |   | 0.5 | U |
| CF2511-009 | MW-3I | N | 3 | 20 | 24 | 2540740 | 6916840 | 2025-11-11 | 417 |   | 41 |   | 0.33 | J |
| CF2511-010 | MW-3D | N | 4 | 20 | 24 | 2540740 | 6916840 | 2025-11-11 | 196 |   | 17 |   | 0.5 | U |
| CF2511-011 | MW-3D | FD | 4 | 20 | 24 | 2540740 | 6916840 | 2025-11-11 | 204 |   | 12 |   | 0.5 | U |
| CF2511-012 | MW-4S | N | 1 | 23 | 21 | 2540440 | 6916570 | 2025-11-11 | 1.2 |   | 0.5 | U | 0.5 | U |
| CF2511-013 | MW-4I | N | 3 | 23 | 21 | 2540440 | 6916570 | 2025-11-11 | 75 |   | 8.1 |   | 0.5 | U |
| CF2511-014 | MW-4D | N | 4 | 23 | 21 | 2540440 | 6916570 | 2025-11-11 | 99 |   | 23 |   | 0.5 | U |
| CF2511-015 | MW-5I | N | 3 | 23 | 27 | 2541060 | 6916530 | 2025-11-11 | 1.8 |   | 0.5 | U | 0.5 | U |
| CF2511-016 | MW-5D | N | 4 | 23 | 27 | 2541060 | 6916530 | 2025-11-11 | 3 |   | 0.23 | J | 0.5 | U |
| CF2511-017 | MW-6S | N | 1 | 27 | 24 | 2540730 | 6916160 | 2025-11-11 | 2.8 |   | 0.5 | U | 0.5 | U |
| CF2511-018 | MW-6I | N | 3 | 27 | 24 | 2540730 | 6916160 | 2025-11-12 | 69 |   | 12 |   | 0.5 | U |
| CF2511-019 | MW-6D | N | 4 | 27 | 24 | 2540730 | 6916160 | 2025-11-12 | 155 |   | 15 |   | 0.5 | U |
| CF2511-020 | MW-7I | N | 3 | 33 | 25 | 2540850 | 6915540 | 2025-11-12 | 17 |   | 1.9 |   | 0.5 | U |
| CF2511-021 | MW-7D | N | 4 | 33 | 25 | 2540850 | 6915540 | 2025-11-12 | 53 |   | 5.2 |   | 0.5 | U |
| CF2511-022 | MW-7D | FD | 4 | 33 | 25 | 2540850 | 6915540 | 2025-11-12 | 51 |   | 5.9 |   | 0.5 | U |
| CF2511-023 | MW-8I | N | 3 | 31 | 18 | 2540160 | 6915770 | 2025-11-12 | 2.4 |   | 0.5 | U | 0.5 | U |
| CF2511-024 | MW-8D | N | 4 | 31 | 18 | 2540160 | 6915770 | 2025-11-12 | 4 |   | 0.56 |   | 0.5 | U |
| CF2511-025 | MW-9D | N | 4 | 34 | 30 | 2541330 | 6915440 | 2025-11-12 | 0.27 | J | 0.5 | U | 0.5 | U |
| CF2511-026 | MW-10I | N | 3 | 40 | 23 | 2540650 | 6914840 | 2025-11-12 | 8.1 |   | 0.5 |   | 0.5 | U |
| CF2511-027 | MW-10D | N | 4 | 40 | 23 | 2540650 | 6914840 | 2025-11-13 | 24 |   | 2.1 |   | 0.5 | U |
| CF2511-028 | MW-11D | N | 4 | 39 | 34 | 2541740 | 6914960 | 2025-11-13 | 0.5 | U | 0.5 | U | 0.5 | U |
| CF2511-029 | MW-12I | N | 3 | 39 | 15 | 2539830 | 6914940 | 2025-11-13 | 1.1 |   | 0.5 | U | 0.5 | U |
| CF2511-030 | MW-12D | N | 4 | 39 | 15 | 2539830 | 6914940 | 2025-11-13 | 3.5 |   | 0.17 | J | 0.5 | U |
| CF2511-031 | MW-12D | FD | 4 | 39 | 15 | 2539830 | 6914940 | 2025-11-13 | 3.7 |   | 0.3 | J | 0.5 | U |
| CF2511-032 | MW-13D | N | 4 | 30 | 50 | 2543360 | 6915860 | 2025-11-13 | 0.5 | U | 0.5 | U | 0.5 | U |
| CF2511-033 | MW-14S | N | 1 | 16 | 40 | 2542350 | 6917230 | 2025-11-13 | 0.5 | U | 0.5 | U | 0.5 | U |
| CF2511-034 | MW-14D | N | 4 | 16 | 40 | 2542350 | 6917230 | 2025-11-13 | 0.5 | U | 0.5 | U | 0.5 | U |
| CF2511-035 | MW-15D | N | 4 | 46 | 19 | 2540240 | 6914260 | 2025-11-13 | 6.4 |   | 0.29 | J | 0.5 | U |
| CF2511-036 | Well 3 | N | 3-4 | 40 | 7 | 2539050 | 6914850 | 2025-11-13 | 0.5 | U | 0.5 | U | 0.5 | U |
| CF2511-037 | Well 5 | N | 3-4 | 38 | 39 | 2542240 | 6915060 | 2025-11-13 | 0.5 | U | 0.5 | U | 0.5 | U |
| CF2511-038 | Well 7 | N | 3-4 | 34 | 62 | 2544550 | 6915450 | 2025-11-13 | 0.5 | U | 0.5 | U | 0.5 | U |
| Type: N = normal sample, FD = field duplicate. Q: U = not detected at the reporting limit shown, J = estimated, below the 0.5 ug/L reporting limit. Method detection limit for TCE is 0.17 ug/L. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Supply wells were sampled at the wellhead tap. Samples collected by Tyrone Mills, Water Utilities. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Plume file notes**

| How TCE\_plume\_Nov2025\_by\_cell.csv was made |   |
|---|---|
| Item | Detail |
| Purpose | Starting TCE concentration for transport runs on the CF-GWM v2.1 grid, dissolved phase, ug/L. |
| Data used | November 2025 normal samples (first sheet). Field duplicates were not used. U results were set to 0.05 ug/L. |
| Method | Log concentration interpolated by layer with a trend along groundwater flow, then sampled at cell centers. |
| Cells not listed | Concentration is zero. Values under 0.1 ug/L were dropped. |
| Start date | Use as the condition on January 1, 2026. |
| Prepared | Brazos Terrace Geosciences, December 2025 |

**Sheet: Source area**

| Continuing source at the former degreaser pad |   |
|---|---|
| Item | Value |
| Location | Layer 1, rows 14 and 15, columns 22 to 24 (six cells) |
| TCE in recharge through the pad (ug/L) | 3900 |
| Recharge rate at the pad (in/yr) | 2 |
| Duration | Constant for the whole forecast. No further soil removal is planned. |
| Basis | Leachate tests on eight soil borings, August 2025. The remaining impacted soil is under the building slab. |

## TCE\_plume\_Nov2025\_by\_cell.csv

[Open the file](inputs/TCE_plume_Nov2025_by_cell.csv) · CSV table, 27 KB

| layer | row | col | tce\_ug\_L |
|---|---|---|---|
| 1 | 9 | 22 | 0.1 |
| 1 | 9 | 23 | 0.2 |
| 1 | 9 | 24 | 0.2 |
| 1 | 9 | 25 | 0.1 |
| 1 | 10 | 21 | 0.1 |
| 1 | 10 | 22 | 1.2 |
| 1 | 10 | 23 | 1.3 |
| 1 | 10 | 24 | 1.3 |
| 1 | 10 | 25 | 0.4 |
| 1 | 10 | 26 | 0.1 |
| 1 | 11 | 20 | 0.1 |
| 1 | 11 | 21 | 1 |
| 1 | 11 | 22 | 8.6 |
| 1 | 11 | 23 | 9.6 |
| 1 | 11 | 24 | 9.1 |
| 1 | 11 | 25 | 2.9 |
| 1 | 11 | 26 | 0.6 |
| 1 | 11 | 27 | 0.1 |
| 1 | 12 | 20 | 0.5 |
| 1 | 12 | 21 | 6 |
| 1 | 12 | 22 | 57 |
| 1 | 12 | 23 | 62 |
| 1 | 12 | 24 | 60 |
| 1 | 12 | 25 | 17 |
| 1 | 12 | 26 | 2.8 |
| 1 | 12 | 27 | 0.3 |
| 1 | 13 | 19 | 0.1 |
| 1 | 13 | 20 | 2.1 |
| 1 | 13 | 21 | 29 |
| 1 | 13 | 22 | 322 |
| 1 | 13 | 23 | 347 |
| 1 | 13 | 24 | 334 |
| 1 | 13 | 25 | 75 |
| 1 | 13 | 26 | 9.3 |
| 1 | 13 | 27 | 0.8 |
| 1 | 13 | 28 | 0.1 |
| 1 | 14 | 19 | 0.3 |
| 1 | 14 | 20 | 5.6 |
| 1 | 14 | 21 | 92 |
| 1 | 14 | 22 | 1647 |
| 1 | 14 | 23 | 1731 |
| 1 | 14 | 24 | 1548 |
| 1 | 14 | 25 | 215 |
| 1 | 14 | 26 | 18 |
| 1 | 14 | 27 | 1.1 |
| 1 | 15 | 19 | 0.2 |
| 1 | 15 | 20 | 5.9 |
| 1 | 15 | 21 | 204 |
| 1 | 15 | 22 | 4111 |
| 1 | 15 | 23 | 4271 |
| 1 | 15 | 24 | 3330 |
| 1 | 15 | 25 | 220 |
| 1 | 15 | 26 | 13 |
| 1 | 15 | 27 | 0.6 |
| 1 | 16 | 19 | 0.1 |
| 1 | 16 | 20 | 6.8 |
| 1 | 16 | 21 | 262 |
| 1 | 16 | 22 | 3620 |
| 1 | 16 | 23 | 3839 |

… (2,109 more rows in the original file)

## Wellfield\_Site\_Map.pdf

[Open the file](inputs/Wellfield_Site_Map.pdf) · PDF, 35 KB

```
2,538,400
2,539,400
2,540,400
2,541,400
2,542,400
2,543,400
2,544,400
2,545,400
Easting (ft)
6,914,200
6,915,200
6,916,200
6,917,200
6,918,200
Northing (ft)
Trinity River (flows east)
Former Halvorsen Plating & Tool
Former degreaser pad
FM 1389 Spur
Ferry Road
Ferry Road GST / EP-001
Well 3
Well 5
Well 7
MW-1
MW-2
MW-3
MW-4
MW-5
MW-6
MW-7
MW-8
MW-9
MW-10
MW-11
MW-12
MW-13
MW-14
MW-15
N
1,000 ft
City of Cedar Ferry Wellfield: Wells, Monitoring Network and November 2025 TCE in Basal Gravel
5
50
100
Red contours: TCE in layer 4 (basal sand and gravel), ug/L, November 2025. Frame matches the CF-GWM v2.1 grid extent.
NAD83 State Plane, Texas North Central, US survey feet. Drawn January 2026.
```
