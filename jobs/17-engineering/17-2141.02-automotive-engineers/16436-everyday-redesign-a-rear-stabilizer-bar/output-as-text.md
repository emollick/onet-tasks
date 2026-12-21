# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## SB-4417-2\_calc.xlsx

[Open the file](output/SB-4417-2_calc.xlsx) · Excel workbook, 81 KB

**Sheet: -1 vs test**

| 1. SB-4417-1 against LVCW test |   |   |   |   |
|---|---|---|---|---|
| 1.250 bar, 11.00 arm. Does the DS-07 method reproduce the vehicle test and the released drawing? |   |   |   |   |
| Against measured |   |   |   |   |
| Item | Calculated | Measured | Difference | Comment |
| Bar roll stiffness, lb-in/deg | 10507.2 | 10350 | 0.0152 | Measured = rear with bar less rear with links disconnected |
| Rear roll stiffness, lb-in/deg | 34507.2 | 34350 | 0.0046 | Measured springs + calculated bar |
| Roll gradient, deg/g | 6.3011 | 6.3 | 0.0002 | 200 ft circle. Test figure is given to one decimal. |
| Roll gradient from measured stiffness only, deg/g | 6.3188 | 6.3 | 0.003 | Checks the weights, CG and roll center model without the bar formula |
| Against the SB-4417-1 Rev C drawing notes |   |   |   |   |
| Item | Calculated | On drawing | Status | Comment |
| Free bar rate, lb/in | 1070 | 1070 | OK | Rounded as on the drawing |
| Proof load, lb | 1930 | 1930 | OK | Rounded as on the drawing |
| Cut length, in | 53.88 | 53.88 | OK | Rounded as on the drawing |
| Finished weight, lb | 18.7 | 18.7 | OK | Rounded as on the drawing |
| Bend angle, deg | 82.2 | 82.2 | OK | Rounded as on the drawing |
| Against the new limits, nominal bar |   |   |   |   |
| Item | SB-4417-1 | Limit | Status | Comment |
| Roll gradient, deg/g | 6.3011 | 5 | FAIL | Why the -1 has to change |
| Rear share of roll stiffness | 0.5565 | 0.66 | PASS | Room to add rear stiffness, but only up to 66% |
| Geometry (DS-07 section 1) and dies |   |   |   |   |
| Bar diameter, d | 1.25 | in | SB-4417-1 Rev C |   |
| Arm length square to center section, l2 | 11 | in | SB-4417-1 Rev C |   |
| True arm length, l1 | 11.1018 | in | sqrt(l2^2 + a^2) |   |
| Bend centerline radius, R | 2 | in | Bend die |   |
| Bend angle | 82.2348 | deg | atan(l2 / a) |   |
| Vertex to tangent point, T | 1.7458 | in | R tan(bend angle / 2) |   |
| Bar rate and roll stiffness (DS-07 sections 2, 3, 5) |   |   |   |   |
| Section inertia, I | 0.1198 | in^4 | pi d^4 / 64 |   |
| Geometry term | 9738.92 | in^3 | l1^3 - a^3 + (L/2)(a + b)^2 + 4 l2^2 (b + c) |   |
| Free bar rate per end, k | 1070.58 | lb/in | 3 E I / geometry term |   |
| Installed rate per end, ki | 982.89 | lb/in | k kc / (k + kc) |   |
| Bar roll stiffness | 10507.2 | lb-in/deg | ki L^2 / 2, times pi/180 |   |
| Vehicle roll |   |   |   |   |
| Sprung weight | 12020 | lb | Axle totals less unsprung |   |
| Roll axis height under the sprung CG | 20.7155 | in | Roll centers weighted by front and rear sprung weight |   |
| Sprung CG above roll axis, h | 29.2845 | in | CG height less roll axis height |   |
| Roll moment per g | 352000 | lb-in/g | Ws h |   |
| Rear roll stiffness | 34507.2 | lb-in/deg | Measured springs + calculated bar |   |
| Total roll stiffness | 62007.2 | lb-in/deg | Measured front + rear |   |
| Roll gradient, body to axle | 6.3011 | deg/g | Ws h / (K - Ws h pi/180). The second term is the CG moving outboard. |   |
| Rear share of roll stiffness | 0.5565 |   | Rear / total |   |
| Stress at full roll (DS-07 section 4, judged at nominal rate) |   |   |   |   |
| Eye deflection | 1.9629 | in | (L/2) tan(full roll angle) |   |
| End load, P | 1929.35 | lb | ki x eye deflection |   |
| Section modulus, Z | 0.1917 | in^3 | pi d^3 / 32. Torsion modulus is 2 Z. |   |
| Section A, arm at vertex, von Mises | 111706 | psi | P l1 / Z |   |
| Section B, center section at bushing, bending | 60371.6 | psi | P (a + b) / Z |   |
| Section B, shear | 55340.7 | psi | P l2 / (2 Z) |   |
| Section B, von Mises | 113281 | psi | sqrt(bending^2 + 3 shear^2) |   |
| Bushing reaction, each side | 2935.97 | lb | P L / (2c). For the crossmember and bracket bolts. |   |
| Cut length and weight (DS-07 section 7) |   |   |   |   |
| Bend arc, each | 2.8705 | in | R x bend angle |   |
| Centerline length, eye to eye | 52.9615 | in | Center straight + 2 arcs + 2 arm straights |   |
| Cut length | 53.8815 | in | Plus blank allowance for the eye die, each end |   |
| Finished weight | 18.7127 | lb | Bar area x cut length x .283 |   |

**Sheet: -2 design**

| 2. SB-4417-2 against LVCW limits and DS-07 |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Change the two yellow cells. Every sheet recalculates. Pick a diameter from the list; a size without dies has no eye or bend radius. |   |   |   |   |   |   |
| Design |   |   |   |   |   |   |
| Bar diameter, in | 1.75 | Submitted design: 1.750 x 12.50 |   |   |   |   |
| Arm length, bushing centerline to eye center, in | 12.5 | To the nearest 1/8 (DS-07 section 6) |   |   |   |   |
| Check | Case | Value | Limit | Margin | Status | Source |
| Roll gradient, deg/g | Bar at -5% | 4.9499 | 5 | 0.0101 | PASS | CR-0262. Limit held at the soft end of the rate band, DS-07 section 5. |
| Rear share of roll stiffness | Bar at +5% | 0.6536 | 0.66 | 0.0099 | PASS | CR-0262. Limit held at the stiff end of the rate band, DS-07 section 5. |
| Stress, section A, psi | Nominal | 117874 | 120000 | 0.018 | PASS | DS-07 section 4, shot peened |
| Stress, section B, psi | Nominal | 115882 | 120000 | 0.0355 | PASS | DS-07 section 4, shot peened |
| End load against link rating, lb | Nominal | 4926.27 | 6000 | 0.218 | PASS | DS-07 section 4, LK-58 |
| Straight, bushing center to bend tangent, in |   | 1.8385 | 1.375 | 0.3371 | PASS | DS-07 section 6, half bushing width + .25 |
| Link pin ahead of bushing centerline, minimum, in |   | 12.5 | 11 | 0.1364 | PASS | CR-0262 |
| Link pin ahead of bushing centerline, maximum, in |   | 12.5 | 13 | 0.04 | PASS | CR-0262 |
| Arm length on a 1/8 increment, in from nearest 1/8 |   | 0 | 0 |   | PASS | DS-07 section 6 |
| Bracket bolt centers, in |   | 4 | 4 |   | PASS | CR-0262, existing holes |
| Eye to leaf spring, in |   | 0.75 | 0.5 | 0.5 | PASS | CR-0262. Eye end is a full radius of half the eye width. |
| Eye tip to shock mount, in |   | 1 | 0.5 | 1 | PASS | CR-0262 |
| Bar to tailpipe, in |   | 0.875 | 0.75 | 0.1667 | PASS | CR-0262. Bar surface only; see collar line below. |
| Bar stock, 5160H net of allocations, lb |   | 3080 | 1143.57 | 1.6933 | PASS | Limit = weight of full 20 ft lengths to cut 28 bars |
| Bushing, bracket and collar sets |   | 88 | 28 | 2.1429 | PASS | One set per bar |
| Overall |   |   |   |   | ALL PASS |   |
| For information, not DS-07 checks |   |   |   |   |   |   |
| Nominal bar: roll gradient, deg/g |   | 4.8764 | What LVCW should see on the skid pad with a mid-band bar |   |   |   |
| Nominal bar: rear share |   | 0.6489 |   |   |   |   |
| Roll gradient, bar 5% low and also low by the -1 test ratio, deg/g |   | 4.9769 | Scales the bar by measured / calculated from the -1 sheet |   |   |   |
| Higher section stress with the bar at +5%, psi |   | 122487 | DS-07 judges stress at nominal rate. Shown because the nominal margin is small. |   |   |   |
| Bushing reaction at full roll, each side, lb |   | 7496.5 | SB-4417-1: 2,936 lb. LVCW should check the hanger crossmember and bolts. |   |   |   |
| Largest collar OD that keeps .75 to the tailpipe, in |   | 2 | Collar OD is not in the stock list. If the pipe passes over a collar, measure the collar. |   |   |   |
| Calculation | Bar at -5% | Nominal | Bar at +5% | Unit | Formula |   |
| Geometry (DS-07 section 1) and dies |   |   |   |   |   |   |
| Bar diameter, d | 1.75 | 1.75 | 1.75 | in | Design cell |   |
| Arm length square to center section, l2 | 12.5 | 12.5 | 12.5 | in | Design cell |   |
| True arm length, l1 | 12.5897 | 12.5897 | 12.5897 | in | sqrt(l2^2 + a^2) |   |
| Bend centerline radius, R | 3 | 3 | 3 | in | Bend die |   |
| Bend angle | 83.1572 | 83.1572 | 83.1572 | deg | atan(l2 / a) |   |
| Vertex to tangent point, T | 2.6615 | 2.6615 | 2.6615 | in | R tan(bend angle / 2) |   |
| Bar rate and roll stiffness (DS-07 sections 2, 3, 5) |   |   |   |   |   |   |
| Section inertia, I | 0.4604 | 0.4604 | 0.4604 | in^4 | pi d^4 / 64 |   |
| Geometry term | 12622.1 | 12622.1 | 12622.1 | in^3 | l1^3 - a^3 + (L/2)(a + b)^2 + 4 l2^2 (b + c) |   |
| Free bar rate per end, k | 3014.63 | 3173.29 | 3331.96 | lb/in | 3 E I / geometry term, times 0.95 / 1 / 1.05 |   |
| Installed rate per end, ki | 2409.35 | 2509.64 | 2607.85 | lb/in | k kc / (k + kc) |   |
| Bar roll stiffness | 25756.3 | 26828.4 | 27878.3 | lb-in/deg | ki L^2 / 2, times pi/180 |   |
| Vehicle roll |   |   |   |   |   |   |
| Sprung weight | 12020 | 12020 | 12020 | lb | Axle totals less unsprung |   |
| Roll axis height under the sprung CG | 20.7155 | 20.7155 | 20.7155 | in | Roll centers weighted by front and rear sprung weight |   |
| Sprung CG above roll axis, h | 29.2845 | 29.2845 | 29.2845 | in | CG height less roll axis height |   |
| Roll moment per g | 352000 | 352000 | 352000 | lb-in/g | Ws h |   |
| Rear roll stiffness | 49756.3 | 50828.4 | 51878.3 | lb-in/deg | Measured springs + calculated bar |   |
| Total roll stiffness | 77256.3 | 78328.4 | 79378.3 | lb-in/deg | Measured front + rear |   |
| Roll gradient, body to axle | 4.9499 | 4.8764 | 4.8065 | deg/g | Ws h / (K - Ws h pi/180). The second term is the CG moving outboard. |   |
| Rear share of roll stiffness | 0.644 | 0.6489 | 0.6536 |   | Rear / total |   |
| Stress at full roll (DS-07 section 4, judged at nominal rate) |   |   |   |   |   |   |
| Eye deflection | 1.9629 | 1.9629 | 1.9629 | in | (L/2) tan(full roll angle) |   |
| End load, P | 4729.41 | 4926.27 | 5119.06 | lb | ki x eye deflection |   |
| Section modulus, Z | 0.5262 | 0.5262 | 0.5262 | in^3 | pi d^3 / 32. Torsion modulus is 2 Z. |   |
| Section A, arm at vertex, von Mises | 113164 | 117874 | 122487 | psi | P l1 / Z |   |
| Section B, center section at bushing, bending | 53931.7 | 56176.6 | 58375 | psi | P (a + b) / Z |   |
| Section B, shear | 56178.9 | 58517.3 | 60807.3 | psi | P l2 / (2 Z) |   |
| Section B, von Mises | 111251 | 115882 | 120417 | psi | sqrt(bending^2 + 3 shear^2) |   |

… (6 more rows in the original file)

**Sheet: Other sizes**

| 3. Other sizes and why they are out |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Counts are of the 17 arm lengths from 11.00 to 13.00 in 1/8 steps. Detail is on "Size grid". |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Arm lengths that pass each check, by size |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dia, in | 5160H net, lb | Gradient at -5% | Share at +5% | Stress | Link load | Straight | Bolt centers | Clearances | All checks | Closest arm, in | Gradient at that arm | Share at that arm | Stress at that arm, psi | Load at that arm, lb |
| 1.25 | 3670 | 0 | 17 | 17 | 17 | 17 | 17 | 17 | 0 | 11 | 6.3562 | 0.5599 | 113281 | 1929.35 |
| 1.375 | 2740 | 0 | 17 | 16 | 17 | 17 | 17 | 17 | 0 | 11 | 5.9142 | 0.5894 | 120045 | 2721.32 |
| 1.5 | 3340 | 0 | 17 | 13 | 17 | 17 | 17 | 17 | 0 | 11 | 5.4547 | 0.62 | 124949 | 3677.34 |
| 1.625 | 2465 | 0 | 17 | 10 | 17 | 17 | 17 | 17 | 0 | 11.5 | 5.1308 | 0.6415 | 122853 | 4451.21 |
| 1.75 | 3080 | 14 | 8 | 7 | 16 | 17 | 17 | 17 | 4 | 12.5 | 4.9499 | 0.6536 | 117874 | 4926.27 |
| 1.875 | 2290 | 17 | 0 | 7 | 4 | 17 | 0 | 16 | 0 | 13 | 4.6705 | 0.6721 | 115867 | 5729.93 |
| 2 | 470 | 17 | 0 | 10 | 0 | 0 | 0 | 15 | 0 | 13 | 4.3084 | 0.6962 | 115329 | 6921.69 |
| Closest arm = the 1/8 step with the best worst-case margin on gradient, share, stress and link load. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Verdict (live) |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dia, in | Verdict |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.25 | OUT: gradient over limit at every arm length |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.375 | OUT: gradient over limit at every arm length |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.5 | OUT: gradient over limit at every arm length |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.625 | OUT: gradient over limit at every arm length |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.75 | IN. Passes everything with the arm from 12.250 to 12.625 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.875 | OUT: rear share over limit at every arm length; bracket does not fit the existing holes |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 | OUT: rear share over limit at every arm length; link load over rating at every arm length; straight too short for the bend die; bracket does not fit the existing holes |   |   |   |   |   |   |   |   |   |   |   |   |   |
| .75 to 1.125 | OUT: no bend die, eye die or bushing set, and softer than 1.250 |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1.625 x 11.00 passes the gradient with a nominal bar (4.93) but not at -5% (5.003), and its stress is 127,800 psi. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Arm length at the diameter on "-2 design" |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Arm, in | Gradient at -5% | Share at +5% | Stress A, psi | Stress B, psi | End load, lb | Shock clear, in | Least margin | All checks | Selected |   |   |   |   |   |
| 11 | 4.5795 | 0.6782 | 126861 | 128650 | 6012.42 | 2.5 | -0.0672 | FAIL |   |   |   |   |   |   |
| 11.125 | 4.6116 | 0.676 | 126123 | 127521 | 5911.47 | 2.375 | -0.059 | FAIL |   |   |   |   |   |   |
| 11.25 | 4.6435 | 0.6739 | 125381 | 126403 | 5812.55 | 2.25 | -0.0507 | FAIL |   |   |   |   |   |   |
| 11.375 | 4.6752 | 0.6718 | 124636 | 125298 | 5715.61 | 2.125 | -0.0423 | FAIL |   |   |   |   |   |   |
| 11.5 | 4.7067 | 0.6697 | 123889 | 124205 | 5620.62 | 2 | -0.0339 | FAIL |   |   |   |   |   |   |
| 11.625 | 4.738 | 0.6676 | 123139 | 123123 | 5527.54 | 1.875 | -0.0255 | FAIL |   |   |   |   |   |   |
| 11.75 | 4.769 | 0.6656 | 122388 | 122054 | 5436.33 | 1.75 | -0.0195 | FAIL |   |   |   |   |   |   |
| 11.875 | 4.7997 | 0.6635 | 121636 | 120996 | 5346.95 | 1.625 | -0.0135 | FAIL |   |   |   |   |   |   |
| 12 | 4.8303 | 0.6615 | 120884 | 119950 | 5259.37 | 1.5 | -0.0073 | FAIL |   |   |   |   |   |   |
| 12.125 | 4.8605 | 0.6595 | 120131 | 118916 | 5173.55 | 1.375 | -0.0011 | FAIL |   |   |   |   |   |   |
| 12.25 | 4.8906 | 0.6575 | 119378 | 117893 | 5089.45 | 1.25 | 0.0038 | PASS |   |   |   |   |   |   |
| 12.375 | 4.9204 | 0.6555 | 118626 | 116882 | 5007.04 | 1.125 | 0.0068 | PASS |   |   |   |   |   |   |
| 12.5 | 4.9499 | 0.6536 | 117874 | 115882 | 4926.27 | 1 | 0.0099 | PASS | &lt;&lt; |   |   |   |   |   |
| 12.625 | 4.9792 | 0.6516 | 117124 | 114894 | 4847.13 | 0.875 | 0.0042 | PASS |   |   |   |   |   |   |
| 12.75 | 5.0082 | 0.6497 | 116375 | 113916 | 4769.56 | 0.75 | -0.0016 | FAIL |   |   |   |   |   |   |
| 12.875 | 5.0369 | 0.6478 | 115628 | 112950 | 4693.54 | 0.625 | -0.0073 | FAIL |   |   |   |   |   |   |
| 13 | 5.0654 | 0.6459 | 114882 | 111995 | 4619.04 | 0.5 | -0.0129 | FAIL |   |   |   |   |   |   |
| As submitted, at 1.750: 12.125 and shorter go over 120,000 psi, and 12.000 and shorter also go over 66% rear share with a stiff bar. Above 12.625 the gradient goes over 5.0 with a soft bar. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 12.500 has the largest least margin, and the next 1/8 each way also passes, which covers the .06 arm tolerance. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

**Sheet: Drawing check**

| 4. Drawing values |   |   |   |   |   |
|---|---|---|---|---|---|
| What is on SB-4417-2 Rev A against the live calculation. If you change the design cells, every line marked REDRAW has to change on the sheet. |   |   |   |   |   |
| Where | Item | SB-4417-1 Rev C | SB-4417-2 Rev A | Live calculation | Status |
| Plan view, note 1 | Bar diameter | 1.25 | 1.75 | 1.75 | OK |
| Plan view | Arm length | 11 | 12.5 | 12.5 | OK |
| Plan view | Bend centerline radius | 2 | 3 | 3 | OK |
| Plan view | Bend angle, deg | 82.2 | 83.2 | 83.2 | OK |
| Plan view | Over collars | 20.88 | 20.63 | 20.63 | OK |
| Plan view | Eye centers | 35 | 35 | 35 | OK |
| Plan view | Bushing centers | 23 | 23 | 23 | OK |
| Plan view | Bend vertices | 32 | 32 | 32 | OK |
| Side view | Eye flat thickness | 0.62 | 0.88 | 0.88 | OK |
| Detail A | Eye width | 1.75 | 2.5 | 2.5 | OK |
| Detail A | Eye hole | 0.656 | 0.656 | 0.656 | OK |
| Note 2 | Cut length | 53.88 | 56.56 | 56.56 | OK |
| Note 2 | Finished weight, lb | 18.7 | 38.5 | 38.5 | OK |
| Note 3 | Bend die | BD-125 | BD-175 | BD-175 | OK |
| Note 3 | Eye die | ED-125 | ED-175 | ED-175 | OK |
| Note 3 | Hardness, HRC (DS-07 section 8) | 44-49 | 42-47 | 42-47 | OK |
| Note 5 | Free bar rate, lb/in | 1070 | 3170 | 3170 | OK |
| Note 6 | Proof load, lb | 1930 | 4930 | 4930 | OK |
| Parts list 2 | Collar | CR-125 | CR-175 | CR-175 | OK |
| Parts list 3 | Bushing | BU-125 | BU-175 | BU-175 | OK |
| Parts list 4 | Bracket | BK-125 | BK-175 | BK-175 | OK |
| Parts list 4 | Bracket bolt centers | 4 | 4 | 4 | OK |
| Text changed with no calculation: drawing number (title block, note 11, parts list item 1), customer P/N 88-2075, revision block, DRAWN and CHECKED. |   |   |   |   |   |
| Not dimensioned: the taper from round bar to eye flat, and the collar, bushing and bracket outlines. They are drawn in the -1 style. |   |   |   |   |   |

**Sheet: Size grid**

| 5. Size grid |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Every size with dies at every 1/8 arm length from 11 to 13. Same formulas as "-2 design". Gradient at -5%, share at +5%, stress and load nominal. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Dia | Arm | l1 | k nominal | ki nominal | Gradient at -5% | Share at +5% | P nominal | Stress A | Stress B | Straight | Straight needed | Shock clear | Least margin | Gradient | Share |
| 1.25 | 11 | 11.1018 | 1070.58 | 982.89 | 6.3562 | 0.5599 | 1929.35 | 111706 | 113281 | 2.7542 | 1.25 | 2.875 | -0.2134 | FAIL | PASS |
| 1.25 | 11.125 | 11.2257 | 1046.58 | 962.625 | 6.3801 | 0.5583 | 1889.57 | 110623 | 111849 | 2.7516 | 1.25 | 2.75 | -0.2163 | FAIL | PASS |
| 1.25 | 11.25 | 11.3496 | 1023.33 | 942.919 | 6.4035 | 0.5568 | 1850.89 | 109555 | 110448 | 2.749 | 1.25 | 2.625 | -0.2192 | FAIL | PASS |
| 1.25 | 11.375 | 11.4735 | 1000.79 | 923.754 | 6.4264 | 0.5552 | 1813.27 | 108500 | 109076 | 2.7464 | 1.25 | 2.5 | -0.222 | FAIL | PASS |
| 1.25 | 11.5 | 11.5974 | 978.949 | 905.111 | 6.4489 | 0.5537 | 1776.68 | 107458 | 107733 | 2.7439 | 1.25 | 2.375 | -0.2247 | FAIL | PASS |
| 1.25 | 11.625 | 11.7214 | 957.766 | 886.974 | 6.4709 | 0.5523 | 1741.08 | 106431 | 106417 | 2.7415 | 1.25 | 2.25 | -0.2273 | FAIL | PASS |
| 1.25 | 11.75 | 11.8454 | 937.221 | 869.325 | 6.4924 | 0.5508 | 1706.43 | 105416 | 105128 | 2.7391 | 1.25 | 2.125 | -0.2299 | FAIL | PASS |
| 1.25 | 11.875 | 11.9694 | 917.287 | 852.149 | 6.5135 | 0.5494 | 1672.72 | 104415 | 103866 | 2.7367 | 1.25 | 2 | -0.2324 | FAIL | PASS |
| 1.25 | 12 | 12.0934 | 897.943 | 835.429 | 6.5342 | 0.548 | 1639.9 | 103427 | 102629 | 2.7344 | 1.25 | 1.875 | -0.2348 | FAIL | PASS |
| 1.25 | 12.125 | 12.2174 | 879.167 | 819.153 | 6.5545 | 0.5467 | 1607.95 | 102452 | 101416 | 2.7322 | 1.25 | 1.75 | -0.2372 | FAIL | PASS |
| 1.25 | 12.25 | 12.3415 | 860.937 | 803.304 | 6.5743 | 0.5454 | 1576.84 | 101490 | 100228 | 2.73 | 1.25 | 1.625 | -0.2395 | FAIL | PASS |
| 1.25 | 12.375 | 12.4656 | 843.232 | 787.869 | 6.5937 | 0.5441 | 1546.54 | 100541 | 99063 | 2.7278 | 1.25 | 1.5 | -0.2417 | FAIL | PASS |
| 1.25 | 12.5 | 12.5897 | 826.034 | 772.835 | 6.6128 | 0.5428 | 1517.03 | 99604.4 | 97920.9 | 2.7257 | 1.25 | 1.375 | -0.2439 | FAIL | PASS |
| 1.25 | 12.625 | 12.7138 | 809.324 | 758.189 | 6.6314 | 0.5415 | 1488.28 | 98680.2 | 96801 | 2.7236 | 1.25 | 1.25 | -0.246 | FAIL | PASS |
| 1.25 | 12.75 | 12.8379 | 793.085 | 743.919 | 6.6497 | 0.5403 | 1460.27 | 97768.2 | 95702.6 | 2.7215 | 1.25 | 1.125 | -0.2481 | FAIL | PASS |
| 1.25 | 12.875 | 12.9621 | 777.3 | 730.013 | 6.6676 | 0.5391 | 1432.97 | 96868.5 | 94625.3 | 2.7195 | 1.25 | 1 | -0.2501 | FAIL | PASS |
| 1.25 | 13 | 13.0863 | 761.952 | 716.459 | 6.6851 | 0.538 | 1406.37 | 95980.7 | 93568.4 | 2.7175 | 1.25 | 0.875 | -0.2521 | FAIL | PASS |
| 1.375 | 11 | 11.1018 | 1567.43 | 1386.35 | 5.9142 | 0.5894 | 2721.32 | 118376 | 120045 | 2.536 | 1.25 | 2.78 | -0.1546 | FAIL | PASS |
| 1.375 | 11.125 | 11.2257 | 1532.3 | 1358.79 | 5.9425 | 0.5875 | 2667.23 | 117318 | 118618 | 2.533 | 1.25 | 2.655 | -0.1586 | FAIL | PASS |
| 1.375 | 11.25 | 11.3496 | 1498.26 | 1331.95 | 5.9703 | 0.5856 | 2614.55 | 116270 | 117218 | 2.5301 | 1.25 | 2.53 | -0.1625 | FAIL | PASS |
| 1.375 | 11.375 | 11.4735 | 1465.26 | 1305.82 | 5.9976 | 0.5838 | 2563.24 | 115233 | 115845 | 2.5272 | 1.25 | 2.405 | -0.1663 | FAIL | PASS |
| 1.375 | 11.5 | 11.5974 | 1433.28 | 1280.35 | 6.0244 | 0.582 | 2513.26 | 114206 | 114498 | 2.5244 | 1.25 | 2.28 | -0.17 | FAIL | PASS |
| 1.375 | 11.625 | 11.7214 | 1402.27 | 1255.55 | 6.0508 | 0.5803 | 2464.57 | 113191 | 113176 | 2.5217 | 1.25 | 2.155 | -0.1737 | FAIL | PASS |
| 1.375 | 11.75 | 11.8454 | 1372.18 | 1231.38 | 6.0767 | 0.5786 | 2417.12 | 112186 | 111879 | 2.519 | 1.25 | 2.03 | -0.1772 | FAIL | PASS |
| 1.375 | 11.875 | 11.9694 | 1343 | 1207.82 | 6.1021 | 0.5769 | 2370.89 | 111192 | 110607 | 2.5163 | 1.25 | 1.905 | -0.1806 | FAIL | PASS |
| 1.375 | 12 | 12.0934 | 1314.68 | 1184.87 | 6.1271 | 0.5752 | 2325.83 | 110209 | 109358 | 2.5137 | 1.25 | 1.78 | -0.184 | FAIL | PASS |
| 1.375 | 12.125 | 12.2174 | 1287.19 | 1162.49 | 6.1517 | 0.5735 | 2281.9 | 109237 | 108132 | 2.5112 | 1.25 | 1.655 | -0.1872 | FAIL | PASS |
| 1.375 | 12.25 | 12.3415 | 1260.5 | 1140.68 | 6.1759 | 0.5719 | 2239.08 | 108275 | 106929 | 2.5087 | 1.25 | 1.53 | -0.1904 | FAIL | PASS |
| 1.375 | 12.375 | 12.4656 | 1234.58 | 1119.41 | 6.1996 | 0.5704 | 2197.33 | 107325 | 105747 | 2.5063 | 1.25 | 1.405 | -0.1935 | FAIL | PASS |
| 1.375 | 12.5 | 12.5897 | 1209.4 | 1098.67 | 6.2229 | 0.5688 | 2156.62 | 106385 | 104587 | 2.5039 | 1.25 | 1.28 | -0.1965 | FAIL | PASS |
| 1.375 | 12.625 | 12.7138 | 1184.93 | 1078.44 | 6.2458 | 0.5673 | 2116.92 | 105456 | 103448 | 2.5015 | 1.25 | 1.155 | -0.1995 | FAIL | PASS |
| 1.375 | 12.75 | 12.8379 | 1161.16 | 1058.71 | 6.2683 | 0.5658 | 2078.19 | 104537 | 102329 | 2.4992 | 1.25 | 1.03 | -0.2023 | FAIL | PASS |
| 1.375 | 12.875 | 12.9621 | 1138.04 | 1039.46 | 6.2903 | 0.5643 | 2040.41 | 103630 | 101230 | 2.4969 | 1.25 | 0.905 | -0.2051 | FAIL | PASS |
| 1.375 | 13 | 13.0863 | 1115.57 | 1020.69 | 6.312 | 0.5629 | 2003.54 | 102732 | 100150 | 2.4947 | 1.25 | 0.78 | -0.2079 | FAIL | PASS |
| 1.5 | 11 | 11.1018 | 2219.95 | 1873.38 | 5.4547 | 0.62 | 3677.34 | 123212 | 124949 | 2.3178 | 1.25 | 2.69 | -0.0834 | FAIL | PASS |
| 1.5 | 11.125 | 11.2257 | 2170.19 | 1837.82 | 5.4859 | 0.6179 | 3607.53 | 122222 | 123576 | 2.3145 | 1.25 | 2.565 | -0.0886 | FAIL | PASS |
| 1.5 | 11.25 | 11.3496 | 2121.97 | 1803.13 | 5.5166 | 0.6159 | 3539.43 | 121238 | 122226 | 2.3112 | 1.25 | 2.44 | -0.0937 | FAIL | PASS |
| 1.5 | 11.375 | 11.4735 | 2075.25 | 1769.27 | 5.547 | 0.6138 | 3472.98 | 120261 | 120899 | 2.308 | 1.25 | 2.315 | -0.0986 | FAIL | PASS |
| 1.5 | 11.5 | 11.5974 | 2029.95 | 1736.24 | 5.5769 | 0.6118 | 3408.14 | 119290 | 119595 | 2.3049 | 1.25 | 2.19 | -0.1034 | FAIL | PASS |
| 1.5 | 11.625 | 11.7214 | 1986.02 | 1704.01 | 5.6064 | 0.6099 | 3344.86 | 118327 | 118312 | 2.3019 | 1.25 | 2.065 | -0.1082 | FAIL | PASS |
| 1.5 | 11.75 | 11.8454 | 1943.42 | 1672.55 | 5.6355 | 0.6079 | 3283.11 | 117371 | 117050 | 2.2989 | 1.25 | 1.94 | -0.1128 | FAIL | PASS |
| 1.5 | 11.875 | 11.9694 | 1902.09 | 1641.84 | 5.6641 | 0.606 | 3222.84 | 116422 | 115810 | 2.2959 | 1.25 | 1.815 | -0.1173 | FAIL | PASS |
| 1.5 | 12 | 12.0934 | 1861.98 | 1611.87 | 5.6924 | 0.6042 | 3164 | 115481 | 114589 | 2.293 | 1.25 | 1.69 | -0.1216 | FAIL | PASS |
| 1.5 | 12.125 | 12.2174 | 1823.04 | 1582.61 | 5.7203 | 0.6023 | 3106.57 | 114548 | 113389 | 2.2902 | 1.25 | 1.565 | -0.1259 | FAIL | PASS |
| 1.5 | 12.25 | 12.3415 | 1785.24 | 1554.04 | 5.7477 | 0.6005 | 3050.49 | 113622 | 112209 | 2.2874 | 1.25 | 1.44 | -0.1301 | FAIL | PASS |
| 1.5 | 12.375 | 12.4656 | 1748.53 | 1526.15 | 5.7748 | 0.5987 | 2995.74 | 112705 | 111048 | 2.2847 | 1.25 | 1.315 | -0.1342 | FAIL | PASS |
| 1.5 | 12.5 | 12.5897 | 1712.86 | 1498.91 | 5.8014 | 0.5969 | 2942.27 | 111795 | 109906 | 2.2821 | 1.25 | 1.19 | -0.1381 | FAIL | PASS |
| 1.5 | 12.625 | 12.7138 | 1678.21 | 1472.31 | 5.8277 | 0.5951 | 2890.06 | 110894 | 108782 | 2.2794 | 1.25 | 1.065 | -0.142 | FAIL | PASS |
| 1.5 | 12.75 | 12.8379 | 1644.54 | 1446.33 | 5.8536 | 0.5934 | 2839.06 | 110001 | 107677 | 2.2769 | 1.25 | 0.94 | -0.1458 | FAIL | PASS |
| 1.5 | 12.875 | 12.9621 | 1611.81 | 1420.95 | 5.8791 | 0.5917 | 2789.24 | 109116 | 106589 | 2.2744 | 1.25 | 0.815 | -0.1495 | FAIL | PASS |
| 1.5 | 13 | 13.0863 | 1579.98 | 1396.16 | 5.9042 | 0.59 | 2740.57 | 108239 | 105518 | 2.2719 | 1.25 | 0.69 | -0.1531 | FAIL | PASS |
| 1.625 | 11 | 11.1018 | 3057.68 | 2436.77 | 5.003 | 0.65 | 4783.24 | 126054 | 127831 | 2.0995 | 1.375 | 2.595 | -0.0613 | FAIL | PASS |
| 1.625 | 11.125 | 11.2257 | 2989.14 | 2393.04 | 5.0355 | 0.6479 | 4697.4 | 125173 | 126560 | 2.0959 | 1.375 | 2.47 | -0.0518 | FAIL | PASS |
| 1.625 | 11.25 | 11.3496 | 2922.73 | 2350.29 | 5.0676 | 0.6457 | 4613.48 | 124293 | 125307 | 2.0923 | 1.375 | 2.345 | -0.0424 | FAIL | PASS |
| 1.625 | 11.375 | 11.4735 | 2858.37 | 2308.49 | 5.0994 | 0.6436 | 4531.43 | 123416 | 124071 | 2.0888 | 1.375 | 2.22 | -0.0328 | FAIL | PASS |
| 1.625 | 11.5 | 11.5974 | 2795.98 | 2267.62 | 5.1308 | 0.6415 | 4451.21 | 122540 | 122853 | 2.0854 | 1.375 | 2.095 | -0.0255 | FAIL | PASS |
| 1.625 | 11.625 | 11.7214 | 2735.48 | 2227.67 | 5.1619 | 0.6395 | 4372.77 | 121668 | 121652 | 2.082 | 1.375 | 1.97 | -0.0314 | FAIL | PASS |

… (62 more rows and more columns in the original file)

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue = typed input. Everything else in the workbook is calculated from these and from the two design cells on "-2 design". |   |   |   |
| Customer limits (CR-0262) |   |   |   |
| Roll gradient, body to axle, maximum | 5 | deg/g | Body roll relative to axles, tire roll taken out. Includes the moment from the CG moving outboard. |
| Rear share of total roll stiffness, maximum | 0.66 |   | CR-0262 |
| Vehicle as weighed 2026-07-22 (CR-0262) |   |   |   |
| Front left wheel | 2480 | lb | CR-0262 |
| Front right wheel | 2540 | lb | CR-0262 |
| Rear left wheels | 4700 | lb | CR-0262 |
| Rear right wheels | 4540 | lb | CR-0262 |
| Front axle total | 5020 | lb | Sum of wheels. CR-0262 gives 5,020. |
| Rear axle total | 9240 | lb | Sum of wheels. CR-0262 gives 9,240. |
| Front unsprung | 760 | lb | CR-0262 |
| Rear unsprung | 1480 | lb | CR-0262 |
| Front roll center height | 12 | in | CR-0262 |
| Rear roll center height | 25.5 | in | CR-0262 |
| Sprung mass CG height | 50 | in | CR-0262, tilt table 2026-07-23 |
| Roll stiffness, body to axle, measured 2026-07-24 (CR-0262) |   |   |   |
| Front axle, springs and front bar | 27500 | lb-in/deg | Unchanged for the new bar |
| Rear axle, springs only, bar links disconnected | 24000 | lb-in/deg | Unchanged for the new bar |
| Rear axle, springs and SB-4417-1 | 34350 | lb-in/deg | Used only to check the -1 calculation |
| Roll gradient with SB-4417-1, 200 ft circle | 6.3 | deg/g | Used only to check the -1 calculation |
| Full bump stop contact, body to axle | 6.4 | deg | Full roll angle for DS-07 section 4 |
| Fixed bar geometry (SB-4417-1 Rev C, not to change) |   |   |   |
| Eye centers, L | 35 | in | Drawing |
| Bend vertices | 32 | in | Drawing |
| Bushing centers | 23 | in | Drawing |
| a, vertex to eye, along the center section | 1.5 | in | DS-07 section 1 |
| b, bushing to vertex | 4.5 | in | DS-07 section 1 |
| c, centerline to bushing | 11.5 | in | DS-07 section 1. L = 2(a + b + c) |
| Installation (CR-0262) |   |   |   |
| Link pin ahead of bushing centerline, minimum | 11 | in | Axle link bracket range |
| Link pin ahead of bushing centerline, maximum | 13 | in | Axle link bracket range |
| Bracket bolt centers, existing holes | 4 | in | Crossmember will not be redrilled |
| Between leaf spring inner faces | 39 | in |   |
| Leaf spring clearance, minimum | 0.5 | in |   |
| Shock mount rear face ahead of bushing centerline | 14.75 | in |   |
| Shock mount clearance, minimum | 0.5 | in |   |
| Bar centerline to tailpipe surface | 1.75 | in |   |
| Tailpipe clearance, minimum | 0.75 | in |   |
| Bars needed | 28 |   | 4 for the first two units and spares, then 24 in the fall build |
| DS-07 Rev F |   |   |   |
| Young's modulus, E | 29000000 | psi | Section 2 |
| Bushing and link rate per end, kc | 12000 | lb/in | Section 3 |
| Free rate tolerance, plus or minus | 0.05 |   | Section 5. Customer limits must be met at both ends. |
| von Mises limit, shot peened | 120000 | psi | Section 4. 95,000 without peening. |
| LK-58 link rating | 6000 | lb | Section 4 |
| Straight past half bushing width, minimum | 0.25 | in | Section 6 |
| Collar gap inboard of bushing | 0.06 | in | Section 6 |
| Steel density | 0.283 | lb/in^3 | Section 7 |
| Assumed for the stock check |   |   |   |
| Random length | 240 | in | Stock list: 20 ft random lengths |
| Saw kerf per piece | 0.125 | in | Assumption |

**Sheet: Stock and tooling**

| Bar stock, dies, bushings |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| From Bar\_stock\_and\_tooling.xlsx, count of 2026-08-10. Net and usable columns added. |   |   |   |   |   |   |   |   |   |
| Dies |   |   |   |   |   |   |   |   |   |
| Bar dia (in) | Bend die | Bend centerline radius (in) | Eye die | Eye flat thickness (in) | Eye width (in) | Flat length from eye center (in) | Hole (in) | Blank allowance per end, from eye center (in) |   |
| 1.25 | BD-125 | 2 | ED-125 | 0.62 | 1.75 | 1.75 | 0.656 | 0.46 |   |
| 1.375 | BD-137 | 2.25 | ED-137 | 0.69 | 1.94 | 1.88 | 0.656 | 0.51 |   |
| 1.5 | BD-150 | 2.5 | ED-150 | 0.75 | 2.12 | 2 | 0.656 | 0.55 |   |
| 1.625 | BD-162 | 2.75 | ED-162 | 0.81 | 2.31 | 2.12 | 0.656 | 0.61 |   |
| 1.75 | BD-175 | 3 | ED-175 | 0.88 | 2.5 | 2.25 | 0.656 | 0.66 |   |
| 1.875 | BD-187 | 3.25 | ED-187 | 0.94 | 2.69 | 2.38 | 0.656 | 0.71 |   |
| 2 | BD-200 | 3.5 | ED-200 | 1 | 2.88 | 2.5 | 0.656 | 0.76 |   |
| Bushings, brackets and collars |   |   |   |   |   |   |   |   |   |
| Bar dia (in) | Bushing | Bushing width (in) | Bracket | Bracket bolt centers (in) | Collar | Sets on hand |   |   |   |
| 1.25 | BU-125 | 2 | BK-125 | 4 | CR-125 | 212 |   |   |   |
| 1.375 | BU-137 | 2 | BK-137 | 4 | CR-137 | 96 |   |   |   |
| 1.5 | BU-150 | 2 | BK-150 | 4 | CR-150 | 148 |   |   |   |
| 1.625 | BU-162 | 2.25 | BK-162 | 4 | CR-162 | 64 |   |   |   |
| 1.75 | BU-175 | 2.25 | BK-175 | 4 | CR-175 | 88 |   |   |   |
| 1.875 | BU-187 | 2.25 | BK-187 | 4.75 | CR-187 | 40 |   |   |   |
| 2 | BU-200 | 2.5 | BK-200 | 4.75 | CR-200 | 52 |   |   |   |
| Bar stock. Usable = 5160H (DS-07 covers 5160H only), random lengths, on hand less allocated |   |   |   |   |   |   |   |   |   |
| Dia (in) | Grade | Heat | Rack | On hand (lb) | Allocated (lb) | Received | Remarks | Net (lb) | Usable (lb) |
| 0.75 | 1045 | R11873 | A-02 | 1240 | 0 | 2025-11-04 |   | 1240 | 0 |
| 0.875 | 5160H | N40217 | A-04 | 3110 | 400 | 2026-02-17 |   | 2710 | 2710 |
| 1 | 5160H | N41106 | A-07 | 5260 | 1800 | 2026-04-09 |   | 3460 | 3460 |
| 1 | 1045 | R11902 | A-08 | 880 | 0 | 2025-11-04 |   | 880 | 0 |
| 1.125 | 5160H | N41107 | B-01 | 4475 | 2600 | 2026-04-09 |   | 1875 | 1875 |
| 1.25 | 5160H | N42230 | B-03 | 6820 | 3150 | 2026-06-12 |   | 3670 | 3670 |
| 1.25 | 5160H | N39884 | B-03 | 615 | 0 | 2025-08-21 | Short lengths, 8 ft and under | 615 | 0 |
| 1.25 | 4140 | T7716 | B-05 | 1020 | 0 | 2024-05-30 | Tooling use | 1020 | 0 |
| 1.375 | 5160H | N41951 | B-06 | 3940 | 1200 | 2026-05-20 |   | 2740 | 2740 |
| 1.5 | 5160H | N42231 | C-01 | 5580 | 2240 | 2026-06-12 |   | 3340 | 3340 |
| 1.5 | 1045 | R12044 | C-02 | 760 | 0 | 2025-03-13 |   | 760 | 0 |
| 1.625 | 5160H | N41420 | C-04 | 3365 | 900 | 2026-04-28 |   | 2465 | 2465 |
| 1.75 | 5160H | N42518 | C-06 | 4180 | 1100 | 2026-07-08 |   | 3080 | 3080 |
| 1.75 | 4140 | T7802 | C-07 | 540 | 0 | 2024-09-17 | Tooling use | 540 | 0 |
| 1.875 | 5160H | N40993 | C-08 | 2290 | 0 | 2026-03-26 |   | 2290 | 2290 |
| 2 | 5160H | N40994 | D-01 | 1870 | 1400 | 2026-03-26 |   | 470 | 470 |

## SB-4417-2\_RevA.dxf

[Open the file](output/SB-4417-2_RevA.dxf) · CAD drawing (DXF), 76 KB

```
Drawing with 175 objects on the layers 0, Defpoints, OBJECT, CENTER, HIDDEN, DIM, TEXT, BORDER, PHANTOM
Text in the drawing:
1.750 DIA BAR
2X R3.00 CLR, 83.2%%d BEND
(2) 2X
SEE DETAIL A
PLAN VIEW
(FORWARD UP PAGE AS INSTALLED)
SIDE VIEW
.656 ±.010 DIA THRU
DETAIL A
SCALE 1:1, 2 PLACES
NOTES:
1. MATERIAL: 1.750 DIA HOT ROLLED BAR, SAE 5160H.
2. CUT LENGTH 56.56 ±.12. FINISHED WEIGHT 38.5 LB (BAR ONLY).
3. HOT FORM (BEND DIE BD-175, EYE DIE ED-175), QUENCH AND TEMPER TO 42-47 HRC.
4. SHOT PEEN ALL OVER AFTER HEAT TREAT, .016-.020A, 100% COVERAGE.
5. FREE BAR RATE 3,170 LB/IN ±5% PER END, ENDS LOADED IN OPPOSITION.
6. PROOF: 4,930 LB PER END IN OPPOSITION, PERMANENT SET .030 MAX.
7. EYES AND CENTER SECTION TO LIE IN ONE PLANE WITHIN .12.
8. MAG PARTICLE INSPECT BENDS AND EYES, 1 IN 25.
9. CRIMP COLLARS (ITEM 2) .06 INBOARD OF BUSHING.
10. BLACK POWDER COAT .002-.004. NO COAT BUILD-UP IN EYE HOLES.
11. STAMP SB-4417-2 AND DATE CODE ON LH EYE, .19 CHARACTERS.
5
2
LK-58
LINK, 5/8 STUD, 7.50 LG
4
2
BK-175
BRACKET, BUSHING, 4.00 BOLT CTRS
3
2
BU-175
BUSHING, 1.75 BORE, POLYURETHANE
2
2
CR-175
COLLAR, CRIMP, 1.75 BORE
1
1
SB-4417-2
STABILIZER BAR
ITEM
QTY
PART NO.
DESCRIPTION
ARAMINGO SPRING & STABILIZER CO.
PHILADELPHIA, PA
STABILIZER BAR, REAR
DWG NO.
SB-4417-2
REV  A
SCALE 1:3     SIZE C     SHEET 1 OF 1
UNLESS OTHERWISE SPECIFIED: DIMENSIONS IN INCHES
TOLERANCES  .XX ±.06   .XXX ±.010   ANGLES ±1%%d
THIRD ANGLE PROJECTION
CUSTOMER  LENAPE VALLEY COACH WORKS  P/N 88-2075
DRAWN  L. LOCKHART  2026-08-11
CHECKED
REV
DESCRIPTION
DATE
BY
A
NEW DASH NO., FROM SB-4417-1 REV C
2026-08-11
LL
```

## SB-4417-2\_RevA.pdf

[Open the file](output/SB-4417-2_RevA.pdf) · PDF, 248 KB

1 drawn or scanned page (248 KB).
