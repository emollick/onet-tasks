# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## VCS-G1-0100\_G1\_attachment\_load\_model.xlsx

[Open the file](output/VCS-G1-0100_G1_attachment_load_model.xlsx) · Excel workbook, 3.3 MB

**Sheet: Summary**

| G1 galley attachment: configuration, added weight and margins |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| WB-330, VCS-G1-0100 Rev D, to VCS-DRD-2217 Rev C. Weights: VCS-WS-2217 Rev D, 7 January 2026, 1,318.5 lb. All values are live. |   |   |   |   |   |   |
| Selected: aft row at STA 337, R1 and R2 TL4400-12, R3 TL4400-08, no R4. Adds 1.61 lb. Lowest margin +0.124 (R1, case E1, emergency landing, forward). Meets +0.10. |   |   |   |   |   |   |
| Drawing: does not meet +0.10. Short: R1 -0.405 in E1, R2 -0.381 in E1, R3 -0.062 in E5. |   |   |   |   |   |   |
| Configuration and added weight |   |   |   |   |   |   |
| Change | Drawing Rev D | Selected | Added weight, lb |   | Status of the selected configuration |   |
| Aft fitting row, STA | 333 | 337 | 0.44 |   | Model checks | OK |
| Tie rods R1 and R2 | TL4400-08 | TL4400-12 | 1.0531 |   | Meets the margin | Yes |
| Tie rod R3 | TL4400-06 | TL4400-08 | 0.1154 |   | Lightest that does | Yes |
| Tie rod R4 | Not fitted | Not fitted | 0 |   | Growth left | 2.1%, 28 lb, all items in proportion |
| Total |   |   | 1.6085 |   |   |   |
| Lowest margin of safety at each fitting and rod, before and after |   |   |   |   |   |   |
| Fitting or rod | Drawing Rev D |   |   | Selected |   |   |
|   | Margin | Case | Failure mode | Margin | Case | Failure mode |
| F1 | 0.273 | E1 | Track compression with shear | 0.245 | E1 | Track compression with shear |
| F2 | 0.3711 | E1 | Track compression with shear | 0.3244 | E1 | Track compression with shear |
| F3 | 0.442 | E1 | Track compression with shear | 0.3693 | E1 | Track compression with shear |
| F4 | 2.4122 | E3 | Track tension with shear | 1.9465 | E5 | Track tension with shear |
| F5 | 2.7299 | E3 | Track tension with shear | 2.5994 | E3 | Track tension with shear |
| F6 | 2.2837 | E1 | Track tension with shear | 1.8142 | E6 | Track tension with shear |
| R1 | -0.4053 | E1 | Column buckling of tube | 0.1235 | E1 | Overhead hardpoint, compression |
| R2 | -0.3809 | E1 | Column buckling of tube | 0.1271 | E1 | Overhead hardpoint, compression |
| R3 | -0.0618 | E5 | Column buckling of tube | 0.816 | E5 | Column buckling of tube |
| R4 | n/a | - | Not fitted | n/a | - | Not fitted |
| Lowest | -0.4053 | E1 | Column buckling of tube | 0.1235 | E1 | Overhead hardpoint, compression |
| Why this one: what each kind of change can reach |   |   |   |   |   |   |
| Changes used | Best margin | Number that meet | Lightest that meets | Its added weight, lb | Its lowest margin | In short |
| Rail only | -0.3388 | 0 of 3 | none | none | - | Rods alone reach +0.053 and the rail alone −0.339; together they reach +0.162 with no fourth rod. R4 works too, but the lightest set with it adds 3.06 lb. |
| Rods only | 0.0534 | 0 of 35 | none | none | - |   |
| R4 only | -0.1955 | 0 of 6 | none | none | - |   |
| Rail and rods | 0.1624 | 30 of 105 | STA 337, -12 / -08 | 1.6085 | 0.1235 |   |
| Rail and R4 | -0.1485 | 0 of 18 | none | none | - |   |
| Rods and R4 | 0.3675 | 80 of 210 | STA 333, -10 / -08 / R4 -10 | 3.0631 | 0.2886 |   |
| Rail, rods and R4 | 0.3624 | 240 of 630 | STA 335, -10 / -08 / R4 -10 | 3.2831 | 0.3112 |   |
| Lightest configurations that meet the requirement |   |   |   |   |   |   |
| Order | Added weight, lb | Lowest margin | Configuration (R1 and R2 / R3) | Set by | Growth left, lb | Is it selected? |
| 1 | 1.6085 | 0.1235 | STA 337, -12 / -08 | R1, E1 | 28.2112 | Selected |
| 2 | 1.7939 | 0.1235 | STA 337, -12 / -10 | R1, E1 | 28.184 | 0 |
| 3 | 1.8119 | 0.1192 | STA 337, -14 / -08 | R1, E1 | 23.0662 | 0 |
| 4 | 1.8285 | 0.1624 | STA 339, -12 / -08 | R2, E1 | 74.7415 | 0 |
| 5 | 1.9972 | 0.1192 | STA 337, -14 / -10 | R1, E1 | 23.039 | 0 |
| As issued, at the Rev D weights: STA 339 with the same rods would add 0.22 lb more and raise the growth left from 28 lb to 75 lb. DRD section 6 selects on added weight alone, so STA 337 stands. |   |   |   |   |   |   |
| Cases are those of DRD Table 1. Rod sizes are Tarrant TL4400 dash numbers. Loads are ultimate. Interface loads for every case are on sheet Selected (section A) and, for the drawing configuration, on sheet Drawing. |   |   |   |   |   |   |
| To run new weights: change the yellow cells on sheet Weights. To try another configuration: change the yellow cells in column C of sheet Inputs. |   |   |   |   |   |   |
| Prepared by: |   | Checked by: |   |   | Date: |   |

**Sheet: Inputs**

| Inputs: configuration, load factors and criteria |   |   |   |   |   |
|---|---|---|---|---|---|
| Yellow: change freely. Blue-grey: fixed by the drawing, ICD or DRD, change only when that document is reissued. Item weights are on sheet Weights. |   |   |   |   |   |
| 1. Configuration |   |   |   |   |   |
|   | Drawing | Selected | Allowed values |   |   |
| Aft fitting row, STA | 333 | 337 | 333, 335, 337 or 339 (ICD stations, DRD section 6) |   |   |
| Tie rods R1 and R2 | TL4400-08 | TL4400-12 | TL4400-06 to -16, same size for both |   |   |
| Tie rod R3 | TL4400-06 | TL4400-08 | TL4400-06 to -16 |   |   |
| Tie rod R4 (T4 to UH-2) | None | None | None, or TL4400-06 to -16 |   |   |
| 2. Ultimate load factors (DRD Table 1). Direction in which the galley is loaded |   |   |   |   |   |
| Case | nx (+ aft) | ny (+ right) | nz (+ up) | Condition |   |
| E1 | -9 | 0 | 0 | Emergency landing, forward |   |
| E2 | 1.5 | 0 | 0 | Emergency landing, aft |   |
| E3 | 0 | 0 | 3 | Emergency landing, up |   |
| E4 | 0 | 0 | -6 | Emergency landing, down |   |
| E5 | 0 | 3 | 0 | Emergency landing, side right |   |
| E6 | 0 | -3 | 0 | Emergency landing, side left |   |
| L1 | -0.3 | 0 | -5.4 | Vertical gust, down |   |
| L2 | 0.3 | 0 | 2.55 | Vertical gust, up |   |
| L3 | 0 | 1.65 | -1.5 | Lateral gust, right |   |
| L4 | 0 | -1.65 | -1.5 | Lateral gust, left |   |
| L5 | -1.8 | 0 | -4.8 | Hard landing with braking |   |
| 3. Criteria and weight rules |   |   |   |   |   |
| Item | Value | Source |   |   |   |
| Required margin of safety | 0.1 | DRD 5.1 |   |   |   |
| Rail weight per inch aft, lb/in | 0.11 | DRD section 6 |   |   |   |
| Rail weight counted from STA | 333 | DRD section 6 |   |   |   |
| R4 bracket weight, lb | 1.65 | DRD section 6 |   |   |   |
| Overhead load cone, deg | 20 | ICD 4.3.1 |   |   |   |
| Aft slot travel, +/- in | 0.25 | Drawing note 5 |   |   |   |
| Balance tolerance, lb or in-lb | 0.01 | Model check |   |   |   |
| 4. Geometry, aircraft axes, in (drawing VCS-G1-0100 Rev D) |   |   |   |   |   |
| Point | STA | RBL | WL | To hardpoint or track | Note |
| Galley origin | 304 | 36 | 200 |   | Item CG axes start here; moments are taken here |
| Forward row F1, F2, F3 | 307 | per track | 200 | A, B, C | Frozen |
| Aft row F4, F5, F6 | section 1 | per track | 200 | A, B, C | STA from section 1 |
| T1 (rod R1) | 309 | 41.5 | 281 | UH-1 | Frozen |
| T2 (rod R2) | 309 | 75 | 281 | UH-3 | Frozen |
| T3 (rod R3) | 314 | 78 | 281 | UH-4 | Frozen |
| T4 (rod R4) | 309 | 59.5 | 281 | UH-2 | Reserved position |

**Sheet: Weights**

| Item weights and CGs |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Same column and row layout as weight statement VCS-WS-2217 Rev D, so a new statement can be pasted over A9:K26 (Paste Special, Formulas, keeps the colors). |   |   |   |   |   |   |   |   |   |   |
| Yellow cells are yours to change. Rows 27 to 32 are spare for added items. Type must read Trolley for anything that stands on its own wheels (DRD 3.4). |   |   |   |   |   |   |   |   |   |   |
| Axes: galley axes, inches, x aft, y right, z up from the galley origin. The workbook converts to aircraft axes (sheet Applied loads). |   |   |   |   |   |   |   |   |   |   |
| Source in use: |   | VCS-WS-2217 Rev D, 7 January 2026 |   |   |   |   |   |   |   |   |
| Item | Description | P/N | Empty weight, lb | Max contents, lb | Total, lb | x, in | y, in | z, in | Type | Basis |
| 1 | Galley structure, bonded panel assy | VCS-G1-1000-1 | 206.4 | 0 | 206.4 | 17.6 | 21.8 | 39.5 | Structure/systems | CAD, 3% growth |
| 2 | Base rail and lower close-out | VCS-G1-1015-1 | 19.8 | 0 | 19.8 | 18 | 22 | 2.1 | Structure/systems | CAD, 3% growth |
| 3 | Upper fitting support structure | VCS-G1-1040-1 | 11.2 | 0 | 11.2 | 10.5 | 24 | 78.6 | Structure/systems | CAD, 3% growth |
| 4 | Worktop, splash panel, latches | VCS-G1-1060-3 | 27.5 | 0 | 27.5 | 22.4 | 22 | 42.8 | Structure/systems | CAD, 3% growth |
| 5 | Electrical panel and harness | VCS-G1-2400-1 | 24.6 | 0 | 24.6 | 8.2 | 39.2 | 70.4 | Structure/systems | Weighed, unit 001 |
| 6 | Water and waste plumbing, filter | VCS-G1-3800-5 | 18.9 | 0 | 18.9 | 5.6 | 36.8 | 38 | Structure/systems | CAD, 3% growth |
| 7 | Trolley, full size, bay 101 | ATLAS FS | 55 | 165 | 220 | 19.2 | 6.6 | 20.4 | Trolley | Placard |
| 8 | Trolley, full size, bay 102 | ATLAS FS | 55 | 165 | 220 | 19.2 | 18.7 | 20.4 | Trolley | Placard |
| 9 | Trolley, full size, bay 103 | ATLAS FS | 55 | 165 | 220 | 19.2 | 30.8 | 20.4 | Trolley | Placard |
| 10 | Waste bin, bay 104 | VCS-WB-12 | 9.5 | 22 | 31.5 | 20.5 | 40.2 | 21.5 | Equipment | Vendor spec + placard |
| 11 | Steam oven, bay 201 | OVN-S32 | 52.9 | 24.3 | 77.2 | 18.8 | 10.4 | 53.6 | Equipment | Vendor spec + placard |
| 12 | Steam oven, bay 202 | OVN-S32 | 52.9 | 24.3 | 77.2 | 18.8 | 23.2 | 53.6 | Equipment | Vendor spec + placard |
| 13 | Beverage maker, bay 203 | BEV-6L | 20.7 | 4.4 | 25.1 | 20.1 | 32.4 | 51.8 | Equipment | Vendor spec + placard |
| 14 | Beverage maker, bay 204 | BEV-6L | 20.7 | 4.4 | 25.1 | 20.1 | 39.6 | 51.8 | Equipment | Vendor spec + placard |
| 15 | Standard container, bay 301 | ATLAS SC | 5.5 | 26.5 | 32 | 17.5 | 6.4 | 70.9 | Equipment | Vendor spec + placard |
| 16 | Standard container, bay 302 | ATLAS SC | 5.5 | 26.5 | 32 | 17.5 | 17.9 | 70.9 | Equipment | Vendor spec + placard |
| 17 | Standard container, bay 303 | ATLAS SC | 5.5 | 26.5 | 32 | 17.5 | 29.4 | 70.9 | Equipment | Vendor spec + placard |
| 18 | Misc stowage, bay 304 | - | 0 | 18 | 18 | 18.4 | 39.4 | 64.5 | Equipment | Placard |
| 19 |   |   |   |   | 0 |   |   |   |   |   |
| 20 |   |   |   |   | 0 |   |   |   |   |   |
| 21 |   |   |   |   | 0 |   |   |   |   |   |
| 22 |   |   |   |   | 0 |   |   |   |   |   |
| 23 |   |   |   |   | 0 |   |   |   |   |   |
| 24 |   |   |   |   | 0 |   |   |   |   |   |
|   | Total, and CG |   | 646.6 | 671.9 | 1318.5 | 18.408 | 21.1648 | 34.6504 |   |   |

**Sheet: Selected**

| Selected configuration |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Aft row STA 337, R1 and R2 TL4400-12, R3 TL4400-08, R4 not fitted. Added weight 1.61 lb. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Results are in sections A to C. The calculation that feeds them is below in D to H. Nothing on this sheet needs typing; change Inputs and Weights. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Loads by the galley on the aircraft, lb ultimate (+ aft, right, up; rods + tension) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Support | Load | E1 | E2 | E3 | E4 | E5 | E6 | L1 | L2 | L3 | L4 | L5 |   |   |   |
| F1 | Px | -2661.45 | 443.575 | -8.0033 | 22.6425 | 96.6325 | -96.6325 | -68.3366 | 81.9121 | 58.8085 | -47.4872 | -514.175 |   |   |   |
| F1 | Py | 106.448 | -17.7414 | -14.7108 | 0.7912 | 391.589 | -391.589 | 4.2603 | -16.0525 | 215.572 | -215.176 | 21.9226 |   |   |   |
| F1 | Pz | -1078.84 | 179.807 | 615.33 | -580.108 | 513.15 | -513.15 | -558.059 | 558.992 | 137.206 | -427.26 | -679.855 |   |   |   |
| F2 | Px | -2367.05 | 394.508 | -14.3125 | 22.5587 | 9.3043 | -9.3043 | -58.5987 | 66.7359 | 10.757 | 0.5223 | -455.362 |   |   |   |
| F2 | Py | 99.3516 | -16.5586 | -13.7301 | 0.7384 | 365.483 | -365.483 | 3.9763 | -14.9823 | 201.201 | -200.831 | 20.4611 |   |   |   |
| F2 | Pz | -923.58 | 153.93 | 520.012 | -530.734 | 4.1376 | -4.1376 | -508.447 | 472.796 | -130.408 | -134.959 | -609.303 |   |   |   |
| F3 | Px | -2581.51 | 430.251 | -24.5501 | 27.611 | -85.0944 | 85.0944 | -61.2004 | 65.1827 | -39.8991 | 53.7046 | -494.213 |   |   |   |
| F3 | Py | 117.093 | -19.5155 | -16.1819 | 0.8703 | 430.748 | -430.748 | 4.6864 | -17.6577 | 237.129 | -236.694 | 24.1148 |   |   |   |
| F3 | Pz | -1197.87 | 199.645 | 665.098 | -735.505 | -596.142 | 596.142 | -701.884 | 605.263 | -511.754 | 144.002 | -827.978 |   |   |   |
| F4 | Px | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| F4 | Py | -106.272 | 17.712 | -6.4405 | -0.7332 | 549.783 | -549.783 | -4.2023 | -1.932 | 302.197 | -302.564 | -21.8409 |   |   |   |
| F4 | Pz | 650.736 | -108.456 | 745.532 | -662.631 | 738.917 | -738.917 | -574.677 | 612.011 | 240.746 | -572.062 | -399.958 |   |   |   |
| F5 | Px | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| F5 | Py | -99.8312 | 16.6385 | -6.0501 | -0.6888 | 516.463 | -516.463 | -3.9476 | -1.8149 | 283.882 | -284.227 | -20.5172 |   |   |   |
| F5 | Pz | 617.221 | -102.87 | 625.101 | -611.83 | 8.9392 | -8.9392 | -530.073 | 510.762 | -148.041 | -157.874 | -366.02 |   |   |   |
| F6 | Px | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| F6 | Py | -115.933 | 19.3222 | -7.026 | -0.7999 | 599.763 | -599.763 | -4.5843 | -2.1077 | 329.67 | -330.07 | -23.8265 |   |   |   |
| F6 | Pz | 876.271 | -146.045 | 785.887 | -847.973 | -844.038 | 844.038 | -733.966 | 638.795 | -676.214 | 252.228 | -503.124 |   |   |   |
| R1 | Axial | -2198.42 | 366.403 | 19.1389 | -33.2614 | -17.1001 | 17.1001 | -103.216 | 89.5486 | -17.7204 | 1.0897 | -466.292 |   |   |   |
| R2 | Axial | -2191.42 | 365.237 | 29.117 | -41.7647 | -4.4929 | 4.4929 | -110.636 | 97.7968 | -12.9123 | -7.9701 | -471.696 |   |   |   |
| R3 | Axial | 47.388 | -7.898 | -65.299 | 0.8841 | -1114.27 | 1114.27 | 2.3753 | -57.0838 | -612.627 | 613.069 | 10.1848 |   |   |   |
| R4 | Axial | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| Px at F4, F5 and F6 is zero because the aft holes are slotted fore-aft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Margins of safety |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Support | At | E1 | E2 | E3 | E4 | E5 | E6 | L1 | L2 | L3 | L4 | L5 | Lowest | Case | Failure mode in that case |
| F1 | A-307 | 0.245 | 5.6274 | 2.5748 | 6.2321 | 2.8437 | 4.9541 | 6.4458 | 2.9184 | 10.2046 | 7.3588 | 3.5728 | 0.245 | E1 | Track compression with shear |
| F2 | B-307 | 0.3244 | 6.079 | 2.9411 | 6.4329 | 8.0247 | 8.0258 | 6.6955 | 3.3185 | 13.4069 | 13.328 | 3.8295 | 0.3244 | E1 | Track compression with shear |
| F3 | C-307 | 0.3693 | 6.1128 | 2.6071 | 5.1122 | 4.6887 | 2.6503 | 5.3772 | 2.9554 | 6.6838 | 10.4112 | 3.4364 | 0.3693 | E1 | Track compression with shear |
| F4 | A-337 | 2.6692 | 40.1923 | 2.2191 | 5.8666 | 1.9465 | 3.6242 | 6.9172 | 2.9215 | 6.8511 | 5.7445 | 10.3526 | 1.9465 | E5 | Track tension with shear |
| F5 | B-337 | 2.6269 | 40.0414 | 2.5994 | 6.0281 | 5.9678 | 5.9698 | 7.1118 | 3.4052 | 10.6219 | 10.4849 | 10.7218 | 2.5994 | E3 | Track tension with shear |
| F6 | C-337 | 1.957 | 32.1492 | 2.3083 | 4.7785 | 3.4474 | 1.8142 | 5.6759 | 3.0702 | 5.2801 | 6.9715 | 8.724 | 1.8142 | E6 | Track tension with shear |
| R1 | UH-1 | 0.1235 | 5.7412 | 128.056 | 73.2602 | 143.443 | 143.443 | 22.9304 | 26.5828 | 138.387 | 2265.64 | 4.2971 | 0.1235 | E1 | Overhead hardpoint, compression |
| R2 | UH-3 | 0.1271 | 5.7627 | 83.8301 | 58.1409 | 548.759 | 548.759 | 21.3255 | 24.2564 | 190.291 | 308.909 | 4.2364 | 0.1271 | E1 | Overhead hardpoint, compression |
| R3 | UH-4 | 43.315 | 255.206 | 29.9885 | 2374.39 | 0.816 | 0.8846 | 883.115 | 34.4482 | 2.303 | 2.4254 | 205.189 | 0.816 | E5 | Column buckling of tube |
| R4 | UH-2 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | - | Not fitted |
| Lowest | R1 | 0.1235 | 5.6274 | 2.2191 | 4.7785 | 0.816 | 0.8846 | 5.3772 | 2.9184 | 2.303 | 2.4254 | 3.4364 | 0.1235 | E1 | Overhead hardpoint, compression |
| Required +0.10 or better (DRD 5.1). Red cells fall short. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C. Balance: interface loads against applied loads, moments about the galley origin |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sum |   | E1 | E2 | E3 | E4 | E5 | E6 | L1 | L2 | L3 | L4 | L5 |   |   |   |
| Fx, lb | Applied | -11866.5 | 1977.75 | 0 | 0 | 0 | 0 | -395.55 | 395.55 | 0 | 0 | -2373.3 |   |   |   |
|   | At interface | -11866.5 | 1977.75 | 0 | 0 | 0 | 0 | -395.55 | 395.55 | 0 | 0 | -2373.3 |   |   |   |
|   | Difference | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| Fy, lb | Applied | 0 | 0 | 0 | 0 | 3955.5 | -3955.5 | 0 | 0 | 2175.53 | -2175.53 | 0 |   |   |   |
|   | At interface | 0 | 0 | 0 | 0 | 3955.5 | -3955.5 | 0 | 0 | 2175.53 | -2175.53 | 0 |   |   |   |
|   | Difference | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| Fz, lb | Applied | 0 | 0 | 3955.5 | -3951 | 0 | 0 | -3555.9 | 3362.18 | -987.75 | -987.75 | -3160.8 |   |   |   |
|   | At interface | 0 | 0 | 3955.5 | -3951 | 0 | 0 | -3555.9 | 3362.18 | -987.75 | -987.75 | -3160.8 |   |   |   |
|   | Difference | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| Mx, in-lb | Applied | 0 | 0 | 83717.3 | -93382.7 | -137060 | 137060 | -84044.4 | 71159.7 | -98728.5 | 52037.2 | -74706.1 |   |   |   |
|   | At interface | 0 | 0 | 83717.3 | -93382.7 | -137060 | 137060 | -84044.4 | 71159.7 | -98728.5 | 52037.2 | -74706.1 |   |   |   |
|   | Difference | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| My, in-lb | Applied | -411179 | 68529.9 | -72812.7 | 69593.3 | 0 | 0 | 48928 | -48184.8 | 17398.3 | 17398.3 | -26561.2 |   |   |   |
|   | At interface | -411179 | 68529.9 | -72812.7 | 69593.3 | 0 | 0 | 48928 | -48184.8 | 17398.3 | 17398.3 | -26561.2 |   |   |   |
|   | Difference | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| Mz, in-lb | Applied | 251152 | -41858.7 | 0 | 0 | 72812.7 | -72812.7 | 8371.73 | -8371.73 | 40047 | -40047 | 50230.4 |   |   |   |

… (90 more rows in the original file)

**Sheet: Drawing**

| Drawing configuration (VCS-G1-0100 Rev D) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Aft row STA 333, R1 and R2 TL4400-08, R3 TL4400-06, R4 not fitted. Added weight 0.00 lb. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Results are in sections A to C. The calculation that feeds them is below in D to H. Nothing on this sheet needs typing; change Inputs and Weights. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| A. Loads by the galley on the aircraft, lb ultimate (+ aft, right, up; rods + tension) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Support | Load | E1 | E2 | E3 | E4 | E5 | E6 | L1 | L2 | L3 | L4 | L5 |   |   |   |
| F1 | Px | -2620.56 | 436.76 | 53.8301 | -38.0279 | 198.641 | -198.641 | -121.577 | 133.108 | 99.7454 | -118.759 | -554.534 |   |   |   |
| F1 | Py | 105.34 | -17.5567 | -15.2833 | 0.4341 | 353.555 | -353.555 | 3.902 | -16.5021 | 194.564 | -194.347 | 21.4153 |   |   |   |
| F1 | Pz | -990.221 | 165.037 | 685.298 | -641.146 | 595.296 | -595.296 | -610.039 | 615.51 | 167.126 | -487.699 | -710.961 |   |   |   |
| F2 | Px | -2300.53 | 383.422 | 44.3485 | -34.8884 | 10.1738 | -10.1738 | -108.084 | 114.38 | -3.1265 | -14.3177 | -488.017 |   |   |   |
| F2 | Py | 98.3175 | -16.3862 | -14.2644 | 0.4051 | 329.985 | -329.985 | 3.6419 | -15.402 | 181.593 | -181.391 | 19.9876 |   |   |   |
| F2 | Pz | -838.235 | 139.706 | 581.447 | -590.303 | 4.3103 | -4.3103 | -559.214 | 522.171 | -145.205 | -149.946 | -639.89 |   |   |   |
| F3 | Px | -2471.49 | 411.916 | 43.9833 | -39.3756 | -195.811 | 195.811 | -117.821 | 119.769 | -117.54 | 97.8525 | -525.799 |   |   |   |
| F3 | Py | 115.874 | -19.3124 | -16.8116 | 0.4775 | 388.911 | -388.911 | 4.2922 | -18.1523 | 214.02 | -213.782 | 23.5568 |   |   |   |
| F3 | Pz | -1074.07 | 179.012 | 746.905 | -822.878 | -692.885 | 692.885 | -776.393 | 670.671 | -586.806 | 175.367 | -873.117 |   |   |   |
| F4 | Px | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| F4 | Py | -102.325 | 17.0541 | -7.7016 | -0.8636 | 556.552 | -556.552 | -4.1881 | -3.1356 | 305.888 | -306.319 | -21.1559 |   |   |   |
| F4 | Pz | 548.548 | -91.4247 | 644.725 | -586.373 | 511.429 | -511.429 | -509.451 | 529.731 | 134.693 | -427.879 | -359.389 |   |   |   |
| F5 | Px | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| F5 | Py | -98.914 | 16.4857 | -7.4449 | -0.8348 | 538 | -538 | -4.0485 | -3.031 | 295.691 | -296.109 | -20.4507 |   |   |   |
| F5 | Pz | 516.9 | -86.1499 | 549.591 | -539.508 | -0.2344 | 0.2344 | -468.327 | 449.922 | -135.006 | -134.748 | -328.226 |   |   |   |
| F6 | Px | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| F6 | Py | -112.557 | 18.7595 | -8.4718 | -0.95 | 612.207 | -612.207 | -4.6069 | -3.4491 | 336.476 | -336.951 | -23.2714 |   |   |   |
| F6 | Pz | 727.418 | -121.236 | 701.299 | -743.009 | -600.567 | 600.567 | -644.46 | 571.857 | -516.064 | 144.56 | -448.923 |   |   |   |
| R1 | Axial | -2317.51 | 386.252 | -76.6853 | 60.0866 | 19.198 | -19.198 | -23.1724 | 12.0679 | 25.5806 | 4.4627 | -415.433 |   |   |   |
| R2 | Axial | -2296.66 | 382.777 | -69.9803 | 55.7552 | -32.2085 | 32.2085 | -26.3757 | 17.072 | -3.7759 | 31.6535 | -414.728 |   |   |   |
| R3 | Axial | 54.8447 | -9.1408 | -69.178 | -2.619 | -1190.53 | 1190.53 | -0.529 | -60.6295 | -655.449 | 654.139 | 8.8737 |   |   |   |
| R4 | Axial | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| Px at F4, F5 and F6 is zero because the aft holes are slotted fore-aft. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| B. Margins of safety |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Support | At | E1 | E2 | E3 | E4 | E5 | E6 | L1 | L2 | L3 | L4 | L5 | Lowest | Case | Failure mode in that case |
| F1 | A-307 | 0.273 | 5.864 | 2.2061 | 5.5342 | 2.3973 | 4.4624 | 5.6958 | 2.5412 | 9.1675 | 6.5126 | 3.3115 | 0.273 | E1 | Track compression with shear |
| F2 | B-307 | 0.3711 | 6.4189 | 2.5213 | 5.6748 | 8.9935 | 8.9951 | 5.8815 | 2.8894 | 14.1093 | 13.9383 | 3.5573 | 0.3711 | E1 | Track compression with shear |
| F3 | C-307 | 0.442 | 6.5942 | 2.2107 | 4.4599 | 4.2102 | 2.2195 | 4.7045 | 2.5554 | 5.8788 | 9.4443 | 3.1948 | 0.442 | E1 | Track compression with shear |
| F4 | A-333 | 2.9833 | 43.83 | 2.4122 | 6.1627 | 2.5505 | 3.9929 | 7.2438 | 3.153 | 8.3714 | 6.4456 | 10.6575 | 2.4122 | E3 | Track tension with shear |
| F5 | B-333 | 2.9382 | 43.6929 | 2.7299 | 6.3215 | 5.1338 | 5.1338 | 7.4338 | 3.5563 | 9.4274 | 9.4171 | 11.001 | 2.7299 | E3 | Track tension with shear |
| F6 | C-333 | 2.2837 | 35.5097 | 2.4221 | 5.0565 | 3.78 | 2.3601 | 5.9823 | 3.1968 | 5.9019 | 8.3288 | 9.0052 | 2.2837 | E1 | Track tension with shear |
| R1 | UH-1 | -0.4053 | 5.3948 | 16.9725 | 40.1073 | 127.659 | 70.7898 | 58.4769 | 203.676 | 95.5577 | 552.471 | 2.3176 | -0.4053 | E1 | Column buckling of tube |
| R2 | UH-3 | -0.3809 | 5.4529 | 19.3165 | 43.3008 | 43.1424 | 75.6879 | 52.9042 | 143.681 | 375.538 | 77.0326 | 2.4282 | -0.3809 | E1 | Column buckling of tube |
| R3 | UH-4 | 37.2899 | 121.19 | 15.1454 | 425.463 | -0.0618 | 0.7639 | 2110.56 | 17.4219 | 0.704 | 2.2103 | 235.654 | -0.0618 | E5 | Column buckling of tube |
| R4 | UH-2 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | - | Not fitted |
| Lowest | R1 | -0.4053 | 5.3948 | 2.2061 | 4.4599 | -0.0618 | 0.7639 | 4.7045 | 2.5412 | 0.704 | 2.2103 | 2.3176 | -0.4053 | E1 | Column buckling of tube |
| Required +0.10 or better (DRD 5.1). Red cells fall short. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| C. Balance: interface loads against applied loads, moments about the galley origin |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Sum |   | E1 | E2 | E3 | E4 | E5 | E6 | L1 | L2 | L3 | L4 | L5 |   |   |   |
| Fx, lb | Applied | -11866.5 | 1977.75 | 0 | 0 | 0 | 0 | -395.55 | 395.55 | 0 | 0 | -2373.3 |   |   |   |
|   | At interface | -11866.5 | 1977.75 | 0 | 0 | 0 | 0 | -395.55 | 395.55 | 0 | 0 | -2373.3 |   |   |   |
|   | Difference | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| Fy, lb | Applied | 0 | 0 | 0 | 0 | 3955.5 | -3955.5 | 0 | 0 | 2175.53 | -2175.53 | 0 |   |   |   |
|   | At interface | 0 | 0 | 0 | 0 | 3955.5 | -3955.5 | 0 | 0 | 2175.53 | -2175.53 | 0 |   |   |   |
|   | Difference | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| Fz, lb | Applied | 0 | 0 | 3955.5 | -3951 | 0 | 0 | -3555.9 | 3362.18 | -987.75 | -987.75 | -3160.8 |   |   |   |
|   | At interface | 0 | 0 | 3955.5 | -3951 | 0 | 0 | -3555.9 | 3362.18 | -987.75 | -987.75 | -3160.8 |   |   |   |
|   | Difference | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| Mx, in-lb | Applied | 0 | 0 | 83717.3 | -93382.7 | -137060 | 137060 | -84044.4 | 71159.7 | -98728.5 | 52037.2 | -74706.1 |   |   |   |
|   | At interface | 0 | 0 | 83717.3 | -93382.7 | -137060 | 137060 | -84044.4 | 71159.7 | -98728.5 | 52037.2 | -74706.1 |   |   |   |
|   | Difference | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| My, in-lb | Applied | -411179 | 68529.9 | -72812.7 | 69593.3 | 0 | 0 | 48928 | -48184.8 | 17398.3 | 17398.3 | -26561.2 |   |   |   |
|   | At interface | -411179 | 68529.9 | -72812.7 | 69593.3 | 0 | 0 | 48928 | -48184.8 | 17398.3 | 17398.3 | -26561.2 |   |   |   |
|   | Difference | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |
| Mz, in-lb | Applied | 251152 | -41858.7 | 0 | 0 | 72812.7 | -72812.7 | 8371.73 | -8371.73 | 40047 | -40047 | 50230.4 |   |   |   |

… (90 more rows in the original file)

**Sheet: Alternatives**

| Alternatives considered |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| All margins and weights are live. They come from a full sweep of the 1,008 combinations section 6 allows (sheets All configurations and Sweep). |   |   |   |   |   |   |   |   |   |   |
| 1. Best that each kind of change can do |   |   |   |   |   |   |   |   |   |   |
| Changes used | Configurations | Best margin | Number that meet | Lightest that meets, lb | Aft row STA | R1 and R2 | R3 | R4 | Its lowest margin |   |
| None (drawing) | 1 | -0.4053 | 0 | none | - | - | - | - | - | 0 |
| Rail only | 3 | -0.3388 | 0 | none | - | - | - | - | - | 0 |
| Rods only | 35 | 0.0534 | 0 | none | - | - | - | - | - | 0 |
| R4 only | 6 | -0.1955 | 0 | none | - | - | - | - | - | 0 |
| Rail and rods | 105 | 0.1624 | 30 | 1.6085 | 337 | TL4400-12 | TL4400-08 | None | 0.1235 | 1.6085 |
| Rail and R4 | 18 | -0.1485 | 0 | none | - | - | - | - | - | 0 |
| Rods and R4 | 210 | 0.3675 | 80 | 3.0631 | 333 | TL4400-10 | TL4400-08 | TL4400-10 | 0.2886 | 3.0631 |
| Rail, rods and R4 | 630 | 0.3624 | 240 | 3.2831 | 335 | TL4400-10 | TL4400-08 | TL4400-10 | 0.3112 | 3.2831 |
| 2. Ten lightest configurations that meet the requirement, lightest first |   |   |   |   |   |   |   |   |   |   |
| Order | No. | Added weight, lb | Lowest margin | Set by | Aft row STA | R1 and R2 | R3 | R4 | Uniform weight growth left, lb |   |
| 1 | 638 | 1.6085 | 0.1235 | R1, E1 | 337 | TL4400-12 | TL4400-08 | None | 28.2112 |   |
| 2 | 645 | 1.7939 | 0.1235 | R1, E1 | 337 | TL4400-12 | TL4400-10 | None | 28.184 |   |
| 3 | 680 | 1.8119 | 0.1192 | R1, E1 | 337 | TL4400-14 | TL4400-08 | None | 23.0662 |   |
| 4 | 890 | 1.8285 | 0.1624 | R2, E1 | 339 | TL4400-12 | TL4400-08 | None | 74.7415 |   |
| 5 | 687 | 1.9972 | 0.1192 | R1, E1 | 337 | TL4400-14 | TL4400-10 | None | 23.039 |   |
| 6 | 897 | 2.0139 | 0.1624 | R2, E1 | 339 | TL4400-12 | TL4400-10 | None | 74.7686 |   |
| 7 | 932 | 2.0319 | 0.1575 | R2, E1 | 339 | TL4400-14 | TL4400-08 | None | 68.9439 |   |
| 8 | 652 | 2.1087 | 0.1235 | R1, E1 | 337 | TL4400-12 | TL4400-12 | None | 28.1501 |   |
| 9 | 659 | 2.2 | 0.1235 | R1, E1 | 337 | TL4400-12 | TL4400-14 | None | 28.1356 |   |
| 10 | 939 | 2.2172 | 0.1575 | R2, E1 | 339 | TL4400-14 | TL4400-10 | None | 68.9711 |   |
| Growth left is the weight the whole galley can gain, spread over all items in proportion, before the lowest margin falls to +0.10. |   |   |   |   |   |   |   |   |   |   |
| 3. Side by side comparison. The yellow cells can be changed to compare any other configuration |   |   |   |   |   |   |   |   |   |   |
| Aft row STA | R1 and R2 | R3 | R4 | Added weight, lb | Lowest margin | Set by | Meets | Changes used |   |   |
| 333 | TL4400-08 | TL4400-06 | None | 0 | -0.4053 | R1, E1 | No | None (drawing) |   |   |
| 337 | TL4400-08 | TL4400-06 | None | 0.44 | -0.3626 | R1, E1 | No | Rail only |   |   |
| 339 | TL4400-08 | TL4400-06 | None | 0.66 | -0.3388 | R1, E1 | No | Rail only |   |   |
| 333 | TL4400-12 | TL4400-08 | None | 1.1685 | 0.0534 | R1, E1 | No | Rods only |   |   |
| 333 | TL4400-08 | TL4400-06 | TL4400-08 | 2.3636 | -0.2117 | R1, E1 | No | R4 only |   |   |
| 335 | TL4400-12 | TL4400-08 | None | 1.3885 | 0.0862 | R1, E1 | No | Rail and rods |   |   |
| 339 | TL4400-10 | TL4400-06 | None | 1.0491 | 0.0745 | R3, E5 | No | Rail and rods |   |   |
| 339 | TL4400-10 | TL4400-08 | None | 1.1645 | 0.0768 | R1, E1 | No | Rail and rods |   |   |
| 337 | TL4400-10 | TL4400-08 | None | 0.9445 | 0.0391 | R1, E1 | No | Rail and rods |   |   |
| 337 | TL4400-12 | TL4400-08 | None | 1.6085 | 0.1235 | R1, E1 | Yes | Rail and rods |   |   |
| 337 | TL4400-14 | TL4400-08 | None | 1.8119 | 0.1192 | R1, E1 | Yes | Rail and rods |   |   |
| 339 | TL4400-12 | TL4400-08 | None | 1.8285 | 0.1624 | R2, E1 | Yes | Rail and rods |   |   |
| 333 | TL4400-10 | TL4400-08 | TL4400-10 | 3.0631 | 0.2886 | R1, E1 | Yes | Rods and R4 |   |   |
| Row 1 is the drawing configuration, unless changed. Selected now: STA 337, TL4400-12, TL4400-08, R4 None. |   |   |   |   |   |   |   |   |   |   |

**Sheet: All configurations**

| Every configuration section 6 allows |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Live: margins follow Weights, Inputs and Data. Use the filter arrows to sort or narrow the list. Each line is solved in its own block on sheet Sweep. |   |   |   |   |   |   |   |   |   |   |   |   |
| No. | Aft row STA | R1 and R2 | R3 | R4 | Changes used | Added weight, lb | Lowest margin | Set by | Case | Meets requirement | Order key (weight, passing only) | Lookup key |
| 1 | 333 | TL4400-06 | TL4400-06 | None | Rods only | -0.2491 | -0.6693 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-06\|None |
| 2 | 333 | TL4400-06 | TL4400-06 | TL4400-06 | Rods and R4 | 1.9895 | -0.5619 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-06\|TL4400-06 |
| 3 | 333 | TL4400-06 | TL4400-06 | TL4400-08 | Rods and R4 | 2.1145 | -0.5588 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-06\|TL4400-08 |
| 4 | 333 | TL4400-06 | TL4400-06 | TL4400-10 | Rods and R4 | 2.3095 | -0.5565 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-06\|TL4400-10 |
| 5 | 333 | TL4400-06 | TL4400-06 | TL4400-12 | Rods and R4 | 2.6423 | -0.5536 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-06\|TL4400-12 |
| 6 | 333 | TL4400-06 | TL4400-06 | TL4400-14 | Rods and R4 | 2.7444 | -0.5524 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-06\|TL4400-14 |
| 7 | 333 | TL4400-06 | TL4400-06 | TL4400-16 | Rods and R4 | 3.3348 | -0.5496 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-06\|TL4400-16 |
| 8 | 333 | TL4400-06 | TL4400-08 | None | Rods only | -0.1337 | -0.6693 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-08\|None |
| 9 | 333 | TL4400-06 | TL4400-08 | TL4400-06 | Rods and R4 | 2.1049 | -0.5619 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-08\|TL4400-06 |
| 10 | 333 | TL4400-06 | TL4400-08 | TL4400-08 | Rods and R4 | 2.2299 | -0.5588 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-08\|TL4400-08 |
| 11 | 333 | TL4400-06 | TL4400-08 | TL4400-10 | Rods and R4 | 2.4248 | -0.5565 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-08\|TL4400-10 |
| 12 | 333 | TL4400-06 | TL4400-08 | TL4400-12 | Rods and R4 | 2.7576 | -0.5537 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-08\|TL4400-12 |
| 13 | 333 | TL4400-06 | TL4400-08 | TL4400-14 | Rods and R4 | 2.8598 | -0.5524 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-08\|TL4400-14 |
| 14 | 333 | TL4400-06 | TL4400-08 | TL4400-16 | Rods and R4 | 3.4502 | -0.5496 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-08\|TL4400-16 |
| 15 | 333 | TL4400-06 | TL4400-10 | None | Rods only | 0.0516 | -0.6693 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-10\|None |
| 16 | 333 | TL4400-06 | TL4400-10 | TL4400-06 | Rods and R4 | 2.2903 | -0.5619 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-10\|TL4400-06 |
| 17 | 333 | TL4400-06 | TL4400-10 | TL4400-08 | Rods and R4 | 2.4152 | -0.5588 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-10\|TL4400-08 |
| 18 | 333 | TL4400-06 | TL4400-10 | TL4400-10 | Rods and R4 | 2.6102 | -0.5566 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-10\|TL4400-10 |
| 19 | 333 | TL4400-06 | TL4400-10 | TL4400-12 | Rods and R4 | 2.943 | -0.5537 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-10\|TL4400-12 |
| 20 | 333 | TL4400-06 | TL4400-10 | TL4400-14 | Rods and R4 | 3.0452 | -0.5524 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-10\|TL4400-14 |
| 21 | 333 | TL4400-06 | TL4400-10 | TL4400-16 | Rods and R4 | 3.6356 | -0.5496 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-10\|TL4400-16 |
| 22 | 333 | TL4400-06 | TL4400-12 | None | Rods only | 0.3665 | -0.6693 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-12\|None |
| 23 | 333 | TL4400-06 | TL4400-12 | TL4400-06 | Rods and R4 | 2.6051 | -0.562 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-12\|TL4400-06 |
| 24 | 333 | TL4400-06 | TL4400-12 | TL4400-08 | Rods and R4 | 2.7301 | -0.5588 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-12\|TL4400-08 |
| 25 | 333 | TL4400-06 | TL4400-12 | TL4400-10 | Rods and R4 | 2.9251 | -0.5566 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-12\|TL4400-10 |
| 26 | 333 | TL4400-06 | TL4400-12 | TL4400-12 | Rods and R4 | 3.2579 | -0.5537 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-12\|TL4400-12 |
| 27 | 333 | TL4400-06 | TL4400-12 | TL4400-14 | Rods and R4 | 3.36 | -0.5524 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-12\|TL4400-14 |
| 28 | 333 | TL4400-06 | TL4400-12 | TL4400-16 | Rods and R4 | 3.9504 | -0.5496 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-12\|TL4400-16 |
| 29 | 333 | TL4400-06 | TL4400-14 | None | Rods only | 0.4578 | -0.6693 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-14\|None |
| 30 | 333 | TL4400-06 | TL4400-14 | TL4400-06 | Rods and R4 | 2.6964 | -0.562 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-14\|TL4400-06 |
| 31 | 333 | TL4400-06 | TL4400-14 | TL4400-08 | Rods and R4 | 2.8214 | -0.5588 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-14\|TL4400-08 |
| 32 | 333 | TL4400-06 | TL4400-14 | TL4400-10 | Rods and R4 | 3.0164 | -0.5566 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-14\|TL4400-10 |
| 33 | 333 | TL4400-06 | TL4400-14 | TL4400-12 | Rods and R4 | 3.3492 | -0.5537 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-14\|TL4400-12 |
| 34 | 333 | TL4400-06 | TL4400-14 | TL4400-14 | Rods and R4 | 3.4513 | -0.5524 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-14\|TL4400-14 |
| 35 | 333 | TL4400-06 | TL4400-14 | TL4400-16 | Rods and R4 | 4.0417 | -0.5496 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-14\|TL4400-16 |
| 36 | 333 | TL4400-06 | TL4400-16 | None | Rods only | 1.0114 | -0.6693 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-16\|None |
| 37 | 333 | TL4400-06 | TL4400-16 | TL4400-06 | Rods and R4 | 3.25 | -0.562 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-16\|TL4400-06 |
| 38 | 333 | TL4400-06 | TL4400-16 | TL4400-08 | Rods and R4 | 3.375 | -0.5589 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-16\|TL4400-08 |
| 39 | 333 | TL4400-06 | TL4400-16 | TL4400-10 | Rods and R4 | 3.57 | -0.5566 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-16\|TL4400-10 |
| 40 | 333 | TL4400-06 | TL4400-16 | TL4400-12 | Rods and R4 | 3.9028 | -0.5537 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-16\|TL4400-12 |
| 41 | 333 | TL4400-06 | TL4400-16 | TL4400-14 | Rods and R4 | 4.0049 | -0.5525 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-16\|TL4400-14 |
| 42 | 333 | TL4400-06 | TL4400-16 | TL4400-16 | Rods and R4 | 4.5953 | -0.5497 | R1 | E1 | No | 0 | 333\|TL4400-06\|TL4400-16\|TL4400-16 |
| 43 | 333 | TL4400-08 | TL4400-06 | None | None (drawing) | 0 | -0.4053 | R1 | E1 | No | 0 | 333\|TL4400-08\|TL4400-06\|None |
| 44 | 333 | TL4400-08 | TL4400-06 | TL4400-06 | R4 only | 2.2386 | -0.4888 | R4 | E1 | No | 0 | 333\|TL4400-08\|TL4400-06\|TL4400-06 |
| 45 | 333 | TL4400-08 | TL4400-06 | TL4400-08 | R4 only | 2.3636 | -0.2117 | R1 | E1 | No | 0 | 333\|TL4400-08\|TL4400-06\|TL4400-08 |
| 46 | 333 | TL4400-08 | TL4400-06 | TL4400-10 | R4 only | 2.5586 | -0.2077 | R1 | E1 | No | 0 | 333\|TL4400-08\|TL4400-06\|TL4400-10 |
| 47 | 333 | TL4400-08 | TL4400-06 | TL4400-12 | R4 only | 2.8914 | -0.2026 | R1 | E1 | No | 0 | 333\|TL4400-08\|TL4400-06\|TL4400-12 |
| 48 | 333 | TL4400-08 | TL4400-06 | TL4400-14 | R4 only | 2.9935 | -0.2004 | R1 | E1 | No | 0 | 333\|TL4400-08\|TL4400-06\|TL4400-14 |
| 49 | 333 | TL4400-08 | TL4400-06 | TL4400-16 | R4 only | 3.5839 | -0.1955 | R1 | E1 | No | 0 | 333\|TL4400-08\|TL4400-06\|TL4400-16 |
| 50 | 333 | TL4400-08 | TL4400-08 | None | Rods only | 0.1154 | -0.4053 | R1 | E1 | No | 0 | 333\|TL4400-08\|TL4400-08\|None |
| 51 | 333 | TL4400-08 | TL4400-08 | TL4400-06 | Rods and R4 | 2.354 | -0.4888 | R4 | E1 | No | 0 | 333\|TL4400-08\|TL4400-08\|TL4400-06 |
| 52 | 333 | TL4400-08 | TL4400-08 | TL4400-08 | Rods and R4 | 2.479 | -0.2117 | R1 | E1 | No | 0 | 333\|TL4400-08\|TL4400-08\|TL4400-08 |
| 53 | 333 | TL4400-08 | TL4400-08 | TL4400-10 | Rods and R4 | 2.674 | -0.2077 | R1 | E1 | No | 0 | 333\|TL4400-08\|TL4400-08\|TL4400-10 |
| 54 | 333 | TL4400-08 | TL4400-08 | TL4400-12 | Rods and R4 | 3.0068 | -0.2027 | R1 | E1 | No | 0 | 333\|TL4400-08\|TL4400-08\|TL4400-12 |
| 55 | 333 | TL4400-08 | TL4400-08 | TL4400-14 | Rods and R4 | 3.1089 | -0.2005 | R1 | E1 | No | 0 | 333\|TL4400-08\|TL4400-08\|TL4400-14 |
| 56 | 333 | TL4400-08 | TL4400-08 | TL4400-16 | Rods and R4 | 3.6993 | -0.1956 | R1 | E1 | No | 0 | 333\|TL4400-08\|TL4400-08\|TL4400-16 |
| 57 | 333 | TL4400-08 | TL4400-10 | None | Rods only | 0.3008 | -0.4053 | R1 | E1 | No | 0 | 333\|TL4400-08\|TL4400-10\|None |

… (951 more rows in the original file)

**Sheet: Data**

| Reference data: ICD hardpoints and tie rod sizes |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Transcribed from WB330-ICD-2530 Issue 7 (Tables 4-3 and 4-5) and Tarrant TL4400 Rev 11. Change only when those documents are reissued. |   |   |   |   |   |   |   |   |   |   |
| ICD Table 4-3. Floor hardpoints. Allowables ultimate, 1.15 fitting factor included |   |   |   |   |   |   |   |   |   |   |
| Hardpoint | Track | STA | Kx, lb/in | Ky, lb/in | Kz, lb/in | Tension, lb | Compression, lb | Shear, lb | Track | RBL |
| A-303 | A | 303 | 21000 | 16500 | 46000 | 2350 | 4450 | 3750 | A | 39 |
| A-305 | A | 305 | 20000 | 15500 | 36000 | 2250 | 4300 | 3600 | B | 58 |
| A-307 | A | 307 | 19000 | 15000 | 30000 | 2200 | 4200 | 3500 | C | 77 |
| A-331 | A | 331 | 19000 | 15000 | 23000 | 2150 | 4100 | 3450 |   |   |
| A-333 | A | 333 | 19500 | 15000 | 26000 | 2200 | 4200 | 3500 |   |   |
| A-335 | A | 335 | 20000 | 15500 | 33000 | 2300 | 4350 | 3700 |   |   |
| A-337 | A | 337 | 21000 | 16500 | 43000 | 2400 | 4550 | 3850 |   |   |
| A-339 | A | 339 | 22000 | 17000 | 56000 | 2500 | 4750 | 4000 |   |   |
| B-303 | B | 303 | 20000 | 15500 | 40500 | 2200 | 4200 | 3550 |   |   |
| B-305 | B | 305 | 19000 | 15000 | 31500 | 2100 | 4000 | 3400 |   |   |
| B-307 | B | 307 | 18000 | 14000 | 26500 | 2050 | 3950 | 3300 |   |   |
| B-331 | B | 331 | 18000 | 14000 | 20000 | 2000 | 3850 | 3250 |   |   |
| B-333 | B | 333 | 18500 | 14500 | 23000 | 2050 | 3950 | 3300 |   |   |
| B-335 | B | 335 | 19000 | 15000 | 29000 | 2150 | 4100 | 3450 |   |   |
| B-337 | B | 337 | 20000 | 15500 | 38000 | 2250 | 4300 | 3600 |   |   |
| B-339 | B | 339 | 21000 | 16500 | 49500 | 2350 | 4450 | 3750 |   |   |
| C-303 | C | 303 | 23000 | 18000 | 54500 | 2550 | 4800 | 4050 |   |   |
| C-305 | C | 305 | 22000 | 17000 | 42500 | 2450 | 4600 | 3900 |   |   |
| C-307 | C | 307 | 21000 | 16500 | 35500 | 2400 | 4500 | 3800 |   |   |
| C-331 | C | 331 | 21000 | 16500 | 27000 | 2300 | 4400 | 3700 |   |   |
| C-333 | C | 333 | 21500 | 16500 | 30500 | 2400 | 4500 | 3800 |   |   |
| C-335 | C | 335 | 22000 | 17000 | 39000 | 2500 | 4700 | 3950 |   |   |
| C-337 | C | 337 | 23000 | 18000 | 50500 | 2600 | 4900 | 4150 |   |   |
| C-339 | C | 339 | 24000 | 19000 | 66000 | 2700 | 5150 | 4300 |   |   |
| Fittings F1 and F4 are on track A, F2 and F5 on B, F3 and F6 on C. |   |   |   |   |   |   |   |   |   |   |
| ICD Table 4-5. Overhead hardpoints (pin centres). Allowable ultimate, tension and compression, 1.15 included |   |   |   |   |   |   |   |   |   |   |
| Hardpoint | STA | RBL | WL | K, lb/in | Allowable, lb | Nominal axis |   |   |   |   |
| UH-1 | 286 | 42 | 287.5 | 9500 | 2470 | Fore-aft |   |   |   |   |
| UH-2 | 286 | 60 | 287.5 | 8500 | 2350 | Fore-aft |   |   |   |   |
| UH-3 | 286 | 75 | 286 | 9800 | 2470 | Fore-aft |   |   |   |   |
| UH-4 | 314 | 97.5 | 284 | 14000 | 2100 | Lateral |   |   |   |   |
| UH-5 | 334 | 97.5 | 284 | 14000 | 2100 | Lateral |   |   |   |   |
| Tube material (TL4400 data sheet) |   |   |   |   |   |   |   |   |   |   |
| E, psi | 10500000 |   |   |   |   |   |   |   |   |   |
| Fcy, psi | 42000 | Johnson intercept, DRD 5.3 |   |   |   |   |   |   |   |   |
| L/rho at Euler-Johnson change | 70.2481 | pi x sqrt(2E/Fcy) |   |   |   |   |   |   |   |   |
| TL4400 sizes. Rating ultimate, 1.15 included, column buckling not covered |   |   |   |   |   |   |   |   |   |   |
| Dash no. | OD, in | Wall, in | Rating, lb | Ends, lb | Tube, lb/in | Min length, in | Max length, in |   |   |   |
| TL4400-06 | 0.625 | 0.058 | 2900 | 0.34 | 0.0104 | 9 | 30 |   |   |   |
| TL4400-08 | 0.75 | 0.058 | 3700 | 0.41 | 0.0127 | 9 | 30 |   |   |   |
| TL4400-10 | 0.875 | 0.058 | 4600 | 0.55 | 0.015 | 9 | 30 |   |   |   |
| TL4400-12 | 1 | 0.065 | 6000 | 0.78 | 0.0193 | 9 | 30 |   |   |   |
| TL4400-14 | 1.125 | 0.065 | 6000 | 0.82 | 0.0219 | 9 | 30 |   |   |   |
| TL4400-16 | 1.25 | 0.083 | 8200 | 1.2 | 0.0307 | 9 | 30 |   |   |   |
| None | 0 | 0 | 0 | 0 | 0 | 0 | 0 |   |   |   |

**Sheet: Applied loads**

| Applied loads from item weights |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CGs are moved from galley to aircraft axes (origin from Inputs). Moments are about the galley origin. Positive forces act aft, right and up. |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Items in aircraft axes |   |   |   |   |   |   |   |   |   |   |   |   |
| Item | Description | Weight, lb | STA | RBL | WL | Weight acting when nz &lt; 0, lb | W.x, in-lb | W.y, in-lb | W.z, in-lb | Wd.x, in-lb | Wd.y, in-lb |   |
| 1 | Galley structure, bonded panel assy | 206.4 | 321.6 | 57.8 | 239.5 | 206.4 | 3632.64 | 4499.52 | 8152.8 | 3632.64 | 4499.52 |   |
| 2 | Base rail and lower close-out | 19.8 | 322 | 58 | 202.1 | 19.8 | 356.4 | 435.6 | 41.58 | 356.4 | 435.6 |   |
| 3 | Upper fitting support structure | 11.2 | 314.5 | 60 | 278.6 | 11.2 | 117.6 | 268.8 | 880.32 | 117.6 | 268.8 |   |
| 4 | Worktop, splash panel, latches | 27.5 | 326.4 | 58 | 242.8 | 27.5 | 616 | 605 | 1177 | 616 | 605 |   |
| 5 | Electrical panel and harness | 24.6 | 312.2 | 75.2 | 270.4 | 24.6 | 201.72 | 964.32 | 1731.84 | 201.72 | 964.32 |   |
| 6 | Water and waste plumbing, filter | 18.9 | 309.6 | 72.8 | 238 | 18.9 | 105.84 | 695.52 | 718.2 | 105.84 | 695.52 |   |
| 7 | Trolley, full size, bay 101 | 220 | 323.2 | 42.6 | 220.4 | 0 | 4224 | 1452 | 4488 | 0 | 0 |   |
| 8 | Trolley, full size, bay 102 | 220 | 323.2 | 54.7 | 220.4 | 0 | 4224 | 4114 | 4488 | 0 | 0 |   |
| 9 | Trolley, full size, bay 103 | 220 | 323.2 | 66.8 | 220.4 | 0 | 4224 | 6776 | 4488 | 0 | 0 |   |
| 10 | Waste bin, bay 104 | 31.5 | 324.5 | 76.2 | 221.5 | 31.5 | 645.75 | 1266.3 | 677.25 | 645.75 | 1266.3 |   |
| 11 | Steam oven, bay 201 | 77.2 | 322.8 | 46.4 | 253.6 | 77.2 | 1451.36 | 802.88 | 4137.92 | 1451.36 | 802.88 |   |
| 12 | Steam oven, bay 202 | 77.2 | 322.8 | 59.2 | 253.6 | 77.2 | 1451.36 | 1791.04 | 4137.92 | 1451.36 | 1791.04 |   |
| 13 | Beverage maker, bay 203 | 25.1 | 324.1 | 68.4 | 251.8 | 25.1 | 504.51 | 813.24 | 1300.18 | 504.51 | 813.24 |   |
| 14 | Beverage maker, bay 204 | 25.1 | 324.1 | 75.6 | 251.8 | 25.1 | 504.51 | 993.96 | 1300.18 | 504.51 | 993.96 |   |
| 15 | Standard container, bay 301 | 32 | 321.5 | 42.4 | 270.9 | 32 | 560 | 204.8 | 2268.8 | 560 | 204.8 |   |
| 16 | Standard container, bay 302 | 32 | 321.5 | 53.9 | 270.9 | 32 | 560 | 572.8 | 2268.8 | 560 | 572.8 |   |
| 17 | Standard container, bay 303 | 32 | 321.5 | 65.4 | 270.9 | 32 | 560 | 940.8 | 2268.8 | 560 | 940.8 |   |
| 18 | Misc stowage, bay 304 | 18 | 322.4 | 75.4 | 264.5 | 18 | 331.2 | 709.2 | 1161 | 331.2 | 709.2 |   |
| 19 | (spare) | 0 | 304 | 36 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 20 | (spare) | 0 | 304 | 36 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 21 | (spare) | 0 | 304 | 36 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 22 | (spare) | 0 | 304 | 36 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 23 | (spare) | 0 | 304 | 36 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |   |
| 24 | (spare) | 0 | 304 | 36 | 200 | 0 | 0 | 0 | 0 | 0 | 0 |   |
|   | Total, and CG | 1318.5 | 322.408 | 57.1648 | 234.65 | 658.5 | 24270.9 | 27905.8 | 45686.6 | 11598.9 | 15563.8 |   |
| 2. Load on the galley at the galley origin, ultimate |   |   |   |   |   |   |   |   |   |   |   |   |
| Load | Unit | E1 | E2 | E3 | E4 | E5 | E6 | L1 | L2 | L3 | L4 | L5 |
| nx | g | -9 | 1.5 | 0 | 0 | 0 | 0 | -0.3 | 0.3 | 0 | 0 | -1.8 |
| ny | g | 0 | 0 | 0 | 0 | 3 | -3 | 0 | 0 | 1.65 | -1.65 | 0 |
| nz | g | 0 | 0 | 3 | -6 | 0 | 0 | -5.4 | 2.55 | -1.5 | -1.5 | -4.8 |
| Fx | lb | -11866.5 | 1977.75 | 0 | 0 | 0 | 0 | -395.55 | 395.55 | 0 | 0 | -2373.3 |
| Fy | lb | 0 | 0 | 0 | 0 | 3955.5 | -3955.5 | 0 | 0 | 2175.53 | -2175.53 | 0 |
| Fz | lb | 0 | 0 | 3955.5 | -3951 | 0 | 0 | -3555.9 | 3362.18 | -987.75 | -987.75 | -3160.8 |
| Mx | in-lb | 0 | 0 | 83717.3 | -93382.7 | -137060 | 137060 | -84044.4 | 71159.7 | -98728.5 | 52037.2 | -74706.1 |
| My | in-lb | -411179 | 68529.9 | -72812.7 | 69593.3 | 0 | 0 | 48928 | -48184.8 | 17398.3 | 17398.3 | -26561.2 |
| Mz | in-lb | 251152 | -41858.7 | 0 | 0 | 72812.7 | -72812.7 | 8371.73 | -8371.73 | 40047 | -40047 | 50230.4 |
| Wd is the weight that loads the galley downward. Trolley weight is left out when nz is negative (DRD 3.4) and kept in every other direction. |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Sweep**

| Sweep: the same stiffness solution for every configuration section 6 allows |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 rail stations x 6 sizes for R1/R2 x 6 sizes for R3 x 7 choices for R4 = 1,008. Blocks start at row 60. Results are listed on All configurations. Calculation only; nothing to type. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1. Floor fittings for each rail station |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Rail STA | Fitting | Hardpoint | x, in | y, in | z, in | Kx | Ky | Kz | Tension | Compr. | Shear |   | Floor stiffness matrix at the galley origin |   |   |
| 333 | F1 | A-307 | 3 | 3 | 0 | 19000 | 15000 | 30000 | 2200 | 4200 | 3500 |   | 58000 | 0 | 0 |
| 333 | F2 | B-307 | 3 | 22 | 0 | 18000 | 14000 | 26500 | 2050 | 3950 | 3300 |   | 0 | 91500 | 0 |
| 333 | F3 | C-307 | 3 | 41 | 0 | 21000 | 16500 | 35500 | 2400 | 4500 | 3800 |   | 0 | 0 | 171500 |
| 333 | F4 | A-333 | 29 | 3 | 0 | 0 | 15000 | 26000 | 2200 | 4200 | 3500 |   | 0 | 0 | 3963000 |
| 333 | F5 | B-333 | 29 | 22 | 0 | 0 | 14500 | 23000 | 2050 | 3950 | 3300 |   | 0 | 0 | -2581500 |
| 333 | F6 | C-333 | 29 | 41 | 0 | 0 | 16500 | 30500 | 2400 | 4500 | 3800 |   | -1314000 | 1470500 | 0 |
| 335 | F1 | A-307 | 3 | 3 | 0 | 19000 | 15000 | 30000 | 2200 | 4200 | 3500 |   | 58000 | 0 | 0 |
| 335 | F2 | B-307 | 3 | 22 | 0 | 18000 | 14000 | 26500 | 2050 | 3950 | 3300 |   | 0 | 93000 | 0 |
| 335 | F3 | C-307 | 3 | 41 | 0 | 21000 | 16500 | 35500 | 2400 | 4500 | 3800 |   | 0 | 0 | 193000 |
| 335 | F4 | A-335 | 31 | 3 | 0 | 0 | 15500 | 33000 | 2300 | 4350 | 3700 |   | 0 | 0 | 4464500 |
| 335 | F5 | B-335 | 31 | 22 | 0 | 0 | 15000 | 29000 | 2150 | 4100 | 3450 |   | 0 | 0 | -3407000 |
| 335 | F6 | C-335 | 31 | 41 | 0 | 0 | 17000 | 39000 | 2500 | 4700 | 3950 |   | -1314000 | 1609000 | 0 |
| 337 | F1 | A-307 | 3 | 3 | 0 | 19000 | 15000 | 30000 | 2200 | 4200 | 3500 |   | 58000 | 0 | 0 |
| 337 | F2 | B-307 | 3 | 22 | 0 | 18000 | 14000 | 26500 | 2050 | 3950 | 3300 |   | 0 | 95500 | 0 |
| 337 | F3 | C-307 | 3 | 41 | 0 | 21000 | 16500 | 35500 | 2400 | 4500 | 3800 |   | 0 | 0 | 223500 |
| 337 | F4 | A-337 | 33 | 3 | 0 | 0 | 16500 | 43000 | 2400 | 4550 | 3850 |   | 0 | 0 | 5164000 |
| 337 | F5 | B-337 | 33 | 22 | 0 | 0 | 15500 | 38000 | 2250 | 4300 | 3600 |   | 0 | 0 | -4615500 |
| 337 | F6 | C-337 | 33 | 41 | 0 | 0 | 18000 | 50500 | 2600 | 4900 | 4150 |   | -1314000 | 1786500 | 0 |
| 339 | F1 | A-307 | 3 | 3 | 0 | 19000 | 15000 | 30000 | 2200 | 4200 | 3500 |   | 58000 | 0 | 0 |
| 339 | F2 | B-307 | 3 | 22 | 0 | 18000 | 14000 | 26500 | 2050 | 3950 | 3300 |   | 0 | 98000 | 0 |
| 339 | F3 | C-307 | 3 | 41 | 0 | 21000 | 16500 | 35500 | 2400 | 4500 | 3800 |   | 0 | 0 | 263500 |
| 339 | F4 | A-339 | 35 | 3 | 0 | 0 | 17000 | 56000 | 2500 | 4750 | 4000 |   | 0 | 0 | 6091500 |
| 339 | F5 | B-339 | 35 | 22 | 0 | 0 | 16500 | 49500 | 2350 | 4450 | 3750 |   | 0 | 0 | -6278500 |
| 339 | F6 | C-339 | 35 | 41 | 0 | 0 | 19000 | 66000 | 2700 | 5150 | 4300 |   | -1314000 | 1974000 | 0 |
| 2. Tie rods, every position and size |   |   |   |   |   |   |   |   |   |   |   |   | Rod action line b = (d, r x d), one row per rod |   |   |
| Rod | Size | L, in | A, sq in | I, in^4 | L/rho | Fc, psi | k in series | Tension | Compr. | Weight, lb |   |   | dx | dy | dz |
| R1 | TL4400-06 | 23.9061 | 0.1033 | 0.0042 | 118.634 | 7363.25 | 7855.43 | 2470 | 760.73 | 0.5886 |   | R1 | 0.9621 | -0.0209 | -0.2719 |
| R1 | TL4400-08 | 23.9061 | 0.1261 | 0.0076 | 97.3704 | 10930.4 | 8109 | 2470 | 1378.22 | 0.7136 |   | R2 | 0.9772 | 0 | -0.2124 |
| R1 | TL4400-10 | 23.9061 | 0.1489 | 0.0125 | 82.5542 | 15205.8 | 8294.83 | 2470 | 2263.65 | 0.9086 |   | R3 | 0 | -0.9884 | -0.1521 |
| R1 | TL4400-12 | 23.9061 | 0.1909 | 0.021 | 72.1431 | 19911.3 | 8533.31 | 2470 | 2470 | 1.2414 |   | R4 | 0.9621 | -0.0209 | -0.2719 |
| R1 | TL4400-14 | 23.9061 | 0.2165 | 0.0305 | 63.6696 | 24749 | 8636.95 | 2470 | 2470 | 1.3435 |   |   |   |   |   |
| R1 | TL4400-16 | 23.9061 | 0.3043 | 0.0521 | 57.7945 | 27785.8 | 8869.56 | 2470 | 2470 | 1.9339 |   |   | R1: b bT |   |   |
| R2 | TL4400-06 | 23.5372 | 0.1033 | 0.0042 | 116.804 | 7595.85 | 8081.59 | 2470 | 784.76 | 0.5848 |   |   | 0.9256 | -0.0201 | -0.2616 |
| R2 | TL4400-08 | 23.5372 | 0.1261 | 0.0076 | 95.868 | 11275.7 | 8345.94 | 2470 | 1421.76 | 0.7089 |   |   | -0.0201 | 0.0004 | 0.0057 |
| R2 | TL4400-10 | 23.5372 | 0.1489 | 0.0125 | 81.2805 | 15686.2 | 8539.8 | 2470 | 2335.16 | 0.9031 |   |   | -0.2616 | 0.0057 | 0.0739 |
| R2 | TL4400-12 | 23.5372 | 0.1909 | 0.021 | 71.0299 | 20540.3 | 8788.78 | 2470 | 2470 | 1.2343 |   |   | 0.1912 | -0.0042 | -0.054 |
| R2 | TL4400-14 | 23.5372 | 0.2165 | 0.0305 | 62.6872 | 25277.3 | 8897.04 | 2470 | 2470 | 1.3355 |   |   | 76.2843 | -1.6584 | -21.5586 |
| R2 | TL4400-16 | 23.5372 | 0.3043 | 0.0521 | 56.9028 | 28221 | 9140.15 | 2470 | 2470 | 1.9226 |   |   | -5.1916 | 0.1129 | 1.4672 |
| R3 | TL4400-06 | 19.7294 | 0.1033 | 0.0042 | 97.9075 | 10810.8 | 11158.8 | 2100 | 1116.91 | 0.5452 |   |   |   |   |   |
| R3 | TL4400-08 | 19.7294 | 0.1261 | 0.0076 | 80.3587 | 16048.1 | 11583.4 | 2100 | 2023.52 | 0.6606 |   |   |   |   |   |
| R3 | TL4400-10 | 19.7294 | 0.1489 | 0.0125 | 68.1311 | 22246.6 | 11897.6 | 2100 | 2100 | 0.8459 |   |   |   |   |   |
| R3 | TL4400-12 | 19.7294 | 0.1909 | 0.021 | 59.5389 | 26914.8 | 12304.7 | 2100 | 2100 | 1.1608 |   |   |   |   |   |
| R3 | TL4400-14 | 19.7294 | 0.2165 | 0.0305 | 52.5459 | 30250.3 | 12482.9 | 2100 | 2100 | 1.2521 |   |   |   |   |   |
| R3 | TL4400-16 | 19.7294 | 0.3043 | 0.0521 | 47.6972 | 32318.7 | 12886 | 2100 | 2100 | 1.8057 |   |   |   |   |   |
| R4 | TL4400-06 | 23.9061 | 0.1033 | 0.0042 | 118.634 | 7363.25 | 7159 | 2350 | 760.73 | 0.5886 |   |   |   |   |   |
| R4 | TL4400-08 | 23.9061 | 0.1261 | 0.0076 | 97.3704 | 10930.4 | 7369 | 2350 | 1378.22 | 0.7136 |   |   |   |   |   |
| R4 | TL4400-10 | 23.9061 | 0.1489 | 0.0125 | 82.5542 | 15205.8 | 7522.13 | 2350 | 2263.65 | 0.9086 |   |   |   |   |   |
| R4 | TL4400-12 | 23.9061 | 0.1909 | 0.021 | 72.1431 | 19911.3 | 7717.74 | 2350 | 2350 | 1.2414 |   |   |   |   |   |
| R4 | TL4400-14 | 23.9061 | 0.2165 | 0.0305 | 63.6696 | 24749 | 7802.41 | 2350 | 2350 | 1.3435 |   |   |   |   |   |
| R4 | TL4400-16 | 23.9061 | 0.3043 | 0.0521 | 57.7945 | 27785.8 | 7991.75 | 2350 | 2350 | 1.9339 |   |   |   |   |   |
| 3. Blocks, one per configuration. Use ratio = 1/(MS + 1); the highest one sets the lowest margin. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|   |   |   |   |   |   |   |   |   |   |   |   | Galley movement q |   |   |   |
| No. | Aft STA | Item | Rod k | Tension | Compr. | K = floor + sum of k b bT |   |   |   |   |   | E1 | E2 | E3 | E4 |
| 1 | 333 | F1 |   |   |   | 72988.2 | -158.071 | -3732.51 | -63924.2 | 1,232,702.92 | -1,655,741.18 | -0.1401 | 0.0234 | 0.0029 | -0.002 |
|   |   | F2 |   |   |   | -158.071 | 102404 | 1721.71 | -812558 | -29797.5 | 1,580,394.10 | 0.0086 | -0.0014 | -0.0011 | 0 |
|   |   | F3 |   |   |   | -3732.51 | 1721.71 | 172703 | 3,851,794.72 | -2,891,140.25 | 93721.7 | -0.0407 | 0.0068 | 0.0227 | -0.0211 |

… (12,087 more rows and more columns in the original file)

**Sheet: Checks**

| Checks |   |   |   |   |
|---|---|---|---|---|
| Section 1 tests that the model is sound. Section 2 tests the answer. Section 3 compares the issued answer with a solution run outside this workbook. |   |   |   |   |
| 1. Model |   |   |   |   |
| Check | Value | Limit | Result |   |
| Interface loads balance applied loads, drawing configuration (largest difference, lb or in-lb) | 0 | 0.01 | OK |   |
| Interface loads balance applied loads, selected configuration (largest difference, lb or in-lb) | 0 | 0.01 | OK |   |
| Sheet Drawing against sheet Sweep, lowest margin (difference) | 0 | 0 | OK |   |
| Sheet Selected against sheet Sweep, lowest margin (difference) | 0 | 0 | OK |   |
| Sheet Selected against sheet Sweep, added weight (difference, lb) | 0 | 0 | OK |   |
| Items with weight but no type, or a type not in the list | 0 | 0 | OK |   |
| Items with weight but a blank CG coordinate | 0 | 0 | OK |   |
| Cells in Weights D to I that hold text or errors instead of a number | 0 | 0 | OK |   |
| Items whose total is not empty weight plus contents | 0 | 0 | OK |   |
| Rods outside the data sheet length range | 0 | 0 | OK |   |
| Largest rod angle off the nominal hardpoint axis, deg (ICD 4.3.1) | 15.825 | 20 | OK |   |
| Largest fore-aft slip in the aft slots, drawing, in | 0.1379 | 0.25 | OK |   |
| Largest fore-aft slip in the aft slots, selected, in | 0.1401 | 0.25 | OK |   |
| All model checks |   |   | OK |   |
| 2. Answer |   |   |   |   |
| Check | Value | Limit | Result |   |
| Lowest margin of the selected configuration | 0.1235 | 0.1 | OK |   |
| Added weight of the selected configuration against the lightest that meets the requirement, lb | 1.6085 | 1.6085 | OK |   |
| 3. Issued answer against an independent solution |   |   |   |   |
| The reference values were computed outside Excel with separately written code (numpy, support forces found by least strain energy). They hold only for the issued inputs. |   |   |   |   |
| Input totals, to detect a change | Now | As issued | Same |   |
| Total weight, lb | 1318.5 | 1318.5 | Yes |   |
| CG x, in | 18.408 | 18.408 | Yes |   |
| CG y, in | 21.1648 | 21.1648 | Yes |   |
| CG z, in | 34.6504 | 34.6504 | Yes |   |
| Trolley weight, lb | 660 | 660 | Yes |   |
| Load factors, weighted sum | 4292.84 | 4292.84 | Yes |   |
| Data tables, sum | 12,674,527.22 | 12,674,527.22 | Yes |   |
| Geometry and fixed values, sum | 4200.86 | 4200.86 | Yes |   |
| Drawing configuration | 333\|TL4400-08\|TL4400-06\|None | 333\|TL4400-08\|TL4400-06\|None | Yes |   |
| Selected configuration | 337\|TL4400-12\|TL4400-08\|None | 337\|TL4400-12\|TL4400-08\|None | Yes |   |
| Lowest margin | Drawing, this workbook | Drawing, reference | Selected, this workbook | Selected, reference |
| F1 | 0.273 | 0.273 | 0.245 | 0.245 |
| F2 | 0.3711 | 0.3711 | 0.3244 | 0.3244 |
| F3 | 0.442 | 0.442 | 0.3693 | 0.3693 |
| F4 | 2.4122 | 2.4122 | 1.9465 | 1.9465 |
| F5 | 2.7299 | 2.7299 | 2.5994 | 2.5994 |
| F6 | 2.2837 | 2.2837 | 1.8142 | 1.8142 |
| R1 | -0.4053 | -0.4053 | 0.1235 | 0.1235 |
| R2 | -0.3809 | -0.3809 | 0.1271 | 0.1271 |
| R3 | -0.0618 | -0.0618 | 0.816 | 0.816 |
| Result | Agree |   |   |   |

**Sheet: Notes**

- How to use this workbook, method and assumptions
- How to use
- New weights or CGs: type them in the yellow cells on sheet Weights, or paste the new statement over A9:K26. Every sheet follows, with no macro or button.
- Then read sheet Summary. It shows the new margins, whether the selected configuration still meets the requirement, and whether it is still the lightest that does.
- If another configuration has become the lightest, the workbook names it but does not switch to it. To adopt it, change the yellow cells in column C of Inputs, section 1.
- Load factors are on Inputs, section 2. ICD and tie rod data are on Data.
- If the file opens in Protected View, click Enable Editing first. Nothing recalculates until then.
- Method (DRD sections 3 to 5)
- The galley is a rigid body with six degrees of freedom on 15 floor springs and the fitted rods. Loads are shared by solving K q = F, then P = k x displacement along each support.
- Forward fittings carry X, Y and Z. Aft fittings carry Y and Z; their slots take no fore-aft load. No moments at any fitting.
- Rod stiffness is EA/L over the pin-to-pin length in series with the overhead hardpoint. Rod strength is the lowest of hardpoint, rating and, in compression, Euler or Johnson column strength.
- Loads are ultimate, each case on its own, with no added 1 g, no 1.33 factor and no second 1.15 fitting factor.
- Trolley weight is left out of the vertical load when nz is negative, including L3, L4 and L5. Trolley fore-aft and side load stays on the galley in those cases.
- Signs
- Loads are by the galley on the aircraft: Px + aft, Py + right, Pz + up. A positive Pz pulls up on the track (tension). Rod axial load is positive in tension.
- Assumptions
- The weight statement has no line for the tie rods, and the DRD freezes the item weights, so rod weight and the added weight are not in the applied loads. Adding the 1.61 lb of the issued selection, plus 2 lb for existing rods, at the top of the galley lowers its margin by 0.006 (from +0.124 to +0.118), so the choice stands.
- Added weight is counted against the Rev D rods, per DRD section 6. A smaller rod counts as a weight saving.
- Rail stations 333, 335, 337 and 339 only. The ICD does not approve positions between hardpoints for galleys.
- The load cone in ICD 4.3.1 is measured from the pure fore-aft or lateral axis. The steepest rod, R1, is 15.8 degrees off, inside the 20 degree limit.
- The bin in bay 104 is treated as galley equipment, as typed in the weight statement, so its downward load goes to the fittings.
- Strength of the galley panels, inserts and fitting bodies is outside this work (VCS-DRD-2218). The aft rail itself has not been checked at the new station.
- Sources
- VCS-DRD-2217 Rev C, 8 January 2026. VCS-G1-0100 Rev D, 7 January 2026. VCS-WS-2217 Rev D, 7 January 2026. WB330-ICD-2530 Issue 7 (extract). Tarrant TL4400 data sheet Rev 11, March 2025.
- Sheets
- Yellow tabs (Inputs, Weights): type here. The yellow comparison table on Alternatives is for what-ifs and changes nothing else. Green tabs: results and checks. Grey tabs: reference data, calculation and notes.
