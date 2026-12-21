# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## VS3\_Design\_Calculations.xlsx

[Open the file](output/VS3_Design_Calculations.xlsx) · Excel workbook, 68 KB

**Sheet: Summary**

| Vela-Salinas GU No. 3: casing, kick tolerance and cement calculations |   |   |   |   |
|---|---|---|---|---|
| Supports the drilling program. Every result is a live formula. Change the blue cells on Inputs, PPFG or Casing and everything follows. |   |   |   |   |
| Casing | 9-5/8 in. | 7 in. | 4-1/2 in. |   |
| Setting depth, ft RKB | 1850 | 7850 | 10300 |   |
| Setting depth, ft below ground | 1826 | 7826 | 10276 | W-1 surface casing depth is the first number |
| Weight, lb/ft | 36 | 26 | 13.5 |   |
| Grade | J-55 | P-110 | P-110 |   |
| Connection | STC | LTC | LTC |   |
| Line on LVO list | 1 | 5 | 9 |   |
| Burst design factor (min 1.20) | 3.0679 | 1.4889 | 1.3063 |   |
| Collapse design factor (min 1.125) | 2.3075 | 2.9926 | 1.3383 |   |
| Tension design factor (min 1.80) | 5.9159 | 3.3954 | 2.4308 |   |
| Mud weight at casing point, ppg | 9.1 | 10.2 | 14.9 |   |
| Fracture gradient at shoe, ppg | 13.85 | 16.45 | n/a |   |
| Kick tolerance, bbl (min 10) | 14.2813 | 19.3637 | n/a |   |
| Lowest acceptable shoe test, ppg | 13 | 15.9 | n/a |   |
| Lead, sacks | 490 | 270 | n/a |   |
| Tail, sacks | 215 | 180 | 240 |   |
| Displacement, bbl | 136.835 | 297.292 | 152.553 |   |
| Top of cement, ft | 24 | 4600 | 7350 |   |
| Casing test, psi | 1000 | 6700 | n/a |   |
| BOP ram test in the hole below, psi | 3500 | 7000 | n/a |   |
| Check | Result | Limit | Status |   |
| Surface shoe inside GAU window, ft RKB | 1850 | 1,774 to 1,924 | PASS |   |
| 7 in. shoe below last sand, ft | 320 | 100 | PASS |   |
| Margin at 9-5/8 in. shoe, ppg | 3.65 | 1 | PASS |   |
| Margin at 7 in. shoe, ppg | 1.55 | 1 | PASS |   |
| Kick tolerance at 9-5/8 in. shoe, bbl | 14.2813 | 10 | PASS |   |
| Kick tolerance at 7 in. shoe, bbl | 19.3637 | 10 | PASS |   |
| 9-5/8 in. string found on the list | 36# J-55 |   | PASS |   |
| 7 in. string found on the list | 26# P-110 |   | PASS |   |
| 4-1/2 in. string found on the list | 13.5# P-110 |   | PASS |   |
| Critical cement on surface casing, ft | 400 | 370 | PASS |   |
| 7 in. top of cement, ft (no deeper than) | 4600 | 4690 | PASS |   |
| 4-1/2 in. slurry temperature limit, degF | 266.55 | 400 | PASS |   |
| Thickening time, worst of three jobs |   |   | PASS |   |
| Cement hydrostatic, 9-5/8 in. job, least margin, ppg | -0.3856 | 0 | EXCEPTION | See program section 5.6. Cement to ground is required; same practice circulated on all 3 offsets. |
| Cement hydrostatic, 7 in. job, least margin, ppg | 1.4199 | 0 | PASS |   |
| Cement hydrostatic, 4-1/2 in. job, least margin, ppg | 1.2112 | 0 | PASS |   |
| While pumping: Frio 6100 in 7 in. job, margin, ppg | 0.769 | 0 | PASS |   |
| While pumping: 7 in. shoe in 4-1/2 in. job, margin, ppg | 0.3507 | 0 | PASS |   |
| BOP and wellhead over gas column, 8-3/4 in., psi | 5000 | 3174.54 | PASS |   |
| BOP and wellhead over gas column, 6-1/8 in., psi | 10000 | 6682.64 | PASS |   |
| Annular velocity, all sections |   |   | PASS |   |
| Standpipe pressure within liners, 6-1/8 in., psi | 3627.65 | 4500 | PASS |   |
| Sheets: Inputs &gt; PPFG &gt; Seats and kick &gt; Casing &gt; Cement &gt; Cement hydrostatics &gt; Hydraulics &gt; Wellhead and BOP &gt; Days. |   |   |   |   |
| Formula names such as D\_int or Ks\_M\_s are defined names. Suffix \_s = 9-5/8 in. (surface), \_i = 7 in. (intermediate), \_p = 4-1/2 in. (production). |   |   |   |   |
| If you move a depth, check that the geology on Inputs still fits and that Status still reads PASS. |   |   |   |   |
| Items marked ASSUMED (slurry and spacer rheology, motor pressure drop, heavy weight bore) are not in the source files. |   |   |   |   |

**Sheet: Inputs**

| Inputs and design rules |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|
| Blue on yellow = input. Depths are ft TVD from RKB unless marked. Hole is vertical, so MD = TVD. |   |   |   |   |   |   |   |   |   |   |
| Elevation and groundwater | Value | Unit | Source / note |   |   |   |   |   |   |   |
| Ground level elevation | 171 | ft | Prognosis; GAU letter |   |   |   |   |   |   |   |
| RKB above ground | 24 | ft | Rig 14 inventory; prognosis RKB 195 ft |   |   |   |   |   |   |   |
| GAU protection depth, from ground level | 1700 | ft GL | GAU letter 418276, 8/4/2026 |   |   |   |   |   |   |   |
| Conductor setting depth, below ground | 80 | ft GL | Prognosis |   |   |   |   |   |   |   |
| Conductor ID | 15.25 | in | Prognosis, 16 in. x 0.375 wall |   |   |   |   |   |   |   |
| Setting depths (design decisions) | Value | Unit | Source / note |   |   |   |   |   |   |   |
| Surface casing, 9-5/8 in. | 1850 | ft RKB | Program. Middle of the GAU window |   |   |   |   |   |   |   |
| Intermediate casing, 7 in. | 7850 | ft RKB | Program. V-10 marker + 60 ft |   |   |   |   |   |   |   |
| Production casing, 4-1/2 in., and TD | 10300 | ft RKB | Prognosis |   |   |   |   |   |   |   |
| Geology | Value | Unit | Source / note |   |   |   |   |   |   |   |
| Frio 5300 sand top (shallowest flow zone behind 7 in.) | 5290 | ft | Prognosis |   |   |   |   |   |   |   |
| Frio 6100 sand top (depleted) | 6110 | ft | Prognosis |   |   |   |   |   |   |   |
| Frio 6100 sand base | 6150 | ft | Prognosis, 40 ft gross |   |   |   |   |   |   |   |
| Base of basal Frio sand (last sand behind 7 in.) | 7530 | ft | Prognosis |   |   |   |   |   |   |   |
| V-10 marker | 7790 | ft | Prognosis |   |   |   |   |   |   |   |
| Top geopressure | 7900 | ft | Prognosis |   |   |   |   |   |   |   |
| Mean surface temperature | 76 | degF | Prognosis |   |   |   |   |   |   |   |
| Temperature gradient | 1.85 | degF/100 ft | Prognosis |   |   |   |   |   |   |   |
| Design rules (design basis rev 6) | Value | Unit | Source / note |   |   |   |   |   |   |   |
| Mud weight over pore pressure | 0.5 | ppg | Section 1 |   |   |   |   |   |   |   |
| Fracture gradient at shoe over next section mud weight, min | 1 | ppg | Section 1 |   |   |   |   |   |   |   |
| Intermediate casing into shale below last sand, min | 100 | ft | Section 1 |   |   |   |   |   |   |   |
| Kick tolerance, min | 10 | bbl | Section 1 |   |   |   |   |   |   |   |
| Gas gradient | 0.1 | psi/ft | Sections 1 and 2 |   |   |   |   |   |   |   |
| Design factor, burst | 1.2 |   | Section 2 |   |   |   |   |   |   |   |
| Design factor, collapse | 1.125 |   | Section 2 |   |   |   |   |   |   |   |
| Design factor, tension (in air) | 1.8 |   | Section 2 |   |   |   |   |   |   |   |
| Order footage over setting depth | 0.03 |   | Section 2 |   |   |   |   |   |   |   |
| Pressure test limit, share of rated burst | 0.8 |   | Section 2 |   |   |   |   |   |   |   |
| Surface casing pressure test | 1000 | psi | Section 2 |   |   |   |   |   |   |   |
| Surface casing below GAU depth, min | 50 | ft | Section 4 |   |   |   |   |   |   |   |
| Surface casing below GAU depth, max without District approval | 200 | ft | Section 4 |   |   |   |   |   |   |   |
| Critical cement, share of surface string | 0.2 |   | Section 4 |   |   |   |   |   |   |   |
| Critical cement, min length | 300 | ft | Section 4 |   |   |   |   |   |   |   |
| Critical cement, max length | 1000 | ft | Section 4 |   |   |   |   |   |   |   |
| Cement above shallowest flow zone behind 7 in., min | 600 | ft | Section 4 |   |   |   |   |   |   |   |
| Production cement overlap inside 7 in., min | 500 | ft | Section 3 |   |   |   |   |   |   |   |
| Silica required above | 230 | degF | Section 3 |   |   |   |   |   |   |   |
| Shoe track | 80 | ft | Section 3 |   |   |   |   |   |   |   |
| Excess with caliper | 0.15 |   | Section 3 |   |   |   |   |   |   |   |
| Maximum stimulation pressure at surface | 9500 | psi | Prognosis section 5 |   |   |   |   |   |   |   |
| Hole and drill pipe sizes | Value | Unit | Source / note |   |   |   |   |   |   |   |
| Surface hole | 12.25 | in | Section 1 |   |   |   |   |   |   |   |
| Intermediate hole | 8.75 | in | Section 1 |   |   |   |   |   |   |   |
| Production hole | 6.125 | in | Section 1 |   |   |   |   |   |   |   |
| Drill pipe OD in 12-1/4 and 8-3/4 in. hole | 4.5 | in | Rig 14, 4-1/2 in. 16.60 |   |   |   |   |   |   |   |
| Drill pipe OD in 6-1/8 in. hole | 3.5 | in | Rig 14, 3-1/2 in. 13.30. (4-1/2 in. NC46 tool joints are 6-1/4 in. and do not fit) |   |   |   |   |   |   |   |
| Cement design | Value | Unit | Source / note |   |   |   |   |   |   |   |
| Open hole excess, surface | 1 |   | Design basis section 3 |   |   |   |   |   |   |   |
| Open hole excess, 8-3/4 in. | 0.35 |   | Design basis section 3 |   |   |   |   |   |   |   |
| Open hole excess, 6-1/8 in. | 0.25 |   | Design basis section 3 |   |   |   |   |   |   |   |
| Caliper average diameter, 8-3/4 in. hole (leave 0 until logged) | 0 | in | Enter after the 7 in. point log. Replaces excess with +15% |   |   |   |   |   |   |   |
| Caliper average diameter, 6-1/8 in. hole (leave 0 until logged) | 0 | in | Enter after the TD log. Replaces excess with +15% |   |   |   |   |   |   |   |
| Surface tail length above shoe | 400 | ft | Program |   |   |   |   |   |   |   |
| Intermediate top of cement (lead) | 4600 | ft | Program. Rule gives 4,690; 90 ft allowed for a high Frio 5300 top |   |   |   |   |   |   |   |
| Intermediate top of tail | 7000 | ft | Program. Covers the basal Frio sand |   |   |   |   |   |   |   |
| Surface spacer | 60 | bbl | Program |   |   |   |   |   |   |   |

… (12 more rows in the original file)

**Sheet: PPFG**

| Pore pressure, fracture gradient and mud weight plan |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Nadia Taylor picks, 8/11/2026 (most likely case). Straight-line interpolation. The Frio 6100 row is held apart because it applies only inside the sand. |   |   |   |   |   |   |   |   |   |
| TVD RKB, ft | Pore pressure, ppg | Fracture gradient, ppg | Pore pressure, psi | Fracture pressure, psi | Planned mud weight, ppg | Mud hydrostatic, psi | Overbalance, psi | Gas column to surface, psi | Basis |
| 500 | 8.5 | 11.8 | 221 | 306.8 | 9 | 234 | 13 | 171 | Regional |
| 1000 | 8.5 | 12.8 | 442 | 665.6 | 9 | 468 | 26 | 342 | Interpolated |
| 1500 | 8.6 | 13.5 | 670.8 | 1053 | 9.1 | 709.8 | 39 | 520.8 | Regional; offset leak-offs at 1,790 to 1,860 ft |
| 2000 | 8.6 | 14 | 894.4 | 1456 | 9.1 | 946.4 | 52 | 694.4 | Regional; offset leak-offs at 1,790 to 1,860 ft |
| 3000 | 8.7 | 14.6 | 1357.2 | 2277.6 | 9.2 | 1435.2 | 78 | 1057.2 | Interpolated |
| 4000 | 8.8 | 15 | 1830.4 | 3120 | 9.3 | 1934.4 | 104 | 1430.4 | Interpolated |
| 5000 | 8.9 | 15.3 | 2314 | 3978 | 9.4 | 2444 | 130 | 1814 | Interpolated |
| 5290 | 8.9 | 15.4 | 2448.21 | 4236.23 | 9.4 | 2585.75 | 137.54 | 1919.21 | RFT, V-S 2 |
| 6090 | 9 | 15.7 | 2850.12 | 4971.88 | 9.5 | 3008.46 | 158.34 | 2241.12 | Shale trend above 6100 sd |
| 6160 | 9 | 15.8 | 2882.88 | 5061.06 | 9.5 | 3043.04 | 160.16 | 2266.88 | Shale trend below 6100 sd |
| 6870 | 9.1 | 16 | 3250.88 | 5715.84 | 9.6 | 3429.5 | 178.62 | 2563.88 | RFT, V-S 2 |
| 7440 | 9.3 | 16.2 | 3597.98 | 6267.46 | 9.8 | 3791.42 | 193.44 | 2853.98 | Interpolated |
| 7560 | 9.4 | 16.2 | 3695.33 | 6368.54 | 9.9 | 3891.89 | 196.56 | 2939.33 | Interpolated |
| 7800 | 9.6 | 16.4 | 3893.76 | 6651.84 | 10.1 | 4096.56 | 202.8 | 3113.76 | Leak-offs, V-S 2 and Treviño Heirs 1 |
| 7900 | 9.8 | 16.5 | 4025.84 | 6778.2 | 10.3 | 4231.24 | 205.4 | 3235.84 | Top geopressure, resistivity |
| 8000 | 10.3 | 16.6 | 4284.8 | 6905.6 | 10.8 | 4492.8 | 208 | 3484.8 | Resistivity / d-exponent |
| 8200 | 11.4 | 16.8 | 4860.96 | 7163.52 | 11.9 | 5074.16 | 213.2 | 4040.96 | V-S 1 kick, 8,190 ft |
| 8500 | 12.6 | 17.1 | 5569.2 | 7558.2 | 13.1 | 5790.2 | 221 | 4719.2 | Resistivity / d-exponent |
| 9020 | 13.4 | 17.4 | 6285.14 | 8161.3 | 13.9 | 6519.66 | 234.52 | 5383.14 | RFT, V-S 2 and Treviño Heirs 1 |
| 9560 | 14 | 17.6 | 6959.68 | 8749.31 | 14.5 | 7208.24 | 248.56 | 6003.68 | RFT, V-S 2 and Treviño Heirs 1 |
| 9930 | 14.3 | 17.7 | 7383.95 | 9139.57 | 14.8 | 7642.13 | 258.18 | 6390.95 | RFT, V-S 2 and Treviño Heirs 1 |
| 10300 | 14.4 | 17.8 | 7712.64 | 9533.68 | 14.9 | 7980.44 | 267.8 | 6682.64 | Extrapolated shale trend |
| Frio 6100 sand, depleted |   |   |   |   |   |   |   |   |   |
| 6110 | 6.4 | 13.1 | 2033.41 | 4162.13 | 9.5 | 3018.34 | 984.932 | 1422.41 | Mud weight is what the shale around it needs |
| Mud weight at the depths the rig works to (weight in the hole before drilling past the depth) |   |   |   |   |   |   |   |   |   |
| TVD RKB, ft | Pore pressure, ppg | Fracture gradient, ppg | Mud weight, ppg | Hydrostatic, psi | Margin under fracture gradient, ppg |   |   |   |   |
| 104 | 8.5 | 11.8 | 9 | 48.672 | 2.8 |   |   |   |   |
| 1000 | 8.5 | 12.8 | 9 | 468 | 3.8 |   |   |   |   |
| 1850 | 8.6 | 13.85 | 9.1 | 875.42 | 4.75 |   |   |   |   |
| 3000 | 8.7 | 14.6 | 9.2 | 1435.2 | 5.4 |   |   |   |   |
| 4000 | 8.8 | 15 | 9.3 | 1934.4 | 5.7 |   |   |   |   |
| 5000 | 8.9 | 15.3 | 9.4 | 2444 | 5.9 |   |   |   |   |
| 6000 | 8.9887 | 15.6662 | 9.5 | 2964 | 6.1662 |   |   |   |   |
| 6110 | 9 | 15.7286 | 9.5 | 3018.34 | 6.2286 |   |   |   |   |
| 7000 | 9.1456 | 16.0456 | 9.7 | 3530.8 | 6.3456 |   |   |   |   |
| 7560 | 9.4 | 16.2 | 9.9 | 3891.89 | 6.3 |   |   |   |   |
| 7700 | 9.5167 | 16.3167 | 10.1 | 4044.04 | 6.2167 |   |   |   |   |
| 7850 | 9.7 | 16.45 | 10.2 | 4163.64 | 6.25 |   |   |   |   |
| 7860 | 9.72 | 16.46 | 10.3 | 4209.82 | 6.16 |   |   |   |   |
| 7900 | 9.8 | 16.5 | 10.3 | 4231.24 | 6.2 |   |   |   |   |
| 8000 | 10.3 | 16.6 | 10.8 | 4492.8 | 5.8 |   |   |   |   |
| 8100 | 10.85 | 16.7 | 11.4 | 4801.68 | 5.3 |   |   |   |   |
| 8200 | 11.4 | 16.8 | 11.9 | 5074.16 | 4.9 |   |   |   |   |
| 8300 | 11.8 | 16.9 | 12.3 | 5308.68 | 4.6 |   |   |   |   |
| 8400 | 12.2 | 17 | 12.7 | 5547.36 | 4.3 |   |   |   |   |
| 8500 | 12.6 | 17.1 | 13.1 | 5790.2 | 4 |   |   |   |   |
| 8750 | 12.9846 | 17.2442 | 13.5 | 6142.5 | 3.7442 |   |   |   |   |
| 9020 | 13.4 | 17.4 | 13.9 | 6519.66 | 3.5 |   |   |   |   |
| 9300 | 13.7111 | 17.5037 | 14.3 | 6915.48 | 3.2037 |   |   |   |   |
| 9560 | 14 | 17.6 | 14.5 | 7208.24 | 3.1 |   |   |   |   |
| 9930 | 14.3 | 17.7 | 14.8 | 7642.13 | 2.9 |   |   |   |   |
| 10300 | 14.4 | 17.8 | 14.9 | 7980.44 | 2.9 |   |   |   |   |

(1 chart on this sheet)

**Sheet: Seats and kick**

| Casing seats and kick tolerance |   |   |   |   |
|---|---|---|---|---|
| Kick tolerance: gas at 0.1 psi/ft fills the drill pipe annulus below the shoe, pore pressure = mud weight at section TD, volume taken back to bottom hole by Boyle's law. |   |   |   |   |
| Surface casing against the GAU letter | Value | Unit | Check | Note |
| GAU depth, RKB | 1724 | ft RKB |   | Letter is from ground; add 24 ft |
| Shallowest allowed shoe | 1774 | ft RKB |   | GAU + 50 ft |
| Deepest allowed shoe without District approval | 1924 | ft RKB |   | GAU + 200 ft |
| Planned shoe | 1850 | ft RKB | PASS |   |
| Planned shoe, below ground level | 1826 | ft GL |   | This is the number for the W-1 |
| Shoe below protected depth | 126 | ft |   |   |
| Intermediate casing seat | Value | Unit | Check | Note |
| Shale above the shoe below the last sand | 320 | ft | PASS | Base of basal Frio sand 7,530 ft |
| Shoe below V-10 marker | 60 | ft |   |   |
| Shoe above top geopressure | 50 | ft | PASS |   |
| Kick tolerance | 9-5/8 in. shoe | 7 in. shoe | Unit | Note |
| Shoe depth | 1850 | 7850 | ft |   |
| Section TD | 7850 | 10300 | ft |   |
| Pore pressure at section TD | 9.7 | 14.4 | ppg |   |
| Planned mud weight at section TD (highest in section) | 10.2 | 14.9 | ppg |   |
| Fracture gradient at shoe | 13.85 | 16.45 | ppg | Offset leak-offs 13.5 to 13.9 at 9-5/8; 16.4 to 16.5 at 7 in. set below 7,800 ft |
| Fracture gradient over mud weight | 3.65 | 1.55 | ppg | Rule: at least 1.0 |
| Check | PASS | PASS |   |   |
| Maximum shut-in casing pressure with clean mud (MAASP) | 351.13 | 632.71 | psi |   |
| Gas height that breaks the shoe | 815.822 | 937.626 | ft |   |
| Height is less than open hole | OK | OK |   | Gas column fits below the shoe, so the sum is valid |
| Annulus, hole x drill pipe | 0.0547 | 0.0245 | bbl/ft |   |
| Gas volume at the shoe | 44.6289 | 23.0131 | bbl |   |
| Pressure at shoe at breakdown | 1332.37 | 6714.89 | psi |   |
| Bottom hole pressure | 4163.64 | 7980.44 | psi |   |
| KICK TOLERANCE, bottom hole volume | 14.2813 | 19.3637 | bbl | Rule: at least 10 bbl |
| Check | PASS | PASS |   |   |
| Shoe strength needed for 10 bbl | 12.9363 | 15.7367 | ppg | Solved from the lines above |
| LOWEST ACCEPTABLE SHOE TEST | 13 | 15.9 | ppg | Greater of the 10 bbl strength and mud weight + 1.0 |
| Mud weight in the hole for the shoe test (10 ft of new hole) | 9.1 | 10.3 | ppg |   |
| Surface pressure at the lowest acceptable test | 375.18 | 2285.92 | psi |   |
| Surface pressure at predicted fracture gradient | 456.95 | 2510.43 | psi | Offsets saw 440 to 490 psi at 9-5/8 and 2,430 to 2,590 psi at 7 in. |
| Frio 6100 sand as the weak point in the 8-3/4 in. section |   |   |   |   |
| Gas height that breaks the Frio 6100 sand | 2140.77 | ft |   | Compare with hole below the sand |
| Open hole below the sand | 1740 | ft | OK | OK = gas cannot be tall enough to break the sand before it passes; the 9-5/8 in. shoe controls |
| What if: surface shoe depth, ft RKB (7 in. as planned) | Below ground, ft | Fracture gradient, ppg | Kick tolerance, bbl | GAU window |
| 1774 | 1750 | 13.774 | 12.788 | PASS |
| 1800 | 1776 | 13.8 | 13.2864 | PASS |
| 1850 | 1826 | 13.85 | 14.2813 | PASS |
| 1900 | 1876 | 13.9 | 15.3252 | PASS |
| 1924 | 1900 | 13.924 | 15.844 | PASS |
| What if: 7 in. shoe depth, ft RKB | Mud weight at casing point, ppg | Kick tolerance at 9-5/8 shoe, bbl | Margin at 7 in. shoe, ppg | Kick tolerance at 7 in. shoe, bbl |
| 7700 | 10.1 | 15.2913 | 1.4167 | 16.8901 |
| 7800 | 10.1 | 15.0952 | 1.5 | 18.4448 |
| 7850 | 10.2 | 14.2813 | 1.55 | 19.3637 |
| 7900 | 10.3 | 13.505 | 1.6 | 20.3053 |
| 8000 | 10.8 | 10.3119 | 1.7 | 22.2581 |

**Sheet: Casing**

| Casing design |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Loads per design basis section 2. Candidates run lightest weight first, then lowest grade; the first line that passes everything is the string. Changing a depth can change the pick. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Load |   |   |   |   | Surface | Intermed. | Product. | How it is figured |   |   |   |   |   |   |   |
| Setting depth, ft |   |   |   |   | 1850 | 7850 | 10300 | Inputs |   |   |   |   |   |   |   |
| Mud weight at casing point, ppg |   |   |   |   | 9.1 | 10.2 | 14.9 | Pore pressure + 0.5, rounded up |   |   |   |   |   |   |   |
| Highest pore pressure in next section, psi |   |   |   |   | 3959.54 | 7712.64 | n/a | At next section TD |   |   |   |   |   |   |   |
| Gas column to surface from that pressure, psi |   |   |   |   | 3174.54 | 6682.64 | n/a | 0.1 psi/ft gas |   |   |   |   |   |   |   |
| Gas column to surface from shoe at fracture, psi |   |   |   |   | 1147.37 | n/a | n/a | Surface string only; no credit taken on the 7 in. |   |   |   |   |   |   |   |
| BURST LOAD at surface, psi |   |   |   |   | 1147.37 | 6682.64 | 9500 | Surface: the lesser. Intermediate: full gas column. Production: maximum treating pressure |   |   |   |   |   |   |   |
| Collapse at the shoe, psi |   |   |   |   | 875.42 | 1122.55 | 7980.44 | Surface and production: empty. Intermediate: next mud below half depth |   |   |   |   |   |   |   |
| Collapse at half depth, psi |   |   |   |   | n/a | 2081.82 | n/a | Intermediate: at the fluid level, nothing inside |   |   |   |   |   |   |   |
| COLLAPSE LOAD, psi |   |   |   |   | 875.42 | 2081.82 | 7980.44 | Greatest net |   |   |   |   |   |   |   |
| Pressure test before drill-out, psi |   |   |   |   | 1000 | 6700 | n/a | Intermediate: burst load rounded up to 100 psi. Production: tested by the completion |   |   |   |   |   |   |   |
| Footage to order, ft |   |   |   |   | 1905.5 | 8085.5 | 10609 | Depth + 3% |   |   |   |   |   |   |   |
| Next bit to pass drift, in. |   |   |   |   | 8.75 | 6.125 | n/a | None below the 4-1/2 in. |   |   |   |   |   |   |   |
| Line | Size, in. | Wt, lb/ft | Grade | Conn. | Footage | ID, in. | Drift, in. | Burst, psi | Collapse, psi | Body yield, klb | Joint, klb | DF burst | DF collapse | DF tension | Drift passes bit |
| Surface, 9-5/8 in. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 9-5/8 | 36 | J-55 | STC | 2092 | 8.921 | 8.765 | 3520 | 2020 | 564 | 394 | 3.0679 | 2.3075 | 5.9159 | OK |
| 2 | 9-5/8 | 40 | N-80 | LTC | 2051 | 8.835 | 8.679 | 5750 | 3090 | 916 | 737 | 5.0115 | 3.5297 | 9.9595 | FAIL |
| Intermediate, 7 in. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 | 7 | 23 | N-80 | LTC | 8430 | 6.366 | 6.241 | 6340 | 3830 | 532 | 442 | 0.9487 | 1.8397 | 2.4481 | OK |
| 4 | 7 | 26 | N-80 | LTC | 8304 | 6.276 | 6.151 | 7240 | 5410 | 604 | 519 | 1.0834 | 2.5987 | 2.5429 | OK |
| 5 | 7 | 26 | P-110 | LTC | 8517 | 6.276 | 6.151 | 9950 | 6230 | 830 | 693 | 1.4889 | 2.9926 | 3.3954 | OK |
| 6 | 7 | 29 | N-80 | LTC | 8180 | 6.184 | 6.059 | 8160 | 7030 | 676 | 597 | 1.2211 | 3.3769 | 2.6224 | FAIL |
| Production, 4-1/2 in. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| 7 | 4-1/2 | 11.6 | N-80 | LTC | 10990 | 4 | 3.875 | 7780 | 6350 | 267 | 223 | 0.8189 | 0.7957 | 1.8664 | n/a |
| 8 | 4-1/2 | 11.6 | P-110 | LTC | 10820 | 4 | 3.875 | 10690 | 7580 | 367 | 279 | 1.1253 | 0.9498 | 2.3351 | n/a |
| 9 | 4-1/2 | 13.5 | P-110 | LTC | 10862 | 3.92 | 3.795 | 12410 | 10680 | 422 | 338 | 1.3063 | 1.3383 | 2.4308 | n/a |
| 10 | 4-1/2 | 15.1 | P-110 | LTC | 10735 | 3.826 | 3.701 | 14420 | 14350 | 485 | 406 | 1.5179 | 1.7981 | 2.6104 | n/a |
| Line 11 (9-5/8 in. used, 704 ft) is left out: structural use only, no rating. Ratings are API minimums from the LVO list of 8/12/2026. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Selected string |   |   |   |   | Surface | Intermed. | Product. |   |   |   |   |   |   |   |   |
| Line on LVO list |   |   |   |   | 1 | 5 | 9 |   |   |   |   |   |   |   |   |
| Weight, lb/ft |   |   |   |   | 36 | 26 | 13.5 |   |   |   |   |   |   |   |   |
| Grade |   |   |   |   | J-55 | P-110 | P-110 |   |   |   |   |   |   |   |   |
| Connection |   |   |   |   | STC | LTC | LTC |   |   |   |   |   |   |   |   |
| ID, in. |   |   |   |   | 8.921 | 6.276 | 3.92 |   |   |   |   |   |   |   |   |
| Burst, psi |   |   |   |   | 3520 | 9950 | 12410 |   |   |   |   |   |   |   |   |
| Collapse, psi |   |   |   |   | 2020 | 6230 | 10680 |   |   |   |   |   |   |   |   |
| Joint strength, klb |   |   |   |   | 394 | 693 | 338 |   |   |   |   |   |   |   |   |
| DF burst |   |   |   |   | 3.0679 | 1.4889 | 1.3063 |   |   |   |   |   |   |   |   |
| DF collapse |   |   |   |   | 2.3075 | 2.9926 | 1.3383 |   |   |   |   |   |   |   |   |
| DF tension |   |   |   |   | 5.9159 | 3.3954 | 2.4308 |   |   |   |   |   |   |   |   |
| Footage on hand, ft |   |   |   |   | 2092 | 8517 | 10862 |   |   |   |   |   |   |   |   |
| OD, in. |   |   |   |   | 9.625 | 7 | 4.5 |   |   |   |   |   |   |   |   |
| Weight in air, klb |   |   |   |   | 66.6 | 204.1 | 139.05 |   |   |   |   |   |   |   |   |
| Weight in mud, klb |   |   |   |   | 57.3472 | 172.316 | 107.419 |   |   |   |   |   |   |   |   |
| Maximum pull (joint strength / 1.8), klb |   |   |   |   | 218 | 385 | 187 |   |   |   |   |   |   |   |   |
| 80% of burst, psi |   |   |   |   | 2816 | 7960 | 9928 |   |   |   |   |   |   |   |   |
| Slip weight, water inside 4-1/2 in., klb |   |   |   |   |   |   | 66.4959 |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: Cement**

| Cement volumes and timing |   |   |   |   |
|---|---|---|---|---|
| Capacities in cu ft/ft = (D1^2 - D2^2) x 0.005454. Sacks rounded up to 5. The 7 in. and 4-1/2 in. jobs switch to caliper + 15% when a caliper is entered on Inputs. |   |   |   |   |
|   | 9-5/8 in. | 7 in. | 4-1/2 in. | Note |
| Depths |   |   |   |   |
| Shoe, ft | 1850 | 7850 | 10300 |   |
| Float collar, ft | 1770 | 7770 | 10220 | 80 ft shoe track |
| Previous casing shoe, ft | 104 | 1850 | 7850 |   |
| Top of cement required, ft (no deeper than) | 24 | 4690 | 7350 | Surface: ground level. 7 in.: 600 ft above Frio 5300. 4-1/2 in.: 500 ft inside 7 in. |
| Top of cement planned, ft | 24 | 4600 | 7350 |   |
| Check | PASS | PASS | PASS |   |
| Top of tail, ft | 1450 | 7000 | n/a | 4-1/2 in. is one slurry |
| Critical cement needed above the shoe, ft | 370 | n/a | n/a | 20% of the string, 300 to 1,000 ft |
| Check | PASS | n/a | n/a | Tail covers the critical zone |
| Temperature |   |   |   |   |
| Static temperature at shoe, degF | 110.225 | 221.225 | 266.55 | Figured from RKB (0.4 degF high, ignored) |
| Static temperature at top of tail (hottest lead), degF | 102.825 | 205.5 | n/a |   |
| Silica needed? | no | no | YES |   |
| Lead within blend limit | PASS | PASS | n/a | L-128 is good to 180 degF and fails here, so the 7 in. lead is L-126 |
| Tail within blend limit | PASS | PASS | PASS |   |
| Slurries |   |   |   |   |
| Lead | L-128 | L-126 | n/a |   |
| Density, ppg | 12.8 | 12.6 | n/a |   |
| Yield, cu ft/sk | 1.86 | 1.82 | n/a |   |
| Tail | T-148 | T-164 | T-162S |   |
| Density, ppg | 14.8 | 16.4 | 16.2 |   |
| Yield, cu ft/sk | 1.33 | 1.06 | 1.47 |   |
| Volumes |   |   |   |   |
| Open hole annulus, gauge, cu ft/ft | 0.3132 | 0.1503 | 0.0942 |   |
| Open hole annulus with excess, cu ft/ft | 0.6264 | 0.2029 | 0.1177 | 100% / 35% / 25%, or caliper + 15% |
| Cased annulus, cu ft/ft | 0.7631 | 0.1668 | 0.1044 | Inside previous casing, no excess |
| Casing capacity, cu ft/ft | 0.4341 | 0.2148 | 0.0838 |   |
| Lead in open hole, cu ft | 843.078 | 487.056 | n/a |   |
| Lead in cased annulus, cu ft | 61.0507 | 0 | n/a |   |
| Tail in open hole, cu ft | 250.543 | 172.499 | 288.386 |   |
| Tail in cased annulus, cu ft | 0 | 0 | 52.1898 |   |
| Shoe track, cu ft | 34.7242 | 17.1858 | 6.7047 |   |
| LEAD, sacks | 490 | 270 | 0 |   |
| TAIL, sacks | 215 | 180 | 240 | Offsets: 200 sx; 175 sx; 240 sx in V-S No. 2 |
| Lead slurry, bbl | 162.327 | 87.5218 | 0 |   |
| Tail slurry, bbl | 50.9297 | 33.9828 | 62.8362 |   |
| Displacement to float collar, bbl | 136.835 | 297.292 | 152.553 | Adjust to the tally and the collar depth |
| Mix water, bbl | 148.917 | 80.7857 | 33.1429 |   |
| Total sacks against 1,600 sx location storage | OK | OK | OK |   |
| Cement back to the pit if hole takes half the excess, bbl | 48.6954 | n/a | n/a | Offsets circulated 45 to 70 bbl |
| Rates and time |   |   |   |   |
| Spacer, bbl | 60 | 60 | 40 |   |
| Spacer rate, bbl/min | 6 | 6 | 3 | 4-1/2 in. held to 3 bbl/min to protect the 7 in. shoe (Cement hydrostatics) |
| Spacer contact, min | 10 | 10 | 13.3333 | Rio Plains minimum 10 min |
| Check | PASS | PASS | PASS |   |
| Lead mix rate, bbl/min | 6 | 6 | n/a | Rio Plains limit 8 |
| Tail mix rate, bbl/min | 5 | 5 | 3 | Rio Plains limit 5 at 16 ppg and heavier |
| Displacement rate, bbl/min | 7 | 6 | 3 | Slow to 2 bbl/min for the last 20 bbl |
| Time from first cement to bump, hr | 1.2322 | 1.46 | 1.4188 | Includes 10 min to drop the plug |
| Shortest thickening time in the job, hr | 2.6667 | 4.0833 | 5.3333 |   |
| Check (job + 1 hr) | PASS | PASS | PASS | 1 hr safety is our margin, not in the design basis |
| Wait on cement to 500 psi, hr | 8 | 9 | 11 | Rio Plains, at test temperature |
| Pipe and centralizers |   |   |   |   |
| Average joint, ft | 41.84 | 41.9557 | 41.9382 | LVO tally, footage / joints |
| Joints in the hole | 45 | 188 | 246 |   |
| Joints to send (depth + 3%) | 46 | 193 | 253 |   |

… (1 more rows in the original file)

**Sheet: Cement hydrostatics**

| Cement hydrostatic pressure against the fracture gradient |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| "Planned" = tops as designed. "Gauge hole" = all the excess goes up the annulus. Densities rise down each column, so the end of displacement is the worst moment. |   |   |   |   |   |   |   |   |
| Annulus at end of displacement | 9-5/8 planned | 9-5/8 gauge hole | 7 in. planned | 7 in. gauge hole | 4-1/2 planned | 4-1/2 gauge hole |   |   |
| Mud density, ppg | 0 | 0 | 10.2 | 10.2 | 14.9 | 14.9 |   |   |
| Spacer density, ppg | 0 | 0 | 11.4 | 11.4 | 15.5 | 15.5 |   |   |
| Lead density, ppg | 12.8 | 12.8 | 12.6 | 12.6 | 16.2 | 16.2 |   |   |
| Tail density, ppg | 14.8 | 14.8 | 16.4 | 16.4 | 16.2 | 16.2 |   |   |
| Top of tail, ft | 1450 | 1050 | 7000 | 6702.5 | 7350 | 6797.43 |   |   |
| Top of lead / cement, ft | 24 | 24 | 4600 | 3462.5 | 7350 | 6797.43 |   |   |
| Top of spacer, ft | 24 | 24 | 2359.03 | 1221.53 | 5198.39 | 4645.82 |   |   |
| Depth in open hole, ft | Fracture gradient, ppg | Planned, psi | Planned, ppg | Planned margin, ppg | Gauge hole, ppg | Gauge margin, ppg | Check |   |
| 9-5/8 in. job (cement to ground level) |   |   |   |   |   |   |   |   |
| 500 | 11.8 | 316.826 | 12.1856 | -0.3856 | 12.1856 | -0.3856 | EXCEPTION |   |
| 600 | 12 | 383.386 | 12.288 | -0.288 | 12.288 | -0.288 | EXCEPTION |   |
| 700 | 12.2 | 449.946 | 12.3611 | -0.1611 | 12.3611 | -0.1611 | EXCEPTION |   |
| 800 | 12.4 | 516.506 | 12.416 | -0.016 | 12.416 | -0.016 | EXCEPTION |   |
| 1000 | 12.8 | 649.626 | 12.4928 | 0.3072 | 12.4928 | 0.3072 | PASS |   |
| 1450 | 13.43 | 949.146 | 12.5881 | 0.8419 | 13.1399 | 0.2901 | PASS |   |
| 1500 | 13.5 | 987.626 | 12.6619 | 0.8381 | 13.1952 | 0.3048 | PASS |   |
| 1850 | 13.85 | 1256.99 | 13.0664 | 0.7836 | 13.4988 | 0.3512 | PASS |   |
| 7 in. job |   |   |   |   |   |   |   |   |
| 1850 | 13.85 | 981.24 | 10.2 | 3.65 | 10.6077 | 3.2423 | PASS |   |
| 3000 | 14.6 | 1631.2 | 10.4564 | 4.1436 | 10.9114 | 3.6886 | PASS |   |
| 4000 | 15 | 2224 | 10.6923 | 4.3077 | 11.1948 | 3.8052 | PASS |   |
| 5000 | 15.3 | 2841.76 | 10.9298 | 4.3702 | 11.4758 | 3.8242 | PASS |   |
| 6090 | 15.7 | 3555.92 | 11.2288 | 4.4712 | 11.677 | 4.023 | PASS |   |
| 6110 | 13.1 | 3569.03 | 11.2333 | 1.8667 | 11.6801 | 1.4199 | PASS |   |
| 6160 | 15.8 | 3601.79 | 11.2443 | 4.5557 | 11.6875 | 4.1125 | PASS |   |
| 6870 | 16 | 4066.98 | 11.3844 | 4.6156 | 11.8745 | 4.1255 | PASS |   |
| 7440 | 16.2 | 4527.39 | 11.7023 | 4.4977 | 12.2212 | 3.9788 | PASS |   |
| 7850 | 16.45 | 4877.04 | 11.9477 | 4.5023 | 12.4394 | 4.0106 | PASS |   |
| 4-1/2 in. job |   |   |   |   |   |   |   |   |
| 7850 | 16.45 | 6183.11 | 15.1473 | 1.3027 | 15.2388 | 1.2112 | PASS |   |
| 8200 | 16.8 | 6477.95 | 15.1922 | 1.6078 | 15.2798 | 1.5202 | PASS |   |
| 8500 | 17.1 | 6730.67 | 15.2278 | 1.8722 | 15.3123 | 1.7877 | PASS |   |
| 9020 | 17.4 | 7168.72 | 15.2838 | 2.1162 | 15.3634 | 2.0366 | PASS |   |
| 9560 | 17.6 | 7623.61 | 15.3356 | 2.2644 | 15.4107 | 2.1893 | PASS |   |
| 9930 | 17.7 | 7935.3 | 15.3678 | 2.3322 | 15.4401 | 2.2599 | PASS |   |
| 10300 | 17.8 | 8246.99 | 15.3977 | 2.4023 | 15.4674 | 2.3326 | PASS |   |
| Surface exception: any slurry circulated to ground reads over the 500 ft pick once it is heavier than: |   |   |   |   |   |   | 12.395 | ppg. Lightest blend that sets at this temperature is 12.8. |
| Circulating pressure while placing cement | 7 in., at Frio 6100 | 4-1/2, at 7 in. shoe | 4-1/2, at TD | Note |   |   |   |   |
| Depth, ft | 6110 | 7850 | 10300 |   |   |   |   |   |
| Displacement rate, bbl/min | 6 | 3 | 3 |   |   |   |   |   |
| Outer diameter, in. | 8.75 | 6.276 | 6.125 | 7 in. job uses open hole size all the way (smaller gap, safe side) |   |   |   |   |
| Casing OD, in. | 7 | 4.5 | 4.5 |   |   |   |   |   |
| Annular velocity, ft/min | 224.091 | 161.367 | 178.868 |   |   |   |   |   |
| Mud PV, cP | 14 | 28 | 28 | Conditioned before the job. Offsets 14 and 30 to 34 |   |   |   |   |
| Mud YP, lb/100 sq ft | 9 | 8 | 8 | Conditioned before the job. Offsets 11 and 11 to 12 |   |   |   |   |
| Spacer PV, cP | 20 | 30 | 30 | ASSUMED. Replace with Rio Plains lab rheology |   |   |   |   |
| Spacer YP, lb/100 sq ft | 10 | 8 | 8 | ASSUMED |   |   |   |   |
| Cement PV, cP | 35 | 70 | 70 | ASSUMED |   |   |   |   |
| Cement YP, lb/100 sq ft | 15 | 10 | 10 | ASSUMED |   |   |   |   |
| Friction in mud, psi/ft | 0.0428 | 0.0464 | 0.0562 | Bingham, laminar, slot approximation |   |   |   |   |
| Friction in spacer, psi/ft | 0.053 | 0.0481 | 0.0585 |   |   |   |   |   |
| Friction in cement, psi/ft | 0.0855 | 0.0878 | 0.1098 |   |   |   |   |   |
| Friction above the depth, psi | 348.792 | 388.607 | 657.606 |   |   |   |   |   |
| Static pressure, psi | 3569.03 | 6183.11 | 8246.99 |   |   |   |   |   |
| Equivalent while pumping, ppg | 12.331 | 16.0993 | 16.6255 |   |   |   |   |   |
| Fracture gradient, ppg | 13.1 | 16.45 | 17.8 |   |   |   |   |   |
| Margin, ppg | 0.769 | 0.3507 | 1.1745 |   |   |   |   |   |

… (3 more rows in the original file)

**Sheet: Hydraulics**

| Pump rate, annular velocity, standpipe pressure and circulating density |   |   |   |   |
|---|---|---|---|---|
| Bingham plastic: the greater of laminar and turbulent friction in each element, at section TD. Estimates for picking liners and nozzles; not a fit to measured pressures. |   |   |   |   |
|   | 12-1/4 in. | 8-3/4 in. | 6-1/8 in. | Note |
| Section TD, ft | 1850 | 7850 | 10300 |   |
| Mud weight at section TD, ppg | 9.1 | 10.2 | 14.9 |   |
| PV, cP | 9 | 14 | 34 | V-S No. 2 at the same depths |
| YP, lb/100 sq ft | 15 | 11 | 12 | V-S No. 2 at the same depths |
| Flow rate, gpm | 640 | 470 | 210 | 12-1/4 and 8-3/4 as V-S No. 2. 6-1/8 cut from its 230 to 235 gpm to keep standpipe pressure down |
| Hole size, in. | 12.25 | 8.75 | 6.125 |   |
| Drill pipe OD, in. | 4.5 | 4.5 | 3.5 |   |
| Annular velocity around drill pipe, ft/min | 120.839 | 204.567 | 203.72 |   |
| Minimum, ft/min | 100 | 150 | 180 | Design basis section 6 |
| Check | PASS | PASS | PASS |   |
| Flow rate at the minimum velocity, gpm | 529.631 | 344.63 | 185.549 |   |
| Drill pipe ID, in. | 3.826 | 3.826 | 2.764 | API |
| Heavy weight, ft | 465 | 930 | 465 | 15, 30 and 15 joints at 31 ft |
| Heavy weight ID, in. | 2.75 | 2.75 | 2.0625 | Assumed standard ID; confirm with Nueces |
| Drill collars, ft | 372 | 279 | 558 | 12 (6 of each size), 9 and 18 collars at 31 ft |
| Drill collar ID, in. (smallest) | 2.25 | 2.25 | 2.25 | Rig 14 inventory |
| Drill collar OD, in. (largest) | 8 | 6.5 | 4.75 | Rig 14 inventory |
| Drill pipe, ft | 1013 | 6641 | 9277 | Rig has 8,600 ft of 4-1/2 in. and 10,900 ft of 3-1/2 in. |
| Drill pipe bore, psi | 148.095 | 688.116 | 1824.14 |   |
| Heavy weight and collar bore, psi | 1003.37 | 822.427 | 658.872 |   |
| Nozzle area, sq in. | 0.589 | 0.75 | 0.46 | 3 x 16; V-S No. 2 PDC areas |
| Bit, psi | 989.512 | 368.913 | 285.996 |   |
| Motor and surface lines, psi | 100 | 500 | 400 | Assumed: 100 psi lines, 400 and 300 psi motor |
| Previous casing ID, in. | 15.25 | 8.921 | 6.276 |   |
| Previous shoe, ft | 104 | 1850 | 7850 |   |
| Annulus inside casing, psi | 0.7356 | 27.303 | 279.15 |   |
| Annulus, open hole, psi | 20.8392 | 105.455 | 179.492 | Heavy weight taken as drill pipe OD |
| STANDPIPE PRESSURE, psi | 2262.55 | 2512.21 | 3627.65 |   |
| Liner, in. | 6 | 6 | 4.5 | Change liners while nippling up on the 7 in. |
| Liner pressure rating, psi | 3225 | 3225 | 5000 | Rig 14 inventory |
| Output per pump at 130 spm, gpm | 454 | 454 | 255 | Rig 14 inventory, 95% efficiency |
| Pumps needed | 2 | 2 | 1 |   |
| Strokes per minute, each of two pumps | 91.63 | 67.2907 | 53.5294 |   |
| Pressure, share of liner rating | 0.7016 | 0.779 | 0.7255 |   |
| Check (under 90%) | PASS | PASS | PASS |   |
| Equivalent density at previous shoe, ppg | n/a | 10.4838 | 15.5839 |   |
| Equivalent density at section TD, ppg | 9.3243 | 10.5252 | 15.7563 | Clean hole, no cuttings |
| Margin at previous shoe, ppg | n/a | 3.3662 | 0.8661 |   |
| Equivalent density at the Frio 6100 with section TD mud, ppg | n/a | 10.5216 | n/a | Fracture gradient 13.1 |
| Depletion in the T sand that would bring losses at this density, psi | n/a | n/a | 1003.64 | Takes fracture gradient down 1 ppg per 1 ppg of depletion, the ratio in the Frio 6100 picks (9.0 to 6.4; 15.7 to 13.1) |
| Weight on bit and pull |   |   |   |   |
| Highest planned bit weight, klb | 25 | 18 | 15 |   |
| Drill collar weight in air, klb | 46.314 | 27.621 | 26.1144 |   |
| Available weight at 85%, in mud, klb | 33.8976 | 19.8218 | 17.1478 |   |
| Check | PASS | PASS | PASS |   |
| String weight in mud at TD, klb | 70.7754 | 148.585 | 124.579 | Nominal pipe weights |
| Drill pipe tensile, premium S-135, klb | 468.297 | 468.297 | 381.87 | 80% wall remaining |
| Overpull to 80% of tensile, klb | 303.862 | 226.052 | 180.917 |   |
| Oil-base mud and barite for the 6-1/8 in. hole |   |   |   |   |
| Surface volume to run, bbl |   |   | 300 | Assumed; rig tanks hold 850 bbl |
| Hole volume inside 7 in., bbl |   |   | 300.366 |   |
| New hole with 10% washout, bbl |   |   | 98.217 |   |
| Volume needed at TD, bbl |   |   | 698.583 | Pipe displacement ignored |
| Volume to order at starting weight, bbl |   |   | 650 | Grows as barite goes in |
| Starting weight, ppg |   |   | 10.3 |   |
| Barite to reach section TD weight, sacks of 100 lb |   |   | 2186.72 | 35 ppg barite |
| Volume after weighting up, bbl |   |   | 798.756 | Covers volume at TD plus losses on cuttings |

… (2 more rows in the original file)

**Sheet: Wellhead and BOP**

| Pressure ratings and tests |   |   |   |
|---|---|---|---|
| Design basis section 5: equipment must exceed a full gas column from the highest pore pressure in the section. Rams and manifold tested to that, rounded up to 500 psi. |   |   |   |
|   | 8-3/4 in. hole on 9-5/8 in. | 6-1/8 in. hole on 7 in. | Note |
| Highest pore pressure in section, psi | 3959.54 | 7712.64 |   |
| Gas column to surface, psi | 3174.54 | 6682.64 |   |
| Wellhead working pressure below the stack, psi | 5000 | 10000 | 9-5/8 in. x 11 in. 5M head; 11 in. 5M x 11 in. 10M spool |
| Rams and choke manifold working pressure, psi | 10000 | 10000 | Rig 14 inventory |
| Check | PASS | PASS |   |
| Annular working pressure, psi | 5000 | 5000 | Below the gas column in the 6-1/8 in. hole: close rams, not the annular, above this |
| Rams, manifold and valves, low test, psi | 250 | 250 |   |
| Rams, manifold and valves, high test, psi | 3500 | 7000 |   |
| Annular, high test, psi | 3500 | 3500 | Same, but not over 70% of rating |
| High test within wellhead rating | PASS | PASS |   |
| Casing test before drill-out, psi | 1000 | 6700 | 30 minutes |
| Casing test within 80% of burst | PASS | PASS |   |
| Can the rig pumps reach the high test on the liners fitted? | NO, test unit | NO, test unit | 6 in. liners are rated 3,225 psi and 4-1/2 in. liners 5,000 psi. Bring a test unit or a Rio Plains pump (10,000 psi) |
| 4-1/2 in. treating pressure against 10M tubing head | n/a | PASS | Completion load |

**Sheet: Days**

| Days against depth |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|
| V-S No. 2 time less its trouble, with drilling time scaled to our footage. Same bits, casing points and oil-base mud. No contingency. |   |   |   |   |   |   |   |   |
| Activity | V-S No. 2, days | Trouble in it, days | V-S No. 2 footage | Our footage | Trouble-free days | Cum. days | Depth at end, ft | Date at end |
| Spud, drill 12-1/4 in. | 1.2 | 0 | 1746 | 1746 | 1.2 | 1.2 | 1850 | 2026-10-06 04:48 |
| Run and cement 9-5/8 in., WOC, nipple up, test | 2.3 | 0 |   |   | 2.3 | 3.5 | 1850 | 2026-10-08 12:00 |
| Drill 8-3/4 in., one bit | 5.8 | 0.4 | 6055 | 6000 | 5.3509 | 8.8509 | 7850 | 2026-10-13 20:25 |
| Condition, log, run and cement 7 in., WOC, nipple up, test | 3.2 | 0 |   |   | 3.2 | 12.0509 | 7850 | 2026-10-17 01:13 |
| Drill 6-1/8 in., two bits | 6.9 | 0 | 2335 | 2450 | 7.2398 | 19.2908 | 10300 | 2026-10-24 06:58 |
| Condition, log, pressures, sidewall cores | 2.1 | 0 |   |   | 2.1 | 21.3908 | 10300 | 2026-10-26 09:22 |
| Run and cement 4-1/2 in., nipple down, release rig | 2 | 0 |   |   | 2 | 23.3908 | 10300 | 2026-10-28 09:22 |
| Total | 23.5 | 0.4 |   |   | 23.3908 |   |   |   |
| Spud date (time taken from midnight) | 2026-10-05 |   |   |   |   |   |   |   |
| Offsets, days | V-S No. 1 | V-S No. 2 | Treviño Heirs No. 1 |   |   |   |   |   |
| Total spud to rig release | 37.4 | 23.5 | 29 |   |   |   |   |   |
| Trouble | 4.8 | 0.4 | 5.9 |   |   |   |   |   |
| Trouble-free | 32.6 | 23.1 | 23.1 |   |   |   |   |   |
| Mud below the 7 in.: how each did |   |   |   |   |   |   |   |   |
|   | V-S No. 1 water-base | V-S No. 2 oil-base | Treviño Heirs No. 1 water-base |   |   |   |   |   |
| 6-1/8 in. footage | 2638 | 2335 | 2588 |   |   |   |   |   |
| Days drilling 6-1/8 in., including trips and trouble | 13.6 | 6.9 | 10.4 |   |   |   |   |   |
| Days lost to trouble in the section | 4.3 | 0 | 5 |   |   |   |   |   |
| Feet per day, all in | 193.971 | 338.406 | 248.846 |   |   |   |   |   |
| Feet per day, trouble taken out | 283.656 | 338.406 | 479.259 | Treviño Heirs is quick on paper once its 5 days are removed, but the mud caused those 5 days. |   |   |   |   |

## VS3\_Drilling\_Program.docx

[Open the file](output/VS3_Drilling_Program.docx) · Word document, 715 KB

Loma Vieja Operating, LLC \| Hidalgo County, Texas \| Nueces Strip Rig 14 \| Rev 0, August 20, 2026

#### 1. Well summary

| **Well**              | Vertical Vicksburg gas well, Cerro Bayo field. T.M. RR Co. Survey, Sec. 214. 1,320 ft FNL, 990 ft FEL of the unit. 26.5518 N, 98.2147 W (NAD 83) |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| **Elevations**        | Ground 171 ft, RKB 195 ft. **All depths are ft TVD from RKB unless marked "below ground"**                                                       |
| **TD and targets**    | 10,300 ft. Vicksburg S (9,560 ft) and T (9,930 ft); Vicksburg R (9,020 ft) secondary. Stay within 150 ft of surface location at the T sand       |
| **Spud and duration** | Monday, October 5, 2026. 23.4 trouble-free days to rig release, October 28                                                                       |
| **Groundwater**       | GAU letter 418276: protect to 1,700 ft below ground, which is 1,724 ft RKB                                                                       |
| **Pressures**         | Normal to 7,900 ft, then 9.8 to 14.4 ppg at TD. Frio 6100 sand (6,110 to 6,150 ft) is depleted to 6.4 ppg                                        |
| **Temperature**       | 267 degF static at TD. CO2 2.5 mol%, no H2S measured in the field                                                                                |

|                                     | **Surface**                          | **Intermediate**                                                  | **Production**                    |
|-------------------------------------|--------------------------------------|-------------------------------------------------------------------|-----------------------------------|
| **Hole**                            | 12-1/4 in.                           | 8-3/4 in.                                                         | 6-1/8 in.                         |
| **Casing**                          | 9-5/8 in. 36 lb/ft J-55 STC          | 7 in. 26 lb/ft P-110 LTC                                          | 4-1/2 in. 13.5 lb/ft P-110 LTC    |
| **Setting depth**                   | **1,850 ft (1,826 ft below ground)** | **7,850 ft (V-10 marker + 60 ft)**                                | **10,300 ft**                     |
| **Mud**                             | Gel/lime spud mud, 9.0 to 9.1 ppg    | Low-solids PHPA, then dispersed with sized CaCO3, 9.1 to 10.2 ppg | Diesel oil-base, 10.3 to 14.9 ppg |
| **Cement**                          | 490 sx L-128 + 215 sx T-148          | 270 sx L-126 + 180 sx T-164                                       | 240 sx T-162S (silica)            |
| **Top of cement**                   | Ground level                         | 4,600 ft                                                          | 7,350 ft                          |
| **Casing test before drill-out**    | 1,000 psi                            | 6,700 psi (test pump)                                             | By the completion crew            |
| **Lowest acceptable shoe test**     | 13.0 ppg (13.9 expected)             | 15.9 ppg (16.5 expected)                                          | None                              |
| **Kick tolerance at the shoe**      | 14.3 bbl                             | 19.4 bbl                                                          | None                              |
| **Ram / annular test in next hole** | 3,500 / 3,500 psi (test pump)        | 7,000 / 3,500 psi (test pump)                                     | None                              |

**What matters most on this well**

- **Set the 7 in. at V-10 + 60 ft.** V-S No. 1 set it at 7,512 ft, in the basal Frio. It took a 14 bbl kick at 8,190 ft and later lost mud to the open basal Frio sand.

- **Have the weight in the hole first.** Pore pressure climbs from 9.8 to 12.6 ppg between 7,900 and 8,500 ft (Section 2.3).

- **Keep pipe moving across 6,110 to 6,150 ft.** The overbalance on the Frio 6100 sand reaches 1,200 psi.

- **The annular is a 5M.** Above 3,500 psi, close pipe rams. The gas column from TD is 6,683 psi.

- **Pump the 4-1/2 in. cement at 3 bbl/min or less.** Faster than that could break down the 7 in. shoe.

**Contents**

[1. Well summary 1](#well-summary)

[2. Well data, tops and pressures 3](#well-data-tops-and-pressures)

[3. Casing design 5](#casing-design)

[4. Mud below the 7 in.: run oil-base 6](#mud-below-the-7-in.-run-oil-base)

[5. 12-1/4 in. surface hole, 104 to 1,850 ft 7](#in.-surface-hole-104-to-1850-ft)

[6. 8-3/4 in. intermediate hole, 1,850 to 7,850 ft 9](#in.-intermediate-hole-1850-to-7850-ft)

[7. 6-1/8 in. production hole, 7,850 to 10,300 ft 12](#in.-production-hole-7850-to-10300-ft)

[8. Wellhead and well control 15](#wellhead-and-well-control)

[9. Evaluation program 16](#evaluation-program)

[10. Hazards from the offsets 17](#hazards-from-the-offsets)

[11. Days against depth 18](#days-against-depth)

[12. Before spud 19](#before-spud)

[13. Wellbore schematic 20](#wellbore-schematic)

**Who does what**

| **Company**           | **Role**                             | **Name**          | **Phone** |
|-----------------------|--------------------------------------|-------------------|-----------|
| Loma Vieja Operating  | Operator                             | Darnell Lucas     |           |
| Loma Vieja Operating  | Geologist: casing point, logging, TD | Nadia Taylor      |           |
| Loma Vieja Operating  | Casing, wellhead and float equipment | Kimberly Marshall |           |
| Loma Vieja Operating  | Company man                          |                   |           |
| Nueces Strip Drilling | Rig 14 drilling superintendent       | Mason Delgado     |           |
| Rio Plains Cementing  | Alice district. Ref. RPC-26-0831     |                   |           |
| Mud company           |                                      |                   |           |
| Railroad Commission   | District office                      |                   |           |

**Approval**

|                      | **Name**       | **Signature** | **Date** |
|----------------------|----------------|---------------|----------|
| Prepared, Sabal Palm | Samir Medina   |               |          |
| Reviewed, Sabal Palm | Christine Ross |               |          |
| Approved, Loma Vieja | Darnell Lucas  |               |          |

#### 2. Well data, tops and pressures

##### 2.1 Tops

| **Formation**       | **TVD RKB, ft**    | **Subsea, ft** | **What to expect**                             |
|---------------------|--------------------|----------------|------------------------------------------------|
| Goliad              | surface            | +171           | Loose sand, gravel, caliche                    |
| Fleming             | 1,020              | -825           | Clay and sand. Gumbo, balls bits               |
| Oakville            | 2,340              | -2,145         | Sand, some clay                                |
| Catahoula           | 3,060              | -2,865         | Tuffaceous clay, sand stringers                |
| Frio                | 4,130              | -3,935         | Sand and shale                                 |
| Frio 5300 sand      | 5,290              | -5,095         | Gas, 8.9 ppg. Behind-pipe pay                  |
| **Frio 6100 sand**  | **6,110 to 6,150** | -5,915         | **Depleted, 6.4 ppg. Stuck pipe and seepage**  |
| Frio 6900 sand      | 6,870              | -6,675         | Gas show in V-S No. 2, 9.1 ppg                 |
| Basal Frio sand     | 7,440 to 7,530     | -7,245         | Wet. Loses mud if left open below the 7 in.    |
| Vicksburg shale     | 7,560              | -7,365         | Firm gray shale                                |
| **V-10 marker**     | **7,790**          | -7,595         | **Casing point marker, seen in all 3 offsets** |
| **Top geopressure** | **7,900**          | -7,705         | **Connection gas, d-exponent shift**           |
| Vicksburg R sand    | 9,020              | -8,825         | Gas, 45 ft gross, 13.4 ppg                     |
| Vicksburg S sand    | 9,560              | -9,365         | Gas, 70 ft gross, 14.0 ppg                     |
| Vicksburg T sand    | 9,930 to 10,035    | -9,735         | Gas, 105 ft gross, 14.3 ppg                    |
| Total depth         | 10,300             | -10,105        | Shale, 14.4 ppg                                |

##### 2.2 Offsets used

|                                 | **V-S GU No. 1 (1998)**     | **V-S GU No. 2 (2006)**      | **Treviño Heirs No. 1 (2011)**      |
|---------------------------------|-----------------------------|------------------------------|-------------------------------------|
| **Location from No. 3**         | 2,450 ft NW                 | 1,900 ft E, across the fault | 3,100 ft SSW, our side of the fault |
| **7 in. shoe**                  | 7,512 ft, in the basal Frio | 7,905 ft                     | 7,822 ft                            |
| **Mud below the 7 in.**         | Water-base                  | Diesel oil-base              | Water-base                          |
| **Days / trouble days**         | 37.4 / 4.8                  | 23.5 / 0.4                   | 29.0 / 5.9                          |
| **Shoe tests, 9-5/8 and 7 in.** | 13.8 and 16.2 ppg           | 13.9 and 16.5 ppg            | 13.5 (no leak-off) and 16.4 ppg     |

##### 2.3 Mud weight plan against depth

Mud weight is Nadia Taylor's pore pressure plus 0.5 ppg, rounded up to 0.1 ppg. Pay sands get the same margin as shale. The Frio 6100 sand is drilled with what the shale around it needs.

| **Before drilling past, ft** | **Pore pressure, ppg** | **Mud weight, ppg** | **Fracture gradient, ppg** | **Note**                                   |
|------------------------------|------------------------|---------------------|----------------------------|--------------------------------------------|
| 104                          | 8.5                    | **9.0**             | n/a                        | Spud                                       |
| 1,000                        | 8.5                    | **9.0**             | 12.8                       |                                            |
| 1,850                        | 8.6                    | **9.1**             | 13.9                       | 9-5/8 in. point                            |
| 3,000                        | 8.7                    | **9.2**             | 14.6                       |                                            |
| 4,000                        | 8.8                    | **9.3**             | 15.0                       |                                            |
| 5,000                        | 8.9                    | **9.4**             | 15.3                       |                                            |
| 6,000                        | 9.0                    | **9.5**             | 15.7                       |                                            |
| 6,110                        | 9.0                    | **9.5**             | 15.7                       | Sand itself: 6.4 pore, 13.1 fracture       |
| 7,000                        | 9.1                    | **9.7**             | 16.0                       |                                            |
| 7,560                        | 9.4                    | **9.9**             | 16.2                       |                                            |
| 7,700                        | 9.5                    | **10.1**            | 16.3                       |                                            |
| 7,850                        | 9.7                    | **10.2**            | 16.5                       | 7 in. casing point                         |
| 7,860                        | 9.7                    | **10.3**            | 16.5                       | Oil-base in the hole; shoe test            |
| 7,900                        | 9.8                    | **10.3**            | 16.5                       | Top geopressure                            |
| 8,000                        | 10.3                   | **10.8**            | 16.6                       |                                            |
| 8,100                        | 10.9                   | **11.4**            | 16.7                       |                                            |
| 8,200                        | 11.4                   | **11.9**            | 16.8                       | V-S No. 1 kicked at 8,190 with 10.4 ppg    |
| 8,300                        | 11.8                   | **12.3**            | 16.9                       |                                            |
| 8,400                        | 12.2                   | **12.7**            | 17.0                       |                                            |
| 8,500                        | 12.6                   | **13.1**            | 17.1                       |                                            |
| 8,750                        | 13.0                   | **13.5**            | 17.2                       | Sloughing in Treviño Heirs, 8,600 to 9,100 |
| 9,020                        | 13.4                   | **13.9**            | 17.4                       | Vicksburg R                                |
| 9,300                        | 13.7                   | **14.3**            | 17.5                       |                                            |
| 9,560                        | 14.0                   | **14.5**            | 17.6                       | Vicksburg S                                |
| 9,930                        | 14.3                   | **14.8**            | 17.7                       | Vicksburg T                                |
| 10,300                       | 14.4                   | **14.9**            | 17.8                       | TD                                         |

(picture: Chart of pore pressure, planned mud weight and fracture gradient against depth with casing points)

Figure 1. Pressure window, planned mud weight and offset mud weights. Steps show the weight needed before drilling each interval.

#### 3. Casing design

##### 3.1 Why the shoes are where they are

**9-5/8 in. at 1,850 ft RKB, 1,826 ft below ground.** The GAU protected depth is measured from ground, so it is 1,724 ft RKB. Our rule is at least 50 ft below it, and the Railroad Commission allows 200 ft without District approval. That makes the window **1,774 to 1,924 ft RKB** (1,750 to 1,900 ft below ground). 1,850 ft is the middle, so the shoe can land 75 ft high or low and still comply. V-S No. 2 set at 1,846 ft. **The W-1 figure is 1,826 ft below ground.**

**7 in. at 7,850 ft.** This is 320 ft below the base of the basal Frio sand, 60 ft below V-10 and 50 ft above top geopressure. It puts the whole Frio behind pipe and gives a 16.45 ppg shoe for 14.9 ppg mud. The rig works to the marker: set at V-10 + 60 ft, and not outside 7,800 to 7,900 ft.

**4-1/2 in. at 10,300 ft.** This leaves 265 ft below the T sand for logs and the shoe track.

##### 3.2 Loads and design factors

|                                            | **9-5/8 in.**         | **7 in.**              | **4-1/2 in.**            |
|--------------------------------------------|-----------------------|------------------------|--------------------------|
| **Casing (LVO list line)**                 | 36 lb/ft J-55 STC (1) | 26 lb/ft P-110 LTC (5) | 13.5 lb/ft P-110 LTC (9) |
| **Setting depth, ft**                      | 1,850                 | 7,850                  | 10,300                   |
| **Burst load at surface, psi**             | 1,147                 | 6,683                  | 9,500                    |
| **Rated burst, psi**                       | 3,520                 | 9,950                  | 12,410                   |
| **Burst design factor (min 1.20)**         | **3.07**              | **1.49**               | **1.31**                 |
| **Collapse load, psi**                     | 875                   | 2,082                  | 7,980                    |
| **Rated collapse, psi**                    | 2,020                 | 6,230                  | 10,680                   |
| **Collapse design factor (min 1.125)**     | **2.31**              | **2.99**               | **1.34**                 |
| **Weight in air, klb**                     | 67                    | 204                    | 139                      |
| **Joint strength, klb (below body yield)** | 394                   | 693                    | 338                      |
| **Tension design factor (min 1.80)**       | **5.92**              | **3.40**               | **2.43**                 |
| **Drift / next bit, in.**                  | 8.765 / 8.750         | 6.151 / 6.125          | 3.795 / none             |
| **Footage to send / on hand, ft**          | 1,906 / 2,092         | 8,086 / 8,517          | 10,609 / 10,862          |
| **Pressure test / 80% of burst, psi**      | 1,000 / 2,816         | 6,700 / 7,960          | completion / 9,928       |

- **9-5/8 in. burst:** gas column from the shoe at fracture pressure (1,147 psi), which is less than the column from 9.7 ppg at 7,850 ft (3,175 psi). **Collapse:** empty, 9.1 ppg outside.

- **7 in. burst:** full gas column from 14.4 ppg at 10,300 ft, no credit for shoe breakdown, no backup. **Collapse:** fluid level at 3,925 ft with 14.9 ppg below it, 10.2 ppg outside. The worst point is the fluid level.

- **4-1/2 in. burst:** 9,500 psi treating pressure. **Collapse:** empty, 14.9 ppg outside.

##### 3.3 Pipe on the list that does not work

| **Line** | **Casing**                       | **Why not**                                                                                                             |
|----------|----------------------------------|-------------------------------------------------------------------------------------------------------------------------|
| 2        | 9-5/8 in. 40 lb/ft N-80          | Drift 8.679 in. will not pass an 8-3/4 in. bit; not special drift                                                       |
| 3        | 7 in. 23 lb/ft N-80              | Burst 0.95. The 6,700 psi test is over 80% of rating                                                                    |
| 4        | 7 in. 26 lb/ft N-80              | Burst 1.08. The 6,700 psi test is over 80% of rating                                                                    |
| **6**    | **7 in. 29 lb/ft N-80**          | **Passes burst at 1.22, but drift is 6.059 in. and will not pass a 6-1/8 in. bit.** The test is also over 80% of rating |
| 7, 8     | 4-1/2 in. 11.6 lb/ft N-80, P-110 | Burst 0.82 and 1.13; collapse 0.80 and 0.95                                                                             |
| 10       | 4-1/2 in. 15.1 lb/ft P-110       | Works, but heavier than needed                                                                                          |
| 11       | 9-5/8 in. used, 704 ft           | Structural use only                                                                                                     |

**Keep line 4 (7 in. 26 lb/ft N-80) off location.** It has the same size, weight, drift and coupling as the string we need. Check the grade stencil on every joint.

#### 4. Mud below the 7 in.: run oil-base

Use diesel oil-base mud from the 7 in. shoe to TD. The No. 2 ran it and lost no time in this hole. Both wells on water-base mud did.

| **6-1/8 in. hole**                  | **V-S No. 1, water-base** | **V-S No. 2, oil-base** | **Treviño Heirs, water-base**               |
|-------------------------------------|---------------------------|-------------------------|---------------------------------------------|
| **Footage**                         | 2,638                     | 2,335                   | 2,588                                       |
| **Days to drill, trouble included** | 13.6                      | 6.9                     | 10.4                                        |
| **Feet per day**                    | **194**                   | **338**                 | **249**                                     |
| **Days lost to trouble**            | 4.3 (kick, losses)        | 0                       | 5.0 (tight hole, sloughing)                 |
| **Bits**                            | 4 insert                  | 2 PDC                   | 2 PDC                                       |
| **Cement bond (CBL)**               | No remark                 | Good across pay         | Fair 8,600 to 9,100 ft, washed out to 9 in. |

- **The Treviño Heirs well is the fair comparison.** It used the same PDC bit type and a similar casing depth. Water-base mud let the shale slough from 8,600 to 9,100 ft. The crew packed off twice, reamed four trips and lost 5 days.

- **V-S No. 1 is not a clean test of mud.** It ran insert bits, and its kick and losses came from setting the 7 in. too high.

- **With trouble taken out, Treviño Heirs drilled faster** (479 ft/day against 338). Those 5 days came from the mud, so we do not give it that credit.

- **Washed-out hole hurts the completion.** The S and T will be fractured separately down the 4-1/2 in. and need good cement between them.

- **What oil-base asks of us:** gas dissolves in it, so a kick shows late at surface (Section 8.4). Cuttings and liquid must be hauled, and cement needs the surfactant spacer. Rig 14 is already fitted with drip pans and vacuum.

Water-base mud stays in the two upper holes. No offset needed oil there, and the SP log in the 8-3/4 in. hole needs water-base.

#### 5. 12-1/4 in. surface hole, 104 to 1,850 ft

##### 5.1 Job

Drill through the fresh and usable water sands, case them and cement to ground level. Expect loose sand near surface, then Fleming gumbo from 1,020 ft. Expected time is 1.2 days to drill and 2.3 days for casing, cement, wellhead and BOP.

##### 5.2 Bit and drill string

| **Item**                 | **Detail**                                                                                                                                                                                                                                                                     |
|--------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Bit**                  | 12-1/4 in. mill tooth, IADC 115, three 16/32 in. nozzles (0.589 sq in.). The No. 2 made 1,746 ft at 109 ft/hr with it                                                                                                                                                          |
| **Bottom hole assembly** | Bit; 12-1/4 in. near-bit stabilizer with float; one 8 in. non-magnetic collar; 12-1/8 in. stabilizer; five 8 in. x 2-13/16 in. collars with a second stabilizer at 60 ft; crossover; six 6-1/2 in. collars; 15 joints 4-1/2 in. heavy weight; 4-1/2 in. 16.60 S-135 drill pipe |
| **Weight available**     | 34 klb in mud at 85%, for a 25 klb maximum                                                                                                                                                                                                                                     |

##### 5.3 Parameters and mud

| **Depth, ft** | **Bit weight, klb** | **rpm**    | **Flow, gpm** | **Standpipe, psi** |
|---------------|---------------------|------------|---------------|--------------------|
| 104 to 300    | 5 to 10             | 60 to 80   | Build to 640  | Under 1,500        |
| 300 to 1,850  | 10 to 25            | 120 to 130 | 640           | About 2,300        |

Run both pumps with 6 in. liners at 92 spm each. This gives 121 ft/min against a 100 ft/min minimum. One pump reaches 454 gpm and cannot hold the minimum (530 gpm), so do not drill ahead on one pump.

| **Mud**                              | **Weight, ppg** | **PV, cP** | **YP**   | **Funnel, sec/qt** | **Fluid loss** |
|--------------------------------------|-----------------|------------|----------|--------------------|----------------|
| Gel/lime spud mud to 1,000 ft        | 9.0             | 6 to 10    | 14 to 20 | 40 to 50           | No control     |
| Same, thinned for gumbo, to 1,850 ft | 9.1             | 8 to 10    | 12 to 16 | 36 to 42           | No control     |

##### 5.4 Drilling steps

1.  Pre-spud: check the conductor is at 80 ft below ground and grouted. Fit a valved outlet on the conductor **at ground level** for cement returns. No diverter: no offset saw shallow gas.

2.  Spud at low flow and bit weight until the collars are buried.

3.  Survey at 500, 1,000, 1,500 ft and TD. Limits are in Section 5.5.

4.  From 1,000 ft, pump a soap and nut-plug sweep every 2 joints. If torque falls off or the flow line packs, pick up, thin the mud, hold full flow and spin the bit clean. Do not add bit weight to a balled bit.

5.  Drill to fit the casing tally, with the shoe no more than 5 ft off bottom. **Do not drill below 1,920 ft RKB.**

6.  Sweep, circulate two bottoms-up, short trip to the conductor, circulate again, pull out.

##### 5.5 Surveys, all hole sections

The angle limits alone do not keep the well inside the target. Held one way, 2, 3 and 5 degrees would put it about 560 ft out at the T sand. To stay within 150 ft, the average angle from surface must be under 0.9 degree. Run magnetic surveys (angle and direction) in a non-magnetic collar, and plot position after each one.

| **Interval** | **Survey**                       | **Never exceed** | **Act when**     | **Position limit** |
|--------------|----------------------------------|------------------|------------------|--------------------|
| To 1,850 ft  | Every 500 ft and at casing point | 2 degrees        | Over 1.0 degree  | 25 ft              |
| To 7,850 ft  | Every 500 ft and at casing point | 3 degrees        | Over 1.0 degree  | 75 ft              |
| To 10,300 ft | Every 500 ft and at TD           | 5 degrees        | Over 1.5 degrees | 150 ft at 9,930 ft |

"Act" means cut bit weight by a third, raise rpm, resurvey within 250 ft and call the office with the projected position at 9,930 ft.

##### 5.6 Run and cement 9-5/8 in. casing

**Notify the Railroad Commission District office before running casing.**

1.  Pipe: 46 joints (1,906 ft) of line 1, 36 lb/ft J-55 STC. Float shoe, two joints, float collar at 1,770 ft. Thread-lock the shoe track. Drift every joint to 8.765 in.

2.  Centralizers: bow spring on the shoe joint and every fourth joint to surface, 12 total.

3.  Make up to 3,940 ft-lb. Fill every joint. Do not pull more than 218 klb.

4.  **Land at 1,850 ft. The shoe must be between 1,775 and 1,920 ft RKB.** If it will not go, pull and ream. Do not cement it outside this range; call the office.

5.  Circulate 1.5 casing volumes. Open the ground-level outlet so cement does not stand up to the flow line.

6.  Test lines to 3,000 psi, then pump as below.

**Pump schedule**

| **Stage**         | **Fluid**                                | **ppg** | **bbl** | **bbl/min** | **Minutes** |
|-------------------|------------------------------------------|---------|---------|-------------|-------------|
| Spacer            | Gel/fresh water                          | 10.0    | 60      | 6           | 10          |
| Lead              | 490 sx L-128, 1.86 cu ft/sk, 10.0 gal/sk | 12.8    | 162     | 6           | 27          |
| Tail              | 215 sx T-148, 1.33 cu ft/sk, 6.3 gal/sk  | 14.8    | 51      | 5           | 10          |
| Drop top plug     | Wash lines on top of plug                |         |         |             | 10          |
| Displace          | Spud mud                                 | 9.1     | 116.8   | 7           | 17          |
| Slow to bump      | Spud mud                                 | 9.1     | 20.0    | 2           | 10          |
| **Total pumping** |                                          |         |         |             | **84**      |

| **Volumes, 100% excess in open hole**      | **Length, ft** | **cu ft** |
|--------------------------------------------|----------------|-----------|
| Conductor annulus, 24 to 104 ft, no excess | 80             | 61.1      |
| Lead, 104 to 1,450 ft                      | 1,346          | 843.1     |
| Tail, 1,450 to 1,850 ft                    | 400            | 250.5     |
| Shoe track                                 | 80             | 34.7      |

- Bump with 500 psi over final pressure (static lift is about 360 psi). Hold 5 minutes, check the floats. Do not overdisplace by more than half the shoe track (3 bbl).

- **The critical zone is the bottom 370 ft** (20% of the string). The 400 ft tail covers it. T-148 makes 2,850 psi at 72 hours (1,200 needed) with 0.8 mL free water (6 allowed). L-128 above it makes 410 psi at 24 hours (250 needed).

- **Cement must reach ground.** Expect about 50 bbl back. If it does not, or it falls back, stop and call the District office before any other work. Keep 100 sx of T-148 and 1 in. pipe on location for a top job.

- **Wait at least 8 hours**, until T-148 has 500 psi, before drilling out. Job time is 1.2 hours against 2 hr 40 min thickening.

| **Exception to the design basis.** Cement at 12.8 ppg to ground reads 12.2 ppg at 500 ft, against a fracture pick of 11.8. It is about 10 psi over, and stays over the pick to about 810 ft. Cement must go to ground by rule, and any slurry above 12.4 ppg fails the same check. L-128 is the lightest blend on Rio Plains' sheet suited to this depth. We accept it: all three offsets cemented this string to surface with 45 to 70 bbl back, and the 500 ft pick is regional. If Rio Plains can supply 12.3 ppg or lighter with 250 psi at 24 hours, use it. |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

##### 5.7 Wellhead, BOP and drill-out

1.  Cut the conductor and 9-5/8 in. Weld on the 9-5/8 in. x 11 in. 5M casing head, with the landing base carrying the load. Test the weld to 1,500 psi (under 80% of casing collapse).

2.  Nipple up the stack on the 11 in. 5M x 11 in. 10M double studded adapter and test it (Section 8). Notify the District office first. Install the wear bushing.

3.  Test the casing to 1,000 psi for 30 minutes before drilling out.

4.  Drill the shoe track and 10 ft of new hole. Circulate to an even 9.1 ppg and run the shoe test.

5.  **Shoe test:** expect leak-off at 13.5 to 13.9 ppg, 440 to 490 psi in the offsets. **Lowest acceptable is 13.0 ppg (380 psi with 9.1 ppg mud).** Below that the shoe cannot hold a 10 bbl kick at 7,850 ft. Stop and call; plan on a squeeze.

#### 6. 8-3/4 in. intermediate hole, 1,850 to 7,850 ft

##### 6.1 Job

Drill the Frio in one bit run, cross the depleted Frio 6100 sand without sticking, and set 7 in. in Vicksburg shale before the pressure starts. Expected time is 5.4 days to drill and 3.2 days for logs, casing, cement and wellhead.

##### 6.2 Bit and drill string

| **Item**                 | **Detail**                                                                                                                                                                                                                                                         |
|--------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Bit**                  | 8-3/4 in. PDC, 5 blades, 19 mm cutters, M323, 0.75 sq in. The No. 2 drilled 1,850 to 7,905 ft with one. The 6-blade, 16 mm bit in Treviño Heirs balled above 2,300 ft                                                                                              |
| **Bottom hole assembly** | Bit; 6-3/4 in. straight motor with 8-5/8 in. sleeve and float; 6-1/2 in. non-magnetic collar; 8-5/8 in. stabilizer; **nine** 6-1/2 in. x 2-1/4 in. collars; 6-1/2 in. jars in the heavy weight; 30 joints 4-1/2 in. heavy weight; 4-1/2 in. 16.60 S-135 drill pipe |
| **Why nine collars**     | They give 20 klb in mud, enough for 18 klb. Rig 14 has 18, but more would only add wall contact across the Frio 6100                                                                                                                                               |
| **Overpull**             | 226 klb over string weight to 80% of drill pipe rating at 7,850 ft                                                                                                                                                                                                 |

##### 6.3 Parameters

| **Depth, ft**                | **Bit weight, klb** | **Surface rpm** | **Flow, gpm** | **Standpipe, psi** |
|------------------------------|---------------------|-----------------|---------------|--------------------|
| Shoe to 2,400 (Fleming clay) | 8 to 10             | 120 to 140      | 470           | 1,500 to 1,800     |
| 2,400 to 6,000               | 8 to 18             | 140             | 470           | 1,800 to 2,300     |
| 6,000 to 6,200 (Frio 6100)   | 8 to 12             | 140             | 470           | About 2,300        |
| 6,200 to 7,850               | 10 to 18            | 130 to 140      | 470           | About 2,500        |

Run both pumps with 6 in. liners at 67 spm each, rated 3,225 psi. This gives 205 ft/min. If one pump is down, the other gives 454 gpm and 198 ft/min, still over the 150 ft/min minimum.

##### 6.4 Mud

| **Depth, ft**  | **Weight, ppg** | **PV, cP** | **YP**   | **API fluid loss, mL** | **Type**                         |
|----------------|-----------------|------------|----------|------------------------|----------------------------------|
| 1,850 to 4,000 | 9.1 to 9.3      | 8 to 10    | 8 to 10  | 12 or less             | Low-solids PHPA                  |
| 4,000 to 5,800 | 9.3 to 9.5      | 9 to 12    | 8 to 10  | 8 or less              | Low-solids PHPA                  |
| 5,800 to 6,200 | 9.5 to 9.6      | 10 to 13   | 9 to 11  | **6 or less**          | Same, **20 ppb sized CaCO3**     |
| 6,200 to 7,560 | 9.6 to 9.9      | 11 to 14   | 9 to 11  | 6 or less              | Convert to dispersed; hold CaCO3 |
| 7,560 to 7,850 | 9.9 to 10.2     | 12 to 15   | 10 to 12 | 5 or less              | Dispersed; hold CaCO3            |

##### 6.5 Drilling steps

1.  Drill out the 9-5/8 in. shoe track with the PDC bit. The floats are drillable.

2.  To 2,400 ft, hold bit weight at 10 klb or less and full flow. The No. 2 did this and did not ball.

3.  Mud loggers rig up by 4,000 ft.

4.  At 5,800 ft, stop and treat the whole system: 20 ppb sized CaCO3, fluid loss 6 mL or less, weight no higher than 9.5 ppg. Do not raise weight early; Treviño Heirs stuck here with 10.0 ppg.

5.  **6,100 to 6,160 ft: never stop the string for more than 3 minutes.** Make connections with the collars off the sand where possible. Rotate and reciprocate. Survey above and below, not in it. Have 50 bbl of diesel-base spotting fluid ready.

6.  If losses start, pump CaCO3 sweeps; the No. 2 cured 5 to 8 bbl/hr that way. If stuck, jar down with torque at once and spot within 2 hours. Differential pressure is 1,020 psi at 9.6 ppg and 1,210 psi at 10.2 ppg.

7.  From 7,000 ft, watch d-exponent and shale density. From 7,560 ft, raise weight in steps from 9.9 ppg to 10.2 before 7,850 ft.

8.  Find V-10 (about 7,790 ft) from drill rate, cuttings and correlation to all three offsets. Nadia Taylor confirms.

9.  **Stop at V-10 + 60 ft.** Not above 7,800 ft, not below 7,900 ft. If there is no clear V-10 by 7,850 ft, stop, circulate up samples and call. If connection gas or a d-exponent shift comes in early, stop and set pipe.

10. Circulate clean, short trip to the shoe, circulate, pull out and log (Section 9).

##### 6.6 Run and cement 7 in. casing

1.  Close the blind rams and change the upper pipe rams to 7 in. Test the door seals to 3,500 psi. Pull the wear bushing.

2.  Pipe: 193 joints (8,086 ft) of line 5, 26 lb/ft **P-110** LTC. Float shoe, two joints, float collar at 7,770 ft. Thread-lock the shoe track. Drift every joint to 6.151 in.

3.  Bow spring centralizers: two on the shoe joint, one per joint to 7,000 ft, every second joint to 4,600 ft, one inside the 9-5/8 in. About 52 total.

4.  Make up to 6,930 ft-lb. Do not pull more than 385 klb. Fill every joint, top off every 10.

5.  Break circulation at 1,850 ft and 5,900 ft. Then run without stopping until the shoe is below 6,200 ft. Keep pipe moving; run no faster than one joint per minute in open hole.

6.  Circulate two bottoms-up at 250 gpm. Thin the mud to YP 9. Reciprocate 15 ft until the plug bumps, unless drag rises 30 klb.

7.  Recalculate volumes from the caliper plus 15% (workbook, Inputs). Test lines to 5,000 psi.

**Pump schedule**

| **Stage**         | **Fluid**                               | **ppg** | **bbl** | **bbl/min** | **Minutes** |
|-------------------|-----------------------------------------|---------|---------|-------------|-------------|
| Spacer            | WS-2 weighted spacer                    | 11.4    | 60      | 6           | 10          |
| Lead              | 270 sx L-126, 1.82 cu ft/sk, 9.7 gal/sk | 12.6    | 88      | 6           | 15          |
| Tail              | 180 sx T-164, 1.06 cu ft/sk, 4.3 gal/sk | 16.4    | 34      | 5           | 7           |
| Drop top plug     | Wash lines on top of plug               |         |         |             | 10          |
| Displace          | Mud                                     | 10.2    | 277.3   | 6           | 46          |
| Slow to bump      | Mud                                     | 10.2    | 20.0    | 2           | 10          |
| **Total pumping** |                                         |         |         |             | **98**      |

| **Volumes, 35% excess** | **Length, ft** | **cu ft** |
|-------------------------|----------------|-----------|
| Lead, 4,600 to 7,000 ft | 2,400          | 487.1     |
| Tail, 7,000 to 7,850 ft | 850            | 172.5     |
| Shoe track              | 80             | 17.2      |

- **Top of cement 4,600 ft.** The rule is 600 ft above the shallowest flow zone, the Frio 5300 sand, which is 4,690 ft. The extra 90 ft covers a high top. Tail covers the basal Frio sand.

- **Temperature:** 221 degF at the shoe, under the 230 degF limit for silica. The lead sees 206 degF. L-128 stops at 180 degF, so the lead is L-126.

- **Losses:** the weak zone is the Frio 6100 at 13.1 ppg. Cement stands at 11.2 ppg there at rest and about 12.3 ppg at 6 bbl/min. If returns drop, slow to 3 bbl/min.

- Bump with 500 psi over final pressure (static lift about 690 psi), hold 10 minutes, check floats. Job time 1.5 hours against 4 hr 5 min thickening.

- **Wait 9 hours** (500 psi in T-164) with the annulus open and watched before lifting the stack.

##### 6.7 Wellhead, BOP and oil-base swap

1.  Lift the stack, set 11 in. x 7 in. slips with full hanging weight (about 172 klb), cut off.


… (the rest is in the original file)
