# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## HAR-2291\_Flood\_Model.xlsx

[Open the file](output/HAR-2291_Flood_Model.xlsx) · Excel workbook, 178 KB

**Sheet: Summary**

| Tannery Road Substation, Harwell NH: flood levels and yard grade |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Project HAR-2291. Cold Spring River. Elevations ft NAVD88. |   |   |   |   |   |   |   |
| Minimum finished yard grade (ft NAVD88) |   |   |   | 246.6 |   |   |   |
| Minimum control house floor and tops of equipment foundations |   |   |   | 247.6 |   |   |   |
| 100-year at XS-8, proposed, + 2.0 ft |   |   |   | 246.155 |   |   |   |
| 500-year at XS-8, proposed, + 1.0 ft (governs) |   |   |   | 246.567 |   |   |   |
| Design flood elevation (higher of the two; SDS-C-114, 3.1) |   |   |   | 246.567 |   |   |   |
| Water levels at the site (ft NAVD88) |   |   |   |   |   |   |   |
| Flood | Upstream limit of yard (XS-8, RS 3240) |   |   | Downstream limit of yard (XS-7, RS 2890) |   |   | Largest rise anywhere in the reach (ft) |
|   | Existing | Proposed | Change | Existing | Proposed | Change |   |
| 10-year | 241.91 | 241.91 | 0 | 241.23 | 241.23 | 0 | 0 |
| 50-year | 243.47 | 243.53 | 0.06 | 242.78 | 242.75 | -0.03 | 0.2 |
| 100-year | 244.03 | 244.15 | 0.12 | 243.43 | 243.34 | -0.09 | 0.36 |
| 500-year | 245.34 | 245.57 | 0.23 | 244.88 | 244.69 | -0.19 | 0.67 |
| Change at every section is on the Profiles sheet. |   |   |   |   |   |   |   |
| Need to know |   |   |   |   |   |   |   |
| Terry | The fill meets the slope short of the line on C-102. Existing ground is about 248.6 at STA 562.0 (XS-7) and 248.5 at STA 571.0 (XS-8). A yard at 246.6 meets it near STA 553 and STA 562. Please fix the tie line or show how the last 9 ft is graded. Flood levels do not change either way. |   |   |   |   |   |   |
| Terry | Flood levels depend on where the wall is, not on the yard grade, as long as the yard stays above the 500-year level. The wall will stand about 5 ft above existing ground at both ends of the river face. If the wall face moves toward the river, the model has to be rerun. |   |   |   |   |   |   |
| Terry, Christopher | 246.6 has 0.03 ft to spare before it rounds to 246.7. Raising the cobble-channel n from 0.047 to 0.048, which fits the marks nearly as well, gives 246.7. If 0.1 ft is affordable, 246.7 covers the close alternatives in the table on the Calibration sheet. With every n at the top of Ryan's range the … |   |   |   |   |   |   |
| Christopher | Calibration: channel n was raised from 0.035 to 0.039 (sand and gravel) and from 0.042 to 0.047 (cobble). Overbank values are Ryan's first estimates. All seven Good and Excellent marks are within 0.11 ft. HWM-7 (Poor) was left out because it is higher than HWM-8 upstream of it. |   |   |   |   |   |   |
| Christopher | The dam rating and staff gage are in NGVD29. Starting levels were lowered 0.71 ft to NAVD88. The model is a standard-step solution, not HEC-RAS. The Hand Check sheet works any step from the survey points. |   |   |   |   |   |   |
| Fatima (Town) | The largest 100-year rise is 0.36 ft at XS-9, 380 ft upstream of the yard, against the 1.0 ft limit. At 18 Dudley Lane (RS 4180) it is about 0.2 ft. Levels drop 0.09 ft at XS-7 because water speeds up past the wall. A 0.02 ft rise remains at XS-13, where the survey ends; the Mill Street bridge, 340 … |   |   |   |   |   |   |

**Sheet: Model Inputs**

| Model inputs |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Blue = input or solver output typed in. Black = formula. Elevations ft NAVD88 unless noted. |   |   |   |   |   |   |   |   |   |
| Discharges (memo WR-26-007) |   |   |   |   |   |   |   |   |   |
| Flood | XS-5 to XS-13, above Dudley Brook (cfs) | XS-1 to XS-4, below Dudley Brook (cfs) | Rating entry below: gage (NGVD29) | Rating entry below: cfs | Rating entry above: gage (NGVD29) | Rating entry above: cfs | Headwater gage reading (NGVD29) | Starting water level at XS-1 (NAVD88) |   |
| 10-year | 4030 | 4480 | 240 | 4080 | 240.5 | 4890 | 240.247 | 239.537 |   |
| 50-year | 6090 | 6770 | 241.5 | 6670 | 242 | 7640 | 241.552 | 240.841 |   |
| 100-year | 7080 | 7870 | 242 | 7640 | 242.5 | 8610 | 242.119 | 241.409 |   |
| 500-year | 9690 | 10780 | 243 | 9690 | 243.5 | 10850 | 243.47 | 242.76 |   |
| December 18, 2023 | 5500 | 6120 | 241 | 5760 | 241.5 | 6670 | 241.198 | 240.488 |   |
| NGVD29 to NAVD88: subtract (ft) | 0.71 | Dam rating sheet; confirmed by the survey tie to the staff gage. |   |   |   |   |   |   |   |
| Manning's n |   |   |   |   |   |   |   |   |   |
| Cover | First estimate (memo) | Low end of range | High end of range | Adopted, all runs | Within range? | Where used |   |   |   |
| Channel: sand and gravel | 0.035 | 0.03 | 0.042 | 0.039 | Yes | XS-1, XS-2, XS-3, XS-4, XS-5, XS-6 |   |   |   |
| Channel: cobble and boulder | 0.042 | 0.038 | 0.055 | 0.047 | Yes | XS-7, XS-8, XS-9, XS-10, XS-11, XS-12, XS-13 |   |   |   |
| Woods | 0.1 | 0.08 | 0.14 | 0.1 | Yes | XS-1, XS-2, XS-3, XS-5, XS-6, XS-7, XS-8, XS-9, XS-10, XS-11, XS-12, XS-13 |   |   |   |
| Brush | 0.07 | 0.05 | 0.1 | 0.07 | Yes | XS-2, XS-3, XS-4, XS-5, XS-6, XS-7, XS-8, XS-9, XS-10, XS-13 |   |   |   |
| Hayfield | 0.04 | 0.03 | 0.05 | 0.04 | Yes | XS-3, XS-4, XS-5, XS-6, XS-7, XS-8, XS-9, XS-10, XS-11, XS-12 |   |   |   |
| Lawn / yards | 0.04 | 0.03 | 0.055 | 0.04 | Yes | XS-9, XS-10 |   |   |   |
| Gravel yard (existing substation) | 0.025 | 0.022 | 0.032 | 0.025 | Yes | XS-7, XS-8 |   |   |   |
| Sections, reach lengths and fill limits (survey job 25-318; drawing HAR-2291-C-102 Rev B) |   |   |   |   |   |   |   |   |   |
| Section | River station (ft) | Left top of bank (STA) | Right top of bank (STA) | Streambed low point (ft) | Length to next d/s section: left (ft) | Length to next d/s section: channel (ft) | Length to next d/s section: right (ft) | Proposed fill: wall face (STA) | Proposed fill: tie to slope (STA) |
| XS-1 | 210 | 165.2 | 300.5 | 225.9 |   |   |   |   |   |
| XS-2 | 640 | 212.6 | 334.2 | 227.1 | 440 | 430 | 420 |   |   |
| XS-3 | 1120 | 246.8 | 361.3 | 227.6 | 480 | 480 | 480 |   |   |
| XS-4 | 1580 | 282.8 | 402.5 | 229 | 450 | 460 | 470 |   |   |
| XS-5 | 2070 | 202.9 | 306.8 | 229.5 | 475 | 490 | 505 |   |   |
| XS-6 | 2540 | 158.1 | 267.2 | 231.2 | 460 | 470 | 485 |   |   |
| XS-7 | 2890 | 145.2 | 244.1 | 231.5 | 350 | 350 | 355 | 332 | 562 |
| XS-8 | 3240 | 139.8 | 244.6 | 232.3 | 355 | 350 | 345 | 329 | 571 |
| XS-9 | 3620 | 173.9 | 276.5 | 232.6 | 390 | 380 | 365 |   |   |
| XS-10 | 4100 | 218.1 | 321.9 | 234.2 | 495 | 480 | 460 |   |   |
| XS-11 | 4610 | 205.2 | 300.7 | 234.6 | 525 | 510 | 495 |   |   |
| XS-12 | 5080 | 168.7 | 267 | 236 | 470 | 470 | 470 |   |   |
| XS-13 | 5560 | 142.6 | 239.4 | 236.5 | 470 | 480 | 490 |   |   |
| Loss coefficients (SDS-C-114, 4.2) |   |   |   | Method |   |   |   |   |   |
| Contraction | 0.1 |   |   | One-dimensional, steady, subcritical standard-step solution of the energy equation, solved upstream from XS-1. HEC-RAS was not used. |   |   |   |   |   |
| Expansion | 0.3 |   |   |   |   |   |   |   |   |
| Gravity (ft/s²) | 32.174 |   |   | Conveyance: one sub-area for each cover type on the overbanks and one for the channel; K = 1.486/n × A × R^(2/3). Left, channel and right totals give the velocity-head coefficient (alpha). |   |   |   |   |   |
| Harwell Dam headwater rating, Table No. 4 |   |   |   | Friction slope: average conveyance, \[(Q1+Q2)/(K1+K2)\]². Friction loss uses the flow-weighted reach length. |   |   |   |   |   |
| Gage (NGVD29) | Discharge (cfs) |   |   | Contraction coefficient applies when velocity head drops going upstream, expansion when it rises. |   |   |   |   |   |
| 236 | 0 |   |   |   |   |   |   |   |   |
| 236.5 | 170 |   |   | Proposed fill: full-height blocked obstruction at XS-7 and XS-8 between the stations listed above. The wet face of the wall is added to wetted perimeter, with the n of the ground beside it. |   |   |   |   |   |
| 237 | 490 |   |   |   |   |   |   |   |   |
| 237.5 | 910 |   |   | All ground below the water level carries flow. There are no ineffective-flow areas; the Calibration sheet shows the effect of adding one behind the wall. |   |   |   |   |   |
| 238 | 1410 |   |   |   |   |   |   |   |   |
| 238.5 | 1990 |   |   | Critical depth: the water level with the least specific energy (water level + alpha V²/2g). |   |   |   |   |   |
| 239 | 2620 |   |   |   |   |   |   |   |   |
| 239.5 | 3320 |   |   | Froude number is for the channel: channel velocity / √(g × channel area / channel top width). |   |   |   |   |   |
| 240 | 4080 |   |   |   |   |   |   |   |   |
| 240.5 | 4890 |   |   |   |   |   |   |   |   |
| 241 | 5760 |   |   |   |   |   |   |   |   |
| 241.5 | 6670 |   |   |   |   |   |   |   |   |
| 242 | 7640 |   |   |   |   |   |   |   |   |
| 242.5 | 8610 |   |   |   |   |   |   |   |   |
| 243 | 9690 |   |   |   |   |   |   |   |   |
| 243.5 | 10850 |   |   |   |   |   |   |   |   |
| 244 | 12080 |   |   |   |   |   |   |   |   |
| 244.5 | 13370 |   |   |   |   |   |   |   |   |
| 245 | 14720 |   |   |   |   |   |   |   |   |
| 245.5 | 16120 |   |   |   |   |   |   |   |   |

… (7 more rows in the original file)

**Sheet: Calibration**

| Calibration to the December 18, 2023 flood |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 5,500 cfs above Dudley Brook, 6,120 cfs below. Computed level at each mark is interpolated by river station between the sections either side. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mark | River station (ft) | Bank | Quality | Observed (ft) | Section d/s | Section u/s | Computed at d/s section | Computed at u/s section | Computed at mark (ft) | Computed − observed (ft) | Within 0.5 ft? | Used to fit n? |   |   |
| HWM-1 | 260 | R | Excellent | 240.53 | XS-1 | XS-2 | 240.488 | 240.612 | 240.502 | -0.0277 | Yes | Yes |   |   |
| HWM-2 | 890 | L | Fair | 240.57 | XS-2 | XS-3 | 240.612 | 240.862 | 240.742 | 0.172 | Yes | Yes |   |   |
| HWM-3 | 1410 | L | Excellent | 240.99 | XS-3 | XS-4 | 240.862 | 241.121 | 241.025 | 0.0353 | Yes | Yes |   |   |
| HWM-4 | 2070 | R | Good | 241.58 | XS-5 | XS-6 | 241.471 | 241.859 | 241.471 | -0.1091 | Yes | Yes |   |   |
| HWM-5 | 2610 | R | Good | 241.91 | XS-6 | XS-7 | 241.859 | 242.38 | 241.963 | 0.0534 | Yes | Yes |   |   |
| HWM-6 | 3050 | R | Excellent | 242.73 | XS-7 | XS-8 | 242.38 | 243.104 | 242.711 | -0.0189 | Yes | Yes |   |   |
| HWM-7 | 3710 | L | Poor | 244.84 | XS-9 | XS-10 | 243.76 | 244.558 | 243.91 | -0.9302 | No | No |   |   |
| HWM-8 | 4180 | L | Excellent | 244.65 | XS-10 | XS-11 | 244.558 | 245.554 | 244.715 | 0.0647 | Yes | Yes |   |   |
| HWM-9 | 4800 | R | Fair | 246.12 | XS-11 | XS-12 | 245.554 | 246.473 | 245.926 | -0.1941 | Yes | Yes |   |   |
| HWM-10 | 5490 | L | Good | 247.4 | XS-12 | XS-13 | 246.473 | 247.513 | 247.361 | -0.0387 | Yes | Yes |   |   |
| Seven marks rated Good or Excellent |   |   |   |   | HWM-7 was not used. It is rated Poor (likely run-up), and at 244.84 ft it is higher than HWM-8 (Excellent, 244.65 ft), which is 470 ft farther upstream. The two Fair marks, HWM-2 and HWM-9, were used at low weight. Weights follow the survey quality tolerances. |   |   |   |   |   |   |   |   |   |
| Mean difference (ft) |   |   | -0.0059 |   |   |   |   |   |   |   |   |   |   |   |
| Root-mean-square difference (ft) |   |   | 0.0571 |   |   |   |   |   |   |   |   |   |   |   |
| Largest difference (ft) |   |   | 0.1091 |   |   |   |   |   |   |   |   |   |   |   |
| Roughness trials: computed − observed at each mark (ft). Overbank n values stay at the memo's first estimates. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Trial | n, sand and gravel | n, cobble | HWM-1 | HWM-2 | HWM-3 | HWM-4 | HWM-5 | HWM-6 | HWM-7 | HWM-8 | HWM-9 | HWM-10 | Mean, Good + Excellent | RMS, Good + Excellent |
| First estimates | 0.035 | 0.042 | -0.0317 | 0.1131 | -0.0752 | -0.2855 | -0.1929 | -0.3224 | -1.2501 | -0.2766 | -0.552 | -0.4245 | -0.23 | 0.264 |
| Trial 2 | 0.037 | 0.045 | -0.0298 | 0.1422 | -0.0203 | -0.1968 | -0.0668 | -0.1544 | -1.0568 | -0.0676 | -0.3312 | -0.1866 | -0.103 | 0.124 |
| Trial 3 | 0.038 | 0.047 | -0.0288 | 0.157 | 0.0075 | -0.1528 | 0 | -0.0637 | -0.9455 | 0.0563 | -0.1976 | -0.0401 | -0.032 | 0.069 |
| Adopted | 0.039 | 0.047 | -0.0277 | 0.172 | 0.0353 | -0.1091 | 0.0534 | -0.0189 | -0.9302 | 0.0646 | -0.1941 | -0.0387 | -0.006 | 0.057 |
| Trial 5 | 0.039 | 0.048 | -0.0277 | 0.172 | 0.0353 | -0.1091 | 0.0557 | 0 | -0.8854 | 0.1189 | -0.1324 | 0.0307 | 0.015 | 0.068 |
| Trial 6 | 0.04 | 0.05 | -0.0267 | 0.1872 | 0.0632 | -0.0657 | 0.1165 | 0.0866 | -0.7856 | 0.2298 | -0.0115 | 0.1652 | 0.081 | 0.125 |
| How firm the answer is: proposed conditions at XS-8, with one thing changed at a time |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Change |   |   |   |   |   | 100-year at XS-8 | 500-year at XS-8 | Design flood elevation | Yard grade | Largest 100-yr rise (ft) | At section |   |   |   |
| Adopted model |   |   |   |   |   | 244.155 | 245.567 | 246.567 | 246.6 | 0.358 | XS-9 |   |   |   |
| Cobble channel n 0.048 instead of 0.047 |   |   |   |   |   | 244.191 | 245.603 | 246.603 | 246.7 | 0.366 | XS-9 |   |   |   |
| All n values 10% lower |   |   |   |   |   | 243.806 | 245.19 | 246.19 | 246.2 | 0.303 | XS-9 |   |   |   |
| All n values 10% higher |   |   |   |   |   | 244.483 | 245.925 | 246.925 | 247 | 0.408 | XS-9 |   |   |   |
| All n values at the top of the memo's range |   |   |   |   |   | 244.643 | 246.146 | 247.146 | 247.2 | 0.425 | XS-9 |   |   |   |
| Loss coefficients 0.3 / 0.5 instead of 0.1 / 0.3, XS-6 to XS-9, proposed runs only |   |   |   |   |   | 244.191 | 245.625 | 246.625 | 246.7 | 0.429 | XS-9 |   |   |   |
| No flow behind the wall line at XS-6 (right of STA 340), proposed runs only |   |   |   |   |   | 244.187 | 245.648 | 246.648 | 246.7 | 0.381 | XS-9 |   |   |   |
| Computed December 2023 profile |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section | River station (ft) | Water surface (ft) | Energy grade (ft) |   |   |   |   |   |   |   |   |   |   |   |
| XS-13 | 5560 | 247.513 | 247.997 |   |   |   |   |   |   |   |   |   |   |   |
| XS-12 | 5080 | 246.473 | 247.016 |   |   |   |   |   |   |   |   |   |   |   |
| XS-11 | 4610 | 245.554 | 246.025 |   |   |   |   |   |   |   |   |   |   |   |
| XS-10 | 4100 | 244.558 | 245.02 |   |   |   |   |   |   |   |   |   |   |   |
| XS-9 | 3620 | 243.76 | 244.143 |   |   |   |   |   |   |   |   |   |   |   |
| XS-8 | 3240 | 243.104 | 243.521 |   |   |   |   |   |   |   |   |   |   |   |
| XS-7 | 2890 | 242.38 | 242.875 |   |   |   |   |   |   |   |   |   |   |   |
| XS-6 | 2540 | 241.859 | 242.316 |   |   |   |   |   |   |   |   |   |   |   |
| XS-5 | 2070 | 241.471 | 241.803 |   |   |   |   |   |   |   |   |   |   |   |
| XS-4 | 1580 | 241.121 | 241.417 |   |   |   |   |   |   |   |   |   |   |   |
| XS-3 | 1120 | 240.862 | 241.119 |   |   |   |   |   |   |   |   |   |   |   |
| XS-2 | 640 | 240.612 | 240.866 |   |   |   |   |   |   |   |   |   |   |   |
| XS-1 | 210 | 240.488 | 240.675 |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Profiles**

| Water surface profiles, existing and proposed |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Water surface, ft NAVD88. Change = proposed − existing, taken from the rounded levels shown so the table adds up. XS-8 and XS-7 are the upstream and downstream limits of the yard. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Section | River station (ft) | Streambed (ft) | 10-year |   |   | 50-year |   |   | 100-year |   |   | 500-year |   |   |
|   |   |   | Existing | Proposed | Change | Existing | Proposed | Change | Existing | Proposed | Change | Existing | Proposed | Change |
| XS-13 | 5560 | 236.5 | 246.34 | 246.34 | 0 | 247.9 | 247.91 | 0.01 | 248.47 | 248.49 | 0.02 | 249.73 | 249.8 | 0.07 |
| XS-12 | 5080 | 236 | 245.36 | 245.36 | 0 | 246.83 | 246.86 | 0.03 | 247.35 | 247.4 | 0.05 | 248.52 | 248.67 | 0.15 |
| XS-11 | 4610 | 234.6 | 244.46 | 244.46 | 0 | 245.89 | 245.94 | 0.05 | 246.38 | 246.48 | 0.1 | 247.5 | 247.75 | 0.25 |
| XS-10 | 4100 | 234.2 | 243.44 | 243.44 | 0 | 244.89 | 245 | 0.11 | 245.39 | 245.6 | 0.21 | 246.55 | 247 | 0.45 |
| XS-9 | 3620 | 232.6 | 242.57 | 242.57 | 0 | 244.1 | 244.3 | 0.2 | 244.62 | 244.98 | 0.36 | 245.83 | 246.5 | 0.67 |
| XS-8 | 3240 | 232.3 | 241.91 | 241.91 | 0 | 243.47 | 243.53 | 0.06 | 244.03 | 244.15 | 0.12 | 245.34 | 245.57 | 0.23 |
| XS-7 | 2890 | 231.5 | 241.23 | 241.23 | 0 | 242.78 | 242.75 | -0.03 | 243.43 | 243.34 | -0.09 | 244.88 | 244.69 | -0.19 |
| XS-6 | 2540 | 231.2 | 240.74 | 240.74 | 0 | 242.25 | 242.25 | 0 | 242.87 | 242.87 | 0 | 244.34 | 244.34 | 0 |
| XS-5 | 2070 | 229.5 | 240.36 | 240.36 | 0 | 241.87 | 241.87 | 0 | 242.5 | 242.5 | 0 | 244 | 244 | 0 |
| XS-4 | 1580 | 229 | 240.04 | 240.04 | 0 | 241.52 | 241.52 | 0 | 242.17 | 242.17 | 0 | 243.7 | 243.7 | 0 |
| XS-3 | 1120 | 227.6 | 239.81 | 239.81 | 0 | 241.25 | 241.25 | 0 | 241.89 | 241.89 | 0 | 243.39 | 243.39 | 0 |
| XS-2 | 640 | 227.1 | 239.63 | 239.63 | 0 | 240.98 | 240.98 | 0 | 241.57 | 241.57 | 0 | 242.97 | 242.97 | 0 |
| XS-1 | 210 | 225.9 | 239.54 | 239.54 | 0 | 240.84 | 240.84 | 0 | 241.41 | 241.41 | 0 | 242.76 | 242.76 | 0 |
| Largest rise (ft) |   |   |   |   | 0 |   |   | 0.2 |   |   | 0.36 |   |   | 0.67 |
| 100-year check against the 1.0 ft limit (SDS-C-114 5.2; Town of Harwell) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Largest 100-year rise (ft) |   |   | 0.36 | Meets |   |   |   |   |   |   |   |   |   |   |
| Section |   |   | XS-9 |   |   |   |   |   |   |   |   |   |   |   |
| Rise at 18 Dudley Lane, RS 4180 (ft) |   |   | 0.1927 | Interpolated between XS-10 and XS-11. |   |   |   |   |   |   |   |   |   |   |

**Sheet: Hydraulics**

| Section hydraulics, all nine runs |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Losses are from each section down to the next one downstream (the row above). Energy balance error = this section's energy grade − downstream energy grade − friction loss − C/E loss; it should be 0.00. Use the filter on Run to see one run. Column A (lookup key) is collapsed. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   |   |   |   | Losses to the next section downstream |
| Key | Run | Section | River station (ft) | Discharge (cfs) | Streambed (ft) | Water surface (ft) | Critical depth elev (ft) | Energy grade (ft) | Velocity head (ft) | Alpha | Flow area (sq ft) | Conveyance K (cfs) | Channel velocity (ft/s) | Froude no. (channel) | Flow-weighted length (ft) |
| Dec 2023 calibration\|XS-1 | Dec 2023 calibration | XS-1 | 210 | 6120 | 225.9 | 240.488 | 231.507 | 240.675 | 0.1874 | 1.5371 | 2185.27 | 340048 | 3.5447 | 0.1787 |   |
| Dec 2023 calibration\|XS-2 | Dec 2023 calibration | XS-2 | 640 | 6120 | 227.1 | 240.612 | 232.928 | 240.866 | 0.2542 | 1.7044 | 1975.68 | 273562 | 4.1703 | 0.2184 | 430.144 |
| Dec 2023 calibration\|XS-3 | Dec 2023 calibration | XS-3 | 1120 | 6120 | 227.6 | 240.862 | 233.673 | 241.119 | 0.2571 | 1.6256 | 1918.37 | 261321 | 4.2927 | 0.2273 | 480 |
| Dec 2023 calibration\|XS-4 | Dec 2023 calibration | XS-4 | 1580 | 6120 | 229 | 241.121 | 234.966 | 241.417 | 0.2959 | 1.5669 | 1755.68 | 228463 | 4.5966 | 0.2569 | 459.492 |
| Dec 2023 calibration\|XS-5 | Dec 2023 calibration | XS-5 | 2070 | 5500 | 229.5 | 241.471 | 235.571 | 241.803 | 0.3316 | 1.6116 | 1511.51 | 191747 | 4.8504 | 0.2726 | 489.883 |
| Dec 2023 calibration\|XS-6 | Dec 2023 calibration | XS-6 | 2540 | 5500 | 231.2 | 241.859 | 237.109 | 242.316 | 0.4564 | 1.4759 | 1232.96 | 154252 | 5.558 | 0.334 | 470.555 |
| Dec 2023 calibration\|XS-7 | Dec 2023 calibration | XS-7 | 2890 | 5500 | 231.5 | 242.38 | 237.676 | 242.875 | 0.495 | 1.4759 | 1183.97 | 123779 | 5.8308 | 0.3445 | 350.239 |
| Dec 2023 calibration\|XS-8 | Dec 2023 calibration | XS-8 | 3240 | 5500 | 232.3 | 243.104 | 238.271 | 243.521 | 0.4175 | 1.5032 | 1300.97 | 133731 | 5.4082 | 0.3204 | 349.745 |
| Dec 2023 calibration\|XS-9 | Dec 2023 calibration | XS-9 | 3620 | 5500 | 232.6 | 243.76 | 238.835 | 244.143 | 0.3834 | 1.5715 | 1388.18 | 138572 | 5.2687 | 0.3104 | 379.152 |
| Dec 2023 calibration\|XS-10 | Dec 2023 calibration | XS-10 | 4100 | 5500 | 234.2 | 244.558 | 240.245 | 245.02 | 0.4613 | 1.4512 | 1216.14 | 122312 | 5.7114 | 0.348 | 479.703 |
| Dec 2023 calibration\|XS-11 | Dec 2023 calibration | XS-11 | 4610 | 5500 | 234.6 | 245.554 | 240.926 | 246.025 | 0.4706 | 1.5174 | 1231.2 | 125944 | 5.7742 | 0.3399 | 510.693 |
| Dec 2023 calibration\|XS-12 | Dec 2023 calibration | XS-12 | 5080 | 5500 | 236 | 246.473 | 242.164 | 247.016 | 0.5426 | 1.4675 | 1127.6 | 116295 | 6.0949 | 0.3664 | 470 |
| Dec 2023 calibration\|XS-13 | Dec 2023 calibration | XS-13 | 5560 | 5500 | 236.5 | 247.513 | 242.7 | 247.997 | 0.484 | 1.5766 | 1237.41 | 127730 | 5.7767 | 0.3366 | 479.947 |
| 10-yr Existing\|XS-1 | 10-yr Existing | XS-1 | 210 | 4480 | 225.9 | 239.537 | 230.611 | 239.662 | 0.1251 | 1.3737 | 1850.5 | 291381 | 2.8692 | 0.1506 |   |
| 10-yr Existing\|XS-2 | 10-yr Existing | XS-2 | 640 | 4480 | 227.1 | 239.626 | 231.977 | 239.807 | 0.1809 | 1.4488 | 1580.49 | 227127 | 3.4604 | 0.1897 | 430.074 |
| 10-yr Existing\|XS-3 | 10-yr Existing | XS-3 | 1120 | 4480 | 227.6 | 239.814 | 232.691 | 240.02 | 0.206 | 1.4031 | 1457.56 | 206447 | 3.7228 | 0.2072 | 480 |
| 10-yr Existing\|XS-4 | 10-yr Existing | XS-4 | 1580 | 4480 | 229 | 240.036 | 234.005 | 240.29 | 0.2539 | 1.2896 | 1258.76 | 173595 | 4.1001 | 0.2428 | 459.786 |
| 10-yr Existing\|XS-5 | 10-yr Existing | XS-5 | 2070 | 4030 | 229.5 | 240.363 | 234.596 | 240.648 | 0.2852 | 1.2998 | 1072.48 | 145152 | 4.3355 | 0.2587 | 489.936 |
| 10-yr Existing\|XS-6 | 10-yr Existing | XS-6 | 2540 | 4030 | 231.2 | 240.743 | 236.166 | 241.12 | 0.3771 | 1.0387 | 833.843 | 116954 | 4.9276 | 0.3161 | 470.087 |
| 10-yr Existing\|XS-7 | 10-yr Existing | XS-7 | 2890 | 4030 | 231.5 | 241.228 | 236.688 | 241.655 | 0.4274 | 1.0583 | 790.543 | 92185.7 | 5.249 | 0.3317 | 350.003 |
| 10-yr Existing\|XS-8 | 10-yr Existing | XS-8 | 3240 | 4030 | 232.3 | 241.913 | 237.313 | 242.298 | 0.3846 | 1.1171 | 856.21 | 96568.9 | 4.9889 | 0.3175 | 349.994 |
| 10-yr Existing\|XS-9 | 10-yr Existing | XS-9 | 3620 | 4030 | 232.6 | 242.574 | 237.836 | 242.951 | 0.3764 | 1.2256 | 906.579 | 98005.1 | 4.9652 | 0.3141 | 379.93 |
| 10-yr Existing\|XS-10 | 10-yr Existing | XS-10 | 4100 | 4030 | 234.2 | 243.436 | 239.27 | 243.865 | 0.4288 | 1.1399 | 819.069 | 88229.8 | 5.2863 | 0.3454 | 479.993 |
| 10-yr Existing\|XS-11 | 10-yr Existing | XS-11 | 4610 | 4030 | 234.6 | 244.457 | 239.909 | 244.871 | 0.4139 | 1.2491 | 872.736 | 93482.6 | 5.225 | 0.3283 | 510.195 |
| 10-yr Existing\|XS-12 | 10-yr Existing | XS-12 | 5080 | 4030 | 236 | 245.363 | 241.173 | 245.811 | 0.4476 | 1.1913 | 819.572 | 87678.9 | 5.4021 | 0.348 | 470 |
| 10-yr Existing\|XS-13 | 10-yr Existing | XS-13 | 5560 | 4030 | 236.5 | 246.337 | 241.702 | 246.735 | 0.3975 | 1.282 | 902.207 | 96544.5 | 5.1097 | 0.3189 | 479.991 |
| 50-yr Existing\|XS-1 | 50-yr Existing | XS-1 | 210 | 6770 | 225.9 | 240.841 | 231.837 | 241.053 | 0.2116 | 1.589 | 2312.67 | 359383 | 3.7814 | 0.1879 |   |
| 50-yr Existing\|XS-2 | 50-yr Existing | XS-2 | 640 | 6770 | 227.1 | 240.979 | 233.278 | 241.259 | 0.2801 | 1.7777 | 2126.13 | 292506 | 4.4071 | 0.2272 | 430.17 |
| 50-yr Existing\|XS-3 | 50-yr Existing | XS-3 | 1120 | 6770 | 227.6 | 241.254 | 234.034 | 241.524 | 0.2699 | 1.6675 | 2097.63 | 285184 | 4.4534 | 0.2318 | 480 |
| 50-yr Existing\|XS-4 | 50-yr Existing | XS-4 | 1580 | 6770 | 229 | 241.524 | 235.318 | 241.823 | 0.2991 | 1.6081 | 1956.98 | 253807 | 4.6997 | 0.2575 | 459.371 |
| 50-yr Existing\|XS-5 | 50-yr Existing | XS-5 | 2070 | 6090 | 229.5 | 241.869 | 235.932 | 242.208 | 0.3391 | 1.6729 | 1686.13 | 212219 | 4.9825 | 0.2746 | 489.849 |
| 50-yr Existing\|XS-6 | 50-yr Existing | XS-6 | 2540 | 6090 | 231.2 | 242.252 | 237.458 | 242.723 | 0.4717 | 1.592 | 1394.74 | 170868 | 5.7234 | 0.3364 | 470.772 |
| 50-yr Existing\|XS-7 | 50-yr Existing | XS-7 | 2890 | 6090 | 231.5 | 242.784 | 238.044 | 243.261 | 0.4774 | 1.554 | 1369.67 | 140520 | 5.8576 | 0.3385 | 350.4 |
| 50-yr Existing\|XS-8 | 50-yr Existing | XS-8 | 3240 | 6090 | 232.3 | 243.471 | 238.626 | 243.88 | 0.409 | 1.5492 | 1477.47 | 150549 | 5.4655 | 0.3173 | 349.56 |
| 50-yr Existing\|XS-9 | 50-yr Existing | XS-9 | 3620 | 6090 | 232.6 | 244.102 | 239.205 | 244.489 | 0.3866 | 1.6084 | 1548.49 | 153882 | 5.3864 | 0.3115 | 378.751 |
| 50-yr Existing\|XS-10 | 50-yr Existing | XS-10 | 4100 | 6090 | 234.2 | 244.893 | 240.606 | 245.364 | 0.4708 | 1.4968 | 1353.63 | 135476 | 5.8606 | 0.3502 | 479.579 |
| 50-yr Existing\|XS-11 | 50-yr Existing | XS-11 | 4610 | 6090 | 234.6 | 245.891 | 241.304 | 246.387 | 0.4953 | 1.5665 | 1350.19 | 137711 | 5.9927 | 0.3463 | 510.852 |
| 50-yr Existing\|XS-12 | 50-yr Existing | XS-12 | 5080 | 6090 | 236 | 246.828 | 242.532 | 247.405 | 0.577 | 1.5324 | 1237.23 | 127071 | 6.3453 | 0.3738 | 470 |
| 50-yr Existing\|XS-13 | 50-yr Existing | XS-13 | 5560 | 6090 | 236.5 | 247.897 | 243.07 | 248.414 | 0.5167 | 1.6491 | 1356.27 | 139442 | 6.022 | 0.3437 | 479.924 |
| 100-yr Existing\|XS-1 | 100-yr Existing | XS-1 | 210 | 7870 | 225.9 | 241.409 | 232.367 | 241.661 | 0.2523 | 1.664 | 2519.77 | 391672 | 4.1536 | 0.2019 |   |
| 100-yr Existing\|XS-2 | 100-yr Existing | XS-2 | 640 | 7870 | 227.1 | 241.568 | 233.84 | 241.889 | 0.3214 | 1.876 | 2370.43 | 324603 | 4.7702 | 0.2399 | 430.209 |
| 100-yr Existing\|XS-3 | 100-yr Existing | XS-3 | 1120 | 7870 | 227.6 | 241.886 | 234.614 | 242.173 | 0.2874 | 1.7048 | 2389.39 | 326748 | 4.6827 | 0.2373 | 480 |
| 100-yr Existing\|XS-4 | 100-yr Existing | XS-4 | 1580 | 7870 | 229 | 242.168 | 235.885 | 242.467 | 0.2991 | 1.6219 | 2284.61 | 299310 | 4.823 | 0.2564 | 459.201 |
| 100-yr Existing\|XS-5 | 100-yr Existing | XS-5 | 2070 | 7080 | 229.5 | 242.502 | 236.509 | 242.843 | 0.3411 | 1.7007 | 1970.73 | 249542 | 5.1273 | 0.2742 | 489.825 |
| 100-yr Existing\|XS-6 | 100-yr Existing | XS-6 | 2540 | 7080 | 231.2 | 242.868 | 238.016 | 243.353 | 0.4849 | 1.7324 | 1668.24 | 200348 | 5.931 | 0.3372 | 471.127 |
| 100-yr Existing\|XS-7 | 100-yr Existing | XS-7 | 2890 | 7080 | 231.5 | 243.43 | 238.632 | 243.862 | 0.4319 | 1.5691 | 1682.18 | 173264 | 5.7757 | 0.3228 | 350.671 |
| 100-yr Existing\|XS-8 | 100-yr Existing | XS-8 | 3240 | 7080 | 232.3 | 244.034 | 239.193 | 244.424 | 0.3895 | 1.5451 | 1757.83 | 181016 | 5.4976 | 0.3098 | 349.256 |
| 100-yr Existing\|XS-9 | 100-yr Existing | XS-9 | 3620 | 7080 | 232.6 | 244.618 | 239.795 | 245.004 | 0.3861 | 1.5963 | 1794.69 | 180628 | 5.5303 | 0.3113 | 378.105 |
| 100-yr Existing\|XS-10 | 100-yr Existing | XS-10 | 4100 | 7080 | 234.2 | 245.39 | 241.183 | 245.869 | 0.4789 | 1.5092 | 1566.75 | 158188 | 6.0552 | 0.3519 | 479.361 |
| 100-yr Existing\|XS-11 | 100-yr Existing | XS-11 | 4610 | 7080 | 234.6 | 246.384 | 241.906 | 246.917 | 0.5332 | 1.6028 | 1530.27 | 156959 | 6.3264 | 0.3563 | 511.096 |
| 100-yr Existing\|XS-12 | 100-yr Existing | XS-12 | 5080 | 7080 | 236 | 247.352 | 243.119 | 247.982 | 0.6293 | 1.5949 | 1405.04 | 144703 | 6.7282 | 0.3853 | 470 |
| 100-yr Existing\|XS-13 | 100-yr Existing | XS-13 | 5560 | 7080 | 236.5 | 248.465 | 243.662 | 249.037 | 0.5716 | 1.7317 | 1536.21 | 158079 | 6.4183 | 0.3559 | 479.887 |
| 500-yr Existing\|XS-1 | 500-yr Existing | XS-1 | 210 | 10780 | 225.9 | 242.76 | 233.637 | 243.116 | 0.3564 | 1.8082 | 3026.78 | 474956 | 5.0078 | 0.2318 |   |
| 500-yr Existing\|XS-2 | 500-yr Existing | XS-2 | 640 | 10780 | 227.1 | 242.973 | 235.196 | 243.391 | 0.4178 | 2.0366 | 2966.97 | 409269 | 5.5702 | 0.2654 | 430.295 |
| 500-yr Existing\|XS-3 | 500-yr Existing | XS-3 | 1120 | 10780 | 227.6 | 243.387 | 236.016 | 243.709 | 0.3216 | 1.7103 | 3098.96 | 440527 | 5.1433 | 0.2458 | 480 |
| 500-yr Existing\|XS-4 | 500-yr Existing | XS-4 | 1580 | 10780 | 229 | 243.699 | 237.252 | 243.994 | 0.2954 | 1.5557 | 3083.78 | 428391 | 5.0349 | 0.2508 | 458.867 |

… (61 more rows and more columns in the original file)

**Sheet: Hand Check**

| Hand check: one energy step, worked from the survey points |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Pick a run and an upstream section in the yellow cells. Everything below recalculates from Geometry and Model Inputs, then is compared with the Hydraulics sheet. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Run |   |   | 500-yr Proposed |   |   |   | The example shown is the step that sets the yard grade: 500-year, proposed, XS-7 to XS-8. Enter a trial level in D7 to repeat the iteration: the right level is the one where "Error" below is zero. Leave D7 blank to use the solved level. |   |   |   |   |   |   |   |   |
| Upstream section |   |   | XS-8 |   |   |   |   |   |   |   |   |   |   |   |   |
| Downstream section |   |   | XS-7 |   |   |   |   |   |   |   |   |   |   |   |   |
| Try another upstream water level (optional) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 1: section totals |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantity |   |   |   | D/S section | U/S section | How |   |   |   |   |   | D/S record | U/S record |   |   |
| Section |   |   |   | XS-7 | XS-8 |   |   |   |   |   |   |   |   |   |   |
| Discharge Q (cfs) |   |   |   | 9690 | 9690 | Model Inputs |   |   |   |   |   | 9690 | 9690 |   |   |
| Water surface W (ft) |   |   |   | 244.691 | 245.567 | Hydraulics, or the trial level in D7 |   |   |   |   |   | 244.691 | 245.567 |   |   |
| Area, left (sq ft) |   |   |   | 324.929 | 345.894 | Step 3 sub-areas |   |   |   |   |   | 324.929 | 345.894 |   |   |
| Area, channel |   |   |   | 1108.87 | 1186.02 |   |   |   |   |   |   | 1108.87 | 1186.02 |   |   |
| Area, right |   |   |   | 316.149 | 338.247 |   |   |   |   |   |   | 316.151 | 338.248 |   |   |
| K, left (cfs) |   |   |   | 10051.8 | 11430.7 |   |   |   |   |   |   | 10051.8 | 11430.6 |   |   |
| K, channel |   |   |   | 169712 | 183684 |   |   |   |   |   |   | 169712 | 183684 |   |   |
| K, right |   |   |   | 19095.6 | 21141.2 |   |   |   |   |   |   | 19095.8 | 21141.3 |   |   |
| Total area A (sq ft) |   |   |   | 1749.95 | 1870.16 |   |   |   |   |   |   | 1749.95 | 1870.16 |   |   |
| Total conveyance K (cfs) |   |   |   | 198859 | 216256 |   |   |   |   |   |   | 198860 | 216256 |   |   |
| Alpha |   |   |   | 1.5789 | 1.5565 | Σ(Ki³/Ai²) × A² / K³ |   |   |   |   |   | 1.5789 | 1.5565 |   |   |
| Velocity head hv (ft) |   |   |   | 0.7524 | 0.6494 | alpha × (Q/A)² / 2g |   |   |   |   |   | 0.7524 | 0.6494 |   |   |
| Energy grade (ft) |   |   |   | 245.444 | 246.216 | W + hv |   |   |   |   |   | 245.444 | 246.216 |   |   |
| Step 2: losses between the two sections |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Quantity |   |   |   | Value | Record | How |   |   |   |   |   |   |   |   |   |
| Flow-weighted length L (ft) |   |   |   | 349.774 | 349.774 | Reach lengths weighted by average Q left, channel, right |   |   |   |   |   |   |   |   |   |
| Average friction slope |   |   |   | 0.0022 | 0.0022 | \[(Q1 + Q2) / (K1 + K2)\]² |   |   |   |   |   |   |   |   |   |
| Friction loss hf (ft) |   |   |   | 0.7624 | 0.7624 | L × Sf |   |   |   |   |   |   |   |   |   |
| C or E coefficient |   |   |   | 0.1 | 0.1 | 0.1 if hv is lower upstream, 0.3 if higher |   |   |   |   |   |   |   |   |   |
| C/E loss (ft) |   |   |   | 0.0103 | 0.0103 | coefficient × \|difference in hv\| |   |   |   |   |   |   |   |   |   |
| Energy grade needed at u/s section (ft) |   |   |   | 246.216 |   | D/S energy grade + hf + C/E loss |   |   |   |   |   |   |   |   |   |
| Error (ft) |   |   |   | 0 | 0 | U/S energy grade − energy grade needed |   |   |   |   |   |   |   |   |   |
| Next trial level (ft) |   |   |   | 245.567 |   | Energy grade needed − hv at the u/s section |   |   |   |   |   |   |   |   |   |
| Largest difference from the record, areas and conveyances (%) |   |   |   |   |   | 0.0012 | Expect 0.00 while D7 is blank. |   |   |   |   |   |   |   |   |
| Step 3: sub-areas. K = 1.486/n × A × R^(2/3) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Downstream: XS-7 at W = 244.691 |   |   |   |   |   |   |   |   |   |   |   |   | Upstream: XS-8 at W = 245.567 |   |   |
| Sub-area | Cover | Side | n | Area A | Wetted perim. P | R = A/P | K (cfs) |   |   |   |   |   | Sub-area | Cover | Side |
| 1 | Woods | L | 0.1 | 324.929 | 108.176 | 3.0037 | 10051.8 |   |   |   |   |   | 1 | Woods | L |
| 2 | Channel: cobble and boulder | C | 0.047 | 1108.87 | 104.116 | 10.6504 | 169712 |   |   |   |   |   | 2 | Channel: cobble and boulder | C |
| 3 | Brush | R | 0.07 | 209.02 | 57.9019 | 3.6099 | 10441.7 |   |   |   |   |   | 3 | Brush | R |
| 4 | Hayfield | R | 0.04 | 107.129 | 33.4115 | 3.2064 | 8653.84 |   |   |   |   |   | 4 | Hayfield | R |
| 5 |   |   |   |   |   |   |   |   |   |   |   |   | 5 |   |   |
| 6 |   |   |   |   |   |   |   |   |   |   |   |   | 6 |   |   |
| 7 | Woods | R | 0.1 | 0 | 0 | 0 | 0 |   |   |   |   |   | 7 | Woods | R |
| Blank sub-areas are ones the fill covers. Area 0 means the sub-area is above the water. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step 4: ground segments. Depth = W − ground. A segment with one dry end is a triangle. At the wall the wet face (depth 2) is added to wetted perimeter. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| STA 1 | Elev 1 | STA 2 | Elev 2 | Wall? | Sub-area | Segment | Depth 1 | Depth 2 | Area | Wetted perim. | Geometry row |   | STA 1 | Elev 1 | STA 2 |
| 0 | 252.87 | 17.6 | 248.63 | 0 | 1 | 1 | 0 | 0 | 0 | 0 | 374 |   | 0 | 254.41 | 17.4 |
| 17.6 | 248.63 | 35.1 | 245 | 0 | 1 | 2 | 0 | 0 | 0 | 0 | 375 |   | 17.4 | 249.73 | 34.8 |
| 35.1 | 245 | 50.2 | 242.79 | 0 | 1 | 3 | 0 | 1.9011 | 12.3471 | 13.1278 | 376 |   | 34.8 | 245.72 | 49.8 |
| 50.2 | 242.79 | 78.6 | 241.48 | 0 | 1 | 4 | 1.9011 | 3.2111 | 72.5932 | 28.4302 | 377 |   | 49.8 | 243.27 | 80.2 |
| 78.6 | 241.48 | 114.2 | 240.7 | 0 | 1 | 5 | 3.2111 | 3.9911 | 128.199 | 35.6085 | 378 |   | 80.2 | 241.88 | 110 |
| 114.2 | 240.7 | 145.2 | 241.47 | 0 | 1 | 6 | 3.9911 | 3.2211 | 111.789 | 31.0096 | 379 |   | 110 | 241.18 | 139.8 |
| 145.2 | 241.47 | 151.2 | 236.81 | 0 | 2 | 7 | 3.2211 | 7.8811 | 33.3066 | 7.5971 | 380 |   | 139.8 | 242 | 145.5 |
| 151.2 | 236.81 | 153 | 235.84 | 0 | 2 | 8 | 7.8811 | 8.8511 | 15.059 | 2.0447 | 381 |   | 145.5 | 237.8 | 149 |
| 153 | 235.84 | 158.7 | 232.75 | 0 | 2 | 9 | 8.8511 | 11.9411 | 59.2578 | 6.4837 | 382 |   | 149 | 235.87 | 152.6 |
| 158.7 | 232.75 | 171.6 | 232.49 | 0 | 2 | 10 | 11.9411 | 12.2011 | 155.717 | 12.9026 | 383 |   | 152.6 | 233.88 | 166.2 |
| 171.6 | 232.49 | 184.6 | 232.13 | 0 | 2 | 11 | 12.2011 | 12.5611 | 160.954 | 13.005 | 384 |   | 166.2 | 233.24 | 179.9 |
| 184.6 | 232.13 | 196.1 | 231.5 | 0 | 2 | 12 | 12.5611 | 13.1911 | 148.075 | 11.5172 | 385 |   | 179.9 | 233.02 | 192.1 |
| 196.1 | 231.5 | 207.6 | 231.97 | 0 | 2 | 13 | 13.1911 | 12.7211 | 148.995 | 11.5096 | 386 |   | 192.1 | 232.75 | 204.2 |
| 207.6 | 231.97 | 219.1 | 232.22 | 0 | 2 | 14 | 12.7211 | 12.4711 | 144.855 | 11.5027 | 387 |   | 204.2 | 232.3 | 216.4 |

… (10 more rows and more columns in the original file)

**Sheet: Sub-areas**

| Flow area and conveyance by sub-area, every run |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Area and wetted perimeter at the solved water level (solver output). n is read from Model Inputs; K is calculated here and feeds the Hydraulics sheet. |   |   |   |   |   |   |   |   |   |   |
| River station (ft) | Run | Section | Sub-area no. | Side | Cover | n | Area (sq ft) | Wetted perimeter (ft) | Hydraulic radius (ft) | Conveyance K (cfs) |
| 210 | Dec 2023 calibration | XS-1 | 1 | L | Woods | 0.1 | 303.626 | 125.274 | 2.4237 | 8140.98 |
| 210 | Dec 2023 calibration | XS-1 | 2 | C | Channel: sand and gravel | 0.039 | 1655.35 | 140.855 | 11.7522 | 326030 |
| 210 | Dec 2023 calibration | XS-1 | 3 | R | Woods | 0.1 | 226.29 | 97.926 | 2.3108 | 5877.54 |
| 640 | Dec 2023 calibration | XS-2 | 1 | L | Woods | 0.1 | 186.722 | 97.155 | 1.9219 | 4289.12 |
| 640 | Dec 2023 calibration | XS-2 | 2 | L | Brush | 0.07 | 185.501 | 76.603 | 2.4216 | 7101.24 |
| 640 | Dec 2023 calibration | XS-2 | 3 | C | Channel: sand and gravel | 0.039 | 1377.92 | 127.335 | 10.8212 | 256860 |
| 640 | Dec 2023 calibration | XS-2 | 4 | R | Woods | 0.1 | 225.537 | 113.034 | 1.9953 | 5311.81 |
| 1120 | Dec 2023 calibration | XS-3 | 1 | L | Hayfield | 0.04 | 325.532 | 167.739 | 1.9407 | 18815.9 |
| 1120 | Dec 2023 calibration | XS-3 | 2 | L | Brush | 0.07 | 96.069 | 40.803 | 2.3545 | 3609.37 |
| 1120 | Dec 2023 calibration | XS-3 | 3 | C | Channel: sand and gravel | 0.039 | 1269 | 120.273 | 10.551 | 232600 |
| 1120 | Dec 2023 calibration | XS-3 | 4 | R | Brush | 0.07 | 116.066 | 51.703 | 2.2449 | 4224.27 |
| 1120 | Dec 2023 calibration | XS-3 | 5 | R | Woods | 0.1 | 111.704 | 80.141 | 1.3938 | 2071.24 |
| 1580 | Dec 2023 calibration | XS-4 | 1 | L | Hayfield | 0.04 | 285.727 | 185.463 | 1.5406 | 14159.2 |
| 1580 | Dec 2023 calibration | XS-4 | 2 | L | Brush | 0.07 | 80.112 | 45.803 | 1.7491 | 2468.81 |
| 1580 | Dec 2023 calibration | XS-4 | 3 | C | Channel: sand and gravel | 0.039 | 1190.79 | 124.597 | 9.5571 | 204334 |
| 1580 | Dec 2023 calibration | XS-4 | 4 | R | Brush | 0.07 | 80.846 | 45.503 | 1.7767 | 2517.63 |
| 1580 | Dec 2023 calibration | XS-4 | 5 | R | Hayfield | 0.04 | 118.208 | 97.786 | 1.2088 | 4983.32 |
| 2070 | Dec 2023 calibration | XS-5 | 1 | L | Hayfield | 0.04 | 101.434 | 83.843 | 1.2098 | 4278.45 |
| 2070 | Dec 2023 calibration | XS-5 | 2 | L | Woods | 0.1 | 110.82 | 59.91 | 1.8498 | 2481.51 |
| 2070 | Dec 2023 calibration | XS-5 | 3 | C | Channel: sand and gravel | 0.039 | 1022.19 | 109.331 | 9.3495 | 172854 |
| 2070 | Dec 2023 calibration | XS-5 | 4 | R | Brush | 0.07 | 67.809 | 38.203 | 1.775 | 2110.25 |
| 2070 | Dec 2023 calibration | XS-5 | 5 | R | Hayfield | 0.04 | 209.255 | 142.941 | 1.4639 | 10022.6 |
| 2540 | Dec 2023 calibration | XS-6 | 1 | L | Woods | 0.1 | 104.078 | 100.575 | 1.0348 | 1582.31 |
| 2540 | Dec 2023 calibration | XS-6 | 2 | C | Channel: sand and gravel | 0.039 | 938.831 | 113.458 | 8.2747 | 146345 |
| 2540 | Dec 2023 calibration | XS-6 | 3 | R | Brush | 0.07 | 43.928 | 42.802 | 1.0263 | 948.813 |
| 2540 | Dec 2023 calibration | XS-6 | 4 | R | Hayfield | 0.04 | 146.122 | 148.266 | 0.9855 | 5375.97 |
| 2890 | Dec 2023 calibration | XS-7 | 1 | L | Woods | 0.1 | 94.884 | 86.159 | 1.1013 | 1503.63 |
| 2890 | Dec 2023 calibration | XS-7 | 2 | C | Channel: cobble and boulder | 0.047 | 880.346 | 104.116 | 8.4554 | 115522 |
| 2890 | Dec 2023 calibration | XS-7 | 3 | R | Brush | 0.07 | 75.231 | 57.902 | 1.2993 | 1901.6 |
| 2890 | Dec 2023 calibration | XS-7 | 4 | R | Hayfield | 0.04 | 60.516 | 55.206 | 1.0962 | 2390.11 |
| 2890 | Dec 2023 calibration | XS-7 | 5 | R | Gravel yard (existing substation) | 0.025 | 58.273 | 121.804 | 0.4784 | 2118.77 |
| 2890 | Dec 2023 calibration | XS-7 | 6 | R | Hayfield | 0.04 | 14.724 | 29.714 | 0.4955 | 342.527 |
| 3240 | Dec 2023 calibration | XS-8 | 1 | L | Woods | 0.1 | 108.388 | 86.413 | 1.2543 | 1873.27 |
| 3240 | Dec 2023 calibration | XS-8 | 2 | C | Channel: cobble and boulder | 0.047 | 927.91 | 109.397 | 8.482 | 122019 |
| 3240 | Dec 2023 calibration | XS-8 | 3 | R | Brush | 0.07 | 92.84 | 60.404 | 1.537 | 2624.84 |
| 3240 | Dec 2023 calibration | XS-8 | 4 | R | Hayfield | 0.04 | 75.624 | 56.607 | 1.3359 | 3407.83 |
| 3240 | Dec 2023 calibration | XS-8 | 5 | R | Gravel yard (existing substation) | 0.025 | 78.348 | 126.003 | 0.6218 | 3392.64 |
| 3240 | Dec 2023 calibration | XS-8 | 6 | R | Hayfield | 0.04 | 17.864 | 36.263 | 0.4926 | 413.95 |
| 3620 | Dec 2023 calibration | XS-9 | 1 | L | Lawn / yards | 0.04 | 63.546 | 60.552 | 1.0494 | 2437.92 |
| 3620 | Dec 2023 calibration | XS-9 | 2 | L | Brush | 0.07 | 112.954 | 64.906 | 1.7403 | 3469.23 |
| 3620 | Dec 2023 calibration | XS-9 | 3 | C | Channel: cobble and boulder | 0.047 | 918.71 | 106.791 | 8.6029 | 121954 |
| 3620 | Dec 2023 calibration | XS-9 | 4 | R | Woods | 0.1 | 75.21 | 47.502 | 1.5833 | 1518.23 |
| 3620 | Dec 2023 calibration | XS-9 | 5 | R | Hayfield | 0.04 | 217.756 | 179.765 | 1.2113 | 9192.61 |
| 4100 | Dec 2023 calibration | XS-10 | 1 | L | Lawn / yards | 0.04 | 158.804 | 130.809 | 1.214 | 6713.82 |
| 4100 | Dec 2023 calibration | XS-10 | 2 | L | Brush | 0.07 | 46.758 | 35.103 | 1.332 | 1201.67 |
| 4100 | Dec 2023 calibration | XS-10 | 3 | C | Channel: cobble and boulder | 0.047 | 868.954 | 107.922 | 8.0517 | 110368 |
| 4100 | Dec 2023 calibration | XS-10 | 4 | R | Woods | 0.1 | 60.435 | 45.107 | 1.3398 | 1091.45 |
| 4100 | Dec 2023 calibration | XS-10 | 5 | R | Hayfield | 0.04 | 81.193 | 84.493 | 0.9609 | 2937.26 |
| 4610 | Dec 2023 calibration | XS-11 | 1 | L | Hayfield | 0.04 | 182.545 | 119.398 | 1.5289 | 9000.03 |
| 4610 | Dec 2023 calibration | XS-11 | 2 | L | Woods | 0.1 | 54.719 | 32.205 | 1.6991 | 1157.8 |
| 4610 | Dec 2023 calibration | XS-11 | 3 | C | Channel: cobble and boulder | 0.047 | 856.64 | 100.166 | 8.5522 | 113267 |
| 4610 | Dec 2023 calibration | XS-11 | 4 | R | Woods | 0.1 | 137.293 | 100.099 | 1.3716 | 2518.53 |
| 5080 | Dec 2023 calibration | XS-12 | 1 | L | Hayfield | 0.04 | 80.767 | 66.352 | 1.2173 | 3420.68 |
| 5080 | Dec 2023 calibration | XS-12 | 2 | L | Woods | 0.1 | 86.63 | 47.709 | 1.8158 | 1916.02 |
| 5080 | Dec 2023 calibration | XS-12 | 3 | C | Channel: cobble and boulder | 0.047 | 845.271 | 102.714 | 8.2294 | 108933 |
| 5080 | Dec 2023 calibration | XS-12 | 4 | R | Woods | 0.1 | 114.93 | 89.004 | 1.2913 | 2025.2 |
| 5560 | Dec 2023 calibration | XS-13 | 1 | L | Woods | 0.1 | 156.045 | 92.798 | 1.6816 | 3279.01 |

… (467 more rows in the original file)

**Sheet: Geometry**

| Section geometry used by the model, by ground segment |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Survey points, with extra breaks (elevations interpolated) at cover changes and the wall face. Proposed condition is listed for XS-7 and XS-8 only; every other section is unchanged. |   |   |   |   |   |   |   |   |   |   |   |
| Key | Section | Condition | Segment | From STA | From elev | To STA | To elev | Cover | Side | Sub-area no. | Wall at right end? |
| XS-1\|E\|1 | XS-1 | Existing | 1 | 0 | 250.4 | 15.8 | 245.86 | Woods | L | 1 | 0 |
| XS-1\|E\|2 | XS-1 | Existing | 2 | 15.8 | 245.86 | 31.7 | 241.96 | Woods | L | 1 | 0 |
| XS-1\|E\|3 | XS-1 | Existing | 3 | 31.7 | 241.96 | 45.2 | 239.58 | Woods | L | 1 | 0 |
| XS-1\|E\|4 | XS-1 | Existing | 4 | 45.2 | 239.58 | 87.8 | 237.94 | Woods | L | 1 | 0 |
| XS-1\|E\|5 | XS-1 | Existing | 5 | 87.8 | 237.94 | 123.5 | 237.19 | Woods | L | 1 | 0 |
| XS-1\|E\|6 | XS-1 | Existing | 6 | 123.5 | 237.19 | 165.2 | 237.87 | Woods | L | 1 | 0 |
| XS-1\|E\|7 | XS-1 | Existing | 7 | 165.2 | 237.87 | 168.2 | 235.82 | Channel: sand and gravel | C | 2 | 0 |
| XS-1\|E\|8 | XS-1 | Existing | 8 | 168.2 | 235.82 | 173.4 | 232.27 | Channel: sand and gravel | C | 2 | 0 |
| XS-1\|E\|9 | XS-1 | Existing | 9 | 173.4 | 232.27 | 183.4 | 227.42 | Channel: sand and gravel | C | 2 | 0 |
| XS-1\|E\|10 | XS-1 | Existing | 10 | 183.4 | 227.42 | 200.6 | 226.83 | Channel: sand and gravel | C | 2 | 0 |
| XS-1\|E\|11 | XS-1 | Existing | 11 | 200.6 | 226.83 | 217.9 | 226.52 | Channel: sand and gravel | C | 2 | 0 |
| XS-1\|E\|12 | XS-1 | Existing | 12 | 217.9 | 226.52 | 233.3 | 226.46 | Channel: sand and gravel | C | 2 | 0 |
| XS-1\|E\|13 | XS-1 | Existing | 13 | 233.3 | 226.46 | 248.6 | 225.9 | Channel: sand and gravel | C | 2 | 0 |
| XS-1\|E\|14 | XS-1 | Existing | 14 | 248.6 | 225.9 | 264 | 226.6 | Channel: sand and gravel | C | 2 | 0 |
| XS-1\|E\|15 | XS-1 | Existing | 15 | 264 | 226.6 | 279.4 | 226.95 | Channel: sand and gravel | C | 2 | 0 |
| XS-1\|E\|16 | XS-1 | Existing | 16 | 279.4 | 226.95 | 289.9 | 232.34 | Channel: sand and gravel | C | 2 | 0 |
| XS-1\|E\|17 | XS-1 | Existing | 17 | 289.9 | 232.34 | 296.5 | 235.8 | Channel: sand and gravel | C | 2 | 0 |
| XS-1\|E\|18 | XS-1 | Existing | 18 | 296.5 | 235.8 | 300.5 | 237.89 | Channel: sand and gravel | C | 2 | 0 |
| XS-1\|E\|19 | XS-1 | Existing | 19 | 300.5 | 237.89 | 334.6 | 237.36 | Woods | R | 3 | 0 |
| XS-1\|E\|20 | XS-1 | Existing | 20 | 334.6 | 237.36 | 366.7 | 238.19 | Woods | R | 3 | 0 |
| XS-1\|E\|21 | XS-1 | Existing | 21 | 366.7 | 238.19 | 395.5 | 239.95 | Woods | R | 3 | 0 |
| XS-1\|E\|22 | XS-1 | Existing | 22 | 395.5 | 239.95 | 408.6 | 242.46 | Woods | R | 3 | 0 |
| XS-1\|E\|23 | XS-1 | Existing | 23 | 408.6 | 242.46 | 423.9 | 246.17 | Woods | R | 3 | 0 |
| XS-1\|E\|24 | XS-1 | Existing | 24 | 423.9 | 246.17 | 439.1 | 249.98 | Woods | R | 3 | 0 |
| XS-2\|E\|1 | XS-2 | Existing | 1 | 0 | 250.92 | 14.9 | 246.3 | Woods | L | 1 | 0 |
| XS-2\|E\|2 | XS-2 | Existing | 2 | 14.9 | 246.3 | 29.8 | 242.34 | Woods | L | 1 | 0 |
| XS-2\|E\|3 | XS-2 | Existing | 3 | 29.8 | 242.34 | 42.6 | 239.92 | Woods | L | 1 | 0 |
| XS-2\|E\|4 | XS-2 | Existing | 4 | 42.6 | 239.92 | 83.5 | 238.6 | Woods | L | 1 | 0 |
| XS-2\|E\|5 | XS-2 | Existing | 5 | 83.5 | 238.6 | 125.4 | 237.81 | Woods | L | 1 | 0 |
| XS-2\|E\|6 | XS-2 | Existing | 6 | 125.4 | 237.81 | 136 | 237.888 | Woods | L | 1 | 0 |
| XS-2\|E\|7 | XS-2 | Existing | 7 | 136 | 237.888 | 167.4 | 238.12 | Brush | L | 2 | 0 |
| XS-2\|E\|8 | XS-2 | Existing | 8 | 167.4 | 238.12 | 212.6 | 238.52 | Brush | L | 2 | 0 |
| XS-2\|E\|9 | XS-2 | Existing | 9 | 212.6 | 238.52 | 217 | 235.8 | Channel: sand and gravel | C | 3 | 0 |
| XS-2\|E\|10 | XS-2 | Existing | 10 | 217 | 235.8 | 220.6 | 233.57 | Channel: sand and gravel | C | 3 | 0 |
| XS-2\|E\|11 | XS-2 | Existing | 11 | 220.6 | 233.57 | 230.5 | 228.24 | Channel: sand and gravel | C | 3 | 0 |
| XS-2\|E\|12 | XS-2 | Existing | 12 | 230.5 | 228.24 | 246.3 | 227.66 | Channel: sand and gravel | C | 3 | 0 |
| XS-2\|E\|13 | XS-2 | Existing | 13 | 246.3 | 227.66 | 262.2 | 227.1 | Channel: sand and gravel | C | 3 | 0 |
| XS-2\|E\|14 | XS-2 | Existing | 14 | 262.2 | 227.1 | 276.2 | 227.55 | Channel: sand and gravel | C | 3 | 0 |
| XS-2\|E\|15 | XS-2 | Existing | 15 | 276.2 | 227.55 | 290.3 | 227.69 | Channel: sand and gravel | C | 3 | 0 |
| XS-2\|E\|16 | XS-2 | Existing | 16 | 290.3 | 227.69 | 304.4 | 227.94 | Channel: sand and gravel | C | 3 | 0 |
| XS-2\|E\|17 | XS-2 | Existing | 17 | 304.4 | 227.94 | 318.5 | 228.52 | Channel: sand and gravel | C | 3 | 0 |
| XS-2\|E\|18 | XS-2 | Existing | 18 | 318.5 | 228.52 | 326.3 | 233.56 | Channel: sand and gravel | C | 3 | 0 |
| XS-2\|E\|19 | XS-2 | Existing | 19 | 326.3 | 233.56 | 329.9 | 235.84 | Channel: sand and gravel | C | 3 | 0 |
| XS-2\|E\|20 | XS-2 | Existing | 20 | 329.9 | 235.84 | 334.2 | 238.57 | Channel: sand and gravel | C | 3 | 0 |
| XS-2\|E\|21 | XS-2 | Existing | 21 | 334.2 | 238.57 | 372.6 | 238 | Woods | R | 4 | 0 |
| XS-2\|E\|22 | XS-2 | Existing | 22 | 372.6 | 238 | 410.7 | 238.51 | Woods | R | 4 | 0 |
| XS-2\|E\|23 | XS-2 | Existing | 23 | 410.7 | 238.51 | 444.2 | 240 | Woods | R | 4 | 0 |
| XS-2\|E\|24 | XS-2 | Existing | 24 | 444.2 | 240 | 457.6 | 242.8 | Woods | R | 4 | 0 |
| XS-2\|E\|25 | XS-2 | Existing | 25 | 457.6 | 242.8 | 473.3 | 246.94 | Woods | R | 4 | 0 |
| XS-2\|E\|26 | XS-2 | Existing | 26 | 473.3 | 246.94 | 488.9 | 251.19 | Woods | R | 4 | 0 |
| XS-3\|E\|1 | XS-3 | Existing | 1 | 0 | 251.06 | 14.6 | 246.5 | Hayfield | L | 1 | 0 |
| XS-3\|E\|2 | XS-3 | Existing | 2 | 14.6 | 246.5 | 29.3 | 242.59 | Hayfield | L | 1 | 0 |
| XS-3\|E\|3 | XS-3 | Existing | 3 | 29.3 | 242.59 | 41.8 | 240.2 | Hayfield | L | 1 | 0 |
| XS-3\|E\|4 | XS-3 | Existing | 4 | 41.8 | 240.2 | 79.5 | 239.42 | Hayfield | L | 1 | 0 |
| XS-3\|E\|5 | XS-3 | Existing | 5 | 79.5 | 239.42 | 124.2 | 238.73 | Hayfield | L | 1 | 0 |
| XS-3\|E\|6 | XS-3 | Existing | 6 | 124.2 | 238.73 | 168.1 | 238.19 | Hayfield | L | 1 | 0 |
| XS-3\|E\|7 | XS-3 | Existing | 7 | 168.1 | 238.19 | 206 | 238.284 | Hayfield | L | 1 | 0 |

… (360 more rows in the original file)

## HAR-2291\_Flood\_Profile\_Sheet.pdf

[Open the file](output/HAR-2291_Flood_Profile_Sheet.pdf) · PDF, 60 KB

```
River station (ft)
Streambed
225.90
227.10
227.60
229.00
229.50
231.20
231.50
232.30
232.60
234.20
234.60
236.00
236.50
100-yr existing
241.41
241.57
241.89
242.17
242.50
242.87
243.43
244.03
244.62
245.39
246.38
247.35
248.47
100-yr proposed
241.41
241.57
241.89
242.17
242.50
242.87
243.34
244.15
244.98
245.60
246.48
247.40
248.49
100-yr change
0.00
0.00
0.00
0.00
0.00
0.00
-0.09
+0.12
+0.36
+0.21
+0.10
+0.05
+0.02
500-yr existing
242.76
242.97
243.39
243.70
244.00
244.34
244.88
245.34
245.83
246.55
247.50
248.52
249.73
500-yr proposed
242.76
242.97
243.39
243.70
244.00
244.34
244.69
245.57
246.50
247.00
247.75
248.67
249.80
500-yr change
0.00
0.00
0.00
0.00
0.00
0.00
-0.19
+0.23
+0.67
+0.45
+0.25
+0.15
+0.07
Dec. 2023 computed
240.49
240.61
240.86
241.12
241.47
241.86
242.38
243.10
243.76
244.56
245.55
246.47
247.51
SITE DETAIL, RS 2300 to 4200
1 in = 250 ft horizontal, 1 in = 2.5 ft vertical (line styles as above)
Elevation (ft NAVD88)
NOTES
1. Elevations are NAVD88, in feet.
2. Steady-flow standard-step model, 13 surveyed sections (job 25-318).
    Straight lines between sections.
3. Discharge above / below Dudley Brook (cfs), memo WR-26-007:
    100-year 7,080 / 7,870.  500-year 9,690 / 10,780.
    December 18, 2023: 5,500 / 6,120.
4. Starting levels at XS-1 are from Harwell Dam Rating Table No. 4,
    converted from NGVD29 (minus 0.71 ft).
5. Proposed = yard fill on HAR-2291-C-102 Rev B, modeled as a
    full-height obstruction at XS-7 and XS-8.
6. Minimum yard grade = 500-year proposed level at XS-8 (245.57)
    + 1.0 ft, rounded up to 0.1 ft (SDS-C-114, 3.1 to 3.3).
7. Largest 100-year rise: 0.36 ft at XS-9. Limit: 1.0 ft.
8. Upstream is at left, as on the reach plan, HAR-2291-C-102.
0
400
800 ft
Main profile: 1 in = 400 ft H, 1 in = 5 ft V (11 x 17 sheet)
PENACOOK LIGHT & POWER COMPANY
Manchester, New Hampshire
TANNERY ROAD SUBSTATION, HARWELL, NH
Yard raise and expansion (project HAR-2291)
Cold Spring River: water surface profiles
100- and 500-year floods, existing and proposed
DRAWING
REV
DATE
PREPARED
CHECKED
0
500
1,000
1,500
2,000
2,500
3,000
3,500
4,000
4,500
5,000
5,500
224
226
228
230
232
234
236
238
240
242
244
246
248
250
Elevation (ft NAVD88)
HWM-1
HWM-2
HWM-3
HWM-4
HWM-5
HWM-6
HWM-7 (Poor, not used)
HWM-8
HWM-9
HWM-10
LIMITS OF YARD
RS 2890 to 3240
MIN. GRADE 246.6
DUDLEY BROOK
enters left, RS 1800
HARWELL DAM, RS 0
spillway crest 235.29
FLOW
XS-1
XS-2
XS-3
XS-4
XS-5
XS-6
XS-7
XS-8
XS-9
XS-10
XS-11
XS-12
XS-13
500-year, proposed
500-year, existing
100-year, proposed
100-year, existing
Dec. 18, 2023 flood, computed (calibration)
Streambed (thalweg)
High-water mark, Excellent
High-water mark, Good
High-water mark, Fair
High-water mark, Poor
2,400
2,600
2,800
3,000
3,200
3,400
3,600
3,800
4,000
4,200
242
243
244
245
246
247
MIN. YARD GRADE 246.6
HWM-6
HWM-7
HWM-8
XS-6
XS-7
XS-8
XS-9
XS-10
```
