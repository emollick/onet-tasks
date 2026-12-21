# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## TCTC-R-26-031\_calculations.xlsx

[Open the file](output/TCTC-R-26-031_calculations.xlsx) · Excel workbook, 2.0 MB

**Sheet: Read me**

| HP-2 liner: calculation workbook for report TCTC-R-26-031 |   |
|---|---|
| What this is | The calculations behind report TCTC-R-26-031, job 4471. Raw data are copied in unchanged, so every result can be followed back to a test sheet, the stress file or the header record. |
| Colours | Blue on pale blue: raw data or an input. Black: live formula. Brown on amber: result of a code run, pasted as a value. Green: key result. |
| What is not live | The small-sample correction on m (Liners), the 4,000 resampled fits (Bootstrap columns A to D), and the Sensitivity and Checks sheets. The method is stated beside each. |
| Recalculation | The Stress and Bootstrap sheets hold about 14,000 heavy formulas. Allow a few seconds after changing an input. |
| Sheet | Contents |
| Summary | Results on one screen |
| Inputs | Every input with its source. Named cells, used by name in the formulas |
| Bars | All 107 flexure bars, with stress worked out |
| SCG fit | Crack growth constants n and B |
| HDR-3 | 8,760 hourly readings as received |
| Overpressure | Hours above nameplate, counted from HDR-3 |
| Stress | 1,150 surface faces from the stress file; the proof pressure needed at each, for each label |
| Rating | Which label fits; assured life; the 3,000 psi check |
| Liners | 12 burst tests, flaw check and Weibull fit |
| Proof loss | Losses by recipe and pressure; how many to buy |
| Bootstrap | 95 % bounds |
| Sensitivity | What moves the answer |
| Checks | Model and data checks |
| Report index | Each figure in the report and the cell it came from |
| Equations |   |
| Bar stress | S = 3P(Lo-Li)/(2bd²) |
| Fit | Sf = D·(stress rate)^(1/(n+1));  B = D^(n+1)/((n+1)·Si^(n-2)) |
| Strength used up | S(end)^(n-2) = S(start)^(n-2) - (1/B)·∫S(t)^n dt |
| Proof needed | (k·Pproof)^(n-2) = (1/B)·\[20 yr at nameplate + 20 yr of time above nameplate + one assembled test\], each as ∫(k·P+c)^n dt. The proof is bare, so the clamp term c is on the service side only |
| Left out of fits | S3-08 (interrupted test) and S3-19 (dropped bar, 210 µm chip). T-07 (cocked backing ring) is kept as a survivor at 4,180 psi. The 30 air bars are used only to check the certificate. 12 drop-out hours in the header record. |

**Sheet: Summary**

| Summary of results (all live) |   |   |   |   |   |
|---|---|---|---|---|---|
| Result | 1,000 psi | 1,250 psi | 1,500 psi | 1,750 psi | 2,000 psi |
| Proof pressure needed (psi) | 3388.11 | 3990.46 | 4599.99 | 5215.48 | 5836.05 |
| Set point needed, with ±50 psi (psi) | 3438.11 | 4040.46 | 4649.99 | 5265.48 | 5886.05 |
| Within the stand maximum of 4,800 psi? | yes | yes | yes | no | no |
| Expected loss at that set point | 0.0017 | 0.0084 | 0.0336 | 0.1105 | 0.2978 |
| Within the 5 % loss limit? | yes | yes | yes | no | no |
| Verdict | fits | fits | fits | does not fit | does not fit |
| Assured life at 4,650 psi proof, best fit (years) | over 1,000 | over 1,000 | 29.194 | 0 | 0 |
| Recommendation | Value |   |   |   |   |
| Nameplate (psi) | 1500 |   |   |   |   |
| Proof set point (psi) | 4700 |   |   |   |   |
| Assured life at 1,500 psi, best fit (years) | 29.194 |   |   |   |   |
| one-sided 95 % lower bound (years) | 3.3923 |   |   |   |   |
| Expected loss at proof | 0.0373 |   |   |   |   |
| one-sided 95 % upper bound | 0.1401 |   |   |   |   |
| Liners to buy for 240 | 264 |   |   |   |   |
| Loss with the stand default recipe | 0.1602 |   |   |   |   |

**Sheet: Inputs**

| Inputs |   |   |   |
|---|---|---|---|
| Blue cells are inputs. Change one and everything downstream recalculates, except cells marked as code results (amber). |   |   |   |
| Quantity | Value | Unit | Source / note |
| Constants |   |   |   |
| MPa per psi | 0.0069 | MPa/psi | Exact conversion |
| Seconds in a year | 31557600 | s |   |
| Bar test geometry |   |   |   |
| Outer span | 40 | mm | TR-26-118 Readme (ASTM C1161 size B, four-point) |
| Inner span | 20 | mm | TR-26-118 Readme |
| Fracture toughness | 3.9 | MPa√m | Certificate C-26-0219, SEPB, 5 bars, ±0.1. Used only for the flaw-size checks |
| Stress model |   |   |   |
| Clamp load in load case LC1 | 18 | kN | Stress memo, 9 Feb 2026 |
| Clamp load in service | 18 | kN | PFI-SPEC-0417 4.1, nominal. Change this to see the effect of bolt-load scatter |
| Fluid pressure in load case LC2 | 10 | MPa | Stress memo |
| Fluid pressure acting inside the cracks? (0 = no, 1 = yes) | 0 | switch | 0 is the base case: it needs the higher proof pressure, and it matches the burst tests better (Liners sheet). With 1, the fluid pressure is added to the tension on wetted faces |
| Duty, per specification |   |   |   |
| Life at nameplate, around the clock | 20 | years | PFI-SPEC-0417 3.2 |
| Working nameplate of header HDR-3 | 1250 | psi | PFI-SPEC-0417 3.3 |
| Include time above nameplate? (1 = yes, 0 = no) | 1 | switch | PFI-SPEC-0417 3.3 |
| Assembled hydrostatic test, multiple of nameplate | 1.5 | x | PFI-SPEC-0417 3.4 |
| Assembled hydrostatic test, hold | 600 | s | PFI-SPEC-0417 3.4 |
| Expected proof loss allowed | 0.05 | fraction | PFI-SPEC-0417 5.3 |
| Proof stand PS-3 maximum working pressure | 4800 | psi | PFI-SPEC-0417 6.1 |
| Maximum pressure in a body at any time | 3000 | psi | PFI-SPEC-0417 3.4 |
| Recommended proof test |   |   |   |
| Proof set point | 4700 | psi | Our recommendation |
| Tolerance on set point, plus or minus | 50 | psi | Our recommendation |
| Lowest accepted proof pressure | 4650 | psi | Used for the assured life |
| Ramp | 500 | psi/s | Fastest PS-3 setting (PFI-SPEC-0417 6.2) |
| Hold | 2 | s | Shortest PS-3 setting |
| Release time | 0.5 | s | Dump valve |
| PS-3 default recipe (steel bodies) |   |   |   |
| Ramp | 50 | psi/s | PFI-SPEC-0417 6.3 |
| Hold | 600 | s | PFI-SPEC-0417 6.3 |
| Release time | 120 | s | PFI-SPEC-0417 6.3 |
| Order |   |   |   |
| Good liners needed | 240 | pcs | Request of 11 May 2026 |
| Liners to buy | 264 | pcs | Our recommendation |
| Reference ramp for burst results | 50 | psi/s | TR-26-131: most liners were burst at about this ramp |

**Sheet: Rating**

| Nameplate rating: proof pressure needed, stand limit and loss limit |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Nameplate (psi) | 1000 | 1250 | 1500 | 1750 | 2000 | Note |
| Nameplate (MPa) | 6.8948 | 8.6184 | 10.3421 | 12.0658 | 13.7895 |   |
| Proof pressure needed, worst face on the liner (psi) | 3388.11 | 3990.46 | 4599.99 | 5215.48 | 5836.05 | Highest value over all 1,150 surface faces |
| position: row in Stress sheet | 595 | 595 | 595 | 595 | 595 |   |
| position: surface | HOLE | HOLE | HOLE | HOLE | HOLE |   |
| position: radius (mm) | 21.381 | 21.381 | 21.381 | 21.381 | 21.381 | Bore edge is 12.5, OD is 25 |
| position: z (mm) | 2.998 | 2.998 | 2.998 | 2.998 | 2.998 |   |
| Proof pressure needed at the bore edge of the hole (psi) | 2984.04 | 3600.69 | 4224.42 | 4854.04 | 5488.74 | The highest-stressed face, where the burst origins are |
| Set point needed, with tolerance (psi) | 3438.11 | 4040.46 | 4649.99 | 5265.48 | 5886.05 |   |
| Within the stand maximum? | yes | yes | yes | no | no |   |
| Expected loss at that set point, recommended recipe | 0.0017 | 0.0084 | 0.0336 | 0.1105 | 0.2978 |   |
| Within the loss limit? | yes | yes | yes | no | no |   |
| Assembled test pressure (psi) | 1500 | 1875 | 2250 | 2625 | 3000 | Must not exceed 3,000 psi |
| VERDICT | fits | fits | fits | does not fit | does not fit |   |
| Governing face for the 1,500 psi label |   |   |   |   |   |   |
| k at governing face | 3.6657 | MPa/MPa |   |   |   |   |
| c at governing face | 13.753 | MPa |   |   |   |   |
| k at the bore edge of the hole | 5.4894 | MPa/MPa |   |   |   |   |
| c at the bore edge of the hole | 12.3045 | MPa |   |   |   |   |
| Highest tension at 2,000 psi with clamp | 88.0012 | MPa | Stress memo says about 88 |   |   |   |
| Assured life of the weakest liner that passes, proofed at the lowest accepted pressure |   |   |   |   |   |   |
| Nameplate (psi) | 1000 | 1250 | 1500 | 1750 | 2000 |   |
| Years of specified duty (nameplate + time above + one assembled test) | 1,018,704.10 | 3810.51 | 29.194 | 0 | 0 | Includes 2025-type pressure excursions in every year. Over 1,000 years only means crack growth does not limit the life. Zero means the assembled test alone could use it up |
| Where the crack growth comes from (1,500 psi label, governing face) |   |   |   |   |   |   |
| Nameplate, 20 years | 20 | yr | In equivalent years at steady nameplate pressure |   |   |   |
| Time above nameplate, 20 years | 36.6424 | yr |   |   |   |   |
| One assembled test | 1.5575 | yr |   |   |   |   |
| Share from time above nameplate | 0.6296 |   |   |   |   |   |
| 1,500 psi label on a header run like HDR-3 (1,250 psi working) |   |   |   |   |   |   |
| Assured years | 3740.43 | yr | 1,250 psi around the clock plus the 2025 excursions. Assembled test at 2,250 psi |   |   |   |
| Assured life lost if proof pressure drops 1 % | 0.2909 |   | Life goes as proof pressure to the power n-2 |   |   |   |
| What a 3,000 psi proof would show |   |   |   |   |   |   |
| Assured time at steady 2,000 psi, governing face | 0.2991 | s | t = B·Sp^(n-2)/Sa^n |   |   |   |
| Assured time at steady 2,000 psi, bore edge | 3.4711 | s |   |   |   |   |
| Tension at bore edge: 3,000 psi bare proof | 113.545 | MPa |   |   |   |   |
| Tension at bore edge: 3,000 psi assembled test with clamp | 125.85 | MPa | Higher than in the proof, so the proof screens nothing |   |   |   |
| Crack depth that could still last the full duty at 1,500 psi |   |   |   |   |   |   |
| Strength needed at bore edge | 159.887 | MPa |   |   |   |   |
| Crack depth at bore edge | 368.687 | µm | a = (KIC/(Y·S))² |   |   |   |
| Crack depth at governing face | 697.301 | µm |   |   |   |   |
| Deepest crack found in a burst liner | 159 | µm | FX-26-044 |   |   |   |
| For information only: share of unproofed liners that would not last the full duty (bore-edge population, PFI-SPEC-0417 5.2) |   |   |   |   |   |   |
| 1,500 psi label | 0.001 |   | Burst pressure equal to the needed strength, put into the Weibull fit |   |   |   |
| 2,000 psi label | 0.0114 |   | Burst pressure equal to the needed strength, put into the Weibull fit |   |   |   |

**Sheet: Proof loss**

| Expected losses at proof, by recipe |   |   |   |   |   |
|---|---|---|---|---|---|
| Each recipe is turned into the 50 psi/s burst pressure that does the same crack growth: Peq^(n+1) = 50(n+1)·P^n·\[P/(ramp(n+1)) + hold + release/(n+1)\]. Loss = 1-exp(-(Peq/P0)^m). Brine constants are used for a tap water test, which overstates the loss a little. |   |   |   |   |   |
| Proof pressure (psi) | Recommended: equivalent burst (psi) | Recommended: loss | Recommended: loss, m not corrected | Default: equivalent burst (psi) | Default: loss |
| 3000 | 3024.2 | 0.0004 | 0.0001 | 3518.19 | 0.0021 |
| 3500 | 3514.8 | 0.002 | 0.0008 | 4087.63 | 0.0094 |
| 4000 | 4003.83 | 0.0076 | 0.0036 | 4654.89 | 0.0348 |
| 4200 | 4199.05 | 0.0124 | 0.0063 | 4881.25 | 0.0558 |
| 4400 | 4394.07 | 0.0196 | 0.0108 | 5107.32 | 0.087 |
| 4500 | 4491.51 | 0.0244 | 0.0139 | 5220.26 | 0.1074 |
| 4600 | 4588.9 | 0.0302 | 0.0178 | 5333.12 | 0.1317 |
| 4650 | 4637.58 | 0.0336 | 0.0202 | 5389.53 | 0.1454 |
| 4700 | 4686.25 | 0.0373 | 0.0228 | 5445.92 | 0.1602 |
| 4750 | 4734.91 | 0.0413 | 0.0256 | 5502.3 | 0.1762 |
| 4800 | 4783.56 | 0.0457 | 0.0289 | 5558.66 | 0.1935 |
| 4900 | 4880.82 | 0.0558 | 0.0364 | 5671.34 | 0.2317 |
| 5000 | 4978.04 | 0.0677 | 0.0456 | 5783.95 | 0.2752 |
| 5100 | 5075.22 | 0.0818 | 0.0569 | 5896.5 | 0.3239 |
| 5200 | 5172.36 | 0.0983 | 0.0705 | 6009 | 0.3776 |
| 5300 | 5269.46 | 0.1175 | 0.0869 | 6121.43 | 0.4359 |
| 5400 | 5366.52 | 0.1396 | 0.1065 | 6233.81 | 0.4978 |
| 5500 | 5463.55 | 0.1651 | 0.1296 | 6346.14 | 0.562 |
| 5600 | 5560.54 | 0.1941 | 0.1569 | 6458.41 | 0.6271 |
| 5700 | 5657.5 | 0.2267 | 0.1885 | 6570.63 | 0.6912 |
| 5800 | 5754.42 | 0.2633 | 0.225 | 6682.79 | 0.7523 |
| 5900 | 5851.31 | 0.3037 | 0.2665 | 6794.9 | 0.8084 |
| At the set point |   |   |   |   |   |
| Expected loss, recommended recipe | 0.0373 |   |   |   |   |
| same, m not corrected for small sample | 0.0228 |   |   |   |   |
| Expected loss, PS-3 default recipe | 0.1602 |   |   |   |   |
| Expected loss, 10 s hold | 0.0557 |   |   |   |   |
| Expected loss, 200 psi/s ramp | 0.0388 |   |   |   |   |
| Expected loss at stand maximum, recommended recipe | 0.0457 |   |   |   |   |
| Characteristic burst pressure needed for 1,750 psi at the loss limit | 7014.78 | psi |   |   |   |
| as a gain over today | 0.0847 |   |   |   |   |
| mean crack depth that gives it | 83.9111 | µm | Strength goes as 1/√depth |   |   |
| Characteristic burst pressure needed for 2,000 psi at the loss limit | 7821.1 | psi |   |   |   |
| as a gain over today | 0.2094 |   |   |   |   |
| mean crack depth that gives it | 67.5013 | µm | Strength goes as 1/√depth |   |   |
| Proof pressure at which the expected loss reaches the limit (fixed-point steps) |   |   |   |   |   |
| Step 1 | 4844.9 | psi |   |   |   |
| Step 2 | 4844.76 | psi |   |   |   |
| Step 3 | 4844.76 | psi |   |   |   |
| Step 4 | 4844.76 | psi |   |   |   |
| Step 5 | 4844.76 | psi |   |   |   |
| Step 6 | 4844.76 | psi |   |   |   |
| How many to buy |   |   |   |   |   |
| Average number to proof for the order | 249.288 | pcs |   |   |   |
| Expected broken, from that number | 9.2884 | pcs |   |   |   |
| Loss rate the purchase covers | 0.0909 |   |   |   |   |
| Chance the purchase is enough, if the best estimate is right | 1 |   |   |   |   |
| Chance the purchase is enough, with the uncertainty in the loss | 0.8245 |   | From the Bootstrap sheet |   |   |
| Same, for 280 liners | 0.9516 |   |   |   |   |
| Expected breaks in the first 60 | 2.2356 | pcs |   |   |   |
| Crack growth during release |   |   |   |   |   |
| Chance a liner passes the proof yet falls short at the bore edge | 0 |   | The assured life treats the release as instant. This is the share of liners so close to breaking at peak pressure that growth in the 0.5 s release matters |   |   |

**Sheet: Stress**

| Liner surface stresses (raw) and proof pressure needed at every face |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Raw data: FEA\_HP2L\_surfaces.csv, all 1,150 faces. k = peak tension per MPa of fluid pressure. c = peak tension from the clamp. Service stress = k·P + c, which is never less than the true combined value. Faces with k ≤ 0 or service stress ≤ 5 MPa return 0. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| face | surface | area\_mm2 | r\_mm | theta\_deg | z\_mm | LC1\_S\_rad | LC1\_S\_hoop | LC1\_S\_axial | LC1\_T\_rh | LC1\_T\_ha | LC1\_T\_ra | LC2\_S\_rad | LC2\_S\_hoop | LC2\_S\_axial | LC2\_T\_rh |
| 1 | BORE | 0.0737 | 12.5 | 0.507 | 3.164 | -0.143 | 7.772 | 0.185 | -0.02 | -0.025 | -0.06 | -10.068 | 49.015 | -7.129 | -0.019 |
| 2 | BORE | 0.0738 | 12.5 | 1.519 | 3.149 | -0.141 | 7.374 | 0.108 | -0.06 | -0.045 | -0.053 | -10.068 | 48.011 | -6.764 | -0.055 |
| 3 | BORE | 0.074 | 12.5 | 2.524 | 3.119 | -0.136 | 6.612 | -0.06 | -0.098 | 0.027 | -0.039 | -10.068 | 46.06 | -6.067 | -0.089 |
| 4 | BORE | 0.0743 | 12.5 | 3.518 | 3.073 | -0.128 | 5.551 | -0.346 | -0.133 | 0.235 | -0.019 | -10.067 | 43.268 | -5.096 | -0.12 |
| 5 | BORE | 0.0748 | 12.5 | 4.495 | 3.013 | -0.117 | 4.276 | -0.783 | -0.163 | 0.607 | 0.006 | -10.064 | 39.784 | -3.93 | -0.147 |
| 6 | BORE | 0.0753 | 12.5 | 5.451 | 2.939 | -0.103 | 2.885 | -1.405 | -0.188 | 1.149 | 0.034 | -10.06 | 35.778 | -2.659 | -0.168 |
| 7 | BORE | 0.0758 | 12.5 | 6.381 | 2.85 | -0.086 | 1.479 | -2.243 | -0.206 | 1.843 | 0.065 | -10.054 | 31.433 | -1.374 | -0.183 |
| 8 | BORE | 0.0764 | 12.5 | 7.282 | 2.748 | -0.067 | 0.147 | -3.317 | -0.217 | 2.653 | 0.097 | -10.045 | 26.925 | -0.161 | -0.191 |
| 9 | BORE | 0.0727 | 12.5 | 8.13 | 2.626 | -0.05 | -1.134 | -4.542 | -0.229 | 3.502 | 0.135 | -10.04 | 22.327 | 0.988 | -0.203 |
| 10 | BORE | 0.067 | 12.5 | 8.921 | 2.486 | -0.028 | -2.335 | -5.903 | -0.242 | 4.388 | 0.179 | -10.028 | 17.696 | 2.088 | -0.219 |
| 11 | BORE | 0.0614 | 12.5 | 9.67 | 2.333 | -0.006 | -3.34 | -7.515 | -0.248 | 5.319 | 0.223 | -10.017 | 13.177 | 3.002 | -0.227 |
| 12 | BORE | 0.0559 | 12.5 | 10.372 | 2.17 | 0.016 | -4.089 | -9.378 | -0.246 | 6.23 | 0.266 | -10.007 | 8.902 | 3.676 | -0.227 |
| 13 | BORE | 0.0507 | 12.5 | 11.024 | 1.996 | 0.038 | -4.54 | -11.476 | -0.235 | 7.047 | 0.306 | -10 | 4.986 | 4.074 | -0.216 |
| 14 | BORE | 0.0458 | 12.5 | 11.621 | 1.812 | 0.059 | -4.678 | -13.772 | -0.215 | 7.688 | 0.339 | -9.996 | 1.516 | 4.184 | -0.196 |
| 15 | BORE | 0.0413 | 12.5 | 12.161 | 1.62 | 0.079 | -4.515 | -16.205 | -0.187 | 8.076 | 0.362 | -9.994 | -1.457 | 4.017 | -0.165 |
| 16 | BORE | 0.0372 | 12.5 | 12.641 | 1.42 | 0.097 | -4.091 | -18.695 | -0.151 | 8.143 | 0.373 | -9.995 | -3.913 | 3.611 | -0.126 |
| 17 | BORE | 0.0336 | 12.5 | 13.058 | 1.213 | 0.113 | -3.47 | -21.146 | -0.109 | 7.84 | 0.366 | -9.998 | -5.866 | 3.025 | -0.08 |
| 18 | BORE | 0.0305 | 12.5 | 13.409 | 1.001 | 0.126 | -2.736 | -23.443 | -0.064 | 7.141 | 0.34 | -10.003 | -7.352 | 2.338 | -0.031 |
| 19 | BORE | 0.028 | 12.5 | 13.692 | 0.784 | 0.137 | -1.986 | -25.47 | -0.021 | 6.051 | 0.294 | -10.008 | -8.428 | 1.637 | 0.016 |
| 20 | BORE | 0.0261 | 12.5 | 13.906 | 0.562 | 0.144 | -1.316 | -27.113 | 0.017 | 4.609 | 0.227 | -10.014 | -9.157 | 1.011 | 0.058 |
| 21 | BORE | 0.0248 | 12.5 | 14.049 | 0.339 | 0.149 | -0.813 | -28.271 | 0.045 | 2.887 | 0.144 | -10.019 | -9.601 | 0.542 | 0.088 |
| 22 | BORE | 0.0241 | 12.5 | 14.121 | 0.113 | 0.151 | -0.544 | -28.869 | 0.06 | 0.983 | 0.049 | -10.021 | -9.81 | 0.291 | 0.105 |
| 23 | BORE | 0.0935 | 12.5 | 0.543 | 3.528 | -0.108 | 3.59 | -0.174 | -0.008 | 0.374 | -0.077 | -10.023 | 40.361 | -3.087 | -0.001 |
| 24 | BORE | 0.0936 | 12.5 | 1.627 | 3.513 | -0.104 | 3.538 | -0.429 | -0.024 | 1.11 | -0.073 | -10.022 | 39.862 | -3.042 | -0.002 |
| 25 | BORE | 0.0939 | 12.5 | 2.704 | 3.483 | -0.097 | 3.435 | -0.93 | -0.038 | 1.814 | -0.065 | -10.02 | 38.878 | -2.953 | -0.003 |
| 26 | BORE | 0.0943 | 12.5 | 3.769 | 3.438 | -0.087 | 3.282 | -1.66 | -0.049 | 2.466 | -0.055 | -10.017 | 37.442 | -2.822 | -0.002 |
| 27 | BORE | 0.0948 | 12.5 | 4.818 | 3.378 | -0.074 | 3.085 | -2.594 | -0.057 | 3.05 | -0.042 | -10.012 | 35.597 | -2.652 | 0 |
| 28 | BORE | 0.0954 | 12.5 | 5.846 | 3.304 | -0.059 | 2.847 | -3.703 | -0.06 | 3.55 | -0.028 | -10.008 | 33.398 | -2.448 | 0.005 |
| 29 | BORE | 0.0961 | 12.5 | 6.849 | 3.216 | -0.043 | 2.571 | -4.952 | -0.059 | 3.956 | -0.013 | -10.002 | 30.907 | -2.214 | 0.01 |
| 30 | BORE | 0.0968 | 12.5 | 7.822 | 3.114 | -0.027 | 2.26 | -6.308 | -0.055 | 4.264 | 0.001 | -9.999 | 28.182 | -1.959 | 0.017 |
| 31 | BORE | 0.0893 | 12.5 | 8.704 | 2.98 | -0.02 | 1.803 | -7.596 | -0.05 | 4.439 | 0.013 | -10.008 | 25.245 | -1.627 | 0.019 |
| 32 | BORE | 0.0825 | 12.5 | 9.49 | 2.812 | -0.007 | 1.145 | -8.776 | -0.047 | 4.551 | 0.026 | -10.007 | 21.987 | -1.102 | 0.018 |
| 33 | BORE | 0.0759 | 12.5 | 10.234 | 2.634 | 0.007 | 0.373 | -10.02 | -0.043 | 4.696 | 0.04 | -10.003 | 18.398 | -0.465 | 0.015 |
| 34 | BORE | 0.0694 | 12.5 | 10.931 | 2.444 | 0.023 | -0.456 | -11.351 | -0.039 | 4.891 | 0.054 | -9.998 | 14.582 | 0.228 | 0.011 |
| 35 | BORE | 0.0633 | 12.5 | 11.578 | 2.244 | 0.039 | -1.262 | -12.794 | -0.033 | 5.132 | 0.071 | -9.993 | 10.684 | 0.909 | 0.008 |
| 36 | BORE | 0.0575 | 12.5 | 12.171 | 2.034 | 0.057 | -1.96 | -14.371 | -0.025 | 5.389 | 0.088 | -9.986 | 6.856 | 1.505 | 0.007 |
| 37 | BORE | 0.0522 | 12.5 | 12.707 | 1.815 | 0.075 | -2.48 | -16.086 | -0.014 | 5.606 | 0.105 | -9.979 | 3.252 | 1.954 | 0.009 |
| 38 | BORE | 0.0473 | 12.5 | 13.184 | 1.589 | 0.094 | -2.774 | -17.92 | 0 | 5.71 | 0.121 | -9.97 | 0.002 | 2.212 | 0.016 |
| 39 | BORE | 0.0431 | 12.5 | 13.597 | 1.357 | 0.114 | -2.831 | -19.822 | 0.019 | 5.619 | 0.132 | -9.962 | -2.794 | 2.266 | 0.028 |
| 40 | BORE | 0.0394 | 12.5 | 13.946 | 1.118 | 0.133 | -2.676 | -21.705 | 0.04 | 5.258 | 0.135 | -9.953 | -5.08 | 2.136 | 0.045 |
| 41 | BORE | 0.0364 | 12.5 | 14.227 | 0.874 | 0.15 | -2.376 | -23.455 | 0.063 | 4.578 | 0.126 | -9.946 | -6.841 | 1.876 | 0.066 |
| 42 | BORE | 0.0342 | 12.5 | 14.439 | 0.627 | 0.164 | -2.021 | -24.936 | 0.085 | 3.57 | 0.104 | -9.94 | -8.099 | 1.566 | 0.087 |
| 43 | BORE | 0.0326 | 12.5 | 14.582 | 0.377 | 0.174 | -1.711 | -26.016 | 0.102 | 2.274 | 0.069 | -9.937 | -8.897 | 1.294 | 0.104 |
| 44 | BORE | 0.0319 | 12.5 | 14.653 | 0.126 | 0.179 | -1.532 | -26.586 | 0.111 | 0.782 | 0.024 | -9.935 | -9.282 | 1.136 | 0.113 |
| 45 | BORE | 0.1195 | 12.5 | 0.586 | 3.959 | -0.062 | 1.215 | -1.299 | -0.007 | 0.521 | -0.064 | -9.981 | 34.344 | -0.791 | 0 |
| 46 | BORE | 0.1197 | 12.5 | 1.755 | 3.944 | -0.059 | 1.321 | -1.598 | -0.021 | 1.537 | -0.06 | -9.98 | 34.103 | -0.875 | -0.001 |
| 47 | BORE | 0.12 | 12.5 | 2.917 | 3.914 | -0.052 | 1.521 | -2.18 | -0.033 | 2.474 | -0.052 | -9.979 | 33.62 | -1.032 | 0 |
| 48 | BORE | 0.1205 | 12.5 | 4.067 | 3.869 | -0.043 | 1.791 | -3.013 | -0.042 | 3.288 | -0.041 | -9.976 | 32.895 | -1.247 | 0.002 |
| 49 | BORE | 0.1211 | 12.5 | 5.202 | 3.81 | -0.033 | 2.101 | -4.054 | -0.047 | 3.944 | -0.029 | -9.974 | 31.928 | -1.495 | 0.006 |
| 50 | BORE | 0.1218 | 12.5 | 6.316 | 3.737 | -0.021 | 2.415 | -5.252 | -0.048 | 4.421 | -0.016 | -9.972 | 30.724 | -1.749 | 0.012 |
| 51 | BORE | 0.1226 | 12.5 | 7.404 | 3.649 | -0.009 | 2.697 | -6.554 | -0.044 | 4.708 | -0.004 | -9.971 | 29.294 | -1.984 | 0.018 |
| 52 | BORE | 0.1235 | 12.5 | 8.463 | 3.549 | 0.002 | 2.911 | -7.908 | -0.038 | 4.812 | 0.008 | -9.972 | 27.647 | -2.177 | 0.025 |
| 53 | BORE | 0.1103 | 12.5 | 9.385 | 3.399 | 0.001 | 2.958 | -9.132 | -0.031 | 4.758 | 0.017 | -9.987 | 25.852 | -2.306 | 0.029 |
| 54 | BORE | 0.1022 | 12.5 | 10.164 | 3.2 | 0.007 | 2.782 | -10.209 | -0.023 | 4.597 | 0.024 | -9.992 | 23.775 | -2.261 | 0.033 |
| 55 | BORE | 0.0944 | 12.5 | 10.901 | 2.99 | 0.014 | 2.383 | -11.291 | -0.015 | 4.39 | 0.029 | -9.994 | 21.217 | -2.023 | 0.037 |
| 56 | BORE | 0.0868 | 12.5 | 11.593 | 2.769 | 0.023 | 1.767 | -12.383 | -0.006 | 4.185 | 0.033 | -9.996 | 18.199 | -1.603 | 0.038 |
| 57 | BORE | 0.0795 | 12.5 | 12.234 | 2.537 | 0.032 | 0.985 | -13.5 | 0.004 | 4.024 | 0.037 | -9.998 | 14.801 | -1.032 | 0.037 |

… (1,094 more rows and more columns in the original file)

**Sheet: SCG fit**

| Slow crack growth: constant stress-rate fit (ASTM C1368) |   |   |   |
|---|---|---|---|
| Strength in 65 °C brine against stress rate (S3) gives n and D. The dry-oil bars (S1) give the inert strength, and with it B. |   |   |   |
| Quantity | Value | Unit | How |
| Brine bars tested | 62 | bars |   |
| Brine bars used in the fit | 60 | bars | S3-08 and S3-19 left out, see Bars sheet |
| Mean ln(stress rate) | 0.6935 |   |   |
| Mean ln(strength) | 5.6945 |   |   |
| Sxx | 636.714 |   |   |
| Sxy | 17.117 |   |   |
| Syy | 0.6614 |   |   |
| Slope, 1/(n+1) | 0.0269 |   | Least squares, ln strength on ln stress rate |
| Standard error of slope | 0.0023 |   |   |
| R² | 0.6957 |   |   |
| ln D (strength at 1 MPa/s) | 5.6759 |   |   |
| D | 291.748 | MPa |   |
| Crack growth exponent n | 36.1978 |   | Best fit. Used everywhere |
| Standard error of n | 3.23 |   | Delta method |
| Inert bars used (S1) | 15 | bars |   |
| Mean inert strength | 414.349 | MPa | Arithmetic mean, S1 |
| Standard deviation | 27.179 | MPa |   |
| Mean ln(inert strength) | 6.0247 |   | Used for B, consistent with the log fit |
| Crack growth constant B | 4.41 | MPa²·s | B = D^(n+1)/((n+1)·Si^(n-2)), best fit |
| Air bars (S2): number | 30 | bars | Certificate check only. Not used in the rating |
| Air bars (S2): average strength | 374.006 | MPa | Certificate says 374 |
| Air bars (S2): standard deviation | 25.9156 | MPa | Certificate says 26 |
| Crack shape factor Y from S1 bars | 1.2703 |   | KIC/(strength·√depth), averaged over 15 bars |
| Mean flaw depth, S1 and used S3 bars | 56.4133 | µm | FX-26-044 |
| S3 group | Mean (MPa) | Used | Nominal loading rate (N/s) |
| Brine, 0.024 N/s | 263.211 | 12 | 0.024 |
| Brine, 0.24 N/s | 279.836 | 12 | 0.24 |
| Brine, 2.4 N/s | 297.156 | 12 | 2.4 |
| Brine, 24 N/s | 317.475 | 12 | 24 |
| Brine, 240 N/s | 336.69 | 12 | 240 |

**Sheet: Bars**

| Flexure bars, TR-26-118, with fracture origins from FX-26-044 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Stress = 3P(Lo-Li)/(2bd²), ASTM C1161 four-point, quarter-point loading. Stress rate uses the same factor on the loading rate. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Set | Bar | b (mm) | d (mm) | Rate (N/s) | Peak load (N) | Broke inside inner pins? | Origin code | Flaw depth (µm) | Used (1/0) | Stress (MPa) | Stress rate (MPa/s) | ln stress | ln rate | Y = KIC/(σ√a) | Remark / reason if left out |
| S1 | S1-01 | 4.022 | 2.978 | 240 | 466.9 | Y | S | 60 | 1 | 392.693 | 201.856 | 5.973 | 5.3076 | 1.2821 |   |
| S1 | S1-02 | 4 | 2.989 | 240 | 446.9 | Y | S | 60 | 1 | 375.163 | 201.475 | 5.9274 | 5.3057 | 1.3421 |   |
| S1 | S1-03 | 4.012 | 2.975 | 240 | 491.7 | Y | S | 55 | 1 | 415.419 | 202.767 | 6.0293 | 5.3121 | 1.2659 |   |
| S1 | S1-04 | 3.995 | 3.003 | 240 | 467.9 | Y | S | 68 | 1 | 389.625 | 199.85 | 5.9652 | 5.2976 | 1.2138 |   |
| S1 | S1-05 | 3.978 | 3.012 | 240 | 518.1 | Y | S | 48 | 1 | 430.685 | 199.507 | 6.0654 | 5.2958 | 1.307 |   |
| S1 | S1-06 | 4.003 | 3.012 | 240 | 510.7 | Y | S | 60 | 1 | 421.883 | 198.261 | 6.0447 | 5.2896 | 1.1934 |   |
| S1 | S1-07 | 4.014 | 2.988 | 240 | 493.2 | Y | S | 60 | 1 | 412.863 | 200.906 | 6.0231 | 5.3028 | 1.2195 |   |
| S1 | S1-08 | 3.988 | 2.998 | 240 | 485.6 | Y | S | 53 | 1 | 406.426 | 200.869 | 6.0074 | 5.3027 | 1.3181 |   |
| S1 | S1-09 | 4.011 | 3.01 | 240 | 486.7 | Y | S | 57 | 1 | 401.788 | 198.129 | 5.9959 | 5.2889 | 1.2857 |   |
| S1 | S1-10 | 3.989 | 2.993 | 240 | 431.1 | Y | S | 77 | 1 | 361.928 | 201.491 | 5.8914 | 5.3057 | 1.228 |   |
| S1 | S1-11 | 3.988 | 2.993 | 240 | 550.4 | Y | S | 41 | 1 | 462.201 | 201.541 | 6.136 | 5.306 | 1.3178 |   |
| S1 | S1-12 | 3.996 | 2.998 | 240 | 525.3 | Y | S | 44 | 1 | 438.773 | 200.467 | 6.084 | 5.3007 | 1.34 |   |
| S1 | S1-13 | 4.031 | 2.994 | 240 | 512.2 | Y | S | 53 | 1 | 425.25 | 199.258 | 6.0527 | 5.2946 | 1.2597 |   |
| S1 | S1-14 | 3.996 | 3.006 | 240 | 522.2 | Y | S | 50 | 1 | 433.865 | 199.402 | 6.0727 | 5.2953 | 1.2712 |   |
| S1 | S1-15 | 3.986 | 2.996 | 240 | 532.7 | Y | S | 52 | 1 | 446.666 | 201.239 | 6.1018 | 5.3045 | 1.2108 |   |
| S2 | S2-01 | 4.016 | 3.009 | 36 | 468 | Y | V | 84 | 1 | 386.126 | 29.702 | 5.9562 | 3.3912 | 1.102 |   |
| S2 | S2-02 | 4.005 | 3.01 | 36 | 404.1 | Y | S | 73 | 1 | 334.099 | 29.7638 | 5.8114 | 3.3933 | 1.3662 |   |
| S2 | S2-03 | 3.992 | 3.006 | 36 | 413.1 | Y | S | 68 | 1 | 343.564 | 29.9402 | 5.8394 | 3.3992 | 1.3766 |   |
| S2 | S2-04 | 3.979 | 3.016 | 36 | 483.9 | Y | S | 51 | 1 | 401.089 | 29.8392 | 5.9942 | 3.3958 | 1.3616 |   |
| S2 | S2-05 | 4.001 | 3.002 | 36 | 467.6 | Y | S | 46 | 1 | 389.05 | 29.9526 | 5.9637 | 3.3996 | 1.478 |   |
| S2 | S2-06 | 4.009 | 3 | 36 | 451 | Y | S | 56 | 1 | 374.99 | 29.9327 | 5.9269 | 3.3989 | 1.3898 |   |
| S2 | S2-07 | 3.996 | 3.014 | 36 | 457.6 | Y | V | 80 | 1 | 378.177 | 29.7517 | 5.9354 | 3.3929 | 1.153 |   |
| S2 | S2-08 | 4.002 | 2.989 | 36 | 361.5 | Y | S | 85 | 1 | 303.32 | 30.2061 | 5.7148 | 3.408 | 1.3946 |   |
| S2 | S2-09 | 4.007 | 2.98 | 36 | 440.5 | Y | V | 84 | 1 | 371.377 | 30.3509 | 5.9172 | 3.4128 | 1.1458 |   |
| S2 | S2-10 | 4.025 | 2.998 | 36 | 456 | Y | V | 94 | 1 | 378.144 | 29.8535 | 5.9353 | 3.3963 | 1.0638 |   |
| S2 | S2-11 | 4.001 | 3.027 | 36 | 446.9 | Y | S | 60 | 1 | 365.711 | 29.4598 | 5.9018 | 3.383 | 1.3767 |   |
| S2 | S2-12 | 4.032 | 3.001 | 36 | 504.2 | Y | S | 47 | 1 | 416.554 | 29.7421 | 6.032 | 3.3926 | 1.3657 |   |
| S2 | S2-13 | 4.009 | 3.013 | 36 | 438 | Y | S | 60 | 1 | 361.045 | 29.6749 | 5.889 | 3.3903 | 1.3945 |   |
| S2 | S2-14 | 4.025 | 2.998 | 36 | 493.7 | Y | S | 44 | 1 | 409.407 | 29.8535 | 6.0147 | 3.3963 | 1.4361 |   |
| S2 | S2-15 | 4.002 | 3.015 | 36 | 422.8 | Y | S | 66 | 1 | 348.662 | 29.6874 | 5.8541 | 3.3907 | 1.3769 |   |
| S2 | S2-16 | 4.004 | 3.009 | 36 | 481 | Y | S | 49 | 1 | 398.041 | 29.791 | 5.9866 | 3.3942 | 1.3997 |   |
| S2 | S2-17 | 4.009 | 2.986 | 36 | 470.5 | Y | S | 63 | 1 | 394.88 | 30.214 | 5.9786 | 3.4083 | 1.2443 |   |
| S2 | S2-18 | 3.987 | 2.968 | 36 | 414.5 | Y | S | 67 | 1 | 354.056 | 30.7503 | 5.8695 | 3.4259 | 1.3457 |   |
| S2 | S2-19 | 3.996 | 3.016 | 36 | 446.9 | Y | E | 58 | 1 | 368.845 | 29.7123 | 5.9104 | 3.3916 | 1.3884 |   |
| S2 | S2-20 | 3.983 | 3.015 | 36 | 458.5 | Y | S | 56 | 1 | 379.906 | 29.829 | 5.9399 | 3.3955 | 1.3718 |   |
| S2 | S2-21 | 4.015 | 2.999 | 36 | 476.9 | Y | S | 50 | 1 | 396.196 | 29.9079 | 5.9819 | 3.3981 | 1.3921 |   |
| S2 | S2-22 | 4 | 3.001 | 36 | 459.4 | Y | E | 52 | 1 | 382.578 | 29.98 | 5.9469 | 3.4005 | 1.4137 |   |
| S2 | S2-23 | 3.987 | 2.997 | 36 | 424.9 | Y | S | 62 | 1 | 355.949 | 30.1581 | 5.8748 | 3.4065 | 1.3915 |   |
| S2 | S2-24 | 3.999 | 3.007 | 36 | 475 | Y | S | 56 | 1 | 394.091 | 29.868 | 5.9766 | 3.3968 | 1.3224 |   |
| S2 | S2-25 | 4.012 | 2.991 | 36 | 389 | Y | S | 73 | 1 | 325.145 | 30.0905 | 5.7843 | 3.4042 | 1.4039 |   |
| S2 | S2-26 | 4.012 | 2.991 | 36 | 486.9 | Y | S | 48 | 1 | 406.975 | 30.0905 | 6.0088 | 3.4042 | 1.3832 |   |
| S2 | S2-27 | 3.997 | 3.004 | 36 | 442.2 | Y | S | 56 | 1 | 367.795 | 29.9426 | 5.9075 | 3.3993 | 1.417 |   |
| S2 | S2-28 | 4 | 2.998 | 36 | 464.5 | Y | S | 58 | 1 | 387.6 | 30.04 | 5.96 | 3.4025 | 1.3212 |   |
| S2 | S2-29 | 4.004 | 2.993 | 36 | 463.4 | Y | S | 48 | 1 | 387.587 | 30.1104 | 5.9599 | 3.4049 | 1.4524 |   |
| S2 | S2-30 | 3.99 | 2.998 | 36 | 429.4 | Y | S | 59 | 1 | 359.209 | 30.1153 | 5.8839 | 3.405 | 1.4135 |   |
| S3 | S3-01 | 4.012 | 3.002 | 0.024 | 313.4 | Y | S | 60 | 1 | 260.039 | 0.0199 | 5.5608 | -3.9164 | 1.9362 |   |
| S3 | S3-02 | 3.998 | 3.009 | 0.024 | 276.4 | Y | S | 82 | 1 | 229.072 | 0.0199 | 5.434 | -3.9175 | 1.8801 |   |
| S3 | S3-03 | 4 | 2.965 | 0.024 | 312.6 | Y | S | 58 | 1 | 266.686 | 0.0205 | 5.5861 | -3.8886 | 1.9202 |   |
| S3 | S3-04 | 4.023 | 3.012 | 0.024 | 341 | Y | S | 48 | 1 | 280.295 | 0.0197 | 5.6358 | -3.9257 | 2.0083 |   |
| S3 | S3-05 | 3.998 | 2.996 | 0.024 | 326.3 | Y | S | 52 | 1 | 272.78 | 0.0201 | 5.6087 | -3.9089 | 1.9827 |   |
| S3 | S3-06 | 4.003 | 2.985 | 0.024 | 313.9 | Y | S | 65 | 1 | 264.021 | 0.0202 | 5.576 | -3.9027 | 1.8322 |   |
| S3 | S3-07 | 4.005 | 2.997 | 0.024 | 321.8 | Y | S | 50 | 1 | 268.368 | 0.02 | 5.5924 | -3.9113 | 2.0552 |   |
| S3 | S3-08 | 3.991 | 3.006 | 0.024 | 301.5 | Y | - |   | 0 | 250.812 | 0.02 | 5.5247 | -3.9138 |   | LEFT OUT. Frame tripped at about 240 N; the bar had hours of load and a night in brine before the recorded test, so its load history is not a single ramp. Load frame tripped at about 240 N (3 h in), reloaded next morning from zero. Bar sat in brine overnight. |
| S3 | S3-09 | 3.995 | 2.989 | 0.024 | 345.9 | Y | S | 40 | 1 | 290.739 | 0.0202 | 5.6724 | -3.9034 | 2.121 |   |
| S3 | S3-10 | 3.99 | 3.013 | 0.024 | 331.5 | Y | S | 45 | 1 | 274.558 | 0.0199 | 5.6152 | -3.9182 | 2.1175 |   |
| S3 | S3-11 | 4.02 | 3.006 | 0.024 | 309.5 | Y | E | 57 | 1 | 255.61 | 0.0198 | 5.5437 | -3.921 | 2.0209 |   |
| S3 | S3-12 | 3.999 | 2.989 | 0.024 | 299.8 | Y | S | 63 | 1 | 251.738 | 0.0202 | 5.5284 | -3.9044 | 1.9518 |   |

… (50 more rows in the original file)

**Sheet: Liners**

| Liner burst tests, TR-26-131, with origins from FX-26-044 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Bursts are put on one ramp: P50 = P·(50/ramp)^(1/(n+1)). T-07 broke from a cocked backing ring, so its holes are counted as having survived to its burst pressure. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Liner | Date | Ramp (psi/s) | Burst (psig) | Time to burst (s) | Check: burst/ramp (s) | Failed from the hole? (1/0) | Flaw depth (µm) | Burst at 50 psi/s (psi) | Origin k | Tension at burst (MPa) | Inert strength (MPa) | Y, no pressure in crack | Tension, with pressure in crack | Inert strength (MPa) | Y, with pressure in crack |
| T-01 | 2026-04-21 | 50.3 | 5950 | 118.4 | 118.29 | 1 | 104 | 5949.04 | 5.4894 | 225.198 | 306.194 | 1.249 | 266.221 | 365.533 | 1.0462 |
| T-02 | 2026-04-21 | 49.7 | 6550 | 131.3 | 131.791 | 1 | 85 | 6551.06 | 5.4894 | 247.907 | 340.043 | 1.244 | 293.067 | 405.942 | 1.0421 |
| T-03 | 2026-04-22 | 5 | 5980 | 1203.2 | 1196 | 1 | 88 | 6361.87 | 5.4894 | 226.333 | 329.375 | 1.2622 | 267.564 | 393.206 | 1.0573 |
| T-04 | 2026-04-22 | 5 | 4680 | 930.9 | 936 | 1 | 159 | 4978.85 | 5.4894 | 177.13 | 252.288 | 1.2259 | 209.398 | 301.18 | 1.0269 |
| T-05 | 2026-04-23 | 49.7 | 5710 | 115 | 114.889 | 1 | 99 | 5710.92 | 5.4894 | 216.114 | 292.887 | 1.3383 | 255.483 | 349.647 | 1.121 |
| T-06 | 2026-04-23 | 50.4 | 5420 | 107.5 | 107.54 | 1 | 127 | 5418.84 | 5.4894 | 205.138 | 276.63 | 1.251 | 242.508 | 330.24 | 1.0479 |
| T-07 | 2026-04-24 | 49.9 | 4180 | 83.6 | 83.7675 | 0 |   | 4180.23 |   |   |   |   |   |   |   |
| T-08 | 2026-04-27 | 49.9 | 6830 | 137.2 | 136.874 | 1 | 72 | 6830.37 | 5.4894 | 258.504 | 355.842 | 1.2916 | 305.595 | 424.802 | 1.082 |
| T-09 | 2026-04-27 | 50.5 | 7170 | 143.2 | 141.98 | 1 | 70 | 7168.08 | 5.4894 | 271.373 | 375.02 | 1.243 | 320.808 | 447.697 | 1.0412 |
| T-10 | 2026-04-28 | 50.2 | 6830 | 136.1 | 136.056 | 1 | 86 | 6829.27 | 5.119 | 241.062 | 330.421 | 1.2728 | 288.153 | 399.112 | 1.0537 |
| T-11 | 2026-04-28 | 49.3 | 6190 | 126.3 | 125.558 | 1 | 100 | 6192.35 | 5.4894 | 234.281 | 319.84 | 1.2194 | 276.96 | 381.823 | 1.0214 |
| T-12 | 2026-04-29 | 50 | 6090 | 121.9 | 121.8 | 1 | 96 | 6090 | 5.4894 | 230.496 | 314.094 | 1.2673 | 272.486 | 374.964 | 1.0615 |
| k at the T-10 origin, 1.5 mm from the bore (r = 14 mm) | 5.119 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean Y from liners, no pressure in crack | 1.2604 |   | Bars give the value on the next line |   |   |   |   |   |   |   |   |   |   |   |   |
| Y from bars | 1.2703 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean Y from liners, with pressure in crack | 1.0547 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean flaw depth at the hole origins | 98.7273 | µm |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Smallest burst, hole origin | 4680 | psi |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Largest burst | 7170 | psi |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Mean tension at burst | 230.321 | MPa |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Weibull fit, maximum likelihood with T-07 counted as a survivor (ASTM C1239). Newton steps, live |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Step | m | g(m) | slope of g |   |   |   |   |   |   |   |   |   |   |   |   |
| 0 | 10 | -0.023 | 0.0154 |   |   |   |   |   |   |   |   |   |   |   |   |
| 1 | 11.5002 | -0.0025 | 0.0122 |   |   |   |   |   |   |   |   |   |   |   |   |
| 2 | 11.7062 | -0 | 0.0119 |   |   |   |   |   |   |   |   |   |   |   |   |
| 3 | 11.7093 | -0 | 0.0118 |   |   |   |   |   |   |   |   |   |   |   |   |
| 4 | 11.7093 | 0 | 0.0118 |   |   |   |   |   |   |   |   |   |   |   |   |
| 5 | 11.7093 | 0 | 0.0118 |   |   |   |   |   |   |   |   |   |   |   |   |
| 6 | 11.7093 | 0 | 0.0118 |   |   |   |   |   |   |   |   |   |   |   |   |
| 7 | 11.7093 | 0 | 0.0118 |   |   |   |   |   |   |   |   |   |   |   |   |
| 8 | 11.7093 | 0 | 0.0118 |   |   |   |   |   |   |   |   |   |   |   |   |
| Weibull modulus m, maximum likelihood | 11.7093 |   | 11 failures, 1 survivor |   |   |   |   |   |   |   |   |   |   |   |   |
| Characteristic burst pressure at 50 psi/s | 6467.04 | psi |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Small-sample correction for m, 11 failures | 0.8673 |   | Code result: 1/mean(m) from 20,000 simulated samples of 11 with true m = 1. ASTM C1239 asks for this correction |   |   |   |   |   |   |   |   |   |   |   |   |
| Weibull modulus m, corrected. Used for the losses | 10.1555 |   |   |   |   |   |   |   |   |   |   |   |   |   |   |

… (more columns in the original file)

**Sheet: HDR-3**

| Header HDR-3, 2025, hourly averages (raw) |   |   |   |   |
|---|---|---|---|---|
| As received, 30 Apr 2026. -999 is a transmitter drop-out. Column E flags valid readings. |   |   |   |   |
| Timestamp | Pressure (psig) | Flow (bpd) | Temperature (°F) | Valid |
| 2025-01-01 00:00 | 1178 | 1473 | 143 | 1 |
| 2025-01-01 01:00 | 1183 | 1456 | 142.4 | 1 |
| 2025-01-01 02:00 | 1186 | 1454 | 144.5 | 1 |
| 2025-01-01 03:00 | 1182 | 1459 | 142.1 | 1 |
| 2025-01-01 04:00 | 1180 | 1476 | 143.4 | 1 |
| 2025-01-01 05:00 | 1193 | 1455 | 143.9 | 1 |
| 2025-01-01 06:00 | 1192 | 1527 | 143.5 | 1 |
| 2025-01-01 07:00 | 1198 | 1489 | 143.1 | 1 |
| 2025-01-01 08:00 | 1201 | 1486 | 143.3 | 1 |
| 2025-01-01 09:00 | 1194 | 1505 | 142.8 | 1 |
| 2025-01-01 10:00 | 1199 | 1526 | 143.1 | 1 |
| 2025-01-01 11:00 | 1196 | 1506 | 143.8 | 1 |
| 2025-01-01 12:00 | 1178 | 1487 | 143.8 | 1 |
| 2025-01-01 13:00 | 1168 | 1464 | 143.7 | 1 |
| 2025-01-01 14:00 | 1165 | 1464 | 143.7 | 1 |
| 2025-01-01 15:00 | 1151 | 1467 | 143.7 | 1 |
| 2025-01-01 16:00 | 1149 | 1528 | 143.6 | 1 |
| 2025-01-01 17:00 | 1152 | 1546 | 143.6 | 1 |
| 2025-01-01 18:00 | 1150 | 1528 | 143.7 | 1 |
| 2025-01-01 19:00 | 1153 | 1484 | 143.8 | 1 |
| 2025-01-01 20:00 | 1154 | 1491 | 143.1 | 1 |
| 2025-01-01 21:00 | 1161 | 1483 | 142.6 | 1 |
| 2025-01-01 22:00 | 1169 | 1485 | 142.5 | 1 |
| 2025-01-01 23:00 | 1172 | 1488 | 144.3 | 1 |
| 2025-01-02 00:00 | 1163 | 1513 | 143 | 1 |
| 2025-01-02 01:00 | 1165 | 1479 | 142.4 | 1 |
| 2025-01-02 02:00 | 1169 | 1466 | 142.5 | 1 |
| 2025-01-02 03:00 | 1181 | 1473 | 143.4 | 1 |
| 2025-01-02 04:00 | 1185 | 1464 | 143.7 | 1 |
| 2025-01-02 05:00 | 1176 | 1447 | 143 | 1 |
| 2025-01-02 06:00 | 1180 | 1464 | 142.9 | 1 |
| 2025-01-02 07:00 | 1176 | 1476 | 143.2 | 1 |
| 2025-01-02 08:00 | 1173 | 1464 | 143.4 | 1 |
| 2025-01-02 09:00 | 1175 | 1489 | 144.1 | 1 |
| 2025-01-02 10:00 | 1176 | 1514 | 144 | 1 |
| 2025-01-02 11:00 | 1188 | 1500 | 142.5 | 1 |
| 2025-01-02 12:00 | 1190 | 1527 | 142.4 | 1 |
| 2025-01-02 13:00 | 1183 | 1528 | 142.4 | 1 |
| 2025-01-02 14:00 | 1182 | 1507 | 143.9 | 1 |
| 2025-01-02 15:00 | 1178 | 1480 | 142.5 | 1 |
| 2025-01-02 16:00 | 1167 | 1461 | 144 | 1 |
| 2025-01-02 17:00 | 1163 | 1501 | 143.4 | 1 |
| 2025-01-02 18:00 | 1168 | 1451 | 143.1 | 1 |
| 2025-01-02 19:00 | 1173 | 1512 | 143.7 | 1 |
| 2025-01-02 20:00 | 1178 | 1514 | 143.1 | 1 |
| 2025-01-02 21:00 | 1189 | 1459 | 142.9 | 1 |
| 2025-01-02 22:00 | 1195 | 1453 | 141.8 | 1 |
| 2025-01-02 23:00 | 1205 | 1465 | 143.4 | 1 |
| 2025-01-03 00:00 | 1205 | 1496 | 142.9 | 1 |
| 2025-01-03 01:00 | 1204 | 1538 | 143.7 | 1 |
| 2025-01-03 02:00 | 1210 | 1492 | 142.8 | 1 |
| 2025-01-03 03:00 | 1219 | 1503 | 143 | 1 |
| 2025-01-03 04:00 | 1224 | 1467 | 142.6 | 1 |
| 2025-01-03 05:00 | 1228 | 1453 | 143.8 | 1 |
| 2025-01-03 06:00 | 1237 | 1483 | 143.8 | 1 |
| 2025-01-03 07:00 | 1234 | 1518 | 144.2 | 1 |
| 2025-01-03 08:00 | 1234 | 1466 | 144.5 | 1 |

… (8,703 more rows in the original file)

**Sheet: Overpressure**

| Time above nameplate on HDR-3, at 1 psi steps |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Each row: hours in 2025 at that hourly-average pressure. Scaled as a fraction of nameplate (PFI-SPEC-0417 3.3). |   |   |   |   |   |   |
| Pressure (psig) | Fraction of nameplate | Hours | Share of hours above nameplate | Share of crack growth above nameplate | Summary |   |
| 1251 | 1.0008 | 1 | 0.0028 | 0.0001 | Rows in file | 8760 |
| 1252 | 1.0016 | 1 | 0.0028 | 0.0001 | Valid hours | 8748 |
| 1253 | 1.0024 | 0 | 0 | 0 | Drop-outs (-999) left out | 12 |
| 1254 | 1.0032 | 2 | 0.0056 | 0.0001 | Scale-up for drop-outs | 1.0014 |
| 1255 | 1.004 | 1 | 0.0028 | 0.0001 | Hours above nameplate | 357 |
| 1256 | 1.0048 | 1 | 0.0028 | 0.0001 | check: direct count | 357 |
| 1257 | 1.0056 | 0 | 0 | 0 | Share of valid hours above nameplate | 0.0408 |
| 1258 | 1.0064 | 0 | 0 | 0 | Highest hourly average (psig) | 1502 |
| 1259 | 1.0072 | 0 | 0 | 0 | as share of nameplate | 1.2016 |
| 1260 | 1.008 | 1 | 0.0028 | 0.0001 | Hours at 115 % of nameplate or more | 126 |
| 1261 | 1.0088 | 1 | 0.0028 | 0.0001 | Median valid pressure (psig) | 1180 |
| 1262 | 1.0096 | 1 | 0.0028 | 0.0001 | Hours above 65 °C (149 °F) | 707 |
| 1263 | 1.0104 | 4 | 0.0112 | 0.0003 | Highest temperature (°C) | 66.1667 |
| 1264 | 1.0112 | 4 | 0.0112 | 0.0003 |   |   |
| 1265 | 1.012 | 0 | 0 | 0 |   |   |
| 1266 | 1.0128 | 1 | 0.0028 | 0.0001 |   |   |
| 1267 | 1.0136 | 1 | 0.0028 | 0.0001 |   |   |
| 1268 | 1.0144 | 1 | 0.0028 | 0.0001 |   |   |
| 1269 | 1.0152 | 1 | 0.0028 | 0.0001 |   |   |
| 1270 | 1.016 | 0 | 0 | 0 |   |   |
| 1271 | 1.0168 | 1 | 0.0028 | 0.0001 |   |   |
| 1272 | 1.0176 | 2 | 0.0056 | 0.0002 |   |   |
| 1273 | 1.0184 | 3 | 0.0084 | 0.0003 |   |   |
| 1274 | 1.0192 | 1 | 0.0028 | 0.0001 |   |   |
| 1275 | 1.02 | 0 | 0 | 0 |   |   |
| 1276 | 1.0208 | 0 | 0 | 0 |   |   |
| 1277 | 1.0216 | 2 | 0.0056 | 0.0002 |   |   |
| 1278 | 1.0224 | 0 | 0 | 0 |   |   |
| 1279 | 1.0232 | 0 | 0 | 0 |   |   |
| 1280 | 1.024 | 1 | 0.0028 | 0.0001 |   |   |
| 1281 | 1.0248 | 1 | 0.0028 | 0.0001 |   |   |
| 1282 | 1.0256 | 1 | 0.0028 | 0.0001 |   |   |
| 1283 | 1.0264 | 4 | 0.0112 | 0.0005 |   |   |
| 1284 | 1.0272 | 0 | 0 | 0 |   |   |
| 1285 | 1.028 | 0 | 0 | 0 |   |   |
| 1286 | 1.0288 | 1 | 0.0028 | 0.0001 |   |   |
| 1287 | 1.0296 | 2 | 0.0056 | 0.0003 |   |   |
| 1288 | 1.0304 | 0 | 0 | 0 |   |   |
| 1289 | 1.0312 | 0 | 0 | 0 |   |   |
| 1290 | 1.032 | 1 | 0.0028 | 0.0001 |   |   |
| 1291 | 1.0328 | 0 | 0 | 0 |   |   |
| 1292 | 1.0336 | 0 | 0 | 0 |   |   |
| 1293 | 1.0344 | 0 | 0 | 0 |   |   |
| 1294 | 1.0352 | 2 | 0.0056 | 0.0003 |   |   |
| 1295 | 1.036 | 3 | 0.0084 | 0.0005 |   |   |
| 1296 | 1.0368 | 5 | 0.014 | 0.0008 |   |   |
| 1297 | 1.0376 | 3 | 0.0084 | 0.0005 |   |   |
| 1298 | 1.0384 | 0 | 0 | 0 |   |   |
| 1299 | 1.0392 | 1 | 0.0028 | 0.0002 |   |   |
| 1300 | 1.04 | 0 | 0 | 0 |   |   |
| 1301 | 1.0408 | 1 | 0.0028 | 0.0002 |   |   |
| 1302 | 1.0416 | 2 | 0.0056 | 0.0004 |   |   |
| 1303 | 1.0424 | 2 | 0.0056 | 0.0004 |   |   |
| 1304 | 1.0432 | 0 | 0 | 0 |   |   |
| 1305 | 1.044 | 0 | 0 | 0 |   |   |
| 1306 | 1.0448 | 0 | 0 | 0 |   |   |
| 1307 | 1.0456 | 1 | 0.0028 | 0.0002 |   |   |

… (195 more rows in the original file)

**Sheet: Bootstrap**

| Uncertainty: 4,000 resampled data sets |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Columns A to D are code results (amber): bars resampled within each loading rate, dry-oil bars resampled, liner bursts simulated from the fitted Weibull (seed 4471). Columns E to L are live. |   |   |   |   |   |   |   |   |   |   |   |   |   |
| n | B | m | P0 (psi) | Life at 1,500 label (yr) | Life on HDR-3 duty, 1,500 label (yr) | Proof needed, 1,500 (psi) | Proof needed, 1,250 (psi) | Life at 1,250 label (yr) | Loss at set point | 264 enough | 280 enough | Percentile | Value |
| 35.8926 | 6.6471 | 7.4905 | 6618.97 | 35.2204 | 4323.14 | 4574.47 | 3968.32 | 4385.64 | 0.0724 | 0.8965 | 1 | n, 5th percentile | 31.6519 |
| 36.2527 | 4.6054 | 7.594 | 6422.64 | 31.7958 | 4105.29 | 4588.84 | 3980.78 | 4176.82 | 0.0873 | 0.6349 | 0.9992 | n, 95th percentile | 42.4263 |
| 32.4265 | 16.2702 | 17.7507 | 6575.12 | 6.2658 | 473.558 | 4827.03 | 4186.95 | 490.177 | 0.0023 | 1 | 1 | B, 5th percentile | 0.39 |
| 42.2221 | 1.5146 | 8.6072 | 6467.03 | 838.334 | 251010 | 4247.86 | 3683.61 | 251639 | 0.0624 | 0.9742 | 1 | B, 95th percentile | 27.4652 |
| 32.0661 | 17.5042 | 8.3367 | 6223.42 | 5.1083 | 367.186 | 4861.28 | 4216.55 | 381.63 | 0.0872 | 0.6362 | 0.9992 | Life at 1,500 label, one-sided 95 % lower bound (yr) | 3.3923 |
| 32.6949 | 30.7303 | 9.4856 | 6479.35 | 14.7764 | 1159.35 | 4695.45 | 4072.9 | 1177.79 | 0.044 | 0.9997 | 1 | Life on HDR-3 duty, 95 % lower bound (yr) | 245.161 |
| 33.5303 | 29.1226 | 9.001 | 6009.84 | 26.4342 | 2330.46 | 4609.56 | 3998.57 | 2355.92 | 0.0993 | 0.3722 | 0.9922 | Life at 1,250 label, 95 % lower bound (yr) | 259.316 |
| 32.5176 | 12.3283 | 8.1324 | 6066.59 | 5.0399 | 385.772 | 4859.61 | 4215.24 | 402.99 | 0.1127 | 0.1534 | 0.9509 | Proof needed for 1,500, 95 % upper bound (psi) | 4920.74 |
| 34.3764 | 15.549 | 6.4874 | 6213.06 | 26.5873 | 2638.42 | 4609.91 | 3999 | 2673.63 | 0.147 | 0.0044 | 0.4629 | Proof needed for 1,250, 95 % upper bound (psi) | 4268.51 |
| 41.4346 | 0.1326 | 7.4138 | 6554.24 | 39.848 | 10677 | 4574.23 | 3966.97 | 11152 | 0.0816 | 0.7531 | 0.9998 | Loss, 5th percentile | 0.0064 |
| 34.7659 | 9.9636 | 7.8089 | 6346.75 | 22.7195 | 2380.99 | 4632.27 | 4018.43 | 2421.82 | 0.0887 | 0.6046 | 0.9989 | Loss, 95 % upper bound | 0.1401 |
| 35.1559 | 11.0013 | 7.8851 | 6458.81 | 33.7251 | 3733.01 | 4578.48 | 3971.79 | 3780.34 | 0.0761 | 0.8463 | 1 | m, 5th percentile | 6.5908 |
| 35.7134 | 10.144 | 9.3899 | 6249.72 | 47.2333 | 5653.63 | 4534.84 | 3933.95 | 5712.05 | 0.0646 | 0.9635 | 1 | m, 95th percentile | 15.2037 |
| 44.4959 | 0.1042 | 10.4857 | 6274.3 | 293.231 | 120958 | 4380.2 | 3797.15 | 122355 | 0.048 | 0.999 | 1 | P0, 5th percentile (psi) | 6099.97 |
| 35.4952 | 10.6423 | 10.0842 | 6327.79 | 42.0913 | 4886.19 | 4549.47 | 3946.64 | 4940 | 0.047 | 0.9992 | 1 | P0, 95th percentile (psi) | 6766.2 |
| 32.0337 | 21.8234 | 10.2441 | 6314.3 | 6.2598 | 447.937 | 4829.88 | 4189.31 | 462.2 | 0.0445 | 0.9996 | 1 | Share of cases with loss above the 5 % limit | 0.4512 |
| 33.283 | 11.1093 | 6.9041 | 6308.37 | 8.1875 | 697.311 | 4781.72 | 4147.86 | 720.462 | 0.1187 | 0.093 | 0.9073 |   |   |
| 35.3089 | 8.5009 | 10.1384 | 6761.33 | 29.138 | 3295.21 | 4598.71 | 3989.35 | 3345.36 | 0.0239 | 1 | 1 |   |   |
| 36.3693 | 3.9419 | 10.5688 | 6515.8 | 29.6242 | 3888.13 | 4598.37 | 3989.04 | 3962.86 | 0.0303 | 1 | 1 |   |   |
| 40.317 | 2.3093 | 10.3387 | 6551.09 | 320.468 | 73345.6 | 4332.37 | 3757.6 | 73663.8 | 0.0316 | 1 | 1 |   |   |
| 33.8189 | 8.5752 | 8.1653 | 6282.92 | 9.4653 | 868.814 | 4758.08 | 4127.46 | 897.261 | 0.086 | 0.6637 | 0.9994 |   |   |
| 47.9731 | 0.0412 | 11.4233 | 6342.59 | 1390.48 | 935065 | 4267.03 | 3696.43 | 939680 | 0.0331 | 1 | 1 |   |   |
| 33.851 | 9.6327 | 7.4493 | 6437.55 | 10.9368 | 1008.39 | 4737.06 | 4109.23 | 1037.19 | 0.0885 | 0.6083 | 0.999 |   |   |
| 35.4003 | 7.6552 | 8.5085 | 6430.47 | 28.0658 | 3214.94 | 4603.95 | 3993.9 | 3266.86 | 0.0652 | 0.96 | 1 |   |   |
| 32.9671 | 5.9086 | 7.366 | 6390.07 | 3.2924 | 268.309 | 4919.16 | 4267.01 | 288.803 | 0.0951 | 0.4613 | 0.9962 |   |   |
| 38.4769 | 1.6834 | 11.9486 | 6072.36 | 60.1709 | 10624.4 | 4515.4 | 3916.82 | 10787.5 | 0.045 | 0.9996 | 1 |   |   |
| 36.9501 | 1.0582 | 7.9279 | 6328.16 | 11.8107 | 1682.04 | 4717.67 | 4092.5 | 1774.84 | 0.0886 | 0.605 | 0.9989 |   |   |
| 34.6335 | 5.2973 | 9.0935 | 6299.59 | 10.7492 | 1105.81 | 4737.01 | 4109.28 | 1144.64 | 0.0649 | 0.9615 | 1 |   |   |
| 36.6489 | 2.2046 | 8.7385 | 6717.3 | 20.1663 | 2752.89 | 4648.92 | 4032.88 | 2835.83 | 0.0422 | 0.9998 | 1 |   |   |
| 38.6899 | 0.6998 | 8.1814 | 6279.73 | 28.7239 | 5226.34 | 4606.13 | 3995.47 | 5402.59 | 0.0883 | 0.6127 | 0.999 |   |   |
| 31.5655 | 16.3914 | 7.6227 | 6557.32 | 3.2213 | 215.98 | 4938.68 | 4283.5 | 227.857 | 0.0722 | 0.899 | 1 |   |   |
| 34.1952 | 4.0836 | 10.1351 | 6619.58 | 5.835 | 564.537 | 4825.37 | 4185.88 | 597.39 | 0.0293 | 1 | 1 |   |   |
| 34.3463 | 15.5931 | 13.3585 | 6573.08 | 26.063 | 2575.51 | 4612.67 | 4001.39 | 2610.32 | 0.0106 | 1 | 1 |   |   |
| 35.2575 | 21.0497 | 7.9445 | 6618.46 | 70.0622 | 7866.46 | 4480.07 | 3886.43 | 7915.65 | 0.062 | 0.9758 | 1 |   |   |
| 38.5185 | 2.6305 | 5.9373 | 6376.76 | 97.5027 | 17317.5 | 4457.01 | 3866.16 | 17483.1 | 0.1496 | 0.0032 | 0.4151 |   |   |
| 32.4447 | 10.3884 | 9.16 | 6449.04 | 3.9769 | 301.334 | 4896.37 | 4247.1 | 318.071 | 0.0508 | 0.9977 | 1 |   |   |
| 35.3185 | 2.1192 | 12.79 | 6321.29 | 6.9806 | 790.502 | 4793.49 | 4158.32 | 840.841 | 0.0213 | 1 | 1 |   |   |
| 33.5958 | 16.8682 | 9.5887 | 6542.83 | 15.9658 | 1420.49 | 4682.73 | 4062.06 | 1446.6 | 0.0392 | 0.9999 | 1 |   |   |
| 33.1891 | 9.4798 | 10.1607 | 6760.07 | 6.4589 | 542.924 | 4817.38 | 4178.78 | 565.251 | 0.0233 | 1 | 1 |   |   |
| 37.2125 | 0.722 | 7.8322 | 6395 | 9.63 | 1423.05 | 4742.73 | 4114.21 | 1525.34 | 0.0843 | 0.6981 | 0.9996 |   |   |
| 36.274 | 7.3785 | 10.1829 | 6127.55 | 52.1 | 6747.02 | 4524.13 | 3924.65 | 6819.13 | 0.0631 | 0.9709 | 1 |   |   |
| 42.3222 | 0.3824 | 12.1807 | 6677.37 | 225.976 | 68622.3 | 4388.69 | 3805.68 | 69273.4 | 0.0139 | 1 | 1 |   |   |
| 39.2327 | 1.0408 | 8.3857 | 6556.37 | 64.6446 | 12697.5 | 4510.2 | 3912.14 | 12912.4 | 0.059 | 0.9859 | 1 |   |   |
| 40.268 | 2.5523 | 10.7697 | 6630.33 | 341.859 | 77701.6 | 4324.63 | 3750.9 | 78014.2 | 0.0242 | 1 | 1 |   |   |
| 37.3919 | 2.3055 | 9.9956 | 6529.84 | 36.9189 | 5595.13 | 4572.24 | 3966.29 | 5704.45 | 0.0359 | 1 | 1 |   |   |
| 36.0475 | 3.5035 | 8.8063 | 6511.45 | 20.6019 | 2584.42 | 4646.06 | 4030.42 | 2650.66 | 0.0537 | 0.9954 | 1 |   |   |
| 33.2184 | 9.3595 | 7.743 | 6536.42 | 6.5201 | 550.318 | 4815.79 | 4177.41 | 572.9 | 0.0719 | 0.902 | 1 |   |   |
| 34.1829 | 8.3409 | 7.9638 | 6362.99 | 12.1596 | 1174.41 | 4720.88 | 4095.24 | 1207.11 | 0.0828 | 0.7288 | 0.9997 |   |   |
| 35.7119 | 8.4927 | 10.9397 | 6585 | 39.4189 | 4717.27 | 4558.95 | 3954.86 | 4775.66 | 0.0238 | 1 | 1 |   |   |
| 40.9429 | 1.7827 | 9.4802 | 6657.28 | 390.083 | 97518.1 | 4316.54 | 3743.67 | 97916.5 | 0.0362 | 1 | 1 |   |   |
| 39.0335 | 2.4366 | 9.7149 | 6325.49 | 131.96 | 25201.6 | 4424.19 | 3837.58 | 25401.4 | 0.0537 | 0.9954 | 1 |   |   |
| 32.8686 | 8.639 | 9.6233 | 6307.98 | 4.5654 | 366.977 | 4871.54 | 4225.68 | 386.705 | 0.0543 | 0.9948 | 1 |   |   |
| 34.1748 | 15.134 | 7.9403 | 6664.85 | 22.2046 | 2142.19 | 4635.15 | 4020.87 | 2174.79 | 0.0585 | 0.9873 | 1 |   |   |
| 35.4382 | 5.6084 | 9.1344 | 6495.45 | 21.0347 | 2422.38 | 4643.14 | 4027.9 | 2475.04 | 0.0492 | 0.9985 | 1 |   |   |
| 37.8413 | 3.6224 | 7.4273 | 6579.58 | 81.5808 | 13171.3 | 4474.83 | 3881.73 | 13300.3 | 0.0779 | 0.8188 | 0.9999 |   |   |
| 34.6554 | 8.7593 | 12.7148 | 6425.97 | 18.3237 | 1890.81 | 4662.24 | 4044.42 | 1929.96 | 0.0176 | 1 | 1 |   |   |
| 36.605 | 3.0499 | 5.6262 | 6138.55 | 27.2206 | 3693.03 | 4609.81 | 3998.95 | 3774.63 | 0.1969 | 0 | 0.0117 |   |   |

… (3,943 more rows in the original file)

… (3 more sheets in the original file: Sensitivity, Checks, Report index)

## TCTC-R-26-031\_HP-2\_liner\_report.docx

[Open the file](output/TCTC-R-26-031_HP-2_liner_report.docx) · Word document, 733 KB

For Prairie Fork Instruments, design review of 22 May 2026. Job 4471. Report TCTC-R-26-031, May 2026.

| Prepared: Ngozi Sandoval | Reviewed: | Approved: |
|--------------------------|-----------|-----------|

**The liner cannot carry a 2,000 psi, 20-year nameplate. The highest label we can support is 10.3 MPa (1,500 psi), with every liner proof tested at 32.4 MPa (4,700 psi).**

| **Nameplate**    | **1,500 psi.** The specification wants a proof test hard enough that any liner that passes will last 20 years. For a 2,000 psi label that takes 40.2 MPa (5,836 psi), and the proof stand stops at 33.1 MPa (4,800 psi). On best-fit values the weakest liner that passes has 29 years of the specified duty in it. The one-sided 95% lower bound is only 3 years, because crack growth over years is estimated from tests lasting hours. |
|------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Proof test**   | **32.4 ± 0.3 MPa (4,700 ± 50 psi) on the bare liner. Ramp at 500 psi/s, hold 2 s, release through the dump valve.** A 3,000 psi proof is too low. It would show less than one second of life at 2,000 psi. The slow recipe used for steel bodies would break about 16% of the liners instead of 4%.                                                                                                                                       |
| **Losses**       | **About 4 in 100** (best estimate 3.7%, upper bound 14%). For 240 meters buy **264 liners**, with an option on 16 more.                                                                                                                                                                                                                                                                                                                   |
| **Going higher** | For 2,000 psi: electrode holes finished so that the liner is about 21% stronger, a proof stand good for about 41 MPa (6,000 psi), and new burst tests. For 1,750 psi: 8% stronger and 37 MPa (5,400 psi). See section 8.                                                                                                                                                                                                                  |

**Two changes come first.** (1) Finish the electrode holes before the proof test. The build sequence now laps tight holes after it, and that can put in cracks no test has seen. (2) Put an upper limit of 18.5 kN on the clamp load. More than 18.8 kN is not covered at this proof pressure.

**For the review to decide:** 1,500 psi meets the specification, which rates on best-fit values. If the lower bound must also clear 20 years, use the 1,250 psi label with the same proof test; its lower bound is over 200 years. On a header run like HDR-3 (1,250 psi working, relief at 1,500), a 1,500 psi liner also has a lower bound over 200 years.

(picture: Bar chart of proof pressure needed for each nameplate label. 1,500 psi needs 4,600 psi, below the 4,800 psi stand maximum. 1,750 and 2,000 psi need more than the stand can give.)

**Figure 1.** Proof pressure each label needs so that any liner that passes lasts the specified duty, best fit.

#### 1. Why 88 MPa against 374 MPa does not settle it

The stress analysis gives 88 MPa at the worst spot with 13.8 MPa (2,000 psi) and the clamp on. The lot certificate gives an average bar strength of 374 MPa. That looks like a factor of four, but the two numbers describe different things.

- **Different flaws.** Test bars are ground smooth and break from flaws about 56 µm deep. The liner breaks from cracks left by the core drill in the electrode holes (Figure 2), 99 µm deep on average and up to 159 µm. The liners burst at about 230 MPa, not 374.

- **Different time.** The certificate test lasts seconds, in air. In brine, a crack under steady tension grows slowly until the part breaks. Twenty years is a long time for that.

- **Average against weakest.** The average bar says nothing about the weakest liner in an order.

Most liners would probably survive 2,000 psi. From the burst tests, we estimate that about 1 in 100 unproofed liners would fail within the specified duty at 2,000 psi, and about 1 in 1,000 at 1,500 psi. These are extrapolations from 11 bursts and are given for information only. The specification (5.1, 5.2) does not accept a sample statistic as the basis for life. It asks for a proof test that shows each liner is good enough.

(picture: Stress map next to the electrode hole. Tension peaks at the bore edge of the hole and stays high along the hole wall to the outside.)

**Figure 2.** Tension in the liner at 10.3 MPa (1,500 psi) with the clamp on, cut through the electrode hole. One quarter of the section is shown.

#### 2. What we tested

##### Flexure bars (TR-26-118, ASTM C1161 size B)

Labels, gauge settings and charts are in psi where Prairie Fork works in psi. 1,000 psi is 6.89 MPa.

All bars came from lot 2602, the same kiln load as the test liners. We worked out stress from the recorded loads. The 30 air bars average 374 MPa with a standard deviation of 26 MPa, which agrees with the certificate.

**Table 1.** Bar tests

| **Set** | **Condition**                    | **Tested** | **Used** | **Used for**                  | **Mean strength (MPa)**        |
|---------|----------------------------------|------------|----------|-------------------------------|--------------------------------|
| S1      | Dry oil, 22 °C, 240 N/s          | 15         | 15       | Strength with no crack growth | 414 (SD 27)                    |
| S2      | Room air, 22 °C, 36 N/s          | 30         | 30       | Certificate check only        | 374 (SD 26)                    |
| S3      | Brine, 65 °C, five loading rates | 62         | 60       | Crack growth rate             | 263 (slowest) to 337 (fastest) |

Two brine bars are left out. **S3-08**: the frame tripped partway, the bar sat overnight in brine and was loaded again, so it did not see one steady ramp. **S3-19**: it was dropped before the test and broke outside the inner pins from a 210 µm chip.

##### Liner bursts (TR-26-131) and fracture origins (FX-26-044)

Twelve finished liners were burst bare, in 65 °C brine, with the fluid filling the electrode holes. Eleven broke from an electrode hole, at 32.3 to 49.4 MPa (4,680 to 7,170 psi). Ten of those started at core-drill cracks within 0.3 mm of the bore edge. T-10 started at a pore in the hole wall, 1.5 mm out.

**T-07** broke at 28.8 MPa (4,180 psi) from a contact crack on the end face, under a backing ring that had gone in crooked in our rig. Its holes were intact. We count it as a liner whose holes survived to 4,180 psi, not as a hole failure. T-03 and T-04 were ramped at 5 psi/s by mistake. They are kept, and corrected to the 50 psi/s of the others.

(picture: Probability plot of 11 liner bursts with fit, the T-07 survivor, and the much higher prediction from bar tests.)

**Figure 3.** Liner bursts with the Weibull fit. The dashed line is what the bars would have predicted for the liner.

The bars would have predicted a characteristic burst of 63.8 MPa (9,257 psi), about 1.4 times what we measured (44.6 MPa (6,467 psi)). That is why the losses in this report come from the burst tests and not from the bars.

#### 3. How fast cracks grow in brine

Bars loaded slowly broke at lower stress than bars loaded quickly, because the crack had time to grow (Figure 4). The slope of that line gives the crack growth exponent n (ASTM C1368), and the dry-oil bars fix the constant B.

**Does bar data apply to drill cracks?** We checked it against the measured crack depths. The shape factor that links crack depth to strength comes out at 1.27 for the bars and 1.26 for the liners, so the two agree.

(picture: Scatter plot of bar strength against stress rate in brine with fitted line, n of 36, plus air and oil results.)

**Figure 4.** Breaking stress against loading speed. Air and oil points are shifted slightly sideways for clarity.

**Table 2.** Fitted values and their uncertainty

| **Value**                                          | **Best fit**         | **90% interval**                      | **From**                 |
|----------------------------------------------------|----------------------|---------------------------------------|--------------------------|
| Crack growth exponent n                            | 36.2                 | 31.7 to 42.4                          | 60 brine bars            |
| Crack growth constant B (MPa²·s)                   | 4.4                  | 0.4 to 27                             | 60 brine and 15 oil bars |
| Liner Weibull modulus m, corrected for sample size | 10.2                 | 6.6 to 15.2                           | 11 bursts and 1 survivor |
| Liner characteristic burst at 50 psi/s             | 44.6 MPa (6,467 psi) | 42.1 to 46.7 MPa (6,100 to 6,766 psi) | 11 bursts and 1 survivor |

#### 4. What the liner sees in service

- **Pressure.** It pulls hardest at the electrode hole. Tension at the bore edge is 5.5 times the fluid pressure.

- **Clamp.** The 18 kN clamp adds another 12 MPa at the bore edge and 14 MPa farther out along the hole. The liner carries it for life, but it is absent in the bare proof test. The proof pressure has to make up for that.

- **Time above nameplate.** In 2025 header HDR-3 spent 357 of 8,748 valid hours above its 1,250 psi working pressure, up to 1,502 psi. That is 4% of the time but 63% of the crack growth, because growth rises so steeply with stress (Figure 5). We scaled that pattern to each label, as the specification asks. 12 drop-out hours were removed and the rest scaled to a full year.

- **The test of the assembled meter** at 1.5 times nameplate for 10 minutes uses as much life as 1.6 years at nameplate. It should be done once and not repeated without counting it.

**On a header run like HDR-3, a 1,500 psi liner has far more room.** Its working pressure is 1,250 psi and its relief valve lifts at 1,500, so the meter would rarely see its own nameplate pressure. With the same proof test, the calculated life on that duty is over 1,000 years best fit and about 250 years at the 95% lower bound. Figures that long are not predictions. They mean that crack growth does not limit the liner there.

(picture: Line chart of hourly header pressure in 2025 with spikes up to the 1,500 psi relief valve, and stacked bars showing 4 percent of hours above nameplate cause 63 percent of crack growth.)

**Figure 5.** Left: HDR-3 in 2025. Right: share of hours in 2025, and share of 20-year crack growth for a 1,500 psi label.

#### 5. Which label the proof test can support

A liner that survives the proof pressure cannot contain a crack worse than the one that would just have broken. That crack is the starting point. We then add up its growth over 20 years at nameplate, 20 years of time above nameplate and one assembled test, and find the proof pressure that leaves the liner just intact at the end.

We did this at all 1,150 surface points in the stress file. The point that sets the answer is **not** the highest-stressed one at the bore edge. It is about 9 mm out along the hole wall. There the clamp gives a larger share of the service tension, so the bare proof test screens that spot less well. Drill cracks run along the whole hole, so it has to be covered (Figure 6).

(picture: Lines for four labels along the hole wall. The 1,500 psi line stays below 4,650 psi everywhere. The 1,750 psi line is above the stand maximum everywhere.)

**Figure 6.** Proof pressure needed along the electrode hole wall. Dots are points from the stress file.

**Table 3.** Each label against the limits

| **Label (psi)**                       | **1,000** | **1,250** | **1,500** | **1,750**    | **2,000**    |
|---------------------------------------|-----------|-----------|-----------|--------------|--------------|
| Proof pressure needed (psi)           | 3,388     | 3,990     | 4,600     | 5,215        | 5,836        |
| Proof pressure needed (MPa)           | 23.4      | 27.5      | 31.7      | 36.0         | 40.2         |
| Set point with 50 psi tolerance (psi) | 3,438     | 4,040     | 4,650     | 5,265        | 5,886        |
| Within the stand, 4,800 psi?          | Yes       | Yes       | Yes       | No           | No           |
| Expected loss at that set point       | 0.2%      | 0.8%      | 3.4%      | 11.1%        | 29.8%        |
| Within the 5% loss limit?             | Yes       | Yes       | Yes       | No           | No           |
| **Result**                            | fits      | fits      | **fits**  | does not fit | does not fit |

**Table 4.** Assured life of the weakest liner that passes, proofed at 4,650 psi (lowest accepted)

| **Case**                        | **Best fit (years)** | **One-sided 95% lower bound (years)** |
|---------------------------------|----------------------|---------------------------------------|
| 1,500 psi label, specified duty | 29                   | 3.4                                   |
| 1,250 psi label, specified duty | over 1,000           | 260                                   |
| 1,500 psi label, HDR-3 duty     | over 1,000           | 250                                   |

At the 95% bound, a 1,500 psi label would need 33.9 MPa (4,921 psi) of proof, which is above the stand maximum. So 1,500 psi is a best-fit rating with little margin: 1% less proof pressure costs about 29% of the assured life. There is other comfort. At the bore edge, a 1,500 psi liner could start with a crack 369 µm deep and still last the duty. The deepest we found was 159 µm.

#### 6. How to run the proof test

**3,000 psi will not do.** Bare, it puts 114 MPa on the bore edge. The assembled test of a 2,000 psi meter, at the same pressure with the clamp on, puts 126 MPa there. The proof test would be the gentler of the two. Steel bodies tolerate small cracks and alumina does not, so the 1.5 times rule does not carry over. Here 3,000 psi supports none of the five labels.

**Table 5.** Proof recipe for stand PS-3

| **Step**          | **Recommended**                           | **Stand default**     | **Why**                                                |
|-------------------|-------------------------------------------|-----------------------|--------------------------------------------------------|
| **Set-up**        | Bare liner, ends free, fluid in the holes | Same                  | Matches the burst tests                                |
| **Pressure**      | 32.4 ± 0.3 MPa (4,700 ± 50 psi)           | Not set               | 4,600 psi is needed; the stand maximum is 4,800        |
| **Ramp**          | 3.4 MPa/s (500 psi/s)                     | 0.34 MPa/s (50 psi/s) | Less crack growth on the way up                        |
| **Hold**          | 2 s                                       | 10 min                | A longer hold breaks more liners and adds no assurance |
| **Release**       | Dump valve, under 0.5 s                   | 2 min, metering valve | Cracks keep growing while pressure comes off           |
| **Expected loss** | 3.7%                                      | 16.0%                 |                                                        |

Try the recipe on a steel dummy first, to check that the stand holds ±50 psi at that ramp. If it overshoots, 200 psi/s costs almost nothing (3.9% loss). A 10 s hold costs more (5.6%). If a test peaks below 4,650 psi, the liner has not been proofed and must be tested again. The certificate lists 14 finished liners and we burst 12; the other two, if still on hand, would make a good trial.

##### Changes to the build sequence (HP2-R-07)

1.  **Move operation 30 ahead of operation 20.** Fit the electrodes and do any lapping with 45 µm paste first. Clean, dye check the holes, then proof.

2.  **Nothing touches the holes after proof.** Any liner that is lapped, chipped or dropped afterwards goes back through the proof test.

3.  **Control the clamp load.** The specification gives only a nominal 18 kN. Torque alone often scatters by 25%. At 22.5 kN the 1,500 psi label would need 33.8 MPa (4,900 psi) of proof, more than the stand can give. If 18.5 kN cannot be held, use the 1,250 psi label, which is covered up to 28 kN.

4.  **Check that seal and backing rings sit flat,** on the stand and in the body. T-07 shows that a ring cocked by 0.4 mm can crack an end face.

5.  **Run the assembled test once,** at 2,250 psi for the 1,500 psi label.

#### 7. How many liners to buy

At 4,700 psi we expect 3.7% to break, inside the 5% limit (Figure 7). With 12 liners behind it, that estimate is loose: the upper bound is 14%, and there is a 45% chance that the true rate is above 5%.

(picture: Curves of expected loss against proof pressure. At 4,700 psi the fast recipe loses 3.7 percent and the stand default loses 16.0 percent.)

**Figure 7.** Expected loss against proof pressure for the two recipes.

| **For 240 good liners**    |                                                                                                |
|----------------------------|------------------------------------------------------------------------------------------------|
| **Expected to break**      | about 9 of 249                                                                                 |
| **Buy now**                | 264\. Covers a loss rate up to 9%. About 82% likely to be enough, allowing for the uncertainty |
| **Option**                 | 16 more (280 in all). Raises that to about 95%                                                 |
| **When to use the option** | If 5 or more of the first 60 break. We expect 2                                                |

These figures cover breakage at proof only, not handling damage. Holes lapped before proof may break more or less often than the as-drilled holes we tested. If T-07 were counted as a liner failure, the estimate would be 7.6%. Update the rate after the first 60 liners.

#### 8. What it would take to go higher

Two things block 1,750 and 2,000 psi: the stand is not strong enough, and too many liners would break at the proof pressure needed. Both have to be fixed (Table 6).

- **Better holes.** Core-drill undersize, then grind or hone to 6.00 mm, taking off at least 0.2 mm per side to get below the deepest crack we found. Our ground bars have flaws about 56 µm deep, so the 2,000 psi target looks reachable. It is not yet shown.

- **A stronger stand.** It needs about 5,400 psi of working pressure for 1,750 psi, or 6,000 psi for 2,000 psi.

- **New burst tests.** At least 30 liners with the new hole finish, to bring down the uncertainty in the losses.

- **Longer bar tests in brine,** over weeks, to tighten the lower bound on life.

**Table 6.** Needs for the higher labels

|                                                       | **1,750 psi**        | **2,000 psi**        |
|-------------------------------------------------------|----------------------|----------------------|
| **Proof set point**                                   | 36.3 MPa (5,265 psi) | 40.6 MPa (5,886 psi) |
| **Expected loss with today's liners**                 | 11%                  | 30%                  |
| **Liner strength needed to stay at 5% loss**          | 8% higher            | 21% higher           |
| **Mean crack depth that would give it (today 99 µm)** | 84 µm                | 68 µm                |

**Less clamp** also helps. At 9.3 kN, about half of today's load, the 4,700 psi proof would cover 1,750 psi. But pressure on the bore alone pushes back with 8.9 kN in the assembled test, so the seals would have almost nothing left. A chamfer at the bore edge should reduce losses, but would not lower the proof pressure needed, because that is set farther out. **Cutting the time above nameplate** to zero would bring the 1,750 psi need down only to 34.8 MPa (5,054 psi).

#### 9. How sure we are, and the limits of this report

**Table 7.** What moves the proof pressure needed for 1,500 psi (base case 4,600 psi)

| **Change**                                        | **Proof needed (psi)** | **Covered by 4,650?** |
|---------------------------------------------------|------------------------|-----------------------|
| Fluid pressure acts inside the cracks             | 4,408                  | Yes                   |
| Bar strengths corrected to one flaw depth         | 4,592                  | Yes                   |
| True dry strength 2% higher than measured         | 4,692                  | No                    |
| Every hour above nameplate taken at the full 120% | 4,717                  | No                    |
| Clamp 10% high (19.8 kN)                          | 4,720                  | No                    |
| S3-08 and S3-19 put back in                       | 4,721                  | No                    |

None of these cases brings a 1,750 psi label within reach. None rules out the 1,250 psi label, which needs less than 4,150 psi in every case listed. The four that are not covered go over by about 70 psi or less.

**Table 8.** Measured, calculated and assumed

| **Kind**       | **What**                                                                                                                                                                                                                                                                                                                                 |
|----------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Measured**   | Bar loads and sizes; burst pressures; crack depths and origins; density, toughness and modulus on the certificate; HDR-3 pressures                                                                                                                                                                                                       |
| **Calculated** | Bar stresses; n, B and Weibull values; stresses in the liner (Prairie Fork model); proof pressures, assured life, losses, purchase numbers                                                                                                                                                                                               |
| **Assumed**    | Clamp is exactly 18 kN. Production liners match lot 2602. Every year has 2025's pattern of time above nameplate, and hourly averages stand for the pressure. Cracks grow in tap water at room temperature as fast as in 65 °C brine, which overstates losses slightly. No residual, thermal or gland stress. Pressure release is instant |

- **Pressure inside cracks.** Brine could push a crack open from inside. The burst results fit better without this effect (shape factor 1.26 against 1.27 for the bars; with it, 1.05). Leaving it out also gives the higher proof pressure, so we did.

- **Release.** Cracks grow a little while the pressure drops. A liner within a hair of breaking could pass and still fall short. We put the chance at well under one in a million per liner with the dump valve.

- **Temperature.** HDR-3 ran above the 65 °C limit in the specification for 707 hours in 2025, up to 66.2 °C. The effect on this rating is small, but Prairie Fork and Cimarron should agree on the limit.

- **One lot.** Everything here comes from one kiln load. A change to the powder, firing, drilling or drawing needs a new look.

This report describes tests and calculations on lot 2602 for drawing HP2-L-101 Rev B. The life figures are engineering calculations under the stated conditions. They are not a warranty or a guarantee of service life, and they do not cover impact, misassembly, thermal shock or use outside PFI-SPEC-0417 Rev C.

#### Appendix A. Liner burst data

TR-26-131, 21 to 29 April 2026. Bare liners, 65 °C synthetic brine, 30 min soak. Corrected burst = burst × (50/ramp)^(1/(n+1)).

| **Liner** | **Ramp (psi/s)** | **Burst (psi)** | **Burst (MPa)** | **Corrected (psi)** | **Depth (µm)** | **Origin**                                              | **Use**  |
|-----------|------------------|-----------------|-----------------|---------------------|----------------|---------------------------------------------------------|----------|
| T-01      | 50.3             | 5,950           | 41.0            | 5,949               | 104            | 9 o'clock hole, bore edge, row of drill cracks          | failure  |
| T-02      | 49.7             | 6,550           | 45.2            | 6,551               | 85             | 3 o'clock hole, drill crack under a chip                | failure  |
| T-03      | 5                | 5,980           | 41.2            | 6,362               | 88             | 9 o'clock hole, two joined drill cracks                 | failure  |
| T-04      | 5                | 4,680           | 32.3            | 4,979               | 159            | 3 o'clock hole, single drill crack                      | failure  |
| T-05      | 49.7             | 5,710           | 39.4            | 5,711               | 99             | 9 o'clock hole, bore edge, row of drill cracks          | failure  |
| T-06      | 50.4             | 5,420           | 37.4            | 5,419               | 127            | 3 o'clock hole, drill crack under a chip                | failure  |
| T-07      | 49.9             | 4,180           | 28.8            | 4,180               | \-             | End face, contact crack under cocked ring. Holes intact | survivor |
| T-08      | 49.9             | 6,830           | 47.1            | 6,830               | 72             | 9 o'clock hole, single drill crack                      | failure  |
| T-09      | 50.5             | 7,170           | 49.4            | 7,168               | 70             | 3 o'clock hole, bore edge, row of drill cracks          | failure  |
| T-10      | 50.2             | 6,830           | 47.1            | 6,829               | 86             | 9 o'clock hole, pore cluster 1.5 mm from the bore       | failure  |
| T-11      | 49.3             | 6,190           | 42.7            | 6,192               | 100            | 3 o'clock hole, two joined drill cracks                 | failure  |
| T-12      | 50               | 6,090           | 42.0            | 6,090               | 96             | 3 o'clock hole, single drill crack                      | failure  |

#### Appendix B. Flexure bar data

TR-26-118, 16 March to 10 April 2026, with origins from FX-26-044. Rate is the loading rate in N/s; µm is the flaw depth. Origin type: S = at the tensile face, V = inside, E = long edge. Full sizes and loads are in the workbook.

| **Bar** | **Rate** | **MPa** | **Type** | **µm** | **Bar**     | **Rate** | **MPa** | **Type** | **µm** | **Bar** | **Rate** | **MPa** | **Type** | **µm** |
|---------|----------|---------|----------|--------|-------------|----------|---------|----------|--------|---------|----------|---------|----------|--------|
| S1-01   | 240      | 393     | S        | 60     | S2-22       | 36       | 383     | E        | 52     | S3-28   | 2.4      | 276     | S        | 72     |
| S1-02   | 240      | 375     | S        | 60     | S2-23       | 36       | 356     | S        | 62     | S3-29   | 2.4      | 322     | S        | 42     |
| S1-03   | 240      | 415     | S        | 55     | S2-24       | 36       | 394     | S        | 56     | S3-30   | 2.4      | 291     | S        | 59     |
| S1-04   | 240      | 390     | S        | 68     | S2-25       | 36       | 325     | S        | 73     | S3-31   | 2.4      | 311     | S        | 50     |
| S1-05   | 240      | 431     | S        | 48     | S2-26       | 36       | 407     | S        | 48     | S3-32   | 2.4      | 316     | S        | 48     |
| S1-06   | 240      | 422     | S        | 60     | S2-27       | 36       | 368     | S        | 56     | S3-33   | 2.4      | 301     | S        | 58     |
| S1-07   | 240      | 413     | S        | 60     | S2-28       | 36       | 388     | S        | 58     | S3-34   | 2.4      | 283     | S        | 56     |
| S1-08   | 240      | 406     | S        | 53     | S2-29       | 36       | 388     | S        | 48     | S3-35   | 2.4      | 309     | S        | 50     |
| S1-09   | 240      | 402     | S        | 57     | S2-30       | 36       | 359     | S        | 59     | S3-36   | 2.4      | 262     | S        | 72     |
| S1-10   | 240      | 362     | S        | 77     | S3-01       | 0.024    | 260     | S        | 60     | S3-37   | 2.4      | 305     | E        | 57     |
| S1-11   | 240      | 462     | S        | 41     | S3-02       | 0.024    | 229     | S        | 82     | S3-38   | 2.4      | 292     | S        | 57     |
| S1-12   | 240      | 439     | S        | 44     | S3-03       | 0.024    | 267     | S        | 58     | S3-39   | 24       | 316     | S        | 55     |
| S1-13   | 240      | 425     | S        | 53     | S3-04       | 0.024    | 280     | S        | 48     | S3-40   | 24       | 333     | S        | 55     |
| S1-14   | 240      | 434     | S        | 50     | S3-05       | 0.024    | 273     | S        | 52     | S3-41   | 24       | 296     | S        | 70     |
| S1-15   | 240      | 447     | S        | 52     | S3-06       | 0.024    | 264     | S        | 65     | S3-42   | 24       | 325     | S        | 53     |
| S2-01   | 36       | 386     | V        | 84     | S3-07       | 0.024    | 268     | S        | 50     | S3-43   | 24       | 350     | S        | 50     |
| S2-02   | 36       | 334     | S        | 73     | S3-08 (out) | 0.024    | 251     | \-       | \-     | S3-44   | 24       | 336     | E        | 44     |
| S2-03   | 36       | 344     | S        | 68     | S3-09       | 0.024    | 291     | S        | 40     | S3-45   | 24       | 314     | S        | 53     |
| S2-04   | 36       | 401     | S        | 51     | S3-10       | 0.024    | 275     | S        | 45     | S3-46   | 24       | 281     | S        | 74     |
| S2-05   | 36       | 389     | S        | 46     | S3-11       | 0.024    | 256     | E        | 57     | S3-47   | 24       | 320     | S        | 52     |
| S2-06   | 36       | 375     | S        | 56     | S3-12       | 0.024    | 252     | S        | 63     | S3-48   | 24       | 308     | S        | 61     |
| S2-07   | 36       | 378     | V        | 80     | S3-13       | 0.024    | 245     | S        | 61     | S3-49   | 24       | 301     | S        | 65     |
| S2-08   | 36       | 303     | S        | 85     | S3-14       | 0.24     | 297     | S        | 50     | S3-50   | 24       | 329     | S        | 56     |
| S2-09   | 36       | 371     | V        | 84     | S3-15       | 0.24     | 279     | S        | 61     | S3-51   | 240      | 308     | S        | 69     |
| S2-10   | 36       | 378     | V        | 94     | S3-16       | 0.24     | 268     | S        | 60     | S3-52   | 240      | 354     | S        | 50     |
| S2-11   | 36       | 366     | S        | 60     | S3-17       | 0.24     | 293     | S        | 52     | S3-53   | 240      | 336     | S        | 59     |
| S2-12   | 36       | 417     | S        | 47     | S3-18       | 0.24     | 277     | E        | 53     | S3-54   | 240      | 301     | S        | 63     |
| S2-13   | 36       | 361     | S        | 60     | S3-19 (out) | 0.24     | 206     | E        | 210    | S3-55   | 240      | 328     | S        | 59     |
| S2-14   | 36       | 409     | S        | 44     | S3-20       | 0.24     | 256     | S        | 67     | S3-56   | 240      | 357     | S        | 50     |
| S2-15   | 36       | 349     | S        | 66     | S3-21       | 0.24     | 291     | E        | 51     | S3-57   | 240      | 332     | S        | 57     |
| S2-16   | 36       | 398     | S        | 49     | S3-22       | 0.24     | 286     | S        | 47     | S3-58   | 240      | 323     | S        | 62     |
| S2-17   | 36       | 395     | S        | 63     | S3-23       | 0.24     | 307     | S        | 45     | S3-59   | 240      | 345     | S        | 51     |
| S2-18   | 36       | 354     | S        | 67     | S3-24       | 0.24     | 251     | S        | 72     | S3-60   | 240      | 350     | S        | 49     |
| S2-19   | 36       | 369     | E        | 58     | S3-25       | 0.24     | 283     | E        | 54     | S3-61   | 240      | 365     | S        | 50     |
| S2-20   | 36       | 380     | S        | 56     | S3-26       | 0.24     | 271     | S        | 64     | S3-62   | 240      | 341     | S        | 54     |
| S2-21   | 36       | 396     | S        | 50     | S3-27       | 2.4      | 297     | S        | 54     |         |          |         |          |        |

#### Appendix C. Method

- **Bar stress** (C1161): S = 3P(Lo − Li)/(2bd²), spans 40 and 20 mm.

- **Crack growth** (C1368): S = D·(stress rate)^(1/(n+1)), least squares on logs. B = D^(n+1)/\[(n+1)·Si^(n−2)\], where Si is the dry-oil strength.

- **Strength used up by any load history**: S(end)^(n−2) = S(start)^(n−2) − (1/B)·∫σ(t)^n dt.

- **Proof pressure needed**: (k·Pproof)^(n−2) = (1/B)·Σ σ^n·t over the specified duty, with service stress σ = k·P + c. Here k is the tension per unit of fluid pressure and c is the tension from the clamp, both taken from the Prairie Fork stress file at each of 1,150 surface faces. Adding the two peak tensions is never less than the true combined value. Interior elements are less demanding.

- **Losses** (C1239): Weibull fit by maximum likelihood with T-07 as a survivor, and m corrected for small-sample bias. Each recipe is converted to the 50 psi/s burst pressure that causes the same crack growth.

- **Bounds**: 4,000 resampled data sets, 5th or 95th percentile.

- **Stress model checks**: volume matches the Rev B drawing; plain bore hoop stress matches the thick-tube formula; the peak matches the 88 MPa in the memo.

**Workbook:** TCTC-R-26-031_calculations.xlsx. Its “Report index” sheet lists the calculated figures used here with their source cells.

##### Source documents

PFI-SPEC-0417 Rev C; drawing HP2-L-101 Rev B; liner stress memo and data files, Prairie Fork, 9 February 2026; certificate C-26-0219; TR-26-118; TR-26-131; FX-26-044; HDR-3 hourly record for 2025 from Cimarron Basin Water Services, 30 April 2026.
