# What the AI handed in, as text

[Back to the assignment](README.md). This page was made automatically from the files so that they can be read here. Long files are cut, and layout, formulas and pictures are left out. The originals count.

## StretchLock\_Gate3\_calcs.xlsx

[Open the file](output/StretchLock_Gate3_calcs.xlsx) · Excel workbook, 105 KB

**Sheet: Start here**

| StretchLock Gate 3: calculation workbook |   |
|---|---|
| PD-25-07, Gate 3, 10 March 2026. Backs up the gate paper. Every number in the paper is listed on the Trace sheet. |   |
| How to follow a number |   |
| 1 | Find it on Trace. Column F links to the cell where it is calculated; column G names the tests. |
| 2 | On the calculation sheet, test rows are on the left with their original IDs, results on the right. |
| 3 | Change an orange cell on Inputs (density, tolerance, anchor, length) and everything recalculates. |
| Colours |   |
| Blue text | Typed from a source file |
| Black text | Calculated on this sheet |
| Green text | Linked from another sheet |
| Yellow fill | Key result |
| Orange fill | Assumption or design choice |
| Sheets |   |
| Trace | Every number in the paper |
| Inputs | Pattern, house rules, assumptions, chosen dimensions |
| Load and depth | 14 borescope logs, roof load, deepest hole |
| Steel | 48 full bolt pulls, diameter limits, highest pull on the anchor |
| Stretch | 26 coupons, rated stretch |
| Bond | 34 field pulls, hole size, bond per inch |
| Life factor | 20 sustained load tests, ten-year share |
| Anchor and resin | Anchor for C and D, cartridge length |
| Length check | All seven lengths tried |
| Movement | Six extensometers to ten years, X5 alarm |
| Torque | 20 torque tests |
| Flyer | Paul's six lines |
| Mill certs | All eleven heats |
| Movement data | All 403 readings |
| Judgment calls |   |
| 1 | Salt at 135 lb/cu ft. The folder gives no density. |
| 2 | The anchor is sized to hold the full breaking load of the stretch section for all ten years. A bolt that has stretched most of its way is carrying close to that. |
| 3 | Characteristic values (mean less 1.645 sd) are used for bond and for the life factor, as the charter does for strengths. Bond falls as holes get bigger, so it is taken from the fitted line at the design hole size. |
| 4 | Life factor is a straight line on log time. The five tests still hanging are not in the fit; all five are still short of their expected life. |
| 5 | Roof movement is read at the 72 in rod, beside the anchor. Roof-to-floor closure and the 144 and 240 in rods include movement the bolt never sees. |
| 6 | After the first six months, movement is carried forward at a constant rate, except X5, where the rate is climbing and no projection is valid. |
| 7 | 30 CFR 57.3203 is quoted from memory. Check the current text before it goes to Elkhorn. |

**Sheet: Trace**

| Trace: every number in the paper, back to the test it came from |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| "Live value" is linked to the calculation. "In paper" is typed. "Agree?" recomputes. |   |   |   |   |   |   |   |
| No. | Number in the paper | Live value | In paper | Agree? | Calculated at | Test, log or document behind it | Numbers that disagree: |
|   | Recommendation and Gerald's list |   |   |   |   |   | 0 |
| 1 | Deepest hole allowed, in | 78 | 78 | Yes | Load and depth!B26 | BH-10 shale at 90 in, less 12 in (Gerald) |   |
| 2 | Lowest shale, in | 90 | 90 | Yes | Load and depth!B24 | BH-10, roof logs sheet 6 |   |
| 3 | Highest first clay seam, in | 41 | 41 | Yes | Load and depth!B22 | BH-07, roof logs sheet 5 |   |
| 4 | Hole depth, in | 75.5 | 75.5 | Yes | Load and depth!B33 | SL-D-104 dimensions |   |
| 5 | Load to carry with factor 1.5, kip | 17.2969 | 17.3 | Yes | Load and depth!B28 | BH-07 seam; pattern and factor from Gerald; 135 lb/cu ft assumed |   |
| 6 | Minimum yield load, kip | 17.8234 | 17.8 | Yes | Load and depth!B29 | 60 ksi at 0.615 in |   |
| 7 | Salt weight it still passes at, lb/cu ft | 139.11 | 139 | Yes | Load and depth!B31 | Same |   |
| 8 | Ten-year movement, X1, in | 2.3304 | 2.3 | Yes | Movement!B11 | X1, 72 in rod |   |
| 9 | Ten-year movement, X2, in | 3.1584 | 3.2 | Yes | Movement!C11 | X2, 72 in rod, re-zero of 16 Jul 2025 added back |   |
| 10 | Ten-year movement, X3, in (worst of the entries and crosscuts) | 3.4003 | 3.4 | Yes | Movement!D11 | X3, 72 in rod |   |
| 11 | Ten-year movement, X6, in | 2.7953 | 2.8 | Yes | Movement!G11 | X6, 72 in rod |   |
| 12 | Ten-year movement, X4, in | 5.3635 | 5.4 | Yes | Movement!E11 | X4, 72 in rod |   |
| 13 | Intersection shortfall, in | 1.6391 | 1.6 | Yes | Movement!E14 | X4 less rated stretch |   |
| 14 | X4 reaches rated stretch, years | 6.4905 | 6.5 | Yes | Movement!E15 | X4 |   |
| 15 | Hole needed to cover an intersection: past limit by, in | 17.8305 | 18 | Yes | Length check!G19 | X4, coupons CD-01 to CD-12 |   |
| 16 | X5 gain in four weeks, in | 0.247 | 0.25 | Yes | Movement!B22 | X5 readings 26 Jan and 23 Feb 2026 (source rows 377 and 400) |   |
| 17 | X5, times its steady rate | 9.5669 | 10 | Yes | Movement!B24 | X5, against 5 May to 6 Oct 2025 |   |
|   | Why D and not C |   |   |   |   |   |   |
| 18 | A stretch, in | 0.1875 | 0.19 | Yes | Steel!P6 | A-01 to A-12 |   |
| 19 | B stretch, in | 0.0567 | 0.06 | Yes | Steel!P7 | B-01 to B-12 |   |
| 20 | Highest pull C can exert, kip | 47.5516 | 47.6 | Yes | Steel!P25 | C-01 to C-12 break ratio; heat KN41388 |   |
| 21 | Highest pull D can exert, kip | 34.1962 | 34.2 | Yes | Steel!P24 | D stretch breaks; heat KN41388; 0.635 in |   |
| 22 | Ten-year bond, kip/in | 1.1472 | 1.15 | Yes | Anchor and resin!E8 | E-series slips x SL-01 to SL-15 |   |
| 23 | Anchor C needs, in | 42 | 42 | Yes | Anchor and resin!D10 | Same |   |
| 24 | Anchor D needs, in | 29.8087 | 29.8 | Yes | Anchor and resin!E9 | Same. 30 used |   |
| 25 | D anchor on averages, in | 25.8394 | 26 | Yes | Anchor and resin!E11 | Same, mean values |   |
| 26 | C anchor on averages, in | 35.9003 | 36 | Yes | Anchor and resin!D11 | Same, mean values |   |
| 27 | 30 in anchor holds for ten years, kip | 34.4156 | 34.4 | Yes | Anchor and resin!E19 | Same |   |
| 28 | Top of C stretch section, in | 32.5 | 32.5 | Yes | Anchor and resin!D14 | 6 ft 6 in bolt, 42 in anchor |   |
| 29 | C stretch length left, in | 30 | 30 | Yes | Anchor and resin!D13 | Same |   |
| 30 | C: hole past the depth limit by, in | 9.5 | 9.5 | Yes | Length check!G15 | 7 ft 6 in bolt |   |
|   | Release sheet |   |   |   |   |   |   |
| 31 | Anchor length, in | 30 | 30 | Yes | Inputs!B26 | Set; needed length above |   |
| 32 | Stretch length, in | 42 | 42 | Yes | Inputs!B29 | 6 ft 6 in less tail, runout, anchor |   |
| 33 | Overall length, in | 78 | 78 | Yes | Inputs!B27 | Length check: only length that passes |   |
| 34 | Top of D stretch section, in | 44.5 | 44.5 | Yes | Anchor and resin!E23 | 2.5 in runout + 42 in |   |
| 35 | Diameter lower limit, in | 0.615 | 0.615 | Yes | Inputs!B30 | Must exceed next line |   |
| 36 | Smallest diameter that carries the roof, in | 0.6058 | 0.606 | Yes | Steel!P18 | From required load |   |
| 37 | Diameter upper limit, in | 0.635 | 0.635 | Yes | Inputs!B31 | Must be under next line |   |
| 38 | Largest diameter before thread governs, in | 0.6492 | 0.649 | Yes | Steel!P19 | A-01 to A-12, D-02, D-06, D-09 thread breaks |   |
| 39 | Minimum yield on today's drawing limits, kip | 16.4038 | 16.4 | Yes | Load and depth!B32 | 60 ksi at 0.590 in |   |
| 40 | D bolts that broke at the thread | 3 | 3 | Yes | Steel!P9 | D-02, D-06, D-09 |   |
| 41 | Smallest diameter that broke at the thread, in | 0.6545 | 0.6545 | Yes | Steel!P10 | D-06 |   |
| 42 | Largest diameter that broke in the stretch section, in | 0.6335 | 0.6335 | Yes | Steel!P11 | D-10 |   |
| 43 | Hole the anchor is sized for, in | 1.0755 | 1.076 | Yes | Bond!P10 | 24 Elkhorn holes, 1.030 in bit |   |
| 44 | Elkhorn bits over 1.030 in | 5 | 5 | Yes | Bond!P16 | E-05, E-10, E-12, E-16, E-24 |   |
| 45 | Cartridge, in | 24 | 24 | Yes | Anchor and resin!B30 | Volume at 1.076 in hole |   |
| 46 | Mean stretch at rupture, in | 4.9658 | 4.97 | Yes | Stretch!J14 | CD-01 to CD-12; checked on nine 12 in D bolts |   |
| 47 | as % of 42 in | 0.1182 | 0.118 | Yes | Stretch!J15 | Same |   |
| 48 | Rated stretch, in | 3.7244 | 3.72 | Yes | Stretch!J16 | 75% of the above. Printed as 3.7 |   |
| 49 | Rated stretch if strongest heat, in | 3.5448 | 3.5 | Yes | Stretch!J17 | KN41388 mill elongation |   |
| 50 | Torque, ft-lb | 250 | 250 | Yes | Torque!G11 | TT-01 to TT-10 |   |
| 51 | Bolt tension at that torque, kip | 12.38 | 12.4 | Yes | Torque!G13 | Same |   |
| 52 | Pilot covers, ft of 40 ft wide entry | 250 | 250 | Yes | Load and depth!B36 | 400 bolts at 25 sq ft each |   |
| 53 | Plain #6 bar, minimum yield, kip (flyer line 3) | 26.4 | 26.4 | Yes | Steel!P29 | 60 ksi x 0.44 sq in |   |
| 54 | Highest four-week gain at the five steady stations, in (warning level is 0.05) | 0.044 | 0.044 | Yes | Movement!B29 | X1, X2, X3, X4, X6 after the first six months |   |

… (11 more rows in the original file)

**Sheet: Inputs**

| Inputs, house rules and assumptions |   |   |
|---|---|---|
| Blue = typed from a source document. Orange fill = my assumption, change it here and everything follows. |   |   |
| Item | Value | Source or reason |
| Bolt pattern, along entry, ft | 5 | Gerald Vega email 2 Mar 2026 |
| Bolt pattern, across entry, ft | 5 | Same |
| Factor on dead load | 1.5 | Same |
| Standoff below Upper Shale, in | 12 | Same. Measured from the lowest shale contact logged, one depth for the whole panel |
| Service life, years | 10 | Charter R2; Gerald Vega email |
| Hours in a year | 8760 | 365 x 24 |
| Salt unit weight, lb/cu ft | 135 | ASSUMPTION. Not given in the folder. 135 is solid halite (specific gravity 2.16). See Load and depth for the density at which the bolt no longer passes |
| #6 bar area, sq in | 0.44 | Charter section 4 |
| Specified minimum yield, Grade 60, ksi | 60 | Charter section 4 (grade minimum, not mill value) |
| Characteristic strength, standard deviations from mean | 1.645 | Charter section 4 |
| Rated stretch, share of mean stretch at rupture | 0.75 | Charter section 4 |
| Tail, in | 3.5 | SL-D-104 |
| Runout, in | 2.5 | SL-D-104 |
| Overdrill, in | 1 | SL-D-104 |
| Variant D stretch diameter, drawing nominal, in | 0.625 | SL-D-104 rev 3 |
| Variant D tolerance on drawing today, +/- in | 0.035 | SL-D-104 rev 3 |
| Variant D tolerance proposed, +/- in | 0.01 | SET HERE. Limits it has to stay inside are worked out on the Steel sheet |
| Nominal finishing bit, in | 1 | Charter R5 |
| Bit tolerance, +/- in | 0.03 | 30 CFR 57.3203(d): finishing bits within 0.030 in of the recommended diameter. Quoted from memory, check current text |
| Cartridge diameter, in | 0.906 | Charter R5 |
| Stock cartridge length, in | 24 | Paul Turner email 3 Mar 2026 |
| Anchor length chosen, in | 30 | SET HERE. Required length is on the Anchor and resin sheet |
| Overall length chosen, in | 78 | SET HERE. 6 ft 6 in. See Length check |
| Pilot quantity, bolts | 400 | Charter section 5 |
| Stretch length, in | 42 | Overall less tail, runout and anchor (SL-D-104 note 2) |
| Stretch diameter, lower limit, in | 0.615 |   |
| Stretch diameter, upper limit, in | 0.635 |   |

**Sheet: Load and depth**

| Roof load and the deepest hole allowed |   |   |   |   |   |
|---|---|---|---|---|---|
| Source: Elkhorn\_4South\_roof\_logs.pdf, holes BH-01 to BH-14, Dec 2025. Depths are inches above roof line. |   |   |   |   |   |
| Hole | Location | First clay seam, in | Upper Shale base, in | PDF sheet |   |
| BH-01 | Entry 1, XC 5 | 24 | 104 | 2 |   |
| BH-02 | Entry 2, XC 6 | 31 | 110 | 2 |   |
| BH-03 | Entry 4, XC 7 | 28 | 98 | 3 |   |
| BH-04 | Entry 3, XC 8 | 36 | 113 | 3 |   |
| BH-05 | Entry 1, XC 9 | 38 | 101 | 4 |   |
| BH-06 | Entry 4, XC 9 | 33 | 96 | 4 |   |
| BH-07 | Entry 2, XC 11 | 41 | 107 | 5 |   |
| BH-08 | Entry 3, XC 12 | 29 | 99 | 5 |   |
| BH-09 | Entry 1, XC 13 | 27 | 93 | 6 |   |
| BH-10 | Entry 2, XC 14 | 35 | 90 | 6 |   |
| BH-11 | XC 14, between 2 and 3 | 39 | 102 | 7 |   |
| BH-12 | Entry 4, XC 15 | 22 | 109 | 7 |   |
| BH-13 | Entry 3, XC 16 | 30 | 95 | 8 |   |
| BH-14 | Entry 3, XC 18 | 37 | 106 | 8 |   |
| Results |   |   |   |   |   |
| Thickest roof below first clay seam, in | 41 |   |   |   | Gerald: use the thickest logged |
| logged in | BH-07 |   |   |   |   |
| Lowest Upper Shale contact, in | 90 |   |   |   | Gerald: lowest place logged |
| logged in | BH-10 |   |   |   |   |
| Deepest hole allowed, in | 78 |   |   |   | Lowest shale less 12 in standoff |
| Dead load per bolt, kip | 11.5312 |   |   |   | Pattern area x seam height x unit weight |
| Required minimum yield load, kip (R3) | 17.2969 |   |   |   | Dead load x 1.5 |
| Minimum yield load of D at proposed lower limit, kip | 17.8234 |   |   |   | 60 ksi x smallest area (charter section 4) |
| factor actually carried | 1.5457 |   |   |   | Gerald asks 1.5 |
| salt unit weight at which D stops passing, lb/cu ft | 139.11 |   |   |   | Assumed 135 |
| Minimum yield load of D at today's drawing limit, kip | 16.4038 |   |   |   | 0.590 in. Fails R3: this is one reason the tolerance has to close up |
| Hole depth for the chosen bolt, in | 75.5 |   |   |   | Overall less tail plus overdrill (SL-D-104) |
| spare below the depth limit, in | 2.5 |   |   |   |   |
| Pilot run covers, ft of 40 ft wide entry | 250 |   |   |   |   |

**Sheet: Steel**

| Full bolt pulls: which part breaks, and what diameter keeps the break in the stretch section |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: LT-25-118, tab "Full bolt pulls". "Effective area" = peak load / mill tensile of that heat, so strong and soft heats can be compared. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Specimen | Variant | Heat | Stretch dia, in | Peak load, kip | Stretch at rupture, in | Broke at | Mill tensile, ksi | Stretch area, sq in | Effective area, sq in | Thread breaks, Gr 60 | Stretch breaks, D: load / (tensile x area) | Stretch breaks, C: load / (tensile x area) | Results |   |   |
| A-01 | A | KN40731 | #6 | 33.3 | 0.17 | Thread, first engaged | 99 | 0.44 | 0.3364 | 0.3364 |   |   | A: mean stretch at rupture, 12 in section, in | 0.1875 | 12 of 12 broke in thread |
| A-02 | A | KN41127 | #6 | 34.3 | 0.15 | Thread, first engaged | 102.4 | 0.44 | 0.335 | 0.335 |   |   | B: mean stretch at rupture, in | 0.0567 | 12 of 12 broke in thread |
| A-03 | A | KN41055 | #6 | 32.9 | 0.16 | Thread, first engaged | 98.1 | 0.44 | 0.3354 | 0.3354 |   |   | C: mean peak load, kip | 43.9417 | 12 of 12 broke in stretch section |
| A-04 | A | KN40892 | #6 | 33.5 | 0.26 | Thread, first engaged | 100.6 | 0.44 | 0.333 | 0.333 |   |   | D: thread breaks out of 12 | 3 | D-02, D-06, D-09 |
| A-05 | A | KN40731 | #6 | 33.2 | 0.17 | Thread, first engaged | 99 | 0.44 | 0.3354 | 0.3354 |   |   | D: smallest diameter that broke at the thread, in | 0.6545 | D-06 |
| A-06 | A | KN41127 | #6 | 34.2 | 0.17 | Thread, first engaged | 102.4 | 0.44 | 0.334 | 0.334 |   |   | D: largest diameter that broke in the stretch section, in | 0.6335 | D-10 |
| A-07 | A | KN41055 | #6 | 32.9 | 0.21 | Thread, first engaged | 98.1 | 0.44 | 0.3354 | 0.3354 |   |   | D: mean stretch, stretch-section breaks only, in | 1.7367 | 9 bolts. Mei's D average (1.53) mixes in the 3 thread breaks |
| A-08 | A | KN40892 | #6 | 33.8 | 0.21 | Thread, first engaged | 100.6 | 0.44 | 0.336 | 0.336 |   |   | 3/4-10 thread effective area: mean, sq in | 0.335 | 15 Grade 60 thread breaks (A and D) |
| A-09 | A | KN40731 | #6 | 33.1 | 0.21 | Thread, first engaged | 99 | 0.44 | 0.3343 | 0.3343 |   |   | 3/4-10 thread effective area: standard deviation | 0.001 |   |
| A-10 | A | KN41127 | #6 | 34.3 | 0.18 | Thread, first engaged | 102.4 | 0.44 | 0.335 | 0.335 |   |   | 3/4-10 thread effective area: characteristic, sq in | 0.3334 | Mean less 1.645 sd. The bar itself is 0.44: the thread is three quarters of it |
| A-11 | A | KN41055 | #6 | 33 | 0.19 | Thread, first engaged | 98.1 | 0.44 | 0.3364 | 0.3364 |   |   | D stretch break ratio: upper, mean plus 1.645 sd | 1.0073 | Highest load the turned section can throw at the thread and the anchor |
| A-12 | A | KN40892 | #6 | 33.8 | 0.17 | Thread, first engaged | 100.6 | 0.44 | 0.336 | 0.336 |   |   | C stretch break ratio: upper, mean plus 1.645 sd | 1.0081 |   |
| B-01 | B | TR22615 | #6 | 36.2 | 0.04 | Thread, first engaged | 108.3 | 0.44 | 0.3343 |   |   |   | Smallest diameter that carries the roof (R3), in | 0.6058 | From Load and depth |
| B-02 | B | TR22690 | #6 | 37.2 | 0.06 | Thread, first engaged | 111 | 0.44 | 0.3351 |   |   |   | Largest diameter that keeps the break out of the thread, in | 0.6492 | Heat cancels out: thread and stretch section are the same bar |
| B-03 | B | TR22744 | #6 | 38.4 | 0.05 | Thread, first engaged | 114.6 | 0.44 | 0.3351 |   |   |   | Proposed lower limit, in | 0.615 | OK, above the smallest |
| B-04 | B | TR22615 | #6 | 36.8 | 0.06 | Thread, first engaged | 108.3 | 0.44 | 0.3398 |   |   |   | Proposed upper limit, in | 0.635 | OK, below the largest |
| B-05 | B | TR22690 | #6 | 37.3 | 0.06 | Thread, first engaged | 111 | 0.44 | 0.336 |   |   |   | Thread strength over stretch section at upper limit | 0.0451 | Margin left against a thread break |
| B-06 | B | TR22744 | #6 | 38.7 | 0.05 | Thread, first engaged | 114.6 | 0.44 | 0.3377 |   |   |   | Lab D bolts that would be rejected at the proposed limits | 3 | D-02, D-06, D-09: the same three that broke at the thread |
| B-07 | B | TR22615 | #6 | 36.3 | 0.05 | Thread, first engaged | 108.3 | 0.44 | 0.3352 |   |   |   | Highest pull D can exert, kip | 34.1962 | Strongest heat, upper diameter limit, upper break ratio |
| B-08 | B | TR22690 | #6 | 36.9 | 0.06 | Thread, first engaged | 111 | 0.44 | 0.3324 |   |   |   | Highest pull C can exert, kip | 47.5516 | Strongest heat, full #6 area |
| B-09 | B | TR22744 | #6 | 38.6 | 0.05 | Thread, first engaged | 114.6 | 0.44 | 0.3368 |   |   |   | Lowest pull C would exert with the softest heat, kip | 42.7166 | KN40718 |
| B-10 | B | TR22615 | #6 | 36.5 | 0.07 | Thread, first engaged | 108.3 | 0.44 | 0.337 |   |   |   | Standard #6 Grade 60 bolt: thread strength, softest heat, kip | 32.1036 | For flyer line 3 |
| B-11 | B | TR22690 | #6 | 37.3 | 0.06 | Thread, first engaged | 111 | 0.44 | 0.336 |   |   |   | StretchLock D: stretch section strength, softest heat, lower limit, kip | 28.6066 | For flyer line 3 |
| B-12 | B | TR22744 | #6 | 38.5 | 0.07 | Thread, first engaged | 114.6 | 0.44 | 0.336 |   |   |   | Standard #6 Grade 60 bolt: minimum yield, full bar / thread, kip | 26.4 | For flyer line 3. 26.4 on the bar; about 20 at the thread |
| C-01 | C | KN40731 | #6 | 43.5 | 1.93 | Stretch section | 99 | 0.44 | 0.4394 |   |   | 0.9986 |   |   |   |
| C-02 | C | KN41127 | #6 | 44.7 | 1.87 | Stretch section | 102.4 | 0.44 | 0.4365 |   |   | 0.9921 |   |   |   |
| C-03 | C | KN41055 | #6 | 43.3 | 1.79 | Stretch section | 98.1 | 0.44 | 0.4414 |   |   | 1.0032 |   |   |   |
| C-04 | C | KN40892 | #6 | 44 | 1.85 | Stretch section | 100.6 | 0.44 | 0.4374 |   |   | 0.994 |   |   |   |
| C-05 | C | KN40731 | #6 | 43.7 | 1.73 | Stretch section | 99 | 0.44 | 0.4414 |   |   | 1.0032 |   |   |   |
| C-06 | C | KN41127 | #6 | 45 | 1.73 | Stretch section | 102.4 | 0.44 | 0.4395 |   |   | 0.9988 |   |   |   |
| C-07 | C | KN41055 | #6 | 42.5 | 1.83 | Stretch section | 98.1 | 0.44 | 0.4332 |   |   | 0.9846 |   |   |   |
| C-08 | C | KN40892 | #6 | 44.3 | 1.84 | Stretch section | 100.6 | 0.44 | 0.4404 |   |   | 1.0008 |   |   |   |
| C-09 | C | KN40731 | #6 | 43.7 | 1.8 | Stretch section | 99 | 0.44 | 0.4414 |   |   | 1.0032 |   |   |   |
| C-10 | C | KN41127 | #6 | 45.3 | 1.84 | Stretch section | 102.4 | 0.44 | 0.4424 |   |   | 1.0054 |   |   |   |
| C-11 | C | KN41055 | #6 | 43.2 | 1.85 | Stretch section | 98.1 | 0.44 | 0.4404 |   |   | 1.0008 |   |   |   |
| C-12 | C | KN40892 | #6 | 44.1 | 1.78 | Stretch section | 100.6 | 0.44 | 0.4384 |   |   | 0.9963 |   |   |   |
| D-01 | D | KN40892 | 0.6215 | 30.3 | 1.75 | Stretch section | 100.6 | 0.3034 | 0.3012 |   | 0.9928 |   |   |   |   |
| D-02 | D | KN40731 | 0.655 | 33.1 | 0.78 | Thread, first engaged | 99 | 0.337 | 0.3343 | 0.3343 |   |   |   |   |   |
| D-03 | D | KN41127 | 0.6265 | 31.6 | 1.74 | Stretch section | 102.4 | 0.3083 | 0.3086 |   | 1.001 |   |   |   |   |
| D-04 | D | KN41055 | 0.618 | 29.3 | 1.75 | Stretch section | 98.1 | 0.3 | 0.2987 |   | 0.9957 |   |   |   |   |
| D-05 | D | KN40892 | 0.6305 | 31.1 | 1.8 | Stretch section | 100.6 | 0.3122 | 0.3091 |   | 0.9902 |   |   |   |   |
| D-06 | D | KN40731 | 0.6545 | 33.1 | 1.12 | Thread, first engaged | 99 | 0.3364 | 0.3343 | 0.3343 |   |   |   |   |   |
| D-07 | D | KN41127 | 0.6235 | 31.5 | 1.69 | Stretch section | 102.4 | 0.3053 | 0.3076 |   | 1.0075 |   |   |   |   |
| D-08 | D | KN41055 | 0.628 | 30.5 | 1.74 | Stretch section | 98.1 | 0.3097 | 0.3109 |   | 1.0037 |   |   |   |   |
| D-09 | D | KN40892 | 0.6585 | 33.6 | 0.78 | Thread, first engaged | 100.6 | 0.3406 | 0.334 | 0.334 |   |   |   |   |   |
| D-10 | D | KN40731 | 0.6335 | 31 | 1.77 | Stretch section | 99 | 0.3152 | 0.3131 |   | 0.9934 |   |   |   |   |
| D-11 | D | KN41127 | 0.6195 | 30.8 | 1.68 | Stretch section | 102.4 | 0.3014 | 0.3008 |   | 0.9979 |   |   |   |   |
| D-12 | D | KN41055 | 0.625 | 30.1 | 1.71 | Stretch section | 98.1 | 0.3068 | 0.3068 |   | 1.0001 |   |   |   |   |

**Sheet: Stretch**

| Stretch: why the 12 in lab percentage cannot be carried over to a longer bolt |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|
| Source: LT-25-118, tab "Coupons". Both gauges span the same break, so local necking is in both and even stretch is the difference. |   |   |   |   |   |   |   |   |   |
| Coupon | Bar | Heat | Length after break, 2 in gauge | Length after break, 8 in gauge | Stretch over 2 in, in | Stretch over 8 in, in | Results |   |   |
| CD-01 | D stretch bar, Gr 60 turned | KN40731 | 2.68 | 9.32 | 0.68 | 1.32 | D bar: even stretch per inch of length | 0.1075 | CD-01 to CD-12 |
| CD-02 | D stretch bar, Gr 60 turned | KN40892 | 2.63 | 9.28 | 0.63 | 1.28 | D bar: extra stretch at the neck, in | 0.4508 | Happens once, however long the bolt is |
| CD-03 | D stretch bar, Gr 60 turned | KN41055 | 2.62 | 9.29 | 0.62 | 1.29 | C bar (#6 Gr 60): even stretch per inch | 0.1079 | CC-01 to CC-08 |
| CD-04 | D stretch bar, Gr 60 turned | KN41127 | 2.64 | 9.33 | 0.64 | 1.33 | C bar: extra stretch at the neck, in | 0.5429 |   |
| CD-05 | D stretch bar, Gr 60 turned | KN40731 | 2.67 | 9.27 | 0.67 | 1.27 | Check, D: predicted stretch at 12 in, in | 1.7408 | Coupon formula |
| CD-06 | D stretch bar, Gr 60 turned | KN40892 | 2.7 | 9.32 | 0.7 | 1.32 | Check, D: measured on 12 in bolts, in | 1.7367 | Nine D bolts that broke in the stretch section |
| CD-07 | D stretch bar, Gr 60 turned | KN41055 | 2.67 | 9.34 | 0.67 | 1.34 | Check, C: predicted / measured at 12 in, in | 1.8379 | Measured 1.82 on C-01 to C-12 |
| CD-08 | D stretch bar, Gr 60 turned | KN41127 | 2.66 | 9.31 | 0.66 | 1.31 | Stretch length supplied, in | 42 | Inputs |
| CD-09 | D stretch bar, Gr 60 turned | KN40731 | 2.71 | 9.36 | 0.71 | 1.36 | D: mean stretch at rupture at that length, in | 4.9658 | Calculated. No full-length bolt has been pulled: the 60-kip frame takes 12 in |
| CD-10 | D stretch bar, Gr 60 turned | KN40892 | 2.66 | 9.3 | 0.66 | 1.3 | as % of stretch length | 0.1182 | Not the 14 to 15% seen on 12 in |
| CD-11 | D stretch bar, Gr 60 turned | KN41055 | 2.72 | 9.37 | 0.72 | 1.37 | D: RATED STRETCH, in | 3.7244 | Charter section 4: 75% of the mean. Published as 3.7 |
| CD-12 | D stretch bar, Gr 60 turned | KN41127 | 2.63 | 9.24 | 0.63 | 1.24 | If the strongest heat were used: rated stretch, in | 3.5448 | Scaled by mill elongation, KN41388 against the four tested heats. Still has to beat the worst crosscut |
| CC-01 | #6 Gr 60, as rolled | KN40731 | 2.74 | 9.4 | 0.74 | 1.4 | Flyer: 15% of 48 in, in | 7.2 | How "over 6 inches" was reached. Both the 15% and the 48 in are wrong for this bolt |
| CC-02 | #6 Gr 60, as rolled | KN40892 | 2.75 | 9.38 | 0.75 | 1.38 |   |   |   |
| CC-03 | #6 Gr 60, as rolled | KN41055 | 2.75 | 9.42 | 0.75 | 1.42 |   |   |   |
| CC-04 | #6 Gr 60, as rolled | KN41127 | 2.75 | 9.37 | 0.75 | 1.37 |   |   |   |
| CC-05 | #6 Gr 60, as rolled | KN40731 | 2.75 | 9.38 | 0.75 | 1.38 |   |   |   |
| CC-06 | #6 Gr 60, as rolled | KN40892 | 2.82 | 9.47 | 0.82 | 1.47 |   |   |   |
| CC-07 | #6 Gr 60, as rolled | KN41055 | 2.74 | 9.41 | 0.74 | 1.41 |   |   |   |
| CC-08 | #6 Gr 60, as rolled | KN41127 | 2.77 | 9.42 | 0.77 | 1.42 |   |   |   |
| CB-01 | #6 Gr 75, as rolled | TR22615 | 2.6 | 9.06 | 0.6 | 1.06 |   |   |   |
| CB-02 | #6 Gr 75, as rolled | TR22690 | 2.6 | 9.04 | 0.6 | 1.04 |   |   |   |
| CB-03 | #6 Gr 75, as rolled | TR22744 | 2.55 | 9.01 | 0.55 | 1.01 |   |   |   |
| CB-04 | #6 Gr 75, as rolled | TR22615 | 2.57 | 9.03 | 0.57 | 1.03 |   |   |   |
| CB-05 | #6 Gr 75, as rolled | TR22690 | 2.58 | 9.07 | 0.58 | 1.07 |   |   |   |
| CB-06 | #6 Gr 75, as rolled | TR22744 | 2.59 | 9.03 | 0.59 | 1.03 |   |   |   |

**Sheet: Bond**

| Resin bond in salt, per inch actually bonded |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: FT-25-41, tab "Tests". Re-sorted: Elkhorn slips first, then Elkhorn tests stopped by the crew, then gypsum. |   |   |   |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Horizon, in | Bit, in | Hole, in | Hole less bit, in | Cartridge dia, in | Cartridge length, in | Nominal bond, in | How it ended | Max load, kip | Real bonded length, in | Bond, kip per real in | Kip per nominal in | Results |   |   |
| E-01 | 54 | 1.03 | 1.063 | 0.033 | 0.906 | 6.4 | 12 | Slipped | 23.5 | 9.2206 | 2.5487 | 1.9583 | Elkhorn pulls that slipped (used) | 22 | 22 of 24. E-18 and E-19 were stopped at 29.1 kip because the bar was yielding (head moved 0.4 in with no load gain), so they do not measure the resin |
| E-02 | 66 | 1.022 | 1.06 | 0.038 | 0.906 | 6.4 | 12 | Slipped | 22.3 | 9.3248 | 2.3915 | 1.8583 | Mean hole oversize in salt, in | 0.039 | All 24 Elkhorn holes |
| E-03 | 54 | 0.976 | 1.019 | 0.043 | 0.906 | 6.4 | 12 | Slipped | 27.9 | 10.9872 | 2.5393 | 2.325 | Standard deviation, in | 0.0039 |   |
| E-04 | 60 | 0.998 | 1.041 | 0.043 | 0.906 | 6.4 | 12 | Slipped | 23.5 | 10.0359 | 2.3416 | 1.9583 | Largest bit allowed, in | 1.03 | Inputs |
| E-05 | 54 | 1.044 | 1.085 | 0.041 | 0.906 | 6.4 | 12 | Slipped | 19.1 | 8.5143 | 2.2433 | 1.5917 | HOLE THE ANCHOR IS SIZED FOR, in | 1.0755 | Largest allowed bit + mean oversize + 1.645 sd |
| E-06 | 54 | 1.008 | 1.045 | 0.037 | 0.906 | 6.4 | 12 | Slipped | 24.9 | 9.8784 | 2.5206 | 2.075 | Bond against hole size: slope | -6.181 | Straight-line fit, bigger holes hold less per inch |
| E-07 | 54 | 1.012 | 1.05 | 0.038 | 0.906 | 6.4 | 12 | Slipped | 23.2 | 9.6876 | 2.3948 | 1.9333 | Bond against hole size: intercept | 8.9669 |   |
| E-08 | 66 | 0.99 | 1.029 | 0.039 | 0.906 | 6.4 | 12 | Slipped | 27.9 | 10.5359 | 2.6481 | 2.325 | Scatter about the line, kip/in | 0.1381 |   |
| E-09 | 66 | 0.985 | 1.031 | 0.046 | 0.906 | 6.4 | 12 | Slipped | 27.3 | 10.4495 | 2.6126 | 2.275 | Mean bond at that hole size, kip/in | 2.3191 |   |
| E-10 | 54 | 1.04 | 1.074 | 0.034 | 0.906 | 6.4 | 12 | Slipped | 22.4 | 8.8552 | 2.5296 | 1.8667 | CHARACTERISTIC BOND at that hole size, kip/in | 2.0919 | Short-term. Life factor is on the next sheet |
| E-11 | 54 | 0.988 | 1.025 | 0.037 | 0.906 | 6.4 | 12 | Slipped | 28.5 | 10.7124 | 2.6605 | 2.375 | Elkhorn bits over the limit when miked | 5 | E-05, E-10, E-12, E-16, E-24 |
| E-12 | 66 | 1.036 | 1.079 | 0.043 | 0.906 | 6.4 | 12 | Slipped | 18.5 | 8.6974 | 2.1271 | 1.5417 | Characteristic bond, all 22 slips, hole ignored, kip/in | 2.1616 | Cross-check only |
| E-13 | 54 | 1.018 | 1.061 | 0.043 | 0.906 | 6.4 | 12 | Slipped | 21.9 | 9.2898 | 2.3574 | 1.825 | NOT USED: report average over both sites, kip/nominal in | 2.6044 | FT-25-41 Method tab. Mixes gypsum with salt, counts nominal length, includes stopped tests. Overstates salt by about a quarter |
| E-14 | 66 | 1 | 1.036 | 0.036 | 0.906 | 6.4 | 12 | Slipped | 28.3 | 10.239 | 2.7639 | 2.3583 | Gypsum mean bond, slipped tests, kip/in | 4.7827 | G-01 to G-08. Twice salt, but short-term only: no sustained tests and no roof movement data in gypsum |
| E-15 | 60 | 1.026 | 1.064 | 0.038 | 0.906 | 6.4 | 12 | Slipped | 21.8 | 9.1863 | 2.3731 | 1.8167 |   |   |   |
| E-16 | 54 | 1.048 | 1.091 | 0.043 | 0.906 | 6.4 | 12 | Slipped | 17.8 | 8.3379 | 2.1348 | 1.4833 |   |   |   |
| E-17 | 60 | 1.005 | 1.046 | 0.041 | 0.906 | 6.4 | 12 | Slipped | 24.6 | 9.8398 | 2.5001 | 2.05 |   |   |   |
| E-20 | 66 | 1.002 | 1.035 | 0.033 | 0.906 | 6.4 | 12 | Slipped | 27.8 | 10.2805 | 2.7041 | 2.3167 |   |   |   |
| E-21 | 66 | 1 | 1.042 | 0.042 | 0.906 | 6.4 | 12 | Slipped | 26.4 | 9.9961 | 2.641 | 2.2 |   |   |   |
| E-22 | 54 | 1.015 | 1.054 | 0.039 | 0.906 | 6.4 | 12 | Slipped | 25.2 | 9.5396 | 2.6416 | 2.1 |   |   |   |
| E-23 | 54 | 0.995 | 1.036 | 0.041 | 0.906 | 6.4 | 12 | Slipped | 22.9 | 10.239 | 2.2365 | 1.9083 |   |   |   |
| E-24 | 60 | 1.033 | 1.076 | 0.043 | 0.906 | 6.4 | 12 | Slipped | 20.4 | 8.7915 | 2.3204 | 1.7 |   |   |   |
| E-18 | 66 | 0.974 | 1.006 | 0.032 | 0.906 | 6.4 | 12 | Stopped by crew | 29.1 | 11.6273 | 2.5027 | 2.425 |   |   |   |
| E-19 | 60 | 0.978 | 1.012 | 0.034 | 0.906 | 6.4 | 12 | Stopped by crew | 29.1 | 11.3239 | 2.5698 | 2.425 |   |   |   |
| G-01 | 48 | 1.001 | 1.025 | 0.024 | 0.906 | 3.2 | 6 | Slipped | 27.2 | 5.3562 | 5.0782 | 4.5333 |   |   |   |
| G-02 | 48 | 0.998 | 1.02 | 0.022 | 0.906 | 3.2 | 6 | Slipped | 26.5 | 5.4703 | 4.8444 | 4.4167 |   |   |   |
| G-03 | 48 | 1.005 | 1.034 | 0.029 | 0.906 | 3.2 | 6 | Slipped | 25.9 | 5.1612 | 5.0182 | 4.3167 |   |   |   |
| G-04 | 48 | 0.993 | 1.014 | 0.021 | 0.906 | 3.2 | 6 | Slipped | 27.4 | 5.6129 | 4.8816 | 4.5667 |   |   |   |
| G-05 | 48 | 0.992 | 1.012 | 0.02 | 0.906 | 3.2 | 6 | Slipped | 26.8 | 5.6619 | 4.7334 | 4.4667 |   |   |   |
| G-06 | 48 | 0.994 | 1.01 | 0.016 | 0.906 | 3.2 | 6 | Slipped | 27.1 | 5.7117 | 4.7446 | 4.5167 |   |   |   |
| G-07 | 48 | 1.004 | 1.03 | 0.026 | 0.906 | 3.2 | 6 | Slipped | 24.7 | 5.2463 | 4.7081 | 4.1167 |   |   |   |
| G-08 | 48 | 0.993 | 1.009 | 0.016 | 0.906 | 3.2 | 6 | Slipped | 24.4 | 5.7369 | 4.2532 | 4.0667 |   |   |   |
| G-09 | 48 | 1.005 | 1.023 | 0.018 | 0.906 | 6.4 | 12 | Stopped by crew | 29.2 | 10.8026 | 2.703 | 2.4333 |   |   |   |
| G-10 | 48 | 1.011 | 1.033 | 0.022 | 0.906 | 6.4 | 12 | Stopped by crew | 29.1 | 10.3644 | 2.8077 | 2.425 |   |   |   |

**Sheet: Life factor**

| How much of the short-term bond is left after ten years under load |   |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Source: LT-25-118, tab "Sustained load", data through 27 Feb 2026. Elkhorn salt blocks, 1.04 in holes, 70 F. |   |   |   |   |   |   |   |   |   |   |   |   |
| Test | Block | Short-term, kip | Held, kip | Start | Hours | Status | Held / short-term | log10 hours | Expected to fail at, hours | Results |   |   |
| SL-01 | EB-3 | 27 | 24.4 | 2025-08-08 | 7.9 | Pulled out | 0.9037 | 0.8976 | 6.3837 | Fit: loss per tenfold increase in time | -0.0815 | 15 anchors that pulled out, SL-01 to SL-15 |
| SL-02 | EB-3 | 27.2 | 24.4 | 2025-08-08 | 4.4 | Pulled out | 0.8971 | 0.6435 | 7.7022 | Fit: intercept | 0.9693 |   |
| SL-03 | EB-4 | 25.8 | 21.8 | 2025-08-08 | 46 | Pulled out | 0.845 | 1.6628 | 33.568 | Scatter about the line | 0.011 |   |
| SL-04 | EB-4 | 26.8 | 22.6 | 2025-08-08 | 35 | Pulled out | 0.8433 | 1.5441 | 35.1976 | Hours in the service life | 87600 |   |
| SL-05 | EB-5 | 26.6 | 22.6 | 2025-08-07 | 32 | Pulled out | 0.8496 | 1.5051 | 29.4243 | Share held for ten years, mean | 0.5665 |   |
| SL-06 | EB-5 | 27.2 | 21.6 | 2025-08-07 | 253 | Pulled out | 0.7941 | 2.4031 | 141.205 | SHARE HELD FOR TEN YEARS, characteristic | 0.5484 | Mean less 1.645 x scatter |
| SL-07 | EB-6 | 26 | 20.8 | 2025-08-07 | 107 | Pulled out | 0.8 | 2.0294 | 119.582 | Longest failed test, hours | 1936 | SL-15 |
| SL-08 | EB-6 | 25.3 | 20.4 | 2025-08-07 | 157 | Pulled out | 0.8063 | 2.1959 | 100.013 | Extrapolation, times the longest failed test | 45.2479 | The weakest link in the ten-year claim. This is why the five hanging tests must stay on |
| SL-09 | EB-7 | 25 | 18.8 | 2025-08-06 | 393 | Pulled out | 0.752 | 2.5944 | 464.186 | Earliest of the five hanging tests due to fail, hours | 8060.21 | On the fitted line. None is overdue, so they neither prove nor contradict the line yet |
| SL-10 | EB-7 | 25.8 | 19.2 | 2025-08-06 | 456 | Pulled out | 0.7442 | 2.659 | 578.869 | which falls on | 2026-07-05 20:12 | If SL-16, 17 or 18 pulls out well before this, the anchor has to be longer |
| SL-11 | EB-8 | 25.7 | 19.2 | 2025-08-06 | 369 | Pulled out | 0.7471 | 2.567 | 533.392 |   |   |   |
| SL-12 | EB-8 | 28.1 | 21 | 2025-08-06 | 524 | Pulled out | 0.7473 | 2.7193 | 529.649 |   |   |   |
| SL-13 | EB-9 | 28 | 19.6 | 2025-08-05 | 1925 | Pulled out | 0.7 | 3.2844 | 2017.47 |   |   |   |
| SL-14 | EB-9 | 27.3 | 19.2 | 2025-08-05 | 1599 | Pulled out | 0.7033 | 3.2038 | 1838.02 |   |   |   |
| SL-15 | EB-10 | 26.8 | 18.8 | 2025-08-05 | 1936 | Pulled out | 0.7015 | 3.2869 | 1934.15 |   |   |   |
| SL-16 | EB-10 | 26.3 | 17 | 2025-08-05 | 4950 | Holding | 0.6464 | 3.6946 | 9177.06 |   |   |   |
| SL-17 | EB-11 | 26.1 | 16.8 | 2025-08-04 | 4974 | Holding | 0.6437 | 3.6967 | 9907.29 |   |   |   |
| SL-18 | EB-11 | 25.5 | 16.6 | 2025-08-04 | 4974 | Holding | 0.651 | 3.6967 | 8060.21 |   |   |   |
| SL-19 | EB-12 | 26.4 | 15.8 | 2025-08-04 | 4974 | Holding | 0.5985 | 3.6967 | 35525.6 |   |   |   |
| SL-20 | EB-12 | 26.9 | 16.2 | 2025-08-04 | 4974 | Holding | 0.6022 | 3.6967 | 31957.8 |   |   |   |

**Sheet: Anchor and resin**

| Anchor length each variant needs, and the cartridge that fills it |   |   |   |   |   |
|---|---|---|---|---|---|
| The anchor must outlast the stretch section for ten years, in the strongest bar we hold and the largest hole we allow. |   |   |   |   |   |
|   | A | B | C | D | Basis |
| Weakest section | Thread | Thread | Stretch | Stretch | Full bolt pulls, all 12 of A, B and C; D inside the proposed limits |
| Cost over standard #6 at 6 ft, \$ | 2.1 | 3.25 | 7.4 | 5.9 | Charter section 2. Limit \$9.00 (R6) |
| Highest pull on the anchor, kip |   |   | 47.5516 | 34.1962 | Steel sheet |
| Ten-year bond, kip/in |   |   | 1.1472 | 1.1472 | Characteristic bond x ten-year share |
| ANCHOR NEEDED, in |   |   | 41.4506 | 29.8087 |   |
| Anchor, rounded up, in |   |   | 42 | 30 |   |
| Anchor on averages instead of characteristic values, in |   |   | 35.9003 | 25.8394 | Shows how much is in hand for D, and that C does not fit even on averages |
| Room for stretch plus anchor in a 6 ft 6 in bolt, in |   |   | 72 | 72 | Longest bolt the depth limit allows, see Length check |
| Stretch length left, in |   |   | 30 | 42 |   |
| Top of stretch section above roof line, in |   |   | 32.5 | 44.5 | Has to be above the highest first seam, or the anchor is in the moving slab |
| Highest first clay seam, in |   |   | 41 | 41 | BH-07 |
| Clears the seam? |   |   | NO | Yes |   |
| Rated stretch at that length, in |   |   | 2.8353 | 3.7244 | Stretch sheet |
| C with the softest heat: anchor, in / top of stretch, in |   |   | 38 | 36.5 | Still short of the 41 in seam, so picking soft bar does not rescue C |
| Bolts of 6 ft 6 in: 30 in anchor holds for ten years, kip |   |   | 34.4156 | 34.4156 | Compare with the pull on the anchor, row 7 |
| Top of C stretch section using the averages anchor, in |   |   | 38.5997 |   | Still below 41 in |
| Bar tensile limit set in the paper, ksi / limit by calculation |   |   | 107.5 | 107.888 | Strongest bar the 30 in anchor can hold for ten years |
| Chosen bolt |   |   |   |   |   |
| Top of stretch section above roof line, in |   |   |   | 44.5 |   |
| Resin cartridge for the chosen bolt |   |   |   |   |   |
|   | Design hole | Worst hole on site | Smallest bit |   |   |
| Hole, in | 1.0755 | 1.091 | 1.009 |   | Worst hole is E-16, 1.048 in bit |
| Resin to fill anchor and overdrill, cu in | 14.9637 | 15.7802 | 11.5896 |   | Assumes no resin lost. FT-25-41 cut 6.4 in to fill 12 in on the same arithmetic |
| Cartridge length needed, in | 23.211 | 24.4774 | 17.9772 |   |   |
| Cartridge length, rounded up, in | 24 | 25 | 18 |   | Design hole gives the stock length exactly |
| Resin in the 24 in stock cartridge, cu in | 15.4724 | 15.4724 | 15.4724 |   |   |
| Anchor length the 24 in cartridge fills, in | 31.0857 | 29.378 | 40.7955 |   | In a tight hole the spare resin runs down outside the sleeve. The taped sleeve keeps the bar free, so it does not shorten the stretch length |
| Ten-year hold at this hole, kip | 34.4156 | 32.1608 | 41.1759 |   | At the worst hole on site this falls below the pull on the anchor (row 7). That is why the bits must be gauged |

**Sheet: Length check**

| One bolt length: every length in the charter range, tried for C and D |   |   |   |   |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Charter R4: 5 ft 0 in to 8 ft 0 in in 6 in steps. Anchor for each variant comes from Anchor and resin. |   |   |   |   |   |   |   |   |   |   |   |
| Overall, in | Feet | Hole depth, in | Depth allowed? | D: stretch, in | D: top of stretch clears seam? | D: rated stretch, in | D: covers worst crosscut? | D: PASS? | C: stretch, in | C: top of stretch clears seam? | C: PASS? |
| 60 | 5 ft 0 in | 57.5 | Yes | 24 | NO | 2.2731 | NO | no | 12 | NO | no |
| 66 | 5 ft 6 in | 63.5 | Yes | 30 | NO | 2.7569 | NO | no | 18 | NO | no |
| 72 | 6 ft 0 in | 69.5 | Yes | 36 | NO | 3.2406 | NO | no | 24 | NO | no |
| 78 | 6 ft 6 in | 75.5 | Yes | 42 | Yes | 3.7244 | Yes | PASS | 30 | NO | no |
| 84 | 7 ft 0 in | 81.5 | NO | 48 | Yes | 4.2081 | Yes | no | 36 | NO | no |
| 90 | 7 ft 6 in | 87.5 | NO | 54 | Yes | 4.6919 | Yes | no | 42 | Yes | no |
| 96 | 8 ft 0 in | 93.5 | NO | 60 | Yes | 5.1756 | Yes | no | 48 | Yes | no |
| Shortest C that clears the seam, in |   |   |   |   |   | 90 | Rounded up to the next 6 in step |   |   |   |   |
| hole it needs, in |   |   |   |   |   | 87.5 |   |   |   |   |   |
| past the depth limit by, in |   |   |   |   |   | 9.5 |   |   |   |   |   |
| Intersection: stretch length needed for X4 at ten years, in |   |   |   |   |   | 62.3305 |   |   |   |   |   |
| hole that would need, in |   |   |   |   |   | 95.8305 |   |   |   |   |   |
| past the depth limit by, in |   |   |   |   |   | 17.8305 |   |   |   |   |   |

**Sheet: Movement**

| Roof movement over ten years, against the rated stretch |   |   |   |   |   |   |   |
|---|---|---|---|---|---|---|---|
| Uses the 72 in rod: collar to a point beside the anchor (44.5 to 74.5 in). Line fitted to readings after the first six months, then carried to ten years. |   |   |   |   |   |   |   |
|   | X1 | X2 | X3 | X4 | X5 | X6 | Basis |
| Place | Entry, XC 6 | Entry, XC 11 | Crosscut 14 | 4-way, E2/XC 14 | 4-way, E3/XC 18 | Entry 4, XC 9 |   |
| Roof span, ft | 40 | 42 | 42 | 57 | 56 | 40 |   |
| Last reading, 72 in rod, in | 0.596 | 0.801 | 0.876 | 1.313 | 1.421 | 0.726 | X2: head was struck and re-zeroed 16 Jul 2025, so 0.640 in is added to every later reading (column I, Movement data) |
| Years of data | 1.3799 | 1.3415 | 1.3224 | 1.3224 | 1.2649 | 1.3607 |   |
| Rate after first six months, in/yr | 0.2007 | 0.2718 | 0.2904 | 0.4671 | 0.6902 | 0.2402 | SLOPE of corrected 72 in rod on years. X5 figure is not meaningful: the rate is not constant |
| Intercept, in | 0.3233 | 0.4405 | 0.4961 | 0.693 | 0.3155 | 0.3932 |   |
| MOVEMENT AT TEN YEARS, in | 2.3304 | 3.1584 | 3.4003 | 5.3635 | Speeding up | 2.7953 | Every station was zeroed the shift it was cut, and bolts go in that same shift, so all of the movement counts |
| Rated stretch, in | 3.7244 | 3.7244 | 3.7244 | 3.7244 | 3.7244 | 3.7244 |   |
| Within rating? | Yes | Yes | Yes | NO | NO | Yes |   |
| Short by, in | 0 | 0 | 0 | 1.6391 | n/a | 0 | R2 shortfall in intersections |
| Years to reach rated stretch | 16.9447 | 12.0823 | 11.1158 | 6.4905 | n/a | 13.8676 |   |
| Cross-check: settling curve fit, ten years, in | 2.28 | 3.11 | 3.34 | 5.3 | n/a | 2.71 | Typed in. a(1-exp(-t/T)) + vt fitted to all readings with scipy. Agrees within 0.07 in |
| Largest gain in any four weeks, after first 6 months, in | 0.027 | 0.035 | 0.034 | 0.044 | 0.247 | 0.033 | Basis for the 0.05 in warning level. Scaled to 28 days where a week was missed |
| Station X5: 4-way at Entry 3 and crosscut 18, main travelway to the shop and lunchroom |   |   |   |   |   |   |   |
| Steady rate, 5 May to 6 Oct 2025, in/yr | 0.3368 |   |   |   |   |   | 72 in rod |
| Gain in the last four weeks, 26 Jan to 23 Feb 2026, in | 0.247 |   |   |   |   |   | 72 in rod |
| Rate over those four weeks, in/yr | 3.222 |   |   |   |   |   |   |
| Times the steady rate | 9.5669 |   |   |   |   |   |   |
| 18 in rod gain since 6 Oct 2025, in | 0.018 |   |   |   |   |   | The slab below 18 in is moving as one piece |
| 48 in rod gain since 6 Oct 2025, in | 0.537 |   |   |   |   |   | So nearly all of it opens between 18 and 48 in. BH-14 logged the clay seam at 37 in |
| 72 in rod gain since 6 Oct 2025, in | 0.555 |   |   |   |   |   |   |
| Other five stations: highest four-week gain, in | 0.044 |   |   |   |   |   | All below 0.05 in. X5 has been above 0.05 in since 24 Nov 2025 |
| X3 at six months, in (fastest entry or crosscut) | 0.6414 |   |   |   |   |   | What the trial area should not exceed at six months. X3 itself read 0.634 in on 29 Apr 2025 |

(1 chart on this sheet)

**Sheet: Torque**

| Installation torque |   |   |   |   |   |   |
|---|---|---|---|---|---|---|
| Source: LT-25-118, tab "Torque-tension", 3/4-10 thread (TT-01 to TT-10). The 7/8-9 tests belong to variant C. |   |   |   |   |   |   |
| Test | Thread | Torque, ft-lb | Tension, kip | Results |   |   |
| TT-01 | 3/4-10 UNC-2A | 100 | 4.6 | Tension per ft-lb, kip | 0.0516 |   |
| TT-02 | 3/4-10 UNC-2A | 100 | 4.2 | Intercept, kip | -0.52 |   |
| TT-03 | 3/4-10 UNC-2A | 150 | 7.8 | Scatter, kip | 0.8812 |   |
| TT-04 | 3/4-10 UNC-2A | 150 | 7.6 | Lowest tension wanted, kip | 8.9117 | Half of minimum yield. 30 CFR 57.3203(f), quoted from memory, check current text |
| TT-05 | 3/4-10 UNC-2A | 200 | 10.8 | Highest tension allowed, kip | 17.8234 | Minimum yield load |
| TT-06 | 3/4-10 UNC-2A | 200 | 8.1 | TORQUE SET, ft-lb | 250 | SET HERE |
| TT-07 | 3/4-10 UNC-2A | 250 | 13.4 | Tolerance, +/- ft-lb | 25 | SET HERE |
| TT-08 | 3/4-10 UNC-2A | 250 | 11.8 | Mean tension at set torque, kip | 12.38 |   |
| TT-09 | 3/4-10 UNC-2A | 300 | 15.2 | Low end: tension at 225 ft-lb less 1.645 x scatter, kip | 9.6404 | OK, above the lowest wanted |
| TT-10 | 3/4-10 UNC-2A | 300 | 14.5 | High end: tension at 275 ft-lb plus 1.645 x scatter, kip | 15.1196 | OK, below yield |
| TT-11 | 7/8-9 UNC-2A | 100 | 3.7 | 200 ft-lb, low end, kip | 8.3504 | Below half of yield, so 200 is not enough. TT-06 gave 8.1 kip |
| TT-12 | 7/8-9 UNC-2A | 100 | 4.6 | Tension stress at 0.615 in, ksi | 41.6755 | At mean tension |
| TT-13 | 7/8-9 UNC-2A | 150 | 5.7 | Twist stress if half the torque reaches the bar, ksi | 32.8425 | ASSUMPTION: half the torque is lost under the nut. Turned section has not been torqued in the lab |
| TT-14 | 7/8-9 UNC-2A | 150 | 5.7 | Combined (von Mises), ksi | 70.5176 | Above 60 ksi minimum yield while the wrench is on. Hence the five-bolt torque check before shipping |
| TT-15 | 7/8-9 UNC-2A | 200 | 9.2 |   |   |   |
| TT-16 | 7/8-9 UNC-2A | 200 | 10.5 |   |   |   |
| TT-17 | 7/8-9 UNC-2A | 250 | 11.3 |   |   |   |
| TT-18 | 7/8-9 UNC-2A | 250 | 10.2 |   |   |   |
| TT-19 | 7/8-9 UNC-2A | 300 | 12.5 |   |   |   |
| TT-20 | 7/8-9 UNC-2A | 300 | 10.6 |   |   |   |

… (3 more sheets in the original file: Flyer, Mill certs, Movement data)

## StretchLock\_Gate3\_paper.docx

[Open the file](output/StretchLock_Gate3_paper.docx) · Word document, 201 KB

Gate 3 paper, PD-25-07. For the gate committee, 10 March 2026. Calculations: StretchLock_Gate3_calcs.xlsx, sheet Trace.

#### Recommendation

Release the 400 pilot bolts as **variant D, 6 ft 6 in long**, for Elkhorn 4 South. D is the only variant that ends by stretching, keeps its anchor for ten years and fits under the Upper Shale. It will last ten years in the entries and crosscuts. **It will not in the intersections**: the roof there is heading for about 5.4 in of movement and the bolt is rated for 3.7. The release depends on a tighter diameter tolerance and on the actions under "Who does what".

| **Call Elkhorn today; this cannot wait for the gate.** The roof at station X5 is speeding up. X5 is the intersection of Entry 3 and crosscut 18, on the main travelway to the shop and lunchroom. It moved 0.25 in in the four weeks to 23 February, about ten times last summer's rate, and it is still gaining. Nearly all of it is opening between 18 and 48 in up, where the clay seam is, so bolts there may already be broken. Gerald wrote that he has not been through the readings. People should stay out until Elkhorn has inspected and supported that roof. StretchLock is not the fix. |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|

#### Does it do what Gerald asks?

| **Gerald's request**                           | **Answer** | **What the data say**                                                                                                                  |
|------------------------------------------------|------------|----------------------------------------------------------------------------------------------------------------------------------------|
| **5 ft by 5 ft pattern, 1.5 on the dead load** | Yes        | The thickest roof below the first seam is 41 in (BH-07). That is 17.3 kip per bolt with the factor. D yields at no less than 17.8 kip. |
| **No drilling within 12 in of the shale**      | Yes        | The lowest shale is at 90 in (BH-10), so the limit is 78 in. D needs one hole depth everywhere: 75.5 in.                               |
| **Ten years, entries and crosscuts**           | Yes        | Four stations project to 2.3, 2.8, 3.2 and 3.4 in at ten years, against 3.7 in rated. The 3.4 is our only crosscut station.            |
| **Ten years, intersections**                   | **No**     | X4 projects to 5.4 in, 1.6 in over the rating, and passes it in about 6.5 years. X5 cannot be projected at all.                        |
| **A torque number**                            | Yes        | 250 ft-lb, which gives about 12 kip of tension.                                                                                        |
| **Run 1 in bits until somebody changes them**  | **No**     | The anchor is good up to a 1.030 in bit. In 5 of Joe's 24 Elkhorn holes the bit was bigger. Bits have to be gauged.                    |
| **First boxes in June**                        | Yes        | For one trial area. Wider use follows if it behaves for six months.                                                                    |

**What we offer for intersections.** Elkhorn keeps its present bolts on cycle and adds standing support (cribs or yielding props), sized by its own ground control, in each intersection and one bolt row into each leg. A longer StretchLock is not possible: 5.4 in needs a hole 18 in past the depth limit. I would not offer a six-year bolt either. X4 alone might allow it, but X5 ran steady for months before it took off. We look at intersections again when Elkhorn knows why X5 is moving.

#### Why not C

C has the best pulls because the lab grips the anchor end in a steel block. In the mine, resin in salt does the gripping, and it creeps. Under constant load for ten years it keeps about 55% of its pull-test strength, or 1.15 kip per inch in the largest hole we allow. C can pull 47.6 kip before its bar breaks, so it needs 42 in of anchor. In the longest bolt that fits under the shale, that puts the bottom of the anchor at 32.5 in, below a seam that runs as high as 41 in. The anchor would sit in the slab it is meant to hold up. A C long enough to clear the seam needs a hole 9.5 in past Gerald's limit, and using our softest bar does not change the answer. **C is too strong for its anchor.** D's thinner section pulls at most 34.2 kip, and its 30 in anchor holds 34.4. Those two are close because every worst case is stacked: strongest steel, biggest hole, weak end of the test scatter. On averages D needs 26 in. C needs 36 and still does not fit.

|       | **What broke, 12 pulls each**           | **Highest pull on anchor** | **Anchor needed** | **Cost over \#6, 6 ft** | **Result**                       |
|-------|-----------------------------------------|----------------------------|-------------------|-------------------------|----------------------------------|
| **A** | Thread, 12 of 12, at 0.19 in of stretch | n/a                        | n/a               | \$2.10                  | Fails R1                         |
| **B** | Thread, 12 of 12, at 0.06 in of stretch | n/a                        | n/a               | \$3.25                  | Fails R1                         |
| **C** | Stretch section, 12 of 12               | 47.6 kip                   | 42 in             | \$7.40                  | Anchor does not fit              |
| **D** | Stretch section 9, thread 3             | 34.2 kip                   | 30 in             | \$5.90                  | **Build, with tighter diameter** |

**D needs a tighter tolerance.** The three D bolts that broke at the thread were the three thickest, 0.6545 in and up. Above 0.649 in the thread is the weak link; below 0.606 in the bolt cannot carry Gerald's load. The drawing allows 0.590 to 0.660, so it lets both through. Limits of 0.615 and 0.635 shut both out.

(picture)

Left: C and D in a 6 ft 6 in hole, with resin anchor in green. Right: movement between the roof line and the 72 in rod, which sits beside the anchor.

#### Release sheet

| **Variant**                  | D. \#6 Grade 60 bar, 3/4-10 UNC-2A rolled thread. Pilot bar from heats KN40731, KN40892, KN41055 and KN41127                                                                                                                      |
|------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **Overall, stretch, anchor** | 6 ft 6 in (78.0 in) overall. Stretch length 42.0 in. Anchor length 30.0 in                                                                                                                                                        |
| **Stretch section diameter** | 0.625 in. Lower limit 0.615, upper limit 0.635. Every pilot bolt gauged                                                                                                                                                           |
| **Finishing bit**            | 1.000 in, plus or minus 0.030. Anchor sized for a 1.076 in hole. Hole depth 75.5 in                                                                                                                                               |
| **Resin cartridge**          | 0.906 in diameter by 24 in long, one per hole                                                                                                                                                                                     |
| **Minimum yield load**       | 17.8 kip                                                                                                                                                                                                                          |
| **Rated stretch**            | 3.7 in (75% of a 4.97 in mean at rupture)                                                                                                                                                                                         |
| **Installation torque**      | 250 ft-lb, plus or minus 25                                                                                                                                                                                                       |
| **Where**                    | Elkhorn 4 South entries and crosscuts up to 42 ft wide. Not in intersections or the first bolt row (5 ft) into each leg. Not in gypsum or any other mine                                                                          |
| **How long**                 | Ten years from installation, as long as the 72 in rod stays on course for less than 3.7 in                                                                                                                                        |
| **First use underground**    | One trial area in a 4 South entry, off the travelway, with access limited to people running the trial. Nobody has used this bolt in similar ground, so 30 CFR 57.3203(b) requires it. 400 bolts cover about 250 ft of 40 ft entry |

**What Elkhorn has to do**

- Gauge finishing bits before every shift. Scrap any over 1.030 or under 0.970 in.

- Mark the drill steel at 75.5 in. Use one 24 in cartridge. Spin, hold, then run the nut to 250 ft-lb. Check torque on the first, every tenth and the last bolt of each shift.

- Put rods at 18, 48 and 72 in in the trial area the shift it is cut, and read them weekly. At six months the 72 in rod should read no more than about 0.64 in. Widen use only after that, and keep reading: X5 ran steady for most of its first year.

- After six months, a gain of 0.05 in in any four weeks means people out and a call to us. X5 crossed that line on 24 November. The other five stations never have.

#### Who does what

| **Who**    | **By when**                 | **Action**                                                                                                                                                                                                                                                                          |
|------------|-----------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **David**  | Before the run              | Show the shop can hold 0.615 to 0.635 in on a trial lot. Three of the lab's 12 D bolts missed it.                                                                                                                                                                                   |
| **Thomas** | Before the run              | Reissue SL-D-104 with the release sheet dimensions. It is still marked prototype.                                                                                                                                                                                                   |
| **Rosa**   | During the run              | Gauge all 400 bolts. Cut them only from the four heats the lab has pulled, not from the front of the rack. We hold 50 tons of those and the run needs about 2.                                                                                                                      |
| **Mei**    | Before shipping             | Torque five D bolts turned to 0.615 in to 275 ft-lb, because by calculation the thin section may twist past yield.                                                                                                                                                                  |
| **Mei**    | Standing                    | **Leave the five hanging tests on.** Our ten-year bond figure stretches the longest failed test 45 times. The next failure is due around July. One well before then means stop and lengthen the anchor.                                                                             |
| **Mei**    | Before other heats are used | Pull three D bolts from KN41388, the strongest bar in the yard. The anchor is sized for it, with a limit of 107.5 ksi tensile on any bar, but by its mill elongation it would rate about 3.5 in, not 3.7. In all, 319 of our 369 tons of Grade 60 have never been pulled as a bolt. |
| **Joe**    | In the trial area           | Agree the area with Gerald, then pull three full-length bolts to rupture there. The 4.97 in is calculated from coupons. It matches the lab's 12 in bolts (1.74 in both ways), but no 42 in section has been pulled.                                                                 |

#### Against the charter

| **Requirement**       | **D, as released here**                                                                                                          | **Met?**                                  |
|-----------------------|----------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------|
| **R1 Way it ends**    | Breaks in the stretch section up to 0.649 in, and we stop at 0.635. Anchor needs 29.8 in and has 30. Holds only with gauged bits | Yes                                       |
| **R2 Ten-year life**  | Entries and crosscuts 3.4 in at most, rated 3.7. Intersections 5.4 in or worse                                                   | **Not in intersections**, short by 1.6 in |
| **R3 Load**           | 17.8 kip against 17.3                                                                                                            | Yes                                       |
| **R4 One bolt**       | 6 ft 6 in. At 6 ft 0 in the anchor starts below the seam. At 7 ft 0 in the hole is too deep                                      | Yes                                       |
| **R5 Hole and resin** | 1 in bit, 0.906 by 24 in cartridge                                                                                               | Yes                                       |
| **R6 Cost**           | \$5.90 at 6 ft, limit \$9.00                                                                                                     | Yes                                       |

#### What I assumed

Salt weighs 135 lb/cu ft; D still passes up to 139, so Gerald should confirm. Roof movement carries on at the rate seen after the first six months. The anchor must hold the full breaking load of the bar for all ten years. The federal rule (30 CFR 57.3203) is cited from memory and needs checking against the current text. "Intersection" means the full crossing plus one bolt row (5 ft) into each leg. Six months for the trial is my judgment: by then the early fast movement was over at all six stations.

#### Paul's flyer

| **Line**                                          | **Answer**         | **Words you can print, and why**                                                                                                                                                                          |
|---------------------------------------------------|--------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| **1. Over 6 inches of stretch**                   | No                 | **"Rated for 3.7 inches of roof movement (6 ft 6 in bolt)."** The 15% came from 12 in test bolts. Over 42 in it is under 12%, and we rate at 75% of that.                                                 |
| **2. Ten-year life in creeping salt**             | No                 | **"Designed for ten years in salt entries and crosscuts where roof movement stays within 3.7 inches."**                                                                                                   |
| **3. Stronger than a standard \#6 Grade 60 bolt** | No                 | **"Built to stretch before it breaks."** It is weaker on purpose: 17.8 kip minimum yield, against 26.4 for plain \#6 bar.                                                                                 |
| **4. 1-inch bit and stock cartridge**             | Yes, add the gauge | **"Uses a 1-inch bit, gauged 0.970 to 1.030, and the 24-inch resin cartridge you already stock."**                                                                                                        |
| **5. MSHA approved**                              | No                 | **"Bar, nut, washer and plate to ASTM F432 material grades."** MSHA does not approve roof bolts for these mines.                                                                                          |
| **6. Field proven in salt and gypsum**            | No                 | **"Anchor pull-tested underground in salt and gypsum."** No StretchLock bolt has been in a roof yet. Please do not quote the two gypsum mines: we have no long-term load or roof movement data in gypsum. |

Please also print "In pilot, 2026". It is not yet for general sale.
