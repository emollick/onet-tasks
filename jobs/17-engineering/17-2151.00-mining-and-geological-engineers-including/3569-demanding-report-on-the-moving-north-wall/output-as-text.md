# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## North\_Wall\_calculations.xlsx

[Open the file](output/North_Wall_calculations.xlsx) · Excel workbook, 407 KB

**Sheet: README**

| North Wall, Stirling Hill Quarry: calculations behind the report of September 18, 2026 |   |   |
|---|---|---|
| How to use it |   |   |
| Yellow cells with blue type are inputs. Blue type with no fill is raw data copied from the files Duane sent. Black is formula. |   |   |
| Change an input on Inputs, or the water levels and friction at the top of Stability. Results, options and checks update. |   |   |
| Units are feet, inches, short tons and psi. All positions and bearings are on the mine grid unless a column says otherwise. |   |   |
| H0 means the VWP-1 level where movement picks up, about EL 113. It is worked out on Movement. If you change the planes or the wall, the comparison values on Checks no longer apply. |   |   |
| Sheet | What it does | Report section |
| Inputs | Every assumption, with source | all |
| Orientation | Puts mapping, boreholes, scratches and DXF on the mine grid; finds the slide line | 4 |
| DXF\_traces | Raw points for the plane fits | 4 |
| Mapping | June window mapping with grid bearings and joint sets | 4 |
| Prisms\_raw | All readings, May 18 correction, movement along the line | 4 |
| Prism\_summary | Direction and size of movement by prism; NP-08 jumps | 4, 5 |
| Movement | Rate between readings against water and blasting | 5 |
| Water | VWP levels, OW-3 link, SP-1 check | 5 |
| Blasts | Blast log, vibration fit, charge limits | 5, 7 |
| Rain\_cracks | Raw rain and crack pins | 5 |
| Forecast | Winter movement with no drains | 6 |
| Stability | Factor of safety, 22 cases | 6 |
| Slices | The slices behind Stability | 6 |
| Bolts | Bar-by-bar reach | 8 |
| Drains | Hole layout, cost, acceptance levels | 8 |
| Options | Comparison, and the size of a permanent fix | 8 |
| Runout | Keep-out distance | 2, 7 |
| Kiln | Stone supply dates | 7 |
| Triggers | Pull-out numbers | 3 |
| Checks | Independent checks | all |
| Key results (live) |   |   |
| Moving block (cu yd) | 16225.2 |   |
| Weight (tons) | 36798.7 |   |
| Moved since Jan 12 (in) | 13.4081 |   |
| FS today | 1.1182 |   |
| FS at April peak | 0.9708 |   |
| Water level where it speeds up (VWP-1, EL) | 113.132 |   |
| Drain cost, first round | 105315 |   |
| Latest 4N-1 first shot | 2026-10-31 |   |
| Latest 4N-4 first shot | 2026-11-22 |   |
| Checks | ALL OK |   |
| Not in this workbook: run-out modelling in 3D, design of a permanent fix, and any data after September 11, 2026. |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Change the yellow cells only. Everything else in the workbook recalculates from here and from the raw data sheets. |   |   |   |
| Input | Value | Unit | Source or reason |
| Bearings |   |   |   |
| Local declination (west) | 15.2 | deg | Face mapping workbook, header note. Brunton needle was set at zero. |
| Mine grid north, east of true north | 21.5 | deg | Ground Control Plan rev 3, section 4 |
| Sliding surfaces, mine grid (fitted to August DXF traces, see Orientation) |   |   |   |
| Dike contact, dip | 51.9 | deg | Plane fit to 36 DXF points |
| Dike contact, dip direction | 125.1 | deg | Plane fit to 36 DXF points, mine grid |
| Gouge seam, dip | 49.1 | deg | Plane fit to 36 DXF points |
| Gouge seam, dip direction | 238 | deg | Plane fit to 36 DXF points, mine grid |
| Daylight point on Level 3 face, easting | 5435.1 | ft | Where the two fitted planes and the face meet. L. Li saw the wet streak at Sta 4+35, EL 27 |
| Daylight point, northing | 8135.7 | ft | As above |
| Daylight point, elevation | 27 | ft | As above |
| Wall geometry (averages of the August DXF lines) |   |   |   |
| Level 3 toe, northing | 8133.6 | ft | DXF layer TOE |
| Level 2 berm edge, northing | 8142.4 | ft | DXF layer CREST |
| Level 2 toe, northing | 8162.3 | ft | DXF layer TOE |
| Level 1 berm edge, northing | 8171.2 | ft | DXF layer CREST |
| Level 1 toe, northing | 8191.2 | ft | DXF layer TOE |
| Crest, northing | 8200.1 | ft | DXF layer CREST |
| Tension crack TC-1, northing (back of block) | 8246 | ft | DXF layer CRACK. Assumed vertical down to the sliding line |
| Level 3 floor | 15 | ft EL | DXF |
| Level 2 berm | 65 | ft EL | DXF |
| Level 1 berm | 115 | ft EL | DXF |
| Crest | 165 | ft EL | DXF |
| Rock and strength |   |   |   |
| Unit weight, marble | 168 | pcf | Lab report 26-1137 |
| Unit weight, water | 62.4 | pcf |   |
| Residual friction, dike contact | 31 | deg | Lab DS-1 and DS-4. Residual, because the block has already slid about 18 in |
| Residual friction, gouge seam | 32 | deg | Lab DS-2 and DS-3 |
| Residual cohesion, both surfaces | 0 | psi | Lab report 26-1137 |
| Peak friction, dike contact | 35 | deg | Lab. Used only to test Kestrel's inputs |
| Peak friction, gouge seam | 36 | deg | Lab |
| Peak cohesion | 1.9 | psi | Lab average |
| Water |   |   |   |
| Feet of water per psi | 2.307 | ft/psi | Conversion (144/62.4 = 2.308) |
| VWP-1 tip | 88.6 | ft EL | Borehole log BH-26-01. On the dike contact |
| VWP-2 tip | 90.7 | ft EL | Borehole log BH-26-02. On the gouge seam |
| VWP-1 northing | 8212 | ft | Borehole log |
| VWP-2 northing | 8206 | ft | Borehole log |
| OW-3 measuring point | 220.4 | ft EL | OW-3 sheet |
| OW-3 northing | 8512 | ft | OW-3 sheet |
| SP-1 bottom (165.0 less 43.5 ft) | 121.5 | ft EL | SP-1 sheet |
| Drain target at VWP-1, wettest time | 105 | ft EL | Our target: about the July to August 2026 level |
| Drain target at back of block (TC-1), wettest time | 133 | ft EL | Our target: OW-3 level that goes with VWP-1 at EL 105 |
| Extra rise for a June-size storm on an April peak | 7.8 | ft | VWP-1 rise June 9 to 15, 2026 |
| Ground Control Plan limits |   |   |   |
| Minimum factor of safety, multi-bench slope over people | 1.3 |   | GCP rev 3, section 3 |
| Crest vibration limit | 2 | in/s | GCP rev 3, section 5 |
| Bolts (Atlantic 2291) |   |   |   |
| Bars | 42 | ea | Proposal |
| Yield load | 59 | kips | Proposal |
| Bar length | 20 | ft | Proposal |
| Angle below horizontal | 15 | deg | Proposal |
| Anchorage needed past the sliding surface | 5 | ft | Kestrel letter, section 3 |
| Middle of bolt rows, easting | 5440 | ft | Middle of Sta 3+40 to 5+40; proposal gives no start stations |
| Proposal price | 183400 | \$ | Proposal |
| Drains (Atlantic 2291, other rates) |   |   |   |
| Drilling and casing | 41 | \$/ft | Proposal |

… (28 more rows in the original file)

**Sheet: Orientation**

| Orientation: every reading put on the mine grid |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Grid bearing = magnetic - declination - grid rotation. True-north readings (televiewer) need only the grid rotation. |   |   |   |   |   |   |   |
| A. Plane fit to the DXF traces (least squares, z = a\*E + b\*N + c; points on DXF\_traces) |   |   |   |   |   |   |   |
| Plane | a (E) | b (N) | Dip | Dip direction (grid) | Input dip | Input dip direction | Check |
| Dike contact | -1.0443 | 0.7351 | 51.9386 | 125.143 | 51.9 | 125.1 | OK, within 1 to 1.5 deg |
| Gouge seam | 0.977 | 0.6115 | 49.054 | 237.958 | 49.1 | 238 | OK, within 1 to 1.5 deg |
| B. Line where the two surfaces meet |   |   |   |   |   |   |   |
| Vector | East | North | Up |   |   |   |   |
| Dike contact unit normal | 0.6438 | -0.4525 | 0.617 |   |   |   |   |
| Gouge seam unit normal | -0.641 | -0.4005 | 0.6547 |   |   |   |   |
| Cross product | -0.0491 | -0.8171 | -0.5479 | 0.985 |   |   |   |
| Line, pointing down the slide | -0.0499 | -0.8295 | -0.5563 |   |   |   |   |
| Trend of line (grid) | 183.44 |   |   |   |   |   |   |
| Plunge of line | 33.7983 |   |   |   |   |   |   |
| Rise of line per foot north | 0.6706 |   |   |   |   |   |   |
| C. All independent readings, converted |   |   |   |   |   |   |   |
| Reading | Dip or plunge | Direction as read | Read from | Direction (grid) | Compare with | Difference (deg) | Source |
| Dike contact, W3 (L1) | 53 | 163 | magnetic | 126.3 | 125.1 | 1.2 | Mapping no. 41 |
| Dike contact, W6 (L2) | 51 | 161 | magnetic | 124.3 | 125.1 | -0.8 | Mapping no. 105 |
| Dike contact, W9 (L3) | 52 | 160 | magnetic | 123.3 | 125.1 | -1.8 | Mapping no. 161 |
| Dike contact, BH-26-01 76.7 ft | 52 | 147 | true | 125.5 | 125.1 | 0.4 | Televiewer |
| Dike contact, BH-26-02 108.4 ft | 52 | 145 | true | 123.5 | 125.1 | -1.6 | Televiewer |
| Gouge seam, W7 (L2) | 48 | 276 | magnetic | 239.3 | 238 | 1.3 | Mapping no. 108 |
| Gouge seam, W9 (L3) | 50 | 274 | magnetic | 237.3 | 238 | -0.7 | Mapping no. 178 |
| Gouge seam, BH-26-01 96.3 ft | 49 | 260 | true | 238.5 | 238 | 0.5 | Televiewer |
| Gouge seam, BH-26-02 74.6 ft | 50 | 258 | true | 236.5 | 238 | -1.5 | Televiewer |
| Scratches on seam, L3 Sta 4+47 | 33 | 221 | magnetic | 184.3 | 183.44 | 0.8599 | L. Li notes |
| Scratches on seam, L2 | 35 | 219 | magnetic | 182.3 | 183.44 | -1.1401 | L. Li notes |
| Scratches on dike contact, L3 Sta 4+23 | 34 | 222 | magnetic | 185.3 | 183.44 | 1.8599 | L. Li notes |
| J3 mean, as Kestrel used it | 35 | 185 | magnetic | 148.3 | 183.44 | -35.1401 | Kestrel letter. Compared 185 magnetic with 183 grid |
| J3 mean, from Mapping sheet | 34.7735 | 184.697 | magnetic | 147.997 | 183.44 | -35.4427 | Our set average |
| The contact, the seam and the scratches agree with the line to about 2 deg. J3 is about 35 deg off the line once it is on the same grid. |   |   |   |   |   |   |   |
| D. Planes checked against the two boreholes (the planes were not fitted to these) |   |   |   |   |   |   |   |
| Hole and surface | Collar E | Collar N | Collar EL | Logged depth (ft) | Depth from plane (ft) | Difference (ft) |   |
| BH-26-01, dike contact | 5430 | 8212 | 165 | 76.7 | 76.7253 | 0.0253 |   |
| BH-26-01, gouge seam | 5430 | 8212 | 165 | 96.3 | 96.316 | 0.016 |   |
| BH-26-02, gouge seam | 5456 | 8206 | 165 | 74.6 | 74.5322 | -0.0678 |   |
| BH-26-02, dike contact | 5456 | 8206 | 165 | 108.4 | 108.254 | -0.1456 |   |

**Sheet: DXF\_traces**

| Dike contact and gouge seam traces from NWall\_asbuilt\_2026-08.dxf |   |   |   |
|---|---|---|---|
| Vertices of the 3D lines on layers GEOL-DIKE-CONTACT and GEOL-SEAM, mine grid, feet. |   |   |   |
| Surface | Easting | Northing | Elevation |
| Dike contact | 5398.98 | 8271.86 | 164.92 |
| Dike contact | 5392.33 | 8262.85 | 164.82 |
| Dike contact | 5386.25 | 8254.04 | 165.08 |
| Dike contact | 5380.3 | 8245.07 | 164.53 |
| Dike contact | 5373.09 | 8235.88 | 165.48 |
| Dike contact | 5367.16 | 8227.08 | 165.17 |
| Dike contact | 5361.06 | 8218.09 | 164.93 |
| Dike contact | 5354.76 | 8209.04 | 164.85 |
| Dike contact | 5347.98 | 8200.1 | 164.79 |
| Dike contact | 5348.21 | 8200.07 | 164.87 |
| Dike contact | 5355.77 | 8198.75 | 156.65 |
| Dike contact | 5362.11 | 8196.88 | 148.45 |
| Dike contact | 5369.19 | 8195.49 | 140.03 |
| Dike contact | 5376.16 | 8193.88 | 132.1 |
| Dike contact | 5383.13 | 8192.6 | 123.38 |
| Dike contact | 5376.35 | 8170.99 | 115.1 |
| Dike contact | 5386.37 | 8185.97 | 114.87 |
| Dike contact | 5383.08 | 8181.07 | 114.91 |
| Dike contact | 5379.52 | 8176.04 | 114.89 |
| Dike contact | 5375.78 | 8171.32 | 115.14 |
| Dike contact | 5375.52 | 8171.16 | 114.45 |
| Dike contact | 5382.4 | 8169.82 | 106.41 |
| Dike contact | 5390.04 | 8168.39 | 98.57 |
| Dike contact | 5396.67 | 8166.63 | 89.9 |
| Dike contact | 5403.89 | 8165.32 | 81.67 |
| Dike contact | 5410.91 | 8163.76 | 73.29 |
| Dike contact | 5403.4 | 8142.39 | 65.46 |
| Dike contact | 5414.52 | 8157.45 | 64.9 |
| Dike contact | 5410.49 | 8152.3 | 64.89 |
| Dike contact | 5407.45 | 8147.49 | 64.9 |
| Dike contact | 5403.3 | 8142.52 | 65.08 |
| Dike contact | 5403.06 | 8142.26 | 65.07 |
| Dike contact | 5410.26 | 8140.89 | 56.47 |
| Dike contact | 5417.13 | 8139.43 | 48.22 |
| Dike contact | 5423.92 | 8137.73 | 40.07 |
| Dike contact | 5431.05 | 8136.68 | 31.75 |
| Gouge seam | 5507.5 | 8245.88 | 164.73 |
| Gouge seam | 5510.99 | 8240.28 | 164.91 |
| Gouge seam | 5514.31 | 8234.42 | 165.1 |
| Gouge seam | 5518.23 | 8228.77 | 164.93 |
| Gouge seam | 5520.95 | 8223.09 | 165.38 |
| Gouge seam | 5525.91 | 8217.16 | 164.99 |
| Gouge seam | 5528.93 | 8211.47 | 164.92 |
| Gouge seam | 5532.81 | 8205.73 | 164.94 |
| Gouge seam | 5535.86 | 8199.9 | 165.08 |
| Gouge seam | 5535.98 | 8199.87 | 165.17 |
| Gouge seam | 5528.96 | 8198.77 | 156.52 |
| Gouge seam | 5521.44 | 8197.02 | 148.33 |
| Gouge seam | 5513.46 | 8195.57 | 139.98 |
| Gouge seam | 5505.73 | 8194.15 | 131.94 |
| Gouge seam | 5498.68 | 8192.76 | 123.55 |
| Gouge seam | 5502.95 | 8171.34 | 115 |
| Gouge seam | 5493.43 | 8186.18 | 115.06 |
| Gouge seam | 5496.26 | 8181.27 | 115.15 |
| Gouge seam | 5499.91 | 8176.15 | 115.17 |
| Gouge seam | 5503.36 | 8171.16 | 115.2 |
| Gouge seam | 5503.13 | 8171.2 | 114.81 |

… (15 more rows in the original file)

**Sheet: Mapping**

| June 2026 window mapping, converted to mine grid |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Sets: JN with dip 63 deg or less and magnetic dip direction under 175, or dip over 44, = J1; JN with dip 64+ = J2; the flat set = J3. Set column is typed and can be edited. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Window | Level | Station | Type | Dip | Dip dir (mag) | Trace (ft) | Ends | Infill | JRC | Water | Dip dir (grid) | Set |   |   |
| 1 | W1 | L1 | 120.4 | FOL | 54 | 272 | 12.1 | R/J | clean | 8 | dry | 235.3 | FOL | Set | Mean dip |
| 2 | W1 | L1 | 126.2 | FOL | 49 | 287 | 12.5 | R/R | iron stain | 12 | dry | 250.3 | FOL | J1 | 52.2829 |
| 3 | W1 | L1 | 133.3 | FOL | 53 | 258 | 18.1 | J/J | iron stain | 8 | damp | 221.3 | FOL | J2 | 79.2688 |
| 4 | W1 | L1 | 137 | JN | 32 | 203 | 5.5 | R/R | tight calcite | 10 | dry | 166.3 | J3 | J3 | 34.7735 |
| 5 | W1 | L1 | 137.5 | JN | 89 | 32 | 6.4 | R/R | clean | 10 | dry | 355.3 | J2 | FOL | 48.9878 |
| 6 | W1 | L1 | 138.4 | JN | 35 | 188 | 6 | R/R | clean | 14 | dry | 151.3 | J3 |   |   |
| 7 | W1 | L1 | 138.8 | JN | 52 | 160 | 4.2 | R/R | iron stain | 10 | dry | 123.3 | J1 | J3 average trace (ft) |   |
| 8 | W1 | L1 | 141.1 | FOL | 53 | 272 | 3.8 | R/J | clean | 6 | dry | 235.3 | FOL | J3 with no wet or clay infill |   |
| 9 | W1 | L1 | 144 | JN | 55 | 157 | 4.1 | R/J | clean | 8 | dry | 120.3 | J1 | Longest J3 is shorter than one bench (50 ft). It cannot carry a slab 180 ft long. |   |
| 10 | W1 | L1 | 145.8 | JN | 31 | 188 | 2.5 | R/R | clean | 14 | dry | 151.3 | J3 |   |   |
| 11 | W1 | L1 | 146.6 | JN | 50 | 158 | 16.8 | R/R | iron stain | 10 | dry | 121.3 | J1 |   |   |
| 12 | W1 | L1 | 147.3 | FOL | 46 | 279 | 4.8 | R/R | clean | 6 | dry | 242.3 | FOL |   |   |
| 13 | W1 | L1 | 147.9 | JN | 77 | 43 | 13.2 | R/J | clean | 6 | dry | 6.3 | J2 |   |   |
| 14 | W1 | L1 | 148 | JN | 32 | 201 | 3.7 | R/R | clean | 14 | damp | 164.3 | J3 |   |   |
| 15 | W1 | L1 | 148.4 | FOL | 45 | 279 | 7.6 | R/O | calcite | 8 | damp | 242.3 | FOL |   |   |
| 16 | W2 | L1 | 253.8 | FOL | 45 | 280 | 3.9 | R/R | clean | 12 | damp | 243.3 | FOL |   |   |
| 17 | W2 | L1 | 254.1 | FOL | 42 | 267 | 9.3 | J/J | calcite | 6 | dry | 230.3 | FOL |   |   |
| 18 | W2 | L1 | 256.2 | FOL | 50 | 273 | 3.7 | R/R | clean | 8 | damp | 236.3 | FOL |   |   |
| 19 | W2 | L1 | 257.5 | JN | 52 | 163 | 5.7 | R/J | clean | 10 | dry | 126.3 | J1 |   |   |
| 20 | W2 | L1 | 259.2 | FOL | 56 | 266 | 6.3 | R/R | calcite | 6 | damp | 229.3 | FOL |   |   |
| 21 | W2 | L1 | 263 | JN | 33 | 187 | 4.6 | R/J | tight calcite | 12 | damp | 150.3 | J3 |   |   |
| 22 | W2 | L1 | 267.9 | JN | 47 | 162 | 8 | R/R | calcite | 6 | dry | 125.3 | J1 |   |   |
| 23 | W2 | L1 | 269.7 | JN | 89 | 34 | 10.3 | R/O | calcite | 10 | damp | 357.3 | J2 |   |   |
| 24 | W2 | L1 | 271.7 | JN | 48 | 159 | 6.6 | R/R | calcite | 12 | dry | 122.3 | J1 |   |   |
| 25 | W2 | L1 | 272.7 | JN | 35 | 178 | 7.5 | R/J | clean | 8 | dry | 141.3 | J3 |   |   |
| 26 | W2 | L1 | 273.2 | JN | 76 | 31 | 18.2 | R/O | clean | 10 | dry | 354.3 | J2 |   |   |
| 27 | W2 | L1 | 274.1 | JN | 46 | 165 | 4.8 | R/J | clean | 12 | dry | 128.3 | J1 |   |   |
| 28 | W2 | L1 | 276.1 | FOL | 51 | 279 | 10.7 | R/R | calcite | 8 | dry | 242.3 | FOL |   |   |
| 29 | W2 | L1 | 278.5 | JN | 87 | 38 | 8.4 | R/J | clean | 12 | dry | 1.3 | J2 |   |   |
| 30 | W2 | L1 | 278.8 | JN | 52 | 170 | 3.8 | R/J | calcite | 10 | dry | 133.3 | J1 |   |   |
| 31 | W3 | L1 | 366.1 | JN | 79 | 32 | 10.4 | R/J | calcite | 10 | dry | 355.3 | J2 |   |   |
| 32 | W3 | L1 | 367.6 | FOL | 45 | 273 | 6.4 | J/J | clean | 8 | dry | 236.3 | FOL |   |   |
| 33 | W3 | L1 | 371.4 | JN | 78 | 45 | 9.6 | J/J | iron stain | 10 | dry | 8.3 | J2 |   |   |
| 34 | W3 | L1 | 372.4 | JN | 65 | 31 | 8.2 | J/J | clean | 6 | damp | 354.3 | J2 |   |   |
| 35 | W3 | L1 | 372.5 | JN | 79 | 42 | 12.7 | J/J | clean | 6 | dry | 5.3 | J2 |   |   |
| 36 | W3 | L1 | 372.7 | JN | 62 | 151 | 7.7 | R/R | calcite | 12 | damp | 114.3 | J1 |   |   |
| 37 | W3 | L1 | 372.9 | JN | 79 | 34 | 6.3 | R/J | clean | 6 | damp | 357.3 | J2 |   |   |
| 38 | W3 | L1 | 375.2 | FOL | 52 | 275 | 9.2 | R/R | clean | 10 | dry | 238.3 | FOL |   |   |
| 39 | W3 | L1 | 375.2 | JN | 58 | 151 | 4.1 | R/J | calcite | 10 | damp | 114.3 | J1 |   |   |
| 40 | W3 | L1 | 376.1 | FOL | 50 | 268 | 6.6 | R/J | calcite | 8 | damp | 231.3 | FOL |   |   |
| 41 | W3 | L1 | 379.2 | DC | 53 | 163 | 50 | O/O | grey clay to 2 in | 3 | damp | 126.3 | DC |   |   |
| 42 | W3 | L1 | 380.2 | FOL | 50 | 273 | 10.2 | R/O | clean | 10 | dry | 236.3 | FOL |   |   |
| 43 | W3 | L1 | 381.5 | FOL | 46 | 280 | 9 | R/O | iron stain | 12 | dry | 243.3 | FOL |   |   |
| 44 | W3 | L1 | 382.3 | JN | 39 | 157 | 4.6 | R/R | clean | 10 | dry | 120.3 | J3 |   |   |
| 45 | W3 | L1 | 382.8 | JN | 29 | 162 | 2.9 | R/J | clean | 12 | damp | 125.3 | J3 |   |   |
| 46 | W3 | L1 | 385.6 | FOL | 44 | 266 | 6.1 | R/J | clean | 8 | dry | 229.3 | FOL |   |   |
| 47 | W3 | L1 | 388.3 | JN | 85 | 27 | 23.5 | R/R | clean | 12 | damp | 350.3 | J2 |   |   |
| 48 | W3 | L1 | 388.4 | JN | 56 | 169 | 16.5 | J/J | clean | 10 | dry | 132.3 | J1 |   |   |
| 49 | W3 | L1 | 390.2 | FOL | 45 | 269 | 6.4 | J/J | clean | 10 | dry | 232.3 | FOL |   |   |
| 50 | W3 | L1 | 390.8 | JN | 38 | 192 | 4.4 | R/R | clean | 8 | damp | 155.3 | J3 |   |   |
| 51 | W3 | L1 | 391.2 | FOL | 52 | 265 | 3.5 | R/R | clean | 10 | dry | 228.3 | FOL |   |   |
| 52 | W3 | L1 | 393.7 | FOL | 54 | 290 | 3.2 | R/R | clean | 10 | dry | 253.3 | FOL |   |   |
| 53 | W3 | L1 | 394.9 | FOL | 54 | 274 | 13.8 | R/J | clean | 10 | dry | 237.3 | FOL |   |   |
| 54 | W4 | L1 | 545 | JN | 74 | 39 | 11.3 | R/R | iron stain | 12 | dry | 2.3 | J2 |   |   |
| 55 | W4 | L1 | 547 | SZ | 50 | 275 | 11 | R/O | calcite + thin clay | 3 | damp | 238.3 | SZ |   |   |
| 56 | W4 | L1 | 547.1 | JN | 47 | 162 | 20 | R/R | clean | 6 | damp | 125.3 | J1 |   |   |
| 57 | W4 | L1 | 548.5 | JN | 45 | 151 | 5.8 | J/J | clean | 12 | damp | 114.3 | J1 |   |   |

… (144 more rows and more columns in the original file)

**Sheet: Prisms\_raw**

| Prism readings, corrected for the May 18 pier re-set and projected on the slide line |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Pier TS-1 was bumped before May 18. Both reference prisms jumped by the same amount, so the average jump is taken off every later reading. |   |   |   |   |   |   |   |   |   |   |
| Re-set date |   |   | E shift | N shift | EL shift |   |   |   |   |   |
| 2026-05-18 |   |   | 0.0442 | -0.0308 | 0.0126 |   |   |   |   |   |
| Shift is in feet, from RP-1 and RP-2 before and after. |   |   |   |   |   |   |   |   |   |   |
| Date and time | Prism | Set no. | Easting (raw) | Northing (raw) | EL (raw) | Remark | E corrected | N corrected | EL corrected | Moved along line since Jan 12 (in) |
| 2026-01-12 07:10 | NP-01 | 1 | 5210 | 8203.2 | 166.009 | baseline | 5210 | 8203.2 | 166.009 | 0 |
| 2026-01-12 07:10 | NP-02 | 1 | 5318.07 | 8203.72 | 166.029 |   | 5318.07 | 8203.72 | 166.029 | 0 |
| 2026-01-12 07:10 | NP-03 | 1 | 5371.87 | 8204.09 | 166.033 |   | 5371.87 | 8204.09 | 166.033 | 0 |
| 2026-01-12 07:10 | NP-04 | 1 | 5438.43 | 8205.33 | 165.68 |   | 5438.43 | 8205.33 | 165.68 | 0 |
| 2026-01-12 07:10 | NP-05 | 1 | 5509.65 | 8203.94 | 165.759 |   | 5509.65 | 8203.94 | 165.759 | 0 |
| 2026-01-12 07:10 | NP-06 | 1 | 5585.21 | 8204.18 | 165.726 |   | 5585.21 | 8204.18 | 165.726 | 0 |
| 2026-01-12 07:10 | NP-07 | 1 | 5405.36 | 8174.37 | 115.611 |   | 5405.36 | 8174.37 | 115.611 | 0 |
| 2026-01-12 07:10 | NP-08 | 1 | 5469.68 | 8174.85 | 115.864 |   | 5469.68 | 8174.85 | 115.864 | 0 |
| 2026-01-12 07:10 | NP-09 | 1 | 5452.36 | 8173.09 | 115.785 |   | 5452.36 | 8173.09 | 115.785 | 0 |
| 2026-01-12 07:10 | NP-10 | 1 | 5560.06 | 8174.09 | 116.089 |   | 5560.06 | 8174.09 | 116.089 | 0 |
| 2026-01-12 07:10 | NP-11 | 1 | 5437.23 | 8146.36 | 66.015 |   | 5437.23 | 8146.36 | 66.015 | 0 |
| 2026-01-12 07:10 | NP-12 | 1 | 5432.79 | 8134.44 | 20.743 |   | 5432.79 | 8134.44 | 20.743 | 0 |
| 2026-01-12 07:10 | NP-13 | 1 | 5300.33 | 8145.65 | 65.608 |   | 5300.33 | 8145.65 | 65.608 | 0 |
| 2026-01-12 07:10 | NP-14 | 1 | 5700.07 | 8203.63 | 165.649 |   | 5700.07 | 8203.63 | 165.649 | 0 |
| 2026-01-12 07:10 | RP-1 | 1 | 5120.39 | 8461.76 | 172.144 |   | 5120.39 | 8461.76 | 172.144 | 0 |
| 2026-01-12 07:10 | RP-2 | 1 | 5814.7 | 7544.83 | 19.132 |   | 5814.7 | 7544.83 | 19.132 | 0 |
| 2026-01-19 06:55 | NP-01 | 2 | 5210 | 8203.2 | 166.006 |   | 5210 | 8203.2 | 166.006 | 0.0218 |
| 2026-01-19 06:55 | NP-02 | 2 | 5318.07 | 8203.73 | 166.035 |   | 5318.07 | 8203.73 | 166.035 | -0.0711 |
| 2026-01-19 06:55 | NP-03 | 2 | 5371.87 | 8204.06 | 166.011 |   | 5371.87 | 8204.06 | 166.011 | 0.4871 |
| 2026-01-19 06:55 | NP-04 | 2 | 5438.43 | 8205.3 | 165.66 |   | 5438.43 | 8205.3 | 165.66 | 0.4638 |
| 2026-01-19 06:55 | NP-05 | 2 | 5509.65 | 8203.91 | 165.738 |   | 5509.65 | 8203.91 | 165.738 | 0.4388 |
| 2026-01-19 06:55 | NP-06 | 2 | 5585.21 | 8204.18 | 165.732 |   | 5585.21 | 8204.18 | 165.732 | -0.0494 |
| 2026-01-19 06:55 | NP-07 | 2 | 5405.36 | 8174.33 | 115.592 |   | 5405.36 | 8174.33 | 115.592 | 0.4665 |
| 2026-01-19 06:55 | NP-08 | 2 | 5469.67 | 8174.82 | 115.84 |   | 5469.67 | 8174.82 | 115.84 | 0.4618 |
| 2026-01-19 06:55 | NP-09 | 2 | 5452.36 | 8173.07 | 115.763 |   | 5452.36 | 8173.07 | 115.763 | 0.4075 |
| 2026-01-19 06:55 | NP-10 | 2 | 5560.05 | 8174.09 | 116.093 |   | 5560.05 | 8174.09 | 116.093 | -0.0454 |
| 2026-01-19 06:55 | NP-11 | 2 | 5437.23 | 8146.33 | 65.993 |   | 5437.23 | 8146.33 | 65.993 | 0.4554 |
| 2026-01-19 06:55 | NP-12 | 2 | 5432.8 | 8134.43 | 20.746 |   | 5432.8 | 8134.43 | 20.746 | 0.0068 |
| 2026-01-19 06:55 | NP-13 | 2 | 5300.33 | 8145.65 | 65.61 |   | 5300.33 | 8145.65 | 65.61 | -0.0637 |
| 2026-01-19 06:55 | NP-14 | 2 | 5700.07 | 8203.63 | 165.648 |   | 5700.07 | 8203.63 | 165.648 | -0.0021 |
| 2026-01-19 06:55 | RP-1 | 2 | 5120.39 | 8461.76 | 172.14 |   | 5120.39 | 8461.76 | 172.14 | 0.0261 |
| 2026-01-19 06:55 | RP-2 | 2 | 5814.7 | 7544.83 | 19.134 |   | 5814.7 | 7544.83 | 19.134 | -0.0227 |
| 2026-01-26 06:55 | NP-01 | 3 | 5210 | 8203.2 | 166.004 |   | 5210 | 8203.2 | 166.004 | 0.0364 |
| 2026-01-26 06:55 | NP-02 | 3 | 5318.06 | 8203.73 | 166.027 |   | 5318.06 | 8203.73 | 166.027 | -0.0054 |
| 2026-01-26 06:55 | NP-03 | 3 | 5371.86 | 8204.03 | 165.993 |   | 5371.86 | 8204.03 | 165.993 | 0.8895 |
| 2026-01-26 06:55 | NP-04 | 3 | 5438.43 | 8205.28 | 165.645 |   | 5438.43 | 8205.28 | 165.645 | 0.7455 |
| 2026-01-26 06:55 | NP-05 | 3 | 5509.65 | 8203.88 | 165.724 |   | 5509.65 | 8203.88 | 165.724 | 0.7636 |
| 2026-01-26 06:55 | NP-06 | 3 | 5585.21 | 8204.18 | 165.728 |   | 5585.21 | 8204.18 | 165.728 | -0.0116 |
| 2026-01-26 06:55 | NP-07 | 3 | 5405.35 | 8174.3 | 115.577 |   | 5405.35 | 8174.3 | 115.577 | 0.8489 |
| 2026-01-26 06:55 | NP-08 | 3 | 5469.67 | 8174.8 | 115.821 |   | 5469.67 | 8174.8 | 115.821 | 0.8357 |
| 2026-01-26 06:55 | NP-09 | 3 | 5452.36 | 8173.04 | 115.749 |   | 5452.36 | 8173.04 | 115.749 | 0.7597 |
| 2026-01-26 06:55 | NP-10 | 3 | 5560.05 | 8174.09 | 116.093 |   | 5560.05 | 8174.09 | 116.093 | -0.0952 |
| 2026-01-26 06:55 | NP-11 | 3 | 5437.23 | 8146.31 | 65.972 |   | 5437.23 | 8146.31 | 65.972 | 0.7965 |
| 2026-01-26 06:55 | NP-12 | 3 | 5432.79 | 8134.43 | 20.745 |   | 5432.79 | 8134.43 | 20.745 | -0.0028 |
| 2026-01-26 06:55 | NP-13 | 3 | 5300.33 | 8145.65 | 65.612 |   | 5300.33 | 8145.65 | 65.612 | -0.0361 |
| 2026-01-26 06:55 | NP-14 | 3 | 5700.07 | 8203.63 | 165.651 |   | 5700.07 | 8203.63 | 165.651 | 0.0095 |
| 2026-01-26 06:55 | RP-1 | 3 | 5120.39 | 8461.75 | 172.142 |   | 5120.39 | 8461.75 | 172.142 | 0.0918 |
| 2026-01-26 06:55 | RP-2 | 3 | 5814.7 | 7544.83 | 19.133 |   | 5814.7 | 7544.83 | 19.133 | 0.0027 |
| 2026-02-02 07:10 | NP-01 | 4 | 5210 | 8203.2 | 166.01 |   | 5210 | 8203.2 | 166.01 | -0.0347 |
| 2026-02-02 07:10 | NP-02 | 4 | 5318.07 | 8203.72 | 166.028 |   | 5318.07 | 8203.72 | 166.028 | 0.0142 |
| 2026-02-02 07:10 | NP-03 | 4 | 5371.86 | 8204.02 | 165.985 |   | 5371.86 | 8204.02 | 165.985 | 1.0425 |
| 2026-02-02 07:10 | NP-04 | 4 | 5438.43 | 8205.27 | 165.631 |   | 5438.43 | 8205.27 | 165.631 | 1.0076 |
| 2026-02-02 07:10 | NP-05 | 4 | 5509.65 | 8203.87 | 165.717 |   | 5509.65 | 8203.87 | 165.717 | 0.969 |
| 2026-02-02 07:10 | NP-06 | 4 | 5585.21 | 8204.17 | 165.731 |   | 5585.21 | 8204.17 | 165.731 | 0.0375 |

… (805 more rows in the original file)

**Sheet: Prism\_summary**

| Where each prism went, January 12 to September 2026 |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| Average of the last three readings less the January 12 reading, after the May 18 correction. Slide line from Orientation for comparison. |   |   |   |   |   |   |   |   |
| Prism | dE (ft) | dN (ft) | dEL (ft) | Total (ft) | Total (in) | Trend (grid) | Plunge | Reading |
| NP-03 | -0.0582 | -0.9079 | -0.6063 | 1.0933 | 13.1193 | 183.666 | 33.6804 | Wedge |
| NP-04 | -0.0572 | -0.9339 | -0.6243 | 1.1248 | 13.4976 | 183.503 | 33.7121 | Wedge |
| NP-05 | -0.0565 | -0.9489 | -0.6333 | 1.1422 | 13.7066 | 183.407 | 33.6719 | Wedge |
| NP-07 | -0.0595 | -0.9266 | -0.6166 | 1.1146 | 13.375 | 183.674 | 33.5889 | Wedge |
| NP-11 | -0.0548 | -0.9112 | -0.6133 | 1.0998 | 13.1971 | 183.444 | 33.8937 | Wedge |
| NP-09 | -0.0472 | -0.7516 | -0.5043 | 0.9063 | 10.8756 | 183.591 | 33.8087 | Wedge. Lost in the June 12 rockfall, moved with the wedge until then |
| NP-08 | 0.2888 | -1.2039 | -1.0506 | 1.6238 | 19.4851 | 166.509 | 40.3179 | Wedge plus its own loose block. Not used in the average |
| NP-01 | -0.0032 | 0.0038 | -0.0033 | 0.0059 | 0.071 | n/a | n/a | Not moving |
| NP-02 | 0.0015 | 0.0028 | 0.004 | 0.0051 | 0.0615 | n/a | n/a | Not moving |
| NP-06 | -0.0035 | 0.0004 | -0.0003 | 0.0035 | 0.0425 | n/a | n/a | Not moving |
| NP-10 | -0.0025 | 0.0014 | 0.0057 | 0.0064 | 0.0768 | n/a | n/a | Not moving |
| NP-12 | 0.0022 | -0.0049 | -0.0016 | 0.0056 | 0.0672 | n/a | n/a | Not moving |
| NP-13 | 0.0002 | 0.0024 | 0.0004 | 0.0025 | 0.0296 | n/a | n/a | Not moving |
| NP-14 | 0.0018 | -0.0026 | 0.0034 | 0.0046 | 0.0555 | n/a | n/a | Not moving |
| RP-1 | 0.0038 | -0.0002 | -0.0023 | 0.0045 | 0.0536 | n/a | n/a | Reference |
| RP-2 | 0.0005 | 0.0014 | -0.001 | 0.0018 | 0.0215 | n/a | n/a | Reference |
| Mean of five wedge prisms |   |   |   |   | 13.3791 | 183.539 | 33.7094 |   |
| Spread (largest less smallest) |   |   |   |   | 0.5873 |   |   |   |
| Slide line from the two surfaces |   |   |   |   |   | 183.44 | 33.7983 |   |
| Top prism (NP-04, crest) and bottom prism (NP-11, Level 2 berm edge) moved the same way by the same amount. That is one block, not separate bench slabs. |   |   |   |   |   |   |   |   |
| NP-08: when its jumps happened, against the blast log |   |   |   |   |   |   |   |   |
| From | To | NP-08 moved (in) | Wedge moved (in) | Own jump (in) | Shots in between | Biggest PPV |   |   |
| 2026-03-09 07:40 | 2026-03-16 07:10 | 0.574 | 0.095 | 0.479 | 1 | 0.59 |   | East Wall shot SH-225 only, 740 ft away |
| 2026-05-11 07:25 | 2026-05-14 07:25 | 0.8398 | 0.0623 | 0.7775 | 0 | 0 |   | No shot. SH-230 was fired 4 hours after the May 14 reading |
| 2026-06-01 13:15 | 2026-06-04 07:10 | 2.7495 | 0.026 | 2.7235 | 0 | 0 |   | No shot. SH-233 was fired 4.5 hours after the June 4 reading |
| 2026-06-04 07:10 | 2026-06-08 07:10 | -0.0138 | 0.0393 | -0.053 | 1 | 1.04 |   | Contains SH-233. No jump |
| 2026-06-08 07:10 | 2026-06-12 06:55 | 1.1373 | 0.0788 | 1.0585 | 0 | 0 |   | No shot. 3.7 in of rain by June 12 |

**Sheet: Movement**

| Wedge movement, rate, water and blasting between prism readings |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Wedge average = NP-03, 04, 05, 07 and 11. Rate is along the slide line. Water is the mean of the daily VWP-1 levels in the interval. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set no. | Read | NP-03 (in) | NP-04 (in) | NP-05 (in) | NP-07 (in) | NP-11 (in) | NP-08 (in) | Wedge average (in) | Days | Rate (in/day) | Mean VWP-1 (EL) | VWP days | Near shots (&lt;300 ft) | Max PPV, all shots | Rate from water (in/day) |
| 1 | 2026-01-12 07:10 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |   |   |   |   |
| 2 | 2026-01-19 06:55 | 0.4871 | 0.4638 | 0.4388 | 0.4665 | 0.4554 | 0.4618 | 0.4623 | 6.9896 | 0.0661 |   | 0 | 1 | 0.99 |   |
| 3 | 2026-01-26 06:55 | 0.8895 | 0.7455 | 0.7636 | 0.8489 | 0.7965 | 0.8357 | 0.8088 | 7 | 0.0495 |   | 0 | 0 | 0.51 |   |
| 4 | 2026-02-02 07:10 | 1.0425 | 1.0076 | 0.969 | 0.9742 | 0.9241 | 1.0717 | 0.9835 | 7.0104 | 0.0249 |   | 0 | 0 | 0 |   |
| 5 | 2026-02-09 07:25 | 1.1415 | 1.1246 | 1.0872 | 1.0724 | 1.1216 | 1.1588 | 1.1095 | 7.0104 | 0.018 |   | 0 | 0 | 0.47 |   |
| 6 | 2026-02-16 07:40 | 1.1736 | 1.1936 | 1.2018 | 1.2134 | 1.1681 | 1.2261 | 1.1901 | 7.0104 | 0.0115 |   | 0 | 1 | 1.36 |   |
| 7 | 2026-03-02 13:15 | 1.3615 | 1.3975 | 1.3949 | 1.3581 | 1.3997 | 1.4254 | 1.3823 | 14.2326 | 0.0135 | 111.232 | 11 | 0 | 0.44 | 0.0126 |
| 8 | 2026-03-09 07:40 | 1.4363 | 1.425 | 1.434 | 1.4779 | 1.4624 | 1.4557 | 1.4471 | 6.7674 | 0.0096 | 111.644 | 8 | 0 | 0.5 | 0.0126 |
| 9 | 2026-03-16 07:10 | 1.5483 | 1.5333 | 1.5821 | 1.5526 | 1.4943 | 2.0297 | 1.5421 | 6.9792 | 0.0136 | 112.293 | 8 | 0 | 0.59 | 0.0126 |
| 10 | 2026-03-23 07:25 | 1.781 | 1.8435 | 1.7593 | 1.7612 | 1.7576 | 2.2777 | 1.7805 | 7.0104 | 0.034 | 113.331 | 8 | 1 | 2.31 | 0.0225 |
| 11 | 2026-03-30 07:10 | 2.4112 | 2.4575 | 2.4558 | 2.4174 | 2.3571 | 2.9228 | 2.4198 | 6.9896 | 0.0915 | 114.955 | 8 | 0 | 0 | 0.1035 |
| 12 | 2026-04-02 07:40 | 2.9454 | 2.9789 | 3.0027 | 2.9081 | 2.9352 | 3.3671 | 2.954 | 3.0208 | 0.1769 | 116.52 | 4 | 0 | 0 | 0.1816 |
| 13 | 2026-04-06 06:55 | 3.8403 | 3.9657 | 3.9167 | 3.89 | 3.8443 | 4.4363 | 3.8914 | 3.9688 | 0.2362 | 117.613 | 5 | 0 | 0 | 0.2361 |
| 14 | 2026-04-09 07:25 | 4.6338 | 4.7056 | 4.7587 | 4.6807 | 4.6312 | 5.2131 | 4.682 | 3.0208 | 0.2617 | 118.032 | 4 | 0 | 0 | 0.257 |
| 15 | 2026-04-13 07:40 | 5.7506 | 5.9023 | 6.0061 | 5.8525 | 5.7445 | 6.3678 | 5.8512 | 4.0104 | 0.2915 | 118.448 | 5 | 0 | 0 | 0.2778 |
| 16 | 2026-04-16 13:15 | 6.5941 | 6.7827 | 6.8307 | 6.7134 |   | 7.2205 | 6.7302 | 3.2326 | 0.2719 | 118.297 | 4 | 0 | 0 | 0.2703 |
| 17 | 2026-04-20 06:55 | 7.6504 | 7.7814 | 7.9038 | 7.7775 | 7.692 | 8.2395 | 7.761 | 3.7361 | 0.2759 | 117.802 | 5 | 0 | 0 | 0.2456 |
| 18 | 2026-04-23 07:25 | 8.2352 | 8.5001 | 8.5496 | 8.3231 | 8.2424 | 8.9005 | 8.3701 | 3.0208 | 0.2016 | 117.189 | 4 | 0 | 0 | 0.215 |
| 19 | 2026-04-27 07:10 | 8.9052 |   | 9.2608 | 9.0594 | 8.9588 | 9.659 | 9.046 | 3.9896 | 0.1694 | 116.616 | 5 | 0 | 0 | 0.1864 |
| 20 | 2026-04-30 07:10 | 9.357 | 9.58 | 9.6716 | 9.524 | 9.411 | 10.0639 | 9.5087 | 3 | 0.1542 | 115.857 | 4 | 1 | 1.42 | 0.1485 |
| 21 | 2026-05-04 07:40 | 9.7582 | 10.0058 | 10.1171 | 9.9179 | 9.8088 | 10.4792 | 9.9216 | 4.0208 | 0.1027 | 115.43 | 2 | 1 | 1.09 | 0.1272 |
| 22 | 2026-05-07 13:15 | 9.9431 | 10.2135 | 10.398 | 10.1587 | 10.0037 | 10.6932 | 10.1434 | 3.2326 | 0.0686 | 114.277 | 2 | 1 | 1.45 | 0.0697 |
| 23 | 2026-05-11 07:25 | 10.1643 | 10.3968 | 10.6397 | 10.3598 | 10.2194 | 10.9065 | 10.356 | 3.7569 | 0.0566 | 113.769 | 5 | 0 | 0 | 0.0444 |
| 24 | 2026-05-14 07:25 | 10.1957 | 10.5298 | 10.656 | 10.4379 | 10.272 | 11.7463 | 10.4183 | 3 | 0.0208 | 113.141 | 4 | 0 | 0 | 0.013 |
| 25 | 2026-05-18 07:40 | 10.2969 | 10.5674 | 10.7547 | 10.4716 | 10.3313 | 11.8456 | 10.4844 | 4.0104 | 0.0165 | 112.482 | 5 | 1 | 1.26 | 0.0126 |
| 26 | 2026-05-21 07:25 | 10.3153 | 10.5861 | 10.7894 | 10.5259 | 10.3689 | 11.842 | 10.5171 | 2.9896 | 0.0109 | 111.808 | 4 | 0 | 0 | 0.0126 |
| 27 | 2026-05-28 13:15 | 10.3957 | 10.6931 | 10.8925 | 10.6151 | 10.4182 | 12.0266 | 10.6029 | 7.2431 | 0.0118 | 110.966 | 8 | 2 | 1.04 | 0.0126 |
| 28 | 2026-06-01 13:15 | 10.4572 | 10.797 | 10.8943 | 10.6555 | 10.5352 | 11.997 | 10.6678 | 4 | 0.0162 | 110.004 | 5 | 0 | 0 | 0.0126 |
| 29 | 2026-06-04 07:10 | 10.4742 | 10.8125 | 10.9097 | 10.694 | 10.5789 | 14.7465 | 10.6938 | 2.7465 | 0.0095 | 109.352 | 4 | 0 | 0 | 0.0126 |
| 30 | 2026-06-08 07:10 | 10.613 | 10.7961 | 10.9228 | 10.7452 | 10.5885 | 14.7328 | 10.7331 | 4 | 0.0098 | 108.86 | 5 | 1 | 1.04 | 0.0126 |
| 31 | 2026-06-12 06:55 | 10.6162 | 10.8781 | 11.1099 | 10.7687 | 10.6865 | 15.8701 | 10.8119 | 3.9896 | 0.0197 | 110.06 | 5 | 0 | 0 | 0.0126 |
| 32 | 2026-06-15 07:10 | 11.0204 | 11.2627 | 11.4257 | 11.2253 | 11.054 | 16.2631 | 11.1976 | 3.0104 | 0.1281 | 115.39 | 4 | 0 | 0 | 0.1252 |
| 33 | 2026-06-18 07:25 | 11.3907 | 11.7675 | 11.9904 | 11.6684 | 11.5919 | 16.7696 | 11.6818 | 3.0104 | 0.1608 | 116.272 | 4 | 0 | 0 | 0.1692 |
| 34 | 2026-06-22 13:15 | 11.9284 | 12.2454 | 12.4802 | 12.1512 | 11.9719 | 17.215 | 12.1554 | 4.2431 | 0.1116 | 115.449 | 5 | 0 | 0.36 | 0.1282 |
| 35 | 2026-06-25 07:40 | 12.0847 | 12.4387 | 12.6708 | 12.3318 | 12.1966 | 17.4573 | 12.3445 | 2.7674 | 0.0683 | 114.404 | 4 | 0 | 0 | 0.076 |
| 36 | 2026-06-29 07:10 | 12.2978 | 12.6127 | 12.8312 | 12.5052 | 12.3445 | 17.9608 | 12.5183 | 3.9792 | 0.0437 | 113.46 | 5 | 0 | 0 | 0.0289 |
| 37 | 2026-07-02 07:40 | 12.3911 | 12.7314 | 12.9235 | 12.5729 | 12.3914 | 18.0103 | 12.6021 | 3.0208 | 0.0277 | 112.633 | 4 | 0 | 0.36 | 0.0126 |
| 38 | 2026-07-06 07:10 | 12.3677 | 12.7147 | 12.8895 | 12.6249 | 12.4579 | 18.0354 | 12.611 | 3.9792 | 0.0022 | 111.804 | 5 | 0 | 0 | 0.0126 |
| 39 | 2026-07-09 07:40 | 12.4155 | 12.7867 | 12.9215 | 12.6322 | 12.463 | 18.079 | 12.6438 | 3.0208 | 0.0109 | 111.024 | 4 | 0 | 0 | 0.0126 |
| 40 | 2026-07-13 07:25 | 12.4699 | 12.7894 | 13.0055 | 12.7158 | 12.542 | 18.1455 | 12.7045 | 3.9896 | 0.0152 | 110.097 | 5 | 0 | 0.3 | 0.0126 |
| 41 | 2026-07-16 07:40 | 12.5091 | 12.8864 | 13.0817 | 12.6935 | 12.5582 | 18.1879 | 12.7458 | 3.0104 | 0.0137 | 109.34 | 4 | 0 | 0 | 0.0126 |
| 42 | 2026-07-20 07:25 | 12.5297 | 12.9118 | 13.0948 | 12.748 | 12.6497 | 18.2465 | 12.7868 | 3.9896 | 0.0103 | 108.569 | 5 | 0 | 0.41 | 0.0126 |
| 43 | 2026-07-23 06:55 | 12.5918 | 12.9473 | 13.1063 | 12.7745 | 12.6491 | 18.2288 | 12.8138 | 2.9792 | 0.0091 | 107.921 | 4 | 0 | 0 | 0.0126 |
| 44 | 2026-07-27 07:25 | 12.6283 | 12.9639 | 13.2035 | 12.8854 | 12.7045 | 18.3196 | 12.8771 | 4.0208 | 0.0158 | 107.241 | 5 | 0 | 0.32 | 0.0126 |
| 45 | 2026-08-03 13:15 | 12.7115 | 13.0538 | 13.2904 | 12.9241 | 12.7607 | 18.3707 | 12.9481 | 7.2431 | 0.0098 | 106.3 | 8 | 0 | 0 | 0.0126 |
| 46 | 2026-08-06 07:25 | 12.6765 | 13.0556 | 13.3037 | 12.9872 | 12.879 | 18.3985 | 12.9804 | 2.7569 | 0.0117 | 105.706 | 4 | 0 | 0 | 0.0126 |
| 47 | 2026-08-10 13:15 | 12.8144 | 13.1672 | 13.3136 | 13.0005 | 12.8519 | 18.4522 | 13.0295 | 4.2431 | 0.0116 | 105.243 | 5 | 0 | 0.3 | 0.0126 |
| 48 | 2026-08-13 13:15 | 12.8443 | 13.2217 | 13.4083 | 13.0665 | 12.9168 | 18.4405 | 13.0915 | 3 | 0.0207 | 104.784 | 4 | 0 | 0.45 | 0.0126 |
| 49 | 2026-08-17 07:40 | 12.8726 | 13.2168 | 13.481 | 13.1563 | 12.9214 | 18.5587 | 13.1296 | 3.7674 | 0.0101 | 104.468 | 5 | 0 | 0 | 0.0126 |
| 50 | 2026-08-20 07:40 | 12.9112 | 13.2932 | 13.47 | 13.1527 | 12.9826 | 18.6278 | 13.162 | 3 | 0.0108 | 104.247 | 4 | 0 | 0 | 0.0126 |
| 51 | 2026-08-24 07:40 | 12.9613 | 13.3058 | 13.5508 | 13.1557 | 13.0242 | 18.6058 | 13.1995 | 4 | 0.0094 | 103.955 | 5 | 0 | 0.38 | 0.0126 |
| 52 | 2026-08-27 07:10 | 12.9991 | 13.3775 | 13.5593 | 13.2244 | 13.0472 | 18.6744 | 13.2415 | 2.9792 | 0.0141 | 103.567 | 4 | 0 | 0 | 0.0126 |
| 53 | 2026-08-31 07:10 | 13.0228 | 13.388 | 13.5962 | 13.2669 | 13.0995 | 18.7309 | 13.2747 | 4 | 0.0083 | 103.402 | 5 | 0 | 0 | 0.0126 |
| 54 | 2026-09-03 07:10 | 13.0697 | 13.4222 | 13.6533 | 13.3546 | 13.1285 | 18.7593 | 13.3257 | 3 | 0.017 | 103.255 | 4 | 0 | 0 | 0.0126 |
| 55 | 2026-09-08 06:55 | 13.1342 | 13.5236 | 13.7639 | 13.3646 | 13.2306 | 18.8273 | 13.4034 | 4.9896 | 0.0156 | 103.061 | 6 | 0 | 0.46 | 0.0126 |
| 56 | 2026-09-11 13:15 | 13.1537 | 13.5469 | 13.7025 | 13.4051 | 13.2322 | 18.8854 | 13.4081 | 3.2639 | 0.0014 | 102.984 | 4 | 0 | 0 | 0.0126 |
| Rate against water: fit |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (23 more rows and more columns in the original file)

(2 charts on this sheet)

**Sheet: Water**

| Water pressure on the two sliding surfaces |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Level = tip elevation + psi x 2.307. Gradient = (level - 27) / distance north of the wet streak. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Date | VWP-1 psi | VWP-2 psi | VWP-1 level (EL) | VWP-2 level (EL) | VWP-1 gradient | VWP-2 gradient | Note | OW-3 date | Depth below MP | OW-3 level (EL) | VWP-1 same day (EL) | VWP-1 from OW-3 (EL) | Difference | Movement expected? |
| 2026-02-20 | 9.83 | 6 | 111.278 | 104.542 | 1.1046 | 1.103 |   | 2023-09-15 | 88.4 | 132 |   | 104.023 |   |   |
| 2026-02-21 | 9.81 | 6.02 | 111.232 | 104.588 | 1.104 | 1.1037 |   | 2023-10-16 | 85.9 | 134.5 |   | 106.198 |   |   |
| 2026-02-22 | 9.75 | 6.05 | 111.093 | 104.657 | 1.1021 | 1.1047 |   | 2023-11-15 | 80.2 | 140.2 |   | 111.156 |   |   |
| 2026-02-23 | 9.8 | 5.91 | 111.209 | 104.334 | 1.1037 | 1.1001 |   | 2023-12-15 | 74.4 | 146 |   | 116.201 |   | yes |
| 2026-02-24 | 9.82 | 6.06 | 111.255 | 104.68 | 1.1043 | 1.105 |   | 2024-01-16 | 74.9 | 145.5 |   | 115.766 |   | yes |
| 2026-02-25 | 9.8 | 5.97 | 111.209 | 104.473 | 1.1037 | 1.102 |   | 2024-02-15 | 77.9 | 142.5 |   | 113.156 |   | yes |
| 2026-02-26 | 9.79 | 6.14 | 111.186 | 104.865 | 1.1033 | 1.1076 |   | 2024-03-15 | 73.9 | 146.5 |   | 116.636 |   | yes |
| 2026-02-27 | 9.83 | 6.04 | 111.278 | 104.634 | 1.1046 | 1.1043 |   | 2024-04-16 | 71.2 | 149.2 |   | 118.984 |   | yes |
| 2026-02-28 | 9.77 | 6.02 | 111.139 | 104.588 | 1.1027 | 1.1037 |   | 2024-05-15 | 76.4 | 144 |   | 114.461 |   | yes |
| 2026-03-01 | 9.86 | 6.06 | 111.347 | 104.68 | 1.1055 | 1.105 |   | 2024-06-14 | 81.9 | 138.5 |   | 109.677 |   |   |
| 2026-03-02 | 9.85 | 6.04 | 111.324 | 104.634 | 1.1052 | 1.1043 |   | 2024-07-15 | 86.9 | 133.5 |   | 105.328 |   |   |
| 2026-03-03 | 9.91 | 6.07 | 111.462 | 104.704 | 1.107 | 1.1053 |   | 2024-08-15 | 89.4 | 131 |   | 103.153 |   |   |
| 2026-03-04 | 9.95 | 6.21 | 111.555 | 105.026 | 1.1082 | 1.1099 |   | 2024-09-16 | 90.2 | 130.2 |   | 102.458 |   |   |
| 2026-03-05 | 9.95 | 6.22 | 111.555 | 105.049 | 1.1082 | 1.1102 |   | 2024-10-15 | 88.3 | 132.1 |   | 104.11 |   |   |
| 2026-03-06 | 10 | 6.19 | 111.67 | 104.98 | 1.1097 | 1.1093 |   | 2024-11-15 | 85.4 | 135 |   | 106.633 |   |   |
| 2026-03-07 | 10.01 | 6.25 | 111.693 | 105.119 | 1.11 | 1.1112 |   | 2024-12-16 | 77.8 | 142.6 |   | 113.243 |   | yes |
| 2026-03-08 | 10.11 | 6.33 | 111.924 | 105.303 | 1.113 | 1.1138 |   | 2025-01-15 | 76.2 | 144.2 |   | 114.635 |   | yes |
| 2026-03-09 | 10.13 | 6.35 | 111.97 | 105.35 | 1.1136 | 1.1145 |   | 2025-02-14 | 79.2 | 141.2 |   | 112.026 |   |   |
| 2026-03-10 | 10.12 | 6.34 | 111.947 | 105.326 | 1.1133 | 1.1142 |   | 2025-03-17 | 73.5 | 146.9 |   | 116.984 |   | yes |
| 2026-03-11 | 10.16 | 6.32 | 112.039 | 105.28 | 1.1145 | 1.1135 |   | 2025-04-15 | 71.8 | 148.6 |   | 118.462 |   | yes |
| 2026-03-12 | 10.15 | 6.37 | 112.016 | 105.396 | 1.1142 | 1.1152 |   | 2025-05-15 | 75.4 | 145 |   | 115.331 |   | yes |
| 2026-03-13 | 10.22 | 6.41 | 112.177 | 105.488 | 1.1164 | 1.1165 |   | 2025-06-16 | 81.4 | 139 |   | 110.112 |   |   |
| 2026-03-14 | 10.42 | 6.64 | 112.639 | 106.019 | 1.1224 | 1.124 |   | 2025-07-15 | 86.2 | 134.2 |   | 105.937 |   |   |
| 2026-03-15 | 10.42 | 6.62 | 112.639 | 105.972 | 1.1224 | 1.1234 |   | 2025-08-15 | 88.8 | 131.6 |   | 103.675 |   |   |
| 2026-03-16 | 10.54 | 6.64 | 112.916 | 106.019 | 1.126 | 1.124 |   | 2025-09-15 | 89.5 | 130.9 |   | 103.066 |   |   |
| 2026-03-17 | 10.56 | 6.73 | 112.962 | 106.226 | 1.1266 | 1.127 |   | 2025-10-15 | 86.6 | 133.8 |   | 105.589 |   |   |
| 2026-03-18 | 10.6 | 6.8 | 113.054 | 106.388 | 1.1278 | 1.1293 |   | 2025-11-14 | 78.5 | 141.9 |   | 112.635 |   |   |
| 2026-03-19 | 10.68 | 6.79 | 113.239 | 106.365 | 1.1303 | 1.1289 |   | 2025-12-15 | 74.8 | 145.6 |   | 115.853 |   | yes |
| 2026-03-20 | 10.7 | 6.74 | 113.285 | 106.249 | 1.1309 | 1.1273 |   | 2026-01-15 | 76.3 | 144.1 |   | 114.548 |   | yes |
| 2026-03-21 | 10.65 | 6.88 | 113.17 | 106.572 | 1.1294 | 1.1319 |   | 2026-02-20 | 80 | 140.4 | 111.278 | 111.33 | 0.052 |   |
| 2026-03-22 | 10.99 | 7.1 | 113.954 | 107.08 | 1.1396 | 1.1391 |   | 2026-03-16 | 78.5 | 141.9 | 112.916 | 112.635 | -0.2812 |   |
| 2026-03-23 | 11.04 | 7.23 | 114.069 | 107.38 | 1.1411 | 1.1434 |   | 2026-04-15 | 72.2 | 148.2 | 118.153 | 118.115 | -0.0382 | yes |
| 2026-03-24 | 11.09 | 7.12 | 114.185 | 107.126 | 1.1427 | 1.1398 |   | 2026-05-15 | 78.3 | 142.1 | 112.708 | 112.808 | 0.1004 |   |
| 2026-03-25 | 11.19 | 7.36 | 114.415 | 107.68 | 1.1457 | 1.1476 |   | 2026-06-15 | 74 | 146.4 | 116.469 | 116.549 | 0.0802 | yes |
| 2026-03-26 | 11.39 | 7.51 | 114.877 | 108.026 | 1.1517 | 1.1526 |   | 2026-07-15 | 82.4 | 138 | 109.225 | 109.242 | 0.0176 |   |
| 2026-03-27 | 11.5 | 7.56 | 115.13 | 108.141 | 1.1551 | 1.1542 |   | 2026-08-14 | 87.4 | 133 | 104.564 | 104.893 | 0.3286 |   |
| 2026-03-28 | 11.55 | 7.64 | 115.246 | 108.326 | 1.1566 | 1.1568 |   | 2026-09-11 | 89.8 | 130.6 | 103.065 | 102.805 | -0.2594 |   |
| 2026-03-29 | 11.7 | 7.8 | 115.592 | 108.695 | 1.1611 | 1.1621 |   |   |   |   |   |   |   |   |
| 2026-03-30 | 11.93 | 7.99 | 116.123 | 109.133 | 1.1681 | 1.1683 |   | Slope, VWP-1 on OW-3 |   |   |   | 0.8698 |   |   |
| 2026-03-31 | 11.99 | 8.05 | 116.261 | 109.271 | 1.1699 | 1.1703 |   | Intercept |   |   |   | -10.7941 |   |   |
| 2026-04-01 | 12.12 | 8.26 | 116.561 | 109.756 | 1.1738 | 1.1772 |   | R squared (8 months) |   |   |   | 0.9986 |   |   |
| 2026-04-02 | 12.37 | 8.44 | 117.138 | 110.171 | 1.1814 | 1.1831 |   | OW-3 depth below MP when movement picks up (ft) |   |   |   | 77.928 |   |   |
| 2026-04-03 | 12.58 | 8.53 | 117.622 | 110.379 | 1.1877 | 1.186 |   | Highest VWP-1 level on record (EL) |   |   |   | 118.568 |   |   |
| 2026-04-04 | 12.61 | 8.51 | 117.691 | 110.333 | 1.1886 | 1.1854 |   | Date of highest level |   |   |   | 2026-04-10 |   |   |
| 2026-04-05 | 12.67 | 8.65 | 117.83 | 110.656 | 1.1904 | 1.19 |   | SP-1 bottom (EL) |   |   |   | 121.5 |   |   |
| 2026-04-06 | 12.65 | 8.62 | 117.784 | 110.586 | 1.1898 | 1.189 |   | SP-1 bottom above highest water (ft) |   |   |   | 2.9321 |   |   |
| 2026-04-07 | 12.71 | 8.67 | 117.922 | 110.702 | 1.1916 | 1.1906 |   | Dike contact at SP-1, E 5398 N 8216 (EL) |   |   |   | 124.598 |   |   |
| 2026-04-08 | 12.76 | 8.64 | 118.037 | 110.632 | 1.1931 | 1.1897 |   | Average ratio of the two gradients |   |   |   | 0.9999 |   |   |
| 2026-04-09 | 12.91 | 8.87 | 118.383 | 111.163 | 1.1977 | 1.1972 |   | VWP-1 level, last reading (EL) |   |   |   | 103.065 |   |   |
| 2026-04-10 | 12.99 | 8.89 | 118.568 | 111.209 | 1.2001 | 1.1979 |   | OW-3 level, last reading (EL) |   |   |   | 130.6 |   |   |
| 2026-04-11 | 12.9 | 8.97 | 118.36 | 111.394 | 1.1974 | 1.2005 |   | SP-1 stops above the water. Dry readings there say nothing about pressure on the sliding surfaces. |   |   |   |   |   |   |
| 2026-04-12 | 12.9 | 8.88 | 118.36 | 111.186 | 1.1974 | 1.1975 |   | Both gradients are the same every day: water falls in one even slope from the VWPs to the wet streak. |   |   |   |   |   |   |
| 2026-04-13 | 12.99 | 8.9 | 118.568 | 111.232 | 1.2001 | 1.1982 |   |   |   |   |   |   |   |   |
| 2026-04-14 | 12.92 | 8.93 | 118.406 | 111.302 | 1.198 | 1.1992 |   |   |   |   |   |   |   |   |
| 2026-04-15 | 12.81 | 8.84 | 118.153 | 111.094 | 1.1947 | 1.1962 |   |   |   |   |   |   |   |   |
| 2026-04-16 | 12.77 | 8.8 | 118.06 | 111.002 | 1.1935 | 1.1949 |   |   |   |   |   |   |   |   |
| 2026-04-17 | 12.74 | 8.81 | 117.991 | 111.025 | 1.1925 | 1.1952 |   |   |   |   |   |   |   |   |

… (147 more rows in the original file)

**Sheet: Blasts**

| Blast log with attenuation fit |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| From Blast\_log\_and\_pit\_activity.xlsx. PPV fit: log10(PPV) = log10(K) + b x log10(D / sqrt(W)). |   |   |   |   |   |   |   |   |   |   |   |   |
| Shot | Date and time | Location | Level | Stations | Holes | Lb/delay | Distance (ft) | PPV (in/s) | Over limit? | log10 SD | log10 PPV | Within 300 ft? |
| SH-212 | 2025-11-04 11:42 | North Wall | 3 | 4+80 to 6+00 | 26 | 210 | 140 | 3.79 | OVER | 0.985 | 0.5786 | 1 |
| SH-213 | 2025-11-10 11:38 | North Wall | 3 | 6+00 to 7+30 | 28 | 210 | 250 | 1.91 |   | 1.2368 | 0.281 | 1 |
| SH-214 | 2025-11-20 11:38 | East Wall | 2 | 10+10 to 11+20 | 31 | 280 | 740 | 0.29 |   | 1.6457 | -0.5376 | 0 |
| SH-215 | 2025-12-04 11:46 | East Wall | 2 | 10+10 to 11+20 | 36 | 280 | 740 | 0.38 |   | 1.6457 | -0.4202 | 0 |
| SH-216 | 2025-12-11 12:05 | L3 floor trim, north | 3 | 3+00 to 6+20 | 14 | 120 | 180 | 2.04 | OVER | 1.2157 | 0.3096 | 1 |
| SH-217 | 2025-12-18 11:36 | East Wall | 2 | 10+10 to 11+20 | 28 | 310 | 740 | 0.27 |   | 1.6236 | -0.5686 | 0 |
| SH-218 | 2026-01-08 11:36 | East Wall | 2 | 10+10 to 11+20 | 27 | 310 | 740 | 0.34 |   | 1.6236 | -0.4685 | 0 |
| SH-219 | 2026-01-15 12:02 | L3 floor trim, north | 3 | 3+00 to 6+20 | 14 | 120 | 180 | 0.99 |   | 1.2157 | -0.0044 | 1 |
| SH-220 | 2026-01-22 11:53 | East Wall | 2 | 10+10 to 11+20 | 31 | 280 | 740 | 0.51 |   | 1.6457 | -0.2924 | 0 |
| SH-221 | 2026-02-05 11:34 | East Wall | 2 | 10+10 to 11+20 | 29 | 280 | 740 | 0.47 |   | 1.6457 | -0.3279 | 0 |
| SH-222 | 2026-02-12 12:01 | L3 floor trim, north | 3 | 3+00 to 6+20 | 14 | 120 | 180 | 1.36 |   | 1.2157 | 0.1335 | 1 |
| SH-223 | 2026-02-19 11:45 | East Wall | 2 | 10+10 to 11+20 | 38 | 310 | 740 | 0.44 |   | 1.6236 | -0.3565 | 0 |
| SH-224 | 2026-03-05 11:35 | East Wall | 2 | 10+10 to 11+20 | 38 | 280 | 740 | 0.5 |   | 1.6457 | -0.301 | 0 |
| SH-225 | 2026-03-12 11:32 | East Wall | 2 | 10+10 to 11+20 | 37 | 340 | 740 | 0.59 |   | 1.6035 | -0.2291 | 0 |
| SH-226 | 2026-03-19 12:02 | L3 floor trim, north | 3 | 3+00 to 6+20 | 14 | 120 | 180 | 2.31 | OVER | 1.2157 | 0.3636 | 1 |
| SH-227 | 2026-04-27 11:31 | North-east corner | 3 | 5+40 to 7+40 | 22 | 185 | 260 | 1.42 |   | 1.2814 | 0.1523 | 1 |
| SH-228 | 2026-04-30 11:37 | L3 floor trim, north | 3 | 5+40 to 7+40 | 22 | 185 | 260 | 1.09 |   | 1.2814 | 0.0374 | 1 |
| SH-229 | 2026-05-07 11:50 | North-east corner | 3 | 5+40 to 7+40 | 22 | 185 | 260 | 1.45 |   | 1.2814 | 0.1614 | 1 |
| SH-230 | 2026-05-14 11:34 | L3 floor trim, north | 3 | 5+40 to 7+40 | 22 | 185 | 260 | 1.26 |   | 1.2814 | 0.1004 | 1 |
| SH-231 | 2026-05-21 11:37 | North-east corner | 3 | 5+40 to 7+40 | 22 | 185 | 260 | 1.01 |   | 1.2814 | 0.0043 | 1 |
| SH-232 | 2026-05-28 11:34 | L3 floor trim, north | 3 | 5+40 to 7+40 | 22 | 185 | 260 | 1.04 |   | 1.2814 | 0.017 | 1 |
| SH-233 | 2026-06-04 11:42 | L3 floor trim, north | 3 | 5+40 to 7+40 | 22 | 185 | 260 | 1.04 |   | 1.2814 | 0.017 | 1 |
| SH-234 | 2026-06-18 11:46 | East Wall | 2 | 10+60 to 11+80 | 33 | 310 | 840 | 0.36 |   | 1.6786 | -0.4437 | 0 |
| SH-235 | 2026-06-30 11:47 | East Wall | 2 | 10+60 to 11+80 | 33 | 340 | 840 | 0.36 |   | 1.6585 | -0.4437 | 0 |
| SH-236 | 2026-07-09 11:39 | East Wall | 2 | 10+60 to 11+80 | 33 | 340 | 840 | 0.3 |   | 1.6585 | -0.5229 | 0 |
| SH-237 | 2026-07-16 11:51 | East Wall | 2 | 10+60 to 11+80 | 31 | 310 | 840 | 0.41 |   | 1.6786 | -0.3872 | 0 |
| SH-238 | 2026-07-23 11:34 | East Wall | 2 | 10+60 to 11+80 | 28 | 310 | 840 | 0.32 |   | 1.6786 | -0.4949 | 0 |
| SH-239 | 2026-08-06 11:34 | East Wall | 2 | 10+60 to 11+80 | 27 | 310 | 840 | 0.3 |   | 1.6786 | -0.5229 | 0 |
| SH-240 | 2026-08-13 11:32 | East Wall | 2 | 10+60 to 11+80 | 30 | 340 | 840 | 0.45 |   | 1.6585 | -0.3468 | 0 |
| SH-241 | 2026-08-20 11:53 | East Wall | 2 | 10+60 to 11+80 | 27 | 340 | 840 | 0.38 |   | 1.6585 | -0.4202 | 0 |
| SH-242 | 2026-09-03 11:39 | East Wall | 2 | 10+60 to 11+80 | 36 | 340 | 840 | 0.46 |   | 1.6585 | -0.3372 | 0 |
| Slope b |   |   | -1.4096 |   |   |   |   |   |   |   |   |   |
| K |   |   | 81.4715 |   |   |   |   |   |   |   |   |   |
| R squared |   |   | 0.9082 |   |   |   |   |   |   |   |   |   |
| Scatter, one sd in log10 |   |   | 0.0982 |   |   |   |   |   |   |   |   |   |
| Shots over 2.0 in/s |   |   | 3 |   |   |   |   |   |   |   |   |   |
| Largest charge per delay that keeps the crest under the limit 19 times in 20 |   |   |   |   |   |   |   |   |   |   |   |   |
| Block |   | Nearest station |   | Plan distance E-W (ft) | N-S (ft) | Height (ft) | Slant (ft) | Max lb per delay |   |   |   |   |
| 4N-1 |   | 250 |   | 190 | 116.5 | 150 | 268.649 | 221.321 |   |   |   |   |
| 4N-4 |   | 650 |   | 210 | 116.5 | 150 | 283.147 | 245.854 |   |   |   |   |
| Distances are from the nearest hole, at the toe-side edge of the block, to the crest seismograph (Sta 4+40). Holes farther away can carry more. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Rain\_cracks**

| Rain and crack pins (raw) |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| From NWall\_water\_rain\_cracks.xlsx. |   |   |   |   |   |   |
| Date | Rain (in) | Two-day total | Date | TC-1 (in) | TC-2 (in) | TC-3 (in) |
| 2025-11-01 | 0.08 |   | 2025-12-12 | 1.375 |   |   |
| 2025-11-02 | 0.26 | 0.34 | 2025-12-19 | 1.875 |   |   |
| 2025-11-03 | 0.13 | 0.39 | 2025-12-26 | 2.625 |   |   |
| 2025-11-04 | 0 | 0.13 | 2026-01-02 | 3.25 |   |   |
| 2025-11-05 | 0 | 0 | 2026-01-09 | 3.625 | 1.75 | 1.875 |
| 2025-11-06 | 0 | 0 | 2026-01-16 | 4 | 2 | 2.125 |
| 2025-11-07 | 0 | 0 | 2026-01-23 | 4.25 | 2.25 | 2.375 |
| 2025-11-08 | 0 | 0 | 2026-01-30 | 4.5 | 2.25 | 2.375 |
| 2025-11-09 | 0 | 0 | 2026-02-13 | 4.75 | 2.375 | 2.625 |
| 2025-11-10 | 0 | 0 | 2026-02-20 | 4.75 | 2.375 | 2.625 |
| 2025-11-11 | 0.29 | 0.29 | 2026-02-27 | 4.75 | 2.5 | 2.625 |
| 2025-11-12 | 0 | 0.29 | 2026-03-06 | 4.875 | 2.625 | 2.625 |
| 2025-11-13 | 0.05 | 0.05 | 2026-03-13 | 4.875 | 2.625 | 2.625 |
| 2025-11-14 | 0.06 | 0.11 | 2026-03-20 | 5.125 | 2.5 | 2.75 |
| 2025-11-15 | 0.32 | 0.38 | 2026-03-27 | 5.5 | 2.75 | 3.125 |
| 2025-11-16 | 0.79 | 1.11 | 2026-04-03 | 6.5 | 3.125 | 3.5 |
| 2025-11-17 | 0 | 0.79 | 2026-04-10 | 8 | 3.875 | 4.125 |
| 2025-11-18 | 0 | 0 | 2026-04-17 | 9.5 | 4.875 | 5.125 |
| 2025-11-19 | 0 | 0 | 2026-04-24 | 11 | 5.5 | 5.875 |
| 2025-11-20 | 0 | 0 | 2026-05-01 | 11.875 | 6 | 6.5 |
| 2025-11-21 | 0 | 0 | 2026-05-08 | 12.25 | 6.25 | 6.625 |
| 2025-11-22 | 0 | 0 | 2026-05-15 | 12.625 | 6.375 | 6.75 |
| 2025-11-23 | 0 | 0 | 2026-05-22 | 12.5 | 6.375 | 6.875 |
| 2025-11-24 | 0 | 0 | 2026-06-05 | 12.75 | 6.625 | 6.875 |
| 2025-11-25 | 0 | 0 | 2026-06-12 | 12.875 | 6.5 | 7 |
| 2025-11-26 | 0 | 0 | 2026-06-19 | 13.75 | 6.875 | 7.375 |
| 2025-11-27 | 0 | 0 | 2026-06-26 | 14.25 | 7.125 | 7.625 |
| 2025-11-28 | 0 | 0 | 2026-07-03 | 14.25 | 7.25 | 7.75 |
| 2025-11-29 | 0 | 0 | 2026-07-10 | 14.25 | 7.375 | 7.75 |
| 2025-11-30 | 0 | 0 | 2026-07-17 | 14.375 | 7.25 | 7.75 |
| 2025-12-01 | 0.94 | 0.94 | 2026-07-24 | 14.5 | 7.375 | 7.875 |
| 2025-12-02 | 0 | 0.94 | 2026-07-31 | 14.5 | 7.375 | 7.875 |
| 2025-12-03 | 0 | 0 | 2026-08-07 | 14.625 | 7.375 | 7.875 |
| 2025-12-04 | 0 | 0 | 2026-08-14 | 14.625 | 7.5 | 7.875 |
| 2025-12-05 | 0 | 0 | 2026-08-21 | 14.625 | 7.375 | 8 |
| 2025-12-06 | 0 | 0 | 2026-08-28 | 14.875 | 7.5 | 8 |
| 2025-12-07 | 0 | 0 | 2026-09-04 | 14.875 | 7.5 | 8.125 |
| 2025-12-08 | 0 | 0 | 2026-09-11 | 15 | 7.625 | 8.125 |
| 2025-12-09 | 0 | 0 |   |   |   |   |
| 2025-12-10 | 0.6 | 0.6 |   |   |   |   |
| 2025-12-11 | 0 | 0.6 |   |   |   |   |
| 2025-12-12 | 0.24 | 0.24 |   |   |   |   |
| 2025-12-13 | 0.46 | 0.7 |   |   |   |   |
| 2025-12-14 | 0.66 | 1.12 |   |   |   |   |
| 2025-12-15 | 0.34 | 1 |   |   |   |   |
| 2025-12-16 | 0 | 0.34 |   |   |   |   |
| 2025-12-17 | 0 | 0 |   |   |   |   |
| 2025-12-18 | 0 | 0 |   |   |   |   |
| 2025-12-19 | 0 | 0 |   |   |   |   |
| 2025-12-20 | 0.1 | 0.1 |   |   |   |   |
| 2025-12-21 | 0 | 0.1 |   |   |   |   |
| 2025-12-22 | 0.26 | 0.26 |   |   |   |   |
| 2025-12-23 | 0 | 0.26 |   |   |   |   |
| 2025-12-24 | 0 | 0 |   |   |   |   |
| 2025-12-25 | 0 | 0 |   |   |   |   |
| 2025-12-26 | 0 | 0 |   |   |   |   |
| 2025-12-27 | 0 | 0 |   |   |   |   |

… (258 more rows in the original file)

**Sheet: Forecast**

| What the wedge would do through a winter with no drains |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| OW-3 monthly levels read daily by straight line, turned into VWP-1 level, then into rate. Shows how the block in its present condition would have moved in each past water year. |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   | Result | 2023-24 | 2024-25 | 2025-26 | Range |
|   |   |   |   |   | Movement Sept 15 to May 31 (in) | 26.6986 | 20.4441 | 16.2582 | 16 to 27 |
|   |   |   |   |   | Peak rate (in/day) | 0.3046 | 0.2785 | 0.2612 | 0.26 to 0.30 |
|   |   |   |   |   | First day above H0 after Oct 1 | 2023-11-27 | 2024-12-16 | 2025-11-19 |   |
|   |   |   |   |   | Days at or over Orange, Oct 5 to Jan 1 | 25 | 0 | 26 | 0 to 26 |
|   |   |   |   |   | Days at or over Orange, Oct 1 to May 31 | 119 | 74 | 64 | 64 to 119 |
|   |   |   |   |   | Highest VWP-1 level (EL) | 118.984 | 118.462 | 118.115 | 118.1 to 119.0 |
|   |   |   |   |   | Check: Jan 12 to June 1, 2026, worked (in) |   |   | 10.0455 |   |
|   |   |   |   |   | Check: same period, measured (in) |   |   | 10.6678 |   |
| Date | OW-3 level (EL) | VWP-1 level (EL) | Rate (in/day) | Season |   |   |   |   |   |
| 2023-09-15 | 132 | 104.023 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-09-16 | 132.081 | 104.093 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-09-17 | 132.161 | 104.163 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-09-18 | 132.242 | 104.234 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-09-19 | 132.323 | 104.304 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-09-20 | 132.403 | 104.374 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-09-21 | 132.484 | 104.444 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-09-22 | 132.565 | 104.514 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-09-23 | 132.645 | 104.584 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-09-24 | 132.726 | 104.655 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-09-25 | 132.806 | 104.725 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-09-26 | 132.887 | 104.795 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-09-27 | 132.968 | 104.865 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-09-28 | 133.048 | 104.935 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-09-29 | 133.129 | 105.005 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-09-30 | 133.21 | 105.076 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-01 | 133.29 | 105.146 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-02 | 133.371 | 105.216 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-03 | 133.452 | 105.286 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-04 | 133.532 | 105.356 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-05 | 133.613 | 105.426 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-06 | 133.694 | 105.496 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-07 | 133.774 | 105.567 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-08 | 133.855 | 105.637 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-09 | 133.935 | 105.707 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-10 | 134.016 | 105.777 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-11 | 134.097 | 105.847 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-12 | 134.177 | 105.917 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-13 | 134.258 | 105.987 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-14 | 134.339 | 106.058 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-15 | 134.419 | 106.128 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-16 | 134.5 | 106.198 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-17 | 134.69 | 106.363 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-18 | 134.88 | 106.528 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-19 | 135.07 | 106.694 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-20 | 135.26 | 106.859 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-21 | 135.45 | 107.024 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-22 | 135.64 | 107.189 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-23 | 135.83 | 107.355 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-24 | 136.02 | 107.52 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-25 | 136.21 | 107.685 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-26 | 136.4 | 107.85 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-27 | 136.59 | 108.016 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-28 | 136.78 | 108.181 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-29 | 136.97 | 108.346 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-30 | 137.16 | 108.512 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-10-31 | 137.35 | 108.677 | 0.0126 | 2023 |   |   |   |   |   |
| 2023-11-01 | 137.54 | 108.842 | 0.0126 | 2023 |   |   |   |   |   |

… (1,045 more rows in the original file)

… (9 more sheets in the original file: Stability, Slices, Bolts, Drains, Options, Runout, Kiln, Triggers, Checks)

## North\_Wall\_report.docx

[Open the file](output/North_Wall_report.docx) · Word document, 1.0 MB

Weskeag Cement & Lime Company, Mine Engineering, Portland. September 18, 2026. For the September 22 meeting: Dwight Peters, Linda Sullivan, Duane Knight.

[TABLE]

| **1. What is moving, how big, and why?**       | One block of **16,200 cubic yards (36,800 tons)**. It is 188 ft wide at the crest, 46 ft deep from crest to crack, and reaches down to 12 ft above the Level 3 floor. It slides in one piece on two clay-coated surfaces that meet under it. The second lift of Level 3 cut into the place where they meet last October and let it loose. **Water pressure now drives it.** Blasting does not, and it is not the thin slab in Kestrel's letter. |
|------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **2. What should we expect by spring?**        | It has slowed but not stopped: about 0.1 in a week. In the past three years the water rose to the level that speeds it up between November 19 and December 16. With no drains, expect **16 to 27 in more by the end of May**, fastest in April. We cannot rule out the whole block coming down.                                                                                                                                                 |
| **3. Can Level 4 start October 5?**            | **Some of it.** 4N-1 can start October 5. 4N-4 can start October 26 once the new floor road is in; its latest start is November 22. 4N-2 and 4N-3 lie under the block and stay closed. The two open blocks feed the kiln **through January 1**, so Linda needs the outage to start January 1, ten days early. From February 5 there is no approved source of stone.                                                                             |
| **4. Bolts, Duane's plan, or something else?** | **Something else: eight drain holes, \$105,300.** Allow \$166,000 in case a second round is needed. The bolts cost \$183,400 and only 6 of the 42 would reach sound rock. Taking off Level 1 makes a wet block less stable. The drains must be finished by **October 30**, before the water rises and while the rig is free. Drains slow the block. They do not make it safe to work under.                                                     |
| **5. What to measure, and when to pull out?**  | The average of five prisms, and water pressure at VWP-1. **Pull out of Level 4 at 0.10 in/day or 11.4 psi. Clear the pit at 0.20 in/day or 12.3 psi.** The first trigger in our present plan is 0.5 in/day. This wall has moved over a foot without reaching it.                                                                                                                                                                                |

**Decisions we need**

- **Dwight, by Wednesday, September 23:** approve drains up to \$166,000, and decline proposal 2291 as written.

- **Linda, by Friday, October 30:** call the refractory crew in for January 1. Start looking now for stone from February 5.

- **Duane, now:** closures in Section 2. New floor road before any Level 4 shot.

#### 1. How to use this report

This page is for the decision. Sections 2 and 3 are for the superintendent and shift bosses, one page each, and can be posted. Sections 4 to 8 give the evidence, the method and the options. Section 9 says where we disagree with Kestrel and the quarry. Section 10 lists what still has to be confirmed. The workbook, North_Wall_calculations.xlsx, carries the numbers and lets you change the inputs. EL is elevation in feet. Stations run west to east along the wall. Bearings are on the mine grid unless we say otherwise. Tons are short tons.

#### 2. Where people can and cannot go

(picture: Plan of the North Wall showing closed areas, open Level 4 blocks, the new floor road, sump P-3 and drain pads)

**Figure 1.** Keep-out areas and Level 4 blocks. Black dots are prisms on the block, green dots are prisms that have not moved. Blue lines are the drain holes.

| **Place**                                                                                   | **Rule from today**                                                                                                                        | **Opens again**                                          |
|---------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------|
| **Level 3 floor, Sta 2+50 to 6+50, toe to 300 ft off**                                      | Nobody in. Post it, and put a rock berm across both ends. The toe berm at 40 ft does not protect you here.                                 | When this office says so in writing                      |
| **Present floor road**                                                                      | Closed in front of the wall. East Wall trucks stop until the new road is in: near edge at least 300 ft off the toe, about four dozer days. | Does not reopen. It runs through all four Level 4 blocks |
| **Sump P-3 (58 ft off the toe)**                                                            | No more refuelling trips. One planned entry to pull the pump, then set it outside the red area. If water ponds there meanwhile, let it.    | Does not reopen here                                     |
| **Crest and crest road, Sta 3+00 to 6+00, 150 ft back; Level 1 and 2 berms, same stations** | Closed. No walks to the crack pins on Fridays. No machines. Crest traffic goes around, more than 150 ft behind the crest.                  | When this office says so in writing                      |
| **Loose block at NP-08**                                                                    | Leave it alone. No scaling from the berm.                                                                                                  | With the permanent fix                                   |
| **4N-1 and 4N-4**                                                                           | Open on the dates in Section 7. Nobody parks, eats or waits within 50 ft of the red line.                                                  | Open, unless Orange or Red                               |
| **Drain pads, Sta 2+40 and 6+60**                                                           | Open to the drill crew on Green or Yellow only. Check and scale the faces above first. Keep a spotter.                                     | Closed on Orange                                         |

**Entry permit.** Four jobs inside the red area may be done once each, on Green, in dry weather, with the superintendent's signature and a lookout: pull P-3, put the two water loggers on radio, drill the new piezometer behind crack TC-1, and set the barriers. Federal rules (30 CFR 56.3200) also require dangerous ground to be posted and barred until it is corrected.

#### 3. What to measure and when to pull out

Watch two things. Either one is enough to change the stage. Use the average of prisms NP-03, NP-04, NP-05, NP-07 and NP-11, measured down the slide line from the January 12 reading. Do not use NP-08. It sits on its own loose block.

| **Stage**              | **Prism average**               | **VWP-1 (VWP-2)**      | **Rain**         | **What to do**                                                                                                                              |
|------------------------|---------------------------------|------------------------|------------------|---------------------------------------------------------------------------------------------------------------------------------------------|
| **Green**              | Under 0.03 in/day               | Under 10.1 psi (6.3)   |                  | Work outside the red area. Prisms twice a week. Read water every day.                                                                       |
| **Yellow**             | 0.03 in/day over 3 days or more | 10.1 psi, EL 112 (6.3) | 2 in in two days | Prisms every day. Call Mine Engineering the same day. Brief both shifts.                                                                    |
| **ORANGE: pull out**   | 0.10 in/day                     | 11.4 psi, EL 115 (7.5) |                  | Everyone and all equipment out of Level 4 and off the drain pads. Floor road closed. No blasting anywhere in the pit. Readings every shift. |
| **RED: clear the pit** | 0.20 in/day                     | 12.3 psi, EL 117 (8.3) |                  | Everyone out of the pit. Guard the ramps. Call Mine Engineering and Dwight.                                                                 |

- **If you cannot see it, go up one stage.** This means no prism reading when one is due, or no water reading for 24 hours. The logger battery died for four days in May.

- **If rock falls, a new crack opens, or the wet streak at Sta 4+35 suddenly runs hard or stops,** pull out first and call after.

- **To go back down a stage** you need two readings in a row below the number, water falling for three days, and a call to Mine Engineering.

- **Always report movement since January 12,** not just since the last reading. From November 1 to May 31, read the prisms every day.

**Why these numbers.** Above EL 113 at VWP-1 the rate climbs about 0.05 in/day for each foot of water. EL 115 gives 0.10 and EL 117 gives 0.20. The fastest it has moved is 0.29 in/day, in April. This year Orange would have begun on March 27 and again on June 13. In June, water went from Yellow to Orange in one day, which is why rain is on the list. The five-prism average is good to about 0.03 in between two readings, so a 0.10 in/day change shows in one day.

These numbers replace Sections 7 and 8 of the Ground Control Plan for the North Wall. The plan calls anything under 0.02 ft between readings "no movement". Read twice a week, that can hide 0.07 in/day. This office owns the plan and needs to issue the change before October 5.

#### 4. What is moving

The block sits between two surfaces. One is the clay-coated edge of a dark dike. The other is a seam of gouge (ground-up rock) parallel to the layering. They slope toward each other like the sides of a boat hull and meet in a line that runs down to the south at 34 degrees. Crack TC-1 is the back of the block. Cracks TC-2 and TC-3 are where the two surfaces reach the crest. The line comes out of the Level 3 face at Sta 4+35, EL 27, exactly where Luz Li found the clay smear and the wet streak.

(picture: Cross section of the North Wall with the moving block, water levels, quoted bolts and drain hole)

**Figure 2.** Section along the slide line, looking west. The bolts stop inside the moving block. Points off the section are shown at their own elevation.

Six separate sets of readings agree on this shape:

| **Evidence**                                  | **Dike contact (dip / direction)** | **Gouge seam (dip / direction)** | **Slide direction (plunge / bearing)** |
|-----------------------------------------------|------------------------------------|----------------------------------|----------------------------------------|
| **August drone and GPS traces, plane fit**    | 51.9 / 125                         | 49.1 / 238                       | 33.8 / 183                             |
| **June face mapping, three levels**           | 51 to 53 / 123 to 126              | 48 to 50 / 237 to 239            |                                        |
| **Televiewer, two boreholes**                 | 52 / 124 to 126                    | 49 to 50 / 237 to 239            |                                        |
| **Borehole depths against the fitted planes** | within 0.2 ft                      | within 0.1 ft                    |                                        |
| **Scratches on the surfaces, three places**   |                                    |                                  | 33 to 35 / 182 to 185                  |
| **Five prisms, January to September**         |                                    |                                  | 33.7 / 183.5                           |

The prisms also show that it is one block. Since January 12 the crest prism moved 13.5 in and the prism 100 ft lower moved 13.2 in, in the same direction. NP-12, below the line at EL 21, has not moved, and neither have the prisms either side. From the crack widths we put total slip since cracking began at about 18 in.

##### Why the mapping needed converting

Three norths are in use. The Brunton readings are magnetic, the televiewer is true north, and the prisms are on the mine grid. To put a magnetic reading on the grid, take off 36.7 degrees (15.2 for declination, 21.5 for the grid). Kestrel compared joint set J3 at 185 magnetic with prisms at 183 on the grid. On the same grid J3 slopes toward 148, which is 35 degrees away from the movement. J3 is also too small: the longest of 43 traces is 7.5 ft, and the slab would need a surface 180 ft long.

(picture: Two stereonets comparing the directions before and after conversion to mine grid)

**Figure 3.** Left: J3 and the prisms seem to match when the two norths are mixed. Right: on one grid, the movement follows the line where the dike contact and the gouge seam meet.

We also corrected the survey. The loader bumped the instrument pier before May 18, and every reading since then is off by 0.044 ft east, 0.031 ft south and 0.013 ft up. Both reference prisms show the same jump. Left in, it turns the measured direction by about 3 degrees.

#### 5. What is causing it

**The cut let it loose.** Until last fall the bottom of the slide line was buried behind the Level 3 face. The second lift, EL 40 to EL 15, was mucked to the face at Sta 4+00 to 4+80 on October 29, 2025, and the line comes out at EL 27. Pedro found TC-1 on December 9. Water was just as high in April 2024 and April 2025 as in April 2026, with no report of cracks. The water was not new. The open face was.

**Water drives it.** The two piezometers sit right on the two surfaces. When VWP-1 is below about EL 113, the block creeps about 0.013 in/day. Above that it speeds up in step with the water. That one rule explains 99 percent of the change in rate across 50 readings (Figure 5).

(picture: Time series of wedge movement, rate, VWP-1 level, blast vibration and rain)

**Figure 4.** Movement, rate, water, blasting and rain, January to September 2026.

**Blasting does not drive it.** The records give a clean test:

| **Period**                               | **Shots within 300 ft** | **Water at VWP-1**            | **What the block did**                                     |
|------------------------------------------|-------------------------|-------------------------------|------------------------------------------------------------|
| **March 23 to April 27, kiln reline**    | 0                       | Rose to its highest, EL 118.6 | Moved 7.3 in, over half the year's total. Peak 0.29 in/day |
| **April 27 to June 8, trim shots**       | 7                       | Fell                          | Slowed from 0.17 to 0.01 in/day                            |
| **June 8 to 22, storm (4.1 in of rain)** | 0                       | Rose 8 ft                     | Sped up to 0.16 in/day, before the June 19 stand-down      |
| **After June 19, stand-down**            | 0                       | Fell                          | Slowed as the water fell                                   |

(picture: Scatter plot of movement rate against VWP-1 level)

**Figure 5.** Rate against water level. Readings that include a nearby shot fall on the same line as the rest.

Three shots did go over our 2.0 in/s crest limit: November 4 (3.79), December 11 (2.04) and March 19 (2.31). The November shot came six days after the cut and may have helped start the crack. We have no readings that early, so we cannot say. The March shot added no more than 0.1 in.

**NP-08 and the June 4 shot.** The 2.7 in jump was already in the 7:10 a.m. reading that day. The shot was at 11:42 a.m. Over the next four days NP-08 did not move at all. Its May jump also came with no shot in between. It is a loose block about 6 x 8 x 10 ft, turning on its own joint.

#### 6. How stable is it, and what comes next

We worked out the factor of safety: the strength holding the block divided by the force pushing it. At 1.0 the two are equal. The block slides along the line, friction acts on both surfaces, and water pushes on both surfaces and in the crack.

- **Strength.** We used the lab's residual values, 31 degrees on the contact and 32 on the seam, with no cohesion. The block has slid about 18 in and the lab reached residual in 1.6 in. Peak strength is gone.

- **Water.** Both piezometers show one even slope of water up from the wet streak, every day of the record. Behind them, nothing measures it. We took the level at TC-1 as equal to well OW-3. **This is our largest assumption.**

- **Check.** With no adjusting, the method gives 1.03 at the level where movement picks up and 0.97 at the April peak. That is what a block on the edge should give.

Factor of safety = (N1 tan 31 + N2 tan 32) / S. N1 and N2 are the forces square to the contact and the seam after water pressure is taken off. S is the push down the line. In tons:

| **Case**             | **Weight** | **Water on contact** | **Water on seam** | **Water in TC-1** | **N1** | **N2** | **S**  | **Strength** |
|----------------------|------------|----------------------|-------------------|-------------------|--------|--------|--------|--------------|
| **Today**            | 36,799     | 996                  | 1,000             | 268               | 18,016 | 19,706 | 20,692 | 23,139       |
| **Picks up, EL 113** | 36,799     | 1,961                | 1,969             | 736               | 16,867 | 18,581 | 21,081 | 21,745       |
| **April peak**       | 36,799     | 2,610                | 2,622             | 1,121             | 16,065 | 17,801 | 21,400 | 20,776       |
| **Drains at target** | 36,799     | 1,159                | 1,164             | 338               | 17,825 | 19,518 | 20,751 | 22,907       |

| **Case**                                                   | **Water at VWP-1** | **Factor of safety** |
|------------------------------------------------------------|--------------------|----------------------|
| **Today**                                                  | EL 103             | 1.12                 |
| **Movement picks up**                                      | EL 113             | 1.03                 |
| **June storm peak**                                        | EL 116.5           | 0.99                 |
| **April peak**                                             | EL 118.6           | 0.97                 |
| **A June-size storm on an April peak (beyond the record)** | EL 126             | 0.87                 |
| **Drains working to target, wettest time**                 | EL 105             | 1.10                 |
| **Fully drained, the best drains could do**                | none               | 1.20                 |
| **Our plan requires, with people or roads below**          |                    | **1.30**             |

**How sure are we?** One degree of friction either way changes the answer by 0.04. We also ran the opposite water assumption, with low water at the back and friction cut to fit. That gives 1.00 at the April peak and 1.11 fully drained. Every option ranks the same way. Use these numbers to compare choices. Do not treat 1.03 and 1.10 as exact margins.

##### Between now and spring

OW-3 has three years of monthly readings and tracks VWP-1 closely. Running each past winter through the rate rule shows what the block would do in its present state:

| **If this winter is like** | **Reaches EL 113** | **Moves by May 31** | **Fastest** | **Days at Orange or worse** |
|----------------------------|--------------------|---------------------|-------------|-----------------------------|
| **2023 to 2024**           | November 27        | 27 in               | 0.30 in/day | 119                         |
| **2024 to 2025**           | December 16        | 20 in               | 0.28 in/day | 74                          |
| **2025 to 2026**           | November 19        | 16 in               | 0.26 in/day | 64                          |

(picture: Three past water years compared with the trigger levels and the drain window)

**Figure 6.** Past water levels, read as VWP-1. Every winter crosses the line. The rig is free in October, before the rise.

The rule matches what we measured: it gives 10.0 in for January 12 to June 1, and the prisms moved 10.7 in. It assumes the block keeps creeping. It cannot predict a sudden failure. The block has no rock holding its toe, and a wetter month than any in this record would take it outside what we have seen. Plan for it to fall, and keep people out of where it would land.

#### 7. Level 4 and the kiln

##### How far could it run?

If the block came down with no run at all, the broken rock would pile up to about 116 ft off the toe. That already covers P-3 at 58 ft and the floor road at 75 ft. Published averages for slides of this size give 146 to 298 ft off the toe on an open floor (Corominas, 1996). We set 300 ft. To the sides, allowing 30 degrees of spread from the Level 2 berm, debris stays between Sta 2+59 and 6+14 at the far edge of the blocks. 4N-1 ends at 2+50 and 4N-4 begins at 6+50. This is judgment and averages, not a model, which is one reason Orange also empties those two blocks.

| **Block**                  | **Kiln stone (tons)** | **Days of feed** | **Answer**                                                               | **Latest first shot** |
|----------------------------|-----------------------|------------------|--------------------------------------------------------------------------|-----------------------|
| **4N-1, Sta 0+50 to 2+50** | 64,000                | 22               | **Yes, October 5.** Drill comes down Ramp 2 and works from the west end  | October 31            |
| **4N-2, Sta 2+50 to 4+50** | 71,000                | 24               | **No.** Under the block                                                  |                       |
| **4N-3, Sta 4+50 to 6+50** | 70,000                | 24               | **No.** Under the block                                                  |                       |
| **4N-4, Sta 6+50 to 8+50** | 58,000                | 20               | **Yes, October 26,** moved up from December 14. Needs the new floor road | November 22           |

**Before the first shot in 4N-1, all of these must be true:**

- The red area is posted and bermed, P-3 is out, and the new floor road is carrying the East Wall trucks.

- The new pull-out numbers are issued, and both shifts have been through them.

- Both VWPs are on radio, and the prism average is being reported since January 12. The blast seismograph is on the crest too, so move it clear of the closed area at the same time.

- The drain order is signed. The drains do not have to be finished.

- The closest holes are loaded to 220 lb per delay or less in 4N-1, and 245 lb in 4N-4. From our own log, that keeps the crest under 2.0 in/s 19 times in 20. Clear the drain crew for each shot.

Starting early matters for a second reason. At the pace in the July schedule, 21 to 25 days a block, both blocks would be mined by about November 20, before the water is likely to rise. In two of the last three years there would have been about 25 Orange days before January 1, with Level 4 shut.

##### Can Linda keep the kiln fed?

(picture: Timeline of Level 4 blocks, drains, kiln feed and outage)

**Figure 7.** Stone supply with 4N-1 and 4N-4 only. Red dashed lines are the latest first shots.

**Through January 1, yes.** The two blocks hold 122,000 tons, or 42 days at 2,900 tons. November 21 plus 42 days ends on January 1. If the outage stays at January 11, the kiln is nine days and 25,900 tons short. If the crew comes ten days early, the gap closes with about one day to spare.

**From February 5, not yet.** If the outage keeps its length, the kiln restarts February 5 and needs stone that only 4N-2 and 4N-3 hold. Their first shot would have to be by January 15, behind an approved permanent fix. We do not think that is likely enough to plan on. Linda should price outside stone, or a longer outage, now.

#### 8. What to do about the wall

| **Option**               | **Factor at EL 113 water** | **Factor at April water** | **Cost**               | **People on the block?** | **Finding**                                                               |
|--------------------------|----------------------------|---------------------------|------------------------|--------------------------|---------------------------------------------------------------------------|
| **Do nothing**           | 1.03                       | 0.97                      | \$0                    | No                       | 16 to 27 in more by May 31                                                |
| **Bolts, proposal 2291** | 1.04                       | 0.98                      | \$183,400              | 15 days, on the block    | 6 of 42 bars reach sound rock. If all 42 somehow held at full yield: 1.11 |
| **Take off Level 1**     | 0.98                       | 0.94                      | Own machine            | Two weeks, on the block  | Worse. Less weight means less grip, and the water pressure stays          |
| **Drains (recommended)** | 1.10                       | 1.10                      | \$105,300 to \$166,000 | No                       | Keeps the water at summer level through the winter                        |

(picture: Factor of safety curves for the options)

**Figure 8.** Factor of safety against water level. Nothing on offer reaches 1.3.

**Bolts.** Ten bars start outside the block. Twenty-six end inside it. Six cross a sliding surface with 5 ft of anchorage, all at the thin edges. In the middle, the surface is up to 86 ft along the bar, and the bars are 20 ft. All 42 at full yield come to 1,239 tons against about 21,000 tons of push.

**Taking off Level 1.** This would remove 10,200 of the 16,200 cubic yards. The strength here is all friction, so it falls with the weight. A dry block comes out the same, 1.20, with or without Level 1. A wet one gets worse. It would also put the excavator inside TC-1 for two weeks.

##### The drain holes

Eight holes, 245 to 295 ft long and 2,215 ft in all, at Atlantic's quoted \$41 a foot plus \$14,500 to mobilize. Four start near Sta 2+40 and four near Sta 6+60, at the Level 3 toe and outside the red area. The rig needs a 25 ft pad, so it will not fit on the 20 ft berms. The holes run 12 to 18 degrees up, at 25 to 30 degrees to the face. Each crosses both surfaces 9 to 26 ft below the slide line, in rock that is not moving, so the block will not shear them off. The list is on the Drains sheet.

- **Time and cost.** Eleven shifts: start September 28, done about October 13. A second round of four holes takes six more shifts, October 22 to 29. With a week of standby at \$310 an hour, both rounds come to about \$166,000. The rig is booked elsewhere from November 2.

- **Target.** VWP-1 no higher than EL 105 (7.1 psi) at the wettest time.

- **Test 1, one week after the last hole, by October 21:** VWP-1 at least 3 ft below what OW-3 predicts. If not, drill the second round while the rig is here.

- **Test 2, when OW-3 reaches 78 ft below its measuring point:** VWP-1 at or below EL 105. With no drains it would be at EL 113.

- **Keep them running.** Pipe the water to the new sump, protect the outlets from freezing, and log the flow each week. Read OW-3 weekly from October 1.

The 1.10 is a target. We have no flow test to prove the drains will reach it, so the triggers and closures stay in force either way. Even with good drains, expect about 0.1 in of creep a week.

##### What it would take to open 4N-2 and 4N-3

Full drainage gives 1.20 at best, and the plan requires 1.30. So 4N-2 and 4N-3 need drains plus something more. With drains at target, the gap is about 2,700 tons of support. In rough size, that is a rock buttress on the Level 3 floor of at least 2,500 cubic yards, or about 23 anchors of 246 kips each, long enough to pass the surfaces. The third choice is to take the whole block off from the top, all 16,200 cubic yards. None of these is a design. We propose to bring a sized and priced choice by November 6, for a decision by November 13.

#### 9. Where we disagree, and why

| **Who said it**                                                                  | **Our finding**                                                      | **Why**                                                                                                                                |
|----------------------------------------------------------------------------------|----------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| Kestrel: planar sliding on J3, matching within two degrees                       | No. The block slides on the dike contact and the gouge seam together | 185 was magnetic and 183 was mine grid. On one grid J3 is 35 degrees off. Longest J3 trace is 7.5 ft                                   |
| Kestrel: neither the seam nor the contact can be the sliding surface             | True of each one alone. Together they are                            | They meet on a line at 34 degrees toward 183, the same as the prisms and the scratches                                                 |
| Kestrel: 10 to 15 ft slab, 6,500 cu yd, likely to ravel in pieces                | 16,200 cu yd, moving as one                                          | TC-1 is 46 ft back. Top and bottom prisms moved within 0.6 in of each other                                                            |
| Kestrel and Duane: no water, the standpipe is dry                                | Water is the driver                                                  | SP-1 stops at EL 121.5. The highest level at VWP-1 was EL 118.6. It is too short to see the water, and was damp at the bottom in April |
| Kestrel: peak friction and 2 psi cohesion                                        | Use residual, 31 and 32 degrees, zero cohesion                       | About 18 in of slip has used up the peak strength                                                                                      |
| Kestrel: bolts raise the factor from 1.1 to 1.5, then no reason to delay Level 4 | 1.03 to 1.04. 4N-2 and 4N-3 stay closed                              | Six of 42 bars reach sound rock                                                                                                        |
| Duane: we shook it loose and it has settled                                      | Blasting is not driving it, and it has not settled                   | Half the movement came in five weeks with no shots. It slowed because the water fell                                                   |
| Duane: the wet streak has always been there                                      | Yes, since the face was opened. It is where the slide line comes out | It ran hard in April and June, when the block moved fastest                                                                            |
| Duane: take the weight off and it can't push                                     | It makes a wet block less stable                                     | Factor falls from 1.03 to 0.98                                                                                                         |
| Lucas: ten weeks with no movement to report                                      | It moved 0.8 in from July 2 to September 11                          | Each step was under the 0.02 ft rule. The rule is at fault, not the surveyor                                                           |
| Notes: P-3 and the floor road are outside the toe berm                           | Both are in the landing area                                         | The 40 ft berm is sized for bench rockfall                                                                                             |
| Ground Control Plan: no structure longer than one bench                          | There are two                                                        | The dike was not found in 2023. The wall design needs to be redone for this wall                                                       |

Kestrel had the direction of movement right, and did see the seam and the contact. Duane is right that the stand-down came as the wall slowed, and that NP-08 is loose. Kestrel did not have the August survey. We suggest sending them this report and asking for a reply.

#### 10. What still has to be confirmed

We worked from records up to September 11 and did not visit the site for this report. Names are our suggestion.

| **What**                                                                                                                    | **Who**          | **By**                                   | **If it turns out otherwise**                           |
|-----------------------------------------------------------------------------------------------------------------------------|------------------|------------------------------------------|---------------------------------------------------------|
| Survey pier TS-1 stands outside the red area. It is not on the August drawing                                               | Lucas West       | Sept 22                                  | Move it before the winter readings start                |
| November 20 still holds with the East Wall trucks stopped for about four days                                               | Linda Sullivan   | Sept 22                                  | 4N-1 has 26 days in hand                                |
| Atlantic can drill these angles so close to the face, at the quoted rates, and will hold the rig September 28 to October 30 | Duane Knight     | Sept 23                                  | We adjust collars and lengths the same day              |
| A block can be mined in 21 to 25 days, and there is room to stockpile 122,000 tons                                          | Pedro Aguilar    | Sept 25                                  | Re-run the Kiln sheet                                   |
| Both water loggers on radio                                                                                                 | Luz Li           | Oct 2                                    | No first shot in 4N-1                                   |
| Refractory crew for January 1, and whether the outage keeps its 35 days                                                     | Linda Sullivan   | Oct 30                                   | 25,900 tons short                                       |
| Water level at the back of the block. One new piezometer just behind TC-1. No price in hand                                 | Mine Engineering | Nov 6                                    | Re-run the Stability sheet. This is our main assumption |
| Drain test 1                                                                                                                | Mine Engineering | Oct 21                                   | Second round before October 30                          |
| Minor seam mapped at Sta 5+47, Level 1 (11 ft trace). If it runs deep, Level 4 could free a larger block                    | Luz Li           | Before any work in 4N-2 or 4N-3          | Larger block, new analysis                              |
| Each new Level 4 face mapped for dikes and seams                                                                            | Luz Li           | Before the next shot, not within 30 days | Stop and call this office                               |

##### Dates that matter

| **Now**                          | Close the floor road, P-3, the crest and the berms. Start the new road |
|----------------------------------|------------------------------------------------------------------------|
| **Sept 23**                      | Sign for drains. Ask Atlantic to hold the rig to October 30            |
| **Sept 28**                      | Drain rig starts                                                       |
| **Oct 5**                        | First shot in 4N-1, if the list in Section 7 is complete               |
| **Oct 26**                       | First shot in 4N-4                                                     |
| **Oct 30**                       | Drains finished, both rounds. Refractory crew booked                   |
| **Nov 1**                        | Daily prism readings start                                             |
| **Nov 6 and 13**                 | Permanent fix: our proposal, then the decision                         |
| **Mid-November to mid-December** | Water expected to reach the level that matters                         |
| **Jan 1 to Feb 4**               | Kiln outage, ten days early                                            |

**Limits.** The friction values come from four shear tests. Block size comes from a survey good to about half a foot. The crack is taken as vertical. The bolt check assumes the rows are centered on Sta 4+40, because the proposal gives no start stations. Anything after September 11 is not in here.

Prepared by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Checked by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_ Approved by: \_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_\_
